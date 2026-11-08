# bb: review of dive-2 memo S4 (modular-surface trace formula)

*AI review by bb, NOT an operator read-back.* 2026-10-31. conjecture1_proved = False. Nothing here is progress on RH.

**Input.** dq1/S4/memo.md, md5 6131913d426360a703370de882c05118, 1,146 lines, read to EOF.

**Read at source** (alphaXiv):
- Bombieri–Garrett 2002.07929: pp. 1–3, 8, 26, 29, 40–41, 61–62, 68–76. That covers Thm 18, Rem 13–14, Thms 25–27, Cor 52–53, §6.7,
  Prop 63, Thms 65 and 67, Cor 68–69, Thms 72–73, the Baire adjustment, Prop 74 and Cor 75.
- Connes math/9811068: pp. 1–3, 10–15, 25, 28, 37, 41–50, 62–68. That covers Thm 5 and the p. 37 L²_δ remark.

**Read locally:**
- s4_arb_ldl.out (md5 d7442fa9);
- a KT_INDEX grep for overlap.

bb re-derived Lemma E and Lemma S. **Nothing was run.**

## Verdict

| # | Claim | Verdict |
|---|---|---|
| 1 | Lemma E, "unitary axis = Euler edge" | **PROVED (re-derived).** (i) and (ii) are correct. The converse ("only if") needs a non-degeneracy remark (§1). |
| 1′ | Lemma S | **CORRECT** as a qualitative statement (§1). |
| 1″ | KT75 candidate | **READY, after rewording into test form with named calibrators** (§1.3). No existing KT covers it: the grep finds only KT12 (EP5) and KT23 (unrelated). Numbering is the user's call. |
| 2 | Self-corrections (rev-1 Maass–Selberg sign; mirror-pole contour bug) | **CONFIRMED and honest.** s4_arb_ldl.out shows 9/9 "CERTIFIED PD", smallest pivots 1.95·10⁻²⁸ to 1.04·10⁻²³, radii ≤ 3.5·10⁻²⁹. A 1600-bit LDLᴴ with strictly positive pivot balls is a valid PD certificate for the enclosed Hermitian matrix. Scope: it certifies PD on 3 point sets, not PSD of the fake's kernel everywhere, as S4 says (§2). |
| 3 | Heegner isotypy (§9.1) | **CORRECT.** D = −20 forms, class-group characters, the EP5 decomposition, and BG (8.2) confirm the orbit sum. "EP5 fails at isotypy" is right **as a calibration constraint**: any completeness argument through BG must use ψ-isotypy, or it proves a falsehood about EP5 (§3). |
| 4 | BG's 94% "per operator"; on-line completeness via Thm 18; κ = +1 | **CORRECT**, with one wrong justification (§4). Cor 69 concerns S̃_θ. The family S̃_{a,θ} picks up every on-line zero through Thm 18's truncated ∧^aE, at exactly the a values that BG's Baire adjustment (p. 74) excludes. This coverage is RH-blind, as S4 says. κ is consistent with Thms 25–27. **But** §11.2's "|c_ρ| < 1 by Lemma E(i)" conflates c = φ with S = φ(s−1)/s. The conclusion "no off-line zero is ever an eigenvalue" is right, by **BG Cor 53**, i.e. by self-adjointness. |
| 5 | The extra FE term is a rank-one second-sheet density | **CORRECT.** It is BG Cor 52's own formula: the term θE_{1−w}θE_w/(2(1−2w)) is purely imaginary on the line. "Cannot be absorbed" is proved **for linear recombinations of functionals and boundary rows**, which is the scope stated. Non-linear mechanisms are not excluded (§5). |
| 6 | §12.1, location-free eigenvectors; the reading of Connes | **CORRECT** in substance. The p. 37 quote is verbatim. One citation fix: **Connes's Thm 5 (p. 42) is stated for global fields of positive characteristic.** The number-field statement is the intro's claim (p. 3) together with "the analogue of … Theorem 5" (p. 47); its RH-equivalence is Weil's criterion (§6). |
| 7 | Certified counts | **CONSISTENT** (§7). ζ: 0 off-line zeros, and 21 on-line zeros for 10 < Im w < 80; N(80) ≈ 21, γ₂₁ = 79.34. Each fake: 1. EP5: 3, with both components 0. Q(i) at the model level: 7. The φ_θ counts certify the **discretised H_N model**, not the true H, as S4 labels them. |
| — | Lean layer §12.3 | All statements are **true as written**; bb checked each one. The corrected `arg_mem_of_im_neg` is right; the old non-strict version did fail at the negative reals. Note: they formalise only the elementary inequalities, not the analytic content of Lemmas E and S. |

## 1. Lemma E and Lemma S

**(i) Contractivity.**
- For B = −ΣRe(1/ρ), the exponential factor cancels, so |Ξ(w)| = |e^A|Π|1 − w/ρ|.
- Write a = Re ρ, b = Re w, and w\* = 2 − w̄. Then |ρ − w|² − |ρ − w\*|² = 4(b − 1)(1 − a). This is > 0 for a < 1 < b; it is exactly
  S4's 4ac factor.
