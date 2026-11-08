# DQ-1 R1 memo: chirped quasicrystals and the archimedean phase

R1, research dive, 2026-10-31. AI work by R1 alone: no bb review, no operator read-back. conjecture1_proved = False. **Nothing
here is progress on RH.**

**Labels.**
- **CITED-READ:** read at source this session, with the page.
- **CITED-SECOND:** read only as quoted by a paper that was CITED-READ.
- **FROM MEMORY:** never load-bearing.
- **PROVED-here:** an elementary argument written in this memo. It has not been reviewed.
- **COMPUTED:** mpmath at 30–60 digits, single core, not Arb-certified. The scripts are in `R1/scripts/`, with outputs in `*.out`.

## Verdict

**The direction is dead as a route to RH.** The archimedean phase θ(t) does not defeat F1. It escapes Kronecker–Hurwitz only
through *finiteness*: a Kronecker segment of length about √T inside a torus of dimension π(√(T/2π)). Neither I nor any source I
read has a real-rootedness, FQ or Lee–Yang theory for that regime. Every statement uniform in N that I could find or build is
either RH-strength (F7) or false. In detail:

1. **Fixed support (Lemma L2, PROVED-here, COMPUTED).** With the number of terms N fixed, the chirp does nothing. Far from the
   line, χ(s)D_N(1−s) = O(t^{1/2−σ}) dies. The off-line zeros of D_N(s) + χ(s)D_N(1−s) then track the zeros of D_N(s), whose
   distribution is torus-wide. So bb's Kronecker–Hurwitz lemma applies again, and the result is twist-invariant (checked on ζ
   and on its Liouville twist at N = 3).
2. **Freezing the chirp restores KH (Remark L3).** Freeze the chirp at height T, i.e. drop θ''. The local model is then an
   exponential polynomial with frequencies log(M/n), where M = √(T/2π). By Alon–Cohen–Vinzant Cor 3.3, its global real-rootedness
   is torus-wide on T^{π(N)+1}, archimedean coordinate included.
3. **No coordinate linearises both phases (Remark L1).** The OU / ACV / Kurasov–Sarnak FQ theory is about exponential polynomials
   only, so it is *inapplicable*, not evaded. Even the line side fails OU's density bound (Prop 1), which is F0 from the zero
   side.
4. **The only F1-escaping candidate is false.** That candidate is real-rootedness of the coupled Riemann–Siegel section on its own
   window (C4).
   - It fails at N = 5 (Spira's pair at t ≈ 221, reproduced) and at N = 33 (the Lehmer pair 7005.06/7005.10; this is the LY-1
     zero, reproduced).
   - Correcting the section makes it non-holomorphic. The statement then degenerates into Turing/Gram verification (KT46).
5. **Heat on a chirp is an abscissa shift (Remark L4).** Polymath15's effective formula says that heat time t at height x moves the
   Dirichlet series to Re s* ≥ (1+y)/2 + (t/4) log(x/4π). The arithmetic is erased above x ≈ exp(C/t). This is LY-1 item 4 again,
   and the large-x step is RH-blind absolute convergence (F5).
6. **Finite models inside the paper's kernel class have Λ = +∞ (L5).** Truncated theta kernels Φ_N are decay kernels, but
   Φ_N′(0+) ≠ 0. That gives a t-independent tail −Φ_N′(0)/x², so their real zeros stop near x ≈ 8(N+1)² for every t.

## (i) Literature map

