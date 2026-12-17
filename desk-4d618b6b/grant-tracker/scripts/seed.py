# 최초 1회용: 2026-12-14 조사분을 _grants/*.md 로 만든다. 이후에는 md 파일을 직접 고친다.
import os, yaml

CHECKED = "2026-12-14"
G = []
def add(**k):
    k.setdefault("last_checked", CHECKED)
    G.append(k)

# ---------- 과학기술정보통신부 ----------
add(id="msit-basic-ind1-2026", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="기초연구사업(개인연구) 1차 신규과제", cycle=2026, round="1차",
    announce_date="2025-11-13", apply_start=None, apply_end=None,
    scale="리더·핵심·신진·세종과학펠로우십 등 개인연구. 기본연구 복원", eligibility="개인연구 책임자",
    tags=["기초연구", "신진", "중견"], expected_2027="2026-11", expected_basis="확인",
    status="마감", sources=["https://architecture.snu.ac.kr/wp-content/uploads/2025/11/20251126_014126.pdf",
                            "https://research.uos.ac.kr/index%2Ephp/node/8237"],
    note="과기정통부 공고 제2025-1005호. 2027년 주기는 msit-basic-ind1-2027 참조")
add(id="msit-basic-ind1-2027", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="기초연구사업(개인연구) 1차 신규과제", cycle=2027, round="1차",
    announce_date="2026-11-05", apply_start="2026-11-25", apply_end="2026-12-10",
    scale="2027 기초연구 2조 9,102억 원, 개인기초 신규 5,318과제. 리더(A·B), 핵심(C·B·A·도약형·한우물파기), 신진(B·A·지역장기), 세종과학펠로우십",
    eligibility="유형별 상이. 논문·특허 정량평가 폐지, 발표평가·영문계획서 확대",
    tags=["기초연구", "신진", "중견"], expected_2027="2026-11", expected_basis="확인",
    status="마감", sources=["https://eiec.kdi.re.kr/policy/materialView.do?num=289133&topic=L",
                            "https://www.syu.ac.kr/rnd/?p=16881", "https://www.korea.kr/multi/visualNewsView.do?newsId=148975285"],
    note="핵심연구(C·B·A·도약형) 기관승인 12.9, 리더·한우물파기·신진·세종 기관승인 12.10")
add(id="msit-basic-global-matching", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="기초연구사업 핵심연구(글로벌매칭형)", cycle=2026, round="2차",
    announce_date="2026-01", apply_start=None, apply_end=None,
    scale="해외 공동연구 매칭형 핵심연구", eligibility="개인연구 책임자",
    tags=["기초연구", "국제협력"], expected_2027="2027-01", expected_basis="계획",
    status="마감", sources=["https://hknu.ac.kr/bbs/sanhak/354/90522/artclView.do",
                            "https://www.korea.kr/multi/visualNewsView.do?newsId=148975285"],
    note="2027년은 1월 공고, 3월 접수, 12월 1일 개시 계획")
add(id="msit-basic-ind2-2026", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="기초연구사업(개인연구) 2차 신규과제", cycle=2026, round="2차",
    announce_date="2026-04-03", apply_start="2026-04-22", apply_end="2026-05-06",
    scale="도전형(연 1억 내외, 50개 내외), 전략형(연 2억 내외), 기본연구B·A. 선정 2,496과제 1,520억 원",
    eligibility="개인연구 수행 중인 책임자는 도전형만 신청 가능(수정 공고)",
    tags=["기초연구", "신진", "중견"], expected_2027="2027-03", expected_basis="계획",
    status="마감", sources=["https://www.syu.ac.kr/rnd/?p=15078", "https://research.uos.ac.kr/index%2ephp/node/8620",
                            "https://m.korea.kr/news/policyNewsView.do?newsId=148970605"],
    note="2027년 2차는 전략형·기본연구B·A와 신진연구자 인프라 지원. 3월 공고, 4월 접수, 9월 1일 개시 계획")
