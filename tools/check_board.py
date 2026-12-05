#!/usr/bin/env python3
"""판서 SVG 의 글자 겹침·캔버스 이탈 검사. 하나라도 있으면 종료 코드 1.

브라우저(Chromium)에서 모든 <text> 의 실제 상자를 재어
  1) 글자끼리 겹치는지  2) 캔버스 밖으로 나가는지  3) 글자가 선·도형 위를 가르는지(선 교차는 경고)
를 본다. 사용: python3 tools/check_board.py lessons/C01-L01/assets/*.svg
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

CHROME = "/opt/pw-browsers/chromium-1243/chrome-linux64/chrome"
JS = """
() => {
  const svg = document.querySelector('svg');
  const vb = svg.viewBox.baseVal;
  const T = [...svg.querySelectorAll('text')].map(t => {
    const b = t.getBBox(); const m = t.getCTM();
    // 회전이 없는 경우만 쓰므로 bbox 를 그대로 쓴다
    return {s: t.textContent, x: b.x, y: b.y, w: b.width, h: b.height};
  });
  const num = (e, a) => parseFloat(e.getAttribute(a));
  const LN = [...svg.querySelectorAll('line')].map(e => ({x1: num(e,'x1'), y1: num(e,'y1'), x2: num(e,'x2'), y2: num(e,'y2')}));
  const RC = [...svg.querySelectorAll('rect')].slice(2).map(e => ({x: num(e,'x'), y: num(e,'y'), w: num(e,'width'), h: num(e,'height')}));
  const CI = [...svg.querySelectorAll('circle')].map(e => ({x: num(e,'cx'), y: num(e,'cy'), r: num(e,'r')}));
  return {W: vb.width, H: vb.height, T, LN, RC, CI};
}
"""


def inter(a, b, pad=-1.0):
    return (a["x"] < b["x"] + b["w"] + pad and b["x"] < a["x"] + a["w"] + pad and
            a["y"] < b["y"] + b["h"] + pad and b["y"] < a["y"] + a["h"] + pad)


def inside(a, R, m):
    return (a["x"] >= R["x"] + m and a["y"] >= R["y"] + m and
            a["x"] + a["w"] <= R["x"] + R["w"] - m and a["y"] + a["h"] <= R["y"] + R["h"] - m)


def outside(a, R, m):
    return not inter(a, {"x": R["x"] - m, "y": R["y"] - m, "w": R["w"] + 2 * m, "h": R["h"] + 2 * m}, 0)


def corner_cross(a, c):
    """글자 상자의 네 모서리 중 일부는 원 안, 일부는 원 밖이면 테두리를 가로지른다."""
    pts = [(a["x"], a["y"]), (a["x"] + a["w"], a["y"]), (a["x"], a["y"] + a["h"]), (a["x"] + a["w"], a["y"] + a["h"])]
    ins = [((x - c["x"]) ** 2 + (y - c["y"]) ** 2) < (c["r"] - 1.5) ** 2 for x, y in pts]
    outs = [((x - c["x"]) ** 2 + (y - c["y"]) ** 2) > (c["r"] + 1.5) ** 2 for x, y in pts]
    return any(outs) and (any(ins) or (min(abs(x - c["x"]) for x, _ in pts) < c["r"]
                                         and not any(ins) and a["x"] < c["x"] < a["x"] + a["w"]
                                         and a["y"] < c["y"] < a["y"] + a["h"]))


def seg_hits(l, a):
    """선분과 직사각형이 만나는가(Liang–Barsky)."""
    x1, y1, x2, y2 = l["x1"], l["y1"], l["x2"], l["y2"]
    dx, dy = x2 - x1, y2 - y1
    p = [-dx, dx, -dy, dy]
    q = [x1 - a["x"], a["x"] + a["w"] - x1, y1 - a["y"], a["y"] + a["h"] - y1]
    u0, u1 = 0.0, 1.0
    for pi, qi in zip(p, q):
        if pi == 0:
            if qi < 0:
                return False
        else:
            t = qi / pi
            if pi < 0:
                u0 = max(u0, t)
            else:
                u1 = min(u1, t)
    return u0 <= u1


def check(page, f):
    page.goto("file://" + str(Path(f).resolve()))
    d = page.evaluate(JS)
    errs = []
    T = d["T"]
    for t in T:
        # 글자 상자는 위아래 여백이 넉넉하므로 실제 글자 높이(약 70%)만 쓴다
        t["y"] += t["h"] * 0.18; t["h"] *= 0.66
        if t["x"] < 4 or t["y"] < 4 or t["x"] + t["w"] > d["W"] - 4 or t["y"] + t["h"] > d["H"] - 4:
            errs.append(f"캔버스 이탈: '{t['s']}'")
    for i in range(len(T)):
        for j in range(i + 1, len(T)):
            if inter(T[i], T[j]):
                errs.append(f"글자 겹침: '{T[i]['s']}' × '{T[j]['s']}'")
    for t in T:
        box = {"x": t["x"] - 1, "y": t["y"], "w": t["w"] + 2, "h": t["h"]}
        # 선분이 글자 상자를 지나가는가
        for l in d["LN"]:
            if seg_hits(l, box):
                errs.append(f"선이 글자를 가름: '{t['s']}'")
                break
        # 상자 테두리가 글자를 가로지르는가(글자가 상자 안에 완전히 있거나 밖에 있어야 한다)
        for r in d["RC"]:
            R = {"x": r["x"], "y": r["y"], "w": r["w"], "h": r["h"]}
            if inter(box, R, 0) and not inside(box, R, 1.5) and not outside(box, R, 1.5):
                errs.append(f"상자 테두리가 글자를 가름: '{t['s']}'")
                break
        for c in d["CI"]:
            R = {"x": c["x"] - c["r"], "y": c["y"] - c["r"], "w": 2 * c["r"], "h": 2 * c["r"]}
            if c["r"] > 14 and inter(box, R, 0) and not inside(box, R, 0) and corner_cross(box, c):
                errs.append(f"원 테두리가 글자를 가름: '{t['s']}'")
                break
    return errs


def main():
    files = sys.argv[1:]
    bad = 0
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1000, "height": 700})
        for f in files:
            e = check(page, f)
            if e:
                bad += 1
                print(f"실패 {Path(f).name}")
                for x in e:
                    print("   - " + x)
        b.close()
    print(f"검사 {len(files)}개, 실패 {bad}개")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
