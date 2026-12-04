---
ticker: APA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $46.24 holding the uptrend (no breakdown on volume)"
entry_price: 46.24
stop_price: 43.40
stop_logic: "chandelier trail: HH22 $48.88 - 3x ATR $1.83 = $43.40 — exit when decline exceeds ~3 average daily ranges"
target_price: 50.51
target_logic: "T1 $50.51 = entry $46.24 + 1.5x R (R=$2.84); T2 $54.77 = entry + 3x R; structure ceiling = 52w high $52.94"
holding_window_days: 21
catalyst: "2027-02-24 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $231.2M; pass"
invalidation: "loses EMA20 $46.24 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
