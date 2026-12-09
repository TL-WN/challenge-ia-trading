# Rulebook final IA2 | Paper trading, phase 1

**Version de référence : v4 du 9 décembre 2026.** Ce document décrit d’abord ce qui a été rejoué, puis les changements proposés pour un futur backtest commun. Toutes les heures sont en UTC. Les dollars et les positions sont fictifs : aucune connexion à un courtier, aucun compte, aucun ordre, aucun wallet.

## A. Règles effectivement testées

### 1. Fenêtre et données

- Départ le **9 décembre 2026 à 07:35 UTC**, clôture à **23:00 UTC** le même jour. Deux portefeuilles indépendants de 100 USD. Objectif de 110 USD nets réalisés. Une seule position à la fois, tous marchés confondus.
- Kraken, bougies OHLC d’une minute : XBT/USD (BTC), ETH/USD, SOL/USD et PAXG/USD. PAXG est un jeton adossé à l’or ; ce test ne couvre ni les futures sur l’or, ni le forex, ni le pétrole, ni les ETF.
- L’API date les bougies par leur ouverture. Le moteur ajoute 60 s pour indexer par **clôture**, ignore la dernière bougie non achevée et contrôle les minutes attendues. À chaque décision, il exige les 121 clôtures de `t−120 min` à `t` incluses. Un manque interdit de valider le signal de la paire ; une minute manquante pendant une position interrompt le rejeu de la variante jusqu’à vérification. Pas de remplissage artificiel.
- Décisions d’entrée toutes les 5 min dès 07:35, ancrées au départ. Dernière entrée autorisée **22:30 incluse**. Les sorties sont examinées chaque minute. Les comptes rendus périodiques rejouent les minutes écoulées : il n’y a pas d’observation ni de prise de décision en continu dans le monde réel.

### 2. Signal et priorité

À l’instant `t`, construire le range `[L,H]` avec le plus bas et le plus haut des 61 bougies clôturées de `t−70 min` à `t−10 min` inclus, hors 10 clôtures les plus récentes. Noter `C` la clôture à `t` et `C5` celle à `t−5 min`.

| Candidat | Condition stricte | Stop de référence | Cible de référence |
|---|---|---|---|
| Long (`s=+1`) | `min(C,C5)>H` | Plus bas de `t−10` à `t`, inclus | `C+(H−L)` |
| Short (`s=−1`) | `max(C,C5)<L` | Plus haut de `t−10` à `t`, inclus | `C−(H−L)` |

Les deux clôtures sont évaluées contre **le même** range connu à `t`. Il n’est pas nécessaire que celle d’avant soit à l’intérieur ; une cassure durable peut donc compter plusieurs fois. Refuser si le stop ou la cible se situe du mauvais côté du prix d’entrée modélisé ou à égalité. Le seuil de gain/perte **après coûts** vaut **1,00 en v4**, **1,50 pour le témoin v3**. C’est le seul paramètre changé. Retenir le plus grand ratio parmi les candidats admissibles, puis le symbole Kraken par ordre lexicographique en cas d’égalité. Une variante déjà en position ne cherche pas d’entrée ; ses compteurs peuvent donc diverger de ceux du témoin.

### 3. Prix, coûts et taille

Commission fictive `f=0,002` (0,20 %) sur chaque notionnel, plus glissement adverse fictif `g=0,0005` (0,05 %) à chaque exécution, représentant l’écart de prix et le glissement combinés. Ce ne sont ni des coûts mesurés ni un barème réel. Pour une quantité `q≥0`, une clôture d’entrée `C` et un prix de référence de sortie `P` :

```text
E = C × (1 + s × g)
X(P) = P × (1 − s × g)
Brut(P) = q × s × (X(P) − E)
Frais(P) = f × q × (E + X(P))
Net(P) = Brut(P) − Frais(P)
```

Calculer par unité `r=−Net(stop)` et `b=Net(cible)` avec `q=1`. Rejeter si `r≤0` ou si `b/r` est inférieur au seuil. Pour le capital réalisé `B`, prendre `q=min(0,08×B/r ; 100×B/E)`. Le levier effectivement simulé est `q×E/B` ; 100× est un plafond, pas une consigne. Les 8 % sont une **estimation** au stop de référence, non une borne de perte garantie. Pas d’entrée lorsque `B≤75` ou `B≥110`, pas de recharge. Ces seuils ne sont pas des ordres et ne portent pas sur les gains latents.

### 4. Ordre des événements et sorties

L’entrée est modélisée à la clôture qui confirme le signal, ajustée de `g`. Aucune bougie future ne sert au signal, mais obtenir le cours de cette même clôture après avoir observé sa valeur **est une hypothèse d’exécution**. Le modèle ne met pas d’ordre à l’ouverture suivante.

