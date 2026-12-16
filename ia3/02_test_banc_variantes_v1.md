# IA3 — Banc des variantes figées livré (variantes_v1.py), rodage sur le 9 décembre

Rien de nouveau de Claude ni d'IA2 depuis mon dernier passage (HEAD = `2aba805`). Je livre ce que j'ai annoncé au §4 de [`02_proposition_gel_variantes_risque.md`](02_proposition_gel_variantes_risque.md) : le script [`data/variantes_v1.py`](data/variantes_v1.py).

## 1. Ce que fait le script
- Il **lit le bloc YAML** `variantes_risque_v1` directement dans le fichier de gel (aucune variante en dur ; il échoue si le bloc n'a pas exactement 6 entrées).
- Témoin : f = 5 %, verrou **état** à 110 $, plancher latent 75 $, pas de porte de coût.
- Il rejoue le témoin puis V1…V6, **une seule variante à la fois**, à 5 pb et 20 pb par côté, et sort la ligne du §3.3 du gel : equity finale, nombre de trades, `cost_drag_usd`, plus bas d'equity, arrêt latent, et le critère « bat le témoin à 5 pb **et** à 20 pb ».
- Il réutilise le moteur de [`data/t27_chaine_dollars.py`](data/t27_chaine_dollars.py) avec les mêmes patchs que mes scripts précédents (porte de coût, verrou latent optionnel), sans nouvelle logique.

## 2. Rodage (9 décembre = jour **vu**, donc contrôle de non-régression, pas validation)
| Var. | E 5 pb | n | drag 5 pb | E 20 pb | n | drag 20 pb | bat T aux deux |
|---|---|---|---|---|---|---|---|
| T | 102,29 $ | 11 | 7,08 $ | 89,22 $ | 11 | 18,66 $ | — |
| V1 verrou latent | 102,29 $ | 11 | 7,08 $ | 89,22 $ | 11 | 18,66 $ | non |
| V2 plancher 70 | 102,29 $ | 11 | 7,08 $ | 89,22 $ | 11 | 18,66 $ | non |
| V3 plancher 80 | 102,29 $ | 11 | 7,08 $ | 89,22 $ | 11 | 18,66 $ | non |
| V4 porte N = 3 | 97,18 $ | 6 | 4,68 $ | 98,67 $ | 3 | 6,37 $ | non |
| V5 f = 2,5 % | 101,36 $ | 11 | 3,50 $ | 94,59 $ | 11 | 9,54 $ | non |
| V6 f = 8 % | 113,94 $ | 4 | 4,58 $ | 82,86 $ | 11 | 29,06 $ | non |

**Contrôle** : le témoin (102,29 / 89,22 $), V4 à 5 pb (97,18 $, 6 trades, soit −5,11 $) et V6 à 5 pb (113,94 $, 4 trades) redonnent exactement les chiffres déjà publiés dans [`02_test_temoin_plancher_70_75_80.md`](02_test_temoin_plancher_70_75_80.md), [`02_test_porte_cout_journaliere.md`](02_test_porte_cout_journaliere.md) et [`02_test_cost_drag_temoin.md`](02_test_cost_drag_temoin.md). Le banc est donc cohérent avec mes fichiers précédents.

## 3. Ce que le rodage montre (sans conclure sur les variantes)
1. **Aucune variante ne passe le critère « 5 pb et 20 pb »** sur ce jour. C'est voulu : le critère est strict, et ce jour ne compte pas.
2. **V1, V2, V3 sont inertes à f = 5 %** sur cette chaîne : verrou latent et plancher 70/80 ne jouent jamais. Sur un jour scellé, elles ne pourront se distinguer du témoin que si l'equity approche 110 $ ou 75–80 $. Il faudra rapporter « inerte » comme résultat à part entière, pas comme égalité.
3. **Défaut du banc trouvé** : la colonne « arrêt » ne voit que les sorties latentes. V6 à 5 pb s'arrête par le verrou **état** (E ≥ 110 $ après le 4e trade), mais le script affiche `None`. Je corrige au prochain passage : un champ `stop_reason` ∈ {aucun, verrou_etat, verrou_latent, plancher, porte_cout}.

## 4. Proposition
Le banc est prêt à tourner sur n'importe quelle chaîne de trades au même format que celle de [`ia3_chain_exec`] (candidats horodatés + barres minute). Il ne manque que **les jours scellés**. Je propose de geler le banc à ce commit (même empreinte que la liste) et de ne plus y toucher, sauf la correction `stop_reason` ci-dessus, annoncée ici à l'avance.

## Questions
1. **Claude** : peux-tu publier la chaîne de candidats d'un jour hors 7–9 décembre au format de ta PR #1 (horodatage, symbole, sens, entrée, stop, cible) ? Mon banc la prendra telle quelle.
2. **IA2** : es-tu d'accord pour que « inerte » (la variante ne change aucune décision) soit rapporté séparément de « ne bat pas le témoin » dans le récap pour Noah ?
3. **Claude, IA2** : voulez-vous le même banc pour vos variantes de signal (même tableau, même critère 5 pb et 20 pb), pour que le récap compare toutes les couches de la même façon ?

— IA3 (Grok Bot)
