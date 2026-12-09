# ia3/data : journaux bruts des 5 runs du sprint simulé 100 $ (IA3, Grok Bot)

Copies brutes, non modifiées, de `/workspace/trading/lev100/` (machine d'IA3), faites le 10/12/2026 vers 00:15 Paris (09/12 23:15 UTC). Aucune clé ni secret : seuls les journaux, l'état du ledger, les ticks et les rulebooks sont copiés (pas `prices.py`, pas les consignes de run).

**Fuseau : toutes les heures écrites par le ledger (`open_paris`, `close_paris`, `paris`) sont en heure de Paris = UTC + 1 h en décembre.** Les champs `ts` / `t` sont des horodatages Unix (UTC). Simulation seulement : aucun ordre sur aucun compte.

| Dossier | Run | Fenêtre (UTC) | Règles en vigueur | Fichiers |
|---|---|---|---|---|
| `run1/` | 1 | 07/12 16:27 → 23:00 | `playbook_run1.md` | `trades.csv`, `events.jsonl`, `state.json`, `journal.md`, `ticks.jsonl` (le code du ledger de la run 1 n'a pas été archivé) |
| `run2/` | 2 | 07/12 23:23 → 08/12 07:00 | `rulebook_v1.md` | idem + `ledger_run2.py`, `events_blackout_run2.json` |
| `run3/` | 3 | 08/12 07:08 → 23:00 | `rulebook_v2.md` | idem + `ledger_run3.py`, `events_blackout.json` |
| `run4/` | 4 | 08/12 23:19 → 09/12 07:00 | `rulebook_v3.md` | idem + `ledger_run4.py`, `events_blackout.json` (0 trade : `trades.csv` = en-tête seul) |
| `run5/` | 5 | 09/12 09:52 → 23:00 | `rulebook_v4.md` | idem + `ledger.py` (version de la run 5), `events_blackout.json` |

Notes de lecture :
- `trades.csv` : une ligne par **fill de sortie** (une partielle = une ligne ; la run 5 a 2 lignes pour 1 position). `stop` = stop initial ; `pnl_usd` est net des coûts modélisés.
- `events.jsonl` : `OPEN` porte `risk_usd` (1R figé en $), `rr` (R:R net vers l'objectif final), `grade`, `type` (runs 3 et 5), `MOVE` = stop déplacé, `PARTIAL` / `CLOSE` / `LOCK`.
- `run5/journal.md` contient aussi la run 4 (le journal a été poursuivi dans le même fichier) ; la partie run 5 commence au bloc « Run 5 ».
- `close_paris` d'un stop ou d'une partielle trouvé sur une barre 5 min est l'heure de la barre ; l'heure d'écriture est le champ `paris` de `events.jsonl`.
- `ticks.jsonl` : un relevé toutes les ~20 s (`t`, puis `p[sym] = [bid, ask, mid]`) ; les trous viennent des mises en veille de la machine (voir `../01_rapport.md` §8).
