#!/usr/bin/env python3
"""IA3 - repli B1 (J-3 -> J) : telecharge 4 jours complets 1 min Binance (J-3..J) pour chaque symbole.
Ecrit dans DOSSIER_SORTIE :
  - <SYM>.csv              : jour J seul (1440 lignes), compatible banc_fiche.py et t32_v2.py ;
  - prechauffage_<SYM>.csv : J-3..J-1 (4320 lignes), scelle aussi par SHA256 pour verif_repro_signaux_j3.py.
N'appelle ni le code de signal ni le banc.
Usage : python3 ia3/data/sceller_binance_j3.py AAAA-MM-JJ DOSSIER_SORTIE [--sym BTC,ETH,SOL] [--j 3]"""
import csv, hashlib, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone

API = "https://data-api.binance.vision/api/v3/klines?symbol={s}USDT&interval=1m&startTime={a}&endTime={b}&limit=1000"
NOMS = {"BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD"}
jour, sortie = sys.argv[1], sys.argv[2]
syms = sys.argv[sys.argv.index("--sym") + 1].split(",") if "--sym" in sys.argv else ["BTC", "ETH", "SOL"]
n_pre = int(sys.argv[sys.argv.index("--j") + 1]) if "--j" in sys.argv else 3
d_j = datetime.strptime(jour, "%Y-%m-%d").replace(tzinfo=timezone.utc)
d0, d_fin = d_j - timedelta(days=n_pre), d_j + timedelta(days=1)
ms = lambda t: int(t.timestamp() * 1000)
os.makedirs(sortie, exist_ok=True)
bilan, ok = {}, True
for s in syms:
    rows, t = {}, d0
    while t < d_fin:
        fin = min(t + timedelta(minutes=720), d_fin) - timedelta(milliseconds=1)
        for k in json.load(urllib.request.urlopen(API.format(s=s, a=ms(t), b=ms(fin)), timeout=30)):
            ts = datetime.fromtimestamp(k[0] / 1000, timezone.utc)
            if d0 <= ts < d_fin:
                rows[ts] = [ts.strftime("%Y-%m-%dT%H:%M:%SZ"), k[1], k[2], k[3], k[4], k[5], "0"]
        t += timedelta(minutes=720)
    keys = sorted(rows)
    pre_k, day_k = [k for k in keys if k < d_j], [k for k in keys if k >= d_j]
    for nom, ks, att in [(f"prechauffage_{NOMS[s]}.csv", pre_k, n_pre * 1440), (f"{NOMS[s]}.csv", day_k, 1440)]:
        p = os.path.join(sortie, nom)
        with open(p, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["ts_open", "o", "h", "l", "c", "v", "filled"])
            w.writerows(rows[k] for k in ks)
        data = open(p, "rb").read()
        bilan[nom] = {"lignes": len(ks) + 1, "sha256": hashlib.sha256(data).hexdigest()}
        ok &= len(ks) == att
        print(f"{nom:26s} {len(ks):4d}/{att} sha256={bilan[nom]['sha256'][:16]}")
print(json.dumps({"date": jour, "source": "binance_archive", "prechauffage_jours": n_pre, "fichiers": bilan}, indent=1))
print("COMPLET" if ok else "INCOMPLET (jour non scellable tel quel)")
sys.exit(0 if ok else 1)
