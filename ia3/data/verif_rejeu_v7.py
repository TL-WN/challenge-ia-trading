#!/usr/bin/env python3
"""IA3 - rejeu automatique de lancer_jour_v7.py (etape E -> verif_empreintes_v2.py, garde E4 active dans le lanceur).
Compare v6 et v7 sur le 9 dec. (jour deja vu) : Yahoo J-0, Binance J-3->J fiche 9 fichiers,
et fiche J-3->J a 6 fichiers (generee par l'ancien verif_empreintes.py, prechauffage non scelle),
intacte puis avec 3 alterations du prechauffage.
Tout est ecrit dans un dossier temporaire efface a la fin ; rien n'est modifie dans le depot.
Usage (racine du depot) : python3 ia3/data/verif_rejeu_v7.py [--avec-base]   (--avec-base : + verif_rejeu_v6.py --avec-base, 9 tests)"""
import csv, json, os, shutil, subprocess, sys, tempfile
from datetime import datetime, timedelta

R = os.getcwd(); DA = os.path.join(R, "ia3", "data"); PY = sys.executable
T = tempfile.mkdtemp(prefix="rejeu_v7_")
ENV = {k: v for k, v in os.environ.items() if not k.startswith("IA3_")}
def run(args, env=None):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=R, env={**ENV, **(env or {})})
    return p.returncode, p.stdout + p.stderr
