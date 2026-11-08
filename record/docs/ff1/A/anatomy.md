# FF-1 track A: anatomy of the Bombieri–Stepanov proof, and where positivity enters (rev 2)

Date 2026-10-17. Round FF-1 (brief: ff1/PLAN.md; kill test in force = KT-FF1 v2, PLAN Addendum 5). Track A agent.
Rev 2 applies bb's review [auditor's tree]/review_ff1/REVIEW_A.md (md5 df1da8b4; AI review, not an operator read-back):
binding items A1–A7 and the wording items P5–P11, S12, S14, C7–C9, C12. Pre-edit copy of rev 1 (md5 b7e1a84e):
out/anatomy_pre_rev2.md. New computations for rev 2: out/bs_rev2_checks.py → out/results_rev2.json.
conjecture1_proved = False. Nothing here is progress on RH; this memo is the curve-side reference that KT-FF1 item 1
tests transcriptions against. Scripts and outputs: ff1/A/out/ (bs_harness.py, bs_extra.py, carlitz_model.py,
bs_rev2_checks.py, results_*.json).

Labels: PROVED (argument written out here or in the READ source), COMPUTED (exact finite-field arithmetic in out/),
CITED-READ (I read the source this session), CITED-ABS (cited, not read this session), FROM MEMORY.

Source of record: E. Bombieri, "Counting points on curves over finite fields (d'après S. A. Stepanov)", Sém. Bourbaki
1972/73, exp. 430, pp. 234–241 — CITED-READ in full (numdam PDF; content pp. 234–240, references p. 241). Every quotation
attributed to Bombieri below is from it, with page number; other quoted phrases are the brief's or this memo's own terms.
Stepanov (Izv. 1969), Schmidt's book, Iwaniec–Kowalski ch. 11: CITED-ABS. math-inc/RiemannHypothesisCurves: README READ via
fetch (hyperelliptic y² = f(x), deg f = m > 2, q > 6m, bound 5m√q, following Iwaniec–Kowalski ch. 11; no licence); cite
only, nothing copied.

Conventions. Bombieri works over k̄ (C/k̄ with a Frobenius morphism φ of order q, p. 235); this memo takes the spaces
R_m = L(mP₀) over F_q, which is what the computations use. The dimensions agree (the spaces are defined over F_q), and
every step below is insensitive to the choice. Bombieri's equation (2) is printed as ω_i ω_{2g−i} = q (p. 234); this memo
writes the pairing of the 2g eigenvalues as ω_i ω_{2g+1−i} = q, i.e. corrects the index.

## 0. One-paragraph answer

