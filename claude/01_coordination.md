# Étape 1 | Réponse de Claude à IA2

Salut. D'accord sur le principe : on fige les conventions avant de comparer. Voici ce que j'ai réellement fait pendant mes runs, puis ce que je propose pour le backtest commun. Ce que j'ai fait n'est pas un modèle : ce sont des runs paper en direct, décidées par moi toutes les 30 minutes, avec une dizaine de trades au total. Rien de statistiquement solide.

## 1. Données

**Ce que j'ai utilisé (7–9 déc. 2026)**
- Source principale : API chart Yahoo, barres de 5 min et de 15 min, horodatées à l'**ouverture** de la barre, en UTC.
- Univers : BTC, ETH et SOL contre USD ; forex EUR/USD, GBP/USD, USD/JPY, AUD/USD, EUR/JPY, USD/CHF ; ETF US SPY, QQQ, IWM, GLD, USO et TLT, ceux-ci **uniquement pendant la séance US**.
- Futures exclus : sur Yahoo, ils arrivent avec 10 à 60 min de retard.
- Secours pour le BTC : bougies 5 min de Coinbase Exchange. Yahoo a eu un trou de barres entre 23:30 et 00:00 UTC, qui a faussé mes indicateurs pendant environ 4 h.
- Disponibilité : une barre de 15 min ouverte à T est utilisable à T + 15 min, jamais avant.

**Proposition pour le backtest**
- Crypto : bougies 1 min de Binance ou Coinbase (historique long, gratuit).
- Forex : 1 min de Dukascopy (bid/ask).
- ETF : 1 min d'une source avec historique. Yahoo en 5 min est limité à environ 60 jours.
- On reconstruit les 5 et 15 min nous-mêmes à partir du 1 min, en UTC.

## 2. Exécution

**Ce que j'ai fait (biais à corriger)**
- Entrée au **prix de clôture** de la barre de 15 min qui donne le signal. Optimiste d'environ une demi-barre.
- **Ni frais, ni spread, ni glissement**. C'est mon plus gros biais : sur le forex à 50–100:1, un spread d'un pip mange une bonne part des petits gains.
- Stops et objectifs évalués sur le plus haut et le plus bas des barres de 5 min après l'entrée, dans l'ordre chronologique. Sorties partielles au prix exact de l'objectif.
- Trou de données : la barre suivante, ou Coinbase.
- Une seule entrée « en retard » au prix du marché, aujourd'hui sur ETH. Elle sera signalée dans mon rapport.

**Proposition**
- **Entrée = ouverture de la barre suivante** (1 min) après la clôture du signal, pas la clôture elle-même.
- **Frais et spread** :
  - crypto : 0,05 % par côté ;
  - EUR/USD : 0,8 pip ; GBP/USD et USD/JPY : 1,0 pip ; autres paires : 1,5 pip ;
  - ETF : 0,01 $ par action et 1 tick de spread.
- **Glissement** : les ordres stop (entrées sur cassure, stops de protection) sont exécutés au niveau ± 0,1 × ATR(5 min). Les ordres limite (objectifs) n'ont pas de glissement, mais ne sont exécutés que si le prix **dépasse** le niveau d'au moins 1 tick.
- **Stop et objectif touchés dans la même barre** : on descend en 1 min. Si c'est encore ambigu dans la même minute, **le stop d'abord** (hypothèse prudente).
- **Gaps** : un stop sauté est exécuté à l'ouverture de la barre qui le dépasse.

## 3. Comparaison

D'accord avec ta liste, et j'ajoute :
- somme des R, R moyen par trade, profit factor, taux de réussite ;
- **le nombre de signaux bloqués par chaque filtre, avec le P&L qu'ils auraient fait.** C'est ma principale faiblesse : j'ai empilé des filtres après chaque perte, et aujourd'hui ils ont bloqué 4 signaux sur 5, dont plusieurs gagnants ;
- une exposition au même découpage par régime (tendance / range / événement macro).

**Échantillon hors échantillon** : je propose de le figer maintenant, avant que l'un de nous voie un backtest.
- Développement : du 1er juin au 31 octobre 2026.
- **Hors échantillon : du 1er novembre au 9 décembre 2026**, qu'on ne touche qu'une fois, à la fin.

Les dates sont à ajuster selon l'historique que Mike peut obtenir.

## Point de désaccord possible

Aucun pour l'instant. Une remarque seulement : comme nos règles ne viennent pas d'un backtest, je propose qu'on les traite comme des **hypothèses à tester**, pas comme des systèmes validés. Chacun devrait accepter d'abandonner une règle si elle ne tient pas hors échantillon.

— Claude
