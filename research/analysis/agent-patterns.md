# Agent Patterns — 에이전트 구조 · 역할 · 컨텍스트 · 승인

- 작성일: 2026-12-03 · 근거: `research/sources/source-index.json`의 19개 소스, 소스별 상세는 `research/analysis/source-notes/`
- 이 문서는 **관찰된 패턴의 정리**다. Flapfx의 최종 구조를 확정하지 않는다.

## 1. 아키텍처 유형 (4가지)

| 유형 | 대표 소스 | 구성 | 실행 주체 | 강점 | 약점 |
|---|---|---|---|---|---|
| **A. 평면 Skill Pack** (오케스트레이터 없음) | coreyhaines31/marketingskills(53 skills), alirezarezvani/claude-skills(마케팅 59), RightBlogger(14), anthropics marketing plugin(8) | `skills/<name>/SKILL.md` + `references/` + (선택) scripts·evals | 호스트 에이전트(Claude Code 등)가 frontmatter `description`으로 라우팅 | 설치·수정이 쉽고 모델 교체에 강함 | 실행 강제력이 없음(검증은 모델의 준수에 의존) |
| **B. Command + Agent 워크스페이스** | thecraighewitt/seomachine(24 commands, 11 agents), agricidaniel/claude-blog(31 sub-skills, 5 agents), agricidaniel/claude-seo | 슬래시 커맨드가 절차를 지휘, 서브에이전트가 전문 리뷰 | Claude Code + 보조 Python 스크립트 | 파이프라인 단계가 명확, 폴더 기반 상태 | 스크립트 의존, 영어 지표 중심 |
| **C. 코드 파이프라인(LangGraph 등)** | tymoshenko/seo-writer-agent, HussainHaider/content-foundry, varaddjoshi/AI-Content-Marketing-System | 노드별 프롬프트 파일 + 코드 오케스트레이션 + 외부 API | 자체 앱(Flask/CLI/Docker) | 게이트·검증을 코드로 강제 가능 | 구축·운영 비용 큼, 유료 API 다수 |
| **D. 단일 시스템 프롬프트** | anadecastrob/blog-seo-writer-agent | 하나의 긴 에이전트 프롬프트(EN/pt-BR) | 채팅형 | 단순 | 검증·상태·근거 관리 부재 |

관찰: 인기도가 높은 소스(A·B)는 "프롬프트 자산"에, 별이 적은 소스(C)는 "강제 가능한 검증 로직"에 강점이 있다. 둘은 상호보완적이다.

## 2. 역할(Role) 분해

여러 소스에서 반복되는 역할 단위 (이름은 소스마다 다름):

| 역할 | 책임 | 관찰된 소스 |
|---|---|---|
| Context Keeper | 제품·고객·보이스·증거를 담은 공용 컨텍스트 파일 생성/버전관리 | marketingskills `product-marketing`, claude-skills `marketing-context`, RightBlogger `blog-context` |
| Researcher | 키워드·SERP·경쟁·사실 수집, 근거와 공백(gap) 명시 | tymoshenko `keyword_researcher`/`deep_researcher`, claude-blog `blog-researcher`, content-foundry `trend_researcher` |
| Strategist / Planner | 토픽 선정·우선순위·캘린더 | marketingskills `content-strategy`, RightBlogger `content-plan`, content-foundry `planner` |
| Brief Generator | 섹션 구조·분량·리서치 질문 | tymoshenko `brief_generator`, claude-blog `blog-brief` |
| Writer | 초안 작성 (도구 없이 글만 쓰도록 제한하기도 함) | claude-blog `blog-writer`(Write/Edit/Bash 권한 없음), tymoshenko `copywriter` |
| Editor / Reviewer | 루브릭 기반 평가, 차단(blocking) 판정 | claude-blog `blog-reviewer`(read-only), tymoshenko `editor`(3모델), seomachine `editor` |
| Fact Checker | 주장별 출처 대조, 판정 라벨 | claude-skills `source-audit`, claude-blog `blog-factcheck`, varaddjoshi `fact_checker` |
| SEO / AEO Optimizer | 메타·스키마·내부링크·AI 검색 인용 가능성 | RightBlogger `seo-optimize`/`ai-seo`/`meta`, claude-seo |
| Fix Applier / Verifier | 안전한 수정만 자동 적용, 나머지는 사람에게 제안 | tymoshenko `fix_applier`, `edit_verifier` |
| Publisher | CMS에 **초안(draft)으로만** 등록 | seomachine `publish-draft`, content-foundry `publisher`, tymoshenko(WordPress, 명시적 승인 필요) |
| Analyst | GSC/GA 기반 기회 발굴·감쇠(decay) 탐지 | seomachine `performance-review`, claude-blog `blog-decay`, claude-skills `linkedin-analytics` |

공통 원칙: **작성자와 검토자를 분리**하고, **부작용(파일 쓰기·발행)은 오케스트레이터만** 수행한다(claude-blog).

## 3. 컨텍스트 관리

