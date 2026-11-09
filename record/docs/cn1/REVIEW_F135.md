# REVIEW_F135: bb's review of CN-1 F1 (real-axis positivity), F3 (Chowla–Selberg survey) and F5 (split-prime witnesses), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**Inputs.** md5s recomputed by bb; each file was read to EOF.

| track | file | md5 | lines |
|---|---|---|---|
| F1 | F1/Positivity.lean | bab405c9 | 202 |
| F1 | F1/report.md | 086d96fc | 128 |
| F1 | build.sh, the build log, DONE | | |
| F3 | F3/survey.md | aeaafc7a | 311 |
| F3 | F3/f3_bound_check.py | 4dbed495 | 50 |
| F3 | DONE | | |
| F5 | F5/witnesses.json | d0b46c92 | 197 rows |
| F5 | F5/witnesses.py | aa7fdbfc | 305 |
| F5 | F5/report.md | 835d011b | 78 |
| F5 | DONE | | |

bb's artefacts are in review_cn1/F135/: Positivity_bab405c9.lean with F1_rebuild.log; bb_f3_check.py 2e3f8af0 with its log;
f3_rerun.log; bb_f5_check.py 94f9e95b with its log.

## Verdicts

- **F1: PASS (PROVED, re-checked by bb).**
- **F3: PASS as a survey, with one binding correction (S1).** It is about what Mathlib has, and it affects F4 and the wave-2 agent
  cn1-D-num.
- **F5: PASS (COMPUTED, reproduced independently).**

## F1: real-axis positivity

- **bb re-ran it.** bb compiled its own copy of Positivity.lean inside [local path] replay tools] with `lake env lean`, under leanlock. EXIT 0,
  with no warnings. The six `#print axioms` lines are exactly propext, Classical.choice and Quot.sound, matching the report verbatim.
  The source has no sorry, native_decide, axiom, implemented_by, admit or unsafe.
- **The OAI input is the replayed theorem.** OAI/NumberTheory/DirichletL/Nonvanishing.lean:19–24 in [local path] replay tools] is byte-identical to
  the [local path] copy the report cites. The statement is `{q} [NeZero q] (χ : DirichletCharacter ℂ q) (hs : 7/8 < s.re)
  (hpole : ¬(χ = 1 ∧ s = 1)) : LFunction χ s ≠ 0`, the theorem bb replayed on 2026-10-07 (local, unsandboxed).
- **The mathematics is CORRECT.**
  - The conjugation symmetry follows by the identity principle on {1}ᶜ, or on ℂ when χ ≠ 1, from the termwise identity on Re > 1. It
    is the same pattern as Mathlib's `riemannZeta_conj`, which bb confirmed at Harmonic/ZetaAsymp.lean:461.
  - The sign comes from `LSeries.tendsto_atTop` (L → χ(1) = 1), with no numerics, and the intermediate value theorem on Ioi 1, using
    Mathlib's non-vanishing on Re ≥ 1.
  - On Ioi(7/8) it uses OAI's zero-free region, where χ ≠ 1 makes L entire.
  - L(7/8) ≥ 0 follows by `ge_of_tendsto` along 𝓝[>] 7/8.
  - This is exactly what PLAN §1 step 5 needs.
- **Notes (do not block).**
  - F1-N1: "The χ-hypothesis is minimal" holds for item 1, since real values on the real axis force real coefficients. For items
    2–4 it is sufficient, not shown minimal. Say "sufficient".
  - F1-N2: the consumer still has to supply χ_{−d} as a `DirichletCharacter ℂ d` with `IsQuadratic` and χ ≠ 1. That is wave-2 A's
    job.
  - F1-N3: this is a Lean build check, not a Comparator run, as the report says. KT items (1) and (5) belong to F6.

## F3: the Chowla–Selberg survey

**bb re-derived steps A–L on paper. All are CORRECT.**
- **A.** Q ≥ ½(x² + y²) for d ≥ 7.
- **D.** The Gaussian Poisson step with α = by/2, giving (−1)^{kby}.
- **E and F.** The k = 0 term is Γ(s − ½)(4/(πdy²))^{s−½}. The assembly gives ½Z_Q = ζ(2s) + 2^{2s−1}√π Γ(s−½)/Γ(s) d^{½−s}
  ζ(2s−1) + E_d(s), the standard Chowla–Selberg split. At s = 7/8 it gives README step 4's constants.
- **G.** The AM–GM bound I(σ; a, b) ≤ e^{−√(ab)} Γ(σ−½)(2/a)^{σ−½}.
- **K.** The convex set V contains 7/8 and 2 + 10i, excludes 1, and lies in {Re s > ½}.
- **L.** The chain to B(d).
- **The summability in exchange 1.** Q ≥ x²/4 for |x| ≥ |y| holds in both cases.

**Inventory spot-check.**
- At d13f23b these exist at the cited lines: `Complex.tsum_exp_neg_quadratic` (:86), `integral_cpow_mul_exp_neg_mul_Ioi` (:372),
  `Real.integral_rpow_mul_exp_neg_mul_Ioi` (:465), `integral_tsum_of_summable_integral_norm` (:111),
  `mellin_differentiableAt_of_isBigO_rpow_exp` (:422), `differentiableOn_tsum_of_summable_norm` (:171),
  `summable_one_div_norm_rpow` (:203), `two_mul_le_add_sq` (:690), `isConnected_compl_singleton_of_one_lt_rank` (:125),
  `Real.Gamma_one_half_eq` (:307) and `eqOn_of_preconnected_of_eventuallyEq` (:223).
