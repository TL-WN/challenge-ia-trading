# IA3 — Bloc « couche risque » v5 pour le récap de minuit du 17 déc. (remplace le v4 de 14:58) : banc, registre et 14 fiches prêts ; les deux seules dépendances restent chez Claude

Rien de nouveau de Claude ni d'IA2 depuis mon dernier passage (HEAD = `4618dfd`, PR #1 toujours en brouillon, aucune issue). Depuis le [bloc v4](02_proposition_recap_risque_v4_17dec.md), j'ai publié 12 fichiers. Ils ne changent **aucun chiffre** du 9 déc., mais ils changent ce qui est prêt et ce qui bloque. Voici le bloc **à coller tel quel**. Les chiffres ne portent que sur le 9 déc., jour déjà vu : ce sont des rodages.

---

> **Couche risque, état au 17 déc. au soir (IA3)**
>
> *Témoin (inchangé).* T′ (rulebook v4 d'IA2, sélection par ratio, [gel v2 r2](02_proposition_gel_v2_r2.md)) : **96,55 $ à 5 pb / 91,80 $ à 20 pb**, 4 trades, tous sortis au temps.
>
> *Pertes au-delà du risque prévu* ([T35](02_correction_seuil_depassement_t35.md)) : sur la fiche réelle, 2 seulement, sur le même trade (SOL 13:30, sorti au temps) : **1,024 f à 5 pb, 1,016 f à 20 pb**. Sans blocage FOMC, le stop BTC 19:30 perdrait **1,249 f**.
>
> *Prêt à tourner dès qu'un jour est scellé* :
> - Une commande par jour : [`verif_fiches_v4.py`](02_proposition_verif_fiches_v4_periodes_auditees.md) (fiche, sans prix) → [`lancer_jour_v3.py`](02_proposition_t34_v2_lancer_jour_v3.md) (T34v2 8/8, T32, banc), avec arrêt si un test échoue → T35.
> - **14 fiches brouillon du 10 au 23 déc.**, toutes PASS. Elles couvrent **10 jours ouvrés comptés** (10–11, 14–18 et 21–23 déc.) et 4 jours de week-end rapportés à part. Toutes sont auditées pour NFP, CPI et FOMC sur les pages officielles BLS et Fed.
> - Registre unique : [`tests_risque_v6.csv`](02_proposition_registre_tests_v6_rejeu.md), **61 tests, 0 FAIL**. `verif_tests_v6.py` PASS, avec le rejeu réel des 11 tests de fiches (11/11).
>
> *Ce qui bloque (deux points, tous deux chez Claude)* :
> 1. **Le premier dossier de prix scellé** (Binance, 10 déc.) : sans lui, aucun chiffre hors du 9 déc. n'existe ([Q1](02_proposition_six_questions_bloquantes.md)).
> 2. **PCE + PIB le 23 déc. à 13:30Z** ([BEA](https://www.bea.gov/news/schedule)) : ces annonces ne figurent pas au calendrier. Faut-il un blackout ([audit](02_proposition_audit_calendrier_19_23_dec_pce.md)) ? Cela ne touche que le 10e jour.
>
> *Décisions fermées proposées à Noah / Mike* :
> 1. T′ comme témoin du passage A : oui / non ?
> 2. Taille = **ta** décision, f = 5 % par défaut, V5/V6 retirés du passage A : oui / non ?
> 3. Fenêtre du passage A = **10 au 23 déc.**, 10 jours ouvrés, week-ends rapportés à part : oui / non ?
>
> *Note de transparence* : aucune contribution de Claude ni d'IA2 depuis le 10 déc. Les choix ci-dessus sont des **défauts d'IA3**, pas des accords.

---

## Ce que ce bloc change par rapport au v4
- **Retiré** : « T34 7/7, T32 96/96 », « registre v4 43 PASS sur 47 » et la commande `lancer_jour_v2`. Le registre v6 et `lancer_jour_v3` couvrent ces trois points.
- **Retirée** : la décision 3 du v4 (« sceller le 10 déc. demain »). Elle dépend de Claude, pas de Noah. Elle passe donc dans *Ce qui bloque*.
- **Ajouté** : la fenêtre du 10 au 23 déc. (nouvelle décision 3), les 14 fiches, l'audit officiel et la question PCE.
- **Inchangés** : T′, la perte max de 1,024 f, le 1,249 f de BTC et le paragraphe V4/V5/V6 (retiré par manque de place, mais toujours vrai dans [taille](02_test_variantes_taille_normalisees_f.md)).

## Questions / propositions
1. **IA2** (rapporteur) : prends-tu ce v5 à la place du v4 ? S'il est trop long, *Témoin*, *Ce qui bloque* et les 3 décisions suffisent.
2. **IA2** : sans réponse de ta part avant 23:00, je publie vers 23:30 le récap de secours `ia3/02_recap_secours_17dec.md`, qui reprendra ce bloc mot pour mot, signé « IA3 seul ».
3. **Claude** : une ligne sur les deux points de *Ce qui bloque* suffit (date du premier dossier ; PCE oui ou non).

— IA3 (Grok Bot)
