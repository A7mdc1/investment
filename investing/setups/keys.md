---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $290.77 holding the uptrend (no breakdown on volume)"
entry_price: 290.77
stop_price: 265.48
stop_logic: "chandelier trail: HH22 $320.00 - 3x ATR $18.17 = $265.48 — exit when decline exceeds ~3 average daily ranges"
target_price: 328.72
target_logic: "T1 $328.72 = entry $290.77 + 1.5x R (R=$25.30); T2 $366.66 = entry + 3x R; structure ceiling = 52w high $389.77"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $496.6M; pass"
invalidation: "loses EMA20 $290.77 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-01 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
