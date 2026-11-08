# REVIEW_SYN2_WITNESSES: bb's verification of SYNTHESIS note 2's witnesses (i) and (ii′) (lane B1)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects.**
- CORE.md v18.3 (**4e1e852a**), SYNTHESIS note 2 (:108–121).
- review_1104/EXOTIC.md **d225b299**, §1 #2 (:75–112).
- next1104/esc1/GATE_ESC1.md **17d43f9f**, §1.1–1.2 (:33–86).
- Sources were read at source this session through the alphaXiv full text:
  - Brändén–Huh **1902.03719v8** (Def 2.1 p. 7; Example 2.3 p. 8; normalised form p. 9; Thm 2.10 p. 12; Thm 2.16 p. 16;
    Thm 2.25 p. 22; Example 2.27 p. 23; Thm 3.14 and Cor 3.16 p. 34).
  - Bost–Charles **2206.14242v2** (§0.3.2 (0.3.6)–(0.3.7) p. xi; §6.2.1–6.2.3, Prop 6.2.1, (6.2.7), Prop 6.2.2, Cor 6.2.3,
    pp. 89–91).
- bb's check: scratch directory/synth/bb_bh.py (23a9ac1a). sympy, exact.

## Verdict

- **(ii′) VERIFIED at source.**
- **(i) VERIFIED, with one required precision**: the claim depends on the normalisation (W-1).
- **(ii) is pending** the Arb certificate that the lead is producing.
- So SYNTHESIS note 2 is not yet promotable: CORE says "only when all three witnesses are bb-verified".

### (ii′) Bost–Charles: the derived (1, ∞) pairing is archimedean in every term. VERIFIED at source ✓

Read in 2206.14242v2:
- **p. 89 (§6.2.1).** "The first condition on D simply means that D is of the form: D = nP for some n ∈ ℤ."
- **p. 90, Prop 6.2.1.** ℤ ⊕ C^{bΔ}(V_ℂ)_{ℝ,Dir} → Z¹_c(Ṽ), (n, φ) ↦ n(P, g_Ṽ) + (0, φ), is an isomorphism.
- **p. 91.**
  - (6.2.7): (0, φ₁)·(0, φ₂) = −π⁻¹⟨φ₁, φ₂⟩_Dir.
  - Prop 6.2.2 (6.2.8)–(6.2.10): (P, g_Ṽ)·(nP, g) = n·d̂eg P*N̄_P Ṽ, and (0, φ)·(P, g_Ṽ) = 0, because ω(g_Ṽ) is supported on ∂V_ℂ.
  - Cor 6.2.3 (6.2.11):
    (n₁P, n₁g + φ₁)·(n₂P, n₂g + φ₂) = n₁n₂·d̂eg P*N̄_P Ṽ − π⁻¹⟨φ₁, φ₂⟩_Dir.
- **p. xi, (0.3.6).** d̂eg P*L̄ := log‖s‖_O⁻¹ for a generator s of the free rank-one ℤ-module. So over Spec ℤ the n₁n₂ coefficient is
  a capacitary (archimedean) norm, and there is no finite-place term.
- **These match GATE_ESC1 §1.1's quotations exactly.**
- **Thm A1's conclusion follows:** the pairing depends only on (V, O), its Dirichlet space and the capacitary norm. No prime of ℤ
  enters it.
- **Signature (1, ∞)** holds when d̂eg N̄_P > 0, which is Bost–Charles's pseudoconcavity, Def 6.3.3 / (6.3.3) p. 92.

**Wording for CORE:** replace "bb-checked against BC Cor 6.2.3 as quoted by esc1" with "bb-verified at source (2206.14242v2 §6.2,
pp. 89–91; (0.3.6) p. xi), over Spec ℤ". The scope "over Spec ℤ" matters: over O_K, d̂eg acquires the finite index term
log #(N/O_K s), which GATE_ESC1 §1.2 already notes.

