---
ticker: DDOG
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $185.78 holding the uptrend (no breakdown on volume)"
entry_price: 185.78
stop_price: 185.48
stop_logic: "chandelier trail: HH22 $222.43 - 3x ATR $12.32 = $185.48 — exit when decline exceeds ~3 average daily ranges"
target_price: 186.23
target_logic: "T1 $186.23 = entry $185.78 + 1.5x R (R=$0.30); T2 $186.69 = entry + 3x R; structure ceiling = 52w high $300.55"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $834.1M; pass"
invalidation: "loses EMA20 $185.78 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
