# Portfolio Assessment — 2026-12-08

Not financial advice. This is decision support only, and every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, and neither is a fatwa. Verify
independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, top 50 leads kept) → `scaffold.py --all-leads`
(**30 new DRAFT setup cards**; existing cards unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py`, all live.
Yahoo rate-limited some requests (HTTP 401/429 on crumb/quote-summary calls), but
every script returned data. There is still no `transactions.csv`, so the
discipline guard stays dormant.

**Since the last report (2026-08-19):** there are no recorded trades. The holdings
files are unchanged. Both positions have fallen roughly 27% below cost, and both
Shariah screens are now more than 100 days old.

## Verdicts (lead with this)

These are **your rules resolving**, not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW, down -27.9% vs. cost > 20%). Price
**$11.13** vs. $15.43 cost.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no stated thesis or reward:risk in the holding file |
| Shariah (recorded) | **REVIEW** — broker_app compliant, screened 2026-07-07, **now stale (>100d)** |
| Shariah (mechanical pre-check) | **FAIL** — industry `Capital Markets`; core business fails screen (2nd consecutive run) |
| DCF | -$6.53 intrinsic (meaningless for an ETH-treasury company; data gap, not a valuation) |
| Trailing stop (chandelier) | $15.75 — price is **~29% below it** (core: TRAIL_STOP exempt) |
| 6m momentum (skip last month) | +15.8% |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | Shariah re-screen result; a written thesis/invalidation; thesis_broken flag |

**NOW -> REVIEW** (RULES: DRAWDOWN_REVIEW, down -26.7% vs. cost; VALUATION_RICH
still active on recorded P/E ~119). Price **$84.26** vs. $114.97 cost.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no reward:risk / variant view / stop / target recorded |
| Shariah (recorded) | **REVIEW** — broker_app compliant, screened 2026-06-09, **now stale (>100d)**. Ratio pre-check clean (debt 2.7%, liquid 7.2%) |
| DCF | $119.65 intrinsic vs $84.26 → +42.0% (18% growth / 10% discount / 3% terminal, your overrides) |
| Trailing stop (chandelier) | $91.69 — price is **~8% below it** (core: TRAIL_STOP exempt) |
| 6m momentum | -4.7% |
| Near 52w range | 2% of range ($81.24–$239.62 recorded); near the low |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | Q4 FY26 print (late Jan 2027); thesis_broken; re-screen |

- Portfolio note: only 2 holdings, so concentration rules are muted until there are at least 4 names.
- **Vol throttle:** `BMNR ATR 11.1% — size down per vol throttle`.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $11.13 | 10 | $15.43 | $111.30 | -27.9% | 15.9% |
| NOW | $84.26 | 7 | $114.97 | $589.78 | -26.7% | 84.1% |

**Total value: $701.08** | Cost: $959.09 | **Total return: -26.9%** (-$258.01 unrealised).
That compares with $1,105.51 (+15.3%) at the 2026-08-19 report.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale (>1 quarter).** COMPLIANCE_SCREEN
   fires for both: REVIEW before any add. Re-screen both in Zoya/Musaffa.
2. **[Mandate] BMNR business-activity pre-check FAILS for a second run** (`Capital
   Markets`). It is still unresolved since 08-19. A confirmed fail would be a hard
   SELL under Gate 1, regardless of P/L. The re-screen in #1 settles this.
3. **[Drawdown] NOW -26.7% and BMNR -27.9% vs. cost**. DRAWDOWN_REVIEW fired on both,
   so re-underwrite the thesis.
4. **[Technical] Both prices sit below their chandelier trailing stops.** NOW $84.26
   vs. $91.69; BMNR $11.13 vs. $15.75. TRAIL_STOP does **not** fire because both are
   tagged `trade_type: core`. If either were swing/momentum, this would be a SELL.
5. **[Valuation / NOW]** The recorded P/E ~119 is stale (`last_price: 106.40` in the
   file). VALUATION_RICH is reading an old figure. Refresh `pe`/`last_price`.

## Per-holding read

### NOW — ServiceNow
**What happened:** The stock has fallen through the autumn on AI-disruption fears
across SaaS. Coverage puts it ~48% below its 52-week high, with a -17.5% month into
2 Dec (close $90.04), and today's price is lower still. Commentary also cites slower
subscriber growth and delayed government contracts.
[Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/) ·
[Journal Arta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/) ·
[Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18)

**Case to keep:** The reported fundamentals have not broken. Q3 2026 subscription
revenue rose +21% YoY to $3.99B, and the 2026 subscription outlook was raised
[Finimize](https://finimize.com/content/now-asset-snapshot). That is in line with your
written "what would change my mind" bar (growth decelerating meaningfully below
~21–22%), which has not been hit. The DCF using your own assumptions shows +42%.

**Case to trim/exit:** The price is below the mechanical trailing stop and near its
52-week low. The selloff is a sector-narrative de-rating that fundamentals may not
quickly reverse. The position is 84% of the book. No stop, target or invalidation
level was ever recorded, so there is no pre-committed exit to lean on. Next hard
catalyst: Q4 FY26 earnings, expected **late January 2027** (date not yet confirmed).

### BMNR — Bitmine Immersion Technologies
**What happened:** I could not find December-2026-dated coverage, and that is a
research gap. Older items say the shares were down ~56% YTD at one point, the company
slowed ETH buying to fund buybacks, and it issued 9.5% Series A perpetual preferred
stock. The price tracks ETH closely.
[Simply Wall St](https://www.simplywall.st/stocks/us/software/nyse-bmnr/bitmine-immersion-technologies) ·
[Stocktwits](https://stocktwits.com/symbol/BMNR/news) ·
[Nasdaq](https://www.nasdaq.com/articles/why-bitmine-immersion-technologies-stock-soaring-today)

**Case to keep:** 6m momentum is positive (+15.8%). Buybacks continue, and the
ETH-treasury thesis is unchanged if you still hold that view.

**Case to exit/trim:** The open Shariah business-activity question is the main one.
Fixed-dividend preferred financing adds to that concern. The holding file still has no
thesis, stop, target, invalidation or pre-mortem, five months after entry. The
price is ~29% below the chandelier stop, and ATR of 11% means very high volatility.

## Suggested actions (from YOUR rules, rules.md)

- **Rule COMPLIANCE_SCREEN fired -> BMNR, NOW**: REVIEW before any add (screens >1 quarter old).
- **Rule DRAWDOWN_REVIEW fired -> BMNR (-27.9%), NOW (-26.7%)**: revisit whether the thesis holds.
- **Rule VALUATION_RICH fired -> NOW**: hold, do not add (on stale P/E data).
- **VOL_THROTTLE -> BMNR**: size down (ATR 11.1%).
- **COMPLIANCE_GATE does NOT fire** for BMNR, because it reads only the recorded field.
  The pre-check fail needs your manual re-screen.
- **TRAIL_STOP would fire on both** if not for the `core` exemption.

*If you execute anything from this report, run `/apply-trade` so the holdings files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| BMNR | -$6.53 | $11.13 | n/m | 5% / 2.5% / 10% defaults. The model does not fit a crypto-treasury business |
| NOW | $119.65 | $84.26 | +42.0% | growth 18%, terminal 3%, discount 10%. Upside depends on 18% growth holding for 5 years |

## New ideas

`watchlist.md` has no hand-curated tickers, so there was nothing for step 4.
`recommend.py` `ideas`: **0 BUY-CANDIDATEs**. All 93 setup cards are still `draft`,
and none are `planned`.

## Draft & planned setups — 50 leads, 30 new DRAFT cards

Every card below is **RESEARCH — DRAFT awaiting your review (set status: planned to
approve)**. All levels are formula outputs, and all Shariah status is UNVERIFIED.
The full list is in `leads.md`. These are the LEAD-tier names with the nearest catalysts:

| Ticker | Verdict | Card | R:R | Entry / Target / Stop | Catalyst |
|---|---|---|---|---|---|
| CIEN | LEAD | existing | 8.4:1 | 263.40 / 494.79 / 235.87 | earnings 2026-12-10 (2d) |
| JBL | LEAD | new | 19.8:1 | 233.84 / 366.25 / 227.15 | earnings 2026-12-16 (8d) |
| MU | LEAD | existing | 18.4:1 | 661.77 / 1255.73 / 634.46 | earnings 2026-12-17 (9d) |
| SNX | LEAD | existing | 4.0:1 | — see card | earnings 2027-01-07 |
| STLD | LEAD | new | 13.3:1 | 220.75 / 287.43 / 215.76 | earnings 2027-01-25 |
| BKR | LEAD | new | 6.1:1 | — see card | earnings 2027-01-25 |

Caveats on these:
- Several R:R figures (≥15:1) come from very tight formula stops. Treat them as
  formula artifacts until you set real levels.
- CIEN, JBL and MU report inside a swing window, so each needs a valid
  `earnings_plan` (gap plan) before it could pass Gate 7.
- **Business-activity questions to settle before spending review time:** energy and
  oil-services names (XOM, VLO, PSX, APA, PR, FTI, BKR, CVE, CNQ, FRO) are usually
  screened case-by-case. RDDT and EXPE are advertising/travel platforms, so check
  their revenue mix. PLTR's government/defense question is still open. The
  mining cluster (AEM, IAG, AR) has the recurring royalty-financing question.

## Follow-ups (priority order)

1. **[Urgent] Re-screen BMNR and NOW in Zoya/Musaffa.** Both screens are stale, and
   BMNR has failed the business-activity pre-check for two runs.
2. **[Urgent] Re-underwrite NOW (84% of book).** It is down 27% and below its trailing
   stop. Decide whether it stays `core`, and record `initial_stop`, `invalidation` and
   `variant_view` so the next drawdown has a pre-committed answer.
3. **[Urgent] Decide on BMNR** after the re-screen, and fill in its PM fields (still empty).
4. **[Housekeeping]** Refresh NOW's `last_price`/`pe` in its holding file, because
   VALUATION_RICH is reading stale data.
5. **[Time-boxed]** NOW's Q4 FY26 earnings are expected in late January 2027. Update
   `catalyst.date` once IR confirms it.
6. **[Housekeeping]** There are 93 DRAFT cards and 0 planned.
7. **[Infrastructure]** Start `transactions.csv` (via `/apply-trade`) to enable the
   discipline guard.

---

Not a financial advisor. Shariah compliance shown here is a broker-app recorded flag
or a mechanical pre-check, and neither is a fatwa. Verify in Zoya/Musaffa before acting.

Sources:
- [ServiceNow Shares Drop 48.2% From 52-Week High — Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/)
- [ServiceNow shares close at $90.04 — Journal Arta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)
- [What Is Driving ServiceNow Stock? — Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18)
- [ServiceNow's AI Ambitions Face A Tougher Market Test — Finimize](https://finimize.com/content/now-asset-snapshot)
- [Bitmine Immersion Technologies — Simply Wall St](https://www.simplywall.st/stocks/us/software/nyse-bmnr/bitmine-immersion-technologies)
- [BMNR news — Stocktwits](https://stocktwits.com/symbol/BMNR/news)
- [Why Bitmine Immersion Technologies stock is soaring — Nasdaq](https://www.nasdaq.com/articles/why-bitmine-immersion-technologies-stock-soaring-today)
