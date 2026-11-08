# bb: review of the DQ-1 research dive (memos R1–R4 and the lead's SYNTHESIS)

*AI review by bb, NOT an operator read-back.* 2026-10-31. conjecture1_proved = False. Nothing here is progress on RH.

**Inputs** (md5 verified against the lead's; all read to EOF):

| File | md5 | Lines |
|---|---|---|
| SYNTHESIS.md | 43a4cc196661d22bf42cf32779b17dcb | 58 |
| RESEARCH_DIVE.md | 9febf88ed0ff1a05c0b51fa905d6d838 | 69 |
| R1/memo.md | 9b8b7c3dc7ae51ef6911e970cd95ce2a | 356 |
| R2/memo.md | 7db5a160d12c37213b24c7e85c1e64a7 | 386 |
| R3/memo.md | 8953356b345b3d0cc01750e6ce7bb4da | 320 |
| R4/memo.md | ee94b4abd44c6af6e1fc6bd8caef4e8e | 368 |

**What bb did.**
- Desk checks of every claim below.
- One small float script of bb's own, `bridge.py` (md5 dabb7ceb34cff3f450f2157f99a1d252; archived with this review), for §5.2 and §7.
- Literature read at source:
  - locally: Gonçalves 2312.11185 (Thm 1, and the proof of Thm 1 on text pp. 31–32); Alon–Cohen–Vinzant 2303.03201 (Cor 3.3);
  - via alphaXiv: Planat 2609.37164v2 (§2) and 2610.18214v1 (§§1–4, App. A); Hakimoglu-Brown 2610.12803v1 (§§1, 4–7, 9); FGMPS 2610.27343v1 (§§1–3, Thm 4.3, Prop 8.2, Thm 8.1); one alphaXiv discovery search.
- No external code was run. No Lean, no lake. Nothing left the team.

## Verdict

| Claim | Verdict |
|---|---|
| **R2 C1**, "instant de-crystallisation" | **TRUE as proved, with a scope fix and a relabel** (§1). The 7 steps check, and the Herglotz identity holds at source. The cited input covers only t ≤ 1/2. For ζ, class G is the wrong contrast: ζ is in G at no t, because of the pole (R2's own C2). The genuinely "instant" form is for pole-free L(s, χ) under GRH. |
| **R4 Lemma L0** | **TRUE**, a one-line remark (§2). |
| **R3 Lemma U** | (a) **TRUE**; the map Z_0 ↦ Z_t is in fact a bijection. (b) **TRUE** for Lyapunov-type M. (c) A heuristic taxonomy, not a lemma. The memo's slogan "the dynamics contributes nothing" overstates (b) (§3). |
| **R1 fixed-N lemma L2** | **TRUE** (§4.1). The record wording must say "limiting real-part set". It is plausibly folklore. |
| **R1 L5**, Λ(Φ_N) = +∞ | **TRUE** (§4.2). The sign and size of Φ_N′(0+) were re-derived by hand. It generalises to any kinked kernel. |
| **R3 C2**, unconditional Λ_χ ≪ log log m / log m | **SOUND IN PRINCIPLE, NOT PROVED** (§5). The mechanism is verified at source and re-derived by bb, and the constant √5 is exactly the bridge threshold. The t = 0 floor is a two-line theorem. Two proof obligations remain, P1 and P2. It is not found in FGMPS (whose own survey says that, up to 19 Oct 2026, only Λ_L ≤ 1/2 was known), Planat, or Hakimoglu-Brown. It is useless at computable m. |
| **KT74**, Kronecker–Hurwitz | **READY**, with the wording in §6 and the ACV Cor 3.3 attribution. |
| **Output 6**, bb's closed form | **ERRATUM (bb's own error)** (§7): Λ(cos z + a cos 2z) = (1/3) log(1/\|a\|) for every a ≠ 0. The max(0, ·) was wrong. |

**bb concurs** with closing DQ-1's RH question NO, and with the three-way reason, subject to the note in §8.

---

## 1. R2 C1: instant de-crystallisation

### 1.1 The proof (steps 1–7): checked

- **Step 1.** For t ≥ Λ, H_t is even, real, of order 1, with real zeros. So −(1/π) Im(H_t′/H_t)(x + iy) = Σ_j P_y(x − x_j), with P_y(u) = y/(π(u² + y²)). This is absolutely convergent at log density. ✓
- **Step 2.** For y ≥ 2, the second Stirling leg is smaller by |M_t(s₋)/M_t(s₊)| ≤ e^{0.02y}(x/4π)^{−y/2}.
  - The ratio γ(z) = M_t((1+iz)/2)/M_t((1−iz)/2) is holomorphic.
  - So H_t/B_t − 1 − γ is holomorphic and O(x^{−ct}) on 1 ≤ y ≤ 10.
  - Cauchy on discs of radius 1 then gives H_t′/H_t = (log B_t)′ + O(x^{−c′}) on 2 ≤ y ≤ 9. ✓
  - The χ-analogue is FGMPS Prop 8.2(1) (read at source: 0 < t ≤ 1/2, −10 ≤ y ≤ 10, x ≥ exp(C/t), 3 ≤ m ≤ 4·10⁵).
- **Steps 3–4.** At t = 0, −(1/π) Im (log B_t)′ = (1/4π) log(x/4π) + O(log x/x); the t-term adds only O(log x/x). Also P_y∗log|·| = log|x + iy| (harmonic extension), and P_y∗o(1) → 0. ✓
- **Step 5.** The semigroup step is valid: P_{y′}∗μ_t is continuous, tends to 0 at infinity, and so is bounded. ✓
- **Step 6, read at source.** Gonçalves's proof of Thm 1 (necessity, text p. 31) gives f(z) = ih + (1/2πi)∫(1+tz)/(t−z) dμ(t)/(1+t²) with h ∈ ℝ.
  - Using (1+tz)/((t−z)(1+t²)) = 1/(t−z) − t/(1+t²), bb gets Re f(x+iy) = ½(P_y∗μ)(x) exactly. ✓
  - R2 cites this as "the proof of Thm 4 (p. 10)"; it is in the proof of Thm 1.
  - Thm 1(II) gives f(·+ic₁) ∈ AP(ℂ₊), uniformly on horizontal strips. An AP function that tends to 0 is ≡ 0. ✓
- **Step 7.** Re f ≡ 0 implies f ≡ i·const, so P_y∗μ_t ≡ 0 for all y > 0, so μ_t = 0. That contradicts the unit atoms. ✓

### 1.2 Corrections to the statement

**(i) Scope in t.** Polymath Prop 9.1(i) and FGMPS Prop 8.2(1) are proved only for 0 < t ≤ 1/2. So C1 is proved for:
- t ∈ [Λ, 1/2];
- unconditionally, t ∈ [0.2, 0.5] for ζ (Platt–Trudgian).

For t > 1/2 it is very plausibly true, but no input was cited.

**(ii) "Instant" is mislabelled for ζ.**
- By R2's own C2, ζ's pair is in class G for **no** μ at **any** t: the pole gives 2cosh(x/2) dx, and in Herglotz terms f acquires a pole in ℂ₊ from ζ's pole at s = 1.
- So for ζ, (a)–(b) exclude it from a class it never belonged to. ζ's t = 0 crystal lives in Vedana's class V, and R2 excludes class V at t > 0 only as an unchecked sketch, for the other regime (t < Λ).
- **The genuinely instant statement is for a pole-free real primitive L(s, χ), 3 ≤ m ≤ 4·10⁵, assuming GRH for it:**
  - μ_0 ∈ G, by R2 C2 (⇐). That direction is itself a sketch: Gonçalves Remark 6 does the two-character difference. bb did not check it.
  - μ_t ∉ G for every t ∈ (0, 1/2], since GRH gives Λ_L = 0. The proof is §1.1 verbatim, with FGMPS Prop 8.2(1) in place of Polymath.

**(iii) Numerics.** "Matches the damping law to 0.2%" holds for n = 2 and 3 (worst case 0.23%). The n = 5 column is leakage-dominated (up to 5%). bb re-derived the prediction 0.9315 for n = 2 on [30, 110], and the large-height predictions 0.77 and 0.69. bb did not re-run decryst.py.

**Suggested record wording.**

> For 0 < t ≤ 1/2 with t ≥ Λ, the zero-counting measure of H_t, minus any compensator ~ (1/4π)log(|x|/4π), is in no Gonçalves class-G pair: its Poisson extension tends to 0 at every height y ≥ 2. The Bragg term at (log n)/2 is damped by n^{−(t/4)log(x/4π)}. For a pole-free real primitive L(s, χ) under GRH (3 ≤ m ≤ 4·10⁵, via FGMPS Prop 8.2(1)), the t = 0 pair is in class G and every t ∈ (0, 1/2] pair is not. Not ζ-specific (F6); it is the FS-class form of E3 / KKL.

## 2. R4 Lemma L0: TRUE

- The strip theorem outputs Λ ≤ D²/2, and D²/2 ≤ 0 ⇔ D = 0 ⇔ RH. ✓
- The DH remark holds: the evenness of DH's kernel is COMPUTED (FE residual 2.6e−161), and its theta-series decay is standard. ✓
- The control z⁴ − 1 checks: H_t = z⁴ − 12tz² + 12t² − 1 is real-rooted ⇔ t ≥ √3/6, while y₀ = 1. ✓
- **Scope note.** L0 is about de Bruijn's uniform strip theorem. The same holds trivially for every Λ-bound mechanism on the record, since Λ ≤ 0 ⇔ RH (H_0 real-rooted):
  - Polymath Thm 1.2 outputs t₀ + y₀²/2;
  - collective contraction outputs T(k) > 0.

  Each gives a positive number unless it is fed RH. That generality is a tautology. L0's content is narrower: the strip theorem's own input must already be RH.

## 3. R3 Lemma U

**(a) TRUE, and stronger than stated.**
- H^K_t is even, real and of order ≤ 1 (FGMPS Prop 3.2 proof: log max|H| = O(R log R)). So Z_t determines H_t up to a scalar.
- H_t on ℝ is the Fourier transform of e^{tu²}K, so it determines K.
- Hence Z_0 ↦ Z_t is a **bijection** between the admissible configuration sets. It is not merely a map.
- "ζ-specific only through t = 0" therefore reads equally as "only through any single time". The flow neither creates nor destroys information.

**(b) TRUE for non-increasing M.**
- The opposite monotonicity is even more degenerate. If M is non-decreasing and M ≤ m₀ forces real zeros, then M(Z_{t*}) ≤ m₀ at any t* would force Z_s ⊂ ℝ for every s ≤ t*, including s < 0. That contradicts Λ ≥ 0. So such an M certifies nothing anywhere on ζ's trajectory.
- **Caveat for the record.** (b) excludes **Lyapunov-type** arguments. It does not exclude the flow as a proof device, as in Rodgers–Tao, who use the backward flow to contradict t = 0 statistics. R3's escape paragraph names this and KT57 covers it: it yields Λ ≥ 0 only. The verdict sentence "the dynamics contributes nothing" should be narrowed to "no monotone real-forcing functional along the flow can prove RH".

**(c) A heuristic taxonomy, not a lemma.**
- "Every bound on H_t comes from finite verification, the Euler product at Re s > 1, or archimedean asymptotics" omits other strip inputs:
  - zero-free regions, which Lemma U files as t = 0 data, consistently;
  - convexity and subconvexity bounds.
- R3's conclusions do not rest on (c) being exhaustive. Label it HEURISTIC.

**Spot-check.** ż = H″/H′ = 2Σ′1/(z_k − z_j) at simple zeros. ✓

## 4. R1

### 4.1 Lemma L2 (fixed-N chirped KH): TRUE

- **Step 1.** |χ(σ+it)| ≍ (t/2π)^{1/2−σ}, so G = D + O_N(t^{−ε}) on [½+ε, A]. ✓
- **Step 2.** The cleaner argument: if s_k = σ_k + it_k are zeros with t_k → ∞ and σ_k → σ*, pass to a subsequence with (p^{−it_k}) converging on the torus. Then P_{σ*}(z*) = lim D(s_k) = 0. ✓
- **Step 3.** Kronecker + Hurwitz, as written. ✓
- **Twist invariance of Σ_N.** ✓ The non-vanishing condition P_·(z) ≢ 0 is automatic, since a_1 = 1.
- **The N = 3 example.** The torus condition 2^{−σ} + 3^{−σ} ≥ 1 gives σ ≤ 0.7878 (checked: 0.5792 + 0.4208). The memo's |χ| = 0.129 matches (10⁵/2π)^{−0.21}.
- **Record wording.** "The set of limit points (as t → ∞) of real parts of the off-line zeros of D_N + χD_N(1−s) in [½+ε, A] is the torus set Σ_N, hence twist-invariant." Individual zeros are not twist-invariant, and the band |σ − ½| ≪ 1/log t is not covered.
- **Novelty.** Plausibly folklore: the Bohr / Avellar–Hale real-part theorem for exponential polynomials plus a perturbation (bb, FROM MEMORY, not load-bearing).

### 4.2 L5, Λ(Φ_N) = +∞: TRUE

- **Sign and size of Φ_N′(0+).**
  - φ_n′(0) = e^{−πn²}(−8π³n⁶ + 30π²n⁴ − 15πn²). This is negative for every n ≥ 2; at n = 1 the bracket is +0.92.
  - Evenness of Φ gives Σφ_n′(0) = 0. So Φ_N′(0+) = −Σ_{n>N}φ_n′(0) > 0.
  - bb gets 8.2e−8 at N = 2; the memo has 8.27e−8.
- **Asymptotics.** With f = e^{tu²}Φ_N, ∫_0^∞ f cos(xu) du = −f′(0)/x² + O(x^{−4}), and f′(0) = Φ_N′(0+) for every real t. ✓
- **Zeros.** H_t is even of order 1 and → 0 like c/x² on ℝ, so it is not a polynomial. Hence there are infinitely many zeros, with finitely many real ones. So H_t is never real-rooted: Λ = inf ∅ = +∞. ✓
- **No strip.** de Bruijn's theorem applies, since Φ_N is even, continuous and decays super-exponentially. ✓
- **Crossover.** e^{−πx/8} ≈ e^{−π(N+1)²} gives x ≈ 8(N+1)². This matches the memo's 79 and 130.
- **Generalisation.** Any even, super-exponentially decaying kernel that is smooth on [0, ∞) but has an odd-order derivative jump at 0 has Λ = +∞. That is why Pólya's symmetrised (smooth) approximants are the right finite models (FROM MEMORY, not load-bearing).

### 4.3 C4 / C4′

Not part of the request. The two refutations (0.609411 + 221.078884i, and LY-1's 0.576484126 + 7005.084141i) are internally consistent: the windows are 2πN² = 157.08/226.19 and 6842.4/7263.4. bb did not re-run r1_checks*.py.

## 5. R3 C2: assessment

### 5.1 The mechanism: verified at source, and independently

**Exact identity.** Take a simple top zero z = x + iy, q = y². The ODE gives
(y²)′ = −2 − 4y Σ_{other pairs} K_y(d, v), with K_h(d, v) = (h−v)/(d²+(h−v)²) + (h+v)/(d²+(h+v)²).
This is Planat 2610.18214 Lemma 2.1 (an exact identity) and 2609.37164 Thm 2.1 (the inequality form).

**The bridge to S at height p.**
- S(x, p, t) = Σ_all K_p. The top zero's own pair contributes 2p/(p² − q).
- So the bridge K_y/y ≥ K_p/p, summed over the other pairs, gives
  q′ ≤ −2 − (4q/p)S + 8q/(p² − q).
  This is HB (18), where the 8q/(p²−q) term is exactly the own-pair subtraction.
- The bridge holds iff p² ≥ 5q:
  - Planat Prop 2.3 (read at source): the residual at r² = 1 is (c² − 1)(c² − 5);
  - HB: the polynomial (B − A){D² + (A+B−6r)D + (A−r)(B−r)};
  - bb's `bridge.py` grid (a ∈ [10⁻¹², 10⁴], v ∈ [0, 1]): the minimum difference is −5.6e−7 at p = √5 − 10⁻⁶ and +1.3e−13 at p = √5. The worst case is a → 0, v = y (two merging top zeros).
- **√5 is the bridge threshold, not a tuning choice.** That is why p = √(5q₀) in both of R3's columns.

**Landing time.**
- q′ ≤ −2 − kq gives T = (1/k) log(1 + kq₀/2), the same as Planat Cor 2.2.
- bb recomputed all eight T entries of R3's table from its own floors: 0.434, 0.350, 0.312, 0.243 and 0.217, plus "none" (k < 0) at m = 1009 for q₀ = 1, and at m = 1009 and 10009 for q₀ = 9/16. ✓
- With k = (log m)/√5 − O(1), T = (√5 + o(1)) log log m / log m. ✓

**The t = 0 floor is a theorem, not just numerics.**
- By the FE, S(x, p, 0) = ½ Re(ξ_χ′/ξ_χ)(σ − ix/2) with σ = (1+p)/2 ≥ 1.618. This equals
  ¼log(m/π) + ¼ Re ψ((σ + a − ix/2)/2) + ½ Re(L′/L)(σ − ix/2).
- Re ψ(u + iv) ≥ ψ(u), and |L′/L(σ)| ≤ −ζ′/ζ(σ). Hence inf_x S(x, √5, 0) ≥ ¼ log m − 1.1 (roughly).
- R3's observed floors, ¼ log m − (0.68…0.83), are consistent with this, and with the infimum at x = 0.

**What is new relative to ζ.** For ζ, S at small x is ~¼ log(x/4π), which is negative below 4π. That is why Planat and HB need RH verification to keep contacts at |x| > X (HB Lemma 2; Planat (A2)). For χ, the conductor lifts the whole floor, so **no finite verification is needed**. This is the genuine content of C2.

### 5.2 Proof obligations (what "not proved" means)

**P1: a uniform floor.**
- Needed: S_χ(x, √5·√q₀, t) ≥ ¼ log m − O(1) for **all** x ∈ ℝ (including |x| ≲ 1) and all t ∈ [0, T(m)], uniformly in m.
- Nothing in the literature read covers this:
  - FGMPS Thm 4.3 is for x ≥ 480, |y| ≤ 1, m ≤ 4·10⁵;
  - FGMPS Prop 8.2(2) is for 3 ≤ y ≤ 4, x ≥ C, the same m range.
- What is needed is a saddle-point estimate of the heat representation (FGMPS (4.1)) at Im z = p.
  - bb's sketch: the Gaussian saddle moves the effective abscissa to Re s* ≈ (1+p)/2 + (t/4) log(m/π), which only helps. This is consistent with R3's rising S(0, p, t).
  - The arbitrary-negative-real-part and Γ-pole bookkeeping is the work; FGMPS (iii) faced the same issue.
- P(P1 provable with FGMPS-type estimates): bb ≈ 0.65, close to R3's 0.6.

**P2: the contact framework for every m.**
- The first-contact / compact-attainment argument (HB Thm 9 proof; Planat Prop 3.3; 2610.18214 (A3)) needs, at each t > 0:
  - finitely many non-real zeros;
  - confinement |x| < X(t).
- For ζ these come from KKL and Polymath Thm 1.5(i). For χ, FGMPS Thm 2.7 and Thm 8.1(1) are proved **only for 3 ≤ m ≤ 4·10⁵**, with constants uniform in that range.
- C2 is a large-m statement, so it needs the per-m version, with m-dependent constants. This is likely routine (KKL-type), but it is not on the record.
- Multiple zeros are handled by Hermite splitting, as in HB.

**Falsifier scope (a correction to SYNTHESIS §3's "cheapest next step").**
- The x-infimum must be checked on **t ∈ [0, T(m)]**, not only at t ∈ {0.05, 0.1, 0.2}.
- For m ≤ 10⁶, T(m) ∈ [0.31, 0.43] (q₀ = 1) and [0.22, 0.24] (q₀ = 9/16). So t ≤ 0.2 covers neither range.

### 5.3 Practical value: asymptotic only

- On R3's own floors, the trivial-strip C2 gives T(10⁶) = 0.312. That is worse than FGMPS's 0.2978 (m ≤ 400) and the paper's conditional 9/32.
- It beats 9/32 only once k ≳ 3.77, i.e. C_m ≳ 3.23, i.e. **m ≳ 10⁷**. Its bounds sit where no other bound exists, but they are not small there.
- The q₀ = 9/16 column (conditional on OAI) gives 0.217 at m = 10⁶. That would improve the paper's 9/32 at m ≈ 10⁶, conditional on OAI **and** on P1/P2.

### 5.4 Sanity and possible improvement (HEURISTIC, not load-bearing)

**Not too strong to be true.**
- A real zero β ≥ 3/4 of L(s, χ), in particular a Landau–Siegel zero, sits at y₀ ≈ 2β − 1 on the imaginary axis (FGMPS Remark 3.5).
- With the zero-density bound N(T+1) − N(T) ≪ log m, and no other zero very close to it (Deuring–Heilbronn repulsion, FROM MEMORY), its landing time is ≳ c/log m. So such a zero forces Λ_χ ≳ c/log m.
- C2's rate log log m / log m sits above that, so it is compatible with exceptional zeros.
- **Any claimed o(1/log m) should be treated as an error signal**: it would exclude Siegel zeros.

**The log log m is an artifact of the bridge.**
- At height p ≥ √5 y, the 1/y enhancement of the local field is lost. The true G ≈ (log m)/(4y) for nearby real zeros, which would give ẏ ≈ −(log m)/2 and landing in time ≈ 2/log m.
- The bridge gives only a rate ∝ y, i.e. exponential decay of q.

**A competitor route.**
- Polymath Thm 1.5 / FGMPS Thm 8.1(1) with the analytic conductor ℓ = log(m(|x|+1)/4π) in place of log x, down to x ≈ 0.
- The Dirichlet sum is then negligible once tℓ ≥ C, and H_t ≈ M_t(s₊) + M_t(s₋) has real zeros by the Thm 8.1(2) phase argument. (FGMPS's Prop 8.2(1) proof bounds the exponent below by (t/16) log x, using log n ≤ ℓ/2; with the conductor kept, ℓ replaces log x.)
- That would give **Λ_χ ≤ C/log m**, beating C2's rate. It needs the same small-x, conductor-uniform input as P1, with no collective contraction.
- In that crude form C is of order 30 (they need (t/16) log ≥ 2). It then beats C2 only when log log m ≳ C/√5, i.e. for astronomically large m.
- A mini-round should weigh both routes.

### 5.5 Is it known?

- **Not in the sources read.**
  - FGMPS (19 Oct 2026), §1.4, p. 8: "On the upper-bound side, only the trivial bound Λ_L ≤ 1/2 from de Bruijn's argument was known." Their prior-work list is Stopple (a lower bound of order −10⁻⁷ for the quadratic family), Andrade–Chang–Miller, Chang et al. (function fields), Lagarias, Dobner (Λ ≥ 0) and Newman–Wu.
  - FGMPS's own results are for m ≤ 400, plus conditional strips. Their Remark 8.2 discusses t₀ ~ C/log(height) at fixed m, not conductor asymptotics.
  - Planat 2609.37164 and 2610.18214, and Hakimoglu-Brown 2610.12803 (including Remark 5, general half-planes), are ζ-only.
  - One alphaXiv discovery search (keywords: de Bruijn–Newman constant, Dirichlet L-functions, conductor) returned only these four papers and Michałowski.
- **bb's P(new) ≈ 0.5.**
  - The idea is a natural two-step combination of FGMPS with Planat's bridge.
  - The 2026 preprint stream on Λ is dense: six-plus ζ preprints in Aug–Oct 2026 (Gordon, Raymond, Gomila, Kornaus, Planat, Hakimoglu-Brown).
  - An FGMPS sequel is the obvious source of a scoop.
- **Sound in principle: yes.** The mechanism is correct, and P1 and P2 are the whole of the gap. It stays inside the "not RH" frame (F6/F7 as R3 scored them).

## 6. KT74 (Kronecker–Hurwitz): READY

**Proposed row.**

> **KT74 (Kronecker–Hurwitz; DQ-1).** Let f(z) = p(e^{izℓ}), where p is a Laurent polynomial, f ≢ 0, and ℓ ∈ ℝⁿ has ℚ-independent entries. Frequencies log n with n ∈ S finite are the case ℓ = (log p)_{p|n∈S}. Let U ⊂ ℂ be open and invariant under real translation, e.g. ℂ∖ℝ or {|Im z| > D}. Then f has no zeros in U ⇔ every torus twist f^θ(z) = p(e^{iθ} e^{izℓ}) has none.
> - Heat weights e^{t log² n} commute with twisting, so Λ(f^θ) = Λ(f).
> - **Test:** a real-rootedness, zero-free or Lee–Yang property of a log-n-frequency object that is preserved under locally uniform limits of real translates is twist-invariant. It is therefore ζ-blind by KT40: the twist orbit contains FE-less, RH-less series, e.g. Liouville.
> - **A claimed escape must name** one of:
>   - a bounded window (R1 C4: refuted);
>   - a non-linear phase that is not small (at fixed N the chirp is small off the line, so KH returns: R1 L2);
>   - the archimedean factor itself (Polymath H_t).
> - **Source:** bb, REVIEW_PLAN_DQ1 §1 (Kronecker + Hurwitz). The published form of (⇒) for U = ℂ∖ℝ is Alon–Cohen–Vinzant 2303.03201 Cor 3.3, p. 8 (bb read it locally this review; the proof is a uniform lower bound away from zeros plus density). (⇐) is θ = 0. This is classical (Bohr) mathematics, not new.

**Checks.**
- Hurwitz needs f^θ ≢ 0, which holds because distinct frequencies are independent.
- U must be open; translation invariance carries the nearby zeros back into U.
- The Laurent-to-polynomial step (multiplying by a monomial) changes no zeros.

**Do not put into KT74:**
- infinite sums: Bohr's half-plane theory (FROM MEMORY) is not part of the proved statement;
- the closed form (§7);
- L2, which can be a cross-reference ("see also R1 L2, fixed-N perturbation").

KT_INDEX v.2026-10-19.8.2, line 231, says KT74 and above are unassigned. Adding the row is the lead's edit on the user's word, with the usual pre-edit copy.

## 7. Erratum: output 6 (bb's closed form)

PLAN.md (line 28) defines Λ(f) = inf{t : f_t real-rooted} over all real t. With f_t = e^t(cos z + a e^{3t} cos 2z), and real-rootedness ⇔ |a e^{3t}| ≥ 1 (unchanged and correct):

**Λ(cos z + a cos 2z) = (1/3) log(1/|a|) for every a ≠ 0.** It is negative for |a| > 1.

REVIEW_PLAN_DQ1 §2(d) and §4 wrote max(0, ·). That is wrong under PLAN's definition, and correct only under a t ≥ 0 convention that nobody stated. `bridge.py` confirms it: for a = 2, −3 and 0.5, f_t is real-rooted at t = Λ + 10⁻⁹ and not at Λ − 10⁻⁶, with Λ = −0.2310, −0.3662 and +0.2310 respectively.

The threshold |a| ≥ 1 and the double zero at z = π are unaffected. REVIEW_PLAN_DQ1.md is left unedited, so its md5 1edd7c26 (cited in RESEARCH_DIVE and SYNTHESIS) stays valid. This section is the correction of record. SYNTHESIS §2 item 6 should read as above.

## 8. SYNTHESIS: other points

- **§1, R3 row.** "every kernel follows the same zeros→zeros map": yes, and it is a bijection (§3a).
- **§1, the three-way reason (a)/(b)/(c).** A faithful summary of *this dive's* failures, not a theorem. R1 C4 failed a fourth way: it was **false**, refuted by computation. Suggested CORE wording:
  > "In DQ-1 every positivity, real-rootedness or FQ property tried was decided by (a) a torus-wide property (twist-invariant, KT74 + KT40), (b) the archimedean factor alone (DH-shared), or (c) the zero set itself (a t = 0 statement; equivalently at any single t), or else was false (R1 C4)."
- **§1, post-processor sentence.** "Can never be the sign source": correct for the strip theorem (L0). Do not extend it to "dynamics" in general (§3b caveat).
- **§2, output 2.** Use the §1.2 wording: scope t ≤ 1/2; class G only for pole-free L under GRH; not ζ-specific.
- **§2, output 4.** Use §3: "no monotone real-forcing flow functional proves RH; the zero flow is a bijection on configurations".
- **§2, output 5.** Use §4.1 ("limiting real-part set") and §4.2 (any kinked kernel).
- **§3, R3 C2.** Correct the falsifier's t-range (§5.2). Add P1, P2 and the practical scope (§5.3).

**Not checked by bb:**
- R2's class-V strip sketch, and R2 C2 (⇐);
- Vedana 2608.10121 (not read);
- re-runs of any R1–R4 script;
- R3 C1 (the cone) and R4 K1–K5 (not requested);
- the Ono/Suzuki readings.

## 9. For the user's decision

- **Close DQ-1's RH question NO.** bb concurs.
- **R3 C2 as a separate non-RH mini-round.** bb's view: sound in principle, worth a desk round only if the user wants a Λ_χ follow-up. Scope it as:
  1. literature first (FGMPS sequels; KKL-type results for L-functions);
  2. P1 as an analytic estimate, with the competitor C/log m route considered alongside;
  3. a falsifier covering t ∈ [0, T(m)] and all x;
  4. P2.

  Its value is asymptotic (m ≳ 10⁷ even on optimistic floors), so it is a "v2 / companion" item, not a headline.
- **Nothing in this review leaves the team.**
