# IA3 - banc v1.2 : seance + evenements lus dans une fiche JSON (plus de date en dur), flat de fin de jour ajoute.
# Usage : python3 variantes_v1_2.py [fiche.json] [--flat-fin HH:MM]   (--flat-fin = test de chemin seulement, pas une variante)
import os,re,sys,json,datetime as dt
d=os.path.dirname(os.path.abspath(__file__))
a=[x for i,x in enumerate(sys.argv[1:],1) if not x.startswith("--") and sys.argv[i-1]!="--flat-fin"]
F=json.load(open(a[0] if a else os.path.join(d,"fiche_exemple_9dec.json")))
if "--flat-fin" in sys.argv: F["seance"]["flat_fin_jour_utc"]=sys.argv[sys.argv.index("--flat-fin")+1]
J=dt.date.fromisoformat(F["date"])
def H(s): h,mi=map(int,s.split(":")); return dt.datetime(J.year,J.month,J.day,h,mi)
assert H(F["seance"]["derniere_entree_utc"])<H(F["seance"]["flat_fin_jour_utc"]) or "--flat-fin" in sys.argv, "derniere_entree >= flat_fin_jour"
src=open(os.path.join(d,"variantes_v1.py")).read()
old='            if t>=m.FLAT and r["t"]<m.FLAT: ex=(float(bs[t]["o"]),"flat",t); break'
new='            fl=next((x for x in FLATS if t>=x[0]>r["t"]),None)\n            if fl: ex=(float(bs[t]["o"]),fl[1],t); break'
src=src.replace('src=src.replace("tm=30):"','src=src.replace(OLD,NEW); assert NEW in src\nsrc=src.replace("tm=30):"',1)
src=src.replace("exec(src)","exec(src)\nm.BL0=m.BL1=dt.datetime(1970,1,1); m.LASTE=H(F['seance']['derniere_entree_utc'])\n_g=m.gates\ndef _gates(r,*k):\n    why,f=_g(r,*k)\n    if any(H(e['blackout_utc'][0])<=r['t']<H(e['blackout_utc'][1]) for e in F['evenements']): why=why+['blackout']\n    return why,f\nm.gates=_gates\nFLATS=sorted([(H(e['flat_utc']),'flat_'+e['nom'].lower()) for e in F['evenements']]+[(H(F['seance']['flat_fin_jour_utc']),'flat_fin_jour')])",1)
OLD,NEW=old,new
exec(src)
if "--flat-fin" in sys.argv:
    print("motifs de sortie T 5 pb :",[x[2] for x in sim(0.05,0.0005,True,floor=75.0)[6]])
if "--log" in sys.argv:
    for c in (0.0005,0.002): print(c,[(x[0],x[2],x[3],x[4]) for x in sim(0.05,c,True,floor=75.0)[6]])
