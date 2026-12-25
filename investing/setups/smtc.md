---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $112.39 holding the uptrend (no breakdown on volume)"
entry_price: 112.39
stop_price: 103.09
stop_logic: "chandelier trail: HH22 $128.66 - 3x ATR $8.52 = $103.09 — exit when decline exceeds ~3 average daily ranges"
target_price: 126.34
target_logic: "T1 $126.34 = entry $112.39 + 1.5x R (R=$9.30); T2 $140.30 = entry + 3x R; structure ceiling = 52w high $202.00"
holding_window_days: 21
catalyst: "2027-03-15 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $216.7M; pass"
invalidation: "loses EMA20 $112.39 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
