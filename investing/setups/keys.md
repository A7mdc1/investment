---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $307.50 holding the uptrend (no breakdown on volume)"
entry_price: 307.50
stop_price: 299.36
stop_logic: "chandelier trail: HH22 $335.37 - 3x ATR $12.00 = $299.36 — exit when decline exceeds ~3 average daily ranges"
target_price: 319.70
target_logic: "T1 $319.70 = entry $307.50 + 1.5x R (R=$8.14); T2 $331.90 = entry + 3x R; structure ceiling = 52w high $389.89"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $438.8M; pass"
invalidation: "loses EMA20 $307.50 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
