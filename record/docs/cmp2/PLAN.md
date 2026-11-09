# CMP-2: the best unconditional, Heegner-free tenth-discriminant bound, kernel-checked (v2; KT-CMP2 v1 (§3) IN FORCE: the user's approval, 2026-10-25, "make it so")

v2 applies bb's REVIEW_CMP2_PLAN (f72ab14f): P1-P7. Pre-edit copy: PLAN_v1_f99d7589.md.

## 0. Target and honest frame

- **The target** (the user's words, 2026-10-25): "the best unconditional, Heegner-free bound, kernel-checked".
- **The bar today:**
  - q < 570, twinheterodox v6.1 (commit 44c7d6fc). It uses light machinery and its independent audit is still pending (CMP-1
    H').
  - The best kernel-checked bound is ours, d <= 652, via 7/8 (CN-1).
  - The categories nest: a light proof is also valid with QRH allowed (bb D6).
- **What CMP-1 showed** (DEEPER.md; REVIEW_CMP1_DEEPER 20c9acf1 + Add.1):
  - With a uniform zero-free input, the zero-free family needs a uniform sigma0 < 7/8 to go below 653.99 (bb D1).
  - BMOR is classification-based (bb D3).
  - H-78 is killed: bb D4 points 1-3, plus the Add.2 redundancy (7a0417af). Under h = 1, 7/8 for chi_{-d} is equivalent to
    Z_{Q_d} having no zeros in Re s > 7/8, a d-only property a computation could check.
  - v6.1's band margin at [570, 580] is 0.095%.
- **Credit.** The improvement route here builds on v6.1's mathematics: twinheterodox, with Green, van Dijk, Pratt, Kerr,
  michaelmross and Rosser-Schoenfeld as v6.1 credits them. The repo has no licence, so we use the mathematics with credit and copy
  no tex, code or data (bb (d)).
- **Not a race.** If we get a result, it is offered collaboratively. The user decides any contact or post and writes it.

## 1. What the scoping found (E1; exploration only, NOT a result; cmp2/explore/)

E1 used v6.1's own L(x) segments, so it is not independent (disclosed to bb).
- **Our rebuild of v6.1 sections 7.1-7.4** reproduces their [570, 580] numbers (lower 10.975413, upper 10.965024).
- **Their degree-16 kernel is the exact optimum of its family:** the top generalized eigenvector of (G, Hm).
- **The optimal main-term gap grows with degree:** 0.0160 (16), 0.0270 (20), 0.0370 (24), 0.0430 (28).
- **What kills the higher degrees is the ERROR ACCOUNTING.** The multiplier S = sum |c_j| F(d_j) grows from 8.9e24 (16) to 5e42
  (28), and the effective per-exponent error is about 8.6e-30.
- **Idea X1:** compute the Poisson nonzero modes of A_q explicitly (K-Bessel series, as in our rcs_edge) and bound only their tail
  beyond N modes (about e^(-2 pi N v)). Then the cancellation costs only precision. If X1 holds, the margin at 570 could triple.
  Whether that moves the BOUND below 570 depends on how L(x) changes with the band; the pointwise curve (control C4) tests that.

## 2. Workstreams

| id | what | depends on |
|---|---|---|
| R0 (= CMP-1 H') | our own derivation notes for v6.1, sections 2-8, and our own certificate code, INCLUDING L(x) (the determinant envelope: auxiliary-prime sieve, valuation, size, refinements), under bb's protocol. DERIVED inputs are re-derived at source: parameters.json's rs_table comes from Rosser-Schoenfeld 1962 (Table I, Theorems 4, 6, 9 and 14), and likewise any computed k values (bb P3) | lead now; agents after 10-28 |
| X1-abs | the cheap step first (bb P1(b)): a sharp ABSOLUTE bound on the true Poisson modes, 2 pi^s v^(1/2-s) K_{s-1/2}(2 pi n b v)/Gamma(s), via K_nu(x) <= sqrt(2 pi/x) e^(-x + nu^2/(2x)) for nu >= 0, and the matching d/dnu bound for B'. The modes decrease in t = b v, so the bound at v- is uniform on the band. The estimate (bb) is S x 3.5e-33: degree 20 is admissible (about 7e-5); degree 24 is not. In Lean this needs a Bessel BOUND (CN-1 has one), not Bessel values | R0's outer layer |
| X1-signed | only if X2 shows degree >= 24 is worth it: the signed modes A_q = F_q + sum_{b,n>=1} 2(-1)^(nb) 2 pi^s n^(s-1/2) (b v)^(1/2-s) K_{s-1/2}(2 pi n b v)/Gamma(s), with the (-1)^(nb) sign checked against a direct lattice sum as in cs_validate; they enter BOTH obligations (the gap at Q0 AND the Y-derivative cells) through Taylor models in v (order about 10, cells of width 0.01) | X1-abs, X2 |
| X2 | kernel optimisation: generalized eigenproblem and Lukacs-type positive-polynomial families (sigma0 + y sigma1 + (1 - y) sigma2), over (d, e, degree) | X1 |
| X3 | per-scale determinant parameters (v6.1's RESEARCH.md: "useful exploratory improvements" not needed for 570), plus a band schedule below 570 | R0 |
| B | a new bound: bands [Q*, 570] certified by R0 + X1-X3; then the sieve below Q*; Q* is whatever certifies | X1-X3 |
| K | FIRST a feasibility scoping with its own stop rule (bb P5): Rosser-Schoenfeld in Lean beyond the decide cutoff of 1e4; the determinant's size bounds; Green's algebra; Bessel values if X1-signed is used; an F0 statement review and size estimates. THEN kernel-checked: Lean statement (F0-style review), band certificates as decide/norm_num lemmas via Mirrormere/CN-1 numerics (EM zeta, Bohr-Mollerup gamma, digamma), combined with CN-1's d <= 652 for q >= 652; Comparator with both kernels | B (or 570 if B fails) |

## 3. Kill test KT-CMP2 v1 (DRAFT)

A claimed bound counts only if it meets every item.
- **0. Statement.** The exact theorem (h(K) = 1 implies q < Q*) and every input, with its source and lines.
- **1. Labels.** PROVED, CITED-READ, CERTIFIED or COMPUTED for every step; nothing load-bearing FROM MEMORY.
- **2. Independence** (bb (b)):
  - our derivation in our own words;
  - our code reads only v6.1's PARAMETERS where used, listed with source lines;
  - our numbers are frozen and md5-sent to bb BEFORE any comparison;
  - nothing of v6.1's tex, code or JSON is copied.
- **3. Controls** (bb (c)):
  - C1, true h = 1, as a truth sandwich (bb P2):
    - C1a: at q = 163 (and 67 and 43 where valid), check L(x) <= T_n(e^x) stage by stage, then kernel-averaged lower <=
      integral of h T_n, then integral of h T_n <= U, with T_n computed from the field's actual split primes. Any violation is a
      bug, and the check localises it.
    - C1b: with band constants recomputed for [163, 163], the certificate must NOT pass.
    - Where a hypothesis fails at 163 (the auxiliary prime, the sieve rows), name the step, run C1a on the rest, and record that
      C1b is impossible. Recomputed constants must each satisfy their own hypotheses.
  - C2: v6.1's fixed parameters at 560 must fail.
  - C3, degradation of an INPUT at first order (bb P4): a Rosser-Schoenfeld constant 1% worse, or a row's k, must lower the
    gap. A kernel perturbation is too weak a test, since the optimum loses only to second order.
  - C4: a pointwise margin curve on narrow bands over [Q* - 10, 580].
  - C5 (X1): with the explicit modes switched off, the error must return to v6.1's E_A accounting.
  - C6 (X1-signed): mode cutoffs N and 2N must agree to within the tail bound.
- **4. Certification.** Exact rational or Arb interval arithmetic for every inequality, including uniformity in q over each band
  (derivative cells as in v6.1 section 8.1), and an explicit tail bound for the modes. With X1-signed: cancellation-aware
  evaluation via Taylor models in v in both obligations, since plain band intervals re-create about 1e9 at degree 28.
  Precision is S-aware (S <= 5e42 needs 45+ extra digits).
- **5. Independent replay.** bb re-derives each band's numbers with its own code.
- **6. Kernel-check** (for the "kernel-checked" claim): the statement is reviewed before the proof work; both kernels via
  Comparator; a closure audit; standard axioms only; negative controls rejected; Lean only through leanlock, within the cap of 4.
- **7. Governance:**
  - nothing leaves the team without the user's word;
  - the user writes any comment;
  - AI use is disclosed;
  - attribution is checked at source;
  - a certified q < 570 is a new record, so it goes to the user first.

**Stop rules:**
- X1-abs must double the certified margin at 570 at degree <= 20, or report that. X1-signed runs only if X2 shows degree >= 24 is
  worth it. Otherwise B stops at X3's gain.
- If no band below 570 certifies, the deliverable is K at 570, i.e. kernel-checked v6.1 on [570, 652] plus CN-1, and an honest
  negative for B.

## 4. Sequencing and resources

1. **Now (lead):**
   - R0 derivation notes for sections 2-6;
   - the X1 design note (mode formula, tail bound) for bb;
   - this plan and KT to bb, then the user.
2. **After 2026-10-28 16:00 ET:** agents cmp2-R0 (L(x) code), cmp2-X1, cmp2-X2/X3, and later cmp2-K, with bb reviewing each.
3. **Constraints:**
   - mpmath/Arb only (no floats in any claim);
   - BLAS threads pinned to 1;
   - Lean only via leanlock (4 slots, shared);
   - no lake on the shared packagesDir;
   - md5s computed before quoting.
4. **Governance (bb P7):** KT-CMP2 is IN FORCE (the user, 2026-10-25). Agents start after 2026-10-28 16:00 ET.
5. **REC-1 stays paused** (SIGSTOP) unless the user resumes it.
