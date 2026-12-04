#!/usr/bin/env python3
"""릴스 '항공권 싸게 사는 법' 시안.

    python3 make_reel.py preview                      # 영상 없이 장면별 화면 시안(frames.png)
    python3 make_reel.py <clips_dir> <music.mp3> <work_dir>   # 18초 영상 합성
숫자 기준: flapfx.com/flights, 2026-12-04 확인 (sources.md)
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
BLUE, LIME, WHITE, BLACK, INK = (47, 91, 255), (198, 255, 61), (255, 255, 255), (0, 0, 0), (20, 24, 40)
CX = 540  # 공통 규칙: 배너 · 자막 · 카드 · 엔딩은 화면 중앙 기준 좌우 대칭
F = lambda w, s: ImageFont.truetype(os.path.expanduser(f"~/Library/Fonts/Pretendard-{w}.otf"), s)

def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def text(d, y, s, size, fill=WHITE, w="Black", stroke=10):
    f = F(w, size)
    assert d.textlength(s, font=f) <= 860, f"글자가 넘침: {s}"
    d.text((CX, y), s, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=BLACK)

def banner(d):
    d.rounded_rectangle([110, 220, 970, 370], 34, fill=BLUE)
    d.text((CX, 295), "항공권 싸게 사는 법", font=F("Black", 72), fill=WHITE, anchor="mm")

def card(d, title, rows, foot, note=None):
    extra = 90 if note else 0
    y, h = 1030 - extra, 130 + 85 * len(rows) + 70 + extra  # 강조 줄이 있어도 아래 가림 영역을 넘지 않게 위로 올림
    d.rounded_rectangle([110, y, 970, y + h], 34, fill=WHITE)
    d.text((160, y + 70), title, font=F("ExtraBold", 44), fill=BLUE, anchor="lm")
    for i, (a, b) in enumerate(rows):
        ry = y + 160 + 85 * i
        d.text((160, ry), a, font=F("Medium", 40), fill=INK, anchor="lm")
        d.text((920, ry), b, font=F("Black", 48), fill=INK, anchor="rm")
    if note:
        ny = y + 130 + 85 * len(rows)
        d.rounded_rectangle([140, ny, 940, ny + 72], 20, fill=LIME)
        d.text((CX, ny + 36), note, font=F("ExtraBold", 38), fill=INK, anchor="mm")
    d.text((160, y + h - 45), foot, font=F("Medium", 28), fill=(80, 88, 110), anchor="lm")

# (이름, 클립 파일, 클립 시작초, 큰 자막[(글, 색)], 카드)
SCENES = [
    ("s1", "s1_beach.mp4", 2.0, [("같은 방콕 왕복인데", WHITE), ("26만원 차이?", LIME)], None),
    ("s2", "s2_bangkok.mp4", 3.0, [("① 출발일부터", WHITE), ("비교하기", WHITE)],
     ("인천→방콕 1주 왕복 최저가", [("12월 8일(화) 출발", "434,205원"), ("12월 27일(일) 출발", "690,248원")],
      "12월 4일 수집 · 실제 결제가와 다를 수 있음")),
    ("s3", "s3_gardens.mp4", 2.0, [("② 떠나는 요일만", WHITE), ("바꿔도 달라요", WHITE)],
     ("출발 요일별 평균 (만원)", [("방콕", "화 49.2 · 일 54.4"), ("다낭", "화 37.2 · 일 43.7"), ("싱가포르", "월 47.4 · 금 56.7")],
      "12월 4일 수집 · 12/4~1/31 출발분 평균",
      "방콕 · 다낭은 화요일 출발이 평균 가장 저렴")),
    ("s4", "s4_river.mp4", 6.0, [("③ 5월이 싸다?", WHITE), ("올해는 가장", LIME), ("비쌌어요", LIME)],
     ("5월 항공료 지수", [("2025년 (1년 중 최저)", "118.8"), ("2026년 (1년 중 최고)", "158.6")],
      "국가데이터처 국제항공료 지수 · 2026년은 1~11월 기준 · 실제 요금 아님")),
    ("s5", "s5_skyline.mp4", 3.0, [("날짜를 정하기 전에", WHITE), ("가격부터 비교", LIME)], None),
    ("end", None, 0, [], None),
]

def overlay(sc):
    name, _, _, lines, c = sc
    if name == "end":
        im = Image.new("RGBA", (W, H), BLUE + (255,)); d = ImageDraw.Draw(im)
        text(d, 620, "동남아 출발일 달력", 90, stroke=0); text(d, 750, "확인해 보세요", 90, stroke=0)
        d.rounded_rectangle([180, 900, 900, 1090], 40, fill=WHITE)
        d.text((CX, 995), "flapfx.com", font=F("Black", 100), fill=BLUE, anchor="mm")
        text(d, 1200, "12월 4일 수집 가격 · 예측 아님", 36, LIME, "ExtraBold", 0)
        return im
    im = blank(); d = ImageDraw.Draw(im); banner(d)
    for i, (s, col) in enumerate(lines):
        text(d, (620 if c else 820) + 130 * i, s, 100, col)
    if c: card(d, *c)
    return im

if sys.argv[1] == "preview":
    sheet = Image.new("RGB", (360 * 3, 640 * 2), WHITE)
    for i, sc in enumerate(SCENES):
        bg = Image.new("RGBA", (W, H), (110, 120, 140, 255))
        bg.alpha_composite(overlay(sc))
        sheet.paste(bg.convert("RGB").resize((360, 640)), (360 * (i % 3), 640 * (i // 3)))
    sheet.save(os.path.join(HERE, "frames.png")); sys.exit()

clips, music, work = sys.argv[1:4]
os.makedirs(work, exist_ok=True)
SEG, TOTAL = 3.0, 18.0
inputs, fl = [], []
for i, sc in enumerate(SCENES):
    png = os.path.join(work, f"{sc[0]}.png"); overlay(sc).save(png)
    if sc[1]:
        inputs += ["-ss", str(sc[2]), "-t", str(SEG), "-i", os.path.join(clips, sc[1])]
for sc in SCENES:
    inputs += ["-loop", "1", "-t", str(SEG), "-i", os.path.join(work, f"{sc[0]}.png")]
n = len(SCENES) - 1
for i in range(n):
    fl.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,eq=brightness=-0.06[b{i}]")
    fl.append(f"[b{i}][{n + i}:v]overlay=0:0:shortest=1,format=yuv420p[v{i}]")
fl.append(f"[{2 * n}:v]fps=30,format=yuv420p,setsar=1[v{n}]")
fl.append("".join(f"[v{i}]" for i in range(n + 1)) + f"concat=n={n + 1}:v=1:a=0[vout]")
inputs += ["-i", music]
fl.append(f"[{2 * n + 1}:a]atrim=0:{TOTAL},afade=t=out:st={TOTAL - 1.5}:d=1.5[aout]")
out = os.path.join(work, "reel.mp4")
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fl),
                "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", "30", "-b:v", "8M",
                "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), "-movflags", "+faststart", out], check=True)
print("저장:", out)
