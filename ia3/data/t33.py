# IA3 - T33 : selection a minute egale (rulebook IA2 l. 23) = plus grand ratio net, puis symbole ; invariante a l'ordre d'emission.
# Relit selection_ratio_t_prime.py (fonction ratio) et le banc v2 sans les modifier. Jour VU (9 dec.) + cas construits.
import io,os,sys,contextlib,copy,random
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"selection_ratio_t_prime.py")).read().split("def show")[0]
g={"__file__":os.path.join(d,"selection_ratio_t_prime.py"),"__name__":"t33"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
m,G,ratio=g["m"],g["G"],g["ratio"]
def select(cands):  # regle A10 : tri stable (minute, -ratio, symbole)
    return sorted(cands,key=lambda r:(r["t"],-round(ratio(r),9),r["sym"]))
ok=[]
# T33a : 12:50 du 9 dec., les deux ordres d'emission
c1250=[r for r in m.cands if r["t"].strftime("%H:%M")=="12:50" and not m.gates(r,0.0005,True,True)[0]]
for perm in (c1250,c1250[::-1]):
    s=select(perm)[0]; ok.append(("T33a",s["sym"][:3],round(ratio(s),3),s["sym"].startswith("SOL")))
# T33b : egalite construite (meme ratio) -> symbole lexicographique, dans les deux ordres
a=copy.deepcopy(c1250[0]); b=copy.deepcopy(c1250[0]); b["sym"]="ZZZ"+b["sym"][3:]
for perm in ([a,b],[b,a]):
    s=select(perm)[0]; ok.append(("T33b",s["sym"][:3],round(ratio(s),3),s["sym"]==a["sym"]))
# T33c : liste complete des candidats, 20 permutations aleatoires (graine fixe) -> meme chaine de trades a 5 et 20 pb
m.cands[:]=select(m.cands); ref={c:G["run"](G["T"],c) for c in (0.0005,0.002)}
rnd=random.Random(33); same=True
for _ in range(20):
    p=m.cands[:]; rnd.shuffle(p); m.cands[:]=select(p)
    for c in ref:
        R=G["run"](G["T"],c); same&=(round(R[0],2),R[5])==(round(ref[c][0],2),ref[c][5])
ok.append(("T33c","20 permutations",[round(ref[c][0],2) for c in ref],same))
for x in ok: print(*x)
print("T33", "PASS" if all(x[-1] for x in ok) else "FAIL", f"{sum(x[-1] for x in ok)}/{len(ok)}")
