#!/usr/bin/env python3
# IA3 - verif_tests_v7.py : V1-V4 (v6 prefixe exact de v7), V5 = verif_tests_v6.py (rejeu des 11 F-*),
# V6 = rejeu reel des 4 E-* et des 3 L4-* (L4-clone se rejoue a la main, voir le .md). Usage : python3 ia3/data/verif_tests_v7.py
import os, sys, subprocess, shutil, tempfile, json, collections
D = os.path.dirname(os.path.abspath(__file__)); IA3 = os.path.dirname(D); R = os.path.dirname(IA3)
v6 = open(os.path.join(D, "tests_risque_v6.csv"), encoding="utf-8").read().splitlines()
v7 = open(os.path.join(D, "tests_risque_v7.csv"), encoding="utf-8").read().splitlines()
ok = True
def chk(n, c, d=""):
    global ok; ok &= bool(c); print(("PASS " if c else "FAIL ") + n + (" | " + d if d else ""))
chk("V1 v6 prefixe exact de v7", v7[:len(v6)] == v6, "%d / %d lignes" % (len(v6), len(v7)))
chk("V2 6 champs par ligne", all(l.count(";") == 5 for l in v7))
ids = [l.split(";")[0] for l in v7[1:]]; chk("V3 identifiants uniques", len(ids) == len(set(ids)))
chk("V4 sources .md existent", all(os.path.exists(os.path.join(IA3, l.split(";")[5])) for l in v7[1:] if l.split(";")[5].endswith(".md")))
T = tempfile.mkdtemp(); env = {k: v for k, v in os.environ.items() if not k.startswith("IA3_")}
def run(args, extra=None):
    e = dict(env); e.update(extra or {})
    p = subprocess.run([sys.executable] + args, cwd=T, env=e, capture_output=True, text=True); return p.returncode, p.stdout + p.stderr
c, o = run([os.path.join(D, "verif_tests_v6.py")]); chk("V5 verif_tests_v6 (rejeu F-*)", c == 0 and "VERIF v6 PASS" in o)
Y = os.path.join(R, "claude", "data", "yahoo_9dec"); FE = os.path.join(D, "fiche_test_empreintes_9dec.json"); VE = os.path.join(D, "verif_empreintes.py")
y1 = os.path.join(T, "y_octet"); shutil.copytree(Y, y1); L = open(os.path.join(y1, "ETH-USD.csv")).read().split("\n"); L[499] += " "; open(os.path.join(y1, "ETH-USD.csv"), "w").write("\n".join(L))
y2 = os.path.join(T, "y_absent"); shutil.copytree(Y, y2); os.remove(os.path.join(y2, "sig_SOL-USD.csv"))
LJ = os.path.join(D, "lancer_jour_v4.py"); B10 = os.path.join(D, "fiches_brouillon", "fiche_2026-12-10.json")
def lj(f):
    c, o = run([LJ, f, "--court"])
    try: return json.loads(o.strip().splitlines()[-1])
    except Exception: return {"verdict": "ILLISIBLE"}
cas = [
 ("E-9dec", lambda: run([VE, FE]), lambda c, o: c == 0 and "PASS 6/6" in o),
 ("E-octet", lambda: run([VE, FE], {"IA3_DOSSIER": y1}), lambda c, o: c == 1 and "FAIL ETH-USD.csv" in o and "lignes 1047 |" not in o),
 ("E-absent", lambda: run([VE, FE], {"IA3_DOSSIER": y2}), lambda c, o: c == 1 and "FAIL E1" in o),
 ("E-brouillon", lambda: run([VE, B10]), lambda c, o: c != 0 and "ARRET E0" in o),
 ("L4-9dec", lambda: (0, lj(os.path.join(D, "fiche_test_v4_9dec.json"))), lambda c, r: r["verdict"] == "OK" and r["variantes"]["T'"]["5pb"]["E"] == 96.55 and r["variantes"]["T'"]["20pb"]["E"] == 91.8 and len(r["T35"]["depassements"]) == 2),
 ("L4-F", lambda: (0, lj(FE)), lambda c, r: r["verdict"].startswith("ARRET : F")),
 ("L4-E", lambda: (0, lj(B10)), lambda c, r: r["verdict"].startswith("ARRET : E")),
]
n = 0
for i, f, t in cas:
    c, o = f(); r = bool(t(c, o)); n += r; print("   %s %s" % ("PASS" if r else "FAIL", i))
chk("V6 rejeu E-* et L4-*", n == len(cas), "%d/%d" % (n, len(cas)))
print("statuts :", dict(collections.Counter(l.split(";")[4] for l in v7[1:])))
print("VERIF v7 " + ("PASS" if ok else "FAIL")); sys.exit(0 if ok else 1)
