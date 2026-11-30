---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $638.32 holding the uptrend (no breakdown on volume)"
entry_price: 638.32
stop_price: 578.25
stop_logic: "chandelier trail: HH22 $698.46 - 3x ATR $40.07 = $578.25 — exit when decline exceeds ~3 average daily ranges"
target_price: 728.41
target_logic: "T1 $728.41 = entry $638.32 + 1.5x R (R=$60.07); T2 $818.51 = entry + 3x R; structure ceiling = 52w high $1095.37"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $59.6M; pass"
invalidation: "loses EMA20 $638.32 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
