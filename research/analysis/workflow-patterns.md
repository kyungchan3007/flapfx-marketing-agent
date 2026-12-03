# Workflow Patterns — 콘텐츠 마케팅 실행 절차

- 작성일: 2026-12-03 · 근거: 19개 소스(`research/sources/source-index.json`)

## 1. 공통 블로그 파이프라인 (소스 종합)

```
[0] 컨텍스트 구축 ── product/brand/audience/proof 파일 (1회 + 버전 갱신)
      │
[1] 리서치 ──────── 키워드 · SERP · 경쟁 · 독자 질문 · 사실 코퍼스(출처+날짜+공백)
      │   ◇ 게이트: 데이터/사실 없으면 중단 (tymoshenko)
[2] 기획 ────────── 토픽 우선순위 · 캘린더 · 정보 이득 1문장
      │   ◇ 사람 승인: 토픽/캘린더 (anadecastrob, content-foundry)
[3] 브리프/아웃라인 ─ H2 구조 · 섹션별 의도/분량 · 리서치 질문
      │   ◇ 사람 승인(선택): 아웃라인 (claude-blog, RightBlogger)
[4] 초안 ────────── 섹션 단위 작성, 답변 우선, 근거 인용, [NEED] 플래그
      │
[5] 검증 ────────── 사실 확인 · 루브릭 리뷰(다중 모델) · AI-tell 1회 점검 · SEO/메타/스키마/내부링크
      │   ◇ 자동 수정은 안전 허용목록만, 나머지는 사람에게 제안 (tymoshenko)
      │   ◇ 수정 루프 상한 2–3회, 실패 시 review-required (seomachine, content-foundry, claude-blog)
[6] 발행 ────────── CMS draft 생성 → 사람이 최종 발행
      │
[7] 배포 ────────── SNS/뉴스레터용 재가공(atomization)
      │
[8] 분석 ────────── GSC 기반 기회(순위 5–20위), 감쇠 탐지, 실험 통계
      │
[9] 리프레시 ────── 진단표 → 커버리지 그리드 → Keep/Revise/New → 승인 → 갱신 (URL 유지)
      └─► 학습(Learnings)을 [0] 컨텍스트에 승인 후 반영
```

## 2. 단계별 비교

| 단계 | 소스별 구현 | 차이점 |
|---|---|---|
| 리서치 | tymoshenko: Ahrefs 키워드 + Parallel 딥리서치(사실마다 source_url, as_of, gaps) / content-foundry: Serper 최대 5라운드 / RightBlogger: MCP 있으면 사용, 없으면 "추정" 라벨 / claude-blog: 출처 등급(tier 4–5 거부) | 유료 API 의존도 차이 큼 |
| 기획 | marketingskills: 가중 점수 impact 40 / fit 30 / search 20 / resources 10, 캘린더 60/30/10 / RightBlogger: 순위표 + refresh·merge·proof-gap·cut 목록, "한 의도당 한 페이지" / seomachine: impact 50 / effort 30 / confidence 20 | 점수 가중치는 모두 **하우스 기준(외부 검증 없음)** |
| 브리프 | tymoshenko: 섹션 예산 합 = 목표 분량 ±5%, H2 5–7개, 경쟁 페이지 3–7개를 **코드로 측정**한 분량 기준 / RightBlogger: 길이 티어(500–3,500), H2당 200–350단어 | Google은 분량 목표 비권장 → "커버리지 하한"으로만 쓰는 claude-seo 방식이 더 안전 |
| 초안 | 섹션 단위 작성(RightBlogger), 작성자 에이전트에 도구 권한 없음(claude-blog), 마커(`[INTERNAL-LINK]`, `[IMAGE]`)를 남기고 오케스트레이터가 해결 | — |
| 검증 | 감점식(tymoshenko), 가중 루브릭(claude-blog), 스크립트 게이트(claude-skills), 7 스윕(marketingskills), 2-pass 사실 확인(varaddjoshi) | 강제력: 코드 게이트 > LLM 판정 > 프롬프트 자체점검 |
| 발행 | draft only(seomachine, content-foundry), 명시적 publish 명령만(tymoshenko), "PR 열기"가 기본(marketingskills SEO operator) | 자동 공개 발행 사례 없음 |
| 분석 | seomachine: 기회 분류(11–20위 quick win, 하락, 저CTR, 트렌드, 경쟁 공백) / claude-blog: 클릭 하락 20/40/60% 심각도, GSC 잘림 시 "needs_validation" / claude-skills: 중앙값·순열검정·다중비교 보정, "유의 결과 없음"도 유효 | Flapfx는 쿠키·GA 미사용 → GSC/네이버 서치어드바이저 중심이 될 가능성(가설) |
| 리프레시 | marketingskills: 상위 3+2개 SERP 커버리지 그리드(expected/common/distinctive/uncovered) / RightBlogger: 진단표(outdated, intent shift, outpaced, cannibalized, AI 답변 흡수, Discover 하락, 콘텐츠 문제 아님) / Animalz: refresh·consolidate·prune 규칙 | 날짜는 실질 변경 시에만 갱신(Google 가이드와 일치) |

