# Gate 11 (C): per-prime independent phases ω_p, gate-9 candidates re-run (2026-10-13)

**VERDICT: RESTATEMENT / TWIST-AVERAGE. Freeing ω_p prime by prime does not reopen a route.** The corrected Lemma C allows
any phase vector, so the Hodge-metric (conformal) sign now holds on the whole Bohr torus T^P instead of only on the Kronecker
line. That makes the sign twist-invariant on all of T^P, so guard G5 fails more completely than before. The Weil form itself
picks out its phases by other means: on every finite window we tested it is positive semidefinite only at the zeta point
θ = 0. It loses positivity at first order in every phase direction except the gauge direction (moving along the Kronecker
line while the archimedean end moves with it). Choosing θ = 0 is therefore inserting ζ (G1). Averaging over θ gives the end
term, which is indefinite (gate 10). Asking for positivity at a generic Bohr point asks for something false.

**Most important new fact.** Why ζ's positivity is so fragile under twists (TWOLEG's "saturated, moves at first order") now
has a proved mechanism. Complex conjugation g ↦ ḡ is an antiunitary symmetry of ζ's Weil form W_0. It reverses the sign of
every phase derivative ∂_θ W. So the derivative, compressed to the near-kernel of W_0, always has a spectrum symmetric about 0
(PROVED, elementary, §3 Prop 6). We computed that this compressed derivative is nonzero:
- in 200 of 200 random directions;
- along every single-prime axis for p ≤ 83 (p = 89, 97 sit at the edge of the window, where the weight is about 1e-7 or less);
- along the Kronecker direction with the end held fixed.

So positivity fails at first order, and the set of positive points near the zeta point lies inside a ball of radius about
η/c. Here η is the size of W_0 on its near-kernel, which tends to 0 as the window grows, and c is the size of the compressed
derivative (COMPUTED). In short, on the Bohr torus Weil positivity is a condition at an isolated point. Local per-prime
conformality is a condition that holds on the whole torus. The first cannot be assembled from the second.

AI work, not reviewed (same-session claims are unverified under the provenance rule). conjecture1_proved = False. Nothing here
is progress on RH.

Labels:
- **PROVED**: an argument is given here, or the result is standard.
- **COMPUTED**: produced by `gate11/perprime/` (pp_core.py, pp_validate.py, pp_experiments.py, pp_extra.py; logs pp_log.txt
  and pp_extra_log.txt; data pp_out.json).
- **CONJECTURED**, **SPECULATIVE**: as usual.
- **FROM MEMORY**: unverified.

No Lean, no repository edits; the internal tree and [local path] auditor's tree were not touched. BLAS was pinned to 1 thread, and every run is a
single foreground process of about 30 s.

---

## 1. Where Lemma C (old reading) was used to exclude or constrain a candidate

The old reading had two parts: "a continuous scaling is Rosati-positive iff it is of Deligne-torus type, and no family of
maps induces one", and "matching it forces one common ω". The corrected reading (§16, item 4) has three:
- the operative condition is Hodge-metric conformality, A = ½I + ωJ;
- "not map-induced" means only that End / GL₂(Z) is discrete;
- on ⊕_p H_p, A = ½I + ⊕_p ω_p J_p, with ω_p independent for each prime.

