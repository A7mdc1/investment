---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $62.37 holding the uptrend (no breakdown on volume)"
entry_price: 62.37
stop_price: 60.83
stop_logic: "chandelier trail: HH22 $66.29 - 3x ATR $1.82 = $60.83 — exit when decline exceeds ~3 average daily ranges"
target_price: 64.66
target_logic: "T1 $64.66 = entry $62.37 + 1.5x R (R=$1.53); T2 $66.96 = entry + 3x R; structure ceiling = 52w high $80.59"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $191.2M; pass"
invalidation: "loses EMA20 $62.37 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
