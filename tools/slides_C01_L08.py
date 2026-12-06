#!/usr/bin/env python3
"""C01-L08 슬라이드: DNA와 그 기능, DNA에서 단백질로 (교재 8~9장). 도식은 모두 직접 그린 도형."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L08", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line

BC = {"A": "red", "T": "orange", "G": "teal", "C": "violet", "U": "gold"}


def bases(s, x, y, seq, step=0.55, size=0.4, fills=None):
    cm = {"A": "palr", "T": "palo", "G": "sky", "C": "palv", "U": "paleg"}
    for i, b in enumerate(seq):
        D.box(s, x + i * step, y, size, size, b, fill=cm[b], line=BC[b], size=13, bold=True, shape="rect")


D.cover("일반생물학 · 제8강", "DNA와 그 기능,\nDNA에서 단백질로",
        "유전물질 · 이중나선 · 복제 · 돌연변이 · 전사 · RNA 가공 · 유전암호 · 번역", "Principles of Life 8~9장 범위")

D.slide("학습 목표", [
    "DNA가 유전물질임을 보인 **증거**와 **이중나선**의 특징을 설명한다",
    "**반보존적 복제**, 복제 단백질, 선도·지연가닥, **말단소체** 문제를 설명한다",
    "복제 오류의 **교정·불일치 수선**과 점/염색체 **돌연변이**를 구분한다",
    "**중심원리**와 **전사**의 세 단계, 진핵생물 **RNA 가공**을 설명한다",
    "**유전암호**, tRNA, 워블을 설명하고 **번역**을 리보솜 A·P·E 자리로 서술한다",
    "신호서열과 번역 후 변형을 설명한다",
], kicker="OBJECTIVES", size=21)

D.section("1", "DNA: 유전물질과 구조", "증거에서 이중나선까지")

s = D.slide("DNA가 유전물질이라는 증거", kicker="8.1 정황과 실험")
D.box(s, 0.6, 1.5, 5.9, 2.5, "", fill="sky", line="teal", shape="round")
D.text(s, 0.8, 1.55, 5.5, 0.4, "정황적 증거", size=16, color="teal", bold=True)
D.bullets(s, 0.8, 2.0, 5.5, 2.0, ["핵의 염색체에 응축", "S기에 두 배로 증가", "이배체 = 반수체의 2배", "비분열 체세포는 DNA 양이 같고 배우자는 절반"], size=14, gap=4)
D.box(s, 6.85, 1.5, 5.9, 2.5, "", fill="palo", line="orange", shape="round")
D.text(s, 7.05, 1.55, 5.5, 0.4, "실험적 증거", size=16, color="orange", bold=True)
D.bullets(s, 7.05, 2.0, 5.5, 2.0, ["**형질전환**: DNA를 넣으면 형질이 옮겨짐", "**파지 실험**: 세균 안으로 들어가는 것은 DNA만"], size=14, gap=6)
D.callout(s, 0.6, 4.4, 12.15, 2.5, "논리", "유전물질이라면 (1) 염색체에 있고 (2) 복제되어 양이 일정해야 하며 (3) 형질을 다른 개체로 옮길 수 있어야 한다. DNA는 세 조건을 모두 충족했다.", size=16)

s = D.slide("구조를 알아낸 단서들", kicker="8.2 이중나선")
D.box(s, 0.6, 1.5, 3.9, 2.4, "", fill="palgr", line="green", shape="round")
D.text(s, 0.8, 1.55, 3.5, 0.4, "샤가프", size=16, color="green", bold=True)
D.text(s, 0.8, 2.0, 3.5, 1.8, "A = T, G = C\n퓨린 합 = 피리미딘 합\nA ≠ G (비율은 종마다 다름)", size=14)
D.box(s, 4.7, 1.5, 3.9, 2.4, "", fill="palo", line="orange", shape="round")
D.text(s, 4.9, 1.55, 3.5, 0.4, "X선 회절", size=16, color="orange", bold=True)
D.text(s, 4.9, 2.0, 3.5, 1.8, "일정한 굵기의 나선\n염기가 안쪽에 배열된\n두 가닥 사슬", size=14)
D.box(s, 8.8, 1.5, 3.95, 2.4, "", fill="palv", line="violet", shape="round")
D.text(s, 9.0, 1.55, 3.5, 0.4, "물리 모형", size=16, color="violet", bold=True)
D.text(s, 9.0, 2.0, 3.5, 1.8, "왓슨과 크릭이 두 자료를\n맞추어 모형 제작", size=14)
D.table(s, 0.6, 4.3, 12.15, ["구조 특징", "내용"], [["당-인산 골격", "디옥시리보스와 인산만 사용 → 각 가닥의 바깥쪽"], ["역평행", "5′→3′과 3′→5′"], ["염기쌍", "A–T(수소결합 2), G–C(3). 폭 일정"], ["큰 홈 / 작은 홈", "나선의 넓은 쪽 / 좁은 쪽"]], widths=[2.8, 9.35], size=13, rowh=0.45)

s = D.slide("이중나선 직접 그려 보기", kicker="8.2 구조 도식")
D.line(s, 1.0, 2.3, 8.0, 2.3, color="navy", w=5)
D.line(s, 1.0, 4.9, 8.0, 4.9, color="navy", w=5)
D.text(s, 0.4, 2.1, 0.6, 0.4, "5′", size=14, bold=True, color="navy")
D.text(s, 8.05, 2.1, 0.6, 0.4, "3′", size=14, bold=True, color="navy")
D.text(s, 0.4, 4.7, 0.6, 0.4, "3′", size=14, bold=True, color="navy")
D.text(s, 8.05, 4.7, 0.6, 0.4, "5′", size=14, bold=True, color="navy")
top, bot = "ATGCCGTA", "TACGGCAT"
cm = {"A": "palr", "T": "palo", "G": "sky", "C": "palv"}
for i, (a, b) in enumerate(zip(top, bot)):
    x = 1.2 + i * 0.85
    D.box(s, x, 2.55, 0.5, 0.5, a, fill=cm[a], line=BC[a], size=14, bold=True, shape="rect")
    D.box(s, x, 4.05, 0.5, 0.5, b, fill=cm[b], line=BC[b], size=14, bold=True, shape="rect")
    n = 2 if a in "AT" else 3
    for k in range(n):
        D.line(s, x + 0.25 + (k - (n - 1) / 2) * 0.12, 3.1, x + 0.25 + (k - (n - 1) / 2) * 0.12, 4.0, color="gray", w=2, dash=True)
D.callout(s, 8.9, 1.7, 3.85, 3.3, "정보는 두 번 저장", "한 가닥의 서열이 정해지면 다른 가닥이 결정된다 → 복제할 때 각 가닥이 주형, 손상 때 수선의 기준.", size=14)
D.text(s, 1.0, 5.4, 7.8, 1.3, "점선 = 수소결합.  A–T 2개, G–C 3개 → G–C가 많을수록 녹는점이 높다.", size=14, color="gray")

# ================================================================== 2 복제
D.section("2", "DNA 복제와 돌연변이", "정보를 정확히 복사하기")

s = D.slide("복제 모형과 메셀슨-스탈 실험", kicker="8.3 반보존적 복제")
D.table(s, 0.6, 1.5, 12.15, ["모형", "딸 분자", "¹⁵N → ¹⁴N, 1회 복제 후", "2회 복제 후"], [
    ["보존적", "부모 2가닥 그대로 + 새 분자", "무거운 띠 + 가벼운 띠", "—"],
    ["분산적", "조각이 섞임", "중간 띠", "중간 띠 (가벼운 띠 없음)"],
    ["반보존적", "부모 1 + 새 1", "중간 띠 하나", "중간 띠 + 가벼운 띠"]], widths=[2.0, 3.6, 3.5, 3.05], size=14, rowh=0.7)
D.box(s, 0.9, 4.6, 2.2, 0.6, "무거운 (¹⁵N)", fill="navy", line="navy", size=13, color="white", bold=True)
D.line(s, 3.2, 4.9, 4.4, 4.9, color="red", w=3, arrow=True)
D.box(s, 4.5, 4.6, 2.2, 0.6, "중간 (1회)", fill="mid", line="mid", size=13, color="white", bold=True)
D.line(s, 6.8, 4.9, 8.0, 4.9, color="red", w=3, arrow=True)
D.box(s, 8.1, 4.6, 2.2, 0.6, "중간 + 가벼움 (2회)", fill="sky", line="teal", size=12, bold=True)
D.text(s, 0.9, 5.4, 11, 1.4, "1회 후 중간 띠 하나 → 보존적 모형 배제. 2회 후 가벼운 띠 등장 → 분산적 모형 배제. 남는 것은 반보존적.", size=15, color="gray")

s = D.slide("복제 분기점의 단백질", kicker="8.3 효소")
D.line(s, 1.0, 3.0, 6.6, 3.0, color="navy", w=5)
D.line(s, 1.0, 4.4, 6.6, 4.4, color="navy", w=5)
D.line(s, 6.6, 3.0, 9.0, 1.8, color="navy", w=5)
D.line(s, 6.6, 4.4, 9.0, 5.6, color="navy", w=5)
D.circle(s, 6.6, 3.7, 0.45, fill="gold", text="헬리카제", size=9, bold=True)
D.circle(s, 7.9, 2.35, 0.3, fill="sky", line="teal", text="SSB", size=9, bold=True)
D.circle(s, 7.9, 5.05, 0.3, fill="sky", line="teal", text="SSB", size=9, bold=True)
D.circle(s, 5.0, 3.0, 0.3, fill="palr", line="red", text="중합", size=9, bold=True)
D.circle(s, 3.0, 4.4, 0.3, fill="palr", line="red", text="중합", size=9, bold=True)
D.circle(s, 4.5, 3.7, 0.18, fill="palgr", line="green")
D.text(s, 9.6, 1.5, 3.2, 0.6, "→ 분기점이 열리는 방향", size=12, color="gray")
D.table(s, 9.3, 2.3, 3.45, ["단백질", "역할"], [["헬리카제", "ATP로 가닥 분리"], ["SSB", "재결합 방지"], ["토포이소머라제", "비틀림 해소"], ["프리마제", "RNA 프라이머"], ["중합효소", "3′에 첨가"], ["연결효소", "nick 연결"]], widths=[1.6, 1.85], size=11, rowh=0.4)
D.callout(s, 0.6, 5.8, 8.3, 1.1, "조건", "중합효소는 프라이머의 3′ –OH에만 새 뉴클레오티드를 붙인다 (dNTP).", size=13)

s = D.slide("선도가닥과 지연가닥", kicker="8.3 역평행의 결과")
D.line(s, 0.8, 2.2, 9.5, 2.2, color="navy", w=4)
D.text(s, 0.4, 1.9, 0.5, 0.4, "3′", size=13, bold=True)
D.line(s, 0.8, 2.7, 9.5, 2.7, color="green", w=6, arrow=True)
D.text(s, 9.6, 2.5, 3.0, 0.4, "선도가닥: 연속", size=14, color="green", bold=True)
D.line(s, 0.8, 4.5, 9.5, 4.5, color="navy", w=4)
D.text(s, 0.4, 4.2, 0.5, 0.4, "5′", size=13, bold=True)
for i in range(4):
    x = 1.0 + i * 2.1
    D.line(s, x + 1.8, 5.0, x, 5.0, color="red", w=5, arrow=True)
    D.circle(s, x + 1.85, 4.75, 0.1, fill="gold")
D.text(s, 9.6, 4.8, 3.2, 0.8, "지연가닥: 오카자키 절편", size=14, color="red", bold=True)
D.text(s, 0.8, 5.3, 8.6, 0.4, "(금색 점 = RNA 프라이머; 분기점은 오른쪽으로 열림)", size=11, color="gray")
D.callout(s, 0.6, 5.9, 12.15, 1.0, "정리", "두 가닥이 역평행인데 합성은 5′→3′뿐 → 한쪽은 연속, 한쪽은 조각. 조각 크기: 진핵 수백 · 원핵 수천 nt.", size=13)

s = D.slide("말단소체와 노화", kicker="8.4 복제 말단의 문제")
D.box(s, 0.8, 1.7, 5.5, 0.6, "염색체 끝  ···TTAGGG TTAGGG TTAGGG", fill="sky", line="teal", size=13, bold=True)
D.box(s, 0.8, 2.6, 4.7, 0.6, "분열 후: 끝이 조금 짧아짐", fill="palo", line="orange", size=13, bold=True)
D.box(s, 0.8, 3.5, 3.5, 0.6, "더 분열 후: 더 짧아짐", fill="palr", line="red", size=13, bold=True)
D.line(s, 0.7, 2.3, 0.7, 3.5, color="gray", w=2, arrow=True)
D.box(s, 0.8, 4.4, 5.5, 0.7, "말단소체복원효소: 반복 추가 → 길이 유지", fill="palgr", line="green", size=13, bold=True)
D.table(s, 6.9, 1.7, 5.85, ["세포", "말단소체복원효소"], [["체세포", "거의 없음 → 점점 짧아짐"], ["줄기세포·생식세포", "발현 → 유지"], ["암세포 (약 85%)", "발현 → 무한 분열"]], widths=[2.8, 3.05], size=13, rowh=0.6)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "응용", "말단소체복원효소 활성을 조절하는 약물이 노화 개선과 암 치료 목적으로 연구 중이다.", size=15)

s = D.slide("복제 오류의 방어선", kicker="8.5 교정과 수선")
for i, (t, d, c) in enumerate([("① 선택성", "정확한 염기만 결합\n오류율 약 10⁻⁵", "sky"), ("② 교정", "중합효소가 복제 중\n틀린 염기 제거", "palgr"), ("③ 불일치 수선", "복제 후 새 가닥의\n틀린 구간 제거·재합성", "palo")]):
    x = 0.6 + i * 4.15
    D.box(s, x, 1.7, 3.9, 2.8, "", fill=c, line="gray", shape="round")
    D.text(s, x + 0.2, 1.8, 3.5, 0.5, t, size=17, bold=True, color="navy")
    D.text(s, x + 0.2, 2.5, 3.5, 1.8, d, size=14)
D.line(s, 4.55, 3.1, 4.7, 3.1, color="red", w=3, arrow=True)
D.line(s, 8.7, 3.1, 8.85, 3.1, color="red", w=3, arrow=True)
D.callout(s, 0.6, 5.0, 12.15, 1.9, "통과한 오류 = 돌연변이", "체세포 돌연변이는 자손에게 전달되지 않고, 생식세포 돌연변이는 전달된다.", size=16)

s = D.slide("돌연변이의 종류와 효과", kicker="8.5 점 · 염색체 돌연변이")
D.table(s, 0.6, 1.5, 6.2, ["점 돌연변이 결과", "특징"], [["침묵", "아미노산 불변"], ["기능 유지", "비슷한 아미노산으로 치환"], ["기능상실", "이배체에서 대개 열성"], ["기능획득", "대개 우성"], ["조건부", "특정 조건(온도)에서만"]], widths=[2.4, 3.8], size=13, rowh=0.55)
labels = [("결실", "A B C D E → A B  D E"), ("중복", "A B C D → A B C C D"), ("역위", "A B C D E → A D C B E"), ("전좌", "다른 염색체로 조각 이동")]
D.text(s, 7.1, 1.5, 5.6, 0.4, "염색체 돌연변이", size=15, bold=True, color="navy")
for i, (a, b) in enumerate(labels):
    D.box(s, 7.1, 2.0 + i * 0.8, 1.4, 0.65, a, fill="navy", line="navy", size=14, color="white", bold=True)
    D.box(s, 8.6, 2.0 + i * 0.8, 4.15, 0.65, b, fill="lgray", line="gray", size=13)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "원인과 수선", "방사선과 화학물질은 DNA 이중 가닥 절단을 일으킨다. 세포는 잘린 끝을 다시 붙이는 비상동 말단 연결 같은 경로로 수선한다.", size=15)

# ================================================================== 3 전사
D.section("3", "유전자 발현: 전사", "DNA → RNA")

s = D.slide("유전자 개념의 변화", kicker="9.1 유전자란")
for i, (t, d) in enumerate([("1유전자-1효소", "효소 결핍 질환 (알캅톤뇨증, 페닐케톤뇨증)"), ("1유전자-1폴리펩티드", "효소 아닌 단백질, 소단위 단백질"), ("현재", "RNA로만 쓰이는 유전자도 있음 (rRNA, tRNA)")]):
    D.box(s, 0.6 + i * 4.15, 1.6, 3.9, 2.0, "", fill="sky", line="teal", shape="round")
    D.text(s, 0.8 + i * 4.15, 1.7, 3.5, 0.5, t, size=15, bold=True, color="navy")
    D.text(s, 0.8 + i * 4.15, 2.3, 3.5, 1.2, d, size=13)
D.box(s, 0.9, 4.4, 2.6, 0.9, "DNA", fill="navy", line="navy", size=20, color="white", bold=True)
D.line(s, 3.6, 4.85, 5.0, 4.85, color="red", w=4, arrow=True); D.text(s, 3.5, 4.35, 1.6, 0.4, "전사", size=13, color="red", align="c", bold=True)
D.box(s, 5.1, 4.4, 2.6, 0.9, "RNA", fill="teal", line="teal", size=20, color="white", bold=True)
D.line(s, 7.8, 4.85, 9.2, 4.85, color="red", w=4, arrow=True); D.text(s, 7.7, 4.35, 1.6, 0.4, "번역", size=13, color="red", align="c", bold=True)
D.box(s, 9.3, 4.4, 2.6, 0.9, "단백질", fill="gold", line="gold", size=20, bold=True)
D.text(s, 0.9, 5.6, 11, 0.9, "중심원리: 복제 · 전사 · 번역 = 정보가 쓰이는 방식. (복제: DNA → DNA 화살표 순환)", size=14, color="gray")

s = D.slide("RNA의 세 종류와 RNA 중합효소", kicker="9.2 전사")
D.table(s, 0.6, 1.5, 6.4, ["RNA", "역할"], [["mRNA", "단백질 정보 운반"], ["rRNA", "리보솜 구성, 펩티드 전달 촉매"], ["tRNA", "아미노산 운반 + 코돈 인식"]], widths=[1.6, 4.8], size=14, rowh=0.55)
D.table(s, 7.3, 1.5, 5.45, ["RNA 중합효소의 특징"], [["주형 3′→5′ 읽고 RNA 5′→3′ 합성"], ["ATP, GTP, CTP, UTP 사용"], ["프라이머 불필요"], ["원핵 1종 / 진핵 여러 종"]], widths=[5.45], size=13, rowh=0.5)
D.text(s, 0.6, 4.1, 12, 0.4, "암호가닥(mRNA와 같은 서열) · 주형가닥(RNA 합성의 주형)", size=15, bold=True, color="navy")
D.box(s, 0.6, 4.7, 1.3, 0.5, "암호 5′", fill="lgray", line="gray", size=11, shape="rect")
bases(s, 2.0, 4.7, "ATGGCC", 0.6, 0.5)
D.box(s, 0.6, 5.5, 1.3, 0.5, "주형 3′", fill="lgray", line="gray", size=11, shape="rect")
bases(s, 2.0, 5.5, "TACCGG", 0.6, 0.5)
D.line(s, 5.8, 5.1, 7.0, 5.1, color="red", w=3, arrow=True)
D.text(s, 7.1, 4.9, 1.6, 0.4, "전사", size=12, color="red", bold=True)
D.box(s, 8.0, 4.9, 1.0, 0.5, "mRNA 5′", fill="lgray", line="gray", size=10, shape="rect")
bases(s, 9.1, 4.9, "AUGGCC", 0.6, 0.5)

s = D.slide("전사의 세 단계", kicker="9.2 개시 · 신장 · 종결")
D.line(s, 0.8, 3.0, 12.5, 3.0, color="navy", w=5)
D.box(s, 1.5, 2.65, 1.8, 0.7, "프로모터", fill="gold", line="gold", size=14, bold=True, shape="rect")
D.circle(s, 4.0, 2.4, 0.5, fill="palr", line="red", text="RNA\n중합효소", size=9, bold=True)
D.line(s, 4.3, 3.6, 8.5, 3.6, color="teal", w=4, arrow=True)
D.box(s, 9.2, 2.65, 1.8, 0.7, "종결 신호", fill="palr", line="red", size=13, bold=True, shape="rect")
D.table(s, 0.6, 4.2, 12.15, ["단계", "내용"], [
    ["개시", "프로모터에 중합효소 결합 (원핵: 시그마 인자 / 진핵: 전사 인자). 프로모터 서열은 다양 → 개시 효율 다름"],
    ["신장", "주형을 따라 RNA 5′→3′ 연장. RNA는 주형과 역평행"],
    ["종결", "종결 신호에서 중단 (기작은 생물·유전자마다 다름)"]], widths=[1.5, 10.65], size=13, rowh=0.55)

s = D.slide("진핵생물 mRNA 가공", kicker="9.3 이어맞추기")
D.box(s, 0.6, 1.5, 1.2, 0.8, "5′ 모자", fill="gold", line="gold", size=12, bold=True)
xs = [(1.9, 1.3, "엑손1", "palgr"), (3.3, 1.1, "인트론", "lgray"), (4.5, 1.5, "엑손2", "palgr"), (6.1, 1.4, "인트론", "lgray"), (7.6, 1.2, "엑손3", "palgr")]
for x, w, t, c in xs:
    D.box(s, x, 1.5, w, 0.8, t, fill=c, line="gray", size=12, shape="rect")
D.box(s, 9.0, 1.5, 1.8, 0.8, "AAAA… (폴리 A)", fill="gold", line="gold", size=11, bold=True)
D.text(s, 0.6, 1.1, 8, 0.4, "mRNA 전구체", size=13, color="gray")
D.line(s, 6.0, 2.4, 6.0, 3.2, color="red", w=3, arrow=True); D.text(s, 6.2, 2.55, 3, 0.4, "이어맞추기", size=13, color="red", bold=True)
D.box(s, 0.6, 3.3, 1.2, 0.8, "5′ 모자", fill="gold", line="gold", size=12, bold=True)
for i, (x, t) in enumerate([(1.9, "엑손1"), (3.2, "엑손2"), (4.5, "엑손3")]):
    D.box(s, x, 3.3, 1.2, 0.8, t, fill="palgr", line="gray", size=12, shape="rect")
D.box(s, 5.8, 3.3, 1.8, 0.8, "AAAA…", fill="gold", line="gold", size=11, bold=True)
D.text(s, 0.6, 4.2, 8, 0.4, "성숙한 mRNA", size=13, color="gray")
D.table(s, 0.6, 4.8, 12.15, ["가공", "내용"], [["이어맞추기", "인트론 공통염기서열이 신호 → 5′ 끝 절단·가지점 연결·3′ 절단 → 엑손 연결"], ["5′ 모자", "메틸화된 GTP가 5′ 끝에 거꾸로 부착"], ["폴리 A 꼬리", "3′ 끝에 아데닌 100~300개"]], widths=[2.4, 9.75], size=12, rowh=0.4)

# ================================================================== 4 번역
D.section("4", "번역과 단백질", "RNA → 단백질")

s = D.slide("유전암호", kicker="9.4 코돈")
D.table(s, 0.6, 1.5, 6.4, ["항목", "값"], [["코돈", "연속·비겹침 3자"], ["가능한 조합", "4 × 4 × 4 = 64"], ["센스코돈", "61 (아미노산 지정)"], ["종결코돈", "UAA · UAG · UGA"], ["개시코돈", "AUG (메티오닌)"]], widths=[2.2, 4.2], size=14, rowh=0.55)
D.callout(s, 7.3, 1.5, 5.45, 2.5, "특징", "**중복** (한 아미노산에 여러 코돈) · **비모호** (한 코돈은 한 아미노산) · 거의 **공통** (예외: 미토콘드리아, 엽록체).", size=14)
D.text(s, 0.6, 5.0, 12, 0.5, "mRNA 5′ — AUG  GCU  UAC  UAA — 3′  →  Met · Ala · Tyr · 종결", size=18, color="navy", bold=True)
D.callout(s, 0.6, 5.8, 12.15, 1.1, "응용", "암호가 공통이라 한 종의 유전자를 다른 종에서 발현하는 형질전환생물을 만들 수 있다.", size=14)

s = D.slide("tRNA와 워블", kicker="9.4 어댑터")
D.circle(s, 3.0, 3.3, 1.2, fill="palv", line="violet")
D.text(s, 2.2, 3.0, 1.6, 0.5, "tRNA", size=18, bold=True, align="c", color="violet")
D.box(s, 2.6, 4.3, 0.8, 0.5, "안티코돈", fill="gold", line="gold", size=10, bold=True)
D.box(s, 2.6, 1.6, 0.8, 0.5, "아미노산", fill="palr", line="red", size=10, bold=True)
D.text(s, 0.6, 5.1, 5.0, 1.0, "3′ 끝에 아미노산 · 중간에 안티코돈 · 3차원 구조로 리보솜에 맞음", size=13, color="gray")
D.table(s, 6.5, 1.5, 6.25, ["", "내용"], [["충전", "아미노아실 tRNA 합성효소 + ATP"], ["특이성", "효소 하나 = 아미노산 1종 + 해당 tRNA"], ["워블", "코돈 3번째 염기 ↔ 안티코돈 5′ 염기 짝짓기가 느슨"], ["결과", "tRNA 하나가 여러 코돈 읽음 → 암호 중복"]], widths=[1.5, 4.75], size=13, rowh=0.65)
D.callout(s, 6.5, 5.0, 6.25, 1.8, "정확성의 근원", "번역의 정확성은 **합성효소가 맞는 아미노산을 맞는 tRNA에 붙이는 것**에 달려 있다.", size=13)

s = D.slide("리보솜의 세 자리", kicker="9.5 번역")
D.box(s, 1.5, 3.4, 5.5, 0.9, "큰 소단위", fill="palgr", line="green", size=14, bold=True)
D.box(s, 1.5, 4.5, 5.5, 0.7, "작은 소단위", fill="sky", line="teal", size=14, bold=True)
for i, (n, c) in enumerate([("E", "palr"), ("P", "palo"), ("A", "palv")]):
    D.box(s, 1.8 + i * 1.7, 2.1, 1.3, 1.1, n, fill=c, line="gray", size=24, bold=True, shape="rect")
D.line(s, 0.8, 5.5, 8.0, 5.5, color="navy", w=4, arrow=True)
D.text(s, 0.8, 5.6, 7, 0.4, "mRNA 5′ → 3′ (리보솜은 mRNA를 따라 3′ 쪽으로 이동)", size=11, color="gray")
D.table(s, 8.3, 1.7, 4.45, ["자리", "기능"], [["A", "충전된 tRNA 도착, 안티코돈-코돈 결합"], ["P", "자라는 사슬을 붙든 tRNA"], ["E", "나가기 전 tRNA"]], widths=[0.9, 3.55], size=13, rowh=0.8)

s = D.slide("번역의 세 단계", kicker="9.5 개시 · 신장 · 종결")
D.table(s, 0.6, 1.5, 12.15, ["단계", "일어나는 일"], [
    ["개시", "mRNA + 개시 tRNA(Met) + 작은 소단위 → 개시인자가 **개시복합체** 형성 → 큰 소단위 합류"],
    ["신장", "A 자리에 tRNA 도착 → **펩티드 전달효소**(rRNA = 리보자임)가 P→A로 펩티드결합 형성 → 한 코돈 이동 (A→P→E) 반복"],
    ["종결", "종결코돈이 A 자리에 오면 **방출인자** 결합 → 가수분해로 폴리펩티드 방출 → 소단위 분리"]], widths=[1.5, 10.65], size=14, rowh=0.9)
D.callout(s, 0.6, 5.0, 6.0, 1.9, "폴리솜", "한 mRNA를 여러 리보솜이 동시에 번역 → 구슬 꿰미 모양, 단백질 대량 생산.", size=14)
D.callout(s, 6.85, 5.0, 5.9, 1.9, "에너지", "tRNA 충전에 ATP, 개시·신장·종결 단계마다 GTP 소모.", size=14)

s = D.slide("단백질의 목적지와 변형", kicker="9.6 신호서열")
D.table(s, 0.6, 1.5, 6.3, ["신호서열 없음 / 있음", "목적지"], [["없음", "합성된 세포질에 머묾"], ["핵 · 미토콘드리아 · 색소체 · 퍼옥시좀 신호", "해당 세포소기관"], ["ER 신호서열", "신호인지입자 → rough ER 수용체 → ER 내강, 신호서열 절단"]], widths=[3.4, 2.9], size=12, rowh=0.8)
D.table(s, 7.2, 1.5, 5.55, ["번역 후 변형", "내용"], [["단백질분해", "사슬 절단, 다단백질 → 여러 단백질"], ["글리코실화", "ER·골지체에서 당 부착"], ["인산화", "인산화효소가 인산기 부착 → 활성 조절"]], widths=[1.8, 3.75], size=12, rowh=0.8)
D.callout(s, 0.6, 5.0, 12.15, 1.9, "의미", "번역이 끝난 폴리펩티드는 접힘과 변형을 거쳐 기능을 가진 단백질이 된다. 변형은 같은 유전자 산물에 다양성과 조절 가능성을 더한다.", size=15)

D.slide("핵심 정리", [
    "DNA = 유전물질 (염색체, S기 배가, 형질전환, 파지). 이중나선: 역평행, A–T/G–C, 정보는 두 번 저장",
    "**반보존적 복제** (메셀슨-스탈). 헬리카제·프리마제·중합효소·연결효소, **선도 vs 지연가닥(오카자키 절편)**",
    "말단소체 단축 ↔ **말단소체복원효소** (줄기세포·암세포). 오류는 **교정**과 **불일치 수선**으로 방어",
    "점 돌연변이 (침묵·기능상실·기능획득)와 염색체 돌연변이 (결실·중복·역위·전좌)",
    "중심원리 DNA → RNA → 단백질. **전사**: 프로모터 → 신장 → 종결, 진핵은 **스플라이싱·5′ 모자·폴리 A**",
    "**유전암호** 64코돈 (61 + 종결 3, AUG), tRNA·워블, **번역** A/P/E 자리, 개시·신장·종결, 신호서열과 번역 후 변형",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L08.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
