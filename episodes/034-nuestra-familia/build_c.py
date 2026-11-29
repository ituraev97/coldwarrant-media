#!/usr/bin/env python3
"""CASE FILE 034 assembler (own build: moving graphics, no per-line loudnorm, cinema-kit sound handoff).
usage: build_b.py <ep_dir> <gfx_dir> <clips_dir> [<clips_dir2> ...]   -> <ep>/video_raw.mp4, narration.wav, subs.ass, events.json, timing.json
episode.py: LINES [(text, shots, opts)], DISPLAY, META.  Shots:
  ("<clip id/name>", ss, {lab:1, src:"SOURCE: ...", cap:"top", crop:"w:h:x:y", fit:1})
  ("g:<scene key>", 0, {z:1.12, fx:.5, fy:.4, z0:1, fx0:.5, fy0:.5})     # eased push after the 1.2 s intro
  ("img:<key>", 0, {z:1.25, fx:.5, fy:.45, z0:1.0, fx0:.5, fy0:.5, lab:1, src:"..."})
"""
import json, os, subprocess, sys, re, glob, importlib.util, math
import numpy as np, soundfile as sf, cv2
EP = os.path.abspath(sys.argv[1]); GFX = os.path.abspath(sys.argv[2]); CLIPDIRS = [os.path.abspath(x) for x in sys.argv[3:]]
spec = importlib.util.spec_from_file_location("episode", os.path.join(EP, "episode.py")); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
LINES, DISPLAY, META = E.LINES, E.DISPLAY, E.META
IMGS = META.get("imgs", {})
W, H, FPS = 1920, 1080, 30
os.chdir(EP); os.makedirs("seg", exist_ok=True)
SR = 48000
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]).decode())
def clip_path(name):
    for d in CLIPDIRS:
        p = f"{d}/{name}.mp4"
        if os.path.exists(p): return p
    raise SystemExit(f"missing clip {name}")

