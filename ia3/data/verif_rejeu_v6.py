#!/usr/bin/env python3
"""IA3 - rejeu automatique des 8 tests J-3->J, verif_empreintes_v2 et lancer_jour_v6 (complement de verif_rejeu_r_s_g_l5.py).
Option --avec-base : lance aussi verif_rejeu_r_s_g_l5.py (14 tests) avant les 8 tests v6/J-3 = 22 tests.
Tout est ecrit dans un dossier temporaire efface a la fin ; rien n'est modifie dans le depot.
Usage (racine du depot) : python3 ia3/data/verif_rejeu_v6.py [--avec-base]"""
import csv, json, os, shutil, subprocess, sys, tempfile
from datetime import datetime, timedelta

R = os.getcwd(); DA = os.path.join(R, "ia3", "data"); PY = sys.executable
T = tempfile.mkdtemp(prefix="rejeu_v6_")
ENV = {k: v for k, v in os.environ.items() if not k.startswith("IA3_")}
def run(args, env=None):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=R, env={**ENV, **(env or {})})
    return p.returncode, p.stdout + p.stderr
def last(o): return (o.strip().splitlines() or [""])[-1]

res = []
def test(tid, ok, detail):
    res.append((tid, bool(ok), detail))
    print(("PASS " if ok else "FAIL ") + tid + " : " + detail)

if "--avec-base" in sys.argv:
    c0, o0 = run([os.path.join(DA, "verif_rejeu_r_s_g_l5.py")])
    test("BASE-14", c0 == 0 and "REJEU PASS 14/14" in o0, last(o0))

# 1. S-j3-9dec : scellement Binance J-3->J (6..9 dec., jour deja vu)
j3 = os.path.join(T, "bn_j3")
c, o = run([os.path.join(DA, "sceller_binance_j3.py"), "2026-12-09", j3])
test("S-j3-9dec", c == 0 and "COMPLET" in o and "4320/4320" in o and "1440/1440" in o, last(o))

