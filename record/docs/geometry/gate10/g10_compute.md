# G10 (compute). Can a correction at the archimedean end see the phases n^{−iγ}? (g10-compute, 2026-10-13)

AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH. Labels: PROVED (argument given here,
elementary), COMPUTED (scripts in `gate10/compute/`, logs and JSON beside them), CONJECTURED, SPECULATIVE, CITED
(bibliographic record checked; statement FROM MEMORY unless said otherwise).

## Verdicts

- **T1 (dependence): NO in the limit; YES at finite cutoff, as an artefact.** The end pieces, 2 log Λ·f(0) and W_∞(f)
  (with its constant ψ(¼) − log π = −5.3721834), are exactly independent of S and of every prime-phase twist (PROVED:
  additivity of the local phases; COMPUTED to the stencil precision). The only S- or θ-dependent piece is the cutoff
  remainder R_S(Λ). For every finite S it tends to 0 faster than any power of Λ (COMPUTED; matches Connes's semilocal
  Theorem 4). Its θ-dependence at finite Λ is large once S is large: 1.08 untwisted against 0.04 for a random Bohr point,
  at S = {p ≤ 50} and Λ = 10. Sharp and smooth cutoffs agree to a few per cent, so the effect is not a shape artefact. It
  is the unresolved part of the S-Euler product: a prime p leaves the remainder once Λ ≳ √p.
- **T2 (origin): the explicit formula, re-read.** In the global limit (S → all primes at fixed Λ), the remainder can
  converge only to the zero sum. In the function-field template it does converge, exactly when every |β| = √q, and the
  limit is the zero sum Σ f̂(θ_ρ). It diverges like (max|β|/√q)^d for off-line fakes and for function-field DH. Over Q
  the untwisted ζ remainder diverges because of the pole (Euler-product coherence at t ≈ 0). A pole-free twist
  (χ₅, or ζ with a test function supported away from t = 0) drifts towards the zero-sum target like (log P)^{−1/2}.
  At P = 3·10⁶ it has not arrived. Nothing in the computation comes from the end's own geometry; the dependence enters
  through the multiplier Π_p γ_p, which is the Euler product.
- **T3 (sign): NO independent sign.** Where the limit exists, it is Weil's form minus poles. It is ≥ 0 on f = g∗g̃
  iff RH, by construction. Whether the limit exists at all is itself a Conrad-type, RH-equivalent condition.
- **T4 (positions): NO for the end; YES only for the zero-sum remainder.** In the function-field template the
  end-localised term is (2N+1)f(0) + Loc_end + (2g−2)f(0). It depends on q and g alone: not on where the Frobenius
  eigenvalues lie, and not even on how many degree-1 places there are (PROVED; COMPUTED identical to 10⁻¹⁰ across
  E/F₂ ss vs ordinary, E/F₃ ss vs ordinary, E/F₁₀₁ with a = −3, 0, −19, and phase fakes). Positions enter only the
  global remainder, whose limit is the zero sum Z(positions) (§3b). The end is blinder than e9's positions filter
  allows: it does not even see counts beyond the genus.
- **DH control.** The semilocal construction does not exist for DH, which has no local factors. DH's end is just (odd
  Γ_R, conductor 5): end constant ψ(¾) − log π + log 5 = −0.6211530, negative band |t| < 1.2116. It is the same end as
  L(s, χ) for an odd character mod 5, so the end cannot separate DH from a genuine L-function. It separates ζ from DH
  only through Γ-type and conductor data, which are modulus data.

