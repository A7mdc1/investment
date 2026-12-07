---
ticker: STLD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $226.91 ahead of the 2027-01-25 print"
entry_price: 226.91
stop_price: 215.05
stop_logic: "chandelier trail: HH22 $242.64 - 3x ATR $9.20 = $215.05 — exit when decline exceeds ~3 average daily ranges"
target_price: 244.71
target_logic: "T1 $244.71 = entry $226.91 + 1.5x R (R=$11.86); T2 $262.51 = entry + 3x R; structure ceiling = 52w high $287.23"
holding_window_days: 21
catalyst: "2027-01-25 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $199.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.20)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