## 3. 반복 루프 (운영 자동화)

marketingskills `marketing-loops`의 9요소 설계: cadence, act-when, purpose, skills, body, self-check, state/idempotency, stop, output.
- 주기는 신호 속도에 맞춤: 순위 주간, 콘텐츠 감쇠 월간, 언급 일간
- "루프하지 말아야 할 때" 명시, 과장 어휘 금지
- SEO operator 메모리: `brief.md`, `claims.md`(주장 원장+출처), `queries.csv`(페이지 1개 ↔ 주요 쿼리 1개), `queue.md`(노력 시간당 기대 전환 순), `prompts.md`(AI 프롬프트 패널), `snapshots/`, `reports/`

## 4. 품질 검증 규칙 — 공식 가이드 기반 (Google Search Central 종합)

서브에이전트가 Google 문서 6종에서 도출한 AI 블로그 에이전트용 체크 후보(상세: `source-notes/google-search-central-helpful-content.notes.md`):

1. **Who**: 실제 책임 주체(사람 또는 편집 책임 조직) 바이라인, 가짜 인물·경력·경험 금지
2. **How**: 독자가 궁금해할 경우 AI 활용·데이터·검증 방법을 짧게 공개
3. **Why**: 브리프마다 해결할 독자 문제 명시, 검색량만 보고 고른 주제 거부
4. **정보 이득**: 다른 곳에 없는 것(Flapfx: 자체 90일 신호·계산·방법론) 필수
5. **정확성**: 모든 수치에 출처, 발행 시점 재검증, 금융 결정 관련 주의, "투자 조언 아님" 유지
6. **메타데이터 검토**: AI가 만든 title/description/alt/구조화 데이터도 본문과 같은 검토
7. **분량·밀도 목표 금지**: 분량 채우기·키워드 밀도 규칙은 실패 처리, 본론 전 군더더기 지적
8. **대량 생성 가드**: 통화별·국가별 일괄 생성 시 페이지별 고유 가치 확인 + 사람 샘플 검토 + 상한 (claude-seo: 30 경고, 50 정지)
9. **신선도 정직성**: 실질 수정 시에만 수정일 변경
10. **AI 전용 꼼수 기대 금지**: llms.txt·청킹·롱테일 변형 재작성 등은 Google 검색에 불필요
11. **설명적 제목·앵커·이미지 alt, 신뢰할 수 있는 외부 인용**
12. **숨김 텍스트·스터핑·도어웨이·스크랩 재작성 금지, 순위 확인은 Search Console로**

## 5. Flapfx와의 접점 (가설)

| 패턴 | Flapfx 접점 |
|---|---|
| 정보 이득 게이트 | 자체 일일 데이터(90일 신호, 물가 비율, 항공료 지수)가 정보 이득의 원천이 될 수 있음 |
| 대량 생성 가드 | 이미 22개 통화·39개국 템플릿 페이지 보유 → 블로그에서 같은 축으로 대량 생성 시 스팸 정책 위험 |
| 사실 확인 + 발행 시점 재검증 | 수치가 매일 바뀜 → 글에 "기준일" 필수, 갱신 루프 필요 |
| draft-only 발행 | 블로그 위치(자체 /blog vs 외부 플랫폼) 미정 → 발행 연동 방식 결정 필요 |
| GSC 기반 분석 | 사이트가 쿠키·GA를 쓰지 않음 → 검색 콘솔 데이터 접근이 핵심 |
| 계산기로의 전환 | 콘텐츠 → `/calc`, `/currencies/{CODE}`, `/prices/{ISO3}` 내부 링크가 전환 경로 |
