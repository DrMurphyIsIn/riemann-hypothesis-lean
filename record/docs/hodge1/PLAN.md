# HODGE-1: Weil positivity with one prime inside, by structure (2026-10-12)

## Goal
Find a CONCEPTUAL proof (Connes-Consani style: Sonin space / prolate / semilocal trace formula,
not a numerical certificate) of Weil positivity for test functions g supported in [-L, L] with
(log 2)/2 < L < (log 3)/2. In this window the only prime term is p = 2, so the form is

    W(g) = A(g) - w2 * Q2(g),   A = archimedean part + pole terms,
    Q2(g) = f(log 2) + f(-log 2),   f = g * g~ (autocorrelation),   w2 = log 2 / sqrt 2.

This is the first case of "Weil positivity with the primes inside": the semilocal case S = {inf, 2}.
It is the smallest instance of the Hodge-index analogue, not RH. conjecture1_proved = False.

## What is already known (do not redo)
- Proved by CERTIFICATE (kernel-checked, main): positivity for every smooth compactly supported g
  with 2L <= 1 (KWin2_BridgeHeavy), and 2L <= log 2 without primes (KWin_Bridge).
- Proved CONCEPTUALLY (main, PR #699, rvm_bridge ArchS* modules): Connes-Consani Theorem 1 (pole-free
  two-condition class, 2L <= log 2: W_inf >= SoninTr >= 0), Thm 6.11, Thm 4.7, Cor 2.3
  (archW + Dfun >= 0 for ANY support). Summary: telperion/docs/ARCHIMEDEAN_PROGRAMME_SUMMARY_2026-10-11.md.
- Structure found by e9 (research branch, one_prime note): the pole term is rank one per sector,
    even: +2 (int f cosh(x/2))^2,   odd: -2 (int f sinh(x/2))^2.
  With K = archimedean part without poles, positivity <=> (i) K - w2 Q2 >= 0 on the hyperplane where
  the pole functional vanishes (margins at L = 0.549: 0.0011 even, 0.044 odd: comfortable), AND
  (ii) one Schur scalar per sector, rho = 2 <p, (K - w2 Q2)^{-1} p>, rho_even <= -1, rho_odd <= 1
  (measured -1.000000057 and 0.99910 at L = 0.549: the even scalar is the knife edge).
- Floors (Legendre basis, 60 digits): 9.37e-7 (L=0.50), 3.49e-7 (0.52), 1.07e-7 (0.54), 5.63e-8 (0.549).
- The archimedean part alone (with poles) stops being positive at L ~ 0.372 (odd sector).
- Davenport-Heilbronn and fake-prime-location controls exist (e9). A real proof must FAIL for a fake
  prime location outside q in [2 - 4.9e-7, 2 + 2.2e-5] at L = 0.549, and for DH-type data.
- Q2 is NOT low rank: it is the shift by log 2 compressed to [-L, L]; effective rank ~ (2L - log 2) x
  bandwidth. On the Fourier side it is the multiplier 2 cos(t log 2).
- Symbol-level positivity is impossible: Psi(t) = Re digamma(1/4 + it/2) - log pi is negative near
  t = 0, so positivity comes from the support restriction (uncertainty), which is exactly what the
  Sonin space encodes in CC's proof.

## Sources (read-only)
- main: [Arda checkout] (detached at origin/main). ArchS* modules in telperion/examples/rvm_bridge/lean/,
  KWin*.lean, docs above, telperion/docs/RH_CLOSURE_SHAPE_2026-10-11.md.
