---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $135.96 holding the uptrend (no breakdown on volume)"
entry_price: 135.96
stop_price: 127.15
stop_logic: "chandelier trail: HH22 $163.98 - 3x ATR $12.28 = $127.15 — exit when decline exceeds ~3 average daily ranges"
target_price: 149.17
target_logic: "T1 $149.17 = entry $135.96 + 1.5x R (R=$8.81); T2 $162.38 = entry + 3x R; structure ceiling = 52w high $319.83"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $343.5M; pass"
invalidation: "loses EMA20 $135.96 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
