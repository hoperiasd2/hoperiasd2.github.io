#!/usr/bin/env python3
"""강의 슬라이드(.pptx) 제작용 작은 라이브러리.

모든 도식은 PPT 안의 도형으로 직접 그린다(편집 가능, 외부 그림·교재 이미지 없음).
슬라이드는 강의록(notes/*.md)과 같은 내용을 가르치는 용도이며, 저장소에는 보관만 하고
사이트(index.html)에서 내려받기 링크를 달지 않는다.
"""
import math
import re

from lxml import etree
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

FONT = "맑은 고딕"
W, H = 13.333, 7.5


def rgb(h):
    h = h.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


COL = dict(
    navy="1F3A5F", teal="1B7F8C", sky="DCEEF5", gold="C98A00", paleg="FFF4D6",
    red="C0392B", palr="FBE3DF", green="2E8B57", palgr="DDF1E4", violet="6C4AB6",
    palv="E9E2F7", gray="5F6B76", lgray="EEF1F4", mid="B8C2CC", ink="1D2733",
    white="FFFFFF", orange="E07B20", palo="FCE9D6",
)


def C(name):
    return rgb(COL.get(name, name))


class Deck:
    def __init__(self, code, course):
        self.prs = Presentation()
        self.prs.slide_width = Inches(W)
        self.prs.slide_height = Inches(H)
        self.blank = self.prs.slide_layouts[6]
        self.code, self.course = code, course
        self.n = 0

    # ---------- 기본 도형 ----------
    def _runs(self, p, text, size, color, bold=False, italic=False):
        """**굵게** 와 [[강조]] 표기를 해석해 run 으로 넣는다."""
        parts = re.split(r"(\*\*.+?\*\*|\[\[.+?\]\])", text)
        for part in parts:
            if not part:
                continue
            r = p.add_run()
            b, c = bold, color
            if part.startswith("**"):
                part, b = part[2:-2], True
            elif part.startswith("[["):
                part, b, c = part[2:-2], True, C("teal")
            r.text = part
            f = r.font
            f.name, f.size, f.bold, f.italic = FONT, Pt(size), b, italic
            f.color.rgb = c
            rPr = r._r.get_or_add_rPr()
            for tag in ("a:ea", "a:cs"):
                e = etree.SubElement(rPr, qn(tag))
                e.set("typeface", FONT)

    def text(self, s, x, y, w, h, text, size=18, color="ink", bold=False, align="l",
             anchor="t", italic=False):
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.05)
        tf.margin_top = tf.margin_bottom = Inches(0.03)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        for i, line in enumerate(text.split("\n")):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
            self._runs(p, line, size, C(color), bold, italic)
        return tb

    def box(self, s, x, y, w, h, text="", fill="sky", line=None, size=16, color="ink",
            bold=False, shape="round", align="c", anchor="m", lw=1.25):
        shp = {"round": MSO_SHAPE.ROUNDED_RECTANGLE, "rect": MSO_SHAPE.RECTANGLE,
               "oval": MSO_SHAPE.OVAL, "hex": MSO_SHAPE.HEXAGON, "chev": MSO_SHAPE.CHEVRON,
               "pent": MSO_SHAPE.PENTAGON, "tri": MSO_SHAPE.ISOSCELES_TRIANGLE}[shape]
        b = s.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
        if shape == "round":
            b.adjustments[0] = 0.12
        if fill:
            b.fill.solid()
            b.fill.fore_color.rgb = C(fill)
        else:
            b.fill.background()
        if line:
            b.line.color.rgb = C(line)
            b.line.width = Pt(lw)
        else:
            b.line.fill.background()
        b.shadow.inherit = False
        tf = b.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.06)
        tf.margin_top = tf.margin_bottom = Inches(0.03)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
        if text:
            for i, line_ in enumerate(text.split("\n")):
                p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
                p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
                self._runs(p, line_, size, C(color), bold)
        return b

    def line(self, s, x1, y1, x2, y2, color="gray", w=2, arrow=False, dash=False, both=False):
        c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
        c.line.color.rgb = C(color)
        c.line.width = Pt(w)
        ln = c.line._get_or_add_ln()
        if dash:
            d = etree.SubElement(ln, qn("a:prstDash"))
            d.set("val", "dash")
        if both:
            e = etree.SubElement(ln, qn("a:headEnd"))
            e.set("type", "triangle")
        if arrow:
            e = etree.SubElement(ln, qn("a:tailEnd"))
            e.set("type", "triangle")
        return c

    def poly(self, s, pts, color="navy", w=3, fill=None):
        """pts: [(x,y)...] 인치. 열린 꺾은선(곡선 근사)."""
        sc = 914400
        fb = s.shapes.build_freeform(int(pts[0][0] * sc), int(pts[0][1] * sc))
        fb.add_line_segments([(int(x * sc), int(y * sc)) for x, y in pts[1:]], close=bool(fill))
        shp = fb.convert_to_shape()
        shp.line.color.rgb = C(color)
        shp.line.width = Pt(w)
        if fill:
            shp.fill.solid()
            shp.fill.fore_color.rgb = C(fill)
        else:
            shp.fill.background()
        shp.shadow.inherit = False
        return shp

    def circle(self, s, cx, cy, r, fill="sky", line=None, text="", size=14, color="ink", bold=False):
        return self.box(s, cx - r, cy - r, 2 * r, 2 * r, text, fill=fill, line=line, size=size,
                        color=color, bold=bold, shape="oval")

    # ---------- 슬라이드 틀 ----------
    def _frame(self, title, kicker=None):
        s = self.prs.slides.add_slide(self.blank)
        self.n += 1
        bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(0.22), Inches(H))
        bar.fill.solid(); bar.fill.fore_color.rgb = C("teal"); bar.line.fill.background()
        if kicker:
            self.text(s, 0.55, 0.22, 10, 0.3, kicker, size=12, color="teal", bold=True)
        self.text(s, 0.55, 0.45, 12.2, 0.85, title, size=28, color="navy", bold=True, anchor="m")
        ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(0.6), Inches(1.32), Inches(12.75), Inches(1.32))
        ln.line.color.rgb = C("mid"); ln.line.width = Pt(1)
        self.text(s, 0.55, 7.1, 8, 0.3, f"{self.code} · {self.course}", size=10, color="gray")
        self.text(s, 12.0, 7.1, 0.8, 0.3, str(self.n), size=10, color="gray", align="r")
        return s

    def cover(self, kicker, title, sub, meta):
        s = self.prs.slides.add_slide(self.blank)
        self.n += 1
        bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(H))
        bg.fill.solid(); bg.fill.fore_color.rgb = C("navy"); bg.line.fill.background()
        acc = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.3), Inches(0.12), Inches(2.2))
        acc.fill.solid(); acc.fill.fore_color.rgb = C("gold"); acc.line.fill.background()
        self.text(s, 1.15, 1.7, 11, 0.5, kicker, size=18, color="F2C94C", bold=True)
        self.text(s, 1.15, 2.3, 11.2, 1.7, title, size=40, color="white", bold=True, anchor="m")
        self.text(s, 1.15, 4.05, 11, 0.6, sub, size=20, color="DCEEF5")
        self.text(s, 1.15, 6.4, 11, 0.5, meta, size=14, color="B8C2CC")
        return s

    def section(self, num, title, sub=""):
        s = self.prs.slides.add_slide(self.blank)
        self.n += 1
        bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(W), Inches(H))
        bg.fill.solid(); bg.fill.fore_color.rgb = C("teal"); bg.line.fill.background()
        self.text(s, 1.0, 2.4, 3, 1.6, num, size=80, color="white", bold=True, anchor="m")
        self.text(s, 3.2, 2.5, 9.5, 1.0, title, size=36, color="white", bold=True, anchor="m")
        if sub:
            self.text(s, 3.2, 3.6, 9.5, 1.2, sub, size=18, color="E6F4F6")
        return s

    def bullets(self, s, x, y, w, h, items, size=19, color="ink", gap=7):
        """items: 문자열 또는 (수준, 문자열). 수준 0=•, 1=–."""
        tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.05)
        first = True
        for it in items:
            lvl, t = (it if isinstance(it, tuple) else (0, it))
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.space_after = Pt(gap)
            sz = size - 2 * lvl
            self._runs(p, t, sz, C(color))
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(0.28 + 0.3 * lvl))))
            pPr.set("indent", str(-int(Inches(0.26))))
            bu = etree.SubElement(pPr, qn("a:buChar"))
            bu.set("char", "•" if lvl == 0 else "–")
        return tb

    def slide(self, title, items=None, kicker=None, size=20):
        s = self._frame(title, kicker)
        if items:
            self.bullets(s, 0.6, 1.55, 12.1, 5.4, items, size=size)
        return s

    def table(self, s, x, y, w, header, rows, widths=None, size=14, hsize=None, rowh=0.42, hfill="navy"):
        nr, nc = len(rows) + 1, len(header)
        shp = s.shapes.add_table(nr, nc, Inches(x), Inches(y), Inches(w), Inches(rowh * nr))
        tbl = shp.table
        tblPr = tbl._tbl.tblPr
        for a in ("bandRow", "firstRow"):
            tblPr.set(a, "0")
        sid = tblPr.find(qn("a:tableStyleId"))
        if sid is not None:
            sid.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # No Style, Table Grid
        widths = widths or [w / nc] * nc
        tot = sum(widths)
        for j, cw in enumerate(widths):
            tbl.columns[j].width = Inches(w * cw / tot)
        for i in range(nr):
            tbl.rows[i].height = Inches(rowh)
        for j, h_ in enumerate(header):
            c = tbl.cell(0, j)
            c.fill.solid(); c.fill.fore_color.rgb = C(hfill)
            c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame; tf.word_wrap = True
            self._runs(tf.paragraphs[0], h_, hsize or size, C("white"), True)
        for i, row in enumerate(rows, 1):
            for j, v in enumerate(row):
                c = tbl.cell(i, j)
                c.fill.solid(); c.fill.fore_color.rgb = C("white" if i % 2 else "lgray")
                c.vertical_anchor = MSO_ANCHOR.MIDDLE
                c.margin_left = c.margin_right = Inches(0.07)
                tf = c.text_frame; tf.word_wrap = True
                self._runs(tf.paragraphs[0], v, size, C("ink"), j == 0)
        return shp

    def callout(self, s, x, y, w, h, title, body, fill="paleg", edge="gold", size=15):
        self.box(s, x, y, w, h, "", fill=fill, line=edge, shape="round")
        self.text(s, x + 0.12, y + 0.07, w - 0.24, 0.4, title, size=size + 1, color=edge if edge != "gold" else "gold", bold=True)
        self.text(s, x + 0.12, y + 0.5, w - 0.24, h - 0.55, body, size=size)

    def notes(self, s, text):
        s.notes_slide.notes_text_frame.text = text

    def save(self, path):
        self.prs.save(path)


def bohr(deck, s, cx, cy, symbol, shells, charge="", r0=0.42, dr=0.3, nucleus_color="red", edots=0.05):
    """간단한 Bohr 모형. shells: 껍질별 전자 수 리스트."""
    for k, n in enumerate(shells, 1):
        r = r0 + dr * (k - 1) + 0.02
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - r), Inches(cy - r), Inches(2 * r), Inches(2 * r))
        o.fill.background(); o.line.color.rgb = C("mid"); o.line.width = Pt(1.25)
        o.shadow.inherit = False
        for i in range(n):
            a = 2 * math.pi * i / max(n, 1) + k
            ex, ey = cx + r * math.cos(a), cy + r * math.sin(a)
            deck.circle(s, ex, ey, 0.055, fill="teal")
    deck.circle(s, cx, cy, r0 - 0.07, fill=nucleus_color, text=symbol + charge, size=12, color="white", bold=True)
