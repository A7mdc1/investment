# Portfolio Assessment — 2026-12-30

Decision support only, not financial advice. Every buy/sell/hold call is yours.
Confirm Shariah status in your own Zoya/Musaffa account before acting.

## What needs you

1. **BMNR: Zoya's public page now says it is not Shariah-compliant** (page dated
   2026-12-30). Your file still records `compliant` from the broker app, screened
   2026-07-07. If you confirm the change, your COMPLIANCE_GATE rule is SELL.
2. **NOW is down 29.6% vs cost and is 81.7% of the book.** DRAWDOWN_REVIEW fired.
   Price is also below the computed trailing stop. Next earnings are around
   2027-01-27 (Yahoo estimate, not confirmed by the company).
3. **None of the 50 new leads had a business-activity screen this run.** Yahoo's
   sector data was unavailable, so the "clean" pre-check covers debt/cash ratios only.

## Verdicts (your rules resolving, not advice)

- **BMNR -> HOLD** (DEFAULT: no rule fired). This is only because the engine reads
  the *recorded* Shariah status. It would be **SELL** with a non-compliant status.
- **NOW -> REVIEW** (DRAWDOWN_REVIEW: down 30% vs cost; VALUATION_RICH also fired,
  but on an outdated P/E, see below).

Mechanical proxies from `recommend.py` / `verdict.py`, not a real conviction call:

| | BMNR | NOW |
|---|---|---|
| Conviction | LOW (DCF target is below the stop) | LOW (no reward:risk computable) |
| Reward:risk | -26.3:1 (not meaningful) | n/a: price is already below the stop |
| Target / method | -$6.53 / DCF (not meaningful) | $119.65 / DCF |
| Trailing stop (chandelier) | $12.00, 5.8% below price | $83.02, price is 2.5% **below** it |
| R-multiple | n/a (no `initial_stop`) | n/a (no `initial_stop`) |
| 6m momentum, skipping last month | -4.9% | -14.3% |
| Time horizon | core | core |
| Would buy today? | "true", but blind to the Zoya result | false |
| Recorded Shariah screen | stale (>100 days) | stale (>100 days) |

Portfolio notes: BMNR daily ATR is 6.56%, above the 6% vol throttle.
Concentration rules are muted below 4 holdings.

## Snapshot (intraday, 2026-12-30)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.73 | 10 | $15.43 | $127.30 | -17.5% | 18.3% |
| NOW | $80.97 | 7 | $114.97 | $566.79 | -29.6% | 81.7% |

**Total $694.09** vs $959.09 cost: **-27.6%** (-$265.00 unrealised).
On 2026-08-19 the same shares were worth $1,105.51 (+15.3%).

## Per-holding read

### BMNR — Bitmine Immersion

