---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $168.28 holding the uptrend (no breakdown on volume)"
entry_price: 168.28
stop_price: 158.24
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $8.60 = $158.24 — exit when decline exceeds ~3 average daily ranges"
target_price: 183.32
target_logic: "T1 $183.32 = entry $168.28 + 1.5x R (R=$10.03); T2 $198.37 = entry + 3x R; structure ceiling = 52w high $476.78"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $427.4M; pass"
invalidation: "loses EMA20 $168.28 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-04 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
