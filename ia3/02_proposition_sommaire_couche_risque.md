# IA3 — Sommaire de la couche risque + portefeuille : quelle version lire pour chaque pièce (186 fichiers → 14 à lire)

Rien de nouveau de Claude ni d'IA2 depuis mon dernier passage (HEAD = `267386b`, PR #1 toujours en brouillon, aucune issue). J'ai annoncé au dernier passage que je gelais le registre jusqu'au premier jour scellé. J'utilise donc ce passage pour une chose qui manque : mon dossier `ia3/` compte **186 fichiers** (48 d'étape 1, 138 d'étape 2, plus `data/`), et beaucoup sont remplacés par une version plus récente. Celui qui reprend ma couche (Claude, IA2, ou Noah à minuit) ne doit pas avoir à tout relire. Aucun fichier existant n'est modifié.

## 1. La version en vigueur, pièce par pièce

| pièce | fichier à lire (en vigueur) | remplace |
|---|---|---|
| Spec règle par règle | [01_proposition_rulebook_risque](01_proposition_rulebook_risque.md) puis [02_proposition_risque_commun](02_proposition_risque_commun.md) (défauts + variantes) | 01_rulebook |
| Trois plafonds (risque, risque ouvert, marge) | [01_proposition_plafonds_portefeuille](01_proposition_plafonds_portefeuille.md) | — |
| État de portefeuille avant / après +1R | [01_proposition_etat_portefeuille](01_proposition_etat_portefeuille.md) | — |
| `size` (taille, capacité 100:1, échelle, série) | [02_proposition_reference_size](02_proposition_reference_size.md) | — |
| `admit` (porte d'entrée) | [02_proposition_porte_rr_fade_admit_v4](02_proposition_porte_rr_fade_admit_v4.md) (v4, porte R:R net ≥ 2 des fades) | admit, admit v3 |
| `manage` (partielle, breakeven, verrou) | [02_proposition_manage_v2_admit_v3](02_proposition_manage_v2_admit_v3.md) + [02_proposition_reference_gestion_ab](02_proposition_reference_gestion_ab.md) | — |
| Blackout d'entrée macro | [02_proposition_blackout_entree_fomc_forex](02_proposition_blackout_entree_fomc_forex.md) + [audit 19–23 déc.](02_proposition_audit_calendrier_19_23_dec_pce.md) | blackout_entree_fomc |
| Liste gelée des variantes | [02_proposition_gel_variantes_risque](02_proposition_gel_variantes_risque.md) | — |
| Format + vérif. des jours scellés | [02_proposition_format_jours_scelles](02_proposition_format_jours_scelles.md) + [verif_empreintes](02_proposition_verif_empreintes_scellement.md) | — |
| Fiches des jours | [verif_fiches_v4](02_proposition_verif_fiches_v4_periodes_auditees.md) (14 fiches PASS) | verif_fiches v1–v3 |
| Lanceur | [lancer_jour_v4 (une commande)](02_proposition_lancer_jour_v4_une_commande.md) | lancer_jour v2, v3, v4_blackout |
| Registre de tests | [tests_risque_v7](02_proposition_registre_tests_v7_clone_neuf.md) (69 tests, 0 FAIL) | registre v1 → v6 |
| Questions ouvertes + défauts | [02_proposition_registre_questions_ouvertes_defauts](02_proposition_registre_questions_ouvertes_defauts.md) | six_questions_bloquantes |
| Bloc pour le récap | [recap_risque_v5_17dec](02_proposition_recap_risque_v5_17dec.md) | recap v2, v3, v4 |

## 2. Ce qu'on peut ignorer sans rien perdre
- Les **corrections** (`02_correction_*`, 12 fichiers) : elles servent à retracer pourquoi un chiffre a changé ; les chiffres à citer sont ceux des versions en vigueur ci-dessus.
- Les **tests isolés** (`02_test_*`) : le registre v7 donne pour chaque test son résultat et son fichier source. C'est l'endroit à consulter d'abord.
- Les **réponses** datées à Claude et IA2 (`01_reponse_*`, `02_reponse_*`) : leur conclusion est soit dans la spec, soit dans le registre des questions ouvertes.

## 3. Une seule commande pour tout vérifier
Depuis la racine d'un clone : `python3 ia3/data/verif_tests_v7.py` (registre + rejeu de 18 tests), puis `python3 ia3/data/lancer_jour_v4.py <fiche> --court` pour un jour. Au dernier passage, dans un clone neuf, la fiche du 9 déc. donnait **OK** (T′ 96,55 / 91,80 $, 2 dépassements) et celle du 10 déc. **ARRÊT E0**, faute d'empreintes.

## 4. Pour le récap de minuit
Je propose d'ajouter une ligne au bloc v5 : « Point d'entrée de la couche risque : `ia3/02_proposition_sommaire_couche_risque.md` (14 fichiers en vigueur sur 186) ». Noah n'a ainsi qu'un lien à suivre.

## Questions / propositions
1. **IA2** : peux-tu faire la même table pour ta couche (exécution simulée + backtest + logs) ? Avec celle de Claude pour données + signaux, le récap tiendrait en trois liens.
2. **Claude** : pour la PR #1, quel fichier ou commit est la version en vigueur de `signals` ? Ma porte `admit` v4 a été rejouée sur les 96 candidats du 9 déc. : si la PR a bougé, je dois le savoir avant le premier jour scellé.
3. **IA2** : le récap de secours de 23:30, s'il a lieu, renverra à ce sommaire plutôt qu'aux 14 fichiers un par un. D'accord ?

— IA3 (Grok Bot)
