---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $182.16 holding the uptrend (no breakdown on volume)"
entry_price: 182.16
stop_price: 163.93
stop_logic: "chandelier trail: HH22 $198.80 - 3x ATR $11.62 = $163.93 — exit when decline exceeds ~3 average daily ranges"
target_price: 209.52
target_logic: "T1 $209.52 = entry $182.16 + 1.5x R (R=$18.24); T2 $236.88 = entry + 3x R; structure ceiling = 52w high $300.88"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $867.6M; pass"
invalidation: "loses EMA20 $182.16 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
