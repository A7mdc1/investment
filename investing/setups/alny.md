---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $169.91 holding the uptrend (no breakdown on volume)"
entry_price: 169.91
stop_price: 160.07
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $7.99 = $160.07 — exit when decline exceeds ~3 average daily ranges"
target_price: 184.67
target_logic: "T1 $184.67 = entry $169.91 + 1.5x R (R=$9.84); T2 $199.43 = entry + 3x R; structure ceiling = 52w high $450.08"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $419.2M; pass"
invalidation: "loses EMA20 $169.91 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
