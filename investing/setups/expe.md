---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $254.01 holding the uptrend (no breakdown on volume)"
entry_price: 254.01
stop_price: 239.05
stop_logic: "chandelier trail: HH22 $269.34 - 3x ATR $10.09 = $239.05 — exit when decline exceeds ~3 average daily ranges"
target_price: 276.43
target_logic: "T1 $276.43 = entry $254.01 + 1.5x R (R=$14.95); T2 $298.86 = entry + 3x R; structure ceiling = 52w high $340.65"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $329.4M; pass"
invalidation: "loses EMA20 $254.01 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
