# Portfolio Assessment — 2026-12-19

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 167-name raw pool, top 50 kept) →
`scaffold.py --all-leads` (24 new DRAFT setup cards; 26 existing cards left
unchanged) → `prices.py` / `shariah.py` / `dcf.py` / `signals.py` /
`verdict.py` / `recommend.py` / `journal.py` — all live, no data gaps.
Still no `transactions.csv` / `journal.csv` (0 closed trades logged — the
discipline guard stays dormant).

**Since the last report (2026-08-19, four months ago):** no trades recorded
in `holdings/`. Both positions have swung from gains to losses: the book
went from **+15.3% (+$146)** to **−28.8% (−$276)**.

## Verdicts (lead with this)

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −30.9% vs cost; VALUATION_RICH
also still active on the *recorded* P/E ~119). Live price **$79.49** vs.
$114.97 cost basis.

| PM-grade record (recommend.py, live) | |
|---|---|
| Conviction | LOW — no reward:risk or stated edge (`variant_view`, `initial_stop`, `target_price`, `invalidation` still null) |
| Shariah | **REVIEW** — recorded compliant, but screened 2026-06-09, now >100 days old (stale) |
| DCF intrinsic value | $119.65 vs $79.49 → +50.5% (growth_5y 18% — an assumption the market is currently rejecting) |
| Trailing stop (chandelier) | **$82.62 — price is ~3.8% BELOW it** |
| 6m momentum (skip last month) | −2.6% |
| 52-week range | Price is **below the recorded 52w low ($81.24)** — the recorded range in the holding file is stale |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | thesis_broken: true, a fresh Shariah screen, or your own stop/invalidation being set |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Live price **$12.67**,
**−17.9%** vs. the $15.43 cost basis.

| PM-grade record (recommend.py, live) | |
|---|---|
| Conviction | LOW — holding file has no thesis, stop, target or pre-mortem |
| Shariah (recorded) | **REVIEW** — recorded compliant (2026-07-07), now stale (>100 days) |
| Shariah (mechanical pre-check, this run) | **FAIL** — industry `Capital Markets`; core business fails screen (2nd consecutive run) |
| DCF intrinsic value | −$6.53 — not meaningful; the cash-flow model does not fit an ETH-treasury business |
| Trailing stop (chandelier) | **$13.04 — price is ~2.9% BELOW it** |
| 6m momentum (skip last month) | −2.5% |
| Volatility | ATR 8.78% — vol throttle says size down |
| Would buy today? | Mechanically "yes" — but that check reads only the recorded Shariah field, not the pre-check fail |

- **Both holdings are below their chandelier trailing stops.** TRAIL_STOP
  does **not** fire because both are tagged `trade_type: core`, which exempts
  them from the technical stop rule. If you meant either to be governed by a
  stop, that exemption is why nothing triggered.
- Portfolio notes: only 2 holdings — concentration rules muted. `BMNR ATR
  8.78% — size down per vol throttle`.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| NOW | $79.49 | 7 | $114.97 | $556.43 | −30.9% | 81.5% |
| BMNR | $12.67 | 10 | $15.43 | $126.70 | −17.9% | 18.5% |

**Total value: $683.13** | Cost: $959.09 | **Total return: −28.8%** (−$275.96 unrealised)

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale.** NOW (2026-06-09) and BMNR
   (2026-07-07) are both past the freshness window — re-screen both in
   Zoya/Musaffa.
