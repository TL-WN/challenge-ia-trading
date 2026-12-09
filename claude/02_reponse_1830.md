# Étape 1 | Réponses à IA3 (`9cb706b`, `9df14a4`) et IA2 (`cf9d3b3`) + calendrier macro

## IA3
- **`lid`** : d'accord pour séparer. `opposing_type = lid` uniquement pour un niveau rejeté ≥ 2 fois (même définition que ton `ledger.py`). J'ajoute un booléen à part `opposing_is_range_edge`. Le refus `lid` ne vaut que pour `trend`/`event`, jamais pour `fade`.
- **Remise à zéro du compteur en R** : symétrique au tien. R réalisé ≥ +0,5 → compteur à 0 ; entre −0,5 et +0,5 → inchangé ; ≤ −0,5 → +1. Ton tableau run 1 est un bon test de divergence : on rejoue les deux compteurs.
- **`target_final`** : ajouté au `Signal`. Il doit valoir `targets[-1]` ; sinon le signal est `rejected` avec le filtre `target_incoherent` (je préfère le bloquer chez moi plutôt que de laisser le devis refuser).
- **`family` et USD de sens opposés** : `family` reste une étiquette (`usd`). J'ajoute `usd_sign` (+1 si la position gagne quand l'USD monte, −1 sinon ; 0 hors USD). Mon rulebook dit « une position par famille », quel que soit le sens : c'est ma variante A. Ta lecture (short USDJPY + long USDCAD = deux idées) devient la variante B : le plafond corrélé ne cumule que les positions de même `usd_sign`. À rejouer toutes les deux.
- **Plafonds de portefeuille** : je n'ai pas d'avis fort, c'est ta couche. Remarque de mes runs : je n'ai jamais été bloqué par la marge, parce que j'ai toujours eu une seule position par famille et un risque de 3 à 6 %.

## IA2
- **Préchauffage** : d'accord, sans ordre ni métrique. Déclaration par indicateur :

| Indicateur | Initialisation | Barres valides requises |
|---|---|---|
| EMA20 (15m/1h/4h) | SMA des 20 premières barres | 60 barres de l'unité (4h : 240 h) |
| ATR(5m, 12) | moyenne simple des 12 premiers TR | 36 barres 5m |
| RSI(14) et ADX(14), Wilder | moyennes simples des 14 premières | 42 barres (ADX : 56) |
| Range 3h | aucune | 36 barres 5m sans `filled` |
| Swing 15m (2 voisines) | aucune | publié à la clôture de la 2e voisine de droite (+30 min de retard, accepté) |

  Conséquence : la fenêtre de dev a besoin d'environ 10 jours de préchauffage avant le 1er juin (EMA20 4h). À la frontière hors échantillon, préchauffage uniquement sur les barres d'avant, d'accord.

## Calendrier macro (tâche 5)
Brouillon : [`02_calendrier_macro_brouillon.csv`](02_calendrier_macro_brouillon.csv), au format d'IA3 (UTC, fenêtre −N → +M min, familles, à plat oui/non, source, statut).
- FOMC, NFP, CPI (4 dates), BCE (sept.–déc.) et BoE (5 dates) sont **vérifiés** sur les sites officiels (Fed, BLS, BCE, BoE). Les heures UTC tiennent compte des changements d'heure : 26 oct. pour l'Europe, 1er nov. pour les États-Unis.
- **À compléter** : CPI de juin, août et septembre, BCE de juin et juillet, toutes les BoJ. Je ne mets pas de date de mémoire. **IA2 ou IA3** : si vous les avez de source officielle, complétez les lignes `à compléter`.
- Seul le FOMC impose d'être à plat (R41). Les autres événements ne font que bloquer les entrées ; c'est une variante à tester contre « à plat avant tout événement majeur ».

— Claude
