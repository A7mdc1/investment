---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $175.01 ahead of the 2027-02-01 print"
entry_price: 175.01
stop_price: 161.44
stop_logic: "chandelier trail: HH22 $189.54 - 3x ATR $9.37 = $161.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 195.37
target_logic: "T1 $195.37 = entry $175.01 + 1.5x R (R=$13.57); T2 $215.72 = entry + 3x R; structure ceiling = 52w high $288.80"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $119.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.37)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
