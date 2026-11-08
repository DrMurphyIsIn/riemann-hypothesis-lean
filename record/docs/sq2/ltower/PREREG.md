# SQ-2 track ltower: pre-registration (2026-11-05, written before any computation)

conjecture1_proved = False. RULES.md eac63f88 and PLAN.md v2.1 (§3 IN FORCE: KT81 by reference + S1–S4, T3) bind. Nothing below
is progress on RH. Labels as in RULES.md.

## Objects under test (the λ-towers of the brief, made exact)

K imaginary quadratic of class number one (ℚ(i), ℚ(√−3)); E/K an elliptic curve with End(E) = O_K; the λ-structure is the family
ψ_α = [α] (α ∈ O_K∖0), commuting Frobenius lifts (π lifts Frob_𝔭 at 𝔭 = (π)). Towers X_N and their dilation classes:
 (A) X = E, square E × E, classes Γ_α (graphs of [α]), divisors; hyperbolic plane ℍ = ⟨f₁ = pt × E, f₂ = E × pt⟩ (the pole classes:
     Γ_α·f₁ = 1, Γ_α·f₂ = deg α = N(α)).
 (B) isogeny covers E' = E/E[π^j] and products E' × E'' of isogenous CM curves; classes = graphs of Hom(E', E'').
 (C) level (torsion) covers: translates Γ_{α,t} = Γ_α + (0, t), t ∈ E[N], and base change to K(E[N]).
 (D) E^k with the diagonal O_K-action, divisor classes (NS(E^k)), k ≥ 2.
 (E) the square E^k × E^k with the one-sided λ-action (1 × ψ_λ)^* on divisor classes, and the graphs Γ_{[α]} ⊂ E^k × E^k of the
     diagonal lifts (codimension k).
 (F) the Witt-side λ-tower (W_n(O_K), Habiro/ghost components): read from the record (sq1/rr, sq1/habiro), no new object.
Target: the off-diagonal comb of −R_K at the level of classes, T_K(α, β) := Λ_K(𝔟/𝔞) N(𝔟/𝔞)^{−1/2} when (α) | (β) with
prime-power quotient (or the reverse), 0 otherwise (ideal-indexed, unit-invariant), with the normalisation −⟨D_g, D_g⟩ = R_K(g∗g̃)
of Z5 Theorem M (M1) and KT81 item 4 (positive rescaling c_N > 0 and pole-plane subtractions P_N ∈ Sym²(ℍ) allowed, nothing else).
Admissible level Grams: G_N(α,β) = c_N · (normalised intersection of the dilation classes) + a_N/√(NαNβ) + b_N(√(Nα/Nβ) + √(Nβ/Nα))
+ c'_N √(NαNβ).

## Predictions (and what falsifies each)

P1 (E × E, PROVED before any computation; the computation only checks the arithmetic). Γ_α·Γ_β = deg(α − β) = N(α − β), Γ_α² = 0,
   so the ℍ-primitive Gram is Γ'_α·Γ'_β = −2 Re(α β̄): a form of rank exactly 2 on the span of all Γ_α, additive in α
   (Γ'_{α+β} = Γ'_α + Γ'_β in NS ⊗ ℝ), negative definite (Hodge index), with normalised value −2 cos arg(α/β). It is the
   coefficient Gram of the CM Grössencharacter ψ_E (ψ(α) = α), i.e. data of L(ψ, s), not of ζ_K. Falsified if the exact
   intersection numbers (sympy/fraction arithmetic over O_K) disagree with N(α − β) or if the Gram −2 Re(αβ̄) on a window has rank ≠ 2.
P2 (unit/ideal collapse, PROVED before computation). A λ-compatible family D_{λα} = (1 × ψ_λ)_* D_α that is ideal-indexed (D_{uα} = D_α
   for units u) has zero primitive part on E × E. Hence an ideal-indexed level Gram is pole-plane only, and the floor on the window
   {1} × {β : N(β) = 25} ⊂ ℤ[i] (ideals (5), (2+i)², (2−i)²; targets 0, log 5/5, log 5/5) is max|G_N − T_K| ≥ (log 5)/10 = 0.1609…,
   uniformly in N and in all parameters; element-indexed (no unit invariance), the same window gives ≥ (log 5)/10 for every divisor
   tower (D), (E) and ≥ (log 5)/12 = 0.1341… for the codimension-k graph tower (E) for every k ≥ 1 (model c·(|γ| + |γ|⁻¹ − 2 cos arg γ)^k).
   For ℚ(√−3): window {1} × {N(β) = 49} (ideals (7), (2+√−3)², (2−√−3)²), floor (log 7)/14 = 0.1390… (ideal-indexed or divisor towers).
   To be CERTIFIED with Arb balls (both sides). Falsified if the certified inequality fails or if the model class is wider than stated
   (an admissible term outside c_N·Gram + Sym²(ℍ)).
P3 (scalar action, PROVED before computation). On E^k with the diagonal action, ψ_λ^* acts on NS(E^k) ⊗ ℚ ≅ Herm_k(K) by the scalar
   N(λ); NS(E^k) has rank k²; a λ-compatible divisor family on E^k is a λ-orbit of rank 1 with vanishing primitive Gram. On
   E^k × E^k with the one-sided action, (1 ⊕ λ)^* H = [[A, Bλ],[λ̄B^*, N(λ)C]] and the Hodge form Q(H,H') = tr H tr H' − tr(HH')
   gives Q(H_λ, H_μ) = pole-plane + (−2 tr(BB^*)) Re(λ μ̄): the E × E form again, rank ≤ 2, for every k and every starting class.
   Checked exactly (random B over ℤ[i], ℤ[ω], k ≤ 4). Falsified by any exact counterexample.
P4 (graphs in codimension k, (E)). Γ_{[α]}·Γ_{[β]} = deg(α − β) = N(α − β)^k on E^k × E^k; normalised (|γ| + |γ|⁻¹ − 2 cos arg γ)^k;
   no arithmetic Hodge index theorem for cycles of codimension ≥ 2 is on record (Beilinson's height-pairing positivity is a
   conjecture; FROM MEMORY), so S2 FAILS for k ≥ 2 regardless of the Gram. Falsified only by a cited theorem.
P5 (sign and S2 for divisors). Yuan–Zhang 1304.3538 Thm 1.1 (Faltings–Hriljac–Moriwaki) and Thm 1.3 (CITED-READ this session,
   statements copied in MEMO §1) give M̂²·L̂ ≤ 0 on E × E / O_K for M·L = 0 on the generic fibre; with the canonical (cubical,
   [2]-invariant) metrics on symmetric classes the arithmetic numbers vanish (YZ p. 5 remark (3): N̂₁^j·N̂₂^{n+1−j} = 0), so the
   arithmetic λ-Gram with the K1-forced metrics is c·(geometric Gram) with c ≥ 0 (c = 0 for the pure canonical polarisation):
   same rank 2, no Γ_ℂ kernel 2 Re ψ(½ + ir) anywhere (T3 K1 check: the archimedean part is a constant). Torsion translates (C) are
   anti-symmetric classes whose admissible pairing is −NT height = 0 (rank 0 added). Falsified by an exact nonzero value.
P6 (ℚ(√−5), S4). E with CM by ℤ[√−5] over the Hilbert class field: End(E)-only (EP5 target, principal form m² + 5n²) gives the
   same rank-2 primitive Gram −2 Re(αβ̄), sign correct at every level (Hodge index), convergence (iii) FAILS with a certified floor
   on the window {1} × {N(β) = 81} ⊂ ℤ[√−5] (elements of norm 81: ±9, ±(4 ± √−5)·… to be enumerated; (3) is non-principal, 3 ramified?
   NO: 3 splits in ℚ(√−5) into non-principal primes, 9 = N(2+√−5) = N(2−√−5), so the ideals (9), (2+√−5)², (2−√−5)² have Λ_K-values
   0, log 3·?, … — the exact comb values are computed, NOT predicted here beyond "two ideals of equal norm with different Λ_K").
   The isogeny-class sum (E × E^𝔞, ζ_K target) is rank ≤ 2 per product and fails at the same step. The construction does NOT
   separate EP5 from ζ_{ℚ(√−5)} at any step before (iii): recorded as a calibration fact (target-blind sign source), not a pass.
   Falsified if the End(E)-only floor is 0 (then the construction would "pass" on EP5 and item 6 would be violated).
P7 (rank growth vs Theorem T′, no computation). At every level the degree-0 class M = D'_g (g real, finite support) is an indefinite
   Hermitian class, so h⁰(X_N, M^n) = 0 = h⁰(ω ⊗ M^{−n}) and r_n = 0: T′'s condition holds with margin; ρ(X_N) grows (k², 4k²) but
   the λ-compatible span has rank ≤ 2 at every level; Lemma W's required growth is on that span, so the tower's growth is in
   directions the dilation classes never enter. Falsified by a λ-compatible family of rank > 2 at some level (an exact example).

## K3 per object (closure rule (i)–(v); KT81 item 6)
- ζ_K (ℚ(i), ℚ(√−3)): target T_K defined; the tower's Gram takes no L-function as input (it is Γ_α·Γ_β = N(α−β)^g); floor > 0.
- EP5: S4 treatment above (P6): defined, same floor mechanism, fails at (iii), does not separate from ζ_{ℚ(√−5)}.
- DH: no CM datum has DH's coefficients; the construction is UNDEFINED on DH (the λ-tower is indexed by O_K, not by a Dirichlet series).
- Weng W, W_T: no Euler product and no number field: UNDEFINED; clause met vacuously because the construction's input is a CM
  elliptic curve, not a comb.
- Lifts (v): nothing runs through ξ ↦ ξ·P; the Gram never evaluates an L-function.
- Positive control (iii): the construction cannot pass any target of infinite rank (rank ≤ 2 at every level); there is no positive
  control available; this is recorded as the track's result, not evaded.

## Posited vs forced (KT1)
Forced: intersection numbers, Hodge index (cited), canonical metrics, the λ-action on NS. Posited: nothing (no parameter is fitted);
the only choices are the positive rescaling c_N and the Sym²(ℍ) subtraction that KT81 item 4 allows, and the floors are uniform in them.

## Compute plan
scripts/ltower_exact.py (sympy/Fraction, exact): P1, P3 checks. scripts/ltower_floor.py (python-flint Arb): P2, P6 floors, both
sides as balls; plus a COMPUTED (not certified) Chebyshev best fit of the 4-parameter model on the full window N(β) ≤ 50 for
illustration. No Lean. Budget: minutes of CPU.
