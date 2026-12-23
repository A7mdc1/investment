---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $111.70 holding the uptrend (no breakdown on volume)"
entry_price: 111.70
stop_price: 99.91
stop_logic: "chandelier trail: HH22 $128.66 - 3x ATR $9.58 = $99.91 — exit when decline exceeds ~3 average daily ranges"
target_price: 129.39
target_logic: "T1 $129.39 = entry $111.70 + 1.5x R (R=$11.79); T2 $147.07 = entry + 3x R; structure ceiling = 52w high $202.11"
holding_window_days: 21
catalyst: "2027-03-15 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $239.6M; pass"
invalidation: "loses EMA20 $111.70 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
