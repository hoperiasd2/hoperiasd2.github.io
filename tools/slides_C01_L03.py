#!/usr/bin/env python3
"""C01-L03 슬라이드: 세포 구조, 막, 신호와 반응 (교재 4장 범위). 강의록 notes/C01-L03.md와 같은 내용. 도식은 모두 직접 그린 도형."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L03", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def lipid(s, x, y, up=True, hc="orange", n=1):
    """인지질 한 분자 (머리 원 + 꼬리 두 줄). up=True면 머리가 위."""
    D.circle(s, x, y, 0.17, fill=hc)
    d = 1 if up else -1
    D.line(s, x - 0.06, y + d * 0.17, x - 0.06, y + d * 0.75, color="gray", w=2)
    D.line(s, x + 0.06, y + d * 0.17, x + 0.06, y + d * 0.75, color="gray", w=2)


def membrane(s, x0, y, n, step=0.42, hc="orange"):
    for i in range(n):
        lipid(s, x0 + i * step, y, True, hc)
        lipid(s, x0 + i * step, y + 1.5, False, hc)


# ------------------------------------------------------------------ 표지
D.cover("일반생물학 · 제3강", "세포 구조, 막,\n신호와 반응",
        "세포설 · 생체막 · 수송 · 세포골격 · 소기관 · 신호전달", "Principles of Life 4장 범위")

D.slide("학습 목표", [
    "세포설을 설명하고 **표면적 대 부피 비**로 세포 크기의 한계를 계산한다",
    "유동 모자이크 모델로 막의 지질·단백질·탄수화물과 **막 유동성** 요인을 설명한다",
    "단순확산, 삼투, 촉진확산, **1차·2차 능동수송**, 소낭 수송을 구분한다",
    "세포골격 세 종류, 세포벽·세포외기질, **세포연접** 네 종류를 비교한다",
    "핵, 내막계, 미토콘드리아, 엽록체 등 **소기관의 구조-기능**을 연결한다",
    "신호전달의 3단계, 수용체 유형, **2차 전달자**, 증폭·종결·통합을 설명한다",
], kicker="OBJECTIVES", size=21)

# ================================================================== 1. 세포
D.section("1", "세포의 크기와 종류", "세포설 · 표면적/부피 · 원핵/진핵")

s = D.slide("세포설과 세포의 내부 구획", kicker="4.1 세포설")
for i, (n, t) in enumerate([("①", "세포는 생명의 기본 단위이다"), ("②", "모든 생물은 세포로 구성된다"), ("③", "모든 세포는 기존의 세포에서 나온다")]):
    D.circle(s, 1.1, 2.0 + i * 1.05, 0.36, fill="teal", text=n, size=16, color="white", bold=True)
    D.text(s, 1.65, 1.78 + i * 1.05, 5.2, 0.8, t, size=18, bold=True, anchor="m")
D.callout(s, 7.4, 1.6, 5.35, 3.3, "세포 안의 용어", "**세포질(cytoplasm)** = 핵을 제외한 세포 내부 전체\n**세포기질(cytosol)** = 소기관 사이를 채우는 액체\n**세포막** = 외부와 다른 화학 조성을 안에 유지하게 하는 경계", size=15)
D.bullets(s, 0.6, 5.2, 12.1, 1.8, [
    "내부의 이온 농도, pH, 효소·기질 농도가 주변과 달라야 생명 활동이 가능하다",
    "세 번째 문장 = 세포분열과 **유전의 연속성**",
], size=17, gap=7)

s = D.slide("세포가 작은 이유: 표면적 대 부피 비", kicker="4.1 크기의 한계")
D.table(s, 0.6, 1.6, 5.8, ["반지름", "표면적 4πr²", "부피 4/3πr³", "표면적/부피"], [
    ["1", "12.6", "4.2", "3.0"], ["2", "50.3", "33.5", "1.5"], ["5", "314", "524", "0.6"], ["10", "1257", "4189", "0.3"]],
    widths=[1.1, 1.6, 1.6, 1.5], size=14, rowh=0.55)
# 정육면체 시각화
for i, (r, c) in enumerate([(0.35, "palgr"), (0.7, "sky"), (1.2, "palo")]):
    D.circle(s, 8.0 + i * 1.7, 2.5, r, fill=c, line="teal")
D.text(s, 7.2, 3.8, 1.6, 0.4, "r = 1", size=13, align="c"); D.text(s, 8.9, 3.8, 1.6, 0.4, "r = 2", size=13, align="c"); D.text(s, 10.6, 3.8, 1.6, 0.4, "r = 3.4", size=13, align="c")
D.callout(s, 0.6, 5.0, 5.8, 1.9, "왜 문제인가", "물질은 모두 **표면**을 지나 드나든다.\n표면적 = 공급·배출의 한도\n부피 = 필요량\n→ 커질수록 공급이 수요를 못 따라간다.", size=14)
D.bullets(s, 7.2, 4.5, 5.55, 2.4, [
    "표면적 ∝ r², 부피 ∝ r³",
    "큰 세포는 **모양**으로 해결: 신경 돌기, 장 융모(표면 확장)",
    "막 소기관 = 내부 반응 면적 확보",
], size=15, gap=6)

s = D.slide("원핵세포와 진핵세포", kicker="4.2 세포의 두 유형")
# 원핵
D.text(s, 0.6, 1.5, 4, 0.4, "원핵세포", size=18, color="navy", bold=True)
D.box(s, 0.7, 2.0, 3.6, 2.2, "", fill="paleg", line="gold", shape="oval")
D.box(s, 1.5, 2.6, 1.7, 0.8, "핵양체\n(원형 DNA)", fill="palv", line="violet", size=13, bold=True, shape="oval")
for k in range(5):
    D.circle(s, 1.2 + k * 0.55, 3.8 - (k % 2) * 0.1, 0.1, fill="teal")
D.text(s, 0.7, 4.3, 3.6, 0.4, "리보솜 ● — 막성 소기관 없음", size=12, color="gray", align="c")
# 진핵
D.text(s, 5.0, 1.5, 4, 0.4, "진핵세포", size=18, color="navy", bold=True)
D.box(s, 5.0, 2.0, 3.9, 2.2, "", fill="palgr", line="green", shape="oval")
D.circle(s, 6.3, 3.0, 0.5, fill="palv", line="violet", text="핵", size=14, bold=True)
D.box(s, 7.0, 2.4, 1.0, 0.5, "미토", fill="palo", line="orange", size=11, shape="oval")
D.box(s, 7.1, 3.3, 1.2, 0.5, "ER·Golgi", fill="sky", line="teal", size=11, shape="oval")
D.text(s, 5.0, 4.3, 3.9, 0.4, "핵 + 막성 소기관", size=12, color="gray", align="c")
D.table(s, 9.3, 1.6, 3.45, ["", "원핵", "진핵"], [["핵", "없음", "있음"], ["DNA", "원형 1개", "선형 여럿"], ["소기관", "없음", "있음"], ["크기", "1~10 μm", "10~100 μm"], ["리보솜", "있음", "있음"]],
        widths=[0.95, 1.2, 1.3], size=12, rowh=0.5)
D.bullets(s, 0.6, 5.0, 12.1, 2.0, [
    "원핵 = 세균·고세균. 단백질 껍질로 싸인 구획 같은 **막 없는 구획화**도 최근 확인",
    "진핵의 막 구획화 → 서로 맞지 않는 반응(pH, 효소 조성)을 **동시에 다른 장소에서** 진행",
], size=16, gap=7)

# ================================================================== 2. 막
D.section("2", "생체막", "유동 모자이크 모델")

s = D.slide("유동 모자이크 모델: 지질 바다 위의 단백질", kicker="4.3 막의 구조")
membrane(s, 0.9, 2.3, 18, 0.4)
# 단백질
D.box(s, 2.5, 2.1, 0.9, 2.2, "내재성", fill="palv", line="violet", size=11, bold=True, shape="round")
D.box(s, 5.3, 2.1, 0.9, 2.2, "막관통", fill="palv", line="violet", size=11, bold=True, shape="round")
D.box(s, 7.4, 1.65, 1.0, 0.5, "표재성", fill="palgr", line="green", size=11, bold=True)
D.box(s, 3.9, 4.3, 0.9, 0.5, "표재성", fill="palgr", line="green", size=11, bold=True)
D.line(s, 9.4, 2.15, 9.4, 2.8, color="red", w=2)
D.circle(s, 9.4, 2.0, 0.13, fill="red")
D.text(s, 8.6, 1.35, 2.2, 0.3, "고정성 (지질에 공유결합)", size=10, color="red")
for x in [3.0, 5.7]:
    for k in range(3):
        D.circle(s, x - 0.35 + k * 0.28, 1.95 - k * 0.1, 0.07, fill="gold")
D.text(s, 0.9, 1.2, 4, 0.3, "세포 바깥 (당사슬 = 인식 신호)", size=12, color="gold", bold=True)
D.text(s, 0.9, 4.95, 4, 0.3, "세포질 쪽", size=12, color="gray", bold=True)
D.table(s, 8.9, 3.2, 3.85, ["단백질", "붙는 방식"], [["내재성", "이중층에 박힘 (관통 포함)"], ["표재성", "표면에 약하게 결합"], ["고정성", "지질에 공유결합"]], widths=[1.1, 2.75], size=12, rowh=0.5)
D.bullets(s, 0.6, 5.35, 12.1, 1.6, [
    "지질은 막의 소수성 중심부 — 인지질 약 25개당 단백질 1개 (미토콘드리아 내막은 지질 5개당 1개)",
    "단백질은 안쪽·바깥쪽 면에서 **비대칭**으로 분포 — 면마다 다른 기능",
], size=15, gap=5)

s = D.slide("막 유동성을 결정하는 요인", kicker="4.3 유동성")
D.table(s, 0.6, 1.6, 7.0, ["요인", "유동성 ↑", "유동성 ↓"], [
    ["지방산 포화도", "불포화(꺾임)", "포화(곧음)"], ["사슬 길이", "짧음", "김"], ["온도", "높음", "낮음"],
    ["콜레스테롤", "저온에서 ↑", "고온에서 ↓"]], widths=[2.2, 2.4, 2.4], size=15, rowh=0.65)
# 포화 vs 불포화 도식
for i in range(5):
    D.line(s, 8.4 + i * 0.28, 1.7, 8.4 + i * 0.28, 3.1, color="gray", w=3)
D.text(s, 8.2, 3.15, 1.8, 0.4, "포화: 촘촘", size=12, align="c")
for i in range(5):
    D.poly(s, [(10.9 + i * 0.36, 1.7), (10.9 + i * 0.36, 2.2), (10.78 + i * 0.36, 2.4), (10.9 + i * 0.36, 2.6), (10.9 + i * 0.36, 3.1)], color="gray", w=3)
D.text(s, 10.9, 3.15, 1.8, 0.4, "불포화: 성김", size=12, align="c")
D.callout(s, 0.6, 5.2, 6.0, 1.7, "콜레스테롤 = 온도 완충제", "저온: 지질이 지나치게 촘촘히 굳는 것을 막음\n고온: 지질의 움직임을 억제\n식물에서는 구조가 비슷한 **피토스테롤**", size=14)
D.bullets(s, 7.2, 5.2, 5.55, 1.8, [
    "저온을 겪는 세포는 포화·긴 사슬 인지질을 **불포화·짧은 사슬**로 교체",
    "세포·소기관마다 지질 조성이 다르다 (길이, 불포화도, 머리 종류)",
], size=15, gap=7)

s = D.slide("막의 탄수화물은 인식 신호이다", kicker="4.3 당지질과 당단백질")
membrane(s, 0.9, 2.5, 10, 0.42)
for x, t in [(1.7, "당지질"), (3.4, "당단백질")]:
    for k in range(4):
        D.circle(s, x + 0.12 * k, 2.1 - 0.15 * k, 0.08, fill="gold")
D.box(s, 3.2, 2.35, 0.45, 1.8, "", fill="palv", line="violet", shape="round")
D.text(s, 0.8, 1.4, 2.0, 0.3, "당지질", size=13, color="gold", bold=True)
D.text(s, 3.0, 1.4, 2.0, 0.3, "당단백질", size=13, color="gold", bold=True)
D.table(s, 6.4, 1.6, 6.35, ["분자", "구성"], [["당지질 (glycolipid)", "탄수화물 + 지질"], ["당단백질 (glycoprotein)", "탄수화물 + 단백질"], ["프로테오글리칸", "탄수화물 잔기가 많은 경우"]], widths=[2.7, 3.65], size=14, rowh=0.62)
D.bullets(s, 0.6, 4.9, 12.1, 2.0, [
    "탄수화물은 막의 **바깥쪽**에만 존재",
    "기능: **세포 인식** — 자기/비자기 구분, 혈액형, 면역 세포의 표적 확인",
    "당지질은 막 유동성에도 영향을 줄 수 있다",
], size=17, gap=8)

# ================================================================== 3. 수송
D.section("3", "막을 통한 수송", "확산 · 삼투 · 촉진확산 · 능동수송 · 소낭")

s = D.slide("수송 방식의 분류", kicker="4.4 개관")
D.box(s, 4.8, 1.5, 3.7, 0.7, "막을 통한 수송", fill="navy", size=18, color="white", bold=True)
D.line(s, 5.6, 2.2, 3.0, 2.8, color="gray", w=2.5, arrow=True); D.line(s, 7.7, 2.2, 10.3, 2.8, color="gray", w=2.5, arrow=True)
D.box(s, 1.0, 2.8, 4.0, 0.7, "수동수송: 에너지 불필요", fill="paleg", line="gold", size=16, bold=True)
D.box(s, 8.3, 2.8, 4.4, 0.7, "능동수송: 대사 에너지 필요", fill="palr", line="red", size=16, bold=True)
for i, t in enumerate(["단순확산", "삼투", "촉진확산"]):
    D.box(s, 0.8 + i * 1.65, 4.1, 1.5, 0.7, t, fill="lgray", size=14, bold=True)
D.line(s, 3.0, 3.5, 3.0, 4.05, color="gray", w=2)
for i, t in enumerate(["1차 능동수송", "2차 능동수송"]):
    D.box(s, 8.4 + i * 2.2, 4.1, 2.0, 0.7, t, fill="lgray", size=14, bold=True)
D.line(s, 10.5, 3.5, 10.5, 4.05, color="gray", w=2)
D.text(s, 0.6, 5.2, 5.5, 0.4, "농도 기울기를 따라 (높은 곳 → 낮은 곳)", size=14, color="gray")
D.text(s, 7.8, 5.2, 5.2, 0.4, "농도 기울기에 역행, 방향성 있음", size=14, color="gray")
D.callout(s, 0.6, 5.8, 12.15, 1.1, "선택적 투과성", "작은 비극성 분자는 직접 통과, 이온·큰 극성 분자는 막 단백질이 필요, 거대분자는 소낭으로 운반된다.", size=14)

s = D.slide("확산과 단순확산", kicker="4.4 확산")
D.box(s, 0.7, 1.8, 3.2, 3.0, "", fill="sky", line="teal", shape="rect")
D.box(s, 4.3, 1.8, 3.2, 3.0, "", fill="palo", line="orange", shape="rect")
D.line(s, 3.9, 3.3, 4.3, 3.3, color="red", w=3, arrow=True)
import random as _r
_r.seed(3)
for i in range(18):
    D.circle(s, 0.9 + _r.random() * 2.8, 2.0 + _r.random() * 2.6, 0.07, fill="teal")
for i in range(4):
    D.circle(s, 4.5 + _r.random() * 2.8, 2.0 + _r.random() * 2.6, 0.07, fill="orange")
D.text(s, 0.7, 4.9, 3.2, 0.4, "농도 높음", size=13, color="teal", bold=True, align="c")
D.text(s, 4.3, 4.9, 3.2, 0.4, "농도 낮음", size=13, color="orange", bold=True, align="c")
D.table(s, 8.0, 1.7, 4.75, ["확산이 빠른 조건", ""], [["입자", "작을수록"], ["온도", "높을수록"], ["농도 기울기", "클수록"], ["거리·면적", "짧고 넓을수록"]], widths=[2.4, 2.35], size=14, rowh=0.55)
D.bullets(s, 0.6, 5.5, 12.1, 1.5, [
    "O₂, CO₂ 같은 **작은 비극성 분자**는 이중층을 직접 통과 — 지용성이 클수록 빠르다",
    "이온과 큰 극성 분자는 소수성 중심부를 통과하지 못한다",
], size=16, gap=6)

s = D.slide("삼투와 긴장성", kicker="4.4 삼투")
# 세 가지 용액
cases = [("고장액", "palr", "물이 빠져나감\n쪼그라듦", 0.45), ("등장액", "paleg", "변화 없음", 0.7), ("저장액", "sky", "물이 들어옴\n부풀어 터짐", 1.0)]
for i, (n, c, t, r) in enumerate(cases):
    cx = 2.1 + i * 3.4
    D.box(s, cx - 1.4, 1.6, 2.8, 2.5, "", fill=c, line="gray", shape="rect")
    D.circle(s, cx, 2.9, r * 0.9, fill="white", line="teal", w=2) if False else D.circle(s, cx, 2.9, r * 0.9, fill="white", line="teal")
    D.text(s, cx - 1.4, 4.15, 2.8, 0.4, n, size=16, bold=True, color="navy", align="c")
    D.text(s, cx - 1.4, 4.55, 2.8, 0.7, t, size=13, color="gray", align="c")
D.table(s, 0.6, 5.35, 7.3, ["", "동물세포", "식물세포"], [["저장액", "터질 수 있음", "팽압↑ 단단함(정상)"], ["고장액", "쪼그라듦", "원형질분리, 시듦"]], widths=[1.3, 2.7, 3.3], size=13, rowh=0.5)
D.callout(s, 8.2, 5.35, 4.55, 1.6, "삼투압 Π = cRT", "c 삼투질농도, R 기체상수, T 절대온도. 물은 아쿠아포린으로 투과성이 크게 증가", size=12)

s = D.slide("촉진확산: 채널과 운반체", kicker="4.4 막 단백질")
D.box(s, 0.6, 2.8, 5.6, 0.9, "", fill="paleg", line="gold", shape="rect")
D.text(s, 0.65, 2.9, 5.5, 0.3, "인지질 이중층", size=11, color="gold", bold=True, align="c")
D.box(s, 1.3, 2.4, 0.9, 1.7, "채널", fill="palv", line="violet", size=13, bold=True)
D.circle(s, 1.75, 1.8, 0.14, fill="orange"); D.line(s, 1.75, 1.95, 1.75, 4.5, color="orange", w=2.5, arrow=True)
D.box(s, 3.9, 2.4, 1.2, 1.7, "운반체", fill="palv", line="violet", size=13, bold=True)
D.circle(s, 4.5, 1.8, 0.14, fill="gold"); D.line(s, 4.5, 1.95, 4.5, 2.35, color="gold", w=2.5, arrow=True)
D.circle(s, 4.5, 4.55, 0.14, fill="gold")
D.text(s, 0.6, 4.9, 2.6, 0.5, "통로를 따라 이동", size=12, color="gray", align="c")
D.text(s, 3.2, 4.9, 3.0, 0.5, "결합 → 모양 변화 → 반대편 방출", size=12, color="gray", align="c")
D.table(s, 6.7, 1.7, 6.05, ["종류", "특징"], [
    ["이온 채널", "특정 이온에만 특이적"], ["아쿠아포린", "물의 통과를 촉진"],
    ["개폐형 채널", "자극이 구조를 바꿀 때 열림"], ["  리간드 개폐형", "화학 신호 결합 시 열림"],
    ["  전압 개폐형", "막 전압 변화로 열림/닫힘"], ["운반체 (포도당 수송체)", "결합 후 모양 변화, 포화됨"]], widths=[2.7, 3.35], size=13, rowh=0.52)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "포화", "촉진확산은 통로·결합 자리 수가 한정되어 기질 농도를 높여도 속도가 일정 값에서 멈춘다. 단순확산은 포화되지 않고 기울기에 비례한다.", size=14)

s = D.slide("능동수송: 1차와 2차", kicker="4.4 능동수송")
D.box(s, 0.6, 3.0, 5.7, 0.7, "", fill="paleg", line="gold", shape="rect")
D.box(s, 1.7, 2.5, 1.5, 1.7, "Na⁺-K⁺\n펌프", fill="palv", line="violet", size=14, bold=True)
D.circle(s, 1.1, 1.85, 0.2, fill="teal", text="Na", size=10, color="white", bold=True)
D.line(s, 1.4, 2.0, 1.9, 2.5, color="teal", w=2.5, arrow=True)
D.circle(s, 4.4, 4.9, 0.2, fill="orange", text="K", size=10, color="white", bold=True)
D.text(s, 0.6, 1.4, 2.6, 0.4, "세포 밖", size=12, color="gray")
D.text(s, 0.6, 4.4, 2.6, 0.4, "세포 안", size=12, color="gray")
D.box(s, 3.4, 4.4, 0.9, 0.4, "ATP", fill="gold", size=12, color="white", bold=True)
D.bullets(s, 0.6, 5.2, 5.8, 1.8, ["1차: ATP를 직접 사용", "Na⁺ 3개 ↑ 밖으로, K⁺ 2개 ↓ 안으로", "Na⁺ 기울기와 막전위 형성"], size=14, gap=4)
# 2차
D.box(s, 7.0, 3.0, 5.7, 0.7, "", fill="paleg", line="gold", shape="rect")
D.box(s, 8.6, 2.5, 2.4, 1.7, "공동수송체", fill="palv", line="violet", size=14, bold=True)
D.circle(s, 8.9, 1.8, 0.2, fill="teal", text="Na", size=10, color="white", bold=True)
D.circle(s, 10.1, 1.8, 0.2, fill="gold", text="G", size=11, color="white", bold=True)
D.line(s, 8.9, 2.05, 9.3, 2.5, color="teal", w=2.5, arrow=True); D.line(s, 10.1, 2.05, 9.9, 2.5, color="gold", w=2.5, arrow=True)
D.text(s, 7.0, 4.4, 5.7, 0.4, "포도당(G): 기울기에 역행하여 따라 들어온다", size=12, color="gray", align="c")
D.bullets(s, 7.0, 5.2, 5.75, 1.8, ["2차: 이온 기울기가 에너지원", "두 물질을 동시에 수송 = 연관수송", "Na⁺ 기울기는 Na⁺-K⁺ 펌프가 유지"], size=14, gap=4)

s = D.slide("수송 방식 한눈에 비교", kicker="4.4 정리")
D.table(s, 0.6, 1.6, 12.15, ["방식", "막 단백질", "에너지", "방향", "포화"], [
    ["단순확산", "불필요", "없음", "순방향", "×"], ["삼투", "아쿠아포린이 도움", "없음", "물이 용질 쪽으로", "×"],
    ["촉진확산", "채널, 운반체", "없음", "순방향", "○"], ["1차 능동수송", "펌프", "ATP", "역방향", "○"],
    ["2차 능동수송", "공동수송체", "이온 기울기", "한 물질은 역방향", "○"]], widths=[2.4, 3.0, 2.2, 3.2, 1.35], size=14, rowh=0.62)
D.text(s, 0.6, 6.3, 12.15, 0.8, "수동 = 기울기를 **내려가는** 이동 / 능동 = 기울기를 **거슬러 올라가는** 이동 (에너지로 퍼 올림)", size=17, color="navy", bold=True)

s = D.slide("소낭 수송: 거대분자의 이동", kicker="4.4 exocytosis와 endocytosis")
D.box(s, 0.8, 3.2, 5.7, 0.35, "", fill="paleg", line="gold", shape="rect")
D.text(s, 0.8, 1.3, 5, 0.4, "exocytosis (세포외방출)", size=16, color="navy", bold=True)
D.circle(s, 2.3, 4.2, 0.45, fill="palgr", line="green")
D.line(s, 2.3, 3.7, 2.3, 3.3, color="red", w=3, arrow=True)
D.circle(s, 2.3, 2.4, 0.45, fill="palgr", line="green")
D.text(s, 3.0, 2.1, 3.4, 0.9, "소낭이 막과 융합 → 내용물 방출\n소화 효소, 신경전달물질, 세포벽 성분", size=12, color="gray")
D.text(s, 7.2, 1.3, 5, 0.4, "endocytosis (세포 안으로)", size=16, color="navy", bold=True)
D.box(s, 7.2, 3.2, 5.5, 0.35, "", fill="paleg", line="gold", shape="rect")
D.circle(s, 8.7, 2.4, 0.45, fill="palgr", line="green")
D.line(s, 8.7, 2.9, 8.7, 3.3, color="red", w=3, arrow=True)
D.circle(s, 8.7, 4.2, 0.45, fill="palgr", line="green")
D.table(s, 0.6, 5.0, 12.15, ["종류", "대상", "특징"], [
    ["식세포작용", "큰 입자·다른 세포", "수용체 결합 → 식포 → 리소좀과 융합해 분해"],
    ["음세포작용", "용액·녹은 물질", "작은 소낭으로 들여옴"],
    ["수용체 매개", "특정 거대분자", "클라트린이 움푹한 곳을 덮어 소낭 안정화"]], widths=[2.2, 3.2, 6.75], size=13, rowh=0.5)

# ================================================================== 4. 세포골격
D.section("4", "세포골격과 세포 바깥", "섬유 · 벽 · 기질 · 연접")

s = D.slide("세포골격의 세 가지 섬유", kicker="4.5 세포골격")
specs = [("미세섬유", "액틴", "가장 가늘다", "세포 모양·이동·수축\n위족, 세포질 흐름, 분열 시 조임", "orange"),
         ("중간섬유", "케라틴 등 (6부류 ~50종)", "중간", "장력 견딤, 핵·소기관 위치 유지\n데스모솜과 연결", "green"),
         ("미세소관", "튜불린", "가장 굵다", "소기관 이동의 길 (키네신)\n섬모·편모 (디네인)", "violet")]
for i, (n, p, th, f, c) in enumerate(specs):
    x = 0.6 + i * 4.1
    D.box(s, x, 1.6, 3.95, 0.6, n, fill=c, size=19, color="white", bold=True)
    D.box(s, x, 2.2, 3.95, 0.55, f"단위: {p}", fill="lgray", size=13, bold=True)
    D.line(s, x + 0.4, 3.3, x + 3.5, 3.3, color=c, w=[3, 6, 11][i])
    D.text(s, x, 3.65, 3.95, 0.4, th, size=12, color="gray", align="c")
    D.box(s, x, 4.1, 3.95, 1.5, f, fill="white", line=c, size=13)
D.text(s, 0.6, 5.9, 12.15, 1.0, "공통 역할: 세포를 지탱하고 모양 유지 · 소기관을 제자리에 고정하거나 이동 · 세포외 구조와 상호작용해 세포를 고정", size=15, color="navy", bold=True)

s = D.slide("미세섬유와 미세소관: 동적 불안정성", kicker="4.5 조립과 해체")
D.text(s, 0.6, 1.5, 6, 0.4, "액틴 필라멘트: 양성 끝에서 첨가, 음성 끝에서 해체", size=15, color="orange", bold=True)
for k in range(8):
    D.circle(s, 1.2 + k * 0.5, 2.5, 0.2, fill="orange")
D.text(s, 0.6, 2.9, 1.0, 0.4, "음성 끝", size=11, color="gray")
D.text(s, 4.9, 2.9, 1.2, 0.4, "양성 끝 (+)", size=11, color="gray")
D.circle(s, 5.7, 1.9, 0.2, fill="orange", line="red")
D.line(s, 5.6, 2.1, 5.35, 2.35, color="red", w=2.5, arrow=True)
D.text(s, 0.6, 3.6, 12, 0.4, "미세소관: 튜불린 중합체, 속이 빈 관", size=15, color="violet", bold=True)
for k in range(8):
    D.box(s, 1.2 + k * 0.5, 4.2, 0.4, 0.9, "", fill="palv", line="violet", shape="rect")
D.bullets(s, 7.0, 1.6, 5.75, 3.0, [
    "둘 다 **동적 불안정성** — 빠른 조립/해체",
    "액틴: 위족 형성, 근육에서 미오신과 수축",
    "미세소관: 키네신이 이 위로 소낭을 운반",
], size=16, gap=9)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "섬모와 편모", "섬모: 지름 약 0.25 μm의 짧은 돌기 / 편모: 100~200 μm. 운동성 섬모·편모는 **9+2 배열**(바깥 쌍 9, 가운데 2). 바깥 쌍에 붙은 **디네인**이 구부러짐을 만든다.", size=14)

s = D.slide("세포벽과 세포외기질", kicker="4.6 세포 바깥 구조")
D.table(s, 0.6, 1.6, 6.3, ["구조", "생물", "성분"], [
    ["세포벽", "식물", "셀룰로스"], ["세포벽", "균류", "키틴"], ["세포벽", "세균", "펩티도글리칸"], ["세포외기질", "동물", "콜라겐 + 프로테오글리칸"]], widths=[1.8, 1.5, 3.0], size=14, rowh=0.6)
D.text(s, 7.3, 1.5, 5.45, 0.5, "세포외기질의 기능", size=17, color="navy", bold=True)
D.bullets(s, 7.3, 2.0, 5.45, 3.6, [
    "세포들을 조직으로 묶음",
    "연골·피부 등의 물리적 성질",
    "물질의 여과",
    "발생·회복 시 세포 이동 방향 지정",
], size=16, gap=8)
D.bullets(s, 0.6, 5.2, 6.3, 1.8, [
    "세포벽: 세포를 보호하고 모양을 지탱, **팽압을 견딤**",
    "세균도 조건에 따라 기질을 만든다 → **생물막**: 세포 간 의사소통과 대사물질·유전 정보 교환",
], size=15, gap=8)

s = D.slide("세포연접: 이웃 세포를 연결하는 네 가지", kicker="4.6 세포연접")
types = [("밀착연접", "tight junction", "틈으로 물질이 새는 것을 차단", "방광·장 상피", "red"),
         ("데스모솜", "desmosome", "기계적으로 단단히 묶음 (물질은 통과 가능)", "피부, 심근", "orange"),
         ("간극연접", "gap junction", "막 채널: 이온·작은 분자 통과", "심근세포 사이", "green"),
         ("원형질연락사", "plasmodesmata", "식물세포 사이: 물·이온·호르몬·RNA·단백질", "인접 식물세포", "violet")]
for i, (n, e, f, ex, c) in enumerate(types):
    x = 0.6 + i * 3.1
    D.box(s, x, 1.6, 2.95, 0.7, n, fill=c, size=17, color="white", bold=True)
    D.text(s, x, 2.3, 2.95, 0.4, e, size=12, color="gray", align="c")
    D.box(s, x, 2.75, 2.95, 1.6, f, fill="lgray", size=13)
    D.box(s, x, 4.45, 2.95, 0.6, ex, fill="white", line=c, size=12, bold=True)
# 도식
D.box(s, 0.9, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect"); D.box(s, 2.0, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect")
D.line(s, 2.0, 5.4, 2.0, 6.7, color="red", w=5)
D.box(s, 4.0, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect"); D.box(s, 5.2, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect")
D.line(s, 5.1, 5.9, 5.2, 5.9, color="orange", w=6); D.line(s, 5.1, 6.2, 5.2, 6.2, color="orange", w=6)
D.box(s, 7.1, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect"); D.box(s, 8.3, 5.4, 1.1, 1.3, "", fill="sky", line="teal", shape="rect")
D.line(s, 8.2, 5.7, 8.3, 5.7, color="green", w=8); D.line(s, 8.2, 6.2, 8.3, 6.2, color="green", w=8)
D.box(s, 10.2, 5.4, 1.1, 1.3, "", fill="palgr", line="green", shape="rect"); D.box(s, 11.5, 5.4, 1.1, 1.3, "", fill="palgr", line="green", shape="rect")
D.line(s, 11.3, 5.7, 11.5, 5.7, color="violet", w=8); D.line(s, 11.3, 6.2, 11.5, 6.2, color="violet", w=8)

# ================================================================== 5. 소기관
D.section("5", "세포소기관", "핵 · 내막계 · 에너지 변환 · 기타")

s = D.slide("핵: DNA의 보관소", kicker="4.7 핵")
D.circle(s, 3.4, 3.4, 1.6, fill="palv", line="violet")
D.circle(s, 3.4, 3.4, 1.35, fill="white", line="violet")
D.circle(s, 3.0, 3.1, 0.4, fill="palo", line="orange", text="인", size=13, bold=True)
D.poly(s, [(3.6, 3.6), (3.9, 3.3), (4.2, 3.7), (4.4, 3.4)], color="navy", w=3)
for a in [20, 70, 130, 190, 250, 310]:
    D.circle(s, 3.4 + 1.5 * _m.cos(_m.radians(a)), 3.4 + 1.5 * _m.sin(_m.radians(a)), 0.1, fill="gold")
D.text(s, 1.0, 5.2, 4.8, 0.4, "● 핵공  |  이중막 = 핵막", size=12, color="gray", align="c")
D.bullets(s, 6.4, 1.6, 6.35, 5.3, [
    "대부분의 세포 DNA가 위치",
    "**핵막**: 두 겹의 막, 수천 개의 **핵공**이 물질 출입을 조절",
    "**인(nucleolus)**: RNA와 단백질로 리보솜을 만드는 영역",
    "DNA는 단백질과 결합해 **염색체**라는 길고 가는 실이 된다",
    "핵막은 내막계의 일부 (ER와 연결)",
], size=17, gap=10)

s = D.slide("내막계: 막으로 연결된 물질 이동망", kicker="4.7 내막계")
D.box(s, 0.6, 2.0, 1.7, 1.2, "핵막", fill="palv", line="violet", size=15, bold=True)
D.box(s, 2.9, 2.0, 2.2, 1.2, "rough ER\n(단백질 합성·변형)", fill="sky", line="teal", size=13, bold=True)
D.box(s, 5.7, 2.0, 2.0, 1.2, "Golgi체\n(변형·분류)", fill="paleg", line="gold", size=13, bold=True)
D.box(s, 8.3, 1.5, 2.1, 0.9, "세포막\n(분비)", fill="palgr", line="green", size=13, bold=True)
D.box(s, 8.3, 3.0, 2.1, 0.9, "리소좀\n(분해)", fill="palr", line="red", size=13, bold=True)
D.line(s, 2.3, 2.6, 2.9, 2.6, color="gray", w=2.5, arrow=True)
D.line(s, 5.1, 2.6, 5.7, 2.6, color="gray", w=2.5, arrow=True); D.text(s, 4.9, 2.2, 1.0, 0.3, "소낭", size=10, color="gray", align="c")
D.line(s, 7.7, 2.4, 8.3, 1.95, color="gray", w=2.5, arrow=True); D.line(s, 7.7, 2.8, 8.3, 3.4, color="gray", w=2.5, arrow=True)
D.box(s, 2.9, 3.6, 2.2, 0.9, "smooth ER\n(지질·해독·Ca²⁺)", fill="sky", line="teal", size=12, bold=True)
D.table(s, 0.6, 4.8, 12.15, ["소기관", "구조", "기능"], [
    ["rough ER", "리보솜이 붙은 막 그물", "신호 서열 단백질이 내강으로 → 변형, 당단백질 형성"],
    ["smooth ER", "리보솜 없음", "작은 분자 해독, 지질 합성, 칼슘 저장"],
    ["Golgi체", "납작한 수조 더미 (cis → trans)", "추가 변형, 농축·포장·분류, 목적지 지정"]], widths=[1.9, 4.2, 6.05], size=12, rowh=0.5)

s = D.slide("분비 단백질의 경로", kicker="4.7 경로 통합")
steps = [("핵", "mRNA 전사", "palv", "violet"), ("rough ER", "번역 + 접힘\n당단백질화", "sky", "teal"), ("Golgi cis", "소낭으로 이동", "paleg", "gold"),
         ("Golgi trans", "분류·포장", "paleg", "gold"), ("분비 소낭", "세포막으로", "palgr", "green"), ("세포 밖", "exocytosis", "palo", "orange")]
for i, (a, b, f, l) in enumerate(steps):
    x = 0.5 + i * 2.1
    D.box(s, x, 2.0, 1.85, 1.0, a, fill=f, line=l, size=15, bold=True)
    D.text(s, x, 3.1, 1.85, 0.9, b, size=12, color="gray", align="c")
    if i < 5:
        D.line(s, x + 1.85, 2.5, x + 2.1, 2.5, color="red", w=3, arrow=True)
D.bullets(s, 0.6, 4.5, 12.1, 2.4, [
    "신호 서열이 있는 단백질만 rough ER 내강으로 들어간다 (세포기질에 남는 단백질과 갈림길)",
    "리소좀으로 갈 단백질도 같은 경로의 **Golgi체에서 분류**된다",
    "방향성: 한쪽 면(cis)으로 들어와 반대쪽 면(trans)으로 나간다",
], size=17, gap=9)

s = D.slide("리소좀: 분해의 장소", kicker="4.7 리소좀")
D.circle(s, 2.2, 2.9, 0.9, fill="palr", line="red", text="1차\n리소좀", size=13, bold=True)
D.circle(s, 4.8, 2.9, 0.9, fill="palgr", line="green", text="식포", size=14, bold=True)
D.line(s, 3.1, 2.9, 3.9, 2.9, color="gray", w=3, arrow=True, both=True)
D.line(s, 5.7, 2.9, 6.5, 2.9, color="red", w=3, arrow=True)
D.circle(s, 7.4, 2.9, 1.0, fill="palr", line="red", text="2차\n리소좀", size=13, bold=True)
D.text(s, 0.6, 4.2, 7.5, 0.4, "식세포작용으로 들어온 소낭 + 가수분해 효소 → 거대분자를 단량체로", size=13, color="gray")
D.bullets(s, 8.6, 1.6, 4.15, 5.3, [
    "Golgi체에서 형성, 가수분해 효소 포함",
    "**자가포식(autophagy)**: 세포 성분의 계획된 분해",
    "분해 이상 → **리소좀 저장 질환**",
    "식물은 리소좀이 없고 중심 액포가 대신한다",
], size=15, gap=9)
D.callout(s, 0.6, 4.9, 7.8, 1.9, "식세포 (phagocyte)", "물질을 섭취해 분해하는 세포. 면역에서 병원체를 처리하는 대식세포·호중구가 대표적이다.", size=14)

s = D.slide("미토콘드리아: ATP를 만드는 소기관", kicker="4.8 에너지 변환")
D.box(s, 0.8, 1.8, 5.2, 3.0, "", fill="palo", line="orange", shape="oval")
D.box(s, 1.2, 2.2, 4.4, 2.2, "", fill="paleg", line="gold", shape="oval")
D.poly(s, [(1.8, 2.8), (2.1, 3.6), (2.4, 2.8), (2.7, 3.6), (3.0, 2.8), (3.3, 3.6), (3.6, 2.8), (3.9, 3.6), (4.2, 2.8)], color="red", w=3)
D.text(s, 1.3, 4.9, 4.7, 0.4, "외막 · 내막(크리스테) · 기질(matrix)", size=12, color="gray", align="c")
D.bullets(s, 6.5, 1.6, 6.25, 4.5, [
    "연료 분자의 화학 에너지 → **ATP**",
    "이중막: 외막은 큰 구멍, 내막은 접혀 **크리스테**",
    "내막 안쪽 액체 공간 = **기질**",
    "자체 DNA, 세균 정도의 크기",
    "에너지를 많이 쓰는 세포(근육, 간)일수록 많다",
], size=16, gap=9)
D.callout(s, 0.6, 5.5, 5.5, 1.4, "접힌 내막의 이유", "ATP 합성 단백질이 붙을 표면적을 크게 넓힌다.", size=14)

s = D.slide("엽록체: 빛에너지 → 화학 에너지", kicker="4.8 색소체")
D.box(s, 0.8, 1.8, 5.4, 3.0, "", fill="palgr", line="green", shape="oval")
for k in range(3):
    for j in range(4):
        D.box(s, 1.9 + k * 1.3, 2.4 + j * 0.45, 1.0, 0.35, "", fill="green", line="navy", shape="rect")
D.text(s, 1.5, 4.9, 4.7, 0.4, "틸라코이드(쌓인 막) · 스트로마(액체)", size=12, color="gray", align="c")
D.bullets(s, 6.7, 1.6, 6.05, 3.3, [
    "**색소체**: 식물·조류, 다당류·색소 저장에 특화",
    "엽록체 = 엽록소가 있는 **광합성** 장소",
    "이중막 + 내부 막(**틸라코이드**)",
    "탄수화물은 **스트로마**에서 합성",
], size=16, gap=9)
D.callout(s, 0.6, 5.3, 12.15, 1.6, "내부공생의 단서", "미토콘드리아와 엽록체는 둘 다 이중막, 자체 DNA와 리보솜, 세균 정도의 크기를 가졌다 → 원시 진핵세포에 들어온 세균에서 유래했다는 **내부공생설**의 근거.", size=14)

s = D.slide("기타 막성 소기관", kicker="4.9 특수 기능")
items = [("퍼옥시좀", "독성 과산화물(H₂O₂)을 만들어 안전하게 분해", "red"), ("글리옥시좀", "식물 전용: 저장 지질 → 당 (발아 씨앗)", "orange"),
         ("액포", "저장 · 팽압으로 구조 지지 · 색소로 동물 유인 · 가수분해 효소", "green"), ("수축포", "담수 원생생물에서 과량의 물 배출", "teal")]
for i, (n, f, c) in enumerate(items):
    y = 1.6 + i * 1.3
    D.box(s, 0.6, y, 2.6, 1.05, n, fill=c, size=18, color="white", bold=True)
    D.box(s, 3.2, y, 9.55, 1.05, f, fill="lgray", size=16)

# ================================================================== 6. 신호
D.section("6", "세포 신호전달", "신호 · 수용체 · 전달 · 반응")

s = D.slide("신호에 대한 반응은 세 단계", kicker="4.10 신호전달 개관")
for i, (n, t, d) in enumerate([("1", "수용체와 신호 결합", "리간드가 수용체에 붙음"), ("2", "신호 전달 (transduction)", "세포 안의 연쇄 반응"), ("3", "세포의 반응", "이온 통로, 효소, 유전자 발현")]):
    x = 0.6 + i * 4.2
    D.circle(s, x + 0.5, 2.3, 0.45, fill="teal", text=n, size=22, color="white", bold=True)
    D.box(s, x + 1.1, 1.8, 2.9, 0.9, t, fill="sky", line="teal", size=15, bold=True)
    D.text(s, x + 0.2, 2.9, 3.8, 0.7, d, size=13, color="gray", align="c")
    if i < 2:
        D.line(s, x + 4.0, 2.25, x + 4.25, 2.25, color="red", w=3, arrow=True)
D.bullets(s, 0.6, 4.1, 12.1, 2.9, [
    "**리간드**: 수용체 단백질에 결합하는 화학 신호. 해당 **수용체가 있는 세포만** 표적이 된다",
    "연쇄 반응은 대개 다른자리입체성 효소가 진행 → 단계마다 **증폭**",
    "신호 분자 하나가 수십~수천 분자를 활성화 → 극히 낮은 농도로도 강한 반응",
    "경로의 마지막 = 세포 반응을 일으키는 단백질의 활성",
], size=16, gap=8)

s = D.slide("신호는 얼마나 멀리 가는가", kicker="4.10 신호 도달 거리")
rows = [("인접분비", "juxtacrine", "직접 접촉한 세포"), ("국소분비", "paracrine", "확산으로 근처 세포"), ("자가분비", "autocrine", "분비한 자기 자신"), ("내분비", "endocrine", "혈액을 타고 먼 표적세포 = 호르몬")]
for i, (n, e, d) in enumerate(rows):
    y = 1.6 + i * 1.1
    D.box(s, 0.6, y, 2.2, 0.85, n, fill="teal", size=17, color="white", bold=True)
    D.text(s, 2.9, y + 0.1, 2.0, 0.6, e, size=13, color="gray", anchor="m")
    D.box(s, 4.9, y, 3.7, 0.85, d, fill="lgray", size=14)
    D.circle(s, 9.2, y + 0.42, 0.22, fill="orange")
    far = [0.7, 1.2, 0.0, 2.8][i]
    if far:
        D.line(s, 9.45, y + 0.42, 9.45 + far, y + 0.42, color="red", w=2.5, arrow=True)
        D.circle(s, 9.7 + far, y + 0.42, 0.22, fill="sky", line="teal")
    else:
        D.poly(s, [(9.0, y + 0.2), (8.8, y - 0.1), (9.4, y - 0.1), (9.3, y + 0.2)], color="red", w=2.5)
D.text(s, 0.6, 6.1, 12.1, 0.9, "다세포 동물에서 호르몬은 특정 조직의 특별한 세포가 만든다 = 내분비 신호전달", size=15, color="navy", bold=True)

s = D.slide("수용체의 위치는 리간드의 성질이 정한다", kicker="4.11 수용체")
D.box(s, 0.6, 3.2, 6.0, 0.55, "", fill="paleg", line="gold", shape="rect")
D.box(s, 1.3, 2.8, 1.0, 1.3, "막\n수용체", fill="palv", line="violet", size=12, bold=True)
D.circle(s, 1.8, 2.0, 0.22, fill="orange", text="큰", size=10, color="white", bold=True)
D.line(s, 1.8, 2.25, 1.8, 2.75, color="red", w=2.5, arrow=True)
D.circle(s, 4.0, 2.0, 0.15, fill="gold")
D.line(s, 4.0, 2.2, 4.0, 4.4, color="gold", w=2.5, arrow=True)
D.circle(s, 4.0, 4.7, 0.4, fill="palv", line="violet", text="수용체", size=10, bold=True)
D.text(s, 0.6, 5.3, 6.0, 0.5, "큰/극성 리간드: 이중층을 통과 못함 → 막 수용체\n작은/비극성 리간드: 확산 → 세포내 수용체", size=12, color="gray")
D.table(s, 7.0, 1.6, 5.75, ["막 수용체", "작동"], [
    ["리간드 개폐형 이온 채널", "채널이 열려 이온 이동 (아세틸콜린 수용체 Na⁺)"],
    ["G 단백질 연계 수용체", "G 단백질의 GDP → GTP, 효과기 활성화"],
    ["단백질 인산화효소 수용체", "세포질 촉매 영역 활성화 (인슐린 수용체, 티로신 인산화)"]], widths=[2.4, 3.35], size=11, rowh=0.8)
D.callout(s, 7.0, 5.6, 5.75, 1.4, "예외: 단계가 없는 경로", "스테로이드 호르몬(에스트라디올)은 수용체에 결합해 샤페론이 떨어지고, 수용체가 직접 반응을 일으킨다.", size=13)

s = D.slide("G 단백질 연계 수용체(GPCR)의 작동", kicker="4.11 GPCR")
D.box(s, 0.6, 3.5, 6.2, 0.5, "", fill="paleg", line="gold", shape="rect")
D.box(s, 1.2, 2.9, 1.2, 1.7, "GPCR", fill="palv", line="violet", size=14, bold=True)
D.circle(s, 1.8, 2.2, 0.2, fill="orange")
D.box(s, 3.3, 4.2, 1.6, 0.7, "G 단백질\n(α–GDP)", fill="sky", line="teal", size=12, bold=True)
D.line(s, 2.2, 4.3, 3.3, 4.5, color="gray", w=2)
D.box(s, 5.2, 4.2, 1.6, 0.7, "효과기\n단백질", fill="palgr", line="green", size=12, bold=True)
D.line(s, 4.9, 4.55, 5.2, 4.55, color="red", w=2.5, arrow=True)
D.text(s, 0.6, 5.2, 6.2, 0.9, "①리간드 결합 → ②GPCR 모양 변화 → ③α의 GDP → GTP 교환 → ④효과기 활성화", size=12, color="gray")
D.bullets(s, 7.2, 1.6, 5.55, 5.3, [
    "G 단백질: GDP 또는 GTP와 결합하는 막 단백질",
    "활성화 = **GDP가 에너지 풍부한 GTP로 교환**",
    "활성화된 G 단백질이 효과기를 켜 신호 **증폭**",
    "스스로 GTP를 가수분해(GTPase)하면 불활성화 → 신호 종결의 장치",
], size=16, gap=10)

s = D.slide("신호 연쇄반응과 2차 전달자", kicker="4.12 신호 전달 경로")
for i, t in enumerate(["신호 (1차 전달자)", "수용체", "G 단백질", "효소 1", "2차 전달자", "효소 2", "반응"]):
    x = 0.4 + i * 1.8
    c = "gold" if i == 4 else "teal"
    D.box(s, x, 1.8, 1.6, 0.9, t, fill="paleg" if i == 4 else "sky", line=c, size=12, bold=True)
    if i < 6:
        D.line(s, x + 1.6, 2.25, x + 1.8, 2.25, color="red", w=2.5, arrow=True)
D.text(s, 0.4, 2.8, 12.5, 0.4, "각 효소 단계에서 활성화되는 분자 수가 늘어남 → 증폭", size=13, color="gray", align="c")
D.table(s, 0.6, 3.5, 12.15, ["2차 전달자", "성질", "비고"], [
    ["cAMP, IP₃, Ca²⁺", "친수성", "세포기질에서 표적 효소에 비공유 결합"], ["DAG, PIP₃", "소수성", "막 안에 머무는 분자"], ["일산화질소(NO)", "기체", "확산으로 퍼지고 사라짐"]], widths=[3.2, 2.3, 6.65], size=13, rowh=0.5)
D.text(s, 0.6, 6.0, 12.15, 1.0, "kinase는 표적에 인산기를 붙여 모양을 바꾸고 기능을 켜거나 끈다 — MAPK 경로: RAS(G 단백질) → MAP3K → MAP2K → MAPK 순으로 인산화", size=15, color="navy", bold=True)

s = D.slide("에피네프린 경로: 싸움-도피 반응", kicker="4.12 사례")
steps = [("에피네프린", "palo"), ("GPCR", "palv"), ("G 단백질", "sky"), ("adenylyl cyclase", "paleg"), ("cAMP", "paleg"), ("인산화효소", "palgr"), ("글리코겐 분해 효소 활성화", "palgr"), ("포도당 방출", "palo")]
for i, (t, f) in enumerate(steps):
    col, row = i % 4, i // 4
    x, y = 0.6 + col * 3.1, 1.7 + row * 1.5
    D.box(s, x, y, 2.7, 0.95, t, fill=f, line="gray", size=14, bold=True)
    if col < 3:
        D.line(s, x + 2.7, y + 0.47, x + 3.1, y + 0.47, color="red", w=3, arrow=True)
D.line(s, 11.7, 2.65, 11.7, 3.1, color="red", w=3, arrow=False)
D.line(s, 11.7, 3.1, 1.9, 3.1, color="red", w=3, arrow=False)
D.line(s, 1.9, 3.1, 1.9, 3.2, color="red", w=3, arrow=True)
D.bullets(s, 0.6, 4.9, 12.1, 2.1, [
    "ATP → cAMP 전환이 한 번 일어날 때마다 신호가 증폭 — 한 분자의 에피네프린이 수천 분자의 포도당으로",
    "같은 신호라도 **세포의 수용체와 하류 단백질**에 따라 반응이 다름: 심근에서는 에너지 공급, 소화관 평활근에서는 이완",
], size=16, gap=8)

s = D.slide("신호의 종결과 통합", kicker="4.13 종결과 통합")
D.text(s, 0.6, 1.5, 6.0, 0.4, "종결: 세포를 원래 상태로", size=17, color="navy", bold=True)
D.bullets(s, 0.6, 2.0, 6.0, 4.9, [
    "**수용체 재순환**",
    "**G 단백질 GTPase**: GTP → GDP로 불활성화",
    "**phosphodiesterase**: cAMP → AMP, cAMP 의존 효소 활성화 종결",
    "신호 분자 소실: NO는 확산으로 사라짐",
], size=15, gap=9)
D.text(s, 7.0, 1.5, 5.75, 0.4, "통합: 혈당 조절 예", size=17, color="navy", bold=True)
D.box(s, 7.2, 2.2, 2.4, 0.7, "에피네프린·글루카곤", fill="palo", line="orange", size=12, bold=True)
D.box(s, 10.4, 2.2, 2.2, 0.7, "인슐린", fill="sky", line="teal", size=13, bold=True)
D.box(s, 8.2, 3.9, 3.4, 0.9, "cAMP ↑ → 글리코겐 분해\n혈당 상승", fill="paleg", line="gold", size=13, bold=True)
D.line(s, 8.4, 2.9, 9.2, 3.9, color="orange", w=3, arrow=True)
D.line(s, 11.5, 2.9, 10.6, 3.9, color="red", w=3, arrow=True, dash=True)
D.text(s, 10.8, 3.3, 2.3, 0.5, "phosphodiesterase ↑\ncAMP ↓ (억제)", size=11, color="red", bold=True)
D.text(s, 7.0, 5.1, 5.75, 1.8, "서로 다른 경로가 같은 목표(혈당)를 겨냥하면서 서로 방해 → 복수 신호의 합친 효과는 예측이 쉽지 않다.", size=14, color="gray")

# ------------------------------------------------------------------ 요약
s = D.slide("세포 구조는 문제의 답이다", kicker="정리")
D.table(s, 0.6, 1.5, 12.15, ["문제", "해결"], [
    ["부피에 비해 표면적이 모자란다", "작은 세포, 접힌 표면, 막 소기관"],
    ["서로 맞지 않는 반응이 섞인다", "막으로 구획 (진핵) · 단백질 껍질 (원핵)"],
    ["이온·극성 분자가 이중층을 못 지난다", "채널, 운반체, 펌프"],
    ["거대분자는 막을 못 지난다", "소낭 수송 (exocytosis, endocytosis)"],
    ["세포 사이를 연결·소통해야 한다", "세포연접, 신호전달"],
    ["에너지를 만들고 써야 한다", "미토콘드리아, 엽록체, ATP 펌프"]], widths=[5.2, 6.95], size=15, rowh=0.7)

D.slide("핵심 정리", [
    "세포설: 세포는 기본 단위·모든 생물의 구성 요소·기존 세포에서만 생긴다. **표면적/부피 비**가 크기를 제한",
    "막: 지질 이중층 + 단백질 + 당. 유동성은 **불포화도, 사슬 길이, 온도, 콜레스테롤**이 결정",
    "수송: 단순확산·삼투·촉진확산(에너지 불필요) / **1차·2차 능동수송**(에너지 필요) / 소낭 수송",
    "세포골격: 액틴(미세섬유), 중간섬유, 튜불린(미세소관). 세포벽·세포외기질·**4종 연접**",
    "소기관: 핵, **ER–Golgi–리소좀** 경로, 미토콘드리아와 엽록체(내부공생), 퍼옥시좀, 액포",
    "신호전달: 결합 → 전달(증폭, **2차 전달자**) → 반응. 종결과 통합까지가 한 세트",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L03.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
