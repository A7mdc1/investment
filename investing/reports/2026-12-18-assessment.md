# Portfolio Assessment — 2026-12-18

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify in
Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo, 167-name raw pool; 3 dropped on liquidity, 79 on the
Shariah ratio pre-check; top 50 kept) → `scaffold.py --all-leads` (25 new DRAFT
cards, 25 existing cards left unchanged; 88 cards total in `setups/`) →
`prices.py` / `shariah.py` / `dcf.py` / `signals.py` / `verdict.py` /
`recommend.py`. All of these ran on live data with no gaps. There's still no
`transactions.csv` / `journal.csv`, so the discipline guard and journal stay
dormant.

**Since the last report (2026-08-19, four months ago):** the holdings files
are unchanged. The book has gone from **+15.3% to about −29%**. Both
positions' Shariah screens are now **stale** (more than 100 days old).

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically, not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −31.3% vs cost; VALUATION_RICH
also fires on the *recorded* P/E ~119 → hold, do not add). Live **$78.95** vs
$114.97 cost.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no reward:risk or stated variant view in the holding file |
| Shariah | **REVIEW** — recorded compliant, screened 2026-06-09 (stale); ratio pre-check clean (debt 2.9%, liquid 7.7%) |
| DCF intrinsic value | $119.65 vs $78.95 → +51.6% (growth 18%, terminal 3%, discount 10% — the 18% growth input is now contested, see below) |
| Trailing stop (chandelier) | $82.68 — **price is already ~4.5% BELOW it** (exempt only because `trade_type: core`) |
| EMA20 | $85.60 — price below it |
| 6m momentum (skip last month) | −2.6% |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | thesis_broken: true, a Shariah re-screen, or you writing a stop/invalidation |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Live **$12.50** vs $15.43
cost (−19.0%). Note that DRAWDOWN_REVIEW is set at −20%, so BMNR is about one
point from firing it.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — holding file has no thesis/stop/target |
| Shariah | **REVIEW** — recorded compliant (2026-07-07, now stale) **and the business-activity pre-check FAILS** (`Financial Services / Capital Markets`) — second run in a row |
| DCF | −$6.53 intrinsic → not meaningful for an ETH-treasury company (data gap, not a valuation call) |
| Trailing stop (chandelier) | $13.07 — **price ~4.3% BELOW it** (core-exempt) |
| EMA20 | $13.05 — price below it |
| 6m momentum | −2.5% |
| Would buy today? | Mechanically "yes" — but this reads only the recorded Shariah field and ignores the pre-check fail |

- Portfolio note: only 2 holdings, so the concentration rules are muted until there are at least 4 names (NOW is 81.5% of the book).
- **VOL_THROTTLE:** BMNR's ATR is 8.84%, so size down under the vol throttle.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.50 | 10 | $15.43 | $125.02 | −19.0% | 18.5% |
| NOW | $78.93 | 7 | $114.97 | $552.48 | −31.3% | 81.5% |

**Total value: $677.49** | Cost: $959.09 | **Total return: ~−29.4% (−$281.60 unrealised)**

## Action flags (priority order)

