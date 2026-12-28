# Portfolio Assessment — 2026-12-28

Not financial advice. Decision support only; every buy/sell/hold call is yours.
Verify Shariah status yourself in Zoya/Musaffa before acting.

## The two things that matter

1. **BMNR is listed as not Shariah-compliant by both Zoya and Musaffa.** Your
   Gate 1 maps a confirmed non-compliant holding to **SELL**, absolute. The
   engine still prints HOLD because `holdings/bmnr.md` says `compliant`.
2. **NOW moved from HOLD to REVIEW.** It is down 30.7% vs cost and is 81% of
   the book, with no stop, target or invalidation recorded.

## Verdicts (your rules resolving, not advice)

| | BMNR | NOW |
|---|---|---|
| verdict.py output | HOLD (DEFAULT) | **REVIEW** (DRAWDOWN_REVIEW; VALUATION_RICH also fired) |
| With today's public Shariah screens applied | **SELL** (COMPLIANCE_GATE), once you confirm | REVIEW (unchanged) |
| Price / return vs cost | $13.30 / -13.8% | $79.72 / -30.7% |
| Trailing stop (chandelier) | $11.86 (price is 12% above) | $84.68 (price is **6% below**) |
| R-multiple | n/a, no `initial_stop` | n/a, no `initial_stop` |
| EMA20 | $13.11 (price above) | $83.10 (price below) |
| 6m momentum, skipping last month | -2.6% | -7.8% |
| Conviction (mechanical proxy) | LOW | LOW |
| Reward:risk | -13.6:1, from a DCF that does not fit this business | not computable, price is below the stop |
| Horizon / would buy today? | core / engine says yes, but only because it reads the outdated status | core / **no** |

- Neither position has a price-based exit in force: both resolve to
  `trade_type: core`, which is exempt from TRAIL_STOP, and HARD_STOP needs an
  `initial_stop`. NOW being below its chandelier level therefore fires nothing.
- Portfolio notes: BMNR ATR 6.6% (vol throttle: size down). Concentration rules
  are muted below 4 names, so NOW's 81% weight raises no flag either.

## Snapshot (intraday, 2026-12-28)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $13.30 | 10 | $15.43 | $132.95 | -13.8% | 19.2% |
| NOW | $79.72 | 7 | $114.97 | $558.04 | -30.7% | 80.8% |

**Total $690.99** vs $959.09 cost: **-28.0%** (-$268.10 unrealised).
The 2026-08-19 report had $1,105.51, so -37.5% since. SPUS, your benchmark, went
from $58.62 (week ending Aug 21) to $54.76, about -6.6%. No ledger is available
here, so this covers open positions only and excludes the FIG gain.

## Action flags (priority order)

1. **[Mandate] BMNR compliance.**
   - Zoya, "Last updated: December 28, 2026": "BMNR stock is not
     Shariah-compliant", citing the annual report for the year ended Aug 31, 2026.
   - Musaffa, "As of December 2026": "classified as NOT HALAL".
   - This repo's pre-check also fails it (industry `Capital Markets`). It was
     inconclusive on the first run today when Yahoo refused the metadata, and
     failed on the re-run.
   - These are public web pages. Confirm in the app, since the recorded status
     came from your broker's app.
2. **[Mandate] Both recorded screens are stale** (over 100 days). NOW looks fine:
   Zoya (Dec 28) and Musaffa (December) both list it as compliant.
3. **[Drawdown] NOW -30.7% vs cost**: past your 20% review line.
4. **[Range] NOW near its 52-week low** of $74.24, set Dec 16. The range stored
   in `holdings/now-servicenow.md` ($81.24-$239.62) is out of date; live is
   $74.24-$159.50.

## Per-holding read

### BMNR
**Price story.** It tracks Ethereum, which fell from about $2,515 (week ending
Aug 21) to about $1,543. The company reported 6,117,059 ETH on Dec 27, total
holdings of $10.1B, and about $211M annualised staking revenue.

- *Case to keep:* it is still buying back stock (about 2M shares last week at an
  average $13.48), and price is back above its EMA20.
- *Case to exit:* the compliance gate, which your rules put ahead of any price
  argument. Separately, no thesis, stop or target was ever written down.

**Catalysts:** next earnings ~2027-01-12 (Yahoo estimate); annual meeting 2027-02-09.

### NOW
**What happened.** The stock fell 26.9% on Oct 29, the day after Q3 results.

- Q3 subscription revenue was $3,988M, +21%. cRPO (contracted revenue due within
  12 months) was $13.65B, +20.5%.
- Q4 cRPO growth was guided to 18.5%, against about 19% expected. Analysts cited
  early renewals pulled into Q3, on-premises deals, and AI-disruption fears.
- It kept sliding afterwards, to a $74.24 low on Dec 16. The software ETF (IGV)
  is roughly flat since late August, so most of this is specific to NOW.

*Case to keep:* full-year subscription guidance was raised to $15,780-15,790M;
Q4 revenue guidance is +21.5% in constant currency. Your written "change my
mind" test is growth "meaningfully below ~21-22%" or a guidance cut tied to AI or
Armis. Reported revenue growth has **not** clearly tripped it. Forward P/E is
about 16.7.

*Case to trim or exit:* cRPO is the leading indicator and it is decelerating to
18.5%. Growth now includes acquired Armis revenue, so underlying growth is lower
than the headline. Price is below its EMA20 and chandelier level.

