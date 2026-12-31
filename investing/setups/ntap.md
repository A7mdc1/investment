---
ticker: NTAP
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $191.29 holding the uptrend (no breakdown on volume)"
entry_price: 191.29
stop_price: 183.72
stop_logic: "chandelier trail: HH22 $208.00 - 3x ATR $8.09 = $183.72 — exit when decline exceeds ~3 average daily ranges"
target_price: 202.66
target_logic: "T1 $202.66 = entry $191.29 + 1.5x R (R=$7.58); T2 $214.03 = entry + 3x R; structure ceiling = 52w high $240.73"
holding_window_days: 21
catalyst: "2027-03-04 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $315.8M; pass"
invalidation: "loses EMA20 $191.29 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
