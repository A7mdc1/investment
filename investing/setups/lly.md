---
ticker: LLY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $1380.10 holding the uptrend (no breakdown on volume)"
entry_price: 1380.10
stop_price: 1348.57
stop_logic: "chandelier trail: HH22 $1475.25 - 3x ATR $42.23 = $1348.57 — exit when decline exceeds ~3 average daily ranges"
target_price: 1427.38
target_logic: "T1 $1427.38 = entry $1380.10 + 1.5x R (R=$31.52); T2 $1474.66 = entry + 3x R; structure ceiling = 52w high $1476.00"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $4289.7M; pass"
invalidation: "loses EMA20 $1380.10 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