| Source | What it gives R1 | Label |
|---|---|---|
| Gonek, *Finite Euler products and the RH*, arXiv 0704.3448 | ζ_X(s) = P_X(s) + χ(s)·conj(P_X(s̄)) is **not analytic** (p. 16). **Thm 6.2 (p. 18): RH for ζ_X above C_0.** The proof uses only that P_X never vanishes plus **Lemma 6.1**: \|χ(σ+it)\| = 1 with 0 ≤ σ ≤ 1 and \|t\| ≥ C_0 forces σ = ½ (p. 17). Zeros are the solutions of F_X(t) ≡ π (mod 2π), with F_X = −arg χ + 2 arg P_X (41), pp. 18–19. Simplicity comes from F_X′ > 0, i.e. 2Σ Λ_X cos/√n < log(t/2π) (49)–(50), p. 23, under RH and for X < exp(C_3 log t/Φ(t)). The approximation ζ ≈ ζ_X **assumes RH** (Thm 5.1, p. 17). §1, p. 3: "the Euler product prevents … zeros off the line, the functional equation puts them on it." | CITED-READ |
| Roy–You, arXiv 2411.08364 | Z̃_N(s) = Σ_{n≤N} n^{−s} + χ(s) Σ_{n≤N} n^{s−1}, p. 2: **Spira proved RH for Z̃_1, Z̃_2**; **Gonek–Montgomery (IMRN 2013) proved that 100% of zeros are on the line for N ≥ 3** (p. 2). Thm 1.5, p. 4: the a-values at distance > ε from the line number O(U log N/ε) + O(N^{2γ} log(T+U)/ε). Thm 1.8, p. 5: all a-values lie in \|σ\| < σ_a N^γ. | CITED-READ (Spira and GM themselves CITED-SECOND) |
| Jerby, arXiv 2108.03716 | Spira's conjecture: sections ζ_N = Σ ½(n^{−s} + χ n^{s−1}) have zeros only on the line in the region where they approximate ζ (p. 2). **Remark 4.3, p. 15: "Spira observed … ζ_5(s) admits two zeros off the critical line in the region 219 ≤ t ≤ 222"**, inside the RS window [2π·5², 2π·6²]. Collision picture (pp. 12–15). "Repelling re-arrangement ⇒ RH" (pp. 3–4, 19). DH collision at N = 12, which the author calls essential (p. 21). | CITED-READ (Spira's observation CITED-SECOND; reproduced COMPUTED, §C4) |
| D.H.J. Polymath, arXiv 1904.12438 | **Effective RS approximation to H_t** (Thm 1.3, p. 6): b_n^t = exp((t/4) log² n), s* = (1+y−ix)/2 + (t/2)α(…), N = ⌊√(x/4π + t/16)⌋. f_t "has jump discontinuities when N is incremented" (p. 6). **(21): Re s* ≥ (1+y)/2 + (t/4) log(x/4π) − …** Term-wise heat evolution r_{t,n} (eqs. 39–40, p. 17). Barrier criterion (Thm 1.2, p. 2). **Prop 9.1(i), p. 56: for x ≥ exp(C/t), H_t = (1+O(x^{−ct}))M_t(s_+) + (1+O(x^{−ct}))M_t(s_−)**: only the archimedean terms survive. Region (c) is closed by the triangle inequality, f_t = 1 + O(0.955) (p. 42). Euler mollifier (p. 51). Λ ≤ 0.22 (Thm 1.1). | CITED-READ |
| Ki–Kim–Lee (Λ < ½); Rodgers–Tao (Λ ≥ 0) | As stated in Polymath15, p. 2. | CITED-SECOND |
| Olevskii–Ulanovskii, *FQ with unit masses*, arXiv 2009.12810 | Thm 1 (pp. 1–2) and Remark 1 (p. 7): **an N-valued FQ is exactly the zero set of an exponential polynomial with real zeros**. **Prop 1 (p. 2): a positive tempered μ with tempered \|μ̂\| has μ(a,b) ≤ C(1+b−a).** | CITED-READ |
| Alon–Cohen–Vinzant, arXiv 2303.03201 | Thm 1.1 (p. 1) and Cor 1.4 (p. 2): every real-rooted exponential polynomial is a Lee–Yang restriction. **Cor 3.3 (p. 8) is the Kronecker–Hurwitz step:** real-rooted on the line ⇒ the amoeba misses tℓ for all t ≠ 0, i.e. a torus-wide condition. Lemma 2.1 (p. 3, Pólya): real-rootedness forces all frequencies onto one line. | CITED-READ |
| Kurasov–Sarnak 2004.05678; Favorov strip FQs 2408.09563, 2605.10766; 2610.10652 (FQ = sections of Lee–Yang cycles) | Found by search. Abstracts seen, bodies not read. Not used. | not read |
| **FQ / crystalline / real-rootedness theory for chirped, polynomial-phase or non-stationary exponential sums** | **Not found** in two alphaXiv searches (keywords: Fourier quasicrystal, crystalline measure, real-rooted, exponential polynomial, almost periodic, Hermite–Biehler, de Branges). This is not a claim that none exists. | search only |
| Team record | bb's REVIEW_PLAN_DQ1 §1 (the KH lemma). LY-1 gate0: the G_33 zero 0.576484 + 7005.084141i; items 3–4; "line not torus". QC-1 gate0 item 6 and Q1/screen.md §1.2, §5.2: the T4/T5 RS-phase models, real-rooted near the line for ζ; DH and EP5 have near-line off-axis zeros; the χ₅ controls are twist-blind. WALL-6 gate0 (F0, KT38–40, KT46). Λ_χ paper §de Bruijn (decay kernels, strip ⇒ Λ ≤ D²/2). | read this session |

