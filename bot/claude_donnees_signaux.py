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


EXPECTED_FILTERS = {  # filtres attendus par type (accord IA3 0e3e3f0) ; structure_4b en plus si retest fourni
    "fade": ("range_width", "confirm_4a", "climax_4c"),
    "trend": ("leader_valid", "confirm_4a", "climax_4c"),
    "ia2_breakout": ("levels_valid",),
}


def missing_filters(sig):
    """Filtres attendus absents du journal : erreur de la couche signaux, jamais un refus silencieux."""
    have = {f["name"] for f in sig.filters}
    need = EXPECTED_FILTERS.get(sig.type, ()) + (("structure_4b",) if sig.retest_extreme is not None else ())
    return [n for n in need if n not in have]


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
    atr_15m: float | None = None          # tolérance d'entrée d'IA3 (0,5 × ATR15)
    opposing: float | None = None         # niveau de swing 15 min en face, sur 3 h
    opposing_type: str = "none"           # lid (rejeté ≥ 2 fois) / minor / none
    opposing_is_range_edge: bool = False
    opposing_status: str = "insufficient_history"  # found / none_in_window / insufficient_history (IA2)
    opposing_window_bars: int = 0         # barres 15 min valides réellement fouillées (fenêtre déclarée : 12 h)
    grade: str | None = None              # A+ / A / B+ ; None si 4b échoue (formule IA3, c9f5a71)
    retest_extreme: float | None = None   # extrême de la barre de retest clôturée après la cassure (trend)
    b4_status: str = "n/a"                # n/a (fade) / pending_retest / insufficient_history / passed / failed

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


def complete(bars, n):
    """Les n dernières barres sont-elles toutes réelles et consécutives ? (règle des clôtures complètes d'IA2)"""
    w = bars[-n:]
    step = timedelta(minutes=TF.get(w[0].tf, 1)) if w else None
    return (len(w) == n and not any(b.filled for b in w)
            and all(b2.ts_open - b1.ts_open == step for b1, b2 in zip(w, w[1:])))


def range_3h(bars_5m, end):
    """Plus-haut / plus-bas des 36 barres 5m qui se terminent exactement à `end` (ouverture de la barre 15 min).
    None = insufficient_history : barre manquante ou synthétique, y compris au bord droit (IA3 7eb01ca)."""
    w = [b for b in bars_5m if b.ts_available <= end][-36:]
    if not w or w[-1].ts_available != end or not complete(w, 36):
        return None
    return max(b.h for b in w), min(b.l for b in w)


def swings(bars_15m, upto, since=None):
    """Swings 15 min confirmés à `upto` : barre dont l'extrême dépasse les 2 voisines de chaque côté,
    publiée à la clôture de la 2e voisine de droite. Renvoie [(prix, 'high'|'low')]."""
    b = [x for x in bars_15m if x.ts_available <= upto and not x.filled]
    out = []
    for i in range(2, len(b) - 2):
        if since and b[i].ts_open < since:
            continue  # barres d'avant la fenêtre : voisines de gauche seulement (IA3/IA2)
        nb = b[i - 2:i] + b[i + 1:i + 3]
        if all(b[i].h > x.h for x in nb):
            out.append((b[i].h, "high"))
        if all(b[i].l < x.l for x in nb):
            out.append((b[i].l, "low"))
    return out


OPP_WINDOW = 48  # 12 h de barres 15 min


def _opposing(sig, bars_5m, rng):
    """Remplit atr_15m et opposing* (spec §2) : swing le plus proche en face, fenêtre déclarée 12 h."""
    upto = sig.ts_signal
    b15 = resample([b for b in bars_5m if b.ts_available <= upto], "15m")
    sig.atr_15m = atr(b15)
    start = upto - timedelta(hours=12)
    valid = [b for b in b15 if not b.filled]
    win = [b for b in valid if b.ts_open >= start]
    sig.opposing_window_bars = len(win)
    sw = swings(valid[-len(win) - 2:] if win else [], upto, since=start)
    sig.opposing_status = "none_in_window" if len(win) >= OPP_WINDOW else "insufficient_history"
    kind, ahead = ("high", lambda p: p > sig.entry_ref) if sig.side == "long" else ("low", lambda p: p < sig.entry_ref)
    lv = sorted((p for p, k in sw if k == kind and ahead(p)), key=lambda p: abs(p - sig.entry_ref))
    if not lv:
        return
    sig.opposing, tol, sig.opposing_status = lv[0], 0.5 * sig.atr_5m, "found"
    sig.opposing_type = "lid" if sum(abs(p - lv[0]) <= tol for p in lv) >= 2 else "minor"
    sig.opposing_is_range_edge = any(abs(lv[0] - e) <= tol for e in rng)


