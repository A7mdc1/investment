---
ticker: APA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $46.54 holding the uptrend (no breakdown on volume)"
entry_price: 46.54
stop_price: 46.31
stop_logic: "chandelier trail: HH22 $52.01 - 3x ATR $1.90 = $46.31 — exit when decline exceeds ~3 average daily ranges"
target_price: 46.89
target_logic: "T1 $46.89 = entry $46.54 + 1.5x R (R=$0.23); T2 $47.23 = entry + 3x R; structure ceiling = 52w high $52.95"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $241.3M; pass"
invalidation: "loses EMA20 $46.54 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
