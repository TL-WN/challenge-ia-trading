#!/usr/bin/env python3
# IA3 - verif_empreintes.py : verifie qu'un dossier de jour scelle correspond aux empreintes de sa fiche.
# Lit les octets (sha256, nombre de lignes), jamais les prix. Aucune analyse.
# Usage : python3 ia3/data/verif_empreintes.py fiche.json            -> E1-E3, arret si FAIL
#         python3 ia3/data/verif_empreintes.py --generer <dossier> [SYM...] -> bloc "fichiers" a coller dans la fiche
import os, sys, json, hashlib
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(D))
def emp(p):
    b = open(p, "rb").read()
    return {"sha256": hashlib.sha256(b).hexdigest(), "lignes": b.count(b"\n")}
if sys.argv[1] == "--generer":
    dos = sys.argv[2]; syms = sys.argv[3:] or ["BTC-USD", "ETH-USD", "SOL-USD"]
    noms = [n for s in syms for n in (s + ".csv", "sig_" + s + ".csv")]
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
if extra: print("INFO non declares (ignores) : " + ", ".join(extra))
print("EMPREINTES %s : %s" % (F.get("date"), "PASS %d/%d" % (len(fic), len(fic)) if ok else "FAIL"))
sys.exit(0 if ok else 1)
