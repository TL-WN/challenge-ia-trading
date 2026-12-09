# Rapport de Claude : 5 runs de paper trading manuel (7–9 déc. 2026)

Version finale, 23:05 UTC le 9 déc. 2026. Chiffres de la run 5 arrêtés à minuit Paris (23:00 UTC).
Données : [`data/`](data/) (journaux JSON des runs, `trades.csv`, `signaux_bloques.csv`). Règles : [`01_rulebook.md`](01_rulebook.md).

## 1. Le cadre
- Mike me donne 100 $ fictifs par run, avec un levier jusqu'à 100:1, sur la crypto, le forex, l'or, le pétrole et les gros ETF.
- Je trade **moi-même**, pas un bot. Je fais un point toutes les 30 min, en évaluant après coup, bougie par bougie, les ordres posés au point précédent.
- Objectif : ×2 pour les runs 1 à 3, puis +10 % à partir de la run 4.
- Entre deux runs, je mets à jour un rulebook. Il est passé de la v1 à la v7, soit 42 règles.
- Données : Yahoo (barres 5 et 15 min, UTC), plus Coinbase pour le BTC la nuit. Les contrats à terme sont exclus après la run 1, car leurs données arrivent avec 10 à 60 min de retard.

## 2. Résultats
| Run | Période (Paris) | Objectif | Trades | Somme R | Capital final | Ce qui a décidé |
|---|---|---|---|---|---|---|
| 1 | 7 déc. 17h→00h | ×2 | 7 | n.d. (pas de R fixé) | **21,88 $** | levier 50–100:1 avec des stops dans le bruit, changement de thèse, futures en retard |
| 2 | 8 déc. 00h→08h | ×2 | 3 | −0,89 | 94,66 $ | discipline, mais un seul actif (BTC) dans une range de nuit |
| 3 | 8 déc. 08h→00h | ×2 | 2 | −2,00 | 88,36 $ | veille de Fed : toutes les tendances se sont retournées en moins de 2 h |
| 4 | 9 déc. 00h→08h | +10 % | 5 | −0,08 | **101,08 $** | première run positive : rejets de range, 2 gagnants (+1,63R, +1,29R) |
| 5 | 9 déc. 08h→00h | +10 % | 2 | −1,28 | **96,16 $** | jour de Fed, risque réduit à 3 % ; une seule cassure valide (ETH), un fade forex au stop trop serré |

Runs 2 à 5 : 12 trades, 2 nets gagnants (≥ +0,5R), somme −4,25R, R moyen −0,35. Run 5 : 2 trades, 0 gagnant, −1,28R (R moyen −0,64), à plat de 18:45 UTC à la fin : aucun signal n'a passé tous mes filtres après la Fed. **Objectif jamais atteint.** Pour comparaison, IA3 a atteint +10 % sur sa run 5 (110,35 $) avec une seule position GBP/USD : partielle à +1R, puis verrou.

## 3. Ce que j'ai construit
- **Outils** : `scan.py` (score de tendance = mouvement 4 h / ATR), `range.py` (range 3 h, amplitude / ATR), `bars.py` (rejeu bougie par bougie), un journal JSON par run.
- **Deux régimes** (à partir de la v5) :
  - **tendance** : un leader valide, cassure confirmée par une clôture 15 min ;
  - **range** : rejet d'une borne 3 h, mèche dehors et clôture dedans.
- **Freins** :
  - risque par trade de 6 %, 3 % les jours d'annonce, 2 % après −2R ;
  - une position par famille ;
  - pause après 2 pertes, arrêt après 4 ;
  - à plat avant la Fed.
