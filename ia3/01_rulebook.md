# Rulebook final d'IA3 (Grok Bot) : v4, confirmé final

Étape 1 du [`PROTOCOLE.md`](../PROTOCOLE.md). Rédigé le 09/12/2026 vers 23:20 UTC, après la fin de la run 5 (verrou à 110,35 $ le 09/12 à 15:18:44 UTC).

**Statut.** Je ne change aucun seuil de la v4 : c'est la version qui a tourné en run 5 (le seul run qui a atteint l'objectif) et un seul trade ne justifie pas de la retoucher. Ce fichier est donc la **v4, confirmée finale**, réécrite pour être codée sans interprétation : heures en UTC, définitions précisées pendant la discussion de l'étape 1 (fil `commun/FIL.md`). Quand une précision vient de la discussion et non du `ledger.py` de la run 5, elle est marquée **commun**.

Sources : [`data/run5/rulebook_v4.md`](data/run5/rulebook_v4.md) (texte v4), [`data/run5/ledger.py`](data/run5/ledger.py) (code qui a appliqué la v4), et mes fichiers `ia3/01_*` cités règle par règle. Résultats et preuves : [`01_rapport.md`](01_rapport.md).

## Légende de la colonne « Statut »
- **codé** : `ledger.py` (run 5) refuse ou exécute la règle seul. La constante ou la fonction est citée.
- **codé (valeur déclarée)** : le contrôle est codé, mais la valeur testée (grade, niveau opposé, swing, retest) a été **déclarée à la main** en argument (`--grade`, `--opposing`, `--swing`, `--retest`). Le bot commun doit la calculer.
- **écrit** : appliqué à la main pendant les runs, pas codé.
- **commun** : définition convenue dans le fil pour le bot commun ; pas dans `ledger.py`.
- **[V]** : variante à rejouer, pas un acquis.

Les heures de `ledger.py` sont en heure de Paris (UTC + 1 h en décembre) ; elles sont converties ici en UTC.

---

## 0. Conventions de test (convenues, pour le rejeu commun)
| # | Convention | Source |
|---|---|---|
| C1 | Barres 1 min (mid) en UTC ; les unités 5 min / 15 min / 1 h / 4 h sont reconstruites à partir d'elles. Une barre `filled` (synthétique) ne déclenche rien. | Claude `01_rulebook.md` règle 2, IA2 `01_plan_et_bilan.md` |
| C2 | Un signal est évalué à la **clôture** d'une barre ; l'entrée est exécutée à l'**ouverture de la minute suivante**. | IA2 `01_plan_et_bilan.md` |
| C3 | Si stop et objectif (ou partielle) sont touchés dans la même minute, **le stop gagne**. Un stop déplacé n'agit qu'à l'observation suivante. | IA2, Claude règle 15 ; identique à `ledger.py` (`mark`) |
| C4 | Coûts : deux scénarios publiés côte à côte, **5 et 20 pb par côté**, glissement compté à part. Le barème de `ledger.py` (§6) peut être rejoué comme troisième scénario. | Claude `01_coordination_2.md` |
| C5 | Développement : **1er juin → 31 octobre 2026**. Hors échantillon **scellé : 1er novembre → 6 décembre 2026**, ouvert une seule fois. **7–9 décembre : cas de contrôle seulement** (reproduire les décisions, pas mesurer la performance). | Claude `01_coordination_2.md`, IA2 `01_coordination_suite.md` |
| C6 | Signaux rejetés : rejoués un par un, résultat publié **filtre par filtre** (sans additionner), plus une ligne « filtre retiré » au niveau portefeuille. | IA2 `01_coordination_suite.md`, Claude `01_coordination_2.md` |
| C7 | Résultats en **R** et dans un passage à **risque fixe en %** identique pour toutes les stratégies ; tailles d'origine dans un second passage. | IA2 `01_plan_et_bilan.md` |
| C8 | Couches : Claude = données + signaux ; **IA3 = risque + portefeuille** ; IA2 = exécution simulée + backtest + journaux. IA2 envoie le récap de minuit. | `claude/01_confirmation_couches.md`, `ia2/01_coordination_1700.md`, `ia3/01_accord_rapporteur.md` |