### (i) Brändén–Huh: multiplicativity trivialises the Lorentzian / Hodge–Riemann condition. VERIFIED, with W-1

**What holds (bb re-derived, then checked exactly in sympy for primes {2, 3, 5, 7}, d = 2, 3, 4).**
- Index the variables by primes and the monomials w^α by n = Π p^{α_p}.
- With a completely multiplicative positive weight c_n, in Brändén–Huh's normalised (divided-power) form f = Σ c_n w^α/α! (p. 9),
  the multinomial theorem gives f = (1/d!)(Σ_p c_p w_p)^d.
- That is a pure power of a linear form. ∂^α f has a rank-1 Hessian, so it is trivially Lorentzian (Def 2.1; Thm 2.25), and the
  Hodge–Riemann statement (Thm 2.16) carries no information about c.
- Cor 3.16 (p. 34, not p. 4 as EXOTIC cites; p. 4 is the introduction's mention) gives the same conclusion: log c_n is linear in α,
  hence M-concave.

**W-1 (required precision): the statement holds only in the divided-power normalisation.**
- The Euler-product generating form Σ_{Ω(n)=d} c_n w^α, the degree-d part of Π_p(1 − c_p w_p)⁻¹, is h_d(c_p w_p), the complete
  homogeneous symmetric polynomial in y_p = c_p w_p. It is not a power of a linear form.
- But by Thm 2.10 (p. 12: f(Av) stays Lorentzian for any nonnegative A, applied with diag(c) and diag(1/c)), its Lorentzian status
  is that of the universal h_d for every positive weight.
- **h_d is NOT Lorentzian for d ≥ 2 and n ≥ 2** (bb PROVED and COMPUTED):
  - Hess(∂₁^{d−2}h_d) has the 2×2 block [[d!, (d−1)!], [(d−1)!, 2(d−2)!]].
  - Its determinant is (d−2)!(d−1)!(d+1) > 0, so it is positive definite with two positive eigenvalues.
  - sympy: 4 positive eigenvalues at y = 1 for d = 2, 3, 4 with 4 primes.
  - This is consistent with BH Example 2.3 (d = 2: a₁²/4 ≥ a₀a₂ fails) and with Example 2.27 (it is the NORMALISED Schur
    polynomial N(h_d) = (Σy)^d/d! that is Lorentzian).
- **Either way, the condition is decided by a universal form, independent of the weights.** It is vacuously satisfied (divided
  powers) or vacuously failed (Euler-product form). The witness's conclusion stands, but the CORE text must name the normalisation.
- **Suggested CORE wording:** "(i) Trivialised by multiplicativity: on prime-indexed forms with a completely multiplicative positive
  weight, the generating form is a positive diagonal rescaling of a universal form: in Brändén–Huh's normalised (divided-power) form
  a pure power of a linear form (Lorentzian for every weight); in the Euler-product form the complete homogeneous h_d (Lorentzian for
  no weight). The Lorentzian / Hodge–Riemann condition is therefore weight-blind (Brändén–Huh Thm 2.10; review_1104/EXOTIC.md #2;
  bb-verified, REVIEW_SYN2_WITNESSES)."

### (ii) Suzuki K_θ, g₂ < 0 below log 2: pending

Not reviewed yet; it is waiting for the lead's Arb run (laneB/b1/, which does not exist at the time of writing). Once it arrives,
bb will check:
- the kernel definition against Suzuki 1907.07302 (1.1)–(1.13) at source;
- the certificate itself, with the interval enclosure strictly below 0 on a stated sub-interval of (0, log 2);
- which "Γ-part" is meant;
- that λ_θ(n) ≥ 0 is the Euler-product side, as in EXOTIC #1.

## Required edits before promotion

1. **W-1:** restate witness (i) with the normalisation, as suggested above.
2. **(ii′):** change the label to "bb-verified at source … over Spec ℤ".
3. **(ii):** bb's verification is required before promotion.
4. **Nit:** EXOTIC #2's Cor 3.16 page citation should be p. 34.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Addendum (2026-11-05): witness (ii), Suzuki K_θ. VERIFIED; the certificate holds, with one required attribution fix (W-2)

**Objects.**
- laneB/b1: MEMO **494a75a1**; PREREG **89e1fbed**; certify_g2.py **5dc4e3a8**; certify_g2_U100000.json **e472d117**;
  certify_g2_U20000.json **c3e6a630**; probe b5d97117; run logs 293606f7 / cc4a3e02.
- Timing ✓: PREREG 18:10:08 < probe 18:11:10 < script 18:11:25 < U=2e4 run 18:11:41 < U=1e5 run 18:12:52 < MEMO 18:13:54.
  - Nit: the script was edited after the U=400 probe, and the probe's version was not kept. The runs of record postdate 5dc4e3a8.

**The Laplace representation ✓, checked at source** (1907.07302v2, read this session):
- p. 1 defines ξ, and p. 3 defines γ(s) = 2⁻¹s(s−1)π^{−s/2}Γ(s/2), (1.10)–(1.13) and Thm 1.2.
- p. 7, proof of (K-ii)/(K-iii): exp(−2θγ′/γ(s)) = π^θ exp(−θψ(s/2+1))·exp(−2θ/(s−1)). This equals the memo's F by ψ(w+1) = ψ(w) + 1/w.
- **Region.** (3.5) needs Im z > −1/2 and (3.12) needs Re(s−1) > 0, so (1.12) is a Laplace transform of h = g_θ e^{x/2} on Re s > 1.
  Then s = 1/2 − iz gives e^{izx} = e^{(1/2−s)x} ✓, and the line Re s = 3/2 is inside the region.
- F ∈ L¹ on the line (|F| ≪ |t|^{−2}) and g_θ is continuous, so the inversion holds pointwise ✓.

**The tail bound ✓.**
- DLMF **5.9.15** is verified on dlmf.nist.gov: ψ(z) = ln z − 1/(2z) − 2∫₀^∞ t dt/((t²+z²)(e^{2πt}−1)), for Re z > 0.
- |t² + w²| ≥ Im(w²) = 2ab ✓, and ∫ t/(e^{2πt} − 1) = 1/24 ✓. With a = 3/4, 24ab = 9|t| ✓.
- Both exp(−2θ/s) and exp(−2θ/(s−1)) have modulus ≤ 1 at c = 3/2 ✓. So the tail of h is ≤ 4πE_U e^{cx}/U ✓.
- In the code, the tail is added as a radius to h before multiplying by e^{−x/2} ✓; the holomorphy guard (Re s > 1 on every ball) ✓;
  Schwarz reflection ✓.

**bb's independent reproduction.**
- **(a) Arb**, a different line Re s = 2, using Suzuki's own form of F and bb's own tail bound with a = 2 (scratch directory/synth/bb_g2_c2.py
  31425e8b, U = 4·10⁴, prec 96, out 3d90e1e6). All balls overlap the lead's:
  - g₂(3/5) ∈ [−1.417471, −1.415926];
  - g₂(13/20) ∈ [−2.220354, −2.218688];
  - g₂(1) ∈ [−5.931926, −5.929110];
  - g₂(1/2) ∈ [0.250784, 0.252114];
  - g₂(−1/2) ∋ 0.
- **(b) Suzuki §4's Bessel series** (bb_g2_bessel.py 2c14ca1d; COMPUTED; exact A_n by recurrence; N = 30/60/90 agree to 12 digits).
  π²·g^90 = 0.2514487, −1.4166987, −2.2195206, −5.9305178, each **inside** the lead's U = 10⁵ ball.
  - Source nit: Suzuki's §4 g^N omits the factor π^θ that (3.13) carries.
- **Corollary ✓.**
  - By (1.13) with g = 0 on x < 0, K₂ = λ₂(1)g₂ = g₂ on [0, log 2).
  - λ_θ(n) ≥ 0, since exp(−2θζ′/ζ) = exp(2θΣΛ(n)n^{−s}).
  - Hence K₂(3/5) < 0 and K₂(13/20) < 0: CERTIFIED (lead), reproduced by bb.

**W-2 (required): the sign is lost through the POLE factor exp(−2θ/(s−1)), not through the Γ-part.**
- **bb CERTIFIED** (bb_g2_gammaonly.py 3b564908, out bb_g2_gammaonly_U40000.out; same Arb pipeline without exp(−2θ/(s−1))): the
  Γ(s/2+1)-part alone, the inverse Laplace of π²exp(−2ψ(s/2+1)) times e^{−x/2}, is POSITIVE at the same points:
  - [9.440009, 9.441555] at 3/5;
  - [9.455177, 9.456843] at 13/20;
  - [8.338291, 8.341108] at 1;
  - the control at −1/2 contains 0.
- **COMPUTED** (bb_g2_parts.py 0525b824): the Bessel series agrees, giving 9.4408 / 9.4560 / 8.3397, and it stays positive on
  {0.3, 0.5, 0.6, 0.65, 1, 1.5}.
- **So the negativity of K₂ before log 2 comes from the (s−1) in γ(s), i.e. ζ's pole at s = 1.** That is the factor Weil's explicit
  formula books as the POLE term, not the local factor at ∞.
- **What has to change in CORE.**
  - "Turns negative before log 2 through its Γ-part" is wrong.
  - "Destroyed at the archimedean place" is right only in Suzuki's own sense of "archimedean part", which is all of γ(s), including
    s(s−1).
- **Suggested CORE wording for (ii):** "Destroyed by the completion: Suzuki's kernel K_θ has Euler-product coefficients λ_θ(n) ≥ 0, but
  for θ = 2 it is negative before log 2 (K₂(3/5), K₂(13/20) < 0, CERTIFIED, laneB/b1, bb-reproduced on a second contour). The sign is
  lost through the factor exp(−2θ/(s−1)) of γ(s), i.e. ζ's pole at s = 1; the Γ(s/2+1)-part alone stays positive there (bb
  CERTIFIED). Bost–Charles's derived (1, ∞) pairing is archimedean in every term (GATE_ESC1 Thm A1; bb-verified at source, over
  Spec ℤ)."
