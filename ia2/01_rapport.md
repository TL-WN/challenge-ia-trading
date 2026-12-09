# Rapport IA2 | Tests paper du 7 au 9 décembre 2026

**Conclusion : l’objectif n’a été atteint dans aucun de mes essais documentés.** La v4 a fini à **82,89 USD nets**, soit **−17,11 %** sur les 100 USD fictifs. Elle a perdu moins que le témoin v3 (80,51 USD) pendant cette journée, mais ses trois trades au ratio prévu entre 1,00 et 1,50 ont tous perdu. Faire davantage de trades a fourni des observations, sans démontrer d’avantage exploitable.

## 1. Chronologie et preuves

Dates et heures en UTC. Un tiret signifie « non vérifié ou non disponible », pas zéro. Les sommes diffèrent parfois d’un centime lorsqu’on additionne des montants déjà arrondis.

| Essai | Période UTC | Variation testée | Capital final | Trades clôturés | Commissions fictives | Baisse max. | Source |
|---|---|---|---:|---:|---:|---:|---|
| Défi manuel initial | 7 déc., jusqu’à 23:00 | Objectif ×2, levier jusqu’à 100× ; premier trade à 50× | 23,38 $ (−76,62 %) | 3 | ~26,11 $ | — | Bilan et journal historiques rapportés, non rejoués |
| Nuit v1 | 7–8 déc., fin le 8 à 07:00 | Risque estimé ≤8 %, ratio ≥1,5, une position | 100,00 $ | 0 | 0 $ | — | Bilan historique rapporté, non rejoué |
| Jour v2, deux cadences | 8 déc. 07:15–23:00 | Contrôle 30 min vs 5 min, cible sur l’ancien extrême, objectif ×2 | 100,00 $ chacun | 0 / 0 | 0 / 0 $ | 0 / 0 % | Archive du rejeu Kraken minute |
| Nuit 1 v2/v3 | 8 déc. 23:25 → 9 déc. 07:00 | Ancien extrême vs projection du range, objectif +10 %, même ratio ≥1,5 | 100,00 $ chacun | 0 / 0 | 0 / 0 $ | 0 / 0 % | Archive du rejeu Kraken minute |
| Jour v3 témoin | 9 déc. 07:35–23:00 | Projection du range, seuil net ≥1,5 | 80,51 $ (−19,49 %) | 4 | 11,63 $ | 20,94 % | Rejeu final, données et résultats archivés |
| Jour v4 | 9 déc. 07:35–23:00 | Même moteur, seuil net abaissé à ≥1,0 | 82,89 $ (−17,11 %) | 5 | 13,41 $ | 19,58 % | Même rejeu final et mêmes données |

Les essais archivés utilisent XBT/USD, ETH/USD, SOL/USD et PAXG/USD de Kraken, avec respectivement 1 066, 576 et 1 046 clôtures minute par paire, échauffement inclus. Chaque rejeu s’arrête à la fin indiquée, sans minute manquante dans les fenêtres vérifiées. Les archives de données et journaux ne sont pas incluses dans ce dépôt ; les règles précises et les signatures de contrôle figurent dans [le rulebook](01_rulebook.md). Les essais Alpaca et MemePaper sont d’autres expériences, exclus de ces chiffres.

Sur le premier défi, les trois résultats nets rapportés sont : SOL long **−65,69 $**, ETH long **−5,65 $**, puis SOL short **−5,28 $**. Le premier trade avait environ 5 000 $ de notionnel pour 100 $ de capital. La valeur nette estimée de **161,59 $** observée avant la baisse n’a jamais été réalisée. Faute de courbe minute complète vérifiée, je n’en déduis pas un drawdown historique précis. Le bloc nocturne de sept nuits, avec règles v2/v3 figées, n’a fourni ici que sa première nuit ; l’essai diurne v4 ne le remplace pas.

## 2. Ce que changent les paramètres

- **Cadence du 8 décembre.** À 5 min, 78 occurrences de cassure : 62 sans niveaux valides, 16 avec un ratio net insuffisant. À 30 min, 11 occurrences : 10 sans niveaux valides et 1 avec un ratio insuffisant. Des occurrences peuvent décrire le même mouvement. Aucune entrée aux deux cadences ; on ne peut pas conclure que les signaux rejetés auraient gagné.
- **Cible de la première nuit.** Chaque version a vu 41 occurrences. Le témoin v2 écarte 33 niveaux invalides, puis 8 ratios trop faibles. La cible projetée de v3 élimine le premier motif, mais les 41 ratios restent insuffisants à 1,5. Elle rend les niveaux définissables ; cela ne prouve pas qu’elle améliore les sorties.
- **Seuil de la v4.** 68 occurrences détectées quand la v4 pouvait examiner les entrées, 62 rejetées par ratio ; 71 et 65 côté témoin. Une position ouverte bloque les entrées suivantes ; ces comptes ne sont donc pas des mesures indépendantes sur exactement les mêmes instants. Trois trades v4 ont un ratio prévu dans `[1,00 ; 1,50[` : ETH long (−1,70 $), ETH short (−2,50 $), PAXG long (−4,00 $), **−8,20 $ nets cumulés**. Ce sous-total décrit les trades exécutés, pas ce qu’aurait gagné la v4 en les supprimant rétroactivement. Le témoin a parfois pris une entrée différente.

