---
ticker: KLAC
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $152.82 ahead of the 2027-01-28 print"
entry_price: 152.82
stop_price: 127.25
stop_logic: "chandelier trail: HH22 $156.90 - 3x ATR $9.88 = $127.25 — exit when decline exceeds ~3 average daily ranges"
target_price: 191.18
target_logic: "T1 $191.18 = entry $152.82 + 1.5x R (R=$25.57); T2 $229.54 = entry + 3x R; structure ceiling = 52w high $306.25"
holding_window_days: 21
catalyst: "2027-01-28 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $1842.2M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($9.88)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-20 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
