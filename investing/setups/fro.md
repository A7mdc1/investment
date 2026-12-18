---
ticker: FRO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $45.41 holding the uptrend (no breakdown on volume)"
entry_price: 45.41
stop_price: 44.76
stop_logic: "chandelier trail: HH22 $50.44 - 3x ATR $1.89 = $44.76 — exit when decline exceeds ~3 average daily ranges"
target_price: 46.39
target_logic: "T1 $46.39 = entry $45.41 + 1.5x R (R=$0.65); T2 $47.38 = entry + 3x R; structure ceiling = 52w high $56.98"
holding_window_days: 21
catalyst: "2027-02-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $131.1M; pass"
invalidation: "loses EMA20 $45.41 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
