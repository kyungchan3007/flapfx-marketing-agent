#!/usr/bin/env python3
"""릴스 '일본 여행 가기 전에, 엔화부터' 제작 스크립트.
오버레이(배너·자막·카드)는 Pillow로 PNG를 그리고, ffmpeg로 Pexels 영상 위에 합성한다.

    python3 make_reel.py <clips_dir> <work_dir>
출력: <work_dir>/reel.mp4 (1080x1920, 30fps, 18초, 무음 AAC 트랙)
숫자 기준: flapfx.com/bff/signal/JPY latest 2026-12-03 = 8.2484 (100엔 824.84원), percentile 0.02
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

CLIPS, WORK = sys.argv[1], sys.argv[2]
os.makedirs(WORK, exist_ok=True)
W, H = 1080, 1920
BLUE, LIME, WHITE, BLACK, INK = (47, 91, 255), (198, 255, 61), (255, 255, 255), (0, 0, 0), (20, 24, 40)
FB = os.path.expanduser("~/Library/Fonts/Pretendard-Black.otf")
FX = os.path.expanduser("~/Library/Fonts/Pretendard-ExtraBold.otf")
FM = os.path.expanduser("~/Library/Fonts/Pretendard-Medium.otf")
MONO = "/System/Library/Fonts/Menlo.ttc"
font = lambda p, s, i=0: ImageFont.truetype(p, s, index=i)

def blank():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def banner():
    im = blank(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 400], fill=BLUE + (255,))
    d.text((W // 2, 225), "일본 여행 준비 중이라면", font=font(FB, 78), fill=WHITE, anchor="mm")
    d.text((W // 2, 325), "flapfx", font=font(MONO, 44, 1), fill=LIME, anchor="mm")
    return im

def rich_line(d, y, parts, size):
    """parts: [(text, color)] 를 가운데 정렬로 외곽선 있게 그림"""
    f = font(FB, size)
    total = sum(d.textlength(t, font=f) for t, _ in parts)
    x = (W - total) / 2
    for t, c in parts:
        d.text((x, y), t, font=f, fill=c, anchor="lm", stroke_width=10, stroke_fill=BLACK)
        x += d.textlength(t, font=f)

def caption(lines, size=104, y0=860):
    im = blank(); d = ImageDraw.Draw(im)
    for i, parts in enumerate(lines):
        rich_line(d, y0 + i * int(size * 1.25), parts, size)
    return im

def card(num, title, sub, foot=None, y=1170):
    im = blank(); d = ImageDraw.Draw(im)
    x0, x1, h = 70, W - 160, 230
    d.rounded_rectangle([x0 + 8, y + 10, x1 + 8, y + h + 10], 34, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y, x1, y + h], 34, fill=WHITE + (255,))
    d.ellipse([x0 + 34, y + 60, x0 + 134, y + 160], fill=LIME + (255,))
    d.text((x0 + 84, y + 110), str(num), font=font(MONO, 56, 1), fill=INK, anchor="mm")
    d.text((x0 + 170, y + 82), title, font=font(FX, 52), fill=INK, anchor="lm")
    d.text((x0 + 170, y + 150), sub, font=font(FM, 38), fill=(80, 88, 110), anchor="lm")
    d.text((x1 - 34, y + h - 34), "flapfx.com", font=font(MONO, 28, 1), fill=BLUE, anchor="rs")
    if foot:
        d.text(((x0 + x1) // 2, y + h + 58), foot, font=font(FM, 30), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=BLACK)
    return im

def tag():
    im = blank(); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 1770, 250, 1850], 40, fill=(0, 0, 0, 150))
    d.ellipse([88, 1795, 118, 1825], fill=LIME + (255,))
    d.text((140, 1810), "일본", font=font(FX, 40), fill=WHITE, anchor="lm")
    return im

def ending():
    im = Image.new("RGBA", (W, H), BLUE + (255,)); d = ImageDraw.Draw(im)
    d.text((W // 2, 640), "떠나기 전에", font=font(FB, 110), fill=WHITE, anchor="mm")
    d.text((W // 2, 790), "한 번 확인", font=font(FB, 110), fill=WHITE, anchor="mm")
    d.rounded_rectangle([140, 960, W - 140, 1160], 40, fill=WHITE)
    d.text((W // 2, 1060), "flapfx.com", font=font(MONO, 92, 1), fill=BLUE, anchor="mm")
    d.rounded_rectangle([250, 1230, W - 250, 1320], 45, fill=LIME)
    d.text((W // 2, 1275), "환율 · 여행 물가 · 직구 계산", font=font(FX, 40), fill=INK, anchor="mm")
    d.text((W // 2, 1480), "12월 3일 기준 · 예측이 아니라 지난 90일과 비교한 위치입니다", font=font(FM, 32), fill=WHITE, anchor="mm")
    return im

W_ = WHITE; L_ = LIME
layers = {
    "banner": banner(), "tag": tag(), "end": ending(),
    "c1": caption([[("일본 간다!", W_)]], 150),
    "c2": caption([[("100엔 = ", W_), ("824.84원", L_)]]),
    "k2": card(1, "엔화 환율", "최근 90일 중 낮은 쪽", "12월 3일 기준 · 한국수출입은행 매매기준율 · 예측 아님"),
    "c3": caption([[("편의점 1,000엔", W_)], [("= ", W_), ("8,248원", L_)]], 104),
    "c4": caption([[("하루 예산은?", W_)]], 140),
    "k4": card(2, "일본 여행 물가", "한국보다 12% 높음", "세계은행 2025년 물가 수준 기준"),
    "c5": caption([[("직구 면세는", W_)], [("약 23,800엔", L_), ("까지", W_)]], 104),
    "k5": card(3, "직구 계산기", "150달러 넘으면 전체 과세", "12월 3일 관세청 과세환율 기준"),
}
for k, im in layers.items():
    im.save(os.path.join(WORK, f"{k}.png"))

# (클립, 시작초) — 장면당 3초
scenes = [("s1_plane.mp4", 2.0), ("s2_tokyo.mp4", 5.0), ("s3_konbini.mp4", 3.0), ("s4_ramen.mp4", 1.0), ("s5_shopping.mp4", 2.0)]
SEG = 3.0
inputs, filters = [], []
for i, (f, ss) in enumerate(scenes):
    inputs += ["-ss", str(ss), "-t", str(SEG), "-i", os.path.join(CLIPS, f)]
    filters.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,"
                   f"eq=brightness=-0.04:saturation=1.1[v{i}]")
n = len(scenes)
inputs += ["-loop", "1", "-t", "3", "-i", os.path.join(WORK, "end.png")]
filters.append(f"[{n}:v]fps=30,format=yuv420p,setsar=1[v{n}]")
filters.append("".join(f"[v{i}]" for i in range(n + 1)) + f"concat=n={n + 1}:v=1:a=0[base]")
# 오버레이: (이름, 시작, 끝)
ov = [("banner", 0, 15), ("c1", 0.2, 3), ("c2", 3.15, 6), ("k2", 3.5, 6), ("c3", 6.15, 9),
      ("c4", 9.15, 12), ("k4", 9.5, 12), ("c5", 12.15, 15), ("k5", 12.5, 15)]
cur = "base"
for j, (name, st, en) in enumerate(ov):
    idx = n + 1 + j
    inputs += ["-loop", "1", "-t", "18", "-i", os.path.join(WORK, f"{name}.png")]
    filters.append(f"[{idx}:v]format=rgba,fade=in:st={st}:d=0.18:alpha=1[o{j}]")
    filters.append(f"[{cur}][o{j}]overlay=0:0:enable='between(t,{st},{en})'[b{j}]")
    cur = f"b{j}"
aidx = n + 1 + len(ov)
inputs += ["-f", "lavfi", "-t", "18", "-i", "anullsrc=r=44100:cl=stereo"]
out = os.path.join(WORK, "reel.mp4")
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filters),
       "-map", f"[{cur}]", "-map", f"{aidx}:a", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-r", "30", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M", "-c:a", "aac", "-b:a", "128k",
       "-t", "18", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("저장:", out)
