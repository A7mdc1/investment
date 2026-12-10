# Portfolio Assessment — 2026-12-10

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify in
Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo, top 50 kept) → `scaffold.py --all-leads` (**28 new
DRAFT cards**, existing cards untouched) → `prices.py` / `shariah.py` / `dcf.py`
/ `signals.py` / `verdict.py` / `recommend.py`, all on live data. One Yahoo
crumb 429 in `shariah.py`, which fell back without a crumb, so no data gap.
There's still no `transactions.csv`, so the discipline guard stays dormant.

**Since the last report (2026-08-19):** the book has done badly. Total value
went from **$1,105.51 (+15.3%)** to **$682.77 (−28.8%)**. Both holdings moved
from HOLD to **REVIEW**, and both recorded Shariah screens are now **stale**.

## Verdicts (lead with this)

These are YOUR rules in `rules.md` resolving mechanically. They are not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −23.7% vs cost > 20%).
Price **$11.77** vs cost $15.43. The chandelier trailing stop is **$15.80**,
and price is **~25% below it, so the stop has been breached**. The verdict
stays REVIEW rather than SELL only because the card is `trade_type: core`.
R-multiple: n/a (no `initial_stop` recorded). 6m momentum: +9.4%.
**ATR 10.35%, so the vol-throttle note fired ("size down").**

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW: no thesis or reward:risk recorded (thesis text is still the "NEW position" stub) |
| Shariah (recorded) | **REVIEW**: broker_app compliant, screened 2026-07-07, now stale |
| Shariah (mechanical pre-check) | **FAIL**: industry `Capital Markets`, core business fails screen (2nd consecutive run) |
| DCF | −$6.53 intrinsic, which is not meaningful for an ETH-treasury business (see DCF) |
| Would buy today? | **No** (recommend.py) |

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −29.8% vs cost; VALUATION_RICH
also says hold, do not add). Price **$80.74** vs cost $114.97, essentially at
the **52-week low ($81.24)**. The trailing stop is **$90.66**, and price is
**~11% below it, so it is also breached**. NOW is `core` too, so this is a
REVIEW and not a SELL. 6m momentum: −3.4%. R-multiple: n/a (no `initial_stop`).

| PM-grade record (recommend.py, mechanical proxy) | |
|---|---|
| Conviction | LOW: `conviction`, `variant_view`, `initial_stop`, `target_price`, `invalidation`, `pre_mortem` are all still null |
| Shariah | **REVIEW**: recorded compliant 2026-06-09, now >100 days old, needs a re-screen. Ratio pre-check clean (debt 2.9%, liquid 7.5%) |
| DCF | $119.65 vs $80.71 price, about +48% (assumptions below) |
| Catalyst | Q4 FY26 earnings **~2027-01-27** (aggregator date, unconfirmed by IR), 48 days out, inside the 60-day horizon |
| Would buy today? | **No** (recommend.py) |

Portfolio notes: only 2 holdings, so concentration rules stay muted until ≥4
names. NOW is 82.8% of the book.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $11.77 | 10 | $15.43 | $117.70 | −23.7% | 17.2% |
| NOW | $80.72 | 7 | $114.97 | $565.07 | −29.8% | 82.8% |

**Total $682.77**, cost $959.09, **−$276.32 (−28.8%)** unrealised.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale.** BMNR was last screened
   2026-07-07 and NOW 2026-06-09. Re-screen both in Zoya/Musaffa.
2. **[Mandate, carried over 2 runs] BMNR mechanical business pre-check FAILS**
   (`Capital Markets`). The recorded "compliant" is now also stale, so nothing
   currently supports the compliant status except an expired app screen. Under
   Gate 1 of this repo, a confirmed fail is an absolute SELL regardless of P/L.
   Ask the screen the business-activity question specifically: ETH staking
   yield, ~$9.5B treasury, and the 9.5% Series A preferred (BMNP) dividends.
3. **[Stops] Both trailing stops are breached** (BMNR by ~25%, NOW by ~11%).
   As `core` holdings this produces REVIEW, not SELL. If you intended either
   one to be stop-disciplined, its `trade_type` and `initial_stop` need setting.
4. **[Drawdown] Both positions are over the 20% DRAWDOWN_REVIEW threshold.**
   This is the "would I buy it here today?" re-underwrite your rules call for.
5. **[Valuation / NOW] P/E ~119 (recorded, may be stale)**, so VALUATION_RICH
   says do not add.
6. **[Vol / BMNR] ATR 10.35%**, above the 6% throttle.

## Per-holding read

