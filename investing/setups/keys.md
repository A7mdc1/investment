---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $293.21 holding the uptrend (no breakdown on volume)"
entry_price: 293.21
stop_price: 268.82
stop_logic: "chandelier trail: HH22 $313.49 - 3x ATR $14.89 = $268.82 — exit when decline exceeds ~3 average daily ranges"
target_price: 329.80
target_logic: "T1 $329.80 = entry $293.21 + 1.5x R (R=$24.39); T2 $366.39 = entry + 3x R; structure ceiling = 52w high $389.87"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $470.6M; pass"
invalidation: "loses EMA20 $293.21 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
