#!/usr/bin/env python3
"""lev100 sprint ledger -- SIMULATION ONLY on live prices. No orders are ever sent anywhere.
State: state.json   Closed trades: trades.csv   Event log (opens/closes/marks): events.jsonl

Commands
  ledger.py status                          equity, margin, positions (marks to market first)
  ledger.py mark                            check stops/targets since last check (tick log + bars + live quote), margin call, print JSON events
  ledger.py open SYM long|short --stop P --target P (--risk-pct 12 | --risk-usd 12) [--lev N] [--notional USD] [--note TXT] [--force]
  ledger.py close ID|SYM [--reason TXT]     close at market (adverse half-spread)
  ledger.py move ID --stop P [--target P]   move stop (e.g. breakeven/trail); stop may only be tightened unless --force
  ledger.py list                            closed trades + totals
  ledger.py init                            (re)create state with $100 -- refuses if state exists unless --reset

Model: units base-currency; margin = notional/leverage (<= 100); sum(margin) <= equity; stop-risk includes entry cost + stop slippage.
Costs per side (adverse): see COST. Stop fills = stop -/+ (half spread + equal extra slippage); gaps fill at the worse of stop and the observed price.
Target fills = target -/+ half spread (conservative). If stop and target are both crossed in the same observation, the stop wins.
Margin call: equity <= 20% of used margin -> liquidate everything at current marks.
"""
import json, os, sys, csv, time, math, argparse, datetime as dt
from zoneinfo import ZoneInfo
import prices as P
PAR = ZoneInfo('Europe/Paris'); HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, 'state.json'); TRADES = os.path.join(HERE, 'trades.csv'); EVENTS = os.path.join(HERE, 'events.jsonl'); TICKS = os.path.join(HERE, 'ticks.jsonl')
START_EQ = 100.0; MAX_LEV = 100; MAX_POS = 3; MAX_TOTAL_RISK = 0.30; MAX_RISK_PCT = 0.15; MIN_RR = 2.0; MARGIN_CALL = 0.20
# RUN 2 window: Tue 8 Dec 2026, 00:00 -> 08:00 Paris. No new entries after 07:30, flat at 07:55.
RUN_START = (0, 0); NO_ENTRY_AFTER = (7, 30); FLAT_AT = (7, 55); RUN_END = (8, 0); ETF_LAST_ENTRY = (21, 30); ETF_FLAT = (21, 55)
LOCK_AT = 200.0; HARD_FLOOR = 50.0   # equity >= 200 -> lock (close all, stop); equity <= 50 -> hard stop (close all, stop)
MIN_MEANINGFUL_RISK = 0.08           # warn when a trade risks < 8% of equity (run 1 lesson: 4% trades can't move x2)
# half-spread per side (price units, or fraction for pct) -- spread = 2x. FX 1-2 pip spreads, gold 0.3, oil 0.03, crypto 0.05%, ETF 0.02%
COST = {'EURUSD':('abs',0.00008),'GBPUSD':('abs',0.00010),'USDJPY':('abs',0.008),'AUDUSD':('abs',0.00010),'USDCAD':('abs',0.00012),'USDCHF':('abs',0.00012),
        'XAUUSD':('abs',0.15),'XAGUSD':('abs',0.02),'WTI':('abs',0.015),'BRENT':('abs',0.015),
        'BTC':('pct',0.00025),'ETH':('pct',0.0003),'SOL':('pct',0.0005),
        'AUDJPY':('abs',0.010),'EURJPY':('abs',0.010),'GBPJPY':('abs',0.018),'NZDJPY':('abs',0.012),'CADJPY':('abs',0.008),'NZDUSD':('abs',0.00008),
        'SPY':('pct',0.0001),'QQQ':('pct',0.0001),'IWM':('pct',0.0001),'GLD':('pct',0.0001),'USO':('pct',0.0001),'TLT':('pct',0.0001),'DIA':('pct',0.0001)}