1. **[Mandate] BMNR business-activity pre-check FAILS again** (Capital
   Markets), and the recorded screen is now stale. It's still an ETH-treasury
   vehicle: 6.11M ETH, $223M cash and securities, 10.27M shares bought back
   last week (8-K, Dec 14). Per Gate 1, a confirmed fail is a hard SELL
   whatever the P/L. COMPLIANCE_GATE won't fire on its own, because it reads
   only the recorded field. You have to re-screen and update the record yourself.
   [SEC 8-K](https://www.sec.gov/Archives/edgar/data/0001829311/000149315226056596/ex99-1.htm)
2. **[Mandate] NOW Shariah screen is stale** (2026-06-09, more than 100 days old). Re-screen in
   Zoya/Musaffa. The ratio pre-check is clean.
3. **[Drawdown / NOW] −31% vs cost; DRAWDOWN_REVIEW fired.** Price is at a
   multi-year low, below the chandelier stop and the EMA20, and below the
   `week52_low` ($81.24) recorded in the holding file. See the per-holding read.
4. **[Drawdown / BMNR] −19%**: one point from the −20% DRAWDOWN_REVIEW
   threshold. Price is below the chandelier stop and the EMA20. The 52-week
   low is ~$10.82 (Dec 15).
5. **[Stale data in holding file] NOW** still records `pe: 119.02`,
   `last_price: 106.40` and `week52_low: 81.24` from June, so VALUATION_RICH
   is firing off a stale P/E. Refresh those fields.

## Per-holding read

### NOW — ServiceNow
**Case to flag:** Shares are at their lowest since early 2023 after a ~27%
plunge tied to cRPO guidance and an admission about early renewals. A
securities lawsuit has followed. Q3 net income was reportedly ~$277M vs
$502M a year earlier. Targets cut on Dec 18: KeyBanc to $70 (underweight),
Morgan Stanley $160→$110, Baird $185→$120. Your own "what would change my
mind" line ("subscription growth decelerating… or a guidance cut") is close
to what's being reported. That makes this the re-underwrite your file asks
for, not just a price move.
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/64220130/servicenow-stock-hits-multi-year-low-whats-driving-the-sell-off) ·
[MarketBeat](https://marketbeat.com/instant-alerts/analyst-servicenow-nyse-now-stock-price-target-cut-by-wells-fargo-company-2026-12-18) ·
[Defense World](https://www.defenseworld.net/2026/12/18/servicenow-nysenow-stock-price-target-cut-by-keycorp.html)

**Case to keep:** Mizuho named NOW a preferred software pick for 2027. A BT
sovereign-platform partnership was announced in the UK. The DCF on the
recorded 18% growth input shows +51.6%. But that input is exactly what the
guidance news calls into question, so re-run it with your revised growth
view before relying on it.
[ad-hoc-news](https://ad-hoc-news.de/boerse/news/unternehmensnachrichten/servicenow-s-profit-squeeze-takes-centre-stage-as-mizuho-makes-it-a-2027-pick/70687019)

Neither case is chosen for you. The file has no `initial_stop` or
`invalidation`, so there's no pre-committed exit to apply.

### BMNR — Bitmine Immersion
**Context:** The stock moves with ETH. It rallied 11% on Dec 17 with crypto
stocks after touching ~$10.86 on Dec 15. The company holds 6.11M ETH, pays a
$0.01 dividend on Dec 29 and continues buybacks. GuruFocus's model puts fair
value at ~$4.23. That model doesn't fit a treasury company either, so treat
it as directional only.
[GuruFocus](https://www.gurufocus.com/news/9262175/bitmine-immersion-bmnr-jumps-11-as-crypto-stocks-rally-on-thursday) ·
[GuruFocus](https://www.gurufocus.com/news/9258253/bitmine-immersion-technologies-inc-bmnr-stock-down-40-but-still-overvalued-gf-score-50100)

**Open issue:** compliance (flag #1) comes before any price question. The
holding file is still empty of thesis, stop, target and pre-mortem, five
months after the position was opened.

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired → NOW:** your pre-set action is REVIEW, i.e. re-underwrite: "would I buy this here today?"
- **VALUATION_RICH fired → NOW:** hold, do not add (on a stale P/E — refresh it).
- **TRAIL_STOP:** both prices are below their chandelier levels. It doesn't fire only because both are `trade_type: core`.
- **VOL_THROTTLE → BMNR:** ATR 8.84%, so size down.
- **COMPLIANCE_GATE:** silent, because it reads the recorded status only. The BMNR pre-check fail plus stale screens on both names mean the re-screen is on you.

*If you execute anything, run `/apply-trade` so the holdings files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $78.92 | +51.6% | growth_5y 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $12.51 | n/m | default 5%/2.5%/10% — model doesn't fit an ETH treasury |

## New ideas

`watchlist.md` is still empty, so `recommend.py` returned **0 ideas and 0
BUY-CANDIDATEs**. All 88 setup cards are `draft`; none are `planned`.

## Draft setups — 50 leads (30 LEAD / 20 RESEARCH), 25 new DRAFT cards

Every card is unreviewed, with Shariah **UNVERIFIED**. All levels are
formula outputs and proposals to review, never buys. LEAD-tier names (catalyst
= next earnings):

| Ticker | R:R | Earnings | | Ticker | R:R | Earnings |
|---|---|---|---|---|---|---|
| PENG | 5.5 | 2027-01-05 | | WDC | 4.7 | 2027-01-28 |
| BKR | 7.7 | 2027-01-25 | | KLAC | 3.9 | 2027-01-28 |
| STX | 4.2 | 2027-01-26 | | AAPL | 6.2 | 2027-01-28 |
| STLD | 13.9 | 2027-01-27 | | FN | 3.7 | 2027-02-01 |
| LRCX | 8.4 | 2027-01-27 | | SANM | 3.3 | 2027-02-01 |
| NXT | 5.8 | 2027-01-27 | | PSX | 3.5 | 2027-02-02 |
| TSLA | 5.0 | 2027-01-27 | | SIMO | 6.2 | 2027-02-02 |
| CLS | 5.1 | 2027-01-27 | | GOOGL | 8.7 | 2027-02-03 |
| ASML | 3.6 | 2027-01-27 | | KLIC | 6.7 | 2027-02-03 |
| TER | 4.2 | 2027-01-27 | | VIAV | 3.8 | 2027-02-03 |
| HSY | 18.9 | 2027-02-04 | | DGII | 3.4 | 2027-02-03 |
| RDDT | 4.0 | 2027-02-04 | | FORM | 4.5 | 2027-02-03 |
| AEM | 15.6 | 2027-02-11 | | EXPE | 20.0 | 2027-02-11 |
| AMAT | 9.9 | 2027-02-11 | | ALNY | 6.6 | 2027-02-11 |
| VICR | 6.0 | 2027-02-16 | | MKSI | 4.5 | 2027-02-16 |

**Caveats:** R:R values near 20:1 (EXPE, HSY, AEM, STLD) come from stops sitting
1–3% under entry. That's formula artefact, not real asymmetry, so widen the
stops before believing them. A semiconductor/equipment cluster (AMAT, LRCX,
KLAC, ASML, TER, FORM, MKSI, KLIC, STX, WDC) is one correlated bet. PSX/BKR
(energy), RDDT, EXPE and HSY all need a real business-activity screen. The
gold-miner cluster (AEM, AGI, AU, KGC, PAAS) carries over from prior runs.
Full list in `leads.md`.

## Follow-ups (priority order)

1. **Re-screen BMNR in Zoya/Musaffa** on business activity. Two runs in a row
   have failed the pre-check, the recorded screen is stale, and a confirmed
   fail is a hard SELL under your own Gate 1.
2. **Re-underwrite NOW** (DRAWDOWN_REVIEW). Read the cRPO/guidance news
   against your "what would change my mind" line. Write an `initial_stop` and
   `invalidation` so the next drawdown has a pre-committed answer.
3. **Re-screen NOW** (stale), and refresh its stale `pe` / `last_price` / `week52_*` fields.
4. **Fill BMNR's holding file** (thesis, stop, target, pre-mortem).
5. **Start the ledger** (`/apply-trade`, `transactions.csv`) so the discipline guard can run.
6. Review DRAFT cards at your own pace. None can become BUY-CANDIDATE until you set `status: planned` and record a Shariah screen.

---
Not financial advice. Verify every Shariah status in Zoya/Musaffa.
