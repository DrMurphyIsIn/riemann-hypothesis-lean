# REVIEW_SQ1_TOWER: bb's review of track tower (SQ-1; gated under KT-SQ1 v2.1)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- sq1/tower/MEMO.md **1448b452** (§0–§8, read to EOF; v1 at 1058d16e plus Addendum 1).
- PREREG.md **d01cb2b8** (11:28, before the memo).
- PREREG_AMEND.md **927d50d4** (11:41:45; it discloses that the determinant had already run).
- scripts/tower_lemmaH2.py 2f1fa166 and out/tower_lemmaH2.txt **7b5497e6** (read in full).

## Verdict: NO under KT-SQ1 v2.1, CONFIRMED. Lemma H and Lemma H′ are correct for the prime-comb target. The closure is theorem-grade there; for the smeared/archimedean target it still needs one certificate (R1). The NO is safe regardless (item 6, gate default)

### Lemma H ✓ (bb, by hand)

- **(H1).** Self-adjointness gives G(m,n) = ⟨x̂, T̂_mT̂_n x̂⟩. The identity T̂_mT̂_n = Σ_{d|(m,n)} d·T̂_{mn/d²} then holds for T̂_m
  defined by the Hecke recursion from commuting T̂_p, as an algebraic consequence. With unitary scaling the coefficients are
  d·(mn/d²)^{1/2}/√(mn) = 1. So G̃(2,4) = G̃(1,8) + G̃(1,2) (N odd ✓).
- **(H2).** T(2,4) = T(1,2) = log2/√2 and T(1,8) = log2/√8, so the Hecke combination of the target is −T(1,8) ≠ 0 for every
  scalar c. The error floor is log2/(3√8) = 0.0816882 ✓.

### Lemma H′ ✓ for the comb target (bb, by hand)

- **Logic.** Φ is a finite linear map that kills every Hecke Gram (the coef formula d·s_m s_n/(s₁ s_{mn/d²}) is right for any
  scaling). Pointwise convergence c_N G̃_N − P_N → F would give Φ[F] ∈ span{Φ[A], Φ[B], Φ[D]}, a finite-dimensional span, hence
  closed. A, B, D are exactly Sym² of the pole characters m^{∓1/2}. These stay EXACT under Gaussian smearing too, since
  ĝ_m(±i/2) = m^{∓1/2}ĝ(±i/2).
- **The certificate.** By hand, on (2,3), (2,4), (2,6), (2,8) with s_m = m^{−1/2}:
  - Φ[T] = (0, −log2/√8, 0, −log2/4);
  - Φ[A] = (0, −1/√2, −1/√3, −½);
  - Φ[B] = (−0.8165, −3.182, −3.753, −4.25);
  - Φ[D] = (0, −√2, −√3, −2).
  
  Expanding along the (2,3) row gives det = (−0.8165)·(−0.14151) = **0.11554**, matching the Arb value 0.1155245301 ✓. The
  error-floor step (distance δ, κ, floor δ/2κ) is sound.

### R1 (required for the theorem-grade claim): the certificate covers F = T, the prime comb, ONLY

- **(L*)'s target.** It is −R(e_m, e_n) = "T(m,n) + (archimedean kernel at log(n/m))". §8.1 says the archimedean kernel is
  "absorbed into the target without changing the argument". The FORM of the argument is unchanged, but the determinant is linear
  in the first column: det[Φ[T + K], …] = det_T + det_K. So the certificate must be recomputed for the actual target.
  - The off-diagonal archimedean density is ∝ e^{−x/2}/(1 − e^{−2x}) at x = log(n/m). Its leading term e^{−x/2} = (n/m)^{−1/2}
    resembles the pole form B, so cancellation is not a priori excluded.
