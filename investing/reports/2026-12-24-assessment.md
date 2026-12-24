# Portfolio Assessment — 2026-12-24

Not financial advice. Verdicts are your own `rules.md` resolving mechanically;
every decision is yours. Confirm Shariah status in the Zoya/Musaffa app before acting.

## Verdicts

| Ticker | Engine verdict | What matters |
|---|---|---|
| **BMNR** | HOLD (DEFAULT) | **Do not rely on this HOLD.** Zoya and Musaffa both now list BMNR as not compliant. A confirmed fail is a SELL under your COMPLIANCE_GATE. |
| **NOW** | **REVIEW** (DRAWDOWN_REVIEW), was HOLD | Down 30% vs cost and 80% of the book. The outlook has slowed since August. |

| Mechanical record | BMNR | NOW |
|---|---|---|
| Conviction | LOW (reward:risk -9.6:1, from an unusable DCF target) | LOW (reward:risk not computable; no variant view) |
| Trailing stop (chandelier) | $11.75; price is above it | $84.44; **price is below it** |
| R-multiple | n/a (no `initial_stop` set) | n/a (no `initial_stop` set) |
| 6m momentum, skipping last month | -2.8% | -6.7% |
| "Would buy today?" | Yes, but only because it reads the recorded status | No |
| Next earnings (Yahoo estimate) | 2027-01-12 | 2027-01-27 |

Neither holding file sets `initial_stop`, and both are treated as `core`, which is
exempt from the technical stops. NOW trading below its trailing stop therefore
does not trigger a SELL. BMNR is `core` only by default: its file has no `trade_type`.

## Snapshot (intraday, Dec 24)

| Ticker | Price | Shares | Cost | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $13.90 | 10 | $15.43 | $138.95 | -10.0% | 19.8% |
| NOW | $80.19 | 7 | $114.97 | $561.33 | -30.3% | 80.2% |

**Total $700.28 vs $959.09 cost: -$258.81 (-27.0%).** On Aug 19 it was $1,105.51 (+15.3%).

## Action flags (priority order)

