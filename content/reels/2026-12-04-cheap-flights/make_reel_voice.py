#!/usr/bin/env python3
"""해설(운영자 목소리) 버전: insta의 make_reel.py 장면 · 오버레이를 그대로 쓰고, 녹음 문장에 맞춰 장면 길이를 정한다.

    python3 make_reel_voice.py <clips_dir> <voice.m4a> <music.mp3> <work_dir>
문장 구간(초)은 녹음 파일의 무음 구간 분석(ffmpeg silencedetect)으로 정했다. 녹음이 바뀌면 SEG를 다시 맞춘다.
"""
import os, subprocess, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "make_reel.py"), encoding="utf-8").read()
exec(src.split('if sys.argv[1] == "preview":')[0])  # SCENES, overlay(), F, W, H, BLUE, LIME, WHITE, BLACK, CX 재사용

CLIPS, VOICE, MUSIC, WORK = sys.argv[1:5]
os.makedirs(WORK, exist_ok=True)
GAP, LEAD, TAIL = 0.35, 0.25, 1.0
VOICE_LUFS = float(os.environ.get("VOICE_LUFS", "-19"))  # 목소리 크기 목표(LUFS). -15는 사용자 피드백상 너무 큼
VOICE_CHAIN = "highpass=f=100,equalizer=f=250:t=q:w=1.2:g=-4,equalizer=f=3500:t=q:w=1.0:g=3,equalizer=f=10000:t=q:w=0.8:g=2,afftdn=nf=-50,acompressor=threshold=0.12:ratio=3:attack=8:release=120:makeup=2,deesser=i=0.4"

# 장면별 녹음 구간 [(시작, 끝, 자막)], 2026-12-04 15:39 녹음
SEG = {
    "s1": [(1.80, 5.92, "방콕 가는 비행기표, 날짜만 바꿔도 26만 원이나 차이 나요.")],
    "s2": [(6.80, 12.73, "12월 4일 기준으로, 8일 출발은 43만 원, 27일 출발은 69만 원이었어요.")],
    "s3": [(13.84, 15.85, "떠나는 요일만 바꿔도 달라져요."), (16.44, 19.94, "방콕이랑 다낭은 화요일 출발이 평균 가장 저렴했어요.")],
    "s4": [(20.82, 25.79, "5월이 저렴하다는 말도 있지만, 올해 5월은 항공료 지수가 가장 높았어요.")],
    "s5": [(26.68, 29.71, "그러니까 날짜 정하기 전에, 가격부터 비교해 보세요.")],
    "end": [(30.21, 33.52, "동남아 출발일 달력은 프로필 링크에서 확인할 수 있어요.")],
}

SHIFT = 0  # make_reel.py 가 이미 화면 중앙 x=540 기준이므로 추가 이동 없음

def centered(sc):
    img = overlay(sc)
    canvas = Image.new("RGBA", (W, H), (BLUE + (255,)) if sc[0] == "end" else (0, 0, 0, 0))
    canvas.alpha_composite(img.crop((0, 0, W - SHIFT, H)), (SHIFT, 0))
    return canvas

def subtitle(text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = F("ExtraBold", 40)
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) > 800 and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur)
    h = 30 + 54 * len(lines)
    wmax = max(d.textlength(l, font=f) for l in lines)
    d.rounded_rectangle([540 - wmax / 2 - 26, 400, 540 + wmax / 2 + 26, 400 + h], 22, fill=(0, 0, 0, 175))
    for i, l in enumerate(lines):
        d.text((540, 400 + 15 + 27 + 54 * i), l, font=f, fill=WHITE, anchor="mm")
    return im

# 타임라인
t, plan, voice_parts, subs = 0.0, [], [], []
for i, sc in enumerate(SCENES):
    parts = SEG[sc[0]]
    start = t + (LEAD if i == 0 else 0); vt = start
    for j, (a, b, txt) in enumerate(parts):
        voice_parts.append((a, b, vt))
        nxt = vt + (b - a) + (GAP if j + 1 < len(parts) else 0)
        subs.append((txt, vt, vt + (b - a) + 0.2))
        vt = nxt
    dur = (vt - t) + GAP + (TAIL if i == len(SCENES) - 1 else 0)
    plan.append((sc, t, dur)); t += dur
TOTAL = round(t, 2)

inputs, fl = [], []
for i, (sc, st, dur) in enumerate(plan):
    png = os.path.join(WORK, f"{sc[0]}.png"); centered(sc).save(png)
    if sc[1]:
        inputs += ["-ss", str(sc[2]), "-t", f"{dur:.3f}", "-i", os.path.join(CLIPS, sc[1])]
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", png]
        a, o = len(inputs) // 2 - 2, len(inputs) // 2 - 1
    else:
        inputs += ["-loop", "1", "-t", f"{dur:.3f}", "-i", png]
        a = o = None
    plan[i] = (sc, st, dur, a, o)
# 입력 번호를 다시 계산(각 -i 마다 하나)
idx = 0; vids = []
for sc, st, dur, _, _ in plan:
    if sc[1]:
        vids.append(f"[{idx}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,setsar=1,eq=brightness=-0.06,trim=duration={dur:.3f},setpts=PTS-STARTPTS[b{idx}];[b{idx}][{idx + 1}:v]overlay=0:0:shortest=1,format=yuv420p")
        idx += 2
    else:
        vids.append(f"[{idx}:v]fps=30,format=yuv420p,setsar=1,trim=duration={dur:.3f},setpts=PTS-STARTPTS")
        idx += 1
for k, v in enumerate(vids): fl.append(f"{v}[v{k}]")
fl.append("".join(f"[v{k}]" for k in range(len(vids))) + f"concat=n={len(vids)}:v=1:a=0[base]")
cur = "base"
for k, (txt, st, en) in enumerate(subs):
    p = os.path.join(WORK, f"sub{k}.png"); subtitle(txt).save(p)
    inputs += ["-loop", "1", "-t", f"{TOTAL}", "-i", p]
    fl.append(f"[{idx}:v]format=rgba,fade=in:st={st:.3f}:d=0.12:alpha=1[s{k}]")
    fl.append(f"[{cur}][s{k}]overlay=0:0:enable='between(t,{st:.3f},{en:.3f})'[c{k}]"); cur = f"c{k}"; idx += 1
vi, mi = idx, idx + 1
inputs += ["-i", VOICE, "-i", MUSIC]
pp = []
for k, (a, b, vs) in enumerate(voice_parts):
    fl.append(f"[{vi}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st={b - a - 0.05:.3f}:d=0.05,adelay={int(vs * 1000)}|{int(vs * 1000)}[p{k}]"); pp.append(f"[p{k}]")
fl.append("".join(pp) + f"amix=inputs={len(pp)}:normalize=0,{VOICE_CHAIN},loudnorm=I={VOICE_LUFS}:TP=-2:LRA=7,apad,atrim=0:{TOTAL},asplit=2[voice][sc]")
fl.append(f"[{mi}:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,volume=0.24,afade=t=out:st={TOTAL - 1.5:.3f}:d=1.5[mus]")
fl.append("[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[duck]")
fl.append("[voice][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[aout]")
out = os.path.join(WORK, "reel-voice.mp4")
subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fl), "-map", f"[{cur}]", "-map", "[aout]",
                "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30", "-b:v", "8M", "-maxrate", "10M", "-bufsize", "16M",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{TOTAL}", "-movflags", "+faststart", out], check=True)
print("저장:", out, "길이", TOTAL)