USD_QUOTE_INVERSE = {'USDJPY','USDCAD','USDCHF','AUDJPY','EURJPY','GBPJPY','NZDJPY','CADJPY'}   # quote ccy != USD: units are USD notional, P&L converted at exit rate
def half(sym, px): k, v = COST[sym]; return v if k == 'abs' else v * px
def now_ts(): return time.time()
def pstr(t): return dt.datetime.fromtimestamp(t, PAR).strftime('%Y-%m-%d %H:%M:%S')
def hm(): n = dt.datetime.now(PAR); return (n.hour, n.minute)
def load(): return json.load(open(STATE))
def save(s): json.dump(s, open(STATE + '.tmp', 'w'), indent=1); os.replace(STATE + '.tmp', STATE)
def log(ev): ev['ts'] = round(now_ts(), 1); ev['paris'] = pstr(now_ts()); open(EVENTS, 'a').write(json.dumps(ev) + '\n')
def dp(sym, x): return P.dp(sym, x)

def pnl_usd(p, exit_px):
    d = 1 if p['side'] == 'long' else -1
    if p['sym'] in USD_QUOTE_INVERSE: return p['units'] * (exit_px - p['entry']) * d / exit_px
    return p['units'] * (exit_px - p['entry']) * d
def notional_of(sym, units, px): return units if sym in USD_QUOTE_INVERSE else units * px
def units_from_notional(sym, notional, px): return notional if sym in USD_QUOTE_INVERSE else notional / px
def exit_fill_cost_px(p, ref):  # price after adverse half-spread when closing at 'ref'
    h = half(p['sym'], ref); return ref - h if p['side'] == 'long' else ref + h
def liq_px(p, mid): return exit_fill_cost_px(p, mid)

def unrealized(s, quotes):
    tot = 0.0
    for p in s['positions']: tot += pnl_usd(p, liq_px(p, quotes[p['sym']]))
    return tot
def used_margin(s): return sum(p['margin'] for p in s['positions'])
def equity(s, quotes): return s['cash'] + unrealized(s, quotes)

def get_quotes(syms):
    out = {}
    for sym in syms:
        q = P.quote(sym); out[sym] = q['price']
        if q['age'] > 180 and sym not in P.CB: print(f'WARNING {sym} quote age {q["age"]}s src={q["src"]}', file=sys.stderr)
    return out

def observations(sym, since):
    """list of (ts, low, high, first_price) from tick log + 5m bars (bars starting after 'since') sorted by ts."""
    obs = []
    try:
        with open(TICKS) as f:
            for line in f:
                try: j = json.loads(line)
                except Exception: continue
                if j['t'] <= since: continue
                v = j['p'].get(sym)
                if v: obs.append((j['t'], v[0], v[1], v[2]))   # bid, ask, mid
    except FileNotFoundError: pass
    tick_obs = [(t, min(b, a, m), max(b, a, m), m) for t, b, a, m in obs]
    bar_obs = []
    try:
        for b in P.bars(sym, '5m', 400):
            if b['ts'] >= since: bar_obs.append((b['ts'], b['l'], b['h'], b['o']))
    except Exception: pass
    allo = sorted(tick_obs + bar_obs); return allo

def ensure_sane(sym, side, entry, stop, target):
    if side == 'long' and not (stop < entry < target): return 'long needs stop < entry < target'
    if side == 'short' and not (target < entry < stop): return 'short needs target < entry < stop'

def do_close(s, p, ref_px, reason, kind, fill_px=None, ts=None):
    fill = fill_px if fill_px is not None else exit_fill_cost_px(p, ref_px)
    pnl = pnl_usd(p, fill); eq_before = s['cash'] + 0.0  # cash excludes unrealized of this position
    s['cash'] += pnl; s['realized'] += pnl; s['n_closed'] = s.get('n_closed', 0) + 1
    s['positions'] = [x for x in s['positions'] if x['id'] != p['id']]
    eq_after = s['cash'] + 0.0
    row = dict(id=p['id'], sym=p['sym'], side=p['side'], units=round(p['units'], 6), notional=round(p['notional'], 2), lev=p['lev'], margin=round(p['margin'], 2),
               open_paris=pstr(p['opened']), entry=p['entry'], stop=p['stop0'], target=p['target'], close_paris=pstr(ts or now_ts()), exit=round(fill, 6), kind=kind, reason=reason,
               pnl_usd=round(pnl, 2), pnl_pct_equity=round(pnl / p['equity_at_open'] * 100, 2), pnl_pct_margin=round(pnl / p['margin'] * 100, 1),
               realized_total=round(s['realized'], 2), equity_after=round(eq_after, 2))
    new = not os.path.exists(TRADES)
    with open(TRADES, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row)); 
        if new: w.writeheader()
        w.writerow(row)
    s['last_close'] = {'sym': p['sym'], 'ts': ts or now_ts(), 'kind': kind}
    log(dict(event='CLOSE', **row)); return row

