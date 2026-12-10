---
ticker: ASND
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $270.62 holding the uptrend (no breakdown on volume)"
entry_price: 270.62
stop_price: 261.54
stop_logic: "chandelier trail: HH22 $286.15 - 3x ATR $8.20 = $261.54 — exit when decline exceeds ~3 average daily ranges"
target_price: 284.23
target_logic: "T1 $284.23 = entry $270.62 + 1.5x R (R=$9.07); T2 $297.83 = entry + 3x R; structure ceiling = 52w high $286.08"
holding_window_days: 21
catalyst: null
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $183.8M; pass"
invalidation: "loses EMA20 $270.62 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
