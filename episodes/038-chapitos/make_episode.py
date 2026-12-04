# builds episode.py from script_lines.py + shot plan (CASE FILE 038)
import json, math
exec(open('script_lines.py').read())
sp=[x for x in L if not x[0].startswith("CH")]
chap_before={}; k=0
for x in L:
    if x[0].startswith("CH"): chap_before[k]=x[0].split(" ",1)[1]
    else: k+=1
ROM=["I","II","III","IV","V","VI","VII","VIII"]
FF=lambda s:s+" · FILE FOOTAGE, NOT THIS CASE"
CB={"crop":"iw:ih*0.84:0:0"}; CN={"crop":"iw:ih*0.80:0:0"}; CI={"crop":"iw:ih*0.82:0:0"}
CBS19="SOURCE: CBS NEWS · OCT. 2019"; ABC19="SOURCE: ABC NEWS · OCT. 2019"; NBC19="SOURCE: NBC NEWS · OCT. 2019"
N23="SOURCE: NBC NEWS · JAN. 2023"; R23="SOURCE: REUTERS · JAN. 2023"; A7="SOURCE: ABC7 CHICAGO · 2023"; INQ="SOURCE: VIA INQUIRER.NET · 2023"
POOL={
 "C":[("cbs_culiacanazo1",4,16,CBS19+" · CULIACAN",CB),("abc_culiacanazo19",24,47,ABC19+" · CULIACAN",CN),("cbs_culiacanazo1",20,33,CBS19+" · CULIACAN",CB),("nbc_culiacanazo19",0,16,NBC19+" · CULIACAN",CN),("cbs_culiacanazo2",36,47,CBS19+" · CULIACAN",CB),("cbs_culiacanazo1",58,72,CBS19+" · CULIACAN",CB),("nbc_culiacanazo19",30,48,NBC19+" · CULIACAN",CN),("cbs_culiacanazo2",74,89,CBS19+" · CULIACAN",CB),("abc_culiacanazo19",6,15,ABC19+" · CULIACAN",CN),("nbc_culiacanazo19",62,71,NBC19+" · CULIACAN",CN),("cbs_culiacanazo1",80,89,CBS19+" · CULIACAN",CB)],
 "M":[("cbs_culiacanazo1",34.5,38,"PHOTO OF OVIDIO GUZMAN LOPEZ · VIA CBS NEWS",CB),("nbc_culiacanazo19",18,21.8,"PHOTO OF OVIDIO GUZMAN LOPEZ · VIA NBC NEWS",CN),("cbs_culiacanazo2",48.5,52,"PHOTO OF OVIDIO GUZMAN LOPEZ · VIA CBS NEWS",CB),("abc7_flown_chi23",18,23,"PHOTO OF OVIDIO GUZMAN LOPEZ · VIA ABC7 CHICAGO",CN),("abc7_flown_chi23",32,36,"PHOTO OF OVIDIO GUZMAN LOPEZ · VIA ABC7 CHICAGO",CN)],
 "P":[("cbs_culiacanazo1",40.2,45,"EL CHAPO BOOKING PHOTO, 2016 · VIA CBS NEWS",CB),("cbs_culiacanazo2",56.3,61,"EL CHAPO BOOKING PHOTO, 2016 · VIA CBS NEWS",CB),("inquirer_extradite",32.2,37,"EL CHAPO, 2016 · VIA INQUIRER.NET",CI)],
 "H":[("abc7_notguilty23_1",56,61,"PHOTOS OF THE BROTHERS · VIA ABC7 CHICAGO",CN),("abc7_notguilty23_1",78,81,"PHOTOS OF THE BROTHERS · VIA ABC7 CHICAGO",CN)],
 "W":[("abc7_flown_chi23",76,80,"STATE DEPT. WANTED NOTICE, OVIDIO GUZMAN LOPEZ · VIA ABC7",CN),("inquirer_extradite",62,67,"STATE DEPT. WANTED NOTICE · VIA INQUIRER.NET",CI)],
 "A":[("cbs_raw_arrest23",2,44,"SOURCE: RAW VIDEO VIA CBS TEXAS · JAN. 2023",{"crop":"iw:ih*0.88:0:0"}),("abc7_notguilty23_1",84,87.5,A7+" · ARREST, JAN. 2023",CN)],
 "V":[("nbc_violence23_1",0,9,N23+" · CULIACAN",CN),("reuters_arrest23",10,19,R23+" · CULIACAN",{}),("nbc_violence23_2",4,11,N23+" · CULIACAN",CN),("reuters_arrest23",54,63,R23+" · CULIACAN",{}),("nbc_violence23_1",70,76,N23+" · CULIACAN",CN),("abc7_flown_chi23",4,12,A7+" · CULIACAN",CN),("inquirer_extradite",18,28,INQ+" · CULIACAN",CI)],
 "X":[("abc7_notguilty23_1",74,78,A7+" · OVIDIO'S FLIGHT TO CHICAGO, SEPT. 2023",CN),("abc7_notguilty23_1",54,56,A7+" · FEDERAL COURTHOUSE, CHICAGO",CN),("abc7_flown_chi23",24,28,A7+" · CHICAGO AIRPORT",CN),("abc7_notguilty23_1",42,46,A7+" · CHICAGO",CN)],
 "G":[("abc7_flown_chi23",42,47,"SOURCE: ATTORNEY GENERAL GARLAND · VIA ABC7 CHICAGO",CN),("inquirer_extradite",38,44,"SOURCE: DOJ STATEMENT, 2023 · VIA INQUIRER.NET",CI),("abc7_flown_chi23",48,55,"SOURCE: DOJ STATEMENT, 2023 · VIA ABC7 CHICAGO",CN)],
 "FP":[("abc7_flown_chi23",56,63,FF("FENTANYL PILLS · VIA ABC7 CHICAGO"),{"crop":"iw:ih*0.80:0:0","lab":1}),("abc7_flown_chi23",64,70,FF("FENTANYL PILLS · VIA ABC7 CHICAGO"),{"crop":"iw:ih*0.80:0:0","lab":1}),("inquirer_extradite",76,86,FF("FENTANYL EVIDENCE · VIA INQUIRER.NET"),{"crop":"iw:ih*0.82:0:0","lab":1})],
 "F":[("901080",10,200,FF("CBP SAN YSIDRO VEHICLE PRIMARY"),{"lab":1}),("989487",20,500,FF("CBP SAN YSIDRO"),{"lab":1}),("989488",10,125,FF("CBP K9 AND BOOTH OPERATIONS"),{"lab":1}),("664322",2,66,FF("U.S. GOVERNMENT PACKAGE INSPECTION"),{"lab":1}),("989485",10,165,FF("CBP MORNING OPERATIONS"),{"lab":1})],
}
CASE={"C","M","P","H","W","A","V","X","G"}
STRIDE={"C":4.4,"M":3.4,"P":3.6,"H":4.4,"W":4.0,"A":4.6,"V":4.4,"X":4.6,"G":4.6,"FP":4.6,"F":4.8}
cur={}
def nxt(t):
    pool=POOL[t]; i=cur.get(t+"_i",0); cur[t+"_i"]=i+1
    for tr in range(len(pool)):
        c,a,b,lab,op=pool[(i+tr)%len(pool)]
        k=c+str(a); p=cur.get(k,a); st=STRIDE[t]
        if p+st<=b: cur[k]=p+st; return c,p,lab,op
    return None
