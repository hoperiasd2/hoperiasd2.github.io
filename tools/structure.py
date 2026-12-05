#!/usr/bin/env python3
"""강의 구조 원본 data/structure.json 을 검증·조회·수정한다.

이 파일이 사이트의 유일한 원본이다. 과목, 강, 순서, 제목, 자료 상태가
모두 여기에 있고, 사이트의 모든 페이지는 이 파일에서만 나온다.

규칙을 어기는 수정은 저장하지 않는다.
  - 과목 10개(C01~C10). 제목이 null 인 과목은 아직 정하지 않은 과목이며 강이 없다.
  - 과목마다 lesson_count 가 있다. 30 이면 강이 정확히 30개여야 하고,
    null 이면 강 수가 자유다(실습 과목처럼 여건에 맞춰 짜는 과목).
  - ID 는 한 번 정하면 바꾸지 않는다. 지운 강의 ID 도 다시 쓰지 않는다(next_no).
    제목과 순서만 바뀐다.

사용:
  python3 tools/structure.py validate
  python3 tools/structure.py show [C03] [--plain]
  python3 tools/structure.py rename C03-L07 "새 제목"      (강 또는 과목)
  python3 tools/structure.py move C03-L08 --before C03-L02   (같은 과목 안에서)
  python3 tools/structure.py source C03-L07 "교재명" "장"    (--clear 로 비움)
  python3 tools/structure.py status C03-L07 slides draft     (slides|notes|lecture)
  python3 tools/structure.py add C09 "새 강 제목" [--after C09-L02]
  python3 tools/structure.py remove C09-L03
  python3 tools/structure.py count C09 30|free               (강 수 규칙)
  python3 tools/structure.py html                            (확인용 페이지 다시 만들기)

저장할 때마다 structure.html 이 원본에서 다시 만들어진다. 원본과 어긋날 수 없다.
"""
import argparse
import hashlib
import html as H
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "structure.json"
VIEW = ROOT / "structure.html"

COURSES = 10
SLOTS = ("slides", "notes", "lecture")
STATUS = ("none", "draft", "edited", "final")
SLOT_KO = {"slides": "슬라이드", "notes": "정리", "lecture": "강의록"}
STATUS_KO = {"none": "없음", "draft": "초안", "edited": "수정본", "final": "확정"}
MARK = {"none": "–", "draft": "초안", "edited": "수정", "final": "확정"}
RE_COURSE = re.compile(r"^C(\d{2})$")
RE_LESSON = re.compile(r"^(C\d{2})-L(\d{2})$")


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def validate(d):
    """어긋난 곳의 설명 목록을 돌려준다. 비어 있으면 통과."""
    errs = []
    cs = d.get("courses", [])
    if len(cs) != COURSES:
        errs.append(f"과목은 {COURSES}개여야 한다(현재 {len(cs)}개)")
    for n, c in enumerate(cs, 1):
        cid = c.get("id")
        if cid != f"C{n:02d}":
            errs.append(f"{n}번째 과목의 ID 가 C{n:02d} 가 아니다({cid})")
        title, lessons = c.get("title"), c.get("lessons", [])
        lc = c.get("lesson_count")
        if lc is not None and not isinstance(lc, int):
            errs.append(f"{cid}: lesson_count 는 정수이거나 null 이어야 한다")
        if title is None:
            if lessons:
                errs.append(f"{cid}: 제목이 null 인 과목에는 강이 없어야 한다")
            continue
        if not isinstance(title, str) or not title.strip():
            errs.append(f"{cid}: 제목이 비어 있다")
        if lc is not None and len(lessons) != lc:
            errs.append(f"{cid} {title}: 강은 정확히 {lc}개여야 한다(현재 {len(lessons)}개)")
        nums = [int(l["id"][-2:]) for l in lessons if RE_LESSON.match(l.get("id", ""))]
        nn = c.get("next_no")
        if not isinstance(nn, int) or (nums and nn <= max(nums)):
            errs.append(f"{cid}: next_no 는 현재 가장 큰 강 번호보다 커야 한다({nn})")
        seen_id, seen_title = set(), {}
        for i, l in enumerate(lessons, 1):
            lid = l.get("id", "")
            m = RE_LESSON.match(lid)
            if not m or m.group(1) != cid:
                errs.append(f"{cid} {i}번째 강의 ID 형식이 맞지 않는다({lid})")
            if lid in seen_id:
                errs.append(f"{lid}: ID 가 중복된다")
            seen_id.add(lid)
            t = l.get("title")
            if not isinstance(t, str) or not t.strip():
                errs.append(f"{lid}: 제목이 비어 있다")
            elif t in seen_title:
                errs.append(f"{lid}: 제목이 {seen_title[t]} 와 같다({t})")
            else:
                seen_title[t] = lid
            src = l.get("source")
            if src is not None and not (
                isinstance(src, dict) and isinstance(src.get("book"), str)
                and isinstance(src.get("chapter"), str)
            ):
                errs.append(f"{lid}: source 는 null 이거나 book·chapter 문자열이어야 한다")
            for s in SLOTS:
                if l.get(s) not in STATUS:
                    errs.append(f"{lid}: {s} 상태가 {STATUS} 중 하나가 아니다({l.get(s)})")
    return errs


