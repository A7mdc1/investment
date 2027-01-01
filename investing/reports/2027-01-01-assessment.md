# Portfolio Assessment — 2027-01-01

Decision support only, not financial advice. Every buy/sell/hold call is yours.
Confirm Shariah status in your own Zoya/Musaffa account before acting.
US markets are closed today, so prices are the 2026-12-31 close.

## What needs you

1. **BMNR: Zoya and Musaffa both list it as not Shariah-compliant**, and this repo's own
   check now flags it too. `holdings/bmnr.md` still records `compliant` (2026-07-07).
   If you confirm the change, your COMPLIANCE_GATE rule is SELL.
2. **BMNR: the company says it has stopped buying ETH** and is moving to buybacks. This
   was not in the 2026-12-31 report.
3. **NOW is 81.8% of the book and down 29.0% vs cost**, with earnings expected around
   2027-01-27 (estimate, not confirmed by the company).

## Verdicts (your rules resolving, not advice)

- **BMNR -> HOLD** (DEFAULT: no rule fired). This is only because the engine reads the
  *recorded* Shariah status. A `non-compliant` status would make it **SELL**.
- **NOW -> REVIEW** (DRAWDOWN_REVIEW: down 29% vs cost). VALUATION_RICH also fired.

Mechanical proxies from `recommend.py` / `verdict.py`, not a real conviction call:

| | BMNR | NOW |
|---|---|---|
| Conviction | LOW | LOW (no reward:risk computable) |
| Reward:risk | -23.7:1 (not meaningful) | n/a: price is already below the stop |
| Target / method | -$6.53 / DCF (not meaningful) | $119.65 / DCF |
| Trailing stop (chandelier) | $11.90, 6.4% below price | $82.17, price is 0.7% **below** it |
| R-multiple | n/a (no `initial_stop`) | n/a (no `initial_stop`) |
| 6m momentum, skipping last month | -1.0% | -14.8% |
| Time horizon | core | core |
| Would buy today? | "true", but blind to the Zoya/Musaffa result | false |
| Recorded Shariah screen | stale (>100 days) | stale (>100 days) |

Portfolio notes: BMNR daily ATR is 6.85%, above the 6% vol throttle.
Concentration rules are muted below 4 holdings.

## Snapshot (2026-12-31 close)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.71 | 10 | $15.43 | $127.10 | -17.6% | 18.2% |
| NOW | $81.63 | 7 | $114.97 | $571.41 | -29.0% | 81.8% |

**Total $698.51** vs $959.09 cost: **-27.2%** (-$260.58 unrealised).

## Per-holding read

### BMNR — Bitmine Immersion

