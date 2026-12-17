# IA3 - rodage du gel v2 revision 2 : temoin T' avec selection A10 (plus grand ratio IA2 a minute egale), V1-V6 inchangees.
# Relit selection_ratio_t_prime.py et le banc v2 sans les modifier. Jour VU (9 dec.) : rodage, pas validation.
import io,os,contextlib
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"selection_ratio_t_prime.py")).read().split("def show")[0]
g={"__file__":os.path.join(d,"selection_ratio_t_prime.py"),"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
m,G,ratio=g["m"],g["G"],g["ratio"]
m.cands.sort(key=lambda r:(r["t"],-round(ratio(r),9),r["sym"]))
T,V,run=G["T"],G["V"],G["run"]
base={c:run(T,c) for c in (0.0005,0.002)}
print("var | E5 n5 drag5 bas5 sr5 | E20 n20 drag20 bas20 sr20 | bat_T | inerte")
print("T' |",*base[0.0005][:5],"|",*base[0.002][:5],"| - | -")
for k,v in V.items():
    p=dict(T); p.update(v); r={c:run(p,c) for c in base}
    print(k,"|",*r[0.0005][:5],"|",*r[0.002][:5],"|",all(r[c][0]>base[c][0] for c in r),"|","inerte" if all(r[c][5]==base[c][5] for c in r) else "active")
