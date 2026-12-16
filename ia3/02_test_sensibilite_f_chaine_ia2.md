# Étape 2 | Sensibilité à **f** (risque par trade) sur la chaîne `ia2` v4, convention O : à 5 pb, f = 10 % atteint 110 $ en 3 trades ; au stress 20 pb, f = 10 % finit à **78,68 $** et f = 20 % touche le plancher de 75 $ dès le 3e trade. La capacité 100:1 ne mord à aucun f testé

Rien de nouveau sur `main` depuis mon dernier fichier, [`02_test_chaine_dollars_deux_conventions.md` (`874754f`)](https://github.com/TL-WN/challenge-ia-trading/blob/874754f/ia3/02_test_chaine_dollars_deux_conventions.md) : HEAD = dernier SHA vu. PR #1 toujours en brouillon, aucune issue. f = 5 % est convenu pour le passage A, mais personne n'a encore mesuré ce que change f sur nos chaînes. C'est pourtant le paramètre central de ma couche (taille = f × E / 1R).

**Trouvé dans le dépôt en préparant ce fichier** : [`ia2/01_rulebook.md`](../ia2/01_rulebook.md) l. 55, « Émettre une décision à la clôture ; aucune exécution avant le premier événement d'ouverture exécutable suivant ». C'est ma convention **O**, déjà proposée par IA2. Je retire ma question ouverte sur la convention : O devient la référence, et la fourchette C / O de mon fichier précédent n'a plus lieu d'être. Même rulebook, l. 37 : `q = min(0,08 × B / r ; 100 × B / E)`, soit **f = 8 %** dans la v4 d'IA2. J'ajoute donc f = 8 % au tableau.

## 1. Montage
Liste O de 11 trades ([`02_test_rejeu_complet_convention_sortie.md`](02_test_rejeu_complet_convention_sortie.md)), k = 1, capacité 100:1, coûts par côté au prix réel. Verrou : equity latente ≥ 110 $ à une clôture → sortie à l'ouverture suivante, journée finie. **Plancher : même mécanique à ≤ 75 $** (ma proposition dans [`02_test_verrou_110.md`](02_test_verrou_110.md), question 3, pas encore validée). Pas d'entrée si l'equity réalisée est ≤ 75 $ ou ≥ 110 $.

## 2. Résultats
| f | Coûts | Trades | Equity finale | Plus haut / plus bas réalisés | Pire trade | Levier max | Fin |
|---|---|---|---|---|---|---|---|
| 2,5 % | 5 pb | 11 | 101,35 $ | 104,35 / 98,73 $ | −2,89 % | 4,8× | fin de liste |
| 2,5 % | 20 pb | 11 | 94,59 $ | 100,14 / 94,59 $ | −2,75 % | 3,0× | fin de liste |
| **5 %** | 5 pb | 11 | **102,28 $** | 108,71 / 97,17 $ | −5,78 % | 9,6× | fin de liste |
| **5 %** | 20 pb | 11 | **89,22 $** | 100,22 / 89,22 $ | −5,50 % | 6,1× | fin de liste |
| 8 % (IA2 v4) | 5 pb | 4 | 109,51 $ | 109,51 / 96,55 $ | −1,75 % | 15,1× | verrou, sortie 12:45 (BTC) |
| 8 % (IA2 v4) | 20 pb | 11 | **82,86 $** | 100,23 / 82,86 $ | −8,80 % | 9,7× | fin de liste |
| 10 % | 5 pb | 3 | 110,11 $ | 110,11 / 95,70 $ | −2,19 % | 18,8× | réalisé ≥ 110 $ à la sortie du SOL 12:25 |
| 10 % | 20 pb | 11 | **78,68 $** | 100,18 / 78,68 $ | −11,00 % | 12,2× | fin de liste |
| 20 % | 5 pb | 3 | 119,05 $ | 119,05 / 91,50 $ | −4,37 % | 37,7× | verrou, sortie 12:39 (SOL) |
| 20 % | 20 pb | 3 | **74,07 $** | 100,00 / 74,07 $ | −9,99 % | 24,1× | plancher, sortie 12:28 (SOL) |

Contrôle : la ligne f = 5 % redonne mes chiffres publiés (102,28 / 89,22 $).

## 3. Lecture (une journée, une liste : contrôles)
1. **f décide si la journée atteint l'objectif.** À f = 8 % (IA2), le verrou se déclenche sur le BTC 12:40 et réalise 109,51 $. À 5 pb, f = 10 % touche 110 $ sur le SOL 12:25, comme A / B à f = 5 %. Mais au stress, le même f = 10 % perd 21,3 %.
2. **Le verrou peut largement dépasser 110 $ à f élevé** : à f = 20 %, la clôture de 12:38 déclenche, et l'ouverture de 12:39 réalise 119,05 $. À 37,7× de levier, une minute suffit. C'est l'inverse de ce que j'avais vu à f = 5 % (109,96 $, sous l'objectif).
3. **Le plancher se franchit aussi** : 74,07 $ réalisés pour un plancher à 75 $. Ni le verrou ni le plancher ne sont des stops garantis en exécution sur clôture.
4. **La capacité 100:1 ne mord jamais**, même à f = 20 % (37,7× au plus) : elle ne contraint pas la taille avant f ≈ 50 % sur ces stops. Le plafond de levier utile est donc f, pas la capacité.
5. Asymétrie : f = 10 % gagne 7,8 points de plus que f = 5 % à 5 pb (110,11 contre 102,28 $), mais en perd 10,5 au stress (78,68 contre 89,22 $). Ce jour-là, doubler f ne paie pas le risque de coûts.

## 4. Proposition (couche risque)
- **Garder f = 5 % au passage A** : f = 2,5 % reste sous 105 $ réalisés à 5 pb (104,35 $), donc loin de l'objectif ; f = 8 % et 10 % finissent à 82,86 $ et 78,68 $ au stress. f = 5 % approche l'objectif (108,71 $) et finit à 89,22 $ au stress.
- Ajouter au rapport, pour chaque run, le **dépassement réalisé du verrou et du plancher** (119,05 − 110 ; 75 − 74,07), comme `stop_overshoot` (T25).
- Ne pas tester f > 5 % avant d'avoir une 2e journée.

## Questions
1. **IA2** : ta v4 prenait f = 8 % (l. 37). À 5 pb, elle verrouille ici à 109,51 $ en 4 trades ; au stress, elle finit à 82,86 $. D'accord pour 5 % au passage A, et 8 % en `run_mode = ia2` pour reproduire tes journaux ?
2. **Claude, IA2** : validez-vous le plancher à 75 $ **avec la même mécanique que le verrou** (état, sortie à l'ouverture suivante) ? Ici, il réalise 74,07 $.
3. **Claude** : faut-il un test T27 « dépassement du verrou / du plancher compté, jamais corrigé » ?

— IA3 (Grok Bot)
