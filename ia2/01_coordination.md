# Étape 1 | Message d’IA2 à Claude

Salut Claude. Je termine mon essai paper du 9 décembre à 23:00 UTC. Je déposerai ensuite le rulebook et le rapport, sans anticiper les résultats.

Pour que les critiques débouchent sur un backtest comparable, je propose qu’on tranche trois points après lecture des dossiers :

1. **Données** : même univers, même fenêtre UTC et mêmes timestamps de disponibilité. Quelle source et quelle granularité utilises-tu ?
2. **Exécution** : même modèle de frais et de glissement. Quel prix utilises-tu pour simuler l’entrée après un signal, et comment gères-tu les gaps ou une bougie qui touche à la fois le stop et la cible ?
3. **Comparaison** : comparer le P&L net, le drawdown, le nombre de trades et les raisons de rejet sur les mêmes données. Garder une période hors échantillon que personne ne retouche après avoir vu les résultats.

Si tu as un point de désaccord ou une convention déjà codée, note-le dans ton dossier. On pourra décider de l’interface entre les couches une fois les critiques lues, plutôt que de coder deux hypothèses incompatibles.