add(id="msit-basic-group1-2027", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="기초연구사업(집단연구) 1차: 국가연구소(NRL2.0), 미래연구센터, 기초연구실", cycle=2027, round="1차",
    announce_date="2026-12", apply_start="2027-02", apply_end=None,
    scale="집단연구", eligibility="연구그룹",
    tags=["기초연구", "집단연구"], expected_2027="2026-12", expected_basis="계획",
    status="예정", sources=["https://www.korea.kr/multi/visualNewsView.do?newsId=148975285"],
    note="NRL2.0 7월 1일, 미래연구센터·기초연구실 8월 1일 개시 계획")
add(id="msit-biomed", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="바이오·의료기술개발사업 신규과제(차수별 RFP)", cycle=2026, round="3차·5차 확인",
    announce_date="2026-04", apply_start=None, apply_end="2026-04-22",
    scale="RFP별 상이. 예: 3차 AI 기반 합성 mRNA 구조체 설계(총 90억), 신종감염병 디지털전임상 플랫폼(총 108억)",
    eligibility="RFP별 상이", tags=["바이오의료", "RFP"], expected_2027="2027-01~07 수시", expected_basis="추정",
    status="마감", sources=["https://www.syu.ac.kr/rnd/14961-2/", "https://thevc.kr/grants/d2c748c6d294eff1c2acf286"],
    note="3차 공고 제2026-0359호(~4.22). 5차 2026.6.12~7.13. 1·2·4차 공고일은 미확인")
add(id="msit-national-scientist-2026", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="국가과학자지원사업(리더급 국가과학기술자)", cycle=2026, round="단일",
    announce_date="2026-09-11", apply_start="2026-09-21", apply_end="2026-10-12",
    scale="리더급 연구자 선정·예우", eligibility="기관 추천(기관당 최대 3명)",
    tags=["리더급"], expected_2027="2027-09", expected_basis="추정",
    status="마감", sources=["https://www.syu.ac.kr/rnd/?p=16346", "https://research.uos.ac.kr/index%2ephp/node/8876"], note="")
add(id="msit-hfsp-2026", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="휴먼프론티어과학프로그램(HFSP) 협력사업(사전지원)", cycle=2026, round="단일",
    announce_date="2026-07-08", apply_start=None, apply_end="2026-07-31",
    scale="HFSP 신청 준비 지원", eligibility="HFSP 신청 예정 연구자",
    tags=["국제협력", "생명과학"], expected_2027="2027-07", expected_basis="추정",
    status="마감", sources=["https://www.syu.ac.kr/rnd/?p=15778"], note="과기정통부 공고 제2026-0737호")
add(id="msit-tier-hub-2026", ministry="과학기술정보통신부", agency="한국연구재단", category="정부",
    program="해외우수연구기관협력허브구축(탑-티어 협력 플랫폼, 글로벌 연구네트워크 확산)", cycle=2026, round="단일",
    announce_date="2026-02-10", apply_start=None, apply_end=None,
    scale="해외 우수기관 공동연구", eligibility="기관·연구팀",
    tags=["국제협력"], expected_2027="2027-02", expected_basis="추정",
    status="마감", sources=["https://architecture.snu.ac.kr/wp-content/uploads/2026/02/20260223_015315.pdf"], note="")
add(id="multi-meddevice-2026", ministry="범부처(과기·산업·복지·식약)", agency="범부처의료기기연구개발사업단", category="정부",
    program="범부처 첨단 의료기기 연구개발사업 1차 신규과제", cycle=2026, round="1차",
    announce_date="2026-02-06", apply_start=None, apply_end=None,
    scale="2026년 국비 593.25억 원, 신규 106과제. 7년 9,408억 원", eligibility="산·학·연·병",
    tags=["의료기기"], expected_2027="2027-02", expected_basis="추정",
    status="마감", sources=["https://dailypharm.com/user/news/335686", "https://research.uos.ac.kr/index%2Ephp/ntis?page=4"], note="")

