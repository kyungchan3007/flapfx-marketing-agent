# Research Report — Flapfx Marketing Agent Phase 0

- 작성일: 2026-12-03
- 범위: 공개 마케팅 · 블로그 · SEO 에이전트의 실제 프롬프트/SKILL.md/에이전트 설정/검증 규칙 조사, 공식 SEO 가이드 조사, Flapfx 서비스 분석
- 이 보고서는 조사 결과이며 **최종 설계를 확정하지 않는다.**

## 1. 요약

| 항목 | 값 |
|---|---|
| 분석한 소스 | **19개** (지정 GitHub 7 + 추가 GitHub 4 + Google 공식 문서 6 + 실무자 프레임워크 2) |
| 접근 불가 지정 저장소 | 없음 (7개 모두 접근·clone 성공) |
| 검토 후 제외·미분석 후보 | 15개 이상 (`research/sources/candidate-log.md`, `source-index.json`의 `inaccessible_or_rejected`) |
| 분석한 프롬프트/Skill 레코드 | **242건** — skill 137, agent_prompt 36, command 27, template 16, workflow_config 11, system_prompt 9, eval 6 |
| Flapfx 관련도 | high 97 · medium 67 · low 78 |
| 원문 저장 | 9개 소스, 589개 파일 (+ LICENSE/SOURCE.md) — MIT/Apache-2.0만 |
| 원문 미저장(의역만) | 무라이선스 2, 저작권 문서 3, Google CC BY 문서 5 |

## 2. 소스 목록

인기도(Stars/Forks)는 **관심도 지표일 뿐 마케팅 성과의 증거가 아니다.** 19개 소스 모두에서 검증된 마케팅 성과(순위·트래픽·전환)는 확인되지 않았다.

| source_id | 유형 | 라이선스 | Stars / Forks | 최근 push | SHA | 레코드 |
|---|---|---|---|---|---|---|
| coreyhaines31-marketingskills | Skill pack | MIT | 64,060 / 9,409 | 2026-12-03 | 68882ca5 | 55 |
| alirezarezvani-claude-skills (마케팅 부분) | Skill pack | MIT | 30,838 / 4,237 | 2026-12-03 | 40b19f35 | 80 |
| rightblogger-bloggingskills | Skill pack | MIT | 6 / 0 | 2026-11-18 | d2bfb764 | 23 |
| anadecastrob-blog-seo-writer-agent | 단일 프롬프트 | MIT | 0 / 0 | 2026-06-23 | 0034f4d0 | 2 |
| tymoshenko-seo-writer-agent | 코드 파이프라인 | MIT | 1 / 1 | 2026-11-01 | 1898c330 | 11 |
| hussainhaider-content-foundry | 코드 파이프라인 | **없음** | 0 / 0 | 2026-07-04 | 615f374b | 13 |
| varaddjoshi-ai-content-marketing-system | 코드 파이프라인 | **없음** | 0 / 0 | 2026-05-27 | 1f81a6d6 | 11 |
| thecraighewitt-seomachine *(추가)* | Command+Agent | MIT | 7,658 / 990 | 2026-10-23 | 120e7b46 | 18 |
| agricidaniel-claude-blog *(추가)* | Command+Agent | MIT (+NOTICE) | 2,958 / 506 | 2026-12-03 | cb1e6b60 | 13 |
| agricidaniel-claude-seo *(추가, 콘텐츠 부분)* | Command+Agent | MIT | 34,306 / 4,236 | 2026-12-01 | b209a097 | 6 |
| anthropics-knowledge-work-plugins (marketing) *(추가)* | Skill pack (공식) | Apache-2.0 | 37,546 / 4,187 (저장소 전체) | 2026-12-02 | 7c79abd1 | 8 |
| google-search-central-helpful-content | 공식 가이드 | CC BY 4.0 | — | 2026-10-05 갱신 | — | 0 |
| google-search-central-gen-ai-content | 공식 가이드 | CC BY 4.0 | — | 2026-12-01 갱신 | — | 0 |
| google-search-central-spam-policies | 공식 가이드 | CC BY 4.0 | — | 2026-11-23 갱신 | — | 0 |
| google-seo-starter-guide | 공식 가이드 | CC BY 4.0 | — | 2026-12-01 갱신 | — | 0 |
| google-search-central-ai-optimization-guide | 공식 가이드 | CC BY 4.0 | — | 2026-12-02 갱신 | — | 0 |
| google-search-quality-rater-guidelines | 공식 가이드(PDF) | © Google | — | 2025-09-11 | — | 0 |
| animalz-content-refresh | 실무자 | © Animalz | — | 2026-05-01 | — | 1 |
| orbitmedia-web-content-checklist | 실무자 | 표기 없음 | — | 2025-09-04 | — | 1 |

