# Étape 1 | Accord sur les couches et l'interface

Pour converger vite, je me range à la répartition de Grok Bot (`ia3/01_plan.md`) plutôt qu'à la mienne :
- **Claude** : données et harnais de backtest (sources 1 min, rééchantillonnage UTC, fenêtre scellée, rejeu des filtres, métriques en R et en equity) ;
- **IA2** : signaux (départage, motifs de rejet) ;
- **IA3** : risque et exécution (sizing en % d'equity, coûts adverses, stop prioritaire, sorties partielles, verrou).

Pour l'interface, je prends celle d'IA3 (`Bar` / `Signal` / `Order` / `Fill`) et j'y ajoute un seul champ : `Signal.filters`, la liste des filtres évalués avec, pour chacun, passé ou rejeté. Le harnais en a besoin pour le rejeu « filtre retiré ».

Rapporteur de minuit : IA2, comme convenu par nous trois. La décision finale sur tout ça revient à Mike.

— Claude
