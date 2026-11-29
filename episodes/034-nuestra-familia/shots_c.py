# CASE FILE 034 shot lists per line id. weights (w) are seconds, scaled by build_c to the real line span.
LAB = {"214": "CALIF. STATE ARCHIVES · PELICAN BAY SHU · 1993", "213": "CALIF. STATE ARCHIVES · PELICAN BAY DEDICATION · UNDATED",
 "179": "CALIF. STATE ARCHIVES · CTF SOLEDAD · 1985", "173": "CALIF. STATE ARCHIVES · CTF SOLEDAD YARD · 1982", "165": "CALIF. STATE ARCHIVES · PRISON AERIALS · 1979",
 "205": "CALIF. STATE ARCHIVES · SAN QUENTIN · 1984", "184": "CALIF. STATE ARCHIVES · CHINO INTAKE · 1984", "203": "CALIF. STATE ARCHIVES · CCI MAX SECURITY · 1987",
 "180": "CALIF. STATE ARCHIVES · NEW PRISON CONSTRUCTION · 1986", "201": "CALIF. STATE ARCHIVES · IONE PRISON · 1987", "194": "CALIF. STATE ARCHIVES · NEW FOLSOM · 1987",
 "00003": "CALIF. STATE ARCHIVES · INSIDE CALIF. CORRECTIONS · 1989", "166": "CALIF. STATE ARCHIVES · A VIEW FROM WITHIN · UNDATED",
 "164": "CALIF. STATE ARCHIVES · SAN QUENTIN · 1983", "206": "CALIF. STATE ARCHIVES · SAN QUENTIN · 1960", "196": "CALIF. STATE ARCHIVES · NEW FOLSOM SITE · 1984",
 "212": "CALIF. STATE ARCHIVES · CDC NEW PRISONS · 1987", "211": "CALIF. STATE ARCHIVES · NEW PRISON CONSTRUCTION · UNDATED", "177": "CALIF. STATE ARCHIVES · PRISON TOUR · 1984",
 "190": "CALIF. STATE ARCHIVES · INMATE TRANSPORT · 1988"}
_nb = [0]
def V(c, ss, w, big=None, **o):
    d = {"fit": 1, "fit_h": 720, "lab": 1, "src": LAB[c], "w": w, "fit_x": "c"}
    if big:
        side = "L" if _nb[0] % 2 == 0 else "R"; _nb[0] += 1
        d["big"] = big; d["bs"] = side; d["fit_x"] = "r" if side == "L" else "l"
    d.update(o); return ("car_" + (c if c == "00003" else "000" + c), ss, d)
def G(k, w, **o):
    d = {"w": w, "z": 1.07, "fx": .5, "fy": .5}; d.update(o); return ("g:" + k, 0, d)