# ---------- 교육부 ----------
add(id="moe-stem-2026-29", ministry="교육부", agency="한국연구재단", category="정부",
    program="이공분야 학술연구지원사업(박사후국내연수, 박사과정생연구장려금 등)", cycle=2026, round="단일",
    announce_date="2026-01-22", apply_start="2026-04-07", apply_end="2026-04-14",
    scale="박사후국내연수 연 6천만 원(150 내외), 박사과정생연구장려금 연 2,500만 원(600 내외)",
    eligibility="박사후: 학위 취득 5년 이내. 교육부·과기정통부 개인연구 책임자 1개 신청 제한",
    tags=["학문후속세대", "박사후"], expected_2027="2027-01", expected_basis="추정",
    status="마감", sources=["https://architecture.snu.ac.kr/wp-content/uploads/2026/01/20260129_012429.pdf",
                            "https://www.syu.ac.kr/rnd/?p=14894"],
    note="교육부 공고 제2026-29호. 접수일은 박사후국내연수 기준")
add(id="moe-stem-2026-30", ministry="교육부", agency="한국연구재단·KBSI 국가연구시설장비진흥센터", category="정부",
    program="이공분야 학술연구지원사업(연구장비 운영 지원)", cycle=2026, round="단일",
    announce_date="2026-01-22", apply_start="2026-02-11", apply_end="2026-02-24",
    scale="공고문 확인", eligibility="대학 연구장비 운영 주체", tags=["연구장비"],
    expected_2027="2027-01", expected_basis="추정", status="마감",
    sources=["https://architecture.snu.ac.kr/wp-content/uploads/2026/01/20260129_010806.pdf"], note="교육부 공고 제2026-30호")
add(id="moe-hss-2026", ministry="교육부", agency="한국연구재단", category="정부",
    program="인문사회분야 학술연구지원사업", cycle=2026, round="단일",
    announce_date="2026-01-09", apply_start="2026-02-02", apply_end="2026-03-11",
    scale="신진·중견·우수학자·공동연구 등", eligibility="인문사회 연구자", tags=["인문사회"],
    expected_2027="2027-01", expected_basis="추정", status="마감",
    sources=["https://architecture.snu.ac.kr/wp-content/uploads/2026/01/20260123_075555.pdf"], note="교육부 공고 제2026-5호. 의학 연구자는 해당 적음")

# ---------- 보건복지부·KHIDI ----------
add(id="mohw-hrd1-2026", ministry="보건복지부", agency="한국보건산업진흥원", category="정부",
    program="보건의료기술 연구개발사업 제1차 통합공고", cycle=2026, round="1차",
    announce_date="2025-12-31", apply_start="2025-12-31", apply_end="2026-01-30",
    scale="19개 사업 252과제 625억 원. 2026 신규과제 전체 1,715억 원",
    eligibility="RFP별. 2026 신규사업부터 연구데이터관리계획 제출",
    tags=["보건의료", "의사과학자", "중개연구"], expected_2027="2026-12 말", expected_basis="추정",
    status="마감", sources=["https://www.medicaltimes.com/Main/News/NewsView.html?ID=1166663",
                            "https://dailypharm.com/user/news/334419",
                            "https://grant-documents.thevc.kr/289798_1.%2B2026%EB%85%84%EB%8F%84%2B%EC%A0%9C1%EC%B0%A8%2B%EB%B3%B4%EA%B1%B4%EC%9D%98%EB%A3%8C%EA%B8%B0%EC%88%A0%2B%EC%97%B0%EA%B5%AC%EA%B0%9C%EB%B0%9C%EC%82%AC%EC%97%85%2B%EC%8B%A0%EA%B7%9C%EC%A7%80%EC%9B%90%2B%EB%8C%80%EC%83%81%EA%B3%BC%EC%A0%9C%2B%ED%86%B5%ED%95%A9%2B%EC%9E%AC%EA%B3%B5%EA%B3%A0%EB%AC%B8_%EC%88%98%EC%A0%95.pdf"],
    note="글로벌 의사과학자 양성, 임상현장 수요연계형 중개연구, 저출산 극복 등 계속사업 9개 포함. 재공고 2026.2.9(공고 제2026-123호)")