| quantity | value (COMPUTED) |
|---|---|
| end constant −W_∞(e^{−u²}) from D̂′(0), S ⊆ {2,3,5,7}, all twists | 2.52515 ± 5·10⁻⁵ (exact value 2.5251491) |
| R_S(Λ), S = {∞}, sharp: Λ = 2, 3, ≥ 10 | −2.9·10⁻⁵, 1.7·10⁻⁷, < 5·10⁻¹⁰ |
| onset Λ* (\|R\| < 10⁻⁶), sharp: S = {∞}, {2}, {2,3}, ≤5, ≤7, ≤13 | 2.55, 3.4, 5.3, 11.4, 23.9, 30–100 |
| onset for S = {∞, p}, Λ*/√p: p = 2, 101, 1009, 10007 | 2.44, 1.77, 1.18, 0.92 |
| R at Λ = 10, S = {p ≤ 50}: untwisted / θ₂ = π / random | 1.08 / 1.37 / 0.042 |
| same, sharp vs smooth (w = 0.3, 1.0) cutoff, untwisted | 1.08 / 1.10 / 1.16 |
| global, smooth cutoff, Λ = 10, P = 3·10⁵: ζ (Gaussian f) | 149 (target −3.77): diverges |
| global, Fejér-tapered, Λ = 10, P = 10³ → 3·10⁶: ζ (f_mod), χ₅ (f_mod) | 0.22 → 0.58 (target 1.2566); 0.21 → 0.82 (target 1.937) |
| function field, L-part, d → ∞: R/Z, sharp degree truncation / Fejér | 1.196–1.203 / 0.998–1.007 (E₂, G₂/F₃; 3 test fns) |
| function field, off-line fake E₂ (\|β\|/√q = 1.11), d = 40; FF-DH3, d = 26 | R = 19.3 (Z = 0.76); R = 2172 (Z = 2.55) |
| function field, full ζ_C (E₂/F₂), d = 16, N = 0: untwisted / random twist | 290 / 4.0 |
| ζ target check: W_∞ − Σ_p Loc_p vs Σ_γ f̂(γ) − poles (300 zeros), f_mod | 1.2566485661 vs 1.2566485661 |

## 1. The exact model (PROVED, elementary; COMPUTED checks)

For finite S ∋ ∞, the K_S-invariant part of L²(A_S/O_S^×) is L²(R, du), with u = log|x|. The reason is that
A_S^×/(O_S^× K_S) ≅ R₊*, and the ideles have full measure in A_S. On this space:
- U(f) is the Fourier multiplier f̂(t);
- the Fourier transform is F_S = J∘M_S, where J reflects u and M_S multiplies by ρ_S(t) = Π_{v∈S} L_v(s)/L_v(1−s), with
  s = ½ + it. This is Tate's local functional equation; |ρ_v| = 1 on the line;
- the twist Λ(p^k) ↦ Λ(p^k)e^{ikθ_p} replaces ρ_p by (1 − e^{−iθ}p^{−(1−s)})/(1 − e^{iθ}p^{−s}), still unimodular. This
  is the LY-1/TWOLEG convention z_p ↦ e^{iθ_p}z_p. The TWOLEG harness had no code yet, so only its stated convention
  was reused.

With P_Λ = 1_{u ≤ log Λ}, a short kernel computation gives

  T_S(Λ) = Tr(P̂_Λ P_Λ U(f)) = −(1/2π) ∫ D̂(τ) W(τ) e^{2iaτ} (τ − i0)^{−2} dτ,  a = log Λ,
  D̂(τ) = (1/2π) ∫ f̂(t) ρ̃(t) conj(ρ̃(t − τ)) dt,  ρ̃(t) = ρ_S(−t).

Here W = 1 for the sharp cutoff and W = e^{−w²τ²} when both projections get Gaussian-CDF edges of width w. The double
pole yields exactly 2a·f(0). The simple-pole term is (1/2π)∫ f̂ (arg ρ̃)′, and arg ρ̃ is a sum over places, so

  T_S(Λ) = 2 log Λ·f(0) − W_∞(f) + Σ_{p∈S} Loc_p^θ(f) + R_S(Λ),  R_S = ∫_{2a}^∞ (β − 2a) D_W(β) dβ.

The first two terms are the end; they involve neither S nor θ (PROVED). R_S is the only non-additive term. Check: for S = {∞} the engine reproduces gate 3's closed form, T(10) = 7.13031933 against
7.13031932 (c1, mpmath). For S = {2}, {2,3}, {2,3,5}, R_S → 0 down to a floor of 6·10⁻⁹ to 9·10⁻⁸ (stencil and
quadrature). That is Connes's Theorem 4 (Selecta Math. 5 (1999) 29–106, arXiv:math/9811068; statement checked in
gate 3).

## 2. T1: growing S and the twist test (COMPUTED, `p1_semilocal.py`, `p1b_single.py`)

Test functions e^{−u²} and e^{−u²/4}. Twists: none, θ₂ = π/2, θ₂ = π, a random Bohr point. Cutoffs: sharp, and
Gaussian edges w = 0.3 and 1.0.