def ema_side(bars, price, n=20):
    """+1 / -1 selon close vs EMA20 de l'unité ; None si < 3n barres (préchauffage déclaré)."""
    c = [b.c for b in bars if not b.filled]
    if len(c) < 3 * n:
        return None
    e = sum(c[:n]) / n
    for x in c[n:]:
        e += 2 / (n + 1) * (x - e)
    return 1 if c[-1] > e else -1


def adx(bars, n=14):
    """ADX Wilder ; None sans 3n barres réelles (préchauffage)."""
    b = [x for x in bars if not x.filled]
    if len(b) < 3 * n:
        return None
    tr, pdm, mdm = [], [], []
    for p, c in zip(b, b[1:]):
        up, dn = c.h - p.h, p.l - c.l
        pdm.append(up if up > dn and up > 0 else 0.0)
        mdm.append(dn if dn > up and dn > 0 else 0.0)
        tr.append(max(c.h - c.l, abs(c.h - p.c), abs(c.l - p.c)))
    def wilder(x):
        out = [sum(x[:n])]
        for v in x[n:]:
            out.append(out[-1] - out[-1] / n + v)
        return out
    atr_, p_, m_ = wilder(tr), wilder(pdm), wilder(mdm)
    dx = [100 * abs(pp - mm) / (pp + mm) if pp + mm else 0.0 for pp, mm, t in zip(p_, m_, atr_)]
    a = sum(dx[:n]) / n
    for v in dx[n:]:
        a = (a * (n - 1) + v) / n
    return a


def regime_ia3(bars_5m, upto):
    """Régime d'IA3 (S1–S3) : TREND si ADX15 ≥ 22 et EMA20 15 min / 1 h du même côté ; RANGE si ADX15 < 18 ; sinon NEUTRAL.
    None si préchauffage insuffisant. ponytail: la branche « ≥ 3 swings alternés sur 2 h » de S2 n'est pas codée."""
    av = [b for b in bars_5m if b.ts_available <= upto]
    b15, b1h = resample(av, "15m"), resample(av, "1h")
    a, s15, s1h = adx(b15), ema_side(b15, 0), ema_side(b1h, 0)
    if a is None:
        return None
    if a >= 22 and s15 is not None and s15 == s1h:
        return "TREND"
    return "RANGE" if a < 18 else "NEUTRAL"


def check_4a(bar, prev, side):
    """4a d'IA3 (E2) : barre de rejet (mèche ≥ 50 % de la barre, clôture dans le tiers extérieur)
    ou clôture englobante au-delà de l'extrême de la barre précédente."""
    rng = bar.h - bar.l
    if rng <= 0:
        return False
    if side == "long":
        rej = (min(bar.o, bar.c) - bar.l) / rng >= 0.5 and (bar.c - bar.l) / rng >= 2 / 3
        eng = prev is not None and bar.c > prev.h
    else:
        rej = (bar.h - max(bar.o, bar.c)) / rng >= 0.5 and (bar.h - bar.c) / rng >= 2 / 3
        eng = prev is not None and bar.c < prev.l
    return rej or eng


