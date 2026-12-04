---
ticker: AMAT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $346.85 holding the uptrend (no breakdown on volume)"
entry_price: 346.85
stop_price: 321.93
stop_logic: "chandelier trail: HH22 $404.10 - 3x ATR $27.39 = $321.93 — exit when decline exceeds ~3 average daily ranges"
target_price: 384.23
target_logic: "T1 $384.23 = entry $346.85 + 1.5x R (R=$24.92); T2 $421.62 = entry + 3x R; structure ceiling = 52w high $737.81"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2866.3M; pass"
invalidation: "loses EMA20 $346.85 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