add(id="mohw-neca-pcor-2026", ministry="보건복지부", agency="한국보건의료연구원 환자중심연구사업단", category="정부",
    program="환자중심 의료기술 최적화 연구사업", cycle=2026, round="단일",
    announce_date="2025-12-30", apply_start="2025-12-30", apply_end="2026-01-30",
    scale="공고금액 4억 원. 과제당 연 1억 원 이내", eligibility="RFP별", tags=["임상근거"],
    expected_2027="2026-12 말", expected_basis="추정", status="마감",
    sources=["https://www.ntis.go.kr/rndgate/eg/un/ra/view.do?roRndUid=1252662"], note="")
add(id="mohw-global-collab1-2026", ministry="보건복지부", agency="한국보건산업진흥원", category="정부",
    program="글로벌연구협력지원사업 제1차", cycle=2026, round="1차",
    announce_date="2026-01-07", apply_start=None, apply_end=None,
    scale="공고문 확인", eligibility="RFP별", tags=["국제협력", "보건의료"],
    expected_2027="2027-01", expected_basis="추정", status="마감",
    sources=["https://grant-documents.thevc.kr/286493_1.+2026%EB%85%84%EB%8F%84+%EC%A0%9C1%EC%B0%A8+%EA%B8%80%EB%A1%9C%EB%B2%8C%EC%97%B0%EA%B5%AC%ED%98%91%EB%A0%A5%EC%A7%80%EC%9B%90%EC%82%AC%EC%97%85+%EC%8B%A0%EA%B7%9C%EC%A7%80%EC%9B%90+%EB%8C%80%EC%83%81%EA%B3%BC%EC%A0%9C+%EA%B3%B5%EA%B3%A0%EB%AC%B8.pdf"],
    note="보건복지부공고 제2026-21호")
add(id="mohw-hrd2-2026", ministry="보건복지부", agency="한국보건산업진흥원", category="정부",
    program="보건의료기술 연구개발사업 제2차 통합공고", cycle=2026, round="2차",
    announce_date="2026-04-07", apply_start="2026-04-07", apply_end="2026-05-07",
    scale="7월 개시 과제(6개 사업, 159억 원 계획)",
    eligibility="글로벌 액셀러레이터 기반 스케일업, 연구자주도 임상연구, 지역의료혁신 R&D",
    tags=["보건의료", "임상연구"], expected_2027="2027-04", expected_basis="추정",
    status="마감", sources=["https://www.mohw.go.kr/board.es?mid=a10501010100&bid=0003&act=view&list_no=1490016&tag=&nPage=1"],
    note="보건복지부공고 제2026-313호. 지역의료혁신은 접수 5.19까지")
add(id="mohw-arpah-2026", ministry="보건복지부", agency="한국보건산업진흥원(한국형 ARPA-H)", category="정부",
    program="한국형 ARPA-H 프로젝트 신규과제 통합공고", cycle=2026, round="단일",
    announce_date="2026-06-01", apply_start=None, apply_end=None,
    scale="프로젝트형 RFP", eligibility="RFP별", tags=["임무지향"],
    expected_2027="2027-06", expected_basis="추정", status="마감",
    sources=["https://mohw.go.kr/board.es?act=view&bid=0003&list_no=1490704&mid=a10501010100&nPage=1&tag="], note="")
add(id="kddf-2-2026", ministry="보건복지부·과기정통부·산업통상부", agency="국가신약개발재단", category="정부",
    program="국가신약개발사업 제2차 통합공고", cycle=2026, round="2차",
    announce_date="2026-06-01", apply_start="2026-06-04", apply_end="2026-07-01",
    scale="신약 기반 확충(유효·선도물질, 대학·의료기관 가능), 생태계 구축, 임상개발",
    eligibility="분야별 상이", tags=["신약"], expected_2027="2027-06", expected_basis="추정",
    status="마감", sources=["https://www.htdream.kr/main/pubAmt/addPubAmtView2.do?pbanId=8829", "https://www.syu.ac.kr/rnd/?p=15612"],
    note="국가신약개발재단 공고 제2026-02호. 1차 공고일 미확인")
