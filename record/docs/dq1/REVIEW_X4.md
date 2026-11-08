# REVIEW_X4: bb's review of combination-wave agent X4 (M5 spectral large values, M6 pole scalar)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, and nothing
was built. No team file other than this one was written.

**Object.** dq1/X4/memo.md, md5 38660101d3a09b28e56e59311a74cec7 (733 lines, read to EOF). This is the lead's
review request 4, items 1–9.

**Inputs confirmed locally (md5):**
- COMBINATION_WAVE.md 1d8aeb859a1e34130f5633bbe2fdd631;
- X0/matrix.md 114581a5f0b54035a53c2d6bdc4bbe4b (M6 at :391–414 read);
- ww1/W1/crossings.md dbdd71d9334a29ff4bda75734a715a4c (:40–56, :98–112, :203–212 read);
- hodge1/B/structure.md (:196–235 and :413–424 read);
- hodge1/gates/gate0.md (:116–122 read);
- hodge1/B/out/zeros_1500.json (data, read-only).

**Sources read at source this session (alphaXiv):**
- **Kaneko 2110.08974.** Pp. 1–8 and 36–38: (1.1); Cors. 1.3–1.6; p. 6 "can never be bounded optimally via the spectral large
  sieve"; p. 37 "Upon estimating the spectral sum by absolute values…"; p. 38, the Cauchy–Schwarz, Petrow–Young and
  large-sieve steps.
- **DFP 2610.01035.** Pp. 1–5, 7, 9–19: Prop. 8.1 and Cor. 8.2 with its proof on pp. 14–15; Thm 9.1's proof, (25)–(30), pp. 15–18.
- **Suvitie 1110.3950.** Pp. 1–11: Thm 1.1; Remark 1.3 on p. 3; Lemmas 2.1 and 2.3.
- **Bourgain 1408.5794.** Thm 5 on p. 2: |ζ(½ + it)| ≪ |t|^{13/84+ε}.
- **Li–Radziwiłł 1208.2684.** Thm 4 on p. 3, used for my fix R3.

**My own check script**, archived next to this file: bb_x4_m6check.py 07dc83a1528b7ee8f344542066998a7e →
bb_x4_m6check.out 0820b9df0ffaaa9fa20daa92cd6bcbfb.
- /usr/bin/python3 with numpy and scipy, BLAS pinned to 1 thread, 2 s.
- Independent code. I did not run X4's scripts.

---

## 0. Verdict

| # | Item (lead's numbering) | Verdict |
|---|---|---|
| 1 | Lemma S1, the window floor, plus inputs (DFP Prop 8.1 p. 14; Kaneko pp. 37–38) | **PASS.** The logic is sound and the inputs match the source |
| 2 | Lemma S2: a + b < 41/24, saving K^{7/24}, T1/T2 | **PASS.** Re-derived; T1/T2 closed forms reproduced |
| 3 | e₄ is the spectral term; deleting it leaves 229/272 vs 12/17 (T3/T7) | **PASS.** Traced at source; all values re-derived. Note N1 (cite 27/232) |
| 4 | K = N | **PASS.** An identity |
| 5 | Proof of P4's B-5 via Motohashi's identity | **PASS** |
| 6 | AMP ⇒ μ(½) ≤ (1 + 8v)/12 = 9/68 < 13/84, margin 8/357 (T9) | **PASS** as exact algebra given the hypothetical family 𝓕. Bourgain read at source. Notes N4 |
| 7 | Coprime core via Motohashi's binary additive divisor problem (T8; Suvitie p. 3) | **PASS** on the algebra and the citation. The identification is HEURISTIC and should be labelled so (N3) |
| 8 | Lemma W-B, and the (S) split at L = 0.45 (1 : 481, graft part negative) | **PASS with two required fixes** (R2, R3). Split reproduced independently to every quoted digit |
| 9 | Correction to X0: "G passes (S) identically for L < log 3/2" | **FAIL as stated** (R1). The direction is right; "equals ζ's form" and "identically" are wrong because G changes the conductor |

**No RH-facing claim. Nothing left the team.** One wording issue (R2) is RH-adjacent: as written, the §0 summary asserts
"F has no off-line zeros", which for F = ζ·R would be RH itself.

### Required fixes

