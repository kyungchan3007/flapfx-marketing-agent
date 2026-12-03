#!/usr/bin/env python3
"""네이버 데이터랩 검색어 트렌드 API로 주제별 월간 상대 추이(최대값=100)를 조회한다 (표준 라이브러리만 사용).

절대 검색량이 아니라 같은 요청 안에서의 상대 비율이다. 요청이 다르면 값끼리 비교할 수 없다.
출력: research/keywords/trend-naver-<날짜>.json

사용법: python3 tools/naver_datalab_trend.py
API 문서: https://developers.naver.com/docs/serviceapi/datalab/search/search.md (요청당 그룹 최대 5개, 그룹당 키워드 최대 20개)
"""
import datetime, json, os, sys, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 비교 세트: 같은 요청 안의 그룹끼리만 비교 가능
REQUESTS = {
    "clusters": [
        {"groupName": "환전·환율", "keywords": ["엔화 환율", "달러 환율", "엔화 환전", "환전 수수료", "환율 전망"]},
        {"groupName": "통화 환산", "keywords": ["환율 계산기", "1000엔 한국돈", "100달러 원화"]},
        {"groupName": "여행 경비·물가", "keywords": ["일본 여행 경비", "오사카 여행 경비", "다낭 여행 경비", "일본 물가", "해외여행 경비"]},
        {"groupName": "항공권 시기", "keywords": ["항공권 싼 시기", "일본 항공권 싼 시기", "비행기표 싸게 사는 법"]},
        {"groupName": "직구 세금", "keywords": ["직구 면세 한도", "해외직구 관세", "관부가세 계산기", "합산과세", "알리 직구 관세"]},
    ],
    "currencies": [
        {"groupName": "엔화", "keywords": ["엔화 환율", "엔화 환전"]},
        {"groupName": "달러", "keywords": ["달러 환율", "달러 환전"]},
        {"groupName": "유로", "keywords": ["유로 환율", "유로 환전"]},
        {"groupName": "바트", "keywords": ["바트 환율", "바트 환전"]},
        {"groupName": "베트남 동", "keywords": ["베트남 동 환전", "베트남 환율"]},
    ],
    "destinations": [
        {"groupName": "일본", "keywords": ["일본 여행 경비", "도쿄 여행 경비", "오사카 여행 경비", "일본 물가"]},
        {"groupName": "베트남", "keywords": ["다낭 여행 경비", "베트남 물가", "베트남 여행 경비"]},
        {"groupName": "태국", "keywords": ["방콕 여행 경비", "태국 물가", "태국 여행 경비"]},
        {"groupName": "대만", "keywords": ["대만 여행 경비", "대만 물가"]},
        {"groupName": "유럽", "keywords": ["유럽 여행 경비", "파리 물가", "유럽 물가"]},
    ],
    "jikgu": [
        {"groupName": "미국 직구", "keywords": ["미국 직구 관세", "아마존 직구 관세", "블랙프라이데이 직구"]},
        {"groupName": "일본 직구", "keywords": ["일본 직구 관세", "일본 직구 관세 150달러", "일본 관부가세 계산기"]},
        {"groupName": "중국 직구", "keywords": ["알리 직구 관세", "중국 직구 관세 기준", "알리 관부가세 계산기"]},
        {"groupName": "규칙 일반", "keywords": ["직구 면세 한도", "합산과세", "목록통관"]},
    ],
}


def load_env():
    path = os.path.join(ROOT, ".env")
    if not os.path.exists(path):
        sys.exit(".env 파일이 없습니다. .env.example 을 복사해 값을 채워 주세요.")
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip())
    for k in ("NAVER_CLIENT_ID", "NAVER_CLIENT_SECRET"):
        if not os.environ.get(k):
            sys.exit(f"값이 비어 있습니다: {k}")


def main():
    load_env()
    end = datetime.date.today().replace(day=1) - datetime.timedelta(days=1)  # 지난달 말
    start = datetime.date(end.year - 3, 1, 1)
    results = {"collected_at": datetime.date.today().isoformat(), "start": start.isoformat(),
               "end": end.isoformat(), "note": "각 요청 안에서 최대값=100인 상대 비율. 요청 간 비교 불가.", "requests": {}}
    for name, groups in REQUESTS.items():
        body = json.dumps({"startDate": start.isoformat(), "endDate": end.isoformat(),
                           "timeUnit": "month", "keywordGroups": groups}).encode()
        req = urllib.request.Request("https://openapi.naver.com/v1/datalab/search", data=body, headers={
            "X-Naver-Client-Id": os.environ["NAVER_CLIENT_ID"],
            "X-Naver-Client-Secret": os.environ["NAVER_CLIENT_SECRET"], "Content-Type": "application/json"})
        try:
            results["requests"][name] = json.loads(urllib.request.urlopen(req, timeout=20).read().decode())
            print(f"완료: {name}")
        except urllib.error.HTTPError as e:
            print(f"실패: {name} {e.code} {e.read().decode(errors='ignore')[:200]}", file=sys.stderr)
    out = os.path.join(ROOT, f"research/keywords/trend-naver-{results['collected_at']}.json")
    json.dump(results, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"저장: {out}")


if __name__ == "__main__":
    main()