def mark(s, verbose=True):
    """Apply stop/target/margin-call logic; returns list of close rows."""
    events = []
    if not s['positions']:
        if not s.get('locked') and (s['cash'] >= LOCK_AT or s['cash'] <= HARD_FLOOR):
            s['locked'] = True; s['lock_reason'] = 'target $200 reached' if s['cash'] >= LOCK_AT else 'hard floor $50'
            log(dict(event='LOCK' if s['cash'] >= LOCK_AT else 'HARD_FLOOR', equity=round(s['cash'], 2)))
        s['last_check'] = now_ts(); save(s); return events
    q = get_quotes({p['sym'] for p in s['positions']})
    for p in list(s['positions']):
        since = max(p['last_check'], p['opened']); sym = p['sym']; hit = None
        long = p['side'] == 'long'
        for ts, lo, hi, ref in observations(sym, since):
            # gap/cross checks
            if long and lo <= p['stop']:
                worst = min(p['stop'], ref) if ref < p['stop'] else p['stop']
                fill = worst - 2 * half(sym, worst); hit = ('STOP', fill, ts); break
            if (not long) and hi >= p['stop']:
                worst = max(p['stop'], ref) if ref > p['stop'] else p['stop']
                fill = worst + 2 * half(sym, worst); hit = ('STOP', fill, ts); break
            if long and hi >= p['target']:
                fill = p['target'] - half(sym, p['target']); hit = ('TARGET', fill, ts); break
            if (not long) and lo <= p['target']:
                fill = p['target'] + half(sym, p['target']); hit = ('TARGET', fill, ts); break
        if not hit:  # live quote itself
            px = q[sym]
            if long and px <= p['stop']: hit = ('STOP', min(px, p['stop']) - 2 * half(sym, px), now_ts())
            elif (not long) and px >= p['stop']: hit = ('STOP', max(px, p['stop']) + 2 * half(sym, px), now_ts())
            elif long and px >= p['target']: hit = ('TARGET', p['target'] - half(sym, px), now_ts())
            elif (not long) and px <= p['target']: hit = ('TARGET', p['target'] + half(sym, px), now_ts())
        if hit:
            kind, fill, ts = hit
            events.append(do_close(s, p, None, f'{kind.lower()} hit', kind, fill_px=fill, ts=ts))
        else: p['last_check'] = now_ts()
    # forced flat / ETF close / margin call
    h, m = hm(); hhmm = (h, m)
    for p in list(s['positions']):
        if FLAT_AT <= hhmm < (22, 0):   # run 2: flat from 07:55; stays flat through the day (window ends 08:00)
            events.append(do_close(s, p, q[p['sym']], 'time flat rule (07:55 Paris)', 'TIME'))
    if s['positions']:
        eq = equity(s, q); um = used_margin(s)
        if um > 0 and eq <= MARGIN_CALL * um:
            for p in list(s['positions']): events.append(do_close(s, p, q[p['sym']], f'MARGIN CALL equity {eq:.2f} <= 20% of margin {um:.2f}', 'MARGIN_CALL'))
    # run 2: lock at $200 / hard floor $50 (equity incl. unrealized)
    if not s.get('locked'):
        qq = dict(q)
        for p in s['positions']:
            if p['sym'] not in qq: qq[p['sym']] = P.quote(p['sym'])['price']
        eq = equity(s, qq)
        if eq >= LOCK_AT:
            for p in list(s['positions']): events.append(do_close(s, p, qq[p['sym']], f'LOCK: equity {eq:.2f} >= $200 target', 'LOCK'))
            s['locked'] = True; s['lock_reason'] = 'target $200 reached'; log(dict(event='LOCK', equity=round(s['cash'], 2)))
        elif s['positions'] and eq <= HARD_FLOOR:
            for p in list(s['positions']): events.append(do_close(s, p, qq[p['sym']], f'HARD FLOOR: equity {eq:.2f} <= $50', 'HARD_FLOOR'))
            s['locked'] = True; s['lock_reason'] = 'hard floor $50'; log(dict(event='HARD_FLOOR', equity=round(s['cash'], 2)))
    s['last_check'] = now_ts(); save(s); return events

