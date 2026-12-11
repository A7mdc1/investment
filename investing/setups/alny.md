---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $171.36 holding the uptrend (no breakdown on volume)"
entry_price: 171.36
stop_price: 160.84
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $7.73 = $160.84 — exit when decline exceeds ~3 average daily ranges"
target_price: 187.15
target_logic: "T1 $187.15 = entry $171.36 + 1.5x R (R=$10.52); T2 $202.93 = entry + 3x R; structure ceiling = 52w high $426.88"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $398.9M; pass"
invalidation: "loses EMA20 $171.36 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-11 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
