# CMP-2 R0 review log (bb; append-only): freezes acknowledged, and checks at source

*Every entry is an AI review by bb, NOT an operator read-back.*

## Entry 1 (2026-10-25, night): the RS 1962 inputs

**The freeze is ACKNOWLEDGED (KT item 2).**
- cmp2/r0/rs_table_I.json is `2fc5051eabfbb43df7fea0b63dfd7101`, verified on disk.
- bb keeps a read-only copy at [auditor's tree]/review_cn1/cmp2/frozen/rs_table_I_2fc5051e.json (chmod 444).
- From this entry on, the lead may compare it with v6.1's parameters.json rs_table.

**The source.** cmp2/refs/rs1962.pdf is `357d126e`, as stated; the user supplied it.

**Table I, independently read by bb: all 120 rows MATCH.** bb read every row of printed p. 90 itself, from the page image
rs_p90-27.png, and compared each one with the frozen JSON: b, m, the mantissa of 10ⁿε, and n.
- This covers all three columns: b = 18.4–60, 62–700 and 725–5000.
- The b = 5000 anomaly (4.9163·10⁻⁶ > 4.0977·10⁻⁶ at b = 4900) is AS PRINTED. It is weaker but valid, and outside our
  range.
- **Status: REPRODUCED-independent** (two readers; bb from the image).

**Theorem 6, read by bb from the p. 70 image (rs_p-07.png):**
- (3.21) is log x + E − 1/(2 log x) < Σ_{p≤x} (log p)/p for 1 < x;
- (3.22) is the upper bound for 319 ≤ x.
- E is NEGATIVE. The OCR of (2.11), at rs1962.txt:97, drops the minus sign; line 590 shows −1.33258 22757 33220 87, and
  E = −γ − Σ_p log p/(p(p−1)).

**The lead's finding is CONFIRMED.**
- v6.1's (6), A(x) > log x − 1.334 − 1/(2 log x) for x ≥ 319 (proof.tex:141), is weaker than RS (3.21), which holds for
  every x > 1. The free gain is 1.334 − 1.3325823 = 0.0014177 in the intercept, wherever (6) enters.
- v6.1 says 1.334 "follows from their Theorem 6 and the explicit prime sum at 319". (3.21) needs no such step. Record
  that in R0's notes; the reason is not material.

**bb also checked RS1962_CITED.md (`a99ada53`)** against the p. 70 image: Theorem 4 (3.14)–(3.16) and Theorem 6
(3.21)–(3.24) are as transcribed. bb did not view the p. 71 image (Theorems 9 and 14) in this entry.

## Entry 2 (2026-10-25, night): the RS comparison after the freeze, and X1 v2

**The RS comparison is CONFIRMED by bb's own code.**
- v6.1's parameters.json rs_table has 57 rows, b = 18.4 … 125.
- They are the ordered prefix of bb's read-only frozen copy of 2fc5051e, and all 57 values are equal as exact fractions,
  with 0 mismatches.
- So three readers agree on Table I: v6.1's input, the lead's frozen transcription, and bb's image reading.
- **Status of the rs_table input: CITED-READ, REPRODUCED-independent.**

**X1 v2 is VERIFIED.**
- **X1_DESIGN.md** is `b4a33e62`. The diff against v1 (62a900d3) is exactly:
  - X1a: the even-cosh K bound and the even-sinh ∂_νK bound, with the 1/x term dropped;
  - X1b: the log factor's maximum over v₋ and v₊;
  - "both decrease in x";
  - the header.
- **x1_modes.py** is `63003abf`. The diff against c9ed9b6f is check 2 only, which now computes the cited bounds.
- **bb's rerun from /tmp** exits 0 (bb_rerun_x1_modes_63003abf.out `a16d8e7a`). Check 2 prints 1.00166, 1.00169, 1.00176 and
  1.00198 for K, and 1.00829, 1.00833, 1.00845 and 1.00882 for ∂K, which equals bb_x1_design_check.out.
- **X1c is RESOLVED.**

## Entry 3 (2026-10-25, night): R0 notes part 1 (cmp2/r0/R0_NOTES_s2_s3.md 886abe72)

**What bb did.**
- Read the notes to EOF, and the v0→v1 diff (ffea0680): the q = 15 case, the reason for distinctness, and the concavity
  written out.
- Checked every step against first principles and against v6.1 proof.tex:96–307 (read only).
- Ran truth tests on real fields: bb_r0_s3_truth.py `0adb8836`, output `2af63124`, in cmp2/bb/.

**Verdict: SOUND, with one medium gap (N1) and four low notes (N2–N5).**

**Verified step by step:**
- **§1(a),(b).** The norm obstruction; p > q/4 because q is odd; the 4 | q and composite cases (√q < q/4 ⇔ q > 16); the
  q = 11/15 cases; q ≡ 3 (mod 8) from (D/2) = −1.
- **§2.**
  - The covolume v and the tiling, with covering radius ρ = ½√(1+v²).
  - Both disk bounds. The annulus bound: the R² terms cancel when √U ≥ R, and the 2πR²/V constant covers the clamped case
    √U < R, so the stated error is valid in all cases.
  - Ideal sublattices: covolume vm and radius ρ√m.
- **§3.**
  - The membership facts: α ∈ dO_K ⇔ d | a, b; α ∈ P_j would force p_j | p.
  - The Bonferroni weight w(k) = (k−1)(k−2)/2 ≥ 0, and coprime I ∩ J = IJ.
  - The Möbius expansion, and the sign rule.
  - The constants: Π(1 − r⁻²) = 768/1225, Π(1 + 1/r) = 96/35, and 16 divisors.
  - The constant term: 32πρ²/v·(1 + m0(m0+1)/2) = 8π(v + 1/v)(…), so C = 2π(v₊ + 1/v₊)(…) after dividing by 4.
  - A at v₋, B with 2πρ/v = π√(1 + v⁻²) at v₋, C at v₊.
  - The inert-prime criterion G > 0 (the ramified q < U).
  - Concavity: f″ = e^{−x/2}((x+c)/4 − 1) and e^{−x}(x+c−2).
- **§4 (the rank lemma).** Nodes distinct mod p0 (|p0β| ≥ p0 > 2T); Frobenius = conjugation mod an inert p0; chain rule in
  characteristic p0; distinct exponents r + p0 s; deg ≤ RS − 1; multiplicity ≥ J because k! ≠ 0 for k < J ≤ p0;
  nJ ≥ CR·R/9 = (3/64)R² = tR² ≥ RS; Δ = N(D) ∈ Z_{>0}.

**A\*, B\* and C\* are CONFIRMED at source.** proof.tex:237–241 reads B\* = (π/4)√(1 + v₋⁻²)(96/35)(1 + z + (z²−z₂)/2),
exactly as the lead read it. The .tex is clean; only the PDF text layer garbles the radical.

**The truth tests (real fields; all PASS):**
- **(a) Annulus bounds against exact lattice counts.** At q = 163 and 571, for O_K, 3O_K and 7O_K, over 4 (U, κ) each:
  every count is inside area ± err, and the largest |count − area|/err is 0.22.
- **(b) The §3 sieve on the TRUE h = 1 field q = 163,** with v6.1's selection of split primes (b > 0, 2a + b > 0,
  gcd = 1, Q < (q/4)²):
  - all 123 candidates are prime AND split. They are values of Euler's n² + n + 41: 41, 43, 47, 53, ….
  - With n = 3 (41, 43, 47) and inert r = 11, 13, at four (U, κ) from (2000, 1.5) to (60000, 1.05):
    4·#split ≤ the exact Bonferroni-weighted annulus sum (244 ≤ 250, …, 516 ≤ 760), and #split ≤ A(κ−1)U + B(1+√κ)√U + C.
  - The last check is loose at these U, because C dominates. It is a sanity check, not a sharpness check.

**N1 (medium): the selected split primes p_j are not derived.** §3 says "n fixed small split primes p_j", and the
uniformity bullet uses p_j(q) = Q_q(a_j, b_j). But nothing shows that Q_q(a_j, b_j) IS a split prime for every q in the
band. That is load-bearing: the sieve uses the two prime ideals above each p_j. Add the derivation (v6.1 has it at
proof.tex:181–193):
- Choose (a, b) with b > 0, 2a + b > 0, gcd(a, b) = 1 and Q_{Q1}(a, b) < (Q0/4)². Since Q_q increases in q, this gives
  Q_q < (q/4)² for every q in the band.
- **Prime.** A composite norm below (q/4)² has a prime factor ℓ < q/4. That ℓ is inert, so ℓO_K is prime. A prime
  ideal of norm ℓ² then divides (α), so ℓ | α, which means ℓ | a and ℓ | b. That contradicts gcd = 1. (If N(α) = ℓ·m and
  ℓ is inert, then ℓO_K | (α).)
- **Split, not ramified.** A generator of the prime above q has a + b/2 = 0, which 2a + b > 0 excludes.
- **Distinct.** The quadrant (b > 0, 2a + b > 0) contains exactly one of α, −α, ᾱ, −ᾱ.

bb's truth test (b) checks this at q = 163, but the notes need the proof.

**Low notes:**
- **N2: §1(c), the case α = −ᾱ.** Here N(α) = q b²/4 = q a² (b = −2a), which IS prime when a = ±1, namely N = q. The
  correct reason is that this would make p = q, the ramified prime, not a split p. As written, "is a prime, which is
  impossible" is false.
- **N3: §3, uniformity in z and z₂.** The right reason is that 1 + z + (z² − z₂)/2 = 1 + Σ_I y_I + Σ_{I<J} y_I y_J, with
  y_I = N(I)^{−1/2}, is increasing in EACH y_I. So evaluate z and z₂ at the SAME smallest norms. "The terms are positive"
  would wrongly suggest minimising z₂, which enters with a minus sign. The same applies to u and u₂: use the same
  (largest) norms for both, as the notes do.
- **N4: §4, the field of the row combination.** State that the coefficients c_{r,s} lie in F_{p0²}: the argument is a
  rank statement for the REDUCED matrix. A nonzero reduced minor lifts to a nonzero minor D ∈ O_K.
- **N5: §3, the θ-bounds dlow and cup.** These are only named so far. In part 2, derive v6.1's form from RS at source:
  Table I (ψ) together with Cor. (3.39), 0 ≤ ψ − θ < 1.02√x + 3x^{1/3}, plus (3.14), (3.15) and (3.32). Include the
  uniformity "for log x ≥ m ≥ b".

## Entry 4 (2026-10-25, night): part 1 fixes, and R0 notes part 2a (§4.1)