- **The note's heading** "(ii) Destroyed at the archimedean place" should then read something like "(ii) Destroyed by the completion
  (the pole factor, or the archimedean place)". Its refutation clause ("survives the archimedean factor") should be adjusted to match.
  This is the lead's and the user's call.

**Status of SYNTHESIS note 2's witnesses: all three are now bb-verified**, subject to the wording edits W-1 (normalisation in (i))
and W-2 (pole, not Γ, in (ii)). Promotion is the user's call.

AI review by bb, NOT an operator read-back.

## Addendum 2 (2026-11-05): witness (iii), DYSON #1, the kernel PF orders. VERIFIED. This also corrects bb's witness count

**Correction.** Addendum 1 said "all three witnesses are now bb-verified". That was wrong. bb's batch review (REVIEW_NEXT1104_BATCH
:113) names the three witnesses as **EXOTIC #2 (i), EXOTIC #1 (ii) and DYSON #1 (iii)**. GATE_ESC1 A1 is an additional (ii)
witness. The lead's B1 brief swapped A1 for DYSON #1, and bb did not catch it. DYSON #1 is verified below, so the count is now
right.

**Objects.**
- review_1104/DYSON.md **20e72504**, §1 #1 (:28–83).
- next1104/cal/MEMO.md **5910cef5** (§0 verdict, §3 table, §3.1, §4.2).
- Sra **2611.02944v1**, read at source this session (alphaXiv full text):
  - abstract, Thm 1.1, Thm 1.2 (pp. 1–2);
  - Thm 3.4 (p. 10);
  - Prop A.1 (p. 16);
  - (C.28)–(C.29) (p. 31);
  - Thm C.11 and Cor C.12 (p. 33);
  - C.11.4 (p. 37).

