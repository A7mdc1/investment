# Portfolio Assessment — 2026-12-31

Decision support only, not financial advice. Every buy/sell/hold call is yours.
Confirm Shariah status in your own Zoya/Musaffa account before acting.

## What needs you

1. **BMNR: Zoya still lists it as not Shariah-compliant** (page dated today).
   `holdings/bmnr.md` still records `compliant`, screened 2026-07-07. If you confirm
   the change, your COMPLIANCE_GATE rule is SELL. Reports have raised this since at
   least 2026-12-23.
2. **NOW: new risk not covered in recent reports.** A critical ServiceNow AI Platform
   flaw was exploited in attacks and has since been patched (details below).
3. **NOW is down 30.3% vs cost and is 81.7% of the book**, with earnings expected around
   2027-01-27 (estimate, not confirmed by the company).

## Verdicts (your rules resolving, not advice)

- **BMNR -> HOLD** (DEFAULT: no rule fired). This is only because the engine reads the
  *recorded* Shariah status. A `non-compliant` status would make it **SELL**.
- **NOW -> REVIEW** (DRAWDOWN_REVIEW: down 30% vs cost). VALUATION_RICH also fired.

Mechanical proxies from `recommend.py` / `verdict.py`, not a real conviction call:

| | BMNR | NOW |
|---|---|---|
| Conviction | LOW | LOW (no reward:risk computable) |
| Reward:risk | -29.8:1 (not meaningful) | n/a: price is already below the stop |
| Target / method | -$6.53 / DCF (not meaningful) | $119.65 / DCF |
| Trailing stop (chandelier) | $11.91, 5.1% below price | $82.24, price is 2.6% **below** it |
| R-multiple | n/a (no `initial_stop`) | n/a (no `initial_stop`) |
| 6m momentum, skipping last month | -1.0% | -14.8% |
| Time horizon | core | core |
| Would buy today? | "true", but blind to the Zoya result | false |
| Recorded Shariah screen | stale (>100 days) | stale (>100 days) |

Portfolio notes: BMNR daily ATR is 6.89%, above the 6% vol throttle.
Concentration rules are muted below 4 holdings.

## Snapshot (intraday, 2026-12-31)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.56 | 10 | $15.43 | $125.55 | -18.6% | 18.3% |
| NOW | $80.09 | 7 | $114.97 | $560.63 | -30.3% | 81.7% |

**Total $686.18** vs $959.09 cost: **-28.5%** (-$272.91 unrealised).
Yesterday's report had $694.09.

## Per-holding read

### BMNR — Bitmine Immersion

