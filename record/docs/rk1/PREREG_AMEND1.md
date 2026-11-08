# RK-1 PREREG_AMEND1 (track agent, successor to the stalled agent; 2026-11-06, written before any run it governs)

conjecture1_proved = False. PREREG_LEAD.md (31ff233c) and PREREG.md (c475c357) are unchanged and binding. This file adds one
design-rule change, two clarifications and two disclosures. Nothing below changes a prediction.

## 1. Diagnosis of the three prep failures (K-3, K-4, K-23 at L = 1.0; rk_fz.py:186 `assert T > T1 and Tsh > T`)

- What failed: the second clause, T♯ > T. The three params files have T_sharp = T exactly (123.9777, 108.6423, 93.6536).
- Why: rk_design.py:39 searches T♯ = T + g over a grid that STARTS at g = 0, taking the first g with
  Ω(T + g) − λ − 2·tail(g)·(A − λ) ≥ β_min. At g = 0, tail(0) = 1/2 (KB kernel symmetric) and the test reduces to the trivial
  bound Ω(T) − A ≥ β_min (valid since φ + ψ² = 1, comb ≤ A, λ ≤ A). At L = 1.0 the split point T = T* + D is dominated by the KB
  split distance D ≈ 90–114 needed for η = 1e−5·margin, so T ≈ 94–124 ≫ T_op ≈ 9–12, where Ω_K(T) already exceeds A:
  K-3: Ω(123.98) ≈ 7.06 > A = 6.33; K-4: Ω(108.64) ≈ 7.08 > 6.51; K-23: Ω(93.65) ≈ 8.54 > 8.33. K-20 passed only because
  Ω(94.91) ≈ 8.43 < A = 10.55, so its first passing g was > 0 (T♯ = 103.92).
- So the failure is a DESIGN-RULE defect (the grid admits g = 0), not a code defect and not a refusal. rk_fz's strict assert is
  Y1's hypothesis "T♯ > T" in (C4) (dq1/Y1/memo.md, §2 (C4)); it is KEPT unchanged.

## 2. Design-rule change (the only parameter-rule change)

- rk_design.py: T♯ is the first grid point with g > 0 (grid[1:], step top/800) that passes the β test. Nothing else changes.
  For any design where the old rule gave g > 0 the result is identical, so the K-20 L = 1.0 certificate and all existing L = 2.0,
  2.25 and EP5 designs (all have T♯ > T) are unaffected. The three L = 1.0 designs are re-run under the new rule, then certified.
- rk_fz.py, rk_bchol.py, rk_objects.py: no edit.

## 3. Clarifications (they make PREREG's wording operational; no new freedom)

- (a) Twin runs E1/E2: params = the EP5 design at that L, with lam = max(λ_K-20, λ_EP5) (Schur strings in out/schur/, at
  L′ = L + ε/2) and A_common = max(A_K-20, A_EP5) rounded UP (two nextafter steps on the float; rk_fz asserts A_common ≥ each
  object's own Arb A). Both objects run with the same params file except `obj`.
- (b) "Refused through its margin" (bb pre-flag) means: the certified floor min(λ_A, λ_D) − ‖C_AD‖ is NOT > 0 (no certificate),
  AND a certified negative Rayleigh quotient of the head is exhibited by y1copy/y1_refuse.py (unedited copy) on the same head.
  E1 PASSES (as a soundness control) iff EP5 at 1.493945 is refused in this sense; a positive EP5 floor there = method FAILS.
- (c) DH replay: rk_fz with obj = DH and Y1's params dq1/Y1/out/L175_full/DH/params.json verbatim (n_sub = 640), then
  y1_refuse.py on both heads. PASS iff both Rayleigh quotients are negative and match Y1's −2.68968448084614e−23 (even),
  −7.78121225860504e−21 (odd) to ≥ 6 digits.
- (d) Missing Schur records (K-3 at L′ = 2.15 and 2.35, K-4 at 2.35, needed by the jobs2 designs) are produced by rk_schur.py with
  the same M = 2000, 600 iterations as the others.
- (e) Order: L = 1.0 (three re-runs + V2 for each K) → L = 2.0 (all four; costs measured) → E1, E2, DH → L = 2.25 (all four, if
  the measured 2.0 costs scaled by (N_cut ratio)^2.3 fit) → stretch L = 2.4 by PREREG's rule. Arb cap: 6 CPU-h total.

## 4. Disclosures

- rk_objects.py and plan_ops.py ran at 22:04 (pycache 22:04:57), before PREREG (22:08:45): float planning only (compressed
  λ_max, T_op, the two EP5 coefficient checks); they computed no value of any form and decided nothing.
- rk_objects.py was then EDITED (mtime 22:12, after PREREG, before any certificate run); the 22:04 version is not on disk. Every
  run from 22:12 on, including the K-20 L = 1.0 certificate, used the current file (md5 recorded in MEMO).
- The predecessor's V1 replay (out/V1_zeta_V115) gives Y1's floor 8.67502350694794e−44 to all printed digits, and its V2
  head-vs-geom check passes (rel gaps 3.1e−13, 9.6e−12). These were run before this amendment; they are validations, not
  deciding runs for any K.
