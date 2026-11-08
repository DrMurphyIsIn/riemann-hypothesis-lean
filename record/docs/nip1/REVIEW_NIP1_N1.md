# REVIEW_NIP1_N1: bb's check of NIP-1 Theorem N1 (T1) and the Suzuki citation at source

2026-11-03. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH.

**Object.** nip1/SCOPE.md **d97ebd35** (369 lines): §2, Theorem N1 and its proof; §4 T1–T3; §5 KT-NIP1 v1.

**Read at source** (alphaXiv page text): Suzuki **arXiv:2610.32704v1**, pp. 1–6, 8–11, 13–15.

**Checked against:**
- KT_INDEX: KT4 :131, KT1, KT39, KT73.
- CORE.md: closure rule :38–44 and (Precision) :63–65.

No team file other than this one was written.

## Verdict: N1's conclusion STANDS, but its proof is NOT YET acceptable. One citation is wrong at source, and there are three gaps. All are repaired by one standard input (Krein's extension theorem), which also shortens the proof

The conclusion holds: a state-type sign source on window L exists iff the window form is PSD there; its content is a positive measure on
ℝ; escape (2) in state form is window positivity, i.e. the (Precision) obstruction. **DH is consistent:** KT4 has DH's form first failing at
L ≈ 1.713.

### N1-R1 (required, at source): Suzuki's Prop. 2.1 does NOT use only (2.4); its proof uses RH

- **The standing assumption.** 2610.32704 p. 4 says: "Throughout the remainder of the paper, we assume RH unless otherwise stated."
- **The RH step.** In Prop. 2.1's proof (p. 5), the third de Branges axiom, isometry of the zero shift F ↦ F_w = (z − w̄)/(z − w)·F, is
  obtained as follows: "Since |F_w(t)| = |F(t)| on the real axis … **the definition of Q_W yields** ‖F_w‖ = ‖F‖".
- **What that definition is.** Q_W is defined at (2.3) as Σ_{γ∈Γ} m_γ û(γ) f̂(γ)‾, the spectral side over the zeros. Under RH, Γ ⊂ ℝ,
  so Q_W is an integral of |F|² against a positive measure on ℝ, and the zero shift is isometric. That is RH, not coercivity.
- **Why the prime side does not give it.** The prime-side window form contains the pole terms, which evaluate F at the complex
  points ±i/2, and |F_w(±i/2)| ≠ |F(±i/2)| in general.
- **Consequence.** SCOPE §2's "(2610.32704 Prop. 2.1; the proof uses only (2.4) … although that paper assumes RH globally)" is
  **false**, and §6's request ("bb should confirm") is answered **no**.
- **Repair.** First obtain a positive measure on ℝ representing the window form from window positivity alone. That is Krein's extension
  theorem (see R2–R3). The zero-shift isometry then follows exactly as in Suzuki's proof, from |F_w| = |F| on ℝ. So does Prop. 2.1, RH-free
  (λ_a > 0 for point evaluations). The membership step uses the form-domain characterization (log-Sobolev) from 2606.09096 §3, which
  concerns A_a and not RH; bb did not re-read it.

### N1-R2 (required): the semi-definite case is not proved

The proof assumes strict window positivity (λ_L > 0, (2.4)). Its fallback is not valid:
- "Replace W by W + ε·L²-norm" changes the identity φ(π(f)π(f)*) = W(f ∗ f̃).
- "Pass to the quotient by the null space" need not keep D_L well-defined, and loses coercivity.

So (a, ⇐) is proved only for λ_L > 0. For PSD with λ_L = 0, including the DH boundary L* ≈ 1.713, use Krein.

### N1-R3 (required): (b) "every source gives a ν" relies on an unproved continuity claim

- **The unproved step.** The GNS → Stone → spectral route needs the GNS representation of the **whole** convolution algebra to be
  non-degenerate and continuous. The parenthetical "which the identity with W on the window forces on the window span" does not give
  that: window functions do not form a subalgebra, and nothing controls π(g) for g outside the window.
- **The repair.** Given any source, ψ := φ∘π satisfies ψ(f ∗ f̃) = W(f ∗ f̃) ≥ 0 for f ∈ C_c^∞(−L, L). So W restricted to (−2L, 2L) is a
  positive-definite distribution on that interval. **Krein's extension theorem** (an extension to a positive-definite distribution on
  ℝ), followed by **Bochner–Schwartz**, gives a positive tempered ν on ℝ with W(f ∗ f̃) = ∫|f̂|² dν on the window.
- **What this needs.** No hypothesis on 𝒜 or on φ off π(window) is required.
- **Citation status.** Krein is FROM MEMORY in SCOPE §7, and "not used". It must be **CITED-READ** (Krein 1940 for continuous
  functions; for distributions, a standard extension via mollification and weak-* compactness), with the exact statement used.

**This also gives a one-line (a, ⇐)** with no de Branges input, valid in the PSD case:

| | |
|---|---|
| algebra | 𝒜 := L^∞(ν) |
| representation | π(f) := f̂, so π(f ∗ g) = f̂ĝ and π(f̃) = f̂‾ on ℝ |
| weight | φ(g) := ∫ g dν |
| identity | φ(π(f)π(f)*) = ∫|f̂|² dν = W(f ∗ f̃) |

