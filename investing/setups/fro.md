---
ticker: FRO
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $46.52 holding the uptrend (no breakdown on volume)"
entry_price: 46.52
stop_price: 45.44
stop_logic: "chandelier trail: HH22 $50.44 - 3x ATR $1.67 = $45.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 48.13
target_logic: "T1 $48.13 = entry $46.52 + 1.5x R (R=$1.08); T2 $49.75 = entry + 3x R; structure ceiling = 52w high $57.02"
holding_window_days: 21
catalyst: "2027-02-26 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $129.8M; pass"
invalidation: "loses EMA20 $46.52 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
