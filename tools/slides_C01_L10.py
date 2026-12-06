#!/usr/bin/env python3
"""C01-L10 슬라이드: 진화의 과정, 종분화, 계통, 유전체의 진화, 생명의 역사 (교재 12~13장 및 진화 자료 범위)."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L10", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def curve(s, x0, y0, wd, ht, mu, sd, color, amp=1.0):
    pts = []
    for i in range(0, 61):
        t = i / 60.0
        v = amp * _m.exp(-((t - mu) / sd) ** 2)
        pts.append((x0 + t * wd, y0 - v * ht))
    D.poly(s, pts, color=color, w=4)


D.cover("일반생물학 · 제10강", "진화의 과정과 종분화,\n계통, 유전체, 생명의 역사",
        "자연선택 · 하디-바인베르크 · 종분화 · 계통수 · 중립 이론 · 진화발생 · 지질시대", "Principles of Life 12~13장 및 진화 자료")

D.slide("학습 목표", [
    "**자연선택**과 다섯 진화 요인(돌연변이·선택·유전자 흐름·부동·성선택)을 설명한다",
    "**하디-바인베르크 평형**을 계산하고 세 가지 선택 양상을 구분한다",
    "**종개념, 생식적 격리, 이소적·동소적 종분화, 적응방산**을 설명한다",
    "**계통수**를 읽고 공유파생형질·절약원리·분자시계를 이해한다",
    "**중립 이론, 유전자 중복, 진화발생(혹스·툴킷)**을 설명한다",
    "연대 측정, 대륙이동, 대멸종, **산소 증가**와 지질시대 흐름을 설명한다",
], kicker="OBJECTIVES", size=21)

D.section("1", "진화의 과정", "변이 · 선택 · 우연")

s = D.slide("진화와 자연선택", kicker="12.1 다윈과 월리스")
D.box(s, 0.6, 1.5, 12.15, 0.9, "진화 = 시간에 따른 집단의 유전적 조성의 변화  →  종의 기원과 멸종 → 생물다양성의 원료", fill="navy", line="navy", size=16, color="white", bold=True)
for i, (t, d, c) in enumerate([("변이", "집단 안에 형질 차이가 있다", "sky"), ("과잉 생산", "생존·생식 가능한 수보다 많이 태어난다", "palo"), ("차등 성공", "형질에 따라 생존·생식 능력이 다르다", "palgr"), ("형질 빈도 증가", "이로운 형질이 다음 세대에 늘어남 = 적응", "gold")]):
    x = 0.6 + i * 3.1
    D.box(s, x, 2.8, 2.85, 2.0, "", fill=c, line="gray", shape="round")
    D.text(s, x + 0.15, 2.9, 2.6, 0.5, t, size=16, bold=True, color="navy", align="c")
    D.text(s, x + 0.15, 3.5, 2.6, 1.2, d, size=13, align="c")
    if i < 3:
        D.line(s, x + 2.9, 3.8, x + 3.05, 3.8, color="red", w=3, arrow=True)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "인위선택 → 자연선택", "육종가가 형질을 골라 번식시키는 것(인위선택)이 단서. 야생 겨자 한 종에서 양배추·브로콜리·케일 등이 선택으로 만들어졌다. 돌연변이는 무작위, 선택은 비무작위.", size=14)

s = D.slide("진화의 다섯 요인", kicker="12.2 변이와 빈도 변화")
D.table(s, 0.6, 1.5, 12.15, ["요인", "하는 일", "특징"], [
    ["돌연변이", "새 대립유전자 생성", "변이의 원천. 세균·바이러스는 돌연변이율이 높음"],
    ["자연선택", "적응도 차이 → 이로운 대립유전자 증가", "적응을 낳는 유일한 요인"],
    ["유전자 흐름", "집단 사이 개체·배우자 이동", "집단을 서로 닮게 함"],
    ["유전적 부동", "작은 집단에서 우연한 빈도 변화", "병목현상, 창시자 효과"],
    ["성선택", "비무작위 교배", "생존에 불리해도 생식 성공을 높이는 형질"]], widths=[2.4, 4.8, 4.95], size=14, rowh=0.7)
D.text(s, 0.6, 6.0, 12, 0.8, "유전자 풀 = 집단의 모든 대립유전자 사본 · 대립유전자 빈도 = 그중 각 대립유전자 비율", size=13, color="gray")

s = D.slide("유전적 부동: 작은 집단에서 크게 요동", kicker="12.2 병목과 창시자")
import random as _r
_r.seed(7)
for k, (n, col) in enumerate([(8, "red"), (200, "teal")]):
    x0 = 0.8 + k * 6.2
    D.line(s, x0, 4.8, x0 + 5.3, 4.8, color="gray", w=2)
    D.line(s, x0, 1.8, x0, 4.8, color="gray", w=2)
    for rep in range(4):
        p = 0.5
        pts = []
        for g in range(0, 41):
            pts.append((x0 + g * 0.13, 4.8 - 3.0 * p))
            if g < 40:
                p = min(1, max(0, sum(1 for _ in range(n) if _r.random() < p) / float(n))) if n < 50 else p + _r.gauss(0, 0.012)
                p = min(1, max(0, p))
        D.poly(s, pts, color=col, w=2)
    D.text(s, x0, 1.3, 5.3, 0.4, ("작은 집단 (N=8)" if k == 0 else "큰 집단 (N=200)"), size=14, bold=True, color=col)
D.text(s, 0.8, 4.9, 5.3, 0.4, "세대 →   (세로축: 대립유전자 빈도)", size=11, color="gray")
D.callout(s, 0.6, 5.5, 12.15, 1.4, "해석", "같은 초기 빈도(0.5)에서 시작해도 작은 집단은 우연만으로 한 대립유전자가 사라지거나 고정된다 (시뮬레이션 개념도).", size=14)

s = D.slide("병목현상과 창시자 효과", kicker="12.2 두 가지 부동")
for i, c in enumerate(["palr", "palgr", "sky", "palo", "palv", "palr", "palgr", "sky", "palo", "palv"]):
    D.circle(s, 1.2 + i * 0.5, 2.3, 0.2, fill=c, line="gray")
D.line(s, 3.8, 2.7, 3.8, 3.4, color="red", w=3, arrow=True); D.text(s, 4.0, 2.8, 3, 0.4, "병목: 소수만 생존", size=12, color="red", bold=True)
for i, c in enumerate(["palgr", "palr"]):
    D.circle(s, 3.4 + i * 0.5, 3.9, 0.2, fill=c, line="gray")
D.line(s, 3.8, 4.3, 3.8, 4.8, color="red", w=3, arrow=True)
for i, c in enumerate(["palgr", "palr", "palgr", "palgr", "palr", "palgr", "palgr", "palr"]):
    D.circle(s, 2.2 + i * 0.4, 5.2, 0.17, fill=c, line="gray")
D.text(s, 0.6, 5.6, 5.8, 0.6, "변이의 상당 부분이 사라진 뒤 번식", size=12, color="gray")
D.box(s, 7.2, 1.6, 2.5, 1.4, "원래 집단\n(여러 대립유전자)", fill="sky", line="teal", size=12, bold=True, shape="oval")
D.line(s, 9.8, 2.3, 10.8, 2.3, color="red", w=3, arrow=True)
D.circle(s, 11.4, 2.3, 0.45, fill="palr", line="red", text="소수 개척자", size=8, bold=True)
D.text(s, 9.6, 2.7, 3.2, 0.5, "창시자 효과", size=13, bold=True, color="red")
D.callout(s, 7.2, 4.0, 5.55, 2.9, "정리", "둘 다 **표본 추출 오차**: 작은 표본의 대립유전자 빈도가 원래 집단과 달라진다. 선택과 무관하게 빈도가 바뀐다.", size=14)

s = D.slide("하디-바인베르크 평형", kicker="12.3 집단의 유전적 구조")
D.table(s, 0.6, 1.5, 5.8, ["조건 (모두 충족 시 평형)"], [["돌연변이 없음"], ["선택 없음"], ["유전자 흐름 없음"], ["집단 크기 무한"], ["무작위 교배"]], widths=[5.8], size=13, rowh=0.4)
D.box(s, 6.9, 1.5, 5.85, 0.9, "p + q = 1", fill="sky", line="teal", size=24, bold=True)
D.box(s, 6.9, 2.6, 5.85, 0.9, "AA = p²   Aa = 2pq   aa = q²", fill="palgr", line="green", size=20, bold=True)
D.callout(s, 6.9, 3.8, 5.85, 3.0, "예: aa = 1/10,000", "q = 0.01, p ≈ 0.99 → 보인자 2pq ≈ 0.0198 (약 2%). 평형에서의 이탈은 어떤 진화 요인이 작용하는지 알려 준다.", size=13)
# 막대 (p=0.6)
p = 0.6; q = 0.4
vals = [("AA", p * p, "sky"), ("Aa", 2 * p * q, "palgr"), ("aa", q * q, "palo")]
for i, (n, v, c) in enumerate(vals):
    D.box(s, 0.9 + i * 1.6, 6.5 - v * 3.2, 1.3, v * 3.2, "", fill=c, line="gray", shape="rect")
    D.text(s, 0.9 + i * 1.6, 6.55, 1.3, 0.4, f"{n} {v:.2f}", size=11, align="c")
D.text(s, 0.6, 4.55, 5.8, 0.4, "p = 0.6일 때 유전자형 빈도", size=12, color="gray")

s = D.slide("자연선택의 세 양상 (양적 형질)", kicker="12.4 선택의 종류")
titles = [("안정성", "평균 선호 → 변이 감소\n(정제 선택)", "teal"), ("방향성", "한쪽 극단 선호 → 평균 이동\n(양성 선택)", "orange"), ("분단성", "양쪽 극단 선호 → 이봉분포\n(변이 증가)", "red")]
for i, (t, d, c) in enumerate(titles):
    x0 = 0.7 + i * 4.15
    D.line(s, x0, 4.4, x0 + 3.6, 4.4, color="gray", w=2)
    curve(s, x0, 4.4, 3.6, 2.0, 0.5, 0.18, "gray", 1.0)
    if i == 0:
        curve(s, x0, 4.4, 3.6, 2.3, 0.5, 0.11, c, 1.0)
    elif i == 1:
        curve(s, x0, 4.4, 3.6, 2.0, 0.68, 0.18, c, 1.0)
    else:
        curve(s, x0, 4.4, 3.6, 1.5, 0.28, 0.1, c, 0.9)
        curve(s, x0, 4.4, 3.6, 1.5, 0.72, 0.1, c, 0.9)
    D.text(s, x0, 1.5, 3.6, 0.5, t, size=17, bold=True, color=c, align="c")
    D.text(s, x0, 4.6, 3.6, 1.0, d, size=12, align="c")
D.text(s, 0.7, 6.3, 12, 0.5, "회색 = 선택 전 분포, 색 = 선택 후 분포", size=12, color="gray")

s = D.slide("변이는 어떻게 유지되는가", kicker="12.4 다형성")
D.box(s, 0.6, 1.5, 5.9, 2.7, "", fill="palo", line="orange", shape="round")
D.text(s, 0.8, 1.55, 5.5, 0.5, "빈도-의존성 선택", size=16, color="orange", bold=True)
D.text(s, 0.8, 2.1, 5.5, 2.0, "표현형의 적응도가 **집단 내 그 빈도**에 의존\n예: 탕가니카 호수의 시클리드(비늘 먹는 물고기)의 입이 좌우로 휜 두 형태\n→ 흔한 쪽이 불리 → 빈도 요동", size=13)
D.box(s, 6.85, 1.5, 5.9, 2.7, "", fill="palgr", line="green", shape="round")
D.text(s, 7.05, 1.55, 5.5, 0.5, "이형접합체 이점", size=16, color="green", bold=True)
D.text(s, 7.05, 2.1, 5.5, 2.0, "이형접합체가 어느 동형접합체보다 우수\n예: 노랑나비 — 넓은 온도에서 비행\n폰데로사 소나무 — 넓은 기온에서 생존", size=13)
D.callout(s, 0.6, 4.6, 12.15, 2.3, "지리적 변이", "환경이 다른 집단은 선택압이 다르다 → 종 안에서도 유전적 변이가 유지된다. 짧은 거리에서도 북쪽 사면과 남쪽 사면의 최적 기온이 다를 수 있다.", size=15)

D.section("2", "종과 종분화", "하나의 계보가 둘로")

s = D.slide("종개념 비교", kicker="12.5 종이란")
D.table(s, 0.6, 1.5, 12.15, ["종개념", "기준", "강점", "한계"], [
    ["형태적 (린네)", "형태가 구별됨", "실용적", "은둔종, 종 내 변이"],
    ["생물학적 (마이어)", "실제·잠재적 교배 + 생식적 격리", "격리가 종을 독립시킴", "무성생식·화석에 적용 어려움"],
    ["계보", "조상-후손으로 이어지는 계보가 갈라짐", "진화적 시간 전체", "경계 설정이 모호"]], widths=[2.4, 4.0, 3.0, 2.75], size=14, rowh=0.8)
D.callout(s, 0.6, 4.7, 12.15, 2.2, "서로 배타적이지 않다", "한 대상의 다른 면을 강조한 것. 어떤 개념이든 **생식적 격리의 진화**가 종의 기원을 이해하는 핵심이다. 진화적 변화만으로는 새 종이 되지 않고 **유전자 교환이 단절**되어야 한다.", size=15)

s = D.slide("도브잔스키-뮐러 모델", kicker="12.5 불화합성")
D.box(s, 4.8, 1.5, 3.7, 0.8, "조상 집단 (aa BB)", fill="gold", line="gold", size=14, bold=True)
D.line(s, 5.6, 2.4, 3.2, 3.1, color="red", w=3, arrow=True)
D.line(s, 7.7, 2.4, 10.2, 3.1, color="red", w=3, arrow=True)
D.box(s, 1.2, 3.2, 3.8, 0.9, "계보 1: a → A 고정\n(AA BB)", fill="sky", line="teal", size=13, bold=True)
D.box(s, 8.3, 3.2, 3.8, 0.9, "계보 2: B → b 고정\n(aa bb)", fill="palo", line="orange", size=13, bold=True)
D.text(s, 5.0, 3.4, 3.5, 0.6, "각자 독립 진화", size=13, color="gray", align="c")
D.line(s, 3.1, 4.2, 5.6, 5.0, color="red", w=3, arrow=True)
D.line(s, 10.2, 4.2, 7.7, 5.0, color="red", w=3, arrow=True)
D.box(s, 4.8, 5.0, 3.7, 0.9, "잡종 (Aa Bb): A와 b 산물이 화합 ✗", fill="palr", line="red", size=12, bold=True)
D.text(s, 0.6, 6.2, 12, 0.7, "각 계보 안에서는 문제 없는 대립유전자도, 한 번도 함께 있어 본 적 없는 조합에서는 불화합 → 생식적 격리", size=13, color="gray")

s = D.slide("이소적 종분화", kicker="12.6 물리적 장벽")
D.box(s, 1.0, 1.7, 3.2, 1.6, "조상 집단", fill="sky", line="teal", size=15, bold=True, shape="oval")
D.line(s, 4.4, 2.5, 5.5, 2.5, color="red", w=3, arrow=True)
D.box(s, 5.6, 1.7, 1.2, 1.6, "산맥·강\n(장벽)", fill="lgray", line="gray", size=11, shape="rect")
D.circle(s, 8.2, 2.5, 0.8, fill="palgr", line="green", text="집단 1", size=12, bold=True)
D.circle(s, 11.2, 2.5, 0.8, fill="palo", line="orange", text="집단 2", size=12, bold=True)
D.text(s, 7.2, 3.4, 5.0, 0.5, "돌연변이 · 부동 · 다른 환경 적응", size=12, color="gray", align="c")
D.line(s, 8.2, 3.5, 8.2, 4.4, color="red", w=3, arrow=True)
D.line(s, 11.2, 3.5, 11.2, 4.4, color="red", w=3, arrow=True)
D.box(s, 7.0, 4.5, 2.4, 0.8, "종 A", fill="palgr", line="green", size=14, bold=True)
D.box(s, 10.0, 4.5, 2.4, 0.8, "종 B", fill="palo", line="orange", size=14, bold=True)
D.text(s, 9.3, 4.6, 1.0, 0.6, "자매종", size=12, color="red", bold=True, align="c")
D.callout(s, 0.6, 5.7, 12.15, 1.2, "변형", "일부 개체가 기존 장벽을 건너 새로 격리된 집단을 만들어도 일어난다 (섬 이주).", size=14)

s = D.slide("동소적 종분화와 배수성", kicker="12.6 장벽 없이")
D.table(s, 0.6, 1.5, 6.2, ["기작", "내용"], [["분단성 선택", "미소서식지에 대한 뚜렷한 선호. 사과초파리: 산사나무 vs 사과나무"], ["배수성", "염색체 중복. 가장 흔한 수단"]], widths=[1.9, 4.3], size=13, rowh=0.9)
D.box(s, 7.1, 1.5, 2.6, 0.7, "종 1 (2n=4)", fill="sky", line="teal", size=12, bold=True)
D.box(s, 7.1, 2.5, 2.6, 0.7, "종 2 (2n=6)", fill="palo", line="orange", size=12, bold=True)
D.line(s, 9.8, 1.85, 10.6, 2.5, color="red", w=2, arrow=True)
D.line(s, 9.8, 2.85, 10.6, 2.7, color="red", w=2, arrow=True)
D.box(s, 10.7, 2.2, 2.05, 0.8, "잡종 → 배수화\n(2n=10)", fill="palgr", line="green", size=11, bold=True)
D.text(s, 7.1, 3.4, 5.6, 0.5, "이질배수성 = 서로 다른 두 종의 염색체 결합", size=12, color="gray")
D.callout(s, 0.6, 4.6, 12.15, 2.3, "왜 즉시 격리되나", "배수체는 원래 종과 교배하면 홀수 배수체(예: 3n)가 되어 감수분열이 어려워 불임 → 한 세대 만에 생식적 격리. 식물에서 흔한 종분화 방식.", size=15)

s = D.slide("적응방산", kicker="12.7 빈 생태적 지위")
D.box(s, 5.3, 1.5, 2.8, 0.8, "섬 도착 조상종", fill="gold", line="gold", size=14, bold=True)
for i, (t, c) in enumerate([("씨앗 먹이", "palr"), ("곤충 먹이", "palgr"), ("선인장 꽃", "palo"), ("나무 위", "palv")]):
    x = 1.2 + i * 3.0
    D.line(s, 6.7, 2.4, x + 1.0, 3.3, color="red", w=2, arrow=True)
    D.box(s, x, 3.4, 2.1, 1.1, t, fill=c, line="gray", size=13, bold=True)
D.callout(s, 0.6, 5.0, 12.15, 1.9, "조건", "근연종이 없는 새 지역 → **빈 생태적 지위**가 많음 → 종이 급증하고, 환경 이용 특징(부리, 먹이, 서식지)이 종마다 달라진다. 접촉하는 종 사이에서는 잡종 불이익 때문에 격리가 **강화**된다.", size=14)

D.section("3", "계통수와 유전체의 진화", "관계를 읽고 변화를 해석")

s = D.slide("계통수 읽기", kicker="13.1 구조")
D.line(s, 1.0, 5.5, 1.0, 1.8, color="navy", w=4)
D.line(s, 1.0, 5.5, 2.0, 5.5, color="navy", w=4)
D.text(s, 0.3, 5.6, 1.6, 0.4, "뿌리 (공통조상)", size=11, color="gray")
tree = [((1.0, 1.9), (9.0, 1.9), "종 A"), ((1.0, 2.7), (9.0, 2.7), None)]
D.line(s, 1.0, 1.9, 8.0, 1.9, color="navy", w=4); D.text(s, 8.1, 1.7, 1.5, 0.4, "종 A", size=13, bold=True)
D.line(s, 1.0, 5.5, 1.0, 3.0, color="navy", w=4)
D.line(s, 1.0, 3.0, 8.0, 3.0, color="navy", w=4); D.text(s, 8.1, 2.8, 1.5, 0.4, "종 B", size=13, bold=True)
D.line(s, 1.0, 4.0, 4.0, 4.0, color="navy", w=4)
D.line(s, 4.0, 4.0, 4.0, 3.5, color="navy", w=4); D.line(s, 4.0, 3.5, 8.0, 3.5, color="navy", w=4); D.text(s, 8.1, 3.3, 1.5, 0.4, "종 C", size=13, bold=True)
D.line(s, 4.0, 4.0, 4.0, 4.5, color="navy", w=4); D.line(s, 4.0, 4.5, 8.0, 4.5, color="navy", w=4); D.text(s, 8.1, 4.3, 1.5, 0.4, "종 D", size=13, bold=True)
D.line(s, 1.0, 4.0, 1.0, 5.5, color="navy", w=4)
D.line(s, 1.0, 5.5, 1.0, 5.5, color="navy", w=4)
D.circle(s, 4.0, 4.0, 0.12, fill="red")
D.text(s, 3.2, 4.6, 1.5, 0.4, "분기점", size=11, color="red")
D.line(s, 1.0, 5.5, 8.0, 5.5, color="navy", w=4); D.text(s, 8.1, 5.3, 1.5, 0.4, "종 E", size=13, bold=True)
D.table(s, 9.7, 1.6, 3.05, ["용어", "뜻"], [["분류군", "이름 붙은 그룹"], ["분기군", "조상 + 모든 후손"], ["자매종", "가장 가까운 두 종"]], widths=[1.2, 1.85], size=10, rowh=0.55)
D.text(s, 1.0, 6.1, 8.0, 0.6, "분기 시기 = 분기점의 시간 위치 · 가지 사이 수직 거리는 무의미", size=12, color="gray")

s = D.slide("공유파생형질과 호모플라시", kicker="13.2 형질 해석")
D.table(s, 0.6, 1.5, 12.15, ["개념", "정의", "예"], [
    ["상동", "공동조상에서 물려받은 형질", "DNA 서열, 해부 구조"],
    ["조상형질 → 파생형질", "형질의 변화 전/후 상태", "—"],
    ["공유파생형질", "그룹이 공유하는 파생형질 = 공통 혈통 증거", "도마뱀·악어·비둘기의 각질성 비늘"],
    ["수렴진화 → 상사", "독립적으로 비슷한 기능의 구조가 진화", "날개 (새·박쥐·곤충)"],
    ["역진화", "파생형질이 조상형질로 되돌아감", "—"],
    ["호모플라시", "수렴진화 + 역진화로 생긴 유사 형질", "계통 추정을 혼란시킴"]], widths=[2.8, 5.5, 3.85], size=13, rowh=0.65)
D.text(s, 0.6, 6.2, 12, 0.7, "내군 vs 외군: 내군과 외군 모두에 있는 형질 = 내군의 조상형질", size=14, color="navy", bold=True)

s = D.slide("계통수 작성: 자료와 방법", kicker="13.3 절약원리")
D.table(s, 0.6, 1.5, 6.6, ["자료", "특징"], [["형태", "가장 풍부, 환경 변이 주의"], ["발생", "멍게 유생의 척삭"], ["화석", "조상/파생 구분, 먼 분기 이해"], ["행동", "개구리 울음 (유전)"], ["분자", "DNA 서열, 가장 널리 사용"]], widths=[1.6, 5.0], size=13, rowh=0.55)
D.box(s, 7.6, 1.5, 5.15, 1.6, "절약원리\n변화 횟수가 가장 적은\n가장 단순한 설명", fill="palgr", line="green", size=14, bold=True)
D.box(s, 7.6, 3.3, 5.15, 1.3, "최대공산법\n관측 자료를 만들 확률이 가장 큰 계통수", fill="sky", line="teal", size=13, bold=True)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "계통수는 가설", "현재 지식의 최선의 추정이며 증거가 쌓이면 수정된다. 예: HIV 계통분석 → HIV-1은 침팬지, HIV-2는 긴꼬리원숭이에서 유래.", size=14)

s = D.slide("분자시계", kicker="13.3 분기 시기 추정")
D.line(s, 1.0, 5.2, 7.0, 5.2, color="gray", w=2, arrow=True)
D.line(s, 1.0, 5.2, 1.0, 1.7, color="gray", w=2, arrow=True)
D.line(s, 1.0, 5.2, 6.5, 2.0, color="teal", w=4)
for x, y in [(2.0, 4.6), (3.2, 3.9), (4.4, 3.25), (5.5, 2.6)]:
    D.circle(s, x, y, 0.1, fill="navy")
D.text(s, 1.0, 5.3, 6.0, 0.4, "분기 후 경과 시간 →", size=12, color="gray")
D.text(s, 0.3, 1.6, 1.0, 0.6, "치환 수", size=12, color="gray")
D.callout(s, 7.5, 1.6, 5.25, 2.3, "가설", "가까운 종 사이에서 특정 유전자의 치환은 대체로 일정한 속도 → 치환 수로 분기 시기 추정 (주커칸들·폴링, 1965).", size=13)
D.callout(s, 7.5, 4.2, 5.25, 2.5, "주의", "화석 연대 같은 **독립 자료로 보정**해야 한다. 속도는 유전자·생물군마다 다르다.", size=13)

s = D.slide("린네 분류와 단계통군", kicker="13.4 분류")
for i, t in enumerate(["계", "문", "강", "목", "과", "속", "종"]):
    D.box(s, 0.6 + i * 1.75, 1.5, 1.6, 0.7, t, fill="sky" if i % 2 == 0 else "palgr", line="teal", size=16, bold=True)
D.text(s, 0.6, 2.3, 12, 0.5, "학명(이명법) = 속명 + 종명  예: *Drosophila melanogaster*", size=14, color="navy", bold=True)
D.table(s, 0.6, 3.1, 12.15, ["그룹", "정의", "분류군으로"], [["단계통군", "하나의 조상 + 그 후손 전부", "✓ 인정"], ["측계통군", "조상의 후손 일부만 포함", "✗"], ["다계통군", "공통조상을 포함하지 않음", "✗"]], widths=[2.2, 6.55, 3.4], size=13, rowh=0.5)
D.callout(s, 0.6, 6.0, 12.15, 0.9, "명명규약", "한 분류군 = 한 학명, 한 학명 = 한 분류군. 일반명은 중복·모호할 수 있다.", size=14)

s = D.slide("중립 이론과 선택의 흔적", kicker="14.1 분자 진화")
D.table(s, 0.6, 1.5, 6.2, ["치환", "의미"], [["동의 치환", "아미노산 불변"], ["비동의 치환", "아미노산 변화 (미스센스·넌센스)"]], widths=[2.0, 4.2], size=13, rowh=0.6)
D.callout(s, 7.1, 1.5, 5.65, 1.9, "중립 이론 (기무라, 1968)", "분자 변이의 대부분은 선택에 중립. 중립 돌연변이 고정률 = 돌연변이율 (집단 크기와 무관).", size=13)
D.table(s, 0.6, 4.0, 12.15, ["비동의/동의 치환율", "해석"], [["≈ 1", "중립 진화"], ["> 1", "양성 선택 (변화를 선호)"], ["< 1", "정제 선택 (변화를 제거)"]], widths=[3.4, 8.75], size=13, rowh=0.45)
D.text(s, 0.6, 6.1, 12, 0.8, "예: 랑구르·소의 리소자임 — 독립적으로 전장 발효 진화, 수렴진화 5곳, 많은 위치에서 정제 선택", size=14, color="gray")

s = D.slide("유전체 진화의 원천", kicker="14.2 중복·재조합·수평 전달")
D.table(s, 0.6, 1.5, 12.15, ["기작", "내용", "결과"], [
    ["유전자 중복", "사본의 네 가지 운명: 유지 / 발현 분화 / 위유전자 / 새 기능", "유전자군 (글로빈)"],
    ["유전체 중복", "턱 있는 척추동물은 많은 유전자를 네 벌씩", "유전자의 특화"],
    ["성적 재조합", "유전자형 조합 증폭, DNA 복구, 해로운 돌연변이 제거", "뮐러의 미늘톱니바퀴 회피"],
    ["수평적 유전자 전달", "개별 유전자·소기관·절편의 계보 간 이동", "항생제 내성 등 새 기능"],
    ["비암호화 DNA", "조절 서열·위유전자·트랜스포존", "유전체 크기 차이의 주 원인"]], widths=[2.6, 6.2, 3.35], size=13, rowh=0.75)

s = D.slide("유전자 중복의 네 가지 운명", kicker="14.2 중복 후")
D.box(s, 5.0, 1.5, 3.3, 0.8, "중복된 두 사본", fill="gold", line="gold", size=14, bold=True)
for i, (t, c) in enumerate([("① 기능 유지", "sky"), ("② 발현이 분화\n(조직·시기)", "palgr"), ("③ 위유전자", "lgray"), ("④ 새 기능", "palo")]):
    x = 0.8 + i * 3.1
    D.line(s, 6.65, 2.4, x + 1.3, 3.3, color="red", w=2, arrow=True)
    D.box(s, x, 3.4, 2.7, 1.3, t, fill=c, line="gray", size=13, bold=True)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "예", "글로빈 유전자군: 조상 유전자 하나가 중복·분화 → α, β, γ(태아) 등이 시기·조직마다 다르게 발현.", size=15)

s = D.slide("진화발생생물학: 초파리 체절 형성", kicker="14.3 단계적 유전자 발현")
steps = [("모계영향 유전자", "앞-뒤·등-배 축 (예: bicoid 구배)", "sky"), ("간극 유전자", "넓은 영역", "palgr"), ("쌍지배 유전자", "두 체절 단위", "palo"), ("체절극성 유전자", "체절 경계·극성", "palv"), ("혹스 유전자", "체절의 정체성", "palr")]
for i, (t, d, c) in enumerate(steps):
    D.box(s, 0.5 + i * 2.5, 1.7, 2.3, 1.5, "", fill=c, line="gray", shape="round")
    D.text(s, 0.6 + i * 2.5, 1.8, 2.1, 0.7, t, size=13, bold=True, color="navy", align="c")
    D.text(s, 0.6 + i * 2.5, 2.5, 2.1, 0.7, d, size=11, align="c")
    if i < 4:
        D.line(s, 2.8 + i * 2.5, 2.45, 3.0 + i * 2.5, 2.45, color="red", w=3, arrow=True)
for i in range(8):
    D.box(s, 1.2 + i * 1.3, 4.0, 1.2, 0.7, f"체절 {i+1}", fill="lgray" if i % 2 == 0 else "white", line="gray", size=11, shape="rect")
D.callout(s, 0.6, 5.1, 12.15, 1.8, "호메오 돌연변이", "한 구조가 다른 구조로 대체: *Antennapedia* = 더듬이 대신 다리, *Bithorax* = 여분의 날개 한 쌍. 혹스 유전자는 180 bp **호메오박스** → 60 아미노산 호메오 영역을 가진 전사 인자.", size=13)

s = D.slide("유전자 툴킷과 유전자 스위치", kicker="14.3 형태 진화")
D.box(s, 0.6, 1.6, 4.4, 1.0, "초파리  eyeless", fill="sky", line="teal", size=15, bold=True)
D.box(s, 0.6, 2.9, 4.4, 1.0, "생쥐  Pax6", fill="palgr", line="green", size=15, bold=True)
D.line(s, 5.0, 2.1, 6.2, 2.7, color="red", w=2, arrow=True); D.line(s, 5.0, 3.4, 6.2, 2.9, color="red", w=2, arrow=True)
D.box(s, 6.3, 2.2, 3.0, 1.2, "고도로 보존된 서열\n(약 5억 년 전 공동조상)", fill="gold", line="gold", size=12, bold=True)
D.callout(s, 9.6, 1.6, 3.15, 2.3, "툴킷", "발생 조절 유전자의 보존된 모음 → 재배치로 다양성", size=12)
D.callout(s, 0.6, 4.4, 12.15, 2.5, "유전자 스위치", "툴킷이 쓰이는 방식은 **조절 서열(스위치)**이 정한다. 스위치가 바뀌면 유전자 자체는 그대로여도 발현의 시기·위치가 달라져 형태가 바뀐다 → 동물 그룹 사이의 큰 형태 차이도 비교적 작은 발현 변화에서 올 수 있다.", size=15)

D.section("4", "생명의 역사", "시간 · 환경 · 대멸종")

s = D.slide("지층과 연대 측정", kicker="15.1 시간의 틀")
for i, (c, t) in enumerate([("palo", "젊은 지층 — 현재 생물과 유사한 화석"), ("palgr", "중간 지층"), ("sky", "오래된 지층 — 다른 화석")]):
    D.box(s, 0.7, 1.7 + i * 0.95, 5.2, 0.9, t, fill=c, line="gray", size=13, shape="rect")
D.text(s, 0.7, 4.6, 5.2, 0.5, "층위학: 아래가 오래된 층", size=12, color="gray")
D.table(s, 6.4, 1.6, 6.35, ["방법", "범위"], [["¹⁴C / ¹²C", "6만 년 미만"], ["⁴⁰K → ⁴⁰Ar (반감기 13억 년)", "아주 오래된 화성암"], ["고지자기연대측정", "암석의 자기장 기록"]], widths=[3.6, 2.75], size=13, rowh=0.7)
D.callout(s, 0.6, 5.1, 12.15, 1.8, "반감기", "방사성 동위원소의 절반이 안정 동위원소로 붕괴하는 시간. 지질연대표는 이들 방법에 대륙이동·해수면·분자시계 정보를 종합해 만든다.", size=14)

s = D.slide("지구 환경을 바꾼 사건들", kicker="15.2 대륙 · 기후 · 화산 · 운석")
D.table(s, 0.6, 1.5, 12.15, ["요인", "내용", "생명에 미친 영향"], [
    ["대륙이동", "베게너(1912), 판구조론(1960s). 섭입, 대륙 충돌", "해류·기후·해수면 변화, 대멸종"],
    ["기후", "더운 시기와 추운 시기 반복. 빙하 → 해수면 하강", "해양생물 대멸종. 현재는 CO₂ 증가로 급변"],
    ["화산", "페름기 말 대규모 분출 → 햇빛 차단", "빙하 확장, 대멸종"],
    ["운석", "백악기 말(6,550만 년 전), 이리듐 층", "화재, 광합성 차단 → 대멸종"]], widths=[2.0, 5.5, 4.65], size=13, rowh=0.85)

s = D.slide("대기 산소의 변화", kicker="15.3 O₂")
D.line(s, 1.0, 5.4, 8.0, 5.4, color="gray", w=2, arrow=True)
D.line(s, 1.0, 5.4, 1.0, 1.7, color="gray", w=2, arrow=True)
pts = [(1.0, 5.3), (2.0, 5.3), (3.0, 5.2), (3.8, 4.7), (4.6, 4.0), (5.4, 3.0), (6.2, 2.6), (7.0, 2.3), (7.8, 2.4)]
D.poly(s, pts, color="teal", w=5)
for x, t in [(2.0, "남세균\n광합성"), (3.8, "호상철광층"), (5.4, "큰 진핵\n세포(15억)"), (6.8, "캄브리아기")]:
    D.text(s, x - 0.6, 5.5, 1.5, 0.7, t, size=9, align="c", color="gray")
D.text(s, 0.2, 1.6, 0.8, 0.5, "O₂", size=14, bold=True, color="teal")
D.text(s, 1.0, 6.2, 6.5, 0.4, "시간 → (개념도: 수치 아님)", size=11, color="gray")
D.bullets(s, 8.4, 1.6, 4.4, 5.0, ["남세균이 물에서 수소를 얻는 광합성 → O₂ 부산물", "O₂ + 용존 철 → **호상철광층**", "**스트로마톨라이트** 화석", "산화 대사로 ATP 대량 생산", "**오존층**이 자외선 차단 → 육상 진출", "혐기성 원핵생물에게는 유독했다"], size=13, gap=6)

s = D.slide("지질시대 연표", kicker="15.4 누대 · 대 · 기")
items = [("선캄브리아기", 6.0, "gray"), ("고생대", 2.4, "teal"), ("중생대", 2.0, "orange"), ("신생대", 1.6, "green")]
x = 0.7
for n, w, c in items:
    D.box(s, x, 1.8, w, 1.0, n, fill=c, line="white", size=12, color="white", bold=True, shape="rect")
    x += w
D.text(s, 0.7, 2.9, 12, 0.5, "※ 길이는 시간 비례가 아닌 개념 배치 (선캄브리아기가 지구 역사의 약 88%)", size=12, color="gray")
D.table(s, 0.6, 3.6, 12.15, ["시기", "핵심 사건"], [["약 38억 년 전", "생명 출현 · 약 15억 년 전 진핵생물 · 약 5.8억 년 전 다세포 진핵생물 방산"], ["캄브리아기 (5.4억 년 전~)", "캄브리아기 폭발 — 현존 동물군 다수 출현"], ["고생대 중후기", "육상 진출(식물·절지동물·양서류) · 양막류 · 석탄기 삼림"], ["중생대", "판게아 분리 · 공룡 · 최초 포유류 · 현화식물 방산"], ["신생대", "포유류·조류·현화식물 방산 · 인류 계통"]], widths=[3.4, 8.75], size=12, rowh=0.5)

s = D.slide("대멸종과 회복", kicker="15.4 위기와 방산")
data = [("오르도비스기 말", 75, "빙하·해수면 하강"), ("데본기 말", 75, "운석 충돌·대륙붕 감소 (해양종)"), ("페름기 말", 96, "화산·빙하·산소 저하"), ("트라이아스기 말", 65, "—"), ("백악기 말", 0, "운석 충돌 (이리듐)")]
for i, (n, v, c) in enumerate(data):
    y = 1.6 + i * 0.85
    D.text(s, 0.6, y, 3.2, 0.6, n, size=13, bold=True, anchor="m")
    if v:
        D.box(s, 3.9, y + 0.05, 5.5 * v / 100, 0.5, f"{v}%", fill="red" if v > 90 else "orange", line="white", size=12, color="white", bold=True, shape="rect")
    else:
        D.text(s, 3.9, y, 3, 0.6, "공룡 등 대량 소멸", size=11, color="gray", anchor="m")
    D.text(s, 9.7, y, 3.1, 0.6, c, size=11, color="gray", anchor="m")
D.callout(s, 0.6, 6.0, 12.15, 0.9, "패턴", "대멸종 후에는 비어 있는 생태적 지위에 생존 계통이 방산한다.", size=14)

s = D.slide("화석 기록의 한계와 의미", kicker="15.5 화석")
D.bullets(s, 0.6, 1.5, 6.4, 4.5, ["극소수만 화석이 되고, 그중 소수만 발굴", "산소가 적은 곳에 묻혀야 부패를 면함", "지질 작용이 화석을 파괴·변형", "단단한 골격의 해양동물, 곤충·거미류는 기록이 좋음", "수천만 종 중 기재된 화석종은 약 30만 종"], size=14, gap=8)
D.callout(s, 7.3, 1.5, 5.45, 3.3, "그래도 충분", "불완전하지만 진화의 **전반적 양상**을 명확히 구성하기에는 충분하다. 먼 과거의 세부는 모른다.", size=14)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "계통수 + 화석", "계통수의 가지 순서와 화석 연대, 분자시계를 함께 쓰면 생명 역사의 주요 사건을 재구성할 수 있다.", size=15)

D.slide("핵심 정리", [
    "진화 = 집단의 유전적 조성 변화. 요인: **돌연변이·자연선택·유전자 흐름·유전적 부동·성선택**",
    "**p + q = 1, p²+2pq+q²** (하디-바인베르크). 안정성·방향성·분단성 선택, 빈도-의존성·이형접합체 이점",
    "종개념 3종, **생식적 격리**, 이소적/동소적(배수성) 종분화, **적응방산**",
    "계통수: 분기군·자매종, **공유파생형질**, 호모플라시, 절약원리, 분자시계, 단계통군",
    "**중립 이론**(비동의/동의), 유전자 중복·재조합·수평 전달, 진화발생(**혹스·툴킷·스위치**)",
    "지층·방사성연대결정, 대륙이동·화산·운석·**대기 O₂**, 캄브리아기 폭발과 대멸종",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L10.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
