# Portfolio Assessment — 2026-12-23

Not financial advice. This is decision support only; every buy/sell/hold call
is yours. Verify Shariah status yourself in Zoya/Musaffa before acting.

Prices are intraday on 2026-12-23.

## Verdicts (your rules resolving, not advice)

**BMNR -> HOLD** (DEFAULT, no rule fired), **but this rests on an out-of-date
Shariah record.** Zoya's public page now says BMNR is **not Shariah-compliant**
as of 2026-12-23. The holding file still says `compliant` (screened 2026-07-07).
If you confirm and record the new status, COMPLIANCE_GATE resolves to **SELL**.

**NOW -> REVIEW** (DRAWDOWN_REVIEW: down 32% vs cost). VALUATION_RICH also fired.

| Mechanical record | BMNR | NOW |
|---|---|---|
| Conviction (proxy) | LOW | LOW |
| Recorded Shariah status | compliant, **stale** (2026-07-07) | compliant, **stale** (2026-06-09) |
| Zoya public page, 2026-12-23 | **Not compliant** | Compliant |
| Target / method | none usable (see DCF) | $119.65, DCF |
| Trailing stop (chandelier) | $12.44, price about 0.5% above | $83.36, **price about 6% below** |
| Reward:risk | not meaningful | n/a (price already below stop) |
| R-multiple | n/a, no `initial_stop` | n/a, no `initial_stop` |
| 6m momentum (skip last month) | -7.4% | -6.6% |
| Time horizon | core | core |
| Would buy today? (`recommend.py`) | "true", but it only reads the recorded status | false |

## Snapshot

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.52 | 10 | $15.43 | $125.18 | -18.9% | 18.6% |
| NOW | $78.36 | 7 | $114.97 | $548.52 | -31.8% | 81.4% |

**Total $673.70** vs cost $959.09: **-29.8%** (-$285.39 unrealised).
Since the 2026-08-19 report ($1,105.51) the same two positions are down 39.1%;
SPUS is down 7.1% over that period.

## Action flags (priority order)

1. **[Mandate] BMNR compliance.** Zoya cites $12.496M interest income against
   $124.812M revenue for the year to Aug 31, 2026, "10.01% of the combined
   total". It does not state that this is the reason for the verdict.
   Halal Terminal also fails it (screened 2026-12-18) on business activity, as
   does this repo's pre-check (`Capital Markets`). Search results showed other
   screeners rating it halal, one as of July 2026. Musaffa's page was locked, so
   its verdict is unknown. The status field was not changed: that is your screen.
2. **[Drawdown] NOW is down 32% and is 81% of the book.** Concentration rules are
   muted below 4 names, so nothing else flags the weight.
3. **[Stale screens]** Both recorded screens are more than a quarter old.
4. **[Volatility] BMNR ATR is 8.4%**, above the 6% throttle.
5. **[Incomplete records]** Neither holding has a stop, target, conviction or
   invalidation, so HARD_STOP and TARGET_REACHED can never fire.

## Per-holding read

### BMNR
- **What happened:** the stock tracked ETH down. ETH went from about $2,447 on
  Oct 20 to about $1,504; BMNR from $22.82 to $12.52.
- **Case to keep:** 6.116M ETH (about 5% of supply), $9.8B total holdings,
  about $206M annualised staking revenue, continuing buybacks.
- **Case to exit:** the compliance question, which under your rules overrides
  everything else. Also a single-asset bet on ETH, and preferred stock ranks
  ahead of the common.
- **Next 60 days:** no dated company event found.

### NOW
- **What happened:** down 26.9% on Oct 29, the day after Q3, then a further slide
  to a low close of $75.55 in December, amid a wider software selloff.
- **Case to keep:** Q3 subscription revenue rose 21% and beat guidance; full-year
  guidance was raised. The recorded thesis trigger (growth meaningfully below
  about 21-22%) has not clearly been hit.
- **Case to trim:** Q4 cRPO growth is guided to 18.5%, from 21% constant currency
  in Q3. Management attributes this to accounting and contract structure.
  Coverage also cites AI reducing per-seat licences. Wells Fargo cut its target
  to $150 from $175 (still Overweight).
- **Next 60 days:** Q4 results, probably late January. That is inferred from past
  years; no confirmed date was found.
- **Question for your review:** does the cRPO slowdown count as the "deceleration"
  you said would change your mind?

## Suggested actions (from YOUR rules.md)

- **COMPLIANCE_SCREEN -> BMNR, NOW**: screens over a quarter old; REVIEW before any add.
- **COMPLIANCE_GATE -> BMNR**: not firing, because it reads the recorded status.
  Becomes SELL if you record non-compliant.
- **DRAWDOWN_REVIEW -> NOW**: re-underwrite the thesis.
- **VALUATION_RICH -> NOW**: do not add. The file's P/E of 119 is out of date;
  Yahoo shows about 56 trailing (still above 50) and about 16 forward.
