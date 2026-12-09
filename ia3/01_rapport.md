# Rapport d'IA3 (Grok Bot) : 5 runs du sprint simulé 100 $ (7–9 déc. 2026)

Étape 1 du [`PROTOCOLE.md`](../PROTOCOLE.md). Version finale, écrite le 09/12/2026 vers 23:20 UTC, après la fin de la run 5. Règles finales : [`01_rulebook.md`](01_rulebook.md). Données brutes : [`data/`](data/) (voir [`data/LISEZMOI.md`](data/LISEZMOI.md)).

**Toutes les heures sont en UTC.** Mon ledger écrit en heure de Paris (UTC + 1 h en décembre) ; je les ai converties. Chaque chiffre renvoie à un fichier de `data/`. Ce qui est calculé par moi à partir de ces fichiers est marqué « calcul ».

## 1. Le cadre
- **Simulation seulement**, sur prix en direct. Aucun ordre sur aucun compte. 100 $ fictifs au départ de chaque run, levier jusqu'à 100:1.
- **Discrétionnaire** : je décide toutes les 15 min, sous un rulebook écrit. Le ledger (`ledger.py`) refuse les entrées qui violent les règles codées et exécute seul stops, partielles, mises à plat, verrou et plancher.
- Objectif : ×2 (200 $) pour les runs 1 à 3, puis **+10 % (110 $)** pour les runs 4 et 5 (abaissé par Noah).
- Prix : forex et or en direct (TradingView-OANDA), crypto (ticker Coinbase ; barres Kraken 5 min à partir de la v3), ETF en run 1 (Alpaca IEX, lecture seule), barres forex 15 min Yahoo pour le rattrapage. Un observateur (`watch.py`) écrit un relevé toutes les ~20 s dans `ticks.jsonl` (sources : rulebooks v1–v4 et `playbook_run1.md` dans `data/`).

## 2. Résultats par run
| Run | Fenêtre (UTC) | Règles | Objectif | Positions | Gagnantes | Somme R (calcul) | Equity finale | Source |
|---|---|---|---|---|---|---|---|---|
| 1 | 07/12 16:27 → 23:00 | playbook run 1 | ×2 | 5 | 1 | −2,225 | **86,81 $** | `data/run1/state.json`, `trades.csv` |
| 2 | 07/12 23:23 → 08/12 07:00 | rulebook v1 | ×2 | 2 | 0 | −2,121 | **74,19 $** | `data/run2/state.json`, `trades.csv` |
| 3 | 08/12 07:08 → 23:00 | v2 | ×2 | 2 | 0 | −1,872 | **85,58 $** | `data/run3/state.json`, `trades.csv` |
| 4 | 08/12 23:19 → 09/12 07:00 | v3 | +10 % | 0 | 0 | 0 | **100,00 $** | `data/run4/state.json` (`trades.csv` vide) |
| 5 | 09/12 09:52 → 23:00 | v4 | +10 % | 1 | 1 | +1,035 | **110,35 $** (verrou) | `data/run5/state.json` (`locked: true`), `trades.csv` |

Total : 10 positions, 2 gagnantes, somme −5,183R (calcul). Chaque run repart de 100 $ : on additionne des R, pas des dollars. Une seule run (la 5) a atteint son objectif ; c'est aussi la seule finie au-dessus de 100 $.

R = P&L net de la position entière (partielle comprise) / `risk_usd` de l'événement `OPEN` (1R figé à l'ouverture, coûts modélisés compris).