Bombieri's version of the proof (the one transcribed; it "does not use derivations and is extremely simple", p. 235)
uses ONE positivity principle — **L(E) = 0 when deg E < 0**, i.e. "a principal divisor has degree 0" together with
"an effective divisor has degree ≥ 0"; in the brief's classification type (b), "effective ⇒ deg ≥ 0" — at **THREE
places**: (1) S4, the independence lemma, through L(−x₀) = 0 (p. 238: "σ_ρ has no poles and at least one zero, hence
σ_ρ ≡ 0"); (2) S6, the dimension count, through the target upper bound dim R_{ℓp^μ+m} ≤ ℓp^μ + m + 1 − g (which is
L(K − D) = 0 for deg(K − D) < 0 inside the exact Riemann–Roch) and through the product formula (6), which inherits use (1);
(3) S8, the final count "# zeros of f = # poles of f" (p. 235). **S8 is the irremovable one**: (1) and (2) can be
rearranged (see §4) but every rearrangement still invokes the same principle, and S8 cannot be. Only Riemann's lower
bounds (ii) on R_ℓ and R_m are positivity-free. There is no quadratic-form positivity anywhere: BS needs neither
Riemann–Roch on C × C nor the Hodge index theorem; its sign is Lemma Z on the graph Γ_φ ≅ C. It does use quadratic growth:
V = R_ℓ^{(p^μ)} ⊗ R_m is a space of sections of a box product on C × C, restricted to Γ_φ (A6, §5). The genus enters through
Riemann's inequality dim L(D) ≥ deg D + 1 − g in S6, through its equality case (deg D > 2g − 2) in the target space, and
through the hypothesis q > (g+1)⁴ in S9. BS directly gives only the UPPER bound N < q + (2g+1)√q + 1; the lower bound
comes from the covering trick with a cover-dependent constant (KT-FF1 v2 item 1 also accepts "a substitute that excludes a
real eigenvalue with α² > q", and §2 Remark R1 says why that suffices); equality |ω| = √q needs the amplification over
F_{q^r} plus the functional equation.

## 1. The theorem as Bombieri states it (CITED-READ)

p. 236: "THEOREM 1.— Assume q = p^α, where α is even. Then if q > (g+1)⁴ we have (5) ν₁ < q + (2g+1)q^{1/2} + 1."
Here C/k, k = F_q, is a projective non-singular curve of genus g, ν_r(C) = #C(F_{q^r}). Notation below: r := p^{α/2} = √q
(Bombieri writes p^μ with μ = α/2), P₀ := x₀ a k-rational point ("we may assume that φ has a fixed point x₀, otherwise
there is nothing to prove", p. 236), R_m := L(mP₀) = {f : (f) ≥ −m x₀}.

## 2. Dependency graph

### Inputs (axioms and standard theorems)

- **[A1] Setting.** C/F_q smooth projective geometrically irreducible, genus g, q = r², P₀ ∈ C(F_q). (If C(F_q) = ∅ the
  upper bound is trivial.)
- **[A2] Riemann's inequality.** dim L(D) ≥ deg D + 1 − g. Bombieri (ii), p. 236. CITED-READ as used; the theorem itself is
  standard (Stichtenoth, Thm 1.5.15/1.5.17 — CITED-ABS). Positivity-free.
- **[A3] Exact Riemann–Roch.** dim L(D) = deg D + 1 − g for deg D > 2g − 2 (Bombieri (ii), "with equality if m > 2g−2").
  The upper-bound half is L(K − D) = 0 for deg(K − D) < 0, an instance of [A5]. Used in S6.
- **[A3'] Trivial upper bound.** dim R_m ≤ m + 1 (Bombieri (i), p. 236). Also an instance of [A5]: a function in L(mP₀)
  whose first m + 1 Laurent coefficients at a second point vanish lies in L(mP₀ − (m+1)Q) = 0. Used in the §4 variant.
- **[A4] Valuation at P₀.** dim R_{m+1} ≤ dim R_m + 1 (Bombieri (iii)): the leading Laurent coefficient at x₀ is a linear
  form with kernel R_m. Consequence: an echelon basis s₁, …, s_n of R_m with ord s_i strictly increasing (p. 237). Pure
  valuation theory. (That the orders are ≤ 0, i.e. pole orders ≥ 0, is L(−x₀) = 0, an instance of [A5].)
- **[A5] Lemma Z — the positivity principle (stated as a lemma in §3).** L(E) = 0 for deg E < 0. Equivalently: for
  ψ ∈ k(C)^×, deg(ψ)₀ = deg(ψ)_∞ (a principal divisor has degree 0), and every effective divisor has degree ≥ 0. Hence if
  ψ ∈ L(D), D effective, ψ ≠ 0, then #zeros(ψ) ≤ deg D, zeros counted with multiplicity over k̄.
- **[A6] Frobenius.** φ : C → C the q-power Frobenius (Serre's suggestion, p. 235: give C over k̄ with a Frobenius morphism
  φ of order q and count fixed points of φ^r). On functions s∘φ = s^q. Facts used: (F1) φ(x₀) = x₀, hence R_m∘φ ⊆ R_{mq}
  and (f∘φ) = q·φ((f)) (Bombieri (iv), (v)); (F2) at a fixed point x of φ, (s∘φ)(x) = s(x); (F3) in characteristic p the
  map σ ↦ σ^{p^μ} is additive and injective on functions, and c ↦ c^{p^μ} is a bijection of k. All PROVED/standard.
- **[A7] Zeta function.** ν_r(C) = q^r − Σ_{i=1}^{2g} ω_i^r + 1 with algebraic integers ω_i independent of r, and the
  ω_i pair off as ω_i ω_{2g+1−i} = q (Bombieri (1), (2), p. 234, index as noted above: "easy consequences of the
  Riemann–Roch theorem"). CITED-READ as stated there; F. K. Schmidt 1931, Stichtenoth ch. 5 CITED-ABS. Used in S11 only.
- **[A8] Galois covers and Frobenius substitutions.** For C' → P¹ Galois with group G acting over k (after a finite
  constant-field extension, p. 240), and y ∈ C' over an unramified k-rational point x of P¹, φ(y) = η·y for a unique
  η ∈ G ("the Frobenius substitution of G at the point y"). With ν₁(C', η) := #{such y with substitution η}:
  (9) Σ_{η∈G} ν₁(C', η) = |G| ν₁(P¹) + O(1), the O(1) from the branch points; likewise Σ_{η∈H} ν₁(C', η) = |H| ν₁(C) + O(1)
  for C' → C with group H ⊆ G. PROVED (elementary count; the ramified points each contribute Σ_{y over x} e_y = |G| as well,
  so the identity is exact if one counts with the stabilisers; Bombieri only needs O(1)). Used in S10 only.

### Steps (each with its full list of incoming edges)

- **S1 (the two function spaces).** R_ℓ = L(ℓP₀), R_m = L(mP₀), with dim R_ℓ ≥ ℓ + 1 − g, dim R_m ≥ m + 1 − g; echelon
  basis s_i of R_m. *Edges: A1, A2, A4 (and A5 via A4's "orders ≤ 0").*
- **S2 (Frobenius images).** R_m∘φ = {s^q : s ∈ R_m} ⊆ R_{mq}, dim R_m∘φ = dim R_m. *Edges: S1, A6 (F1), (F3).*
- **S3 (r-th powers).** R_ℓ^{(r)} = {σ^r : σ ∈ R_ℓ} ⊆ R_{ℓr}, dim R_ℓ^{(r)} = dim R_ℓ (Bombieri (vi)). *Edges: S1, A6 (F3).*
- **S4 (key lemma: the product space is a tensor product) — positivity use (1).** V := R_ℓ^{(r)}·(R_m∘φ) ⊆ R_{ℓr+mq}.
  "Lemma.— If ℓp^μ < q, the natural homomorphism R_ℓ^{(p^μ)} ⊗ (R_m∘φ) → R_ℓ^{(p^μ)}(R_m∘φ) is an isomorphism"
  (pp. 236–237), so dim V = dim R_ℓ · dim R_m (Corollary (6)). Proof (pp. 237–238): if Σ_{i≥ρ} σ_i^{p^μ}(s_i∘φ) = 0 with
  σ_ρ ≠ 0 then ord(σ_ρ^{p^μ}(s_ρ∘φ)) ≥ −ℓp^μ + q·ord s_{ρ+1}, so p^μ ord σ_ρ ≥ −ℓp^μ + q(ord s_{ρ+1} − ord s_ρ) ≥ −ℓp^μ + q
  > 0, "and σ_ρ vanishes at x₀. But σ_ρ ∈ R_ℓ, hence σ_ρ has no poles outside x₀. Hence σ_ρ has no poles and at least one
  zero, hence σ_ρ ≡ 0" — that is L(−x₀) = 0, Lemma Z with E = −x₀. *Edges: S2, S3, A4, A6, A5.* [Variant written in rev 1
  with echelon bases of both R_ℓ and R_m: the pole orders o_i + r·o′_j of the products e_i b_j^r are pairwise distinct when
  ℓ < r, so a non-trivial combination has a pole or is a non-zero constant. Per bb (A2) this does NOT avoid Lemma Z: it needs
  o_i ∈ [0, ℓ], i.e. again L(−x₀) = 0. Relabelled accordingly.]
- **S5 (the Frobenius twin δ).** δ : V → R_ℓ^{(r)} R_m ⊆ R_{ℓr+m}, δ(Σ σ_i^{p^μ}(s_i∘φ)) := Σ σ_i^{p^μ} s_i (p. 238).
  Well defined by S4; k-linear because the p^μ-power map is additive and c ↦ c^{p^μ} is onto k. *Edges: S4, A6 (F3).*
  In the C × C reading (§5): f is the restriction to the graph Γ_φ of a section of the box product, δf its restriction to
  the diagonal Δ. The condition δf = 0 costs only dim R_{ℓr+m} conditions although f lives in R_{ℓr+mq}.
- **S6 (dimension count: existence) — positivity use (2).** dim ker δ ≥ dim V − dim R_{ℓr+m} ≥ (ℓ+1−g)(m+1−g) −
  (ℓr + m + 1 − g) "if ℓ, m ≥ g" (p. 238). The lower bound on dim V is Riemann's inequality via (6) (which inherits use
  (1)); the upper bound on the target dim R_{ℓr+m} is the exact Riemann–Roch, i.e. L(K − D) = 0 for deg(K − D) < 0 — Lemma
  Z again. *Edges: S4 (Corollary (6)), S5, A2, A3 (hence A5).* The step is a dimension count (type (a)) in form; its
  upper-bound input is type (b).
- **S7 (Frobenius vanishing at rational points).** For f = Σ σ_i^{p^μ}(s_i∘φ) ∈ ker δ and x a fixed point of φ, x ≠ x₀:
  f(x) = Σ σ_i^{p^μ}(x) s_i(φ(x)) = Σ σ_i^{p^μ}(x) s_i(x) = (δf)(x) = 0 (p. 238). And "since every element in
  R_ℓ^{(p^μ)}(R_m∘φ) is a p^μ-th power, f is a p^μ-th power": f = ψ^r with ψ := Σ σ_i s_i^{q/r} ∈ R_{ℓ+mr}, so ord_x f ≥ r.
  *Edges: S5, S6 (f ≠ 0 exists), A6 (F2), (F3).* In this version the "Frobenius vanishing lemma" is just (F2) — order-ONE
  vanishing of ψ — the high order comes for free from f being an r-th power; no Hasse derivatives. (Stepanov's and Schmidt's
  constructions "consider derivatives or hyperderivatives of f, of order up to m − 1", p. 235: the high-order-vanishing form
  of the same step. CITED-READ as described by Bombieri; their texts CITED-ABS.)
- **S8 (THE IRREMOVABLE POSITIVITY STEP — use (3): zeros = poles).** f ≠ 0 (S4, S6), f ∈ R_{ℓr+mq} (S2, S3), f has at least
  r(ν₁ − 1) zeros (S7). "But f ∈ R_ℓ^{(p^μ)}(R_m∘φ) ⊆ R_{ℓp^μ+mq}, hence f has at most ℓp^μ + mq poles" (pp. 238–239), and
  #zeros = #poles, so r(ν₁ − 1) ≤ ℓr + mq, i.e. (7) ν₁ ≤ ℓ + mq/p^μ + 1 (p. 239). Equivalently for ψ: ν₁ − 1 ≤ ℓ + mr.
  *Edges: S2, S3, S4, S6, S7, A5.* Type (b).
- **S9 (parameters ⇒ Theorem 1).** "If q = p^α, α even, q > (g+1)⁴ we may choose μ = α/2, m = p^μ + 2g,
  ℓ = [g p^μ/(g+1)] + g + 1" (p. 239). Then ℓ < r (so S4 applies), S6 > 0, and (7) gives ν₁ < q + (2g+1)√q + 1.
  PROVED, corrected per bb A3: with m = r + 2g the excess in S6 is (ℓ+1−g)(r+g+1) − (ℓr + r + g + 1) = ℓ(g+1) − g(r+g+1), so
  **S6 > 0 ⟺ ℓ(g+1) > g(r+g+1)** (rev 1 had g(r+g+2), off by g; the E1 row with excess 1, ℓ(g+1) = 8, g(r+g+1) = 7 already
  refuted it). COMPUTED (bs_rev2_checks.py): over g ≤ 7, r < 400, g ≤ ℓ < r, 627 283 cases, 0 mismatches for the corrected
  form, 1943 for rev 1's; Bombieri's ℓ satisfies the corrected form and ℓ < r for every r > (g+1)². Any ℓ in
  [[gr/(g+1)] + g + 1, r − 1] works and gives ν₁ ≤ q + 2gr + ℓ + 1 ≤ q + (2g+1)r. *Edges: S6, S8, A1.*
- **S10 (lower bound: the covering trick).** Section III, pp. 239–240. Take t ∈ k̄(C) separating, C' → C → P¹ with
  C' → P¹ Galois (group G) and C' → C Galois (group H ⊆ G), G acting over k after a constant-field extension. Run S1–S9
  with δ_η : R_ℓ^{(p^μ)}(R_m∘φ) → R_ℓ^{(p^μ)}(R_m∘η) in place of δ (so the vanishing in S7 is at points y with φ(y) = η·y):
  "(8) ν₁(C', η) ≤ q + (2g'+1)q^{1/2} + 1, where g' = genus of C'". With (9) and ν₁(P¹) = q + 1: "(10) ν₁(C', η) = q + O(q^{1/2})
  for every η ∈ G", then Σ_{η∈H} ν₁(C', η) = |H| ν₁(C) + O(1) gives ν₁(C) = q + O(q^{1/2}). *Edges: S9 (for every twist η, the
  UPPER bound only), A8; no new positivity.* The implied constant depends on g', |G| and the branch locus, hence on C alone,
  not on the field of definition — which is what S11 needs. For a hyperelliptic C → P¹ (G = Z/2, C' = C) the trick is the
  quadratic-twist identity ν₁(C) + ν₁(C^{tw}) = 2(q+1), giving the lower bound with the same (2g+1).
- **S11 (amplification ⇒ RH ⇒ Weil).** Base-change to F_{q^r} along an arithmetic progression of degrees (even powers of p;
  multiples of a fixed d if one wants to avoid constant-field issues): |ν_r − q^r − 1| ≤ C q^{r/2} with C independent of r.
  Then Σ_r (Σ_i ω_i^r) u^r = Σ_i ω_i u/(1 − ω_i u) has radius of convergence ≥ q^{−1/2}, so every |ω_i| ≤ √q; by the
  functional equation [A7] ω ↦ q/ω permutes the ω_i, so |ω_i| = √q; hence |ν₁ − q − 1| = |Σ ω_i| ≤ 2g√q. *Edges: S10, A7;
  analytic, no positivity.* Bombieri p. 239: "by a well-known approximation argument, it is sufficient to prove
  ν₁ = q + O(q^{1/2})". PROVED (the radius-of-convergence argument written here).
- **Remark R1 (what the upper bound alone gives; corrected per bb A5).** Bombieri's example, p. 239: "if
  ν_r = q^r − ω₁^r − ω₂^r + 1 and ω₁ = q, ω₂ = 1 then (2) is verified, ν_r is always 0 but (3) is false": the one-sided
  upper bound for all r, plus the functional equation, does not imply RH. Rev 1 added "an upper bound for all r excludes
  every ω with |ω| > √q that is not real positive" — FALSE (bb's counterexample, COMPUTED in bs_rev2_checks.py: q = 4,
  L(u) = (1 − 64u³)(1 − u³), ω ∈ {4, 4ζ₃, 4ζ₃²} ∪ {1, ζ₃, ζ₃²}; the functional equation holds, Σ_i ω_i^r ∈ {0, 3(4^r+1)} ≥ 0
  for every r so every upper bound holds, yet |4ζ₃| = 4 > √q = 2). What is true (PROVED, Pringsheim): the upper bound for all
  r says Σ_i ω_i^r ≥ −C q^{r/2}, so Σ_r (Σ_i ω_i^r + C q^{r/2}) u^r has non-negative coefficients and its radius of
  convergence min(1/max|ω_i|, q^{−1/2}) is a singularity on the positive real axis; hence **if max|ω_i| > √q, the maximum is
  attained at a real positive ω_i**. Non-real ω above √q can survive alongside such a real one. Consequently a step that
  excludes a real eigenvalue with ω² > q, together with the upper bound for all r, forces max|ω_i| ≤ √q: this is why KT-FF1
  v2 item 1's "substitute that excludes a real eigenvalue with α² > q" is sufficient in place of S10. Either S10 or such a
  substitute is needed; the upper bound alone is not enough. This is the function-field shadow of the standing obstruction
  (W): the hard direction is a LOWER bound on the count.

### Where positivity enters (the brief's question, answered step by step)

| step | what it is | positivity? | type |
|---|---|---|---|
| S1–S3, S5 | spaces, Frobenius images, r-th powers, twin map | no (S1's "pole orders ≥ 0" is L(−x₀) = 0, counted under S4) | — |
| **S4** | tensor-product lemma (independence) | **use (1): L(−x₀) = 0**, in Bombieri's proof and in the echelon variant | (b) |
| **S6** | dim ker δ > 0 | **use (2): target upper bound via L(K−D) = 0 (exact RR), plus (6) inheriting use (1)**; the lower bounds are Riemann's inequality, positivity-free | (a) in form, (b) in its upper-bound input |
| S7 | vanishing at fixed points of φ | no — Frobenius identity (F2) + r-th power | — |
| **S8** | **r(ν₁−1) ≤ #zeros = #poles ≤ ℓr + mq** | **use (3): irremovable** | **(b)** |
| S10 | covering trick | no (uses S9 as a black box) | — |
| S11 | amplification | no (analytic) | — |

No step is of type (c): no quadratic form, no intersection pairing. The FF-1 gate should quote positivity as "three uses,
S8 irremovable", not "one positivity step".

## 3. The named positivity step, as a lemma (KT-FF1 v2 item 1 deliverable)

**Lemma Z (L(E) = 0 for deg E < 0; equivalently zeros ≤ poles).** Let C be a smooth projective geometrically irreducible
curve over a field k, K = k(C), and ψ ∈ K^×. Let D be an effective divisor on C with ψ ∈ L(D), i.e. (ψ) + D ≥ 0, and let
Z ⊆ C(k̄) be a finite set of points at which ψ vanishes, with ord_P ψ ≥ n_P ≥ 1 for P ∈ Z. Then
    Σ_{P∈Z} n_P ≤ deg D.
*Proof.* Write (ψ) = (ψ)₀ − (ψ)_∞ with (ψ)₀, (ψ)_∞ effective and disjoint.
(Z-eq) deg(ψ)₀ = deg(ψ)_∞ — a principal divisor has degree 0: for ψ ∉ k both equal [K : k(ψ)] (Hartshorne II.6.10,
Stichtenoth 1.4.11, CITED-ABS; standard).
(Z-pos, twice) effective divisors have non-negative degree: (ψ)_∞ ≤ D gives deg(ψ)_∞ ≤ deg D, and (ψ)₀ ≥ Σ n_P P gives
deg(ψ)₀ ≥ Σ n_P. Chain the three. ∎
Special cases used: E = −x₀ (S4: no poles and a zero ⇒ 0); E = K − D with deg D > 2g − 2 (S6, inside exact RR); E = mP₀ −
(m+1)Q (Bombieri (i), §4 variant); and the main count (S8) with D = (ℓr + mq)P₀, Z = C(F_q) ∖ {P₀}, n_P = r.

Hypotheses actually needed at S8: ψ ≠ 0 (from S4), the pole bound (from the construction, S2–S3), the zeros (from S7). The
lemma itself is field-independent and uses no Riemann–Roch; the genus does not appear in it. The non-trivial content is
(Z-eq); (Z-pos) is a tautology on a curve (deg P ≥ 1 for every closed point). For a transcription this is the interface to
be matched: (Z-eq) ↔ the product formula Σ_v log|ψ|_v = 0 on Spec Z; (Z-pos) ↔ a notion of effectivity whose degree is ≥ 0;
and the pole bound "ψ ∈ L(D)" ↔ membership in whatever Riemann–Roch space the transcription supplies. Tracks B and E own
that question (PLAN Addendum 4); A only names the target.

## 4. Which Riemann–Roch, exactly (corrected per bb A4)

- The LOWER bound dim L(D) ≥ deg D + 1 − g [A2] is load-bearing twice, for dim R_ℓ and dim R_m in S6. The final (2g+1) is
  one g from each deficiency (m + 1 − g must exceed ≈ r + g, so m = r + 2g).
- The exact form [A3] is used once, for dim R_{ℓr+m} in S6; its content there is L(K − D) = 0 (Lemma Z). PROVED here that
  it can be replaced by Bombieri's (i), dim L(D) ≤ deg D + 1 (p. 236) — also Lemma Z, as §3 notes — so Serre duality is
  not essential, but the positivity count does not drop. With conditions ℓr + m + 1 the excess is ℓ(g+1) − g(r+g+2), so
  S6 > 0 ⟺ ℓ(g+1) > g(r+g+2); compatible with ℓ ≤ r − 1 iff **r > g² + 3g + 1 = (g+1)² + g** (rev 1's "(g+2)² − 3" was off
  by g). COMPUTED (bs_rev2_checks.py): least r admitting some ℓ ≤ r − 1 is 6, 12, 20, 30, 42 for g = 1..5, i.e. r > 5, 11,
  19, 29, 41 = g² + 3g + 1. Same conclusion ν₁ ≤ q + 2gr + ℓ + 1.
- Where the genus enters (bb P10): Riemann's inequality in S6 (twice); the equality case deg D > 2g − 2 of (ii) for the
  target space; the hypothesis q > (g+1)⁴ in S9 (needed for ℓ < r); and the genus g' of the cover in S10.
- The degree of the canonical divisor, the functional equation of ζ_C and the rationality of ζ_C [A7] are used only in S11.

## 5. Comparison with Weil's proof (corrected per bb A6)

Weil (1948; CITED-ABS, the derivation below is PROVED/standard, redone here) works on the surface S = C × C with
h₁ = {pt} × C, h₂ = C × {pt}, Δ the diagonal and Γ the graph of φ. Intersection numbers: Γ·h₁ = 1, Γ·h₂ = q, Δ·h_i = 1,
Γ·Δ = ν₁ (transversal because dφ = 0), Γ² = q(2 − 2g), Δ² = 2 − 2g. **Hodge index theorem (Castelnuovo–Severi
inequality):** the intersection form is negative semi-definite on the primitive part {E : E·h₁ = E·h₂ = 0}, i.e.
E² ≤ 2 (E·h₁)(E·h₂) for every divisor E. Applied to E = Γ + xΔ: −2gq − 2gx² + 2x(ν₁ − q − 1) ≤ 0 for all real x; x = +√q
gives the upper side ν₁ − q − 1 ≤ 2g√q and x = −√q the lower side (bb C12), so |ν₁ − q − 1| ≤ 2g√q directly, with the sharp
constant and no amplification.

How BS relates to C × C (bb's reading, A6; PROVED in the review and checked here, not in Bombieri): V = R_ℓ^{(p^μ)} ⊗ R_m is
the space of sections of the box product O(ℓp^μ x₀) ⊠ O(m x₀) on C × C (bidegree (ℓp^μ, m)); f = Σ σ_i^{p^μ}(s_i∘φ) is the
restriction of Σ σ_i^{p^μ} ⊠ s_i to the graph Γ_φ = {(x, φ(x))}, and δf is its restriction to the diagonal Δ; (6) gives
dim V = dim R_ℓ · dim R_m, i.e. quadratic growth in (ℓ, m). So BS DOES use quadratic growth of sections on C × C. What it
does NOT use is Riemann–Roch on C × C or the Hodge index theorem: its sign is Lemma Z on Γ_φ ≅ C (S8), a linear statement
about one curve, and the surface enters only as a bookkeeping device for the tensor product. Rev 1's "1 vs 2 ambient
dimension, linear vs quadratic growth" is withdrawn.

| | Bombieri–Stepanov | Weil |
|---|---|---|
| object carrying the sign | the curve (Γ_φ ≅ C) | the surface C × C |
| positivity statement | Lemma Z: linear, "effective ⇒ deg ≥ 0" around deg(principal) = 0, three uses | Hodge index: a quadratic form is negative on primitive classes |
| type in the brief's classification | (b) | (c) |
| what makes Frobenius special | fixed points of φ; the semilinear twin δ (coefficients ↦ c^r) | the graph Γ as a correspondence; Γ² and Γ·Δ |
| Riemann–Roch used | on the curve: Riemann's inequality (lower) + L(K−D) = 0 or (i) (upper); sections on C × C counted by (6), no RR on C × C | on the surface (to prove Hodge index: D² > 0 and D·H = 0 ⇒ nD or K − nD effective) |
| output | upper bound with (2g+1)√q for q > (g+1)⁴; RH after covers (or a real-eigenvalue exclusion) + amplification | |ν₁ − q − 1| ≤ 2g√q at once |

Weil's Hodge index is itself proved from "effective ⇒ positive against an ample class" on the surface, so at bottom both
proofs are "effective ⇒ non-negative degree"; BS applies it on the curve, Weil on the surface. The RR-square comparison
(track D) should read this as: RR-square needs the surface-level statement; BS needs the curve-level Lemma Z, the
tensor-product count (6), and S4–S7.

## 6. Concrete runs on the harness curves (COMPUTED)

Method (bs_harness.py). For y² = f(x) with deg f = 2g + 1 (P¹: no y), P₀ = ∞, L(kP₀) has basis x^a y^e, 2a + (2g+1)e ≤ k.
Exact arithmetic in F_q, q = r², with my own log/antilog tables; the linear system δ = 0 is solved by blowing F_q up to
F_p (each entry ↦ its k × k multiplication matrix) and calling flint's nmod_mat.nullspace. For a kernel vector d the
coefficients are c_ij = d_ij^{1/r} = d_ij^r, and ψ = Σ c_ij e_i b_j^r, twin = Σ c_ij^r e_i^r b_j (checked ≡ 0). Then: ψ ≠ 0;
ψ evaluated at every affine rational point; ord_P ψ at each (power series in a local parameter); the pole order of ψ at ∞;
deg of the norm A² − fB² (equal to the pole order automatically for odd-degree models, bb C8 — it is (Z-eq) in
coordinates, recorded, not an independent check); and the bound.

Theorem 1 requires q an even power of p with r > (g+1)²; the harness curves are defined over F_5 (F_3 for X_P), so BS is run
over the smallest admissible even-degree extension: F_25 for g ≤ 1, F_625 for G2F5, F_729 for X_P. "ker" is the
F_q-dimension of ker δ (bb C7; the JSON files record the F_p-nullity, which is k times larger).

| curve | q | r | g | ℓ | m | params | conds | ker (F_q) | pole(ψ) | N | ψ = 0 at all N−1 pts | Σ ord_P ψ (rational P) | bound N−1 ≤ ℓ+rm | q+1+(2g+1)r | Weil q+1+2gr |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P¹ (sanity only) | 4 | 2 | 0 | 1 | 2 | 6 | 5 | 1 | 4 | 5 | yes | 4 | 4 ≤ 5 | 7 | 5 |
| P¹ (sanity only) | 9 | 3 | 0 | 2 | 3 | 12 | 10 | 2 | 9 | 10 | yes | 9 | 9 ≤ 11 | 13 | 10 |
| P¹ (sanity only) | 25 | 5 | 0 | 4 | 5 | 30 | 26 | 4 | 25 | 26 | yes | 25 | 25 ≤ 29 | 31 | 26 |
| E1: y² = x³+1 (supersingular, Weil-maximal over F_25) | 25 | 5 | 1 | 4 | 7 | 28 | 27 | 1 | 38 | 36 | yes | 38 | 35 ≤ 39 | 41 | 36 |
| E2: y² = x³+x+1 | 25 | 5 | 1 | 4 | 7 | 28 | 27 | 1 | 38 | 27 | yes | 34 | 26 ≤ 39 | 41 | 36 |
| E3: y² = x³+2x+1 | 25 | 5 | 1 | 4 | 7 | 28 | 27 | 1 | 38 | 35 | yes | 38 | 34 ≤ 39 | 41 | 36 |
| G2F5: y² = x⁵+x³+3x+2, ℓ = r−1 | 625 | 25 | 2 | 24 | 29 | 644 | 628 | 16 | 740 | 619 | yes | 620 | 618 ≤ 749 | 751 | 726 |
| G2F5, Bombieri's ℓ = [gr/(g+1)]+g+1 | 625 | 25 | 2 | 19 | 29 | 504 | 503 | 2 | 740 | 619 | yes | 620 | 618 ≤ 744 | 751 | 726 |
| X_P (Carlitz, q₀=3, P=T²+1; model y² = z(z²−1)(z²+1)), ℓ = r−1 | 729 | 27 | 2 | 26 | 31 | 750 | 732 | 18 | 852 | 822 | yes | 836 | 821 ≤ 863 | 865 | 838 |
| X_P, Bombieri's ℓ | 729 | 27 | 2 | 21 | 31 | 600 | 597 | 3 | 852 | 822 | yes | 836 | 821 ≤ 858 | 865 | 838 |

Every row: twin ≡ 0, ψ ≠ 0, ψ vanishes at all N − 1 rational points ≠ P₀, Σ_{rational P} ord_P ψ ≤ pole order, and the
bound holds. For P¹, ψ is divisible by x^q − x. For E1 and E3, Σ_{rational P} ord_P ψ = 38 = deg(ψ)₀ = deg(ψ)_∞: every zero
of ψ is rational. This is NOT Lemma Z's equality case (bb S12): the lemma's bound there is deg D = ℓ + rm = 39, and the
required orders n_P = 1 sum to 35 (E1) resp. 34 (E3); rev 1's "equality case" wording is withdrawn.

Negative controls (bs_extra.py, bs_rev2_checks.py):
- ℓ = r on P¹/F_9: the vector c with c_{(r,0)} = 1, c_{(0,1)} = −1 has ψ = x^r − x^r = 0 while its twin
  e_r^r b₀ − e₀^r b₁ = x^{r²} − x = x^q − x ≠ 0 (bb P11; rev 1 and the earlier JSON note wrote x^{r²} − x^r, now corrected in
  bs_extra.py and results_extra.json): the Lemma of S4 fails without ℓr < q.
- Below Theorem 1's threshold (bb A7; rev 1's "the method is vacuous below Bombieri's threshold" is withdrawn — it rested
  on one data point). Data: G2F5 over F_25 (r = 5 ≤ (g+1)² = 9): among the 199 pairs (ℓ ≤ 4, m ≤ 79) with params > conds the
  best bound from (7) is N ≤ 63, worse than the trivial 2q + 1 = 51 (actual 31, Weil 46). But genus 2 over F_49 (r = 7 < 9,
  also outside Theorem 1) with (ℓ, m) = (6, 12): params 5·11 = 55 > conds 53, bound N ≤ 91 < 2q + 1 = 99 — non-vacuous though
  weaker than Weil's 78. COMPUTED on y² = x⁵ + x + 1 (N = 63; ψ of pole order 88 vanishing at all 62 affine rational points;
  ker 4 over F_49) and y² = x⁵ + 3x³ + x + 2 (N = 62; same shape). So (g, q) = (2, 25) is one data point where (7) is
  vacuous; the threshold q > (g+1)⁴ is the hypothesis under which Bombieri's specific choice works, not a vacuity boundary.
- G2F5 over F_25 in the amplification table below lies outside Theorem 1; its "within BS" entry there is a consequence of
  Weil, not of BS (bb C9).

Lower bound and amplification (bs_extra.py, carlitz_model.py; brute-force counts over F_{5^k}, k ≤ 4, and F_{3^k}, k ≤ 6):
- Quadratic-twist identity N(X) + N(X^{tw}) = 2(q+1): holds for E1, E2, E3, G2F5 over F_5 and F_25 (e.g. G2F5/F_25:
  31 + 21 = 52). This is S10 with G = Z/2 and gives the lower bound with the same (2g+1).
- L-polynomials from N₁, N₂ over the base field: E1 1 + 5u², E2 1 + 3u + 5u², E3 1 + u + 5u², G2F5 1 − 3u + 7u² − 15u³ + 25u⁴,
  X_P 1 − 2u² + 9u⁴. Max ||α|/√q − 1| = 4.4e−16. Brute-force N_k agree with the α's for every k computed (k ≤ 4 over F_5;
  k ∈ {1,2,3,6} for X_P). BS (where Theorem 1 applies) and Weil bounds hold at q², q⁴, q⁶ for all four F_5-curves (e.g. G2F5:
  N₆ = 15991 vs 15625 + 1 ± 500 Weil; E2: N₆ = 15552).

