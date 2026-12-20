# Portfolio Assessment — 2026-12-20

This is not financial advice. It is decision support only, and every buy, sell or hold call is yours.
The Shariah status shown below is either the broker app's recorded screen or a
mechanical ratio and business-activity pre-check. Neither one is a fatwa. Verify each name in
Zoya/Musaffa before acting.

## What ran this cycle

The pipeline ran in this order, all on live Yahoo data:

1. `discover.py` built a 50-lead pool.
2. `scaffold.py --all-leads` created 25 new DRAFT cards and left 25 existing cards unchanged.
3. `prices.py`, `shariah.py`, `dcf.py`, `signals.py`, `verdict.py` and `recommend.py` ran with no data gaps.

Prices are from the **2026-12-18 close**, the last session before this Sunday run.
There is still no `transactions.csv`, so the discipline guard stays dormant.

**What changed since the last report (2026-08-19).** No trades were recorded. Both holdings
have reversed hard:

- NOW went from +11.8% to **−30.9%**.
- BMNR went from +33.1% to **−17.9%**.

The book fell from $1,105.51 to **$683.13**, a −38% change in four months.

## Verdicts (lead with this)

These are your own rules resolving. They are not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down 30.9% vs cost, which is past the 20% trigger; VALUATION_RICH also holds).
- **Price:** $79.49 vs a $114.97 cost basis. It sits near the bottom of its 52-week range ($81.24–$239.62 recorded).
- **Trailing stop (chandelier):** $82.62. **Price is ~3.8% BELOW it.** TRAIL_STOP does not fire only because the file has `trade_type: core`, which exempts the position.
- **EMA20:** $85.65. Price is below it.
- **6-month momentum (skipping the last month):** −2.6%.

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW. No stated edge, stop or target in the file. |
| Shariah | **REVIEW.** Recorded compliant, but the screen is from 2026-06-09 and is now stale (>100 days). Ratio pre-check is clean (debt 2.9%, liquid 7.6%). |
| DCF | $119.65 vs $79.49, or +50.5% (assumes 18% 5-year growth). See the caveat below. |
| Would buy today? | **No** (recommend.py) |
| Next catalyst | Q4 earnings ~**2027-01-27** (Yahoo estimate), **38 days out**. This is inside the 60-day horizon. |

