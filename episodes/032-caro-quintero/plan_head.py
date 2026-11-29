# plan: PLAN = {line_index: [shots]}.  shots: (clip, ss, opts) | ('pic', 0, opts)
import random
R = random.Random(32)
RED = "#D3212D"; BONE = "#ECE7DC"; AMB = "#E8A33D"
import json as _j
USED = {}
for _x in _j.load(open("/home/claude/coldwarrant-media/used_clips.json")): USED.setdefault(str(_x["clip"]), []).append(float(_x["start"]))
class Exhausted(Exception): pass
class Pool:
    def __init__(s, clip, wins, tag=None, lab=1, crop=None): s.clip, s.wins, s.tag, s.lab, s.crop = clip, list(wins), tag, lab, crop; s.k = 0; s.pos = wins[0][0]; s.guard = 0
    def nxt(s, tag=True, step=4.2, big=None):
        while True:
            s.guard += 1
            if s.guard > 600 or s.k >= len(s.wins): raise Exhausted(s.clip)
            a, b = s.wins[s.k]
            if s.pos + step > b:
                s.k += 1
                if s.k >= len(s.wins): raise Exhausted(s.clip)
                s.pos = s.wins[s.k][0]; continue
            if any(abs(s.pos - u) < 4.8 for u in USED.get(s.clip, [])): s.pos += 1.0; continue
            break
        ss = s.pos; s.pos += step + 0.5
        o = {"lab": s.lab}
        if big: o["big"] = big
        if tag and s.tag: o["tag"] = s.tag
        if s.crop: o["crop"] = s.crop
        return (s.clip, round(ss, 1), o)
FF = "FILE FOOTAGE"
P_BK = Pool("506089", [(4, 34)], ("FILE FOOTAGE · JAN. 2017 · ICE B-ROLL", "ANOTHER DEFENDANT'S ARRIVAL IN BROOKLYN · NOT THIS CASE"))
P_EX = Pool("956175", [(4, 42)], ("FILE FOOTAGE · MARCH 2025 · ICE B-ROLL", "AN EXTRADITION IN OMAHA · NOT THIS CASE"))
P_SJ = Pool("1020932", [(4, 37), (40, 61)], ("FILE FOOTAGE · AUG. 2026 · HSI B-ROLL", "ANOTHER EXTRADITION · NOT THIS CASE"))
P_MI = Pool("1024394", [(6, 56), (64, 126)], ("FILE FOOTAGE · SEPT. 2026 · HSI/FBI B-ROLL", "A DIFFERENT TRANSFER OF CUSTODY · NOT THE FEB. 2025 ONE"))
P_MX = Pool("448156", [(14, 58), (78, 108)], ("FILE FOOTAGE · JAN. 2016 · ICE B-ROLL", "MEXICAN POLICE IN A DIFFERENT OPERATION · NOT THIS CASE"))
P_E1 = Pool("832363", [(8, 88)], ("FILE FOOTAGE · FEB. 2022 · OKLAHOMA NATIONAL GUARD", "MARIJUANA ERADICATION IN THE U.S. · NOT THE RANCH"))
P_E2 = Pool("125479", [(32, 172)], ("FILE FOOTAGE · 2011 · DEA-LED ERADICATION, PACIFIC", "A DIFFERENT OPERATION · NOT THE RANCH"))
P_DEA = Pool("711266", [(8, 14), (101, 119)], ("FILE FOOTAGE · 2019 · AIR NATIONAL GUARD", "DEA OFFICE, CLEVELAND · NOT GUADALAJARA"))
P_R1 = Pool("818596", [(0, 22)], ("FILE FOOTAGE · 2021 · ALASKA NATIONAL GUARD", "RED RIBBON WEEK TODAY · NOT 1985"))
P_R2 = Pool("994148", [(0, 30), (36, 80)], ("FILE FOOTAGE · 2025 · ARIZONA NATIONAL GUARD", "RED RIBBON WEEK TODAY · NOT 1985"))
P_R3 = Pool("862308", [(0, 20)], ("FILE FOOTAGE · 2022 · ALASKA NATIONAL GUARD", "RED RIBBON WEEK TODAY · NOT 1985"))
P_WR = Pool("618072", [(8, 36), (64, 112)], ("FILE FOOTAGE · 2018 · ICE B-ROLL", "A FEDERAL WARRANT IN ANOTHER CASE · NOT THIS ONE"))
MV = [(1.0, 1.12, .5, .5, .5, .5), (1.12, 1.0, .5, .5, .5, .5), (1.0, 1.15, .45, .5, .55, .5), (1.1, 1.0, .55, .5, .45, .5), (1.0, 1.14, .5, .45, .5, .55)]
def mv(k=None): return MV[(k if k is not None else R.randrange(5)) % 5]
def T(s, x, y, size=60, f="bold", col=BONE, t0=0.25, a="l", **k): return dict(k="text", s=s, x=x, y=y, size=size, font=f, col=col, t0=t0, a=a, **k)
def CARD(bg, kick, big, sub=None, move=None, dim=0.55, big_size=130, x=110, y=330, col=BONE, ev=None, bigcol=None):
    L = [dict(k="rect", x=x, y=y - 26, w=140, h=8, col=RED, t0=0.1, grow=0.5), T(kick, x, y - 84, 32, "mono", "#B8C4CC", 0.2, w=1500),
         T(big, x, y, big_size, "anton", bigcol or col, 0.35, anim="rise", w=1650)]
    if sub: L.append(T(sub, x, y + int(big_size * 1.12) * (1 + big.count("\n")) + (int(big_size * 1.12) if len(big) * big_size * 0.5 > 1650 else 0) + 20, 44, "osw", "#D8D8D8", 0.9, w=1500))
    o = {"bg": bg, "move": move or mv(), "dim": dim, "layers": L}
    if ev: o["ev"] = ev
    return ("pic", 0, o)