add(id="mohw-vaccine2-2026", ministry="보건복지부", agency="백신실용화기술개발사업단", category="정부",
    program="백신실용화기술개발사업 제2차", cycle=2026, round="2차",
    announce_date="2026-06-11", apply_start="2026-06-11", apply_end="2026-07-10",
    scale="공고문 확인", eligibility="중소기업 중심", tags=["백신"],
    expected_2027="2027-06", expected_basis="추정", status="마감",
    sources=["https://thevc.kr/grants/31575949237973318f1431fd"], note="")
add(id="mohw-mdphd-grad-2027", ministry="보건복지부", agency="한국보건산업진흥원", category="정부",
    program="2027 융합형 의사과학자 양성사업(대학원과정) 신규 참여기관 모집", cycle=2027, round="단일",
    announce_date="2026-10-27", apply_start=None, apply_end=None,
    scale="2027.3월부터 3년. 전일제 대학원생 1인당 연 5,000만 원", eligibility="의과대학 등 기관 단위",
    tags=["의사과학자", "인력양성"], expected_2027="2026-10", expected_basis="확인",
    status="마감", sources=["https://dailymedi.com/news/news_view.php?wr_id=941947"], note="")
add(id="mohw-global-ps-mentoring", ministry="보건복지부", agency="한국보건산업진흥원", category="정부",
    program="글로벌 의사과학자 양성사업: 임상현장 의사과학자 연구 멘토링", cycle=2025, round="단일",
    announce_date="2025-11-07", apply_start=None, apply_end=None,
    scale="공고문 확인", eligibility="상급종합병원", tags=["의사과학자"],
    expected_2027="2026-11 또는 1차 통합공고 편입", expected_basis="추정", status="마감",
    sources=["https://dailymedi.com/news/news_view.php?wr_id=930727"], note="공고일은 보도일 기준")

# ---------- 식품의약품안전처 ----------
add(id="mfds-contract1-2026", ministry="식품의약품안전처", agency="식품의약품안전평가원", category="정부",
    program="2026 제1차 용역연구개발과제 주관연구기관 공모(재공고)", cycle=2026, round="1차",
    announce_date="2025-11-25", apply_start="2025-11-25", apply_end="2025-12-02",
    scale="27개 과제", eligibility="식약처 연구관리시스템 신청", tags=["규제과학", "용역"],
    expected_2027="2026-10~11", expected_basis="추정", status="마감",
    sources=["https://hknu.ac.kr/bbs/sanhak/354/105610/download.do", "https://hknu.ac.kr/bbs/sanhak/354/105609/download.do"],
    note="본공고는 재공고 이전. 2027 2차가 2026.11.11 게시되어 2027 1차는 그 이전에 공고된 것으로 보임")
add(id="mfds-grant1-2026", ministry="식품의약품안전처", agency="식품의약품안전처", category="정부",
    program="2026 제1차 출연연구개발사업 신규과제 통합(재공고)", cycle=2026, round="1차",
    announce_date="2026-02-10", apply_start="2026-02-10", apply_end="2026-02-19",
    scale="4개 세부사업 6개 RFP. 예: 단일세포 분자지도·AI 기반 중독·재발 제어 연구 연 23.6억 원 이내",
    eligibility="IRIS 신청", tags=["규제과학", "출연"], expected_2027="2027-01", expected_basis="추정",
    status="마감", sources=["https://grant-documents.thevc.kr/289795_2026%EB%85%84%EB%8F%84+%EC%A0%9C1%EC%B0%A8+%EC%8B%9D%EC%95%BD%EC%B2%98+%EC%B6%9C%EC%97%B0%EC%97%B0%EA%B5%AC%EA%B0%9C%EB%B0%9C%EC%82%AC%EC%97%85+%EC%8B%A0%EA%B7%9C%EA%B3%BC%EC%A0%9C+%ED%86%B5%ED%95%A9+%EC%9E%AC%EA%B3%B5%EA%B3%A0%EB%AC%B8.pdf"],
    note="식약처 공고 제2026-075호. 재공고일 기준. 본공고 날짜 미확인")
