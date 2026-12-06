# Portfolio Assessment — 2026-12-06

Not financial advice. This is decision support only. Every buy, sell and hold
call is yours. The Shariah status below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check. Neither is a fatwa,
so verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` ran on live Yahoo data and kept the top 50 → `scaffold.py --all-leads`
added 26 new DRAFT cards and left 24 existing cards unchanged → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py` /
`journal.py` all ran live with no data gaps.

**Since the last report (2026-08-19):** no trades were recorded. The book fell
from **$1,105.51 to $713.92 (−35%)**. Both positions now fire DRAWDOWN_REVIEW,
and both Shariah screens are now **stale (>100 days)**.

## Verdicts (lead with this)

These are YOUR rules resolving mechanically. They are not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −20.5% vs cost)
| | |
|---|---|
| Price / cost | $12.27 / $15.43 (−20.5%) |
| Trailing stop (chandelier) | $18.19. Price is ~32% **below** it, but `trade_type: core` exempts it from TRAIL_STOP |
| R-multiple | n/a (no `initial_stop` recorded) |
| 6m momentum (skip last month) | +36.7% |
| Conviction (mechanical proxy) | LOW. Missing reward:risk and a stated thesis |
| Shariah (recorded) | compliant (broker_app, 2026-07-07): **STALE (>100d), re-screen** |
| Shariah (ratio pre-check, this run) | **FAIL**: industry `Capital Markets`, so the core business fails the screen (3rd consecutive run) |
| Would buy today? | No (recommend.py) |
| Portfolio note | BMNR ATR 11.36%: size down per the vol throttle |

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −26.5% vs cost; VALUATION_RICH also active: HOLD, do not add)
| | |
|---|---|
| Price / cost | $84.46 / $114.97 (−26.5%) |
| Trailing stop (chandelier) | $99.04. Price is ~15% **below** it (core, so exempt from TRAIL_STOP) |
| EMA20 | $96.55. Price is below it |
| R-multiple | n/a (no `initial_stop` recorded) |
| 6m momentum | −3.2% |
| Conviction (mechanical proxy) | LOW. No `conviction`, `variant_view`, `initial_stop`, `target` or `invalidation` recorded |
| Shariah (recorded) | compliant (broker_app, 2026-06-09, purification 3.35%): **STALE (>100d), re-screen**. Ratio pre-check is clean (debt 2.7%, liquid 7.2%) |
| DCF | $119.65 intrinsic vs $84.46 (+41.7%; assumptions below) |
| Would buy today? | No (recommend.py) |

- Portfolio note: there are only 2 holdings, so concentration rules are muted until there are ≥4 names. NOW is 82.8% of the book.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.27 | 10 | $15.43 | $122.70 | −20.5% | 17.2% |
| NOW | $84.46 | 7 | $114.97 | $591.22 | −26.5% | 82.8% |

**Total value: $713.92** | Cost: $959.09 | **Total return: −25.6%** (−$245.17 unrealised)

## Action flags (priority order)