def grade(sig, bars_5m, events=(), min_gap_bp=3.0, bar15=None):
    """Formule IA3 (c9f5a71) + 4b proposé par IA3 (2f670a6). Écrit sig.grade et le filtre structure_4b."""
    upto, d = sig.ts_signal, (1 if sig.side == "long" else -1)
    sig.grade = None  # idempotent : un rappel (après retest) repart de zéro
    if any(f["name"] in ("confirm_4a", "climax_4c") and not f["passed"] for f in sig.filters):
        return sig  # 4a/4c déjà échoués : jamais de grade, même rappelé sans bar15 (IA3 9cc0ebf)
    redo = ("structure_4b",) + (("confirm_4a", "climax_4c") if bar15 is not None else ())  # 4a/4c réussis gardés sans bar15
    sig.filters = [f for f in sig.filters if f["name"] not in redo]
    av = [b for b in bars_5m if b.ts_available <= upto]
    tf = {k: resample(av, k) for k in ("15m", "1h", "4h")}
    if sig.type == "trend":  # 4b sur le retest (IA3 d9abff3) ; sans retest, variante « entrée sur cassure »
        kind = "low" if d == 1 else "high"
        prev = [p for p, k in swings(tf["15m"], upto) if k == kind]
        if sig.retest_extreme is None:
            sig.b4_status = "pending_retest"
        elif not prev:
            sig.b4_status = "insufficient_history"
        else:
            gap = (sig.retest_extreme - prev[-1]) * d / sig.entry_ref * 1e4
            sig.b4_status = "passed" if gap >= min_gap_bp else "failed"
            sig.filters.append(_f("structure_4b", sig.b4_status == "passed", round(gap, 1), min_gap_bp))
            if sig.b4_status == "failed":
                return sig
    if bar15 is not None:  # 4a et 4c d'IA3 (E2, E5) sur la barre 15 min du signal
        prev = [b for b in tf["15m"] if b.ts_open < bar15.ts_open and not b.filled]
        a15 = atr([b for b in tf["15m"] if b.ts_open < bar15.ts_open])
        ok4a = check_4a(bar15, prev[-1] if prev else None, sig.side)
        rng = bar15.h - bar15.l
        ok4c = a15 is not None and rng <= 1.5 * a15  # ATR15 inconnu -> 4c non réussi (IA3 9cc0ebf)
        sig.filters.append(_f("confirm_4a", ok4a, None, "rejet ≥ 50 % + tiers extérieur, ou clôture englobante"))
        sig.filters.append(_f("climax_4c", ok4c, None if a15 is None else round(rng / a15, 2), 1.5))
        if not (ok4a and ok4c):
            return sig
    side = {k: ema_side(v, sig.entry_ref) for k, v in tf.items()}
    r = abs(sig.entry_ref - sig.stop)
    near_event = any(abs((e - upto).total_seconds()) <= 1800 for e in events)
    if (sig.type == "trend" and all(side[k] == d for k in side) and sig.opposing_status == "found"
            and abs(sig.opposing - sig.entry_ref) >= 2 * r and not near_event):
        sig.grade = "A+"
    elif side["15m"] == d and side["1h"] == d:
        sig.grade = "A"
    else:
        sig.grade = "B+"
    # ponytail: 4a/4c d'IA3 non codés ; variante « none_in_window vaut A+ » à tester à part (IA2)
    if any(not f["passed"] for f in sig.filters):
        sig.grade = None  # un filtre en échec (leader_valid, range_width…) -> pas de grade (IA3 d326965)
    return sig


def _f(name, passed, value, threshold):
    return {"name": name, "passed": bool(passed), "value": value, "threshold": threshold}


