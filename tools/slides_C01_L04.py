#!/usr/bin/env python3
"""C01-L04 슬라이드: 세포의 물질대사 — 생물 분자의 분해 (교재 5장 전반). 강의록 notes/C01-L04.md와 같은 내용. 도식은 모두 직접 그린 도형."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L04", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def flow(s, y, labels, fills=None, x0=0.5, bw=1.9, gap=0.35, size=13):
    for i, t in enumerate(labels):
        x = x0 + i * (bw + gap)
        D.box(s, x, y, bw, 0.95, t, fill=(fills[i] if fills else "sky"), line="teal", size=size, bold=True)
        if i < len(labels) - 1:
            D.line(s, x + bw, y + 0.47, x + bw + gap, y + 0.47, color="red", w=3, arrow=True)


# ------------------------------------------------------------------ 표지
D.cover("일반생물학 · 제4강", "세포의 물질대사:\n생물 분자의 분해",
        "ATP · 산화환원 · glycolysis · 시트르산 회로 · 산화적 인산화 · 발효", "Principles of Life 5장 범위")

D.slide("학습 목표", [
    "물질대사 경로의 특징과 **ATP의 에너지 화폐** 기능(발열-흡열 반응 연계)을 설명한다",
    "산화·환원과 **NAD⁺/NADH, FAD, NADP⁺**의 전자 운반을 설명한다",
    "세포호흡 **네 단계**의 장소, 투입물, 산출물을 정리한다",
    "호흡사슬, 양성자 기울기, **화학삼투, ATP 합성효소**를 설명하고 ATP 수지를 계산한다",
    "되먹임 억제로 호흡이 조절되는 방식과 **발효**의 필요성을 설명한다",
    "다당류·지방·단백질이 호흡 경로에 들어가는 지점과 **이화-동화 통합**을 설명한다",
], kicker="OBJECTIVES", size=21)

# ================================================================== 1. 에너지
D.section("1", "대사와 에너지 화폐", "경로 · ATP · 산화환원")

s = D.slide("이화작용과 동화작용", kicker="5.1 물질대사")
D.box(s, 0.8, 1.7, 4.4, 1.2, "복잡한 분자\n(다당류, 지방, 단백질)", fill="palo", line="orange", size=16, bold=True)
D.box(s, 0.8, 4.4, 4.4, 1.2, "단순한 분자\n(포도당, 지방산, 아미노산)", fill="sky", line="teal", size=16, bold=True)
D.line(s, 3.0, 2.95, 3.0, 4.35, color="red", w=4, arrow=True)
D.text(s, 3.15, 3.35, 2.6, 0.5, "이화: 분해 + 에너지 방출", size=14, color="red", bold=True)
D.line(s, 1.8, 4.35, 1.8, 2.95, color="green", w=4, arrow=True)
D.text(s, 0.8, 3.35, 1.0, 0.5, "동화", size=14, color="green", bold=True, align="r")
D.circle(s, 7.0, 3.6, 0.7, fill="gold", text="ATP\nNADH", size=14, color="white", bold=True)
D.line(s, 5.3, 4.9, 6.4, 4.2, color="gray", w=2.5, arrow=True)
D.line(s, 7.7, 3.6, 8.7, 3.6, color="gray", w=2.5, arrow=True)
D.text(s, 8.8, 3.3, 4.0, 0.7, "동화·수송·운동 등 에너지가 드는 일", size=14, color="navy", bold=True)
D.bullets(s, 0.6, 5.9, 12.1, 1.2, ["이 강의: **이화**(분해) / 다음 강의: **동화**(합성)와 광합성"], size=16, gap=5)

s = D.slide("물질대사 경로의 다섯 가지 특징", kicker="5.1 경로의 원리")
feats = [("일련의 중간 반응", "에너지를 조금씩 포획"), ("효소 특이성", "각 반응마다 특이적 효소"), ("보편성", "대부분의 경로가 모든 생물에서 비슷"),
         ("구획화", "진핵생물은 소기관 안에서 진행"), ("조절", "핵심 효소의 활성화·억제")]
for i, (a, b) in enumerate(feats):
    y = 1.6 + i * 1.05
    D.circle(s, 1.0, y + 0.4, 0.33, fill="teal", text=str(i + 1), size=17, color="white", bold=True)
    D.box(s, 1.6, y, 3.5, 0.85, a, fill="sky", line="teal", size=16, bold=True)
    D.box(s, 5.1, y, 7.65, 0.85, b, fill="lgray", size=15)
D.text(s, 0.6, 6.9, 12, 0.4, "", size=10)

s = D.slide("ATP: 에너지 화폐", kicker="5.2 ATP")
D.box(s, 0.8, 1.7, 1.4, 0.8, "아데닌", fill="palgr", line="green", size=14, bold=True)
D.box(s, 2.3, 1.7, 1.2, 0.8, "리보스", fill="sky", line="teal", size=14, bold=True)
for i in range(3):
    D.circle(s, 4.1 + i * 0.85, 2.1, 0.33, fill="gold", text="P", size=15, color="white", bold=True)
D.line(s, 3.5, 2.1, 3.77, 2.1, color="gray", w=2.5)
D.text(s, 3.3, 2.6, 3.3, 0.4, "끝의 두 결합 = 고에너지 인산무수 결합", size=11, color="red", bold=True)
D.text(s, 0.8, 3.2, 8.0, 0.8, "ATP + H₂O → ADP + Pᵢ        ΔG ≈ −7.3 kcal/mol", size=22, color="navy", bold=True)
D.box(s, 0.8, 4.4, 3.4, 1.1, "발열 반응\n(예: 포도당 산화)", fill="palr", line="red", size=14, bold=True)
D.box(s, 5.4, 4.4, 3.4, 1.1, "흡열 반응\n(합성, 수송, 수축)", fill="sky", line="teal", size=14, bold=True)
D.circle(s, 4.8, 4.95, 0.5, fill="gold", text="ATP", size=14, color="white", bold=True)
D.line(s, 4.2, 4.95, 4.3, 4.95, color="gray", w=2.5)
D.line(s, 3.4, 5.6, 5.5, 5.6, color="gray", w=2, dash=True)
D.bullets(s, 9.2, 1.6, 3.55, 5.3, [
    "발열 반응의 에너지 일부를 ATP에 **포획**",
    "ATP 가수분해가 흡열 반응을 **추진**",
    "보관하지 않고 **순환**: ADP + Pᵢ ⇄ ATP",
    "'고에너지'는 가수분해 산물이 훨씬 안정하다는 뜻",
], size=14, gap=9)

s = D.slide("산화와 환원: 전자의 이동", kicker="5.2 산화환원")
D.box(s, 0.8, 1.9, 2.8, 1.2, "A", fill="palo", line="orange", size=26, bold=True)
D.box(s, 6.6, 1.9, 2.8, 1.2, "B", fill="sky", line="teal", size=26, bold=True)
D.line(s, 3.7, 2.5, 6.5, 2.5, color="red", w=5, arrow=True)
D.text(s, 3.6, 1.9, 3.0, 0.5, "e⁻ 전달", size=18, color="red", bold=True, align="c")
D.text(s, 0.8, 3.2, 2.8, 0.5, "A는 **산화**됨 (전자를 잃음)", size=14, align="c", color="orange", bold=True)
D.text(s, 6.6, 3.2, 2.8, 0.5, "B는 **환원**됨 (전자를 얻음)", size=14, align="c", color="teal", bold=True)
D.callout(s, 10.0, 1.8, 2.75, 1.9, "항상 한 쌍", "산화와 환원은 동시에 일어난다.", size=14)
D.table(s, 0.8, 4.2, 11.95, ["유기 분자의 상태", "공유결합", "에너지"], [
    ["환원이 많이 된 분자 (지방, 포도당)", "C–C, C–H 많음", "저장 에너지 큼"], ["산화가 많이 된 분자 (CO₂, H₂O)", "C=O, O–H", "저장 에너지 작음"]], widths=[5.2, 3.5, 3.25], size=14, rowh=0.62)
D.text(s, 0.8, 6.0, 12, 0.8, "유기 분자가 CO₂로 산화될 때 에너지가 방출되고, 이 에너지가 전자운반체의 환원으로 포획된다.", size=16, color="navy", bold=True)

s = D.slide("전자운반체: NAD, FAD, NADP", kicker="5.2 조효소")
D.box(s, 0.8, 1.7, 2.7, 1.0, "NAD⁺\n(산화형)", fill="paleg", line="gold", size=17, bold=True)
D.box(s, 5.3, 1.7, 2.7, 1.0, "NADH\n(환원형)", fill="palr", line="red", size=17, bold=True)
D.line(s, 3.6, 2.0, 5.2, 2.0, color="red", w=3.5, arrow=True)
D.text(s, 3.5, 1.5, 1.8, 0.4, "+ 2e⁻ + H⁺", size=12, color="red", bold=True, align="c")
D.line(s, 5.2, 2.4, 3.6, 2.4, color="navy", w=3.5, arrow=True)
D.text(s, 3.5, 2.5, 1.8, 0.4, "산화 (전자 방출)", size=12, color="navy", bold=True, align="c")
D.table(s, 0.8, 3.4, 11.95, ["운반체", "산화형 → 환원형", "주된 역할"], [
    ["NAD", "NAD⁺ → NADH", "이화 반응에서 전자 수집 → 호흡사슬"], ["FAD", "FAD → FADH₂", "시트르산 회로 일부 단계, 호흡사슬"],
    ["NADP", "NADP⁺ → NADPH", "동화 반응·광합성에서 환원력 제공"]], widths=[2.0, 3.8, 6.15], size=14, rowh=0.6)
D.callout(s, 0.8, 6.15, 11.95, 0.95, "핵심", "산화로 얻은 전자(= 에너지)를 NADH가 나른다. 나중에 호흡사슬에서 이 전자가 O₂에 건네지며 ATP 합성의 에너지가 된다.", size=14)

# ================================================================== 2. 개관
D.section("2", "세포호흡", "포도당에서 ATP까지 네 단계")

s = D.slide("세포호흡 한눈에 보기", kicker="5.3 개관")
D.text(s, 0.5, 1.4, 12.5, 0.6, "C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O   (ΔG ≈ −686 kcal/mol)", size=20, color="navy", bold=True)
flow(s, 2.3, ["① glycolysis", "② 피루브산 산화", "③ 시트르산 회로", "④ 산화적 인산화"], ["palo", "paleg", "palgr", "sky"], x0=0.6, bw=2.7, gap=0.45, size=16)
for i, t in enumerate(["세포기질", "미토콘드리아 기질", "미토콘드리아 기질", "미토콘드리아 내막"]):
    D.text(s, 0.6 + i * 3.15, 3.3, 2.7, 0.4, t, size=12, color="gray", align="c")
D.table(s, 0.6, 3.9, 12.15, ["단계", "투입", "산출 (포도당 1분자)"], [
    ["① glycolysis", "포도당", "피루브산 2, 순 ATP 2, NADH 2"], ["② 피루브산 산화", "피루브산 2", "아세틸 CoA 2, CO₂ 2, NADH 2"],
    ["③ 시트르산 회로", "아세틸 CoA 2", "CO₂ 4, NADH 6, FADH₂ 2, GTP 2"], ["④ 산화적 인산화", "NADH, FADH₂, O₂", "H₂O, ATP 약 26~28"]], widths=[2.8, 3.2, 6.15], size=14, rowh=0.55)

s = D.slide("미토콘드리아 안의 세포호흡 지도", kicker="5.3 장소")
D.box(s, 0.8, 1.6, 6.0, 3.6, "", fill="palo", line="orange", shape="oval")
D.box(s, 1.4, 2.1, 4.8, 2.6, "", fill="paleg", line="gold", shape="oval")
D.poly(s, [(1.8, 3.2), (2.2, 4.1), (2.6, 3.2), (3.0, 4.1), (3.4, 3.2), (3.8, 4.1), (4.2, 3.2), (4.6, 4.1), (5.0, 3.2)], color="red", w=3)
D.text(s, 2.1, 2.3, 3.0, 0.4, "기질 (②③)", size=12, color="gold", bold=True)
D.text(s, 1.4, 4.45, 4.8, 0.4, "내막 (④)", size=12, color="red", bold=True, align="c")
D.box(s, 7.3, 1.6, 5.45, 0.8, "세포기질: ① glycolysis", fill="palo", line="orange", size=15, bold=True)
D.line(s, 7.3, 2.0, 6.7, 2.8, color="gray", w=2.5, arrow=True)
D.text(s, 7.3, 2.5, 5.45, 0.4, "피루브산이 미토콘드리아로 들어감", size=12, color="gray")
D.bullets(s, 7.3, 3.2, 5.45, 3.7, [
    "② 피루브산 → 아세틸 CoA (기질)",
    "③ 시트르산 회로 (기질)",
    "④ 호흡사슬 + ATP 합성효소 (내막 크리스테)",
    "NADH·FADH₂가 ③까지 모은 전자를 ④로 운반",
], size=15, gap=8)

# ================================================================== 3. glycolysis
D.section("3", "glycolysis", "세포기질에서 시작")

s = D.slide("glycolysis: 10단계, 두 국면", kicker="5.4 glycolysis")
D.box(s, 0.6, 1.5, 12.15, 0.6, "포도당 (6C)", fill="sky", line="teal", size=17, bold=True)
D.box(s, 0.6, 2.3, 12.15, 1.3, "", fill="palr", line="red", shape="round")
D.text(s, 0.8, 2.35, 11.7, 0.4, "에너지 투입 국면: ATP 2개 소모", size=16, color="red", bold=True)
D.text(s, 0.8, 2.75, 11.7, 0.8, "hexokinase가 포도당 인산화 (세포 안에 가둠) → phosphofructokinase: 과당 6-인산 → 과당 1,6-이인산 → 3탄당 인산 2분자(G3P)", size=14)
D.box(s, 0.6, 3.8, 12.15, 1.6, "", fill="palgr", line="green", shape="round")
D.text(s, 0.8, 3.85, 11.7, 0.4, "에너지 수확 국면 (G3P 1분자당)", size=16, color="green", bold=True)
D.text(s, 0.8, 4.25, 11.7, 1.1, "NAD⁺ → NADH 1개 + 기질수준 인산화 2번(ATP 2개)\n→ G3P 2분자 = NADH 2개 + ATP 4개", size=14)
D.box(s, 0.6, 5.6, 12.15, 0.8, "피루브산 (3C) × 2   |   순 ATP 2 · NADH 2", fill="paleg", line="gold", size=17, bold=True)
D.text(s, 0.6, 6.55, 12.15, 0.5, "O₂를 쓰지 않으므로 산소호흡과 발효 모두의 첫 단계", size=13, color="gray", align="c")

s = D.slide("기질수준 인산화 vs 산화적 인산화", kicker="5.4 인산화의 두 방식")
D.table(s, 0.6, 1.7, 12.15, ["", "기질수준 인산화", "산화적 인산화"], [
    ["원리", "기질에서 ADP로 인산기 직접 이동", "양성자 기울기(화학삼투)로 ATP 합성"],
    ["장소", "glycolysis (세포기질), 시트르산 회로 (기질)", "미토콘드리아 내막"],
    ["효소", "각 반응의 효소 (예: 키네이스)", "ATP 합성효소"],
    ["산소", "필요 없음", "마지막 전자 수용체로 필요"],
    ["ATP 수", "포도당당 4 (glycolysis 2 + 회로 2)", "약 26~28"]], widths=[1.7, 5.2, 5.25], size=14, rowh=0.6)
D.callout(s, 0.6, 6.1, 12.15, 0.95, "발효에서도", "산소가 없어도 glycolysis의 기질수준 인산화는 일어나므로 순 ATP 2개는 얻는다.", size=15)

s = D.slide("피루브산 산화: 두 경로를 잇는 다리", kicker="5.5 연결 반응")
D.box(s, 0.8, 2.0, 2.0, 1.0, "피루브산\n(3C)", fill="sky", line="teal", size=17, bold=True)
D.box(s, 5.6, 2.0, 2.2, 1.0, "아세틸\nCoA (2C)", fill="paleg", line="gold", size=17, bold=True)
D.line(s, 2.9, 2.5, 5.5, 2.5, color="red", w=4, arrow=True)
D.text(s, 2.9, 1.5, 2.6, 0.4, "피루브산 탈수소효소", size=12, color="red", bold=True, align="c")
D.circle(s, 4.2, 3.7, 0.35, fill="lgray", line="gray", text="CO₂", size=12, bold=True)
D.circle(s, 4.2, 4.6, 0.35, fill="palr", line="red", text="NADH", size=10, bold=True)
D.line(s, 4.2, 2.6, 4.2, 3.3, color="gray", w=2, arrow=True)
D.bullets(s, 8.4, 1.6, 4.35, 5.3, [
    "CO₂ 한 분자를 제거하고 NAD⁺ 환원",
    "아세틸기를 **조효소 A**에 붙여 아세틸 CoA",
    "포도당의 탄소가 **처음 CO₂로 떠나는** 단계",
    "포도당 1분자 → 이 반응 2번",
], size=15, gap=10)
D.callout(s, 0.8, 5.5, 7.3, 1.4, "역할", "glycolysis(세포기질)와 시트르산 회로(미토콘드리아 기질)를 연결한다. 피루브산이 미토콘드리아로 들어가는 것이 전제 조건이다.", size=14)

s = D.slide("시트르산 회로: 아세틸기를 CO₂로 완전 산화", kicker="5.6 시트르산 회로")
cx, cy, R = 4.3, 4.2, 1.9
names = ["시트르산 6C", "5C", "숙신산 4C", "말산 4C", "옥살로아세트산 4C", "…"]
for k in range(6):
    a = _m.radians(-90 + 60 * k)
    x, y = cx + R * _m.cos(a), cy + R * _m.sin(a)
    D.circle(s, x, y, 0.42, fill="sky" if k != 4 else "paleg", line="teal" if k != 4 else "gold", text=["시트르산\n6C", "5C", "5C", "숙신산\n4C", "말산\n4C", "OAA\n4C"][k], size=9, bold=True)
    a2 = _m.radians(-90 + 60 * (k + 0.5))
    D.line(s, cx + (R) * _m.cos(a + 0.28), cy + R * _m.sin(a + 0.28), cx + R * _m.cos(a + 0.72), cy + R * _m.sin(a + 0.72), color="red", w=2.5, arrow=True)
D.text(s, 3.3, 3.9, 2.0, 0.6, "시트르산 회로", size=14, color="navy", bold=True, align="c")
D.circle(s, 1.2, 1.9, 0.35, fill="paleg", line="gold", text="아세틸\nCoA", size=9, bold=True)
D.line(s, 1.5, 2.0, 3.6, 2.4, color="gold", w=3, arrow=True)
D.table(s, 7.2, 1.6, 5.55, ["산출 (아세틸 CoA 1분자당)", ""], [["NADH", "3"], ["FADH₂", "1"], ["GTP (ATP)", "1"], ["CO₂", "2"]], widths=[3.5, 2.05], size=14, rowh=0.52)
D.bullets(s, 7.2, 4.4, 5.55, 2.5, [
    "산출의 두 배 = 포도당 1분자당",
    "회로 마지막에 **옥살로아세트산 재생**",
    "직접 ATP는 적고 **전자운반체에 에너지를 저장**",
], size=14, gap=7)

# ================================================================== 4. 산화적 인산화
D.section("4", "산화적 인산화", "호흡사슬과 ATP 합성효소")

s = D.slide("호흡사슬: 전자는 내려가고 양성자는 올라간다", kicker="5.7 호흡사슬")
D.box(s, 0.6, 3.3, 8.2, 0.5, "", fill="paleg", line="gold", shape="rect")
for i, (x, t) in enumerate([(1.0, "복합체 I"), (2.9, "복합체 III"), (4.8, "복합체 IV")]):
    D.box(s, x, 2.7, 1.6, 1.7, t, fill="palv", line="violet", size=13, bold=True)
D.circle(s, 1.8, 1.9, 0.3, fill="palr", line="red", text="NADH", size=9, bold=True)
D.line(s, 1.8, 2.2, 1.8, 2.7, color="red", w=2.5, arrow=True)
D.line(s, 2.6, 3.55, 2.9, 3.55, color="navy", w=3, arrow=True)
D.line(s, 4.5, 3.55, 4.8, 3.55, color="navy", w=3, arrow=True)
for x in [1.4, 3.3, 5.2]:
    D.line(s, x, 2.7, x, 1.9, color="orange", w=2.5, arrow=True)
    D.circle(s, x, 1.75, 0.13, fill="orange", text="", size=8)
D.text(s, 0.6, 1.2, 8.2, 0.4, "막사이 공간 (H⁺ 높음)", size=13, color="orange", bold=True)
D.text(s, 0.6, 4.6, 8.2, 0.4, "기질 (H⁺ 낮음)", size=13, color="gray", bold=True)
D.circle(s, 7.4, 4.0, 0.5, fill="sky", line="teal", text="½O₂\n→H₂O", size=10, bold=True)
D.line(s, 6.4, 3.55, 6.95, 3.9, color="navy", w=3, arrow=True)
D.bullets(s, 9.2, 1.5, 3.55, 5.4, [
    "NADH, FADH₂의 전자가 사슬을 따라 에너지가 낮아지는 방향으로 이동",
    "방출된 에너지로 **H⁺를 막사이 공간으로 펌프**",
    "마지막에 **O₂가 전자를 받아 물**이 됨",
    "O₂가 없으면 사슬이 막혀 호흡 전체가 멈춤",
], size=13, gap=9)

s = D.slide("화학삼투와 ATP 합성효소", kicker="5.7 ATP 합성")
D.box(s, 0.6, 3.3, 6.5, 0.45, "", fill="paleg", line="gold", shape="rect")
D.text(s, 0.6, 1.5, 6.5, 0.4, "막사이 공간: H⁺ 농도·전하 높음", size=13, color="orange", bold=True)
for k in range(8):
    D.circle(s, 0.9 + k * 0.8, 2.4 - (k % 2) * 0.2, 0.1, fill="orange")
D.box(s, 3.2, 2.5, 1.5, 2.9, "", fill="palv", line="violet", shape="round")
D.box(s, 3.2, 2.8, 1.5, 0.95, "Fₒ (H⁺ 채널·회전자)", fill="palv", line="violet", size=11, bold=True, shape="rect")
D.box(s, 3.45, 4.1, 1.0, 1.0, "F₁\n(ATP 합성)", fill="palgr", line="green", size=11, bold=True)
D.line(s, 3.95, 1.9, 3.95, 3.2, color="orange", w=4, arrow=True)
D.circle(s, 3.4, 5.8, 0.28, fill="lgray", line="gray", text="ADP+Pᵢ", size=7)
D.line(s, 3.7, 5.55, 3.85, 5.2, color="gray", w=2, arrow=True)
D.circle(s, 4.9, 5.8, 0.28, fill="gold", text="ATP", size=9, color="white", bold=True)
D.line(s, 4.3, 5.2, 4.7, 5.5, color="gray", w=2, arrow=True)
D.text(s, 0.6, 6.4, 6.5, 0.4, "기질: H⁺ 낮음", size=13, color="gray", bold=True)
D.bullets(s, 7.5, 1.6, 5.25, 5.3, [
    "양성자 기울기 = 위치 에너지 (**양성자 구동력**)",
    "H⁺는 지질 이중층을 통과 못함 → **ATP 합성효소가 유일한 통로**",
    "H⁺가 Fₒ를 지나며 **회전** → F₁ 모양 변화 → ADP + Pᵢ → ATP",
    "**짝풀림**: H⁺가 새면 ATP 없이 열만 발생 (갈색지방의 열 발생)",
], size=14, gap=10)

s = D.slide("포도당 한 분자의 ATP 수지", kicker="5.7 계산")
D.table(s, 0.6, 1.6, 8.0, ["단계", "직접 ATP", "전자운반체", "환산 ATP"], [
    ["glycolysis", "2", "NADH 2", "약 5"], ["피루브산 산화", "0", "NADH 2", "약 5"], ["시트르산 회로", "2 (GTP)", "NADH 6, FADH₂ 2", "약 18"], ["합계", "4", "", "약 30~32"]], widths=[2.4, 1.5, 2.4, 1.7], size=14, rowh=0.55)
D.callout(s, 9.0, 1.6, 3.75, 2.3, "환산 기준", "NADH 1개 ≈ 2.5 ATP\nFADH₂ 1개 ≈ 1.5 ATP\n(교재·측정법에 따라 값이 다름)", size=13)
D.table(s, 0.6, 5.3, 8.0, ["효율 계산", ""], [["완전 산화 ΔG", "약 686 kcal/mol"], ["ATP 30개의 에너지", "약 220 kcal/mol (30 × 7.3)"], ["효율", "약 30~40%, 나머지는 열"]], widths=[3.4, 4.6], size=13, rowh=0.42)
D.text(s, 9.0, 4.3, 3.75, 2.6, "나머지 에너지는 **열**로 나가며 포유류의 체온 유지에 쓰인다.", size=14, color="gray")

# ================================================================== 5. 조절과 발효
D.section("5", "조절, 발효, 다른 연료", "효소 조절과 대안 경로")

s = D.slide("호흡은 되먹임 억제로 조절된다", kicker="5.8 조절")
flow(s, 1.7, ["포도당", "…", "PFK", "…", "ATP"], ["sky", "lgray", "palv", "lgray", "palo"], x0=0.7, bw=1.9, gap=0.65, size=15)
D.line(s, 11.3, 2.7, 11.3, 3.3, color="red", w=3.5)
D.line(s, 11.3, 3.3, 5.0, 3.3, color="red", w=3.5, dash=True)
D.line(s, 5.0, 3.3, 5.0, 2.7, color="red", w=3.5, arrow=True)
D.text(s, 5.2, 3.35, 5.8, 0.4, "ATP·시트르산이 많으면 PFK 억제 (되먹임 억제)", size=14, color="red", bold=True)
D.table(s, 0.6, 4.2, 12.15, ["신호", "효과", "의미"], [
    ["ATP ↑ / 시트르산 ↑", "phosphofructokinase 억제", "에너지가 충분 → 분해 감속"], ["ADP, AMP ↑", "phosphofructokinase 활성화", "에너지 부족 → 분해 가속"],
    ["유전자 전사 조절", "효소의 양 변화", "장기적 조절 (효소를 많이/적게)"]], widths=[3.2, 4.2, 4.75], size=14, rowh=0.62)

s = D.slide("산소가 없을 때: 발효", kicker="5.9 발효")
D.text(s, 0.6, 1.5, 12, 0.6, "문제: O₂ 없음 → 호흡사슬 정지 → NADH가 NAD⁺로 못 돌아옴 → glycolysis 정지", size=17, color="red", bold=True)
D.box(s, 0.6, 2.4, 5.9, 3.0, "", fill="palr", line="red", shape="round")
D.text(s, 0.8, 2.45, 5.5, 0.5, "젖산 발효", size=18, color="red", bold=True)
D.text(s, 0.8, 3.0, 5.5, 2.3, "피루브산 + NADH → **젖산** + NAD⁺\n\n근육 조직(격렬한 운동), 젖산균, 일부 미생물", size=15)
D.box(s, 6.85, 2.4, 5.9, 3.0, "", fill="paleg", line="gold", shape="round")
D.text(s, 7.05, 2.45, 5.5, 0.5, "알코올 발효", size=18, color="gold", bold=True)
D.text(s, 7.05, 3.0, 5.5, 2.3, "피루브산 → 아세트알데하이드 + CO₂\n아세트알데하이드 + NADH → **에탄올** + NAD⁺\n\n효모, 일부 식물 (빵, 술)", size=15)
D.callout(s, 0.6, 5.7, 12.15, 1.2, "발효의 목적", "ATP를 늘리는 것이 아니라 **NAD⁺를 재생**하여 glycolysis(순 ATP 2)를 계속하는 것. 산소호흡의 약 1/15 수준의 ATP.", size=14)

s = D.slide("다른 연료도 호흡 경로로 들어간다", kicker="5.10 다른 분자의 이화")
D.table(s, 0.6, 1.6, 12.15, ["분자", "1차 분해", "호흡 경로의 진입점"], [
    ["다당류 (녹말·글리코겐)", "가수분해 → 단당류 (주로 포도당)", "glycolysis (과당·갈락토스는 중간체로 전환)"],
    ["중성지방", "글리세롤 + 지방산 3개", "글리세롤 → DHAP (glycolysis) / 지방산 → β 산화 → 아세틸 CoA"],
    ["단백질", "가수분해 → 아미노산 (초기에 ATP 소량 필요)", "아미노산별로 glycolysis·시트르산 회로의 특정 단계"]], widths=[3.0, 4.2, 4.95], size=13, rowh=0.8)
D.bullets(s, 0.6, 5.8, 12.1, 1.3, [
    "**β 산화**: 지방산에서 2C 아세틸기를 차례로 떼어 아세틸 CoA 생성 (NADH, FADH₂ 동반)",
    "지방산은 환원된 탄소가 많아 **질량당 에너지가 포도당보다 크다**",
    "아미노산의 아미노기는 질소 노폐물로 배출",
], size=15, gap=7)

s = D.slide("이화와 동화는 하나의 체계", kicker="5.11 통합")
D.box(s, 4.9, 3.0, 3.6, 1.4, "아세틸 CoA\n시트르산 회로 중간체\nglycolysis 중간체", fill="paleg", line="gold", size=14, bold=True)
for i, (t, x, y) in enumerate([("지방산 합성", 1.0, 1.5), ("아미노산 합성", 9.6, 1.5), ("핵산 합성", 1.0, 5.2), ("gluconeogenesis", 9.6, 5.2)]):
    D.box(s, x, y, 2.9, 0.9, t, fill="sky", line="teal", size=15, bold=True)
D.line(s, 4.9, 3.4, 3.9, 2.2, color="green", w=3, arrow=True); D.line(s, 8.5, 3.4, 9.6, 2.2, color="green", w=3, arrow=True)
D.line(s, 4.9, 4.0, 3.9, 5.3, color="green", w=3, arrow=True); D.line(s, 8.5, 4.0, 9.6, 5.3, color="green", w=3, arrow=True)
D.text(s, 4.9, 1.6, 3.6, 0.9, "분해 중간체가\n합성의 재료", size=14, color="navy", bold=True, align="c")
D.text(s, 0.6, 6.5, 12.1, 0.6, "**대사 풀**의 분자 농도는 놀랍도록 일정 = 합성과 분해를 정교하게 맞춘다 · 합성할 수 없는 분자 = **필수 영양소**", size=14, color="gray")

# ------------------------------------------------------------------ 요약
D.slide("핵심 정리", [
    "ATP는 발열 반응과 흡열 반응을 연결하는 **에너지 화폐**. 전자운반체(NAD⁺, FAD)는 산화로 얻은 전자를 나른다",
    "세포호흡: **glycolysis**(세포기질) → 피루브산 산화 → **시트르산 회로**(기질) → 산화적 인산화(내막)",
    "호흡사슬이 **H⁺ 기울기**를 만들고 **ATP 합성효소**가 화학삼투로 ATP 합성. O₂는 마지막 전자 수용체. 포도당 1분자 ≈ 30~32 ATP",
    "호흡은 ATP·시트르산에 의한 **되먹임 억제**와 AMP·ADP에 의한 활성화로 조절",
    "산소가 없으면 **발효**로 NAD⁺ 재생 — 순 ATP 2",
    "지방(β 산화)·단백질·다당류도 호흡 경로로 진입. 이화 중간체는 동화의 재료",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L04.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
