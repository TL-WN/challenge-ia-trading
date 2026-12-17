# IA3 - lancer_jour_v3.py : comme lancer_jour_v2.py (T34v2 -> T32 -> banc, detail par variante), l etape 1 etant t34_v2.py (T34 + T36, 8 cas).
# stop_reason, heure du dernier trade et liste des trades (detail_variantes.py). lancer_jour.py reste inchange.
# Regle : si T34 ou T32 echoue, aucun chiffre. Usage : python3 ia3/data/lancer_jour_v3.py fiche.json [--court]
import json,os,subprocess,sys
d=os.path.dirname(os.path.abspath(__file__))
a=[x for x in sys.argv[1:] if not x.startswith("--")]
if len(a)!=1: sys.exit("usage : lancer_jour_v3.py fiche.json [--court]")
FI=os.path.abspath(a[0]); F=json.load(open(FI)); res={"fiche":os.path.basename(FI),"date":F.get("date")}
def etape(nom,cmd):
    p=subprocess.run([sys.executable]+cmd,capture_output=True,text=True,cwd=d)
    der=(p.stdout.strip().splitlines() or p.stderr.strip().splitlines() or [""])[-1]
    res[nom]={"code":p.returncode,"ligne":der[:200]}; return p
if etape("T34v2",["t34_v2.py"]).returncode: res["verdict"]="ARRET : T34v2 echoue, banc non lance"
elif etape("T32",["t32.py",FI]).returncode: res["verdict"]="ARRET : T32 echoue, banc non lance"
else:
    p=etape("banc",["banc_fiche.py","detail_variantes.py",FI])
    if p.returncode: res["verdict"]="ARRET : banc en erreur"
    else:
        v=json.loads(p.stdout.strip().splitlines()[-1]); res.pop("banc")
        if "--court" in sys.argv:
            for k in v:
                for c in v[k]: v[k][c].pop("trades")
        res["variantes"]=v; res["verdict"]="OK"
print(json.dumps(res,ensure_ascii=False,indent=None))
sys.exit(0 if res["verdict"]=="OK" else 1)
