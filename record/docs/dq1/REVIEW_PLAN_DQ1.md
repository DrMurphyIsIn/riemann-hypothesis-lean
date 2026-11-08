# bb: review of DQ-1 PLAN v1 (heat-flowed Dyson quasicrystals)

*AI review by bb, NOT an operator read-back.* 2026-10-31. Input: dq1/PLAN.md, md5 a6cb431c9305bb9dec72c970518ddf2a
(123 lines). Read-only; nothing was run except one-line arithmetic. conjecture1_proved = False.

## Verdict: do NOT run H0 as an RH falsifier

DQ-1's RH question, whether Λ(f_N) is ζ-specific, is **answered NO before any computation**. An elementary Kronecker–Hurwitz
lemma (§1) makes Λ(f_N) invariant under all prime twists. LY-1's proved twist-invariance verdict (LY-1 Gate 0 item 3; KT40) then
applies verbatim.

Recommended:
- a **Gate 0 (desk) that closes the RH question NO** now, recording the lemma and the closed-form control (§4) as the outputs;
- **H2 (Lean, point-mass de Bruijn) only as standalone infrastructure**, if the user wants it, labelled "not RH progress";
- H1(a) is a known theorem (§2.3), not a new one.

## 1. The decisive lemma (PROVED here, elementary; please re-check)

**Setup.** Let f(z) = Σ_{n∈S} a_n cos(z log n), with S ⊂ [1, N] finite, a_n real, and a_{max S} ≠ 0. Let P be the set of primes
dividing elements of S, and v(n) ∈ ℤ^P the exponent vector. For θ ∈ T^P, put f^θ(z) = Σ a_n cos(z log n + ⟨θ, v(n)⟩). Let f_t and
f^θ_t carry the heat weights e^{t log² n}.

**Lemma.** For every t, f_t has only real zeros ⇔ f^θ_t has only real zeros for every θ ∈ T^P. Hence Λ(f^θ) = Λ(f) for all θ.

