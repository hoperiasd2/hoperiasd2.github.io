#!/usr/bin/env python3
"""C01-L02 슬라이드: 고분자 — 지질, 탄수화물, 핵산, 단백질, 효소 (교재 3장 범위).
강의록 notes/C01-L02.md 와 같은 내용. 도식은 모두 직접 그린 도형이다."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L02", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


# ------------------------------------------------------------------ 그리기 보조
def hexring(s, cx, cy, r, fill="sky", line="teal", w=2):
    pts = [(cx + r * _m.cos(_m.radians(30 + 60 * k)), cy + r * _m.sin(_m.radians(30 + 60 * k))) for k in range(6)]
    pts.append(pts[0])
    return D.poly(s, pts, color=line, w=w, fill=fill)


def pentring(s, cx, cy, r, fill="sky", line="teal", w=2):
    pts = [(cx + r * _m.cos(_m.radians(-90 + 72 * k)), cy + r * _m.sin(_m.radians(-90 + 72 * k))) for k in range(5)]
    pts.append(pts[0])
    return D.poly(s, pts, color=line, w=w, fill=fill)


def zig_v(s, x, y, n, step=0.2, amp=0.1, color="gray", w=2.5, kink=None):
    """세로 지그재그 사슬. kink=(위치 index) 에서 이중결합 꺾임."""
    pts, cx = [(x, y)], x
    for i in range(1, n + 1):
        dx = amp if i % 2 else -amp
        if kink is not None and i >= kink:
            dx += 0.0
        cx = x + dx + (0.22 if (kink is not None and i >= kink) else 0)
        pts.append((cx, y + i * step))
    return D.poly(s, pts, color=color, w=w), pts


# ------------------------------------------------------------------ 표지
D.cover("일반생물학 · 제2강", "고분자:\n탄수화물, 지질, 단백질, 핵산",
        "지질 · 탄수화물 · 핵산 · 단백질 · 단백질의 기능과 효소", "Principles of Life 3장 범위")

s = D.slide("학습 목표", [
    "탄수화물·지질·단백질·핵산의 **단위체와 연결 결합**을 구분하고 탈수 축합/가수분해를 설명한다",
    "지방산·중성지방·인지질·스테로이드의 구조를 비교하고 **이중층의 자발적 형성**을 설명한다",
    "단당류의 **α/β 고리**와 글리코사이드 결합의 방향이 다당류의 성질을 가르는 방식을 설명한다",
    "뉴클레오타이드의 구성, **5′→3′ 합성**, DNA 이중가닥과 RNA, 복제·전사·번역의 관계를 설명한다",
    "아미노산 분류, 펩타이드 결합, **1~4차 구조**와 안정화 결합, 변성·재접힘을 설명한다",
    "리간드 결합, 보조인자, **효소의 촉매 원리와 조절**(억제, 다른자리입체성, 인산화)을 설명한다",
], kicker="OBJECTIVES", size=21)

# ------------------------------------------------------------------ 일반 원리
s = D.slide("세포의 구성과 네 가지 고분자", kicker="3.0 고분자의 일반 원리")
# 막대
for i, (n, v, c) in enumerate([("물", 70, "sky"), ("고분자", 28, "teal"), ("작은 분자", 2, "orange")]):
    D.box(s, 0.6, 1.6 + i * 0.7, v / 70 * 5.2, 0.5, "", fill=c, shape="rect")
    D.text(s, 0.65 + v / 70 * 5.2, 1.6 + i * 0.7, 2.2, 0.5, f"{n} {v}%", size=15, bold=True, anchor="m")
D.text(s, 0.6, 3.75, 5.4, 0.7, "전형적인 세포(예: 대장균)의 구성 비율. 같은 네 종류의 고분자가 모든 세포에서 발견된다.", size=13, color="gray")
D.table(s, 6.7, 1.55, 6.05, ["고분자", "단위체", "연결 결합"], [
    ["탄수화물", "단당류", "글리코사이드"], ["단백질", "아미노산", "펩타이드"],
    ["핵산", "뉴클레오타이드", "포스포다이에스터"], ["지질", "(중합체 아님)", "에스터"]],
    widths=[1.7, 2.2, 2.4], size=15, rowh=0.55)
D.bullets(s, 0.6, 4.6, 12.1, 2.4, [
    "탄수화물·단백질·핵산은 단위체(monomer)가 공유결합으로 이어진 **중합체**(polymer)이고, 사슬 안의 단위체를 **잔기**(residue)라 한다",
    "지질은 중합체가 아니라 **소수성**이라는 공통점으로 묶는다",
    "같은 단위체도 **순서와 수**에 따라 성질이 달라진다: 20종 아미노산 → 단백질 다양성, 4종 뉴클레오타이드 → 유전 정보",
], size=17, gap=7)

s = D.slide("단위체는 탈수 축합으로 이어지고 가수분해로 끊어진다", kicker="3.0 고분자의 일반 원리")
for i in range(3):
    D.box(s, 0.9 + i * 1.5, 1.8, 1.3, 0.8, "단위체", fill="sky", line="teal", size=14, bold=True)
D.line(s, 5.6, 2.2, 6.7, 2.2, color="red", arrow=True)
D.text(s, 5.45, 1.7, 1.5, 0.4, "탈수 축합", size=14, color="red", bold=True, align="c")
D.box(s, 6.9, 1.8, 2.7, 0.8, "단위체–단위체", fill="paleg", line="gold", size=14, bold=True)
D.circle(s, 10.1, 2.2, 0.4, fill="sky", line="teal", text="H₂O", size=12, bold=True)
D.text(s, 9.65, 2.65, 1.0, 0.3, "방출", size=11, color="gray", align="c")
D.line(s, 6.7, 3.2, 5.6, 3.2, color="navy", arrow=True)
D.text(s, 5.45, 3.25, 1.5, 0.4, "가수분해", size=14, color="navy", bold=True, align="c")
D.circle(s, 4.9, 3.2, 0.4, fill="sky", line="teal", text="H₂O", size=12, bold=True)
D.bullets(s, 0.6, 4.1, 12.1, 2.9, [
    "축합: 한쪽에서 H, 다른 쪽에서 hydroxyl기를 떼어 **물 한 분자가 나오고 공유결합** 생성",
    "가수분해: 물 한 분자가 들어가 결합을 끊음 — 소화 효소가 음식 고분자를 단위체로 분해",
    "고분자 합성은 에너지가 드는 반응 → 세포는 **ATP 또는 활성화된 단위체**로 반응을 진행시킨다",
    "고분자의 기능 = 단위체의 종류 + **배열**",
], size=18, gap=9)

# ================================================================== 지질
D.section("1", "지질", "물에 녹지 않는 분자들")

s = D.slide("지질은 구조적, 기능적으로 다양하다 — 공통점은 소수성", kicker="3.1 지질")
D.bullets(s, 0.6, 1.55, 6.3, 5.3, [
    "물에 녹지 않음: **불용성 · 소수성**",
    "비극성 공유결합 C–C, C–H가 많음 → 산화되면 에너지를 많이 낸다",
    "큰 지질일수록 van der Waals 힘이 많아 **녹는점이 높다**",
    "주요 역할: **에너지 저장**, **세포막 형성**, 신호(호르몬)",
    "중합체가 아니다",
], size=18, gap=9)
for i, (t, c, b) in enumerate([("지방산 · 중성지방", "orange", "에너지 저장"), ("인지질", "teal", "생체막"), ("왁스", "green", "방수막"),
                                ("카로티노이드", "gold", "빛 흡수(β-카로틴, 비타민 A)"), ("스테로이드", "violet", "콜레스테롤, 성호르몬")]):
    D.box(s, 7.3, 1.6 + i * 1.05, 2.6, 0.9, t, fill=c, size=15, color="white", bold=True)
    D.box(s, 9.9, 1.6 + i * 1.05, 2.85, 0.9, b, fill="lgray", size=14)

s = D.slide("지방산: 포화와 불포화", kicker="3.1 지방산")
# 포화
D.text(s, 0.6, 1.5, 4.3, 0.4, "포화 지방산 (팔미트산)", size=17, color="navy", bold=True)
D.circle(s, 1.1, 2.2, 0.2, fill="white", line="red", text="O", size=9)
D.text(s, 1.35, 2.0, 1.2, 0.4, "COOH", size=13, bold=True)
_, p1 = zig_v(s, 1.6, 2.5, 13, step=0.28, amp=0.13)
D.text(s, 0.6, 6.3, 2.8, 0.5, "모든 C–C가 단일결합 → 곧은 사슬", size=12, color="gray")
# 불포화
D.text(s, 4.9, 1.5, 4.3, 0.4, "불포화 지방산 (리놀레산)", size=17, color="navy", bold=True)
D.text(s, 5.15, 2.0, 1.2, 0.4, "COOH", size=13, bold=True)
pts = [(5.4, 2.5)]
x, y = 5.4, 2.5
for i in range(1, 14):
    dx = 0.13 if i % 2 else -0.13
    if i in (6, 7, 10, 11):
        dx = -0.2 if i % 2 else 0.2
    y += 0.28
    x = 5.4 + dx + (0.35 if i >= 7 else 0) + (0.35 if i >= 11 else 0)
    pts.append((x, y))
D.poly(s, pts, color="gray")
D.text(s, 5.75, 3.7, 1.8, 0.4, "C=C → 꺾임", size=12, color="red", bold=True)
D.text(s, 4.9, 6.3, 3.4, 0.5, "이중결합 자리에서 사슬이 꺾임", size=12, color="gray")
D.table(s, 9.0, 1.7, 3.75, ["", "포화", "불포화"], [["이중결합", "없음", "있음"], ["쌓임", "촘촘", "성김"], ["녹는점", "높음", "낮음"], ["체온에서", "고체", "액체"], ["예", "동물 지방", "식물성 기름"]],
        widths=[1.4, 1.2, 1.2], size=13, rowh=0.5)

s = D.slide("중성지방(트리글리세리드)의 합성: 에스터 결합 3개", kicker="3.1 중성지방")
D.box(s, 0.7, 1.7, 1.8, 2.4, "글리세롤\n(–OH ×3)", fill="palr", line="red", size=15, bold=True)
D.text(s, 2.55, 2.6, 0.5, 0.6, "+", size=28, align="c")
for i in range(3):
    D.box(s, 3.1 + i * 1.0, 1.7, 0.85, 2.4, "지방산", fill="paleg", line="gold", size=13, bold=True)
D.line(s, 6.4, 2.9, 7.5, 2.9, color="red", arrow=True)
D.text(s, 6.3, 2.45, 1.4, 0.4, "축합", size=14, color="red", bold=True, align="c")
D.circle(s, 6.95, 3.6, 0.38, fill="sky", line="teal", text="3 H₂O", size=10, bold=True)
D.box(s, 7.7, 1.7, 1.2, 2.4, "글리\n세롤", fill="palr", line="red", size=14, bold=True)
for i in range(3):
    D.box(s, 9.0 + i * 0.9, 1.7, 0.8, 2.4, "지방산", fill="paleg", line="gold", size=12, bold=True)
D.text(s, 7.6, 4.15, 5.6, 0.4, "에스터 결합 3개를 가진 트리글리세리드", size=14, color="navy", bold=True)
D.bullets(s, 0.6, 4.8, 12.1, 2.2, [
    "지방은 상온(약 20 °C)에서 고체, 기름은 액체 — 극성이 거의 없고 **극히 소수성**",
    "단위 질량당 저장 에너지가 탄수화물의 **두 배 가까이** → 장기 에너지 저장에 알맞다",
    "에스터 결합이 만들어질 때마다 물 한 분자가 빠지는 **축합 반응**",
], size=17, gap=7)

s = D.slide("인지질: 친수성 머리와 소수성 꼬리", kicker="3.1 인지질")
D.box(s, 0.7, 1.7, 2.6, 0.75, "콜린", fill="sky", line="teal", size=15, bold=True)
D.box(s, 0.7, 2.5, 2.6, 0.75, "인산 (음전하)", fill="paleg", line="gold", size=15, bold=True)
D.box(s, 0.7, 3.3, 2.6, 0.75, "글리세롤", fill="palr", line="red", size=15, bold=True)
D.box(s, 0.7, 4.1, 1.2, 2.6, "지방산\n꼬리 1", fill="lgray", line="gray", size=13, bold=True)
D.box(s, 2.1, 4.1, 1.2, 2.6, "지방산\n꼬리 2", fill="lgray", line="gray", size=13, bold=True)
D.line(s, 3.4, 2.1, 4.1, 2.1, color="teal")
D.text(s, 4.15, 1.75, 3.6, 1.8, "**친수성 머리**\n인산기의 음전하 때문에 물과 상호작용", size=15)
D.line(s, 3.4, 5.4, 4.1, 5.4, color="gray")
D.text(s, 4.15, 4.9, 3.6, 1.6, "**소수성 꼬리**\n비극성 탄화수소 사슬, 물에서 밀려남", size=15)
D.callout(s, 8.0, 1.7, 4.75, 2.1, "amphipathic (양쪽 성질)", "한 분자 안에 친수성 부분과 소수성 부분이 함께 있어서 물속에서 스스로 배열한다. 세제도 같은 성질이다.", size=14)
D.bullets(s, 8.0, 4.1, 4.75, 2.8, [
    "글리세롤 + 지방산 2개 + 인산 화합물 1개",
    "중성지방과 달리 한쪽 끝이 친수성",
], size=15, gap=6)

s = D.slide("인지질은 물속에서 이중층(bilayer)을 이룬다", kicker="3.1 생체막")
D.text(s, 0.6, 1.45, 4.5, 0.4, "물", size=14, color="teal", bold=True)
D.box(s, 0.6, 1.8, 7.0, 3.6, "", fill="sky", shape="rect")
D.text(s, 0.65, 5.1, 3, 0.3, "물", size=14, color="teal", bold=True)
for i in range(11):
    x = 0.95 + i * 0.6
    D.circle(s, x, 2.55, 0.2, fill="orange")
    D.line(s, x - 0.07, 2.75, x - 0.07, 3.55, color="gray")
    D.line(s, x + 0.07, 2.75, x + 0.07, 3.55, color="gray")
    D.circle(s, x, 4.5, 0.2, fill="orange")
    D.line(s, x - 0.07, 4.3, x - 0.07, 3.6, color="gray")
    D.line(s, x + 0.07, 4.3, x + 0.07, 3.6, color="gray")
D.text(s, 7.7, 2.35, 2.5, 0.8, "친수성 머리\n물 쪽으로", size=13, color="orange", bold=True)
D.text(s, 7.7, 3.25, 2.5, 0.8, "소수성 꼬리\n안쪽에서 서로 밀집", size=13, color="gray", bold=True)
D.text(s, 7.7, 4.25, 2.5, 0.8, "친수성 머리\n물 쪽으로", size=13, color="orange", bold=True)
D.bullets(s, 0.6, 5.55, 12.1, 1.5, [
    "소수성 꼬리가 물에서 밀려나고 머리가 물과 상호작용하기 때문에 **자발적으로 형성**",
    "생체막 = 인지질 이중층 + 박힌/붙은 단백질 + 콜레스테롤. 이온 같은 친수성 분자는 직접 통과하지 못한다 (수송 단백질 필요)",
], size=15, gap=4)
D.callout(s, 10.1, 1.8, 2.65, 3.6, "지단백질", "인지질 한 겹과 단백질이 콜레스테롤·중성지방을 감싼 구형 입자 → 혈액에서 지질 운반", fill="palv", edge="violet", size=13)

s = D.slide("왁스 · 카로티노이드 · 스테로이드", kicker="3.1 그 밖의 지질")
cards = [("왁스", "orange", "지방산 + 긴 사슬 알코올 (에스터)\n매우 소수성\n식물 잎 표면·곤충 외골격의 **방수막**"),
         ("카로티노이드", "gold", "탄소 5개 분지 단위가 반복\n단일·이중결합이 **번갈아** 배열\n빛에너지 흡수 — β-카로틴, 비타민 A"),
         ("스테로이드", "violet", "탄소 17개의 **융합된 4개 고리**\n콜레스테롤: 동물 세포막의 유동성 조절\n에스트라디올: 성호르몬")]
for i, (t, c, b) in enumerate(cards):
    x = 0.6 + i * 4.1
    D.box(s, x, 1.6, 3.95, 0.6, t, fill=c, size=19, color="white", bold=True)
    D.box(s, x, 2.2, 3.95, 2.3, "", fill="lgray")
    D.text(s, x + 0.15, 2.3, 3.65, 2.2, b, size=15)
hexring(s, 1.5, 5.6, 0.45, "palv", "violet"); hexring(s, 2.28, 5.6, 0.45, "palv", "violet")
hexring(s, 3.06, 5.6, 0.45, "palv", "violet"); pentring(s, 3.75, 5.45, 0.42, "palv", "violet")
D.text(s, 0.6, 6.25, 4.2, 0.4, "스테로이드 골격 (6-6-6-5 고리)", size=12, color="gray", align="c")
D.callout(s, 5.2, 4.8, 7.55, 2.0, "생각해 보기", "비타민 A는 극성인 –OH를 가졌는데도 왜 지질인가?\n→ 큰 탄화수소 골격이 대부분이라 전체적으로 소수성이다.", fill="paleg", edge="gold", size=14)

# ================================================================== 탄수화물
D.section("2", "탄수화물", "단순당에서 다당류까지")

s = D.slide("탄수화물은 단당류로부터 만들어진다", kicker="3.2 탄수화물")
D.text(s, 0.6, 1.45, 12, 0.5, "일반식 (CH₂O)ₙ  —  우선적인 에너지원, 구조 재료, 세포 인식", size=18, color="navy", bold=True)
D.table(s, 0.6, 2.2, 12.15, ["분류", "구성", "예"], [
    ["단당류 (5탄당, pentose)", "탄소 5개", "리보스, 데옥시리보스"],
    ["단당류 (6탄당, hexose)", "탄소 6개", "포도당, 과당, 갈락토스, 만노스"],
    ["이당류", "단당류 2개", "설탕, 맥아당, 젖당, 셀로비오스"],
    ["올리고당", "단당류 3~10개", "세포 표면의 인식 신호"],
    ["다당류", "수백~수천 개", "셀룰로스, 녹말, 글리코겐, 키틴"]], widths=[3.6, 3.0, 5.5], size=16, rowh=0.62)
D.text(s, 0.6, 6.0, 12.15, 0.9, "단당류는 곧은 사슬로도 존재하지만 **물속에서는 대부분 고리 구조**. 단순 탄수화물 = 단당류 + 이당류.", size=16, color="gray")

s = D.slide("포도당의 고리 형성: α형과 β형", kicker="3.2 단당류의 구조")
# 직선형
D.text(s, 0.6, 1.5, 2.8, 0.4, "직선형", size=15, color="navy", bold=True)
for i, t in enumerate(["C1  H–C=O  (알데하이드)", "C2  H–C–OH", "C3  HO–C–H", "C4  H–C–OH", "C5  H–C–OH", "C6  CH₂OH"]):
    D.text(s, 0.6, 1.95 + i * 0.5, 3.2, 0.45, t, size=12, color="ink")
D.line(s, 3.9, 3.4, 4.7, 3.4, color="gray", arrow=True, both=True)
D.text(s, 3.7, 2.9, 1.2, 0.4, "C5–OH가\nC1 공격", size=10, color="gray", align="c")
# 고리
hexring(s, 6.1, 3.3, 0.9, "sky", "teal")
D.text(s, 5.75, 3.05, 0.7, 0.5, "O", size=14, color="red", bold=True, align="c")
D.text(s, 6.65, 2.5, 0.8, 0.4, "C1", size=12, color="gray")
D.text(s, 5.2, 4.1, 2.0, 0.4, "중간형 고리", size=13, color="navy", bold=True, align="c")
D.line(s, 7.4, 3.0, 8.2, 2.3, color="gray", arrow=True)
D.line(s, 7.4, 3.6, 8.2, 4.3, color="gray", arrow=True)
hexring(s, 9.2, 2.1, 0.7, "palgr", "green"); hexring(s, 9.2, 4.6, 0.7, "palo", "orange")
D.text(s, 8.2, 2.9, 2.1, 0.4, "α-D-포도당: C1의 –OH가 **아래**", size=12, color="green", bold=True, align="c")
D.text(s, 8.2, 5.4, 2.1, 0.4, "β-D-포도당: C1의 –OH가 **위**", size=12, color="orange", bold=True, align="c")
D.text(s, 10.2, 1.9, 2.5, 0.8, "α ↔ β 는 수용액에서 서로 전환", size=12, color="gray")
D.bullets(s, 0.6, 5.3, 6.9, 1.7, [
    "C5의 hydroxyl기가 C1(알데하이드 탄소)과 반응해 고리가 닫힘",
    "새로 생긴 C1–OH 방향이 α/β를 정한다 → 이후 **중합체의 성질**을 가른다",
], size=14, gap=4)

s = D.slide("같은 분자식, 다른 분자: 단당류의 이성질체", kicker="3.2 단당류")
D.table(s, 0.6, 1.6, 7.4, ["단당류", "탄소", "분자식", "특징"], [
    ["리보스", "5", "C₅H₁₀O₅", "C2에 –OH (RNA)"],
    ["데옥시리보스", "5", "C₅H₁₀O₄", "C2에 –H (DNA)"],
    ["α-포도당", "6", "C₆H₁₂O₆", "C1–OH 아래"],
    ["β-포도당", "6", "C₆H₁₂O₆", "C1–OH 위"],
    ["만노스", "6", "C₆H₁₂O₆", "C2 방향만 포도당과 다름"],
    ["과당", "6", "C₆H₁₂O₆", "케톤기, 5각 고리"]], widths=[1.9, 0.9, 1.9, 2.7], size=14, rowh=0.6)
D.callout(s, 8.4, 1.6, 4.35, 2.2, "의미", "원자의 개수가 같아도 배열이 다르면 **화학적 성질과 생물학적 기능이 다르다**. 리보스·데옥시리보스는 –OH 하나 차이로 RNA와 DNA의 안정성이 달라진다.", size=14)
hexring(s, 9.3, 5.4, 0.7, "palgr", "green"); hexring(s, 10.8, 5.4, 0.7, "palo", "orange"); pentring(s, 12.1, 5.35, 0.55, "paleg", "gold")
D.text(s, 8.5, 6.3, 1.6, 0.4, "포도당", size=12, align="c"); D.text(s, 10.0, 6.3, 1.6, 0.4, "만노스", size=12, align="c"); D.text(s, 11.4, 6.3, 1.4, 0.4, "과당", size=12, align="c")

s = D.slide("글리코사이드 결합이 단당류를 잇는다", kicker="3.2 이당류")
hexring(s, 1.7, 2.6, 0.7, "palgr", "green"); hexring(s, 4.5, 2.6, 0.7, "palo", "orange")
D.text(s, 0.9, 3.5, 1.7, 0.4, "단당류 1", size=12, align="c"); D.text(s, 3.7, 3.5, 1.7, 0.4, "단당류 2", size=12, align="c")
D.text(s, 2.6, 2.2, 0.7, 0.5, "+", size=28, align="c")
D.line(s, 5.4, 2.6, 6.6, 2.6, color="red", arrow=True)
D.text(s, 5.2, 2.1, 1.6, 0.4, "축합", size=13, color="red", bold=True, align="c")
D.circle(s, 6.0, 3.3, 0.35, fill="sky", line="teal", text="H₂O", size=10, bold=True)
hexring(s, 7.7, 2.6, 0.7, "palgr", "green"); hexring(s, 10.5, 2.6, 0.7, "palo", "orange")
D.circle(s, 9.1, 2.6, 0.17, fill="red", text="O", size=9, color="white", bold=True)
D.line(s, 8.3, 2.6, 8.93, 2.6, color="gray"); D.line(s, 9.27, 2.6, 9.9, 2.6, color="gray", w=3)
D.text(s, 7.9, 1.5, 3.4, 0.4, "글리코사이드 결합 (C–O–C)", size=14, color="navy", bold=True, align="c")
D.table(s, 0.6, 4.1, 12.15, ["이당류", "구성", "결합", "비고"], [
    ["설탕", "포도당 + 과당", "α-1,2", "식물의 수송 당"], ["맥아당", "포도당 + 포도당", "α-1,4", "녹말 분해 산물"],
    ["셀로비오스", "포도당 + 포도당", "β-1,4", "셀룰로스의 단위"], ["젖당", "갈락토스 + 포도당", "β-1,4", "lactase로 분해"]],
    widths=[2, 3.2, 1.6, 5.3], size=14, rowh=0.55)

s = D.slide("다당류: 결합 방향과 분지가 기능을 정한다", kicker="3.2 다당류")
def chain(x, y, n, color, branches=(), dx=0.46):
    for i in range(n):
        D.circle(s, x + i * dx, y, 0.15, fill=color)
        if i:
            D.line(s, x + (i - 1) * dx + 0.15, y, x + i * dx - 0.15, y, color="gray")
    for bi, blen in branches:
        bx = x + bi * dx
        for j in range(blen):
            D.circle(s, bx + 0.1 * (j + 1), y - 0.42 * (j + 1) * 0.9, 0.13, fill=color)
            D.line(s, bx + 0.1 * j, y - 0.42 * j * 0.9 - 0.13 * (1 if j else 0), bx + 0.1 * (j + 1), y - 0.42 * (j + 1) * 0.9 + 0.13, color="gray")
for k, (t, c, y) in enumerate([("셀룰로스 (β-1,4, 분지 없음)", "green", 2.05), ("녹말 (α-1,4 + α-1,6 분지)", "orange", 3.75), ("글리코겐 (분지가 가장 많음)", "violet", 5.4)]):
    D.text(s, 0.6, y - 0.55, 6, 0.4, t, size=14, bold=True, color=c)
chain(0.8, 2.3, 8, "green")
chain(0.8, 2.52, 8, "green")
chain(0.8, 4.45, 9, "orange", branches=[(3, 2), (6, 2)])
chain(0.8, 6.3, 9, "violet", branches=[(1, 2), (3, 2), (5, 2), (7, 2)])
D.table(s, 6.6, 1.6, 6.15, ["다당류", "결합", "분지", "기능"], [
    ["셀룰로스", "β-1,4", "없음", "식물 세포벽 구조 (사슬 사이 수소결합, 사람은 소화 못함)"],
    ["녹말", "α-1,4 / α-1,6", "있음", "식물의 저장 에너지"],
    ["글리코겐", "α-1,4 / α-1,6", "매우 많음", "동물·균류·세균의 저장 에너지 (빠른 동원)"],
    ["키틴", "β-1,4", "—", "곤충 외골격, 균류 세포벽"]], widths=[1.3, 1.5, 1.1, 3.3], size=12, rowh=0.7)
D.text(s, 6.6, 6.2, 6.15, 0.9, "물 분자와 닿는 말단이 가장 많은 것은 **글리코겐**. 가지가 많으면 분해 효소가 여러 말단에 동시에 작용한다.", size=13, color="gray")

# ================================================================== 핵산
D.section("3", "핵산", "정보를 담은 고분자")

s = D.slide("뉴클레오타이드는 핵산의 조립 단위이다", kicker="3.3 핵산")
for i in range(3):
    D.circle(s, 1.1 + i * 0.7, 3.0, 0.3, fill="gold", text="P", size=13, color="white", bold=True)
pentring(s, 3.9, 3.0, 0.55, "sky", "teal")
D.text(s, 3.55, 2.75, 0.7, 0.5, "당", size=13, bold=True, align="c")
D.box(s, 4.9, 2.55, 1.2, 0.9, "염기", fill="palgr", line="green", size=15, bold=True)
D.line(s, 4.43, 3.0, 4.9, 3.0, color="gray")
D.text(s, 0.7, 3.55, 2.6, 0.4, "인산기 1~3개 (5′ 탄소)", size=12, color="gray")
D.text(s, 3.3, 3.6, 1.3, 0.4, "리보스 / 데옥시리보스", size=11, color="gray")
D.text(s, 0.6, 1.5, 6.5, 0.5, "뉴클레오타이드 = 당 + 염기 + 인산 (1~3개)", size=18, color="navy", bold=True)
D.text(s, 0.6, 4.3, 6.0, 0.5, "뉴클레오사이드 = 당 + 염기 (인산 없음)", size=15, color="gray")
D.table(s, 7.0, 1.6, 5.75, ["", "DNA", "RNA"], [["당", "데옥시리보스", "리보스"], ["염기", "A, G, C, **T**", "A, G, C, **U**"], ["가닥", "대개 이중", "대개 단일"], ["기능", "정보 저장", "정보 전달·발현·촉매"]],
        widths=[1.2, 2.3, 2.3], size=14, rowh=0.55)
D.bullets(s, 0.6, 4.9, 12.1, 2.0, [
    "당 탄소는 염기 탄소와 구별하려고 프라임(′)을 붙여 **1′~5′**로 부른다",
    "ATP·GTP(에너지), NAD⁺·FAD(보조효소 성분), cAMP(신호)도 뉴클레오타이드 계열 → 하나의 분자가 여러 역할",
], size=15, gap=5)

s = D.slide("염기는 두 부류: 피리미딘과 퓨린", kicker="3.3 염기")
D.text(s, 0.6, 1.5, 5.5, 0.4, "피리미딘 (고리 1개)", size=17, color="teal", bold=True)
for i, (n, c) in enumerate([("C 시토신", "sky"), ("T 타이민", "palo"), ("U 유라실", "palr")]):
    hexring(s, 1.4 + i * 1.9, 2.8, 0.55, c, "teal")
    D.text(s, 0.5 + i * 1.9, 3.55, 1.8, 0.4, n, size=14, bold=True, align="c")
D.text(s, 6.6, 1.5, 5.5, 0.4, "퓨린 (고리 2개)", size=17, color="orange", bold=True)
for i, (n, c) in enumerate([("A 아데닌", "palo"), ("G 구아닌", "sky")]):
    hexring(s, 7.4 + i * 2.8, 2.8, 0.55, c, "orange"); pentring(s, 8.2 + i * 2.8, 2.55, 0.4, c, "orange")
    D.text(s, 6.9 + i * 2.8, 3.55, 2.2, 0.4, n, size=14, bold=True, align="c")
D.table(s, 0.6, 4.0, 12.15, ["염기", "A", "G", "C", "T", "U"], [["DNA", "●", "●", "●", "●", "—"], ["RNA", "●", "●", "●", "—", "●"]], widths=[2, 1.4, 1.4, 1.4, 1.4, 1.4], size=15, rowh=0.55)
D.text(s, 0.6, 6.2, 12.15, 0.9, "T는 DNA에만, U는 RNA에만 있다. A·C·G는 둘 모두에 있다. 2고리 퓨린과 1고리 피리미딘이 짝을 이루므로 이중가닥의 폭이 일정하다.", size=15, color="gray")

s = D.slide("핵산은 5′에서 3′ 방향으로 합성된다", kicker="3.3 포스포다이에스터 결합")
# 기존 사슬
for i in range(3):
    y = 1.7 + i * 1.0
    D.circle(s, 1.4, y + 0.35, 0.22, fill="gold", text="P", size=10, color="white", bold=True)
    pentring(s, 2.4, y + 0.35, 0.35, "sky", "teal")
    D.box(s, 3.2, y + 0.1, 0.8, 0.5, "염기", fill="palgr", line="green", size=11)
    D.line(s, 1.62, y + 0.35, 2.05, y + 0.35, color="gray")
    if i < 2:
        D.line(s, 2.4, y + 0.7, 1.4, y + 1.13, color="gray")
D.text(s, 0.6, 1.4, 1.5, 0.3, "5′ 말단", size=12, color="red", bold=True)
D.text(s, 0.6, 4.7, 1.7, 0.3, "3′-OH 말단", size=12, color="red", bold=True)
# 새 뉴클레오타이드
for i in range(3):
    D.circle(s, 5.6 + i * 0.55, 5.55, 0.22, fill="gold", text="P", size=10, color="white", bold=True)
pentring(s, 7.6, 5.55, 0.35, "palo", "orange")
D.box(s, 8.2, 5.3, 0.8, 0.5, "염기", fill="palgr", line="green", size=11)
D.line(s, 2.4, 4.65, 5.5, 5.35, color="red", arrow=True, dash=True)
D.text(s, 2.6, 4.6, 2.9, 0.4, "3′-OH가 5′-인산을 공격", size=12, color="red", bold=True)
D.callout(s, 7.3, 1.6, 5.45, 3.1, "반응의 논리", "• 새 뉴클레오타이드는 **삼인산** 형태로 들어옴\n• 사슬 끝 3′-OH와 새 뉴클레오타이드의 5′-인산 사이에 **포스포다이에스터 결합**\n• 두 인산이 **피로인산(PPᵢ)**으로 떨어지며 그 에너지가 반응을 이끈다\n→ 사슬은 3′ 끝에서만 길어진다", size=14)
D.text(s, 7.3, 6.15, 5.45, 0.9, "20개 안팎: 올리고뉴클레오타이드\n긴 사슬: 폴리뉴클레오타이드 — 생물계에서 가장 긴 중합체", size=14, color="gray")

s = D.slide("염기쌍: 상보적이고 수소결합으로 연결된다", kicker="3.3 염기쌍")
def pair(y, a, b, n, ca, cb):
    D.box(s, 0.8, y, 1.4, 0.8, a, fill=ca, line="teal", size=22, bold=True)
    D.box(s, 4.2, y, 1.4, 0.8, b, fill=cb, line="orange", size=22, bold=True)
    for k in range(n):
        D.line(s, 2.3, y + 0.15 + k * (0.5 / max(n - 1, 1)) + 0.0, 4.1, y + 0.15 + k * (0.5 / max(n - 1, 1)), color="red", dash=True)
    D.text(s, 2.2, y + 0.75, 2.0, 0.4, f"수소결합 {n}개", size=13, color="red", bold=True, align="c")
pair(2.0, "T", "A", 2, "palo", "sky")
pair(4.3, "C", "G", 3, "sky", "palo")
D.bullets(s, 7.0, 1.7, 5.75, 5.2, [
    "**A–T** (RNA에서는 A–U)  수소결합 2개",
    "**G–C**  수소결합 3개",
    "→ G–C 쌍을 분리하는 데 **더 많은 에너지**가 필요 (G–C 함량이 높을수록 DNA가 높은 온도에서 풀림)",
    "한 가닥의 서열이 다른 가닥의 서열을 결정 → **복제·전사의 기반**",
    "RNA도 단일가닥 안에서 상보적 서열끼리 염기쌍을 만든다",
], size=17, gap=9)

s = D.slide("DNA: 역평행 이중가닥, RNA: 접히는 단일가닥", kicker="3.3 DNA와 RNA의 구조")
# DNA
D.box(s, 1.2, 1.6, 0.5, 4.0, "", fill="palv", line="violet", shape="rect")
D.box(s, 4.4, 1.6, 0.5, 4.0, "", fill="palv", line="violet", shape="rect")
D.line(s, 1.45, 1.65, 1.45, 5.55, color="violet", arrow=True)
D.line(s, 4.65, 5.55, 4.65, 1.65, color="violet", arrow=True)
D.text(s, 0.9, 1.25, 1.2, 0.3, "5′", size=14, color="red", bold=True, align="c"); D.text(s, 0.9, 5.65, 1.2, 0.3, "3′", size=14, color="red", bold=True, align="c")
D.text(s, 4.1, 1.25, 1.2, 0.3, "3′", size=14, color="red", bold=True, align="c"); D.text(s, 4.1, 5.65, 1.2, 0.3, "5′", size=14, color="red", bold=True, align="c")
for i, (a, b, n) in enumerate([("A", "T", 2), ("G", "C", 3), ("T", "A", 2), ("C", "G", 3)]):
    y = 1.85 + i * 0.9
    D.box(s, 1.9, y, 0.8, 0.55, a, fill="palo" if a in "AG" else "sky", size=14, bold=True)
    D.box(s, 3.4, y, 0.8, 0.55, b, fill="palo" if b in "AG" else "sky", size=14, bold=True)
    D.line(s, 2.7, y + 0.27, 3.4, y + 0.27, color="red", dash=True)
D.text(s, 1.0, 6.15, 4.4, 0.8, "두 가닥은 서로 **역평행**\n당-인산 뼈대는 바깥, 염기쌍은 안쪽", size=13, color="gray", align="c")
D.bullets(s, 6.0, 1.6, 6.75, 2.5, [
    "퓨린(2고리)+피리미딘(1고리) 짝 → 이중나선의 **폭이 일정**",
    "두 가닥은 **오른손 방향**의 이중나선으로 꼬인다",
], size=16, gap=6)
# RNA hairpin
D.text(s, 6.0, 3.6, 6, 0.4, "RNA 단일가닥의 접힘 (헤어핀)", size=15, color="navy", bold=True)
for k in range(5):
    D.circle(s, 7.0, 4.2 + k * 0.38, 0.12, fill="teal")
    D.circle(s, 8.2, 4.2 + k * 0.38, 0.12, fill="orange")
    D.line(s, 7.12, 4.2 + k * 0.38, 8.08, 4.2 + k * 0.38, color="red", dash=True)
D.poly(s, [(7.0, 4.2), (7.2, 3.9), (7.6, 3.75), (8.0, 3.9), (8.2, 4.2)], color="gray")
D.text(s, 6.2, 6.1, 5.5, 0.9, "상보적 서열이 짧은 이중가닥을 만들어 **고유한 3차원 구조**를 이룬다. 일부 RNA는 효소처럼 촉매 (리보자임).", size=13, color="gray")

s = D.slide("DNA는 정보를 운반하고 RNA를 통해 발현된다", kicker="3.3 정보의 흐름")
D.box(s, 0.6, 1.8, 2.4, 1.0, "DNA", fill="palv", line="violet", size=22, bold=True)
D.line(s, 3.0, 2.3, 4.7, 2.3, color="gray", arrow=True); D.text(s, 3.0, 1.85, 1.7, 0.4, "전사", size=14, bold=True, color="navy", align="c")
D.box(s, 4.8, 1.8, 2.4, 1.0, "RNA", fill="palo", line="orange", size=22, bold=True)
D.line(s, 7.2, 2.3, 8.9, 2.3, color="gray", arrow=True); D.text(s, 7.2, 1.85, 1.7, 0.4, "번역", size=14, bold=True, color="navy", align="c")
D.box(s, 9.0, 1.8, 2.4, 1.0, "단백질", fill="palgr", line="green", size=22, bold=True)
D.line(s, 1.8, 2.85, 1.8, 3.6, color="gray", arrow=True)
D.text(s, 1.95, 3.0, 2.8, 0.4, "복제 (DNA 전체)", size=13, bold=True, color="navy")
D.box(s, 0.6, 3.65, 2.4, 0.8, "DNA × 2", fill="palv", line="violet", size=18, bold=True)
D.bullets(s, 0.6, 4.7, 12.1, 2.3, [
    "**복제**: DNA 전체가 정확히 같은 분자로 복사. 기존 두 가닥이 각각 **주형**이 되어 상보적 염기쌍으로 새 가닥 합성",
    "**전사**: DNA 일부(유전자)의 서열을 RNA로 합성 / **번역**: RNA 서열 정보로 단백질 합성",
    "**유전자**: 그 자체로 기능하거나 RNA로 전사되는 DNA 서열 — 모든 세포에서 항상 발현되지는 않는다. **유전체**: 완전한 DNA 세트",
], size=15, gap=6)

# ================================================================== 단백질
D.section("4", "단백질", "아미노산에서 입체 구조까지")

s = D.slide("아미노산은 단백질의 조립 단위이다", kicker="3.4 아미노산")
D.box(s, 0.6, 2.0, 1.5, 0.8, "H₃N⁺\n(염기성)", fill="sky", line="teal", size=13, bold=True)
D.circle(s, 3.0, 2.4, 0.4, fill="gold", text="Cα", size=14, color="white", bold=True)
D.box(s, 3.9, 2.0, 1.7, 0.8, "COO⁻\n(산성)", fill="palr", line="red", size=13, bold=True)
D.box(s, 2.5, 3.4, 1.0, 0.7, "R기", fill="palgr", line="green", size=18, bold=True)
D.box(s, 2.5, 0.0 + 1.45, 1.0, 0.4, "H", fill="lgray", size=12, shape="round")
D.line(s, 2.1, 2.4, 2.6, 2.4, color="gray"); D.line(s, 3.4, 2.4, 3.9, 2.4, color="gray", w=2.5); D.line(s, 3.0, 2.8, 3.0, 3.4, color="gray", w=2.5); D.line(s, 3.0, 2.0, 3.0, 1.85, color="gray", w=2.5)
D.bullets(s, 0.6, 4.4, 5.6, 2.6, [
    "**R기(곁사슬)만 다르다** → 20종",
    "모든 생물의 단백질은 같은 20종만 사용",
    "3자/1자 약어 사용 (Ala, A …)",
], size=15, gap=6)
D.table(s, 6.5, 1.6, 6.25, ["부류", "아미노산", "성질"], [
    ["양전하 R기", "Arg, His, Lys", "친수성, 음이온과 인력"], ["음전하 R기", "Asp, Glu", "친수성, 양이온과 인력"],
    ["극성·비전하", "Ser, Thr, Asn, Gln, Tyr", "친수성, 수소결합"], ["비극성", "Ala, Val, Leu, Ile, Met, Phe, Trp", "소수성"],
    ["특별", "Gly, Pro, Cys", "R=H / 고리 / –SH"]], widths=[1.6, 2.9, 2.0], size=12, rowh=0.62)
D.text(s, 6.5, 6.0, 6.25, 1.0, "Gly: 가장 작고 급한 꺾임  |  Pro: 고리 구조로 사슬을 단단히 꺾음  |  Cys: 두 개가 **이황화 다리(S–S)** 형성", size=13, color="gray")

s = D.slide("펩타이드 결합: 아미노산이 N→C 방향으로 이어진다", kicker="3.4 펩타이드")
for i in range(4):
    D.box(s, 0.7 + i * 1.7, 1.9, 1.4, 0.8, f"aa {i+1}", fill="sky", line="teal", size=14, bold=True)
    if i < 3:
        D.box(s, 2.05 + i * 1.7, 2.0, 0.35, 0.6, "", fill="red", shape="oval")
D.text(s, 0.6, 1.45, 3, 0.4, "N 말단", size=13, color="navy", bold=True)
D.text(s, 6.2, 1.45, 1.3, 0.4, "C 말단", size=13, color="navy", bold=True, align="r")
D.text(s, 0.7, 2.8, 6, 0.4, "● 펩타이드 결합 (카복실기 + 아미노기 − H₂O)", size=13, color="red", bold=True)
D.box(s, 0.7, 3.8, 1.9, 0.8, "새 아미노산\n(H₃N⁺ … COO⁻)", fill="palgr", line="green", size=12)
D.line(s, 2.7, 4.2, 3.6, 4.2, color="red", arrow=True); D.text(s, 2.5, 3.7, 1.3, 0.4, "축합", size=13, color="red", bold=True, align="c")
D.circle(s, 3.1, 4.8, 0.3, fill="sky", line="teal", text="H₂O", size=9, bold=True)
D.box(s, 3.7, 3.8, 3.2, 0.8, "사슬이 한 잔기 길어짐 (C 말단 쪽)", fill="paleg", line="gold", size=12)
D.bullets(s, 7.4, 1.6, 5.35, 5.2, [
    "**올리고펩타이드(펩타이드)**: 20개 이하 — 일부 호르몬, 신호 분자",
    "**폴리펩타이드**: 긴 사슬 (길이 매우 다양)",
    "**단백질**: 하나 이상의 폴리펩타이드가 접혀 기능을 갖게 된 것",
    "합성 방향: 아미노기 쪽 → 카복실기 쪽 (N→C)",
], size=16, gap=9)

s = D.slide("단백질 구조의 네 수준", kicker="3.4 단백질 구조")
lvls = [("1차", "아미노산 서열", "펩타이드 결합", "teal"), ("2차", "α 나선 · β 병풍", "주쇄 –NH···O=C 수소결합", "green"),
        ("3차", "한 사슬 전체의 접힘", "R기 사이: S–S, 이온, 수소, vdW", "orange"), ("4차", "소단위 여러 개의 조립", "3차와 같은 종류의 결합", "violet")]
for i, (a, b, c_, col) in enumerate(lvls):
    x = 0.6 + i * 3.1
    D.box(s, x, 1.6, 2.9, 0.7, f"{a} 구조", fill=col, size=20, color="white", bold=True)
    D.box(s, x, 2.3, 2.9, 1.0, b, fill="lgray", size=15, bold=True)
    D.box(s, x, 3.3, 2.9, 1.2, c_, fill="white", line=col, size=13)
    if i < 3:
        D.line(s, x + 2.9, 1.95, x + 3.1, 1.95, color="gray", arrow=True)
# 모식도
D.poly(s, [(0.9, 5.3), (1.3, 5.7), (1.7, 5.3), (2.1, 5.7), (2.5, 5.3)], color="teal")
_pts = [(3.9 + 0.12 * k, 5.5 + 0.28 * _m.sin(k * 0.9)) for k in range(24)]
D.poly(s, _pts, color="green")
D.poly(s, [(6.9, 5.2), (7.5, 5.8), (8.1, 5.3), (8.6, 6.0), (9.2, 5.4), (9.0, 6.3), (8.2, 6.4)], color="orange")
for i in range(2):
    D.circle(s, 11.0 + i * 0.9, 5.7, 0.4, fill="violet")
D.circle(s, 11.45, 6.3, 0.4, fill="violet")
D.text(s, 0.6, 6.4, 12, 0.5, "1차 구조가 상위 구조를 결정한다 — 서열에 접힘 정보가 들어 있다.", size=15, color="navy", bold=True)

s = D.slide("2차 구조: α 나선과 β 병풍", kicker="3.4 2차 구조")
D.text(s, 0.6, 1.5, 5.5, 0.4, "α 나선 (오른손 방향)", size=17, color="green", bold=True)
D.poly(s, [(1.0 + 0.1 * k, 3.3 + 0.55 * _m.sin(k * 0.7)) for k in range(50)], color="green")
for k in range(5):
    D.line(s, 1.3 + k * 0.9, 2.78, 1.3 + k * 0.9, 3.83, color="red", dash=True)
D.text(s, 0.6, 4.2, 5.5, 0.9, "같은 사슬에서 이웃 잔기의 –NH와 –C=O 사이 수소결합", size=14, color="gray")
D.text(s, 6.9, 1.5, 5.5, 0.4, "β 병풍 (펼쳐진 사슬이 나란히)", size=17, color="orange", bold=True)
for i in range(3):
    D.line(s, 7.2, 2.4 + i * 0.55, 12.2, 2.4 + i * 0.55, color="orange", arrow=True if i != 1 else False)
D.line(s, 12.2, 2.95, 7.4, 2.95, color="orange", arrow=True)
for k in range(5):
    D.line(s, 7.8 + k * 0.9, 2.4, 7.8 + k * 0.9, 3.5, color="red", dash=True)
D.text(s, 6.9, 4.2, 5.85, 0.9, "서로 다른 사슬(또는 구간)의 –NH와 –C=O 사이 수소결합", size=14, color="gray")
D.callout(s, 0.6, 5.3, 12.15, 1.5, "공통점", "두 구조 모두 **주쇄의 수소결합**으로 안정화된다 (R기 무관). 단백질의 한 부분은 α 나선, 다른 부분은 β 병풍 — 이들이 3차원으로 접히면 3차 구조가 된다.", size=14)

s = D.slide("3차 구조를 안정화하는 R기 사이의 상호작용", kicker="3.4 3차 · 4차 구조")
tp = [("이황화 다리", "Cys–SH + HS–Cys → S–S 공유결합", "red"), ("이온결합", "COO⁻ ↔ H₃N⁺ (전하 R기)", "violet"),
      ("수소결합", "극성 R기 사이 (δ⁺H···δ⁻O)", "teal"), ("van der Waals · 소수성", "비극성 R기끼리 안쪽에 모임", "green")]
for i, (a, b, c) in enumerate(tp):
    x, y = 0.6 + (i % 2) * 6.15, 1.6 + (i // 2) * 1.75
    D.box(s, x, y, 5.95, 0.55, a, fill=c, size=17, color="white", bold=True)
    D.box(s, x, y + 0.55, 5.95, 1.0, b, fill="lgray", size=15)
D.callout(s, 0.6, 5.2, 12.15, 1.65, "4차 구조", "둘 이상의 폴리펩타이드(소단위)가 모여 하나의 큰 단백질을 이룬다 (예: 헤모글로빈, 4소단위). **3차 구조와 같은 종류의 결합**이 안정화한다. R기의 상호작용이 3차·4차 구조를 결정한다.", size=14)

s = D.slide("단백질 구조는 환경에 의해 변성될 수 있다", kicker="3.4 변성")
D.box(s, 0.7, 1.8, 2.4, 1.4, "정상 구조\n(활성)", fill="palgr", line="green", size=16, bold=True)
D.line(s, 3.2, 2.2, 5.0, 2.2, color="red", arrow=True); D.text(s, 3.1, 1.75, 2.0, 0.4, "열 · pH · 변성제", size=12, color="red", bold=True, align="c")
D.box(s, 5.1, 1.8, 2.4, 1.4, "변성\n(모양 파괴, 기능 상실)", fill="palr", line="red", size=14, bold=True)
D.line(s, 5.0, 2.9, 3.2, 2.9, color="green", arrow=True); D.text(s, 3.1, 2.95, 2.0, 0.4, "냉각 · 변성제 제거", size=12, color="green", bold=True, align="c")
D.bullets(s, 0.6, 3.6, 7.2, 3.3, [
    "변성: 약한 결합(수소, 이온, vdW)이 끊겨 모양이 파괴 → 고유 성질 상실",
    "많은 경우 조건을 되돌리면 **3차 구조가 회복** (Anfinsen의 실험)",
    "→ 고유 모양에 필요한 **모든 정보가 1차 구조에 있다**",
    "세포 안에서는 **샤페론**이 올바른 접힘을 돕는다",
], size=16, gap=8)
D.callout(s, 8.2, 1.7, 4.55, 4.8, "서열 한 개의 차이: 낫형 적혈구 빈혈", "헤모글로빈 β 사슬 6번 아미노산이 Glu(친수성) → Val(소수성)\n\n표면의 소수성 자리가 생겨 헤모글로빈 분자들이 서로 붙어 섬유를 이룸 → 적혈구가 낫 모양으로 변형\n\n1차 구조의 점 변화가 구조와 기능을 바꾼다.", fill="paleg", edge="gold", size=14)

s = D.slide("생명 분자의 기원: Miller–Urey 실험", kicker="3.4 생각해 보기")
D.circle(s, 3.0, 2.5, 0.9, fill="sky", line="teal", text="'대기'\nH₂O NH₃ CH₄ H₂", size=11, bold=True)
D.text(s, 1.55, 1.2, 3.2, 0.6, "전기 스파크 (번개)", size=13, color="red", bold=True, align="c")
D.line(s, 3.0, 1.75, 3.0, 1.6, color="red")
D.poly(s, [(2.8, 1.65), (3.05, 1.9), (2.9, 1.95), (3.2, 2.2)], color="gold")
D.line(s, 3.9, 2.5, 6.0, 2.5, color="gray", arrow=True)
D.box(s, 6.0, 2.2, 1.6, 0.6, "냉각·응축", fill="lgray", line="gray", size=13, bold=True)
D.line(s, 6.8, 2.8, 6.8, 4.4, color="gray", arrow=True)
D.circle(s, 5.2, 5.0, 0.9, fill="palo", line="orange", text="'바다'\n가열", size=12, bold=True)
D.line(s, 6.1, 5.0, 6.8, 4.5, color="gray")
D.line(s, 5.2, 4.1, 3.4, 3.4, color="gray", arrow=True)
D.text(s, 0.6, 5.6, 4.3, 0.9, "1953: 수증기를 순환시키며 전기 방전", size=12, color="gray")
D.bullets(s, 8.0, 1.6, 4.75, 5.2, [
    "원시 대기로 생각한 **H₂O, CH₄, NH₃, H₂**를 유리 장치에 넣고 방전",
    "며칠 뒤 용액에 **아미노산**(글리신, 알라닌 …)과 이후 분석에서 퓨린·피리미딘 염기까지 검출",
    "→ 무기 분자에서 에너지만으로 **생체 단량체가 비생물적으로 합성**될 수 있음",
    "현재는 원시 대기 조성에 대한 견해가 달라졌고, 열수구·운석 기원 가설도 논의",
], size=14, gap=7)

# ================================================================== 단백질의 기능 / 효소
D.section("5", "단백질의 기능과 효소", "결합, 보조인자, 촉매, 조절")

s = D.slide("단백질의 주요 기능", kicker="3.5 기능")
D.table(s, 0.6, 1.6, 12.15, ["기능", "설명", "예"], [
    ["효소", "촉매 분자", "아밀레이스, DNA 중합효소"], ["구조·운동", "물리적 안정성과 운동 능력", "콜라겐, 액틴, 미오신"],
    ["신호·조절", "생리적 과정의 조절", "인슐린, 전사 인자"], ["수용체", "분자 신호의 수용과 반응", "호르몬 수용체"],
    ["수송", "물질 운반", "헤모글로빈, 막 수송체"], ["방어", "침입 물질 인식과 반응", "항체"], ["저장", "아미노산 저장", "카세인, 오브알부민"]],
    widths=[2.3, 5.0, 4.8], size=14, rowh=0.58)
D.text(s, 0.6, 6.55, 12.15, 0.5, "모든 기능은 구조에서 나온다 — 구조 = 서열 + 접힘 + 결합 특성.", size=16, color="navy", bold=True)

s = D.slide("리간드 결합과 구조적 변화", kicker="3.5 결합 특성")
D.box(s, 0.7, 2.0, 2.4, 1.8, "단백질", fill="palv", line="violet", size=18, bold=True)
D.circle(s, 4.3, 2.9, 0.45, fill="gold", text="리간드", size=11, color="white", bold=True)
D.line(s, 3.8, 2.9, 3.2, 2.9, color="gray", arrow=True)
D.line(s, 5.0, 2.9, 6.2, 2.9, color="gray", arrow=True)
D.box(s, 6.3, 2.0, 2.0, 1.8, "리간드\n결합 단백질", fill="palv", line="violet", size=16, bold=True)
D.circle(s, 6.35, 2.9, 0.4, fill="gold")
D.text(s, 8.5, 2.5, 4.2, 0.9, "모양이 변함 (**구조적 변화**)\n→ 신호 전달, 활성 켜기/끄기", size=14, color="navy")
D.bullets(s, 0.6, 4.3, 12.1, 2.7, [
    "**리간드**: 단백질과 결합하는 다른 분자 또는 이온. 결합은 **특이적**이며 약한 결합 몇 개가 관여",
    "**결합 친화력**: 상호작용의 강도. 모양·전하가 더 잘 맞는 특이적 결합일수록 친화도가 높다",
    "**R기 변형**: 아미노산에 화학기(인산 등)가 공유결합 → 주변 상호작용이 바뀌어 단백질 모양이 변함",
], size=16, gap=8)

s = D.slide("보조인자와 단백질 분해(proteolysis)", kicker="3.5 기능 조절")
D.table(s, 0.6, 1.5, 7.6, ["보조인자", "역할"], [
    ["Fe²⁺/Fe³⁺", "전자 수용체, 광합성·호흡"], ["Cu⁺/Cu²⁺", "산화–환원, 미토콘드리아 호흡"], ["Zn²⁺", "전자 수용체, DNA 합성"],
    ["ATP", "에너지 공급과 방출"], ["조효소 A", "아세틸기 운반"], ["NAD⁺/NADH, FAD", "전자 운반, 에너지 대사"],
    ["헴 (공유결합)", "철 포함, 산소 운반 (헤모글로빈)"], ["레티날 (공유결합)", "빛 → 화학 에너지, 시각"]],
    widths=[2.3, 5.3], size=13, rowh=0.52)
D.text(s, 0.6, 6.3, 7.6, 0.6, "느슨한 결합 = **조효소**, 공유결합으로 영구 결합 = **보결분자단**", size=13, color="gray")
D.box(s, 8.6, 1.6, 2.0, 1.0, "비활성\n전구체", fill="lgray", line="gray", size=14, bold=True)
D.line(s, 10.65, 2.1, 11.4, 2.1, color="red", arrow=True)
D.text(s, 10.3, 1.6, 1.4, 0.4, "펩타이드 결합\n절단", size=10, color="red", bold=True, align="c")
D.box(s, 11.45, 1.6, 1.3, 1.0, "활성\n단백질", fill="palgr", line="green", size=14, bold=True)
D.text(s, 8.6, 2.9, 4.15, 3.8, "어떤 단백질은 합성된 뒤 **특정 펩타이드 결합이 잘려야** 기능을 갖는다 (소화 효소 전구체, 혈액 응고 인자).\n비활성형을 먼저 만드는 것은 세포를 스스로 분해하는 일을 막는 안전장치이다.", size=14)

s = D.slide("효소는 활성화 에너지를 낮춘다", kicker="3.5 효소")
x0, y0, w = 0.9, 4.6, 5.8
pts_no = []; pts_en = []
for i in range(61):
    t = i / 60
    base = y0 - 0.2 - 1.2 * (1 / (1 + _m.exp(-(t - 0.55) * 12))) * 0.0
    sig = 1 / (1 + _m.exp(-(t - 0.55) * 12))
    y_no = 4.2 + 1.0 * sig - 1.6 * _m.exp(-((t - 0.45) / 0.15) ** 2)
    y_en = 4.2 + 1.0 * sig - 0.9 * _m.exp(-((t - 0.45) / 0.15) ** 2)
    pts_no.append((x0 + t * w, y_no)); pts_en.append((x0 + t * w, y_en))
D.poly(s, pts_no, color="navy")
D.poly(s, pts_en, color="orange")
D.line(s, x0, 5.6, x0, 2.0, color="gray", arrow=True)
D.line(s, x0, 5.6, x0 + w + 0.3, 5.6, color="gray", arrow=True)
D.text(s, 0.3, 1.6, 1.3, 0.3, "자유 에너지", size=11, color="gray")
D.text(s, x0 + w - 1.3, 5.65, 2.0, 0.3, "반응 경과", size=11, color="gray")
D.text(s, 4.35, 2.45, 2.7, 0.4, "효소 없음: 큰 Eₐ", size=12, color="navy", bold=True)
D.text(s, 4.35, 3.1, 2.7, 0.4, "효소 있음: 낮은 Eₐ", size=12, color="orange", bold=True)
D.line(s, 6.9, 4.9, 6.9, 5.1, color="gray")
D.bullets(s, 7.2, 1.6, 5.55, 5.3, [
    "수천 가지 세포 내 반응의 대부분은 효소가 **Eₐ를 낮춰** 진행",
    "효소는 **ΔG(방향·평형)를 바꾸지 않는다**",
    "반응 후에도 **변하지 않아** 계속 촉매",
    "대부분 단백질, 일부는 RNA — **리보자임**",
    "→ 초기 생명의 RNA 세계 가설의 근거",
], size=16, gap=9)

s = D.slide("활성 자리와 효소-기질 복합체", kicker="3.5 효소")
D.box(s, 1.0, 3.0, 3.4, 1.6, "효소 (E)", fill="palv", line="violet", size=18, bold=True)
D.box(s, 2.3, 2.7, 0.8, 0.5, "활성 자리", fill="paleg", line="gold", size=10, bold=True)
D.circle(s, 2.7, 1.9, 0.42, fill="gold", text="기질 S", size=11, color="white", bold=True)
D.line(s, 2.7, 2.35, 2.7, 2.75, color="gray", arrow=True)
D.line(s, 4.6, 3.8, 5.8, 3.8, color="gray", arrow=True)
D.box(s, 5.9, 3.0, 3.4, 1.6, "ES 복합체", fill="palv", line="violet", size=18, bold=True)
D.circle(s, 7.6, 3.0, 0.4, fill="gold", text="S", size=12, color="white", bold=True)
D.line(s, 9.4, 3.8, 10.4, 3.8, color="gray", arrow=True)
D.circle(s, 11.0, 3.4, 0.35, fill="green", text="P", size=12, color="white", bold=True)
D.circle(s, 11.8, 4.2, 0.35, fill="green", text="P", size=12, color="white", bold=True)
D.text(s, 10.0, 4.7, 2.8, 0.4, "생성물 + 효소 (재사용)", size=12, color="gray", align="c")
D.bullets(s, 0.6, 5.1, 12.1, 1.9, [
    "**기질**: 효소 촉매 반응의 반응물. **활성 자리**: 기질이 결합하고 촉매가 일어나는 효소의 특정 부위",
    "ES는 수소결합, 이온결합, van der Waals 힘, 때로는 일시적 공유결합으로 연결",
    "홈의 모양·전하가 기질에 꼭 맞아 **특이성** 생성, 반응기를 모으고 전이 상태를 안정화해 Eₐ를 낮춤",
], size=15, gap=5)

s = D.slide("효소 활성은 조절된다", kicker="3.5 효소 조절")
D.table(s, 0.6, 1.6, 12.15, ["조절 방식", "작동 원리", "예"], [
    ["경쟁적 억제 (가역)", "활성 자리에 비공유 결합해 기질과 경쟁. 기질 농도를 높이면 극복", "스타틴, 메토트렉세이트"],
    ["비가역적 억제", "활성 자리 아미노산에 공유결합해 영구 비활성", "아스피린(COX), 신경 가스"],
    ["다른자리입체성 조절", "조절 자리에 결합 → 모양 변화 → 활성 억제 또는 활성화", "최종 산물의 피드백 억제"],
    ["공유 변형: 인산화", "kinase가 인산기를 붙이고 phosphatase가 제거 (가역)", "신호전달 경로 전반"]],
    widths=[2.8, 6.1, 3.2], size=13, rowh=0.7)
D.bullets(s, 0.6, 5.95, 12.1, 1.2, [
    "대사 경로: 큰 분자 분해(**이화작용**, 에너지 방출) / 작은 분자로 합성(**동화작용**)",
    "세포마다 기능에 맞는 효소 세트를 갖고, 합성 후에도 활성을 조절한다",
], size=16, gap=6)

s = D.slide("다른자리입체성 조절과 인산화", kicker="3.5 효소 조절")
D.box(s, 0.7, 2.0, 2.4, 1.6, "비활성 효소", fill="lgray", line="gray", size=15, bold=True)
D.circle(s, 3.8, 1.7, 0.4, fill="green", text="활성자", size=10, color="white", bold=True)
D.line(s, 3.4, 1.95, 3.0, 2.3, color="gray", arrow=True)
D.text(s, 3.2, 2.7, 2.2, 0.4, "조절 자리에 결합", size=12, color="gray", align="c")
D.line(s, 3.2, 3.2, 4.8, 3.2, color="gray", arrow=True)
D.box(s, 4.9, 2.0, 2.4, 1.6, "활성 효소\n(모양 변화)", fill="palgr", line="green", size=15, bold=True)
D.circle(s, 6.1, 4.2, 0.35, fill="gold", text="S", size=11, color="white", bold=True)
D.line(s, 6.1, 3.85, 6.1, 3.65, color="gray", arrow=True)
D.text(s, 0.6, 4.6, 7.0, 0.5, "조절 분자는 활성 자리와 다른 곳에 결합해 모양과 활성을 바꾼다", size=13, color="gray")
# 인산화 순환
D.box(s, 8.2, 1.7, 2.1, 1.0, "비활성", fill="lgray", line="gray", size=15, bold=True)
D.box(s, 11.1, 3.7, 1.65, 1.0, "활성\n(–P)", fill="palgr", line="green", size=15, bold=True)
D.line(s, 10.4, 2.0, 11.6, 3.6, color="red", arrow=True)
D.text(s, 10.5, 2.35, 2.3, 0.7, "kinase\nATP → ADP", size=12, color="red", bold=True)
D.line(s, 11.5, 4.8, 9.6, 2.8, color="navy", arrow=True)
D.text(s, 8.8, 3.9, 2.4, 0.7, "phosphatase\n−Pi", size=12, color="navy", bold=True)
D.bullets(s, 0.6, 5.2, 12.1, 1.8, [
    "kinase는 Ser·Thr·Tyr의 hydroxyl기에 인산기를 붙임 → 음전하가 더해져 모양이 바뀌고 활성 자리가 열림",
    "phosphatase가 떼어 내면 원래대로 → **가역적 스위치**, 세포 신호전달에서 가장 널리 쓰이는 조절",
], size=15, gap=5)

# ------------------------------------------------------------------ 연결/요약
s = D.slide("구조가 기능을 결정한다 — 네 고분자의 비교", kicker="정리")
D.table(s, 0.6, 1.5, 12.15, ["", "단위체", "핵심 구조 원리", "대표 기능"], [
    ["탄수화물", "단당류", "결합 방향(α/β)과 분지가 성질을 가름", "에너지, 구조(셀룰로스)"],
    ["지질", "(중합체 아님)", "소수성, amphipathic → 자발적 이중층", "에너지 저장, 막"],
    ["핵산", "뉴클레오타이드", "염기 서열 = 정보, 상보성 = 복제", "정보 저장·발현"],
    ["단백질", "아미노산", "서열 → 접힘 → 결합 특성 → 기능", "촉매, 구조, 신호 …"]],
    widths=[1.8, 2.3, 5.2, 2.9], size=15, rowh=0.8)
D.bullets(s, 0.6, 5.0, 12.1, 2.0, [
    "복합체: 당단백질(세포 인식), 지단백질(지질 운반), 뉴클레오솜(DNA + 히스톤)",
    "분해 단위체는 같은 대사 경로로: 포도당 → glycolysis, 지방산 → β 산화, 아미노산 → TCA cycle",
    "약한 결합의 합이 구조를 안정시키면서도 가역적 변화(효소 작용, 복제·전사)를 가능하게 한다",
], size=15, gap=6)

s = D.slide("핵심 정리", [
    "고분자: 탄수화물·단백질·핵산은 **탈수 축합**으로 이어진 중합체, 지질은 **소수성** 분자의 모임",
    "지질: 포화/불포화 지방산, 중성지방(에스터 3), 인지질 → **이중층** 자발적 형성, 스테로이드·카로티노이드·왁스",
    "탄수화물: α/β 고리, 글리코사이드 결합의 **방향·분지**가 셀룰로스(구조)·녹말·글리코겐(저장)을 가른다",
    "핵산: 뉴클레오타이드, **5′→3′ 합성**, A–T(2)/G–C(3), 역평행 이중가닥, 복제·전사·번역",
    "단백질: 20종 아미노산, 펩타이드 결합, **1~4차 구조**, 변성·재접힘은 1차 구조의 정보를 시사",
    "기능: 리간드 결합과 구조 변화, 보조인자, **효소는 Eₐ만 낮춘다**, 억제·다른자리입체성·인산화로 조절",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L02.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out, D.n, "slides")
