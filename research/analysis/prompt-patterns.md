# Prompt Patterns — 프롬프트 작성 기법

- 작성일: 2026-12-03 · 데이터: `datasets/normalized/prompts.jsonl` (242 records) · 원문: `datasets/raw/` (라이선스 허용분만)
- 각 기법에 출처 파일을 표기했다. 인용은 요약(paraphrase)이며, 원문은 raw 폴더에서 확인한다.

## 1. 프롬프트 골격

| 요소 | 내용 | 출처 |
|---|---|---|
| 역할 1줄 | "You are …" 대신 결과물 중심 한 줄 | marketingskills 전 스킬 |
| Before Starting | 컨텍스트 파일 읽기 → 누락만 질문 | marketingskills, claude-skills, RightBlogger |
| 완료 조건 | "You're done when …"을 본문 앞에 선언 | RightBlogger 모든 SKILL.md |
| Reference Routing 표 | 사용자 질문 유형 → 로드할 참조 파일 | marketingskills `ai-seo`, `cro`, `emails` |
| Proactive Triggers | 사용자가 묻지 않아도 지적할 문제 목록(thin content, cannibalization, intent mismatch) | claude-skills |
| WHEN / WHEN NOT | 이웃 스킬과의 경계 | claude-skills, marketingskills |
| 출력 형식 + Author notes | 본문 뒤 `---` 아래에 메타·증거 공백·검증 필요 주장·가정 | RightBlogger `article` |
| 우선순위 체인 | 사용자 요청 > 캡처된 보이스 > 규칙집 | RightBlogger `house-style` |

## 2. 사실성 · 근거 (Anti-fabrication)

1. **허용 출처 게이트**: 1인칭 경험·성과 주장은 컨텍스트 파일의 증거 섹션/사용자/명명된 출처에서만. 없으면 author notes에 "증거 공백"으로 기록 (RightBlogger `article` step 3, `humanize` step 7).
2. **두 개의 진실 원천**: 자사 제품 주장 = product facts만, 제3자 주장 = 인용된 리서치 코퍼스만. 리서치 공백은 사실로 쓰지 않음. "언급 없음 ≠ 부재" (tymoshenko `copywriter.md`, `deep_researcher.py`).
3. **`[NEED: ...]` 플래그**: 사실이 없으면 지어내지 말고 필요한 증거를 표시. 거절한 주장에는 "무엇이 있으면 쓸 수 있는지"를 함께 제시 (marketingskills `copywriting`).
4. **Claim fidelity**: 원 출처의 주체·조건·시점·범위·확실성을 유지, 모르는 것은 모르는 채로 (claude-blog `agents/blog-writer.md`).
5. **증거 라벨**: Observed / Inferred / Not found, 모든 사실에 날짜, 경쟁사 동기 단정 금지, 1회 스크랩으로 "변화 없음" 주장 금지 (marketingskills `competitor-profiling`).
6. **주장별 판정**: supported / partial / contradicted / not-found / unreachable / opinion + 출처 인용 (claude-skills `source-audit`).
7. **코드가 계산·인용 생성**: References 섹션을 코드가 작성해 URL 날조 차단 (varaddjoshi), 산술은 스크립트로 (marketingskills teardown).
8. **증거 기반 콘텐츠 유형 제한**: 직접 테스트 없으면 제품 리뷰 금지, 측정 결과 없으면 케이스 스터디 금지 (claude-blog `blog-write` Phase 1.5).
9. **에코 붕괴(echo collapsing)**: 한 보고서를 재인용한 기사 5개 = 출처 1개 (claude-blog `blog-researcher`).

## 3. 품질 · 문체

1. **정보 이득(information gain) 게이트**: 상위 결과 대비 무엇을 더하는지 한 문장으로 쓸 수 없으면 쓰지 않는다 (marketingskills `content-strategy`; claude-seo brief에서 "non-negotiable").
2. **입력 진단 후 편집 범위 결정**: A 백지/슬롭 · B 실제 목소리 존재 → 복원 · C 지정 수정만 (marketingskills `copywriting`). 유사: 리라이트 범위 4단계 light/moderate/major/overhaul (seomachine `rewrite.md`).
3. **줄 단위 3문항 테스트**: 그릴 수 있는가 / 참·거짓 검증 가능한가 / 경쟁사도 할 수 있는 말인가(swap test). 2개 미만 통과 시 재작성 또는 `[NEED]` (marketingskills).
4. **AI-tell 규칙집**: 하드 규칙(항상 금지) vs 빈도 tell(반복 시만 위반) vs 구조(shape) tell(로드맵 문단, 요약 박스, recap 결말 등). "한 번의 humanize 패스만" — 두 번째 패스는 글을 망침 (RightBlogger `ai-tells.md`, marketingskills `references/ai-tells.md`).
5. **7회 스윕 + 전문가 패널**: clarity, voice, so-what, prove-it, specificity, emotion, zero-risk; 패널 점수 전원 ≥7, 평균 ≥8 (marketingskills `copy-editing`).
6. **브랜드 보이스 캡처**: 다양한 샘플 요구(모델은 샘플의 공통점을 복제), 400단어 미만이면 저신뢰 라벨, "동작은 모방하되 문장은 재사용 금지" (RightBlogger `brand-voice`). 보이스 속성마다 means / doesn't mean / 실제 문장 (marketingskills `references/brand-voice.md`).
7. **답변 우선(answer-first)**: 각 섹션은 맥락 없이도 읽히는 답으로 시작, 첫 100단어 안 40–60단어 답 (RightBlogger `article`, `ai-seo`).
8. **반 볼륨 편향**: 키워드/토픽 선정 시 탈락한 차순위와 이유를 기록, "considered and cut" 목록 (RightBlogger `keyword-research`, `content-plan`).

