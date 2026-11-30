# builds episode.py (LINES, DISPLAY, META) from script_lines.py + shot plan
import json, math
exec(open('script_lines.py').read())
sp=[x for x in L if not x[0].startswith("CH")]
chap_before={}  # spoken index -> chapter label
k=0
for x in L:
    if x[0].startswith("CH"): chap_before[k]=x[0].split(" ",1)[1]
    else: k+=1
ROM=["I","II","III","IV","V","VI","VII"]
CAP="SOURCE: MEXICAN DEFENSE SECRETARIAT, VIA "
POOL={
 "B":[("ap_bodycam",4,20,CAP+"AP"),("nypost_bodycam",4,50,CAP+"NEW YORK POST"),("ap_bodycam",30,44,"SOURCE: AP · GUASAVE · NOV. 22"),("nypost_bodycam",57,72,CAP+"NEW YORK POST"),("polsat_scenes",57,63,CAP+"POLSAT NEWS"),("nypost_bodycam",72,88,CAP+"NEW YORK POST")],
 "P":[("tele_death",39,51,"SOURCE: MEXICAN GOVERNMENT PRESS CONFERENCE · TELEMUNDO"),("tele_death",21,30,"SOURCE: MEXICAN ATTORNEY GENERAL'S OFFICE · TELEMUNDO"),("polsat_scenes",51,57,"SOURCE: MEXICAN GOVERNMENT PRESS CONFERENCE · POLSAT NEWS"),("polsat_scenes",81,90,"SOURCE: MEXICAN PRESIDENT'S PRESS CONFERENCE · POLSAT NEWS")],
 "F":[("polsat_scenes",63,72,"SOURCE: POLSAT NEWS · SINALOA, NOV. 20"),("nypost_bodycam",6,9,"SOURCE: NEW YORK POST")],
 "A":[("801787",1,35,"U.S. MARINES AIR ASSAULT TRAINING · NOT THIS RAID"),("150701",3,70,"U.S. ARMY AIR ASSAULT TRAINING · NOT THIS RAID"),("597965",4,60,"CBP AIR AND MARINE BLACK HAWK · NOT THIS RAID"),("959242",14,80,"U.S. AIR FORCE UH-60 BLACK HAWK · NOT THIS RAID"),("1014590",10,60,"U.S. ARMY HELICOPTER OPERATIONS · NOT THIS RAID"),("998143",20,150,"U.S. COAST GUARD HELICOPTER SQUADRON · NOT THIS RAID"),("588102",10,100,"U.S. ARMY BLACK HAWK OPERATIONS · NOT THIS RAID"),("593623",16,60,"U.S. ARMY BLACK HAWK · NOT THIS RAID")],
 "S":[("917814",2,98,"CBP FENTANYL SEIZURE B-ROLL · NOT THIS CASE"),("893911",12,60,"CBP FENTANYL SEIZURE B-ROLL · NOT THIS CASE")],
 "D":[("986402",1,70,"U.S. ARMY DRONE OPERATIONS · NOT THIS RAID")],
}
CASE={"B","P","F"}
STRIDE=4.0
cur={}
def nxt(t):
    # round-robin windows across the clips of a pool, sequential per clip
    pool=POOL[t]; i=cur.get(t+"_i",0); cur[t+"_i"]=i+1
    for tr in range(len(pool)):
        c,a,b,lab=pool[(i+tr)%len(pool)]
        p=cur.get(c,a)
        if p+STRIDE<=b: cur[c]=p+STRIDE; return c,p,lab
    return None