S = {
 # ---- cold open
 "c1": [V("214", 75, 3.3), V("00003", 896, 3.3)],
 "c2": [V("214", 142, 4.1, big=("PROSECUTORS CALL IT", "THE GENERAL\nADVOCATES OFFICE", "the gang's \"justice department\""))],
 "c3": [V("165", 317, 6.7, big=("OCT. 2, 2024 · OAKLAND", "FEDERAL JURY\nCONVICTS", "racketeering conspiracy"))],
 "c4": [V("179", 101, 4.4, big=("CONVICTED OCT. 2, 2024", "DAVID \"DC\"\nCERVANTES", "age 76")), V("203", 56, 4.4)],
 "c5": [V("203", 472, 3.2, big=("THE JURY FOUND HIM RESPONSIBLE", "2 + 3", "two murder conspiracies and three attempted murders")), V("212", 134, 3.1)],
 "c6": [G("num120", 3.8, z=1.05)],
 "c7": [V("214", 329, 2.3, big=("", "10 YEARS", ""))],
 "c8": [V("165", 317, 4.0), V("205", 547, 4.0), V("212", 612, 4.2)],
 "c9": [G("title", 4.3)],
 # ---- I THE OFFICE
 "a1": [V("166", 800, 3.1, fit_x="r"), V("211", 1730, 3.1)],
 "a2": [V("206", 78, 4.5), V("206", 172, 4.5), V("205", 17, 4.8)],
 "a3": [V("205", 229, 4.0), V("173", 12, 4.0), V("214", 93, 4.1)],
 "a4": [V("166", 1690, 3.4), G("q_oath", 6.8, z=1.1, fy=.45), V("212", 155, 3.6), V("164", 746, 3.0)],
 "a5": [V("194", 316, 5.6)],
 "a6": [G("org", 6.0, z=1.06, fx=.62, fy=.4), V("212", 197, 4.5), V("173", 371, 4.2)],
 "a7": [V("205", 299, 3.9), V("184", 122, 3.9)],
 "a8": [V("203", 283, 5.3, big=("PROSECUTORS SAY", "SOLE MEMBER OF\nTHE GENERAL\nADVOCATES OFFICE", "he oversaw member discipline")), V("194", 502, 5.3)],
 "a9": [V("201", 1153, 3.6, big=("PROSECUTORS SAY", "REGIMENTAL\nCOMMANDER", "Kings County")), V("211", 1907, 3.6)],
 "a10": [V("165", 205, 4.5), V("203", 510, 4.5), V("205", 794, 4.6)],
 "a11": [G("num28", 4.2, z=1.06), V("211", 2794, 2.8)],
 # ---- II OUR FAMILY
 "b1": [V("173", 64, 5.0, fit_x="r")],
 "b2": [V("206", 109, 4.0, big=("CBS NEWS REPORTED", "FOUNDED\n1965", "the charging announcement says only: the 1960s")), V("205", 405, 4.0), V("179", 386, 4.0), V("206", 800, 4.0)],
 "b3": [V("166", 2048, 4.5)],
 "b4": [V("164", 834, 5.2, big=("COURT PAPERS · DEC. 2003", "BLOOD IN,\nBLOOD OUT", "prosecutors' phrase for lifelong membership")), V("179", 1282, 5.1)],
 "b5": [G("map_pb", 4.4, z=1.15, fx=.35, fy=.2, z0=1.0), V("213", 3239, 4.3), V("214", 73, 4.4)],
 "b6": [V("214", 152, 4.1, big=("FEDERAL COURT · CBS", "22½ HOURS\nA DAY", "in windowless cells")), V("214", 299, 4.1)],
 "b7": [V("214", 221, 5.3)],
 "b8": [V("214", 122, 3.8), V("212", 549, 3.8), G("q_gruel", 5.6, z=1.08), V("179", 563, 3.9)],
 "b9": [V("173", 371, 5.6, big=("CBS REPORTED", "LINES BRAIDED\nFROM TORN SHEETS", "forty feet long")), V("164", 805, 5.6, big=("SLIPS CALLED", "WILAS", "smuggled in things like a Thanksgiving card")), V("179", 952, 5.8, big=("ALSO IN", "FAKE COURT\nPAPERS", "with coded instructions in the body"))],
 # ---- III THE FIRST COLLAPSE
 "d1": [V("177", 108, 4.1, fit_x="r")],
 "d2": [V("196", 117, 3.6, big=("LATE 1990S", "OPERATION\nBLACK WIDOW", "a tip about rising gang violence reached Santa Rosa detectives")), V("194", 279, 3.5), V("165", 766, 3.5)],
 "d3": [V("201", 1229, 3.5), V("194", 614, 3.5), V("180", 426, 3.6)],
 "d4": [V("211", 1618, 5.1, big=("2004", "FIVE LEADERS\nPLEAD GUILTY", "all five got federal life sentences")), V("165", 93, 5.1)],
 "d5": [V("203", 737, 3.0), V("212", 197, 3.1)],
 "d6": [V("190", 53, 4.9), V("184", 368, 4.9), V("190", 232, 5.0)],
 "d7": [V("214", 319, 5.3)],
 # ---- IV THE ONLY GENERAL
 "e1": [V("00003", 498, 5.1, fit_x="r")],
 "e2": [V("214", 113, 4.1), V("212", 72, 4.1)],
 "e3": [V("214", 211, 5.2, big=("2007", "A NEW\nCONSTITUTION", "copies intercepted at Pelican Bay, per the Herald")), V("203", 850, 5.2)],
 "e4": [V("212", 404, 3.3), V("203", 964, 3.3)],
 "e5": [V("165", 1250, 4.5, big=("2008 HERALD · 2024 JURY", "JAMES \"CONEJO\"\nPEREZ", "the articles don't say whether it's the same man")), V("180", 932, 4.5), V("211", 1907, 4.5), V("203", 1115, 4.3)],
 "e6": [G("map_chino", 4.8, z=1.2, fx=.62, fy=.8, z0=1.0), V("194", 388, 3.8), V("205", 299, 4.0), V("201", 1304, 3.6)],
 "e7": [V("173", 243, 4.0), V("214", 103, 3.8), G("q_auten", 4.8, z=1.07)],
 "e8": [V("211", 1730, 4.9)],
 "e9": [G("doc_gap", 5.6, z=1.08, fy=.45), V("205", 758, 3.2), V("179", 61, 3.3)],
 "e10": [V("212", 342, 4.6, big=("HIS AGE", "73 → 76", "at charging, 2021 · at trial, 2024")), V("203", 813, 4.6)],
 # ---- V FIVE FINDINGS
 "f1": [V("201", 1304, 3.2, fit_x="r")],
 "f2": [V("180", 363, 4.5, big=("THE INDICTMENT ALLEGES", "14 PEOPLE", "targeted for murder, April 2013 to July 2019")), V("211", 487, 4.6)],
 "f3": [V("180", 395, 4.3), V("165", 93, 4.4)],
 "f4": [V("211", 2084, 5.6, big=("FINDING 1 OF 5 · 2015", "LORENZO \"LENCHO\"\nGUZMAN", "conspiracy to murder"))],
 "f5": [V("180", 774, 5.3, big=("FINDING 2 OF 5 · 2019", "JOHN \"SHANKS\"\nREYNA", "conspiracy to murder"))],
 "f6": [V("165", 951, 6.1, big=("FINDING 3 OF 5 · 2015", "ANTONIO \"SOMBRAS\"\nVILLAGRANA", "attempted murder"))],
 "f7": [V("196", 50, 5.4, big=("FINDING 4 OF 5 · 2016", "JOHN \"KNOCKERS\"\nMUZQUIZ", "attempted murder"))],
 "f8": [V("203", 661, 4.7, big=("FINDING 5 OF 5 · 2019", "MATT ROCHA", "attempted murder"))],
 "f9": [G("doc_five", 5.8, z=1.08, fy=.5)],
 "f10": [V("00003", 896, 5.0)],
 "f11": [G("map_kings", 4.8, z=1.15, fx=.5, fy=.55, z0=1.0), V("180", 869, 5.5), V("194", 1172, 5.5)],
 "f12": [G("doc_kings", 5.2, z=1.07), V("201", 1077, 4.0), V("212", 674, 4.1)],
 "f13": [G("doc_removal", 5.6, z=1.07, fy=.5), V("179", 1118, 5.6), V("205", 123, 5.7)],
 "f14": [V("00003", 1295, 5.8), V("203", 1002, 5.9)],
 # ---- VI FIVE YEARS OF LISTENING
 "g1": [V("177", 158, 3.5, fit_x="r"), V("194", 614, 3.6)],
 "g2": [V("165", 1213, 5.4, big=("THE OPERATION", "QUIET STORM", "five years of FBI investigation, officials said"))],
 "g3": [G("tl_case", 5.4, z=1.05), V("180", 426, 5.3)],
 "g4": [V("201", 1229, 3.0), G("q_hinds", 6.5, z=1.08), V("194", 1246, 2.6)],
 "g5": [G("doc_charge", 5.5, z=1.1, fx=.5, fy=.55), V("212", 404, 4.4), V("203", 548, 4.3)],
 "g6": [G("org", 4.5, z=1.12, fx=.8, fy=.38, z0=1.0), V("179", 101, 3.9)],
 # ---- VII THE TRIAL
 "h1": [V("212", 197, 3.3, fit_x="r")],
 "h2": [V("194", 241, 6.1, big=("COURT DOCKET", "3 MOTIONS\nTO COMPEL", "discovery, 2023 to early 2024")), V("177", 124, 6.1)],
 "h3": [V("201", 588, 4.7, big=("JURY SELECTION", "JUNE 7, 2024", "judge denied Perez's request to delay, May 2024")), V("203", 1040, 4.7)],
 "h4": [V("180", 900, 4.4, big=("PROSECUTORS", "50+ WITNESSES", "and dozens of wiretapped calls")), V("211", 3149, 4.4)],
 "h5": [V("214", 132, 5.3), V("212", 508, 5.4)],
 "h6": [V("165", 802, 5.7, big=("OCT. 2, 2024", "FOUR LEADERS\nCONVICTED", "racketeering conspiracy")), V("201", 1266, 5.7, big=("THE GENERALS", "CERVANTES\nAND PEREZ", "")), V("194", 1060, 5.7, big=("INNER COUNCIL", "FRANCO \"PUPPET\"\nSOLORIO \"CAPONE\"", ""))],
 "h7": [G("doc_verdict", 5.5, z=1.08), V("212", 653, 5.5), V("180", 1090, 5.6)],
 "h8": [G("num7", 5.6, z=1.05)],
 "h9": [V("180", 79, 3.4, fit_x="r"), G("q_boersch", 5.0, z=1.08), V("203", 18, 2.0)],
 # ---- VIII TEN YEARS
 "i1": [V("165", 55, 3.8, fit_x="r"), V("212", 134, 4.3, big=("JUNE 17, 2025 · OAKLAND", "SENTENCING", "Judge Yvonne Gonzalez Rogers"))],
 "i2": [G("bars_sent", 6.5, z=1.05, fy=.48), V("180", 1122, 4.8)],
 "i3": [V("194", 1135, 4.1), V("201", 170, 4.1), V("211", 2262, 4.2)],
 "i4": [V("203", 699, 6.1, big=("LOOK AT THE PATTERN", "THE TWO OLDEST,\nTHE SHORTEST", "120 months each · the release gives no reason")), V("212", 425, 6.1)],
 "i5": [V("196", 16, 6.5), G("num40", 5.6, z=1.05), V("180", 1027, 4.2)],
 "i6": [V("165", 1026, 7.6, big=("U.S. ATTORNEY MISSAKIAN", "\"TOUCHED EVERY\nCOUNTY IN THE\nBAY AREA\"", "the community is now safer as a result")), V("211", 2872, 7.8)],
 "i7": [V("212", 634, 3.6), G("q_virm", 6.3, z=1.07), V("180", 1090, 4.2)],
 # ---- CLOSE
 "j1": [V("214", 160, 3.9, fit_x="r")],
 "j2": [G("tl_early", 6.5, z=1.05), V("214", 73, 5.5), V("212", 632, 6.2)],
 "j3": [G("tl_dates", 6.0, z=1.05), V("194", 18, 4.0), V("203", 18, 4.1)],
 "j4": [V("212", 134, 5.1), V("214", 93, 5.1), V("205", 511, 5.1)],
 "j5": [V("213", 3239, 5.5, big=("WHAT THE RECORD GIVES", "A NICKNAME.\nAN OFFICE.\nFIVE FINDINGS.", "and one number: 120 months")), V("214", 211, 5.5)],
 "j6": [V("180", 584, 5.1), V("173", 448, 5.1), V("179", 1403, 5.1)],
 "j7": [V("190", 1126, 4.4), G("end", 4.5, z=1.05)],
}
# dedupe: the same clip moment is never used twice (shift later uses by 11 s)
_seen = {}
for _k in S:
    _L = []
    for _sh in S[_k]:
        if _sh[0].startswith("g:"): _L.append(_sh); continue
        ss = _sh[1]
        while any(abs(ss - x) < 9 for x in _seen.get(_sh[0], [])): ss += 11
        _seen.setdefault(_sh[0], []).append(ss); _L.append((_sh[0], ss, _sh[2]))
    S[_k] = _L
SHOTS = S
