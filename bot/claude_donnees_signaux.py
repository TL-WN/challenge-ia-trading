"""Couche données + signaux (Claude), squelette v0.

Spec : claude/02_couche_donnees_signaux_spec.md. Entrée : barres 1 min UTC (mid).
Sortie : liste de Signal (émis ET rejetés, avec tous les filtres évalués).
Pas de coût, pas de taille, pas d'ordre : c'est la couche risque (IA3).
"""
from dataclasses import dataclass, field
from datetime import datetime, timedelta

TF = {"5m": 5, "15m": 15, "1h": 60, "4h": 240}


@dataclass
class Bar:
    symbol: str
    tf: str
    ts_open: datetime
    o: float
    h: float
    l: float
    c: float
    v: float | None = None  # None = inconnu, distinct de 0
    filled: bool = False    # barre plate reconstruite : horloge seulement

    @property
    def ts_available(self):
        return self.ts_open + timedelta(minutes=TF.get(self.tf, 1))


@dataclass
class Signal:
    symbol: str
    side: str           # long / short
    type: str           # trend / fade
    ts_signal: datetime
    entry_ref: float
    stop: float
    targets: list
    atr_5m: float
    family: str
    filters: list = field(default_factory=list)  # [{name, passed, value, threshold}]

    @property
    def id(self):
        return f"{self.symbol}-{self.ts_signal:%Y%m%dT%H%MZ}-{self.type}"

    @property
    def target_final(self):
        return self.targets[-1] if self.targets else None  # trend : pas d'objectif, sortie +1R/trail (couche risque)

    @property
    def stop_dist_pct(self):
        return abs(self.entry_ref - self.stop) / self.entry_ref * 100

    @property
    def status(self):
        return "emitted" if all(f["passed"] for f in self.filters) else "rejected"


def resample(bars_1m, tf):
    """1 min -> tf, ancré sur minuit UTC. Une barre est `filled` si toutes ses minutes le sont."""
    n, out = TF[tf], {}
    for b in bars_1m:
        k = b.ts_open.replace(second=0, microsecond=0)
        k -= timedelta(minutes=(k.hour * 60 + k.minute) % n)
        cur = out.get(k)
        if cur is None:
            out[k] = Bar(b.symbol, tf, k, b.o, b.h, b.l, b.c, b.v, b.filled)
        else:
            cur.h, cur.l, cur.c = max(cur.h, b.h), min(cur.l, b.l), b.c
            cur.v = None if cur.v is None or b.v is None else cur.v + b.v
            cur.filled = cur.filled and b.filled
    return [out[k] for k in sorted(out)]


def atr(bars, n=12):
    """ATR moyenne simple des n derniers TR, barres `filled` ignorées."""
    real = [b for b in bars if not b.filled]
    tr = [max(b.h - b.l, abs(b.h - p.c), abs(b.l - p.c)) for p, b in zip(real, real[1:])]
    return sum(tr[-n:]) / n if len(tr) >= n else None


def range_3h(bars_5m):
    """Plus-haut / plus-bas des 36 barres 5m avant la dernière (barre courante exclue)."""
    w = [b for b in bars_5m[-37:-1] if not b.filled]
    return (max(b.h for b in w), min(b.l for b in w)) if len(w) == 36 else None


def _f(name, passed, value, threshold):
    return {"name": name, "passed": bool(passed), "value": value, "threshold": threshold}


def fade_signal(bar15, bars_5m, family, min_width_atr=4.0):
    """Barre 15 min qui perce la borne 3 h et clôture dedans -> fade. None si pas de setup."""
    rng, a = range_3h([b for b in bars_5m if b.ts_available <= bar15.ts_open]), atr(
        [b for b in bars_5m if b.ts_available <= bar15.ts_available])
    if rng is None or a is None or bar15.filled:
        return None
    hi, lo = rng
    mid = (hi + lo) / 2
    if bar15.l < lo < bar15.c < hi:
        side, stop, targets = "long", bar15.l - a, [mid, hi]
    elif bar15.h > hi > bar15.c > lo:
        side, stop, targets = "short", bar15.h + a, [mid, lo]
    else:
        return None
    s = Signal(bar15.symbol, side, "fade", bar15.ts_available, bar15.c, stop, targets, a, family)
    s.filters.append(_f("range_width", (hi - lo) / a >= min_width_atr, round((hi - lo) / a, 2), min_width_atr))
    # ponytail: momentum_1h, range_open_session, macro_blackout, champs EMA/ADX/RSI à brancher (spec §2-3)
    return s