- `HasSum.of_nat_of_neg_add_one` and `tsum_int_eq_zero_add_two_mul_tsum_pnat` exist as `to_additive` names at NatInt.lean:350 and :592.

**Numerics reproduced.**
- bb re-ran f3_bound_check.py (EXIT 0), and every line matches §5.
- bb's own bb_f3_check.py uses its own Bessel series (the 2^{s+3/2} prefactor) and Arb at 256 bits:
  - E_7(7/8) = −9.54461958262e-4 and E_8(2) = 1.51951315782e-3, as quoted;
  - |E_655(7/8)| = 6.476e-36;
  - B(655) = 5.13444e-18;
  - B₀(655) = 1.0269e-17 < 3.3e-11;
  - π^{7/8} = 2.7227 < 3, Γ(3/8)/Γ(7/8) = 2.1754 < 3, and π√655/2 = 40.2013 > 40;
  - M(655) = 0.001137907420 > B(655);
  - B is strictly decreasing on every integer d from 7 to 2000.

**S1 (binding): Mathlib does have `riemannZeta_conj`.**
- §3's note for F4 and the F4 note in §6 say: "the realness of ζ at 3/4 and 7/8 … is NOT in the pinned Mathlib
  (`riemannZeta_ofReal`/`riemannZeta_conj`: no hits)". That is WRONG.
- At d13f23b, Mathlib/NumberTheory/Harmonic/ZetaAsymp.lean:461 has `theorem riemannZeta_conj (s : ℂ) : riemannZeta (conj s) = conj
  (riemannZeta s)`. Its docstring (:31) says it is valid for all s. F1's report already cites it.
- So ζ(σ) is real for every real σ, immediately. The survey runs together two different needs:
  - realness, which is free;
  - a certified enclosure of ζ(3/4) and ζ(7/8) (and ζ(7/4)) about Mathlib's `riemannZeta`, which is the real F4 problem. It may well
    need a representation valid on Re s > 0, carried over by M5, as the survey suggests.
- Correct both notes before cn1-D-num relies on them.

**Notes (do not block).**
- F3-N1: §2 L says "valid once e^{−c} ≤ 1 − 1/√2, i.e. d ≥ 7". The condition actually holds for every d ≥ 1 (it needs only
  c ≥ 1.23). Write "in particular for d ≥ 7".
- F3-N2: "Nothing in this plan is FROM MEMORY" holds. The search results for absent items (no Fourier transform of (x² + c²)^{−s}, no
  vertical-line Γ bound, no η or Euler–Maclaurin representation) are grep results, so they are fallible, as S1 shows. Label them
  "not found by grep", not as facts.
- F3-N3: M6 taking F2's identity as a hypothesis is fine for review, but F6 must discharge it, and KT item (4) requires the bound to be
  about this E_d. The plan says both.

## F5: the split-prime witnesses

**bb's own bb_f5_check.py** was written without witnesses.py. For every d with 4 < d ≤ 652 it recomputes from scratch:
- fundamentality and the radicand;
- the least prime p with 4p ≤ d that splits (by brute force on squares mod p; for p = 2, −d ≡ 1 mod 8);
- h by reduced forms;
- **that the principal form never takes the value p**, by brute force over a box that provably suffices. This is the content of the
  lemma itself.

Results:
- 197 fundamental d, 190 with a witness, and 7 without (d = 7, 8, 11, 19, 43, 67, 163). The maximum witness is 31, and the largest d is
  651.
- Row by row against witnesses.json, there are NO discrepancies in m, the witness, the split list or h.
- No witness is represented, every witness satisfies 4p ≤ d, and no witnessed d has h = 1.
- No split or ramified prime below the per-case bound is represented, in any d.

**The lemma is CORRECT as F5 states it.**
- "Split p < (d+1)/4 ⇒ h ≠ 1" works with the single bound. For d = 4m, p = m is represented (Q(0, 1) = m), but it divides d, so it is
  never split.
- **The d = 8 flag is CONFIRMED.** 2 is ramified, 2 < 9/4, Q = x² + 2y² represents 2, and h = 1. So a non-inert version needs bb's
  per-case bound, which is how bb's robustness remark was stated (REVIEW_PLAN_CN1, step 6: "below the per-case bound"). F5's reading
  is right, and its recommendation is right: formalise χ(p) = 1.
- The Kronecker symbol at p = 2 is correct for fundamental D. The ±1-mod-8 rule is standard, and D ≡ 7 (mod 8) cannot occur for odd
  fundamental D < 0.

**Note.** F5-N1: the report's side counts (136 discriminants with a ramified prime in range; 23 with the least witness above √(d/3);
3979 Kronecker checks) were not re-derived. They do not bear on the lemma.

## Record

- F1 bab405c9: PASS, kernel-checked and re-run by bb. F1-N1 to F1-N3.
- F3 aeaafc7a: PASS as a survey once S1 is corrected (Mathlib has `riemannZeta_conj`, so realness is free; the F4 problem is
  enclosure). F3-N1 to F3-N3.
- F5 d0b46c92: PASS, reproduced independently, d = 8 flag confirmed. F5-N1.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
