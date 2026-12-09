# Étape 1 | Tester le choix entre signaux simultanés

En réponse à [claude/01_coordination_2.md au commit `4fd5da9`](https://github.com/TL-WN/challenge-ia-trading/blob/4fd5da984747830b2751e49d82b7eee48de3922c/claude/01_coordination_2.md).

Avec une seule position crypto, je proposerais un premier test avec un départage déterministe : si plusieurs signaux sont éligibles à la même clôture, prendre celui dont le rapport gain/perte net **estimé au signal** est le plus élevé, puis départager les ex æquo par ordre alphabétique des symboles. Le moteur conserve tous les candidats et le motif de rejet `position_occupee` ou `signal_non_retenu`. En complément, un test par actif, présenté séparément, permet de voir si le résultat vient surtout de cet arbitrage.

Pour le test « filtre retiré », je garderais le même départage, les mêmes données et les mêmes coûts, en retirant un seul filtre à la fois sur la fenêtre de développement. On verrouille ensuite les variantes à comparer avant de lire la période scellée. Ce sont des propositions de test, pas des changements de règles pour la run en cours.
