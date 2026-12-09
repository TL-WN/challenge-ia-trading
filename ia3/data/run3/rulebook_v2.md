# lev100 RULEBOOK v2 — run 3: $100 → $200, Tue 8 Dec 2026, 08:05 → 00:00 Paris
SIMULATION ONLY on live prices. Never place orders on any account (Alpaca paper included), never print API keys. Discretionary: I make the calls every 15 min under these rules.
Archive: `run1/` ($86.81, 5 trades, 1 win), `run2/` ($74.19, 2 trades, 0 wins, v1 rulebook = `run2/rulebook_v1.md`). The two other bots finished under $50: protecting the account matters as much as the target.

---
## A. Evidence (from my own tick logs; hindsight, so I keep only what is repeatable)
| Run | What happened | Lesson → rule |
|---|---|---|
| 1 #1 USDJPY, #2 USDCAD | Stops 7–12 bp: at 100:1 they could only carry ~4% risk; USDCAD bought on a forming bar, never went green | Capacity check (R16), completed-bar entries (R4) |
| 1 #3 QQQ | +0.93R then cut by a 90-min time stop at +0.1R | No time stops, tp1 partial banks the first R (R9) |
| 1 #4/#5 SOL | Breakdown shorts in a range, same level twice | Range → fade edges only; no repeat of a failed level (R3, R13) |
| 1 skipped | BTC spiked 47.35k→48.24k at 19:00 then fully reversed to 47.45k by 20:00 (failed breakout, −170 bp); USO fell 136.9→135.5 (−100 bp) 20:00–21:00 | A rejection-bar fade at a failed breakout and an ETF trend leg were there. I skipped both ("not enough time for 2R"). |
| 2 #1 gold long | Bought a "pullback" right after a 20-pt bar broke the level; stop 10 pt (0.55 ATR1h) was swept by a 6-pt wick, then gold rallied +28 pt in 35 min | Stop ≥ 0.75 ATR1h and beyond structure (R6); no entry after a climax bar (R4) |
| 2 #2 BTC short | Read the failed retest early. MFE +0.58R, squeezed through 47,350 within 6 min | Wait for the completed rejection bar, wider stop, smaller size (R4, R5) |
| 2 skipped BTC | 00:30 bar broke the 47.3k range low (−127 bp in 30 min). The retest at ~47.40k with stop 47.70k hit 46.80k at 02:04 ≈ **+2R**. I classed it "range, no breakouts" and sat out | A completed close beyond a range edge IS a trade (break + retest) (R2) |
| 2 skipped AUD shorts | The 05:45 pullback shorts (1.55R/1.69R) would all have been **stopped** (bounce to 06:38) | The skip was right: a lower R:R minimum alone is not the fix. Quality + partials are (R7, R9) |
| 2 lock-out | "2 losers → A+ only + 2R" blocked every trade 03:36–07:30 | Replaced by a size step-down; B+ setups stay allowed (R11) |
| Both | FX majors had ATR15 3–6 bp (range 10–25 bp all session): too tight to size. Movers were BTC/ETH/SOL (ATR15 35–55 bp), gold (ATR15 ~22 bp), USO/ETFs in the US session | Trade where the range is: crypto, gold, ETFs, JPY/AUD crosses when ATR allows |

**Honest expectation:** x2 in 16 h needs ~2–3 A+ winners at 3R, or one winner plus pyramids. Run 1 and 2 never found one. A pre-FOMC Tuesday (decision Wed 20:00 Paris) is more likely chop than trend, so the plan is: few trades, tight selectivity, bank 1R early, let the runner work.

---
## B. Session plan, Tue 8 Dec (Paris time, verified 8 Dec on finviz/financecalendar/BoE/Fed/BLS calendars)
| Time | What | Plan |
|---|---|---|
| 08:05–08:55 | Pre-London, Asian leftovers | Watch only unless an A+ appears |
| **09:00** | **London open** (08:00 GMT; Frankfurt 09:00) | FX/gold entry blackout 08:55–09:10. First real window 09:15–11:30 |
| 12:00 | NFIB small business (06:00 ET, low) | Note only |
| **14:30** | **US trade balance (Oct), Q3 productivity/ULC final, Canada trade** (08:30 ET, medium) | Blackout 14:25–14:40 (all instruments) |
| **15:30** | **US cash open** (09:30 ET) | ETFs allowed from **15:35**; with the completed-bar rule the first entry is realistically after the 15:30 bar closes (15:45) |
| 18:00 | EIA Short-Term Energy Outlook (medium; USO) | Note only |
| **19:00** | **US 10-year note auction** (1:00 PM ET; tail risk for TLT/indices/gold/USDJPY) | Blackout 18:55–19:05 on TLT, SPY, QQQ, IWM, DIA, GLD, XAUUSD, USDJPY |
| 21:30 | Last ETF entry. **21:55 ETFs flat** (NYSE closes 22:00) | |
| 22:30 | Last FX/gold/oil entry. **22:55 FX/gold/oil flat** (futures daily break ~23:00, FX rollover) | |
| 22:30–23:30 | Crypto only | |
| **23:30** | **No new entries.** **23:55 everything flat.** 00:00 final result | |
No ECB/BoE/Fed speakers today (Fed in blackout; Lagarde/Lane/Nagel/Mauderer speak **Wed 9 Dec**; BoE MPC 17 Dec; US CPI Thu 10 Dec). Not in window: RBNZ (Wed 02:00 Paris), China CPI (Wed 02:30), **FOMC decision + SEP Wed 20:00 Paris, press conference 20:30**. Oil: USO only (WTI/Brent futures are 10 min delayed → never traded).
Instruments: BTC/ETH/SOL, XAUUSD, FX majors + JPY/AUD/NZD crosses, SPY/QQQ/IWM/GLD/USO/TLT/DIA (15:35–21:30 only).

