---
ticker: TSEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $140.74 holding the uptrend (no breakdown on volume)"
entry_price: 140.74
stop_price: 122.69
stop_logic: "chandelier trail: HH22 $163.98 - 3x ATR $13.77 = $122.69 — exit when decline exceeds ~3 average daily ranges"
target_price: 167.83
target_logic: "T1 $167.83 = entry $140.74 + 1.5x R (R=$18.06); T2 $194.92 = entry + 3x R; structure ceiling = 52w high $319.87"
holding_window_days: 21
catalyst: "2027-02-10 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $386.1M; pass"
invalidation: "loses EMA20 $140.74 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
