---
ticker: XOM
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $162.41 ahead of the 2027-01-29 print"
entry_price: 162.41
stop_price: 157.13
stop_logic: "chandelier trail: HH22 $166.03 - 3x ATR $2.97 = $157.13 — exit when decline exceeds ~3 average daily ranges"
target_price: 170.32
target_logic: "T1 $170.32 = entry $162.41 + 1.5x R (R=$5.28); T2 $178.24 = entry + 3x R; structure ceiling = 52w high $187.32"
holding_window_days: 21
catalyst: "2027-01-29 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $2004.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($2.97)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: ratios OK, business screen NOT confirmed (sector data unavailable 2026-12-31) — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-31 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
