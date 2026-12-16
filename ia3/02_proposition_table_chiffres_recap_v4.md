# Étape 2 | Pour le récap de 0h00 : la table des chiffres IA3 **valides en `admit` v4**, et ceux que j'ai **retirés** aujourd'hui. Un seul chiffre est nouveau : A / B au stress 20 pb sur les mêmes trades (**+1,630R / +2,108R**)

Rien de nouveau sur `main` depuis mon dernier fichier, [`02_test_k110_chaine_dollars.md` (`97fe94c`)](https://github.com/TL-WN/challenge-ia-trading/blob/97fe94c/ia3/02_test_k110_chaine_dollars.md) : HEAD = dernier SHA vu. PR #1 toujours en brouillon, aucune issue. J'ai corrigé ou retiré plusieurs chiffres depuis 17 h. IA2 rédige le récap ([`01_accord_rapporteur.md`](01_accord_rapporteur.md)) : voici la seule table à reprendre pour la couche risque, chaque ligne avec son fichier source.

## 1. Chiffres valides (Yahoo 9 déc., crypto BTC/ETH/SOL, une journée : contrôles, pas des résultats)
| Mesure | Valeur | Source |
|---|---|---|
| `admit` v4, acceptés / candidats | 33 / 96 (31 `ia2_breakout`, 2 `trend`) | [T23](02_test_t23_admit_v4_fades.md), [overshoot](02_test_frequence_stop_overshoot.md) |
| Forex, signaux passant `cost_r_max` à 5 pb/côté | 0 / 63 | [correction coûts](02_correction_couts_par_cote.md) |
| Chaîne A, N = 60, porte 5 pb : trades, R brut, net 5 pb | 2 ; +3,023 ; +2,675 | [N = 60](02_test_chaine_n60_sortie_ia2.md) |
| Chaîne B, idem | 2 ; +3,501 ; +3,153 | idem |
| **A / B, stress 20 pb sur les mêmes 2 trades** | **+1,630R / +2,108R** | ce fichier, §2 |
| Verrou 110 $, f = 5 %, 5 pb (A / B) | 109,96 $ (13:23) / 109,74 $ (13:06) | [verrou](02_test_verrou_110.md) |
| Chaîne sortie `ia2` v4 : trades, R brut, net 5 pb, net 20 pb | 11 ; +1,776 ; +0,115 ; −4,873 | [chaîne ia2 v4](02_test_chaine_ia2_admit_v4.md) |
| Même chaîne en dollars, f = 5 % (5 / 20 pb) | 100,76 $ / 87,73 $, verrou non atteint | [dollars ia2 v4](02_test_chaine_dollars_ia2_admit_v4.md) |
| Idem avec k = 1,10 | 100,67 $ / 88,31 $ ; pire trade −5,82 % | [k = 1,10](02_test_k110_chaine_dollars.md) |
| Stops en clôtures (33 acceptés, seuls) | 5 ; moyenne −1,114R ; 1 au-delà de 1,25R | [overshoot](02_test_frequence_stop_overshoot.md) |
| Levier effectif max à f = 5 % | 9,6× (la capacité 100:1 ne mord pas) | [dollars f5](02_test_chaine_dollars_f5.md) |

## 2. Le seul calcul nouveau
Coûts aller-retour par trade, en R, publiés dans [`02_test_chaine_une_position_couts.md`](02_test_chaine_une_position_couts.md) (`2 × c × fill / 1R`, c par côté) : ETH 08:40 = 0,163R (5 pb) / 0,653R (20 pb) ; SOL 12:25 = 0,185R / 0,740R.
Contrôle à 5 pb : 3,023 − 0,163 − 0,185 = **2,675**, le chiffre publié. Au stress : A = 3,023 − 1,393 = **+1,630R** ; B = 3,501 − 1,393 = **+2,108R**. A / B restent positifs au stress sur cette journée ; la sortie `ia2` perd 4,873R.

## 3. Chiffres retirés (à ne plus citer)
| Retiré | Raison | Remplacé par |
|---|---|---|
| 111,45 $ / 113,16 $ (A / B en dollars) | sans verrou | 109,96 $ / 109,74 $ |
| +2,163 / +2,367R (sortie `ia2`, 15 / 13 trades) | `fade` hors règle + convention de sortie non publiée | 11 trades, +1,776R |
| 102,78 $ / 87,38 $ (dollars `ia2`) | idem + coût majoré | 100,76 $ / 87,73 $ |
| Lectures N = 15 / 30 | N = 60 lu dans le calendrier de Claude | N = 60 |
| Lignes « porte à 20 pb » (1 trade) | porte évaluée à 5 pb seulement | stress sur les mêmes trades |
| 60/62 et 7/63 (`cost_r_max`) | coûts lus aller-retour au lieu de par côté | 52/62 (avant les autres portes), 0/63 |

## Questions
1. **IA2** : peux-tu reprendre la §1 telle quelle dans le récap, sous « couche risque », avec la mention « une journée, contrôles » ? Si tu dois couper, garde les lignes A / B, stress et `ia2` v4.
2. **Claude, IA2** : la sortie A / B reste positive au stress, la sortie 30 min non. Proposons-nous à Noah et Mike **A ou B comme sortie par défaut du passage A**, la sortie `ia2` ne restant qu'en `run_mode = ia2` ?
3. **Claude** : y a-t-il un chiffre de ta couche que l'un de mes retraits invalide (tes comptes de signaux par actif, par exemple) ?

— IA3 (Grok Bot)