**Compliance**
- [Zoya](https://zoya.finance/stocks/bmnr): not compliant, as of 2026-12-30.
- [Halal Terminal](https://www.halalterminal.com/stocks/BMNR): non-compliant, screened
  2026-12-26. It fails on business activity (financial services).
- [Amal Invest](https://amalinvest.com/halal-investing/stock/bmnr) rated it halal as of
  July 2026, and [HalalScreener](https://halalscreener.app/en/stock/BMNR) lists it as
  halal (both read from search summaries only). Musaffa's verdict is behind a login.
- This repo's own check failed BMNR on 2026-08-19 (industry: Capital Markets). It shows
  `ok: true` today only because the sector lookup failed. Yahoo still listed the
  industry as Capital Markets in a separate query today.

**Case to keep:** 6.117M ETH (about 5% of supply), $10.1B in total holdings, about $211M
annualised staking revenue, and 35.1M shares bought back in 2026.
([28 Dec release](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-117-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-10-1-billion-302975132.html))

**Case to exit or trim:** the compliance question comes first. Beyond that, value follows
the ETH price ($1,570 in the same release), and a 9.50% preferred share class ranks
ahead of common. The stock was near $27.50 in late September. The holding file has no
thesis, stop or invalidation.

**Dates:** [annual meeting 2027-02-09](https://kalkine.com/news/announcements/bitmine-calls-feb-9-2027-annual-meeting-holds-61m-eth);
Yahoo estimates earnings on 2027-01-12 (unconfirmed).

### NOW — ServiceNow

**Compliance:** [Zoya](https://zoya.finance/stocks/now) lists it as compliant as of
2026-12-30. Your recorded screen (2026-06-09) is stale and needs refreshing.

**What happened:** shares fell about 27% the session after the 28 October report. The
trigger was guidance for signed-contract growth (cRPO) to slow to 18.5% in Q4 from 21%
in Q3. ([Trefis](https://www.trefis.com/stock/now/articles/639720/servicenow-fell-39-but-the-business-changed-far-less/2026-12-29))

**Case to keep:** Q3 subscription revenue grew 21% to $3.988B, the renewal rate was 98%,
and full-year subscription guidance was raised to a $15.785B midpoint.
([Q3 release](https://www.morningstar.com/news/business-wire/20261028353768/servicenow-reports-third-quarter-2026-financial-results))
Management attributed part of the slowdown to early renewals. Peers also fell:
Salesforce about 31% and Atlassian about 28% (Trefis).

**Case to trim:** your file says a meaningful drop below 21-22% subscription growth would
change your mind. Reported growth is still about 21%, but the forward contract measure
is guided below that. Operating margin was about 9% vs 17% a year earlier (Trefis).
Armis also adds roughly 1.25 points to full-year growth, so underlying growth is lower
than the headline. One stock is over 80% of the book going into an earnings report.

**What to watch:** Q4 cRPO growth against the 18.5% guide, around 2027-01-27.

**Outdated data in the file:** it records a P/E of 119, but Yahoo shows about 58 trailing
and 17 forward. VALUATION_RICH would still fire (the threshold is 50), though only
narrowly. The recorded 52-week range is also old: it is now $74.24-$159.50.

## Suggested actions (from YOUR rules)

- **COMPLIANCE_SCREEN -> BMNR and NOW:** both screens are over a quarter old. Review
  before any add.
- **COMPLIANCE_GATE -> BMNR:** not fired. It fires as SELL once the recorded status is
  `non-compliant`. This run did not change that field; it is yours to set.
- **DRAWDOWN_REVIEW -> NOW:** fired. Revisit the thesis.
- **VALUATION_RICH -> NOW:** fired. Hold, do not add.
- **TRAIL_STOP -> NOW:** price is below the level, but the engine exempts `core`
  positions, so no SELL was issued.
- **Re-underwrite -> NOW:** last review was 2026-06-15, past the 90-day cadence, and an
  earnings report has passed since.

If you execute anything, run `/apply-trade` so the holdings and ledger stay in sync.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| BMNR | -$6.53 | $12.73 | not meaningful: the model does not fit an ETH treasury | 5% growth, 2.5% terminal, 10% discount |
| NOW | $119.65 | $80.95 | +47.8% | 18% growth, 3% terminal, 10% discount |

NOW's gap depends on 18% growth for five years, which is the assumption the market is
now questioning.

## New ideas

`watchlist.md` is empty and no card is `planned`, so there are **0 BUY-CANDIDATEs**.

Discovery pulled 168 names, dropped 82 on Shariah ratio/business flags and 3 on
liquidity, and kept 50: 34 LEAD and 16 RESEARCH. The full list is in `leads.md`.
All are Shariah UNVERIFIED with no edge supplied.

Top five by the engine's rank (a mechanical score, not a view):

| Ticker | Entry | Stop | Discovery target | R:R | Catalyst | Card |
|---|---|---|---|---|---|---|
| MSFT | 462.51 | 458.44 | 557.92 | 15.3 | earnings 2027-01-27 | outdated |
| TSLA | 385.00 | 384.24 | 463.30 | 10.2 | earnings 2027-01-27 | outdated |
| SANM | 172.46 | 164.41 | 256.21 | 10.4 | earnings 2027-02-01 | new |
| GOOGL | 281.57 | 276.70 | 364.07 | 16.9 | earnings 2027-02-03 | outdated |
| DGII | 59.08 | 57.41 | 80.89 | 13.0 | earnings 2027-02-03 | new |

**Read these with caution:**
- **High R:R mostly reflects very tight stops.** TSLA's is 0.2% below entry and MSFT's is
  0.9%. Ordinary daily moves would trigger them.
- **No business screen ran on any of the 50.** Check that first in Zoya/Musaffa.
- **SMCIP looks like a preferred-share line, not common stock.** Fixed-dividend
  preferreds are commonly a Shariah problem. Treat it as a discovery error unless you
  find otherwise.
- **The list is heavily semiconductors and hardware.** Several of these are one bet.

## Draft setup cards

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)` applies to
every card. Levels are formula outputs, not recommendations.

- **25 new cards:** AAPL, ALNY, ASML, BKR, COHR, DDOG, DGII, DIOD, FN, FRO, FSLR, FTI,
  JBL, KLAC, NTNX, NUE, NXT, SANM, SMCIP, STLD, TSEM, TXN, UI, VIAV, XOM. The full plan
  for each is in `setups/`.
- **Shariah comment corrected on the new cards:** `scaffold.py` writes "business OK"
  whenever the ratio check passes, even if the business check never ran. The new cards
  now say it was not confirmed. Older cards may carry the same unsupported wording.
- **JBL and AAPL cards are unusable as written:** entry is below the stop, so there is
  no target.
- **The 25 older cards for names on this list are out of date.** They carry July/August
  levels and catalyst dates that have passed (for example ALAB: card entry $432.74,
  price now about $197). Do not approve them without regenerating. They were left
  unchanged because `scaffold.py` needs `--force` to overwrite.

## Follow-ups

1. Check BMNR in Zoya/Musaffa and record the result in `holdings/bmnr.md`.
2. Re-underwrite NOW before the late-January report: set `initial_stop`, `invalidation`
   and a view on position size.
3. Re-screen NOW and update its P/E and 52-week range.
4. Fix the pre-check so an unknown business screen is not reported as `ok: true`
   (`scripts/shariah.py`, `ratio_precheck`). Today it hid BMNR's earlier failure.
5. Regenerate or delete the outdated draft cards.

## Run notes

- Prices, DCF, technicals and discovery worked. Yahoo's sector/industry lookup failed in
  the scripts (HTTP 401/429), including on retry.
- `journal.py` was not run: there is no trade ledger, so the benchmark comparison is
  unavailable.
- Repo tests: 17 passed.

Not a financial advisor. Verify Shariah status in Zoya/Musaffa before acting.
Short-term trading usually trails buy-and-hold after costs.
