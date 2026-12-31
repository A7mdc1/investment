---
ticker: ANET
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $228.09 ahead of the 2027-02-09 print"
entry_price: 228.09
stop_price: 210.26
stop_logic: "chandelier trail: HH22 $238.28 - 3x ATR $9.34 = $210.26 — exit when decline exceeds ~3 average daily ranges"
target_price: 254.84
target_logic: "T1 $254.84 = entry $228.09 + 1.5x R (R=$17.83); T2 $281.58 = entry + 3x R; structure ceiling = 52w high $238.34"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1418.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.34)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
