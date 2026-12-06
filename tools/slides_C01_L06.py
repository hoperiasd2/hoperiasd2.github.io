#!/usr/bin/env python3
"""C01-L06 슬라이드: 세포주기와 세포분열 (교재 6장). 도식은 모두 직접 그린 도형."""
import math as _m
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L06", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def chrom(s, cx, cy, color, h=0.5, w=0.07, dbl=True, ang=0):
    """염색체 하나: 복제된 X자(dbl) 또는 막대. 각도 ang(도)."""
    a = _m.radians(ang)
    dx, dy = _m.sin(a) * h / 2, _m.cos(a) * h / 2
    if dbl:
        for sgn in (-1, 1):
            D.line(s, cx + sgn * 0.05 - dx, cy - dy, cx + sgn * 0.05 + dx, cy + dy, color=color, w=3)
    else:
        D.line(s, cx - dx, cy - dy, cx + dx, cy + dy, color=color, w=3)


def cell(s, cx, cy, r=0.8, fill="paleg", line="gold", rx=None):
    D.box(s, cx - (rx or r), cy - r, 2 * (rx or r), 2 * r, "", fill=fill, line=line, shape="oval")


D.cover("일반생물학 · 제6강", "세포주기와\n세포분열",
        "무성·유성생식 · 세포주기 · 체세포분열 · 감수분열 · 조절 · 암", "Principles of Life 6장 범위")

D.slide("학습 목표", [
    "세포분열의 의미, **무성생식과 유성생식**, 이배체/반수체와 생활사 유형을 설명한다",
    "**이분법**과 진핵세포의 **세포주기(G1·S·G2·M)**, 염색질·염색체 구조를 설명한다",
    "**체세포분열** 5단계와 동물·식물 세포질분열의 차이를 설명한다",
    "**감수분열 I·II**와 **독립분리·교차**를 설명한다",
    "**비분리, 이수성, 배수성**의 원인과 결과를 설명한다",
    "**CDK-사이클린**, 확인점, **세포사멸**과 암세포의 조절 이상을 설명한다",
], kicker="OBJECTIVES", size=21)

# ================================================================== 1
D.section("1", "세포분열과 생식", "클론과 다양성")

s = D.slide("세포분열은 왜 필요한가", kicker="6.1 세포분열")
for i, (a, b) in enumerate([("단세포 생물", "분열 = 생식 (자손 생산)"), ("다세포 생물: 성장", "수정란 → 수많은 세포"), ("다세포 생물: 복구", "손상·죽은 세포를 이웃 세포가 보충"), ("생식세포 생산", "일부 세포(정자·난자)만 생식에 관여")]):
    x = 0.6 + (i % 2) * 6.2
    y = 1.6 + (i // 2) * 1.7
    D.box(s, x, y, 5.9, 0.6, a, fill="teal", size=17, color="white", bold=True)
    D.box(s, x, y + 0.6, 5.9, 0.9, b, fill="lgray", size=15)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "대칭 분열과 비대칭 분열", "두 딸세포의 크기나 세포질 구성이 같으면 대칭, 다르면 비대칭 (줄기세포의 분열, 효모의 출아).", size=15)

s = D.slide("무성생식과 유성생식", kicker="6.1 생식")
D.table(s, 0.6, 1.6, 12.15, ["", "무성생식", "유성생식"], [
    ["부모 수", "1", "대개 2"], ["분열 방식", "이분법, 체세포분열", "감수분열 + 수정"], ["자손", "부모와 동일 (클론)", "부모와 서로 다름"],
    ["변이의 근원", "돌연변이", "독립분리·교차·수정·돌연변이"], ["장점", "빠르고 효율적", "다양성 → 자연선택·진화의 재료"]], widths=[2.4, 4.9, 4.85], size=15, rowh=0.7)
for i in range(4):
    D.circle(s, 1.2 + i * 0.7, 6.3, 0.22, fill="palgr", line="green")
D.text(s, 0.6, 6.55, 3.5, 0.4, "클론 4개: 모두 동일", size=11, color="gray")
for i, c in enumerate(["palo", "sky", "paleg", "palv"]):
    D.circle(s, 7.0 + i * 0.7, 6.3, 0.22, fill=c, line="teal")
D.text(s, 6.6, 6.55, 3.5, 0.4, "자손 4개: 모두 다름", size=11, color="gray")

