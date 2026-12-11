---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $254.05 holding the uptrend (no breakdown on volume)"
entry_price: 254.05
stop_price: 239.12
stop_logic: "chandelier trail: HH22 $269.34 - 3x ATR $10.07 = $239.12 — exit when decline exceeds ~3 average daily ranges"
target_price: 276.46
target_logic: "T1 $276.46 = entry $254.05 + 1.5x R (R=$14.94); T2 $298.87 = entry + 3x R; structure ceiling = 52w high $340.89"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $316.6M; pass"
invalidation: "loses EMA20 $254.05 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
