#!/usr/bin/env python3
"""C01-L11 슬라이드: 원핵생물, 바이러스, 균류. 도식은 모두 직접 그린 도형."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L11", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line

D.cover("일반생물학 · 제11강", "원핵생물, 바이러스,\n균류",
        "세 영역 · 세균 · 고세균 · 대사 다양성 · 바이러스 · 균류의 구조와 생활사", "Principles of Life 계통·다양성 범위")

D.slide("학습 목표", [
    "생명의 **세 영역**과 원핵·진핵세포의 차이를 설명한다",
    "**펩티도글리칸, 그람염색, rRNA 계통, 수평적 유전자 전달**을 설명한다",
    "주요 **세균 그룹**과 **고세균**의 특징과 의의를 설명한다",
    "**생물막·마이크로비옴**, 산소 요구성, **4가지 영양방식**, 질소 순환을 설명한다",
    "**바이러스**의 성질, 유전체 분류, 기원 가설을 설명한다",
    "**균류**의 구조·생태·5그룹·생활사와 인간과의 관계를 설명한다",
], kicker="OBJECTIVES", size=21)

D.section("1", "원핵생물: 세균과 고세균", "세 영역의 두 축")

s = D.slide("생명의 세 영역", kicker="1.1 공통 조상")
D.line(s, 1.0, 5.6, 4.5, 5.6, color="navy", w=5)
D.line(s, 1.0, 5.6, 1.0, 2.0, color="navy", w=5)
D.line(s, 1.0, 3.3, 3.8, 3.3, color="navy", w=5); D.text(s, 3.9, 3.0, 2.2, 0.5, "세균", size=15, bold=True, color="teal")
D.line(s, 1.0, 4.8, 3.0, 4.8, color="navy", w=5)
D.line(s, 3.0, 4.8, 3.0, 4.2, color="navy", w=5); D.line(s, 3.0, 4.2, 3.8, 4.2, color="navy", w=5); D.text(s, 3.9, 3.9, 2.2, 0.5, "고세균", size=15, bold=True, color="orange")
D.line(s, 3.0, 4.8, 3.0, 5.4, color="navy", w=5); D.line(s, 3.0, 5.4, 3.8, 5.4, color="navy", w=5); D.text(s, 3.9, 5.1, 2.2, 0.5, "진핵생물", size=15, bold=True, color="green")
D.text(s, 0.3, 5.7, 3.5, 0.5, "공통조상", size=12, color="gray")
D.table(s, 6.4, 1.6, 6.35, ["모든 생물 공통"], [["세포막과 리보솜"], ["glycolysis 같은 핵심 대사경로"], ["DNA의 반보존적 복제"], ["DNA 유전물질 + 전사·번역 + 거의 같은 유전암호"]], widths=[6.35], size=13, rowh=0.55)
D.callout(s, 6.4, 4.9, 6.35, 2.0, "계통", "진핵생물은 세균보다 **고세균과 더 최근의 공통조상**을 공유한다 (일부 유전자는 고세균과, 일부는 세균과 가깝다).", size=13)

s = D.slide("원핵세포 vs 진핵세포", kicker="1.2 구조")
D.table(s, 0.6, 1.5, 12.15, ["특징", "원핵세포", "진핵세포"], [
    ["분열", "이분법", "유사분열·감수분열"],
    ["DNA", "핵막 없음, 대개 원형, 주염색체 1개 + 플라스미드", "핵 안, 선형 염색체"],
    ["막성 소기관", "없음 (광합성 막계·세포막 주름은 있음)", "미토콘드리아, 골지체 등"]], widths=[2.4, 5.2, 4.55], size=14, rowh=0.9)
for i, (t, c) in enumerate([("세균", "sky"), ("고세균", "palo")]):
    D.circle(s, 3.0 + i * 5.0, 5.9, 0.7, fill=c, line="gray")
    D.circle(s, 3.0 + i * 5.0, 5.9, 0.28, fill="palv", line="violet")
    D.text(s, 2.0 + i * 5.0, 6.65, 2.0, 0.4, t + ": 핵양체 + 플라스미드", size=11, align="c", color="gray")

s = D.slide("그람염색과 세포벽", kicker="1.3 세포벽")
D.box(s, 0.6, 1.5, 5.9, 3.0, "", fill="palv", line="violet", shape="round")
D.text(s, 0.8, 1.55, 5.5, 0.5, "그람양성균", size=16, bold=True, color="violet")
D.box(s, 0.9, 2.2, 5.3, 0.9, "두꺼운 펩티도글리칸 층", fill="violet", line="violet", size=13, color="white", bold=True, shape="rect")
D.box(s, 0.9, 3.2, 5.3, 0.5, "세포막", fill="paleg", line="gold", size=12, shape="rect")
D.text(s, 0.8, 3.8, 5.5, 0.6, "보라색 염료 유지 → 청자색", size=13, bold=True)
D.box(s, 6.85, 1.5, 5.9, 3.0, "", fill="palr", line="red", shape="round")
D.text(s, 7.05, 1.55, 5.5, 0.5, "그람음성균", size=16, bold=True, color="red")
D.box(s, 7.15, 2.1, 5.3, 0.5, "외막", fill="red", line="red", size=12, color="white", bold=True, shape="rect")
D.box(s, 7.15, 2.7, 5.3, 0.45, "얇은 펩티도글리칸 층", fill="palo", line="orange", size=12, shape="rect")
D.box(s, 7.15, 3.25, 5.3, 0.45, "세포막", fill="paleg", line="gold", size=12, shape="rect")
D.text(s, 7.05, 3.8, 5.5, 0.6, "알코올에 씻겨 나감 → 분홍색", size=13, bold=True)
for i, t in enumerate(["구균 (구형)", "간균 (막대형)", "나선균 (나선형)"]):
    D.box(s, 0.6 + i * 4.15, 4.9, 3.9, 0.8, t, fill="sky", line="teal", size=14, bold=True)
D.callout(s, 0.6, 5.9, 12.15, 1.0, "순서", "보라 염료 → 아이오딘 → 알코올 세척 → 사프라닌(붉은색) 대조염색. 고세균은 펩티도글리칸이 없다.", size=13)

s = D.slide("수평적 유전자 전달과 환경 유전체학", kicker="1.4 계통의 어려움")
D.box(s, 0.8, 1.7, 2.6, 1.0, "세균 종 A", fill="sky", line="teal", size=14, bold=True, shape="oval")
D.box(s, 9.0, 1.7, 2.6, 1.0, "세균 종 B", fill="palo", line="orange", size=14, bold=True, shape="oval")
D.line(s, 3.5, 2.2, 8.9, 2.2, color="red", w=4, arrow=True)
D.text(s, 4.5, 1.6, 4.0, 0.5, "형질전환 · 접합 · 형질도입", size=13, color="red", bold=True, align="c")
D.table(s, 0.6, 3.2, 6.4, ["계통 추정", "내용"], [["rRNA 서열", "모든 생물에 있음, 느리게 진화, 수평 전달 어려움"], ["유전자 계통수", "수평 전달로 생물 계통수와 불일치"], ["안정된 핵심 유전자", "혼란을 피한 계통 추정"]], widths=[1.9, 4.5], size=12, rowh=0.7)
D.callout(s, 7.3, 3.2, 5.45, 3.7, "환경 유전체학", "대부분의 원핵생물은 순수배양 불가 → 환경 시료에서 유전체 직접 조사.\n기재된 종: 세균 약 10,000, 고세균 수백.\n추정: **수백만~수억 종**.", size=13)

s = D.slide("주요 세균 그룹 ①", kicker="1.5 세균의 다양성")
D.table(s, 0.6, 1.5, 12.15, ["그룹", "특징", "예"], [
    ["고온성 세균", "극한생물, 일찍 분기", "Deinococcus(방사선 내성), Thermus aquaticus(PCR 중합효소), Aquifex"],
    ["퍼미큐트", "저-GC 그람양성, 내생포자", "Clostridium, Bacillus(탄저균), 포도상구균, 마이코플라스마(세포벽 없음)"],
    ["방선균", "고-GC 그람양성, 사상체", "결핵균, Streptomyces(수백 종 항생제)"],
    ["남세균", "엽록소 a, O₂ 방출, 엽록체의 기원", "사상체 군체: 영양세포·포자·이형세포(질소 고정)"]], widths=[2.2, 4.5, 5.45], size=12, rowh=0.95)

s = D.slide("주요 세균 그룹 ②", kicker="1.5 세균의 다양성")
D.table(s, 0.6, 1.5, 12.15, ["그룹", "특징", "예"], [
    ["스피로헤타", "그람음성, 축사로 이동", "매독, 라임병, 독립생활종"],
    ["클라미디아", "가장 작은 세균군, 세포 내 기생, 숙주 ATP 흡수", "트라코마, 성병, 일부 폐렴"],
    ["프로테오세균", "가장 큰 그룹, 미토콘드리아의 기원", "리조비움(질소 고정), 대장균, 페스트균, 콜레라균, 살모넬라균, 뿌리혹세균"]], widths=[2.2, 4.5, 5.45], size=12, rowh=0.7)
D.box(s, 1.5, 4.9, 3.0, 0.9, "남세균", fill="paleg", line="gold", size=15, bold=True)
D.line(s, 4.6, 5.35, 6.2, 5.35, color="red", w=3, arrow=True); D.text(s, 4.5, 4.85, 2.0, 0.4, "내부공생", size=11, color="red", align="c")
D.box(s, 6.3, 4.9, 2.2, 0.9, "엽록체", fill="palgr", line="green", size=14, bold=True)
D.box(s, 1.5, 6.0, 3.0, 0.8, "프로테오세균", fill="palo", line="orange", size=14, bold=True)
D.line(s, 4.6, 6.4, 6.2, 6.4, color="red", w=3, arrow=True)
D.box(s, 6.3, 6.0, 2.2, 0.8, "미토콘드리아", fill="palo", line="orange", size=13, bold=True)

s = D.slide("고세균", kicker="1.6 극한과 일상")
D.table(s, 0.6, 1.5, 6.0, ["막지질", "세균·진핵", "고세균"], [["결합", "에스터", "에터 (일부)"], ["사슬", "직선", "가지 있음"], ["구조", "이중층", "일부 단일층"]], widths=[1.6, 2.1, 2.3], size=13, rowh=0.55)
D.table(s, 6.9, 1.5, 5.85, ["집단", "특징"], [["메테인 생성균", "절대 혐기성, CO₂ → CH₄ (연 20억 톤, 온실효과)"], ["극호염생물", "고염도, 분홍색 카로테노이드, 박테리오로돕신으로 ATP"], ["Sulfolobus", "70~75°C 유황온천"], ["아스가르드 고세균", "진핵생물과 가까움"]], widths=[1.9, 3.95], size=11, rowh=0.6)
D.callout(s, 0.6, 5.7, 12.15, 1.2, "일반 서식지에도", "고세균이 극한 환경에만 사는 것은 아니다. 주요 집단: 유리고세균, 크렌고세균, 타움고세균, 코르고세균, 로키고세균.", size=14)

s = D.slide("생물막과 마이크로비옴", kicker="1.7 군집")
for i in range(6):
    D.circle(s, 1.3 + i * 0.7, 3.0, 0.28, fill=["sky", "palgr", "palo"][i % 3], line="gray")
D.box(s, 0.8, 3.4, 5.0, 0.4, "표면", fill="lgray", line="gray", size=11, shape="rect")
D.text(s, 0.8, 1.7, 5.2, 0.9, "다당류 기질로 둘러싸인 세균 군집 = 생물막", size=13, bold=True, color="navy")
D.bullets(s, 0.6, 4.1, 5.8, 2.6, ["치석, 콘택트렌즈, 인공관절", "일단 형성되면 죽이기 어려움", "스트로마톨라이트 = 화석 생물막"], size=13, gap=5)
D.table(s, 6.8, 1.5, 5.95, ["마이크로비옴의 역할", "내용"], [["출생", "어머니 질의 군집에서 일부 획득"], ["영양", "대장 세균이 비타민 B₁₂·K 생산"], ["소화", "반추동물 혹위의 셀룰라아제"], ["건강", "붕괴는 여러 질환과 연관"]], widths=[1.9, 4.05], size=13, rowh=0.7)

s = D.slide("산소 요구성과 4가지 영양방식", kicker="1.8 대사 다양성")
D.table(s, 0.6, 1.5, 5.4, ["산소 요구성", "특징"], [["절대 혐기성", "산소 유독"], ["조건부 혐기성", "두 방식 전환"], ["산소내성 혐기성", "호흡 불가, 해 없음"], ["절대 호기성", "산소 필수"]], widths=[2.2, 3.2], size=12, rowh=0.55)
# 2x2
D.text(s, 7.3, 1.45, 2.7, 0.4, "에너지원: 빛", size=12, bold=True, color="orange", align="c")
D.text(s, 10.1, 1.45, 2.7, 0.4, "에너지원: 화학물질", size=12, bold=True, color="teal", align="c")
D.text(s, 6.2, 2.2, 1.1, 0.8, "탄소원\nCO₂", size=11, bold=True, color="gray")
D.text(s, 6.2, 4.0, 1.1, 0.8, "탄소원\n유기물", size=11, bold=True, color="gray")
for i, (t, d, c) in enumerate([("광독립영양", "남세균, 광합성 세균", "paleg"), ("화학독립영양", "질화세균 등", "palgr"), ("광종속영양", "빛 + 유기탄소", "palo"), ("화학종속영양", "동물·균류·대부분의 세균", "sky")]):
    D.box(s, 7.3 + (i % 2) * 2.8, 1.9 + (i // 2) * 1.8, 2.6, 1.6, "", fill=c, line="gray", shape="round")
    D.text(s, 7.35 + (i % 2) * 2.8, 2.05 + (i // 2) * 1.8, 2.5, 0.5, t, size=13, bold=True, color="navy", align="c")
    D.text(s, 7.35 + (i % 2) * 2.8, 2.6 + (i // 2) * 1.8, 2.5, 0.8, d, size=11, align="c")
D.callout(s, 0.6, 4.4, 5.4, 2.5, "광합성 세균", "세균엽록소를 쓰는 세균은 H₂S를 전자공여체로 쓰고 **O₂를 만들지 않으며** 황 입자를 만든다.", size=12)

s = D.slide("질소 순환과 원핵생물", kicker="1.9 원소 순환")
D.box(s, 5.0, 1.5, 3.3, 0.8, "N₂ (대기)", fill="lgray", line="gray", size=16, bold=True)
D.box(s, 0.8, 3.7, 3.4, 0.9, "NH₃ (암모니아)", fill="palgr", line="green", size=14, bold=True)
D.box(s, 9.0, 3.7, 3.4, 0.9, "NO₃⁻ (질산이온)", fill="palo", line="orange", size=14, bold=True)
D.line(s, 5.4, 2.4, 3.0, 3.6, color="green", w=3, arrow=True); D.text(s, 2.2, 2.55, 2.8, 0.7, "질소고정균\nN₂ → NH₃", size=12, color="green", bold=True)
D.line(s, 4.3, 4.15, 8.9, 4.15, color="orange", w=3, arrow=True); D.text(s, 4.9, 3.5, 3.6, 0.6, "질화세균 (화학독립영양)", size=12, color="orange", bold=True, align="c")
D.line(s, 10.6, 3.6, 8.1, 2.4, color="red", w=3, arrow=True); D.text(s, 9.5, 2.5, 3.0, 0.7, "탈질세균 (무산소)\nNO₃⁻ → N₂", size=12, color="red", bold=True)
D.callout(s, 0.6, 5.1, 12.15, 1.8, "분해자", "많은 원핵생물이 죽은 생물의 유기물을 무기물로 되돌려 순환시킨다. 질소고정은 **특정 원핵생물에서만** 일어나며 생명 유지에 필수적이다. 질산은 식물이 가장 쉽게 쓰는 질소 형태.", size=14)

D.section("2", "바이러스", "세포가 아닌 복제자")

s = D.slide("바이러스의 성질", kicker="2.1 정의")
D.box(s, 0.9, 1.7, 3.6, 3.0, "", fill="sky", line="teal", shape="oval")
D.text(s, 1.6, 2.7, 2.2, 1.0, "유전체\n(DNA 또는 RNA)", size=13, bold=True, align="c")
D.text(s, 0.7, 4.8, 4.0, 0.5, "단백질 껍질 + 유전체", size=12, color="gray", align="c")
D.table(s, 5.1, 1.6, 7.65, ["성질", "내용"], [["세포 형태 아님", "복제·대사를 숙주 세포에 의존 → 생물로 보지 않음"], ["감염 대상", "원핵생물과 진핵생물 모두"], ["진화", "복제, 돌연변이, 진화, 생태계에서 중요"], ["분류 이유", "유전체 작음·돌연변이 빠름·화석 없음·다양 → 계통수 곤란"]], widths=[2.2, 5.45], size=12, rowh=0.75)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "분류 기준", "유전체가 RNA/DNA인지, 단일가닥/이중가닥인지.", size=15)

s = D.slide("유전체에 따른 바이러스 분류", kicker="2.2 유형")
D.table(s, 0.6, 1.5, 12.15, ["유형", "특징", "예"], [
    ["음성센스 ssRNA", "mRNA와 상보적, RNA 의존성 RNA 중합효소 보유", "홍역, 볼거리, 광견병, 독감"],
    ["양성센스 ssRNA", "mRNA처럼 즉시 번역, 가장 흔함", "소아마비, C형 간염, 감기, 작물 병원체"],
    ["레트로바이러스", "역전사 → cDNA → 숙주 유전체에 삽입(프로바이러스)", "HIV (내생 조각이 사람 DNA의 약 8%)"],
    ["dsRNA", "식물 질병, 유아 설사", ""],
    ["dsDNA", "박테리오파지, 천연두, 헤르페스", "미미바이러스: 100만 bp 이상, 단백질 900+"]], widths=[2.6, 5.7, 3.85], size=12, rowh=0.8)

s = D.slide("레트로바이러스의 증식", kicker="2.2 역전사")
steps = ["RNA 유전체", "역전사 → cDNA", "이중가닥 DNA", "숙주 유전체에 삽입\n(프로바이러스)", "전사·번역 → 새 비리온"]
for i, t in enumerate(steps):
    D.box(s, 0.5 + i * 2.5, 2.0, 2.3, 1.3, t, fill="sky" if i < 3 else "palo", line="teal", size=12, bold=True)
    if i < 4:
        D.line(s, 2.8 + i * 2.5, 2.65, 3.0 + i * 2.5, 2.65, color="red", w=3, arrow=True)
D.callout(s, 0.6, 4.0, 6.0, 2.9, "의미", "삽입된 DNA는 숙주 DNA와 함께 복제되며, 일부는 암 발달과 관련된다. HIV가 예.", size=14)
D.callout(s, 6.85, 4.0, 5.9, 2.9, "기원 가설", "RNA 바이러스: 세포의 유전체 구성요소가 탈출.\nDNA 바이러스 일부: 독립생활 능력을 잃은 축소된 기생성 생물.", size=14)

D.section("3", "균류", "흡수하는 종속영양생물")

s = D.slide("균류의 정의", kicker="3.1 영양과 계통")
D.table(s, 0.6, 1.5, 7.0, ["특징", "내용"], [["영양", "소화효소 분비 → 분해 산물 흡수 (흡수성 종속영양)"], ["세포벽", "키틴 (공유파생형질)"], ["생활형", "부생·기생·포식·상리공생"], ["효모", "단세포 생활형 (여러 번 진화)"]], widths=[1.8, 5.2], size=12, rowh=0.55)
D.line(s, 8.3, 3.8, 8.3, 1.8, color="navy", w=4); D.line(s, 8.3, 3.8, 11.4, 3.8, color="navy", w=4)
D.line(s, 8.3, 2.0, 11.4, 2.0, color="navy", w=4); D.text(s, 11.5, 1.8, 1.3, 0.4, "동물", size=13, bold=True)
D.line(s, 8.3, 2.9, 11.4, 2.9, color="navy", w=4); D.text(s, 11.5, 2.7, 1.3, 0.4, "깃편모충", size=13, bold=True)
D.line(s, 8.3, 3.8, 11.4, 3.8, color="red", w=5); D.text(s, 11.5, 3.6, 1.3, 0.4, "균류", size=13, bold=True, color="red")
D.text(s, 7.7, 4.2, 5.0, 0.7, "후편모생물: 편모가 있다면 뒤쪽", size=12, color="gray")
D.callout(s, 0.6, 5.5, 12.15, 1.4, "한 줄 요약", "균류는 편모를 가진 단세포 원생생물 조상에서 진화했고 동물과 더 가까운 후편모생물이다.", size=15)

s = D.slide("균사체의 구조", kicker="3.2 몸의 구성")
D.line(s, 0.8, 2.3, 6.5, 2.3, color="teal", w=18)
D.line(s, 0.8, 2.3, 6.5, 2.3, color="white", w=14)
for x in (2.4, 4.2):
    D.line(s, x, 2.0, x, 2.6, color="gray", w=3)
D.text(s, 0.8, 1.5, 5.7, 0.4, "격벽균사 (격벽에 구멍)", size=13, bold=True, color="teal")
D.line(s, 0.8, 4.0, 6.5, 4.0, color="orange", w=18)
D.line(s, 0.8, 4.0, 6.5, 4.0, color="white", w=14)
D.text(s, 0.8, 3.2, 5.7, 0.4, "다핵성 균사 (격벽 없음)", size=13, bold=True, color="orange")
for i in range(4):
    D.circle(s, 1.5 + i * 1.3, 4.0, 0.12, fill="navy")
D.table(s, 7.0, 1.5, 5.75, ["구조", "역할"], [["균사체", "균사들의 덩어리인 몸"], ["헛뿌리", "기질에 고정"], ["자실체 (버섯)", "포자 생산"], ["표면적/부피 ↑", "흡수 ↑, 건조에 취약"]], widths=[2.1, 3.65], size=13, rowh=0.65)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "성장", "조건이 좋으면 매우 빠르게 자란다. 포자는 작고 많아서 바람·물로 쉽게 분산되며 영양이 줄 때 포자 생성이 늘어난다.", size=14)

s = D.slide("균류의 생태적 역할", kicker="3.3 분해·기생·포식")
D.table(s, 0.6, 1.5, 12.15, ["역할", "내용", "예"], [
    ["부생 (분해자)", "섬유소·목질소 분해 → CO₂, 탄소 순환. 질소 고정은 못 함", "선반버섯, 곰팡이"],
    ["기생", "조건부/절대 기생, 흡기로 영양 흡수", "밀 줄기녹병, 무좀, 주폐포자충, 개구리 병원균(Bd)"],
    ["포식", "점액·수축고리로 원생생물·선충 포획. 질소원이 적을 때 중요", "토양 균류"],
    ["상리공생", "지의류, 균근, 내생균류", "아래 슬라이드"]], widths=[2.2, 6.4, 3.55], size=13, rowh=0.85)

s = D.slide("지의류와 균근", kicker="3.4 상리공생")
D.box(s, 0.7, 1.5, 5.9, 2.7, "", fill="paleg", line="gold", shape="round")
D.text(s, 0.9, 1.55, 5.5, 0.5, "지의류 = 균류 + 광합성 파트너", size=15, bold=True, color="navy")
for i in range(8):
    D.line(s, 1.2 + i * 0.65, 2.3, 1.4 + i * 0.65, 3.7, color="gray", w=3)
for i in range(5):
    D.circle(s, 1.6 + i * 1.0, 3.0, 0.22, fill="green", line="green")
D.text(s, 0.9, 3.8, 5.5, 0.4, "균사(회색) + 조류·남세균(초록)", size=11, color="gray")
D.box(s, 6.85, 1.5, 5.9, 2.7, "", fill="palgr", line="green", shape="round")
D.text(s, 7.05, 1.55, 5.5, 0.5, "균근 = 균류 + 식물 뿌리", size=15, bold=True, color="navy")
D.line(s, 8.5, 2.2, 8.5, 3.8, color="orange", w=14); D.line(s, 8.5, 2.2, 8.5, 3.8, color="white", w=10)
D.text(s, 9.0, 2.3, 3.6, 1.2, "외생: 세포를 감쌈\n수지상: 세포벽 관통,\n수지상체 형성", size=11)
D.table(s, 0.6, 4.5, 12.15, ["", "균류가 주는 것", "균류가 받는 것"], [["지의류", "수분 환경, 영양소 흡수", "광합성 탄소"], ["균근", "물, 무기질(특히 인), 병원체 방어", "당·아미노산"]], widths=[1.8, 5.6, 4.75], size=13, rowh=0.55)
D.text(s, 0.6, 6.2, 12, 0.8, "지의류는 대기오염 지표 · 많은 식물은 균근 없이 자라지 못함 · 내생균류는 알칼로이드로 초식동물 방어", size=13, color="gray")

s = D.slide("균류의 5개 그룹", kicker="3.5 분류")
D.table(s, 0.6, 1.5, 12.15, ["그룹", "특징"], [
    ["미포자충류", "단세포 절대기생, 미토솜(DNA 없음), 극성관으로 주입"],
    ["병꼴균류", "대부분 수생, 생활사 내내 편모(유일)"],
    ["접합균류", "접합포자(유일한 2n), 다핵성 균사, 빵곰팡이"],
    ["수지상균근류", "식물의 80~90%와 공생, 다핵성"],
    ["자낭균류 + 담자균류", "이핵체 단계(공유파생형질) = 쌍핵균류"]], widths=[3.2, 8.95], size=13, rowh=0.75)
D.text(s, 0.6, 6.0, 12, 0.8, "병꼴균류와 접합균류는 측계통, 자낭균류와 담자균류는 단계통 (DNA 증거)", size=13, color="gray")

s = D.slide("균류의 생식: 원형질융합과 핵융합의 분리", kicker="3.6 생활사")
for i, (t, c) in enumerate([("n 균사 + n 균사\n(다른 교배형)", "sky"), ("원형질융합\n(세포질 융합)", "palo"), ("n + n 이핵체\n(자낭균·담자균)", "palgr"), ("핵융합\n2n", "palr"), ("감수분열\n→ n 포자", "palv")]):
    D.box(s, 0.5 + i * 2.5, 2.0, 2.3, 1.3, t, fill=c, line="gray", size=12, bold=True)
    if i < 4:
        D.line(s, 2.8 + i * 2.5, 2.65, 3.0 + i * 2.5, 2.65, color="red", w=3, arrow=True)
D.callout(s, 0.6, 3.9, 12.15, 1.4, "접합균류", "원형질융합 직후 핵융합 → 2n 접합포자(생활사의 유일한 2n) → 감수분열 → 반수체 포자.", size=14)
D.callout(s, 0.6, 5.5, 12.15, 1.4, "자낭균류·담자균류", "핵융합이 원형질융합 훨씬 뒤에 일어나 이핵체 기간이 길다. 자낭균류 효모는 이핵체 시기가 없다.", size=14)

s = D.slide("자낭균류와 담자균류", kicker="3.7 유성생식 구조")
D.box(s, 0.7, 1.6, 5.9, 3.2, "", fill="palo", line="orange", shape="round")
D.text(s, 0.9, 1.65, 5.5, 0.5, "자낭균류 (약 64,000종)", size=15, bold=True, color="orange")
D.box(s, 2.8, 2.4, 1.6, 1.5, "자낭", fill="white", line="orange", size=14, bold=True, shape="oval")
for i in range(4):
    D.circle(s, 3.2 + (i % 2) * 0.4, 2.9 + (i // 2) * 0.5, 0.12, fill="orange")
D.text(s, 0.9, 4.1, 5.5, 0.6, "반수체 자낭포자 · 빵효모·곰팡이·덩이버섯 · 거의 절반이 지의류 파트너", size=11)
D.box(s, 6.85, 1.6, 5.9, 3.2, "", fill="palgr", line="green", shape="round")
D.text(s, 7.05, 1.65, 5.5, 0.5, "담자균류", size=15, bold=True, color="green")
D.box(s, 8.9, 2.4, 1.8, 0.9, "담자기", fill="white", line="green", size=14, bold=True, shape="rect")
for i in range(4):
    D.circle(s, 9.2 + i * 0.4, 3.6, 0.12, fill="green")
D.text(s, 7.05, 4.1, 5.5, 0.6, "담자포자 · 버섯, 말불버섯, 선반버섯 · 녹병균·깜부기균 · 외생균근", size=11)
D.callout(s, 0.6, 5.2, 12.15, 1.7, "공통", "두 그룹 모두 이핵체 균사체가 자실체(자낭과/담자과)를 만들고, 그 속에서 핵융합과 감수분열이 일어난다.", size=14)

s = D.slide("균류와 인간", kicker="3.8 이용과 보전")
D.table(s, 0.6, 1.5, 12.15, ["분야", "내용"], [
    ["식품·음료", "빵효모 → 빵·맥주·포도주 / Aspergillus → 간장·사케 (일부는 아플라톡신 생성) / Penicillium → 치즈 향"],
    ["의약", "페니실린 → 세균 감염 치료의 전환점"],
    ["방제", "Fusarium oxysporum 균주 → 기생식물 방제 · 곤충 해충 방제 균류"],
    ["환경", "지의류 = 대기오염 지표 · 박물관 표본 = 오염 기록 · 석유 오염 정화"],
    ["산림", "재식림에는 균근류 재접종이 필요"],
    ["연구", "유전체가 작아 효모 등이 모델 생물"]], widths=[2.4, 9.75], size=13, rowh=0.7)

D.slide("핵심 정리", [
    "세 영역: 세균·고세균·진핵생물. 진핵생물은 **고세균과 더 가깝다**. 원핵세포: 이분법, 원형 DNA, 막성 소기관 없음",
    "**펩티도글리칸/그람염색**, rRNA 계통, **수평적 유전자 전달**, 환경 유전체학",
    "세균: 퍼미큐트(내생포자), 방선균(항생제), **남세균(엽록체)**, **프로테오세균(미토콘드리아)**. 고세균: 에터 지질, 메테인 생성균, 극호염생물",
    "산소 요구성 4형 · **4가지 영양방식** · 질소고정·질화·탈질 · 생물막 · 마이크로비옴",
    "바이러스: 세포 아님, **유전체 구조로 분류**, 레트로바이러스의 역전사, 기원 두 가설",
    "균류: **키틴 + 흡수성 종속영양**, 균사체, 분해·기생·포식·**지의류·균근**, 5그룹, 이핵체, 인간 이용",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L11.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
