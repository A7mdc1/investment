---
ticker: ALNY
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $172.00 ahead of the 2027-02-11 print"
entry_price: 172.00
stop_price: 164.25
stop_logic: "chandelier trail: HH22 $184.03 - 3x ATR $6.59 = $164.25 — exit when decline exceeds ~3 average daily ranges"
target_price: 183.63
target_logic: "T1 $183.63 = entry $172.00 + 1.5x R (R=$7.75); T2 $195.26 = entry + 3x R; structure ceiling = 52w high $426.80"
holding_window_days: 21
catalyst: "2027-02-11 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $509.4M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.59)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-25 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
