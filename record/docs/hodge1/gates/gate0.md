# HODGE-1 Gate 0 (2026-10-12)

## Decision
- **Full one-prime Weil positivity by structure: NO-GO.** No candidate reaches it on any interval of the window.
- **Pole-free one-prime theorem: GO,** with its value restated below. The operator chose this target, and it is
  partly in Lean.

## Evidence
Sources: A/literature_map.md, B/structure.md (rounds 1 and 2), C/verdicts.md (independent implementation).

- **Positivity splits into two steps.**
  - (H) is positivity on the pole-free class H = {∫ g e^{x/2} = ∫ g e^{-x/2} = 0}. This is the two-condition
    class, paperFT g (±i/2) = 0.
  - (S) is one Schur scalar per sector, the pole step.
- **(H) has a structural route.** It combines two pieces.
  - The strip bound |Q2(g)| <= ||g 1_strips||^2 (PROVED, also for complex g, L < log 2; C confirmed it).
  - The prime-free inequality (ARCH): K >= w2 * 1_strips on H.
  - (ARCH) holds numerically up to L1 = 0.47755, with margin 0.0606 at L = 0.45. The even sector binds; the
    odd sector crosses only at 0.5417.
  - C's independent basis gives a value stable to 1e-6 for n = 72 to 1020, so there is no basis artefact.
  - These numbers are Ritz upper bounds; a proof needs lower bounds.
- **(S) has no structural route.**
  - Its margin falls from 1.2e-3 at L = 0.3466 to 4.3e-8 at 0.549, roughly like exp(-57 L^2).
  - It is a pole problem, open conceptually even without a prime.
  - Every fake input (q = 1.9, 2.1, 2.5, and 1.05 w2) breaks (S) only. So the prime-specific content lives in
    (S), not in (H).
- **The pure Sonin route is dead.**
  - K - w2 Q2 >= SoninTr fails everywhere (PROVED).
  - ||P_S theta(2) P_S|| = 1 (PROVED).
  - The Sonin split reaches only L = 0.390.
  - gamma(L) < 1 only up to L ~ 0.365.
- **Temple bound on (S) (B, round 2).** With 8 Ritz trial vectors of the full even form, the bound is
  7.6e-6 > 0 at L = 0.45 (the true value is 1.62e-5). The controls go negative correctly. It needs a rigorous
  L^2 residual and a rigorous lower bound on mu2, so it would be computer-assisted, not conceptual.

## Value of the GO target (C's caveat, accepted)
- **The statement is not new.** Positivity on H for L <= 0.4775 already follows from KWin2_BridgeHeavy (full
  class, L <= 1/2, certificate).
- **What is new is the method.**
  - The exact Lean identity for the one-prime Weil form on the pole-free class.
  - The strip reduction to a prime-free archimedean uncertainty inequality.
  - Possibly a proof of (ARCH) without a monolithic certificate.
- **(ARCH) is prime-agnostic.** It cannot satisfy the gate's control clause and says nothing prime-specific.
- **Consequence for Phase 1b.** It is worth doing only if (ARCH) gets a CONCEPTUAL or cheap proof. A
  heavy certificate for it would be strictly weaker than what KWin2 already gives.

## Corrections recorded
- **The Lean class must be the two-condition class.** On the one-condition class (paperFT g (I/2) = 0 alone)
  the strip bound fails: -0.547 at L = 0.45. Hodge1's corollary must add paperFT g (-I/2) = 0.
- **B's hside.py k-side values for L > 0.56 are invalid.** The chi table was extrapolated past u = 1.12. CC's
  two-condition -E >= 0 holds to L = 0.505738 (confirmed by C).
- **2c does not reach 0.47.** k = 1 converges to 0.0407 at 0.45 and crosses zero at 0.4710.
- **Converged anchors (C).** The floor at L = 0.5 is 9.3317e-7. The even Schur margin at 0.549 is 4.306e-8.
  e9's spline figure of 5.7e-8 is superseded.

