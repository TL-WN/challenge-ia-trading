#!/usr/bin/env python3
# IA3 - verif_tests_v6.py : V1-V4 comme verif_tests_v5 (v5 prefixe exact de v6), puis V5 = REJEU REEL des 11 tests F-*
# (fiches seulement, aucun prix lu). Usage : python3 ia3/data/verif_tests_v6.py
import os, sys, subprocess, collections, tempfile
D = os.path.dirname(os.path.abspath(__file__)); IA3 = os.path.dirname(D); R = os.path.dirname(IA3); B = os.path.join(D, "fiches_brouillon")
v5 = open(os.path.join(D, "tests_risque_v5.csv"), encoding="utf-8").read().splitlines()
v6 = open(os.path.join(D, "tests_risque_v6.csv"), encoding="utf-8").read().splitlines()
ok = True
def chk(n, c, d=""):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + n + (" | " + d if d else ""))
chk("V1 v5 prefixe exact de v6", v6[:len(v5)] == v5, "%d / %d lignes" % (len(v5), len(v6)))
chk("V2 6 champs par ligne", all(l.count(";") == 5 for l in v6))
ids = [l.split(";")[0] for l in v6[1:]]; chk("V3 identifiants uniques", len(ids) == len(set(ids)))
chk("V4 sources .md existent", all(os.path.exists(os.path.join(IA3, l.split(";")[5])) for l in v6[1:] if l.split(";")[5].endswith(".md")))
T = tempfile.mkdtemp(); CAL = os.path.join(R, "claude", "02_calendrier_macro_brouillon.csv")
hdr = open(CAL, encoding="utf-8").readline()
open(os.path.join(T, "vide.csv"), "w").write(hdr)
open(os.path.join(T, "fusion.csv"), "w").write(open(CAL, encoding="utf-8").read().rstrip("\n") + "\n" + "".join(open(os.path.join(D, "calendrier_ajout_19_23_dec.csv"), encoding="utf-8").readlines()[1:]))
open(os.path.join(T, "per22.csv"), "w").write("debut,fin,types,sources,auditeur,date_audit\n2026-12-01,2026-12-22,NFP+CPI+FOMC,test,IA3,2026-12-17\n")
f = lambda *d: [os.path.join(B, "fiche_2026-12-%s.json" % x) for x in d]
TOUS = ["%02d" % x for x in range(10, 24)]
def run(v, args, env=None):
    e = dict(os.environ); e.pop("IA3_CALENDRIER", None); e.pop("IA3_PERIODES", None); e.update(env or {})
    p = subprocess.run([sys.executable, os.path.join(D, "verif_fiches%s.py" % v)] + args, cwd=T, env=e, capture_output=True, text=True)
    return p.stdout + p.stderr
cas = [
 ("F-brouillons", "", f(*TOUS[:7][:2], *TOUS[4:7]), None, lambda o: o.count("PASS 7/7") == 5),
 ("F-contre6", "", [os.path.join(D, "fiche_test_flat_1650_9dec.json")], None, lambda o: "FAIL F6" in o),
 ("F-contre2", "", [os.path.join(D, "fiche_exemple_9dec.json")], None, lambda o: "FAIL F2" in o),
 ("F-v2-weekend", "_v2", f("12", "13"), None, lambda o: o.count("PASS 6/6") == 2 and o.count("a part") >= 2),
 ("F-v2-14", "_v2", f(*TOUS), None, lambda o: o.count("PASS 6/6") == 14 and "JOURS comptes : 10" in o and "a part : 4" in o),
 ("F-v3-vide", "_v3", f("11"), {"IA3_CALENDRIER": os.path.join(D, "calendrier_test_heure_vide.csv")}, lambda o: "HEURE VIDE" in o and "Traceback" not in o),
 ("F-v3-reel", "_v3", f(*TOUS), None, lambda o: o.count("PASS 6/6") == 14 and o.count("NON couvert") == 5),
 ("F-audit-pce", "_v3", f(*TOUS), {"IA3_CALENDRIER": os.path.join(T, "fusion.csv")}, lambda o: "NON couvert" not in o and "fiche_2026-12-23.json : FAIL 1/6" in o and "FAIL (1)" in o),
 ("F-v4-audit", "_v4", f(*TOUS), None, lambda o: o.count("audite NFP+CPI+FOMC") == 14 and "VERIF fiches PASS" in o),
 ("F-v4-vide", "_v4", f("10", "11"), {"IA3_CALENDRIER": os.path.join(T, "vide.csv")}, lambda o: "fiche_2026-12-10.json : FAIL" in o and "Traceback" not in o),
 ("F-v4-hors", "_v4", f("22", "23"), {"IA3_PERIODES": os.path.join(T, "per22.csv")}, lambda o: "fiche_2026-12-23.json : PASS 6/6 [mer, compte, NON audite" in o),
]
n = 0
for i, v, a, e, test in cas:
    r = test(run(v, a, e)); n += r; print("   %s %s" % ("PASS" if r else "FAIL", i))
chk("V5 rejeu des tests F-*", n == len(cas), "%d/%d" % (n, len(cas)))
print("statuts :", dict(collections.Counter(l.split(";")[4] for l in v6[1:])))
print("VERIF v6 " + ("PASS" if ok else "FAIL")); sys.exit(0 if ok else 1)