## 4. 평가 · 채점

| 방식 | 내용 | 출처 | 주의 |
|---|---|---|---|
| 감점식 점수 | 100점에서 Critical 15 / Major 7 / Minor 3 / Nitpick 1, 75점 이상 + 차단 이슈 없음 = 승인 | tymoshenko `editor.md` | 코드는 단일 점수가 아니라 findings 합집합으로 판단 |
| 가중 루브릭 | Content 30 / SEO 25 / E-E-A-T 15 / Technical 15 / AI citation 15, ≥90 + P0 없음 | claude-blog `quality-scoring.md` | 단어수·키워드 쿼터 명시적 거부 |
| LLM judge | 루브릭 점수 0.75 통과, 예시 점수 복사 금지, 코드가 점수–통과 일관성 검증 | content-foundry `qa_agent` | 사실 확인 없음 |
| 다중 모델 합집합 | 3 reads(교차 벤더), 최소 2개 유효 응답 아니면 fail-closed | tymoshenko `qa_review.py` | 비용 증가 |
| 리서치 루브릭 | groundedness 30 / specificity 25 / coverage 20 / actionability 15 / format 10, <70 보완, <50 재작업 | claude-blog `blog-researcher` | — |
| 스크립트 게이트 | PUBLISH / TARGET / BLOCK | claude-skills `content_quality_gates.py` | **문서와 구현 불일치**(문서가 말하는 키워드 3–5회·가독성 70 등 미구현) |

## 5. 출력 계약

- 구조화된 finding: severity, basis(contradicted > not_in_research > other), kind, action, exact target (tymoshenko)
- 리뷰어 출력은 간이 기술 영어(ASD-STE100)로, 정확한 인용 포함 → 사람이 기사를 열지 않고도 조치 가능 (tymoshenko)
- JSON 강제 래퍼(varaddjoshi), 2단계 리서치(도구 호출 모델 → 도구 없는 모델이 JSON 정리; content-foundry)

## 6. 공식 가이드와 충돌하는 프롬프트 패턴 (주의)

Google Search Central(helpful content, spam policies, SEO starter guide, AI optimization guide) 기준으로 아래 패턴은 **그대로 채택하면 안 된다**:

| 패턴 | 소스 | 충돌 내용 |
|---|---|---|
| 고정 2000+ 단어, 키워드 밀도 1–2% | seomachine | Google은 단어 수 목표·키워드 밀도 개념을 권장하지 않음, 키워드 스터핑은 스팸 |
| 키워드 밀도 0.5–2.5% / 1–3% | claude-skills 스크립트(서로 불일치), tymoshenko(하우스 기준) | 동일 |
| 가상 인물 미니 스토리 | seomachine `write.md` | 꾸며낸 경험 → Who/How 신뢰성 문제. 쓰려면 가상 사례임을 표시 |
| AI 작성 흔적 숨기기(`/scrub`) | seomachine | Google은 독자가 예상할 경우 자동화 사용 공개를 권장. Flapfx는 이미 "AI 에이전트 팀" 공개 중 |
| llms.txt, 청킹 등 AI 전용 최적화 | claude-seo GEO 일부 | Google AI optimization guide는 Google 검색에 불필요하다고 명시(타 엔진은 미확인) |
| 전이어 강제("moreover", "furthermore") | anadecastrob | RightBlogger·marketingskills의 AI-tell 목록과 정면 충돌 |
| 출처 없는 성과 수치(121%, 22x, +81% 등) | seomachine, marketingskills 일부, claude-skills 페르소나 | 미검증 — 콘텐츠·의사결정 근거로 사용 금지 |

## 7. 한국어 · Flapfx 적용 시 고려 (가설)

- AI-tell 목록·구두점 규칙(em dash 등)은 영어 기준 → 한국어 AI 문체 특징(예: 과도한 "~할 수 있습니다", 상투적 도입·결말)은 **별도 수집 필요**.
- Flesch 가독성은 영어 전용 → 한국어 가독성 지표 미정.
- 금융성 주제(환율·세금)는 YMYL에 가까움(서브에이전트 판단, Google 판정 아님) → 사실 확인·면책 표현 규칙의 우선순위가 높다.
