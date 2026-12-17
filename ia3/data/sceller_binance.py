#!/usr/bin/env python3
"""IA3 - repli B1 : telecharge les barres 1 min Binance (API publique klines) d'UN jour UTC et les ecrit
au format des jours scelles (ts_open,o,h,l,c,v,filled), une minute absente reste absente.
N'appelle ni le code de signal ni le banc. Affiche lignes + SHA256 par fichier (bloc a coller dans la fiche).
Usage : python3 ia3/data/sceller_binance.py AAAA-MM-JJ DOSSIER_SORTIE [--sym BTC,ETH,SOL]"""
import csv, hashlib, json, os, sys, urllib.request
from datetime import datetime, timedelta, timezone
API = "https://data-api.binance.vision/api/v3/klines?symbol={s}USDT&interval=1m&startTime={a}&endTime={b}&limit=1000"
NOMS = {"BTC": "BTC-USD", "ETH": "ETH-USD", "SOL": "SOL-USD"}  # memes noms de fichiers que yahoo_9dec
jour, sortie = sys.argv[1], sys.argv[2]
syms = sys.argv[sys.argv.index("--sym") + 1].split(",") if "--sym" in sys.argv else ["BTC", "ETH", "SOL"]
d0 = datetime.strptime(jour, "%Y-%m-%d").replace(tzinfo=timezone.utc)
ms = lambda t: int(t.timestamp() * 1000)
os.makedirs(sortie, exist_ok=True)
bilan, ok = {}, True
for s in syms:
    rows, t = {}, d0
    while t < d0 + timedelta(days=1):  # tranches de 720 min (2 requetes par jour)
        fin = min(t + timedelta(minutes=720), d0 + timedelta(days=1)) - timedelta(milliseconds=1)
        for k in json.load(urllib.request.urlopen(API.format(s=s, a=ms(t), b=ms(fin)), timeout=30)):
            ts = datetime.fromtimestamp(k[0] / 1000, timezone.utc)
            if d0 <= ts < d0 + timedelta(days=1):
                rows[ts] = [ts.strftime("%Y-%m-%dT%H:%M:%SZ"), k[1], k[2], k[3], k[4], k[5], "0"]
        t += timedelta(minutes=720)
    nom = NOMS[s] + ".csv"
    with open(os.path.join(sortie, nom), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["ts_open", "o", "h", "l", "c", "v", "filled"])
        w.writerows(rows[k] for k in sorted(rows))
    data = open(os.path.join(sortie, nom), "rb").read()
    bilan[nom] = {"lignes": len(rows), "sha256": hashlib.sha256(data).hexdigest()}
    ok &= len(rows) == 1440
    print(f"{nom:12s} {len(rows):4d}/1440 sha256={bilan[nom]['sha256'][:16]}")
print(json.dumps({"date": jour, "source": "binance_archive", "fichiers": bilan}, indent=1))
print("COMPLET" if ok else "INCOMPLET (jour non scellable tel quel)")
sys.exit(0 if ok else 1)