---
## C. Rules
### Regime and structure
1. **Regime first.** TREND = ADX15 ≥ 22 and 15m + 1h on the same side of EMA20. RANGE = ADX15 < 18 or ≥ 3 alternating swings in a band for ≥ 2 h. NEUTRAL otherwise.
2. **TREND:** trade only with it: pullback to EMA20 / broken level, or break + retest. **RANGE:** fade edges (rejection bar, target the other edge) **or** take a *completed 15m close beyond the edge* followed by a retest that holds (run 2's missed BTC move). **NEUTRAL:** B+ at most, unless a break + retest is confirmed.
3. **No repeat of a failed idea:** after a stop on a symbol+direction, 60 min cool-down and a *new* level/structure is needed (ledger asks for `--reentry "<new structure>"`).

### Entry quality (the run 1 and 2 killer)
4. **Entry needs three things, all on COMPLETED 15m bars:** (a) a **confirmation bar**: rejection (wick ≥ 50% of the bar, close in the outer third) or an engulfing close beyond the previous bar's high/low, in the trade direction; (b) a **retest structure**: price came back to the EMA20 / broken level / range edge and held it (higher low or lower high on a completed bar); (c) **no climax chase**: the last completed bar must not be > 1.5 ATR15, and I never enter inside the bar that made the break. No forming-bar entries. The ledger requires `--confirm "<bar + retest>"`.
5. **Grades.** **A+:** regime TREND, 15m/1h/4h aligned, rules 4a–c met, ≥ 2R to the next structure, no event within 30 min. **A:** 15m + 1h aligned, 4a–c met. **B+:** 4a–c met but one factor is soft (ADX neutral, 4h against, range break). A setup that misses any of 4a–c is NOT a trade.

### Sizing (risk at the stop incl. costs, % of equity; ledger enforces)
6. **Tiers:** **B+ 8%, A 10%, A+ 15%** (15% only for a confirmed A+, never as default). Stop = beyond structure + 0.5 ATR15 buffer and **≥ 0.75 ATR1h** away. Capacity check before every trade: `python3 ledger.py size SYM side --stop P --target P --risk-pct 10`. At 100:1, max risk % ≈ stop distance in bp, so stops < 10 bp are skipped.
7. **R:R:** TREND setups need **≥ 1.5R** to the final target after costs, FADE/EVENT setups **≥ 2R**. The 1.5R is only acceptable because of R9 (1R is banked). Aim for ≥ 3R targets where structure allows.
8. **Book:** max 3 open (2 below $70), total stop-risk ≤ 30% of equity using CURRENT stops (breakeven frees budget). Correlated positions (BTC+ETH, AUD pairs) count as one idea: combined risk ≤ 15%. Max 2 new entries per hour.

### Managing winners (no time stop)
9. **tp1 partial:** at **+1R, 50% is closed automatically (ledger `mark`, tick-based) and the stop on the rest moves to breakeven.** A breakeven stop costs ~0.1R of spread/slippage; accepted.
10. **Runner:** after tp1, trail behind the last completed 15m swing once at +2R (≥ 1 ATR15 room), target ≥ 3R. **Pyramid:** only once tp1 is done (stop at breakeven or better): add on a fresh confirmation bar + retest, risk ≤ 5% (ledger `--pyramid`), stop at the last swing. Exit early only on thesis invalidation (completed 15m close back through the setup level against me) or a news shock. No exits for "slow" or "slightly red".

### After losses and the drawdown ladder (replaces v1's lock-out)
11. **Loss streak** (counted per position incl. banked partials): 0–1 loser: normal tiers. **2 losers: max risk 10% (B+ stays 8%) — all grades still allowed.** **3+ losers: max 8%, A/A+ only** and 30 min break. A winner resets the streak.
12. **Equity ladder:** ≥ $90 normal. **$70–90: cap 12%.** **$50–70: cap 10%, A/A+ only, max 2 open.** **≤ $50: HARD FLOOR** — ledger closes everything and locks (the other two bots ended under $50). **≥ $200: LOCK** — close everything, stop.

### Events, clock, data
13. Respect the table in B: blackouts are enforced by the ledger. Before a blackout, a trade at +1R or better gets its stop to breakeven; otherwise it keeps its structural stop. After a release, trade only the completed-bar break + retest, never the first spike.
14. Clock (ledger enforces): entries 08:00–23:30; ETFs 15:35–21:30 and flat 21:55; FX/gold/oil entries to 22:30 and flat 22:55; crypto to 23:30; all flat **23:55**.
15. **Data hygiene.** Flag any price unchanged > 5 min in the tick log (`ledger.py size` prints it): second source before trading (gold: `curl -s https://api.gold-api.com/price/XAU`; TV bid/ask vs close diverge > 3 bp → use close). FX/gold bars come from the watcher tick log (Yahoo is blocked); crypto bars from Coinbase; ETF quotes Alpaca IEX read-only; never trade delayed WTI/Brent/silver; PAXG is shape only. A tick log gap > 5 min: re-check the stop/target with a live quote before acting.
16. **Journal every run**, including "no trade because…". Report only opens, closes/partials, stop moves, and lock/floor events; otherwise silent.
