"""Trailer Short for 032: 3 spoken lines (0,1,3,5) over 8 DVIDS file-footage windows, vertical, number from 1st second."""
import json, subprocess, importlib.util, os
EP = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("e", f"{EP}/episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
T = json.load(open(f"{EP}/timing.json")); S, V = T["starts"], T["vdur"]
def disp(t):
    for a, b in E.DISPLAY: t = t.replace(a, b)
    return t
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
LINES = [0, 1, 3, 5]
# audio windows from mix.wav (voice + music) ; video windows (DVIDS file footage, one distinct source each)
AW = [(S[i] - 0.1, S[i] + V[i] + 0.15) for i in LINES]
VW = [(82.3, 4.2), (50.8, 3.9), (218.3, 4.2), (26.3, 4.2), (233.6, 4.2), (130.7, 4.2), (160.3, 3.9), (270.5, 3.8)]
tmp = f"{EP}/short_tmp"; os.makedirs(tmp, exist_ok=True)
# audio concat
parts = []
for k, (a, b) in enumerate(AW):
    p = f"{tmp}/a{k}.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{b-a:.3f}", "-i", f"{EP}/sd/mix_fix.wav", "-af", "afade=t=in:d=0.03,afade=t=out:st=%.3f:d=0.08" % (b - a - 0.08), p], check=True)
    parts.append(p)
lst = f"{tmp}/a.txt"; open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", f"{tmp}/a.wav"], check=True)
D = sum(b - a for a, b in AW) + 0.0
# captions timeline
ev = []; t = 0.0
for (a, b), i in zip(AW, LINES):
    words = disp(E.LINES[i][0]).split(); L = b - a - 0.25; tot = sum(len(w) for w in words)
    s = t + 0.1; cs = [words[j:j + 3] for j in range(0, len(words), 3)]
    for c in cs:
        d = L * sum(len(w) for w in c) / tot
        ev.append(f"Dialogue: 1,{ts(s)},{ts(s+d-0.01)},Cap,,0,0,0,,{' '.join(c).upper()}"); s += d
    t += b - a
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Num,Anton,230,&H0000D4FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,9,0,8,40,40,210,1
Style: Sub,Oswald,50,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,3,0,1,4,0,8,60,60,470,1
Style: Cap,Anton,84,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,6,0,5,50,50,0,1
Style: Brand,Oswald,40,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,3,0,1,3,0,5,50,50,0,1
Style: CTA,Anton,76,&H0000D4FF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,6,0,5,50,50,0,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev.append(f"Dialogue: 3,{ts(0)},{ts(D)},Num,,0,0,0,,14,631 DAYS")
ev.append(f"Dialogue: 3,{ts(0)},{ts(D)},Sub,,0,0,0,,SINCE A DEA AGENT WAS KIDNAPPED")
ev.append(f"Dialogue: 3,{ts(0)},{ts(D)},Brand,,0,0,0,,{{\\an5\\pos(540,1530)\\fs38}}CHARGED, NOT CONVICTED \\N PRESUMED INNOCENT")
ev.append(f"Dialogue: 4,{ts(0)},{ts(D)},Brand,,0,0,0,,{{\\an9\\pos(1040,520)\\fs36\\bord3}}FILE FOOTAGE - NOT THIS CASE")
ev.append(f"Dialogue: 5,{ts(D-3.0)},{ts(D)},CTA,,0,0,0,,{{\\an5\\pos(540,1660)\\fad(200,0)}}Full story on the channel.")
open(f"{tmp}/s.ass", "w", encoding="utf-8").write(HEAD + "\n".join(ev) + "\n")
# video: each window -> fill 1080x1920 (blurred bg + fg), concat to D
per = D / len(VW)
fc = ""; ins = []
for k, (s, d) in enumerate(VW):
    ins += ["-ss", f"{s:.2f}", "-t", f"{per:.3f}", "-i", f"{EP}/video_raw.mp4"]
    fc += (f"[{k}:v]setpts=PTS-STARTPTS,split[a{k}][b{k}];[a{k}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.2:saturation=0.8[bg{k}];"
           f"[b{k}]scale=1080:-2[fg{k}];[bg{k}][fg{k}]overlay=0:(H-h)/2-60,setsar=1[v{k}];")
fc += "".join(f"[v{k}]" for k in range(len(VW))) + f"concat=n={len(VW)}:v=1:a=0,fps=30,ass={tmp}/s.ass:fontsdir={EP}/fonts[v]"
out = f"{EP}/short.mp4"
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + ins + ["-i", f"{tmp}/a.wav", "-filter_complex", fc, "-map", "[v]", "-map", f"{len(VW)}:a",
    "-af", "afade=t=out:st=%.2f:d=0.5" % (D - 0.5), "-t", f"{D:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", out], check=True)
print("short", round(D, 1), out)
