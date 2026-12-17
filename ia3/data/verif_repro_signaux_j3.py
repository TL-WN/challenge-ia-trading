#!/usr/bin/env python3
"""IA3 - verifie que le code de signal de la PR #1 (commit CODE, defaut 5e03eb7) regenere octet pour octet
les sig_*.csv d'un dossier de jour, en J-0 (comme verif_repro_signaux.py) OU en J-3 -> J si
prechauffage_<SYM>.csv est present (concatenation prechauffage + jour J, puis filtre barre de decision = jour J).
Ne lit aucun P&L, ne modifie rien dans le depot.
Usage (racine du depot) : python3 ia3/data/verif_repro_signaux_j3.py [DOSSIER] [CODE]"""
import csv, hashlib, os, subprocess, sys, tempfile
from datetime import datetime, timedelta

DOSSIER = sys.argv[1] if len(sys.argv) > 1 else "claude/data/yahoo_9dec"
CODE = sys.argv[2] if len(sys.argv) > 2 else "5e03eb7"
ACTIFS = {"BTC-USD": ("BTC/USD", "crypto"), "ETH-USD": ("ETH/USD", "crypto"), "SOL-USD": ("SOL/USD", "crypto"),
          "EURUSD=X": ("EURUSD", "fx"), "GBPUSD=X": ("GBPUSD", "fx"), "USDJPY=X": ("USDJPY", "fx")}
tmp = tempfile.mkdtemp(prefix="repro_sig_j3_")
os.makedirs(os.path.join(tmp, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    src = subprocess.run(["git", "show", f"{CODE}:bot/{f}"], capture_output=True, check=True).stdout
    open(os.path.join(tmp, "bot", f), "wb").write(src)
ok = n = 0
mode = "J-0"
for nom, (sym, fam) in ACTIFS.items():
    bars, ref = os.path.join(DOSSIER, nom + ".csv"), os.path.join(DOSSIER, "sig_" + nom + ".csv")
    if not os.path.exists(bars):
        continue
    n += 1
    pre = os.path.join(DOSSIER, "prechauffage_" + nom + ".csv")
    out = os.path.join(tmp, "sig_" + nom + ".csv")
    if os.path.exists(pre):
        mode = "J-3->J"
        with open(bars) as f:
            f.readline()
            jour_j = f.readline()[:10]
        comb = os.path.join(tmp, "comb_" + nom + ".csv")
        with open(comb, "wb") as out_f:
            out_f.write(open(pre, "rb").read())
            with open(bars, "rb") as fb:
                fb.readline()
                out_f.write(fb.read())
        raw = os.path.join(tmp, "raw_" + nom + ".csv")
        subprocess.run([sys.executable, os.path.join(tmp, "bot", "claude_signaux_csv.py"), comb, sym, fam, raw],
                       capture_output=True, check=True)
        with open(raw) as f:
            r = csv.DictReader(f)
            kept = [row for row in r if (datetime.fromisoformat(row["ts_signal"].replace("Z", "+00:00")) - timedelta(minutes=1)).date().isoformat() == jour_j]
            with open(out, "w", newline="") as fo:
                w = csv.DictWriter(fo, fieldnames=r.fieldnames, lineterminator="\n")
                w.writeheader()
                w.writerows(kept)
    else:
        subprocess.run([sys.executable, os.path.join(tmp, "bot", "claude_signaux_csv.py"), bars, sym, fam, out],
                       capture_output=True, check=True)
    a, b = open(out, "rb").read(), (open(ref, "rb").read() if os.path.exists(ref) else b"")
    same = a == b and a != b""
    ok += same
    print(f"{nom:9s} {fam:6s} {mode:6s} {'IDENTIQUE' if same else 'DIFFERENT'} sha256={hashlib.sha256(a).hexdigest()[:16]}")
print(f"REPRO_J3 {'PASS' if n and ok == n else 'FAIL'} {ok}/{n} (mode {mode}, code {CODE}, dossier {DOSSIER})")
sys.exit(0 if n and ok == n else 1)
