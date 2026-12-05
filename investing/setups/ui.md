---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $671.50 holding the uptrend (no breakdown on volume)"
entry_price: 671.50
stop_price: 637.68
stop_logic: "chandelier trail: HH22 $762.12 - 3x ATR $41.48 = $637.68 — exit when decline exceeds ~3 average daily ranges"
target_price: 722.23
target_logic: "T1 $722.23 = entry $671.50 + 1.5x R (R=$33.82); T2 $772.96 = entry + 3x R; structure ceiling = 52w high $1095.32"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $61.9M; pass"
invalidation: "loses EMA20 $671.50 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-05 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
