# 소스·라이선스 기록 — 릴스 2026-12-03 "일본 여행 가기 전에, 엔화부터"

게시: https://www.instagram.com/reel/Dge4n_PKX6Z/ (2026-12-03, 목소리 해설 + 보정 개선판(v2), 사용자 승인 후 API 게시)
- 직전 버전 https://www.instagram.com/reel/Dge3y42iIwq/ (보정 v1) 도 사용자가 앱에서 삭제
- 이전 버전 https://www.instagram.com/reel/Dgeqvkutim3/ (음악만) 은 사용자가 앱에서 삭제(토큰에 instagram_manage_contents 권한 없음)
- 해설: 운영자 본인 녹음(voice-script.md), 편집 make_reel_voice.py

## 영상 (Pexels License — 무료·수정 가능·출처 표기 불필요. 금지: 인물이 제품을 보증하는 듯한 사용 등) 확인일 2026-12-03 https://www.pexels.com/license/
| 장면 | Pexels 영상 | 사용 구간 |
|---|---|---|
| 1 | https://www.pexels.com/video/aerial-view-of-clouds-through-airplane-window-34467289/ | 2~5초 |
| 2 | https://www.pexels.com/video/bustling-streets-of-tokyo-s-shopping-district-28869249/ | 5~8초 |
| 3 | https://www.pexels.com/video/nighttime-convenience-store-with-street-traffic-40760259/ | 3~6초 |
| 4 | https://www.pexels.com/video/close-up-of-scrumptious-ramen-bowl-31745143/ | 1~4초 |
| 5 | https://www.pexels.com/video/bustling-japanese-shopping-street-with-crowds-36549267/ | 2~5초 |

## 음악 (Mixkit Stock Music Free License — 허용: Social Media video posts, Online marketing ads) 확인일 2026-12-03 https://mixkit.co/license/#musicFree
- "Happy Times" by Alejandro Magaña (A. M.) — https://assets.mixkit.co/music/158/158.mp3, 0~18초, 끝 1.5초 페이드아웃
- 저작권 신고가 오면 team@mixkit.co 로 문의(라이선스 안내)

## 숫자
- 100엔 824.84원, 최근 90일 하위 2%: flapfx.com/bff/signal/JPY latest 2026-12-03 = 8.2484
- 일본 물가 한국 대비 112: 세계은행 2025, flapfx.com/prices/JPN
- 직구 면세 약 23,800엔: 관세청 과세환율(USD 1,342.82, JPY 8.4409), content/drafts/2026-12-03-japan-jikgu-customs/facts.md

## 파일 처리
- 영상은 임시 저장소에 올렸다가 게시 후 삭제(두 버전 모두 공개 URL 404 확인). 로컬 렌더 영상도 삭제. 녹음 원본은 사용자 다운로드 폴더에 있음(저장소에 넣지 않음).
- 재제작: `make_reel.py` + 위 영상·음악 (같은 구간)
