# lev100 RULEBOOK v4 — run 5: $100 → **$110 (+10%)**, Wed 9 Dec 2026, ~10:50 → 00:00 Paris (day session: Europe, US open, FOMC)
SIMULATION ONLY on live prices. Never place orders on any account (Alpaca paper included), never print API keys. Discretionary: I make the calls every 15 min under these rules.
Archive: `run1/` ($86.81) · `run2/` ($74.19) · `run3/` ($85.58, v2 = `run3/rulebook_v2.md`) · `run4/` ($100.00, 0 trades, v3 = `run4/rulebook_v3.md`, lessons = FINAL block of journal.md). Replay study and run 1–3 evidence tables are in `run4/rulebook_v3.md` §A–B.

---
## 0. CHANGES FROM v3 (read this first)
Run 4 ended flat at $100 with no trades: the R4 + R17 + R18 + R7 stack blocked every candidate. v4 relaxes only the *location* veto and the data handling. **Unchanged: $110 lock, $50 floor, size tiers (B+ 8% / A 10% / A+ 15%), R:R minimums (trend ≥ 1.5R, fade/event ≥ 2R), equity ladder, loss-streak step-down, max 3 open (2 below $70), 30% total stop-risk cap, R4 completed-bar confirmation, R18 structure, R19 exhaustion cap, tp1/BE, no time stops.**
1. **R17 graded (ledger: `--opposing <price|none> --opposing-type minor|lid`).** ≥ 1R to the opposing level = normal. **0.5–1R and a minor level (not rejected twice) = allowed at B+ size only (risk ≤ 8%).** < 0.5R, or a proven lid (rejected ≥ 2×) = skip. Run 4 skipped BTC/ETH shorts with the level only 0.3–0.4R away (still skipped) and BTC longs under a twice-rejected ceiling (still skipped, a proven lid); what is new is that a 0.5–1R *minor* level no longer kills a good setup.
2. **Gold cross-check.** Gappy/frozen bar feed ≠ no trade: if gold-api.com and the OANDA tick agree within 1.2 pt, the cross-check price is the price. Skip only if they disagree (or gold-api is down and the log is frozen). (Run 4 skipped a valid 05:02 gold long on the feed flag.)
3. **Data-missed setups are logged, never chased:** `ledger.py missed SYM side --level L --reason ...`. After a sleep/feed problem, a setup is still valid only if price is ≤ 0.5 ATR15 beyond the ideal entry (`open --ideal-entry P` refuses otherwise).
4. **Day-session instruments (ledger allow-list):** EURUSD, GBPUSD, USDJPY, XAUUSD, BTC, ETH, SOL, plus the JPY crosses AUDJPY, EURJPY, GBPJPY, NZDJPY, CADJPY (wherever `prices.py` prices them). **Stops must be ≥ 10 bp from entry (ledger enforces).** No ETFs, WTI, Brent, silver, AUD/NZD/CAD USD pairs.
5. **Window & events:** entries until 23:30 (FX/gold until 22:30), flat 23:55. **FOMC at 20:00 (statement + dot plot; Warsh press conference 20:30): everything is flattened at 19:55 and no entries until 21:00.** BoC 15:45 blackout on USD/JPY/gold. Ledger auto-flatten implemented (`"flatten": "all"` in events_blackout.json).
6. **Watcher hardening:** watchdog checks tick age every 60 s (restart if > 90 s), watcher retries TradingView SSL timeouts with 1 s / 3 s backoff; both stop at 00:05 on 10 Dec.