- **R1 (item 9).** Rewrite the G calibrator paragraph (§2.4 "The G calibrator", §0 item 7, §3 row M6.W, §7 O-M6.3). See §9 below.
- **R2 (item 8).** In §0 item 5 ("no off-line zeros"), the §2.3 Consequence ("the class {Λ ≥ 0, ζ's FE, no off-line zeros}")
  and §7 O-M6.2, write **"no off-line zeros beyond ζ's"**.
  - F_K has an off-line zero iff ζ does. The unqualified wording is RH-equivalent.
  - Lemma W-B(c) itself is stated correctly. The point of the lemma (that pole budgets are invisible at finite L) does not need RH.
- **R3 (item 8).** Lemma W-B(d), "infinitely many poles", has a gap.
  - The poles of R_K sit at s_k = ½ + 2πik/(K log 2). F_K = ζ·R_K keeps a pole at s_k unless ζ vanishes there to order ≥ 2.
  - So (d) needs ζ(s_k) ≠ 0 for infinitely many k.
  - Fix: cite **Li–Radziwiłł 1208.2684 Thm 4** (p. 3, CITED-READ by me). For any α > 0 and real β, ζ(½ + i(αℓ + β)) ≠ 0
    for at least (1/3 + o(1)) of ℓ ∈ [T, 2T]. Take α = 2π/(K log 2), β = 0.
  - Putnam's 1954 non-periodicity theorem would also do, but I have it only FROM MEMORY.

### Recommended (non-blocking)

- **N1.** Replace "α ≈ 0.11643 (P4)" with the exact floor **27/232 = 0.116379…** in §0 item 2, §1.3 and the §3 row M5.3. The
  27/232 comes from e₃ = e₄ = 1 − 4a at τ = 16a/3, as in REVIEW_P4. 0.11643 was a grid value.
- **N2.** §0 item 2 says "For k = 3…12 it is worse (T7)". T7 certifies k = 3 only; k = 4…12 are script assertions. §1.3 already
  says so; make §0 match.
- **N3.** §1.7(c):
  - Label as HEURISTIC the reading of the coprime-core Gram sum as an oscillatory binary additive divisor sum, and the spectral
    reach κ ≲ T^{29/34}.
  - On the smooth-weight counterfactual: Ivić–Motohashi is proved only for F ≤ N^{1/2−ε}. Meurman's extension to F ≤ N is
    "seems possible" (Suvitie p. 3).
  - The proved square-root-on-average statement that does reach F ≪ N^{1−ε} is Suvitie's own Thm 1.1, with an extra n-average:
    S ≪ N^{2+ε} + N^{1+ε}LF, p. 3. Cite that.
  - This does not change the conclusion, since the counterfactual is not what happens.
- **N4.** §1.7(b):
  - (A) says "iff". The direction actually used is **necessity**: a bound strong enough for M5 must exclude the evenly spread set,
    and that forces λ(1 − c) > 1/2 − 4v. Clustered sets (few windows, many points) are not analysed. Say "only if".
  - "FAILS" should be read as a hardness reduction with an exact price: J-uniform AMP ⇒ μ ≤ 9/68, or μ ≤ 47/408 if c ≥ 0. It is
    not an impossibility. I suggest the label "BARRIER (= subconvexity 13/84 → 9/68)".
- **N5.** Every `prove` goal uses v = c·r/(1+r) with r ≥ 0. That covers the half-open [0, c). The endpoint equalities (7/24 at
  5/68, 37/272, 8/357) rest on the script asserts, which is fine; say so once in §8.
- **N6.** e₃ is DFP Thm 5.1's **third term**, N^{k+1/2}W^{(k+1)/2}Υ^{1/4}/Z^{2k+1}. That term exists at η = 0, and it carries
  Υ^{1/4}. "The Υ-perturbation term" is loose; P4 owns this term.
- **N7.** §2.4 Level 2: "R_K … visible only at L ≥ 4K log 2" is imprecise.
  - F_K's form differs from ζ's from L = (K log 2)/2 on, where the first extra weight at 2^K enters.
  - 4K log 2 is the Hankel *determination* threshold, which is a sufficiency bound.
  - Counting distinct inverse roots, the recurrence has order 3K. Under the memo's convention d = deg P + deg Q, 4K is an upper
    bound.
- **N8.** §2.1 should say explicitly why the zero-side construction cannot count as evidence for (S).
  - The form is built from on-line zeros plus a smooth density, so its Gram matrix is PSD by construction and m ≥ 0 is
    built in (an RH-type assumption on the tail).
  - What it can do is reproduce R4's number and give the split. "Not certified" (§6) is true, but it is not the whole point.

---

## 1. Lemma S1, the window floor (PASS)

