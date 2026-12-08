---
ticker: BBY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: breakout
entry_trigger: "close above $107.54 (52w high) on >1.2x 20d avg volume"
entry_price: 107.54
stop_price: 96.37
stop_logic: "chandelier trail: HH22 $107.54 - 3x ATR $3.72 = $96.37 — exit when decline exceeds ~3 average daily ranges"
target_price: 124.30
target_logic: "T1 $124.30 = entry $107.54 + 1.5x R (R=$11.17); T2 $141.06 = entry + 3x R; structure ceiling = 52w high $107.54"
holding_window_days: 21
catalyst: "2027-03-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $310.8M; pass"
invalidation: "closes back below the breakout level $107.54 within 2 sessions, or breakout volume < 1.2x average"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
