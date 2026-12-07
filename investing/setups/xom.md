---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $163.27 ahead of the 2027-01-29 print"
entry_price: 163.27
stop_price: 161.89
stop_logic: "chandelier trail: HH22 $172.58 - 3x ATR $3.56 = $161.89 — exit when decline exceeds ~3 average daily ranges"
target_price: 165.35
target_logic: "T1 $165.35 = entry $163.27 + 1.5x R (R=$1.38); T2 $167.42 = entry + 3x R; structure ceiling = 52w high $187.24"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2213.6M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($3.56)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-07 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