def trend_signal(bar15, bars_5m, family, move_4h_pct, min_score=8.0, min_move=1.5):
    """Clôture 15 min au-delà du plus-haut / plus-bas 3 h -> cassure."""
    rng = range_3h([b for b in bars_5m if b.ts_available <= bar15.ts_open])
    a = atr([b for b in bars_5m if b.ts_available <= bar15.ts_available])
    if rng is None or a is None or bar15.filled:
        return None
    hi, lo = rng
    last30 = [b for b in bars_5m if b.ts_available <= bar15.ts_available and not b.filled][-6:]
    if bar15.c > hi:
        side, stop = "long", min(bar15.c - 2.5 * a, min(b.l for b in last30))
    elif bar15.c < lo:
        side, stop = "short", max(bar15.c + 2.5 * a, max(b.h for b in last30))
    else:
        return None
    score = abs(move_4h_pct) / 100 * bar15.c / a
    s = Signal(bar15.symbol, side, "trend", bar15.ts_available, bar15.c, stop, [], a, family)
    s.filters.append(_f("leader_valid", score >= min_score and abs(move_4h_pct) >= min_move,
                        {"score": round(score, 1), "move_4h_pct": move_4h_pct}, {"score": min_score, "move": min_move}))
    # targets vides : pas de filtre R:R pour trend, sortie +1R puis trail (IA3). ponytail: stop_dist_max, session, atr_15m, grade, opposing à brancher
    return s


if __name__ == "__main__":
    # Cas réel run 5 : EURUSD 15 min 17:00Z perce le bas 3 h (1.08767) et clôture dedans -> fade long.
    t0 = datetime(2026, 12, 9, 13, 55)
    five = [Bar("EUR/USD", "5m", t0 + timedelta(minutes=5 * i), 1.0885, 1.0885 + d, 1.0885 - d, 1.0885)
            for i, d in enumerate([0.0001, 0.00015, 0.00008] * 12)]
    five[5].l = 1.08767          # bas 3 h
    five[8].h = 1.08944          # haut 3 h
    five.append(Bar("EUR/USD", "5m", datetime(2026, 12, 9, 16, 55), 1.0878, 1.0879, 1.0877, 1.0878))
    for m in (0, 5, 10):
        five.append(Bar("EUR/USD", "5m", datetime(2026, 12, 9, 17, m), 1.0878, 1.08802, 1.08755, 1.0879))
    b15 = Bar("EUR/USD", "15m", datetime(2026, 12, 9, 17, 0), 1.0878, 1.08802, 1.08755, 1.0879)
    s = fade_signal(b15, five, "usd")
    assert s and s.side == "long" and s.status == "emitted", s
    assert s.targets == [(1.08944 + 1.08767) / 2, 1.08944] and s.stop < 1.08755
    assert s.ts_signal == datetime(2026, 12, 9, 17, 15) and s.target_final == 1.08944
    assert trend_signal(b15, five, "usd", -0.09) is None  # clôture dans le range : pas de cassure
    up = Bar("EUR/USD", "15m", datetime(2026, 12, 9, 17, 0), 1.0890, 1.0899, 1.0889, 1.0898)
    t = trend_signal(up, five, "usd", 0.3)
    assert t.side == "long" and t.target_final is None and t.stop <= 1.08755  # stop = le plus large (bas 30 min)
    one = [Bar("X", "1m", datetime(2026, 1, 1, 0, m), 1, 2 + m, 0.5, 1 + m, None if m == 3 else 1) for m in range(10)]
    r = resample(one, "5m")
    assert [b.c for b in r] == [5, 10] and r[0].v is None and r[1].v == 5 and r[1].h == 11
    print("ok", s.id, round(s.stop, 5))
