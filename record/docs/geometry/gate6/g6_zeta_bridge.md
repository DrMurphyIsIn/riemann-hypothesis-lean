# G6. The de Branges family and Weil's form for ζ: what the h → 0 limit is

2026-10-12. Code, logs and outputs: `gate6/zbridge/` (`wdamp.py`, `run_ladder.py`, `verify_direct.py`,
`kernel_check.py`, `k0_zero_sum.py`, `mono.py`, `out/`). Labels: PROVED, COMPUTED, CONJECTURED, SPECULATIVE.
conjecture1_proved = False. This is research, not a proof of RH, and nothing in it is progress on RH.

Notation. h = σ − ½. Ξ(t) = ξ(½ + it). E_h(z) = ξ(½ + h − iz) = **Ξ(z + ih)**, E_h^#(z) = Ξ(z − ih). Θ_h = E_h^#/E_h.
τ_h(t) = 2 Re ξ'/ξ(½ + h + it) (the gate-5 time delay with d = 2h). Test functions g on [−L, L], f = g ∗ g̃,
ĝ(t) = ∫ g(u) e^{itu} du, H_f = |ĝ|². W is Weil's form exactly as in `weil_arb.py`, so W(f) = Σ_ρ H_f(t_ρ), t_ρ = −i(ρ − ½).

## Main statements

1. **There are three natural normalisations, and each has an exact limit (PROVED, elementary).**
   (a) *Unnormalised kernel:* K_h/h → K_0(x, y) = (1/π)[Ξ(x)Ξ'(y) − Ξ'(x)Ξ(y)]/(x − y), locally uniformly, with error
   O(h²). The limit is the Bezoutian of Ξ and Ξ'. Its diagonal is (Ξ'² − ΞΞ'')/π = Ξ²·(−(log Ξ)'')/π, which is the
   Laguerre expression.
   (b) *Normalised diagonal (de Branges phase form):* M_h(g) = ∫|ĝ|² K_h(x,x)/|E_h(x)|² dx = (1/2π)∫|ĝ|² τ_h. It needs
   **no rescaling**: M_h → Σ_{β=½} |ĝ(γ)|².
   (c) *Normalised double integral (model-space projection):* ⟨P_{Θ_h} φ, φ⟩ = 4πh Σ_γ |φ(γ + ih)|² + O(h²) under RH.
2. **Exact identity (PROVED, elementary):** for every h > 0 that is not equal to some β − ½,
   M_h(g) = W(f·e^{−h|u|}) − 4 Σ_{β−½>h, γ>0} ∫₀^{2L} f_e(u) cosh((β − ½ − h)u) cos(γu) du.
   So the de Branges phase form *is* Weil's form on the Poisson-damped test function, minus an explicit term from zeros
   to the right of ½ + h. That term is empty for h > θ − ½ = 0.374957 (unconditionally, by Liu), and it is empty for all
   h > 0 under RH. The pole terms are damped in the same way: H(±i/2) → ∫ f e^{−h|u|} 2cosh(u/2). No separate pole term
   appears.
3. **The h → 0 edge is not Weil's form unconditionally.** Off-line zeros drop out of the limit of (b): the limit is the
   on-line zero measure, which is ≥ 0 whatever the truth of RH. The limit equals W iff there are no off-line zeros.
   Weil's form survives as a limit only in normalisation (a): ⟨f,f⟩_0 = Σ_ρ c_ρ(f) c̄_{ρ*}(f)/π, which is W composed
   with a linear map f ↦ g_f. K_0 is positive semidefinite ⇔ Ξ − iΞ' is Hermite-Biehler ⇔ RH.
4. **(−log Ξ)'' is the first-order term (PROVED under RH, COMPUTED).** dM_h/dh at h = 0 equals
   (1/π)·f.p.∫|ĝ|²(−(log Ξ)'') = −W(|u| f) (Hadamard finite part). On ĝ ∈ Ξ·(…) this is exactly the diagonal of K_0.
