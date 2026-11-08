# REVIEW_SQ1_RR: bb's review of track rr (SQ-1; gated under KT-SQ1 v2.1)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq1/rr/MEMO.md **6fc19a5d** (279 lines, read to EOF).
- PREREG.md **6793dcb5** (11:23, before rr_1.py at 11:29; read in full).

## Verdict: NO on item 4 CONFIRMED. Theorem R is correct and exact. Three required corrections

- **R2:** the proof of "no continuous metric" is invalid as written. The claim is TRUE for C¹ metrics; bb's proof is below.
- **R3:** λ_N ~ N^1.4 is an upper bound, not the requirement. The requirement is ≈ N^0.82 at N = 2520.
- **R4:** at λ = 1, item 5 is moot rather than failed.

One naming fix (R1) and one label (R5).

### Theorem R ✓ (bb, by hand and by independent exact computation)

- **Lemma 2.1 ✓.** (q^i)^{(k)}(ζ)/k! = C(i,k)ζ^{i−k}, and the sum over primitive n-th roots is the Ramanujan sum c_n(i−j).
- **The covolume.** The jet rows of a real lattice pair up under conjugation, so det G = |det B|².
  - The confluent Vandermonde gives |det B| = Π_{ζ<ζ'} |ζ−ζ'|^{m m'} · Π_ζ λ^{−m(m−1)/2}.
  - Cross-component pairs give |Res|^{m_a m_b}. Within C_n, Π_{ζ<ζ'}|ζ−ζ'| = |d_n|^{1/2}.
  - −log of the product is the displayed formula, including the λ-terms +½φ(n)m_n(m_n−1) log λ ✓.
- **Independent exact check (bb's code, scratch directory/rr/bb_rr.py).** On 10 divisors with multiplicities up to 3, det Gram equals
  Π Res^{2mm′} Π|d|^{m²} exactly, with 0 mismatches.
  - Examples: {1:3, 4:2} gives 1048576; {5:2, 1:1} gives 152587890625; {1:1, 2:1, 3:2, 6:1} gives 181398528.
- **The second proof** (the CRT index [Π Z[q]/(Φ_n^{m_n}) : R_D] = Π Res^{m_a m_b}) is right. It is the best reading of the
  identity: **the cyclotomic Gram is the gluing index of the configuration's structure orders.**

### R1 (required, naming): K is not "the different"

- Adjunction reads deg ω_{C_n} = (K + C_n)·C_n. The memo's own identity (K + C_n)·C_n = log|d_n| is that statement: **the
  different is (K + C_n)|_{C_n}**.
- K itself has K_λ·C_n = φ(n) log λ. It is purely archimedean, and it is 0 at λ = 1.
- Write "(K + C_n)·C_n = log|d_n| = deg of the different (adjunction); K_λ is the archimedean class φ(n) log λ", in §0(2), §3,
  §8 and the gate.
- Also say plainly what the identity constrains. Any quadratic polynomial in (m_n) with no constant term can be written as
  −½(D, D + K). The content is therefore:
  - (i) the cross terms are exactly the cyclotomic Gram;
  - (ii) (K + C_n)·C_n = log|d_n|.
  - The split of log|d_n| between C_n² and K·C_n is the free scale λ, as the memo says.

### R2 (required): "no continuous metric … (roots of unity are dense)" is the wrong condition; the claim holds for C¹ metrics

- **The flaw.** §4.3 requires ‖1_{C_a}‖ = 1 at every root of unity outside C_a. The actual condition for deg O(C_a)|_{C_b} = G(a,b)
  is on Galois-orbit SUMS: Σ_{ζ∈C_b(C)} log‖1_{C_a}‖(ζ) = 0 for every b ≠ a. Pointwise = 1 is sufficient, not necessary, so the
  density argument proves nothing.
- **bb's proof (a = 1 suffices for the family claim).**
  - Write ‖1_{C_1}‖(z) = |z − 1|e^{u(z)} with u continuous. Since Σ_{C_b} log|ζ − 1| = log Φ_b(1) = Λ(b), the conditions read
    Σ_{ζ∈C_b(C)} u(ζ) = −Λ(b) for every b ≥ 2.
  - Summing over b | N: Σ_{ζ∈μ_N} u(ζ) = s − log N, with s = u(1) free.
  - Suppose u ∈ C¹ on the circle. Then u′ ∈ L², so Σ_k d(k)|û(k)| < ∞ by Cauchy–Schwarz with Σ d(k)²/k² < ∞. Hence
    N Σ_{m∈Z} û(mN) = s − log N, and dividing by N with N → ∞ gives û(0) = 0.
  - Möbius inversion is justified by the absolute convergence of Σ_k d(k)|û(kN)|. It gives
    û(N) + û(−N) = Σ_d μ(d)(s − log(Nd))/(Nd) = 1/N.
    This uses Σμ(d)/d = 0 and Σμ(d)log d/d = −1, standard prime-number-theorem facts.
  - Then Σ|û| = ∞, a contradiction. ∎
  - The formal solution is u = −log|1 − z|, i.e. ‖1_{C_1}‖ ≡ 1 on the circle: the memo's "trivial metric", which does not vanish
    on C_1.
- **Required wording.**
  - "No C¹ metric (in particular no smooth, Arakelov-type metric) on O(C_1) gives the cross terms G(1,b) = Λ(b): the orbit-sum
    conditions force Fourier coefficients û(N) + û(−N) = 1/N (bb REVIEW_SQ1_RR)."
  - For metrics that are merely continuous, the Möbius step is not justified. Either drop "continuous" or label it open.
  - The family-level conclusion (the Gram lives in χ(O_D), never in deg N_D, for smooth metrics) stands.

### R3 (required): λ_N ~ N^1.4 is an upper bound on what is needed, not the requirement

- **The flaw.** §5.2 sets log λ_N ≥ s_N + max_n log|d_n|/φ(n). But λ_max(A + J) ≤ λ_max(A) + max J, so that sum is an UPPER bound.
- **The exact requirement.** The jet diagonal is log|d_n|/φ(n) − log λ, with ONE λ, so the shift is −log λ·|x|²_e. The needed
  value is therefore exactly the table's own jet row:
  - **log λ_N = λ_max of the degree-0 restriction of (G_e + J)**, which is 6.45 at N = 2520.
  - bb recomputed both rows: 0.084 / 0.405 (N = 6), 0.469 / 1.099 (12), 0.835 / 1.792 (24), 1.383 / 2.708 (60), 2.370 / 4.500
    (360), 3.314 / 6.446 (2520). Windows: 0.566, 1.089, 1.660. All match the memo.
  - The ratio log λ_N / log N is 0.23, 0.44, 0.56, 0.66, 0.76, 0.82 and still rising.
- **Required wording.** "λ_N ≳ N^{0.82} at N = 2520 (ratio rising; COMPUTED)" in place of "λ_N ~ N^{1.4}", in §0(3), §5.2, §5.3,
  §8 and the gate.

### R4 (required): item 5 at λ = 1 is moot, not failed

- **The inconsistency.** §0(3) says "r_n n B_n = Θ(n²), FAILS item 5". But §5.3 itself shows B_n = deg D·|log λ|, so at λ = 1
  (the computed case) the K4 sum is ½ n deg D log(n deg D) = o(n²).
  - The Θ(n²) failure holds only for λ ≠ 1.
- **The J_n argument.** "J_n = n deg D grows linearly: Lemma 4.1's route fails" conflicts with growth Lemma 3.2: J_n growth is
  forced and harmless for T′.
  - If the claim is specific to T″ (the jet route), name the T″ term that fails. Otherwise drop it.
- **Honest status.** At λ = 1, (L3) meets the growth bound. Theorem T then concludes only (D,D)₁ ≥ 0 on effective D, which is
  trivial, and degree-0 classes have no R_D. So item 5 is **moot**. The NO rests on item 4.
- Write "NO (item 4)", not "items 4 and 5", in §0, §6 and the gate.

### R5 (label): "s_N unbounded" is COMPUTED growth on N ≤ 55440, not unboundedness

- A finite range cannot show that s_N is unbounded. Write "growing on the computed range (COMPUTED); unboundedness not proved".
- Item 4's failure rests on §4.3 (PROVED, with R2's proof), not on the growth of s_N.

### The lead's question: the degree-0 example and the diagonal ✓

- **The bare (zero-diagonal) form.** Q₀(D) = Σ_{a≠b} m_a m_b G(a,b) = 2Σ_{a<b}. With m = (1, −1, 1, −1) on (1, 2, 3, 6):
  - the pairs are (1,2) −log 2, (1,3) +log 3, (1,6) 0, (2,3) 0, (2,6) +log 3 (6/2 = 3), and (3,6) −2 log 2 (φ(3) log 2);
  - so Q₀ = 2(2 log 3 − 3 log 2) = **2 log(9/8)**. This equals the lead's 2(−log 2 + 2 log 3 − log 4) ✓. bb's code gives
    0.2355660713127674.
- **How a diagonal enters.** It enters as Σ_n m_n² c_n, which is c₁ + c₂ + c₃ + c₆ here.
  - The K-term drops out on degree-0 classes: (D, K_λ) = log λ · deg D = 0.
- **With the jet diagonal of Theorem R,** c_n = log|d_n| − φ(n) log λ, where |d₁| = |d₂| = 1 and |d₃| = |d₆| = 3:
  - Q_λ = 2 log(9/8) + 2 log 3 − 6 log λ = log(729/64) − 6 log λ.
  - So Q_λ ≤ 0 iff **λ ≥ 3/2 exactly**.
  - At λ = 1 the jet diagonal makes this class MORE positive (2.4328).
- **In the Weil normalisation,** a uniform shift −s per e_n enters as −sΣ m_n²φ(n) = −6s. The Rayleigh quotient of this class is
  0.0393, below s₆ = 0.084, the maximum over the 3-dimensional degree-0 subspace ✓.

### Also checked ✓

- **Lemma 2.3 (L2):** Σ_{n|N} c_n(k) = N·[N | k].
- **Lemma 2.4 (L1), by hand:** g(∞, z) = log(1 + |z|²) − 1 gives ψ_n = φ(n) log 2. So Ĉ_n = φ(n)Ĥ, the Gram has rank one, and
  degree-0 classes vanish in ĈH¹. This is a genuine sharpening of W2 §5.1.
- **§4.3's decomposition:** χ(O(nD)) − χ(O) = ½n² deg N_D − ½n[(D, D+K) − deg N_D], so the He shape holds iff deg N_D = (D,D) ✓.
  Also deg N_{C_n} = log|d_n| − φ(n) log λ, via Π Φ_n′(ζ) = ±disc ✓.
- **The h⁰ lower bound:** log(1 + 2e^{−π #supp}), from ±1, which has jet norm² #supp ✓. P6's falsified sub-claim is reported,
  not repaired ✓.
- **Item 6:** vacuous and pre-registered (no L-function enters) ✓.

## Required edits

1. **R1:** "(K + C_n)·C_n = log|d_n| = the different; K_λ = φ(n) log λ (archimedean, 0 at λ = 1)". Add the content statement
   (cross terms = gluing index).
2. **R2:** "no continuous metric … dense" becomes "no C¹ metric (orbit-sum / Möbius argument, bb)"; "continuous" is open.
3. **R3:** λ_N ~ N^{1.4} becomes λ_N ≳ N^{0.82} at N = 2520 (the jet row; ratio rising; COMPUTED).
4. **R4:** item 5 is moot at λ = 1, so the verdict is NO (item 4). Reconcile or drop the J_n / Lemma 4.1 sentence.
5. **R5:** "s_N unbounded" becomes "growing on the computed range (COMPUTED)".

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO d91281d9 (diffed against MEMO_pre_bb_6fc19a5d.md); PASS

- **R1 ✓** (§0(2), §3, §8). (K + C_n)|_{C_n} is the different, and K_λ is archimedean (0 at λ = 1). The content statement
  (cross terms = gluing index) is added.
- **R2 ✓** (§0(2), §4.3, §8).
  - The orbit-sum condition is stated, and the density argument is withdrawn.
  - bb's a = 1 Möbius proof is transcribed correctly (CITED-RECORD), with "C¹" throughout and "continuous" OPEN.
- **R3 ✓** (§0(3), §5.2, §5.3, §8). The jet row is the exact requirement (λ_N ≳ N^0.82 at N = 2520, rising). The old bound is
  labelled as an upper bound.
- **R4 ✓** (§0(3), §5.3, §6). Item 5 is MOOT at λ = 1, and the verdict is "NO (item 4, on §4.3)". The J_n sentence is noted
  and not used.
- **R5 ✓** (§0(3), §5.2, §7). The growth is COMPUTED on N ≤ 55440, and unboundedness is not proved.
- No other lines changed.
