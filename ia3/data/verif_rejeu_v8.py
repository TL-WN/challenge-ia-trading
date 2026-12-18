#!/usr/bin/env python3
"""IA3 - rejeu automatique de lancer_jour_v8.py (etape E -> verif_empreintes_v3.py, garde E5 :
<SYM>.csv ou sig_<SYM>.csv crypto present dans le dossier mais absent de la fiche -> FAIL).
Cas : nominaux Yahoo J-0 et Binance J-3->J (fiche 9), fiche J-3->J a 6 fichiers (E4, regression),
fiche Yahoo a 4 fichiers (SOL-USD.csv et sig_SOL-USD.csv omis), intacte puis avec SOL modifie de -3 %
entre 13:31 et 14:00 UTC et sig_SOL-USD.csv regenere par le code 5e03eb7.
Tout est ecrit dans un dossier temporaire efface a la fin ; rien n'est modifie dans le depot.
Usage (racine du depot) : python3 ia3/data/verif_rejeu_v8.py [--avec-base]   (--avec-base : lance aussi verif_rejeu_v7.py --avec-base, qui doit afficher REJEU_V7 PASS 9/9)"""
import csv, json, os, shutil, subprocess, sys, tempfile
from datetime import datetime, timedelta

R = os.getcwd(); DA = os.path.join(R, "ia3", "data"); PY = sys.executable
T = tempfile.mkdtemp(prefix="rejeu_v8_")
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
ARRET_E = "ARRET : E echoue, banc non lance"

if "--avec-base" in sys.argv:
    c0, o0 = run([os.path.join(DA, "verif_rejeu_v7.py"), "--avec-base"])
    test("BASE-30", c0 == 0 and "REJEU_V7 PASS 9/9" in o0, last(o0))

