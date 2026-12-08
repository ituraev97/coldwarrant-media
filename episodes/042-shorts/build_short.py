#!/usr/bin/env python3
"""040 standalone Short builder. usage: build_short.py A|B   (needs vo/A/l_NN.wav from the TTS relay, clips in $CLIPS)"""
import json, os, re, subprocess, sys, shutil
import numpy as np, soundfile as sf
sys.path.insert(0, "/home/claude/coldwarrant-media/tools/cinema"); from vertical import window, full
K = sys.argv[1]; EP = os.path.dirname(os.path.abspath(__file__)); os.chdir(EP)
CLIPS = os.environ.get("CLIPS", "/home/claude/work/s42/clips"); VO = os.environ.get("VO", f"/home/claude/work/s42/vo/{K}")
sys.path.insert(0, EP); from scripts import A, B
LINES = {"A": A, "B": B}[K]
CFG = json.load(open(f"short{K}.json"))
SR = 48000
# ---- voice track
gaps = CFG["gaps"]; pieces = []; starts = []; durs = []; t = 0.0
for i, (txt, tone) in enumerate(LINES):
    w, sr = sf.read(f"{VO}/l_{i:02d}.wav"); assert sr == SR
    if w.ndim > 1: w = w.mean(1)
    import subprocess as _sp; sf.write("/tmp/_w.wav", w, SR); _sp.run(["ffmpeg","-nostdin","-v","error","-y","-i","/tmp/_w.wav","-filter:a","atempo=1.10","/tmp/_w2.wav"],check=True); w, _ = sf.read("/tmp/_w2.wav")
    # trim silence edges
    idx = np.where(np.abs(w) > 0.01)[0]; w = w[max(0, idx[0] - 200): idx[-1] + 400] if len(idx) else w
    starts.append(t); durs.append(len(w) / SR); pieces.append(w); t += len(w) / SR
    g = max(0.68, gaps[i] if i < len(gaps) else 0.35)
    pieces.append(np.zeros(int(g * SR))); t += g
voice = np.concatenate(pieces); TAIL = 0.8
total = len(voice) / SR + TAIL
voice = np.concatenate([voice, np.zeros(int(TAIL * SR))])
os.makedirs(f"sd{K}", exist_ok=True); sf.write(f"sd{K}/voice.wav", voice, SR)
ev = [{"t": 0.0, "type": "open"}] + [{"t": round(x, 2), "type": y, **({"strength": 1} if y == "reveal" else {})} for x, y in
      [(starts[i] + CFG["ev_off"], y) for i, y in CFG["events"].items() if False]]
evs = [{"t": 0.0, "type": "open"}]
for i, y in CFG["events"].items(): evs.append({"t": round(starts[int(i)], 2), "type": y, **({"strength": 1} if y == "reveal" else {})})
json.dump({"duration": round(total, 2), "events": sorted(evs, key=lambda e: e["t"])}, open(f"sd{K}/events.json", "w"))
# ---- shots: per line, evenly divided across the line's slot
slots = [starts[i] if i else 0.0 for i in range(len(LINES))] + [total]
shots = []  # (clip, ss, dur, real)
for i, lst in enumerate(CFG["shots"]):
    a, b = slots[i], slots[i + 1]; n = len(lst); d = (b - a) / n
    for j, (clip, ss, real) in enumerate(lst):
        shots.append((clip, ss, d + (0.0 if True else 0), real, a + j * d))
n = len(shots); fc = []; INP = []
for k, (clip, ss, d, real, t0) in enumerate(shots):
    INP += ["-ss", f"{ss:.2f}", "-t", f"{d + 0.1:.2f}", "-i", f"{CLIPS}/{clip}.mp4"]
    fc.append(full(f"[{k}:v]", f"[v{k}]") if clip.endswith("v") else window(f"[{k}:v]", f"[v{k}]", d, push=0.06, tag=f"w{k}"))
fc.append("".join(f"[v{k}]" for k in range(n)) + f"concat=n={n}:v=1:a=0[vs]")
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Hook,Anton,104,&H00DCE7EC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,6,8,60,60,60,1
Style: Cap,Anton,88,&H00DCE7EC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,5,0,5,60,60,0,1
Style: Brand,Anton,46,&H00DCE7EC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,2,60,60,36,1
Style: CTA,Oswald,54,&H003DA3E8,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,3,0,5,60,60,0,1
Style: Lab,IBM Plex Mono SemiBold,30,&H00F2F2F2,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,2,0,3,6,0,8,40,40,1,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
out = []
hook = CFG["hook"].replace("<br>", r"\N"); hook = re.sub(r"\[(.+?)\]", r"{\\c&H2D21D3&}\1{\\c&HDCE7EC&}", hook)
out.append(f"Dialogue: 2,{ts(0)},{ts(total)},Hook,,0,0,0,,{{\\fad(120,0)}}{hook}")
out.append(f"Dialogue: 2,{ts(0)},{ts(total)},Brand,,0,0,0,,COLD {{\\3c&H2D21D3&\\bord8}}WARRANT")
for i, (txt, tone) in enumerate(LINES):
    if i == len(LINES) - 1: continue  # CTA line is shown as the CTA card
    ws = txt.split(); cs = [" ".join(ws[j:j + 3]) for j in range(0, len(ws), 3)]; tot = sum(len(c) for c in cs); s = starts[i]
    for c in cs:
        e = s + durs[i] * len(c) / tot
        out.append(f"Dialogue: 1,{ts(s)},{ts(e - 0.01)},Cap,,0,0,0,,{{\\an5\\pos(540,1740)}}{c.upper()}"); s = e
out.append(f"Dialogue: 3,{ts(starts[-1] - 0.1)},{ts(total)},CTA,,0,0,0,,{{\\an5\\pos(540,1740)\\fad(200,0)}}{CFG['cta']}")
for (clip, ss, d, real, t0) in shots:
    lab = CFG['real_label'] if real else CFG['file_label']
    if not lab: continue
    out.append(f"Dialogue: 4,{ts(t0)},{ts(t0 + d)},Lab,,0,0,0,,{{\\an9\\pos(1040,400)\\fs30\\bord3\\3c&H000000&}}{lab}")
    if False: pass
for i, (t_, txt) in enumerate(CFG.get("real_labels", [])): pass
open(f"short{K}.ass", "w", encoding="utf-8").write(HEAD + "\n".join(out) + "\n")
fc.append(f"[vs]ass=short{K}.ass:fontsdir=/root/.fonts[vo]")
INP += ["-i", f"sd{K}/mix.wav"]
cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y"] + INP + ["-filter_complex", ";".join(fc), "-map", "[vo]", "-map", f"{n}:a",
  "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", f"short{K}.mp4"]
if "--sound-only" in sys.argv: sys.exit(0)
subprocess.run(cmd, check=True); print(K, round(total, 1), "shots", n)
