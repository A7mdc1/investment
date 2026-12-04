# Portfolio Assessment — 2026-12-04

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, top 50 kept) → `scaffold.py --all-leads`
(**25 new DRAFT cards**; existing cards left unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py` /
`journal.py` — all live. Yahoo returned intermittent HTTP 429 (crumb
rate-limit) but every script completed with data; no gaps.

**Since the last report (2026-08-19, ~3.5 months ago):** no trades recorded.
The book is down sharply: total value **$1,105.51 → $732.43 (-33.7%)**.

## Verdicts (lead with this)

These are YOUR rules (rules.md) resolving mechanically — not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down -24.4% vs cost, past the 20%
threshold; VALUATION_RICH also active: recorded P/E ~119 → hold, do not add).
Live price **$86.94** vs $114.97 cost. Price sits at **4% of its 52-week
range** ($81.24–$239.62).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — missing reward:risk or a stated variant view; cannot self-assess |
| Shariah (recorded) | compliant (broker_app, screened 2026-06-09) — **STALE** (> 1 quarter) |
| Shariah (ratio pre-check, this run) | PASS — debt 2.7%, liquid 7%, business OK |
| DCF intrinsic value | $119.65 vs $86.94 → +37.6% (assumptions below) |
| Trailing stop (chandelier) | $99.35 — **price is ~12.5% BELOW it** (core → TRAIL_STOP exempt) |
| EMA fast | $96.78 (price below) |
| 6m momentum (skip last month) | -3.2% |
| Would buy today? | **No** per recommend.py |
| What changes verdict | Your re-underwrite: a written `invalidation`, `initial_stop`, `target_price`; or a fresh compliance screen |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Live price **$12.37**,
**-19.8%** vs $15.43 cost — just shy of the 20% DRAWDOWN_REVIEW line.
**See Action Flag #1: the unresolved Shariah business-activity question from
the last report is still open, and the recorded screen is now also stale.**

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — no thesis, stop, or target on file |
| Shariah (recorded) | compliant (broker_app, screened 2026-07-07) — **STALE** |
| Shariah (ratio pre-check, this run) | **FAIL** — industry `Capital Markets`; core business fails screen (2nd run in a row) |
| DCF intrinsic value | -$6.53 vs $12.37 — not meaningful (cash-flow model does not fit an ETH-treasury company) |
| Trailing stop (chandelier) | $18.21 — **price is ~32% BELOW it** (core → TRAIL_STOP exempt) |
| EMA fast | $15.42 (price below) |
| 6m momentum (skip last month) | +36.7% (lookback window includes the summer run-up; the last month is excluded) |
| Would buy today? | Mechanically yes — **but that check reads only the recorded Shariah field and ignores the pre-check FAIL** |

**Portfolio notes (verdict.py):**
- Only 2 holdings — concentration rules muted until ≥ 4 names.
- **VOL_THROTTLE: BMNR daily ATR 11.2%** (threshold 6%) — size down if adding.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.39 | 10 | $15.43 | $123.85 | -19.7% | 16.9% |
| NOW | $86.94 | 7 | $114.97 | $608.58 | -24.4% | 83.1% |

**Total value: $732.43** | Cost: $959.09 | **Total return: -23.6%** (-$226.66 unrealised)
vs. last report: +$146.42 unrealised → -$226.66 (a $373 swing).

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are now STALE**, and **BMNR's
   business-activity pre-check FAILS for the second consecutive run.**
   rules.md's COMPLIANCE_SCREEN ("status doubtful or screen > 1 quarter old
   → REVIEW before any add") applies to both names. Note that `verdict.py`
   did **not** surface COMPLIANCE_SCREEN for BMNR (it returned HOLD/DEFAULT) —
   the same pipeline gap flagged last run: the automated rules read only the
   recorded field. BMNR remains an Ethereum-treasury company (6.09M ETH ≈
   4.98% of supply; 5.23M ETH staked; ongoing buybacks) — the yield-on-a-
   financial-asset profile that the business screen is built to catch. This
   has been open since 2026-08-19 with no recorded re-screen.
   [PR Newswire](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-09-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-11-1-billion-302947714.html)
2. **[Drawdown / NOW] DRAWDOWN_REVIEW fired** — -24.4% vs cost, near the
   52-week low, ~12.5% below its chandelier trail. Re-underwrite: would you
   buy it here today?
3. **[Drawdown / BMNR]** -19.7%, 0.3 pts from DRAWDOWN_REVIEW; ~32% below its
   chandelier trail; ATR 11.2% triggers the vol-throttle note.
4. **[Valuation / NOW]** P/E ~119 (recorded value in the holding file, last
   refreshed June — likely out of date at today's price) keeps VALUATION_RICH
   active.
5. **[Discovery] 50 leads, 17 at LEAD tier, 25 new DRAFT cards.** Several new
   names look like obvious business-screen problems (see Draft setups below).

## Per-holding read

### NOW — ServiceNow, Inc
**Case to keep:** DCF (18% growth, 10% discount) puts intrinsic value at
~$120, +37.6% above price; ratio pre-check clean; Benzinga reports a
consensus Buy with an average target ~$152. Price sits near the 52-week low,
which is where a thesis-intact holder might see value.
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63846071/servicenow-stock-dips-thursday-whats-going-on) ·
[TIKR](https://www.tikr.com/blog/servicenow-stock-is-down-30-in-2026-why-the-model-points-to-18-annual-returns)

**Case to trim/exit:** down ~17% in the past month alone; one report has
KeyBanc cutting its target to **$80** (from $110) — below today's price.
(I could not independently confirm that note's rating/date; another search
surfaced KeyBanc's earlier "structural AI risk" downgrade thesis — that
AI agents erode back-office seat demand.) Price is below its chandelier stop
and fast EMA, with negative 6m momentum. The holding file still has **no
`initial_stop`, `target_price`, `invalidation`, or `pre_mortem`**, so there
is no pre-committed line to measure this drawdown against.
[Yahoo/Zacks](https://finance.yahoo.com/markets/stocks/articles/servicenow-now-stock-dips-while-214503970.html) ·
[Yahoo — KeyBanc AI concerns](https://finance.yahoo.com/news/servicenow-now-stock-downgraded-structural-090321518.html)

**Catalyst:** Q4 FY2026 earnings — expected late January 2027 (**date not
confirmed** this run; check ServiceNow IR). Likely ~55 days out — inside the
catalyst horizon, so a gap plan matters if holding through it.

**Verdict: REVIEW** — your rule wants a written re-underwrite, not a price call.

### BMNR — Bitmine Immersion Technologies, Inc
**Case to keep:** ETH stake keeps growing (6.09M ETH, ~22K ETH short of the
5%-of-supply goal); 5.23M ETH staked; 20.8M shares repurchased since July;
Chairman Tom Lee bought ~$99K of stock on Dec 1.
[CoinMarketCap](https://coinmarketcap.com/academy/article/bitmine-tom-lee-buys-shares-stock-slide) ·
[Benzinga](https://www.benzinga.com/crypto/cryptocurrency/26/11/63538880/bitmine-buys-7819-ethereum-as-bmnr-surges-17-whats-going-on)

**Case to exit/trim:** the stock is a leveraged proxy for ETH, and ETH has
slid (the ETH position lost ~$200M in one week per one report, ~$6.2B off its
value per another); stock is >90% off its 2025 peak and ~47% off its Sept
peak. And — independent of price — the compliance question is unresolved and
the screen is stale.
[Foreign Policy Journal](https://www.foreignpolicyjournal.com/2026/12/02/bitmine-immersion-technologies-nasdaq-bmnr-adds-eth-holdings-but-loses-200-million-in-a-week-as-ether-price-slides/)

**Verdict: HOLD (DEFAULT)** — but resolve compliance first; if Zoya/Musaffa
confirms a business-activity fail, your Gate 1 makes it a hard SELL
regardless of P/L.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired → NOW**: revisit the thesis (down > 20%).
- **VALUATION_RICH fired → NOW**: hold, do not add.
- **COMPLIANCE_SCREEN applies → BMNR and NOW** (screens > 1 quarter old;
  BMNR also "doubtful"): REVIEW before any add. *Not surfaced by verdict.py —
  flagged manually.*
- **VOL_THROTTLE → BMNR**: ATR 11.2% > 6% — size down if adding.
- **TRAIL_STOP**: would fire for **both** (price below chandelier) but both
  are `trade_type: core`, which exempts them. Worth asking whether "core" is
  still the label you want on either.
- **COMPLIANCE_GATE**: not fired (no recorded non-compliant status).

*If you execute anything from this report, run `/apply-trade` so holdings
files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic value | Price | Upside/(downside) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $86.94 | +37.6% | growth_5y 18%, terminal 3%, discount 10% (from holding file) |
| BMNR | -$6.53 | $12.37 | n/m | default 5% / 2.5% / 10% — model does not fit a crypto treasury; treat as a data gap |

NOW's upside is entirely a function of the 18% 5-year growth assumption; if
the "AI erodes seats" bear case is right, that input is the one that breaks.

## New ideas (watchlist.md)

`watchlist.md` is still **empty** — nothing hand-curated to research.
`recommend.py`'s `ideas` array: **0 entries / 0 BUY-CANDIDATEs** (no card is
`status: planned`; all 88 cards in `setups/` are `draft`).

## Draft & planned setups — 50 leads, 25 new DRAFT cards

Every row below is a **LEAD / RESEARCH — DRAFT awaiting your review** (set
`status: planned` to approve). All levels are formula outputs from Yahoo data;
Shariah is UNVERIFIED on every card. Proposals to review, never buys.

**17 LEAD-tier names** (cleared asymmetry + catalyst gates; still unverified):

| Ticker | Card | R:R | Entry / Target / Stop | Catalyst |
|---|---|---|---|---|
| AVGO | existing | 14.4:1 | 317.71 / 493.34 / 305.56 | earnings 2026-12-09 (5d) |
| CIEN | existing | 5.0:1 | 279.67 / 530.95 / 229.91 | earnings 2026-12-10 (6d) |
| JBL | **new** | 7.0:1 | 248.40 / 391.60 / 227.92 | earnings 2026-12-16 |
| MU | existing | 6.2:1 | 729.13 / 1254.96 / 644.56 | earnings 2026-12-17 |
| PENG | **new** | 9.1:1 | 43.95 / 89.88 / 38.91 | earnings 2027-01-05 |
| SNX | existing | — | see leads.md | earnings 2027-01-07 |
| BKR | **new** | 12.5:1 | 48.90 / 67.12 / 47.44 | earnings 2027-01-25 |
| STX | existing | — | see leads.md | earnings 2027-01-26 |
| LRCX | existing | 15.3:1 | 199.90 / 375.96 / 188.39 | earnings 2027-01-27 |
| CLS | existing | 20.0:1 | 206.80 / 434.11 / 198.97 | earnings 2027-01-27 |
| TER | existing | — | see leads.md | earnings 2027-01-27 |
| VLO | **new** | 6.9:1 | 352.21 / 459.81 / 336.56 | earnings 2027-01-28 |
| KLAC | **new** | — | see leads.md | earnings 2027-01-28 |
| WDC | existing | — | see leads.md | earnings 2027-01-28 |
| SANM | **new** | 5.7:1 | see setups/sanm.md | earnings 2027-02-01 |
| FN | **new** | — | see leads.md | earnings 2027-02-01 |
| SIMO | existing | 15.7:1 | 159.86 / 322.06 / 149.51 | earnings 2027-02-02 |

AVGO, CIEN, JBL, MU all report within ~2 weeks — any entry would be holding
through a print, so the card's `earnings_plan` (gap plan) is mandatory.
Extreme R:R values (15–20:1) come from tight formula stops under wide
targets — treat them with suspicion, not as edge.

**New DRAFT cards (25):** AEM, ALNY, AMAT, APA, BKR, CRH, DDOG, EVR, FN, FRO,
FTI, HSY, JBL, KLAC, NTAP, PENG, PR, PSX, SANM, SMTC, TRV, TSEM, UI, VIAV, VLO.

**Business-screen red flags before spending review time:**
- **TRV** (Travelers — conventional insurer) and **EVR** (Evercore —
  investment bank) are almost certainly business-activity fails despite a
  clean ratio pre-check. Their cards are drafts only; suggest deleting/
  abandoning rather than reviewing.
- **PLTR** — defense/government business question still open from prior runs.
- **AGI, KGC, AEM** (gold miners) — recurring mining-royalty financing question.

## Follow-ups (priority order)

1. **[Mandate, open since Aug] BMNR Shariah re-screen** in Zoya/Musaffa on the
   business-activity question; record the result in `holdings/bmnr.md`.
2. **[Mandate] Re-screen NOW** — recorded screen is from June (stale).
3. **[Rule fired] NOW re-underwrite** — fill `initial_stop`, `target_price`,
   `invalidation`, `pre_mortem`; confirm the Q4 earnings date and decide a gap
   plan if holding through it.
4. **[Housekeeping] BMNR holding file** — still no thesis/stop/target, ~5
   months after entry.
5. **[Infrastructure] verdict.py gap** — COMPLIANCE_SCREEN (stale/doubtful) is
   not surfaced mechanically; both runs now had to flag it by hand.
6. **[Housekeeping] 25 new DRAFT cards** (88 total, none planned). Drop TRV/EVR.
7. **[Infrastructure]** No `transactions.csv` / `journal.csv` yet (0 closed
   trades) — the discipline guard stays dormant. Log the FIG sale and BMNR buy.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical ratio/business-activity pre-check, neither a
fatwa — verify independently in Zoya/Musaffa before acting.

Sources:
- [ServiceNow (NOW) Stock Dips While Market Gains — Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/servicenow-now-stock-dips-while-214503970.html)
- [ServiceNow Stock Dips Thursday: What's Going On? — Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63846071/servicenow-stock-dips-thursday-whats-going-on)
- [ServiceNow Stock Is Down 30% in 2026 — TIKR](https://www.tikr.com/blog/servicenow-stock-is-down-30-in-2026-why-the-model-points-to-18-annual-returns)
- [ServiceNow Downgraded on Structural AI Concerns, KeyBanc — Yahoo Finance](https://finance.yahoo.com/news/servicenow-now-stock-downgraded-structural-090321518.html)
- [ServiceNow (NOW) Statistics & Valuation — StockAnalysis](https://stockanalysis.com/stocks/now/statistics/)
- [Bitmine ETH Holdings Reach 6.09 Million Tokens — PR Newswire](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-09-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-11-1-billion-302947714.html)
- [Tom Lee Buys BitMine Stock Down 90% From Its Peak — CoinMarketCap](https://coinmarketcap.com/academy/article/bitmine-tom-lee-buys-shares-stock-slide)
- [Bitmine Buys 7,819 Ethereum as BMNR Surges 17% — Benzinga](https://www.benzinga.com/crypto/cryptocurrency/26/11/63538880/bitmine-buys-7819-ethereum-as-bmnr-surges-17-whats-going-on)
- [BMNR Adds ETH Holdings But Loses $200 Million In A Week — Foreign Policy Journal](https://www.foreignpolicyjournal.com/2026/12/02/bitmine-immersion-technologies-nasdaq-bmnr-adds-eth-holdings-but-loses-200-million-in-a-week-as-ether-price-slides/)
