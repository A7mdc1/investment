---
ticker: PSX
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $249.84 ahead of the 2027-02-02 print"
entry_price: 249.84
stop_price: 234.99
stop_logic: "chandelier trail: HH22 $255.91 - 3x ATR $6.97 = $234.99 — exit when decline exceeds ~3 average daily ranges"
target_price: 272.10
target_logic: "T1 $272.10 = entry $249.84 + 1.5x R (R=$14.84); T2 $294.36 = entry + 3x R; structure ceiling = 52w high $297.78"
holding_window_days: 21
catalyst: "2027-02-02 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $837.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($6.97)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-22 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
