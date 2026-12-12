---
ticker: SANM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $159.02 ahead of the 2027-02-01 print"
entry_price: 159.02
stop_price: 139.72
stop_logic: "chandelier trail: HH22 $173.26 - 3x ATR $11.18 = $139.72 — exit when decline exceeds ~3 average daily ranges"
target_price: 187.96
target_logic: "T1 $187.96 = entry $159.02 + 1.5x R (R=$19.30); T2 $216.91 = entry + 3x R; structure ceiling = 52w high $288.60"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $134.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($11.18)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-12 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
