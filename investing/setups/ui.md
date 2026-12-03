---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $663.32 holding the uptrend (no breakdown on volume)"
entry_price: 663.32
stop_price: 638.17
stop_logic: "chandelier trail: HH22 $761.25 - 3x ATR $41.02 = $638.17 — exit when decline exceeds ~3 average daily ranges"
target_price: 701.04
target_logic: "T1 $701.04 = entry $663.32 + 1.5x R (R=$25.15); T2 $738.76 = entry + 3x R; structure ceiling = 52w high $1094.42"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $60.2M; pass"
invalidation: "loses EMA20 $663.32 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