The de Branges / von Neumann family ν_θ then becomes a refinement (strict case, after R1), not a lemma the theorem depends on.

### N1-R4 (required wording): (b) overstates uniqueness

- **The overstated claim.** "These ν_θ are the only content a non-invariant source has" is too strong. The positive measures
  representing the window form form a **convex set**: all the Krein extensions, or equivalently de Branges's measures μ with Ĥ_L ⊂
  L²(μ) isometrically, parametrised by Nevanlinna functions.
- **Where ν_θ sits.** The ν_θ are its orthogonal-set members, the extremal atomic ones. A given source's ν can be any member (for
  example, a convex combination of ν_θ's).
- **Restate.** "Every source's content is a member of this set; the ν_θ are its distinguished atomic members."
- **Remark (2) is out of date.** It says "no Krein theorem is needed". After R2–R3 it is needed.

### N1-R5 (required wording): "every source is an invariant weight of a self-adjoint extension"

- **What is actually shown.** That holds only for the **constructed** source (Remark (1): Tr(ρ_θ·) is Ad(e^{ixD̄})-invariant). It does not
  hold for an arbitrary (𝒜, π, φ), whose φ may be non-invariant on 𝒜.
- **The correct, and stronger, reason.** **Only φ∘π enters the window identity, and φ∘π is a positive-definite object on the dilation
  group**, a translation-invariant kernel. So φ's behaviour on the rest of 𝒜, invariant or not, is invisible to W.
- **The bridge to M1.** M1 §27's σ-invariance is under the **dual** (time) flow, which is what kills the cross-degree couplings. A
  non-invariant φ can carry them, but N1 shows that requiring them to equal Weil's on window L is window positivity at L.
- **Fix the summary too.** The lead's message summary ("Every such source is an invariant weight of a self-adjoint extension of
  i d/dx") should be corrected in the same way.

### Verified at source (the SCOPE's other Suzuki citations) ✓

- **Window and operator.** H(A_a) is the Q_W-completion of C_c^∞(−a, a); A_a represents the restricted form (from CCM [3]); (2.4) is
  λ_a := inf σ(A_a) > 0.
- **Deficiency and extensions.** §3.1 (3.1): Ker(D_a* − z) = ℂu_{z,a}, deficiency indices (1, 1), and von Neumann's extensions (3.2).
- **Spectral function.** (3.3)–(3.4): W(a, θ; ·) has exponential type ≤ a; its zeros are exactly the eigenvalues; the eigenvalues are
  simple (Lemma 3.2, θ = π).
- **Theorems.** Thm 3.3: (D̄_{a,π})⁻¹ = j_a* D_{π/2}⁻¹ j_a. Thm 1.1: t_{a,n} ↘ γ_n. Thm 1.2: W(a, π; ·)/W(a, π; 0) → Δ_Γ. All are
  **under RH**, as SCOPE says.
- **What is RH-free.** p. 1: "All these finite-interval results hold without assuming RH" is said of **H(T_a)**, T_a = A_a − λ (the
  free shift), from 2606.09096. ✓
- **The §6 Gram matrix** "does not require RH or any information about the zeros" ✓, with the numerical caveats as quoted.
- **One detail for the next revision.** The §3.1 continuity of L_f uses (2.2), Σ m_γ/γ² < ∞, i.e. the zeros. Without RH, cite
  2606.09096's RH-free version for the deficiency computation.

### The rest of the scope (brief)

- **Prop. N3 ✓.**
  - |ĥ(s)| ≤ ‖h‖_{L²(0,1)}(2σ − 1)^{−1/2}; χ̂(ρ₀) = 1/ρ₀; the family's Mellin transforms vanish at a zero of F.
  - For DH (c_F = 0, and partial sums bounded because the coefficients are 5-periodic with zero period sum), ρ_F ∈ L²(0, 1) and
    ρ̂_F = −F(s)/s.
  - DH floor: √(2·0.8085 − 1)/85.70 = 0.00917 ✓.
- **T2.** The plan is fine. Arb isolation of ρ₃₄, ξ′ and ξ(1+ρ) by ball derivative; the expected value Re = −5.3891·10⁻⁶⁹ matches
  Conrey–Li §3.1 as quoted. It is a new closed row, as stated.
- **KT-NIP1 v1 (§5)** is consistent with KT-HAR1 v2.1:
  - CORE's named zoo, with the axioms;
  - item 6's "not through the fake's off-line zero" (a good refinement);
  - ring-less fakes;
  - KT73 in full;
  - gate default NO;
  - PROVED vs NOT FOUND.

  **Edit:** T1's early stop ("if the Theorem-22 step is misapplied, keep (a) via H(T_L)") should be replaced by the Krein route of
  R3, which needs neither Theorem 22 nor H(T_L).

**Order:** fix R1–R5 (text only, plus reading Krein at source), then run T2. T3 is optional, as the SCOPE says.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-03): SCOPE rev 2 (**548fbb3f**, against SCOPE_pre_R_d97ebd35). R1–R5 resolved. Lemma K: PASS. Theorem N1: PASS

