# B. The similitude polarization: the sign from the scaling direction

2026-10-13. SCALE-1, agent B (`similitude-model`). AI work, not reviewed. `conjecture1_proved = False`. RH for curves is
Weil's theorem; nothing here is progress on RH for ζ. Scripts and outputs are in `scale1/B/`: `ffcount.py`,
`rosati.py`, `suspension.py`, `band.py`, and `out/*.json`. Run them with `[local engine dir]/venv/bin/python`, BLAS pinned.

**Summary (6 lines).**
1. Over F_q the similitude form is explicit. On the Frobenius suspension, ⟨x,y⟩ = (1/ℓ)∫₀^ℓ e^{−u}h₀(x(u),y(u))du satisfies ⟨φ^t x, φ^t y⟩ = e^t⟨x,y⟩ exactly, and that forces Re s = ½. COMPUTED on E/F₅ and a genus-2 curve over F₅.
2. The similitude identity and the Lefschetz trace identity hold for every fake. Positivity alone sees positions. It is Rosati positivity, which equals −(primitive graph form) exactly, and comes from Θ ample plus RR on J, which is the same as f₁ + f₂ ample plus RR on C × C.
3. Fakes: Carlitz/Galois graphs have multiplier 1 (positive, contentless). FK3 passes positivity and fails effectivity. 764 off-circle integer Euler products fail positivity. The Euler product sits in effectivity (S4), which is independent of positivity.
4. ℚ-target SP (stated in RRSquare vocabulary): SP ⇒ RH in one line, since Tr U(g)U(g)* = Weil's form. RH ⇒ SP via ℓ²(zeros). So SP ⇔ RR-□ ⇔ RH as statements, and SP is RR-□'s conclusion in GNS form.
5. Band: Φ = 2ϑ′ < 0 on |t| < r₀ = 6.2898 gives n₋ = 4, 8, 12 at L = 1, 2, 3, against n₋ = 1 for the F_q analogue. SP forbids a positive archimedean factor, but adds nothing to Weil about how the primes cancel the band.
6. **Gate 0 for B: NO-GO.** SP is equivalent to RH, the d → 0 rung of gate 5's ladder, so it can only RECORD RH. Its non-circular realisations are exactly RR-□ or Deninger's programme. Obstruction in §4.

Labels: PROVED (argument given or standard with citation), COMPUTED (script), CITED (with reference; UNVERIFIED unless I
read it), CONJECTURED, SPECULATIVE.

## 1. The function-field model

Notation follows gate 6. C/F_q has genus g and ℓ = log q. The α_j are the Frobenius eigenvalues on H¹ and
s_k = Σ_j α_j^k. N_k = q^k + 1 − s_k, and N₀ = Δ² = 2 − 2g.

### 1.1 Weil's second proof: Rosati similitude

**Statement (CITED: Weil 1948; Mumford, *Abelian Varieties*, §21 Thm 1; from memory, UNVERIFIED).** Let J be the
Jacobian with its principal polarisation Θ, and let ′ be the Rosati involution on End⁰(J) = End(J) ⊗ ℚ. Then:
- ′ is positive: Tr(ξξ′) > 0 for ξ ≠ 0, where Tr is the trace on H¹ (degree 2g);
- Frobenius satisfies FF′ = q, because F is purely inseparable of degree q^g and F*Θ ≡ qΘ.

**Derivation of |α| = √q (PROVED, standard).**
1. ℚ[F] is ′-stable, because F′ = qF^{−1} ∈ ℚ[F].
2. A positive involution on a commutative algebra makes it reduced. A nilpotent x would give nilpotent xx′ with
   Tr(xx′) = 0. So F is semisimple.
3. Then ℚ[F] ⊗ ℝ ≅ ℝ^a × ℂ^b, and ′ is an ℝ-algebra involution with Tr(ξξ′) > 0. It cannot swap factors, since a
   swap gives Tr(xx′) = 0 for x supported on one factor. On a ℂ factor it cannot be the identity, since Tr(i·i) < 0.
   So ′ is complex conjugation in every embedding.
4. Hence α_j ᾱ_j = q.

**The canonical similitude-polarized space.** Take ℚ[F] ⊗ ℂ with ⟨ξ, η⟩ = Tr(ξη′). Left multiplication by F is a
similitude: ⟨Fξ, Fη⟩ = Tr(Fξη′F′) = q⟨ξ, η⟩. Positivity plus similitude makes F/√q unitary, which gives the same
conclusion.