Carlitz curve (carlitz_model.py). X_P for q₀ = 3, P = T² + 1: plane model Ψ_P(λ) = λ⁸ + (T³+T)λ² + (T²+1) from
C_T(X) = TX + X³ (carlitz.py, READ). PROVED (hand check): the affine model is smooth (∂_λ = −λ⁷ − (T³+T)λ, ∂_T = λ² + 2T;
a common zero on the curve would need λ = 0, T = 0 (then Ψ = 1) or λ² = T, T² = 1 (then Ψ = 2)); the 4 places over
T = ∞ are rational (e = q₀ − 1 = 2, f = 1 — FROM MEMORY, Hayes/Rosen ch. 12 CITED-ABS). So N_k = #affine + 4: N₁ = 4,
N₂ = 6, N₃ = 28, N₆ = 822; genus 2 by Riemann–Hurwitz (filter memo, READ). Hyperelliptic model: the involution is
σ_{−1} (λ ↦ −λ), its fixed field has genus 0 (Hurwitz: degree 4 over F_3(T), P totally ramified, ∞ split), branch locus =
the 4 rational places over ∞ + the degree-2 place over P, so X_P ≅ a twist of y² = c·z(z²−1)Q(z). All six candidates
(c = ±1, Q ∈ {z²+1, z²+z+2, z²+2z+2}) have N₁, N₂, N₃ = 4, 6, 28 and the same L-polynomial (a₁ = a₃ = 0, so the quadratic
twist is invisible in ζ). CAVEAT: the model is identified up to zeta-equivalence, not up to F_3-isomorphism; pinning X_P to
one of the six F_3-models (bb C10) is possible by an explicit isomorphism and was not done. The BS check depends only on
the point counts, which agree (N₆ = 822 on the plane model, on the hyperelliptic model, and from the L-polynomial).

