#!/usr/bin/env python3
"""해설(사용자 목소리) 버전 릴스/쇼츠 제작.
녹음에서 문장 구간을 잘라 이어 붙이고, 문장마다 장면을 바꾸며, 말에 맞춘 자막과 음악 덕킹을 넣는다.

    python3 make_reel_voice.py <clips_dir> <voice.m4a> <music.mp3> <work_dir>
문장 구간(초)은 녹음 파일의 무음 구간 분석(ffmpeg silencedetect)으로 정했다. 녹음이 바뀌면 SEGMENTS를 다시 맞춘다.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

CLIPS, VOICE, MUSIC, WORK = sys.argv[1:5]
os.makedirs(WORK, exist_ok=True)
W, H = 1080, 1920
BLUE, LIME, WHITE, BLACK, INK = (47, 91, 255), (198, 255, 61), (255, 255, 255), (0, 0, 0), (20, 24, 40)
FB = os.path.expanduser("~/Library/Fonts/Pretendard-Black.otf")
FX = os.path.expanduser("~/Library/Fonts/Pretendard-ExtraBold.otf")
FM = os.path.expanduser("~/Library/Fonts/Pretendard-Medium.otf")
MONO = "/System/Library/Fonts/Menlo.ttc"
font = lambda p, s, i=0: ImageFont.truetype(p, s, index=i)
LEAD, GAP, TAIL = 0.25, 0.35, 1.0
# 목소리 보정 체인. v1(첫 게시본): highpass=f=80,afftdn=nf=-25
# v2: 저음 웅웅거림 정리 + 탁한 중저음 감소 + 발음 대역 강조 + 압축 + 치찰음 완화, 잡음 제거는 약하게(원본 잡음이 -59dB로 이미 조용함)
VOICE_CHAIN = os.environ.get("VOICE_CHAIN", "highpass=f=100,equalizer=f=250:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1.0:g=3,equalizer=f=10000:t=q:w=0.8:g=2,afftdn=nf=-50,acompressor=threshold=0.12:ratio=3:attack=8:release=120:makeup=2,deesser=i=0.4")
MUSIC_VOL = float(os.environ.get("MUSIC_VOL", "0.24"))

# 녹음 구간: (시작, 끝, 장면 클립, 클립 시작초, 큰 자막 키, 카드 키, 자막 줄들[(녹음 기준 시작, 문장)])
SEGMENTS = [
    (3.40, 5.00, "s1_plane.mp4", 2.0, "c1", None, [(3.40, "일본 여행 준비 중이세요?")]),
    (5.28, 10.33, "s2_tokyo.mp4", 4.0, "c2", "k2", [(5.28, "12월 3일 기준, 100엔은 약 825원."), (8.40, "최근 90일 중에 낮은 편이에요.")]),
    (10.99, 14.16, "s3_konbini.mp4", 2.0, "c3", None, [(10.99, "편의점에서 천 엔 쓰면, 8천 원 조금 넘는 돈이죠.")]),
    (14.80, 17.37, "s4_ramen.mp4", 0.5, "c4", "k4", [(14.80, "물가는 한국보다 12% 정도 비싸고요.")]),
    (18.06, 22.10, "s5_shopping.mp4", 1.0, "c5", "k5", [(18.06, "직구는 2만 3천8백 엔을 넘으면"), (20.10, "세금이 붙으니까 조심하세요.")]),
    (22.77, 25.75, None, 0, None, None, [(22.77, "떠나기 전에, 플랩에프엑스에서 한 번 확인해 보세요.")]),
]

def blank(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def banner():
    im = blank(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 400], fill=BLUE + (255,))
    d.text((W // 2, 225), "일본 여행 준비 중이라면", font=font(FB, 78), fill=WHITE, anchor="mm")
    d.text((W // 2, 325), "flapfx", font=font(MONO, 44, 1), fill=LIME, anchor="mm")
    return im

def caption(lines, size=104, y0=860):
    im = blank(); d = ImageDraw.Draw(im); f = font(FB, size)
    for i, parts in enumerate(lines):
        total = sum(d.textlength(t, font=f) for t, _ in parts); x = (W - total) / 2; y = y0 + i * int(size * 1.25)
        for t, c in parts:
            d.text((x, y), t, font=f, fill=c, anchor="lm", stroke_width=10, stroke_fill=BLACK); x += d.textlength(t, font=f)
    return im

def card(num, title, sub, foot, y=1170):
    im = blank(); d = ImageDraw.Draw(im); x0, x1, h = 70, W - 160, 230
    d.rounded_rectangle([x0 + 8, y + 10, x1 + 8, y + h + 10], 34, fill=(0, 0, 0, 90))
    d.rounded_rectangle([x0, y, x1, y + h], 34, fill=WHITE + (255,))
    d.ellipse([x0 + 34, y + 60, x0 + 134, y + 160], fill=LIME + (255,))
    d.text((x0 + 84, y + 110), str(num), font=font(MONO, 56, 1), fill=INK, anchor="mm")
    d.text((x0 + 170, y + 82), title, font=font(FX, 52), fill=INK, anchor="lm")
    d.text((x0 + 170, y + 150), sub, font=font(FM, 38), fill=(80, 88, 110), anchor="lm")
    d.text((x1 - 34, y + h - 34), "flapfx.com", font=font(MONO, 28, 1), fill=BLUE, anchor="rs")
    d.text(((x0 + x1) // 2, y + h + 58), foot, font=font(FM, 30), fill=WHITE, anchor="mm", stroke_width=4, stroke_fill=BLACK)
    return im

def subtitle(text):
    im = blank(); d = ImageDraw.Draw(im); f = font(FX, 46)
    w = d.textlength(text, font=f); pad = 28
    x0 = (W - w) / 2 - pad; x1 = (W + w) / 2 + pad
    d.rounded_rectangle([x0, 560, x1, 650], 24, fill=(0, 0, 0, 170))
    d.text((W // 2, 605), text, font=f, fill=WHITE, anchor="mm")
    return im

def ending():
    im = Image.new("RGBA", (W, H), BLUE + (255,)); d = ImageDraw.Draw(im)
    d.text((W // 2, 820), "떠나기 전에", font=font(FB, 110), fill=WHITE, anchor="mm")
    d.text((W // 2, 970), "한 번 확인", font=font(FB, 110), fill=WHITE, anchor="mm")
    d.rounded_rectangle([140, 1110, W - 140, 1300], 40, fill=WHITE)
    d.text((W // 2, 1205), "flapfx.com", font=font(MONO, 92, 1), fill=BLUE, anchor="mm")
    d.rounded_rectangle([250, 1360, W - 250, 1450], 45, fill=LIME)
    d.text((W // 2, 1405), "환율 · 여행 물가 · 직구 계산", font=font(FX, 40), fill=INK, anchor="mm")
    d.text((W // 2, 1510), "12월 3일 기준 · 예측이 아니라 지난 90일과 비교한 위치입니다", font=font(FM, 30), fill=WHITE, anchor="mm")
    return im

W_, L_ = WHITE, LIME
imgs = {"banner": banner(), "end": ending(),
        "c1": caption([[("일본 간다!", W_)]], 150),
        "c2": caption([[("100엔 = ", W_), ("824.84원", L_)]]),
        "k2": card(1, "엔화 환율", "최근 90일 중 낮은 쪽", "12월 3일 기준 · 한국수출입은행 매매기준율 · 예측 아님"),
        "c3": caption([[("편의점 1,000엔", W_)], [("= ", W_), ("8,248원", L_)]]),
        "c4": caption([[("하루 예산은?", W_)]], 140),
        "k4": card(2, "일본 여행 물가", "한국보다 12% 높음", "세계은행 2025년 물가 수준 기준"),
        "c5": caption([[("직구 면세는", W_)], [("약 23,800엔", L_), ("까지", W_)]]),
        "k5": card(3, "직구 계산기", "150달러 넘으면 전체 과세", "12월 3일 관세청 과세환율 기준")}
subs = []
for seg in SEGMENTS:
    for _, text in seg[6]:
        k = f"sub{len(subs)}"; imgs[k] = subtitle(text); subs.append(k)
for k, im in imgs.items(): im.save(os.path.join(WORK, f"{k}.png"))

# 타임라인 계산
t = 0.0; scenes = []; voice_parts = []; overlays = []; si = 0
for i, (a, b, clip, cs, cap, crd, lines) in enumerate(SEGMENTS):
    dur = (b - a) + GAP + (LEAD if i == 0 else 0) + (TAIL if i == len(SEGMENTS) - 1 else 0)
    vstart = t + (LEAD if i == 0 else 0)            # 이 문장 목소리가 영상에서 시작하는 시각
    voice_parts.append((a, b, vstart))
    if cap: overlays.append((cap, t + 0.1, t + dur))
    if crd: overlays.append((crd, t + 0.4, t + dur))
    for j, (ls, _) in enumerate(lines):
        st = vstart + (ls - a); en = vstart + ((lines[j + 1][0] - a) if j + 1 < len(lines) else (b - a) + 0.25)
        overlays.append((subs[si], st, en)); si += 1
    scenes.append((clip, cs, dur, t)); t += dur
TOTAL = round(t, 2)
overlays.insert(0, ("banner", 0, scenes[-1][3]))

inputs, fl = [], []
for i, (clip, cs, dur, _) in enumerate(scenes):
    if clip:
        inputs += ["-ss", str(cs), "-t", f"{dur:.3f}", "-i", os.path.join(CLIPS, clip)]
        fl.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,eq=brightness=-0.04:saturation=1.1,trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]")
    else:
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", os.path.join(WORK, "end.png")]
        fl.append(f"[{i}:v]fps=30,format=yuv420p,setsar=1,trim=duration={dur:.3f},setpts=PTS-STARTPTS[v{i}]")
n = len(scenes)
fl.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[base]")
cur = "base"
for j, (name, st, en) in enumerate(overlays):
    idx = n + j
    inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", os.path.join(WORK, f"{name}.png")]
    fl.append(f"[{idx}:v]format=rgba,fade=in:st={st:.3f}:d=0.15:alpha=1[o{j}]")
    fl.append(f"[{cur}][o{j}]overlay=0:0:enable='between(t,{st:.3f},{en:.3f})'[b{j}]"); cur = f"b{j}"
vi = n + len(overlays); mi = vi + 1
inputs += ["-i", VOICE, "-i", MUSIC]
parts = []
for k, (a, b, vs) in enumerate(voice_parts):
    fl.append(f"[{vi}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.05:.3f}:d=0.05,adelay={int(vs * 1000)}|{int(vs * 1000)}[p{k}]")
    parts.append(f"[p{k}]")
fl.append("".join(parts) + f"amix=inputs={len(parts)}:normalize=0,{VOICE_CHAIN},loudnorm=I=-15:TP=-1.5:LRA=7,apad,atrim=0:{TOTAL},asplit=2[voice][sc]")
fl.append(f"[{mi}:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume={MUSIC_VOL},afade=t=out:st={TOTAL - 1.5:.3f}:d=1.5[mus]")
fl.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[duck]")
fl.append("[voice][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]")
out = os.path.join(WORK, "reel-voice.mp4")
cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fl), "-map", f"[{cur}]", "-map", "[aout]",
       "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M",
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{TOTAL}", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("저장:", out, "길이", TOTAL)