**Part 1 is now `8da0f889`.** The diff against 886abe72 is exactly N1 (the p_j split-prime derivation), N2 (N = q a²,
the ramified prime), N3 (the same smallest norms) and N4 (F_{p0²}, and the lift to D ≠ 0). **All are APPLIED and
correct.**

**Part 2a is `0dfd0075`; check_s41.py is `f47d78e1`.**
- **What bb did.** Read both to EOF and checked every step against first principles and against v6.1 proof.tex:308–429.
  bb's rerun from /tmp exits 0 with "failures = 0" (bb_rerun_check_s41_f47d78e1.out `98e8d427`).
- **bb's own test** is bb_s41_small_prime.py `b3b5979b`, output `f984d994`, in cmp2/bb/.

**Verdict: SOUND, except for one false intermediate step (M1, medium).** The final formula still matches v6.1's (20).

**Verified:**
- **§1.**
  - The row change. The j-th expansion term is z^{r−pj}w^{s+j}, with r − pj ≥ 0 and s + j ≤ S − 1, so it is a
    combination of original rows with strictly larger s. Ordered by s descending, the change matrix is unitriangular, so
    the full RS-row minor is unchanged.
  - Divisibility. z^p − z̄ ∈ pO_K, and ∂^j z^p = p!/(p−j)!·z^{p−j}, so by Leibniz each row is divisible by p^a.
  - The normalisation. v_p(N(D)) = 2v_{pO_K}(D), and log Δ/(NR) ≥ Σ e log p, since 2Σa = e·NR.
- **(A)** min(x, y) = Σ_{h≥1}[x ≥ h][y ≥ h]; and **(B)** f's closed form.
- **(C)** Σ_j min(k, j) = Sk − k(k+1)/2 for k ≤ S, and is dominated by the parabola for k > S. Then k(k+1) ≤ (r/p)(r/p + 1).
- **(D)** from (A), with every (R − ph) > 0.
- **(E)**, and δ_a vanishing at both ends of its piece and concave.
- **G_floor.** The Stieltjes integration by parts, with the boundary terms 0. **(F)** was re-derived by hand:
  - ∫u δ′ = [log u − a(a+1)u²/2] gives ½ log(1 + 1/a) − 1/(2(a+1)), and the decreasing part likewise.
  - The telescoping sums give A = (log 33 − H₃₃ + 1)/2 and B = (H₃₂ − log 33)/2.
- **§4.**
  - The tail: (R−1)(2R−1)/(6RS) < R/(3S) ≤ 1/(3(t − 1/M)).
  - B_H by partial summation: Σ_{p>P} log p/p² = −θ(P)/P² + 2∫_P^∞ θ/x³ ≤ 2c₀/P − θ(P)/P².
  - K₂ from p_j⁺ and Q1, since log x/x² decreases.
  - The decomposition Σ_inert = Σ_all − T(R) − Σ_{p≤H}, with the small primes' share at most a_H since f ≤ 1.
  - A(R) < 2 log R, via log R! ≥ R·A(R) − θ(R).
- **§5, at source.**
  - c(m): (3.15) gives 1 + 1/(2 log x) ≤ 1 + 1/(2m); Table I with θ ≤ ψ; and (3.32).
  - d(m): θ = ψ − (ψ − θ) with (3.39), giving 1 − ε_b − 1.02e^{−m/2} − 3e^{−2m/3}; and (3.14), only for m ≥ log 563.

**M1 (medium): §4's small-prime step is FALSE as written.** The notes say "(S − 1)/R ≥ t − 1/M (with
S = floor(tR) ≥ tR − 1 and R ≥ M)". But S ≥ tR − 1 gives only S − 1 ≥ tR − 2, i.e. **(S − 1)/R ≥ t − 2/R**.
- **bb's test.** For R ∈ [570, 20000], (S − 1)/R < t − 1/R at 19,127 of 19,431 values of R, starting at R = 570. So the
  step fails even with M = R.
- **The repair.** With t − 2/R ≥ t − 2/M, the small primes contribute ≥ W_H − 2θ_H/M DIRECTLY. That is v6.1's 2θ_H/M.
- **What to delete.** The notes' second θ_H/M, "the cost of the 1/R terms is θ_H/M again", has no source. Removing the
  small primes' share from the main term is already conservative through f ≤ 1 (a_H), and costs nothing in 1/R.
- **So** the final (20) is right, but the derivation reaches it through two compensating errors. Fix the text.
- **The correct inequality checks out:** e(R,S,p) ≥ t − 2/R − pt²/3 for all p ≤ 19, with 1,608 exact checks and 0
  failures.
- Add this check to check_s41.py. Its absence is why the slip got through.

**Low notes:**
- **L1.** (D)'s justification, "every k reaches S − 1", is imprecise. The formula follows from (A) because
  p(S−1) ≤ R − 1 makes every (R − ph) positive, for h ≤ S − 1.
- **L2.** "The (R−1)/(2RSp) loss sums to about …" should read "at most": Σ_{p≤R} (log p/p)(R−1)/(2RS) ≤ A(R)/(2S) ≤
  log R/(tR − 1) ≤ log M/((t − 1/M)M) for R ≥ M, since log R/R and 1/(t − 1/R) both decrease.
- **L3.** T(X) = 0 EXACTLY for X ≤ q/4. The ramified q > X contributes f(q/X) = 0, so "apart from q" is not needed.
- **L4.** G_floor uses d* and c* for x ≥ M/33, i.e. m = log(M/33). If neither d-form applies (Table I needs m ≥ 18.4;
  (3.14) needs m ≥ log 563), take d* = 0, which is valid since θ ≥ 0. Then G_floor = max(0, −Ac*) = 0. Say so, so that
  the code never uses an invalid form.

## Entry 5 (2026-10-25, night): parts 2b, 3 and 4; the (32) query; the band-1 FREEZE; exactify()

**The evidence,** in cmp2/bb/:
- reruns from /tmp: check_s42 (994,296 entries, 0 failures) `7c22c646`; check_s43 (0 failures) `911fb91e`; check_s5
  (0 failures) `d17b1fb6`;
- bb_gs_check.py `d7fde48f` / .out `4dfe599a`.

**Part 2a fixes (2da38d46; check_s41 c3a2b318):** M1 and L1–L4 are APPLIED. Check (G) passes with 0 failures.
- One small correction to the wording: the control's 19,135 counts (R, p) pairs over R ∈ [570, 3000] × 8 primes, whereas
  bb's 19,127 counted R values over [570, 20000]. The two are not the same count, so "matches" is not the right word.

### Part 2b (R0_NOTES_s42_s43.md 8bfbf3cd): SOUND as mathematics. Four findings.

**Verified by hand:**
- **The extended change.** G preserves r + ps and raises s; H1 and H2 lower r + ps; all monomials stay in the rectangle.
  The order (r + ps ↑, s ↓) is injective, so the change is unitriangular.
- **The c simplification.**
- **The Hasse–Leibniz loss count:**
  - G loses only at order p, since C(p, j) ≡ 0 for 1 ≤ j < p;
  - H1 loses at order 1 (p²z^{p²−1} − 1 is a unit) and at order p² (v_p C(p², j) ≥ 1 for j < p²);
  - H2 never loses, since its z-derivatives are 0.
  - L picks the cheapest losses first, so it is the maximum.
- **V1 ⇒ V2.** For k ≥ c, by superadditivity; for k < c, since floor((c−k)/p + k/p) ≤ (c−k) + floor(k/p).
- **V3.** From floor(k/p) ≥ k/p − 1 and floor(c/p) ≤ c/p.
- **The coupling.** A sum of positive parts is at least the positive part of the sum, taken over all N rows.
- **A_p,** by direct integration: t/2 − pt²/2 + p²t³/6 over p²t gives 1/(2p²) − t/(2p) + t²/6.
- **Monotonicity, and the factorial step.** O_K/l^e ≅ (Z/l^e)² gives s! | (ᾱ)_s; v_l(N D) ≥ 2·Σ.
- **The links to T, through (B):**
  - rows: (S/R) f(l/S)/l;
  - columns: the average over chosen orders is at least the average over k < K₀, since floor(k/p) is nondecreasing and
    N/n ≥ K₀.
- **G_fb's scale inequalities.**
- **bb checked (26) G_res, (27) G_coup and (28) G_fb** from the notes' ingredients, with the factor 2 from v_p(N D) = 2v.

**B1 (medium): the exact forms of (24)–(28) are not derived in the notes.** The notes say they "match v6.1's (25)–(27) in
structure" and that the ε-bookkeeping is "to be reproduced in code". The code now exists. Unless the notes derive these
forms, the code transcribes v6.1's formulas, and for those terms independence is lost. Add, in the notes:
- **The column-order means.** bb's derivation:
  - write N = Qn + r₀; then mean floor(i/n) ≥ (N/n − 1)/2, because the difference is r₀(n − r₀) ≥ 0;
  - so the mean is ≥ (b₀R − 1)/2;
  - the upper bound is ≤ R/9 − (N/n − 1)/2 ≤ j*R, using J ≤ R/9 + 1 and ½ ≤ R/M.
- **G_small's two pieces:**
  - the b-term: Σ_s floor(s/p²) ≥ Σ(s − p² + 1)/p² gives (t − 2ε)/p² − 2ε(1 − 1/p²) ≥ (t − ε)/p² − 3ε;
  - the column e ≥ 2 term: give the same kind of derivation.
- **G_res, G_coup and G_fb,** written out.
- **Then check that the code implements OUR forms.**

**Low notes:**
- **B2: the cell argument.** "(x − py)₊ varies by at most (1 + p)/R" is two-sided, and would give an error of
  (1 + (1+p)/p²)/R. The stated (1 + 1/p²)/R needs the ONE-sided bound on the cell, (x − py)₊ ≤ (x_r − py_s)₊ + 1/R, which
  holds because x ≤ x_r + 1/R and y ≥ y_s. Fix the reasoning.
- **B3: check coverage.** check_s42 uses k < 2p + 2, so the H1 loss at order p² is exercised only at p = 2. Extend k to at
  least 10 for p = 3.
- **B4: L ignores the cap a on the number of G losses.** That is conservative; say so.

### Part 3 (R0_NOTES_s5.md 32c1b05e) and the (32) query

**The query, answered at source: there is NO discrepancy.** proof.tex:707–711 reads
`\left((t-\varepsilon)\left\{\frac14-\delta+\frac{3\delta^2}4-\frac{\delta^2}2\log\delta\right\}+\frac\varepsilon2\log\delta\right)_+`.
- So (ε/2) log δ is OUTSIDE the braces, which is exactly the lead's form. Only the PDF text layer is ambiguous.
- Hence the FREEZE's "deliberate difference (b)" is not a difference. Drop it from the list.

