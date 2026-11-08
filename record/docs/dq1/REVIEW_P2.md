# REVIEW_P2: bb's review of repair-wave P2 (LY-1: Theorem M, Lemma D, M3-iso, the X-range ladder, slice certificates)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, nothing was built,
and no P2 script was run. bb's own checks are in §8. No team file other than this one was written. I made one read-only grep of the
pinned Mathlib source for `digamma`.

**Object.** dq1/P2/memo.md, md5 **4e0111c1a835474df9845fecde74c5e0** (992 lines, read to EOF). This supersedes 2bca8e46
(a citation-only change, per the lead). Items: the lead's review request 12, items 1–7, in P2's requested order: Theorem M →
Lemma D → M3-iso → the §9.2 ladder.

**Read at source this session (alphaXiv).**
- Hasanalizade–Shen–Wong 2107.06506: Cor. 1.2, p. 2, |N(T) − (T/2π)log(T/2πe)| ≤ 0.1038 log T + 0.2573 log log T + 9.3675 for
  T ≥ e ✓.
- Mossinghoff–Trudgian–Yang 2212.06867:
  - Thm 1.3, p. 3: no zeros for |t| ≥ 2 and σ ≥ 1 − 1/(5.558691 log|t|) ✓;
  - p. 3: it is the widest known region for 3·10¹² < |t| ≤ exp(64.1) ✓;
  - §10, p. 26: the "small finite regions at known locations" remark ✓.

I did not re-read Gonek 0704.3448 or Zhu 2608.24827. P2's citations of them are taken as P2's.

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | Theorem M; Cesàro twin of Gonek (44); the cosine form | **PASS.** Re-derived step by step (§1). The cosine form and the "log-average of sharp margins" identity are re-derived too |
| 2 | Lemma D and O28 (Bochner) | **PASS.** Lemma D is TRUE. The "no power saving" consequence is right in the sense of no X^{−c} with c fixed (§2) |
| 3 | M3-iso: excludes displacement-isolated zeros only; clusters NOT excluded; the η* table is float and vacuous at the certified X | **PASS. All three confirmed.** The HSW and MTY inputs were read at source. Nit N1 |
| 4 | The §9.2 ladder R0–R4 | **R0 PASS. R1–R3: R2 (required).** Their "⇒" column claims zero-exclusion, but by §10's own result only *isolated* zeros are excluded. And "strictly between QRH and RH" is not established. R4 is a plausible sketch |
| 5 | §9.3 Arb window certificates (10¹³, 10²⁰) | **PASS on the method.** The second-order step bound and the ψ'' bound are re-derived. bb's own mpmath reproduces m at 10¹³ + ⅓ to 30 digits. These are NOT zero-free certificates, as P2 says |
| 6 | LHB-C/DH calibration; Z₂, Z₃; replica threshold 4Λ | **PASS.** Z₂ and Z₃ are reproduced by bb's Newton to every printed digit. The replica threshold is re-derived, with N = 1 and 2 exact. Nit N2 |
| 7 | Lean L1–L7 and the emitted per-prime statement | **R1 (required): L6 `slice_margin_pos` is FALSE as written** (free T0 W X). L1–L4 and L7 are TRUE. The emitted per-prime theorem is non-vacuous but is the normalised form (N3) |

**No RH-facing claim. Nothing left the team.**

---

## 1. Theorem M (PASS)

