#!/usr/bin/env python3
"""C01-L07 슬라이드: 유전, 유전자와 염색체 (교재 7장). 도식은 모두 직접 그린 도형."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L07", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line

PUR, WHT = "palv", "white"


def punnett(s, x, y, top, side, cells, cs=0.95, size=16, fills=None):
    """퍼네트 사각형. top/side: 배우자 라벨 리스트, cells: 2차원 문자열."""
    n, m = len(side), len(top)
    for j, t in enumerate(top):
        D.box(s, x + (j + 1) * cs, y, cs, 0.5, t, fill="sky", line="teal", size=size - 2, bold=True, shape="rect")
    for i, t in enumerate(side):
        D.box(s, x, y + 0.5 + i * cs * 0.6, cs, cs * 0.6, t, fill="sky", line="teal", size=size - 2, bold=True, shape="rect")
    for i in range(n):
        for j in range(m):
            f = fills[i][j] if fills else "lgray"
            D.box(s, x + (j + 1) * cs, y + 0.5 + i * cs * 0.6, cs, cs * 0.6, cells[i][j], fill=f, line="gray", size=size - 3, bold=True, shape="rect")


def person(s, x, y, male, aff=False, carrier=False, r=0.22):
    fill = "navy" if aff else ("paleg" if carrier else "white")
    if male:
        D.box(s, x - r, y - r, 2 * r, 2 * r, "", fill=fill, line="navy", shape="rect")
    else:
        D.circle(s, x, y, r, fill=fill, line="navy")
    if carrier:
        D.circle(s, x, y, 0.06, fill="navy")


D.cover("일반생물학 · 제7강", "유전, 유전자와\n염색체",
        "멘델 · 분리와 독립 · 가계도 · 성 연관 · 연관과 재조합 · 비멘델 양상 · 세균 접합", "Principles of Life 7장 범위")

D.slide("학습 목표", [
    "혼합 유전과 입자 유전의 차이, 멘델의 **실험 설계**를 설명한다",
    "**단성잡종 3:1**, 분리의 법칙, 검정교배, 퍼네트 사각형을 쓴다",
    "곱셈 법칙, **양성잡종 9:3:3:1**, 독립의 법칙과 연관을 설명한다",
    "**가계도**의 우성·열성·X 연관 양상과 감수분열 염색체 행동을 연결한다",
    "**성 연관 유전, 재조합 빈도, 유전자 지도**를 설명한다",
    "복대립·불완전/공동 우성·다면발현·상위성·양적 형질, **세균 접합**을 설명한다",
], kicker="OBJECTIVES", size=21)

D.section("1", "멘델의 유전 법칙", "완두 실험")

s = D.slide("혼합 유전 vs 입자 유전", kicker="7.1 유전 가설")
D.text(s, 0.6, 1.4, 5.8, 0.4, "혼합 유전", size=18, color="red", bold=True)
D.box(s, 0.7, 2.0, 1.4, 0.9, "보라", fill="palv", line="violet", size=16, bold=True)
D.text(s, 2.15, 2.1, 0.5, 0.6, "+", size=24, align="c")
D.box(s, 2.7, 2.0, 1.4, 0.9, "흰색", fill="white", line="gray", size=16, bold=True)
D.line(s, 4.2, 2.45, 4.9, 2.45, color="red", w=3, arrow=True)
D.box(s, 5.0, 2.0, 1.4, 0.9, "옅은\n보라", fill="palv", line="violet", size=13)
D.text(s, 0.6, 3.1, 5.8, 0.8, "섞이면 변이가 점점 사라질 것", size=14, color="gray")
D.text(s, 6.9, 1.4, 5.8, 0.4, "입자 유전 (멘델)", size=18, color="green", bold=True)
D.box(s, 7.0, 2.0, 1.4, 0.9, "W W", fill="palv", line="violet", size=16, bold=True)
D.box(s, 9.0, 2.0, 1.4, 0.9, "w w", fill="white", line="gray", size=16, bold=True)
D.line(s, 10.5, 2.45, 11.1, 2.45, color="green", w=3, arrow=True)
D.box(s, 11.15, 2.0, 1.6, 0.9, "W w → 다시\n나뉨", fill="palgr", line="green", size=11)
D.text(s, 6.9, 3.1, 5.8, 0.8, "입자는 섞이지 않고 그대로 전달", size=14, color="gray")
D.callout(s, 0.6, 4.4, 12.15, 2.4, "결정적 증거", "보라 × 흰색의 F₁은 모두 보라, 그런데 F₂에서 **흰색이 그대로 1/4 다시 나타난다**. 섞였다면 사라진 형질이 되돌아올 수 없다.", size=17)

s = D.slide("멘델의 실험 설계", kicker="7.2 과학적 방법")
for i, t in enumerate(["뚜렷하고 세기 쉬운 형질", "큰 집단", "짧은 세대 기간", "통제된 교배", "값싼 재배"]):
    D.circle(s, 1.2, 1.9 + i * 0.9, 0.3, fill="teal", text=str(i + 1), size=15, color="white", bold=True)
    D.text(s, 1.7, 1.65 + i * 0.9, 4.5, 0.6, t, size=16, anchor="m")
D.text(s, 0.6, 6.3, 5.8, 0.5, "좋은 연구 재료의 조건 → 완두", size=15, color="navy", bold=True)
D.box(s, 7.2, 1.7, 2.0, 1.0, "자가 수정\n(같은 꽃)", fill="palgr", line="green", size=13, bold=True)
D.box(s, 10.2, 1.7, 2.5, 1.0, "타가 수정\n(수술 제거 + 다른 꽃가루)", fill="palo", line="orange", size=12, bold=True)
D.table(s, 7.2, 3.1, 5.55, ["용어", "예"], [["형질 (character)", "꽃 색깔"], ["특성 (trait)", "보라색 꽃"], ["P → F₁ → F₂", "부모 → 자식 → 손자 세대"], ["순종", "여러 세대 자가 수정으로 확보"]], widths=[2.3, 3.25], size=13, rowh=0.6)

s = D.slide("단성잡종 교배: 3 : 1", kicker="7.3 첫 번째 실험")
D.box(s, 0.7, 1.7, 2.4, 0.9, "P: 보라 WW\n×  흰색 ww", fill="paleg", line="gold", size=13, bold=True)
D.line(s, 3.2, 2.15, 4.1, 2.15, color="red", w=3, arrow=True)
D.box(s, 4.2, 1.7, 2.4, 0.9, "F₁: Ww\n모두 보라", fill="palv", line="violet", size=14, bold=True)
D.line(s, 6.7, 2.15, 7.6, 2.15, color="red", w=3, arrow=True); D.text(s, 6.5, 1.65, 1.3, 0.4, "자가 수정", size=11, color="red", align="c")
D.box(s, 7.7, 1.7, 5.05, 0.9, "F₂: 보라 3/4 : 흰색 1/4 (약 3 : 1)", fill="palgr", line="green", size=15, bold=True)
punnett(s, 0.8, 3.0, ["W", "w"], ["W", "w"], [["WW", "Ww"], ["Ww", "ww"]], cs=1.1, size=16, fills=[["palv", "palv"], ["palv", "white"]])
D.table(s, 4.8, 3.0, 7.95, ["유전자형", "표현형", "비"], [["WW", "보라", "1/4"], ["Ww", "보라", "1/2"], ["ww", "흰색", "1/4"]], widths=[2.6, 2.9, 2.45], size=15, rowh=0.55)
D.callout(s, 4.8, 5.3, 7.95, 1.6, "분리의 법칙", "배우자가 만들어질 때 한 쌍의 두 대립유전자는 **동등하게 분리**되어 배우자의 절반은 W, 절반은 w를 받는다.", size=14)

s = D.slide("유전 용어", kicker="7.3 용어")
D.table(s, 0.6, 1.6, 12.15, ["용어", "정의", "예"], [
    ["유전자 gene", "형질을 결정하는 유전 단위 (DNA 서열)", "꽃 색깔 유전자"], ["대립유전자 allele", "같은 유전자의 다른 형태", "W (보라), w (흰색)"],
    ["유전자자리 locus", "염색체상의 위치", ""], ["유전자형 genotype", "대립유전자의 구성", "WW, Ww, ww"], ["표현형 phenotype", "겉으로 보이는 모습", "보라, 흰색"],
    ["동형접합 / 이형접합", "두 대립유전자가 같음 / 다름", "WW, ww / Ww"], ["우성 / 열성", "이형접합에서 나타남 / 가려짐", "W(대문자) / w(소문자)"]], widths=[3.0, 5.6, 3.55], size=14, rowh=0.62)

s = D.slide("검정교배: 숨은 유전자형 알아내기", kicker="7.3 검정교배")
D.box(s, 0.7, 1.6, 3.5, 0.9, "우성 표현형 개체\nW_ ?", fill="palv", line="violet", size=15, bold=True)
D.text(s, 4.3, 1.7, 0.8, 0.6, "×", size=28, align="c")
D.box(s, 5.1, 1.6, 3.5, 0.9, "열성 동형접합\nww", fill="white", line="gray", size=15, bold=True)
D.box(s, 0.7, 3.2, 5.9, 2.0, "", fill="palgr", line="green", shape="round")
D.text(s, 0.9, 3.25, 5.5, 0.4, "개체가 WW일 때", size=15, color="green", bold=True)
D.text(s, 0.9, 3.7, 5.5, 1.4, "배우자: 모두 W → 자손 모두 Ww\n**전부 우성**", size=15)
D.box(s, 6.9, 3.2, 5.85, 2.0, "", fill="palo", line="orange", shape="round")
D.text(s, 7.1, 3.25, 5.5, 0.4, "개체가 Ww일 때", size=15, color="orange", bold=True)
D.text(s, 7.1, 3.7, 5.5, 1.4, "배우자: W 1/2, w 1/2 → Ww : ww\n**우성 : 열성 = 1 : 1**", size=15)
D.callout(s, 0.7, 5.6, 12.05, 1.3, "의미", "1 : 1 비는 대립유전자가 **동등하게 분리**된다는 직접적 증거이다.", size=15)

s = D.slide("확률로 유전을 예측한다", kicker="7.4 곱셈·덧셈 법칙")
D.box(s, 0.7, 1.7, 5.9, 1.9, "", fill="sky", line="teal", shape="round")
D.text(s, 0.9, 1.75, 5.5, 0.5, "곱셈 법칙: 독립 사건이 함께 일어날 확률", size=15, color="teal", bold=True)
D.text(s, 0.9, 2.3, 5.5, 1.3, "동전 두 개 모두 앞면 = ½ × ½ = ¼\nWw 자가 수정 → WW = ½ × ½ = ¼", size=15)
D.box(s, 6.85, 1.7, 5.9, 1.9, "", fill="palo", line="orange", shape="round")
D.text(s, 7.05, 1.75, 5.5, 0.5, "덧셈 법칙: 배타적 사건 중 하나", size=15, color="orange", bold=True)
D.text(s, 7.05, 2.3, 5.5, 1.3, "Ww = (Ww) 또는 (wW)\n= ¼ + ¼ = ½", size=15)
D.callout(s, 0.7, 4.1, 12.05, 2.7, "예: Aa Bb × Aa Bb 에서 A_ bb 일 확률", "A_ = 3/4,  bb = 1/4  (두 유전자는 독립)\n→ 3/4 × 1/4 = **3/16**", size=17)

s = D.slide("양성잡종 교배와 독립의 법칙", kicker="7.5 두 번째 법칙")
D.box(s, 0.6, 1.5, 3.4, 0.7, "P: RRYY × rryy", fill="paleg", line="gold", size=14, bold=True)
D.line(s, 4.1, 1.85, 4.7, 1.85, color="red", w=3, arrow=True)
D.box(s, 4.8, 1.5, 3.0, 0.7, "F₁: RrYy 모두 둥근 노랑", fill="palv", line="violet", size=12, bold=True)
gam = ["RY", "Ry", "rY", "ry"]
cells = [["RRYY", "RRYy", "RrYY", "RrYy"], ["RRYy", "RRyy", "RrYy", "Rryy"], ["RrYY", "RrYy", "rrYY", "rrYy"], ["RrYy", "Rryy", "rrYy", "rryy"]]
colmap = {}
def phen(g):
    r = "R" in g; y = "Y" in g
    return "paleg" if (r and y) else ("palgr" if r else ("palo" if y else "palr"))
punnett(s, 0.6, 2.5, gam, gam, cells, cs=1.25, size=14, fills=[[phen(c) for c in row] for row in cells])
D.table(s, 7.6, 2.5, 5.15, ["표현형", "비"], [["둥근 노랑", "9/16"], ["둥근 초록", "3/16"], ["주름 노랑", "3/16"], ["주름 초록", "1/16"]], widths=[3.0, 2.15], size=13, rowh=0.45)
D.callout(s, 7.6, 5.3, 5.15, 1.6, "독립의 법칙", "서로 다른 유전자의 대립유전자는 배우자 형성 때 **독립적으로 분리**. (3:1)² = 9:3:3:1. 같은 염색체에서 가까우면 **연관**.", size=12)

# ================================================================== 2 사람과 염색체
D.section("2", "사람 유전과 염색체", "가계도 · 감수분열 · 성 연관")

s = D.slide("가계도 읽기", kicker="7.6 가계도")
D.text(s, 0.6, 1.4, 6, 0.4, "기호:  ■ 남성   ● 여성   검은색 = 영향 받음", size=13, color="gray")
D.text(s, 0.6, 1.9, 5.5, 0.4, "상염색체 우성", size=15, color="navy", bold=True)
person(s, 1.7, 2.6, True, True); person(s, 2.9, 2.6, False)
D.line(s, 1.92, 2.6, 2.68, 2.6, color="navy", w=2); D.line(s, 2.3, 2.6, 2.3, 3.2, color="navy", w=2)
for i, (m, a) in enumerate([(True, True), (False, False), (False, True)]):
    D.line(s, 2.3, 3.2, 1.2 + i * 1.1, 3.2, color="navy", w=2) if i == 0 else None
    x = 1.2 + i * 1.1
    D.line(s, x, 3.2, x, 3.45, color="navy", w=2); person(s, x, 3.7, m, a)
D.line(s, 1.2, 3.2, 3.4, 3.2, color="navy", w=2)
D.text(s, 0.6, 4.3, 5.5, 1.4, "영향 받은 사람에게는 영향 받은 부모가 있다.\n이형접합 부모의 자손 약 절반이 영향을 받음.", size=13, color="gray")
D.text(s, 6.9, 1.9, 5.8, 0.4, "상염색체 열성", size=15, color="navy", bold=True)
person(s, 8.0, 2.6, True, carrier=True); person(s, 9.2, 2.6, False, carrier=True)
D.line(s, 8.22, 2.6, 8.98, 2.6, color="navy", w=2); D.line(s, 8.6, 2.6, 8.6, 3.2, color="navy", w=2)
D.line(s, 7.5, 3.2, 9.7, 3.2, color="navy", w=2)
for i, (m, a, c) in enumerate([(True, False, False), (False, False, True), (True, True, False)]):
    x = 7.5 + i * 1.1
    D.line(s, x, 3.2, x, 3.45, color="navy", w=2); person(s, x, 3.7, m, a, c)
D.text(s, 6.9, 4.3, 5.8, 1.4, "영향 받은 사람의 부모는 대개 정상(보인자, 반쯤 칠한 기호).\n보인자 × 보인자 → 약 1/4이 영향.", size=13, color="gray")
D.callout(s, 0.6, 5.7, 12.15, 1.2, "사람은 자손이 적어서", "멘델의 완두처럼 뚜렷한 비율이 나오지 않는다 → 여러 세대의 가계도로 양상을 판단한다.", size=14)

s = D.slide("감수분열의 염색체 행동 = 멘델의 법칙", kicker="7.7 염색체 이론")
D.box(s, 0.6, 1.6, 5.9, 2.6, "", fill="palgr", line="green", shape="round")
D.text(s, 0.8, 1.65, 5.5, 0.5, "분리의 법칙 ↔ 후기 I", size=16, color="green", bold=True)
D.text(s, 0.8, 2.2, 5.5, 1.9, "상동염색체가 분리 → 그 위의 대립유전자(W, w)가 분리\n모든 감수분열에 적용", size=15)
D.box(s, 6.85, 1.6, 5.9, 2.6, "", fill="palo", line="orange", shape="round")
D.text(s, 7.05, 1.65, 5.5, 0.5, "독립의 법칙 ↔ 중기 I", size=16, color="orange", bold=True)
D.text(s, 7.05, 2.2, 5.5, 1.9, "서로 다른 상동염색체 쌍이 독립적으로 정렬\n→ 다른 염색체의 유전자는 독립 분리", size=15)
D.table(s, 0.6, 4.5, 12.15, ["유전자", "염색체 위치", "독립적으로 분리?"], [["R, Y", "서로 다른 염색체", "예 (독립의 법칙)"], ["B, Vg", "같은 염색체", "아니오 → 연관, 교차로 재조합"]], widths=[2.4, 4.8, 4.95], size=14, rowh=0.6)

s = D.slide("성 연관 유전: X 연관 열성", kicker="7.8 성 연관")
D.text(s, 0.6, 1.4, 4.9, 0.4, "X 연관 열성: 보인자 어머니 × 정상 아버지", size=13, color="navy", bold=True)
person(s, 2.0, 2.4, False, carrier=True); person(s, 3.6, 2.4, True)
D.line(s, 2.22, 2.4, 3.38, 2.4, color="navy", w=2); D.line(s, 2.8, 2.4, 2.8, 3.0, color="navy", w=2)
D.line(s, 1.5, 3.0, 4.1, 3.0, color="navy", w=2)
for i, (m, a, c) in enumerate([(False, False, False), (False, False, True), (True, False, False), (True, True, False)]):
    x = 1.5 + i * 0.87
    D.line(s, x, 3.0, x, 3.25, color="navy", w=2); person(s, x, 3.5, m, a, c)
D.text(s, 0.6, 4.1, 4.5, 0.8, "딸: 정상 / 보인자 · 아들: 정상 / **색맹**", size=13, color="gray")
D.table(s, 5.6, 1.6, 7.15, ["X 연관 열성의 특징"], [["① 남성에서 훨씬 자주 나타남 (사본 1개면 충분)"], ["② 영향 받은 아버지는 모든 딸에게 돌연변이 전달"], ["③ 돌연변이 X 하나를 받은 딸 = 이형접합 보인자"], ["④ 영향 받은 남성은 외할아버지로부터 물려받은 경우가 많음"]], widths=[7.15], size=14, rowh=0.62)
D.callout(s, 0.6, 5.0, 12.15, 1.9, "반접합 (hemizygous)", "이배체 생물에서 한 사본만 가진 유전자. 남성(XY)의 X 연관 유전자는 모두 반접합이다. 초파리 눈 색깔 연구에서 모건이 밝혔고, 사람의 적록 색맹과 혈우병이 예이다.", size=15)

s = D.slide("연관과 재조합: 모건의 초파리", kicker="7.9 연관")
D.text(s, 0.6, 1.4, 12, 0.4, "BbVgvg (F₁, B와 Vg가 같은 염색체) × bbvgvg 검정교배", size=14, color="navy", bold=True)
D.line(s, 1.0, 2.2, 1.0, 3.2, color="red", w=6); D.line(s, 1.0, 2.2, 1.0, 2.7, color="navy", w=0) if False else None
D.text(s, 0.4, 3.25, 2.4, 0.5, "B  Vg", size=13, color="red", bold=True)
D.line(s, 2.0, 2.2, 2.0, 3.2, color="navy", w=6)
D.text(s, 1.6, 3.25, 2.4, 0.5, "b  vg", size=13, color="navy", bold=True)
D.table(s, 3.2, 1.9, 9.55, ["자손", "형", "예상(독립)", "실제"], [
    ["B Vg / b vg", "부모형", "25%", "많음"], ["b vg / b vg", "부모형", "25%", "많음"], ["B vg / b vg", "재조합", "25%", "적음"], ["b Vg / b vg", "재조합", "25%", "적음"]], widths=[3.0, 2.0, 2.2, 2.35], size=13, rowh=0.45)
D.bullets(s, 0.6, 5.2, 12.1, 2.4, [
    "독립이면 1:1:1:1이 나와야 하는데 **부모형이 훨씬 많음** → B와 Vg는 같은 염색체에 **연관**",
    "재조합형은 **전기 I의 교차**로 생김 (비자매 염색분체가 해당 자리에서 끊어졌다 다시 결합)",
], size=16, gap=9)

s = D.slide("재조합 빈도와 유전자 지도", kicker="7.9 지도 작성")
D.line(s, 1.0, 2.6, 11.5, 2.6, color="navy", w=4)
for x, t in [(1.5, "A"), (4.5, "B"), (10.0, "C")]:
    D.circle(s, x, 2.6, 0.2, fill="gold"); D.text(s, x - 0.3, 2.0, 0.6, 0.4, t, size=16, bold=True, align="c")
D.line(s, 1.5, 3.2, 4.5, 3.2, color="red", w=2, arrow=True, both=True); D.text(s, 2.0, 3.3, 2.5, 0.4, "10 cM", size=14, color="red", bold=True, align="c")
D.line(s, 4.5, 3.9, 10.0, 3.9, color="green", w=2, arrow=True, both=True); D.text(s, 6.0, 4.0, 2.5, 0.4, "30 cM", size=14, color="green", bold=True, align="c")
D.table(s, 0.6, 4.8, 7.4, ["개념", "값"], [["재조합 빈도", "재조합 자손 수 ÷ 전체 자손 수"], ["1 지도 단위 (1 cM)", "재조합 빈도 1%"], ["두 자리가 멀수록", "빈도 ↑ (최대 약 50%, 독립과 같아짐)"]], widths=[2.8, 4.6], size=13, rowh=0.55)
D.callout(s, 8.4, 4.8, 4.35, 2.1, "왜 멀수록 많은가", "둘 사이에서 교차가 일어날 기회가 많기 때문", size=14)

# ================================================================== 3 비멘델
D.section("3", "멘델을 넘어서", "비멘델 양상과 세균의 유전자 전달")

s = D.slide("우성-열성이 전부는 아니다", kicker="7.10 비멘델 양상")
D.table(s, 0.6, 1.6, 12.15, ["현상", "설명", "예"], [
    ["복대립유전자", "한 유전자에 대립유전자 3개 이상", "토끼 털색 C > cᶜʰᵈ, cʰ > c"], ["불완전 우성", "이형접합체 = 두 동형접합체의 중간", "가지의 보라 × 흰색 → 옅은 보라"],
    ["공동 우성", "이형접합체에서 두 대립유전자 모두 표현", "ABO 혈액형 AB"], ["다면발현", "한 유전자가 여러 형질에 영향", "한 단백질이 여러 곳에서 작용"],
    ["상위성", "한 유전자의 표현이 다른 유전자에 좌우", "래브라도 털색"]], widths=[2.4, 5.2, 4.55], size=14, rowh=0.8)

s = D.slide("ABO 혈액형: 복대립 + 공동 우성", kicker="7.10 ABO")
D.table(s, 0.6, 1.6, 7.0, ["유전자형", "당단백질", "혈액형"], [["IᴬIᴬ, Iᴬi", "A", "A형"], ["IᴮIᴮ, Iᴮi", "B", "B형"], ["IᴬIᴮ", "A + B (공동 우성)", "AB형"], ["ii", "없음", "O형"]], widths=[2.6, 2.6, 1.8], size=14, rowh=0.55)
D.box(s, 8.0, 1.6, 4.75, 0.7, "Iᴬ → 효소: 당 A 부착", fill="palr", line="red", size=14, bold=True)
D.box(s, 8.0, 2.4, 4.75, 0.7, "Iᴮ → 효소: 당 B 부착", fill="sky", line="teal", size=14, bold=True)
D.box(s, 8.0, 3.2, 4.75, 0.7, "i → 기능성 효소 없음", fill="lgray", line="gray", size=14, bold=True)
D.callout(s, 0.6, 5.4, 12.15, 1.5, "분자적 해석", "대립유전자는 같은 단백질(당 전이 효소)의 서로 다른 형태를 암호화한다. Iᴬ와 Iᴮ는 i에 대해 우성이고 서로에 대해서는 공동 우성.", size=15)

s = D.slide("상위성: 래브라도의 털색", kicker="7.10 상위성")
D.box(s, 0.7, 1.6, 5.9, 1.1, "B 유전자: 색소의 종류\nB_ = 검정 · bb = 갈색", fill="sky", line="teal", size=14, bold=True)
D.box(s, 6.85, 1.6, 5.9, 1.1, "E 유전자: 색소 침착 여부\nE_ = 침착 · ee = 침착 안 됨", fill="palo", line="orange", size=14, bold=True)
D.table(s, 0.7, 3.2, 12.05, ["유전자형", "표현형"], [["B_ E_", "검정"], ["bb E_", "갈색"], ["B_ ee, bb ee", "노랑 (ee가 B 유전자의 효과를 가림 → 상위성)"]], widths=[3.5, 8.55], size=14, rowh=0.5)
D.callout(s, 0.7, 5.8, 12.05, 1.1, "의미", "단백질들은 같은 경로의 다른 단계이거나 복합체의 소단위로 상호작용 → 한 유전자의 표현이 다른 유전자의 유전자형에 영향을 받는다.", size=14)

s = D.slide("양적 형질과 환경", kicker="7.11 연속 변이")
x0, y0 = 0.9, 4.9
D.line(s, x0, y0, x0 + 5.5, y0, color="gray", w=2, arrow=True)
D.poly(s, [(x0 + 0.1 + t * 0.07, y0 - 2.6 * _m.exp(-((t - 40) / 14) ** 2)) for t in range(0, 76)], color="teal", w=4)
D.text(s, 0.7, 5.0, 5.5, 0.4, "키, 몸무게: 연속적 분포 (양적 형질)", size=13, color="gray")
D.table(s, 6.8, 1.6, 5.95, ["", "개별 형질", "양적 형질"], [["범주", "뚜렷, 몇 개", "범위 내 연속"], ["예", "꽃 색, ABO", "키, 우유량"], ["유전자 수", "하나~소수", "많음(수백)"], ["환경 영향", "작음", "큼"]], widths=[1.5, 2.2, 2.25], size=13, rowh=0.6)
D.callout(s, 0.6, 5.7, 12.15, 1.3, "표현형 가소성", "같은 유전자형이 환경(낮 길이, 온도, 습도, 경쟁자 …)에 따라 다른 표현형 — 예: 수국 꽃 색깔(토양 pH).", size=15)

s = D.slide("세균의 유전자 전달: 접합", kicker="7.12 수평적 유전자 전달")
D.box(s, 0.8, 2.2, 3.2, 1.8, "", fill="palo", line="orange", size=16, bold=True, shape="oval")
D.box(s, 8.0, 2.2, 3.2, 1.8, "", fill="sky", line="teal", size=16, bold=True, shape="oval")
D.line(s, 4.0, 3.1, 8.0, 3.1, color="gray", w=8)
D.text(s, 4.3, 2.5, 3.5, 0.4, "성모 → 접합관", size=13, color="navy", bold=True, align="c")
D.circle(s, 1.7, 3.1, 0.3, fill="palv", line="violet")
D.text(s, 0.8, 1.7, 3.2, 0.4, "공여 세포", size=15, bold=True, color="orange", align="c")
D.text(s, 8.0, 1.7, 3.2, 0.4, "수용 세포", size=15, bold=True, color="teal", align="c")
D.text(s, 1.1, 3.5, 1.2, 0.4, "플라스미드", size=10, color="violet", align="c")
D.circle(s, 5.5, 3.1, 0.2, fill="palv", line="violet")
D.line(s, 5.8, 3.4, 7.0, 3.4, color="red", w=2.5, arrow=True)
D.circle(s, 9.7, 3.1, 0.3, fill="palv", line="violet")
D.text(s, 9.1, 3.5, 1.2, 0.4, "플라스미드", size=10, color="violet", align="c")
D.bullets(s, 0.6, 4.6, 12.1, 2.4, [
    "**플라스미드**: 염색체와 별개로 복제되는 작은 원형 DNA (항생제 내성 유전자, 전달에 필요한 유전자)",
    "**수평적 유전자 전달** = 감수분열 없이 개체 사이에 전달 / **수직적** = 부모 → 자손",
    "큰 염색체 DNA 조각을 옮겨 수용 세포 염색체에 끼워 넣을 수도 있음 → 항생제 내성의 빠른 확산",
], size=15, gap=8)

D.slide("핵심 정리", [
    "멘델: **입자 유전**. 단성잡종 F₂ **3:1** → **분리의 법칙**, 검정교배 1:1",
    "양성잡종 **9:3:3:1** → **독립의 법칙** (같은 염색체에 가까우면 **연관**). 곱셈·덧셈 법칙으로 확률 계산",
    "가계도로 상염색체 우성/열성, **X 연관 열성**(남성에서 흔함, 반접합)을 구분. 감수분열 염색체 행동이 법칙의 물질적 근거",
    "연관된 유전자는 **교차**로 재조합. 재조합 빈도 1% = 1 cM = **유전자 지도 거리**",
    "비멘델: 복대립, **불완전·공동 우성(ABO)**, 다면발현, **상위성**, 양적 형질과 환경(가소성)",
    "세균은 **접합**으로 플라스미드·염색체 DNA를 수평 전달 → 항생제 내성 확산",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L07.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
