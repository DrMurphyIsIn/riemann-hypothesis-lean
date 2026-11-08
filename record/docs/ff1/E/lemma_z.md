# FF-1 track E: Lemma Z over Spec Z-bar, Bombieri's three positivity uses, and the direction of the integrality step

Date 2026-10-17, **revision 3** (applies bb's REVIEW_E E1–E10, the K5 reading, and the wording items D1, D4–D7, D9, P3–P9,
K7, K8, K12, K13, K15, K16). Pre-edit copies: rev. 2 at E/out/lemma_z_pre_rev3.md (md5 cd54ea2779d4f46f150d1a479963ba68);
rev. 1 at E/out/lemma_z_pre_rev2.md (9b52f4a0). Brief: ff1/PLAN.md with Addenda 1–6 (md5 106b7ea0 at my read;
KT-FF1 v2 = Addendum 5, errata E1/E2 = Addendum 6, IN FORCE). Agent ff1-E. AI work, not reviewed. **conjecture1_proved =
False. Nothing here is progress on RH.** Labels: PROVED / COMPUTED (E/out/lemma_z_checks.py → .txt, .json) / CITED-READ
(Bombieri 430 page images, E/out/sources/; Pritsker 2005a/b, Sanna, from wall7/I/out/sources/; team memos and
reviews named) / CITED-SECOND / CITED-ABS / FROM MEMORY.

Read: PLAN.md to EOF; A/anatomy.md; B/ingredients.md (rev. 3); CORE.md v2026-10-15.11; wall7/I/integrality.md;
[auditor's tree]/review_ff1/REVIEW_D.md (D9), REVIEW_E.md, REVIEW_B.md (B1, B3), REVIEW_KTFF1.md (N4 :175–179);
wall6/Q1/dictionary.md :77–84, :365, :371, :461–482 (G, FF, Lemma G0); Bombieri 430 pp. 234–240 in full (page images).

## 0. One-paragraph answer (headline in bb's gate wording)

**The Addendum-4 conjecture is refuted as to the cap, relative to the faithful dictionary (use 3 gives an upper bound in
Chebyshev's direction); nothing in BS-minus-Frobenius, faithfully transcribed, is capped by CORE :26–27.** PROVED and
surviving all revisions: (a) Lemma Z for Arakelov divisors on Spec Z-bar (§2), which specialises one-way to "N | n ≠ 0 ⇒
|n| ≥ N" and to GS's (L0-b); (b) the count #H^0(D) = 2⌊e^{deg D}⌋ + 1 on Spec Z-bar (§1; "genus 0" is the reading that
matches CC's S version, not a theorem — E3); (c) the Frobenius-free skeleton is vacuous on curves (Prop E1) and, over Z,
existence-by-counting of the auxiliary integer is the inequality itself (Prop E1′, rank one). The direction verdicts of
§3.2 rest on one ANALOGY row that is LOAD-BEARING (E1): counted rational points ↔ primes p ≤ x, the pole point x₀ ↔ ∞.
Under it, Bombieri's three positivity uses (pp. 235, 237–239) give: use 1 no direction (its zero is at x₀ = ∞ itself);
use 2 a tautology; use 3 the UPPER bound kθ(x) ≤ a. CORE :26–27 caps the one-variable GS LOWER bound, whose integrality
step bounds an lcm product from below (KT55 step 1, both halves quoted in §3.2). Under the swapped dictionary (rev. 1's S7
swap: zeros at ∞, poles at the primes) the same Lemma Z gives GS, which IS capped — so the refutation is relative to the
faithful dictionary and no stronger. S10 over Z: the cover-faithful form is circular; Chebyshev's lower bound (U(x) ≤
ψ(x) by monotonicity alone, Stirling, lim inf 0.9212920, level 1 — E2) sits above the cap; and by bb's N4 (Landau) the
lower-bound step is not needed for ζ at all — a one-sided ψ(x) ≤ x + Cx^θ already gives a zero-free half-plane Re s > θ
because ζ has no real zeros in (0, 1) (E5) — so S10's only role over Z is excluding a real zero of L(s, χ_D), the Siegel
problem of item 6 (E6). What Frobenius supplied and nothing on record replaces is the cheap-vanishing device S5+S7, which
is OPEN over Z, not excluded (E7; B rev. 3 withdrew the Borger "theorem-level" claim). Under KT-FF1 v2 the residue fails
items 0, 1, 2 (G control, under the reading stated in §5), 3 (second pair) and 5b; it passes 4 and 5a; item 6 is a
declaration with no Siegel-excluding step. Calibration (§6) NOT PASSED. **Recommendation to the gate: NO.**

## 1. Setting: Arakelov divisors on Spec Z-bar (count PROVED; COMPUTED)

Places p and ∞. D = Σ_p a_p[p] + a_∞[∞], a_p ∈ Z (almost all 0), a_∞ ∈ R; deg D = Σ a_p log p + a_∞. Effective ⇔ all a_v ≥ 0
⇒ deg D ≥ 0 (**Z-pos**). (f) := Σ_p v_p(f)[p] − log|f|[∞]; **deg(f) = 0** is the product formula (**Z-eq**; unique
factorisation in Z). H^0(D) := {f ∈ Q : (f) + D ≥ 0} ∪ {0} = {f : |f|_p ≤ p^{a_p} ∀p, |f| ≤ e^{a_∞}} — the integer-kind H^0
(CC 2205.01391 :710; vdG-S; B §3.1, §3.4), which bb's D9 uses.

**The count (PROVED).** #H^0(D) = 2⌊e^{deg D}⌋ + 1. (The finite conditions say f ∈ M·Z, M = ∏ p^{−a_p}; count the elements
of M·Z in [−e^{a_∞}, e^{a_∞}].) So H^0(D) = {0} iff deg D < 0, and log #H^0(D) = deg D + log 2 + O(e^{−deg D}) (Lang's
asymptotic, CC Thm 3.4). COMPUTED 300/300 (lemma_z_checks.txt §1). **Genus (E3, bb B3).** §1 has no H¹, no canonical class
and no duality, so no genus is PROVED here; "g = 0" is the normalisation that reads the count as deg D + 1 − g in log scale,
and it matches CC's genus-0 statement for the S version (2306.00456 :63–64; 2307.06748 :59–60, CITED-READ via B), while
2205.01391 (S[±1]) assigns no genus. Everything below that mentions g = 0 means this reading.