| # | location | how the old reading was used |
|---|---|---|
| U1 | `gate9/g9_charone.md` table row C (l. 16) and §4 (l. 106-127) | Candidate C (Deligne-torus scaling on ⊕_p H¹(E_p)) was excluded at **G1**: "the Rosati-positive scaling is never geometric … RH-shape by definition". |
| U2 | `gate9/g9_charone.md` header paragraph (l. 24) and §7 item 1 (l. 170-172) | Best candidate E_p = C_p × X̃∞ "lacks a map-induced scaling with modulus e^{t/2} and arithmetic phases; Rosati-positive forces the Deligne type, which is not induced by maps". |
| U3 | `gate9/g9_charone.md` §8, C (l. 199) | Graph classes of C are integral only if e^{t/2}e^{iωt} ∈ End(E_p) = Z (a single common ω). |
| U4 | `ASSESSMENT_RH_2026-10-12.md` §14, char-one bullets (l. 1238-1246) and gate-9 synthesis (l. 1306, 1314) | "Lemma C (Rosati-positive continuous scalings are not map-induced) make[s] this [sign ≠ spectrum] structural." |
| U5 | ASSESSMENT §14, e9 remark (l. 1323) | The one open version of Lemma S (a phase-coupling term at the cone-point end of Y_p × X̃∞) "runs into Hom(E_p, E_q) = 0 and Lemma C". |
| U6 | `gate10/g10_charone.md` §2 "Constraints" (l. 94-96); ASSESSMENT §15 (l. 1384) | "Matching [Lemma C's e^{iωt}] to the corner holonomies forces θ_p = ω log p, the line again"; "Hom(E_p, E_q) = 0 and Lemma C force any cross-prime phase coupling back onto the Kronecker line." |
| (U7) | `gate9/g9_foliated.md` C1-loc (l. 66-70), tension (l. 25-26) | Does not cite Lemma C, but uses the same mechanism: "rotating π ↦ e^{iθ}π keeps MᵀM = pI; the twist is excluded only by integrality". Re-run for consistency. |

Not affected: `g9_automorphic.md` (does not use Lemma C); `g10_theory.md` l. 130 (there ω_p is an unramified character, a
different object); the gate-10 T1-T4 verdicts (they rest on Proposition O and the Fourier split, not on Lemma C; see U6
below).

## 2. Re-running each use with independent ω_p

**Setting (PROVED, elementary).** Take H = ⊕_{p∈P} H_p with H_p ≅ R² and its Hodge metric. Let g_t = exp(tA) with
det g_t|H_p = e^t.
- g_t is conformal for the Hodge metric on every H_p iff A = ½I + ⊕ ω_p J_p, with ω_p ∈ R arbitrary.
- The return map on the closed orbit of length log p, restricted to H_p, is √p·R(θ_p), where θ_p = ω_p log p mod 2π.
- The map (ω_p) ↦ (θ_p) is onto T^P one coordinate at a time.
- A common ω gives the Kronecker line θ = ωℓ, where ℓ = (log p)_p.
- With all primes, the phase space is T^∞ = Hom(Q₊^×, U(1)), the Pontryagin dual of the discrete group Q₊^×. Restricting
  characters from R_d to log Q₊^× gives a surjection from the Bohr compactification bR = Hom(R_d, U(1)) onto T^∞. Because the
  log p are Q-linearly independent, R → T^∞ (τ ↦ (p^{−iτ})_p) is injective with dense image (Kronecker; FROM MEMORY,
  standard).

So "independent θ_p" means "a point of T^∞, the image of a point of bR". The point attached to the zero ordinate γ is the
Kronecker point θ_p = −γ log p. (Convention check below: χ(n) = n^{−iτ} moves the zeros to γ − τ.)

**Assembly (a DEFINITION, so prescribed; this is G1).** Pair the H^{1,0}-eigenvalue √p e^{iθ_p} with f(log n) and its
conjugate with f(−log n), and normalise by p^{−m}·log p as in a Lefschetz formula. This gives exactly the twisted prime term

  W_θ(g) = [H(i/2) + H(−i/2)] + (1/2π)∫ H(t)(Re ψ(¼ + it/2) − log π) dt − Σ_{p^m} log p·p^{−m/2}[e^{imθ_p} f(log p^m) + c.c.],

where f = g ∗ g*, H = |ĝ|², and the end term (archimedean plus poles) is held fixed. At θ = 0 this is Weil's form for ζ.
Nothing in the conformal structure produces the coupling to the end; it is put in by hand.