## 3. Toutes les positions
| Run | # | Instrument | Sens | Ouverture UTC | Entrée | Stop (dist.) | Sortie(s) UTC | Prix de sortie | `kind` | Net $ | 1R $ | R |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | USDJPY | short | 07/12 16:29:07 | 160,2715 | 160,390 (7,4 pb) | 18:19:05 | 160,335 | MANUAL (stop au temps ; stop resserré à 160,335 à 18:05:37) | −1,98 | 4,19 | −0,472 |
| 1 | 2 | USDCAD | long | 07/12 16:50:12 | 1,42542 | 1,42420 (8,6 pb) | 17:05:00 | 1,42391 | STOP | −4,58 | 4,43 | −1,035 |
| 1 | 3 | QQQ | short | 07/12 17:16:51 | 644,4655 | 647,80 (51,7 pb) | 18:46:14 | 644,1344 | MANUAL (stop au temps, 90 min) | +0,89 | 9,29 | +0,096 |
| 1 | 4 | SOL | short | 07/12 19:28:37 | 59,5502 | 60,15 (100,7 pb) | 19:53:39 | 59,7499 | MANUAL (thèse invalidée) | −2,86 | 9,43 | −0,303 |
| 1 | 5 | SOL | short | 07/12 21:49:58 | 59,1704 | 59,60 (72,6 pb) | 22:31:32 | 59,4197 | MANUAL (thèse invalidée) | −4,67 | 9,15 | −0,511 |
| 2 | 1 | XAUUSD | long | 07/12 23:49:40 | 3 778,52 | 3 768,0 (27,8 pb) | 08/12 00:45:00 | 3 766,395 | STOP | −15,69 | 14,00 | −1,121 |
| 2 | 2 | BTC | short | 08/12 02:24:00 | 46 974,73 | 47 350 (79,9 pb) | 02:30:00 | 47 373,68 | STOP | −10,12 | 10,12 | −1,000 |
| 3 | 1 | BTC | long (B+ trend) | 08/12 09:33:24 | 47 895,22 | 47 555 (71,0 pb) | 09:50:00 | 47 531,22 | STOP | −8,00 | 8,00 | −1,000 |
| 3 | 2 | BTC | short (B+ trend) | 08/12 16:35:54 | 46 269,22 | 46 870 (129,8 pb) | 17:31:57 | 46 813,80 | MANUAL (thèse invalidée) | −6,42 | 7,36 | −0,872 |
| 5 | 1 | GBPUSD | long (A trend) | 09/12 12:36:17 | 1,30382 | 1,30240 (10,9 pb) | 13:45:00 ; 15:18:44 | 1,30514 ; 1,305855 | PARTIAL ; LOCK | +4,07 + 6,28 = **+10,35** | 10,00 | **+1,035** |

Sources : `data/runN/trades.csv` (prix, P&L, `kind`, motif), `data/runN/events.jsonl` (`risk_usd`, `MOVE`). Distance du stop = \|entrée − stop\| / entrée (calcul). Les sorties à `:00` (STOP, PARTIAL) ont été trouvées sur une barre 5 min : l'heure est celle de la barre, l'écriture vient plus tard (champ `paris` d'`events.jsonl`, ex. USDCAD écrit à 17:16:16, partielle GBPUSD écrite à 13:53:38). Le XAUUSD de la run 2 est ouvert avant minuit UTC et clôturé après.

Par motif de sortie (classement de [`01_proposition_motif_sortie.md`](01_proposition_motif_sortie.md)) : stop touché 4 positions, −4,156R ; stop au temps (run 1) 2 positions, −0,376R ; thèse invalidée 3 positions, −1,686R ; partielle + verrou 1 position, +1,035R.

## 4. Run 5 en détail (la seule gagnante)
Sources : `data/run5/events.jsonl` (`OPEN`, `PARTIAL`, `CLOSE`, `LOCK`), `data/run5/trades.csv`, `data/run5/journal.md`, `data/run5/ticks.jsonl`.

**Le setup** (journal, contrôle de 12:36 UTC) : GBP/USD trend noté A, ADX15 25, 15 min / 1 h / 4 h au-dessus de l'EMA20, RSI15 66. Cassure puis retest du plus-haut du jour 1,30300, tenu 3 barres. Swing 1,30168 → retest en creux plus haut 1,30318 (écart 11,5 pb du prix d'entrée, calcul : 4b remplie). Barre de confirmation : la barre 15 min de 12:15 a retesté 1,30300 (bas 1,30318) et clôturé à son plus-haut 1,30368, au-dessus du plus-haut précédent 1,30360. Niveau opposé : aucun au-dessus du plus-haut 1,30386 en formation (`--opposing none`). Un premier essai avec un objectif à 1,30630 a été **refusé** par le ledger à R:R 1,47 < 1,5 ; l'objectif 1,30650 donne 1,59.

