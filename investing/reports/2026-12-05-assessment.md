# Portfolio Assessment — 2026-12-05

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is either the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify in
Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 171-name pool; 4 dropped on liquidity, 72 on the
Shariah ratio knockout; top 50 kept: 25 LEAD / 25 RESEARCH) →
`scaffold.py --all-leads` (26 new DRAFT cards; 24 existing cards left unchanged)
→ `prices.py` / `shariah.py` / `dcf.py` / `signals.py` / `verdict.py` /
`recommend.py` — all live, no data gaps. Still no `transactions.csv` /
`journal.csv`, so the discipline guard and `journal.py` have nothing to report.

**Since the last report (2026-08-19):** no trades recorded. The book has fallen
from **$1,105.51 to $713.92 (−35%)** — both positions moved from gains to
drawdowns, and both Shariah screens are now stale.

## Verdicts (lead with this)

These are YOUR rules in `rules.md` resolving mechanically — not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −20.5% vs cost). Price **$12.27**
vs $15.43 cost.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no thesis, target, or stop recorded in `holdings/bmnr.md` |
| Shariah (recorded) | **REVIEW — stale** (broker_app compliant, screened 2026-07-07, >100d) |
| Shariah (ratio pre-check, this run) | **FAIL** — industry `Capital Markets`; core business fails the screen (2nd consecutive run) |
| DCF | −$6.53 intrinsic vs $12.27 (model doesn't fit a crypto-treasury business — not a meaningful target) |
| Trailing stop (chandelier) | $18.19 — **price is already ~33% below it** |
| 6m momentum (skip last month) | +36.7% (lags the recent collapse) |
| ATR | 11.4% — vol throttle says size down |
| Would buy today? | No (recommend.py) |

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −26.5% vs cost; VALUATION_RICH also
fired: P/E ~119, hold/do-not-add). Price **$84.46** vs $114.97 cost.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no variant view, stop, target, invalidation, or pre-mortem recorded |
| Shariah (recorded) | **REVIEW — stale** (broker_app compliant, screened 2026-06-09, ~180d) |
| Shariah (ratio pre-check) | clean — debt 2.7%, liquid 7.2%, business OK |
| DCF | $119.65 intrinsic vs $84.46 → +41.7% (assumes 18% 5y growth, 3% terminal, 10% discount) |
| Trailing stop (chandelier) | $99.04 — **price is ~15% below it** |
| 6m momentum | −3.2% |
| 52-week position | ~2% of range ($81.24–$239.62) — near the low |
| Would buy today? | No (recommend.py) |

- Portfolio note: only 2 holdings — concentration rules muted until ≥4 names.
  NOW is 82.8% of the book vs a `max_position_pct` of 22.
- Portfolio note: BMNR ATR 11.36% — size down per vol throttle.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.27 | 10 | $15.43 | $122.70 | −20.5% | 17.2% |
| NOW | $84.46 | 7 | $114.97 | $591.22 | −26.5% | 82.8% |

**Total value: $713.92** | Cost: $959.09 | **Total return: −25.6%** (−$245.17 unrealised)

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale** (NOW ~180d, BMNR ~150d).
   Re-screen both in Zoya/Musaffa.
