---
ticker: ASML
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $1347.70 ahead of the 2027-01-27 print"
entry_price: 1347.70
stop_price: 1294.59
stop_logic: "chandelier trail: HH22 $1441.13 - 3x ATR $48.85 = $1294.59 — exit when decline exceeds ~3 average daily ranges"
target_price: 1427.37
target_logic: "T1 $1427.37 = entry $1347.70 + 1.5x R (R=$53.11); T2 $1507.04 = entry + 3x R; structure ceiling = 52w high $1993.64"
holding_window_days: 21
catalyst: "2027-01-27 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2004.5M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($48.85)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