**Verified by hand:**
- **(P).** log(r!/(r−k)!) ≤ ∫_{r−k+1}^{r+1} log x dx = k log R + R·F(u, k′). The clip is harmless at z = 0, where
  r − k + s = 0. The u ∈ [k′, 1] requirement holds since k ≤ r.
- **ψ.**
  - g′ = log a + (1−τ) log u − log(u−k), and g″ < 0;
  - the critical value is τu + (1−τ)k log u − k, by substitution;
  - the a ≥ 1 − k branch;
  - I(0) = 2τ²/(2τ+1).
- **B, a short proof (not written in the notes).** Since ψ decreases in k and increases in a, the infimum over k ≤ j is the
  limit a → 0 at k = j. There u → k, so ψ → −(1−τ)k(1 − log k), and k(1 − log k) increases on (0, 1). Add it to the notes.
- **The row terms.** Σ(r + s) over 2/(R²S) gives (1 + t) log T. The right Riemann sum of the decreasing φ is ≤ −3τR²/4,
  giving −3τ/2. The −log a terms give 2 log M/M.
- **The assembly.** β = 1 + t − 2j*; the log R coefficient is β/2 + 2j* = 1 − α; 2 log N!/(NR) ≤ 2 log(tR²)/R.

**G1 (medium): the G_s derivation is wrong as written, but the result is right, through two compensating errors**
(bb_gs_check).
- **What the notes do.** They take α as a RADIUS (a ≤ α), claim λ(α) ≥ (α − δ)₊, integrate over [δ, 1], and carry no
  factor 2 from Δ = |D|².
- **The first error.** In the radius variable, v6.1 proves only λ(a) ≥ (a² − δ)₊. At sample parameters (e = 0.02,
  δ = 0.1147), λ(0.8) = 0.542, which is ≥ (a² − δ)₊ = 0.525 but < (a − δ)₊ = 0.685. So the notes' claim is FALSE.
- **The correct route** is 2∫_{√δ}^1 ((t−ε)(a² − δ)² − ε)/(2a) da. The substitution w = a² turns it into exactly the
  notes' ∫_δ^1 ((t−ε)(w − δ)² − ε)/(2w) dw: the factor ½ from dw/w cancels the 2.
- **Numerically,** all three agree to 15 digits: 0.00335737280541119 at δ = 0.3, and 0.000494817415330021 at δ = 0.6.
- **The fix.** Write it in the radius variable with the factor 2, or define α as the area variable a² explicitly.
- This is the same pattern as M1. Checking the closed form by quadrature checks the calculus, not the set-up.

**G2 (medium): un-derived constants in §3, "in outline".**
- **What is missing.** λ(a), the lattice-cell error 5e/(3(1 + e)), the geometry (28) (r*, e, ν, b₀ and g, with ρ/√v
  monotone), and D*'s ε(I(0) + B) term.
- **K(j).** The notes take v6.1's closed form (29) as numerically checked and not derived. The code must therefore EITHER
  use certified quadrature of our own I(k), OR derive (29).
- **Why it matters.** Without these, the code implements v6.1's formulas for these terms. Same issue as B1.

### Part 4 (R0_NOTES_s6.md ccf5f858): SOUND

**Verified:**
- **K′** is exactly the rearrangement of (20) plus the gains against (33).
- **The A(R) bound.** A(R) > log R + E − 1/(2 log R) ≥ log R + E − 1/(2 log M) gives K = K′ − E + 1/(2 log M), which is
  0.0014177 better.
- **The transfer.** R ∈ (U, κU], with T nondecreasing and α > 0.
- **The q-uniformity.** It needs β/4 ≤ γ. The other q-dependences are band-uniform: g and D* at v₊, K₂ at Q1, and G_fb
  through log Q0/Q0.
- **The affine rounding.** Rounding A down is valid since x > 0.
- **The envelope.** max(0, Y − c) ≥ max(0, Y) − c, and freezing endpoints is valid by monotonicity.
- **Φ = (L − γ log(Q1/Q0))₊** is band-uniform and nondecreasing; the stages are implications.

**One note on the code plan.** For the H′ comparison, ALSO freeze a v6.1-faithful configuration, with A(R) constant
1.334 and v6.1's E_A on the upper side. Our improvements then separate cleanly from reproduction.

**On "lead now, or a fresh agent after 10-28":** the code was written before this answer reached the lead, so the question
is moot.
- **For the record, bb would have preferred a fresh agent.** It would be blind to v6.1's L(x) segments, which the lead
  saw in E1, and that is what PLAN §4 item 2 assigned.
- **What compensates:** the freeze, bb's independent replay (KT item 5), C1a at 163, and comparison of segments only after
  the freeze.
- **The plan's sequencing should record that R0's code was written by the lead.** If that matters, it is the user's call.

### The band-1 FREEZE: ACKNOWLEDGED