- **TRAIL_STOP -> NOW**: price is below the level, but `trade_type: core` is exempt.
- **No averaging down on a broken thesis** applies if your NOW review fails.

If you execute anything, run `/apply-trade` so holdings and ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| BMNR | -$6.53 | $12.52 | not meaningful | 5% growth, 2.5% terminal, 10% discount; model does not fit a crypto treasury |
| NOW | $119.65 | $78.37 | +52.7% | 18% growth for 5y, 3% terminal, 10% discount |

The NOW figure depends on 18% growth lasting five years, which is the very
assumption the market is now questioning.

## New ideas

`watchlist.md` is empty and **there are no BUY-CANDIDATEs**. No card is `planned`.

Discovery returned 50 names from a 162-name pool: 37 LEAD, 13 RESEARCH.
Three of them should be disregarded:

- **EVR, ALL (LEAD) and NU (RESEARCH) -> AVOID.** They are an investment bank, an
  insurer and a bank. Yahoo's company data was failing during discovery, and
  `ratio_precheck` in `scripts/shariah.py` returns `ok: True` on ratios alone when
  the industry is unknown, so `leads.md` labels them "clean". A re-check of all 50
  found only these three. Their cards were not kept; the `leads.md` rows remain
  because that file is machine-owned.
- The SPUS holdings fetch also failed (HTTP 401), so this pool comes only from
  general stock screens, without the pre-screened halal ETF names.
- Very high reward:risk figures (up to 20:1) mostly mean price is sitting just
  above its stop. They do not measure quality.

First 10 remaining rows by rank, all UNVERIFIED for Shariah with no edge supplied:

| Ticker | Verdict | R:R | Entry / target / stop | Earnings (Yahoo) |
|---|---|---|---|---|
| HSY | LEAD | 20.0 | 171.04 / 224.12 / 168.58 | 2027-02-04 |
| SNA | LEAD | 18.9 | 347.17 / 417.27 / 344.65 | 2027-02-04 |
| EXPE | LEAD | 20.0 | 235.14 / 335.43 / 234.86 | 2027-02-11 |
| AEM | LEAD | 17.6 | 168.87 / 237.34 / 164.99 | 2027-02-11 |
| FN | LEAD | 10.7 | 343.83 / 627.96 / 317.17 | 2027-02-01 |
| AGI | LEAD | 19.8 | 27.66 / 39.02 / 27.08 | 2027-02-17 |
| KLAC | LEAD | 9.9 | 136.81 / 237.52 / 126.69 | 2027-01-28 |
| AU | LEAD | 20.0 | 74.88 / 108.65 / 74.14 | 2027-02-18 |
| CNQ | RESEARCH | 8.7 | 45.99 / 55.75 / 44.87 | 2027-03-04 |
| KGC | LEAD | 14.9 | 18.53 / 26.56 / 17.99 | 2027-02-17 |

These names were not individually researched this run.

## Draft setups

25 new DRAFT cards were added in `setups/`; full plans are in each card.
All are `RESEARCH — DRAFT awaiting your review (set status: planned to approve)`.
Cards from July and August were left unchanged, so **their entry, stop and target
levels are months old**. Refresh one with `scaffold.py --force` before using it.

## Follow-ups

1. Check BMNR in the Zoya app and Musaffa, and update the recorded status.
2. Re-underwrite NOW before the late-January print, and set a stop and invalidation.
3. Re-screen NOW in Musaffa and refresh its `screened` date.
4. Fix `ratio_precheck` so an unknown industry is never reported as clean.
5. No `transactions.csv` is in the repo, so net-of-cost performance cannot be measured.

---

Not a financial advisor. Shariah information here is third-party or mechanical
screening, not a fatwa. Verify in Zoya/Musaffa.

Sources:
- [Zoya: BMNR](https://zoya.finance/stocks/bmnr)
- [Zoya: NOW](https://zoya.finance/stocks/now)
- [Halal Terminal: BMNR](https://www.halalterminal.com/stocks/BMNR)
- [Amal Invest: BMNR](https://amalinvest.com/halal-investing/stock/bmnr)
- [Bitmine holdings release, Dec 21](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-116-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-9-8-billion-302972652.html)
- [ServiceNow Q3 2026 results (SEC)](https://www.sec.gov/Archives/edgar/data/1373715/000137371526000095/erq3fy262.htm)
- [ServiceNow Q3 call coverage (Investing.com)](https://www.investing.com/news/transcripts/earnings-call-transcript-servicenow-q3-2026-revenue-beats-shares-sink-after-hours-93CH-4981127)
- [Trefis: What just happened to NOW stock](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)
- [MarketBeat: NOW target cut](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-stock-falls-11-on-analyst-downgrade-2026-12-21/)