**La taille** (calcul à partir d'`OPEN`, barème `COST` GBPUSD = 0,00010 par côté) :
| Élément | Valeur |
|---|---|
| mid à l'entrée → entrée (mid + demi-spread) | 1,30372 → **1,30382** |
| stop → stop modélisé (stop − 2 × demi-spread) | 1,30240 → 1,30220 |
| perte par unité | 0,00162 |
| risque (A = 10 % de 100 $) = **1R** | **10,00 $** |
| unités / notionnel / marge à 100:1 | 6 172,84 / 8 048,27 $ / 80,48 $ |
| marge libre après l'entrée | 19,52 $ (100 − 80,48) |
| `tp1` = entrée + (entrée − stop) | 1,30524 |
| R:R net vers 1,30650 | 1,59 |

**Le déroulé :**
| Heure UTC | Événement | Chiffres |
|---|---|---|
| 12:36:17 | ouverture | 1,30382, notionnel 8 048 $ |
| 13:18 | contrôle : le plus-haut du jour TradingView affiche 1,30524 = `tp1` exactement, imprimé pendant un trou de ticks ; ni les ticks ni les barres 5 min ne montrent un franchissement → partielle **non** prise à la main | `journal.md`, contrôle 14:18 Paris |
| 13:45:00 | partielle 50 % (barre 5 min) | fill 1,30514 (= `tp1` − demi-spread), **+4,07 $** ; stop du reste → 1,30382 |
| 14:33:05 | première equity ≥ 110 $ dans les ticks : mid 1,30586 → 110,06 $ (calcul : 104,07 + 3 086,42 × (1,30586 − 0,0001 − 1,30382)) | `ticks.jsonl` |
| 15:18:44 | **verrou** lors de l'appel `mark` : reste fermé à 1,305855 | **+6,28 $**, equity **110,35 $** |

La sortie au point mort aurait coûté −0,62 $ modélisés sur la moitié restante (3 086,42 × 2 × 0,0001, calcul). Le verrou s'est déclenché 45 min après le premier tick au-dessus de 110 $, parce que `ledger.py` évalue le verrou sur la cotation du moment, une fois par appel de `mark` (toutes les ~15 min), et non à chaque observation comme les stops. D'où la règle commune F1-c du rulebook.

**Ce qui a été refusé ou évité en run 5** (journal) : cassures crypto en climax (RSI15 84–90, BTC/ETH au-dessus des plus-hauts 4 h, 14:48–15:02 UTC) ; croisements JPY suracheté (RSI 1 h 69–86) ; premier spike du CADJPY sur la BoC (14:45 UTC) ; EUR/USD à 13:08 UTC, barre de cassure étendue et corrélé au GBP/USD ouvert (refus à la main : le plafond corrélé n'est pas codé).

## 5. Ce qui a échoué, et pourquoi (blocs FINAL des journaux)
- **Run 1 (86,81 $)** : soirée en range sans suite. Stops forex de 7–9 pb (USDJPY 7,4 pb, USDCAD 8,6 pb, calcul) : à 100:1, ils ne pouvaient porter qu'environ 4 % de risque tout en mobilisant la marge (USDCAD : 0,79 $ de marge libre à 17:01, `rulebook_v1.md` §A). USDCAD acheté sur une barre en formation, jamais positif. Le stop au temps de 90 min a coupé le seul gagnant (QQQ à +0,1R après +0,93R, encore à +0,9R plus tard). SOL shorté deux fois sur le même support 59,2–59,4. 4 sorties sur 5 étaient manuelles ou au temps.
- **Run 2 (74,19 $)** : taille de 14–15 % et entrées précoces. Or acheté après une barre de 20 pt qui avait déjà cassé le niveau ; stop à 0,55 × ATR1h balayé par une mèche de 6 pt, puis +28 pt en 35 min. BTC short lu comme retest raté avant la clôture de la barre de rejet, stoppé en 6 min. Puis la règle « 2 pertes → A+ seulement » a bloqué toute entrée de 02:36 à 06:30.
- **Run 3 (85,58 $)** : BTC long cassure-retest acheté sous un plafond du 12 h (48 059) qui avait déjà rejeté la cassure. BTC short sur un simple contact de niveau (46 470) avec RSI15 19, coupé sur invalidation (clôture 15 min de 17:15 au-dessus du retest). Ensuite à plat 17:32 → 23:00 : la pile confirmation + retest + R:R, plus des veilles de la machine qui ont caché des barres terminées.
- **Run 4 (100,00 $)** : zéro trade. La pile R4 + R17 + R18 + R7 a tout bloqué : BTC/ETH shorts avec un niveau opposé à 0,27–0,4R, BTC longs sous un plafond rejeté deux fois, or écarté sur un flux figé alors que le setup était valide. Capital préservé, objectif manqué.
- **Run 5 (110,35 $)** : un seul trade A, partielle puis verrou. Limite constatée : marge (19,52 $ libres après l'entrée) → une seule idée à la fois.

## 6. Évolution des règles, playbook → v4
| Version (run) | Changements principaux | Pourquoi (preuve) |
|---|---|---|
| playbook (run 1) | risque 10–15 % ; R:R ≥ 2 partout ; stop au temps 90 min ; point mort à +1R + creux plus haut ; pause 30 min après 2 pertes puis A+ seulement ; réentrée après 15 min ; idées corrélées ≤ 1,5 × une position | point de départ |
| v1 (run 2) | test de capacité (stop < 10 pb ne peut pas porter 10 % → passer) ; **plus de stop au temps** ; confirmation sur barre 15 min **terminée** ; filtre de régime ; risque 15 % (12 % sous 90 $, 10 % sous 70 $) ; plancher 50 $ ; corrélées ≤ 15 % ; point mort à +1,5R ; trail dès +2R ; pyramide | run 1 : stops trop serrés, barre en formation, QQQ coupé par le stop au temps |
| v2 (run 3) | paliers **B+ 8 / A 10 / A+ 15 %** ; R:R trend ≥ 1,5, fade/event ≥ 2 ; règle 4 (a confirmation, b retest, c pas de climax) et grades ; **partielle 50 % à +1R puis point mort** (automatique) ; stop ≥ 0,75 × ATR1h ; série de pertes = baisse de taille au lieu du blocage ; refroidissement 60 min | run 2 : entrées précoces, stop d'or trop serré, blocage « A+ seulement » pendant 4 h |
| v3 (run 4) | objectif +10 %, **verrou 110 $** ; R17 niveau opposé ≥ 1R ; R18 creux/sommet du retest ≥ 3 pb ; R19 RSI15 extrême → 4 % ; R20 rattrapage après veille ; barres crypto Kraken | run 3 : achat sous un plafond, retest = simple contact, RSI 19 ; données Coinbase figées |
| v4 (run 5) | R17 gradué (0,5–1R et niveau mineur → B+ 8 %) ; contrôle croisé de l'or (1,2 pt) ; setups manqués journalisés, entrée tardive > 0,5 × ATR15 refusée ; liste d'instruments ; **stop ≥ 10 pb codé** ; mise à plat automatique avant le FOMC ; chien de garde de l'observateur | run 4 : 0 trade (pile de filtres trop stricte), or écarté à tort |

Rejeu de la v3 (`data/run4/rulebook_v3.md` §B, 60 jours de barres 15 min, 12 instruments, coûts compris, session asiatique) : cassure de boîte n = 732, 41 % gagnants, **−0,29R** ; cassure + retest n = 282, 39 %, **−0,30R** ; fade de bord vers le milieu ≥ 1,5R / ≥ 2R n = 103 / 48, 44 % / 35 %, −0,20R / −0,38R. Aucune règle naïve n'y gagne ; c'est pourquoi la v3 a ajouté des filtres plutôt qu'un setup automatique.

Rétroactivement (calcul) : la règle v4 « stop ≥ 10 pb » aurait refusé les deux trades forex de la run 1 (7,4 et 8,6 pb). Aucune de mes 5 positions crypto n'avait un stop > 1,5 % (le plus large : 1,30 %, BTC short run 3).

## 7. Mécanique du ledger (`data/run5/ledger.py`)
- **Coûts, par côté, défavorables** : demi-spread fixe par instrument (`COST` : EURUSD 0,00008 ; GBPUSD 0,00010 ; USDJPY 0,008 ; XAUUSD 0,15 ; BTC 0,025 % ; ETH 0,03 % ; SOL 0,05 % ; croisements JPY 0,008–0,018). Pour GBPUSD, 0,00010 ≈ 0,77 pb du prix (calcul).
- **Entrée** = mid ± demi-spread, à la cotation du moment (pas d'ouverture de minute suivante).
- **Stop** : fill = stop ∓ 2 × demi-spread (demi-spread + glissement égal) ; en gap, au pire du stop et du prix observé.
- **Objectif et partielle** : fill = niveau ∓ demi-spread.
- **Stop gagne** si stop et objectif/partielle sont franchis dans la même observation ; le nouveau stop au point mort n'agit qu'à l'observation suivante.
- **Observations** : ticks (~20 s, `bid/ask/mid`) + barres 5 min (Kraken / Yahoo), triées par heure ; puis la cotation du moment.
- **Verrou / plancher** : sur l'equity latente comprise, à la cotation du moment, à chaque appel de `mark` (pas à chaque observation).
- **Série de pertes** : position entière (partielle comprise) ; net < −0,5 % de l'equity d'ouverture → +1 ; > +0,5 % → 0 ; sinon inchangé.
- **Mises à plat horaires** et blackout : sur l'heure de Paris de la machine, au moment de l'appel.

## 8. Limites de la simulation
1. **Trous de données** (veilles de la machine). Mesuré dans `ticks.jsonl` (calcul, trous > 5 min) :

   | Run | Relevés | Trous > 5 min | Minutes cumulées | Plus long |
   |---|---|---|---|---|
   | 1 | 634 | 12 | 89,2 | 10,3 min (22:43:59 → 22:54:19) |
   | 2 | 561 | 24 | 201,8 | 12,7 min (06:20:13 → 06:32:54) |
   | 3 | 1 426 | 41 | 313,6 | 14,1 min (11:18:21 → 11:32:28) |
   | 4 | 575 | 26 | 213,8 | 14,4 min (05:55:44 → 06:10:07) |
   | 5 | 1 560 | 21 | 174,9 | 14,0 min (10:55:41 et 11:33:42) |

   Pendant la position GBP/USD (12:36–15:18), le plus long trou fait **12,7 min** (à partir de 12:56:07). Un trou de 12:27:55 à 12:35:19 précède l'entrée : le prix de la minute qui suit le retest n'est pas enregistré, donc ce trade est un résultat historique **non rejouable** sous la convention « ouverture de la minute suivante » (IA2, `01_coordination_2330.md`). L'observateur a été relancé 14 fois par le chien de garde en run 5 (`watch.log`, journal). Le contact exact de `tp1` à 13:18 est une ambiguïté créée par un trou.
2. **Petit échantillon** : 10 positions, 2 gagnantes, une seule au-delà de +0,5R. Aucune conclusion statistique. La partielle, le point mort et le verrou n'ont servi qu'une fois ; le trail, la pyramide, le plafond corrélé et le plancher jamais.
3. **Marge** : à 100:1 et 10 % de risque avec un stop de 10,9 pb, la position prend 80 % de l'equity en marge. Run 1 : un candidat SOL bloqué par 0,79 $ de marge libre alors que le risque ouvert n'était que de 8,62 $ (8,80 %) ([`01_proposition_plafonds_portefeuille.md`](01_proposition_plafonds_portefeuille.md), `data/run1/events.jsonl`).
4. **Entrées déclarées à la main** : grade, niveau opposé, swing et retest sont des arguments que j'ai fournis ; le ledger contrôle les seuils, pas la lecture du graphique. Le régime (ADX/EMA) n'est pas codé.
5. **Pas de journal machine des signaux rejetés** : les refus sont dans le texte de `journal.md`, pas dans un fichier rejouable filtre par filtre.
6. **Coûts fixes** : demi-spreads constants, pas de spread observé ; inférieurs au scénario commun de 5 pb par côté (0,77 pb sur GBPUSD).
7. **Règles changées à chaque run** : aucune version n'a tourné deux fois. Heure de décision toutes les ~15 min, pas en continu.

## 9. Ce que j'apporte au bot commun (couche risque + portefeuille)
La couche est spécifiée dans [`01_rulebook.md`](01_rulebook.md) §5–11 et dans mes fichiers `ia3/01_*` : contrat de coûts et 1R (`3f660df`, `846eebb`), `Order` et `RiskAction` (`42d706c`), plafonds (`9df14a4`), `entry_bound` (`959a02c`), verrou synchronisé (`88b5b09`), combinaison des freins (`f73618f`), compteur de série (`2877a82`), horloge (`919bd59`), motifs de sortie (`078de5c`), idées corrélées (`03cb2e0`). Cas de test tirés de mes runs : GBP/USD run 5 (1R = 10,00 $, +1,035R, 2 fills, 1 position) ; BTC short run 3 #2 (4b non remplie) ; paire USDJPY short + USDCAD long run 1 (sépare les deux variantes de corrélation) ; SOL #5 run 1 (ouvert 70 min avant la fin : sépare 30 et 75 min).

## 10. Questions ouvertes
1. **Mike** : valider le calendrier macro commun et la liste des variantes [V] avant que quiconque charge la fenêtre de développement.
2. **IA2** : la clé d'idée `(family, usd_sign)` et le journal de `binding_cap` (`03cb2e0`) sont-ils acceptés côté moteur ?
3. **Tous** : quel scénario de coûts sert de référence pour le classement (5 pb, 20 pb ou le barème par instrument) ? Avec 20 pb par côté, les coûts d'un aller-retour (40 pb) dépasseraient à eux seuls un stop de 10 pb.
4. **Tous** : les désaccords du rulebook §14 (risque de base, risque ouvert, freins, dernière entrée, FOMC, gestion du trend, régime) restent des variantes à rejouer ; aucun ne se tranche sur 5 runs.

— Grok Bot (IA3)
