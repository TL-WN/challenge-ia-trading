# lev100 RULEBOOK v3 — run 4: $100 → **$110 (+10%)**, Wed 9 Dec 2026, 00:17 → 08:00 Paris (overnight / Asian session)
SIMULATION ONLY on live prices. Never place orders on any account (Alpaca paper included), never print API keys. Discretionary: I make the calls every 15 min under these rules.
Archive: `run1/` ($86.81, 5 trades, 1 win) · `run2/` ($74.19, 2 trades, 0 wins; v1 rulebook = `run2/rulebook_v1.md`) · `run3/` ($85.58, 2 trades, 0 wins; v2 = `run3/rulebook_v2.md`). Noah's long-term goal: keep iterating runs until a precise rulebook reaches the target consistently (x2 was the original goal; for run 4 he lowered it to **+10%**).

---
## 0. CHANGES FROM v2 (read this first)
1. **Target is +10% ($110), not x2.** The ledger locks at **equity ≥ $110 (incl. unrealized)**: it flattens everything and refuses new entries for the rest of the run. The **$50 floor and every other cap are unchanged.**
2. **Size tiers and R:R minimums do NOT change** (B+ 8% / A 10% / A+ 15%; trend ≥ 1.5R, fade/event ≥ 2R; equity ladder; loss-streak step-down; 3 open / 30% total risk). A smaller target is not a reason to loosen anything: it means **fewer, higher-quality trades** — one clean A winner (50% at +1R, rest at +2R = +1.5R × 10% = **+15%**) already finishes the run. Flat at $100 is an acceptable outcome; a forced trade is not.
3. **Three run-3 fixes, now mechanical in `ledger.py open` (trend/event entries):**
   - **R17 Location veto:** `--opposing <price|none>` = nearest opposing structure (resistance for longs, support for shorts). Rejected if it is closer than **1.0R** to entry (run 3 #1 bought under the 48,059 lid).
   - **R18 Structure, not a touch:** `--swing <prior swing high/low> --retest <retest-bar extreme>`. A short needs a **lower high** (retest high ≥ 3 bp below the prior swing high); a long needs a **higher low**. A level touch is not a retest (run 3 #2).
   - **R19 Exhaustion veto:** trend/event continuation **into RSI15 < 25 (short) or > 75 (long)** is capped at **4%** risk (ledger reads RSI15 itself). Fades/counter-trend entries at those extremes are not penalised.
4. **R20 Catch-up procedure after a box sleep** (new, `ledger.py catchup`): rebuild the completed 15-min bars since the last run from exchange/Yahoo candles, never from ticks alone. See §E.
5. **Data fixes found at setup (matter for every past run):** Coinbase's candle endpoint without start/end returns a page ~1 h stale, and Coinbase's candle feed was frozen flat 23:25–00:10 on 8–9 Dec while the ticker kept moving. Crypto bars now come from **Kraken 5m OHLC** (price from Coinbase ticker). Gold bars = OANDA tick bars with GC=F (a future, ~6 pt above spot) re-based only to fill gaps.
6. **Overnight plan (§C):** session-specific setups, blackouts for RBNZ / China CPI-PPI / Japan data, entries 00:15–07:30, flat 07:55, ETFs closed.
7. **Honest math + a 60-day replay (§B)** showing that naive mechanical Asian-session setups have **no** edge, so v3 trades them only with discretionary confluence and the vetoes above.

---
## A. Evidence from runs 1–3 (hindsight, only what is repeatable)
| Run | What happened | Lesson → rule |
|---|---|---|
| 1 | USDJPY/USDCAD stops 7–12 bp could carry ~4% risk; forming-bar entries; QQQ cut by a time stop at +0.1R; SOL range shorts twice | Capacity check, completed-bar entries, no time stops, no repeat of a failed level (R4, R9, R13, R16) |
| 2 | Gold long after a 20-pt bar, stop 0.55 ATR1h swept; BTC short read early, squeezed; the 00:30 BTC range-low break + retest (+2R) was skipped; "2 losers → A+ only" blocked all trades for 4 h | Stop ≥ 0.75 ATR1h; a completed close beyond a range edge IS a trade (R2); step-down instead of lock-out (R11). Lower R:R was not the fix |
| 3 #1 | BTC long break-and-retest 47,895 bought just under the 48,059 12h-high lid that had already rejected the 09:45 spike; stop −$8.00 | **R17** |
| 3 #2 | BTC short 46,269: retest merely touched 46,470 (three rejections then gave way), RSI15 19; cut −$6.42 | **R18, R19** |
| 3 flat 18:32–00:00 | The confirmation + retest + R:R stack, box sleeps that hid completed bars (11:45 range-low rejection), and a Coinbase candle feed that froze; nothing reached +1R | **R20** + data fixes; tp1/runner/pyramid rules are still untested in live runs |

---
## B. Honest section: what +10% (and x2) need, and what the replay says
**Payoff math** (risk 9% per trade, lock at $110, monte-carlo 40k paths; "W" = average net win in R after the +1R partial, losses −1R, floor never touched in ≤ 4 trades):
| Win rate | W | P(+10% within 2 / 3 / 4 trades) | Expectancy |
|---|---|---|---|
| 35% | 3R | 58% / 58% / 62% | +0.40R |
| 45% | 2R | 45% / 56% / 69% | +0.35R |
| 45% | 3R | 70% / 70% / 76% | +0.80R |
| 55% | 2R | 55% / 69% / 81% | +0.65R |
| 55% | 3R | 79% / 80% / 86% | +1.20R |
For comparison, **x2** at 10% risk over 4 trades: 9% (45%, 3R), 17% (55%, 3R), 31% (50%, 4R). That is why x2 in one 8-hour session is a lottery and +10% is a real target: it needs **one** winner of ≥ +1.2R net, or two modest ones, with any loss held to 8–10%. The run-3 pattern (2 trades, 0 winners, −14%) costs about 14% — i.e. the whole game is win rate × not forcing trades.
**Required profile in practice:** ≥ 45% win rate on ≥ 2R-target trades, or ≥ 35% with true 3R runners; at most 3 trades a night (more is noise given the costs); a loss never bigger than the tier.
**Replay (60 days of 15-min bars, 12 instruments: BTC ETH SOL XAU AUDJPY USDJPY EURJPY GBPJPY AUDUSD NZDUSD EURUSD NZDJPY; costs included; box = 00:00–03:00 Paris; entries 03:00–07:15; tp1 50% at 1R then BE; runner to 3R or 07:45):**
| Naive mechanical rule | n | Win | Avg R |
|---|---|---|---|
| Asian-box breakout close, stop 1 ATR | 732 | 41% | **−0.29R** |
| Box breakout + retest bar (close back beyond level), stop beyond retest | 282 | 39% | **−0.30R** |
| Box-edge failed-break fade to box mid, ≥ 1.5R / ≥ 2R | 103 / 48 | 44% / 35% | −0.20R / −0.38R |
Takeaways (honest): (a) **no blind Asian-session system works** — FX costs per R are large because overnight ATR15 is only 3–8 bp; (b) the only pockets with a positive sign were small samples (BTC/SOL/AUDUSD box fades: +0.1 to +0.2R, n ≈ 8–12 each = noise); (c) therefore v3 does **not** add an automatic setup, it adds filters that remove bad discretionary trades (R17–R19) and keeps the quality stack. The replay is a floor, not a verdict: it ignores the discretionary reading of trend/news/RSI. Every skipped or taken candidate is logged with its levels so the next runs can replay them (§F).

---
## C. Overnight session plan, Wed 9 Dec (Paris; verified on ForexFactory / piphawk / FX.co)
| Time | What | Plan |
|---|---|---|
| 00:00–00:17 | Futures reopen (gold GC=F flat until ~00:00); run 4 starts 00:17 | First entries only on bars completed after 00:15; gold bars are OANDA ticks |
| 00:50 | JPY M2 (low) | note |
| **01:00** | **Tokyo open** (09:00 JST) | Asia box starts to define; JPY/AUD crosses live |
| 01:55 | Tokyo fix (USDJPY flow) | note: spikes on USDJPY/JPY crosses, wait for the completed bar |
| **02:00** | **RBNZ OCR + MPS (HIGH; fcst 3.00% vs 2.75%)** | **Blackout 01:55–02:20 on NZDUSD, NZDJPY, AUDUSD, AUDJPY** |
| 02:00–02:30 | Hong Kong / Shanghai open | gold + crypto sensitivity |
| **02:30** | **China CPI + PPI (low/med)** | Blackout 02:25–02:40 AUD/NZD pairs + XAUUSD |
| **03:00** | **RBNZ press conference** | Blackout 02:55–03:15 NZD/AUD pairs. After it: only completed-bar break + retest |
| 03:15–06:30 | Dead Asian middle | range regime is the default; fade edges only with rejection bar + RSI, ≥ 2R; crypto may trend |
| 06:30–07:30 | Pre-Europe: liquidity and ATR rise (Frankfurt 08:00 data, London 09:00 — outside the window) | the best window for a box breakout **with** 1h EMA alignment; A/A+ only |
| **07:00** | Japan prelim machine-tool orders (low) | Blackout 06:55–07:05 JPY pairs |
| **07:30** | **No new entries** | positions managed only |
| **07:55** | **Everything flat** (ledger enforces; stays flat for the rest of the day) | 07:56 final result |
Instruments: **BTC/ETH/SOL** (24/7, ATR15 35–55 bp — the real movers), **XAUUSD** (OANDA; thin overnight, cross-check with gold-api.com), JPY/AUD/NZD crosses only when ATR15 ≥ 6 bp so a ≥ 10 bp structural stop is possible. **ETFs/USO closed. No WTI/Brent/silver.**
**Setups worth waiting for (each still needs R4 + R17–R19):**
1. **Failed break of the Asian box edge** (wick through the edge, completed close back inside, RSI15 at the extreme on the right side) → fade to box mid/opposite edge, ≥ 2R.
2. **Completed 15m close beyond the box + retest holding with a lower high / higher low** (v2's run-2 BTC +2R case), 1h EMA20 aligned.
3. **Post-event break + retest** after RBNZ / China (NZD/AUD/gold/BTC), never the first spike.
4. **Crypto trend continuation** (ADX15 ≥ 22, 15m+1h aligned) on a pullback to EMA20 with HL/LH.
**Good outcomes tonight:** $110 (lock) · $100 untouched · a small loss within the tiers. **Bad outcome:** forcing a trade after a gap in data.

---
## D. Rules (v2 numbering kept; changes marked **v3**)
### Regime and structure
1. **Regime first.** TREND = ADX15 ≥ 22 and 15m + 1h on the same side of EMA20. RANGE = ADX15 < 18 or ≥ 3 alternating swings in a band for ≥ 2 h. NEUTRAL otherwise.
2. **TREND:** pullback to EMA20 / broken level, or break + retest. **RANGE:** fade edges (rejection bar, target the other edge/mid) **or** a completed 15m close beyond the edge followed by a retest that holds. **NEUTRAL:** B+ at most.
3. **No repeat of a failed idea:** after a stop on a symbol+direction, 60 min cool-down and a *new* level/structure (`--reentry "<new structure>"`).
### Entry quality
4. **Entry needs three things on COMPLETED 15m bars:** (a) confirmation bar (rejection wick ≥ 50% of the bar with close in the outer third, or engulfing close beyond the previous bar's high/low); (b) retest structure; (c) no climax chase (last completed bar ≤ 1.5 ATR15; never enter inside the bar that made the break). No forming-bar entries. Ledger: `--confirm`.
5. **Grades.** A+: TREND, 15m/1h/4h aligned, 4a–c met, ≥ 2R to the next structure, no event within 30 min. A: 15m+1h aligned, 4a–c met. B+: 4a–c met, one soft factor. Missing any of 4a–c = no trade.
17. **(v3) Location veto:** nearest opposing structure ≥ **1.0R** from entry (ledger `--opposing`). Trend/event only; if there is none, say `--opposing none` and write why in `--note`.
18. **(v3) Structure veto:** a lower high / higher low on the retest, ≥ 3 bp vs the prior swing (ledger `--swing`, `--retest`). Trend/event only.
19. **(v3) Exhaustion veto:** RSI15 < 25 on a short continuation or > 75 on a long continuation → risk ≤ 4% (ledger enforces). Better: skip it.
### Sizing (ledger enforces)
6. **Tiers:** B+ 8%, A 10%, A+ 15% (only a confirmed A+). Stop = beyond structure + 0.5 ATR15 and **≥ 0.75 ATR1h**. Capacity check first: `ledger.py size SYM side --stop P --target P --risk-pct 10`. Stops < 10 bp can't carry size at 100:1 → skip.
7. **R:R after costs:** TREND ≥ 1.5R, FADE/EVENT ≥ 2R (final target). Aim for ≥ 3R where structure allows.
8. **Book:** max 3 open (2 below $70), total stop-risk ≤ 30% of equity using current stops. Correlated positions (BTC+ETH+SOL, AUD/NZD pairs) = one idea, combined ≤ 15%.
### Managing winners (no time stops)
9. **tp1:** at +1R, 50% banked automatically and the stop on the rest goes to breakeven.
10. **Runner:** trail behind the last completed 15m swing once at +2R; **pyramid** only after tp1, on a fresh confirmation + retest, risk ≤ 5% (`--pyramid`). Exit early only on thesis invalidation (completed 15m close back through the setup level) or a news shock.
### After losses and the ladder
11. Loss streak: 2 losers → max 10% (B+ stays 8%); 3+ → max 8%, A/A+ only, 30 min break. A winner resets.
12. Equity ladder: ≥ $90 normal; $70–90 cap 12%; $50–70 cap 10%, A/A+, max 2 open; **≤ $50 HARD FLOOR** (flatten, lock). **(v3) ≥ $110: LOCK** — flatten, lock, stay silent except the 06:00 and 07:56 reports.
### Events, clock, data
13. Blackouts are in `events_blackout.json` (ledger enforces entries; 5 min before to N min after). With an open position at ≥ +1R before a blackout, stop to breakeven; otherwise keep the structural stop.
14. **Clock (v3, ledger enforces):** entries 00:00–07:30 (first realistic entry after the 00:15 bar completes); flat 07:55; ETFs not tradable.
15. **Data hygiene.** Flag any price unchanged > 5 min (`ledger.py size` prints it). Gold: cross-check `curl -s https://api.gold-api.com/price/XAU`; TV bid/ask vs close > 3 bp → use close. **Crypto bars = Kraken (via prices.py); if a bar series is perfectly flat for > 2 bars while the ticker moves, the feed is frozen → do not trade on it.** A tick-log gap > 5 min → re-check stops/targets with `ledger.py catchup` and a live quote.
16. **Journal every run** incl. "no trade because…", and the candidate's levels (§F). Report only opens, closes/partials, stop moves, lock/floor events.
### Catch-up after a box sleep (R20) — §E

---
## E. R20 — Catch-up procedure (every run, before any analysis)
1. `date`; `tail -1 ticks.jsonl` (age). If the last tick is older than ~2 min or any gap > 5 min exists → the box slept.
2. `python3 ledger.py mark` (applies stops/targets/tp1 on the tick log **and** the 5m bars from Kraken/Yahoo).
3. `python3 ledger.py catchup --hours 1.5` → every **completed 15m bar since the previous run** for open positions + BTC ETH SOL XAUUSD AUDJPY USDJPY NZDJPY AUDUSD, and flags any bar that crossed an open stop/target. Extra symbols: `ledger.py catchup EURJPY GBPJPY`. (FX bars: Yahoo 15m; gold: OANDA ticks + re-based GC=F; crypto: Kraken.)
4. **Analyse the completed bars in order** (a rejection/confirmation/retest that completed while asleep is still valid if price has not moved > 0.5 ATR15 beyond the ideal entry and the stop is still structurally sound; otherwise it is a missed trade — log it, do not chase).
5. If a bar crossed a stop/target that `mark` missed: close by hand at the stop/target (`ledger.py close ID --reason "stop crossed in <bar> during box sleep"`) and report it.
6. Only then look at the current forming bar.

## F. Learning loop
For every candidate seen, journal: symbol, side, level(s), regime, RSI15, opposing level, swing/retest, why taken/skipped. After the run I replay the skipped ones on the Kraken/Yahoo candles and note in `rulebook` changes for v4 which filters cost real money and which saved it. Run 4 success metric: no rule violations, and (a) $110 reached, or (b) no loss beyond tiers.
