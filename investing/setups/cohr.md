---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $231.99 ahead of the 2027-02-03 print"
entry_price: 231.99
stop_price: 199.44
stop_logic: "chandelier trail: HH22 $276.75 - 3x ATR $25.77 = $199.44 — exit when decline exceeds ~3 average daily ranges"
target_price: 280.81
target_logic: "T1 $280.81 = entry $231.99 + 1.5x R (R=$32.55); T2 $329.63 = entry + 3x R; structure ceiling = 52w high $440.21"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2043.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($25.77)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-08 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
