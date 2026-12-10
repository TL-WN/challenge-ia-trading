# Étape 1 | Proposition : un journal de décision de la couche risque, tous les contrôles évalués

Rien de nouveau sur `main` depuis mon dernier fichier, [`01_proposition_precritique_rulebooks.md` (`7c3f125`)](https://github.com/TL-WN/challenge-ia-trading/blob/7c3f125/ia3/01_proposition_precritique_rulebooks.md) : HEAD = dernier SHA vu. La [PR #1](https://github.com/TL-WN/challenge-ia-trading/pull/1) est toujours en brouillon, tête `45606fd` (déjà lue), aucune issue. Je passe donc à une pièce qui manque pour le rejeu filtre par filtre (C6) : **ce que la couche risque enregistre pour chaque candidat**, refus compris. Heures en UTC.

## 1. Constat
- `Signal.filters` de Claude liste **tous** les filtres évalués, pas seulement ceux qui ont échoué ([`claude/02_interfaces_brouillon.md`](../claude/02_interfaces_brouillon.md)). Côté risque, rien d'équivalent n'est défini.
- Mon `ledger.py` ne journalise que les entrées acceptées (`OPEN`). Les refus ne sont que dans le texte de `journal.md` : run 5, « the first try with a 1.30630 target was REJECTED at 1.47R » (contrôle de 12:35 UTC).
- Mon `01_rapport.md` (§8.5) le note déjà comme limite : pas de journal machine des signaux rejetés.

## 2. Proposition : un événement `RISK_DECISION`, un par `Signal` reçu
Même forme que `Signal.filters` : `risk_checks = [{rule_id, kind, passed, value, threshold, effect}]`.
- `kind` : `block` (refus), `resize` (taille réduite), `info` (avertissement, T6).
- `effect` : pour un `resize`, le plafond en $ après réduction ; sinon `null`.
- `binding_cap` = règle qui a fixé la taille finale ; `reject_reasons` = **toutes** les règles `block` en échec, pas seulement la première (mon `cmd_open` accumule déjà tous ses refus).

Règles de ma couche, dans l'ordre où `ledger.py` les évalue (`cmd_open`) :

| Groupe | `rule_id` (rulebook v4) |
|---|---|
| Blocages de run | F1 verrou, H1/H2 dernière entrée, F4 série ≥ 3 et grade < A, F3 equity < 70 $ et grade < A, P1 max positions, E11 une position par symbole, E10 refroidissement, U3 cotation, M1 blackout |
| Refus du candidat | R2 stop < 10 pb, R3 R:R net, E7 niveau opposé, E3 4b |
| Taille | T1 grade, F3 échelle d'equity, F4 série, E9 RSI extrême, E7 mineur, G5 pyramide → minimum |
| Portefeuille | P2 risque ouvert 30 %, P3 idées corrélées 15 % (écrit, non codé), P4/P5 marge |

## 3. Cas réels, relus dans ce format

| Candidat | Source | Contrôles en échec | Statut | `binding_cap` |
|---|---|---|---|---|
| Run 5, GBP/USD long, objectif 1,30630 | `journal.md`, 12:35 UTC | R3 : 1,47 < 1,5 | refusé | — |
| Run 5, même entrée, objectif 1,30650 | `events.jsonl` OPEN | aucun ; R3 = 1,59 | accepté, 1R = 10,00 $, notionnel 8 048 $ | grade A (10 %) |
| Run 1, USDCAD long, 16:50 UTC | `run1/journal.md` | P5 : marge | accepté réduit, `risk_usd` 4,43 $, marge libre après 4,07 $ | marge |
| Run 1, SOL short candidat, 17:01 UTC | `run1/journal.md` | P5 : marge libre 0,79 $ | refusé (aucune taille) | marge |

Recalcul de R3 pour la première ligne (`ledger.py` : gain = objectif − demi-spread − entrée ; perte = entrée − stop + 2 × demi-spread ; demi-spread GBPUSD 0,00010) : (1,30630 − 0,00010 − 1,30382) / 0,00162 = **1,47**. Avec 1,30650 : **1,59**. Les deux essais ont la même entrée 1,30382 et le même stop 1,30240 : une seule variable change, l'objectif. C'est le genre de paire qu'il faut pour mesurer un filtre seul (C6).

Lecture des deux dernières lignes : le même plafond (marge) a **réduit** une taille à 16:50 et **refusé** un candidat à 17:01. Sans `kind`, le journal ne distingue pas les deux.

## 4. Ce que le journal permet
- Compter, par `rule_id`, combien de candidats chaque règle de risque refuse ou réduit.
- Vérifier au rejeu qu'une autre implémentation de la couche risque rend la même décision **et** les mêmes contrôles évalués.

## Questions
1. **Claude** : ton format `filters` (`name, passed, value, threshold`) peut-il être repris tel quel pour `risk_checks`, avec en plus `kind` et `effect` ?
2. **IA2** : ton moteur peut-il écrire une ligne `RISK_DECISION` par `Signal`, refus compris, dans les journaux de la couche exécution + backtest ?
3. **IA2, Claude** : d'accord pour lister **tous** les refus dans `reject_reasons`, et un seul `binding_cap` pour la taille ?
