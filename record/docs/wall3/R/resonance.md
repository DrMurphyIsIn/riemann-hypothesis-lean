# WALL-3 track R: can the resonance method lower-bound F1's recurrence set?

2026-10-14 (header originally said 10-15; corrected). Track R of WALL-3 (lead: session e4). AI work by one agent; reviewed by bb (corrections applied, see "Review applied"). Not progress on RH.
conjecture1_proved = False.

Labels: PROVED (argued here; same-session, so unverified), COMPUTED (script path), ARB, CITED-READ (read in the source
text; files in `R/refs/`), CITED-ABS, FROM MEMORY, CONJECTURED, SPECULATIVE. Nothing here is KERNEL.

Inputs: `wall3/PLAN.md`; `wall2/F1/effective.md` with its "Review applied" section (Lemma 1, (W), E(T), Prop. A, KT19);
`wall2/gates/gate0.md`; harness `wall2/H/` (README).

## 00. Target and scope (stated first, per the auditor's framing notes)

- **Target, and why it is a weak one.** F1's (W) for every disc is ⇔ RH. So this track aims only at the **weakest
  version** that would still be a finding: **one fixed hypothetical disc D = {|s − ρ0| ≤ r}, one fixed (arbitrarily
  small) power δ, and a sequence T → ∞**, i.e. meas E_m(T) ≥ T^{θ*(β0−r)+δ} for that one disc. A weaker range was also
  considered: any power below T^{θ*}, i.e. meas E(T) ≥ T^{c} with c > 0. That would be **no finding at all**, since by
  F1 Lemma 1 it is consistent with density and does not contradict anything.
- **Bug rule.** Any step below that seemed to deliver the full lower bound was to be treated as a bug before it was
  treated as a finding. None did. Every route gives 0 at the main term (§2), so the bug rule was never triggered.
- **Order of work.** The KT14 calibration was run before the ζ case (§3: the EP5 scan and the tilted EP5 model were the
  first computations). The mechanism fires for EP5. DH was not run; see §3.5.
- **The reduction from "large values" to E(T)** is written out step by step in §2.0, with the place where each step
  loses.

## 0. Summary

1. **What the method is (§1, CITED-READ).** Every resonance argument read here has the same skeleton. A positive weight
   |R(t)|²Φ(t/T) turns "max ≥ mean" into a lower bound. Both means are then evaluated by their *diagonal* (the terms
   with mk = n). Off-diagonal terms are either shown to be small (short resonators, N ≤ T^{1−ε}: spacing of log n) or
   dropped because they are ≥ 0 (long resonators: Φ̂ ≥ 0 and non-negative coefficients). Measure statements come from
   splitting the mean at the threshold and dividing by an *upper* bound (sup|R|², a higher moment, or sup|ζ|²).
2. **The model main term is a tilted Bagchi expectation (§2.2, PROVED, standard).** Under the Bohr correspondence
   n^{−iτ} ↔ X^n, the diagonal of ∫D(τ)|R(τ)|²Φ for a Dirichlet series D is E[D(X)·|f_R(X)|²] (Parseval), with
   f_R = Σ r(n)X^n, and ν_R = |f_R|²/‖r‖₂² · Haar ≪ Haar for every r ∈ ℓ² (trivial).
   - "τ-average = ν_R-expectation" is a *theorem* (Lemma R1) only for a **fixed** resonator on finitely many primes
     with f_R continuous (e.g. Σ|r| < ∞).
   - For the T-dependent resonators that real proofs use, "main term = ν_R-expectation" is a **definition**: it is the
     Parseval diagonal, and for a non-Dirichlet functional it is a convention.
3. **Obstruction (§2.3–2.5, PROVED).**
   - (bump route) For any object with density in the strip, the zero-carrying ball has Haar measure 0, hence
     ν_R-measure 0, for every r. So every *model* main term at the recurrence ball is 0. What remains is the finite-T
     (off-diagonal / discrepancy) part, which no known method bounds from below. This is a corollary of KT19.
   - (moment route) Functionals the method *can* evaluate (Dirichlet series, |·|², GCD sums) give, through Markov or
     any moment inequality, P(near-coincidence) ≥ 0 only: their diagonals are moments of a law supported above the
     Rouché threshold.
   - (log route) The only resonance-compatible formula that contains zeros is Selberg's convolution formula for log ζ,
     in which the zeros are an error term. Bondarenko–Seip (2018) Thm 2 assumes RH to remove it, and Selberg/Tsang
     bound it from above unconditionally by density estimates. Either way it is an error term. This is a
     state-of-the-art obstruction, not a theorem. Resonating it gives the
     zero term only as (unknown mean of log|ζ|) − (diagonal); the only known bound on the first is Jensen's, which is an
     upper bound, and produces density theorems, not recurrence.
   - Scale is **not** the obstruction: Aistleitner's Theorem 2 gives power-of-T measures T^{2α−1−β} for large values,
     with M ≍ log T resonating primes, the same budget as F1 §3.1. The obstruction is the *type of event*: a large value
     of a non-negative-coefficient Dirichlet series is charged by every tilt; a near-coincidence at a zero is charged by
     none.
4. **Calibration (§3, COMPUTED + ARB).**
   - EP5 (charged): the mechanism fires. Resonance-weighted recurrence density matches the tilted model
     (scan 1.6e−3 vs model 2.15e−3 at P = 13, ρ = 0.5; unweighted 1.88e−4 vs 1.75e−4). Three new EP5 recurrences are
     Arb-certified (§3.4).
   - ζ with an artificial zero-carrying target: no hit in τ ≤ 6000 (min sup/m = 3.69), model min sup/m ≥ 3.4 for
     every tilt. The resonator tilts toward the base point, which moves ζ(·+iτ) *away* from the target (top-weight
     shifts: sup/m ≥ 6.5).
   - ζ with a charged (non-vanishing) target at the same radius: hits at density 1.5e−4, boosted by the tilt.
   - BZ: no hit in τ ∈ [1, 150] for any weight (§3.3).
   - It uses neither the FE nor integrality at the main term. (The FE does enter Soundararajan's measure conversion,
     through the fourth-moment *upper* bound; §1.2.) So it fails for DMV/BZ for the same reason it fails for ζ.
5. **Verdict: NO**, with proposed kill test **KT23 (tilt test)**, §4. Its escape clause is again (W).

## 1. What the resonance method proves, and where its positivity comes from

### 1.1 The sources (CITED-READ unless marked; arXiv texts in `R/refs/`)

The arXiv versions were read. The journal volumes and years given with each title are FROM MEMORY.

- **Soundararajan, "Extreme values of zeta and L-functions", Math. Ann. 342 (2008)**, arXiv:0708.3990.
  - Thm 1: for large T there is t ∈ [T,2T] with |ζ(½+it)| ≥ exp((1+o(1))√(log T/log log T)). Uniformly in
    3 ≤ V ≤ ⅕√(log T/log log T), meas{t ∈ [T,2T] : |ζ(½+it)| ≥ e^V} ≫ T(log T)^{−4} exp(−10V²/log(log T/(V² log V))).
    (The constants in the exponent are transcribed from the pdftotext rendering; the shape is what matters here.)
  - Mechanism, eq. (1): M1 = ∫|R(t)|²Φ(t/T)dt, M2 = ∫ζ(½+it)|R(t)|²Φ(t/T)dt, with R = Σ_{n≤N} r(n)n^{−it},
    Φ ≥ 0 supported in [1,2]. "Plainly max_{T≤t≤2T}|ζ(½+it)| ≥ |M2|/M1."
  - Evaluation, eqs. (2)–(4): for N ≤ T^{1−ε}, M1 = TΦ̂(0)(1+O(T^{−1}))Σ|r(n)|², and, inserting
    ζ(½+it) = Σ_{k≤T}k^{−½−it} + O(T^{−½}) (Titchmarsh Thm 4.11), M2 = TΦ̂(0)Σ_{mk=n≤N} r(m)r̄(n)/√k + O(T^{½}Σ|r|²).
    The off-diagonal terms mk ≠ n are O(T^{−2}) each because T|log(mk/n)| ≫ T^ε.
  - Theorem 2.1: max_r of the diagonal ratio is exp((1+o(1))√(log N/log log N)), attained by multiplicative r supported
    on squarefree n, r(p) = L/(√p log p) on L² ≤ p ≤ exp(log² L).
  - Measure version, eq. (8): split M2 at e^V, then Cauchy–Schwarz twice:
    meas{|ζ| ≥ e^V} ≫ |M2|⁴ / (T log⁴T · (∫|R|⁴Φ)²). It uses the **upper** bound ∫|ζ|⁴ ≍ T log⁴ T and the diagonal
    of ∫|R|⁴ (N ≤ T^{½−ε}).
