# Portfolio Assessment — 2026-12-03

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is the broker app's recorded screen or a
mechanical ratio pre-check, neither a fatwa — verify in Zoya/Musaffa before
acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 168-name raw pool, 4 dropped on liquidity, 72
dropped on the Shariah ratio knockout, top 50 kept) → `scaffold.py --all-leads`
(23 new DRAFT cards; existing cards left unchanged) → `prices.py` / `shariah.py`
/ `dcf.py` / `signals.py` / `verdict.py` / `recommend.py`. All of them ran live.
**Partial data gap:** Yahoo returned HTTP 401/429 on the quote-summary endpoint
during `shariah.py`, so the **business-activity** half of the ratio pre-check
came back `business_ok: null` for both holdings. The debt and liquidity ratios
did come back. Still no `transactions.csv`, so the discipline guard stays
dormant.

**Since the last report (2026-08-19):** no trades were recorded in `holdings/`.
Both positions have fallen sharply: the book went from +15.3% to about −21.9%.

## Verdicts (lead with this)

These are your `rules.md` rules resolving mechanically, not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −23.8% vs cost; VALUATION_RICH
also fires -> hold, do not add). Price **$87.65**, 4% of the way up its 52-week
range ($81.24–$239.62).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — no stated reward:risk or variant view in the holding file |
| Shariah | **REVIEW** — recorded compliant, but screened 2026-06-09 (>100d, stale) |
| Target / method | $119.65 — DCF intrinsic value (+36.5%) |
| Chandelier trailing stop | $98.99 — **price is ~11.5% BELOW it** (does not fire: `trade_type: core` is exempt) |
| 6m momentum (skip last month) | −8.5% |
| Would buy here today? | **No** per recommend.py (stale Shariah screen + VALUATION_RICH) |
| What changes verdict | `thesis_broken: true`, a SELL trigger, or the Shariah screen flipping |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Price **$13.55**, −12.2% vs
$15.43 cost (it was +33.1% at the last report).

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — holding file has no thesis, stop, target or pre-mortem |
| Shariah | **REVIEW** — recorded compliant, screened 2026-07-07, now stale; the business-activity FAIL flagged last run is **still unresolved** (this run's pre-check couldn't evaluate business activity — data gap, not a pass) |
| Target / method | DCF −$6.53 (meaningless for a crypto-treasury business — see DCF) |
| Chandelier trailing stop | $18.17 — **price is ~25% BELOW it** (core-exempt, does not fire) |
| 6m momentum | +14.8% |
| ATR | 10.4% — VOL_THROTTLE note: size down |
| Would buy here today? | recommend.py says yes, but it reads only the recorded Shariah field |

- Portfolio notes: only 2 holdings, so the concentration rules don't apply until there are at least 4; `BMNR ATR 10.36% — size down per vol throttle`.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| NOW | $87.65 | 7 | $114.97 | $613.55 | −23.8% | 81.9% |
| BMNR | $13.55 | 10 | $15.43 | $135.45 | −12.2% | 18.1% |

**Total value $749.00** · cost $959.09 · **−$210.09 (−21.9%) unrealised**.
NOW at 81.9% is about 4x the ~20% concentration cap in `watchlist.md`'s hard rules.

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale.** recommend.py has moved both to
   `REVIEW` (screens older than 100 days). Re-screen NOW and BMNR in Zoya/Musaffa.
2. **[Mandate — carried over, still open] BMNR business-activity question.** Last
   run's pre-check classified BMNR as `Capital Markets`, and the core business
   failed the screen. It is an ETH-treasury/staking company, with ~5.9M ETH and
   ~5.07M staked as of Sept 2026. This run couldn't re-check it because of a
   Yahoo 401. COMPLIANCE_GATE still reads only the recorded field, so nothing
   automated will re-raise this.
