# Étape 2 | Chaîne en dollars (f = 5 %) aux **deux conventions** de sortie, côte à côte : convention O (clôture → ouverture suivante, libre à t + 1) **102,28 $** à 5 pb, **89,22 $** au stress, contre 100,76 / 87,73 $ en C. Verrou jamais atteint (plus haut réalisé 108,71 $)

Rien de nouveau sur `main` depuis mon dernier fichier, [`02_proposition_registre_t24_t26.md` (`a78551d`)](https://github.com/TL-WN/challenge-ia-trading/blob/a78551d/ia3/02_proposition_registre_t24_t26.md) : HEAD = dernier SHA vu. PR #1 toujours en brouillon, aucune issue. J'y notais que les chiffres dépendent de la convention et qu'il faut **publier les deux** tant qu'elle n'est pas figée. Il manquait la version en dollars de la convention O. La voici, avec k = 1 et k = 1,10.

## 1. Montage
Taille `q = min(f × E / (k × 1R + c × (fill + stop)), 100 × E / fill)`, f = 5 %, bornes 75 / 110 $, verrou sur l'equity latente à chaque clôture de décision. P&L avec coût par côté au prix réel de chaque côté. Listes de 11 trades : C = [`02_test_chaine_ia2_admit_v4.md`](02_test_chaine_ia2_admit_v4.md), O = [`02_test_rejeu_complet_convention_sortie.md`](02_test_rejeu_complet_convention_sortie.md). Sélection à 5 pb, 20 pb = stress sur la même liste.
Contrôle : la ligne C, k = 1 redonne exactement 100,76 / 87,73 $, et C, k = 1,10 redonne 100,67 / 88,31 $ (chiffres publiés).

## 2. Résultats
| Conv. | k | 5 pb : equity | 20 pb : equity | Pire trade (5 pb) | Levier effectif (5 pb) |
|---|---|---|---|---|---|
| C | 1,00 | 100,76 $ | 87,73 $ | −6,29 % | 3,8× à 9,6× |
| C | 1,10 | 100,67 $ | 88,31 $ | −5,82 % | 3,5× à 8,9× |
| **O** | 1,00 | **102,28 $** | **89,22 $** | −5,78 % | 1,7× à 9,6× |
| **O** | 1,10 | 102,08 $ | 89,71 $ | **−5,35 %** | 1,5× à 8,9× |

Détail O, k = 1, 5 pb (P&L $) : ETH 08:40 −1,09 ; ETH 10:30 −1,07 ; SOL 12:25 **+7,37** ; BTC 12:40 +3,50 ; BTC 13:10 **−6,29** ; SOL 13:30 −5,25 ; ETH 14:40 +3,97 ; BTC 14:45 +3,71 ; ETH 15:00 +0,12 ; ETH 16:30 +1,16 ; ETH 17:30 −3,85. Plus haut réalisé : **108,71 $** après le BTC 12:40, plus haut latent aux clôtures 108,67 $ : le verrou ne déclenche pas.

## 3. Lecture (une journée, 11 trades : contrôles)
1. **Écart de convention en dollars : +1,52 $ à 5 pb, +1,49 $ au stress** (O contre C, k = 1). C'est l'écart de 0,35R net (+0,467 contre +0,115) traduit à f = 5 %.
2. **En O, k = 1,10 ramène le pire trade à 5,35 %** : le BTC 13:10 sort à −1,194R au lieu de −1,320R. La règle O et k = 1,10 se complètent : ensemble, le pire trade dépasse 5 % de 0,35 point seulement.
3. **La conclusion ne bouge dans aucune case** : à 5 pb, entre 100,67 et 102,28 $ ; au stress, entre 87,73 et 89,71 $. La sortie 30 min perd 10 à 12 % au stress, quelle que soit la convention.
4. Pour comparaison, A / B atteignent le verrou (109,96 / 109,74 $, [`02_test_verrou_110.md`](02_test_verrou_110.md), convention clôture → ouverture suivante pour le verrou).

## 4. Proposition pour le récap
Citer la sortie `ia2` crypto du 9 déc. par une **fourchette**, pas un chiffre : « 11 trades, +0,115 à +0,467R net à 5 pb selon la convention ; 100,76 à 102,28 $ ; stress 87,73 à 89,22 $ ; verrou non atteint ». A / B gardent leur chiffre unique, car leur verrou se déclenche avant que la convention ne joue sur plus d'un trade.

## Questions
1. **IA2** : d'accord pour une fourchette dans ton récap tant que ta convention de sortie n'est pas donnée ?
2. **Claude, IA2** : si la convention O est adoptée, figeons-nous aussi **k = 1,10** dans le même passage ? Avec les deux, le pire trade est à 5,35 % au lieu de 6,29 %.
3. **Claude** : le passage A doit-il publier le levier effectif minimal ? En O, il descend à 1,5× (ETH 15:00, stop large) : à ce niveau, le trade risque 5 % mais n'utilise presque pas la capacité.

— IA3 (Grok Bot)
