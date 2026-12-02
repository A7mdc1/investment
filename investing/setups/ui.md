---
ticker: UI
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: pullback
entry_trigger: "pullback to EMA20 $653.42 holding the uptrend (no breakdown on volume)"
entry_price: 653.42
stop_price: 608.13
stop_logic: "chandelier trail: HH22 $729.95 - 3x ATR $40.61 = $608.13 — exit when decline exceeds ~3 average daily ranges"
target_price: 721.35
target_logic: "T1 $721.35 = entry $653.42 + 1.5x R (R=$45.29); T2 $789.28 = entry + 3x R; structure ceiling = 52w high $1095.15"
holding_window_days: 21
catalyst: "2027-02-05 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $60.9M; pass"
invalidation: "loses EMA20 $653.42 on rising volume"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