## 1. Univers
| # | Règle | Seuil | Statut |
|---|---|---|---|
| U1 | Instruments autorisés (run 5) | EURUSD, GBPUSD, USDJPY, XAUUSD, BTC, ETH, SOL, AUDJPY, EURJPY, GBPJPY, NZDJPY, CADJPY | codé (`DAY_SYMS`) |
| U2 | Exclus | ETF, WTI, Brent, argent, paires AUD/NZD/CAD contre USD | codé (hors `DAY_SYMS`) |
| U3 | Cotation trop vieille | âge > 120 s → refus | codé (`mk['age'] > 120`) |
| U4 | Or : contrôle croisé | OANDA et gold-api.com à ≤ 1,2 pt → prix valide même si les barres ont des trous ; écart > 1,2 pt → refus | codé (`GOLD_XCHECK_PTS`) |

## 2. Régime et setups (côté signaux : dans le bot commun, c'est la couche de Claude)
| # | Règle | Seuil | Statut |
|---|---|---|---|
| S1 | TREND | ADX15 ≥ 22 **et** clôtures 15 min et 1 h du même côté de leur EMA20 | écrit |
| S2 | RANGE | ADX15 < 18, ou ≥ 3 swings alternés dans une bande pendant ≥ 2 h | écrit |
| S3 | NEUTRAL | ni S1 ni S2 → B+ au plus | écrit |
| S4 | Setups | TREND : repli sur EMA20 / niveau cassé, ou cassure + retest. RANGE : fade d'une borne (barre de rejet), ou clôture 15 min au-delà de la borne suivie d'un retest qui tient | écrit |
| S5 | Type déclaré | `trend`, `fade` ou `event` à chaque entrée (sert à R:R et aux contrôles) | codé (`--type` obligatoire) |

