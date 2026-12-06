#!/usr/bin/env python3
"""C01-L05 슬라이드: 세포의 물질대사 — 생물 분자의 합성, 광합성 (교재 5장 후반). 도식은 모두 직접 그린 도형."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L05", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def flow(s, y, labels, fills=None, x0=0.5, bw=1.9, gap=0.35, size=13, h=0.95):
    for i, t in enumerate(labels):
        x = x0 + i * (bw + gap)
        D.box(s, x, y, bw, h, t, fill=(fills[i] if fills else "sky"), line="teal", size=size, bold=True)
        if i < len(labels) - 1:
            D.line(s, x + bw, y + h / 2, x + bw + gap, y + h / 2, color="red", w=3, arrow=True)


D.cover("일반생물학 · 제5강", "세포의 물질대사:\n생물 분자의 합성",
        "동화작용 · 광합성 명반응 · 캘빈 회로 · 광호흡 · C₄/CAM", "Principles of Life 5장 범위")

D.slide("학습 목표", [
    "**동화작용**으로 거대분자와 단위체가 합성되는 방식, 필수 영양소, gluconeogenesis를 설명한다",
    "광합성 전체 반응과 **명반응·탄소고정반응**의 분업을 설명한다",
    "빛, 색소, **흡수·작용 스펙트럼**, 광계(안테나 + 반응중심)를 설명한다",
    "광계 II·I의 **전자 흐름, 물의 산화, 광인산화**와 순환적 흐름을 설명한다",
    "**캘빈 회로** 3단계와 rubisco, **광호흡**의 비용을 설명한다",
    "**C₃, C₄, CAM** 식물의 CO₂ 고정 전략을 비교한다",
], kicker="OBJECTIVES", size=21)

# ================================================================== 1. 동화
D.section("1", "동화작용", "작은 분자에서 큰 분자로")

s = D.slide("동화작용: 거대분자와 단위체를 모두 만든다", kicker="5.12 동화작용")
D.table(s, 0.6, 1.6, 12.15, ["거대분자", "재료", "특징"], [
    ["글리코겐·녹말·셀룰로스", "포도당", "글리코사이드 결합으로 연결"], ["중성지방", "지방산 + 글리세롤", "특히 지방세포에서 합성·저장"],
    ["핵산", "뉴클레오타이드 (삼인산형)", "5′→3′ 방향으로 연결"], ["단백질", "아미노산", "리보솜에서 번역"]], widths=[3.4, 3.8, 4.95], size=14, rowh=0.55)
D.callout(s, 0.6, 5.3, 5.9, 1.6, "에너지 입력", "동화는 에너지가 드는 경로 → **ATP와 NADPH(환원력)**를 소비한다", size=15)
D.callout(s, 6.85, 5.3, 5.9, 1.6, "상호 조절", "같은 중간체를 쓰는 이화와 동화가 동시에 돌면 ATP만 낭비 → 한쪽을 켜면 다른 쪽을 끈다", fill="palgr", edge="green", size=15)

s = D.slide("단위체도 스스로 만든다", kicker="5.12 단위체 합성")
D.box(s, 4.9, 3.0, 3.6, 1.4, "아세틸 CoA\n시트르산 회로 중간체\nglycolysis 중간체", fill="paleg", line="gold", size=14, bold=True)
for t, x, y, c in [("지방산 합성", 1.0, 1.5, "sky"), ("아미노산 합성", 9.6, 1.5, "sky"), ("뉴클레오타이드(염기) 합성", 0.8, 5.2, "sky"), ("gluconeogenesis", 9.6, 5.2, "sky")]:
    D.box(s, x, y, 3.0, 0.9, t, fill=c, line="teal", size=15, bold=True)
D.line(s, 4.9, 3.4, 3.8, 2.2, color="green", w=3, arrow=True); D.line(s, 8.5, 3.4, 9.6, 2.2, color="green", w=3, arrow=True)
D.line(s, 4.9, 4.0, 3.8, 5.3, color="green", w=3, arrow=True); D.line(s, 8.5, 4.0, 9.6, 5.3, color="green", w=3, arrow=True)
D.bullets(s, 0.6, 6.3, 12.1, 0.9, ["**gluconeogenesis**: 피루브산·젖산 등 비탄수화물 → 포도당 (glycolysis의 비가역 3단계는 다른 효소로 우회)"], size=14, gap=4)

s = D.slide("필수 영양소와 대사 풀", kicker="5.12 영양")
D.bullets(s, 0.6, 1.6, 6.4, 5.3, [
    "**필수 영양소**: 세포가 합성하지 못해 환경에서 얻어야 하는 분자",
    "사람: 아미노산 9종, 필수 지방산, 비타민, 무기질",
    "**대사 풀**: 세포 안 모든 생화학 분자의 합",
    "농도가 놀랄 만큼 일정 → 합성과 분해를 정교하게 맞춘다",
], size=17, gap=11)
bars = [("합성 ↑", 3.3, "green"), ("분해 ↑", 2.2, "red")]
D.box(s, 7.8, 2.4, 4.6, 1.2, "대사 풀\n(일정하게 유지)", fill="paleg", line="gold", size=17, bold=True)
D.line(s, 7.0, 2.6, 7.75, 2.9, color="green", w=4, arrow=True); D.text(s, 6.9, 2.0, 1.5, 0.4, "합성", size=13, color="green", bold=True)
D.line(s, 10.1, 3.65, 10.1, 4.6, color="red", w=4, arrow=True); D.text(s, 10.25, 3.9, 1.5, 0.4, "분해", size=13, color="red", bold=True)

# ================================================================== 2. 광합성 개관
D.section("2", "광합성의 개관", "두 단계의 분업")

s = D.slide("광합성: 빛에너지로 CO₂를 탄수화물로", kicker="5.13 광합성")
D.text(s, 0.6, 1.4, 12.1, 0.6, "6 CO₂ + 12 H₂O + 빛 → C₆H₁₂O₆ + 6 O₂ + 6 H₂O", size=22, color="navy", bold=True)
D.box(s, 0.8, 2.5, 5.6, 2.3, "", fill="sky", line="teal")
D.text(s, 1.0, 2.55, 5.2, 0.5, "① 명반응 (틸라코이드 막)", size=17, color="teal", bold=True)
D.text(s, 1.0, 3.15, 5.2, 1.6, "빛 + H₂O → **O₂**\nADP + Pᵢ → **ATP**\nNADP⁺ → **NADPH**", size=16)
D.box(s, 6.9, 2.5, 5.85, 2.3, "", fill="palgr", line="green")
D.text(s, 7.1, 2.55, 5.5, 0.5, "② 탄소고정반응 (스트로마)", size=17, color="green", bold=True)
D.text(s, 7.1, 3.15, 5.5, 1.6, "CO₂ + ATP + NADPH\n→ **탄수화물(G3P)**\n→ ADP, NADP⁺ 재생", size=16)
D.line(s, 6.4, 3.3, 6.9, 3.3, color="red", w=4, arrow=True); D.line(s, 6.9, 4.2, 6.4, 4.2, color="navy", w=4, arrow=True)
D.text(s, 0.8, 5.1, 12, 1.8, "O₂는 **물에서** 나온다 (CO₂가 아님). 광합성은 호흡의 거꾸로이다: CO₂ 환원, 물 산화.\n독립영양생물 = 광합성 생물 / 종속영양생물 = 에너지를 독립영양생물에 의존", size=16, color="gray")

s = D.slide("엽록체 안의 분업", kicker="5.13 엽록체")
D.box(s, 0.8, 1.7, 6.0, 3.8, "", fill="palgr", line="green", shape="oval")
for k in range(3):
    for j in range(3):
        D.box(s, 1.7 + k * 1.4, 2.5 + j * 0.55, 1.1, 0.4, "", fill="green", line="navy", shape="rect")
D.text(s, 1.2, 4.4, 2.2, 0.4, "틸라코이드: 명반응", size=12, color="green", bold=True)
D.text(s, 3.6, 2.0, 2.8, 0.4, "스트로마: 캘빈 회로", size=12, color="teal", bold=True)
D.line(s, 5.2, 3.0, 4.9, 3.0, color="red", w=3, arrow=True)
D.table(s, 7.3, 1.7, 5.45, ["", "명반응", "탄소고정"], [["장소", "틸라코이드", "스트로마"], ["빛", "직접 필요", "직접 불필요"], ["투입", "빛, H₂O", "CO₂, ATP, NADPH"], ["산출", "O₂, ATP, NADPH", "G3P"]], widths=[1.0, 2.2, 2.25], size=13, rowh=0.6)
D.callout(s, 7.3, 5.0, 5.45, 1.8, "연결", "ADP·NADP⁺는 탄소고정에서 명반응으로, ATP·NADPH는 명반응에서 탄소고정으로 돌아다닌다.", size=14)

# ================================================================== 3. 빛과 색소
D.section("3", "빛과 색소", "광자 · 색소 · 스펙트럼 · 광계")

s = D.slide("빛은 광자로 온다: 파장이 짧을수록 에너지가 크다", kicker="5.14 빛")
cols = ["6C3483", "2E4A9E", "1B7F8C", "2E8B57", "C98A00", "E07B20", "C0392B"]
names = ["보라 400", "파랑 450", "청록 490", "초록 530", "노랑 580", "주황 610", "빨강 680 nm"]
for i, c in enumerate(cols):
    D.box(s, 0.8 + i * 1.7, 2.0, 1.65, 1.0, names[i], fill=c, size=12, color="white", bold=True, shape="rect")
D.line(s, 0.8, 3.4, 12.6, 3.4, color="navy", w=3, arrow=True)
D.text(s, 0.8, 3.5, 3, 0.4, "짧은 파장 = 에너지 큼", size=13, color="navy", bold=True)
D.text(s, 9.5, 3.5, 3.2, 0.4, "긴 파장 = 에너지 작음", size=13, color="navy", bold=True, align="r")
D.text(s, 0.6, 1.4, 12, 0.5, "가시광선 스펙트럼 (약 400~700 nm)", size=16, color="navy", bold=True)
D.bullets(s, 0.6, 4.3, 12.1, 2.6, [
    "빛은 열·화학 에너지로 바뀔 수 있는 에너지 형태이며 **광자**라는 개별 다발로 도착",
    "가시광선 광자는 원자 속 전자를 **고에너지 상태로 들뜨게** 할 만큼의 에너지",
    "**색소**: 가시광선 광자를 흡수하는 분자. 보이는 색 = 흡수되지 않고 반사·투과된 빛",
], size=16, gap=8)

s = D.slide("색소와 광자의 세 가지 만남", kicker="5.14 색소")
for i, (t, d, c) in enumerate([("반사·산란", "광자가 부딪쳐 튕김", "sky"), ("투과", "분자를 통과", "paleg"), ("흡수", "분자가 에너지를 얻음 → 전자 들뜸", "palgr")]):
    x = 0.7 + i * 4.2
    D.box(s, x, 1.7, 3.8, 0.7, t, fill=c, line="teal", size=18, bold=True)
    D.box(s, x, 2.4, 3.8, 1.0, d, fill="lgray", size=14)
    D.circle(s, x + 0.4, 4.4, 0.18, fill="gold")
    D.circle(s, x + 2.2, 4.4, 0.55, fill="palgr", line="green")
    if i == 0:
        D.line(s, x + 0.6, 4.4, x + 1.55, 4.1, color="gold", w=2.5, arrow=True); D.line(s, x + 1.55, 4.1, x + 0.9, 3.7, color="gold", w=2.5, arrow=True)
    elif i == 1:
        D.line(s, x + 0.6, 4.4, x + 3.2, 4.4, color="gold", w=2.5, arrow=True)
    else:
        D.line(s, x + 0.6, 4.4, x + 1.6, 4.4, color="gold", w=2.5, arrow=True)
D.callout(s, 0.7, 5.5, 12.0, 1.4, "잎이 초록인 이유", "엽록소는 청색·적색은 잘 흡수하지만 **초록 빛은 덜 흡수**해 반사·투과 → 초록으로 보인다.", size=15)

s = D.slide("흡수 스펙트럼과 작용 스펙트럼", kicker="5.14 스펙트럼")
x0, y0, W, H = 0.9, 5.4, 6.8, 3.2
D.line(s, x0, y0, x0, y0 - H - 0.2, color="gray", w=2, arrow=True); D.line(s, x0, y0, x0 + W + 0.2, y0, color="gray", w=2, arrow=True)
def curve(peaks, color, wd=3.5):
    pts = []
    for i in range(0, 81):
        t = i / 80
        v = sum(a * _m.exp(-((t - c) / w) ** 2) for a, c, w in peaks)
        pts.append((x0 + t * W, y0 - 0.1 - v * H))
    D.poly(s, pts, color=color, w=wd)
curve([(0.95, 0.12, 0.07), (0.85, 0.82, 0.07), (0.08, 0.5, 0.2)], "green")
curve([(0.6, 0.12, 0.1), (0.9, 0.78, 0.09), (0.3, 0.45, 0.15)], "orange", 2.5)
D.text(s, 0.6, 1.4, 7.6, 0.4, "엽록소 a의 흡수(초록) vs 생물의 작용 스펙트럼(주황)", size=13, color="navy", bold=True)
D.text(s, 0.9, 5.45, 7.0, 0.4, "400 nm            500            600            700", size=11, color="gray")
D.bullets(s, 8.3, 1.6, 4.45, 5.3, [
    "**흡수 스펙트럼**: 정제한 색소가 파장별로 흡수하는 양",
    "**작용 스펙트럼**: 생물이 파장별로 보이는 활성 (예: O₂ 발생)",
    "두 그래프의 차이 = **보조 색소**(카로티노이드 등)의 기여",
    "엥겔만의 실험: 호기성 세균이 모이는 위치로 활성 파장 확인",
], size=14, gap=10)

s = D.slide("광계: 안테나 복합체 + 반응중심", kicker="5.15 광계")
for k in range(10):
    a = _m.radians(36 * k)
    D.circle(s, 3.6 + 1.7 * _m.cos(a), 3.6 + 1.7 * _m.sin(a), 0.32, fill="palgr", line="green", text="Chl", size=9)
D.circle(s, 3.6, 3.6, 0.75, fill="palr", line="red", text="반응\n중심", size=13, bold=True)
D.circle(s, 3.6, 3.6, 1.6, fill=None, line="gold") if False else None
D.line(s, 0.9, 1.7, 2.4, 2.6, color="gold", w=3, arrow=True)
D.text(s, 0.6, 1.3, 2.0, 0.4, "광자", size=13, color="gold", bold=True)
D.line(s, 5.1, 3.6, 6.2, 3.6, color="red", w=3.5, arrow=True)
D.circle(s, 6.6, 3.6, 0.3, fill="orange", text="e⁻", size=12, color="white", bold=True)
D.text(s, 6.1, 4.1, 2.2, 0.6, "전자 수용체로", size=12, color="gray", align="c")
D.bullets(s, 8.2, 1.6, 4.55, 5.3, [
    "색소 + 막단백질 = **집광 복합체**",
    "여러 집광 복합체 = **안테나 복합체** (반응중심을 고리처럼 둘러쌈)",
    "엽록소가 흡수 → 들뜸(Chl\\*) → 이웃 엽록소로 에너지 전달 → **반응중심**에 모임",
    "반응중심이 **전자를 수용체에 넘겨 환원** = 빛 → 화학 에너지",
], size=14, gap=10)

# ================================================================== 4. 명반응
D.section("4", "명반응", "전자 전달과 광인산화")

s = D.slide("명반응의 전체 지도 (Z 도식)", kicker="5.16 명반응")
D.box(s, 0.5, 4.4, 12.3, 0.45, "틸라코이드 막", fill="paleg", line="gold", shape="rect", size=11, color="gray")
D.box(s, 0.8, 3.5, 1.9, 0.9, "H₂O → ½O₂\n+ 2H⁺ + 2e⁻", fill="sky", line="teal", size=12, bold=True)
D.box(s, 2.9, 3.0, 1.9, 1.4, "광계 II\nP680", fill="palgr", line="green", size=15, bold=True)
D.box(s, 5.3, 2.6, 2.3, 1.0, "전자 전달 사슬\n(H⁺ 펌프)", fill="palv", line="violet", size=13, bold=True)
D.box(s, 8.0, 2.2, 1.9, 1.4, "광계 I\nP700", fill="palgr", line="green", size=15, bold=True)
D.box(s, 10.5, 1.8, 2.2, 1.0, "NADP⁺ → NADPH", fill="palo", line="orange", size=13, bold=True)
D.line(s, 2.7, 3.9, 2.9, 3.9, color="navy", w=3, arrow=True)
D.line(s, 4.8, 3.3, 5.3, 3.1, color="red", w=3, arrow=True)
D.line(s, 7.6, 3.1, 8.0, 2.9, color="red", w=3, arrow=True)
D.line(s, 9.9, 2.6, 10.5, 2.3, color="red", w=3, arrow=True)
D.line(s, 3.8, 1.9, 3.8, 2.95, color="gold", w=3, arrow=True); D.text(s, 3.4, 1.5, 1.4, 0.4, "빛", size=13, color="gold", bold=True, align="c")
D.line(s, 8.9, 1.5, 8.9, 2.15, color="gold", w=3, arrow=True); D.text(s, 8.5, 1.1, 1.4, 0.4, "빛", size=13, color="gold", bold=True, align="c")
D.text(s, 0.5, 4.95, 12.3, 1.9, "전자 흐름: H₂O → 광계 II → 사슬 → 광계 I → NADPH (**비순환적**)\n사슬에서 H⁺가 스트로마 → 내강으로 펌프, 물의 산화로 내강에 H⁺ 추가 → 기울기를 따라 ATP 합성효소를 통해 **ATP**", size=15, color="navy", bold=True)

s = D.slide("광계 II와 물의 산화", kicker="5.16 광계 II")
D.box(s, 0.7, 1.7, 3.0, 1.2, "P680\n(680 nm)", fill="palgr", line="green", size=18, bold=True)
D.circle(s, 4.9, 2.3, 0.35, fill="orange", text="e⁻", size=13, color="white", bold=True)
D.line(s, 3.8, 2.3, 4.5, 2.3, color="red", w=3.5, arrow=True)
D.text(s, 5.4, 2.0, 5, 0.6, "들뜬 전자를 사슬로 내보냄 → Chl⁺ (산화됨)", size=14)
D.box(s, 0.7, 3.8, 3.0, 1.2, "H₂O", fill="sky", line="teal", size=18, bold=True)
D.line(s, 2.2, 3.75, 2.2, 2.95, color="navy", w=3.5, arrow=True)
D.text(s, 2.4, 3.2, 3.5, 0.4, "전자를 빼앗김", size=12, color="navy", bold=True)
D.callout(s, 5.2, 3.5, 7.55, 2.0, "물의 산화", "H₂O → ½ O₂ + 2 H⁺ + 2 e⁻\n엽록소 환원: 2e⁻ + 2Chl⁺ → 2Chl\n→ O₂ 방출, H⁺는 틸라코이드 내강에 쌓임", size=15)
D.text(s, 0.7, 5.8, 12, 1.0, "광합성의 O₂는 모두 이 반응에서 나온다 — 대기의 산소는 광합성의 부산물이다.", size=16, color="navy", bold=True)

s = D.slide("광인산화: 화학삼투로 ATP 합성", kicker="5.16 광인산화")
D.box(s, 0.6, 3.3, 7.0, 0.45, "", fill="paleg", line="gold", shape="rect")
D.text(s, 0.6, 1.5, 7.0, 0.4, "틸라코이드 내강: H⁺ 높음", size=13, color="orange", bold=True)
for k in range(9):
    D.circle(s, 0.9 + k * 0.75, 2.3 - (k % 2) * 0.2, 0.1, fill="orange")
D.box(s, 4.5, 2.6, 1.5, 2.8, "ATP\n합성효소", fill="palv", line="violet", size=13, bold=True)
D.line(s, 5.25, 1.9, 5.25, 2.55, color="orange", w=4, arrow=True)
D.circle(s, 5.25, 5.9, 0.3, fill="gold", text="ATP", size=10, color="white", bold=True)
D.line(s, 5.25, 5.45, 5.25, 5.6, color="gray", w=2, arrow=True)
D.text(s, 0.6, 6.4, 7.0, 0.4, "스트로마: H⁺ 낮음", size=13, color="gray", bold=True)
D.table(s, 8.0, 1.7, 4.75, ["", "광합성", "호흡"], [["전자 공여체", "물", "NADH·FADH₂"], ["최종 수용체", "NADP⁺", "O₂"], ["막", "틸라코이드", "미토콘드리아 내막"], ["H⁺ 축적", "내강", "막사이 공간"], ["에너지원", "빛", "유기물 산화"]], widths=[1.4, 1.65, 1.7], size=12, rowh=0.62)

s = D.slide("순환적 광인산화: ATP를 더 만들자", kicker="5.16 순환적 흐름")
D.box(s, 1.0, 2.2, 2.3, 1.2, "광계 I", fill="palgr", line="green", size=18, bold=True)
D.box(s, 5.2, 2.2, 3.4, 1.2, "전자 전달 사슬\n→ H⁺ 펌프 → ATP", fill="palv", line="violet", size=14, bold=True)
D.line(s, 3.4, 2.5, 5.1, 2.5, color="red", w=3.5, arrow=True)
D.line(s, 6.9, 3.5, 6.9, 4.3, color="red", w=3.5)
D.line(s, 6.9, 4.3, 2.2, 4.3, color="red", w=3.5)
D.line(s, 2.2, 4.3, 2.2, 3.5, color="red", w=3.5, arrow=True)
D.text(s, 3.2, 4.4, 4.0, 0.4, "전자가 광계 I로 되돌아옴", size=13, color="red", bold=True)
D.bullets(s, 0.6, 5.2, 12.1, 1.8, [
    "필요: 탄소고정반응은 **NADPH보다 ATP를 더 많이** 요구 (비순환적 흐름만으로는 비가 안 맞음)",
    "광계 I만 사용 → **ATP만 생성**, NADPH·O₂는 만들지 않음",
], size=16, gap=8)

# ================================================================== 5. 캘빈
D.section("5", "탄소고정반응", "캘빈 회로 · 광호흡 · C₄/CAM")

s = D.slide("캘빈 회로 (스트로마)", kicker="5.17 캘빈 회로")
D.box(s, 0.6, 3.0, 2.5, 1.0, "RuBP (5C)", fill="paleg", line="gold", size=16, bold=True)
D.circle(s, 1.3, 1.9, 0.35, fill="lgray", line="gray", text="CO₂", size=12, bold=True)
D.line(s, 1.4, 2.3, 1.7, 2.95, color="gray", w=3, arrow=True)
D.line(s, 3.1, 3.5, 4.2, 3.5, color="red", w=3.5, arrow=True)
D.text(s, 2.9, 2.6, 2.0, 0.7, "① 고정\nrubisco", size=12, color="red", bold=True, align="c")
D.box(s, 4.3, 3.0, 2.2, 1.0, "3PG (3C) × 2", fill="sky", line="teal", size=15, bold=True)
D.line(s, 6.5, 3.5, 7.6, 3.5, color="red", w=3.5, arrow=True)
D.text(s, 6.3, 2.5, 2.2, 0.9, "② 환원\nATP + NADPH", size=12, color="red", bold=True, align="c")
D.box(s, 7.7, 3.0, 2.2, 1.0, "G3P (3C)", fill="palgr", line="green", size=16, bold=True)
D.line(s, 10.0, 3.5, 11.0, 3.5, color="navy", w=3.5, arrow=True)
D.box(s, 11.0, 3.0, 1.75, 1.0, "순생산\n→ 당·녹말", fill="palo", line="orange", size=12, bold=True)
D.line(s, 8.8, 4.05, 8.8, 5.0, color="red", w=3.5); D.line(s, 8.8, 5.0, 1.8, 5.0, color="red", w=3.5); D.line(s, 1.8, 5.0, 1.8, 4.05, color="red", w=3.5, arrow=True)
D.text(s, 2.4, 5.1, 6.0, 0.5, "③ RuBP 재생 (ATP 소비)", size=14, color="red", bold=True)
D.bullets(s, 0.6, 5.8, 12.1, 1.3, ["CO₂ 3분자 고정 → G3P 6분자 중 5분자는 재생, **1분자가 순생산** / 포도당 1개 = 회로 6회, ATP 18 + NADPH 12"], size=14, gap=4)

s = D.slide("캘빈 회로의 산물은 어디로 가는가", kicker="5.17 산물")
D.box(s, 4.9, 1.6, 3.6, 0.9, "G3P (순생산)", fill="palgr", line="green", size=18, bold=True)
for i, (t, c) in enumerate([("세포기질 → 포도당·과당", "sky"), ("설탕 → 수송", "paleg"), ("녹말 → 엽록체에 저장", "palo")]):
    D.box(s, 0.8 + i * 4.1, 3.5, 3.8, 1.0, t, fill=c, line="teal", size=15, bold=True)
    D.line(s, 6.7, 2.55, 2.7 + i * 4.1, 3.45, color="gray", w=2.5, arrow=True)
D.callout(s, 0.8, 5.0, 11.95, 1.8, "에너지의 근원", "캘빈 회로가 만든 C–H 결합에 지구 생명이 쓰는 에너지가 사실상 모두 저장된다. 호흡의 기질(육탄당)도, 합성의 재료도 여기서 나온다.", size=16)

s = D.slide("rubisco의 이중성과 광호흡", kicker="5.18 광호흡")
D.box(s, 0.7, 3.2, 2.4, 1.1, "RuBP", fill="paleg", line="gold", size=18, bold=True)
D.box(s, 4.5, 1.6, 2.4, 1.0, "+ CO₂\n→ 3PG × 2", fill="palgr", line="green", size=15, bold=True)
D.box(s, 4.5, 4.7, 2.4, 1.0, "+ O₂\n→ 3PG + 2C 화합물", fill="palr", line="red", size=14, bold=True)
D.line(s, 3.2, 3.5, 4.4, 2.3, color="green", w=3.5, arrow=True); D.line(s, 3.2, 4.0, 4.4, 5.1, color="red", w=3.5, arrow=True)
D.text(s, 7.1, 1.7, 5.6, 0.9, "캘빈 회로 (정상)", size=15, color="green", bold=True)
D.text(s, 7.1, 4.6, 5.6, 1.4, "**광호흡**: ATP·환원력·탄소 소비 (손실)\n[O₂/CO₂ 비 ↑, 온도 ↑] → 더 심해짐", size=15, color="red")
D.callout(s, 0.7, 6.0, 12.05, 0.95, "덥고 건조한 날", "기공을 닫아 물을 아끼면 잎 안 CO₂ ↓, O₂ ↑ → rubisco가 O₂와 반응할 확률 증가", size=14)

s = D.slide("C₃ · C₄ · CAM: CO₂를 모으는 세 전략", kicker="5.19 식물 유형")
D.table(s, 0.6, 1.6, 12.15, ["유형", "첫 CO₂ 고정", "첫 산물", "분리 방식", "예"], [
    ["C₃", "rubisco (캘빈 회로)", "3PG (3C)", "없음", "벼, 밀"], ["C₄", "PEP 카복실화효소 (O₂와 반응 안 함)", "4C", "**공간**: 다른 세포에서 두 번 고정", "옥수수, 사탕수수"],
    ["CAM", "PEP 카복실화효소", "4C (밤에 저장)", "**시간**: 밤에 고정, 낮에 방출", "선인장, 파인애플"]], widths=[1.3, 3.7, 1.9, 3.5, 1.75], size=13, rowh=0.8)
D.box(s, 0.6, 4.9, 3.8, 1.0, "C₃: 한 세포에서 모두", fill="lgray", size=14, bold=True)
D.box(s, 4.7, 4.9, 3.8, 1.0, "C₄: 세포 A (고정) → 세포 B (rubisco 주위 CO₂ 농축)", fill="palgr", line="green", size=13, bold=True)
D.box(s, 8.8, 4.9, 3.95, 1.0, "CAM: 밤 (기공 열림, 저장) → 낮 (기공 닫힘, 방출)", fill="paleg", line="gold", size=13, bold=True)
D.text(s, 0.6, 6.2, 12.15, 0.8, "대가: 추가 ATP. 이득: 뜨겁고 건조한 환경에서도 광호흡 손실을 줄임", size=15, color="navy", bold=True)

s = D.slide("광합성과 호흡: 같은 도구, 반대 방향", kicker="정리")
D.table(s, 0.6, 1.6, 12.15, ["", "광합성", "호흡"], [
    ["에너지 방향", "빛 → 탄수화물 (동화)", "탄수화물 → ATP (이화)"], ["소기관", "엽록체", "미토콘드리아"],
    ["전자 운반체", "NADPH (환원력 공급)", "NADH·FADH₂ (환원력 수집)"], ["ATP 합성", "광인산화 (틸라코이드)", "산화적 인산화 (내막)"],
    ["CO₂ / O₂", "CO₂ 소비, O₂ 방출", "O₂ 소비, CO₂ 방출"]], widths=[2.5, 4.8, 4.85], size=15, rowh=0.72)
D.text(s, 0.6, 6.0, 12.15, 0.9, "식물세포는 두 소기관을 모두 가진다: 낮에는 합성하고 필요한 만큼 분해한다.", size=16, color="navy", bold=True)

D.slide("핵심 정리", [
    "동화작용은 **ATP와 NADPH**를 써서 거대분자와 단위체를 합성하며 이화와 같은 중간체를 공유·상호 조절",
    "광합성: **명반응**(틸라코이드; 빛 → O₂, ATP, NADPH) + **탄소고정반응**(스트로마; CO₂ → 탄수화물)",
    "광계 = 안테나 복합체 + 반응중심. 광계 II가 물을 산화하고 광계 I이 NADP⁺를 환원, 사슬이 H⁺ 기울기로 **ATP** 합성",
    "순환적 광인산화는 ATP만 보충한다 (탄소고정은 NADPH보다 ATP를 더 요구)",
    "**캘빈 회로**: 고정(rubisco) → 환원 → RuBP 재생. 광호흡은 rubisco의 O₂ 반응에서 오는 손실",
    "C₄는 **공간**, CAM은 **시간**으로 CO₂를 농축해 광호흡을 줄인다",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L05.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