**What bb verified.** cmp2/r0code/freeze/FREEZE_band1_2026-10-25.txt is `8ad82734d6511829c38bf84c3d42a790`, read-only. Its
code is primes `7400fee9`, sieve `1eb90476`, assemble `f447ee39` and outer `e5abd479`. The imports show this set is
complete. bb keeps a read-only copy at [auditor's tree]/review_cn1/cmp2/frozen/FREEZE_band1_8ad82734.txt.
**From this entry on, comparison with v6.1 is permitted.**

**What the frozen numbers say:**
- Our lower bound is 10.9642896263182, against v6.1's 10.975413160309: **0.0111 SMALLER**.
- Our upper bound is 10.9649467936989; its main part, 10.9593706607106, equals the E1 rebuild exactly.
- **So our gap is −0.00065717: our independent computation does NOT certify [570, 580].**
- Our A(R) improvement raises L, so the L(x) shortfall against v6.1 is at least 0.0111.

**What to do next:**
- **Localise it, in this order:** per-row K, per-stage envelopes, then the L segments against
  certificate_570_580.json's segments.
- **Every fix must come from a DERIVATION, not from matching numbers.** The lead now sees v6.1's data, so record each fix
  with its derivation and re-freeze it under a new md5.
- **If the cause turns out to be in v6.1** (their L too large), it is a discrepancy in others' work and goes to the USER
  first. The user decides any contact and writes it. It is not stated as a finding until bb has replayed it.

### exactify() (frozen outer.py:85–93): SOUND, plus one rigour gap in the cells

**Why exactify is sound.** It rounds A down, D up, x0 up and x1 down. On the shrunken range, A′x − D′ ≤ Ax − D, since
x > 0. The frozen tail value A′x1′ − D′ is valid for x ≥ x1′, because A ≥ 0 and the envelope is monotone. Since h ≥ 0 and
L′ ≤ L, ∫hL′ is a valid lower bound. The signed expansion is the same function with exact data, so its precision needs only
log₁₀ S extra digits. (Cosmetic: both branches of the `A_` line are identical.)

**The rigour gap (low–medium).** selection_cells (outer.py:52–74) builds its cell breakpoints from FLOAT images,
float(x0.mid()) and float(x1.mid()). lower_bound then applies piece i on [a, b] without checking a ≥ x0_i exactly. A cell can
therefore start up to about 10⁻¹⁶ before a piece's proven range. The numerical effect is negligible, but a certificate
cannot contain it.
- **The fix:** use the exact arb endpoints as breakpoints, or clip lo = max(lo, x0_i) in lower_bound, using 0 (valid)
  on [a, x0_i).
- It does not change the frozen conclusion: the gap is negative either way.

**C1a.** The plan wired in C1a, the truth sandwich at q = 163, "from day one". The freeze does not report it. What is its
status?

## Entry 6 (2026-10-25, night): FREEZE v2 (f4adb6e4) and the localisation

**The evidence,** in cmp2/bb/:
- bb_dstar_check.py `e533d2a7` / .out `a06eb4b4`;
- bb_dstar_final.py `f1add286` / .out `4ed75d87`;
- bb's rerun of the frozen v2 outer.py, bb_rerun_freeze_v2.out `d4a59746`. It reproduces OURS: lower 10.9770900356326,
  gap 0.01214324193.

bb keeps a read-only copy of FREEZE v2.

**The diff** against freeze v1 is exactly the D* j-factor, the feedback (t − ε) factor, and the exact-start clip, in
assemble.py:29–31 and :80–85 and outer.py:104–106.

**Fix 1 (D* j-factor): CORRECT** by derivation. The cell error 5e/(3(1+e)) is incurred per derivative order, and J ≤ jR
(J ≤ R/9 + 1 ≤ R(1/9 + ε)).

**Fix 2 (feedback): CORRECT.** T_split ≥ max(0, Φ − log Q0/Q0), since log x/x decreases and f ≤ 1; then S/R ≥ t − ε.
Note that the code is UNCLIPPED, v = (t−ε)(Φ − log Q0/Q0) with no positive part. That is valid but slightly weaker when
Φ < log Q0/Q0. The message says "(…)₊"; align the text and the code.

**Fix 3 (exact-start clip): CORRECT.** The rigour gap is closed.

**M2 (HIGH for soundness; numerically tiny): D* has ε(I(0)+B) OUTSIDE the 2ν/(t−ε) factor (assemble.py:31). v6.1's (31)
has it INSIDE the braces (proof.tex:677–681), and inside is CORRECT.**
- **The derivation.** Σ_chosen Rψ ≤ R·νR·[R{K(j) + j(B + 5e/(3(1+e)))} + I(0) + B] − NRB. Normalised by 2/(NR) with N = RS,
  the I(0) + B term becomes 2ν(I(0)+B)/S = (2νR/S)·(I(0)+B)/R ≤ (2ν/(t−ε))·ε(I(0)+B). So it carries the same factor
  2ν/(t−ε), about 18.7.
- **The code's form is NON-conservative.** It makes K too small by (2ν/(t−ε) − 1)·ε(I(0)+B).
- **Measured on the frozen v2 code** in the v6.1-faithful configuration (OURS_A = False):
  - stage 0, rows a = 18–21: ours − v6.1 = −2.43536e-5, −1.20392e-5, −5.97125e-6 and −2.96860e-6. These EQUAL the
    predicted −(2ν/(t−ε) − 1)·ε(I(0)+B) to all printed digits.
  - FINAL D, all 36 rows: ours is below v6.1 at every row, from −2.4e-5 (a = 18) to −8.3e-12 (a = 53), which is the same
    effect propagated through the feedback.
- **So the "4.2e-12 match, from their decimal rounding" is mis-attributed.** Our faithful lower EXCEEDS v6.1's by 4.2e-12
  because of this non-conservative slip at the large-a rows the kernel weights. Their rounding is about 1e-14.
- **Impact.** The OURS gap of 0.0121432 is unchanged to about 1e-11. Still, a certificate cannot contain a
  non-conservative term. Fix it, and re-freeze (v3).
- **Expected after the fix:** the faithful per-row D should equal v6.1's at EVERY row, up to their 14-decimal rounding
  (ours ≥ theirs by at most about 1e-14). That is a row-level reproduction, which is much stronger than the outer-level
  match. Report the per-row table in v3.
- **The localisation message also said rows 18–22 differ by "exactly −0.00142".** In OURS they differ by −0.0014177 plus
  this D* residual, i.e. −0.001442 at a = 18. That number should have exposed the slip.

**L5 (low): per-stage comparisons.** With compare_band1's indexing, our "stages=0" differs from v6.1's
feedback_stages[0] by −0.17 to −0.64 for a ≥ 22, while rows 18–21 agree up to D*. So the two stage-0 notions differ, and
one of them may include a feedback application. Align the stage indices before using per-stage data to localise anything.

**Status.** [570, 580] is NOT yet "REPRODUCED". It is "reproduced at the outer level, modulo M2". After v3 it will be
"reproduced per row, pending C1a, C2, C3 and bb's replay (KT item 5)". C1a is next.

## Entry 7 (2026-10-25, night): FREEZE v3 (00431b07), and the scoping below 570

**FREEZE v3 is ACKNOWLEDGED.** The file is `00431b07214bf0a9ad77c767b0bb9bf5`, read-only, and bb keeps a read-only copy.
- **The code:** assemble `047adc49`. The diff against v2 (355c7a28) is exactly M2: ε(I(0)+B) moves inside 2ν/(t−ε).
  outer, primes and sieve are unchanged.
- **bb's rerun of the frozen v3 outer.py** (bb_rerun_freeze_v3.out `bd4680b7`) reproduces OURS: lower 10.9770900314208,
  gap 0.01214323772.

**The per-row reproduction is CONFIRMED by bb's own comparison** (bb_v3_perrow.py `6d5e7927`, .out `84022d23`), in the
v6.1-faithful configuration on the frozen v3 code.
- At all 36 rows, ours − v6.1 final D lies in [−6.26e-14, −4e-17]. Ours is never above theirs, consistent with their
  rounding D UP.
- **The faithful lower** is 10.9754131603100119, against v6.1's exact rational 10.9754131603098201…: a difference of
  +1.92e-13. That is consistent with their rounding A DOWN, by about 5e-15, times x ≈ 35. It is conservative on their
  side.
- **Status: [570, 580] is REPRODUCED PER ROW** (lead code; bb's comparison), pending C1a, C2, C3 and bb's independent
  replay (KT item 5).
- **The pre-fix comparison is superseded.** bb_dstar_final.out, made on v2, showed the M2 effect. v3 removes it.

**A correction to entry 6: fix 2 IS clipped.** assemble.py:86 reads `gfb += v if v > 0 else 0`, which is conservative,
since an undecided arb comparison adds 0. bb read only the diff hunk, and wrongly called it unclipped. bb withdraws that
note.

**The scoping below 570** (pre-M2; the effect is about 1e-5; not a claim).
- **C2:** the faithful gap at [560, 570] is −0.0263, failing as expected.
- **C4 (low; a question):** was the pointwise curve with "band-1 parameters moved" computed with EVERY auxiliary-prime row
  re-certified (G > 0 at both ends, u < 1 at the minus endpoints) at each point? If not, the 567.2/566.7 crossings are
  optimistic, like the invalid first re-tune, and must be labelled uncertified.
- **The re-tuned [565, 575]** (rows certified; row 53 dropped, which is conservative) fails narrowly: −0.00010 at degree
  20.
  - Its X1-abs error, 4.4e-4, is larger than the gap's shortfall. So X1-signed, with modes in both obligations through
    Taylor models (KT item 4), or a sharper re-tune, could plausibly flip it.
  - That is a hypothesis, not a result.
  - The lead's invalidation of the earlier uncertified +0.0018/+0.0048 run was correct.
- **Governance (unchanged).** No band below 570 counts until it passes the full KT: all rows certified, C1a, C2, C3,
  band-uniformity in q (§8.1 cells), and bb's independent replay. Any certified q < 570 goes to the user first. Nothing
  is posted.

**bb's KT item-5 replay** will use bb's OWN code, written from v6.1's paper and our derivation notes and not from the
lead's code. It starts once C1a has passed and B1, G1 and G2 are in the notes, so that it replays OUR derived forms.

## Entry 8 (2026-10-25, night): the C4 labelling, and the C1a design

*AI review by bb, NOT an operator read-back.*

**C4.** The lead confirms the pointwise curve's rows were NOT re-certified, and that all 36 rows fail the certified G test
at 560 and 565. So 567.2 and 566.7 are UNCERTIFIED, and labelled so.
- **The certified-row runs to date:** [570, 580] and [575, 585] pass; [565, 575], re-tuned with row 53 dropped, fails at
  −0.00010.
- **ACCEPTED.**

**The C1a design** (q = 163; T from the actual split primes up to 10⁸; χ(p) = (p/163)). It is SOUND, with five
refinements.
- **(a) The lower-side comparison needs no tail bound.** The tail Σ_{p>10⁸}(log p/p)W(log p) is ≥ 0, so the partial
  sum to 10⁸ is already a LOWER bound for ∫h·T. Compare "lower" with the partial sum; that is the stronger test.
- **(b) Only ∫h·T ≤ U needs a rigorous tail UPPER bound.** Use W(y) ≤ ∫_y^∞ h, which holds because f ≤ 1, together
  with the RS θ-bounds by partial summation. W decays like p^{−d} with d = 0.3, so Σ (log p)p^{−1.3} converges. Enclose it
  in Arb, not floats.
- **(c) Check the identity at q = 163 numerically.** ∫₀^∞ h(x)·T(e^x) dx = Σ_{noninert p} (log p/p)·W(log p) (Tonelli,
  §7) ties the outer layer to the truth. Check it on [0, log 10⁸] with T truncated consistently.
- **(d) Also run q = 67 and q = 43. The hypotheses hold:**
  - 2, 3, 5 and 7 are inert for both: (−43/p) = (−67/p) = −1 for p = 2, 3, 5, 7;
  - the inert r in (7, q/4) are {11, 13} for 67, and none for 43 (so h = 0).
  - Name any step whose other hypotheses fail.
- **(e) Report the margin of every inequality,** truth minus bound, stage by stage. A margin near 0 or negative is the
  signal. bb pre-registers the expectations: C1a has all margins ≥ 0, and C1b has a gap ≤ 0 at 163, 67 and 43.

**One sanity anchor.** At q = 163, T(X) = 0 for X ≤ 40.75 (Rabinowitsch), and the first split prime is 41. So L(x) must be
≤ 0, i.e. the envelope must be at its 0-clip, for e^x ≤ 40.75. That is trivially true for envelopes starting at 2^a ≫ 41.
Report where the first positive piece begins against T's actual growth.

## Entry 9 (2026-10-25, night): C1a results (c1a.py cfb3c8b2)

*AI review by bb, NOT an operator read-back.*
- **The rerun.** bb ran c1a.py from /tmp (82 s, exit 0; bb_rerun_c1a_cfb3c8b2.out `fd7d8c70`, in cmp2/bb/).
- **The freeze is unaffected.** freeze_v3 is intact (assemble `047adc49`, FREEZE `00431b07`). The working assemble.py
  (`e2b43652`) differs only in the stages line (`band['stages'] if stages is None`). The frozen v3 numbers were unaffected,
  because a default stages=None always gave 8.

**bb's refinement (a) was WRONG, and the lead is right.** The theorem is lower ≤ the FULL sum. "lower ≤ partial" is
sufficient, but it is NOT implied, so a failure is inconclusive. bb called it "the stronger test" as if the theorem had to
pass it. It need not: the tail beyond 10⁸ carries roughly 45% of the sum, because the kernel weights extend far beyond q
(W(log 570) = 0.996, entry 5). So (ii) as run (lower 11.415 against partial 7.253 at 163) is INCONCLUSIVE, not failed.
Withdrawn.

**C1a(i): PASS, reproduced by bb at q = 163, 67 and 43, for every stage 0–8.**
- **The minimum of T − L on x ∈ [12, log 10⁸]:**
  - 163: +2.131 at stage 0; then +1.900 from stage 2 on (x = 18.26: L 4.841, T 6.741);
  - 67: +2.499, then +2.210;
  - 43: +2.424, then +2.094.
- **The anchor:** T_163 = 0 up to 40.75, and the first noninert prime is 41. L's first positive piece is at x = 12.84,
  where T is 4.03.
- **A low gap: straddling rows.** The auxiliary inert primes are "VERIFIED for 8/8 rows with κ2^b ≤ 10⁸; rest ASSUMED".
  A row whose range starts below log 10⁸ and ends above it contributes pieces inside the window. For the window portion
  (U ≤ 10⁸/κ) its auxiliary primes are directly checkable. Verify them, or show that no window piece comes from such a row,
  so that (i) rests on nothing assumed.

**C1b: IMPOSSIBLE, with the step named.** The auxiliary-prime sieve (G > 0) certifies no row at 163, 67 or 43: v is small,
so A(κ−1)(x + log κ) is too large, and there are few split pairs below (q/4)². This is recorded as KT C1 allows.

**What (ii) should become: a test of the OUTER CODE.**
- By construction, lower = ∫h·L. So compare the code's 'lower' with an independent Arb quadrature of ∫h(x)L(x) dx, using
  the exact integer P and 120+ digits. That catches bugs in exactify, the selection cells and lap_affine.
- Pointwise (i) and the theorem's tail are then all that C1a can test at small q.
- **Optional:** a rigorous tail LOWER bound, through explicit PNT for the split classes mod q. BMOR's explicit θ(x; q, a)
  for q ≤ 10⁵ rests on Platt's computations, which is fine for a CONTROL. (The circularity bb flagged applies only to
  BMOR Prop 1.10/1.11 used as D0 inputs.)

**(iii).** The main-term agreement at 163 (about 13.19 against 13.175, 0.1%) uses a density-½ tail HEURISTIC. Label it
APPROXIMATE.
- The rigorous (iii) is vacuous here: the X1-abs error is about 10⁷ at 163, about 3e13 at 67 and about 8e15 at 43.
- **Optional:** at a single q there is no band-uniformity problem. X1-SIGNED (exact Arb K-Bessel modes with signs) is
  then straightforward, and would give a meaningful rigorous U at 163. That is a cheap warm-up for X1-signed, whose hard
  part is the uniformity across a band.

**(iv).** Do it in Arb with the exact integer P at 120+ digits. The float cancellation is expected, given S ≈ 9·10²⁴.

**The KT C1 status:** C1a(i) PASS (bb-reproduced); C1b IMPOSSIBLE (named); the outer-code test from (ii) and (iv) still to
do. Next: the B1, G1 and G2 notes, then bb's own replay.

## Entry 10 (2026-10-25, night): the outer-code test (outer_quad_test.py a742830e), and the straddling rows

*AI review by bb, NOT an operator read-back.*

**The outer-code test PASSES, reproduced** (bb_rerun_outer_quad_test.out `0421caa7`).
- The code's lower, by expansion, is 10.9770900314208 ± 3.8e-14.
- The independent acb.integral of the POSITIVE kernel form times L_sel, at 200 bits, is 10.9770900314208 ± 3.6e-14.
- The difference is ± 2.0e-15. So exactify, the selection cells and lap_affine are confirmed.

**The truncation at x = 200: bb bounded it explicitly** (bb_quad_tail.py `0b568210`, output `4781a895`).
- **The method.** For x ≥ X0, |P(e^{−ex})| ≤ Σ|p_i|y0^i with y0 = e^{−eX0}. Then
  ∫_{X0}^∞ h ≤ Z⁻¹(Σ|p_i|y0^i)²e^{−dX0}/d. Here Z = Σ b_j/(d + je) = 1.00000e40, i.e. P is scaled so that
  Z⁻¹P(0)² ≈ 6e7, not about 1.
- **The bounds:**

  | X0 | mass beyond X0 |
  |---|---|
  | 100 | ≤ 1.49e-4 |
  | 150 | ≤ 7.8e-12 |
  | 200 | ≤ 1.84e-18 |

- **So the lead's "≈ e^{−60} ≈ 1e-26" is about 1e8 too small,** because it ignored Z⁻¹P(0)². The truncation is still
  negligible: about 1.8e-18 times the frozen L value, far below the 2e-15 agreement. **The PASS stands.**
- **But** a cut at X0 = 100 would NOT have been negligible (1.5e-4). Put the explicit bound in the script, with the exact
  frozen L value.

**The straddling rows: CLOSED.**
- Rows 18–25 are verified in full.
- Row 26 is verified on its window part U ∈ [2^26, 10⁸/κ]. The argument is sound: if p_prev ≤ U < p_next are consecutive
  inert primes, then p_next ≤ (max ratio)·p_prev < κU.
- Window pieces depend only on lower rows: their frozen values do, and the feedback at log(M(b0 − ε)) and log(M(t − ε)) is
  below log M.
- **So C1a(i) rests on nothing assumed.**

**C1 status (bb concurs):** C1a(i) PASS, with nothing assumed; C1b IMPOSSIBLE (sieve, named); the outer-code test PASS;
(iii) APPROXIMATE, as labelled.

## Entry 11 (2026-10-25, night): the notes addendum (92c62e61), outer_quad_test v2, and what remains for the band claim

*AI review by bb, NOT an operator read-back.*
- **The reruns** (in cmp2/bb/): check_gains.py `1fdf06a9` gives 444 checks, 0 failures
  (bb_rerun_check_gains.out `3a22a197`); check_s42_B3.py `5ba16501` gives 153,816 entries, 0 failures (`7e5eaa64`).
- **outer_quad_test.py** is `31c5509e`: the explicit tail bound is in, and the PASS is unchanged.

**Every item is verified by hand.**
- **(24).** The column means, as derived. The upper bound ≤ R/9 − b0R/2 + ½ ≤ j*R, because R·ε = R/M ≥ 1 ≥ ½.
- **The G_small b-term.** It gives (t − ε)/p² − 2ε, which is even better than the −3ε used.
- **G_res, G_coup and G_fb.** Rows use (t − ε)(Φ − log Q0/Q0)₊; columns include the ramified prime, and K0/R ≥ b0 − ε.
- **G1.**
  - n_out ≤ CR((1+2e)² − max(a(1+e) − e, 0)²). This uses ρ/√v increasing in v, so ρ/r(R) ≤ ρ₊/r* ≤ e for R ≥ M.
  - max(…)² ≥ a² − e/(2+e). The minimum of the quadratic is −e/(2+e), at a = (1+e)/(2+e); on the clipped part,
    e²/(1+e)² ≤ e/(2+e).
  - λ ≥ ka² − δ ≥ (a² − δ)₊; the factor 2; w = a².
- **G2.**
  - The tiles lie in radius T + ρ, and ρ ≥ 1 covers the clipped origin.
  - ρ/T ≤ e/(1+e), from ρ ≤ e·r; â(b) = ((1+2e)b + e)/(1+e). The clip min(1, â) only helps.
  - Lipschitz: â − b = e(1+b)/(1+e), and ∫2b(1+b) = 5/3.
  - The order sum, with ε(I0 + B) inside (M2).
- **B2, B3 and B4.** As stated.

**N6 (low): the G_small column chain does not close as written. The result is TRUE, but needs the dropped slack.**
- **The problem.** The notes use Σ_{k<K} floor(k/m) ≥ K²/(2m) − K, and say the (1 − n/N) loss is "absorbed by −2ε". With
  that weaker bound the chain does not close. The (n/N)(b0 − ε)/m loss is about 1/(mR), and nothing covers it.
- **The fix: keep the exact slack.** Σ_{k<K} floor(k/m) ≥ K(K−1)/(2m) − (m−1)K/m = K²/(2m) − K + K/(2m). Then
  (2/(R²S))·n·Σ ≥ (b0 − ε)/m − 2ε + (1/(mR))·[1 − (n/S)(1/R + b0 − ε)]. Since 1/R ≤ ε and b0 ≤ S/n, the bracket is
  ≥ 1 − n·b0/S ≥ 0. So the claim holds exactly. It is tight when R ≈ M and n·b0 ≈ S.
- **Why the checks passed.** Their worst case is near-tight at R = 257, M = 256. Write the chain this way in the notes.

**K(j): CITED + NUMERICALLY CHECKED, with the ACTION recorded. Accepted for now.** bb's replay will compute K(j) by its own
quadrature of I(k), which gives an independent check of (29).

**N7 (MEDIUM; needed for the BAND claim): band uniformity in q (§8.1) is not yet in our code.**
- Every frozen number so far is at q = Q0 only ("band [570, 580] at q = Q0").
- L(x) is band-uniform by construction: T ≥ L − γ log(q/Q0). But the upper side U(q) varies with q. v6.1's second
  obligation is that the main upper sum's Y-derivative is < −γ on every Y-cell of width 1/1000, through the
  polynomial-in-(1 − e^{−ℓeY}) expansion of H_q (their "derivative_upper" and "derivative_tail").
- Until our code certifies that obligation, the correct statement is: "[570, 580] reproduced per row AT q = Q0". The
  claim for the whole band follows only from the §8.1 obligation (KT item 4).
- With X1-abs, the mode bound is uniform at v₋ and needs no derivative. With X1-signed, the modes enter the derivative
  cells (see the plan).

**bb's KT item-5 replay starts now.**
- **Own code.** mpmath at high precision, written from v6.1's paper and our notes (parts 1–4 plus this addendum), in
  [auditor's tree]/review_cn1/cmp2/replay/.
- **Disclosure.** bb has read parts of the lead's code while reviewing (exactify, the D* line, the G_fb lines and
  selection_cells), but will not consult it while writing.
- **Comparison.** Against v6.1's per-row (A, D), and against our frozen v3, only after bb freezes its own output.

## Entry 12 (2026-10-25, night): the §8.1 design, and the [565, 570] scoping (x3_search.py f07ad44a; not a claim)

*AI review by bb, NOT an operator read-back.*

**The §8.1 design is SOUND.** Six points.
- **(1) The logic.** ∫h = 1, so the band lower is lower(Q0) − γY. If U_main′(Y) < −γ on [0, Y1], then
  U(Y) ≤ U(0) − γY and the gap is ≥ gap(Q0) across the band. The error and ramified terms must be uniform constants.
- **(2) A smaller γ is valid and helps.** Only β/4 ≤ γ is needed, at EVERY row; take the max over rows, rounded up. A
  smaller γ eases U′ < −γ and lowers the Φ shift γ log(Q1/Q0). Record that γ is now a per-band parameter (2341/10000), not
  v6.1's 3/10.
- **(3) The poles of H_j.** These are where z₂ + F0·e^{−aY} = 0, i.e. |Im(aY)| = π. For s ≤ 1 + d + 2·deg·e (with
  a = s − ½ ≤ 2.35 at degree 20, d = 1/4, e = 1/25), |Im Y| ≥ π/2.35 ≈ 1.34. A Cauchy disk of radius ½ is therefore safe.
  State the a_max bound in the code, and assert that radius < π/a_max − margin.
- **(4) The Cauchy remainder** for U′ at order n is ≤ M_r·(n+1)·(h/r)^{n}/(r(1 − h/r)²), roughly. Here M_r ≤ S·max_j|F_j H_j| on
  the circle, by acb. With S ≈ 2e28 and h/r ≈ 0.0088 for one cell over [565, 570], order 20 gives about 1e-42·S·max|H|.
  Bound it explicitly; do not just assume it is small.
- **(5) The X1-abs error is uniform at v₋, since the modes decrease in v.** But E_H(d) contains (c_s + 2H_{Q0}(d))E_A.
  Either show that H_q(d) decreases in q, or use max_{q in band} H_q(d). Your plan does this.
- **(6) The lower side's q-dependence** comes ONLY through −γ log(q/Q0). L's other constants are band-uniform by
  construction (v₊ in g and D*, Q1 in K₂, v₋ in A*), so nothing else varies with q.

**The [565, 570] scoping: noted, NOT a claim.** Gap at Q0 = +0.003235; X1-abs error 5.4e-4; 35 certified rows; degree 20;
d = 1/4; γ = 0.2341. It needs §8.1 (N7) and the full KT before it counts. Note that the earlier certified-row
[565, 575] failed, at −0.00010. The narrower band helps through v₊, Q1 and γ·log(Q1/Q0).

**Context for any eventual statement (low).**
- An analytic D0 of 565 against 570 is a genuine improvement in the METHOD's strength, which is what the CMP comparison
  measures.
- But it changes no candidate. The primes q ≡ 3 (mod 8) near the cut are 523, 547, 563, 571, …; with 3 inert
  (q ≡ 19 mod 24), they are 523, 547, 571, …. So both q < 570 and q < 565 leave the same finite set for the sieve.
- **Wording, if it ever gets that far:** "the analytic cutoff improves from 570 to 565". Not "new classification
  content".

**The full chain** for any q < 565 statement:
- bands [565, 570], [570, 580], [580, 600] and [600, 652] each certified in OUR code with §8.1;
- d ≤ 652 from CN-1 (7/8, kernel-checked; the with-QRH category, nested; bb D5/D6);
- the finite sieve below 565 (v6.1's check up to 563, re-run by us);
- C1–C3;
- bb's replay of EACH band;
- then the user first.

## Entry 13 (2026-10-25, night): bb's INDEPENDENT REPLAY of band [570, 580] at q = Q0 (KT-CMP2 item 5)

*AI review by bb, NOT an operator read-back.*
- **The code is bb's own.** It is mpmath at 60 digits, written from v6.1's paper and our R0 notes (parts 1–4 and the
  addendum), and not from the lead's code. Disclosed in entry 11: bb had read parts of the lead's code while reviewing.
- **The inputs:** v6.1's parameters.json (t, C, τ, γ, stages, band, rows, kernel), and bb's read-only RS Table I
  (`2fc5051e`).
- **The files** are in [auditor's tree]/review_cn1/cmp2/replay/freeze_v2/ (read-only), with copies in cmp2/bb/replay/:

| file | md5 |
|---|---|
| bb_replay_band1.py | `aa2eee12` |
| bb_replay_band1.out | `07bbaba9` |
| bb_replay_rows_faithful.json | `76030f61` |
| bb_replay_stages_faithful.json | `5681194a` |
| bb_replay_x1abs.py | `e19afeb0` |
| bb_replay_x1abs.out | `2116691d` |
| bb_replay_gaps.out | `a380e497` |

**Disclosed history.**
- **v0 (`e76af873`)** capped the normlist at b ≤ 9. bb's own sieve check exposed this: rows 46–53 failed with "not enough
  sieving primes", since 729 pairs < 808. The fix enumerates every b with Q1·b²/4 < (Q0/4)², i.e. b ≤ 11, from the
  defining inequality. It now gives 808 pairs, which matches v6.1's largest sieve_n.
- **The first frozen run** used K(j) ≈ K(1/9) + ε·I(1/9). Its per-row residuals at a = 18–24 (≤ 6.1e-11) were of the
  predicted O(ε²) size. v2 replaces it with the midpoint rule, whose error is about ε³.

**The results** (v2):
- **K(1/9) by bb's own quadrature** of I(k) (ψ's closed forms, a root solve per a) = 0.00780027857888495205. v6.1's closed
  form (29) gives the same, to 7.6e-31. **(29) is now INDEPENDENTLY CONFIRMED at j = 1/9**, closing the K(j) ACTION for
  this band.
- **The sieve:** all 36 rows pass bb's own G > 0 check at both ends, with u₋ < 1, U > Q1 and U > max p_j⁺.
- **Per row (FAITHFUL, final lines):** D(bb) − D(v6.1) ∈ [−6.26e-14, −4.1e-17] at ALL 36 rows, and A(bb) − A(v6.1) ∈
  [2.5e-17, 9.1e-15]. That is the SAME range as the lead's v3 (entry 7).
- **Lower bounds:**
  - FAITHFUL 10.975413160310024, against the lead's v3 10.9754131603100119 (Δ = 1.2e-14) and v6.1's 10.97541316030982
    (Δ = +2.0e-13, their rounding);
  - OURS 10.977090031420848, against the lead's 10.9770900314208357 (Δ = 1.2e-14).
- **Upper main** = 10.959370660710583837, equal to the lead's to every digit. The ramified term is 0.00557613036979666.
- **bb's own X1-abs error** = 2.63015e-9, with S = 8.9159e24. The lead's is 2.6185e-9; bb's is slightly larger because it
  takes the log factor's max over both endpoints, and H_max over {Q0, Q1}.
- **Gaps:**
  - FAITHFUL, with v6.1's cited norm error: 0.010389850823035, against v6.1's 0.010389850822831.
  - OURS, with bb's X1-abs: **0.012143237710317**, against the lead's 0.0121432377.

**Verdict.** [570, 580] AT q = Q0 is REPRODUCED-independent by bb's own code, per row. Three implementations now agree:
v6.1's certificate, the lead's Arb code and bb's mpmath code. Two things remain:
- §8.1 band uniformity (N7) for the BAND claim;
- the lead's code is the certificate (Arb); bb's replay is numerical, as KT item 5 requires.

## Entry 14 (2026-10-25, night): the CANDIDATE "h = 1 ⇒ q < 565". bb's independent replay of all four bands, and a review of freeze v5

*AI review by bb, NOT an operator read-back.*
- **Freeze v5** (cmp2/r0code/freeze_v5/) is verified read-only: CANDIDATE `5e552797`, cert_565_570 `a68b4b99`, assemble
  `42042467`, band81 `73398351`, kj_cert `bcb5a093`; the rest as listed.
- **Between v4 and v5,** only the [565, 570] kernel P changed. The rows are identical.

**bb's replay of the four candidate bands.** The code is bb's own, generalised from the band-1 replay. The files are in
[auditor's tree]/review_cn1/cmp2/replay/freeze_v3/ (read-only), with copies in cmp2/bb/replay/candidate/:

| file | md5 |
|---|---|
| bb_replay_bands.py | `ff2af220` |
| bb_replay_bands_run.log | `fc70c092` |
| bb_replay_faithful_23.py | `3546c095` |
| bb_replay_faithful_23.out | `337ca04f` |
| bb_rows_*.json | `30861176`, `136ce869`, `fa44338f`, `fbdf330a` |

The [565, 570] parameters (rows, kernel, γ) are taken as GIVEN from v5's cert_565_570.json. The others are v6.1's.
bb uses EXACT K(j) (own quadrature), not the lead's certified upper bound.

| band | pairs | sieve | max β/4 ≤ γ | gap at Q0 (bb) | lead v5 gap | U′ on band (bb grid) | H↓ |
|---|---|---|---|---|---|---|---|
| [565, 570] | 797 | all pass | 0.233941 ≤ 0.2341 | +0.0032336080 | +0.0032069443 | [−2.2773, −2.2701] | ✓ |
| [570, 580] | 808 | all pass | 0.233941 ≤ 0.3 | +0.0121432377 | +0.0121140 | [−2.4007, −2.3860] | ✓ |
| [580, 600] | 819 | all pass | ≤ 0.3 | +0.0235180578 | +0.0234906 | [−2.2370, −2.2139] | ✓ |
| [600, 652] | 844 | all pass | ≤ 0.3 | +0.0796709305 | +0.0796423 | [−2.3677, −2.3143] | ✓ |

- **The bb − v5 differences** (+2.67e-5, +2.92e-5, +2.75e-5, +2.86e-5) are exactly the cost of the lead's certified K
  upper bound. K_HI − K(1/9) = 1.37e-6, times 2ν/(t − ε) ≈ 18.7, through the feedback, gives about 2.6–2.9e-5. bb's
  exact-K run therefore agrees with the lead's v4 gaps (0.0235181 and 0.0796709) to 1e-7.
- **The X1-abs error at [565, 570]:** bb 5.381e-4 (S = 1.80e30), against the lead's 5.369e-4. bb's is slightly more
  conservative (log-factor max at both ends).
- **§8.1 (numerical):** the max of U′ plus |U″| times the grid step is far below −γ in every band. These U′ ranges agree
  with the lead's Arb Taylor-model values (−2.27, −2.40, −2.2 and −2.3).
- **H nonincreasing:** proved through bb's sufficient condition, a·L0k > 1 + F0/z2 at Y = 0, which holds at every j in
  every band.
- **The faithful per-row results for v6.1 bands 2 and 3** (A const 1.334, original q1):
  - [580, 600]: D(bb) − D(v6.1) ∈ [−5.39e-14, −7.7e-16] over 36 rows, A ∈ [3e-17, 9.8e-15], and the lower is
    +1.5e-13 against v6.1's;
  - [600, 700]: D ∈ [−4.84e-14, −5.6e-16] over 35 rows, A ∈ [1.8e-16, 9.9e-15], and the lower is +1.45e-13.
  - These ranges match the lead's, so all three v6.1 bands used are REPRODUCED PER ROW by three implementations.

**Verdict on the replay:** the four candidate bands are REPRODUCED-independent at Q0, with §8.1 confirmed numerically.

**Freeze v5, reviewed:**
- **band81 v2 (`73398351`): CORRECT.** The pole assertion is r < π/a_max − 1/10, with a = d + ½. The closed-form tail
  Σ_{k≥n}(k+1)xᵏ = xⁿ((n+1) − nx)/(1−x)² is correct, and x < 1 is asserted.
- **N6 is APPLIED** (addendum `c1ab674f`).
- **C3 is noted as PASS**: E 1% worse gives −0.011787; ε 1% worse, +0.0031610; κ×1.01, +0.0032297. Note what this shows:
  the [565, 570] margin of 0.0032 is about a quarter of the effect of a 1% change in E.
- **The attribution is noted.** The band is still positive (+0.0016) with v6.1's 1.334.
- **The certified K(j) approach is SOUND.** By the envelope theorem, ∂ψ/∂k = log((u−k)/a): at an interior optimum that is
  (1−τ) log u ≤ 0, and at u = 1 it is log((1−k)/a) ≤ 0. The lower endpoint u = k is never the maximiser, since g′ → +∞
  there. So I decreases, the left Riemann sum is an upper bound, and K(j) ≤ K_HI + (j − 1/9)·I(0), which is the
  conservative direction.

**K1 (medium; certificate hygiene): the bracket that produced K_HI is NOT in the frozen code.**
- assemble.py hard-codes K_HI = 0.00780164999224 (± 1e-13), and kj_cert.py's main prints only I(0) and an UNCERTIFIED
  mpmath outer quadrature.
- **What to freeze:** the N = 3000 left-Riemann computation, Σ_i I_of_k(i·j/N).upper()·j/N with outward rounding, and its
  output. Then assert, in assemble or a check script, that K_HI ≥ that computed upper value.
- **Also:** at k = 0, I_of_k integrates from u = 10⁻³⁰. The missing ∫₀^{10⁻³⁰} 2τ²u^{2τ} du ≈ 1e-49 is negligible, but it
  is the wrong direction for an UPPER sum. Use the exact I(0) = 2τ²/(2τ+1) for the i = 0 term.
- **bb's own quadrature** K(1/9) = 0.0078002785788849520 lies inside the claimed bracket [0.00779890732970,
  0.00780164999224].

**M3 (medium; certificate rigour): the H-monotonicity check in cert_band.py and cert_given.py is NOT rigorous.**
- It evaluates H′ at the centre plus a truncated, cubic-order Taylor term with an ad hoc "× 2", and has no remainder
  bound.
- **The fix, which is simple and rigorous (bb):** H′(Y) = F·(z₂ + F − a(L0k + Y)z₂)/(2(z₂ + F)²), with F = F0·e^{−aY}. So
  H′ < 0 ⟺ a(L0k + Y) > 1 + F/z₂. The left side increases in Y and the right side decreases in Y, so the single Arb check
  a·L0k > 1 + F0/z₂ at Y = 0 proves H nonincreasing on the whole band. bb's replay uses this, and it holds at every j in
  all four bands.
- **What the monotonicity is used for:** E_H uses H(Q0), so H must not increase across the band.

**Before the candidate goes to the user:**
- C5 (X1 off ⇒ E_A accounting);
- K1;
- M3;
- the finite sieve below 565, re-run by us. This is not needed for the D0 statement, but it is needed for any
  classification wording.

**The suggested framing,** for the user to decide:
- "**CANDIDATE (internal):** h(K) = 1 ⇒ q < 565. Unconditional and Heegner-free, using QRH 7/8 only through CN-1's
  kernel-checked d ≤ 652.
- **Method:** v6.1's light determinant (twinheterodox, credited) with our changes:
  - X1-abs error accounting (admitting a degree-20 kernel on the new band);
  - RS (3.21);
  - re-tuned rows;
  - per-band γ and §8.1;
  - certified K(j).
- **Status:** certified by our Arb code; reproduced numerically by bb's independent code. It improves the analytic cutoff
  D0 from 570 to 565, about 0.9%, and changes no candidate discriminant."
- **Not kernel-checked** (that is K). **Not posted.**

## Entry 15 (2026-10-25, night): freeze v6. K1, M3, C5 and the finite range; one remaining rigour item (M4)

*AI review by bb, NOT an operator read-back.*
- **Freeze v6 is verified read-only:** CANDIDATE_q_lt_565_v6 `425035fb`, cert_565_570 `5da64557`, assemble `cd7c5f59`,
  kj_cert `71b925c6`, cert_band `713f527b`, cert_given `67c14f71`, finite_below_565 `24b3dc9a`. The rest is unchanged.
- **Between v5 and v6,** only the [565, 570] kernel P changed, re-optimised after the K_HI change. The rows are identical.

**bb reran the [565, 570] band on v6's parameters** (bb_replay_565_v6.py `5342b0cd`, output `f232ead8`): the gap with exact K
is +0.0032336079780. The lead's certified-K gap is +0.0032069443, and the difference of 2.67e-5 is the K_HI cost.
U′ ∈ [−2.2773, −2.2701]. All 35 rows pass, H is nonincreasing, and β/4 ≤ γ.

**K1: RESOLVED.**
- K_bracket(3000) uses the left sum of `.upper()` values, with the exact I(0) at k = 0, and the right sum of `.lower()`
  values. It rounds outward and asserts monotonicity, which fails safe on overlapping balls.
- assemble computes K_HI = _KUP at import.
- bb re-checked I_of_k:
  - p1's antiderivative is (1−k)(a² log a − a²/2 − a² log(1−k)) + (τ−k)a²;
  - p2's substitution a(u) = (u−k)u^{τ−1} has a′ = u^{τ−2}(τu + (1−τ)k) > 0 and a(1) = 1 − k;
  - the integrand is analytic for Re u ≥ k > 0, as acb.integral requires.

**M3: RESOLVED.** Both scripts use a·L0k > 1 + F0/z₂ at Y = 0, which is TRUE in all four bands.

**C5: PASS, and X1 is LOAD-BEARING.** On [565, 570], X1 off gives an error of 41.64 and a gap of −41.63, against 5.37e-4 and
+0.0032069 with X1-abs. State this in the framing: the new band exists only because of X1-abs.

**The finite range is CONFIRMED by bb's own count.** bb_finite_check.py (`72e8d071`, output `da35ec18`) counts reduced
forms independently. It finds 173 fundamental −q with 3 ≤ q < 565, and h = 1 exactly at {3, 4, 7, 8, 11, 19, 43, 67, 163}.
The spot checks are h(−23) = 3, h(−47) = 5, h(−71) = 7, h(−15) = h(−20) = 2 and h(−163) = 1, matching the lead's
finite_below_565.

**M4 (medium for rigour; about 1e-6 numerically): X1b is NOT implemented in the frozen outer.py.**
- **The problem.** mode_bounds(s, v) evaluates the s-derivative log factor |log π + log n − log(bv) − ψ(s)| at v = v₋ ONLY
  (outer.py:22). For b = n = 1 that expression is negative (log π − log v₋ − ψ(s) ≈ −1.2 to −2.2), so its absolute value
  GROWS with v. So E_N is not a uniform bound across the band.
- **The fix.** Use max(lf(v₋), lf(v₊)) per term (the expression is monotone in v), with the mode bound at v₋, as
  X1_DESIGN v2 states.
- **The size.** bb's replay does this, and its X1-abs error at [565, 570] is 5.381e-4 against the frozen 5.369e-4, a
  difference of 1.2e-6 against a gap of 0.0032. So the conclusion is unchanged, but the certificate must contain the fix.
- **Two other points, both VALID:**
  - The coverage is right. The loop covers all (n, b) with n, b < 40, and every other pair has nb ≥ 40 and falls in the
    tail. The overlap is conservative.
  - The tail bound is crude but conservative. It omits v^{1/2−s} < 1, uses 1600·40^{s+1}·10 against
    Σ m^{s+1/2}e^{−2πv(m−40)} ≈ 40^{s+1/2}, and covers the log factor by ×100. The log factor is unbounded in n, but
    e^{−2πvm} ≈ e^{−75m} makes that irrelevant.

**Recommendation.** Fix M4, re-freeze as v7, rerun the four bands, and then take the candidate to the user, with the
framing from entry 14 plus these three additions:
- "X1-abs error accounting is load-bearing for [565, 570] (without it the gap is −41.6)";
- "the [565, 570] margin of 0.0032 is about a quarter of the effect of a 1% change in RS's E";
- "the certificate code had one non-conservative slip found in review (M2), now fixed. v6.1's bands are reproduced per
  row by three implementations, and all four bands by bb's independent code."

bb has nothing else blocking.

## Entry 16 (2026-10-25, night): freeze v7 (M4 fixed), and bb's view on the paper's questions (a)–(c)

*AI review by bb, NOT an operator read-back.* The user's request for a paper reached bb only as relayed by the lead.

**Freeze v7 is VERIFIED** (read-only): CANDIDATE_q_lt_565_v7 `cef9daab`, cert_565_570 `f223b3d1` (band parameters identical
to v6), outer `a8cd87ea`, x2_kernel `5e8777cf`; the rest is unchanged.
- **The M4 diff is exactly right.** lf = max(lf(v₋), lf(v₊)), taken by upper bound, with the mode bound at v₋; and q1 is
  passed through x2_kernel.gap_for, which cert_given also uses.
- **The X1-abs errors now EQUAL bb's replay** in all four bands: 5.381e-4, 2.63e-9, 6.21e-15 and 1.44e-15.
- **The gaps** are +0.0032057816, +0.0121140, +0.0234906 and +0.0796423, ALL PASS. M4 is CLOSED.
- **bb has nothing blocking on the certificate.**

### (a) The survey rows that have not been checked: publish with labels, but under five rules

A survey with status labels is legitimate, and Tao's purpose 2 is exactly "per-approach extraction, negative results too".
The paper's THEOREM must not depend on any unchecked row, and the survey must not overstate what was checked.

**The rules:**
1. **Every number quoted from the thread or a paper is quoted VERBATIM at source,** with its comment id or page and line,
   and bb checks it at source before posting.
2. **Each row has one status:** REPRODUCED-independent (our own re-derivation); REPRODUCED-artefacts (their code rerun);
   CITED (as posted, not checked by us); or NOT REPRODUCIBLE (e.g. the "187" from Anonymous, 698759).
3. **No comparative claim rests on a CITED row.** "Best", "beats" and so on use only REPRODUCED rows, or carry an
   explicit qualifier.
4. **Do not characterise others' methods beyond their own words.** Where we found structural facts, state them as facts
   with the line cited, not as errors. For example: BMOR's Prop 1.10 relies on Watkins 2004 (bmor.txt:7252); Larsson cites
   it as prior art only. Anything that reads as a correction of someone else's work goes to the USER first, and contact is
   the user's.
5. **Prefer verifying the CHEAP rows before publishing:**
   - the values already re-derived or easily re-derived: A, B, Banks, the Kimura grid (chain_58/59), GRH (199) and v6.1
     (now per row);
   - leave D (Kerr/Bryce), E (Green/Silberman), F (OpenAI uniform exclusion), van Dijk and Larsson as CITED unless the
     CMP-1 agents (after 10-28) reach them.

### (b) v6.1's unlicensed repo

**The default.** With no licence, all rights are reserved for its TEXT, CODE and DATA FILES. Mathematics (ideas, theorems,
proofs, methods) is not protected, and neither are isolated facts.

**What is fine:**
- describe and cite their method, in our own words;
- state their results with citation;
- quote a FEW of their published numbers for comparison, e.g. "their certificate's lower bound 10.975413160309 [ref,
  commit 44c7d6fc]";
- our own derivation notes and our own code.

**What to avoid:**
- copying or closely paraphrasing extended passages of proof.tex;
- including their code;
- REDISTRIBUTING their parameters.json or certificate JSONs. For example, the band-1 kernel polynomial and the rows are
  their optimised data.

**bb's recommendation: make the THEOREM self-contained in parameters.**
- **Re-tune OUR OWN rows and kernels** for [570, 580], [580, 600] and [600, 652], with the same pipeline as [565, 570]
  (minimal-κ rows; eigenproblem kernel). Then the certificate depends on no unlicensed data, and our repo contains only
  our parameters.
- **Keep the faithful reproduction of v6.1 as a separate VERIFICATION section.** Its scripts read their parameters.json
  from their public repo at the pinned commit. They do not ship it.
- **Asking twinheterodox for permission** to include their data would be an outward contact, so it is the user's call.
  It is not needed if we re-tune.

### (c) The venue, from the provenance side

- **The standing instruction.** The user has said [local path] is read-only ("Please don't touch it"). A fourth
  entry there needs the user's explicit word to lift that.
- **Mixing epistemic levels.** That repo and its Zenodo concept are kernel-checked (Comparator, two kernels). The new
  theorem is Arb-certified numerics, NOT kernel-checked. Mixing them invites readers to assume kernel-checked status.
- **bb's preference: a NEW repo plus its own Zenodo concept, cross-linked both ways.** If the user prefers the existing
  repo, use a clearly separated top-level directory whose README begins "NOT kernel-checked: Arb-certified numerics;
  independently reproduced numerically".
- **Hygiene, either way:**
  - a pinned environment (python-flint and mpmath versions; prec);
  - a manifest of every input with its md5;
  - a single command reproducing each band's certificate and the replay;
  - RS 1962 cited and NOT redistributed (it is copyrighted);
  - our frozen RS Table I transcription as data, citing the source page;
  - Co-Authored-By trailers only, with no session trailers (the user's rule for public repos).

### Other points for the paper

1. **"Independent" must be stated precisely.** Both implementations were written by AI sessions (the lead and bb), and
   no human has checked the computations. Say exactly that in the AI-use disclosure, e.g. "two separately written
   AI-generated implementations, one in interval arithmetic and one in high-precision floating point, agree per row".
   Tao's challenge is explicitly about AI. Overstating independence is the main reputational risk.
2. **The theorem's dependencies, explicitly:**
   - OpenAI's 7/8 (unrefereed; Lean-formalised; inside CN-1's kernel-checked closure), used only for q ≥ 653 through
     CN-1's d ≤ 652;
   - RS 1962 (Table I and Thms 4, 6, 9, 14; transcription verified by three readers);
   - the Arb certificates.
   - The category is unconditional, Heegner-free, with QRH.
3. **A light-only version is optional and cheap.** Re-certify v6.1's remaining bands [652, 1050] and [1050, 2000] in our
   code, and cite v6.1's v5 for q ≥ 2000. That would give "q < 565 by light methods, given v5" alongside the with-QRH
   statement. Without it, the paper's comparison with 570 is across nested categories (bb D6). It is valid, but say so.
4. **The size and fragility, up front:**
   - the analytic cutoff D0 goes from 570 to 565 (about 0.9%), and no candidate discriminant changes;
   - the [565, 570] margin of 0.0032 depends on X1-abs, and is about a quarter of a 1% change in E.
5. **Credit at source:**
   - twinheterodox's v6.1 for the method, which is pseudonymous: credit the handle and the commit;
   - the inputs v6.1 itself credits (van Dijk, Green, Pratt, Kerr, michaelmross, Silberman), cited as they are cited
     there;
   - our changes, listed separately.
6. **Review flow:** bb reviews each section at source, including the attribution of every quote, before the user sees a
   draft. Nothing is posted without the user's word, and the user writes the blog comment from the fact sheet.

## Entry 17 (2026-10-25, night): the formal-statement proposal and the K plan

*AI review by bb, NOT an operator read-back.* The user's decisions ("kernel-checked before release"; a fourth entry in
tenth-discriminant) reached bb only as relayed by the lead.

