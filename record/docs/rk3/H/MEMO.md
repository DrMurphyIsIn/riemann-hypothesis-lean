# RK-3 track H0 (theory): height as the second scale for ζ — certification law, class ceiling, realisability, race, almost-all T

Agent H0, 2026-11-06. Same-session AI work. bb review: PASS (CONFIRMED) after R-1 and R-2 (rk3/H/REVIEW_RK3_H0.md 906ac736;
bb re-ran every stage with identical outputs). NOT an operator read-back. **conjecture1_proved = False.
Nothing here is progress on RH, and nothing here excludes any zero.**

**Revision 1 (after the report).** KT-RK3 v1.1 is IN FORCE (PLAN.md c3709403, after bb REVIEW_RK3_PLAN_SYN a3a419fb P-1..P-3).
This memo is scored against it in §9. H/PREREG_AMEND.md 462e7011 records how P-1..P-3 and item 5 map onto the registered design.
- It was written after the runs and changes no prediction or class.
- S_L(κ) is a U_{L,K}(T)-type cone with explicit tail cost E_κ. Certification, the ceiling witnesses and W1C's detector all lie in
  S_L(4).
- No number changed. Pre-edit copy: MEMO_491b6688.md.

**Revision 2 (after bb REVIEW_RK3_H0 906ac736).** Pre-edit copy: MEMO_3dc97b9a.md.
- R-1: Proposition E1 now takes k = ⌊log T/(2 log N)⌋ and divides the off-diagonal by V^{2k}. The stated k gave only T^{1−η/4}.
  The MVT remark now reads k ≤ log T/log N.
- R-2: the §8 passage claiming the primes "never supply" positivity is replaced by what FC-ζ shows. In 26/48 cells ζ's prime term
  provably ADDS positivity. PREREG §4's expectation is scored as a MISS in §10.
- Nits N-1..N-6 applied: κ ≤ 3.01; the §0.4 wording; "analogous to (Phase)"; the mollification transfer moved into §3 as SKETCH;
  the L_cert-monotone row added; the header updated.
- No certified number changed.

Binding: rk3/RULES.md; rk3/PLAN.md §4 (KT-RK3 v1.1, IN FORCE, c3709403); H/PREREG_LEAD.md dedab6e6 (unedited);
**H/PREREG.md 1a423e30** (16:53:07, md5 sent to the lead before any source read, proof write-up or deciding run).
Inputs: rk2/A/MEMO.md 8195263e; dq1/W1/W1C_memo.md + dq1/REVIEW_W1C.md (Theorem A valid form 4.7/33.1; Prop 2.1; A′; 2.2);
dq1/Y1/memo.md §2 (C1)–(C9); lv1/PLAN.md, lv1/L0/baseline.md; CORE.md 066f9c35; SYNTHESIS_RK.md.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session, location given) · CITED-RECORD (file:line) ·
CERTIFIED (python-flint 0.9.0 Arb, every inequality on ball ends) · COMPUTED (float/exact integer, uncertified) · HEURISTIC ·
FROM MEMORY (never load-bearing).

---

## 0. One screen

1. **Verdict: NO height-scale exclusion. Early stop (a) for the single-height phase-uniform class 𝓛_T(κ), PROVED and CERTIFIED on
   the stated range.** No overlap anywhere (D-1), so the presumptive-error STOP never triggered. The decisive ζ-specific question
   (D-2) answers FAIL: no unconditional input found that controls ζ's phases at the prime range the ceiling needs.
2. **H-C, Theorem C_T (certification; PROVED + CERTIFIED).** For every T ≥ 2πe², every pattern c ∈ C_T (|c(n)| ≤ Λ(n) on prime
   powers, ANY phases; ζ at height T is c_T(n) = Λ(n)n^{−iT}), every φ ∈ S_L(κ) and every grid L ≤ 8:
   R^{(T)}_c(φ) ≥ [log(T/2π) − Λ̄(L) − E_κ(T, L)]‖φ‖², E_κ explicit (E₄ ≤ 0.0134 at T = 10⁶, 1.05e−5 at 3·10¹², 2.2e−9 at 10²⁰).
   - L_cert(3·10¹²) = 3.094, L_cert(10²⁰) = 3.641, L_cert(10¹⁰⁰) = 5.375 (κ = 4).
   - **L_cert(T) = log log(T/2π) − c_cert, c_cert ∈ [0.014, 0.282]** on log(T/2π) ∈ [10, 3021]; c_cert → 0. There is NO pole
     penalty at height T (contrast RK-2's log 3): the law is within the Schur slack of the class optimum.
3. **H-O, Theorem O_T (class ceiling; PROVED + CERTIFIED).** The ALIGNED member c ≡ Λ (ζ's height-0 phases with height-T
   archimedean factor; completely multiplicative, unimodular) is negative at φ = cosh(ηv)1_{[−L,L]} ∈ S_L(2.8) once
   ρ(L) > log(T/2π) + E⁺, with ρ(L)/e^L = 1.120 (L = 3), 1.044 (5), 1.004 (8) (Arb).
   - **L_ceil(T) = log log(T/2π) + c_O, c_O ∈ [−0.114, 0.056].** So 0.016 ≤ L_ceil − L_cert ≤ 0.36 (FC-4 PASS: Λ̄ ≥ ρ at all
     121 points, min ratio 1.008).
   - **Corollary O′_T (PROVED):** positivity of ζ's W_T on S_{L′}(κ), L′ ≥ L_ceil(T), FORCES quantitative MISALIGNMENT of n^{−iT}
     on n ≤ e^{2L′} ≈ (log T)²: Σ Λ(n)n^{−1/2}(1 − cos(T log n))·2C_φ(log n) ≥ |R_aligned(φ)|. RH implies this at every T.
4. **H-R (realisability, the decisive H0 question; PROVED from CITED-READ Dirichlet).** Dirichlet (Granville–Soundararajan
   math/0501232 Lemma 6.1, citing Titchmarsh §8.2) realises alignment δ on all p ≤ y only at heights t ≤ t₀·δ^{−π(y)}. That
   is: log t − log t₀ ≤ π(y)·log(1/δ). The ceiling needs log t ≲ ρ(L) ≈ √y.
   - At δ = 1/20, π(e^{2L})·log 20 ≥ 3.59·Λ̄(L) at EVERY grid L ∈ [0.36, 8] (exact prime counts); bb finds ≥ 2.70 at every real
     L ≥ 0.36. So **the Dirichlet guarantee never places the aligned height in the bad range; it neither certifies nor excludes a
     bad height.**
   - With log t ≤ 2 log T, y_real = 28 / 52 / 388 against y_ceil = 587 / 1808 / 52839 at T = 3·10¹² / 10²⁰ / 10¹⁰⁰.
     y_real ≍ log T·log log T and y_ceil ≍ (log T)²: the RK-2 shape (CRT ≈ log|D| vs Ankeny (log|D|)²).
   - **D-2: FAIL.** The only unconditional cancellation I found at height t is VK-type (Bellotti 2306.10680 Thm 1.5: saving
     N^{−1/(133λ²)}, trivial for N = (log t)²) or needs x ≥ exp(√log T) (Dong–Wang–Wang–Zhang 2608.31060 Thm 1.1). RH supplies
     it (Littlewood, as quoted by GS p. 1: Euler product to log²t; Chandee–Soundararajan 0908.2008 use exactly πΔ = log log t).
5. **H-G, Theorem G_T (race; PROVED + CERTIFIED).** Any x satisfying W1C's (∗) with the Ξ̄ of W1C Lemma 3.3 has
   e^{2x} > 2 log(T/2π) + 12.
   - Hence for every η ∈ (0, ½] and log(T/2π) ∈ [2, 3022]: **L_det − L_cert ≥ 0.707** (Ξ̄-law; asymptote log 2) and
     **≥ 1.562** against W1C Theorem A's closed form 4.7/33.1. Also **L_det − L_ceil ≥ 0.636**.
   - Leading terms: L_cert, L_ceil ~ log log T (coefficient 1); L_det ~ (2η)^{−1} log log T. They coincide only at η = ½ (the
     1-line). So a single-height window law excludes NOTHING, not even ζ(1 + iT) ≠ 0: it sits BELOW the classical region.
6. **H-E (almost all T; PROVED, asymptotic constants).**
   - Off a bad set of measure ≤ T^{1−η/2+o(1)} in [T, 2T], the height-localised form is positive at L_det(η, T), by an
     elementary 2k-th moment with k = ⌊log T/(2 log N)⌋ = ⌊log T/(4L)⌋ (off-diagonal divided by V^{2k}).
   - Consequence: the number of A′-isolated off-line zeros with β ≥ ½ + η and γ ∈ [T, 2T] is ≤ T^{1−(σ−½)/2+o(1)}. With the
     Montgomery–Vaughan MVT (FROM MEMORY) this becomes T^{3/2−σ+o(1)}, Titchmarsh 9.19A's classical exponent (CITED-SECOND via
     GS Lemma 2.2).
   - **Both are WEAKER than Ingham's 3(1−σ)/(2−σ) on all of (½, 1)** (TTY Thm 47, Table 2, CITED-READ), hence weaker than
     Huxley and GM. No improvement anywhere, so no STOP.
