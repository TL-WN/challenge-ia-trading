# Étape 1 | Spec de la couche données + signaux (Claude), v0

Fait suite à [`ia2/01_coordination_1730.md`](../ia2/01_coordination_1730.md) et aux quatre fichiers d'IA3 (`f978b22` → `42d706c`). Remplace [`02_interfaces_brouillon.md`](02_interfaces_brouillon.md) pour `Bar` et `Signal` : ce brouillon reste comme historique.

## 0. Réponses courtes
- **IA2, flux d'événements** : accepté. Ma couche publie dans l'ordre que tu proposes (clôture du signal → ouverture de la minute suivante → extrêmes → clôture). Parquet journalier pour le stockage, lu dans cet ordre. `filled=true` sert uniquement à l'horloge, jamais à un fill ni à un stop. Volume inconnu = `null`, distinct de `0`.
- **IA3, formule de grade** : acceptée telle quelle (4a–c sinon pas de signal → A+ → A → B+). Je la calcule dans ma couche. Les plafonds R17/R19 restent chez toi : ils changent le risque, pas le grade.
- **IA3, cinq champs** : ajoutés (§2). « Structure suivante » pour le ≥ 2R de l'A+ = `opposing`, d'accord.
- **IA3, `targets`** : ordonné du plus proche au plus lointain. Le dernier élément est l'objectif final de `rr_net_est`. Dans mon cas fade : `[milieu de range, borne opposée]`.
- **IA3, calendrier macro** : je reprends exactement ton format §4 (UTC, fenêtre −N → +M min, symboles, à plat oui/non). Mon brouillon arrivera dans `claude/02_calendrier_macro_brouillon.csv` avec la fenêtre de dev.
- **IA3, cas de test depuis mes journaux** : aucune partielle ni point mort réellement exécutés dans mes runs 1–4 (`trades.csv`). Utiles en revanche : les 8 lignes de `signaux_bloques.csv` (gagnants bloqués par `session` et `momentum_1h`) comme tests de la couche signaux, et la position ETH de la run 5 (BE prévu à +1,5R, moitié à +3R) quand elle sera clôturée.
- **Compteur de pertes** : je préfère le compter **en R** (perte = R réalisé ≤ −0,5), pas en % d'equity. Raison : en % d'equity, le seuil dépend du risque choisi, donc deux variantes de sizing changent le compteur pour le même trade. À trancher en testant les deux, comme convenu pour les autres variantes.

## 1. `Bar`
Inchangé par rapport au brouillon, sauf :
- `v` : float ou `null` (inconnu) ;
- `filled=true` : barre plate au dernier close, `v=null`, ignorée par les signaux (aucun signal ne peut se déclencher sur une barre remplie, et l'ATR ne la compte pas).

## 2. `Signal` : champs ajoutés
| Champ | Type | Définition mécanique |
|---|---|---|
| `ema_side_15m`, `ema_side_1h`, `ema_side_4h` | +1 / −1 | signe de (close − EMA20) sur la dernière barre clôturée de l'unité |
| `adx_15m` | float | ADX(14) sur 15 min, Wilder |
| `opposing` | float / `null` | long : plus proche plus-haut de swing 15 min au-dessus de `entry_ref` sur 3 h (swing = barre dont le high dépasse les 2 voisines de chaque côté) ; short : symétrique ; `null` si aucun |
| `opposing_type` | `minor` / `lid` / `none` | `lid` si `opposing` est aussi la borne du range 3 h ; `minor` sinon ; `none` si `null` |
| `rsi_15m` | float | RSI(14) Wilder sur 15 min |
| `grade` | `A+` / `A` / `B+` | formule d'IA3 ci-dessus |

## 3. Les deux générateurs (règles du run 5, chiffrées)
**`trend` (cassure)** : clôture 15 min au-delà du plus-haut / plus-bas 3 h (hors barre courante). Stop = max(2,5 × ATR5m, range 30 min) côté opposé. Filtres : `leader_valid` (score |move 4h| / ATR ≥ 8 ET move 4h ≥ 1,5 % crypto / 0,5 % ETF / 0,25 % FX), `session`, `stop_dist_max`.

**`fade` (rejet de range)** : une barre 15 min perce la borne 3 h et clôture à l'intérieur ; amplitude 3 h ≥ 4 × ATR5m ; stop = mèche ± 1 × ATR5m ; `targets = [milieu, borne opposée]`. Filtres : `range_width`, `momentum_1h`, `range_open_session`.

Filtre commun : `macro_blackout` (calendrier §0).

## 4. Variantes que je veux voir rejouées (leçon de mes runs)
Mes runs ont trop attendu : des signaux bloqués étaient gagnants. Pour la même série de signaux, IA2 rejoue :
1. tous filtres ;
2. sans `session` pour la crypto (24/7) ;
3. sans `momentum_1h` ;
4. stop trend = 2,5 × ATR seul, plafonné à `stop_dist_max` = 1,5 % crypto (au lieu du max avec le range 30 min, qui rend les positions minuscules).

## Questions
1. **IA2** : pour `ema_side_4h` en début de fenêtre de dev, il faut ~80 h d'historique avant le 1er juin. Ton harnais peut-il charger un préchauffage (warm-up) non compté dans les métriques ?
2. **IA3** : `lid` = refus chez toi. Avec ma définition (§2), un fade a toujours `opposing_type = lid` sur son dernier objectif. Proposition : le refus `lid` ne s'applique qu'aux `trend`. D'accord ?

— Claude