**Compliance**
- [Zoya](https://zoya.finance/stocks/bmnr): "As of December 31, 2026, BMNR is not
  Shariah-compliant". It also says BMNR dividends are not considered halal.
- [Halal Terminal](https://www.halalterminal.com/stocks/BMNR): non-compliant, screened
  2026-12-31, on business activity (financial services).
- [Amal Invest](https://amalinvest.com/halal-investing/stock/bmnr) rated it halal as of
  July 2026 (read from a search summary only). Musaffa's verdict was behind a paywall.
- This repo's check shows `ok: true` only because Yahoo's sector lookup failed inside
  the script. A separate query today returned Capital Markets / Financial Services,
  which the repo's own rules treat as a fail.
- **Dividend:** $0.01 per share, ex-date 2026-12-08 and dated 2026-12-29 by Yahoo.
  That is about $0.10 on 10 shares. If you received it, check whether to purify it.

**Case to keep:** a large ETH treasury, $10.1B in total holdings, and 35.1M shares bought
back in 2026.
([GuruFocus](https://www.gurufocus.com/news/9273142/bmnr-reports-101b-in-crypto-assets-ongoing-buybacks))

**Case to exit or trim:** the compliance question comes first. Beyond that, value follows
the ETH price (about $1,583 today), and the stock is down about 53% this year
([GuruFocus](https://www.gurufocus.com/news/9274627/bitmine-immersion-technologies-bmnr-falls-41-gf-score-50100)).
The holding file has no thesis, stop or invalidation.

**Dates:** Yahoo estimates earnings on 2027-01-12 (unconfirmed).

### NOW — ServiceNow

**Compliance:** [Zoya](https://zoya.finance/stocks/now) lists it as compliant as of
2026-12-31, passing both the business and financial screens. Your recorded screen
(2026-06-09) is stale and needs refreshing.

**New: exploited security flaw (CVE-2026-138442)**
- It is rated critical (CVSS 9.3) and lets an attacker run code without logging in.
  ([The Hacker News](https://thehackernews.com/2026/12/critical-servicenow-ai-platform-bug.html))
- The US cyber agency CISA [added it to its exploited list](https://www.cisa.gov/news-events/alerts/2026/12/22/cisa-adds-two-known-exploited-vulnerabilities-catalog)
  on 2026-12-22, with a 25 December deadline for federal agencies to patch.
- ServiceNow reported limited exploitation before the fix, and an update is available.
  It is reported as the second flaw of this type exploited in 2026.
- These details come from search summaries of the linked pages.
- **Why it matters:** the thesis rests on the AI platform and on security (Armis). The
  share price has barely moved since (24 Dec $80.26, today about $80). I found no
  reported customer losses or guidance change, so this is something to watch, not a
  thesis break.

**Case to keep:** Q3 subscription revenue grew 21% and full-year guidance was raised
([Q3 release](https://www.morningstar.com/news/business-wire/20261028353768/servicenow-reports-third-quarter-2026-financial-results),
from the 2026-12-30 report).

**Case to trim:** Q4 growth in signed contracts (cRPO) was guided down to 18.5% from 21%.
Your file says growth meaningfully below 21-22% would change your mind. One stock is over
80% of the book going into earnings, and the stock fell after every 2026 quarterly report,
including 29% in October ([TipRanks](https://www.tipranks.com/stocks/now/earnings)).
One source puts the options-implied earnings move at about 23% either way
([OptionScout](https://optionscout.ai/earnings/now)).

**What to watch:** Q4 cRPO growth against 18.5%, and any comment on the security flaw.

**Outdated data in the file:** it records a P/E of 119; Yahoo shows about 58 trailing and
17 forward. VALUATION_RICH would still fire (threshold 50). The 52-week range is now
$74.24-$159.50, so the "near 52w low" signal used old numbers.

## Suggested actions (from YOUR rules)

- **COMPLIANCE_SCREEN -> BMNR and NOW:** both screens are over a quarter old. Review
  before any add.
- **COMPLIANCE_GATE -> BMNR:** not fired. It fires as SELL once the recorded status is
  `non-compliant`. This run did not change that field; it is yours to set.
- **DRAWDOWN_REVIEW -> NOW:** fired. Revisit the thesis.
- **VALUATION_RICH -> NOW:** fired. Hold, do not add.
- **TRAIL_STOP -> NOW:** price is below the level, but the engine exempts `core`
  positions, so no SELL was issued.
- **Re-underwrite -> NOW:** last review was 2026-06-15, past the 90-day cadence.

BMNR is 18.6% below cost, close to the 20% level where DRAWDOWN_REVIEW would fire
(about $12.34).

If you execute anything, run `/apply-trade` so the holdings and ledger stay in sync.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| BMNR | -$6.53 | $12.56 | not meaningful: the model does not fit an ETH treasury | 5% growth, 2.5% terminal, 10% discount |
| NOW | $119.65 | $80.09 | +49.4% | 18% growth, 3% terminal, 10% discount |

NOW's gap depends on 18% growth for five years, which is the assumption the market is
now questioning.

## New ideas

`watchlist.md` has no tickers and no card is `planned`, so there are **0 BUY-CANDIDATEs**.

Discovery pulled 168 names, dropped 80 on Shariah ratio/business flags and 3 on
liquidity, and kept 50: 26 LEAD and 24 RESEARCH. The full list is in `leads.md`.
All are Shariah UNVERIFIED with no edge supplied.

Top five by the engine's rank (a mechanical score, not a view):

| Ticker | Entry | Stop | Discovery target | R:R | Earnings (Yahoo) |
|---|---|---|---|---|---|
| MSFT | 454.71 | 447.33 (1.6% below) | 557.93 | 13.99 | 2027-01-27 |
| TSLA | 387.31 | 385.33 (0.5% below) | 458.35 | 9.44 | 2027-01-27 |
| CLS | 221.63 | 208.13 (6.1% below) | 356.37 | 9.98 | 2027-01-27 |
| ASML | 1348.2 | 1294.59 (4.0% below) | 1836.67 | 9.11 | 2027-01-27 |
| COHR | 239.8 | 237.52 (1.0% below) | 432.03 | 20.0 | 2027-02-03 |

**Read these with caution:**
- **High R:R mostly reflects tight stops.** TSLA's is 0.5% below entry, so an ordinary
  daily move would trigger it.
- **The business-activity screen is not confirmed for these names.** Yahoo throttled the
  sector lookup, and a separate retry timed out. Check this first in Zoya/Musaffa.
- **SMCIP looks like a preferred-share line, not common stock.** Treat it as a discovery
  error unless you find otherwise.
- **The list is heavy in semiconductors and hardware.** Several of these are one bet.

## Draft setup cards

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)` applies to
every card. Levels are formula outputs, not recommendations.

- **25 new cards:** AAPL, ALNY, ANET, ASML, BKR, COHR, DDOG, FRO, FSLR, FTI, JBL, LLY,
  LSCC, NTAP, NTNX, NUE, NXT, SMCIP, SNA, STLD, TS, TSEM, TXN, UI, XOM. The full plan
  for each is in `setups/`.
- **AAPL, JBL, LLY and SNA are unusable as written:** entry is below the stop, so there
  is no target.
- **Shariah comment corrected on the new cards:** `scaffold.py` wrote "business OK"
  although that check was not confirmed. The cards now say so.
- **The other 25 names on the list already had cards from July/August.** Those levels and
  dates are out of date. Do not approve them without regenerating (`--force`).

## Follow-ups

1. Check BMNR in Zoya/Musaffa and record the result in `holdings/bmnr.md`.
2. Re-underwrite NOW before the late-January report: set `initial_stop`, `invalidation`
   and a view on position size.
3. Re-screen NOW and update its P/E and 52-week range.
4. Fix `ratio_precheck` in `scripts/shariah.py` so an unknown business screen is not
   reported as `ok: true`. It is currently hiding BMNR's failure.
5. Merge a recent report branch. Daily reports since 2026-08-19 sit on separate unmerged
   branches, so `main` is four months behind.

## Run notes

- Prices, DCF, technicals and discovery worked. Yahoo's sector lookup was throttled in
  the scripts (HTTP 401/429).
- `journal.py`: 0 closed trades logged, so the benchmark comparison is unavailable.
- Repo tests: 17 passed.

Not a financial advisor. Verify Shariah status in Zoya/Musaffa before acting.
Short-term trading usually trails buy-and-hold after costs.
