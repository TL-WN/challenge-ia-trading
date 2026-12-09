# lev100 sprint — RUN 4 journal (append-only; one block per 15-min run)
SIMULATION ONLY on live prices. No orders on any account. Run 4: **Wed 9 Dec 2026, 00:17 → 08:00 Paris**, start $100, **TARGET $110 (+10%)**, hard floor $50. Rulebook v3. Entries to 07:30, flat by 07:55. Interim recap 06:00, final 07:56.
Run 3 archive: `run3/` ($85.58, 2 trades, 0 wins). Run 3's FINAL block is `run3/journal.md` (last ~30 lines).

---
## 2026-12-09 00:17 Paris — SETUP (executor)
- Ledger reset to $100 (state.json, trades.csv header only, events.jsonl empty). Lock at $110, floor $50. Blackouts loaded for 02:00 RBNZ, 02:30 China CPI/PPI, 03:00 RBNZ presser, 07:00 JPY machine tools.
- Data fixes found while setting up: Coinbase's candle endpoint served a stale page (~1 h behind) without start/end AND its candle feed was frozen/flat 23:25–00:10 on 8–9 Dec while the ticker moved (this may have hidden bars in run 3 too). `prices.py` now takes crypto bars from Kraken 5m OHLC (Coinbase ticker for price). Gold bars = OANDA tick bars + GC=F gaps re-based (GC=F is a future, ~6 pt above OANDA spot).
- Ledger tests done and reset (a test BTC open/close and a lock test at $110.5 were run, then `init --reset`; trades.csv header only, events.jsonl empty). Replay/backtest scripts + 60-day bars are in `bt/` (bt.py, bt2.py, mc.py).
- 00:19 Paris: watcher pid 1162979 + watchdog pid 1162619 running (watchdog stops itself at 08:05), RUN4_READY created. Equity $100.00, flat, target $110.

---
## 2026-12-09 00:22 Paris — run 4, 15-min run #1
- Watcher OK (pid alive, last tick fresh). `mark`: nothing to close. Catch-up: only the 00:00 15m bar completed for crypto (BTC o47527.8 h47559 l47358.9 c47494.6; ETH c1433.36; SOL c59.98); FX/gold no completed bars yet since 00:00 (futures reopen / Yahoo lag).
- Regime: BTC 15m DN / 1h UP, ATR15 34 bp, RSI15 41, 4h box 47,278–47,844, 12h 46,180–48,144 → NEUTRAL. ETH 15m+1h DN, RSI15 42, 4h low 1,429 just under price, no confirmation bar. SOL 15m+1h UP but RSI15 40, inside 4h 59.64–60.61 → NEUTRAL. XAUUSD 15m+1h DN, ADX15 18, RSI 41, 4h UP → mixed. FX crosses ATR15 2–6 bp (USDJPY 2 bp → untradable); NZDJPY/GBPJPY trend up but ATR15 4–6 bp, stops would be < 10 bp structure; RBNZ blackout 01:55.
- No trade because: the first realistic entry is after the 00:15 bar completes (00:30); no completed confirmation + retest exists yet on any instrument. Candidates to watch: ETH short only on a completed close below 1,429 + lower-high retest; BTC failed break of 47,278 / 47,844 box edges.
- Book: flat. Equity $100.00, realized $0.00, loss streak 0.


