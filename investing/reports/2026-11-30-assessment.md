# Portfolio Assessment — 2026-11-30

Not financial advice. This is decision support only — every buy/sell/hold call
is yours. Shariah status shown below is either the broker app's recorded screen
or a mechanical ratio/business-activity pre-check, neither a fatwa — verify
independently in Zoya/Musaffa before acting on anything here.

## What ran this cycle

`discover.py` (live Yahoo data, 169-name raw pool, top 50 kept; ~4.7 min, some
HTTP 429 rate-limiting but a full pool returned) → `scaffold.py --all-leads`
(**26 new DRAFT cards**; existing cards left unchanged) → `prices.py` /
`shariah.py` / `dcf.py` / `signals.py` / `verdict.py` / `recommend.py` /
`journal.py` — all live, no data gaps.

Environment note: the container's default `python` is 3.11, but `pip` installs
into 3.13, so the scripts were run with `python3.13`. This doesn't affect results.

**Since the last report (2026-08-19, ~3.5 months ago):** no trades recorded.
Both holdings fell sharply. The portfolio went from $1,105.51 to **$775.48 (−29.9%)**.

## Verdicts (lead with this)

These are YOUR rules from `rules.md` resolving mechanically, not advice.

**NOW -> REVIEW** (RULE: DRAWDOWN_REVIEW, down −20.8% vs cost; also
VALUATION_RICH, recorded P/E ~119 → hold, do not add). Live price **$91.11**
vs. $114.97 cost.

