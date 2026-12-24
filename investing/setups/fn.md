---
ticker: FN
status: draft            # machine-filled by scaffold.py, UNREVIEWED — review & set planned to approve
setup_type: earnings_run
entry_trigger: "enter near $351.55 ahead of the 2027-02-01 print"
entry_price: 351.55
stop_price: 325.81
stop_logic: "chandelier trail: HH22 $402.41 - 3x ATR $25.53 = $325.81 — exit when decline exceeds ~3 average daily ranges"
target_price: 390.16
target_logic: "T1 $390.16 = entry $351.55 + 1.5x R (R=$25.74); T2 $428.77 = entry + 3x R; structure ceiling = 52w high $749.57"
holding_window_days: 21
catalyst: "2027-02-01 earnings"
earnings_plan: no_earnings_in_window
liquidity_check: "avg $vol $305.3M; pass"
invalidation: "no positive drift 5 sessions pre-print / gives back >1 ATR ($25.53)"
shariah:
  status: unverified     # ALWAYS unverified from the scaffold — only a human Zoya/Musaffa screen sets compliant
  source: null
  screened: null         # pre-check: business OK, ratios OK — verify in Zoya/Musaffa
---

## Notes
Scaffolded 2026-12-24 from Yahoo data — every level is a formula output. Edit anything
you disagree with, then set status: planned to approve. Shariah is UNVERIFIED until
you screen it in Zoya/Musaffa and record the result above.