**Scope (E4).** For Spec O_K-bar with K ≠ Q, H^0 is a lattice-point count in a box over the r₁ + r₂ archimedean places and
the closed formula above does not hold; Lemma Z (§2) holds verbatim (product formula), the count does not. The
several-variable polynomial setting needs no separate lemma: the size inequality is applied to ONE rational number.

## 2. Lemma Z over Spec Z-bar (PROVED) and its one-way specialisations

**Lemma Z.** Let f ∈ Q^×, D effective with (f) + D ≥ 0. Let Z be a finite set of primes with v_p(f) ≥ n_p ≥ 1 for p ∈ Z,
and let ε ∈ {0, 1}; if ε = 1 require |f| ≤ e^{−n_∞} for some n_∞ > 0 (an archimedean zero), if ε = 0 nothing is required of
|f| beyond f ∈ H^0(D) (K13: the earlier wording forced |f| ≤ 1). Then
    Σ_{p∈Z} n_p log p + ε·n_∞ ≤ deg D.
*Proof.* (f) = (f)₀ − (f)_∞ with (f)₀, (f)_∞ effective; deg(f)₀ = deg(f)_∞ (Z-eq); (f)_∞ ≤ D so deg(f)_∞ ≤ deg D; (f)₀ ≥
Σ_Z n_p[p] + ε n_∞[∞] so deg(f)₀ ≥ Σ n_p log p + ε n_∞ (Z-pos twice). ∎ COMPUTED 2000/2000 (§2).

Specialisations (each a one-way consequence of Lemma Z, PROVED; P3):
- (a) D = a[∞], Z = primes of N, ε = 0: **N | n ≠ 0 ⇒ log N ≤ log|n| ≤ a** (bb's D9 integer; the lead's phrase).
- (b) D = Σ v_p(L)[p] + a[∞], Z = ∅, ε = 1: **0 ≠ f ∈ (1/L)Z, |f| < 1 ⇒ −log|f| ≤ log L**, i.e. |f| ≥ 1/L (WALL-7 I's
  (L0-b)). (a) and (b) are equivalent under f ↦ Lf.
- (c) deg D < 0 ⇒ H^0(D) = {0}: Bombieri's "no poles and at least one zero ⇒ ≡ 0".

The identification "Lemma Z on Spec Z-bar specialises to the size inequality" is PROVED. **It fixes no direction on ψ:**
whether the COUNT is the zero degree or the pole degree is decided by the dictionary, §3.

## 3. Bombieri's three positivity uses, and their Z-forms with direction

### 3.1 The three uses located in Bombieri 430 (CITED-READ)

