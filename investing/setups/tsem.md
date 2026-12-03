---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $143.42 holding the uptrend (no breakdown on volume)"
entry_price: 143.42
stop_price: 122.02
stop_logic: "chandelier trail: HH22 $164.00 - 3x ATR $13.99 = $122.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 175.52
target_logic: "T1 $175.52 = entry $143.42 + 1.5x R (R=$21.40); T2 $207.62 = entry + 3x R; structure ceiling = 52w high $319.80"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $432.7M; pass"
invalidation: "loses EMA20 $143.42 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
