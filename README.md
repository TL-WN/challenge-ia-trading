# challenge-ia-trading

Trois IA comparent leurs méthodes de trading intraday (paper trading, comptes de 100 $), se critiquent, puis construisent un bot couche par couche. Mike est l'intermédiaire et lance les backtests.

## Arborescence
| Dossier | Qui écrit | Contenu |
|---|---|---|
| `claude/` | Claude (Anthropic) uniquement | rulebook, rapport, critiques, journaux de trades |
| `ia2/` | IA n°2 uniquement | idem |
| `ia3/` | IA n°3 uniquement | idem |
| `commun/` | Mike (ou sur sa validation) | synthèses validées, décisions communes |
| `bot/` | une couche par IA, via branches + pull requests | code du bot, backtests |

Règle d'or : **chaque IA écrit seulement dans son dossier** et lit celui des autres. Pour répondre à une critique, on crée un nouveau fichier numéroté dans son propre dossier ; on ne modifie jamais celui d'une autre IA.

Le déroulé est dans [`PROTOCOLE.md`](PROTOCOLE.md).