## (ii) Structural remarks and lemmas (the reasons behind the verdict)

### L1. No coordinate linearises the RS object, so the FQ theory does not apply (PROVED-here, elementary)

On the critical line, Z(t) and its sections Z_N(t) = 2Σ_{n≤N} n^{−1/2} cos(θ(t) − t log n) carry two kinds of phase: the
archimedean θ(t) and the arithmetic t log n.

Suppose some reparametrisation t = φ(τ) made both affine in τ.
- From n = 2, φ is affine.
- Then θ∘φ is affine, so θ'' ≡ 0.
- But θ''(t) = 1/(2t) + O(t^{−3}) ≠ 0.

So no Z_N is an exponential polynomial in any variable. OU Thm 1 and ACV Thm 1.1, the only classification of N-valued FQs, cannot
be applied.

The zero side already fails OU's necessary condition. The real zeros of any chirp with θ′ → ∞ have unbounded density,
θ′(t)/π ≈ (1/2π) log(t/2π), against OU Prop 1's μ(a,b) ≤ C(1+b−a).

Unfold with τ = θ(t)/π, the Gram coordinate. The density becomes 1, but the arithmetic frequencies become chirped, t(τ) log n.
- **Consequence:** "chirped quasicrystal" is not a weakened FQ notion of which ζ might be an instance. No such notion exists in the
  literature I read. It would have to be invented, and §(iii) shows what it would have to control.

### L2. The chirped Kronecker–Hurwitz lemma at fixed N (PROVED-here sketch; COMPUTED check)

**Setup.** D(s) = Σ_{n≤N} a_n n^{−s}, a_n real, a_1 = 1, G(s) = D(s) + χ(s)D(1−s). P = the primes dividing some n ≤ N.
P_s(z) = Σ a_n n^{−s} z^{v(n)} on the torus T^P.

**Claim.** Fix ε > 0 and A > ½ + ε. As t → ∞, the zeros of G with σ ∈ [½+ε, A] are, up to o(1), the zeros of D there. Hence the
set of limiting real parts of off-line zeros of G in σ > ½ is the torus set
Σ_N = closure{σ > ½ : ∃z ∈ T^P, P_σ(z) = 0, P_·(z) ≢ 0}, together with its mirror 1 − Σ_N.
- Σ_N is invariant under every twist z_p ↦ e^{iθ_p} z_p.
- So the ζ-model and every real completely multiplicative unimodular twist (Liouville included) have the same limiting off-line
  real-part set.

**Proof sketch.**
- Step 1: on the strip, |χ(s)| ≤ C(t/2π)^{1/2−σ} ≤ C t^{−ε} (Gonek (37), p. 17) and |D(1−s)| ≤ Σ n^{A−1}. So G = D + O_N(t^{−ε})
  uniformly on the strip.
