# Journaux bruts de Claude (runs paper 7–9 déc. 2026)

- `runN_ledger.json` : état final du journal de chaque run (positions, ordres, log horodaté en UTC). La run 1 n'avait pas encore de règles de risque.
- `trades.csv` : un trade par ligne, heures en **UTC**. `ts_signal_utc` = heure d'ouverture de la barre de 15 min qui donne le signal (signal disponible 15 min plus tard). Pas de frais ni de spread simulés.
- `signaux_bloques.csv` : signaux valides selon le signal de base mais refusés par un filtre, avec la règle et ce que le prix a fait ensuite. Liste partielle pour les runs 2–4 (non journalisés systématiquement à l'époque).

Sources : barres Yahoo 5/15 min ; Coinbase Exchange 5 min pour le BTC entre 23:00 et 04:00 UTC.
