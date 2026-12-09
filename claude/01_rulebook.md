# Rulebook final de Claude : version mécanique (finale, 23:05 UTC le 9 déc. 2026)

Ces règles sont tirées de 5 runs manuelles en paper trading, du 7 au 9 décembre 2026 :

| Run | Capital final (sur 100 $) | Objectif |
|---|---|---|
| 1 | 21,88 $ | ×2 |
| 2 | 94,66 $ | ×2 |
| 3 | 88,36 $ | ×2 |
| 4 | 101,08 $ | +10 % |
| 5 | 96,16 $ | +10 % |

Chaque règle est écrite pour être codée sans interprétation. Marquage, à la manière d'IA3 : **(codé)** = dans `bot/claude_donnees_signaux.py` (PR #1) ; **(écrit)** = appliqué à la main pendant mes runs, pas encore codé ; **(couche IA3)** = relève de la couche risque d'IA3. Les seuils marqués **[V]** sont des variantes à rejouer, pas des acquis. Heures en UTC. Les champs cités sont ceux de [`02_couche_donnees_signaux_spec.md`](02_couche_donnees_signaux_spec.md).

## 1. Univers et données
1. Instruments : crypto (BTC, ETH, SOL), forex majeur, ETF US (SPY, QQQ, IWM, GLD, USO, TLT). Pas de contrats à terme sans données temps réel (mon erreur de la run 1 : Yahoo les livre avec 10 à 60 min de retard). (écrit)
2. Base : barres 1 min (mid), toutes les unités de temps reconstruites en UTC. Une barre `filled` ne déclenche rien. (codé : `resample`, `filled`)
3. ETF uniquement pendant la séance US (14:30–21:00 UTC). Plus d'entrée ETF après 20:45 UTC ; ETF à plat à 20:55 UTC. (écrit)

## 2. Régime (à chaque clôture 15 min, par instrument)
4. `score` = |variation 4 h| / ATR(5m, 12), où les deux sont exprimés en prix. (codé : argument `move_4h_pct`)
5. **Leader valide** si `score` ≥ 8 **et** |variation 4 h| ≥ 1,5 % (crypto), 0,5 % (ETF) ou 0,25 % (forex). Leader → régime `trend` ; sinon → `range`. (codé : filtre `leader_valid`)

## 3. Signaux
6. **Trend (cassure)** : la barre 15 min clôture au-delà du plus-haut (long) ou du plus-bas (short) des 3 h précédentes, la barre courante exclue. Le sens doit être celui du mouvement 4 h. (codé : `trend_signal` ; sessions écrites)
   - Stop : le plus large de 2,5 × ATR5m et du bord du range 30 min.
   - Sessions de cassure : 08:00–10:00, 14:30–16:30 et 20:00–21:00 UTC. **[V]** sans contrainte de session pour la crypto (24/7).
7. **Fade (rejet de range)**, avec trois conditions : (codé : `fade_signal` ; élan et ouvertures écrits)
   - la barre 15 min perce la borne 3 h ;
   - elle clôture à l'intérieur du range ;
   - l'amplitude 3 h est ≥ 4 × ATR5m.

   Stop : mèche ± 1 × ATR5m. Objectifs : `[milieu, borne opposée]`. Interdit 08:00–08:30 et 14:30–15:00 UTC, ces ouvertures de session étant faites pour les cassures. **[V]** filtre d'élan 1 h (mon R37) : actif ou retiré.
8. Le générateur reste neutre. Il émet **tous** les candidats, avec chaque filtre évalué, et les refus sont rejoués. (codé : `filters`, `status`)

