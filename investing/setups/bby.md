---
ticker: BBY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $101.24 holding the uptrend (no breakdown on volume)"
entry_price: 101.24
stop_price: 97.18
stop_logic: "chandelier trail: HH22 $107.54 - 3x ATR $3.45 = $97.18 — exit when decline exceeds ~3 average daily ranges"
target_price: 107.33
target_logic: "T1 $107.33 = entry $101.24 + 1.5x R (R=$4.06); T2 $113.43 = entry + 3x R; structure ceiling = 52w high $107.51"
holding_window_days: 21
catalyst: "2027-03-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $317.9M; pass"
invalidation: "loses EMA20 $101.24 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
