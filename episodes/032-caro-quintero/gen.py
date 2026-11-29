"""script.py + plan.py -> episode_src.py / episode.py (respelled). chapters become opts['chap']=(n,title) on the next spoken line."""
import os,sys,importlib.util
EP=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,EP)
from respell import respell, RS
exec(open(f"{EP}/script.py").read())
PLAN={}
if os.path.exists(f"{EP}/plan.py"): exec(open(f"{EP}/plan.py").read())   # PLAN = {line_index: [shots]}
lines=[]; pend=None
for t,g,sp in S:
    if t.startswith("##"):
        tag=t[2:]
        if "|" in tag: n,ti=tag.split("|"); pend=("chap",(n,ti))
        elif tag=="END": lines[-1][2]["end"]=True
        continue
    o={"gap":g,"speed":min(1.0,sp)}
    if pend: o[pend[0]]=pend[1]; pend=None
    lines.append([t,[],o])
for i,l in enumerate(lines): l[1]=PLAN.get(i,[])
for l in lines:
    if "Case file zero three two" in l[0]: l[2]["title"]=True
src="# CASE FILE 032 - Rafael Caro Quintero (CHARGED, not convicted; E.D.N.Y. 15-CR-208). Real spellings; episode.py = respelled.\nLINES = [\n"+"".join(f" ({t!r},\n  {sh!r},\n  {o!r}),\n" for t,sh,o in lines)+"]\n"
open(f"{EP}/lines_src.py","w").write(src)
disp=[("fourteen thousand, six hundred and thirty-one","14,631"),("nineteen eighty-five","1985"),("nineteen eighty-four","1984"),("nineteen eighty-nine","1989"),("nineteen ninety","1990"),("nineteen forty-seven","1947"),("nineteen sixty-six","1966"),("nineteen sixty","1960"),("nineteen seventy-four","1974"),("nineteen seventy-seven","1977"),("nineteen eighty-one","1981"),("nineteen fifty-two","1952"),
("twenty twenty-three","2023"),("twenty twenty-two","2022"),("twenty twenty-five","2025"),("twenty twenty-seven","2027"),("twenty thirteen","2013"),("twenty fifteen","2015"),("twenty eighteen","2018"),("ninety-nine","99"),("forty-one","41"),("twenty-eight","28"),("twenty-nine","29"),("twenty-two","22"),("twenty million","20 million")]
disp=[(respell(a),b) for a,b in disp]+[(b,a) for a,b in RS]
body="LINES = [\n"+"".join(f" ({respell(t)!r},\n  {sh!r},\n  {o!r}),\n" for t,sh,o in lines)+"]\n"
body+="DISPLAY = "+repr(disp)+"\nMETA = dict(case='032', title='Caro Quintero: 14,631 Days to a Brooklyn Court, Then a Plea Offer')\n"
open(f"{EP}/episode.py","w").write(body); print("lines",len(lines))