- **Two honest options.**
  - (a) State (L*) for the **normalised unsmeared limit**, −R_s/(s√π) as s → 0. There the archimedean density's contribution
    vanishes (it scales like s against the comb's O(1) peaks), so T IS the target and Lemma H′ applies exactly.
  - (b) For the window Gram at FIXED smearing (the harness R_K), certify det[Φ[F_s], Φ[A], Φ[B], Φ[D]] ≠ 0 with F_s = the
    harness entries. Lemma H likewise needs F_s(1,8) ≠ 0. F_s is dilation-invariant (Remark (iii)) and the pole forms are
    unchanged under smearing, so this is one more Arb run, on pairs whose first-row partners lie in the harness labels (e.g.
    (2,3), (2,4), (2,6), (3,4); all partners ≤ 12).
- **Recommendation.** Do (b). A tower matching R on SMOOTH windows means matching the smeared form.

### The lead's three questions

1. **General odd N (Shimura 3.32 / Menares Cor 3.8).**
   - bb did not read Menares or Shimura. Lemma H/H′ need only the self-adjointness of T̂_l (Thm 4.5(3)) and the commutativity
     of the T̂_p, so that T̂_m is a polynomial and the Hecke identity holds.
   - For **N squarefree**, commutativity is Menares Thm 4.5(4) (CITED-READ by the track): the lemmas are PROVED there.
   - For non-squarefree odd N, the lift is CITED (Shimura via Menares Cor 3.8) and not checked by bb.
   - Scope the statement: "PROVED for N squarefree (e.g. towers along primes); general odd N CITED-pending". A tower along
     prime levels is already closed.
2. **"Any weights" vs non-uniform label weights w_m.**
   - Lemma H's "any weighting" correctly covers **spectral** weights h_f (any class x̂) and a global c_N. It does NOT cover
     per-label weights.
   - bb checked: on {1,2,4,8}, free label weights leave ONE equation in weight ratios, (w₂w₄/w₁w₈)·T(1,8) + 2(w₄/w₁)·T(1,2) =
     T(1,2), which is solvable. So the 3-entry contradiction disappears.
   - On the longer 2-power chain {1, 2, …, 2⁸}, bb's own numerical elimination found NO finite weight solution from 28
     starting points. One apparent exact solution, (W₁, W₂) = (½, ⅓), is degenerate: it forces w₃₂ = ∞. This is evidence, not a
     proof.
   - The memo's §8.2 sentence is the right resolution: free label weights are a fit to R, excluded by K1. Write it that way
     ("closed by Lemma H′ for the canonical scalings m^{−1/2}, σ(m)^{−1/2}, plus K1 for any other label scaling"), and drop
     "every weighting" in §0 in favour of "every spectral weighting and global normalisation".
3. **"No normalisation moves zero information into the compact part" (§0, §1.4).**
   - As a THEOREM this is exactly Lemma H′ within K1's admissible normalisations: c_N > 0, P_N ∈ Sym²(ℍ), the canonical label
     scalings, and any spectral weights.
   - §1.4's reasons (a)–(c) (the Plancherel limit, GZ weights as a Hecke Gram, Eisenstein rank ≤ 2) are supporting
     observations. "Zero information" is not a defined notion.
   - Replace the sentence by the precise statement, and label (a)–(c) as OBSERVATION.

### Gate under v2.1

- **Item 4.**
  - The construction is forced by geometry (finite part from ideal data, archimedean from μ_can, sign from Hodge index, finite
    rank) ✓.
  - Its relation to R is a THEOREM and is negative: Lemma H′ for the comb target, plus R1 for smooth windows.
- **Item 6 (K3)** is pre-registered in PREREG_AMEND §A before the run ✓. The Gram consumes no Euler product, so it is world-blind
  and fails (i)/(iii) by F6. P4 confirms it discriminates nothing (0.81/1.44/0.81).
- **Verdict NO stands** on item 6 and the gate default, independently of R1.
- **The other rows.** CM-discriminant configurations are OPEN with no mechanism (Lemma H′ silent) ✓; Fermat and cyclotomic covers
  have no pairing content ✓.
- **The proposed CORE text (§5).** It should add "(for the prime-comb target; smoothed windows pending R1)" and "(N squarefree;
  general odd N CITED)" until R1 lands. Proposals go through the lead and the user.