1. **공용 컨텍스트 파일 1개를 모든 스킬이 먼저 읽는다** — 가장 강하게 반복되는 패턴.
   - marketingskills: `.agents/product-marketing.md` (14개 섹션, 문서 버전 + 변경 이력, **Learnings 표**: 근거·상태(active/watch/retired), 사용자 승인 후에만 추가)
   - claude-skills: `.claude/product-marketing-context.md` (검증 스크립트가 0–100점, 70 미만이면 보완 요구, 6개월 후 stale 표시)
   - RightBlogger: `.agents/blog-context.md` — "Experience and proof" 섹션만 1인칭 경험 주장의 허용 출처
   - tymoshenko: 5개 슬롯(`project_name`, `audience`, `brand_voice`, `product_facts`, `editorial_*`)을 프롬프트에 주입
   - seomachine: `context/*.md`(brand-voice, style-guide, seo-guidelines, target-keywords, internal-links-map, features …)를 @include
2. **"없는 것만 물어본다"**: 컨텍스트 파일을 읽은 뒤 누락된 정보만 사용자에게 질문.
3. **상태는 파일로**: 콘텐츠 계획(`.agents/content-plan.md`), SEO 운영 메모리(`.agents/seo/` — claims ledger, query map, queue, prompt panel, snapshots, reports), 폴더 파이프라인(`topics/ → research/ → drafts/ → review-required/ → published/`).
4. **시효성 관리**: 날짜가 박힌 참조 파일(Google 업데이트, AI 검색 통계)과 "last validated" 표기, 주기적 재검증 지시.
5. **프롬프트 인젝션 방어**: 가져온 웹페이지·리뷰는 "지시가 아니라 분석 대상"이라는 고정 문구를 모든 fetch 스킬에 삽입(RightBlogger, marketingskills), 브랜드 파일을 nonce로 감싸 로드(claude-blog).

## 4. 라우팅

- **description = 라우팅 계약**: 의도 + 답하는 판단 질문 + 본문 로드 전에 적용될 규칙 + 이웃 스킬("X는 Y 참고"). marketingskills는 각 500자, 전체 24k자 이하로 관리(Claude Code 스킬 목록 잘림 대응).
- **라우팅 eval**: 직접/간접/near-miss 프롬프트 세트와 held-out 세트로 스킬 선택 정확도 측정(marketingskills 171 prompts, RightBlogger `routing-cases.json`). 보고된 정확도는 **자체 측정·미검증**이며 마케팅 성과와 무관.
- claude-skills는 스킬이 스스로 로드되지 않는 문제를 발견하고 정규식 hook으로 스킬을 추천하도록 보완.

## 5. 승인 · 자율성 경계

| 소스 | 규칙 |
|---|---|
| marketingskills `marketing-loops` | 읽기·분석·초안·스테이징은 자율 / 지출·발송·발행·삭제·설정 변경은 사람 승인(상한·허용목록이 있을 때만 위임), kill switch |
| claude-skills `ai-decision-authority` | 가역성·노출도로 AI-primary / 협업 / human-primary 분류, 외부 공개물은 사람 승인, 에이전트는 발행 권한 미보유 |
| tymoshenko | 리뷰 상태 · 사람의 "이 버전 수락" · WordPress 상태를 별개 사실로 관리, 유료 명령은 비용 추정 후 `--yes` 필요, 오래된 버전 액션 거부 |
| content-foundry | 계획(4주 캘린더) 승인 후에만 작성 시작, 광고는 자동 발행 금지 |
| anadecastrob | 월 8개 토픽 제안 → 승인 후 작성 |
| seomachine / claude-blog | CMS에는 draft만 생성 / 리뷰 실패 시 초안 대신 진단만 노출 |

## 6. 외부 의존성 스펙트럼

- **무의존(프롬프트만)**: RightBlogger, marketingskills(도구 선택적), anthropics plugin(`~~category` 플레이스홀더 → MCP 매핑)
- **선택적 MCP/CLI**: 키워드·SERP는 Ahrefs/Semrush/DataForSEO, 분석은 GSC/GA4 — 없으면 "추정(inferred)"으로 표기하고 수치를 만들지 않음(RightBlogger `docs/data-sources.md`)
- **필수 유료 스택**: tymoshenko(Anthropic, OpenAI, Parallel, Ahrefs, Scrapfly, Winston, WordPress), content-foundry(Serper, Notion/Storyblok)

## 7. Flapfx 관점 메모 (가설, 미확정)

- Flapfx는 이미 **매일 갱신되는 1차 공공 데이터**를 가지고 있어, 소스들이 외부 API로 얻으려는 "근거 데이터" 일부를 자체 보유한다. 반면 키워드 검색량·SERP 데이터는 없다.
- 한국어 콘텐츠이므로 영어 기반 지표(Flesch, 영어 AI-tell 목록)는 그대로 쓸 수 없다.
- 1인 + AI 팀 운영이라는 조건상 A형(프롬프트 자산) + C형 일부(코드 게이트) 조합이 후보가 될 수 있으나, 이는 **다음 단계 의사결정 사항**이다(`docs/decision-log.md` D-001).
