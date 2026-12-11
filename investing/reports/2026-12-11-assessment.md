# Portfolio Assessment — 2026-12-11

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify
independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 169-name raw pool, 77 dropped on the Shariah
ratio/business pre-check, 3 on liquidity, top 50 kept) → `scaffold.py
--all-leads` (29 new DRAFT cards; 21 existing cards left unchanged) →
`prices.py` / `shariah.py` / `dcf.py` / `signals.py` / `verdict.py` /
`recommend.py` — all live, no data gaps. Yahoo intermittently returned 429 /
invalid-crumb errors, so the earnings calendar lookup for holdings failed
(dates below come from web research instead). Still no `transactions.csv`, so
the discipline guard stays dormant.

**Since the last report (2026-08-19), ~4 months passed with no run and the
book has fallen sharply:** value **$653.69** vs. **$959.09** cost
(**−31.8%**, −$305.40 unrealised), down from $1,105.51 (+15.3%) at the last
report. No trades are recorded in the holding files since then.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically, not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −32.8% vs cost, more than the
20% threshold; VALUATION_RICH also fires (HOLD, do not add) on the *recorded*
P/E 119, which is now stale). Price **$77.22** vs. $114.97 cost.

| PM-grade record (recommend.py, mechanical proxies) | |
|---|---|
| Conviction | LOW — no reward:risk or stated edge on file |
| Shariah | **REVIEW** — recorded compliant, but the screen (2026-06-09) is now >100 days old (stale). Ratio pre-check clean (debt 3%, liquid 7.8%) |
| DCF target | $119.65 (+54.9%) — assumes 18% 5y growth, which the market is now questioning |
| Trailing stop (chandelier) | $90.99 — **price is already ~15% below it** (exempt as `trade_type: core`) |
| 6m momentum (skip last month) | +0.6% |
| Would buy today? | **No** (recommend.py: stale Shariah screen) |
| What changes verdict | Your re-underwrite of the thesis (set `thesis_broken` or a fresh `last_review`) and a fresh Shariah screen |

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −26.7% vs cost). Price
**$11.31** vs. $15.43 cost.

| PM-grade record (recommend.py, mechanical proxies) | |
|---|---|
| Conviction | LOW — holding file has no thesis, stop, target, or pre-mortem |
| Shariah (recorded) | **REVIEW** — compliant per broker app 2026-07-07, now stale (>100 days) |
| Shariah (ratio pre-check) | **FAIL** — industry `Capital Markets`, core business fails screen (unresolved since last report) |
| DCF | −$6.53 intrinsic — not meaningful for an ETH-treasury company (data gap, not a valuation call) |
| Trailing stop (chandelier) | $15.87 — **price is ~29% below it** (exempt as `trade_type: core`) |
| 6m momentum | +19.4% (skips the last month, so it misses the Nov–Dec slide) |
| Would buy today? | **No** |
| Vol note | ATR 10.55% of price — above the 6% `vol_throttle_atr_pct`; size down per your vol throttle |

- Portfolio note: only 2 holdings, so concentration rules stay muted until there are ≥ 4 names. NOW is 82.7% of the book.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| NOW | $77.22 | 7 | $114.97 | $540.54 | −32.8% | 82.7% |
| BMNR | $11.31 | 10 | $15.43 | $113.15 | −26.7% | 17.3% |

**Total value: $653.69** | Cost: $959.09 | **Total return: −31.8%**

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale.** NOW (screened 2026-06-09) and
   BMNR (2026-07-07) are past the ~1-quarter freshness window. Re-screen both
   in Zoya/Musaffa.
2. **[Mandate, carried over] BMNR business-activity question is still open.**
   The pre-check still classifies it as `Capital Markets`. Per Gate 1, a
   confirmed fail would be an absolute SELL regardless of P/L. This has now
   sat unresolved for 2 runs.
3. **[Drawdown] DRAWDOWN_REVIEW fired on both positions.** That is your own
   pre-set cue to re-underwrite each thesis.
4. **[Range / NOW] Price is below the recorded 52-week low ($81.24).** It
   could be value or a falling knife. The weekly closes show the decline
   continuing: $159 (Oct 19 week) → $105 → $88 → $84 → $77.
5. **[Housekeeping] Both holding files have stale fields.** NOW's recorded
   `last_price` 106.40, `pe` 119 and `week52_low` 81.24 are out of date.
   BMNR still has no PM-grade fields at all.

## Per-holding read

