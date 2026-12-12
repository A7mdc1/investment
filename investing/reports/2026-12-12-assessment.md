# Portfolio Assessment — 2026-12-12

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify in
Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 169-name raw pool; 80 dropped on the Shariah
ratio/business knockout, 3 on the liquidity floor; top 50 kept) →
`scaffold.py --all-leads` (29 new DRAFT cards; 21 existing cards left
unchanged) → `prices.py` / `shariah.py` / `dcf.py` / `signals.py` /
`verdict.py` / `recommend.py` — all live, no data gaps. Prices are the
**2026-12-11 (Friday) close**. Still no `transactions.csv`, so `journal.py`
and the discipline guard have nothing to read.

**Since the last report (2026-08-19, ~4 months ago):** no trades recorded.
The book went from **$1,105.51 (+15.3%) to $641.95 (−33.1% vs cost)**. Both
holdings flipped from HOLD to **REVIEW**, and both Shariah screens are now
stale.

## Verdicts (lead with this)

These are YOUR rules (rules.md) resolving mechanically — not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −34.3% vs cost; VALUATION_RICH
also fired → HOLD/do not add, outranked by REVIEW). Price **$75.55**, a fresh
52-week low (52w range $75.48–$174.93), −26.5% over the last month.

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — `conviction_why`: missing reward:risk / stated thesis edge (conviction, variant_view, stop, target still `null` in the holding file) |
| Shariah | REVIEW — recorded compliant, but screened 2026-06-09 (>100 days) → re-screen |
| Target / method | $119.65, DCF intrinsic value (+58.4%) — see DCF assumptions below |
| Trailing stop (chandelier) | $90.77 — **price is ~16.8% BELOW it** |
| 6m momentum (skip last month) | +0.6% |
| Time horizon | core (exempt from the TRAIL_STOP rule) |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | A written re-underwrite (thesis_broken / conviction / stop), or the Shariah screen flipping |

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −26.7% vs cost). Price
**$11.31**, near its 52-week low (52w range $11.03–$38.77), −41.2% over the
last month.

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — no thesis, stop, or target recorded in `holdings/bmnr.md` |
| Shariah (recorded) | REVIEW — broker_app compliant, screened 2026-07-07 (>100 days) → re-screen |
| Shariah (ratio pre-check, this run) | **FAIL — 2nd consecutive run**: industry `Capital Markets` → core business fails screen |
| DCF | −$6.53 intrinsic (not meaningful — model doesn't fit a crypto treasury; see DCF caveat) |
| Trailing stop (chandelier) | $15.87 — **price is ~28.7% BELOW it** |
| 6m momentum (skip last month) | +19.4% (the last month's −41% is excluded by design) |
| Would buy today? | **No** |
| What changes verdict | The Zoya/Musaffa business-activity re-screen (either direction) |

- `verdict.py` note: only 2 holdings — concentration rules muted until ≥4 names.
- `portfolio_notes`: **BMNR ATR 10.55% — size down per vol throttle** (VOL_THROTTLE, threshold 6%).

## Snapshot (live, 2026-12-11 close)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $11.31 | 10 | $15.43 | $113.10 | −26.7% | 17.6% |
| NOW | $75.55 | 7 | $114.97 | $528.85 | −34.3% | 82.4% |

**Total value: $641.95** | Cost: $959.09 | **Total return: −33.1%** (−$317.14 unrealised)

Context: the Shariah benchmark SPUS is −9.2% over the past month and closed at
$52.42 (52w range $46.26–$61.36); ETH-USD is $1,463 (−13% over the month,
52w high $3,398). Both holdings have fallen far more than the benchmark.

## Action flags (priority order)

1. **[Mandate] BMNR — ratio pre-check FAILS for the 2nd run running, and the
   recorded screen is now stale.** Last report raised this; nothing on file has
   changed since. The business profile hasn't changed either: BMNR describes
   itself as an ETH treasury (6.10M ETH, ~4.99% of supply; 5.23M ETH staked) and
   has declared 13 cash dividends on its 9.50% Series A Perpetual Preferred
   (BMNP). Yield off a financial-asset treasury funded partly with fixed-rate
   preferred is exactly what a business-activity screen checks. Under Gate 1 a
   confirmed fail is a hard SELL, regardless of the loss. **COMPLIANCE_GATE
   still won't fire on its own** — it reads only the recorded field, so the
   re-screen is on you.
   [Finviz / company release, 2026-12-07](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion) ·
   [Yellow.com release copy](https://yellow.com/press-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-10-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-9-5-billion)
2. **[Mandate] NOW — Shariah screen stale** (2026-06-09, >1 quarter). The ratio
   pre-check is clean (debt 3.1%, liquid 8.0%), but COMPLIANCE_SCREEN says
   re-screen before any add.
3. **[Drawdown] NOW −34.3%, BMNR −26.7% vs cost** — DRAWDOWN_REVIEW
   (threshold 20%) fired on both. The rule asks for a written thesis check,
   not a sale.
4. **[Stops] Both prices are well below their chandelier trailing stops**
   (NOW −16.8%, BMNR −28.7%). TRAIL_STOP doesn't fire because both are
   `trade_type: core`. Neither holding file has an `initial_stop`, so no
   defensive level was ever set.
5. **[Volatility] BMNR daily ATR 10.55%** — VOL_THROTTLE note: size down.
6. **[Valuation / NOW]** P/E ~119 is the *recorded* figure from June and is
   stale at today's price. VALUATION_RICH still fires off it. Update `pe:` or
   remove it so the rule reads current data.

## Per-holding read

### NOW — ServiceNow, Inc
**What happened:** NOW fell **26.9% on 2026-10-29**, the day after its Q3
call. It fell another 6.5% on 2026-11-17 with no filing behind the move, and
ended at a fresh 52-week low this week. The stock is down roughly half from
its December 2025 high.
[Trefis, 2026-11-18](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18) ·
[Journalarta, 2026-12-03](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/) ·
[Money365](https://www.money365.market/news/latest/servicenow-shares-down-49-over-one-year-after-another-weak-10152ad0) ·
[Finimize](https://finimize.com/content/now-asset-snapshot)

**Case to keep:** The DCF (18% 5y growth, 10% discount) puts intrinsic value
at $119.65, +58% above the price. That holds only if growth stays near the
recorded ~21%. The ratio screen is clean. The next catalyst is **Q4 earnings
on ~2027-01-27** (Yahoo calendar; consensus EPS ~$1.07), 46 days out and
inside the 60-day catalyst horizon.

**Case to cut or trim:** The holding file's own "what would change my mind"
is "subscription growth decelerating meaningfully below ~21–22%, or a
guidance cut". A one-day −27% post-earnings drop is the kind of event that
may have tripped that. **Check the Q3 print against your written
invalidation**. This run didn't verify the specific guidance numbers, so
read the Q3 release yourself. The position is 82% of the book, has no stop,
and is below its trailing stop, and January earnings are a binary gap risk
on most of your capital.

**Verdict: REVIEW.** Re-underwrite before the January print: fill in
`conviction`, `initial_stop`, and `invalidation`, and set `thesis_broken`.

### BMNR — Bitmine Immersion Technologies, Inc
**What happened:** BMNR is down 41% in a month, following ETH, which trades
at ~$1,451–1,463. Executive Chairman Tom Lee blamed recent crypto selling on
a 2026-12-02 joint statement from major tech companies urging adoption of
post-quantum cryptography. Its total crypto + cash + marketable-securities
holdings are now $9.5B, down from $11.4–11.6B in August.
[Finviz / company release](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion) ·
[EdgeX](https://pro.edgex.exchange/en-US/news/article/bitmine-9-5b-holdings-eth-supply-goal)

**Case to keep:** It is still accumulating ETH (approaching its 5%-of-supply
goal) and staking most of it. The price is a leveraged ETH proxy, so an ETH
recovery would carry it. The next earnings date is ~2027-01-12 (Yahoo).

**Case to exit or trim:** The compliance question comes first (Flag #1), and
it is independent of price. The holding file has no thesis, stop, or target.
ATR is above 10%/day, and the price is 29% below its trailing stop.

**Verdict: REVIEW — resolve the business-activity screen first.**

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> NOW, BMNR**: REVIEW the thesis. Your pre-set
  action is a written re-underwrite, not an automatic sale.
- **COMPLIANCE_SCREEN fired -> NOW, BMNR**: the screens are more than a
  quarter old → REVIEW and re-screen before any add.
- **VALUATION_RICH fired -> NOW**: HOLD, do not add (based on a stale P/E).
- **VOL_THROTTLE fired -> BMNR**: ATR 10.55% > 6% → size down.
- **COMPLIANCE_GATE did not fire -> BMNR**: the recorded status is still
  `compliant`, even though the pre-check fails.
- **TRAIL_STOP did not fire**: both are `core` and exempt, even though both
  are below their chandelier levels.

*If you execute anything from this report, run `/apply-trade` so holdings
files and the ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic value | Price | Upside/(downside) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $75.55 | +58.4% | growth_5y 18%, terminal 3%, discount 10% (from holding file) |
| BMNR | −$6.53 | $11.31 | n/m | growth_5y 5% default, terminal 2.5%, discount 10% — not meaningful for a crypto treasury; treat as a data gap |

The NOW upside depends on the 18% growth input. If the Q3 reset lowered
forward growth, lower `growth_5y` in the holding file and re-run.

## New ideas (watchlist.md)

`watchlist.md` is still **empty**, so `recommend.py`'s `ideas` array returned
**0 names and 0 BUY-CANDIDATEs**. None of the 92 cards in `setups/` is
`planned` or `live`; all are `draft`.

## Draft & planned setups — 50 leads, 29 new DRAFT cards

**Every row below is a LEAD or a DRAFT proposal: Shariah UNVERIFIED, EDGE not
supplied, never a buy.** A draft can never become BUY-CANDIDATE until you
review it, edit it, set `status: planned`, and record a Zoya/Musaffa screen
on the card.

Verdict line for every draft card:
`RESEARCH — DRAFT awaiting your review (set status: planned to approve)`

22 of 50 leads clear to LEAD tier; the other 28 are capped at RESEARCH by the
asymmetry or catalyst gates.

| Ticker | Card | Discovery R:R | Entry / target / stop (discovery estimate) | Catalyst |
|---|---|---|---|---|
| JBL | new | 20.0:1 | 233.01 / 358.63 / 229.19 | earnings 2026-12-16 |
| SNX | existing | 14.5:1 | 219.36 / 298.04 / 214.02 | earnings 2027-01-07 |
| BKR | new | 13.7:1 | 46.39 / 62.00 / 45.25 | earnings 2027-01-25 |
| KLAC | new | 12.5:1 | 142.10 / 241.96 / 134.12 | earnings 2027-01-28 |
| NUE | new | 8.3:1 | 251.41 / 287.65 / 248.20 | earnings 2027-01-25 |
| DIOD | new | 15.7:1 | 77.87 / 126.00 / 76.27 | earnings 2027-02-09 |
| TER | existing | 17.1:1 | 225.77 / 421.66 / 214.28 | earnings 2027-01-27 |
| STX | existing | 14.5:1 | 509.54 / 961.63 / 478.37 | earnings 2027-01-26 |
| SIMO | existing | 20.0:1 | 149.35 / 287.66 / 147.51 | earnings 2027-02-02 |
| APH | existing | 7.7:1 | 74.54 / 89.92 / 72.95 | earnings 2027-01-27 |
| RDDT | new | 14.5:1 | 94.78 / 144.99 / 91.32 | earnings 2027-02-04 |
| TXN | new | 7.1:1 | 275.85 / 330.76 / 270.85 | earnings 2027-01-26 |
| TSEM | new | 20.0:1 | 128.85 / 251.76 / 127.11 | earnings 2027-02-10 |
| ALAB | existing | 16.4:1 | 187.07 / 408.61 / 173.59 | earnings 2027-02-09 |
| LLY | new | 5.4:1 | 1374.86 / 1475.17 / 1364.55 | earnings 2027-02-03 |
| MU | existing | 3.9:1 | 756.75 / 1254.98 / 630.01 | earnings 2026-12-17 |
| FN | new | 7.3:1 | 332.90 / 616.73 / 294.28 | earnings 2027-02-01 |
| WDC | existing | 7.4:1 | 303.89 / 551.18 / 270.43 | earnings 2027-01-28 |
| UI | new | 4.9:1 | 729.36 / 1069.62 / 660.04 | earnings 2027-02-05 |
| SANM | new | 5.8:1 | 159.02 / 270.81 / 139.72 | earnings 2027-02-01 |
| VIAV | new | 5.6:1 | 31.38 / 56.95 / 26.82 | earnings 2027-02-03 |
| COHR | new | 3.5:1 | 255.83 / 440.33 / 202.64 | earnings 2027-02-03 |

**Caveats on these numbers (paired risk):**
- **Many discovery R:R figures are stop artifacts**, not edge. A chandelier
  stop sitting 1–2% below entry plus a 52-week-high "structure" target
  produces 15–20:1. JBL's own draft card shows this: its stop is $229.19, just
  $3.82 below entry, and the card's T1/T2 targets are only $238.74/$244.47,
  not the $358.63 in leads.md. Review the stop logic on each card before
  trusting the asymmetry.
- **The market is risk-off.** SPUS is −9% in a month, and several names on
  the list are high-beta semis and hardware. Tight stops in a volatile tape
  often get hit by noise.
- **JBL (12-16) and MU (12-17) report within a week.** Their cards default to
  `earnings_plan: exit_before`. Holding through the print would use the 25%
  gap assumption in sizing.
- **New draft cards this run:** AAPL, AEM, ALNY, ANET, ASND, BBY, BKR, COHR,
  DDOG, DIOD, EXPE, FN, HST, JBL, KEYS, KLAC, LLY, NTAP, NUE, OOMA, PSX, RDDT,
  SANM, SMTC, TSEM, TXN, UI, VIAV, VLO. All carry `shariah: unverified` with
  a "business OK, ratios OK" pre-check comment. That is a heads-up only.
  Names like HST (a REIT) and PSX/VLO (refiners) still need a full
  business-activity screen.
- **PLTR** carries over as RESEARCH (R:R 2.4:1). Its government/defense
  business-activity question is still open.

## Follow-ups (prioritized)

1. **Re-screen BMNR in Zoya/Musaffa** on business activity (ETH treasury +
   staking + preferred dividends). Record the result in `holdings/bmnr.md`.
   A fail means SELL under Gate 1.
2. **Re-underwrite NOW before ~2027-01-27 earnings.** Check the Q3 print
   against your written invalidation. Fill in `conviction`, `initial_stop`,
   `invalidation`, and `pre_mortem`, and set `thesis_broken` if it applies.
   It is 82% of the book.
3. **Re-screen NOW** (screen is stale) and update the stale `pe:`,
   `last_price`, and `week52_*` fields in `holdings/now-servicenow.md`.
4. Decide whether `trade_type: core` (which exempts both holdings from
   TRAIL_STOP) still matches how you actually hold them.
5. Optional: review 2–3 LEAD drafts with near-term catalysts (SNX 01-07; the
   late-January semis). Fix their stops, flip them to `planned` only if you
   agree, and screen them.
6. Once you trade, run `/apply-trade` so `transactions.csv` and `journal.csv`
   start feeding the discipline guard and expectancy report.

---
Not financial advice. Most retail short-term traders lose money net of costs.
Verify every Shariah status in Zoya/Musaffa — the pre-check is not a fatwa.