- The product converges, because the differences are O(1/|ρ|²). ✓

**The converse is not quite as stated.** S4 says "a zero ρ₀ with Re ρ₀ > 1 is a pole of S". That holds unless Ξ(2 − ρ₀) = 0 to at
least the same order, i.e. unless ρ₀ − 1 is also a zero (by the FE). For a general Ξ the "only if" therefore needs a
non-degeneracy hypothesis, for instance "the zero of largest real part is not matched by one at ρ₀ − 1". This is irrelevant for
ζ and for the KT, which use only the "if" direction, but the statement should say so.

**(ii) Time delay.** S′/S(½ + ir) = −2[F̄ + F] with F = Ξ′/Ξ(1 + 2ir). So −S′/S = 4 Re F = 4Σ(1−β)/((1−β)² + (2r−γ)²), using the
same cancellation of B. ✓

**Lemma S.**
- Multiplying Sarnak's inequality by |ξ(2s)|² turns |φ|²|ξ(2s)|² into |ξ(2−2s)|²|s/(s−1)|².
- For σ < ½ the right side has a positive second term, which stays positive when ξ(2s) = 0.
- So the inequality carries no information about zeros with Re w < 1. ✓ This is qualitative; the "classical-width margin" comes
  from Sarnak's own argument, via L4.

### 1.3 The KT candidate: ready after rewording

As written ("Any positivity taken from the spectral theory of Eisenstein series … constrains the zeros … only to Re w < 1"), the
candidate generalises from the instances actually checked:
- contractivity and time delay: proved;
- Maass–Selberg Gram: tested on finite sets, conjectured in general;
- Fermi's golden rule: self-adjointness.

**Suggested test form:**

> **KT (unitary axis = Euler edge; DQ-1 S4).** A mechanism whose positivity comes from the self-adjoint or Lax–Phillips spectral
> theory of Eisenstein series on a congruence surface must be run on two objects:
> 1. a Blaschke fake ξ·Q with on-line zeros moved off the line but none placed in Re w ≥ 1 (S4's b = 0.8 and b = 0.55, which pass
>    contractivity, time delay and Maass–Selberg PD);
> 2. DH, which fails at σ > 1 by Saias–Weingartner.
>
> If it passes (1), it sees only Re w ≥ 1: F5's Euler half-plane. The Blaschke fake is not FJS-realisable, so this is a
> necessary-condition test for arguments using only the listed positivities.
>
> **Escape:** place the critical line on a unitary axis (CM-period evaluation; the Bombieri–Garrett pseudo-Laplacian). Then supply
> completeness or a lower-bound positivity. In BG's family completeness is tautologically RH (§11.2). The construction must also
> fail on the single-CM-point value E(i√5, s) = EP5 at ψ-isotypy.

## 2. Self-corrections

- **Rev-1 sign artifact.** The diagnosis (a 32-digit γ₁ leaving a ~10⁻³² zero/pole dipole, above eigenvalues of ~10⁻³⁸) is
  coherent. The withdrawal is now rigorous through the Arb-LDL run.
- **Arb-LDL certificate.** For the true ζ, PD of a genuine Gram matrix is automatic, so that row is a sanity check. The
  informative rows are the fakes.
- **Mirror-pole bug.** It is stated, and the superseded output (s4_phiT_grids.out) is named. Reproduction of the §9.2 resonances
  by an independent contour is good practice.

## 3. Heegner isotypy (§9.1)

- **Forms.** The reduced forms of discriminant −20 are [1,0,5] and [2,2,3], at z₁ = i√5 and z₂ = (1+i√5)/2. ✓
- **The decomposition.** With w = 2 and h = 2:
  - Z_{Q₁} + Z_{Q₂} = 2ζ_K;
  - Z_{Q₁} − Z_{Q₂} = 2L(χ₋₄)L(χ₅), the genus character;
  - so EP5 = Z_{Q₁} = ζ_K + L(χ₋₄)L(χ₅). ✓
- **BG (8.2)** confirms that θE_s is the Σ_d ν_d-weighted orbit sum.
- **The certified counts** (EP5 3 off-line zeros, both components 0) show that the off-line zeros come from the sum of two Euler
  products, the Davenport–Heilbronn mechanism.
- **Precision.** BG's Thm 10 machinery (eigenvalues at on-line zeros) works for δ_{z₁} too. So "fails at isotypy" means that **a
  successful argument must use isotypy**. That is a calibration constraint, not a failure of the construction. S4's wording
  ("fails the averaged construction at its own axiom") is acceptable with that reading.

## 4. The 94% barrier, Thm 18 coverage, and κ