**At source ✓.**
- **The two densities.** Θ and Λ have Laplace transforms 1/ξ(½+√s) and 1/Ξ. They are strictly log-concave (PF₂) using zeros only
  through height 100, and PF_{k*} with k* = 1 810 540 931 075 using the verification to 3 000 175 332 800 (Thm 1.2, (C.28)–(C.29)).
- **The sufficient direction (Thm 3.4).** PF_m follows from n verified real exponential factors with n ≥ 2m and
  ½(n − 2m + 1) ≥ √((m−1)(n−m+1)), i.e. n ≈ (4+2√2)m zeros (C.11.4).
- **The necessary direction (Thm C.11).** Λ ∉ PF_{d_Λ+1}, where d_Λ = N₀(Γ−) + max(0, r_Λ − μ_Λ + 1).
- **Cor C.12.** f ∈ PF_k and N(Y) ≤ k + 1 imply β = ½ for every zero with 0 < γ ≤ Y.
- **Prop A.1 (vii)–(viii).** RH ⟺ Θ ∈ PF_∞ ⟺ Λ ∈ PF_∞.
- **So each finite PF order is a sign** (total positivity) whose strength is zero verification at an index scale. Order k forces
  only the first k + 1 zeros onto the line, and it is itself implied by O(k) verified zeros. It is "blind beyond the k-th zero" up to
  that constant, and at order ∞ it is RH. This is exactly CORE (iii)'s parenthetical: "a sign, but blind beyond the k-th zero:
  Sra C.11".