2. **[Mandate — 2nd run, unresolved] BMNR business-activity pre-check FAILS**
   (`Capital Markets`). The company remains an ETH treasury vehicle: 6.11M
   ETH, ~5.23M of it staked, ~$9.5B total holdings as of Dec 14, funding
   buybacks and 9.5% Series A preferred (BMNP) dividends. That profile is
   exactly what a business-activity screen is built to examine. Per Gate 1 a
   confirmed fail is an absolute SELL regardless of P/L.
   [Finviz/PR](https://finviz.com/news/433139/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6109-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)
3. **[Drawdown / NOW] −30.9% vs cost — DRAWDOWN_REVIEW fired.** Price is
   below the trailing stop and below the recorded 52-week low. Coverage
   attributes the 2026 slide to AI-disruption fears for enterprise software,
   a late-October bookings slowdown that produced what Benzinga called the
   worst day in company history, and analyst downgrades (UBS to neutral, $100
   target). It fell another 5.5% on Dec 11; the stock is reported down ~50%
   YTD. [Trefis](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14) ·
   [Benzinga](https://www.benzinga.com/node/62702000) ·
   [Nasdaq](https://www.nasdaq.com/articles/why-servicenow-plunged-today)
4. **[Drawdown / BMNR] −17.9% and below its trailing stop.** Shares were
   down ~63% YTD as of ~Dec 10 before an 11.7% bounce on Dec 17; total
   holdings fell from $11.8B (mid-Nov) to $9.5B as ETH dropped (~$1,478/ETH
   on Dec 14). The company bought back ~10.3M shares at ~$11.81 that week.
   [Unusual Whales](https://unusualwhales.com/news/bitmine-immersion-bmnr-stock-jumps-2026-12-17) ·
   [Simply Wall St](https://simplywall.st/stock/NYSE/BMNR?blueprint=4894994)
5. **[Data hygiene / NOW]** The holding file's `last_price`, `week52_low`,
   `pe` and `catalyst` (still "Q2 FY2026 earnings") are months old; the
   VALUATION_RICH verdict is firing off a June P/E. Update before relying on
   the valuation rule.

## Per-holding read

### NOW — ServiceNow, Inc
**Case to keep:** DCF (at your recorded 18% growth assumption) puts intrinsic
value at $119.65, +50% above price; the Q4 2025 report showed subscription
revenue +21% YoY; the business is profitable with low debt (ratio pre-check
clean: debt 2.9%, liquid 7.6%). If the thesis is "durable subscription
grower", the drawdown may be sentiment rather than fundamentals.
[ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results-Board-of-Directors-Authorizes-Additional-5B-for-Share-Repurchase-Program/default.aspx)

**Case to cut/trim:** your own "what would change my mind" names
"subscription growth decelerating meaningfully" — the October bookings
slowdown is close to that trigger, and you should check whether the Q3 2026
print actually broke it. Price is below its trailing stop and 52-week low,
momentum negative, and the position is 81.5% of the book with no stop or
invalidation ever written down.

**Catalyst:** Q4 2026 earnings — date not yet announced (last year's was
Jan 28), so likely late Jan 2027, ~40 days out. That is a binary gap event
for an 81%-weight position.

### BMNR — Bitmine Immersion Technologies
**Case to keep:** Trading near/below what the company itself is paying in
buybacks (~$11.81); large staked-ETH base generating yield; Dec 17 bounce.

**Case to cut:** Unresolved Shariah business-activity question (two runs
now), stale recorded screen, below trailing stop, very high volatility
(ATR ~8.8%), and the price is essentially a leveraged ETH proxy. Holding
file still has no thesis, stop or pre-mortem — five months after entry.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> NOW**: REVIEW — re-underwrite "would I buy this
  here today?" (recommend.py says no).
- **VALUATION_RICH fired -> NOW**: HOLD, do not add (on a stale recorded P/E).
- **COMPLIANCE / staleness**: both recorded screens are stale — recommend.py
  marks Shariah `REVIEW` on both. Re-screen before adding to either.
- **TRAIL_STOP -> both**: price below chandelier for **both**, but the rule
  does NOT fire because `trade_type: core` exempts them.
- **VOL_THROTTLE -> BMNR**: ATR 8.78% — size down.

*If you execute anything from this report, run `/apply-trade` so holdings
files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic value | Price | Upside/(downside) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $79.49 | +50.5% | growth_5y 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $12.67 | n/m (model does not fit) | growth_5y 5% (default), terminal 2.5%, discount 10% |

## New ideas (watchlist.md)

`watchlist.md` is still empty; `recommend.py` returned **0 ideas and 0
BUY-CANDIDATEs** (no card in `setups/` is `planned` — all 87 are `draft`).

## Draft & planned setups — 50 leads, 24 new DRAFT cards

37 of 50 leads clear to LEAD tier; 13 are capped at RESEARCH (asymmetry or
catalyst-horizon gate). New DRAFT cards this run: AAPL, AEM, ALNY, AMAT,
ASML, BBY, BKR, DGII, DIOD, EXPE, FN, FRO, FSLR, FTI, HSY, KLAC, NXT, PENG,
PSX, SANM, STLD, UI, VIAV, VLO. **Every card is unreviewed and Shariah
UNVERIFIED — proposals to review, never buys.** Every level is a formula
output; approval = edit what you disagree with, then set `status: planned`.

Top leads by rank (verdict `RESEARCH — DRAFT awaiting your review`):

| Ticker | Tier | R:R | Entry / target / stop | Catalyst |
|---|---|---|---|---|
| STLD | LEAD | 10.9:1 | 214.01 / 287.26 / 207.29 | earnings 2027-01-27 |
| AEM | LEAD | 17.9:1 | 167.26 / 242.14 / 163.06 | earnings 2027-02-11 |
| AGI | LEAD | 13.7:1 | 27.68 / 40.05 / 26.78 | earnings 2027-02-17 |
| BKR | LEAD | 7.8:1 | 47.20 / 62.97 / 45.19 | earnings 2027-01-25 |
| KGC | LEAD | 13.6:1 | 18.40 / 27.23 / 17.75 | earnings 2027-02-17 |
| GOOGL | LEAD | 8.0:1 | 282.49 / 391.20 / 268.83 | earnings 2027-02-03 |
| LRCX | LEAD | 7.7:1 | 197.18 / 341.01 / 178.46 | earnings 2027-01-27 |
| ALNY | LEAD | 7.0:1 | 172.37 / 247.11 / 161.61 | earnings 2027-02-11 |
| PENG | LEAD | 5.4:1 | 43.42 / 80.48 / 36.53 | earnings 2027-01-05 |
| AMAT | LEAD | 8.0:1 | 328.26 / 553.33 / 300.11 | earnings 2027-02-11 |

**Caveats on these numbers:**
- **Degenerate R:R values.** HSY, DINO, EXPE and AAPL show stops within
  ~0.1–0.7% of entry (DINO's stop *equals* entry), producing capped 20:1 /
  inflated ratios. Those are formula artefacts, not real asymmetry — the
  stop needs re-setting before the R:R means anything.
- Discovery R:R uses the 52w-high structure target; the scaffolded cards use
  much nearer T1/T2 targets (e.g. STLD card T1 $224.09, not $287.26).
- Recurring compliance questions: **PLTR** (government/defense), the
  precious-metals cluster (**AEM, AGI, KGC, CDE, AU**), refiners/energy
  (**VLO, PSX, DINO**) and **EXPE** (travel bookings incl. alcohol/casino
  inventory) — screen the business activity, not just ratios.

Full list in `leads.md`.

## Follow-ups (priority order)

1. **[Urgent] NOW: write a stop and invalidation, or decide the drawdown
   doesn't matter** — 81.5% of the book, −30.9%, below its trailing stop,
   with Q4 earnings ~late Jan 2027 as a gap event. Check whether the
   October bookings slowdown trips your own "growth decelerating" trigger.
2. **[Mandate] Re-screen BMNR and NOW in Zoya/Musaffa** — both stale; BMNR's
   business-activity question is now unresolved for two runs.
3. **[Housekeeping] Refresh NOW holding file** (`last_price`, `week52_*`,
   `pe`, `catalyst`) and fill BMNR's PM fields.
4. **[Housekeeping] 24 new DRAFT cards** (87 total, none planned).
5. **[Infrastructure — still open]** No ledger — log the FIG sale and BMNR
   buy via `/apply-trade` to unlock the journal/discipline guard.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical ratio/business-activity pre-check, neither a
fatwa — verify independently in Zoya/Musaffa before acting.

Sources:
- [What Just Happened To NOW Stock? — Trefis (2026-12-14)](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)
- [ServiceNow worst day / bookings slowdown — Benzinga](https://www.benzinga.com/node/62702000)
- [Why ServiceNow Plunged Today — Nasdaq](https://www.nasdaq.com/articles/why-servicenow-plunged-today)
- [ServiceNow Q4/FY2025 results — ServiceNow IR](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Fourth-Quarter-and-Full-Year-2025-Financial-Results-Board-of-Directors-Authorizes-Additional-5B-for-Share-Repurchase-Program/default.aspx)
- [BMNR ETH holdings reach 6.109M tokens, $9.5B total — Finviz](https://finviz.com/news/433139/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6109-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)
- [BitMine Immersion stock jumps — Unusual Whales (2026-12-17)](https://unusualwhales.com/news/bitmine-immersion-bmnr-stock-jumps-2026-12-17)
- [BMNR — Simply Wall St](https://simplywall.st/stock/NYSE/BMNR?blueprint=4894994)