1. The extracted end constant is 2.52515 for every S and θ, up to finite-difference error; it is an identity.
2. R_S(Λ) decays faster than any power; for a Gaussian f, R ~ exp(−c(log Λ)²), since D̂ continues analytically to
   Im τ > 0. The onset grows with S: one prime is resolved once Λ ≳ √p, and at fixed Λ the remainder grows with P
   (Λ = 100: 1.1·10⁻⁷, 0.16, 1.27 at P = 13, 50, 100).
3. At large S the twist changes R by O(1): coherent phases give the largest remainder, and a random Bohr point cancels
   most of it. The three cutoff shapes agree to a few per cent, so this is not a shape artefact. R_S(Λ) is the
   unresolved part of the S-Euler product (S-rationals r ≳ Λ²).
4. As Λ → ∞ the end sees no phase, for every finite S: T1 = NO.

## 3. The function-field template (COMPUTED, exact lattice model; `ff_engine10.py`, `p2b_*`, `p2c_*`, `p2d_*`)

For C/F_q, the degree sector is L²(Z). A place of degree j contributes ρ_{(j)} = L(s)/L(1−s) with q ↦ q^j. The ε-factor
q^{(g−1)(2s−1)} is put on a fixed degree-1 place: the end place, the analogue of x_∞. Multiplicities P_j come from the
point counts by Möbius inversion; for fakes they are non-integer, which is formal but well defined. The cutoff trace is
the finite sum T(N) = Σ_n (2N+1−n)₊ D(n).

- **End-localised term.** The end-localised term is (2N+1)f(0), plus the end place's own Loc, plus the ε-shift
  (2g−2)f(0). By construction it is identical for a true curve and for a fake of the same (q, g); the shift was checked
  to 10⁻¹⁰. The end place cannot see other places' Frobenius phases. This is the model answer **T1 = NO**, in a world
  where RH is a theorem.
- **Finite S.** For finite S the formula is exact for N ≥ N*(S): the remainder is ~10⁻²⁶ beyond N*. For example
  E₃/F₃, d = 3 gives N* ≈ 8 to 12. N* grows with d.
- **Full ζ_C (pole included).** R_d(N) diverges at fixed N like q^{d/2} (E₂: 16 → 71 → 290 at d = 8, 12, 16). A
  random twist of all places of degree ≥ 2 suppresses this to 4.0 at d = 16. This is the same pole-coherence mechanism
  as over Q.
- **L-part (curve relative to P¹).** This is the function-field analogue of a pole-free L-function, and here the
  global limit exists. R_d(N) converges as d → 40 to 320, uniformly in N. The sharp limit is (1+κ)Z with
  κ = 0.196–0.203, the same constant for E₂, G₂/F₃ and three test functions. A Fejér taper of the degree truncation
  gives R/Z = 0.998–1.007. So κ is a Gibbs artefact of truncating the Euler product sharply, and the true limit is the
  zero sum Z = Σ_ρ f̂(θ_ρ). Phase fakes (|β| = √q, wrong angles) also converge, to their own zero sum. Off-line fakes
  and the three gate-1 function-field DH polynomials diverge geometrically (DH3, |β|max/√q = 1.387: R = 7.9, 24, 84,
  307 at d = 8, 12, 16, 20).

The model answer is therefore **T2 = re-read**: the end correction in the global limit is the zero sum, carried in by the
Euler product's tail. The limit exists exactly when the L-polynomial satisfies RH (all |β| = √q; COMPUTED on 5 RH
and 5 non-RH cases). This is a Conrad-type phenomenon (K. Conrad, "Partial Euler products on the critical line",
Canad. J. Math. 57 (2005) 267–297, doi 10.4153/CJM-2005-012-6; bibliographic record checked on Crossref, theorem
content FROM MEMORY). The distinction comes from the convergence of Σ_m β^m q^{−m/2}/m, never from the end.

## 3b. T4 positions (COMPUTED, `p5_positions.py`)

Families with equal (q, g) and different eigenvalue angles, plus a phase fake at angle ±0.3 that no curve has.

| q | curve (trace a) | end term E(N=2) | full R, finite d, N=2 | L-part limit (Fejér) | zero sum Z |
|---|---|---|---|---|---|
| 2 | ss (0) / ord (−1) / fake | 6.0011234677 (all) | 68.3 / 69.2 / 73.5 | 1.455 / 0.773 / 4.755 | 1.460 / 0.776 / 4.793 |
| 3 | ss (0) / ord (−2) / fake | 5.7949356827 (all) | 74.6 / 75.2 / 78.4 | 1.442 / 0.454 / 4.706 | 1.460 / 0.461 / 4.793 |
| 101 | a = −3 / 0 / −19 / fake | 5.1234059740 (all) | 654.3 / 655.0 / 653.7 / 654.1 | 1.002 / 1.275 / 0.062 / 4.005 | 1.141 / 1.460 / 0.109 / 4.793 |

