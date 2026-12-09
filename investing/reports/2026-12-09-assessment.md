# Portfolio Assessment — 2026-12-09

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` → `scaffold.py --all-leads` → `prices.py` / `shariah.py` /
`dcf.py` / `signals.py` / `verdict.py` / `recommend.py`, all on live Yahoo
data. `journal.py` was not run: there is still no `transactions.csv`.

**Pipeline bug found and fixed this run.** On the first discovery pass Yahoo
returned HTTP 401 on every company-profile (`.info`) call and on the SPUS
holdings call. As a result, the business-activity knockout got no sector or
industry data for any name. `shariah.ratio_precheck()` still returned
`ok: True` whenever the debt and cash ratios were clean. That meant an
investment bank (EVR), a P&C insurer (TRV) and a distiller (BF-B) reached
`leads.md` labelled "ratio pre-check clean", and draft cards were scaffolded
for all three.
- Fix in `scripts/shariah.py`: an unknown business screen now gives
  `ok: None` (unknown), never `True`. This follows the repo's own rule that
  unknown is not a pass.
- Fix in `scripts/discover.py`: such rows are now tagged
  `BUSINESS SCREEN DID NOT RUN` in `leads.md`.
- A regression test was added in `tests/test_fixes.py`; all 18 tests pass.
- Discovery was re-run after the fix. Yahoo answered normally on the
  re-run: 170-name pool, 74 names excluded by the Shariah knockout, 4 dropped
  on liquidity, 50 kept, 0 rows untagged-unknown. EVR, TRV and BF-B are gone,
  and their three orphan draft cards were deleted.
- Earlier runs could have had the same silent pass whenever Yahoo
  rate-limited `.info`. Treat any older draft card from a financials,
  insurance or alcohol name with suspicion.

**Since the last report (2026-08-19):** nothing was traded. Both holdings
are now in drawdown, and both recorded Shariah screens have gone stale.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically. They are not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down -20.8% vs cost).

| PM-grade record (recommend.py; mechanical proxy, not a conviction call) | |
|---|---|
| Price / cost | $12.22 vs $15.43 |
| Conviction | LOW — no thesis, target or stop recorded, so it cannot be self-assessed |
| Shariah (recorded) | **REVIEW** — broker_app "compliant", screened 2026-07-07, now **stale (>100d)** |
| Shariah (mechanical pre-check, this run) | **FAIL** — industry `Capital Markets`; core business fails (same as last run, still unresolved) |
| Trailing stop (chandelier) | $15.72 — **price is 22% BELOW it** (TRAIL_STOP does not fire because `trade_type: core`) |
| 6m momentum (skip last month) | +19.0% (lags the recent slide) |
| Vol throttle | ATR 10.2% — "size down per vol throttle" |
| Would buy today? | **No** (recommend.py) |

**NOW -> REVIEW** (RULES: DRAWDOWN_REVIEW — down -26.6% vs cost; VALUATION_RICH — hold, do not add).

| PM-grade record (recommend.py; mechanical proxy) | |
|---|---|
| Price / cost | $84.42 vs $114.97 |
| Conviction | LOW — `variant_view`, `initial_stop`, `target_price`, `invalidation` and `pre_mortem` are still null |
| Shariah (recorded) | **REVIEW** — broker_app "compliant", screened 2026-06-09, now **stale (>100d)**; the ratio pre-check is clean (debt 2.7%, liquid 7.2%) |
| DCF target | $119.65 (+41.7%) — assumptions below |
| Trailing stop (chandelier) | $91.87 — **price is 8.1% BELOW it** (core, so TRAIL_STOP does not fire) |
| 52-week range | $81.24 – $239.62; price sits at about 2% of the range |
| 6m momentum (skip last month) | -3.1% |
| Would buy today? | **No** (recommend.py) |

- Portfolio note: only 2 holdings, so concentration rules are muted until there are at least 4 names.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.22 | 10 | $15.43 | $122.15 | -20.8% | 17.1% |
| NOW | $84.42 | 7 | $114.97 | $590.94 | -26.6% | 82.9% |

**Total value: $713.09** | Cost: $959.09 | **Total return: about -25.6%** (-$246.00 unrealised).
On 2026-08-19 the book was +15.3% ($1,105.51).

## Action flags (priority order)

1. **[Mandate] BMNR business-activity question is still open, now for 2
   runs.** The mechanical pre-check still classifies BMNR as Capital
   Markets. Its own Dec 7 release describes an Ethereum treasury: 6.10M ETH,
   5.23M of it staked, ~$9.5B total crypto and cash, plus 9.50% Series A
   Preferred dividends with record dates from Dec 24. That is the profile a
   business-activity screen is built to examine. Under Gate 1, a confirmed
   fail would be a hard SELL whatever the P/L. `recommend.py` reads only the
   recorded field, so it now flags the screen as stale but still cannot see
   the business-activity fail.
2. **[Mandate — NEW] Both recorded Shariah screens are stale (>100 days).**
   NOW was screened 2026-06-09 and BMNR 2026-07-07. Re-screen both in
   Zoya/Musaffa and update `shariah.screened`.
3. **[Price] Both holdings trade below their chandelier trailing stops.**
   BMNR is 22% below and NOW 8% below. `verdict.py` applies TRAIL_STOP only
   to swing, momentum and catalyst trades, so as `core` positions neither
   fires. That is your rule set working as written, and it is worth knowing
   the exemption is what keeps both at REVIEW rather than SELL.
4. **[Drawdown] DRAWDOWN_REVIEW fired on both.** Your rules call for
   revisiting whether each thesis still holds (Stage 3: "HOLD while price >
   trailing stop AND thesis intact AND you'd buy it here today"). Neither
   holding currently passes the first condition.
5. **[Concentration] NOW is 82.9% of the book.** The concentration rule is
   muted at 2 holdings, but in practice the portfolio's result is NOW's result.

## Per-holding read

### NOW — ServiceNow, Inc
**What happened:** Q3 FY2026 was reported on 2026-10-28. On the release's
own figures it beat the high end of guidance on every topline and
profitability metric. Subscription revenue was $3,988M (+21% YoY), cRPO was
$13.65B (+20.5%), and both the full-year subscription outlook and the FCF
margin guide (35% → 36%) were raised. Shares still fell about 18–20% after
hours. Coverage cites an adjusted-EPS miss, and concern about slowing growth
in future contracted business plus acquisition-related (Armis) costs. The
price has kept falling since, to $84.42, near the $81.24 52-week low.
[ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx) ·
[INDmoney](https://www.indmoney.com/blog/us-stocks/servicenow-stock-fall-q3-earnings-outlook) ·
[Investing.com transcript](https://in.investing.com/news/stock-market-news/earnings-call-transcript-servicenow-q3-2026-revenue-beats-shares-sink-after-hours-93CH-5662092)

*Data conflict:* Investing.com lists a $150.13 close on 2026-10-28, which
does not reconcile with the Aug 19 price of $128.63 or today's $84.42 if
the drop was ~20%. Verify the price path on a charting tool before relying
on either figure.

**Case to keep:** The recorded thesis ("durable ~21% subscription grower")
is literally still intact: Q3 subscription growth was 21% and guidance was
raised. The "what would change my mind" trigger (growth well below ~21–22%,
or a guidance cut) has not fired on the reported numbers. DCF shows +41.7%,
and the P/E multiple has compressed sharply with the price.

**Case to trim or exit:** The market rejected a beat-and-raise, and price
is below your trailing stop and near the 52-week low. cRPO (+20.5%) is the
forward indicator the market is watching. The position has no recorded
stop, invalidation or pre-mortem, so there is no pre-committed level to
hold it to. At 82.9% weight, it is effectively the whole book.

**Catalyst:** Q4 FY2026 earnings are expected about late January 2027,
based on last year's 2026-01-28 date. This is **not yet confirmed**. It
would be about 50 days out, inside the 60-day horizon, making it a binary
event with no `earnings_plan` on file.

### BMNR — Bitmine Immersion Technologies, Inc
**What happened:** The price is tied to ETH, which was $1,451 in the Dec 7
release. Shares fell about 12% on Dec 4 in a broad crypto selloff. They are
down about 64% over the past year and near the annual low. The company
keeps adding ETH (6.10M) and staking most of it.
[Finviz / company release](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion) ·
[StocksToTrade](https://stockstotrade.com/news/bitmine-immersion-technologies-inc-bmnr-news-2026-12-04/)

**Case to keep:** The holding is a leveraged ETH proxy, and ETH exposure
is the stated business. It is 17% of the book.

**Case to flag:** The compliance question comes first (Action Flag #1).
The holding file still has no thesis, stop, target or pre-mortem, five
months after entry. Price is 22% below the trailing stop, and ATR of 10%
triggers the vol-throttle note.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired → BMNR, NOW:** revisit the thesis (your rule's action is REVIEW).
- **VALUATION_RICH fired → NOW:** HOLD, do not add (recorded P/E ~119; that is a stale front-matter value).
- **Stage 3 HOLD condition not met → BMNR, NOW:** price is not above the trailing stop.
- **TRAIL_STOP → not fired** for either, because of the `core` exemption (see Flag #3).
- **COMPLIANCE staleness → BMNR, NOW:** re-screen; recommend.py shows `shariah_status: REVIEW`.
- **VOL_THROTTLE → BMNR:** ATR 10.2% — size down if adding (adding is already blocked by the compliance question).

*If you execute anything, run `/apply-trade` so the holdings files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $84.43 | +41.7% | growth_5y 18%, terminal 3%, discount 10% (holding-file overrides) |
| BMNR | -$6.53 | $12.22 | n/m | defaults (5% / 2.5% / 10%). This is not a meaningful signal: a DCF does not fit a crypto-treasury business (data gap, not a valuation) |

NOW's DCF upside depends on 18% growth sustained for 5 years. The market's
reaction to Q3 suggests it doubts exactly that assumption.

## New ideas

`watchlist.md` is still empty. `recommend.py`'s `ideas` array returned **0
BUY-CANDIDATEs**, as expected: all 92 cards in `setups/` are `draft`, and
none has been flipped to `planned`.

## Draft & planned setups — 50 leads (post-fix run), 26 new DRAFT cards

All 50 leads cleared the liquidity floor and the business plus ratio
pre-check, but Shariah is **UNVERIFIED** on every card. Each row is
**RESEARCH — DRAFT awaiting your review (set status: planned to approve).**
Every level is a formula output, and approving a card means editing what
you disagree with. 25 rows reach LEAD tier:

| Ticker | R:R | entry / target / stop (formula) | Earnings | Days |
|---|---|---|---|---|
| AVGO | 18.2:1 | ~313.33 / 493.43 / 310.53 | 2026-12-09 | 0 (today) |
| CIEN | 8.0:1 | ~266.10 / 489.83 / 238.17 | 2026-12-10 | 1 |
| JBL | 12.0:1 | ~238.82 / 368.45 / 227.99 | 2026-12-16 | 7 |
| MU | 5.3:1 | ~732.31 / 1253.96 / 633.48 | 2026-12-17 | 8 |
| SNX | 3.0:1 | ~234.88 / 298.07 / 214.16 | 2027-01-07 | 29 |
| STLD | 7.9:1 | ~224.29 / 287.56 / 216.31 | 2027-01-25 | 47 |
| BKR | 4.2:1 | ~48.97 / 64.48 / 45.28 | 2027-01-25 | 47 |
| STX | 8.8:1 | ~528.88 / 985.92 / 476.89 | 2027-01-26 | 48 |
| TXN | 4.2:1 | ~281.31 / 330.57 / 269.62 | 2027-01-26 | 48 |
| TER | 20.0:1 | ~221.85 / 419.70 / 213.69 | 2027-01-27 | 49 |
| VLO | 17.6:1 | ~346.99 / 459.59 / 340.90 | 2027-01-28 | 50 |
| KLAC | 20.0:1 | ~138.73 / 239.56 / 133.83 | 2027-01-28 | 50 |
| WDC | 6.8:1 | ~306.77 / 555.08 / 270.12 | 2027-01-28 | 50 |
| XOM | 7.9:1 | ~163.97 / 187.40 / 161.02 | 2027-01-29 | 51 |
| FN | 7.5:1 | ~328.93 / 632.18 / 288.45 | 2027-02-01 | 54 |
| SANM | 6.0:1 | ~157.15 / 279.27 / 136.62 | 2027-02-01 | 54 |
| SIMO | 20.0:1 | ~151.55 / 292.29 / 146.78 | 2027-02-02 | 55 |
| GOOGL | 12.1:1 | ~281.70 / 387.74 / 272.92 | 2027-02-03 | 56 |
| PSX | 7.2:1 | ~248.74 / 297.89 / 241.94 | 2027-02-03 | 56 |
| TTMI | 20.0:1 | ~63.56 / 133.01 / 60.63 | 2027-02-03 | 56 |
| COHR | 5.3:1 | ~238.42 / 439.89 / 200.42 | 2027-02-03 | 56 |
| VIAV | 4.6:1 | ~32.24 / 58.95 / 26.48 | 2027-02-03 | 56 |
| SNA | 17.1:1 | ~354.60 / 417.18 / 353.13 | 2027-02-04 | 57 |
| RDDT | 8.8:1 | ~96.40 / 149.97 / 90.31 | 2027-02-04 | 57 |
| UI | 3.7:1 | ~746.49 / 1094.55 / 653.32 | 2027-02-05 | 58 |

**Caveats on these levels:**
- Several R:R figures are capped at 20:1, or rest on a stop sitting a few
  cents under price (SNA, AVGO, VLO). These are formula artifacts that
  overstate the asymmetry, so re-derive the stop yourself.
- AVGO and CIEN report today and tomorrow. The catalyst is effectively
  arriving now, which needs a gap plan, not a breakout entry.
- Energy and refining names (VLO, PSX, XOM, BKR) and steel (STLD) pass the
  mechanical screen but still need a Zoya/Musaffa revenue check.
- 25 other rows are RESEARCH tier; see `leads.md`.

## Follow-ups (priority order)

1. **BMNR Shariah business-activity re-screen.** This has been open for 2
   runs and is a potential Gate-1 SELL.
2. **Re-screen NOW in Zoya/Musaffa.** The recorded screen is stale (>100d).
3. **Decide the NOW thesis under your own rules.** It trades below the
   trailing stop at 83% weight, with Q4 earnings about late January
   (unconfirmed). Fill in `initial_stop`, `invalidation`, `pre_mortem` and an
   `earnings_plan` before that print, whichever way you lean.
4. **Fill in BMNR's PM fields** (thesis, stop, target, pre-mortem), or
   record that it is a pure ETH-beta position.
5. **Consider whether the `core` exemption from TRAIL_STOP** is what you
   intend for these two positions.
6. **Ledger.** There is still no `transactions.csv`, so the discipline guard
   cannot run. Log the FIG sale and BMNR buy via `/apply-trade`.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical ratio/business-activity pre-check, neither a
fatwa. Verify independently in Zoya/Musaffa before acting.

Sources:
- [ServiceNow Reports Third Quarter 2026 Financial Results — ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
- [ServiceNow Stock Falls 18%: Q3 2026 Earnings & Outlook — INDmoney](https://www.indmoney.com/blog/us-stocks/servicenow-stock-fall-q3-earnings-outlook)
- [Earnings call transcript: ServiceNow Q3 2026 — Investing.com](https://in.investing.com/news/stock-market-news/earnings-call-transcript-servicenow-q3-2026-revenue-beats-shares-sink-after-hours-93CH-5662092)
- [ServiceNow Q4 2025 results (Jan 28, 2026, used for the earnings-date pattern) — ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results-Board-of-Directors-Authorizes-Additional-5B-for-Share-Repurchase-Program/default.aspx)
- [Bitmine ETH holdings reach 6.10M tokens — Finviz](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)
- [BMNR news 2026-12-04 — StocksToTrade](https://stockstotrade.com/news/bitmine-immersion-technologies-inc-bmnr-news-2026-12-04/)