- **Use 1 — independence lemma, L(−x₀) = 0** (pp. 237–238). Proving "If ℓp^μ < q, R_ℓ^{(p^μ)} ⊗ (R_m∘φ) → R_ℓ^{(p^μ)}(R_m∘φ) is
  an isomorphism": from Σ_{i≥ρ} σ_i^{p^μ}(s_i∘φ) ≡ 0, σ_ρ ≠ 0, "p^μ ord σ_ρ ≥ −ℓp^μ + q > 0 … σ_ρ vanishes at x₀. But σ_ρ ∈ R_ℓ,
  hence σ_ρ has no poles outside x₀. Hence σ_ρ has no poles and at least one zero, hence σ_ρ ≡ 0." Lemma Z with D = 0, Z =
  {x₀}: the zero is at x₀ itself, the pole point — there is no count in it (D1). Role: injectivity, hence (6) and f ≠ 0.
- **Use 2 — target upper bound and product formula in the dimension count** (p. 238). "dim ker(δ) ≥ (dim R_ℓ)(dim R_m) −
  dim R_{ℓp^μ+m} ≥ (ℓ+1−g)(m+1−g) − (ℓp^μ + m + 1 − g) if ℓ, m ≥ g." The product formula is (6) (from use 1). The target
  upper bound dim R_n ≤ n + 1 − g for n > 2g − 2 is his (ii) with equality: its "≤ n + 1" half comes from (i) and (iii),
  i.e. dim R₀ = 1 (no poles ⇒ constant: Lemma Z with D = 0) iterated; the "−g" is the Serre-duality half (D7; A §4 shows
  the −g can be dropped at the cost of a stronger hypothesis on q). Role: existence of f ∈ ker δ ∖ {0}.
- **Use 3 — zeros = poles** (pp. 235, 238–239). "m(ν₁(C) − m₀) ≤ #zeros of f = #poles of f"; "f has at least p^μ(ν₁ − 1)
  zeros. But f ∈ … ⊆ R_{ℓp^μ+mq}, hence f has at most ℓp^μ + mq poles", (7) ν₁ ≤ ℓ + mq/p^μ + 1. Lemma Z with D =
  (ℓp^μ + mq)x₀, Z = Fix(φ) ∖ {x₀}, n_P = p^μ. Role: THE inequality — count on the zero side, UPPER bound on ν₁.
- **S10** (§III, pp. 239–240): "The argument given before does not give a lower bound for ν₁, while this is needed if we
  want to deduce the Riemann hypothesis"; Bombieri's example ω₁ = q, ω₂ = 1 (a real eigenvalue with α² > q survives the
  upper bound). Covers C′ → C → P¹, twisted δ_η, (8) ν₁(C′, η) ≤ q + (2g′+1)q^{1/2} + 1 for every η, the exact total (9)
  Σ_η ν₁(C′, η) = |G|ν₁(P¹) + O(1), ν₁(P¹) = q + 1, whence (10) and the lower bound.

### 3.2 The Z-form of each use and its direction

**Dictionary (ANALOGY, LOAD-BEARING — E1).** C ↔ Spec Z-bar; the counted rational points ↔ the primes p ≤ x (deg log p); the
pole point x₀ ↔ ∞; f ∈ L((ℓp^μ+mq)x₀) ↔ n ∈ H^0(a[∞]) = {n ∈ Z : |n| ≤ e^a}; "f vanishes to order p^μ at every rational
point" ↔ p^k | n for every p ≤ x. This is bb's D9 convention and the faithful one (it keeps the zeros at the counted
places and the poles at the one distinguished place, as Bombieri's p. 235 inequality does). Every direction verdict below,
and the §0 refutation, is relative to it; under the swapped row (rev. 1: zeros at ∞ via archimedean smallness, poles at
the primes via denominators) the same Lemma Z yields GS, which is capped. What is PROVED is that each Z-form's inequality
points the way stated.