### NOW — ServiceNow
**What happened:** Q3 FY26 earnings on Oct 28–29. Revenue beat, but adjusted
EPS was $1.00 vs. $1.02 consensus. Q4 revenue guidance of $4.25–4.26B came in
below the ~$4.36B consensus, and guided cRPO growth slowed to ~18.5% from
20.5%. The stock had its **worst day on record (−27%)** and fell ~31% over
the two days. Coverage tied the move to renewed "AI disruption of SaaS" fears.
[CNBC](https://www.cnbc.com/2026/10/29/servicenow-now-earnings-q3-2026.html) ·
[Motley Fool](https://www.fool.com/coverage/market-movers/2026/10/30/why-servicenow-stock-plunged-this-week/) ·
[Investing.com](https://in.investing.com/news/earnings/servicenow-shares-sink-on-earnings-miss-weak-q4-revenue-outlook-5661680)

**Case to keep:** Full-year subscription guidance was nudged *up* to
$15.78–15.79B, and the AI contract-value target was raised to $1.7B
([8-K](https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm)).
At the same growth inputs, the DCF now shows +55% upside instead of a 6.6%
premium. The multiple has compressed a lot.

**Case to trim/exit:** Your own recorded "What would change my mind" is
*"subscription growth decelerating meaningfully below current ~21-22% YoY, or
a guidance cut."* cRPO decelerating to ~18.5% plus a below-consensus Q4
guide is at least close to that trigger. Decide whether it counts. Price has
also kept falling for six weeks after the print, and the position is 83% of
the book.

Next catalyst: Q4 FY26 earnings, expected late January 2027 (not confirmed in
this run's data — check NOW IR).

### BMNR — Bitmine Immersion Technologies
**What happened:** ETH fell to ~$1,450. In its Dec 7 update, Bitmine reported
total crypto + cash of $9.5B, down from $11.1B in late November, a ~$12.4B
paper loss on its ETH, and 6.10M ETH held with ~86% staked. It also declared
a $0.01 common dividend. The stock is down ~66% over 12 months and hit a
52-week low around Dec 8.
[Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/bitmine-purchases-more-ethereum-despite-142000290.html) ·
[Investing.com](https://www.investing.com/equities/bitmine-immersion-tech) ·
[Bitmine on X](https://x.com/BitMNR/status/2129992237844926822)

**Case to keep:** It is still accumulating ETH, and the staking yield
continues. The stock is effectively a leveraged ETH proxy, so a crypto
recovery would flow through.

**Case to exit:** The Shariah business-activity question is unresolved, and
a confirmed fail is a hard SELL on its own. There is no written thesis, stop,
or invalidation to judge this drawdown against. Volatility is very high
(ATR ~10.6%/day).

## Suggested actions (from YOUR rules, rules.md)

- **Rule DRAWDOWN_REVIEW fired -> NOW, BMNR**: your pre-set action is to
  REVIEW whether each thesis still holds. The re-underwrite is yours.
- **Rule VALUATION_RICH fired -> NOW**: HOLD, do not add. This runs on the
  stale recorded P/E 119. Motley Fool cites a trailing P/E of ~79 at the end
  of October, so update `pe` in the holding file.
- **Rule VOL_THROTTLE fired -> BMNR**: ATR 10.55% > 6%, so size down.
- **COMPLIANCE_GATE**: the stale screens surface as Shariah REVIEW in
  recommend.py. The BMNR business-activity fail is still not seen by the
  rule, because it only reads the recorded field.
- **TRAIL_STOP**: both prices are below their chandelier stops ($90.99 /
  $15.87), but `trade_type: core` exempts both from this rule. If either were
  tagged `swing`, it would have fired SELL.

*If you execute anything from this report, run `/apply-trade` so holdings
files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Upside/(downside) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $77.22 | +54.9% | growth_5y 18%, terminal 3%, discount 10% — cRPO now guided ~18.5%; the 18% 5-year assumption is the crux |
| BMNR | −$6.53 | $11.31 | n/m | default 5% / 2.5% / 10% — model does not fit an ETH treasury |

## New ideas (watchlist.md)

`watchlist.md` still has no tickers. `recommend.py` returned **0
BUY-CANDIDATEs**, which is expected: all 92 cards in `setups/` are `draft`,
and none are `planned` or screened compliant.

## Draft & planned setups — 50 leads (23 LEAD / 27 RESEARCH), 29 new DRAFT cards

`leads.md` was refreshed. Every card below is a **formula-generated proposal,
unreviewed and Shariah UNVERIFIED — not a buy**. Verdict on every row:
`RESEARCH — DRAFT awaiting your review (set status: planned to approve)`.

LEAD-tier names (passed asymmetry + catalyst-in-window gates):

| Ticker | Card | R:R (discovery) | Entry / Stop / Target | Catalyst |
|---|---|---|---|---|
| JBL | new | 20.0 | 232.47 / 229.21 / 358.02 | earnings 2026-12-16 (5d) |
| SNX | existing | 10.3 | 221.60 / 214.18 / 298.25 | 2027-01-07 (27d) |
| BKR | new | 12.2 | 46.55 / 45.27 / 62.07 | 2027-01-25 (45d) |
| KLAC | new | 11.7 | 142.74 / 134.18 / 242.40 | 2027-01-28 (48d) |
| NUE | new | 8.4 | 251.82 / 248.45 / 287.80 | 2027-01-25 (45d) |
| DIOD | new | 15.8 | 77.59 / 76.27 / 125.96 | 2027-02-09 (60d) |
| TER | existing | 19.9 | 224.35 / 214.54 / 419.38 | 2027-01-27 (47d) |
| STX | existing | 15.1 | 508.25 / 478.37 / 960.34 | 2027-01-26 (46d) |
| SIMO | existing | 20.0 | 148.89 / 147.51 / 287.20 | 2027-02-02 (53d) |
| APH | existing | 7.7 | 74.57 / 72.95 / 89.95 | 2027-01-27 (47d) |
| RDDT | new | 15.5 | 94.55 / 91.32 / 144.76 | 2027-02-04 (55d) |
| ALAB | existing | 16.7 | 186.84 / 173.59 / 408.38 | 2027-02-09 (60d) |
| TXN | new | 6.1 | 279.37 / 270.90 / 330.61 | 2027-01-26 (46d) |
| MU | existing | 3.8 | 761.49 / 630.01 / 1254.51 | 2026-12-17 (6d) |
| AAPL | new | 5.6 | 340.85 / 339.57 / 360.69 | 2027-01-28 (48d) |
| FN | new | 7.0 | 334.62 / 294.28 / 618.44 | 2027-02-01 (52d) |
| WDC | existing | 7.4 | 303.99 / 270.43 / 551.28 | 2027-01-28 (48d) |
| NET | existing | 5.2 | 326.18 / 316.92 / 388.77 | 2027-02-09 (60d) |
| LLY | new | 4.3 | 1385.30 / 1364.55 / 1475.29 | 2027-02-03 (54d) |
| SANM | new | 6.3 | 157.56 / 139.91 / 268.72 | 2027-02-01 (52d) |
| VIAV | new | 5.4 | 31.59 / 26.82 / 57.14 | 2027-02-03 (54d) |
| UI | new | 4.1 | 743.38 / 660.48 / 1082.17 | 2027-02-05 (56d) |
| COHR | new | 3.5 | 255.25 / 202.66 / 440.09 | 2027-02-03 (54d) |

**Caveats on these levels:**
- Several R:R values of 15–20 come from very tight stops: JBL has a stop
  $3.26 under entry with a 3×ATR of $12.55, and SIMO is similar. These are
  formula artefacts, not real asymmetry. The scaffolded cards themselves use
  1.5R/3R targets, which are far more modest.
- JBL and MU report within a week, and the cards default to `exit_before`.
- The recurring flags still apply. **PLTR** has an open government/defense
  business-activity question. The mining/royalty cluster (**AEM, KGC, AGI,
  IAG**) has an open financing-structure question. **VLO, HST, FOX, EXPE,
  RCL** are worth a business screen (HST is a REIT: check interest income and
  leverage).
- The 27 RESEARCH-tier names are listed in `leads.md`.

## Follow-ups (priority order)

1. **[Urgent] Re-underwrite NOW** against your own "what would change my
   mind" line, now that cRPO is guided to ~18.5% with a below-consensus Q4
   guide. Decide whether the thesis still holds, and either update
   `last_review` or set `thesis_broken: true`.
2. **[Urgent] Re-screen BMNR in Zoya/Musaffa** on the business-activity
   question. This is open from the last run, and the screen is now stale too.
3. **[Mandate] Re-screen NOW in Zoya/Musaffa** (stale since 2026-06-09).
4. **[Housekeeping] Update holding files**: NOW `pe` / `last_price` /
   `week52_low`, and BMNR's thesis, stop, and invalidation fields.
5. **[Process] Consider tagging trade_type deliberately.** Under `core`, both
   positions fell well through their chandelier stops with no rule firing
   until the 20% drawdown review. Decide whether that matches your intent.
6. **[Infrastructure — still open]** No ledger yet. Log trades via
   `/apply-trade` to unlock journal.py and the discipline guard.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical pre-check, neither a fatwa — verify
independently in Zoya/Musaffa before acting.

Sources:
- [ServiceNow shares plunge 27% to worst day ever — CNBC](https://www.cnbc.com/2026/10/29/servicenow-now-earnings-q3-2026.html)
- [Why ServiceNow Stock Plunged This Week — Motley Fool](https://www.fool.com/coverage/market-movers/2026/10/30/why-servicenow-stock-plunged-this-week/)
- [ServiceNow Q3 FY26 8-K — SEC](https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm)
- [ServiceNow shares sink on weak cRPO outlook — Investing.com](https://in.investing.com/news/earnings/servicenow-shares-sink-on-earnings-miss-weak-q4-revenue-outlook-5661680)
- [Why Is ServiceNow Stock Falling — Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/why-servicenow-stock-falling-18-120449323.html)
- [Bitmine Purchases More Ethereum Despite Volatility — Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/bitmine-purchases-more-ethereum-despite-142000290.html)
- [Bitmine Immersion Technologies — Investing.com](https://www.investing.com/equities/bitmine-immersion-tech)
- [Bitmine holdings update Dec 7, 2026 — X](https://x.com/BitMNR/status/2129992237844926822)
