# builds episode.py from script_lines.py + shot plan (CASE FILE 036)
import json, math
exec(open('script_lines.py').read())
sp=[x for x in L if not x[0].startswith("CH")]
chap_before={}; k=0
for x in L:
    if x[0].startswith("CH"): chap_before[k]=x[0].split(" ",1)[1]
    else: k+=1
ROM=["I","II","III","IV","V","VI","VII"]
SP="SOURCE: DOJ PRESS CONFERENCE, BROOKLYN · JULY 20, 2026"
PL="SOURCE: DOJ PRESS CONFERENCE, BROOKLYN · AUG. 25, 2025"
FF=lambda s:s+" · FILE FOOTAGE, NOT THIS CASE"
# pools: (clip, start, end, label, opts)  -- sequential windows, stride per shot
POOL={
 "S":[("usat_sent1",4,84,SP+" · VIA USA TODAY",{}),("nypost_sent1",3,74,SP+" · VIA NEW YORK POST",{"crop":"iw*0.68:ih*0.68:iw*0.16:ih*0.14"}),("dea_cole1",4,86,"SOURCE: DEA ADMINISTRATOR TERRY COLE · JULY 20, 2026",{"crop":"iw:ih*0.9:0:ih*0.0"}),("dea_cole2",4,60,"SOURCE: DEA ADMINISTRATOR TERRY COLE · JULY 20, 2026",{"crop":"iw*0.62:ih*0.62:iw*0.2:ih*0.1"})],
 "L":[("edny_plea1",4,86,PL,{}),("edny_plea2",4,86,PL,{}),("edny_plea3",4,86,PL,{}),("edny_plea4",4,86,PL,{}),("edny_plea5",4,86,PL,{})],
 "B":[("bondi1",4,86,"SOURCE: AG PAM BONDI, PLEA ANNOUNCEMENT · AUG. 25, 2025 · VIA SKY NEWS",{"crop":"iw:ih*0.92:0:ih*0.08"}),("bondi2",4,86,"SOURCE: AG PAM BONDI, PLEA ANNOUNCEMENT · AUG. 25, 2025 · VIA SKY NEWS",{"crop":"iw:ih*0.92:0:ih*0.08"}),("ap_plea",18,48,"SOURCE: AP · PLEA ANNOUNCEMENT · AUG. 25, 2025",{}),("abc_plea",3,66,"SOURCE: ABC NEWS · AUG. 25, 2025",{})],
 "K":[("ap_plea",0,10,"SOURCE: AP · FEDERAL COURTHOUSE, BROOKLYN",{}),("livenow1",70,90,"SOURCE: COURT SKETCH · VIA LIVENOW FROM FOX",{}),("ap_plea",50,60,"SOURCE: COURT SKETCH · VIA AP",{}),("abc7_chi",40,50,"SOURCE: COURT SKETCH · VIA ABC7 CHICAGO",{}),("abc7_chi_plea",24,44,"SOURCE: COURT SKETCH · VIA ABC7 CHICAGO",{}),("nbc_chi",42,56,"SOURCE: COURT SKETCH · VIA NBC CHICAGO",{}),("cbsny_chapo2",9,19,"SOURCE: COURT SKETCH · VIA WLNY",{})],
 "M":[("bbc_arrest2",42,58,"SOURCE: PHOTO VIA BBC NEWS",{"crop":"ih*0.62:ih*0.62:iw*0.5-ih*0.31:ih*0.1"}),("livenow1",50,60,"SOURCE: PHOTO VIA LIVENOW FROM FOX",{}),("cbs6_profile",11,20,"SOURCE: PHOTO VIA CBS NEWS",{})],
 "Pl":[("cbs6_profile",21,31,"SOURCE: CBS NEWS · JULY 2024",{})],
 "Ga":[("cbs6_profile",40,60,"SOURCE: AG MERRICK GARLAND · JULY 26, 2024 · VIA CBS NEWS",{})],
 "G":[("abc7_chi",50,60,"SOURCE: HSI ARRIVAL · VIA ABC7 CHICAGO",{}),("nbc_chi",70,82,"SOURCE: HSI ARRIVAL · VIA NBC CHICAGO",{}),("abc7_chi_plea",3,12,"SOURCE: ABC7 CHICAGO · DEC. 2025",{})],
 "C":[("cbs_chapo_esc",12,26,"SOURCE: EL CHAPO, BROOKLYN COURT · VIA CBS NEWS",{}),("cbs_chapo_esc",50,70,"SOURCE: EL CHAPO ARREST, 2016 · MEXICAN GOVERNMENT PHOTO VIA CBS",{}),("cbsny_chapo",0,13,"SOURCE: CBS NEW YORK",{}),("cbsny_chapo2",48,60,"SOURCE: EL CHAPO ARREST · MEXICAN ARMY VIA WLNY",{})],
 "V":[("cbs_vicente",60,80,"SOURCE: VICENTE ZAMBADA · VIA CBS NEWS · 2019",{}),("cbs_vicente",12,28,"SOURCE: EL CHAPO TRIAL · VIA CBS NEWS",{})],
 "F":[("364931",8,72,FF("U.S. COAST GUARD OFFLOAD"),{"lab":1}),("648788",0,24,FF("U.S. COAST GUARD"),{"lab":1}),("608288",3,50,FF("CBP K9 PARCEL INSPECTION"),{"lab":1}),("745667",10,105,FF("CBP NOGALES CROSSING"),{"lab":1}),("754137",24,200,FF("HSI CARGO INSPECTION"),{"lab":1}),("619906",2,105,FF("ARIZONA BORDER OPERATIONS"),{"lab":1}),("968535",30,60,FF("CBP AIRPORT"),{"lab":1})],
}
CASE={"S","L","B","K","M","Pl","Ga","G","C","V"}
STRIDE={"S":4.6,"L":4.6,"B":4.6,"K":3.8,"M":4.2,"Pl":4.6,"Ga":4.6,"G":4.2,"C":4.6,"V":4.6,"F":4.6}
cur={}
def nxt(t):
    pool=POOL[t]; i=cur.get(t+"_i",0); cur[t+"_i"]=i+1
    for tr in range(len(pool)):
        c,a,b,lab,op=pool[(i+tr)%len(pool)]
        p=cur.get(c+str(a),a); st=STRIDE[t]
        if p+st<=b: cur[c+str(a)]=p+st; return c,p,lab,op
    return None