def show(s, q=None):
    q = q or (get_quotes({p['sym'] for p in s['positions']}) if s['positions'] else {})
    eq = equity(s, q); um = used_margin(s); unr = unrealized(s, q)
    print(f"EQUITY ${eq:.2f}  (cash ${s['cash']:.2f} + unrealized ${unr:+.2f})  realized ${s['realized']:+.2f}  start ${START_EQ:.0f} target ${2*START_EQ:.0f}  progress {(eq-START_EQ)/START_EQ*100:+.1f}%")
    print(f"margin used ${um:.2f}  free ${eq-um:.2f}  open {len(s['positions'])}/{MAX_POS}  closed trades {s.get('n_closed', 0)}  paris {pstr(now_ts())}" + (f"  LOCKED ({s.get('lock_reason')})" if s.get('locked') else ''))
    tr = sum(cur_risk(p) for p in s['positions'])
    print(f"open stop-risk now ${tr:.2f} ({tr/eq*100:.1f}% eq; cap 30%)  max notional at 100:1 on free margin ${max(0, eq-um)*MAX_LEV:,.0f}")
    for p in s['positions']:
        px = q[p['sym']]; u = pnl_usd(p, liq_px(p, px)); risk = p['risk_usd']
        cr = cur_risk(p)
        print(f"  #{p['id']} {p['sym']} {p['side']} entry {dp(p['sym'], p['entry'])} now {dp(p['sym'], px)} stop {dp(p['sym'], p['stop'])} tgt {dp(p['sym'], p['target'])} lev {p['lev']}:1 notional ${p['notional']:.0f} margin ${p['margin']:.2f} riskAtStop ${risk:.2f} (now ${cr:.2f}) uPnL ${u:+.2f} ({u/risk:+.2f}R) opened {pstr(p['opened'])[11:16]}")
def init(reset=False):
    if os.path.exists(STATE) and not reset: sys.exit('state exists; use --reset to wipe')
    s = dict(start=now_ts(), start_paris=pstr(now_ts()), cash=START_EQ, realized=0.0, positions=[], next_id=1, last_check=now_ts(), n_closed=0, locked=False)
    save(s); log(dict(event='INIT', equity=START_EQ)); return s

def cur_risk(p):
    """$ lost if the CURRENT stop is hit (incl. modelled stop slippage); 0 if the stop locks a profit (breakeven or better)."""
    sym = p['sym']; hf = half(sym, p['stop'])
    sf = p['stop'] - 2 * hf if p['side'] == 'long' else p['stop'] + 2 * hf
    return max(0.0, -pnl_usd(p, sf))