s = D.slide("염색체 수: 이배체, 반수체, 수정", kicker="6.2 염색체 수")
cell(s, 2.25, 2.4, 1.3, "palgr", "green")
chrom(s, 1.6, 2.4, "red", 0.9, dbl=False); chrom(s, 1.9, 2.4, "navy", 0.9, dbl=False)
chrom(s, 2.6, 2.4, "red", 0.7, dbl=False); chrom(s, 2.9, 2.4, "navy", 0.7, dbl=False)
D.text(s, 0.7, 3.8, 3.2, 0.4, "체세포 2n (상동염색체 쌍)", size=13, align="c", bold=True)
D.line(s, 3.8, 2.4, 5.0, 2.4, color="red", w=3.5, arrow=True); D.text(s, 3.6, 1.8, 1.6, 0.4, "감수분열", size=13, color="red", bold=True, align="c")
cell(s, 5.8, 1.7, 0.6, "sky", "teal"); chrom(s, 5.8, 1.7, "red", 0.6, dbl=False)
cell(s, 5.8, 3.1, 0.6, "sky", "teal"); chrom(s, 5.8, 3.1, "navy", 0.6, dbl=False)
D.text(s, 5.0, 3.8, 1.8, 0.4, "배우자 n", size=13, align="c", bold=True)
D.line(s, 6.6, 2.4, 7.6, 2.4, color="green", w=3.5, arrow=True); D.text(s, 6.4, 1.8, 1.6, 0.4, "수정", size=13, color="green", bold=True, align="c")
cell(s, 8.6, 2.4, 0.9, "paleg", "gold"); chrom(s, 8.4, 2.4, "red", 0.7, dbl=False); chrom(s, 8.8, 2.4, "navy", 0.7, dbl=False)
D.text(s, 7.5, 3.5, 2.2, 0.4, "접합자 2n", size=13, align="c", bold=True)
D.callout(s, 9.9, 1.5, 2.85, 2.7, "사람", "2n = 46\nn = 23\n23쌍의 상동염색체\n(모계 + 부계)", size=14)
D.bullets(s, 0.6, 4.7, 12.1, 2.2, [
    "**상동염색체**: 길이와 유전자 배열이 거의 같은 한 쌍 (부모 각각에게서 하나)",
    "n = 서로 다른(비상동) 염색체의 수",
    "모든 유성생식 생활사에는 **감수분열 + 수정**이 있다",
], size=16, gap=7)

s = D.slide("유성생식 생활사의 세 유형", kicker="6.2 생활사")
for i, (n, d, e, c) in enumerate([("반수체 생활사", "몸 전체가 n, 접합자만 2n", "일부 균류·조류", "sky"), ("이배체 생활사", "몸 전체가 2n, 배우자만 n", "동물", "palgr"), ("세대교번", "n 세대와 2n 세대가 번갈아", "식물", "paleg")]):
    x = 0.6 + i * 4.15
    D.box(s, x, 1.6, 3.95, 0.7, n, fill="teal", size=18, color="white", bold=True)
    D.box(s, x, 2.3, 3.95, 1.0, d, fill=c, size=15)
    D.text(s, x, 3.4, 3.95, 0.5, e, size=14, color="gray", align="c")
    D.circle(s, x + 1.0, 5.0, 0.55, fill="sky", line="teal", text="n", size=18, bold=True)
    D.circle(s, x + 2.9, 5.0, 0.55, fill="paleg", line="gold", text="2n", size=18, bold=True)
    D.line(s, x + 1.55, 4.85, x + 2.35, 4.85, color="green", w=3, arrow=True)
    D.line(s, x + 2.35, 5.2, x + 1.55, 5.2, color="red", w=3, arrow=True)
D.text(s, 0.6, 6.1, 12.1, 0.8, "초록 화살표: 수정 (n → 2n)  ·  빨강 화살표: 감수분열 (2n → n)", size=14, color="gray")

# ================================================================== 2 세포주기
D.section("2", "세포주기와 염색체", "원핵 이분법과 진핵 주기")

s = D.slide("세포분열이 해야 할 네 가지 일", kicker="6.3 세포분열의 과정")
flow = ["분열 신호", "DNA 복제", "DNA 분리", "세포질분열"]
for i, t in enumerate(flow):
    D.box(s, 0.7 + i * 3.1, 2.0, 2.6, 1.2, f"{i+1}. {t}", fill="sky", line="teal", size=18, bold=True)
    if i < 3:
        D.line(s, 3.3 + i * 3.1, 2.6, 3.8 + i * 3.1, 2.6, color="red", w=3.5, arrow=True)
