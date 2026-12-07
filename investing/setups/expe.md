---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $254.89 holding the uptrend (no breakdown on volume)"
entry_price: 254.89
stop_price: 251.88
stop_logic: "chandelier trail: HH22 $288.43 - 3x ATR $12.18 = $251.88 — exit when decline exceeds ~3 average daily ranges"
target_price: 259.40
target_logic: "T1 $259.40 = entry $254.89 + 1.5x R (R=$3.01); T2 $263.92 = entry + 3x R; structure ceiling = 52w high $340.62"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $377.1M; pass"
invalidation: "loses EMA20 $254.89 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
