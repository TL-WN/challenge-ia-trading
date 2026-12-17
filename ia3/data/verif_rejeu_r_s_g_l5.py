#!/usr/bin/env python3
"""IA3 - rejeu automatique des 15 tests faits apres tests_risque_v7 (R, S, G, T32v2, L5).
Tout est ecrit dans un dossier temporaire ; rien n'est modifie dans le depot. S-* et L5-bn demandent le reseau
(API publique Binance, jour deja vu du 9 dec.). Usage (racine du depot) : python3 ia3/data/verif_rejeu_r_s_g_l5.py"""
import csv, json, os, shutil, subprocess, sys, tempfile
R = os.getcwd(); DA = os.path.join(R, "ia3", "data"); Y = os.path.join(R, "claude", "data", "yahoo_9dec")
T = tempfile.mkdtemp(prefix="rejeu_v8_"); PY = sys.executable
ENV = {k: v for k, v in os.environ.items() if not k.startswith("IA3_")}
def run(args, env=None, cwd=R):
    p = subprocess.run([PY] + args, capture_output=True, text=True, cwd=cwd, env={**ENV, **(env or {})})
    return p.returncode, p.stdout + p.stderr
def last(o): return (o.strip().splitlines() or [""])[-1]
CRYPTO = [("BTC-USD", "BTC/USD"), ("ETH-USD", "ETH/USD"), ("SOL-USD", "SOL/USD")]
ALL = CRYPTO + [("EURUSD=X", "EURUSD"), ("GBPUSD=X", "GBPUSD"), ("USDJPY=X", "USDJPY")]
os.makedirs(os.path.join(T, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(T, "bot", f), "wb").write(subprocess.run(["git", "show", "5e03eb7:bot/" + f], capture_output=True, check=True, cwd=R).stdout)
SIG = os.path.join(T, "bot", "claude_signaux_csv.py")
def keys(path, ia2=None, lo="2026-12-09T05:34", hi="2026-12-09T22:59:59"):
    out = set()
    for r in csv.DictReader(open(path)):
        if ia2 is not None and (r["type"] == "ia2_breakout") != ia2: continue
        if lo <= r["ts_signal"] <= hi: out.add((r["type"], r["side"], r["ts_signal"]))
    return out
res = []
def test(tid, ok, detail): res.append((tid, bool(ok), detail)); print(("PASS " if ok else "FAIL ") + tid + " : " + detail)
# R
c, o = run([os.path.join(DA, "verif_repro_signaux.py")]); test("R-9dec", c == 0 and "PASS 6/6" in o, last(o))
fam = os.path.join(T, "fam"); shutil.copytree(Y, fam)
run([SIG, os.path.join(fam, "BTC-USD.csv"), "BTC/USD", "fx", os.path.join(fam, "sig_BTC-USD.csv")])
c, o = run([os.path.join(DA, "verif_repro_signaux.py"), fam]); test("R-famille", c == 1 and "FAIL 5/6" in o, last(o))
# S
b1, b2 = os.path.join(T, "bn"), os.path.join(T, "bn2")
c1, o1 = run([os.path.join(DA, "sceller_binance.py"), "2026-12-09", b1]); test("S-9dec", c1 == 0 and "COMPLET" in o1, last(o1))
run([os.path.join(DA, "sceller_binance.py"), "2026-12-09", b2])
test("S-repro", all(open(os.path.join(b1, s + ".csv"), "rb").read() == open(os.path.join(b2, s + ".csv"), "rb").read() for s, _ in CRYPTO), "deux telechargements identiques 3/3")
n = []
for s, sy in CRYPTO:
    c, o = run([SIG, os.path.join(b1, s + ".csv"), sy, "crypto", os.path.join(b1, "sig_" + s + ".csv")]); n.append(last(o).split()[0] if c == 0 else "ERR")
test("S-lecture", n == ["46", "41", "40"], "candidats " + "/".join(n))
# S-fenetre + G
cut = os.path.join(T, "cut"); os.makedirs(cut); com, g24 = [], []
for s, sy in CRYPTO:
    rows = list(csv.reader(open(os.path.join(b1, s + ".csv"))))
    with open(os.path.join(cut, s + ".csv"), "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([rows[0]] + [r for r in rows[1:] if "2026-12-09T05:34:00Z" <= r[0] <= "2026-12-09T22:59:00Z"])
    run([SIG, os.path.join(cut, s + ".csv"), sy, "crypto", os.path.join(cut, "sig_" + s + ".csv")])
    com.append(len(keys(os.path.join(Y, "sig_" + s + ".csv"), lo="", hi="~") & keys(os.path.join(cut, "sig_" + s + ".csv"), lo="", hi="~")))  # meme fenetre de barres : pas de filtre ts_signal (un signal a 23:00 vient de la barre 22:59)
    run([os.path.join(DA, "grille_horloge.py"), os.path.join(b1, s + ".csv"), sy, "crypto", os.path.join(T, "h24_" + s + ".csv")])
    run([os.path.join(DA, "grille_horloge.py"), os.path.join(cut, s + ".csv"), sy, "crypto", os.path.join(T, "hcut_" + s + ".csv")])
    a, b = keys(os.path.join(T, "h24_" + s + ".csv"), True), keys(os.path.join(T, "hcut_" + s + ".csv"), True)
    g24.append("%d/%d" % (len(a & b), len(b)))
test("S-fenetre", com == [29, 29, 30], "communs Yahoo/Binance coupe " + "/".join(map(str, com)))
same = 0
for s, sy in ALL:
    out = os.path.join(T, "g_" + s + ".csv"); run([os.path.join(DA, "grille_horloge.py"), os.path.join(Y, s + ".csv"), sy, "fx" if "=" in s else "crypto", out])
    same += open(out, "rb").read() == open(os.path.join(Y, "sig_" + s + ".csv"), "rb").read()
test("G-9dec", same == 6, "%d/6 identiques" % same)
test("G-24h", g24 == ["14/14", "16/16", "18/18"], "ia2 conserves " + " ".join(g24))
# fiche Binance de repetition (dossier reel = b1 via IA3_DOSSIER)
F = json.load(open(os.path.join(DA, "fiche_test_v4_9dec.json")))
F.update(version=2, dossier="ia3/data/scelles/binance_20261209", source="binance_archive", note="REJEU IA3, temporaire")
F["fichiers"] = json.loads(run([os.path.join(DA, "verif_empreintes.py"), "--generer", b1])[1])["fichiers"]
FB = os.path.join(T, "fiche_bn.json"); json.dump(F, open(FB, "w")); EB = {"IA3_DOSSIER": b1}
FY = os.path.join(DA, "fiche_test_v4_9dec.json")
c, o = run([os.path.join(DA, "t32_v2.py"), FB], EB); c2, o2 = run([os.path.join(DA, "t32_v2.py"), FB, "--mutant"], EB)
test("T32v2-bn", c == 0 and "127/127" in o and c2 == 1, last(o) + " | mutant " + last(o2).split()[2])
c, o = run([os.path.join(DA, "t32_v2.py"), FY]); c2, o2 = run([os.path.join(DA, "t32_v2.py"), FY, "--mutant"])
test("T32v2-y", c == 0 and "96/96" in o and c2 == 1, last(o) + " | mutant " + last(o2).split()[2])
# L5
L5 = os.path.join(DA, "lancer_jour_v5.py")
def lj(fiche, env=None):
    c, o = run([L5, fiche, "--court"], env); return c, json.loads(last(o))
c, j = lj(FY); E = j.get("variantes", {}).get("T'", {})
test("L5-9dec", j["verdict"] == "OK" and E.get("5pb", {}).get("E") == 96.55 and E.get("20pb", {}).get("E") == 91.8 and len(j["T35"]["depassements"]) == 2, j["verdict"])
c, j = lj(os.path.join(DA, "fiches_brouillon", "fiche_2026-12-10.json")); test("L5-E", "E echoue" in j["verdict"], j["verdict"])
c, j = lj(FB, EB); test("L5-bn", j["verdict"] == "OK" and j["T32v2"]["code"] == 0, j["verdict"])
mut = os.path.join(T, "mut"); shutil.copytree(b1, mut)
run([SIG, os.path.join(mut, "BTC-USD.csv"), "BTC/USD", "fx", os.path.join(mut, "sig_BTC-USD.csv")])
F["fichiers"] = json.loads(run([os.path.join(DA, "verif_empreintes.py"), "--generer", mut])[1])["fichiers"]
FM = os.path.join(T, "fiche_mut.json"); json.dump(F, open(FM, "w"))
c, j = lj(FM, {"IA3_DOSSIER": mut}); test("L5-R", "R echoue" in j["verdict"] and j["E"]["code"] == 0, j["verdict"])
shutil.rmtree(T, ignore_errors=True)
k = sum(ok for _, ok, _ in res); print("REJEU %s %d/%d" % ("PASS" if k == len(res) == 14 else "FAIL", k, len(res)))
sys.exit(0 if k == len(res) == 14 else 1)
