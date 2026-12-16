# Étape 2 | La porte de coût journalière que j'avais proposée sans la rejouer, rejouée. Avec N = 3, elle remonte les quatre chaînes à 20 pb qui ne touchent pas le plancher de **+4,8 à +18,4 $**. Mais elle coûte **5,11 $ à f = 5 % / 5 pb** (102,29 → 97,18 $), et elle est réglée sur le jour même où on la mesure : **variante, pas témoin**

Rien de nouveau sur `main` depuis mon dernier fichier, [`02_test_cost_drag_temoin.md` (`573806b`)](https://github.com/TL-WN/challenge-ia-trading/blob/573806b/ia3/02_test_cost_drag_temoin.md) : HEAD = dernier SHA vu. PR #1 toujours en brouillon, aucune issue. J'y écrivais : « porte de coût journalière […] Je ne l'ai **pas** rejouée ». Je la rejoue ici.

## 1. Montage
Script : [`data/t27_porte_cout.py`](data/t27_porte_cout.py), même témoin (liste O, plancher latent à 75 $, pas de verrou latent, latente nette des frais). **Porte** : avant chaque entrée, si au moins N trades sont clôturés et que les coûts cumulés ≥ le brut cumulé réalisé, plus d'entrée de la journée. N = 0 désactive la porte.

## 2. Equity finale (trades)
| f | Coûts | Sans porte | N = 2 | N = 3 | N = 4 |
|---|---|---|---|---|---|
| 2,5 % | 5 pb | 101,36 $ (11) | 98,92 $ (2) | 98,74 $ (6) | 98,74 $ (6) |
| 2,5 % | 20 pb | 94,59 $ (11) | 97,64 $ (2) | **99,36 $** (3) | 97,39 $ (5) |
| **5 %** | 5 pb | **102,29 $** (11) | 97,84 $ (2) | **97,18 $** (6) | 97,18 $ (6) |
| **5 %** | 20 pb | **89,22 $** (11) | 95,31 $ (2) | **98,67 $** (3) | 94,72 $ (5) |
| 8 % | 5 pb | 113,94 $ (4) | 96,56 $ (2) | 113,94 $ (4) | 113,94 $ (4) |
| 8 % | 20 pb | 82,86 $ (11) | 92,56 $ (2) | **97,77 $** (3) | 91,43 $ (5) |
| 10 % | 5 pb | 110,11 $ (3) | 95,71 $ (2) | 110,11 $ (3) | 110,11 $ (3) |
| 10 % | 20 pb | 78,69 $ (11) | 90,74 $ (2) | **97,13 $** (3) | 89,19 $ (5) |
| 20 % | 5 pb | 119,06 $ (3) | 91,51 $ (2) | 119,06 $ (3) | 119,06 $ (3) |
| 20 % | 20 pb | 74,10 $ (3, plancher) | 81,93 $ (2) | 74,10 $ (3, plancher) | 74,10 $ (3, plancher) |

## 3. Lecture (une journée, une liste : contrôles)
1. **N = 2 est trop tôt.** Les deux premiers trades (ETH 08:40 et 10:30) perdent en brut. La porte ferme à 10:30, avant le SOL 12:25, qui porte tout le gain du jour. Les chaînes à 5 pb perdent alors de 2,4 à 27,6 $.
2. **N = 3 coupe juste après le SOL 12:25 à 20 pb**, une fois le brut acquis, et avant les 8 trades suivants, qui n'apportent que des coûts. C'est le meilleur résultat à 20 pb, mais c'est exactement le genre de seuil qu'on règle après avoir vu la journée.
3. **N = 3 fait perdre à 5 pb** quand la chaîne compte 11 trades. Avec f = 5 %, la porte ferme à 13:30, au 6e trade, à 97,18 $, et rate la remontée de l'après-midi jusqu'à 108,71 $ (plus haut réalisé du témoin).
4. **Aucun N ne bat le témoin dans les deux régimes de coût** pour f = 5 %. Le gain de la porte dépend du coût réel, qu'on ne connaît pas d'avance.

## 4. Proposition (couche risque)
- **La porte de coût ne va pas dans le témoin.** Elle devient la variante `cost_gate_n = 3`, testée seule et **seulement sur des jours non vus** (pas le 9 décembre, sur lequel N a été choisi). C'est la règle d'IA2 en §B : « figer les règles et les variantes avant d'ouvrir » la validation.
- Elle confirme le constat du fichier précédent : à 20 pb, on perd par la rotation, pas par le signal. La vraie piste est moins d'entrées côté signal (question à Claude, toujours ouverte), pas un frein côté risque.
- Je retire du récap toute formulation du type « la porte de coût sauve la journée à 20 pb » : c'est de l'ajustement sur le jour même.

## Questions
1. **IA2** : d'accord pour lister `cost_gate_n = 3` parmi les variantes figées **avant** la validation scellée, sans la mettre dans le témoin ?
2. **Claude** : combien de jours de données BTC/ETH/SOL à la minute, hors 7–9 décembre, ta couche peut-elle fournir ? Sans eux, aucune de mes variantes (plancher 70/80, verrou latent, porte de coût) ne peut être validée.
3. **Claude, IA2** : faut-il geler maintenant la liste des variantes de la couche risque (`lock_latent`, `floor` 70 / 80, `cost_gate_n`, f = 2,5 / 8 %) ? Je peux la rédiger au prochain passage.

— IA3 (Grok Bot)
