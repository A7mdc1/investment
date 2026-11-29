# Portfolio Assessment — 2026-11-29

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 169-name raw pool; 4 dropped on liquidity, 76
dropped on the Shariah ratio flag, top 50 kept) → `scaffold.py --all-leads`
(28 new DRAFT cards; 22 existing cards unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py`, all
live with no data gaps. `journal.py` was not run because there is still no
`transactions.csv`, so the discipline guard stays dormant.

Run note: the default `python` in this sandbox (3.11) has no `yfinance`
installed. The scripts were run with `python3.13`. This is an environment
quirk, not a code change.

**Since the last report (2026-08-19):** no trades were recorded. The book has
gone from **+15.3% to about −17.8%**. Most of that comes from NOW's
post-earnings collapse on 2026-10-29.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` being applied, not advice.

**NOW -> HOLD** (RULE: VALUATION_RICH — recorded P/E ~119 >= pe_rich 50, do
not add). Live price **$92.80**, **−19.3%** vs. the $114.97 cost basis. That
is **0.7 points short of DRAWDOWN_REVIEW** (20%).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — missing reward:risk or a stated thesis, so it cannot self-assess |
| Shariah | **REVIEW** — recorded compliant, but the screen dated 2026-06-09 is >100 days old. Re-screen |
| Target / method | $119.65, DCF intrinsic value (+28.9%) |
| Trailing stop (chandelier) | $135.64. **Price is ~32% BELOW it.** The rule is exempt because `trade_type: core` |
| EMA20 | $101.85. Price is below it |
| 6m momentum (skip last month) | +20.7%. This lags the October drop |
| Vol throttle | ATR 7.0% > 6% — size down per your rule |
| Would buy today? | recommend.py says yes, but that ignores its own Shariah=REVIEW status (see flag #2) |
| What changes verdict | A ~0.9% further decline trips DRAWDOWN_REVIEW. Other triggers: thesis_broken, or the Shariah re-screen |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Live price **$13.88**,
**−10.0%** vs. the $15.43 cost basis. It was +33% last run.

| PM-grade record (mechanical proxy) | |
|---|---|
| Conviction | LOW — no thesis, stop, target or pre-mortem recorded in the holding file |
| Shariah (recorded) | **REVIEW** — broker_app "compliant" from 2026-07-07 is now stale (>100d) |
| Shariah (mechanical pre-check, this run) | **FAIL, for the 2nd consecutive run** — industry `Capital Markets`, core business fails the screen |
| DCF | −$6.53 intrinsic. Not meaningful, because the model does not fit a crypto-treasury company |
| Trailing stop (chandelier) | $17.85. **Price is ~22% BELOW it** (core-exempt) |
| EMA20 | $16.74. Price is below it |
| 6m momentum | +14.4% |
| Vol throttle | ATR 10.9% — size down per your rule |

- verdict.py note: only 2 holdings, so concentration rules are muted until there are 4 or more names.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| NOW | $92.80 | 7 | $114.97 | $649.60 | −19.3% | 82.4% |
| BMNR | $13.88 | 10 | $15.43 | $138.80 | −10.0% | 17.6% |

**Total value: $788.40** | Cost: $959.09 | **Total return: −17.8%** (−$170.69 unrealised).
Last run it was $1,105.51 (+15.3%).

## Action flags (priority order)

1. **[Mandate] BMNR's business-activity pre-check FAILS again (2nd run), and
   the recorded screen is now stale.** Last run's research showed that BMNR's
   revenue is mostly ETH staking yield on a ~$11–14B crypto/cash treasury,
   financed partly by preferred dividends. That profile is the kind of
   business a business-activity screen is built to catch. Gate 1 in this repo
   treats a confirmed fail as an absolute SELL. **Re-screen in Zoya/Musaffa on
   the business question, not only the ratios.** This is the same pattern that
   took 7 runs to close on FIG.
2. **[Mandate] Both holdings' Shariah screens are stale (>100 days).**
   recommend.py marks both `shariah_status: REVIEW`. verdict.py still prints
   HOLD, and recommend.py still says `would_buy_today: true`. That is an
   engine inconsistency worth knowing about: staleness does not change the
   verb. Re-screen both and update `shariah.screened`.
3. **[Drawdown / NOW] −19.3%, right at the 20% DRAWDOWN_REVIEW line.** NOW
   fell about 27% on 2026-10-29 after Q3. Q3 adjusted EPS was $1.00 vs. $1.02
   expected, and Q4 guidance has cRPO growth slowing to 18.5%. The stock fell
   another 6.5% on 2026-11-17 in a broad software selloff tied to AI-disruption
   fears.
   [24/7 Wall St.](https://247wallst.com/investing/2026/11/10/servicenow-just-dropped-30-in-a-month-stay-the-course-or-just-stay-away/) ·
   [Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18) ·
   [Nasdaq/Zacks](https://www.nasdaq.com/articles/can-workflow-adoption-drive-now-stock-2026-post-25-drop)
4. **[Thesis check / NOW]** Your own "what would change my mind" line reads
   *"Subscription growth decelerating meaningfully below current ~21-22% YoY,
   or a guidance cut."* Q4 cRPO guidance of 18.5% is a deceleration from that
   level. Whether it counts as "meaningful" is your call. It is exactly the
   condition you pre-wrote, so it deserves an explicit re-underwrite, and
   `last_review` (2026-06-15) is past your 90-day cadence anyway.
5. **[Stops] Both prices are well below their chandelier stops** (NOW −32%,
   BMNR −22%). Both are tagged `core`, so TRAIL_STOP is exempt by design. Note
   that neither holding has an `initial_stop` set, so there is no defensive
   level on either position.
6. **[Valuation / NOW]** The recorded P/E of ~119 is stale (it was set when
   the price was ~$106). The VALUATION_RICH verdict rests on it. Refresh the
   `pe` field.
7. **[Catalyst]** NOW's next earnings are on **2027-01-27** (59 days, just
   inside the 60-day horizon). BMNR has no dated catalyst. Its story tracks ETH
   price. The company itself attributed recent ETH weakness to Nvidia-driven
   margin selling.
   [Finviz / BMNR PR](https://finviz.com/news/423162/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-608-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-118-billion)

## Per-holding read

### NOW — ServiceNow
**Case to keep:** DCF (18% growth, 10% discount) now shows +28.9% to
intrinsic, where last run showed −6.6%. The business is still guiding high-teens
cRPO growth. Most of the drop is a multiple reset across systems software, not
a NOW-specific break. 25 of 28 peers fell on the same 11-17 session. Several
pieces argue for a rebound.
[Trefis](https://www.trefis.com/stock/now/articles/626189/can-servicenow-stock-jump-50/2026-11-18?.tsrc=rss) ·
[Motley Fool](https://fool.com/investing/2026/11/11/where-will-servicenow-stock-be-in-2-years)

**Case to trim/exit:** The deceleration you named as your mind-changer has
arrived in guidance. The stock missed EPS and is down ~39% YTD. Price is below
EMA20 and far below the chandelier stop. The position is 82% of the book, with
no stop, target or pre-mortem recorded. The DCF upside depends entirely on the
18% growth assumption holding.

### BMNR — Bitmine Immersion
**Case to keep:** The company keeps accumulating ETH (6.08M, ~5% of supply)
and slowed ETH buying to fund a buyback.
[Finviz](https://finviz.com/news/423162/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-608-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-118-billion) ·
[Stocktwits](https://stocktwits.com/symbol/BMNR/news)

**Case to exit:** The compliance question is unresolved and the screen is now
stale. The latest full year shows a ~$6.3B net loss on $125M revenue.
[Simply Wall St](https://simplywall.st/stock/NYSE/BMNR?blueprint=4603518)
ATR is 10.9%, which is very volatile for a book this size. The holding file is
still the placeholder ("NEW position — screen compliance…").

## Suggested actions (from YOUR rules, rules.md)

- **VALUATION_RICH fired -> NOW**: HOLD, do not add.
- **VOL_THROTTLE fired -> NOW (ATR 7.0%), BMNR (ATR 10.9%)**: size down / de-risk note.
- **DRAWDOWN_REVIEW (20%) — NOT fired, NOW at −19.3%.** It is one bad day away.
- **review_cadence_days (90) exceeded -> NOW** (last_review 2026-06-15): re-underwrite.
- **COMPLIANCE_GATE — does not fire** because it reads only the recorded
  `status: compliant`. The pre-check FAIL (BMNR) and the staleness (both) are
  on you to resolve.
- **TRAIL_STOP** — both prices are below their stops, but this is exempt for `core`.

*If you execute anything from this report, run `/apply-trade` so the holdings
files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $92.80 | +28.9% | growth_5y 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $13.88 | n/m | defaults (5% / 2.5% / 10%). The model does not fit a crypto treasury |

## New ideas

`watchlist.md` is still empty, so recommend.py's `ideas` array is empty and
there are **0 BUY-CANDIDATEs**. No setup card has been flipped to `status: planned`.
All 91 cards are `draft`.

## Draft setups — 50 leads, 28 new DRAFT cards

5 leads clear to LEAD tier. The other 45 are RESEARCH, capped by the
asymmetry or catalyst-horizon gate. All are Shariah UNVERIFIED, EDGE is not
supplied, and every level below is a formula output to review. **None of
these are buys.**

| Ticker | Verdict | Entry / target / stop (formula) | R:R | Catalyst |
|---|---|---|---|---|
| AVGO | RESEARCH — DRAFT awaiting your review | ~312.34 / 493.43 / 307.38 | 17.4:1 | earnings 2026-12-09 (10d — gap plan needed) |
| SNX | RESEARCH — DRAFT awaiting your review | ~225.47 / 298.24 / 224.82 | 12.2:1 | earnings 2027-01-07 |
| KLAC | RESEARCH — DRAFT (new) | ~140.86 / 254.59 / 136.93 | 20.0:1 | earnings 2027-01-28 |
| APH | RESEARCH — DRAFT awaiting your review | ~75.14 / 89.88 / 71.27 | 3.8:1 | earnings 2027-01-27 |
| RCL | RESEARCH — DRAFT awaiting your review | ~315.35 / 350.78 / 304.15 | 3.2:1 | earnings 2027-01-26 |

Caveat: R:R of 12–20:1 comes from very tight formula stops (1–3% below
entry). Treat those ratios as artifacts of stop placement, not as edge.
RCL (cruise operator: alcohol and casino revenue) needs a careful
business-activity screen. PLTR's open government/defense question carries over.
The full list is in `leads.md`. The new cards are in `setups/` (`status: draft`).

## Follow-ups (prioritized)

1. Re-screen **BMNR** in Zoya/Musaffa on the business-activity question. Update `shariah` in `holdings/bmnr.md`.
2. Re-screen **NOW** (stale since 2026-06-09) and refresh its recorded `pe`.
3. Re-underwrite **NOW** against your own mind-changer (cRPO guided to 18.5%) before the 2027-01-27 print. Fill `initial_stop`, `invalidation`, `pre_mortem`, `last_review`.
4. Fill in `holdings/bmnr.md` (thesis, stop, invalidation), or decide the position doesn't merit one.
5. Optional: add names to `watchlist.md`, and review/flip draft cards you actually want to trade.

Not financial advice. Shariah status must be verified in Zoya/Musaffa.
Institutional process raises decision quality; it does not guarantee returns.