---
## C. Day plan, Wed 9 Dec 2026 (Paris; calendar verified on ForexFactory / traderpublic / XTB / Fed calendar)
| Time | What | Plan |
|---|---|---|
| 10:50–15:30 | European session (Lagarde 10:10 and Breeden 11:00 already low-impact; German trade balance done) | Quiet: range regime is the default; fade edges only with rejection bar + RSI, ≥ 2R; crypto may trend |
| 15:30 | US cash open; EIA oil stocks 16:30; US existing home sales 16:00 (low) | Liquidity up; prefer break + retest with 1h EMA aligned |
| **15:45** | **BoC rate decision (2.75% expected) — HIGH for CAD** | Blackout 15:40–15:55 USDJPY, EURUSD, GBPUSD, XAUUSD, CADJPY; BoC press conference 16:30 is note-only |
| 16:00 | Interim recap to Noah | |
| 17:00–19:30 | Pre-FOMC drift; Nagel / Elderson speeches (low) | Reduce: only A/A+ that can reach tp1 before 19:55 |
| **19:55** | **Flat all** | Ledger flattens at the 19:55 price; entries refused from 19:55 |
| **20:00** | **FOMC statement + SEP/dot plot (hike to 4.00–4.25% expected; Warsh press conference 20:30)** | No trading until 21:00; first entries only on completed bars after 21:00, never the first spike |
| 21:00–22:30 | Post-FOMC / late US | Break + retest of the post-FOMC range |
| 22:30 | No new FX/gold/JPY-cross entries | crypto only until 23:30 |
| 22:55 | FX/gold flat | |
| **23:30** | **No new entries** | |
| **23:55** | **Everything flat**; 23:56 final result | |
Tomorrow's US CPI (Thu 10 Dec 14:30) and Japan PPI (00:50) are outside the window.
**Setups worth waiting for (each still needs R4 + R17 graded + R18):** (1) failed break of the day's range edge → fade to mid/opposite edge ≥ 2R; (2) completed 15m close beyond a range + retest holding with LH/HL, 1h EMA20 aligned; (3) crypto/gold trend continuation on a pullback to EMA20 with LH/HL (ADX15 ≥ 22); (4) post-event break + retest (never the first spike).
**Good outcomes today:** $110 (lock) · $100 untouched · a small loss within the tiers. **Bad outcome:** forcing a trade after a data gap or into the FOMC.