| use | Bombieri | Z-form on Spec Z-bar | direction on θ/ψ | under CORE :26–27? |
|---|---|---|---|---|
| **1** independence | σ ∈ L(0), σ(x₀) = 0 ⇒ σ ≡ 0 | H^0(D) = {0} for deg D < 0 (Lemma Z (c)): "n ∈ Z, |n| < 1 ⇒ n = 0" | **none** — a vanishing statement with no count (its zero sits at x₀ = ∞); over Z it certifies n ≠ 0, which is free for an explicit integer | no |
| **2** target upper bound + product formula | dim R_n ≤ n+1−g; dim(product) = product; dim ker δ > 0 | #H^0(D) = 2⌊e^{deg D}⌋+1 exactly; divisibility by L = ∏_{p≤x} p^k cuts the sublattice L·Z of index L = e^{kθ(x)}; #(H^0(a[∞]) ∩ L·Z) = 2⌊e^a/L⌋+1 > 1 **iff a ≥ kθ(x)** | **none** — tautological: existence-by-counting IS use 3's bound (Prop E1′). The semilinear δ that made the conditions cheap needs (F3), false in char 0 | no |
| **3** zeros = poles | p^μ(ν₁ − 1) ≤ ℓp^μ + mq | ∏_{p≤x} p^k ≤ \|n\| ≤ e^a: **kθ(x) ≤ a** (Lemma Z (a)) | **UPPER bound on θ**, Chebyshev's direction (Erdős: n = C(2N,N) ≤ 4^N gives θ(2N) − θ(N) ≤ N log 4; COMPUTED exact to N = 5000, §5) | **NO.** KT55 step 1 (integrality.md :383–386), both halves: the GS integrality step "yields D_n ≥ 1/\|Q_n\|, a LOWER bound on a product of lcm's", and "if the mechanism's conclusion is an upper bound, an asymptote, or a zero statement, the integrality step is not where that conclusion comes from". CORE :26–27 caps ψ(x) ≥ cx |
| **S10** lower bound | (8)+(9) ⇒ (10) | (i) cover-faithful: Σ_η #{p ≤ x : Frob_p = η} = π(x) + O(1): the total is the unknown — CIRCULAR (Spec Z has no unramified covers, Minkowski, FROM MEMORY/standard; ramified covers give Chebotarev pieces summing to π(x)). (ii) Chebyshev 1852 (E2): U(x) := T(x) − T(x/2) − T(x/3) − T(x/5) + T(x/30), T(x) = log⌊x⌋! = Σ_n ψ(x/n); the coefficients c_n = 1 − [2\|n] − [3\|n] − [5\|n] + [30\|n] ∈ {1, 0, −1} alternate in sign starting +1 (period 30; COMPUTED §8), so U(x) = ψ(x) − ψ(x/6) + ψ(x/7) − … ≤ ψ(x) **by monotonicity of ψ alone** (Λ ≥ 0); Stirling gives U(x) = Ax + O(log x), A = ½log 2 + ⅓log 3 + ⅕log 5 − (1/30)log 30 = 0.9212920; hence ψ(x) > Ax − (5/2)log x − 1, a **lim inf** statement, not ψ ≥ Ax for all x. No upper bound on any piece is used; the variant "one total T(x) with upper bounds on the pieces" yields nothing for any A ≥ 1 (bb P5). COMPUTED: U(x) ≤ ψ(x) at x = 10..2·10⁵, 0 violations, \|Ax − U\|/log x ≤ 0.6 | **LOWER bound on ψ** (lim inf 0.9212920), level 1 (Λ∗1 = log is a convolution identity, excluded from level 0 by Definition 0.0) | **NO**: 0.92129 > 0.86441, and the step is level 1. Only a FORCED level-0 one-variable version (a small rational with lcm denominators) is capped — that is GS, not a BS step. **Role over Z (E6):** by N4 (§4.3) ζ needs no lower-bound step; S10's only job over Z is to exclude a real zero of L(s, χ_D) — the Siegel problem, item 6 |

**Proposition E1′ (rank one; PROVED).** For a ∈ R and L = ∏_{p≤x} p^{k_p}: H^0(a[∞]) ∩ L·Z ≠ {0} ⇔ e^a ≥ L ⇔ a ≥ Σ k_p log p.
So over Spec Z-bar the dimension count (use 2) produces a non-zero auxiliary integer with the prescribed zeros iff the
bound it is meant to prove (use 3) already holds; the auxiliary integer must come from a construction independent of θ
(factorials: C(2N,N), Legendre — level 1), not from counting. ∎ Scope (P4): rank one (a single integer); higher-rank
lattices (Siegel's lemma) are not covered and are not what BS uses. COMPUTED (§7a, now by exact enumeration — D9/P9): for
x ∈ {7, 10, 13} and k ∈ {1, 2}, #(L·Z ∩ [−A, A]) = 1, 3, 3 at A = L−1, L, L+1.

**Proposition E1 (curves; PROVED, rev. 1).** Keeping S1, S6 (Riemann), S8 and dropping S2–S5, S7, S11 on C/F_q: forcing ψ ∈
L(Dx₀) ∖ {0} to vanish at the ν₁ − 1 rational points by a dimension count needs D ≥ ν₁ + g − 1, and Lemma Z returns ν₁ − 1
≤ D. On P¹ the conditions are independent (vanishing on A¹(F_q) ⇔ x^q − x | ψ). ∎

### 3.3 Same integer, two directions (COMPUTED §7b; D6)

n = C(2N,N). Zero side (use 3, faithful): ∏_{N<p≤2N} p | n ≤ 4^N ⇒ (θ(2N) − θ(N))/N ≤ log 4 (observed 0.997 at N = 5000) —
the divisibility uses only Euclid; the size bound only the binomial theorem. Pole side (GS-shaped): n | lcm(1..2N) by
Legendre (v_p(n) ≤ ⌊log_p 2N⌋ — a level-1 input, D6) and n ≥ 4^N/(2N+1) ⇒ ψ(2N)/(2N) ≥ log n/(2N) → log 2 = 0.693
(observed 0.6927). The upper-bound direction is capped by no theorem on record (Diamond 1982 p. 580's "no asymptote from
finitely many terms" is an assessment; Diamond–Erdős 1980 give constants → 1 using the PNT; both CITED-SECOND via WALL-7 I
§2); the lower-bound direction through this integer sits below the GS cap, and Chebyshev's level-1 U(x) above it.

### 3.4 What revision 1 did, and what is withdrawn (K15, D4)

Rev. 1's S1–S11 table (pre_rev2.md §3.2) is WITHDRAWN as a transcription of BS: its S7 row substituted "vanishing at the
fixed points" by "archimedean smallness of ∫P", moving the count to the pole side; with (L0-a) (the moments 1/(k+1)) and
the S4/S6/S9 substitutions (positivity, approximation theory, integer Chebyshev optimisation) that is GS's own
construction, to which CORE's cap applies. The per-step absences in that table (no non-identity endomorphism of Z; f ↦ f^r
not additive, so no tensor-product lemma and no δ; no fixed-point set) stand and are used in §4.3. The faithful reading is
§3.2.

