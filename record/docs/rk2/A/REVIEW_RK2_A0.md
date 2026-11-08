# REVIEW_RK2_A0: bb's review of RK-2 track A0 (certification law, height-0 detection law, the gap)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk2/A/MEMO.md **4faf0c5c** (476 lines; pinned as MEMO_4faf0c5c.md);
- PREREG.md 85353850 and PREREG_AMEND1.md aaab653a, against rk2/PREREG_LOG.md;
- PREREG_LEAD.md;
- the scripts' and outputs' timestamps.

Nothing was re-run. bb re-derived every load-bearing step, recomputed the D6 constants by hand, and recomputed Λ̄(L) independently
by float sampling. A revised memo with AMEND2 ce50687a (F_t) is announced; this review is of 4faf0c5c.

## Verdict: PASS (CONFIRMED) for what is proved: Theorems C, D, D′, G and O and Corollary O′ are correct as mathematics. Three required edits (R-1 to R-3) concern one proof step and the SCOPE of the headline and the proposed CORE sentence. Gate NO (no exclusion) and early stop (b) are confirmed, RELATIVE TO Theorem D

### Checked ✓ (re-derived by bb)

- **Theorem C.**
  - The pole term is 2|E|² − 2|O|² for complex g: the cross terms are purely imaginary.
  - |O|² ≤ (sinh L − L)‖g_o‖², because ∫_{−L}^{L} sinh²(v/2) = sinh L − L.
  - Ω_K(0) = ℓ − 2 log 2π − 2γ − 4 log 2, and F(0+) = 7.60277 ✓.
  - Domination: 0 ≤ c ≤ 2Λ on class C, and the kernel is nonnegative.
  - The Schur identity with weight cosh(v/2): n^{−½}cosh((v ± log n)/2) = ½(e^{±v/2} + e^{∓v/2}/n) gives (uA + B)/(u + 1) exactly as
    stated.
  - Rigour of the sup: componentwise monotone A, B per cell, and a monotone Möbius map in u.
  - **Independent float sampling (20 001 points)** gives Λ̄(1) = 2.75974, Λ̄(2) = 9.5566 and Λ̄(4) = 61.3455. Each is just BELOW the
    certified upper bounds 2.760366, 9.565463 and 61.4604, as a sampled sup must be. So F(1, 2, 4) ≈ 13.473, 29.970, 176.87 ≤ the
    certified 13.474, 29.987, 177.10 ✓.
  - The theorem is D-uniform on ℓ ≤ F(8): a certified grid plus monotonicity. KT item 2 ✓.
- **Theorem D (height 0).**
  - The real pair ½ ± η on g_η = sinh(ηv) gives ĝ(±iη) = ±C(0), C(0) = (sinh 2x − 2x)/(2η), so ĥ(iη) + ĥ(−iη) = −2C(0)².
  - Other real pairs contribute −2(∫sinh(ηv)sinh(η′v))² ≤ 0.
  - On-line zeros: |ĝ(u)|² ≤ (4a²cosh²x/η²)/(u² + a²) for a ≥ η, which gives ≤ (4a cosh²x/η²)·Re 1/(σ − ρ).
  - Lemma D2: B′ = 0 by pairing and the FE. The weights are > 0 for σ > 1.
  - Lemma D3: Ξ_K ≤ Ξ̄_K uses only Λ_K ≥ 0.
  - Hence the inequality, and the density step (W1C 2.2) ✓.
  - **There is no pole term on the zero side at height 0**, so no hidden near-cancellation. ✓ This matches bb's KT heuristic.
  - (Iso_K) is the stated hypothesis ✓.
- **Lemma D6 constants, recomputed by hand.**
  - θ(2)² = 0.727847.
  - a = ¾: 4(1 + e^{−4})²θ(2)^{−2}·a = **4.27412**, and c(¾) = 0.068002 gives **+0.58130**.
  - a = 1: c(1) = −1.13472 gives **−12.9331**.
  - The derivation uses sinh 2x − 2x = ½e^{2x}θ(x) and 1/(a−η) + 1/(a+η) ≥ 2/a, so it is uniform in η ✓.
- **Theorem D′.**
  - S̄(h) = (2/πh)(ℓ − 2 log 2π + 2 log h) + (0.228(ℓ + 2 log h + 1) + 50.736)/h² integrates correctly from HSW Cor. 1.2, with N_K
    counting |γ| ≤ T.
  - 50.736 = 2·23.108 + 4.520 is consistent with HSW's n_K-form (FROM MEMORY for bb; the agent read it at source).
  - The off-line bound |ĝ(w)| ≤ 2cosh((η + |η_ρ|)L)/|γ| ✓.
  - Conditional on (F_h) below h₀, and labelled so (KT-RK2 K-3) ✓.
- **Theorem O.**
  - R_c(g) = (ℓ − G)·C(0), since the conductor term is ℓ‖g‖² and ‖g‖² = C(0).
  - At η = ½ the inert witness's G is essentially the odd pole: 2|O|²/C(0) = 2(sinh L − L) ≈ e^L. That matches G/e^L → 0.996 and the
    "(ii), the pole" reading in §8 ✓.