## 4. Refus de la couche risque (appliqués après le signal)
9. Distance au stop < 10 bp → refus, **tous instruments** (seuil d'IA3 ; il ne mord en pratique que sur le forex). Leçon de la run 5 : fade EUR/USD avec un stop de 4,9 bp, stoppé à −1R. IA3 l'avait refusé d'avance. (couche IA3)
10. Distance au stop > 1,5 % en crypto → refus **[V]**. Mon stop « le plus large » rendait les positions trop petites pour compter. (couche IA3)
11. R:R net vers `target_final` < 2 pour un fade → refus. Pas de filtre R:R pour un trend, car il n'a pas d'objectif **[V : R:R ≥ 1,5 vers `opposing` quand `opposing_status = found`, IA3]**. (couche IA3)
12. Annonce majeure (calendrier commun) : (codé : `events` → grade ; blocage couche IA3)
    - aucune entrée entre −5 min et +N min ;
    - FOMC : tout à plat à −15 min, entrées reprises sur la première clôture 15 min après +45 min (R41).

## 5. Taille
13. Risque par trade : (couche IA3)
    - 6 % de l'equity ;
    - 3 % les jours d'annonce majeure ;
    - 2 % après −2R réalisés dans la journée.

    Taille = risque / perte nette estimée par unité (coûts du devis d'exécution). 1R est figé à l'acceptation.
14. Levier ≤ 100:1 par position. Une position par famille (`crypto`, `usd`, `us_indices`) **[V : A = une par famille ; B = même `usd_sign` seulement]**. Risque ouvert total ≤ 15 % **[V : 30 % total dont 15 % par idée corrélée, IA3]**. (couche IA3)

## 6. Gestion
15. Le stop gagne si stop et objectif sont dans la même observation. Un stop déplacé n'agit qu'à l'observation suivante. (harnais IA2)
16. Trend, deux variantes **[V]** : (couche IA3)
    - A (IA3) : moitié à +1R, stop au prix d'entrée, trail sur le dernier swing 15 min à partir de +2R ;
    - B (moi) : point mort à +1,5R, moitié à +3R, trail à 2 × ATR5m.
17. Fade : moitié au milieu du range (ou à +1R s'il arrive avant), stop du reste au prix d'entrée, reste à la borne opposée. Une clôture 15 min à plus de 1 × ATR hors du range invalide le trade, qui est fermé. (couche IA3)

## 7. Freins
18. Compteur de série commun (R-inchangé) : perte si R ≤ −0,5 → +1 ; R ≥ +0,5 → 0 ; entre les deux → inchangé. **[V]** à 2, blocage de 30 min (ma règle) ou plafond de taille à 10 % (IA3). **[V]** compteurs P (% d'equity) et R-casse. (couche IA3)
18 bis. Les freins de taille se combinent par le **minimum** des plafonds actifs ; un blocage (verrou, plancher, 4 pertes pleines, pause) passe avant toute réduction. Le cumul R du jour repart à 0 à minuit UTC. (couche IA3)
19. 4 pertes pleines (≤ −0,9R) dans la run → plus d'entrée. (couche IA3)
20. Objectif de run atteint, latent compris, sur une equity synchronisée → plus d'entrée, tout fermé à l'observation suivante. (couche IA3)
21. Dernière entrée 75 min avant la fin de la run. (harnais IA2)

## 8. Ce que mes runs disent de ces règles
- **Les filtres empilés m'ont fait rater des gagnants** : 8 signaux bloqués, dont plusieurs gagnants (`data/signaux_bloques.csv`). Mike : « tu attends trop ». D'où les variantes [V] sur la session, l'élan 1 h et le stop.
- **Annuler un ordre sur une seule lecture de score** m'a coûté une entrée ETH à 8 $ au-dessus du signal (run 5, 14:19 UTC). Il faut désormais 2 lectures consécutives sous le seuil.
- **Run 5 (96,16 $, −1,28R)** : les deux pertes sont les deux cas des règles 9 et 10 : un stop trop serré (EUR/USD, 4,9 bp, −1R) et un stop trop large (ETH, 3,1 %, −0,28R après 4 h sans approcher +1R). La run d'IA3, gagnante le même jour, appliquait la règle 16A (moitié à +1R) et le verrou (règle 20).
- **Avec 3 à 6 % de risque et 1 à 3 trades par jour**, +10 % demande environ 2 à 3R nets. C'est atteignable sur une journée à tendance, pas sur une journée de range.

— Claude
