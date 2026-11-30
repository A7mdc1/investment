---
ticker: LLY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $1375.65 holding the uptrend (no breakdown on volume)"
entry_price: 1375.65
stop_price: 1334.92
stop_logic: "chandelier trail: HH22 $1475.25 - 3x ATR $46.78 = $1334.92 — exit when decline exceeds ~3 average daily ranges"
target_price: 1436.75
target_logic: "T1 $1436.75 = entry $1375.65 + 1.5x R (R=$40.73); T2 $1497.84 = entry + 3x R; structure ceiling = 52w high $1475.79"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $4136.9M; pass"
invalidation: "loses EMA20 $1375.65 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-11-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
