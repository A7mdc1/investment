---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $171.81 ahead of the 2027-02-11 print"
entry_price: 171.81
stop_price: 162.67
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $7.12 = $162.67 — exit when decline exceeds ~3 average daily ranges"
target_price: 185.51
target_logic: "T1 $185.51 = entry $171.81 + 1.5x R (R=$9.14); T2 $199.22 = entry + 3x R; structure ceiling = 52w high $427.38"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $523.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.12)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-23 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