def cmd_open(a, s):
    sym = a.sym.upper(); side = a.side
    if sym not in COST: sys.exit(f'unknown symbol {sym}')
    errs = []
    if s.get('locked') and not a.force: errs.append(f"sprint locked: {s.get('lock_reason', 'target reached / trading stopped')}")
    h = hm()
    if not (RUN_START <= h < NO_ENTRY_AFTER): errs.append('no new entries outside 00:00-07:30 Paris (run 2: cutoff 07:30, flat 07:55)')
    if sym in P.ETFS and (h >= ETF_LAST_ENTRY or h < (15, 35)): errs.append('ETF entries only 15:35-21:30 Paris (regular session)')
    if len(s['positions']) >= MAX_POS: errs.append(f'max {MAX_POS} open positions')
    same = [p for p in s['positions'] if p['sym'] == sym]
    if same and not a.pyramid: errs.append(f'already have an open {sym} (use --pyramid to add to a winner whose stop is at breakeven or better)')
    if same and a.pyramid:
        for p in same:
            be = p['stop'] >= p['entry'] if p['side'] == 'long' else p['stop'] <= p['entry']
            if p['side'] != side: errs.append(f'pyramid must be in the same direction as open #{p["id"]}')
            if not be: errs.append(f'pyramid refused: open #{p["id"]} stop {p["stop"]} is not yet at breakeven ({p["entry"]})')
    mk = P.quote(sym)
    if mk['age'] > 120 and sym not in P.CB: errs.append(f'quote stale/delayed ({mk["age"]}s, {mk["src"]}) - not tradable')
    fz = P.tick_frozen_secs(sym)
    if fz is not None and fz > 300: print(f'WARNING {sym} price unchanged in the tick log for {fz}s (> 300s): possible frozen feed - check a second source (gold: gold-api.com) before trusting this entry')
    if not P.market_open(sym): errs.append(f'{sym} market closed')
    ev = events_today(); 
    for t0, t1, name in ev:
        if t0 - 300 <= now_ts() <= t1: errs.append(f'inside blackout for {name}')
    px = mk['price']; hf = half(sym, px); entry = round(px + hf if side == 'long' else px - hf, 6)
    stop = float(a.stop); target = float(a.target)
    e = ensure_sane(sym, side, entry, stop, target)
    if e: errs.append(e)
    # equity incl unrealized
    q = get_quotes({p['sym'] for p in s['positions']}) if s['positions'] else {}
    eq = equity(s, q)
    stop_fill = stop - 2 * hf if side == 'long' else stop + 2 * hf    # modelled loss includes stop slippage
    loss_per_unit = abs(entry - stop_fill); rew_per_unit = abs(target - hf * (1 if side == 'long' else -1) - entry) if True else 0
    rew_per_unit = (target - hf - entry) if side == 'long' else (entry - (target + hf))
    rr = rew_per_unit / loss_per_unit if loss_per_unit > 0 else 0
    if rr < MIN_RR and not a.force: errs.append(f'reward:risk after costs {rr:.2f} < {MIN_RR}')
    risk_usd = a.risk_usd if a.risk_usd else eq * a.risk_pct / 100
    # run 2 drawdown ladder: >= $90 -> 15%/trade, $70-90 -> 12%, $50-70 -> 10%, <= $50 -> hard stop (no entries)
    capf = 0.15 if eq >= 90 else (0.12 if eq >= 70 else 0.10)
    cap = capf * eq
    if eq <= HARD_FLOOR and not a.force: errs.append(f'equity ${eq:.2f} <= hard floor $50: stop trading')
    if risk_usd > cap * 1.0001 and not a.force: errs.append(f'risk ${risk_usd:.2f} > cap ${cap:.2f} ({capf*100:.0f}% of equity, drawdown ladder)')
    tot_risk = sum(cur_risk(p) for p in s['positions']) + risk_usd   # current stop (after BE/trail moves), not the initial one
    if tot_risk > MAX_TOTAL_RISK * eq * 1.0001 and not a.force: errs.append(f'total stop-risk ${tot_risk:.2f} > 30% of equity ${MAX_TOTAL_RISK*eq:.2f}')
    if a.notional: notional = float(a.notional)
    else:
        # loss fraction of notional: loss_per_unit / entry (units convert: for USD-quote-inverse, loss fraction of USD notional = |dx|/exit)
        if sym in USD_QUOTE_INVERSE: frac = loss_per_unit / stop_fill
        else: frac = loss_per_unit / entry
        notional = risk_usd / frac
    free = eq - used_margin(s)
    if a.fit and not a.notional:
        mx = free * a.fit * MAX_LEV
        if notional > mx:
            print(f'--fit: size cut from ${notional:.0f} to ${mx:.0f} notional (100:1 on {a.fit*100:.0f}% of free margin); risk drops from ${risk_usd:.2f} to ${risk_usd*mx/notional:.2f}')
            risk_usd *= mx / notional; notional = mx
    units = units_from_notional(sym, notional, entry)
    lev = a.lev or MAX_LEV   # default: max leverage = minimum margin tied up (leverage does not change P&L; it only frees margin / keeps the margin call far away)
    if lev > MAX_LEV: errs.append(f'needs leverage {lev}:1 > {MAX_LEV}:1 (notional ${notional:.0f}, free margin ${free:.2f}) - shrink size or pick a wider-margin trade')
    margin = notional / min(lev, MAX_LEV)
    if margin > free + 1e-9: errs.append(f'margin ${margin:.2f} > free margin ${free:.2f}')
    if errs:
        print('REJECTED:'); [print(' -', x) for x in errs]
        if not a.force: sys.exit(2)
    pid = s['next_id']; s['next_id'] += 1
    risk_real = loss_per_unit * units if sym not in USD_QUOTE_INVERSE else units * loss_per_unit / stop_fill
    p = dict(id=pid, sym=sym, side=side, units=units, notional=notional_of(sym, units, entry), lev=lev, margin=margin, entry=entry, stop=stop, stop0=stop, target=target,
             opened=now_ts(), last_check=now_ts(), risk_usd=risk_real, equity_at_open=eq, note=a.note or '', mid_at_open=px)
    s['positions'].append(p); save(s)
    log(dict(event='OPEN', id=pid, sym=sym, side=side, entry=entry, mid=px, stop=stop, target=target, lev=lev, notional=p['notional'], margin=margin, risk_usd=risk_real, rr=round(rr, 2), equity=eq, note=a.note))
    if risk_real < MIN_MEANINGFUL_RISK * eq:
        print(f'NOTE: risk ${risk_real:.2f} is only {risk_real/eq*100:.1f}% of equity (< 8%): too small to move an x2 objective. Rulebook: skip such trades unless it is a pyramid add.')
    print(f"OPENED #{pid} {sym} {side} @ {dp(sym, entry)} (mid {dp(sym, px)}, cost {dp(sym, hf)}) stop {dp(sym, stop)} target {dp(sym, target)} | lev {lev}:1 notional ${p['notional']:.2f} margin ${margin:.2f} | risk at stop ${risk_real:.2f} ({risk_real/eq*100:.1f}% eq) | R:R {rr:.2f}")

