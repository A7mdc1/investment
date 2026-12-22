# Portfolio Assessment — 2026-12-22

Not financial advice. Decision support only — every buy/sell/hold call is yours.
Nothing here is a Shariah ruling; verify in Zoya/Musaffa.

## Verdicts (your rules resolving, not advice)

| Holding | Verdict | Rule | Price | vs cost | Trailing stop (chandelier) | R-multiple | 6m momentum (skip last month) |
|---|---|---|---|---|---|---|---|
| **BMNR** | **REVIEW** | DRAWDOWN_REVIEW: down 21% | $12.15 | -21.2% | $12.42 — price **2.1% below** | n/a (no stop set) | -7.4% |
| **NOW** | **REVIEW** | DRAWDOWN_REVIEW: down 32% (also VALUATION_RICH) | $77.62 | -32.5% | $83.39 — price **6.9% below** | n/a (no stop set) | -6.6% |

Both were HOLD on 2026-08-19. TRAIL_STOP does not fire because both are treated as
`core` trades, which are exempt (BMNR only by default: its file sets no `trade_type`).
Neither has an `initial_stop`, so **no price level currently triggers a SELL on either holding**.

Mechanical PM record (proxies, not a real conviction call):

| | BMNR | NOW |
|---|---|---|
| Conviction | LOW — thesis missing | LOW — no variant view |
| Reward:risk | not computable (price is under the stop proxy) | not computable (same) |
| Target proxy (DCF) | -$6.53 — meaningless here | $119.65 |
| Would buy here today? | No | No |
| Shariah record | compliant, screened 2026-07-07 — **stale** | compliant, screened 2026-06-09 — **stale** |

Portfolio notes: BMNR daily ATR is 8.7% (vol throttle: size down). Concentration
rules are muted below 4 names, but NOW is 81.7% of the book against a 22% cap.

## Snapshot

| Ticker | Shares | Cost | Price | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | 10 | $15.43 | $12.15 | $121.55 | -21.2% | 18.3% |
| NOW | 7 | $114.97 | $77.62 | $543.34 | -32.5% | 81.7% |

**Total $664.89** against $959.09 cost: **-$294.20 (-30.7%)** unrealised.
Since the 2026-08-19 report ($1,105.51) the same shares are down **39.9%**; SPUS
fell about 7.8% (price only) over that period. Prices are intraday, 22 December.

## Action flags (priority order)

