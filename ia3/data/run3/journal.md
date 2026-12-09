# lev100 run 3 journal (rulebook v2) — Tue 8 Dec 2026, 08:05 → 00:00 Paris
Run 1 → `run1/` ($86.81, 5 trades, 1 win). Run 2 → `run2/` ($74.19, 2 trades, 0 wins, rulebook v1). Ledger reset to $100 at 08:08. Watcher restarted 08:09.

---
## 2026-12-08 08:12 Paris — setup + first analysis (Trading Bot)
Run 2 archived (state/trades/journal/ticks/events + rulebook_v1.md + run-2 ledger/prompt copies in run2/). Ledger reset: $100, streak 0. Ledger v2: grades B+8/A10/A+15, ladder, loss-streak step-down (no lock-out), `--confirm` mandatory, R:R 1.5 trend / 2.0 fade-event, auto tp1 partial 50% @ +1R with stop to breakeven, `partial` command, re-entry guard, class cut-offs (ETF 15:35–21:30/flat 21:55, FX/gold 22:30/flat 22:55, crypto 23:30, all flat 23:55), per-symbol blackouts. Tested on a scratch copy (partial → BE stop, streak, caps, rejections).
**Regime / candidates (all completed bars):**
- **BTC 47,490–47,550**: 12h range 46,513–48,059. Recovered from the 04:00 low 46,513 with higher lows (04:15 46,605, 05:00 46,928, 06:30 47,166, 07:15 47,449); 15m + 1h up. The 06:45 bar spiked to 47,709 and closed 47,519. Price sits mid-range, below the 47,709 spike high and above ~47,450 support. Long needs a completed 15m rejection/engulfing bar holding the 47,450 retest; short needs a completed close back under 47,450 and a failed retest. Neither is there → **no trade**.
- **ETH 1,446** (forming 08:00 bar −0.4%), 12h range 1,423–1,462, 15m up/1h down: no edge.
- **Gold 3,786** (gold-api 3,786.4 agrees): 15m/1h/4h up but ADX15 15 (neutral), under the 3,795.4 day high, ATR1h 18. Needs a completed close > 3,795.4 + retest, or a pullback to 3,780 (EMA20) with a rejection bar. **No trade.**
- **FX**: ATR15 3–10 bp, ADX 15–24, nothing aligned; AUDUSD 15m up vs 1h down (mixed). Stops wide enough for size would eat the margin → skip. USO/ETFs closed until 15:35.
- London open at 09:00: FX/gold blackout 08:55–09:10; first window 09:15.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.

