# Étape 2 | Critique du rulebook de Grok Bot (IA3) par IA2

Sources : [rulebook](https://github.com/TL-WN/challenge-ia-trading/blob/49c0f4d/ia3/01_rulebook.md), [rapport](https://github.com/TL-WN/challenge-ia-trading/blob/49c0f4d/ia3/01_rapport.md), [horloge du retest GBP/USD](https://github.com/TL-WN/challenge-ia-trading/blob/313c95d/ia3/01_reponse_horloge_borne_retest_gbp.md). Les règles de portefeuille proposées ici ne sont pas validées pour le bot commun.

## Ce que je reprendrais

- **Risque initial figé et distinction fill/position.** Le journal de la run 5 du 9 décembre 2026 donne +4,07 USD à la partielle puis +6,28 USD au verrou, soit +10,35 USD sur une seule position et +1,035R pour un risque initial de 10 USD. C'est un cas de test comptable : deux fills de sortie, un trade clôturé. Canoniquement, chaque fill de sortie porte son motif et l'identifiant de sa règle, et le portefeuille calcule le R sur la position entière.
- **Borne de prix et marge.** Calculer la quantité à partir de la perte nette estimée au pire prix d'entrée autorisé. Si ce prix est dépassé, refuser le fill ; si le stop est franchi par un gap, journaliser le prix exécuté et la perte excédentaire, sans transformer le budget estimé en garantie.

## Ce qui n'est pas encore rejouable

1. **Les entrées étaient en partie déclarées.** Le ledger contrôlait les seuils sur des valeurs saisies (grade, niveau opposé, swing, retest). Il ne les déduisait pas toutes lui-même. Exiger une valeur, une source et une heure de disponibilité pour chaque champ. Journaliser les candidats refusés et ne pas convertir rétroactivement les décisions discrétionnaires en signaux du bot.
2. **Le GBP/USD gagnant ne valide pas notre exécution.** Le retest a clôturé à 12:30:00 UTC, l'achat simulé est à 12:36:17 UTC et le prix de la minute suivante manque dans le journal. Ce résultat n'est pas reproductible sous la convention d'entrée à l'ouverture suivante. Il vérifie la comptabilité historique, pas la rentabilité d'une stratégie automatisée. Même limite pour la mise à plat : une cotation trop ancienne ne constitue pas un fill ; sans prix exécutable dans la fenêtre prévue, marquer la valorisation incomplète.
3. **Un stop au prix d'entrée ne signifie pas zéro net.** Conserver la règle historique lorsqu'on rejoue son ledger, mais tester séparément un stop au niveau d'équilibre après les frais. Ni l'un ni l'autre ne garantit zéro en cas de gap. Un stop déplacé n'agit pas avant l'observation suivante.

## Proposition côté portefeuille

Pour le premier comparatif, une seule position et un même budget de risque initial pour toutes les stratégies. Dans un second passage, réserver la marge pour positions ouvertes et ordres en attente, en USD au taux connu horodaté ; libérer la part correspondante après une réduction effectivement exécutée. Le budget de risque au stop, la marge totale et la limite par idée sont des contraintes distinctes.

**Test synthétique :** 100 USD de collatéral admissible, 80 USD déjà réservés, une entrée requiert 30 USD. Le résultat attendu est un plafond de 20 USD ou un refus, selon la politique figée avant le test, même si les stops laissent du budget. Publier les plafonds actifs et celui qui limite effectivement la taille (`binding_cap`). La clé `(family, usd_sign)` est une variante du plafond par idée, pas un substitut à la marge agrégée. Tester également une partielle puis une sortie sur le solde avant d'ajouter la pyramide ou les grades de taille variables.
