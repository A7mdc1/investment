---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $155.60 holding the uptrend (no breakdown on volume)"
entry_price: 155.60
stop_price: 132.53
stop_logic: "chandelier trail: HH22 $173.26 - 3x ATR $13.58 = $132.53 — exit when decline exceeds ~3 average daily ranges"
target_price: 190.22
target_logic: "T1 $190.22 = entry $155.60 + 1.5x R (R=$23.08); T2 $224.83 = entry + 3x R; structure ceiling = 52w high $288.56"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $168.7M; pass"
invalidation: "loses EMA20 $155.60 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