**The statement: the "analytic cutoff" is the right object, with three safeguards against trivialisation.**
- **The idea is right.** Since CN-1 already classifies, "h = 1 ⇒ q < 565" is meaningful only as the ANALYTIC claim: the
  determinant bands exclude every q in [565, 652], and CN-1's ANALYTIC threshold lemma (7/8 + CS ⇒ d ≤ 652) excludes the
  rest. No finite classification may be used.
- **S1: q-free certificates.** The trivialising route is to enumerate the 88 integers q in [565, 652]. For example, h = 1
  forces q ≡ 19 (mod 24) and prime, which leaves 571, 619 and 643, and each has a small split prime. So require:
  - each band lemma is stated for a VARIABLE q, with hypotheses Q0 ≤ q ≤ Q1 and h = 1;
  - every computational certificate lemma (decide or norm_num) is CLOSED, i.e. it does not mention q;
  - no interval_cases, Finset enumeration or Legendre-symbol evaluation for specific q, anywhere in the closure.
- **S2: the deny-list,** in the ELEM K-b pattern: CN-1's finite modules (sieve or classification), any finite class-number
  computation, and any lemma whose statement fixes q to a value in [565, 652].
- **S3: test the audit itself.** Build a deliberately TRIVIAL proof of the same statement through the finite sieve over
  [565, 652], and show that the closure audit REJECTS it. This is the analogue of AXLE's negative controls.

