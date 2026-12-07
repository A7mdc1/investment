# Portfolio Assessment — 2026-12-07

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded
screen or a mechanical ratio/business-activity pre-check, neither a fatwa —
verify independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 170-name raw pool; 5 dropped on liquidity, 74
dropped on the Shariah ratio/business knockout; top 50 kept) →
`scaffold.py --all-leads` (27 new DRAFT setup cards; 23 existing cards left
unchanged) → `prices.py` / `shariah.py` / `dcf.py` / `signals.py` /
`verdict.py` / `recommend.py` — all live, no data gaps. Still no
`transactions.csv` / `journal.csv`, so the discipline guard stays dormant.

**Since the last report (2026-08-19, ~16 weeks ago):** no trades recorded in
the holding files. Both positions have reversed from gains to losses, and
**both recorded Shariah screens are now stale (>100 days)**.

## Verdicts (lead with this)

These are YOUR rules in `rules.md` resolving mechanically — not advice.

**BMNR -> REVIEW** (RULE: DRAWDOWN_REVIEW — down -22.2% vs cost). Price
**$12.00** vs. $15.43 cost (was $20.54 / +33.1% last run).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — "missing reward:risk or a stated thesis — cannot self-assess conviction" |
| Shariah (recorded) | **REVIEW** — broker_app compliant, screened 2026-07-07, **stale (>100d)** |
| Shariah (ratio/business pre-check, this run) | **FAIL** — industry `Capital Markets`; core business fails screen (second run in a row) |
| Target / method | DCF $-6.53 — not meaningful for a crypto-treasury business (see DCF caveat) |
| Trailing stop (chandelier) | $17.59 — **price is ~31.8% BELOW it** (core trade_type exempts it from TRAIL_STOP) |
| R-multiple | n/a — no `initial_stop` recorded |
| 6m momentum (skip last month) | +12.8% |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | thesis_broken flag, a SELL technical trigger, or the Shariah screen flipping |

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW — down -27.2% vs cost; VALUATION_RICH
also fired → HOLD/do-not-add, but REVIEW takes precedence). Price **$83.73**
vs. $114.97 cost (was $128.63 / +11.8% last run).

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — "missing reward:risk or a stated thesis — cannot self-assess conviction" |
| Shariah (recorded) | **REVIEW** — broker_app compliant, screened 2026-06-09, **stale (>100d)** |
| Shariah (ratio pre-check, this run) | Clean — debt 2.8%, liquid 7.2%, business OK |
| Target / method | DCF $119.65 (+42.9%) — assumptions below |
| Trailing stop (chandelier) | $95.47 — **price is ~12.3% BELOW it** (core exempts it from TRAIL_STOP) |
| R-multiple | n/a — no `initial_stop` recorded |
| 6m momentum (skip last month) | -10.4% |
| 52-week range position | ~2% of range ($81.24–$239.62 recorded) — sitting at the 52w low |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | thesis_broken flag, a SELL technical trigger, or the Shariah screen flipping |

- verdict.py note: only 2 holdings — concentration rules muted until >= 4 names.
- **Portfolio note (VOL_THROTTLE): BMNR ATR 11.18% — size down per vol throttle**
  (threshold `vol_throttle_atr_pct: 6`).

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $12.00 | 10 | $15.43 | $120.00 | -22.2% | 17.0% |
| NOW | $83.73 | 7 | $114.97 | $586.07 | -27.2% | 83.0% |

**Total value: $706.08** | Cost: $959.09 | **Total return: ~-26.4%** (-$253.01
unrealised). Down from $1,105.51 at the 2026-08-19 report (-36%).

## Action flags (priority order)

1. **[Mandate] Both Shariah screens are stale.** NOW (screened 2026-06-09)
   and BMNR (2026-07-07) are past the staleness window; recommend.py now
   marks both `shariah_status: REVIEW`. Re-screen both in Zoya/Musaffa.