5. **Numerics, ζ (COMPUTED, Legendre class, N = 64/96, 768-1024 bits).** ‖M_h − W‖₂ = c_L h + O(h²) with
   c_L = 0.384, 2.19, 4.5-4.9 at L = 0.5, 1, 1.5: convergence is linear. The bottom eigenvalue of M_h is
   **λ_min(M_h) ≈ τ_h(0) = 2ξ'/ξ(½ + h) ≈ 0.0924 h**, approached from above as L grows (ratio 1.006 at L = 1.5). It is
   strictly increasing in h at every L. W's own λ_min (9e−7, 3e−28, 8e−56) is invisible at every h ≥ 1e−3. The form
   itself is **not** monotone in h: dM/dh has 23-29 negative eigenvalues out of 64.
6. **DH (COMPUTED, N = 160, 1536 bits).** On L ∈ {1, 1.5, 1.75}, both W_DH(f e^{−h|u|}) and the true DH de Branges form
   are positive for every h ∈ [0.001, 1], with λ_min ≈ 0.4h-0.5h. Weil's failure at L = 1.75 (−2.0e−23 even, −6.7e−21 odd)
   exists only at h = 0. Removing the ten census off-line zeros (t ≤ 505) lifts it to −1.2e−31, which is truncation
   noise. The de Branges failure (τ_h < 0 near off-line ordinates) is a different failure: it is O(h) in size and
   needs L ≳ 10 to resolve. It is not the L ≈ 1.713 Weil failure.
