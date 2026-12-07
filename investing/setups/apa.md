---
ticker: APA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $46.17 holding the uptrend (no breakdown on volume)"
entry_price: 46.17
stop_price: 43.75
stop_logic: "chandelier trail: HH22 $48.88 - 3x ATR $1.71 = $43.75 — exit when decline exceeds ~3 average daily ranges"
target_price: 49.81
target_logic: "T1 $49.81 = entry $46.17 + 1.5x R (R=$2.43); T2 $53.45 = entry + 3x R; structure ceiling = 52w high $52.95"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $217.5M; pass"
invalidation: "loses EMA20 $46.17 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