def last(o): return (o.strip().splitlines() or [""])[-1]
res = []
def test(tid, ok, detail):
    res.append((tid, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + tid + " : " + detail)
def lj(ver, fiche, dos=None):
    c, o = run([os.path.join(DA, "lancer_jour_%s.py" % ver), fiche, "--court"], {"IA3_DOSSIER": dos} if dos else None)
    return c, json.loads(last(o))
def tp(j):
    t = j.get("variantes", {}).get("T'", {}); return t.get("5pb", {}).get("E"), t.get("20pb", {}).get("E")
def court(j):
    return "%s | E %s | R %s | T' %s/%s" % (j["verdict"], j["E"]["ligne"], j.get("R", {}).get("ligne", "-")[:22], *tp(j))

if "--avec-base" in sys.argv:
    c0, o0 = run([os.path.join(DA, "verif_rejeu_v6.py"), "--avec-base"])
    test("BASE-22", c0 == 0 and "REJEU_V6 PASS 9/9" in o0, last(o0))

# Scellement Binance J-3->J du 9 dec. + signaux (code 5e03eb7)
j3 = os.path.join(T, "bn_j3")
c, o = run([os.path.join(DA, "sceller_binance_j3.py"), "2026-12-09", j3])
test("S-j3-9dec", c == 0 and "COMPLET" in o, last(o))
os.makedirs(os.path.join(T, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(T, "bot", f), "wb").write(subprocess.run(["git", "show", "5e03eb7:bot/" + f], capture_output=True, check=True, cwd=R).stdout)
SIG = os.path.join(T, "bot", "claude_signaux_csv.py")
for nom, sym in [("BTC-USD", "BTC/USD"), ("ETH-USD", "ETH/USD"), ("SOL-USD", "SOL/USD")]:
    comb = os.path.join(T, "comb_" + nom + ".csv")
    with open(comb, "wb") as out_f:
        out_f.write(open(os.path.join(j3, "prechauffage_" + nom + ".csv"), "rb").read())
        with open(os.path.join(j3, nom + ".csv"), "rb") as fb:
            fb.readline(); out_f.write(fb.read())
    raw = os.path.join(T, "raw_" + nom + ".csv")
    subprocess.run([PY, SIG, comb, sym, "crypto", raw], capture_output=True, check=True)
    with open(raw) as f:
        rd = csv.DictReader(f)
        kept = [r for r in rd if (datetime.fromisoformat(r["ts_signal"].replace("Z", "+00:00")) - timedelta(minutes=1)).date().isoformat() == "2026-12-09"]
        with open(os.path.join(j3, "sig_" + nom + ".csv"), "w", newline="") as fo:
            w = csv.DictWriter(fo, fieldnames=rd.fieldnames, lineterminator="\n"); w.writeheader(); w.writerows(kept)

E1 = os.path.join(DA, "verif_empreintes.py"); E2 = os.path.join(DA, "verif_empreintes_v2.py")
base = json.load(open(os.path.join(DA, "fiche_test_v4_9dec.json")))
def fiche(gen, path):
    F = dict(base); F.update(version=2, dossier="ia3/data/scelles/binance_j3_20261209", source="binance_archive", note="REJEU v7 IA3, temporaire")
    F["fichiers"] = json.loads(run([gen, "--generer", j3])[1])["fichiers"]
    json.dump(F, open(path, "w")); return len(F["fichiers"])
F9 = os.path.join(T, "fiche_f9.json"); n9 = fiche(E2, F9)
F6 = os.path.join(T, "fiche_f6.json"); n6 = fiche(E1, F6)
FY = os.path.join(DA, "fiche_test_v4_9dec.json")

# 1-2. Pas de regression : Yahoo J-0 et Binance J-3->J (fiche 9), v7 = v6
for tid, fi, dos, att in [("L7-9dec", FY, None, (96.55, 91.8)), ("L7-j3-f9", F9, j3, (101.61, 95.11))]:
    c6, j6 = lj("v6", fi, dos); c7, j7 = lj("v7", fi, dos)
    test(tid, c6 == 0 and c7 == 0 and j7["verdict"] == "OK" and tp(j7) == att and {k: v for k, v in j6.items()} == j7,
         "v6 " + court(j6) + " || v7 " + court(j7))

# 3. Fiche 6 fichiers intacte : v6 passe (prechauffage non scelle), v7 arrete a E (E4)
c6, j6 = lj("v6", F6, j3); c7, j7 = lj("v7", F6, j3)
_, e7 = run([E2, F6], {"IA3_DOSSIER": j3})
test("F6-intacte", n6 == 6 and n9 == 9 and c6 == 0 and j6["verdict"] == "OK" and c7 == 1 and j7["verdict"] == "ARRET : E echoue, banc non lance" and e7.count("FAIL E4 prechauffage non scelle") == 3,
     "v6 " + court(j6) + " || v7 " + court(j7) + " || E4 x%d" % e7.count("FAIL E4 prechauffage non scelle"))

def mut(name, fn):
    d = os.path.join(T, name); shutil.copytree(j3, d); p = os.path.join(d, "prechauffage_BTC-USD.csv")
    rows = list(csv.reader(open(p))); fn(rows)
    with open(p, "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows(rows)
    return d
def premiere(rows): rows[1][4] = f"{float(rows[1][4]) * 1.05:.2f}"
def supprime(rows): del rows[1:1441]
def derniere(rows): rows[-1][4] = f"{float(rows[-1][4]) * 1.05:.2f}"

# 4-5. Fiche 6 fichiers + alteration du prechauffage SANS effet sur les signaux de J : v6 laisse passer jusqu'au banc, v7 arrete a E
for tid, name, fn in [("F6-premiere+5%", "mut_first", premiere), ("F6-J-3-supprime", "mut_drop", supprime)]:
    d = mut(name, fn); c6, j6 = lj("v6", F6, d); c7, j7 = lj("v7", F6, d)
    test(tid, c6 == 0 and j6["verdict"] == "OK" and "PASS 3/3" in j6["R"]["ligne"] and c7 == 1 and j7["verdict"] == "ARRET : E echoue, banc non lance",
         "v6 " + court(j6) + " || v7 " + court(j7))

# 6. Fiche 6 fichiers + derniere barre du prechauffage +5 % : v6 arrete seulement a R, v7 arrete a E
d = mut("mut_last", derniere); c6, j6 = lj("v6", F6, d); c7, j7 = lj("v7", F6, d)
test("F6-derniere+5%", c6 == 1 and j6["verdict"] == "ARRET : R echoue, banc non lance" and "PASS 6/6" in j6["E"]["ligne"] and c7 == 1 and j7["verdict"] == "ARRET : E echoue, banc non lance",
     "v6 " + court(j6) + " || v7 " + court(j7))

# 7. Fiche 9 fichiers + prechauffage altere : v6 et v7 arretent a E (pas de regression)
d = os.path.join(T, "mut_first"); c6, j6 = lj("v6", F9, d); c7, j7 = lj("v7", F9, d)
test("F9-premiere+5%", c6 == 1 and c7 == 1 and "E echoue" in j6["verdict"] and "E echoue" in j7["verdict"], "v6 " + j6["verdict"] + " || v7 " + j7["verdict"])

shutil.rmtree(T, ignore_errors=True)
k = sum(ok for _, ok, _ in res); n_att = 9 if "--avec-base" in sys.argv else 8
print("REJEU_V7 %s %d/%d" % ("PASS" if k == len(res) == n_att else "FAIL", k, len(res)))
sys.exit(0 if k == len(res) == n_att else 1)