D.table(s, 0.7, 3.8, 11.95, ["", "원핵생물", "진핵생물"], [
    ["신호", "환경·영양분", "개체 전체의 기능과 관련"], ["복제", "염색체 1개, ori 1개", "여러 염색체, 많은 복제 기점, S기에만"],
    ["분리", "ATP 가수분해 필요", "방추사(미세소관)"], ["세포질분열", "Z 고리 수축 + 새 세포벽", "동물: 수축 고리 / 식물: 세포판"]], widths=[2.2, 4.8, 4.95], size=14, rowh=0.55)

s = D.slide("원핵생물의 이분법", kicker="6.3 이분법")
steps = [("① 성장", 0), ("② ori에서 복제 시작", 1), ("③ 두 사본 분리", 2), ("④ Z 고리 수축", 3)]
for t, i in steps:
    x = 0.8 + i * 3.1
    D.box(s, x, 1.8, 2.7, 1.2 if i < 2 else 1.2, "", fill="paleg", line="gold", shape="oval")
    if i == 0:
        D.circle(s, x + 1.35, 2.4, 0.35, fill=None, line="violet") if False else D.circle(s, x + 1.35, 2.4, 0.32, fill="palv", line="violet", text="ori", size=9)
    elif i == 1:
        D.circle(s, x + 0.9, 2.4, 0.3, fill="palv", line="violet"); D.circle(s, x + 1.8, 2.4, 0.3, fill="palv", line="violet")
    elif i == 2:
        D.circle(s, x + 0.6, 2.4, 0.3, fill="palv", line="violet"); D.circle(s, x + 2.1, 2.4, 0.3, fill="palv", line="violet")
    else:
        D.circle(s, x + 0.6, 2.4, 0.3, fill="palv", line="violet"); D.circle(s, x + 2.1, 2.4, 0.3, fill="palv", line="violet")
        D.line(s, x + 1.35, 1.85, x + 1.35, 2.95, color="red", w=4, dash=True)
    D.text(s, x, 3.15, 2.7, 0.5, t, size=13, bold=True, align="c")
D.bullets(s, 0.6, 4.2, 12.1, 2.7, [
    "분열 신호: 환경 조건과 영양분 농도",
    "**ori**(복제 기점)에서 복제 시작 → **ter**(복제 종점)에서 종료",
    "세포막 안쪽 섬유 고리인 **Z 고리**(FtsZ)가 수축 → 막이 조여지고 새 세포벽 성분이 침착",
], size=17, gap=9)

s = D.slide("진핵세포의 세포주기", kicker="6.4 세포주기")
cx, cy, R = 3.6, 3.9, 2.0
D.circle(s, cx, cy, R + 0.35, fill="lgray", line="gray")
D.circle(s, cx, cy, R - 0.45, fill="white", line="gray")
def arc(a0, a1, color):
    pts = [(cx + R * _m.cos(_m.radians(a0 + (a1 - a0) * k / 30)), cy + R * _m.sin(_m.radians(a0 + (a1 - a0) * k / 30))) for k in range(31)]
    D.poly(s, pts, color=color, w=16)
arc(-90, 40, "teal"); arc(40, 110, "green"); arc(110, 170, "orange"); arc(170, 270, "red")
D.text(s, 4.55, 1.55, 1.2, 0.5, "G1", size=18, color="teal", bold=True)
D.text(s, 5.1, 4.5, 1.2, 0.5, "S", size=18, color="green", bold=True)
D.text(s, 2.6, 5.7, 1.2, 0.5, "G2", size=18, color="orange", bold=True)
D.text(s, 0.8, 2.6, 1.2, 0.5, "M", size=18, color="red", bold=True)
D.text(s, 2.7, 3.5, 2.0, 0.8, "간기 = G1 + S + G2", size=13, color="gray", align="c")
D.table(s, 6.9, 1.6, 5.85, ["단계", "일어나는 일"], [
    ["G1", "성장·정상 기능, 길이 다양 (분열 안 하면 G0)"], ["S", "DNA 복제 (중심체도 복제)"], ["G2", "분열 준비"], ["M", "체세포분열 + 세포질분열"]], widths=[0.9, 4.95], size=14, rowh=0.62)
D.callout(s, 6.9, 5.0, 5.85, 1.8, "시간의 대부분은 간기", "세포는 M기보다 간기에 훨씬 오래 머문다. G1에서 S로 가는 **제한점(R)**을 지나면 대체로 분열을 마친다.", size=14)

s = D.slide("DNA 포장: 염색질에서 염색체로", kicker="6.4 염색체의 구조")
D.line(s, 0.8, 2.0, 5.5, 2.0, color="navy", w=2.5)
D.text(s, 0.8, 1.5, 5, 0.4, "DNA 이중가닥", size=13, color="navy", bold=True)
for k in range(8):
    D.circle(s, 1.0 + k * 0.6, 3.3, 0.28, fill="palv", line="violet")