# ---------------- voice: light chain, per-line static gain match, NO loudnorm/compression > 2:1 ----------------
CHAIN = "highpass=f=70,equalizer=f=140:t=q:w=1:g=2,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-22dB:ratio=2:attack=6:release=140"
vd, lv = [], []
for i in range(1, len(LINES) + 1):
    raw, out = f"vo/raw_{i:02d}.wav", f"vo/l_{i:02d}.wav"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(raw):
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-af", CHAIN, "-ar", str(SR), "-ac", "2", out])
    a, _ = sf.read(out, dtype="float32"); m = a.mean(1) if a.ndim > 1 else a
    fr = np.sqrt(np.mean(m[: len(m) // 4800 * 4800].reshape(-1, 4800) ** 2, axis=1)); fr = np.sort(fr)[int(len(fr) * 0.3):]
    lv.append(20 * np.log10(np.sqrt(np.mean(fr ** 2)) + 1e-9)); vd.append(len(a) / SR)
ref = float(np.median(lv))
T0 = 0.35
starts, t = [], T0
for i, (txt, shots, o) in enumerate(LINES):
    starts.append(t); t += vd[i] + max(0.45, o.get("gap", 0.45) * 0.8)
TOTAL = t + 1.5
print("TOTAL", round(TOTAL, 1), "voice", round(sum(vd), 1), flush=True)
N = int(TOTAL * SR) + SR
voice = np.zeros((N, 2), np.float32)
for i, s in enumerate(starts):
    a, _ = sf.read(f"vo/l_{i+1:02d}.wav", dtype="float32")
    g = 10 ** (max(-4, min(4, ref - lv[i])) / 20)
    i0 = int(s * SR); voice[i0:i0 + len(a)] += (a * g)[: N - i0]
pk = np.abs(voice).max(); voice *= 0.7 / max(pk, 1e-9)
sf.write("narration.wav", voice, SR)

# ---------------- segments ----------------
GRADE = "eq=contrast=1.07:saturation=0.86:gamma=0.98,format=yuv420p"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS)]
def ease(p): return 0.5 - 0.5 * math.cos(math.pi * max(0.0, min(1.0, p)))
def writer(out):
    return subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"] + ENC + [out], stdin=subprocess.PIPE)
def warp(img, z, fx, fy):
    h, w = img.shape[:2]; cw = w / z; ch = cw * H / W
    cx = min(max(fx * w, cw / 2), w - cw / 2); cy = min(max(fy * h, ch / 2), h - ch / 2)
    s = W / cw
    M = np.float32([[s, 0, -(cx - cw / 2) * s], [0, s, -(cy - ch / 2) * s]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_AREA if s < 0.5 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

def render(idx, shot, d):
    src, ss, o = shot; out = f"seg/{idx:03d}.mp4"; n = max(1, int(round(d * FPS)))
    if src.startswith("g:"):
        key = src[2:]; gd = f"{GFX}/{key}"
        hi = cv2.imread(f"{gd}/hi.jpg"); intro = sorted(glob.glob(f"{gd}/i*.jpg"))
        z0, fx0, fy0 = o.get("z0", 1.0), o.get("fx0", 0.5), o.get("fy0", 0.5)
        z1, fx1, fy1 = o.get("z", 1.1), o.get("fx", 0.5), o.get("fy", 0.5)
        p = writer(out); ni = len(intro) if o.get("intro", True) else 0
        for k in range(n):
            if k < ni: fr = cv2.imread(intro[k])
            else:
                pp = ease((k - ni) / max(1, n - ni - 1)); fr = warp(hi, z0 + (z1 - z0) * pp, fx0 + (fx1 - fx0) * pp, fy0 + (fy1 - fy0) * pp)
            p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
    elif src.startswith("img:"):
        img = cv2.imread(IMGS[src[4:]]); h, w = img.shape[:2]
        sc = max(3840 / w, 2160 / h)
        if sc != 1: img = cv2.resize(img, (int(w * sc), int(h * sc)), interpolation=cv2.INTER_CUBIC if sc > 1 else cv2.INTER_AREA)
        z0, fx0, fy0 = o.get("z0", 1.0), o.get("fx0", 0.5), o.get("fy0", 0.5); z1, fx1, fy1 = o.get("z", 1.2), o.get("fx", 0.5), o.get("fy", 0.5)
        tmp = f"seg/{idx:03d}_raw.mp4"; p = writer(tmp)
        for k in range(n):
            pp = ease(k / max(1, n - 1)); p.stdin.write(warp(img, z0 + (z1 - z0) * pp, fx0 + (fx1 - fx0) * pp, fy0 + (fy1 - fy0) * pp).tobytes())
        p.stdin.close(); p.wait()
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", tmp, "-vf", GRADE, "-frames:v", str(n), "-an"] + ENC + [out]); os.remove(tmp)
    else:
        clip = clip_path(src); cd = dur(clip)
        if ss + d > cd - 0.3:
            print(f"WARN clip {src} start {ss} + {d:.1f}s > {cd:.1f}s, clamping", flush=True); ss = max(0.0, cd - d - 0.3)
        pre = f"crop={o['crop']}," if o.get("crop") else ""
        vf = f"{pre}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,{GRADE}"
        if o.get("fit"):  # soft/small source: sharp centre at <=1.5x over a dark blurred copy
            vf = (f"{pre}fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.25:saturation=0.7[bg];"
                  f"[b]scale=-2:{o.get('fit_h', 720)}:flags=lanczos[fg];[bg][fg]overlay={ {'c':'(W-w)/2','r':'W-w-110','l':'110'}[o.get('fit_x','c')] }:(H-h)/2,setsar=1,{GRADE}")
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", clip, "-t", f"{d + 0.2:.3f}", "-vf", vf, "-frames:v", str(n), "-an"] + ENC + [out])
    return out, n / FPS

segs, files, acc, idx = [], [], 0.0, 0
for i, (txt, shots, o) in enumerate(LINES):
    assert shots, f"line {i+1} has no shots"
    a = 0.0 if i == 0 else starts[i]; b = starts[i + 1] if i + 1 < len(LINES) else TOTAL
    ws = [sh[2].get("w", 1.0) for sh in shots]; cw = 0.0
    for j, shot in enumerate(shots):
        cw += ws[j]
        d = round((a + (b - a) * cw / sum(ws) - acc) * FPS) / FPS
        if os.path.exists(f"seg/{idx:03d}.mp4") and os.environ.get("REUSE") and abs(dur(f"seg/{idx:03d}.mp4") - d) < 0.05:
            real = d
        else:
            _, real = render(idx, shot, d)
        files.append(f"seg/{idx:03d}.mp4"); segs.append(dict(t=acc, d=real, src=shot[0], ss=shot[1], line=i, opts={k: v for k, v in shot[2].items()})); acc += real; idx += 1
    print(f"line {i+1}/{len(LINES)}", flush=True)
with open("seg/list.txt", "w") as fh:
    for f in files: fh.write(f"file '{os.path.basename(f)}'\n")
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "seg/list.txt", "-c", "copy", "video_raw.mp4"])
json.dump(dict(starts=starts, vdur=vd, total=TOTAL, segs=segs), open("timing.json", "w"), indent=1)

# ---------------- captions + labels (ASS) ----------------
def disp(t):
    for a, b in DISPLAY: t = t.replace(a, b)
    return t
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def chunks(text, maxw=7, maxc=44):
    out = []
    for s in re.split(r"(?<=[.!?:])\s+", text):
        cur = []
        for w in s.split():
            if cur and (len(cur) >= maxw or len(" ".join(cur + [w])) > maxc): out.append(" ".join(cur)); cur = [w]
            else: cur.append(w)
        if cur: out.append(" ".join(cur))
    m = []
    for c in out:
        if m and len(c.split()) <= 2 and len((m[-1] + " " + c).split()) <= maxw + 1: m[-1] += " " + c
        else: m.append(c)
    return m
head = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Oswald Medium,64,&H00F2F2F2,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0.6,0,1,4,1.5,2,160,160,74,1
Style: SubTop,Oswald Medium,64,&H00F2F2F2,&H00FFFFFF,&H00000000,&H78000000,0,0,0,0,100,100,0.6,0,1,4,1.5,8,160,160,118,1
Style: Tag,Oswald,34,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,3,0,1,0,0,7,0,0,0,1
Style: Big,Anton,110,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,4,3,7,0,0,0,1
Style: BigSub,Oswald,44,&H0034B1F2,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,3,2,7,0,0,0,1
Style: KickS,IBM Plex Mono SemiBold,26,&H00B8C4CC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,5,0,1,2,0,7,0,0,0,1
Style: ChapN,Anton,230,&H002E57E4,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,5,5,7,0,0,0,1
Style: ChapT,Oswald,76,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,6,0,1,3,2,7,0,0,0,1
Style: Credit,IBM Plex Mono SemiBold,24,&H00D8D8D8,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,0,0,2,60,60,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []
def add(a, b, st, tx, layer=0): ev.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{tx}")
top_iv = [(s["t"], s["t"] + s["d"]) for s in segs if s["opts"].get("cap") == "top"]
def is_top(t0, t1):
    mid = (t0 + t1) / 2; return any(a <= mid < b for a, b in top_iv)
srt, n = [], 1
def srt_t(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{min(999,int(round((x%1)*1000))):03d}"
for i, (txt, shots, o) in enumerate(LINES):
    cs = chunks(disp(txt)); tot = sum(len(c) for c in cs); a = starts[i]
    for c in cs:
        b = a + vd[i] * len(c) / tot
        add(a, b - 0.02, "SubTop" if is_top(a, b) else "Sub", r"{\fad(50,50)}" + c)
        srt.append(f"{n}\n{srt_t(a)} --> {srt_t(b)}\n{c}\n"); n += 1; a = b
tags = []
for s in segs:
    o = s["opts"]
    if s["src"].startswith("g:"): continue
    lab = o.get("src")
    if lab or o.get("lab"):
        key = (lab or "", bool(o.get("lab")))
        if tags and tags[-1][2] == key and abs(tags[-1][1] - s["t"]) < 0.05: tags[-1][1] = s["t"] + s["d"]
        else: tags.append([s["t"], s["t"] + s["d"], key])
for a0, b0, (lab, isfile) in tags:
    y = 40
    if lab:
        w = int(len(lab) * 17.2 + 40)
        add(a0, b0 - 0.02, "Tag", rf"{{\an7\pos(50,{y})\bord0\shad0\1c&H000000&\1a&H50&\p1}}m 0 0 l {w} 0 l {w} 50 l 0 50{{\p0}}", 4)
        add(a0, b0 - 0.02, "Tag", rf"{{\an7\pos(50,{y})\bord0\shad0\c&H2D21D3&\p1}}m 0 0 l 7 0 l 7 50 l 0 50{{\p0}}", 4)
        add(a0, b0 - 0.02, "Tag", rf"{{\an7\pos(72,{y+6})\fs30\fsp2}}{lab}", 5)
    if isfile:
        add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1870,40)\bord0\shad0\1c&H000000&\1a&H30&\p1}m 0 0 l -330 0 l -330 54 l 0 54{\p0}", 4)
        add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1540,40)\bord0\shad0\c&H2D21D3&\p1}m 0 0 l 8 0 l 8 54 l 0 54{\p0}", 4)
        add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1845,48)\fs32\fsp3}FILE FOOTAGE", 5)

