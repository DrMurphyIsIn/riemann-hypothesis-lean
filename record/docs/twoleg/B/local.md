# TWOLEG B: the local two-leg piece and the gluing obligation

2026-10-13. Agent `tl-local` (TWOLEG agent B). This is AI work; no human and no agent from another session has reviewed it.
conjecture1_proved = False. Nothing here is progress on RH, and a reformulation of RH is not progress.

Labels: PROVED (argument given here, or a standard elementary fact), COMPUTED (script in this directory, output in
`out/`), CITED (read in the source; location given), CONJECTURED, UNVERIFIED (recalled from memory or not read here).

## Summary (6 lines)

1. **The FF two-leg model.** On C×C, Γ_{a,b} := (F^a×F^b)_*[C] = q^{min(a,b)}·Γ_{b−a}. After half-density normalisation the whole Gram on span{f₁, f₂, Γ_{a,b}} depends only on b−a: e_{ab}·e_{cd} = q^{−|m−n|/2}N_{|m−n|} with m = b−a and n = d−c. The diagonal F₁F₂ acts as the scalar q, so the second leg contributes only the second fibre degree (PROVED; COMPUTED exactly on the genus-2 curve over F₅, 18 classes, signature (1,5,12)).
2. **The FF local/global split.** Every off-diagonal intersection is a sum over closed points P of positive local multiplicities deg P (PROVED; exact to 4e−15). The global terms are Δ² = 2−2g = −deg K_C (adjunction) and the two fibre degrees. On the pole-free span, K_S·D = 0, so Riemann-Roch on the surface reduces to χ(nD) = ½n²D² + (1−g)². No local Gram is sign-definite: each is indefinite, and each is a PSD Dirichlet form minus a constant.
3. **The local pieces over Q.** The proved local terms are 1/|1−u|_p at p and the Burnol/Lévy form at ∞. Summed with the fibre form they reproduce the Weil Gram, checked against the zero side over 60 zeros to 1.4e−14 and 3.6e−14 (COMPUTED). Every local Gram is indefinite. Every Dirichlet part is PSD. All the negativity sits in scalar constants: Φ(0) = ψ(¼) − log π at ∞, and −2Σ_k w_{p,k} at p. The unit-shell Gram at p has eigenvalues A − |G|·f(χ), i.e. Artin conductors (COMPUTED exactly for p = 2, 3, 5, 7).
4. **Twists.** Every local Gram is twist-invariant up to a unitary (PROVED; exact numerically). The finite part on discrete Q₊^× labels is twist-blind as a whole (D_θ G D_θ*, PROVED). Twist sensitivity needs **label collisions** between places: exact collisions in FF (many places share a degree), and approximate ones over Q through the real label line R₊^× together with G_∞. Both are the archimedean leg. The global form breaks at first order in θ in both settings (COMPUTED).
5. **The gluing obligation splits into three pieces.**
   - **(K) canonical class / product formula.** PROVED. It is blind to sign and to the positions of the zeros.
   - **(E) effectivity of the local terms.** PROVED for ζ, modulo (L). It is testable and strictly weaker than RH. The new fake FK5 (q = 5, g = 1, P = 1−5T+5T²) has the functional equation and an Euler product with positive integer a_d, yet it violates the Hodge index.
   - **(H) a function-field datum.** This is a group of global functions on the square with a product formula, whose section counts satisfy the leading Riemann-Roch inequality. Posed on V alone it is equivalent to RH (`collapse`, kernel-checked). Beyond V it is ill-posed, because no square exists.
6. **Verdict** (§6 folds in gate 10). Gate 10's corner U(1) data turn out to be my product formula (H1) with unitary coefficients. It selects the Hecke graph exactly and supplies no sign. The positivity half is RH-equivalent on V, or ill-posed without 𝒦. No gluing obligation is both strictly weaker than RH and sufficient. The sufficient one is RH-equivalent on V and ill-posed beyond it. B does not meet gate 0's GO clause. The sharpened obstruction is in §4.

---

## 0. Inputs and the exact RR-□ hypothesis

