---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $61.10 holding the uptrend (no breakdown on volume)"
entry_price: 61.10
stop_price: 58.87
stop_logic: "chandelier trail: HH22 $63.60 - 3x ATR $1.58 = $58.87 — exit when decline exceeds ~3 average daily ranges"
target_price: 64.44
target_logic: "T1 $64.44 = entry $61.10 + 1.5x R (R=$2.23); T2 $67.79 = entry + 3x R; structure ceiling = 52w high $80.62"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $216.3M; pass"
invalidation: "loses EMA20 $61.10 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