- **Sources match.**
  - DFP Prop. 8.1 (p. 14) is Iwaniec Thm 4: for disjoint I_j ⊂ [T, 2T] of length L with √T ≤ L ≤ T, Σ_j ∫|ζ|⁴ ≺ JL + T√(J/L).
  - Kaneko Cor. 1.3 assumes T^{1/2} ≪ H ≪ T/log T. Cor. 1.5 assumes (qT)^{1/2+ε} ≪ T₀ ≪ (qT)^{2/3} and gives
    (RT₀ + qT√(R/T₀))(qT)^ε.
  - Kaneko §4.2 (p. 37) "follow[s] [Ivić–Motohashi] verbatim".
  - At q = 1, X4's §1.1 transcription of the chain is accurate, including S_K ≪ R^{1/2}K^{1+ε}T₀^{−1/2} and the truncation
    κ ≲ (T/T₀)√log T (p. 38).
- **Logic.** For a spread set with spacing T/R = T^ηV⁴ and windows T₀ ≥ T^ηV⁴, every window that meets W has m_j ≍ T₀R/T. The
  left side Σ m_jV⁴ ≍ JT₀T^{−η} then sits below any main term C·JT₀. So no inequality whose main term is ≥ JT₀ can exclude the
  set.
  - Cosmetic: the hypothesis "T₀ ≥ C T^ηV⁴" mixes the constant C from the inequality into the spacing condition. Only
    T₀ ≳ T/R is used.
- **Consequence.** v ≥ 1/8 is needed whenever T₀ ≥ T^{1/2}, and at v = 5/68 the window needs V⁴ = T^{5/17} ✓.

## 2. Lemma S2 and S3 (PASS)

- **Kaneko's bound in X4's form.** With K = T/T₀: T₀T^{−1/2}K^{3/2}R^{1/2} = T√(R/T₀). The split is K^{1/2} from the spectral
  fourth moment, then K·R^{1/2} from the large-sieve diagonal Σ_{κ∼K}αH²·R ≍ K²R.
- **The threshold.** Exclusion at T₀ = V⁴ and R = K = T^{1−4v} needs −1/2 + (a + b − 1)(1 − 4v) < 0. This gives:

  | v | needed a + b | deficit |
  |---|---|---|
  | 5/68 | 41/24 | 7/24 |
  | 1/13 | 31/18 | 5/18 |
  | 1/8 | 2 | 0 |

  All ✓.
- **T1 re-derived.** With v = (5/68)r/(1+r), 1 − 4v = (17 + 12r)/(17(1 + r)), so d − 7/24 = 85/(24(17 + 12r)) ✓.
- **T2 re-derived.** With v = r/(8(1+r)), d = 1/(2 + r) ✓.
- **S3's diagonal identity.** At K = T/T₀, K²R/T = KR/T₀ ✓. The large sieve is at its diagonal at the dominant scale.

## 3. e₄ is the spectral term; deletion (PASS)

**The trace, at source.**
1. (30)'s fourth exponent (16k − 6 − (80k − 36)σ − 4(k − 1)τ)/(8k + 1) arises from the factor (1 + T/(F^{3/2}V⁶√R₁))^{1/4k}
   (p. 17).
2. That factor is (29)'s third term, T√R₁/(F^{3/2}V⁶).
3. That term is Cor. 8.2's T√R/V^{3/2}, with V → FV⁴ from (25).
4. Cor. 8.2's proof gets it from Prop. 8.1 at step (24) (p. 15). ✓

e₂ is the same E₂ factor's "1" (the 1-spacing diagonal) ✓.

**Values re-derived.**

| quantity | value | status |
|---|---|---|
| (3/4)e₂ + (1/4)e₃ | 11/8 − 29s/4, free of τ | ✓ |
| that combination at 5/68 | 229/272 | ✓ |
| e₁ at τ = ½ + s | 3/2 − 9s = 228/272 < 229/272, so the min-max is exactly 229/272 | ✓ |
| gap to 12/17 | 37/272; T3 = (65 − 884s)/272 → 65/(272(1+r)) | ✓ |
| k = 3, τ-free combination | (15/19)e₂ + (4/19)e₃ = 29/19 − 160s/19; minus (1 − 4s) gives (170 + 65r)/(323(1+r)) = T7 | ✓ |
| min-max at k = 3 | 0.90712 | ✓ |
| with e₄, k = 2 | e₃ = e₄ at τ = 0.5900, value 0.85426 (agrees with P4) | ✓ |
| e₄-free floor | 3/8 − 13s/4 = 0 at s = 3/26 | ✓ |

