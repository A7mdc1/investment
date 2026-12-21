---
ticker: FSLR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $149.57 holding the uptrend (no breakdown on volume)"
entry_price: 149.57
stop_price: 137.22
stop_logic: "chandelier trail: HH22 $158.96 - 3x ATR $7.25 = $137.22 — exit when decline exceeds ~3 average daily ranges"
target_price: 168.09
target_logic: "T1 $168.09 = entry $149.57 + 1.5x R (R=$12.35); T2 $186.62 = entry + 3x R; structure ceiling = 52w high $320.62"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $356.9M; pass"
invalidation: "loses EMA20 $149.57 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-21 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
