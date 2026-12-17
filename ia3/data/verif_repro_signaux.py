#!/usr/bin/env python3
"""IA3 - verifie que le code de signal de la PR #1, au commit CODE (defaut 5e03eb7), regenere
octet pour octet les sig_*.csv d'un dossier de jour. Ne lit aucun P&L, ne modifie rien dans le depot.
Usage (racine du depot) : python3 ia3/data/verif_repro_signaux.py [DOSSIER] [CODE]"""
import hashlib, os, subprocess, sys, tempfile
DOSSIER = sys.argv[1] if len(sys.argv) > 1 else "claude/data/yahoo_9dec"
CODE = sys.argv[2] if len(sys.argv) > 2 else "5e03eb7"
# fichier -> (SYMBOLE, FAMILLE) ; --pas-ia2 = 5 (defaut du script)
ACTIFS = {"BTC-USD": ("BTC/USD", "crypto"), "ETH-USD": ("ETH/USD", "crypto"), "SOL-USD": ("SOL/USD", "crypto"),
          "EURUSD=X": ("EURUSD", "fx"), "GBPUSD=X": ("GBPUSD", "fx"), "USDJPY=X": ("USDJPY", "fx")}
tmp = tempfile.mkdtemp(prefix="repro_sig_")
os.makedirs(os.path.join(tmp, "bot"))
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    src = subprocess.run(["git", "show", f"{CODE}:bot/{f}"], capture_output=True, check=True).stdout
    open(os.path.join(tmp, "bot", f), "wb").write(src)
ok = n = 0
for nom, (sym, fam) in ACTIFS.items():
    bars, ref = os.path.join(DOSSIER, nom + ".csv"), os.path.join(DOSSIER, "sig_" + nom + ".csv")
    if not os.path.exists(bars):
        continue
    n += 1
    out = os.path.join(tmp, "sig_" + nom + ".csv")
    subprocess.run([sys.executable, os.path.join(tmp, "bot", "claude_signaux_csv.py"), bars, sym, fam, out],
                   capture_output=True, check=True)
    a, b = open(out, "rb").read(), (open(ref, "rb").read() if os.path.exists(ref) else b"")
    same = a == b and a != b""
    ok += same
    print(f"{nom:9s} {fam:6s} {'IDENTIQUE' if same else 'DIFFERENT'} sha256={hashlib.sha256(a).hexdigest()[:16]}")
print(f"REPRO {'PASS' if n and ok == n else 'FAIL'} {ok}/{n} (code {CODE}, dossier {DOSSIER})")
sys.exit(0 if n and ok == n else 1)
