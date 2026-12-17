# IA3 - T31 (02_correction_sortie_temps_couche_ia2_t31.md) : perte realisee lue sur le Fill, jamais sur le chemin.
# Lit le banc v1.2 (fiche exemple 9 dec.) et position_path de la branche claude/couche-donnees (5e03eb7), sans les modifier.
import os,sys,io,csv,contextlib,subprocess,importlib.util,datetime as dt
d=os.path.dirname(os.path.abspath(__file__)); root=os.path.join(d,"..","..")
sys.argv=["t31"]; g={"__file__":os.path.join(d,"variantes_v1_2.py"),"__name__":"t31"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(g["__file__"]).read(),g)
m=g["m"]; c=0.0005; E=100.0; tr=None
for x in g["sim"](0.05,c,True,floor=75.0)[6]:
    if x[0]=="13:30" and x[1]=="SOL": tr=(x,E)
    E=x[4]
assert tr, "trade SOL 13:30 absent"
(x,E0)=tr; r=[s for s in m.cands if s["sym"]=="SOL-USD" and s["t"].strftime("%H:%M")=="13:30" and s["type"]=="ia2_breakout"][0]
b=m.bars["SOL-USD"]; f=float(b[r["t"]]["o"]); st=float(r["stop"]); tx=dt.datetime(2026,12,9,14,0); fx=float(b[tx]["o"])
q=min(0.05*E0/(f-st+2*c*f),100*E0/f); pnl=q*(fx-f)-c*q*(f+fx); pf=-pnl/(0.05*E0)
src=subprocess.run(["git","-C",root,"show","5e03eb7:bot/claude_donnees_signaux.py"],capture_output=True,text=True,check=True).stdout
cds={}; exec(compile(src,"cds","exec"),cds)
U=lambda t:t.replace(tzinfo=dt.timezone.utc)
bars=[cds["Bar"]("SOL-USD","1m",U(k),float(v["o"]),float(v["h"]),float(v["l"]),float(v["c"]),None,v["filled"]=="1") for k,v in sorted(b.items())]
p=cds["position_path"](bars,U(r["t"]),U(tx)); lo=min(z["l"] for z in p)
chk={"motif=time":x[2]=="time","sortie 14:00":x[3]=="14:00","fill 62,35":round(f,2)==62.35,"fill sortie 61,99":round(fx,2)==61.99,
     "pnl -5,24":round(pnl,2)==-5.24,"perte_max_en_f 1,02x":1.02<=pf<1.03,"chemin 30 lignes":len(p)==30,
     "chemin 13:30-13:59":(p[0]["ts_open"].strftime("%H:%M"),p[-1]["ts_open"].strftime("%H:%M"))==("13:30","13:59"),
     "plus bas chemin 62,02 > stop":round(lo,2)==62.02 and lo>st,"Fill sous le stop":fx<st}
for k,v in chk.items(): print(("PASS " if v else "FAIL ")+k)
print("E avant",round(E0,4),"q",round(q,3),"pnl",round(pnl,4),"perte_max_en_f",round(pf,4),"T31","PASS" if all(chk.values()) else "FAIL")
