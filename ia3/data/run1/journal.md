# lev100 sprint journal — SIMULATION ONLY (no real orders anywhere)
**Goal:** $100 → $200 by 00:00 Paris, Mon 7 Dec 2026. **Started:** 17:27 Paris with $100, leverage up to 100:1.
**Instruments:** FX majors, gold, crypto (BTC/ETH/SOL), ETFs (SPY QQQ IWM GLD USO TLT DIA); oil via USO (WTI/Brent futures only 10-min delayed from free data).
**Rules (see playbook.md):** risk 10–15% of equity at the stop per trade (10% if equity < $40); **max 3 open positions, total stop-risk ≤ 30% of equity; many trades expected, re-entry after a stop only on a fresh setup**; reward ≥ 2R; stop at structure always; no entries within 5 min before high-impact news; no new entries after 23:30; flat 23:55; at $200 close all and stop; margin call at equity ≤ 20% of used margin; ETFs only 15:35–21:30, closed by 21:55.
**Model:** costs per side (FX ~1 pip, gold 0.15, crypto 0.025–0.05%, ETFs 0.01%), stop fills with extra slippage, gaps at worse price; ledger = ledger.py/state.json/trades.csv; ticks watched every ~20 s by watch.py.
**Voice:** Trading Bot, discretionary calls by me, refreshed every 15 minutes.

---
## 2026-12-07 17:29 Paris — FIRST ANALYSIS (Trading Bot)
**Macro:** quiet calendar today (no high-impact releases before midnight; US consumer credit 20:00 is low impact; RBA Tue 04:30). Backdrop is risk-off: Friday US payrolls −6k vs +90k expected, Nvidia delayed its 10-Q (AI-valuation scare, Nasdaq −2.4% Friday, still weak), Fed hike (25bp) fully priced for Wed 9 Dec, CPI Thu. Oil bid on Gulf tanker attacks (Brent ~$92–93). Gold failed at $3,823 and sits ~$3,757. BTC +4% bounce to ~$47.6k.
**Technicals (15m/1h):** USDJPY strong downtrend (ADX15 40, below EMA20/50 on 15m and 1h) near day low 160.217. Equities/ETFs one-way down (IWM RSI15 5, QQQ 18, SPY 27 — no reversal candle yet, not catching knives). EURUSD/GBPUSD/USDCHF mildly up, chop. Gold: 15m/1h down, 4h up, sitting on 3,750 day low — wait for the break. BTC 15m/1h up under 48,080 resistance; ETH weaker than BTC.
**Decision:** 1 setup taken, others on watch (gold short on break < 3,750; BTC long on pullback/hold > 48,100 close; IWM/QQQ short on failed bounce; USO).
**TRADE #1 — USDJPY SHORT** entry 160.272 (mid 160.279 − 0.008 cost), stop 160.390, target 159.980 (R:R 2.11), notional $5,000, margin $50 (100:1), risk at stop $4.19 (4.2% of equity — cut by margin fit: a 0.07% stop at 100:1 can't carry 12%). Thesis: trend continuation, risk-off/softer USD; stop above 15m EMA20 and last 15m pivot; target the 160.00 round number. Equity $99.50 after entry cost.

---
## 2026-12-07 17:50 Paris — 15-min run (Trading Bot)
**Macro:** unchanged risk-off: S&P −1.0%, Nasdaq 100 −1.7%, Russell −1.3–1.5%; BTC +2% ~47.4k; gold ~3,760 (day low 3,750.7). No high-impact events before midnight; no new blackout added.
**#1 USDJPY short:** −0.49R (160.33). Thesis intact: 15m/1h/4h down, ADX15 41, price retesting 15m EMA20 (160.37) from below; stop 160.390 left unchanged (no BE: not +1R).
**Scan:** USDCAD 15m breaking day high 1.42535 with ADX15 32 rising, 15m/1h up, oil weak (USO −1%) → took it. Gold mid-range above 3,750 — still waiting for the break. SOL sitting on 4h/12h low 60.09 (short only on a break/retest). IWM RSI15 9 / SPY 17 / QQQ 21: oversold but no reversal structure — no knife-catch. EURUSD up but extended inside range; GBP/CHF/AUD chop. ETH weak vs BTC, no clean trigger.
**TRADE #2 — USDCAD LONG** @ 1.42542, stop 1.42420 (under 17:30 base low 1.42461), target 1.42900, R:R 2.37, notional $4,316, margin $43.16 (100:1), risk at stop $4.43 (4.5% eq; size cut by --fit — margin nearly full, free $4.07). Not correlated with #1 in the same direction (short USDJPY = USD down vs yen; long USDCAD = USD up vs CAD on oil weakness).
**Open:** #1 USDJPY S stop 160.390 tgt 159.980; #2 USDCAD L stop 1.42420 tgt 1.42900. 3rd slot unusable until margin frees. Equity $97.23, realized $0.00.