- **Lean, origin/main (read with `git show`; not edited).** `telperion/examples/weil_form_enclosure/lean/RRSquare.lean`
  (#711) defines:
  - `RRAxioms`: `deg`, `deg_ι : deg (ι v) = B v f`, `Prin`, `deg_prin`, `Eff`, `h0`, `h1 ≥ 0`, `K`, `a`, `χ`,
    `rr` (index identity with Serre duality substituted), `eff`, `compat`;
  - `RRAxiomsBounded` (+ `bound`) and `RRAxiomsDomain` (+ `domain`);
  - `hodge_index` and `hodge_index_of_domain` (B v v ≤ 0 when B v f = 0);
  - `collapse`: with `Div = V`, the bounded axioms are satisfiable ⇔ the Hodge index holds;
  - `countermodel`.

  `telperion/examples/rvm_bridge/lean/PFConverseC.lean` (#712) defines `RRWindow`, which bundles
  `ax : RRAxiomsBounded ⊕ RRAxiomsDomain`, `hdiag : B v v = −c·Re weilForm(autocorr (τ v))` and
  `hpole : PoleFree (τ v) → B v f = 0`. Its theorem is **`rh_of_rr_windows`**: if a family of RR windows covers every
  pole-free Weil test, then Mathlib's `RiemannHypothesis` holds.

  **That family of windows is the exact RR-□ hypothesis that implies RH** (CITED, read). Note that `hdiag` fixes B to be
  Weil's form. The open content is therefore `ax` with `Div ⊋ V`.
- **The FF instances** are `RRSquareFF.lean` with `gen_lean.py` / `ff_gram.py` (G2F5 is certified, FK3 passes, FK2 fails
  by an explicit vector). One remark there matters below: "geometric effectivity of the graphs is invisible to the RR
  axioms" (FK3 has N₁ = −1).
- **Memos read:**
  - `lefschetz/{STATUS,memo}.md`: loc₀(u) = 1/|1−u|_p, PROVED mod (L); the unit shell is i_G.
  - `gate6/g6_{ff_dictionary,transport}.md`: the dictionary, Lemma A/B, Conjecture RR-□ (a)-(d).
  - `gate8/g8_cc_square.md`: CC's square, axiom by axiom; most items UNDEFINED.
  - `gate3/g3_arch_polarization.md`: Burnol's identity and the Lévy split.
  - ASSESSMENT §14 "Gate-9 synthesis".
  - `[auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md`.
  - `ly1/gates/gate0.md`: twist invariance on the torus.
  - `gate10/BRIEF.md` (scope only).

## 1. The FF model (task 1)

### 1.1 Graph classes of the two partial Frobenii (PROVED; COMPUTED in `b1_ff_model.py` §2)

C is a curve of genus g over F_q, and F is its q-Frobenius. F₁ = F×1 and F₂ = 1×F act on S = C×C. Put
φ_{a,b} = (F^a, F^b) : C → S and Γ_{a,b} := φ_{a,b,*}[C], the class of {(F^a x, F^b x)}. Take a ≤ b and y = F^a x. The
image is {(y, F^{b−a}y)}, so as a set it is the graph Γ_{b−a}. The map C → image is purely inseparable of degree q^a.
Hence

  **Γ_{a,b} = q^{min(a,b)}·Γ_{b−a}**, where Γ_n for n < 0 means the transpose of Γ_{|n|}.

Write μ(m,n) for min(m,n) when m, n ≥ 0, for min(|m|,|n|) when m, n ≤ 0, and 0 otherwise. Then

  Γ_{a,b}·Γ_{c,d} = q^{min(a,b)+min(c,d)+μ(b−a,d−c)}·N_{|(b−a)−(d−c)|}, with N₀ := Δ² = 2−2g,
  Γ_{a,b}·f₁ = q^a, Γ_{a,b}·f₂ = q^b (degrees of the two projections), f₁² = f₂² = 0, f₁·f₂ = 1.

Opposite-sign graphs meet transversally (tangents (v,0) and (0,w)), which is where μ = 0 comes from. Normalise by
e_{a,b} = q^{−(a+b)/2}Γ_{a,b} and put m = b−a, n = d−c:

  **e_{a,b}·e_{c,d} = q^{−|m−n|/2}N_{|m−n|}, e_{a,b}·f₁ = q^{−m/2}, e_{a,b}·f₂ = q^{m/2}.**

The Gram matrix sees only the antidiagonal coordinate b−a. The diagonal direction F₁F₂ = F_S is the Frobenius of the
surface. It acts on every F_q-rational cycle by the scalar q, which is the Tate weight. The half-density normalisation
removes it exactly. So the second leg contributes exactly one thing that the one-leg Z-family {Γ_m} lacks: the second
fibre degree. Together with the first, it makes the hyperbolic plane ⟨f₁, f₂⟩, the pole terms.

COMPUTED on G2_F5, y² = x⁵+x³+3x+2 over F₅, P(T) = 1−3T+7T²−15T³+25T⁴:
- **Brute-force counts.** Point counts over F_{5^k} for k ≤ 4 match P(T): 3, 31, 117, 619.
- **Formula check.** The closed formula holds on all 16² pairs of 0 ≤ a, b ≤ 3 to 2e−16.
- **Signatures.** The Gram on span{f₁, f₂, e_{ab} : 0 ≤ a, b ≤ 3} (18 classes) has signature (+,−,0) = (1,5,12). The span
  {f₁, f₂, Γ_m : |m| ≤ 3} gives (1,5,3). The rank is 6 = 2 + r with r = 4 distinct α (the gate-6 rank law).

**Consequence for T1 over Q (PROVED as a statement about the FF model).** In the FF model, the diagonal of the two legs
is a weight, not a second flow. A Q-analogue with (R₊^×)²-labelled graph classes Γ_{λ₁,λ₂} must satisfy the same
condition: after normalising by (λ₁λ₂)^{−1/2}, the pairing depends only on λ₂/λ₁. On a single leg, the diagonal acts by
the modulus character |λ|. **The two-leg structure adds the two degree functionals, ĝ(±i/2), and nothing else to the
Gram.** Those functionals are already available over Q (g6_transport row 2).

### 1.2 Local decomposition over closed points (PROVED; COMPUTED in §3)

Take m ≠ n with both ≥ 0 and k = |m−n|. The points of Γ_m ∩ Γ_n are the x with F^k x = x, i.e. x ∈ C(F_{q^k}). A closed
point P of degree d contributes d geometric points if d | k, each with multiplicity q^{min(m,n)}. Hence

  Γ_m·Γ_n = q^{min(m,n)}·Σ_{P : deg P | k} deg P, and normalised: e_m·e_n = Σ_P G_P[m,n],
  **G_P[m,n] = deg P·q^{−|m−n|/2}·[deg P divides m−n ≠ 0].**

In Weil's explicit formula, the contribution of P at k = j·deg P is log|P|·|P|^{−j/2}/log q. So G_P is the local prime
term, and it is the FF counterpart of loc₀ = 1/|1−u|_P integrated over the shell |u| = |P|^{−j} with half-density
weight. COMPUTED: a_d = 3, 14, 38, 147, 663, … (d = 1..10). Σ_{d|k} d·a_d = N_k exactly, and Σ_P G_P equals the
off-diagonal Gram to 3.6e−15.

**Local Gram signs.** One place of degree d gives a Toeplitz matrix with zero diagonal. Its symbol on Z is
d·Σ_{j≠0}q^{−|j|d/2}e^{ijdt}, with range [−2d/(q^{d/2}+1), 2d/(q^{d/2}−1)]. So it is **indefinite** (COMPUTED on the
window 0..10: d = 1 gives [−0.612, +1.428]). With its window constant c_P = 2dΣ_j q^{−jd/2} it splits as
c_P·I − E_P, where E_P(b) = Σ_j w_j‖τ_j b − b‖² ≥ 0 on Z is a Dirichlet form (PROVED, elementary).

### 1.3 What is global (PROVED)

| term | value | local? |
|---|---|---|
| off-diagonal Γ_m·Γ_n | Σ_P (positive local multiplicity) | **local**, positive (fact 2 / effectivity) |
| fibre degrees Γ·f₁, Γ·f₂ | q^a, q^b | degrees of the projections: global invariants (H⁰ and H²; the poles) |
| self-intersection Δ² = e_m² | 2−2g = −deg K_C (adjunction: Δ² + K_S·Δ = 2g−2, K_S·Δ = 2(2g−2)) | global. It is "local" only after a global choice ω ∈ K(C): Δ² = −Σ_P ord_P(ω)·deg P, and it is independent of ω because deg div(φ) = 0 (product formula) |
| K_S on the pole-free span V₀ | K_S ≡ (2g−2)(f₁+f₂), so K_S·D = 0 for D ∈ V₀ | global; drops out of the n-linear term |
| χ(O_S) | (1−g)² | global; O(1), so irrelevant to the sign |
| the sign | h¹ ≥ 0 plus effectivity, via Riemann-Roch χ(nD) = ½n²D² − ½nD·K_S + χ(O_S) and the ample class f₁+f₂ | global (Grothendieck's argument) |

So on V₀, Riemann-Roch on S reads **h⁰(nD) − h¹(nD) + h⁰(K_S − nD) = ½n²D² + (1−g)²**. The linear coefficient a = 0 and
χ = (1−g)², exactly the shape of the Lean `rr` field. Over F_q, the diagonal term's local representation through a
differential ω is standard (Weil, *Basic Number Theory* VII; UNVERIFIED citation, from memory).

### 1.4 True curve versus fakes (COMPUTED, `b1_ff_model.py` §4, window K = 8)

Q(b) is the Hermitian graph form on V₀. The Hodge index holds ⇔ λ_max(Q|V₀) ≤ 0. a_d is computed exactly for
d ≤ 40 (FK4 is floating point, d ≤ 12).

| object | max\|z\| | (E): min_d a_d ≥ 0? integral? | (K): Δ² | Hodge index: λ_max(Q\|V₀) |
|---|---|---|---|---|
| G2_F5, true | 1.0000 | yes (min 3), integral | −2 | +2.2e−14 (holds, on the PSD boundary) |
| FK1, q=2, g=1, off | 1.4142 | **no** (a₂ = −3) | 0 | +18.8 (fails) |
| FK2, q=3, g=2, off | 1.6813 | **no** (a₁ = −3) | −2 | +15.9 (fails) |
| FK3, q=2, g=2, on circle, N₁ < 0 | 1.0000 | **no** (a₁ = −1) | −2 | +8.7e−16 (holds) |
| FK4, s3 fake, β = 0.85 | 1.7565 | yes (d ≤ 12), not integral | −2 | +92.5 (fails) |
| **FK5 (new), q=5, g=1, P = 1−5T+5T²** | 1.6180 | **yes, all d**, integral | 0 | **+1.84 (fails)** |

**FK5 (PROVED).**
- **Functional equation.** P(1/(5T)) = P(T)/(5T²).
- **Off the circle.** α = (5±√5)/2, so |α|/√5 = φ (the golden ratio) and 1/φ. The Hasse bound |a| ≤ 2√5 fails, so FK5 is
  not a curve.
- **Effectivity.** d·a_d = Σ_{e|d}μ(d/e)(5^e − α^e − β^e) for d > 1. This is ≥ 5^d(1 − 0.724^d) − 1.39^d − 3.75·5^{d/2}
  > 0 for d ≥ 5. Exact integer checks cover d ≤ 80: 1, 5, 25, 110, 500, 2215, 10000, 45100, ….

So FK5 has a functional equation and an Euler product ∏_d(1−T^d)^{−a_d} with nonnegative integer local multiplicities,
and its graph form still violates the Hodge index.

**Effectivity (E) and the canonical term (K) together do not imply the Hodge index.** FK3 shows the converse direction:
the Hodge index does not imply (E). The two conditions are independent. This agrees with the RRSquareFF remark: the RR
axioms cannot see effectivity, and effectivity cannot see the sign.

### 1.5 Twists in FF (COMPUTED, §3 and §5)

- **One place.** For a single place P, the twisted local Gram is G_P^θ = U G_P U* with U = diag(e^{iθ_P m/deg P}). It is
  unitarily equivalent to the untwisted one. Its spectra agree exactly for d = 1, 2, 3 (PROVED and COMPUTED).
- **Many places.** Per-place twists θ_P change N_k into N_k^θ = Σ_{d|k} d Σ_{deg P = d} e^{iθ_P k/d}. On G2_F5 the Hodge
  index then fails in 20 of 20 draws at every size of twist: λ_max is 2e−7 to 8e−6 for θ ~ N(0, 1e−6), 1.5e−3 to 1e−2
  for N(0, 1e−3), and 0.9 to 7.4 for U(0, 2π).
- **Why first order.** The violation is linear in θ. Finite rank (r = 4) puts the untwisted form on the boundary of the
  PSD cone.
- **The only exact symmetry** is the degree twist θ_P = θ·deg P, i.e. ζ_C(s + iθ/log q): M_θ = U M U* (COMPUTED True).

**Why FF is phase-sensitive (PROVED).** All closed points of the same degree share one label in the Gram, so their
phases add in a single entry. A twist is a symmetry only if it factors through the label group, which here means the
degree twists.

## 2. The local pieces over Q (task 2)

### 2.1 Construction (`b2_q_local.py`)

The graph classes are smeared: D(h_i) with h_i(x) = exp(−(x − x_i)²/2s²) on the log line x = log λ, and
g_ij = h_i ⋆ h̃_j.

- **At p (the proved local term).** Γ_u·Δ at the fixed point 0 of BC(O(1)) is loc₀(u) = 1/|1−u|_p (PROVED mod (L),
  `lefschetz/STATUS.md`). With half-density weight |u|^{1/2} and unramified test functions, the shell
  |u| = p^{∓k} integrates to log p·p^{−k/2}. With the standard ψ_p, the unit shell contributes no constant. This gives
  G_p^θ[i,j] = −Σ_{k≥1} log p·p^{−k/2}(e^{ikθ_p}g_ij(k log p) + e^{−ikθ_p}g_ij(−k log p)).
- **At ∞.** G_∞[i,j] = (1/2π)∫ĝ_ij(t)Φ(t)dt with Φ(t) = Re ψ(¼ + it/2) − log π. This is Burnol's conductor operator
  (CITED via `gate3/g3_arch_polarization.md` §1; Burnol math/9902080, UNVERIFIED here). The Lévy split is
  G_∞ = Φ(0)·M + E_∞, with E_∞ ≥ 0 and jump density e^{u/2}/sinh u. The negative band is |t| < r₀ = 6.2898.
  **Treating Φ(0) = ψ(¼) − log π = −5.3721834 as the archimedean end or "Δ² at ∞" belongs to gate 10. It is CITED
  (`gate10/BRIEF.md`; ASSESSMENT §14 bullet on the end constant) and not computed here.** Here Φ(0) enters only as the
  constant term of the standard archimedean Weil term.
- **The fibre / pole form.** P[i,j] = H₊^i H₋^j + H₋^i H₊^j, with H_± = ∫h e^{±x/2} = D·f₁ and D·f₂.

**Explicit-formula check (COMPUTED).** P + G_∞ + Σ_{p ≤ 2999} G_p equals the zero side Σ_γ ĝ_ij(γ) over the first 60
zeros (mpmath `zetazero`). The relative error is **1.45e−14** for window A (s = 0.12, 13 centres in [−1.5, 1.38]) and
**3.57e−14** for window B (s = 0.10, 26 centres in [−2.5, 2.5]). The global sum of the local pieces reproduces the
Weil form's prime and archimedean sides.

### 2.2 Local Gram matrices (COMPUTED, window B; generalised eigenvalues relative to the mass matrix M)

| Gram | full span: eig range, signature (+,−,0) | pole-free V₀: eig range, signature |
|---|---|---|
| pole form P | [−8.94, +19.6], (1,1,24) | 0 |
| G_∞ | [−3.96, +0.91], (15,11,0) | [−1.85, +0.91], (15,9,0) |
| G_∞ − Φ(0)M (Lévy/Dirichlet) | [+1.41, +6.28], **PSD** | PSD |
| G_2 raw | [−2.04, +0.57], (20,6,0) | [−1.97, +0.57], (19,5,0) |
| G_2 + 2Σw_{2,k}M (Dirichlet) | [+1.30, +3.91], **PSD** | PSD |
| G_3, G_5, G_7 raw | indefinite: (16,10,0) each | indefinite |
| G_3, G_5, G_7 Dirichlet | **PSD** | PSD |
| Σ_p G_p (finite part) | [−16.1, +11.1], (12,14,0) | [−0.91, +3.25], (11,13,0) |
| **Weil = P + G_∞ + Σ_p G_p** | [−1.8e−15, +4.10], (16,0,10) | [+2.9e−16, +4.08], (16,0,8) |
| zero side | identical | identical |

Window A gives the same pattern (`out/b2_q_local.txt`). The Weil Gram is PSD with a near-kernel: the family resolves
only about 16 zeros, which is g3_near_kernel's phenomenon.

**Discrete labels (COMPUTED, `b2` §v).** The family is n ∈ S ⊂ Q₊^× (95 labels, divisors of 2³3²5·7 and their
inverses), with G_p[n,m] = −log p·p^{−|k|/2} if n/m = p^k. Each G_p is indefinite, with spectrum inside the symbol range
−log p·[2/(√p−1), −2/(√p+1)]. For example G_2 has eigenvalues in [−1.89, +0.57] inside [−3.35, +0.57].

**The unit shell (COMPUTED exactly, `b4_unit_shell.py`).** Labels u ∈ G = (Z/p^N)^×, with
Γ_u·Γ_w = loc₀(u/w) = p^{v_p(u/w−1)} (Route A / Conj. 4 of the lefschetz memo). This is a group matrix, so characters χ
of G diagonalise it, with **eigenvalue A − |G|·f(χ)**, where A = Σ_{s≠1} i_G(s) and f(χ) is the conductor exponent.
This was checked for (p,N) = (3,4), (5,3), (7,2), (2,6), for example eigenvalues 189, 135, 81, 27, −27 at p = 3. It is
the matrix form of the memo's Prop. 5 (Artin's formula). The Gram is indefinite: it is negative exactly on the
top-conductor characters (signature (18,36) at p = 3). Twisting by a ramified character η is conjugation by
diag(η(u)), so the spectrum is unchanged (COMPUTED True).

**Answer: is any local Gram sign-definite?** No.
- **Raw local Grams are indefinite** at every p, at ∞ and on the unit shell.
- **Each splits** as a PSD Dirichlet (jump) form plus a scalar multiple of the identity (PROVED; COMPUTED PSD).
- **All local negativity is in scalars:** Φ(0) at ∞, −2Σ_k log p·p^{−k/2} at p (window-dependent), and the conductor
  shift on the unit shell. This is the FF picture of §1.2, with deg K_C replaced by those constants. The local sign
  structure is the same for ζ and for every twist (next section).

### 2.3 Twist sensitivity (PROVED structure; COMPUTED)

**Lemma T (PROVED, elementary).** Let L be the group of labels of the graph classes, and L_v ⊂ L the subgroup on which
the local term at v is supported (norms of v). A unimodular twist θ = (θ_v) is implemented by a diagonal unitary on
labels if and only if it extends to a character of L.
- **(i) A single local Gram** is always twist-invariant up to a unitary. In FF the unitary is diag(e^{iθ_P m/d}). Over
  Q on L²(window) it is the modulation e^{iθ_p x/log p}, which preserves supports.
- **(ii) Discrete Q₊^× labels.** L = ⊕_p p^Z is free, so every θ extends. The **whole finite part** is then
  D_θ-conjugate: G_fin^θ = D_θ G_fin D_θ* with D_θ = diag(χ_θ(n)). It is twist-blind (COMPUTED True on 95 labels).
- **(iii) FF.** L = Z (degree). Places of the same degree collide on one label, so only the degree twists extend, and
  per-place twists are seen (§1.5).
- **(iv) Q, smeared.** L = R (log λ), and its continuous characters restrict to Q₊^× as θ_p = t log p, the vertical
  shifts. A generic θ does not extend. The near-collisions of {log n} in R play the role of FF's degree collisions.

COMPUTED (`b3_twist_labels.py`):
- **The smeared finite part alone is twist-sensitive.** Untwisted, window B: [−16.09, +11.08]. Under 20 random twists
  the minimum eigenvalue moves to between −7.34 and −3.82.
- **Vertical shifts of the finite part** change it only through the family's non-invariance: [−16.08, +11.08] at
  t₀ = 1. **Adding G_∞ breaks them:** with the Γ factor fixed, λ_min(Weil^θ|V₀) = −7.14 at t₀ = 1.
- **The global Weil^θ on V₀** fails in 40 of 40 random twists: λ_min ∈ [−7.23, −3.70] (B) and [−3.70, −1.62] (A).
- **Twisting a single prime is enough.** p = 2 alone fails for all 11 test angles. Small twists fail linearly:
  λ_min = −9.7e−4, −9.8e−3, −0.100 and −1.01 at ε = 1e−4 to 1e−1 (window B).

**Caveat (honest).** The first-order breakage comes from the near-kernel of the window Gram, as in FF, where the cause
is finite rank. A family with fewer functions than resolved zeros would tolerate small twists. Twisted ζ has no reason
to be Weil-positive, so these violations only show that the *global* form sees θ, which LY-1 already found.

**Conclusion for G5.**
- The spectral data of every local Gram are twist-invariant, at p, at ∞ (which is untwisted) and on the unit shell.
- The finite part as a whole is also twist-invariant when labels are discrete.
- So **the phase information is not local. It enters only through the real label line and G_∞, i.e. the archimedean
  leg.** This is LY-1's "ζ-specificity lives on the line relative to the archimedean coordinate", and gate 9's
  "the angle lives on X̃_∞", now stated at the level of local intersection numbers.
- Entry-level positivity, effectivity (E) (real positive local multiplicities), is twist-sensitive: twisted local
  multiplicities are χ(u)/|1−u|, which are not real. **(E) passes G5. Spectral local signs cannot.**

## 3. The gluing obligation (task 3)

### 3.1 What the FF global terms add beyond the sum of local terms

From §1.3, Weil's proof uses four global inputs.
- **(K)** The diagonal Δ² = −deg K_C, through adjunction. It is local only through a global differential, and it is
  ψ-independent by the product formula.
- **(F)** The two fibre degrees, which give the hyperbolic plane. Over Q they are available as ĝ(±i/2).
- **(RR)** Riemann-Roch on S with Serre duality. On V₀ it is h⁰(nD) − h¹(nD) + h⁰(K_S−nD) = ½n²D² + (1−g)².
- **(A/E)** The ample class f₁+f₂: an effective nonzero divisor has positive degree, which is local positivity of
  multiplicities; and sections give effective representatives (fact 1).

The sign enters only through h¹ ≥ 0. The h⁰ that appears is computed from **global functions**: H⁰(O(D)) =
{φ ∈ F_q(S) : div φ + D ≥ 0}.

### 3.2 The precise extra datum for a Q-square

The gluing obligation (H). We need a group 𝒦 of "global functions on the square", closed under multiplication, with
div : 𝒦^× → Div ⊋ V, Prin := div(𝒦^×), and div φ = Σ_v div_v φ a sum of local divisors whose local intersection numbers
with graph classes are the PROVED local terms I_v (1/|1−u|_p at p, Burnol/Lévy at ∞). It must satisfy:

- **(H1) Product formula on the legs.** For every φ ∈ 𝒦^× and every graph class Γ ∈ V, Σ_v I_v(div φ, Γ) = 0. In
  particular deg_{f₁} div φ = deg_{f₂} div φ = 0. In FF this is Weil reciprocity: deg(div φ|_Γ) = 0. Over Q, the
  restriction of φ to each graph Γ_λ ≅ (one leg) must be an element of Q^× up to units, so that Σ_v log|·|_v = 0. This
  gives `deg_prin` and `compat`.
- **(H2) Section spaces from local conditions.** h⁰(D) := Dim{φ ∈ 𝒦 : div_v φ + D_v ≥ 0 at every v}, a type-II
  dimension, where "≥ 0" means nonnegative local multiplicities. This gives `eff`, with "effective" defined locally,
  and `domain` (a section times a section is a section).
- **(H3) The leading Riemann-Roch inequality** (the only source of the sign). For D ∈ V₀ in a window,
  h⁰(nD) + h⁰(K − nD) ≥ ½n²·B(D,D) − o(n²), with B = −Σ_v I_v + (diagonal constant), i.e. B = −c·Weil.

Then (H1)+(H2)+(H3) give an `RRWindow` for each window, and `rh_of_rr_windows` gives RH (kernel-checked implication).

### 3.3 Classification (a/b/c) and FF values

| piece | over Q | FF true (G2_F5) | FF fakes | classification |
|---|---|---|---|---|
| (K) canonical constant, ψ-independence (product formula) | PROVED (elementary; all local constants at finite p vanish for standard ψ, the rest is Φ(0) at ∞, moved between places by log\|a\|_v) | Δ² = −2 | identical for FK2-FK4 (−2); FK1, FK5: 0 | **(a)**, strictly weaker than RH; **blind** to sign, positions and twists |
| (F) fibre degrees / hyperbolic plane | PROVED (pole form signature (1,1), §2.2) | (1,1) | same | **(a)**, blind |
| (E) effectivity: local multiplicities real and ≥ 0 (Λ ≥ 0; loc₀ > 0; i_G > 0) | PROVED for ζ (mod (L)); fails for DH and for twists | a_d ≥ 0, integral | FK1, FK2, FK3 fail; **FK4, FK5 pass and violate RH** | **(a)**, strictly weaker than RH and testable (passes G5, filters DH), but **not sufficient** even with the functional equation (FK5) |
| (H1)+(H2)+(H3) with 𝒦 = constants (Q ⊗ Q = Q; CC's square has only constant global sections, gate 8 §2a) | h⁰ is bounded, so (H3) as n → ∞ says B(D,D) ≤ 0 on V₀ | holds | FK1, FK2, FK4, FK5 fail (λ_max > 0); FK3 holds | **(b)**, RH-equivalent: this is `collapse` / Lemma B |
| (H1)+(H2)+(H3) with nontrivial 𝒦 on Div ⊋ V | no candidate 𝒦: no Cartier divisors, Prin or H⁰ on any square of Spec Z (gate 8 table; g6_transport row 1b) | F_q(C×C) | no surface exists | **(c)**, ill-posed until a square with nonconstant global functions is constructed |

**Answer to "strictly weaker, RH-equivalent, or ill-posed".** Of the pieces of the obligation, the ones strictly weaker
than RH, (K), (F) and (E), are already proved for ζ and do not suffice. FK5 shows that even together with the
functional equation they leave the Hodge index open in FF. The one that suffices, (H3) with (H1)-(H2), is RH-equivalent
when 𝒦 is trivial, and ill-posed otherwise. There is no intermediate datum on V. Any datum that lives on V with h⁰
determined by V is caught by `collapse`.

**Over Q.** FK5 has no literal counterpart, because Hamburger's theorem makes ζ the unique degree-1 Dirichlet series
with its functional equation (UNVERIFIED citation, from memory). The FF lesson is structural: no proof can run on
(K)+(F)+(E) plus the functional equation alone in a setting where non-RH objects share those data. The proof of the
sign must consume a global datum, and in Weil's proof that datum is 𝒦 = F_q(S) (CONJECTURED as a guide, not a theorem
over Q).

## 4. Sharpened obstruction (what B adds to T1-T4 and G1-G5)

1. **T1.** In FF the two legs' diagonal is the weight (scalar q on cycles). After normalisation the Gram is a function
   of one ratio, and the second leg contributes only the second fibre degree (§1.1, PROVED). A Q two-leg object
   therefore gains nothing from the second leg at the level of the Gram on graph classes. Its value has to come from
   **more divisors (Div ⊋ V) and more global functions (𝒦)**, not from the pairing.
2. **T2 / T4.** The pairing on V is derived from proved local terms: the p-adic Lefschetz term, the unit-shell conductor
   matrix and the archimedean Lévy form. It reproduces Weil's Gram to 1e−14 without inserting zeros (COMPUTED). The
   only non-local input is the diagonal constant, which sits at ∞ and is cited to gate 10. **T2 is met on V**, but B on
   V is Weil's form by construction, so G1/`collapse` applies the moment one asks for a sign on V.
3. **T3 / G5.**
   - **Spectral data.** The signature and spectrum of every local Gram, and of the whole finite part on discrete labels,
     are twist-invariant (Lemma T). No local sign can pass G5.
   - **Entry-level positivity** (E) does pass G5, but it is not sufficient (FK5).
   - **What remains.** Twist-sensitivity needs label collisions between places. FF has them through the degree map;
     over Q they come only from the archimedean leg: the real label line R₊^× and G_∞.
   - **So the gluing must be done at ∞.** (H1)'s product formula on each graph must relate the archimedean term to all
     finite places at once. This is the same place where gate 9 and LY-1 located the phase.
4. **The precise missing object (T3).** It is a group 𝒦 of global functions on a square, whose divisors restrict to
   principal divisors on each leg (H1) and whose section counts grow like ½n²B (H3). Without 𝒦, RR-□ is either RH
   (trivial 𝒦) or undefined. B found no candidate 𝒦, and §3.3 records why the known squares give 𝒦 = constants.

**Gate-0 input from B.** The GO clause "a gluing obligation strictly weaker than RH that is testable" is **not met**.
The strictly weaker testable pieces, (K), (F) and (E), are discharged for ζ and are provably insufficient in the FF
template (FK5). The sufficient piece (H) is RH-equivalent or ill-posed. Recorded as the sharpened obstruction above.
conjecture1_proved = False.

## 6. Gate 10 folded in (added 2026-10-13, after the team lead relayed gate 10's verdict)

Source: ASSESSMENT §15 and `gate10/g10_*.md` (read-only; CITED, AI work of session 23, not reviewed).
Gate 10 says no: an archimedean-end term cannot see n^{−iγ}. It found the following.
- **Bohr-torus split.** The k = 0 (twist-average) mode of the Weil distribution is exactly arch + poles, which is the end
  term. The k ≠ 0 modes are exactly the prime-power terms.
- **No sign.** The twist average is indefinite.
- **What would be new.** U(1) coefficients on loops through the corners where the end meets the prime orbits, plus a
  positivity that singles out the Hecke graph {θ = τℓ}.

### 6.1 Dictionary with §2-§3 (PROVED, elementary)

| gate 10 | this memo |
|---|---|
| k = 0 mode = arch + poles = end | (K) + (F) + G_∞: the twist-invariant pieces of §3.3 |
| k ≠ 0 modes = prime terms | the local Grams G_p (§2.2), whose spectra are individually twist-invariant (Lemma T(i)) but whose entries carry the phases |
| the end sees only Kronecker-line twists θ_p = τ log p | Lemma T(iv): a twist is a symmetry of the smeared label line R iff it extends to a continuous character, i.e. θ_p = τ log p |
| corner holonomy: the two lifts of p^{−m} differ by e^{im(θ_p − τ log p)} | **(H1) with U(1) coefficients:** ∏_v \|f\|_v^{iθ_v} = 1 for all f ∈ Q^× ⇔ θ_p ≡ τ log p (mod 2π) with τ = −θ_∞ (take f = p) |
| FF: no end; the term in the end's role is (2g−2) log q + conductors | (K): Δ² = −deg K_C (§1.3) |

COMPUTED (`b5_gate10_fold.py`, `out/b5_gate10_fold.txt`):
- **Window B.** The Monte-Carlo average of Weil^θ over 400 random θ equals P + G_∞ to 2.2e−2, consistent with the
  1/√400 sampling error. On V₀ the k = 0 mode has spectrum [−1.85, +0.91], so it is indefinite. Gate 10's family gave
  −0.752 for the same object.
- **(H1)^θ selection.** On the Hecke graph the defect is 0. At a random θ it is 2.0. This is a check of an identity, not
  evidence.

### 6.2 Can the obligation be phrased in gate 10's form? Yes, and the phrasing splits it.

- **The U(1) corner datum is the product formula with unitary coefficients, (H1)^θ.** It selects exactly the Hecke graph
  {θ_p = τ log p} (PROVED above). It is an identity: free, sign-free, and strictly weaker than RH (a). **Gate 10's
  "U(1) coefficients on corner loops" are therefore not a new ingredient.** Any square whose global functions restrict
  to Q^× on each leg (my (H1)) already carries them, and they decide which twists are geometric, not which forms are
  positive. In FF the same identity selects the degree twists, which are the exact symmetries of §1.5.
- **"A positivity singling out the Hecke graph" has two halves, which must be kept apart:**
  - **(X) Exclusion off the graph.** W^θ is not PSD for θ off the graph. A partial result is PROVED by averaging:
    E_θ W^θ = (k = 0 mode), which is indefinite on V₀ (COMPUTED here and by gate 10). So W^θ fails on a set of θ of
    positive Haar measure. Failure at every off-graph θ is CONJECTURED (40/40 and 4000/4000 random draws fail).
    (X) is strictly weaker than RH, since it says nothing at θ = 0. It is testable, and it is useless for RH.
  - **(Y) Positivity on the graph.** At τ = 0 this is Weil positivity on V₀. If the form is Weil's, as `hdiag` requires,
    (Y) is RH by `collapse` (b). It becomes non-circular only if the positive form is derived from section counts of a
    nontrivial 𝒦 (H2-H3). That is ill-posed today (c).

### 6.3 A sign asymmetry between FF and Q (COMPUTED; PROVED for FF)

In FF the twist average of the graph form on V₀ is exactly (2−2g)·I. This is the k = 0 mode, the term in the end's
role, and the k ≠ 0 modes average to 0. For g ≥ 1 it is ≤ 0, which **already has the Hodge-index sign**. Over Q the
k = 0 mode is indefinite: its negative band |t| < 6.29 is the archimedean band of gate 3.

So over F_q the k ≠ 0 (prime) modes only need *not to destroy* a sign that the end already supplies. On the Hecke graph
they don't, because of RR on C×C. Off the graph they do, as in §1.5. Over Q the k ≠ 0 modes must *create* the sign on
the low band, and only on the Hecke graph.

The positivity Q needs is therefore cross-modal: it couples the archimedean band to the prime terms along
{θ = τℓ}. Neither the end (k = 0, gate 10) nor any local Gram (k ≠ 0 taken one prime at a time, Lemma T) can supply
it. This sharpens §4.3: the gluing must be done at ∞ *and* must correlate the end with the prime modes. In the FF
template that correlation is supplied by 𝒦 = F_q(C×C) through Riemann-Roch, not by any corner term.

### 6.4 Updated verdict

- **Expressible in gate 10's form.** The obligation can be written as "U(1) corner coefficients plus a Hecke-graph
  positivity".
- **The U(1) part** is the twisted product formula. It is PROVED and strictly weaker than RH, but it is a selection rule,
  not a sign.
- **The positivity part** splits into (X) and (Y).
  - (X), exclusion off the graph, is strictly weaker than RH, partly PROVED (on positive measure) and otherwise
    CONJECTURED. It does not imply RH.
  - (Y), positivity on the graph, is RH-equivalent when posed on V (collapse) and ill-posed without a nontrivial 𝒦.
- **Gate 0.** No piece is both strictly weaker than RH and sufficient. B's gate-0 input is unchanged: NO-GO for the
  GO clause. The sharpened obstruction now reads as follows. The missing datum is 𝒦, global functions on a square of
  Spec Z. They must restrict to Q^× on each leg (which yields gate 10's corner U(1) data for free), and their section
  counts must make the end and the prime modes jointly positive on the Hecke graph. conjecture1_proved = False.

## 5. Reproduce

Everything runs with `[local engine dir]/venv/bin/python` in this directory. Every script pins its BLAS threads to 1 before
importing numpy.

| script | task | runtime | output |
|---|---|---|---|
| `common_ff.py` | the objects: G2_F5, FK1-FK4 (gate6 / e9 definitions), FK5 (new); exact N_k and a_d | — | — |
| `b1_ff_model.py` | §1: brute-force counts over F_{5^k}, the Γ_{a,b} Gram, local decomposition, the objects table, FF twists | < 1 s | `out/b1_ff_model.txt`, `out/b1_rows.json` |
| `b2_q_local.py` | §2.1-2.2: local Grams over Q, the explicit-formula check against 60 zeros, twists, discrete labels | ~ 11 s | `out/b2_q_local.txt`, `out/b2_results.json` |
| `b3_twist_labels.py` | §2.3: finite part alone versus labels, small-θ scaling | ~ 10 s | `out/b3_twist_labels.txt` |
| `b4_unit_shell.py` | §2.2: the unit-shell Gram, with eigenvalues A − \|G\|f(χ) | < 1 s | `out/b4_unit_shell.txt` |
| `b5_gate10_fold.py` | §6: the twist average versus the k = 0 mode (Q and FF), and the selection by the U(1) product formula | ~ 20 s | `out/b5_gate10_fold.txt` |

No Lean was run and no git operations were made: the Lean files were read with `git show` only. Nothing was written
outside `twoleg/B/`.
