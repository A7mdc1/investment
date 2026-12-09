---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $184.65 holding the uptrend (no breakdown on volume)"
entry_price: 184.65
stop_price: 164.93
stop_logic: "chandelier trail: HH22 $198.80 - 3x ATR $11.29 = $164.93 — exit when decline exceeds ~3 average daily ranges"
target_price: 214.22
target_logic: "T1 $214.22 = entry $184.65 + 1.5x R (R=$19.72); T2 $243.80 = entry + 3x R; structure ceiling = 52w high $300.62"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $844.0M; pass"
invalidation: "loses EMA20 $184.65 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-09 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