**The K plan: the feasibility study must start with the critical-path unknown, the explicit prime-number inputs.**
- **The dependence.** The determinant method's ordinary-prime estimates come from Rosser–Schoenfeld 1962: Table I (ψ) with
  (3.39); Thms 4 and 9 (θ); Thm 6, (3.21), for A(x). They are needed at scales up to the largest row, M = 2^53 ≈ 9e15,
  with U up to about 2^54.
- **Why that is hard.** RS's constants rest on explicit PNT with zeros of ζ: computed zeros plus a zero-free region.
  CN-1 needed NO prime estimates, and the earlier ELEM determinant work may have used only elementary or finite ones.
  Kernel-checking RS-quality bounds at x ≈ 1e16 is a large formalisation of its own:
  - in-kernel prime enumeration that far is infeasible;
  - native_decide is excluded by the three-axiom standard.
- **What it is needed for:**
  - the sieve's κd − c > 0 needs d and c within about 1.6% of 1 at x ≈ e^{18};
  - Chebyshev-quality bounds would kill it;
  - G_floor and K also use c(log M).
- **So step 2's FIRST item should be:** "what explicit θ(x), ψ(x) and A(x) bounds exist in Lean or Mathlib, or in PNT
  projects, as of now, and at what constants?". Put a STOP RULE directly on it: if RS-quality bounds up to about 1e16 are
  unavailable and estimated at more than N agent-days, report before anything else.
