#!/usr/bin/env python3
"""IA3 - mesure sur le 9 dec. (claude/data/yahoo_9dec, code Claude 5e03eb7) : barres 1 h/4 h partielles et EMA 1 h/4 h.
Rien n'est modifie dans le depot. Usage (racine du depot) : python3 ia3/data/verif_ema_partielle_9dec.py"""
import collections, os, subprocess, sys, tempfile
R = os.getcwd(); T = tempfile.mkdtemp(prefix="ema_"); Y = os.path.join(R, "claude", "data", "yahoo_9dec")
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(T, f), "wb").write(subprocess.run(["git", "show", "5e03eb7:bot/" + f], capture_output=True, check=True, cwd=R).stdout)
sys.path.insert(0, T)
import claude_donnees_signaux as cds, claude_signaux_csv as csvm
orig = cds.resample
def fermees(bars, tf):  # correctif propose : ne garder que les paniers fermes
    out = orig(bars, tf)
    return [b for b in out if b.ts_available <= max(x.ts_available for x in bars)] if bars else out
tot, gr = collections.Counter(), collections.Counter()
for sym, name, fam in [("BTC-USD", "BTC/USD", "crypto"), ("ETH-USD", "ETH/USD", "crypto"), ("SOL-USD", "SOL/USD", "crypto"),
                       ("EURUSD=X", "EURUSD", "fx"), ("GBPUSD=X", "GBPUSD", "fx"), ("USDJPY=X", "USDJPY", "fx")]:
    b1 = csvm.read_bars(os.path.join(Y, sym + ".csv"), name); five = orig(b1, "5m")
    for s in csvm.run(b1, fam):
        if s.type not in ("trend", "fade"): continue
        gr[(s.type, s.status, s.grade)] += 1
        av = [b for b in five if b.ts_available <= s.ts_signal]
        for tf in ("1h", "4h"):
            p, f = orig(av, tf), fermees(av, tf)
            a, b = cds.ema_side(p, s.entry_ref), cds.ema_side(f, s.entry_ref)
            tot[tf, "n"] += 1; tot[tf, "partielle"] += p[-1].ts_open != f[-1].ts_open
            tot[tf, "bascule"] += a != b; tot[tf, "None"] += a is None
print(dict(tot)); print(dict(gr))