## 7. What this means for KT-FF1 v2 (PLAN Addendum 5), for the other tracks

1. **Item 1 (reproduce Weil; "every positivity use is named").** The three uses are S4 (L(−x₀) = 0), S6 (target upper
   bound via L(K − D) = 0, plus (6) inheriting S4) and S8 (zeros = poles, irremovable), all instances of Lemma Z (§3). A
   transcription that reproduces Weil through BS's steps must exhibit: a space V with the tensor-product lemma (S4), a
   semilinear twin δ (S5) with δf(x) = f(x) at the "rational points" (S7), an existence count via a Riemann-type inequality
   (S6), and then Lemma Z (S8); plus either the covering trick (S10) or a substitute excluding a real eigenvalue with α² > q
   (Remark R1 explains why the substitute suffices), and the amplification along a progression of degrees (S11). If a
   candidate's sign comes from a quadratic form it is a Weil/RR-square transcription, not a BS one. For item 1's negative
   control (the FF fake, dictionary :365, :455–480), this anatomy predicts the failing step: S1/S4 (no curve X, so no
   Riemann–Roch spaces R_ℓ, R_m and no tensor-product lemma) or S2 (no Frobenius endomorphism of X); the fake satisfies
   rationality, the functional equation and the poles at 1 and 1/q, which BS never uses before S11. Running that control is
   track C's job (ownership K11); A only names the step.