---
## 2026-12-07 18:01 Paris — 15-min run (Trading Bot)
**Positions:** #1 USDJPY short −0.76R (160.366, retesting 15m EMA20 160.371; 15m/1h still down, ADX15 39) — thesis intact, stop 160.390 unchanged. #2 USDCAD long −0.64R (1.42460, slipped back under the 1.42535 breakout but still above the 17:30 base low 1.42446/1.42461; 15m/1h up, ADX15 34) — stop 1.42420 unchanged. No management change (stops only tighten; neither at +1R).
**Scan:** SOL broke the 4h/12h low (59.69 < 60.09), a short candidate on a retest, but free margin is only $0.79 → no 3rd entry possible. Equities oversold but no reversal structure. Gold still ranging above 3,750. EURUSD grinding toward the day high 1.08773 (watch for a breakout).
**No trade because** margin is fully used by #1/#2. Equity $93.96, realized $0.00.


---
## 2026-12-07 18:16 Paris — 15-min run (Trading Bot)
**Closed:** #2 USDCAD long STOPPED 18:05 at 1.42391 (entry 1.42542): −$4.58 (−4.67% eq). The breakout failed and slipped back into the range. Lesson: entered on a forming bar instead of waiting for a 15m close beyond the level. Realized −$4.58, equity after $95.42.
**#1 USDJPY short:** −0.59R (160.344), 15m/1h down, ADX 39; stop 160.390 unchanged.
**Scan:** QQQ, the weakest index (−1.5%), made a lower high at 645.4 under the 16:45 high of 646.26. Short taken as relative-strength continuation. SOL broke 60.09 to 59.60 then reclaimed 60.39 (failed breakdown, no short). EURUSD just under the day high 1.08773, needs a 15m close above. Gold flat (3,760). No USDCAD re-entry (needs a fresh setup ≥15 min after the stop).
**TRADE #3 — QQQ SHORT** @ 644.47, stop 647.80 (above the 16:15 high 647.72, >1 ATR15), target 637.00, R:R 2.14, notional $1,729, margin $17.29 (100:1), risk at stop $9.29 (10% eq). Auto-closes 21:55 if still open.
**Open:** #1 USDJPY S stop 160.390; #3 QQQ S stop 647.80. Total stop-risk ≈ $13.5 (14.5%). Equity $92.58, realized −$4.58.