**Exact dictionary with gate 6 (COMPUTED, `rosati.py` R1).** On the basis F^i the Rosati Gram is
G[i, j] = Tr(F^i (F^j)′) = q^{min(i,j)} s_{|i−j|}, which is an integer matrix. It equals **minus the primitive
Frobenius-graph intersection form**, −⟨Γ′_i, Γ′_j⟩ = q^i + q^j − q^{min}N_{|i−j|}, entry by entry, on all 22 integer
curves: gate 6's 20 plus the two below. Rosati positivity on ℚ[F] is therefore literally the Hodge index on the graph
span, which is literally Weil's Toeplitz positivity (g6 Lemma A).

**Where the sign is not (COMPUTED, R2).** In the companion-matrix model of H¹, solving CᵀEC = qE gives a family of
alternating similitude forms E of dimension g. It exists for **every** P with the functional equation, curve or fake.
This is Poincaré duality, and it gives only the pairing α ↔ q/α. The E-adjoint trace form Tr(XX^†) has these
signatures:
- on all of M_{2g}(ℚ) it has split signature (2,2), (8,8), (18,18), (32,32) for g = 1, …, 4;
- on ℚ[F] it is (2g, 0) for every curve with distinct eigenvalues ((2, 0, 2) for the repeated-eigenvalue G2_F7_rep);
- on ℚ[F] it is (1, 1) for FK1, (2, 2) for FK2 and (1, 1) for EMPTY_q2.

The alternating similitude is free. The sign lives only on the subalgebra cut out by the geometry, End⁰(J) ⊃ ℚ[F].

### 1.2 Deninger's suspension, made explicit

Let V = H¹ ⊗ ℂ (dimension 2g), with F semisimple with eigenvalues α_j. Define:
- **the space:** H = {x : ℝ → V smooth, x(t + ℓ) = F x(t)}, the sections over the mapping torus ℝ ×_ℤ V;
- **the flow:** (φ^t x)(u) = x(u + t), with generator Θ = d/dt;
- **the eigenfunctions:** x = e^{st}v with Fv = q^s v, that is
  s_{jk} = log(α_j)/ℓ + 2πik/ℓ, exactly the zeros of ζ_C.

**The form (PROVED).** Let h₀ be a positive-definite Hermitian form on V with h₀(Fv, Fw) = q h₀(v, w). One exists iff F
is semisimple with all |α_j| = √q: take the eigenvectors orthonormal. Conversely, F/√q unitary forces both. §1.1
supplies it. Set

  ⟨x, y⟩ := (1/ℓ) ∫₀^ℓ e^{−u} h₀(x(u), y(u)) du.

The integrand is ℓ-periodic, because h₀(x(u+ℓ), y(u+ℓ)) = h₀(Fx(u), Fy(u)) = e^ℓ h₀(x(u), y(u)). So the integral over
[t, t + ℓ] equals the integral over [0, ℓ], and

  **⟨φ^t x, φ^t y⟩ = e^t ⟨x, y⟩ for all t ∈ ℝ.**

The eigenfunctions are orthogonal, and H ≅ V ⊗ L²(ℝ/ℓℤ) is infinite-dimensional.

**Spectrum (PROVED).** If Θx = sx with x ≠ 0, then (s + s̄)‖x‖² = d/dt‖φ^t x‖² at t = 0, which equals ‖x‖². So
Re s = ½. Equivalently, e^{−t/2}φ^t is a unitary group, so Θ − ½ is skew-adjoint. For weight w, a form scaled by e^{wt}
puts the spectrum on Re s = w/2. That gives H⁰ at Re 0 and H² at Re 1, the poles. (This is Deninger's requirement on a
"Hodge-type" pairing: CITED, Deninger, ICM 1998, Doc. Math. Extra Vol. I; from memory, UNVERIFIED.)

**Trace (Lefschetz) identity (PROVED, by Poisson summation).** For f with fast decay,
Tr φ(f)|_{H¹} = Σ_{j,k} f̂(s_{jk}), with f̂(s) = ∫f(t)e^{st}dt. This equals

  ℓ Σ_{n∈ℤ} f(nℓ) Tr(F^n) = ℓ Σ_n f(nℓ)(1 + q^n − N_n)   for n ≥ 1,

the Lefschetz/explicit-formula side, with the n = 0 term 2g = 2 − Δ².

### 1.3 Explicit curves (COMPUTED: `ffcount.py` brute force in F_{5^k}, then `suspension.py`)

**Point counts and Frobenius eigenvalues.**