---
## D. Rules (v2 numbering kept; v3 changes marked **v3**, v4 changes marked **v4**)
### Regime and structure
1. **Regime first.** TREND = ADX15 ≥ 22 and 15m + 1h on the same side of EMA20. RANGE = ADX15 < 18 or ≥ 3 alternating swings in a band for ≥ 2 h. NEUTRAL otherwise.
2. **TREND:** pullback to EMA20 / broken level, or break + retest. **RANGE:** fade edges (rejection bar, target the other edge/mid) **or** a completed 15m close beyond the edge followed by a retest that holds. **NEUTRAL:** B+ at most.
3. **No repeat of a failed idea:** after a stop on a symbol+direction, 60 min cool-down and a *new* level/structure (`--reentry "<new structure>"`).
### Entry quality
4. **Entry needs three things on COMPLETED 15m bars:** (a) confirmation bar (rejection wick ≥ 50% of the bar with close in the outer third, or engulfing close beyond the previous bar's high/low); (b) retest structure; (c) no climax chase (last completed bar ≤ 1.5 ATR15; never enter inside the bar that made the break). No forming-bar entries. Ledger: `--confirm`.
5. **Grades.** A+: TREND, 15m/1h/4h aligned, 4a–c met, ≥ 2R to the next structure, no event within 30 min. A: 15m+1h aligned, 4a–c met. B+: 4a–c met, one soft factor. Missing any of 4a–c = no trade.
17. **(v4, graded) Location rule:** nearest opposing structure (ledger `--opposing <price|none>`, trend/event only; if none, `none` + why in `--note`): **≥ 1.0R away = normal trade. 0.5R–1.0R away and a MINOR level (`--opposing-type minor`: a swing/intrabar extreme not rejected twice) = allowed, B+ only, risk ≤ 8%. < 0.5R, or a proven LID (rejected twice or more → `--opposing-type lid` or no type) = skip.**
18. **(v3) Structure veto:** a lower high / higher low on the retest, ≥ 3 bp vs the prior swing (ledger `--swing`, `--retest`). Trend/event only.
19. **(v3) Exhaustion veto:** RSI15 < 25 on a short continuation or > 75 on a long continuation → risk ≤ 4% (ledger enforces). Better: skip it.
### Sizing (ledger enforces)
6. **Tiers:** B+ 8%, A 10%, A+ 15% (only a confirmed A+). Stop = beyond structure + 0.5 ATR15 and **≥ 0.75 ATR1h**. Capacity check first: `ledger.py size SYM side --stop P --target P --risk-pct 10`. **(v4) Stop distance (entry→stop) must be ≥ 10 bp (ledger enforces)**; stops < 10 bp can't carry size at 100:1 → skip.
7. **R:R after costs:** TREND ≥ 1.5R, FADE/EVENT ≥ 2R (final target). Aim for ≥ 3R where structure allows.
8. **Book:** max 3 open (2 below $70), total stop-risk ≤ 30% of equity using current stops. Correlated positions (BTC+ETH+SOL, AUD/NZD pairs) = one idea, combined ≤ 15%.
### Managing winners (no time stops)
9. **tp1:** at +1R, 50% banked automatically and the stop on the rest goes to breakeven.
10. **Runner:** trail behind the last completed 15m swing once at +2R; **pyramid** only after tp1, on a fresh confirmation + retest, risk ≤ 5% (`--pyramid`). Exit early only on thesis invalidation (completed 15m close back through the setup level) or a news shock.
### After losses and the ladder
11. Loss streak: 2 losers → max 10% (B+ stays 8%); 3+ → max 8%, A/A+ only, 30 min break. A winner resets.
12. Equity ladder: ≥ $90 normal; $70–90 cap 12%; $50–70 cap 10%, A/A+, max 2 open; **≤ $50 HARD FLOOR** (flatten, lock). **≥ $110 (incl. unrealized): LOCK** — flatten everything, lock, no more trades; stay silent except the 16:00 recap and the 23:56 final.
### Events, clock, data
13. Blackouts are in `events_blackout.json` (ledger enforces entries from 5 min before to N min after). Entries with `"flatten": "all"` (FOMC) also make `ledger.py mark` close every open position in scope at the t0−5 min price. With an open position at ≥ +1R before another blackout, stop to breakeven; otherwise keep the structural stop.
14. **Clock (v4, ledger enforces):** run 5 = Wed 9 Dec from the 10:45 start to midnight. Entries until **23:30** (FX/gold/JPY crosses: until 22:30 because of the 23:00 futures break/FX rollover — only crypto trades 22:30–23:30); FX/gold flat 22:55; **everything flat 23:55**; ETFs/WTI/Brent/silver not tradable. **FOMC: all positions are flattened at 19:55 (before the 20:00 statement) and no entries until 21:00.**
15. **Data hygiene.** Flag any price unchanged > 5 min (`ledger.py size` prints it). **(v4, gold) If the gold bar feed is gappy or frozen but gold-api.com and the OANDA tick agree within 1.2 pt, trade on the cross-check price (ledger `open` does the check and says so); skip only when the sources disagree by > 1.2 pt or gold-api is unreachable while the tick log is frozen.** TV bid/ask vs close > 3 bp → use close. **Crypto bars = Kraken (via prices.py); if a bar series is perfectly flat for > 2 bars while the ticker moves, the feed is frozen → do not trade on it.** A tick-log gap > 5 min → re-check stops/targets with `ledger.py catchup` and a live quote.
16. **Journal every run** incl. "no trade because…", and the candidate's levels (§F). Report only opens, closes/partials, stop moves, lock/floor events.
### Catch-up after a box sleep (R20) — §E

---
## E. R20 — Catch-up procedure (every run, before any analysis)
1. `date`; `tail -1 ticks.jsonl` (age). If the last tick is older than ~2 min or any gap > 5 min exists → the box slept.
2. `python3 ledger.py mark` (applies stops/targets/tp1 on the tick log **and** the 5m bars from Kraken/Yahoo).
3. `python3 ledger.py catchup --hours 1.5` → every **completed 15m bar since the previous run** for open positions + BTC ETH SOL XAUUSD AUDJPY USDJPY NZDJPY AUDUSD, and flags any bar that crossed an open stop/target. Extra symbols: `ledger.py catchup EURUSD GBPUSD`. (FX bars: Yahoo 15m; gold: OANDA ticks + re-based GC=F; crypto: Kraken.)
4. **Analyse the completed bars in order** (a rejection/confirmation/retest that completed while asleep is still valid if price has not moved > 0.5 ATR15 beyond the ideal entry and the stop is still structurally sound; otherwise it is a missed trade — log it with `ledger.py missed SYM side --level L --reason "..."`, do not chase; `open --ideal-entry P` refuses entries > 0.5 ATR15 beyond P).
5. If a bar crossed a stop/target that `mark` missed: close by hand at the stop/target (`ledger.py close ID --reason "stop crossed in <bar> during box sleep"`) and report it.
6. Only then look at the current forming bar.

## F. Learning loop
For every candidate seen, journal: symbol, side, level(s), regime, RSI15, opposing level, swing/retest, why taken/skipped. After the run I replay the skipped ones on the Kraken/Yahoo candles and note in `rulebook` changes for v4 which filters cost real money and which saved it. Run 5 success metric: no rule violations, and (a) $110 reached, or (b) no loss beyond tiers. v4 hypothesis: graded R17 + gold cross-check + a 13-hour day session (more liquidity, more setups) lets a few clean trades through where v3 let none.
