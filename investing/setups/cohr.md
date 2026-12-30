---
ticker: COHR
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $245.50 ahead of the 2027-02-03 print"
entry_price: 245.50
stop_price: 235.62
stop_logic: "chandelier trail: HH22 $295.19 - 3x ATR $19.86 = $235.62 — exit when decline exceeds ~3 average daily ranges"
target_price: 260.32
target_logic: "T1 $260.32 = entry $245.50 + 1.5x R (R=$9.88); T2 $275.15 = entry + 3x R; structure ceiling = 52w high $439.96"
holding_window_days: 21
catalyst: "2027-02-03 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1629.8M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($19.86)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-30) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-30 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