3. **[Rule fired] NOW DRAWDOWN_REVIEW** (−23.8%). Do the "would I buy here
   today?" re-underwrite. The holding file still has null `invalidation`,
   `initial_stop`, `target_price` and `pre_mortem`. Its own "what would change my
   mind" text says *"subscription growth decelerating meaningfully below ~21-22%
   YoY"*, and the Q4 guide now points to cRPO growth of ~18.5% (see below).
4. **[Concentration] NOW = 81.9%** of the book vs the ~20% cap in your watchlist hard rules.
5. **[Valuation] NOW P/E ~119** is the *recorded* figure from June. It's likely
   stale after a ~60% fall from the 52w high. VALUATION_RICH is firing on old data,
   so refresh `pe` in the holding file.

## Per-holding read

### NOW — ServiceNow
**Facts against the recorded thesis:** the stock fell ~30% in the month after
the Q3 2026 report (Oct 28): an EPS miss, plus Q4 guidance for cRPO growth
slowing to **18.5%**. It fell another 6.5% on Nov 17 in a sector-wide
AI-disruption selloff (25 of 28 systems-software peers fell). Concerns include
Armis/Veza integration risk and AI eroding seat-based pricing. Your written
invalidation is growth falling meaningfully below ~21-22%. The guide puts it
in that zone, so the re-underwrite is on you.
**Case to keep:** the 2026 AI net-new-ACV target was raised to $1.7B. The DCF
(18% growth) shows +36.5% to $119.65. The price is near the 52w low, which
could be value or a falling knife. The next earnings are expected in late
January 2027 (unconfirmed, ~55d, so inside the 60d horizon).
[24/7 Wall St.](https://247wallst.com/investing/2026/11/10/servicenow-just-dropped-30-in-a-month-stay-the-course-or-just-stay-away/) ·
[Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18) ·
[Mitrade](https://www.mitrade.com/insights/news/live-news/article-8-2219183-20261030)

### BMNR — Bitmine Immersion
**Case to keep:** large ETH treasury (~5.93M ETH and ~$15.7B crypto+cash per the
Sept 8 update) and ongoing buybacks. 6m momentum is still positive (+14.8%).
**Case to flag:** the price has gone from $20.54 to $13.55 since the last report.
ATR is 10%, so it is a very volatile position. The business-activity Shariah
question is unresolved, and the holding file has no thesis, stop or invalidation
to judge it against. I found no December 2026 news; the latest found was
September, and earnings were reported ~Nov 21.
[Finviz](https://finviz.com/news/413195/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-606-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-145-billion) ·
[Stocktwits](https://stocktwits.com/symbol/BMNR/news)

## Suggested actions (from YOUR rules)

- **Rule DRAWDOWN_REVIEW fired -> NOW**: your pre-set action is to re-underwrite the thesis.
- **Rule VALUATION_RICH fired -> NOW**: hold, do not add. This is based on a stale recorded P/E.
- **Shariah staleness (recommend.py) -> NOW, BMNR**: re-screen before any add.
- **TRAIL_STOP**: doesn't fire (both `core`), even though both prices sit below their chandelier levels.
- **VOL_THROTTLE -> BMNR**: size down if you add.

*If you execute anything, run `/apply-trade` so holdings and the ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $87.68 | +36.5% | growth 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $13.54 | n/m | default 5%/2.5%/10%. A cash-flow DCF doesn't fit an ETH treasury, so treat this as a data gap |

NOW's 18% growth assumption is now about equal to the guided cRPO growth (18.5%). Any further slowdown lowers the DCF value.

## New ideas

`watchlist.md` is still empty. `recommend.py` returned **0 BUY-CANDIDATEs**
because all 86 cards in `setups/` are `draft`, and none has been flipped to `planned`.

## Draft setups — 50 leads, 23 new DRAFT cards

All of these are **RESEARCH — DRAFT awaiting your review (set status: planned
to approve)**. Every level is a formula output, Shariah is UNVERIFIED, and EDGE
is not supplied. 14 leads clear the LEAD tier and 36 are RESEARCH (capped by
the asymmetry or catalyst gate):

| Ticker | R:R | Entry / Stop / Target | Catalyst (earnings) | Days |
|---|---|---|---|---|
| BKR | 19.8:1 | 49.37 / 48.44 / 67.75 | 2027-01-25 | 53 |
| ASML | 17.5:1 | 1365.55 / 1359.89 / 1993.50 | 2027-01-27 | 55 |
| VLO | 9.6:1 | 357.00 / 346.30 / 460.05 | 2027-01-28 | 56 |
| LRCX | 7.7:1 | 211.85 / 189.37 / 384.68 | 2027-01-27 | 55 |
| CLS | 6.1:1 | 236.97 / 200.92 / 457.79 | 2027-01-27 | 55 |
| PENG | 6.1:1 | 46.99 / 39.95 / 89.86 | 2027-01-05 | 33 |
| JBL | 5.4:1 | 261.71 / 235.61 / 403.63 | 2026-12-16 | 13 |
| MU | 4.8:1 | 767.10 / 665.10 / 1255.48 | 2026-12-17 | 14 |
| WDC | 4.8:1 | 335.45 / 278.10 / 608.40 | 2027-01-28 | 56 |
| KLAC | 4.6:1 | 154.90 / 131.07 / 264.94 | 2027-01-28 | 56 |
| STX | 4.5:1 | 589.37 / 479.00 / 1080.71 | 2027-01-26 | 54 |
| TER | 4.4:1 | 257.94 / 208.77 / 475.13 | 2027-01-27 | 55 |
| AVGO | 4.2:1 | 343.47 / 308.01 / 493.49 | 2026-12-09 | 6 |
| CIEN | 3.6:1 | 301.12 / 232.42 / 550.93 | 2026-12-10 | 7 |

**Flags before spending review time:**
- **BKR, ASML, VLO**: their stops sit within ~1–2% of entry, which inflates the R:R. Those ratios are formula artefacts, not real asymmetry.
- **AVGO, CIEN, JBL, MU**: earnings fall inside a swing window, so each needs a valid `earnings_plan` (gap plan) or GAP_PLAN_MISSING applies.
- **Semis cluster** (ASML, LRCX, KLAC, TER, MU, AVGO, WDC, STX, CLS…): per your watchlist note this is **one correlated bet**, not several.
- **VLO, PSX, BKR, FRO, APA** (energy/refining/shipping) and **AEM, IAG, AR, CVE** (miners/E&P): these need a real business screen, as before.
- **ORCL-PD and SMCIP** are non-common-stock symbols (no earnings data) that leaked into the pool. Their draft cards (`setups/orcl-pd.md`, `setups/smcip.md`) are noise — consider filtering such symbols in `discover.py`.

Full list in `leads.md`.

## Follow-ups (priority order)

1. **Re-screen NOW and BMNR in Zoya/Musaffa.** Both are stale. For BMNR, settle the business-activity question specifically.
2. **NOW re-underwrite (DRAWDOWN_REVIEW).** Check the guided ~18.5% cRPO growth against your own invalidation text. Fill in `invalidation`, `initial_stop`, `target_price` and `pre_mortem`, and refresh `pe` / `last_price`.
3. **BMNR holding file:** it still has no thesis, stop, target or pre-mortem, five months after entry.
4. **Concentration:** NOW is at 81.9% vs the ~20% cap. That's your call, but it is outside your own written rule.
5. **NOW earnings ~late Jan 2027** (unconfirmed). Write a gap plan if you're holding through it.
6. **Housekeeping:** 23 new DRAFT cards (86 total, 0 planned). Filter preferred/odd symbols out of discovery.
7. **Ledger:** start `transactions.csv` via `/apply-trade` to unlock the discipline guard.

---
Not financial advice. Verify every Shariah status in Zoya/Musaffa before acting.