## Required edits

- R1: the smeared-target certificate, or restrict (L*) to the normalised s → 0 target.
- §0: "every weighting" → "every spectral weighting and global normalisation; label scalings beyond m^{−1/2}, σ(m)^{−1/2} are
  K1-excluded".
- §0, §1.4: the "zero information" sentence → the precise Lemma H′ statement; (a)–(c) labelled OBSERVATION.
- Lemma H/H′ scope: N squarefree PROVED; general odd N CITED-pending.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): MEMO a88c7eb9 (diffed against MEMO_pre_bb1_1448b452.md); R1 and Q1–Q3 ✓

- **R1 ✓ (option (b), §9; scripts/tower_lemmaH3.py e8489baf, out/tower_lemmaH3.txt fc4d79c3).**
  - **The target.** F_s = −R_s/(s√π) is the smeared harness target (s = 0.04, labels ≤ 12). The pole term is omitted
    legitimately: in the harness it is 2πs²e^{s²/4}(√(n/m) + √(m/n)), exactly ∝ B. The figure F_s(1,2) = 0.624501
    reproduces the harness.
  - **bb's hand check, s_m = m^{−1/2}.** On (2,3), (2,4), (2,5), (2,6), columns A and D vanish on the coprime pairs (2,3)
    and (2,5), so the determinant factorises:
    - det = det[[Φ_F(2,3), Φ_B(2,3)], [Φ_F(2,5), Φ_B(2,5)]] · det[[Φ_A(2,4), Φ_D(2,4)], [Φ_A(2,6), Φ_D(2,6)]];
    - that is (0.130481·(−1.26491) − (−0.81650)(−0.174151)) · ((−0.70711)(−1.73205) − (−1.41421)(−0.57735));
    - = (−0.307241)·(0.408248) = **−0.12543**, matching the Arb value.
    - κ = 3 is right (on (2,4) and (2,6), 1 + Σ|coef| = 3).
  - **bb's hand check, s_m = σ(m)^{−1/2}.** Φ(2,4) = f(2) − (√15/√21)f(8) − (2/√7)f(2) = −0.1715 ✓.
  - **Lemma H's witness** F_s(1,8) = 0.383287 ≠ 0 ✓.
  - **The bounds in tower_lemmaH3.py, read and checked.**
    - [0, 1e-7]: the integrand is ≤ 2s√π e^{3A0/2} + A0√π/(4s), using |F''| ≤ √π/(2s) and e^{2t} − 1 ≥ 2t ✓.
    - [1e-7, 4]: acb.integral. Poles at iπk give non-finite values on balls, so the enclosure stays rigorous ✓.
    - [4, ∞): the 2F(0) part is exact, −F(0)·log(1 − e^{−2T}) ✓. The Gaussian part is ≤ e^{−361}.
    - Prime tail: valid because L0 = log 61 > log 12 + 1; the integral comparison holds since the summand decreases ✓.
    - The output balls exclude 0: det −0.12543 ± 4.3e-6 and −0.04189 ± 6.2e-6.
  - (L*) is now refuted pointwise for the smeared window Gram too, with floors ≥ 0.034 / 0.039 (CERTIFIED). **The closure
    is theorem-grade for both targets.**
- **Q1–Q3 ✓, applied as worded.**
  - Scope: N squarefree PROVED; non-squarefree odd N CITED-pending.
  - "Every spectral weighting and global normalisation", with other label scalings K1-excluded (bb's chain search is not
    used).
  - "Zero information" replaced by the Lemma H′ statement; §1.4 (a)–(c) are OBSERVATION.
  - The proposed CORE text carries the qualifiers.
- **Verdict:** NO under KT-SQ1 v2.1, CONFIRMED. The modular tower with Hecke-generated configurations is CLOSED by Lemma H′
  for the prime-comb and smeared targets alike.