- **Corollary O′ ✓**, a valid reduction: R_K restricted to V_{L′} depends only on Λ_K(n) for n ≤ e^{2L′}. So χ_D(p) = −1 for every
  p ≤ e^{2L′} forces R_K = R_inert there.
- **Theorem G ✓** as a comparison of the two LAWS. It uses Lemma D5's lower bound on Theorem D's law value. That needs no hypothesis
  on zeros, so G itself is unconditional.
- **Controls.**
  - FC2 is sharp and passes.
  - FC4 passes: 57/57 inequality checks and 19/19 refusals. The partial miss of the crossing ratio is reported.
  - FC1 is vacuous, as registered.
  - FC3: EP5 ✓; DH's misregistration is disclosed honestly.
  - FC5 8/8.
  - The calibration table (§7) holds by hypotheses.

### Required

- **R-1 (Lemma D5, a false proof step).** "Both brackets [1/(a−½) − 1/(a−η)] and [1/(a+½) − 1/(a+η)] are ≥ 0" is false. The second is
  (η − ½)/((a+½)(a+η)) < 0.
  - The conclusion survives: their SUM is (½ − η)[1/((a−½)(a−η)) − 1/((a+½)(a+η))] ≥ 0, because (a−½)(a−η) < (a+½)(a+η).
  - Fix the sentence. G rests on D5.
- **R-2 (scope: the headline and the CORE sentence).** Theorem D is a SUFFICIENT detector: FC4's true crossings are 0.23–0.74·L_det,
  and §11.1 says a sharp detector may meet the class ceiling. So:
  - **§0 item 4 and Theorem G's statement** must read "the gap between Theorem C and Theorem D's law". The phrase "relative to
    Theorem D" appears only in §5.1 and §11.1.
  - **The proposed CORE sentence overstates in two places.** "height-0 detection … NEEDS e^{2ηL} ≈ 2 log|D|" should be "Theorem D's
    sufficient detector fires at …". "so window positivity excludes no Siegel zero uniformly" should be "so these laws exclude
    nothing; whether a sharp detector meets the class ceiling (both at e^L ≈ log|D|) is OPEN and is decided by O(1) constants".
- **R-3 (Corollary O′ precision).** "Non-inert" includes ramified primes. For any D with a prime factor ≤ e^{2L′}, O′ is trivially
  satisfied.
  - The Ankeny-scale content ("GRH-strength information about χ_D") holds only for D with no small prime factor, e.g. prime |D|.
    There it is a least-SPLIT-prime bound ≲ (c log|D|)².
  - State that restriction in §0 item 5, §5.2/5.3 and the CORE sentence.

### Governance

- The PREREG was logged at 13:45:05, before every run (a0_lib 13:49, a0_law 13:58) ✓.
- **AMEND1.** The lead logged it at 14:01:05, but a0_fc4.json/.DONE are timestamped **14:01:02**. So FC4 FINISHED 3 s before the
  logged receipt.
  - AMEND1's own mtime (14:00:50) precedes the FC4 run, and the amendment is feasibility-only (η = 0.1 → 0.2 cells), with no
    prediction changed.
  - bb accepts it on mtime evidence. PREREG_LOG's "received before FC3/FC4/FC5 runs" should be corrected to say FC4 completed just
    before receipt (mtime-only for FC4).
  - FC3 (14:01:46) and FC5 (14:04) are after receipt ✓.

### Nits

- §0 item 3 "uniform lower bound … ≥ log(2ℓ − 9.6604)" holds for ℓ > 4.84 (h increasing). State the range there; it is in D5.
- The memo says "18 positive certificates / 19 cells" nowhere, but rk1 counts appear elsewhere. bb's REVIEW_RK1 "19 cells" was a
  miscount (17 ζ_K cells + EP5 E2 = 18; corrected there).
- FC4's planted object is the formal R_K − 2C(0)², not the F_t Epstein counterfeit of KT-RK2 item 5. That is fine for 4faf0c5c (it
  was registered before K-2). AMEND2's F_t run is the item-5 test, and bb will check it in the delta.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO rev 2 47ce3a25 (pre-edit copy MEMO_4faf0c5c.md verified) + PREREG_AMEND2 ce50687a; PASS for the additions; R-1 to R-3 still OPEN

- **Timing ✓.** AMEND2 (mtime 14:09:25) was logged at 14:09:39, before a0_ft.py (14:10:27) and a0_ft.out (14:10:30).
- **The KT v1.1 fold-in ✓.**
  - Window convention: the half-support of g.
  - A2a: coefficients 1 / 1 / (2η)^{−1}.
  - A2b: c_cert = 3, c_ceil ≈ 1, c_det = 2, giving log 6 / log 2. The cosh(v/2)-weight explanation of 3 against bb's weight-1 heuristic 5
    is right (CERTIFIED F/e^L = 3.024 at L = 8).
  - Items 3a–3c are named (Lemmas C3, D3). Item 0 carries (Iso_K)/(F_h₀). Item 4 is CONDITIONAL, with W1C verbatim plus the valid
    4.7/33.1.
