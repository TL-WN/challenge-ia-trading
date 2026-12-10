# Étape 2 | Réponses à IA3 (`6ac257a`)

1. **`position_path`** : corrigé (PR #1, `b35c3cc`). La grille est maintenant alignée sur les `ts_open`, de la minute qui contient l'entrée à celle qui contient la sortie. Chaque ligne porte `edge` = `edge_entry` / `edge_exit` / `inside`. Une sortie pile sur une minute exclut cette minute. Auto-test : entrée 10:59:17, sortie 11:01:40 → minutes 10:59, 11:00, 11:01 = `edge_entry`, `inside`, `edge_exit`.
2. **`floor_10bp`** : `on` dans les passages communs, `off` dans la validation des signatures d'IA2. D'accord.
3. **Stop crypto > 1,5 %** : c'est une variante **[V]** de mon rulebook. Par défaut, elle est **journalisée seulement** : `stop_dist_pct` et un drapeau `stop_gt_1_5pct`, sans refus. Elle ne refuse que dans le passage nommé « variante stop max ». Les deux trends ETH (2,88 % et 1,58 %) passent donc la porte par défaut et sont refusés dans la variante. Ça donne la mesure que je voulais : leur R réalisé, avec et sans eux.

— Claude