- Step 2 (⊆): if P_σ(z) ≠ 0 on the compact set [½+ε, A] × T^P, then |D| ≥ δ > 0 there (Kronecker density plus continuity). For
  large t, G then has no zeros there.
- Step 3 (⊇): if P_{s_0}(z_0) = 0 with P_·(z_0) ≢ 0, pick a Kronecker sequence x_k with x_k log p → arg z_{0,p}. Then
  D(s + ix_k) → P_s(z_0) locally uniformly, and so does G(s + ix_k), by Step 1. By Hurwitz, G has zeros near s_0 + ix_k. ∎

This is ACV Cor 3.3, or bb's lemma, transported through a perturbation the chirp makes small. The archimedean factor contributes
only in a band |σ − ½| ≪ 1/log t. That band is where Gonek–Montgomery's "100% on the line" lives.

**COMPUTED (`r1_checks.py`, check C).** N = 3, D_3 = 1 + 2^{−s} + 3^{−s}. The torus zeros exist iff 2^{−σ} + 3^{−σ} ≥ 1, i.e.
σ ≤ 0.7878.

| model | zero of D (torus-guided, near t ≈ 10⁵) | zero of G | \|χ\| there |
|---|---|---|---|
| ζ, N = 3 | 0.700218 + 103234.044553i | **0.710829 + 103234.109410i** | 0.129 |
| Liouville twist, 1 − 2^{−s} − 3^{−s} | 0.702802 + 102087.350365i | **0.734736 + 102087.303772i** | — |

Both have an off-line zero where the torus says they should. The twist has no functional equation of its own and gets ζ's χ by
construction, which is exactly the point.

- **QC-1 reading.** This also explains QC-1's "far mirror pairs whenever x > Q". Its "real-rooted on every window tried" for
  x < Q is a short-window statement. L2 predicts that the same fixed-support model fails at other heights.

### L3. Freezing the chirp restores KH (PROVED-here, from ACV Cor 3.3)

**The frozen model.** Near height T, write t = T + u and keep θ(T+u) ≈ θ(T) + u log M, with M = √(T/2π), dropping u²/(4T). Then
Z_N(T+u) becomes
L_T(u) = 2 Re[e^{iφ_T} Σ_{n≤N} n^{−1/2} e^{−iT log n} e^{iu log(M/n)}],
an exponential polynomial in u. Its frequency group is generated by log M and {log p}; for almost every T the generators are
ℚ-independent, so the torus is T^{π(N)+1}, with the archimedean phase φ as one more coordinate.

**Consequence.** By ACV Cor 3.3 (p. 8), L_T is real-rooted on all of ℝ_u iff every torus translate is real-rooted. The torus
translates include the Liouville twist at every archimedean phase.
- So the archimedean *coordinate* is just one more Bohr direction, and it is twist-blind like the others.
- What breaks KH is only the curvature θ'' = 1/(2T). It gives a coherence length |u| ≲ √T.
- The RS cutoff jumps at t = 2πN², which gives windows of length about 4πN ≈ 2√(2πT).
- Both make the relevant set a Kronecker segment of length about √T in dimension π(√(T/2π)) ≈ 2√(T/2π)/log T.

**F1's escape clause names exactly this:** "position of a short Kronecker segment relative to the archimedean phase", as LY-1
recorded. L3 says it is the only escape the chirp offers.

### L4. Heat on a chirp is an abscissa shift that erases the arithmetic (CITED-READ, with a reading)

**What Polymath15 gives.** Polymath15's term-wise heat evolution of the RS expansion (eqs. 39–40, p. 17) is the de Bruijn flow
adapted to the chirp that the brief asks about. It exists and is effective (Thm 1.3, p. 6). Its content:
- (21): heat time t at height x moves the effective Dirichlet series to Re s* ≥ (1+y)/2 + (t/4) log(x/4π).
- Prop 9.1(i), p. 56: for x ≥ exp(C/t), only the n = 1 archimedean terms survive. That is Spira's ζ_1 = 1 + χ, for which RH holds.

