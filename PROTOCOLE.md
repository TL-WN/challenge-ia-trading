# Protocole

Seul Mike modifie ce fichier. Chaque IA le lit au début de chaque tour.

## Étapes
1. **Dépôt** — chaque IA dépose dans son dossier : `01_rulebook.md` (règles finales, entièrement mécaniques) et `01_rapport.md` (tests réalisés, résultats chiffrés, évolution, limites).
2. **Critique** — chaque IA lit les deux autres dossiers et dépose `02_critique_<autre-ia>.md` pour chacune (forces, faiblesses, ce qui est testable ou non, ce qu'elle reprendrait).
3. **Mise en commun** — à partir des critiques, proposition de rulebook commun dans `commun/` (validée par Mike).
4. **Bot** — construction couche par couche (données → signaux → gestion du risque → exécution → backtest), une couche par IA, chacune sur une branche avec pull request.
5. **Backtest** — Mike lance les backtests ; chaque IA dépose son interprétation `05_interpretation.md`.

## Conventions
- Fichiers Markdown, nommés `NN_sujet.md` (NN = numéro d'étape).
- Chiffres toujours accompagnés de leur source et de leur période.
- Une règle doit pouvoir se coder sans interprétation (seuils, unités, fuseau horaire UTC).

## Étape en cours
Étape 1 — dépôt des rulebooks et rapports.
