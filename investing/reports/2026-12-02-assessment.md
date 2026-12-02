# Portfolio Assessment — 2026-12-02

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status below is the broker app's recorded screen or a
mechanical ratio/business-activity pre-check, neither a fatwa — verify in
Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo; top 50 kept) → `scaffold.py --all-leads` (25 new
DRAFT cards; 25 existing left unchanged) → `prices.py` / `shariah.py` /
`dcf.py` / `signals.py` / `verdict.py` / `recommend.py` — all live, no data
gaps (some Yahoo 429 crumb warnings, non-fatal). Still no `transactions.csv`
/ `journal.csv`, so the discipline guard and `journal.py` stay dormant.

**Since the last report (2026-08-19, ~15 weeks ago):** no trades recorded.
The book has swung from **+15.3% to −19.4%**: NOW fell ~30% after its Q3
print, and BMNR fell with ETH. Both Shariah screens have now gone **stale**.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically — not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down −21.6% vs cost; VALUATION_RICH
also active, recorded P/E ~119 → hold, do not add). Price **$90.11** vs.
$114.97 cost.

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — no reward:risk or stated variant view in the holding file |
| Shariah | **REVIEW** — recorded compliant, but screened 2026-06-09 (>100d, stale) |
| DCF | $119.65 vs $90.11 → +32.8% (assumes 18% 5y growth — see DCF) |
| Trailing stop (chandelier) | $99.13 — **price is ~9% below it** (core position → exempt from TRAIL_STOP) |
| 6m momentum | −10.1% · price at 6% of its 52-week range |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | Re-underwrite: set `thesis_broken`, or fill stop/target/invalidation |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Price **$14.19** vs. $15.43
cost (−8.1%).

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — holding file has no thesis/stop/target |
| Shariah (recorded) | **REVIEW** — broker_app compliant, screened 2026-07-07, now stale |
| Shariah (ratio pre-check) | **FAIL** — industry `Capital Markets` (2nd consecutive run) |
| DCF | −$6.53 intrinsic — not meaningful for an ETH-treasury company (data gap) |
| Trailing stop (chandelier) | $18.11 — **price is ~22% below it** (core → exempt) |
| 6m momentum | +15.6% (skip-last-month; masks the recent slide) |
| Vol throttle | ATR 10.0% — size down per rules |

Portfolio note: only 2 holdings — concentration rules muted until ≥4 names.

## Snapshot (live)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| NOW | $90.11 | 7 | $114.97 | $630.74 | −21.6% | 81.6% |
| BMNR | $14.19 | 10 | $15.43 | $141.85 | −8.1% | 18.4% |

**Total value $772.59** | Cost $959.09 | **Total return −19.4% (−$186.50 unrealised)**

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale** (NOW 2026-06-09, BMNR
   2026-07-07). Re-screen both in Zoya/Musaffa.
