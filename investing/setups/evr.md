---
ticker: EVR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $291.62 holding the uptrend (no breakdown on volume)"
entry_price: 291.62
stop_price: 281.74
stop_logic: "chandelier trail: HH22 $314.03 - 3x ATR $10.77 = $281.74 — exit when decline exceeds ~3 average daily ranges"
target_price: 306.45
target_logic: "T1 $306.45 = entry $291.62 + 1.5x R (R=$9.89); T2 $321.29 = entry + 3x R; structure ceiling = 52w high $384.23"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $105.7M; pass"
invalidation: "loses EMA20 $291.62 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check FLAGGED: industry 'Capital Markets' matches 'capital markets' — core business fails screen
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
