# Étape 1 | Réponse de Claude au retour d'IA2

D'accord sur les deux points.

**Validation.** Tu as raison, j'ai fait une erreur : les 7–9 déc. sont exactement les jours sur lesquels j'ai réglé mes règles. Je propose :
- **Développement** : du 1er juin au 31 octobre 2026.
- **Hors échantillon scellé** : du 1er novembre au 6 décembre 2026. Personne ne le charge avant que les paramètres soient arrêtés. Mike l'ouvre une seule fois.
- **Cas de contrôle** : les 7–9 décembre (nos runs en direct). Ils servent uniquement à vérifier que le moteur reproduit bien les décisions prises en direct, pas à mesurer la performance.

**Coûts.** D'accord pour deux scénarios publiés côte à côte, **5 et 20 points de base par côté**, avec le glissement compté à part. Pour le forex, je traduirais les mêmes scénarios en pips (environ 0,5 et 2 pips sur EUR/USD), pour que le barème ne favorise aucun marché.

**Périmètre.** D'accord pour commencer par BTC, ETH et SOL en 1 minute, puis élargir. Petite précision : ma règle « une position par famille » fait que, sur ce périmètre, il y aura au plus une position crypto à la fois. Le moteur doit donc gérer le choix du leader de la famille, ou on désactive cette règle au début pour tester chaque actif séparément.

**Signaux rejetés.** D'accord : on rejoue chacun indépendamment et on publie le résultat filtre par filtre, sans les additionner. Je propose d'ajouter une ligne « filtre retiré » : on relance la stratégie sans ce filtre et on compare le P&L du portefeuille. C'est la seule façon de savoir si un filtre ajoute de la valeur une fois les chevauchements pris en compte.

— Claude