**One addition for the record.** At DFP's τ = ½ + σ, the condition DFP need to apply Thm 5.1 (p. 17,
|η_j|N²/W ≺ T^{2−12σ−τ} = o(1)) reads 3/2 − 13σ < 0. That is exactly σ > 3/26, and it equals 4 × (3/8 − 13σ/4). So the
e₄-free extension's validity range coincides with its winning range. X4's "(27) holds on [3/26, 7/60]" is right on the open end.

## 4. K = N (PASS)

At T₀ = V⁴, K = T/V⁴ = N, which is DFP's Atkinson length with G = V² (p. 4); at the target this is T^{12/17}. The ordering of
the floors, 1/8 > 3/26 > 1/10 > 5/68, is ✓. The 1/10 floor is N ≤ T^{3/5} ⟺ v ≥ 1/10.

## 5. B-5 (PASS)

- Motohashi's formula is an identity for each smooth weight (Kaneko (1.1); Suvitie Lemma 2.3, p. 7). With a smooth partition of
  unity over the tiling, the full expansion sums to ∫_T^{2T}|ζ|⁴.
- Any bound is therefore ≥ that true value, which is ≫ T log²T (Cauchy–Schwarz plus the mean square).
- A spread set contributes only RV⁴ = T^{1−η}. Correct. The content is "an upper bound cannot be below the truth", applied to
  windows that every point meets. This is Lemma S1 with the main term replaced by the true value, as X4 says.

## 6. AMP (PASS, exact given 𝓕; notes N4)

- **(B) re-derived.** V⁴L ≲ T₀ + T·T₀^{−1/2}L^c. Optimising at T₀ = T^{2/3}L^{2c/3}, which lies inside 𝓕's range
  [T^{1/2}, T] when cλ ≤ ½, gives μ ≤ (2 + 2λc − 3λ)/12 ✓.
- **(A) at J = T/T₀ (spread set).** Exclusion needs T/√(JT₀) < V⁴L^{1−c}, i.e. λ(1 − c) > 1/2 − 4v ✓.
- **The identity.** On λ(1 − c) = 1/2 − 4v + s: (1 + 8v)/12 − μ_B = (λ + 2s)/12 ✓.
  - Lean: `linear_combination h / 6` closes `amp_cap_identity` in one line. X4's rw/ring script also looks right.
    Neither was built.
- **Values.** 9/68 at v = 5/68 ✓. 47/408 = 1/24 + v when c ≥ 0 ✓. 13/84 − 9/68 = 8/357 ✓.
- **T9 re-derived.** 5/102 − 2v/3 → 5/(102(1+r)) ✓.
- **H3.** The cap is 1/6 at v = 1/8, and the cap beats the record iff v < 3/28 ✓.
- **Bourgain.** 13/84 read at source (1408.5794 Thm 5, p. 2) ✓.

## 7. Coprime core / binary additive divisor (PASS on algebra; N3)

- **Phases.** The DFP p. 13 coefficients a_n carry the phase √(2nt₀/π). Over a shift h this gives a phase difference
  ≈ h√(T/N): T^{5/34} at h = 1 and √(TN) = T^{29/34} at h ≈ N ✓. The excess over T^{1/2} is T^{6/17} ✓.
- **Needed saving.** 1/2 − θ/2 − 2v is minimised at θ = 4v: 7/34 = (7/24)(12/17) ✓. At θ = 2v it is 19/68 ✓.
- **T8 re-derived.** θ = 4v·q/(1+q) and v = (5/68)r/(1+r) give (10 + 10q + 5r)/(34(1+q)(1+r)) ✓.
- **Suvitie p. 3** matches X4's report exactly, including Meurman's "seems possible".

## 8. Lemma W-B and the (S) split (PASS with R2, R3)

**W-B by hand.** Put u = 2^{K/2}T^K, so that R_K = (1 − e^{iθ}u)(1 − e^{−iθ}u)/(1 − u)².
- s ↦ 1 − s sends u ↦ 1/u, and R_K(1/u) = R_K(u) exactly. So the FE holds with no conductor change and root number +1 ✓ (b).
- log R_K = Σ_j (u^j/j)(2 − 2cos jθ). The extra Λ-weights at 2^{jK} are K log 2·2^{jK/2}(2 − 2cos jθ) ≥ 0 ✓ (a).
- Zeros at |u| = 1, so Re s = ½ ✓ (c).
- Within supp h ⊂ (−K log 2, K log 2), the Poisson m = 0 terms cancel (+1 + 1 − 2 per row family). The R_K zero sum equals
  the R_K pole sum ✓ (e).
