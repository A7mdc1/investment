# Portfolio Assessment — 2026-12-29

Not financial advice. Decision support only; every buy/sell/hold call is yours.
Shariah results quoted here are from public web pages and a mechanical pre-check,
not a fatwa. Verify in your Zoya/Musaffa app before acting.

## Verdicts (lead with this)

**BMNR -> HOLD from the engine (DEFAULT), but that is based on an out-of-date
compliance record.** Three screeners now list it as not compliant. If you confirm
that and record it, COMPLIANCE_GATE resolves to **SELL**.

**NOW -> REVIEW** (DRAWDOWN_REVIEW: down 31% vs cost. VALUATION_RICH also fired,
but on a stale P/E; see Action flag 4.)

| Mechanical record | BMNR | NOW |
|---|---|---|
| Price | $12.90 | $79.38 |
| Trailing stop (chandelier) | $12.03 (price about 7% above) | $85.27 (price about 7% **below**) |
| R-multiple | n/a, no `initial_stop` set | n/a, no `initial_stop` set |
| 6m momentum, skipping last month | +4.3% | -6.5% |
| Conviction proxy | LOW | LOW |
| Target / method | none usable (DCF is negative) | $119.65 / DCF |
| Reward:risk | not meaningful | not computable: price is below the stop |
| Time horizon | core | core |
| Would buy today? | engine says yes; **disregard**, see Data problems | no |

These are your rules resolving, plus mechanical proxies. They are not advice or a
conviction call. Vol throttle: BMNR ATR is 6.4%, above your 6% line.

## Snapshot

| Ticker | Shares | Cost | Price | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | 10 | $15.43 | $12.90 | $129.05 | -16.4% | 18.9% |
| NOW | 7 | $114.97 | $79.38 | $555.66 | -31.0% | 81.1% |

**Total $684.71 against $959.09 cost: -28.6% (-$274.38).** On 2026-08-19 the same
shares were worth $1,105.51.

## Action flags (priority order)

