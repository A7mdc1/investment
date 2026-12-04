---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $185.11 holding the uptrend (no breakdown on volume)"
entry_price: 185.11
stop_price: 170.51
stop_logic: "chandelier trail: HH22 $207.74 - 3x ATR $12.41 = $170.51 — exit when decline exceeds ~3 average daily ranges"
target_price: 207.01
target_logic: "T1 $207.01 = entry $185.11 + 1.5x R (R=$14.60); T2 $228.91 = entry + 3x R; structure ceiling = 52w high $300.73"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $809.8M; pass"
invalidation: "loses EMA20 $185.11 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
