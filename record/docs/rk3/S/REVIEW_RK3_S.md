# REVIEW_RK3_S: bb's check of RK-3 track S (settling RK-2's O(1) race)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH, and nothing here excludes any
zero. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk3/S/MEMO.md **52977570** (rev 2). The pre-edit copy MEMO_f163de10.md is the version the lead sent. The diff is the rev-2 header, §1.1 (A1 reversal), the §5 scoring and the A1-as-check wording.
- PREREG.md 1a001fa3 (logged 17:00:16, before every output; the first output is at 17:08).
- PREREG_AMEND.md 830b60a6 (logged 17:18:23). It postdates det.out (17:16, the P10 observation, as disclosed) and predates fc4b (17:18:48).
- PREREG_LEAD.md 54cc4eb5.
- s_lib.py d2a774d0, s_arb.py 0b1b43a9 and s_barrier.py 8c17334b (all to EOF).
- out/barrier.out e1593b75, fc4b.out and det.out.

## Verdict: PASS (CONFIRMED) on Theorem B0 (CERTIFIED barrier), S-A1, S-A2, Theorem X̃ and D♮; NO, with early stop (a) relative to 𝒟_0. Two required fixes (R-1, R-2), neither of which changes the barrier

**Reproduction.**
- bb ran a copy of s_barrier.py in its scratch directory, with only OUT changed. With timing fields stripped, **barrier.out is IDENTICAL**: the cover holds for j = 36…128, giving ℓ ∈ [11.54667, 2995.45528), uniformly in η.
- **All 105 grid ceilings G_j are SPLIT witnesses** (41 split-even Ritz, 64 split-even cosh). So B0's wording "the all-split member is indefinite" is literally right.

### The lead's three questions

- **(a) The Markov argument and the |g| step ✓.**
  - **Lemma A.0.** 2Re ψ(½ + iu) − 2ψ(½) = 2∫_0^∞(1 − cos ut)k(t)dt with k = 1/(2 sinh(t/2)), and κ₀ = −2 log 2π + 2ψ(½) = −7.60277. So arch_0 = κ₀‖g‖² + ½∬|g(u) − g(w)|²k(u − w), a Dirichlet form, and D(|g|) ≤ D(g) ✓. The tail ∫_{2L}^∞ gives C(0)∫dt/sinh(t/2) = −2C(0) log tanh(L/2) ✓; that also confirms V1's corrected check term.
  - **S-A1.** |Re C_g| ≤ C_{|g|}, and C_{|g|} ≥ 0. Then c ≥ 0 gives P^c(g) ≤ P^c(|g|), and c ≤ c′ gives P^c(|g|) ≤ P^{c′}(|g|). With ‖|g|‖ = ‖g‖ the theorem follows ✓.
  - **N-3 (density).** |g| is Lipschitz, not in V_L. The inf over V_L equals the inf over the form domain by density, so the Corollary holds. Say so, and write "a nonnegative minimising sequence" in place of "minimiser".
  - **S-A2 ✓.** |pole(g)| ≤ pole(|g|), and the sector bounds hold (even: pole ≥ 0; odd: −2|O|²; the cross term is purely imaginary).
- **Is B0 conditional on all-split extremality? NO.**
  - B0 needs only that all-split ∈ C (the pattern ε ≡ +1), plus certified LOWER bounds G_j ≤ G_split(L_j) from witnesses, plus monotonicity in L. Full-form extremality (S-A3, COMPUTED) is never used.
  - Extremality bears only on whether split IS the class ceiling (the "sharp ceiling", c_ceil ≈ 0.99). If some other member had a larger G, the class ceiling would arrive EARLIER in L, which strengthens B0.
