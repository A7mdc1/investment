---
ticker: DIOD
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $80.71 ahead of the 2027-02-09 print"
entry_price: 80.71
stop_price: 78.29
stop_logic: "chandelier trail: HH22 $90.95 - 3x ATR $4.22 = $78.29 — exit when decline exceeds ~3 average daily ranges"
target_price: 84.35
target_logic: "T1 $84.35 = entry $80.71 + 1.5x R (R=$2.42); T2 $87.98 = entry + 3x R; structure ceiling = 52w high $125.91"
holding_window_days: 21
catalyst: "2027-02-09 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $36.0M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($4.22)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