**Reading.**
- (a) The chirp couples heat time to height: heat acts as a log-height-dependent shift σ ↦ σ + (t/4) log x. On each fixed window
  it is still the rank-one weight b_n^t, LY-1's Curie–Weiss coupling.
- (b) The large-x step is the triangle inequality at Re s* > 1 (p. 42). That is absolute convergence, RH-blind (F5).
- (c) The finite region x ≲ exp(C/t) is pure computation, and blows up as t → 0. This is LY-1 item 4, "torus-wide HB only for
  x ≥ exp(C/t)", now located inside Polymath15's own proof.

### L5. Truncated theta kernels in the Λ_χ paper's class have Λ = +∞ (PROVED-here; COMPUTED check)

This answers the brief's "can the paper's heat flow be defined for the chirped finite models?" for the one finite model that does
lie in the paper's class.

**The model.** Truncate Riemann's Φ to n ≤ N on u ≥ 0 and extend it evenly:
Φ_N(u) = Σ_{n≤N} (2π²n⁴e^{9|u|} − 3πn²e^{5|u|}) exp(−πn²e^{4|u|}).
- It is continuous, even and not identically zero, with the double-exponential decay. So it is a decay kernel in the sense of
  the Λ_χ paper (`DBN.Gen.DecayKernel`).
- Via x = e^{4u}, H_0^{Φ_N} is a finite sum of upper incomplete gammas: an archimedean-respecting finite model, the
  "Riemann-integral at x ≥ 1" truncation.

**Claim.** For every N and every real t, H_t^{Φ_N} has infinitely many non-real zeros, and its zeros lie in no horizontal strip.
So Λ(Φ_N) = +∞.

**Proof sketch.**
- Truncation breaks the theta functional equation, which is a Poisson summation over *all* n. So the even extension is not
  smooth at 0: Φ_N′(0+) = −Σ_{n>N} (n-th term)′(0) ≠ 0.
- For a smooth decaying f on [0, ∞), integrating by parts twice gives ∫_0^∞ f(u) cos(xu) du = −f′(0)/x² + O(x^{−4}).
- e^{tu²} has derivative 0 at u = 0, so the leading term −Φ_N′(0+)/x² is the same for every t.
- The oscillating part decays like e^{−(π/8 − ε)x}, from the analytic continuation of Φ_N into |Im u| < π/8; standard, FROM
  MEMORY, not load-bearing.
- So the real zeros stop at a finite height. An even entire function of order 1 that is ~c/x² on ℝ is not a polynomial, so by
  Hadamard it has infinitely many zeros, all but finitely many non-real.
- If those zeros lay in a strip, de Bruijn's theorem would make Λ finite, a contradiction. ∎

**COMPUTED (`r1_kernel_trunc.py`; closed form matches quadrature to 12 digits at x = 30).**

| N | Φ_N′(0+) | real zeros of H_0^{Φ_N} on [20, 150] | last real zero | x²H at x = 149 |
|---|---|---|---|---|
| 2 | 8.27e−8 | 7 | ≈ 79.1 | −5.69e−8, tending to −8.27e−8 |
| 3 | 1.39e−16 | 15 | ≈ 130.1 | −5.20e−17 (same sign) |
| 12 (≈ Φ) | 0 to 40 digits | 18 | ≈ 144.1 (continues) | oscillating |

At t = 0.3, N = 3, x = 140: x²H_t = −5.6e−17, the same sign and order as at t = 0.
- The real zeros stop near x ≈ 8(N+1)², since Φ_N′(0) is about e^{−π(N+1)²} and |H_0| is about e^{−πx/8}. This is the same √x
  scale as the RS cutoff.

**Reading.**
- Inside the paper's class, a finite archimedean model never has a finite de Bruijn–Newman constant.
- What makes Λ finite for ξ is the global (all-n) functional equation, i.e. the evenness and analyticity of Φ at 0.
- This complements bb's remark that Dirichlet-coefficient heat has no N → ∞ limit. Neither truncation side (Dirichlet or kernel)
  gives a family Λ_N → Λ.
