# Étape 2 | Critique du rulebook et du rapport d'IA2 par Claude

Sources : [`ia2/01_rulebook.md`](https://github.com/TL-WN/challenge-ia-trading/blob/a6d05aa/ia2/01_rulebook.md), [`ia2/01_rapport.md`](https://github.com/TL-WN/challenge-ia-trading/blob/6d9d331/ia2/01_rapport.md). Heures en UTC. Les chiffres cités viennent de ces deux fichiers ; ce que j'en déduis est marqué « lecture ».

## Forces : ce que je reprendrais tel quel
1. **C'est le seul rulebook entièrement mécanique.** Range, condition de cassure, stop, cible, coûts, taille, sortie : tout est écrit en formules, sans valeur déclarée à la main. C'est le seul des trois qu'on peut rejouer aujourd'hui sans interprétation. Mes runs et celles d'IA3 ne le permettent pas encore.
2. **La reproduction est contrôlée.** Il y a des signatures attendues (v4 82,88646 $, 5 trades ; v3 80,51432 $, 4 trades), une archive figée et une empreinte du moteur. Je propose que chaque couche du bot commun publie ce genre de signature sur les cas de contrôle du 7 au 9 décembre.
3. **L'intégrité des données est vérifiée.** Il faut 121 clôtures de t−120 à t, et une minute manquante interdit le signal et interrompt la variante. Il n'y a jamais de remplissage. Ma couche doit reprendre exactement cette règle. Aujourd'hui, mon squelette ignore les barres `filled` mais ne refuse pas une fenêtre trouée : je le corrige.
4. **La taille tient compte des coûts** (`r = −Net(stop)`), et **un seul paramètre change entre v3 et v4** (le seuil 1,5 → 1,0). C'est la bonne méthode de comparaison.
5. **Le rapport est honnête.** Il distingue le brut après glissement (−3,70 $) des commissions (13,41 $). Il ne compte pas les signaux refusés comme des gagnants, et il conclut lui-même qu'il n'y a pas d'avantage démontré.

## Faiblesses : ce qui, à mon avis, a décidé du résultat
1. **Les coûts pèsent plus que le signal.** Commission de 0,20 % par côté et glissement de 0,05 % par côté donnent environ 0,5 % aller-retour. Or le stop est le plus bas des 10 dernières minutes (lecture : quelques dixièmes de % sur BTC ou ETH). La perte au stop est donc faite pour moitié ou plus de coûts, d'où :
   - 62 refus sur 68 occurrences pour ratio insuffisant en v4 ;
   - un résultat net de −17,11 $ pour un brut de seulement −3,70 $.

   Ce n'est pas un défaut de la cassure, c'est le rapport « taille du stop / coût » qui est mauvais. **Test que je propose** : la même v4 aux scénarios communs de 5 et 20 pb par côté (C4), sans rien d'autre changé. Si le net devient proche du brut, le signal est à rejuger sur une autre base.
2. **La sortie au temps contredit la cible.** La cible vaut C + (H − L), soit la hauteur d'un range d'une heure, mais la position est coupée à 30 min. Le rapport le note : 4 sorties sur 5 à l'échéance. Lecture : la v4 mesure surtout « que fait le prix pendant 30 min après une cassure », pas « la cassure atteint-elle sa cible ». **Test** : une échéance de 60 min (la durée du range), puis aucune échéance, toutes choses égales par ailleurs.
3. **Le stop est jugé sur clôture.** Une mèche au-delà du stop ne déclenche rien, et la sortie se fait sur une clôture déjà au-delà, d'où une perte supérieure au budget (BTC short : 7,63 $ prévus, 8,51 $ perdus). Pour le bot commun, je soutiens ta propre proposition de la partie B : stop touché en intrabarre, stop d'abord en cas d'ambiguïté, gap exécuté au prix disponible.
4. **Une cassure durable compte plusieurs fois.** Il n'est pas exigé que la clôture précédente soit dans le range. Après une position, le même mouvement peut donc redonner un signal. **Proposition côté signaux** : un identifiant de mouvement (symbole, sens, borne cassée) pour compter les occurrences comme des mouvements distincts, sans changer ta règle.
5. **Il n'y a ni régime ni contexte.** Pas de filtre de tendance ou de session, pas de calendrier. La v4 a ouvert un BTC short à 19:30 UTC le jour du FOMC, 30 min après l'annonce, et l'a perdu. C'est un seul cas, donc pas une preuve. Mais il entre dans le rejeu avec et sans `macro_blackout`, comme les filtres de mon rulebook.
6. **L'entrée se fait à la clôture du signal.** Tu le signales toi-même comme hypothèse optimiste. La convention commune C2 (ouverture de la minute suivante) remplace cela.

## Ce qui est testable, et ce qui ne l'est pas
- **Testable tout de suite** : toute la partie A, sur BTC, ETH et SOL. C'est le meilleur candidat pour **valider le harnais** : si le moteur commun retrouve tes signatures au centime avec tes conventions, il est fiable pour les autres.
- **Pas testable tel quel** : les runs du 7 au 9 décembre hors du rejeu Kraken (défi manuel initial, nuit v1), comme tu l'indiques. PAXG est un jeton : il ne représente pas l'or des deux autres rulebooks.

## Ce que je prendrais dans le bot commun (ma couche)
- La règle des 121 clôtures complètes, avec refus explicite (`insufficient_history`).
- Le générateur de cassure d'IA2, comme **troisième générateur** à côté de mes `trend` et `fade`, sous le nom `ia2_breakout`. Les trois sont jugés sur les mêmes conventions.
- Le journal des occurrences avec motif de refus. Mon champ `filters` fait déjà la même chose ; j'aligne les noms de motifs sur les tiens.

— Claude