**U1, candidate C, per prime.**
- P1-P3: formally yes, as before.
- **G1** still fails, for the corrected reason. End(E_p) = Z is discrete, so no continuous family of maps induces
  ½I + ω_p J_p for any ω_p. This is unchanged by freeing ω_p, because discreteness has nothing to do with the phase vector.
- **G2** gets worse. The spectrum is ½ ± iω_p separately for each prime, so even the common-ω constraint is gone.
- **G5** gets worse. Conformality holds for every ω (Prop 1), so the sign is invariant under all of T^P, not just under the
  Kronecker line.
- **G3**: DH cannot be represented at all. Its −F′/F has 51% (n ≤ 100) and 60% (n ≤ 400) of its ℓ¹ mass off the prime
  powers (COMPUTED), so it is not a point of the torus. The candidate therefore "passes" G3 only because it has no DH-specific
  step.
- **G4** is untouched. The end term is the Haar mean (Prop 2), and on the pole-free class it is the archimedean term,
  λ_min = −1.50 (COMPUTED).
- **Verdict unchanged**: it meets all three properties only formally and fails G1, G2, G4 and G5. The exclusion now rests on
  discreteness (G1) plus a twist-invariant sign (G5), not on "Rosati positivity forces the Deligne type".

**U2, what the best candidate E_p lacks.** The old item 1 asked for phases compatible with positivity; every phase vector
is compatible. What is missing is a selector of the phases. Conformality cannot be one (Prop 1). The only selector E_p
offers is integrality:
- End(E_p) ⊗ R = R, so if the return map must be √p times a real endomorphism, then θ_p ∈ {0, π}. That is the 2-torsion
  subgroup of T^P (PROVED, trivial).
- Among the 2^16 sign vectors for primes ≤ 53 (window L = log 54), Weil positivity holds only at θ = 0, up to an error of
  5e−12. The exception is flipping p = 53, whose weight at the edge of the window is about 1e−12. The next best point flips
  47 (edge weight; −3.5e−6), and after that 43 (−3.3e−3) (COMPUTED, X4).
- So "integrality plus Weil positivity" does select ζ among the 2^P integral candidates. But the positivity used is Weil's
  own form, which is G1 again. Integrality alone leaves 2^P candidates, and on them the conformal sign is constant.

**U3.** The integrality condition becomes e^{t/2}e^{iω_p t} ∈ Z for each p. It still never holds for continuous t
(PROVED). Unchanged.

**U4, the gate-9 structural claim.** In corrected form it is stronger. Hodge conformality fixes only the symmetric part of A
(½I); the skew parts ω_p are free prime by prime. So "every sign mechanism controls the modulus √p, never the phase" is now
literally the statement that conformality constrains the symmetric part and nothing else. The synthesis survives with
"Lemma C" replaced by this sentence.

**U5, e9's cone-point coupling.** Without the common-ω constraint, Lemma C no longer forces any coupling. The phases are
uncoupled across primes, and any cross-prime coupling must come from correspondences (Hom(E_p, E_q) = 0, CONJECTURED, gate 9)
or from derived Gram entries (TWOLEG). Same conclusion, now for the correct reason.

**U6, gate-10 angle factor.** Matching the Deligne phases to the corner holonomies now gives θ_p = ω_p log p, which can be
any torus point. So the angle factor X̃∞ really does carry the whole torus, and the sentence "forces the Kronecker line" is
withdrawn. Gate 10's verdicts are unaffected:
- Proposition O ("the end sees only the Kronecker line, as Γ_R(s + iτ)") is a statement about the end's isotropy, not about
  Lemma C.
- The Fourier split says the end is the k = 0 mode.
- Both stand, and with the whole torus available, a conformal sign is blind on all of it (G5).