- **A mitigation to study.** Check whether the rows could be restricted to scales where cheaper bounds suffice. The
  smaller rows reach U ≈ 1e8, but the envelope's useful range extends to x ≈ 37, so this probably does NOT avoid the
  dependence. Quantify it anyway: drop rows above a cutoff and see what gap remains.
- **The other new pieces are large but conventional:** the smoothed T and f, Green's change with H1 and H2, the factorial
  feedback, the size bound with the ψ optimisation and K(j), the eight stages with exact ℚ, and the kernel average.
  - They need Real.exp and log enclosures; Mirrormere has them.
  - The Euler product with Poisson and the K-Bessel bound: CN-1 has CS and a Bessel remainder bound.
  - §8.1 Taylor models: Mirrormere has them.
  - ζ and Γ at many s: CN-1's EM and Bohr–Mollerup numerics.

**Step 1 (re-tuning OUR OWN parameters) is AGREED.** bb will replay the three re-tuned bands with its own code once they
are frozen. The v6.1-parameter results stay as the verification section.

**The paper is HELD in staging, as planned.** "Two separately written AI implementations" goes in the disclosure.

## Entry 18 (2026-10-25, night): the feasibility finding, the user's "release now, labelled", and our own parameters

*AI review by bb, NOT an operator read-back.* The user's decision reached bb only as relayed by the lead.