# Scellement Binance J-3->J du 9 dec. + signaux (code 5e03eb7)
j3 = os.path.join(T, "bn_j3")
c, o = run([os.path.join(DA, "sceller_binance_j3.py"), "2026-12-09", j3])
test("S-j3-9dec", c == 0 and "COMPLET" in o, last(o))
os.makedirs(os.path.join(T, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(T, "bot", f), "wb").write(subprocess.run(["git", "show", "5e03eb7:bot/" + f], capture_output=True, check=True, cwd=R).stdout)
SIG = os.path.join(T, "bot", "claude_signaux_csv.py")
def signaux_j3(dos):
    for nom, sym in [("BTC-USD", "BTC/USD"), ("ETH-USD", "ETH/USD"), ("SOL-USD", "SOL/USD")]:
        comb = os.path.join(T, "comb_" + nom + ".csv")
        with open(comb, "wb") as out_f:
            out_f.write(open(os.path.join(dos, "prechauffage_" + nom + ".csv"), "rb").read())
            with open(os.path.join(dos, nom + ".csv"), "rb") as fb:
                fb.readline(); out_f.write(fb.read())
        raw = os.path.join(T, "raw_" + nom + ".csv")
        subprocess.run([PY, SIG, comb, sym, "crypto", raw], capture_output=True, check=True)
        with open(raw) as f:
            rd = csv.DictReader(f)
            kept = [r for r in rd if (datetime.fromisoformat(r["ts_signal"].replace("Z", "+00:00")) - timedelta(minutes=1)).date().isoformat() == "2026-12-09"]
            with open(os.path.join(dos, "sig_" + nom + ".csv"), "w", newline="") as fo:
                w = csv.DictWriter(fo, fieldnames=rd.fieldnames, lineterminator="\n"); w.writeheader(); w.writerows(kept)
signaux_j3(j3)

E1 = os.path.join(DA, "verif_empreintes.py"); E2 = os.path.join(DA, "verif_empreintes_v2.py"); E3 = os.path.join(DA, "verif_empreintes_v3.py")
base = json.load(open(os.path.join(DA, "fiche_test_v4_9dec.json")))
def fiche(gen, path, dos, dossier, source):
    F = dict(base); F.update(version=2, dossier=dossier, source=source, note="REJEU v8 IA3, temporaire")
    F["fichiers"] = json.loads(run([gen, "--generer", dos])[1])["fichiers"]
    json.dump(F, open(path, "w")); return len(F["fichiers"])
F9 = os.path.join(T, "fiche_f9.json"); n9 = fiche(E2, F9, j3, "ia3/data/scelles/binance_j3_20261209", "binance_archive")
F6 = os.path.join(T, "fiche_f6.json"); n6 = fiche(E1, F6, j3, "ia3/data/scelles/binance_j3_20261209", "binance_archive")
FY = os.path.join(DA, "fiche_test_v4_9dec.json")

# 1-2. Pas de regression : Yahoo J-0 et Binance J-3->J (fiche 9), v8 = v7
for tid, fi, dos, att in [("L8-9dec", FY, None, (96.55, 91.8)), ("L8-j3-f9", F9, j3, (101.61, 95.11))]:
    c7, j7 = lj("v7", fi, dos); c8, j8 = lj("v8", fi, dos)
    test(tid, c7 == 0 and c8 == 0 and j8["verdict"] == "OK" and tp(j8) == att and j7 == j8, "v7 " + court(j7) + " || v8 " + court(j8))

# 3. Regression E4 : fiche J-3->J a 6 fichiers, v8 arrete a E comme v7
c7, j7 = lj("v7", F6, j3); c8, j8 = lj("v8", F6, j3)
test("F6-E4", n6 == 6 and n9 == 9 and c7 == 1 and c8 == 1 and j8["verdict"] == ARRET_E, "v7 " + court(j7) + " || v8 " + court(j8))

# Dossier Yahoo 9 dec. copie (les 6 fichiers forex restent presents, non declares)
yh = os.path.join(T, "yahoo"); os.makedirs(yh)
for n in os.listdir(os.path.join(R, "claude", "data", "yahoo_9dec")):
    shutil.copy(os.path.join(R, "claude", "data", "yahoo_9dec", n), os.path.join(yh, n))
F4 = os.path.join(T, "fiche_f4.json"); G = dict(base); G["fichiers"] = {k: v for k, v in base["fichiers"].items() if "SOL" not in k}
json.dump(G, open(F4, "w")); n4 = len(G["fichiers"])

# 4. Fiche a 4 fichiers, SOL intact : v7 OK jusqu'au banc, v8 arrete a E (E5 x2)
c7, j7 = lj("v7", F4, yh); c8, j8 = lj("v8", F4, yh)
_, e8 = run([E3, F4], {"IA3_DOSSIER": yh})
test("F4-intacte", n4 == 4 and c7 == 0 and j7["verdict"] == "OK" and tp(j7) == (96.55, 91.8) and c8 == 1 and j8["verdict"] == ARRET_E and e8.count("FAIL E5") == 2,
     "v7 " + court(j7) + " || v8 " + court(j8) + " || E5 x%d" % e8.count("FAIL E5"))

# 5. Fiche a 4 fichiers, SOL -3 % de 13:31 a 14:00 UTC, sig_SOL regenere : v7 OK avec d'autres chiffres, v8 arrete a E
ym = os.path.join(T, "yahoo_mut"); shutil.copytree(yh, ym); p = os.path.join(ym, "SOL-USD.csv")
rows = list(csv.reader(open(p))); nb = 0
for r in rows[1:]:
    if "13:31" <= r[0][11:16] <= "14:00":
        for i in (1, 2, 3, 4): r[i] = f"{float(r[i]) * 0.97:.6f}"
        nb += 1
with open(p, "w", newline="") as f: csv.writer(f, lineterminator="\n").writerows(rows)
subprocess.run([PY, SIG, p, "SOL/USD", "crypto", os.path.join(ym, "sig_SOL-USD.csv")], capture_output=True, check=True)
c7, j7 = lj("v7", F4, ym); c8, j8 = lj("v8", F4, ym)
test("F4-SOL-3%", nb == 30 and c7 == 0 and j7["verdict"] == "OK" and "PASS 6/6" in j7["R"]["ligne"] and tp(j7) != (96.55, 91.8) and c8 == 1 and j8["verdict"] == ARRET_E,
     "%d barres SOL | v7 " % nb + court(j7) + " || v8 " + court(j8))

# 6. Meme alteration avec la fiche complete a 6 fichiers : v7 et v8 arretent a E (pas de regression)
c7, j7 = lj("v7", FY, ym); c8, j8 = lj("v8", FY, ym)
test("F6Y-SOL-3%", c7 == 1 and c8 == 1 and j7["verdict"] == ARRET_E and j8["verdict"] == ARRET_E, "v7 " + j7["verdict"] + " || v8 " + j8["verdict"])

shutil.rmtree(T, ignore_errors=True)
k = sum(ok for _, ok, _ in res); n_att = 8 if "--avec-base" in sys.argv else 7
print("REJEU_V8 %s %d/%d" % ("PASS" if k == len(res) == n_att else "FAIL", k, len(res)))
sys.exit(0 if k == len(res) == n_att else 1)
