# Portfolio Assessment — 2026-12-26

Not financial advice. This is decision support only: every buy/sell/hold call
is yours. Shariah statuses below come from a broker app, a public screener page
or a mechanical pre-check. None is a fatwa; verify in Zoya/Musaffa before acting.

Prices are the 2026-12-24 close (markets are shut until Monday 2026-12-28).
The last report was 2026-08-19, so this covers about four months.

## Verdicts (lead with this)

**BMNR -> HOLD by script, but the compliance record behind it is now contradicted.**
(RULE: DEFAULT, no rule fired.) Zoya's public page, dated 2026-12-26, says
"BMNR stock is not Shariah-compliant". The holding file still says `compliant`
(broker app, screened 2026-07-07), and `verdict.py` reads only that field.
**If you confirm Zoya's result, your COMPLIANCE_GATE rule resolves to SELL.**

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down 30% vs cost). VALUATION_RICH
(hold, do not add) also fired.

These are your own rules resolving, not advice. The records below are
mechanical proxies, not real conviction calls.

| Record | BMNR | NOW |
|---|---|---|
| Price / cost | $13.70 / $15.43 | $80.26 / $114.97 |
| Return | -11.2% | -30.2% |
| Trailing stop (chandelier) | $11.75 (price 16.6% above) | $84.44 (**price 4.9% below**) |
| R-multiple | n/a, no `initial_stop` | n/a, no `initial_stop` |
| 6m momentum (skip last month) | -2.8% | -6.7% |
| Conviction | LOW (mechanical) | LOW (mechanical) |
| Target and method | DCF, not meaningful here | $119.65, DCF |
| Reward:risk | -10.4:1, not meaningful | not computable, price is below the stop |
| Time horizon | core | core |
| Shariah (recorded) | compliant 2026-07-07, stale | compliant 2026-06-09, stale |
| Shariah (ratio pre-check) | **FAIL**, `Capital Markets` industry | pass (debt 2.9%, liquid 7.5%) |
| Shariah (Zoya public page, 2026-12-26) | **not compliant** | compliant |
| Script's "would buy today" | yes, but it ignores the FAIL and Zoya | no |

- `verdict.py`: concentration rules are muted because there are only 2 holdings.
- Vol throttle: BMNR ATR is 6.72%, so size down.

## Snapshot

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $13.70 | 10 | $15.43 | $137.00 | -11.2% | 19.6% |
| NOW | $80.26 | 7 | $114.97 | $561.82 | -30.2% | 80.4% |

**Total value $698.82** against a cost of $959.09: **-27.1%** (-$260.27 unrealised).
On 2026-08-19 the book was worth $1,105.51 (+15.3%).

## Action flags (priority order)

1. **[Mandate] BMNR compliance.** The August report flagged the failed business
   pre-check; Zoya now agrees with it. Other screeners conflict: Halal Terminal
   and Muslimxchange say non-compliant, while Amal Invest (as of July 2026) and
   halalscreener.app say halal. I could not see Musaffa's verdict because its page
   is locked. This run did not change the recorded status; that is your call.
   Zoya also treats BMNR dividends as impermissible income. The latest one is
   $0.01 per share (ex-date 2026-12-08, payable 2026-12-29), about $0.10 on 10
   shares if you held them before the ex-date.
2. **[Mandate] Both recorded screens are over 100 days old.** Refresh NOW too.
3. **[Drawdown] NOW is down 30% and below its trailing-stop level.** TRAIL_STOP
   does not fire because the position is `trade_type: core`. With no stop, target
   or invalidation written down, no price rule can ever trigger a sell on 80% of
   the book.
4. **[Range] NOW is near its 52-week low** ($74.24 on 2026-12-16).
5. **[Stale data] `holdings/now-servicenow.md`** records P/E 119 and a 52-week low
   of $81.24. Live values are about 58 and $74.24. VALUATION_RICH would still fire
   at 58 (threshold 50).

## Per-holding read

### BMNR — Bitmine Immersion Technologies

**Case to keep**
- It holds 6.116M ETH (about 5% of supply), with about 85% staked, for roughly
  $206M a year in staking revenue. Total crypto, cash and securities are $9.8B.
  ([PR Newswire](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-116-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-9-8-billion-302972652.html))
- The stock has bounced from a $10.05 low on 2026-12-16.