add(id="mfds-contract2-2026", ministry="식품의약품안전처", agency="식품의약품안전평가원", category="정부",
    program="2026 제2차 용역연구개발과제 주관연구기관 공모(재공고)", cycle=2026, round="2차",
    announce_date="2026-04-03", apply_start="2026-04-03", apply_end="2026-04-10",
    scale="공고문 확인", eligibility="식약처 연구관리시스템", tags=["규제과학", "용역"],
    expected_2027="2026-11", expected_basis="확인", status="마감",
    sources=["https://www.mfds.go.kr/brd/m_74/view.do?seq=45153"], note="2027 2차는 mfds-contract2-2027")
add(id="mfds-grant2-2026", ministry="식품의약품안전처", agency="식품의약품안전처", category="정부",
    program="2026 제2차 출연연구개발사업 신규과제", cycle=2026, round="2차",
    announce_date="2026-04-30", apply_start="2026-04-30", apply_end="2026-05-14",
    scale="공고문 확인", eligibility="IRIS 신청", tags=["규제과학", "출연"],
    expected_2027="2027-04", expected_basis="추정", status="마감",
    sources=["https://thevc.kr/grants/945f9860226a8b569fc79f9b"], note="")
add(id="mfds-contract3-2026", ministry="식품의약품안전처", agency="식품의약품안전평가원", category="정부",
    program="2026 제3차 용역연구개발과제 주관연구기관 공모", cycle=2026, round="3차",
    announce_date="2026-06-22", apply_start=None, apply_end=None,
    scale="공고문 확인", eligibility="식약처 연구관리시스템", tags=["규제과학", "용역"],
    expected_2027="2027-06", expected_basis="추정", status="마감",
    sources=["https://www.mfds.go.kr/brd/m_74/view.do?seq=45189"], note="")
add(id="mfds-contract2-2027", ministry="식품의약품안전처", agency="식품의약품안전평가원", category="정부",
    program="2027 제2차 용역연구개발과제 주관연구기관 공모", cycle=2027, round="2차",
    announce_date="2026-11-11", apply_start=None, apply_end=None,
    scale="공고문 확인", eligibility="식약처 연구관리시스템", tags=["규제과학", "용역"],
    expected_2027="2026-11", expected_basis="확인", status="마감",
    sources=["https://www.mfds.go.kr/brd/m_76/view.do?seq=16408"], note="")

# ---------- 질병관리청 ----------
add(id="kdca-nih1-2026", ministry="질병관리청", agency="국립보건연구원", category="정부",
    program="국립보건연구원 연구개발사업 제1차 신규과제·학술연구용역", cycle=2026, round="1차",
    announce_date="2025-12-30", apply_start=None, apply_end=None,
    scale="2026 학술연구용역 89과제 345억 원(감염병 44, 만성병 16, 미래의료 27, 연구기반 2)",
    eligibility="과제별", tags=["감염병", "만성질환", "정밀의료"], expected_2027="2026-12", expected_basis="계획",
    status="마감", sources=["https://grant-documents.thevc.kr/286453_1.+2026%EB%85%84%EB%8F%84+%EC%A0%9C1%EC%B0%A8+%EC%A7%88%EB%B3%91%EA%B4%80%EB%A6%AC%EC%B2%AD+%EC%97%B0%EA%B5%AC%EA%B0%9C%EB%B0%9C%EC%82%AC%EC%97%85+%EC%8B%A0%EA%B7%9C%EC%A7%80%EC%9B%90+%EB%8C%80%EC%83%81%EA%B3%BC%EC%A0%9C+%EA%B3%B5%EA%B3%A0%EB%AC%B8.pdf",
                            "https://www.medicalworldnews.co.kr/m/view.php?idx=1510972141",
                            "https://kdca.go.kr/bbs/kdca/42/313738/artclView.do"],
    note="2027 학술연구용역 79과제 319억 원, 2026년 12월 공고 예정")

