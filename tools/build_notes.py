#!/usr/bin/env python3
"""강의록 원본 notes/<강ID>.md 를 lessons/<강ID>/index.html 로 만든다.

내용과 모양을 나눈다. 원본에는 내용만 쓰고, 모양(머리말, 이전·다음 강 링크, 스타일)은
이 도구와 lessons/notes.css 가 정한다. 그래서 문체나 틀을 바꿀 때 24개 파일을 하나씩
고치지 않는다. 제목과 순서는 data/structure.json 에서 읽으므로 구조를 고쳐도 어긋나지 않는다.

원본 형식
  @obj                  학습목표. '- ' 목록. 첫 '## ' 에서 끝난다.
  ## 절 제목            본문. Markdown: 문단, 목록, 표, **용어**, *기울임*, `코드`
  @quiz                 확인 문제. 'Q: 질문' 다음 줄에 'A: 답' 을 쓴다.

사용
  python3 tools/build_notes.py            notes/ 의 전부
  python3 tools/build_notes.py C01-L03    한 강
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


def build(lid, d, where):
    src = (NOTES / f"{lid}.md").read_text(encoding="utf-8")
    c, i = where[lid]
    lesson = c["lessons"][i]
    obj, body, quiz = parse(src)
    errs, n = check(lid, obj, body, quiz)
    if errs:
        return errs, n
    md = markdown.markdown(body, extensions=["tables", "sane_lists"])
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
</main>
<nav class="pn">{nav(i-1, '<span class="k">이전</span>')}{nav(i+1, '<span class="k">다음</span>')}</nav>
</body></html>
"""
    out = OUT / lid
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    return [], n


def main():
    d, where = load_structure()
    ids = sys.argv[1:] or sorted(p.stem for p in NOTES.glob("*.md"))
    bad = 0
    for lid in ids:
        if lid not in where:
            print(f"{lid}: 구조에 없는 강이다"); bad += 1; continue
        errs, n = build(lid, d, where)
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