2. **[Mandate — 2nd run, still open] BMNR business-activity pre-check FAILS**
   (`Capital Markets`). Flagged last run and not yet resolved in the holding
   file. BMNR's own reporting still describes an Ethereum-treasury model
   (6.10M ETH held, staking revenue projected ~$303M/yr) funded partly by a
   9.5% Series A perpetual preferred — the profile a business-activity screen
   targets. Under your Gate 1 a confirmed fail = SELL regardless of P/L.
   [Blockonomi](https://blockonomi.com/bitmine-immersion-bmnr-stock-acquires-8623-eth-as-staking-revenue-targets-303-million/)
3. **[Drawdown] DRAWDOWN_REVIEW fired on both names** (-22% and -27%).
   Both are also well below their chandelier trailing stops; `core`
   trade_type exempts them from the TRAIL_STOP rule, but neither file has an
   `initial_stop` or `invalidation` written, so there is no pre-committed
   exit level of your own to test against.
4. **[Vol] BMNR daily ATR 11.18%** — nearly 2x your 6% vol-throttle line.
5. **[Valuation / NOW]** Recorded P/E ~119 → VALUATION_RICH (do not add).
   Note the recorded `pe` and `last_price` ($106.40) in the holding file are
   stale.

## Per-holding read

### BMNR — Bitmine Immersion Technologies
**Facts behind the drop:** shares have fallen with crypto — reporting this
week ties sell-offs to Bitcoin breaking below ~$53K, Ether ETF outflows, and
worries about funding the 9.5% preferred dividend (the preferred, BMNP, has
also sold off). Market cap reportedly down from >$16B to ~$7.7B.
[Benzinga](https://www.benzinga.com/markets/equities/26/12/63900948/tom-lee-tested-as-bitmine-and-bmnp-stocks-drop-and-ethereum-etf-outflows-jump) ·
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63826254/why-is-bitmine-stock-falling-thursday) ·
[StocksToTrade](https://stockstotrade.com/news/bitmine-immersion-technologies-inc-bmnr-news-2026-12-03/)

**Case to keep:** still accumulating ETH (added 8,623 ETH; 6.10M total),
staking revenue guidance rising (~$303M at full deployment), and the
chairman reportedly bought shares with personal funds. 6m momentum is still
positive (+12.8%). [Blockonomi](https://blockonomi.com/bitmine-immersion-bmnr-stock-acquires-8623-eth-as-staking-revenue-targets-303-million/)

**Case to cut/trim:** price is a leveraged-like proxy on ETH (ATR 11%), the
preferred-dividend funding question is a new balance-sheet risk, the
compliance question is unresolved for a second run, and the holding file
still has no thesis, stop, target, invalidation or pre-mortem — 5 months in.

No near-term dated catalyst found beyond crypto price itself.

### NOW — ServiceNow
**Facts behind the drop:** ~-17% over the last month, ~-48% from the 52w
high. Early-December weakness was sector-driven — Salesforce's weak Q4
guide hit software broadly, on top of the ongoing "AI agents shrink seat
counts" fear; no company-specific negative news found. UBS kept Neutral and
cut its target to $100 from $140; consensus remains Buy (avg target ~$152).
[Yahoo/Baird](https://finance.yahoo.com/markets/stocks/articles/servicenow-sinks-5-salesforce-weak-154735376.html) ·
[Kotak Neo](https://www.kotakneo.com/news/global-markets/servicenow-stock-performance-trails-sp500-amid-ai-fear/) ·
[Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63846071/servicenow-stock-dips-thursday-whats-going-on) ·
[Tickeron](https://tickeron.com/blogs/servicenow-now-is-down-17-2-in-30-days-what-s-behind-the-selloff-55839/)

**Case to keep:** the recorded thesis (subscription growth, AI-agent
expansion) hasn't been broken by company news this run; DCF on your stated
assumptions shows +42.9%; ratio pre-check is clean.

**Case to cut/trim:** the market is directly attacking the thesis's
forward driver (AI agents as a threat to seat-based software), price sits
at the 52-week low with negative momentum, and it is 83% of the book with no
written stop or invalidation threshold. Your own "what would change my mind"
(subscription growth decelerating below ~21–22% YoY, or a guidance cut) is
the test to apply at the next print.

**Catalyst:** Q4 FY2026 earnings reported by one aggregator for
**~2027-01-27** (unconfirmed; ServiceNow reported 2026-01-28 last year) —
~51 days out, inside the 60-day horizon. Holding through it is a gap event.
[MarketScreener](https://uk.marketscreener.com/quote/stock/SERVICENOW-INC-10912979/calendar/)

## Suggested actions (from YOUR rules, rules.md)

- **Rule DRAWDOWN_REVIEW fired -> BMNR** (down -22%): your pre-set action is
  to re-underwrite — "would I buy this here today?"
- **Rule DRAWDOWN_REVIEW fired -> NOW** (down -27%): same.
- **Rule VALUATION_RICH fired -> NOW** (P/E ~119 >= 50): hold, do not add.
- **Rule VOL_THROTTLE fired -> BMNR** (ATR 11.18% > 6%): size down.
- **Shariah staleness -> BMNR, NOW**: re-screen before any add.
- **COMPLIANCE_GATE does NOT fire -> BMNR** — it reads the recorded field
  only; the ratio pre-check fail still needs you to update the file.
- **TRAIL_STOP**: does not fire (both `core`), though both prices are below
  their chandelier levels.

*If you execute anything from this report, run `/apply-trade` so holdings
files and ledger stay in sync.*

## DCF (live)

| Ticker | Intrinsic value | Price | Upside/(downside) | Assumptions |
|---|---|---|---|---|
| BMNR | $-6.53 | $12.00 | n/m (model doesn't fit a crypto-treasury business) | growth_5y 5% (default), terminal 2.5%, discount 10% |
| NOW | $119.65 | $83.73 | +42.9% | growth_5y 18%, terminal 3%, discount 10% |

NOW's upside depends on 18% 5-year growth — exactly the assumption the market
is now questioning. At lower growth the gap shrinks quickly.

## New ideas (watchlist.md)

`watchlist.md`'s ticker list is still **empty**, so `recommend.py` returned
**0 ideas** and there are **0 BUY-CANDIDATEs** — no setup card has been
reviewed to `status: planned` (all 90 cards are `draft`).

## Draft & planned setups — 50 leads, 27 fresh DRAFT cards

`leads.md` refreshed (top 50 by max-benefit). 25 clear to **LEAD**, 25 are
capped at RESEARCH. Every row below is
`RESEARCH — DRAFT awaiting your review (set status: planned to approve)` —
levels are formula outputs (technical_target_stop), Shariah UNVERIFIED, EDGE
not supplied. Full cards (setup_type, trigger/stop/target/invalidation logic,
gap plan) are in `setups/<ticker>.md`.

| Ticker | Card | R:R | Entry / Target / Stop | Earnings | Days |
|---|---|---|---|---|---|
| AVGO | existing | 16.9:1 | 310.25 / 493.24 / 305.01 | 2026-12-09 | 2 |
| CIEN | existing | 6.5:1 | 269.38 / 514.71 / 231.69 | 2026-12-10 | 3 |
| JBL | new | 12.0:1 | 236.96 / 374.94 / 225.48 | 2026-12-16 | 9 |
| MU | existing | 10.4:1 | 674.54 / 1253.79 / 618.78 | 2026-12-17 | 10 |
| SNX | existing | 3.7:1 | 230.95 / 298.39 / 212.90 | 2027-01-07 | 31 |
| STLD | new | 5.1:1 | 226.94 / 287.27 / 215.05 | 2027-01-25 | 49 |
| BKR | new | 5.5:1 | 47.88 / 65.02 / 44.79 | 2027-01-25 | 49 |
| STX | existing | 11.3:1 | 507.05 / 1011.90 / 462.54 | 2027-01-26 | 50 |
| TXN | new | 6.1:1 | 274.44 / 330.64 / 265.14 | 2027-01-26 | 50 |
| TER | existing | 13.4:1 | 223.87 / 441.90 / 207.64 | 2027-01-27 | 51 |
| VLO | new | 8.3:1 | 352.43 / 460.08 / 339.47 | 2027-01-28 | 52 |
| KLAC | new | 12.1:1 | 139.81 / 251.56 / 130.56 | 2027-01-28 | 52 |
| WDC | existing | 7.8:1 | 297.69 / 571.17 / 262.57 | 2027-01-28 | 52 |
| XOM | new | 13.6:1 | 163.22 / 187.40 / 161.89 | 2027-01-29 | 53 |
| FN | new | 12.6:1 | 307.50 / 633.96 / 281.49 | 2027-02-01 | 56 |
| SANM | new | 8.1:1 | 150.19 / 280.74 / 134.10 | 2027-02-01 | 56 |
| SIMO | existing | 20.0:1 | 147.86 / 302.90 / 142.49 | 2027-02-02 | 57 |
| FORM | existing | 20.0:1 | 76.23 / 155.79 / 74.70 | 2027-02-03 | 58 |
| TTMI | existing | 20.0:1 | 60.74 / 136.90 / 58.62 | 2027-02-03 | 58 |
| GOOGL | existing | 6.4:1 | 288.83 / 402.02 / 271.01 | 2027-02-03 | 58 |
| PSX | new | 5.1:1 | 249.82 / 297.76 / 240.39 | 2027-02-03 | 58 |
| VIAV | new | 6.4:1 | 30.33 / 59.17 / 25.84 | 2027-02-03 | 58 |
| COHR | new | 4.9:1 | 237.40 / 439.63 / 196.40 | 2027-02-03 | 58 |
| RDDT | new | 5.4:1 | 100.03 / 155.25 / 89.81 | 2027-02-04 | 59 |
| UI | new | 3.2:1 | 749.57 / 1095.86 / 639.80 | 2027-02-05 | 60 |

**Caveats on these numbers:**
- Several R:R values (20:1 on SIMO/FORM/TTMI, 16.9:1 on AVGO, KLAC/STX
  targets ~2x entry) come from very tight technical stops and the 10×ATR
  target cap — they are formula artefacts, not realistic swing targets.
  Treat high R:R as "the stop is close", not "big upside is likely".
- AVGO, CIEN, JBL, MU report within ~10 days — any card on these is a
  hold-through-earnings plan and needs a valid `earnings_plan` (your gap
  assumption is 25%).
- Energy names (XOM, VLO, PSX, BKR) and the remaining mining names need a
  real business-activity screen; ratio pre-check only.
- 27 new cards: AEM, ALNY, APA, BKR, COHR, DDOG, DIOD, EXPE, FN, FRO, FTI,
  JBL, KEYS, KLAC, NTAP, PR, PSX, RDDT, SANM, SMTC, STLD, TSEM, TXN, UI,
  VIAV, VLO, XOM. Total cards: 90, all `draft`.

## Follow-ups (priority order)

1. **[Mandate] Re-screen BMNR and NOW in Zoya/Musaffa** — both stale; BMNR
   also fails the business-activity pre-check for the 2nd run.
2. **[Decision] Run the DRAWDOWN_REVIEW re-underwrite on both** — ideally
   write `initial_stop`, `invalidation` and a `pre_mortem` into each holding
   file so future runs can test against your own levels.
3. **[Time-boxed] NOW earnings ~2027-01-27 (unconfirmed)** — decide before
   then whether you hold through the print; at 83% of the book it is the
   single biggest risk event.
4. **[Housekeeping]** Update NOW's stale `last_price` / `pe` fields; fill in
   BMNR's thesis section.
5. **[Optional]** 90 DRAFT cards, none reviewed — consider trimming
   `discover_top_n` if the volume isn't useful.
6. **[Infrastructure]** Still no ledger — log trades via `/apply-trade` to
   unlock the discipline guard.

---

Not a financial advisor. Shariah compliance shown here is a broker-app
recorded flag or a mechanical ratio/business-activity pre-check, neither a
fatwa — verify independently in Zoya/Musaffa before acting.

Sources:
- [ServiceNow Sinks 5% as Salesforce's Weak Forecast Hits Software — Yahoo Finance](https://finance.yahoo.com/markets/stocks/articles/servicenow-sinks-5-salesforce-weak-154735376.html)
- [ServiceNow Shares Slide 48.2% From 52-Week High — Kotak Neo](https://www.kotakneo.com/news/global-markets/servicenow-stock-performance-trails-sp500-amid-ai-fear/)
- [ServiceNow Stock Dips Thursday: What's Going On? — Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63846071/servicenow-stock-dips-thursday-whats-going-on)
- [ServiceNow (NOW) Is Down -17.2% in 30 Days — Tickeron](https://tickeron.com/blogs/servicenow-now-is-down-17-2-in-30-days-what-s-behind-the-selloff-55839/)
- [ServiceNow (NOW) Stock Dips While Market Gains — Zacks](https://www.zacks.com/stock/news/3039759/servicenow-now-stock-dips-while-market-gains-key-facts)
- [ServiceNow calendar — MarketScreener](https://uk.marketscreener.com/quote/stock/SERVICENOW-INC-10912979/calendar/)
- [Tom Lee Tested as Bitmine and BMNP Stocks Drop — Benzinga](https://www.benzinga.com/markets/equities/26/12/63900948/tom-lee-tested-as-bitmine-and-bmnp-stocks-drop-and-ethereum-etf-outflows-jump)
- [Why Is BitMine Stock Falling Thursday? — Benzinga](https://www.benzinga.com/trading-ideas/movers/26/12/63826254/why-is-bitmine-stock-falling-thursday)
- [BitMine Falls 8% Before The Open — StocksToTrade](https://stockstotrade.com/news/bitmine-immersion-technologies-inc-bmnr-news-2026-12-03/)
- [Bitmine Acquires 8,623 ETH as Staking Revenue Targets $303M — Blockonomi](https://blockonomi.com/bitmine-immersion-bmnr-stock-acquires-8623-eth-as-staking-revenue-targets-303-million/)
