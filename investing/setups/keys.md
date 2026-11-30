---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $290.28 holding the uptrend (no breakdown on volume)"
entry_price: 290.28
stop_price: 281.59
stop_logic: "chandelier trail: HH22 $335.48 - 3x ATR $17.96 = $281.59 — exit when decline exceeds ~3 average daily ranges"
target_price: 303.30
target_logic: "T1 $303.30 = entry $290.28 + 1.5x R (R=$8.68); T2 $316.32 = entry + 3x R; structure ceiling = 52w high $389.95"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $477.8M; pass"
invalidation: "loses EMA20 $290.28 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
