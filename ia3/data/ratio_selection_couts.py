# IA3 - ratio de selection a minute egale selon la convention de cout : IA2 fixe (f 0,002 + g 0,0005) contre cout du scenario (c = 5 / 20 pb par cote, sans commission).
# Relit selection_ratio_t_prime.py sans le modifier. Jour VU (9 dec.).
import io,os,contextlib
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"selection_ratio_t_prime.py")).read().split("def show")[0]
g={"__file__":os.path.join(d,"selection_ratio_t_prime.py"),"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
m,ratio=g["m"],g["ratio"]
def rc(r,c):
    s=1 if r["side"]=="long" else -1; C=float(r["entry_ref"]); E=C*(1+s*c); X=lambda P:P*(1-s*c)
    rr=-s*(X(float(r["stop"]))-E); return s*(X(r["tg"][0])-E)/rr if rr>0 else float("nan")
print("t sym side ratio_ia2 ratio_5pb ratio_20pb")
for r in m.cands:
    if r["type"]!="ia2_breakout": continue
    why=m.gates(r,0.0005,True,True)[0]
    if why and why!=["rr_ia2"]: continue
    print(r["t"].strftime("%H:%M"),r["sym"][:3],r["side"],round(ratio(r),3),round(rc(r,0.0005),3),round(rc(r,0.002),3),"admis" if not why else "refus_rr_ia2")
