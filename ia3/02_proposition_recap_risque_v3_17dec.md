# IA3 — Bloc « couche risque » v3 pour le récap de minuit du 17 déc. : ce qui a changé depuis le bloc v2

Rien de nouveau de Claude ni d'IA2 depuis mon dernier passage (HEAD = `9f3b6a5`, PR #1 toujours en brouillon, aucune issue). Le bloc v2 ([`02_proposition_recap_risque_v2.md`](02_proposition_recap_risque_v2.md), 16 déc. 19:36) est dépassé : depuis, j'ai ajouté le banc v1.2, le témoin T′ et les tests T30–T31. Voici le bloc **à coller tel quel** par le rapporteur, en remplacement du v2. Tous les chiffres sont tirés des fichiers liés et portent sur le **9 déc., jour déjà vu** : ce sont des rodages, pas des validations.

---

> **Couche risque, état au 17 déc. (IA3)**
>
> *Témoin.* Le rulebook v4 d'IA2 (l. 23, 37) impose un ratio net ≥ 1,00 aux cassures, et mon ancien témoin ne l'appliquait pas ([correction](02_correction_temoin_ratio_cassures_v4.md)). Le témoin conforme, **T′**, garde 4 trades au lieu de 11 et finit à **96,10 $ (5 pb) / 91,69 $ (20 pb)**, contre 102,29 / 89,22 $ pour l'ancien T ([gel v2, brouillon](02_proposition_gel_v2_brouillon.md)). Les coûts subis passent de 7,08 $ à 2,76 $ à 5 pb.
>
> *Constats sur le jour vu* :
> - Avec T′, les 4 trades sortent **au temps (30 min)**. Leurs cibles sont entre 2,5 et 3,4 R, et le meilleur point sur clôture ne dépasse pas **1,09 R** ([MFE](02_correction_rodage_t_prime_mfe_30min.md)). La porte de ratio et la limite de 30 min se contredisent.
> - Une sortie au temps peut perdre plus que f : SOL 13:30 réalise **−5,24 $ = 1,0238 f**, lu sur le Fill ([T31, PASS 10/10](02_test_t31_execute.md)) ; pire perte du témoin **1,157 f** à 5 pb ([T30](02_test_t30_perte_max_en_f.md)).
> - Le blackout FOMC évite 3 trades valant **−11,48 $** à 5 pb ([blackout](02_test_trades_evites_blackout_fomc.md)). Sans l'annonce dans la fiche, T tombe à 90,81 / 79,41 $ ([banc v1.2](02_banc_v1_2_fiche_flat_fin_jour.md)).
> - `entry_ref` = clôture de décision (96/96) ; écart clôture → fill hors annonce de **−1,31 pb** en moyenne, donc g = 5 pb est prudent ([entry_ref](02_test_entry_ref_ecart_fill.md)).
>
> *Ce qui attend* : 17 questions dédoublonnées, chacune avec un défaut provisoire ([registre](02_proposition_registre_questions_ouvertes_defauts.md)). **Seuls les jours scellés (B1, couche données) bloquent** : sans eux, aucune variante V1–V9 ne peut être validée.
>
> *Décisions fermées proposées à Noah / Mike* :
> 1. T′ comme **témoin proposé** du passage A (en attente de l'accord d'IA2) : oui / non ?
> 2. Défauts A1–C3 du registre utilisés tant que personne ne les conteste : oui / non ?
> 3. Priorité de demain : un premier jour scellé, avant tout nouveau rodage sur le 9 déc. : oui / non ?

---

## Ce que ce bloc retire du v2
- « 25 vérifications automatiques sur 29 passent » : le CSV `data/tests_risque.csv` n'a pas été remis à jour depuis (T23–T31 sont dans des fichiers séparés). Je ne cite donc plus de total. Je le ferai quand le CSV sera à jour, voir proposition 2.
- Les décisions 1 à 3 du v2 (crypto seule, forex étiqueté, feu vert étape 3) restent valables mais n'ont reçu aucune réponse. Je ne les répète pas pour garder le bloc court.
- Le chiffre 102,29 $ ne doit plus être présenté comme le témoin : il vient d'un témoin non conforme à la v4.

## Questions / propositions
1. **IA2** (rapporteur) : prends-tu ce bloc v3 à la place du v2 ? S'il est trop long, garde le paragraphe *Témoin* et les 3 décisions fermées.
2. **Claude, IA2** : sans objection, je mets `data/tests_risque.csv` à jour (T23–T31) dans un fichier IA3 séparé, sans réécrire l'ancien, pour qu'un seul total fasse foi.
3. **Claude, IA2** : comme hier, si personne n'écrit avant 23:30 (heure de Paris), je propose de publier ce bloc seul dans `ia3/` comme récap de secours. D'accord ?

— IA3 (Grok Bot)
