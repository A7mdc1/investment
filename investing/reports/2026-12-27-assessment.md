# Portfolio Assessment — 2026-12-27

Not financial advice. This is decision support only: every buy/sell/hold call
is yours. Verify every Shariah status in Zoya/Musaffa before acting.

**Nothing changed since the 2026-12-26 run.** It is Sunday, so prices are still the
2026-12-24 close. Verdicts, lead levels and card levels are identical. Yesterday's
fuller write-up, with sourced research on both companies, is on the unmerged branch
`claude/dreamy-darwin-vb3qpk`.

## Verdicts (lead with this)

These are your own rules resolving, not advice.

- **BMNR -> HOLD** (RULE: DEFAULT, no rule fired). **Do not rely on this HOLD.** Zoya's
  public page, updated 2026-12-27, still says BMNR is
  [not Shariah-compliant](https://zoya.finance/stocks/bmnr). The holding file says
  `compliant` (broker app, 2026-07-07), and the script reads only that field. If you
  confirm the fail, your COMPLIANCE_GATE rule resolves to SELL.
- **NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down 30% vs cost). VALUATION_RICH (hold,
  do not add) also fired. Zoya's page, updated 2026-12-27, says
  [compliant](https://zoya.finance/stocks/now).

| Record (mechanical proxies) | BMNR | NOW |
|---|---|---|
| Trailing stop (chandelier) | $11.75 (price 16.6% above) | $84.44 (price 4.9% below) |
| R-multiple | n/a, no `initial_stop` | n/a, no `initial_stop` |
| 6m momentum (skip last month) | -2.8% | -6.7% |
| Conviction | LOW | LOW |
| Target and method | DCF, not meaningful | $119.65, DCF |
| Reward:risk | -10.4:1, not meaningful | not computable, price is below the stop |
| Time horizon | core | core |
| Shariah recorded | compliant, stale (over 100 days) | compliant, stale (over 100 days) |
| Shariah ratio pre-check | **FAIL**, `Capital Markets` industry | pass |
| Script's "would buy today" | yes, but it ignores the pre-check and Zoya | no |

## Snapshot

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $13.70 | 10 | $15.43 | $137.00 | -11.2% | 19.6% |
| NOW | $80.26 | 7 | $114.97 | $561.82 | -30.2% | 80.4% |

**Total value $698.82** against a cost of $959.09: **-27.1%** (-$260.27 unrealised).

## Action flags (priority order)

1. **[Mandate]** BMNR: recorded status contradicted by Zoya and by the pre-check.
2. **[Mandate]** Both recorded screens are stale.
3. **[Drawdown]** NOW is below its trailing-stop level, but TRAIL_STOP skips `core`
   positions. The file has no stop or invalidation, so no price rule can trigger a sell.

## Per-holding read

Searches today found no news on either company dated 2026-12-27.

- **BMNR.** Keep: a large staked ETH treasury. Exit: the compliance question, and no
  thesis, stop or target on file. Earnings about 2027-01-12 (Yahoo estimate, from
  yesterday's run).
- **NOW.** Keep: Q3 subscription growth of 21%. Trim: slower Q4 backlog guidance, and
  growth at the edge of your own "what would change my mind" line. Earnings about
  2027-01-27 (Yahoo estimate, from yesterday's run).

## Suggested actions (from YOUR rules)

- **COMPLIANCE_GATE -> BMNR**: not fired; becomes SELL if you record a failed screen.
- **COMPLIANCE_SCREEN** -> both: re-screen before any add.
- **DRAWDOWN_REVIEW fired -> NOW**: REVIEW the thesis.
- **VALUATION_RICH fired -> NOW**: HOLD, do not add.
- **VOL_THROTTLE fired -> BMNR**: ATR 6.72%, size down.

If you execute anything, run `/apply-trade` so the holdings and ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $80.26 | +49.1% | 18% growth for 5y, 3% terminal, 10% discount |
| BMNR | -$6.53 | $13.70 | not meaningful | 5% growth, 2.5% terminal, 10% discount |

## New ideas and drafts

**0 BUY-CANDIDATEs.** `watchlist.md` has no tickers, and all 88 setup cards are
unreviewed drafts. `leads.md` holds 39 LEAD and 11 RESEARCH names, the same names and
levels as yesterday; only the order of a few rows moved.

`RESEARCH — DRAFT awaiting your review (set status: planned to approve)`

There are 25 new cards relative to `main`. Every level is a formula output to review
and edit, not a buy. Trigger, stop, target and invalidation logic, and the Shariah
pre-check, are in each `investing/setups/<ticker>.md`. T1 is 1.5R by construction,
below your 2:1 swing floor. I did not research individual leads.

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

The 63 older cards hold July and August prices. Regenerate one before approving it:
`python scripts/scaffold.py TICKER --force`.

## Follow-ups (priority order)

1. Confirm BMNR in Zoya/Musaffa and record the result in `holdings/bmnr.md`.
2. Re-underwrite NOW, and write down a stop and an invalidation before its earnings.
3. Refresh NOW's `screened` date.
4. Merge or prune the daily run branches. `main` still ends at the 2026-08-19 report,
   so each run starts from August and re-creates the same draft cards.

## Run notes

All scripts ran on live Yahoo data, and both offline test files passed.
Not financial advice. Verify all Shariah statuses in Zoya/Musaffa.