| PM-grade record (recommend.py — mechanical proxy, not a conviction call) | |
|---|---|
| Conviction | LOW — "missing reward:risk or a stated thesis — cannot self-assess" |
| Shariah | **REVIEW** — recorded compliant, but screen dated 2026-06-09 is >100 days old → re-screen. Ratio pre-check clean (debt 2.5%, liquid 6.6%) |
| Target / method | $119.65 / DCF intrinsic value (+31.3%) |
| Chandelier trailing stop | **$102.54 — price is ~11% BELOW it** (TRAIL_STOP only auto-fires for swing/momentum/catalyst trade types; NOW is `core`, so it's informational here) |
| EMA20 | $100.82 (price below) |
| 6m momentum (skip last month) | −19.3% |
| 52-week range position | 6% (near the lows) |
| Time horizon | core |
| Would buy today? | **No** (recommend.py) |
| What changes verdict | thesis_broken flag, a SELL technical trigger, or the Shariah screen flipping |

**BMNR -> HOLD** (RULE: DEFAULT — no rule fired). Live price **$13.76**, −10.8%
vs. $15.43 cost (was +33.1% at the last report).

| PM-grade record (recommend.py — mechanical proxy) | |
|---|---|
| Conviction | LOW — no thesis, no reward:risk on file |
| Shariah | **REVIEW** — recorded compliant (broker app, 2026-07-07) but >100d stale; **ratio pre-check FAILS again**: industry `Capital Markets` → core-business knockout (2nd consecutive run) |
| Target / method | DCF −$6.53 (model doesn't fit a crypto-treasury company — ignore) |
| Chandelier trailing stop | **$17.91 — price is ~23% BELOW it** (informational; BMNR has no `trade_type`, defaults to `core`) |
| EMA20 | $16.45 (price below) |
| 6m momentum (skip last month) | +14.9% |
| Would buy today? | Mechanically "yes", but that reads the stale *recorded* Shariah field, not the failing pre-check |

- Portfolio note: only 2 holdings — concentration rules are muted until ≥ 4 names.
  NOW is 82% of the account.
- Vol throttle: BMNR ATR 10.85%, NOW ATR 6.94% — both above `vol_throttle_atr_pct`; size down on any add.

## Snapshot (live)

| Ticker | Price | Shares | Cost basis | Value | Return | Weight |
|---|---|---|---|---|---|---|
| BMNR | $13.76 | 10 | $15.43 | $137.65 | −10.8% | 17.8% |
| NOW | $91.11 | 7 | $114.97 | $637.83 | −20.8% | 82.2% |
| **Total** | | | | **$775.48** | | |

## Action flags (priority order)

1. **Mandate — both Shariah screens are stale (>100 days).** Re-screen NOW and
   BMNR in Zoya/Musaffa. This is a policy issue, not a price call.
2. **Mandate — BMNR business-activity pre-check fails again** (`Capital Markets`).
   BMNR is an ETH treasury company with active staking and a buyback. Please get a
   real Zoya/Musaffa verdict on the business activity rather than relying on the
   July broker-app tag. If it comes back non-compliant, COMPLIANCE_GATE → SELL.
3. **NOW down −21% vs cost** (drawdown flag) → re-underwrite the thesis.
4. **NOW P/E ~119 (recorded figure)** — rich. Note that the `pe` in
   `holdings/now-servicenow.md` is stale from June and should be refreshed.
5. Both holdings trade below their chandelier trailing stops and EMA20. Your
   rules only make that a SELL for swing/momentum trades. Both are tagged `core`
   (BMNR by default), so you should decide whether that tag is still right.

## Per-holding read (catalyst research)

**NOW.** Q3 2026 (reported Oct 28): subscription revenue $3,988M, +21% YoY,
revenue $4.11B beat; adj. EPS $1.00 vs ~$1.02 consensus; 2026 AI ACV target
raised to $1.7B; FCF margin target raised to 36%. The stock fell ~19% on the day,
reportedly its worst day ever. Coverage cited slowing backlog/cRPO growth (one
unverified report put the cRPO guide at 18.5%) and broader "AI disrupts SaaS"
worries. Upcoming: investor conferences (Wells Fargo, Barclays in December); next
earnings expected late January 2027 (not yet confirmed — the holding's `catalyst.date` is still null).
- *Case to keep:* 21% subscription growth is right at your thesis's ~21–22% bar,
  so the written invalidation ("growth decelerating meaningfully below ~21–22%")
  has **not** clearly triggered yet. DCF (18% growth, 10% discount) now shows +31% to $119.65.
- *Case to trim:* the market is pricing a cRPO/backlog deceleration, which is a leading indicator
  of the exact invalidation you wrote. Price is below the trailing stop, momentum
  is negative, and it's 82% of the account. You'd not "buy it here today" per the mechanical check.
- You still haven't set `initial_stop`, `target_price`, `conviction`, `variant_view`
  or a `pre_mortem`. Without them the engine can't compute R or reward:risk.

**BMNR.** As of Nov 15, it holds ~6.08M ETH (~4.97% of supply), with
$11.8B in crypto + cash + securities. It has ~5.2M ETH staked and has bought back
11.6M shares under a $4B program. ETH fell ~28% in two weeks in November (the chairman blamed
Nvidia-related margin selling). The stock is effectively a leveraged ETH proxy.
- *Case to keep:* the buyback plus staking yield (~$285M/yr projected) gives
  some support, and 6m momentum is still positive.
- *Case to exit:* the Shariah business screen fails mechanically and the recorded screen is stale.
  The holding file has no thesis, stop or target, and the position swung from +33% to −11% in 3 months
  (ATR ~11%).

## Suggested actions (from YOUR rules)

- Rule **DRAWDOWN_REVIEW** fired → NOW: REVIEW (down −21% vs cost). Your pre-set
  action is to re-underwrite whether the thesis still holds.
- Rule **VALUATION_RICH** fired → NOW: HOLD, do not add (recorded P/E ~119).
- Shariah staleness (>100d) → both: re-screen before any add (recommend.py sets status REVIEW).
- Vol throttle → both: size down on any new risk.
- Discipline guard: no averaging down on a broken thesis. Decide whether NOW's thesis is
  intact *before* considering any add, even though DCF shows upside.

If you execute anything, run `/apply-trade` so holdings and the ledger update.

## DCF

| Ticker | Intrinsic | Price | Upside | Assumptions |
|---|---|---|---|---|
| NOW | $119.65 | $91.10 | +31.3% | 5y growth 18%, terminal 3%, discount 10% |
| BMNR | −$6.53 | $13.76 | n/m | 5y growth 5%, terminal 2.5%, discount 10% — **model not meaningful** for an asset-treasury company; value it on NAV/mNAV instead |

## New ideas

`watchlist.md` has no ticker rows, so `recommend.py`'s `ideas` array is empty and
there are **no BUY-CANDIDATEs this run**. The only planned card is `_template.md`,
and every other card is still `draft`.

Discovery wrote 50 LEADs to `leads.md`. Top by score/benefit: SNX, AVGO, KEYS, WDC,
DLO, ALAB, KLAC, FORM, CLS, TER, PLTR. All are **LEAD/RESEARCH only**: EDGE is not
supplied and Shariah is UNVERIFIED.

**Inconsistency to know about:** `leads.md` quotes discovery-stage R:R values
(e.g. KEYS 11.2:1, KLAC 10.9:1), but the scaffolded cards for the same names use
a 1.5:1 formula target (e.g. KEYS target $303.30, not $390.09). Neither is a forecast.
Also, the 1.5:1 card targets sit **below** `reward_risk_min_swing` (2.0), so no draft
card as scaffolded could clear the ASYMMETRY_GATE without you editing the target.

## Draft setups (new this run)

Every card below: `RESEARCH — DRAFT awaiting your review (set status: planned to
approve)`. Every level is a Yahoo formula output. The scaffold proposes these;
none is a buy. Shariah is `unverified` on every card. Cards with stop ≥ entry
(APA, FRO, JBL, NTAP, NUE, PR, PSX, XOM) have **no valid long setup**, because the
trailing stop sits above the pullback entry. Fix the levels or abandon them.

| Ticker | Setup | Entry | Stop | Target | R:R | Catalyst | Gap plan |
|---|---|---|---|---|---|---|---|
| AAPL | earnings_run | 353.41 | 333.06 | 383.93 | 1.5:1 | 2027-01-28 earnings | no_earnings_in_window |
| ANET | pullback | 180.91 | 170.69 | 196.24 | 1.5:1 | 2027-02-09 earnings | no_earnings_in_window |
| APA | pullback | 46.26 | 47.33 | None | n/a | 2027-02-24 earnings | no_earnings_in_window |
| ASND | breakout | 282.14 | 257.54 | 319.04 | 1.5:1 | None | no_earnings_in_window |
| BBY | breakout | 106.81 | 94.36 | 125.5 | 1.5:1 | None | no_earnings_in_window |
| COHR | pullback | 217.65 | 168.36 | 291.59 | 1.5:1 | 2027-02-03 earnings | no_earnings_in_window |
| DIOD | pullback | 81.97 | 73.44 | 94.76 | 1.5:1 | 2027-02-09 earnings | no_earnings_in_window |
| FN | pullback | 325.43 | 279.91 | 393.71 | 1.5:1 | 2027-02-01 earnings | no_earnings_in_window |
| FRO | pullback | 47.44 | 50.77 | None | n/a | 2027-02-26 earnings | no_earnings_in_window |
| HST | breakout | 26.2 | 24.28 | 29.08 | 1.5:1 | 2027-02-17 earnings | no_earnings_in_window |
| JBL | earnings_run | 246.47 | 248.03 | None | n/a | 2026-12-16 earnings | exit_before |
| KEYS | pullback | 290.28 | 281.59 | 303.3 | 1.5:1 | 2027-02-23 earnings | no_earnings_in_window |
| KLAC | earnings_run | 147.34 | 136.97 | 162.91 | 1.5:1 | 2027-01-28 earnings | no_earnings_in_window |
| LLY | pullback | 1375.65 | 1334.92 | 1436.75 | 1.5:1 | 2027-02-03 earnings | no_earnings_in_window |
| LSCC | pullback | 107.57 | 94.24 | 127.56 | 1.5:1 | 2027-02-08 earnings | no_earnings_in_window |
| NTAP | earnings_run | 171.08 | 192.9 | None | n/a | 2026-12-01 earnings | exit_before |
| NUE | earnings_run | 257.5 | 258.48 | None | n/a | 2027-01-25 earnings | no_earnings_in_window |
| PR | pullback | 22.09 | 23.6 | None | n/a | 2027-02-24 earnings | no_earnings_in_window |
| PSX | pullback | 250.87 | 254.59 | None | n/a | 2027-02-03 earnings | no_earnings_in_window |
| SANM | pullback | 153.77 | 134.97 | 181.98 | 1.5:1 | 2027-02-01 earnings | no_earnings_in_window |
| SNA | pullback | 360.55 | 350.79 | 375.19 | 1.5:1 | 2027-02-04 earnings | no_earnings_in_window |
| TS | pullback | 56.59 | 55.73 | 57.89 | 1.5:1 | 2027-02-17 earnings | no_earnings_in_window |
| TXN | earnings_run | 287.74 | 265.23 | 321.5 | 1.5:1 | 2027-01-26 earnings | no_earnings_in_window |
| UI | pullback | 638.32 | 578.25 | 728.41 | 1.5:1 | 2027-02-05 earnings | no_earnings_in_window |
| VIAV | pullback | 29.99 | 25.46 | 36.77 | 1.5:1 | 2027-02-03 earnings | no_earnings_in_window |
| XOM | earnings_run | 162.97 | 174.64 | None | n/a | 2027-01-29 earnings | no_earnings_in_window |

Per-card entry/stop/target/invalidation logic is in each `setups/<ticker>.md`.
JBL (earnings 2026-12-16) and NTAP (earnings 2026-12-01) have gap plan `exit_before`.

## Follow-ups (prioritized)

1. Re-screen **BMNR** and **NOW** in Zoya/Musaffa (both are >100 days stale; BMNR's
   business pre-check fails). Update `shariah.screened` in each holding file.
2. Decide on **NOW**: re-underwrite the thesis against the Q3 cRPO slowdown. Fill in
   `initial_stop`, `target_price`, `conviction`, `invalidation`, `pre_mortem`, set
   `catalyst.date` for Q4 earnings (~late Jan 2027), and refresh `pe`/`last_price`.
3. Decide on **BMNR**: write a thesis and stop, and set `trade_type`. It's currently
   defaulting to `core`, which disables the trailing-stop SELL rule.
4. Review draft cards only if you want new trades. Edit targets up to at least
   2:1, flip to `status: planned`, and screen the name.
5. `journal.py`: 0 closed trades, so the discipline guard is dormant.

## Sources

- [ServiceNow Q3 2026 results (Finviz/Business Wire)](https://finviz.com/news/410638/servicenow-reports-third-quarter-2026-financial-results)
- [Zacks — NOW Q3 earnings](https://www.zacks.com/stock/news/2781891/now-q3-earnings-beat-estimates-revenues-rise-yy-shares-rise)
- [Diginomica — strong Q3, falls foul of Wall Street](https://diginomica.com/servicenow-turns-strong-q3-numbers-falls-foul-fractious-wall-street.md)
- [Securities.io — Q3 subscription revenue +21%](https://www.securities.io/servicenow-q3-subscription-revenue-rises-21-to-3-988-million/)
- [BMNR ETH holdings 6.08M / $11.8B (CryptoBriefing)](https://cryptobriefing.com/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-6-08-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-11-8-billion/)
- [BMNR release (Finviz)](https://finviz.com/news/423162/bitmine-immersion-technologies-bmnr-announces-eth-holdings-reach-608-million-tokens-and-total-crypto-and-total-cash-marketable-securities-holdings-of-118-billion)

---
Not financial advice. I am not a financial advisor. Shariah status must be
verified in Zoya/Musaffa — the ratio pre-check is a heads-up only.
