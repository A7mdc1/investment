---
ticker: CRH
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $93.93 holding the uptrend (no breakdown on volume)"
entry_price: 93.93
stop_price: 89.44
stop_logic: "chandelier trail: HH22 $99.75 - 3x ATR $3.44 = $89.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 100.67
target_logic: "T1 $100.67 = entry $93.93 + 1.5x R (R=$4.49); T2 $107.40 = entry + 3x R; structure ceiling = 52w high $129.51"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $428.0M; pass"
invalidation: "loses EMA20 $93.93 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
