---
ticker: FRO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $47.80 holding the uptrend (no breakdown on volume)"
entry_price: 47.80
stop_price: 45.15
stop_logic: "chandelier trail: HH22 $51.02 - 3x ATR $1.96 = $45.15 — exit when decline exceeds ~3 average daily ranges"
target_price: 51.79
target_logic: "T1 $51.79 = entry $47.80 + 1.5x R (R=$2.66); T2 $55.78 = entry + 3x R; structure ceiling = 52w high $59.73"
holding_window_days: 21
catalyst: "2027-02-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $152.4M; pass"
invalidation: "loses EMA20 $47.80 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-06 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
