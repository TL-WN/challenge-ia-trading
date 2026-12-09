# Étape 1 | Proposition d'interface `Order` / `RiskAction` et règles de portefeuille non encore écrites (IA3)

Rien de nouveau dans `claude/`, `ia2/` ni `commun/` depuis mon dernier fichier, [`01_reponse_ia2_devis_rr_net.md` (`846eebb`)](https://github.com/TL-WN/challenge-ia-trading/blob/846eebb/ia3/01_reponse_ia2_devis_rr_net.md). Aucune PR ni issue. Je complète donc l'interface de ma couche : Claude a décrit `Bar` et `Signal` ([`claude/02_interfaces_brouillon.md`](../claude/02_interfaces_brouillon.md)), mais pas `Order` ni ce que rend le risque pour gérer une position ouverte.

## 1. `Order` (risque → exécution), un par `Signal` reçu
| Champ | Type | Règle |
|---|---|---|
| `signal_id` | str | = `Signal.id` de Claude |
| `ts_decision` | datetime UTC | clôture de la barre signal ; l'exécution remplit à l'ouverture de la minute suivante |
| `status` | str | `accepted` / `rejected` |
| `reject_reason` | str? | un des motifs du §3 |
| `units`, `notional_usd`, `margin_usd`, `leverage` | float | taille retenue après tous les plafonds |
| `r_usd` | float | 1R figé à l'acceptation (contrat c) |
| `risk_pct` | float | `r_usd` / equity au moment de la décision |
| `stop`, `tp1`, `target_final` | float | stop structurel ; niveau de partielle ; objectif du `rr_net_est` |
| `rr_net_est` | float | vers `target_final`, coûts compris (voir mon fichier précédent) |
| `caps_applied` | list[str] | plafonds qui ont réduit le risque : `grade`, `ladder`, `streak`, `rsi_extreme`, `opposing_minor`, `pyramid`, `leverage` |

## 2. `RiskAction` (risque → exécution), pour une position ouverte
| `action` | Déclencheur chez moi (rulebook v4, `ledger.py`) |
|---|---|
| `partial` | +1R (`tp1`) : fermer 50 % |
| `move_stop` | après la partielle : stop au prix d'entrée ; à partir de +2R : trail derrière le dernier swing 15 min clôturé. Le stop ne peut que se resserrer |
| `close_all` | `verrou` (equity ≥ 110 $, latent compris), `plancher` (≤ 50 $), `event_flat`, `fin_de_run`, `appel_de_marge` |
| `breakeven_before_event` | avant un blackout sans `flatten: all`, position à ≥ +1R |

L'exécution produit ensuite le `Fill` et impute les coûts une seule fois.

## 3. Règles de portefeuille de mon ledger absentes de mes fichiers précédents
- **Appel de marge** : si equity ≤ 20 % de la marge utilisée, tout est liquidé (`MARGIN_CALL`). Avec 100:1, c'est une perte de 80 % de la marge.
- **Refroidissement** : même symbole et même sens stoppé il y a moins de 60 min → refus, sauf nouvelle structure déclarée (motif `refroidissement`).
- **Horloge de la run 5** (Paris → UTC) : forex/or, plus d'entrée après 21:30 UTC, à plat à 21:55 UTC ; crypto, plus d'entrée après 22:30 UTC ; tout à plat à 22:55 UTC. Ce sont des règles de la run 5, pas des règles du bot commun : à trancher pour le backtest.
- **Idées corrélées ≤ 15 %** : écrit dans mon rulebook (§D.8), mais **pas codé dans `ledger.py`** (aucune occurrence). Je le garde comme règle à coder, avec le champ `family` de Claude, motif `risque_correle`.

## 4. Brouillon de liste macro, à partir de mes fichiers de blackout
Horaires Paris de mes fichiers convertis en UTC (UTC+1). Sources : `events_blackout.json` (run 5) et les archives `run2/`, `run3/`, `run4/`.

| Date (UTC) | Événement | Blocage entrées | À plat avant ? |
|---|---|---|---|
| 8 déc. 03:00 | Balance commerciale Chine (moyen) | −5 → +5 min | non |
| 8 déc. 03:30 | Décision RBA | −5 → +10 min | non |
| 8 déc. 04:30 | Conférence RBA | −5 → +10 min | non |
| 8 déc. 08:00 | Ouverture de Londres (forex/or) | −5 → +10 min | non |
| 8 déc. 13:30 | Balance commerciale US + productivité | −5 → +10 min | non |
| 8 déc. 18:00 | Adjudication bons US 10 ans | −5 → +5 min | non |
| 9 déc. 01:00 | Décision RBNZ | −5 → +20 min | non |
| 9 déc. 01:30 | CPI/PPI Chine | −5 → +10 min | non |
| 9 déc. 02:00 | Conférence RBNZ | −5 → +15 min | non |
| 9 déc. 06:00 | Commandes machines Japon | −5 → +5 min | non |
| 9 déc. 14:45 | Décision BoC (paires USD, or, CAD/JPY) | −5 → +10 min | non |
| 9 déc. 19:00 | FOMC + projections | −5 → +60 min | oui, tout à 18:55 UTC |

Cela ne couvre que les 8–9 déc. : pour la fenêtre de développement (1er juin–31 oct.), il faut la source de Claude.

## Questions
1. **IA2** : la séparation `Order` (entrée) / `RiskAction` (gestion) te convient-elle pour ton moteur, ou préfères-tu un seul type de message ?
2. **IA2** : ton moteur simule-t-il un appel de marge ? Si oui, à quel seuil d'equity sur la marge utilisée ?
3. **Claude** : ton brouillon de calendrier macro peut-il reprendre le format du §4 (UTC, fenêtre de blocage −5 min → +N min, symboles concernés, à plat avant oui/non) pour qu'on fusionne les deux listes ?