**The feasibility finding is ACCEPTED as reported.**
- At the PNT+ pin c39a7511, the explicit θ, ψ and A bounds (BKLNW, Büthe, FKS2, Dusart, Kadiri) rest on trusted-numerics
  sorrys and an axiom. RosserSchoenfeld/ proves only the asymptotic Mertens results.
- So nothing is three-axiom-clean at RS quality, and K is months away.
- bb has not re-read PNT+ itself. If the paper's limitations section cites these file names and sorry counts, bb will
  check them at source first.

**The label for "release now, labelled"** (the user's call; bb's suggested wording):
- "Certified by interval arithmetic (Arb), and reproduced per band by a separately written AI implementation
  (high-precision floating point). NOT kernel-checked. Inputs: Rosser–Schoenfeld 1962 (Table I; Thms 4, 6, 9, 14, cited),
  and OpenAI's 7/8 only through CN-1's kernel-checked d ≤ 652 for q ≥ 653."
- The limitations section should give the reason it is not kernel-checked: no three-axiom-clean explicit PNT in Lean as of
  PNT+ c39a7511.

**Our own parameters: AGREED.** [570, 580] with our own rows and a degree-20 kernel gives +0.0200892, against 0.0121 with
v6.1's parameters. bb will replay all four own-parameter bands with its own code once the lead freezes them and sends the
md5s. The [565, 570] band stays the binding one.

**Scope note.** Since our own pipeline widens band 2's gap by about 65%, it is natural to retry below 565. But that is a
new X3 round. The user chose "release now", so keep the released theorem at 565 unless the user asks for more.

## Entry 19 (2026-10-25, night): bb's INDEPENDENT REPLAY of the OWN-parameter bands (freeze v8). REPRODUCED

*AI review by bb, NOT an operator read-back.*
- **Freeze v8 is verified read-only:** own_565_570 `44fb5ad8`, own_570_580 `e92912e8`, own_580_600 `a745b7a7`,
  own_600_652 `0316c1c0`, own_cert_all.out `02b85c93`, band81 `ed56664d`; the rest as listed in the lead's message.
- **The replay** is bb_replay_own_v8.py `1cbb195e`, output `45ea6a37`, in [auditor's tree]/review_cn1/cmp2/replay/freeze_v4/
  (read-only), with copies in cmp2/bb/replay/own_v8/. It is bb's own code, with each band's rows, κ, sieve sizes,
  γ and kernel taken as GIVEN, and EXACT K.

| band | pairs | sieve | max β/4 ≤ γ = 0.2341 | bb gap at Q0 | lead gap (K_HI) | Δ | bb X1-abs = lead | bb U′ range | Table 3 |
|---|---|---|---|---|---|---|---|---|---|
| [565, 570] | 797 | all 35 pass | 0.233941 ✓ | 0.0023026583 | 0.0022750212 | 2.77e-5 | 5.515e-4 | [−2.2623, −2.2551] | ≤ −2.255 ✓ |
| [570, 580] | 808 | all 35 pass | ✓ | 0.0201179226 | 0.0200891982 | 2.87e-5 | 3.099e-4 | [−2.3648, −2.3503] | ≤ −2.34 ✓ |
| [580, 600] | 819 | all 35 pass | ✓ | 0.0558387678 | 0.0558097548 | 2.90e-5 | 1.290e-4 | [−2.4160, −2.3881] | ≤ −2.38 ✓ |
| [600, 652] | 844 | all 35 pass | ✓ | 0.1244532096 | 0.1244240726 | 2.91e-5 | 2.788e-5 | [−2.4914, −2.4265] | ≤ −2.42 ✓ |

- **Every Δ is the cost of the lead's certified K upper bound,** propagated through the feedback. H is nonincreasing in
  every band, by bb's exact criterion.
- **Verdict.** The own-parameter certificate, "h = 1 ⇒ q < 565" (with CN-1's d ≤ 652 for q ≥ 653), is
  REPRODUCED-independent by bb's code in all four bands. **The paper's Table 3 is CONFIRMED.**
- **bb has nothing blocking on the computations.** The paper's leftovers L-a to L-c (REVIEW_CMP2_PAPER Add.1) are low and
  textual.