2. **[Mandate] BMNR's business-activity pre-check still FAILS** (`Capital
   Markets`), conflicting with the recorded `compliant`. This was flagged on
   2026-08-19 and has not been resolved. BMNR is an ETH-treasury company
   (staking-yield income off ~$11.1B of crypto/cash/securities). Treat as
   unresolved until Zoya/Musaffa says otherwise.
3. **[Risk] Both holdings trade below their chandelier trailing stops** (BMNR
   −33%, NOW −15%). Neither holding has an `initial_stop` recorded, so no
   pre-committed exit exists — the stop column is the engine's, not yours.
4. **[Review] Drawdowns** — BMNR −20%, NOW −27% vs cost.
5. **[Info] NOW valuation** — trailing P/E ~119 even after the drop; near 52w low
   (value or falling knife — see per-holding read).

## Per-holding read

**NOW.** The slide followed the Oct 28 Q3 report: revenue grew ~20.5% YoY, but
EPS missed and guidance for next-quarter cRPO growth fell to ~18.5% cc from
~20.5–21% ([Zacks](https://www.zacks.com/stock/news/3027995/servicenow-drops-29-in-a-month-should-you-hold-or-fold-the-stock),
[24/7 Wall St.](https://247wallst.com/investing/2026/11/17/servicenow-has-lost-about-59-billion-in-value-in-14-trading-days-since-a-report-where-revenue-beat/)).
Total debt rose to ~$8.4B (from ~$2.4B, Armis financing) and no buybacks ran in
Q3. A broader market selloff added to it ([GuruFocus](https://www.gurufocus.com/news/9205950/servicenow-now-shares-drop-65-amid-market-selloff-trading-well-below-gf-value)).
UBS cut its target to $100 from $140, neutral, on Nov 24 ([MarketBeat](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-stock-price-down-24-heres-what-happened-2026-11-30/)).
- *Your own written "what would change my mind"*: "subscription growth
  decelerating meaningfully below current ~21-22% YoY, or a guidance cut tied to
  AI-agent or Armis traction." cRPO guidance at ~18.5% is a deceleration;
  whether it is "meaningful" by your standard is your call.
- *Case to keep:* revenue still ~20% growth; DCF (at 18% growth) shows +42%;
  near 52w low; stabilising late Nov ([Tradingpedia](https://www.tradingpedia.com/2026/11/27/servicenow-stock-stabilizes-as-earnings-drag-moderates/)).
- *Case to trim:* your own invalidation language appears close to triggered;
  P/E still ~119; leverage up, buybacks paused; 83% of the book in one name.
- *Next catalyst:* Q4 FY2026 earnings, reportedly ~Jan 27, 2027 (aggregator,
  not confirmed by IR — [Arincen](https://en.arincen.com/instruments/NOW/earnings)).

**BMNR.** Down ~36% in a month, ~51% YTD, near its 52w low ($11.73–$42.09), driven
by crypto weakness (Bitcoin below ~$53K) ([GuruFocus](https://www.gurufocus.com/news/9238925/bitmine-immersion-technologies-inc-bmnr-shares-fall-62-what-gf-score-of-50-tells-investors),
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63826254/why-is-bitmine-stock-falling-thursday)).
Holdings reported at ~$11.1B, trending lower. $0.01 dividend, record Dec 8,
payable Dec 29 ([Yahoo Finance](https://finance.yahoo.com/markets/crypto/articles/3-valuation-clues-bitmine-immersion-031319450.html)).
- *Case to keep:* small weight (17%); price tracks ETH, so it recovers if crypto does.
- *Case to exit/trim:* unresolved Shariah business-screen question; no thesis,
  stop, or target ever written; 11% ATR; price well below the engine's stop.

## Suggested actions (from YOUR rules)

- Rule **DRAWDOWN_REVIEW** fired → BMNR (−20.5%), NOW (−26.5%): re-underwrite
  ("would I buy this here today?").
- Rule **VALUATION_RICH** fired → NOW (P/E ~119 ≥ 50): hold, do not add.
- Rule **SHARIAH stale** → both: re-screen in Zoya/Musaffa.
- Vol throttle → BMNR ATR 11.4%: size down.

If you execute anything, run `/apply-trade` so holdings + ledger + journal update.

## DCF

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $84.46 | +41.7% | 18% 5y growth, 3% terminal, 10% discount |
| BMNR | −$6.53 | $12.27 | n/m | 5% / 2.5% / 10% — model unsuitable for a crypto treasury |

NOW's upside depends on 18% growth holding; guidance now points just above that.

## New ideas (discovery leads — none are buys)

`recommend.py`'s `ideas` array is empty: `watchlist.md` has no curated names, and
**no setup card is `planned`** — all 90 cards in `setups/` are `draft`. So there
are **zero BUY-CANDIDATEs** this run. Every lead below is Shariah UNVERIFIED,
EDGE NOT SUPPLIED.

Leads with a catalyst inside ~2 weeks (the most time-sensitive):

| Ticker | Verdict | R:R (formula) | Catalyst | Note |
|---|---|---|---|---|
| AVGO | LEAD | 15.2 | earnings 2026-12-09 (4d) | existing card is from Aug (Sep print) — stale |
| CIEN | LEAD | 5.2 | earnings 2026-12-10 (5d) | existing card from Aug — stale |
| JBL | LEAD | 8.1 | earnings 2026-12-16 (11d) | new draft |
| MU | LEAD | 6.4 | earnings 2026-12-17 (12d) | existing card — check levels |

Full ranked list (50 names) is in `leads.md`. Top LEADs by score: AVGO, STLD,
XOM, PENG, JBL, BKR, MU, CLS, KLIC, LRCX. Correlation note: most growth LEADs
are semis/hardware (AVGO, MU, LRCX, KLAC, KLIC, FORM, CIEN, CLS…) — one bet,
not ten. Several energy names (XOM, BKR, VLO, PSX) form a second cluster.

R:R values like 15–20:1 come from stops placed very close to entry (e.g. KGC
stop $20.24 vs entry $20.25). Read them as "tight stop", not "big edge".

## Draft & planned setups

**RESEARCH — DRAFT awaiting your review (set status: planned to approve).**
26 new drafts this run: AEM, ALNY, APA, BKR, DDOG, FN, FRO, FTI, JBL, KLAC, NTAP,
OOMA, PENG, PR, PSX, RDDT, SANM, SMTC, SNA, STLD, TSEM, TXN, UI, VIAV, VLO, XOM.
Every level is a formula output; approval means editing what you disagree with
and flipping `status: planned`. Shariah is `unverified` on all of them.

**Stale drafts:** the 24 pre-existing cards that are still leads (e.g. AVGO,
CIEN, MU, STX, WDC) were left unchanged, and their levels/catalysts date from
earlier runs (AVGO's card still targets the Sep 2 print at $364 entry vs $317 now).
Refresh with `python scripts/scaffold.py --all-leads --force` before reviewing them.

**PLANNED/LIVE cards:** none.

## Follow-ups

1. Re-screen **BMNR** and **NOW** in Zoya/Musaffa; record results in the holdings files. Resolve BMNR's business-activity question first.
2. Decide NOW against your own "what would change my mind" line, given the cRPO guidance cut. Q4 print ~Jan 27.
3. Write `initial_stop`, `target_price`, `invalidation`, `pre_mortem` for both holdings — neither has a pre-committed exit.
4. If interested in a near-term print (AVGO 12/9, CIEN 12/10, JBL 12/16, MU 12/17), refresh the card with `--force`, review it, screen it, flip to `planned`.
5. Start logging trades via `/apply-trade` so `journal.py` and the discipline guard can work.

---
Not financial advice. Verify every Shariah status in Zoya/Musaffa.