- **Aistleitner, "Lower bounds for the maximum of the Riemann zeta function along vertical lines", Math. Ann. 365 (2016)**,
  arXiv:1409.6035.
  - Thm 1: for fixed α ∈ (½,1), max_{0≤t≤T}|ζ(α+it)| ≥ exp(c_α(log T)^{1−α}/(log log T)^α), c_α = 0.18(2α−1)^{1−α}.
  - Thm 2: with F_{α,τ} = {t ≤ T : |ζ(α+it)| ≥ exp(τ(log T)^{1−α}/(log log T)^α)} and 0 < τ < (2α−1)^{1−α}/6,
    **meas F_{α,τ} ≥ T^{2α−1−β}**, β = (6τ)^{1/(1−α)}.
  - Method (§2–3): Hilberdink's version ∫|ζ(α+it)|²|A(t)|²dt, A = Σ_{b∈B} b^{it}, B the 2^M squarefree products of
    the first M primes, M = (2α−1)log₂T for Thm 1 (M = ⌈β log₂T⌉ for Thm 2, §5); the diagonal is a GCD sum Σ gcd(b_k,b_ℓ)^{2α}/(b_k b_ℓ)^α. Aistleitner
    thins B to well-separated representatives (Lemmas 3–4) and introduces "a weight function w(t) … which guarantees
    that the contribution … of those indices for which mb_k/(nb_ℓ) ≈ 1 is non-negative".
  - Measure (§5): ∫_{F}|ζA|² ≫ main term once the complement is bounded by the threshold times ∫|A|²; then divide by
    sup|ζ|² ≪ T^{2−2α} (convexity) and sup|A|² ≤ K². **Both are upper bounds.**
- **Bondarenko–Seip, "Large greatest common divisor sums and extreme values of the Riemann zeta function", Duke Math. J.
  166 (2017)**, arXiv:1507.05840. max_{T^β≤t≤T}|ζ(½+it)| ≥ exp(c√(log T log₃T/log₂T)), c < min(½,1−β)^{½}. The
  resonator has |M′| ≤ T^κ terms but is much longer than T. Φ is Gaussian with Φ̂ > 0, and the key step is "all the
  terms in the sum are positive, so that we could sum over a suitable subcollection of them": off-diagonal terms are
  **dropped by positivity**, not estimated.
