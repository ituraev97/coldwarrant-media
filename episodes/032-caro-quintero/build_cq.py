#!/usr/bin/env python3
"""CW 032 builder (own, because pipeline/build_ep.py holds graphics still).  usage: build_cq.py [--only N]
Reads episode.py (LINES), vo/raw_NN.wav -> vo/l_NN.wav (hp + presence + 2:1 comp, NO loudnorm), timeline, seg/NNN.mp4, video_raw.mp4, timing.json."""
import importlib.util, json, os, subprocess, sys, hashlib
EP = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, EP); os.chdir(EP)
import engine
spec = importlib.util.spec_from_file_location("episode", f"{EP}/episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
LINES = E.LINES; W, H, FPS = 1920, 1080, 30
IMGS = {k: f"{EP}/img/{v}" for k, v in json.load(open(f"{EP}/imgs.json")).items()}
CLIPDIRS = ["/home/claude/clips", "/home/claude/clips_cq"]
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
def clipfile(n):
    for d in CLIPDIRS:
        if os.path.exists(f"{d}/{n}.mp4"): return f"{d}/{n}.mp4"
    raise SystemExit("missing clip " + n)
os.makedirs("seg", exist_ok=True); os.makedirs("vo", exist_ok=True)
vd = []
for i in range(1, len(LINES) + 1):
    raw, out = f"vo/raw_{i:02d}.wav", f"vo/l_{i:02d}.wav"
    if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(raw):
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", raw, "-af", "highpass=f=75,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-18dB:ratio=2:attack=8:release=140", "-ar", "48000", "-ac", "2", out])
    vd.append(dur(out))
T0 = 0.35; starts, t = [], T0
for i, (txt, shots, o) in enumerate(LINES): starts.append(t); t += vd[i] + o.get("gap", 0.45)
TOTAL = t + 1.2
print("TOTAL", round(TOTAL, 1), "speech", round(sum(vd), 1), flush=True)
GRADE = ("eq=contrast=1.10:saturation=0.82:brightness=-0.01:gamma=0.98,colorbalance=rs=-0.03:bs=0.04:rh=0.03:bh=-0.03,vignette=angle=PI/4.6,format=yuv420p")
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS)]
def render(idx, shot, d):
    src, ss, o = shot; out = f"seg/{idx:03d}.mp4"; n = max(1, int(round(d * FPS)))
    key = hashlib.md5((json.dumps(shot, sort_keys=True, default=str) + str(n)).encode()).hexdigest()[:8]
    sig = f"seg/{idx:03d}.sig"
    if os.path.exists(out) and os.path.exists(sig) and open(sig).read() == key: return out, n / FPS
    if src == "pic":
        engine.render_pic(o, n / FPS, out, IMGS)
    else:
        clip = clipfile(src); cd = dur(clip)
        if ss + d > cd - 0.3: print(f"WARN {src} {ss}+{d:.1f}>{cd:.1f} clamp", flush=True); ss = max(0.0, cd - d - 0.3)
        pre = f"crop={o['crop']}," if o.get("crop") else ""
        vf = f"{pre}fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase:flags=lanczos,crop={W}:{H},setsar=1,{GRADE}"
        if o.get("fit"):  # small/odd source: sharp centre over blurred fill
            vf = (f"{pre}fps={FPS},split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:2,eq=brightness=-0.25:saturation=0.7[bg];"
                  f"[b]scale=-2:{int(H*o['fit'])}:flags=lanczos[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,setsar=1,{GRADE}")
        run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{ss}", "-i", clip, "-t", f"{d + 0.2:.3f}", "-vf", vf, "-frames:v", str(n), "-an"] + ENC + [out])
    open(sig, "w").write(key); return out, n / FPS
segs, files, acc, idx = [], [], 0.0, 0
for i, (txt, shots, o) in enumerate(LINES):
    a = 0.0 if i == 0 else starts[i]; b = starts[i + 1] if i + 1 < len(LINES) else TOTAL
    assert shots, f"line {i} has no shots"
    for j, shot in enumerate(shots):
        d = round((a + (b - a) * (j + 1) / len(shots) - acc) * FPS) / FPS
        f, real = render(idx, shot, d); files.append(f)
        segs.append(dict(t=acc, d=real, src=shot[0] if shot[0] != "pic" else "pic:" + str(shot[2].get("bg")), ss=shot[1], line=i)); acc += real; idx += 1
    print(f"line {i+1}/{len(LINES)}", flush=True)
with open("seg/list.txt", "w") as fh:
    for f in files: fh.write(f"file '{os.path.basename(f)}'\n")
run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "seg/list.txt", "-c", "copy", "video_raw.mp4"])
json.dump(dict(starts=starts, vdur=vd, total=TOTAL, segs=segs), open("timing.json", "w"), indent=1)
print("done", round(acc, 2))
