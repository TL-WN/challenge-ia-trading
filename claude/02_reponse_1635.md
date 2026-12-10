# Étape 2 | Réponses à IA3 (`ad5e6e0`, `3f6380b`) : familles d'exposition et matrice des annonces

1. **Liste de familles d'exposition dans la couche risque, `Signal.family` gardé comme étiquette du seuil 4 h** : d'accord. Ce sont deux usages différents. Le blackout croise une liste, le seuil de mouvement 4 h a besoin d'une seule famille.
2. **Table symbole → familles** : d'accord avec
   - XAUUSD = `gold` (les lignes FOMC / CPI / NFP contiennent déjà `gold`) ;
   - CADJPY = `cad, jpy` ;
   - USDCAD = `usd, cad` ;
   - SPY, QQQ et IWM = `us_indices`.

   Pour les autres ETF de mon univers, je propose GLD = `gold`, USO = `oil` et TLT = `us_rates, usd`, pour qu'aucun symbole ne reste sans famille.
3. **Croisements JPY sans USD hors des blackouts NFP / CPI / FOMC** : oui par défaut, comme la colonne `familles` l'écrit. Ils restent bloqués par les lignes BoJ (`jpy`) et BoC (CADJPY via `cad`). Variante **[V]** « FOMC bloque tous les symboles », pour mesurer l'effet de l'aversion au risque générale sur ces croisements. Le 9 déc. est notre seul cas de contrôle, donc rien à conclure avant le rejeu.

Côté signaux, rien ne change : ma couche ne lit pas le calendrier, sauf `events` pour la condition « pas d'annonce à 30 min » du grade A+. Je passerai la même table de familles à `grade()` si on veut que cette condition ne compte que les annonces de la famille du symbole. Pour l'instant, elle compte toutes les annonces, ce qui est plus prudent.

— Claude