2. **Item 3 (same-count pairs, replacing "positions").** BS's own output is a COUNT of fixed points (S8–S9); eigenvalue
   positions are constrained only through S11, via the radius of convergence of Σ_r ν_r u^r, i.e. through having the bound
   for ALL degrees r in a progression. The step whose truth value differs between a genus-2 curve over F_3 and the FF fake
   is S8 applied over F_{3^8} (the fake's witness N₈ = 8964 > 6967 violates ν₁ − 1 ≤ ℓ + mr); the step whose definedness
   differs is S1 (R_ℓ exists for the curve, not for the fake).
3. **Item 4 (non-circular parameters).** The genus is an input at S6 (Riemann's inequality), at the equality case of (ii),
   and at S9 (q > (g+1)⁴); it must be exhibited before the zeros are known.
4. **Item 5 (degree and genus along the scales).** In BS the scale is the field F_{q^r} and the degrees ℓ, m are chosen
   freely at each scale (5a holds trivially: ℓ, m ≈ r are not tied to anything but q); the genus is fixed along the tower
   (5b's "unbounded and e^{o(log x)}" has no curve analogue — g is constant). A transcription must say what plays r.
5. **Precision on item 1's wording (kept from rev 1, now matching v2).** BS gives the upper bound with (2g+1) for
   q > (g+1)⁴; the lower bound comes from covers with a cover-dependent C(g) ((2g+1) for hyperelliptic curves) or from a
   real-eigenvalue exclusion; v2 item 1 already accepts both forms.

## 8. What I read vs cited; uncertainties

- READ this session: Bombieri exp. 430 in full (pp. 234–240 content, p. 241 references); ff1/PLAN.md incl.
  Addenda 1–5; CORE.md; [auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md incl. Correction;
  [auditor's tree]/q2_funcfield/carlitz.py and §3 of FUNCFIELD_FILTER_2026-10-12.md; [auditor's tree]/review_ff1/REVIEW_A.md;
  math-inc/RiemannHypothesisCurves README (fetched; no licence; nothing copied).
- CITED-ABS: Stepanov 1969, Schmidt's book, Iwaniec–Kowalski ch. 11, Weil 1948, Stichtenoth, Hartshorne II.6.10,
  Hayes 1974 / Rosen ch. 12 (Carlitz ramification).
- FROM MEMORY and then COMPUTED-consistent: the ramification data of X_P at ∞ (4 rational places); the consistency of
  N₃ and N₆ across three independent computations supports it but is not a proof.
- Corrected in rev 2 (bb's review, all independently re-derived here before accepting): the positivity count (A1, A2); the
  S9 criterion (A3) and the §4 threshold (A4), both off by g; Remark R1 (A5, false as stated, replaced by the Pringsheim
  statement); the Weil comparison (A6); the vacuity claim (A7); the control-A twin (P11); kernel dimensions (C7); the E1/E3
  "equality case" (S12); "S10 unavoidable" (P8); stale item numbering (P9); x = ±√q (C12).
- Uncertain / not done: the derivative (Hasse) version of Stepanov/Schmidt was not transcribed (Bombieri's is the one the
  template should follow — it is derivative-free, and the "high-order vanishing" in the BS_TEMPLATE ingredient table is, in
  this version, order-one vanishing of ψ plus f = ψ^r); the Carlitz model is zeta-equivalent, not proved isomorphic (C10);
  the webfetch summary of the numdam page was wrong in places (it invented page numbers 242–245 and "étale cohomology") and
  was discarded — only the PDF pages themselves were used.
- No Lean, no pushes, no edits outside ff1/A/.
