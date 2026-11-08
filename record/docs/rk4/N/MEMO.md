# RK-4 track N: non-majorant detectors (averaged, counting and large-value detectors) paired with RK window positivity

Agent N, 2026-11-07. Same-session AI work. Unreviewed: bb to check. NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH, and nothing here excludes any zero.**

**STATUS: Part I complete. Part II (§6) was stopped as a CANDIDATE. bb has ruled (REVIEW_RK4_PHASE_I.md fcf1b706, Ruling 2) that it
is NOT a candidate in the KT sense. It is recorded as CONDITIONAL on A′ (an RH-strength far field plus a rightmost zero), restricted
class, unaudited at long L; DH exponent via one MVT; no reach (KT13).**

**Revision 1 (after bb's Ruling 2; pre-edit copy MEMO_f171aa45.md).**
- §0 item 6, §6, §8 and §9 now carry bb's wording.
- KT-RK4 6c (PLAN_II 151c8556) is applied: a conditional result is compared with the classical consequences of its own hypothesis.
- The density-hypothesis threshold is now read at source (TTY 2501.16779 :1660–1661: Bourgain, A(σ) ≤ 2 for all σ > 25/32). So
  for σ > 25/32 the restricted count is implied by the unconditional one.
- No number changed. No new proof or run.

**Revision 2 (bb n-N1, REVIEW_RK4_PHASE_I 51bf1199; pre-edit copy MEMO_43576acc.md).** The record sentence's "[outcome]" is filled with
Ruling 2's wording. Nothing else changed.

Binding: rk4/RULES.md 98de8c73; rk4/PLAN.md v1.1 0b7f782a (KT-RK4 DRAFT §4); N/PREREG_LEAD.md 46a11e2a and
N/PREREG_LEAD_AMEND.md 56783fc5 (not edited); **N/PREREG.md d20c0939** (10:09:49; md5 sent to the lead before any proof write-up or
deciding run); CORE.md 066f9c35 (v18.4); KT_INDEX.md 9859ad51.
Inputs: rk3/S/MEMO.md 56bca47c; rk3/H/MEMO.md 59543d19; rk2/A/MEMO.md f90f81c4; dq1/W1/W1C_memo.md c810a8ca; lv1/L0/baseline.md
dd260879; lv1/gates/gate0.md 24b6058f; rk4/REVIEW_RK4_PLAN_KT.md.
Sources read at source this session (CITED-READ):
- TTY 2501.16779, Theorem 31 and its proof, lv1/L0/papers/2501.16779.txt :924–935.
- Matomäki–Radziwiłł 1501.04585v4, §4 p. 15: Lemma 6 (continuous mean value) and Lemma 7 (discrete mean value for well-spaced
  points with general coefficients, citing [IK04, Thm 9.4]), and the k!-diagonal computation in Lemma 8's proof, p. 16.
- Maynard–Pratt 2206.11729, Theorem 1, Theorem 4, Corollary 5, Definitions 8–9, lv1/L0/papers/2206.11729.txt :70–130, :290–315.
- BDV (DMV systems), wall9/P/out/refs/BDV.txt :20–67.

Labels: PROVED (argued here, unaudited) · CITED-READ · CITED-RECORD (file:line) · CERTIFIED (python-flint 0.9.0 Arb, both ends of
every deciding inequality) · COMPUTED (float, uncertified) · FROM MEMORY (never load-bearing) · CONDITIONAL (§6; restricted, unaudited at long L).
Frame (KT 0a): every inequality here is in frame (A), the window frame. No σ > 1 kernel is used.

---

## 0. One screen

1. **Verdict (Part I): no exclusion, and no unconditional density statement.**
   - Every non-majorant detector family examined either reduces to single-height detection (𝒟_lin) or counts only
     W1C-A′-isolated zeros (𝒟_LV).
   - At polylog windows the count is T^{3/2−σ+o(1)}: weaker than Ingham at every σ ∈ (½, 1), and stronger than H0's on-record
     baseline T^{1−(σ−½)/2+o(1)}.
   - Pairing with RK certified positivity adds nothing.
2. **Theorem N1 (PROVED; V1 CERTIFIED): averaged window positivity is blind to β.**
   - For every compactly supported BV φ and EVERY zero ρ (on or off the line): ∫_ℝ ĥ_{t,φ}(ρ) dt = 2π‖φ‖².
   - For a height average μ ≥ 0 with supp μ̂ ⊂ [−1/H, 1/H], an off-line pair differs from two on-line zeros by at most a
     2(cosh(η/H) − 1) fraction.
   - Corollary: a positive combination of window forms is negative only if one of them is (N1b). So family averaging can only
     lose β-information.
3. **Proposition N2 (PROVED): certified positivity is redundant in counting.**
   - Theorem C_T's only arithmetic input is |c(n)| ≤ Λ(n), and that is already a hypothesis of every counting chain.
   - C_T holds for every phase pattern, so it cannot separate ζ from the aligned counterfeit, which is exactly the pattern a
     count must rule out.
   - Detection lives at L ≥ L_det > L_cert, where C_T is silent (H0 Theorem G_T: gap ≥ 0.707).
4. **Theorem N3 (PROVED from CITED-READ MR Lemma 7 and CITED-RECORD W1C Prop. 2.1/§2.3): the window large-value law.**
   - Let W ⊂ [T, 2T] be the heights of A′-isolated zeros at displacement η, and let N = e^{2L} ≥ N₁(T) := (32 Ξ̄(1, 2T))^{1/η}.
   - Then, with k = ⌊log T / log N⌋,
     |W| ≤ T^{o(1)} (T + N^k) · k! · (C η² log²N · N^{−2η})^k.
   - Polylog windows (L = L₁): |W| ≤ T^{1−η+o(1)} = T^{3/2−σ+o(1)} (P3 HIT). The loss against T^{2(1−σ)} is exactly the Gaussian
     k! ≈ T^η (P3-cap, PROVED as a method cap).
5. **P4 (chain statement): HIT.** Detection is proved only under (Iso)/A′, so no count of all zeros with β ≥ σ follows from any
   window chain.
6. **Part II (§6): CONDITIONAL and restricted (bb Ruling 2). It was stopped as a candidate; bb ruled it harmless.**
   - Theorem N3 at long windows (N = T^{1/k}, k fixed) gives #(A′-isolated zeros, γ ∈ [T, 2T], β = σ) ≤ T^{2(1−σ)+o(1)}. This is
     the density-hypothesis exponent for a restricted class.
   - The A′ class is not contained in Maynard–Pratt's half-isolated class (Definitions 8–9, read at source), and MP's Theorem 1
     is conditional on Hypothesis F.
   - By the binding decision rule (PREREG P5) it was a CANDIDATE, and I stopped it. bb's Ruling 2 (fcf1b706): A′ plus a rightmost
     zero is an RH-strength configuration. Under it, every counted zero is detected at L = ½ log T, and one MVT at length T gives the
     DH exponent (the standard large-values principle). So it is not a candidate under KT 6c.
   - A remark for bb (PROVED, trivial): all A′-isolated zeros lie on one vertical line, and their existence forces ζ ≠ 0 for
     Re s > β₀. So the class is a one-line, rightmost-zero configuration of Hypothesis-F type.
7. **Controls.**
   - V1 PASS. Relative difference ≤ 6.8e−9 (sinh) and 8.7e−10 (cosh), certified.
   - C1 PASS: 37 DH coefficient violations for n ≤ 100, matching rk3/H FC-1.
   - C2 is a PARTIAL MISS on its sub-prediction. Box resolution leaves 20 certified DH zeros, not 1, that could pass A′'s
     displacement clause. Its FAIL condition did not occur: every certified DH zero is refused at the coefficient input.
   - C3 PASS, 6/6. No phantom counts of ζ below 3·10¹². Certified max D/V_det is 0.049–0.076, against the trivial bound
     Σ|b_n| = 2.3–53 × V_det, so the test has teeth.
   - C4 PASS: Λ̄(1) = 2.760366 and Λ̄(2) = 9.565463, as on record.
8. **Cost.** About 0.06 CPU-h: C3 2.2 min on 3 workers, V1 6 s, the rest under 1 s. Outputs 112 KB. Disk 44 GB free.
   No process is left running.

---

## 1. Objects (PREREG §0)

- **The form.** W_t(φ) := Q(φe^{it·}), with φ ∈ BV and supp φ ⊂ [−L, L] (rk3/H §1, Lemma H1).
- **Zero side.** W_t(φ) = Σ_ρ m_ρ ĥ_{t,φ}(ρ), where ĥ_{t,φ}(ρ) = φ̂(w − iη)·conj φ̂(w + iη) for ρ = ½ + η + iγ and w = γ − t
  (rk3/H :89–102 conventions).
- **Prime side.** W_t(φ) = POLE_t + ARCH_t − D_φ(t), where for real φ
  D_φ(t) = Σ_{n ≤ e^{2L}} Λ(n) n^{−1/2} · 2cos(t log n) · C_φ(log n), with C_φ(u) = ∫φ(v)φ(v + u)dv.
- **Detector.** φ = 2 sinh(ηv)·1_{[−L,L]}, i.e. W1C's g = −2 sinh(ηv)e^{−iγ₀v} up to a unimodular factor. Put x = ηL. Then:
  - C_φ(u) = 4[sinh(η(2L − u))/(2η) − (2L − u)cosh(ηu)/2] for 0 ≤ u ≤ 2L (PROVED, direct integration);
  - ‖φ‖² = 4(sinh 2x/(2η) − L) ≤ e^{2x}/η.
- **Zero class Z_{A′}(η).** These are the zeros satisfying W1C Theorem A′ (CITED-RECORD W1C :15, :50):
  - every other off-line zero (full symmetric multiset) has displacement ≤ η and height distance ≥ 1;
  - S_far ≤ (0.228 − 16η²/γ₀²)/(16.01η²);
  - γ₀ ≥ 14.

## 2. Theorem N1: averaged positivity is blind (P1)

**Theorem N1 (PROVED).** Let φ be BV with compact support. For every zero ρ = ½ + η + iγ (|η| < ½, any multiplicity):
∫_ℝ ĥ_{t,φ}(ρ) dt = 2π‖φ‖².
- *Proof.* φ̂(w − iη) is the Fourier transform of φe^{−η·}, and φ̂(w + iη) that of φe^{η·}. Both are bounded and O(1/|w|) (BV), so
  the product is integrable. By Parseval, ∫ φ̂(w − iη) conj φ̂(w + iη) dw = 2π ∫ φe^{−ηv}·φe^{ηv} dv = 2π‖φ‖². ∎
- **N1′ (finite window, PROVED).** Let V_± = Var(φe^{±η·}) and d = dist(γ, {T, 2T}). Then
  ∫_T^{2T} ĥ_{t,φ}(ρ) dt = 2π‖φ‖²·1[γ ∈ (T, 2T)] + E_ρ, with |E_ρ| ≤ 2V₊V₋/d.
  - The bound uses |φ̂(w ∓ iη)| ≤ V_∓/|w| on the two tails.
  - On-line and off-line zeros obey the same bound.
  - So ∫_T^{2T} W_t(φ) dt is 2π‖φ‖² times the Riemann–von Mangoldt count, up to boundary terms. It is blind to every β.
- **N1″ (band-limited averages, PROVED).**
  - Write c_η(u) := e^{−ηu}C_φ(u). Then ĥ_{t,φ}(ρ) = ∫ c_η(u)e^{−i(γ−t)u} du.
  - For μ ≥ 0 with μ̂ supported in [−1/H, 1/H], the pair {ρ, 1 − ρ̄} contributes ∫ 2cosh(ηu)C_φ(u)e^{−iγu}μ̂(−u) du. Two on-line
    zeros at γ contribute the same integral with cosh replaced by 1.
  - The difference is at most 2(cosh(η/H) − 1)∫|C_φ||μ̂|. A height average of width H ≫ 1 sees an off-line pair only at relative
    order η²/H².
- **N1b (PROVED, trivial).** If Σ_j w_j W_{t_j}(φ_j) < 0 with w_j ≥ 0, then some W_{t_j}(φ_j) < 0. So every 𝒟_lin certificate is
  dominated by a single-height certificate. rk3/H's race (gap ≥ 0.707) and rk3/S's Theorem B0 therefore bound 𝒟_lin as well.
- **V1 (CERTIFIED; out/v1.json 64cd27c4).**
  - Setting: φ = sinh(0.3v) and cosh(0.3v) on [−2, 2].
  - Closed form: F(w) = ¼[2SE − s(S² + E²)], with S = 2 sin(wL)/w and E = 2 sinh((2η + iw)L)/(2η + iw).
  - Numerics: acb.integral on unit cells of [−2·10⁴, 2·10⁴]. The non-oscillating tails are exact (logs). The oscillating tails are
    bounded by 2|c|/(2L·W²) per side.
  - Result: 3.2406717 ± 5.8e−8 against 2π‖φ‖² = 3.24067174 (relative ≤ 6.8e−9), and 28.3734130 ± 6.0e−8 against 28.37341296
    (relative ≤ 8.7e−10). **PASS** (≤ 1e−8).

**Reading.** Averaging over a family of heights is the natural non-majorant "mollification" of window positivity. It sees exactly
N(T), as Riemann–von Mangoldt does. Off-line information lives only at height resolution O(1), which is single-height detection.
This is (W) and KT29 in window form: averaged positivity is a count, and a count never sees where a zero is.

## 3. Proposition N2: pairing with certified positivity is redundant (P2)

**Proposition N2 (PROVED).**
- Theorem C_T (rk3/H :124–128) is proved from Lemmas H1–H4. Its only arithmetic input is |c_t(n)| ≤ Λ(n) on prime powers (H4,
  :119–122). Every counting chain below already assumes that bound: it is the coefficient-size input of the mean value theorem.
- C_T holds for every c ∈ C_T, so it is the same statement for ζ and for the aligned counterfeit c ≡ Λ.
- A count must bound how often D_φ(t) is large. For the aligned counterfeit, D_φ is large at every t (rk3/H Theorem O_T). So no
  bound on that frequency can follow from a statement the counterfeit satisfies.
- Detection uses windows L ≥ L_det(η, T). There, H0 Theorem G_T gives L_det − L_cert ≥ 0.707, so the primes in
  (e^{2L_cert}, e^{2L_det}] are untouched by C_T. ∎
- **Reverse direction.** C_T bounds Σ_ρ ĥ from BELOW. On-line zeros contribute ≥ 0, so a lower bound constrains no off-line count.
  This is (W): tools give upper bounds, and RH needs a lower bound on near-coincidences.

## 4. Theorem N3: the window large-value law (P3)

**Lemma N3.1 (quantitative detection; PROVED from CITED-RECORD W1C Prop. 2.1 and §2.3).**
- Let ρ₀ ∈ Z_{A′}(η) with γ₀ ∈ [T, 2T], and let x = ηL satisfy e^{2x} ≥ 32 Ξ̄(1, 2T), where Ξ̄(a, γ) is W1C Lemma 3.3's
  1/δ + δ/e + ½ log(γ/2π) + 1/γ with a = ½ + δ. Then:
  (a) Q(g) ≤ Q_up := η^{−2}[−2(sinh 2x − 2x)² + 16 cosh²x·Ξ̄ + 8η²e^{4x}/γ₀² + 32η² cosh²(2x)·S_far] ≤ −0.1199 e^{4x}/η²;
  (b) D_φ(γ₀) ≥ V_det := −Q_up + Ω(0)‖φ‖² − |POLE|_up.
- *Proof of (a).* W1C Prop. 2.1 at a = 1, with A′'s far-field term (W1C §2.3: the pair bound 32 cosh²(2x)/u² summed). Then:
  - x ≥ ½ log(32·2.65) > 2, so θ(x)² ≥ 0.7278 (W1C Lemma 1.4, CERTIFIED there), and −2(sinh 2x − 2x)² ≤ −0.3639 e^{4x};
  - 16 cosh²x·Ξ̄ ≤ 4(1 + e^{−4})² e^{2x}·Ξ̄ ≤ 0.1300 e^{4x};
  - with cosh²(2x) ≤ 0.25007 e^{4x} (W1C §2.3) and S_far at its budget, the far term is ≤ 0.11396 e^{4x} − 7.997 η²e^{4x}/γ₀². That
    absorbs the mirror term 8η²e^{4x}/γ₀².
  - The sum is ≤ −0.1199 e^{4x}/η².
- *Proof of (b).* Use the prime-side identity D = POLE + ARCH − Q at g. Bound ARCH ≥ Ω(0)‖φ‖², since Ω is increasing in |t|
  (CITED-RECORD Y1 (C4)), with Ω(0) = ψ(¼) − log π. Bound |POLE| by rk3/H Lemma H2 with κ = 8 sinh x/‖φ‖. ∎
- Since Ω(0)‖φ‖² = O(e^{2x}/η) and POLE = O(e^{L}/T²), (b) gives D_φ(γ₀) ≥ e^{4x}/(10η²) for T ≥ T₀.

**Theorem N3 (PROVED).**
- **Statement.** Let W := {γ₀ ∈ [T, 2T] : ρ₀ ∈ Z_{A′}(η)}, N = e^{2L} ≥ N₁(T) := (32 Ξ̄(1, 2T))^{1/η}, and k = ⌊log T/log N⌋ ≥ 1.
  Then |W| ≤ T^{o(1)}·(T + N^k)·k!·(800(1 + o(1))η² log²N · N^{−2η})^k.
- *Proof.*
  1. **W is 1-separated.** Every element is an off-line zero, and A′ puts every other off-line zero at height distance ≥ 1.
  2. **Remove prime powers.** Write D_φ = D_pr + D_pp. Then |D_pp| ≤ 2‖φ‖² Σ_{p ≤ √N} log p·Σ_{j≥2} p^{−j/2} ≪ ‖φ‖² L, and
     ‖φ‖² L/V_det ≪ η L e^{−2x} → 0. So D_pr(γ₀) ≥ V_det/2 for T ≥ T₀.
  3. **The k-th power.** D_pr = Re P(t) with P(t) = Σ_{p ≤ N} x_p p^{−it}, x_p = 2 log p·p^{−1/2}·C_φ(log p), and |x_p| ≤ 2 log p·
     p^{−1/2}‖φ‖² (|C_φ| ≤ C_φ(0) = ‖φ‖²).
     - P^k = Σ_m y_m m^{−it} has length ≤ N^k ≤ T.
     - Σ_m |y_m|² ≤ k!(Σ_p |x_p|²)^k: an m that is a product of k primes has at most k! ordered factorisations. Apply Cauchy–Schwarz
       over them; this is MR Lemma 8's computation, CITED-READ p. 16.
     - Σ_p |x_p|² ≤ 4‖φ‖⁴ Σ_{p≤N} log²p/p ≤ 2(1 + o(1))‖φ‖⁴ log²N (Mertens; classical).
  4. **The mean value theorem.** By MR Lemma 7 (CITED-READ; [IK04 Thm 9.4]):
     |W|(V_det/2)^{2k} ≤ Σ_{t∈W} |P(t)|^{2k} ≪ (T + N^k) log(2N^k)·k!·(2(1 + o(1))‖φ‖⁴ log²N)^k.
  5. **Conclude.** Use ‖φ‖⁴/V_det² ≤ (e^{2x}/η)²·100η⁴/e^{8x} = 100η²e^{−4x} = 100η²N^{−2η}. ∎
- **Polylog windows (P3).**
  - At N = N₁(T): log N = η^{−1} log log T + O(1/η), and k ≤ η log T/log log T.
  - So k log k + 2k log log N + O(k) ≤ η log T·(1 + O(log log log T/log log T)), and N^{−2ηk} ≤ T^{−2η}N^{2η}.
  - Hence **|W| ≤ T^{1−η+o(1)} = T^{3/2−σ+o(1)}** (σ = ½ + η).
  - **Comparisons (PROVED, exact algebra).**
    - Against H0 Theorem E_T's proved T^{1−η/2+o(1)} (the baseline, PREREG_LEAD_AMEND item 1): better by η/2 in the exponent.
      This route is H0's "MVT route", now with the MVT CITED-READ, not FROM MEMORY.
    - Against Ingham 3(1−σ)/(2−σ): (3/2 − σ) − 3(1−σ)/(2−σ) = σ(σ − ½)/(2 − σ) > 0 on (½, 1). Weaker everywhere, hence weaker than
      Huxley, Guth–Maynard and the record's 39/17.
- **P3-cap (PROVED; a cap on the method).**
  - Suppose an argument uses only the moment bounds M_k := C(T + N^k)k!(Σ|x_p|²)^k for k ≤ K = ⌊log T/log N⌋ and Markov.
  - Then it cannot beat min_{k≤K} M_k/V^{2k}. The function f = V·1_E with |E| = min_k M_k/V^{2k} satisfies every one of those moment
    bounds.
  - The diagonal k!(Σ|x_p|²)^k is the true 2k-th moment of the random model Σ x_p e^{iθ_p}, up to 1 + O(k²/π(N)), so the k! is not
    an artefact of the bound.
  - At polylog N, K! = T^{η+o(1)}. The polylog window law is therefore capped at T^{1−η+o(1)} by its own inputs.
  - This is (Phase) (CORE v18.4) in window form: a D-agnostic large-value route stays at mean-value level.

## 5. P4: no unconditional count

- Detection (Lemma N3.1) needs A′. Without it, other off-line zeros contribute through the far field:
  - a zero with η_ρ > η at height distance u adds ≍ e^{2(η+η_ρ)L}/u² against the target ≍ e^{4ηL};
  - zeros within distance < 1 are not controlled at all (W1C-B2, the cluster law, is SKETCH; W1C :21, :82).
- So no window chain on record counts Z_all(σ). Read as a statement about the chain: **P4 HIT.** It is not a theorem about all
  arguments.
- This is exactly Maynard–Pratt's obstruction ("bows" of zeros, MP §8, CITED-SECOND via lv1/L0 :135).

## 6. Part II: long windows. CONDITIONAL, restricted, unaudited at long L (bb Ruling 2)

**bb's ruling (REVIEW_RK4_PHASE_I.md fcf1b706, Ruling 2; recorded as given).**
- Not a candidate in the KT sense. Record it as: "CONDITIONAL on A′ (RH-strength far field and rightmost), restricted class,
  unaudited at long L; DH exponent via one MVT; no reach (KT13)."
- **KT 6c (PLAN_II 151c8556).** The hypothesis (A′, rightmost, hence QRH(½ + η*)) does the work. With it, detection of every counted
  zero by one window of length ½ log T plus MR Lemma 7 at k = 1 gives T^{2(1−σ)}: the classical large-values principle.
- **Partly implied unconditionally (CITED-READ, TTY 2501.16779 :1660–1661).** Bourgain: A(σ) ≤ 2 for all σ > 25/32. So for
  σ > 25/32 the bound holds for ALL zeros, and the restricted statement is implied.
- **Not audited.** Lemma N3.1 at long windows (W1C's (∗) and the far-field budget uniform in L) is not checked by bb. Any error
  would be there, not in the count.
- Whether the statement is literally in the literature is not established. MP Corollary 5 is the published analogue for its own
  half-isolated class.

The record below is unchanged from revision 0.

**What was derived (unaudited; labelled CANDIDATE, not PROVED, by the binding rule).**
- Lemma N3.1 holds for every x above its threshold. W1C's (∗) is monotone in x, and the far-field budget does not depend on L
  (W1C :50). So Theorem N3 applies at N = T^{1/k}, k a fixed integer, with N^k = T.
- Then k!(C log²N)^k = T^{o(1)}, and |W| ≤ T^{1−2η+o(1)}. Equivalently:
  > #{ρ₀ ∈ Z_{A′}(η) : γ₀ ∈ [T, 2T]} ≤ T^{2(1−σ)+o(1)}, σ = ½ + η.
  - k = 1, i.e. L = ½ log T and N = T, already suffices.
  - The interpolation in Theorem N3 runs from T^{1−η} (polylog) to T^{1−2η} (power length).

**Decision rule (PREREG P5, applied at source).**
- **TTY Table 2 / GM.** These bound N(σ, T) for all zeros. This statement is for a restricted class, so they neither imply it nor
  are improved by it.
- **Maynard–Pratt Corollary 5** (half-isolated zeros obey DH; Definitions 8–9, :290–315). A′ ⊄ half-isolated:
  - A′ allows an off-line zero at height distance ≥ 1 within (log γ₀)², BELOW γ₀, with β′ ∈ (β₀ − (log log γ₀)³/log γ₀, β₀),
    whenever S_far's budget (≈ 0.014/η²) admits it.
  - Such a zero meets neither MP clause (1) (it needs γ′ ≥ γ₀) nor clause (2) (it needs β′ ≤ β₀ − (log log)²/log Y) for any
    admissible Y.
- **Maynard–Pratt Theorem 1** is conditional on Hypothesis F. Not applicable.
- **Hence: not implied by a result read at source → CANDIDATE. Per PREREG_LEAD I STOP this line, report to the lead, and claim
  nothing.** The long-window C3 run was not done (it was conditional on Part II proceeding).

**Notes for bb (PROVED, trivial; offered so the candidate can be judged quickly).**
1. **All A′-isolated zeros share one real part.** If ρ₀, ρ₁ are both A′-isolated, then η₀ ≤ η₁ and η₁ ≤ η₀. So they lie on
   Re s = ½ + η*.
2. **Their existence forces a zero-free half-plane.** If one exists, every zero satisfies β ≤ ½ + η*, so ζ ≠ 0 for
   Re s > ½ + η*.
3. **So the class is a one-line, rightmost-zero configuration** (Hypothesis-F type, with a quasi-RH in force).
   - Classical machinery under a zero-free half-plane may well imply the same count. I have not checked this at source: Lindelöf
     in Re s > ½ + η* plus TTY Lemma 34(i) is the route I would try, and my unchecked sketch of it needs η* > 2μ(½).
   - This is the most likely way the candidate is "known", and the reason I expect it to be harmless.
4. **It is a counting statement for zeros already assumed to exist.**
   - It never gives emptiness: T^{1−2η} → ∞.
   - It says nothing about Z_all.
   - KT13 / (W) apply in full.

## 7. Controls (PREREG §2)

| control | result | detail |
|---|---|---|
| V1 (P1a identity) | **PASS** | §2; relative ≤ 6.8e−9 and 8.7e−10 (certified); out/v1.json 64cd27c4, v1.out 3ca237ab |
| C1 (DH refused at the Euler-product input) | **PASS** | 37 violations for n ≤ 100 (Arb), e.g. c_DH(6) = 1.9364 (not a prime power) and \|c_DH(4)\| = 1.4422 > log 2; identical to rk3/H FC-1. out/c1.json 5589a216 |
| C2 (DH counted, not excluded) | **FAIL condition not met (PASS); sub-prediction MISS** | Certified boxes are 0.04 wide in σ. Of 1148 certified DH zeros, 1128 have a certified zero strictly to their right, so they fail A′'s displacement clause. 20 boxes overlap the top box (σ ≈ 0.8978, t ≈ 2442.5), so "≤ 1 possible" is a MISS at box resolution. For the top box, the certified-part S_far upper bound is 0.03895 (the json key "S_far_certified_lower" is a misnomer: the value is an upper bound), against a budget of 0.0998, with minimum height distance 9.86. Every certified DH zero fails the coefficient input (C1), so no chain here excludes any of them. DH's σ > 1 zeros (CITED-SECOND, lv1/L0 §5) would refuse A′ for all of them, but they are not certified on our record. out/c2.json c9a44643 |
| C3 (ζ: no phantom counts below 3·10¹², polylog windows) | **PASS 6/6** | Window e^{2x} = 32 Ξ̄(1, T + 50), x ≈ 2.62 (T = 10⁴) and 2.78 (T = 10⁶); 1001 samples on [T, T + 50]. Certified (Arb) top-3 D/V_det: 0.0512 / 0.0613 / 0.0759 (T = 10⁴; η = 0.3 / 0.4 / 0.5) and 0.0492 / 0.0566 / 0.0725 (T = 10⁶). Prediction ≤ 0.1: **HIT**. The test has teeth: Σ\|b_n\| / V_det = 45 / 7.2 / 2.5 and 53 / 7.3 / 2.3, so only cancellation in ζ's phases keeps D below V_det. Consistency: max D < log(t/2π)‖φ‖² in every cell, as the verified RH (W_t ≥ 0) requires. N up to 1.14·10⁸ (6.5·10⁶ prime powers). out/c3_*.json (md5 in §10) |
| C4 (regression) | **PASS** | Λ̄(1) = [2.76036646407 ± 3.6e−12], Λ̄(2) = [9.56546287244 ± 2.8e−12], matching rk3/H's 2.760366 and 9.565463 (copied h0_lib.py be9feefd, unedited). out/c4.json 96b4869c |

## 8. KT-RK4 scoring (PLAN v1.1 §4, DRAFT) and CORE

| item | status |
|---|---|
| 0 / 0a Statement exact; frame | No exclusion claimed. Frame (A) throughout. Exact statements: N1 (all zeros, all BV φ); N2; N3 (Z_{A′}(η), T ≥ T₀, N ≥ N₁(T), constants explicit except the MR Lemma 7 implied constant and Mertens's o(1)). Part II is CONDITIONAL on A′, restricted, unaudited at long L (bb Ruling 2) |
| 1 Labels | Every step is labelled. CITED-READ: TTY Thm 31; MR Lemmas 6–8 (p. 15–16); MP Thm 1, Thm 4, Cor 5, Defs 8–9; BDV. CITED-RECORD: W1C Prop. 2.1, §2.3, Lemmas 1.4, 3.3; rk3/H Lemmas H1–H4, Thm C_T, G_T, O_T; Y1 (C4). FROM MEMORY: none load-bearing (Mertens's theorem is classical; used only inside o(1)) |
| 2 Uniformity | N1 holds for every φ and every zero. N3 holds for every T ≥ T₀ and N ≥ N₁(T), asymptotic in the exponent. C3 is calibration only |
| 3 Circularity | (3a) No input on Σ p^{−1/2−it} at polylog length beyond the MVT and the trivial bound; the MVT is unconditional and coefficient-agnostic. (3b) Not used. (3c) Euler-product input named: \|c(n)\| ≤ Λ(n) on prime powers (the MVT coefficients; Lemma N3.1's Ξ̄ via −ζ′/ζ(σ) ≤ 1/δ + δ/e) |
| 4 Detection | W1C Theorem A′, far-field CONDITIONAL: the counted class IS the A′ class, so the condition is the class definition, not an unproved step. Z_all is not counted (P4) |
| 4a | Not applicable: one height per zero. The phase class enters only through N2 (the torus over the primes used contains the aligned point, which kills any phase-uniform frequency bound) |
| 4b | The j = 0 / pole term does not occur at height t; POLE_t = O(e^L/T²) (H2). The detector is odd (sinh). No positivity is carried by the pole |
| 5 Calibration | Closure rule: (i) DH, EP5 refused at the coefficient input (C1; EP5 per rk2/A §7, CITED-RECORD); TW, G, BDR/PT2 refused at the explicit formula (Ξ̄ uses ζ's FE and Dirichlet series). (ii) ζ_K: N/A (degree 1). (iii) Weng W: refused at the coefficient input; the conclusion (an upper bound on off-line zeros) is true for W vacuously, so no RH-type step fails. (iv) W_T: refused at the coefficient input. (v) No Weng lift. DH: C1, C2. Minimal pair (vi): N/A |
| 5a / 5b | No zero-free region is derived, so the classical / Stechkin / Kadiri / VK benchmarks are not engaged. DMV (KT13, amendment item 2): no step from density zero to empty is made anywhere (every count → ∞). The counting itself uses one ingredient DMV systems lack in general: integer frequencies in the MVT (MR Lemma 7's T + N term rests on \|log m − log n\| ≥ 1/max(m, n)). That is where a transfer to Beurling systems would fail |
| 6 / 6a Known limits | Consistent with dlVP, VK and the Ω-results (nothing excluded). AH: no correlation statistic is used. (Phase): P3-cap is (Phase) in window form. Density: Part I is weaker than Ingham, Huxley, GM and 39/17 (§4); stronger than H0 E_T's proved exponent |
| 7 Governance | Unreviewed; bb to check, especially §6. Nothing leaves the team |

- **Gate: NO.** Early stop (a), PROVED for Part I:
  - averaged detectors reduce to single-height ones (N1, N1b);
  - certified positivity is redundant (N2);
  - polylog counting is capped at T^{3/2−σ} by its own moment inputs (P3-cap).
- **Part II:** CONDITIONAL, restricted, unaudited at long L; bb Ruling 2: not a candidate (KT 6c).
- **(Derived sign lost).**
  - (i) is avoided: there are no multiplicative weights.
  - (ii) does not arise: counting detectors carry no sign, and the pole is negligible at height t.
  - The operative obstructions are (W), KT13 and KT29 (N1 is KT29 in window form), and (Phase) (P3-cap).

**Proposed record sentence (for the lead; NOT applied).**
> RK-4 N: non-majorant detectors add nothing to window positivity.
> - Height-averaged window forms are blind to β (∫ ĥ_t(ρ) dt = 2π‖φ‖² for every zero), and positive combinations fire only where a
>   single height does.
> - RK certified positivity is redundant in any count, since it is the trivial coefficient bound.
> - The window large-value law counts W1C-A′-isolated zeros at T^{3/2−σ+o(1)} at polylog windows (MVT, CITED-READ). That is weaker
>   than Ingham, and capped by the Gaussian k! at polylog length.
> - At power-length windows the same law gives T^{2(1−σ)+o(1)} for the A′ class, a one-line rightmost-zero class. It was flagged as
>   a candidate and checked by bb: not a candidate in the KT sense. It is CONDITIONAL on A′ (RH-strength far field and rightmost),
>   restricted class, unaudited at long L; DH exponent via one MVT; no reach (KT13) (REVIEW_RK4_PHASE_I Ruling 2).

## 9. PREREG predictions against outcomes

| prediction (PREREG d20c0939) | outcome |
|---|---|
| P1a identity (P = 0.9) | **HIT** (PROVED; V1 certified) |
| P1b domination (P = 0.97) | **HIT** (trivial) |
| P2 redundancy (P = 0.9) | **HIT** |
| P3 polylog T^{3/2−σ+o(1)}, weaker than Ingham (P = 0.85) | **HIT** (with MR Lemma 7, CITED-READ) |
| P3-cap (P = 0.8) | **HIT** (method cap, PROVED) |
| P4 no Z_all count (P = 0.85) | **HIT** (as a chain statement) |
| P5 long windows give T^{2(1−σ)} for Z_{A′} (P = 0.6) | **derived; was STOPPED as a candidate; bb: CONDITIONAL, restricted, not a candidate (KT 6c)** |
| P(CANDIDATE \| P5) = 0.5 | **triggered** |
| V1 PASS / C1 PASS / C4 PASS | **HIT / HIT / HIT** |
| C2 PASS, "≤ 1 possible A′ DH zero" | FAIL condition not met; **sub-prediction MISS** (20 at box resolution) |
| C3 PASS, ratio ≤ 0.1 (P = 0.85) | **HIT** (max 0.0759) |
| Registered expectation: Ingham-type or weaker, no exclusion | **HIT** for unconditional classes; the restricted-class Part II is the open exception, as flagged |

## 10. OPEN

1. **§6 (resolved by bb Ruling 2: conditional, not a candidate).** Still OPEN, but bb rates it not worth more rounds:
   - Lemma N3.1 at long windows (W1C's (∗) and the far-field budget, uniform in L) is unaudited;
   - whether the statement is literally in the literature is not established.
2. **Long-window C3** was not run: it was conditional on Part II proceeding.
3. **Z_all.** A window detector robust to clusters (W1C-B2 SKETCH; MP's bows) is the only route to an unconditional window count. None
   is known here.
4. **𝒟_cond (conductor families for real zeros of L(s, χ_D)).** Not attempted (PREREG: OPEN unless read at source). The expected
   shape is Landau–Page / Deuring–Heilbronn (FROM MEMORY, not load-bearing), which S's OPEN item 1 already names.
5. **C2 refinement.** Narrower DH boxes (σ width < 0.005) would settle which certified DH zero, if any, passes A′'s displacement
   clause on the certified record.
6. **Explicit constants in N3** (the MR Lemma 7 constant, Mertens) are not made explicit, so no finite-T count is stated.

## 11. Files (rk4/N/; md5 first 8)

- **Pre-registration.** PREREG.md d20c0939; PREREG_LEAD.md 46a11e2a; PREREG_LEAD_AMEND.md 56783fc5 (both unedited).
- **Code.** n_ctrl.py 7504dc27 (V1, C1, C2, C4); n_c3.py 921abe32 (C3); copies/h0_lib.py be9feefd (verbatim rk3/H copy).
- **Outputs.**
  - v1.json 64cd27c4, v1.out 3ca237ab;
  - c1.json 5589a216, c2.json c9a44643, c4.json 96b4869c;
  - c3_T10000_eta0.{3,4,5}.json: 1b417498, ed0a237f, 90f636f6;
  - c3_T1e+06_eta0.{3,4,5}.json: 44df6ede, 66d470cc, 0d4191e1;
  - c3.out de7c14c3.
- **Environment.** python-flint 0.9.0 ([local venv]), prec 96–128, BLAS threads 1, ≤ 3 workers. No git, no Lean, no
  subagents.