PLAN={0:"S K",1:"Pl F",2:"M",3:"g:q_wray M",4:"K g:title",5:"Pl",6:"Pl F",7:"G M",8:"Pl F",9:"G F",10:"F",11:"Ga",12:"G K",13:"g:doc_two M",14:"K",
15:"L K",16:"F F",17:"C M",18:"g:tl_wanted",19:"g:num15m M",20:"F",21:"M",22:"C C",23:"C",24:"V V",25:"V K",
26:"F",27:"F F",28:"F F",29:"F F",30:"g:q_cole S",31:"F F",32:"F K",33:"K S",34:"g:doc_how F",
35:"L",36:"K L",37:"K F",38:"K",39:"S K",40:"S",41:"K g:end_dummy",
42:"L K",43:"g:doc_counts L",44:"g:num35 L",45:"g:num15b B",46:"B",47:"K",
48:"S K",49:"g:num1m S",50:"g:q_zam K",51:"S K",52:"g:q_memo S",53:"g:q_sec K",54:"K",55:"g:q_nocella S",
56:"K",57:"G K",58:"g:doc_gl G",59:"K G",60:"g:doc_bros K",61:"S",62:"g:q_oc F",63:"C K",64:"g:tl_court g:end"}
GW={"title":4.4,"end":4.5,"num15b":4.5,"num35":4.5,"num15m":4.5,"num1m":4.5,"q_nocella":5.5,"q_zam":7.5,"q_cole":6.5,"q_wray":4.0,"doc_counts":6.0,"doc_how":6.0,"doc_two":6.0,"tl_wanted":6.5,"tl_court":6.0,"q_memo":6.0,"q_sec":4.0,"q_oc":4.0,"doc_gl":6.0,"doc_bros":6.0,"end_dummy":0}
DIS=[("July twentieth, two thousand twenty-six","July 20, 2026"),("seventy-six","76"),("fifteen billion dollars","$15 billion"),("thirty-eight","38"),("fifteen million dollars","$15 million"),("two thousand sixteen","2016"),("twenty twenty-one","2021"),("twenty twenty-four","2024"),("twenty twenty-five","2025"),("twenty twenty-six","2026"),("twenty twelve","2012"),("twenty eleven","2011"),("twenty nineteen","2019"),("twenty ten","2010"),("two thousand nine","2009"),("two thousands","2000s"),("nineteen eighty-nine","1989"),("nineteen eighties","1980s"),("one point five million","1.5 million"),("thirty-five","35"),("Thirty-five","35"),("fifteen years","15 years"),("ten million dollars","$10 million"),("thirteenth","13th"),("twenty-fifth","25th"),("July twenty-fifth","July 25")]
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
    pad=next((t for t in ts if not t.startswith("g:")),"S")
    ts+=[pad]*need
    shots=[]
    for t in ts:
        if t.startswith("g:"):
            kk=t[2:]; shots.append(("g:"+kk,0,{"w":GW[kk],"z":1.07,"fx":.5,"fy":.5,"intro":True}))
        else:
            r=nxt(t)
            if r is None:
                for fb in {"S":"LB","L":"SB","B":"LS","K":"SL","M":"KC","Pl":"F","Ga":"B","G":"KF","C":"KM","V":"CK","F":"K"}[t]:
                    r=nxt(fb)
                    if r: break
            if r is None: raise SystemExit("pool exhausted at line %d (%s)"%(i,t))
            c,ss,lab,op=r
            o={"w":4.6,"src":lab}; o.update(op)
            if o.get("lab"): o.pop("src")
            shots.append((c,round(ss,1),o))
    LINES.append((text,shots,{"gap":gap,"speed":speed,"tone":tone,"id":f"l{i:02d}"}))
CHAP={f"l{i:02d}":(ROM[n],t.upper()) for n,(i,t) in enumerate(sorted(chap_before.items()))}
META={"case":"036","label":"EL MAYO","title":"El Mayo Zambada: The Flight That Ended His Run","imgs":{},"mute_nat":[],"credit":"Footage: DOJ/DEA/EDNY press conferences and news excerpts via USA Today, NY Post, Sky News, ABC, CBS, NBC, AP, BBC (short excerpts, commentary); U.S. DVIDS file footage (public domain)","chap":CHAP,"reveals":["l00","l50"],"amb":{}}
open("episode.py","w").write("LINES = "+repr(LINES)+"\nDISPLAY = "+repr(DIS)+"\nMETA = "+repr(META)+"\n")
import collections
cnt=collections.Counter(s[0] for l in LINES for s in l[1]); print(len(LINES),sum(cnt.values()),dict(cnt.most_common(12)))
