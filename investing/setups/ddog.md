---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $184.28 holding the uptrend (no breakdown on volume)"
entry_price: 184.28
stop_price: 164.48
stop_logic: "chandelier trail: HH22 $198.80 - 3x ATR $11.44 = $164.48 — exit when decline exceeds ~3 average daily ranges"
target_price: 213.97
target_logic: "T1 $213.97 = entry $184.28 + 1.5x R (R=$19.79); T2 $243.66 = entry + 3x R; structure ceiling = 52w high $300.87"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $852.1M; pass"
invalidation: "loses EMA20 $184.28 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