| curve | N₁, N₂, N₃, N₄ (brute force) | P(T) | α_j | |α_j|² |
|---|---|---|---|---|
| E: y² = x³ + x + 1 over F₅ (g = 1) | 9, 27, 108, 675 | 1 + 3T + 5T² | −1.5 ± 1.658312i | 5 (exact) |
| C₂: y² = x⁵ + x³ + 3x + 2 over F₅ (g = 2) | 3, 31, 117, 619 | 1 − 3T + 7T² − 15T³ + 25T⁴ | 1.895644 ± 1.185974i, −0.395644 ± 2.200788i | 5 (to 1e−41) |

P was recovered from N₁, …, N_g. The remaining counts were held out and matched (C₂'s counts agree with
`RRSquareFF.lean`).

**Suspension checks.** The model uses a random basis W: F = W diag(α) W^{−1} and h₀ = (W^{−1})*W^{−1}.

| object | ‖F*h₀F − q h₀‖ | Re s_j | ⟨φ^t x, φ^t x⟩/(e^t⟨x,x⟩) at t = 0.37, 1.9, −2.3 | trace: spectral vs Lefschetz |
|---|---|---|---|---|
| E/F₅ | 6e−31 | ½, ½ | 1, 1, 1 | 3.060185524261 = 3.060185524261 |
| C₂/F₅ | 7e−31 | ½ ×4 | 1, 1, 1 | 6.596436299112 = 6.596436299112 |
| FK3 (on circle, N₁ = −1) | 2e−31 | ½ ×4 | 1, 1, 1 | 4.890838944658 = same |
| FK2 (off circle) | 1.8 | 0.973, 0.027 | 1.364, 4.448, 2.533 | 6.328967474490 = same |
| EMPTY_q2 (P = (1−T)(1−2T), Z = 1) | 0.90 | 1, 0 | 1.121, 3.769, 3.687 | 3.304564087023 = same |

**Positivity checks.** U(G) = ∫G(t)e^{−t/2}φ^t dt and G = Σ_m b_m ψ(t − mℓ), and Tr U(G)U(G)* is evaluated on both sides.
- For the curves it is ≥ 0: 1.09908658 for a random b on C₂, and 0 at the Toeplitz kernel vector.
- For FK2 at the bottom Toeplitz eigenvector (λ_min = −4.93) it is −0.7685909698 on both sides.
- For EMPTY_q2 it is −0.04914 on both sides (they differ by 7e−10, the narrow-bump overlap).

**Semisimplicity matters (PROVED).** The companion-matrix model of FK3, P = (1 − 2T + 2T²)², is a Jordan block, so
‖F^n v‖ ~ n q^{n/2} and no positive similitude form exists although every |α| = √q (a first run with that model showed
the ratio drifting from 1). Rosati positivity supplies semisimplicity (§1.1, step 2).

### 1.4 The arithmetic input that makes the form positive

The input is one ample class plus one Riemann-Roch theorem, used on either of two varieties.