# ---- overlay panels over footage: big text and chapter cards ----
def panel(a0, b0, x, y, w, h, alpha="78"):
    add(a0, b0, "Tag", rf"{{\an7\pos({x},{y})\bord0\shad0\1c&H000000&\1a&H{alpha}&\fad(200,200)\p1}}m 0 0 l {w} 0 l {w} {h} l 0 {h}{{\p0}}", 2)
    add(a0, b0, "Tag", rf"{{\an7\pos({x},{y})\bord0\shad0\1c&H2E57E4&\fad(200,200)\p1}}m 0 0 l 8 0 l 8 {h} l 0 {h}{{\p0}}", 3)
import textwrap
def wrapN(t, n): return "\\N".join(textwrap.wrap(t, n)) if t else ""
nb = 0
for sg in segs:
    o = sg["opts"]
    if o.get("big"):
        kick, big, sub = o["big"]; a0, b0 = sg["t"] + 0.25, sg["t"] + sg["d"] - 0.1
        side = o.get("bs") or ("L" if nb % 2 == 0 else "R"); nb += 1
        lines = big.split("\n"); size = max(58, min(118, int(640 / (0.47 * max(len(x) for x in lines)))))
        subw = wrapN(sub, 24); nsub = (subw.count("\\N") + 1) if subw else 0
        kw = wrapN(kick, 34); nk = (kw.count("\\N") + 1) if kw else 0
        h_ = 44 + nk * 32 + int(len(lines) * size * 1.06) + (nsub * 48 + 14 if sub else 4)
        w_ = 720; x0 = 56 if side == "L" else 1920 - 56 - w_; y0 = max(110, int((1080 - h_) / 2) - 30)
        panel(a0, b0, x0, y0, w_, h_)
        yy = y0 + 20
        if kick: add(a0, b0, "KickS", rf"{{\an7\pos({x0+34},{yy})\fs24\fad(250,200)}}{kw}", 4); yy += nk * 32 + 10
        add(a0 + 0.08, b0, "Big", rf"{{\an7\pos({x0+34},{yy})\fs{size}\fad(250,200)}}" + "\\N".join(lines), 4); yy += int(len(lines) * size * 1.06)
        if sub: add(a0 + 0.4, b0, "BigSub", rf"{{\an7\pos({x0+34},{yy+4})\fs38\fad(250,200)}}{subw}", 4)
