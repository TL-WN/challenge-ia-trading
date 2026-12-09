# lev100 sprint playbook (SIMULATION) — v1, rev. 17:30 Paris after Noah's t20u ("many trades, not just one")
Goal: turn $100 into $200 by 00:00 Paris tonight (Mon 7 Dec 2026). Start 17:27 Paris. Discretionary (me, not a bot), analysis refresh every 15 minutes.
Simulated ledger on live prices. NEVER place real orders, never touch live/Alpaca-paper orders for this sprint, never print API keys.

## Risk frame
- Risk per trade: 10–15% of equity measured at the stop (stop-fill incl. costs + slippage). Typical 10–12%; 15% only for A+ setups. If equity < $40 → max 10%.
- **Max 3 open positions at once; total stop-risk across all open positions ≤ 30% of equity.** Several entries through the evening are expected; look for them actively.
- Re-entry on the same instrument after a stop is allowed only on a FRESH setup (new structure / retest; not "revenge"): at least 15 min since the stop and a new, written trigger.
- Reward ≥ 2R after costs (ledger enforces). Stop at structure (swing high/low, level, ≥ 1× ATR15 away), NEVER no stop. Skip if stop > 3× ATR15 unless leverage still fits.
- Leverage chosen per trade so stop-risk fits the risk budget; hard cap 100:1; total margin ≤ equity; margin call at equity ≤ 20% of used margin.
- No two new entries within 5 minutes of each other; don't stack correlated risk (e.g. long EURUSD + long GBPUSD + short USD-index proxies count as ONE idea → count risk together, max 1.5× normal).
- After 2 consecutive losers: 30-minute pause, then only A+ setups. If equity falls below $40: risk 10% and A+ only.
- Equity hits $200 → close everything and STOP trading (lock the result; set locked in state). No "continue with house money".
- No new entries after 23:30 Paris. Flat at 23:55 Paris (ledger auto-flattens at 23:55). FX/gold/oil futures have a short daily break ~23:00–00:00 Paris: prefer not to hold risk into it; crypto trades 24/7.
- ETFs: US regular session 15:30–22:00 Paris. Enter only 15:35–21:30; ledger force-closes ETFs at 21:55 (IEX extended-hours data unreliable).
- Macro: no entries within 5 min before a high-impact release (blackouts in events_blackout.json) or for 5 min after. Today (Mon 7 Dec) is light: BoE Bailey (10:15), Eurozone data all done; US Consumer Credit 20:00 Paris (low impact); RBA decision is Tue 04:30 Paris (after the sprint). Nothing high-impact left before midnight; Japan data 00:30 (after). Re-check on the 17:45 run if headlines change (Fed-speak, tariffs, geopolitics).

## What to trade (tradable = live quote age < 2 min)
- FX majors (OANDA live via TradingView scanner): EURUSD GBPUSD USDJPY AUDUSD USDCAD USDCHF. Gold XAUUSD (live).
- Crypto BTC ETH SOL (Coinbase live, 24/7). ETFs SPY QQQ IWM GLD USO TLT DIA (Alpaca IEX live).
- Oil: WTI/Brent/silver futures are only 10-min delayed from free sources (Yahoo is throttled on this box) → NOT tradable; use USO as the oil vehicle (live). Re-check if Yahoo recovers (prices.py quote WTI: src must not be DELAYED).
- Costs modelled per side: FX 0.8–1.2 pip, gold 0.15, crypto 0.025–0.05%, ETF 0.01%; stop fills get 2× the half-spread as slippage; gaps fill at the worse price.

## Setups (look for these on every run, on every instrument)
1. Trend pullback: 15m & 1h EMA20 aligned, price pulls back to EMA20/prior-structure, RSI15 40–60, trigger = break of last 15m pivot. Stop beyond pullback low/high.
2. Breakout/retest of a clean level (prior 1h high/low, day high/low, round number) with ADX15 rising; enter after a 15m close beyond, or on retest. Stop back inside the range.
3. Exhaustion fade (only at extremes: RSI15 < 15 or > 85, price outside prev-1h range by > 1.5× ATR15, reversal candle). Smaller target at EMA20; needs 2R anyway.
4. Momentum continuation in the strongest/weakest instrument of the day (relative strength), enter on a 5m pullback.
Rank candidates by (clean structure, R:R, ATR vs cost: skip when round-trip cost > 15% of the stop distance).

## Management
- Every run: mark-to-market (ledger.py mark), then for each open trade ask "is the thesis intact?".
- Move stop to breakeven (+costs) only after +1R AND a 5m/15m higher low (lower high for shorts); trail under structure after +1.5R. Stops may only be tightened.
- Partial exits: not modelled; to scale, close and re-open (costs apply). Prefer fixed 2R–3R targets.
- Time stop: if a trade hasn't moved ≥ 0.5R in 90 minutes, close it and recycle the margin.
- Any news shock against a position → close at market, don't hope.

## Order of operations per run
`python3 ledger.py mark` → `prices.py ctx` → news/events check → manage opens → scan ALL instruments for new setups → `ledger.py open ...` (it enforces the rules above and rejects violations; `--force` is for emergencies only and must be justified in the journal) → journal block → report per run_prompt.md.

## Sizing reality check (learned at the first entry, 17:29)
At 100:1, risk at stop ≈ notional × stop% and notional ≤ 100 × margin used. With 3 positions sharing ~$100 of margin, each gets ≈ $3,300 notional → a 10% ($10) risk needs a stop ≈ 0.3% away. Tight FX stops (0.1%) therefore can't carry full risk: size is cut with `--fit` (risk shrinks, trade is still valid if R:R ≥ 2). Prefer instruments whose structural stop is ≥ 0.3%: gold, crypto, QQQ/IWM/USO, FX on 1h structure. Use `--fit 0.5` on the first position so margin remains for the 2nd/3rd. Default leverage in the ledger is 100:1 (smallest margin tied up; P&L is set by notional, not leverage).
