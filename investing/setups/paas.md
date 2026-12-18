---
ticker: PAAS
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $34.86 holding the uptrend (no breakdown on volume)"
entry_price: 34.86
stop_price: 32.17
stop_logic: "chandelier trail: HH22 $36.91 - 3x ATR $1.58 = $32.17 — exit when decline exceeds ~3 average daily ranges"
target_price: 38.89
target_logic: "T1 $38.89 = entry $34.86 + 1.5x R (R=$2.69); T2 $42.92 = entry + 3x R; structure ceiling = 52w high $68.96"
holding_window_days: 21
catalyst: "2027-02-17 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $175.5M; pass"
invalidation: "loses EMA20 $34.86 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-18 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
