# REVIEW_ORTH2_POLE: bb's review of the pole track (ORTH-2; KT-ORTH2 in force, PLAN 8922611a)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF).
- pole/MEMO.md **97e3f204**.
- PREREG.md **2e5fead0** (mtime 19:16:36; logged by the lead at 19:16:50, before the first run at 19:30:46, so **6″ is MET**).
- CORE_DELTA_PROPOSAL.md e931bb8e.
- Scripts and outputs: certify*.py and *_out.json, scan*.py and logs.
- PREREG_LEAD 447fbee5 and PREREG_LEAD_AMEND fed7aa5a.

## Verdict: NO CONFIRMED

- **Closed by early stop (a)**, each on a registered prediction: P1 (Prop B), P3(H) (Theorem C) and P2 (Theorem C + Prop B).
- **P4 FAILS T-P1** but is NOT closed. That is consistent with the registered C5 Outcome B, and the headline must say so (P-1).
- **The lead's three questions** on P4 are answered below.
- **Required:** P-1 (scope of "class P closes") and P-2 (Theorem S's wording).
- **Plus one proof fix** in Lemma S (P-3).

### P4, the lead's questions

1. **Is (b) a restatement of RH? No. (b) is a correct, general Landau implication. Its hypothesis is an RH-strength POSITED positivity.**
   - **bb re-derived Prop P4.**
     - G = exp(−2θξ′/ξ)·exp(2θ/(s−β)). Its only real singularity is β, because ξ(σ) > 0 on ℝ.
     - Each zero ρ is an essential singularity, from exp(−2θm/(s−ρ)).
     - If the measure is ≥ 0 and σ_c > β, the integral would continue across a regular real point, contradicting Landau. If σ_c < β, it
       would be analytic at the essential singularity β. So σ_c = β.
     - Hence G is analytic on Re s > β, and there is no zero there. At β = 1/2 this gives RH. For β < 1/2 positivity is impossible,
       because there are zeros on the line.
   - **What it is not.**
     - It is not KT1: the kernel is not R by definition.
     - Whether RH ⇒ positivity is unknown. Under RH the exponent −4θΣ_γ w/(w²+γ²) + 2θ/w is not of Bernstein type, so no general
       principle supplies the sign.
   - **Classification.** An RH-sufficient positivity that is not derived: NIP-1 bin (B)-type, the same family as Suzuki's (ω, ν)
     criterion. It is a zero-detector of (Derived sign lost) (iii) type. Item 2 fails.
2. **Does (b) also hold for DH? Yes, verbatim.**
   - The proof uses only a real function with no real zeros whose symbol is a Laplace transform.
   - DH has off-line zeros (β₀ ≈ 0.808), and zeros with Re > 1. So DH's P4 kernel MUST turn negative somewhere.
   - Its window positivity on (0, 9) (COMPUTED) is consistent with the memo's heuristic detection scale x ≈ 2·10².
   - So the mechanism separates ζ from DH only through DH's zeros, never at an axiom: closure rule (i) FAILS, and (c) FAILS, as the memo
     says. Windows are also (Precision)-blind.
3. **"(a) not derivable from the primes (Thm S)" and "false for small θ (Lemma S)".**
   - **Theorem S ✓ as a theorem, but the memo's reading of it is too strong (P-2).** It proves that in every factorization with zero
     content the factor carrying exp(−a/(s−1)), a > 0, is signed: Lemma R at Landau point 1, or Theorem C. So positivity cannot arise
     FACTOR-WISE from λ ≥ 0 and the positivity of the completion. It does not show that no argument from prime data could prove (a).
     Say "not derivable factor-wise (termwise) from λ ≥ 0 (Thm S)".
   - **Lemma S ✓ (PROVED), with a gap in the normalisation (P-3).**
     - bb re-derived the identity: (log G)′ = −L[ν] with ν = 2θ·y·m and m = [1/(e^{2y}−1) + e^{βy} − e^y]dy + ΣΛ(n)δ_{log n}, from
       ψ′(w+1) = ∫t e^{−wt}/(e^t−1)dt and 1/(s−b)² = L[y e^{by}].
     - Hence xμ_θ = ν∗μ_θ.
     - m < 0 on I = [0.6, 0.69] for β = 1/2 (bb spot-checked: m(0.6) ≈ −0.041, m(0.65) ≈ −0.157, m(0.69) ≈ −0.246). There is no prime
       power in I.
     - **The gap.** The memo compares the UNweighted ∫_I x dμ_θ = ∫φ dμ_θ with the WEIGHTED normalised measures e^{−σz}μ_θ/G_θ(σ).
       Insert the weight consistently: 0 ≤ ∫_I x e^{−σx}dμ_θ = 2θ∫φ_σ(z)e^{−σz}dμ_θ(z), with φ_σ(z) = ∫_{(I−z)∩(0,∞)} y e^{−σy}m(dy).
       Then divide by G_θ(σ) and use P_θ → δ_0, which holds because G_θ = G_1^θ. The contradiction follows from φ_σ(0) < 0.
     - The lemma is post-PREREG (disclosed), so it closes nothing by 6″. It says nothing for θ ≥ 1.

### Checked ✓ (bb re-derived the load-bearing steps)

- **Prop 1 (h1) ✓.** A product of compound-Poisson/Bessel-I laws, consistent with bb's Bernstein argument.
- **Lemma L ✓.** The Pringsheim/Landau argument.
- **Lemma R ✓.** The ratio is e^{a/(2ε)} → ∞, against |G(σ+it)| ≤ G(σ).
- **Theorem W ✓.** It is W-2 for EVERY θ > 0: the Γ-part's abscissa is ≤ −2, the pole factor's measure converges on Re s > 1,
  σ_c = 1 is forced, and Lemma R gives a contradiction. The certified C2 points (θ = 3/2 at 28/25; θ = 3 at 59/50) and B1's θ = 2 are
  instances.
- **Theorem C ✓ for P3(H).** On Re s = σ′ < 0, Re ζ′/ζ = −log(|t|/2π) + O(1) by the functional equation, so |G| ≍ |t|^c is unbounded,
  against |G(σ+it)| ≤ G(σ) once σ_c ≤ −2. Equivalently, the strip zeros are non-real essential singularities to the right of every real
  one. C6's growth ratios (0.71, 0.59, 1.01) are consistent.
- **The T-P2 first negatives ✓.**
  - η: a(2) = −4 log 2.
  - (s−1)ζ: the density −eˣ√(2θ/x)J_1(2√(2θx)) < 0 on (0, log 2), since x_1 = j²_{1,1}/16 ∈ (0.9168, 0.9216) > log 2.
  - (1 − 3^{1−s})ζ: a(3) = −4θ log 3.
  - P4 bare: 2θ(β−1)x leading term.
- **Prop B ✓.** P1 ≥ 0 uses only Λ_P ≥ 0, so it is positive on BDR-deletion's RH-false systems. Its Landau point is the pole: blind.
- **Calibration** is honest. EP5 beyond n = 2000, G, and W/ζ_K for P4 were not run, and this is disclosed. The g_3 mis-pick is disclosed.
- **4′ ✓.** (ii) is PROVED unavoidable in class P (Theorems W, C, S); (i) is out of scope.

### Required

- **P-1 (headline scope).** The title ("class P closes at T-P1"), §0 and §7 should say:
  - P1, P2 and P3(H) close (early stop (a), on registered predictions);
  - P4 FAILS T-P1 ((a) not established, (c) fails) but stays OPEN, per the PREREG's own Outcome-B clause, as a non-derived RH-sufficient
    positivity: "is K^{(1/2)}_θ ≥ 0 for some θ ≥ 1?";
  - Lemma S (post-PREREG) shows it is false for small θ.
- **P-2.** The wording on Theorem S, as above.
- **P-3.** Lemma S's weighting, as above.

### Nits

- certify_closed_out.json's first J₁-positivity check returned `false` (inconclusive at that subdivision). certify_closed2 (44 balls)
  returned `true`. Disclose the first.
- The header says "KT-ORTH2 DRAFT". It is in force.
- **CORE_DELTA_PROPOSAL (the user's call).**
  - Item 1 should scope "every K1-fixed removal of the pole" to the registered class P3(H) (H0–H2).
  - Item 2's "not derived from the primes" should read "not derivable factor-wise".
  - Otherwise it matches Theorems W, C and S. It should be proposed only after the fixes above.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO d4aef521 (kept copy 97e3f204) and CORE_DELTA_PROPOSAL bf83f015 (kept copy e931bb8e); PASS

- **P-1 ✓.** The title, §0's closure status and the gate line all say P1, P2 and P3(H) close by early stop (a), while P4 FAILS T-P1 and
  stays OPEN ("is K^{(1/2)}_θ ≥ 0 for some θ ≥ 1?").
- **P-2 ✓.** The wording is "factor-wise (termwise) from λ ≥ 0", and Theorem S now says explicitly what it does NOT show. A grep for "not
  derivable from the primes" returns 0 in both files.
- **P-3 ✓.** Lemma S is rewritten with a consistent e^{−σx} weight: (e^{−σy}ν)∗(e^{−σz}μ_θ), φ_σ bounded, continuous at 0, φ_σ(0) < 0,
  P_θ → δ_0 via G_θ = G_1^θ. bb re-checked the convolution identity.
- **Nits ✓.** The first J₁ check (false at width 0.01) is disclosed as inconclusive; the header says in force; bb's P4 reading is
  recorded.
- **CORE_DELTA_PROPOSAL ✓.** It is scoped to P3(H) and "factor-wise", and the θ ≥ 1 case is OPEN. It remains the user's call.
- **Final: NO CONFIRMED.**
  - Early stop (a) for P1, P2 and P3(H).
  - P4 OPEN: an RH-strength posited positivity, NIP-1 bin (B)-type, an (iii) zero-detector.

AI review by bb, NOT an operator read-back.
