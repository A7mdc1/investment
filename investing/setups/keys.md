---
ticker: KEYS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $292.42 holding the uptrend (no breakdown on volume)"
entry_price: 292.42
stop_price: 267.40
stop_logic: "chandelier trail: HH22 $313.49 - 3x ATR $15.36 = $267.40 — exit when decline exceeds ~3 average daily ranges"
target_price: 329.96
target_logic: "T1 $329.96 = entry $292.42 + 1.5x R (R=$25.03); T2 $367.50 = entry + 3x R; structure ceiling = 52w high $390.13"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $464.0M; pass"
invalidation: "loses EMA20 $292.42 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