**Proof.**
- The log p (p ∈ P) are ℚ-independent. So by Kronecker there are x_k ∈ ℝ with x_k log p → θ_p (mod 2π) for every p ∈ P.
- Then f_t(z + x_k) → f^θ_t(z) locally uniformly, term by term, since x_k log n = ⟨x_k log p, v(n)⟩.
- Each real translate f_t(· + x_k) has only real zeros, and f^θ_t ≢ 0 because the top coefficient is nonzero.
- So by Hurwitz, f^θ_t has only real zeros.
- The converse uses θ = 0. Applying the same to f^θ, whose translates reach every f^{θ+θ'}, gives equality of Λ on the whole torus
  orbit. ∎

**Consequences:**
- **Λ(f_N^ζ) = Λ of every completely multiplicative unimodular twist of ζ's model,** with frequencies unchanged and phases
  ⟨θ, v(n)⟩. This includes the Liouville twist (θ_p = π) and random twists, i.e. Dirichlet series with **no functional equation and
  no RH**. So Λ(f_N) cannot carry RH information. This is exactly LY-1 item 3 (twist invariance, PROVED there for torus-wide HB),
  now for real-rootedness.
- **The heat weights** e^{t log² n} = exp(t(Σ_p v_p log p)²) are LY-1's rank-one Curie–Weiss coupling J_pq ∝ t log p log q along
  the Kronecker direction (LY-1 B/torus.md §6, PROVED). So "heat = Curie–Weiss" applies to DQ-1 unchanged.
- **The twist control L(s, χ₅) is not independent.** χ₅ restricted to n coprime to 5 is a twist with θ_p ∈ {0, π}, so its model's Λ
  equals that of ζ's model with the 5-divisible terms deleted. It will "behave as ζ does" by construction.
- **"Real-rooted on the Kronecker line" is a torus-wide property** (models (c) and (d)), which LY-1 and QC-1 already studied.

## 2. Answers to the lead's four questions

### (a) Is the object unstudied?

**The number Λ(f_N) is new on the record. Its RH-relevant content is already covered.**
- **LY-1 Gate 0 items 3–4** (twist invariance; heat = Curie–Weiss) apply verbatim by §1. LY-1's "connection" paragraph already
  names Kurasov–Sarnak as "intrinsically translation-invariant on the torus, so it cannot supply" ζ-specificity.
- **LY-1's heat study** (B/torus.md §6) was on Polymath15's effective H_t ≈ (A+B)/8, which *includes* the archimedean factor. Its
  one surviving finding is that "ζ's specialness is a property of the line, not of the torus": it lives in the archimedean phase.
  DQ-1's models (a) Σ n^{−1/2} cos(z log n), (b) Λ(n)-weighted, and (c)/(d) the exponential-polynomial parts **drop the
  archimedean factor**, so they are structurally ζ-blind.
- **QC-1 Gate 0 item 6** already CERTIFIED whole-line real-rootedness behaviour of truncation models (T1–T5) at t = 0. It found
  that the Riemann–Siegel-phase models, the only ζ-like ones, are not exponential polynomials. WALL-6 Gate 0 already read KS/OU
  (CITED-READ) for F0.
- **Not covered:** the exact real-rootedness threshold as a number. It is a legitimate computed object, but not an RH route.

### (b) Is KT-DQ1 sufficient and non-circular?

Item 7 (no collapse) is good, and the KT is otherwise non-circular. But it is **not sufficient**:
- **KT40 is not cited.** It is the existing twist test ("If invariant, it is ζ-blind (LY-1 Gate 0 item 3)"). Item 5 lets a
  mechanism "explain why twist-invariance does not kill it". By §1 no explanation can rescue a Λ(f_N)-based ζ-specificity claim,
  since the twisted family contains FE-less, RH-less series. **Make item 5 a hard gate:** a claim must fail on a named FE-less
  multiplicative twist (Liouville, or a random ψ), or it is ζ-blind.
- **Add an approximation requirement (to item 0).** The models must approximate Ξ_t in a sense relevant to Λ(ζ).
  - Dirichlet partial sums do not approximate ξ on the line (the series diverges for Re s ≤ 1).
  - With heat, f_{N,t} has coefficients n^{−1/2} e^{t log² n}, which grow super-polynomially, so **no N → ∞ limit exists for
    t > 0**, under any fixed normalisation that keeps more than the top terms. So H1(b) "does any normalisation converge" is
    ill-posed as stated.
  - Ξ_t's heat flow acts on the kernel Φ, not on Dirichlet coefficients.
- **Item 2's twist control is automatic** (§1). Replace or augment it with a non-twist control that has an Euler product and an FE,
  e.g. a degree-2 L-function such as L(s, Δ) normalised. Keep χ₅ only as a code check.
- **Item 3 (F0).** Note that the "heat-reweighted growth class" question is moot without a limit (see above).

### (c) Does the stop rule fire early enough?

**No.** As written it fires only after the H0 table, H1(b) and H2, or at a candidate. Its falsifier clause ("controls
indistinguishable from ζ at every N") cannot be evaluated on finite data, and for the twist control it holds by theorem.

**Add a Gate 0 before H0:** the §1 lemma, plus the no-limit remark. It fires now. DQ-1's RH question then closes NO with no compute,
and the 8-worker H0 does not run.

### (d) H0's models and controls

- **Closed-form control: exact threshold.** f = cos z + a cos 2z (a ≠ 0). With w = cos z: 2a w² + w − a = 0, so
  w± = (−1 ± √(1+8a²))/(4a). cos z = w has only real solutions iff w ∈ [−1, 1].
  - For a > 0, w+ ∈ (0, 1] always, and w− ≥ −1 ⇔ a ≥ 1. By z ↦ z + π, the same holds for a < 0 with |a|.
  - So f is real-rooted ⇔ |a| ≥ 1.
  - Heat: f_t = e^{t}(cos z + a e^{3t} cos 2z), so **Λ(cos z + a cos 2z) = max(0, (1/3) log(1/|a|))**.
  - At the threshold, cos z + cos 2z = 2 cos(3z/2) cos(z/2), with a double zero at z = π.
  - This is a good first control, but it is commensurable (a 1-dim torus that closes up), so it does **not** test the hard part.
- **Method flaw: box certification cannot certify real-rootedness.**
  - f_{N,t} is almost periodic in x, and its zeros cover all of ℝ. By §1, global real-rootedness is a torus-wide property: real
    zeros for every θ ∈ T^{π(N)}.
  - A certified real-rooted *box* is therefore not an upper-bracket certificate. Non-real zeros can appear at large |x|, where the
    phases align badly.
  - H0 can certify **lower** bounds on Λ (a found non-real zero). Certified **upper** bounds need either a torus-wide argument
    (dimension π(N), infeasible beyond tiny N), or a crude global bound: zeros lie in |Im z| ≤ D_N, and then Λ ≤ D_N²/2 via H2's
    point-mass strip contraction.
  - W1's cert_all.py certifies boxes. It does not transfer as an upper certificate here.
- **Add an incommensurable two-frequency control,** e.g. cos(√2 z) + a cos z. Its 1-dim relative-phase torus is dense, so its Λ is
  sup over φ of Λ(cos(√2 z) + a cos(z + φ)). It exposes the box-versus-global issue on a computable case.
- **DH/EP5/G remain the only informative controls.** But any ζ-vs-DH difference is equally a difference between DH and an FE-less
  twist of ζ. It would measure multiplicativity (QC-1 item 4: "the product step exists and is RH-blind"), not RH.
- **Montgomery's off-line zeros** belong to D_N(s) = Σ n^{−s}, not to the even model f_N = (D_N(½+iz) + D_N(½−iz))/2. Any growth of
  Λ(f_N) will be driven by the torus worst phase (e.g. the Liouville twist), not by Montgomery's zeros as such. Not important once
  Gate 0 closes.

## 3. Other corrections

1. **"Real-rooted exponential polynomials are exactly the positive FQs" (PLAN §0) is too strong as written.** The
   Olevskii–Ulanovskii characterisation is for FQs with positive *integer* masses (zero sets with multiplicity), under their precise
   FQ definition. Kurasov–Sarnak give the construction from stable polynomials. State the theorem as read at source (KT38 requires
   naming the hypothesis). bb is citing from memory here; read at source.
2. **H1(a)'s spectrum is mis-stated.** The Fourier side of the zero measure of a real-rooted exponential polynomial is supported in
   the additive group generated by the frequency gaps (λ_top − λ_k), i.e. all integer combinations, not only "the frequency
   differences". Its weights come from expanding log(1 + Σ r_k e^{i(λ_k − λ_top)z}), with r_k = (a_k/a_top) e^{t(λ_k² − λ_top²)}:
   they are polynomial in the r_k, not "reweighted by e^{t(λ_j² + λ_k²)}".
3. **H1(a) itself, "real-rooted ⇒ positive FQ", is the known KS/OU direction.** It is not a new small theorem. Output 2's novelty
   reduces to the explicit heat dependence of the r_k, which is a computation.
4. **H2's route can be simpler than Rouché.**
   - The zeros of an even exponential polynomial with a nonzero top coefficient lie in a horizontal strip |Im z| ≤ D: the top term
     dominates for large |Im z|.
   - de Bruijn's strip contraction for point-mass kernels then gives Λ ≤ D²/2.
   - The Lean work is extending the DecayKernel / Hadamard (order < 2) layer to finite point masses, which have order 1.
   - It is reusable, modest and independent of H0/H1. Run it only if the user wants the infrastructure.

## 4. Recommended record (if the user agrees)

**DQ-1 Gate 0: CLOSED NO on RH-relevance before compute.**
- **Reason:** §1, with KT40 and LY-1 items 3–4. Heat-flowed finite exponential-polynomial models of ζ have a twist-invariant Λ.
  They lack the archimedean phase, the only place LY-1 found ζ-specificity, and they have no N → ∞ limit for t > 0.
- **Outputs recorded:** the lemma; the closed-form threshold Λ(cos z + a cos 2z) = max(0, (1/3) log(1/|a|)); the corrected
  statements in §3.
- **Optional standalone (the user's call):** H2 Lean point-mass de Bruijn, labelled not RH progress.
- **Proposed KT addition** for future quasicrystal/Lee–Yang proposals: "Kronecker–Hurwitz: any real-rootedness / Lee–Yang
  property of an exponential polynomial with prime-generated frequencies holds on the line iff it holds torus-wide. KT40 then applies
  directly."
