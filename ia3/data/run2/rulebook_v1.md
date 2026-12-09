# lev100 RULEBOOK — run 2: $100 → $200, Tue 8 Dec 2026, 00:00 → 08:00 Paris
SIMULATION ONLY on live prices. Never place orders on any account (Alpaca paper included), never print API keys.
Discretionary: I make the calls every 15 minutes, following these rules. Run 1 (Mon 7 Dec, 17:27–23:55) is archived in `run1/`: $100 → $86.81, 5 trades, 1 win.

---
## A. What run 1 taught (evidence)
| # | Trade | Result | What happened |
|---|---|---|---|
| 1 | USDJPY short | −$1.98 | Stop only 7 bp away → at 100:1 even full margin ($10k notional) caps risk at ~$7. It used $50 margin for $4.19 risk (4.2%), then was cut by a 90-min "time stop". Max favourable move: +0.22R. |
| 2 | USDCAD long | −$4.58 | Breakout bought on a forming bar; margin already nearly full from #1 ($0.79 free at 18:01 → no 3rd trade possible). Never went positive (MFE 0.00R). |
| 3 | QQQ short | +$0.89 | Reached +0.93R, then closed by the 90-min time stop at +0.1R. Still +0.9R later. |
| 4 | SOL short | −$2.86 | Breakdown short in a range; cut early (−0.3R) 25 min after entry. Later reached +0.73R. |
| 5 | SOL short | −$4.67 | Second short of the same SOL 59.2–59.4 support that had been bought all evening; closed before the flatten. |
Also: 4 of 5 exits were my own manual/time exits, none hit its target. The gold feed (TradingView bid/ask) froze ~20 min at a time.

