---
ticker: NTAP
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $176.37 holding the uptrend (no breakdown on volume)"
entry_price: 176.37
stop_price: 158.09
stop_logic: "chandelier trail: HH22 $188.98 - 3x ATR $10.30 = $158.09 — exit when decline exceeds ~3 average daily ranges"
target_price: 203.81
target_logic: "T1 $203.81 = entry $176.37 + 1.5x R (R=$18.29); T2 $231.24 = entry + 3x R; structure ceiling = 52w high $240.83"
holding_window_days: 21
catalyst: "2027-03-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $366.1M; pass"
invalidation: "loses EMA20 $176.37 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
