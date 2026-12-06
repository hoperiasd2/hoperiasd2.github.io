#!/usr/bin/env python3
"""강의록 원본 notes/<강ID>.md 를 lessons/<강ID>/index.html 로 만든다.

내용과 모양을 나눈다. 원본에는 내용만 쓰고, 모양(머리말, 이전·다음 강 링크, 스타일)은
이 도구와 lessons/notes.css 가 정한다. 그래서 문체나 틀을 바꿀 때 24개 파일을 하나씩
고치지 않는다. 제목과 순서는 data/structure.json 에서 읽으므로 구조를 고쳐도 어긋나지 않는다.

원본 형식
  @obj                  학습목표. '- ' 목록. 첫 '## ' 에서 끝난다.
  ## 절 제목            본문. Markdown: 문단, 목록, 표, **용어**, *기울임*, `코드`
  @fig 파일명 | 캡션     그림. lessons/<강ID>/assets/<파일명>.svg 를 그 자리에 넣는다.
  @img 파일 | 캡션 | 출처   사용자가 준 그림을 편집 없이 넣는다. lessons/<강ID>/assets/ 의 파일. 출처는 생략 가능.
  @quiz                 확인 문제. 'Q: 질문' 다음 줄에 'A: 답' 을 쓴다.

사용
  python3 tools/build_notes.py            notes/ 의 전부
  python3 tools/build_notes.py C01-L03    한 강
  python3 tools/build_notes.py C01-L01 --standalone out.html   CSS·그림을 안에 넣은 단독 파일
"""
import html as H
import json
import re
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
NOTES = ROOT / "notes"
OUT = ROOT / "lessons"
DATA = ROOT / "data" / "structure.json"
sys.path.insert(0, str(ROOT / "tools"))
import qa_lesson as Q  # 금지 용어·금지 비유 목록을 같이 쓴다


def load_structure():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    where = {}
    for c in d["courses"]:
        for i, l in enumerate(c["lessons"]):
            where[l["id"]] = (c, i)
    return d, where


def parse(src):
    buckets, cur = {"obj": [], "body": [], "quiz": []}, "body"
    for ln in src.split("\n"):
        s = ln.rstrip()
        if s == "@obj":
            cur = "obj"; continue
        if s == "@quiz":
            cur = "quiz"; continue
        if cur == "obj" and s.startswith("## "):
            cur = "body"
        buckets[cur].append(s)
    obj = [re.sub(r"^-\s+", "", x) for x in buckets["obj"] if x.startswith("- ")]
    quiz, q, a = [], None, None
    for x in buckets["quiz"]:
        if x.startswith("Q:"):
            if q is not None:
                quiz.append((q, a or ""))
            q, a = x[2:].strip(), None
        elif x.startswith("A:"):
            a = x[2:].strip()
        elif x.strip() and a is not None:
            a += " " + x.strip()
        elif x.strip() and q is not None:
            q += " " + x.strip()
    if q is not None:
        quiz.append((q, a or ""))
    return obj, "\n".join(buckets["body"]).strip(), quiz


def inline(s):
    s = H.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*([^*\n]+?)\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub(r"`(.+?)`", r"<code>\1</code>", s)


def check(lid, obj, body, quiz):
    """내용 규칙 위반을 모아 돌려준다. 이 목록이 비어야 만든다."""
    errs = []
    text = re.sub(r"\s", "", body)
    scrub = body
    for w in Q.EXEMPT:
        scrub = scrub.replace(w, "")
    for w, alt in Q.BANNED.items():
        if w in scrub:
            errs.append(f"금지 용어 '{w}' → {alt}")
    for w in Q.METAPHOR:
        if w in body:
            errs.append(f"금지 비유 '{w}'")
    if not 3 <= len(obj) <= 6:
        errs.append(f"학습목표는 3~6개(현재 {len(obj)})")
    if len(re.findall(r"^## ", body, re.M)) < 4:
        errs.append("절이 4개 미만이다")
    if len(quiz) < 4:
        errs.append(f"확인 문제는 4개 이상(현재 {len(quiz)})")
    if len(text) < 3500:
        errs.append(f"본문이 너무 짧다({len(text)}자)")
    return errs, len(text)


