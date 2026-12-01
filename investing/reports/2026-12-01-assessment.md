# Portfolio Assessment — 2026-12-01

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify
independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, top 50 kept) → `scaffold.py --all-leads`
(26 new DRAFT cards; existing cards left unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py` — all
live. Yahoo was rate-limited (HTTP 429 on the crumb fetch) but every script
returned data. No `transactions.csv` on disk, so `journal.py` and the
discipline guard stay dormant.

**Since the last report (2026-08-19, ~3.5 months ago):** no trades recorded.
The book fell from **$1,105.51 to $766.77 (−30.6%)**. Both positions swung
from gains to losses.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically, not advice.

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Price **$14.34**, **−7.1%**
vs. the $15.43 cost (was +33.1% last run).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — no thesis, target, or reward:risk on file |
| Shariah (recorded) | **REVIEW — broker_app compliant, screened 2026-07-07, now STALE (>100d)** |
| Shariah (mechanical pre-check) | **FAIL, 2nd run in a row** — industry `Capital Markets`; core business fails the screen |
| DCF | −$6.53 intrinsic vs. $14.34 → not meaningful (the DCF model doesn't fit an ETH-treasury company) |
| Chandelier trailing stop | $17.91 — price is **~20% below it** (core positions are exempt from TRAIL_STOP) |
| 6m momentum (skip last month) | +12.3% |
| Vol throttle | ATR 10.4% — "size down per vol throttle" |
| Would buy today? | recommend.py says yes, but it only reads the recorded Shariah field and doesn't see the stale screen or the pre-check fail |

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −23% vs. cost; VALUATION_RICH also
fired → HOLD, don't add). Price **$89.02**, **−22.6%** vs. the $114.97 cost (was
+11.8% last run).

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — `conviction`, `variant_view`, `initial_stop`, `target_price`, `invalidation`, and `pre_mortem` are still null |
| Shariah | **REVIEW — recorded compliant, screened 2026-06-09, now STALE (>100d)**. The ratio pre-check is clean (debt 2.6%, liquid 6.8%) |
| DCF | $119.65 intrinsic vs. $89.02 → +34.4% (assumes 18% 5-year growth, 3% terminal, 10% discount) |
| Chandelier trailing stop | $98.71 — price is **~10% below it** (core is exempt from TRAIL_STOP) |
| 6m momentum | −17.6%; price at **5% of its 52-week range** ($81.24–$239.62) |
| Next earnings | **2027-01-27** (57 days out — inside the 60-day catalyst horizon) |
| Would buy today? | No (recommend.py) |

- Portfolio note: only 2 holdings, so concentration rules stay muted until there are 4 or more names. NOW is 81.3% of the book.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $14.34 | 10 | $15.43 | $143.35 | −7.1% | 18.7% |
| NOW | $89.02 | 7 | $114.97 | $623.42 | −22.6% | 81.3% |

**Total value: $766.77** | Cost: $959.09 | **Total return ≈ −20.1% (−$192.32 unrealised)**

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale (>1 quarter)**, so the
   COMPLIANCE_SCREEN rule fires: REVIEW before any add, on both names.
   `verdict.py` still printed HOLD for BMNR. It doesn't escalate on staleness, so
   this flag comes from `shariah.py`/`recommend.py`, not from the verdict line.
2. **[Mandate] BMNR business-activity pre-check FAILS again**
   (`Capital Markets`). This was flagged on 2026-08-19 and hasn't been resolved;
   the recorded status still says `compliant`. BMNR still describes itself as an
   ETH treasury: 6.09M ETH (~5% of supply), 5.23M ETH staked, $10.9B in
   crypto, cash, and securities, and a dividend with a Dec 8 record date.
   ([The Block](https://www.theblock.co/news/business/2026-11-30-bitmine-adds-7640-eth-tom-lee-warns-ai-threats-speed-blockchain-shift-448095) ·
   [Benzinga](https://www.benzinga.com/crypto/cryptocurrency/26/11/63708433/tom-lee-lauds-unmatched-streak-as-bitmine-buys-another-7640-eth))
   Gate 1 is absolute: if a Zoya/Musaffa business screen confirms the fail,
   COMPLIANCE_GATE → SELL, whatever the P/L. Re-screen it on the
   business-activity question specifically.
3. **[Drawdown / NOW] DRAWDOWN_REVIEW fired (−23%).** NOW fell ~30–38% in a
   month after its fiscal Q3 report (cRPO guidance concerns), then fell further
   in a broad software/SaaS sell-off driven by fears that AI will displace it.
   The market cap is now below $100B.
   ([24/7 Wall St.](https://247wallst.com/investing/2026/11/10/servicenow-just-dropped-30-in-a-month-stay-the-course-or-just-stay-away/) ·
   [24/7 Wall St.](https://247wallst.com/investing/2026/11/28/servicenows-market-cap-just-fell-below-100-billion/) ·
   [Benzinga](https://www.benzinga.com/trading-ideas/movers/26/11/63358717/servicenow-stock-drops-7-as-software-sell-off-deepens) ·
   [Kalkine](https://kalkine.com/news/technology/why-servicenow-nysenow-fell-on-the-sp-500-as-software-stocks-retreated-after-anthropics-comments))
   The holding file's own "what would change my mind" is *subscription growth
   decelerating meaningfully below ~21–22% or a guidance cut*. Check the Q3
   cRPO guide against that line. The file has no `invalidation` set, so nothing
   mechanical can do this check for you.
4. **[Both prices below their chandelier stops]** BMNR is ~20% below and NOW
   ~10% below. Neither triggers a SELL because both are `trade_type: core`, but
   if either were a swing position, TRAIL_STOP would have fired.
5. **[PM record gaps]** BMNR's file has no thesis at all. NOW's file has only
   `thesis_one_liner`. Without `initial_stop` and `invalidation`, the engine
   can't tell "the thesis broke" apart from "the price fell."

## Per-holding read

### BMNR — Bitmine Immersion Technologies
**Case to keep:** It keeps accumulating ETH every week (+7,640 ETH last week)
and has a large staking base and buyback/dividend support. The position is
small (18.7%) and only −7.1% vs. cost. 6m momentum is still positive (+12.3%).
**Case to trim or exit:** It's down ~33% in a month and ~50% YTD per coverage.
ATR is ~10%, so the vol throttle says size down. The Shariah business pre-check
fails for a second run on top of a stale recorded screen. The holding file has
no thesis, stop, or invalidation to judge it against.
([GuruFocus](https://www.gurufocus.com/news/9231003/bitmine-immersion-technologies-inc-bmnr-stock-down-30-but-still-overvalued-gf-score-49100))
Settle the compliance question first. That's your call, not the tool's.

### NOW — ServiceNow
**Case to keep:** The DCF shows +34% to intrinsic on the recorded assumptions.
The price sits near the 52-week low, and the Nov 17 drop was sector-wide (25 of
28 systems-software peers fell) with no company-specific filing. Earnings on
2027-01-27 give a dated catalyst within the horizon. The ratio screen is clean.
([GuruFocus](https://www.gurufocus.com/news/9205950/servicenow-now-shares-drop-65-amid-market-selloff-trading-well-below-gf-value) ·
[Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18))
**Case to trim:** The post-Q3 cRPO guidance worries touch the holding file's own
"change my mind" condition. AI-displacement fear is a narrative risk to the
core thesis, not just a valuation risk. Momentum is −17.6%. The position is
81% of the book, and holding through the Jan 27 print means gap risk with no
gap plan on file.
([Kalkine](https://kalkine.com/news/technology/servicenow-nysenow-stock-dips-as-enterprise-software-pullback-revives-ai-displacement-fear) ·
[Finexus](https://api.finexus.net/api/news/earnings/130388/html))

## Suggested actions (from YOUR rules, rules.md)

- **Rule DRAWDOWN_REVIEW fired -> NOW**: REVIEW. Re-underwrite: "would I buy this here today?"
- **Rule VALUATION_RICH fired -> NOW**: HOLD, do not add (recorded P/E ~119).
- **Rule COMPLIANCE_SCREEN fired -> BMNR, NOW**: screens are more than a quarter old. REVIEW (re-screen) before any add.
- **COMPLIANCE_GATE**: not mechanically fired (the recorded status is still
  `compliant`). It **would fire -> SELL on BMNR** if a re-screen confirms the
  business-activity fail.
- **TRAIL_STOP**: does not apply (both positions are core).
- **VOL_THROTTLE -> BMNR**: ATR 10.4%, size down.

*If you execute anything, run `/apply-trade` so holdings and the ledger update.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| BMNR | −$6.53 | $14.34 | n/m (model doesn't fit ETH treasury) | growth 5% (default), terminal 2.5%, discount 10% |
| NOW | $119.65 | $89.02 | +34.4% | growth 18%, terminal 3%, discount 10% |

NOW's upside depends on 18% growth holding for 5 years. If cRPO growth keeps
decelerating, the number shrinks quickly.

## New ideas

`watchlist.md` is still empty, so step 4 had nothing to research.
`recommend.py` returned **0 ideas / 0 BUY-CANDIDATEs**. That's expected: all
89 cards in `setups/` are `status: draft` and Shariah UNVERIFIED.

## Draft & planned setups — 50 leads, 26 new DRAFT cards

14 of the 50 leads clear to LEAD tier. The other 36 are capped at RESEARCH by
the asymmetry or catalyst-horizon gate. Every level below is a **formula
output**. Each one is `RESEARCH — DRAFT awaiting your review (set status:
planned to approve)`: edit what you disagree with, screen the name in
Zoya/Musaffa, then flip it to `planned`. None of these are buys.

| Ticker | Card | Entry / Target / Stop (draft) | R:R | Catalyst |
|---|---|---|---|---|
| CRDO | existing | 121.55 / 271.97 / 114.50 | 20.0 | earnings 2026-12-01 (today) |
| AVGO | existing | 342.84 / 493.29 / 305.54 | 4.0 | earnings 2026-12-09 |
| CIEN | existing | 294.40 / 565.96 / 251.25 | 6.3 | earnings 2026-12-10 |
| JBL | **new** | 255.08 / 404.51 / 237.57 | 8.5 | earnings 2026-12-16 |
| MU | existing | 718.08 / 1255.39 / 697.79 | 15.4 | earnings 2026-12-17 |
| PENG | **new** | 44.52 / 89.95 / 39.02 | 8.2 | earnings 2027-01-05 |
| SNX | existing | 235.00 / 298.22 / 214.05 | 3.0 | earnings 2027-01-07 |
| NUE | **new** | 264.93 / 287.65 / 258.17 | 3.4 | earnings 2027-01-25 |
| STX | existing | 576.76 / 1090.71 / 524.30 | 9.8 | earnings 2027-01-26 |
| CLS | existing | 230.26 / 462.92 / 205.76 | 9.5 | earnings 2027-01-27 |
| LRCX | existing | 203.33 / 381.49 / 191.03 | 14.5 | earnings 2027-01-27 |
| TER | existing | 244.82 / 468.52 / 216.87 | 8.0 | earnings 2027-01-27 |
| WDC | existing | 327.55 / 610.69 / 293.05 | 8.2 | earnings 2027-01-28 |
| KLAC | **new** | 149.67 / 259.83 / 131.03 | 5.9 | earnings 2027-01-28 |

Caveats:
- R:R figures of 8–20:1 come from formula-driven targets, often near 52-week
  highs. Treat them as upper bounds, not expectations.
- Every catalyst above is an earnings print. A stop won't execute through a
  gap, so a card held through the print needs an `earnings_plan`.
- CRDO reports today, so its draft levels are stale after the print.

New DRAFT cards this run: ALL, ALNY, AMAT, APA, BF-B, COHR, DIOD, EVR, FN, FRO,
JBL, KEYS, KLAC, NTAP, NUE, PENG, PR, RDDT, SANM, SMTC, TRV, TS, TSEM, TXN,
UI, VIAV. **BF-B** (spirits maker) is a near-certain business-activity
knockout. AVOID it regardless of the draft numbers. Insurers (ALL, TRV) and
EVR (investment bank) are also likely business-screen fails. PLTR's open
government/defense question carries over unchanged.

## Follow-ups (prioritized)

1. Re-screen **BMNR** in Zoya/Musaffa on the business-activity question. If it
   fails, COMPLIANCE_GATE → SELL. Update `shariah.screened` either way.
2. Re-screen **NOW** (stale since 2026-06-09) and record the new date.
3. Re-underwrite **NOW** (DRAWDOWN_REVIEW): compare the Q3 cRPO guide to your
   "change my mind" line. Fill in `initial_stop`, `invalidation`, and
   `pre_mortem`, and decide whether to hold through the 2027-01-27 print.
4. Write a thesis, stop, and invalidation in `holdings/bmnr.md`, or decide it
   doesn't deserve one.
5. Optional: review the 14 LEAD-tier drafts. Nothing reaches BUY-CANDIDATE until you flip a card to `planned` and screen it compliant.

---
Not financial advice. Institutional process improves decision quality; it
doesn't guarantee returns. Verify all Shariah status in Zoya/Musaffa.
