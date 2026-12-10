---
ticker: AEM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $174.87 holding the uptrend (no breakdown on volume)"
entry_price: 174.87
stop_price: 172.44
stop_logic: "chandelier trail: HH22 $196.07 - 3x ATR $7.88 = $172.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 178.52
target_logic: "T1 $178.52 = entry $174.87 + 1.5x R (R=$2.43); T2 $182.17 = entry + 3x R; structure ceiling = 52w high $253.53"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $406.9M; pass"
invalidation: "loses EMA20 $174.87 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