D.poly(s, [(0.7 + k * 0.6, 3.3 - 0.35 * (1 if k % 2 else -1)) for k in range(9)], color="navy", w=2)
D.text(s, 0.8, 3.75, 5, 0.4, "히스톤에 감김 = 염색질", size=13, color="violet", bold=True)
for dx in (-0.08, 0.08):
    D.line(s, 3.0 + dx, 4.6, 3.0 + dx, 6.2, color="red", w=6)
D.circle(s, 3.0, 5.4, 0.12, fill="gold")
D.text(s, 1.4, 6.3, 3.2, 0.4, "복제된 염색체 (X자)", size=13, color="red", bold=True, align="c")
D.table(s, 6.3, 1.6, 6.45, ["용어", "뜻"], [
    ["염색질", "DNA + 관련 단백질 (히스톤)"], ["중심절", "자매염색분체가 붙어 있는 자리"], ["자매염색분체", "복제로 생긴 동일한 두 DNA 분자"],
    ["염색체팔", "중심절 양쪽 부분"], ["핵형", "개체의 응축된 염색체의 수·크기·모양 (사람 46개)"]], widths=[1.9, 4.55], size=13, rowh=0.62)

# ================================================================== 3 체세포분열
D.section("3", "체세포분열", "유전적으로 동일한 두 딸핵")

s = D.slide("체세포분열 5단계", kicker="6.5 체세포분열")
stages = ["전기", "전중기", "중기", "후기", "말기"]
for i, t in enumerate(stages):
    cx = 1.4 + i * 2.5
    D.circle(s, cx, 3.0, 0.95, fill="paleg" if i not in (0,) else "paleg", line="gold")
    if i in (0, 1):
        D.circle(s, cx, 3.0, 0.5, fill=None, line="violet") if False else None
    if i == 0:
        D.circle(s, cx, 3.0, 0.55, fill="palv", line="violet")
        for dx, dy in [(-0.2, -0.1), (0.15, 0.1), (0, -0.25)]:
            chrom(s, cx + dx, 3.0 + dy, "red", 0.3)
    elif i == 1:
        for dx, dy in [(-0.3, -0.25), (0.25, 0.1), (-0.1, 0.3), (0.3, -0.3)]:
            chrom(s, cx + dx, 3.0 + dy, "red", 0.3)
        for a in (30, 150, 210, 330):
            D.line(s, cx + 0.95 * _m.cos(_m.radians(a)), 3.0 + 0.95 * _m.sin(_m.radians(a)) * 0.0 + 0.0, cx, 3.0, color="green", w=1) if False else None
    elif i == 2:
        for dy in (-0.45, -0.15, 0.15, 0.45):
            chrom(s, cx, 3.0 + dy, "red", 0.3, ang=90)
        D.line(s, cx - 0.85, 3.0, cx - 0.1, 3.0, color="green", w=1.5); D.line(s, cx + 0.85, 3.0, cx + 0.1, 3.0, color="green", w=1.5)
    elif i == 3:
        for dy in (-0.4, -0.1, 0.2, 0.5):
            chrom(s, cx - 0.4, 2.7 + dy * 0.8 + 0.0, "red", 0.25, dbl=False, ang=90)
            chrom(s, cx + 0.4, 2.7 + dy * 0.8 + 0.0, "red", 0.25, dbl=False, ang=90)
        D.line(s, cx - 0.4, 3.9 - 0.7, cx - 0.9, 3.0, color="green", w=0)
    else:
        D.box(s, cx - 0.95, 2.05, 1.9, 1.9, "", fill="paleg", line="gold", shape="oval")
        D.circle(s, cx - 0.45, 3.0, 0.35, fill="palv", line="violet"); D.circle(s, cx + 0.45, 3.0, 0.35, fill="palv", line="violet")
        D.line(s, cx, 2.1, cx, 3.9, color="red", w=2.5, dash=True)
    D.text(s, cx - 1.1, 4.2, 2.2, 0.4, f"{i+1}. {t}", size=15, bold=True, align="c")
    if i < 4:
        D.line(s, cx + 1.05, 3.0, cx + 1.4, 3.0, color="red", w=2.5, arrow=True)
D.table(s, 0.6, 4.8, 12.15, ["단계", "핵심 사건"], [
    ["전기·전중기", "염색체 응축, 동원체 형성 → 핵막 분해, 염색체가 동원체 미세소관에 부착"], ["중기", "염색체가 적도면(중기판)에 정렬"],
    ["후기", "자매염색분체 분리 → 극으로 이동 (동원체 미세소관 단축, 모터 단백질)"], ["말기", "염색체 풀림, 핵막·인 재형성, 방추사 소멸 → 핵 2개"]], widths=[2.3, 9.85], size=12, rowh=0.45)