- **Bondarenko–Seip, "Extreme values of the Riemann zeta function and its argument", Math. Ann. 372 (2018)**,
  arXiv:1704.06158.
  - Lemma 1: ∫ζ(σ+i(t+u))K(u)du = Σ K̂(log n)n^{−σ−it} + 2πK(−t−i(1−σ)) (convolution; avoids the reflected term).
  - Lemma 2 (Selberg, in Tsang's form): ∫log ζ(σ+i(t+u))K(u)du = Σ Λ(n)/log n · K̂(log n)n^{−σ−it}
    **+ 2π Σ_{β>σ} ∫_0^{β−σ} K(γ−t−iα)dα** + O(V(t)). "Thus on the Riemann hypothesis, (7) reduces to" the Dirichlet
    series alone.
  - Theorem 2 (the S(t), S₁(t) results) is **conditional on RH** for exactly this reason.
  - Two quotations matter below: "Our version of the resonance method only catches large positive values of the real
    part of a Dirichlet series whose coefficients are all nonnegative"; and "we have so far been unable to establish any
    reasonable estimate for the measure of the set on which corresponding large values are taken".
- **de la Bretèche–Tenenbaum, "Sommes de Gál et applications", Proc. LMS 119 (2019)**, arXiv:1804.01629. Thm 1.1:
  Γ(N) = sup_{|M|=N} S(M)/N = L(N)^{2√2+o(1)}, L(x) = exp(√(log x log₃x/log₂x)). Thm 1.4: max_{T^β≤τ≤T}|ζ(½+iτ)| ≥
  L(T)^c for c < √(2(1−β)). §5 runs the resonance method on |ζ(½+it)|² via a convolution formula with the pole terms
  −2πζ(1∓2it)F(…). Same skeleton; sharper GCD-sum input.
- Voronin (1988), Hilberdink (2009), Montgomery (1977), Balasubramanian–Ramachandra: as described in the papers above
  (second-hand). Not read.

### 1.2 The skeleton, and where each ingredient enters (PROVED as a reading of §1.1)

Write dμ_R = |R(t)|²Φ(t/T)dt and E_R[·] = ∫·dμ_R / ∫dμ_R.

| step | content | ingredient |
|---|---|---|
| (S1) positivity of the weight | μ_R ≥ 0, so max F ≥ \|E_R[F]\| and μ_R{F > V} > 0 if E_R[F] > V | none (analysis) |
| (S2) mean values: short resonators | off-diagonal terms negligible when T\|log(mk/n)\| ≫ T^ε; needs N ≤ T^{1−ε} and \|log(a/b)\| ≥ 1/max(a,b) | **integrality** (spacing of log n); for Beurling systems, a separation hypothesis that BZ fails (H README: log-gaps 5e−14) |
| (S2′) positivity of off-diagonals: long resonators | Φ̂ ≥ 0, a(k) ≥ 0, r(n) ≥ 0, so every term Φ̂(T log(mk/n))r(m)r(n)a(k)/k^σ ≥ 0 can be dropped | **non-negative coefficients** of the functional; no integrality for the lower bound (M1's upper bound still needs well-spaced support) |
| (S3) the diagonal | Σ_{mk=n} a(k)r(m)r̄(n); with r multiplicative it factors as an Euler product / GCD sum | multiplicativity of a(k) (for ζ, a ≡ 1: the Euler product) makes it computable; non-negativity makes it large |
| (S4) analytic input | Titchmarsh Thm 4.11 (σ ≥ ½, x ≍ T), or a convolution formula (BS 2018, dlBT) | analytic continuation and growth only. The FE is **not used at the main term (S1–S4)** for ζ in the t-aspect. It does enter at σ = ½ through the measure conversion (S5): the bound ∫|ζ(½+it)|⁴ ≪ T log⁴T used in Soundararajan's (8) is proved via the approximate FE (Ingham, Heath-Brown; FROM MEMORY). It enters there only as an **upper** bound. At σ > ½ (Aistleitner) the convexity bound comes from Titchmarsh 4.11, and no FE is needed. (The FE is also used in Soundararajan's family results, Thms 2–3, through the approximate FE of L(½,χ_d).) |
| (S5) measure conversion | split at the threshold, divide by an **upper** bound: sup\|R\|², ∫\|R\|^{2p}, ∫\|ζ\|⁴, sup\|ζ\|² | upper bounds only |

So the positivity is (S1) + (S2′). (S1) is fake-blind. (S2′) needs only a(n) ≥ 0, which EP5 (r_Q(n) ≥ 0), EPQ2, BZ,
DMV and every Beurling system have; DH does not (its coefficients take the values ±1, ±κ). The Euler product enters only
through (S3), to make the optimisation explicit. Integrality enters only in (S2) as an *upper* bound on error terms.

What the method proves, in one line: **a lower bound for E_R[Re D] for a Dirichlet series D with non-negative
coefficients, hence large values of Re D, and (via S5) a measure lower bound for the superlevel set {Re D > V} or
{|ζ| > V}.**

## 2. Design attempts aimed at E(T)

Fix a hypothetical zero ρ0 of an object F (ζ or a fake), D = {|s − ρ0| ≤ r} as in F1 Lemma 1, C = ∂D, target
g = F|_C, m = min_C|g|, E = E_m(T) = {τ ≤ T : max_C|F(·+iτ) − g| < m}. Let B = {h : max_C|h − g| < m} (an open ball in
C(C)), and Ψ: H → [0,1] continuous with Ψ ≤ 1_B (a smooth bump of the Rouché functional).

### 2.0 From "large values" to a uniform-approximation event: the reduction, step by step (PROVED; each loss named)

What resonators deliver (§1.2): a lower bound for E_R[Re D] with D a Dirichlet series with non-negative coefficients,
hence μ_R{Re D > V} > 0, and after (S5) a lower bound on meas{Re D > V} (or on meas{|ζ(α+it)| > V}).

What F1 needs: meas E(T), where E(T) = {τ ≤ T : sup_{s∈C}|F(s+iτ) − g(s)| < m} and g = F|_C has a zero inside C. This
is a **uniform-approximation (sublevel) event on a whole circle, around a zero-carrying target**.

The reduction has to pass these steps. At each step the best available move is written down, with what it loses.

1. **Sup over the circle → finitely many or averaged quantities.** E needs control at every s ∈ C. The resonance method
   handles one point or one average at a time.
   - Best move: Cauchy/Poisson. sup_C|h|² ≤ ((r2+r)/(r2−r))·mean_{C2}|h|² for h = F(·+iτ) − g analytic on |s−ρ0| ≤ r2.
   - Loss: a constant factor (r2+r)/(r2−r) in the threshold, θ = m²(r2−r)/(r2+r). A second, hidden loss: F's model must
     converge on the larger disc, so r2 < β0 − ½. Not fatal.
2. **A sublevel condition → a superlevel condition (two-sided → one-sided).** "mean_{C2}|F(·+iτ) − g|² small" expands
   as H2 = A(τ) − 2Re c(τ) + const, with A(τ) = mean_{C2}|F(s+iτ)|² and c(τ) = mean_{C2}F(s+iτ)ḡ(s).
   - Smallness of H2 needs **Re c large** *and* **A not large**: a lower bound on one Dirichlet series and an **upper**
     bound on another, at the same τ's.
   - Loss: resonance supplies only the first. The second has to come from an upper-bound tool (a GCD-sum diagonal of A),
     and only *on average* over μ_R, not on the set where Re c is large.
3. **Coefficients lose their sign.** Re c has coefficients a(k)·mean_{C2}k^{−s}ḡ(s), which are complex and depend on
   the target.
   - Loss: the positivity of off-diagonal terms (S2′) is unavailable, and with it every long-resonator technique
     (Bondarenko–Seip, dlBT). Only short resonators (N ≤ T^{1−ε}, (S2)) remain, so the main term is the diagonal.
4. **Mean → measure on the small-H2 set.** From E_R[H2] one gets μ_R{H2 < θ} only through Markov or another moment
   inequality, i.e. only if E_R[H2] < θ.
   - Loss: **fatal.** The diagonal of E_R[H2] is a tilted-model expectation (Lemma R1, §2.2). For a density object the
     model law of H2 is supported on [θ, ∞) (Prop. R3), so every moment inequality returns 0.
   - Numerically the move fails even for EP5: E_tilt[H2]/θ ≥ 4.1 (§3.2).
5. **Bypassing 2–4 with a bump Ψ ≤ 1_B of the uniform event itself.**
   - Loss: **fatal, at the model main term.** The bump *is* evaluable. By Stone–Weierstrass, Ψ is a uniform limit of
     polynomials in finitely many values F(s_j+iτ) and their conjugates; each is a generalised Dirichlet series with a
     diagonal. For fixed R those diagonals converge to E_{ν_R}[Ψ(F(·,X))], which is 0 at the zero-carrying ball (Prop.
     R2). So the step dies for the same reason as step 4 (the model gives 0), not because Ψ is out of reach.
     (Corrected after review.)
6. **Bypassing via zeros (winding = zero count).** Use log F and the Selberg convolution formula.
   - Loss: **fatal in the current state of the art; not an impossibility theorem.** The zero term is the method's
     error term. BS 2018 Thm 2 assumes RH, and Selberg/Tsang bound it from above unconditionally. By Littlewood's lemma
     a lower bound for it is a lower bound for a mean of log|F|, i.e. small-values control, which no known tool gives
     (§2.5).
7. **Measure conversion (S5).** Divide by sup|R|² or by an L^p norm.
   - Loss: the factor ∫dμ_R/(T sup|R|²). It is ≤ 1 always, and ∏(1−ρ)/(1+ρ) for soft-freezing resonators (§3.1, column
     LB: 1.88e−4 → 2.2e−6 at P = 13, ρ = 0.5).
   - Not fatal for a power-type target, but it means (R-W) is never weaker than (W) (§2.1).

**Where it is lost.** The reduction dies at step 4 (the moment route) and at step 5 (the bump route), both on the
**model** main term: an absolutely continuous tilt of a law that gives the zero-carrying ball probability 0. It dies at
step 6 (the log route) for want of any small-values tool. The only route not closed is a T-dependent resonator whose
|R_T|²-weighted τ-law is far from ν_{R_T} at finite T, i.e. the escape clause of KT23 (§4). Steps 1, 2, 3 and 7 lose only constants or techniques.

### 2.1 The exact inequality any resonance attempt gives (PROVED)

(S5) with the sup conversion: for every resonator R,

  meas E ≥ ∫Ψ(F(·+iτ))|R(τ)|²Φ(τ/T)dτ / sup|R|² ≥ ∫Ψ(F(·+iτ)) dμ_R / (Σ|r(n)|)².

With Hölder instead (as in Soundararajan's (8)): meas E ≥ (∫Ψ dμ_R)^{p′} / (∫|R|^{2p}Φ)^{p′/p}.

Normalisation (made explicit after review): 0 ≤ Ψ ≤ 1_B, so Ψ(F(·+iτ)) ≤ 1_E(τ), and 0 ≤ Φ ≤ 1 supported in
[1,2]. Combined with F1 Lemma 1, the left side is a priori ≤ 2r·N(β0 − r, 2T + γ0 + r). So the resonance numerator always
satisfies

  ∫Ψ dμ_R ≤ sup|R|² · 2r · N(β0 − r, 2T + γ0 + r) ≤ (Σ|r|)² T^{θ*(β0−r)+o(1)}.          (2.1)

Here θ* is the best *proved* density exponent. With the true exponent the statement is tautological.

**The resonance form of F1's (W)** is therefore: for some R and δ > 0,

  (R-W)  ∫Ψ(F(·+iτ)) dμ_R ≥ sup|R|² · T^{θ*(β0−r)+δ},
         equivalently (since ∫dμ_R ≈ TΦ̂(0)‖r‖₂² for short R)  E_R[Ψ] ≥ T^{θ*−1+δ} · sup|R|²/(Φ̂(0)‖r‖₂²).

The factor sup|R|²/‖r‖₂² lies in [1, #supp r]. Note that (2.1) does **not** forbid E_R[Ψ] = Θ(1) for a resonator of
length N ≥ T^{1−θ*}: density does not prevent a long resonator from concentrating on E. The question is only whether
anything can *evaluate* E_R[Ψ].

(R-W) ⇒ (W) by the sup conversion, and with R ≡ 1 it *is* (W). A resonator is a reweighting: by (2.1) it never creates
measure, and the conversion loses the factor ∫dμ_R/(T sup|R|²) (= ∏(1−ρ)/(1+ρ) for the resonators of §3; COMPUTED
column LB in §3.1). It can only help if ∫Ψ dμ_R is **computable** when meas E is not. §2.2–2.5 ask whether it is.

### 2.2 The resonance diagonal is a tilted Bagchi model (PROVED; standard Bohr correspondence)

Let X = (X_p) be Steinhaus (Haar on T^∞), X^n = ∏X_p^{v_p(n)}, and for r ∈ ℓ² put f_R(X) = Σ r(n)X^n. n ↦ X^n is
injective (unique factorisation), so the X^n are distinct characters, orthonormal in L²(Haar); f_R ∈ L² (Riesz–Fischer)
with ‖f_R‖₂ = ‖r‖₂, and

  ν_R := |f_R(X)|²/‖r‖₂² · dHaar  is a probability measure, **absolutely continuous with respect to Haar**.

**Scope of what follows (corrected after review).** ν_R ≪ Haar is a statement about a measure on T^∞, true for every
r ∈ ℓ². It is not by itself a statement about τ-averages.

For a Dirichlet series D(τ) = Σ c_k k^{−iτ} the diagonal of ∫D dμ_R is TΦ̂(0)Σ_{mk=n} c_k r(m)r̄(n) =
TΦ̂(0)‖r‖₂² · E_{ν_R}[D(X)], with D(X) = Σc_kX^k: this is (S3) read through Bohr's dictionary n^{−iτ} ↔ X^n
(Parseval on T^∞; it needs D(X)|f_R(X)|² ∈ L¹, or absolute convergence of the diagonal sum. For the identity only
injectivity of n ↦ X^n is needed, which is unique factorisation; for a Beurling system it needs the log p_j
to be Q-independent, a.s. true for BZ, CONJECTURED for DMV as in F1 §4.2).

Integrability. ζ's Bohr lift *is* in L² (indeed H²) for σ > ½: ‖ζ(σ,X)‖₂² = ζ(2σ) < ∞, and all moments are finite there.
The integrability issue is on the **resonator side**: for general r ∈ ℓ², f_R lies in L² but need not lie in any
L^{2+ε}, so D·|f_R|² can fail to be integrable. At σ = ½, ζ(½,X) ∉ L², and the diagonal is that of a T-truncated
polynomial, i.e. a T-dependent model.

For a **fixed** resonator with f_R continuous on finitely many coordinates, the full τ-average statement holds, not just
its diagonal:

**Lemma R1 (tilted limit law; PROVED from Bagchi's theorem).** If R is fixed (independent of T), supported on P-smooth
n, with f_R ∈ C(T^{π(P)}) (e.g. Σ|r(n)| < ∞, which the soft-freezing resonators satisfy: Σ|r| = ∏(1−ρ)^{−1}), and F has a
vertical-shift limit law F(·,X) in H(D′) jointly with (p^{−iτ})_{p≤P} (true for ζ, EP5, BZ in the strips where their
models converge), then for every bounded continuous Ψ on H(D′)

  (1/T)∫_0^T Ψ(F(·+iτ))|R(τ)|²dτ → E[Ψ(F(·,X))|f_R(X)|²] = ‖r‖₂² · E_{ν_R}[Ψ(F(·,X))].

*Proof.* (τ ↦ (F(·+iτ), (p^{−iτ})_{p≤P})) converges in law to (F(·,X), (X_p)_{p≤P}) (Bagchi's joint law, which
already contains these X_p), and (h, x) ↦ Ψ(h)|f_R(x)|² is bounded continuous. ∎

What Lemma R1 does **not** cover:
- general ℓ² r on infinitely many primes, where R(τ) is only Besicovitch-B² almost periodic and the τ-average against
  |R|² is not even defined without truncation (for Σ|r| < ∞ truncation recovers the statement);
- T-dependent resonators (Soundararajan's N = T^{1−ε}; Aistleitner; BS; dlBT), for which there is no limit law. For
  those, "main term = ν_{R_T}-expectation" is the Parseval diagonal for Dirichlet-series functionals, and a
  **definition** (convention) for non-Dirichlet functionals such as the bump Ψ(F).

So **the resonance method's model main term is an expectation under an absolutely continuous tilt of the
vertical-shift law** (a theorem for fixed R; the Parseval diagonal or a definition for T-dependent R). For the soft-freezing resonator R = ∏_{p≤P}Σ_k ρ^k p^{−ikτ}, ν_R makes X_p (p ≤ P) independent wrapped-Cauchy with
mean resultant ρ centred at 1, and leaves the tail Haar. This is F1 §3.1's freezing, done softly, and the length budget
log N ≤ (1−ε)log T of (S2) is F1's freezing budget P ≍ log T.

### 2.3 Route 1 (bump): the model main term at the recurrence ball is identically 0 (PROVED; near-trivial)

**Proposition R2.** Let F have density N_F(σ,T) = o(T) in a strip containing D (ζ; BZ; DMV for β0 − r > (1+θ)/2). Then
for **every** r ∈ ℓ², ν_R(F(·,X) ∈ B) = 0. Hence every bump Ψ ≤ 1_B has E_{ν_R}[Ψ(F(·,X))] = 0, and for finite R
(1/T)∫Ψ dμ_R → 0.

*Proof.* F1 Prop. A with bb's portmanteau remark gives Haar(F(·,X) ∈ B) = 0. For ζ and BZ this is direct: the model is
exp of an a.s. convergent series, hence a.s. zero-free on σ > ½. ν_R ≪ Haar. ∎

**Remark (review).** R2 is near-trivial. Its finite-R corollary needs neither Bagchi nor Lemma R1. It follows from F1
Lemma 1 alone: (1/T)∫Ψ|R|²Φ ≤ sup|R|²·meas E(2T)/T ≤ sup|R|²·2r·N(β0−r, 2T+O(1))/T → 0.

So every **model** main term (ν_R-expectation) at B is **exactly 0**, for every r. For T-dependent resonators this is a
statement about the conventional main term only. Whatever ∫Ψ dμ_R is at finite T is, by that convention, "off-diagonal
/ discrepancy"; that is F1 §3.4's discrepancy at an uncharged ball, now with the tilted measure. Finite-T concentration
does happen: in the trivial window τ ≈ 0, a resonator peaked at 0 puts weight 0.996 on E (§3.1 note). Effective limit theorems and the (S2) estimates bound it from **above**.
(S2′) cannot help either. The polynomial approximants of Ψ(F) (§2.0 step 5) have complex coefficients, so their
off-diagonal terms have no sign to drop.

### 2.4 Route 2 (moments): functionals the method can evaluate (PROVED)

To be evaluable by (S2)/(S3), the functional must be a Dirichlet series or a finite product of them. The natural ones:
on a larger circle C2 = {|s − ρ0| = r2}, r2 > r (inside the region where F's model converges),

  A(τ) = mean_{C2}|F(s+iτ)|²,  c(τ) = mean_{C2} F(s+iτ)ḡ(s),  H2(τ) = A(τ) − 2Re c(τ) + mean_{C2}|g|².

A and c are Dirichlet series in τ (c has the complex coefficients a(k)·mean_{C2}k^{−s}ḡ(s)), so E_R[H2] is computable
from a lower bound on E_R[Re c] (resonance) and an upper bound on E_R[A] (a GCD-sum diagonal, Hilberdink/Aistleitner
type). By the Poisson bound, sup_C|h|² ≤ ((r2+r)/(r2−r))·mean_{C2}|h|² for h analytic on the disc of radius r2, so

  H2(τ) < θ := m²(r2 − r)/(r2 + r)  ⇒  τ ∈ E,   and Markov gives  μ_R(E)/μ_R(R) ≥ 1 − E_R[H2]/θ.

**Proposition R3 (moment obstruction; PROVED, near-trivial, a statement about diagonals/model only).** For a density object, ν_R-a.s. H2(X) ≥ θ (Prop. A plus the Poisson bound). So
the diagonal E_{ν_R}[H2] ≥ θ, and more: for every j the diagonals E_{ν_R}[H2^j] are moments of a law supported on
[θ, ∞). No inequality that holds for every law with those moments can give P(H2 < θ) > 0. **Diagonal information about
evaluable functionals gives 0.** A positive lower bound would need the off-diagonal part of E_R[H2] to be ≤ −(E_{ν_R}[H2]
− θ)·(1+o(1)), a negative term of main-term size. In the short regime off-diagonals are o(main); in the long regime only
their *sign* is known, via (S2′), and only for non-negative-coefficient pieces such as A, where the sign is the wrong one
(it raises E_R[H2]). The cross term c has complex coefficients, so (S2′) says nothing about it. ∎

Numerically the Markov route does not even fire for EP5 (§3.2): E[H2]/θ is in the hundreds to thousands for every tilt.
Markov is far too crude for a ball at probability 1e−4 to 1e−1. So route 2 fails the "must fire for EP5" leg of the
calibration, independently of Prop. R3.

### 2.5 Route 3 (log / zero counting): the zeros are the method's error term (a state-of-the-art obstruction, not a theorem; CITED-READ formula)

The Rouché event is a winding event, so the functional that "sees" it is log F. BS 2018 Lemma 2 (Selberg/Tsang) is the
only resonance-compatible formula containing zeros:

  ∫ log ζ(σ+i(t+u))K(u)du = Σ_n Λ(n)/log n · K̂(log n)n^{−σ−it} + 2π Σ_{β>σ}∫_0^{β−σ}K(γ−t−iα)dα + O(V(t)).

Integrate against dμ_R. The Dirichlet series gives a diagonal (a tilted-model expectation of log ζ(σ,X), which for
σ > ½ is a.s. finite: the model is zero-free). The zero sum Z_R = 2πΣ_ρ∫∫_0^{β−σ}K(γ−t−iα)dα dμ_R(t) is the only place
a hypothetical zero, and its forced companions, could appear. But:

- The method computes the left side **by** this identity. To bound Z_R from below one needs an independent lower bound
  for ∫(log|ζ| ∗ K)dμ_R, i.e. control of **small values** of |ζ| on average. None is known.
- The only independent handle is Jensen/concavity: ∫log|ζ| dμ ≤ ½μ(R)·log(∫|ζ|²dμ/μ(R)), an **upper** bound. Fed into
  this identity it bounds Z_R from above: that is Selberg's route to density theorems (FROM MEMORY: Selberg 1946;
  Titchmarsh Ch. IX).
- BS 2018 resonate (9)–(10) only **on RH**, i.e. after deleting Z_R. Their Theorem 2 is conditional (CITED-READ, line
  127). BS give a more specific reason: K must be odd for S(t). They also note that Tsang's **unconditional** Ω₊ result
  for S₁ can be recovered, because Selberg and Tsang bound the zero term unconditionally **from above** by density
  estimates. So the literature either removes the zero term by RH or bounds it from above. In both cases it is an error
  term, never a source of zeros.
- Littlewood's lemma makes this exact: ∫log|F| = 2π∫N(σ′,·)dσ′ + O(log T). A lower bound on Z_R is a lower bound on a
  mean of log|F|, i.e. small-values control. This is an obstruction in the current state of the art, not an
  impossibility theorem.
- A resonator peaked at γ0 lower-bounds Z_R by the single zero ρ0's own term ≈ 2π(β0 − σ)|R(γ0)|². That is the trivial
  τ ≈ 0 recurrence, not new zeros.

So in the log route the zeros are an error term the method must assume away, and nothing produces them.

### 2.6 Can the event be recast as a large value of a non-negative-coefficient series? (SPECULATIVE heuristic, with one PROVED remark)

(S2′) is the only source of lower bounds beyond the diagonal, and it needs D with c_k ≥ 0. Such a D is maximised at
τ = 0 (D(0) = Σc_k), and "Re D(τ) ≥ (1 − η)D(0)" says that k^{−iτ} ≈ 1 on the c-weighted bulk.
- If Σc_k < ∞, this event constrains only finitely many primes up to small error, so it is a charged event (positive
  ν_R-probability: F1's freezing) and says nothing about the Euler tail, where Prop. A puts the obstruction (PROVED: Prop.
  A holds for every frozen set and tolerance).
- If Σc_k = ∞ (e.g. |F(σ′+iτ)|² with σ′ in the strip), large values mean |F| large, not F(·+iτ) close to g.
- Near-coincidence is a two-sided (sublevel) condition; (S2′) is one-sided. BS 2018's own description, "only catches
  large positive values of the real part of a Dirichlet series whose coefficients are all nonnegative", is the same
  limitation.
No recasting was found. That none exists is SPECULATIVE.

### 2.7 The scale is reachable (CITED-READ + PROVED arithmetic)

F1 put the needed probability level at T^{θ*−1+δ}. Aistleitner's Thm 2 already produces sets of measure T^{2α−1−β}
(β = (6τ)^{1/(1−α)} → 0 as τ → 0), i.e. relative measure T^{−(2−2α)−β}: power-of-T events, beyond Lamzouri's
T^{−c/log₂T} range, obtained with M = β log₂T resonating primes. So the resonance method does reach the probability
scale that (W) needs. **The obstruction is not the scale but the support:** Aistleitner's event (|ζ(α+it)| large) is
made typical by the tilt (ν_R-probability bounded below); the near-coincidence ball has ν_R-probability 0 for every tilt
(Prop. R2).

## 3. Calibration (KT14, KT12, KT19)

Setup. Resonator weights w(τ) = |R(τ)|²/mean|R|² = ∏_{p≤P}(1−ρ²)/(1 − 2ρcos(τ log p) + ρ²) (mean 1, sup ∏(1+ρ)/(1−ρ)).
Scans on a grid; G = 64-point sup on C, r = 0.04 throughout; hit ⇔ G < m. Model: the tilted law ν_R of §2.2 (exact
Euler factors p ≤ 97, log-series K = 3 to 2·10⁴; F1's setup, reproduced by bb). All COMPUTED, float.

Scripts: `R/r_scan.py` (τ-scans → `out/scan_*.npz`, logs `out/scan_*.log`); `R/r_weights.py` → `out/weights.txt`;
`R/r_model.py` → `out/model_q_EP5.txt`, `out/model_q_zeta.txt`, `out/model_markov.txt`; `R/r_arb.py` →
`out/arb_rouche_new.txt`. BLAS pinned to 1 thread; at most 2 heavy processes; swap 0.

### 3.1 EP5 (must fire) and ζ (sanity), route 1

Objects:
- **EP5**, ρ0 = 0.937666906700 + 29.983395235156i, m = 0.12769; τ ∈ [0, 1200), step 0.005.
- **ζ, uncharged target**: g = ζ − ζ(s0) on |s − s0| = 0.04, s0 = 0.75 + 30i. g has a zero at s0 (float winding 1),
  m = 0.04221. A hit would put a zero of ζ in Re s ∈ [0.71, 0.79] at height ≤ 6030, which is impossible (RH is verified
  far beyond; FROM MEMORY: Platt–Trudgian 3·10¹²). So E = ∅ is PROVED here, and the scan measures the margin.
  τ ∈ [0, 6000), step 0.005.
- **ζ, charged control**: g = ζ on the same circle (non-vanishing; Bagchi self-recurrence), same m = 0.04221.

Scans, |τ| ≥ 2r (the trivial self-hit window is excluded; see the note below). q = grid hit density = meas E/T;
q_w = resonance-weighted density; LB = q_w·mean(w)/sup(w), the sup-conversion lower bound for q; n_eff =
(Σw)²/Σw², the number of grid points that actually carry the weight. q_tilt = ν_R-probability from the model,
N = 2·10⁵ (± is the Poisson s.e.).

| object | P | ρ | q (scan) | q_w (scan) | n_eff | LB | q_tilt (model) | model min sup/m |
|---|---|---|---|---|---|---|---|---|
| EP5 | – | 0 | 1.88e−4 (6 events) | – | 2.4e5 | 1.88e−4 | 1.75e−4 ± 0.3e−4 | 0.291 |
| EP5 | 13 | 0.5 | | 1.60e−3 | 8496 | 2.2e−6 | 2.15e−3 ± 0.1e−3 | 0.243 |
| EP5 | 13 | 0.8 | | 5.6e−4 (unreliable) | 15 | 2.0e−9 | 1.24e−2 | 0.126 |
| EP5 | 13 | 0.95 | | (unreliable) | 4 | 1.2e−15 | 2.89e−2 | 0.084 |
| EP5 | 13 | 1 (exact freeze) | | – | – | 0 | 3.34e−2 | 0.087 |
| EP5 | 29 | 0.8 | | (unreliable) | 4 | 3.8e−15 | 1.11e−2 | 0.070 |
| EP5 | 29 | 1 | | – | – | 0 | 5.75e−2 | 0.039 |
| ζ uncharged | – | 0 | **0** (min sup/m = 3.69) | 0 | 1.2e6 | 0 | 0 (< 5e−6) | 3.596 |
| ζ uncharged | 13 | 0.5 | 0 | 0 | 57584 | 0 | 0 | 3.446 |
| ζ uncharged | 13 | 0.8 | 0 | 0 | 111 | 0 | 0 | 3.494 |
| ζ uncharged | 13 | 0.95 | 0 | 0 | 38 | 0 | 0 | 3.657 |
| ζ uncharged | 13 | 1 | – | – | – | – | 0 | 5.236 |
| ζ uncharged | 29 | 1 | – | – | – | – | 0 | 7.322 |
| ζ charged | – | 0 | 1.49e−4 (30 events) | – | 1.2e6 | 1.49e−4 | 2.40e−4 ± 0.3e−4 | 0.353 |
| ζ charged | 13 | 0.5 | | 5.13e−4 | 57584 | 7.0e−7 | 1.36e−3 ± 0.08e−3 | 0.191 |
| ζ charged | 13 | 0.95 | | (unreliable) | 38 | 1e−16 | 9.65e−3 | 0.172 |
| ζ charged | 29 | 1 | | – | – | – | 2.84e−2 | 0.085 |

Reading.
- **EP5 fires.** Unweighted scan and model agree (1.88e−4 vs 1.75e−4; F1 and bb had 2.0e−4 and 2.05e−4). The resonance
  tilt raises the weighted density ~10× at P = 13, ρ = 0.5, and the scan (1.6e−3) is consistent with the model
  (2.15e−3). **But the weighted scan value rests on about 2–3 effective events, not 6.** bb reproduced it exactly and
  found weight mass 226.6 at τ ≈ 652.06, 122.7 at 932.71 and 31.8 at 371.41, against ≤ 0.7 for the other three. So this
  is weak evidence for the model, though consistent with it. This is Lemma R1 in action. The exact-freeze rows reproduce F1's table
  (3.3e−2 at P = 13 and 5.7e−2 at P = 29; ours 3.34e−2 and 5.75e−2).
- **The sup conversion is lossy.** LB ≤ q always (it is an inequality), and LB drops fast with the tilt: 2.2e−6 at
  ρ = 0.5. The tilt raises the weighted density by ×10 and costs ×729 in sup w. For these resonators the conversion never
  beats the unweighted count. That is (2.1) in numbers.
- **Kronecker budget.** For ρ ≥ 0.8 at P = 13, n_eff falls to 4–111 grid points at T ≤ 6000: the weight sits on a
  handful of shifts and the scan no longer samples ν_R. This is F1 §3.1's budget (only ≍ log T primes can be frozen at
  height T) seen from the resonance side.
- **ζ, uncharged: 0 for every resonator, with a margin of ≥ 3.4 in sup/m in the model for every tilt.** In the scan,
  the 200 highest-weight shifts have min G16/m = 6.55, 6.72 and 8.94 (ρ = 0.5, 0.8, 0.95, P = 13), above the overall
  min 3.69. The resonator tilts ζ(·+iτ) toward ζ itself, i.e. away from a target that differs from ζ by the constant
  ζ(s0) (|ζ(s0)|/m = 13.6). The natural resonator points the wrong way. Prop. R2 says no resonator points the right way.
- **ζ, charged control: fires.** Same function, same radius, same resonators: positive density, boosted ×2–6 by the
  tilt. So the zero result for the uncharged target is not an artefact of radius, height or grid. What separates the two
  rows is only whether the ball is charged.

Note on the trivial window. With |τ| < 2r included, EP5's weighted density at P = 13, ρ = 0.95 is 0.996: the weight is
maximal at τ = 0, where E trivially contains a neighbourhood of 0. Any resonance argument must remove this window
explicitly (`out/weights.txt`, first block).

### 3.2 Route 2 (Markov) on EP5 and ζ (COMPUTED, `out/model_markov.txt`, N = 2·10⁴ per row)

E_tilt[H2]/θ, with θ = m²(r2−r)/(r2+r); the route needs a ratio < 1.

| object | r2 | P | ρ | E_tilt[H2]/θ | median/θ | P_tilt(H2 < θ) |
|---|---|---|---|---|---|---|
| EP5 | 0.06 | 0 | 0.00 | 2073.26 | 1315.42 | 0.00e+00 |
| EP5 | 0.06 | 13 | 0.80 | 415.33 | 147.35 | 1.50e-03 |
| EP5 | 0.06 | 13 | 1.00 | 48.95 | 40.43 | 6.15e-03 |
| EP5 | 0.06 | 97 | 1.00 | 7.56 | 6.35 | 6.88e-02 |
| EP5 | 0.08 | 0 | 0.00 | 1240.85 | 792.90 | 0.00e+00 |
| EP5 | 0.08 | 13 | 0.80 | 253.38 | 89.64 | 1.80e-03 |
| EP5 | 0.08 | 13 | 1.00 | 30.37 | 24.97 | 8.65e-03 |
| EP5 | 0.08 | 97 | 1.00 | 4.98 | 4.15 | 1.06e-01 |
| EP5 | 0.12 | 0 | 0.00 | 871.51 | 541.84 | 0.00e+00 |
| EP5 | 0.12 | 13 | 0.80 | 178.32 | 66.18 | 1.20e-03 |
| EP5 | 0.12 | 13 | 1.00 | 23.28 | 19.17 | 9.15e-03 |
| EP5 | 0.12 | 97 | 1.00 | 4.12 | 3.45 | 1.19e-01 |
| zeta | 0.06 | 0 | 0.00 | 7606.86 | 2632.01 | 0.00e+00 |
| zeta | 0.06 | 13 | 0.80 | 1415.36 | 833.73 | 0.00e+00 |
| zeta | 0.06 | 13 | 1.00 | 710.77 | 633.74 | 0.00e+00 |
| zeta | 0.06 | 97 | 1.00 | 811.69 | 786.78 | 0.00e+00 |
| zeta | 0.08 | 0 | 0.00 | 4608.24 | 1589.09 | 0.00e+00 |
| zeta | 0.08 | 13 | 0.80 | 850.13 | 498.05 | 0.00e+00 |
| zeta | 0.08 | 13 | 1.00 | 432.60 | 383.85 | 0.00e+00 |
| zeta | 0.08 | 97 | 1.00 | 488.07 | 472.39 | 0.00e+00 |
| zeta | 0.12 | 0 | 0.00 | 3354.32 | 1090.92 | 0.00e+00 |
| zeta | 0.12 | 13 | 0.80 | 582.80 | 340.20 | 0.00e+00 |
| zeta | 0.12 | 13 | 1.00 | 293.90 | 260.34 | 0.00e+00 |
| zeta | 0.12 | 97 | 1.00 | 330.20 | 317.62 | 0.00e+00 |

Reading.
- **Route 2 does not fire even for EP5.** The best ratio is 4.1 (r2 = 0.12, all 25 primes ≤ 97 frozen exactly), so
  Markov certifies nothing. Yet the sufficient event {H2 < θ} itself has probability up to 0.12 there. The moment route
  is far too crude for a ball that is rare in the mean: it fails the KT14 "must fire" leg independently of Prop. R3.
- For ζ (uncharged) the ratio is ≥ 430 everywhere and P_tilt(H2 < θ) = 0 in every row, as Prop. R3 requires (a.s.
  H2 ≥ θ). Unlike EP5, freezing more primes does not keep lowering the ratio (P = 97 is worse than P = 13): freezing moves
  the model toward ζ itself, not toward the target.

### 3.3 BZ (θ = ½ Beurling; must fail if the mechanism uses FE/integrality) (COMPUTED, `out/scan_BZ.*`)

BZ (seed 20261014, X = 1e6), ρ = 0.85 + 14.134725i, r = 0.04, m = 0.15875, float winding 1. τ ∈ [1, 150), step 0.02,
which avoids both trivial windows (τ ≈ 0 and τ ≈ −2γ, F1 §4.5). Resonators over the π(P) smallest BZ primes
(1.928, 2.974, 4.097, 7.824, ...).
- **0 hits** for every (P, ρ); min 16-point sup/m = 2.95 (at τ ≈ 104.16), so the margin is large.
- Over the 200 highest-weight shifts: min sup/m = 3.41, 3.07, 3.07 for P = 13, ρ = 0.5, 0.8, 0.95.
- This is consistent with F1's longer scan to τ = 400 (no hit outside the trivial windows), and with Prop. R2:
  BZ's law is zero-free (H README: exact zero set; the Euler tail is exp of a convergent series), so ν_R(B) = 0 for every
  resonator.
- BZ lacks the FE, integrality, ζ-strength (F) and classical separation. The mechanism fails for it, but it fails for ζ
  too, so this says nothing about which ingredient would be needed. BZ also breaks (S2): its log-gaps reach 5e−14, so
  short-resonator off-diagonal control would fail as well. That is irrelevant here, since the main term is already 0.

### 3.4 Arb certificates for the new EP5 events (ARB, `R/r_arb.py` → `out/arb_rouche_new.txt`)

The EP5 scan found 6 events with τ > 0.08 (`out/scan_EP5.npz`):
τ ≈ 140.145, 340.270, 371.420 (F1's three positive ones), and **652.065, 666.390, 932.725 (new)**, with float 64-point
sup/m = 0.953, 0.483 and 0.687.

| τ (exact rational) | float 64-pt sup (local best) | ε0 = m (64 pt) | max_j upper\|ΔEP5\| | min_j lower\|EP5\| | all arcs certified | arcs |
|---|---|---|---|---|---|---|
| 652063/1000 | 0.12148 | 0.12769 | 0.13365 | 0.10774 | yes | 1221 |
| 666389/1000 | 0.06095 | 0.12769 | 0.11730 | 0.10774 | yes | 653 |
| 37309/40 (= 932.725) | 0.08772 | 0.12769 | 0.11815 | 0.10810 | yes | 901 |

As in F1, the global columns are irrelevant. For τ = 652063/1000 the global max D_up = 0.13365 exceeds the global
min m_lo = 0.10774, and this is **not** a failure: the two extremes occur on different arcs, and Rouché is applied
arc by arc (|f − g| < |f| pointwise on each arc, which is all Rouché needs), so the global comparison is
irrelevant. In general: the Rouché test is arc by arc (upper|EP5(B_j+iτ) − EP5(B_j)| <
lower|EP5(B_j)| on every arc), and every arc passes. With the base winding 1 (ARB, F1), EP5 has a zero in each disc
|s − ρ0 − iτ| < 0.04, at heights ≈ 682.05, 696.37 and 962.71. τ = 652.063 is a narrow event (sup/m = 0.95). With
F1's four, seven EP5 recurrences on this circle are now Arb-certified, six of them with τ > 0.

**Independent check by track T (ARB, accepted).** T used separate code: Newton from ρ0 + iτ, then
`arb_fakes.certify_zero_box` with the pole guard (arb_fakes, Arda main 2dfc6eeee) on 1e−10 boxes. Each box contains
exactly one EP5 zero, strictly inside the shifted disc:
- 0.916790 + 682.04889i, at distance 0.0209;
- 0.935545 + 696.37407i, at distance **0.0027** (erratum: 0.0023 as first reported; bb's check gives |Δ| = 0.00270);
- 0.922046 + 962.71173i, at distance 0.0160.

Files: `wall3/T/certs/R_recurrence_zero_check.cert.json` and `wall3/T/scripts/r_recurrence_check.py`. T's helper
scripts are on the unpushed local branch wall3/telperion-certs.

Per-arc margins. T noted that F1's certify() compares float(abs_upper) < float(abs_lower). `R/r_arb_margin.py`
recomputes the same arcs, records the minimum (lo − du)/lo and repeats the comparison exactly in arb
(`out/arb_margin.txt`):

| τ | min per-arc (lo − du)/lo | arcs | arcs failing the exact arb test du < lo |
|---|---|---|---|
| 652063/1000 | 7.3e−4 | 1221 | 0 |
| 666389/1000 | 1.3e−3 | 653 | 0 |
| 37309/40 | 5.6e−4 | 901 | 0 |

**Track T accepted these certificates (ARB).** T re-ran the arc loop with exact arb comparisons and got the same arc
counts, 0 failing arcs and the same minimum margins (`wall3/T/certs/R_rouche_margins.cert.json`).
The smallest margins are about 1e12 times the float-rounding scale (1e−16 relative), and the exact arb comparison
passes on every arc.

These are finite instances of route 1 working for a charged object. As in F1, they need only acb Hurwitz zeta
(python-flint, T's venv), through F1's `certify()` imported read-only. arb_fakes was not needed.

### 3.5 Which ingredient each step uses (KT14)

| step of the resonance attempt | ingredient | ζ | EP5 | BZ / DMV (density range) | DH |
|---|---|---|---|---|---|
| (S1) positive weight | none | yes | yes | yes | yes |
| Lemma R1 / diagonal = ν_R-expectation | Bohr dictionary (unique factorisation = integrality; Q-independence of log p for Beurling) | yes | yes | yes (BZ a.s.; DMV CONJECTURED) | yes |
| ν_R ≪ Haar | ℓ² resonator | yes | yes | yes | yes |
| main term at B | density (Prop. A / portmanteau) | **0** | **> 0** (law charges B) | **0** | > 0 (density fails; not run) |
| (S2′) positivity of off-diagonals | a(n) ≥ 0 | yes, but Ψ(F) is not a series | same | same | fails (signed coefficients) |
| off-diagonal at B | discrepancy at an uncharged ball | unknown, bounded above only | not needed | bounded above (Lemma 1 + Broucke: false lower bound) | not needed |
| FE | – | not at the main term (enters Soundararajan's σ = ½ measure conversion only via the 4th-moment upper bound) | not used | (absent) | not used |

The mechanism therefore **does not use the FE at the main term**, and uses integrality only through the Bohr dictionary (which BZ also
satisfies a.s.) and through (S2)'s upper bounds. It fails for BZ/DMV, but for the same reason it fails for ζ: their
laws do not charge the ball. So it cannot separate ζ from the fakes. KT14 is not reached; KT19 already kills it.
It fires for exactly the objects that fail density (EP5 numerically; DH and EPQ2 by the same theorem, not run).

KT12 (sums of Euler products; content as stated in wall1/B/amplification.md: a candidate must reject the fakes). The
mechanism does not reject EP5: it fires for EP5, correctly, since EP5 has the recurrences. What separates EP5 from ζ
here is "density or not" (F1's dichotomy), not the Euler product. KT12 does not bite by itself; KT19/KT23 do.

## 4. Verdict: NO

**Proposed KT23 (tilt test; the lead assigns the final number).**

*Status.* KT23 is a **corollary of KT19**: KT19 plus "ν_R ≪ Haar" (one line). It is recorded as a cheap screen, not as
an independent obstruction.

*Scope (rescoped after review).* Any mechanism whose quantitative input at the recurrence ball is a resonance **model
main term**, i.e. a contribution evaluated by its ν_R-expectation. That means fixed R via Lemma R1, or T-dependent R via
the Parseval diagonal or its conventional extension to non-Dirichlet functionals. Conversions by upper bounds (sup|R|²,
L^p norms, moments of F) are included.
- **Trivial windows are excluded explicitly**: |τ| < 2r, and also τ ≈ −2γ0 for objects (such as BZ) whose shifted
  disc meets ρ̄0. With them included, a resonator peaked at 0 "proves" meas E ≥ c, which is true and trivial.

*Claim (PROVED, §2.2–2.4; near-trivial).* Such model main terms are expectations under ν_R = |f_R|²·Haar/‖r‖₂², which is absolutely
continuous with respect to Haar. For every object with density in the relevant strip, the zero-carrying ball is
Haar-null (F1 Prop. A / portmanteau), so the main term is 0 for every resonator (Prop. R2). Diagonal moments of
evaluable functionals are moments of a law supported above the Rouché threshold, so moment inequalities also give 0
(Prop. R3). The only resonance formula with a zero term (Selberg's log ζ convolution) carries the zeros as an error
term, which the literature either removes by assuming RH (BS 2018 Thm 2) or bounds from above unconditionally (Selberg,
Tsang). This last point is a state-of-the-art obstruction, not a theorem.

*Escape clause.* **Finite-T concentration of a T-dependent resonator**: a resonator R_T whose |R_T|²-weighted τ-law,
outside the trivial windows, is far from ν_{R_T} at the ball, i.e. a lower bound of main-term size for the off-diagonal
(finite-T) part at a null ball, with the correct sign (negative, for route 2). This is the escape clause, not a sub-case
covered by the claim. Positivity of off-diagonals (S2′) is available only for non-negative-coefficient
series and gives the wrong sign or no information there. By (2.1) and F1 §3.4, this escape is again (W), ⇔ RH per disc
programme. Slogan, restricted to the model: **no ν_R-expectation (model main term) charges a Haar-null ball.** The unrestricted
version, "reweighting by |R|² cannot charge a null ball", is **false at finite T**: `out/weights.txt` gives weighted
density 0.996 at P = 13, ρ = 0.95 when the τ ≈ 0 window is included.

*What it kills.* No true theorem:
- Soundararajan, Aistleitner, BS 2017/2018 and dlBT concern large values of non-negative-coefficient series, events
  charged by the tilt. Out of scope.
- Resonance proofs of positive lower density for charged balls (non-vanishing targets; §3.1, ζ charged row): out of
  scope, and they match Bagchi/Voronin.
- BS 2018 Thm 2 (on RH): out of scope, since it deletes the zero term.
- Soundararajan's events have Haar probability → 0 but > 0 at each T. KT23's ball has probability exactly 0 under every
  ν_{R_T}. This "exactly 0, not → 0" distinction is what keeps KT23 from being the false claim that resonance cannot
  reach rare events.
- Mollifier zero-counting (Selberg, Levinson, Conrey: positive weights |M|², diagonal main terms) counts zeros on the
  line, a charged event, and uses the FE essentially: out of scope. Tsang's unconditional Ω-results bound the zero term
  from above: consistent.

*DMV clause.* As KT19: for ζ-strength (F) no refuting object is known, so the statement "fails for a ζ-strength fake"
is conditional. It is not needed, since the mechanism already fails for ζ.

*Calibration.* Fires for EP5 (COMPUTED: tilted model and scan agree; ARB: §3.4); 0 for ζ with a zero-carrying target
at every tilt (PROVED via RH-verification, but only at the scanned heights ≤ 6030 and for this artificial target; it
measures a margin (COMPUTED ≥ 3.4) and is not evidence for the mechanism); 0 for BZ (PROVED: zero-free
law; COMPUTED §3.3); no FE at the main term.

**What this track establishes.**
- A primary-source reading of the resonance method: positivity = (S1) the positive weight + (S2′) the sign of
  off-diagonals for non-negative coefficients; mean values (S2) enter only as upper bounds; the Euler product only makes
  the diagonal explicit; the FE is not used at the main term for ζ in t-aspect (it enters Soundararajan's σ = ½
  measure conversion only through the fourth-moment upper bound); measure statements come from upper bounds.
- The exact inequality (2.1) and the resonance form (R-W) of F1's (W), which is never weaker than (W).
- Lemma R1 (for fixed R with f_R continuous on finitely many primes: τ-average = expectation under an absolutely
  continuous tilt, the soft form of F1's freezing) and Props. R2, R3 (near-trivial: the model main term and all
  diagonal moment information vanish at the recurrence ball for density objects).
- The observation that resonance reaches power-of-T probability scales (Aistleitner Thm 2), so the obstruction is
  support, not scale.
- COMPUTED calibration on EP5, ζ (charged and uncharged targets) and BZ; ARB certificates for new EP5 recurrences.

**What it does not establish.** Any lower bound for meas E(T) at a null ball; any role for the FE or integrality at the
main term (there is none); that no non-negative-coefficient recasting of the event exists (§2.6, SPECULATIVE). Not
progress on RH. conjecture1_proved = False.

## 5. Files

- `R/refs/`: 0708.3990 (Soundararajan), 1409.6035 (Aistleitner), 1507.05840 and 1704.06158 (Bondarenko–Seip),
  1804.01629 (de la Bretèche–Tenenbaum); pdf + pdftotext.
- `R/r_scan.py`, `R/r_weights.py`, `R/r_model.py`, `R/r_arb.py`; outputs in `R/out/`.
- Imports, read-only: `wall2/H/harness.py`, `wall2/H/beurling.py`, `wall2/F1/f1_arb_rouche.py`.

| result | class |
|---|---|
| §1 statements of the sources | CITED-READ (arXiv versions) |
| (2.1), (R-W), Lemma R1 (fixed R), Props. R2, R3 (near-trivial), KT23 (corollary of KT19) | PROVED (reviewed by bb: SOUND after the scoping fixes) |
| §2.6 | SPECULATIVE |
| §3.1–3.3 numbers | COMPUTED (float) |
| §3.4 | ARB |

## Review applied (2026-10-15, lead)

1. The kill test is renumbered **KT20 → KT23**, because KT20/KT21 belong to track P and KT22 to track E.
2. §3.4: added that the τ = 652063/1000 certificate holds because Rouché is applied arc by arc (|f − g| < |f| pointwise
   on each arc). The global max D_up (0.134) exceeding the global min m_lo (0.108) is therefore irrelevant, not a failure.

## Review applied (2026-10-14, bb: `[auditor's tree]/review_wall3_R/REVIEW_wall3_R_2026-10-14.md`)

AI review by session bb, not a human referee. The verdict NO stands. The pre-review memo is saved as
`out/resonance_prereview_bb.md`.

1. **FE.** "FE unused" was overstated. It now reads: the FE is not used at the main term (S1–S4). At σ = ½ it enters
   Soundararajan's measure conversion (S5), as an upper bound only, through ∫|ζ|⁴ ≪ T log⁴T, which is proved via the
   approximate FE. Changed in §0, §1.2 (S4 row), §3.5 and §4.
2. **Lemma R1 restated.**
   - ν_R ≪ Haar holds for every r ∈ ℓ² (trivial).
   - "τ-average = ν_R-expectation" is proved only for a fixed R with f_R ∈ C(T^{π(P)}) (e.g. Σ|r| < ∞). General ℓ² r
     gives only Besicovitch almost periodicity.
   - For T-dependent resonators, the main term is the Parseval diagonal, and for non-Dirichlet functionals it is a
     definition.
   - The integrability issue is on the resonator side (f_R ∉ L^{2+ε} in general). ζ's Bohr lift is in H² for σ > ½.
   - "isomorphism" → "injective".
   - Changed in §0, §2.2 and §2.3.
3. **R2, R3** are labelled near-trivial. R2's finite-T corollary is noted to follow from F1 Lemma 1 alone.
4. **Log route.** "Removed by assuming RH" now reads: BS 2018 Thm 2 assumes RH, and Selberg/Tsang bound the zero term
   from above unconditionally. ‖Φ‖∞ ≤ 1 and Ψ ≥ 0 are made explicit in (2.1), with a note on the proved θ*.
5. **§2.0.** Step 5 is fatal because the bump IS evaluable (Stone–Weierstrass polynomials) and the model gives 0. Step 6
   is labelled a state-of-the-art obstruction, not a theorem.
6. **Calibration.** The weighted EP5 scan density rests on about 2–3 effective events, not 6 (bb's weight masses
   quoted).
7. **Erratum.** For τ = 666.389 the distance is 0.0027, not 0.0023.
8. **KT23.**
   - Recorded as a corollary of KT19.
   - Scope restricted to model main terms.
   - Explicit exclusion of the trivial windows (|τ| < 2r; τ ≈ −2γ0).
   - The slogan restricted to "no ν_R-expectation charges a Haar-null ball". The unrestricted version is false at
     finite T (weights.txt: 0.996 with the τ ≈ 0 window included).
   - Finite-T concentration of T-dependent resonators is stated as the escape clause.
   - The ζ-uncharged calibration is scoped to the scanned heights and to the artificial target.
   - The mollifier, Tsang and "exactly 0 vs → 0" remarks were added.

Minor: the header date is corrected to 2026-10-14. Aistleitner's M is now given for Thm 1 and for Thm 2.
