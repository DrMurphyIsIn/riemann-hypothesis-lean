# REVIEW_SQ2_KT: bb's review of SQ-2 PLAN §3 (kill-test items, DRAFT)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq2/PLAN.md **221ed602** (66 lines, read to EOF).
- sq2/RULES.md **eac63f88** (33 lines, read to EOF).

## Verdict: S1 and S2 are SOUND. S3 is the wrong BINDING guard: it cannot falsify anything, and as written it collides with R_K. The guard that can actually kill is a within-family counterfeit that the record already holds: EP5 is the h(K) = 2 case of the cm construction (T1). "R read as R_K" is ACCEPTABLE under item 4 with four conditions (T3). Fit for the user once T1–T3 are in

### T1 (required): add S4, the EP5 counterfeit (CORE closure rule (iv), within-family)

- **PLAN §1 :26** restricts to class number one, because Σ_{α∈O_K∖0} N(α)^{−s} = w·ζ_K needs h(K) = 1. Take K = ℚ(√−5) (h = 2,
  O_K = ℤ[√−5]). Then N(a + b√−5) = a² + 5b², so Σ_{α∈O_K∖0} N(α)^{−s} = Σ r_Q(n) n^{−s} with Q = m² + 5n².
  - This is **exactly the record's EP5** (CITED-RECORD sq1/habiro/PREREG.md :27): Γ_ℂ, a(n) = r_Q(n), with an off-line zero at
    0.9330 + 15.668i (habiro PREREG :71, wall1/C).
- **The construction is DEFINED there.** E with CM by ℤ[√−5] (End E = O_K) is a genuine proper arithmetic variety. It is defined
  over the Hilbert class field and has potentially good reduction everywhere. So K3's "UNDEFINED" is not available. Arithmetic
  Hodge index (S2) applies to E × E and E^k exactly as for h = 1.
- **The consequence.** A construction that uses only End(E) = O_K and degrees applies verbatim to this E. It would then "prove"
  positivity of a Weil form that is NOT positive: a FALSE statement, not merely an open one.
- **The discriminator the record supplies.** For h ≥ 2, ζ_K = (1/w)Σ_{i=1..h} Σ_{α∈Hom(E₁,E_i)} deg(α)^{−s}: a sum over the whole
  CM isogeny class (= the class group). End(E) alone gives the principal-form Epstein zeta.
  - So the h = 2 pair is a perfect within-family control: End(E) only targets EP5 (must FAIL), and the isogeny-class sum
    targets ζ_{ℚ(√−5)} (may pass).
- **Proposed S4.** "Applied to E with CM by ℤ[√−5], the construction must either fail at a named step, or use the sum over the CM
  isogeny class (Hom(E_i, E_j), all i, j), or name the step that uses h(K) = 1. A construction that passes on End(E) alone for
  h = 2 FAILS item 6." Track cal should pre-register this case (PREREG before any run, or a PREREG_AMEND if one already exists).

### T2 (required): S3 is a locator, not a falsifier; reword it

- **Why S3 cannot falsify.** Working verbatim for a GRH-open L(s, ψ) proves an open statement that is believed TRUE. That is not
  a contradiction, so S3 can never fail a construction.
- **The collision with R_K.** R_K ≥ 0 already IS RH(ζ) ∧ GRH(L(s, χ_K)), and GRH for a real Dirichlet L-function is open. So
  "special to ζ_K as against a Hecke L(s, ψ)" cannot mean "avoids proving any open GRH".
  - The meaningful version is "special to the TRIVIAL Hecke character of K", i.e. the poles at 0 and 1, the hyperbolic plane ℍ of
    Z5 Theorem M.
- **Rewording.** "S3 (locator): if the construction applies to L(s, ψ) for a non-trivial Hecke character ψ of K, the memo states
  what it delivers there, and which step, if any, is specific to the trivial character. This is recorded, not gated. S4 is the
  binding guard."
- **The likely answer, already visible (bb, PROVED by hand + COMPUTED).** On E × E, Γ_α·Γ_β = #ker(α − β) = N(α − β). In the Weil
  normalisation e_α = Γ_α/√N(α), with γ = α/β ∈ K^×:
  - **e_α·e_β = |γ| + |γ|⁻¹ − 2 Re(γ/|γ|).**
  - So the dilation law in K^× holds at the geometric level ✓.
  - The trivial-character part |γ| + |γ|⁻¹ is the pole form B (signature (1,1)).
  - The rest is −2× the unitary angle character u_α = α/|α|, which is negative definite of rank 2.
  - Total: rank 4, signature (1,3) = NS(E × E) ✓. bb's code (scratch directory/sq2/bb_graph_gram.py) checks this on 80 labels in ℤ[i]
    and ℤ[√−5]: identity to 5e-15, inertia (1, 76, 3).
  - **Reading:** at the generic fibre, the Hodge-index SIGN (the primitive part ℍ^⊥) lives entirely on the ∞-type angle
    character, which is the character of L(E, s) = L(s, ψ_E). ζ_K's trivial character sits in ℍ, the plane item 4 lets you
    subtract.
- **Why this matters.** S1 bites at the geometric level. Unless the ARITHMETIC (finite + archimedean) part moves the ζ_K-content
  off ℍ, the cm construction's sign is about L(E, s), not ζ_K. The generic-fibre rank is also 4 at every label set, so Lemma W's
  infinite rank must come from the arithmetic part or the λ-tower.
  - This is advisory for cm, ltower and cal; it is not a KT item.

### T3: "R read as R_K" is ACCEPTABLE under KT81 item 4, with four conditions (required wording)