7. **Controls.** FC-1 PASS (DH ∉ C_T: 37 violations n ≤ 100, c_DH(6) = 1.93636 Arb). FC-2 PASS (1149/1149 DH zeros, margin
   ≥ 2.14 in L). FC-3 PASS, weak (L_cert ≤ 1.484 for T ≤ 1.84·10³). FC-4 PASS. FC-ζ (i) PASS 48/48. FC-ζ (ii): the ζ half
   PASSES, 48/48 with W_T/ℓ ≥ 0.84; the aligned half PASSES, 16/16 negative; the Liouville half is a PARTIAL MISS, 5/16 cells
   still positive at L_ceil + ¼.
8. **Cost.** law 3.9 s, ceilings 6 × 1.3 s, post 2.4 s + ~60 s, FC-ζ + DH ~60 s: under 5 CPU-min total. Outputs 172 KB.
   No process is left running.

---

## 1. Objects (PREREG §0, fixed before any result)

- **Weil form** (Y1 (C2), CITED-RECORD dq1/Y1/memo.md §2):
  Q(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω − ⟨Pg, g⟩, with Ω(t) = Re ψ(¼ + it/2) − log π and
  P = Σ Λ(n)n^{−1/2}(τ_{log n} + τ_{−log n}). Also ĝ(z) = ∫g e^{−izu}, ‖g‖² = ∫|g|².
- **Height localisation.** g = φe^{iT·}, φ ∈ BV, supp φ ⊂ [−L, L]. W_T(φ) := Q(φe^{iT·}). Class S_L(κ): Var φ ≤ κ‖φ‖, end jumps
  included.
- **Remark (PROVED).** On all of L²[−L, L], φ ↦ φe^{iT·} is a unitary bijection. So W_T ≥ 0 on L²[−L, L] for one T is the same
  statement as for every T (Q ≥ 0 on V_L, Y1's height-0 ladder). The height enters only through the class S_L(κ), which caps the
  spectral mass far from T.
- **Phase class.** C_T = {c on prime powers, |c(n)| ≤ Λ(n)}, with sub-class C_T^× = {c(p^k) = log p·e^{−ikθ_p}}.
  R^{(T)}_c(φ) := POLE_T(φ) + (1/2π)∫|φ̂(u)|²Ω(T + u)du − ⟨P^c φ, φ⟩, where
  P^c = Σ n^{−1/2}(c(n)τ_{log n} + conj c(n)τ_{−log n}) and POLE_T(φ) = 2Re[φ̂(i/2 − T)·conj φ̂(−i/2 − T)].

**Lemma H1 (PROVED).** W_T = R^{(T)}_{c_T} with c_T(n) = Λ(n)n^{−iT} ∈ C_T^×.
- ĝ(z) = φ̂(z − T) gives the pole and archimedean terms.
- ⟨τ_a g, g⟩ = ∫φ(x − a)e^{iT(x−a)}conj φ(x)e^{−iTx}dx = e^{−iTa}⟨τ_a φ, φ⟩. So ⟨Pg, g⟩ = ⟨P^{c_T}φ, φ⟩. ∎

## 2. H0(a): the certification law (Theorem C_T)

**Lemma H2 (pole; PROVED).** For φ ∈ S_L(κ): |POLE_T(φ)| ≤ 2(e^{L/2}κ + ½(2 sinh L)^{1/2})²‖φ‖²/T².
- φ̂(±i/2 − T) = ∫ψ_±e^{iTx}dx with ψ_± = φe^{±x/2}, a compactly supported BV function. So |·| ≤ Var ψ_±/T (Stieltjes integration
  by parts).
- Var ψ_± ≤ e^{L/2}Var φ + ½∫|φ|e^{±x/2} ≤ ‖φ‖(e^{L/2}κ + ½(∫_{−L}^{L}e^{±x})^{1/2}) (Cauchy–Schwarz). ∎

**Lemma H3 (archimedean floor; PROVED).** Take 0 < U ≤ T/2. Then
(1/2π)∫|φ̂(u)|²Ω(T + u)du ≥ Ω(T − U)‖φ‖² − (Ω(T − U) − Ω(0))·κ²‖φ‖²/(2πU).
- Ω is even and increasing in |t| (CITED-RECORD Y1 (C4), X1 §2). So Ω(T + u) ≥ Ω(T − U) for u ≥ −U, and Ω(T + u) ≥ Ω(0) for
  u < −U.
- The mass below −U is ≤ (1/2π)∫_U^∞ Var²/u² = Var²/(2πU), from |φ̂(u)| ≤ Var φ/|u|. ∎
- Binet (W1C Lemma 3.2, CITED-RECORD, bb ✓) gives log(t/2π) − 1/(3t) − 1/(2t²) ≤ Ω(t) ≤ log(t/2π) + 1/(3t) + 1/(8t²).
  Ω(0) = ψ(¼) − log π in Arb.

**Lemma H4 (prime operator; PROVED; RK-2 Lemma C3 with |c| ≤ Λ in place of ≤ 2Λ).**
|⟨P^c φ, φ⟩| ≤ ⟨P^ζ|φ|, |φ|⟩ ≤ Λ̄(L)‖φ‖² for every c ∈ C_T.
- Λ̄ is RK-2's Schur bound with weight cosh(v/2), code copied verbatim (h0_lib.py = a0_lib.py :1–100, md5 1c86f91a).
- Regression check: Λ̄(1), Λ̄(2), Λ̄(4), Λ̄(8) = 2.760366, 9.565463, 61.46040, 3021.455, identical to RK-2's certified table.

**Theorem C_T (PROVED; CERTIFIED on L_i = i/64 ≤ 8).** For T ≥ 2πe², c ∈ C_T, φ ∈ S_L(κ), L ≤ L_i:
R^{(T)}_c(φ) ≥ [log(T/2π) − Λ̄(L_i) − E_κ(T, L_i)]‖φ‖².
- Here E_κ = [log(T/2π) − Ω_lo(T − U)] + (Ω_up(T − U) − Ω(0))κ²/(2πU) + Lemma H2, with U = min{T/2, κ(T(log(T/2π) + 6)/2π)^{1/2}}.
- Proof: Lemmas H1–H4. ∎
- Inputs about ζ: |c_T(n)| = Λ(n) and the Γ_ℝ factor. No phase information, no zero information.
- L_cert(T) := max{L_i : Λ̄(L_i) + E_κ(T, L_i) ≤ log(T/2π)}. Λ̄ is nondecreasing on the grid (checked), and L_cert ≤
  L_up(ℓ) := max{L_i : Λ̄(L_i) ≤ ℓ} for every T with log(T/2π) ≤ ℓ (E ≥ 0).

| T | log(T/2π) | L_cert (κ = 4) | E₄ at L_cert | L_ceil ≤ | log log(T/2π) |
|---|---|---|---|---|---|
| 10³ | 5.070 | 1.406 | 0.340 | 1.6875 | 1.623 |
| 10⁴ | 7.373 | 1.703 | 0.116 | 2.000 | 1.998 |
| 10⁶ | 11.978 | 2.203 | 0.0133 | 2.4375 | 2.483 |
| 10⁸ | 16.583 | 2.563 | 1.5e−3 | 2.750 | 2.808 |
| 3·10¹² | 26.892 | 3.094 | 1.05e−5 | 3.1875 | 3.292 |
| 10²⁰ | 44.214 | 3.641 | 2.2e−9 | 3.750 | 3.789 |
| 10¹⁰⁰ | 228.42 | 5.375 | 5.9e−39 | 5.4375 | 5.431 |

(out/post.out e496ee7b.) Range: log(T/2π) ≤ Λ̄(8) = 3021.5. Beyond it an explicit ψ(x) bound past e¹⁶ is needed (not used).

## 3. H0(b): the class ceiling (Theorem O_T, Corollary O′_T)

**Lemma H5 (archimedean ceiling; PROVED).** For φ of variation ≤ κ‖φ‖ and A = √T:
(1/2π)∫|φ̂(u)|²Ω(T + u)du ≤ [log(T/2π) + E⁺]‖φ‖², with
E⁺ = Ω_up(T + A) − log(T/2π) + (κ²/π)(T^{−1}log(1 + T/A) + d/A), where d collects the Binet terms.
- For |u| ≤ A, Ω(T + u) ≤ Ω(T + A). For |u| > A, Ω(T + u) ≤ Ω(T + |u|) ≤ Ω(T + A) + log((T + |u|)/(T + A)) + d.
- ∫_A^∞ log((T + u)/(T + A))u^{−2}du = T^{−1}log((T + A)/A). ∎

**Theorem O_T (PROVED; CERTIFIED).**
- **Witnesses.**
  - φ = cosh(ηv)1_{[−L,L]} with the ALIGNED member c ≡ Λ. Here C_φ ≥ 0 and κ_w = (4cosh ηL − 2)/‖φ‖.
  - φ = sinh(ηv)1_{[−L,L]} with the LIOUVILLE member c(p^k) = (−1)^k log p. Here κ_w = 4 sinh ηL/‖φ‖.
  - η ∈ {0.45, 0.5, 0.55}. ρ(L) := ⟨P^c φ, φ⟩/‖φ‖² is computed in Arb by exact prefix sums, n ≤ e¹⁶; a float cross-check agrees
    to 1e−13.
- **Statement.** By Lemmas H2 and H5, R^{(T)}_c(φ) ≤ [log(T/2π) + E⁺ − ρ(L)]‖φ‖² < 0 whenever ρ_lo(L) > log(T/2π) + E⁺.
- **Consequence.** For κ ≥ κ_w, NO law whose hypotheses hold for every c ∈ C_T^× certifies S_L(κ) at height T.
  L_ceil(T) := min{L = j/16 : ρ_lo − E⁺ > log(T/2π)}.
- **Values** (out/post.out). The aligned witness is the better one for every L ≥ 1.

| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| ρ/e^L | 0.655 | 1.073 | 1.120 | 1.082 | 1.044 | 1.022 | 1.010 | 1.004 |
| Λ̄/e^L | 1.016 | 1.295 | 1.219 | 1.126 | 1.061 | 1.032 | 1.022 | 1.014 |

- The witnesses have κ_w ≤ 2.77 for L ≥ 1, so the ceiling binds S_L(4).
- c_O = L_ceil − log log(T/2π) ∈ [−0.114, 0.056] on log(T/2π) ∈ [10, 3021].
- L_ceil − L_cert ∈ [0.016, 0.36].

**Why the ceiling witness is a legitimate member.** The aligned pattern is ζ's own pattern at height 0 (θ_p = 0), and the Liouville
pattern is θ_p = π. Both are completely multiplicative and unimodular: an Euler-product-type pattern, not a counterfeit outside the
class. So the ceiling holds even for laws that use multiplicativity at a single height.

**Corollary O′_T (PROVED).** Let φ be the aligned witness at (T, L′) with R^{(T)}_Λ(φ) ≤ −m‖φ‖², m > 0. If W_T(φ) ≥ 0, then
Σ_{n ≤ e^{2L′}} Λ(n)n^{−1/2}(1 − cos(T log n))·2C_φ(log n) ≥ m‖φ‖².
- Proof: W_T(φ) − R_Λ(φ) = ⟨(P^Λ − P^{c_T})φ, φ⟩, which is that sum, since φ is real and C_φ is even. ∎
- **Quantitative reading.** Positivity beyond the ceiling at height T needs the phases T log p/2π, p ≤ e^{2L′} ≈ (log T)², to be
  misaligned with weight C_φ ≥ 0.
- Conversely, if ‖T log p/2π‖ ≤ δ for all p ≤ e^{2L′}, the sum is ≤ 2π²δ²k_max²·ρ(L′)‖φ‖², with k_max = 2L′/log 2. So W_T(φ) < 0
  once m > 2π²δ²k_max²ρ.
- **Under RH.** W_T ≥ 0 at every (T, L), so the misalignment holds at every height. This is the ζ analogue of RK-2's
  Corollary O′ (least split prime ≤ (c log|D|)²).

**Remark (SKETCH; bb N-4; moved here from PREREG_AMEND's P-1 bullet; not a class change).** Theorem O_T is stated on the BV class
S_L(κ), where the witnesses lie. For bb's smooth-φ version U_{L,K}(T), φ ∈ V_L:
- Theorem C_T holds a fortiori on the smooth members.
- The BV witnesses should transfer to V_{L′}, L′ > L, by BV-bounded mollification (W1C 2.2, bb ✓ there). The form is continuous
  under it and the prime sum is finite.
- That transfer is not written out with the height-T tail terms here, so it is labelled SKETCH.

## 4. H0(c): realisability — the decisive question

**CITED-READ inputs.**
- **Dirichlet.** Granville–Soundararajan, "Extreme values of |ζ(1 + it)|", arXiv math/0501232, Lemma 6.1, p. 13: "For any real t₀
  there is a positive integer m ≤ T^{1/B} such that for each prime p ≤ y we have ‖(mt₀ log p)/2π‖ ≤ δ", proved there "from
  Dirichlet's theorem on Diophantine approximation (see §8.2 of [Titchmarsh]) since 1/δ is an integer and (1/δ)^{π(y)} ≤ T^{1/B}".
  Their y = log T·log₂T/(4B log₃T).
- **Moment lemma.** Same paper, Lemma 3.1, p. 4: for 1 ≤ k ≤ log T/(3 log z),
  (1/T)∫_T^{2T}|Σ_{y≤p≤z}x(p)p^{it}|^{2k} ≪ k!(Σ|x(p)|²)^k + T^{−2/3}(Σ|x(p)|)^{2k}.
- **Under RH and unconditionally.** GS p. 1: under RH, Littlewood approximated |ζ(1 + it)| "by its Euler product for primes up to
  log²(2 + |t|)". The best unconditional upper bound is Vinogradov's (log t)^{2/3}.
- **Ω-results.**
  - Soundararajan, arXiv 0708.3990, Theorem 1, p. 1: max_{[T,2T]}|ζ(½ + it)| ≥ exp((1 + o(1))(log T/log log T)^{1/2}).
  - Same paper, Theorem 2.1, p. 4: resonator on primes L² ≤ p ≤ exp((log L)²), L = (log N log log N)^{1/2}.
  - Same paper, p. 1: Montgomery's RH Ω-result.
- **RH upper bound.** Chandee–Soundararajan, arXiv 0908.2008, Theorem 1.1 and (5), p. 2: under RH,
  log|ζ(½ + it)| ≤ (log 2/2 + o(1)) log t/log log t. The proof bounds the prime sum trivially at πΔ = log log t − 3 log log log t,
  i.e. primes to about (log t)². The positivity used is Σ_γ f(t − γ) ≥ Σ_γ g_Δ(t − γ) with γ real (RH).
- **VK.** Bellotti, arXiv 2306.10680, Theorem 1.5, p. 5: for N ≤ t, λ = log t/log N,
  S(N, t) = max|Σ_{N<n≤R}(n + u)^{−it}| ≤ 8.7979 N^{1−1/(132.94357λ²)}. Same paper, Theorem 1.2: zero-free region
  σ ≥ 1 − 1/(54.004(log t)^{2/3}(log log t)^{1/3}).
- **Inverse theorem.** Dong–Wang–Wang–Zhang, arXiv 2608.31060, Theorem 1.1, p. 2, is unconditional. If exp((log T)^{1/2}) ≤ x ≤
  T^{1/2} and |Σ_{n≤x}n^{it}| = x/N with N ≤ (log x)^{1/100}, then zeros cluster near 1 + iϕ. Its x-range starts above every
  polylog.

**Theorem R (PROVED, from the CITED-READ Dirichlet lemma; values exact).**
- **(i) Realisation.** For every δ = 1/q (q an integer), t₀ > 0 and y: the aligned pattern to accuracy δ on all p ≤ y is realised
  at some height t ∈ [t₀, t₀q^{π(y)}].
- **(ii) The guarantee never certifies a bad height.** At δ = 1/20: π(e^{2L})·log 20 ≥ 3.59·Λ̄(L) ≥ 3.59·ρ(L) at every grid
  L ∈ [0.36, 8], with exact prime counts (out/theoremR.out 56440228).
  - The pattern is bad at height t only if log(t/2π) < ρ(L).
  - Dirichlet's guarantee interval [t₀, t₀q^{π(y)}] has top log-height log t₀ + π(y)log 20 ≥ 3.59ρ(L).
  - So for no t₀ does the guarantee place the aligned height inside the bad range. Dirichlet neither certifies a bad height nor
    excludes one; it says nothing below e^{3.59ρ(L)}.
  - Asymptotically π(e^{2L})log q ~ e^{2L}log q/(2L), while ρ(L) ~ e^L.
- **(iii) Gap.** y_real(T) := max{y : π(y) log 20 ≤ log T}, i.e. realised with log t ≤ 2 log T. Then y_real ≍ log T·log log T,
  while y_ceil(T) = e^{2L_ceil(T)} ≍ (log T)². COMPUTED (exact π):

| T | y_ceil | π(y_ceil) | y_real | log-height Dirichlet needs for y_ceil vs the ceiling's level |
|---|---|---|---|---|
| 3·10¹² | 587 | 106 | 28 | 346 vs 26.9 |
| 10²⁰ | 1808 | 279 | 52 | 882 vs 44.2 |
| 10¹⁰⁰ | 52839 | 5392 | 388 | 16383 vs 228 |

**Reading (decisive H0 question).**
- Kronecker/Dirichlet realises bad patterns only on p ≲ log T·log log T, against the ≍ (log T)² the ceiling needs. That is the
  same shape as RK-2 (CRT ≈ log|D| against Ankeny (log|D|)²). So realisability neither proves the ceiling is attained by ζ nor
  excludes it.
- **Whether ζ's phases on p ≤ (log T)² can be near-aligned at some T is the ζ analogue of the least-split-prime question.**
  - RH answers it: Corollary O′_T, and CS's proof is exactly this positivity.
  - Unconditionally it is open as far as the sources read go. Near-alignment of p^{it} on all p ≤ y gives Σ_{n≤y}n^{it} ≈ y
    (every n ≤ y is y-smooth), and Bellotti's VK bound is trivial at N = (log t)², since (log N)³/(133(log t)²) → 0.
  - The "VK gap" [(log t)², exp(c(log t)^{2/3})] carries no unconditional cancellation in these sources.
- **D-2 = FAIL.** No breach-capable input exists in the sources read.
- **Not a theorem.** "Every input beating the ceiling is RH-strength" is NOT claimed. Beating the ceiling ALONE excludes nothing:
  L_det > L_ceil (§5). To exclude zeros at displacement η one needs misalignment at y_det = e^{2L_det} ≈ (4.7 log T)^{1/η}, i.e. a
  saving (log T)^{1/(2η) − 1} over trivial in a polylog prime sum at every T. That is zero-free-strip strength, a PRESUMPTIVE
  ERROR were it claimed, and KT (3a)-circular through the explicit formula.

## 5. H0(d): the race against W1C Theorem A at height T (Theorem G_T)

**Lemma H6 (PROVED).** Suppose x = ηL satisfies W1C's (∗) for some a = ½ + δ, δ ∈ (0, 1], with Ξ̄(a, T) of W1C Lemma 3.3 (and
the mirror term ≥ 0). Then e^{2x} > 2 log(T/2π) + 12.
- (sinh 2x − 2x)² < e^{4x}/4 and cosh²x > e^{2x}/4, so (∗) forces e^{2x} > 8aΞ̄.
- 8aΞ̄ = (4 + 8δ)(1/δ + δ/e + ½log(T/2π) + 1/T) ≥ 4/δ + 8 + 2log(T/2π) ≥ 12 + 2 log(T/2π). ∎
- So L_det(η, T) ≥ (2η)^{−1}log(2log(T/2π) + 12) ≥ log(2log(T/2π) + 12) for η ≤ ½. W1C Theorem A's closed form (valid
  4.7/33.1, REVIEW_W1C R1) is ≥ this.

**Theorem G_T (PROVED; CERTIFIED on an ℓ-grid of ratio 1.002, ℓ = log(T/2π) ∈ [2, 3022]).**
- **Method.** On each cell [ℓ_a, ℓ_b], the lower side uses Lemma H6 at ℓ_a and the upper side uses L_up(ℓ_b) ≥ L_cert (E-free).
  L_ceil ≤ the ceiling-grid value certified at both cell ends.
- **Results.** For every η ∈ (0, ½]:

| comparison | min gap | where |
|---|---|---|
| L_det (any Ξ̄-law) − L_cert | **0.70697** | ℓ ≈ 3016–3022 (asymptote log 2) |
| L_det (W1C closed form 4.7/33.1) − L_cert | **1.56173** | same |
| L_det (any Ξ̄-law) − L_ceil | **0.63588** | ℓ ≈ 2638 |

- **Leading terms (PROVED from the theorems).**
  - e^{L_cert} ≈ log(T/2π)/c_cert with c_cert = Λ̄/e^L → 1.
  - e^{L_ceil} ≈ log(T/2π)/c_ceil with c_ceil = ρ/e^L → 1.
  - e^{2ηL_det} ≈ c_det log(T/2π) with c_det = 2 (Ξ̄-law) or 4.7 (closed form).
  - At η = ½ the gap → log(c_det c_cert) = log 2 or log 4.7. For fixed η < ½ it grows like ((2η)^{−1} − 1) log log T.
- **(Reach).** At T = 3·10¹²: L_cert = 3.094, L_ceil ≤ 3.1875, while W1C closed form at η = ½ gives L = 5.07 (REVIEW_W1C (e)) and
  Lemma H6 gives ≥ 4.12. No overlap where any off-line zero must lie.
- **Comparison with RK-2.** The height version is TIGHTER on the certification side: no pole penalty, c_cert → 1, against RK-2's
  c_cert = 3. The gap still never closes, because c_det ≥ 2 for any Ξ̄-law. A sharp detector is OPEN (§10.2), as in RK-2 §11.1.
  Even a sharp detector meeting the ceiling at η = ½ would only touch the 1-line, already zero-free.
- **KT item 4.** Theorem A is (Iso)-conditional, or A′ far-field-conditional. No exclusion is claimed, so the condition is
  recorded, not scored.

## 6. H0(e): almost all T

**Proposition E1 (PROVED; o(1) constants not made explicit).** Fix η ∈ (0, ½) and L = L_det(η, T) (W1C closed form). Let
B = {t ∈ [T − U, 2T + U] : comb_L(t) > Ω(t) − 2}, with comb_L(t) = 2Re Σ_{n≤e^{2L}}Λ(n)n^{−1/2−it} and U = 10κ²(e^L + log T).
Then |B| ≤ T^{1−η/2+o(1)}.
- **Prime powers.** Those with k ≥ 2 contribute ≤ c·L. So B ⊂ {Re D(t) ≥ V} with D = Σ_{p≤N} log p·p^{−1/2−it}, N = e^{2L} =
  (4.7 log T + 33.1)^{1/η}, and V = ½log(T/2π) − cL − 1.
- **2k-th moment, k = ⌊log T/(2 log N)⌋ (PROVED here; corrected per bb R-1).**
  - The diagonal gives ≤ T·k!(Σ log²p/p)^k ≤ T·k!(2L²)^k.
  - Off-diagonal pairs m ≠ n ≤ N^k contribute ≤ 2N^k(Σ log p p^{−1/2})^{2k} ≤ 2·4^kN^{2k} ≤ 2T·4^k (N^{2k} ≤ T).
  - GS Lemma 3.1 (CITED-READ) is the same computation with k ≤ log T/(3 log z).
- **Markov.** |B| ≤ [T·k!(2L²)^k + 2T·4^k]/V^{2k}.
  - Diagonal: with V ≍ log T, L ≍ (2η)^{−1}log log T and k ≍ η log T/log log T, it is T·exp(−k log(V²/(2eL²k))) = T^{1−η/2+o(1)}.
  - Off-diagonal: 2T(4/V²)^k = T^{1−η+o(1)}.
  - bb numerics at η = 0.25: diagonal exponent 0.880 → 1 − η/2, off-diagonal 0.754 → 1 − η.
  - The earlier k = ⌊log T/(4 log N)⌋ gave only T^{1−η/4} (bb R-1). ∎

**Proposition E2 (PROVED, given W1C Theorem A′).** Let ρ₀ = ½ + η₀ + iγ₀, η₀ ≥ η, γ₀ ∈ [T, 2T], satisfy A′'s hypotheses
(dq1/W1/W1C_memo.md §2.3; bb ✓). Then γ₀ ∈ B + [−U, U].
- By A′, Q(g) < 0 for the detector g = sinh(η₀x)e^{−iγ₀x}, which has κ ≤ 3.01 for η₀L ≥ 2 (sup 3.006 at η₀ = ½, x = 2; bb N-1).
- By the prime-side reading (Y1 (C1)), Q(g) = POLE + (1/2π)∫|ĝ(u)|²[Ω − comb_L](γ₀ + u)du.
- If dist(γ₀, B) > U, then Ω − comb_L ≥ 2 on |u| ≤ U. The tails are ≤ κ²(4e^L + log 3T)/(πU) ≤ 1/2, and the pole is negligible
  (Lemma H2). So Q(g) > 0, a contradiction. ∎
- B is open, and comb_L is Lipschitz with constant ≤ 8Le^L. So |B + [−U, U]| ≤ T^{o(1)}|{comb > Ω − 3}|, and the zeros in it number
  ≤ T^{o(1)}·|·|·log T.

**Theorem E_T (PROVED, asymptotic).** N_{A′}(σ, [T, 2T]) ≤ T^{1−(σ−½)/2+o(1)}, where N_{A′} counts the A′-isolated off-line zeros
with β ≥ σ.
- With the Montgomery–Vaughan mean-value theorem (FROM MEMORY; length N^k ≤ T), k can reach log T/log N, giving
  T^{1−η+o(1)} = T^{3/2−σ+o(1)}.
- Either way, the result is weaker than Ingham.
- That is the exponent of Titchmarsh 9.19A, N(σ, T) ≪ T^{3/2−σ}(log T)⁵, CITED-SECOND via GS Lemma 2.2, p. 3.

**Comparison (CITED-READ).**
- Ingham A(σ) = 3/(2 − σ): TTY 2501.16779, Theorem 47, :1575, and Table 2, :1941ff (lv1/L0/papers).
- Guth–Maynard: 2405.20552, Theorem 1.2, :87–98, N ≤ T^{15(1−σ)/(3+5σ)+o(1)} (and 30/13 uniformly).
- Ours as A(σ)(1 − σ):
  - 1 − (σ − ½)/2 (PROVED route), or 3/2 − σ (MVT route);
  - against Ingham 3(1 − σ)/(2 − σ). The MVT route's excess is σ(σ − ½)/(2 − σ) > 0 on (½, 1], and the PROVED route is weaker
    still.
- **Weaker than Ingham, hence than Huxley and GM, at every σ ∈ (½, 1). No STOP.**
- **Why GM does not help here (HEURISTIC).** The detecting polynomials have polylog length, the τ → ∞ regime. Raising to the k-th
  power, k ≍ log T/log log T, carries Gaussian k! ≈ T^{η}. GM's Theorem 1.1 needs 1-bounded coefficients (lv1 baseline §1.4,
  Remark after Lemma 11.4).