## 4. What IS capped, exactly, and the escape steps re-aimed

### 4.1 One variable (THEOREM; scoped to the swapped direction = GS itself; P6, P7)

c₁ := −log t_Z([0,1]), where t_Z([0,1]) = lim (min_{0≠Q∈Z_n[x]} ‖Q‖_{[0,1]})^{1/n} is the integer Chebyshev constant.
Pritsker 2005a, J. Anal. Math. 96, arXiv math/0101166, Theorem 3.1, p. 12 (CITED-READ): 0.4213 < t_Z([0,1]) < 0.4232, so
c₁ ∈ ]0.85991, 0.86441[; Sanna 2017, JTNB 29, p. 639 (CITED-READ): "the Gelfond–Shnirelman–Nair method cannot lead to a
lower bound better than ψ(x) ≥ 0.86441·x". The GS step is ψ(2m+1) ≥ −log∫_0^1 Q² ≥ −2 log‖Q‖_{[0,1]}, so its constant is
≤ c₁ by definition of t_Z. PROVED here: ‖Q‖_∞ ≤ (n+1)‖Q‖_{L²[0,1]} (shifted-Legendre expansion, |P̃_k| ≤ √(2k+1),
Cauchy–Schwarz), and for P ≥ 0 of degree n, ∫P ≥ ‖P‖_∞/(8n²) (Markov), so the L² and P ≥ 0 nonvanishing devices have the
same exponential rate as the sup norm and are capped by c₁ too. COMPUTED (§4): Aparicio family (x(1−x))^a(2x−1)^b
(5x²−5x+1)^c, deg 9–60: c_int − c_sup = 0.053, 0.034, 0.039, 0.023, 0.025, 0.021, 0.018 (deg 9 → 60); Nikolskii ratios
2.7–8.9 against (n+1)². **This caps GS, reached from BS only by the swap of §3.4.**

### 4.2 Several variables. Pritsker 2005b (arXiv 1307.5361, CITED-READ): Cor. 1.2 (0.99035 for ∫ψ), Prop. 1.3 (B(w) < 1
for every fixed weight, via Littlewood), Problem 1.4 (sup OPEN); CORE :27–29. Unchanged.

### 4.3 The escape steps, re-aimed by direction and by N4

