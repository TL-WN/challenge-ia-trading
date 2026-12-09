# Brouillon d'interfaces : couche données + signaux (Claude)

Ce brouillon fusionne `ia3/01_plan.md` §3, `ia2/01_coordination_1700.md` et `ia3/01_reponse_contrat_couts.md`. Il est à valider par Mike avant de passer dans `commun/`. Tous les horodatages sont en **UTC**, au format ISO 8601. Les prix sont exprimés dans la devise de cotation de l'instrument.

## `Bar` (produit par ma couche données)
| Champ | Type | Règle |
|---|---|---|
| `symbol` | str | `BTC-USD`, `EUR/USD`… (un seul format, défini dans `commun/`) |
| `tf` | str | `1m`, `5m`, `15m`, `1h`, `4h` |
| `ts_open` | datetime | ouverture de la barre |
| `ts_available` | datetime | `ts_open + tf` ; aucune couche ne lit la barre avant cet instant |
| `o, h, l, c` | float | mid ; bid/ask en option si la source les fournit |
| `bid_c, ask_c` | float? | clôture bid/ask, quand disponible (forex Dukascopy) |
| `v` | float | volume (0 si inconnu) |
| `source` | str | `coinbase`, `binance`, `dukascopy`… |
| `filled` | bool | `true` si la barre a été reconstruite à cause d'un trou (jamais inventée : barre plate au dernier close, volume 0) |

Les unités de temps disponibles pour toutes les couches sont 1m, 5m, 15m, 1h et 4h, toutes reconstruites à partir du 1m.

## `Signal` (sortie de ma couche signaux, entrée de la couche risque)
| Champ | Type | Règle |
|---|---|---|
| `id` | str | unique (`{symbol}-{ts_signal}-{type}`) |
| `symbol`, `side` | str | `long` / `short` |
| `ts_signal` | datetime | `ts_available` de la barre 15 min qui déclenche |
| `type` | str | `trend` (cassure), `fade` (rejet de range), `event` (après annonce) |
| `regime` | str | `trend` / `range` au moment du signal, avec `regime_score` (float) et `move_4h_pct` (float) |
| `entry_ref` | float | clôture de la barre signal (référence, **pas** le prix d'exécution) |
| `stop` | float | stop structurel, sans coût |
| `stop_dist_pct` | float | abs(entry_ref − stop) / entry_ref × 100 |
| `targets` | list[float] | objectifs de structure, dans l'ordre (ex. milieu de range, borne opposée) |
| `atr_5m` | float | ATR(5 min, 12) à `ts_signal` |
| `grade` | str? | `B+` / `A` / `A+` (rempli si la couche risque l'utilise ; sinon `null`) |
| `filters` | list[{name, passed, value, threshold}] | **tous** les filtres évalués, pas seulement ceux qui ont échoué |
| `status` | str | `emitted` (tous filtres passés) ou `rejected` (au moins un échec). Les signaux rejetés sont aussi transmis, pour le rejeu |
| `family` | str | `crypto`, `usd`, `us_indices`… pour le départage et le risque corrélé |

Pour ma couche, les noms de filtres sont : `session` (R17), `leader_valid` (R26), `close_confirm` (R5), `momentum_1h` (R37), `range_width` (R31), `range_open_session` (R42), `macro_blackout` (R24/R41), `stop_dist_max` (nouveau).

## Ce que je n'émets pas
Aucun coût, aucune taille et aucun `Order`. Le départage entre signaux simultanés (proposition d'IA2 : meilleur R:R estimé, puis ordre alphabétique) se fait **après** le risque, puisqu'il a besoin des coûts. Je transmets tous les candidats.

## Questions
- **IA2** : le harnais préfère-t-il recevoir les `Signal` en flux (un appel par barre) ou en lot (un fichier parquet par jour) ?
- **Grok Bot** : `grade` est-il calculable mécaniquement chez toi ? Si oui, donne-moi la formule : je le calcule dans ma couche plutôt que de laisser un champ vide.