**Compliance**
- [Zoya](https://zoya.finance/stocks/bmnr): "not Shariah-compliant", updated 2027-01-01.
  It gives no explicit reason, but puts interest income at 10.01% of combined revenue.
- [Musaffa](https://musaffa.com/stock/BMNR): "NOT HALAL" as of January 2027, failing both
  the business and financial screens.
- Repo pre-check: fails on industry "Capital Markets". Yesterday's run missed this
  because the Yahoo lookup failed.
- **Dividend:** yesterday's report noted $0.01 per share (about $0.10 on 10 shares). If
  you received it, check whether to purify it.

**New: strategy change**
- Chairman Tom Lee told CoinDesk on 2026-12-21 that Bitmine had made its final ETH
  purchase, and favours common and preferred buybacks for 2027.
  ([Unchained](https://unchainedcrypto.com/bitmine-buys-back-27-million-of-its-stock-after-tom-lee-calls-an-end-to-eth-purchases/))
- It bought back about $27M of stock in the latest reported week, at an average of $13.48.

**Case to keep:** 6.117M ETH and $10.1B in total holdings
([28 Dec release](https://www.morningstar.com/news/pr-newswire/20261228ne26851/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6117-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-101-billion)),
plus continuing buybacks.

**Case to exit or trim:** the compliance question comes first. Beyond that, value follows
the ETH price (about $1,623 today), and growth through ETH purchases has ended. The
holding file has no thesis, stop or invalidation.

**Dates:** Yahoo estimates earnings on 2027-01-12 (unconfirmed).

### NOW — ServiceNow

**Compliance:** [Zoya](https://zoya.finance/stocks/now) lists it as compliant, updated
2027-01-01, passing both screens. Your recorded screen (2026-06-09) is stale.

**Case to keep** ([24/7 Wall St, 2027-01-01](https://247wallst.com/investing/2027/01/01/wall-street-sees-84-upside-in-servicenow-one-of-2026s-worst-stocks/)):
- Q3 revenue grew 20.5%, and trailing free cash flow was $4.75B.
- The average analyst target is $150.45, in a range of $70 to $266. That average was cut
  from $228 during 2026 and may keep falling, so it is weak evidence.

**Case to trim:**
- The stock fell 46.7% in 2026, its worst year since listing, including 26.9% in one day
  after Q3 results.
- Q4 growth in signed contracts (cRPO) was guided to 18.5%. Your file says growth
  meaningfully below 21-22% would change your mind.
- One stock is over 80% of the book going into earnings.

**Security flaw (CVE-2026-138442):** patched, with limited exploitation before the fix.
ServiceNow says affected customers were told directly. I found no public count of victims
and no newer developments.
([BleepingComputer](https://bleepingcomputer.com/news/security/servicenow-warns-of-ai-platform-zero-day-exploited-in-attacks))

**What to watch:** Q4 cRPO growth against 18.5%, and 2027 guidance.

**Outdated data in the file:** it records a P/E of 119; Yahoo shows about 59 trailing and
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

If you execute anything, run `/apply-trade` so the holdings and ledger stay in sync.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| BMNR | -$6.53 | $12.71 | not meaningful: the model does not fit an ETH treasury | 5% growth, 2.5% terminal, 10% discount |
| NOW | $119.65 | $81.63 | +46.6% | 18% growth, 3% terminal, 10% discount |

NOW's gap depends on 18% growth for five years, which the market is now questioning.

## New ideas

`watchlist.md` has no tickers and no card is `planned`, so there are **0 BUY-CANDIDATEs**.

Discovery pulled 168 names, dropped 79 on Shariah ratio/business flags and 3 on
liquidity, and kept 50: 29 LEAD and 21 RESEARCH. The full list is in `leads.md`.
All are Shariah UNVERIFIED with no edge supplied. I did no separate news research on them.

Top five by the engine's rank (a mechanical score, not a view):

| Ticker | Entry | Stop | Discovery target | R:R | Earnings (Yahoo) |
|---|---|---|---|---|---|
| MSFT | 457.31 | 447.15 (2.2% below) | 558.38 | 9.95 | 2027-01-27 |
| GOOGL | 281.25 | 278.85 (0.9% below) | 356.58 | 20.0 | 2027-02-03 |
| TSLA | 389.99 | 385.12 (1.2% below) | 458.27 | 9.03 | 2027-01-27 |
| SANM | 166.32 | 164.17 (1.3% below) | 250.89 | 20.0 | 2027-02-01 |
| DIOD | 78.72 | 78.55 (0.2% below) | 120.07 | 20.0 | 2027-02-09 |

**Read these with caution:**
- **High R:R mostly reflects tight stops.** An ordinary daily move would trigger most of them.
- **SMCIP looks like a preferred-share line, not common stock.**
- **The list is heavy in semiconductors and hardware.** Several of these are one bet.
- The repo's industry check passed for all 50, but it reads only Yahoo's sector and
  industry labels.

## Draft setup cards

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)` applies to
every card. Levels are formula outputs, not recommendations.

25 new cards. The entry trigger, stop and target logic, invalidation and gap plan for
each are in `setups/`.

| Ticker | Entry | Stop | Target (T1) |
|---|---|---|---|
| AAPL | 337.33 | 336.75 | 338.21 |
| ALNY | 170.58 | 166.31 | 176.99 |
| ANET | 228.02 | 210.06 | 254.96 |
| ASML | 1354.29 | 1294.27 | 1444.32 |
| BKR | 47.83 | 45.84 | 50.81 |
| COHR | 239.46 | 237.24 | 242.79 |
| DDOG | 200.73 | 176.27 | 237.42 |
| DIOD | 78.72 | 78.55 | 78.98 |
| FRO | 54.87 | 49.57 | 62.83 |
| FSLR | 147.05 | 139.12 | 158.94 |
| FTI | 61.91 | 59.18 | 66.01 |
| HSY | 176.38 | 169.87 | 186.14 |
| JBL | 279.83 | 281.50 | none |
| LLY | 1326.73 | 1362.94 | none |
| NTNX | 53.09 | 48.37 | 60.17 |
| NUE | 273.97 | 259.01 | 296.41 |
| NXT | 75.36 | 69.62 | 83.98 |
| SANM | 166.32 | 164.17 | 169.55 |
| SMCIP | 44.21 | 43.09 | 45.91 |
| STLD | 222.26 | 211.31 | 238.68 |
| TS | 62.12 | 59.34 | 66.28 |
| TSEM | 125.28 | 124.07 | 127.09 |
| TXN | 283.62 | 267.58 | 307.68 |
| UI | 841.02 | 771.78 | 944.88 |
| XOM | 163.73 | 157.10 | 173.68 |

- **JBL and LLY are unusable as written:** entry is below the stop, so there is no target.
- **Each card's target is 1.5x its risk**, far below the discovery targets above and below
  your 2:1 minimum for swing trades. Set your own target before approving any.
- **The other 25 names on the list already had cards from July/August.** Those levels and
  dates are out of date. Do not approve them without regenerating (`--force`).

## Follow-ups

1. Check BMNR in Zoya/Musaffa and record the result in `holdings/bmnr.md`.
2. Re-underwrite NOW before the late-January report: set `initial_stop`, `invalidation`
   and a view on position size.
3. Re-screen NOW and update its P/E and 52-week range.
4. Merge a recent report branch. Daily reports since 2026-08-19 sit on separate unmerged
   branches, so `main` is over four months behind.

## Run notes

- Prices, DCF, technicals, sector lookups and discovery all worked.
- `journal.py`: 0 closed trades logged, so the benchmark comparison is unavailable.
- Repo tests: 17 passed.

Not a financial advisor. Verify Shariah status in Zoya/Musaffa before acting.
Short-term trading usually trails buy-and-hold after costs.