7. **Interpretation: a restatement, not a source.** The h-family is a rigid imaginary translation of the zero set. It is
   not a flow, and zeros neither move nor attract. Its only monotonicity runs *upward* (positivity at h implies
   positivity at every h' > h), and that is the half-plane statement itself. The flow that does move the threshold is
   the de Bruijn heat flow: h*(t)² ≤ h*(0)² − t/2, which gives Λ ≤ (2θ − 1)²/2 = 0.2812, already on main. Rodgers-Tao
   (Λ ≥ 0) rules out running any such flow backwards to h = 0 with slack.

## 1. The limit

**1.1 Kernel on the line (PROVED).** The functional equation and the reality of Ξ give E_h(x) = Ξ(x + ih) and
conj E_h(y) = Ξ(y − ih) for real x, y. So

K_h(x, y) = [Ξ(x + ih)Ξ(y − ih) − Ξ(x − ih)Ξ(y + ih)] / (2πi(y − x)),

which is real and symmetric on R². The numerator is odd in h, so K_h/h = K_0 + h²R_h with R_h entire and locally bounded.
COMPUTED (`kernel_check.py`, 40 digits): (K_h/h − K_0)/K_0 divided by h² is constant to 4 digits for h = 0.4 down to 0.01,
at six points including the diagonal at γ₁ (constants 0.045, 0.044, 0.135, 1.69, 0.223, 4.73).

**1.2 What K_0 is (PROVED).** By Hadamard, Ξ'/Ξ(z) = Σ_ρ 1/(z − t_ρ), summed in ± pairs. The divided difference of
−Ξ'/Ξ is Σ_ρ 1/((x − t_ρ)(y − t_ρ)), which converges absolutely. Hence

K_0(x, y) = (1/π) Σ_ρ Ξ_ρ(x) Ξ_ρ(y),   Ξ_ρ(z) = Ξ(z)/(z − t_ρ) (entire).

COMPUTED (`k0_zero_sum.py`): with 300 zeros plus a density tail this matches direct evaluation to 2e−7 to 8e−5. For a
test function f on the spectral line, ⟨f,f⟩_0 = (1/π) Σ_ρ c_ρ(f) conj c_{ρ*}(f), where c_ρ(f) = ∫ f Ξ_ρ and t_{ρ*} = conj t_ρ.
Set ĝ_f(z) := π^{−1/2} ∫ f(y)(Ξ(y) − Ξ(z))/(y − z) dy. This is entire, it equals c_ρ/√π at every zero, and it is O(1/z)
in the strip, so it is admissible. Therefore

⟨f,f⟩_0 = Σ_ρ ĝ_f(t_ρ) ĝ_f^*(t_ρ) = W(g_f ∗ g̃_f)   (PROVED modulo the routine admissibility check, unconditionally).

On-line zeros give |c_γ|² ≥ 0. Each off-line pair gives a hyperbolic 2 × 2 block, i.e. one negative square. So K_0 ⪰ 0
⇔ RH. This is consistent with de Branges: E_h ≈ Ξ + ihΞ', and Ξ + iεΞ' is Hermite-Biehler iff Ξ has only real zeros.
The diagonal (Ξ'² − ΞΞ'')/π is the Laguerre expression of Csordas-Varga. Its positivity on R is necessary for RH, and
the gate-5 numerics show it is negative at all ten DH off-line ordinates. Weil's form survives this normalisation, but
only after composing with f ↦ g_f, a map built from Ξ itself. Nothing positive is gained.

**1.3 The phase form and the exact identity (PROVED).** de Branges' phase φ_h satisfies φ_h' = πK_h(x,x)/|E_h(x)|². Also,
d/dx arg ξ(½ + h + ix) = Re ξ'/ξ, so K_h(x,x)/|E_h|² = τ_h(x)/2π. Partial fractions give

τ_h(t) = 2π Σ_ρ sgn(h − δ_ρ) P_{|h−δ_ρ|}(t − γ_ρ),   δ_ρ = β − ½,  P_a = (a/π)/(x² + a²).

Poisson smoothing by P_a is multiplication by e^{−a|u|} in u-space. Group each zero with its partner 1 − ρ̄ (same γ,
δ → −δ). The pair contributes ∫ f e^{iγu} e^{−h|u|} 2cosh(δu) to W(f e^{−h|u|}). It contributes the same to M_h when
h > |δ|, and ∫ f e^{iγu}[e^{−(h+δ)|u|} − e^{−(δ−h)|u|}] when δ > h. The difference is −∫ f e^{iγu} 2cosh((δ − h)u),
which is statement 2. For h > ½ an independent proof is the Dirichlet series: the prime weights become Λ(n)n^{−½−h},
the digamma term becomes the Poisson extension Re ψ((½ + h + it)/2), and 1/s + 1/(s − 1) give the damped pole terms.

COMPUTED check that uses no zeros and no primes (`verify_direct.py`): direct quadrature of (1/2π)∫ĝ_jĝ_k τ_h, with ζ'/ζ
from mpmath on t ≤ T, against the explicit-formula matrix from `wdamp.py` at L = 1. The agreement is 4e−5 to 7e−4 at
T = 200 for h = 0.6, 0.4, 0.2, and 7e−6 to 5e−5 at T = 400 (h = 0.4), matching the truncated tail. The code reproduces
`weil_arb.WeilForm` at h = 0 to 1e−132.

Limits. As h → 0 each off-line pair contributes P_{h+δ} − P_{δ−h} → 0, while on-line zeros give P_h → δ_γ. So
M_{0+}(g) = Σ_{β=½}|ĝ(γ)|², and M_{0+} − W = −Σ_{β>½}[H_f(t_ρ) + H_f(t̄_ρ)]. The edge of the normalised family is the
on-line counting measure, and it is positive for ζ and for DH alike.

**1.4 First order: −(log Ξ)'' as a multiplier (PROVED under RH).** ∂_h(P_h ∗ φ)|₀ = −|D|φ, so

dM_h/dh|₀ (g) = Σ_γ (−|D||ĝ|²)(γ) = (1/π) f.p.∫ |ĝ(y)|² Σ_γ (y − γ)^{−2} dy = (1/π) f.p.∫ |ĝ|² (−(log Ξ)'') = −W(|u| f).

This is the precise sense of "τ_h/2h → −(log Ξ)''" (gate 4, gate 5). The pointwise limit is −(log Ξ)''. As a form it
needs the Hadamard finite part at the zeros, unless ĝ vanishes there. In that case it is ∫|ĝ/Ξ|²(Ξ'² − ΞΞ'')/π, the
diagonal of K_0, and this is how (a) and (b) are linked. Since −(log Ξ)'' ≥ −(log Ξ)''(0) = 2Σ_γ γ^{−2} = 0.04621 on R
(COMPUTED in gate 5 for t ≤ 10⁴), the bottom eigenvalue is ≥ 0.0924h·‖g‖² to first order on the near-kernel, and this
bound is attained as L → ∞.

**1.5 The model-space form (COMPUTED under RH).** The regular kernel (1 − Θ_h(x) conj Θ_h(y))/(2πi(y − x)) is the
projection P_h onto K_{Θ_h}. Under RH, Θ_h is a Blaschke product with zeros γ + ih (mean type 0). On φ = ĝe^{iLt} ∈ H²,
`kernel_check.py` (600 zeros, L = 1, N = 12) gives ‖Q/(4πh) − Z‖/‖Z‖ = 0.67, 0.46, 0.28, 0.16, 0.069, 0.035 at
h = 0.4 … 0.01, where Z is the matching zero sum. The rate is ≈ 3.5h. The unnormalised form is this form evaluated at
φ = Ē_h f, which is how (a) and (c) are linked.

## 2. ζ numerics on the Legendre class (COMPUTED)

The de Branges form here is M_h = W(f e^{−h|u|}). By statement 2 this equality is unconditional for h > 0.375. Below that
it holds on the RH-verified range: an off-line zero at height T would change entries by roughly e^{2L(δ−h)}/T², which
is about 1e−24 for T > 3·10¹². So below h = 0.375 the matrices are RH-verified only to about that size. That is far
above the 1e−28 to 1e−56 near-kernel eigenvalues of W, and far below the O(h) eigenvalues of M_h.

λ_min (even block) and τ_h(0) = 2ξ'/ξ(½ + h):

| h | L = 0.5, N = 64 | L = 1, N = 64 | L = 1.5, N = 96 | τ_h(0) | ‖M_h − W‖₂/h, L = 1 |
|---|---|---|---|---|---|
| 0.4 | 3.972e−2 | 3.748e−2 | 3.7176e−2 | 3.6958e−2 | 1.64 |
| 0.2 | 2.001e−2 | 1.875e−2 | 1.8593e−2 | 1.8483e−2 | 1.89 |
| 0.1 | 1.009e−2 | 9.378e−3 | 9.2976e−3 | 9.2418e−3 | 2.03 |
| 0.05 | 5.078e−3 | 4.690e−3 | 4.6490e−3 | 4.6210e−3 | 2.11 |
| 0.02 | 2.044e−3 | 1.876e−3 | 1.8597e−3 | 1.8484e−3 | 2.16 |
| 0.01 | 1.025e−3 | 9.382e−4 | 9.2989e−4 | 9.2420e−4 | 2.18 |
| 0 (= W) | 9.35e−7 | 2.5e−28 | 8.3e−56 | 0 | — |

* Rate: linear. ‖M_h − W‖₂/h → 0.384, 2.19, 4.87 (N = 96) at L = 0.5, 1, 1.5. The constant grows with L and N because
  −W(|u|f) is unbounded on the full class.
* Bottom eigenvalue: monotone increasing in h at every L, odd blocks included. It is pinned to the symbol minimum
  τ_h(0) (ratio 1.006 at L = 1.5, h = 0.1). W's near-kernel is lifted at first order and its bottom vector reshuffles
  (overlap² with W's bottom vector at h → 0+: 1.00, 0.72, 0.54). This is degenerate perturbation theory inside the
  near-kernel cluster.
* The form is not monotone (`mono.py`): M_{h₂} − M_{h₁} is indefinite for every pair tested, with 23-29 negative
  eigenvalues out of 64. dM/dh has eigenvalues from −0.34 to +0.38 (L = 0.5) and from −4.5 to +4.1 (L = 1.5). Lifting a
  bump at a zero lowers the form; filling a gap raises it.
* Positivity for h < 0.375 is conditional on RH. Numerically it is RH-verified only to the heights the class resolves
  (N/L ≈ 64-128), far inside the verified range.

## 3. DH control (COMPUTED, N = 160, 1536 bits)

P_h := W_DH(f e^{−h|u|}). M_h := P_h + C_h, where C_h is the correction of statement 2 from the ten census zeros
β > ½ + h, t ≤ 505 (`gate5/num/out/dh_census.json`). Even and odd λ_min:

| h | L = 1: M | L = 1.5: M | L = 1.75: P | L = 1.75: M | corrections active |
|---|---|---|---|---|---|
| 0 | 3.43e−5 | 2.86e−18 | **−2.00e−23 / −6.67e−21** | −1.2e−31 / −1.8e−28 | 10 |
| 0.001 | 5.42e−4 | 4.29e−4 | 4.157e−4 | 4.158e−4 | 10 |
| 0.01 | 5.10e−3 | 4.27e−3 | 4.154e−3 | 4.154e−3 | 10 |
| 0.1 | 4.95e−2 | 4.24e−2 | 4.143e−2 | 4.143e−2 | 9 |
| 0.3 | 1.43e−1 | 1.26e−1 | 1.237e−1 | 1.237e−1 | 4 |
| 0.4 | 1.89e−1 | 1.68e−1 | 1.645e−1 | 1.645e−1 | 0 |

* Weil's failure at L = 1.75 reproduces gate 3 (−2.0019e−23 at N = 160). It lives only at h = 0. Any h ≥ 0.001 lifts the
  near-kernel by about 0.41h, 18 orders of magnitude more than the failure.
* At h = 0, subtracting the off-line terms takes λ_min from −2e−23 to −1e−31. The remainder is at the level of the
  missing zeros (t > 505, β > 1 (Saias-Weingartner), δ < 0.004). So the L ≈ 1.713 failure is carried by the census
  off-line zeros, as gate 3 found. It is not visible in the de Branges limit at all, because that limit drops them.
* The true DH de Branges form is indefinite for every h < ½ as a form on all of PW (statement 2 and gate 5: τ_h < 0 near
  every off-line ordinate with δ > h, and zeros with β > 1 exist). The Legendre class at L ≤ 1.75 does not resolve this.
  At h = 0.1 the negative region at 85.70 has width of order 0.3 and depth about 2, so seeing it needs L ≳ 10 and
  N ≈ 86L. CONJECTURED (Szegő-type, standard): λ_min(M_h)/‖g‖² → inf_t τ_h(t) as L → ∞, so the threshold in h is
  β_max − ½ within the resolved height, e.g. 0.3085 for t < 240.
* So the two failures are different objects. Weil's form fails at h = 0, at the 1e−20 scale, through off-line H(t_ρ)
  terms. The de Branges family fails at O(h), through Poisson dips, and the dips vanish as h → 0.

## 4. Interpretation: is there anything beyond a restatement?

**Monotonicity (PROVED, trivial).** The kernel K_h is positive iff ξ ≠ 0 on Re s > ½ + h, which is monotone *upward*
in h. Downward monotonicity at the edge is exactly RH, so it gives no new information.

**Convexity or flow (PROVED negative for these forms).** E_h(z) = Ξ(z + ih) translates the zero set rigidly. In u-space
the phase form is multiplication of f by e^{−h|u|}: a Poisson (harmonic-extension) semigroup in t, not a heat flow on Ξ.
Nothing moves and nothing attracts. The form is not monotone (§2), so no Lyapunov argument applies to it. The
monotonicity of λ_min is the monotonicity of τ_h(0) = 2ξ'/ξ(½ + h). Its convexity in σ to the right of ½ for all t is
Lagarias's positivity (Re ξ'/ξ > 0 on Re s > ½ ⇔ RH), and the related monotonicity of |ξ| is Sondow-Dumitrescu.

**Relation to Λ (PROVED, de Bruijn; statement from memory).** In the Rodgers-Tao normalisation H_t(z) = ∫ e^{tu²}Φ(u)cos(zu)du,
de Bruijn's theorem says the strip |Im z| ≤ Δ shrinks to |Im z| ≤ √(Δ² − 2t) under the heat flow. In our variables,
H_t gives a de Branges family for h > h*(t), with h*(t)² ≤ h*(0)² − t/2. This is the one known flow that carries
positivity *downward* in h, and it does so by moving in t > 0, away from ζ. With Liu's h*(0) ≤ 0.374957 it gives
Λ ≤ 2h*(0)² = (2θ − 1)²/2 = 0.28119, already on main (Liu Lean rebuild). The required converse would go: positivity at
(t, h) gives positivity at (t − ε, h' < h). Rodgers-Tao's Λ ≥ 0 shows that H_t has non-real zeros for every t < 0, so
the backward flow leaves every de Branges family. Csordas-Smith-Varga's Lehmer-pair bounds show how sharply this happens:
close pairs of zeros collide under backward flow ("zeros attract"). A monotone flow in h that preserved positivity
downward would be a new zero-free half-plane at each step, i.e. the gate-5 target restated. None of the cited results
supplies it, and Λ ≥ 0 says there is no slack at t = 0 for a perturbative one.

**What is new here (to the project; literature status UNCHECKED).** (i) The exact finite-h identity of statement 2,
which makes "Weil = edge of de Branges" precise and isolates the off-line correction. (ii) The fact that the normalised
edge drops off-line zeros, so the family's limit is unconditionally positive and Weil's form is *not* its edge unless
RH holds. (iii) The fact that only the Ξ-weighted (Bezoutian) normalisation keeps Weil's indefinite structure, and it
does so via the map f ↦ g_f. Statement 2 is the explicit formula on the line ½ + h and is surely known in some form.

**For the function-field companion (CONJECTURED, by the same algebra).** Over F_q the normalised edge should be
Σ_{|α|=√q}|p(α)|². That is Weil's Toeplitz form only when every |α_j| = √q, so for the β = 0.85 fake it is positive,
while T6 is −8.8e5. The O(h) Bezoutian limit, Bez(P, P'), should reproduce T6's off-circle terms through the analogue
of g_f. A check on `s3_funcfield_filter.py` data would test this.

## Citation status

Crossref listings checked (title, journal, volume, pages): de Bruijn, Duke Math. J. 17 (1950), 10.1215/s0012-7094-50-01720-0;
Newman, PAMS 61 (1976) 245-251; Csordas-Smith-Varga, Constr. Approx. 10 (1994) 107-129; Csordas-Varga, Adv. Appl. Math. 11
(1990) 328-357; Lagarias, Acta Arith. 89 (1999) 217-234; Lagarias, Acta Arith. 120 (2005) 159-184; Sondow-Dumitrescu, Period.
Math. Hungar. 60 (2010) 37-40; Rodgers-Tao, Forum Math. Pi 8 (2020), 10.1017/fmp.2020.6; Polymath, Res. Math. Sci. 6 (2019).
Contents from memory, not reread: de Bruijn's strip-shrinking theorem, Csordas-Varga's Laguerre-inequality criterion,
de Branges' book (1968) and the phase identity φ' = πK(x,x)/|E|², Saias-Weingartner. Liu's θ is from the project record.