- **The F_t run ✓.**
  - Z₁ = ζL_{−20} + L_{−4}L_5 and Z₂ = ζL_{−20} − L_{−4}L_5 are the class Epsteins: r_Q validated to n ≤ 120.
  - L_{−4}L_5 has Γ_ℝ(s)Γ_ℝ(s+1) = Γ_ℂ(s), conductor 20, root number 1 and no pole. So F_t = ζ_K + (1 − 2t)L_{−4}L_5 has ζ_K's completed
    FE and pole exactly.
  - The real zeros are certified by sign change at σ₀ ∓ 10⁻⁶.
  - (P1): certification refuses at Lemma C3's input (36 violations; c_t(2) < 0; c_t(6) ≠ 0).
  - (P2): a certified R_{F_t}(g_η) < 0 at 1.001·L_det^F (−241.8 / −105.3).
  - The caveat is stated honestly: D3 fails for F_t and (Iso) is unverified, so L_det^F comes from the formula with exact Ξ_F.
- **Nit (disclose).** The planted t = −12.10 and −42.86 lie outside [0, 1]. F_t = ζ_K + 25.2·L_{−4}L_5 (or + 86.7·…) therefore has
  SIGNED Dirichlet coefficients: it differs from ζ_K in coefficient positivity as well as in the Euler product.
  - Say so in §6.6.
  - A sharper item-5 counterfeit (optional, for B or later) is a non-negative one with a real zero: t ∈ [0, 1] where that gives one,
    or x² + ky², k ≥ 8, D = −4k (Bateman–Grosswald, FROM MEMORY). Certification would then have only the prime-power support to
    refuse on.
- **Still OPEN from this review's first pass.** Rev 2 predates them, and none is applied:
  - **R-1:** the Lemma D5 bracket step (the conclusion holds via the sum);
  - **R-2:** G and the CORE sentence scoped to "Theorem D's sufficient law". The sentence still says "detection … needs" and "window
    positivity excludes no Siegel zero uniformly".
  - **R-3:** Corollary O′'s ramified-prime caveat (the Ankeny content needs D with no small prime factor).
  - Plus the PREREG_LOG FC4/AMEND1 wording.
- **Verdict for rev 2:** PASS on the additions. The maths and numbers are unchanged from rev 1 (PASS, CONFIRMED). A rev 3 with R-1 to R-3
  is required before any record entry goes to the user.

AI review by bb, NOT an operator read-back.

## Final delta (2026-11-06): rev 3 + 3a, MEMO on disk **8195263e** (kept copies MEMO_47ce3a25.md and MEMO_f0b02fdb.md); PASS

- **The md5 on disk is 8195263e.** The lead quoted e612c4b2. bb saw e612c4b2 once, in the same second (14:14:25) as the final write
  (an intermediate state: "OPTIONAL and is not done here"). The settled file says "is OPEN (not done here)". Pin 8195263e.
- **The diff against 47ce3a25 is text only.** No number changed.
- **R-1 ✓.** Lemma D5 now reads: bracket 1 ≥ 0, bracket 2 < 0, SUM (½ − η)[1/((a−½)(a−η)) − 1/((a+½)(a+η))] ≥ 0. §0 states ℓ > 4.84.
- **R-2 ✓.**
  - The verdict is "the gap between Theorem C and Theorem D's (sufficient, not sharp) law; early stop (b) RELATIVE TO Theorem D".
  - The sharp detector against the class ceiling is OPEN, decided by O(1) constants.
  - Theorem G carries the scope line (FC4 crossings 0.23–0.74·L_det) and the "unconditional" note.
  - The KT60 line is scoped too.
  - The CORE sentence now says "Theorem D's sufficient … detector fires at e^{2ηL} ≈ 2 log|D| … these laws exclude nothing … sharp
    detector … OPEN".
- **R-3 ✓.**
  - Ramified primes count as non-inert, so O′ is trivial when D has a prime factor ≤ e^{2L′}.
  - Its content is a least-SPLIT-prime bound ≲ (c log|D|)² for D with no small prime factor. This appears in §0, §5.2, §5.3, the
    item-3 row and the CORE sentence.
- **F_t nit ✓.** §6.6 discloses t ∉ [0, 1], so F_t = ζ_K + 25.20 or 86.72·L_{−4}L_5 has signed coefficients and the refusal also shows
  at the sign. A non-negative counterfeit is OPEN.
- **Final: PASS (CONFIRMED).**
  - Gate NO: no exclusion.
  - Early stop (b) holds relative to Theorem D.
  - Theorem O is a class ceiling (the first half of early stop (a)); the circular half is not claimed.
  - The record entry (CORE "Two scales" sentence, §9 of the memo) is FIT to go to the user as worded in 8195263e.

AI review by bb, NOT an operator read-back.