s = D.slide("방추사와 중심체", kicker="6.5 분리 장치")
D.circle(s, 1.5, 3.3, 0.35, fill="palo", line="orange", text="극", size=12, bold=True)
D.circle(s, 8.5, 3.3, 0.35, fill="palo", line="orange", text="극", size=12, bold=True)
for dy in (-0.9, -0.3, 0.3, 0.9):
    D.line(s, 1.85, 3.3, 5.0, 3.3 + dy * 0.2, color="green", w=1.5); D.line(s, 8.15, 3.3, 5.0, 3.3 + dy * 0.2, color="green", w=1.5)
for dy in (-0.6, -0.2, 0.2, 0.6):
    chrom(s, 5.0, 3.3 + dy, "red", 0.4, ang=90)
D.text(s, 3.6, 4.5, 2.8, 0.4, "방추사 = 미세소관", size=13, color="green", bold=True, align="c")
D.table(s, 0.6, 5.1, 12.15, ["구조", "역할"], [
    ["중심체 (중심립 1쌍)", "S기에 복제 → G2-M에 양극으로 분리 → 방추사의 조직 중심"], ["동원체", "중심절 양쪽의 단백질 구조, 미세소관이 붙는 자리"]], widths=[3.2, 8.95], size=13, rowh=0.6)
D.bullets(s, 9.6, 1.6, 3.15, 3.0, ["키네신·디네인이 ATP로 이동 기여", "동원체 미세소관이 짧아지며 염색체를 극으로 끌어당김"], size=12, gap=8)

s = D.slide("세포질분열: 동물과 식물", kicker="6.5 세포질분열")
D.circle(s, 3.0, 3.0, 1.4, fill="paleg", line="gold")
D.poly(s, [(1.7, 3.0), (2.5, 3.0)], color="red", w=0) if False else None
D.line(s, 1.6, 3.0, 2.5, 3.0, color="red", w=5, arrow=True); D.line(s, 4.4, 3.0, 3.5, 3.0, color="red", w=5, arrow=True)
D.text(s, 0.6, 1.2, 4.8, 0.4, "동물세포: 수축 고리", size=16, color="navy", bold=True, align="c")
D.text(s, 0.6, 4.6, 4.8, 1.8, "미세섬유 + 미오신 → 고리가 수축해 **고랑** 형성 → 세포가 잘록해지며 갈라짐", size=14, color="gray")
D.box(s, 7.4, 1.8, 3.6, 2.4, "", fill="palgr", line="green", shape="rect")
for k in range(5):
    D.circle(s, 9.2, 2.15 + k * 0.4, 0.14, fill="sky", line="teal")
D.line(s, 9.2, 1.85, 9.2, 4.15, color="green", w=2, dash=True)
D.text(s, 6.6, 1.2, 5.2, 0.4, "식물세포: 세포판", size=16, color="navy", bold=True, align="c")
D.text(s, 6.6, 4.6, 5.2, 1.8, "Golgi체 소낭이 분열면에 모여 융합 → **세포판** → 새 세포벽 (세포벽 때문에 조일 수 없음)", size=14, color="gray")

# ================================================================== 4 감수분열
D.section("4", "감수분열", "염색체 수를 반으로, 다양성을 만들다")

s = D.slide("감수분열 개관: 복제 1회, 분열 2회", kicker="6.6 감수분열")
cell(s, 1.8, 2.8, 1.2, "palgr", "green")
chrom(s, 1.5, 2.8, "red", 0.9); chrom(s, 2.1, 2.8, "navy", 0.9)
D.text(s, 0.5, 4.2, 2.6, 0.4, "2n (복제 후)", size=12, align="c", bold=True)
D.line(s, 3.2, 2.8, 4.3, 2.8, color="red", w=3.5, arrow=True); D.text(s, 3.1, 2.2, 1.6, 0.4, "감수 I", size=13, color="red", bold=True, align="c")
for i, c in enumerate(["red", "navy"]):
    cell(s, 5.4, 1.9 + i * 1.8, 0.7, "sky", "teal"); chrom(s, 5.4, 1.9 + i * 1.8, c, 0.6)