### NOW — ServiceNow
**What's happened:** −17% over the past month and about −53% over the past
year. NOW made a 52-week low today (~$81.23). The December leg was driven by a
sector-wide software selloff after Salesforce's weak guidance; NOW fell about
5% that day with no company-specific news. The fear behind it is that AI
agents shrink seat-based software sales. Earlier, NOW's own Q3 guided Q4 cRPO
growth to 18.5% vs ~19.8% consensus. RSI is ~29, below the 20/50/200-day MAs.
UBS cut its target to $100 from $140. The consensus is still "Buy" with an
average target ~$152.
[Investing.com](https://www.investing.com/news/company-news/servicenow-stock-hits-52week-low-at-8123-usd-93CH-5079855) ·
[Yahoo/Baird](https://finance.yahoo.com/markets/stocks/articles/servicenow-sinks-5-salesforce-weak-154735376.html) ·
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64003886/servicenow-stock-slides-into-oversold-territory-whats-going-on) ·
[Tickeron](https://tickeron.com/blogs/servicenow-now-is-down-17-2-in-30-days-what-s-behind-the-selloff-55839/) ·
[Arincen (earnings date)](https://en.arincen.com/instruments/NOW/earnings)

- **Case to keep:** your recorded "what would change my mind" is subscription
  growth decelerating *meaningfully* below ~21–22%, or a guidance cut tied to AI
  or Armis. A guide of 18.5% cRPO is a deceleration, so judge whether it is
  "meaningful". The selloff is largely sector-driven. The DCF shows about +48%,
  but that rests on an 18% 5-year growth assumption. A dated catalyst (~Jan 27)
  falls inside the horizon.
- **Case to trim/exit:** the trailing stop is breached and the price is at the
  52-week low with negative momentum. The AI-seat-compression narrative goes
  straight at the thesis's driver. At 82.8% of the book, NOW is effectively the
  whole portfolio. The Shariah screen is stale. If you hold through the
  January print, your rules call for a gap plan, and none is recorded.

### BMNR — Bitmine Immersion
**What's happened:** −32.8% over the past month and −54% YTD, tracking ether.
Holdings are 6.10M ETH at ~$1,451, with total crypto, cash and stakes ~$9.5B,
down from $10.9B a week earlier. Chairman Tom Lee made the first insider
open-market buy in 16 months (~$99k at $14.24, Dec 2). There is a $0.01 common
dividend (payable Dec 29) plus BMNP preferred dividends. Shares rose +7.3% on
Dec 9 to $12.50.
[FinanceFeeds](https://financefeeds.com/bmnr-stock-bitmine-eth-holdings-9-5-billion/) ·
[The Block](https://www.theblock.co/news/markets/2026-12-02-bitmine-tom-lee-first-open-market-bmnr-buy-16-months-449036) ·
[GuruFocus](https://www.gurufocus.com/news/9248957/bitmine-immersion-technologies-inc-bmnr-stock-up-73-but-gf-value-says-overvalued-gf-score-50100)

- **Case to keep:** this is effectively a leveraged ETH proxy. The insider buy
  is a signal of management confidence, and 6m momentum is still positive.
- **Case to exit:** the compliance question is unresolved for a second run and
  the recorded screen has now expired. The stop is breached by ~25%. ATR is
  10%. No thesis, stop, target or invalidation was ever written. The holding
  file is still the "NEW position" stub.

## Suggested actions (from YOUR rules)

- **Rule DRAWDOWN_REVIEW fired → re-underwrite the thesis** for BMNR (−23.7%) and NOW (−29.8%).
- **Rule VALUATION_RICH fired → hold, do not add** for NOW (P/E ~119).
- **Vol throttle fired → size down** for BMNR (ATR 10.35% > 6%).
- **Shariah staleness → re-screen** for BMNR and NOW (compliance_gate is on).
- If you execute anything, run `/apply-trade` so holdings and the ledger update.

## DCF

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $80.71 | +48.2% | 5y growth 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $11.77 | n/m | default 5%/2.5%/10%. A cash-flow DCF doesn't fit an ETH treasury; treat it as a data gap |

The NOW figure is very sensitive to the 18% growth input. Q4 cRPO guidance of
18.5% is roughly at that assumption, so there is little margin if growth slows
further.

## New ideas

`recommend.py`'s `ideas` array is **empty**: no planned setup card exists, so
there are **no BUY-CANDIDATEs**. Discovery returned 50 leads: **25 LEAD** and
**25 RESEARCH** (capped by the asymmetry/catalyst gates). Top leads by
max-benefit are JBL, VLO, XOM, PSX, STLD, KLAC, BKR and RDDT (see `leads.md`).
Every lead's Shariah status is UNVERIFIED, and no EDGE was supplied.

Notable for timing: **JBL earnings on 2026-12-16** and **MU on 2026-12-17**
are the only lead catalysts within about a week. PLTR's open
government/defense business-activity question from prior runs is still
unresolved.

## Draft setups (28 new this run)

**RESEARCH — DRAFT awaiting your review (set `status: planned` to approve).**
Every level below is a formula output. Every Shariah status is `unverified`,
and every pre-check reads "business OK, ratios OK — verify in Zoya/Musaffa".

⚠ **Every new draft targets T1 = 1.5R, which is below your
`reward_risk_min_swing` of 2.0.** Approved unchanged, none of them would pass
the asymmetry gate. You would have to set the target yourself. Discovery's
estimated targets in `leads.md` (e.g. JBL $362) are very different from the
card's T1 (JBL $245.01), so reconcile them before approving.

| Ticker | Setup | Entry | Stop | Target (T1) | R:R | Catalyst | Gap plan |
|---|---|---|---|---|---|---|---|
| AAPL | earnings_run | 344.28 | 339.56 | 351.36 | 1.5 | 2027-01-28 | no print in window |
| AEM | pullback | 174.87 | 172.44 | 178.52 | 1.5 | 2027-02-11 | no print in window |
| ALNY | pullback | 171.10 | 160.14 | 187.54 | 1.5 | 2027-02-11 | no print in window |
| ASND | pullback | 270.62 | 261.54 | 284.23 | 1.5 | none dated | no print in window |
| BBY | pullback | 101.44 | 96.96 | 108.18 | 1.5 | 2027-03-02 | no print in window |
| BKR | earnings_run | 46.84 | 45.14 | 49.39 | 1.5 | 2027-01-25 | no print in window |
| COHR | earnings_run | 241.56 | 203.43 | 298.75 | 1.5 | 2027-02-03 | no print in window |
| DDOG | pullback | 184.28 | 164.48 | 213.97 | 1.5 | 2027-02-11 | no print in window |
| EXPE | pullback | 254.11 | 238.69 | 277.23 | 1.5 | 2027-02-11 | no print in window |
| FN | earnings_run | 333.88 | 292.47 | 396.00 | 1.5 | 2027-02-01 | no print in window |
| FRO | pullback | 46.52 | 45.44 | 48.13 | 1.5 | 2027-02-26 | no print in window |
| FTI | pullback | 62.37 | 60.83 | 64.66 | 1.5 | 2027-02-25 | no print in window |
| **JBL** | earnings_run | 235.40 | 228.99 | 245.01 | 1.5 | **2026-12-16** | **exit_before** |
| KEYS | pullback | 293.51 | 269.59 | 329.39 | 1.5 | 2027-02-23 | no print in window |
| KLAC | earnings_run | 138.26 | 134.48 | 143.93 | 1.5 | 2027-01-28 | no print in window |
| LLY | earnings_run | 1382.19 | 1365.39 | 1407.40 | 1.5 | 2027-02-03 | no print in window |
| NUE | earnings_run | 259.00 | 247.68 | 275.99 | 1.5 | 2027-01-25 | no print in window |
| PR | pullback | 21.92 | 21.10 | 23.16 | 1.5 | 2027-02-24 | no print in window |
| PSX | earnings_run | 247.16 | 242.66 | 253.91 | 1.5 | 2027-02-03 | no print in window |
| RDDT | earnings_run | 94.32 | 90.71 | 99.73 | 1.5 | 2027-02-04 | no print in window |
| SANM | earnings_run | 156.65 | 138.56 | 183.79 | 1.5 | 2027-02-01 | no print in window |
| SMTC | pullback | 106.43 | 98.14 | 118.86 | 1.5 | none dated | no print in window |
| STLD | earnings_run | 217.40 | 215.79 | 219.82 | 1.5 | 2027-01-25 | no print in window |
| TXN | earnings_run | 271.65 | 270.46 | 273.44 | 1.5 | 2027-01-26 | no print in window |
| UI | earnings_run | 739.75 | 663.86 | 853.59 | 1.5 | 2027-02-05 | no print in window |
| VIAV | earnings_run | 31.65 | 26.83 | 38.88 | 1.5 | 2027-02-03 | no print in window |
| VLO | earnings_run | 345.00 | 341.86 | 349.70 | 1.5 | 2027-01-28 | no print in window |
| XOM | earnings_run | 161.62 | 160.95 | 162.63 | 1.5 | 2027-01-29 | no print in window |

Stop/target/invalidation logic text is in each `setups/<ticker>.md`. Several
stops are very tight because the chandelier sits just under price (XOM, TXN,
STLD and VLO are under 1.5% away), so ordinary noise would stop them out.

**Planned/live cards:** none, so no BUY-CANDIDATE is possible this run.

## Follow-ups

1. Re-screen **BMNR** in Zoya/Musaffa, specifically the business-activity question. This is open for 2 runs and the recorded screen is now stale.
2. Re-screen **NOW** (stale since 2026-06-09).
3. Re-underwrite NOW before the ~Jan 27 print: fill in `initial_stop`, `invalidation`, `pre_mortem` and a gap plan, and decide whether 18.5% cRPO counts as your "meaningful deceleration".
4. Decide whether BMNR and NOW should stay `core` given both trailing stops are breached. Write a real BMNR thesis or close it.
5. If promoting any draft, set your own target (≥2R) and screen the name before flipping it to `planned`.
6. Run `/apply-trade` for anything you execute.

*Not financial advice. Mechanical outputs are proxies for your own judgment;
Shariah status must be verified in Zoya/Musaffa.*