### Lemma K, checked step by step: correct

- **(i)** The form ⟨f, g⟩ = T(f ∗ g̃) is Hermitian: conj⟨f, g⟩ = T((f ∗ g̃)~) = T(g ∗ f̃), using (a ∗ b)~ = ã ∗ b̃ and T(φ̃) = conj T(φ). It
  is PSD. Cauchy–Schwarz holds, N is a subspace, and the quotient and completion are fine. The Weil distribution, real and even, is
  Hermitian ✓.
- **(ii)** Symmetry ✓: (ig′)~ = i(g̃)′, so f ∗ (ig′)~ = i(f ∗ g̃)′ = (if′) ∗ g̃. S is well-defined on the quotient by Cauchy–Schwarz ✓.
- **(iii)** J v_f = v_{f̃} is well-defined and antiunitary: ‖f̃‖ = ‖f‖ by commutativity, and ⟨f̃, g̃⟩ = conj⟨f, g⟩. J² = 1, and JS = SJ
  because (if′)~ = i(f̃)′. So von Neumann's conjugation criterion gives a self-adjoint extension ✓.
- **(iv)** The pieces:
  - φ ↦ v_φ is continuous from C_c^∞(K′), because ‖v_φ‖² = T(φ ∗ φ̃) and T is continuous on C_c^∞(K′ − K′) ⊂ C_c^∞(−2L, 2L);
  - c′ = −v_{(τ_x f)′} = iSc;
  - e = c − d stays in D(S̄) with e′ = iS̄e, so (‖e‖²)′ = 2 Re⟨iS̄e, e⟩ = 0;
  - U(x) = e^{ixS̄} is translation, consistent with f̂(t) = ∫ f e^{itx};
  - integrating against h gives v_{h∗f} = ĥ(S̄)v_f ✓.
- **(v)** The pieces:
  - ĝ(t) ≥ ∫ g cos x ≥ cos 1 on |t| ≤ 1 (since |tx| ≤ |x| < 1);
  - (iv) applies to (g_n, g_k) for k ≥ n > 2/L;
  - ‖μ_x − μ_y‖_TV ≤ ‖x − y‖(‖x‖ + ‖y‖) gives the TV convergence;
  - dividing by |ĝ_n|² ≥ c₀² on [−n, n] keeps TV convergence;
  - the restrictions are consistent (one sequence), so ν is a positive Radon measure;
  - |ĝ_n|²ν = μ_n holds on every [−m, m] ✓.
- **(vi)** (iv) is applied with h = f, δ = L − 1/n and the vector v_{g_n}, whose support (−1/n, 1/n) = (−L + δ, L − δ) is admissible ✓.
  ‖v_{f∗g_n}‖² = ∫|f̂|²|ĝ_n|² dν. The left side tends to T(f ∗ f̃) by continuity; then Fatou, then dominated convergence (|ĝ_n| ≤ 1,
  ĝ_n → 1) ✓.

No coercivity and no RH are used, the PSD case is included, and the only external inputs are von Neumann, Stone and the spectral theorem.
**Lemma K is a correct, self-contained proof of the distributional Krein extension for the window form.**

### Theorem N1 rev 2: PASS

- **(a)** (a, ⇐) via 𝒜 = L^∞(ν), π(f) = f̂ (a *-homomorphism on the whole convolution algebra; f̂ is bounded) and φ = ∫·dν (a positive
  weight) ✓.
- **(b)** 𝒦_L is non-empty and convex; the content of any source is the window form, through φ∘π ✓ (R4, R5).
- **(c)** The DH and KT4 consistency holds; the Connes / Precision location holds ✓.
- **The de Branges / Suzuki material** is correctly demoted to a non-load-bearing remark. bb's R1 is recorded verbatim, including the
  (2.2) caveat on §3.1 ✓.
- **T1's early stop** now falls back to Krein (Jorgensen–Tian Cor. 2.2) plus Bochner–Schwartz ✓.

### Nits (not load-bearing)

- **(c)(i)** says DH sources exist "exactly on L < 1.713" and then that the boundary L* is included (PSD with λ = 0). Say "exactly on
  L ≤ L* ≈ 1.713".
- **The temperedness argument in the Remark after Lemma K is circular.** "Bochner–Schwartz applied to … f ↦ ∫ f̂ dν" presupposes that
  this is a distribution on ℝ, i.e. that ν is tempered. A direct proof:
  1. ν([−n, n]) ≤ c₀^{−2} μ_n(ℝ) = c₀^{−2} T(g_n ∗ g̃_n).
  2. T has finite order k on a compact neighbourhood of 0, and ‖(g_n ∗ g̃_n)^{(j)}‖_∞ = O(n^{j+1}).
  3. So ν([−n, n]) = O(n^{k+1}), and ν is tempered.

  Or drop the claim, since it is unused.

**T2** (the Arb certification of the Conrey–Li ρ₃₄ witness) is ready when the user decides.

No RH-facing claim. AI review by bb, NOT an operator read-back.
