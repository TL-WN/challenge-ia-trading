#!/usr/bin/env python3
# IA3 - verification de tests_risque_v5.csv (aucun prix lu)
# Usage : python3 ia3/data/verif_tests_v5.py
import os, sys, collections
D = os.path.dirname(os.path.abspath(__file__))
v4 = open(os.path.join(D, "tests_risque_v4.csv"), encoding="utf-8").read().splitlines()
v5 = open(os.path.join(D, "tests_risque_v5.csv"), encoding="utf-8").read().splitlines()
ok = True
def chk(nom, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + nom + (" | " + detail if detail else ""))
chk("V1 v4 est un prefixe exact de v5", v5[:len(v4)] == v4, "%d lignes v4, %d lignes v5" % (len(v4), len(v5)))
mauvaises = [l.split(";")[0] for l in v5 if l.count(";") != 5]
chk("V2 6 champs par ligne", not mauvaises, ",".join(mauvaises))
ids = [l.split(";")[0] for l in v5[1:]]
dbl = [i for i, n in collections.Counter(ids).items() if n > 1]
chk("V3 identifiants uniques", not dbl, ",".join(dbl))
ia3 = os.path.dirname(D)
abs_ = sorted({l.split(";")[5] for l in v5[1:] if l.split(";")[5].endswith(".md") and not os.path.exists(os.path.join(ia3, l.split(";")[5]))})
chk("V4 chaque source .md existe dans ia3/", not abs_, ",".join(abs_))
st = collections.Counter(l.split(";")[4] for l in v5[1:])
print("statuts :", dict(st))
print("VERIF v5 " + ("PASS" if ok else "FAIL"))
sys.exit(0 if ok else 1)