1. **[Mandate] BMNR fails the business-activity pre-check — still unresolved since August.**
   Yahoo classifies it Financial Services / Capital Markets, a knockout in `shariah.py`.
   The recorded `compliant` status is now stale too. Outside screeners conflict:
   [Halal Terminal](https://www.halalterminal.com/stocks/BMNR) (24 Nov) fails its
   business activity; [Halal Screener](https://halalscreener.app/en/stock/BMNR) (6 July)
   passed it; [Zoya's public page](https://zoya.finance/stocks/bmnr) read as contradictory
   in search results; Musaffa's verdict was not visible. The company also has a
   [9.50% perpetual preferred](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-116-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-9-8-billion-302972652.html).
   Under your rules, a confirmed fail means SELL regardless of price.
2. **[Mandate] NOW's screen is stale** (196 days; limit 100). Its pre-check is clean:
   Software - Application, debt 3% and liquid assets 7.8% of market cap.
3. **[Drawdown] Both holdings are past the 20% review line** and below their trailing-stop levels.
4. **[Catalyst] NOW reports around 2027-01-27**, BMNR around 2027-01-12. Both are Yahoo
   estimates, not confirmed. NOW fell 26.9% on its last print.

## Per-holding read

### NOW
**What happened:** NOW fell 26.9% on 29 October. Q3 itself was ahead of guidance
([8-K](https://www.sec.gov/Archives/edgar/data/0001373715/000137371526000092/erq3fy26.htm)):
subscription revenue $3,988M (+20.5% constant currency) and cRPO $13.65B (+21% cc).
The Q4 guide for cRPO growth, 18.5%, came in below the roughly 19-20% analysts expected
([The Next Web](https://thenextweb.com/news/servicenow-results-shares-record-drop-crpo-outlook)).
The stock kept sliding, to a $75.55 close on 11 December.

**Case to keep:** Revenue growth has held near 21%. Q4 guidance is 21.5% cc and the 2026
AI contract-value target rose to $1.7B. Management blames timing: renewals pulled into Q3
and more on-premises deals
([TIKR](https://www.tikr.com/blog/servicenow-cfo-calls-ai-disruption-fears-false-the-stock-is-down-32-since-its-report)).
DCF shows $119.65, 54% above price, **if** 18% growth for five years holds.

**Case to trim:** Your file says you would change your mind if growth fell meaningfully
below 21-22%, or on "a guidance cut tied to AI-agent or Armis traction". The cRPO guide is
a slowdown in *backlog* growth, not a revenue guidance cut, so whether that condition is
met is your judgement. Software peers do not explain the fall: IGV is roughly flat since
mid-August. Analysts are still cutting targets
([MarketBeat](https://www.marketbeat.com/instant-alerts/price-servicenow-nyse-now-stock-falls-11-on-analyst-downgrade-2026-12-21/)).
The position carries the whole book into another print.

**P/E note:** the file's 119 is out of date. Live trailing P/E is about 56 (forward 16),
so VALUATION_RICH (50) still fires, but narrowly.

### BMNR
**What happened:** ETH fell from about $2,687 in late September to about $1,465, and BMNR
followed it down from about $28.

**Case to keep:** It holds 6.116M ETH (5% of supply), has staked 5.23M of it for about
$206M annualised, and reports $9.8B in total holdings
([20 Dec update](https://www.prnewswire.com/news-releases/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-116-million-tokens-and-total-crypto-and-total-cash--marketable-securities-holdings-of-9-8-billion-302972652.html)).

**Case to trim:** Compliance is unresolved, and it is effectively a volatile ETH proxy.
Your file has no thesis, stop or invalidation, so there is nothing to test the drawdown against.

## Suggested actions (from YOUR rules)

- **COMPLIANCE_SCREEN fired -> BMNR, NOW**: REVIEW; no adds until re-screened.
- **COMPLIANCE_GATE not fired -> BMNR**: it reads only the recorded status, so it cannot see flag 1.
- **DRAWDOWN_REVIEW fired -> BMNR, NOW**: revisit the thesis.
- **VALUATION_RICH fired -> NOW**: hold, do not add.
- **Review cadence -> NOW**: last reviewed 2026-06-15, past your 90-day limit. BMNR has no review on file.

If you execute anything, run `/apply-trade` so holdings and ledger update.

## DCF

| Ticker | Intrinsic | Price | Gap | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $77.61 | +54.2% | growth 18%, terminal 3%, discount 10% |
| BMNR | -$6.53 | $12.15 | not usable | defaults 5% / 2.5% / 10%; model does not fit an ETH treasury |

## New ideas

**0 BUY-CANDIDATEs.** `watchlist.md` is empty and all 88 setup cards are still drafts.
Discovery covered 168 names: 79 were excluded by the Shariah pre-check, 3 by liquidity, and
50 were kept (43 LEAD, 7 RESEARCH). All 50 passed a repeat business-activity check, but
remain **UNVERIFIED** until you screen them. No individual lead was researched this run.

Full list with levels is in `leads.md`. Before using it:

- **Very high reward:risk is mostly an artifact.** 11 leads have stops under 2% from entry
  (XOM, HSY, SNA, EXPE, AEM, AGI, AU, RCL, KGC, LRCX, AAPL). Ordinary daily moves would hit them.
- **The leads cluster**: semiconductors/hardware, gold miners, and oil. Each group is one bet.
- **Soonest catalyst:** SNX, 2027-01-07 (Yahoo date).

## Draft setups

**RESEARCH — DRAFT awaiting your review (set `status: planned` to approve).** 25 new cards:
AAPL, AEM, ALNY, AMAT, ASML, BKR, COHR, DGII, DIOD, EXPE, FN, FTI, HSY, JBL, KLAC, NXT,
PAAS, PSX, SANM, SNA, STLD, TSEM, UI, VIAV, XOM. Every level is a formula output; the full
plans are in `setups/`.

**Old cards are out of date — do not approve them as written.** Of the 25 leads that already
had cards, 20 now trade more than 10% below the card's entry: AGI, AU, TER, KGC, LRCX, KLIC,
FORM, CDE, SIMO, VICR, WDC, GOOGL, ALAB, ASTS, CLS, DLO, STX, APH, CIEN, LIF. APH's gap is mostly
its 2-for-1 split on 3 September. Cards for names outside the current leads were not checked.
`scaffold.py <TICKER> --force` rebuilds a card, overwriting any edits.

## Follow-ups

1. Re-screen BMNR in Zoya/Musaffa, looking specifically at business activity.
2. Re-screen NOW, and decide whether the cRPO slowdown meets your change-of-mind condition.
3. Set `initial_stop` and `invalidation` on both holdings, before the January prints.
4. Fix a gap in the Shariah pre-check (below).

## Run notes

- **Pre-check gap:** Yahoo intermittently refused company metadata (HTTP 401). When that
  happens `shariah.py` returns `ok: true` with `business_ok: null`; BMNR briefly looked clean
  this way and failed once data returned. `scaffold.py` would then write "business OK" on a
  card. This run's leads and cards were re-checked and are unaffected. Code not changed.
- `journal.py`: 0 closed trades logged, so the discipline guard cannot run. The FIG sale is not in it.
- Tests: 17 passed.

---

Not a financial advisor. Verify Shariah status independently in Zoya/Musaffa before acting.