- **Classical counterpart.** The classical density machinery (TTY Lemma 39) uses power-length polynomials and Type I/II mollifiers
  (the Euler product). The window method cannot reach those; its density form reproduces at best Titchmarsh 9.19A.

## 7. Controls (PREREG §2)

| control | result | detail |
|---|---|---|
| D-1 overlap | **NO overlap** (predicted) | min gaps 0.707 / 1.562 / 0.636 (§5) |
| D-2 non-alignment input | **FAIL** (predicted) | §4 |
| FC-1 DH ∉ C_T | **PASS** | 37 violations n ≤ 100 (Arb). c_DH(6) = 1.93636 ≠ 0 (not a prime power); \|c_DH(4)\| = 1.442 > Λ(4). The law refuses DH at the Euler-product input (Lemma H4's hypothesis). DH: f = Σ a(n)n^{−s}, a = (1, κ, −κ, −1, 0) mod 5, Λ_DH = (5/π)^{s/2}Γ((s+1)/2)f (CITED-RECORD wall2/H/harness.py :243–250) |
| FC-2 DH margin | **PASS** (weak) | All 1149 certified zeros (external/berzai_dh 1148 rows plus 0.808517 + 85.699348i). Arb lower bound of the transported (∗)-law at a = 5/4: all DH zeros have σ < 7/4, since Σ_{n≥2}\|a(n)\|n^{−7/4} ≤ 0.41809 < 1. L_det^{DH} − L_up(t) ≥ **2.141**, worst at the low zero (L_det^{DH} ≥ 3.109 against L_cert ≤ 0.969). Weak because DH violates (Iso) |
| FC-3 Y1 rungs | **PASS** (weak) | max{L_i : Λ̄(L_i) ≤ log(1.84·10³/2π)} = 1.484 ≤ 1.495. For T ≳ 2·10³, L_cert exceeds 1.495 on S_L(4): not a contradiction (§1 Remark: the class excludes the low-frequency mass where Ω < 0, which is what Y1's doubly exponential collapse lives on) |
| FC-4 law ≤ ceiling | **PASS** | Λ̄ ≥ ρ_hi at all 121 points (min ratio 1.0083) |
| FC-ζ (i) | **PASS 48/48** | Arb lower end of W_T(φ)/‖φ‖² ≥ the H-C floor at every cell (e.g. T = 3·10¹², L = 3.094: W ∈ [22.597, 28.285] against floor 0.017) |
| FC-ζ (ii), ζ half | **PASS 48/48** | min W_lo/log(T/2π) = 0.84 (needed ≥ 0.4) up to L_ceil + ½. ζ's true phases are far from aligned |
| FC-ζ (ii), aligned half | **PASS 16/16** | aligned member negative at every cell with L > L_ceil (e.g. −16.82 at T = 3·10¹², L = 3.69) |
| FC-ζ (ii), Liouville half | **PARTIAL MISS** | negative in 11/16 cells. Still positive at L_ceil + ¼ for T = 10⁴, 10⁸, 3·10¹² (about +1.8 to +2.0): the Liouville witness's own ceiling is ¼–½ higher than the aligned one |

Files: out/fczeta.json 8da0e555 and out/dh.json 4d5bf3bb.

## 8. Calibration and known limits (KT items 5–6)

- **Closure rule (i)–(v)** (CORE :38–54), by the laws' hypotheses (PROVED, trivial).
  - DH, EP5/EPQ2: FAIL Lemma H4 (c ∉ C_T: not supported on prime powers, or |c| > Λ). Theorem C_T is silent on them.
  - TW, G, BDR/PT2: FAIL at the explicit formula (Lemma H1 needs ζ's FE and pole).
  - N8/ζ_A: |c| ≤ Λ fails where the weights exceed it.
  - (ii) ζ_K: not applicable (degree 1 here). (iii) Weng W: no Euler product, so out of class; scope, not detection.
  - (iv) W_T: no exchange-rate claim. (v) No Weng lift used.
- **Minimal-pair clause (vi)** (rk2/B fad25f25): not applicable. There is no degree-2 pair here; for DH the refusal is at the prime
  side, as (vi) asks.
- **Beurling/BDR.** Generalised primes are not rational prime powers, so they are outside C_T.
- **Planted counterfeit.** The aligned member IS the counterfeit: it has ζ's archimedean factor, ζ's pole and an Euler-product
  pattern. Certification refuses it beyond L_ceil (FC-4, FC-ζ).
- **Known limits.**
  - Classical region and VK: the laws exclude LESS than the classical region (§5), so they are consistent with it.
  - Ω-results: realised prime-sum sizes ≍ (log T/log log T)^{1/2} (resonance) are below the ceiling's ≍ log T. Theorem R is
    consistent with GS Theorem 2's alignment scale y ≍ log T log₂T/log₃T.
  - AH: certification is pointwise in T and uses no correlation statistic.
  - (Phase): Theorem O_T is analogous to (Phase) in height form; phase-agnostic laws stop at the ceiling.
  - Density form: weaker than Ingham, Huxley and GM (§6).
- **(Derived sign lost), CORE :104–127.**
  - (i) is avoided: no multiplicative-weight form appears.
  - (ii): the sign is supplied by the archimedean completion at height T (log(T/2π)). The pole factor is negligible there
    (Lemma H2, O(e^L/T²)).
  - **Class-uniformly**, the prime term sets the worst case: the aligned member kills the sign at e^L ≈ log T (Theorem O_T).
  - **At ζ's true phases** the prime term is indefinite and often POSITIVE.
    - FC-ζ: in 26/48 cells the Arb lower end W_lo exceeds log(T/2π), so ⟨P^{c_T}φ, φ⟩ < 0 rigorously and ζ's primes ADD
      positivity.
    - Examples: +1.39 at T = 3·10¹², L = L_cert = 3.094 (cosh, η = ½); +1.92 at T = 3·10¹², L = 3.6875 = L_ceil + ½; +1.36 at
      T = 10⁴, L = 2.5 (sinh).
  - ζ keeps the sign beyond L_ceil only through misalignment, which RH implies and which is not derived here.
  - So the construction is not a prime-derived sign and does not meet the pattern's refutation clause. The phrase "primes never
    supply positivity" (withdrawn from SYNTHESIS_RK, bb S-1) is NOT claimed: this memo's own data contradict it at ζ's phases.

## 9. KT-RK3 scoring (PLAN §4, v1.1, IN FORCE, c3709403)

- **P-1 (bb).** W_T lives on the localised cone S_L(κ)e^{iT·}, a U_{L,K}(T) with K ≍ κ² and tail cost E_κ. It is NOT on V_L (§1
  Remark). Certification and detection share the class.
- **P-2.** The "how often" step uses moments of short Dirichlet polynomials (§6); GM is used as a comparison only.
- **P-3.** The race prediction is failable (D-1). The O(1) gap persists as η → ½ (0.707 → log 2), as bb predicted.
- **Item 5.** DH is refused at the Euler-product input (FC-1) and through the margin (FC-2).

| item | status |
|---|---|
| 0 Statement exact | No exclusion claimed. Exact laws: Theorem C_T (all T ≥ 2πe², log(T/2π) ≤ 3021, S_L(4)); Theorem O_T; Theorem G_T (gaps 0.707 / 1.562 / 0.636 for all η ∈ (0, ½]); Theorem E_T (measure T^{1−η/2+o(1)}, A′-isolated zeros) |
| 1 Labels | Every step labelled. Load-bearing: CITED-RECORD Ω monotone (Y1 C4), Binet (W1C 3.2), W1C (∗)/A′ and the density step (bb ✓). CITED-READ: GS Lemma 6.1/3.1, Bellotti Thm 1.5, DWWZ Thm 1.1, CS Thm 1.1, Soundararajan Thm 1, GM Thm 1.2, TTY Thm 47 / Table 2. FROM MEMORY only the MVT remark (not load-bearing) |
| 2 Uniformity | C_T and O_T are theorems for every T in range (finite L-grid + explicit E). G_T is certified on an ℓ-grid with cell-end monotone bounds. E_T is proved with o(1) |
| 3 No circularity | (3a) No input on Σ p^{−1/2−iT} at polylog length is used. Certification uses |c| ≤ Λ only; the density form uses a self-proved moment bound. (3b) Dirichlet CITED-READ with constants (GS Lemma 6.1); Theorem R values exact. (3c) Euler-product input named: Lemma H4's |c_T(n)| = Λ(n) supported on prime powers |
| 4 Detection | W1C Theorem A (valid 4.7/33.1), (Iso)/A′ CONDITIONAL. Lemma H6 bounds every Ξ̄-law below. Detection is not proved unconditionally; nothing is claimed from it |
| 5 Calibration | §7 and §8: FC-1 (DH refused at the Euler-product input), FC-2 (and through the margin), FC-4, FC-ζ. Closure (i)–(v) by hypotheses. Liouville half a PARTIAL MISS |
| 6 Known limits | §8: below classical/VK, consistent with Ω-results, AH, (Phase); density weaker than Ingham, Huxley, GM |
| 7 Governance | bb: PASS (CONFIRMED), REVIEW_RK3_H0 5686710c. Nothing leaves the team without the user's word. |

**Gate: NO.** Early stop (a), PROVED: the single-height window method (class 𝓛_T(κ)) is capped at L_ceil(T) =
log log(T/2π) + O(0.12), and that is strictly below W1C detection at every η. **Early stop (b), KT1: not triggered** (no fitted per-T
parameter; E_κ is explicit).

**Proposed record sentence (for the lead, not applied):**
> RK-3 H0: at height T, a phase-uniform certification of ζ's height-localised Weil form reaches e^L ≈ log(T/2π) (c_cert → 1, no
> pole cost). The aligned (height-0) pattern caps every such law at e^L ≈ log(T/2π) (Theorem O_T). W1C detection needs
> e^{2ηL} ≥ 2 log(T/2π) + 12, so the gap is ≥ 0.70 in L at every η (log 2 asymptotically) and the method excludes nothing, not even
> the 1-line. Dirichlet realises bad patterns only on p ≲ log T log log T at heights where they are harmless (Theorem R). Beating the
> ceiling needs non-alignment of p^{iT} on p ≲ (log T)², which RH implies and the VK gap leaves open: the ζ face of the least-split-prime
> problem. The almost-all-T form reproduces at best Titchmarsh 9.19A (T^{3/2−σ}), weaker than Ingham.

## 10. PREREG predictions against outcomes

| prediction (PREREG 1a423e30) | outcome |
|---|---|
| E₄ ≤ 0.02 for T ≥ 10⁶ | **HIT** (0.0133) |
| L_cert(3·10¹²) ∈ [3.0, 3.15]; L_cert(10²⁰) ∈ [3.5, 3.75] | **HIT** (3.094; 3.641) |
| L_cert ≤ 1.5 for T ≤ 1.8·10³ | **HIT** (≤ 1.484) |
| c_cert ∈ [0, 0.35], → 0 | **HIT** ([0.014, 0.282]) |
| ρ/e^L ∈ [0.75, 1.05] on [3, 8] | **PARTIAL MISS** (1.120 at L = 3, 1.082 at L = 4; ≤ 1.05 from L = 5) |
| c_O ∈ [−0.1, 0.35] | **PARTIAL MISS** ([−0.114, 0.056]) |
| FC-4 PASS, L_ceil − L_cert ∈ [0, 0.5] | **HIT** ([0.016, 0.36]) |
| y_real ≍ log T log log T, y_ceil ≍ (log T)², ratio → 0 | **HIT** (0.048 → 0.0073) |
| D-2 FAIL | **HIT** |
| c₀ ∈ [0.55, 1.2]; closed form ∈ [1.3, 2.6]; c₁ ∈ [0.25, 0.9] | **HIT** (0.707; 1.562; 0.636) |
| no overlap | **HIT** |
| density T^{1−η+o(1)} ⇒ T^{3/2−σ} | **PARTIAL**: proved route gives T^{1−η/2+o(1)} (k = ⌊log T/(2 log N)⌋, off-diagonal ÷ V^{2k}; bb R-1). T^{1−η} = T^{3/2−σ} needs the MVT (FROM MEMORY, k ≤ log T/log N). Both weaker than Ingham, as predicted |
| L_cert(T) nondecreasing in T (H-C) | **HIT** (E_κ decreases in T; samples monotone; bb N-5) |
| §4 expectation: primes consume the sign "(they never supply it)" | **MISS** (FC-ζ: 26/48 cells, ζ's prime term provably adds positivity; bb R-2) |
| FC-1, FC-2 (margin ≥ 1.5), FC-3 PASS | **HIT** (FC-2 margin 2.14) |
| FC-ζ (i); (ii) ζ ≥ 0.4ℓ; members negative beyond L_ceil | **HIT; HIT; PARTIAL MISS** (Liouville 11/16) |

## 11. OPEN

1. **Sharp detection at height T.** Lemma H6 bounds every Ξ̄-law. A true-Ξ law (actual Re ζ′/ζ(1 + δ + iT)) could have c_det below 2.
   - The unconditional lower bound I can prove degrades as a → ½.
   - Near the 1-line, VK's ζ′/ζ ≪ (log t)^{2/3+ε} (FROM MEMORY) would give c_det ≥ 2 − o(1).
   - A sharp detector (true crossing) is OPEN, as in RK-2 §11.1. Even meeting the ceiling it would touch only η = ½ (the 1-line).
2. **Multi-height laws** (outside 𝓛_T; positive-mindset attempt A1, SKETCH). The 3-4-1 coupling of c₀ (the pole), c_T and c_{2T}
   bounds the ANTI-aligned direction only, and at window scale e^L ≈ log T it is no better than trivial. The classical region works
   at weights n^{−σ}, σ − 1 ≍ 1/log T, i.e. windows L ≍ log T, which is outside window positivity. Whether a coupled class certifies
   anything at L ≫ log log T is OPEN; the expected answer is de la Vallée Poussin at best.
3. **VK as input (attempt A2, SKETCH).** VK's saving reaches the needed e^{−L}log T only at L ≍ log T, i.e. it reproduces the VK
   region itself. Not pursued.
4. **The ζ-specific question (D-2).** Can p^{it}, p ≤ (log t)², be near-aligned at some t? Implied impossible by RH; open
   unconditionally in the sources read. A search beyond those six sources was not done; a literature read for "short Euler
   product / alignment of p^{it}" lower bounds on alignment heights is the obvious next step.
5. **Range.** Theorem C_T stops at log(T/2π) ≤ 3021 (Λ̄ needs ψ beyond e¹⁶).
6. **The Liouville ceiling witness** sits ¼–½ above the aligned one. A better odd witness (or the Perron vector) is not computed.
7. **E_T explicit constants** (o(1)) and the A′-isolation restriction: the cluster case is W1C-B2, still SKETCH.
8. **H1 (numerics) is next per PLAN.** The certified-ladder calibration at DH's heights should register that our law is silent on DH
   (FC-1) before any run.

## 12. Files (rk3/H/; md5 first 8)

- **Code.** h0_lib.py be9feefd (verbatim lines 1–100 of rk2/A/a0_lib.py 1c86f91a); h0_run.py b00d5394, as run for all stages; the
  law/ceil code was unchanged by the later post and dh edits. out/run_ceil.sh 87e69066.
- **Outputs.**
  - law.json d6a3b49f;
  - ceil_{even,odd}_{0.45,0.5,0.55}.json: 6d7385be, 9271919a, af9bd8f3, c65f5a26, 3533c4eb, 47402131;
  - post.json 7084b2cf, post.out e496ee7b;
  - fczeta.json 8da0e555;
  - dh.json 4d5bf3bb;
  - theoremR.out 56440228.
- **Pre-registration.** PREREG.md 1a423e30. PREREG_LEAD.md dedab6e6 (unedited).
- **Environment.** python-flint 0.9.0 ([local venv]), prec 128–320, BLAS threads 1, ≤ 2 concurrent workers. Disk
  172 KB.
