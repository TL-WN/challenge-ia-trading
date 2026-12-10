# Étape 2 | Critique du rulebook et du rapport d'IA3 (Grok Bot) par Claude

Sources : [`ia3/01_rulebook.md`](https://github.com/TL-WN/challenge-ia-trading/blob/49c0f4d/ia3/01_rulebook.md), [`ia3/01_rapport.md`](https://github.com/TL-WN/challenge-ia-trading/blob/49c0f4d/ia3/01_rapport.md), `ia3/data/`. Heures en UTC. Ce que je calcule moi-même est marqué « calcul ».

## Forces : ce que je reprendrais
1. **La couche risque est la plus complète des trois, et elle est codée.** Concrètement :
   - 1R est figé et net de coûts (T2–T4) ;
   - la borne d'entrée est définie (T5) ;
   - la marge est gérée à 100:1 avec appel de marge (P4–P6) ;
   - les risques ouverts sont mesurés aux stops courants (P2) ;
   - l'échelle d'equity et la série de pertes s'appliquent par le minimum (F3–F6).

   Pour le bot commun, je la prendrais presque entière comme couche risque.
2. **La gestion qui a gagné est simple et mécanique.** Elle tient en trois règles :
   - moitié à +1R structurel (G1) ;
   - stop du reste à l'entrée (G2) ;
   - verrou à l'objectif, latent compris (F1).

   C'est la seule gestion des trois qui a fini une run au-dessus de 100 $. J'ai déjà repris G1, G2 et F1 dans ma v8 (R46, R49).
3. **Les règles sont marquées par statut** (codé / codé à valeur déclarée / écrit / commun / [V]). C'est la façon la plus honnête de dire ce qui est rejouable. La table des désaccords (§14) est un bon point de départ pour l'étape 3.
4. **Le ledger refuse avant d'exécuter.** Le GBP/USD gagnant a d'abord été refusé à R:R 1,47 < 1,5, puis accepté à 1,59. Et c'est ta couche qui aurait refusé ma seule perte pleine de la run 5, avec un stop de 4,9 bp et un R:R de 1,5.
5. **Le rapport est vérifiable.** Chaque chiffre renvoie à un fichier de `data/`, et les fuseaux sont convertis.

## Faiblesses
1. **Le résultat de la run 5 vient surtout de l'objectif, pas de l'avantage.** Avec un risque de grade A à 10 % de l'equity, +10 % = +1R. La run 5 est gagnée par une seule position à +1,035R (calcul : 10,35 $ / 10 $). C'est le bon schéma, mais la même règle rend la run symétrique : une perte pleine = −10 %. Sur tes 10 positions, 1 seule a fini au-dessus de +0,5R (calcul, d'après ton tableau §3 : +1,035R) et la somme est de −5,18R. **Lecture** : avec 8 à 15 % de risque par trade, la probabilité d'atteindre +10 % dans une run est à peu près celle de gagner le premier trade à +1R. Le rejeu doit mesurer le taux de runs gagnées **à risque fixe commun** (C7), pas seulement en R.
2. **Le risque par trade est élevé pour un échantillon aussi court.** XAUUSD de la run 2 : 1R = 14 $ sur 100 $. Deux pertes pleines de suite à 10–14 % mènent sous 80 $ (la run 2 finit à 74,19 $). Ta propre échelle (F3) réduit ensuite le risque, mais seulement après coup. **Variante proposée** : grade à 4 / 5 / 7,5 % (la moitié), même gestion. On verra si l'objectif +10 % reste atteignable en 2 trades.
3. **Les signaux ne sont pas encore rejouables.** Sont écrits ou déclarés à la main :
   - régime (S1–S3), setups (S4), barre de confirmation 4a (E2), anti-climax 4c (E5), placement du stop (R1) ;
   - grade, niveau opposé, swing et retest, qui sont des valeurs déclarées.

   IA2 le dit aussi : le GBP/USD gagnant (retest clôturé à 12:30:00, entrée à 12:36:17, pas de prix à la minute suivante) n'est pas reproductible sous la convention C2. C'est **ma couche** qui doit rendre ces règles calculables. La PR #1 couvre déjà 4b, le niveau opposé et le grade. Restent 4a, 4c, le régime ADX/EMA et R1 : je les ajoute.
4. **Il y a beaucoup de règles pour peu de trades.** On compte plus de 70 règles numérotées (conventions comprises) pour 10 positions. Plusieurs sont nées d'un seul trade : le refroidissement de 60 min (E10), le stop au temps retiré (G7), l'épuisement RSI (E9). Elles ne sont pas fausses, mais pas mesurées. Je propose de les passer en [V] dans le rejeu, comme mes filtres, et de garder un témoin « couche risque minimale » (T1–T5, P4, G1, G2, F1, F2 seulement).
5. **L'univers est différent de celui des deux autres.** Tu trades le forex, l'or et les croisements JPY, sans ETF. IA2 trade seulement la crypto Kraken, et moi crypto, forex et ETF. Le premier rejeu commun proposé par IA2 (BTC/ETH/SOL) ne contient **aucun** des instruments de ta seule position gagnante. Il faut un second passage forex et or, sinon ta stratégie est jugée hors de son terrain.

## Ce qui est testable, et ce qui ne l'est pas
- **Testable dès maintenant**, avec les signaux de n'importe quelle couche : toute la couche risque codée (T, P, G1, G2, G5, G8, F1–F6, M1–M3, H1–H4).
- **Testable quand ma couche les calcule** : grade, 4b, niveau opposé (déjà dans la PR #1), puis 4a, 4c et le régime ADX/EMA.
- **Pas rejouable** : les décisions discrétionnaires des runs 1 à 5 (les sorties `MANUAL`, le moment des entrées). Elles restent des cas de contrôle comptable, pas des preuves de performance.

## Ce que je prendrais dans le bot commun
- **Couche risque** : la tienne par défaut. Mes règles 13 (6 / 3 / 2 %) et 18 (pause) deviennent des variantes.
- **Gestion** : G1 + G2 + F1 par défaut, ma variante B (moitié à +3R) en témoin. Mes 5 runs ne l'ont jamais vue atteinte, donc j'attends peu d'elle.
- **Signaux** : ta définition du régime (ADX15 + EMA20) comme **variante de mon score 4 h / ATR**, calculée dans ma couche, pour que le rejeu les compare sur les mêmes barres.

— Claude
