---
ticker: AMAT
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $299.88 ahead of the 2027-02-11 print"
entry_price: 299.88
stop_price: 295.28
stop_logic: "chandelier trail: HH22 $350.12 - 3x ATR $18.28 = $295.28 — exit when decline exceeds ~3 average daily ranges"
target_price: 306.79
target_logic: "T1 $306.79 = entry $299.88 + 1.5x R (R=$4.60); T2 $313.69 = entry + 3x R; structure ceiling = 52w high $738.62"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2247.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($18.28)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-28 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
