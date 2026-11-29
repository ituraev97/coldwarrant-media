#!/usr/bin/env python3
"""Trailer Short (1080x1920, ~34 s) from the finished edit: lines c1-c3 + c5, number on screen from 0.2 s, cliffhanger + 'Full story on the channel.'"""
import json, subprocess, importlib.util, re, os
EP = os.path.dirname(os.path.abspath(__file__)); os.chdir(EP)
T = json.load(open("timing.json")); st, vd = T["starts"], T["vdur"]
spec = importlib.util.spec_from_file_location("e", "episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
ids = [o["id"] for _, _, o in E.LINES]
def disp(t):
    for a, b in E.DISPLAY: t = t.replace(a, b)
    return t
keep = ["c1", "c2", "c3", "c5"]
# segments: from first kept line start-0.3 .. line end+0.25
segs = []
for k in keep:
    i = ids.index(k); a = max(0, st[i] - (0.12 if k != "c1" else 0.05)); b = st[i] + vd[i] + (0.25 if k != "c5" else 0.1)
    if segs and abs(segs[-1][1] - a) < 0.8: segs[-1][1] = b
    else: segs.append([a, b])
print(segs)
fc, vlabels, alabels = [], [], []
for n, (a, b) in enumerate(segs):
    fc.append(f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30[v{n}]"); vlabels.append(f"[v{n}]")
    fc.append(f"[1:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{n}]"); alabels.append(f"[a{n}]")
n = len(segs)
fc.append("".join(vlabels) + f"concat=n={n}:v=1:a=0[vc]")
if n > 1:
    prev = "[a0]"
    for k in range(1, n):
        fc.append(f"{prev}[a{k}]acrossfade=d=0.12:c1=tri:c2=tri[ax{k}]"); prev = f"[ax{k}]"
    afin = prev
else: afin = "[a0]"
fc.append("[vc]split[fa][fb];[fa]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-0.3:saturation=0.8[bg];"
          "[fb]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2-80,setsar=1[vs]")
# durations of each part -> remap times
dur_parts = [b - a for a, b in segs]; total = sum(dur_parts) - 0.12 * (n - 1)
def remap(t):  # source time -> short time
    acc = 0.0
    for (a, b), d in zip(segs, dur_parts):
        if a - 0.01 <= t <= b + 0.01: return acc + (t - a)
        acc += d - 0.12
    return None
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def chunks(text, maxw=4):
    out = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        w = s.split()
        for i in range(0, len(w), maxw): out.append(" ".join(w[i:i + maxw]))
    return out
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Oswald Medium,84,&H00F2F2F2,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0.6,0,1,6,2,2,60,60,520,1
Style: Num,Anton,230,&H003C3CE8,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,10,3,8,40,40,150,1
Style: Sub,Oswald,56,&H0000C4FF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,3,0,1,5,2,8,40,40,420,1
Style: End,Oswald,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,1,0,1,8,2,2,60,60,240,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
for k in keep:
    i = ids.index(k); txt = disp(E.LINES[i][0]); cs = chunks(txt); tot = sum(len(c) for c in cs); a = st[i]
    for c in cs:
        b = a + vd[i] * len(c) / tot; ra, rb = remap(a + 0.01), remap(b - 0.01)
        if ra is not None and rb is not None: ev.append(f"Dialogue: 0,{ts(ra)},{ts(rb)},Cap,,0,0,0,,{c}")
        a = b
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(total - 3.0)},Num,,0,0,0,,LIFE + 10")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(total - 3.0)},Sub,,0,0,0,,YEARS · BANDIDOS NATIONAL PRESIDENT")
ev.append(f"Dialogue: 1,{ts(total - 3.0)},{ts(total)},Num,,0,0,0,,LIFE + 10")
ev.append(f"Dialogue: 1,{ts(total - 3.0)},{ts(total)},End,,0,0,0,,Full story on the channel.")
open("short.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
fc.append(f"[vs]ass=short.ass:fontsdir=/root/.fonts[vo]")
fc.append(f"{afin}afade=t=out:st={total-1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", "sd/mix.wav", "-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "short.mp4"], check=True)
print("short", round(total, 1))