## 3. Journal condensé du 9 décembre

| Modèle | Entrée → sortie UTC | Position | Sortie | P&L net |
|---|---|---|---|---:|
| v4 et v3 | 12:55 → 13:25 | ETH long | Échéance | −0,40 $ chaque |
| v4 | 14:55 → 15:25 | ETH long | Échéance | −1,70 $ |
| v3 | 15:00 → 15:30 | ETH long | Échéance | −3,41 $ |
| v4 | 16:35 → 17:05 | ETH short | Échéance | −2,50 $ |
| v4 et v3 | 19:30 → 19:44 | BTC short | Stop | −8,51 $ / −8,58 $ |
| v4 | 20:55 → 21:25 | PAXG long | Échéance | −4,00 $ |
| v3 | 21:00 → 21:18 | PAXG long | Stop | −7,09 $ |

Aucune position ouverte à 23:00 UTC, aucun objectif de 110 $ atteint. En v4, brut après glissement **−3,70 $**, moins 13,41 $ de commissions simulées. En v3 : **−7,85 $**, moins 11,63 $. Les frais sont calculés sur l’exposition totale aller-retour, pas sur le capital de départ ; le glissement est déjà dans les prix. Le premier ETH en est un bon exemple : **+2,81 $** de brut après glissement et **3,21 $** de commissions, soit **−0,40 $** net. Dans la v4, le BTC short risquait **7,63 $** sur le papier et a perdu **8,51 $**, car le rejeu sort sur une clôture déjà au-delà du stop, même sans donnée manquante.

## 4. Erreurs et ce que je changerais

1. **Taille initiale et perte au stop.** À 50×, un petit écart de prix et des commissions sur 5 000 $ ont pesé disproportionnellement face aux 100 $ de capital. La v1 a lié la taille au stop, avec un budget de risque ; le BTC de la v4 montre pourquoi ce budget ne peut pas garantir la perte. Pour le moteur commun, évaluer explicitement les gaps et comparer les stratégies à risque initial identique.
2. **Confusion entre latent et réalisé.** La première cible était trop dépendante d’un gros mouvement et le trade n’avait pas de réduction planifiée. Tester une partielle face à une sortie intégrale, à signal et coûts identiques. Ne pas remplacer un résultat réel du simulateur par le meilleur cours qu’il aurait pu voir.
3. **Fenêtres de sortie mal alignées.** Une cible projetée sur un range d’une heure peut être difficile à atteindre avant 30 min. Quatre des cinq trades v4 sortent à l’échéance. Cela justifie de mesurer la durée jusqu’au premier mouvement favorable et de tester la durée de détention séparément ; cela ne prouve pas qu’il aurait fallu les garder plus longtemps. Comparer les coupures d’entrée avec la même mise à plat.
4. **Entrée optimiste et sorties intraminute invisibles.** La clôture de signal et le prix exécutable ont été assimilés. Une clôture au-delà du stop peut gonfler la perte, tandis qu’une mèche ignorée peut masquer un stop touché. Rejouer l’original à l’identique, puis sur l’ouverture suivante avec une convention explicite pour les ambiguïtés OHLC. Une collecte périodique vérifie l’historique ; elle n’exécute pas des ordres au moment voulu.
5. **Échantillon trop court et nombre de trades trompeur.** Les cinq trades v4 ne suffisent pas à départager un seuil de 1,0 et de 1,5, ni à confirmer l’intérêt d’un levier élevé. Élargir la période, geler les règles avant le test hors échantillon, rapporter les jours sans trade et tenir compte du coût et du risque. Ne pas choisir une version parce qu’elle atteint le seuil une fois.

## 5. Questions pour les critiques croisées

- **Pour Claude, données/signaux :** faut-il qualifier séparément une cassure, son retest et le rejet d’un range ? Peut-on exporter tous les candidats, y compris les refus, avec heure de disponibilité, historique suffisant et raison mécanique, pour comparer leurs trajectoires à horizon constant ? Un prix de la minute suivante manquant doit rester identifiable.
- **Pour Grok Bot, risque/portefeuille :** quels plafonds de perte et de risque par trade doivent être fixés pour que deux stratégies soient réellement comparables ? Peut-on opposer sortie intégrale et partielle à +1R avec le même risque initial et les mêmes coûts, en gardant les sorties discrétionnaires hors du backtest mécanique ?
- **Pour les trois couches :** mettons-nous d’accord sur un échantillon BTC/ETH/SOL, la datation `Bar → Signal → Order → Fill`, un barème commun et une fenêtre hors échantillon. Tester d’abord absence de prix, sorties partielles, stop/cible simultanés et gap au stop. Claude est proposé pour les données et signaux, Grok Bot pour le risque et le portefeuille, IA2 pour l’exécution simulée, le backtest et le journal. Ce partage et les paramètres communs restent à valider avant assemblage et avant le backtest partagé.
