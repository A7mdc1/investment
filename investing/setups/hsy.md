---
ticker: HSY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $175.65 holding the uptrend (no breakdown on volume)"
entry_price: 175.65
stop_price: 167.37
stop_logic: "chandelier trail: HH22 $183.98 - 3x ATR $5.54 = $167.37 — exit when decline exceeds ~3 average daily ranges"
target_price: 188.06
target_logic: "T1 $188.06 = entry $175.65 + 1.5x R (R=$8.28); T2 $200.48 = entry + 3x R; structure ceiling = 52w high $233.81"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $375.0M; pass"
invalidation: "loses EMA20 $175.65 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
