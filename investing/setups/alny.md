---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $166.77 holding the uptrend (no breakdown on volume)"
entry_price: 166.77
stop_price: 155.68
stop_logic: "chandelier trail: HH22 $180.94 - 3x ATR $8.42 = $155.68 — exit when decline exceeds ~3 average daily ranges"
target_price: 183.42
target_logic: "T1 $183.42 = entry $166.77 + 1.5x R (R=$11.10); T2 $200.06 = entry + 3x R; structure ceiling = 52w high $480.21"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $420.8M; pass"
invalidation: "loses EMA20 $166.77 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-03 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
