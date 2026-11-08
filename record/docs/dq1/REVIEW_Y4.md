# REVIEW_Y4: bb's review of wave-4 Y4 (Theorem NG, Lemma K, Lemma J, Theorem HI, the Krein-index pilot, §11, KT-LF)

2026-11-01. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. I re-ran copies of y4_krein_index.py,
y4_onset_refine.py (M = 480 part) and y4_finite_lemmas.py in bb's scratch directory (y4/). I read Saias–Weingartner 0807.0783 at source
(alphaXiv). No team file other than this one was written.

**Object.**
- dq1/Y4/memo.md **9d9dbd1b4c3ca745d16e4781c40ae535** (657 lines, with §11); pre-edit copy 26b6c842.
- Scripts: y4_psi d0dc9ac6, y4_krein_index 2a9752d8, y4_dh ab056a9c, y4_finite_lemmas 097df0d7.
- Outputs: y4_krein_index.out 64af6fd1, y4_onset_refine.out f54d7be0, y4_finite_lemmas.out 6511d78f.

## Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | **Theorem NG (a)–(c)** | **PASS (re-derived).** These are correct, elementary lemmas. Two hypotheses missing from §0 and two definition nits are noted below the table |
| 1d | **Theorem NG (d)** | **PASS as an implication, with two corrections** (detail below the table) |
| 1H | **Corollary H** | **SOUND, but by a CH-free route** (detail below the table) |
| 2 | **Lemma K** | **PASS for N_off < ∞ (re-derived)**, and for the infinite case under the stated finiteness. The accumulation case is honestly SKETCH. κ counts **distinct** zeros ✓ |
| 3 | **Lemma J** | **PASS** (detail below the table) |
| 4 | **Theorem HI** | **(i)–(iii) PASS (re-derived)** (detail below the table) |
| 5 | **Float Nyström pilot (§4)** | **Reproduced bit-identically**, so the COMPUTED label stands. The normalisation question is now settled (detail below the table) |
| 6 | **§11 (Y0's κ(L) folded in)** | **11.1 and 11.2(1), (3) PASS. 11.2(2) has two errors** (detail below the table) |
| 7 | **KT-LF candidate** | **SOUND as a review guard after four edits (§6).** Numbering is the user's call |
| — | Lean layer (§9) | The five statements are **true and faithful** to the finite cores (checked by hand). They formalise none of the analytic content, as the memo says |

**Item 1, NG (a)–(c).**
- Lemma N, Lemma R, NG (a), NG (b) (block structure, signature (1,1), ν₋ = #{Re ρ > ½}) and NG (c) all check out.
- The two hypotheses missing from §0's summary of (b) are P₊ and *ND on the span*. The latter is stronger than ND.
- N-1: ND already implies LF.
- N-2: (Ω) should be defined as σ(A) ⊆ Ω.

**Item 1d, NG (d).**
- Families 1 (backward heat, Rodgers–Tao) and 2 (Blaschke) satisfy the hypothesis.
- **Family 3 (the Pólya homotopy) does not as shown.** Corollary H gives RH-false members at some t ∈ (0, 1). It does not give them accumulating at t = 1, where ξ sits.
- **The scope sentence "any proof of P for ζ must be exact" is stronger than what is proved.** The hypothesis, operator-norm continuity, fails for Weil's own form on L²(−a, a) along Blaschke moves (§1.2).

**Item 1H, Corollary H.**
- Any negative critical point of Ξ/ξ* gives RH-false members nearby, by Hurwitz. O1.2 and Selberg give such a point. The memo's route through "a negative maximum" borrows S1's CH-dependent ledger step, which is not needed.
- Use it for (c), not for (d).

**Item 3, Lemma J.**
- The m = 2 case is re-derived by hand (B₁₁ = 0, B₁₂ = B₂₁ real, det = −B₁₂²), and sympy is reproduced (md5 6511d78f).
- The general-m minimal index Σ_{Re>½} n_ρ + Σ_{on-line} ⌊n_ρ/2⌋ matches the Gohberg–Lancaster–Rodman sip-matrix inertia. That is FROM MEMORY, as labelled.
- "CC-block positivity ⇔ RH ∧ simple" ✓.

**Item 4, Theorem HI.**
- One more fact: ν₋(R) ≥ 1 holds unconditionally, by amplification at ±i/2, since every zero has |Im z| < ½. So under RH, ν₋(R) = 1 exactly.
- HI ⇔ Weil's criterion, so it is a reformulation (F7), as the memo says.
- The ζ_K remark is right. ν₋(R_K) ≤ 1 leaves N_off ∈ {0, 1, ∞}, and N_off = 1 is a single real zero in (½, 1).

**Item 5, the pilot.**
- The normalisation question (Suzuki's a vs Y0/X1/KT4's L) is now settled: same convention, supp g ⊆ [−L, L] (§3).
- **But X1's certified DH witnesses at L = 1.75 show κ_DH(1.75) ≥ 2** (both parity sectors negative; §3). Every float DH onset above 1.75 is a resolution artefact, not an onset.

**Item 6, §11.2(2).**
- **(i) "Windowed parity fails": both examples are wrong.**
  - F_{1,0.1} has κ(1.0) = **2** at M = 320. The 1 is at M = 160.
  - DH's κ(1.85) = 1 is contradicted by the certificates.
  - The resolved float data show 0 → 2 jumps.
- **(ii) Windowed HI gives κ(L) ≤ 2, not ≤ 3** (subadditivity).
- The link to NG (d) ("Y0's B92 explained") is a category slip.

## 1. Theorem NG

**1.1 (a)–(c), re-derived.**
- **Lemma N.** B(Ax, y) = μ̄B(x, y) and B(x, Ay) = νB(x, y), with B conjugate-linear in its first slot.
  - So (μ̄ − ν)B(x, y) = 0.
  - μ(σ) = μ̄(ρ) ⇔ σ = 1 − ρ̄ ✓.
- **NG (a)** follows from Lemma N with x = y and Lemma R ✓.
- **NG (b).**
  - On-line ρ: ρ = 1 − ρ̄, so each is orthogonal to everything else ✓.
  - An off-line pair has zero diagonal and an off-diagonal b. b ≠ 0 *by ND on the span*: global ND would let v_ρ pair only with vectors outside the span.
  - The diag(μ, μ̄)-symmetric forms are exactly [[0, b], [b̄, 0]] (hand check, and sympy reproduced) ✓.
  - The Weil coordinates have the same blocks: the z ↔ z̄ partner of z(ρ) is z(1 − ρ̄) ✓.
- **NG (c)** is (a) applied on the triple intersection ✓.
- **Corollary C.** Saias–Weingartner Thm 4 (p.3, CITED-READ by bb this session): for q-periodic a not in any E_{q,ψ}, there is an η(a) > 0 with N ≍ T in every strip ½ < σ₁ < σ₂ ≤ 1 + η. DH qualifies. So Corollary C's input is exact ✓. The conclusion "cannot reproduce Re s > 1" is already in Davenport–Heilbronn.
- **N-1.** ND as stated ("no v_ρ in rad B") already implies LF, since 0 ∈ rad B. Keep both clauses for readability, but say so.
- **N-2.** In NG (c)'s quantitative form, define (Ω) as σ(A) ⊆ Ω. With LF that gives μ(Z(F)) ⊆ Ω. As written, "(Ω) μ(Z(F)) ⊆ Ω" makes the LF hypothesis idle.
- **N-3.** §0's (b) bullet should carry P₊ and "ND on the eigen-span", as §2.2 does.

**1.2 NG (d).**
- The proof is correct: coercive with ‖B_t − B₀‖ < c/2 ⇒ B_t definite ⇒ P and ND on F_t ⇒ RH(F_t) by (a), a contradiction.
- **Family 1** (backward heat): for t < 0 ≤ Λ, H_t has non-real zeros (Rodgers–Tao) ✓.
- **Family 2** (Blaschke): ξ·Q_{T,η} → ξ locally uniformly; every member is RH-false and in 𝔉 ✓.
- **Family 3 (homotopy H_t = (1−t)ξ* + tΞ, with ξ at t = 1): NOT ESTABLISHED.**
  - Corollary H gives RH-false members on some excursion intervals (t_c, t_r) ⊂ (0, 1).
  - (d) needs them at t_k → 1. Under RH every excursion returns before t = 1. Accumulation at 1 would need excursion times t_r → 1, i.e. negative critical values of Ξ/ξ* that are unbounded below. That is not shown.
  - So the homotopy belongs under (c) ("no LF+ND+P construction on the whole family" ✓), not (d).
  - Edit §0 1(d), §2.4 item 3, and KT-LF.
- **Scope.** (d) is an implication with a strong hypothesis, and no construction on record is shown to meet it.
  - Weil's zero-side form on L²(−a, a) fails it along Blaschke moves. With g = e^{−iγ_T x}/√(2a) on [−a, a], the moved pair changes Q(g) by O(1) uniformly in T (≈ 2.1 at a = 1, η = 0.3).
  - So "any proof of P for ζ must be exact (an identity or SOS), not an open-condition estimate" (§2.4) does not follow. The proved statement is: *no construction that is operator-norm continuous along backward heat or Blaschke moves can be coercive at ζ.*
  - The classical fact behind it, that ξ is a locally uniform limit of RH-false functions, is true and worth keeping.

**1.3 Corollary H: sound, by a CH-free route.**
- Write ρ = Ξ/ξ* and suppose ρ′(x_c) = 0 with ρ(x_c) < 0 and ξ*(x_c) ≠ 0. Then H_{t_c} has a real zero of multiplicity ≥ 2 at x_c, and Hurwitz keeps the local count.
  - At a strict local maximum, the zeros are non-real for t slightly above t_c.
  - At a minimum, for t slightly below.
  - At an inflection (odd order ≥ 3), only one of the zeros near x_c is real, on both sides.
  - **So any negative critical point gives RH-false members.**
- Existence of a negative critical point follows CH-free from O1.2: no collision ⇒ |N_Ξ − N_ξ*| ≤ 1, against Selberg's unbounded S and the crystalline N_ξ* (bb REVIEW_S1_DELTA).
- The memo's wording, "S unbounded, so ρ has a negative local maximum", leans on the ledger n(1) = n(0) + 2(P − M), which S1 states under CH. Replace it with the route above.
- The members are existence-only for ζ, since ζ has no collision to 10⁴ (S1). For DH and EP5 they are Arb-certified (S1 §G.3–G.4).

## 2. Lemma K, Lemma J, Theorem HI

**Lemma K.**
- **(≤)** On ⋂_{z∈S} ker ĝ(z), with S = {off-line z : Im z < 0}, every hyperbolic term vanishes. The on-line part is ≥ 0, and the codimension is ≤ |S| = N_off. Real zeros in (½, 1) are counted once, which settles Y0's N-K1 ✓.
- **(≥)** The amplification is checked step by step:
  - interpolation by independent exponentials;
  - translation multiplies by e^{izτ} and preserves zeros;
  - the normalisation e^{−|Im w|τ};
  - the on-line mass ≤ (Σ e^{−|Im w_j|τ}‖ĥ_j‖_Γ)² → 0;
  - c_{z̄} = −c_z gives −2Σm|c|².
  - So the form is negative definite on an N_off-dimensional space for large τ ✓.
- The infinite case under "finitely many with Re ρ − ½ ≥ ε":
  - take the top-n set, closed under ties;
  - the rest sit at |Im| ≤ ε₁ < ε₀ and decay as e^{−(ε₀−ε₁)τ};
  - Σ|ĥ_j|² is finite on the strip ✓.
- κ_a ↑ κ (nested windows, and every negative subspace lives in a window) ✓.
- Weights m_ρ make κ count **distinct** zeros ✓.

**Lemma J.**
- m = 2: J₂(λ)ᴴB = BJ₂(λ) gives B₁₁ = 0 from entry (1,2) and B₁₂ = B₂₁ from (2,2). With B Hermitian, B₁₂ is real and det = −B₁₂² ✓.
- General m: the sip-matrix inertia (⌈m/2⌉, ⌊m/2⌋) per real Jordan block, and (m, m) per conjugate pair, gives the stated minimal index. That is GLR, FROM MEMORY; cite it at source if it becomes load-bearing.
- In the Δ = H(1+H) normalisation, ρ and 1 − ρ share the eigenvalue −ρ(1−ρ), so each "block" holds both. The formula, summed over all zeros (both signs of γ), is consistent with that ✓.

**Theorem HI.**
- **(i)** follows from Weil (Q ≥ 0), ν₋(−Q_pole) = 1 and subadditivity ✓.
- **(ii)** follows from V₀ = {ĝ(±i/2) = 0}, where R = Q, plus amplification inside V₀ ✓. The parity uses ζ < 0 on (0, 1), via η(s) = (1 − 2^{1−s})ζ(s) ✓.
- **(iii)** ✓, with N_off = ∞ resting on the SKETCH, as labelled.
- **Add:** ν₋(R) ≥ 1 unconditionally. Amplify at ±i/2, which lie above every zero (|Im z| < ½), and take c₋ = c₊. So under RH, ν₋(R) = 1. That is what §4 sees.
- Q_pole = f̂(i/2) + f̂(−i/2) = 2Re(ĝ(i/2)conj ĝ(−i/2)), and the pilot's G₀ = −4[p(t)q(u) + q(t)p(u)] is exactly the z = ±i/2 terms of Suzuki's kernel ✓ (hand check).

## 3. The pilot and the normalisation

**Reproduction.**
- `y4_krein_index.py` (copy): **124 lines, identical** to y4_krein_index.out.
- `y4_onset_refine.py`: the M = 480 DH rows are identical. I did not wait for the M = 960 rows; they are read from Y4's archive.
- ζ: ν₋(G) = 0 and ν₋(R) = 1 at every a in 0.25–6, M = 160 and 320 ✓.
- Blaschke fakes: 2 and 3 once visible ✓.

**Normalisation.**
- Suzuki's G on L²(−a, a) corresponds to the Weil test function g(x) = ∫_x^a φ (x > 0), −∫_{−a}^x φ (x < 0). This is supported in [−a, a], with ĝ(z) = (φ̂(z) − φ̂(0))/(iz).
- So a = the half-support L of g. That is Y0's L, X1's L (X1/memo.md:265, :614) and, through X1's DH gate, KT4's L.
- The comparison with 1.713 is therefore legitimate.

**DH, certified.**
- X1/memo.md:754–757 (W1 gate3, Arb 3072 bits, V_192): at L = 1.75, Q^DH ≤ −7.17·10⁻²¹ (odd sector) and ≤ −2.21·10⁻²³ (even sector).
- g ↦ g(−·) is a Q-isometric involution, because ρ ↦ 1 − ρ maps zeros to zeros with multiplicity. So the even and odd sectors are Q-orthogonal, and **κ_DH(1.75) ≥ 2, certified.**
- Hence every float reading of DH with κ < 2 at a ≥ 1.75 is resolution-limited:
  - κ(1.85) = 1 at M = 960;
  - κ(1.90) = 0 at M = 480.
- **Use "DH: κ(1.75) ≥ 2 (certified)" as the calibrator**, not "≥ 2 from a ≈ 2".

**N-4.** The "visibility depends on height and η" reading (§4 reading 3; §6 Y4 × Y2) is built from resolution-limited onsets. All it supports is "an onset upper bound at that M".

## 4. §11

- **11.1** ✓. One addition: the onset statement is now one-sided at 1.75 from the certificates (§3).
- **11.2(1)** ✓. Completing to Π_κ needs κ(L) < ∞. At fixed L under ¬RH that is not known; it is Y0's open (iv). Say "when κ(L) < ∞".
- **11.2(2) has two errors.**
  - **(i) The parity-failure evidence is wrong.**
    - "F_{1,0.1} at M = 320 has κ(1.0) = 1": Y4's own output gives **κ(1.0) = 2 at M = 320** (and already 2 at a = 0.75). The 1 is the M = 160 row.
    - "DH at M = 960 has κ(1.85) = 1": contradicted by κ(1.75) ≥ 2, certified.
    - Resolved float data show onsets as 0 → 2 jumps (F₁, η = 0.1 at M = 320; DH at M = 480).
    - Windowed parity *may* fail, since the even and odd sector onsets need not coincide. But that is open. It would take a certified odd-sector negativity at an L where the even sector is proved non-negative on all of C_c^∞(−L, L), not just on a class.
  - **(ii) "Windowed HI gives only ν₋(R_L) ≤ 1 ⇒ κ(L) ≤ 3" should read ≤ 2.** Q = Q_pole + R and subadditivity give κ ≤ 1 + 1. The 3 comes from the cruder codimension-2 count.
  - The conclusion "only a global bound forces κ ≡ 0" stands, since sup_L ν₋(R_L) = ν₋(R).
  - **"By NG (d) the bound cannot be an open-condition induction from L to L + δ"** is a category slip. NG (d) concerns families F_t → ξ, not window growth. The zero margin in L is CCM's μ_λ ↓ 0 under RH (Cor 3.8, as §2.4 cites). Cite that instead.
- **11.2(3)** ✓. The compressed q × q Arb LDLᵀ for a lower bound κ ≥ q is right and cheap (my REVIEW_Y0 item 3 said the same).
  - The DH calibrator at L = 2.0 is fine, but W1/gate3 already certifies κ(1.75) ≥ 2.
  - The Blaschke control needs its own Arb run before it counts as a calibrator.

## 5. Other checks

- **Lemma DS** (definite-type stability) ✓: the Riesz projection is continuous, definiteness is open in finite dimensions, and a non-real eigenvector would be neutral by Lemma N. This is Krein's classical theory.
- **Chain lemma** ✓.
- **Ψ_F.** Its pole part 4(e^{t/2} + e^{−t/2} − 2) is the ±i/2 terms of Σ(1 − e^{izt})/z² ✓.
  - DH: κ = (√(10−2√5) − 2)/(√5 − 1); the b(n) recursion is right.
  - The Laplace checks are as stated. They are float, not re-run.
- **The §3 table** was spot-checked against REVIEW_S4, S2 and S1 (DELTA) and REVIEW_P2. It is not re-derived. No row contradicts a bb verdict.
- **Process.** Y0/matrix_v2.md is now **da0c2481**. My REVIEW_Y0 reviewed 0b6d5a01, so Y0 changed after review. Flag it for a delta if the change touches §3 Q1 or §4.

## 6. KT-LF (numbering is the user's call): SOUND as a review guard after four edits

1. State the NG (d) clause conditionally: "if 𝒦 is operator-norm continuous along backward heat or Blaschke moves, it cannot be coercive at ζ". Do not say "positivity must be exact".
2. Drop the Pólya homotopy from the (d) clause, since accumulation at t = 1 is unproved. Keep it as an NG (c) domain fake.
3. Calibrators:
   - DH: **κ(1.75) ≥ 2, CERTIFIED** (W1 gate3 via X1:754–757).
   - Blaschke F_{1,0.3}: 2/3, **COMPUTED**; Arb pending.
   - Homotopy members: certified for DH and EP5 (S1 §G.3–G.4), existence-only for ζ.
4. Escape clause: "a proof of HI" is a reformulation of Weil's criterion. Keep it as a pointer, not as a weaker target.

## bb's files (scratch directory y4/)

| file | md5 |
|---|---|
| copies of Y4/scripts (unchanged) | as in Y4 §10 |
| bb_krein.out (= y4_krein_index.out) | 64af6fd11fd36cb74e7372b534fdda0a |
| bb_refine.out (M = 480 rows = Y4's) | partial; the M = 960 part was not awaited |
| y4_finite_lemmas output (= Y4's) | 6511d78fff46532ae5f2b9d187c1975a |

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
