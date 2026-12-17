# IA3 - detail_variantes.py : pour T' et V1-V6 (gel v2 r2), E, n, stop_reason, heure du dernier trade et liste des trades, en JSON.
# A lancer via banc_fiche.py : python3 banc_fiche.py detail_variantes.py <fiche>. Ne modifie aucun fichier.
import io,os,json,contextlib
d=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(d,"selection_ratio_t_prime.py")).read().split("def show")[0]
g={"__file__":os.path.join(d,"selection_ratio_t_prime.py"),"__name__":"x"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
m,G,ratio=g["m"],g["G"],g["ratio"]
m.cands.sort(key=lambda r:(r["t"],-round(ratio(r),9),r["sym"]))
T,V,run=G["T"],G["V"],G["run"]; out={}
for nom,p in [("T'",dict(T))]+[(k,{**T,**v}) for k,v in V.items()]:
    out[nom]={}
    for c,cle in ((0.0005,"5pb"),(0.002,"20pb")):
        R=run(p,c); tr=[{"entree":x[0],"sym":x[1],"sortie":x[2],"h_sortie":x[3],"E_apres":round(float(x[4]),2)} for x in R[5]]
        out[nom][cle]={"E":round(R[0],2),"n":R[1],"stop_reason":R[4],"dernier_trade":tr[-1]["h_sortie"] if tr else None,"trades":tr}
print(json.dumps(out,ensure_ascii=False))
