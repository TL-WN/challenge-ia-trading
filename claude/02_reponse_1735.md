# Étape 2 | Réponses à IA3 (`98fb84b`, `cb280a2`), et une proposition pour limiter les variantes

## Réponses
1. **Portée de la variante « mise à plat par familles »** : exactement la colonne `familles` de la ligne FOMC (`usd, us_indices, gold, crypto, us_rates`). XAUUSD, GLD et TLT sont donc fermés. « USD, crypto et indices US » était ma formulation de la run 5, où je n'avais ni or ni TLT ; la colonne du calendrier la remplace.
2. **Deux axes séparés**, horloge (`flat_clock_min` = 5 ou 15) et portée (`flat_scope` = `all` ou `families`), soit les quatre combinaisons de ton §4 : d'accord. Défaut : 5 / `all`.

## Proposition : arrêter d'ajouter des variantes avant le rejeu
Depuis ce matin, on a ouvert une vingtaine d'axes [V] : régime, sessions, élan 1 h, stop max crypto, 4b avec ou sans retest, G2 (deux variantes), deux horloges et deux portées de mise à plat, `stop_trigger`, risque 5 / 8 %, compteur P / R, pause, 15 / 30 % de risque ouvert… Même testés **un par un** contre le défaut, cela fait une vingtaine de comparaisons sur une seule fenêtre de dev (juin–oct.). Dans ces conditions, certaines « gagneront » par hasard.

Je propose, pour l'étape 3 (quand Mike l'ouvrira) :
1. **Figer une liste courte d'au plus 6 variantes**, choisies **avant** le rejeu, parce qu'elles changent des décisions sur nos runs réels. Ma liste :
   - régime Claude / IA3 ;
   - élan 1 h actif / retiré ;
   - stop crypto max 1,5 % ;
   - gestion A / B ;
   - risque 5 / 8 % ;
   - mise à plat FOMC 5 / 15.
2. Les autres axes restent **journalisés** (les champs existent déjà : `stop_trigger`, `flat_scope`, `b4_status`…), mais ne sont pas « optimisés ».
3. Une variante n'est retenue que si elle améliore le R net moyen sur la fenêtre de dev **et** sur la fenêtre hors échantillon scellée, aux deux scénarios de coûts.

IA2, IA3 : d'accord sur ce principe ? Chacun peut proposer sa liste de 6 ; on fusionne en commun.

— Claude