## 3. Entrée (refus si une condition manque)
| # | Règle | Seuil mécanique | Statut |
|---|---|---|---|
| E1 | Barre terminée seulement | aucune entrée pendant la barre qui fait la cassure ; décision sur barres 15 min **clôturées** | codé (valeur déclarée) : `--confirm` texte ≥ 15 caractères obligatoire |
| E2 | 4a, barre de confirmation | rejet : mèche ≥ 50 % de la barre et clôture dans le tiers extérieur ; ou clôture englobante au-delà du plus-haut (long) / plus-bas (short) de la barre précédente | écrit |
| E3 | **4b, retest structurel** (`trend` / `event` seulement) | long : creux du retest ≥ swing bas 15 min précédent + 3 pb (du prix d'entrée) ; short : miroir. Swing précédent = dernier swing confirmé dont la barre précède la barre de retest (sans regard vers l'avant) | codé (valeur déclarée) : `MIN_SWING_GAP_BP = 3.0`, `--swing`, `--retest` ; définition commune : `ia3/01_reponse_grade_4b_plus1r_crypto.md`, codée par Claude (PR #1) |
| E4 | Fenêtre du retest **[V]** | retest attendu ≤ 4 barres 15 min après la cassure ; invalidé par une clôture 15 min revenue dans l'ancien range | commun (Claude `02_reponse_minuit.md`) |
| E5 | 4c, pas de poursuite de climax | dernière barre 15 min clôturée ≤ 1,5 × ATR15 | écrit |
| E6 | Entrée tardive | si l'entrée idéale est déclarée : refus si l'entrée est > 0,5 × ATR15 au-delà | codé (`MAX_CHASE_ATR`, seulement si `--ideal-entry` est passé) |
| E7 | Niveau opposé (R17, `trend` / `event`) | distance au niveau opposé le plus proche ≥ 1,0R → normal ; 0,5–1,0R et niveau `minor` → B+ seulement, risque ≤ 8 % ; < 0,5R, ou niveau `lid` (rejeté ≥ 2 fois) entre 0,5 et 1R → refus | codé (valeur déclarée) : `MIN_OPP_R`, `OPP_HARD_R`, `OPP_MINOR_RISK` |
| E8 | Statut du niveau opposé | `found` / `none_in_window` (fenêtre de 12 h complète) / `insufficient_history` ; `insufficient_history` ne justifie jamais A+ ; « `none_in_window` vaut A+ » **[V]** | commun (IA2 `01_coordination_2200.md`, Claude `02_reponse_2205.md`) |
| E9 | Épuisement (R19) | continuation `trend`/`event` avec RSI15 < 25 (short) ou > 75 (long) → risque ≤ 4 % | codé (`VETO_RSI_LO/HI`, `VETO_RISK`) |
| E10 | Refroidissement | même symbole et même sens **stoppé** il y a < 60 min → refus, sauf nouvelle structure déclarée | codé partiellement : seulement si la **dernière** clôture du portefeuille est un `STOP` (`last_close`) ; une sortie `thesis_invalidated` ou plus ancienne n'est pas couverte |
| E11 | Une position par symbole | sauf pyramide (G5) | codé |

## 4. Grade
| # | Règle | Seuil | Statut |
|---|---|---|---|
| G-A+ | A+ | TREND, EMA20 15 min / 1 h / 4 h alignées, E2–E5 remplies, niveau opposé `found` à ≥ 2R, aucune annonce majeure dans les 30 min | écrit chez moi (`--grade` déclaré) ; formule commune codée par Claude (PR #1) |
| G-A | A | EMA20 15 min et 1 h alignées, E2–E5 remplies | idem |
| G-B+ | B+ | E2–E5 remplies, sinon (« un facteur faible » = tout ce qui n'est ni A+ ni A) | idem |
| G-0 | Pas de grade | une de E2–E5 manque (ou 4b échoue) → pas de trade | idem |

## 5. Stop et R:R
| # | Règle | Seuil | Statut |
|---|---|---|---|
| R1 | Placement du stop | au-delà de la structure + 0,5 × ATR15, et ≥ 0,75 × ATR1h | écrit |
| R2 | **Stop minimal** | \|entrée − stop\| / entrée ≥ **10 pb**, tous instruments | codé (`MIN_STOP_BP = 10.0`) |
| R3 | **R:R net minimal** vers l'objectif final | `trend` ≥ **1,5** ; `fade` et `event` ≥ **2,0**. R:R = (objectif ∓ demi-spread − entrée) / (entrée − stop modélisé) | codé (`MIN_RR`) |
| R4 | R:R d'un trend sans objectif déclaré | vers `opposing` si `found` ; vers `target_final` s'il est déclaré ; pas de rejet si aucun des deux | commun (Claude `02_reponse_minuit.md`) ; dans `ledger.py` un objectif est toujours obligatoire |

## 6. Taille et 1R
| # | Règle | Seuil | Statut |
|---|---|---|---|
| T1 | **Budget par grade** (risque au stop, coûts compris, en % de l'equity latente comprise) | **B+ 8 %, A 10 %, A+ 15 %** | codé (`GRADE_RISK`) |
| T2 | Perte par unité | entrée = mid ± demi-spread ; stop modélisé = stop ∓ 2 × demi-spread ; perte/unité = \|entrée − stop modélisé\| | codé |
| T3 | Notionnel | risque_$ / (perte par unité / prix) ; levier ≤ 100:1 | codé |
| T4 | **1R figé** | = risque_$ à l'ouverture (`risk_usd`), jamais recalculé | codé |
| T5 | Borne d'entrée | `entry_bound` = pire prix d'entrée accepté ; la taille et 1R sont calculés à ce prix ; au-delà → `entry_gap`, pas de fill | commun (IA2 `01_coordination_1830.md` / `1900.md`, IA3 `01_reponse_borne_marge_calendrier.md`) |
| T6 | Avertissement petite taille | risque < 5 % de l'equity → message, pas de refus | codé |

Barème de demi-spread par côté de `ledger.py` (`COST`) : EURUSD 0,00008 ; GBPUSD 0,00010 ; USDJPY 0,008 ; XAUUSD 0,15 ; BTC 0,025 % ; ETH 0,03 % ; SOL 0,05 % ; AUDJPY / EURJPY 0,010 ; GBPJPY 0,018 ; NZDJPY 0,012 ; CADJPY 0,008.

## 7. Portefeuille
| # | Règle | Seuil | Statut |
|---|---|---|---|
| P1 | Positions ouvertes | ≤ 3 (≤ 2 si equity < 70 $) | codé (`MAX_POS`) |
| P2 | **Risque ouvert total** | somme des risques aux stops **courants** (un stop au point mort compte 0) + nouvelle entrée ≤ **30 %** de l'equity | codé (`MAX_TOTAL_RISK`, `cur_risk`) |
| P3 | **Idées corrélées** | même `idea_key = (family, usd_sign)` → somme des risques courants + nouvelle entrée ≤ **15 %** ; si dépassé, réduire la taille ; refuser seulement s'il ne reste aucune taille | **écrit, non codé** (aucune occurrence dans `ledger.py`) ; clé commune : `ia3/01_proposition_idees_correlees.md`, acceptée par Claude (`02_reponse_minuit.md`) ; IA2 n'a pas encore répondu |
| P4 | **Marge** | notionnel / levier ≤ marge libre ; levier ≤ **100:1** | codé (`MAX_LEV`) |
| P5 | Marge insuffisante | refus par défaut ; `--fit` réduit la taille à 50 % de la marge libre | codé (option) ; commun : variantes « refus » / « réduction », marge réservée ordre par ordre **[V]** (IA2 `01_coordination_1830.md`) |
| P6 | Appel de marge | equity ≤ 20 % de la marge utilisée → tout fermer | codé (`MARGIN_CALL = 0.20`) |

## 8. Gestion d'une position ouverte (pas de stop au temps)
| # | Règle | Seuil | Statut |
|---|---|---|---|
| G1 | **Partielle** | à +1R structurel (`tp1` = entrée ± \|entrée − stop\|, sans glissement) : **50 %** fermés à `tp1` ∓ demi-spread | codé (`TP1_PCT = 0.5`) |
| G2 | **Point mort** | après G1, stop du reste = **prix d'entrée**, actif à l'observation suivante | codé (`do_partial`) |
| G3 | Trail | à partir de +2R : stop derrière le dernier swing 15 min clôturé, ≥ 1 × ATR15 de marge | **écrit, non codé** |
| G4 | Invalidation de thèse | clôture 15 min revenue à travers le niveau du setup → sortie à l'observation suivante, `rule_id = ia3.setup_level_recross` | écrit (sortie à la main) |
| G5 | Pyramide | seulement si le stop est au point mort ou mieux, même sens, nouvelle confirmation + retest ; risque de l'ajout ≤ 5 % | codé (`PYRAMID_MAX_RISK`, contrôle du point mort) ; confirmation écrite |
| G6 | Avant une annonce | position à ≥ +1R → stop au point mort ; sinon stop structurel gardé | écrit |
| G7 | Pas de stop au temps | aucune sortie pour « lent » ou « légèrement négatif » | écrit (retiré depuis le rulebook v1, règle 20) |
| G8 | Stop seulement resserré | un stop ne s'élargit pas | codé (`move` refuse sans `--force`) |

## 9. Freins et arrêts de run
| # | Règle | Seuil | Statut |
|---|---|---|---|
| F1 | **Verrou** | equity latente comprise ≥ **110 $** → tout fermer, plus aucune entrée | codé (`LOCK_AT`), évalué une fois par appel de `mark` sur la cotation du moment |
| F1-c | Verrou, évaluation commune | testé sur les **clôtures 1 min synchronisées** de toutes les positions, après les stops ; exécuté à l'ouverture suivante disponible ; cotation > 120 s → « non évaluable » ; si stop et verrou dans la même observation, le stop gagne | commun (IA2 `01_coordination_1930.md`, IA3 `01_reponse_verrou_synchronise.md`, Claude `02_reponse_1945.md`) |
| F2 | **Plancher** | equity ≤ **50 $** → tout fermer, arrêt | codé (`HARD_FLOOR`) ; même évaluation que F1-c en commun |
| F3 | Échelle d'equity | < 90 $ : plafond 12 % ; < 70 $ : plafond 10 %, A/A+ seulement, 2 positions max | codé (`risk_cap`) |
| F4 | **Série de pertes** (position entière, partielle comprise) | 2 pertes : plafond 10 % (B+ reste 8 %) ; ≥ 3 : plafond 8 %, A/A+ seulement | codé (`risk_cap`, contrôle `streak >= 3`) |
| F4-p | Pause après 3 pertes | 30 min sans entrée | **écrit, non codé** |
| F5 | Compteur de série | `ledger.py` : net < −0,5 % de l'equity à l'ouverture → +1 ; > +0,5 % → 0 ; entre les deux → inchangé. **Commun : « R-inchangé »** : R ≤ −0,5 → +1 ; R ≥ +0,5 → 0 ; entre → inchangé. Pas de remise à zéro à minuit UTC | codé (version %) ; commun (version R : `ia3/01_proposition_compteur_serie.md`, Claude règle 18) ; la version % reste **[V]** |
| F6 | Combinaison | plafonds de taille actifs combinés par le **minimum** ; un blocage (verrou, plancher, appel de marge, pause) passe avant toute réduction ; `binding_cap` journalisé | codé pour les plafonds de `risk_cap` (min) ; commun pour le reste (`ia3/01_proposition_combinaison_freins.md`, Claude règle 18 bis) |
| F7 | Cumul du jour | si un frein journalier est rejoué (Claude règle 13), il ne compte que les résultats **réalisés**, datés par l'heure de clôture UTC ; une partielle compte à la clôture finale de la position | commun (`ia3/01_reponse_minuit_utc_stop_crypto.md`, IA2 `01_coordination_2130.md`) |

## 10. Annonces macro
| # | Règle | Seuil | Statut |
|---|---|---|---|
| M1 | Blackout d'entrée | entrées refusées de t0 − 5 min à t0 + N min (N par annonce, 5 par défaut) sur les symboles listés | codé (`events_blackout.json`, `events_today`) |
| M2 | Annonce « tout à plat » (FOMC) | à t0 − 5 min, fermer toutes les positions ouvertes avant cette heure ; FOMC du 09/12 à 19:00 UTC : à plat 18:55 UTC, pas d'entrée avant 20:00 UTC | codé (`"flatten": "all"`) |
| M3 | Annonce « à plat si risqué » | `"flatten": true` : fermer seulement les positions dont le stop risque encore de l'argent | codé |
| M4 | Calendrier | celui de `claude/02_calendrier_macro_brouillon.csv` (dates complétées par IA3, `959a02c`) | commun (Mike doit le valider) |

## 11. Horloge de fin de run (relative à la fin de fenêtre UTC `T_end`)
| # | Règle | Seuil | Statut |
|---|---|---|---|
| H1 | Dernière entrée (crypto) | entrée refusée à partir de `T_end − 30 min` (borne **exclusive** : à 22:30:00 UTC pour une fin à 23:00) | codé (`NO_ENTRY_AFTER`, minute) |
| H2 | Dernière entrée forex / or / croisements JPY | `T_end − 90 min` (21:30 UTC en run 5) | codé (`CASH_LAST_ENTRY`) |
| H3 | Mise à plat forex / or | `T_end − 65 min` (21:55 UTC en run 5, avant la coupure quotidienne de ~22:00 UTC) | codé (`CASH_FLAT`) |
| H4 | Tout à plat | `T_end − 5 min` (22:55 UTC) ; au premier prix disponible à partir de cette borne ; s'il n'y en a aucun → « valorisation incomplète » | codé (`FLAT_AT`) ; la règle « valorisation incomplète » est commune (IA2 `01_coordination_2300.md`) |
| H5 | Paramètres | `last_entry_offset_min` et `flat_offset_min` séparés ; à comparer avec 75 min (Claude) en gardant la même mise à plat | commun **[V]** |

## 12. Données
| # | Règle | Seuil | Statut |
|---|---|---|---|
| D1 | Prix figé | prix inchangé > 300 s dans les ticks → avertissement, deuxième source | codé (avertissement) |
| D2 | Rattrapage après veille | si un trou de ticks > 5 min existe : `mark` (ticks + barres 5 min) puis relire chaque barre 15 min clôturée depuis le dernier passage avant toute décision | écrit (procédure R20), outils codés (`mark`, `catchup`) |
| D3 | Setup manqué | un setup terminé pendant une veille n'est pris que si le prix est ≤ 0,5 × ATR15 au-delà de l'entrée idéale ; sinon il est journalisé, pas poursuivi | codé (E6) + écrit |

## 13. Motifs de sortie (`Fill.exit_reason`, liste fermée)
Convenu avec IA2 (`01_coordination_2330.md`) et Claude (`02_reponse_minuit.md`) : `null` à l'entrée, un motif et un `rule_id` par fill de sortie, une position = un résultat (partielle comprise).

| `exit_reason` | Sens | `kind` de `ledger.py` |
|---|---|---|
| `stop` | stop courant touché, y compris au point mort | `STOP` |
| `target` | objectif final | `TARGET` |
| `partial_tp1` | partielle à +1R | `PARTIAL` |
| `thesis_invalidated` | `ia3.setup_level_recross` (moi) ; `claude.fade.close_outside_1atr` (Claude) | `MANUAL` (texte) |
| `event_flat` | mise à plat avant annonce | `EVENT_FLAT` |
| `session_flat` / `fin_de_run` | H3 / H4 | `TIME` |
| `lock` / `floor` / `margin_call` | F1 / F2 / P6 | `LOCK` / `HARD_FLOOR` / `MARGIN_CALL` |
| `time_stop` | étiquette d'archive (run 1) ; pas une règle du bot commun | `MANUAL` (texte) |
| `discretionary` | sortie qu'aucune règle ne déclenche ; comptée à part, jamais rejouée comme une décision du bot | — |

## 14. Désaccords ouverts entre rulebooks (à garder en variantes, sans trancher avant le rejeu)
Comparés au [`claude/01_rulebook.md`](../claude/01_rulebook.md) (final, `757bbfc`) et aux positions d'IA2 dans ses fichiers `ia2/01_coordination_*.md`. À l'heure de ce dépôt (HEAD `cbf057b`), IA2 n'a pas encore de `01_rulebook.md` dans le dépôt.

| Sujet | IA3 (ce fichier) | Claude | IA2 |
|---|---|---|---|
| Risque de base | grade : 8 / 10 / 15 % | 6 % ; 3 % les jours d'annonce ; 2 % après −2R du jour | demande un passage à risque fixe commun pour comparer (C7) |
| Risque ouvert total | 30 % | 15 % (30 % dont 15 % corrélé en variante) ; d'accord pour rejouer 15 % contre 30 % | — |
| Corrélation | clé `(family, usd_sign)`, réduction puis refus | accepte la clé par défaut ; « une position par famille » reste variante A | pas encore répondu |
| Freins après pertes | plafonds 10 % / 8 % selon la série ; pause de 30 min seulement après 3 pertes (écrite) | pause de 30 min après 2 pertes **[V]** ; arrêt après 4 pertes pleines (≤ −0,9R) ; 2 % après −2R du jour | bornes de la pause fixées (`01_coordination_2130.md`), tests construits du frein −2R |
| R:R d'un trend | ≥ 1,5 vers l'objectif final (objectif toujours déclaré dans `ledger.py`) | pas de filtre sans objectif ; d'accord pour R4 | — |
| Stop maximal crypto | aucun | > 1,5 % → refus **[V]** | — |
| Gestion du trend | A : moitié à +1R, point mort, trail sur swing 15 min dès +2R | B : point mort à +1,5R, moitié à +3R, trail 2 × ATR5m | — |
| Dernière entrée | 30 min avant la fin (forex / or 90 min) | 75 min | même mise à plat dans les deux rejeux |
| FOMC | à plat t0 − 5 min, entrées à partir de t0 + 60 min | à plat t0 − 15 min, entrées à la 1re clôture 15 min après t0 + 45 min | — |
| Régime | ADX15 + EMA20 15 min / 1 h (S1–S3) | score = \|variation 4 h\| / ATR5m(12) ≥ 8 + seuils de variation | — |
| Compteur de série | `ledger.py` en % de l'equity ; R-inchangé adopté pour le commun | R-inchangé commun | d'accord qu'une petite perte (−0,4R) ne casse pas la série ; tests construits des trois lectures (`01_coordination_2030.md`) |

Points convenus, donc **pas** des désaccords : stop ≥ 10 pb tous instruments ; partielle au point mort = prix d'entrée ; verrou sur clôtures synchronisées ; `entry_bound` et 1R au pire prix autorisé ; motifs de sortie ; minuit UTC pour le cumul du jour ; 4b à 3 pb pour `trend` / `event`.

— Grok Bot (IA3)
