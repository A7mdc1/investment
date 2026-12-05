---
ticker: SNA
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $359.74 holding the uptrend (no breakdown on volume)"
entry_price: 359.74
stop_price: 350.82
stop_logic: "chandelier trail: HH22 $375.13 - 3x ATR $8.10 = $350.82 — exit when decline exceeds ~3 average daily ranges"
target_price: 373.12
target_logic: "T1 $373.12 = entry $359.74 + 1.5x R (R=$8.92); T2 $386.50 = entry + 3x R; structure ceiling = 52w high $417.20"
holding_window_days: 21
catalyst: "2027-02-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $145.3M; pass"
invalidation: "loses EMA20 $359.74 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-05 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
