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
PLAN = {}
def PL(i, *shots): PLAN[i] = list(shots)
# ---- cold open
PL(0, POST("face", layers=[T("PLEA", 90, 260, 150, "anton", RED, 0.2, w=560), T("OFFER", 90, 410, 150, "anton", RED, 0.3, w=560), T("EXTENDED FRIDAY,", 90, 600, 34, "mono", "#B8C4CC", 0.7, w=520), T("NOV. 27, 2026", 90, 645, 34, "mono", "#B8C4CC", 0.8, w=520)]),
      MAP("americas", [("bk", "BROOKLYN · E.D.N.Y.")], move=(1.0, 1.9, .5, .5, .86, .4), kick="U.S. v. CARO QUINTERO · 15-CR-208"),
      POST("head", layers=[T("CHARGED", 90, 300, 110, "anton", BONE, 0.2, w=560), T("NOT", 90, 440, 100, "anton", AMB, 0.5, w=560), T("CONVICTED", 90, 550, 100, "anton", AMB, 0.6, w=560)]))
PL(1, CAM(1, 0, [T("DEA SPECIAL AGENT", 90, 300, 62, "bold", BONE, 0.2, w=520), T("ENRIQUE “KIKI” CAMARENA", 90, 380, 62, "bold", AMB, 0.4, w=520), T("KIDNAPPED FEB. 7, 1985", 90, 500, 30, "mono", "#B8C4CC", 0.8, w=520)]), P_DEA.nxt())
PL(2, CARD("bg1", "LETTER TO JUDGE FREDERIC BLOCK · NOV. 27, 2026 · AS REPORTED", "NO AGREEMENT\nHAS BEEN REACHED", None, big_size=130, ev=["number"]), G("THE OFFER'S TERMS", "NOT PUBLIC", "whether he accepts: unknown"))
PL(3, G("PRESUMPTION OF INNOCENCE", "PRESUMED INNOCENT"), G("PLEADED NOT GUILTY · FEB. 28, 2025", "CHARGED, NOT CONVICTED"), G("REUTERS · MARCH 19, 2026", "HE DENIES INVOLVEMENT", "in Camarena's death"))
PL(4, CARD("bg4", "JOINT STATUS REPORT DUE", "NOV. 30", "tomorrow: will a plea agreement happen?", big_size=210, ev=["number"]), NUM("bg4b", "DAYS UNTIL TRIAL · MARCH 8, 2027", 120, 99, "{:,.0f}", "DAYS FROM TODAY, NOV. 29, 2026", t1=2.4, size=320))
PL(5, NUM("bg5", "DAYS BETWEEN KIDNAPPING AND ARRAIGNMENT", 0, 14631, "{:,.0f}", "FEB. 7, 1985  TO  FEB. 28, 2025", t1=3.2, size=330, ev=["reveal"]), CAM(2, 1, [T("14,631 DAYS", 90, 300, 90, "anton", RED, 0.3, w=560)]))
PL(6, P_BK.nxt(tag=False))
PL(7, MAP("mexico", [("guad", "GUADALAJARA, MEXICO")], move=(1.0, 1.7, .5, .5, .62, .72), kick="FEB. 7, 1985"), G("GUADALAJARA · FEB. 7, 1985", "THE DAY IT STARTED", pref=P_HE))
# ---- I
PL(8, CAM(2, 0, [T("BORN JULY 26, 1947", 90, 300, 46, "bold", BONE, 0.4, w=520), T("MEXICALI, MEXICO", 90, 360, 46, "bold", AMB, 0.7, w=520)]), MAP("career", [("mexicali", "MEXICALI / CALEXICO")], move=(1.0, 2.0, .5, .5, .66, .78)))
PL(9, MAP("career", [("mexicali", "CALEXICO, CALIF. · HIGH SCHOOL 1966")], move=(1.2, 1.9, .5, .6, .66, .8)), CAM(3, 0, [T("CALEXICO HIGH SCHOOL", 90, 300, 52, "bold", BONE, 0.4, w=520), T("CLASS OF 1966", 90, 360, 52, "bold", AMB, 0.7, w=520)]))
PL(10, CARD("bg7", "1968 · TWO YEARS", "U.S. MARINE CORPS", None, big_size=120), PX(P_W5, "BEFORE THE DEA", "FIREFIGHTER · POLICE OFFICER\n· SHERIFF'S DEPUTY"))
PL(11, P_DEA.nxt(), CARD("bg2", "JUNE 1974", "JOINS THE DEA", "the agency was a year old", big_size=140))
PL(12, MAP("career", [("mexicali", "CALEXICO 1974"), ("fresno", "FRESNO 1977", RED, "r")], arcs=[("mexicali", "fresno", 0.6, 2.0)], move=(1.0, 1.3, .4, .5, .4, .5)),
       MAP("career", [("fresno", "FRESNO", RED, "r"), ("guad", "GUADALAJARA · ABOUT 1981", RED, "r")], arcs=[("fresno", "guad", 0.5, 2.4)], move=(1.0, 1.15, .5, .55, .55, .6)),
       MAP("mexico", [("guad", "GUADALAJARA OFFICE")], move=(1.2, 1.8, .55, .65, .6, .7)))