**Catalyst:** Q4 results ~2027-01-27 (Yahoo estimate, unconfirmed). That print
tests the 18.5% cRPO guide directly.

## Suggested actions (from YOUR rules)

- **COMPLIANCE_GATE -> BMNR**: did not fire mechanically. If you confirm the
  Zoya/Musaffa result, your pre-set action is **SELL**.
- **COMPLIANCE_SCREEN -> both**: re-screen before any add.
- **DRAWDOWN_REVIEW -> NOW**: re-test the thesis.
- **VALUATION_RICH -> NOW**: hold, do not add. The stored P/E of 119 is out of
  date; live trailing P/E is about 57, still above your limit of 50.
- **Review cadence -> NOW**: last re-underwritten 2026-06-15, past your 90 days.

*If you execute anything, run `/apply-trade`.*

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $79.71 | +50.1% | growth 18%, terminal 3%, discount 10% |
| BMNR | -$6.53 | $13.30 | n/a | default 5% / 2.5% / 10%; not meaningful for a crypto treasury |

NOW's gap depends on five years of 18% growth, the very assumption the market is
now questioning. It is not evidence of a floor.

## New ideas

**No BUY-CANDIDATEs.** `watchlist.md` is empty and all 89 setup cards are
`draft`. Discovery screened 168 names, excluded 79 on the Shariah pre-check and 3
on liquidity, and kept 50: 41 LEAD, 9 RESEARCH. Full list in `leads.md`.

Top 10 by rank. All are Shariah UNVERIFIED with no edge supplied. Catalysts are
Yahoo earnings dates.

| Ticker | Entry | Target | Stop | R:R | Earnings |
|---|---|---|---|---|---|
| MSFT | 465.67 | 558.36 | 460.72 | 14.0 | 2027-01-27 |
| TSLA | 382.39 | 469.19 | 379.57 | 10.2 | 2027-01-27 |
| SNA | 353.11 | 417.39 | 347.03 | 10.6 | 2027-02-04 |
| AEM | 168.94 | 231.88 | 166.65 | 20.0 | 2027-02-11 |
| FN | 344.37 | 585.77 | 329.99 | 16.8 | 2027-02-01 |
| VIAV | 32.74 | 53.47 | 31.44 | 16.0 | 2027-02-03 |
| DIOD | 80.97 | 125.93 | 77.32 | 12.3 | 2027-02-09 |
| KLAC | 138.76 | 220.08 | 132.50 | 13.0 | 2027-01-28 |
| KEYS | 305.37 | 390.00 | 301.16 | 14.8 | 2027-02-23 |
| DGII | 59.69 | 82.52 | 57.10 | 8.8 | 2027-02-03 |

**Read these ratios sceptically.** They are high mainly because the stops are
very close to price (MSFT and TSLA about 1%), so ordinary daily noise can hit
them. I did not research these companies individually this run.

## Draft setups

Every card is `RESEARCH — DRAFT awaiting your review (set status: planned to approve)`.

- **26 new cards**, dated today: AAPL, AEM, ALNY, AMAT, ASML, BKR, COHR, DDOG,
  DGII, DIOD, FN, HSY, JBL, KEYS, KLAC, NXT, PSX, SANM, SMCIP, SMTC, SNA, STLD,
  TSEM, UI, VIAV, XOM. Each holds its full proposed plan.
- **The 63 older cards are out of date; don't approve them as they stand.** They
  hold July/August prices and their latest dates have passed. MSFT's card says
  entry $392.77 before a July print; it now trades near $466. The scaffold never
  refreshes existing cards. Use `python scripts/scaffold.py TICKER --force`.
- **Skip SMCIP**: it appears to be a Super Micro preferred share, not common
  stock. Its Shariah pre-check was inconclusive.

## Follow-ups

1. Confirm BMNR in Zoya/Musaffa, decide, then update the holding file.
2. Re-underwrite NOW before ~Jan 27: write a stop, an invalidation level and a
   variant view, or decide you no longer hold one.
3. Record NOW's fresh screen date.
4. Engine gaps worth fixing: verdict.py ignores a failed pre-check, and stored
   P/E and 52-week fields go stale silently.

## Run notes

All scripts ran on live Yahoo data; both offline test files pass. `journal.py`
was not run because there is no ledger in this checkout (it is gitignored).
Holding files were not modified.

---

Not a financial advisor. Verify compliance in Zoya/Musaffa.

Sources:
- [Zoya: BMNR](https://zoya.finance/stocks/bmnr) · [Musaffa: BMNR](https://musaffa.com/stock/BMNR/)
- [Zoya: NOW](https://zoya.finance/stocks/now) · [Musaffa: NOW](https://musaffa.com/stock/NOW/)
- [Bitmine holdings release, 2026-12-28](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-117-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-10-1-billion-302975132.html)
- [Bitmine annual meeting — Kalkine](https://kalkine.com/news/announcements/bitmine-calls-feb-9-2027-annual-meeting-holds-61m-eth)
- [ServiceNow Q3 2026 results](https://investor.servicenow.com/news/news-details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx)
- [ServiceNow record drop — The Next Web](https://thenextweb.com/news/servicenow-results-shares-record-drop-crpo-outlook)
- [What just happened to NOW — Trefis](https://www.trefis.com/stock/now/articles/634666/what-just-happened-to-now-stock/2026-12-14)