## Where the prime's influence sits (for the reassessment)
Entirely in (S): the even-sector pole scalar. The margin is set by the low zeros gamma_2 to gamma_5 plus the
tail, not by gamma_1, because the minimiser nearly vanishes at 14.13. The only handle so far is the
Temple/Ritz bound with a few trial vectors.

conjecture1_proved = False.

## Addendum: the two classes (C, classes.py; identical at two discretisations to 1e-6)

lambda_min at L = log2/2, 0.36, 0.37, 0.40, 0.45, 0.47 and 0.4775:

| Class | Operator | Values | Positive up to |
|---|---|---|---|
| Two-condition, H_e (+) H_o | K - w2*Pi | 0.547, 0.476, 0.407, 0.223, 0.0606, 0.0166, 0.00011 | L1 = 0.477550 |
| One-condition, ghat(i/2) = 0 | K - w2*Pi | 0.0723, 0.0069, -0.056, -0.265, -0.547, -0.633, -0.662 | L1 = 0.361177 |
| One-condition | K alone | 0.0723 down to 0.0045 at L = 0.37 | L = 0.371606 |
| One-condition | true K - w2*Q2 | 0.0723 down to 6.6e-4 | the whole range above |

- **The Phase 1 theorem is stated on the two-condition class.** Hodge1 is getting the PoleFree2 corollary.
- **New prime-specific phenomenon.** On the one-condition class, positivity past L = 0.3716 holds only because
  the p = 2 term helps in cross-sector directions, those with ghat_e(i/2) = -ghat_o(i/2) ≠ 0. There K itself
  is indefinite. This is a second place, besides the pole scalar (S), where the prime's influence is
  essential, and it is a pole-free positivity statement. It is a candidate for the reassessment.

## Phase 1b decision (2026-10-12, after D/design.md)
- **Route 1, Sonin: DROPPED.** Its reach is 0.389, or 0.420 with the -E surplus; it fails at 0.45. It is
  also never certificate-free.
- **Route 2, certificate (KWin2 + penalty + strip block): 1b-A started.** Instance H45 at L = 9/20, with
  floors 0.0375 even and 0.348 odd. Estimated cost: about 1 min and at most 5 GB per sector; about 2,300
  lines of Lean. It completes the Phase-1 chain end to end:
  weil_positivity_poleFree2_window45, plus the prime-free strip inequality as its own theorem.
- **1b-B (direct pole-free certificate to L = 0.5493): HELD for the operator.** Even floor 6.3e-4, about 19
  GB per sector. It would be a NEW positivity range on the pole-free class: (1/2, 0.5493] is beyond
  KWin2's L <= 1/2. It is a certificate, not a conceptual result.

## Phase 1 COMPLETE (2026-10-12): kernel-checked, verified by the lead
Branch hodge1/one-prime-pole-free in [Arda checkout], local and not pushed: 6e3d18950, d926aa030,
4131c7653, 89c980aca, 9735e1c70. All 25 guard lines are [propext, Classical.choice, Quot.sound]; no sorry,
admit or native_decide. Hodge1_Window45 builds (8,809 jobs).

**Headline theorems.**
- Hodge1.weil_positivity_poleFree2_window45: for every IsWeilTest g with PoleFree2 g
  (paperFT g (±I/2) = 0) and supp g ⊆ [-L, L], L <= 9/20, we have 0 <= Re weilForm (autocorr g).
- Hodge1.arch_strip_window45 is the prime-free strip inequality, with margin:
  (3/100)||g||^2 + (log 2/sqrt 2) ∫_strips |g|^2 <= archW g.
- Hodge1.re_weilForm_eq_archW_sub_prime is the exact one-prime identity on the pole-free class,
  2L <= log 3.

**Negative controls, kernel-checked as false.** lam above the head eigenvalue in each sector, and the
strip weight 1.3 w2.

**Cost.** Cert45E is 127 s and 13.1 GB; Cert45O is 141 s and 12.5 GB (macOS RSS). Both are outside
defaultTargets.