**BMNR -> HOLD** (RULE: DEFAULT, no rule fired). This verdict hides two open issues (see Action flags #1 and #3).
- **Price:** $12.67 vs a $15.43 cost basis, or −17.9%.
- **Trailing stop:** $13.04. **Price is ~2.9% BELOW it** (again exempt as `core`).
- **EMA20:** $13.07. Price is below it.
- **6-month momentum:** −2.5%.
- **ATR:** 8.78% daily, which triggers the VOL_THROTTLE note (size down).

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW. The holding file has no thesis, stop, target or pre-mortem. |
| Shariah (recorded) | **REVIEW.** Broker app said compliant on 2026-07-07. That screen is now stale. |
| Shariah (ratio pre-check) | **FAIL.** Industry is `Capital Markets`, so the core business fails the screen. This is the second run in a row. |
| DCF | −$6.53. Not meaningful, because a cash-flow DCF does not fit an ETH-treasury company. Treat it as a data gap. |
| Would buy today? | recommend.py says yes. It reads only the recorded Shariah field and cannot see the pre-check fail. |
| Next catalyst | Earnings ~2027-01-12 (Yahoo estimate, unconfirmed). Ex-dividend was 2026-12-08, and the dividend pays 2026-12-29. |

- Portfolio note: there are only 2 holdings, so the concentration rules stay muted until there are at least 4 names.

## Snapshot (live, 2026-12-18 close)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.67 | 10 | $15.43 | $126.70 | −17.9% | 18.5% |
| NOW | $79.49 | 7 | $114.97 | $556.43 | −30.9% | 81.5% |

**Total value: $683.13.** Cost was $959.09. **Unrealised P/L: −$275.96 (−28.8%).**
For comparison, the SPUS benchmark went from $57.32 on 2026-06-22 to $54.70 now (about −4.6%), so both
holdings trailed the halal benchmark by a wide margin.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are now stale (more than 1 quarter old).** COMPLIANCE_SCREEN
   says REVIEW before any add. For **BMNR**, the mechanical business-activity
   pre-check still FAILS (`Capital Markets`). It has been raised twice now and is still not
   resolved. Under Gate 1, a confirmed business-activity fail means a hard SELL, whatever the
   price. Re-screen BMNR in Zoya/Musaffa, focusing on the business-activity question,
   and update `holdings/bmnr.md` with the result in either direction.
2. **[Drawdown / NOW] DRAWDOWN_REVIEW fired at −30.9%.** The thesis needs a real
   re-underwrite. A 50% DCF gap does not replace that.
3. **[Stops] Both positions closed below their chandelier trailing stops**
   (NOW −3.8%, BMNR −2.9%) and below EMA20. Only the `trade_type: core` exemption
   keeps TRAIL_STOP from firing. If either position was really a swing or momentum trade, these would read
   SELL. Confirm that `core` is the label you intend for each.
4. **[Concentration] NOW is 81.5% of the book**, far above the 22% `max_position_pct`. The rule is muted
   only because the book holds fewer than 4 names. A single-name drawdown of this size is exactly what
   that cap exists to prevent.
5. **[Catalyst / NOW] Q4 earnings ~2027-01-27**, 38 days out. This is a binary event inside
   the window, with a 25% gap assumption per `earnings_gap_assumption_pct`.

## Per-holding read

### NOW — ServiceNow, Inc
**The case for a further fall or a trim.** The stock is down about 56% from its December 2025 close. The biggest
single hit was about −27% on 2026-10-29, after Q3. Coverage blamed slower contracted-revenue
growth and competition, even though the company raised its 2026 outlook. The broader pressure is
the market souring on SaaS multiples because of AI-disruption fears. There was a further −5.5% on
2026-12-11 while the S&P rose. The recorded "What would change my mind" trigger
(subscription growth slowing meaningfully below ~21–22%) may now be at or near
firing. Check the Q3 subscription growth figure against that line.
[Trefis](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14) ·
[Finimize](https://finimize.com/content/now-asset-snapshot) ·
[Trefis (Nov)](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18) ·
[journalarta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)

**The case to keep.** The company raised its 2026 outlook at Q3. The DCF (18% growth) puts intrinsic
value at ~$120, but the DCF only matters if that growth assumption still holds. Q4 earnings
in about 5 weeks are the next hard data point. The recorded P/E of ~119 is stale from June, so
check the current multiple before VALUATION_RICH is taken at face value.

### BMNR — Bitmine Immersion Technologies
**The case to keep.** The company kept adding ETH. The latest dated release found was from August 2026: 5.85M ETH,
$14.9B in crypto plus cash, and ~$381M annualized staking projection.
[Finviz](https://finviz.com/news/391579/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-596-million-tokens-and-total-crypto-and-total-cash-holdings-of-158-billion)

**The case to flag.** The price went from $27.54 in late September to $12.67. That is high-beta ETH
exposure with an 8.8% daily ATR. **No December 2026 company news was found in this run's
search.** That is a data gap, so don't read it as "nothing happened." The compliance question
(Flag #1) is still the first thing to resolve. The holding file still has no
thesis, stop, target or pre-mortem, five months after entry.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> NOW**: REVIEW the thesis (down 30.9% vs cost).
- **VALUATION_RICH fired -> NOW**: HOLD, do not add.
- **COMPLIANCE_SCREEN fired -> NOW, BMNR**: the screens are stale, so REVIEW before any add.
- **COMPLIANCE_GATE does NOT fire -> BMNR**. It reads only the recorded `compliant` field.
  The pre-check fail will not trigger this gate until you update the recorded status.
- **TRAIL_STOP would fire for both, but is exempt** under `trade_type: core`.
- **VOL_THROTTLE -> BMNR**: ATR is 8.78%, above the 6% throttle, so size down.

*If you execute anything, run `/apply-trade` so the holdings files and the ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $79.49 | +50.5% | growth_5y 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $12.67 | n/m | 5% default growth. The model does not fit an ETH treasury, so treat this as a data gap. |

## New ideas

`watchlist.md` is still empty. `recommend.py`'s `ideas` array returned **0
BUY-CANDIDATEs**. That is expected, because all 88 non-template cards are still `status: draft` and Shariah-unverified.

## Draft & planned setups — 50 leads, 25 new DRAFT cards

There are 38 LEAD and 12 RESEARCH rows in `leads.md`. Every row below is
**RESEARCH — DRAFT awaiting your review (set status: planned to approve)**. Every
level is a formula output, and every card is Shariah UNVERIFIED.

The new cards this run are:
AAPL, AEM, ALNY, AMAT, ASML, BBY, BKR, DGII, DIOD, EXPE, FN, FRO, FSLR, FTI, HSY,
KLAC, NUE, NXT, PENG, PSX, SANM, STLD, UI, VIAV, VLO.

Top of the list by max-benefit rank:

| Ticker | Tier | R:R | Entry / Target / Stop (discovery) | Catalyst |
|---|---|---|---|---|
| STLD | LEAD | 10.9 | 214.01 / 287.26 / 207.29 | earnings 2027-01-27 |
| HSY | LEAD | 20.0* | 168.76 / 223.38 / 168.11 | earnings 2027-02-04 |
| DINO | LEAD | 20.0* | 86.88 / 120.89 / 86.88 | earnings 2027-02-17 |
| AEM | LEAD | 17.9 | 167.26 / 242.14 / 163.06 | earnings 2027-02-11 |
| EXPE | LEAD | 20.0* | 234.95 / 336.17 / 234.58 | earnings 2027-02-11 |
| BKR | LEAD | 7.8 | 47.20 / 62.97 / 45.19 | earnings 2027-01-25 |
| AAPL | LEAD | 6.2 | 337.76 / 360.85 / 337.17 | earnings 2027-01-28 |
| GOOGL | LEAD | 8.0 | 282.49 / 391.20 / 268.83 | earnings 2027-02-03 |
| PENG | LEAD | 5.4 | 43.42 / 80.48 / 36.53 | earnings 2027-01-05 (nearest) |

\* These R:R values are capped at 20. The stop sits within cents of the entry, which is a stop-artifact,
not real asymmetry. The scaffolded cards use a 1.5R T1 instead. Read the card itself, not the leads
ratio.

**Flags before you spend review time.** These need a real business-activity screen:

- **PLTR:** the government/defense question is still open from prior runs.
- **Mining cluster (AEM, AGI, AU, KGC, CDE):** royalty and streaming financing structures.
- **EXPE:** some travel bookings may include impermissible lines.
- **FRO:** the tanker shipping financing structure.

The full list is in `leads.md`.

## Follow-ups (priority order)

1. **[Urgent] Re-screen BMNR in Zoya/Musaffa** on business activity. This is the 2nd consecutive pre-check
   fail, and the recorded screen is now stale.
2. **[Urgent] Re-underwrite NOW before the ~2027-01-27 print.** Is the subscription-growth
   invalidation line hit? Should the position stay `core` while it sits below its chandelier stop? Do you
   have a gap plan for an 81.5%-weight position through earnings?
3. **Re-screen NOW** (stale since 2026-06-09).
4. **Fill in the PM fields** in both holding files: `initial_stop`, `target_price`, `invalidation`, `pre_mortem`.
5. **Start `transactions.csv`** (`/apply-trade`) so the discipline guard can compare you against SPUS.
   This run's −28.8% vs about −4.6% for SPUS is the comparison it is built to surface.

---

Not a financial advisor. Shariah status here is a recorded broker flag or a mechanical
pre-check, not a fatwa. Verify in Zoya/Musaffa before acting.

Sources:
- [What Just Happened To NOW Stock? — Trefis, 2026-12-14](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)
- [What Is Driving ServiceNow Stock? — Trefis, 2026-11-18](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18)
- [ServiceNow's AI Ambitions Face A Tougher Market Test — Finimize](https://finimize.com/content/now-asset-snapshot)
- [ServiceNow shares close at $90.04 — journalarta, 2026-12-03](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)
- [Why ServiceNow Stock Plunged 36% in the First Half — Motley Fool](https://www.fool.com/investing/2026/07/09/why-servicenow-stock-plunged-36-in-the-first-half/)
- [Bitmine ETH holdings reach 5.96M tokens — Finviz](https://finviz.com/news/391579/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-596-million-tokens-and-total-crypto-and-total-cash-holdings-of-158-billion)
