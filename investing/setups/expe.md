---
ticker: EXPE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $254.11 holding the uptrend (no breakdown on volume)"
entry_price: 254.11
stop_price: 238.69
stop_logic: "chandelier trail: HH22 $269.34 - 3x ATR $10.22 = $238.69 — exit when decline exceeds ~3 average daily ranges"
target_price: 277.23
target_logic: "T1 $277.23 = entry $254.11 + 1.5x R (R=$15.42); T2 $300.36 = entry + 3x R; structure ceiling = 52w high $340.69"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $318.2M; pass"
invalidation: "loses EMA20 $254.11 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