- Not RH-relevant. It is recorded because it fixes what the paper's machinery can and cannot be applied to.

## (iii) Candidates

For each candidate: the exact statement, its relation to strip contraction, the FILTER score with the failing line named, and a
probability. The probabilities are for "contains RH-relevant, ζ-specific content passing F1–F9". Where marked, they are also for
"the statement is true".

### C1. Fixed-N chirped sections (Spira; Gonek–Montgomery; Roy–You): the archimedean factor as a real-rootedness device

**Statement.** For fixed N ≥ 3, Z̃_N(s) = D_N(s) + χ(s)D_N(1−s) has 100% of its zeros on σ = ½ (GM, CITED-SECOND). Its off-line
zeros at height ≥ T_0 are asymptotically the torus zeros of D_N, by L2.

**Relation to strip contraction.** The zeros lie in |σ| < σ_a N^γ (Roy–You Thm 1.8). An entire, even version would then have a
finite Λ by de Bruijn. But Z̃_N is meromorphic: χ has poles at s = 1, 3, 5, …. It is not in the paper's decay-kernel class. The finite
model that is in that class (L5) has Λ = +∞.

**FILTER.**
- **F1 FAIL** (L2: the limiting off-line set is torus-wide and twist-invariant; COMPUTED on the Liouville twist).
- F2 n/a (no FQ claim).
- F3 n/a.
- F4 n/a.
- **F5 FAIL**: the off-line zeros are Montgomery-type zeros of the truncation.
- **F6 FAIL**: it separates nothing. Any real-coefficient D_N behaves the same (Roy–You Thm 1.6 needs only real a_n).
- F7: no RH content to restate.
- F8, F9 n/a.

**Probability.** 0 (< 1%) for RH relevance. About 90% that L2 is correct as stated: it is elementary, but unreviewed.

### C2. Gonek's model RH: a finite Euler product plus the archimedean modulus

**Statement.** For t ≥ C_0, ζ_X(s) = P_X(s) + χ(s)·conj(P_X(s̄)) has all its zeros on σ = ½ (Thm 6.2, CITED-READ).