- **(a) The transfer theorem is stated, and it is GLOBAL.**
  - R_K ≥ 0 for all test functions ⟺ RH for ζ_K (Weil), which implies RH, since the zeros of ζ are zeros of ζ_K.
  - Window-wise R_K ≥ 0 does NOT give R_ζ ≥ 0 on that window, because R_K = R_ζ + R_{χ_K} and R_{χ_K} is indefinite on windows.
  - So PLAN §0's "then the limit gives R ≥ 0 on windows" must read R_K, with the global implication stated once.
- **(b) K is fixed once** (one object, KT81 item 4). It is not chosen per level or window.
  - The construction may not use ζ_K = ζ·L(χ_K) to split off or subtract the L(χ_K) part; that would be KT1.
- **(c) K1 is checked against R_K's archimedean factor.** That factor is |d_K|^{s/2}Γ_ℂ(s), with kernel 2 Re ψ(1/2 + ir), not
  Γ_ℝ's Re ψ(1/4 + ir/2). The Néron/cubical metric must PRODUCE that kernel, by a theorem, not by insertion.
- **(d) The test-function class is named.**
  - Labels in K^× make the limit a form on idele-class test functions. Its positivity is GRH for all Hecke characters of K of the
    relevant ∞-types (the angle characters u^k appear, per T2).
  - R_K is its restriction to angle-invariant (norm-only) test functions. That is a subspace restriction, so positivity transfers
    from the full form down to R_K, not up.
  - The memo must say which form it converges to.

### S1 ✓ and S2 ✓ (with two precisions for S2)

- **S1** is the right ζ-content clause, and T2 shows it is the live risk.
- **S2 precision 1.** On E^k (relative dimension k ≥ 2) the arithmetic intersection of two divisors needs a polarisation:
  D̂₁·D̂₂·Ĥ^{k−1} (Moriwaki 1996; Yuan–Zhang).
  - That Ĥ must itself be fixed by the geometry (K1), e.g. the symmetric cubical / Néron–Tate-normalised polarisation, and
    "primitive" is taken with respect to it.
  - The cited theorem's hypotheses (integrability or nefness of Ĥ; numerical triviality, or D·H^{k−1} = 0, on the generic fibre)
    must be checked at source.
- **S2 precision 2.** "Genuine at every level" includes a regular proper model. CM E has potentially good reduction, so base
  change to a field with everywhere good reduction is needed, fixed once.

### Process note

- The tracks are running before §3 is in force. That is fine under PLAN :4, but S4 changes what cal must pre-register: tell cal
  now.
- Any track whose PREREG predates the in-force KT must disclose this in a PREREG_AMEND, as habiro did.

## Required edits

1. **T1:** add S4 (the EP5 counterfeit via h(K) = 2, E with CM by ℤ[√−5]) as the binding calibration clause; cal pre-registers it.
2. **T2:** reword S3 as a locator, "special to the trivial character" (poles / ℍ), not gated.
3. **T3:** item-4 reading of R_K with (a) the global transfer theorem, (b) K fixed and no splitting of ζ_K, (c) K1 against Γ_ℂ's
   kernel, and (d) the test-function class named. In PLAN §0, "R ≥ 0 on windows" becomes R_K.
4. **S2:** polarisation Ĥ fixed by the geometry; hypotheses checked at source; good-reduction model fixed once.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): PLAN v2 54176c14 (diffed against PLAN_pre_v2.md = 221ed602)

- **T2 ✓ (S3).** S3 is now a locator: "special to the trivial character (poles, ℍ)", and it names where the trivial character's
  Weil form sits.
- **T3 ✓.** The transfer is GLOBAL; K is fixed with no splitting of ζ_K; K1 is checked against Γ_ℂ's kernel 2 Re ψ(1/2 + ir); the
  memo names which form the construction converges to.
- **S2 precision ✓.**
- **T1: one REQUIRED fix (S4 as written would kill a correct construction).**
  - S4 says "A construction must FAIL on K = ℚ(√−5) at a named step". That is unconditional, and it is wrong.
  - With the sum over the CM isogeny class, the h = 2 construction targets ζ_{ℚ(√−5)}, which is believed RH-true, and it may
    PASS. Only the End(E) / principal-form version targets EP5 and must fail.
  - Replace it with: "Applied to K = ℚ(√−5), the construction must FAIL at a named step on the EP5 target (End(E) / principal
    form only). With the sum over the whole CM isogeny class it targets ζ_{ℚ(√−5)} and may pass. A PASS on End(E) alone, or a
    failure to say which of the two the construction computes, FAILS item 6."
  - The tracks were sent the current S4. The corrected sentence must reach them before they pre-register their ℚ(√−5) treatment.
- **Residual (required, one line).** PLAN §0 :14 still reads "(then the limit gives R ≥ 0 on windows)". Make it "R_K ≥ 0 on
  windows; RH by the global transfer (§3 T3)".
- **Verdict:** PASS once the S4 sentence and §0 :14 are fixed.

## Delta 2 (2026-11-05): PLAN v2.1 09e68d48 (diffed against PLAN_pre_v2_1.md = 54176c14); PASS, FIT for the user

- **S4 ✓.** It is now conditional, in bb's wording: FAIL at a named step on the EP5 target (End(E) / principal form only); MAY pass
  with the CM isogeny-class sum (ζ_{ℚ(√−5)}). A pass on End(E) alone, or not naming the target, FAILS item 6.
- **§0 :14 ✓.** It now reads "R_K ≥ 0 on windows; RH by the global transfer, §3 T3".
- **Pre-registration order ✓.** The four track directories (cal, cm, lam, ltower) contain no PREREG yet, so the corrected S4
  precedes every pre-registration.
- No other lines changed.
