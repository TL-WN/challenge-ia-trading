# IA3 - detail des trades T' et V4 (gel v2 r2) pour une fiche, afin de voir quels trades la porte de cout et le blocage d'annonce retirent.
# A lancer via banc_fiche.py (qui transmet la fiche) : python3 banc_fiche.py v4_recouvrement.py <fiche>. Jour VU : rodage. Ne modifie aucun fichier.
import io,os,contextlib
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"selection_ratio_t_prime.py")).read().split("def show")[0]
g={"__file__":os.path.join(d,"selection_ratio_t_prime.py"),"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
m,G,ratio=g["m"],g["G"],g["ratio"]
m.cands.sort(key=lambda r:(r["t"],-round(ratio(r),9),r["sym"]))
T,V,run=G["T"],G["V"],G["run"]
for nom,p in (("T'",dict(T)),("V4",{**T,**V["V4"]})):
    for c in (0.0005,0.002):
        R=run(p,c); print(nom,c,"E",round(R[0],2),"n",R[1])
        for x in R[5]: print("   ",*x[:6])
