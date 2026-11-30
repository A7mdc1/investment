---
ticker: ASND
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: breakout
entry_trigger: "close above $282.14 (52w high) on >1.2x 20d avg volume"
entry_price: 282.14
stop_price: 257.54
stop_logic: "chandelier trail: HH22 $282.00 - 3x ATR $8.15 = $257.54 — exit when decline exceeds ~3 average daily ranges"
target_price: 319.04
target_logic: "T1 $319.04 = entry $282.14 + 1.5x R (R=$24.60); T2 $355.94 = entry + 3x R; structure ceiling = 52w high $282.14"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $186.4M; pass"
invalidation: "closes back below the breakout level $282.14 within 2 sessions, or breakout volume < 1.2x average"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
