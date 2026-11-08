# REVIEW_X1: bb's review of combination-wave agent X1 (M1, the zero-side Weil-window certificate)

2026-10-31. **AI review by bb, NOT an operator read-back.** One reviewer, one session. No Lean or lake was run, and nothing was
built. No team file other than this one was written.

**Object.** dq1/X1/memo.md at md5 **b2d595158189fca82b756d8214aa2a2e** (600 lines, read to EOF). This is the lead's
updated version. I also read the earlier 0830c156 (473 lines); the new version only adds §0 items 8–9, §1b, §3b and the Selvan
citation.

**Items.** The lead's review request 5, items 1–5, with 1–2 as the decision items.

**Sources read at source this session (alphaXiv).** Zhu 2608.24827 v2: abstract; §1.2 Thm 1.1–1.2; §1.4 Thm 1.4, Remarks 1.5–1.6;
§3 Lemmas 3.1, 3.2 and Remark 3.3; §4 the proof of Thm 1.1, including the two-block bound (13); Table 1; §7, the retraction; §14;
§15; §16.

**Records read.**
- ww1/W1/out/cert_witnesses.json: the H_N64 and EP5_N64 witness metadata.
- X1/out/psd_L1.15_N128.json (4c8554d0) and par0/par1.result (4b21d9f0, bf8cf79c).
- X1/out/x1_tails_L1.15.json (576a3702) and x1_schur_scan.jsonl (cb1db142).
- X1/scripts/x1_tails.py (b5983a92), x1_schur_exact.py (333aed95) and x1_schur_scan.py (6470c100).
- My memory record of the h11000 grant: PR #748, 2026-10-15.