1. **[Mandate] BMNR is listed as not Shariah-compliant.** Pages read today:
   - [Zoya](https://zoya.finance/stocks/bmnr): "As of December 29, 2026, BMNR is
     not Shariah-compliant." It gives no explicit reason, but shows interest income
     of $12.5M, 10.01% by its calculation.
   - [Halal Screener](https://halalscreener.app/en/stock/BMNR): Not Halal. Business
     activity, debt and cash pass; prohibited income is over the 5% limit. It says
     the status changed in November 2026.
   - [Amal Invest](https://amalinvest.com/halal-investing/stock/bmnr): Haram, as of
     November 2026.

   Your file says compliant, screened 2026-07-07. I left it unchanged because that
   field records your own screen.
2. **[Mandate] Both recorded screens are over 100 days old.** NOW was screened
   2026-06-09. [Zoya](https://zoya.finance/stocks/now) and
   [Halal Screener](https://halalscreener.app/en/stock/NOW) both list NOW as
   compliant today, with about 3.4% non-permissible income against a 5% limit.
3. **[Drawdown / concentration] NOW is 81% of the book and down 31%.** Your 22%
   cap is muted below 4 holdings, so no TRIM rule fires.
4. **[Stale input] NOW's recorded P/E of 119 is out of date.** Yahoo shows about 57
   trailing and 16.6 forward. VALUATION_RICH (50) still fires on the trailing figure.
5. **[Catalysts]** NOW earnings are estimated for 2027-01-27 and BMNR's for
   2027-01-12. Both are Yahoo estimates, not confirmed dates. BMNR's
   [annual meeting](https://kalkine.com/news/announcements/bitmine-calls-feb-9-2027-annual-meeting-holds-61m-eth)
   is 2027-02-09.

## Per-holding read

### BMNR
- **Case to keep:** no price rule has fired. The company held 6.11M ETH as of
  Dec 13 and [bought back 10.3M shares in a week](https://www.nasdaq.com/articles/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6109-million-tokens-and).
- **Case to exit:** compliance is an absolute gate under your rules, regardless of
  return. Separately, reported total holdings fell from
  [$17.4B](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-02-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-17-4-billion-302897949.html)
  to $9.5B as ETH fell. No thesis, stop or target was ever written.

### NOW
- **Thesis check:** the recorded thesis is durable subscription growth. Q3
  subscription revenue rose
  [21% (20.5% constant currency)](https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx),
  and full-year guidance was raised. That is slightly below the "~21-22%" level
  your file names, but not clearly a "meaningful" deceleration.
- **Case to keep:** growth is largely intact, and the DCF sits about 51% above price
  on the assumptions below.
- **Case to trim:** Q4 cRPO growth was guided to 18.5%, against
  [about 19.8% consensus](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14).
  KeyCorp [cut its target to $70](https://www.defenseworld.net/2026/12/18/servicenow-nysenow-stock-price-target-cut-by-keycorp.html);
  Wells Fargo [cut to $150 but stayed Overweight](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-stock-falls-11-on-analyst-downgrade-2026-12-21/).
  Price is below the trailing stop, which does not trigger for `core` trades.

## Suggested actions (from YOUR rules)

- COMPLIANCE_GATE: **not fired**, because the file still says compliant. If you
  confirm BMNR's change, your pre-set action is SELL.
- COMPLIANCE_SCREEN: screens over a quarter old mean REVIEW before any add. Applies
  to both holdings; `verdict.py` does not check this.
- DRAWDOWN_REVIEW fired -> NOW: revisit the thesis.
- VALUATION_RICH fired -> NOW: hold, do not add.
- Vol throttle -> BMNR.

If you execute anything, run `/apply-trade` so holdings and the ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $79.38 | +50.7% | 18% 5y growth, 3% terminal, 10% discount |
| BMNR | -$6.53 | $12.90 | not meaningful | defaults; the model does not fit an ETH treasury |

## New ideas

**0 BUY-CANDIDATEs.** `watchlist.md` is empty and no card is `planned`.

Discovery screened 168 names: 80 dropped on the Shariah pre-check, 3 on liquidity,
50 kept (37 LEAD, 13 RESEARCH). Full list in `leads.md`. The top five:

| Ticker | R:R | Entry / target / stop | Earnings (Yahoo) |
|---|---|---|---|
| TSLA | 10.6 | 384.98 / 469.48 / 382.50 | 2027-01-27 |
| SNA | 13.6 | 352.58 / 415.69 / 347.93 | 2027-02-04 |
| DGII | 20.0 | 58.35 / 80.57 / 57.28 | 2027-02-03 |
| FN | 20.0 | 340.40 / 574.04 / 332.32 | 2027-02-01 |
| COHR | 12.6 | 248.44 / 439.72 / 233.30 | 2027-02-03 |

- Every row is Shariah UNVERIFIED with no edge supplied. I did not research these
  names individually this run.
- Ratios this high mostly reflect stops sitting very close to price, so an ordinary
  day's move could hit them. They are not a measure of quality.
- Much of the list is semiconductors and hardware: effectively one correlated bet.
- SMCIP is a Super Micro preferred share, not common stock. Its Shariah treatment
  may differ, and it probably should not be in the pool.

## Draft & planned setups

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)` applies to
every card. No cards are planned or live.

- **26 new drafts** this run. Full plans are in `setups/`.
- **24 of the 50 leads already had cards from earlier runs, and all 24 are out of
  date.** Their earnings dates have passed, and 16 have a stop above today's price:
  TER, SIMO, LRCX, GOOGL, NVDA, TTMI, ALAB, MU, CIEN, CLS, WDC, LIF, DLO, APH, STX,
  DELL. Do not approve these as written. I did not overwrite them; to refresh, run
  `python scripts/scaffold.py <TICKER> --force`.

## Data problems this run

- **BMNR's pre-check looked clean but was incomplete.** Yahoo returned a 401 during
  `shariah.py`, so the business check was unknown (`business_ok: null`) while the
  overall result still read `ok: true`. A separate lookup returned Financial
  Services / Capital Markets, which the check is built to fail.
- `recommend.py` says "would buy today" for BMNR even though its own Shariah status
  for the name is REVIEW. Disregard that field until it is fixed.
- The benchmark discipline check could not run: this environment has no ledger
  (`transactions.csv` and `journal.csv` are gitignored).
- News coverage found runs to about Dec 22. Two article pages could not be opened,
  so some news points rely on search summaries.

## Follow-ups

1. Confirm BMNR in Zoya/Musaffa and update `holdings/bmnr.md`.
2. Re-underwrite NOW before its January print: stop, invalidation, variant view.
3. Re-screen NOW and update the recorded date and P/E.
4. Refresh or delete the outdated draft cards.
5. Fix the two script gaps above so an unknown business check cannot read as clean.

---
Not a financial advisor. Verify Shariah status independently in Zoya/Musaffa.