D.text(s, 4.5, 4.7, 1.8, 0.4, "n (복제된 상태)", size=11, align="c")
D.line(s, 6.3, 2.8, 7.4, 2.8, color="red", w=3.5, arrow=True); D.text(s, 6.2, 2.2, 1.6, 0.4, "감수 II", size=13, color="red", bold=True, align="c")
for i, c in enumerate(["red", "red", "navy", "navy"]):
    cell(s, 8.6, 1.3 + i * 1.1, 0.45, "sky", "teal"); chrom(s, 8.6, 1.3 + i * 1.1, c, 0.35, dbl=False)
D.text(s, 7.9, 5.4, 2.0, 0.4, "n × 4", size=13, bold=True, align="c")
D.callout(s, 10.0, 1.5, 2.75, 3.6, "핵심", "DNA 복제는 S기에 **한 번**.\n핵분열은 **두 번**.\n결과: 반수체 4개, 서로 유전적으로 다름.", size=14)

s = D.slide("감수분열 I vs 체세포분열 vs 감수분열 II", kicker="6.6 비교")
D.table(s, 0.6, 1.6, 12.15, ["", "체세포분열", "감수분열 I", "감수분열 II"], [
    ["상동염색체 쌍", "쌍을 이루지 않음", "전기 I에서 쌍을 이룸 (교차)", "-"], ["중기의 배열", "개별 염색체가 적도면에", "상동염색체 **쌍**이 적도면에", "개별 염색체"],
    ["후기에 분리되는 것", "자매염색분체", "상동염색체 (중심절 분리 없음)", "자매염색분체"], ["결과", "2n × 2", "n (복제됨) × 2", "n × 4"]], widths=[2.6, 3.1, 3.8, 2.65], size=13, rowh=0.6)
D.callout(s, 0.6, 5.7, 12.15, 1.3, "염색체 수가 줄어드는 곳", "**감수분열 I**의 후기 I. 감수분열 II는 염색체 수가 그대로인 체세포분열과 같은 과정이다.", size=16)

s = D.slide("독립분리: 무작위 정렬", kicker="6.6 다양성 1")
for k, (a, b) in enumerate([(("red", "navy"), ("navy", "red")), (("red", "navy"), ("red", "navy"))]):
    x0 = 0.8 + k * 6.3
    D.text(s, x0, 1.5, 5.5, 0.4, "경우 " + ["A", "B"][k], size=15, color="navy", bold=True)
    D.box(s, x0, 2.0, 5.5, 3.0, "", fill="paleg", line="gold", shape="oval")
    D.line(s, x0 + 0.4, 3.5, x0 + 5.1, 3.5, color="gray", w=1.5, dash=True)
    for j, (cu, cd) in enumerate([a, b]):
        xx = x0 + 1.8 + j * 1.8
        chrom(s, xx, 3.1, cu, 0.5); chrom(s, xx, 3.9, cd, 0.5)
D.text(s, 0.8, 5.3, 11.9, 0.5, "중기 I에서 어느 쪽이 위로 가는지는 쌍마다 무작위 → 서로 다른 배우자 조합", size=16, color="navy", bold=True)
D.callout(s, 0.8, 6.0, 11.9, 1.0, "계산", "n쌍이면 2ⁿ가지 조합. 사람(n = 23)은 2²³ ≈ 800만 가지 (교차 이전의 값).", size=14)

s = D.slide("교차: 비자매 염색분체 사이의 교환", kicker="6.6 다양성 2")
D.text(s, 0.6, 1.4, 5.5, 0.4, "전기 I: 상동염색체가 쌍을 이룸", size=14, color="navy", bold=True)
for dx, c in [(0, "red"), (0.5, "red"), (1.3, "navy"), (1.8, "navy")]:
    D.line(s, 1.5 + dx, 2.0, 1.5 + dx, 4.3, color=c, w=6)
D.line(s, 2.0, 3.0, 2.8, 3.4, color="gray", w=2, dash=True)
D.circle(s, 2.4, 3.2, 0.15, fill="gold")
D.text(s, 1.5, 4.5, 2.6, 0.4, "교차점 (chiasma)", size=11, color="gold", bold=True, align="c")
D.line(s, 4.0, 3.2, 5.2, 3.2, color="red", w=3.5, arrow=True)
D.text(s, 5.4, 1.4, 5.5, 0.4, "교차 후: 재조합 염색분체", size=14, color="navy", bold=True)
for dx, parts in [(0, ("red", "red")), (0.5, ("red", "navy")), (1.3, ("navy", "red")), (1.8, ("navy", "navy"))]:
    D.line(s, 6.2 + dx, 2.0, 6.2 + dx, 3.1, color=parts[0], w=6)
    D.line(s, 6.2 + dx, 3.1, 6.2 + dx, 4.3, color=parts[1], w=6)
