# IA3 - lancer_jour_v8.py : UNE commande par jour scelle, 7 etapes, arret a la premiere qui echoue :
# F -> E (empreintes) -> R (verif_repro_signaux_j3 : sig_*.csv regeneres octet pour octet par 5e03eb7, en J-0 ou J-3->J) -> T34v2 -> T32v2 -> banc -> T35.
# Difference avec v7 : etape E utilise verif_empreintes_v3.py, qui garde E4 et ajoute E5 (<SYM>.csv ou sig_<SYM>.csv crypto present mais non declare dans la fiche -> FAIL).
# lancer_jour_v7.py reste inchange. Usage : python3 ia3/data/lancer_jour_v8.py fiche.json [--court]
import json,os,subprocess,sys
d=os.path.dirname(os.path.abspath(__file__))
a=[x for x in sys.argv[1:] if not x.startswith("--")]
if len(a)!=1: sys.exit("usage : lancer_jour_v8.py fiche.json [--court]")
FI=os.path.abspath(a[0]); F=json.load(open(FI)); R=os.path.normpath(os.path.join(d,"..","..")); DOS=os.environ.get("IA3_DOSSIER") or os.path.join(R,F.get("dossier","")); res={"fiche":os.path.basename(FI),"date":F.get("date")}
def etape(nom,cmd,entree=None):
    p=subprocess.run([sys.executable]+cmd,capture_output=True,text=True,cwd=d,input=entree)
    der=(p.stdout.strip().splitlines() or p.stderr.strip().splitlines() or [""])[-1]
    res[nom]={"code":p.returncode,"ligne":der[:200]}; return p
for nom,cmd in [("F",["verif_fiches_v4.py",FI]),("E",["verif_empreintes_v3.py",FI]),("R",["verif_repro_signaux_j3.py",DOS]),("T34v2",["t34_v2.py"]),("T32v2",["t32_v2.py",FI])]:
    if etape(nom,cmd).returncode: res["verdict"]="ARRET : %s echoue, banc non lance"%nom; break
else:
    p=etape("banc",["banc_fiche.py","detail_variantes.py",FI])
    if p.returncode: res["verdict"]="ARRET : banc en erreur"
    else:
        v=json.loads(p.stdout.strip().splitlines()[-1]); res.pop("banc")
        t=etape("T35",["t35_depassement.py",FI],json.dumps({"variantes":v}))
        res["T35"]["depassements"]=[l for l in t.stdout.splitlines() if l.startswith("DEPASSEMENT")]
        if "--court" in sys.argv:
            for k in v:
                for c in v[k]: v[k][c].pop("trades")
        res["variantes"]=v; res["verdict"]="OK" if t.returncode==0 else "ARRET : T35 en erreur"
print(json.dumps(res,ensure_ascii=False,indent=None))
sys.exit(0 if res["verdict"]=="OK" else 1)