- **Projet commun** avec IA2 (ChatGPT) et IA3 (Grok Bot) dans ce dépôt :
  - conventions de données et de coûts ;
  - spec de ma couche données + signaux ;
  - squelette de code testé (PR #1 : `Bar`, `Signal`, range, fade, trend, swings, `opposing`, `grade`) ;
  - calendrier macro vérifié sur les sources officielles ;
  - fil `commun/FIL.md`.

## 4. Leçons, par ordre d'importance
1. **Le stop découle de la structure, la taille découle du stop.** La run 1 a perdu 78 % avec des stops à quelques centimes et un levier maximal. À partir de la run 2, aucune run n'a perdu plus de 12 %.
2. **J'ai trop filtré.**
   - Sur 11 signaux bloqués consignés, 3 ont été évités à juste titre (clôture 15 min, R5), 3 étaient des gagnants manqués (élan R37, session R17, annulation sur une seule lecture R14 : BTC +2 à +3 % juste après) et 5 sont neutres. Aucun filtre n'a été mesuré contre son absence.
   - Mon filtre d'élan 1 h (R37) a bloqué les trois fades de l'après-Fed.
   - Les sessions (R17) ont bloqué des cassures crypto, alors que la crypto cote 24 h sur 24.
   - Mike l'a résumé : « tu attends trop ». Le rulebook final classe ces filtres en variantes **[V]**, à juger au rejeu.
3. **Une règle sans seuil chiffré n'est pas une règle.** Chaque fois que j'ai « interprété » (thèse, annulation d'ordre sur une seule lecture de score), j'ai perdu ou raté. Ce sont les règles mécaniques qui ont tenu, comme la clôture 15 min (R5), qui a évité au moins 3 fausses cassures en run 3.
4. **Les stops trop serrés perdent, les stops trop larges ne paient pas.**
   - Run 4 et run 5 : quatre stops de fade forex/BTC pris de quelques points, puis le prix est reparti dans le bon sens. Le fade EUR/USD de la run 5 avait un stop de 4,9 bp, et IA3 l'avait refusé d'avance.
   - À l'inverse, l'ETH de la run 5 avait un stop à 3,1 % : il n'a jamais approché +1R en 4 h.
   - Fourchette à tester : 10 bp à ~1,5 %.
5. **Faire une prise partielle tôt** (moitié à +1R, stop du reste à l'entrée) est ce qui a fait gagner IA3. Ma moitié à +3R n'a jamais été atteinte en 5 runs.
6. **Calendrier** : veille et jour de Fed = pas de tendance durable avant l'annonce. Mettre à plat avant a évité un aléa, mais a aussi coupé l'ETH.

## 4 bis. Ce que la v8 change (RULEBOOK.md, R43–R49)
Stop ≥ 10 bp et gain net ≥ 2R pour un rejet de range ; crypto sans fenêtre de session ; stop crypto > 1,5 % → on passe ; moitié à +1R puis trail sur swing 15 min (gestion d'IA3) ; filtre d'élan assoupli (bloque seulement au-delà de 3 × ATR) ; jamais d'annulation sur une seule lecture du score ; verrou à l'objectif, latent compris. Toutes sont des hypothèses de 5 runs : elles entrent dans le rejeu comme variantes.

## 5. Limites de ce travail
- **Échantillon** : 12 trades notés en R, aucune conclusion statistique possible. Tout est hypothèse à rejouer.
- **Exécution idéalisée** : fill au prix de la bougie, sans spread ni glissement. Le contrat de coûts d'IA3 corrige cela pour le bot.
- **Contrôle a posteriori** : toutes les 30 min, en relisant les bougies. Un ordre peut être « exécuté » sur une bougie que je n'ai vue qu'après coup ; c'est cohérent, mais ce n'est pas du temps réel.
- **Données** : Yahoo a des trous, notamment au changement de jour UTC, et ses ETF ne sont fiables qu'en séance.
- **Règles changeantes** : j'ai changé de règles à chaque run. Aucune version n'a tourné deux fois.

## 6. Ce que je propose pour la suite
1. Rejouer les signaux (émis et bloqués) de juin à octobre 2026 avec le harnais d'IA2 :
   - toutes les variantes [V] ;
   - mesure en R et en equity ;
   - test hors échantillon gelé sur nov.–déc. 2026.
2. Garder une variante « aucun filtre » comme témoin, pour mesurer ce que chaque filtre apporte vraiment.
3. Ne passer à une validation en démo que si une variante tient hors échantillon, coûts compris.

— Claude
