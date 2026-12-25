# Portfolio Assessment — 2026-12-25

Not financial advice. Decision support only — every buy/sell/hold call is yours.
Verify Shariah status yourself in Zoya/Musaffa. Prices are Dec 24 closes.

## Verdicts (your rules resolving)

**BMNR -> HOLD mechanically (DEFAULT) — but Zoya now lists it as NOT Shariah-compliant.**
[Zoya's public page](https://zoya.finance/stocks/bmnr), dated December 25, 2026, says
"BMNR is not Shariah-compliant". `holdings/bmnr.md` still says `compliant`
(broker app, 2026-07-07), which is the only reason COMPLIANCE_GATE did not fire.
If you confirm and record the new status, your rule resolves to **SELL**.

**NOW -> REVIEW** (DRAWDOWN_REVIEW: down 30% vs cost). VALUATION_RICH also fired (do not add).

| Mechanical proxies, not real conviction | BMNR | NOW |
|---|---|---|
| Price | $13.70 | $80.26 |
| Trailing stop (chandelier) | $11.75 (price 16.6% above) | $84.44 (price **4.9% below**) |
| R-multiple | n/a — no `initial_stop` | n/a — no `initial_stop` |
| 6m momentum (skip last month) | -2.8% | -6.7% |
| Conviction | LOW | LOW |
| Target / method | DCF, not usable (below) | $119.65, DCF |
| Reward:risk | not meaningful | not computable: price is already below the stop |
| Recorded Shariah screen | stale (>100 days) and contradicted | stale (>100 days); Zoya still says compliant |
| Would buy today? (mechanical) | "true", but it reads only the recorded status — disregard | false |

- NOW's TRAIL_STOP does not fire because the position is tagged `trade_type: core`.
- Volatility throttle: BMNR's ATR is 6.72% of price (limit 6%) — size down.
- Only 2 holdings, so concentration rules stay muted until there are 4.

## Snapshot

| Ticker | Shares | Cost | Price | Value | Return | Weight | Since Aug 19 report |
|---|---|---|---|---|---|---|---|
| BMNR | 10 | $15.43 | $13.70 | $137.00 | -11.2% | 19.6% | -33.3% |
| NOW | 7 | $114.97 | $80.26 | $561.82 | -30.2% | 80.4% | -37.6% |

**Total $698.82 vs $959.09 cost: -27.1% (-$260.27 unrealised).** The Aug 19 report had
$1,105.51 (+15.3%). SPUS, your Shariah benchmark, fell 5.7% over the same period.

## Action flags (priority order)

1. **[Mandate] BMNR compliance.** Zoya's current verdict matches this repo's business
   pre-check, which has failed it since August (industry "Capital Markets"). Other
   screeners disagree: [Halal Terminal](https://www.halalterminal.com/stocks/BMNR) says
   non-compliant, while [Halal Screener](https://halalscreener.app/en/stock/BMNR) says
   halal on a July 6 screen. Musaffa's verdict is locked, so not checked.
2. **[Purification] BMNR dividend.** $0.01/share is
   [payable Dec 29 to holders of record Dec 8](https://finviz.com/news/427309/bitmine-immersion-technologies-announces-cash-dividend-of-001-per-share-of-common-stock):
   $0.10 on 10 shares, if you held them that day. Zoya says to donate dividends from
   non-compliant stocks.
3. **[Drawdown] NOW is 80% of the book**, down 30%, below its trailing stop, with no
   `initial_stop`, `target_price` or `invalidation` recorded.
4. **[Stale] Both recorded Shariah screens are over 100 days old.**

## Per-holding read

### NOW — ServiceNow
**What happened:** shares fell 27% on Oct 29, their
[worst day on record](https://www.cnbc.com/2026/10/29/servicenow-now-earnings-q3-2026.html),
after Q3 results. Contracted backlog growth (cRPO) was guided to about 18.5% for Q4, from
20.5% in Q3, which revived fears of AI disruption. December brought more lows (52-week low
$74.24 on Dec 16) after
[Adobe's weak guidance](https://www.tikr.com/blog/servicenow-sinks-11-in-a-week-to-a-new-52-week-low-after-adobes-guide-is-the-selling-overdone)
and a [KeyBanc downgrade](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-reaches-new-1-year-low-following-analyst-downgrade-2026-12-16/).

- **Case to keep:** Q3 revenue still grew 20.5% and full-year guidance was raised. Live
  forward P/E is about 17. DCF shows +49%, though it assumes 18% growth for 5 years.
  Cantor and Piper Sandler remain positive.
- **Case to trim/exit:** your file says a meaningful slowdown below ~21-22% subscription
  growth, or a guidance cut tied to AI, would change your mind. The cRPO outlook points
  that way, although cRPO is not subscription revenue. The software ETF IGV is up 2.0%
  since Aug 19, so this is not just the sector.
- **Next catalyst:** Q4 earnings, estimated Jan 27, 2027 (33 days; not company-confirmed).

### BMNR — Bitmine Immersion
- **Case to keep:** up 28.5% from its Dec 16 close. It held
  [6.09M ETH and $11.1B in total holdings](https://www.sec.gov/Archives/edgar/data/0001829311/000149315226053668/ex99-1.htm)
  as of Nov 22, with staking revenue projected at about $245M a year.
- **Case to exit:** compliance, which your framework treats as absolute. The price also
  follows ETH (down 30.4% since Aug 19), and the holding file has no thesis, stop or target.
- **Next catalyst:** earnings, estimated Jan 12, 2027.

## Suggested actions (from YOUR rules)

- COMPLIANCE_GATE -> **pending** for BMNR: fires as SELL once the status is updated.
- DRAWDOWN_REVIEW fired -> NOW: revisit the thesis.
- VALUATION_RICH fired -> NOW: do not add. It uses the recorded P/E of 119; live trailing
  P/E is about 57, still above your limit of 50.

If you execute anything, run `/apply-trade` so holdings and ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $80.26 | +49.1% | growth 18%, terminal 3%, discount 10% |
| BMNR | -$6.53 | $13.70 | not usable | default 5% / 2.5% / 10%; the model does not fit an ETH treasury |

## New ideas

**0 BUY-CANDIDATEs.** `watchlist.md` is empty and no setup card is `planned`.
Discovery drew on 162 names, dropped 75 on the Shariah pre-check and 3 on liquidity, and
wrote 50 to `leads.md`. **Ignore three of them — EVR (investment bank), ALL (insurer) and
NU (bank): AVOID.** They fail the business screen and got through a bug (below). EVR is
ranked #1. That leaves 35 LEAD and 12 RESEARCH, all Shariah UNVERIFIED with no edge supplied.

Top 10 remaining, by discovery rank:

| Ticker | R:R | Entry / target / stop | Earnings (est.) |
|---|---|---|---|
| HSY | 8.9 | 174.74 / 226.63 / 168.93 | 2027-02-04 |
| AEM | 12.6 | 171.45 / 235.30 / 166.37 | 2027-02-11 |
| FN | 11.2 | 348.47 / 604.08 / 325.73 | 2027-02-01 |
| VIAV | 9.3 | 33.46 / 55.22 / 31.13 | 2027-02-03 |
| KLAC | 11.2 | 138.60 / 225.53 / 130.82 | 2027-01-28 |
| KEYS | 9.4 | 307.63 / 389.90 / 298.86 | 2027-02-23 |
| ASML | 8.4 | 1344.54 / 1878.64 / 1280.90 | 2027-01-27 |
| DGII | 9.1 | 59.49 / 83.03 / 56.89 | 2027-02-03 |
| AU | 20.0 | 76.19 / 105.88 / 75.36 | 2027-02-18 |
| DIOD | 10.4 | 80.46 / 125.92 / 76.10 | 2027-02-09 |

These ratios are flattering: targets are formula-based and many stops sit very close to
price. Semiconductor/hardware and gold names dominate; treat each group as one bet. I did
not research individual leads this run.

## Draft setups

RESEARCH — DRAFT awaiting your review (set `status: planned` to approve).

- **25 new drafts:** HSY AEM FN VIAV KLAC KEYS ASML DGII DIOD PAAS AMAT SMTC ALNY SANM TSEM
  COHR NXT STLD UI BKR PSX JBL DDOG FSLR FTI. Full plans are in `setups/`.
- **63 older drafts are all out of date:** every one is built on a catalyst that has
  passed, so do not use their prices. For names still in `leads.md`, refresh with
  `scaffold.py <TICKER> --force`.

## Tool issue found (not fixed)

`scripts/shariah.py` `ratio_precheck()` can return `ok: True` when the industry lookup
fails (for example, Yahoo rate-limiting), and the card then says "business OK". An unknown
should stay unknown. I re-checked all 50 leads: the other 47 pass the industry check.
The three draft cards created for EVR, ALL and NU were removed.

## Follow-ups

1. Confirm BMNR in the Zoya app, then update `holdings/bmnr.md` and decide.
2. Re-underwrite NOW before Jan 27: set `initial_stop`, `invalidation` and `target_price`.
3. Re-screen NOW in the app and update its date.
4. Fix the pre-check bug.
5. No `transactions.csv` in this checkout (it is git-ignored), so the net-of-cost
   discipline check could not run.

---
Not a financial advisor. Shariah statuses here are third-party or mechanical screens, not a
fatwa — verify in Zoya/Musaffa.