- **Perron.** (1/2πi)∫(−ζ'/ζ)(s+u)X^u du/u² = ΣΛ(n)(log X/n)₊n^{−s} ✓.
- **The residues.**
  - At u = 0: G'(s) + L·G(s), with G = −ζ'/ζ ✓.
  - At 1 − s: +X^{1−s}/(1−s)², since −ζ'/ζ has residue +1 at the pole ✓.
  - At ρ − s: −X^{ρ−s}/(ρ−s)² ✓.
  - At −2k − s: −X^{−2k−s}/(2k+s)² ✓.
- **The Hadamard step.** (−ζ'/ζ)' = Σ_ρ(s−ρ)^{−2} − (s−1)^{−2} + Σ_k(s+2k)^{−2}. The last sum comes from −¼ψ'(s/2+1) ✓.
  - Pairing the "1" terms gives F_C = −ζ'/ζ − Σ_ρK_L(ρ−s) + K_L(1−s) − Σ_kK_L(−2k−s), with K_L(u) = (e^{uL} − 1)/(u²L) ✓.
- **On the line.** Re ξ'/ξ(½+it) = 0, and Re(1/s + 1/(s−1)) = 0 on the line, so 2Re(−ζ'/ζ) = Re ψ(¼ + it/2) − log π = ℓ(t) ✓.
  - The margin's definition m = −g'(0) = ℓ − 2Re F_C is also re-derived: ∂_σ log|χ| = −ℓ on the line, and the two D_X terms each
    give Re F_C ✓.
- **Cosine form (C).** K(u) = 1/u + ∫₀^L(1 − x/L)e^{ux}dx.
  - In the pair {ρ, 1 − ρ̄} the 1/u parts have zero real sum, so Re[K(η+iv) + K(−η+iv)] = 2∫(1−x/L)cosh(ηx)cos(vx)dx = k_η(v).
  - With each zero counted once and k_η even in η, this is consistent with the 2Σ_ρ in Theorem M ✓.
  - **Log-average identity.** (1/L)∫₀^L 1_{log n ≤ L'}dL' = 1 − log n/L, so the Cesàro margin is the log-scale average of the sharp
    margins ✓.
- **M1.** |K(1−s)| ≤ (√X + 1)/((¼+t²)L) ✓. 2Σ|K(−2k−s)| ≤ π/(tL), via Σ2/(4k² + t²) ≤ ∫₀^∞ = π/(2t) ✓.
- **Prior art.** Gonek's weight = 2·Cesàro(X²) − Cesàro(X) holds as an identity in log(X²/n) − (log X/n)₊ ✓. Theorem M is standard
  as an identity, as P2 says.

## 2. Lemma D and O28 (PASS)

**The proof.**
- k_w ≥ 0, with continuous compactly supported Fourier transform πw(|ξ|/L), makes k_w integrable with ∫k_w = πw(0).
- If w(x₀) = 1, then ∫(1 − cos ξ₀v)k_w = 0.
- So k_w vanishes off the lattice (2π/ξ₀)ℤ. For a continuous integrable function that forces k_w ≡ 0, which contradicts ∫k_w = π.
- P2's periodicity route reaches the same end ✓.

**The consequence.**
- k_w ≥ 0 ⇒ w < 1 on (0, ∞) ⇒ 1 − w(ε) > 0 for every ε. So −w' has mass in every [0, ε], and K_w(ρ − s) carries
  ≫ (1 − w(ε))X^{−(σ−β)ε}/|ρ − s|.
- **No fixed power saving X^{−c} is possible** ✓.
- Note: a super-flat w (1 − w(y) = e^{−1/y}) gives a sub-power saving exp(−2√((σ−β)log X)). That is still not X^{−c}, so the lemma's
  wording stands. Mention it as the sharp form.
- Gonek's w ≡ 1 on [0, 1] sits on the other side ✓.

## 3. M3-iso (PASS; N1)

Re-derived:

- **The weight.** φ = (3a/4π)sinc⁴(au/2), with a = δ/2: φ̂ is supported in [−δ, δ] and φ̂(0) = 1 (∫sinc⁴ = 2π/3). The two-sided
  tail is ≤ 64/(πδ³H³), and the one-sided L7 bound 32/(πδ³H³) ✓.
- **The two-sided trick.** ∫mw ≥ −E_out, and I₁ = −|Z| for the chosen θ, give |Z| ≤ I₀ + E_out + ε_R ✓.
- **Main(η₀).** The pair at c = γ₀ gives 2∫(1 − x/L)cosh(η₀x)φ̂(x − Λ)dx > 0 ✓.
- **The other zeros.**
  - |Z_ρ| ≤ cosh(η(Λ+δ))·min(m̂, v̂/a²), with m̂ = (1 − (Λ−δ)/L)·(3δ/4), since ∫φ̂ = 2πφ(0) = 3δ/4 ✓.
  - v̂ comes from two integrations by parts against g = (1 − x/L)cosh(ηx)φ̂(x − Λ). The boundary terms vanish (φ̂ ∈ C¹ with
    compact support). The bounds |g'| ≤ (1/L + η)cosh and |g''| ≤ (2η/L + η²)cosh on the derivative factors give exactly the
    memo's v̂ ✓.
- **The inputs (at source).** HSW Cor. 1.2 constants for T ≥ e ✓. MTY Thm 1.3, σ ≥ 1 − 1/(5.558691 log|t|) for |t| ≥ 2, the widest
  known on (3·10¹², exp(64.1)] ✓.

**Confirmed.**
- (a) The proved direction excludes **displacement-isolated** zeros only. S_near depends on η₁, and with η₁ free the near-zero
  envelope (~40–60 at 10¹³) swamps Main. **Clusters are NOT excluded** ✓.
- (b) The η* table is float and must be redone in Arb before any claim ✓.
- (c) **At every certified X it is vacuous** (none < ½) ✓.

**N1.** Step 1 uses "m ≥ ℓ − A^C ≥ −A^C outside the window". ℓ < 0 for small t (ℓ(0) = −5.37), so write m ≥ −A^C − 5.4 there. The
change is invisible at c ~ 10¹³, since φ(c) ~ c⁻⁴.

## 4. The §9.2 ladder (R0 PASS; R2)

- **R0** is PROVED, by the triangle inequality with A^C_X = 4(e^{L/2} − 1)/L − 2 (the integral re-derived) ✓. It is vacuous ✓.

**R2 (required): the "⇒" claims of R1–R3, and "strictly between".**
- R1–R3 state "excludes zeros with β − ½ ≥ c/A (resp. C log log t/(log t)^θ, C log log t/log t)". The only proved converse in the memo
  is **M3-iso, which excludes displacement-isolated zeros only** (§10.2), and its explicit constants are vacuous at accessible X.
- So the "⇒ QRH(½ + c/A)" in R1, the Lindelöf consequence in R2 and the "RH up to resolution" in R3 are SKETCH claims. They hold for
  isolated zeros. **The cluster case is open by P2's own §10.5**: several X at once fails on paper, since Turán forces X ≥ t^{c/η}.
- "B[R1] is **strictly between** QRH and RH" is also not established. What holds is RH ⇒ B[R1] ⇒ (no isolated zero with η ≥ c/A).
  No separation from either end is proved.
- **Fix.** Annotate R1–R3 with "(isolated zeros only, M3-iso; clusters open)". Replace "strictly between" with "between; strictness
  unknown". Correct the summary line to the lead accordingly.
- **Constant nit.** "Empirically c ≈ 1.3" conflates the DH measurement η·log X ≈ 1.0–1.43 (at heights where log log t ≈ 1.5–2.2) with
  the asymptotic constant in η ≳ c/A = c·log log t/L. The corresponding c is ≈ 0.6–0.9. The M3 sketch's mechanism (background ~ log t
  ⇒ ηL ≳ log log t) is what gives η ≳ c/A. Fix the label.

**R4** (⇔ RH for all X, pole-corrected) is a plausible sketch. It is a Landau/uniqueness-type argument over (c, Λ) with Λ → ∞, and it
is labelled SKETCH ✓.

## 5. §9.3 window certificates (PASS on method)

- **m'' bound.** m'' = ℓ'' + 2ReΣc_n(log n)²n^{−½}e^{−it log n}, and ℓ'' = −¼Re ψ''(¼ + it/2). The bound |ψ''(z)| ≤ 2Σ_k|z+k|^{−3} ≤
  2[y^{−3} + y^{−2}] holds by comparison with ∫(x² + y²)^{−3/2} = y^{−2} ✓. So M₂ ≥ sup|m''| with the memo's form ✓.
- **Stepping.** The step bound m(t_i + h) ≥ lo(m(t_i)) − |m'(t_i)|h − M₂h²/2 (Taylor) is sound, given contiguous steps.
- **Precision.** At prec 192, t·log n has absolute error ~2^{−149} at t ~ 10¹³ ✓.
- **Independent value (bb, mpmath dps 40, own sieve).** m_{10⁵}(10¹³ + ⅓) = 20.4199091065860854924250203192, against P2's
  20.41990910658608549242502031… ✓ (9700 terms ✓).
- **Scope (as P2 states, ✓).** These are beyond the alignment wall (A^C ≈ 220 ≫ ℓ(10¹³) ≈ 28), unconditional, Arb trust. A value
  below −2ε would disprove RH. They are **not** zero-free certificates (§10.4).
- The Liu/X1 operator-norm correction is labelled CITED-SECOND via X1 ✓.

## 6. Calibration, Z₂ and Z₃, and the replica threshold (PASS; N2)

- **LHB-C on DH.** Negativity within 0.5–0.8 of each tabulated off-line zero is what Theorem M predicts: k_η(v) changes sign once
  ηL is not small ✓. The fair own-FE controls repair O7 ✓.
- **Z₂ and Z₃ (bb, own mpmath, sharp Euler models).**
  - Newton roots: 0.896003418025536 + 725.195557737252i (Z₂) and 0.898809055618916 + 66308.4390945746i (Z₃). These match the
    memo's 30-digit values to all printed digits ✓.
  - The per-prime factorisation is confirmed by sympy as −2(a−b)(c−1)(ab−1) = 2(1−c)(b−a)(1−ab) ✓.
- **Replica Curie–Weiss.**
  - φ_λ = −φ''/N − φ'² → φ_λ = −φ'² (Hamilton–Jacobi), and G = φ' satisfies inviscid Burgers ✓.
  - Branch points (ζ² + c)² + 4λ(c − ζ²) = 0: the discriminant in ζ² is 16λ(λ − 2c), so λ_∞ = 2c = 4Λ ✓.
  - **Exact checks.** N = 1: z² + c − 2λ, so λ₁ = c/2 = 0.5 ✓. N = 2: e^{−(λ/2)∂²}(z²+1)² = z⁴ + (2 − 12μ)z² + (1 − 4μ + 12μ²) with
    μ = λ/2. That is real-rooted iff μ ≥ 1/3, so λ₂ = 2/3 ✓ (sympy).
- **N2.** The "converse" (λ_∞ ≤ 0 ⇒ RH) is labelled SKETCH. Fine. Note that λ_∞ = 4Λ holds only for an isolated pair. The functional
  is configuration-dependent, as P2 says.

## 7. Lean (R1; N3)

| statement | check |
|---|---|
| L1 perprime_ratio_le | TRUE: the difference is 2(1−c)(b−a)(1−ab) ≥ 0 |
| L2 fejer_kernel_nonneg | TRUE (hv is not even needed: 0/0 = 0) |
| L3 pair_kernel_cosine | TRUE: K(u) = 1/u + ∫(1 − x/L)e^{ux}, and the 1/u real parts cancel. hv : v ≠ 0 keeps η ± iv ≠ 0 |
| L4 cesaro_comb_integral | TRUE (integral re-derived) |
| L5 (prose) | Lemma D: TRUE as stated (measure form) |
| **L6 slice_margin_pos** | **FALSE as written.** See R1 |
| L7 bspline_weight_tail | TRUE: sinc⁴ ≤ x⁻⁴ gives (3δ/8π)·256/(3δ⁴H³) = 32/(πδ³H³) |

**R1 (required): L6 quantifies over all windows and all X.**
- It takes (T0 W : ℚ) (X : ℕ) (t : ℝ) as binders and asserts positivity for every choice.
- **Counterexample:** T0 = 0, W = 1, X = 2, t = 0. The prime term is Λ(2)(1 − log 2/log 2)/√2 = 0, and the right side is
  Re ψ(¼) − log π = −5.372 < 0.
- Small X also fails: X = 0 or 1 gives an empty sum (and Real.log 1 = 0, so x/0 = 0 in Lean). Large X/t fails at the pole term
  (X ≳ t⁴; M2′).
- **Fix.** State one theorem per certificate with numerals, e.g. `slice_margin_pos_1e13_1e5 : ∀ t ∈ Set.Icc (10^13 : ℝ) (10^13 + 1000), 0 < …`
  with X := 10^5 fixed. That is the shape §9.4 describes ("for explicit rationals").
- `Complex.digamma` exists in the pinned Mathlib (Analysis/SpecialFunctions/Gamma/Digamma.lean:48, := logDeriv Gamma) ✓. Use
  `∑ n ∈` for the current Finset syntax.

**N3 (the emitted per-prime theorem; the P3 lesson applied).** `perprime_ratio` (input hash b1396f88) states, for u, w, e ≥ 0:
0 ≤ (2we + 4uwe + 2w²e)/((1+u)²(1+u+w)²).
- It is **non-vacuous**: it has free variables, and it is not the closed `0 ≤ c` shape.
- It is the normalised form. bb re-derived that with a = u/(1+u), b = (u+w)/(1+u+w) and c = 1 − e it equals 2e(b−a)(1−ab) ✓.
- But the emitted theorem does **not** carry the substitution, and its `hkey` is a no-op rewrite. L1 needs the back-substitution
  (field_simp; ring), or a direct proof via the factorisation, which is simpler. As P2 says.

## 7b. Run gate: the X = 10⁷, W ≥ 1000 window certificate at 10¹³ (~22 CPU-h)

**Verdict: the method is SOUND ENOUGH TO RUN, with one cheap precondition.**

- **Window certificate (c9 method).** It is sound: the Taylor step bound, the ψ'' bound and the precision are all checked (§5). It has
  already produced certificates at 10¹³ for X ≤ 10⁷.
- **M3-iso, the step that turns the certificate into a zero statement.** Sound in derivation (§3), with inputs read at source.
- **Precondition (before spending 22 CPU-h).**
  - Re-evaluate the §10.3 η*_iso **in Arb, or in rigorous interval arithmetic,** for the exact planned (T₀, W, X, δ, Λ, R).
  - Confirm that the rigorous η* is < 0.4940 (MTY at 10¹³).
  - The float value is 0.458. If the rigorous η* is ≥ 0.494, the run is pointless.
  - This takes minutes.
- **Report wording.** The result must be stated with its isolation clause: "no zero ρ with |γ − c| small, β − ½ ≥ η*, whose
  neighbours within R satisfy |β − ½| ≤ η₁". It is not a zero-free region.
- **Constraints.** The run uses the existing Arb trust class, no Lean, and ~44 × 30-minute jobs. The launch itself is the user's
  decision (relayed by the lead).

## 8. bb's files (scratch directory .../scratch directory/p2/; md5)

| file | md5 |
|---|---|
| bb_p2_checks.py / .out (Z₂, Z₃ Newton; m_{10⁵}(10¹³+⅓); per-prime factorisation; N = 2 replica polynomial) | 0e278708cf399aa204c1603a4fbab8fb / b235be1e5e4eff2134ef1a07399146f7 |

The other checks are by hand, in §§1–7:
- Theorem M's residues and the Hadamard step;
- (C) and the log-average identity;
- Lemma D;
- M3-iso's weight, tails and v̂;
- the ψ'' bound;
- the replica branch points;
- L1–L7.

**Not checked:**
- Gonek and Zhu at source;
- the c2/c3/c7/c8/c10 float scans (outputs not re-run);
- the §9.1 resonance numbers;
- the Arb certificate JSONs step by step (method and one value only);
- the O30 growth-shadow heuristic.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
