# lev100 sprint journal — RUN 2 — SIMULATION ONLY (no real orders anywhere)
**Goal:** $100 → $200 by 08:00 Paris, Tue 8 Dec 2026. **Started:** 00:24 Paris with $100 (ledger reset), leverage up to 100:1.
**Rules:** rulebook.md (run 2). Run 1 archive: run1/ ($100 → $86.81, 5 trades, 1 win).
**Instruments:** crypto BTC/ETH/SOL, gold XAUUSD, FX majors + AUDJPY EURJPY GBPJPY NZDUSD NZDJPY CADJPY. No ETFs (US closed), no oil/silver (delayed).
**Clock:** no entries before 00:15 / after 07:30; flat 07:55; lock at $200; hard floor $50.

---
## 2026-12-08 00:28 Paris — FIRST ANALYSIS, run 2 (Trading Bot)
**Setup done:** run 1 archived to run1/ (state, trades, journal, ticks, events, old run_prompt). Ledger reset to $100. Watcher restarted (ticking every 20 s, now also logging the JPY/AUD/NZD crosses). Gold fix: the TradingView bid/ask for XAUUSD was frozen at 3784.05/3784.56 while its `close` (and gold-api.com) showed ~3793 → prices.py now uses `close` when bid/ask diverge > 3 bp.

**Macro / calendar (Paris):** 00:30 Japan wages & household spending (low), 00:50 Japan Q3 GDP 2nd est. (low), 01:30 AU NAB confidence (low), 04:00 China trade (medium), **04:30 RBA decision (high, hold at 4.85% ~98% priced)**, **05:30 Bullock (high)**. Backdrop: risk-off from Friday's payrolls miss, Fed decision Wed.

**Regime scan:**
- **Gold 3,794.8**: TREND up — 15m/1h/4h above EMA20, ADX15 27, new day high 3,795.1 (prev 1h high 3,781.5). But RSI15 71 and price is at the high: chasing here = buying the top of the move. Plan: pullback long into 3,783–3,787 (breakout area / 15m EMA20 3,775 below), stop under 3,781 (the prev 1h high / breakout level), target 3,835 (~3R). Capacity: stop ~37 bp → 15% risk = $4.0k notional, $40 margin. Also a long on a completed 15m close > 3,795 with follow-through.
- **BTC 47,950**: 4h range 47,300–47,987. The forming 00:15 bar wicked to 48,028 but is at 47,950 → no completed close above the range. Wait: long only on a completed 15m close > 48,000 and a hold/retest; stop under 47,600.
- **ETH / SOL**: ranges (ETH 1,445–1,462; SOL wicked to 58.89 at 00:00 and back to 59.5). SOL's 59.1–59.4 support was bought all evening in run 1 → no shorts there.
- **FX / crosses**: ATR15 only 3–6 bp; ADX 7–20 except USDCAD (29, up). An FX stop wide enough for 15% risk needs ≥ 15 bp ≈ 1h structure, and would tie up most of the margin. AUD pairs are soft into the RBA (AUDUSD 0.6581, AUDJPY 105.54, both 15m/1h/4h down, ADX 18–20): watch for a trend-pullback short in Tokyo, but keep AUD risk light before 04:30.

**Decision: NO TRADE now.** Gold is extended at its high (no pullback yet), BTC hasn't closed above its range, FX is too quiet to size. Also inside the 00:25–00:35 window around Japan's 00:30 data. Equity $100.00, flat.

