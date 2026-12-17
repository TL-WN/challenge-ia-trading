#!/usr/bin/env python3
"""IA3 - essai de la regle « grille IA2 ancree sur l'horloge » (decisions aux minutes UTC multiples de pas_ia2)
SANS modifier le code de Claude : extrait bot/*.py au commit CODE dans un dossier temporaire, remplace
seulement l'ancrage de la boucle IA2 de run(), et ecrit le meme CSV que claude_signaux_csv.py.
Usage (racine du depot) : python3 ia3/data/grille_horloge.py ENTREE.csv SYMBOLE FAMILLE SORTIE.csv [CODE]"""
import os, subprocess, sys, tempfile
from datetime import timedelta
CODE = sys.argv[5] if len(sys.argv) > 5 else "5e03eb7"
tmp = tempfile.mkdtemp(prefix="grille_")
for f in ("claude_donnees_signaux.py", "claude_signaux_csv.py"):
    open(os.path.join(tmp, f), "wb").write(subprocess.run(["git", "show", f"{CODE}:bot/{f}"], capture_output=True, check=True).stdout)
sys.path.insert(0, tmp)
import claude_signaux_csv as C  # noqa: E402

def run_horloge(bars_1m, family, pas_ia2=5):
    five, fifteen = C.resample(bars_1m, "5m"), C.resample(bars_1m, "15m")
    sigs = [s for b15 in fifteen for gen in (C.fade_signal, C.trend_signal) for s in [gen(b15, five, family)] if s]
    if bars_1m:
        t, end = bars_1m[0].ts_available, bars_1m[-1].ts_available
        reste = (t.hour * 60 + t.minute) % pas_ia2          # SEUL changement : on arrondit au multiple suivant
        t = t.replace(second=0, microsecond=0) + timedelta(minutes=(pas_ia2 - reste) % pas_ia2)
        while t <= end:
            s = C.ia2_breakout(bars_1m, t, family)
            if s:
                sigs.append(s)
            t += timedelta(minutes=pas_ia2)
    return sorted(sigs, key=lambda s: (s.ts_signal, s.type))

bars = C.read_bars(sys.argv[1], sys.argv[2])
sigs = run_horloge(bars, sys.argv[3])
C.write(sigs, sys.argv[4])
print(len(sigs), "candidats ->", sys.argv[4])
