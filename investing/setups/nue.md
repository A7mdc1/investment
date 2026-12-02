---
ticker: NUE
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $257.06 ahead of the 2027-01-25 print"
entry_price: 257.06
stop_price: 256.72
stop_logic: "chandelier trail: HH22 $287.70 - 3x ATR $10.33 = $256.72 — exit when decline exceeds ~3 average daily ranges"
target_price: 257.58
target_logic: "T1 $257.58 = entry $257.06 + 1.5x R (R=$0.34); T2 $258.09 = entry + 3x R; structure ceiling = 52w high $287.54"
holding_window_days: 21
catalyst: "2027-01-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $387.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($10.33)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-02 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