1. **BMNR compliance.**
   - [Zoya](https://zoya.finance/stocks/bmnr): "As of December 24, 2026, BMNR is not Shariah-compliant".
   - [Musaffa](https://musaffa.com/stock/BMNR/): "NOT HALAL" as of December 2026; it says BMNR does not pass its business and financial screening criteria.
   - This repo's pre-check also fails it: industry `Capital Markets`. August's report raised the same flag.
   - Other screeners disagreed in July: search results showed Halal Screener and Amal Invest listing it as halal.
   - Your file still records `compliant` (broker app, 2026-07-07), which is past the 100-day limit. I left it unchanged because recording a screen is your call.
2. **NOW drawdown.** Down 30%, past the 20% review level.
3. **NOW compliance record is stale** (2026-06-09), but the status looks fine: [Zoya](https://zoya.finance/stocks/now) and [Musaffa](https://musaffa.com/stock/NOW/) both list it as compliant. Re-screen and update the date.
4. **BMNR volatility.** ATR is 6.61% of price, above the 6% throttle level.

## Per-holding read

### BMNR
**Case to keep (only if you confirm it is compliant):** it holds
[about 6.116M ETH](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-116-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-9-8-billion-302972652.html)
and total crypto, cash and securities of $9.8B, by its own report. The price is up
from a Dec 16 low of $10.05.

**Case to exit:** the compliance finding. Separately, the stock mostly tracks ETH,
which has fallen from about $2,460 in late August to about $1,580. Projected
staking income has also fallen, from $303M to $240M a year between the December 6
and December 20 updates. The file has no thesis, stop or target.

### NOW
**Case to keep:** Q3 [subscription revenue rose 21% to $3,988M](https://newsroom.servicenow.com/press-releases/details/2026/ServiceNow-Reports-Third-Quarter-2026-Financial-Results/default.aspx),
above the top of guidance, and the full-year outlook was raised. Management blamed
the soft Q4 outlook partly on timing, because a July 1 pricing change pulled
renewals into Q3. Yahoo's mean analyst target is about $147.

**Case to trim or exit:** Q4 cRPO growth (contracted revenue due in the next 12
months) is [guided to 18.5%](https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000095/erq3fy262.htm),
down from 20.5% in Q3. The stock fell 26.9% on Oct 29, which coverage called
[its worst day on record](https://thenextweb.com/news/servicenow-results-shares-record-drop-crpo-outlook).
GAAP subscription gross margin fell to 73.5% from 80%.
KeyBanc is Underweight with an [$80 target](https://www.benzinga.com/trading-ideas/movers/26/12/64220130/servicenow-stock-hits-multi-year-low-whats-driving-the-sell-off).

**Thesis check:** your file says you would change your mind on growth "decelerating
meaningfully below current ~21-22% YoY, or a guidance cut tied to AI-agent or Armis
traction". Q3 revenue growth of 21% does not meet that. The 18.5% cRPO guide is an
early warning that it could. Whether it counts is your call.

## Rules that fired

- **DRAWDOWN_REVIEW -> NOW:** review whether the thesis still holds.
- **VALUATION_RICH -> NOW:** hold, do not add. The file's P/E of 119 is out of date; Yahoo shows about 58, still above your limit of 50.
- **COMPLIANCE_SCREEN -> both:** screens are over 100 days old, so re-screen before adding.
- **COMPLIANCE_GATE -> BMNR:** has *not* fired, because it reads only your recorded status. It will fire if you record `status: non-compliant` (spelled with the hyphen; the engine ignores other spellings).
- **Concentration:** muted below 4 names. NOW at 80% is far above the 22% cap that would otherwise apply.

If you execute anything, run `/apply-trade` so the holdings and ledger stay in sync.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $80.18 | +49.2% | 18% growth for 5 years, 3% terminal, 10% discount |
| BMNR | -$6.53 | $13.90 | not meaningful | Model does not fit a crypto-treasury company |

NOW's gap depends on 18% growth for five years. With cRPO guided to 18.5%, there
is little margin for error in that input.

## New ideas

**No BUY-CANDIDATEs.** `watchlist.md` is empty, and all 89 setup cards are still
`draft` and Shariah-unverified. Discovery screened 162 names and kept 50 (36 LEAD,
14 RESEARCH); see `leads.md`.

**Treat the high reward:risk figures with caution.** Discovery uses the 52-week high
as the target, so a stock that has halved scores well simply because it fell. The
cards' own targets are only 1.5x the risk. I did not research individual leads.

Every card below is **RESEARCH — DRAFT awaiting your review (set `status: planned`
to approve)**. Levels are formula outputs. The R:R column is discovery's figure
(to the 52-week high), not the card's. Trigger, stop, invalidation and gap-plan
text is in each `setups/<ticker>.md`.

- **JBL's card is not usable:** its entry ($273.35) is below its stop ($278.00), so it has no target.
- **Gold miners (AEM, AU, AGI, KGC, PAAS, CDE):** earlier reports raised an open compliance question about their financing. It is still open.

### New draft cards

| Ticker | Setup | Entry | Stop | Target | Discovery verdict | R:R | Earnings (est.) |
|---|---|---|---|---|---|---|---|
| HSY | earnings_run | 174.29 | 168.97 | 182.29 | LEAD | 9.66 | 2027-02-04 |
| SNA | earnings_run | 352.76 | 346.77 | 361.74 | LEAD | 10.73 | 2027-02-04 |
| AEM | earnings_run | 171.43 | 166.37 | 179.01 | LEAD | 12.63 | 2027-02-11 |
| FN | earnings_run | 351.55 | 325.81 | 390.16 | LEAD | 9.83 | 2027-02-01 |
| KLAC | earnings_run | 140.27 | 131.08 | 154.05 | LEAD | 9.44 | 2027-01-28 |
| PAAS | earnings_run | 34.02 | 32.99 | 35.56 | LEAD | 12.58 | 2027-02-17 |
| VIAV | earnings_run | 33.83 | 31.17 | 37.82 | LEAD | 8.01 | 2027-02-03 |
| DGII | earnings_run | 59.89 | 56.93 | 64.34 | LEAD | 8.09 | 2027-02-03 |
| DIOD | earnings_run | 81.38 | 76.26 | 89.07 | LEAD | 8.7 | 2027-02-09 |
| AMAT | earnings_run | 300.14 | 292.34 | 311.84 | LEAD | 20.0 | 2027-02-11 |
| ASML | earnings_run | 1360.71 | 1283.86 | 1475.98 | LEAD | 6.85 | 2027-01-27 |
| KEYS | pullback | 307.5 | 299.36 | 319.7 | RESEARCH | 7.15 | 2027-02-23 |
| SMTC | pullback | 112.53 | 103.35 | 126.3 | RESEARCH | 8.15 | 2027-03-15 |
| SANM | earnings_run | 176.44 | 161.66 | 198.61 | LEAD | 6.29 | 2027-02-01 |
| UI | earnings_run | 838.39 | 754.11 | 964.82 | LEAD | 3.04 | 2027-02-05 |
| ALNY | earnings_run | 173.88 | 164.39 | 188.11 | LEAD | 6.96 | 2027-02-11 |
| COHR | earnings_run | 259.3 | 229.12 | 304.57 | LEAD | 5.9 | 2027-02-03 |
| STLD | earnings_run | 222.92 | 210.0 | 242.3 | LEAD | 4.98 | 2027-01-27 |
| NXT | earnings_run | 75.56 | 68.39 | 86.33 | LEAD | 5.22 | 2027-01-27 |
| TSEM | earnings_run | 134.67 | 121.01 | 155.17 | LEAD | 7.51 | 2027-02-10 |
| BKR | earnings_run | 48.95 | 45.66 | 53.89 | LEAD | 4.31 | 2027-01-25 |
| PSX | earnings_run | 253.9 | 236.42 | 280.11 | RESEARCH | 2.55 | 2027-02-02 |
| JBL | pullback | 273.35 | 278.0 | none | RESEARCH | 5.23 | 2027-03-17 |
| FSLR | pullback | 150.03 | 137.41 | 168.95 | RESEARCH | 5.43 | 2027-02-23 |
| DDOG | earnings_run | 196.45 | 174.49 | 229.38 | LEAD | 4.71 | 2027-02-11 |
| FTI | pullback | 61.1 | 58.87 | 64.44 | RESEARCH | 4.25 | 2027-02-25 |

### Existing draft cards, now out of date

| Ticker | Card entry | Price now | Drift | Fresh stop / target | Verdict | R:R | Earnings (est.) |
|---|---|---|---|---|---|---|---|
| AU | 84.05 | 76.28 | -9% | 75.36 / 105.97 | LEAD | 20.0 | 2027-02-18 |
| AGI | 32.09 | 27.91 | -13% | 27.31 / 38.5 | LEAD | 17.75 | 2027-02-17 |
| NVDA | 219.16 | 142.4 | -35% | 135.78 / 222.2 | RESEARCH | 12.06 | 2027-02-24 |
| KGC | 26.22 | 18.75 | -28% | 18.23 / 26.0 | LEAD | 13.68 | 2027-02-17 |
| TER | 379.52 | 223.31 | -41% | 212.52 / 383.25 | LEAD | 14.81 | 2027-01-27 |
| LRCX | 318.77 | 180.66 | -43% | 177.66 / 303.11 | LEAD | 20.0 | 2027-01-27 |
| FORM | 119.61 | 74.33 | -38% | 72.26 / 128.7 | LEAD | 20.0 | 2027-02-03 |
| KLIC | 119.61 | 56.89 | -52% | 56.54 / 87.93 | LEAD | 20.0 | 2027-02-03 |
| SIMO | 318.86 | 155.16 | -51% | 147.74 / 260.55 | LEAD | 14.21 | 2027-02-02 |
| CDE | 16.99 | 12.47 | -27% | 11.92 / 18.69 | LEAD | 11.2 | 2027-02-17 |
| CNQ | 42.86 | 46.28 | +8% | 44.94 / 55.7 | RESEARCH | 7.01 | 2027-03-04 |
| DINO | 96.76 | 88.58 | -8% | 84.33 / 118.64 | LEAD | 7.08 | 2027-02-17 |
| ASTS | 67.94 | 28.18 | -59% | 27.5 / 54.7 | RESEARCH | 20.0 | 2027-03-01 |
| VICR | 228.67 | 132.5 | -42% | 131.62 / 239.68 | LEAD | 20.0 | 2027-02-16 |
| ALAB | 432.74 | 210.93 | -51% | 186.49 / 402.65 | LEAD | 7.84 | 2027-02-09 |
| MU | 1032.92 | 770.0 | -25% | 705.71 / 1254.07 | RESEARCH | 7.53 | 2027-03-24 |
| WDC | 497.8 | 362.7 | -27% | 315.9 / 588.2 | LEAD | 4.82 | 2027-01-28 |
| CLS | 330.46 | 231.84 | -30% | 202.49 / 385.38 | LEAD | 5.23 | 2027-01-27 |
| SNX | 252.66 | 242.81 | -4% | 220.1 / 298.29 | RESEARCH | 2.44 | 2027-01-07 |
| CIEN | 396.16 | 271.14 | -32% | 245.55 / 463.46 | RESEARCH | 7.52 | 2027-03-11 |
| TTMI | 132.97 | 69.51 | -48% | 62.0 / 120.34 | LEAD | 6.77 | 2027-02-03 |
| STX | 874.13 | 607.52 | -31% | 516.62 / 998.79 | LEAD | 4.3 | 2027-01-26 |
| DLO | 14.35 | 12.99 | -9% | 12.08 / 16.14 | RESEARCH | 3.45 | 2027-03-17 |
| APH | 163.18 | 78.75 | about -3% after 2:1 split | 75.01 / 89.79 | RESEARCH | 2.95 | 2027-01-27 |

The older cards were not regenerated, so their entry, stop and target levels are
from July or August. Do not approve one without refreshing it
(`scaffold.py --force` overwrites a card).

## Data notes

- Yahoo intermittently refused company-profile lookups. The first discovery run
  therefore skipped the business screen and let through Evercore (investment bank)
  and Allstate (insurer). I discarded it and reran with every lookup resolved;
  79 names were excluded on compliance instead of 74.
- **Underlying gap:** `discover.py` keeps a name when its business check is unknown,
  and does not say so. It could happen again. I did not change the code.
- SPUS (halal ETF) holdings could not be fetched in either run, so every lead comes
  from the two general Yahoo screens, not a pre-screened halal fund.
- There is no `transactions.csv` or `journal.csv`, so performance against a Shariah
  benchmark cannot be measured.

## Follow-ups

1. Confirm BMNR in the Zoya/Musaffa app, then update the file. If it fails, your rule is SELL.
2. Decide on NOW: does the 18.5% guide break your thesis? Set an `initial_stop` and `invalidation` before the ~Jan 27 earnings.
3. Re-screen NOW and update its `screened` date and P/E.
4. Log the past FIG and BMNR trades with `/apply-trade`.

---
Not a financial advisor. Verify all compliance in Zoya/Musaffa.
