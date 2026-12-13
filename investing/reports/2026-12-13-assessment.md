# Portfolio Assessment — 2026-12-13

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 169-name raw pool; 79 dropped on the Shariah
ratio flag, 3 on the liquidity floor; top 50 kept) → `scaffold.py --all-leads`
(29 new DRAFT setup cards; 21 existing cards left unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py`. All of
them ran on live data with no gaps. There is still no `transactions.csv`, so
the discipline guard stays dormant.

**Since the last report (2026-08-19):** there are no recorded trades. Both
holdings went from gains to drawdowns. The book is worth **$641.95**, down
from $1,105.51. That is −33% vs. the $959.09 cost.

## Verdicts (lead with this)

These are YOUR rules in `rules.md` resolving mechanically. They are not
advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −27% vs cost). Live
**$11.31** vs. $15.43 cost.

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW: there is no stated thesis or reward:risk, so it cannot self-assess |
| Shariah (recorded) | **REVIEW**: broker_app compliant, screened 2026-07-07, now **stale** (>100d) |
| Shariah (ratio pre-check) | **FAIL**: industry `Capital Markets`, so the core business fails the screen (2nd run in a row) |
| DCF | −$6.53 vs $11.31. Not meaningful, because the cash-flow model does not fit an ETH-treasury business |
| Trailing stop (chandelier) | $15.87. **The price is ~29% BELOW it.** It does not fire because `trade_type: core` |
| 20-day EMA | $13.97. Price is below it |
| 6m momentum (skip last month) | +19.4% (the window still contains the Aug–Sep run-up) |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | A Zoya/Musaffa re-screen, a `thesis_broken` flag, or setting an `initial_stop` |

**NOW -> REVIEW** (RULES: DRAWDOWN_REVIEW −34% vs cost; VALUATION_RICH on
the *recorded* P/E ~119). Live **$75.55** vs. $114.97 cost.

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW: no variant view, target or stop is recorded |
| Shariah (recorded) | **REVIEW**: broker_app compliant, screened 2026-06-09, now **stale** (>100d) |
| Shariah (ratio pre-check) | PASS: debt 3.1%, liquid 8% |
| DCF | $119.65 vs $75.55 → +58.4% (assumes 18% 5-yr growth, which is exactly what the market now doubts) |
| Trailing stop (chandelier) | $90.77. **The price is ~17% BELOW it.** It does not fire because `trade_type: core` |
| 20-day EMA | $90.57. Price is below it |
| 52-week range (live) | $75.55 – $173.01. **It closed at a fresh 52-week low today** |
| 6m momentum (skip last month) | +0.6% |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | `thesis_broken`, a stop/invalidation you set, or the re-screen |

- Portfolio note: only 2 holdings, so concentration rules stay muted (NOW is 82.4% of the book).
- Vol throttle: **BMNR ATR 10.55%**. Size down per the vol throttle.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $11.31 | 10 | $15.43 | $113.10 | −26.7% | 17.6% |
| NOW | $75.55 | 7 | $114.97 | $528.85 | −34.3% | 82.4% |

**Total value: $641.95** | Cost: $959.09 | **Unrealised: −$317.14 (−33.1%)**

Month-end closes (Yahoo), to show the path:

| | Jun | Jul | Aug | Sep | Oct | Nov | Dec-13 |
|---|---|---|---|---|---|---|---|
| NOW | 99.28 | 111.23 | 147.99 | 134.01 | 105.12 | 90.68 | 75.55 |
| BMNR | 13.30 | 17.27 | 25.30 | 26.41 | 20.16 | 13.45 | 11.31 |
| ETH-USD | 1,570 | 1,860 | 2,467 | 2,684 | 2,253 | 1,663 | 1,469 |

Both positions peaked in Aug–Sep and have fallen steadily since. No rule in
the current setup could have locked in that gain, because neither file has
an `initial_stop` or `target_price` and both are tagged `core`.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are now stale (>100 days).** BMNR also
   fails the business-activity pre-check for the second run in a row. It is
   an ETH-treasury vehicle whose revenue is mostly staking yield. Gate 1
   treats a confirmed fail as an absolute SELL. COMPLIANCE_GATE still reads
   only the recorded `compliant` field, so it will not fire on its own until
   you update that field.
2. **[Risk process] Both positions are below their chandelier trailing
   stops and their 20-day EMAs.** Under `trade_type: swing` or `momentum`,
   TRAIL_STOP/EMA_BREAK would already have fired SELL on both. As `core`
   holdings, only DRAWDOWN_REVIEW fires. That is a policy choice for you
   either way: keep them as core and write down why, or retag them and let
   the trail rules apply.
3. **[Missing exits] Neither holding has an `initial_stop`, `target_price`,
   `invalidation` or `pre_mortem`.** NOW's catalyst field still points at
   "Q2 FY2026 earnings" with `date: null`, which is long past. `last_review`
   is 2026-06-15, past the 90-day `review_cadence_days`.
4. **[Stale recorded data / NOW]** The holding file's `pe: 119.02`,
   `week52_low: 81.24` and `week52_high: 239.62` are from June. The 239.62
   high is pre-split-era data. Because of this, signals.py printed "−4% of
   52w range", and VALUATION_RICH is firing on a stale P/E. Refresh these
   fields.
5. **[Concentration]** NOW is 82.4% of the book. With 2 names the
   concentration rule is muted by design, but the drawdown is almost
   entirely one name.

## Per-holding read

### NOW — ServiceNow
**What happened:** the sell-off is sector-wide. "AI disrupts SaaS" fears hit
software multiples through Oct–Dec. Reports in early December put NOW down
~41% YTD and ~48% from its ~$175 52-week high. A three-session slide into
Dec 2 left it at $90.04, and it has kept falling to $75.55 since. Causes
cited include slower subscriber growth, delayed government contracts, and
analysts arguing that generative-AI disruption risk caps the multiple.
[Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/) ·
[Journal ARTA](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/) ·
[Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18)

**Case to keep:** the ratio screen is clean. The recorded thesis (enterprise
workflow subscriptions plus AI agents) is a long-horizon story, and the DCF
on the file's own assumptions shows value above price. Analysts in the
coverage still see a possible rebound.

**Case to cut or trim:** the file's own "what would change my mind" is
"subscription growth decelerating meaningfully … or a guidance cut tied to
AI-agent traction". Reported slower subscriber growth points toward that
condition, but this run did not verify it against the filed numbers. The
price is below every technical level the system computes, and it is 82% of
the book. The next print (~late Jan 2027) is the binary event, and no gap
plan is written for it.

### BMNR — Bitmine Immersion
**What happened:** BMNR has tracked ETH down. ETH went from ~$2.7k at the
end of September to ~$1.47k. Holdings kept growing to ~6.09M ETH as of Nov
29 (weekly buys continue). Aggregators show the stock trading **below** the
value of its holdings (DeFiLlama realized mNAV ~0.83; The Block shows a
lower figure, and the two do not reconcile).
[DeFiLlama](https://defillama.com/digital-asset-treasury/BMNR) ·
[The Block](https://www.theblock.co/treasuries/BMNR) ·
[Motley Fool (Jul)](https://www.fool.com/investing/2026/07/27/why-bitmine-stock-bmnr-is-up-today/)

**Case to keep:** the discount to NAV, the continuing buyback, and staking
income. This is effectively a leveraged-to-ETH bet at a discount.

**Case to cut:** the unresolved Shariah business-activity question now comes
with a stale recorded screen. ATR is >10%/day. The holding file still has no
thesis at all ("NEW position — screen compliance … before adding more").
**The compliance question comes before any price argument.**

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> BMNR, NOW**: your pre-set action is to revisit
  whether each thesis still holds.
- **VALUATION_RICH fired -> NOW**: hold, do not add. Note that this fired on
  the stale recorded P/E.
- **Shariah staleness (>100d) -> BMNR, NOW**: re-screen per your mandate.
- **VOL_THROTTLE -> BMNR** (ATR 10.55% ≥ 6%): size down.
- **TRAIL_STOP / EMA_BREAK**: these do **not** fire because both positions
  are `core`. Both prices sit below the computed levels.
- **COMPLIANCE_GATE**: does **not** fire because it reads only the recorded
  `compliant` field. See Action Flag #1.

*If you execute anything, run `/apply-trade` so the holdings files and
ledger update.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| BMNR | −$6.53 | $11.31 | n/m | default 5% growth / 2.5% terminal / 10% discount. The model does not fit a crypto treasury |
| NOW | $119.65 | $75.55 | +58.4% | 18% 5-yr growth / 3% terminal / 10% discount. Sensitive to exactly the growth doubt driving the sell-off |

## New ideas (watchlist.md)

`watchlist.md` is still empty, and `recommend.py` returned **0 ideas and 0
BUY-CANDIDATEs**. None of the 50 setup cards has been flipped to
`status: planned`.

## Draft setups — 50 leads, 29 fresh DRAFT cards

`leads.md` has been rewritten: **26 LEAD, 24 RESEARCH**. Every card is
`draft` and Shariah UNVERIFIED by construction. They are formula outputs to
review and edit, never buys. A card is approved only when you edit what you
disagree with and set `status: planned`.

Each LEAD below passes the mechanical gates: R:R ≥ floor and a dated
catalyst ≤ 60 days out. EDGE has not been supplied for any of them.

| Ticker | Entry | Stop | Target | R:R | Catalyst | Days |
|---|---|---|---|---|---|---|
| JBL | 233.01 | 229.19 | 358.63 | 20.0* | 2026-12-16 | 3 |
| MU | 756.75 | 630.01 | 1254.98 | 3.9 | 2026-12-17 | 4 |
| SNX | 219.36 | 214.02 | 298.04 | 14.5 | 2027-01-07 | 25 |
| BKR | 46.39 | 45.25 | 62.00 | 13.7 | 2027-01-25 | 43 |
| NUE | 251.41 | 248.20 | 287.65 | 8.3 | 2027-01-25 | 43 |
| TXN | 275.85 | 270.85 | 330.76 | 7.1 | 2027-01-26 | 44 |
| STX | 509.54 | 478.37 | 961.63 | 14.5 | 2027-01-26 | 44 |
| TER | 225.77 | 214.28 | 421.66 | 17.0 | 2027-01-27 | 45 |
| APH | 74.54 | 72.95 | 89.92 | 7.7 | 2027-01-27 | 45 |
| KLAC | 142.10 | 134.12 | 241.96 | 12.5 | 2027-01-28 | 46 |
| WDC | 303.89 | 270.43 | 551.18 | 7.4 | 2027-01-28 | 46 |
| FN | 332.90 | 294.28 | 616.73 | 7.3 | 2027-02-01 | 50 |
| SANM | 159.02 | 139.72 | 270.81 | 5.8 | 2027-02-01 | 50 |
| SIMO | 149.35 | 147.51 | 287.66 | 20.0* | 2027-02-02 | 51 |
| LLY | 1374.86 | 1364.55 | 1475.17 | 5.4 | 2027-02-03 | 52 |
| VIAV | 31.38 | 26.82 | 56.95 | 5.6 | 2027-02-03 | 52 |
| COHR | 255.83 | 202.64 | 440.33 | 3.5 | 2027-02-03 | 52 |
| RDDT | 94.78 | 91.32 | 144.99 | 14.5 | 2027-02-04 | 53 |
| UI | 729.36 | 660.04 | 1069.62 | 4.9 | 2027-02-05 | 54 |
| ALAB | 187.07 | 173.59 | 408.61 | 16.4 | 2027-02-09 | 58 |
| DIOD | 77.87 | 76.27 | 126.00 | 15.7 | 2027-02-09 | 58 |
| TSEM | 128.85 | 127.11 | 251.76 | 20.0* | 2027-02-10 | 59 |
| AEM | 173.80 | 168.06 | 250.44 | 13.4 | 2027-02-11 | 60 |
| DDOG | 165.35 | 163.36 | 283.47 | 20.0* | 2027-02-11 | 60 |
| ALNY | 170.96 | 160.26 | 250.18 | 7.4 | 2027-02-11 | 60 |
| EXPE | 256.17 | 239.05 | 340.65 | 4.9 | 2027-02-11 | 60 |

\* A 20.0 R:R is the capped value. It comes from a stop placed very tight to
entry, which means a high chance of being stopped out by noise. Treat it as
a formula artifact, not real asymmetry.

**Caveats worth knowing before reviewing:**
- **JBL (3 days) and MU (4 days)** report before you could realistically
  review a card. Any entry would hold through the print, so the
  `earnings_plan` and 25% gap-sized position apply.
- **Five discovery rows have stop > entry** (NET, VLO, PSX, AAPL, MSFT).
  R:R shows as n/a, and they are capped at RESEARCH. This is a scaffold
  formula quirk; ignore those levels.
- **Mining/royalty cluster** (AEM, AGI, KGC) and **PLTR** (gov/defense)
  still carry the open business-activity questions from earlier runs.
- The full RESEARCH list is in `leads.md`.

## Follow-ups (priority order)

1. **Re-screen BMNR and NOW in Zoya/Musaffa.** Both are stale, and BMNR has
   failed the business pre-check twice. Update the `shariah` block in each
   holding file.
2. **Decide the exit policy for both drawdowns.** Either set
   `initial_stop` / `invalidation` / `pre_mortem` (and refresh `catalyst`
   and `last_review`), or retag `trade_type` so the trailing-stop rules
   apply. Right now there is no pre-committed exit at all.
3. **Refresh NOW's stale recorded fields** (`pe`, `week52_low/high`,
   `catalyst.date` → the ~late-Jan 2027 print).
4. **Write a BMNR thesis**, or record why it is held, so the next run has
   something to test.
5. Start the ledger (`/apply-trade` → `transactions.csv`) so the discipline
   guard can work.
6. 29 new DRAFT cards are waiting (50 total). Review them at your own pace.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical ratio/business-activity pre-check, neither a
fatwa — verify independently in Zoya/Musaffa before acting.

Sources:
- [ServiceNow Shares Drop 48.2% From Their 52-Week High — Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/)
- [ServiceNow shares close at $90.04 as three-session decline continues — Journal ARTA](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)
- [What Is Driving ServiceNow Stock? — Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18)
- [BMNR digital-asset treasury — DeFiLlama](https://defillama.com/digital-asset-treasury/BMNR)
- [BMNR treasury — The Block](https://www.theblock.co/treasuries/BMNR)
- [Why Bitmine Stock Popped Today — Motley Fool](https://www.fool.com/investing/2026/07/27/why-bitmine-stock-bmnr-is-up-today/)
