---
ticker: FTI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $60.78 holding the uptrend (no breakdown on volume)"
entry_price: 60.78
stop_price: 58.22
stop_logic: "chandelier trail: HH22 $63.60 - 3x ATR $1.79 = $58.22 — exit when decline exceeds ~3 average daily ranges"
target_price: 64.62
target_logic: "T1 $64.62 = entry $60.78 + 1.5x R (R=$2.56); T2 $68.46 = entry + 3x R; structure ceiling = 52w high $80.60"
holding_window_days: 21
catalyst: "2027-02-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $219.5M; pass"
invalidation: "loses EMA20 $60.78 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