**U7, C1-loc foliated (multi-prime).** Take a product over split primes of Deninger's CM solenoids with independent π_p.
- Conformality ⇔ |π_p| = √p.
- The phases are fixed by integrality (π_p ∈ O_K, ππ̄ = p), i.e. by Hecke data, which again is discreteness, not positivity.
- This is the correct reading of Lemma C seen from the other side: **the phase selector in every example is integrality or
  discreteness of the endomorphisms, never the sign.**
- Over Q, the E_p have End = Z, so integrality selects only {0, π}^P (U2).

## 3. Bohr-torus analysis

Throughout, V = V(L, centre, K) is a finite test space with supp g ⊂ [0, L].

**Prop 1 (PROVED).** The set of conformal generators {½I + ⊕ω_p J_p} is invariant under ω ↦ ω + δ, for every δ ∈ R^P. So any
positivity that is derived only from per-prime Hodge conformality is T^P-invariant and, by G5 (LY-1), blind to the twist
class.

**Prop 2 (PROVED; exact finite model).** On V, θ ↦ W_θ|_V is a trigonometric polynomial on the finite torus T^{π(e^L)}.
- Its Fourier modes lie only on the axes, k = m·e_p.
- Its Haar mean is E₀ = arch + poles.
- On the pole-free class (ĝ(±i/2) = 0), E₀ is the archimedean term alone.
- No truncation is involved: only n ≤ e^L enter.