def POST(part, k=0, layers=None, ev=None):
    M = {"face": (1.0, 1.2, .5, .5, .5, .3), "head": (1.15, 1.0, .5, .12, .5, .2), "info": (1.05, 1.2, .5, .62, .5, .6), "caution": (1.0, 1.2, .5, .8, .5, .85), "full": (1.0, 1.06, .5, .5, .5, .5)}
    o = {"bg": "poster", "fit": "contain", "move": M[part], "layers": layers or []}
    if ev: o["ev"] = ev
    return ("pic", 0, o)
def CAM(k, mvk=0, layers=None, ev=None):
    M = [(1.0, 1.25, .5, .5, .5, .38), (1.3, 1.0, .5, .35, .5, .5)] if k == 1 else [(0.85, 1.02, .5, .5, .5, .45), (1.02, 0.85, .5, .45, .5, .5)]
    o = {"bg": f"cam{k}", "fit": "contain", "move": M[mvk], "layers": layers or []}
    if ev: o["ev"] = ev
    return ("pic", 0, o)
def MAP(name, pins=(), arcs=(), move=None, kick=None, big=None, sub=None):
    L = []
    for i, p in enumerate(pins): L.append(dict(k="pin", city=p[0], map=name, t0=0.4 + 0.5 * i, label=p[1] if len(p) > 1 else None, col=p[2] if len(p) > 2 else RED, side=p[3] if len(p) > 3 else "r"))
    for a in arcs: L.append(dict(k="arc", a=a[0], b=a[1], map=name, t0=a[2], t1=a[3], col=AMB))
    if kick: L.append(T(kick, 110, 150, 32, "mono", "#B8C4CC", 0.2, w=1200))
    if big: L.append(T(big, 110, 190, 96, "anton", BONE, 0.3, anim="rise", w=1200))
    if sub: L.append(T(sub, 110, 300, 40, "osw", "#D8D8D8", 0.8, w=1100))
    return ("pic", 0, {"bg": {"mexico": "m_mex", "americas": "m_amer", "career": "m_car"}[name], "move": move or (1.0, 1.35, .5, .5, .5, .5), "map": name, "layers": L, "lift": 1.25})
def NUM(bg, kick, frm, to, big_fmt, sub, t1=2.8, move=None, ev=None, size=300):
    L = [T(kick, 110, 190, 34, "mono", "#B8C4CC", 0.1, w=1500), dict(k="num", **{"from": frm, "to": to}, t0=0.3, t1=t1, x=110, y=250, size=size, font="anton", col=BONE, fmt=big_fmt),
         T(sub, 110, 250 + int(size * 1.15), 52, "osw", AMB, 1.2, w=1600)]
    o = {"bg": bg, "move": move or mv(), "dim": 0.62, "layers": L}
    if ev: o["ev"] = ev
    return ("pic", 0, o)
def QUOTE(bg, q, who, src, move=None):
    L = [dict(k="rect", x=110, y=260, w=10, h=300, col=RED, t0=0.1), T("“" + q + "”", 150, 250, 82, "anton", BONE, 0.3, anim="rise", w=1550), T(who, 150, 780, 44, "osw", AMB, 1.0, w=1500), T(src, 150, 840, 28, "mono", "#B8C4CC", 1.2, w=1500)]
    return ("pic", 0, {"bg": bg, "move": move or mv(), "dim": 0.62, "layers": L})
def calc(): pass
P_NY = Pool("126652", [(16, 60), (64, 126)], ("FILE FOOTAGE · SEPT. 2011 · ICE B-ROLL", "A NEW YORK CITY OPERATION · NOT THIS CASE"))
P_B = Pool("128958", [(8, 36), (48, 80), (112, 142), (176, 214), (240, 264), (280, 304)], ("FILE FOOTAGE · 2011 · CBP/ICE B-ROLL", "ARIZONA DRUG OPERATION · NOT THIS CASE"))
P_HE = Pool("591444", [(0, 60), (64, 110), (112, 200)], ("FILE FOOTAGE · 2018 · CBP B-ROLL", "ARIZONA SHERIFF HELICOPTER · NOT MEXICO"))
P_BB = Pool("733462", [(2, 60)], ("FILE FOOTAGE · 2019 · CBP AIR AND MARINE", "BIG BEND, TEXAS · NOT SINALOA"))
P_W5 = Pool("618075", [(2, 46)], ("FILE FOOTAGE · AUG. 2018 · ICE B-ROLL", "A FEDERAL WARRANT IN ANOTHER CASE · NOT THIS ONE"))
def CB(pool, kick, big, sub=None, tag=True, step=4.2): return pool.nxt(tag=tag, step=step, big=(kick, big, sub))
P_WR2 = Pool("618072", [(60, 114)], ("FILE FOOTAGE · 2018 · ICE B-ROLL", "A FEDERAL WARRANT IN ANOTHER CASE · NOT THIS ONE"))
GEN = [P_NY, P_WR2, P_B, P_HE, P_W5, P_NY, P_BB, P_B, P_HE]
_gi = [0]
def G(kick=None, big=None, sub=None, step=4.2, pref=None):
    for _ in range(len(GEN) * 2):
        p = (pref if pref is not None else GEN[_gi[0] % len(GEN)]); _gi[0] += 1
        try: return p.nxt(tag=True, step=step, big=(kick, big, sub) if big else None)
        except Exhausted:
            if pref is not None: pref = None
    raise SystemExit("all pools exhausted")
def PX(pool, kick=None, big=None, sub=None, step=4.2):
    try: return pool.nxt(tag=True, step=step, big=(kick, big, sub) if big else None)
    except Exhausted: return G(kick, big, sub, step)
