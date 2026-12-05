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
  python3 tools/structure.py apply patch.json                (편집 페이지가 만든 패치 반영)
  python3 tools/structure.py html                            (확인·편집 페이지 다시 만들기)

저장할 때마다 관리자 페이지(admin/<슬러그>/index.html)가 원본에서 다시 만들어진다.
원본과 어긋날 수 없다.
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
# 관리자 페이지의 위치. 어디에서도 링크하지 않으며 검색 노출을 막는다.
# 접근은 주소를 아는 것으로만 이루어지고, 저장소가 공개이므로 이 주소는 보안이
# 아니라 눈에 띄지 않게 하는 장치일 뿐이다. 실제 보호는 이 페이지에 쓰기 경로가
# 없다는 점에서 나온다: 고친 내용은 패치를 대화에 붙여 넣어야 저장소에 들어간다.
ADMIN_SLUG = "ce51ea2f67fdb19a"
VIEW = ROOT / "admin" / ADMIN_SLUG / "index.html"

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
                and src["book"].strip() and src["chapter"].strip()
            ):
                errs.append(f"{lid}: source 는 null 이거나 비어 있지 않은 book·chapter 여야 한다")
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
    VIEW.parent.mkdir(parents=True, exist_ok=True)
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


TEMPLATE = ROOT / "tools" / "structure_editor.html"


def digest_of(d):
    """원본의 짧은 지문. 페이지·패치가 어느 판에서 나왔는지 맞춰 볼 때 쓴다."""
    raw = json.dumps(d, ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()[:8]


def render_html(d):
    """원본에서 확인·편집 페이지를 만든다. 데이터는 페이지 안에 들어 있다."""
    digest = digest_of(d)
    payload = json.dumps({"digest": digest, "data": d}, ensure_ascii=False).replace("</", "<\\/")
    return (TEMPLATE.read_text(encoding="utf-8")
            .replace("__PAYLOAD__", payload).replace("__DIGEST__", digest))


def apply_patch(d, patch, force=False):
    """페이지가 만든 변경 패치를 원본에 반영한다. 검증은 save() 가 한다."""
    cur = digest_of(d)
    if patch.get("base") != cur and not force:
        sys.exit(f"패치가 만들어진 뒤 원본이 바뀌었다(패치 {patch.get('base')}, 현재 {cur}). "
                 "페이지를 새로 열어 다시 만들거나 --force 로 반영한다.")
    log = []
    for cid, P in patch.get("courses", {}).items():
        c, l, _ = find(d, cid)
        if l is not None:
            sys.exit(f"{cid}: 과목 ID 가 아니다")
        if "title" in P:
            log.append(f"{cid} 과목 이름: {c['title']} → {P['title']}")
            c["title"] = P["title"]
        if "note" in P:
            c["note"] = P["note"]
            log.append(f"{cid} 부제 → {P['note']}")
        by_id = {x["id"]: x for x in c["lessons"]}
        for lid, ch in P.get("lessons", {}).items():
            if lid not in by_id:
                sys.exit(f"{lid}: 없는 강이다")
            if "title" in ch:
                log.append(f"{lid} 제목: {by_id[lid]['title']} → {ch['title']}")
                by_id[lid]["title"] = ch["title"]
            if "source" in ch:
                by_id[lid]["source"] = ch["source"]
                log.append(f"{lid} 교재 → {ch['source']}")
        gone = set(P.get("remove", []))
        for lid in gone:
            if lid not in by_id:
                sys.exit(f"{lid}: 없는 강이라 지울 수 없다")
            log.append(f"{lid} 삭제: {by_id[lid]['title']}")
        adds = {a["tmp"]: a for a in P.get("add", [])}
        order = P.get("order")
        if order is None:
            order = [x["id"] for x in c["lessons"] if x["id"] not in gone] + ["tmp:" + k for k in adds]
        rest = {k: v for k, v in by_id.items() if k not in gone}
        new_list, used = [], set()
        for key in order:
            if key.startswith("tmp:"):
                a = adds.get(key[4:])
                if a is None:
                    sys.exit(f"{cid}: order 의 {key} 가 add 에 없다")
                n = c["next_no"]
                if n > 99:
                    sys.exit("강 번호가 99를 넘는다")
                lesson = {"id": f"{cid}-L{n:02d}", "title": a["title"], "source": a.get("source"),
                          "slides": "none", "notes": "none", "lecture": "none"}
                c["next_no"] = n + 1
                new_list.append(lesson); used.add(key)
                log.append(f"{lesson['id']} 추가: {a['title']}")
            else:
                if key not in rest or key in used:
                    sys.exit(f"{cid}: order 의 {key} 가 없거나 두 번 나온다")
                new_list.append(rest[key]); used.add(key)
        if set(rest) - used or len(adds) != sum(1 for k in used if k.startswith("tmp:")):
            sys.exit(f"{cid}: order 가 남은 강을 모두 담지 않았다")
        if [x["id"] for x in new_list] != [x["id"] for x in c["lessons"]]:
            log.append(f"{cid} 순서 반영")
        c["lessons"] = new_list
    return log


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
    p = sub.add_parser("apply"); p.add_argument("file"); p.add_argument("--force", action="store_true")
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
    elif a.cmd == "apply":
        raw = sys.stdin.read() if a.file == "-" else Path(a.file).read_text(encoding="utf-8")
        log = apply_patch(d, json.loads(raw), a.force)
        save(d)
        print(f"반영 {len(log)}건:")
        for x in log:
            print("  - " + x)
    elif a.cmd == "html":
        VIEW.parent.mkdir(parents=True, exist_ok=True)
        VIEW.write_text(render_html(d), encoding="utf-8"); print(f"작성: {VIEW.relative_to(ROOT)}")
    elif a.cmd == "status":
        c, l, _ = find(d, a.id)
        if l is None:
            sys.exit("강에만 자료 상태를 붙인다")
        l[a.slot] = a.value
        save(d); print(f"{a.id}: {SLOT_KO[a.slot]} = {STATUS_KO[a.value]}")


if __name__ == "__main__":
    main()
