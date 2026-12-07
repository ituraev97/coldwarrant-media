# builds episode.py from script_lines.py + shot plan (CASE FILE 041)
import json, math
exec(open('script_lines.py').read())
sp=[x for x in L if not x[0].startswith("CH")]
chap_before={}; k=0
for x in L:
    if x[0].startswith("CH"): chap_before[k]=x[0].split(" ",1)[1]
    else: k+=1
ROM=["I","II","III","IV","V","VI","VII","VIII"]
FF=lambda s:s+" · FILE FOOTAGE, NOT THIS CASE"
NP={"crop":"660:1080:630:0","fit":1,"fit_h":1000}      # 9:16 video pillarboxed inside 16:9
DM={"fit":1,"fit_h":1040}
C9={"crop":"iw:ih*0.83:0:0"}                           # cut burned-in Spanish subtitles
NPS="VIA NEW YORK POST · BUKELE VIDEO, MARCH 2025"
F24="SOURCE: FRANCE 24"
UV="SOURCE: N+ · UNIVISION"
POOL={
 # Bukele video of the March 2025 arrivals (NY Post copy)
 "B":[("nypost_flight25_1",5,58,"ARRIVAL IN EL SALVADOR, MARCH 2025 · VIA NEW YORK POST",NP)],
 "B2":[("nypost_flight25_2",1,18,"CONVOY TO THE PRISON, MARCH 2025 · "+NPS.split(" · ")[0],NP),("nypost_flight25_1",62,88,"CONVOY TO THE PRISON, MARCH 2025 · VIA NEW YORK POST",NP)],
 "PR":[("nypost_flight25_2",19,58,"ARRIVAL AT THE PRISON, MARCH 2025 · VIA NEW YORK POST",NP),("nypost_flight25_2",60,88,"INSIDE THE PRISON, MARCH 2025 · VIA NEW YORK POST",NP)],
 # France 24 explainer clip
 "FA":[("f24_flights25",37,56,"EL SALVADOR, MARCH 2025 · "+F24,{}),("f24_flights25",0,13,"EL SALVADOR, MARCH 2025 · "+F24,{}),("f24_flights25",58,63,"EL SALVADOR, MARCH 2025 · "+F24,{})],
 "RUB":[("f24_flights25",15,33,"SOURCE: SECRETARY RUBIO ON X, MARCH 16, 2025 · VIA FRANCE 24",{})],
 "WH":[("f24_flights25",64,69,"FILE FOOTAGE · WASHINGTON · "+F24,{}),("f24_flights25",73,90,"FILE FOOTAGE · PRESIDENT TRUMP · "+F24,{})],
 # Univision explainer (burned-in Spanish subs cropped off)
 "N1":[("nplus_juicio25_1",5,13,UV+" · DOJ DOCUMENTS",C9),("nplus_juicio25_1",50,63,UV+" · MS-13 GRAPHICS",C9)],
 "NJ":[("nplus_juicio25_1",21,32,UV+" · PRISON IN EL SALVADOR",C9),("nplus_juicio25_1",60,70,UV+" · PRISON IN EL SALVADOR",C9),("nplus_juicio25_1",74,84,UV+" · CECOT PRISON",C9)],
 "CR":[("nplus_juicio25_1",0,4,"ELMER CANALES-RIVERA, CALLED CROOK · "+UV,C9),("nplus_juicio25_1",63,68,"ELMER CANALES-RIVERA · "+UV,C9)],
 "N2D":[("nplus_juicio25_2",25,29,UV+" · JOHN DURHAM",C9),("nplus_juicio25_2",30,40,UV+" · JOINT TASK FORCE VULCAN",C9)],
 "N2T":[("nplus_juicio25_2",40,48,"SOURCE: U.S. TREASURY RELEASE, DEC. 2021 · VIA "+UV.split(": ")[1],C9),("nplus_juicio25_2",48,53,"OSIRIS LUNA MEZA AND CARLOS MARROQUIN · "+UV.split(": ")[1],C9)],
 "N2B":[("nplus_juicio25_2",4,9,"PRESIDENT BUKELE · "+UV,C9),("nplus_juicio25_2",10,18,"SAN SALVADOR · "+UV,C9)],
 "MDC":[("nplus_juicio25_2",55,63,UV+" · U.S. DEPARTMENT OF JUSTICE",C9),("nplus_juicio25_2",63,72,"BROOKLYN DETENTION CENTER · "+UV,C9)],
 # Houston arrest news graphics (static)
 "KH":[("khou_arrest24",10,15,"SOURCE: KHOU 11 HOUSTON · JUNE 2024",{}),("khou_arrest24",24,29,"SOURCE: KHOU 11 HOUSTON · JUNE 2024",{})],
 "KE":[("kens_arrest24",5,10,"SOURCE: KENS 5 SAN ANTONIO · JUNE 2024",{}),("kens_arrest24",18,23,"SOURCE: KENS 5 SAN ANTONIO · JUNE 2024",{})],
 # Veterano de Tribus
 "VT":[("ksbw_veterano",1,7,"FBI TEN MOST WANTED POSTER · SOURCE: KSBW",{}),("abc6_veterano",9,14,"FBI MOST WANTED, IN CUSTODY · SOURCE: 6ABC",{"crop":"iw:ih*0.88:0:0"}),("ksbw_veterano",12,18,"FBI TEN MOST WANTED POSTER · SOURCE: KSBW",{})],
 # 2012 truce and old negotiations (Al Jazeera, Noticias.es)
 "TR":[("aj_truce12",9,24,FF("EL SALVADOR GANG TRUCE, 2012 · VIA AL JAZEERA")+"",{"lab":1}),("aj_truce12",25,41,FF("EL SALVADOR GANG TRUCE, 2012 · VIA AL JAZEERA"),{"lab":1})],
 "TN":[("noticias_pactos25",2,14,FF("2012 TRUCE MEETING · VIA ES NOTICIAS"),{"lab":1}),("noticias_pactos25",30,52,FF("2012 TRUCE MEETING · VIA ES NOTICIAS"),{"lab":1}),("noticias_pactos25",57,72,FF("GANGS IN EL SALVADOR · VIA ES NOTICIAS"),{"lab":1})],
 "MT":[("f24_masstrial26",0,19,"SOURCE: FRANCE 24 · EL SALVADOR, 2026",{}),("f24_masstrial26",20,34,"SOURCE: FRANCE 24 · EL SALVADOR, 2026",{}),("f24_masstrial26",47,60,"SOURCE: FRANCE 24 · EL SALVADOR, 2026",{})],
 "DC":[("dm_cecot25_1",0,13,"CECOT PRISON, EL SALVADOR · VIA DAILY MAIL",DM),("dm_cecot25_1",34,44,"CECOT PRISON, EL SALVADOR · VIA DAILY MAIL",DM),("dm_cecot25_1",72,84,"CECOT PRISON, EL SALVADOR · VIA DAILY MAIL",DM)],
 # DVIDS public-domain file footage
 "AP":[("893790",10,28,FF("ICE REMOVAL FLIGHT, 2023"),{"lab":1}),("893790",28,62,FF("ICE REMOVAL FLIGHT, 2023"),{"lab":1}),("893790",64,96,FF("ICE REMOVAL FLIGHT, 2023"),{"lab":1}),("911054",5,27,FF("ICE FLIGHT, JAN. 2024"),{"lab":1}),("910210",5,29,FF("ICE FLIGHT, JAN. 2024"),{"lab":1}),("906697",9,45,FF("ICE FLIGHT, DEC. 2023"),{"lab":1}),("910612",6,38,FF("ICE FLIGHT, JAN. 2024"),{"lab":1})],
 "HA":[("773334",1,44,FF("GEORGE BUSH AIRPORT, HOUSTON, 2020 · CBP"),{"lab":1}),("773334",49,70,FF("GEORGE BUSH AIRPORT, HOUSTON, 2020 · CBP"),{"lab":1})],
 "DT":[("933840",23,46,FF("IMMIGRATION DETENTION FACILITY, 2023"),{"lab":1})],
 "NC":[("nplus_juicio25_2",70,75,"SOURCE: N+ · SECRETARY OF STATE RUBIO",C9),("nplus_juicio25_2",80,90,UV+" · PRISON IN EL SALVADOR",C9)],
 "FB":[("976957",10,64,FF("FBI FIELD OFFICE, HONOLULU"),{"lab":1})],
 "FJ":[("959386",19,28,FF("FBI COUNTERTERRORISM OFFICIAL, APRIL 2025"),{"lab":1}),("959386",33,52,FF("FBI COUNTERTERRORISM OFFICIAL, APRIL 2025"),{"lab":1})],
 "HS":[("935188",10,28,FF("HSI SPECIAL AGENT IN CHARGE, 2024"),{"lab":1})],
 "MR":[("1007008",1,24,FF("U.S. AND SALVADORAN MARINES, 2026"),{"lab":1}),("1007008",58,66,FF("U.S. AND SALVADORAN MARINES, 2026"),{"lab":1}),("1005359",20,40,FF("U.S. AND SALVADORAN MARINES, 2026"),{"lab":1})],
}
STRIDE={k:4.3 for k in POOL}
STRIDE.update({"HA":4.2,"DT":4.2,"NC":4.2,"B":4.2,"B2":4.2,"PR":4.2,"RUB":6.0,"KH":5.0,"KE":5.0,"VT":5.0,"CR":4.0,"AP":4.2,"FB":4.2,"FJ":5.0,"HS":5.0,"MR":4.2})
FALL={"B":["B2","PR","FA","DC"],"B2":["B","PR","FA"],"PR":["DC","FA","B2","MT"],"FA":["B","B2","PR"],"RUB":["FA"],"WH":["FA","MR"],
 "N1":["NJ","N2D","FB"],"NJ":["N1","PR","DC"],"CR":["N1"],"N2D":["N2B","N1"],"N2T":["N1","N2D"],"N2B":["N2D","N1"],"MDC":["DT","FB","N1","AP"],
 "KH":["KE","HA","FB","AP"],"KE":["KH","HA","FB"],"HA":["FB","AP","DT"],"DT":["HA","FB"],"NC":["N2B","N1"],"VT":["N1"],"TR":["TN","NJ"],"TN":["TR","NJ"],"MT":["DC","PR","NJ"],"DC":["PR","NJ","MT"],
 "AP":["FB","MR","B2"],"FB":["AP","MDC","FJ"],"FJ":["FB","HS","N1"],"HS":["FB","FJ"],"MR":["AP","FB"]}