The finite-d full remainder is dominated by the pole, and the eigenvalue positions shift it by only about 1%. The
L-part limit tracks Z(positions). For q = 101 the remaining 10–40% gap is the Fejér bias of a short taper (d = 12).
Positions are seen exactly where the zero sum is, and nowhere in the end.

## 4. The global limit over Q (COMPUTED, `p3_global.py`, `p3b_fejer.py`)

Fixed f, fixed Λ ∈ {10, 100, 1000}, S = {p ≤ P}, P up to 3·10⁵ (sharp truncation, smooth cutoff w = 0.5) and up to
3·10⁶ (log-Fejér taper (1 − log p/log P)₊). The target, if the naive global model (multiplier ≡ 1, so T = 2 log Λ·f(0))
is reached, is R_glob = W_∞ + cond − Σ_all Loc. For ζ and the zero-detecting f_mod(u) = e^{−2u²}cos(γ₁u), this equals
Σ_γ f̂(γ) − poles. Checked against 300 zeros: 1.2566485661 both ways.

- **ζ untwisted, Gaussian f** (weight near t = 0, where the pole acts). Diverges: 0.45, 2.9, 16.9, 62, 149 at
  P = 31, 101, 1009, 10⁴, 3·10⁵. The growth is about √P/log P. In this regime the effective coefficient of log Λ
  drops from 2 to about 1.0, so the end's own 2 log Λ is "not yet in place" until Λ ≳ Λ*(S).
- **χ₅ = (·/5)** (even, same Γ_R; the conductor sits at the place 5). Bounded and drifting. With the Fejér taper,
  f_mod gives 0.21, 0.43, 0.61, 0.76, 0.82 against target 1.937; target − R scales like 4.4·(log P)^{−1/2}. Two-
  parameter extrapolations land at 2.1 to 2.3, the same order as the target, but **convergence is not demonstrated**.
- **ζ with f_mod** (pole suppressed because f̂ ≈ 0 near t = 0). Same behaviour: 0.22 → 0.58 against target 1.257,
  approaching like 2.7·(log P)^{−1/2}.
- **Random Bohr point.** Grows slowly and passes its formal "target" (Fejér, f_mod: 0.07 → 1.03 for P = 10³ → 3·10⁶, against 0.64).
  That target has no zero-sum meaning: there is no functional equation.

Mechanism (CONJECTURED): R_S(Λ) ≈ c·f(0)/ε_S, where ε_S is the width of D̂_S's central peak. That width shrinks
like 1/√P for the pole, like 1/log P for random phases, and stays bounded for an L-function.

## 5. DH (COMPUTED, `p4_dh.py`)

The S = {∞} odd-factor cutoff with conductor phase 5^{−it} obeys the same law, R → 0 (1.2·10⁻⁶ at Λ = 5, ≤ 10⁻¹⁰
beyond). This is DH's entire "end". There is no family of local factors, so the twist test is undefined. The
function-field DH analogues have formal place multiplicities, and their global limit diverges (§3).

## Obstruction, stated precisely

The end contributes only (2 log Λ, W_∞), which are rigid under S, θ and eigenvalue positions. Phases reach the trace
only through R_S(Λ). That remainder is fixed by the S-Euler product, vanishes as Λ → ∞, and in the global limit equals
the zero sum whenever it converges. Its existence is a statement about partial Euler products on the critical line,
and its sign is Weil's.

## Reproduce

`cd gate10/compute`: `t_validate.py`, `p1_semilocal.py`, `p1b_single.py`, `p2b_funcfield.py`,
`p2c_deep.py`, `p2d_gibbs.py`, `p3_global.py smooth 1000000`, `p3_global.py sharp 3000`, `p3b_fejer.py` (~20 min),
`p4_dh.py`. Outputs: `*_out*.json`, `*_log.txt`. `p2_funcfield.py` is superseded (its random-twist L-part was
mis-specified; only its full-multiplier E₂ rows are cited).