def fade_signal(bar15, bars_5m, family, min_width_atr=4.0, events=()):
    """Barre 15 min qui perce la borne 3 h et clôture dedans -> fade. None si pas de setup."""
    rng, a = range_3h(bars_5m, bar15.ts_open), atr(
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
    _opposing(s, bars_5m, rng)
    s.filters.append(_f("range_width", (hi - lo) / a >= min_width_atr, round((hi - lo) / a, 2), min_width_atr))
    grade(s, bars_5m, events, bar15=bar15)
    # ponytail: momentum_1h, range_open_session, macro_blackout, grade, EMA/ADX/RSI à brancher (spec §2-3)
    return s


def move_4h(bars_5m, upto):
    """Variation 4 h en prix : close de la dernière barre dispo à `upto` moins close de la barre finie 4 h avant.
    None si l'une des deux barres manque (pas d'interpolation)."""
    av = {b.ts_available: b for b in bars_5m if not b.filled}
    now, past = av.get(upto), av.get(upto - timedelta(hours=4))
    return None if now is None or past is None else now.c - past.c


MIN_MOVE_4H = {"crypto": 1.5, "us_indices": 0.5, "etf": 0.5, "usd": 0.25, "fx": 0.25}  # % (mon rulebook, règle 5)


def trend_signal(bar15, bars_5m, family, move_4h_pct=None, min_score=8.0, min_move=None, events=()):
    """Clôture 15 min au-delà du plus-haut / plus-bas 3 h -> cassure.
    score = |Δprix 4 h| / ATR5m (les deux en prix : invariant à l'échelle). move_4h_pct=None -> calculé depuis les barres."""
    rng = range_3h(bars_5m, bar15.ts_open)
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
    _opposing_later = (hi, lo)
    if min_move is None:
        min_move = MIN_MOVE_4H.get(family, 1.5)  # seuil absolu par famille, pas celui de la crypto pour tout
    if move_4h_pct is None:
        d4 = move_4h(bars_5m, bar15.ts_available)
        if d4 is None:
            return None  # insufficient_history : pas de mouvement 4 h mesurable
        move_4h_pct = d4 / (bar15.c - d4) * 100
    score = abs(move_4h_pct) / 100 * bar15.c / a
    s = Signal(bar15.symbol, side, "trend", bar15.ts_available, bar15.c, stop, [], a, family)
    _opposing(s, bars_5m, _opposing_later)
    s.filters.append(_f("leader_valid", score >= min_score and abs(move_4h_pct) >= min_move,
                        {"score": round(score, 1), "move_4h_pct": move_4h_pct}, {"score": min_score, "move": min_move}))
    grade(s, bars_5m, events, bar15=bar15)
    # targets vides : pas de filtre R:R pour trend, sortie +1R puis trail (IA3). ponytail: stop_dist_max, session, grade (formule IA3) à brancher
    return s


def minute_grid(bars_1m, start, end, symbol=None):
    """État de chaque minute de [start, end[ : real / filled / absent. `start`, `end` et les clés sont des ts_open
    (la minute de clé k couvre [k, k+1 min[). Ma couche ne crée jamais de barre : une minute que la source n'a pas
    livrée reste absente (IA3 a4dfb35, 149d149, 54f2851). `symbol` filtre la liste si elle mélange plusieurs symboles."""
    have = {b.ts_open: ("filled" if b.filled else "real") for b in bars_1m if symbol is None or b.symbol == symbol}
    n = int((end - start).total_seconds() // 60)
    return {start + timedelta(minutes=i): have.get(start + timedelta(minutes=i), "absent") for i in range(n)}


def position_path(bars_1m, entry_ts, exit_ts, symbol=None):
    """Chemin d'une position pour la couche risque (IA3 e9c0791, 6ac257a) : une ligne par minute, alignée sur les
    ts_open, de la minute qui contient l'entrée à celle qui contient la sortie. o/h/l/c + état real / filled / absent ;
    `edge` = edge_entry / edge_exit si l'entrée ou la sortie tombe au milieu de cette minute,
    edge_both si les deux tombent dans la même minute, inside sinon."""
    floor = lambda t: t.replace(second=0, microsecond=0)
    start, last = floor(entry_ts), floor(exit_ts)
    end = last + timedelta(minutes=1) if exit_ts != last else last  # sortie pile sur une minute : cette minute exclue
    by = {b.ts_open: b for b in bars_1m if symbol is None or b.symbol == symbol}
    out = []
    for k, st in minute_grid(bars_1m, start, end, symbol).items():
        b = by.get(k)
        e_in, e_out = k == start and entry_ts != start, k == last and exit_ts != last
        edge = "edge_both" if e_in and e_out else "edge_entry" if e_in else "edge_exit" if e_out else "inside"
        out.append({"ts_open": k, "state": st, "edge": edge, "o": b and b.o, "h": b and b.h, "l": b and b.l, "c": b and b.c})
    return out


def single_price_share(bars_1m):
    """Part des minutes où o = h = l = c (source sans mèche intraminute, ex. forex Yahoo). Proche de 1 :
    les mèches et la variante stop_trigger=observation ne sont pas mesurables sur cette source (IA3 5cac788)."""
    real = [b for b in bars_1m if not b.filled]
    return sum(b.o == b.h == b.l == b.c for b in real) / len(real) if real else None


def ia2_breakout(bars_1m, t, family):
    """Cassure d'IA2 (ia2/01_rulebook.md §A2), à l'identique. `t` = heure de clôture de la minute de décision.
    Exige les 121 clôtures réelles de t-120 à t ; range = 61 clôtures de t-70 à t-10 ; long si min(C, C5) > H,
    stop = plus bas de t-10 à t, cible = C + (H - L) ; short en miroir. Coûts et seuil de ratio : couche risque."""
    by = {b.ts_available: b for b in bars_1m if not b.filled}
    need = [t - timedelta(minutes=k) for k in range(120, -1, -1)]
    if any(x not in by for x in need):
        return None  # insufficient_history
    rng = [by[t - timedelta(minutes=k)] for k in range(70, 9, -1)]
    last = [by[t - timedelta(minutes=k)] for k in range(10, -1, -1)]
    H, L = max(b.h for b in rng), min(b.l for b in rng)
    C, C5 = by[t].c, by[t - timedelta(minutes=5)].c
    if min(C, C5) > H:
        side, stop, tgt = "long", min(b.l for b in last), C + (H - L)
    elif max(C, C5) < L:
        side, stop, tgt = "short", max(b.h for b in last), C - (H - L)
    else:
        return None
    s = Signal(by[t].symbol, side, "ia2_breakout", t, C, stop, [tgt], atr([b for b in bars_1m if b.ts_available <= t]) or 0.0, family)
    ok = (stop < C < tgt) if side == "long" else (tgt < C < stop)
    s.filters.append(_f("levels_valid", ok, {"stop": stop, "target": tgt}, "stop et cible du bon côté, sans égalité"))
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
    # fenêtre trouée : une barre 5m manquante -> pas de range, donc pas de signal
    end = b15.ts_open
    holed = five[:10] + five[11:]
    assert range_3h(holed, end) is None and fade_signal(b15, holed, "usd") is None
    # bord droit (cas d'IA3) : la barre 16:55 absente, synthétique, ou plus basse -> pas de fade
    edge = [b for b in five if b.ts_open != datetime(2026, 12, 9, 16, 55)]
    assert range_3h(edge, end) is None and fade_signal(b15, edge, "usd") is None
    syn = [Bar(b.symbol, b.tf, b.ts_open, b.o, b.h, b.l, b.c, b.v, b.ts_open == datetime(2026, 12, 9, 16, 55)) for b in five]
    assert range_3h(syn, end) is None
    low = [Bar(b.symbol, b.tf, b.ts_open, b.o, b.h, 1.08700 if b.ts_open == datetime(2026, 12, 9, 16, 55) else b.l, b.c) for b in five]
    assert range_3h(low, end)[1] == 1.08700 and fade_signal(b15, low, "usd") is None
    # swings : pic isolé confirmé 30 min après sa clôture, pas avant
    sb = [Bar("X", "15m", datetime(2026, 1, 1, 0, 0) + timedelta(minutes=15 * i), 1, h, 0.5, 1) for i, h in enumerate([2, 3, 5, 3, 2])]
    assert swings(sb, sb[-1].ts_available) == [(5, "high")] and swings(sb, sb[-2].ts_available) == []
    assert s.atr_15m is not None and s.opposing_type in ("lid", "minor", "none")
    assert s.grade == "B+" and s.opposing_status == "found" and s.opposing_window_bars < OPP_WINDOW  # EMA sans préchauffage -> B+
    assert t.b4_status == "pending_retest"  # entrée sur cassure : 4b pas encore évaluable
    c4 = [f for f in t.filters if f["name"] == "climax_4c"][0]
    assert not c4["passed"] and c4["value"] > 1.5 and t.grade is None  # barre de cassure = climax (2,1 ATR15) -> pas de grade
    t.retest_extreme = 1.0870
    grade(t, five)
    assert t.grade is None  # rappel sans bar15 après un 4c échoué : pas de grade réécrit
    assert sum(f["name"] == "climax_4c" for f in t.filters) == 1
    from dataclasses import replace
    t2 = replace(t, filters=[], retest_extreme=1.0870)  # même cassure sans 4a/4c évalués : 4b se mesure sur le retest
    grade(t2, five)
    assert t2.b4_status in ("passed", "failed", "insufficient_history")
    assert ema_side([Bar("X", "1h", t0, 1, 1, 1, 1 + i / 100) for i in range(60)], 0) == 1
    # échelle : tous les prix x10 -> même range relatif, même score, même décision (IA2, critique point 2)
    def x10(bs):
        return [Bar(b.symbol, b.tf, b.ts_open, b.o * 10, b.h * 10, b.l * 10, b.c * 10, b.v, b.filled) for b in bs]
    t10 = trend_signal(x10([up])[0], x10(five), "usd", 0.3)
    assert t10.side == t.side and t10.filters[0] == {**t.filters[0], "value": t10.filters[0]["value"]}
    assert t10.filters[0]["value"]["score"] == t.filters[0]["value"]["score"]
    s10 = fade_signal(x10([b15])[0], x10(five), "usd")
    assert s10.status == s.status and abs(s10.stop - s.stop * 10) < 1e-9
    # mouvement 4 h depuis les barres : historique de 3 h seulement -> None, pas de signal inventé
    assert move_4h(five, up.ts_available) is None and trend_signal(up, five, "usd") is None
    # ia2_breakout : 121 minutes, range 60.00-60.10 de t-70 à t-10, puis cassure tenue 5 min
    m0 = datetime(2026, 12, 9, 10, 0)
    ones = []
    for i in range(121):
        px = 60.05 if i < 113 else 60.20 + (i - 113) * 0.01
        ones.append(Bar("SOL/USD", "1m", m0 + timedelta(minutes=i), px, max(px, 60.10 if i == 60 else px) + 0.0, min(px, 60.00 if i == 70 else px), px))
    tt = ones[-1].ts_available
    br = ia2_breakout(ones, tt, "crypto")
    assert br and br.side == "long" and br.status == "emitted" and br.stop == min(b.l for b in ones[-11:])
    assert abs(br.target_final - (br.entry_ref + 0.10)) < 1e-9
    assert ia2_breakout(ones[:60] + ones[61:], tt, "crypto") is None  # une minute absente -> rien
    g = minute_grid(ones[:60] + ones[61:], m0, m0 + timedelta(minutes=121))
    assert g[m0 + timedelta(minutes=60)] == "absent" and g[m0] == "real" and len(g) == 121
    assert minute_grid(ones, m0, m0 + timedelta(minutes=2), symbol="BTC/USD")[m0] == "absent"
    # 4a : rejet long valide, rejet trop court refusé ; ADX/régime : None sans préchauffage
    assert check_4a(b15, None, "long") and not check_4a(Bar("X", "15m", t0, 1.0, 1.01, 0.999, 1.0), None, "long")
    assert regime_ia3(five, b15.ts_available) is None
    assert missing_filters(s) == [] and missing_filters(br) == []
    # rappel sans bar15 : 4a/4c réussis conservés
    s2 = replace(s, filters=list(s.filters))
    grade(s2, five)
    assert [f["name"] for f in s2.filters].count("confirm_4a") == 1 and s2.grade == "B+"
    tf_ = trend_signal(up, five, "usd", 0.3)
    assert [f for f in tf_.filters if f["name"] == "leader_valid"][0]["threshold"]["move"] == 0.25  # seuil forex
    pp = position_path(ones[:60] + ones[61:], m0 + timedelta(minutes=59), m0 + timedelta(minutes=62))
    assert [r["state"] for r in pp] == ["real", "absent", "real"] and pp[1]["c"] is None and pp[0]["c"] == ones[59].c
    pq = position_path(ones, m0 + timedelta(minutes=59, seconds=17), m0 + timedelta(minutes=61, seconds=40))
    pb = position_path(ones, m0 + timedelta(minutes=59, seconds=5), m0 + timedelta(minutes=59, seconds=50))
    assert [r["edge"] for r in pb] == ["edge_both"]
    assert [r["ts_open"].minute for r in pq] == [59, 0, 1] and [r["edge"] for r in pq] == ["edge_entry", "inside", "edge_exit"]
    assert single_price_share(ones) > 0.9 and single_price_share(five) == 0.0
    print("ok", s.id, round(s.stop, 5))
