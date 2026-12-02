---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $108.53 holding the uptrend (no breakdown on volume)"
entry_price: 108.53
stop_price: 95.73
stop_logic: "chandelier trail: HH22 $133.26 - 3x ATR $12.51 = $95.73 — exit when decline exceeds ~3 average daily ranges"
target_price: 127.73
target_logic: "T1 $127.73 = entry $108.53 + 1.5x R (R=$12.80); T2 $146.93 = entry + 3x R; structure ceiling = 52w high $201.98"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $358.8M; pass"
invalidation: "loses EMA20 $108.53 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