**Case to exit**
- The compliance question above, which outranks everything else in your rules.
- The chairman says ETH buying is finished. Average cost was about $3,303 per ETH
  against about $1,518 now, an estimated $11B paper loss.
  ([Motley Fool](https://www.fool.com/investing/2026/12/26/bitmine-is-done-buying-ethereum-that-s-why-i-m-not-buying-bitmine/))
- The proxy filing shows $188M in fiscal 2026 pay for the chairman, which has drawn
  a retail backlash.
  ([Stocktwits](https://stocktwits.com/news-articles/markets/equity/tom-lee-bitmine-188-million-compensation-package-retail-backlash-bmnr-stock/cNdk05zRa7X))
- The file records no thesis, stop, target or pre-mortem.

**Dates:** earnings about 2027-01-12 (Yahoo estimate); shareholder meeting 2027-02-09.

### NOW — ServiceNow

**What happened:** the stock fell 26.9% on 2026-10-29, the day after Q3 results,
and has kept sliding with other software names.

**Case to keep**
- Q3 subscription revenue rose 21% to $3,988M, and full-year guidance is
  $15,780M to $15,790M.
  ([ServiceNow](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx))
- The renewal rate is 98% and new AI contract value grew 65%.
  ([Trefis](https://www.trefis.com/stock/now/articles/638405/servicenow-lost-half-its-value-not-its-customers/2026-12-24))
- Wells Fargo cut its target to $150 from $175 but kept Overweight.
  ([MarketBeat](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-stock-falls-11-on-analyst-downgrade-2026-12-21/))

**Case to trim or exit**
- Contracted backlog due within a year (cRPO) grew 21% in constant currency in Q3,
  and Q4 guidance is 18.5%. Management partly blames early renewals and an
  accounting rule.
- The market worry is that AI shrinks the number of paid seats.
- Your file's own "what would change my mind" is subscription growth falling
  meaningfully below 21-22%. Q3 came in at 21% (20.5% constant currency): at the
  edge, not clearly broken.

**Date:** Q4 earnings about 2027-01-27 (Yahoo estimate), 32 days out. The figure to
watch is cRPO growth against the 18.5% guide.

## Suggested actions (from YOUR rules)

- **COMPLIANCE_SCREEN** condition met for both (screens over a quarter old) ->
  REVIEW before any add.
- **COMPLIANCE_GATE -> BMNR**: not fired, because the recorded status is
  `compliant`. It becomes SELL if you record a non-compliant screen.
- **DRAWDOWN_REVIEW fired -> NOW**: REVIEW the thesis.
- **VALUATION_RICH fired -> NOW**: HOLD, do not add.
- **VOL_THROTTLE fired -> BMNR**: size down.

If you execute anything, run `/apply-trade` so the holdings and ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $80.26 | +49.1% | 18% growth for 5y, 3% terminal, 10% discount |
| BMNR | -$6.53 | $13.70 | not meaningful | 5% growth, 2.5% terminal, 10% discount |

NOW's gap depends on 18% growth holding for five years, which is exactly what the
market is doubting. The BMNR model does not fit a crypto-treasury company.

## New ideas

There are **0 BUY-CANDIDATEs**. `watchlist.md` has no tickers, so `recommend.py`
returned no ideas, and all 88 cards in `setups/` are still unreviewed drafts.

Discovery scanned 168 names and wrote the top 50 to `leads.md`: 39 LEAD and
11 RESEARCH. Read them with these cautions:

- **The reward:risk figures in `leads.md` are flattering.** Many stops sit very close
  to the current price (AU, AGI, LRCX and AMAT all show 20:1), so ordinary daily
  noise could trigger them.
- **Many leads are one bet.** Semiconductors and related hardware dominate, followed
  by gold and silver miners.
- **MSFT, the top lead, is rated "questionable" by Zoya.** The other nine of the top
  ten LEADs (HSY, AEM, FN, VIAV, KLAC, XOM, KEYS, ASML, DGII) show as compliant on Zoya's public pages
  dated 2026-12-26. I did not check the rest. Cards stay `unverified` until you
  screen them yourself.
- I did not research news for individual leads.

## Draft setups

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)`

There are 25 new cards. Every level is a formula output to review and edit, not a
buy. Trigger, stop, target and invalidation logic are in each `setups/<ticker>.md`.
The card target is T1, which is 1.5R by construction. That is below your 2:1
swing floor, but `recommend.py` will not catch it: it computes reward:risk from its
own technical target (toward the 52-week high), not from the card's levels. Check
the card's own reward:risk yourself before approving.

| Ticker | Tier | Type | Entry | Stop | Target (T1) | Catalyst | Gap plan |
|---|---|---|---|---|---|---|---|
| HSY | LEAD | earnings_run | 174.74 | 168.93 | 183.45 | 2027-02-04 earnings | no_earnings_in_window |
| AEM | LEAD | earnings_run | 171.45 | 166.37 | 179.06 | 2027-02-11 earnings | no_earnings_in_window |
| FN | LEAD | earnings_run | 348.47 | 325.73 | 382.59 | 2027-02-01 earnings | no_earnings_in_window |
| VIAV | LEAD | earnings_run | 33.46 | 31.13 | 36.95 | 2027-02-03 earnings | no_earnings_in_window |
| KLAC | LEAD | earnings_run | 138.6 | 130.82 | 150.27 | 2027-01-28 earnings | no_earnings_in_window |
| XOM | LEAD | earnings_run | 160.16 | 156.45 | 165.72 | 2027-01-29 earnings | no_earnings_in_window |
| KEYS | LEAD | earnings_run | 307.63 | 298.86 | 320.79 | 2027-02-23 earnings | no_earnings_in_window |
| ASML | LEAD | earnings_run | 1344.54 | 1280.9 | 1440.0 | 2027-01-27 earnings | no_earnings_in_window |
| DGII | LEAD | earnings_run | 59.49 | 56.89 | 63.39 | 2027-02-03 earnings | no_earnings_in_window |
| DIOD | LEAD | earnings_run | 80.46 | 76.1 | 87.0 | 2027-02-09 earnings | no_earnings_in_window |
| PAAS | LEAD | earnings_run | 33.92 | 32.98 | 35.33 | 2027-02-17 earnings | no_earnings_in_window |
| AMAT | LEAD | earnings_run | 297.52 | 291.78 | 306.13 | 2027-02-11 earnings | no_earnings_in_window |
| SMTC | RESEARCH | pullback | 112.39 | 103.09 | 126.34 | 2027-03-15 earnings | no_earnings_in_window |
| ALNY | LEAD | earnings_run | 172.0 | 164.25 | 183.63 | 2027-02-11 earnings | no_earnings_in_window |
| SANM | LEAD | earnings_run | 175.01 | 161.44 | 195.37 | 2027-02-01 earnings | no_earnings_in_window |
| TSEM | LEAD | earnings_run | 133.07 | 120.69 | 151.64 | 2027-02-10 earnings | no_earnings_in_window |
| COHR | LEAD | earnings_run | 257.4 | 229.12 | 299.82 | 2027-02-03 earnings | no_earnings_in_window |
| NXT | LEAD | earnings_run | 74.97 | 68.36 | 84.9 | 2027-01-27 earnings | no_earnings_in_window |
| STLD | LEAD | earnings_run | 222.76 | 210.0 | 241.9 | 2027-01-27 earnings | no_earnings_in_window |
| UI | RESEARCH | earnings_run | 842.15 | 754.33 | 973.88 | 2027-02-05 earnings | no_earnings_in_window |
| BKR | LEAD | earnings_run | 48.82 | 45.66 | 53.56 | 2027-01-25 earnings | no_earnings_in_window |
| AAPL | RESEARCH | earnings_run | 345.67 | 339.89 | 354.34 | 2027-01-28 earnings | no_earnings_in_window |
| PSX | RESEARCH | earnings_run | 252.81 | 236.43 | 277.39 | 2027-02-02 earnings | no_earnings_in_window |
| JBL | RESEARCH | pullback | 273.23 | 277.73 | n/a | 2027-03-17 earnings | no_earnings_in_window |
| DDOG | LEAD | earnings_run | 196.83 | 174.49 | 230.33 | 2027-02-11 earnings | no_earnings_in_window |

**The 63 older draft cards are out of date.** They hold July and August prices and
passed earnings dates, and the scaffold does not overwrite existing cards. Do not
approve one without regenerating it: `python scripts/scaffold.py TICKER --force`.

## Follow-ups (priority order)

1. Confirm BMNR in the Zoya/Musaffa app and record the result in `holdings/bmnr.md`.
2. Re-underwrite NOW, and write down a stop and an invalidation before the late
   January earnings.
3. Re-screen NOW and update its `screened` date. Zoya's public page shows compliant.
4. Fill in the empty thesis, stop and target fields on BMNR if you keep it.
5. Start the trade ledger. There is no `transactions.csv` or `journal.csv`, so
   performance against a benchmark cannot be measured.

## Run notes

- All scripts ran on live Yahoo data, and both offline test files passed.
- Not financial advice. Verify all Shariah statuses in Zoya/Musaffa.

Other sources: [Zoya BMNR](https://zoya.finance/stocks/bmnr) ·
[Zoya NOW](https://zoya.finance/stocks/now) ·
[Halal Terminal BMNR](https://www.halalterminal.com/stocks/BMNR) ·
[Muslimxchange BMNR](https://muslimxchange.com/?p=465254) ·
[Amal Invest BMNR](https://amalinvest.com/halal-investing/stock/bmnr) ·
[halalscreener.app BMNR](https://halalscreener.app/en/stock/BMNR)
