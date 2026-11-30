#!/usr/bin/env python3
"""CASE FILE 035 trailer Short 1080x1920 cut from video_raw.mp4 + sd/mix.wav (vertical.window layout)."""
import json, subprocess, os, re, importlib.util, sys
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
cut59 = first_sentence_end("l59") or (S("l59") + D("l59"))
segs = [(0.0, S("l00") + D("l00") + 0.25, "win"),
        (S("l01") - 0.05, S("l01") + D("l01") + 0.2, "win"),
        (S("l59") - 0.05, cut59 + 0.15, "win")]
n = len(segs); XF = 0.12
PADS = [1.0, 1.0, 0.0]
fc = []
for k, (a, b, m) in enumerate(segs):
    fc.append(f"[{2*k}:v]setpts=PTS-STARTPTS[s{k}];" + window(f"[s{k}]", f"[v{k}]", b - a + PADS[k], tag=f"w{k}"))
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
for k, cutend in [("l00", None), ("l01", None), ("l59", cut59)]:
    txt = disp(E.LINES[ids.index(k)][0])
    if k == "l59":
        w = txt.split(); txt = " ".join(w[:int(len(w) * 0.45)]); 
        txt = txt.rsplit(".", 1)[0] + "." if "." in txt else txt
    cs = chunks(txt); tot = sum(len(c) for c in cs); a = S(k); span = (cutend - S(k)) if cutend else D(k)
    for c in cs:
        b = a + span * len(c) / tot; ra, rb = remap(a + 0.01), remap(b - 0.01)
        if ra is not None and rb is not None and ra < total - 3.0: rb = min(rb, total - 3.05); ev.append(f"Dialogue: 0,{ts(ra)},{ts(rb)},Cap,,0,0,0,,{c}")
        a = b
endt = total - 3.0
# source labels per footage shot
for sg in SEGS:
    if sg["src"].startswith("g:"): continue
    a, b = sg["t"], sg["t"] + sg["d"]
    ra, rb = remap(max(a, 0.0) + 0.01), remap(b - 0.01)
    if ra is None or rb is None or rb - ra < 0.3: continue
    lab = "FILE FOOTAGE · U.S. HELICOPTERS · NOT THIS RAID" if sg["src"][0].isdigit() else "SOURCE: MEXICAN DEFENSE SECRETARIAT"
    ev.append(f"Dialogue: 1,{ts(ra)},{ts(min(rb, endt))},Lab,,0,0,0,,{lab}")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Num,,0,0,0,,4 TIMES")
ev.append(f"Dialogue: 1,{ts(0.2)},{ts(endt)},Sub,,0,0,0,,DETAINED, THEN FREED")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},Num,,0,0,0,,CHAPO ISIDRO")
ev.append(f"Dialogue: 1,{ts(endt)},{ts(total)},End,,0,0,0,,Full story on the channel.")
open("short.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
fc.append(f"[vs]ass=short.ass:fontsdir=/root/.fonts[vo]")
fc.append(f"anoisesrc=d={total+1:.2f}:c=brown:a=0.006:r=48000,aformat=channel_layouts=stereo[nz];{prev}[nz]amix=inputs=2:duration=first:normalize=0,afade=t=out:st={total-1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5:LRA=11[ao]")
INP = []
for a, b, _ in segs: INP += ["-ss", f"{a:.3f}", "-t", f"{b-a+PADS[segs.index((a,b,_))]:.3f}", "-i", "video_raw.mp4", "-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", "short_bed.wav"]
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + INP + ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", "[ao]",
  "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "short.mp4"], check=True)
print("short", round(total, 1))