def save(d):
    errs = validate(d)
    if errs:
        print("저장하지 않았다. 규칙 위반:", file=sys.stderr)
        for e in errs:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)
    DATA.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    VIEW.write_text(render_html(d), encoding="utf-8")


def find(d, ident):
    """(과목, 강 또는 None, 강 위치) 를 돌려준다."""
    m = RE_COURSE.match(ident)
    for c in d["courses"]:
        if m and c["id"] == ident:
            return c, None, None
        for i, l in enumerate(c["lessons"]):
            if l["id"] == ident:
                return c, l, i
    sys.exit(f"{ident}: 그런 ID 가 없다")


def _esc(s):
    return H.escape(str(s), quote=True)


def render_html(d):
    """원본에서 확인용 페이지를 만든다. 서버 렌더링이라 스크립트 없이도 보인다."""
    raw = json.dumps(d, ensure_ascii=False, sort_keys=True)
    digest = hashlib.sha1(raw.encode("utf-8")).hexdigest()[:8]
    cs = d["courses"]
    fixed = sum(1 for c in cs if c["title"])
    total = sum(len(c["lessons"]) for c in cs)
    nav, body = [], []
    for c in cs:
        cid = c["id"]
        ls = c["lessons"]
        if c["title"] is None:
            nav.append(f'<a href="#{cid}" class="off">{cid} 미정</a>')
            body.append(f'<section id="{cid}"><h2><code>{cid}</code> <span class="muted">(미정)</span></h2></section>')
            continue
        nav.append(f'<a href="#{cid}">{cid} {_esc(c["title"])}</a>')
        note = f'<span class="note">{_esc(c["note"])}</span>' if c.get("note") else ""
        rule = "강 수 자유" if c.get("lesson_count") is None else f'{c["lesson_count"]}강 고정'
        cnt = {s: sum(1 for l in ls if l[s] != "none") for s in SLOTS}
        stat = " · ".join(f"{SLOT_KO[s]} {cnt[s]}/{len(ls)}" for s in SLOTS)
        head = (f'<h2><code>{cid}</code> {_esc(c["title"])} {note}</h2>'
                f'<p class="meta">{len(ls)}강 · {rule} · {stat}</p>')
        if not ls:
            body.append(f'<section id="{cid}">{head}<p class="empty">목차 미정 — 교수님이 구성한다.</p></section>')
            continue
        rows = []
        for i, l in enumerate(ls, 1):
            src = f'{_esc(l["source"]["book"])} {_esc(l["source"]["chapter"])}' if l.get("source") else ""
            cells = "".join(
                f'<td class="s s-{l[s]}" title="{SLOT_KO[s]}: {STATUS_KO[l[s]]}">{MARK[l[s]]}</td>' for s in SLOTS)
            rows.append(f'<tr><td class="n">{i:02d}</td><td class="id">{_esc(l["id"])}</td>'
                        f'<td class="t">{_esc(l["title"])}</td><td class="src">{src}</td>{cells}</tr>')
        body.append(
            f'<section id="{cid}">{head}<div class="wrap"><table><thead><tr>'
            f'<th>순서</th><th>ID</th><th>제목</th><th>교재 기준</th>'
            + "".join(f'<th class="s">{SLOT_KO[s]}</th>' for s in SLOTS)
            + f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div></section>')
    return f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>강의 구조 확인</title>
<style>
:root{{color-scheme:light dark;--bg:#fff;--ink:#16191d;--mut:#5b636b;--line:#d9dde2;--soft:#f3f5f7;--acc:#003c71}}
@media (prefers-color-scheme:dark){{:root{{--bg:#14171b;--ink:#e7eaee;--mut:#9aa3ad;--line:#2b3138;--soft:#1b1f24;--acc:#8fc3f5}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.6 system-ui,-apple-system,"Malgun Gothic",sans-serif}}
header,main{{max-width:980px;margin:0 auto;padding:0 18px}}
header{{padding-top:22px}}
h1{{font-size:1.35rem;margin:0 0 .3rem}}
h2{{font-size:1.1rem;margin:2rem 0 .1rem;padding-top:.6rem;border-top:2px solid var(--ink)}}
code{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.92em;color:var(--acc)}}
.muted,.meta,.note,.sum,.legend,footer{{color:var(--mut)}}
.note{{font-weight:400;font-size:.9rem}}
.meta{{margin:.1rem 0 .6rem;font-size:.9rem}}
.sum{{margin:.2rem 0}}
.legend{{font-size:.88rem;margin:.3rem 0 .8rem}}
nav{{display:flex;flex-wrap:wrap;gap:.35rem;margin:.6rem 0;position:sticky;top:0;background:var(--bg);padding:.5rem 0;z-index:2;border-bottom:1px solid var(--line)}}
nav a{{padding:.15rem .55rem;border:1px solid var(--line);border-radius:4px;text-decoration:none;color:var(--ink);font-size:.85rem}}
nav a.off{{color:var(--mut);border-style:dashed}}
nav a:hover{{background:var(--soft)}}
#q{{width:100%;padding:.45rem .6rem;border:1px solid var(--line);border-radius:4px;background:var(--bg);color:var(--ink);font:inherit;margin:.2rem 0 .4rem}}
.wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%}}
th,td{{padding:.3rem .55rem;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
th{{font-size:.82rem;color:var(--mut);font-weight:600;background:var(--soft)}}
td.n,td.id{{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:.86rem;color:var(--mut);white-space:nowrap}}
td.src{{color:var(--mut);font-size:.88rem}}
td.s,th.s{{text-align:center;width:4.4rem;white-space:nowrap;font-size:.86rem}}
.s-final{{color:#1a7f52}}.s-edited{{color:#9a6700}}.s-draft{{color:#5b636b}}.s-none{{color:var(--line)}}
.empty{{color:var(--mut);padding:.6rem 0}}
tr.hide{{display:none}}
footer{{max-width:980px;margin:2.5rem auto 3rem;padding:0 18px;font-size:.85rem}}
@media print{{nav,#q{{display:none}}h2{{break-after:avoid}}tr{{break-inside:avoid}}}}
</style></head><body>
<header>
<h1>강의 구조 확인</h1>
<p class="sum">과목 {fixed}/{COURSES} 확정 · 강 {total}개</p>
<p class="legend">자료 상태: – 없음 · 초안(생성함) · 수정(교수님이 고쳐 올림) · 확정. 고칠 곳은 ID 로 말하면 된다(예: <code>C03-L07</code>).</p>
<nav>{"".join(nav)}</nav>
<input id="q" type="search" placeholder="제목·ID 로 찾기 (예: 시냅스, C06)" aria-label="찾기">
</header>
<main>{"".join(body)}</main>
<footer>이 페이지는 data/structure.json 에서 자동으로 만들어진다. 원본 해시 <code>{digest}</code></footer>
<script>
(function(){{var q=document.getElementById('q');if(!q)return;
q.addEventListener('input',function(){{var v=q.value.trim().toLowerCase();
document.querySelectorAll('tbody tr').forEach(function(r){{r.classList.toggle('hide',!!v&&r.textContent.toLowerCase().indexOf(v)<0);}});}});}})();
</script>
</body></html>
"""


def show(d, only=None, plain=False):
    for c in d["courses"]:
        if only and c["id"] != only:
            continue
        ls = c["lessons"]
        if c["title"] is None:
            print(f"{c['id']}  (미정)")
            continue
        note = f"  — {c['note']}" if c.get("note") else ""
        free = "  [강 수 자유]" if c.get("lesson_count") is None else ""
        head = f"{c['id']}  {c['title']}{note}{free}"
        if not ls:
            print(head + "\n  (목차 미정)\n")
            continue
        if not plain:
            cnt = {s: sum(1 for l in ls if l[s] != "none") for s in SLOTS}
            head += "   [" + " | ".join(f"{SLOT_KO[s]} {cnt[s]}/{len(ls)}" for s in SLOTS) + "]"
        print(head)
        for i, l in enumerate(ls, 1):
            line = f"  {i:02d} {l['id'][-3:]}  {l['title']}"
            if not plain:
                if l.get("source"):
                    line += f"   교재: {l['source']['book']} {l['source']['chapter']}"
                line += "   " + " ".join(f"{SLOT_KO[s][0]}{MARK[l[s]]}" for s in SLOTS)
            print(line)
        print()


def main():
    ap = argparse.ArgumentParser(description="강의 구조 원본 관리")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("validate")
    p = sub.add_parser("show"); p.add_argument("course", nargs="?"); p.add_argument("--plain", action="store_true")
    p = sub.add_parser("rename"); p.add_argument("id"); p.add_argument("title")
    p = sub.add_parser("move"); p.add_argument("id")
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--before"); g.add_argument("--after")
    p = sub.add_parser("source"); p.add_argument("id"); p.add_argument("book", nargs="?"); p.add_argument("chapter", nargs="?"); p.add_argument("--clear", action="store_true")
    p = sub.add_parser("status"); p.add_argument("id"); p.add_argument("slot", choices=SLOTS); p.add_argument("value", choices=STATUS)
    p = sub.add_parser("add"); p.add_argument("course"); p.add_argument("title"); p.add_argument("--after")
    p = sub.add_parser("remove"); p.add_argument("id")
    p = sub.add_parser("count"); p.add_argument("course"); p.add_argument("value")
    sub.add_parser("html")
    a = ap.parse_args()

    d = load()
    if a.cmd == "validate":
        errs = validate(d)
        if errs:
            print("\n".join("  - " + e for e in errs)); sys.exit(1)
        n = sum(len(c["lessons"]) for c in d["courses"])
        filled = sum(1 for c in d["courses"] if c["title"])
        print(f"통과: 과목 {COURSES}개 중 {filled}개 확정, 강 {n}개")
    elif a.cmd == "show":
        show(d, a.course, a.plain)
    elif a.cmd == "rename":
        c, l, _ = find(d, a.id)
        tgt = l if l else c
        old, tgt["title"] = tgt["title"], a.title
        save(d); print(f"{a.id}: '{old}' → '{a.title}'")
    elif a.cmd == "move":
        c, l, i = find(d, a.id)
        if l is None:
            sys.exit("강만 옮길 수 있다")
        ref = a.before or a.after
        c2, l2, j = find(d, ref)
        if c2 is not c:
            sys.exit("다른 과목으로는 옮길 수 없다. ID 에 과목이 들어 있어 새 강으로 만들어야 한다")
        c["lessons"].pop(i)
        j = next(k for k, x in enumerate(c["lessons"]) if x["id"] == ref)
        c["lessons"].insert(j if a.before else j + 1, l)
        save(d); print(f"{a.id} 를 {ref} {'앞' if a.before else '뒤'}으로 옮겼다")
    elif a.cmd == "source":
        c, l, _ = find(d, a.id)
        if l is None:
            sys.exit("강에만 교재 기준을 붙인다")
        if a.clear:
            l["source"] = None
        elif a.book and a.chapter:
            l["source"] = {"book": a.book, "chapter": a.chapter}
        else:
            sys.exit("교재명과 장을 함께 적거나 --clear 를 쓴다")
        save(d); print(f"{a.id}: 교재 기준 = {l['source']}")
    elif a.cmd == "add":
        c, l, _ = find(d, a.course)
        if l is not None:
            sys.exit("과목 ID 를 적는다(예: C09)")
        if c["title"] is None:
            sys.exit(f"{c['id']} 는 아직 이름이 없다. 먼저 rename {c['id']} \"이름\"")
        n = c["next_no"]
        if n > 99:
            sys.exit("강 번호가 99를 넘는다")
        new = {"id": f"{c['id']}-L{n:02d}", "title": a.title, "source": None,
               "slides": "none", "notes": "none", "lecture": "none"}
        c["next_no"] = n + 1
        if a.after:
            c2, l2, j = find(d, a.after)
            if c2 is not c or l2 is None:
                sys.exit("--after 는 같은 과목의 강이어야 한다")
            c["lessons"].insert(j + 1, new)
        else:
            c["lessons"].append(new)
        save(d); print(f"추가: {new['id']} {a.title}")
    elif a.cmd == "remove":
        c, l, i = find(d, a.id)
        if l is None:
            sys.exit("강만 지울 수 있다")
        c["lessons"].pop(i)
        save(d); print(f"삭제: {a.id} {l['title']} (이 ID 는 다시 쓰지 않는다)")
    elif a.cmd == "count":
        c, l, _ = find(d, a.course)
        if l is not None:
            sys.exit("과목 ID 를 적는다")
        if a.value == "free":
            c["lesson_count"] = None
        elif a.value.isdigit():
            c["lesson_count"] = int(a.value)
        else:
            sys.exit("30 같은 숫자나 free 를 쓴다")
        save(d); print(f"{c['id']}: 강 수 규칙 = {c['lesson_count'] if c['lesson_count'] is not None else '자유'}")
    elif a.cmd == "html":
        VIEW.write_text(render_html(d), encoding="utf-8"); print(f"작성: {VIEW.name}")
    elif a.cmd == "status":
        c, l, _ = find(d, a.id)
        if l is None:
            sys.exit("강에만 자료 상태를 붙인다")
        l[a.slot] = a.value
        save(d); print(f"{a.id}: {SLOT_KO[a.slot]} = {STATUS_KO[a.value]}")


if __name__ == "__main__":
    main()