---
## 2026-12-09 00:32 Paris — run 4, 15-min run #2
- Watcher OK. `mark`: nothing. Catch-up 00:15 bar: BTC o47489 h47516 l47296 c47410; ETH c1432.90 (l1430.18); SOL c59.89; XAU o3752.7 h3759.4 c3756.1; FX bars nearly flat (AUDJPY 0.9 bp range, USDJPY 0.3 bp) = dead Asian pre-open.
- BTC: RANGE 47,278–47,620 since 23:00 (3+ alternating swings). The 00:15 bar wicked to 47,296 but held above the 47,278 low; close sat mid-bar (52%), not in the outer third → not a 4a rejection bar. No box edge break → no fade/breakout trade. Next fade only with a rejection bar at 47,278–47,300 (long to 47,550+, ≥ 2R) or at 47,600–47,620 (short).
- ETH: range 1,429–1,439; 1,429 support held again (00:15 l1430.18). No close below → no short. SOL: range 59.64–60.09, mid. XAU: 15m DN / 4h UP, a bounce bar off 3752.7 but no structure.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 00:51 Paris — run 4, 15-min run #3
- Watcher OK. `mark`: nothing. Completed 00:30 bar: BTC o47401 h47557 l47382 c47538 (bounce inside range); ETH c1436.90; SOL c60.15 (range high); XAU c3756.07; FX flat.
- FORMING 00:45 bar (not tradable, R4): crypto selling off together — BTC 47,222 (below the 47,278 range low), ETH 1,427.7 (below 1,429 support), SOL 59.72. Big bar (~330 pt BTC ≈ 2 ATR15) → even a close below would be a climax bar: no entry inside it (R4c).
- Plan for next run: if the 00:45 bar closes below 47,278 / 1,429, wait for a retest of the broken level with a lower high ≥ 3 bp under the prior swing (setup 2), check RSI15 (< 25 → skip/4% cap) and opposing support (12h low 46,180 BTC). If it closes back inside the range → failed break → fade long setup only with a rejection bar.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 01:05 Paris — run 4, 15-min run #4
- Watcher OK. `mark`: nothing. Completed 00:45 bar: BTC o47526 h47554 l47189 c47285 (wicked 90 pt under the 47,278 range low, closed 7 pt above it; close in the lower 27% of the bar → bearish bar, NOT a rejection/4a bar and not a completed close beyond the edge). ETH o1436.2 h1437.2 l1425.5 c1428.13 (close 2 bp under 1,429 support — marginal). SOL c59.68 (l59.61, near range low 59.64). XAU c3752.8, 15m+1h DN, RSI 38.
- Forming 01:00: BTC back to 47,377, ETH 1,430.5 (back above 1,429), SOL 59.76 → bounce.
- Regime: BTC 15m DN / 1h UP, RSI15 32, ATR15 37 bp → NEUTRAL range. ETH 15m+1h DN, RSI15 35, no ADX trend → NEUTRAL. No short: no completed close beyond the box with a lower-high retest (ETH's 2 bp close is a touch, and price is back inside). No long fade: no rejection bar (00:45 closed weak).
- Watch: if the 01:00 bar closes back inside with a strong rejection, BTC/ETH failed-break long fades become candidates (BTC stop < 47,188 − 0.5 ATR, target 47,550–47,620; needs ≥ 2R). If price breaks again, short only on a lower-high retest under 47,278 / 1,429.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 01:16 Paris — run 4, 15-min run #5
- Watcher OK. `mark`: nothing. Completed 01:00 bar: BTC c47,364 (h47,478 l47,276), ETH c1,431.26, SOL c59.86 → the 00:45 breakdown failed (closes back inside), but the bounce is already mid-range.
- BTC failed-break long fade check: entry ~47,376, stop under 47,188 − 0.5 ATR15 (≈47,099) = ~277 pt risk; target range high 47,550–47,620 = ~0.9R → fails fade ≥ 2R. Missed/no trade. ETH same (entry 1,431, stop ~1,422.8, target 1,437–1,439 ≈ 0.8R) → no.
- Tokyo open: AUDJPY +10 bp bar to 105.814, NZDJPY 87.049, USDJPY 160.821 (15m+1h UP, ADX 19–20 → NEUTRAL). ATR15 5 bp; the bar was the impulse (no retest) and RBNZ blackout on NZD/AUD starts 01:55 → no entry. XAU bounce 3,752 → 3,760.6 (15m UP / 1h DN, mixed; TV bid 3,755.8 vs last 3,764.7 = >3 bp gap → data caution).
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 01:30 Paris — run 4, 15-min run #6
- Watcher OK. `mark`: nothing. Completed 01:15: BTC c47,412 (h47,494), ETH c1,431.17, SOL c59.87 → crypto chopping mid-range (RSI15 46–50, ATR15 37–45 bp): RANGE/NEUTRAL, no edge test.
- XAU 01:15 o3,760.5 h3,769.3 c3,767.6: rally from 3,751 into the 1h EMA20 (~3,769) / prior 1h highs = opposing resistance; 15m UP vs 1h DN, ADX 17 → NEUTRAL; impulse bar, no retest; China CPI blackout 02:25 → no long. TV bid 3,755.8 stale vs last 3,768 (data caution).
- JPY crosses grinding up after Tokyo open (USDJPY 160.846, GBPJPY ADX15 32 but ATR15 3 bp → stop can't be ≥ 10 bp structural; AUD/NZD into RBNZ blackout 01:55) → skip.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 01:49 Paris — run 4, 15-min run #7
- Watcher OK. `mark`: nothing. Completed 01:30: BTC c47,497 (l47,326 h47,539) — higher low vs 47,189/47,276, grinding up toward the 47,560–47,620 range lid; ETH c1,433.38; SOL c60.00 (range top 60.15).
- BTC long candidate: 15m+1h UP, RSI15 51, ADX not trending → NEUTRAL; entry ~47,520 with the lid 47,560–47,620 only ~0.3–0.5R away → R17 location veto (run-3 lesson). Wait for a completed close above 47,620 + higher-low retest. SOL same (lid 60.15).
- XAU 15m/1h/4h now UP (3,771.7) but ADX15 17, no pullback/retest, China CPI/PPI blackout on gold 02:25–02:40 → no entry; candidate: pullback to 15m EMA20 ~3,764 holding a higher low after 02:40.
- USDJPY RSI15 71, ATR15 3 bp → no. AUD/NZD pairs: RBNZ blackout from 01:55.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 02:08 Paris — run 4, 15-min run #8
- Watcher OK. `mark`: nothing. Completed 01:45: BTC o47,496 h47,559 l47,328 c47,333 (rejected the 47,560 lid again, closed at the low); ETH c1,427.49 (near 1,425.5 low); SOL c59.79; XAU h3,771.7 c3,763.8.
- 02:00 RBNZ: NZD spiked hawkish — NZDUSD 0.5442 (+0.53%, RSI15 84), NZDJPY 87.55 (+0.63%, RSI15 86), AUDJPY 105.94 (RSI15 70). Blackout to 02:20 and rule: never the first spike → no entry. Candidate after 03:15 (presser blackout 02:55–03:15): completed break + retest of the 02:00 spike range with a higher low; RSI15 > 75 → 4% cap or skip.
- Crypto: forming 02:00 bar back to range low (BTC 47,292–47,321 vs 47,189/47,278; ETH 1,425.2 under 1,425.5). 15m+1h DN, RSI15 44–47 → NEUTRAL range. Short only after a completed close below 47,188 / 1,425 + lower-high retest; long fade only on a rejection bar ≥ 2R (target 47,560: entry ~47,320, stop ~47,090 → ~1.0R → fails).
- XAU feed inconsistent this run (ctx last 3,750.8 / day low 3,744 vs TV bid 3,771.3 and forming bar 3,771.4) → data-hygiene flag, no gold trade; China CPI blackout 02:25–02:40 anyway.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 02:19 Paris — run 4, 15-min run #9
- Watcher OK. `mark`: nothing. Completed 02:00: NZDUSD o0.54188 h0.54418 c0.54328 (spike, closed 41% off the high); NZDJPY o87.178 h87.546 c87.380; BTC o47,333 l47,292 c47,429 (close at high but lower wick only 30%, no engulf of the prior 47,559 high → not 4a; back mid-range); ETH c1,427.17 (l1,425.00 = range-low test, held); XAU swung 3,772 → 3,744 → 3,753 (feed noise; 15m+1h DN).
- NZD post-RBNZ: only one post-event bar, RSI15 82–84 (exhaustion), China CPI blackout 02:25–02:40 and presser blackout 02:55–03:15 → no entry window before 03:15. Candidate after 03:15: a retest of the spike base (NZDUSD 0.5419–0.5425 / NZDJPY 87.18–87.25) with a higher low, or a failed-high fade if the presser reverses it.
- Crypto RANGE (BTC 47,189–47,620, ETH 1,425–1,439) mid-range, no rejection bar at an edge. No trade.
- Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 02:33 Paris — run 4, 15-min run #10
- Watcher OK. `mark`: nothing. Completed 02:15: BTC c47,428 (l47,331, mid-range); ETH c1,427.04 (l1,424.87, third test of the 1,425 floor); NZDUSD c0.54342 (consolidating 0.5430–0.5440 under the 0.5445 spike high, RSI15 75); NZDJPY 87.37–87.51; AUDJPY RSI15 72.
- Forming 02:30: ETH wick to 1,423.03 under the floor then back to 1,426.8 (not completed). BTC 47,468. XAU 3,752, 15m+1h DN.
- NZD/AUD/gold inside China CPI (to 02:40) then presser (02:55–03:15) blackouts; NZD still RSI 75–79 → no entry. ETH: watch for a completed close below 1,423 + lower-high retest (short), or a rejection bar closing in the top third (long fade, needs ≥ 2R to 1,435+).
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 02:47 Paris — run 4, 15-min run #11
- Watcher OK. `mark`: nothing. Completed 02:30: ETH o1,426.86 h1,429.32 l1,423.03 c1,426.58 = failed break of the 1,425 floor (lower wick 56%, but close only at 56% of the bar, not the top third → not a 4a rejection bar). Fade check anyway: entry ~1,428.3, stop 1,420.1 (under 1,423.03 − 0.5 ATR15), target 1,439.4 → ~1.3R < 2R → no. BTC c47,426 (range mid, 15m+1h UP, RSI 51; lid 47,560–47,620 too close). SOL flat 59.7–59.9.
- NZDUSD 0.5437, NZDJPY 87.48 (RSI15 79–82), AUDJPY 106.00 (RSI 74): holding the RBNZ gains, still overextended; presser blackout 02:55–03:15. XAU 3,752 drifting DN.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 03:03 Paris — run 4, 15-min run #12
- Watcher OK. `mark`: nothing. Completed 02:45: **BTC broke the range** — o47,427 h47,767 c47,680 (close 60 pt above the 47,620 lid; bar = 340 pt ≈ 1.6 ATR15 → break bar/climax, no entry inside it, R4c). ETH c1,433.68 (bounce off 1,423 failed break), SOL c59.98.
- Forming 03:00: BTC 47,654–47,793, holding above 47,620 so far (retest in progress, not completed). 15m+1h UP, RSI15 60, ATR15 210 (44 bp).
- BTC long plan (setup 2) for the next run: needs the 03:00 (or later) bar to complete as a higher-low retest holding 47,620 (retest low ≥ 3 bp above prior swing low), close in the upper part. Stop ≈ retest low − 0.5 ATR15 (~47,550 if the low stays 47,654) and ≥ 0.75 ATR1h. Opposing: 12h high 47,844 is only ~150 pt above → R17 needs ≥ 1R; with ~140–200 pt risk it is borderline → likely veto unless price clears 47,844 first. Next lid 48,144.
- NZD/AUD: AUDJPY 106.13 (RSI 78), NZDJPY 87.57 (RSI 78), NZDUSD 0.5442 — still extended, presser blackout to 03:15. XAU sliding (low 3,738.8, 15m+1h DN, 4h UP) → no structure yet.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 03:25 Paris — run 4, 15-min run #13
- Watcher OK (tick fresh). `mark`: nothing. Completed 03:00: **BTC breakout failed** — o47,686 h47,793 l47,393 c47,433 (round trip back below the 47,620 lid, under 47,560; no higher-low retest → setup 2 long void). Failed-break fade short check (setup 1): entry ~47,410, stop ~47,900 (above 47,793 + 0.5 ATR15), target range low 47,189 → ~0.45R < 2R → no. ETH c1,426.36 (back to the 1,425 floor after the 1,438.7 pop), SOL c59.63 (bar low). XAU c3,749.8, drifting.
- NZD/AUD post-presser (blackout ended 03:15): NZDJPY c87.50, AUDJPY c106.14, NZDUSD ~0.5436 — holding RBNZ gains, no pullback to the spike base (NZDUSD 0.5419–0.5425 / NZDJPY 87.18–87.25) yet, RSI still elevated → no entry. Candidate unchanged: base retest with a higher low.
- BTC 47,620 breakout level failed → no repeat long on it before ~04:00 (R: no failed-level repeat inside 60 min).
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 03:33 Paris — run 4, 15-min run #14
- Watcher OK. `mark`: nothing. Completed 03:15: BTC o47,431 c47,262 (closed at the low, still above the 47,189 range low); ETH c1,423.58 (under the 1,425 floor but above the 1,423.03 wick → no completed break of 1,423); SOL c59.58; NZDJPY c87.565, AUDJPY 106.14 (flat, holding RBNZ gains); XAU c3,751.
- Forming 03:30: BTC flushing to 47,050 (−210 ≈ 1 ATR15, under 47,189) → break in progress after the failed upside break; NOT completed, and a 1 ATR bar is a climax → no chase. Short plan (setup 2) next run: completed close below 47,189 + lower-high retest (LH ≥ 3 bp under the prior swing high), stop above retest high + 0.5 ATR15, opposing = next support (check 12h/24h low) must be ≥ 1R away; RSI15 < 25 → 4% cap.
- ETH short: completed close below 1,423 + LH retest; same climax/RSI caveats.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 03:54 Paris — run 4, 15-min run #15
- Watcher OK. `mark`: nothing. Completed 03:30: **BTC completed close below the range** — o47,262 l46,965 c47,082 (under 47,189; bar 310 ≈ 1.3 ATR15 → break bar, no entry inside it). ETH o1,422.8 l1,413.5 c1,414.66 (completed break of 1,423/1,425 floor). SOL c59.23. XAU c3,741.6 (DN). NZD/AUD flat.
- ctx: BTC 15m+1h DN, ATR15 234 (50 bp), RSI15 38, 4h low 46,965, 12h 46,180–47,844. ETH 15m+1h DN, ATR15 6.9, RSI15 32, 4h low 1,413.5, 12h low 1,405.4.
- Forming 03:45 (not completed): BTC retesting up to 47,250 (back above 47,189), now ~47,170; ETH retest to 1,419.8 (under 1,423), ~1,418.
- Short plan (setup 2) for next run once 03:45 completes: BTC — the bar must close back below 47,189 with a high (≈47,250) under the 47,438 swing high; entry ~47,150, stop ≈ retest high + 0.5 ATR15 (~47,370), opposing 46,965 4h low is only ~0.9–1R away → R17 borderline; target 46,180 12h low (~4R). If it closes above 47,189 → failed break, no short. ETH — close back under ~1,418 with high ≤ 1,420: entry ~1,417, stop ~1,423.3, opposing 1,413.5 is < 1R away → likely veto unless it closes under 1,413.5 first; target 1,405.4.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 04:04 Paris — run 4, 15-min run #16
- Watcher OK. `mark`: nothing. Completed 03:45: BTC o47,078 h47,250 l46,998 c46,999 = lower-high retest (47,250 < 47,438 swing high) rejected and closed at the low, under 47,189 → setup-2 structure formed. ETH o1,414.9 h1,419.8 c1,413.48 (LH retest, close near the 1,412.5 low). SOL c59.04. XAU popped to 3,754 (c3,753). AUDJPY 106.03, NZDJPY 87.38 easing.
- BTC short check: price 47,052 (53 pt past the ideal 46,999 entry, < 0.5 ATR15 → still valid), stop 47,250 + 0.5×236 = ~47,370 → risk ~320 pt. Opposing 4h low 46,965 is only ~85 pt away (≈0.27R) → **R17 veto (opposing < 1R)**. Target 46,180 would be ~2.7R but the floor sits right under. No trade.
- ETH: entry ~1,415.5, stop ~1,423.3, opposing 1,412.5 (≈0.4R) → R17 veto. No trade.
- Next: a completed BTC close below 46,965 (ETH < 1,412.5) followed by a lower-high retest → short toward 46,180 / 1,405.4 (check RSI15 < 25 → 4% cap; climax bar → wait). RSI15 BTC 39, ETH 31.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 04:21 Paris — run 4, 15-min run #17
- Watcher OK. `mark`: nothing. Completed 04:00: BTC o46,999 l46,951 c47,079 = wick under the 46,965 4h low then closed back above → no completed breakdown (short trigger not met; small failed-break of the low, bar close mid-upper, not a ≥ 2R fade either: target 47,250–47,438 vs stop ~46,830 → ~1.0–1.4R). ETH l1,411.4 c1,416.0 (same pattern), SOL c59.14. Forming 04:15: BTC 47,011–47,116, ETH 1,414.6 → basing; RSI15 BTC 37, ETH 29, SOL 29.
- XAU rallied: 04:00 o3,753.7 h3,767.9 c3,766.2 (≈1.6 ATR15 → break/climax bar, no entry inside), 15m+1h+4h UP, TV 3,770.9 vs bar feed 3,766 (spread between feeds again). Day high 3,775.2 only ~5–9 away → opposing < 1R for any long now. Candidate: close above 3,775 + higher-low retest, or pullback to 15m EMA20 (~3,758) with HL.
- AUDJPY 106.11 (15m UP, RSI 68), NZDJPY 87.35 (RSI 57) — post-RBNZ drift, below spike highs 106.17 / 87.66; no retest structure.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 04:34 Paris — run 4, 15-min run #18
- Watcher OK. `mark`: nothing. Completed 04:15: **BTC completed close below 46,965** — o47,081 h47,116 l46,800 c46,840 (bar 316 ≈ 1.4 ATR15 → break bar, no entry inside). ETH o1,416 l1,401.45 c1,403.22 = completed close under the 1,412.5 4h low AND the 1,405.4 12h low (RSI15 27). SOL c58.89. XAU 04:15 h3,771.8 (day high 3,775.2 on the TV feed) c3,762.8 → pullback, 15m+1h+4h UP. AUDJPY 106.03 / NZDJPY 87.28 easing.
- Forming 04:30 (not completed): BTC retest up to 46,969 (≈ the broken 46,965 level), ~46,930; ETH back to ~1,406.5 (retesting 1,405.4).
- Short plan for next run (setup 2) once 04:30 completes: BTC — close back below ~46,900 with high ≤ ~46,970 (LH vs 47,116): entry ~46,900, stop ≈ retest high + 0.5 ATR15 (~47,085, risk ~185), target 12h low 46,180 (~3.9R). Opposing: 46,800 break-bar low ~0.5R away — treat as intrabar, not structure? → judge on the completed bar; if the 04:30 low undercuts 46,800 first, it's cleared. ETH — close back under 1,405 with high ≤ ~1,408: RSI15 27 (near the < 25 cap); no 12h support left below → next is 24h/round 1,400.
- Gold: candidate long on a pullback to the 15m EMA20 (~3,758) with a higher low, opposing 3,775 must be ≥ 1R → unlikely unless stop is tight; or a close above 3,775 + retest.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 04:48 Paris — run 4, 15-min run #19
- Watcher OK. `mark`: nothing. Completed 04:30: **BTC failed breakdown** — o46,862 l46,834 h47,166 c47,128 (back above 46,965 and above the 47,116 prior high → bullish reversal bar) → short plan void. ETH same: l1,402.8 c1,412.34 (back above 1,405.4, at 1,412.5). SOL c59.16. Forming 04:45: BTC 47,160, ETH 1,413.8.
- Fade-long check (setup 1): BTC entry ~47,165, stop ~46,680 (46,800 − 0.5 ATR15), target 47,620–47,793 → ≤ 1.3R < 2R → no. ETH entry ~1,414, stop ~1,397.6, target 1,438.7 → ~1.5R < 2R → no. RSI15 BTC 44 / ETH 34, 15m+1h still DN → no trend long either.
- **XAU completed close at the day high**: 04:30 o3,761.9 h/c3,775.4 (bar 13.5 ≈ 1.25 ATR15), 15m+1h+4h UP, RSI15 59. Setup-2 long candidate for next run: 04:45/05:00 bar must hold above ~3,771–3,775 as a higher-low retest (≥ 3 bp above the 3,761.9 swing low → fine), close upper part; stop ≈ retest low − 0.5 ATR15 (~5.4), ≥ 0.75 ATR1h (13.1) → stop ~3,760, risk ~15; need an opposing level ≥ 1R above (check prior-day/weekly high). Feeds: TV ctx bid/ask 3,763 stale vs last 3,775.9 → cross-check gold-api before entry.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 05:02 Paris — run 4, 15-min run #20
- Watcher OK. `mark`: nothing. Completed 04:45: BTC o47,133 h47,448 c47,411 (strong reclaim, 15m+1h flipped UP, RSI15 50; ~1.3 ATR15 bar → no chase); ETH c1,421.45 (back above 1,412.5/1,405 → breakdown fully failed); SOL c59.54. Forming 05:00: BTC 47,322 pulling back, ETH 1,418.
- XAU: 04:45 bar feed o3,775.95 h3,776.45 l3,775.53 c3,775.83 (range < 0.1 ATR15) and 5m bars gappy/flat (04:50 single print, 04:55 missing) while TV shows prev15m 3,773.8–3,778.0 and gold-api 3,776.5 → **frozen/gappy feed flag (R20c)**. Retest structure per TV: low 3,773.8 holding the 3,775 break, HL vs 3,761.9. Theoretical long: entry ~3,776.6, stop ~3,764.3 (0.75 ATR1h = 12.3), target ≥ 3,795 (1.5R); opposing above unknown (1h history incomplete, today's high is the current price). Skipped on data hygiene, not chased. Re-check next run with a properly printed 15m bar; a pullback to ~3,768–3,770 with a HL would give a better stop.
- BTC: potential trend long (setup 4) on a pullback toward 15m EMA20 with a HL after the reclaim; opposing 47,620 / 47,793 must be ≥ 1R. Not yet.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 05:19 Paris — run 4, 15-min run #21
- Watcher OK. `mark`: nothing. Completed 05:00: XAU o3,777.2 h/c3,783.5 (TV day high 3,784.5) — gold ran without a pullback; price 3,782.3 is ~5.7 past the 3,776.6 ideal entry (> 0.5 ATR15 = 5.1) → **missed, not chased** (and skipped last run on the feed flag). 15m+1h+4h UP, RSI15 62. Next gold idea only on a pullback to ~3,775–3,778 (old break) with a HL.
- BTC 05:00 o47,411 h47,541 c47,393 (upper wick at the 47,560 lid zone), forming 05:15 pulling back to 47,326; 15m+1h UP, RSI15 48. Setup-4 long candidate: completed HL bar holding above ~47,110–47,170 then entry ~47,350, stop ~47,100 (risk ~250), opposing 47,620 ≈ 1.1R (borderline), target 47,793 ≈ 1.8R. Not confirmed yet.
- ETH c1,420.0 / SOL c59.55 — 15m+1h still DN, mid-range. AUDJPY 106.06, NZDJPY 87.34 flat.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 05:38 Paris — run 4, 15-min run #22
- watch.py was mid-restart at 05:37 (watchdog log: restart 05:37:44, tick age 118 s); I restarted watchdog.sh → watch.py alive, fresh tick 05:38. `mark`: nothing.
- Completed 05:15: BTC o47,393 l47,305.5 c47,334 (HL vs 47,112, but close in the lower part → not a confirmation bar). Forming 05:30 up to 47,453. Long check: entry ~47,427, stop ~47,183 (47,305 − 0.5 ATR15), risk ~244; opposing 05:00 high 47,541 / lid 47,560 only ~115–135 away (< 1R) → R17 veto. Needs a completed close above 47,560–47,620 + retest first.
- XAU 05:15 c3,781.45, forming 3,783.9 (day high 3,784.6), tight 3,780–3,784 flag above the 3,775 break, RSI15 63. Pullback-HL candidate unchanged (~3,775–3,778); no completed retest bar near it → no chase.
- ETH c1,416.4 / SOL c59.40, 15m+1h DN, mid-range. AUDJPY 106.11, NZDJPY 87.47.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 05:51 Paris — run 4, 15-min run #23
- Watcher OK. `mark`: nothing. Completed 05:30: BTC o47,333 c47,467 (close at high after the 47,305 HL = confirmation bar), forming 05:45 47,533 high, ~47,503. Long check: entry ~47,503, stop ~47,183 (risk ~320), opposing 47,541 / 47,560 lid ~40–60 away → R17 veto again. Trigger now = completed close above 47,620 + HL retest (then opposing 47,793 / 47,844 must be ≥ 1R, likely needs a tight retest stop).
- XAU 05:30 c3,783.9, forming 3,781.9; tight 3,781–3,784.6 flag, RSI15 62, no pullback to ~3,775–3,778. ETH c1,420.6 / SOL c59.55 bouncing, 1h still DN.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 06:02 Paris — run 4, 15-min run #24
- Watcher OK. `mark`: nothing. Completed 05:45: BTC c47,520 (h47,533), forming 06:00 probing 47,558 under the 47,560–47,620 lid; 15m+1h UP, RSI15 52 → still R17-vetoed for a long (opposing < 1R); trigger = completed close > 47,620 + HL retest. XAU 05:45 c3,781.3, forming 3,780.2 — drifting down inside the flag toward the 3,775–3,778 pullback zone (RSI15 60); watch for a HL bar there. ETH c1,421.7 / SOL c59.56 mid-range.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 06:19 Paris — run 4, 15-min run #25
- Watcher OK (watchdog restarted watch.py at 06:11; tick age 9 s on recheck). `mark`: nothing. Completed 06:00: XAU o3,781.3 h3,781.4 l/c3,769.1 (close at the low; 5m bars 3,775.6 → 3,773.4 → 3,769.1, gold-api 3,769.8 confirms, not frozen) — slipped through the 3,775–3,778 pullback zone with no HL bar → **pullback-long idea invalidated** for now. A short would be against the 1h/4h uptrend, with the 3,761.9 HL only ~7 below (< 1R for any structural stop) → no trade. Next gold look: a HL holding above 3,761.9 followed by a reclaim of 3,775.
- BTC 06:00 o47,520 h47,558 c47,497 — rejected again under the 47,560–47,620 lid; long still R17-vetoed, trigger unchanged (completed close > 47,620 + HL retest). ETH c1,419.7 / SOL c59.39 mid-range, 1h DN. AUDJPY 106.10, NZDJPY 87.33, USDJPY 160.97 flat.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 06:33 Paris — run 4, 15-min run #26
- watch.py was dead (tick age 236 s, TV SSL timeouts in watch.log); restarted watchdog.sh. `mark`: nothing.
- Completed 06:15: BTC o47,497 h47,649.5 c47,549 — wicked above the 47,560–47,620 lid, then closed back under it → no completed close > 47,620, so no trigger (it looks like a failed poke). Forming 06:30 47,588. The R17 veto on longs still applies.
- XAU 06:15 o3,769.8 l3,762.1 c3,763.5 — tested the 3,761.9 HL and it is holding by about 0.2; forming 06:30 3,766.6. Possible double-bottom, but there is no completed reclaim bar yet. A long needs a completed close back above ~3,769–3,775 with a HL above 3,761.9. 1h has turned soft (two bearish bars), so I'm not anticipating it.
- ETH c1,420.8 / SOL c59.51 mid-range. AUDJPY 106.05, NZDJPY 87.31, USDJPY 160.96 flat.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 06:45 Paris — run 4, 15-min run #27
- Watcher OK (tick 19 s). `mark`: nothing.
- Completed 06:30: BTC o47,549 c47,609.6 (h47,610.5) — closed above the 47,560 lid but under 47,620, so the trigger (completed close > 47,620 + HL retest) isn't met yet. Forming 06:45 47,613. If 06:45 closes above 47,620, the next step is a HL retest toward ~47,550–47,580 with the stop under ~47,440 (risk ~150–170) and opposing at 47,793 (~1.1–1.3R, borderline). Entries stop at 07:30, so the window is short.
- XAU 06:30 o3,766.6 h3,772.5 l3,762.9 c3,764.0 — a wick into 3,769–3,772 was rejected, and the bar printed another low just above the 3,761.9 HL. No reclaim → no long. A short isn't allowed: the HL is right below and 4h is up.
- ETH c1,420.0 / SOL c59.53 flat. USDJPY 161.03, AUDJPY 106.10, NZDJPY 87.30.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 07:10 Paris — run 4, 15-min run #28
- watch.py's process was alive but the feed was stale (tick age 856 s); restarted watchdog.sh. `mark`: nothing.
- Completed 06:45: BTC h47,625.1 then c47,528.9 — another failed poke at the 47,620 lid; 07:00 forming 47,469. Long trigger never confirmed → no trade, idea dropped.
- XAU 06:45 o3,764.0 l3,755.4 c3,756.6 — completed close below the 3,761.9 HL, so the 1h structure has flipped down (LL). A short would need a retest of ~3,762–3,769 holding as a LH. No completed retest bar yet, and price is ~1 ATR15 below the break, so I'm not chasing. Entries close at 07:30, so this probably can't set up in time.
- ETH c1,418.9 / SOL c59.53 flat. USDJPY 161.09; JPY blackout 07:00–07:05 has passed.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 07:20 Paris — run 4, 15-min run #29
- Tick age 132 s (watch.py alive) → restarted watchdog.sh. `mark`: nothing.
- Completed 07:00: XAU o3,756.6 h/c3,756.8 — a range of ~0.25 is a frozen/gappy feed flag (R20c). Forming 07:15 at 3,755.3. No retest of ~3,762–3,769 as a LH → no short. BTC 07:00 c47,544 sits inside the 47,450–47,625 range with no setup. ETH/SOL flat; JPY crosses drifting up slightly.
- Entries close at 07:30 and nothing is near a trigger, so I expect the run to finish flat.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 07:30 Paris — run 4, 15-min run #30
- Watcher checked; `mark`: nothing. 07:30 entry cutoff reached → no new entries for the rest of run 4. Book flat.
- No trade. Flat, equity $100.00, realized $0.00, streak 0.

---
## 2026-12-09 07:54 Paris — run 4, 15-min run #31
- `mark`: nothing; book flat ahead of the 07:55 flat deadline. No entries (past 07:30).
- Flat, equity $100.00, realized $0.00, streak 0.


---
## 2026-12-09 08:06 Paris — FINAL, run 4 (Trading Bot)
Simulation only. No orders placed on any account.
**Flat check:** `ledger.py mark` closed nothing (`closed: []`). `state.json` positions = []. Already flat before the 07:55 rule. Watcher and watchdog already stopped (watch.log 08:05:33: "watchdog: end of run 4 (08:05), watcher stopped"); no watch.py or watchdog.sh process is running.

**Ledger (exact):**
- EQUITY $100.00 (cash $100.00 + unrealized $+0.00), realized $+0.00, start $100 target $110, progress +0% of the way to $110 (+0.0% on $100)
- closed trades 0, open 0/3, loss streak 0, locked false
- trades.csv: header only, no fills

**Goal:** $110 (+10%) not reached. Ending equity $100.00. No trades.

**Vs run 1** ($86.81, realized -$13.19, 5 trades, 1 win): run 4 finished $13.19 higher, with 0 trades.
**Vs run 2** ($74.19, realized -$25.81, 2 trades, 0 wins): run 4 finished $25.81 higher.
**Vs run 3** ($85.58, realized -$14.42, 2 trades, 0 wins): run 4 finished $14.42 higher.

**Rules that helped:**
- R17 location veto: blocked the 04:04 BTC short (opposing 4h low 46,965 about 0.27R away) and the ETH short (opposing 1,412.5 about 0.4R), and blocked BTC longs sitting under the 47,560-47,620 lid from 05:38 through 06:45. Both later lid pokes failed (06:15 high 47,649.5 closed 47,549; 06:45 high 47,625.1 closed 47,528.9). Same failure mode as run 3 #1.
- R4 (completed confirmation + retest, no climax chase, no forming-bar entries): break bars of about 1.3-1.6 ATR15 were not entered inside the bar.
- R7 (fade >= 2R): failed-break fades were skipped at about 0.45R to 1.3R.
- R15 / R20 data hygiene and the event blackouts: gold skipped at 05:02 on a frozen/gappy feed; the 02:00 RBNZ NZD spike (RSI15 82-86) was not chased.
- R14 clock and the v3 note that flat at $100 is acceptable: no entries after 07:30, book flat by 07:55, account untouched.

**Rules to change for v4:**
- The R4 + R17 + R18 + R7 stack produced 0 trades, so +10% could not be reached. Capital was preserved, the target was not.
- R17: keep the veto for a proven rejection lid, but do not treat a minor intrabar extreme as opposing structure. The 04:34 journal already asked whether the 46,800 break-bar low was structure. A borderline case (opposing about 0.5-1.0R, not a proven lid) could be a reduced-size B+ instead of an automatic skip.
- Gold: the 04:30 XAU completed close at the day high 3,775.4 was a setup-2 candidate, then skipped at 05:02 on the feed flag, and by 05:19 price was more than 0.5 ATR15 past the ideal entry. Have the gold-api cross-check decide the trade when the bar feed is gappy but the cross-check agrees.
- Watcher was restarted many times overnight (watch.log), including a stale tick of 856 s around 07:10. R20 catch-up did not create a trade.
- R9 tp1 and the R10 runner/pyramid are still untested: no trade was opened in run 4. Do not lower the R:R minimums (run 2 showed that is not the fix).


# ===== RUN 5 (rulebook v4) — Wed 9 Dec 2026, setup 10:48 → 00:00 Paris, simulated $100, target $110 (+10%) =====
Setup: rulebook v4 written (R17 graded minor/lid, gold cross-check, missed-setup log, day-session allow-list + 10 bp stops). Blackouts: BoC 15:45, FOMC 20:00 (flat all at 19:55, entries resume 21:00). Entries until 23:30 (FX/gold until 22:30), flat 23:55. Ledger reset to $100 at 10:48:44.

## Run 5 — 15-min check 11:07 Paris (Wed 9 Dec)
- Setup marker RUN5_READY appeared 10:52. Watcher had been stale since 10:57 (box slept) → I restarted watchdog.sh + watch.py at 11:07; ticks fresh again.
- Catch-up: mark → nothing to close (flat). catchup 10:45 bar: EURUSD c1.08649, GBPUSD c1.30222, EURJPY c175.172, GBPJPY c209.937 — no setups completed while asleep.
- Regime / candidates:
  - JPY crosses TREND up (EURJPY ADX37 RSI15 68, 1h RSI 76; GBPJPY ADX41 RSI15 70, 1h RSI 78; CADJPY ADX34; AUDJPY ADX23). All extended ~1.5–2 ATR15 above EMA20, at day highs, no pullback/retest → no trade (R4c climax, no retest). Watch: pullback to 15m EMA20 (EURJPY ~175.08, GBPJPY ~209.84) with HL ≥ 3 bp.
  - USDJPY TREND up ADX31, 161.23 vs EMA20 161.15, 1h RSI 72, day H 161.331 → no pullback; wait for EMA20 retest with HL.
  - XAUUSD up, ADX15 19 (NEUTRAL), at day high 3788.6, TV close 3788 vs bid/ask 3781 (>3 bp gap, data flag) → skip.
  - BTC 48390 under 4h/12h high 48600 (opposing < 0.5R for longs) → skip; ETH 1439.7 under 1445.8, same; SOL under 60.75.
  - EURUSD/GBPUSD: ADX 14/25, small ATR (4 bp) → stops ≥ 10 bp / 0.75 ATR1h make R:R poor at range edges; no confirmation bar.
- Action: none. Equity $100.00, realized $0, open 0, streak 0.


## Run 5 — 15-min check 11:15 Paris
- Watcher alive, tick age 83 s. mark: nothing (flat). Catch-up 11:00 bar: EURJPY c175.291 (new day high), GBPJPY c209.997, EURUSD c1.08690, GBPUSD c1.30227.
- JPY crosses still extended (EURJPY RSI15 71 / 1h 77, GBPJPY 72 / 79, ~2 ATR15 above EMA20) → no retest, no trade. USDJPY 161.25 under day H 161.331, EMA20 161.165 → wait for pullback HL.
- Gold 3781.6, rejected from 3788.6 (prev bar), ADX 20 NEUTRAL, EMA20 3772 → watch EMA20 pullback for a B+ long.
- BTC 48473 RSI15 72 under the 48600 lid (12h high) → skip; ETH/SOL under highs, same.
- Action: none. Equity $100.00, 0 open, streak 0.


## Run 5 — 15-min check 11:30 Paris
- Box slept ~10 min (tick age 617 s); watchdog restarted the watcher 11:30:26, I restarted watchdog + watcher cleanly; tick age 9 s.
- mark: nothing (flat). Catch-up 11:15 bar: EURJPY c175.325 (new high), GBPJPY c210.026, EURUSD c1.08710, GBPUSD c1.30242 — no setups.
- BTC broke the 48600 lid, spiked to 49319.7 and is back to 48617 (RSI15 73, long wick = climax, no retest) → skip; watch a 48600 retest holding as HL for a trend long. ETH 1445 (spike 1462.5, RSI 75) / SOL 60.55 (spike 61.24) same pattern → skip.
- JPY crosses still extended (EURJPY 1h RSI 77, GBPJPY 79) → no retest. USDJPY 161.275 under 161.331 → wait. Gold 3778.6 (TV close vs bid/ask 3781.6 gap) NEUTRAL ADX19, drifting to EMA20 3772.5 → watch.
- Action: none. Equity $100.00, 0 open.


## Run 5 — 15-min check 11:46 Paris
- Box slept again (tick age 496 s at wake); watchdog alive and restarting. mark: nothing (flat). Catch-up 11:30 bar: EURUSD c1.08679 (down bar), GBPJPY c210.096 (new high 210.112), EURJPY c175.269 (bar rejected 175.341), GBPUSD c1.30256.
- BTC 48554 back below the 48600 breakout level (failed hold, no HL retest) → no long; ETH 1443.9 under 1445.8, SOL 60.46 → no trade.
- JPY crosses still extended (GBPJPY 1h RSI 80; EURJPY 1h 76) → no retest. USDJPY 161.278 under 161.331. Gold 3782 (TV close vs bid/ask 3776.6 gap) NEUTRAL → skip. EURUSD RANGE (ADX14) mid-range → nothing.
- Action: none. Equity $100.00, 0 open.


## Run 5 — 15-min check 12:09 Paris
- Box slept (tick age 834 s at wake); watchdog + watcher alive. mark: nothing (flat). Catch-up 11:45 bar: EURUSD c1.08674, GBPUSD c1.30274, EURJPY c175.243, GBPJPY c210.085 — no setups (12:00 bar not yet in catch-up feed).
- Quiet midday: JPY crosses still extended (GBPJPY RSI15 72 / 1h 79), CADJPY slipping under 15m EMA20 (113.098) — first sign of a pullback, watch for HL above 113.02 (EMA50). USDJPY 161.268 under 161.331. Gold 3778 (TV close vs bid/ask 3783.4 gap) NEUTRAL → skip. BTC 48567 / ETH 1448 / SOL 60.55 consolidating below spike highs (49319.7 / 1462.5 / 61.24), no confirmation bar.
- Action: none. Equity $100.00, 0 open.


## Run 5 — 15-min check 12:23 Paris
- Box slept (tick age 286 s at wake); watchdog alive. mark: nothing (flat). Catch-up 12:00 bar: all down bars — EURUSD c1.08628, GBPUSD c1.30201, EURJPY c175.183, GBPJPY c209.993 (pullback starting).
- Candidates: EURJPY long on pullback to 15m EMA20 175.135 (TREND ADX36, RSI15 59; swing low to beat 175.096/175.142; opposing 175.345 day H; min stop 10 bp ≈ 0.175) — no confirmation bar yet. GBPJPY long at EMA20 209.906 (ADX40, RSI15 63, opposing 210.114) — same, waiting for a completed rejection bar + HL. USDJPY 161.286 just under 161.331 lid-ish, no pullback.
- EURUSD/GBPUSD flipped 15m DN, ADX 13/21 → range/neutral, mid-range → nothing. Gold 3778.7 NEUTRAL ADX17 (sources now agree) → no edge. Crypto ranging under spike highs.
- Action: none. Equity $100.00, 0 open.


## Run 5 — 15-min check 12:31 Paris
- Watcher alive (pid 1339774, last tick ~40 s old); watchdog alive. mark: nothing (flat). Catch-up 12:15 bar: EURUSD c1.08618, GBPUSD c1.30197, EURJPY c175.201 (l175.160), GBPJPY c209.995 (doji l209.964), CADJPY c113.095.
- EURJPY long at 15m EMA20 175.145 (TREND ADX35, RSI15 62): 12:15 low 175.160 only ~1 bp above prior swing 175.142 (< 3 bp HL), lower wick 49% and no engulf → no R4/R18; opposing 175.345 day H ≈ 0.7R on a 10 bp stop → would be B+ at best. Skip, watch.
- GBPJPY (ADX39, RSI15 66, 1h RSI 79): 12:15 doji, no confirmation bar → skip. USDJPY 161.313 pressing 161.331 day H, 1h RSI 76 → no long into the high, no pullback.
- Crypto: BTC 12:15 o48515 h48688 l48421 c48655 — lower low (48421 < 48497), no engulf (close < 48672) → no long; 12h high 49319.7 above. ETH 12:15 low 1440.57 lower low, close 1448.32 < prev H 1450.44 → no. SOL 12:15 engulf close 60.85 above prev H 60.64 with HL 60.41 vs 60.36, but it is the break bar itself (1.3 ATR15) with no retest, and spike high 61.24 is only ~0.6R away → no entry; watch a retest of 60.64–60.70 holding with HL for a B+ long (stop < 60.24, opposing 61.24 minor).
- FX majors RANGE/NEUTRAL (EURUSD ADX13, GBPUSD 20) mid-range; gold 3778.7 NEUTRAL ADX17 → nothing.
- Action: none. Equity $100.00, 0 open, streak 0.

## Run 5 — 15-min check 12:47 Paris
- Box slept (tick age 837 s at wake); the watcher resumed by itself (tick age 7 s at 12:48), watchdog alive. mark: nothing (flat). Catch-up 12:30 bar: all up bars — EURUSD c1.08644, GBPUSD c1.30213, EURJPY c175.232, GBPJPY c210.029, CADJPY c113.132.
- EURJPY long: the pullback low stayed at 175.158–175.160, only ~1 bp above the 175.142 swing (< 3 bp HL), and the 12:30 bar is a plain up bar (no rejection wick, no engulf above 175.215) → still no R4/R18. 175.243 now; day H 175.345 is less than 1R away on a 10 bp stop → skip.
- GBPJPY 210.079 (RSI15 70, 1h 80) is just under the 210.114 day high, < 0.5R → skip. USDJPY 161.299 under 161.331. CADJPY 113.156 (1h RSI 74) under 113.209 → no.
- SOL: the 12:30 bar (h60.93 l60.77 c60.80, upper-wick rejection) did not retest 60.64–60.70. The 12:45 bar is still forming (l60.69) → nothing yet; watch for a completed bar that holds 60.64 as a HL. BTC 12:30 rejected 48754 (c48540) and ETH 12:30 c1444.12 → both drifting, no long setup; a short would run straight into the 48421 / 1440.6 lows (< 0.5R) → skip.
- FX majors and gold NEUTRAL/RANGE (EURUSD ADX12, gold ADX16) → nothing.
- Action: none. Equity $100.00, 0 open, streak 0.

## Run 5 — 15-min check 13:06 Paris
- Box slept (tick age 363 s at wake). The watchdog restarted the watcher at 13:06:24 (new pid 1352144, tick age 4 s at 13:07). mark: nothing (flat). Catch-up 12:45 bar = a broad JPY/GBP/EUR push: EURUSD c1.08708 (h1.08717, day H now 1.08732), GBPUSD c1.30343 (closed above the 1.30300 day high; new H 1.30360), EURJPY c175.324 (new H 175.348), GBPJPY c210.226 (new H 210.250), CADJPY c113.181.
- These are all break bars (R4c: no entry inside the bar that made the break). GBPUSD now has a completed 15m close beyond its day range (TREND forming, ADX23, 1h UP, RSI15 63). Watch for a retest of 1.30300 that holds as a HL, then a B+/A long (stop ≥ 10 bp ≈ 0.0013 → below ~1.3017; target ≥ 1.5R). EURJPY/GBPJPY: 1h RSI 78/79 and RSI15 69/70 at fresh highs → wait for a pullback to EMA20 (175.18 / 209.97) with a HL.
- Crypto weakening: SOL lost the 60.64 retest level (13:00 forming l60.56) → the long idea is cancelled. ETH 13:00 forming l1439.22 (under 1440.57); BTC 48510 range-bound → nothing on completed bars.
- USDJPY 161.264 under 161.331, gold NEUTRAL ADX15 → nothing.
- Action: none. Equity $100.00, 0 open, streak 0.

## Run 5 — 15-min check 13:15 Paris
- The watcher (pid 1352144) and watchdog are alive, tick age 3 s → no sleep. mark: nothing (flat). Catch-up 13:00 bar: EURUSD c1.08721, GBPUSD c1.30351 (inside bar holding above 1.30300), EURJPY c175.312 and GBPJPY c210.187 (small pullback bars off the new highs), CADJPY c113.136.
- SOL long candidate: the 13:00 bar (o60.71 h60.88 l60.56 c60.88) dipped under 60.64, then closed at its high above the prior 60.84 high = an engulf close. HL 60.56 vs the 60.41 swing. Checked with ledger size: stop 60.38 (under swing − 0.5 ATR15) = 107 bp incl. costs. Target 61.78 gives only 1.20R after costs (< 1.5R trend min), and opposing 61.24 (12h spike high, minor) is ≈ 0.5R. The 1h chart is a 59.9–61.24 range, so a ≥ 1.5R target means breaking the 12h high → skip. Watch for a completed 15m close above 61.24 + retest.
- GBPUSD: still no retest of 1.30300 (13:00 l1.30326, RSI15 62) → wait. EURJPY 175.277 / GBPJPY 210.142 are pulling back toward EMA20 (175.185 / 209.986) → watch for a HL rejection bar there. USDJPY 161.245, gold 3771.8 NEUTRAL ADX14 → nothing. BTC 13:00 c48644 (< 12:30 H 48754) and ETH c1444.24 → no confirmation.
- Action: none. Equity $100.00, 0 open, streak 0.

## Run 5 — 15-min check 13:35 Paris
- Box slept (tick age 439 s at wake). The watcher (pid 1352144) resumed by itself (tick age 9 s at 13:35:48), watchdog alive. mark: nothing (flat). Catch-up 13:15 bar: EURUSD c1.08723, GBPUSD c1.30368 (l1.30318 retest of 1.30300, closed at its high above the prior H 1.30360), EURJPY c175.322, GBPJPY c210.222, CADJPY c113.160.
- OPENED #1 GBPUSD long @ 1.30382 (mid 1.30372), stop 1.30240, tp1 1.30524, target 1.30650 (R:R 1.59 after costs; the first try with a 1.30630 target was REJECTED at 1.47R). Grade A trend: ADX15 25, 15m/1h/4h UP, RSI15 66. Break + retest of the day high 1.30300 held for 3 bars, swing 1.30168 → retest HL 1.30318. Opposing: none above the forming 1.30386 high on intraday data. Notional $8,048 at 100:1, margin $80.48, risk $10.00 (10% eq).
- Crypto is breaking out (BTC 13:30 forming 49056, ETH 1459, SOL 61.40 above the 61.24 12h high), but these are forming/break bars → no chase; watch for a completed close + retest. EURJPY 175.338 / GBPJPY 210.236 (1h RSI 77/81) are pinned at the highs → no.
- Equity $98.77 (uPnL −1.23 = spread), 1 open, streak 0. BoC 15:45 blackout for GBPUSD covers entries only.

## Run 5 — 15-min check 13:49 Paris
- Box slept (tick age 439 s at wake). The watcher (pid 1352144) and watchdog are alive. mark: nothing hit. Catch-up 13:30 bar: GBPUSD c1.30388 (h1.30388, no stop/target touched), EURUSD c1.08731, EURJPY c175.329, GBPJPY c210.237, CADJPY c113.144.
- #1 GBPUSD long @ 1.30382: now 1.30435 (+0.27R, uPnL +$2.65), stop 1.30240 unchanged, tp1 1.30524. RSI15 68, ADX 28, day H 1.30456 → thesis intact; no trail (< +2R).
- Crypto: the 13:30 bar was a climax breakout. BTC 48785→49542 (2.4 ATR15), ETH 1449→1469, SOL wick to 66.00 (suspect print; Kraken close 62.03). RSI15 75/73/76 = exhaustion + climax → no chase (R4c, R19). Wait for a pullback/retest of 49320 / 1462.5 / 61.24 with a HL.
- GBPJPY 1h RSI 83 and EURJPY 79 → no. Gold NEUTRAL ADX13, USDJPY under 161.331 → nothing. Free margin $22 is the binding constraint for a second trade anyway.
- Equity $102.65, 1 open, risk $10 (9.7%), streak 0.

## Run 5 — 15-min check 14:08 Paris
- Box slept (tick age 750 s at wake). The watchdog restarted the watcher at 13:49:41 (pid 1365669). mark: nothing hit. The GBPUSD day high is 1.30519 (TV) < tp1 1.30524 → no partial yet. Catch-up 13:45 bar: GBPUSD c1.30439, EURUSD c1.08755, EURJPY c175.366, GBPJPY c210.308, CADJPY c113.150.
- #1 GBPUSD long @ 1.30382: now 1.30479 (+0.54R, uPnL +$5.40), stop 1.30240, tp1 1.30524 → no change (trail only at +2R). Thesis intact (ADX 30, RSI15 71).
- No new entries. BTC 49830 / ETH 1479 / SOL 62.0 RSI15 82/78/79 → exhaustion; no pullback/retest yet. JPY crosses are overbought (GBPJPY 1h RSI 84). EURUSD (ADX20, RSI15 68) is breaking 1.0874 = an extended break bar, and it correlates with the open GBPUSD → no. Free margin is only $24.9.
- Equity $105.40, 1 open, risk $10 (9.5%), streak 0.

## Run 5 — 15-min check 14:18 Paris
- Box slept. The watchdog restarted the watcher at 14:17:38 (tick age 388 s; new pid 1371045), now fresh (3 s). mark: nothing hit. Catch-up 14:00 bar: GBPUSD c1.30477, no "!!" flag. Note: the TV day high now reads 1.30524 = exactly tp1, printed during the tick gap. Neither mark nor catchup (Yahoo/5m) shows it crossed → an exact touch, not a cross, so tp1 is not taken by hand (R20.5 is for crosses). It stays live at 1.30524.
- #1 GBPUSD long @ 1.30382: now 1.30451 (+0.37R, uPnL +$3.67), stop 1.30240 unchanged. Thesis intact (ADX 32, RSI15 68, holding above the 1.30439 bar close area).
- No new entries: crypto RSI15 81–82 (exhaustion, 14:00 bars topping wicks BTC 49866 / ETH 1480.95), JPY crosses 1h RSI 77–82, EURUSD extended and correlated with the open GBPUSD. Free margin $23.
- Equity $103.67, 1 open, risk $10 (9.6%), streak 0.

## Run 5 — 15-min check 14:36 Paris
- Box slept briefly (tick age 221 s at wake). The watcher (pid 1371045) and watchdog are alive. mark: nothing hit. Catch-up 14:15 bar: GBPUSD c1.30456 (h1.30480), EURUSD c1.08826, EURJPY c175.419, GBPJPY c210.288, CADJPY c113.220 → no "!!".
- #1 GBPUSD long @ 1.30382: now 1.30462 (+0.43R, uPnL +$4.29), stop 1.30240 unchanged, tp1 1.30524. It's consolidating 1.3043–1.3050 above EMA20 1.30334 → thesis intact.
- No new entries: crypto RSI15 82–84 (no pullback to EMA20 yet), JPY crosses 1h RSI 78–84, EURUSD correlated with the open GBPUSD, gold ADX11 NEUTRAL. Free margin $23.8. BoC blackout 15:40–15:55 ahead; US open 15:30.
- Equity $104.29, 1 open, risk $10 (9.6%), streak 0.

## Run 5 — 15-min check 14:53 Paris
- Box slept (tick age 219 s at wake). The watcher (pid 1371045) and watchdog are alive. mark: **PARTIAL #1 GBPUSD**: tp1 filled 14:45 @ 1.30514, 50% banked (+$4.07, +4.07% eq, +10.1% on margin). Stop on the rest → breakeven 1.30382. Catch-up 14:30 bar: GBPUSD c1.30472, EURUSD c1.08852, EURJPY c175.512, GBPJPY c210.375, CADJPY c113.257.
- #1 runner (notional $4,024, margin $40.24): now 1.30513 (+0.75R on the runner), stop 1.30382 (BE), target 1.30650. Trail only at +2R. GBPUSD day H 1.30552, RSI15 70, 1h RSI 75.
- No pyramid: needs a fresh confirmation + retest; the current bar is a break bar. No new entries: crypto RSI15 81–83, JPY crosses 1h RSI 79–86, EURUSD correlated. BoC blackout 15:40–15:55; US open 15:30.
- Equity $107.81 (realized +$4.07), 1 open, stop-risk ~$0.62, streak 0. $110 lock is $2.19 away.

## Run 5 — 15-min check 15:09 Paris
- The watchdog restarted the watcher at 15:08:48 (tick age 154 s; new pid 1384524), now fresh (10 s). mark: nothing. Catch-up 14:45 bar: GBPUSD c1.30539 (h1.30541), EURUSD c1.08879, EURJPY c175.566, GBPJPY c210.513, CADJPY c113.298 → no "!!".
- #1 GBPUSD runner (50%) @ 1.30382: now 1.30531 (+1.05R on price), stop at BE 1.30382, target 1.30650. No trail (< +2R). No pyramid: there's no fresh retest bar and price is pinned at the 1.30554 day H with 1h RSI 75.
- No new entries: crypto consolidating under the highs (BTC 49872 / ETH 1483 / SOL 62.63), RSI15 72–76, no completed pullback-retest to EMA20. JPY crosses 1h RSI 79–86. EURUSD correlated. BoC blackout 15:40–15:55; US cash open 15:30.
- Equity $108.36 (realized +$4.07), 1 open, stop-risk ~$0.6, streak 0. $1.64 from the $110 lock.

## Run 5 — 15-min check 15:15 Paris
- The watcher (pid 1384524) and watchdog are alive, tick age 3 s. mark: nothing. Catch-up 15:00 bar: GBPUSD c1.30519 (l1.30509), EURUSD c1.08795 (dipping), EURJPY c175.472, GBPJPY c210.476, CADJPY c113.298 → no "!!".
- #1 GBPUSD runner @ 1.30382: now 1.30519, stop BE 1.30382, target 1.30650 → unchanged. Still well above 15m EMA20 1.30385 → thesis intact.
- No new entries: crypto is in a tight range under the highs with RSI15 77–81 (no completed pullback); JPY crosses are overbought. BoC blackout 15:40–15:55 on USD pairs/gold.
- Equity $107.99 (realized +$4.07), 1 open, streak 0.
## Run 5 — 15-min check 15:32 Paris
- Watcher + watchdog alive, tick age 2 s. mark: nothing closed. Catch-up 15:15 bar: GBPUSD c1.30580 (h1.30580), EURUSD c1.08834, EURJPY c175.470, GBPJPY c210.524, CADJPY c113.334 → no "!!".
- #1 GBPUSD runner @ 1.30382: now 1.30571 (+1.33R on the original 142-pip... 14.2-pip risk), stop BE 1.30382, target 1.30650 → unchanged (trail only at +2R = 1.30666, beyond target). 15m ADX 37, well above EMA20 1.30410 → thesis intact.
- No new entries: BoC blackout 15:40–15:55 on USD pairs/gold/CADJPY; JPY crosses overbought (RSI15 67–78, 1h RSI 72–86), BTC/ETH RSI15 77/80 under the 4h highs 49872/1483 with no completed pullback; gold ADX15 13 (no trend), mid-range near day high 3789.5; EURUSD RSI 62 but no retest structure (extended 0.7 ATR1h above EMA20). Equity $109.58 — $0.42 from the lock; not adding risk without an A setup.
- Equity $109.58 (realized +$4.07, uPnL +$5.51), 1 open, streak 0.
## Run 5 — 15-min check 15:48 Paris
- Tick log was stale (age 301 s) although watch.py was alive; I restarted the watchdog + watcher (new watchdog pid in watchdog.pid); ticks were fresh again (age 20 s) by about 15:51. mark: nothing closed (re-run after the restart: nothing). Catch-up 15:30 bar: GBPUSD h1.30591 c1.30550 (< target 1.30650, > BE stop), EURUSD c1.08817, EURJPY c175.512, GBPJPY c210.553, CADJPY c113.384 → no "!!".
- #1 GBPUSD runner @ 1.30382: now 1.30541, stop BE 1.30382, target 1.30650 → unchanged (+2R trail level 1.30666 is beyond target). 15m ADX 38, above EMA20 1.30417 → thesis intact.
- No new entries: BoC blackout until 15:55 (USD pairs/gold/CADJPY). CADJPY dumped on BoC to 112.99 (15m DN, RSI 37) = first spike, no trade (R: never the first spike; wait for break + retest). BTC broke out above the 4h high 50279 → 50410 and ETH 1516 > 1512.6, but RSI15 84/89 = climax, no pullback/retest → skip (R4c/R19). Gold 3794 ADX15 15 = not trending, at the day high. JPY crosses: 1h RSI 69–84, no pullback.
- Equity $108.60 (realized +$4.07), 1 open, streak 0.
## Run 5 — 15-min check 16:02 Paris
- Tick age 382 s at wake (box slept; watchdog alive, last restart 15:49:57) → mark (ticks + 5m bars): nothing closed. Catch-up 15:45 bar: GBPUSD l1.30509 c1.30509 (> BE 1.30382, < tgt 1.30650), EURUSD c1.08744, EURJPY c175.392, GBPJPY c210.466, CADJPY c112.917 → no "!!".
- #1 GBPUSD runner @ 1.30382: now 1.30481, pulling back toward 15m EMA20 1.30418; stop BE 1.30382, target 1.30650 → unchanged. ADX15 36, 15m/1h still UP → thesis intact (invalidation = a 15m close back below the 1.30300 break level).
- No new entries: CADJPY post-BoC down leg (15m DN, RSI 35, ADX 36) but no completed retest/LH yet; 1h EMA20 112.996 just above, 4h still UP → watch for a retest of 113.00–113.15 failing as a LH. BTC 50461 / ETH 1524 at new highs, RSI15 85/90 = climax → skip. Gold 3795 ADX15 17, not trending. USDJPY 15m flipped DN, ADX 20 = neutral. JPY crosses: no completed pullback.
- Equity $106.82 (realized +$4.07), 1 open, streak 0.
## Run 5 — 15-min check 16:18 Paris — 🎯 TARGET HIT, LOCKED
- Watcher + watchdog alive (tick age 16 s; watchdog restart 16:11:06). Catch-up 16:00 bar: GBPUSD h1.30625 c1.30588.
- ledger.py mark: equity reached $110.35 ≥ $110 → LOCK. #1 GBPUSD long runner (50%) closed at 1.305855 at 16:18:44: +$6.28 (+6.28% of equity at open, +15.6% on margin). Trade total = partial +$4.07 (tp1 14:45 @ 1.30514) + runner +$6.28 = +$10.35.
- Book flat, state.json locked = true. No more trades in run 5. Final equity $110.35 (realized +$10.35, +10.35%), 1 trade, 0 losers.

## Run 5 — FINAL (00:01 Paris, Thu 10 Dec 2026)
- Final close-out: no positions open (book flat since the 16:18:44 LOCK) → nothing to close. ledger.py status: EQUITY $110.35 (cash $110.35, unrealized $+0.00), realized $+10.35, LOCKED (target $110 reached).
- watch.py (pid 1586596) and watchdog.sh (pid 1402237) stopped by hand at 00:01; no lev100 watcher processes remain.
- Result: $100.00 → $110.35 = +$10.35 (+10.35%). Goal +10% / $110: **HIT** (locked 16:18:44).
- Trades (ledger): #1 GBPUSD long A/trend, entry 1.30382 13:36:17, stop 1.30240, tp1 1.30524, target 1.30650. Partial 50% at 1.30514 14:45:00 +$4.07; runner closed by LOCK at 1.305855 16:18:44 +$6.28. Total +$10.35. 1 trade, 0 losers (ledger list: 2 closed rows, 2 winners).
- vs earlier runs: run 1 $86.81 (5 trades, 1 win), run 2 $74.19 (2, 0), run 3 $85.58 (2, 0), run 4 $100.00 (0 trades), run 5 $110.35 (1 trade, 1 win) — first run to hit the goal.
- Helped: R4 completed-bar break + retest entry; R9 tp1 at +1R + BE (runner risk-free from 14:45); R12 $110 lock (banked at the target instead of waiting for 1.30650); R19/R4c kept us out of climax crypto and overbought JPY crosses; v4 watchdog restarted the stale watcher 14 times.
- To change for run 6: 100:1 margin at 10% risk left ~$22 free margin = only one idea at a time; box sleeps still left tick gaps up to ~12 min (exact-touch tp1 ambiguity at 14:18); one trade is a small sample, so keep v4 unchanged except data/margin handling.