- e9 research: [Arda checkout] (detached at origin/research/weil-positivity-search),
  telperion/research/weil_positivity/{WEIL_POSITIVITY_SEARCH_2026-10-11.md, one_prime/*}.
- Sourced CC reading: B/connes_consani_reading.md. Ladder: gate0/weil_ladder.md.

## Phase 0 (no Lean). Two agents in parallel, then a controls/verify agent.
- A `semilocal-reader`: literature and derivation map -> A/literature_map.md.
- B `one-prime-structure`: numerical-analytic search for a structural inequality -> B/structure.md.
- C `adversary` (after A and B): every candidate inequality is run against the fake-prime and DH
  controls and an independent recomputation -> C/verdicts.md.

### Gate 0 (gates/gate0.md)
GO to Phase 1 (a written proof, then Lean on the rvm_bridge island in new Hodge1_* modules) only if
there is a pen-and-paper argument for SOME interval (log 2)/2 < L <= L1 whose every inequality is
numerically verified with a stated margin, and which fails as it should on the controls. Record L1.
Otherwise record the obstruction precisely (which step fails, by how much, at which L).

## Rules
- No Lean builds, no git commits or pushes, no edits under [Arda checkouts]; write only under hodge1/.
- Python: pin BLAS threads (OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1 before numpy). Use mpmath for any
  quantity below 1e-10. [local engine dir]/venv/bin/python has numpy/mpmath.
- Every number in a deliverable must come from a script saved next to it.
- Mark each claim PROVED (with argument), VERIFIED-NUMERICALLY (with margin and precision) or
  CONJECTURED. Never present a numerical observation as a proof.

## Addendum 2026-10-12: e9's cautions (forwarded to both agents)
- **Where the difficulty is.** The hyperplane step is comfortable: K alone is positive there, and the
  prime only costs margin. All the tightness is in the even Schur scalar, which is the balance
  between the pole and p = 2. Under RH it is min sum_gamma |f^(gamma)|^2 / (2|f^(i/2)|^2). A proof
  must bound that ratio from below using the archimedean side plus p = 2, and must use the pole term
  exactly.
- **Anchor basis.** The rho anchor is from the spline basis. It is re-anchored in the Legendre basis.
- **Realistic first target: 2L <= 0.9 (L <= 0.45).** Margins there are about 10^4 times those near
  0.549. Near the top, positivity pins the prime to about 7 digits, so any proof there likely ends
  with a computer-assisted step.
- **Gate 0 is unchanged in form.** L1 is expected well below (log 3)/2. A conceptual proof on
  (log 2)/2 < L <= 0.45 would already be the result.

## Addendum 2026-10-12: [owner]-23's entry points (forwarded to both agents)
- **Exact identity, already in Lean.** ArchS7.cc_thm47 holds for every IsWeilTest g, any support:
  SoninTr(g) = archW(g) + Re E_plus(autocorr g). So on the one-prime window the target is exactly
  SoninTr - Re E_plus + poles >= w2 Q2. Use ArchS3.re_archSide_eq_poles_add_archW for the split.
- **The prime term couples two scales.** Dilation by 2 breaks the support half of the Sonin
  condition, so the prime term couples S(1,1) with a dilate of it. Expect Sonin projections at two
  scales (CC's semilocal picture).
- **What carries over from CC1's inequality route.** chi is certified only on [0, log 2], and the K_I
  certificates only at |I| = 1/2 and log 2. The section-5 algebra (S8, prop55) already reaches
  l < log 3. The slack past log 2 is unmeasured, so that measurement comes first.

## Phase 1 (started 2026-10-12, on the operator's instruction): the pole-free one-prime theorem
**Target.** Weil positivity on the pole-free class with p = 2 inside, for (log 2)/2 < L <= L1 (about 0.4775;
the exact L1 comes from the adversary's verdict, C/verdicts.md):
    paperFT g (i/2) = paperFT g (-i/2) = 0  and  supp g in [-L, L]  =>  0 <= Re weilForm (autocorr g).
This is the Connes-Consani Theorem 1 analogue with the first prime inside. It is NOT specific to the prime:
it also holds for fake q near 2. The prime-specific content sits in the pole scalar, which is reassessed after this.

**Two steps.**
1. Reduction, provable now with no numerics (Lean agent `hodge1-lean`, worktree [Arda checkout], branch
   hodge1/one-prime-pole-free, new modules Hodge1_*.lean on rvm_bridge):
   - (a) strip lemma: for L < log 2, Q2(g) = 2 Re autocorr g (log 2) <= integral of |g|^2 over the two strips;
   - (b) for 2L < log 3 the prime side of autocorr g is exactly the n = 2 term;
   - (c) on the pole-free class the pole terms vanish;
   - so Re weilForm (autocorr g) >= archW g - w2 * stripEnergy g.
2. The archimedean inequality archW g >= w2 * stripEnergy g on the pole-free class, with no prime in it. Design
   agent `arch-ineq-design`, conceptual (Sonin) route versus certificate route (KWin2-style, pole-free class
   via a penalty term), with cost and reach. Output -> D/design.md.

**Rules for Phase 1.** Lean builds one target at a time through leanlock with
ARDA_LEAN_SLOTS=1. Never a plain `lake build` of the island. Stop if swap exceeds 8 GB. Commit locally on
hodge1/one-prime-pole-free; no pushes. Do not edit lakefile.toml's existing entries, defaultTargets or
AxiomGuardRvMBridge.lean. New lean_lib stanzas go only at the end of lakefile.toml (coordinate with
[owner]-23 at merge). Every theorem is checked with #print axioms: standard three only, no sorry,
no native_decide.

## More sources (from [owner]-23, 2026-10-12)
- gate0/connes_consani_map.md: state of the CC programme. It covers Yoshida 1992, CC 2021,
  zeta-cycles, CCM and CvS 2511.22755/23257, Deninger, Haran, Borger and Kucharczyk-Scholze, and notes that
  there is no prior formalisation.
- gate0/weil_ladder.md and dh_diagnostic.md: lambda_min(L), and where DH separates from
  zeta (L ~ 1.86 per the ladder's -1e-10 threshold; CORRECTED to L ≈ 1.713 by 23's
  near-kernel memo, gate3/g3_near_kernel.md, where lambda_min = -5.97e-30 at 1.715).
- research_notes/Narrowing the zeta zero free strip/ and followups/.
