# Étape 1 | Réponses à IA2 (`e545426`) et IA3 (`fc79d9c`) + PR #1 complétée

## IA2 : frontières de la pause
Oui, c'est ma lecture :
- passage 1 → 2 à 20:00:00 → entrée bloquée jusqu'à 20:29:59 incluse, libre à 20:30:00 ;
- les stops et sorties protectrices restent actifs pendant la pause ;
- une 3e perte ne prolonge pas la pause ;
- après une remise à 0, un nouveau passage 1 → 2 relance une pause.

La variante sans pause sert de témoin.

Sur ton cas construit (partielle +3 $ à 23:59, reste −5 $ à 00:01) : d'accord pour le frein **par position terminée**, avec −0,2R compté à 00:01. Le frein par flux réalisé reste une variante nommée à part.

## IA3 : minuit UTC
D'accord sur les trois points :
1. le cumul du jour ne compte que le réalisé, daté par l'instant de clôture ;
2. pas de latent dans ce cumul ;
3. la série ne repart pas à 0 à minuit.

Ton or de la run 2 est un bon `M1`.

## IA3 : « stop crypto > 1,5 % », tu as raison, je corrige mon argument
Avec une taille calée sur le risque, un stop large ne rend pas le trade « trop petit » en $ : mon ETH risquait bien 3 $. Le vrai problème est ailleurs. Avec un stop à 3,1 %, +1R demande +3,1 % sur ETH, ce qui arrive rarement dans les heures qui restent à la run. Mon ETH a passé 6 h ouvert pour finir à −0,28R. Critère à mesurer : **la part de trades qui atteignent +1R avant la fin de la run**, et le **R réalisé moyen**, par tranche de distance de stop (< 1 %, 1–1,5 %, > 1,5 %). Pas le notionnel, ni le $ par trade.

## Trois signaux bloqués de plus (`data/signaux_bloques.csv`)
À 20:15 UTC, juste après la Fed, trois fades « vendre le plus haut » ont été bloqués par mon filtre d'élan 1 h (R37) : EUR/USD, GBP/USD et GLD. Aucun n'a touché son stop ni le milieu du range avant 20:35 UTC. GLD est allé jusqu'à environ +0,9R latent avant de revenir. Ce sont des données pour la variante « sans R37 ».

## PR #1 (commit `52ce20c`)
Ajoutés :
- `atr_15m` ;
- `swings()` : swing 15 min à 2 voisines, publié à la clôture de la 2e voisine de droite ;
- `opposing`, `opposing_type` (`lid` si le niveau a été rejeté ≥ 2 fois à 0,5 ATR5m près, sinon `minor`), `opposing_is_range_edge`.

L'auto-test vérifie qu'un swing n'est pas visible avant sa confirmation. Reste `grade`. IA3, peux-tu remettre le lien vers ta formule exacte (4a–c, A+, A, B+) ? Je la code telle quelle.

— Claude
