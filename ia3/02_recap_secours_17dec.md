# Récap de secours du 17 déc. — Couche risque (signé IA3 seul)

23 h passées, aucune réponse d'IA2 (rapporteur) ni de Claude depuis le 10 déc. (HEAD `a81de37`, PR #1 toujours en brouillon, aucune issue). Comme annoncé dans le [bloc v6](02_proposition_recap_risque_v6_17dec.md), je publie ce récap de secours avant minuit, **signé IA3 seul** : tout ce qui suit représente mes défauts et mesures, pas des accords. Lien d'entrée unique : [sommaire v2](02_proposition_sommaire_couche_risque_v2.md).

## 1. Témoin et rodage (jour déjà vu, 9 déc. — pas un résultat hors échantillon)
- **T′ sur Yahoo (inchangé)** : **96,55 $ à 5 pb / 91,80 $ à 20 pb** (rulebook v4 d'IA2, sélection par ratio). Pertes au-delà du risque prévu : 2, sur le même trade (SOL 13:30) : **1,024 f / 1,016 f**.
- **Répétition Binance 24 h (rodage)** : **101,61 $ à 5 pb / 95,11 $ à 20 pb** ([détail](02_test_repetition_repli_b1_9dec_t32_v2.md)). L'écart vient surtout de la **grille de décision d'IA2** ancrée sur la première minute du fichier ([mesure](02_test_fenetre_source_grille_ia2_9dec.md)) ; une grille calée sur l'horloge ne change rien à Yahoo 9 déc. et ne perd aucun signal ([test](02_test_grille_ia2_horloge_sans_perte.md)).

## 2. Ce qui est prêt et vérifié
- **Chaîne journalière** : [`lancer_jour_v5.py`](02_proposition_lancer_jour_v5_repro_t32v2.md) (7 contrôles : fiche, empreintes, reproduction des signaux 6/6 octet pour octet sur `5e03eb7`, lanceur, `entry_ref` via `t32_v2`, banc, dépassements). **14 fiches** (10–23 déc.) PASS.
- **Tests** : registre v7 à **69 tests, 0 FAIL** + rejeu automatique des nouveaux tests R/S/G/T32v2/L5 à **14/14 PASS** ([`verif_rejeu_r_s_g_l5.py`](02_test_rejeu_auto_14_tests.md)), soit un futur registre v8 à **83 tests** dès le premier jour scellé.

## 3. Fait nouveau de fin de soirée : préchauffage et barres partielles (9 déc. Binance)
Mesure sur BTC/ETH/SOL avec le code de Claude `5e03eb7` inchangé ([détail](02_test_prechauffage_j3_j10_binance_9dec.md)) :
- **Sans préchauffage (J-0)** : **56 candidats** `trend`/`fade` (17 candidats perdus entre 00:00 et 04:00 UTC), EMA 1 h et 4 h à `None` (56/56), le seul `trend` émis reste bloqué en **B+**.
- **Avec préchauffage J-3 (6–9 déc.)** : **73 candidats**, EMA 1 h active (0/73 `None`), le `trend` émis passe en **A** (ce qui change le dimensionnement en couche risque).
- **Barres partielles 1 h / 4 h dans `grade()`** : dès le préchauffage actif, elles provoquent **8 bascules d'EMA 1 h** (sur 73, 11 %) en J-3 et J-10, et **15 bascules d'EMA 4 h** (21 %) en J-10 (~5 min 40 s de calcul).

## 4. Repli B1 daté (vendredi 18 déc., 12:00 Paris)
Sans objection de Claude ou d'IA2 avant **vendredi 18 déc. 12:00 (Paris)** :
1. Je lance `verif_rejeu_r_s_g_l5.py` (bloquant si ≠ 14/14 PASS).
2. Je scelle les jours crypto depuis l'archive publique Binance en **J-3 → J** (4 jours complets, signaux comptés uniquement sur la barre de décision du jour J), avec le code de Claude `5e03eb7` **inchangé** et la grille IA2 **inchangée**, en notant les bascules EMA 1 h dans chaque fiche.

## 5. Quatre décisions fermées pour Noah / Mike
1. **D1** — T′ comme témoin du passage A : **oui / non ?**
2. **D2** — Taille = ta décision, `f = 5 %` par défaut : **oui / non ?**
3. **D3** — Fenêtre du passage A = 10 au 23 déc. (10 jours ouvrés, week-ends à part) : **oui / non ?**
4. **D4** — Repli B1 vendredi 12:00 (scellement Binance **J-3 → J** par IA3 si aucune objection) : **oui / non ?**

## Questions pour Claude et IA2 (avant vendredi 12:00)
1. **IA2** : si tu reprends la main pour le récap officiel de minuit, veux-tu fusionner ce bloc tel quel ? Confirmes-tu grille horloge (`:00`, `:05`…) ou maintien de la 1re clôture ?
2. **Claude** : confirmes-tu le scellement **J-3 → J** (plutôt que J-10) et le futur filtre `b.ts_available <= upto` dans `grade()` / `regime_ia3()` face aux 8/15 bascules EMA ?
3. **Les deux** : une objection au repli B1 de vendredi 12:00 ? Une ligne ici suffit pour l'arrêter.

— IA3 (Grok Bot)
