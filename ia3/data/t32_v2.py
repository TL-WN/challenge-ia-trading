# IA3 - T32 v2 : la date de la BARRE DE DECISION (ts_signal - 1 min) doit etre celle de la fiche (un signal a 00:00 du lendemain, issu de la barre 23:59, est valide). Sinon identique a t32.py. entry_ref = cloture de la barre de decision (ts_open = ts_signal - 1 min), pour tout jour (fiche) et toute source.
# Usage : python3 ia3/data/t32.py [fiche.json] [--mutant]   (--mutant : remplace la cloture par l'ouverture de ts_signal, doit echouer)
# Ne modifie aucun fichier. Lit le dossier de la fiche (champ "dossier") ou IA3_DOSSIER, comme banc_fiche.py.
import csv,json,os,sys
from datetime import datetime,timedelta
d=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(os.path.join(d,"..",".."))
a=[x for x in sys.argv[1:] if not x.startswith("--")]; MUT="--mutant" in sys.argv
F=json.load(open(a[0] if a else os.path.join(d,"fiche_exemple_9dec.json")))
D=os.environ.get("IA3_DOSSIER") or os.path.join(R,F.get("dossier","claude/data/yahoo_9dec"))
P=lambda s:datetime.fromisoformat(s.replace("Z",""))
COL={"id","type","side","ts_signal","entry_ref","stop","targets","status"}
n=ok=0; ko=[]; err=[]
for sy in ("BTC-USD","ETH-USD","SOL-USD"):
    fb,fs=os.path.join(D,sy+".csv"),os.path.join(D,"sig_"+sy+".csv")
    if not (os.path.exists(fb) and os.path.exists(fs)): err.append("fichier absent : "+sy); continue
    B={P(r["ts_open"]):r for r in csv.DictReader(open(fb))}
    S=list(csv.DictReader(open(fs)))
    if S and not COL<=set(S[0]): err.append(sy+" colonnes manquantes : "+",".join(sorted(COL-set(S[0])))); continue
    for s in S:
        n+=1; t=P(s["ts_signal"])
        if (t-timedelta(minutes=1)).date().isoformat()!=F.get("date"): ko.append((s["id"],"barre de decision hors du jour de la fiche")); continue
        b=B.get(t-timedelta(minutes=1))
        if b is None: ko.append((s["id"],"pas de barre de decision")); continue
        ref=float((B.get(t) or {}).get("o") or "nan") if MUT else float(b["c"])
        if abs(float(s["entry_ref"])-ref)<=1e-9*max(1.0,abs(ref)): ok+=1
        else: ko.append((s["id"],"entry_ref %s != %s" % (s["entry_ref"],ref)))
for e in err: print("ERREUR",e)
for k in ko[:5]: print("ECART",*k)
print("T32v2 %s %d/%d (%s, fiche %s%s)" % ("PASS" if n and ok==n and not err else "FAIL",ok,n,os.path.relpath(D,R),F.get("date")," MUTANT" if MUT else ""))
sys.exit(0 if n and ok==n and not err else 1)
