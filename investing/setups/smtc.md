---
ticker: SMTC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $112.53 holding the uptrend (no breakdown on volume)"
entry_price: 112.53
stop_price: 103.35
stop_logic: "chandelier trail: HH22 $128.66 - 3x ATR $8.44 = $103.35 — exit when decline exceeds ~3 average daily ranges"
target_price: 126.30
target_logic: "T1 $126.30 = entry $112.53 + 1.5x R (R=$9.18); T2 $140.07 = entry + 3x R; structure ceiling = 52w high $202.03"
holding_window_days: 21
catalyst: "2027-03-15 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $214.1M; pass"
invalidation: "loses EMA20 $112.53 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
