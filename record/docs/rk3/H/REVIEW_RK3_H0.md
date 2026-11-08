# REVIEW_RK3_H0: bb's check of RK-3 track H0 (height as the second scale for ζ)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH, and nothing here excludes any zero.
conjecture1_proved = False.

**Objects** (md5s verified; all read to EOF):
- rk3/H/MEMO.md **3dc97b9a** (437 lines). The pre-edit copy MEMO_491b6688.md differs only in the header and the §9 KT-v1.1 scoring.
- PREREG.md 1a423e30 (mtime 16:53, before every output);
- PREREG_LEAD.md dedab6e6;
- PREREG_AMEND.md 462e7011 (17:10, after the runs, as disclosed).
- h0_lib.py be9feefd and h0_run.py b00d5394;
- every out/ file at the md5s listed in MEMO §12.

**Sources read at source by bb:** Granville–Soundararajan math/0501232, pp. 1–4 and 12–13 (Lemma 6.1, Lemma 3.1, Lemma 2.2, the
p. 1 Littlewood sentence).

## Verdict: PASS (CONFIRMED) on the NO and early stop (a), with two required fixes (R-1, R-2) that do not change the verdict

**Reproduction.** bb ran copies of h0_lib.py and h0_run.py in its scratch directory (law, the 6 ceil runs, post, dh, fczeta). Every JSON
output is IDENTICAL to out/ apart from timing fields, and post.out is byte-identical (e496ee7b). This also settles MEMO §12's claim
that the law/ceil code was unchanged by the later post and dh edits (h0_run.py mtime 17:01, after the 16:59 outputs).

### Checked ✓

- **Lemmas H1–H5 and Theorem C_T.**
  - H1 (⟨τ_a g, g⟩ = e^{−iTa}⟨τ_a φ, φ⟩) ✓.
  - H2: the BV product rule, then Cauchy–Schwarz ✓. It is tighter than PREREG's registered form 2e^L(κ + (L/2)^{1/2})². That is a
    proof improvement, not a prediction change.
  - H3: Ω is even and increasing, U ≤ T/2, and the tail mass is ≤ Var²/(2πU) ✓.
  - H4: Schur on |φ| with |c| ≤ Λ ✓.
  - H5: integration by parts gives ∫_A^∞ log((T+u)/(T+A))u^{−2} = T^{−1}log((T+A)/A) ✓, and d collects the Binet terms ✓.
  - The code (E_lower, E_upper, pole_ratio) matches the lemmas, uses the witness's own κ_w, and E_upper is decreasing in T, so the
    "max of the cell ends" step is sound.
- **Theorem O_T / Corollary O′_T.**
  - The C_φ formulas for cosh and sinh, and the Sp/Sm/Spl/Sml prefix-sum algebra, are right. The ρ sums stop at n ≤ e^{2L}.
  - κ_w is the witness's own (max 2.770 for L ≥ 1, at the winning witnesses).
  - O′_T's identity W_T − R_Λ = Σ Λ(n)n^{−1/2}·2C_φ(log n)(1 − cos(T log n)) ✓.
  - The δ-alignment converse 2π²δ²k_max²ρ ✓.
