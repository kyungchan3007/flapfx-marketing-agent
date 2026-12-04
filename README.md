# Flapfx Marketing Agent

Flapfx의 사용자 유입과 서비스 이용 전환을 위한 전용 AI 마케팅 에이전트 저장소

- **시작일:** 2026년 12월 3일
- **서비스:** [flapfx.com](https://flapfx.com)
- **인스타그램:** [@flapf_x](https://www.instagram.com/flapf_x/)
- **블로그:** [네이버](https://blog.naver.com/championcom) · [티스토리](https://anjoliena.tistory.com)

---

## 🎯 목적

- 환율 · 여행 물가 · 직구 세금 계산 서비스 Flapfx의 검색 유입 확대
- 시장 조사, 콘텐츠 기획, 작성, 검증, 발행 준비까지 이어지는 마케팅 업무 수행
- 블로그 콘텐츠 마케팅으로 시작해 SEO, SNS, 성과 분석으로 단계적 확장

## 📍 현재 상태 (2026-12-03)

- Phase 0 조사 및 데이터 수집 완료
- Phase 0.5 운영 방향 결정과 네이버 키워드 조사 완료
- 첫 블로그 글 발행 (네이버 · 티스토리)
- 첫 인스타그램 릴스 발행 (API 게시)
- 최종 시스템 프롬프트, Skill, Subagent는 아직 미확정

## 📣 채널과 운영 방식

- **블로그:** 네이버 블로그와 티스토리, 운영자 본인 계정으로 발행
- **블로그 발행:** 에이전트가 플랫폼별 붙여넣기용 원고까지 준비, 발행은 사용자가 직접 진행 (두 플랫폼 모두 공식 글쓰기 API 없음)
- **인스타그램:** [@flapf_x](https://www.instagram.com/flapf_x/) 릴스를 에이전트가 제작하고, 사용자 승인 후 Graph API로 게시
- **주제 선정:** 사용자가 직접 결정, 나머지 과정은 자동화 지향
- **타깃 독자:** 해외여행 준비자와 해외직구 사용자
- **성과 데이터:** 별도 관리

## 📝 발행한 콘텐츠

- **블로그 · 일본 직구 관세, 150달러 기준과 계산법:** [네이버](https://blog.naver.com/championcom/224502834344), [티스토리](https://anjoliena.tistory.com/156)
- **블로그 · 항공권 싸게 사는 법:** [네이버](https://blog.naver.com/championcom/224504014665), [티스토리](https://anjoliena.tistory.com/157)
- **릴스 · 동남아 항공권 싸게 사는 법:** [인스타그램](https://www.instagram.com/reel/DghGYTVBzpK/)
- **릴스 · 일본 여행 가기 전에, 엔화부터:** [인스타그램](https://www.instagram.com/reel/Dge4n_PKX6Z/)
- 전체 기록과 다음 점검일은 [`content/published-log.md`](content/published-log.md)에 정리

## 🔍 조사 결과 요약

- 공개 마케팅 · 블로그 · SEO 에이전트와 공식 가이드 19개 분석
- 프롬프트 · Skill 242건을 16개 업무 유형으로 분류
- 라이선스가 허용한 원문 589개 파일 보관 (MIT · Apache-2.0만)
- 네이버 검색광고 API로 키워드 5,618개의 월간 검색량 조사
- 핵심 발견: "환전 시기"보다 "환율 전망"과 "환전 방법"으로 검색하는 수요
- 서비스 공백 발견: 베트남 동, 대만달러 환율과 대만 물가 정보 부재

## ✍️ 콘텐츠 원칙

- 모든 수치에 출처와 기준일 표기
- 예측 · 단정 · 투자 조언으로 읽힐 수 있는 표현 금지
- 공식 1차 출처(관세청, 한국수출입은행, 통계청, 세계은행) 우선
- 확인한 사실, 추론, 미확인 정보의 명확한 구분
- 글쓴이가 Flapfx 운영자임을 밝히는 이해관계 공개
- AI 활용 공개 문구는 넣지 않음
- 분량 채우기와 키워드 반복 같은 검색엔진 꼼수 배제

## 🔁 작업 흐름

- **블로그:** 주제 선정 → 키워드 확인 → 브리프 → 출처 대조표 작성 → 원고 → 품질 점검 → 티스토리 · 네이버용 HTML 생성 → 사용자 발행
- **릴스:** 장면 기획 → Pexels 무료 영상 선택 → Mixkit 무료 음원 선택 → 자막 · 카드 합성 → 시안 확인 → R2 임시 업로드 → 사용자 승인 후 게시 → R2와 로컬 영상 삭제

## 🗂️ 저장소 구성

- [`CLAUDE.md`](CLAUDE.md): 프로젝트 목적, 작업 범위, 데이터 수집과 출처 관리 규칙
- [`research/research-report.md`](research/research-report.md): Phase 0 종합 조사 보고서
- [`research/analysis/`](research/analysis/): 에이전트 · 프롬프트 · 워크플로우 패턴 분석과 소스별 노트
- [`research/sources/`](research/sources/): 분석 소스 목록(`source-index.json`)과 후보 검토 기록
- [`research/keywords/`](research/keywords/): 키워드 검색량 데이터와 조사 보고서
- [`datasets/`](datasets/): 라이선스 허용 원문(`raw/`)과 분류된 프롬프트 데이터(`normalized/prompts.jsonl`), 두 폴더는 로컬 전용(저장소에는 설명 파일만)
- `context/`: Flapfx 서비스 분석과 내부 운영 메모 (로컬 전용, 저장소에 올리지 않음)
- [`content/drafts/`](content/drafts/): 블로그 원고, 출처 대조표, 품질 점검, 플랫폼별 HTML
- [`content/reels/`](content/reels/): 릴스 기획, 제작 스크립트, 캡션, 영상 · 음원 출처 기록
- [`tools/`](tools/): 키워드 조회, 키워드 분류, 블로그 HTML 변환, 인스타 릴스 게시 스크립트
- [`docs/`](docs/): 로드맵과 의사결정 기록

## 🛠️ 도구 사용법

- 표준 라이브러리 중심 구성, 별도 패키지 설치 없음 (릴스 합성만 Pillow와 ffmpeg 사용)
- API 키는 `.env`에만 보관하며 Git에 올리지 않음, 항목 목록은 [`.env.example`](.env.example) 참고
- 네이버 키워드 검색량 조회: `python3 tools/naver_keyword_volume.py`
- 키워드 분류와 Flapfx 페이지 연결: `python3 tools/classify_keywords.py`
- 블로그 원고를 붙여넣기용 HTML로 변환: `python3 tools/md_to_blog_html.py <draft.md>`
- 릴스 게시 준비(게시하지 않음): `python3 tools/ig_publish_reel.py --video-url <URL> --caption-file <caption.txt> --state <state.json>`
- 릴스 실제 게시(승인 후에만): `python3 tools/ig_publish_reel.py --state <state.json> --publish`

## 🚧 지키는 규칙

- 검색 결과 화면과 자동완성 등 robots.txt가 금지한 곳의 자동 수집 금지
- 라이선스가 없는 자료는 원문 대신 요약만 기록
- 공개 게시는 매번 사용자 승인 후 진행
- 외부 저장소 코드는 읽기만 하고 실행하지 않음

## 🗓️ 다음 일정

- 12월 10일: 첫 릴스의 조회 · 저장 · 공유 확인
- 12월 17일: 첫 블로그 글의 검색 유입과 과세환율 변동 점검
- 다음 콘텐츠 후보: 해외직구 관부가세 기준 블로그 글, 다른 여행지 릴스
- 이후 단계: 에이전트 구조 설계, 품질 게이트 정의, 평가 세트 설계 ([`docs/roadmap.md`](docs/roadmap.md))