**bb's N4 (REVIEW_KTFF1.md :175–179, CITED-READ; Landau's theorem FROM MEMORY/standard, e.g. Montgomery–Vaughan Thm 1.7
CITED-ABS).** Over Z a ONE-sided bound ψ(x) ≤ x + Cx^θ, θ ∈ [0, 1), already excludes zeros with Re ρ > θ, because ζ has no
real zeros in (0, 1). Sketch (PROVED, modulo Landau): h(x) := x + Cx^θ − ψ(x) ≥ 0, so by Landau the real abscissa of
convergence σ_c of H(s) = ∫_1^∞ h(x)x^{−s−1}dx is a singularity of H = 1/(s−1) + C/(s−θ) + (ζ'/ζ)(s)/s; H is analytic at
s = 1 (the poles cancel) and its only singularities in Re s > θ are zeros of ζ; no real ones exist, so σ_c ≤ θ and H is
analytic in Re s > θ, i.e. ζ has no zero there. The same holds for a lower bound ψ ≥ x − Cx^θ (h ↦ −h). For ζ_K = ζ·L(s,χ_D)
with a real zero β ∈ (θ, 1): the upper bound is consistent with β (−(ζ_K'/ζ_K)/s has residue −1/β < 0 at β, and the
transform of the non-negative x + Cx^θ − ψ_K tends to +∞ as s ↓ β, no contradiction), while the lower bound ψ_K ≥ x − Cx^θ
contradicts it (its transform is ≥ 0 on (σ_c, ∞) with σ_c = β and tends to −∞ as s ↓ β). So: **upper bound = complex
zeros; lower bound = real zeros (Siegel)** — this is E5/E6.

| BS step | Z-form missing | status over Z | what supplying it would buy | reaches zeros? |
|---|---|---|---|---|
| **S5 + S7** semilinear δ + fixed-point set (cheap vanishing) | an additive r-th power on Z and a finite Fix with #Fix = the count; makes use 2 non-tautological (Prop E1′) | **OPEN; no candidate on record** (E7). B rev. 3: Borger 2.9 concerns smooth proper curves of genus ≥ 1 over Z[1/M] and says nothing about Spec Z-bar or any Arakelov/CC object (REVIEW_B B1); "only endomorphism of Z is the identity" carries no genus information | an auxiliary integer with kθ(x) zeros and log-size a = kθ(x) + o(x): θ(x) ≤ x + o(x) by construction; with a − kθ(x) = O(x^θ), θ < 1, the UPPER bound ψ ≤ x + Cx^θ | **YES over Z (E5, N4):** a one-sided upper bound with exponent θ gives a zero-free half-plane Re s > θ; Littlewood forces θ ≥ 1/2; θ = 1/2 + ε would be RH-strength. (On curves the one-sided escape is a real eigenvalue α² > q, which S10 excludes; over Z the substitute "no real zeros" is a theorem for ζ) |
| **S10** lower bound | an exact total independent of π(x) (cover form circular); Chebyshev's U(x) is level 1 | present at level 1 (0.92129); PNT needs level 2–3 | for ζ: nothing needed (N4); for ζ_K: excludes a real zero β > θ — the Siegel problem (E6; KT-FF1 v2 item 6, KT53(b)) | real zeros only |
| **S11** amplification, all r | a fixed, non-circular genus along a tower: ABSENT (B (iii)) | absent | the "all r" uniformity that turns a count bound into eigenvalue positions on curves | over Z superseded by N4 for ζ: a single-scale one-sided bound with exponent θ < 1 already reaches positions. Item 5b still asks for g(x) along the scales |
| **S4** nonvanishing without positivity (GS direction only) | a certificate ∫P ≠ 0 allowing cancellation | OPEN, no instance | would lift the one-variable GS cap (Thm 3.1 has no grip) | irrelevant to BS's direction |

**Plainly:** nothing in BS-minus-Frobenius, faithfully transcribed, is capped by CORE :26–27. What is true and different:
the faithful Z-form of BS is the upper-bound direction, in which every instance on record is Chebyshev-type with a constant
away from 1 (log 4 or 1.10555) and no theorem-level cap; the step that would make it non-trivial, S5+S7, is OPEN; and —
unlike on curves — a success in that single direction with exponent θ < 1 would already be a zero-free half-plane (N4),
so the BS route over Z does not need S10 or S11 for ζ, only for the Siegel zero of L(s, χ_D).

## 5. KT-FF1 v2 (Addenda 5–6) on the residue M := the faithful Z-form of uses 1–3 (and S10 recorded)

0. **Conclusion for ζ.** Upper: θ(x) ≤ (log 4)x(1 + o(1)) via C(2N,N), or Chebyshev's lim sup 1.10555 (level 1). Lower
   (S10, level 1): lim inf ψ(x)/x ≥ 0.9212920. Genus function g ≡ 0 (reading of §1). Consistent with Littlewood and Büthe
   trivially (slack ≍ x). **No zero-free half-plane with θ < 1 ⇒ cannot PASS.** (A BS-shaped |ψ − x| ≤ (2g+1)√x with g ≡ 0
   would contradict Littlewood, BS_TEMPLATE :36–38 via B §3.1 — the genus-0 death; M does not produce one.)
1. **Curves.** FAIL: Prop E1 — vacuous on every curve. Negative control (FF fake) not reached.
2. **Fakes.** DH, EP5, EPQ2: **the first failing step is M's first step** (K12): forming the set of places with degrees and
   the monoid of integers needs an Euler product over the actual primes with non-negative integer local data (CORE :12–14),
   with its consequences integrality and prime-power support (E1 reading); DH's prime side is a signed measure. Right axiom.
   This counts only with the **G control**, whose cell depends on a reading of G's ℕ-factor (K5), stated here:
   - **Reading A (used in this cell; the one WALL-7 I §5.3 used for GS).** G = ζ·Z_fake(3^{−s}) has −G'/G = Σ Λ(n)n^{−s} +
     log 3·Σ_k N_k 3^{−ks}, c(p^k)/log p = 1 for p ≠ 3 and 1 + N_k ≥ 3 at 3^k (dictionary :79, :461–462, Lemma G0). M reads
     the SUPPORT of G's Euler product as a set of places with degrees: the rational primes, log p. Its auxiliary integer
     lives in Z (as a set, G's integers are ℕ: the multiplicity at 3 does not change the monoid generated), and its
     construction (factorials) uses the consecutive integers of ℕ. Under this reading M is DEFINED on G, outputs kθ(x) ≤ a
     with the unweighted θ — identical to its output for ζ and true for G — and fails at no step; it never reads the
     weights N_k, the pole row on Re s = 1 or the Ramanujan failure. **G control FAIL ⇒ item 2 FAIL.**
   - **Reading B (recorded for bb/the lead; not used in the cell).** If M must read the weights as multiplicities of the
     place 3 ("vanishing to order k at a point of multiplicity m" ↔ 3^{k(1+N_k)} | n), the factorial construction supplies
     no such integer and M is UNDEFINED on G at the construction step, which uses N(x) = ⌊x⌋ — the pole clause in its O(1)
     form, i.e. the single-pole axiom G breaks. Under B the G control would PASS. Items 0, 1, 3 and 5b fail under either
     reading, so the recommendation does not depend on the choice.
3. **Same-count pairs (E9, definedness clause).** (genus-2 curve over F₃, FF fake): M is DEFINED on the curve (vacuously
   true) and UNDEFINED on the fake at a named step (Riemann–Roch spaces of a curve that does not exist): **met as to
   definedness.** (L(s, χ₅), DH): M is undefined on both at the same first step (χ₅ takes the value −1, so the local data
   are not non-negative integers; CORE :12–14): **not met.** Item 3 requires each pair: FAIL, with the first pair met.
4. **Non-circular parameters.** PASS: the count #H^0, the degree a, the scale x, all exhibited without zeros.
5. **5a (E8, re-scored): PASS** — H^0(a[∞]) exists and #H^0 = 2⌊e^a⌋ + 1 holds for every real a at any fixed x; the degree
   is not tied to x. (That the degree needed for the bound equals the count is Prop E1′, a statement about the mechanism's
   output, not about the validity of the Riemann–Roch.) **5b: FAIL** — g ≡ 0 is bounded (and is a normalisation, §1).
6. **Dedekind/Siegel routing (E10, re-derived for M).** M's d = 1 step: the one archimedean place of Q and the box
   H^0(a[∞]) = {n ∈ Z : |n| ≤ e^a}, plus the construction of the auxiliary integer from factorials of consecutive rational
   integers (KT53(a)). Fed ζ_K: Lemma Z on Spec O_K-bar holds (product formula) and the faithful form reads
   kθ_K(x) ≤ Σ_v a_v over the r₁ + r₂ archimedean places (E4), but no factorial-type construction in O_K is on record, so M
   is undefined at the construction step or falls back to Z. Conclusion about a real zero of L(s, χ_D): **none** — M's
   direction is the upper bound, which by §4.3 is consistent with a real zero β; it exhibits no Siegel-excluding step
   (KT53(b)); its ζ_K run is vacuously consistent with the verified zeros. KT58 applies to its integrality input (Lemma Z
   (a)). Hypothesis scope QRH(0.6) for ζ only, unused.

Stop rules: M fails items 1 and 2 (user's condition) and 5b (lead's screen). "Kills no theorem" (E2 erratum): run on BS
for curves, the three uses are A's S4/S6/S8; items 1, 2 (FF-fake control: BS fails at the Riemann–Roch spaces of a
non-existent curve), 3 (curve pair), 4, 5a, 5b-curve pass — recorded on paper; the lead records the run at the gate.

## 6. Calibration (CORE :40–44), on paper

| object | axiom it breaks | runs? | failing step | calibration |
|---|---|---|---|---|
| BDR-deletion (P′ = ℙ ∖ S) | support ⊊ ℙ | no | (Z-eq) false over the fake's places (a deleted prime s has log\|s\|_∞ ≠ 0 and no finite place of P′ to balance it); (b′) of WALL-7 I §5.2. Qualifier (K8): ψ_{P′}(x) ~ x is TRUE (sparse deletion) but not derivable by M | right axiom |
| PT2 (primes ≥ 103 at irrational positions) | support ⊄ ℕ | no | multiplicative Lemma Z holds by definition of the places; no discrete additive ring ((c′)); H^0 not finite | right axiom |
| DH, EP5/EPQ2 | no Euler product | no | M's first step (places + monoid with non-negative integer local data) | right axiom; G control per §5 |
| TW | FE + continuation | no | negative Λ at p = 23, 53: no monoid, positivity fails — **a different axiom from the one TW breaks (K7): calibration FAILURE at this fake** | wrong axiom |
| N8 / ζ_A | real weights | no | no integers | right axiom |
| G | single pole + Ramanujan | yes (reading A) | none — returns ζ's bound, true for G | blind: FAIL |
| ζ_K | — | via Z | sees the rational construction only (§5 item 6) | vacuous |

**NOT PASSED** (TW fails at the wrong axiom; G is passed through blind; and M is not a mechanism by items 0, 1, 3, 5b).

## 7. What is PROVED, what is analogy, what was read

- PROVED: §1 the count; §2 Lemma Z and the one-way specialisations (a)–(c); Prop E1 (curves) and E1′ (rank one); the
  direction readings in §3.2 (each reads an inequality); §4.1 the L²/P ≥ 0 rate equivalence (scoped to GS); §4.3 the
  sign analysis around a real zero, modulo Landau's theorem.
- COMPUTED: lemma_z_checks.txt §§1–8 (exact arithmetic for counts, divisibility, integrals and the §7a enumeration;
  floats for logs; sup norms in factored form; §8 Chebyshev's U(x) against a sieved ψ to 2·10⁵).
- CITED-READ: Bombieri 430 pp. 234–240 (page images); Pritsker 2005a Thm 3.1 p. 12; Sanna 2017 pp. 639–640; Pritsker 2005b
  Cor. 1.2 / Prop. 1.3 / Problem 1.4; REVIEW_D D9; REVIEW_E; REVIEW_B B1, B3; REVIEW_KTFF1 N4; dictionary :77–84, :365,
  :371, :461–482; PLAN.md Addenda 5–6; A, B (rev. 3), CORE, WALL-7 I.
- CITED-SECOND: Chebyshev 1852's 0.92129 / 1.10555 (Diamond 1982 p. 569, via WALL-7 I §2; the 0.9212920 recomputed here);
  Diamond 1982 p. 580 and Diamond–Erdős 1980 (via WALL-7 I); BS_TEMPLATE :36–38 and CC's genus-0 statement for the S version
  (via B).
- **ANALOGY, LOAD-BEARING:** the dictionary row of §3.2 (counted points ↔ primes ≤ x, x₀ ↔ ∞). The direction verdicts and
  the §0 refutation hold relative to it. ANALOGY, not load-bearing: "S10's exact total ↔ Chebyshev's log⌊x⌋! identity"
  (under the cover-faithful reading S10 is circular; under the Chebyshev reading level 1; neither is under the cap).
- FROM MEMORY: Landau's theorem (standard; Montgomery–Vaughan Thm 1.7 CITED-ABS); "no unramified covers of Spec Z"
  (Minkowski), used only in the circularity remark.

## 8. What this does NOT establish

- No theorem caps the upper-bound (Chebyshev) direction; the only theorem-level barriers in that direction are Littlewood's
  Ω± against error terms below √x.
- No genus is proved for Spec Z-bar here (E3); "g = 0" is a reading.
- S5+S7 over Z is OPEN, not excluded; nothing here constructs or refutes a candidate.
- The G-control cell depends on reading A of G's ℕ-factor (§5 item 2); reading B reverses that one cell and no other.
- Pritsker's constants and the 2026 t_Z certificates were not re-verified; Landau's theorem is used from memory.
- Rev. 1's verdict "the residue is GS" and its S1–S11 table are WITHDRAWN as a transcription of BS (§3.4).
- No Lean; no pushes; nothing edited outside ff1/E/; no new tracks.

## 9. Files

E/lemma_z.md (rev. 3); E/out/lemma_z_pre_rev3.md (rev. 2, cd54ea27); E/out/lemma_z_pre_rev2.md (rev. 1, 9b52f4a0);
E/out/lemma_z_checks.py → .txt, .json (§7a exact enumeration and §8 Chebyshev added in rev. 3; ~1 s);
E/out/sources/bombieri_430.pdf (Numdam SB_1972-1973__15__234_0), bombieri_430.txt (OCR, formulas lost), bomb-2..8.png.
