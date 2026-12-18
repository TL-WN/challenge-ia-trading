#!/usr/bin/env python3
# IA3 - verif_empreintes_v3.py : identique a verif_empreintes_v2.py + garde E5.
# E5 : tout fichier <SYM>.csv ou sig_<SYM>.csv d'un actif crypto lu par le banc (BTC-USD, ETH-USD, SOL-USD)
#      present dans <dossier> mais absent de fiche["fichiers"] -> FAIL (au lieu d'un simple INFO ignore).
# Les fichiers forex (EURUSD=X, GBPUSD=X, USDJPY=X), presents et non declares dans claude/data/yahoo_9dec,
# restent en INFO : le banc ne les lit pas (SY = BTC/ETH/SOL dans moteur/ia3_chain_ia2.py).
# Usage : python3 ia3/data/verif_empreintes_v3.py fiche.json
#         python3 ia3/data/verif_empreintes_v3.py --generer <dossier> [SYM...]
import os, sys, json, hashlib
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
CRYPTO = ["BTC-USD", "ETH-USD", "SOL-USD"]
LUS = {s + ".csv" for s in CRYPTO} | {"sig_" + s + ".csv" for s in CRYPTO}
def emp(p):
    b = open(p, "rb").read()
    return {"sha256": hashlib.sha256(b).hexdigest(), "lignes": b.count(b"\n")}
if sys.argv[1] == "--generer":
    dos = sys.argv[2]; syms = sys.argv[3:] or CRYPTO
    noms = []
    for s in syms:
        pre = "prechauffage_" + s + ".csv"
        if os.path.exists(os.path.join(dos, pre)):
            noms.append(pre)
        noms.extend((s + ".csv", "sig_" + s + ".csv"))
    print(json.dumps({"fichiers": {n: emp(os.path.join(dos, n)) for n in noms}}, indent=1)); sys.exit(0)
F = json.load(open(sys.argv[1], encoding="utf-8"))
dos = os.environ.get("IA3_DOSSIER") or os.path.join(R, F["dossier"])
fic = F.get("fichiers")
if not fic: sys.exit("ARRET E0 : la fiche %s ne declare aucune empreinte (champ fichiers absent)" % F.get("date"))
ok = True
for n, e in sorted(fic.items()):
    p = os.path.join(dos, n)
    if not os.path.exists(p): print("FAIL E1 present  %s" % n); ok = False; continue
    m = emp(p)
    s = m["sha256"] == e["sha256"]; l = m["lignes"] == e["lignes"]; ok &= s and l
    print("%s %s | sha %s%s | lignes %d%s" % ("PASS" if s and l else "FAIL", n, m["sha256"][:16], "" if s else " (fiche %s)" % e["sha256"][:16], m["lignes"], "" if l else " (fiche %d)" % e["lignes"]))
extra = sorted(set(os.listdir(dos)) - set(fic)) if os.path.isdir(dos) else []
pre_oublies = [n for n in extra if n.startswith("prechauffage_") and n.endswith(".csv")]
for n in pre_oublies:
    print("FAIL E4 prechauffage non scelle %s" % n); ok = False
lus_oublies = [n for n in extra if n in LUS]
for n in lus_oublies:
    print("FAIL E5 fichier lu par le banc non scelle %s" % n); ok = False
autres = [n for n in extra if n not in pre_oublies and n not in lus_oublies]
if autres: print("INFO non declares (ignores) : " + ", ".join(autres))
print("EMPREINTES %s : %s" % (F.get("date"), "PASS %d/%d" % (len(fic), len(fic)) if ok else "FAIL"))
sys.exit(0 if ok else 1)
