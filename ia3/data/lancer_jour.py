# IA3 - lancer_jour.py : procedure de lancement d'un jour scelle en une commande (T34 -> T32 -> banc_fiche v2r2).
# Regle : si T34 ou T32 echoue, le banc n'est PAS lance et aucun chiffre n'est affiche. Ne modifie aucun fichier.
# Usage : python3 ia3/data/lancer_jour.py chemin/fiche.json
import json,os,subprocess,sys
d=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)!=2: sys.exit("usage : lancer_jour.py fiche.json")
FI=os.path.abspath(sys.argv[1]); F=json.load(open(FI)); res={"fiche":os.path.basename(FI),"date":F.get("date")}
def etape(nom,cmd):
    p=subprocess.run([sys.executable]+cmd,capture_output=True,text=True,cwd=d)
    der=(p.stdout.strip().splitlines() or p.stderr.strip().splitlines() or [""])[-1]
    res[nom]={"code":p.returncode,"ligne":der}; print("[%s] code %d | %s" % (nom,p.returncode,der)); return p
if etape("T34",["t34.py"]).returncode: res["verdict"]="ARRET : T34 echoue, banc non lance"
elif etape("T32",["t32.py",FI]).returncode: res["verdict"]="ARRET : T32 echoue, banc non lance"
else:
    p=etape("banc",["banc_fiche.py","variantes_v2r2_rodage.py",FI])
    if p.returncode: res["verdict"]="ARRET : banc en erreur"
    else:
        L=p.stdout.strip().splitlines(); t=[c.split() for c in L[1].split("|")]
        res["T_prime"]={"E5":float(t[1][0]),"n5":int(t[1][1]),"E20":float(t[2][0]),"n20":int(t[2][1])}
        res["variantes"]={l.split("|")[0].strip():[float(l.split("|")[1].split()[0]),float(l.split("|")[2].split()[0])] for l in L[2:]}
        res["verdict"]="OK"
        print("\n".join(L))
print(json.dumps(res,ensure_ascii=False))
sys.exit(0 if res["verdict"]=="OK" else 1)