- **The F4′ misses are real and consistent.**
  - Both misses are ONE field, −585811843 (p_ni = 109), at η = 0.45 and 0.49: L_pl = 3.2606 against L_X̃ ∈ (3.34375, 3.375], and 3.0055 against (3.125, 3.15625].
  - The margins (0.083 and 0.12) exceed the 1/32 grid step, so they are not grid artefacts.
  - Theorem X̃ bounds CERTIFICATES, not crossings: a crossing below L_X̃ just means 𝒟_0 is not sharp for this field. Its binding sector is inert-odd, and the planted odd pair loads exactly that sector.
  - The theorem checks hold 17/17. The memo labels this a finding; say "1 of the 6 new fields (2 cells)".

### Checked ✓

- **Theorem X̃.**
  - Step 1: pole_F − 2∫F cosh(ηt) ≥ 0, since F ≥ 0 and η < ½.
  - Step 2: Ω ≥ Ω(0) ≥ 0 and F̂ ≥ |ĝ|² give arch_F ≥ arch(g) + Ω(0)m.
  - Step 3, the dual certificate: F(0) − F(t) ≥ ‖g‖² − Re C_g(t), and m ≥ 0, so m ≥ θΣw_j(−Re C_g(t_j)).
  - Step 4: D ≥ 0.
  - Step 5: parity splitting (½(S_t + S_{−t}) commutes with reflection), then Cauchy–Schwarz in the M-inner product.
  - Monotone in L (the L_j proof applies on V_L ⊂ V_{L_j}) ✓.
- **Certification (s_arb.py).**
  - Q_bound: the residual identity b′M⁻¹b = 2b′y − y′My + r′M⁻¹r is exact. r′M⁻¹r ≤ |r|²/(1 − θ), with ‖T‖ ≤ Σw = 0.999.
  - Whole-cell shifts commute with the cell projection, so the perp part is ≤ ‖s⊥‖²/(1 − θ).
  - The η-Lipschitz step uses ‖v cosh(ηv)‖. bb re-derived its closed form ✓.
  - The uniform-η walk stops validly, because X̄_η is increasing in η.
  - rayleigh_arb uses three ingredients:
    - arch Toeplitz entries by acb.integral (t·k(t) = 1/sinc(it/2) at 0);
    - Arb prime entries, with undecided boundaries as unions;
    - np.correlate (direct) with the any-order summation bound γ_{M+2}|a|², and the pole via exact cell integrals of e^{±v/2}.
  - The Toeplitz/cell algebra (r_0 p_0 + 2Σ r_m p_m) matches C_g(t) = r_0 tri(t) + Σ_{m≥1} r_m tri(t − mh) ✓.
- **D♮.**
  - F = C_g + κ tri_W is ≥ 0, and F̂ − |ĝ|² = κW⁻¹|1̂_{[0,W]}|² ≥ 0.
  - The C_g part of F̂(±iη) cancels pair_η(g) exactly. What remains is −2O(g)² plus the majorant costs, and the mis term 4κ[(cosh(W/2) − 1)/(W/4) − (cosh ηW − 1)/(η²W)] ✓.
- **H-BC reduction (PROVED) ✓.** B ≥ R_c*(g) + Σ[R_c* − pair_η](g_k). For odd g_k this is ≥ R_inert, and for even g_k it is R_inert − 2|E_η|². The check is COMPUTED, as labelled.
- **Controls and scoring.**
  - P1, P2 and P10 are honest MISSes. The AMEND is post-observation and disclosed.
  - The V1 check-term fix is a genuine bug fix; the correct tail is tanh(L/2), as above.

### Required

