---
ticker: RDDT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $99.73 holding the uptrend (no breakdown on volume)"
entry_price: 99.73
stop_price: 89.06
stop_logic: "chandelier trail: HH22 $106.38 - 3x ATR $5.77 = $89.06 — exit when decline exceeds ~3 average daily ranges"
target_price: 115.74
target_logic: "T1 $115.74 = entry $99.73 + 1.5x R (R=$10.67); T2 $131.75 = entry + 3x R; structure ceiling = 52w high $263.37"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $464.9M; pass"
invalidation: "loses EMA20 $99.73 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