# Generation des sig_*.csv sur prechauffage + jour J (code 5e03eb7, filtre barre de decision = 2026-12-09)
os.makedirs(os.path.join(T, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(T, "bot", f), "wb").write(
        subprocess.run(["git", "show", "5e03eb7:bot/" + f], capture_output=True, check=True, cwd=R).stdout
    )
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
            w = csv.DictWriter(fo, fieldnames=rd.fieldnames, lineterminator="\n")
            w.writeheader(); w.writerows(kept)

# 2. R-j3-9dec : reproduction octet pour octet en mode J-3->J
c, o = run([os.path.join(DA, "verif_repro_signaux_j3.py"), j3])
test("R-j3-9dec", c == 0 and "REPRO_J3 PASS 3/3" in o and "mode J-3->J" in o, last(o))

# 3. E2-gen-j3 : verif_empreintes_v2 --generer inclut les 9 fichiers (dont les 3 prechauffage_*.csv)
E1 = os.path.join(DA, "verif_empreintes.py")
E2 = os.path.join(DA, "verif_empreintes_v2.py")
c, o = run([E2, "--generer", j3])
fic9 = json.loads(o)["fichiers"]
test("E2-gen-j3", c == 0 and len(fic9) == 9 and all("prechauffage_" + s + ".csv" in fic9 for s in ("BTC-USD", "ETH-USD", "SOL-USD")), f"{len(fic9)} fichiers generes")

# 4. E2-refus-oublie : une fiche generee par l'ancien verif_empreintes.py (6 fichiers) echoue a E4 sur un dossier J-3->J
F = json.load(open(os.path.join(DA, "fiche_test_v4_9dec.json")))
F.update(version=2, dossier="ia3/data/scelles/binance_j3_20261209", source="binance_archive", note="REJEU v6 IA3, temporaire")
F6 = dict(F); F6["fichiers"] = json.loads(run([E1, "--generer", j3])[1])["fichiers"]
FJ3_6 = os.path.join(T, "fiche_j3_6.json"); json.dump(F6, open(FJ3_6, "w"))
c, o = run([E2, FJ3_6], {"IA3_DOSSIER": j3})
test("E2-refus-oublie", c == 1 and "FAIL E4 prechauffage non scelle" in o and len(F6["fichiers"]) == 6, last(o))

# Fiche complete 9 fichiers
F["fichiers"] = fic9
FJ3 = os.path.join(T, "fiche_j3.json"); json.dump(F, open(FJ3, "w"))

L6 = os.path.join(DA, "lancer_jour_v6.py")
FY = os.path.join(DA, "fiche_test_v4_9dec.json")
def lj6(fiche, env=None):
    c, o = run([L6, fiche, "--court"], env)
    return c, json.loads(last(o))

# 5. L6-9dec : Yahoo J-0 (aucune regression vs v5)
c, j = lj6(FY); tp = j.get("variantes", {}).get("T'", {})
test("L6-9dec", c == 0 and j["verdict"] == "OK" and tp.get("5pb", {}).get("E") == 96.55 and tp.get("20pb", {}).get("E") == 91.8 and len(j["T35"]["depassements"]) == 2, j["verdict"])

# 6. L6-j3 : Binance J-3->J (9 fichiers scelles via E2, T32v2 145/145, T' 101.61 / 95.11)
c, j = lj6(FJ3, {"IA3_DOSSIER": j3}); tp = j.get("variantes", {}).get("T'", {})
test("L6-j3", c == 0 and j["verdict"] == "OK" and "PASS 9/9" in j["E"]["ligne"] and "PASS 3/3" in j["R"]["ligne"] and "145/145" in j["T32v2"]["ligne"] and tp.get("5pb", {}).get("E") == 101.61 and tp.get("20pb", {}).get("E") == 95.11 and len(j["T35"]["depassements"]) == 2,
     f"{j['verdict']} | E={j['E']['ligne']} | T'={tp.get('5pb',{}).get('E')}/{tp.get('20pb',{}).get('E')}")

# 7. L6-pre-E : alteration derniere barre de prechauffage_BTC-USD.csv (+5% sur c) -> ARRET a E
m1 = os.path.join(T, "mut_e"); shutil.copytree(j3, m1)
p_pre = os.path.join(m1, "prechauffage_BTC-USD.csv")
rows = list(csv.reader(open(p_pre)))
rows[-1][4] = f"{float(rows[-1][4]) * 1.05:.2f}"
with open(p_pre, "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows(rows)
c, j = lj6(FJ3, {"IA3_DOSSIER": m1})
test("L6-pre-E", c == 1 and "E echoue" in j["verdict"], j["verdict"])

# 8. L6-pre-R : prechauffage altere + SHA256 mis a jour (via E2) sans regenerer sig_BTC-USD.csv -> ARRET a R
F2 = dict(F)
F2["fichiers"] = json.loads(run([E2, "--generer", m1])[1])["fichiers"]
FJ3_R = os.path.join(T, "fiche_j3_r.json"); json.dump(F2, open(FJ3_R, "w"))
c, j = lj6(FJ3_R, {"IA3_DOSSIER": m1})
test("L6-pre-R", c == 1 and j["E"]["code"] == 0 and "PASS 9/9" in j["E"]["ligne"] and "R echoue" in j["verdict"] and "FAIL 2/3" in j["R"]["ligne"], j["verdict"] + " | " + j["R"]["ligne"])

shutil.rmtree(T, ignore_errors=True)
k = sum(ok for _, ok, _ in res)
n_att = 9 if "--avec-base" in sys.argv else 8
print("REJEU_V6 %s %d/%d" % ("PASS" if k == len(res) == n_att else "FAIL", k, len(res)))
sys.exit(0 if k == len(res) == n_att else 1)
