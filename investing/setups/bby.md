---
ticker: BBY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $101.06 holding the uptrend (no breakdown on volume)"
entry_price: 101.06
stop_price: 97.02
stop_logic: "chandelier trail: HH22 $107.54 - 3x ATR $3.51 = $97.02 — exit when decline exceeds ~3 average daily ranges"
target_price: 107.12
target_logic: "T1 $107.12 = entry $101.06 + 1.5x R (R=$4.04); T2 $113.18 = entry + 3x R; structure ceiling = 52w high $107.54"
holding_window_days: 21
catalyst: "2027-03-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $331.1M; pass"
invalidation: "loses EMA20 $101.06 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