1. **[Mandate] BMNR business-activity screen fails, for the 3rd run in a row.** The
   mechanical pre-check classifies BMNR as `Capital Markets`. It is an Ethereum
   treasury company (≈5.96M ETH and $15.8B in crypto + cash as of Sept 2026),
   funded partly by 9.50% Series A perpetual preferred stock. Your Gate 1 makes a
   confirmed business fail an absolute SELL. COMPLIANCE_GATE stays silent only
   because the *recorded* field still says `compliant`. That recorded screen is now
   stale too, so a Zoya/Musaffa re-screen is overdue on both counts.
   [Finviz (Sep 2026)](https://finviz.com/news/391579/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-596-million-tokens-and-total-crypto-and-total-cash-holdings-of-158-billion) ·
   [Stocktwits](https://stocktwits.com/symbol/BMNR/news)
2. **[Mandate] NOW Shariah screen is stale** (2026-06-09, >100 days). The ratio pre-check
   is clean, but per your rules a stale screen needs a re-screen. Note: debt
   rose to ≈$7.5B (from ≈$1.5B at end-2025) to finance acquisitions. The debt ratio
   still pre-checks at 2.7% of market cap, but that ratio rises as the price falls.
   [Zacks](https://www.zacks.com/stock/news/2893259/servicenow-drops-32-year-to-date-should-you-still-buy-the-stock)
3. **[Drawdown] Both holdings fire DRAWDOWN_REVIEW**, and both trade well below their
   chandelier stops. They are exempt from TRAIL_STOP only because both files say
   `trade_type: core`. If either is really a swing trade, the stop rule
   would already have fired.
4. **[Valuation / NOW]** The recorded P/E of ~119 keeps VALUATION_RICH active (do not add).
   The recorded `last_price`/`pe` in the holding file date from June and are stale.
5. **[Range / NOW]** NOW is at 2% of its recorded 52-week range ($81.24–$239.62), close to the low.
   It could be value or a falling knife. The signal flag says check why.
6. **[Data hygiene] Old setup cards are stale.** AVGO, MU, CIEN and others still carry
   August levels and passed catalyst dates, and scaffold does not refresh existing
   cards without `--force`. For example, the MU card has entry $1,032.92, while this
   run's lead estimate is ~$727. Treat old drafts as obsolete.

## Per-holding read

### BMNR — Bitmine Immersion Technologies
**Case to keep:** The large ETH treasury has continued to grow (5.96M ETH as of
September), the $4B buyback is active, and the company joined the Russell 1000.
6m momentum is still positive (+36.7%).
**Case to trim or exit:** The unresolved business-activity question (flag #1) is
a compliance matter that does not depend on price. The price is down 40% from
the Aug 19 level ($20.54 → $12.27). ATR is 11% a day, so this is a very volatile
name. The holding file has no thesis, stop, target or pre-mortem.
**Data gap:** I found no December 2026 BMNR news in this run's search. The most
recent items are from Sept 2026.

### NOW — ServiceNow
**Case to keep:** DCF (18% growth, 10% discount) puts intrinsic value at ~$120,
41.7% above the price. Broader coverage still leans "Strong Buy", and some
writers frame the sell-off as an opportunity.
[Seeking Alpha](https://seekingalpha.com/article/4854360-servicenow-this-selloff-is-a-gift) ·
[Barchart](https://www.barchart.com/story/news/36922882/what-you-need-to-know-ahead-of-servicenows-earnings-release)
**Case to trim:** The decline is tied to fundamentals. fQ4 cRPO growth guidance was
18.5% vs 19.5% consensus, and fQ3 adjusted EPS was $1.00 vs $1.02. Trefis
reports −16.5% from 7/31 to 11/17, and the stock closed ~$88–90 in early December
after a three-session decline. Your own "what would change my mind" note says
"subscription growth decelerating meaningfully below ~21–22% YoY", and cRPO
guidance of 18.5% is below that. Leverage also rose after the Armis deal.
[Trefis](https://www.trefis.com/data/companies/NOW?from=section_ticker) ·
[Journal Arta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/) ·
[Macroaxis](https://www.macroaxis.com/market-value/NOW)
**Catalyst:** The next earnings date is not confirmed in this run's sources. It is
typically late January, which is outside or right at the edge of the 60-day horizon.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> BMNR** (−20.5%): revisit whether the thesis still holds.
- **DRAWDOWN_REVIEW fired -> NOW** (−26.5%): revisit whether the thesis still holds. Your own written invalidation criterion appears to be met (see above).
- **VALUATION_RICH fired -> NOW**: HOLD, do not add.
- **VOL_THROTTLE fired -> BMNR** (ATR 11.36% > 6%): size down.
- **Shariah staleness -> BMNR, NOW**: re-screen both in Zoya/Musaffa.
- **COMPLIANCE_GATE does NOT fire** because it reads only the recorded field. The BMNR business-screen question is on you to resolve.
- **TRAIL_STOP does NOT fire** because `trade_type: core` exempts both. Both are below their computed stops.

*If you execute anything, run `/apply-trade` so the holdings files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| BMNR | −$6.53 | $12.27 | n/m | growth 5% (default), terminal 2.5%, discount 10%. The model doesn't fit a crypto-treasury business, so treat this as a data gap |
| NOW | $119.65 | $84.46 | +41.7% | growth_5y 18%, terminal 3%, discount 10%. The upside depends on 18% growth, which is above the current cRPO guide |

## New ideas

`watchlist.md` still has no hand-curated tickers. `recommend.py` `ideas` returned **0
BUY-CANDIDATEs**. That is expected, because no card has been reviewed and set to `status: planned`
(89 cards are draft, 0 are planned). The journal has 0 closed trades, so the discipline guard is dormant.

## Draft & planned setups — 50 leads, 26 new DRAFT cards

All of the following are **RESEARCH — DRAFT awaiting your review (set status: planned to approve)**.
Every level is a formula output. Shariah is UNVERIFIED on every card.

27 leads clear to the LEAD tier and 23 are capped at RESEARCH. Leads with a catalyst inside ~2 weeks:

| Ticker | Card | Entry / Target / Stop (lead estimate) | R:R | Catalyst |
|---|---|---|---|---|
| AVGO | old (stale) | ~317.18 / 493.28 / 305.56 | 15.2 | earnings 2026-12-09 |
| CIEN | old (stale) | ~278.01 / 529.29 / 229.91 | 5.2 | earnings 2026-12-10 |
| JBL | new | ~245.68 / 388.88 / 227.92 | 8.1 | earnings 2026-12-16 |
| MU | old (stale) | ~727.08 / 1253.59 / 644.55 | 6.4 | earnings 2026-12-17 |

These are all earnings-run setups with the `exit_before` gap plan by default. New
draft cards: AEM, ALNY, APA, BKR, COHR, DDOG, FN, FRO, FTI, JBL, KLAC, NTAP, OOMA,
PENG, PR, PSX, RDDT, SANM, SMTC, STLD, TSEM, TXN, UI, VIAV, VLO, XOM. See
`leads.md` for all 50 rows.

Caveats: the very high R:R figures (15–20:1, with stops just under entry) come
from tight chandelier stops. They are not real asymmetry. Energy and oil names (XOM, VLO, PSX, BKR, APA, FTI) and
sector-ambiguous names need a careful business-activity screen. The KLAC lead price (~$146)
looks inconsistent with its historical range, so verify it before using.

## Follow-ups

1. **Re-screen BMNR in Zoya/Musaffa**, specifically on the business-activity question (3rd run flagged). Update `shariah.status` either way.
2. **Re-screen NOW** (stale since June) and update the date.
3. **Write a thesis, stop and invalidation for both holdings.** NOW's own invalidation note appears to be met, so decide whether you still hold the thesis.
4. Confirm NOW's next earnings date and record it as `catalyst.date`.
5. Treat August-era draft cards as stale. Re-run `scaffold.py --force` on any you want to consider.
6. Review the 4 near-dated leads above if you want an earnings-run swing. Every one still needs a planned card and a compliant screen first.

Not financial advice. Verify all Shariah status in Zoya/Musaffa.
