# Portfolio Assessment — 2026-12-21

Not financial advice. This is decision support only. Every buy, sell and hold
call is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check. Neither is a fatwa.
Verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, top 50 kept) → `scaffold.py --all-leads` (22
new DRAFT setup cards; existing cards left unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py`. All
ran on live data with no data gaps. There is still no `transactions.csv`, so
`journal.py` has nothing to report and the discipline guard stays dormant.

**Since the last report (2026-08-19):** this is the first run in about four
months. There are no recorded trades, and holdings are unchanged (BMNR 10 sh,
NOW 7 sh). Both positions have fallen hard: the book went from roughly +15%
to roughly −29%.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically. They are not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −31.1% vs cost; VALUATION_RICH
also active: recorded P/E ~119, so hold and do not add).
Price **$79.20** vs $114.97 cost. Chandelier trailing stop **$82.78**: price is
**~4.3% BELOW it**. Price is also below EMA20 ($85.03). 6m momentum −7.4%.

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — no reward:risk or stated variant view |
| Shariah | **REVIEW — recorded compliant, but the screen (2026-06-09) is >100 days old and stale.** Ratio pre-check is clean (debt 2.9%, liquid 7.6%) |
| Target / method | $119.65 DCF intrinsic (+51%) — model output only, see DCF assumptions |
| Stop | $82.78 chandelier (price already through it) |
| Would buy today? | **No** (recommend.py) |
| What changes the verdict | Your own thesis re-underwrite, thesis_broken flag, or the Shariah screen flipping |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired).
Price **$12.83** vs $15.43 cost (−16.8%). Chandelier stop **$13.10**: price is
**~2% BELOW it**, and also below EMA20 ($13.05). 6m momentum −0.4%. ATR 8.5%
triggers the **VOL_THROTTLE** portfolio note ("size down").

| PM-grade record (recommend.py — mechanical proxies) | |
|---|---|
| Conviction | LOW — holding file has no thesis, stop, target or pre-mortem |
| Shariah (recorded) | **REVIEW — stale** (broker_app, screened 2026-07-07, >100 days old) |
| Shariah (ratio/business pre-check) | **FAIL — still classified "Capital Markets"**, for the second consecutive run |
| DCF | −$6.53 intrinsic. Not meaningful: a cash-flow model does not fit an ETH-treasury company |
| Would buy today? | recommend.py says yes, but it reads only the recorded Shariah field and cannot see the business-activity fail |

- Portfolio note: only 2 holdings, so concentration rules are muted until there are at least 4 names. NOW is 81% of the book.
- **TRAIL_STOP does not fire on either name, only because both are `trade_type: core`** (BMNR has no trade_type, so it defaults to core). Under a swing/momentum tag, both would currently be below their chandelier stop. This repo is described as swing-first. Decide whether "core" is really how you mean to hold these.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.83 | 10 | $15.43 | $128.25 | −16.9% | 18.8% |
| NOW | $79.20 | 7 | $114.97 | $554.40 | −31.1% | 81.2% |

**Total value $682.65** | Cost $959.09 | **Total return −28.8% (−$276.44 unrealised)**.
At the last report the value was $1,105.51.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are now stale**, at more than one quarter old (NOW 2026-06-09, BMNR 2026-07-07). Re-screen both in Zoya/Musaffa.
2. **[Mandate — open since 2026-08-19] BMNR business-activity pre-check still FAILS** ("Capital Markets"). The business profile hasn't changed: on Dec 6 it held 6.10M ETH, 5.23M of it staked, and it continues buybacks (~10.3M shares bought last week at ~$11.81). Staking-yield income on a large financial-asset treasury is exactly what a business screen probes. Per Gate 1, a confirmed fail means a SELL regardless of P/L. This flag has now been open for 4 months. [Finviz](https://finviz.com/news/433139/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6109-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion) · [Webull](https://www.webull.com/news/16052601624462336)
3. **[Rule fired] NOW DRAWDOWN_REVIEW**: down −31% vs cost, near its 52w low ($81.24–$239.62 range; price now below the prior low). Re-underwrite the thesis.
4. **[Technical] Both names are below their chandelier stop and EMA20.** This is informational only, because core trades are exempt from TRAIL_STOP.
5. **[Vol] BMNR ATR 8.5% exceeds vol_throttle 6%**, which per your rule means size down.

## Per-holding read

### NOW — ServiceNow
**Case to keep:** DCF (18% 5y growth, 10% discount) puts intrinsic value at ~$120, +51% from here. The ratio pre-check is clean. The selloff is largely sector-wide, driven by fear that generative AI disrupts SaaS, and some commentary calls the re-rating overdone. The Q4 report lands in **late January 2027**, about 5–6 weeks out and inside the 60-day catalyst horizon. [TIKR](https://www.tikr.com/blog/servicenow-stock-52-week-low-ai-software-selloff) · [Trefis](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)

**Case to trim/exit:** At the October print, Q4 cRPO guidance was 18.5% cc vs 21% in Q3, and the stock fell ~27% the next day. That deceleration is exactly the kind of fact the missing `invalidation` field should address. Reports cite slower subscriber growth and delayed government contracts. The stock is down ~48% from its 52w high, and the trend is down on every timeframe the engine measures. The position is 81% of the book with no stop, target, or variant view recorded. [Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/) · [Journal Arta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)

The facts above support both readings. The choice is yours. The recorded P/E (119) is a stale hand-entered field and is likely out of date at today's price.

### BMNR — Bitmine Immersion Technologies
**Case to keep:** It is still accumulating ETH (6.10M) and staking most of it, and it is buying back stock aggressively below NAV-like levels.
**Case to flag:** The compliance question above comes first. Beyond that, the price tracks ETH (~$1,451 on Dec 6) with high volatility (ATR 8.5%). The holding file still has no thesis, stop, target or pre-mortem, five months after entry. [Benzinga](https://www.benzinga.com/node/63965987) · [Finviz](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)

## Suggested actions (from YOUR rules, rules.md)

- **DRAWDOWN_REVIEW fired -> NOW**: down −31% vs cost, so revisit the thesis.
- **VALUATION_RICH fired -> NOW**: hold, do not add (based on the stale recorded P/E).
- **Shariah staleness -> NOW, BMNR**: recommend.py marks both REVIEW. Re-screen.
- **VOL_THROTTLE -> BMNR**: ATR 8.5% > 6%, so size down per your rule.
- **COMPLIANCE_GATE does NOT fire on BMNR**, only because the recorded field still says compliant. Nothing automated will escalate this until you update it.
- **TRAIL_STOP** does not fire. It would fire on both names if they were tagged swing/momentum.

*If you execute anything, run `/apply-trade` so holdings and the ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $79.20 | +51.1% | growth_5y 18%, terminal 3%, discount 10% (holding-file overrides) |
| BMNR | −$6.53 | $12.83 | n/m | defaults 5% / 2.5% / 10%; model does not fit a crypto-treasury business |

The NOW upside depends entirely on the 18% growth input. cRPO guidance is already decelerating toward that level, so check it before you lean on it.

## New ideas

`watchlist.md` is still empty, so there was nothing hand-curated to research.
`recommend.py` returned **0 ideas / 0 BUY-CANDIDATEs**, as expected: all 86
machine cards in `setups/` are still `status: draft`, and none is Shariah-verified.

## Draft setups — 50 leads, 22 new DRAFT cards

The 22 new cards are AAPL, AEM, ALNY, AMAT, ASML, BKR, DGII, DIOD, EXPE, FN,
FSLR, FTI, JBL, KLAC, NUE, NXT, PAAS, PSX, SANM, STLD, UI and VIAV. Every card
is `RESEARCH — DRAFT awaiting your review (set status: planned to approve)`.
All levels are formula outputs, and Shariah is UNVERIFIED on every one.

**Catalyst timing note:** every lead's next earnings date is late January to
March 2027. The nearest is **SNX on 2027-01-07** (17 days out), followed by a
cluster from Jan 25 to Jan 28 (BKR, RCL, STX, STLD, LRCX, CLS, TSLA, TER, ASML,
NXT, APH, NUE, AAPL, KLAC, WDC).

Selected LEAD-tier rows (full list in `leads.md`):

| Ticker | Card | R:R | Entry / Target / Stop | Earnings |
|---|---|---|---|---|
| STLD | new | 10.5 | 214.46 / 287.48 / 207.48 | 2027-01-27 |
| LRCX | existing | 16.4 | 186.92 / 331.95 / 178.10 | 2027-01-27 |
| AAPL | new | 5.8 | 339.05 / 360.69 / 337.05 | 2027-01-28 |
| TSLA | existing | 4.4 | 393.38 / 498.58 / 369.57 | 2027-01-27 |
| PSX | new | 3.6 | 248.31 / 297.73 / 234.65 | 2027-02-02 |
| UI | new | 3.1 | 805.33 / 1095.69 / 711.16 | 2027-02-05 |
| AMD | existing | 3.0 | 495.58 / 658.14 / 441.95 | 2027-02-02 |

Several stops sit only 1–3% below entry (AEM, EXPE, AU, AAPL). That inflates
R:R, so a 15–20:1 ratio there is formula noise, not real asymmetry. Widen the
stop to structure before trusting the ratio.

**Shariah flags before spending review time:** PSX, DINO and BKR are
refining/oilfield names, so check the business screen. EXPE is a travel booking
platform that may carry impermissible revenue. AEM, AU, AGI, KGC, PAAS and CDE
belong to the recurring precious-metals cluster. PLTR is not in this run's top 50.

## Follow-ups (priority order)

1. **Re-screen BMNR (business activity specifically) and NOW in Zoya/Musaffa.** Both are stale, and BMNR's flag has been open 4 months.
2. **NOW thesis re-underwrite before the late-Jan Q4 print**: fill in `invalidation`, `initial_stop`, `target_price`, `pre_mortem` and `earnings_plan` thinking. It is 81% of the book with nothing pre-committed.
3. **Decide `trade_type` for both holdings.** As core, they are exempt from the stop rules that would currently be firing.
4. **Fill in the BMNR holding file** (thesis, stop, target, pre-mortem).
5. **Start the ledger** (`/apply-trade` / `transactions.csv`). The FIG sale and BMNR buy are still unlogged.
6. Review the 22 new DRAFT cards at your own pace. None can become buys until you approve them and screen them.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical pre-check, neither a fatwa. Verify in Zoya/Musaffa.

Sources:
- [ServiceNow Shares Drop 48.2% From 52-Week High — Kotak Neo](https://www.kotakneo.com/news/stocks/servicenow-stock-performance-trails-sp500-amid-ai-fear/)
- [What Just Happened To NOW Stock? — Trefis](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)
- [ServiceNow Hit 52-Week Low… Is the Re-Rating Overdone? — TIKR](https://www.tikr.com/blog/servicenow-stock-52-week-low-ai-software-selloff)
- [ServiceNow shares close at $90.04 — Journal Arta](https://journalarta.com/en/2026/12/03/servicenow-shares-close-at-90-04-as-three-session-decline-continues/)
- [BMNR ETH holdings reach 6.109M tokens — Finviz](https://finviz.com/news/433139/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6109-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)
- [BMNR ETH holdings reach 6.10M tokens — Finviz](https://finviz.com/news/430636/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-610-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-95-billion)
- [Bitmine staking update — Webull](https://www.webull.com/news/16052601624462336)
- [BMNR falls as crypto drops — Benzinga](https://www.benzinga.com/node/63965987)