cur={}
def nxt(t):
    pool=POOL[t]; i=cur.get(t+"_i",0); cur[t+"_i"]=i+1
    for tr in range(len(pool)):
        c,a,b,lab,op=pool[(i+tr)%len(pool)]
        k=c+str(a); p=cur.get(k,a); st=STRIDE[t]
        if p+st<=b: cur[k]=p+st; return c,p,lab,op
    return None
PLAN={
0:"B B2",1:"B PR",2:"KH CR HA",3:"B2 g:q_durham",4:"PR B",5:"B g:title",
6:"TR",7:"TN g:doc_board",8:"TR",9:"g:num14 N1",10:"g:q_rosen FJ",11:"FJ N1",12:"g:num600 FB",13:"FB",14:"TN g:doc_names",15:"N1 FB",
16:"TR",17:"TN",18:"NJ",19:"HA KH HA",20:"HA KE",21:"HS FB",22:"MDC",23:"MDC",
24:"HA N1",25:"N1 FB",26:"MDC",27:"TN",28:"TR",29:"N2B",30:"N2T",31:"N2T",32:"CR N1",33:"N2B NC",34:"N2D",35:"g:tl_case N2D",
36:"FJ N1",37:"g:q_mayorga RUB",38:"WH NC",39:"N1 FB",40:"N1 AP",41:"g:num9mo AP",42:"B",43:"B2 RUB",44:"MR",
45:"AP",46:"VT",47:"VT FB",48:"VT FB",49:"g:doc_two2",
50:"AP",51:"N1",52:"FB",53:"MDC",54:"g:q_azrack MDC",55:"FB",56:"MDC",57:"g:q_why AP",58:"N1 FB",59:"MDC",60:"FB",61:"AP",62:"N2D",
63:"MT",64:"g:num485 MT",65:"MT NJ",66:"MT",67:"g:q_hrw DC",68:"NJ",69:"MDC FB",70:"B2",71:"PR",72:"g:end B",73:"FA"}
GW={"title":4.4,"end":5.5,"q_rosen":6.0,"q_durham":5.5,"q_mayorga":6.0,"q_azrack":7.5,"q_why":6.5,"q_hrw":5.5,"num600":5.5,"num14":5.0,"num9mo":5.0,"num485":5.0,"doc_board":6.5,"doc_names":6.5,"doc_two":6.5,"tl_case":8.0}
# doc_two used once: line 49 shows it (key reuse is fine; line 24 uses plain footage instead)
PLAN[49]="g:doc_two"
DD=[("twenty twenty-five","2025"),("twenty twenty-four","2024"),("twenty twenty-three","2023"),("twenty twenty-one","2021"),("twenty twenty-two","2022"),("twenty twenty-six","2026"),("twenty twenty","2020"),("twenty twelve","2012"),("nineteen eighties","1980s"),("two thousand two","2002"),("twenty nineteen","2019"),("six hundred thousand dollars","$600,000"),("twenty thousand dollars","$20,000"),("three million dollars","$3 million"),("four hundred eighty-five","485"),("four hundred forty-four","444"),("fourteen thousand","14,000"),("two hundred fifty","250"),("fifty percent","50%"),("March fifteenth","March 15"),("March eleventh","March 11"),("March seventeenth","March 17"),("March nineteenth","March 19"),("January fourteenth","January 14"),("February twenty-third","February 23"),("June ninth","June 9"),("April first","April 1"),("July sixteenth","July 16"),("July twenty-fourth","July 24"),("Twenty-three","23"),("twenty-three","23"),("forty years","40 years"),("fourteen","14"),("thirteen","13"),("nine","9"),("six","6")]
DIS=DD
LINES=[]
for i,x in enumerate(sp):
    text,gap,speed,tone,_=x
    gap=round(max(0.6,gap+[-0.2,-0.1,0.0,0.1,0.2,-0.15,0.05,0.15,-0.05][i%9]),2)
    toks=PLAN[i].replace("g:"," g:").split(); ts=[]
    for t in toks: ts.append(t)
    span=len(text.split())/2.45+gap*0.8+0.4
    gsum=sum(GW[t[2:]] for t in ts if t.startswith("g:")); nf=sum(1 for t in ts if not t.startswith("g:"))
    need=max(0,math.ceil((span-gsum)/5.2)-nf)
    pad=next((t for t in ts if not t.startswith("g:")),"FB")
    ts+=[pad]*need
    shots=[]
    for t in ts:
        if t.startswith("g:"):
            kk=t[2:]; shots.append(("g:"+kk,0,{"w":GW[kk],"z":1.07,"fx":.5,"fy":.5,"intro":True}))
        else:
            r=nxt(t)
            if r is None:
                for fb in FALL.get(t,[]):
                    r=nxt(fb)
                    if r: break
            if r is None:
                for fb in POOL:
                    r=nxt(fb)
                    if r: break
            if r is None: raise SystemExit("pool exhausted at line %d (%s)"%(i,t))
            c,ss,lab,op=r
            o={"w":4.6,"src":lab}; o.update(op)
            if o.get("lab"): o.pop("src")
            shots.append((c,round(ss,1),o))
    LINES.append((text,shots,{"gap":gap,"speed":speed,"tone":tone,"id":f"l{i:02d}"}))
CHAP={f"l{i:02d}":(ROM[n],t.upper()) for n,(i,t) in enumerate(sorted(chap_before.items()))}
META={"case":"041","label":"MS-13","title":"MS-13 Leader Charged With Terrorism, Then Sent Back","imgs":{},"mute_nat":[],"credit":"Footage: news excerpts via New York Post, France 24, Univision/N+, Al Jazeera, KHOU, KENS, KSBW, 6abc, Daily Mail, ES Noticias (short excerpts, commentary); U.S. DVIDS file footage (public domain)","chap":CHAP,"reveals":["l00","l72"],"amb":{}}
open("episode.py","w").write("LINES = "+repr(LINES)+"\nDISPLAY = "+repr(DIS)+"\nMETA = "+repr(META)+"\n")
import collections
cnt=collections.Counter(s[0] for l in LINES for s in l[1]); print(len(LINES),sum(cnt.values()),dict(cnt.most_common(30)))