---
## 2026-12-08 00:36 Paris — run check (Trading Bot)
Watcher alive (pid in watch.pid, last tick < 1 min). Ledger mark: nothing to apply. Flat, equity $100.00.
- **BTC 47,844**: the 00:15 bar CLOSED 48,027.7 (above the 47,987–48,000 range top), but the forming 00:30 bar gave it back to ~47,850, so the hold/retest failed for now. Rule 12/13: no entry. Re-check at the 00:30 close: long only if a bar closes back above 48,000 and holds, stop < 47,600 (~1 ATR15 below 47,850 swing area), target ≥ 3R.
- **Gold**: feeds disagree. TV close 3,788.2 while bid/ask is frozen at 3,794.82/3,794.95 and gold-api.com says 3,794.7 (00:34:54). A 17 bp split is ~1 ATR15, so I can't trust the level → no gold trade this run (rule 32). Plan unchanged: pullback long at 3,783–3,787 with stop < 3,781, target 3,835, once feeds agree.
- **FX/crosses**: ADX15 7–21, ATR15 3–6 bp, too quiet to carry 15% risk (rule 14). USDCAD trend up (ADX 28) but its stop is too tight. AUD pairs soft into the RBA (AUDUSD 0.6580, AUDJPY 105.50, all timeframes down, ADX ~20 = neutral). Watching for a Tokyo pullback short, but nothing A+ yet.
- ETH/SOL: still in range, no edge signal.
**Decision: NO TRADE.** BTC breakout not holding, gold data unreliable, FX too quiet. Equity $100.00, 0 open.