D.bullets(s, 0.6, 5.0, 12.1, 2.0, [
    "교차는 **자매가 아닌** 염색분체 사이에서 일어난다 (X자의 부착점 = 교차점)",
    "끊어졌다 다시 이어져 어느 부모 것도 아닌 **재조합 염색분체**가 생긴다",
    "독립분리 + 교차 → 한 개체가 만드는 배우자 사이의 엄청난 다양성",
], size=16, gap=8)

# ================================================================== 5 이상과 조절
D.section("5", "염색체 이상과 조절", "비분리 · 배수성 · CDK · 암")

s = D.slide("비분리와 이수성", kicker="6.7 염색체 수 이상")
D.table(s, 0.6, 1.6, 7.3, ["비분리 시기", "분리 안 된 것", "결과"], [
    ["감수분열 I (후기 I)", "상동염색체 쌍", "배우자 4개 모두 이상 (n+1 ×2, n−1 ×2)"], ["감수분열 II (후기 II)", "자매염색분체", "배우자 4개 중 2개만 이상"], ["체세포분열", "자매염색분체", "딸세포 2개 모두 이상"]], widths=[2.4, 2.2, 2.7], size=12, rowh=0.6)
D.callout(s, 8.2, 1.6, 4.55, 2.5, "이수성(aneuploidy)", "염색체 사본 수가 정상과 다른 상태\n삼염색체성 (2n+1), 일염색체성 (2n−1)", size=14)
D.bullets(s, 0.6, 5.4, 12.1, 1.7, [
    "사람 수정란의 **10~30%**가 이수성 — 대부분의 배아는 생존 못함",
    "13·16·18·21번 삼염색체성만 출생 가능, **장기 생존은 21번 삼염색체성(다운증후군)**",
], size=16, gap=9)

s = D.slide("배수성: 염색체 한 벌 전체의 이상", kicker="6.7 배수체")
D.table(s, 0.6, 1.6, 7.3, ["원인", "설명"], [
    ["방추사 미형성", "염색체가 분리되지 못하고 한 세포에 남음"], ["세포질분열 실패", "두 핵이 한 세포에 존재"], ["감수분열 오류", "이배체 배우자가 생성됨"], ["다수정", "여러 정자가 한 난자에 수정"]], widths=[2.4, 4.9], size=14, rowh=0.7)
D.callout(s, 8.2, 1.6, 4.55, 2.5, "배수체(polyploid)", "3n, 4n 또는 그 이상\n동물에서는 대개 치명적, 식물에서는 흔함", size=14)
D.text(s, 0.6, 5.2, 12.1, 1.2, "식물의 배수체: 밀, 바나나, 딸기 등 — **잡종 식물**을 만들 때 유용", size=17, color="navy", bold=True)

s = D.slide("CDK와 사이클린이 주기를 이끈다", kicker="6.8 주기 조절")
D.box(s, 0.8, 2.0, 2.4, 1.2, "CDK\n(불활성)", fill="lgray", line="gray", size=16, bold=True)
D.text(s, 3.3, 2.3, 0.8, 0.6, "+", size=30, align="c")
D.box(s, 4.2, 2.0, 2.4, 1.2, "사이클린", fill="paleg", line="gold", size=16, bold=True)
D.line(s, 6.7, 2.6, 7.7, 2.6, color="red", w=3.5, arrow=True)
D.box(s, 7.8, 2.0, 2.6, 1.2, "활성 CDK\n→ 표적 인산화", fill="palgr", line="green", size=15, bold=True)
D.line(s, 10.5, 2.6, 11.4, 2.6, color="red", w=3.5, arrow=True)
D.box(s, 11.4, 2.0, 1.35, 1.2, "다음\n단계", fill="sky", line="teal", size=13, bold=True)
x0, y0, W, H = 0.9, 6.3, 7.5, 1.9
D.line(s, x0, y0, x0, y0 - H, color="gray", w=2, arrow=True); D.line(s, x0, y0, x0 + W, y0, color="gray", w=2, arrow=True)
D.poly(s, [(x0 + t * W / 80, y0 - 0.1 - H * 0.8 * max(0, _m.sin(_m.pi * ((t % 40) / 40)) ** 3)) for t in range(0, 81)], color="orange", w=3)
D.text(s, 0.9, 3.8, 6.5, 0.4, "사이클린 농도의 주기적 변동 → CDK 활성이 켜지고 꺼짐", size=13, color="gray")
D.bullets(s, 8.8, 3.7, 3.95, 3.2, ["각 CDK는 **고유한 사이클린**을 가짐", "사이클린은 필요한 시기에만 합성", "CDK = 표적을 인산화하는 효소"], size=13, gap=8)

