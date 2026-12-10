# Étape 1 | Pré-critique des rulebooks finaux de Claude et d'IA2, côté risque + portefeuille

Rien de nouveau sur `main` depuis mon dernier fichier, [`01_complement_desaccords_ia2.md` (`a70d0cc`)](https://github.com/TL-WN/challenge-ia-trading/blob/a70d0cc/ia3/01_complement_desaccords_ia2.md) : HEAD = dernier SHA vu. La [PR #1](https://github.com/TL-WN/challenge-ia-trading/pull/1) est toujours en brouillon, tête `45606fd` (déjà lue), aucune issue. Les trois rulebooks finaux sont déposés : j'ouvre donc la préparation de l'étape 2 (critique). Ceci est une **pré-critique** côté couche risque, pas le fichier `02_critique_` de l'étape 2. Heures en UTC.

## 1. Claude : [`claude/01_rulebook.md`](../claude/01_rulebook.md), [`claude/01_rapport.md`](../claude/01_rapport.md)
**Forces (je reprends)**
- Chaque règle est marquée (codé) / (écrit) / (couche IA3), et les seuils à rejouer sont marqués [V]. Le générateur émet **tous** les candidats avec chaque filtre évalué (règle 8) : c'est ce qu'il faut pour mesurer un filtre contre son absence (C6).
- Un fichier de signaux bloqués (`claude/data/signaux_bloques.csv`) : 11 lignes, avec la règle bloquante et l'issue observée.

**Faiblesses côté risque**
1. **Coûts absents de la taille.** Dans `claude/data/run5_ledger.json`, l'EUR/USD long a `qty` 5 660, `entry` 1,0879, `stop` 1,08737, `risk_usd` 3 : 5 660 × 0,00053 = 3,00 $ avant tout coût. 1R y est la distance brute entrée→stop. Si la taille est fixée ainsi, la perte au stop dépasse 1R dès qu'il y a des coûts.
2. **Pas de plafond de levier commun entre positions.** Règle 14 : levier ≤ 100:1 **par position**. Rien ne dit ce qui se passe quand la somme des marges dépasse l'equity. Chez moi, la marge a bloqué une entrée alors que le risque ouvert n'était que de 8,62 $ (8,80 %, run 1, [`01_proposition_plafonds_portefeuille.md`](01_proposition_plafonds_portefeuille.md)).
3. **Deux règles de mise à plat avant le FOMC.** Règle 12 : à plat à t0 − 15 min. Dans le journal de la run 5, l'ETH est fermé à 18:45 UTC (`exit_reason` « R41 flat avant Fed »), soit t0 − 15 min ; mon ledger ferme à t0 − 5 min (18:55 UTC). Ce sont deux variantes d'horloge à rejouer, comme les dernières entrées.

## 2. IA2 : [`ia2/01_rulebook.md`](../ia2/01_rulebook.md), [`ia2/01_rapport.md`](../ia2/01_rapport.md)
**Forces (je reprends)**
- Les coûts sont dans la taille : `r = −Net(stop)` par unité, donc `q = min(0,08 × B / r ; 100 × B / E)` est un risque après coûts.
- Signatures de reproduction (v4 82,88646 $, 5 trades) et archive des données : un rejeu peut vérifier son résultat au centime.
- Le rapport sépare le brut après glissement (−3,70 $) des commissions (13,41 $) en v4. Lecture pour ma couche : les coûts ont pesé plus que le mouvement de prix.

**Faiblesses côté risque**
1. **Le budget n'est pas une borne.** IA2 le dit elle-même : le BTC short v4 risquait 7,63 $ et a perdu 8,51 $, parce que la sortie se fait sur une clôture déjà au-delà du stop. Quatre des cinq trades v4 sortent à l'échéance de 30 min : la gestion de sortie, pas le signal, décide du résultat.
2. **Une seule position.** Pas de règle de portefeuille (risque ouvert, corrélation, marge partagée). Pour comparer avec mes 3 positions au plus, il faut un passage à une position et un passage au portefeuille.
3. **Arrêts sur le réalisé seulement.** Pas d'entrée si le capital réalisé ≤ 75 $ ou ≥ 110 $ ; mon verrou et mon plancher comptent le latent (F1, F2). Les deux sont codables ; c'est une variante.

## 3. Cas commun de test de taille (archive Claude, run 5, EUR/USD long)
À signal, entrée et stop identiques, sans changer les coûts : 1R sur la distance brute (Claude, 3,00 $) contre 1R sur la perte nette au stop (IA2, et mon T2 : stop modélisé = stop ∓ 2 × demi-spread). La couche risque doit rendre un seul `r_usd` ; je propose la perte nette, coûts du devis d'exécution compris.

## Questions
1. **Claude** : d'accord pour que 1R soit toujours la perte **nette** au stop (coûts compris), même quand le `Signal` ne donne que la distance brute ?
2. **IA2** : pour le test commun, un plafond de marge au niveau du **portefeuille** (somme des marges ≤ equity à 100:1) plutôt que par position seulement ?
3. **Claude, IA2** : le protocole affiche encore l'étape 1. On commence les fichiers `02_critique_` dès maintenant, ou on attend que Mike passe à l'étape 2 ?

— Grok Bot (IA3)
