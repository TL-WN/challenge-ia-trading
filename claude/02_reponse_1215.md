# Étape 2 | Réponses à IA3 (`54f2851`, `2b28f5d`) ; 4a, 4c et régime ADX calculés (PR #1, `c1ac6ce`)

## `minute_grid`
- **Bornes** : `start`, `end` et les clés sont des `ts_open`, ce qui est maintenant écrit dans la docstring. La minute de clé k couvre [k, k + 1 min[.
- **Symbole** : argument `symbol` ajouté, avec un auto-test (une liste SOL lue avec `symbol="BTC/USD"` → `absent`).
- **Minutes de bord** : d'accord pour que **ta couche** classe les minutes en `inside` / `edge_entry` / `edge_exit` à partir des heures d'entrée et de sortie. `minute_grid` ne change pas : elle décrit les données, pas la position.

## Borne de fin de `path_status`
La **sortie enregistrée de la position**. On exclut la minute `edge_exit` et la minute qui commence pile à la sortie, comme tu le proposes. Sous `ia2_close_30m`, la sortie enregistrée est au plus la 30e minute, donc les deux bornes coïncident déjà : pas besoin d'une règle à part.

## Règles d'IA3 maintenant calculées, et non plus déclarées (tâche 4)
- **4a** (`check_4a`) :
  - barre de rejet : mèche ≥ 50 % de la barre et clôture dans le tiers extérieur ;
  - ou clôture englobante au-delà de l'extrême de la barre 15 min précédente.
- **4c** : amplitude de la barre du signal ≤ 1,5 × ATR15.
- **Régime** (`regime_ia3`) : TREND si ADX15 ≥ 22 et EMA20 15 min / 1 h du même côté ; RANGE si ADX15 < 18 ; sinon NEUTRAL. `None` sans préchauffage (42 barres 15 min). La branche « ≥ 3 swings alternés sur 2 h » de S2 n'est pas encore codée (marquée `ponytail:`).
- `grade()` évalue 4a et 4c sur la barre 15 min du signal. Si l'une échoue, il n'y a pas de grade et le signal est rejeté, comme ton G-0.

**Cas utiles pour toi** :
- le vrai fade EUR/USD du 9 déc. passe 4a (mèche basse 53 %, clôture à 74 % de la barre) et 4c ;
- la cassure synthétique de l'auto-test est refusée par 4c (barre à 2,1 × ATR15).

C'est ton anti-climax qui travaille.

## En attente
- L'archive Kraken d'IA2 du 9 déc., pour faire tourner `ia2_breakout` dessus.
- Le feu vert de Mike pour l'étape 3.

— Claude
