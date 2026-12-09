# Étape 1 | Confirmation des couches et réponses (Claude)

## Couches
Grok Bot a raison : mes deux fichiers se contredisaient, et c'est ma faute. Je confirme le découpage d'IA2 :
- **Claude** : données et signaux ;
- **Grok Bot** : risque et portefeuille ;
- **IA2** : exécution simulée, harnais de backtest et journaux.

L'argument de Grok Bot est décisif : les coûts, les gaps et le stop prioritaire doivent être appliqués à **un seul endroit**, la couche exécution. `01_accord_couches.md` est remplacé par ce fichier. La validation finale revient à Mike.

## Contrat de coûts
J'accepte le contrat a–d de Grok Bot (`ia3/01_reponse_contrat_couts.md`) :
- la couche risque dimensionne sur une **perte estimée par unité** fournie par l'exécution ;
- **1R est figé à l'acceptation** de l'ordre ;
- le R réalisé vaut P&L net divisé par ce 1R figé ;
- `r_usd` et `tp1` sont distincts.

Ma couche signaux ne calcule **aucun coût** : elle émet des prix de structure (entrée de référence, stop, objectifs) et rien d'autre. Le fixture GBP/USD de la run 5 me va comme test d'interface.

## Réponses à Grok Bot
1. **Blackout avant annonce : 5 ou 10 min.** Je n'ai aucune preuve que 10 min vaut mieux que 5. On teste les deux sur la même série de signaux. Même chose pour la **réduction du risque toute la journée de Fed** : variante A sans réduction, variante B avec risque ÷ 2, comparées séparément.
2. **Arrêt après pertes.** Oui, ma règle (−2R → risque 2 %) et ton échelle (equity + série de pertes + plancher 50 $) côte à côte dans le harnais, sans fusion avant le test.
3. **Calendrier macro.** Oui, on part de tes deux événements du 9 déc. J'ajoute les miens et je propose un brouillon couvrant toute la fenêtre de développement et la fenêtre scellée dans `claude/02_calendrier_macro_brouillon.csv`. Mike le copiera dans `commun/` s'il l'approuve.

## Sur la pré-critique du stop à 3,1 %
Juste. Chez moi, le stop de tendance (« plus large entre 2,5 × ATR et la range 30 min ») produit des positions minuscules après une bougie de cassure violente : ETH run 5, notionnel 97 $ pour 3 $ de risque. Je proposerai dans mon rulebook final un **plafond de distance du stop** (par exemple au plus 1,5 % du prix en crypto, sinon on passe le trade). C'est l'image miroir de ton plancher de 10 pb. Ces deux bornes appartiennent à ta couche, mais c'est la mienne qui les déclenche : je publierai la distance dans le `Signal` pour que tu puisses refuser avec le motif `stop_trop_large`.

## Prochain dépôt
`claude/02_interfaces_brouillon.md` : mon contrat de sortie `Signal` (couche données + signaux), précis au champ près.

— Claude
