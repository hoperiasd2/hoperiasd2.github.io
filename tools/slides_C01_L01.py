#!/usr/bin/env python3
"""C01-L01 슬라이드: 생명의 원리, 생명의 화학과 물의 중요성 (교재 1~2장 범위).
강의록 notes/C01-L01.md 와 같은 내용. 도식은 모두 직접 그린 도형이다."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck, bohr, C  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L01", "일반생물학")

# ---------------------------------------------------------------- 표지
D.cover("일반생물학 · 제1강", "생명의 원리,\n생명의 화학과 물의 중요성",
        "생명의 역사와 진화 · 원자와 결합 · 에너지 · 물과 pH · 작용기", "Principles of Life 1~2장 범위")

s = D.slide("학습 목표", [
    "지구 생명의 역사(광합성, 산소, 내부공생, 다세포성)와 **3영역 계통수**를 서술하고 생명의 단일 기원을 설명한다",
    "생명의 **조직 수준**, **유전체**(DNA–유전자–단백질), **자연선택과 적응**, 가설 검증 방식의 실험 설계를 설명한다",
    "원자 구조와 전기음성도로 **공유·이온·수소결합과 van der Waals 힘**을 구분하고 세기를 비교한다",
    "열역학 제1·2법칙, **자유 에너지(ΔG)**, 활성화 에너지로 반응의 방향과 속도를 구분한다",
    "물의 극성과 수소결합에서 **물의 성질**을 도출하고, **pH와 완충계**를 설명한다",
    "주요 **작용기**, 이성질체, 탈수 축합과 가수분해를 구분한다",
], kicker="OBJECTIVES", size=21)

# ================================================================ PART 1
D.section("1", "생명의 원리", "공통성 · 역사 · 계통 · 유전체 · 진화")

# ---- 공통 특성
s = D.slide("생물은 구조·기능·에너지 흐름에서 공통점을 공유한다", kicker="1.1 생명의 단일 기원")
items = [
    ("① 같은 화학 구성 요소", "탄수화물 · 지질 · 단백질 · 핵산"),
    ("② 막으로 둘러싸인 세포", "모든 생물의 기본 단위"),
    ("③ 복잡한 구조 사이의 상호작용", "구성 요소가 함께 작동"),
    ("④ 거의 보편적인 유전암호", "세균과 사람이 같은 코돈 해석"),
    ("⑤ 분자 변환과 에너지 획득", "대사: 환경 → 새 생체 분자 · ATP"),
    ("⑥ 같은 방식의 유전정보 복제", "DNA 복제로 다음 세대에 전달"),
    ("⑦ 유전자 서열의 구조적 유사성", "종 사이에서 보존"),
    ("⑧ 점진적 변화를 통한 진화", "돌연변이와 선택"),
]
for i, (a, b) in enumerate(items):
    col, row = i % 2, i // 2
    x, y = 0.6 + col * 6.15, 1.55 + row * 1.05
    D.box(s, x, y, 5.95, 0.95, "", fill="sky" if (i % 2 == 0) else "lgray", line=None)
    D.text(s, x + 0.15, y + 0.05, 5.6, 0.4, a, size=17, color="navy", bold=True)
    D.text(s, x + 0.15, y + 0.47, 5.6, 0.4, b, size=15, color="gray")
D.callout(s, 0.6, 5.85, 12.15, 1.05, "단일 기원의 의미",
          "이 공통성은 모든 생물이 하나의 공동 조상에서 갈라져 나왔다는 증거이다. 어느 한 항목만으로는 생명을 정의하지 못한다 (불꽃: 에너지 변환·성장은 하지만 정보 복제 없음 / 바이러스: 정보는 있지만 독립 대사 없음).", size=14)

# ---- 타임라인
s = D.slide("생명의 역사에서 주요 단계는 물리·화학 과정과 양립한다", kicker="1.1 생명의 역사 · 지구 45억 년")
x0, x1, yb = 0.9, 12.0, 4.0
D.box(s, x0, yb - 0.12, x1 - x0, 0.24, "", fill="mid", shape="rect")
def px(ga):  # 억 년 전 → x
    return x0 + (45.4 - ga) / 45.4 * (x1 - x0)
ev = [(45.4, "지구 형성", 0, "navy"), (38, "생명 흔적\n(35~38억)", 1, "teal"), (27, "광합성\n(남세균)", 0, "green"),
      (24, "산소 축적", 1, "orange"), (20, "진핵생물", 0, "violet"), (10, "다세포 생물", 1, "red"),
      (5.4, "캄브리아기\n동물 폭발", 2, "gold"), (4.7, "육상 식물", 3, "green"), (2.5, "공룡·포유류", 0, "orange"),
      (0.3, "Homo\nsapiens", 1, "navy")]
for ga, lab, up, c in ev:
    x = px(ga)
    D.circle(s, x, yb, 0.11, fill=c)
    if up in (0, 2):
        h = 0.75 if up == 0 else 1.55
        D.line(s, x, yb - 0.1, x, yb - h, color=c, w=1.5)
        D.text(s, x - 0.75, yb - h - 0.7, 1.5, 0.7, lab, size=12, color=c, bold=True, align="c", anchor="b")
    else:
        h = 0.75 if up == 1 else 1.5
        D.line(s, x, yb + 0.1, x, yb + h, color=c, w=1.5)
        D.text(s, x - 0.75, yb + h, 1.5, 0.7, lab, size=12, color=c, bold=True, align="c")
D.text(s, x0 - 0.1, yb + 0.25, 1.8, 0.3, "45.4억 년 전", size=11, color="gray")
D.text(s, x1 - 1.2, yb + 0.25, 1.4, 0.3, "현재", size=11, color="gray", align="r")
D.bullets(s, 0.6, 6.0, 12.1, 1.0, [
    "지구 역사의 대부분(약 20억 년)은 **단세포 원핵생물**의 시간이었고, 동물·식물의 다양화는 마지막 10~15%에 집중된다",
    "초기 지구 모방 실험(Miller–Urey)은 단순 기체에서 아미노산 등 유기 분자가 생길 수 있음을 보였다. 결정적 단계는 **핵산**의 출현",
], size=15, gap=3)

# ---- 달력
s = D.slide("지구의 역사를 30일 달력으로 바꾸어 보면", kicker="1.1 생명 달력 (하루 ≈ 1.5억 년)")
evd = {5: ("생명의 기원", "teal"), 13: ("광합성", "green"), 20: ("진핵생물", "violet"), 24: ("다세포 생물", "red"),
       27: ("큰 동물 화석", "gold"), 28: ("육상 식물·동물", "green"), 29: ("석탄 숲\n곤충·공룡", "orange"),
       30: ("꽃식물·포유류\n마지막 몇 분: 사람", "navy")}
for d in range(1, 31):
    col, row = (d - 1) % 6, (d - 1) // 6
    x, y = 0.6 + col * 1.25, 1.6 + row * 1.05
    lab, c = evd.get(d, ("", None))
    D.box(s, x, y, 1.2, 1.0, "", fill=("lgray" if not c else "paleg"), line=("mid" if not c else c), shape="rect")
    D.text(s, x + 0.03, y + 0.01, 0.5, 0.3, str(d), size=11, color="gray", bold=True)
    if lab:
        D.text(s, x + 0.03, y + 0.27, 1.14, 0.72, lab, size=11, color=c, bold=True, align="c")
D.callout(s, 8.4, 1.6, 4.35, 2.45, "달력이 말해 주는 것",
          "• 1~12일: 단세포 원핵생물만 존재\n• 13일: 광합성 → 산소\n• 20일 이후: 진핵생물이 등장\n• 마지막 이틀에 동물과 식물의 다양화\n• 기록된 인간 역사 = 마지막 몇 초", size=14)
D.callout(s, 8.4, 4.25, 4.35, 2.55, "읽는 법", "1일 = 약 1.5억 년, 한 달 = 약 45억 년.\n표시 날짜는 대략의 값이다. 정확한 연대는 연구에 따라 수정된다 (예: 현생 인류 ≈ 30만 년 전).", fill="sky", edge="teal", size=14)

# ---- 원핵생물 / 광합성
s = D.slide("세포 구조와 광합성: 생명이 지구를 바꾸었다", kicker="1.1 원핵생물 · 광합성 · 산소")
D.bullets(s, 0.6, 1.55, 6.5, 5.3, [
    "생체 분자가 **지질 막**에 둘러싸여 최초의 **세포**가 형성 (지방산이 막 형성의 핵심)",
    "약 20억 년 동안 모든 생물은 **원핵생물** (단세포, 핵 없음)",
    "초기 원핵생물은 바다에만 한정 — 바닷물이 **자외선** 차단. 대기 O₂ 거의 없음, 오존(O₃)층 없음",
    "**광합성**(약 27억 년 전): 태양에너지 → 생물 분자 에너지. 초기 광합성 세포는 **남세균**과 비슷",
    "**산소는 광합성의 부산물** → 오존층 형성 → 자외선 감소 → 생물의 육지 이주",
    "산소를 견디는 생물은 **호기성 대사** 진화 (혐기성보다 효율적)",
], size=17, gap=8)
D.text(s, 7.5, 1.55, 5.2, 0.4, "포도당 1분자에서 얻는 ATP (근삿값)", size=16, color="navy", bold=True)
D.box(s, 7.5, 2.2, 0.55, 0.45, "", fill="orange", shape="rect")
D.text(s, 8.15, 2.2, 3.8, 0.45, "혐기성 대사: 약 2 ATP", size=14, anchor="m")
D.box(s, 7.5, 3.0, 4.8, 0.45, "", fill="green", shape="rect")
D.text(s, 7.5, 3.0, 4.8, 0.45, "호기성 대사: 약 30 ATP", size=14, color="white", bold=True, anchor="m", align="c")
D.callout(s, 7.5, 3.95, 5.25, 2.8, "스트로마톨라이트",
          "남세균 군체가 퇴적물과 만든 층상 구조.\n고대 화석 기록으로 확인되며, 호주 서부 해안 등에는 지금도 살아 있는 것이 있다.\n광합성 생물이 대기를 바꾼 가장 오래된 기록이다.", fill="palgr", edge="green", size=14)

# ---- 내부공생
s = D.slide("진핵세포는 내부공생을 통해 생겼다", kicker="1.1 내부공생설")
D.box(s, 0.7, 2.1, 3.0, 2.6, "숙주 세포\n(핵·내부 막 구획)", fill="sky", line="teal", size=16, bold=True)
D.circle(s, 1.4, 4.2, 0.4, fill="orange", text="호기성\n세균", size=10, color="white", bold=True)
D.circle(s, 2.95, 4.2, 0.4, fill="green", text="남세균", size=11, color="white", bold=True)
D.line(s, 3.8, 3.4, 5.1, 3.4, color="gray", w=3, arrow=True)
D.box(s, 5.2, 2.1, 3.3, 2.6, "진핵세포\n(핵 · 미토콘드리아\n엽록체)", fill="paleg", line="gold", size=16, bold=True)
D.circle(s, 6.1, 4.1, 0.4, fill="orange", text="미토", size=11, color="white", bold=True)
D.circle(s, 7.6, 4.1, 0.4, fill="green", text="엽록체", size=11, color="white", bold=True)
D.text(s, 0.6, 1.5, 4, 0.4, "삼켜진 원핵생물이 소기관으로", size=14, color="gray")
D.text(s, 0.6, 4.95, 8, 0.5, "미토콘드리아 ← 호기성 α-프로테오박테리아   |   엽록체 ← 광합성 남세균", size=15, color="navy", bold=True)
D.callout(s, 8.9, 1.6, 3.85, 3.5, "증거",
          "• 이중막\n• 자체 환형 DNA\n• 세균형 리보솜\n• 이분법과 비슷한 분열\n• 유전자 서열 분석에서 각각 α-프로테오박테리아·남세균 계통에 묶임", fill="palv", edge="violet", size=14)
D.bullets(s, 0.6, 5.55, 12.1, 1.4, [
    "**진핵생물**: 핵과 막으로 둘러싸인 **세포소기관**을 가진 생물. 핵은 유전정보를 포함",
    "**다세포성**: 일부 진핵 세포가 분열 뒤에도 붙어 있게 됨 → 세포가 기능을 나누는 **세포 특수화** → 조직·기관의 분업",
], size=15, gap=3)

# ---- 계통수
s = D.slide("진화의 계통수와 3영역", kicker="1.1 계통수 · 영역")
def L(x1, y1, x2, y2, c="navy", w=3):
    D.line(s, x1, y1, x2, y2, color=c, w=w)
D.text(s, 0.55, 3.6, 0.9, 0.4, "공동 조상", size=12, color="gray")
L(1.5, 3.8, 2.5, 3.8)
L(2.5, 2.6, 2.5, 5.0)
L(2.5, 2.6, 7.6, 2.6, "orange")           # bacteria
L(2.5, 5.0, 3.5, 5.0, "violet")
L(3.5, 4.2, 3.5, 5.8, "violet")
L(3.5, 4.2, 7.6, 4.2, "violet")            # archaea
L(3.5, 5.8, 5.0, 5.8, "teal")              # to eukarya
L(5.0, 5.0, 5.0, 6.6, "teal")
fx = [("식물", 7.6, 5.0), ("원생생물", 7.6, 5.45), ("균류", 7.6, 5.9), ("동물", 7.6, 6.35)]
for n, x, y in fx:
    L(5.0, y, x, y, "teal")
L(5.0, 5.0, 5.0, 6.35, "teal")
for n, x, y in fx:
    D.text(s, x + 0.1, y - 0.18, 1.6, 0.36, n, size=14, color="teal", bold=True)
D.text(s, 7.7, 2.42, 1.7, 0.36, "세균 (Bacteria)", size=14, color="orange", bold=True)
D.text(s, 7.7, 4.02, 1.9, 0.36, "고세균 (Archaea)", size=14, color="violet", bold=True)
D.text(s, 5.0, 4.5, 3.0, 0.36, "진핵생물 (Eukarya)", size=14, color="teal", bold=True)
D.line(s, 5.0, 2.62, 5.0, 4.95, color="orange", w=2, arrow=True, dash=True)
D.text(s, 3.3, 3.2, 1.65, 0.8, "내부공생\n미토콘드리아·엽록체", size=11, color="orange", bold=True)
D.callout(s, 9.8, 1.6, 2.95, 5.2, "읽는 법",
          "• 가지 갈림 = 공통 조상\n• 가장 이른 분기: **세균 / 고세균**\n• 진핵생물은 고세균 가계에서 나오고, 세균 유래 소기관이 더해짐\n• **원생생물**은 한 계통군이 아니라 여러 계통의 미생물 진핵생물", fill="sky", edge="teal", size=13)
D.bullets(s, 0.6, 2.0, 2.0, 0.1, [], size=1)

# ---- 이명법, 종 수
s = D.slide("학명(이명법)과 알려진 종의 수", kicker="1.1 분류")
D.box(s, 0.6, 1.6, 5.8, 1.3, "*Homo sapiens*".replace("*", ""), fill="navy", size=34, color="white", bold=True)
D.text(s, 0.6, 3.0, 5.8, 0.45, "속명(genus, 대문자)  +  종소명(species, 소문자) · 이탤릭", size=14, color="gray", align="c")
D.bullets(s, 0.6, 3.6, 5.9, 3.3, [
    "Linnaeus가 체계화한 **이명법**",
    "Escherichia coli (대장균), Drosophila melanogaster (초파리) 등",
    "종의 유연관계는 **유전체 비교**로 결정 → 계통수",
    "돌연변이는 유전체 복제 때 도입되고, 일부는 구조·기능 변화를 일으켜 새 종의 탄생으로 이어진다",
], size=16, gap=6)
D.table(s, 6.8, 1.6, 5.95, ["분류군", "알려진 종", "추정 전체"], [
    ["세균", "약 1만", "수백만"], ["고세균", "약 300", "1,000~100만"], ["식물", "약 27만", "40~50만"],
    ["원생생물", "약 8만", "50~100만"], ["동물", "약 130만", "1,000만~1억"], ["균류", "약 10만", "100~200만"],
], widths=[1.4, 1.5, 2.0], size=15, rowh=0.5)
D.text(s, 6.8, 5.2, 5.95, 1.6, "추정치는 연구마다 크게 다르므로 자릿수만 참고한다. 식물은 거의 다 기재되었지만 세균·고세균은 대부분 미기재 — 배양되지 않는 미생물이 많기 때문이며, 환경 시료 DNA를 직접 해독하는 **메타게놈** 연구가 이를 메우고 있다.", size=14, color="gray")

# ---- 모델 생물
s = D.slide("생명의 통일성 덕분에 발견은 일반화된다 — 모델 생물", kicker="1.1 모델 생물")
D.table(s, 0.6, 1.6, 12.15, ["모델 생물", "주요 연구 분야"], [
    ["대장균 *E. coli*".replace("*", ""), "유전자 발현, DNA 복제, 대사의 기본 원리"],
    ["효모 *S. cerevisiae*".replace("*", ""), "진핵세포의 세포주기, 단백질 수송"],
    ["녹조류 클로렐라", "광합성 반응 경로"],
    ["애기장대 *Arabidopsis*".replace("*", ""), "식물의 발생·꽃 형성을 조절하는 유전자"],
    ["성게 · 개구리 · 닭 · 선충 · 초파리", "동물 발생. Hox 유전자 같은 발생 유전자가 동물 사이에서 보존"],
    ["생쥐 · 제브라피시", "포유류·척추동물 질환 모델"],
], widths=[3.6, 8.5], size=16, rowh=0.6)
D.text(s, 0.6, 6.0, 12.15, 0.9, "모델 생물의 조건: 세대가 짧고, 키우기 쉽고, 유전체가 해독되어 있으며, 유전적 조작 도구가 갖춰져 있다. 모든 생물이 공동 조상과 유전암호를 공유하므로 한 종에서 얻은 지식을 다른 종으로 일반화할 수 있다.", size=15, color="gray")

# ---- 조직 수준
s = D.slide("생명은 조직화와 에너지에 의존한다 — 분자에서 생물권까지", kicker="1.2 조직 수준")
lv = ["원자", "분자", "세포소기관", "세포", "조직", "기관", "기관계", "개체"]
lv2 = ["개체군", "군집", "경관", "생태계", "생물권"]
ex1 = ["C, H, O, N", "물, DNA, 단백질", "핵, 미토콘드리아", "신경세포", "신경 조직", "뇌", "신경계", "개구리"]
for i, (a, b) in enumerate(zip(lv, ex1)):
    x = 0.6 + i * 1.52
    D.box(s, x, 1.6 + (7 - i) * 0.0, 1.42, 0.9, a, fill="sky", line="teal", size=15, bold=True)
    D.text(s, x - 0.03, 2.55, 1.5, 0.7, b, size=11, color="gray", align="c")
    if i < len(lv) - 1:
        D.line(s, x + 1.42, 2.05, x + 1.52, 2.05, color="teal", w=2, arrow=True)
D.text(s, 0.6, 3.3, 12, 0.35, "↓ 개체 위의 수준 (생태학)", size=13, color="teal", bold=True)
ex2 = ["한 종의 무리", "여러 종의 개체군", "군집이 상호작용하는 땅", "군집 + 물리 환경", "지구의 모든 생태계"]
for i, (a, b) in enumerate(zip(lv2, ex2)):
    x = 0.6 + i * 2.45
    D.box(s, x, 3.75, 2.3, 0.9, a, fill="palgr", line="green", size=16, bold=True)
    D.text(s, x, 4.7, 2.3, 0.6, b, size=12, color="gray", align="c")
D.callout(s, 0.6, 5.4, 12.15, 1.5, "창발적 성질 (emergent property)",
          "각 수준에서는 아래 수준의 구성 요소만으로는 예측되지 않는 성질이 나타난다. 단백질의 촉매 활성은 아미노산 하나로는 설명되지 않고 폴딩된 입체 구조가 있어야 하며, 세포의 대사·복제는 막·효소·유전물질이 함께 있어야 성립한다.", size=14)

# ---- 유전체
s = D.slide("유전체는 생물 구조를 지배하는 단백질을 암호화한다", kicker="1.3 유전체")
D.box(s, 0.6, 1.8, 2.6, 1.0, "DNA\n뉴클레오타이드 A·T·G·C", fill="sky", line="teal", size=14, bold=True)
D.box(s, 3.7, 1.8, 2.6, 1.0, "유전자 (gene)\n단백질 정보를 담은 DNA 절편", fill="paleg", line="gold", size=14, bold=True)
D.box(s, 6.8, 1.8, 2.3, 1.0, "RNA", fill="palv", line="violet", size=16, bold=True)
D.box(s, 9.6, 1.8, 3.15, 1.0, "단백질\n구조와 기능을 담당", fill="palgr", line="green", size=14, bold=True)
for x1, x2, t in [(3.2, 3.7, ""), (6.3, 6.8, "전사"), (9.1, 9.6, "번역")]:
    D.line(s, x1, 2.3, x2, 2.3, color="gray", w=3, arrow=True)
D.text(s, 6.2, 1.45, 1.0, 0.3, "전사", size=12, color="gray", align="c")
D.text(s, 9.0, 1.45, 1.0, 0.3, "번역", size=12, color="gray", align="c")
D.bullets(s, 0.6, 3.2, 12.1, 3.6, [
    "**핵산**: 네 가지 **뉴클레오타이드**가 이어진 긴 서열. 생물은 DNA의 서열로 단백질을 만든다",
    "DNA는 두 가닥 이중 나선. 염기쌍 **A–T**(수소결합 2개), **G–C**(수소결합 3개)가 가닥을 묶는다",
    "한 유전자의 서열은 특정 단백질의 **아미노산 서열** 정보를 담고 있어, 돌연변이로 서열이 바뀌면 단백질도 바뀔 수 있다",
    "인간 유전체: 약 30억 염기쌍, 단백질 암호화 유전자는 약 **2만 개** (유전체의 약 1.5%). 나머지는 발현 조절과 염색체 구조에 관여",
], size=19, gap=10)

# ---- 유전체 해독 연표
s = D.slide("유전체 해독은 생물학의 모든 관점에 통찰을 준다", kicker="1.3 유전체 해독의 역사")
yb = 3.2
D.line(s, 0.9, yb, 12.3, yb, color="navy", w=4)
for i, (yr, lab) in enumerate([("1976", "최초의 완전한\n유전체 서열\n(바이러스 MS2)"), ("1977", "DNA 유전체\nφX174\n(Sanger)"), ("1995", "최초의 세균\n유전체 해독\n(*H. influenzae*)".replace("*", "")),
                               ("2003", "인간 유전체\n해독 완성"), ("2022", "빈틈 없는\n인간 유전체")]):
    x = 1.4 + i * 2.6
    D.circle(s, x, yb, 0.14, fill="gold", line="navy")
    D.text(s, x - 1.1, yb - 0.75, 2.2, 0.4, yr, size=20, color="navy", bold=True, align="c")
    D.text(s, x - 1.2, yb + 0.25, 2.4, 1.1, lab, size=13, color="ink", align="c")
D.bullets(s, 0.6, 4.9, 12.1, 2.0, [
    "유전체 서열은 물리적 구조에서 **유전병**과 **진화적 유연관계**에 이르는 모든 것의 유전적 토대를 연구하는 데 쓰인다",
    "방대한 서열 정보가 **생물정보학**(bioinformatics)을 낳았다: 서열의 저장·비교·분석을 컴퓨터와 통계로 처리",
], size=19, gap=8)

# ---- 자연선택
s = D.slide("진화와 자연선택", kicker="1.4 진화는 통일성과 다양성을 설명한다")
D.text(s, 0.6, 1.5, 12.1, 0.5, "진화 = 시간에 따른 생물 집단의 **유전적 구성의 변화** (개체의 변화가 아님)", size=18, color="navy")
steps = [("변이", "집단의 개체마다\n형질이 다르다"), ("유전", "일부 변이는\n자손에게 전해진다"), ("경쟁", "환경이 감당하는 수보다\n많은 자손이 태어난다"),
         ("선택", "환경에 잘 맞는 개체가\n더 많이 번식한다")]
for i, (a, b) in enumerate(steps):
    x = 0.6 + i * 3.05
    D.box(s, x, 2.3, 2.85, 0.6, a, fill=["teal", "violet", "orange", "green"][i], size=18, color="white", bold=True)
    D.box(s, x, 2.9, 2.85, 1.05, b, fill="lgray", size=14)
    if i < 3:
        D.line(s, x + 2.85, 2.6, x + 3.05, 2.6, color="gray", w=3, arrow=True)
D.text(s, 0.6, 4.15, 12.1, 0.4, "→ 유리한 형질이 집단에 퍼지고 **적응**(adaptation)이 쌓인다", size=17, color="navy", bold=True, align="c")
D.bullets(s, 0.6, 4.75, 12.1, 2.2, [
    "Darwin(1859): 인위선택(비둘기 교배 등)에서 출발해 같은 선택이 자연에서도 일어난다고 추론",
    "자연선택은 변이를 **만들지 않고** 이미 있는 변이를 **골라낸다**. 변이의 원천 = 돌연변이와 유전자 재조합",
    "**적응**: 환경에서 생존·번식의 기회를 높이는 구조적, 생리적, 행동적 형질",
], size=18, gap=8)

# ---- 적응 / 설명의 두 수준
s = D.slide("적응의 예와 적응을 설명하는 두 층위", kicker="1.4 적응")
D.table(s, 0.6, 1.6, 6.3, ["서식 환경", "사지의 적응"], [
    ["땅 위 생활", "짧은 다리, 폐기 같은 발가락으로 걷기"],
    ["고도의 수생 생활", "뒷다리의 물갈퀴"],
    ["나무 위 생활", "발가락 끝 부착판 — 기어오르기"],
    ["활강", "발가락 사이의 넓은 피막 — 표면적 증가"],
], widths=[1.8, 4.5], size=15, rowh=0.7)
D.text(s, 0.6, 5.35, 6.3, 0.8, "같은 기본 구조(사지)가 환경에 따라 다르게 변형됨", size=14, color="gray")
D.box(s, 7.3, 1.6, 5.45, 1.9, "", fill="sky", line="teal")
D.text(s, 7.45, 1.65, 5.2, 0.4, "근접 설명 (proximate)", size=17, color="teal", bold=True)
D.text(s, 7.45, 2.1, 5.2, 1.3, "그 형질이 **어떻게** 작동하는가?\n생리 · 유전 · 발생 기구\n예: 호르몬과 신경 회로가 지저귐을 일으킴", size=14)
D.box(s, 7.3, 3.7, 5.45, 1.9, "", fill="paleg", line="gold")
D.text(s, 7.45, 3.75, 5.2, 0.4, "궁극적 설명 (ultimate)", size=17, color="gold", bold=True)
D.text(s, 7.45, 4.2, 5.2, 1.3, "그 형질이 **왜** 진화했는가?\n자연선택에서 준 이점\n예: 짝 확보와 영역 방어 → 번식 성공", size=14)
D.text(s, 7.3, 5.8, 5.45, 0.9, "두 설명은 경쟁하지 않고 서로 보완한다.", size=15, color="navy", bold=True)

# ---- 이론
s = D.slide("진화는 광범위한 이론의 토대일 뿐 아니라 사실이다", [
    "과학에서 **이론**(theory): 많은 연구로 이루어진 실체. 엄격하게 검증되고 잘 확립된 사실과 원리가 자연계의 예측에 쓰인다 (일상의 '추측'과 다름)",
    "진화이론의 두 가지 의미: ① 사실로 지지되는 일련의 지식 ② 집단을 변화·다양화시키는 **과정에 대한 이해**",
    "진화는 **직접 관찰하고 측정**할 수 있다",
    (1, "짧은 시간 규모: 집단의 유전자 조성 변화 — 항생제 내성 세균, 살충제 내성 곤충, 갈라파고스 핀치 부리 크기의 변화"),
    (1, "긴 시간 규모: 화석 기록, 현생 생물의 해부·발생·분자 서열 비교"),
], kicker="1.4 이론과 사실", size=19)

# ---- 탐구 방법
s = D.slide("과학적 탐구는 순환한다", kicker="탐구 방법")
cyc = [("관찰", "teal"), ("가설", "violet"), ("예측", "orange"), ("실험", "green"), ("분석", "gold"), ("결론", "navy")]
import math as _m
cx, cy, R = 3.9, 4.2, 2.0
for i, (n, c) in enumerate(cyc):
    a = -_m.pi / 2 + i * 2 * _m.pi / 6
    x, y = cx + R * _m.cos(a), cy + R * _m.sin(a)
    D.circle(s, x, y, 0.55, fill=c, text=n, size=15, color="white", bold=True)
    a2 = -_m.pi / 2 + (i + 1) * 2 * _m.pi / 6
    x2, y2 = cx + R * _m.cos(a2), cy + R * _m.sin(a2)
    ux, uy = (x2 - x), (y2 - y)
    d = _m.hypot(ux, uy)
    D.line(s, x + ux / d * 0.6, y + uy / d * 0.6, x2 - ux / d * 0.6, y2 - uy / d * 0.6, color="gray", w=2.5, arrow=True)
D.text(s, cx - 1.2, cy - 0.3, 2.4, 0.6, "결론이 가설을\n수정·정교화", size=13, color="gray", align="c")
D.bullets(s, 7.2, 1.6, 5.6, 5.3, [
    "가설은 **검증 가능**하고 **반증 가능**해야 한다",
    "'가설이 맞다면 실험 X에서 결과 Y' 형태의 예측",
    "**독립변수**(바꿈) / **종속변수**(측정) 구분",
    "독립변수 외 조건이 같은 **대조군**",
    "반복 측정과 통계 검정으로 우연의 가능성 평가",
    "**이론**: 여러 독립된 증거로 반복 검증을 통과한 설명 체계 (세포설, 진화론)",
], size=18, gap=10)

# ================================================================ PART 2
D.section("2", "생명의 화학과 물의 중요성", "원자 · 결합 · 에너지 · 물 · pH · 작용기")

# ---- 원소
s = D.slide("사람 몸의 96%는 네 원소 — 그리고 필수 원소 약 25종", kicker="2.1 원소")
data = [("산소 O", 65, "red"), ("탄소 C", 18.5, "navy"), ("수소 H", 9.5, "teal"), ("질소 N", 3.3, "violet"),
        ("칼슘 Ca", 1.5, "gold"), ("인 P", 1.0, "orange"), ("그 밖의 원소", 1.2, "gray")]
for i, (n, v, c) in enumerate(data):
    y = 1.65 + i * 0.7
    D.text(s, 0.6, y, 1.8, 0.5, n, size=15, bold=True, anchor="m")
    D.box(s, 2.4, y + 0.05, max(v / 65 * 5.0, 0.18), 0.4, "", fill=c, shape="rect")
    D.text(s, 2.5 + v / 65 * 5.0, y, 1.1, 0.5, f"{v:g}%", size=14, color="gray", anchor="m")
D.text(s, 0.6, 6.6, 7.2, 0.35, "질량 비율의 근삿값", size=11, color="gray")
D.table(s, 8.1, 1.65, 4.65, ["원소", "주된 역할"], [
    ["O · H", "대부분 물에"], ["C · N", "유기 분자의 뼈대"], ["P", "핵산 · ATP · 인지질"], ["S", "시스테인 · 메싸이오닌"],
    ["Ca · Na · K · Cl · Mg", "뼈 · 막전위 · 보조인자"], ["Fe · Zn · Cu · I …", "미량 원소 (효소 활성 중심, 호르몬)"],
], widths=[1.9, 2.75], size=13, rowh=0.62)

# ---- 원자 구조
s = D.slide("원자는 양성자, 중성자, 전자로 구성된다", kicker="2.1 원자 구조")
bohr(D, s, 1.6, 3.4, "H", [1], r0=0.42)
D.text(s, 0.7, 4.3, 1.8, 0.35, "수소 (양성자 1)", size=12, align="c")
bohr(D, s, 4.1, 3.4, "C", [2, 4], r0=0.42, dr=0.35)
D.text(s, 3.0, 4.6, 2.2, 0.35, "탄소 (양성자 6)", size=12, align="c")
bohr(D, s, 7.1, 3.4, "P", [2, 8, 5], r0=0.4, dr=0.32)
D.text(s, 6.0, 4.9, 2.2, 0.35, "인 (양성자 15)", size=12, align="c")
D.table(s, 9.0, 1.65, 3.75, ["입자", "전하", "질량(Da)"], [
    ["양성자", "+1", "≈ 1"], ["중성자", "0", "≈ 1"], ["전자", "−1", "≈ 1/1,800"]], size=13, rowh=0.5)
D.bullets(s, 0.6, 5.45, 12.1, 1.5, [
    "핵(양성자 + 중성자) 바깥의 전자는 **전자껍질**에 분포. 질량 단위 **달톤(Da)**. 양성자의 수 = **원자번호**",
    "중성 원자는 양성자 수 = 전자 수. 예: 염소는 양성자 17개 → 전자도 17개",
], size=15, gap=4)

# ---- 주기율표
s = D.slide("주기율표: 같은 세로줄은 최외각 전자 수가 같다", kicker="2.1 주기율표 (1~4주기)")
per = {1: {1: "H", 18: "He"}, 2: {1: "Li", 2: "Be", 13: "B", 14: "C", 15: "N", 16: "O", 17: "F", 18: "Ne"},
       3: {1: "Na", 2: "Mg", 13: "Al", 14: "Si", 15: "P", 16: "S", 17: "Cl", 18: "Ar"}}
p4 = ["K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr"]
per[4] = {i + 1: e for i, e in enumerate(p4)}
major, ions, trace = {"H", "C", "N", "O", "P", "S"}, {"Na", "Mg", "Cl", "K", "Ca"}, {"Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Se"}
cw, ch, x0, y0 = 0.64, 0.62, 0.7, 1.9
for g in range(1, 19):
    D.text(s, x0 + (g - 1) * cw, 1.55, cw, 0.3, str(g), size=10, color="gray", align="c")
for p, row in per.items():
    D.text(s, 0.35, y0 + (p - 1) * ch + 0.12, 0.35, 0.4, str(p), size=11, color="gray")
    for g, e in row.items():
        fill = "mid"
        if e in major: fill = "teal"
        elif e in ions: fill = "gold"
        elif e in trace: fill = "orange"
        D.box(s, x0 + (g - 1) * cw, y0 + (p - 1) * ch, cw - 0.04, ch - 0.04, e, fill=fill if fill != "mid" else "lgray",
              size=13, color="white" if fill in ("teal", "gold", "orange") else "ink", bold=True, shape="rect")
for i, (c, t) in enumerate([("teal", "주요 원소 (H C N O P S)"), ("gold", "주요 이온 (Na Mg Cl K Ca)"), ("orange", "미량 원소 (Mn Fe Co Ni Cu Zn Se …)")]):
    D.box(s, 0.7 + i * 4.1, 4.65, 0.3, 0.3, "", fill=c, shape="rect")
    D.text(s, 1.05 + i * 4.1, 4.6, 3.6, 0.4, t, size=13)
D.bullets(s, 0.6, 5.25, 12.1, 1.7, [
    "원소는 원자번호 순으로 배열되고 화학적 성질이 **주기적으로 반복**된다 → '주기율표'",
    "같은 세로줄(족)의 원소는 **원자가 껍질**의 전자 수가 같아 성질이 비슷 (예: 1족 Na·K, 17족 F·Cl)",
    "생체 조직의 98% 이상이 H·C·N·O·P·S 등 소수의 가벼운 원소. 이 밖에 Mo, I 등도 미량 필수 원소",
], size=15, gap=4)

# ---- 동위원소
s = D.slide("동위원소: 양성자 수는 같고 중성자 수가 다르다", kicker="2.1 동위원소")
D.table(s, 0.6, 1.6, 12.15, ["동위원소", "양성자", "중성자", "자연 존재비", "성질 · 활용"], [
    ["¹²C", "6", "6", "약 98.9%", "안정. 생체 탄소의 대부분"],
    ["¹³C", "6", "7", "약 1.1%", "안정. 표지 포도당으로 대사 경로의 탄소 이동 추적"],
    ["¹⁴C", "6", "8", "극미량", "방사성(β⁻ 붕괴, 반감기 약 5,730년) → 고고학 연대 측정"],
    ["¹⁸F-FDG", "—", "—", "인공", "PET 영상(양전자 방출)에 쓰는 포도당 유사체"],
], widths=[1.6, 1.1, 1.1, 1.7, 6.6], size=15, rowh=0.66)
D.callout(s, 0.6, 5.35, 12.15, 1.55, "연대 측정의 논리",
          "살아 있는 동안은 대기와 ¹⁴C를 교환하므로 비율이 일정하다. 죽으면 교환이 끊기고 ¹⁴C가 일정한 속도로 줄어든다 → 남은 비율로 경과 시간을 계산한다. 중성자 수가 달라도 전자 배치가 같으므로 화학적 성질은 거의 같다.", fill="sky", edge="teal", size=15)

# ---- 궤도 / 옥텟
s = D.slide("전자의 위치는 원자 궤도이고, 최외각 전자가 성질을 결정한다", kicker="2.1 궤도 · 옥텟 규칙")
D.circle(s, 1.9, 3.2, 0.7, fill="sky", line="teal")
D.circle(s, 1.9, 3.2, 0.1, fill="red")
D.text(s, 0.9, 4.1, 2.0, 0.4, "s 궤도 (구형)", size=14, align="c", bold=True)
for dx in (-0.55, 0.55):
    D.box(s, 4.3 + dx - 0.45, 2.9, 0.9, 0.6, "", fill="sky", line="teal", shape="oval")
D.circle(s, 4.3, 3.2, 0.1, fill="red")
D.text(s, 3.3, 4.1, 2.0, 0.4, "p 궤도 (아령형)", size=14, align="c", bold=True)
D.table(s, 6.4, 1.65, 6.35, ["껍질", "궤도", "최대 전자 수"], [["1", "1s", "2"], ["2", "2s, 2p×3", "8"], ["3", "3s, 3p×3, 3d×5 …", "18"]], widths=[1, 3, 2], size=14, rowh=0.55)
D.bullets(s, 0.6, 4.85, 12.1, 2.1, [
    "한 궤도에는 전자가 최대 2개. 현대 모형에서 궤도는 전자가 있을 확률이 높은 공간",
    "**옥텟 규칙**: 최외각 껍질에 전자 8개(H·He는 2개)를 채워 안정해지려는 경향. 껍질이 가득 찬 **비활성 기체**는 반응하지 않는다",
    "필요한 전자 수 = 원자가: **H 1 · O 2 · N 3 · C 4**",
], size=16, gap=5)

# ---- 전기음성도
s = D.slide("전기음성도 차이가 결합의 종류를 정한다", kicker="2.2 전기음성도")
D.text(s, 0.6, 1.5, 12, 0.4, "다른 원자의 전자를 끌어당기는 원자의 경향 (Pauling 척도)", size=17, color="navy")
D.table(s, 0.6, 2.1, 12.15, ["원소", "F", "O", "Cl", "N", "C", "H", "Na"], [["값", "3.98", "3.44", "3.16", "3.04", "2.55", "2.20", "0.93"]], size=16, rowh=0.55)
# 스펙트럼
D.box(s, 0.6, 3.9, 4.0, 0.7, "차이 거의 없음\n비극성 공유결합 (C–C, C–H)", fill="palgr", line="green", size=14)
D.box(s, 4.7, 3.9, 4.0, 0.7, "차이 중간\n극성 공유결합 (O–H, N–H)", fill="paleg", line="gold", size=14)
D.box(s, 8.8, 3.9, 3.95, 0.7, "차이 매우 큼\n이온결합 (Na⁺Cl⁻)", fill="palr", line="red", size=14)
D.line(s, 0.7, 4.95, 12.65, 4.95, color="navy", w=3, arrow=True)
D.text(s, 0.6, 5.0, 4, 0.35, "← 전자를 동등하게 공유", size=13, color="gray")
D.text(s, 8.0, 5.0, 4.7, 0.35, "전자를 한쪽이 완전히 가져감 →", size=13, color="gray", align="r")
D.text(s, 0.6, 5.7, 12.15, 1.2, "물에서는 산소가 수소보다 전자를 더 세게 끌어당겨 O는 δ⁻, H는 δ⁺. CO₂는 C=O가 극성이지만 직선형이라 쌍극자가 상쇄되어 분자 전체는 비극성이다.", size=15, color="gray")

# ---- 공유결합
s = D.slide("공유결합: 전자쌍을 공유한다 — 방향 · 세기 · 공유의 정도", kicker="2.2 공유결합")
cols = [("방향", "navy", "결합각은 원자마다 거의 일정\n탄소 단일결합 ≈ 109.5° (정사면체)\n물 H–O–H ≈ 104.5°\n→ 분자의 3차원 구조와 기능을 결정"),
        ("세기와 안정성", "teal", "결합하는 원자에 따라 다름 (kJ/mol)\nC–C 346 · C=C 614 · C≡C 839\nC–H 413 · O–H 463\n이중·삼중일수록 짧고 단단, 회전 제한"),
        ("공유하는 정도", "gold", "전기음성도 차이 작음 → **비극성**\n(C–C, C–H)\n차이 큼 → **극성** (δ⁻/δ⁺)\n(O–H, N–H)\n물: 산소 쪽으로 전자쌍이 치우침")]
for i, (t, c, b) in enumerate(cols):
    x = 0.6 + i * 4.1
    D.box(s, x, 1.65, 3.95, 0.6, t, fill=c, size=19, color="white", bold=True)
    D.box(s, x, 2.25, 3.95, 3.2, "", fill="lgray")
    D.text(s, x + 0.15, 2.35, 3.65, 3.0, b, size=15)
D.callout(s, 0.6, 5.7, 12.15, 1.2, "생체에서의 의미", "공유결합은 생체 조건에서 효소 촉매 없이는 깨지지 않으므로 생체 분자의 골격을 이룬다. 효소–기질, 수용체–리간드의 인식은 이 3차원 모양에 의존한다.", fill="sky", edge="teal", size=14)

# ---- 이온결합
s = D.slide("이온결합: 전자를 주고받아 생긴 이온 사이의 인력", kicker="2.2 이온결합")
bohr(D, s, 2.3, 3.2, "Na", [2, 8, 1], r0=0.4, dr=0.3)
bohr(D, s, 6.0, 3.2, "Cl", [2, 8, 7], r0=0.4, dr=0.3)
D.line(s, 3.0, 2.2, 5.3, 2.2, color="red", w=2.5, arrow=True, dash=True)
D.text(s, 3.0, 1.75, 2.4, 0.4, "전자 1개 이동", size=13, color="red", bold=True, align="c")
D.text(s, 1.1, 4.35, 2.5, 0.6, "Na  (양성자 11, 전자 11)", size=12, align="c")
D.text(s, 4.8, 4.35, 2.5, 0.6, "Cl  (양성자 17, 전자 17)", size=12, align="c")
D.line(s, 4.1, 5.0, 4.1, 5.4, color="gray", w=3, arrow=True)
D.box(s, 1.9, 5.5, 2.2, 0.9, "Na⁺\n양성자 11, 전자 10", fill="palv", line="violet", size=14)
D.box(s, 4.3, 5.5, 2.2, 0.9, "Cl⁻\n양성자 17, 전자 18", fill="palgr", line="green", size=14)
D.text(s, 3.8, 5.6, 0.7, 0.6, "⟷", size=26, color="red", align="c")
D.bullets(s, 7.5, 1.6, 5.25, 5.3, [
    "**이온**: 전자를 잃거나 얻어 전하를 띤 입자. **양이온**(cation) / **음이온**(anion)",
    "두 이온 모두 껍질이 가득 찬 **안정한 상태**",
    "반대 전하의 정전기적 인력 → 규칙적 반복의 **결정 구조**",
    "수용액에서는 물 분자가 이온을 둘러싸 결합의 세기가 크게 줄어든다 (결정에서 1,100~20,000 vs 물속 약 12 kJ/mol)",
    "K와 F의 반응(K⁺, F⁻)도 같은 원리",
], size=17, gap=9)

# ---- 극성 상호작용
s = D.slide("극성 분자 사이의 인력: 쌍극자 · 수소결합 · van der Waals", kicker="2.2 약한 상호작용")
# 물 분자 + H 결합
def water(cx, cy, flip=False):
    D.circle(s, cx, cy, 0.3, fill="red", text="O", size=12, color="white", bold=True)
    D.circle(s, cx - 0.42, cy + 0.32, 0.18, fill="lgray", line="gray", text="H", size=9)
    D.circle(s, cx + 0.42, cy + 0.32, 0.18, fill="lgray", line="gray", text="H", size=9)
water(1.4, 2.5); water(3.3, 2.3)
D.line(s, 1.85, 2.8, 2.9, 2.5, color="teal", w=2.5, dash=True)
D.text(s, 1.8, 3.3, 2.4, 0.4, "수소결합", size=13, color="teal", bold=True, align="c")
D.text(s, 0.6, 3.65, 3.9, 1.3, "δ⁺ 수소 ··· δ⁻ 산소(질소)\n4~50 kJ/mol\n물 · DNA · 단백질 구조", size=13, color="gray", align="c")
D.circle(s, 6.0, 2.4, 0.45, fill="sky", line="teal")
D.circle(s, 7.2, 2.5, 0.45, fill="sky", line="teal")
D.text(s, 5.2, 3.2, 2.9, 0.4, "van der Waals 힘", size=13, color="navy", bold=True, align="c")
D.text(s, 5.0, 3.65, 3.5, 1.3, "순간 쌍극자 ↔ 유도 쌍극자\n< 4 kJ/mol, 접촉면이 넓으면 합이 큼\n(게코 발바닥)", size=13, color="gray", align="c")
D.box(s, 9.2, 1.9, 1.5, 1.0, "δ⁺", fill="palr", line="red", size=22, bold=True, color="red")
D.box(s, 10.9, 1.9, 1.5, 1.0, "δ⁻", fill="sky", line="teal", size=22, bold=True, color="teal")
D.text(s, 9.0, 3.2, 3.6, 0.4, "쌍극자–쌍극자", size=13, color="navy", bold=True, align="c")
D.text(s, 9.0, 3.65, 3.6, 1.3, "극성 결합의 부분 전하들이\n반대 전하끼리 끌어당김", size=13, color="gray", align="c")
D.table(s, 0.6, 5.1, 12.15, ["결합", "세기", "끊는 에너지 (kJ/mol)"], [
    ["공유결합", "강함", "200~500 (단일) · 500~700 (이중)"], ["이온결합", "강함(결정)·약함(물속)", "1,100~20,000 (결정)"],
    ["수소결합", "약함", "4~50"], ["van der Waals", "매우 약함", "< 4"]], widths=[2, 3, 5], size=12, rowh=0.36)

# ---- 에너지
s = D.slide("화학적 변환에는 에너지와 에너지 이동이 관여한다", kicker="2.3 에너지 · 열역학 법칙")
D.box(s, 0.6, 1.6, 3.9, 0.55, "위치 에너지", fill="teal", size=18, color="white", bold=True)
D.box(s, 0.6, 2.15, 3.9, 1.1, "저장된 에너지\n중력 · 탄성 · **화학결합** · 핵", fill="lgray", size=14)
D.box(s, 4.7, 1.6, 3.9, 0.55, "운동 에너지", fill="orange", size=18, color="white", bold=True)
D.box(s, 4.7, 2.15, 3.9, 1.1, "움직임과 관련된 에너지\n일을 하거나 변화를 일으킴", fill="lgray", size=14)
D.box(s, 8.8, 1.6, 3.95, 0.55, "에너지의 전환", fill="green", size=18, color="white", bold=True)
D.box(s, 8.8, 2.15, 3.95, 1.1, "빛 → 화학결합(광합성)\n화학결합 → ATP · 열(호흡)", fill="lgray", size=14)
D.box(s, 0.6, 3.6, 6.0, 0.55, "열역학 제1법칙: 에너지 보존", fill="navy", size=17, color="white", bold=True)
D.text(s, 0.7, 4.2, 5.8, 1.6, "에너지는 생성되거나 파괴되지 않는다. 닫힌계의 에너지 총량은 일정하다.\n복잡한 분자가 분해될 때 방출, 만들 때 필요.", size=14)
D.box(s, 6.75, 3.6, 6.0, 0.55, "열역학 제2법칙: 엔트로피 증가", fill="red", size=17, color="white", bold=True)
D.text(s, 6.85, 4.2, 5.8, 1.6, "에너지가 변환될 때마다 **엔트로피**(무질서의 척도)는 증가한다. 일할 수 있는 에너지는 줄고 쓸 수 없는 에너지(열)는 는다.\n저절로 일어나는 일 / 안 일어나는 일을 설명.", size=14)
D.callout(s, 0.6, 5.85, 12.15, 1.05, "생물과 제2법칙", "생물은 열린계로서 에너지를 흡수해 내부의 질서를 만들고, 열과 무질서한 부산물을 환경에 내보내 우주 전체의 엔트로피는 증가한다.", size=14)

# ---- 자유에너지 곡선
s = D.slide("자유 에너지(ΔG)가 방향을, 활성화 에너지가 속도를 정한다", kicker="2.4 화학 반응 · 에너지 프로파일")
def curve(x0, y0, w, h, dG, Ea, color):
    pts = []
    for i in range(0, 61):
        t = i / 60
        sig = 1 / (1 + _m.exp(-(t - 0.55) * 12))
        bump = Ea * _m.exp(-((t - 0.45) / 0.15) ** 2)
        y = y0 + dG * sig - bump
        pts.append((x0 + t * w, y))
    D.poly(s, pts, color=color, w=3.5)
    D.line(s, x0, y0 + h * 0.7, x0, y0 - 1.0, color="gray", w=1.5, arrow=True)
    return pts
# A: 발열
ya = 4.0
D.text(s, 0.6, 1.5, 5.5, 0.4, "(A) 발열 반응 (exergonic, ΔG < 0)", size=16, color="green", bold=True)
curve(0.8, 3.0, 5.2, 2.0, 1.2, 1.0, "green")
D.text(s, 0.8, 2.7, 1.2, 0.3, "반응물", size=12)
D.text(s, 4.4, 4.35, 1.4, 0.3, "생성물", size=12)
D.line(s, 3.3, 2.0, 3.3, 3.0, color="red", w=2, arrow=True, both=True); D.text(s, 3.4, 2.25, 1.2, 0.3, "Eₐ", size=14, color="red", bold=True)
D.line(s, 5.65, 3.0, 5.65, 4.2, color="navy", w=2, arrow=True); D.text(s, 5.7, 3.4, 0.9, 0.3, "ΔG", size=14, color="navy", bold=True)
D.text(s, 0.6, 5.0, 5.6, 0.5, "생성물이 더 낮은 에너지 → 에너지 방출, 자발적", size=14, color="gray")
# B: 흡열
D.text(s, 6.9, 1.5, 5.8, 0.4, "(B) 흡열 반응 (endergonic, ΔG > 0)", size=16, color="red", bold=True)
curve(7.1, 4.0, 5.2, 2.0, -1.2, 1.0, "red")
D.text(s, 7.1, 4.0, 1.2, 0.3, "반응물", size=12)
D.text(s, 10.7, 2.7, 1.4, 0.3, "생성물", size=12)
D.line(s, 11.95, 4.0, 11.95, 2.85, color="navy", w=2, arrow=True); D.text(s, 12.0, 3.3, 0.9, 0.3, "ΔG", size=14, color="navy", bold=True)
D.text(s, 6.9, 5.0, 5.8, 0.5, "에너지 투입이 필요 — ATP 가수분해 등과 짝지어 진행", size=14, color="gray")
D.callout(s, 0.6, 5.65, 12.15, 1.3, "자발적 ≠ 빠름", "ΔG<0인 반응도 반응물의 결합이 일부 깨져야 하므로 활성화 에너지 장벽을 넘어야 한다. **효소**는 Eₐ를 낮춰 속도만 높이고 ΔG(방향·평형)는 바꾸지 않는다.", size=14)

# ---- 반응 예
s = D.slide("가수분해와 축합 — 설탕의 예", kicker="2.4 화학 반응")
D.box(s, 0.6, 1.8, 2.2, 1.0, "설탕\nC₁₂H₂₂O₁₁", fill="paleg", line="gold", size=15, bold=True)
D.text(s, 2.85, 1.95, 0.5, 0.6, "+", size=28, align="c")
D.box(s, 3.4, 1.8, 1.2, 1.0, "H₂O", fill="sky", line="teal", size=16, bold=True)
D.line(s, 4.7, 2.3, 5.9, 2.3, color="navy", w=3.5, arrow=True)
D.text(s, 4.55, 1.75, 1.5, 0.4, "가수분해", size=13, color="navy", bold=True, align="c")
D.box(s, 6.0, 1.8, 2.3, 1.0, "포도당\nC₆H₁₂O₆", fill="palgr", line="green", size=15, bold=True)
D.text(s, 8.35, 1.95, 0.5, 0.6, "+", size=28, align="c")
D.box(s, 8.9, 1.8, 2.3, 1.0, "과당\nC₆H₁₂O₆", fill="palo", line="orange", size=15, bold=True)
D.line(s, 5.9, 3.1, 4.7, 3.1, color="red", w=3.5, arrow=True)
D.text(s, 4.55, 3.15, 1.6, 0.4, "축합(+ H₂O 방출)", size=12, color="red", bold=True, align="c")
D.table(s, 0.6, 3.9, 8.0, ["반응", "ΔG (표준, 근삿값)", "분류"], [
    ["설탕 가수분해", "약 −29 kJ/mol", "발열 · 자발적"], ["포도당 산화", "약 −2,870 kJ/mol", "발열"],
    ["ATP 가수분해", "약 −30 kJ/mol", "발열 · 에너지 공급"], ["축합 (설탕 합성)", "> 0", "흡열 · 에너지 투입"]],
    widths=[3.0, 3.0, 3.0], size=14, rowh=0.55)
D.bullets(s, 8.9, 3.9, 3.85, 3.0, [
    "ΔG = ΔH − TΔS",
    "ΔG<0 발열, ΔG>0 흡열",
    "평형에 가까울수록 ΔG → 0, 세포는 생성물을 소모해 ΔG를 음으로 유지",
], size=14, gap=6)

# ---- 물 분자
s = D.slide("물 분자: 굽은 구조와 극성이 수소결합을 만든다", kicker="2.5 물의 구조")
D.circle(s, 2.6, 3.0, 0.62, fill="red", text="O", size=22, color="white", bold=True)
D.circle(s, 1.4, 4.3, 0.38, fill="lgray", line="gray", text="H", size=15, bold=True)
D.circle(s, 3.8, 4.3, 0.38, fill="lgray", line="gray", text="H", size=15, bold=True)
D.line(s, 2.2, 3.5, 1.6, 4.05, color="gray", w=3); D.line(s, 3.0, 3.5, 3.6, 4.05, color="gray", w=3)
D.text(s, 2.0, 4.8, 1.2, 0.35, "104.5°", size=13, color="navy", bold=True, align="c")
D.text(s, 2.3, 2.0, 0.8, 0.4, "δ⁻", size=20, color="teal", bold=True, align="c")
D.text(s, 0.7, 4.7, 0.8, 0.4, "δ⁺", size=20, color="red", bold=True, align="c")
D.text(s, 3.7, 4.7, 0.8, 0.4, "δ⁺", size=20, color="red", bold=True, align="c")
D.bullets(s, 5.0, 1.55, 7.8, 3.0, [
    "산소 3.44 vs 수소 2.20 (Δ 1.24) → O–H는 **극성**",
    "굽은 구조라 두 결합 쌍극자가 상쇄되지 않고 알짜 쌍극자 생성 (선형 CO₂는 상쇄)",
    "한 분자가 최대 **4개**의 수소결합: 공여체(H) 2 + 수용체(O의 비공유 전자쌍) 2",
    "액체 물에서 분자당 평균 약 3.4개, 피코초 단위로 끊어지고 다시 생김",
], size=17, gap=8)
D.table(s, 0.6, 5.35, 12.15, ["분자", "H₂O", "H₂S"], [["분자량", "18", "34"], ["수소결합", "있음", "없음"], ["끓는점", "+100 °C", "−60 °C"]], widths=[2, 2, 2], size=14, rowh=0.38)

# ---- 물의 성질
s = D.slide("수소결합에서 나오는 물의 성질", kicker="2.5 물의 특성")
cards = [("응집 · 부착", "teal", "응집: 같은 분자끼리 → **표면장력**\n부착: 극성 표면과 → 모세관 현상\n식물 물관에서 물기둥이 뿌리→잎으로"),
         ("높은 비열", "green", "4.18 J/(g·°C)\n열이 먼저 수소결합을 끊는 데 쓰여\n온도 변화가 완만\n→ 환경 온도 변화를 경감"),
         ("높은 기화열", "orange", "약 2,260 J/g (40.7 kJ/mol)\n빠른 분자가 떠나 남은 물이 냉각\n땀 증발 · 잎의 증산"),
         ("얼음이 뜬다", "navy", "얼음 0.917 < 액체 1.000 g/cm³\n4개의 수소결합이 고정된 육각 격자 (빈 공간)\n호수는 표면부터 얼고 단열 → 수중 생물 월동")]
for i, (t, c, b) in enumerate(cards):
    x, y = 0.6 + (i % 2) * 6.15, 1.6 + (i // 2) * 2.7
    D.box(s, x, y, 5.95, 0.6, t, fill=c, size=19, color="white", bold=True)
    D.box(s, x, y + 0.6, 5.95, 1.95, "", fill="lgray")
    D.text(s, x + 0.15, y + 0.7, 5.65, 1.8, b, size=17)

# ---- 용매
s = D.slide("용매로서의 물: 수화 껍질과 친수성·소수성", kicker="2.5 용매")
def hyd(cx, cy, c, sign, label):
    D.circle(s, cx, cy, 0.42, fill=c, text=label, size=14, color="white", bold=True)
    for k in range(6):
        a = k * _m.pi / 3
        wx, wy = cx + 1.0 * _m.cos(a), cy + 1.0 * _m.sin(a)
        D.circle(s, wx, wy, 0.2, fill="red")
        hx, hy = (wx + 0.22 * _m.cos(a), wy + 0.22 * _m.sin(a)) if sign > 0 else (wx - 0.22 * _m.cos(a), wy - 0.22 * _m.sin(a))
        D.circle(s, hx, hy, 0.1, fill="lgray", line="gray")
hyd(1.9, 3.5, "violet", +1, "Na⁺")
hyd(5.0, 3.5, "green", -1, "Cl⁻")
D.text(s, 0.6, 5.0, 2.6, 0.7, "산소(δ⁻)가 양이온을 향함", size=12, color="gray", align="c")
D.text(s, 3.7, 5.0, 2.6, 0.7, "수소(δ⁺)가 음이온을 향함", size=12, color="gray", align="c")
D.table(s, 6.9, 1.65, 5.85, ["용어", "의미 · 예"], [
    ["친수성", "물과 잘 섞임 — 이온, –OH가 많은 포도당"],
    ["소수성", "물과 섞이지 않음 — 탄화수소, 기름"],
    ["amphipathic", "두 성질을 함께 가짐 — 인지질, 세제"],
], widths=[1.6, 4.25], size=14, rowh=0.7)
D.callout(s, 6.9, 4.65, 5.85, 2.25, "소수성 효과", "비극성 물질이 모이는 것은 서로 끌어서가 아니라, 물이 비극성 표면 주변에서 수소결합 연결망의 배열이 제한되는 것을 줄이려는 경향 때문이다. → 막의 자발적 형성, 단백질 소수성 핵.", fill="palv", edge="violet", size=14)

# ---- pH
s = D.slide("수용액은 산성, 염기성, 중성이 될 수 있다 — pH", kicker="2.5 산 · 염기 · pH")
D.text(s, 0.6, 1.5, 12.15, 0.5, "2 H₂O ⇌ H₃O⁺ + OH⁻     순수한 물: [H⁺] = [OH⁻] = 10⁻⁷ M     pH = −log₁₀[H⁺]", size=17, color="navy", bold=True)
cols14 = ["C0392B", "D4592B", "E07B20", "E5A00D", "F0C419", "A8C93C", "5DB85D", "2E8B57", "1B9A9A", "1B7F8C", "2D6DB5", "3E55B8", "5B45B8", "6C4AB6", "6C4AB6"]
for i in range(15):
    D.box(s, 0.7 + i * 0.8, 2.2, 0.8, 0.8, str(i), fill=cols14[i], size=16, color="white", bold=True, shape="rect")
for ph, lab in [(1.7, "위액"), (4.5, "리소좀"), (7.2, "세포질"), (7.4, "혈액")]:
    pass
marks = [(1.7, "위액 1.5~2"), (4.7, "리소좀 4.5~5"), (7.2, "세포질 7.2"), (7.4, "혈액 7.35~7.45")]
D.text(s, 0.7, 3.05, 3, 0.35, "산성 ←", size=13, color="red", bold=True)
D.text(s, 9.7, 3.05, 3, 0.35, "→ 염기성", size=13, color="violet", bold=True, align="r")
for j, (v, lab) in enumerate(marks):
    x = 0.7 + v * 0.8 + 0.4 - 0.4
    D.line(s, x, 3.0, x, 3.5 + (j % 2) * 0.4, color="ink", w=1.5)
    D.text(s, x - 0.9, 3.45 + (j % 2) * 0.4, 1.8, 0.4, lab, size=11, align="c")
D.bullets(s, 0.6, 4.6, 12.1, 2.4, [
    "**산**: 물에 녹아 [H⁺]를 올리는 화합물 / **염기**: H⁺를 받거나 OH⁻를 내어 [H⁺]를 낮춤. 수용액의 H⁺는 H₃O⁺ 형태",
    "pH 한 단위 = [H⁺]의 **10배**. 혈액 pH 7.4 → 7.1이면 [H⁺]는 약 2배 (10^0.3)",
    "혈액 pH는 7.35~7.45로 좁게 유지: 7.35 미만 산증, 7.45 초과 알칼리증",
], size=16, gap=6)

# ---- 완충계
s = D.slide("완충계: 혈액의 탄산–중탄산 완충", kicker="2.5 완충")
D.box(s, 0.6, 1.9, 1.7, 0.9, "CO₂ + H₂O", fill="lgray", size=15, bold=True)
D.box(s, 3.0, 1.9, 1.7, 0.9, "H₂CO₃", fill="sky", line="teal", size=16, bold=True)
D.box(s, 5.4, 1.9, 2.8, 0.9, "H⁺ + HCO₃⁻", fill="paleg", line="gold", size=16, bold=True)
for x1, x2 in [(2.35, 2.95), (4.75, 5.35)]:
    D.line(s, x1, 2.35, x2, 2.35, color="gray", w=3, arrow=True, both=True)
D.text(s, 0.6, 1.45, 2, 0.4, "호흡으로 배출", size=12, color="gray")
D.text(s, 5.4, 1.45, 2.8, 0.4, "신장이 HCO₃⁻ 재생", size=12, color="gray")
D.box(s, 0.6, 3.3, 5.9, 1.55, "", fill="palr", line="red")
D.text(s, 0.75, 3.35, 5.6, 0.4, "산이 더해지면", size=16, color="red", bold=True)
D.text(s, 0.75, 3.8, 5.6, 1.0, "HCO₃⁻가 H⁺를 받아 H₂CO₃ → CO₂ + H₂O\nCO₂는 호흡으로 배출 → [H⁺] 증가 억제", size=14)
D.box(s, 6.85, 3.3, 5.9, 1.55, "", fill="palv", line="violet")
D.text(s, 7.0, 3.35, 5.6, 0.4, "염기가 더해지면", size=16, color="violet", bold=True)
D.text(s, 7.0, 3.8, 5.6, 1.0, "H₂CO₃가 H⁺를 내놓아 pH 상승을 막음\n신장이 HCO₃⁻를 재생", size=14)
D.bullets(s, 0.6, 5.1, 12.1, 1.9, [
    "**완충계** = 약산 + 그 짝염기. pKa 앞뒤 1 단위에서 가장 잘 작동",
    "정상 혈액에서 [HCO₃⁻] : 용해된 CO₂ ≈ 20 : 1. 세포 안에서는 인산염, 단백질의 히스티딘 잔기가 완충에 기여",
], size=16, gap=6)

# ---- 작용기
s = D.slide("작용기: 분자에 특이적 성질을 부여하는 원자단", kicker="2.6 작용기")
D.table(s, 0.6, 1.45, 12.15, ["작용기", "구조", "예", "성질과 생물학적 의미"], [
    ["메틸", "–CH₃", "알라닌의 곁사슬", "비극성. DNA·단백질의 메틸화 변형이 발현을 조절"],
    ["하이드록시", "–OH", "에탄올", "극성, 수소결합, 축합. Ser·Thr·Tyr의 –OH가 인산화 자리"],
    ["설프하이드릴", "–SH", "메르캅토에탄올", "두 개가 산화되어 이황화 결합(S–S) → 단백질 구조 안정화"],
    ["알데하이드", "–CHO", "아세트알데하이드", "반응성이 매우 큼. 에너지 방출 반응에서 중요"],
    ["케톤", "C=O", "아세톤", "극성. 탄수화물(과당)·에너지 반응에서 중요"],
    ["카복실", "–COOH", "아세트산", "**산성**. –COO⁻ + H⁺로 이온화. 아미노기와 펩타이드 결합"],
    ["아미노", "–NH₂", "메틸아민", "**염기성**. H⁺를 받아 –NH₃⁺. 카복실기와 펩타이드 결합"],
    ["인산", "–OPO₃²⁻", "3-포스포글리세르산", "산성. 축합 참여. 인산 결합의 가수분해는 많은 에너지 방출(ATP)"],
], widths=[1.6, 1.4, 2.4, 6.7], size=13, rowh=0.57)

# ---- 이성질체
s = D.slide("이성질체는 분자의 다양성에 기여한다", kicker="2.6 이성질체")
D.box(s, 0.6, 1.6, 3.7, 1.3, "구조 이성질체\n원자·작용기의 연결이 다름", fill="sky", line="teal", size=16, bold=True)
D.box(s, 4.5, 1.6, 3.9, 1.3, "입체 이성질체\n연결은 같고 3차원 배열이 다름", fill="paleg", line="gold", size=16, bold=True)
D.box(s, 8.6, 1.6, 4.15, 1.3, "시스–트랜스\n이중결합의 같은 쪽 / 반대쪽", fill="palv", line="violet", size=16, bold=True)
D.table(s, 0.6, 3.3, 7.0, ["", "포도당", "과당"], [["분자식", "C₆H₁₂O₆", "C₆H₁₂O₆"], ["작용기", "알데하이드", "케톤"], ["관계", "구조 이성질체", ""]], widths=[1.6, 2.7, 2.7], size=15, rowh=0.6)
D.bullets(s, 7.9, 3.3, 4.85, 3.6, [
    "**비대칭 탄소**(서로 다른 4개의 원자단) → 거울상 D형 / L형",
    "생체는 한쪽만 사용: 아미노산은 거의 **L형**, 당은 대부분 **D형**",
    "약물도 한쪽 거울상만 효과가 있고 다른 쪽은 무효하거나 해로울 수 있다 (탈리도마이드)",
], size=14, gap=6)

# ---- 중합체
s = D.slide("단량체가 이어져 중합체가 된다 — 탈수 축합과 가수분해", kicker="2.6 거대분자")
for i, (t, c) in enumerate([("단량체", "sky"), ("단량체", "sky")]):
    D.box(s, 0.9 + i * 1.8, 1.8, 1.5, 0.8, t, fill=c, line="teal", size=14, bold=True)
D.line(s, 4.0, 2.2, 5.2, 2.2, color="red", w=3.5, arrow=True)
D.text(s, 3.8, 1.65, 1.7, 0.4, "탈수 축합", size=13, color="red", bold=True, align="c")
D.box(s, 5.4, 1.8, 3.3, 0.8, "이량체 + H₂O", fill="paleg", line="gold", size=15, bold=True)
D.line(s, 5.2, 3.2, 4.0, 3.2, color="navy", w=3.5, arrow=True)
D.text(s, 3.8, 3.25, 1.7, 0.4, "가수분해", size=13, color="navy", bold=True, align="c")
D.table(s, 0.6, 4.1, 12.15, ["거대분자", "단량체", "연결 결합"], [
    ["탄수화물", "단당류", "글리코사이드 결합"], ["단백질", "아미노산", "펩타이드 결합"], ["핵산", "뉴클레오타이드", "인산이에스터 결합"],
    ["지질", "글리세롤 + 지방산 (진정한 중합체는 아님)", "에스터 결합"]], widths=[2, 5, 4], size=14, rowh=0.5)
D.text(s, 8.9, 1.9, 3.8, 1.6, "물이 **빠지며** 결합 1개 생성 / 물이 **들어가** 결합 1개 파괴", size=14, color="gray")

# ---- 요약
s = D.slide("핵심 정리", [
    "생명은 **하나의 기원**: 같은 화학, 세포, 유전암호. 원핵생물 → 광합성(산소) → 내부공생(진핵) → 다세포",
    "계통수는 유전체 비교로 만들고 **3영역**(세균·고세균·진핵생물)으로 나뉜다. 모델 생물로 일반화",
    "유전체: DNA → 유전자 → 단백질. **자연선택**이 변이를 골라 **적응**이 쌓인다",
    "원자 → 전기음성도 → **공유·이온·수소결합·vdW**. 약한 결합이 많이 모이면 구조를 안정시키되 가역적",
    "**열역학**: ΔG<0 자발적, 속도는 활성화 에너지가 결정, 효소는 속도만 바꾼다",
    "**물**: 극성+수소결합 → 응집·부착·높은 비열·높은 기화열·얼음의 부력·용매. pH 척도와 **완충계**",
    "**작용기**가 성질을 정하고, 탈수 축합/가수분해로 거대분자를 만들고 분해",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L01.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out, D.n, "slides")
