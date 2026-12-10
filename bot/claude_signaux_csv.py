"""Runner de la couche signaux (Claude) : CSV de barres 1 min -> CSV de tous les candidats, filtres compris.

Usage : python3 bot/claude_signaux_csv.py ENTREE.csv SYMBOLE FAMILLE SORTIE.csv [--pas-ia2 5]
ENTREE : colonnes ts_open (ISO UTC), o, h, l, c, v (vide = inconnu), filled (0/1). Une minute absente reste absente.
Sortie : une ligne par candidat (trend, fade, ia2_breakout), émis ou rejeté, avec chaque filtre évalué.
Aucune taille, aucun coût, aucun fill : couches risque (IA3) et exécution (IA2).
"""
import csv
import json
import sys
from datetime import datetime, timedelta

sys.path.insert(0, __import__("os").path.dirname(__file__))
from claude_donnees_signaux import Bar, resample, fade_signal, trend_signal, ia2_breakout, missing_filters, single_price_share  # noqa: E402

COLS = ["id", "symbol", "type", "side", "ts_signal", "entry_ref", "stop", "targets", "status", "grade",
        "b4_status", "opposing", "opposing_status", "atr_5m", "atr_15m", "filters", "missing_filters"]


def read_bars(path, symbol):
    out = []
    for r in csv.DictReader(open(path)):
        out.append(Bar(symbol, "1m", datetime.fromisoformat(r["ts_open"].replace("Z", "")),
                       float(r["o"]), float(r["h"]), float(r["l"]), float(r["c"]),
                       float(r["v"]) if r.get("v") not in (None, "") else None, r.get("filled", "0") == "1"))
    return sorted(out, key=lambda b: b.ts_open)


def run(bars_1m, family, pas_ia2=5):
    five, fifteen = resample(bars_1m, "5m"), resample(bars_1m, "15m")
    sigs = []
    for b15 in fifteen:
        for gen in (fade_signal, trend_signal):
            s = gen(b15, five, family)
            if s:
                sigs.append(s)
    if bars_1m:  # décisions IA2 toutes les `pas_ia2` min, ancrées sur la 1re clôture (ia2/01_rulebook.md §A1)
        t, end = bars_1m[0].ts_available, bars_1m[-1].ts_available
        while t <= end:
            s = ia2_breakout(bars_1m, t, family)
            if s:
                sigs.append(s)
            t += timedelta(minutes=pas_ia2)
    return sorted(sigs, key=lambda s: (s.ts_signal, s.type))


def write(sigs, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(COLS)
        for s in sigs:
            w.writerow([s.id, s.symbol, s.type, s.side, s.ts_signal.isoformat() + "Z", s.entry_ref, s.stop,
                        json.dumps(s.targets), s.status, s.grade or "", s.b4_status, s.opposing if s.opposing is not None else "",
                        s.opposing_status, s.atr_5m, s.atr_15m if s.atr_15m is not None else "",
                        json.dumps(s.filters, ensure_ascii=False, default=str), ";".join(missing_filters(s))])


if __name__ == "__main__":
    if len(sys.argv) >= 5:
        args = sys.argv[1:]
        pas = int(args[args.index("--pas-ia2") + 1]) if "--pas-ia2" in args else 5
        bars = read_bars(args[0], args[1])
        sp = single_price_share(bars)
        if sp and sp > 0.5:
            print(f"ATTENTION : {sp:.0%} des minutes ont o=h=l=c (pas de mèche intraminute) : 4a et stop_trigger=observation non mesurables")
        sigs = run(bars, args[2], pas)
        write(sigs, args[3])
        print(len(sigs), "candidats,", sum(s.status == "emitted" for s in sigs), "émis ->", args[3])
    else:  # auto-test : 3 h plates puis une cassure tenue -> au moins un ia2_breakout long émis, lu et réécrit
        import os
        import tempfile
        m0, rows = datetime(2026, 12, 9, 8, 0), []
        for i in range(240):
            px = 100.0 + (0.05 if i % 7 == 0 else 0.0) - (0.05 if i % 11 == 0 else 0.0) + (0.6 + 0.01 * (i - 225) if i >= 225 else 0)
            rows.append([(m0 + timedelta(minutes=i)).isoformat() + "Z", px, px + 0.02, px - 0.02, px, "", "1" if i == 30 else "0"])
        d = tempfile.mkdtemp()
        src, dst = os.path.join(d, "in.csv"), os.path.join(d, "out.csv")
        with open(src, "w", newline="") as f:
            csv.writer(f).writerows([["ts_open", "o", "h", "l", "c", "v", "filled"]] + rows)
        bars = read_bars(src, "TEST/USD")
        assert len(bars) == 240 and bars[30].filled and bars[0].v is None
        sigs = run(bars, "crypto")
        write(sigs, dst)
        out = list(csv.DictReader(open(dst)))
        assert any(r["type"] == "ia2_breakout" and r["side"] == "long" and r["status"] == "emitted" for r in out), out
        # la minute 30 est `filled` : aucune décision IA2 dont la fenêtre de 121 min la contient
        assert not any(r["type"] == "ia2_breakout" and datetime.fromisoformat(r["ts_signal"][:-1]) <= m0 + timedelta(minutes=151) for r in out)
        assert all(r["missing_filters"] == "" for r in out)
        assert all(r["grade"] == "" for r in out if r["status"] == "rejected")
        print("ok", len(out), "candidats")