Lessons →
1. **Too-small risk**: average risk ≈ $7/trade. Even 3 perfect 2R winners = +$42. x2 needs +$100.
2. **Tight FX stops eat margin**: at 100:1, max risk ≈ 100 × stop% × margin. A 7 bp stop can never risk more than 7% of equity.
3. **Breakouts in a range fail**: USDCAD, SOL ×2, EURUSD day-high attempts — all reversed.
4. **Time stops and early exits cut the only trades that worked** (#3) and locked small losses.
5. **Data**: gold bid/ask stale → fixed (use `close` when bid/ask diverge > 3 bp); watcher tick log now flags frozen prices.

---
## B. The rules (numbered)

### Session map (all times Paris, verified 8 Dec on rba.gov.au / calendars)
1. **00:00–00:15** FX/gold just reopened after the 23:00–00:00 daily break: spreads wide, thin. No entries before 00:15.
2. **00:30** Japan labour cash earnings + household spending (low). **00:50** Japan Q3 GDP 2nd estimate (low). → Can move JPY; no entry 00:25–00:35 and 00:45–00:55 on JPY pairs.
3. **01:00** Tokyo cash open (09:00 JST). **01:30** Australia NAB business confidence (low/medium, AUD).
4. **01:00–03:55** Tokyo session: core window for JPY/AUD crosses and gold. Trade trend pullbacks only.
5. **04:00** China November trade balance (medium; AUD/commodity-sensitive). No entry 03:55–04:05.
6. **04:30 RBA decision** (HIGH; expected hold at 4.85%, 98% priced). No entry 04:25–04:35. **05:30 Bullock press conference** (HIGH). No entry 05:25–05:35.
7. **06:00–07:30** post-RBA trend window; London pre-open flows from ~07:00. **07:30 no new entries. 07:55 flat. 08:00 run ends** (London open is outside the window).
8. **Instruments tonight**: crypto BTC/ETH/SOL (24/7, best volatility: ATR15 ≈ 55 bp), gold XAUUSD (ATR15 ≈ 19 bp, ATR1h ≈ 49 bp), FX majors + crosses AUDJPY, EURJPY, GBPJPY, NZDUSD, NZDJPY, CADJPY (live on TradingView-OANDA). **No ETFs** (US market closed), **no oil/silver** (10-min delayed).

### Regime filter (decide the regime before the setup)
9. **TREND** = ADX15 ≥ 22 AND 15m and 1h on the same side of their EMA20. → Only trade WITH the trend: pullback to EMA20/broken level, or breakout-retest. No counter-trend fades.
10. **RANGE** = ADX15 < 18, or ≥ 3 alternating swings inside a band for ≥ 2 h. → **No breakout trades.** Only a fade at a range EDGE with a rejection candle (wick ≥ 50% of the bar, close back inside), target the opposite edge, only if that gives ≥ 2R.
11. **NEUTRAL** (18–22) = only A+ : completed 15m close beyond the level AND the next bar holds beyond it.
12. **Breakout confirmation**: never enter on a forming bar. Need a completed 15m close beyond the level (run 1 #2 lesson). Prefer the retest.
13. **No repeat of a failed idea**: if a level rejected a trade, no second trade in the same direction at that level unless a NEW level breaks (run 1 SOL #4/#5).

### Sizing math for x2
14. **Capacity check before every trade**: `python3 ledger.py size SYM side --stop P --target P --risk-pct 15`. Max risk at 100:1 = notional_max × stop% with notional_max = 100 × free margin. Rule of thumb: **max risk % of equity ≈ stop distance in bp** (full margin). A stop < 10 bp can't risk 10% → skip.
15. **Risk per trade: 15% of equity** at the stop (incl. costs) for a qualified setup; 12% if equity $70–90; 10% if $50–70. Never below 8% for a new idea (ledger prints a NOTE).
16. **Needle math**: 15% risk, 3R winner = +$45; two such = +$90; one 3R + one pyramid ≈ x2. Plan for **2–4 good trades**, not 10 small ones.
17. **Margin sharing**: at 100:1 margin = notional/100. Prefer instruments where a 15% risk uses ≤ 50% of margin (stop ≥ 30 bp: crypto, gold) so a second idea fits. A wide-stop FX trade using 70%+ of margin is allowed only if it is the single best setup.
18. **Positions**: max 3 open, total stop-risk ≤ 30% of equity (ledger enforces, using CURRENT stops so a trade at breakeven frees risk budget). Correlated positions (e.g. AUDUSD short + AUDJPY short, BTC + ETH) count as one idea: combined risk ≤ 15%.
19. **Stops on structure, ≥ 1× ATR15 away**, and wide enough to carry the risk (rule 14). Target ≥ 3R where the next structure allows; minimum 2R after costs (ledger enforces 2R).

### Managing winners (no fixed time stop)
20. **No time stop.** Run 1's 90-min time stop cut #3 at +0.1R after +0.93R. Exit only on: stop/trail, target, thesis invalidation (completed 15m close back through the setup level AGAINST the trade), or 07:55 flatten.
21. **Breakeven** only after +1.5R AND a confirmed 15m higher low (lower high for shorts). (Run 1 tightened #1 early and got wicked.)
22. **Trail** after +2R: stop behind the last 15m swing, leave ≥ 1 ATR15 of room. Let it run toward 3R+.
23. **Pyramid**: add to a winner only when the original stop is at breakeven or better (`ledger.py open ... --pyramid`; ledger refuses otherwise). Add ≤ 50% of the original notional, add's stop = the original's stop (so the add risks little), total stop-risk ≤ 30%.
24. **Early exits**: do not close a trade early just because it is slow or slightly negative. Only thesis invalidation on a completed 15m close, or a news shock against it.

### Drawdown ladder (ledger enforces caps)
25. Equity ≥ $90: 15% per trade. **$70–90: max 12%.** **$50–70: max 10%, A+ only, 1 position.** **≤ $50: HARD STOP** — ledger closes all and locks. (The other two bots ended under $50; protecting the account matters.)
26. After 2 consecutive losers: next trade must be A+, risk one step lower on the ladder.
27. **Equity ≥ $200: LOCK** — ledger closes everything and sets locked. Stop.

### Event plays (RBA 04:30, Bullock 05:30)
28. Before 04:25: no new AUD position opened after 04:00; if an AUD trade is open and ≥ +1R, move stop to breakeven before 04:25; otherwise keep the structural stop.
29. 04:25–04:40: nothing. Let the first spike and reversal happen.
30. After 04:40: trade the post-release direction only on a **completed 15m close** outside the pre-release 1h range (04:00 bar) with follow-through, or on the first pullback that holds the broken level. Surprise hike / hawkish vote → AUD long; dovish hold → AUD short. Don't fade the first spike.
31. Bullock 05:30 can reverse the 04:30 move: if holding AUD into 05:25 with profit, tighten to lock ≥ +1R; no new AUD entries 05:25–05:40.

### Data hygiene
32. Flag any instrument whose price is **unchanged in the tick log for > 5 min** (printed by `ledger.py size`; a warning only — FX can sit still for minutes in thin Asian trade, so judge with a second source before rejecting). Gold: the TV bid/ask froze in run 1; prices.py now uses `close` when bid/ask diverge > 3 bp. Cross-check gold with gold-api.com (`curl -s https://api.gold-api.com/price/XAU`) if in doubt. PAXG (Binance/Coinbase) trades ~$20 below spot: use for shape only, never for levels.
33. FX/gold bars: Yahoo is blocked on this box → bars come from the watcher tick log (`ticks.jsonl`). Use the TradingView scanner levels in `prices.py ctx` (day H/L, prev 15m/1h H/L, EMA/ADX/ATR) for structure. Crypto bars: Coinbase (fine).
34. Delayed feeds (WTI, Brent, silver: DELAYED-10min) and closed ETFs: never.

### Clock rules
35. No entries after **07:30** Paris. **Flat by 07:55** (ledger auto-flattens 07:55–08:00). Final result at 08:00.