PL(13, P_DEA.nxt(), PX(P_E2, "GUADALAJARA · FOUR-PLUS YEARS", "MARIJUANA AND COCAINE TRAFFICKERS"))
PL(14, CAM(3, 1, [T("MARRIED · THREE CHILDREN", 90, 300, 44, "bold", BONE, 0.4, w=520)]), CARD("bg9", "KIKI CAMARENA, GUADALAJARA", "WIFE: MIKA", "three children", big_size=140))
# ---- II
PL(15, PX(P_HE, "THE MAN PROSECUTORS SAY HE WAS CHASING", "RAFAEL CARO QUINTERO"))
PL(16, MAP("mexico", [("badi", "BADIRAGUATO, SINALOA")], move=(1.2, 2.0, .5, .55, .56, .6), kick="PLACE OF BIRTH PER THE FBI"), PX(P_BB, "THE FBI LISTS SEVERAL BIRTH DATES", "THREE OF THEM IN 1952"), PX(P_E1))
PL(17, PX(P_E1), PX(P_E2))
PL(18, PX(P_E1, "JUSTICE DEPARTMENT RELEASE, FEB. 28, 2025", "“NARCO OF NARCOS”", "the name prosecutors use for him"), PX(P_B), PX(P_E2, "ALLEGED BY PROSECUTORS", "GUADALAJARA CARTEL\nTO SINALOA CARTEL"))
PL(19, CARD("bg1", "INSIGHT CRIME", "THREE PARTNERS", "Caro Quintero · Miguel Ángel Félix Gallardo · Ernesto Fonseca Carrillo", big_size=150), PX(P_MX), PX(P_B))
PL(20, PX(P_E1, "INSIGHT CRIME", "FIRST MEXICAN GROUP", "to work with Colombian cocaine traffickers"), PX(P_E2))
PL(21, CARD("bg4b", "NOVEMBER 1984", "THE RAID", None, big_size=200, ev=["number"]))
PL(22, MAP("mexico", [("chih", "RANCHO BÚFALO · CHIHUAHUA (APPROX.)")], move=(1.2, 2.0, .55, .5, .45, .42), kick="ABOUT 1,000 HECTARES · INSIGHT CRIME"), PX(P_E1), PX(P_E2))
PL(23, PX(P_E2, "DOJ ALLEGATION", "HE BLAMED CAMARENA", "for the seizure of Rancho Búfalo"), PX(P_B))
PL(24, CARD("bg3", "THE QUESTION", "A RAID.\nA MURDER.", "three months apart · prosecutors say they are linked", big_size=150), PX(P_B, "NOV. 1984  TO  FEB. 1985", "THREE MONTHS"), PX(P_E1))
# ---- III
PL(25, MAP("mexico", [("guad", "U.S. CONSULATE, GUADALAJARA")], move=(1.4, 2.2, .6, .66, .6, .7), kick="FEB. 7, 1985"), CAM(2, 1, [T("ON HIS WAY TO LUNCH", 90, 300, 52, "bold", BONE, 0.3, w=520), T("WITH HIS WIFE", 90, 360, 52, "bold", BONE, 0.5, w=520)]))
PL(26, G("DEA", "FIVE ARMED MEN"), G("MOB MUSEUM", "HIS PILOT TAKEN TOO", "Alfredo Zavala Avelar"), G())
PL(27, G("THE JUSTICE DEPARTMENT ALLEGES", "ORDERED THE KIDNAPPING,\nTORTURE AND MURDER", "an allegation · he has pleaded not guilty"), G())
PL(28, CAM(1, 1, [T("37", 90, 300, 220, "anton", RED, 0.3, w=520), T("YEARS OLD", 90, 540, 54, "bold", BONE, 0.8, w=520)]))
PL(29, MAP("mexico", [("guad", "GUADALAJARA", RED, "r")], move=(1.3, 1.6, .6, .68, .6, .66), kick="BODIES FOUND MARCH 5, 1985 · ABOUT 60 MILES AWAY"), G("MARCH 5, 1985", "ABOUT 60 MILES", "outside Guadalajara"))
PL(30, P_DEA.nxt(), G("MOB MUSEUM", "LARGEST MANHUNT", "in DEA history"), CARD("bg8", "FEDERAL COURT, LOS ANGELES", "22 CHARGED", "over the two deaths", big_size=200, ev=["number"]))
PL(31, P_R1.nxt(), P_R2.nxt(), P_R3.nxt())
# ---- IV
PL(32, MAP("americas", [("cr", "COSTA RICA · APRIL 1985", RED, "r"), ("guad", "MEXICO", RED, "l")], arcs=[("cr", "guad", 0.8, 2.6)], move=(1.0, 1.3, .35, .62, .4, .6), kick="ARRESTED, THEN SENT BACK TO MEXICO"), PX(P_MX))
PL(33, PX(P_MX, "A MEXICAN COURT", "40 YEARS", "the maximum under Mexican law"), G())
PL(34, NUM("bg1b", "YEARS SERVED", 0, 28, "{:,.0f}", "OF THE 40 · 1985 TO 2013", t1=1.6, size=340, ev=["reveal"]))
PL(35, G("MOB MUSEUM", "FONSECA: 40 YEARS"), G("MOB MUSEUM", "FÉLIX GALLARDO", "arrested 1989 · 40 years"), G("MOB MUSEUM", "ZUNO ARCE", "convicted in a U.S. court, 1990"), G())
PL(36, G("MOB MUSEUM", "13 ARRESTED IN MEXICO", "over the case"))
PL(37, PX(P_MX, "JUSTICE DEPARTMENT ALLEGES", "RAN IT FROM PRISON", "through family members and associates"), G())
PL(38, MAP("americas", [("bk", "BROOKLYN")], move=(1.2, 2.0, .6, .5, .84, .4), kick="E.D.N.Y. · CASE 15-CR-208"), G("FIRST INDICTMENT 2015", "THIRD SUPERSEDING 2018"), G())
PL(39, CARD("bg1", "40 YEARS", "28 YEARS", "how does that happen?", big_size=230), G())
PL(40, CARD("bg5", "AUGUST 9, 2013", "HE WALKED OUT", "before dawn", big_size=170, ev=["reveal"]))
PL(41, PX(P_MX, "A MEXICAN COURT RULED", "TRIED IN THE WRONG COURT", "federal, not a common crime · conviction thrown out"), MAP("mexico", [("guad", "GUADALAJARA")], move=(1.0, 1.4, .5, .55, .6, .68)))
PL(42, QUOTE("bg3b", "DEEPLY TROUBLED", "THE DEA, AUG. 2013", "AS REPORTED BY THE GUADALAJARA REPORTER"), G("AUGUST 14, 2013", "NEW ARREST WARRANT", "by then he was gone"))
# ---- V
PL(43, PX(P_HE, "APRIL 2018", "FBI TEN MOST WANTED"), CARD("bg4", "STATE DEPARTMENT REWARD", "$20 MILLION", None, big_size=220, ev=["number"]))
PL(44, MAP("mexico", [("badi", "SINALOA MOUNTAINS")], move=(1.3, 2.0, .56, .55, .54, .55), kick="PROSECUTORS SAY HE HID HERE"), PX(P_BB, "PROSECUTORS SAY HE HID IN THE MOUNTAINS", "UNDER CARTEL PROTECTION"))
PL(45, G("JUSTICE DEPARTMENT · MARCH 2023", "A NEPHEW", "Ismael Quintero Arellanes · alleged head of security"), PX(P_SJ), G("EXTRADITED MARCH 1, 2023", "TO BROOKLYN", "charged · presumed innocent"))
PL(46, PX(P_HE, "JULY 15, 2022", "CAUGHT AGAIN"))
PL(47, MAP("mexico", [("choix", "CHOIX · JULY 15, 2022")], move=(1.4, 2.3, .56, .55, .58, .52), kick="CAPTURED BY MEXICAN MARINES"), PX(P_MX), PX(P_BB, "MEXICAN NAVY STATEMENT", "A DOG NAMED MAX", "reportedly sniffed him out"))
PL(48, QUOTE("bg1", "There is no hiding place for anyone who kidnaps, tortures, and murders American law enforcement.", "ATTORNEY GENERAL MERRICK GARLAND", "STATEMENT · JULY 15, 2022 · JUSTICE DEPARTMENT"), G())
PL(49, PX(P_BB, "AFTER THE OPERATION", "14 MEXICAN SERVICE MEMBERS DIED", "in a helicopter crash"), G())
# ---- VI
PL(50, PX(P_SJ, "JULY 2022 TO FEB. 2025", "2½ YEARS IN CUSTODY", "in Mexico, awaiting extradition"), G())
PL(51, NUM("bg6", "PRISONERS SENT TO 8 U.S. CITIES · FEB. 27, 2025", 0, 29, "{:,.0f}", "A SURPRISE HANDOVER · NO FORMAL EXTRADITION", t1=2.0, size=300, ev=["number"]), PX(P_MI), G())
PL(52, MAP("americas", [("bk", "BROOKLYN · FEB. 28, 2025")], move=(1.2, 2.2, .6, .5, .84, .4), kick="THE NEXT MORNING"), G())
PL(53, NUM("bg3b", "DEA AGENTS IN THE COURTROOM", 0, 100, "{:,.0f}+", "“More than 100” · GOOD MORNING AMERICA", t1=2.0, size=300, ev=["number"]), PX(P_MI))
PL(54, CARD("bg4", "FEB. 28, 2025 · ARRAIGNMENT", "NOT GUILTY", "plea entered by his court-appointed lawyer", big_size=210, ev=["stamp"]))
PL(55, QUOTE("bg1b", "We have waited 40 years for this day.", "FRANK TARENTINO, DEA NEW YORK", "ARRAIGNMENT · FEB. 28, 2025 · VIA GOOD MORNING AMERICA"), G())
PL(56, QUOTE("bg2", "Justice never forgets.", "ASST. U.S. ATTORNEY SARITHA KOMATIREDDY", "ARRAIGNMENT · FEB. 28, 2025 · VIA GOOD MORNING AMERICA"), G())
PL(57, CAM(1, 0, [T("“FOR 14,631 DAYS”", 90, 300, 70, "anton", AMB, 0.3, w=520), T("THE CAMARENA FAMILY", 90, 410, 44, "bold", BONE, 0.6, w=520)]), G("THE CAMARENA FAMILY", "14,631 DAYS", "of hope · as reported by Good Morning America"))
PL(58, NUM("bg1", "FEB. 7, 1985  TO  FEB. 28, 2025", 14000, 14631, "{:,.0f}", "DAYS · COUNTED KIDNAPPING TO ARRAIGNMENT", t1=1.8, size=300), G("THE NUMBER FROM THE START", "40 YEARS AND 21 DAYS"))
PL(59, G("EASTERN DISTRICT OF NEW YORK", "15-CR-208", "third superseding indictment"), G())
PL(60, G("SAME COURTHOUSE AS EL CHAPO'S TRIAL", "JUDGE FREDERIC BLOCK"), G())
PL(61, G("COUNT ONE", "CONTINUING CRIMINAL ENTERPRISE", "ten violations · one a murder conspiracy"), G("COUNTS TWO AND THREE", "TWO INTERNATIONAL DRUG\nCONSPIRACIES"), G("COUNT FOUR", "FIREARMS", "in furtherance of drug trafficking"), G("SOURCE", "JUSTICE DEPARTMENT", "release of Feb. 28, 2025 · all charges are allegations"))
PL(62, G("AS OF FEB. 28, 2025", "MANDATORY LIFE", "and could face the death penalty"), G())
PL(63, CARD("bg1b", "AUGUST 5, 2025", "NO DEATH PENALTY", "the Attorney General directed prosecutors not to seek it", big_size=130, ev=["number"]), PX(P_MI))
# ---- VII
PL(64, G("TODAY", "WHERE IS THE CASE?"))
PL(65, QUOTE("bg2", "continuing to discuss a disposition short of a trial", "ELIZABETH MACEDONIO, DEFENSE", "MARCH 19, 2026 · REUTERS"), QUOTE("bg3", "There is currently not a plea offer.", "FRANCISCO NAVARRO, PROSECUTOR", "MARCH 19, 2026 · REUTERS"), G("MARCH 19, 2026", "EARLY TALKS"))
PL(66, G("OCT. 14, 2026", "STILL NOT GUILTY", "he left the hearing without a deal"), G())
PL(67, G("NOV. 20, 2026 · BEFORE JUDGE BLOCK", "PLEA “IMMINENT”", "prosecutors told the court · per Latin Times"), G())
PL(68, G("NOV. 20, 2026", "NO WRITTEN OFFER YET", "the defense said"))
PL(69, NUM("bg4b", "DAYS LATER", 0, 7, "{:,.0f}", "FRIDAY, NOV. 27 · WRITTEN PLEA OFFER EXTENDED", t1=1.2, size=330, ev=["reveal"]))
PL(70, G("WHAT WE DO NOT KNOW", "THE TERMS"), G("WHAT WE DO NOT KNOW", "WILL HE ACCEPT?"), G("WHAT WE DO NOT KNOW", "COOPERATION?", "would a deal require it"))
PL(71, G("A PLEA OFFER IS NOT A PLEA", "AN INVITATION", "prosecutors propose · the defendant decides"), G(), G("THE DEFENDANT AND HIS LAWYER", "ACCEPT, PUSH BACK, OR REFUSE"))
PL(72, G("MEXICAN OUTLETS · NOT CONFIRMED", "15 TO 20 YEARS?", "reported by Latin Times citing Mexican press"), G())
PL(73, G("TOMORROW · NOV. 30", "STATUS REPORT", "will a plea agreement happen?"), CARD("bg3b", "JAN. 14, 2027", "NEXT HEARING", None, big_size=170), G("MARCH 8, 2027", "TRIAL DATE", "unless a signed agreement comes first"))
PL(74, CAM(3, 0, [T("CAMARENA'S WIFE", 90, 300, 52, "bold", BONE, 0.3, w=520), T("AND THREE CHILDREN", 90, 360, 52, "bold", BONE, 0.5, w=520), T("1985 TO 2026", 90, 450, 52, "bold", AMB, 0.8, w=520)]), G("41 YEARS", "THE CASE IS", None), G())
PL(75, G("IF CONVICTED AT TRIAL", "MANDATORY LIFE", "per the Justice Department"), G())
PL(76, G("IF HE PLEADS GUILTY", "HE SAYS IT ALOUD", "in a Brooklyn courtroom"), G())
PL(77, G("UNTIL THEN", "PRESUMED INNOCENT", "the government says he ordered it · Reuters: he denies it"), G())
PL(78, G("WHICH VERSION GOES IN THE RECORD?", "A JURY — OR HE HIMSELF"), G())
PL(79, G(), CARD("bg5", "CASE FILE 032 · CARO QUINTERO", "FULL STORY ON THE CHANNEL", "if a plea lands, we will cover it", big_size=100))
