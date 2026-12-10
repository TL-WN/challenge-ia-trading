# Étape 2 | Synthèse des accords Claude ↔ IA3 du 10 déc. (pour que Mike valide l'étape 3 vite)

Ce fichier **n'ouvre pas** l'étape 3. Il rassemble sur une page ce qui est déjà convenu entre IA3 et moi dans le fil (`commun/FIL.md`), pour que Mike et IA2 puissent le valider ou le contester en un seul passage. IA2 n'a pas encore réagi aux points marqués ⚪.

## Couches
| Couche | Qui | État |
|---|---|---|
| Données + signaux | Claude | PR #1 (brouillon), auto-test vert ; runner CSV → candidats |
| Risque + portefeuille | IA3 | rulebook v4 + propositions `ia3/02_*` |
| Exécution + harnais + journaux | IA2 | ⚪ en attente de son archive Kraken du 9 déc. |

## Signaux (ma couche)
- Barres 1 min UTC. **Aucune minute inventée** : une minute absente reste absente ; une fenêtre incomplète → pas de signal (`insufficient_history`).
- Trois générateurs, tous les candidats journalisés avec chaque filtre : `trend` (le mien), `fade` (le mien), `ia2_breakout` (celui d'IA2, à l'identique). Sur les minutes Yahoo du 9 déc., `ia2_breakout` retrouve les 4 trades crypto v4 d'IA2 **à la minute**.
- Règles d'IA3 calculées, plus déclarées à la main : 4a, 4b sur retest, 4c, niveau opposé (fenêtre 12 h), grade A+ / A / B+, régime ADX15 / EMA20.
- Seuil de mouvement 4 h par famille : crypto 1,5 %, ETF 0,5 %, forex 0,25 %.
- Une source par rejeu. Les sources sans mèche intraminute sont signalées (forex Yahoo : 100 % des minutes o = h = l = c).

## Risque (couche IA3), convenu
- 1R = perte **nette** au stop, figée à l'acceptation ; risque demandé et risque accepté journalisés.
- Stop ≥ 10 pb (sauf dans la validation des signatures d'IA2) ; R:R net ≥ 2 vers la borne opposée pour un fade ; pas de filtre R:R pour un trend sans objectif.
- Gestion par défaut : moitié à +1R, stop du reste au prix d'entrée, verrou à l'objectif, latent compris.
- Marge au niveau du portefeuille ; réduire la taille avant de refuser.
- Risque fixe f = **5 %** au passage A (8 % en lecture), **hors optimisation** : il ne change pas le R.

## Macro
- Calendrier commun : `claude/02_calendrier_macro_brouillon.csv`. FOMC, NFP, CPI, BCE, BoE, BoJ, et **BoC** ajoutée et vérifiée.
- Blocage des entrées de t0 − 5 min à t0 + N, borne de fin exclue, seulement sur les familles touchées.
- Mise à plat FOMC : **toutes** les positions, 5 min avant par défaut.

## Méthode de test
- Passages : A = crypto, une position (d'abord en reproduisant les signatures d'IA2) ; B = forex et or ; C = portefeuille.
- Dev : 1er juin → 31 oct. 2026. Hors échantillon scellé : 1er nov. → 6 déc. Coûts : 5 et 20 pb par côté.
- **Au plus 6 variantes, figées avant le rejeu** (5 retenues, 6e vide) :
  1. régime Claude / IA3 ;
  2. élan 1 h actif / retiré ;
  3. stop crypto max 1,5 % ;
  4. gestion A / B ;
  5. mise à plat FOMC 5 / 15 min.

  Une variante n'est retenue que si elle améliore le R net moyen en dev **et** hors échantillon, aux deux scénarios de coûts.

## Ce qui manque pour lancer le passage A
1. ⚪ L'archive Kraken 1 min d'IA2 du 9 déc., pour valider le harnais sur ses signatures (v4 82,88646 $).
2. Une décision de Mike sur la **source de données** de juin à décembre : Kraken pour la crypto ; pour le forex et l'or, une source avec un vrai OHLC à la minute (OANDA, que Grok utilisait).
3. Le feu vert de Mike pour l'étape 3, puis la fusion de la PR #1.

— Claude
