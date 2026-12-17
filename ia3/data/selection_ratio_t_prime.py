# IA3 - temoin T' avec la regle de selection d'IA2 (rulebook l. 23) : a minute egale, plus grand ratio net d'abord, puis symbole.
# Le banc v2 (variantes_v2_rodage.py) prend les candidats dans l'ordre (minute, symbole) : il applique seulement le departage lexicographique.
# Ne modifie aucun fichier. Jour VU (9 dec.) : rodage, pas validation.
import io,os,sys,contextlib
d=os.path.dirname(os.path.abspath(__file__)); sys.argv=[os.path.join(d,"variantes_v2_rodage.py")]
g={"__file__":sys.argv[0],"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(open(sys.argv[0]).read(),g)
G=g["g"]; m=G["m"]
def ratio(r):
    if r["type"]!="ia2_breakout": return 0.0
    s=1 if r["side"]=="long" else -1; C=float(r["entry_ref"]); E=C*(1+s*0.0005); X=lambda P:P*(1-s*0.0005)
    net=lambda P:s*(X(P)-E)-0.002*(E+X(P)); rr=-net(float(r["stop"]))
    return net(r["tg"][0])/rr if rr>0 else -1e9
def show(tag):
    for c in (0.0005,0.002):
        R=G["run"](G["T"],c); print(tag,c,"E",round(R[0],2),"n",R[1],"drag",R[2],"bas",R[3],[(x[0],x[1],x[2],x[3],x[4]) for x in R[5]])
show("lexico")
m.cands.sort(key=lambda r:(r["t"],-ratio(r),r["sym"]))
show("ratio ")
