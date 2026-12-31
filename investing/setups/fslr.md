---
ticker: FSLR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $144.90 ahead of the 2027-02-23 print"
entry_price: 144.90
stop_price: 139.30
stop_logic: "chandelier trail: HH22 $156.72 - 3x ATR $5.81 = $139.30 — exit when decline exceeds ~3 average daily ranges"
target_price: 153.29
target_logic: "T1 $153.29 = entry $144.90 + 1.5x R (R=$5.60); T2 $161.69 = entry + 3x R; structure ceiling = 52w high $321.27"
holding_window_days: 21
catalyst: "2027-02-23 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $302.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($5.81)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