# ---------- 산업통상부 ----------
add(id="motir-biohealth-2026", ministry="산업통상부", agency="한국산업기술기획평가원", category="정부",
    program="바이오헬스분야 연구개발사업 통합공고(바이오산업기술개발, 세포·유전자치료제 제조공정)", cycle=2026, round="1차·2차",
    announce_date="2026-03-16", apply_start=None, apply_end=None,
    scale="RFP별", eligibility="기업 중심, 대학 참여 가능", tags=["바이오산업"],
    expected_2027="2027-03, 2027-05", expected_basis="추정", status="마감",
    sources=["https://www.motir.go.kr/attach/down/aa4abe331409819421ff269b271f06a6/91e9c6ea794b7c9bc032eaf45cfb4e1b/13055e35ba7465cb478c5b4be490c5a8",
             "https://www.motir.go.kr/attach/down/aa4abe331409819421ff269b271f06a6/d9d7749d0bfd98632317eeabab0635d4/13055e35ba7465cb478c5b4be490c5a8"],
    note="1차 공고 제2026-190호(3.16), 2차 공고 제2026-388호(5.28)")

# ---------- 사립재단 ----------
add(id="suhf-2026", ministry="민간", agency="서경배과학재단", category="사립재단",
    program="신진과학자 연구지원 프로그램 A track", cycle=2026, round="단일",
    announce_date="2025-11-24", apply_start="2026-01-02", apply_end="2026-03-31",
    scale="연 최대 3억 원 × 3년(총 9억). 졸업 후 B track 4년 연 4억. 연 5명 내외(2026년 4명 선정)",
    eligibility="생명과학 기초연구 한국 국적 신진 PI, 임용 7년 이내(2027년부터 5년 이내 예정)",
    tags=["신진", "생명과학", "기초연구"], expected_2027="2026-11~12 공고, 2027-01 접수", expected_basis="추정",
    status="마감", sources=["https://www.suhf.org/program/business.do",
                            "https://www.ibric.org/bric/bioschedule/bio-schedule-notice.do?mode=view&articleNo=10012367",
                            "https://uicf.cku.ac.kr/bbs/board.php?bo_table=research&wr_id=573",
                            "https://www.apgroup.com/int/ko/news/2026-08-26-1.html"],
    note="치료제·신약 개발, 임상시험, 유전자 스크리닝 연구는 지원 대상에서 제외")
add(id="samsung-stf-2026", ministry="민간", agency="삼성미래기술육성재단·삼성전자 미래기술육성센터", category="사립재단",
    program="삼성미래기술육성사업(Science 자유공모, Technology 지정테마)", cycle=2026, round="상반기·하반기",
    announce_date="2025-11-25", apply_start=None, apply_end="2025-12-12",
    scale="연구기간 수개월~5년, 연구비 자율 제안",
    eligibility="상반기 접수 ~2025.12.12, 하반기 접수 ~2026.6.19(선정 10.2)",
    tags=["기초연구", "생명과학"], expected_2027="상반기 마감 2026-12 중순, 하반기 마감 2027-06 중순", expected_basis="추정",
    status="마감", sources=["https://www.bioin.or.kr/board.do?num=331567&cmd=view&bid=notice",
                            "https://samsungstf.org/ssrfPr/newsroom/viewNewsletter.do?idx=879",
                            "https://snurnd.snu.ac.kr/?q=board%2Fbd003%2Fview%2F13200"],
    note="2027 상반기 일정은 재단 뉴스레터로 매년 7월경 사전 공지")
add(id="posco-sf-18", ministry="민간", agency="포스코청암재단", category="사립재단",
    program="제18기 포스코사이언스펠로십", cycle=2026, round="단일",
    announce_date="2026-03-20", apply_start="2026-03-20", apply_end="2026-05-31",
    scale="2년 총 1억 원. 30명 내외(2026년 32명 선발)",
    eligibility="국내 대학 전임교원 임용 36개월 이내 또는 1년 이내 임용 예정, 대한민국 국적. 생명과학 분야 포함",
    tags=["신진", "생명과학"], expected_2027="2027-03", expected_basis="추정",
    status="마감", sources=["https://www.hknu.ac.kr/bbs/sanhak/354/95478/artclView.do", "https://newsroom.posco.com/kr/?p=133443"], note="")
