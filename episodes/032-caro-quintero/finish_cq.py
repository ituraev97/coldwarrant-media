#!/usr/bin/env python3
"""CW 032 finish: subs.ass (captions, chapter cards, title card, source tags, FILE FOOTAGE badge, credit), voice.wav, events.json.
Then (run separately) sound_design.py + mux.  usage: finish_cq.py"""
import importlib.util, json, os, re, subprocess, sys
import numpy as np, soundfile as sf
EP = os.path.dirname(os.path.abspath(__file__)); os.chdir(EP)
spec = importlib.util.spec_from_file_location("episode", f"{EP}/episode.py"); E = importlib.util.module_from_spec(spec); spec.loader.exec_module(E)
LINES, DISPLAY = E.LINES, E.DISPLAY
T = json.load(open("timing.json")); S, V, TOTAL = T["starts"], T["vdur"], T["total"]; SR = 48000
def disp(t):
    for a, b in DISPLAY: t = t.replace(a, b)
    return t
def ts(x): x = max(0, x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
def srt_t(x): return f"{int(x//3600):02d}:{int(x%3600//60):02d}:{int(x%60):02d},{min(999,int(round((x%1)*1000))):03d}"
def chunks(text, maxw=7, maxc=40):
    out = []
    for s in re.split(r"(?<=[.!?:])\s+", text):
        cur = []
        for w in s.split():
            if cur and (len(cur) >= maxw or len(" ".join(cur + [w])) > maxc): out.append(" ".join(cur)); cur = [w]
            else: cur.append(w)
        if cur: out.append(" ".join(cur))
    m = []
    for c in out:
        if m and len(c.split()) <= 2 and len(m[-1].split()) + len(c.split()) <= maxw and len(m[-1]) + len(c) < maxc + 6: m[-1] += " " + c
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
Style: Sub,Oswald Medium,56,&H00F2F2F2,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0.6,0,1,3.4,1.6,2,200,200,70,1
Style: SubTop,Oswald Medium,56,&H00F2F2F2,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0.6,0,1,3.4,1.6,8,200,200,60,1
Style: Tag,Oswald,40,&H00DCE7EC,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,4,0,1,3,0,7,110,110,90,1
Style: TagSub,IBM Plex Mono SemiBold,26,&H00B8C4CC,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,2,0,7,110,110,90,1
Style: Big,Anton,200,&H00F2F2F2,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,2,0,1,5,6,5,60,60,60,1
Style: BigSub,Oswald,60,&H003DA3E8,&H00FFFFFF,&H00000000,&H00000000,1,0,0,0,100,100,8,0,1,3,2,5,60,60,60,1
Style: Credit,IBM Plex Mono SemiBold,22,&H00D8D8D8,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,1,0,1,2,0,2,60,60,40,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
ev = []; srt = []; n = 1
def add(a, b, st, tx, layer=0): ev.append(f"Dialogue: {layer},{ts(a)},{ts(b)},{st},,0,0,0,,{tx}")
events = [{"t": 0.0, "type": "open"}]
for i, (txt, shots, o) in enumerate(LINES):
    cs = chunks(disp(txt)); tot = sum(len(c) for c in cs); a = S[i]
    top = o.get("subtop")
    for c in cs:
        b = a + V[i] * len(c) / tot
        add(a, b - 0.02, "SubTop" if top else "Sub", r"{\fad(50,50)}" + c); srt.append(f"{n}\n{srt_t(a)} --> {srt_t(b)}\n{c}\n"); n += 1; a = b
    if "chap" in o:
        num, ti = o["chap"]; a0 = S[i] - 0.1; b0 = a0 + 2.6
        add(a0, b0, "Big", r"{\an4\pos(120,430)\fad(150,350)\fs150\c&H2D21D3&}" + num, 3)
        add(a0 + 0.1, b0, "BigSub", r"{\an4\pos(120,560)\fad(250,350)\fs64\c&HF2F2F2&}" + ti, 3)
        add(a0, b0, "Tag", r"{\an7\pos(120,300)\fad(250,300)\bord0\shad0\c&H2D21D3&\p1}m 0 0 l 150 0 l 150 8 l 0 8{\p0}", 2)
        events.append({"t": S[i], "type": "chapter"})
    if o.get("title"):
        a0 = S[i]; b0 = a0 + V[i] + 1.4
        add(a0, b0, "Big", r"{\an5\pos(960,470)\fad(100,400)\fs210}14,631 DAYS", 3)
        add(a0 + 0.25, b0, "BigSub", r"{\an5\pos(960,640)\fad(250,400)}CARO QUINTERO · CHARGED, NOT CONVICTED · CASE FILE 032", 3)
        events.append({"t": a0 + 0.1, "type": "reveal", "strength": 1.0})
    for kind in o.get("ev", []): events.append({"t": S[i] + 0.15, "type": kind})
    if "amb" in o: events.append({"t": S[i], "type": "cut", "ambience": o["amb"]})
    if "tag" in o:
        t1, t2 = o["tag"]; a0, b0 = S[i] + 0.2, S[i] + min(V[i] + 0.4, 7)
        add(a0, b0, "Tag", r"{\an7\pos(110,92)\fad(250,300)\bord0\shad0\c&H2D21D3&\p1}m 0 0 l 10 0 l 10 74 l 0 74{\p0}", 2)
        add(a0, b0, "Tag", r"{\an7\pos(140,86)\fad(250,300)}" + t1, 2); add(a0, b0, "TagSub", r"{\an7\pos(142,136)\fad(250,300)}" + t2, 2)
# per-shot tags/labels
flat = [(i, sh) for i, (_, shots, _o) in enumerate(LINES) for sh in shots]; iv = []
for (i, sh), sg in zip(flat, T["segs"]):
    so = sh[2]
    if so.get("tag"):
        t1, t2 = so["tag"]; a0, b0 = sg["t"] + 0.15, sg["t"] + sg["d"] - 0.1
        add(a0, b0, "Tag", r"{\an7\pos(110,92)\fad(200,200)\bord0\shad0\c&H2D21D3&\p1}m 0 0 l 10 0 l 10 74 l 0 74{\p0}", 2)
        add(a0, b0, "Tag", r"{\an7\pos(140,86)\fad(200,200)}" + t1, 2); add(a0, b0, "TagSub", r"{\an7\pos(142,136)\fad(200,200)}" + t2, 2)
    if so.get("big") and sh[0] != "pic":
        kick, big, sub = so["big"]; a0, b0 = sg["t"] + 0.2, sg["t"] + sg["d"] - 0.1
        lines = big.split("\n"); size = max(72, min(128, int(1150 / (0.46 * max(len(x) for x in lines)))))
        h_ = 46 + int(len(lines) * size * 1.08) + (62 if sub else 12)
        y0 = 360
        add(a0, b0, "Tag", r"{\an7\pos(60,%d)\bord0\shad0\1c&H000000&\1a&H78&\fad(200,200)\p1}m 0 0 l 1290 0 l 1290 %d l 0 %d{\p0}" % (y0 - 20, h_ + 30, h_ + 30), 2)
        add(a0, b0, "Tag", r"{\an7\pos(60,%d)\bord0\shad0\c&H2D21D3&\fad(200,200)\p1}m 0 0 l 8 0 l 8 %d l 0 %d{\p0}" % (y0 - 20, h_ + 30, h_ + 30), 3)
        if kick: add(a0, b0, "TagSub", r"{\an7\pos(110,%d)\fs30\fad(250,200)}%s" % (y0, kick.replace("\n", " ")), 4)
        add(a0 + 0.1, b0, "Big", r"{\an7\pos(110,%d)\fs%d\fad(250,200)}%s" % (y0 + 40, size, "\\N".join(lines)), 4)
        if sub: add(a0 + 0.5, b0, "BigSub", r"{\an7\pos(110,%d)\fs42\c&HD8D8D8&\fad(250,200)}%s" % (y0 + 40 + int(len(lines) * size * 1.08) + 6, sub), 4)
    if so.get("lab") and sh[0] != "pic":
        if iv and abs(iv[-1][1] - sg["t"]) < 0.05: iv[-1][1] = sg["t"] + sg["d"]
        else: iv.append([sg["t"], sg["t"] + sg["d"]])
    if so.get("ev"):
        for kind in so["ev"]: events.append({"t": sg["t"] + 0.1, "type": kind})
for a0, b0 in iv:
    add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1812,62)\bord0\shad0\1c&H000000&\1a&H40&\p1}m 0 0 l 300 0 l 300 54 l 0 54{\p0}", 4)
    add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1520,62)\bord0\shad0\c&H2D21D3&\p1}m 0 0 l 8 0 l 8 54 l 0 54{\p0}", 4)
    add(a0, b0 - 0.02, "Tag", r"{\an9\pos(1790,68)\fs32\fsp3}FILE FOOTAGE", 5)
add(TOTAL - 4.0, TOTAL, "Credit", r"{\fad(400,0)}Charged, not convicted: presumed innocent. Footage via DVIDS (public domain), labeled FILE FOOTAGE. Appearance of U.S. government visual information does not imply endorsement.", 5)
open("subs.ass", "w", encoding="utf-8").write(head + "\n".join(ev) + "\n"); open("subs_en.srt", "w", encoding="utf-8").write("\n".join(srt))
N = int(TOTAL * SR) + SR; voice = np.zeros((N, 2), np.float32)
for i, s in enumerate(S):
    x, sr = sf.read(f"vo/l_{i+1:02d}.wav", dtype="float32"); i0 = int(s * SR); voice[i0:i0 + len(x)] += x[:N - i0]
sf.write("voice.wav", voice, SR)
json.dump({"duration": TOTAL, "events": sorted(events, key=lambda e: e["t"])}, open("events.json", "w"), indent=1)
print("finish ok", len(events), "events; badges", len(iv))
