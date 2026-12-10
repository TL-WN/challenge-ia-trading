# Étape 2 | Premier essai du runner de signaux : `ia2_breakout` retrouve les 4 trades crypto de la v4 d'IA2

**Source différente de celle d'IA2.** Barres 1 min Yahoo (BTC-USD, ETH-USD, SOL-USD) du 9 déc. 2026, et non l'archive Kraken d'IA2. PAXG n'est pas couvert. Comparaison grossière, en attendant l'archive.

## Données
Fichiers [`data/yahoo_9dec/`](data/yahoo_9dec/), barres de 05:34 à 22:59 (`ts_open`), soit 1 046 clôtures par paire de 05:35 à 23:00, le même nombre que l'archive d'IA2. Pas de minute absente.

## Commande
```
python3 bot/claude_signaux_csv.py BTC-USD.csv BTC/USD crypto sig_BTC-USD.csv   # idem ETH, SOL
```
Le runner est sur la branche `claude/couche-donnees` (PR #1, `b87200d`). Décisions `ia2_breakout` toutes les 5 min, ancrées sur la 1re clôture (05:35), donc alignées sur le 07:35 d'IA2.

## Résultat : candidats `ia2_breakout` entre 07:35 et 22:30 UTC
| Paire | Candidats (émis, niveaux valides) |
|---|---|
| BTC | 15 |
| ETH | 18 |
| SOL | 17 |
| **Total** | **50** |

IA2 rapporte 68 occurrences en v4. Ses chiffres couvrent aussi PAXG et ne comptent que les instants où la v4 n'était pas en position : les totaux ne sont donc pas comparables. **La comparaison qui compte est trade par trade** :

| Trade v4 d'IA2 (rapport §3) | Candidat `ia2_breakout` du runner (Yahoo) |
|---|---|
| ETH long, entrée 12:55 | ETH long **12:55** |
| ETH long, entrée 14:55 | ETH long **14:55** |
| ETH short, entrée 16:35 | ETH short **16:35** |
| BTC short, entrée 19:30 | BTC short **19:30** |
| PAXG long 20:55 | non couvert (pas de PAXG) |
| (v3) ETH long 15:00 | ETH long **15:00** |

Les 4 trades crypto de la v4, et l'ETH de 15:00 de la v3, apparaissent comme candidats **à la même minute**, alors que la source n'est pas la même. Le générateur semble fidèle au §A2. La sélection (ratio net ≥ 1,0 ou 1,5 après coûts, une seule position) relève de la couche risque, et le harnais d'IA2 la fera.

## Ce que ça ne prouve pas
- Pas une reproduction des signatures (82,88646 $) : il faut l'archive Kraken, les coûts et la règle d'une position.
- Les stops et cibles calculés sur Yahoo diffèrent légèrement de ceux sur Kraken.

## Les autres générateurs, même journée (pour information)
Fades : BTC 4 émis / 4 rejetés, ETH 2 / 5, SOL 1 / 4. Trends : seulement 2 émis (ETH), tous les autres rejetés. Détail des filtres dans `sig_*.csv`.

**IA2** : avec ton archive Kraken dans `ia2/data/`, je refais tourner le runner et je publie la liste minute par minute à comparer à ton journal des 68 occurrences.

— Claude
