#!/usr/bin/env python3
"""CASE FILE 036 Short Short 1080x1920 cut from video_raw.mp4 + sd/mix.wav (vertical.window layout)."""
import json, subprocess, os, re, importlib.util, sys
CFG = json.load(open(sys.argv[1])); OUT = CFG["out"]
EP = os.path.dirname(os.path.abspath(__file__)); os.chdir(EP)
sys.path.insert(0, os.path.join(EP, "..", "..", "tools", "cinema")); from vertical import window, BG
tm = json.load(open("timing.json")); st, vd, SEGS = tm["starts"], tm["vdur"], tm["segs"]
spec = importlib.util.spec_from_file_location("e", "episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
def disp(t):
    for a, b in E.DISPLAY: t = t.replace(a, b)
    return t
ids = [l[2]["id"] for l in E.LINES]
S = lambda k: st[ids.index(k)]; D = lambda k: vd[ids.index(k)]
def first_sentence_end(k):  # time (s, absolute) of the first pause inside line k's audio
    i = ids.index(k) + 1
    out = subprocess.run(["ffmpeg", "-nostdin", "-i", f"vo/l_{i:02d}.wav", "-af", "silencedetect=n=-38dB:d=0.18", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = re.findall(r"silence_start: ([0-9.]+)", out)
    return S(k) + float(m[0]) if m else None
segs = []
for it in CFG["segs"]:
    k = it["id"]; a_ = S(k) + it.get("a", -0.05); b_ = (S(k) + it["end"]) if "end" in it else S(k) + D(k) + 0.2
    segs.append((a_, b_, "win"))
n = len(segs); XF = 0.12
PADS = CFG["pads"]
fc = []
for k, (a, b, m) in enumerate(segs):
    fc.append((f"[{2*k}:v]tpad=stop_mode=clone:stop_duration={PADS[k]},setpts=PTS-STARTPTS[s{k}];" if k == n-1 and PADS[k] > 0 else f"[{2*k}:v]setpts=PTS-STARTPTS[s{k}];") + window(f"[s{k}]", f"[v{k}]", b - a + PADS[k], tag=f"w{k}"))
    fc.append(f"[{2*k+1}:a]asetpts=PTS-STARTPTS,apad=pad_dur={PADS[k]}[a{k}]" if PADS[k] else f"[{2*k+1}:a]asetpts=PTS-STARTPTS[a{k}]")
fc.append("".join(f"[v{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[vs]")
prev = "[a0]"
for k in range(1, n):
    fc.append(f"{prev}[a{k}]acrossfade=d={XF}:c1=tri:c2=tri[ax{k}]"); prev = f"[ax{k}]"
parts = [b - a + p for (a, b, _), p in zip(segs, PADS)]; total = sum(parts) - XF * (n - 1)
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
Style: Cap,Oswald Medium,80,&H00F2F2F2,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0.6,0,1,6,2,2,60,60,170,1
Style: Num,Anton,170,&H004D7AFF,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0,0,1,10,3,8,40,40,40,1
Style: Sub,Oswald,50,&H0035B1F2,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,3,0,1,5,2,8,40,40,265,1
Style: Lab,IBM Plex Mono SemiBold,30,&H00F2F2F2,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,2,0,3,6,0,8,40,40,1500,1
Style: End,Oswald,84,&H00FFFFFF,&H00FFFFFF,&H00000000,&H78000000,1,0,0,0,100,100,1,0,1,8,2,2,60,60,150,1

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
for it, (sa, sb, _) in zip(CFG["segs"], segs):
    k = it["id"]; txt = it.get("text") or disp(E.LINES[ids.index(k)][0])
    cs = chunks(txt); tot = sum(len(c) for c in cs); a = sa + 0.05; span = (sb - 0.2 - a) if "end" not in it else (sb - a)
    for c in cs:
        b = a + span * len(c) / tot; ra, rb = remap(a + 0.01), remap(b - 0.01)
        if ra is not None and rb is not None and ra < total - 3.0: rb = min(rb, total - 3.05); ev.append(f"Dialogue: 0,{ts(ra)},{ts(rb)},Cap,,0,0,0,,{c}")
        a = b
endt = total - 3.0
endt = total - 3.0
for sg in SEGS:
    if sg["src"].startswith("g:"): continue
    a, b = sg["t"], sg["t"] + sg["d"]
    ra, rb = remap(max(a, 0.0) + 0.01), remap(b - 0.01)
    if ra is None or rb is None or rb - ra < 0.3: continue
    o = sg.get("opts", {}).get("src", "")
    if sg["src"][0].isdigit(): lab = CFG["file_label"]
    elif " VIA " in o: lab = "SOURCE: " + o.split(" VIA ")[-1]
    else: lab = o[:52] or "SOURCE: NEWS COVERAGE"
    ev.append(f"Dialogue: 1,{ts(ra)},{ts(min(rb, endt))},Lab,,0,0,0,,{lab}")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Num,,0,0,0,,{CFG['num']}")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Sub,,0,0,0,,{CFG['sub']}")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},Num,,0,0,0,,{CFG['endname']}")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},End,,0,0,0,,Full story on the channel.")
open(OUT+".ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
fc.append(f"[vs]ass={OUT}.ass:fontsdir=/root/.fonts[vo]")
fc.append(f"anoisesrc=d={total+1:.2f}:c=brown:a=0.006:r=48000,aformat=channel_layouts=stereo[nz];{prev}[nz]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={total-1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
INP = []
for j, (a, b, _) in enumerate(segs): INP += ["-ss", f"{a:.3f}", "-t", f"{b-a+(0 if j == n-1 else PADS[j]):.3f}", "-i", "video_raw.mp4", "-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", "short_bed.wav"]
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + INP + ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
  "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", OUT+".mp4"], check=True)
print(OUT, round(total, 1))