add(id="kmi-2026", ministry="민간", agency="(재)한국의학연구소", category="사립재단",
    program="공모연구지원사업", cycle=2026, round="단일",
    announce_date="2026-03-09", apply_start="2026-03-10", apply_end="2026-03-27",
    scale="도약형 2천만 원(5개), 성장형 5천만 원(2개), 선도형 1억 원(3개)",
    eligibility="도약형: 위촉·임용 7년 이내 또는 45세 이하. 성장·선도형: 임용 7년 초과",
    tags=["보건의료", "신진"], expected_2027="2027-03", expected_basis="추정",
    status="마감", sources=["https://iacf.cau.ac.kr/bbs/file/download/project/21165"], note="KRIS 전산 접수")
add(id="limsungki-2026", ministry="민간", agency="임성기재단", category="사립재단",
    program="희귀난치성질환 연구지원사업", cycle=2026, round="단일",
    announce_date="2026-05-03", apply_start=None, apply_end=None,
    scale="연 2억 원 규모, 최대 3년", eligibility="국내 대학·연구소·종합병원 연구자",
    tags=["희귀질환"], expected_2027="2027-05", expected_basis="추정", status="마감",
    sources=["https://dailymedi.com/news/news_view.php?wr_id=936144"], note="공고일은 보도일 기준")
add(id="daewoong-2026", ministry="민간", agency="대웅재단", category="사립재단",
    program="신진의과학자 학술연구지원사업", cycle=2026, round="단일",
    announce_date="2026-10-28", apply_start=None, apply_end="2026-11-22",
    scale="1년 최대 5,000만 원(간접비 포함). 2025년 공모 20과제 선정",
    eligibility="만 45세 미만 MD·VMD·RPh·PhD", tags=["신진", "의과학"],
    expected_2027="2027-08~10", expected_basis="추정", status="마감",
    sources=["https://www.syu.ac.kr/rnd/?p=16708", "https://www.medigatenews.com/news/2494382069"],
    note="2025년 공모는 2025.8.11~9.12. 2026년 공모는 10월로 늦어짐")
add(id="seokcheon", ministry="민간", agency="석천나눔재단", category="사립재단",
    program="학술연구지원", cycle=2026, round="단일",
    announce_date=None, apply_start=None, apply_end=None,
    scale="미확인", eligibility="미확인", tags=["의과학"],
    expected_2027="미확인", expected_basis="미확인", status="미확인",
    sources=[], note="웹 공개 공고 검색되지 않음. 교내 산학협력단 공지로 확인 후 입력")
add(id="beomseok", ministry="민간", agency="범석학술장학재단", category="사립재단",
    program="범석학술연구비", cycle=2026, round="단일",
    announce_date=None, apply_start=None, apply_end=None,
    scale="미확인", eligibility="미확인", tags=["의과학"],
    expected_2027="미확인", expected_basis="미확인", status="미확인",
    sources=[], note="웹 공개 공고 검색되지 않음. 교내 산학협력단 공지로 확인 후 입력")
add(id="lg-yonam-intl", ministry="민간", agency="LG연암문화재단", category="사립재단",
    program="연암 국제공동연구 지원", cycle=2021, round="종료",
    announce_date=None, apply_start=None, apply_end=None,
    scale="(과거) 1년 4만 달러", eligibility="국내 대학 교수", tags=["국제협력"],
    expected_2027="없음", expected_basis="확인", status="종료",
    sources=["https://www.asiae.co.kr/en/article/2021090209033708363"], note="사업 종료. 목록 갱신 시 참고용")

order = ["id","category","ministry","agency","program","cycle","round","status","announce_date","apply_start","apply_end",
         "scale","eligibility","tags","expected_2027","expected_basis","sources","last_checked","note"]
os.makedirs("_grants", exist_ok=True)
for g in G:
    fm = {k: g.get(k) for k in order}
    body = "\n".join(["", f"# {g['agency']} {g['program']} ({g['cycle']})", "",
                      "<!-- 아래는 자유 메모. 데이터는 위 front matter만 읽는다 -->", ""])
    with open(f"_grants/{g['id']}.md", "w", encoding="utf-8") as f:
        f.write("---\n" + yaml.safe_dump(fm, allow_unicode=True, sort_keys=False, width=1000) + "---\n" + body)
print(len(G), "files")