**Value, stated honestly.** The positivity statement is not a new range: KWin2 covers the full class for
L <= 1/2. What is new:
- the structural chain (CC Theorem 1 plus one proved prime lemma);
- the exact one-prime identity;
- the prime-free strip inequality, proved with margin 0.03.

## Cross-check from 23's cone experiment (exp2 section 6, 2026-10-12)
- **Anchors reproduced at L = 0.45 to 3-4 digits.** One-condition lambda 0.0023721; K -0.2009; two-condition
  even class 0.066128.
- **Below (log 3)/2 the positivity cone is an interval in the prime-2 weight b(2).**
  - The upper wall is the even pole Schur step (S), and it is the thinnest: 2.8e-2 at L = 0.40, 1.0e-3 at 0.45,
    3.6e-5 at 0.50, 1.5e-6 at 0.549.
  - The lower wall is the odd sector, 10 to 26 times farther out.
  - The one-condition "cross-sector help" is that lower wall seen on a smaller class, so it is not an
    independent prime signal. My recommendation to study it is withdrawn.
- **Moving the prime off 2 follows the same first-order law.** There is no new arithmetic signal.
- **Optional designs for our engines, not started.** An arb pole decomposition for L in [0.6, 2]; Temple
  lower bounds for both b(2) walls; the two-parameter (location, weight) region.

## e9's function-field filter on the polarized-dynamics bridge (2026-10-12; AI work, not reviewed)
Memo: [auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md. Verdict: NO-GO.
- **The analogue stays indefinite.** The Carlitz analogue of the G_m toy is exact, yet stays indefinite even
  where RH is Weil's theorem.
- **Hodge index over Galois-automorphism graphs sees only zero counts.** It depends on how many zeros each
  character has, never on where they are.
- **The sign comes only from the q-Frobenius graph,** the degree-averaged Hecke operator, whose number-field
  analogue is the R_{>0} scaling direction.
- **For HODGE-1.** The Weil positivity sign cannot come from discrete Hecke data alone. It must involve the
  continuous scaling, which is the archimedean side.

## Phase 1b-B COMPLETE (2026-10-12): PR #710, verified by the lead
- **Theorem.** `Hodge1.weil_positivity_poleFree2_window5493`: positivity on PoleFree2 for every L <= 5493/10000.
  This is a NEW range past KWin2's 1/2, proved by certificate. The margin is (1/2000)·||g||^2 at L*.
- **Certificate.** Direct, with the p = 2 comb inside the symbol, the pole terms replaced by a penalty, and no
  strip relaxation. Head eigenvalues: 6.307e-4 even, 0.01379 odd.
- **Negative controls, kernel-checked false.** q = 2.1 gives -0.0716; weight 1.05·c2 gives -0.00684; and lam
  above the even head eigenvalue. So this positivity is specific to the prime 2 and its weight.
- **Build.** All 36 guard lines are standard axioms. Every module is ≤ 10.4 GB on macOS; the monolithic
  certificate needed 36 GB, so it was staged. CI uses its own job, rvm-bridge-hodge1-heavy.

## Merged and composed (2026-10-13)
- **#710 merged (5e7084cf0) on the operator's instruction.** The lakefile conflict with e9's PFConverseA/B/C
  libraries was resolved by keeping both; the build and CI policy tests were re-checked locally.
- **Composition with e9's PFConverse on main.** weil_positivity_poleFree_implies_rh (with the forward half,
  rh_iff_poleFree_weil_positivity) uses the same pole-free class as Hodge1.PoleFree2. Combined with
  window5493: RH ⇔ PoleFree2 Weil positivity for supports L > 5493/10000. A reformulation, not progress.
  A Lean corollary module Hodge1_RHReduction is proposed to e9.
- **Registry nodes for the HODGE-1 headlines are proposed.** Author: me. AI read-back: 23. Grant: e9. Judge:
  rvm_bridge Comparator. Waiting on e9 for the judge path of the heavy modules.