**My own checks.** All independent code, archived in [auditor's tree]/review_dq1/. /usr/bin/python3 with mpmath, numpy and
python-flint 0.6.0, BLAS pinned to 1 thread, each run a few minutes.

| file | md5 | what it checks |
|---|---|---|
| bb_x1_check.py → .out | aa714b95 → 75aa0da9 | explicit-formula normalization; chain bounds; compression; a Schur test; T_op; tails, including the T₀ = 8000 and chain-only variants |
| bb_x1_schur3.py → .out | 8a71da2d → bb57bcbd | X1's Schur procedure, minimum over M ∈ {100, 200, 400}, in my own float evaluator |
| bb_x1_head.py → .out | 36d799f9 → 77b01e36 | the head Gram λ_min at L = 1.15, 2000 FLINT zeros, my own code |

bb_x1_schur3.py depends on bb_x1_schur2.py (65fa359d → 77f8345b).

---

## 0. Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | Step (i), the band inequality; the explicit-formula constant; Gröchenig | **PASS** (my checks: §1). The normalization is confirmed independently to 4.5e−21. The tails are reproduced and robust. Gröchenig is not used. Corrections K1 and K2 |
| 2 | The compressed-operator lemma: chain bound, Schur bound, Zhu's barrier | **PASS** (my checks: §2). The chain proof is correct. The chain, compression and Schur values are all reproduced by my own code. The bound is outside Zhu Thm 1.4's scope and is not the retracted A_eff. Corrections C1–C3 |
| 3 | Step (iii), class-restricted certificates | **PASS.** The method is sound, and the head eigenvalues are reproduced by my own code to 5–6 digits. This is explicitly NOT POS(L) |
| 4 | Step (iv), same-class calibration | **PASS.** The W1 witnesses are the same class V_64 at the same L |
| 5 | The gap step | **PARTIAL, as X1 says.** Not load-bearing for (i) or (iii), nor for §7 level 1. Load-bearing only for level 2(a) |

**On the decision the lead asked about.** Items 1–2 are sound, so the full-class proposal at L = 1.15 is mathematically
well-founded and fit to put to the user. Before it goes, read **§6** below: a cheap pilot first, cost sensitivity, and what the
result would and would not mean.

**No RH-facing claim. Nothing left the team.** Any certificate here is banking: it consumes the kernel's RH to 11 000. A full-class
rung at 1.15 would be a new certified-window record past Liu's 17/16, so external release would be the user's decision.

---

## 1. Item 1: the band inequality (PASS)

**The explicit-formula constant (X0's flag) is confirmed independently.**
- Test function: g = (1 − (u/L)²)⁴. I used the closed-form ĝ via J_{9/2}, mpmath at 30 digits, and the arithmetic side
  2ĝ(i/2)² + (1/π)∫₀^∞ĝ²Ω − Σ Λ(n)n^{−1/2}·2h(log n), with Ω(t) = Re ψ(¼ + it/2) − log π.
- The zero side used the 1500 HODGE-1 zeros (truncation error ≲ 1e−25 for this g).
- Results:

  | L | prime side | zero side | difference |
  |---|---|---|---|
  | 1.0 | 2.2673687829894e−6 | 2.2673687829894e−6 | **4.5e−21** |
  | 1.15 | 1.0720753660635e−6 | 1.0720753660635e−6 | **−1.9e−22** |

- My zero sides equal X1's to all 14 digits shown. X1's "difference 1.6e−18" was X1's own prime-side quadrature error. The
  normalization (the pole term 2ĝ(i/2)², the archimedean density with −log π, the factor 2 on the primes, and
  ‖g‖² = (1/2π)∫|ĝ|²) is right.

**The proof, step by step.**
- φ_lm + ψ² ≡ 1 holds, and φ_lm ∈ [0, 1] on ℝ.
- On the line to T₀, the low band is termwise ≥ 0, so dropping zeros is legitimate.
- The off-line or unknown zeros above T₀ are handled with |ĥ| ≤ 2Le^L‖g‖² on the strip, |χ(x+iy)| ≤ 2Tc_k(cosh(a/2)/(a(|x| − T)))^k,
  and Stieltjes with N ≤ t².
- The high band is exactly Q_{L′}(g₁), with g₁ = g ⋆ ψ̌ ∈ L²[−L′, L′]. This needs ψ̌ = δ − χ̌ with χ̌ supported in [−ε/2, ε/2]
  (Paley–Wiener, since K₁ has type ε/2) ✓. ĥ₁ = ĥψ² ✓, using ψ real on ℝ and Schwarz reflection.
- The bound ⟨P_{L′}g₁, g₁⟩ ≤ λ_max‖g₁‖² is trivial.
- The E_pole and E_neg bounds are ✓.
- Ω is increasing on t > 0 ✓, since Im ψ′(σ + iy) < 0.
- The script x1_tails.py implements exactly the memo's formulas. I checked each line, including the t² ≤ 2T² + 2s² split.

**The tails, recomputed independently** (exact numerical I_k = 0.559 against X1's lower bound 0.557). At L = 1.15, ε = 0.4,
k = 60, T = 6500, T₀ = 11 000:

| term | bb | X1 |
|---|---|---|
| E_off | 7.74e−60 | 7.77e−60 |
| E_pole | 1.27e−159 | 1.28e−159 |
| E_neg | 7.12e−153 | 7.18e−153 |

X1's figures are the conservative ones ✓.

**Robustness** (bb):
- **Chain-only fallback.** With no Schur input, λ = chain(1.35) = 5.5375 and T_op = 1596. Then E_neg = 3.1e−142 and η is unchanged
  at 7.7e−60. So **step (i) does not depend on X1's Schur code at all.**
- **T₀ = 8000** (h8000 only) at the same T gives E_off = 2.3e−31. That would swamp the 2.5e−43 head. Retuning to T = 5000 gives
  E_off = 1.2e−49, which is fine.

**Gröchenig.**
- It is not used in (i) or (iii), which only drop zeros ✓.
- X1's Selvan point is right: Thm 4.2 at k = 1 needs a *global* gap < π/σ. ζ's symmetrized ordinates have the hole (−14.13, 14.13),
  so the theorem fails for every L > 0.111.

**Corrections.**
- **K1.** The h11000 node is **GRANTED**: PR #748, merge a47b7ebe, 2026-10-15, after the 10-15 independent read-back. It is no longer a
  "draft node" (§2, §1b), so the trust chain is stronger than the memo states. The h8000-only variant above is recorded only for
  robustness.
- **K2.** Nit: Ω(0) = −5.372183, so "λ_max + 5.3721" (in the memo and in x1_tails.py) should be 5.3722. The effect is a relative
  ~1e−5 on a term of 7e−153; it is irrelevant except as rigour hygiene.
- **Note (no change needed).**
  - "Both signs counted by the factor 2" is exact only for a single parity. For mixed-parity complex g, the ±γ cross terms cancel,
    so the form is block-diagonal by parity. §4's per-parity Gram is therefore right.
  - Extending from C_c^∞ to the Legendre class (ĝ ~ 1/t) is the standard density step that W1, Zhu and Liu all use; say so once.

## 2. Item 2: the compressed-operator lemma (PASS)

**Chain bound (PROVED, and correct).**
- [−L, L] decomposes measure-preservingly into orbits x₀ + ju. On each orbit, the compressed τ_u + τ_{−u} is the adjacency matrix of
  a path with m ≤ ⌊2L/u⌋ + 1 vertices, whose norm is 2cos(π/(m + 1)).
- The Σ c_n bound follows by subadditivity of λ_max with c_n > 0.
- By hand at L = 1.15 (n = 2, 3, 4, 5, 7, 8, 9): 0.7930 + 0.8970 + 0.3466 + 0.7198 + 0.7355 + 0.2451 + 0.3662 = **4.1032** ✓.
- At L′ = 1.35 (adding n = 11, 13): **5.5376** ✓.
- At L ≤ log 3/2 it reduces to Λ(2)/√2 = 0.4901 ✓, which is W3's norm.

**Monotonicity in L** (used for L′ = 1.590117 ≤ 1.5939) ✓. L²[−L₁, L₁] ⊂ L²[−L₂, L₂], and the forms agree on the subspace.

**Compression λ_max, reproduced by my own code:**
- L = 1.15: 2.50378 at M = 400 and 2.50564 at M = 1600 (X1: identical);
- L = 1.35: 3.46228 at M = 400;
- L = 1.4939: 4.25229.

**Schur bounds, reproduced exactly by my own float evaluator.**
- Method: X1's weight (Perron vector, one power step, floor 1e−6); Pw evaluated at the midpoint of every sub-interval between the
  breakpoints e_j ± log n; minimum over M ∈ {100, 200, 400}, as in x1_schur_scan.py.
- Results:

  | L | bb | X1 |
  |---|---|---|
  | 0.5493 | 0.79650 | 0.79650 |
  | 1.0 | 4.07381 | 4.07381 |
  | 1.15 | **3.26529** | 3.26529 |
  | 1.35 | **4.42928** | 4.4293 |
  | 1.4 | 4.40710 | 4.40710 |
  | 1.4939 | 5.10767 | 5.10767 |
  | 1.75 | 7.58508 | 7.58508 |

- My code shares no lines with X1's Arb code. That is strong evidence that the Arb breakpoint enumeration is correct.

**Zhu, at source.**
- **Thm 1.4** is explicitly "a barrier for pointwise-envelope certificates": "within the class of certificates that bound the comb
  pointwise the threshold T₁ cannot be lowered" (p. 6; proof §14.1). Zhu's own open problem (iii) (p. 32) asks for lower bounds on
  the cost of "any window positivity certificate, not just of pointwise-envelope ones". X1's bound is a quadratic-form bound for
  g₁ ∈ L²[−L′, L′]. It is not pointwise, so it lies **outside Thm 1.4's scope** ✓.
- **Remark 3.3, §7 and §15(4)** retract the per-prime A_eff because it is a *lower* bound on the comb, i.e. an upper bound on the
  symbol, which is the wrong direction. X1's λ_max bounds the comb's quadratic form from **above**, which is the direction the
  envelope needs. It is **not** the retracted sharpening ✓.
- **Why there is no contradiction with Lemma 3.2** (sup comb = A_L). A function supported in [−L′, L′] cannot concentrate its
  spectrum at the alignment points. ⟨τ_u b, b⟩ < ‖b‖² for u > 0, and twisting only lowers the norm (|P_θ| ≤ P₀ entrywise).
- **Zhu §7's dip.** At L = 1.19, Ψ_L dips below β* near t ≈ 1550. That dip is pointwise and is harmless here, because in the
  ψ ≈ 1 region the high band uses Ω − λ_max ≈ 2.8 > 0, not Ψ_L.

**Corrections.**
- **C1 (the headline number).** The band inequality uses λ_max(**P_{L+ε/2}**), not λ_max(P_L).
  - The operative threshold at the ε = 0.4 actually used is **T_op(1.35) ≤ 527** (Schur), or ≤ 1596 with the PROVED chain alone.
  - "≤ 165 at L = 1.15" is the ε → 0 limit, and that limit costs a transition width ∝ 1/ε.
  - Still ≪ 7427, so the conclusion stands. Fix §0 item 2's table, §3 Consequence (a) and the §9 row "T_op(1.15) ≤ 165". §7 already
    uses 527 correctly.
- **C2.** §12's fallback "T_op(1.15) ≤ 380 … T − T_op ≥ 5900" uses P_{1.15}. The tails need P_{1.35}: chain 5.5375, T_op ≤ 1596,
  T − T_op = 4904. My recomputation shows η is unchanged (§1). Fix the numbers; the claim holds.
- **C3.** The value λ_max(P_{1.35}) ≤ 4.4293 used in x1_tails is **not recorded** in out/x1_schur_scan.jsonl. That file has no
  L = 1.35 row.
  - The value is valid: by monotonicity Schur(1.4) = 4.4071 ≥ λ_max(P_{1.35}), and I reproduce 4.42928 at M = 200.
  - Still, add the 1.35 row (Arb) to the scan file.
- **§3b.** X1's correction of P2's point 4(b) is right. The box is one test function, so A^C ≤ λ_max(P_L).
  - By hand, A^C(1.15) = 2.361, and 2.506/2.361 = 1.061 ✓.
- **§3(c).** The zero-free variant checks: Q ≥ pole + (1/2π)∫|ĝ|²[Ω − (1 − ψ²)comb_L − ψ²λ_max(P_{L′})].
  - Label: the symbol is Ψ_L, with the λ_max of P_{L′}; "Ψ_{L′}" in the memo should read Ψ_L.
  - ~~This is a genuine lowering of Zhu's T♯ inside his own framework.~~ **[Erratum 2026-10-31, REVIEW_X1_D13 §3.]** The
    operator-norm lever is **Liu's** (Thm B, App. B.4: (9617/10400)I ⪯ (7/2)I − P ⪯ (63183/10400)I at L = 17/16, i.e.
    ‖P_{17/16}‖ ≤ 2.5753), and possibly Yoshida 1992. Inside Zhu's framework it lowers T♯, and recording it there is still
    worthwhile. What may be new is the smooth-split form only (X1 §13.3 (a)–(d)). It is not a new lemma.

## 3. Item 3: class-restricted certificates (PASS)

**Method, checked on the L = 1.15, N = 128 record.**
- Rounding to D = **60** digits: E_norm = n·½·10⁻⁶⁰ = 3.2e−59, with G_rad 3.9e−88.
- c = 2.46881e−43 = 0.9·λ_min(mid).
- Telperion `psd` found A = LDLᵀ with all pivots > 0 (result file read).
- Then λ_min(G) ≥ c − E_norm − n·G_rad by Weyl ✓.
- Combined with (1 − ψ_S²) and η, this gives Q ≥ 2.4688e−43‖g‖² on V_128 ✓ (both parities: odd 1.0596e−39).
- Nit: the json records D = 60. The memo's note "default 120" refers to the switch, not to this run; make it consistent.

**Spot reproduction by my own code** (FLINT zeros at 400 bits, my spherical-Bessel Gram, mpmath eigsy at 110 digits):

| N | parity | λ_min (bb) | X1 |
|---|---|---|---|
| 64 | even | 2.94306e−34 | 2.94e−34 |
| 64 | odd | 2.93349e−31 | 2.93e−31 |
| 128 | even | **2.74312e−43** | 2.7431e−43 |
| 128 | odd | 1.17739e−39 | 1.1774e−39 |

Every value agrees. This is a midpoint reproduction (my Bessel radii were loose), so it is COMPUTED, not a second certificate.

**Trust.** The FLINT requirement is *lighter* than §12 says. Only the positions are load-bearing: each ball must contain a zero, and
the balls are disjoint. Completeness is not load-bearing, because zeros may be dropped.

**What it is not.** It is explicitly not POS(L), and the memo says so in §0 item 3, §4 and §12 ✓.

## 4. Item 4: calibration (PASS)

- W1 cert_witnesses.json:
  - witness_H_N64: L = 1.130664, N = 64, quotient −2.37636e−3, certified_indefinite True;
  - witness_EP5_N64: L = 1.495117, N = 64, quotient −8.74461e−6.
- These are the same L and the same degree-< 64 class as X1's ζ certificates there (2.1047e−33 and 1.2977e−42) ✓.
- The "banking" reading is correct: the pipeline rejects each fake at its input, because the fake has low off-line zeros.

## 5. Item 5: gaps (PARTIAL, agreed)

- The FLINT max gap 2.5949 < π/L on [651, 2·10⁴] is consistent with X0's 650.7.
- The kernel sign-point brackets are too coarse (3.406; 182 brackets ≥ π/L).
- I agree the gaps are not load-bearing for (i) or (iii).
- I add one point: they are not load-bearing for §7 level 1 either. A full matrix eigencomputation that resolves t ≤ T♯ needs no
  sampling constant, because local oversampling (zero density 0.7–1.1 against the Nyquist rate L/π = 0.37 on [T_op, T♯]) enters
  automatically through λ_min.
- They become load-bearing only in level 2(a).

## 6. For the compute decision (lead → user)

1. **Mathematics.** The level-1 reduction is sound.
   - The tail coupling of Zhu Thm 1.1 transfers: the zero sum over S ⊂ [0, T♯] and the weight on [0, T♯] are band-limited, so
     |j_n(x)| ≤ xⁿ/(2n+1)!! gives the decay, and the two-block bound (13) applies as in Zhu §4.
   - λ_min of the reduced form should track λ*(1.15) ~ 1e−43. The binding region is |t| ≲ T* ≈ 63, where the zero side is exact.
2. **Pilot first (recommended).**
   - Run the same pipeline end to end at **L = 1.0** first. There Zhu's reference is λ* ≈ 5.88e−30, and Liu holds a full-class
     certificate (per X1's CITED-READ; I did not read Liu).
   - Smaller T♯, ~45 digits, and likely a small fraction of the cost. It validates the minorant, the tail-coupling transfer and the
     verified Cholesky before 20–40 CPU-hours go into 1.15.
3. **Cost sensitivity.** N ≈ 2.8·10³ rests on the Schur bound λ_max(P_{1.35}) ≤ 4.43 (T_op ≈ 527).
   - With the PROVED chain bound alone, T_op ≈ 1596, so T♯ ≈ 3·10³ and N ≈ 4.7·10³. At N³ scaling that is about 5× the cost.
   - The Schur bound is ARB in X1's code, and my independent float run reproduces it. So it is cost-critical but not
     soundness-critical. X1's suggested tighter Schur weight is a cheap first step.
4. **Precision.**
   - A target of 1e−43 against O(1) entries needs ≥ 50 digits; 60 digits leaves about 15 digits of headroom. For comparison, Zhu's
     retracted L = 1.19 run used 70 digits at about 1e−48.
   - Compute ψ with the **exact** c_k, since I_k has a closed form. The tail bounds used a lower bound on I_k, and the identity
     φ_lm + ψ² ≡ 1 needs the exact K₁.
5. **Meaning.**
   - A success is a certified full-class window at L = 1.15. It would be the first past Liu's 17/16 and past H's certified crossing
     at 1.129493.
   - It is **banking**: it uses RH to 11 000, and H's off-line rows at height 1.18 lie below that.
   - It is not RH progress, and KT-WW1 (no inductive step) is untouched. Release outside the team is the user's call.

---

## 7. Not checked

- X1's x1_head_gram.py, x1_psd_prep.py, x1_gaps.py, x1_T2.py and x1_p2_dictionary.py were not run or read in full. I checked
  their outputs where §§1–4 say so.
- Liu was not read, and P2's memo was not read. The Telperion psd verb was not re-run.
- The §7 level-2 routes and the T1/PAR-1 reading in §9 were not checked.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
