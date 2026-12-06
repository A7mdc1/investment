---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $62.60 holding the uptrend (no breakdown on volume)"
entry_price: 62.60
stop_price: 60.29
stop_logic: "chandelier trail: HH22 $66.66 - 3x ATR $2.12 = $60.29 — exit when decline exceeds ~3 average daily ranges"
target_price: 66.06
target_logic: "T1 $66.06 = entry $62.60 + 1.5x R (R=$2.31); T2 $69.52 = entry + 3x R; structure ceiling = 52w high $80.63"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $209.9M; pass"
invalidation: "loses EMA20 $62.60 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-06 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