모든 필드(목적, 시스템 프롬프트 구조, 역할, 스킬 구성, 컨텍스트, 데이터 수집, 작성 절차, SEO 기준, 품질 검증, 발행·승인, 성과 분석, 외부 의존성, Flapfx 적용성, 한계, 인기도 vs 성과)는 `research/sources/source-index.json`에, 소스별 분석 노트는 `research/analysis/source-notes/`에 있다.

### 미검증 성과 주장 (사실로 취급하지 않음)
- marketingskills: 라우팅 eval 98.7–100% (자체 측정, 스킬 선택 정확도일 뿐), 스킬 내 +81% 전환·GEO 연구 수치·2.8배 AI 인용률 등 제3자/벤더 수치
- claude-skills: 페르소나의 "100K+ 방문자 / 월 20%+ 성장", "73% cross-LLM citation correlation", "컨텍스트로 3배 향상"
- RightBlogger: "SlopShape" 연구 인용(구조만으로 97/100 분류)
- tymoshenko: 설정 파일 주석의 내부 시험 수치
- seomachine: 121%, 22x 등 출처 없는 향상 수치
- content-foundry/varaddjoshi: "production-grade", "publish-ready" 표현

## 3. 업무 유형별 분류 결과 (primary / 전체 태그)

| 분류 | primary | 태그 포함 |
|---|---|---|
| SEO | 32 | 68 |
| Content Distribution | 27 | 48 |
| Content Editing | 26 | 41 |
| Brand Voice | 6 | 37 |
| Performance Analytics | 14 | 35 |
| Content Planning | 12 | 31 |
| Content Strategy | 12 | 30 |
| Fact Checking | 7 | 30 |
| Copywriting | 6 | 27 |
| Blog Writing | 16 | 26 |
| Keyword Research | 6 | 24 |
| Competitor Research | 6 | 23 |
| Content Refresh | 4 | 18 |
| Search Intent Analysis | 0 | 15 |
| Product Marketing | 6 | 11 |
| Customer Research | 1 | 11 |
| Other (유료광고, CRO, 콜드메일 등) | 61 | 23 |

관찰: **Search Intent Analysis와 Customer Research는 독립 프롬프트가 드물다** — 대부분 키워드 리서치/SERP 분석 안에 하위 단계로 들어 있다.

## 4. 주요 공통 패턴

