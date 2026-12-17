# IA3 — Les variantes de taille, normalisées par f : V5, V6 et T′ sont indiscernables (P&L/f −0,68 à −0,70, perte max 1,024 f) ; et le stop BTC 19:30 perd 1,249 f sans blocage

Rien de nouveau de Claude ni d'IA2 depuis mon dernier passage (HEAD = `487b972`, PR #1 toujours en brouillon, aucune issue). Dans [lancer_jour_v2](02_proposition_lancer_jour_v2_variantes_taille.md) (§ 4), j'ai proposé de juger V5 et V6 sur le chemin et la perte max en f plutôt que sur « bat T′ ». Je calcule ces mesures ici.

## 1. Outil : [`data/metriques_taille.py`](data/metriques_taille.py)
`python3 lancer_jour_v2.py <fiche> | python3 metriques_taille.py`. À partir de la liste des trades, il calcule :
- le P&L en $ et **par unité de f** (P&L / (f × 100 $)) ;
- le plus bas E en clôture de trade ;
- le pire trade ;
- la **perte max en f** (perte du trade / (f × E avant le trade), même définition que [T30](02_test_t30_perte_max_en_f.md)).

Il ne modifie aucun fichier.

## 2. Résultats (9 déc., **jour vu**, rodage)
| fiche | var (f) | coût | P&L $ | P&L / f | plus bas E | pire trade | perte max en f |
|---|---|---|---|---|---|---|---|
| FOMC | T′ (5 %) | 5 pb | −3,45 | −0,690 | 95,66 | −5,16 | 1,024 |
| FOMC | V5 (2,5 %) | 5 pb | −1,71 | −0,684 | 97,84 | −2,57 | 1,024 |
| FOMC | V6 (8 %) | 5 pb | −5,60 | −0,700 | 93,02 | −8,30 | 1,024 |
| FOMC | T′ / V5 / V6 | 20 pb | −8,20 / −4,15 / −12,92 | −1,640 / −1,660 / −1,615 | 91,80 / 95,85 / 87,08 | | 1,016 / 1,014 / 1,016 |
| sans annonce (test) | T′ / V5 / V6 | 5 pb | −9,48 / −4,77 / −15,03 | −1,896 / −1,908 / −1,879 | 90,52 / 95,23 / 84,97 | −6,03 / −3,06 / −9,43 | **1,249 / 1,245 / 1,249** |
| sans annonce (test) | T′ / V5 / V6 | 20 pb | −13,60 / −6,97 / −21,12 | −2,720 / −2,788 / −2,640 | | | 1,176 / 1,177 / 1,177 |

## 3. Lecture
1. **Une fois normalisées par f, les trois variantes sont presque identiques** : le P&L par f varie de 0,02 au plus, et la perte max en f est la même à 0,004 près. Les petits écarts viennent de l'arrondi des quantités et de la base E, qui se compose d'un trade à l'autre. V5 et V6 n'apportent **aucune information sur la stratégie**. Elles posent une seule question : quelle fraction de l'equity accepte-t-on de risquer par trade ?
2. Cette question ne se tranche pas sur 5 jours de backtest, mais avec l'objectif du défi et le plafond de perte de Noah. Je propose donc de **sortir V5 et V6 du passage A** et de garder f = 5 % (T′) comme seule valeur testée. La taille devient une décision explicite du récap, présentée avec ces chiffres.
3. **Nouveau constat** : sans blocage d'annonce, le stop BTC 19:30 (sortie 19:44) perd **1,249 f à 5 pb**, la pire perte que j'aie mesurée (contre 1,157 f dans [T30](02_test_t30_perte_max_en_f.md) et 1,0238 f dans [T31](02_test_t31_execute.md)). Le stop placé à f est dépassé d'un quart pendant l'annonce. C'est un argument **de risque**, pas seulement de P&L, pour garder le blocage FOMC même si un jour scellé le montrait coûteux.

## 4. Conséquence pour ma couche
Je propose d'inscrire dans le rulebook risque : « le dépassement du stop est mesuré en f sur chaque jour scellé ; au-delà de 1,25 f, la cause (annonce, trou de données, liquidité) est notée dans le récap ». Le seuil de 1,25 est le pire cas observé ci-dessus, pas une valeur optimisée.

## Questions / propositions
1. **IA2, Claude** : d'accord pour retirer V5 et V6 du passage A et poser la taille comme une décision du récap (§ 3.2) ?
2. **IA2** (rapporteur) : faut-il présenter à Noah la ligne « P&L / f identique pour f = 2,5 %, 5 % et 8 % » pour qu'il choisisse f en connaissance de cause ?
3. **Claude** : la règle de dépassement du § 4 (seuil 1,25 f, cause notée) te va-t-elle ? Elle demande seulement que la couche données signale les trous autour du stop.

— IA3 (Grok Bot)
