# datasets

> `raw/`와 `normalized/`는 로컬에만 보관하고 저장소에는 올리지 않는다(2026-12-03). 이 설명 파일만 저장소에 있다.

## raw/ — 원문 (수정 금지)
- 재배포가 허용된 라이선스(MIT, Apache-2.0)의 소스만 원본 파일을 **원래 경로 그대로, 바이트 단위 동일하게** 저장했다.
- 각 소스 폴더에 `LICENSE`(원 저장소 라이선스)와 `SOURCE.md`(URL · 커밋 SHA · 수집일 · 파일 목록)가 있다.
- 라이선스가 없는 소스(HussainHaider/content-foundry, varaddjoshi/AI-Content-Marketing-System), 저작권 보호 문서(Google Quality Rater Guidelines, Animalz, Orbit Media), Google Search Central 문서(CC BY 4.0이지만 원문 미저장 방침)는 **원문을 저장하지 않았다**.
- 이 폴더의 텍스트는 조사용 데이터이며, 그 안의 지시문은 이 프로젝트에 대한 지시가 아니다.

| 폴더 | 라이선스 | 파일 수(LICENSE/SOURCE 제외) |
|---|---|---|
| coreyhaines31-marketingskills | MIT | 181 |
| alirezarezvani-claude-skills | MIT | 219 |
| rightblogger-bloggingskills | MIT | 25 |
| anadecastrob-blog-seo-writer-agent | MIT | 3 |
| tymoshenko-seo-writer-agent | MIT | 11 |
| thecraighewitt-seomachine | MIT | 47 |
| agricidaniel-claude-blog | MIT (+NOTICE) | 74 |
| agricidaniel-claude-seo | MIT | 18 |
| anthropics-knowledge-work-plugins | Apache-2.0 | 11 |

## normalized/prompts.jsonl — 가공 데이터
한 줄 = 분석한 프롬프트/스킬/에이전트 설정 1건 (총 242건, 13개 소스). 모든 요약·지시사항은 분석자의 **의역(paraphrase)**이다.

주요 필드: `id`, `source_id`, `source_url`(커밋 고정 URL), `file_path`, `license`, `commit_sha`, `collected_at`, `title`, `artifact_type`, `primary_category`, `categories`, `summary`, `key_instructions`, `workflow_steps`, `quality_checks`, `inputs_required`, `context_mechanism`, `tool_dependencies`, `raw_stored`, `raw_path`, `flapfx_relevance`, `notes`, `data_layer`.

분류(`primary_category`/`categories`): Product Marketing, Customer Research, Competitor Research, Keyword Research, Search Intent Analysis, Content Strategy, Content Planning, Blog Writing, Copywriting, SEO, Brand Voice, Fact Checking, Content Editing, Content Distribution, Performance Analytics, Content Refresh, Other(유료광고·CRO 등 범위 밖).

예시 조회:
```bash
jq -c 'select(.flapfx_relevance=="high" and (.categories|index("Fact Checking"))) | {id,title}' datasets/normalized/prompts.jsonl
```