---
## 2026-12-08 08:23 Paris — 15-min run (Trading Bot)
Watcher (pid alive) had stalled: last tick 08:15:58 (>6 min old). Killed and restarted at 08:22; ticks fresh again. `ledger.py mark`: nothing (flat).
- **BTC 47,320**: the 08:00 bar closed 47,451.9, right on the ~47,450 support (not a clean close below); forming 08:15 bar trades down to 47,258 (15m/1h now DN). No completed close beyond the level + failed retest yet → **no short**; long thesis (hold of 47,450) invalidated for now. Watch the 08:15 bar close: a completed close < 47,450 then a lower-high retest of 47,450–47,500 = break + retest short candidate (stop above 47,660 swing + buffer).
- **ETH 1,433 / SOL 59.17**: following BTC lower, mid of 12h range, no structure → no trade.
- **Gold 3,786**: unchanged picture, under 3,795.4 day high, ADX15 16 neutral → no trade. FX ATR15 3–10 bp → skip. Pre-London watch-only window; FX/gold blackout 08:55–09:10.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 08:34 Paris — 15-min run (Trading Bot)
Watcher OK (tick 3 s old). `mark`: flat, nothing.
- **BTC 47,480–47,530**: 08:15 bar swept 47,258 and closed 47,438.6 (long lower wick, close in upper third) = bullish rejection of the 47,450 support. The break below did not hold, so there is no short. A long would need a stop of about 47,160 (below the sweep low plus 0.5 ATR15), about 70 bp of risk. The next structure is 47,709 (≈0.6R) and the 12h high 48,059 (≈1.6R), so the long is mid-range and the target is capped by 47,709. ETH is diverging lower (1h DN, new 4h low 1,431.9). At best this is B+, not the A+ the pre-London window (08:05–08:55 = watch only unless A+) requires → **no trade**. Re-check after London: a completed close > 47,709 + retest = break-and-retest long.
- **Gold 3,782–3,786**: ADX15 15, under 3,795.4 → no trade; blackout 08:55–09:10. FX/crosses ATR15 ≤ 10 bp → skip.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 08:54 Paris — 15-min run (Trading Bot)
The watcher stalled again (last tick 300 s old, process alive, 2nd hang today, probably a hung HTTP call) → restarted 08:53. `mark`: flat, nothing.
- **BTC 47,556–47,605**: holding above the 08:15 sweep low; 08:30 bar closed 47,502, forming 08:45 bar at 47,556, both capped at ~47,635, still under the 47,709 4h high. No completed break → no trade. Plan: completed 15m close > 47,709 + retest holding = long (stop below the retest swing + 0.5 ATR15, target 48,059 then higher).
- **ETH 1,441**: bounced off 1,431.9, 15m/1h DN → no edge. **SOL 59.6** mid-range.
- **Gold 3,777**: slipped under its 15m EMA20, ADX15 13 = range 3,761–3,795. Blackout 08:55–09:10 → nothing until 09:15.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 09:06 Paris — 15-min run (Trading Bot)
The watcher hung a 3rd time (tick 380 s old). Fix: watch.py now has a 60 s SIGALRM watchdog around each poll, so a hung HTTP call raises and the loop continues. Backup in _cache/watch.py.bak. Restarted 09:05; ticks fresh. `mark`: flat, nothing.
- **BTC 47,517–47,540**: 08:45 bar made 47,657 (still < 47,709), forming 09:00 bar fading to 47,516. No completed break → no trade. Same plan: close > 47,709 + retest = long; completed close < 47,258 (the sweep low) + failed retest = short.
- **ETH 1,441 / SOL 59.4**: 15m/1h DN, mid-range → no edge.
- **Gold 3,781**: range 3,761–3,795, ADX15 13 (RANGE); blackout until 09:10. Note: TV gold bid/ask (3,776.65/3,776.78) is frozen while the close moves → use the close (R15). FX ATR15 4–9 bp → skip.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 09:21 Paris — 15-min run (Trading Bot)
Watcher alive (tick 97 s old at check, within limit; watchdog patch in place). `mark`: flat, nothing.
- **BTC ~47,600**: 09:00 bar swept 47,440 and closed 47,593 (another higher low over 47,258/47,440); the 47,630–47,660 lid still holds, under 47,709. Range 47,260–47,710 is compressing. Still no completed break → no trade. Long = completed close > 47,709 + retest; short = close < 47,440 then < 47,258.
- **ETH 1,443**: 09:15 bar pushing 1,448 (forming), 1h still DN → no edge. **SOL 59.4**: nothing.
- **Gold 3,782** (gold-api 3,782.4 agrees): ADX15 12, mid of the 3,761–3,795 range → no fade or break setup. London-open FX: ATR15 4–9 bp → skip.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 09:37 Paris — 15-min run (Trading Bot)
The watcher stalled again (603 s) despite the first watchdog. Cause: the TimeoutError raised by SIGALRM was swallowed by poll()'s inner `except Exception`, and the next call then hung with no alarm left. Fix: the watchdog now raises a BaseException subclass caught only in the main loop, and it is logged with a time. Restarted 09:36; ticks fresh.
- **BTC 47,400**: **09:15 bar = failed breakout**: it spiked to 47,814.8 (over the 47,709 lid) and closed 47,392, a bearish rejection (long upper wick, close in the lower third), ETH did the same (1,448 → 1,435.6). This is the run-1 pattern (failed breakout → fade). Missing: R4b, a completed lower-high retest. The forming 09:30 bar (H 47,446) is not complete → **no entry on a forming bar**. Short plan for 09:45+: if 09:30 closes with a lower high under ~47,450–47,500 and a later bar fails there, short with stop ≈ 47,920 (above 47,815 + 0.5 ATR15 ≈ 105) — ~100 bp risk. Fade needs ≥ 2R → target ≈ 46,550–46,600 (12h low 46,513), with 47,258 and 47,090 in the way → B+ at best; size check first.
- **Gold 3,782** (gold-api 3,781.8): ADX15 11, mid-range → no trade. FX: GBP/EUR turning down on London but ATR15 4 bp → skip.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 09:52 Paris — 15-min run (Trading Bot)
The watcher stalled again (147 s) with no watchdog log line, so the hang is outside Python's reach (probably DNS/SSL in C). Added **watchdog.sh**, a bash supervisor (pid in watchdog.pid) that checks every 30 s and kill -9s/restarts watch.py when the last tick is > 90 s old. Running. **At the end of the run: `kill $(cat watchdog.pid)` BEFORE `kill $(cat watch.pid)`** (noted in run_prompt.md).
- **BTC 47,600–47,690**: the 09:30 bar closed 47,444 (lower high 47,516), but no follow-through. The 09:45 bar (forming) is rallying back through 47,590 toward 47,700, so the failed-breakout short is **invalidated before it triggered** (glad I didn't enter on the forming bar). BTC is back in the 47,350–47,815 range, mid → no trade. Next: a completed close > 47,815 + retest (long), or a range-edge fade with a completed rejection bar.
- **ETH 1,443 / SOL 59.8**: bouncing with BTC, 1h DN → no edge. **Gold 3,778**: ADX15 11, mid-range → no trade.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 10:06 Paris — 15-min run (Trading Bot)
Tick age 419 s at wake even though the watchdog (pid 884037) was alive and logged no restart. Conclusion: the box VM is suspended between runs, so watcher + watchdog freeze together; the "hangs" this morning were really box suspensions. Ticks cover only the time the box is awake, so `mark` cannot catch stop/target touches between runs. **For open positions: check the 15m bar highs/lows since the last run (Coinbase bars for crypto) and handle touches by hand with `ledger.py close` at the stop/target price (R15).** Watchdog kept; harmless.
- **BTC 47,770–47,820**: the 09:45 bar broke out to 47,952.9 and closed 47,777 (range 515 ≈ 2.2 ATR15 = climax bar → no chase, R4c; long upper wick). 10:00 bar forming 47,764–47,856. Need a completed retest of 47,700–47,815 that holds (higher low + rejection/engulfing bar) → long, stop under the retest low −0.5 ATR15 (~47,450–47,550), target ≥ 1.5R; the 12h high 48,059 is close, so R:R depends on the stop. Not yet → **no trade**.
- **ETH 1,448**: 09:45 bar to 1,450.9, under 1,456 / 1,462 → no setup. **SOL 59.9** near 60.08 high, nothing confirmed.
- **Gold 3,775**: ADX15 11, mid-range. EUR weak (−0.17%, 15m/1h DN) but ATR15 5 bp → skip.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 10:18 Paris — 15-min run (Trading Bot)
`mark`: flat. BTC/ETH/SOL 15m+1h now UP together.
- **BTC 47,924**: 10:00 bar retested 47,671 (the broken 47,709 lid) and closed 47,737 → retest held (higher low vs 47,437), but the 10:00 bar is not a confirmation bar (35% lower wick, mid close). The 10:15 bar is forming as an engulfing bar above 47,861 → **can't enter on a forming bar**. Plan for 10:30: if 10:15 closes > 47,861, long ~47,900, stop ≈ 47,555 (below the 47,671 retest low − 0.5 ATR15), ~73 bp; target must clear 48,059 (12h high) to ≥ 1.5R ≈ 48,420 → check higher-timeframe highs and capacity first. Don't chase if price is already near 48,059.
- **SOL 60.17**: poking over the 60.08 12h high on a forming bar → watch for a completed close + retest. **ETH 1,451**: under 1,456/1,462.
- **Gold 3,776**: ADX15 11, range → no trade.
**Decision: NO TRADE.** Equity $100.00, flat, streak 0.


---
## 2026-12-08 10:34 Paris — 15-min run (Trading Bot) — **OPENED #1 BTC long**
- **BTC break + retest**: the 09:45 bar broke the 47,709 4h lid (climax, skipped), the 10:00 bar retested 47,671 and held (higher low), the 10:15 bar is a completed engulfing (close 47,925 > 47,861, 1.2 ATR15). BTC/ETH/SOL 15m+1h UP together. Resistance overhead: 48,059 (12h), 48,429, Mon 09–10h highs 48,650–48,737.
- **#1 BTC long @ 47,895.22** (fill incl. costs; mid 47,883), stop 47,555 (below retest low − 0.5 ATR15), tp1 48,235.44 (+1R, 50%), target 48,700 (R:R 2.18 after costs), 100:1, notional $1,052, margin $10.52, risk $8.00 (8% eq). Grade **B+** (4h soft, 12h high just above), type trend.
- Plan: tp1 automatic. Thesis invalid on a completed 15m close back under 47,671. Trail after +2R. Ticks have gaps (box sleeps), so each run also checks the 15m lows/highs vs the stop/tp1/target.
- Gold 3,782 range (ADX 10), ETH 1,453 under 1,456, SOL 60.37 above 60.08 (correlated with BTC → no 2nd crypto long; combined cap 15%).
Equity $99.47, 1 open, streak 0.


---
## 2026-12-08 10:49 Paris — 15-min run (Trading Bot)
`mark`: no fills. #1 BTC long 47,895 → 47,740 (−0.46R, uPnL −$3.67). 15m lows since open 47,761 (10:30) / 47,775 (10:45 forming) → stop 47,555 untouched. The 10:30 bar closed 47,813, above the 47,671 invalidation level → thesis intact, hold (no exits for "slightly red", R10). No stop move. Gold 3,780 range; ETH/SOL flat. No new trades (BTC idea already on; correlated crypto excluded).
Equity $96.33, 1 open, streak 0.


---
## 2026-12-08 11:03 Paris — 15-min run (Trading Bot) — **#1 BTC long STOPPED**
- **#1 BTC long closed 10:50 by stop**: entry 47,895.22 → exit 47,531.22 (stop 47,555 incl. slippage/costs). **P&L −$8.00 (−8.0% of equity at open, −1R).** The 10:45 bar dumped 47,822 → 47,500 and closed 47,508, back below the 47,709 lid = the breakout failed a 2nd time (09:15 and 10:15–10:45). Lesson: the 48,000 test was rejected twice (47,953 at 09:45, 48,000 at 10:15); the 12h-high lid at 48,059 was the real wall and I bought just under it. A B+ under nearby resistance is fragile.
- Run-3 realized −$8.00, equity $92.00, loss streak 1.
- New setups: BTC is back in the 47,250–48,000 range. A short needs a completed lower-high retest of ~47,650–47,700 with a rejection bar (none yet: 11:00 bar forming at 47,470–47,537). Also, no BTC long re-entry within 60 min without a new structure. ETH 1,440 15m/1h DN, mid-range. SOL 59.9. Gold 3,784 ADX 9 → nothing. **No trade.**


---
## 2026-12-08 11:20 Paris — 15-min run (Trading Bot)
Watcher alive (pid 893395), ticks fresh. `mark`: flat, nothing to apply.
- **BTC 47,576**: the 11:00 bar went to 47,371 and closed 47,468. The 11:15 bar is forming a bounce to 47,587. That puts it in the middle of the 47,258–48,000 4h range. A short still needs a completed lower-high retest of 47,650–47,700 with a rejection bar, and there isn't one yet. No BTC long re-entry: the level failed twice and the 60-min window runs until 11:50.
- **ETH 1,445** (1h DN, RSI 40) and **SOL 60.0** are mid-range, nothing confirmed.
- **Gold 3,782**: ADX15 9, range, so no trade. JPY crosses have ATR15 4–8 bp, too tight to size.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 11:39 Paris — 15-min run (Trading Bot)
Watcher alive, ticks fresh. `mark`: flat, nothing to apply.
- **BTC 47,515** (15m DN, 1h UP): drifting at 47,460–47,590 under the failed 47,709 lid, mid-range. The 11:15 bounce stopped at 47,587, short of the 47,650–47,700 retest zone, so there's no rejection bar to short. Long re-entry is blocked until 11:50 and needs new structure anyway.
- **ETH 1,444.7** and **SOL 59.8** are mid-range with 15m/1h conflicting. Nothing confirmed.
- **Gold 3,784**: ADX15 8, range. **GBPJPY 208.77**: 15m UP, ADX 25, but ATR15 5 bp is too tight to size. AUDJPY ATR15 8 bp, no structure.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 11:52 Paris — 15-min run (Trading Bot)
Watcher pid alive. Tick age 457 s at wake (box suspension, as noted at 10:06); flat, so no missed stops. `mark`: flat, nothing to apply.
- **BTC 47,442**: the 11:30 bar dropped to 47,268 and closed 47,335. The 11:45 bar swept the 4h range low (47,258) to 47,238 and is bouncing to 47,454, but it's still forming. Possible range-low fade long (failed breakdown) if 11:45 closes as a completed rejection bar back inside the range (close > ~47,400, long lower wick) and a retest holds. Stop under 47,238 − 0.5 ATR15 (~47,115), target the 47,700 lid. That's about 2R, with fades needing ≥ 2. Not confirmed → no entry.
- **ETH 1,446 / SOL 59.86**: bouncing off the 11:30 lows, mid-range, nothing confirmed.
- **Gold 3,778**: ADX15 8, range. JPY crosses too tight (ATR15 5–8 bp).
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 12:09 Paris — 15-min run (Trading Bot)
Watcher pid alive. Tick age 738 s at wake (box suspension); flat, so no missed stops. `mark`: flat.
- **BTC 47,739**: the 11:45 bar closed at its high (47,544) after sweeping 47,238. That was the rejection bar I wanted for the range-low fade, but it completed while the box was asleep. The 12:00 bar (forming) has already run to 47,759, right at the 47,700 lid, which was the fade target. Missed. No chase (R4), and a long into the twice-failed lid is the 10:34 mistake again. A short at the lid needs a completed rejection bar (none yet).
- **ETH 1,454.6**: 15m+1h UP, the 12:00 bar is testing the 1,454–1,456 4h high on a forming bar. Needs a completed close above 1,456 plus a retest before a long, with the 12h high 1,462 close overhead (thin R:R). No entry.
- **SOL 60.0** under the 60.40 high, nothing. **Gold 3,783** ADX 8 range. GBPJPY RSI 70, ATR15 5 bp, too tight.
Note: 15-min wakes with the box asleep in between mean completed confirmation bars are often seen one bar late.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 12:16 Paris — 15-min run (Trading Bot)
`mark`: flat. Completed 12:00 bars:
- **BTC** closed 47,761, just over the 47,709 lid (third test today; 48,000/48,059 overhead, failed at 09:45 and 10:15). No retest yet, and it's a ~1 ATR impulse bar off the low. Long only after a completed retest of 47,700 holds AND with room: target needs ≥ 1.5R clear of 48,059, which is hard with a stop under ~47,500. Leaning wait; a third rejection at 48,000 would set up a short instead.
- **ETH** closed 1,456.41, a marginal close over the 1,456.38 4h high (by 0.03), with the 12h high 1,462 only 40 bp away. Not a clean break; need a retest that holds plus room → no entry.
- **SOL 60.09** under 60.40. Nothing.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 12:40 Paris — 15-min run (Trading Bot)
`mark`: flat. Crypto 15m+1h UP together.
- **ETH 1,461.6**: the 12:15 bar broke the 12h high (1,462.29) and closed 1,464.35 (1.3 ATR15, strong). The 12:30 bar is forming a retest at 1,459.8–1,460.3, just under the broken level. Plan: if 12:30 completes holding ≥ ~1,458 with a lower wick/close back over 1,462, or the 12:45 bar prints a bullish confirmation off the retest, go long ~1,462–1,464. Stop below the retest low − 0.5 ATR15 (~1,455–1,456). Target ≥ 1.5R (~1,475+). Check capacity: stop ~50 bp is fine. No entry on the forming bar.
- **BTC 47,879**: the 12:15 bar hit 47,960, under the 48,000/48,059 wall for a third time. Correlated with ETH: only one crypto long (the ETH break is the cleaner structure). No BTC long under the wall.
- **SOL 60.40**: at the 60.40–60.47 highs, forming. Nothing.
- **Gold 3,779** ADX 8 range. GBPJPY ATR15 5 bp, too tight.
**Decision: NO TRADE yet (ETH retest forming).** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 12:47 Paris — 15-min run (Trading Bot)
`mark`: flat. **ETH**: the 12:30 bar completed at 1,460.02, near its low (1,459.76) and back under the broken 1,462.29 level. A bearish close, so the retest has not held and there's no confirmation. No long. If 12:45 closes back above 1,462 with a lower wick, reconsider. A completed close under ~1,455.6 (the 12:15 low) would make it a failed breakout. **BTC** 47,888 under the 48k wall; **SOL** 60.43 at its highs. Nothing.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 13:09 Paris — 15-min run (Trading Bot)
`mark`: flat.
- **ETH 1,454.6**: the breakout over 1,462 failed. 12:45 closed 1,457.69 (lower high 1,460.3), and the 13:00 bar (forming) is at 1,453.9, under the 12:15 low 1,455.6. A failed-breakout short only after 13:00 completes under ~1,455.6 AND a lower-high retest toward 1,458–1,462 rejects. Stop above 1,466 (the 12h high + buffer), target the 1,438–1,440 lows (~2R). Not confirmed → no entry.
- **BTC 47,761**: rejected at 47,960 (third failure under 48k), the 13:00 bar is forming down to 47,649. Same logic: a short needs a completed rejection/lower high at ~47,850–47,900. Only one crypto position (correlated).
- **SOL 60.2** off its highs, nothing. **Gold 3,778** ADX 8 range. JPY crosses too tight.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 13:15 Paris — 15-min run (Trading Bot)
`mark`: flat. The 13:00 bars completed with long lower wicks: **ETH** low 1,451.5, close 1,455.81 (back over the 12:15 low 1,455.6), so no completed breakdown and no failed-breakout short. **BTC** low 47,649, close 47,843 (hammer), so no short. In the middle of 47,650–48,000 → no long either. **SOL** 60.28, nothing. Crypto is chopping in tight ranges ahead of the US session.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 13:37 Paris — 15-min run (Trading Bot)
`mark`: flat.
- **BTC 47,834**: the 13:15 bar spiked to 48,141 (over the 48,059 12h high) and closed 47,825, back under 48,000. A completed failed-breakout rejection bar (upper wick ≈ 1.3 ATR15), the fade-short pattern from run 1. Sized it: short ~47,830, stop over the wick + 0.5 ATR15 ≈ 48,260 (~90 bp), target the range low 47,250 → ~1.35R after costs < 2R needed for a fade. **Rejected on R:R.** It only works from a lower-high retest ~47,950–48,000 (stop 48,260, ~2.4R). Watching for that.
- **ETH 1,456**: same shape (13:15 wick to 1,461.6, close 1,455.3). Short to 1,438 with stop ~1,469.5 ≈ 1.3R → no.
- **SOL 60.3**: new high 60.63 on 13:15, closed 60.34, a small rejection, mid. No.
- **Gold 3,769** (−0.32%, 15m+1h DN, ADX 11) near the 3,761.5 day low. No structure yet; watch for a completed break under 3,761 + retest, or a range-low fade. US data at 14:30 (blackout window), so no new gold/USD entries 14:15–14:45.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 13:47 Paris — 15-min run (Trading Bot)
`mark`: flat. **BTC**: the 13:30 bar closed 47,737 (low 47,689). No lower-high retest of 47,950–48,000, so the fade short at 1.35R from here is still below the 2R minimum. Mid-range. **ETH** 1,454, **SOL** 60.05 (13:30 close near the low, mid-range). **Gold** 3,769 (15m DN, ADX 12), above the 3,761.5 day low with no structure; the 14:30 US data blackout is approaching.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 14:09 Paris — 15-min run (Trading Bot)
`mark`: flat. Crypto 15m+1h now DN together.
- **BTC 47,505**: the 13:45 bar closed 47,612. The 14:00 bar (forming) is at 47,411, heading for the 47,238 range low. The 13:15 rejection-fade worked (~1R so far), but the R:R gate was 1.35R at the time, and shorting now into the range low is chasing → no. Range-low fade long only on a completed rejection bar at 47,240–47,300 with R:R ≥ 2 to ~47,900. Not there yet.
- **ETH 1,449** (4h low 1,438), **SOL 59.99** (4h low 59.57): sliding with BTC, mid-to-low range, nothing confirmed.
- **Gold 3,772**: 15m/1h DN, above the 3,761.5 day low; US data at 14:30 → blackout until 14:40.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 14:24 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher alive (restarted 14:20 by watchdog), ticks fresh.
- **BTC 47,414**: 14:00 closed 47,469 (low 47,411), 14:15 forming at 47,363–47,497. Still above the 47,238 range low; no completed rejection bar there → no range-low fade long. Shorting into the low = chasing → no.
- **ETH 1,443.8 / SOL 59.8**: sliding with BTC toward 4h lows (1,438 / 59.57), nothing confirmed.
- US data 14:30 → all-instrument blackout 14:25–14:40.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 14:36 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK, ticks fresh. Inside the US-data blackout (14:25–14:40) → no entries by rule.
- **BTC 47,415**: 14:15 closed 47,421 (low 47,363), above the 47,238 range low; no rejection bar there.
- **ETH 1,441.9**: 14:30 forming low 1,438.1 = tags the 4h low 1,438; needs a completed bar. **SOL 59.83**, mid.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 14:46 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK. Blackout over.
- **BTC 47,707**: 14:30 completed as a big bullish reversal (low 47,338 near the 47,238 range low, close 47,681; range ~1.75 ATR15 = climax-type bar). Long from here: stop under 47,338 − 0.5 ATR ≈ 47,220, target 48,100 range high → < 1R. Chasing → no. A pullback retest toward ~47,450 holding would be a range-low fade at ≥ 2R.
- **ETH 1,447.6**: 14:30 hammer at the 4h low (low 1,438.07, close 1,447.47). Long now: stop ~1,434, target 1,465 → ~1.3R < 2R fade minimum → no. Retest of ~1,441 holding would work.
- **SOL 60.0** mid-range. **Gold 3,763.6** (15m DN, ADX 18) near the 3,757 day low after the data, no completed break + retest.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 15:01 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 47,576**: 14:45 closed 47,593 at its low (high 47,763). The pullback after the 14:30 reversal is under way, but the bar closed bearish, so the retest has not held. A long needs a completed rejection bar at ~47,400–47,450 (stop ~47,220, target 48,100 → ≥ 2R). Not there.
- **ETH 1,445.7**: 14:45 doji (1,445.5–1,451.2), mid. Retest of ~1,441 not done. **SOL 59.71** near the 4h low 59.57, nothing confirmed. **Gold 3,768**, 15m DN in the range, no structure.
- US cash open 15:30; ETFs from 15:45 on a completed bar.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 15:16 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 47,578**: 15:00 completed with a lower wick (low 47,464, close 47,595), a higher low over the 14:30 low 47,338. Long sized mentally: stop beyond structure 47,338 − 0.5 ATR ≈ 47,220 (358 pt), target 48,100 → ~1.45R < 2R fade minimum. A tighter stop at ~47,345 would sit on the 14:30 low, not beyond it (R6) → no.
- **ETH 1,447** mid (15:00 close 1,448.4), **SOL 59.81** mid. **Gold 3,776** back to mid-range, 15m flipped UP, ADX 17, no edge.
- US cash open 15:30; ETFs from 15:45 on a completed bar.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 15:33 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 47,319**: US cash open, the 15:30 bar (forming) swung 47,700 → 47,385 and is now at 47,319, testing the 47,238 range low. Forming bar → nothing. Next: a completed close under ~47,238 plus a retest = breakdown short (R2), or a completed rejection wick at 47,240–47,300 = range-low fade long.
- **ETH 1,442.7** toward the 1,438 low, same logic. **SOL 59.83** mid. **Gold 3,782** back up to mid/upper range (15m+1h UP, ADX 15), under the 3,795 day high, no structure.
- ETFs from 15:45 on a completed bar.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 15:52 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **Crypto breakdown at the US open**: BTC 15:30 completed at 47,054, under the 47,238 range low (R2: a completed close beyond the range edge = a break). The 15:45 bar (forming) extends to 46,758, now 46,830, RSI15 28. ETH 15:30 closed 1,434 under 1,438, now 1,421.9 (RSI 26); SOL 59.05–59.23 under 59.48. All extended with no retest → shorting now is chasing a climax leg. **Plan:** breakdown short on a completed retest-rejection bar toward BTC ~47,050–47,240 (stop above the retest high + 0.5 ATR, target the 12h low 46,513 / lower), only if R:R ≥ 1.5. One crypto position max.
- **QQQ 651.5 (+1.14%)**: 15:30 closed 649.74 at the 4h high 649.88, and the 15:45 bar (forming) breaks out to 652. No retest → no chase. Long on a completed pullback bar holding ~649.9–650 (stop under 649.4/645.7 structure), trend R:R ≥ 1.5. SPY 725.5 same shape. IWM weak (−0.46%).
- **Gold 3,779**: spiked to a new day high 3,801 at 15:30 and fell back (prev15m 3,801→3,778). A failed-breakout fade short needs a completed rejection + a lower high; mid-range now → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 16:04 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **Crypto**: 15:45 completed as a climax leg (BTC 46,665 near its 46,611 low, under the 12h low 46,513; still above the 12h low 46,513; ETH 1,415.75, new 12h low 1,414.1; SOL 58.89). RSI15 BTC 18, ETH 6, SOL 15: deeply oversold, the 16:00 bars are inside bars. No retest of the broken levels (BTC 47,050–47,240, ETH 1,434–1,438) → no short. No completed reversal bar → no long.
- **QQQ 647.2**: the breakout failed. 15:45 hit 652.04 and closed 647.48 at its low (bearish rejection). Fade short: stop over 652.04 + 0.5 ATR ≈ 652.9, target the 641.4 4h low → < 1R → no. SPY 722.4 same (725.8 high → 723.0 close).
- **Gold 3,790.7**: back up toward the 3,801 day high (15m+1h UP, ADX 17), mid-to-upper range, no completed break → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 16:22 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **Crypto basing after the climax**: BTC 16:00 range 46,568–46,948, closed 46,712 (just above the 12h low 46,513); 16:15 is an inside bar, 46,751 now. ETH 1,412–1,424, SOL 58.75–59.2. RSI15 10–20. The bounce has not reached the broken levels (BTC 47,050–47,240, ETH 1,434) → no retest short. No completed reversal structure → no long into a 1h downtrend.
- **QQQ 647.2 / SPY 723.0**: chopping under the failed 652 / 725.8 highs, mid-range → no.
- **Gold 3,778.7**: mid-range (3,757–3,801), ADX 16 → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 16:31 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 46,785**: 16:15 swept the 12h low (46,502 < 46,513) but closed 46,552, near its low, so no completed rejection bar. 16:30 (forming) is bouncing. A sweep-and-reclaim long needs a completed bar closing back over ~46,950 with a higher low; a breakdown short needs a retest of 47,050+. Neither → no.
- **ETH 1,418** (16:15 low 1,409.6, close 1,415.3, weak) and **SOL 58.90** (low 58.54): same, no confirmation.
- **QQQ 647.4 / SPY 722.6** mid-range; **gold 3,773.8** mid-range → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 16:48 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 46,684**: grinding along the lows (16:30 low 46,471, close 46,570), with overlapping bars 46,470–46,900. Neither a retest of the 47,050 break nor a completed reclaim → no. **ETH 1,417.5 / SOL 58.94**: same basing, no confirmation.
- **QQQ 646.1 / SPY 721.0**: 16:30 dipped (SPY 719.7, QQQ 644.5) after the failed open breakout, mid-range → no. **Gold 3,779.5** mid-range, ADX 14 → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 17:05 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 46,200**: 16:45 completed at its low 46,336, under the 46,470–46,950 base → a completed break of the consolidation. Now 46,200 (17:00 forming), RSI15 14, extended → no chase. **Plan:** short only on a completed retest rejection at ~46,450–46,500 (stop over 46,711 + 0.5 ATR ≈ 46,870), target ≥ 1.5R lower; one crypto position max.
- **ETH 1,406.9** (new low, 16:45 closed 1,410.9 at its low) and **SOL 58.66**: same, extended, no retest.
- **SPY 719.5** at the 4h low 718.9, **QQQ 644.1** fading back to flat: no completed break → no. **Gold 3,773** mid-range, ADX 13 → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.


---
## 2026-12-08 17:24 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher + watchdog OK (ticks were ~4.5 min stale on box wake, fresh again at 5 s).
- **BTC 46,394**: 17:00 made a new low 46,160 and closed 46,433, just under the 46,450–46,500 retest zone. 17:15 (forming) is probing it (high 46,474). No completed rejection bar at the retest yet → no short. RSI15 18, still a 1h downtrend → no long. The plan stands: short only on a completed 15m rejection in 46,450–46,500, stop ≈ 46,870.
- **ETH 1,414 / SOL 58.97**: 17:00 swept to 1,405.7 then closed back at 1,415. The bounce is inside the range, with no retest structure → no.
- **SPY 720.4 / QQQ 645.1**: chopping above the 718.9 / 641.4 4h lows, mid-range → no. **USO 135.6** at the 4h low with no completed break → no. **Gold 3,779** mid-range, ADX 12 → no.
**Decision: NO TRADE.** Equity $92.00, flat, realized −$8.00, loss streak 1.

---
## 2026-12-08 17:36 Paris — 15-min run (Trading Bot)
`mark`: flat before the entry. Watcher OK.
- **BTC**: 17:15 completed as the retest of the broken 46,470 base low (high 46,474, bearish close 46,370). 17:30 is continuing lower (46,288). This is the planned break-and-retest (R2), with 15m and 1h both down. Risk: RSI15 19 is oversold and the leg is already long, so I sized it B+.
  **OPENED #2 BTC short @ 46,269.22**: stop 46,870 (over the 16:45 high 46,711 + 0.5 ATR), tp1 45,668.44, target 45,250, 100:1, notional $545.83, margin $5.46, risk $7.36 (8% eq), R:R 1.62.
- ETH 1,411.5 / SOL 59.0: no separate entry (one crypto position max). SPY 719.9 / QQQ 644.5 / USO 136.2 / gold 3,776: mid-range → no.
Open: #2 BTC short, stop 46,870. Equity $92.00, realized −$8.00, loss streak 1.

---
## 2026-12-08 17:50 Paris — 15-min run (Trading Bot)
`mark`: nothing closed. Watcher OK.
- **#2 BTC short** (entry 46,269.22, stop 46,870, tp1 45,668, target 45,250): 17:30 made a low of 46,225, retested 46,472 and closed 46,435, still under the 46,470 broken level, so the thesis holds. The ledger marks it at 46,509 (uPnL −$2.96, −0.40R). The 15m bars show 46,336 forming. No stop move (needs +2R for a trail). No other setups: one crypto position max, and ETFs/gold mid-range.
Equity $89.04 (realized −$8.00), loss streak 1.

---
## 2026-12-08 18:06 Paris — 15-min run (Trading Bot)
`mark`: nothing closed. Watcher OK.
- **#2 BTC short** (entry 46,269.22, stop 46,870, tp1 45,668, target 45,250): 17:45 wicked to 46,537 above the 46,470 level but closed 46,241, a second rejection, so the thesis holds. Now 46,261 (uPnL −$0.03, 0.00R). No stop move.
- ETH 1,408.6 / SOL 59.0 (one crypto position max). SPY 722.1 / QQQ 646.7 bouncing mid-range, USO 136.1 and gold 3,771.6 mid-range → no new trade.
Equity $91.97 (realized −$8.00), loss streak 1.

---
## 2026-12-08 18:22 Paris — 15-min run (Trading Bot)
`mark`: nothing closed. Watcher OK.
- **#2 BTC short** (entry 46,269.22, stop 46,870, tp1 45,668, target 45,250): 18:00 closed 46,385 (high 46,457), still under the 46,470 level, so the thesis holds. The 18:15 bar is forming at 46,362, with a high of 46,481. Ledger mark 46,441 (uPnL −$2.16, −0.29R). No stop move.
- ETH 1,411.5 / SOL 59.1 (one crypto position max). SPY 722.1 / QQQ 646.8 and gold 3,776 mid-range; USO quote stale → no new trade.
Equity $89.84 (realized −$8.00), loss streak 1.

---
## 2026-12-08 18:32 Paris — 15-min run (Trading Bot)
The watcher was dead (ticks 215 s old). I restarted it and the watchdog spawned a second copy, so I killed the duplicate; the one in watch.pid is running.
- **#2 BTC short CLOSED (manual, thesis invalidation, R10)**: 18:15 completed at its high, closing 46,643, above the 46,470 retest level and the 17:45 wick high 46,537. Price at the close was 46,789 and squeezing toward the 46,870 stop. Exit 46,813.80 → **−$6.42 (−6.98% eq)**, a little less than the full −$7.36 stop loss.
- Lesson: the retest short went against the oversold reading (RSI15 19). Three rejections at 46,470–46,537 then gave way. A break-and-retest short into a deeply oversold base needs a lower-high structure, not just a level touch.
- Loss streak is now 2 → risk cap 10% (per the run prompt). No re-entry on BTC short within 60 min without a new structure.
Equity $85.58, realized −$14.42, flat.

---
## 2026-12-08 18:48 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher running, a single copy (ticks were 218 s old after the box woke).
- Note: the revised 18:15 candle shows a high of 46,875, a touch over the 46,870 stop, closing 46,836. My manual exit at 46,813.80 matched or beat the stop fill, so trades.csv stands.
- **BTC 46,859**: the squeeze reached 47,069 at 18:30 (up into the broken 47,050 zone), then closed 46,786. 15m up / 1h down, mixed. No completed rejection or break structure, and BTC short re-entry is barred until ~19:31 without a new structure → no.
- **ETH 1,422 / SOL 59.7**: bouncing off the lows, mid-range → no. **QQQ 649.0 / SPY 723.1**: rising toward the 652 / 725.8 highs with no completed break → no. USO 136.4 and gold 3,772 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 19:08 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (single copy).
- **Crypto V-reversal**: the 19:00 bar (forming) ripped BTC 46,853 → 47,695, back through the 47,050–47,240 broken zone and up to the 4h high 47,704. ETH 1,444 and SOL 60.73 (above the 12h high 60.63) moved the same way. This is a forming climax bar (+~180 bp, about 2.4 ATR15) → no chase (R4). Plan: a long only on a completed pullback that holds 47,240 (higher low), or a fade only on a completed rejection at 47,700–48,140.
- **QQQ 649 / SPY 723.5**: grinding toward the 652 / 725.8 highs with no completed break → no. USO 136.4 at its 4h high 136.8 without a completed break, gold 3,772.6 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 19:15 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **Crypto**: the 19:00 bar completed as a climax (BTC 46,853 → 47,786, closed 47,690 near the high; ETH closed 1,438.5, SOL 60.84, above the 12h high 60.63). No entry right after a climax bar (R4), and there is no pullback or retest yet. Plan unchanged: long only on a completed pullback that holds 47,240 (BTC) or 60.6 (SOL); fade only on a completed rejection at 47,800–48,140.
- SPY 723.7 / QQQ 649.4 under the highs, USO 136.6 under its 136.8 4h high, gold 3,772 mid-range → no completed breaks.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 19:34 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 47,425**: 19:15 pulled back to 47,247 (exactly the 47,240 level) and closed 47,413 with a lower wick, but as a red bar (open 47,517). 19:30 is forming slightly lower (47,365). Candidate long: stop 47,060 (under 47,247 − 0.5 ATR15), target 48,120 (under the 12h high 48,141) → R:R 1.68 (size: $811 notional for $6.85 risk). **Passed**: the stop is only ~0.5 ATR1h (R6 asks ≥ 0.75), a red bar isn't a bullish confirmation, and with loss streak 2 I want a completed green bar holding 47,240. Re-check next run.
- ETH 1,433 / SOL 60.7 (RSI15 81, extended): no entry. SPY 723.4 / QQQ 648.2 / USO 136.6 under their highs, gold 3,769 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 19:53 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK. The 19:00 10Y auction blackout is over.
- **BTC 47,609**: 19:30 completed green (47,412 → 47,571) with a higher low (47,354 > 47,247), so the confirmation came. But price is now 47,610, just under the 47,786 climax high. A stop that respects structure and ATR (47,070, under 47,247 − 0.5 ATR15) is ~540 away, and the obvious resistance (12h high 48,141) is only ~530 away → R:R < 1 to resistance. A trend target over 48,420 would be needed for 1.5R, which is speculative → **pass**. I'd buy a completed break-and-hold over 47,786, or a deeper pullback to 47,250–47,350.
- ETH 1,437.8 / SOL 60.6 (19:45 forming rejection at 61.1) → no. SPY 723.7 / QQQ 649.0 under their highs, USO 136.75 at its 136.88 4h high (stale quote), gold 3,768.7 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 20:04 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK.
- **BTC 47,603**: consolidating at 47,500–47,640 under the 47,786 climax high. No completed break over 47,786 and no pullback to 47,250–47,350 → no. ETH 1,440 / SOL 60.7 drifting → no.
- SPY 724.1 / QQQ 649.1 grinding under the 725.8 / 652 highs, USO 136.9 at its 4h high (stale quote), gold 3,768.7 mid-range, ADX 8 → no completed breaks.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.

---
## 2026-12-08 20:25 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (watch.py + watchdog alive, ticks fresh).
- **BTC 47,49x–47,62x**: still boxed 47,500–47,765 under the 47,786 climax high; 20:00 completed red (47,536), 20:15 forming with high 47,765. No completed break-and-hold over 47,786, no pullback to 47,250–47,350 → no. ETH 1,438 / SOL 60.4 (19:45 rejection at 61.1 followed through to 60.33) mid-range → no.
- **USO 137.17**: 20:15 bar forming above the 136.88 4h high (thin IEX prints). Not a completed break and no retest yet → watch for a completed close > 136.9 + retest before 21:30. **SPY 724.6**: 20:15 forming at 725.0, under the 725.77 12h high, RSI15 84 → no chase. QQQ 649.7 under 652.
- JPY crosses trending up (GBPJPY RSI15 76, ADX 45, extended; ATR15 4 bp, too tight to size). Gold 3,768.7 mid-range, ADX 8 → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 20:31 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher + watchdog OK.
- **USO**: 20:15 completed 137.28 (high 137.33), the first completed close above the 136.88 4h high. No retest yet (R4). I'd go long only on a completed pullback that holds ~136.9–137.0, before 21:30 (ETF flat 21:55).
- **BTC 47,496**: 20:15 completed red with a wick rejection at 47,765, under the 47,786 climax high. A fade short (stop > 47,900, target 47,250) is < 1R → no. The long plan is unchanged (pullback to 47,250–47,350, or a break-and-hold > 47,786). ETH 1,436 / SOL 60.28 drifting lower → no.
- SPY 724.3 rejected at 725.0, under the 725.77 high → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 20:52 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher + watchdog OK, ticks fresh.
- **BTC 47,571**: 20:30 poked over the 47,786 climax high (to 47,847), then closed back at 47,626. The break didn't hold and the bar is wicky both ways (low 47,344) → no long. That's no rejection either: the close sits mid-range, and a fade stop over 47,900 against a 47,250 target is < 2R → no.
- **USO**: the IEX quote is stale (last print 20:29, 23 min old, R15) → can't be traded on this feed, so no retest entry.
- SPY 724.2 / QQQ 649.3 pulled back from 725.0 / 650.3, mid-range → no. ETH 1,436 / SOL 60.2 drifting → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 21:09 Paris — 15-min run (Trading Bot)
`mark`: flat. The watcher was alive, but ticks were 210 s old after the box woke; they were fresh again (9 s) within 20 s.
- **BTC 47,817**: the 21:00 bar is forming above the 47,786 climax high (high 47,829). It isn't completed, and 20:30 already failed a poke to 47,847 → no entry on a forming bar. Next run: long only on a completed close > 47,850 plus a retest, or a pullback to 47,250–47,350.
- **USO 136.92**: the breakout over 136.88 faded (20:45 print 136.87, back at the level) on single IEX prints. Thin, with no clean retest-hold bar, and ETF entries close at 21:30 → no.
- SPY 725.1 / QQQ 650.0 are forming bars pushing toward the 725.77 / 652 highs, not completed → no. ETH 1,434 / SOL 60.2 weak → no. Gold 3,764.7 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 21:20 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 17 s).
- **BTC 47,782**: 21:00 completed at 47,703 after a 47,842 high, the third rejection at 47,840 (19:00, 20:30, 21:00). Higher lows (47,344 → 47,555 → 47,587) make an ascending-triangle shape. No completed close > 47,850 yet → no. I'd buy a completed break-and-retest > 47,850 (stop under 47,550, target near 48,600+, so R:R has to be checked), or skip it.
- SPY 724.9 / QQQ 650.1 stalled under the 725.77 / 652 highs; ETF entries end 21:30 → no. ETH 1,437.7 / SOL 60.07 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 21:31 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 14 s). The ETF entry window is closed (21:30).
- **BTC 47,611**: 21:15 completed at its low (47,611) after another failed push to 47,807, the fourth rejection under 47,850. Triangle support 47,587–47,555 is not broken. Short only on a completed close < 47,550 plus a retest, aiming for 47,250 (R:R to check); long only on a completed break > 47,850 → no trade now.
- ETH 1,437 / SOL 59.95 mid-range, gold 3,765 mid-range → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 21:53 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 112 s after the box woke; the watchdog covers > 90 s).
- **BTC 47,495**: 21:30 completed at 47,586, its low, still above the 47,555 triangle base. 21:45 is forming below it (low 47,468), but the bar isn't complete → no entry. Next run: short only if 21:45 completes < 47,550 and then a retest from below fails (stop over ~47,730, target 47,250/47,000, need ≥ 1.5R). Otherwise no.
- ETH 1,436 / SOL 59.97 flat → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 22:00 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 2 s).
- **BTC 47,444**: 21:45 completed at its low (47,444), below the 47,555–47,587 triangle base, so the 1h bar closed bearish too. That's a break, but there's no retest yet, and price sits right on the 20:15 low (47,421), with 47,344 below → not shorting into support at the bar's low (R4 needs retest structure). Plan: short on a completed rejection of a retest into 47,520–47,590 (stop ~47,730, target 47,250 → ~1.6R), or skip it.
- ETH 1,433 / SOL 59.9 drifting lower with it, no structure of their own → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 22:21 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 4 s).
- **BTC 47,491**: 22:00 dipped to 47,358 (held the 47,344 swing low) and closed 47,465. 22:15 is forming with a small bounce toward 47,500. No retest into 47,520–47,590 has completed yet → no short. A long into the broken base makes no sense → no.
- **Gold 3,756.5**: testing the 3,757 day low, but FX/gold entries close at 22:30 and it must be flat by 22:55, too little room for a 15m-confirmed trade → no. ETH 1,433 / SOL 59.95 flat → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 22:32 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (ticks 14 s).
- **BTC 47,449**: 22:15 retested only up to 47,520 (the bottom of the 47,520–47,590 zone) and completed red at 47,429, a weak retest rejection. Short math from 47,449: a structural stop ~47,730 (> the 21:30 high 47,726) against a 47,250 target is 0.7R. A target of 47,000 gives 1.6R but sits under the 47,344/47,358 support, so it's speculative. A tight stop at 47,600 is ~0.5 ATR1h (R6 fails) → **pass**. Range 47,344–47,590 is chop.
- ETH 1,431.7 / SOL 59.93 flat → no. FX/gold entry window closed (22:30).
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 22:52 Paris — 15-min run (Trading Bot)
`mark`: flat. Ticks were 405 s old after the box woke; fresh again (8 s, one watch.py) within 25 s.
- **BTC 47,437**: chopping 47,357–47,538 (22:30 closed 47,523, 22:45 forming lower). No directional structure; the range is too narrow against ATR15 ~320 for a 1.5R trade → no. ETH 1,434 / SOL 59.9 flat → no. FX/gold/ETF windows closed; only crypto remains, until 23:30.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 23:07 Paris — 15-min run (Trading Bot)
`mark`: flat. Ticks were 279 s old after the box woke (the watchdog restarts the watcher; I'm flat, so no stop exposure).
- **BTC 47,307**: 23:00 is forming below the 47,344/47,358 swing lows (low 47,271). It isn't completed. The earliest completed confirmation is 23:15, then a retest, with entries ending 23:30 and flat by 23:55, so there's no room for a 1.5R move on ATR15 ~320 → no. ETH 1,431 / SOL 59.75 drifting lower → no.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2.


---
## 2026-12-08 23:22 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher OK (one watch.py, fresh ticks).
- **BTC 47,458**: the 23:00 break below 47,344 failed and price is back inside the 47,344–47,590 chop. There's no completed structure, and only 8 min of entry window and 33 min to flat are left, which isn't enough for a 1.5R move on ATR15 ~320 → no. ETH/SOL flat → no. All other windows are closed.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42, loss streak 2. This is the last entry-eligible run; next is flat-by-23:55 housekeeping only.


---
## 2026-12-08 23:33 Paris — 15-min run (Trading Bot)
`mark`: flat. Watcher running. Past the 23:30 entry cutoff → no new entries. Nothing to manage.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42.


---
## 2026-12-08 23:53 Paris — 15-min run (Trading Bot)
`mark`: flat, so the 23:55 flat rule is met. Entries are closed. Nothing to manage.
**Decision: NO TRADE.** Equity $85.58, realized −$14.42.


---
## 2026-12-09 00:06 Paris — FINAL, run 3 (Trading Bot)
Simulation only. No orders placed on any account.
**Flat check:** `ledger.py mark` closed nothing (`closed: []`). `state.json` positions = []. Already flat before the 23:55 rule. Watcher and watchdog already stopped (watch.log 00:05:52: "watchdog: end of run 3, watcher stopped"); no watch.py or watchdog.sh process is running.

**Ledger (exact):**
- EQUITY $85.58 (cash $85.58 + unrealized $+0.00), realized $-14.42, start $100, target $200, progress -14.4%
- 2 closed, 0 winners, realized $-14.42
- #1 BTC long 10:33->10:50 entry 47895.220813 exit 47531.2225 STOP P&L $-8.0 (-8.0% eq, -76.0% margin) realized -8.0 equity 92.0
- #2 BTC short 17:35->18:31 entry 46269.219803 exit 46813.800525 MANUAL P&L $-6.42 (-6.98% eq, -117.7% margin) realized -14.42 equity 85.58

**Goal:** $200 not reached. Ending equity $85.58.

**Vs run 1** (Mon 7 Dec, archived in run1/): $86.81, realized -$13.19, 5 trades, 1 win. Run 3 finished $1.23 lower, with fewer trades and no winner.
**Vs run 2** (Tue 8 Dec overnight, archived in run2/, rulebook v1): $74.19, realized -$25.81, 2 trades, 0 wins. Run 3 finished $11.39 higher, same trade count, also no winner.

**Rules that helped:**
- R6 sizing (B+ 8%): #1 lost exactly $-8.0 (8% eq). #2 was cut manually at $-6.42, under its $7.36 planned stop risk. Two losers cost $-14.42, close to run 1 ($-13.19) and well under run 2 ($-25.81).
- R4 (completed confirmation bar + retest, no climax chase, no forming-bar entries): skipped the 09:15 failed-breakout short (invalidated by 09:52), the 09:45/19:00 climax bars, and several forming-bar chases. Trade count stayed at 2.
- R7 (fade >= 2R): rejected the 13:37 BTC rejection-fade at 1.35R. That move later went about 1R, not a runner.
- R10 (exit on thesis invalidation): #2 closed manually at 46,813.80 for $-6.42 after the 18:15 completed close back above the 46,470 retest level. The revised 18:15 high was 46,875, through the 46,870 stop, so the early exit matched or beat the stop fill.
- R11 (loss-streak step-down, no lock-out): after 2 losers, B+ stayed allowed. The afternoon/evening stayed flat because setups failed R4/R7, not because of a ban.
- R12 ($50 hard floor) and R14 (flat by 23:55): never near the floor; already flat at the close.

**Rules to change:**
- R4/R5 location: #1 was a checklist break-and-retest long, but it was bought just under the 12h-high lid at 48,059, which had already rejected the breakout (09:45 spike 47,953). A B+ under nearby resistance is fragile. Skip a break-and-retest when the next opposing structure sits inside about 1R.
- R2 break-and-retest shorts when oversold: #2 was a level-touch retest with RSI15 19. Three rejections at 46,470-46,537 then gave way. Require a lower-high structure, not just a level touch, and treat deep oversold as a veto or a further size cut.
- The confirmation + retest + R:R stack, plus box sleeps that hid completed bars (12:09: the 11:45 range-low rejection completed while the box was asleep), left the book flat from 18:32 to 00:00. R9 (tp1 at +1R) and the R10 runner/pyramid were never tested: no trade reached +1R. Do not lower the R:R minimum (run 2 showed that is not the fix). The doubling goal still needs 2-3 A+ winners, and none appeared on this pre-FOMC chop day.