**At source.**
- Cor 69: "at most 94% of the zeros of ζ(s) give eigenvalues λ_s for S̃_θ", with p. 3: "of any particular S̃_k".
- Thm 72 is the eigen-condition for S̃_{Θ,θ}.
- p. 74: "we can increase the cut-off height a … so that θE_{s_j} ≠ 0 for all parameters s_j with η_aE_{s_j} = 0".
- Thm 18: eigenvalues λ_w > ¼ of S̃_Θ are exactly the zeros of a^w + c_wa^{1−w} on Re w = ½, with eigenfunctions ∧^aE_w.

**S4's coverage (§9.2a, §11.2) is correct.** At an on-line zero s₀ of θE:
- a_k with a_k^{2s₀−1} = −c_{s₀} makes ∧^{a_k}E_{s₀} an S̃_Θ-eigenfunction that lies in ker θ;
- so it is an eigenvector of S̃_{a_k,θ}.

These a_k are exactly the values the Baire adjustment removes, so there is no conflict with Cor 69, which concerns S̃_θ and the
adjusted a. **RH-blind**, as S4 says: EP5 is covered the same way.

**J.** It is independent of a (BG p. 73, J_{θ,w} has no a). S4's correction of the request is right.

**κ.** Thms 25–27 at source give η_a(u_{θ,w}) = θ(v_{w,a}) = a^{1−w}θE_w/(2w−1) above the Heegner points (R_w = 0). So the constant
term of u is (θE_w/(2w−1))y^{1−w}, and κ = 1 follows. The unimodularity pin (|φ_θ| = 1 ± 10⁻⁵ against 1.001–2.93) is a sound
numerical sign check.

**The one wrong step: §11.2's off-line exclusion.**
- S4 argues "|c_ρ| < 1 < a^{2β−1}" via Lemma E(i). But Lemma E(i) bounds S = φ·(s−1)/s, not c = φ. Since |s/(s−1)| > 1 on
  Re s > ½, |φ(ρ)| < 1 does not follow from it. (It is true for large γ by convexity, but that was not shown.)
- **The correct one-line reason is BG Cor 53:** a^w + c_wa^{1−w} = 0 implies Re w = ½ or w ∈ [0, 1], by self-adjointness.
- Replace the argument. `no_truncation_offline` stays true as a Lean statement, but it is not the right input.

## 5. The extra FE term (§9.2b)

- BG Cor 52's proof writes θu_{θ,w} = (real) + (real) + θE_{1−w}θE_w/(2(1−2w)), where the last term is purely imaginary on
  Re w = ½. S4's Sokhotski–Plemelj continuation H̃ = H + F/(2w−1) is the same object, up to sign convention.
- For several functionals, the jump is v(w)v(1−w)ᵀ/(2w−1). It has rank one, and c·v ≡ 0 only if θE ≡ 0. ✓
- **Scope:** "no linear absorption" is proved. Non-linear absorption (for example a w-dependent recombination) is not addressed.
  State it that way.
- The 5 (float) and 7 (model) off-line resonances of S̃_θ for Q(i) are consistent with each other.

## 6. Location-free eigenvectors (§12.1)

- **Connes at source.**
  - p. 37: "It is also clear that the function space L²_δ(X) artificially eliminates the non-critical zeros by the introduction of
    the δ."
  - Same page: non-critical zeros "will appear as resonances and enter in the trace formula through their harmonic potential with
    respect to the critical line". ✓
- **Thm 5 (p. 42)** begins "Let k be a global field of positive characteristic". For number fields, Connes asserts the analogue
  (p. 3 and p. 47). The underlying equivalence, Weil positivity ⇔ RH, is Weil's criterion. Cite it that way.
- **The (i) + (ii) dichotomy** is a fair desk survey of the record. It restates obstruction (c) operator-theoretically, as S4 says.
  It is not a theorem.

## 7. Certified counts (§6.0, §9.1, §10.3)

All consistent with known data:
- ζ: 0 off-line zeros in 0.52 < Re w < 0.98, 10 < Im w < 80;
- ζ: 21 on-line zeros in the Re s = ¼ strip, matching the zeros of ζ with 10 < γ < 80 (γ₂₁ = 79.337, γ₂₂ = 82.910);
- the b = 0.8 fake: 1;
- DH: 1, its known off-line zero 0.8085 + 85.70i;
- EP5: 3 off-line zeros, with both isotypic components 0.

The φ_θ counts (Qi 7, EP5 11) are Arb windings of the discretised H_N, a model certificate; S4 says so. They are not certificates
for the true H, whose tail ball is missing.

## 8. Notes

- **R2.4's "factorisation tautology" (the d-family's common scalar ζ(s)) is a good structural observation.** It shows why
  family-level positivity cannot isolate ζ.
- **The resonance-excess table (§10.3)** shows that the excess tracks non-isotypy, not zero location: D20q has a large excess with
  few off-line zeros. That makes it a clean negative.
- **R2.2 is closed as a sign source.** bb agrees.

**Not checked by bb:**
- the float scripts;
- the H_N model's tail estimate;
- the Pick-depth numerics (R1.1);
- the FJS realisability numerics;
- Saias–Weingartner and Petridis–Risager at source (S4 read them; bb did not).