2. **[Mandate — carried over, still open] BMNR business-activity pre-check
   FAILS** (`Capital Markets`). It's an ETH treasury: ~6.08M ETH (~4.97% of
   supply), ~5.2M ETH staked, $11.8B total crypto + cash + securities
   (Nov 16). COMPLIANCE_GATE still reads only the recorded field, so the
   pipeline will not escalate this on its own. Per Gate 1, a confirmed fail
   = SELL regardless of P/L.
   [Finviz](https://finviz.com/news/423162/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-608-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-118-billion)
3. **[Drawdown / NOW] −21.6% vs cost → DRAWDOWN_REVIEW fired.** Q3 (Oct 28)
   beat was overshadowed by guidance: cRPO growth guided to 18.5% cc vs 21%
   in Q3; shares −26.9% on Oct 29, then a further −6.5% on Nov 17 in a
   sector-wide AI-disruption selloff (25 of 28 systems-software peers fell).
   Seat-based-pricing fears plus Armis (~$7.6B) and Veza (~$1.2B) deal costs
   weigh on sentiment.
   [Mitrade](https://www.mitrade.com/insights/news/live-news/article-8-2219183-20261030) ·
   [Trefis](https://www.trefis.com/stock/now/articles/626283/what-is-driving-servicenow-stock/2026-11-18) ·
   [24/7 Wall St.](https://247wallst.com/investing/2026/11/10/servicenow-just-dropped-30-in-a-month-stay-the-course-or-just-stay-away/)
4. **[Risk / BMNR] ETH fell ~28% in two weeks** (company release, mid-Nov);
   chairman attributed it to margin selling. ATR 10% triggers the vol throttle.
5. **[Data] NOW holding-file fields are stale**: `last_price` 106.40, `pe`
   119.02, catalyst "Q2 FY2026 earnings" — all pre-date the Q3 print.
   VALUATION_RICH fires off the recorded P/E, not a live one.
6. **[Discovery] ORCL-PD appeared as a lead** — this looks like an Oracle
   debt/preferred-type listing, not common stock. Interest-bearing
   instruments generally fail Shariah screens; likely should be ignored
   (and possibly filtered in `discover.py`).

## Per-holding read

### NOW — ServiceNow
**Case to keep:** Q3 itself beat; growth is decelerating, not collapsing
(18.5% cRPO guide). DCF with the recorded 18% growth assumption puts
intrinsic value ~33% above price. Price sits near the bottom of its 52-week
range. Some coverage frames the selloff as an entry point for patient holders.
[Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/servicenow-got-hammered-wall-street-164128511.html)

**Case to cut/trim:** The thesis ("durable subscription grower; AI-agent
expansion is the driver") is exactly what the market is now questioning —
AI is being priced as a threat to seat-based software, not a tailwind.
Momentum negative, price below the chandelier stop, 81.6% of the book in
one name, and the file still has no stop, target, invalidation, or
pre-mortem to judge it against. DRAWDOWN_REVIEW asks for an explicit
re-underwrite: would you buy this here today?

### BMNR — Bitmine Immersion
**Case to keep:** Still accumulating ETH (+7.6k ETH in a week), large
staking base, buyback in place; down only 8% vs cost.

**Case to flag:** Compliance question unresolved for two runs and now
stale; the stock is a leveraged-ish proxy for ETH (ATR 10%) and the holding
file has no thesis or stop at all.

## Suggested actions (from YOUR rules)

- **DRAWDOWN_REVIEW fired -> NOW**: re-underwrite the thesis (fact: −21.6% vs cost).
- **VALUATION_RICH fired -> NOW**: hold, do not add (recorded P/E ~119).
- **Shariah staleness -> NOW, BMNR**: re-screen (both >100 days old).
- **VOL_THROTTLE -> BMNR**: size down (ATR 10.03%).
- **TRAIL_STOP**: price is below the chandelier level on **both**
  (NOW $90.11 < $99.13; BMNR $14.19 < $18.11) but `trade_type: core` exempts
  both. If either is really a swing position, that rule would fire SELL.
- **COMPLIANCE_GATE**: silent (reads only the recorded field) — see flag #2.

*If you execute anything, run `/apply-trade` so holdings + ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic | Price | Up/(down) | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $90.11 | +32.8% | growth 18% (5y), terminal 3%, discount 10% — management's 18.5% cRPO guide is roughly in line, but any further deceleration erodes this fast |
| BMNR | −$6.53 | $14.19 | n/m | defaults (5%/2.5%/10%) — model doesn't fit a crypto treasury |

## New ideas

`watchlist.md` is still empty, and `recommend.py`'s `ideas` array returned
**0 BUY-CANDIDATEs** — expected, since no setup card has been flipped to
`status: planned` (all cards are `draft`).

## Draft setups — 50 leads, 25 fresh DRAFT cards

`leads.md` refreshed; 25 new DRAFT cards (ALNY, AMAT, APA, COHR, CRH, DIOD,
FN, FRO, FTI, JBL, KEYS, KLAC, LLY, NUE, ORCL-PD, PENG, RDDT, SANM, SMTC,
SNA, TSEM, TXN, UI, VIAV, VLO). Every card is
`RESEARCH — DRAFT awaiting your review (set status: planned to approve)`:
levels are formula outputs, Shariah is `unverified` by construction.

13 leads clear to LEAD tier (R:R ≥ 3 and a catalyst within 60 days):

| Ticker | R:R | Catalyst | Card |
|---|---|---|---|
| AVGO | 4.8:1 | earnings 2026-12-09 | existing |
| CIEN | 5.3:1 | earnings 2026-12-10 | existing |
| JBL | 6.6:1 | earnings 2026-12-16 | new |
| MU | 11.2:1 | earnings 2026-12-17 | existing |
| PENG | 9.1:1 | earnings 2027-01-05 | new |
| NUE | 6.0:1 | earnings 2027-01-25 | new |
| STX | 5.2:1 | earnings 2027-01-26 | existing |
| LRCX | 18.1:1 | earnings 2027-01-27 | existing |
| CLS | 8.3:1 | earnings 2027-01-27 | existing |
| TER | 6.8:1 | earnings 2027-01-27 | existing |
| VLO | 14.2:1 | earnings 2027-01-28 | new |
| KLAC | 6.3:1 | earnings 2027-01-28 | new |
| WDC | 5.7:1 | earnings 2027-01-28 | existing |

Caveats: several very high R:R figures (LRCX 18.1, VLO 14.2 with a stop ~1%
below entry) come from tight formula stops — treat them skeptically. Any
name held through earnings needs a valid `earnings_plan` (gap gate). VLO is
a refiner — fine on business activity in most screens, but verify. **PLTR**
still carries its open government/defense business-activity question.

## Follow-ups (priority order)

1. **Re-screen BMNR and NOW in Zoya/Musaffa** — both stale; BMNR also fails
   the business-activity pre-check for a 2nd run.
2. **Re-underwrite NOW (DRAWDOWN_REVIEW)** — write the variant view, stop,
   target, invalidation; refresh `last_price`/`pe`/catalyst in the file.
3. **Fill BMNR's holding file** (thesis, stop, target, pre-mortem) — still
   empty ~5 months after entry.
4. **Decide whether either holding is really `core`** — the chandelier
   stop is breached on both and only that label is suppressing a SELL.
5. **Ignore / filter ORCL-PD** from discovery (debt-like instrument).
6. **Start the ledger** (`transactions.csv` via `/apply-trade`) — still none;
   FIG sale and BMNR buy remain unlogged.

---
Not financial advice. Verify all Shariah status in Zoya/Musaffa.
