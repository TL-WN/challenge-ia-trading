#!/usr/bin/env python3
"""lev100 sprint ledger -- SIMULATION ONLY on live prices. No orders are ever sent anywhere.
State: state.json   Closed trades: trades.csv   Event log (opens/closes/marks): events.jsonl

Commands (run 5 / v4: `catchup`, `missed`; open takes --opposing [--opposing-type minor|lid] --swing --retest for trend/event; [--ideal-entry P])
  ledger.py status                          equity, margin, positions (marks to market first)
  ledger.py mark                            check stops/targets since last check (tick log + bars + live quote), margin call, print JSON events
  ledger.py open SYM long|short --stop P --target P --grade B+|A|A+ --type trend|fade|event --confirm "completed bar + retest" [--risk-pct X] [--tp1 P] [--note TXT] [--pyramid] [--reentry TXT] [--force]
  ledger.py partial ID [--pct 50] [--reason TXT]   bank part of a winner at market (stop is then moved to breakeven if it is not already better)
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
START_EQ = 100.0; MAX_LEV = 100; MAX_POS = 3; MAX_TOTAL_RISK = 0.30; MARGIN_CALL = 0.20
# RUN 4 (rulebook v3): Wed 9 Dec 2026 00:00 -> 08:00 Paris (overnight/Asian session). No entries after 07:30; everything flat by 07:55 (and stays flat for the rest of the day).
RUN_DATE = '2026-12-09'   # RUN 5 (rulebook v4): Wed 9 Dec 2026, from setup (~10:45) to midnight. Entries until 23:30, everything flat by 23:55; refuses entries / flattens outside this date.
RUN_START = (10, 45); NO_ENTRY_AFTER = (23, 30); FLAT_AT = (23, 55); RUN_END = (24, 0)
ETF_FIRST_ENTRY = (15, 35); ETF_LAST_ENTRY = (21, 30); ETF_FLAT = (21, 55)            # ETFs: regular session only, flat before the 22:00 close
CASH_LAST_ENTRY = (22, 30); CASH_FLAT = (22, 55)   # FX / gold / oil: no entries after 22:30, flat before the ~23:00 futures break + FX rollover (only crypto trades 22:30-23:30)
CRYPTO = {'BTC', 'ETH', 'SOL'}
LOCK_AT = 110.0; HARD_FLOOR = 50.0   # RUN 4 target is +10%: equity >= 110 -> lock (close all, stop trading for the rest of the run); equity <= 50 -> hard stop (close all, stop)
VETO_RSI_LO = 25; VETO_RSI_HI = 75; VETO_RISK = 0.04   # v3: trend/event continuation INTO an RSI15 extreme (short <25 / long >75) is capped at 4% risk
DAY_SYMS = {'EURUSD','GBPUSD','USDJPY','XAUUSD','BTC','ETH','SOL','AUDJPY','EURJPY','GBPJPY','NZDJPY','CADJPY'}   # v4 R-d: run 5 instruments
MIN_STOP_BP = 10.0   # v4 R-d: structural stop distance (entry to stop, before costs) must be >= 10 bp
MIN_OPP_R = 1.0; OPP_HARD_R = 0.5; OPP_MINOR_RISK = 0.08; GOLD_XCHECK_PTS = 1.2; MAX_CHASE_ATR = 0.5; MIN_SWING_GAP_BP = 3.0               # v3: nearest opposing structure must be >= 1R away; retest must make a lower high / higher low by >= 3 bp
GRADE_RISK = {'B+': 0.08, 'A': 0.10, 'A+': 0.15}   # base risk-at-stop per grade, % of equity (rulebook v2 sizing tiers)
GRADE_ORDER = {'B+': 1, 'A': 2, 'A+': 3}
MIN_RR = {'trend': 1.5, 'fade': 2.0, 'event': 2.0}   # reward:risk to the FINAL target after costs (50% banked at +1R by tp1 partial)
PYRAMID_MAX_RISK = 0.05                              # an add-on may risk at most 5% of equity
TP1_PCT = 0.5                                        # share closed at tp1 (default +1R)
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

def _row(p, frac, fill, reason, kind, ts, s, eq_after):
    units = p['units'] * frac; margin = p['margin'] * frac
    pnl = pnl_usd(dict(p, units=units), fill)
    return pnl, dict(id=p['id'], sym=p['sym'], side=p['side'], units=round(units, 6), notional=round(p['notional'] * frac, 2), lev=p['lev'], margin=round(margin, 2),
               open_paris=pstr(p['opened']), entry=p['entry'], stop=p['stop0'], target=p['target'], close_paris=pstr(ts or now_ts()), exit=round(fill, 6), kind=kind, reason=reason,
               pnl_usd=round(pnl, 2), pnl_pct_equity=round(pnl / p['equity_at_open'] * 100, 2), pnl_pct_margin=round(pnl / margin * 100, 1) if margin else 0,
               realized_total=round(s['realized'] + pnl, 2), equity_after=round(s['cash'] + pnl, 2))

def _write_row(row):
    new = not os.path.exists(TRADES)
    with open(TRADES, 'a', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(row))
        if new: w.writeheader()
        w.writerow(row)

def do_close(s, p, ref_px, reason, kind, fill_px=None, ts=None):
    fill = fill_px if fill_px is not None else exit_fill_cost_px(p, ref_px)
    pnl, row = _row(p, 1.0, fill, reason, kind, ts, s, None)
    s['cash'] += pnl; s['realized'] += pnl; s['n_closed'] = s.get('n_closed', 0) + 1
    s['positions'] = [x for x in s['positions'] if x['id'] != p['id']]
    _write_row(row)
    # consecutive-loser counter (whole position incl. any banked partial); ~0 results leave it unchanged
    net = pnl + p.get('partial_pnl', 0.0)
    if net > 0.005 * p['equity_at_open']: s['streak'] = 0
    elif net < -0.005 * p['equity_at_open']: s['streak'] = s.get('streak', 0) + 1
    s['last_close'] = {'sym': p['sym'], 'side': p['side'], 'ts': ts or now_ts(), 'kind': kind, 'net': round(net, 2)}
    log(dict(event='CLOSE', **row)); return row

def do_partial(s, p, frac, ref_px, reason, kind='PARTIAL', fill_px=None, ts=None, to_be=True):
    """Close 'frac' of position p (stays open). Moves the stop on the remainder to breakeven (entry) when it is not already better."""
    fill = fill_px if fill_px is not None else exit_fill_cost_px(p, ref_px)
    pnl, row = _row(p, frac, fill, reason, kind, ts, s, None)
    s['cash'] += pnl; s['realized'] += pnl
    p['partial_pnl'] = p.get('partial_pnl', 0.0) + pnl
    for k in ('units', 'notional', 'margin', 'risk_usd'): p[k] *= (1 - frac)
    if to_be:
        better = p['stop'] >= p['entry'] if p['side'] == 'long' else p['stop'] <= p['entry']
        if not better: p['stop'] = p['entry']
    _write_row(row); log(dict(event='PARTIAL', **row)); return row

def mark(s, verbose=True):
    """Apply stop/tp1/target/margin-call logic; returns list of close/partial rows."""
    events = []
    if not s['positions']:
        if not s.get('locked') and (s['cash'] >= LOCK_AT or s['cash'] <= HARD_FLOOR):
            s['locked'] = True; s['lock_reason'] = f'target ${LOCK_AT:.0f} reached' if s['cash'] >= LOCK_AT else 'hard floor $50'
            log(dict(event='LOCK' if s['cash'] >= LOCK_AT else 'HARD_FLOOR', equity=round(s['cash'], 2)))
        s['last_check'] = now_ts(); save(s); return events
    q = get_quotes({p['sym'] for p in s['positions']})
    for p in list(s['positions']):
        since = max(p['last_check'], p['opened']); sym = p['sym']; hit = None
        long = p['side'] == 'long'
        def tp1_px(): return p.get('tp1') if (p.get('tp1') and not p.get('tp1_done')) else None
        def do_tp1(ts_):
            fill = p['tp1'] - half(sym, p['tp1']) if long else p['tp1'] + half(sym, p['tp1'])
            events.append(do_partial(s, p, p.get('tp1_pct', TP1_PCT), None, 'tp1 reached: partial banked, stop to breakeven', kind='PARTIAL', fill_px=fill, ts=ts_))
            p['tp1_done'] = True
        for ts, lo, hi, ref in observations(sym, since):
            # gap/cross checks (stop wins when stop and a target are crossed in the same observation)
            if long and lo <= p['stop']:
                worst = min(p['stop'], ref) if ref < p['stop'] else p['stop']
                fill = worst - 2 * half(sym, worst); hit = ('STOP', fill, ts); break
            if (not long) and hi >= p['stop']:
                worst = max(p['stop'], ref) if ref > p['stop'] else p['stop']
                fill = worst + 2 * half(sym, worst); hit = ('STOP', fill, ts); break
            t1 = tp1_px()
            if t1 and ((long and hi >= t1) or ((not long) and lo <= t1)): do_tp1(ts); continue   # new (breakeven) stop applies from the next observation
            if long and hi >= p['target']:
                fill = p['target'] - half(sym, p['target']); hit = ('TARGET', fill, ts); break
            if (not long) and lo <= p['target']:
                fill = p['target'] + half(sym, p['target']); hit = ('TARGET', fill, ts); break
        if not hit:  # live quote itself
            px = q[sym]; t1 = tp1_px()
            if long and px <= p['stop']: hit = ('STOP', min(px, p['stop']) - 2 * half(sym, px), now_ts())
            elif (not long) and px >= p['stop']: hit = ('STOP', max(px, p['stop']) + 2 * half(sym, px), now_ts())
            else:
                if t1 and ((long and px >= t1) or ((not long) and px <= t1)): do_tp1(now_ts())
                if long and px >= p['target']: hit = ('TARGET', p['target'] - half(sym, px), now_ts())
                elif (not long) and px <= p['target']: hit = ('TARGET', p['target'] + half(sym, px), now_ts())
        if hit:
            kind, fill, ts = hit
            events.append(do_close(s, p, None, f'{kind.lower()} hit' + (' (after tp1 partial, at breakeven)' if p.get('tp1_done') and kind == 'STOP' and abs(p['stop'] - p['entry']) < 1e-9 else ''), kind, fill_px=fill, ts=ts))
        else: p['last_check'] = now_ts()
    # v4: pre-event auto-flatten (events_blackout.json entries with "flatten": true): at t0-5min close every position in scope whose stop still risks money
    # (positions already at breakeven or better after tp1 may stay). Filled at the tick-log price at t0-5min (like stops), adverse half-spread.
    for t0, t1, name, only, fl in events_full():
        if not fl or not s['positions']: continue
        tf = t0 - 300
        if tf <= now_ts() <= t1 + 6 * 3600:   # also catches a box sleep through the event: filled at the t0-5min tick price
            for p in list(s['positions']):
                if p['opened'] >= tf: continue
                if (only is None or p['sym'] in only) and (fl == 'all' or cur_risk(p) > 0.005):
                    px = tick_price_at(p['sym'], tf, q.get(p['sym']))
                    events.append(do_close(s, p, px, f'EVENT FLAT before {name}', 'EVENT_FLAT', ts=tf if now_ts() - tf < 3600 else None))
    # forced flat rules: ETFs 21:55, FX/gold/oil 22:55, everything 23:55; stays flat outside the 08:00-24:00 window
    h, m = hm(); hhmm = (h, m)
    for p in list(s['positions']):
        sym = p['sym']
        if hhmm >= FLAT_AT or hhmm < RUN_START or dt.datetime.now(PAR).strftime('%Y-%m-%d') != RUN_DATE: events.append(do_close(s, p, q[sym], 'time flat rule (23:55 Paris, end of run 5)', 'TIME'))
        elif sym in P.ETFS and hhmm >= ETF_FLAT: events.append(do_close(s, p, q[sym], 'ETF flat rule (21:55 Paris, before the 22:00 close)', 'TIME'))
        elif sym not in CRYPTO and sym not in P.ETFS and hhmm >= CASH_FLAT: events.append(do_close(s, p, q[sym], 'FX/gold/oil flat rule (22:55 Paris, before the daily break)', 'TIME'))
    if s['positions']:
        eq = equity(s, q); um = used_margin(s)
        if um > 0 and eq <= MARGIN_CALL * um:
            for p in list(s['positions']): events.append(do_close(s, p, q[p['sym']], f'MARGIN CALL equity {eq:.2f} <= 20% of margin {um:.2f}', 'MARGIN_CALL'))
    # lock at $110 / hard floor $50 (equity incl. unrealized)
    if not s.get('locked'):
        qq = dict(q)
        for p in s['positions']:
            if p['sym'] not in qq: qq[p['sym']] = P.quote(p['sym'])['price']
        eq = equity(s, qq)
        if eq >= LOCK_AT:
            for p in list(s['positions']): events.append(do_close(s, p, qq[p['sym']], f'LOCK: equity {eq:.2f} >= ${LOCK_AT:.0f} target', 'LOCK'))
            s['locked'] = True; s['lock_reason'] = f'target ${LOCK_AT:.0f} reached'; log(dict(event='LOCK', equity=round(s['cash'], 2)))
        elif s['positions'] and eq <= HARD_FLOOR:
            for p in list(s['positions']): events.append(do_close(s, p, qq[p['sym']], f'HARD FLOOR: equity {eq:.2f} <= $50', 'HARD_FLOOR'))
            s['locked'] = True; s['lock_reason'] = 'hard floor $50'; log(dict(event='HARD_FLOOR', equity=round(s['cash'], 2)))
    s['last_check'] = now_ts(); save(s); return events

def show(s, q=None):
    q = q or (get_quotes({p['sym'] for p in s['positions']}) if s['positions'] else {})
    eq = equity(s, q); um = used_margin(s); unr = unrealized(s, q)
    print(f"EQUITY ${eq:.2f}  (cash ${s['cash']:.2f} + unrealized ${unr:+.2f})  realized ${s['realized']:+.2f}  start ${START_EQ:.0f} target ${LOCK_AT:.0f}  progress {(eq-START_EQ)/(LOCK_AT-START_EQ)*100:+.0f}% of the way to ${LOCK_AT:.0f} ({(eq-START_EQ)/START_EQ*100:+.1f}% on $100)")
    print(f"margin used ${um:.2f}  free ${eq-um:.2f}  open {len(s['positions'])}/{MAX_POS}  closed trades {s.get('n_closed', 0)}  paris {pstr(now_ts())}" + (f"  LOCKED ({s.get('lock_reason')})" if s.get('locked') else ''))
    tr = sum(cur_risk(p) for p in s['positions'])
    st = s.get('streak', 0); caps = {g: risk_cap(eq, g, st)[0] * 100 for g in GRADE_RISK}
    print(f"loss streak {st} | max risk now: B+ {caps['B+']:.0f}% (${caps['B+']*eq/100:.2f})  A {caps['A']:.0f}% (${caps['A']*eq/100:.2f})  A+ {caps['A+']:.0f}% (${caps['A+']*eq/100:.2f})" + ('  | only A/A+ allowed' if st >= 3 or eq < 70 else ''))
    print(f"open stop-risk now ${tr:.2f} ({tr/eq*100:.1f}% eq; cap 30%)  max notional at 100:1 on free margin ${max(0, eq-um)*MAX_LEV:,.0f}")
    for p in s['positions']:
        px = q[p['sym']]; u = pnl_usd(p, liq_px(p, px)); risk = p['risk_usd']
        cr = cur_risk(p)
        print(f"  #{p['id']} [{p.get('grade','?')} {p.get('type','?')}{' tp1 done' if p.get('tp1_done') else ' tp1 '+dp(p['sym'], p['tp1']) if p.get('tp1') else ''}] {p['sym']} {p['side']} entry {dp(p['sym'], p['entry'])} now {dp(p['sym'], px)} stop {dp(p['sym'], p['stop'])} tgt {dp(p['sym'], p['target'])} lev {p['lev']}:1 notional ${p['notional']:.0f} margin ${p['margin']:.2f} riskAtStop ${risk:.2f} (now ${cr:.2f}) uPnL ${u:+.2f} ({u/risk:+.2f}R) opened {pstr(p['opened'])[11:16]}")
def init(reset=False):
    if os.path.exists(STATE) and not reset: sys.exit('state exists; use --reset to wipe')
    s = dict(start=now_ts(), start_paris=pstr(now_ts()), cash=START_EQ, realized=0.0, positions=[], next_id=1, last_check=now_ts(), n_closed=0, locked=False, streak=0)
    save(s); log(dict(event='INIT', equity=START_EQ)); return s

def cur_risk(p):
    """$ lost if the CURRENT stop is hit (incl. modelled stop slippage); 0 if the stop locks a profit (breakeven or better)."""
    sym = p['sym']; hf = half(sym, p['stop'])
    sf = p['stop'] - 2 * hf if p['side'] == 'long' else p['stop'] + 2 * hf
    return max(0.0, -pnl_usd(p, sf))

def risk_cap(eq, grade, streak):
    """max risk-at-stop as a fraction of equity: grade tier, then drawdown ladder, then post-loss step-down. Returns (cap, notes)."""
    cap = GRADE_RISK[grade]; notes = []
    if eq < 90 and cap > 0.12: cap = 0.12; notes.append('equity < $90: cap 12%')
    if eq < 70 and cap > 0.10: cap = 0.10; notes.append('equity < $70: cap 10%')
    if streak >= 2 and cap > 0.10: cap = 0.10; notes.append(f'{streak} losers in a row: cap 10%')
    if streak >= 3 and cap > 0.08: cap = 0.08; notes.append('3+ losers in a row: cap 8%')
    return cap, notes

def cmd_open(a, s):
    sym = a.sym.upper(); side = a.side
    if sym not in COST: sys.exit(f'unknown symbol {sym}')
    errs = []
    if sym not in DAY_SYMS and not a.force: errs.append(f'{sym} is not a run 5 instrument (EURUSD GBPUSD USDJPY XAUUSD BTC ETH SOL AUDJPY EURJPY GBPJPY NZDJPY CADJPY)')
    if s.get('locked') and not a.force: errs.append(f"sprint locked: {s.get('lock_reason', 'target reached / trading stopped')}")
    h = hm()
    if not (RUN_START <= h < NO_ENTRY_AFTER) or dt.datetime.now(PAR).strftime('%Y-%m-%d') != RUN_DATE: errs.append('no new entries outside the run 5 window (9 Dec, 10:45-23:30 Paris; flat 23:55)')
    if sym in P.ETFS and (h >= ETF_LAST_ENTRY or h < ETF_FIRST_ENTRY): errs.append('ETFs trade only 15:35-21:30 Paris (run 5)')
    if sym not in CRYPTO and sym not in P.ETFS and h >= CASH_LAST_ENTRY: errs.append('FX/gold/oil: no entries after 22:30 Paris (flat 22:55 before the daily break) - only crypto trades 22:30-23:30')
    streak = s.get('streak', 0)
    grade = (a.grade or '').upper()
    if grade not in GRADE_RISK and not a.force: errs.append('--grade B+|A|A+ is required (rulebook v2 sizing tiers)')
    if grade not in GRADE_RISK: grade = 'B+'
    if a.type not in MIN_RR and not a.force: errs.append('--type trend|fade|event is required')
    if not a.pyramid and not a.force and len((a.confirm or '').strip()) < 15: errs.append('--confirm "<completed confirmation bar + retest/level>" is required (min 15 chars): no entry without a COMPLETED confirmation bar')
    if streak >= 3 and GRADE_ORDER[grade] < 2 and not a.force: errs.append(f'{streak} losers in a row: only grade A / A+ setups')
    maxpos = MAX_POS
    mk = P.quote(sym)
    q = get_quotes({p['sym'] for p in s['positions']}) if s['positions'] else {}
    eq = equity(s, q)
    if eq < 70: maxpos = 2
    if eq < 70 and GRADE_ORDER[grade] < 2 and not a.force: errs.append('equity < $70: only grade A / A+')
    if len(s['positions']) >= maxpos: errs.append(f'max {maxpos} open positions at equity ${eq:.2f}')
    same = [p for p in s['positions'] if p['sym'] == sym]
    if same and not a.pyramid: errs.append(f'already have an open {sym} (use --pyramid to add to a winner whose stop is at breakeven or better)')
    if same and a.pyramid:
        for p in same:
            be = p['stop'] >= p['entry'] if p['side'] == 'long' else p['stop'] <= p['entry']
            if p['side'] != side: errs.append(f'pyramid must be in the same direction as open #{p["id"]}')
            if not be: errs.append(f'pyramid refused: open #{p["id"]} stop {p["stop"]} is not yet at breakeven ({p["entry"]})')
    if a.pyramid and not same: errs.append('--pyramid needs an existing open position on the same symbol')
    lc = s.get('last_close') or {}
    if lc.get('sym') == sym and lc.get('side') == side and lc.get('kind') == 'STOP' and now_ts() - lc['ts'] < 3600 and not a.reentry and not a.force:
        errs.append('same instrument + direction was stopped out < 60 min ago: needs --reentry "<NEW level / new structure that formed since>" (rule: no repeat of a failed idea)')
    if mk['age'] > 120 and sym not in P.CB: errs.append(f'quote stale/delayed ({mk["age"]}s, {mk["src"]}) - not tradable')
    fz = P.tick_frozen_secs(sym)
    if sym == 'XAUUSD':
        ok, dpts, gp = gold_xcheck(mk['price'])
        if ok is None:
            if fz is not None and fz > 300: errs.append(f'XAUUSD tick log frozen {fz}s and gold-api.com unreachable: no cross-check, not tradable')
            else: print('WARNING: gold-api.com unreachable (no cross-check)')
        elif ok: print(f'GOLD CROSS-CHECK OK: OANDA {mk["price"]:.2f} vs gold-api {gp:.2f} (diff {dpts:.2f} pt <= {GOLD_XCHECK_PTS}): trade allowed even if the bar feed is gappy/frozen (v4 rule b)')
        else: errs.append(f'gold sources disagree: OANDA {mk["price"]:.2f} vs gold-api {gp:.2f} (diff {dpts:.2f} pt > {GOLD_XCHECK_PTS}): skip (v4 rule b)')
    elif fz is not None and fz > 300: print(f'WARNING {sym} price unchanged in the tick log for {fz}s (> 300s): possible frozen feed - check a second source before trusting this entry')
    if not P.market_open(sym): errs.append(f'{sym} market closed')
    for t0, t1, name, only in events_today():
        if (only is None or sym in only) and t0 - 300 <= now_ts() <= t1: errs.append(f'inside blackout for {name}')
    px = mk['price']; hf = half(sym, px); entry = round(px + hf if side == 'long' else px - hf, 6)
    stop = float(a.stop); target = float(a.target)
    e = ensure_sane(sym, side, entry, stop, target)
    if e: errs.append(e)
    if abs(entry - stop) / entry * 1e4 < MIN_STOP_BP and not a.force and not a.pyramid: errs.append(f'v4 R-d: stop is only {abs(entry-stop)/entry*1e4:.1f} bp from entry (< {MIN_STOP_BP:.0f} bp): skip')
    stop_fill = stop - 2 * hf if side == 'long' else stop + 2 * hf    # modelled loss includes stop slippage
    loss_per_unit = abs(entry - stop_fill)
    rew_per_unit = (target - hf - entry) if side == 'long' else (entry - (target + hf))
    rr = rew_per_unit / loss_per_unit if loss_per_unit > 0 else 0
    need_rr = MIN_RR.get(a.type, 2.0)
    if rr < need_rr and not a.force: errs.append(f'reward:risk after costs {rr:.2f} < {need_rr} required for type "{a.type}" (final target; 50% is banked at +1R)')
    # ---- v3 mechanical entry checks (trend / event only; pyramids exempt) ----
    veto_note = None; opp_note = None
    if a.type in ('trend', 'event') and not a.pyramid:
        sg = 1 if side == 'long' else -1; Rpx = abs(entry - stop)
        if not a.force:
            if a.opposing is None: errs.append('v3: --opposing <price|none> is required for trend/event entries (nearest opposing structure)')
            elif a.opposing.lower() != 'none':
                try:
                    opp = float(a.opposing); dist = (opp - entry) * sg
                    if dist <= 0: errs.append(f'--opposing {opp} is on the wrong side of the entry')
                    elif dist < OPP_HARD_R * Rpx: errs.append(f'v4 R17: opposing structure {opp} is only {dist/Rpx:.2f}R away (< {OPP_HARD_R}R): skip')
                    elif dist < MIN_OPP_R * Rpx:
                        ot = (a.opposing_type or '').lower()
                        if ot != 'minor': errs.append(f'v4 R17: opposing {opp} is {dist/Rpx:.2f}R away (0.5-1.0R) and not declared --opposing-type minor (a proven rejection lid = skip)')
                        elif GRADE_ORDER[grade] > 1: errs.append(f'v4 R17: opposing {opp} {dist/Rpx:.2f}R away (0.5-1.0R minor level): only grade B+ (max 8% risk)')
                        else: opp_note = f'v4 R17 graded: minor opposing level {dist/Rpx:.2f}R away: B+ size, risk <= 8%'
                except ValueError: errs.append('--opposing must be a price or "none"')
            if a.swing is None or a.retest is None: errs.append('v3: --swing and --retest are required for trend/event entries (lower high / higher low, not a level touch)')
            else:
                gap = (a.swing - a.retest) * sg * -1 if False else ((a.swing - a.retest) if side == 'short' else (a.retest - a.swing))
                if gap < MIN_SWING_GAP_BP / 1e4 * entry: errs.append(f'v3: retest {a.retest} vs prior swing {a.swing} is not a {"lower high" if side == "short" else "higher low"} by >= {MIN_SWING_GAP_BP:.0f} bp (run 3 #2 was a level touch)')
        try:
            if sym in P.TV: rsi15 = P.tv_snap([sym])[sym]['RSI|15']
            else: rsi15 = P.rsi(P.bars(sym, '15m', 40))
        except Exception as ex: rsi15 = None; print('WARNING: RSI15 unavailable', ex)
        if rsi15 is not None:
            print(f'RSI15 {rsi15:.0f}')
            if (side == 'short' and rsi15 < VETO_RSI_LO) or (side == 'long' and rsi15 > VETO_RSI_HI): veto_note = f'RSI15 {rsi15:.0f} is an extreme against a {side} continuation: risk capped at {VETO_RISK*100:.0f}%'
    if a.ideal_entry is not None and not a.force:
        try:
            if sym in P.TV: atr15 = P.tv_snap([sym])[sym]['ATR|15']
            else: atr15 = P.atr(P.bars(sym, '15m', 40))
            chase = (entry - a.ideal_entry) * (1 if side == 'long' else -1)
            if atr15 and chase > MAX_CHASE_ATR * atr15: errs.append(f'v4 R-missed: entry {entry:.6g} is {chase/atr15:.2f} ATR15 beyond the ideal entry {a.ideal_entry} (> {MAX_CHASE_ATR}): missed trade, do not chase (log it with `ledger.py missed`)')
        except Exception as ex: print('WARNING: ATR15 unavailable for chase check', ex)
    cap, notes = risk_cap(eq, grade, streak)
    if veto_note: cap = min(cap, VETO_RISK); notes.append(veto_note)
    if opp_note: cap = min(cap, OPP_MINOR_RISK); notes.append(opp_note); print(opp_note)
    if a.pyramid: cap = min(cap, PYRAMID_MAX_RISK); notes.append('pyramid add: cap 5%')
    risk_usd = a.risk_usd if a.risk_usd else eq * (a.risk_pct / 100 if a.risk_pct else cap)
    if eq <= HARD_FLOOR and not a.force: errs.append(f'equity ${eq:.2f} <= hard floor $50: stop trading')
    if risk_usd > cap * eq * 1.0001 and not a.force: errs.append(f'risk ${risk_usd:.2f} ({risk_usd/eq*100:.1f}%) > cap ${cap*eq:.2f} ({cap*100:.0f}% of equity: grade {grade}; ' + '; '.join(notes) + ')')
    tot_risk = sum(cur_risk(p) for p in s['positions']) + risk_usd   # current stop (after BE/trail moves), not the initial one
    if tot_risk > MAX_TOTAL_RISK * eq * 1.0001 and not a.force: errs.append(f'total stop-risk ${tot_risk:.2f} > 30% of equity ${MAX_TOTAL_RISK*eq:.2f}')
    if a.notional: notional = float(a.notional)
    else:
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
    R_px = abs(entry - stop)     # +1R in price terms (without the modelled slippage) -> default tp1
    tp1 = float(a.tp1) if a.tp1 else (entry + R_px if side == 'long' else entry - R_px)
    p = dict(id=pid, sym=sym, side=side, units=units, notional=notional_of(sym, units, entry), lev=lev, margin=margin, entry=entry, stop=stop, stop0=stop, target=target,
             opened=now_ts(), last_check=now_ts(), risk_usd=risk_real, equity_at_open=eq, note=a.note or '', mid_at_open=px, grade=grade, type=a.type, confirm=a.confirm or '',
             tp1=tp1, tp1_pct=TP1_PCT, tp1_done=False, partial_pnl=0.0, pyramid=bool(a.pyramid))
    s['positions'].append(p); save(s)
    log(dict(event='OPEN', id=pid, sym=sym, side=side, entry=entry, mid=px, stop=stop, target=target, tp1=tp1, lev=lev, notional=p['notional'], margin=margin, risk_usd=risk_real, rr=round(rr, 2), grade=grade, type=a.type, equity=eq, note=a.note, confirm=a.confirm, reentry=a.reentry))
    if risk_real < 0.05 * eq and not a.pyramid:
        print(f'NOTE: risk ${risk_real:.2f} is only {risk_real/eq*100:.1f}% of equity (< 5%): too small to move a +10% objective.')
    print(f"OPENED #{pid} {sym} {side} @ {dp(sym, entry)} (mid {dp(sym, px)}, cost {dp(sym, hf)}) stop {dp(sym, stop)} target {dp(sym, target)} tp1 {dp(sym, tp1)} (50% banked, stop -> BE) | grade {grade} {a.type} | lev {lev}:1 notional ${p['notional']:.2f} margin ${margin:.2f} | risk at stop ${risk_real:.2f} ({risk_real/eq*100:.1f}% eq) | R:R {rr:.2f}")

def tick_price_at(sym, ts, fallback):
    best = None
    try:
        with open(TICKS) as f:
            for line in f:
                try: j = json.loads(line)
                except Exception: continue
                if j['t'] > ts: break
                v = j['p'].get(sym)
                if v: best = v[2]
    except FileNotFoundError: pass
    return best if best is not None else (fallback if fallback is not None else P.quote(sym)['price'])

def events_full():
    f = os.path.join(HERE, 'events_blackout.json')
    if not os.path.exists(f): return []
    out = []
    for e in json.load(open(f)):
        t = dt.datetime.strptime(e['paris'], '%Y-%m-%d %H:%M').replace(tzinfo=PAR).timestamp()
        out.append((t, t + 60 * e.get('minutes_after', 5), e['name'], set(e['syms']) if e.get('syms') else None, e.get('flatten') or False))
    return out

def gold_xcheck(mid):
    """v4: returns (ok|None, diff_pts, gold_api_price). ok=None when gold-api.com is unreachable."""
    try:
        g = float(P._http('https://api.gold-api.com/price/XAU', tries=2, timeout=10)['price'])
    except Exception: return None, None, None
    d = abs(g - mid); return d <= GOLD_XCHECK_PTS, d, g

def events_today():
    f = os.path.join(HERE, 'events_blackout.json')
    if not os.path.exists(f): return []
    out = []
    for e in json.load(open(f)):   # {"paris":"YYYY-MM-DD HH:MM","name":"..","minutes_after":N}
        t = dt.datetime.strptime(e['paris'], '%Y-%m-%d %H:%M').replace(tzinfo=PAR).timestamp()
        out.append((t, t + 60 * e.get('minutes_after', 5), e['name'], set(e['syms']) if e.get('syms') else None))
    return out

def main():
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    sp.add_parser('status'); sp.add_parser('mark'); sp.add_parser('list')
    z = sp.add_parser('size', help='sizing calculator: max risk at 100:1 for a stop, and notional/margin for a target risk %'); z.add_argument('sym'); z.add_argument('side', choices=['long', 'short']); z.add_argument('--stop', type=float, required=True); z.add_argument('--target', type=float); z.add_argument('--risk-pct', type=float, default=10.0)
    i = sp.add_parser('init'); i.add_argument('--reset', action='store_true')
    o = sp.add_parser('open'); o.add_argument('sym'); o.add_argument('side', choices=['long', 'short']); o.add_argument('--stop', required=True); o.add_argument('--target', required=True)
    o.add_argument('--risk-pct', type=float, default=None, help='default = the grade/ladder cap'); o.add_argument('--grade', choices=['B+', 'A', 'A+']); o.add_argument('--type', choices=['trend', 'fade', 'event']); o.add_argument('--confirm'); o.add_argument('--tp1', type=float); o.add_argument('--reentry'); o.add_argument('--risk-usd', type=float); o.add_argument('--lev', type=int); o.add_argument('--notional'); o.add_argument('--note'); o.add_argument('--force', action='store_true'); o.add_argument('--pyramid', action='store_true', help='add to an existing position on the same symbol (only if its stop is at breakeven or better)'); o.add_argument('--opposing', help='trend/event: price of the NEAREST opposing structure (resistance for longs, support for shorts) or none'); o.add_argument('--opposing-type', dest='opposing_type', choices=['minor', 'lid'], help='v4 R17: nature of the opposing level when it is 0.5-1.0R away: minor (intrabar extreme / break-bar low) or lid (rejected 2+ times)'); o.add_argument('--ideal-entry', dest='ideal_entry', type=float, help='v4: ideal entry of a setup completed earlier (late entries beyond 0.5 ATR15 are refused)'); o.add_argument('--swing', type=float, help='trend/event: prior swing high (short) / swing low (long) before the retest'); o.add_argument('--retest', type=float, help='trend/event: extreme of the retest bar(s): its high (short) / low (long); must be a lower high / higher low vs --swing'); o.add_argument('--fit', type=float, nargs='?', const=0.5, help='shrink size so margin <= FIT x free margin (default 0.5) at <=100:1')
    ms = sp.add_parser('missed', help='log a valid setup that was skipped because of data/sleep (v4 missed-entry rule)'); ms.add_argument('sym'); ms.add_argument('side', choices=['long', 'short']); ms.add_argument('--level', required=True); ms.add_argument('--reason', required=True)
    ct = sp.add_parser('catchup', help='print completed 15m bars since the last run for open positions + watchlist (use after a box sleep)'); ct.add_argument('--hours', type=float, default=1.5); ct.add_argument('syms', nargs='*')
    pt = sp.add_parser('partial'); pt.add_argument('ref'); pt.add_argument('--pct', type=float, default=50.0); pt.add_argument('--reason', default='manual partial')
    c = sp.add_parser('close'); c.add_argument('ref'); c.add_argument('--reason', default='manual close')
    m = sp.add_parser('move'); m.add_argument('id', type=int); m.add_argument('--stop', type=float); m.add_argument('--target', type=float); m.add_argument('--force', action='store_true')
    a = ap.parse_args()
    if a.cmd == 'init': init(a.reset); print('state ready'); return
    s = load()
    if a.cmd == 'missed':
        log(dict(event='MISSED', sym=a.sym.upper(), side=a.side, level=a.level, reason=a.reason)); print('logged missed setup'); return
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
        st = s.get('streak', 0); print('risk caps now (grade tiers + ladder + loss streak %d): ' % st + ', '.join(f"{g} {risk_cap(eq, g, st)[0]*100:.0f}%" for g in GRADE_RISK))
        want = eq * a.risk_pct / 100; n = want / frac if frac else 0
        print(f"for {a.risk_pct:.0f}% risk (${want:.2f}): notional ${n:,.0f}, margin at 100:1 ${n/MAX_LEV:.2f} ({n/MAX_LEV/max(free,1e-9)*100:.0f}% of free margin)" + ('  ** NOT POSSIBLE at 100:1: stop too tight -> skip or use a wider structural stop **' if n > maxnot else ''))
        if a.target:
            rew = (a.target - hf - entry) if a.side == 'long' else (entry - (a.target + hf))
            print(f"target {dp(sym, a.target)} -> R:R after costs {rew/abs(entry-sf):.2f}")
        fz = P.tick_frozen_secs(sym)
        if fz is not None: print(f"tick-log frozen time: {fz}s" + ('  ** STALE **' if fz > 300 else ''))
        return
    if a.cmd == 'catchup':
        syms = [x.upper() for x in a.syms] or sorted({p['sym'] for p in s['positions']} | {'BTC', 'ETH', 'SOL', 'XAUUSD', 'AUDJPY', 'USDJPY', 'NZDJPY', 'AUDUSD'})
        since = max(s.get('last_check', 0) - 900, now_ts() - a.hours * 3600); since -= since % 900
        print(f'completed 15m bars since {pstr(since)} (Paris); {pstr(now_ts())} now')
        for sym in syms:
            try: bs = [b for b in P.completed(P.bars(sym, '15m', 40)) if b['ts'] >= since]
            except Exception as ex: print(sym, 'ERROR', ex); continue
            print(f'-- {sym}: ' + (' | '.join(f"{P.fmt_ts(b['ts'])} o{dp(sym,b['o'])} h{dp(sym,b['h'])} l{dp(sym,b['l'])} c{dp(sym,b['c'])}" for b in bs) if bs else 'no completed bars (data gap?)'))
            for p in s['positions']:
                if p['sym'] != sym: continue
                for b in bs:
                    if (p['side'] == 'long' and b['l'] <= p['stop']) or (p['side'] == 'short' and b['h'] >= p['stop']): print(f"   !! #{p['id']} STOP {p['stop']} crossed in bar {P.fmt_ts(b['ts'])} -> run `ledger.py mark`, else close by hand at the stop")
                    if (p['side'] == 'long' and b['h'] >= p['target']) or (p['side'] == 'short' and b['l'] <= p['target']): print(f"   !! #{p['id']} TARGET {p['target']} crossed in bar {P.fmt_ts(b['ts'])}")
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
    elif a.cmd == 'partial':
        ps = [p for p in s['positions'] if str(p['id']) == a.ref or p['sym'] == a.ref.upper()]
        if not ps: sys.exit('no such position')
        p = ps[0]; px = P.quote(p['sym'])['price']
        r = do_partial(s, p, a.pct / 100.0, px, a.reason, kind='PARTIAL_MANUAL'); p['tp1_done'] = True; save(s)
        print('PARTIAL', json.dumps(r)); print('stop on the remainder:', p['stop'])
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