def events_today():
    f = os.path.join(HERE, 'events_blackout.json')
    if not os.path.exists(f): return []
    out = []
    for e in json.load(open(f)):   # {"paris":"YYYY-MM-DD HH:MM","name":"..","minutes_after":N}
        t = dt.datetime.strptime(e['paris'], '%Y-%m-%d %H:%M').replace(tzinfo=PAR).timestamp()
        out.append((t, t + 60 * e.get('minutes_after', 5), e['name']))
    return out

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    sp.add_parser('status'); sp.add_parser('mark'); sp.add_parser('list')
    z = sp.add_parser('size', help='sizing calculator: max risk at 100:1 for a stop, and notional/margin for a target risk %'); z.add_argument('sym'); z.add_argument('side', choices=['long', 'short']); z.add_argument('--stop', type=float, required=True); z.add_argument('--target', type=float); z.add_argument('--risk-pct', type=float, default=15.0)
    i = sp.add_parser('init'); i.add_argument('--reset', action='store_true')
    o = sp.add_parser('open'); o.add_argument('sym'); o.add_argument('side', choices=['long', 'short']); o.add_argument('--stop', required=True); o.add_argument('--target', required=True)
    o.add_argument('--risk-pct', type=float, default=12.0); o.add_argument('--risk-usd', type=float); o.add_argument('--lev', type=int); o.add_argument('--notional'); o.add_argument('--note'); o.add_argument('--force', action='store_true'); o.add_argument('--pyramid', action='store_true', help='add to an existing position on the same symbol (only if its stop is at breakeven or better)'); o.add_argument('--fit', type=float, nargs='?', const=0.5, help='shrink size so margin <= FIT x free margin (default 0.5) at <=100:1')
    c = sp.add_parser('close'); c.add_argument('ref'); c.add_argument('--reason', default='manual close')
    m = sp.add_parser('move'); m.add_argument('id', type=int); m.add_argument('--stop', type=float); m.add_argument('--target', type=float); m.add_argument('--force', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'init': init(a.reset); print('state ready'); return
    s = load()
    if a.cmd == 'size':
        sym = a.sym.upper(); mk = P.quote(sym); px = mk['price']; hf = half(sym, px)
        entry = px + hf if a.side == 'long' else px - hf
        sf = a.stop - 2 * hf if a.side == 'long' else a.stop + 2 * hf
        frac = abs(entry - sf) / (sf if sym in USD_QUOTE_INVERSE else entry)
        q = get_quotes({p['sym'] for p in s['positions']}) if s['positions'] else {}
        eq = equity(s, q); free = eq - used_margin(s)
        maxnot = free * MAX_LEV
        print(f"{sym} {a.side}: mid {dp(sym, px)} entry~{dp(sym, entry)} stop {dp(sym, a.stop)} -> stop distance incl. costs {frac*1e4:.1f} bp")
        print(f"equity ${eq:.2f}, free margin ${free:.2f} -> max notional at 100:1 ${maxnot:,.0f} -> MAX risk at this stop ${maxnot*frac:.2f} ({maxnot*frac/eq*100:.1f}% of equity)")
        want = eq * a.risk_pct / 100; n = want / frac if frac else 0
        print(f"for {a.risk_pct:.0f}% risk (${want:.2f}): notional ${n:,.0f}, margin at 100:1 ${n/MAX_LEV:.2f} ({n/MAX_LEV/max(free,1e-9)*100:.0f}% of free margin)" + ('  ** NOT POSSIBLE at 100:1: stop too tight -> skip or use a wider structural stop **' if n > maxnot else ''))
        if a.target:
            rew = (a.target - hf - entry) if a.side == 'long' else (entry - (a.target + hf))
            print(f"target {dp(sym, a.target)} -> R:R after costs {rew/abs(entry-sf):.2f}")
        fz = P.tick_frozen_secs(sym)
        if fz is not None: print(f"tick-log frozen time: {fz}s" + ('  ** STALE **' if fz > 300 else ''))
        return
    if a.cmd == 'status':
        ev = mark(s); s = load()
        for r in ev: print('CLOSED', json.dumps(r))
        show(s)
    elif a.cmd == 'mark':
        ev = mark(s); s = load()
        print(json.dumps({'closed': ev}, indent=1)); show(s)
        q = {}
    elif a.cmd == 'open': cmd_open(a, s)
    elif a.cmd == 'close':
        ps = [p for p in s['positions'] if str(p['id']) == a.ref or p['sym'] == a.ref.upper()]
        if not ps: sys.exit('no such position')
        p = ps[0]; px = P.quote(p['sym'])['price']
        r = do_close(s, p, px, a.reason, 'MANUAL'); save(s)
        print('CLOSED', json.dumps(r))
    elif a.cmd == 'move':
        p = [p for p in s['positions'] if p['id'] == a.id][0]
        if a.stop is not None:
            tighter = a.stop > p['stop'] if p['side'] == 'long' else a.stop < p['stop']
            if not tighter and not a.force: sys.exit('stop can only be tightened (use --force)')
            p['stop'] = a.stop
        if a.target is not None: p['target'] = a.target
        save(s); log(dict(event='MOVE', id=p['id'], stop=p['stop'], target=p['target'])); print('moved', p['id'], p['stop'], p['target'])
    elif a.cmd == 'list':
        if os.path.exists(TRADES):
            rows = list(csv.DictReader(open(TRADES)))
            for r in rows: print(f"#{r['id']} {r['sym']} {r['side']} {r['open_paris'][11:16]}->{r['close_paris'][11:16]} entry {r['entry']} exit {r['exit']} {r['kind']} P&L ${r['pnl_usd']} ({r['pnl_pct_equity']}% eq, {r['pnl_pct_margin']}% margin) realized {r['realized_total']} equity {r['equity_after']}")
            w = sum(1 for r in rows if float(r['pnl_usd']) > 0); print(f'{len(rows)} closed, {w} winners, realized ${s["realized"]:+.2f}')
        else: print('no closed trades'); 
        show(s)
if __name__ == '__main__': main()
