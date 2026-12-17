---
title: 학술연구 공고 트래커
scope: 2025-11 ~ 2026-11 개시 공고 정리, 2027 공고 시기 예상
updated: 2026-12-14
schema_version: 3
---

# 학술연구 공고 트래커

과기정통부, 교육부, 보건복지부(KHIDI), 식약처, 질병관리청, 산업통상부, 사립재단의 학술연구 공고를 한 건에 md 파일 하나로 관리한다. GitHub Pages(github.io)에서 그대로 서비스하고, 같은 파일을 크롤러가 읽는다.

## 폴더 구조

| 경로 | 내용 |
|---|---|
| `_grants/<id>.md` | 공고 1건. 데이터는 YAML front matter에만 둔다 (정밀 관리 층) |
| `ntis/ntis.tsv` | NTIS 국가R&D통합공고에서 긁은 최근 1년치 바이오 계열 공고 (전수 층) |
| `_notes/watch.md` | 모든 공고에 걸리는 공통 주의사항 (front matter의 `items`) |
| `updates/YYYY-Www.md` | 주간 갱신 기록 (ISO 주차) |
| `scripts/build.py` | `_grants`를 읽어 `index.html`, `grants.json`, `grants.csv` 생성 |
| `scripts/template.html` | `index.html` 틀 |
| `scripts/seed.py` | 최초 데이터 생성용 (1회 실행 후 사용하지 않음) |
| `.github/workflows/build.yml` | push 및 매주 월요일 자동 빌드 |

## front matter 스키마 (schema_version 3)

| 키 | 형식 | 필수 | 설명 |
|---|---|---|---|
| `id` | 영문 소문자-하이픈 | O | 파일명과 같아야 함. 사업 단위로 고정하고 연도는 `-2027`처럼 뒤에 붙임 |
| `category` | `정부` \| `사립재단` | O | |
| `ministry` | 문자열 | O | 주무부처. 재단은 `민간` |
| `agency` | 문자열 | O | 전문기관 또는 재단명 |
| `program` | 문자열 | O | 사업·공고명 |
| `summary` | 문자열 | O | 사업 내용 한두 줄 |
| `apply_unit` | `개인` \| `개인(기관 추천)` \| `컨소시엄·연구팀` \| `기관 단위` \| `기업 중심` \| `해당 없음` | O | 교원 개인이 책임자로 신청할 수 있는지 |
| `watch` | 문자열 목록 | | 놓치기 쉬운 자격·제한·접수 방식 |
| `cycle` | 정수 | O | 사업연도 (2027년도 공고면 2027) |
| `round` | 문자열 | | 1차, 2차, 단일 등 |
| `status` | `접수중` \| `예정` \| `마감` \| `미확인` \| `종료` | O | |
| `announce_date` | `YYYY-MM-DD` 또는 `YYYY-MM` | | 공고 개시일 |
| `apply_start`, `apply_end` | `YYYY-MM-DD` | | 연구자 접수 기간 |
| `scale` | 문자열 | | 연구비, 과제 수 |
| `eligibility` | 문자열 | | 신청 자격 |
| `tags` | 문자열 목록 | | 신진, 의사과학자, 기초연구 등 |
| `expected_2027` | 문자열 | | 2027 공고 예상 시기. `YYYY-MM`을 하나 이상 포함하면 달력에 표시됨 |
| `expected_basis` | `확인` \| `계획` \| `추정` \| `미확인` | O | 확인: 이미 공고됨. 계획: 부처 공식 일정표. 추정: 2026 주기 반복 가정 |
| `sources` | URL 목록 | | 공고문 또는 보도 |
| `last_checked` | `YYYY-MM-DD` | O | 마지막으로 확인한 날 |
| `note` | 문자열 | | 공고번호, 변경 사항 |

크롤러는 `grants.json`(`meta`, `notes`, `items`)을 읽거나 `_grants/*.md`의 `---` 사이 YAML을 읽으면 된다. 본문은 메모용이고 데이터로 쓰지 않는다.

## 주간 갱신 절차

1. NTIS 국가R&D통합공고, IRIS, 각 부처·재단 공지에서 지난 7일간 새로 올라온 공고 확인
2. 새 공고는 `_grants/`에 파일 추가, 기존 공고는 해당 파일의 값과 `last_checked` 수정
3. `updates/` 에 해당 주차 파일을 만들어 추가·변경한 `id` 기록
4. `python scripts/build.py` 실행 (push하면 GitHub Actions가 대신 실행)

## 확인 대상 목록

| 구분 | 확인처 |
|---|---|
| 정부 통합 | ntis.go.kr 국가R&D통합공고, iris.go.kr 사업공고 |
| 과기정통부·교육부 | nrf.re.kr 사업공고 |
| 보건복지부 | mohw.go.kr 공지사항, htdream.kr (KHIDI) |
| 식약처 | mfds.go.kr 공고, rnd.mfds.go.kr |
| 질병관리청 | nih.go.kr 공고/공시 |
| 산업통상부 | motir.go.kr, keit.re.kr |
| 사립재단 | suhf.org, samsungstf.org, postf.org, 대웅재단, 임성기재단, 한국의학연구소(KRIS), 석천나눔재단, 범석학술장학재단 |

## 두 층 구조

| 층 | 파일 | 범위 | 깊이 |
|---|---|---|---|
| 정밀 관리 | `_grants/*.md` | 사립재단·교육부 등 NTIS에 안 올라오는 건 포함 | 자격, 제한, 접수 방식, 출처까지 |
| 전수 | `ntis/ntis.tsv` | NTIS 통합공고 중 바이오·뇌·세포·유전자 계열 최근 1년 | 공고명, 부처, 접수·마감, 상세 링크 |

NTIS 층 컬럼은 `uid status ministry open close dup kw title` 이고, `dup`은 같은 사업의 내역·재공고를 묶은 개수다. 상세는 `https://www.ntis.go.kr/rndgate/eg/un/ra/view.do?roRndUid=<uid>` 로 열린다.

NTIS 층 갱신은 ntis.go.kr 통합공고에서 키워드별로 목록을 받아 `ntis/ntis.tsv`를 교체하면 된다. 상태와 D-day는 저장하지 않고 페이지를 열 때 계산하므로 날짜만 맞으면 된다.
