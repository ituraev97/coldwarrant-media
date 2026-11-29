#!/usr/bin/env python3
"""CASE FILE 034 trailer Short, 1080x1920, from video_raw.mp4 + sd/mix.wav. Footage segments: square crop around the 1.5x picture; card segment: full width over blurred bg."""
import json, subprocess, os, re, importlib.util, sys
EP = os.path.dirname(os.path.abspath(__file__)); os.chdir(EP); sys.path.insert(0, EP)
from lines_c import T
ids = [x[0] for x in T]; tm = json.load(open("timing.json")); st, vd = tm["starts"], tm["vdur"]
spec = importlib.util.spec_from_file_location("e", "episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
def disp(t):
    for a, b in E.DISPLAY: t = t.replace(a, b)
    return t
S = lambda k: st[ids.index(k)]; D = lambda k: vd[ids.index(k)]
segs = [  # (a, b, mode)
 (0.0, S("c1") + D("c1") + 0.3, "sq"),
 (S("c2") - 0.1, S("c3") + D("c3") + 0.25, "sq"),
 (S("c6") - 0.1, S("c7") + D("c7") + 0.25, "full"),
 (S("c8") - 0.1, S("c8") + 3.95, "sq"),
]
n = len(segs); XF = 0.12
fc = []
for k, (a, b, m) in enumerate(segs):
    base = f"[0:v]trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,fps=30,split[x{k}][y{k}];[x{k}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:3,eq=brightness=-0.3:saturation=0.8[bg{k}];"
    if m == "sq": base += f"[y{k}]crop=1080:1080:420:0[fg{k}];"
    else: base += f"[y{k}]scale=1080:-2:flags=lanczos[fg{k}];"
    base += f"[bg{k}][fg{k}]overlay=0:(H-h)/2-80,setsar=1[v{k}]"
    fc.append(base); fc.append(f"[1:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[a{k}]")
fc.append("".join(f"[v{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[vs]")
prev = "[a0]"
for k in range(1, n):
    fc.append(f"{prev}[a{k}]acrossfade=d={XF}:c1=tri:c2=tri[ax{k}]"); prev = f"[ax{k}]"
parts = [b - a for a, b, _ in segs]; total = sum(parts) - XF * (n - 1)
def remap(t):
    acc = 0.0
    for (a, b, _), d in zip(segs, parts):
        if a - 0.01 <= t <= b + 0.01: return acc + (t - a)
        acc += d - XF
    return None
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Oswald Medium,84,&H00F2F2F2,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0.6,0,1,6,2,2,60,60,520,1
Style: Num,Anton,170,&H004D7AFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,10,3,8,40,40,200,1
Style: Sub,Oswald,52,&H0034B1F2,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,3,0,1,5,2,8,40,40,430,1
Style: Lab,IBM Plex Mono SemiBold,30,&H00F2F2F2,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,2,0,3,6,0,8,40,40,1500,1
Style: End,Oswald,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,1,0,1,8,2,2,60,60,240,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
def chunks(text, maxw=4):
    out = []
    for s in re.split(r"(?<=[.!?])\s+", text):
        w = s.split()
        for i in range(0, len(w), maxw): out.append(" ".join(w[i:i + maxw]))
    return out
ev = []
sentence1 = "So who is this man, and how does anyone end up holding that job?"
for k in ["c1", "c2", "c3", "c6", "c7", "c8"]:
    txt = disp(E.LINES[ids.index(k)][0]) if k != "c8" else sentence1
    cs = chunks(txt); tot = sum(len(c) for c in cs); a = S(k); span = D(k) if k != "c8" else 3.85
    for c in cs:
        b = a + span * len(c) / tot; ra, rb = remap(a + 0.01), remap(b - 0.01)
        if ra is not None and rb is not None: ev.append(f"Dialogue: 0,{ts(ra)},{ts(rb)},Cap,,0,0,0,,{c}")
        a = b
endt = total - 3.0
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Num,,0,0,0,,120 MONTHS")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Sub,,0,0,0,,NUESTRA FAMILIA · \"JUSTICE DEPARTMENT\"")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(total - 3.2)},Lab,,0,0,0,,FILE FOOTAGE · CALIF. STATE ARCHIVES")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},Num,,0,0,0,,120 MONTHS")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},End,,0,0,0,,Full story on the channel.")
open("short.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
fc.append(f"[vs]ass=short.ass:fontsdir=/root/.fonts[vo]")
fc.append(f"{prev}afade=t=out:st={total-1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", "video_raw.mp4", "-i", "sd/mix.wav", "-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
  "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "short.mp4"], check=True)
print("short", round(total, 1))