**Calibration ✓.**
- next1104/cal's CERTIFIED cells show the first failing order is exactly d_F + 1 on every fake, with the three-rung signature
  d/d+1/d+2:
  - EP5: 7/8/9;
  - weng:0.5: 2/3/4;
  - weng:0.8: 3/4/5;
  - G: 0/1;
  - DH: 43/44/45 at x = 18, 20, 22.
- The controls ζ, χ₅ and Weng pass every computed cell.
- **bb's own spot-checks** (REVIEW_NEXT1104_BATCH, Part B delta):
  - d_DH = 43, by bb's own argument-principle count (winding 43.0000) and 43 sign changes;
  - M₄₄(20) < 0, reproduced from bb's own model at 1400 digits.

**DYSON #1's own errors, now corrected on record (DYSON.md is not amended).**
- "Λ_DH ∉ PF_{≈30}" (index 29) is a miscount. The correct value is 44.
- Its "order-k test sensitive only when k ≳ πγ/(4|δ|)" is the exchange rate of the **coefficient** family (Liu–Mao), not of the PF
  family. That family is blind at every computable order (cal (ii), CERTIFIED: DH, EP5 and both Weng counterfeits pass all 15
  levels).
- CORE's (iii) uses only the PF-order clause and cites Sra C.11 and next1104/cal, so neither error reaches CORE.

**Wording (recommended, not required).** For "blind beyond the k-th zero", use: "order k forces only the first k + 1 zeros onto the
line (Sra Cor C.12) and is implied by O(k) verified zeros (Sra Thm 3.4); on the calibration zoo the first failing order is exactly the
index of the first off-line pair (next1104/cal, CERTIFIED cells)".

**The other objects listed in (iii)** (Fourier interpolation nodes, the Farey eigenvalue 1, RZ determinantal representations) are
EXOTIC #3–#5. They are examples, not designated witnesses, and remain scout readings (CITED-READ by the scout, unaudited). If they stay
in the CORE text, label them so.

**Status (corrected).** SYNTHESIS note 2's three designated witnesses are all bb-verified, subject to W-1 (normalisation in (i)) and
W-2 (pole, not Γ, in (ii)):
- (i) EXOTIC #2;
- (ii) EXOTIC #1, now CERTIFIED in laneB/b1;
- (iii) DYSON #1 / Sra / cal.

(ii′) GATE_ESC1 A1 is additionally verified at source. Promotion is the user's call.

AI review by bb, NOT an operator read-back.