CH = META.get("chap", {})
for i, (txt, shots, o) in enumerate(LINES):
    if o.get("id") in CH:
        num, ti = CH[o["id"]]; a0 = starts[i] + 0.05; b0 = a0 + 3.4
        panel(a0, b0, 56, 90, 800, 330, "60")
        add(a0, b0, "KickS", rf"{{\an7\pos(100,112)\fad(200,250)}}CASE FILE 034 · CHAPTER {num}", 4)
        add(a0 + 0.05, b0, "ChapN", rf"{{\an7\pos(96,140)\fad(250,250)\fs170}}{num}", 4)
        add(a0 + 0.15, b0, "ChapT", rf"{{\an7\pos(100,330)\fad(250,250)}}{ti}", 4)
add(TOTAL - 5.0, TOTAL - 0.2, "Credit", r"{\fad(400,300)}" + META.get("credit", "").replace("\n", " ")[:260], 5)
open("subs.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n")
open("subs_en.srt", "w", encoding="utf-8").write("\n".join(srt))

# ---------------- event log for the cinema sound design ----------------
evs = [{"t": 0.0, "type": "open"}]
AMB = META.get("amb", {})
for s in segs:
    src, t_ = s["src"], s["t"]
    if False:
        evs.append({"t": round(t_, 2), "type": "chapter"})
        if AMB.get(src[4:]): evs.append({"t": round(t_, 2), "type": "cut", "ambience": AMB[src[4:]]})
    elif src == "g:title": evs.append({"t": round(t_, 2), "type": "chapter"})
    elif src.startswith("g:num"): evs.append({"t": round(t_ + 0.15, 2), "type": "number"})
    
    elif src.startswith("g:doc"):
        evs.append({"t": round(t_ + 0.1, 2), "type": "doc"})
        if s["d"] > 2.2: evs.append({"t": round(t_ + 1.0, 2), "type": "stamp"})
    elif src.startswith("img:"): evs.append({"t": round(t_, 2), "type": "photo"})
for k_ in META.get("chap", {}):
    i_ = next(k for k, l in enumerate(LINES) if l[2].get("id") == k_); evs.append({"t": round(starts[i_] + 0.05, 2), "type": "chapter"})
for r in META.get("reveals", []):
    i = next(k for k, l in enumerate(LINES) if l[2].get("id") == r)
    evs.append({"t": round(starts[i] + vd[i] - 0.1, 2), "type": "reveal", "strength": 1})
evs.sort(key=lambda e: e["t"]); thin, last = [], {}
for e in evs:
    if e["type"] in ("doc", "stamp", "photo", "number") and e["t"] - last.get(e["type"], -99) < 8: continue
    last[e["type"]] = e["t"]; thin.append(e)
json.dump({"duration": round(TOTAL, 2), "events": thin}, open("events.json", "w"), indent=1)
print("done", round(acc, 2), "segs", len(segs))
