#!/usr/bin/env python3
"""C01-L18 슬라이드: 배설계. 도식은 모두 직접 그린 도형."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from slidekit import Deck  # noqa

ROOT = Path(__file__).resolve().parent.parent
D = Deck("C01-L18", "일반생물학")
_ol = D.line
def _line(s, x1, y1, x2, y2, color="gray", w=3, **k):
    return _ol(s, x1, y1, x2, y2, color=color, w=w, **k)
D.line = _line

D.cover("일반생물학 · 제18강", "배설계",
        "체액 · U/P 비 · 질소 노폐물 · 수생·육상동물의 수분 조절 · 네프론 · ADH · 헨레고리 · 말피기관", "Principles of Life 배설 범위")

D.slide("학습 목표", [
    "체액의 세 성질과 **U/P 비**로 신장 기능을 해석한다",
    "**암모니아·요소·요산**의 특성과 동물별 배설 방식을 설명한다",
    "수생동물의 **삼투 조절**(바다·민물 경골어류, 연어, 순응자/조절자)을 설명한다",
    "육상동물의 **탈수 문제**와 사막동물의 적응, 대사수를 설명한다",
    "**네프론, 한외여과, ADH와 아쿠아포린, 헨레고리, 말피기관**을 설명한다",
], kicker="OBJECTIVES", size=20)

D.section("1", "체액과 신장", "삼투압 · 이온 · 부피 · U/P")

s = D.slide("체액의 세 가지 성질", kicker="1.1 항상성의 대상")
for i, (t, b, c) in enumerate([("삼투압", "용질 입자의 총 농도\n물은 낮은 쪽 → 높은 쪽으로 이동", "sky"),
                               ("이온 조성", "Na⁺, K⁺, Cl⁻, Ca²⁺ …\n이온별 확산 방향을 결정", "paleg"),
                               ("부피", "정상 삼투압이어도\n부피가 늘면 조직이 붓는다", "palgr")]):
    D.box(s, 0.5 + i * 4.25, 1.6, 3.95, 0.9, t, fill=c, line="gray", size=18, bold=True, shape="round")
    D.text(s, 0.5 + i * 4.25, 2.6, 3.95, 1.5, b, size=14, align="c")
D.callout(s, 0.5, 4.5, 12.3, 2.2, "금붕어의 예", "어항 속 금붕어는 삼투로 매일 많은 물을 흡수하지만, 신장이 같은 속도로 묽은 소변을 내보내 **부피를 유지**한다. 물과 염의 균형 = 세 성질의 항상성.", size=15)

s = D.slide("삼투: 물은 어디로 가나", kicker="1.1 도식")
D.box(s, 1.2, 1.6, 4.6, 3.0, "", fill="sky", line="navy", shape="rect")
D.box(s, 7.5, 1.6, 4.6, 3.0, "", fill="palo", line="orange", shape="rect")
for i in range(3):
    for j in range(2):
        D.circle(s, 1.9 + i * 1.2, 2.3 + j * 1.2, 0.12, fill="navy")
for i in range(5):
    for j in range(4):
        D.circle(s, 7.9 + i * 0.85, 2.0 + j * 0.7, 0.12, fill="orange")
D.line(s, 5.9, 3.1, 7.4, 3.1, color="red", w=5, arrow=True)
D.text(s, 5.5, 3.2, 2.2, 0.5, "물 이동", size=13, color="red", align="c", bold=True)
D.text(s, 1.2, 4.7, 4.6, 0.5, "용질 적음 (삼투압 낮음)", size=14, align="c")
D.text(s, 7.5, 4.7, 4.6, 0.5, "용질 많음 (삼투압 높음)", size=14, align="c")
D.callout(s, 0.5, 5.5, 12.3, 1.3, "기억법", "용질이 적은 용액은 물이 많다 → 물은 **물이 많은 곳에서 적은 곳으로** 이동한다.", size=14)

s = D.slide("신장과 소변의 흐름", kicker="1.2 구조")
D.box(s, 0.8, 1.7, 2.6, 1.0, "신장 (네프론 ~100만 개)", fill="palr", line="red", size=13, bold=True, shape="round")
D.box(s, 4.3, 1.7, 2.2, 1.0, "요관", fill="paleg", line="gold", size=14, bold=True, shape="round")
D.box(s, 7.4, 1.7, 2.2, 1.0, "방광", fill="sky", line="navy", size=14, bold=True, shape="round")
D.box(s, 10.5, 1.7, 2.2, 1.0, "요도 → 체외", fill="palgr", line="green", size=14, bold=True, shape="round")
for x in (3.4, 6.5, 9.6):
    D.line(s, x, 2.2, x + 0.9, 2.2, color="navy", w=4, arrow=True)
D.callout(s, 0.8, 3.4, 11.9, 1.5, "입력 → 출력", "입력 = **혈장**, 출력 = **소변**. 신장은 혈장에서 물질을 선택적으로 제거해 **조성과 부피를 조절**한다.", size=15)
D.callout(s, 0.8, 5.2, 11.9, 1.5, "참고", "신장 위의 부신은 배설계가 아니라 내분비샘이다. 가재의 신장은 관 하나, 척추동물은 네프론 수백만 개.", size=14)

s = D.slide("U/P 비 = 소변 삼투압 ÷ 혈장 삼투압", kicker="1.3 해석")
D.table(s, 0.5, 1.5, 12.3, ["U/P", "소변", "혈장에 미치는 효과"], [
    ["< 1", "혈장보다 묽음", "물을 많이 내보냄 → 혈장이 **농축**"],
    ["= 1", "등장성", "삼투압 변화 없음"],
    ["> 1", "혈장보다 진함", "용질을 많이 내보냄 → 혈장이 **묽어짐**"]], widths=[1.8, 3.5, 7.0], size=14, rowh=0.65)
D.callout(s, 0.5, 4.6, 6.0, 2.2, "사람", "U/P 약 **0.1–4.0**. 물을 많이 마시면 묽은 소변, 탈수되면 진한 소변. 짠 음식 → U/P > 1로 염 배출.", size=13)
D.callout(s, 6.8, 4.6, 6.0, 2.2, "예: U/P 0.25", "혈장 100, 소변 25. 소변이 묽으므로 혈장에서 **물이 빠져** 혈장이 진해진다.", size=13)

s = D.slide("동물군별 최대 U/P", kicker="1.4 농축 능력")
D.table(s, 0.5, 1.5, 12.3, ["동물", "최대 U/P", "의미"], [
    ["어류·양서류·도마뱀·뱀·거북·수생 무척추동물", "약 1.0 이하", "혈장이 묽어지는 문제만 해결 가능"],
    ["조류", "약 2–3", "육상 탈수 대응에 유리"],
    ["곤충", "최대 약 8", "직장에서 물 회수"],
    ["포유류", "사막 설치류 20 이상", "가장 진한 소변"]], widths=[5.3, 2.8, 4.2], size=13, rowh=0.7)
D.callout(s, 0.5, 5.2, 12.3, 1.5, "핵심", "U/P > 1 소변을 만드는 동물은 **포유류, 조류, 곤충**뿐이다.", size=15)

s = D.slide("신장 밖의 염 배설: 염샘", kicker="1.5 신장 외")
D.box(s, 0.5, 1.6, 5.9, 2.6, "", fill="sky", line="navy", shape="round")
D.text(s, 0.7, 1.65, 5.5, 0.5, "누가?", size=16, bold=True, color="navy")
D.text(s, 0.7, 2.2, 5.5, 2.0, "해양 조류 (갈매기, 풀머갈매기)\n바다거북, 바다이구아나\n경골어류의 아가미 염 분비세포", size=14)
D.box(s, 6.8, 1.6, 6.0, 2.6, "", fill="palo", line="orange", shape="round")
D.text(s, 7.0, 1.65, 5.6, 0.5, "어떻게?", size=16, bold=True, color="orange")
D.text(s, 7.0, 2.2, 5.6, 2.0, "머리의 **염샘**이 혈장보다 진한 염 용액을 분비\n콧구멍·부리·눈가로 배출", size=14)
D.callout(s, 0.5, 4.6, 12.3, 2.0, "공통점", "①바닷물·먹이로 **염을 많이 섭취** ②신장의 농축 능력이 부족. 신장이 못하는 일을 염샘이 대신한다.", size=15)

D.section("2", "질소 노폐물", "암모니아 · 요소 · 요산")

s = D.slide("질소 노폐물은 어디서 오나", kicker="2.1 기원")
for i, (t, c) in enumerate([("탄수화물", "palgr"), ("지방", "palo"), ("단백질", "palv"), ("핵산", "sky")]):
    D.box(s, 0.6 + i * 3.1, 1.6, 2.8, 0.8, t, fill=c, line="gray", size=15, bold=True, shape="round")
D.box(s, 0.6, 3.2, 5.6, 0.8, "CO₂ + H₂O → 쉽게 배출", fill="paleg", line="gold", size=14, shape="round")
D.box(s, 6.8, 3.2, 5.9, 0.8, "아미노기 (–NH₂) → 질소 노폐물", fill="palr", line="red", size=14, shape="round")
D.line(s, 2.0, 2.4, 3.0, 3.2, color="gray"); D.line(s, 5.1, 2.4, 4.0, 3.2, color="gray")
D.line(s, 8.2, 2.4, 9.5, 3.2, color="gray"); D.line(s, 11.3, 2.4, 10.5, 3.2, color="gray")
D.callout(s, 0.6, 4.6, 12.1, 2.1, "오해 주의", "신장의 가장 큰 기능은 질소 배설이 **아니라** 물과 염 조절이다. 질소 배설은 동물군마다 방식이 크게 다르다.", size=15)

s = D.slide("세 가지 질소 노폐물", kicker="2.2 비교")
D.table(s, 0.4, 1.5, 12.5, ["", "암모니아", "요소", "요산"], [
    ["대표 동물", "수생동물, 어류", "포유류, 양서류, 연골어류", "곤충, 거미, 조류, 일부 파충류"],
    ["독성", "매우 높음", "낮음", "매우 낮음"],
    ["합성 비용", "없음", "ATP 소모", "ATP 가장 큼"],
    ["필요한 물", "매우 많음 (희석)", "적당", "거의 없음 (침전)"],
    ["용해도", "매우 잘 녹음", "잘 녹음", "거의 안 녹음"]], widths=[2.3, 3.4, 3.4, 3.4], size=13, rowh=0.6)
D.callout(s, 0.4, 5.6, 12.5, 1.2, "원리", "독성이 낮을수록 합성은 비싸지만 **물을 아낄 수 있다**. 환경의 물 사정이 방식을 결정한다.", size=14)

s = D.slide("환경에 따른 선택", kicker="2.3 적응")
D.box(s, 0.5, 1.6, 3.9, 2.4, "물속\n암모니아\n(아가미·체표 확산)", fill="sky", line="navy", size=15, bold=True, shape="round")
D.box(s, 4.7, 1.6, 3.9, 2.4, "물과 육지\n요소\n(독성 낮고 진하게)", fill="paleg", line="gold", size=15, bold=True, shape="round")
D.box(s, 8.9, 1.6, 3.9, 2.4, "건조 환경, 알\n요산\n(고체 침전)", fill="palo", line="orange", size=15, bold=True, shape="round")
D.callout(s, 0.5, 4.5, 12.3, 2.2, "발생 단계에 따른 전환", "올챙이는 아가미로 **암모니아**를 내보내고, 육상 생활하는 성체 개구리·두꺼비는 주로 **요소**를 만든다. 새의 흰 배설물은 요산이다.", size=15)

D.section("3", "수생동물의 삼투 조절", "고장성 · 저장성 · 등장성")

s = D.slide("삼투 용어", kicker="3.1 정의")
D.table(s, 0.5, 1.5, 12.3, ["용어", "체액 vs 환경", "예"], [
    ["등장성 (isosmotic)", "같다", "대부분의 해양 무척추동물 (≈1 Osm)"],
    ["고장성 (hyperosmotic)", "체액이 더 높다", "모든 민물 동물"],
    ["저장성 (hyposmotic)", "체액이 더 낮다", "바다 경골어류 (300–350 mOsm)"]], widths=[3.5, 3.3, 5.5], size=14, rowh=0.7)
D.callout(s, 0.5, 4.6, 12.3, 2.0, "삼투몰농도", "**1 Osm** = 용질 입자 6×10²³개가 1 L에 녹은 상태. 바닷물은 약 1 Osm (1,000 mOsm).", size=15)

s = D.slide("바다 경골어류: 마시고 배출한다", kicker="3.2 저장성")
D.box(s, 4.3, 2.4, 4.6, 1.6, "바다 경골어류\n체액 300–350 mOsm", fill="sky", line="navy", size=15, bold=True, shape="oval")
D.line(s, 5.5, 2.3, 5.5, 1.5, color="red", w=4, arrow=True); D.text(s, 3.2, 1.35, 2.3, 0.5, "물 삼투 유출", size=13, color="red")
D.line(s, 7.6, 1.5, 7.6, 2.3, color="navy", w=4, arrow=True); D.text(s, 7.7, 1.35, 3.2, 0.5, "Na⁺·Cl⁻ 확산 유입", size=13, color="navy")
D.line(s, 3.0, 3.2, 4.3, 3.2, color="green", w=4, arrow=True); D.text(s, 0.4, 3.0, 2.6, 0.5, "바닷물을 마심", size=13, color="green", align="r")
D.line(s, 6.6, 4.0, 6.6, 4.8, color="orange", w=4, arrow=True); D.text(s, 6.8, 4.3, 5.5, 0.5, "아가미 Na⁺·Cl⁻ 능동 배출 + 소량 소변", size=13, color="orange")
D.callout(s, 0.5, 5.5, 12.3, 1.3, "비용", "대사에너지의 약 10% 안팎을 소비. 소변(U/P ≈ 1)만으로는 염 문제를 못 푼다.", size=14)

s = D.slide("민물 경골어류: 마시지 않고 흡수한다", kicker="3.3 고장성")
D.box(s, 4.3, 2.4, 4.6, 1.6, "민물 경골어류\n환경보다 고장성", fill="palo", line="orange", size=15, bold=True, shape="oval")
D.line(s, 5.5, 1.5, 5.5, 2.3, color="navy", w=4, arrow=True); D.text(s, 2.5, 1.35, 3.0, 0.5, "물 삼투 유입", size=13, color="navy", align="r")
D.line(s, 7.6, 2.3, 7.6, 1.5, color="red", w=4, arrow=True); D.text(s, 7.7, 1.35, 3.2, 0.5, "염 확산 유출", size=13, color="red")
D.line(s, 6.6, 4.0, 6.6, 4.8, color="navy", w=4, arrow=True); D.text(s, 6.8, 4.3, 5.8, 0.5, "다량의 묽은 소변 (U/P < 1)", size=13, color="navy")
D.line(s, 3.0, 3.2, 4.3, 3.2, color="green", w=4, arrow=True); D.text(s, 0.4, 3.0, 2.6, 0.5, "아가미 능동 흡수", size=13, color="green", align="r")
D.callout(s, 0.5, 5.5, 12.3, 1.3, "조상의 흔적", "민물 동물은 바다 조상보다 체액이 절반 이하로 묽다. 차이가 작을수록 유지 비용이 줄어든다.", size=14)

s = D.slide("두 환경 비교", kicker="3.4 요약")
D.table(s, 0.4, 1.5, 12.5, ["", "바다 경골어류", "민물 경골어류"], [
    ["체액 상태", "저장성", "고장성"],
    ["물 이동", "몸 밖으로", "몸 안으로"],
    ["이온", "확산으로 유입", "확산으로 유출"],
    ["물 마심", "마신다", "마시지 않는다"],
    ["소변", "소량, U/P ≈ 1", "다량, U/P < 1"],
    ["아가미 일", "Na⁺·Cl⁻ 배출", "Na⁺·Cl⁻ 흡수"]], widths=[2.6, 4.9, 5.0], size=13, rowh=0.55)

s = D.slide("연어: 환경이 바뀌면 전부 뒤집는다", kicker="3.5 이동성 종")
D.box(s, 0.6, 1.6, 5.6, 3.3, "", fill="palo", line="orange", shape="round")
D.text(s, 0.8, 1.65, 5.2, 0.5, "민물에서", size=16, bold=True, color="orange")
D.text(s, 0.8, 2.2, 5.2, 2.6, "물 마시지 않음\n아가미가 이온 **흡수**\n다량의 묽은 소변", size=14)
D.box(s, 6.6, 1.6, 6.1, 3.3, "", fill="sky", line="navy", shape="round")
D.text(s, 6.8, 1.65, 5.7, 0.5, "바다에서", size=16, bold=True, color="navy")
D.text(s, 6.8, 2.2, 5.7, 2.6, "물을 마심\n아가미가 이온 **배출**\n소량의 소변", size=14)
D.callout(s, 0.6, 5.2, 12.1, 1.5, "조절", "프로락틴 등 호르몬이 전환을 조절한다. 연어, 철갑상어, 뱀장어는 환경에 따라 고장성과 저장성 조절자를 오간다.", size=14)

s = D.slide("삼투순응자 vs 삼투조절자", kicker="3.6 유형")
D.box(s, 0.5, 1.6, 6.0, 2.4, "삼투순응자\n체액이 환경에 따라 변함\n(대부분 해양 무척추동물, 홍합)", fill="paleg", line="gold", size=14, shape="round")
D.box(s, 6.8, 1.6, 6.0, 2.4, "삼투조절자\n환경과 무관하게 체액 일정\n(푸른 게: 기수에서 조절)", fill="sky", line="navy", size=14, shape="round")
D.line(s, 1.2, 6.5, 5.2, 4.7, color="gray", w=3)
D.line(s, 7.4, 6.4, 7.8, 5.2, color="navy", w=4); D.line(s, 7.8, 5.2, 12.0, 4.9, color="navy", w=4)
D.text(s, 0.5, 6.5, 5.5, 0.5, "홍합: 체액 = 환경 (1:1 직선)", size=12)
D.text(s, 7.2, 6.5, 5.7, 0.5, "푸른 게: 낮은 환경에서 평평", size=12)
D.text(s, 5.2, 4.2, 2.4, 0.5, "체액 삼투압 vs 환경", size=11, align="c")

D.section("4", "육상동물의 탈수", "증발 · 지질 층 · 사막")

s = D.slide("육상의 가장 큰 위협: 증발", kicker="4.1")
D.box(s, 0.5, 1.6, 5.9, 3.2, "", fill="sky", line="navy", shape="round")
D.text(s, 0.7, 1.65, 5.5, 0.5, "습윤성 (humic)", size=16, bold=True, color="navy")
D.text(s, 0.7, 2.2, 5.5, 2.5, "외피가 물을 잘 통과\n노래기, 지네, 달팽이, 양서류\n피부 증발 ≈ 열린 물 표면\n→ 습한 곳에 머무르는 **행동 조절**", size=14)
D.box(s, 6.8, 1.6, 6.0, 3.2, "", fill="palo", line="orange", shape="round")
D.text(s, 7.0, 1.65, 5.6, 0.5, "건조성 (xeric)", size=16, bold=True, color="orange")
D.text(s, 7.0, 2.2, 5.6, 2.5, "지질(왁스) 층이 증발을 막음\n포유류, 조류, 파충류, 곤충, 거미\n오래 노출된 곳에서 활동 가능", size=14)
D.callout(s, 0.5, 5.2, 12.3, 1.5, "참고", "육상 척추동물 혈장 삼투압은 대개 300–350 mOsm으로 조상의 값을 유지한다.", size=14)

s = D.slide("사막동물의 적응", kicker="4.2")
D.table(s, 0.5, 1.5, 12.3, ["전략", "내용"], [
    ["행동", "낮에는 굴, 서늘한 밤에 활동"],
    ["피부·대변", "수분 손실이 매우 적고 대변이 건조"],
    ["신장", "혈장의 10–20배 소변. 캥거루쥐 U/P 10–20"],
    ["물 공급", "마른 씨앗 + **대사수** (유기물 산화로 생긴 H₂O)"]], widths=[2.8, 9.5], size=14, rowh=0.7)
D.callout(s, 0.5, 5.0, 12.3, 1.7, "대사수", "모든 동물이 만들지만, 물을 아끼는 사막동물 수분 수지에서는 핵심이다. 낙타는 같은 크기의 포유류보다 소변 농축 능력이 높다.", size=14)

D.section("5", "네프론과 소변 생성", "여과 · 재흡수 · ADH · 헨레고리")

s = D.slide("소변 생성 두 단계", kicker="5.1")
D.box(s, 0.5, 1.8, 3.4, 1.1, "혈장", fill="palr", line="red", size=16, bold=True, shape="round")
D.box(s, 5.0, 1.8, 3.4, 1.1, "원뇨 (여과액)", fill="paleg", line="gold", size=16, bold=True, shape="round")
D.box(s, 9.5, 1.8, 3.3, 1.1, "최종 소변", fill="sky", line="navy", size=16, bold=True, shape="round")
D.line(s, 3.9, 2.35, 5.0, 2.35, color="navy", w=4, arrow=True); D.text(s, 3.6, 1.7, 1.8, 0.5, "한외여과", size=11, align="c")
D.line(s, 8.4, 2.35, 9.5, 2.35, color="navy", w=4, arrow=True); D.text(s, 8.1, 1.7, 1.8, 0.5, "세관 가공", size=11, align="c")
D.callout(s, 0.5, 3.6, 6.0, 2.8, "재흡수", "소변(관) → 혈액으로 되돌림. 물, Na⁺, Cl⁻, 포도당, 아미노산 등.", size=14)
D.callout(s, 6.8, 3.6, 6.0, 2.8, "분비", "혈액 → 관으로 보탬. 예: PAH. 배설량이 여과량보다 크면 분비의 증거.", size=14)

s = D.slide("사구체와 한외여과", kicker="5.2 보먼주머니")
D.circle(s, 3.2, 3.5, 1.7, fill="sky", line="navy")
D.circle(s, 3.2, 3.5, 0.9, fill="palr", line="red", text="사구체", size=13, bold=True)
D.text(s, 1.2, 5.3, 4.1, 0.5, "보먼주머니 + 사구체", size=13, align="c")
D.line(s, 3.2, 1.6, 3.2, 2.6, color="red", w=4, arrow=True); D.text(s, 3.4, 1.6, 2.5, 0.5, "고압의 혈액", size=12, color="red")
D.line(s, 4.3, 3.5, 5.7, 3.5, color="navy", w=4, arrow=True)
D.callout(s, 6.0, 1.5, 6.9, 2.4, "여과 장벽", "혈압이 혈장을 벽의 틈 너머로 밀어낸다. **혈구·큰 단백질은 남고**, 물·염·포도당·아미노산은 통과.", size=13)
D.callout(s, 6.0, 4.1, 6.9, 2.6, "원뇨의 성질", "혈구·단백질이 없는 혈장과 같은 조성, **등장성**. 어류 일부, 양서류, 조류, 포유류와 오징어·문어·가재도 한외여과를 쓴다.", size=13)

s = D.slide("사구체 여과율 (GFR)", kicker="5.3 정량")
D.callout(s, 0.5, 1.5, 6.0, 2.2, "사람", "분당 약 **120 mL**, 하루 약 170 L. 물·이온의 99% 이상 재흡수.", size=14)
D.callout(s, 6.8, 1.5, 6.0, 2.2, "왜 많이 거르고 되찾나?", "독소·노폐물을 빠르게 제거하고 조성을 신속히 미세 조정할 수 있다.", size=14)
D.table(s, 0.5, 4.0, 12.3, ["이눌린 표지물질", "수치", "결과"], [
    ["혈장 / 소변 / 소변량", "1 mg/mL / 125 mg/mL / 1 mL/분", "배설 125 mg/분"],
    ["GFR", "125 mg/분 ÷ 1 mg/mL", "**125 mL/분**"]], widths=[3.5, 5.3, 3.5], size=13, rowh=0.55)

s = D.slide("재흡수인가 분비인가", kicker="5.4 판정")
D.table(s, 0.5, 1.5, 12.3, ["물질", "여과량 (GFR 125)", "배설량", "판정"], [
    ["이눌린", "125 mg/분", "125 mg/분", "여과만 (표지)"],
    ["PAH", "0.01×125 = 1.25 mg/분", "5.85 mg/분", "**분비**"],
    ["Na⁺", "0.14×125 = 17.5 mEq/분", "0.07 mEq/분", "**재흡수**"]], widths=[2.0, 4.3, 3.0, 3.0], size=14, rowh=0.7)
D.callout(s, 0.5, 4.5, 12.3, 2.2, "판정 규칙", "배설량 < 여과량 → **재흡수**. 배설량 > 여과량 → **분비**. 같으면 여과만 된 것.", size=15)

s = D.slide("양서류 네프론의 구간별 일", kicker="5.5")
for i, (t, c) in enumerate([("보먼주머니", "palr"), ("근위세관", "sky"), ("중간 구간", "paleg"), ("원위세관", "palo")]):
    D.box(s, 0.4 + i * 3.15, 1.6, 2.9, 0.9, t, fill=c, line="gray", size=15, bold=True, shape="round")
    if i < 3:
        D.line(s, 3.3 + i * 3.15, 2.05, 3.55 + i * 3.15, 2.05, color="navy", w=3, arrow=True)
D.callout(s, 0.4, 3.0, 6.1, 3.7, "근위세관", "아쿠아포린 **항상** 있음 → 물 투과성 높음. Na⁺·Cl⁻ 능동 재흡수, 물이 삼투로 따라감, 포도당·아미노산 회수. **부피는 크게 감소, 삼투압은 혈장과 같음**.", size=13)
D.callout(s, 6.8, 3.0, 6.1, 3.7, "원위세관", "Na⁺·Cl⁻ 능동수송은 항상. **물 투과성은 가변** (아쿠아포린 삽입/회수) → ADH가 지배.", size=13)

s = D.slide("ADH가 물 투과성을 조절한다", kicker="5.6 항이뇨호르몬")
D.box(s, 0.5, 1.6, 6.0, 3.1, "", fill="palr", line="red", shape="round")
D.text(s, 0.7, 1.65, 5.6, 0.5, "ADH 높음 (항이뇨)", size=16, bold=True, color="red")
D.text(s, 0.7, 2.2, 5.6, 2.4, "아쿠아포린 막에 **삽입**\n물이 염을 따라 삼투로 이동\n소량, 혈장과 등장성 (U/P ≈ 1)", size=14)
D.box(s, 6.8, 1.6, 6.0, 3.1, "", fill="sky", line="navy", shape="round")
D.text(s, 7.0, 1.65, 5.6, 0.5, "ADH 낮음 (이뇨)", size=16, bold=True, color="navy")
D.text(s, 7.0, 2.2, 5.6, 2.4, "아쿠아포린 **회수**\n염만 빠져나가고 물은 남음\n다량의 묽은 소변 (U/P < 1)", size=14)
D.callout(s, 0.5, 5.0, 12.3, 1.7, "되먹임", "혈장이 진해지거나 부피가 줄면 ADH ↑, 혈장이 묽으면 ADH ↓. 시상하부 → 뇌하수체 후엽에서 분비.", size=14)

s = D.slide("포유류 집합관: 진한 소변", kicker="5.7")
D.text(s, 0.5, 1.5, 4.0, 0.5, "양서류", size=15, bold=True, align="c")
D.box(s, 0.9, 2.1, 3.2, 3.0, "", fill="palgr", line="green", shape="rect")
D.text(s, 0.9, 5.2, 3.2, 0.5, "조직액 모두 ≈ 혈장\n→ 소변 U/P ≈ 1이 한계", size=12, align="c")
D.text(s, 5.0, 1.5, 4.0, 0.5, "포유류 수질", size=15, bold=True, align="c")
for k, (c, t) in enumerate([("paleg", "300"), ("palo", "600"), ("palr", "900"), ("red", "1,200")]):
    D.box(s, 5.4, 2.1 + k * 0.75, 3.2, 0.75, t + " mOsm", fill=c, line="gray", size=13, shape="rect", color="ink" if c != "red" else "white")
D.text(s, 5.0, 5.2, 4.0, 0.5, "깊을수록 고장성 → 집합관이 물을 잃음", size=12, align="c")
D.callout(s, 9.4, 1.6, 3.5, 4.6, "AQP2", "ADH 없음: 세포 내 소포에 격리\nADH 있음: 막으로 이동 → 물 투과성 ↑\n씻어 내면 다시 소포로.", size=12)

s = D.slide("헨레고리와 향류 증폭", kicker="5.8")
D.box(s, 0.6, 1.6, 4.0, 1.0, "피질 (≈ 300 mOsm)", fill="paleg", line="gold", size=14, shape="rect")
D.box(s, 0.6, 2.6, 4.0, 2.4, "수질 (→ 1,200 mOsm)", fill="palr", line="red", size=14, shape="rect")
D.line(s, 4.0, 1.7, 4.0, 4.8, color="navy", w=5, arrow=True); D.text(s, 3.5, 5.0, 1.0, 0.4, "내려감", size=11)
D.line(s, 4.4, 4.8, 4.4, 1.7, color="orange", w=5, arrow=True); D.text(s, 4.35, 5.0, 1.0, 0.4, "올라감", size=11)
D.callout(s, 5.0, 1.6, 7.8, 2.4, "원리", "내려가고 올라가는 관액이 **반대 방향(향류)**. 올라가는 쪽의 작은 이온 능동수송 효과가 곱해져 수질 깊이에 따른 큰 기울기를 만든다.", size=13)
D.callout(s, 5.0, 4.2, 7.8, 2.5, "역할", "헨레고리 자체가 소변을 진하게 하는 것이 아니라 **집합관이 농축할 환경을 준비**한다. 직혈관(vasa recta)이 기울기를 보존. 헨레고리가 길수록 농축 능력이 큼.", size=13)

s = D.slide("곤충의 말피기관", kicker="5.9")
for i, (t, c) in enumerate([("혈림프", "palr"), ("말피기관\nKCl 분비 → 물", "sky"), ("후장·직장\n재흡수", "paleg"), ("배설물\n(요산 침전)", "palo")]):
    D.box(s, 0.4 + i * 3.15, 1.6, 2.9, 1.3, t, fill=c, line="gray", size=13, bold=True, shape="round")
    if i < 3:
        D.line(s, 3.3 + i * 3.15, 2.25, 3.55 + i * 3.15, 2.25, color="navy", w=3, arrow=True)
D.table(s, 0.4, 3.3, 12.5, ["", "척추동물 네프론", "곤충 말피기관"], [
    ["원뇨 형성", "혈압에 의한 한외여과", "KCl 능동 **분비** + 삼투"],
    ["조정", "세관에서 재흡수·분비", "후장·직장에서 재흡수, KCl 재사용"],
    ["질소 노폐물", "암모니아/요소/요산", "요산"]], widths=[2.3, 5.0, 5.2], size=13, rowh=0.55)

D.slide("핵심 정리", [
    "체액 = **삼투압·이온·부피** · 신장은 혈장 조성을 조절 · **U/P < 1 / > 1**",
    "질소 노폐물: **암모니아(독성↑, 물↑) · 요소 · 요산(독성↓, 비용↑)**",
    "바다 경골어류: 저장성, 마시고 **배출** / 민물: 고장성, 마시지 않고 **흡수**",
    "육상: **지질 층, 대사수, 진한 소변(U/P ≫ 1)** · 염샘으로 신장 밖 배설",
    "**한외여과 → 재흡수·분비**, **ADH + 아쿠아포린**, **헨레고리 향류 증폭**, 곤충 **말피기관**",
], kicker="SUMMARY", size=19)

out = ROOT / "slides" / "C01-L18.pptx"
out.parent.mkdir(exist_ok=True)
D.save(out)
print("saved", out)