PLAN={0:"BB",1:"AF",2:"B",3:"B",4:"B",5:"g:q_blanche",6:"Bg:title",7:"g:num44 A",8:"g:doc_gap",9:"A",10:"A",11:"AD",12:"PA",13:"g:doc_where",
14:"A",15:"g:tl_us",16:"A",17:"SA",18:"g:num5m A",19:"A",20:"g:doc_counts S",21:"D",22:"A",23:"A",24:"DA",25:"D",26:"A",27:"g:q_gordon A",
28:"g:num4",29:"P B",30:"g:tl_det",31:"A",32:"A",33:"D",34:"AB",35:"P F",36:"AB",37:"A",38:"AF",39:"A",40:"B",41:"BBB",42:"B",43:"S",
44:"F",45:"g:tl_cost P",46:"A",47:"F",48:"P",49:"g:q_patel A",50:"A",51:"B",52:"P",53:"P",54:"P",55:"g:doc_mx",56:"A",
57:"A",58:"g:doc_known A",59:"FA",60:"AD",61:"A",62:"Bg:end"}
GW={"title":4.4,"num44":4.5,"doc_gap":5.5,"doc_where":5.5,"tl_us":6.0,"num5m":4.0,"doc_counts":6.0,"q_gordon":4.5,"q_blanche":6.5,"q_patel":5.0,"num4":4.5,"tl_det":6.0,"tl_cost":6.0,"doc_mx":6.0,"doc_known":6.0,"end":4.5}
DIS=[("fourteen military aircraft","14 military aircraft"),("three hundred sixty-one","361"),("November twentieth, two thousand twenty-six","Nov. 20, 2026"),("twenty twenty-five","2025"),("twenty-twenty","2020"),("twenty-twelve","2012"),("twenty-thirteen","2013"),("twenty-nineteen","2019"),("twenty-fourteen","2014"),("twenty-fifteen","2015"),("twenty-eleven","2011"),("twenty-six","2026"),("five million dollars","$5 million"),("forty-four","44"),("five hundred thirty-three","533")]
LINES=[]
for i,x in enumerate(sp):
    text,gap,speed,tone,_=x
    shots=[]; toks=PLAN[i].replace("g:"," g:").split()
    ts=[]
    for t in toks:
        if t.startswith("g:"): ts.append(t)
        else: ts+=list(t)
    span=len(text.split())/2.45+gap*0.8+0.4
    gsum=sum(GW[t[2:]] for t in ts if t.startswith("g:"))
    nf=sum(1 for t in ts if not t.startswith("g:"))
    need=max(0,math.ceil((span-gsum)/5.0)-nf)
    pad=next((t for t in ts if not t.startswith("g:")),"A")
    ts+= [pad]*need
    for t in ts:
        if t.startswith("g:"):
            k=t[2:]; shots.append(("g:"+k,0,{"w":GW[k],"z":1.07,"fx":.5,"fy":.5,"intro":True}))
        else:
            r=nxt(t)
            if r is None:
                for fb in {'P':'BA','F':'BA','B':'AD','S':'AD','D':'A','A':'DS'}[t]:
                    r=nxt(fb)
                    if r: break
            if r is None: raise SystemExit('pool exhausted at line %d'%i)
            c,ss,lab=r
            o={"w":4.6,"src":lab,"crop":"iw:ih*0.80:0:ih*0.06"} if t in CASE else {"w":4.6,"src":lab,"lab":1}
            if t in CASE: o["lab"]=0; o.pop("lab")
            shots.append((c,round(ss,1),o))
    o={"gap":gap,"speed":speed,"tone":tone,"id":f"l{i:02d}"}
    LINES.append((text,shots,o))
CHAP={f"l{i:02d}":(ROM[n],t.upper()) for n,(i,t) in enumerate(sorted(chap_before.items()))}
META={"case":"035","label":"CHAPO ISIDRO","title":"Chapo Isidro: Inside the Raid on an FBI Ten Most Wanted Fugitive","imgs":{},"mute_nat":[],"credit":"Footage: Mexican Defense Secretariat via AP / New York Post / Telemundo / Polsat News (short excerpts, commentary); U.S. DVIDS file footage (public domain)","chap":CHAP,"reveals":["l27","l49"],"amb":{}}
open("episode.py","w").write("LINES = "+repr(LINES)+"\nDISPLAY = "+repr(DIS)+"\nMETA = "+repr(META)+"\n")
# stats
import collections
n=sum(len(l[1]) for l in LINES); print("lines",len(LINES),"shots",n, "chap",CHAP)