**Prop 3 (PROVED, given that E₀|_V is not PSD; COMPUTED λ_min(E₀) = −1.50 on V1; gate 3's band).** Take a unit vector v with
E₀(v) = −c < 0, and let M_v = max_θ |W_θ(v) − E₀(v)|. Then Haar{θ : W_θ(v) ≥ 0} ≤ M_v/(M_v + c) < 1. (The fluctuation has
mean 0 and is bounded below by −M_v.)

**Corollary: no assembly lemma.** No statement of the form "per-prime conformality ⇒ W_θ ⪰ 0" can hold. Conformality holds
at every θ (Prop 1), while W_θ fails on a set of positive Haar measure.

**Prop 4 (PROVED, Weyl).** The line τ ↦ −τℓ is equidistributed in T^{π(e^L)}. So with the end fixed, τ-averages along the
Kronecker line equal Haar averages, and the τ-density of positivity on the line equals Haar(S_L), where
S_L = {θ : W_θ|_V ⪰ 0}.

COMPUTED: over 3000 values τ ~ U[0, 2·10⁴], the quantiles of λ_min (5/50/95%) are −5.42/−4.28/−3.47. At Haar-random
points they are −5.48/−4.26/−3.42.

**Prop 5 (PROVED, gauge).** Modulation g ↦ g·e^{−iτx} gives a unitary equivalence between:
- W_{θ−τℓ}, with the end shifted (Γ_R(s + iτ) and the poles moved), and
- W_θ.

So positivity is constant on the cosets θ + Rℓ, provided the end moves with them. COMPUTED: the identity holds to
2e−9 to 1.7e−8, and fixed the convention that χ(n) = n^{−iτ} sends the zeros to γ − τ.

Consequences:
- The "zero points" θ_p = −γ log p lie on the zeta coset. With the end moving, positivity there is the same as positivity at
  0, so they carry no new information.
- With the end fixed they are ordinary Kronecker points and strongly negative: λ_min = −8.57, −7.63, −7.64, −2.90, −3.02 for
  γ₁ to γ₅ (COMPUTED).
- Positivity at a Haar-generic θ* could transfer only along θ* + Rℓ, a null set that does not contain 0. **So positivity at a
  generic Bohr point implies nothing at the ζ point.** The question is also vacuous, because it does not hold (COMPUTED, §4).

**Prop 6 (PROVED, elementary; the new mechanism).** Let J be complex conjugation, Jg = ḡ, which is antiunitary.
- ζ has real coefficients and an even archimedean weight, and its zeros are symmetric about the real axis. Hence
  W_0(Jg) = W_0(g), so J commutes with W_0 and preserves each of its spectral subspaces.
- Let D_u = (d/dε)W_{εu}|_{ε=0} = Σ_{p,m} u_p·m·log p·p^{−m/2}·2 Im f_g(log p^m), up to sign. Since f_{Jg} = conj f_g, we get
  D_u(Jg) = −D_u(g).
- Let K_η be the spectral subspace of W_0 for eigenvalues ≤ η. Then the compression P_K D_u P_K has a spectrum symmetric about
  0.
- So if this compression is nonzero, with largest eigenvalue c_u > 0, then for both signs of ε,
  λ_min(W_{εu}) ≤ η − c_u|ε| + O(ε²).

COMPUTED on V1 (ker tolerance 1e−8 to 1e−4; dimension 26-29 of 39):
- the compression is indefinite, with symmetric spectrum, in 200 of 200 random directions (median min eigenvalue −0.81);
- along every single-prime axis, ±2.44 at p = 2 down to ±7e−1 at p = 19, and ±1.9e−5 at p = 83. Only p = 89, 97 are
  negligible (edge weight);
- along the Kronecker direction with the end fixed: ±0.55.

Directly: λ_min(W_{εu}) − λ_min(W_0) is about −(0.46 to 1.8)·ε for ε from 1e−3 to 0.3, and 0 of 300 points on spheres of
radius 0.01, 0.03 and 0.1 are PSD.

**Prop 7 (CONJECTURED; COMPUTED support).** For every window, S_L consists of the zeta point alone, apart from primes within the
edge layer near e^L, whose weight vanishes there.

Evidence:
- 0 of 3000 Haar-random θ are PSD (max λ_min −2.18).
- Powell maximisation of λ_min over T^25 from 24 random starts gives local maxima of −0.18, −0.23, −1.1, …; only the start at
  0 reaches 0.
- Starts at radius 0.1-1 around 0 stall at −1e−3 to −8e−2: a corner, as Prop 6 predicts.
- The 2-torsion result of U2.

Conceptual reading (SPECULATIVE beyond the computation):
- With ζ's end held fixed, the torus points are the unramified unitary characters of Q₊^×. The only automorphic ones are
  |·|^{iτ}, and those need the end shifted (Prop 5). Because the class number of Q is 1, ζ is the only Hecke point with ζ's end.
- Over F_q, the analogue would be the finitely many unramified class-group characters plus the closed Kronecker circle, each
  PSD because Weil proved RH for each of them.
- So **the PSD set on the torus is the set of Hecke points (with their own ends), and positivity "selects" ζ only because
  positivity at the Hecke point is RH itself.**

**Near-kernels (COMPUTED, X6).**
- W_0's near-kernel is, by the explicit formula, the annihilator of the characters e^{iγx}. This is where n^{−iγ} enters:
  W_0 = Σ_γ |⟨g, e^{iγx}⟩|² (validated to 6e−9 against 300 zeros).
- At generic θ, the minimal eigenvector of W_θ sits in the archimedean band: 47% of |ĝ|² lies in |t| < 6.29, a band that
  covers 10.5% of the frequency range plotted, against 21% for ζ's own minimal eigenvector. It puts only 1.2% of its mass
  within 0.7 of a zero, although those neighbourhoods cover 30% of the range.
- So generic near-kernels see the archimedean band (G4), not the zeros. They avoid the zeros only because W_0 is large there.

## 4. Numerics (V1: L = log 100, frequencies |t| ≲ 27, pole-free dimension 39, torus T^25; all EXACT for this window)

| object | λ_min | note |
|---|---|---|
| ζ, θ = 0 | 0 (−4e−11; validation error 6e−9) | saturated: 31 of 39 eigenvalues < 1e−3 |
| Haar mean E₀ (= archimedean term on the pole-free class) | −1.503 | gate 3/10 band |
| Haar-random θ (3000) | max −2.18, median −4.26, min −7.67 | 0 PSD |
| Liouville point θ_p = π for all p | −4.27 | |
| Kronecker θ = −γ_jℓ, end fixed (j = 1-5) | −8.57, −7.63, −7.64, −2.90, −3.02 | zero ordinates are not special |
| Kronecker line, end fixed, τ ∈ (0, 60] | all < 0; local minima spaced about 1.45 (≈ 2π/L, a window artefact), not at the zeros | |
| Kronecker with co-moving end | ≡ ζ (gauge, Prop 5) | |
| best non-zero local maximum (Powell) | −0.179 | |
| 2-torsion {0, π}^16, L = log 54 | only θ = 0 (and edge prime 53) | X4 |

**G3 (DH) at height 85.7** (band [69, 102], where DH's off-line zero 0.8085 + 85.6993i sits):

| window | ζ | DH | Haar mean | random θ |
|---|---|---|---|---|
| L = log 100 | +2e−12 (PSD) | **−0.99** | +2.37 (PD) | 0 of 1000 PSD, median −1.61 |
| L = log 400 | −3e−12 (PSD) | **−2.76** | +2.37 (PD) | 0 of 1000 PSD, median −3.36 |

At low height (V1), DH is PSD to −3e−11, because it has no off-line zero below 85.7.

Two lessons:
- G3 is decided by the zero sum at the right height. The per-prime family adds nothing there: DH is not a torus point.
- Even where the end term is positive definite (height 85), every generic θ is indefinite. **Positivity is not "positive
  average plus small fluctuation"; it is an exact cancellation that happens only at θ = 0.**

Validation: W_0 equals the zero sum over 300 cached zeros (`gate0/weil_ladder/zeta_zeros_hp.json`) to 6.7e−9. DH's prime side
(b(n) from the Dirichlet-series recursion, odd archimedean factor, conductor 5) equals DH's zero sum (146 on-line zeros up to
height 229 plus 4 off-line quadruples, `dh_zeros.json`) to 2.0e−8.

## 5. Verdict and what would have to be new

1. **Restatement / twist-average.**
   - The free ω_p trade the Kronecker line for the whole torus T^P.
   - The conformal sign is invariant under the whole torus (Prop 1), so it is blind (G5).
   - The Weil form's own positivity is a condition at an isolated point θ = 0 (Props 6 and 7). Selecting that point is
     inserting ζ (G1).
   - Averaging over the free phases gives the indefinite end term (Prop 2, gate 10).
   - Positivity at generic Bohr points is false and could not transfer anyway (Props 3 and 5).
2. **What the correction changes in the record.**
   - U1-U7 keep their verdicts. Their reasons become: discreteness of End (G1), a twist-invariant conformal sign (G5), and
     integrality as the only phase selector.
   - Gate 10's sentence "Lemma C forces the Kronecker line" is withdrawn. In its place: the X̃∞ angle factor carries the whole
     torus, on which a conformal sign is blind.
3. **What would be new.** A structure whose sign is not twist-invariant and whose sign moves at first order away from θ = 0 by
   its own geometry (Prop 6 is the shape such a sign must have). In other words, the phases must enter through derived Gram
   entries, as TWOLEG states, not through a choice of ω_p. Per prime, the only phase selector we found is integrality of
   endomorphisms. Over Q it gives only {0, π}^P, and choosing among those still needs Weil's own form.

## Citations

- FROM MEMORY (standard): Kronecker/Weyl equidistribution for Q-independent frequencies; Bohr compactification and
  Pontryagin duality; Weil's explicit formula (normalisation checked numerically here against zeros).
- Internal: gate 9 memos (g9_charone §4, §7, §8; g9_foliated C1-loc, citing Deninger math/0505354 as read there); gate 10
  memos (g10_charone Prop O, Fourier split); ASSESSMENT §§14-17; Lemma A converse kernel-checked as MM_polefree_weil_converse
  (#712, per ASSESSMENT §17 review item 6).
- No new external citations are relied on.