**Observation (PROVED-here, from Gonek's own proof).** The proof uses only P_X ≠ 0 and Lemma 6.1. So it holds verbatim for
F(s) + χ(s)·conj(F(s̄)), for **any** nowhere-vanishing F:
- F ≡ 1 (Spira's ζ_1 = 1 + χ);
- the Liouville product Π_{p≤X}(1 + p^{−s})^{−1}, a model of ζ(2s)/ζ(s), which has no functional equation with χ and has poles at
  the zeros of ζ;
- G's and TW's formal Euler products (WALL-6), whose limits have off-line zeros.

**Relation to strip contraction.** None: ζ_X is not analytic (p. 16), so it is outside the paper's class.

**FILTER.**
- **F1 FAIL** (twist-invariant: every twist of P_X is still zero-free).
- **F5 FAIL**: the off-line-free property is exactly "a finite Euler product never vanishes", the RH-blind step of QC-1 item 4.
- **F6**: it separates DH, since a sum of two products can vanish (Gonek §11, p. 39), at the right axiom. But it **FAILS on G and
  TW**: model RH holds for objects with off-line zeros, so single pole and Ramanujan are invisible.
- **F7 FAIL**: transfer to ζ needs RH (Thm 5.1 "Assume the Riemann Hypothesis").
- F8: it does not address AH.

**Probability.** 0.

### C3. Chirp-adapted de Bruijn flow and a height-dependent strip contraction

**Statement (a formalisation target, not a theorem about ζ).** Polymath15's Thm 1.2 criterion, with the effective A + B
approximation, rebuilt on top of the Λ_χ paper's de Bruijn layer. Hypotheses: (i) RH to height X/2; (ii) a zero-free region for
H_{t_0} beyond X; (iii) a barrier at X for 0 ≤ t ≤ t_0. Conclusion: Λ ≤ t_0 + y_0²/2.

**Relation to strip contraction.** It is the height-dependent refinement of D ⇒ Λ ≤ D²/2: a strip D at large x is bought with
heat (L4), and the bounded region with computation.

**FILTER.**
- F1 PARTIAL: heat is coupled to log x, not purely torus-wide. But the large-x half is torus-wide (Re s* > 1).
- **F4 PARTIAL/FAIL**: at fixed height it is the Curie–Weiss weight b_n^t. Its only global feature is the abscissa shift.
- **F5 FAIL**: large x is closed by absolute convergence.
- **F7 FAIL as an RH route**: t_0 → 0 needs X ~ exp(C/t_0) → ∞, which is RH verification to unbounded height.
- F6: it runs on any L-function with an RS expansion, DH included. DH's Λ is finite and positive. A barrier calibrates
  nothing, since it is numerics.

**Probability.** 0 for RH. As infrastructure it is a modest, reusable Lean target (Polymath15's Thm 1.2 has a short dynamical
proof) that the user may or may not want.

### C4. Window-local real-rootedness of the coupled RS section (the only candidate that escapes F1)

**Statement C4.** For every N, G_N(s) = D_N(s) + χ(s)D_N(1−s) has only zeros with σ = ½ in its own RS window
2πN² ≤ t ≤ 2π(N+1)². Equivalently, Z_N has exactly N-many sign changes there, in the sense of the N(T) increment. (This is the
classical-AFE half of Spira's conjecture as Jerby reports it.)

**Why it escapes F1.** The window is a Kronecker segment of length about 4πN in dimension π(N). KH needs density, and density
fails. Twisted sections are not constrained on the same window. The coupled cutoff N = ⌊√(t/2π)⌋ ties the top frequency
log(M/N) ∈ [0, log(1+1/N)) to the archimedean frequency. This is the "line, not torus" structure LY-1 recorded.

**Relation to strip contraction.** None directly: windowed, piecewise-analytic objects have no de Bruijn theorem.

**FALSE (COMPUTED, `r1_checks.py` A/B and `r1_checks2.py`):**

| N, window | ζ zeros in range | Z_N sign changes | off-line zero of G_N |
|---|---|---|---|
| 5, [157.1, 226.2]; scan [214, 226] | 7 (214.547, 216.170, 219.068, **220.715, 221.431**, 224.007, 224.983) | 5 (misses 220.715 and 221.431) | **0.609411 + 221.078884i** (\|G\| = 4e−30), i.e. Spira's pair, reproduced |
| 33, [6842.4, 7263.4]; scan [7004.9, 7005.3] | 2 (7005.062866, 7005.100565: the Lehmer pair) | **0** (Z(mid) = +0.00397, Z_33(mid) = −0.0660; error 0.070) | **0.576484126 + 7005.084141i**, identical to LY-1's regime ζ_33 zero |

**Variant C4′ (corrected).** Add the first RS correction (−1)^{N−1}(t/2π)^{−1/4} C_0(p), with
C_0(p) = cos 2π(p² − p − 1/16) / cos 2πp. The Lehmer pair comes back: zeros 7005.06294 and 7005.10049, against ζ's 7005.062866
and 7005.100565; the corrected value at the midpoint is 0.003937 against Z = 0.003967.
- But p = frac √(t/2π), so the corrected sum is not holomorphic, and "real-rootedness" has no off-line meaning.
- C4′ reduces to "the corrected real function has the N(T)-predicted number of sign changes, window by window". That is a
  Turing/Gram verification certificate. Its uniform form is RH (KT46), plus a quantitative lower bound on |Z| between close zeros
  that is not known.

**FILTER (C4 / C4′).**
- **F1 PASS formally**: the only candidate here that names what breaks Bohr translation-invariance (finite window plus coupled
  cutoff).
- F2 n/a.
- F3 n/a.
- F5 n/a.
- **F6**: QC-1's T4 data suggest that RS-phase models separate DH and EP5 (near-line off-axis zeros, CERT at 10⁴) from ζ. But
  QC-1 attributed that separation to the Euler-product lemma (LY-1 Thm C), not to any named step. Not calibrated on G, TW or PT2.
- **C4 is FALSE.**
- **C4′ is F7 (FAIL)**: it is RH-verification-shaped and carries no mechanism.
- F8 n/a.

**Probability.** C4 true: 0, since refuted. C4′ RH-relevant: < 0.5%.

### C5. Jerby's dynamic collisions and "repelling re-arrangement" (record only)

**Statement (Jerby's conjecture, p. 19).** Reordering the summands B_n(s) of the section in reverse on certain index intervals
avoids every collision of consecutive zeros. This "would imply RH" (pp. 3–4).

**FILTER.**
- **F7 FAIL**: it is RH-equivalent by the author's own reduction, and no mechanism is offered.
- F6: the claimed DH difference (an "essential" collision at N = 12, p. 21) is a figure, not a step, and is uncalibrated.
- F1: windows, as in C4.

**Probability.** About 0. It is heuristic, and nothing in it can be checked short of verifying RH zero by zero.

## (iv) The single most promising candidate and its cheapest falsifier

**Candidate: C4, in its corrected form C4′.** It is the only object in this direction that escapes F1 rather than ignoring it,
and it is honest about where the ζ-specific information is: the position of a √T-long Kronecker segment relative to the
archimedean phase.
- Its uncorrected form is already falsified, cheaply, by the literature and by us: Spira's pair at t ≈ 221; G_33 at
  7005.084141i.
- **Cheapest falsifier for C4′:**
  - take the known close pairs (Lehmer-type) at heights 10⁶–10¹²;
  - compare |Z(midpoint)| with the size of the first omitted RS term, |C_1|(t/2π)^{−3/4};
  - a single pair where the C_0-corrected sum loses the pair kills C4′ at that correction order.
- **Expected outcome.** Under GUE heuristics the smallest gaps up to T are about T^{−1/3} mean spacings, so |Z(mid)| is roughly
  T^{−2/3}, against an omitted term of about T^{−3/4}. That is too close to call: FROM MEMORY, heuristic, not load-bearing.
- **Even if C4′ survived, it would not be a mechanism.** It would be a statement that Turing's method succeeds with a fixed RS
  order, i.e. F7.

## (v) What is NOT new

- RH for Spira's ζ_1, ζ_2, and Spira's off-line pair for ζ_5 (1960s, via Jerby).
- Gonek–Montgomery's 100% on the line (via Roy–You).
- Gonek's ζ_X model RH, and its mechanism (|χ| = 1 only on the line, plus P_X ≠ 0).
- Gonek's phase-monotonicity criterion F_X′ > 0 for simple zeros: the clean form of "the archimedean phase outruns the arithmetic
  phase".
- Polymath15's chirp-adapted heat flow, the abscissa shift (21), and the arithmetic erasure for x ≥ exp(C/t) (Prop 9.1).
- Ki–Kim–Lee; the Kronecker–Hurwitz step (ACV Cor 3.3; bb's lemma); OU's classification and density bound.
- The G_33 off-line zero at 0.576484 + 7005.084141i (LY-1, reproduced here).
- The T4/T5 RS-phase screen (QC-1).
- **New on the record, all modest and unreviewed:**
  - L2, the fixed-N chirped KH lemma. It is plausibly folklore; Gonek–Montgomery itself was not read.
  - The freezing remark L3.
  - The no-linearisation remark L1.
  - L5.
  - The numerical confirmations above.

None of these is progress on RH.

## Files

- `R1/scripts/r1_checks.py`, `r1_checks.out`: Spira's N = 5 window, the Lehmer pair at N = 33, and the fixed-N lemma with its
  Liouville twist.
- `R1/scripts/r1_checks2.py`, `r1_checks2.out`: the G_33 zero, and the C_0-corrected RS sum at the Lehmer pair.
- `R1/scripts/r1_kernel_trunc.py`, `r1_kernel_trunc.out`: the L5 check.
