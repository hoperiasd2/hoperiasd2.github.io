#!/usr/bin/env python3
"""강의 구조 원본 data/structure.json 을 검증·조회·수정한다.

이 파일이 사이트의 유일한 원본이다. 과목, 강, 순서, 제목, 자료 상태가
모두 여기에 있고, 사이트의 모든 페이지는 이 파일에서만 나온다.

규칙을 어기는 수정은 저장하지 않는다.
  - 과목 10개(C01~C10). 제목이 null 인 과목은 아직 정하지 않은 과목이며 강이 없다.
  - 제목이 있는 과목은 강이 정확히 30개.
  - ID 는 한 번 정하면 바꾸지 않는다. 제목과 순서만 바뀐다.

사용:
  python3 tools/structure.py validate
  python3 tools/structure.py show [C03] [--plain]
  python3 tools/structure.py rename C03-L07 "새 제목"      (강 또는 과목)
  python3 tools/structure.py move C03-L08 --before C03-L02   (같은 과목 안에서)
  python3 tools/structure.py source C03-L07 "교재명" "장"    (--clear 로 비움)
  python3 tools/structure.py status C03-L07 slides draft     (slides|notes|lecture)
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "structure.json"

COURSES = 10
LESSONS = 30
SLOTS = ("slides", "notes", "lecture")
STATUS = ("none", "draft", "edited", "final")
SLOT_KO = {"slides": "슬라이드", "notes": "정리", "lecture": "강의록"}
STATUS_KO = {"none": "없음", "draft": "초안", "edited": "수정본", "final": "확정"}
MARK = {"none": "○", "draft": "◐", "edited": "◑", "final": "●"}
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
        if title is None:
            if lessons:
                errs.append(f"{cid}: 제목이 null 인 과목에는 강이 없어야 한다")
            continue
        if not isinstance(title, str) or not title.strip():
            errs.append(f"{cid}: 제목이 비어 있다")
        if len(lessons) != LESSONS:
            errs.append(f"{cid} {title}: 강은 정확히 {LESSONS}개여야 한다(현재 {len(lessons)}개)")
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


def show(d, only=None, plain=False):
    for c in d["courses"]:
        if only and c["id"] != only:
            continue
        ls = c["lessons"]
        if c["title"] is None:
            print(f"{c['id']}  (미정)")
            continue
        note = f"  — {c['note']}" if c.get("note") else ""
        head = f"{c['id']}  {c['title']}{note}"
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
    elif a.cmd == "status":
        c, l, _ = find(d, a.id)
        if l is None:
            sys.exit("강에만 자료 상태를 붙인다")
        l[a.slot] = a.value
        save(d); print(f"{a.id}: {SLOT_KO[a.slot]} = {STATUS_KO[a.value]}")


if __name__ == "__main__":
    main()