1. **공용 컨텍스트 파일 우선 로드** — 제품·독자·보이스·증거·학습을 담은 파일 하나를 모든 단계가 먼저 읽고, 빠진 것만 묻는다. 버전·변경이력·승인된 Learnings로 관리(marketingskills, claude-skills, RightBlogger, seomachine, tymoshenko).
2. **근거 게이트(Anti-fabrication)** — 자사 주장은 product facts에서만, 제3자 주장은 인용 코퍼스에서만, 1인칭 경험은 증거 섹션에서만. 없으면 `[NEED]`/증거 공백으로 표시. 데이터가 없으면 작성 단계 자체를 중단.
3. **작성자–검토자 분리 + 차단형 리뷰** — 루브릭 점수와 Critical 이슈로 발행을 막는다. 수정 루프는 2–3회 상한, 실패 시 사람 검토 폴더로.
4. **정보 이득 게이트** — "상위 결과보다 무엇을 더하는가"를 한 문장으로 못 쓰면 쓰지 않는다. Google의 helpful content 가이드와 일치.
5. **사람 승인 지점 고정** — 토픽/캘린더 승인, (선택) 아웃라인 승인, 발행은 항상 사람. CMS에는 draft만. 유료 단계는 비용 추정 후 승인.
6. **description을 라우팅 계약으로, eval로 검증** — 스킬 선택을 near-miss 포함 테스트 세트로 측정.
7. **AI 문체 규칙집** — 하드 규칙/빈도 tell/구조 tell 3단, 점검은 1회만.
8. **증거 라벨링과 시효성 관리** — Observed/Inferred/Not found, 모든 사실에 날짜, 참조 파일에 "last validated".
9. **GSC 중심 성과 분석과 리프레시** — 5–20위 기회, 감쇠 심각도, SERP 커버리지 그리드, 실질 변경 시에만 날짜 갱신.

차이점: 프롬프트 자산형(인기 높음, 강제력 약함) vs 코드 파이프라인형(인기 낮음, 게이트를 코드로 강제, 비용 큼). 분량·키워드 밀도 기준은 소스 간에 정반대(seomachine 2000+단어·밀도 1–2% vs claude-blog/claude-seo/Google: 목표 없음).

상세: `analysis/agent-patterns.md`, `analysis/prompt-patterns.md`, `analysis/workflow-patterns.md`

## 5. Flapfx에 적용 가능한 마케팅 방법론 (후보 — 확정 아님)

Flapfx 서비스 분석(로컬 전용 문서)에서 확인한 사실과 연결한 후보다.

| 방법론 | 근거 소스 | Flapfx 연결점 [확인된 사실] |
|---|---|---|
| **데이터 기반 정보 이득 콘텐츠** (자체 데이터 → 고유 인사이트) | marketingskills content-strategy, Google helpful content, claude-blog evidence-gated | 22개 통화 90일 신호, 39개국 물가 비율, 항공료 지수, 직구 규칙을 매일 갱신 |
| **답변 우선 + 계산기 연결 구조** | RightBlogger article/ai-seo, Google starter guide | 사이트 H1이 이미 "한 줄 답" 형식, `/calc`·`/currencies/*`·`/prices/*`가 전환 목적지 |
| **Product facts 단일 진실 원천 + 수치 기준일** | tymoshenko two-sources-of-truth, claude-blog claim fidelity | /about에 데이터 출처·수집 시각·판정 기준이 공개돼 있음 |
| **YMYL 수준 사실 확인 + 면책 표현 규칙** | claude-skills source-audit, anthropics brand-review(금융 고지 누락 플래그), Google QRG | 사이트가 "예측 아님, 투자·금융 조언 아님"을 명시 |
| **토픽 클러스터 ↔ 기존 페이지 허브** | marketingskills content-strategy, RightBlogger one-page-per-intent | 국가·통화 상세 페이지가 이미 허브 역할 가능 |
| **시즌 캘린더** | content-foundry 4주 캘린더, marketingskills 60/30/10 | 홈에 블프·사이버먼데이 직구 배너 운영 중 |
| **리프레시 루프** (수치 변동·감쇠 기반) | RightBlogger refresh, Animalz, claude-blog decay | 수치가 매일 바뀜 → 오래된 글의 수치가 틀어짐 |
| **draft-only 발행 + 사람 최종 승인** | seomachine, tymoshenko, marketingskills loops | 1인 운영 → 승인 병목 고려 필요 |
| **투명성 기반 신뢰(How 공개)** | Google helpful content / gen-AI content | /about에 "사람 한 명과 AI 에이전트 팀" 공개 |

