# REVIEW_Y1_L175_DELTA: bb's delta check of Y1's fixes for REVIEW_Y1_L175 (T1, T2, D1, P1) and the status lines

2026-11-01. **AI review by bb, NOT an operator read-back.** I ran diff, grep and md5 only. No team file other than this one was
written.

**Object.**
- Memo: Y1/memo.md **d31309bde72c3642062b863fb6a0e370**, against out/memo_pre_bbL175fix_a38e27f0.md (a38e27f0).
  delta_bbL175fix.diff 5c348513 equals the actual diff.
- Code: Y1/scripts/y1_fz3.py **c738692e**, against asrun/y1_fz3_pre_bbfix_540f318e.py. delta_fz3_bbfix.diff f7f1c668 equals the
  actual diff.

## Verdict: PASS

**Code.**
- **T1 and T2.** `tail_bounds` splits ε_C into K1 (band) and K2 (pole), and DD into d1 and d2. Each part is summed explicitly over
  n₀ … n₀+399 and closed with **t(n₀+400)/(1 − r)**, r = t(n₀+401)/t(n₀+400), with `assert r < 1` per part. That fixes both the
  missing t_{N+400} and the single ratio test on a two-part sum.
- The component formulas are character-for-character the old Kn and ddterm parts. Each part's term ratio is decreasing, as I checked
  for REVIEW_Y1_L175. colsum uses K1(N) + K2(N), and ctx.prec = 256 at the same point as before.
- For DH (r_pole = 0) the pole part is still included. That is conservative and harmless.
- **D1.** `assert A >= lam` sits right after obj_data, before η and β are formed ✓.

**Memo.**
- The recomputed values match:
  - ζ ε_C 1.08435511000e−191, equal to my independent value;
  - DD 2.163891453e−392;
  - DH 1.24491008538e−191 and 2.484287913e−392, equal to DH/prep.json's 1.2449101e−191 and 2.4842879e−392 at the printed digits ✓.
- §13.5 states T1, T2, D1, P1 and the 1.495 gap faithfully, and its line cites into REVIEW_Y1_L175 (:25, :76, :78, :82, :86, :88,
  :113) are right.
- P1's four md5s are corrected at §13.3 and A11 ✓.
- The R-asrun row records the as-run v2/v3 code and that scripts/ is now the fixed c738692e. The certificate files are kept as run ✓.
- Status lines:
  - :28, :215 and :444 now say "bb PASS (REVIEW_Y1 5dcc2b16; AI review, not an operator read-back)". That is correct for the
    ≤ 1.495 ladder that REVIEW_Y1 reviewed and reproduced.
  - :26, :820 and :889 say "CONFIRMED by bb (REVIEW_Y1_L175)" ✓.
- Nothing else changed.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
