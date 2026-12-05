#!/usr/bin/env python3
"""화이트보드 판서 풍의 SVG 그림을 그리는 공용 도구.

원칙
  · 흰 바탕. 펜은 검정(k)·빨강(r)·초록(g)·파랑(b) 4색만 쓴다. 질감·그림자·필터 없음.
  · 글씨는 단정한 인쇄체(산세리프). 그림 안의 글자는 영어 라벨만 쓴다.
  · 선은 일정한 굵기, 도형은 단순하게. 정보는 도식과 트리(들여쓴 목록)로 담는다.
"""
import html
import math

PEN = {"k": "#1b1b1f", "r": "#d62828", "g": "#1e8a3c", "b": "#1d5fc4"}
FONT = ('"Helvetica Neue","Segoe UI","Noto Sans","Apple SD Gothic Neo","Malgun Gothic",Arial,sans-serif')


def _e(s):
    return html.escape(str(s), quote=True)


def _tw(s, size, weight=600):
    """글자 폭의 대략값(밑줄·상자 크기 계산용)."""
    return len(s) * size * (0.58 if weight >= 600 else 0.54)


class Board:
    def __init__(self, uid, w=900, h=560):
        self.uid, self.w, self.h = uid, w, h
        self.parts = []

    # ---- 글자 ---------------------------------------------------------
    def text(self, x, y, s, size=16, c="k", anchor="start", weight=500, italic=False, rot=0):
        tr = f' transform="rotate({rot} {x} {y})"' if rot else ""
        st = ' font-style="italic"' if italic else ""
        self.parts.append(
            f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{PEN[c]}" text-anchor="{anchor}" '
            f'font-weight="{weight}"{st}{tr}>{_e(s)}</text>')

    def title(self, s, sub=None):
        self.text(28, 40, s, 26, "k", "start", 700)
        self.line(28, 50, 28 + _tw(s, 26, 700) * 0.92, 50, "b", 3)
        if sub:
            self.text(28, 74, sub, 15, "b", "start", 500, italic=True)

    # ---- 선과 도형 ----------------------------------------------------
    def line(self, x1, y1, x2, y2, c="k", w=2.5, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{PEN[c]}" '
            f'stroke-width="{w}" stroke-linecap="round"{d}/>')

    def path(self, d, c="k", w=2.5, fill=None, dash=None, opacity=0.13):
        f = PEN[fill] if fill else "none"
        fo = f' fill-opacity="{opacity}"' if fill else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<path d="{d}" fill="{f}"{fo} stroke="{PEN[c]}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round"{da}/>')

    def circle(self, x, y, r, c="k", w=2.5, fill=None, dash=None, opacity=0.13):
        f = PEN[fill] if fill else "none"
        fo = f' fill-opacity="{opacity}"' if fill else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}"{fo} stroke="{PEN[c]}" stroke-width="{w}"{da}/>')

    def dot(self, x, y, r=4, c="k"):
        self.parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{PEN[c]}"/>')

    def ellipse(self, x, y, rx, ry, c="k", w=2.5, fill=None, opacity=0.13):
        f = PEN[fill] if fill else "none"
        fo = f' fill-opacity="{opacity}"' if fill else ""
        self.parts.append(
            f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{f}"{fo} stroke="{PEN[c]}" stroke-width="{w}"/>')

    def rect(self, x, y, w, h, c="k", sw=2.5, rx=6, fill=None, dash=None, opacity=0.13):
        f = PEN[fill] if fill else "none"
        fo = f' fill-opacity="{opacity}"' if fill else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="{rx}" fill="{f}"{fo} '
            f'stroke="{PEN[c]}" stroke-width="{sw}"{da}/>')

    def box(self, x, y, w, h, label, c="k", size=16, fill=None, weight=600, tc=None):
        """라벨이 든 상자. (x, y) 는 왼쪽 위."""
        self.rect(x, y, w, h, c, 2.5, 7, fill)
        self.text(x + w / 2, y + h / 2 + size * 0.35, label, size, tc or c, "middle", weight)

    def _head(self, x2, y2, a, c, head):
        p = [(x2, y2),
             (x2 - head * math.cos(a - 0.42), y2 - head * math.sin(a - 0.42)),
             (x2 - head * math.cos(a + 0.42), y2 - head * math.sin(a + 0.42))]
        pts = " ".join(f"{px:.1f},{py:.1f}" for px, py in p)
        self.parts.append(f'<polygon points="{pts}" fill="{PEN[c]}"/>')

    def arrow(self, x1, y1, x2, y2, c="k", w=2.5, head=11, dash=None, both=False):
        self.line(x1, y1, x2, y2, c, w, dash)
        a = math.atan2(y2 - y1, x2 - x1)
        self._head(x2, y2, a, c, head)
        if both:
            self._head(x1, y1, a + math.pi, c, head)

    def curve(self, x1, y1, cx, cy, x2, y2, c="k", w=2.5, head=11, arrow=True, dash=None):
        self.path(f"M{x1} {y1} Q{cx} {cy} {x2} {y2}", c, w, dash=dash)
        if arrow:
            self._head(x2, y2, math.atan2(y2 - cy, x2 - cx), c, head)

    def eq_arrow(self, x1, x2, y, c="k", w=2.2, head=9):
        """가역 반응 ⇌ 기호."""
        self.arrow(x1, y - 4, x2, y - 4, c, w, head)
        self.arrow(x2, y + 4, x1, y + 4, c, w, head)

    def brace(self, x, y1, y2, c="k", w=2.5, side=1):
        """세로 중괄호. side=1 이면 오른쪽으로 볼록."""
        m, k = (y1 + y2) / 2, 8 * side
        self.path(f"M{x} {y1} Q{x + k} {y1} {x + k} {y1 + 12} L{x + k} {m - 10} Q{x + k} {m} {x + 2 * k} {m} "
                  f"Q{x + k} {m} {x + k} {m + 10} L{x + k} {y2 - 12} Q{x + k} {y2} {x} {y2}", c, w)

    # ---- 트리(들여쓴 목록) -------------------------------------------------
    def tree(self, x, y, items, gap=25, size=16, step=26):
        """items: (단계, 글, 펜) 목록. 단계가 깊을수록 오른쪽으로 들여쓰고 꺾은선으로 잇는다."""
        last = {}
        for i, (lv, s, c) in enumerate(items):
            yy = y + i * gap
            xx = x + lv * step
            if lv > 0 and (lv - 1) in last:
                px, py = last[lv - 1]
                self.line(px + 6, py + 6, px + 6, yy - 5, c, 1.8)
                self.line(px + 6, yy - 5, xx - 4, yy - 5, c, 1.8)
            self.arrow(xx - 4, yy - 5, xx + 8, yy - 5, c, 1.8, 7) if lv == 0 else None
            self.text(xx + (12 if lv == 0 else 0), yy, s, size, c, "start", 500 if lv else 600)
            last[lv] = (xx, yy)
            for k in [k for k in last if k > lv]:
                del last[k]
        return y + len(items) * gap

    # ---- 분자 ----------------------------------------------------------
    def water(self, x, y, angle=0, s=1.0, label=False):
        """물 분자. O 는 (x, y), 두 H 의 가운데 방향이 angle(도)."""
        ro, rh, bond = 12 * s, 7 * s, 36 * s
        for sg in (-1, 1):
            a = math.radians(angle + sg * 52.25)
            hx, hy = x + bond * math.cos(a), y + bond * math.sin(a)
            ex, ey = x + ro * math.cos(a), y + ro * math.sin(a)   # O 원의 가장자리에서 시작
            self.line(ex, ey, hx - rh * math.cos(a), hy - rh * math.sin(a), "k", 2.2)
            self.circle(hx, hy, rh, "k", 2, "k", opacity=0.08)
        self.circle(x, y, ro, "r", 2.4, "r", opacity=0.15)
        if label:
            self.text(x, y + 5 * s, "O", 14 * s, "r", "middle", 700)

    def svg(self):
        body = "".join(self.parts)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" role="img" '
                f'font-family=\'{FONT}\'>\n<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>\n'
                f'<rect x="1" y="1" width="{self.w - 2}" height="{self.h - 2}" rx="8" fill="none" stroke="#c9ccd1" stroke-width="2"/>\n'
                f'{body}\n</svg>\n')
