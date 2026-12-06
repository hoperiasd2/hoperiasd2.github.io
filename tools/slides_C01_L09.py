#!/usr/bin/env python3
"""C01-L09 슬라이드: 유전자 발현의 조절과 유전체 (교재 10~11장). 도식은 모두 직접 그린 도형."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L09", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line


def operon(s, x, y, rep_on, ind=None, label=""):
    """오페론 도식: P, O, 구조유전자 3개."""
    D.line(s, x, y + 0.45, x + 8.4, y + 0.45, color="navy", w=4)
    D.box(s, x + 0.2, y, 1.2, 0.9, "프로모터", fill="gold", line="gold", size=11, bold=True, shape="rect")
    D.box(s, x + 1.5, y, 1.2, 0.9, "작동자", fill="palr", line="red", size=11, bold=True, shape="rect")
    for i, g in enumerate(["유전자 1", "유전자 2", "유전자 3"]):
        D.box(s, x + 2.9 + i * 1.8, y, 1.7, 0.9, g, fill="sky", line="teal", size=11, shape="rect")


D.cover("일반생물학 · 제9강", "유전자 발현의 조절과\n유전체",
        "원핵·진핵 조절 · 후생유전 · RNA와 단백질 조절 · 염기서열 결정 · 유전체학 · 인간 유전체", "Principles of Life 10~11장 범위")

D.slide("학습 목표", [
    "발현 조절의 **이유와 단계**, 유도·억제·구성 유전자, **양성/음성조절**을 설명한다",
    "**시그마 인자, lac·trp 오페론**과 바이러스의 조절 전략을 설명한다",
    "진핵의 **전사 조절**, **히스톤·DNA 메틸화**, **후생유전·X 불활성화**를 설명한다",
    "선택적 이어맞추기, **miRNA**, 번역 조절, **유비퀴틴-프로테아솜**을 설명한다",
    "**생어·고효율 염기서열 결정**, 유전체학·전사체·단백질체·대사체, **CRISPR-Cas9**를 설명한다",
    "원핵·진핵·**인간 유전체**의 구성과 SNP·개인 유전체학을 설명한다",
], kicker="OBJECTIVES", size=21)

D.section("1", "원핵생물과 바이러스의 조절", "필요할 때만 발현")

s = D.slide("왜, 어디서 조절하는가", kicker="10.1 조절의 원리")
D.table(s, 0.6, 1.5, 6.2, ["유전자 종류", "특징"], [["구성유전자", "항상 일정하게 발현 (세포유지)"], ["유도유전자", "유도물질이 있으면 켜짐"], ["억제유전자", "억제인자가 있으면 꺼짐"]], widths=[2.2, 4.0], size=14, rowh=0.6)
steps = ["전사 전\n(염색질)", "전사", "전사 후\n(RNA 가공)", "번역", "번역 후"]
for i, t in enumerate(steps):
    D.box(s, 0.6 + i * 2.45, 4.0, 2.2, 0.95, t, fill="sky" if i != 1 else "gold", line="teal", size=13, bold=True)
    if i < 4:
        D.line(s, 2.85 + i * 2.45, 4.45, 3.05 + i * 2.45, 4.45, color="red", w=3, arrow=True)
D.callout(s, 7.1, 1.5, 5.65, 2.0, "에너지 경제", "전사 단계에서 막으면 RNA 합성·번역·단백질 가공 자원을 모두 아낀다.", size=14)
D.text(s, 0.6, 5.2, 12.1, 1.6, "5단계 모두에서 조절 가능 → 조절 인자끼리 서로 영향 = **조절 네트워크**", size=16, color="navy")

s = D.slide("음성조절 vs 양성조절", kicker="10.2 전사 인자")
D.line(s, 0.8, 2.9, 5.8, 2.9, color="navy", w=4)
D.box(s, 1.0, 2.5, 1.1, 0.8, "프로모터", fill="gold", line="gold", size=10, bold=True, shape="rect")
D.box(s, 2.3, 2.5, 3.2, 0.8, "유전자", fill="sky", line="teal", size=12, shape="rect")
D.box(s, 1.1, 1.6, 1.1, 0.7, "억제인자", fill="red", line="red", size=11, color="white", bold=True, shape="round")
D.text(s, 0.8, 3.6, 5.2, 1.5, "**음성조절**\n억제인자가 결합 → RNA 중합효소 차단 → 전사 ↓", size=14)
D.line(s, 7.3, 2.9, 12.3, 2.9, color="navy", w=4)
D.box(s, 7.5, 2.5, 1.1, 0.8, "프로모터", fill="gold", line="gold", size=10, bold=True, shape="rect")
D.box(s, 8.8, 2.5, 3.2, 0.8, "유전자", fill="sky", line="teal", size=12, shape="rect")
D.box(s, 7.3, 1.6, 1.2, 0.7, "활성인자", fill="green", line="green", size=11, color="white", bold=True, shape="round")
D.text(s, 7.3, 3.6, 5.2, 1.5, "**양성조절**\n활성인자가 결합 → 중합효소 모집 → 전사 ↑", size=14)
D.callout(s, 0.6, 5.3, 12.15, 1.6, "DNA 결합 영역", "전사 인자는 특정 서열과 모양·화학적으로 맞는 DNA 결합 영역을 가지며, 결합이 시작되면 유도 적합으로 형태가 변한다.", size=14)

s = D.slide("시그마 인자: 프로모터 선택 스위치", kicker="10.3 원핵 전사")
D.table(s, 0.6, 1.5, 7.2, ["시그마 인자", "조건", "켜지는 유전자"], [["σ⁷⁰", "정상 성장", "세포유지 유전자"], ["σ³²", "고온 노출", "열충격 유전자"], ["그 외", "기아, 질소 부족", "해당 스트레스 반응 유전자"]], widths=[1.8, 2.5, 2.9], size=14, rowh=0.65)
D.circle(s, 10.5, 2.6, 0.7, fill="palr", line="red", text="RNA\n중합효소", size=11, bold=True)
D.box(s, 9.5, 3.9, 1.2, 0.5, "σ⁷⁰", fill="sky", line="teal", size=13, bold=True)
D.box(s, 11.0, 3.9, 1.2, 0.5, "σ³²", fill="palo", line="orange", size=13, bold=True)
D.callout(s, 0.6, 4.9, 8.5, 2.0, "핵심", "시그마 인자가 바뀌면 **한꺼번에 다른 유전자 집합**이 발현된다. 파지도 새 시그마 인자를 만들어 숙주 프로모터 대신 자신의 프로모터를 읽게 한다.", size=15)

s = D.slide("lac 오페론: 젖당이 있을 때만 켜짐", kicker="10.4 유도성 · 음성조절")
operon(s, 0.5, 1.7, True)
D.text(s, 0.6, 2.85, 1.6, 0.4, "젖당 없음", size=14, bold=True, color="red")
D.box(s, 2.2, 3.0, 1.2, 0.8, "억제인자", fill="red", line="red", size=11, color="white", bold=True)
D.line(s, 2.8, 3.0, 2.8, 2.65, color="red", w=3, arrow=True)
D.text(s, 4.0, 3.0, 4.8, 0.8, "작동자에 결합 → RNA 중합효소 차단 → 전사 ✗", size=13)
D.text(s, 0.6, 4.2, 1.6, 0.4, "젖당 있음", size=14, bold=True, color="green")
D.box(s, 2.2, 4.3, 1.4, 0.8, "억제인자 +\n알로락토오스", fill="palgr", line="green", size=10, bold=True)
D.text(s, 4.0, 4.3, 4.8, 0.8, "억제인자가 떨어짐 → RNA 중합효소 이동 → 전사 ✓", size=13)
D.callout(s, 9.2, 1.6, 3.55, 3.6, "구성", "**조절유전자**: 억제인자를 암호화\n**작동자**: 억제인자 결합 부위\n**구조유전자**: 젖당 대사 효소 3개", size=12)
D.callout(s, 0.6, 5.6, 12.15, 1.3, "유도성", "분해할 기질(젖당)이 있을 때만 효소를 만든다: 기질이 억제인자를 불활성화.", size=14)

s = D.slide("trp 오페론: 트립토판이 충분하면 꺼짐", kicker="10.4 억제성 · 음성조절")
operon(s, 0.5, 1.7, False)
D.text(s, 0.6, 2.85, 2.5, 0.4, "트립토판 부족", size=14, bold=True, color="green")
D.text(s, 3.2, 2.85, 8.0, 0.8, "억제인자 단독으로는 작동자에 결합 못 함 → 전사 ✓ (효소 합성)", size=13)
D.text(s, 0.6, 3.9, 2.5, 0.4, "트립토판 충분", size=14, bold=True, color="red")
D.box(s, 3.2, 3.8, 1.5, 0.7, "억제인자", fill="red", line="red", size=11, color="white", bold=True)
D.text(s, 4.75, 3.85, 0.5, 0.6, "+", size=20, align="c")
D.box(s, 5.3, 3.8, 1.6, 0.7, "트립토판\n(보조억제인자)", fill="palo", line="orange", size=9, bold=True)
D.text(s, 7.2, 3.8, 5.5, 0.8, "→ 작동자에 결합 → 전사 ✗", size=14)
D.table(s, 0.6, 5.0, 12.15, ["", "lac", "trp"], [["유형", "유도성(분해)", "억제성(합성)"], ["신호", "알로락토오스가 억제인자를 떼어 냄", "트립토판이 억제인자를 활성화"]], widths=[1.8, 5.2, 5.15], size=13, rowh=0.5)

s = D.slide("바이러스의 조절 전략", kicker="10.5 파지")
D.box(s, 0.6, 1.6, 5.9, 2.3, "", fill="palr", line="red", shape="round")
D.text(s, 0.8, 1.65, 5.5, 0.4, "용균 주기", size=16, color="red", bold=True)
D.bullets(s, 0.8, 2.15, 5.5, 1.7, ["숙주가 바로 비리온 생산", "세포가 터지며 방출", "초기 유전자 → 숙주 전사 차단, 복제 시작"], size=13, gap=5)
D.box(s, 6.85, 1.6, 5.9, 2.3, "", fill="palgr", line="green", shape="round")
D.text(s, 7.05, 1.65, 5.5, 0.4, "용원 주기", size=16, color="green", bold=True)
D.bullets(s, 7.05, 2.15, 5.5, 1.7, ["바이러스 유전체가 숙주 염색체에 삽입", "숙주 DNA와 함께 복제"], size=13, gap=5)
D.table(s, 0.6, 4.3, 12.15, ["숙주 유전자를 막는 방법", "원리"], [["새 시그마 인자", "RNA 중합효소가 세균 프로모터 대신 파지 중기·후기 프로모터 인식"], ["숙주 RNA 분해", "번역되기 전에 분해"], ["DNA 분해효소", "숙주 염색체 분해"]], widths=[3.2, 8.95], size=13, rowh=0.55)

D.section("2", "진핵생물의 조절", "전사 장치에서 염색질까지")

s = D.slide("진핵생물의 전사 개시", kicker="10.6 기본전사기구")
D.line(s, 0.8, 4.2, 12.3, 4.2, color="navy", w=4)
D.box(s, 4.0, 3.85, 1.4, 0.7, "TATA 상자", fill="gold", line="gold", size=12, bold=True, shape="rect")
D.box(s, 5.5, 3.85, 3.0, 0.7, "유전자", fill="sky", line="teal", size=12, shape="rect")
D.box(s, 0.9, 3.85, 1.4, 0.7, "증폭자", fill="palgr", line="green", size=12, bold=True, shape="rect")
D.box(s, 10.2, 3.85, 1.4, 0.7, "침묵자", fill="palr", line="red", size=12, bold=True, shape="rect")
D.circle(s, 4.7, 3.1, 0.35, fill="orange", text="IID", size=9, color="white", bold=True)
D.circle(s, 5.6, 2.9, 0.5, fill="palr", line="red", text="Pol II", size=10, bold=True)
D.box(s, 1.5, 2.6, 1.9, 0.6, "특이적 전사인자", fill="green", line="green", size=10, color="white", bold=True)
D.line(s, 3.4, 2.9, 5.0, 2.7, color="green", w=2, arrow=True)
D.text(s, 2.6, 2.1, 2.5, 0.4, "매개자 복합체", size=12, color="gray")
D.callout(s, 0.6, 5.0, 12.15, 1.9, "순서", "① 보편적 전사인자(TFIID가 TATA 상자에) → 구조 변화 → ② 전사복합체 → ③ RNA 중합효소 II 결합. 중합효소 + 보편적 전사인자 = **기본전사기구**. 먼 곳의 결합 부위는 전사를 늘리면 증폭자, 줄이면 침묵자.", size=13)

s = D.slide("뉴클레오솜과 히스톤 변형", kicker="10.7 염색질")
D.circle(s, 3.0, 2.9, 1.0, fill="palv", line="violet", text="히스톤\n(+)", size=13, bold=True)
D.poly(s, [(2.0 + 0.04 * i, 2.9 + 0.7 * __import__("math").sin(i * 0.4)) for i in range(0, 62)], color="navy", w=3)
D.text(s, 0.7, 4.3, 4.6, 0.8, "DNA(−)가 양전하 히스톤에 감김 = 뉴클레오솜", size=13, color="gray")
D.box(s, 6.0, 1.7, 3.4, 1.0, "아세틸기 부착\n전하 중화", fill="palgr", line="green", size=13, bold=True)
D.line(s, 9.5, 2.2, 10.1, 2.2, color="red", w=3, arrow=True)
D.box(s, 10.2, 1.7, 2.55, 1.0, "느슨 → 전사 ↑", fill="palgr", line="green", size=13, bold=True)
D.text(s, 6.0, 3.0, 6.7, 0.8, "히스톤 아세틸전달효소(HAT)가 꼬리의 양전하 아미노산에 아세틸기를 붙임", size=12, color="gray")
D.callout(s, 0.6, 5.2, 12.15, 1.7, "접근성이 곧 조절", "DNA가 포장되어 있어 접근 정도 자체가 조절 수단이다. 변형은 딸세포에 전달될 수 있으므로 후생적(epigenetic)이다.", size=15)

s = D.slide("DNA 메틸화와 후생유전", kicker="10.7 CpG")
D.box(s, 0.7, 1.7, 3.6, 0.8, "C → 5-메틸시토신 (CpG)", fill="palv", line="violet", size=13, bold=True)
D.text(s, 0.7, 2.6, 3.8, 0.9, "DNA 메틸전달효소가 촉매\n탈메틸효소가 되돌림", size=12, color="gray")
D.line(s, 4.4, 2.1, 5.2, 2.1, color="red", w=3, arrow=True)
D.box(s, 5.3, 1.7, 3.2, 0.8, "CpG 섬 메틸화", fill="palr", line="red", size=13, bold=True)
D.line(s, 8.6, 2.1, 9.4, 2.1, color="red", w=3, arrow=True)
D.box(s, 9.5, 1.7, 3.25, 0.8, "억제 단백질 결합 → 침묵", fill="palr", line="red", size=12, bold=True)
D.table(s, 0.6, 3.7, 6.1, ["염색질", "특징"], [["진정염색질", "풀림, 연한 염색, 전사 활발"], ["이질염색질", "응집, 진한 염색, 더 메틸화, 전사 ✗"]], widths=[1.9, 4.2], size=13, rowh=0.7)
D.callout(s, 7.0, 3.7, 5.75, 3.2, "유지 메틸전달효소", "복제 후 새 가닥에 메틸화를 복원 → **메틸화 패턴이 딸세포에 전달**. 서열은 그대로이므로 돌연변이와 구별해 **후생적 변화**라 한다.", size=14)

s = D.slide("X 염색체 불활성화", kicker="10.7 바소체")
D.circle(s, 2.2, 2.6, 0.9, fill="lgray", line="gray")
D.text(s, 1.2, 2.4, 2.0, 0.5, "배아 세포", size=13, align="c", bold=True)
D.line(s, 3.2, 2.2, 4.3, 1.8, color="red", w=3, arrow=True)
D.line(s, 3.2, 3.0, 4.3, 3.4, color="red", w=3, arrow=True)
D.circle(s, 5.2, 1.8, 0.8, fill="palo", line="orange", text="Xᴮ 켜짐\nXᵇ 꺼짐", size=10, bold=True)
D.circle(s, 5.2, 3.4, 0.8, fill="lgray", line="gray", text="Xᴮ 꺼짐\nXᵇ 켜짐", size=10, bold=True)
D.text(s, 6.4, 1.6, 4.5, 0.8, "→ 주황 털 세포 무리", size=14, color="orange", bold=True)
D.text(s, 6.4, 3.2, 4.5, 0.8, "→ 검은 털 세포 무리", size=14, bold=True)
D.table(s, 0.6, 4.7, 12.15, ["핵심", "내용"], [["불활성화", "발생 초기 각 세포에서 X 하나가 무작위로 응축 (바소체)"], ["자손 세포", "같은 X를 불활성 상태로 유지 → 같은 쪽이 켜진 세포끼리 모임"], ["결과", "대립유전자가 이형접합인 암컷 고양이의 반점 무늬"]], widths=[2.2, 9.95], size=13, rowh=0.5)

s = D.slide("전사 후 조절 ① 선택적 이어맞추기", kicker="10.8 RNA 수준")
D.text(s, 0.6, 1.4, 6, 0.4, "1개 유전자 → 여러 mRNA → 여러 단백질", size=15, bold=True, color="navy")
for i, c in enumerate(["palgr", "palgr", "palgr", "palgr"]):
    D.box(s, 0.8 + i * 1.5, 2.0, 1.3, 0.7, f"엑손 {i+1}", fill=c, line="gray", size=12, shape="rect")
D.line(s, 3.0, 2.8, 2.2, 3.4, color="red", w=2, arrow=True)
D.line(s, 3.8, 2.8, 5.5, 3.4, color="red", w=2, arrow=True)
D.box(s, 0.8, 3.5, 3.4, 0.7, "엑손 1 + 2 + 4", fill="sky", line="teal", size=13, bold=True)
D.box(s, 4.5, 3.5, 3.4, 0.7, "엑손 1 + 3 + 4", fill="palo", line="orange", size=13, bold=True)
D.callout(s, 8.4, 1.6, 4.35, 2.6, "예", "초파리 **Sxl** 유전자는 암컷과 수컷에서 다르게 이어맞추기된다. 사람의 mRNA 종류는 유전자 수보다 훨씬 많다.", size=13)
D.callout(s, 0.6, 4.7, 12.15, 2.2, "의미", "실수일 수도 있지만 한 유전자에서 **기능이 다른 단백질 집단**을 만드는 의도적 기작이기도 하다.", size=15)

s = D.slide("전사 후 조절 ② miRNA와 번역 조절", kicker="10.8 RNA 수준")
for i, t in enumerate(["miRNA 전구체", "두 가닥으로 접힘", "가공 → 단일가닥", "단백질 복합체가 표적 mRNA로 인도", "번역 억제·분해"]):
    D.box(s, 0.5 + i * 2.5, 1.7, 2.3, 0.95, t, fill="sky" if i < 4 else "palr", line="teal", size=11, bold=True)
    if i < 4:
        D.line(s, 2.8 + i * 2.5, 2.15, 3.0 + i * 2.5, 2.15, color="red", w=3, arrow=True)
D.text(s, 0.6, 2.9, 12, 0.5, "예: 예쁜꼬마선충 lin-4 miRNA(22 nt)가 lin-14 mRNA에 결합 → lin-14 발현 억제", size=13, color="gray")
D.table(s, 0.6, 3.6, 12.15, ["번역 조절", "내용"], [["상보적 RNA", "miRNA, 안티센스 RNA가 mRNA에 결합"], ["5′ 모자", "변형되지 않은 GTP 모자는 번역 ✗"], ["단백질 결합", "예: 철 부족 시 억제인자가 페리틴 mRNA에 결합 → 철 저장 단백질 ✗"]], widths=[2.4, 9.75], size=13, rowh=0.6)

s = D.slide("단백질의 수명: 유비퀴틴-프로테아솜", kicker="10.9 번역 후")
D.box(s, 0.8, 2.0, 2.2, 0.9, "표적 단백질", fill="sky", line="teal", size=14, bold=True)
D.line(s, 3.1, 2.45, 4.2, 2.45, color="red", w=3, arrow=True)
D.box(s, 4.3, 2.0, 3.0, 0.9, "+ 유비퀴틴 (리신)", fill="palo", line="orange", size=13, bold=True)
D.line(s, 7.4, 2.45, 8.5, 2.45, color="red", w=3, arrow=True)
D.box(s, 8.6, 2.0, 2.0, 0.9, "폴리유비퀴틴", fill="palo", line="orange", size=12, bold=True)
D.line(s, 10.7, 2.45, 11.2, 2.45, color="red", w=3, arrow=True)
D.circle(s, 12.0, 2.45, 0.7, fill="palr", line="red", text="프로테아솜", size=9, bold=True)
D.callout(s, 0.6, 4.0, 12.15, 2.9, "합성과 분해의 균형", "세포 안의 단백질 양 = 합성 − 분해. 표지된 단백질만 프로테아솜(단백질분해효소 복합체)에서 분해되므로 분해도 조절 수단이다.", size=16)

D.section("3", "유전체 읽기", "염기서열 결정과 유전체학")

s = D.slide("생어 염기서열 결정법", kicker="11.1 연쇄 종결")
D.table(s, 0.6, 1.5, 6.5, ["요소", "역할"], [["주형 DNA + 프라이머", "합성 출발"], ["dNTP", "정상 연장"], ["형광 ddNTP", "끼면 3′–OH가 없어 합성 종료"], ["결과", "길이가 다른 종결 산물 + 끝 염기의 색"]], widths=[2.6, 3.9], size=13, rowh=0.65)
cols = ["palr", "palgr", "sky", "palo", "palr", "palv", "palgr", "sky"]
for i, c in enumerate(cols):
    D.box(s, 7.5 + i * 0.6, 1.8 + (7 - i) * 0.0, 0.5, 0.5 + i * 0.18, "", fill=c, line="gray", shape="rect")
D.text(s, 7.5, 3.9, 5.0, 0.5, "길이 순서로 분리 → 색을 읽으면 서열", size=12, color="gray")
D.callout(s, 0.6, 5.4, 12.15, 1.5, "한계와 쓰임", "한 반응에서 300~1,000 염기. 인간 유전체 사업(1990 시작)은 짧은 조각을 많이 읽어 이어 붙였다.", size=15)

s = D.slide("고효율(차세대) 염기서열 결정", kicker="11.1 HTS")
for i, t in enumerate(["DNA를 ~300 bp로 절단", "변성 + 어댑터 부착", "고체 표면에 고정", "PCR 증폭 (군집)", "한 번에 한 뉴클레오티드 합성 + 형광 촬영", "주기 반복 → 색 순서 = 서열"]):
    D.box(s, 0.5 + (i % 3) * 4.2, 1.6 + (i // 3) * 1.6, 3.8, 1.2, t, fill="sky" if i < 4 else "gold", line="teal", size=13, bold=True)
D.callout(s, 0.6, 5.1, 12.15, 1.8, "장점", "완전 자동화. 사람 유전체 전체를 약 1,000달러 수준(3백만 염기당 1달러)으로 읽을 수 있다.", size=16)

s = D.slide("유전체에서 표현형까지", kicker="11.2 오믹스")
for i, (t, d, c) in enumerate([("유전체", "DNA 전체", "sky"), ("전사체", "RNA-seq\n(역전사 → cDNA)", "palgr"), ("단백질체", "2차원 전기영동\n질량분석, 항체", "palo"), ("대사체", "1차·2차\n대사산물", "palv")]):
    D.box(s, 0.6 + i * 3.1, 1.6, 2.8, 1.9, "", fill=c, line="gray", shape="round")
    D.text(s, 0.8 + i * 3.1, 1.7, 2.5, 0.5, t, size=16, bold=True, color="navy", align="c")
    D.text(s, 0.8 + i * 3.1, 2.4, 2.5, 1.0, d, size=12, align="c")
    if i < 3:
        D.line(s, 3.45 + i * 3.1, 2.55, 3.65 + i * 3.1, 2.55, color="red", w=3, arrow=True)
D.table(s, 0.6, 4.0, 12.15, ["분야", "하는 일"], [["기능유전체학", "열린 해독틀(ORF)로 유전자를 찾고 기능 결정"], ["비교유전체학", "종 간 유전자 존재·변화 속도·유전자 순서·계통 관계 비교"]], widths=[2.8, 9.35], size=13, rowh=0.55)
D.text(s, 0.6, 5.7, 12, 1.0, "**전체를 겹쳐 보면** 유전자형과 표현형을 더 포괄적으로 이해할 수 있다.", size=15, color="navy")

s = D.slide("원핵생물 유전체와 메타유전체학", kicker="11.3 원핵")
D.bullets(s, 0.6, 1.5, 6.0, 3.6, ["작고 보통 원형 염색체 1개", "단백질 암호화 부위가 대부분, 인트론 거의 없음", "플라스미드 보유 흔함", "기능은 대장균 실험 또는 서열 유사성으로 추정"], size=14, gap=7)
D.table(s, 6.9, 1.5, 5.85, ["용어", "의미"], [["핵심유전체", "한 종의 모든 균주가 공통으로 가진 유전자"], ["범유전체", "모든 균주의 유전자를 합친 것"], ["메타유전체학", "분리·배양 없이 환경 시료 DNA 직접 분석"]], widths=[1.9, 3.95], size=12, rowh=0.7)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "사례", "200 L 해수에서 바이러스 약 5,000종·세균 약 2,000종. 사람 소화관에는 최소 160종의 세균. 오염 광산 폐수에서 극한 환경의 새 원핵생물.", size=13)

s = D.slide("트랜스포존, 최소 유전체, CRISPR-Cas9", kicker="11.3 유전체 도구")
D.table(s, 0.6, 1.5, 12.15, ["주제", "내용"], [
    ["트랜스포존", "유전체에서 이동하는 DNA. 유전자 중간 삽입 → 유전자 파괴, 조절 영역 삽입 → 발현 세기 변화"],
    ["최소 유전체", "유전자를 하나씩 돌연변이시켜 필수 유전자 확인. 마이코플라즈마 제니탈리움: 단백질 유전자 381개만으로 생존"],
    ["CRISPR-Cas9", "가이드 RNA가 Cas9 핵산 분해효소를 표적 서열로 이끌어 DNA를 절단 → 기능 파악·유전자 편집"]], widths=[2.4, 9.75], size=13, rowh=0.85)
D.box(s, 0.9, 5.0, 3.0, 0.8, "가이드 RNA", fill="gold", line="gold", size=14, bold=True)
D.text(s, 4.0, 5.0, 0.6, 0.8, "+", size=24, align="c")
D.box(s, 4.6, 5.0, 3.0, 0.8, "Cas9", fill="palr", line="red", size=14, bold=True)
D.line(s, 7.8, 5.4, 8.8, 5.4, color="red", w=3, arrow=True)
D.box(s, 8.9, 5.0, 3.85, 0.8, "표적 DNA 절단", fill="sky", line="teal", size=14, bold=True)

D.section("4", "진핵생물과 인간 유전체", "크고 복잡한 유전체")

s = D.slide("모델생물", kicker="11.4 진핵")
D.table(s, 0.6, 1.5, 12.15, ["생물", "특징"], [
    ["효모", "단세포 진핵생물. 유전자의 약 20%만 배지 성장에 필수. 소기관 구획화 → 세균보다 유전자 더 필요"],
    ["예쁜꼬마선충", "약 1 mm, 투명, 약 1,000개 세포. 유전체는 효모의 8배, 단백질 유전자 3배"],
    ["노랑초파리", "복잡한 발생 단계. 배발생 전사인자 유전자가 풍부"],
    ["애기장대", "작은 식물 유전체 (단백질 유전자 약 27,655개). 동물과 이종상동유전자 공유 → 공동조상"]], widths=[2.4, 9.75], size=14, rowh=0.8)
D.text(s, 0.6, 5.5, 12, 1.2, "모델생물: 기르기 쉽고, 유전학 연구에 적합하고, 상위 생물군의 특징을 대표한다.", size=15, color="gray")

s = D.slide("유전자군과 위유전자", kicker="11.4 유전자 중복")
D.box(s, 4.8, 1.5, 3.2, 0.8, "조상 글로빈 유전자", fill="gold", line="gold", size=14, bold=True)
D.line(s, 5.8, 2.4, 3.0, 3.1, color="red", w=3, arrow=True)
D.line(s, 6.4, 2.4, 6.4, 3.1, color="red", w=3, arrow=True)
D.line(s, 7.0, 2.4, 9.8, 3.1, color="red", w=3, arrow=True)
D.text(s, 5.0, 2.55, 1.4, 0.4, "중복", size=12, color="red", bold=True)
D.box(s, 1.5, 3.2, 3.0, 0.8, "α-글로빈", fill="sky", line="teal", size=13, bold=True)
D.box(s, 5.0, 3.2, 3.0, 0.8, "γ-글로빈 (태아)", fill="palo", line="orange", size=13, bold=True)
D.box(s, 8.5, 3.2, 3.5, 0.8, "위유전자(기능 상실)", fill="lgray", line="gray", size=13, bold=True)
D.callout(s, 0.6, 4.5, 12.15, 2.4, "용어", "**동종상동유전자**: 한 종 안에서 중복으로 생김 → **유전자군**. **이종상동유전자**: 서로 다른 종 사이에서 같은 조상에서 유래. 태아의 γ-글로빈은 성인 헤모글로빈보다 산소와 더 강하게 결합한다.", size=14)

s = D.slide("인간 유전체의 구성", kicker="11.5 인간 유전체")
labels = [(1.2, "단백질 암호화", "red"), (39.0, "인트론·조절·RNA 유전자·위유전자", "orange"), (59.8, "유전자간 부위", "gray")]
x = 0.8
for pct, t, c in labels:
    w = 11.0 * pct / 100.0 if pct > 5 else 0.7
    D.box(s, x, 1.8, w, 0.9, "", fill=c, line="white", shape="rect")
    x += w
D.text(s, 0.6, 2.8, 4, 0.5, "■ 암호화 약 1.2%", size=13, color="red", bold=True)
D.text(s, 3.8, 2.8, 4.5, 0.5, "■ 인트론·조절·RNA 유전자·위유전자 약 39%", size=13, color="orange", bold=True)
D.text(s, 8.5, 2.8, 4.2, 0.5, "■ 유전자간 부위 약 60%", size=13, color="gray", bold=True)
D.table(s, 0.6, 3.6, 12.15, ["항목", "값"], [["크기", "약 31억 염기쌍 (반수체)"], ["단백질 유전자", "약 20,000개"], ["반복서열 + 트랜스포존", "유전체의 약 50%"], ["사람 사이 동일", "약 99% (침팬지와도 약 99%)"]], widths=[3.4, 8.75], size=13, rowh=0.5)

s = D.slide("반복 DNA", kicker="11.5 반복서열")
D.table(s, 0.6, 1.5, 12.15, ["구분", "종류", "내용"], [
    ["직렬반복", "말단소체, 중심절", "구조적 역할"],
    ["", "미소부수체(STR)", "1~5 bp 단순 반복. 횟수가 개인마다 달라 유전 → DNA 개인 식별(CODIS)"],
    ["분산반복", "레트로트랜스포존", "RNA 사본 → DNA로 역전사 → 새 위치 삽입 (LTR형 / 비-LTR형)"],
    ["", "DNA 트랜스포존", "RNA 중간체 없이 이동"]], widths=[2.0, 3.2, 6.95], size=13, rowh=0.8)
D.callout(s, 0.6, 5.4, 12.15, 1.5, "의미", "인간 유전체의 절반이 반복서열 — 유전체 크기를 키우는 주된 요인.", size=15)

s = D.slide("SNP, GWAS, 개인 유전체학", kicker="11.5 개인 유전체")
D.box(s, 0.6, 1.5, 4.2, 0.7, "…ACGGTCA…", fill="lgray", line="gray", size=15, bold=True)
D.box(s, 0.6, 2.4, 4.2, 0.7, "…ACGTTCA…", fill="lgray", line="gray", size=15, bold=True)
D.text(s, 0.6, 3.2, 4.4, 0.4, "4번째 자리 G/T = SNP (GG · GT · TT)", size=13, color="red", bold=True)
D.table(s, 5.2, 1.5, 7.55, ["개념", "내용"], [["SNP", "집단에서 한 염기가 변이한 자리. 대부분 두 대립유전자"], ["GWAS", "질병군/대조군의 많은 SNP 비교 → 연관 찾기 (정량 형질에도)"], ["DNA 미세배열", "고체 표면 올리고뉴클레오티드 점에 DNA·RNA 혼성화 → 수십만 SNP 분석"]], widths=[1.9, 5.65], size=11, rowh=0.55)
D.callout(s, 0.6, 5.5, 6.0, 1.4, "개인 유전체학", "수천 개 SNP로 질병 위험 예측.", size=15)
D.callout(s, 6.85, 5.5, 5.9, 1.4, "약리유전체학", "유전자형에 따른 약물 반응 예측 → 암 치료 등에 이용.", size=15)

D.slide("핵심 정리", [
    "발현은 5단계에서 조절, **전사 조절이 가장 경제적**. 음성조절(억제인자)과 양성조절(활성인자)",
    "**lac(유도성)·trp(억제성) 오페론**: 작동자·억제인자·보조억제인자. 시그마 인자로 유전자 집합 전환, 파지는 이를 이용",
    "진핵: **기본전사기구, 증폭자·침묵자**, 히스톤 아세틸화, **CpG 메틸화**, 후생유전, X 불활성화(바소체)",
    "전사 후·번역·번역 후: **선택적 이어맞추기, miRNA**, 번역 억제, **유비퀴틴-프로테아솜**",
    "**생어(ddNTP)** vs **고효율** 서열 결정, 유전체·전사체·단백질체·대사체, 메타유전체학, **CRISPR-Cas9**",
    "인간 유전체: 약 31억 bp, 암호화 1.2%, 반복서열 ~50%. 유전자군, **SNP·GWAS·개인 유전체학**",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L09.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