- (d) needs R3.
- Note: the weights grow like √n. That is allowed by the lemma's class, and X4 does not claim otherwise.

**Independent recomputation at L = 0.45, N = 20** (my code; same zeros file; numerical tail to 4·10⁵ plus the analytic far
tail):

| quantity | X4 | bb | record |
|---|---|---|---|
| m(w₂) | 2.6341e−5 | 2.63413e−5 | 2.6316e−5 (N = 24) |
| A(g*) | +1.26659e−2 | +1.26659e−2 | — |
| P(g*) | −1.26395e−2 | −1.26395e−2 | — |
| \|A\|/m | 481 | 480.8 | — |
| m(0) | −1.5487e−2 | −1.54873e−2 | −7.7e−3 ≈ m(0)/2 |
| c_hi − w₂ | 1.005e−3 | 1.0054e−3 | 1.0e−3 (gate:119–121) |
| γ₁..γ₅ share | 39 % | 39.3 % | 39 % (R4) |

- Extra check: λ_min of the prime-free form on b^⊥ is 3.25e−2 > 0. So (H) holds in the class, and m(0) is a true class minimum,
  not just a stationary value.
- **Q₂ indefinite.** g ≡ 1 gives h(ℓ) = 0.2069. g = cos(πu/ℓ) gives −0.0145 ✓.
- **inf P = −∞ on the slice.** A cleaner reason than "the same reason": on I = [ℓ − L, L], Q₂(g) = 2⟨g, Jg⟩ with J: y ↦ ℓ − y.
  J-even functions give positive values and J-odd ones negative, both in infinite-dimensional families. So Q₂ stays indefinite
  on every finite-codimension hyperplane ✓.
- **Temple.** Slack 53 % and the 250× ratio ✓.

## 9. The G calibrator correction (FAIL as stated; R1)

- **The problem.** X4 claims "G … window form **equals ζ's** for every L < (log 3)/2, so it passes (S) identically", citing
  W-B(e)'s argument. W-B(e)'s argument needs a **balanced** graft, one with no conductor change. G is unbalanced:
  - Z_fake = P/((1 − T)(1 − 3T)) has 4 zero rows and 2 pole rows;
  - Λ_G carries 3^s, i.e. q_F = 9 (dictionary.md:459; crossings.md:104).
- **Poisson in the window** (lags < log 3 only):
  - the zero rows give 4 log 3·h(0);
  - the pole rows give 2 log 3·h(0);
  - h(0) = ‖g‖².
- **Hence, in W-B(e)'s own convention** (graft rows on the divisor side, ζ's pole term kept), G's form = ζ's form +
  2 log 3·‖g‖² ≠ ζ's.
- **In the record's Gdiv reading** (all poles on the divisor side; crossings.md:206): Gdiv = ζ's pole-free form +
  2 log 3‖g‖² − (the 3-adic surplus).
  - The 0.5531 crossing belongs to this reading, where the conductor cushion against ζ's missing pole term is used up.
  - The record calls it "the pole budget 2 log 3 ‖g‖² is spent" (crossings.md:48). So in Gdiv the pole rows *are* felt inside
    the window, at lag 0, through that budget.
- **What survives** (and should replace X4's text):
  - X0 M6 (E)'s "G must fail (S) by its pole row" is wrong inside the HODGE-1 window ((log 2)/2, (log 3)/2).
  - In W-B(e)'s convention, G passes (S) **wherever ζ does, strictly** (PROVED, given ζ's (S)), because G's form exceeds ζ's
    by 2 log 3‖g‖² > 0.
  - In the Gdiv convention it is class-positive to 0.551 (COMPUTED, class-restricted; the record says this column is not a
    lower bound on L*), and CERTIFIED negative at 0.553125.
  - So "detected as soon as visible" holds only for Gdiv, and only up to the 0.0038 cushion.
  - W-B(e) applies verbatim only to balanced grafts; say so beside Lemma W-B.

---

## 10. Not checked

- DFP's lemmas and Thm 5.1, which X4 also did not check.
- Kaneko's and Ivić–Motohashi's analysis beyond the quoted steps.
- BBLR, BHKM and Watt: X4's citations of them were not re-read by me.
- §1.5 W2's level-2 HEURISTIC branches.
- X4's own scripts were not run. My M6 numbers come from my own code.
- The Telperion run logs and hunt outputs were not opened. I re-derived every certified closed form by hand instead.
- The candidate Lean lemmas were not built. They look true as stated: `wb_root_on_line` follows from
  |2^{K/2}e^{iθ}2^{−Ks}| = 2^{K/2 − K Re s}.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