**Route J (Weil's second proof; CITED: Mumford §§16, 21, from memory, UNVERIFIED in constants).**
- Mumford's formula: Tr(ξξ′) = (2g/Θ^g)·(Θ^{g−1}·ξ*Θ).
- Its proof uses **Riemann-Roch on J**: χ(L) = L^g/g! and deg φ_L = χ(L)². This converts the trace into an
  intersection number.
- Positivity is then **ampleness of Θ**. For ξ ≠ 0, ξ*Θ is a nonzero nef class, so its intersection with Θ^{g−1} is
  positive.

**Route C × C (Grothendieck, Mattuck-Tate; gate 6 §2).**
- Riemann-Roch on the surface turns D² > 0 into an effective multiple of ±D.
- **Ampleness of f₁ + f₂** then forbids degree 0.

**They are the same inequality (PROVED; R1 exact).** Under NS(C×C) ⊗ ℚ = ℚf₁ ⊕ ℚf₂ ⊕ End⁰(J), the primitive
intersection form is D′·E′ = −Tr(ξ_D ξ_E′), with ′ = transpose of correspondences (CITED: Weil 1948, from memory). R1
checks it exactly on graph classes. So "Rosati positive" equals "Hodge index on primitive NS(C×C)".

**Bridge between the two ample classes (CITED: classical, from memory, UNVERIFIED; consistency COMPUTED, R6).** For the
difference map δ: C × C → J, δ*Θ ≡ (g−1)(f₁ + f₂) + Δ. On C₂/F₅ this gives:
- H_Θ² = 4 = 2g(g−1), matching the degree-2 surjection C × C → J for g = 2;
- H_Θ·Δ = 0, because the diagonal is contracted;
- on span{f₁, f₂, Γ₀..Γ₄} the full inertia is (1, 5, 1), and the primitive inertia is (0, 5, 2) for H = δ*Θ and for
  H = f₁ + f₂ alike.

δ*Θ is nef and big, but not ample. The Hodge index does not care which class with H² > 0 is used.

**Relation to gate 6's "ampleness of f₁ + f₂ via RR".** It is the same input, seen on the surface instead of on the
Jacobian. Gate 6's sentence "the sign comes from one ingredient" therefore holds in both of Weil's proofs. The ample
class differs: f₁ + f₂ on C × C, or Θ on J, linked by δ*Θ. The Riemann-Roch theorem differs: on the surface, or on the
abelian variety. The logical role is the same. **One difference matters for ℚ.** Route J needs no "sections ⇒
effective" step, only χ(L) as a polynomial and positivity of intersections with an ample class. Gate 6's Bost filter
(theta-type h⁰ never vanishes, so it cannot serve RR-□'s effectivity axiom) does not obviously apply to Route J
(SPECULATIVE; see §4).

### 1.5 What is free and what is not (PROVED from §§1.1-1.3)

| ingredient | holds for | content |
|---|---|---|
| (S1) H ⊗ L²(circle) with the flow and the graded weights | any P | bookkeeping |
| (S2a) similitude identity for an *alternating* form (Poincaré duality) | any P with the functional equation | the functional equation |
| (S3) trace identity Tr φ(f) = Lefschetz side | any P (Poisson summation) | identity, position-blind |
| (S2b) **positive Hermitian** similitude form | exactly the semisimple P with all |α| = √q | **RH for C**: the only position-sensitive axiom |
| (S4) effectivity: N_n = Σ_{d∣n} d·π_d with π_d ∈ ℤ_{≥0} | closed-orbit structure (Euler product) | independent of S2b (§2) |

## 2. Fakes: which axiom each one violates

Computed with `rosati.py` (R3, R4, R5) and `suspension.py`. S2b means a positive-definite Hermitian similitude form
exists. The minimal Krein index is the number of negative squares forced on any Hermitian similitude form.

| object | S2b (positive similitude) | min Krein index | S3 trace identity | S4 effectivity / Euler |
|---|---|---|---|---|
| 22 curves (gate 6's 20, E/F₅, C₂/F₅) | yes | 0 | yes | yes (π_d ∈ ℤ_{≥0}, d ≤ 24) |
| FK1 (q = 2, α = −1, −2) | **no** | 1 | yes | **no** (π₂ < 0) |
| FK2 (off-circle quadruple) | **no** | 2 | yes | **no** (N₁ = −3) |
| FK3 (on circle, N₁ = −1) | yes (semisimple model) | 0 | yes | **no** (π₁ = N₁ = −1) |
| FK4 (β = 0.85, float) | **no** | 2 | yes | **no** (non-integral) |
| DH1, DH2, DH3 (function-field DH, gate 1) | **no** | 2, 2, 1 | yes | **no** (non-integral π_d; DH3 also π₂ < 0) |
| EMPTY_q2 (Z(T) = 1, α = 1, 2) | **no** | 1 | yes | **yes** (π_d = 0) |
| 764 integer P with functional equation, off circle, g ≤ 2, q ≤ 7 (e.g. q = 3, P = 1 − 3T + 9T² − 9T³ + 9T⁴, N = 1, 19, 55, 91) | **no** | ≥ 1 | yes | **yes** for d ≤ 40 |

**Krein index (PROVED).** An off-circle α can be paired only with q/ᾱ ≠ α. That pairing is a hyperbolic 2 × 2 block, so
the minimal Krein index is half the number of off-circle eigenvalues. This is the similitude form of e9's Krein-Langer
count and of gate 6's "one positive primitive direction per off-line pair".

**e9's Carlitz / positions-filter fakes violate the multiplier (PROVED).**
- A Galois automorphism σ of X_P is an automorphism of the polarised Jacobian, so σ′ = σ^{−1}. Its Rosati multiplier
  is σσ′ = 1, not q.
- Rosati positivity on ℤ[G] ⊂ End(J) is exactly e9's form Σ_χ d_χ|a^{(χ)}|² ≥ 0. So the Carlitz construction **is**
  a Rosati similitude structure, positive, but with trivial multiplier.
- Positivity then gives |eigenvalue| = 1, which roots of unity satisfy anyway. Its trace identity counts the d_χ and
  never weights a prime (FUNCFIELD_FILTER §3).
- Violated axiom: **the acting element must have multiplier e^{t} ≠ 1**. It must be the degree / scaling direction:
  F, the degree-averaged Hecke operator, or φ^t over ℚ. A finite-order group always has an invariant positive form by
  averaging, so the positivity is contentless.
- The same diagnosis covers Q2's discrete {Ψ(n)} family over ℚ.

**Gate 6's on-circle fake FK3 passes S2b and S3, and fails only S4.** With P = (1 − 2T + 2T²)²:
- it passes Hodge index (gate 6) and RR-□ (`RRSquareFF.FK3_model`);
- in similitude terms it passes S2b and S3;
- what fails is effectivity, π₁ = N₁ = −1 < 0.

**Function-field DH fails twice over.** It fails S2b, through its off-line zeros, and S4, because its π_d are not
integers: DH is a non-eigen mixture of L(χ) and L(χ̄).

**Which axiom carries the Euler product (PROVED by the table).** It is **S4**, effectivity of the fixed-point side.
- Over F_q: Lefschetz numbers N_n = Σ_{d∣n} dπ_d with π_d ≥ 0 integers (closed orbits). This is
  Z = ∏(1 − T^d)^{−π_d}, i.e. Hecke multiplicativity through the degree-averaged Hecke operator F^m.
- Over ℚ: the prime-side weights Λ(n) ≥ 0, supported on prime powers.

S4 and S2b are logically independent:
- FK3 has S2b without S4;
- EMPTY_q2 and the 764 off-circle integer Euler products have S4 (to d ≤ 40) without S2b.

S4 is not used in "S2b + S3 ⇒ RH". It is used only to exclude DH-type objects *at construction time*, consistent with
gates 4-7 ("DH falls out at construction time").

## 3. The ℚ-target: the similitude polarization axiom set (SP)

### 3.1 Statement in RRSquare vocabulary

This is a Lean-style statement written for comparison. It has **not** been compiled; no Lean was run. It uses the
vocabulary of `RRSquare.lean` and `RRSquareLink.lean` (`WeilForm.weilForm`, `autocorr`, `PoleFree`, the window space
`V`, `B`, `f`, `τ`).

```
structure SimPol where
  H        : Type*   [InnerProductSpace ℂ H] [CompleteSpace H]   -- complex Hilbert space: positivity is built in
  φ        : ℝ → H →L[ℂ] H                                       -- the scaling flow, a strongly continuous group
  simil    : ∀ t x y, ⟪φ t x, φ t y⟫ = Real.exp t * ⟪x, y⟫        -- weight-1 similitude
  U        : (ℝ → ℂ) → H →L[ℂ] H                                 -- U g = ∫ g(t) e^{-t/2} φ t dt
  U_hs     : ∀ g ∈ testSpace, IsHilbertSchmidt (U g)
  lefschetz: ∀ g ∈ testSpace,                                    -- trace axiom on H¹ (H⁰, H² = pole slots)
      (weilForm (autocorr g)).re = ‖U g‖_HS ^ 2
  effective: ∀ x > 0, primeWeight x ≥ 0 ∧ supported on {k log p}  -- S4: closed-orbit form of the fixed-point side
```

The window form, matched to `RRSquareLink`: B v v = −c‖U(τ v)‖²_HS on `PoleFree` tests. The pole part
2Re ĝ(i/2)·conj ĝ(−i/2) lives on H⁰ ⊕ H², of weights 0 and 2. It vanishes on `PoleFree`, which is RR-□'s `deg_ι` /
`hpole`.

`lefschetz` is the Weil explicit formula read as a trace. In the unitary normalisation,

  Σ_γ ĥ(γ) = ĥ(i/2) + ĥ(−i/2) − Σ_n Λ(n)n^{−½}(h(log n) + h(−log n)) + (1/2π)∫ĥ(r)Φ(r)dr,

with Φ(r) = Re ψ(¼ + ir/2) − log π. This is COMPUTED (`band.py` B2): with a Gaussian of width 0.25, the zero side and
the right side agree to 15 digits, 0.002436624856583, using 40 zeros and n < 400.

### 3.2 (i) SP implies RH (PROVED)

For pole-free g, `lefschetz` gives Re weilForm(autocorr g) = ‖U g‖²_HS ≥ 0. Over all windows this is Weil positivity on
pole-free tests. Then `RvMBridgePF.weil_positivity_poleFree_implies_rh` (PR #712, kernel-checked) gives Mathlib's RH.

Equivalently: e^{−t/2}φ^t is unitary, its spectral measure is positive (Stone), and the trace identity makes that
measure the zero measure. S4 is not used.

### 3.3 Collapse: RH implies SP (PROVED)

Assume RH. Set H = ℓ²(zeros with multiplicity), φ^t e_ρ = e^{ρt}e_ρ, and (U g)e_ρ = ĝ(γ_ρ)e_ρ.
- **Similitude:** ⟨φ^t e_ρ, φ^t e_ρ⟩ = e^{2 Re ρ · t} = e^t, exactly because Re ρ = ½.
- **Hilbert-Schmidt:** for g ∈ C_c^∞, Σ|ĝ(γ)|² < ∞, since ĝ decays faster than any power and N(T) ~ T log T.
- **`lefschetz`:** this is the explicit formula.
- **`effective`:** Λ ≥ 0.

So `Nonempty SimPol ↔ RH`. The analogue of `RRSquare.collapse` holds, and the model is built from the zeros.
A second model avoids enumerating zeros: GNS on test functions under ⟨g₁, g₂⟩ := W(g₁ ∗ g̃₂), with translation acting
by weight e^{t/2}. In that model `lefschetz` becomes a vector-state identity rather than a trace. It exists iff Weil's
form is positive, i.e. iff RH.

### 3.4 (ii) Relation to RR-□ (PROVED, combining kernel-checked Lean with §§3.2-3.3)

**As propositions they are equivalent.**
- SP ⇔ RH (§§3.2-3.3).
- RR-□ on every window ⇔ RH. The forward direction is `rh_of_rr_windows` (#712). The converse is
  `trivialModel` / `collapse` (#711), applied per window under RH.
- So SP ⇔ RR-□ ⇔ RH. Neither is strictly weaker than the other or than RH.

**As constructions, SP is RR-□'s conclusion, not its rival.**
- RR-□ ⇒ SP, with no zeros needed. A constructed RR-□ gives the Hodge index on each window (`hodge_index_of_domain`),
  hence Weil positivity, hence the GNS model of §3.3.
- SP ⇏ RR-□. The ℓ²(zeros) and GNS models carry no divisors, no `Prin`, no `h0`/`h1`, and no index identity.

**Field by field:**

| RR-□ field (`RRAxioms` / `Domain`) | SP counterpart |
|---|---|
| `deg`, `deg_ι`, `deg_prin` | the H⁰ ⊕ H² pole slots; pole-free ⇒ degree 0 (same) |
| `Prin`, `compat` | ker U: U g = 0 ⇒ weilForm = 0 (automatic) |
| `h0`, `h1`, `h0_nonneg`, `h1_nonneg`, `K`, `a`, `χ`, `rr` (index identity) | **none**: replaced by `lefschetz`, a *trace* identity on a *positive* space |
| `eff` (sections ⇒ effective of positive degree) | **none** needed for the sign; S4 is effectivity of the *fixed-point* side instead |
| `domain` / `bound` | **none**: positivity of H does their job |

This is gate 6's "Lefschetz gives step 3, Riemann-Roch gives step 6" made exact. SP asks Lefschetz to do Riemann-Roch's
job by placing the trace on a positive space. That is a one-line restatement of Weil positivity. RR-□ inserts an
intermediate identity whose sign comes from dimensions.

In the function field, SP versus RR-□ is "Route J versus Route C × C" (§1.4). Both are sufficient, they are
interderivable for curves, and Route J's positive H is downstream of an ample class.

**FK3 sits identically in both.** It passes both (`RRSquareFF.FK3_model`; §2) and fails only effectivity. So both
target sets need a separate effectivity axiom (S4 / "graph effectivity") to exclude it.

### 3.5 (iii) Gate 5's existence test: SP records RH (PROVED, with one CITED input)

**SP is the d → 0 rung of the gate-5 ladder (PROVED).** Relax the similitude to a one-sided growth bound,
‖φ^t x‖ ≤ e^{σt}‖x‖ for t ≥ 0, keeping positivity and the trace axiom on the dissipative part. That is a Lax-Phillips
system, which exists iff ξ has no zeros in Re s > σ (gate 5 §2.1). Two-sided equality at σ = ½ is SP. So SP is in the
de Branges / Lax-Phillips class, whose existence is equivalent to a zero-free statement (here, RH itself). As an
abstract structure it can only record RH.

**The difficulty is conserved between the two axioms.** SP has two non-trivial axioms, positivity + similitude (P) and
the trace axiom (T). Every known construction makes one of them free and the other equivalent to RH:

| construction | P | T |
|---|---|---|
| F_q: étale H¹ + Rosati | from Θ ample + RR on J (independent of T) | Grothendieck-Lefschetz (independent of P) |
| ℚ, Connes's L² of the adele class space with the module | **free** (L² norm; the module gives the weight e^t) | equivalent to RH (CITED: Connes, Selecta 1999, math/9811068, global trace formula ⇔ RH; from memory, UNVERIFIED — gate 3 read only Thm 4, finite S) |
| ℚ, semilocal (finite S) / Burnol conductor operators / g3 coupling | fails (divergent diagonal, 2 log Λ) | **free** for finite S (Connes Thm 4, read in full by gate 3's helper) |
| ℚ, Krein completion of test functions under Weil's form | equivalent to RH | **free** (definition) |
| Deninger's foliated space (leafwise L² Hodge theory, conformal flow) | free once the space exists | free once the space exists: the existence of the space is the open programme |

Only the function field has two independent sources. Over ℚ an SP passes the existence test only if both P and T come
from geometry independently. That is Deninger's programme, or (§1.4) a Route-J "Jacobian with an ample theta class" for
the scaling site. Neither exists.

Krein relaxations do not escape: the negative index equals the number of zeros right of the line (e9 Krein-Langer;
§2's minimal Krein index), which is 0 or ∞ over F_q.

### 3.6 The band condition

**Facts (COMPUTED, `band.py`).**
- **B1.** Φ(0) = ψ(¼) − log π = −5.3721834192 and r₀ = 6.2898359888. Φ = 2ϑ′ (Riemann-Siegel θ), checked to 1e−31. So
  the smooth zero density ϑ′/π is **negative** on |t| < r₀.
- **B3** (independent of gate 3; hat-function Galerkin, Sylvester inertia). The negative index of Q_∞ on C_c[−L, L] is
  2, 4, 8, 12 at L = ½, 1, 2, 3, against 2Lr₀/π = 2.00, 4.00, 8.01, 12.01. With the pole form it is 2, 3, 7, 11. This
  reproduces gate 3's table.
- **B4** (function-field contrast, C₂/F₅). The genus + pole form with primes removed has symbol c₀ = 2g = 4 and
  c_k = q^{k/2} + q^{−k/2}. It has exactly **one** negative square on 4, 8, 16 and 32 Frobenius slots: 2g·I plus a
  rank-two (1, 1) pole form.

**What the target must do.** In SP the H¹ spectral measure μ = Σ_γ δ_γ is positive. The trace axiom splits it as

  μ = Φ(t)dt/2π (archimedean, smooth) + pole terms − prime terms (oscillatory).

On |t| < r₀ the smooth part is negative, so the prime and pole terms must cancel it. On |t| < γ₁ = 14.13 they cancel it
**exactly**, since μ = 0 there. That much is a verified numerical fact (no zeros below 14.13), not RH. On a window of
half-width L this means the primes must lift ≈ 2Lr₀/π − 1 negative directions of (archimedean + poles). Over F_q only
the single pole direction needs lifting, because the genus diagonal 2g is positive. In curve terms, Φ(0) plays the role
of c₀ = 2g = 2 − Δ² (gate 3's "Δ² at ∞"). **Over ℚ the archimedean "genus density" is negative at low frequency.**

**What SP adds (PROVED).**
- **Constraint: no positive archimedean factor.** A positive H¹_∞ with a similitude flow whose trace is the archimedean
  term alone would make Φ(t)dt a positive measure. That is false on the band. A positive factor exists only after adding
  a constant ≥ |Φ(0)| (Beckner), which is gate 3's "H − Φ(0)" and the twistor shift. The prime part is not a positive
  factor either: e9's per-prime symbols are periodic and indefinite, and they enter with a minus sign. So SP cannot be a
  sum or product of local similitude-polarized pieces; its positivity must be global. Rosati on J is global in the same
  way: Θ lives on the Jacobian, not at a place.
- **No mechanism.** SP says nothing about *how* the primes fill the band beyond "the total is a positive measure".
  By Bochner/Stone that is exactly Weil's criterion. On the coupling, SP adds nothing to Weil. It adds only the
  structural constraint that the positivity cannot be assembled place by place, which gates 3 and 7 found separately
  ("every local-to-global variant reduces to Weil").

## 4. Verdict for Gate 0

**NO-GO for B as a target strictly weaker than RH.**

The precise obstruction:

1. **SP ⇔ RH** (§§3.2-3.3, PROVED). SP ⇒ RH is one line, Tr U(g)U(g)* = Weil's form ≥ 0, then PR #712. RH ⇒ SP via
   ℓ²(zeros) or GNS. SP is the d → 0 rung of the gate-5 ladder and fails the existence test in exactly the way de
   Branges / Lax-Phillips do: as an abstract structure it can only record RH.
2. **Over F_q the only position-sensitive axiom is positivity (S2b).** The similitude identity (Poincaré duality) and
   the trace identity (Lefschetz) hold for every fake with the functional equation (§§1.5, 2: COMPUTED on 30 objects).
   So the positions filter puts the entire sign into the positivity axiom. Its non-circular source is an ample class
   plus Riemann-Roch: Θ on J, or f₁ + f₂ on C × C, linked by δ*Θ = (g−1)(f₁ + f₂) + Δ. That is RR-□'s content.
3. **Relative to RR-□:** equivalent as a proposition, and its conclusion as a construction (RR-□ ⇒ SP, SP ⇏ RR-□). SP
   decomposes the sign less than RR-□ does.
4. **Euler product:** it sits in effectivity S4, which is independent of positivity in both directions (FK3; EMPTY_q2
   and 764 integer Euler products). Hecke multiplicativity therefore excludes DH only at construction time and plays no
   part in the implication.
5. **Band:** SP forbids a positive archimedean factor (Φ < 0 on |t| < 6.2898; n₋ ≈ 2Lr₀/π, against 1 over F_q). Beyond
   that it is silent on the prime coupling.

**One residual lead (SPECULATIVE, for the owner's judgement, not a GO).** Route J proves the same Hodge index from an
ample Θ and χ(L) = L^g/g! on a *group variety*. It has no "sections ⇒ effective" step, which is the step RR-□ finds
hardest over ℚ, and which Bost's theta filter blocks for theta-type dimensions. A "Jacobian of the scaling site with an
ample theta class and an RR polynomial χ" is therefore a formally different target from RR-□. Connes-Consani moved the
trace formula onto a Jacobian (arXiv:2602.15941, listing only via gate 6, UNVERIFIED). Whether that Jacobian carries a
polarization and a χ is unexamined. It would face the same collapse test (`collapse`-type triviality without a
construction) and the same band constraint (Θ cannot be place-local).

None of this is progress on RH. `conjecture1_proved = False`.

## Reproduce

Run from `scale1/B/` with `[local engine dir]/venv/bin/python`, BLAS pinned to one thread:

```
ffcount.py   (<1 s)  rosati.py (~20 s)  suspension.py (~50 s)  band.py (~4 s)
```

`rosati.py` and `suspension.py` import the gate-6 catalogue read-only from `gate6/ffdict/dictlib.py`,
which itself reads the gate-1 DH controls. Nothing outside `scale1/B/` was written. No Lean was built and no git was
used.

## Citations

- **Read in this task (repository):** `RRSquare.lean`, `RRSquareLink.lean`, `RRSquareFF.lean` (field and theorem names
  as quoted); gate 3, 4, 5 and 6 memos; ASSESSMENT §§7-13; e9 FUNCFIELD_FILTER and KREIN_POSITIONS_FILTER. Their own
  citation caveats apply.
- **Via gate memos:**
  - Connes math/9811068 Thm 4 (finite S): full text read by gate 3's helper.
  - Burnol math/9902080: abstract.
  - Beckner 1995: listing.
  - Deninger arXiv:2204.02714: listing.
  - Tate 1966, DOI 10.1007/bf01404549: Crossref.
  - Grothendieck 1958, DOI 10.1515/crll.1958.200.208: Crossref.
  - CC arXiv:2602.15941: listing.
- **From memory, UNVERIFIED:**
  - Weil 1948 (Rosati positivity; primitive intersection = −Tr(ξη′));
  - Mumford, *Abelian Varieties* §§16, 21 (Riemann-Roch on J; Tr(ξξ′) formula and positivity);
  - δ*Θ ≡ (g−1)(f₁ + f₂) + Δ (consistency checked numerically, R6);
  - Deninger, ICM 1998 (the e^{t}-scaled pairing on foliated cohomology);
  - Connes 1999's global "trace formula ⇔ RH" statement;
  - Stone's theorem; Bochner's theorem.
- **COMPUTED here:** the explicit formula in the stated normalisation (B2, 15 digits).
