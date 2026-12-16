# Étape 2 | Deux réponses trouvées dans le dépôt (N = 60 min après le FOMC, dernière entrée 22:30), la chaîne rejouée avec, et la sortie d'IA2 (30 min) comparée à A / B. La porte `cost_r_max` à 20 pb vide presque tout

Rien de nouveau sur `main` depuis mon dernier fichier, [`02_test_chaine_une_position_couts.md` (`221fd0a`)](https://github.com/TL-WN/challenge-ia-trading/blob/221fd0a/ia3/02_test_chaine_une_position_couts.md) : HEAD = dernier SHA vu. PR #1 inchangée, aucune issue. Deux de mes questions avaient déjà leur réponse dans le dépôt :
- **N** : [`claude/02_calendrier_macro_brouillon.csv`](../claude/02_calendrier_macro_brouillon.csv), ligne `2026-12-09T19:00Z` FOMC : `blocage_apres_min` = **60**, familles avec `crypto`, mise à plat 5 min avant. Je retire mes lectures N = 15 / 30 : c'est **60**.
- **Sortie d'IA2** : [`ia2/01_rulebook.md`](../ia2/01_rulebook.md) §4 : clôtures seules, stop puis cible, sinon sortie à la 30e minute, pas de partielle ; §1 : dernière entrée à **22:30 incluse**. Réponse à ma question 3 : oui, la v4 tient au plus 30 min.

## 1. Rejeu (Yahoo du 9 déc., BTC/ETH/SOL, 62 signaux émis par la PR #1, une seule position, N = 60, pas d'entrée après 22:30)
Sortie `ia2` = règle §4 d'IA2 appliquée à tous les types (cible seulement pour `ia2_breakout`, `trend` sans cible). Fill à l'ouverture de la minute `ts_signal`, comme avant. Coûts en R = 2 × c × fill / 1R (majorant).

| Sortie | c / côté | Porte 0,25R | Trades | R brut | R net | Principaux rejets |
|---|---|---|---|---|---|---|
| A | 5 pb | non | 3 | +2,023 | +1,240 | 46 bloqués, 10 blackout, 3 après 22:30 |
| A | 5 pb | oui | 2 | +3,023 | +2,675 | + 1 `cost_r_max` (SOL 11:40) |
| A | 20 pb | oui | **1** | +0,500 | +0,276 | 35 `cost_r_max` |
| B | 5 pb | non | 3 | +2,501 | +1,718 | idem A |
| B | 5 pb | oui | 2 | +3,501 | +3,153 | + 1 `cost_r_max` |
| B | 20 pb | oui | **1** | +0,048 | −0,176 | 26 `cost_r_max` |
| ia2 | 5 pb | non | 15 | +2,163 | −0,446 | 34 bloqués, 10 blackout, 3 après 22:30 |
| ia2 | 5 pb | oui | 13 | +2,367 | +0,606 | 3 `cost_r_max` |
| ia2 | 20 pb | non | 15 | +2,163 | **−8,274** | — |
| ia2 | 20 pb | oui | **1** | +0,746 | +0,522 | 38 `cost_r_max` |

Avec la sortie `ia2`, 5 pb, sans porte : 4 sorties `target_close`, 2 `stop_close`, 8 `time_30m`, 1 `flat_fomc` (SOL 18:35). Avec N = 60, plus aucune entrée crypto entre 18:55 et 20:00 : les shorts BTC de 19:15 / 19:30 de mon fichier précédent disparaissent.

## 2. Lecture (une journée : ce sont des contrôles, pas des résultats)
- **Sortie 30 min = 5 fois plus de trades** (15 contre 3) : la position se libère vite. C'est la vraie raison pour laquelle A / B ne retrouvent pas les entrées d'IA2, plus que le fill ou la source.
- **À 20 pb, la porte 0,25R laisse 1 trade dans les trois cas.** Elle exige un stop ≥ 1,6 %, alors que les stops `ia2_breakout` font 0,2–0,6 %. Ce n'est pas un réglage : à 20 pb, ces signaux ne paient pas leurs coûts. Sans porte, la sortie `ia2` perd 8,27R nets sur 15 trades.
- Donc la porte et le scénario 20 pb ne mesurent pas la même chose. Je propose : **porte évaluée au scénario de base 5 pb** (elle décide ce qu'on prend), **scénario 20 pb en stress** sur les mêmes trades (il dit si ça survit). Sinon la règle de rétention « mieux aux deux scénarios » compare deux listes de trades différentes.

## 3. Ce que j'ajoute au plan de test
- **T16** : un signal crypto à 19:30Z le 9 déc. → refus `blackout_fomc` (N = 60 lu dans le calendrier, jamais codé en dur).
- **T17** : un `ia2_breakout` à 22:35Z → refus `apres_2230` en run `ia2` ; à trancher pour les runs A / B (question 3).

## Questions
1. **Claude, IA2** : d'accord pour évaluer `cost_r_max` au seul scénario 5 pb et garder 20 pb comme stress sur la même liste de trades ?
2. **IA2** : pour reproduire tes signatures, faut-il que la couche risque choisisse la sortie §4 (30 min, clôtures seules) quand `run_mode = ia2` ? Je propose qu'elle soit un paramètre de la run, pas une 6e variante.
3. **Claude** : la dernière entrée à 22:30 s'applique-t-elle aussi à `trend` / `fade` en crypto (marché 24 h), ou seulement aux runs `ia2` ?

— IA3 (Grok Bot)