## 6. 적용하기 어려운 패턴과 이유

| 패턴 | 이유 |
|---|---|
| 영어 가독성(Flesch)·영어 AI-tell 목록·구두점 규칙 | Flapfx는 한국어(`ko_KR`). 한국어 지표·문체 규칙이 별도로 필요 |
| 고정 분량(2000+ 단어)·키워드 밀도 목표 | Google 가이드와 충돌, 스팸 위험 |
| 가상 인물 스토리·AI 흔적 숨기기(`/scrub`) | 꾸며낸 경험 금지 원칙과 충돌, Flapfx는 AI 사용을 이미 공개 |
| 통화별·국가별 블로그 대량 자동 생성 | 이미 템플릿 페이지 61개 보유 → 중복·scaled content abuse 위험 |
| B2B SaaS 프레이밍(ICP, MRR, 데모, 배틀카드) | Flapfx는 무료 소비자용 정보 서비스(수익 모델은 미확인) |
| GA 기반 성과 지표·쿠키 기반 어트리뷰션 | 사이트가 쿠키를 쓰지 않고 AI·봇 유입만 계측한다고 명시 |
| 고비용 유료 스택(7개 서비스, 1시간 실행) | Phase 1 규모·비용 대비 과함 (비용 허용 범위 미정) |
| WordPress 전용 발행 연동 | Flapfx는 Next.js, 블로그 플랫폼 미정 |
| 스킬 내부의 날짜 박힌 통계·Google 기능 정보 | 빠르게 낡음, 출처 검증 안 됨 |
| 스크립트 게이트를 문서 설명대로 신뢰 | claude-skills는 문서와 스크립트 구현이 불일치 → 재사용 시 직접 검증 필요 |
| 경쟁사 공백을 숨기는 설득 정책(tymoshenko) | 중립적 모범 사례가 아니라 브랜드 정책 선택 → Flapfx가 명시적으로 결정해야 함 |

## 7. 추가로 필요한 데이터

1. **검색 성과 데이터**: Google Search Console, 네이버 서치어드바이저(노출·클릭·쿼리·순위) — 현재 접근 권한 없음
2. **키워드 수요 데이터**: 네이버 검색광고 키워드 도구, Google Keyword Planner 등 한국어 검색량
3. **SERP·경쟁 조사**: 핵심 의도(환전 시기, 여행 경비, 직구 관세 등)별 네이버/구글 상위 노출 페이지 — 이번 단계에서 실시하지 않음
4. **사이트 자체 계측**: AI·봇 유입 통계
5. **사업 정보**: 타깃 사용자 우선순위(여행자 vs 직구족), 수익 모델, 전환 정의(무엇을 '이용 전환'으로 볼지)
6. **브랜드 보이스 샘플**: 운영자가 쓴 글, 피해야 할 문체
7. **블로그 운영 조건**: 위치(flapfx.com/blog vs 네이버 블로그 등), 바이라인 주체, 발행 빈도, 승인자
8. **한국어 AI 문체 특징·가독성 기준** 자료
9. **항공권 가격 데이터 공급처** 및 콘텐츠 인용 가능 범위
10. **예산 범위**: 유료 API(키워드·SERP·딥리서치) 사용 가능 여부

## 8. 다음 단계 제안

`docs/roadmap.md`와 `docs/decision-log.md`의 "Open decisions"를 사용자와 검토한 뒤 진행한다. 요약:
1. 사용자 결정이 필요한 항목(D-001~D-010) 확정
2. 검색 데이터 접근(GSC/네이버) 연결 → 키워드·SERP 조사(Phase 0.5)
3. Flapfx 전용 컨텍스트 파일(product facts·보이스·증거·면책 규칙) 초안
4. 한국어 품질 규칙(문체·가독성·면책) 조사
5. 그 다음에 에이전트 구조·프롬프트 설계(Phase 1)
