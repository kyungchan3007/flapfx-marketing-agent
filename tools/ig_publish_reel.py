#!/usr/bin/env python3
"""인스타그램 릴스 게시 (Instagram Graph API, 표준 라이브러리만).

기본은 '준비만': 컨테이너를 만들고 처리 완료(FINISHED)까지 기다린 뒤 멈춘다.
실제 게시(--publish)는 사용자가 자기 터미널에서 직접 실행하고 "게시"를 입력해야만 된다. 에이전트가 실행하면 거부된다.

    python3 tools/ig_publish_reel.py --video-url URL --caption-file caption.txt --state state.json [--thumb-offset 4500]
    python3 tools/ig_publish_reel.py --state state.json --publish

필요한 .env: IG_USER_ID, IG_ACCESS_TOKEN, (선택) IG_APP_SECRET
"""
import argparse, hashlib, hmac, json, os, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://graph.facebook.com/v21.0"


def env():
    e = {}
    for line in open(os.path.join(ROOT, ".env"), encoding="utf-8"):
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1); e[k.strip()] = v.strip()
    for k in ("IG_USER_ID", "IG_ACCESS_TOKEN"):
        if not e.get(k): sys.exit(f".env 값이 비어 있습니다: {k}")
    return e


E = env()
TOK, UID = E["IG_ACCESS_TOKEN"], E["IG_USER_ID"]
PROOF = hmac.new(E["IG_APP_SECRET"].encode(), TOK.encode(), hashlib.sha256).hexdigest() if E.get("IG_APP_SECRET") else None


def call(method, path, params=None):
    params = dict(params or {})
    if PROOF: params["appsecret_proof"] = PROOF
    data = None; url = f"{BASE}/{path}"
    if method == "GET": url += "?" + urllib.parse.urlencode(params)
    else: data = urllib.parse.urlencode(params).encode()
    req = urllib.request.Request(url, data=data, method=method, headers={"Authorization": "Bearer " + TOK})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=60).read())
    except urllib.error.HTTPError as e:
        sys.exit(f"API 오류 {e.code}: {json.loads(e.read()).get('error', {}).get('message', '?')}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--video-url"); ap.add_argument("--caption-file"); ap.add_argument("--state", required=True)
    ap.add_argument("--thumb-offset", type=int, default=0); ap.add_argument("--publish", action="store_true")
    a = ap.parse_args()
    st = json.load(open(a.state)) if os.path.exists(a.state) else {}

    if a.publish:
        # 게시는 사용자가 자기 터미널에서 직접 실행할 때만 허용한다(에이전트 실행은 터미널 입력이 없어 거부됨).
        if not (sys.stdin.isatty() and sys.stdout.isatty()):
            sys.exit("게시는 사용자가 직접 터미널에서 실행해야 합니다. 에이전트는 --publish 를 실행할 수 없습니다.")
        if st.get("published"): sys.exit(f"이미 게시됨: {st.get('permalink')}")
        print("게시할 캡션:\n" + (open(a.caption_file, encoding="utf-8").read() if a.caption_file else "(state의 컨테이너 캡션)"))
        if input("인스타에 게시하려면 '게시'라고 입력하세요: ").strip() != "게시": sys.exit("취소했습니다.")
        cid = st.get("container_id") or sys.exit("컨테이너가 없습니다. 먼저 준비 단계를 실행하세요.")
        s = call("GET", cid, {"fields": "status_code"})
        if s.get("status_code") != "FINISHED": sys.exit(f"컨테이너 상태가 FINISHED가 아닙니다: {s}")
        pub = call("POST", f"{UID}/media_publish", {"creation_id": cid})
        info = call("GET", pub["id"], {"fields": "permalink,timestamp"})
        st.update(published=True, media_id=pub["id"], permalink=info.get("permalink"), published_at=info.get("timestamp"))
        json.dump(st, open(a.state, "w"), ensure_ascii=False, indent=2)
        print("게시 완료:", info.get("permalink")); return

    caption = open(a.caption_file, encoding="utf-8").read().strip()
    first = caption.split("\n")[0]
    recent = call("GET", f"{UID}/media", {"fields": "caption,timestamp,permalink", "limit": "20"}).get("data", [])
    dup = [m for m in recent if (m.get("caption") or "").startswith(first)]
    if dup: sys.exit(f"같은 첫 줄의 게시물이 이미 있어 중단: {dup[0].get('permalink')}")
    today = time.strftime("%Y-%m-%d", time.gmtime())
    same_day = [m for m in recent if (m.get("timestamp") or "").startswith(today)]
    print(f"오늘(UTC {today}) 이미 올라간 게시물: {len(same_day)}개", *[m.get("permalink") for m in same_day])
    if st.get("container_id"):
        s = call("GET", st["container_id"], {"fields": "status_code"})
        if s.get("status_code") == "FINISHED": print("기존 컨테이너 사용:", st["container_id"]); return
    params = {"media_type": "REELS", "video_url": a.video_url, "caption": caption, "share_to_feed": "true"}
    if a.thumb_offset: params["thumb_offset"] = str(a.thumb_offset)
    cid = call("POST", f"{UID}/media", params)["id"]
    for _ in range(60):
        s = call("GET", cid, {"fields": "status_code,status"})
        if s.get("status_code") in ("FINISHED", "ERROR", "EXPIRED"): break
        time.sleep(5)
    st.update(container_id=cid, container_status=s.get("status_code"), video_url=a.video_url, created_at=time.strftime("%Y-%m-%dT%H:%M:%S"))
    json.dump(st, open(a.state, "w"), ensure_ascii=False, indent=2)
    print("준비 완료(게시 안 함):", s, "\n캡션:\n" + caption)


if __name__ == "__main__":
    main()