PLAN={0:"X C",1:"H M",2:"g:q_gordon",3:"g:doc_four",4:"A g:title",
5:"P P",6:"H M",7:"M",8:"H",9:"g:q_bessent",10:"FP F",11:"F",
12:"C",13:"C C",14:"M",15:"C C",16:"C*",17:"A A",18:"g:num29 V",19:"X V",
20:"G",21:"G X",22:"g:num28",23:"g:q_garland G",24:"W g:num10m",25:"H",
26:"V*",27:"g:tl_road",28:"G V*",29:"g:q_kid",30:"C*",31:"g:doc_gl",32:"X",
33:"C*",34:"V* C*",35:"g:num600 V*",36:"C* F",37:"g:tl_war",38:"V*",
39:"F",40:"C* F",41:"V* F",42:"C*",
43:"X",44:"g:num80 X",45:"X",46:"FP",47:"g:q_bondi",48:"X F",49:"g:doc_dates",50:"F",
51:"M",52:"H",53:"F",54:"V*",55:"F",56:"C*",57:"F",58:"P H",59:"H M",60:"g:end F"}
GW={"title":4.4,"end":5.5,"q_gordon":5.0,"q_bessent":6.0,"q_garland":7.0,"q_kid":4.5,"q_bondi":5.5,"num29":4.8,"num10m":5.0,"num80":4.8,"num28":4.5,"num600":6.0,"doc_four":6.5,"doc_gl":6.5,"doc_dates":7.0,"tl_road":8.0,"tl_war":7.5}
DD=[("twenty twenty-seven","2027"),("twenty twenty-six","2026"),("twenty twenty-five","2025"),("twenty twenty-four","2024"),("twenty twenty-three","2023"),("two thousand twenty-three","2023"),("two thousand sixteen","2016"),("twenty nineteen","2019"),("twenty fifteen","2015"),("twenty sixteen","2016"),("ten million dollars","$10 million"),("eighty million dollars","$80 million"),("five million for","$5 million for"),("twenty-nine","29"),("twenty-eight","28"),("six hundred","600"),("four thousand","4,000"),("one hundred eighty-seven","187"),("sixty-six","66"),("December first","December 1"),("December second","December 2"),("December seventh","December 7"),("April fourteenth","April 14"),("March first","March 1"),("July eleventh","July 11"),("July twenty-fifth","July 25"),("June ninth","June 9"),("January fifth","January 5"),("October seventeenth","October 17"),("November eleventh","November 11"),("November twenty-fourth","November 24"),("ten soldiers","10 soldiers"),("ten years","10 years"),("ten million","$10 million")]
DIS=DD
LINES=[]
for i,x in enumerate(sp):
    text,gap,speed,tone,_=x
    toks=PLAN[i].replace("g:"," g:").split(); ts=[]
    for t in toks:
        if t.startswith("g:"):
            if t!="g:end_dummy": ts.append(t)
        else: ts.append(t)
    span=len(text.split())/2.45+gap*0.8+0.4
    gsum=sum(GW[t[2:]] for t in ts if t.startswith("g:")); nf=sum(1 for t in ts if not t.startswith("g:"))
    need=max(0,math.ceil((span-gsum)/4.8)-nf)
    pad=next((t for t in ts if not t.startswith("g:")),"F")
    ts+=[pad]*need
    shots=[]
    for t in ts:
        if t.startswith("g:"):
            kk=t[2:]; shots.append(("g:"+kk,0,{"w":GW[kk],"z":1.07,"fx":.5,"fy":.5,"intro":True}))
        else:
            star=t.endswith("*"); tt=t.rstrip("*")
            r=nxt(tt)
            if r is None:
                for fb in {"C":"VAF","M":"HPF","P":"MHF","H":"MXF","W":"GHF","A":"VCF","V":"CAF","X":"HGF","G":"XHF","FP":"F","F":"FP"}[tt]:
                    r=nxt(fb)
                    if r: break
            if r is None: raise SystemExit("pool exhausted at line %d (%s)"%(i,t))
            c,ss,lab,op=r
            if star: lab=lab+" · ILLUSTRATIVE, NOT THE EVENT"; op={k:v for k,v in op.items()}
            o={"w":4.6,"src":lab}; o.update(op)
            if o.get("lab"): o.pop("src")
            shots.append((c,round(ss,1),o))
    LINES.append((text,shots,{"gap":gap,"speed":speed,"tone":tone,"id":f"l{i:02d}"}))
CHAP={f"l{i:02d}":(ROM[n],t.upper()) for n,(i,t) in enumerate(sorted(chap_before.items()))}
META={"case":"038","label":"LOS CHAPITOS","title":"Los Chapitos: Two Sons Pleaded Guilty. Two Are Still Free","imgs":{},"mute_nat":[],"credit":"Footage: news excerpts via CBS, ABC, NBC, Reuters, ABC7 Chicago, Inquirer.net (short excerpts, commentary); U.S. DVIDS file footage (public domain)","chap":CHAP,"reveals":["l00","l57"],"amb":{}}
open("episode.py","w").write("LINES = "+repr(LINES)+"\nDISPLAY = "+repr(DIS)+"\nMETA = "+repr(META)+"\n")
import collections
cnt=collections.Counter(s[0] for l in LINES for s in l[1]); print(len(LINES),sum(cnt.values()),dict(cnt.most_common(14)))
