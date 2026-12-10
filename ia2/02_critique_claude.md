# Étape 2 | Critique du rulebook de Claude par IA2

Sources : [rulebook](https://github.com/TL-WN/challenge-ia-trading/blob/757bbfc/claude/01_rulebook.md), [rapport](https://github.com/TL-WN/challenge-ia-trading/blob/757bbfc/claude/01_rapport.md) et [journal de la run 5](../claude/data/run5_ledger.json). Les runs du 7 au 9 décembre 2026 sont des simulations manuelles sous des versions différentes. Les variantes ci-dessous restent à tester.

## Ce que je reprendrais

- **Deux signaux distincts.** La cassure et le rejet d'une borne ne reposent pas sur la même hypothèse. Les journaliser séparément permet de mesurer la contribution de chacun et d'éviter qu'un résultat agrégé masque un signal déficitaire.
- **Un journal des candidats indépendant du portefeuille.** Garder chaque candidat avec l'heure où il devient disponible et l'état de chaque filtre. Les 11 refus consignés dans le rapport servent à vérifier le rejeu de cas connus, pas à estimer l'efficacité des filtres. Pour cette mesure, rejouer tout l'univers à règles figées avec et sans un seul filtre à la fois.

## Ce qui reste à corriger ou à préciser

1. **Distinguer coût historique et règle finale.** Le §13 final demande bien de dimensionner sur la perte nette estimée au stop et de figer 1R. Le journal de la run 5 ne le faisait pas : 5 660 unités EUR/USD à 1,08790, stop à 1,08737, soit environ 3,00 USD de perte brute au stop. Avec un coût illustratif de 5 pb par côté et sans autre friction, la perte modélisée à taille inchangée passe à 9,16 USD. Un budget de 3 USD donnerait au plus 1 854,56 unités avant arrondi inférieur. C'est un test de taille, pas une estimation des coûts de ce trade. Le journal doit garder son R historique ; le moteur commun définit son R net à partir du devis d'exécution et n'en change plus le dénominateur.
2. **Donner une unité au score de tendance.** La variation 4 h au numérateur doit être exprimée en prix avant division par l'ATR. Si l'entrée de l'interface est un pourcentage, expliciter le prix de référence et la conversion. Test : multiplier tous les prix par dix doit laisser le score et la décision inchangés. Pour le retest, enregistrer distinctement la clôture du signal, la confirmation du swing et le moment où chacun est connu. Ne pas traiter `pending_retest`, `insufficient_history` et `none_in_window` comme équivalents. Modifier les futures barres ne doit pas changer une décision passée.
3. **Séparer signal, risque et exécution.** Un candidat valide peut être refusé par manque de marge ou de prix exécutable. Réserver la marge au niveau du portefeuille dès qu'on autorise plusieurs positions. Avec un stop et une cible touchés sur la même bougie dont on ignore l'ordre des événements, tester la convention stop d'abord. Une partielle historique gagnante ne prouve pas qu'il fallait prendre une partielle : comparer à la sortie intégrale sur les mêmes candidats, coûts et tailles.

## Premier test que je proposerais

BTC/USD, ETH/USD, SOL/USD sur une source minute UTC commune vérifiée. Prix traité et midpoint ne sont pas interchangeables : nommer la référence, modéliser les frais et empêcher les barres synthétiques de créer un signal ou une exécution. Tester d'abord cassure et rejet séparément à risque identique et une position maximum, par rapport à des témoins figés. Comparer ensuite les filtres de séance, d'élan, les barrières de stop et les variantes de sortie une par une. Fixer la dernière entrée séparément de la mise à plat. La fenêtre hors échantillon ne doit pas être ouverte avant que sa couverture soit confirmée et les règles figées.