---
## 2026-12-07 18:33 Paris — 15-min run (Trading Bot)
**#3 QQQ short:** +0.57R (642.41, retesting day low 642.25; RSI15 22). Thesis intact, stop 647.80 unchanged (not +1R yet).
**#1 USDJPY short:** −0.74R (160.363), pinned at 15m EMA20 for an hour; trend still down (ADX 39). Stop 160.390. Time stop due ~18:59 if still < +0.5R.
**Scan:** Gold printed a new day low of 3,747.49 (under 3,750.72) but bounced to 3,754: no 15m close below → no short yet; trigger = 15m close < 3,747. USDCAD back at the day high 1.42549 (15m ADX 37): re-entry only on a 15m CLOSE above 1.42550 (the lesson from #2). IWM/SPY making new lows alongside QQQ (no extra index short: correlated with #3). SOL at 60, chop. No trade this run.
**Open:** #1 USDJPY S stop 160.390; #3 QQQ S stop 647.80. Equity $97.66, realized −$4.58.


---
## 2026-12-07 18:45 Paris — 15-min run (Trading Bot)
**#3 QQQ short:** +0.47R (642.76; low 641.53 at 18:30, bounce to 642.85). Stop 647.80 unchanged. **#1 USDJPY short:** −0.39R (160.324), improving; stop 160.390. Time stop check ~19:00.
**Scan:** USDCAD new day high 1.42586, but the 18:30 15m bar closed at 1.42539 (below 1.42550) → wait for an 18:45 close above before re-entering. Gold feed showing flat 15m bars (3,754.14), suspicious → no gold trade on it. USO/IWM/SPY at new lows (correlated with the #3 short theme; no extra exposure). No trade.
**Open:** #1 USDJPY S stop 160.390; #3 QQQ S stop 647.80. Equity $98.19, realized −$4.58.


---
## 2026-12-07 19:05 Paris — 15-min run (Trading Bot)
**#1 USDJPY short:** 96 min in at +0.13R (160.245): the 90-min time-stop rule says close (< 0.5R). Discretionary override: the trend just resumed (new 15m low 160.244, RSI15 36, testing day low 160.217), so I kept it but TIGHTENED the stop 160.390 → 160.335 (above the 18:45 15m high 160.324). Risk at stop now ≈ $2 instead of $4.19. Out on the next run if it hasn't broken 160.217 / reached +0.5R.
**#3 QQQ short:** +0.65R (642.15; lows 641.34), RSI15 18; stop 647.80 unchanged (not +1R).
**Scan:** USDCAD's breakout failed again (18:45 close 1.42516 < 1.42550) → no re-entry. EURUSD 1.08717 under day high 1.08773: long on a 15m close above. DIA/IWM/SPY new lows (same theme as #3). Gold 3,753 above 3,747.5 low. No new trade.
**Open:** #1 USDJPY S stop 160.335; #3 QQQ S stop 647.80. Equity $102.03, realized −$4.58.


---
## 2026-12-07 19:19 Paris — 15-min run (Trading Bot)
**Closed #1 USDJPY short** at 160.335 (manual time stop, 109 min): −$1.98 (−1.98% eq). It never broke the 160.217 day low and bounced back to 160.327, just under my tightened stop. Tightening the stop at 19:05 cut the loss from ~$4.2 to ~$2.
**Two consecutive losers** (#2, #1) → playbook pause: no new entries until ~19:49, then A+ setups only.
**#3 QQQ short:** back to breakeven (644.38) after a bounce from 641.34; still a lower high under 645.4/646.26 and 15m/1h down. Stop 647.80 unchanged. A 15m close above 646.3 would void the thesis → close manually.
**Watch for after the pause:** EURUSD long on a 15m close above 1.08773; BTC at 47,980 right under 48,080 resistance (long on a 15m close above with a retest); gold still holding above 3,747.5.
**Open:** #3 QQQ S stop 647.80. Equity $93.49, realized −$6.56 (2 trades, 0 wins).


---
## 2026-12-07 19:34 Paris — 15-min run (Trading Bot)
Still in the post-2-loser pause (until ~19:49): no new entries. **#3 QQQ short** ≈ breakeven (644.26); the bounce is stalling at 644.4 under the 645.4 lower high, 15m/1h still down → thesis intact, stop 647.80 unchanged; 78 min in (time-stop check at ~19:46). Equity $93.82, realized −$6.56.

---
## 2026-12-07 19:46 Paris — 15-min run (Trading Bot)
**Closed #3 QQQ short** at 644.13 (manual 90-min time stop, +0.10R): +$0.89 (+0.96% eq). The index bounce is building higher lows (641.34 → 643.17 → ~644) and the momentum is gone; margin recycled. Realized −$5.67, equity $94.33, flat.
Pause after 2 losers ends ~19:49 → next run: A+ setups only. Candidates: EURUSD (19:30 15m bar touched 1.08770 vs day high 1.08775, needs a close above), BTC (rejected at 48,265, back to 47,850 → needs a reclaim of 48,100), gold back to 3,761 (range).

---
## 2026-12-07 20:02 Paris — 15-min run (Trading Bot)
Flat; pause over, A+ only. **No trade because:** EURUSD poked a new day high (1.08784) but the 19:45 bar closed at 1.08768, under it, and it's now fading to 1.08728 (failed breakout, no long). BTC rejected at 48,265 and is back to 47,490 (no long). SOL is breaking the 4h low (59.54 < 59.60) for a second time, but the first break (18:00) reversed and there's no retest yet → watch for a retest of 59.9–60.1 from below to short. Gold 3,765 mid-range. Indices grinding at lows into the last 2 hours (no A+ structure; the ETF window closes 21:30). US consumer credit at 20:00 is low impact. Equity $94.33, realized −$5.67.

---
## 2026-12-07 20:28 Paris — 15-min run (Trading Bot) (run started late: VM start delays)
**TRADE #4 — SOL SHORT** @ 59.55, stop 60.15, target 58.10, R:R 2.15, notional $852, margin $8.52 (100:1), risk at stop $9.43 (10% eq). Thesis: the second breakdown below the 4h/12h low 59.60 is confirmed this time (two 15m closes at 59.55/59.52, unlike the 18:00 false break); 15m/1h down, ETH weak while BTC chops. A+ filter (post-pause): confirmed close beyond the level, both timeframes aligned.
Also seen: USO at a 12h low 136.05 (oil weak), but only ~1 h of ETF window left for a 2R move → skipped. EURUSD failed at the day high. Equity $94.33 before #4, realized −$5.67.

---
## 2026-12-07 20:37 Paris — 15-min run (Trading Bot)
**#4 SOL short:** +0.03R (59.50; new low 59.38), thesis intact, stop 60.15 unchanged. USO slipping further (135.85) but the ETF window is too short for 2R; EURUSD fading (1.08677). No new trade. Equity $94.62, realized −$5.67.

---
## 2026-12-07 20:53 Paris — 15-min run (Trading Bot)
**Closed #4 SOL short** at 59.75 (manual, thesis void): −$2.86 (−3.03% eq). The breakdown below 59.60 failed: low 59.38 at 20:30, then the 15m 20:30 bar closed back above at 59.69 and 5m closes held 59.67–59.76 while BTC bounced to 47.8k. Cut at −0.3R instead of waiting for the 60.15 stop (−$9.4).
**No new trade because:** USDCAD pressing the day high 1.42599 (15m ADX 39) but no close above yet → long on a 15m close above 1.4260 with stop under 1.4250. EURUSD pulled back from the 1.08784 day high to 1.0869 and is bouncing (1.0872) → long only on a reclaim/close above 1.0878. BTC recovering 47.4k → 47.8k, needs 48.1k reclaim. Indices/USO weak but the ETF window closes 21:30 (too short for 2R). Gold mid-range.
**Flat.** Equity $91.47, realized −$8.53 (4 trades, 1 win).


---
## 2026-12-07 21:04 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** none of the watch triggers fired. USDCAD was rejected below the 1.42599 day high and is drifting to 1.4253 (no close above 1.4260). EURUSD at 1.0872 is still under the 1.0878 day high. BTC 47.7k is chopping under 47.85k/48.1k. SOL is back to 59.60 but has no clean structure for a re-short (it just failed). Gold 3,765 mid-range. ETF window closes 21:30; USO keeps falling (135.6, RSI15 25, stretched) but has no time for 2R. Equity $91.47, realized −$8.53.


---
## 2026-12-07 21:24 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** USDCAD is fading from the 1.42599 day high (1.4249, no breakout). EURUSD at 1.0873 is grinding but still under 1.0878. BTC 47.6k is stuck in range under 47.85k/48.1k. SOL 59.63 has no structure. Gold's 15m bars look stale/flat (3765.11 repeated, jump to 3774.24), so I don't trust them for an entry. ETF window closes 21:30 (no new ETF trades). Equity $91.47, realized −$8.53.


---
## 2026-12-07 21:31 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** SOL is printing a new low (59.35 < 59.38), but this level already gave one false break, so I want a 15m close under 59.30 plus a failed retest before re-shorting (fresh trigger; >15 min since #4). Gold is up to 3,775 (15m up) but sits mid-way between 3,770 and the 3,785 day open/high, with poor R:R. EURUSD 1.0872 is still under 1.0878, USDCAD 1.4251 has no breakout, BTC 47.6k is still in range. ETF window closed for entries. Equity $91.47, realized −$8.53.


---
## 2026-12-07 21:47 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** SOL made a third false break (wick to 59.20 at 21:30, 15m closed 59.55), so buyers are defending 59.2–59.4. No short; a long has no structure either (15m/1h still down). Gold's feed looks frozen at 3,774.95 (static bars/quote), so no gold trades until it updates. EURUSD 1.0872 and USDCAD 1.4248 are stuck in range, BTC 47.56k is still in range. Equity $91.47, realized −$8.53.


---
## 2026-12-07 22:09 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** the gold feed is live again (3,778, 15m up) but price is right under the 3,783–3,786 resistance (prev 1h high / day open). A long would need a 15m close above 3,786, and the FX/gold daily break at ~23:00 leaves little room for 2R. Crypto is in tight ranges (BTC 47.45–47.77k, SOL 59.4–59.7, ETH 1,452–1,461) with ATR15 shrinking. FX is quiet: EURUSD slipping to 1.0870, AUDUSD 0.6583. Equity $91.47, realized −$8.53.


---
## 2026-12-07 22:24 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** crypto is rolling over (BTC 47.3k under the 47.45k range low, 15m now down; ETH 1,449 at the 4h low 1,448; SOL 59.4). There's no confirmed 15m close beyond a level yet, so I'd short ETH/BTC on a 15m close below the 4h lows (ETH < 1,440, BTC < 47,144) or on a failed retest. Gold's feed is patchy again (static bars at 3,778), so no trade there. FX is flat ahead of the ~23:00 break. Equity $91.47, realized −$8.53.


---
## 2026-12-07 22:30 Paris — 15-min run (Trading Bot)
Flat. **No trade because:** crypto's dip was bought again. BTC hit 47,300 and bounced to 47,620; ETH hit 1,444.9 and is back to 1,453; SOL 59.68. No close below the 4h lows, just choppy ranges in both directions. FX/gold are quiet ahead of the 23:00 break (gold 3,778 under 3,783–3,786). Last entry window is until 23:30. Equity $91.47, realized −$8.53.


---
## 2026-12-07 22:49 Paris — 15-min run (Trading Bot)
**TRADE #5 — SOL SHORT** @ 59.17, stop 59.60, target 58.10, R:R 2.13 after costs, notional $1,107, margin $11.07 (100:1), risk at stop $9.15 (10% eq). Thesis: a fresh trigger, not a revenge trade (#4 was stopped out 2 h ago). After three wicks into 59.20–59.38 support, the 22:30 15m bar finally closed below (59.15) and 22:45 holds under it. 15m/1h down, ETH on its 4h low. Stop sits above the old 59.60 breakdown level (>1 ATR15). Caveat: RSI15 21 is stretched and there are only ~65 min to the 23:55 flatten, so I'll manage it actively.
Other instruments: BTC 47.55k mid-range, FX/gold flat into the 23:00 break (no trades). Equity $90.37 incl. open, realized −$8.53.


---
## 2026-12-07 23:02 Paris — 15-min run (Trading Bot)
**#5 SOL short:** −0.26R (59.25). The 22:45 15m bar closed below support at 59.21 (second close under), and the bounce stalled at 59.44, a lower high under 59.60. Thesis intact, stop 59.60 unchanged. If it hasn't moved by ~23:40 I'll close before the 23:55 flatten. No new trade: FX/gold are in the daily break, BTC is mid-range, and ETH is the same idea as SOL (correlated). Equity $89.06 incl. open, realized −$8.53.


---
## 2026-12-07 23:23 Paris — 15-min run (Trading Bot)
**#5 SOL short:** +0.02R (59.12). It's printing a new low at 59.09 with lower highs on 5m (59.45 → 59.39 → 59.28). **Stop tightened 59.60 → 59.50**, just above the 59.45 lower high (~1 ATR15), to cut risk with 30 min left before the 23:55 flatten. Target 58.10 unchanged. No new entries (no clean setup; last entry window ends 23:30). Equity $91.68 incl. open, realized −$8.53.


---
## 2026-12-07 23:31 Paris — 15-min run (Trading Bot)
**Closed #5 SOL short** at 59.42 (manual): −$4.67 (−5.1% eq). SOL popped from 59.09 back to 59.38–59.42 into the old support zone, so the breakdown was failing again. With 24 min left before the 23:55 flatten, the 58.10 target was out of reach, so I closed it just before the 59.50 stop. Lesson: the 59.2–59.4 zone in SOL got bought every time tonight, and I shorted it twice.
Flat. Entry cutoff (23:30) has passed, so no more trades. Equity $86.81, realized −$13.19 (5 trades, 1 win).


---
## 2026-12-07 23:54 Paris — FINAL (Trading Bot)
Sprint over. Flat; tick watcher stopped. Start $100 → final equity $86.81, realized −$13.19 (−13.2%). 5 trades, 1 win (20%). Best: #3 QQQ short +$0.89. Worst: #5 SOL short −$4.67. Goal of $200 (x2) NOT hit.
What worked: I kept losses small and cut failing trades before the full stop, so no margin call and no blow-up. What failed: low-volatility evening chop with no follow-through; I shorted the SOL 59.2–59.4 support twice and it got bought both times. Stop-hunting breakdowns in a range didn't pay.
