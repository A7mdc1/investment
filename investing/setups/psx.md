---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $247.16 ahead of the 2027-02-03 print"
entry_price: 247.16
stop_price: 242.66
stop_logic: "chandelier trail: HH22 $265.17 - 3x ATR $7.50 = $242.66 — exit when decline exceeds ~3 average daily ranges"
target_price: 253.91
target_logic: "T1 $253.91 = entry $247.16 + 1.5x R (R=$4.50); T2 $260.66 = entry + 3x R; structure ceiling = 52w high $297.78"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $779.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($7.50)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-10 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