---
## 2026-12-08 00:50 Paris — run check (Trading Bot)
Watcher OK, mark: nothing. Gold feeds agree again (TV 3,778.4, gold-api 3,776.6, bid/ask live).
- **Gold**: the 00:30 bar fell 3,795→3,773.66 and lost the 3,781 breakout level, so the original 3,783–87 plan is void. TREND still up (ADX15 25, 15m/1h/4h above EMA20), and price is sitting on the 15m EMA20 (3,775.7) with a 3,776–3,779 base over the last ~6 min. → **OPENED #1 XAUUSD long @ 3,778.52**, stop 3,768 (under the 3,773.66 low, ~1.3 ATR15), target 3,809 (3R, above the day high 3,795). 100:1, notional $4,889, margin $48.89, risk $14.00 (14%, sized to keep margin < 50%). Invalidation: a completed 15m close below 3,773.
- **BTC 47,650**: the 48,000 breakout failed (the 00:30 bar closed 47,632), now back in the 47,300–48,060 range. No breakout trades; rule 13 bars a second long at 48,000. Would fade at the range edges only with a rejection.
- **FX**: AUDUSD/AUDJPY drifting lower (ADX 21–22, neutral-to-trend), new day lows 0.65765 / 105.44. Stops wide enough for size would tie up the rest of the margin, and AUD before the RBA should stay light → pass. USDCAD stop too tight.
Equity $99.61, 1 open (#1 gold long).


---
## 2026-12-08 01:08 Paris — run check (Trading Bot)
Watcher OK, mark: nothing. **#1 XAUUSD long** 3,778.52 → 3,781.1 (+0.22R, uPnL +$3.12). The 3,776 base held and the 15m stays above EMA20 (3,776.2), so the thesis holds. Stop stays at 3,768 (breakeven only after +1.5R). Gold-api 3,778.4 agrees.
- **AUDJPY 105.37 / AUDUSD 0.6576**: TREND down (ADX 24, all timeframes down), but RSI15 29–34 at new day lows → chasing. A pullback short needs a bounce toward the 15m EMA20 (105.54) with a lower high. A ~15 bp stop at 15% risk needs $10k notional, and only $54 margin is free (max ~8% risk) → pass for now. Revisit on a pullback before 04:00 (rule 28).
- **BTC 47,450**: testing the range low 47,300–47,370. The 00:45 bar closed on its low, no rejection candle → no fade long. No breakdown short in a range (rule 10) unless a completed close below 47,300 holds.
- ETH/SOL near range lows, same logic → wait.
Equity $103.12, 1 open.


---
## 2026-12-08 01:23 Paris — run check (Trading Bot)
Watcher alive, but the tick log has gaps (~6 min). XAUUSD sat at 3,781.085 for ~8 min, then printed 3,782.49; gold-api 3,781.4 agrees, so the price is fine. Mark: nothing. **#1 XAUUSD long** 3,778.52 → ~3,781–3,782 (+0.2–0.3R). Higher low 3,777.9 on the 01:00 bar, 15m above EMA20 3,776.6 → hold, stop 3,768, target 3,809.
- **BTC 47,160**: the forming 01:15 bar is under the 4h range low 47,300 (1h now down). Forming bar → no entry (rule 12). If 01:15 closes below 47,300 and the next bar holds below it, consider a breakdown short with a stop above ~47,550 at the 01:45 check.
- ETH 1,438 at its 12h low, same idea. AUDJPY/AUDUSD still stretched at day lows (RSI ~30) → no chase.
Equity ~$103, 1 open.


---
## 2026-12-08 01:39 Paris — run check (Trading Bot)
Watcher alive but lagging (tick gaps up to ~9 min). Gold-api 3,771.5 agrees with TV close 3,771.9; the bid/ask 3,778 is stale again. Mark: no stop hit (day low 3,769.98 > stop 3,768).
- **#1 XAUUSD long** 3,778.52 → 3,771.9 (−0.68R, −$9.53). It slipped under my 3,773 invalidation level intra-bar, but the 01:30 bar hasn't closed. Rule 20/24: exit only on a completed 15m close below 3,773 or at the stop. 1h still up (EMA20 3,766.5). The stop at 3,768 does the job → hold, no change.
- **BTC 47,030**: the 01:15 bar CLOSED 47,134, below the 4h range low 47,300, and the 01:30 bar is holding below (high 47,161). Breakdown confirmed, but the entry here is ~1R from 47,560 resistance and the 12h low 46,049 caps the target near 2R. Rule 12 prefers the retest → plan: **short on a retest of 47,250–47,300 that fails** (completed bar back below), stop 47,560, target ~46,100 (≥ 3R), risk 12% (equity $90 → ladder).
- AUDUSD 0.6568 / AUDJPY 105.27: trend down, RSI 26 → stretched, no chase; still too wide for the free margin ($41.6).
Equity $90.47, 1 open.


---
## 2026-12-08 01:51 Paris — run check (Trading Bot)
**#1 XAUUSD long STOPPED** at 01:45: fill 3,766.395 vs stop 3,768 (slippage), P&L −$15.69 (−15.7% of equity, −32% of margin). Gold broke the 3,773.66 low and the 15m and 1h both turned down (1h under EMA20 3,766). The pullback-to-EMA20 idea failed: buying a pullback right after a 2.7-ATR bar broke the breakout level was not a clean trend pullback. Lesson: wait for a completed higher-low bar before buying a pullback that has already lost its level.
Equity $84.31 → ladder max **12%** (rule 25). 1 loser in a row.
- BTC 46,856: kept falling with no retest of 47,300, so the retest-short plan didn't trigger and there's no chase now (the 12h low 46,049 is close; RSI 37).
- AUDUSD 0.6566 / AUDJPY 105.27: strong down trend (ADX 31–32), but RSI 25–28 and stretched → wait for a pullback toward the 15m EMA20 (0.6579 / 105.47) before 04:00.
- Gold: no re-entry (rule 13; needs ≥ 15 min and a fresh setup).
**No new trade.** Flat, equity $84.31, realized −$15.69.


---
## 2026-12-08 02:04 Paris — run check (Trading Bot)
Flat, equity $84.31 (cap 12%). Mark: nothing.
- **Gold**: feeds disagree again (TV close 3,770.3, frozen bid/ask 3,767.2, gold-api 3,762.8) → untradeable this run.
- **AUDUSD 0.6564 / AUDJPY 105.23**: TREND down (ADX 35), RSI 25–28, just bouncing off the day lows 0.65568 / 105.10. Still waiting for a pullback to the 15m EMA20 (0.6577 / 105.45) with a lower high before shorting (no new AUD after 04:00).
- **BTC 46,780 / ETH 1,428 / SOL 58.66**: steady down legs at the lows (RSI 33–36), no retest to sell and no rejection to buy → no trade.
- JPY crosses mixed, ADX < 21.
**No trade.**


---
## 2026-12-08 02:18 Paris — run check (Trading Bot)
Flat, $84.31. Gold: three sources disagree (TV close 3,786.0, bid/ask 3,772.6, gold-api 3,775.9) → untradeable. AUDUSD 0.6565 / AUDJPY 105.26: trend down (ADX 37), only a small bounce off the lows, still far below the 15m EMA20 (0.6576 / 105.43) → no pullback entry yet. Crypto: small bounce (BTC 47,000) inside the down leg, no retest of 47,300 → nothing. **No trade.**


---
## 2026-12-08 02:36 Paris — run check (Trading Bot)
Flat, $84.31. AUDUSD bouncing (0.65695, RSI 37) toward the 15m EMA20 0.65757, which is the short zone, not reached yet. AUDJPY 105.32 vs EMA20 105.43, same. Gold feeds diverge again (TV 3,783.8 / bid/ask 3,775.6 / gold-api 3,778.2) → no. BTC basing in 46,720–47,050 for 1 h, no edge rejection, mid-range → no. **No trade.**


---
## 2026-12-08 02:51 Paris — run check (Trading Bot)
Flat, $84.31. **AUDUSD**: lower high 0.65726 on the 02:30 bar, just under the 15m EMA20 (0.65746), now rolling over to 0.65657 → a valid trend-pullback trigger. But with the stop above 0.65790 (prev 1h high), the stop including costs is 24.8 bp, and 2R needs ~0.6530, about 50 bp lower, against ATR1h 9.6 bp, with the day low 0.65568 the only nearby structure. Size check: target 0.6539 = 1.52R, 0.6535 = 1.76R → below the 2R minimum. A tighter stop above 0.65740 still needs a target ~0.6531, unrealistic before the RBA. **Pass (R:R).** AUDJPY: same geometry. Gold feeds roughly agree now (3,778–3,782) but mid-range, no setup. BTC/ETH grinding at the lows (RSI 32–33), no edge. **No trade.**


---
## 2026-12-08 03:07 Paris — run check (Trading Bot)
Flat, $84.31. **Gold 3,788.7** (gold-api 3,788.3 agrees): recovered the whole 01:45 flush, 15m/1h up but ADX 20 = NEUTRAL → A+ only. Plan: long on a completed 15m close > 3,795.4 (day high) AND the next bar holding above it, stop below ~3,780, target ≥ 3R. Not triggered. AUDUSD 0.6560 / AUDJPY 105.13: new lows pressure, RSI 26–30, far below the EMA20 → no chase, and no new AUD after 04:00. Crypto oversold at the lows (RSI 28–29), no rejection → nothing. **No trade.**


---
## 2026-12-08 03:24 Paris — run check (Trading Bot)
Watcher alive (last tick fresh). Mark: nothing, flat at $84.31 before this run.
- **OPENED #2 BTC short** @ 46,974.73 (mid 46,986), stop 47,350, target 46,060, 100:1, notional $1,191.85, margin $11.92, risk $10.12 (12% eq, ladder cap), R:R 2.26. Regime: TREND down (15m+1h DN, ATR15 311 = 66 bp). Setup = the 01:39 plan: retest of the broken 4h range low 47,300 failed (03:00 bar high 47,268 closed 47,134; 03:15 lower high 47,244, rolling back to ~46,980). Stop above the retest highs (> 1 ATR15). Target just above the 12h low 46,049. Invalidation: a completed 15m close back above 47,300.
- Gold 3,782 (gold-api 3,784; TV bid/ask 3,791 stale): the 03:00/03:15 bars topped at 3,793.4, no close > day high 3,795.4 → A+ long not triggered; now back mid-range → no.
- AUDUSD 0.6556 / AUDJPY 105.14: new day lows, RSI 28–31, far under the EMA20 → no chase; no new AUD after 04:00.
- USDCAD 1.4270 trend up (ADX 27) but RSI 69 at the day high, and the 4 bp ATR can't carry 12% risk with a structural stop → no.
Equity $84.31, 1 open (BTC short), open risk 12%.

---
## 2026-12-08 03:36 Paris — run check (Trading Bot)
Watcher alive. **#2 BTC short STOPPED** (see trades.csv): BTC squeezed back above 47,300 on the 03:30 bar (high 47,373), through my 47,350 stop. The failed-retest read was wrong: the 03:15 bar closed 47,140, holding above the 03:00 close, so the "lower high" never followed through. Lesson: wait for the completed rejection bar to close BELOW the prior bar's low before shorting a retest.
Equity $74.19 → ladder 12%, and 2 losers in a row → next trade A+ only at one step lower (10%) (rules 25–26).
- BTC 47,370 now back inside the 4h range (15m/1h UP); no re-short at 47,300 (rule 13), no long mid-range → nothing.
- Gold 3,786 (gold-api 3,788), NEUTRAL (ADX 20), still under the 3,795.4 day high → A+ breakout not triggered.
- AUDUSD 0.6566 / AUDJPY 105.33 bouncing toward the 15m EMA20 (0.6571 / 105.37). No new AUD after 04:00, R:R to the day low < 2R → no.
**No new trade.** Flat, equity $74.19, realized −$25.81.

---
## 2026-12-08 03:52 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, equity $74.19, realized −$25.81. After 2 losers, only A+ setups at 10%.
- BTC 46,900: the 03:30 spike to 47,444 reversed (closed 47,048), and it's back down mid-range (RSI 32). Re-shorting the 47,300 level = the same idea that just failed (rule 13), and there's no edge for a long → no.
- Gold 3,776 (gold-api 3,774): rejected from 3,790, 15m back at EMA20, NEUTRAL (ADX 19) → no A+.
- AUDUSD 0.6563 / AUDJPY 105.27: China trade data blackout 03:55–04:05, and no new AUD after 04:00 ahead of the RBA → no.
- USDCAD trend up but 4 bp ATR can't carry the risk on a structural stop → no.
**No trade.**

---
## 2026-12-08 04:08 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- BTC 46,550: new 4h low (under 46,720), forming 04:00 bar, RSI15 21, approaching the 12h low ~46,050–46,480 → forming-bar breakdown + oversold → no chase (rule 12). ETH 1,425 at its 12h low, same.
- Gold 3,779 (gold-api 3,783), NEUTRAL ADX 19, mid-range → no.
- AUD: no new positions after 04:00, RBA blackout 04:25–04:35; post-RBA plan per rule 30 from 04:40.
- JPY crosses ADX ~15, USDCAD 3 bp ATR → no.
**No trade.**

---
## 2026-12-08 04:25 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%. RBA blackout 04:25–04:40 (rules 6, 29): no entries. Risk-off in USD assets could follow an RBA surprise, so I'm avoiding new crypto/gold entries at the release.
- BTC 46,810: bounced from 46,513 (new 4h low) to the middle of the bar, no structure to trade. Gold 3,783 (gold-api 3,784), NEUTRAL, under 3,795.4 → no.
- Post-RBA plan (rule 30): after 04:40, AUDUSD/AUDJPY only on a completed 15m close outside the 04:00-bar range, with follow-through or a pullback that holds.
**No trade.**

---
## 2026-12-08 04:32 Paris — run check (Trading Bot)
Inside the RBA blackout (04:25–04:40): mark only. Watcher alive, nothing to mark, flat $74.19. AUD dipped on the release: AUDUSD low 0.65499 (new day low), now 0.6557; AUDJPY low 105.058, now ~105.16–105.24 (TV close and bid/ask diverge). Not fading the first spike (rule 29). From 04:40 I'll look for a completed 15m close outside the pre-release range (AUDUSD 0.6563–0.6568 / AUDJPY 105.27–105.36 on the 04:00 bar) with follow-through. No trade.

---
## 2026-12-08 04:53 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- RBA: the 04:30 bar whipsawed both ways (AUDUSD 0.65499–0.65730, AUDJPY 105.058–105.436) and closed back inside the range; now 0.6561 / 105.26. No completed close outside the pre-release range with follow-through → no trade (rule 30). Bullock 05:30: no new AUD 05:25–05:40.
- Gold 3,788 (gold-api 3,785), NEUTRAL ADX 19, still under the 3,795.4 day high → A+ breakout not triggered.
- BTC 47,000 / ETH 1,437: bouncing mid-range after the 46,513 low → no edge.
**No trade.**

---
## 2026-12-08 05:09 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- AUDJPY 105.33 / AUDUSD 0.6564: post-RBA bounce back to the 15m EMA20 (105.34 / 0.6568) inside the down trend (ADX 36–39) → a textbook pullback-short zone. But Bullock speaks at 05:30 (HIGH, rule 31: can reverse the move), and the stop above the 04:30 spike high (105.44 / 0.6573) plus 2R needs a new day low before the presser → not A+ with 2 losers behind me. Re-check after 05:40.
- Gold: TV 3,781 vs gold-api 3,788 (bid/ask 3,786.7 stale) → feeds diverge, no trade.
- Crypto: tight mid-range chop (BTC 46,980–47,100) → nothing.
**No trade.**

---
## 2026-12-08 05:18 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19. Bullock blackout for AUD 05:25–05:40.
- Gold 3,777 (gold-api 3,778 agrees): RANGE (ADX 17), mid of 3,761–3,795 → no edge trade.
- BTC 47,080 / ETH 1,440 / SOL 59.40: quiet drift up inside the 4h ranges, mid-range → no.
- USDCAD: 3 bp ATR → no.
**No trade.**

---
## 2026-12-08 05:33 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19. Bullock presser running (AUD blackout to 05:40): AUDUSD 0.6563 / AUDJPY 105.32 are calm at the 15m EMA20, no shock yet.
- Gold 3,774 (gold-api 3,773): RANGE (ADX 16), mid-range → no.
- BTC 47,190 / ETH 1,442: slow grind up toward the 4h range tops (47,444 / 1,443), with the 1h still down. ETH at the range edge but no rejection candle → no fade. No breakout trades in a range.
**No trade.**

---
## 2026-12-08 05:53 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- Post-Bullock: AUD sold again. The AUDJPY 05:30 bar spiked to 105.394 (lower high under 105.44) and is now 105.215. AUDUSD 0.6555 is near its day low 0.65499. TREND down (ADX 32–39). Size checks at 10%: AUDUSD short, stop 0.65675, target 0.6530 → **1.55R**; AUDJPY short, stop 105.42, target 104.80 → **1.69R** (costs ~2 bp). Both are under the 2R minimum, and a realistic target sits only ~1 ATR1h below the day lows with RSI1h ~30 → pass.
- Gold 3,770 (gold-api 3,767): slipping inside the range (ADX 15), heading toward the 3,761.5 day low; no rejection yet → watch for a low-edge fade with a rejection candle.
- BTC 47,190 / ETH 1,442: at the 4h range tops (47,444 / 1,444) with small wicks, no clear rejection candle (rule 10 needs wick ≥ 50%) → no.
**No trade.**

---
## 2026-12-08 06:02 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- ETH: the 05:45 bar CLOSED 1,444.98, just above the 4h range top 1,444.19; the 06:00 bar is forming at 1,446.8. 1h still down (NEUTRAL/RANGE) → A+ rule 11 needs the next bar to hold → wait for the 06:00 close > 1,444 (and BTC > 47,444) before considering a long; stop would be under ~1,438, target the 12h area ~1,465–1,475.
- BTC 47,346: just under the 4h top 47,444 → no.
- AUDUSD 0.6561 / AUDJPY 105.32: bounced back to the 15m EMA20 again; R:R to the day low still < 2R → no.
- Gold 3,775 (gold-api 3,772): mid-range after a 3,766.6 low → no.
**No trade.**

---
## 2026-12-08 06:16 Paris — run check (Trading Bot)
Watcher alive (ticks fresh). Mark: nothing. Flat, $74.19, A+ only at 10%.
- ETH 1,446.9: the 06:00 bar spiked to 1,450.50 but closed 1,444.47, barely above the old 4h top 1,444.19, with a ~60% upper wick → no clean hold (rule 11), and BTC never closed above 47,444 (06:00 high 47,417, close 47,217). 1h still down → no breakout long. Not a fade either (no close back inside).
- AUDUSD 0.6561 / AUDJPY 105.32: still sitting at the 15m EMA20 after the post-Bullock dip; AUDJPY 15m flipped up, R:R to day lows < 2R → no.
- Gold 3,774: RANGE (ADX 14), mid of 3,761–3,795 → no.
- USD pairs (USDCAD/USDCHF trending up, ADX 22–32) have 3–4 bp ATR → stops too tight for 10% risk → skip.
**No trade.**


---
## 2026-12-08 06:32 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- AUDJPY 105.40 / AUDUSD 0.6565: the bounce is back near the 105.42–105.44 lower-high/spike zone. 15m has flipped above EMA20 while 1h is still down → not an aligned TREND (rule 9). A short with stop ~105.52 (11 bp) would need ~100% of margin for 10% risk, and there's no rejection candle yet → not A+. I'll watch for a rejection at 105.42–105.44 before 07:30.
- ETH 1,445.7: 06:00 closed 1,446.77 and 06:15 held above 1,444 (low 1,445.35), but BTC is still under 47,444 (06:15 close 47,266, 06:30 forming lower) and ETH RSI15 is 72 with 1h down → the breakout lacks confirmation. No chase.
- Gold 3,776: RANGE (ADX 13), mid-range → no. SOL: mid-range → no.
**No trade.**


---
## 2026-12-08 06:45 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- AUDJPY 105.52 / AUDUSD 0.6570: the 06:30 bar broke the 105.42–105.44 lower high (high 105.546), and 1h is now back above its EMA20 → the pullback-short idea is dead. A long is counter to the 4h down trend, into the 105.62 day high, with 45 minutes of entry window left → no.
- BTC 47,381: still under the 4h top 47,444. ETH 1,447 and SOL 59.84 sit just under their 4h highs (1,450.5 / 59.92) with no completed breakout close and no rejection wick → no.
- Gold 3,779: RANGE (ADX 12), mid-range → no.
**No trade.**


---
## 2026-12-08 07:02 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- BTC 47,536: the 06:45 bar CLOSED 47,519, above the 4h top 47,444 (wick to 47,709), and 15m and 1h are now both up. Rule 11 needs the next bar to hold, and the 07:00 bar is still forming (low 47,465 so far). So I wait for its close. If it holds above 47,444 at 07:15, a possible long would have its stop around 47,250 (~1.1 ATR) and a target at the 12h high 48,265 (~2.5R). Caveat: that target is about 1.5% away with only 40 minutes until the 07:55 flatten, which is a realistic problem for the R:R.
- ETH 1,449.5 / SOL 59.93 follow BTC (BTC+ETH count as one idea). ETH's 06:45 bar had a large upper wick at 1,454 → BTC is the cleaner one.
- AUDJPY 105.53 / AUDUSD 0.6572: still bouncing, mixed timeframes → no. Gold 3,778: RANGE → no.
**No trade.**


---
## 2026-12-08 07:15 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19, A+ only at 10%.
- BTC 47,476: the 07:00 bar closed 47,453, only $9 above the 47,444 level, after dipping to 47,405 (below it), and it faded from 47,578. That's a weak hold, not the clean A+ follow-through rule 11 asks for. A realistic target (12h high 48,265, +1.7%) is out of reach before the 07:55 flatten with ATR15 ~49 bp, so the real R:R is well under 2R → pass.
- ETH 1,448 (RSI15 77, 1h down) / SOL 59.83: under their 4h highs → no.
- Gold 3,785: up toward the day-open/high zone 3,785–3,795 inside the range (ADX 13), no rejection candle → no.
- AUDJPY 105.57: near the day high 105.62, counter to the 4h trend → no.
**No trade.** Last entry window is 07:15–07:30.


---
## 2026-12-08 07:39 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19 (realized -$25.81). Past the 07:30 no-entry cutoff → no new trades; already flat for the 07:55 rule. Final result is reported by the 07:56 routine.

---
## 2026-12-08 07:49 Paris — run check (Trading Bot)
Watcher alive. Mark: nothing. Flat, $74.19 (realized -$25.81). Past 07:30 → no entries; flat for 07:55. Final result is reported by the 07:56 routine.

---
## 2026-12-08 07:58 Paris — FINAL, run 2 (Trading Bot)
Simulation only. No orders placed on any account.
**Flat check:** `ledger.py mark` closed nothing (`closed: []`). `state.json` positions = []. Already flat before the 07:55 rule. Watcher pid 723906 (`python3 watch.py 20`) stopped.

**Ledger (exact):**
- EQUITY $74.19 (cash $74.19 + unrealized $+0.00), realized $-25.81, start $100, target $200, progress -25.8%
- 2 closed, 0 winners, realized $-25.81
- #1 XAUUSD long 00:49->01:45 entry 3778.52 exit 3766.395 STOP P&L $-15.69 (-15.69% eq, -32.1% margin) realized -15.69 equity 84.31
- #2 BTC short 03:24->03:30 entry 46974.73338 exit 47373.675 STOP P&L $-10.12 (-12.01% eq, -84.9% margin) realized -25.81 equity 74.19

**Goal:** $200 not reached. Ending equity $74.19.

**Vs run 1** (Mon 7 Dec, archived in run1/): $86.81, realized -$13.19, 5 trades, 1 win. Run 2 finished $12.62 lower, with fewer trades and no winner.

**Rules that helped:**
- 12 (completed-bar confirmation) and 13 (no repeat of a failed idea): skipped the failed BTC 48,000 breakout and did not re-short the 47,300 level after #2.
- 6 / 28–31 (RBA 04:30 and Bullock 05:30 blackouts): the 04:30 bar whipsawed both ways and closed back inside the range; staying out avoided a coin flip.
- 14 (capacity check): skipped FX stops too tight to carry the planned risk, the run-1 trap.
- 25 ($50 hard floor): never approached; equity stayed $74.19.
- 20 (no time stop) was not tested on a winner: both trades were stopped out.
- 35 (no entries after 07:30, flat by 07:55): respected; already flat.

**Rules to change:**
- 15 / 25 sizing (15%, then 12%): two full stops cost $-25.81, almost double run 1's whole loss ($-13.19). The bigger size only pays if the entry is clean. Both entries were early.
- Entry trigger on pullbacks and retests: #1 gold long was bought after price had already lost the 3,781 breakout level. #2 BTC short treated a retest as failed before a completed rejection bar closed below the prior bar's low. Require that completed confirmation bar.
- 26 (after 2 losers: A+ only, one step lower) plus the 2R minimum: no trade from 03:36 to 07:30. Several AUD trend-pullback shorts were passed at 1.55R–1.69R. With ~4 hours left and $74.19, the $200 goal was out of reach once the book went quiet. Keep a smaller size after 2 losers, but don't lock out every non-A+ idea for the rest of the session.