- **R-1 (S-A3's "PROVED" part is false as stated, and the extremality search therefore skipped ε_p = 0).**
  - The claim "the ramified pattern (log p on every power) is the midpoint of the split and inert patterns at p" fails at EVEN powers. Split and inert both give 2 log p there, so the midpoint is 2 log p, while ramified gives log p. Concavity of λ_min therefore does not exclude ε_p = 0.
  - s_ceiling.py C1b ("eps_p in {-1,+1} suffices: ramified = midpoint") never tried ε_p = 0.
  - **bb COMPUTED check** (s_lib, h = 1/32, both sectors, greedy over ε ∈ {−1, 0, +1} on the first 40 primes from the split start, L ∈ {1, 1.5, 2, 2.5, 3, 4}): **no pattern beats all-split** (excess 0). The best single ramified prime is below split by 0.03–0.46.
  - **Fix:** drop the midpoint argument. Either prove a correct statement or report ε ∈ {−1, 0, 1} as COMPUTED (bb's run or the agent's own).
  - B0 is unaffected.
- **R-2 (§5, "Theorem S-A1 shows the primes only consume positivity in the pole-free form").** This is false pointwise, and the memo's own S-A2(1) refutes it: P^split(sinh(v/2)) = −16.25 < 0 at L = 2, so the prime term ADDS +16.25 to R♭ (and to R) there.
  - What S-A1 proves is about the BOTTOM: λ_min(R♭_c) is antitone in c, and its extremal direction is nonnegative (|g|), where primes do consume.
  - **Rewrite:** "the bottom of the pole-free form is antitone in the comb (S-A1); pointwise the prime term is indefinite (S-A2(1))". This is the same withdrawn phrase as SYNTHESIS S-1 and H0 R-2.

### Nits

- **N-1.** §0.3, §2.3 and the CORE sentence say the 𝒟_0-sharp bracket is [κ_*, c_♮] = [1.27–1.31, 1.48]. The upper end holds only under D♮'s hypothesis ½ − η ≤ 10⁻¹². For general η the best member on record is Theorem D (≈ 2.1). Add "(super-Siegel, ½ − η ≤ 10⁻¹²)" after "the sharpest found 1.48".
- **N-2.** V1 is scored PASS, but as registered (≤ 10⁻²⁰) it is a MISS. The 5·10⁻¹³ is the certified radius from the float-autocorrelation bound. It is harmless: the minimum cover margin is 0.86%.
- **N-3.** Density / minimising sequence (above).
- **N-4.** The cover comparisons use float() of Arb ends, which rounds to nearest (≤ 1 ulp). This is immaterial at a 0.86% margin; say so, or compare in Arb.
- **N-5.** MEMO :3 says "NOT reviewed by bb": update it.

**Final: PASS (CONFIRMED) after R-1 and R-2.** The recordable content:
- Theorem B0 (CERTIFIED; ℓ ∈ [11.55, 2995), uniform in η, relative to 𝒟_0);
- Theorem X̃ (κ_* 1.27–1.31);
- S-A1 (the pole-free bottom is antitone);
- S-A2 (where it fails);
- D♮ (super-Siegel only).

The barrier is not conditional on extremality. The proposed CORE sentence is fit after N-1.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO rev 3 156092d7 (pre-edit copy MEMO_52977570.md verified); PASS

- **R-1 ✓.** The midpoint claim is withdrawn, with the correct reason (even powers: 2 log p against log p). S-A3 is now labelled
  COMPUTED only: the agent's ±1 search plus bb's ε ∈ {−1, 0, 1} greedy run, attributed to bb and not rerun. It also states that
  Theorem B0 does not use extremality.
- **R-2 ✓.** §5 now says that S-A1 makes the BOTTOM of the pole-free form antitone with a nonnegative extremal direction, that the
  prime term is pointwise indefinite (S-A2(1): −16.25, so the primes add to the form), and that "only consume" is withdrawn. The
  CORE sentence says "the bottom of the pole-free RK form is antitone … the full form is not ordered".
- **N-1..N-4 ✓.** 1.48 is scoped to super-Siegel (½ − η ≤ 10⁻¹²), and the general-η bracket is [κ_*, ≈ 2.1] in §0.3, §2.3, §6.5 and
  the CORE sentence. V1 is a MISS as registered. The density remark is in place, with a nonnegative minimising sequence. There is a
  float-rounding remark. F4′ is "1 of 6 new fields".
- **N-5 open (trivial):** MEMO :3 still says "NOT reviewed by bb".
- The edits stay inside the listed items. PREREG, AMEND and LEAD are unchanged, and no out/ file is newer than the rev-2 copy, so no
  number changed.
- **Final: PASS (CONFIRMED).**

AI review by bb, NOT an operator read-back.