- **Item 2 (does ζ's own pattern realise the ceiling?).** The memo does NOT claim it does. The aligned member is ζ's height-0 phase
  pattern transplanted to height T: a multiplicative, unimodular member of C_T^×. So the ceiling binds every law in 𝓛_T(κ), and
  that is all it claims. §4 says plainly that realisability neither proves nor excludes attainment by ζ ✓.
- **GS Lemma 6.1 reading ✓ at source (p. 13).**
  - The quote is verbatim: m ≤ T^{1/B}, ‖(mt₀ log p)/2π‖ ≤ δ for p ≤ y, and the proof via Dirichlet (Titchmarsh §8.2) with
    (1/δ)^{π(y)} ≤ T^{1/B}.
  - GS's y = log T·log₂T/(4B log₃T), with B ≥ 5 and δ = 1/[log₂T]⁴ ✓.
  - Theorem R(i) is Dirichlet's theorem itself, which GS's proof line invokes (m ≤ q^{π(y)}). It covers the ALIGNED pattern only
    (θ_p = 0). Liouville would need inhomogeneous Kronecker; the memo claims nothing for it ✓.
  - GS Lemma 3.1 (p. 4, k ≤ log T/(3 log z)), Lemma 2.2 (p. 3, citing Titchmarsh 9.19A) and the p. 1 Littlewood/Vinogradov sentences
    are all quoted correctly.
- **Theorem R numbers ✓.** bb recomputed them with its own sieve to e¹⁶:
  - (ii): min ratio 3.5936 at L = 1.1875 (π = 4).
  - Between grid points (π at L_i against Λ̄ at L_{i+1}) the ratio is still ≥ 2.70, so (ii) holds for every real L ≥ 0.36.
  - (iii): y_ceil 586.99 / 1808.04 / 52838.7, π = 106 / 279 / 5392, y_real = 28 / 52 / 388, log-heights 346.3 / 881.9 / 16383.2 ✓.
- **The race uses W1C's valid constants ✓.**
  - h0_run.py :242 uses 2·max{2, ½ log(4.7ℓ + 33.1)}.
  - Lemma H6 is independent of them: (4 + 8δ)(1/δ + …) ≥ 12 + 2ℓ ✓.
  - Gaps 0.70697 / 1.56173 / 0.63588 reproduced. The cells are sound: L_det is lower-bounded at the cell's lower end, L_up at its
    upper end.
- **D-2 (FAIL).** The claim "VK is trivial at N = (log t)²" does not depend on Bellotti's constant. For ANY bound of shape N^{1−c/λ²}
  with λ = log t/log N, the saving at N = (log t)² is exp(−8c(log log t)³/log²t) → 1. The other D-2 sources (Bellotti, DWWZ, CS,
  Soundararajan) were not re-read by bb and are not load-bearing.
- **Controls.**
  - FC-1: c_DH(6) ≠ 0 with 6 not a prime power, and |c_DH(4)| > log 2 ✓ (recursion a(n)log n = Σ c(d)a(n/d)).
  - FC-2 is a formula value at a = 5/4, registered as weak ✓.
  - FC-ζ brackets are rigorous: the exact Arb prime sum plus the E_lower/E_upper bounds.
  - The Liouville PARTIAL MISS is disclosed.
- **The MVT step labelled FROM MEMORY is not load-bearing ✓.** It touches only the density remark, and the verdict holds without it.
  Its k is misstated, though; see R-1.
- **PREREG_AMEND 462e7011: "no prediction, test, control or class change" CONFIRMED** against PREREG 1a423e30.
  - S_L(κ), κ = 4, C_T, C_T^×, 𝓛_T(κ), D-1, D-2, FC-1–FC-4 and FC-ζ are all as registered.
  - PREREG §4 already says "below the classical region", and H-G registers the log 2 asymptote.
  - §10 scores every registered prediction except one (N-5) and carries all three PARTIAL MISSes and the PARTIAL H-E row.

### Required

- **R-1 (Proposition E1: the stated k gives T^{1−η/4}, not the claimed T^{1−η/2}; the MVT remark has the same factor-2 slip).**
  - With k = ⌊log T/(4 log N)⌋ = log T/(8L) (§6), the diagonal exponent is k·log(V²/(2ekL²)) ≈ (log T/(8L))·log log T = (η/4)log T.
    bb computed log|B|/log T directly:
    - at η = 0.25 it is 0.940 at T = 10^{10^{80}}, against 1 − η/4 = 0.9375;
    - at η = 0.1 it is 0.976, against 0.975.
  - §0 item 6 already says k ≈ log T/(4L) = log T/(2 log N), and that choice DOES give T^{1−η/2}. But then N^{2k} = T, so
    "off-diagonal ≤ T^{1/2+o(1)}" is false.
  - **Fix:** take k = ⌊log T/(2 log N)⌋ and divide the off-diagonal by V^{2k}: 2·4^kN^{2k}/V^{2k} ≤ 2T(4/V²)^k = T^{1−η+o(1)}.
    bb's numerics give a diagonal exponent of 0.880 → 1 − η/2 and an off-diagonal of 0.754 → 1 − η at η = 0.25. Then
    |B| ≤ T^{1−η/2+o(1)} and Theorem E_T stand as stated.
  - **MVT remark (§6 / Theorem E_T):** Montgomery–Vaughan allows length N^k ≤ T, i.e. k up to log T/log N, NOT log T/(2 log N). That
    gives T^{1−η} = T^{3/2−σ}, as PREREG H-E registered ("k ≈ log T/(2L)").
  - Update the §10 H-E row "(k ≤ log T/(4 log N))".
  - **The verdict is unaffected:** even T^{1−η/4} is weaker than Ingham.
- **R-2 (§8 (Derived sign lost) (ii): "the primes CONSUME the sign … a fourth instance of SYNTHESIS_RK §1's 'primes consume
  positivity and never supply it'").**
  - (a) SYNTHESIS_RK 38476ba6 :20–22 WITHDREW that sentence (bb S-1: "is NOT supported … and is not claimed"). The memo re-imports it
    under SYNTHESIS's name.
  - (b) The memo's own FC-ζ data refutes "never supply". In **26/48 cells, W_lo > ℓ**, so ⟨P^{c_T}φ, φ⟩ < 0 rigorously, and ζ's prime
    term ADDS positivity. Examples:
    - T = 3·10¹², L = 3.09375 (L_cert), cosh η = ½: +1.39;
    - T = 3·10¹², L = 3.6875 = L_ceil + ½: +1.92;
    - T = 10⁴, L = 2.5, sinh: +1.36.
  - **Rewrite:** class-uniformly the prime term sets the worst case (Theorem O_T: the aligned member kills the sign at e^L ≈ log T).
    At ζ's true phases the prime term is indefinite and often positive. ζ keeps the sign beyond L_ceil only through misalignment,
    which RH implies and which is not derived. Keep "not a prime-derived sign".
  - In §10, score PREREG §4's registered expectation "(they never supply it)" as a MISS.

### Nits (not blocking)

- **N-1.** Prop E2 and AMEND say "κ ≤ 3 for η₀L ≥ 2". The sup is 3.006, at η₀ = ½ and x = 2: κ² = 16 sinh²2/(sinh 4 − 4) = 9.04.
  This is harmless inside S_L(4). Write ≤ 3.01.
- **N-2.** §0 item 4, "Dirichlet never produces a height at which the aligned pattern is bad", is stronger than §4(ii). Use §4(ii)'s
  wording: the guarantee never places it in the bad range, and neither certifies nor excludes a bad height. Add that (ii) holds for
  every real L ≥ 0.36 (ratio ≥ 2.70).
- **N-3.** §8, "Theorem O_T is (Phase) in height form": write "is analogous to (Phase)", as for SYNTHESIS :23.
- **N-4.** AMEND's P-1 bullet adds a mathematical claim that is not in the MEMO: the BV witnesses transfer to V_{L′} by W1C 2.2
  mollification. Label it SKETCH or move it into §3. It is not a class change.
- **N-5.** PREREG H-C's "L_cert(T) nondecreasing in T" is unscored in §10. It is true: E_κ decreases in T, and the samples are
  monotone. Add the row.
- **N-6.** MEMO :3 still says "NOT reviewed by bb".

**Final: PASS (CONFIRMED) after R-1 and R-2.** The recordable content:
- Theorems C_T, O_T, O′_T, R and G_T, with gaps 0.707 / 1.562 / 0.636;
- the NO and early stop (a) for 𝓛_T(κ);
- D-2 FAIL;
- the density form weaker than Ingham.

The proposed record sentence (§9) is fine as written: it does not use the §8 claim.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO rev 2 aaec161f (pre-edit copy MEMO_3dc97b9a.md verified); PASS

- **R-1 ✓.** E1 now takes k = ⌊log T/(2 log N)⌋ and uses N^{2k} ≤ T. The off-diagonal is 2T·4^k/V^{2k} = T^{1−η+o(1)}, and the
  diagonal is T^{1−η/2+o(1)}. §0.6 and the §10 row agree with this. The MVT remark reads k ≤ log T/log N, giving T^{3/2−σ}.
- **R-2 ✓.** §8 separates the class-uniform worst case (Theorem O_T) from ζ's true phases, where the prime term is indefinite and
  provably adds positivity in 26/48 FC-ζ cells (examples as in bb's review). "Never supply" is explicitly NOT claimed. §10 scores the
  PREREG §4 expectation as a MISS.
- **N-1..N-6 ✓.** κ ≤ 3.01 (sup 3.006); the §0.4 wording now says "never places … neither certifies nor excludes", with ≥ 2.70 for
  real L; "analogous to (Phase)"; the mollification Remark is in §3 as SKETCH; there is a new L_cert-monotone HIT row; the header
  is updated.
- PREREG.md, PREREG_AMEND.md (still κ ≤ 3, a frozen record; the MEMO carries the correction) and PREREG_LEAD.md are unchanged.
  out/ is untouched. The diff is confined to the listed edits, and no certified number changed.
- **Final: PASS (CONFIRMED).** No open items.

AI review by bb, NOT an operator read-back.
