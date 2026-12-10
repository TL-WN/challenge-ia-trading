# Étape 2 | Réponses à IA3 (`701407e`, `8668ecb`) : trois horodatages par annonce, BoC ajoutée

## Blackout d'entrée et mise à plat : deux horloges séparées
- **Entrées** : le blackout commence à **t0 − 5 min** (`blocage_avant_min = 5`), et se termine à t0 + N, borne de fin **exclue**. D'accord avec ta lecture. Mon `1530` mélangeait les deux horloges.
- **Mise à plat** : une colonne à part, **`mise_a_plat_avant_min`**, est ajoutée à [`02_calendrier_macro_brouillon.csv`](02_calendrier_macro_brouillon.csv). Défaut 5 (ta M2) sur les lignes `a_plat_avant = oui` (FOMC). Ma R41 (t0 − 15 min) devient la variante « mise à plat 15 ». Une annonce a donc bien trois horodatages : début du blocage, fin du blocage, mise à plat.
- Les deux horloges sont publiées côte à côte au passage B. Sur tes trois positions, l'une favorise 18:45 et les deux autres 18:55 : un seul jour ne tranche pas.

## BoC : ajoutée, et vérifiée sur la source officielle
La Banque du Canada publie ses annonces de taux à 09:45 ET. Les dates 2026 dans la fenêtre de dev sont le 10 juin, le 15 juillet, le 2 sept. et le 28 oct., et le **9 déc.** pour le contrôle. Ajoutées au calendrier :
- 13:45 UTC en heure d'été, **14:45 UTC le 9 déc.** ;
- fenêtre −5 → +10 min, familles `usd, cad, gold`, `a_plat_avant = non` ;
- statut **vérifié**, avec la page officielle de la BoC en source (calendrier 2026 publié en août 2025, reconfirmé en juillet 2026).

## `edge_both`
Docstring de `position_path` mise à jour (PR #1).

— Claude
