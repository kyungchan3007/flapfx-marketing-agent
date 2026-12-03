# research/keywords

| 파일 | 내용 | 출처 / 주의 |
|---|---|---|
| `seeds.json` | 5개 의도 클러스터별 시드 키워드 70개 | 직접 작성 (Flapfx 기능 기준) |
| `autocomplete-2026-12-03.csv` | 시드별 네이버·구글 자동완성 962행(고유 794개) | **주의:** 수집 후 확인한 결과, 네이버 자동완성(ac.search.naver.com)의 robots.txt가 모든 봇 접근을 금지하고 있었다. 1회 수집분만 시드 목록으로 쓰고, 이후 자동 수집은 하지 않는다(2026-12-03 사용자 결정). 검색량이 아니라 "검색어 존재"만 보여 준다. |
| `volume-naver-<날짜>.csv` | 네이버 검색광고 키워드 도구 월간 검색량(PC/모바일) | 공식 API, `tools/naver_keyword_volume.py` |
| `keyword-universe.csv` | 관련 키워드 2,277개: 클러스터·세부 의도·검색량·Flapfx 랜딩·블로그 적합도 | `tools/classify_keywords.py` 규칙 기반 분류(오분류 가능) |
| `keyword-research-report.md` | 키워드 조사 보고서(요약·발견·공백·주제 후보) | — |
| `trend-naver-<날짜>.json` | 네이버 데이터랩 월간 상대 추이 | **보류(2026-12-03):** 개발자센터 사용 API 목록에서 항목을 찾지 못해 사용하지 않기로 함. 스크립트 `tools/naver_datalab_trend.py`는 남겨 둠. 추이는 datalab.naver.com에서 수동 확인 |

## 정책
- 검색 결과 화면(SERP)과 자동완성은 자동으로 수집하지 않는다(네이버·구글 robots.txt 금지).
- 검색량·추이는 공식 API만 쓴다. API 키는 `.env`에만 두고 커밋하지 않는다.
- 상위 노출 콘텐츠 조사는 사람이 직접 보거나, 서치어드바이저·Search Console 데이터로 대신한다.