def build(lid, d, where, standalone=None):
    src = (NOTES / f"{lid}.md").read_text(encoding="utf-8")
    c, i = where[lid]
    lesson = c["lessons"][i]
    obj, body, quiz = parse(src)
    errs, n = check(lid, obj, body, quiz)
    if errs:
        return errs, n
    figs = []
    def grab(m):
        figs.append((m.group(1).strip(), m.group(2).strip()))
        return f"\n\nFIGSLOT{len(figs)-1}X\n\n"
    body = re.sub(r"^@fig\s+(\S+)\s*\|\s*(.+)$", grab, body, flags=re.M)
    imgs = []
    def grab_img(m):
        parts = [x.strip() for x in m.group(1).split("|")]
        imgs.append((parts[0], parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""))
        return f"\n\nIMGSLOT{len(imgs)-1}X\n\n"
    body = re.sub(r"^@img\s+(.+)$", grab_img, body, flags=re.M)
    md = markdown.markdown(body, extensions=["tables", "sane_lists"])
    import base64, mimetypes
    for k, (name, cap, src) in enumerate(imgs):
        f = OUT / lid / "assets" / name
        if not f.is_file():
            return [f"그림 파일 없음: {name}"], n
        if standalone:
            mt = mimetypes.guess_type(name)[0] or "image/png"
            url = f"data:{mt};base64," + base64.b64encode(f.read_bytes()).decode()
        else:
            url = f"assets/{H.escape(name)}"
        source = f' <span class="src">출처: {H.escape(src)}</span>' if src else ""
        fig = (f'<figure class="board photo"><img src="{url}" alt="{H.escape(cap)}" loading="lazy">'
               f'<figcaption>{inline(cap)}{source}</figcaption></figure>')
        md = md.replace(f"<p>IMGSLOT{k}X</p>", fig)
    for k, (name, cap) in enumerate(figs):
        f = OUT / lid / "assets" / f"{name}.svg"
        if not f.is_file():
            return [f"그림 파일 없음: {f.name}"], n
        if standalone:
            img = f.read_text(encoding="utf-8")
        else:
            img = f'<img src="assets/{name}.svg" alt="{H.escape(cap)}" loading="lazy">'
        fig = (f'<figure class="board">{img}<figcaption><b>그림 {k+1}.</b> '
               f'{inline(cap)}</figcaption></figure>')
        md = md.replace(f"<p>FIGSLOT{k}X</p>", fig)
    def nav(j, label):
        if not 0 <= j < len(c["lessons"]):
            return f'<span class="na"></span>'
        o = c["lessons"][j]
        has = (OUT / o["id"] / "index.html").is_file() or (NOTES / f'{o["id"]}.md').is_file()
        t = f'{label}<span class="t">{j+1:02d} {H.escape(o["title"])}</span>'
        return f'<a href="../{o["id"]}/index.html">{t}</a>' if has else f'<span class="dim">{t}</span>'
    objs = "".join(f"<li>{inline(x)}</li>" for x in obj)
    qs = "".join(
        f'<details><summary>{inline(q)}</summary><p>{inline(a)}</p></details>' for q, a in quiz)
    sl = sorted((OUT / lid / "slides").glob("*.jpg")) if (OUT / lid / "slides").is_dir() else []
    gal = ""
    if sl:
        imgs_html = "".join(f'<img src="slides/{x.name}" alt="슬라이드 {k}" loading="lazy">' for k, x in enumerate(sl, 1))
        gal = (f'<section class="slides"><h2>슬라이드 ({len(sl)}장)</h2>'
               f'<p><a href="{lid}-slides.pdf">PDF로 보기</a></p><div class="sg">{imgs_html}</div></section>')
    page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{H.escape(lesson["title"])} — {H.escape(c["title"])}</title>
<link rel="stylesheet" href="../notes.css">
</head><body>
<header class="top"><a href="../../index.html#{c["id"]}">의생명과학 교육과정</a><span>›</span><span>{c["id"]} {H.escape(c["title"])}</span></header>
<main>
<p class="eyebrow">{c["id"]} · {i+1:02d} / {len(c["lessons"])}</p>
<h1>{H.escape(lesson["title"])}</h1>
<section class="obj"><h2>학습목표</h2><ul>{objs}</ul></section>
<article>
{md}
</article>
<section class="quiz"><h2>확인 문제</h2>{qs}</section>
{gal}
</main>
<nav class="pn">{nav(i-1, '<span class="k">이전</span>')}{nav(i+1, '<span class="k">다음</span>')}</nav>
</body></html>
"""
    if standalone:
        css = (OUT / "notes.css").read_text(encoding="utf-8")
        page = page.replace('<link rel="stylesheet" href="../notes.css">', f"<style>{css}</style>")
        page = re.sub(r'<header class="top">.*?</header>', "", page, flags=re.S)
        page = re.sub(r'<nav class="pn">.*?</nav>', "", page, flags=re.S)
        Path(standalone).write_text(page, encoding="utf-8")
        return [], n
    out = OUT / lid
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    return [], n


def main():
    d, where = load_structure()
    args = sys.argv[1:]
    standalone = None
    if "--standalone" in args:
        k = args.index("--standalone")
        standalone = args[k + 1]
        del args[k:k + 2]
    ids = args or sorted(p.stem for p in NOTES.glob("*.md"))
    bad = 0
    for lid in ids:
        if lid not in where:
            print(f"{lid}: 구조에 없는 강이다"); bad += 1; continue
        errs, n = build(lid, d, where, standalone)
        if errs:
            bad += 1
            print(f"실패 {lid} ({n:,}자)")
            for e in errs:
                print("   - " + e)
        else:
            print(f"완료 {lid}  {n:,}자  {where[lid][0]['lessons'][where[lid][1]]['title']}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