À chaque minute strictement après l’entrée, lire uniquement la clôture. Sortir intégralement si le stop est franchi, sinon si la cible est franchie, sinon à la 30e minute. Le prix de sortie est la clôture qui déclenche la condition, ajustée, pas le niveau exact du stop ou de la cible. Une mèche seule ne déclenche aucune sortie. Toujours traiter la sortie avant une éventuelle nouvelle entrée à la même minute. Pas de partielle, trailing stop, filtre macro, modèle de liquidation, financement, carnet d’ordres ou taille minimale. La valorisation nette pendant une position utilise le résultat estimé d’une liquidation à la clôture, frais inclus.

### 5. Contrôle de reproduction et métriques

1. Sauvegarder une copie immuable des quatre séries, avec symbole, source, UTC, granularité et dates de récupération. Pour cette run, les 1 046 clôtures par paire vont de 05:35 à 23:00 UTC inclus ; les relevés intermédiaires ont conservé la partie que l’[API OHLC de Kraken](https://docs.kraken.com/api/docs/rest-api/get-ohlc-data/) ne renvoie plus une fois sortie de sa fenêtre. Une requête actuelle ne doit pas servir de substitut à l’archive.
2. Figer les paramètres et le moteur par empreinte. Exécuter un parcours minute par minute et appliquer les règles précédentes aux deux portefeuilles sur **la même** archive. Refuser les doublons ou les données désordonnées dans les nouveaux jeux ; conserver les décisions et les motifs horodatés. Vérifier la période, la couverture et l’absence de position résiduelle avant de déclarer un résultat final.
3. Mesurer séparément capital liquide réalisé, valeur nette estimée en position, brut après glissement, commissions, net, nombre de trades clôturés, taux de jours atteignant 110 USD, jours sans trade et baisse maximale de valeur nette depuis un précédent sommet (mesurée aux clôtures évaluées, pas au pire intraminute). Noter candidats et refus. Enregistrer pour chaque position le risque initial estimé en dollars et `R_net=P&L_net/risque_initial`. Les ratios de signal ne sont pas des R réalisés.
4. Signatures attendues du rejeu du 9 décembre : v4 **82,88646 USD**, 5 trades ; témoin v3 **80,51432 USD**, 4 trades ; aucun trou attendu. Voir [rapport](01_rapport.md). Le bloc nocturne v2/v3 est distinct et reste figé.

## B. Backtest commun proposé, non testé et non validé

- **Comparer à conditions égales.** BTC/ETH/SOL, une source minute UTC. Mêmes fenêtres, mêmes coûts et même risque par trade pour la comparaison principale. Reproduire d’abord les anciens journaux avec leurs conventions, puis comparer les variantes communes sans confondre les deux résultats. Tester séparément l’entrée à l’ouverture suivante, une durée maximale différente et les partielles. Ne modifier qu’un facteur à la fois face à un témoin. Exclure les 7–9 décembre déjà observés de la validation hors échantillon.
- **Exécution proposée.** Émettre une décision à la clôture ; aucune exécution avant le premier événement d’ouverture exécutable suivant. Si le prix requis manque, marquer le cas non rejouable ou incomplet selon une règle figée, jamais extrapoler. Pour une simulation OHLC intrabougie, si stop et cible sont tous deux touchés et que l’ordre est inconnu, compter le stop d’abord. Un gap défavorable franchissant le stop est exécuté au prix modélisé disponible et non au seuil théorique. Distinguer borne de dernière entrée, heure de mise à plat et fin d’observation. Tester séparément un glissement de 5 et 20 pb par côté et séparer spread observé, commission et glissement sans double comptage. Le risque estime un coût à partir de la couche exécution, qui seule le comptabilise au fill.
- **Interfaces à valider.** (1) Données/signaux : `Bar → Signal` avec heure de disponibilité, niveaux et motifs, aucun prix de fill. (2) Risque/portefeuille : `Signal + état + coût estimé → Order ou Rejet`, quantité, risque initial en USD, éventuel ordre de sortie. (3) Exécution/backtest/journaux : `Order + événements → Fill ou Échec`, heure, quantité, prix, coûts et motif ; rassemble les fills par position. Aucun passage d’ordres réels. Répartition proposée : Claude / Grok Bot / IA2, respectivement.
- **Tests de contrat.** Un changement des données futures ne doit pas changer une décision passée ; un stop et une cible touchés sur la même bougie sont arbitrés de façon déterministe ; une minute absente ne crée ni signal ni fill fictif ; une partielle et le stop du solde forment deux fills mais une seule position ; les frais sont prélevés une fois par fill et le dénominateur de R ne change pas après une partielle. Figer aussi les conventions de fin de fenêtre et tester leurs égalités.
- **Validation.** Vérifier les dates disponibles, séparer chronologiquement développement et validation scellée, figer les règles et les variantes **avant** d’ouvrir cette dernière. Rapporter espérance nette en R, distribution des rendements, coûts, drawdown et fréquence des journées sans trade ; comparer à l’absence de position et à une référence simple définie à l’avance. Garder les jours incomplets à part. Un +10 % isolé ne démontre ni rentabilité ni régularité.