s = D.slide("확인점: 문제가 있으면 주기를 멈춘다", kicker="6.8 확인점")
D.text(s, 0.6, 1.4, 4, 0.4, "", size=10)
labels = [("G1 확인점\n(제한점)", "DNA 손상", 0.8), ("S 확인점", "불완전한 복제, DNA 손상", 3.9), ("G2 확인점", "DNA 손상", 7.0), ("M 확인점", "방추사에 붙지 않은 염색체", 10.1)]
for t, c, x in labels:
    D.box(s, x, 2.0, 2.7, 1.0, t, fill="palr", line="red", size=15, bold=True)
    D.box(s, x, 3.0, 2.7, 1.0, c, fill="lgray", size=13)
D.line(s, 0.8, 4.6, 12.8, 4.6, color="gray", w=3, arrow=True)
D.text(s, 0.6, 4.7, 12, 0.4, "G1 → S → G2 → M", size=14, color="gray", align="c")
D.callout(s, 0.8, 5.4, 11.95, 1.5, "작동", "문제가 감지되면 CDK 활성이 억제되어 주기가 정지 → 수리할 시간을 번다. 수리가 불가능하면 세포사멸로 유도된다.", size=15)

s = D.slide("괴사와 세포사멸 (apoptosis)", kicker="6.9 세포의 죽음")
D.box(s, 0.6, 1.6, 5.9, 3.4, "", fill="palr", line="red", shape="round")
D.text(s, 0.8, 1.65, 5.5, 0.5, "괴사 (necrosis)", size=18, color="red", bold=True)
D.text(s, 0.8, 2.2, 5.5, 2.7, "손상, 영양·산소·물 부족\n내용물이 세포 밖으로 **방출**\n→ **염증** 유발", size=15)
D.box(s, 6.85, 1.6, 5.9, 3.4, "", fill="palgr", line="green", shape="round")
D.text(s, 7.05, 1.65, 5.5, 0.5, "세포사멸 (apoptosis)", size=18, color="green", bold=True)
D.text(s, 7.05, 2.2, 5.5, 2.7, "유전적으로 예정된 과정\nDNA 조각 → **수포**로 분해\n식세포가 처리, 나머지는 리소좀에서 재활용 → **염증 없음**", size=15)
D.table(s, 0.6, 5.2, 12.15, ["세포사멸을 시작하는 이유"], [["기능 상실 · 개체에 불필요(발생 중 물갈퀴 제거) · 헤이플릭 한계 도달 · 감염에 대한 반응"]], widths=[12.15], size=14, rowh=0.55)

s = D.slide("암: 조절 장치의 고장", kicker="6.9 암")
D.text(s, 0.6, 1.4, 12, 0.6, "원인: DNA 돌연변이 → 외부 분열 신호 없이도 제한 없이 분열", size=18, color="red", bold=True)
D.table(s, 0.6, 2.2, 12.15, ["정상", "암세포에서의 고장"], [
    ["활성화에 사이클린이 필요한 CDK", "사이클린 없이도 활성인 CDK"], ["분열 신호가 있을 때만 만들어지는 사이클린", "신호가 없어도 만들어지는 사이클린"],
    ["이상이 있으면 주기를 멈추는 확인점 단백질", "더 이상 정지시키지 못하는 확인점 단백질"], ["이상 세포를 제거하는 세포사멸", "작동하지 않는 세포사멸 기작"]], widths=[5.9, 6.25], size=14, rowh=0.65)
D.text(s, 0.6, 6.5, 12.1, 0.9, "다음 강의(유전과 DNA)에서 돌연변이가 생기고 전달되는 원리를 이어서 다룬다.", size=15, color="gray")

D.slide("핵심 정리", [
    "무성생식은 **클론**, 유성생식은 **감수분열 + 수정**으로 다양성. 2n ↔ n, 생활사 3유형",
    "원핵생물은 **이분법**(ori → ter, Z 고리). 진핵세포는 **G1 → S → G2 → M**, DNA는 히스톤과 염색질을 이룸",
    "체세포분열: 전·전중·중·후·말기 → 동일한 2n 두 개. 동물은 수축 고리, 식물은 **세포판**",
    "감수분열: 복제 1회 · 분열 2회 → n 4개. **독립분리**와 **교차**가 다양성을 만든다",
    "**비분리** → 이수성(다운증후군 = 21번 삼염색체성), 세포질분열 오류 → **배수성**",
    "**CDK-사이클린**이 주기를 이끌고 **확인점**이 감시. 세포사멸은 계획된 죽음, **암**은 이 조절의 고장",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L06.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
