# RK-3 track F (one memo): the function-field positive control. Window positivity over F_q(T) is unconditional, and Weil's RH is exactly what removes the RK-2 ceiling

Agent F, 2026-11-06. Same-session AI work, reviewed by bb (REVIEW_RK3_F 8d327b71: PASS, CONFIRMED), NOT an operator read-back. **conjecture1_proved = False. This memo
is CALIBRATION: nothing in it is progress on RH, and nothing in it excludes any zero of ζ.**

**Revision 1 (after bb REVIEW_RK3_F 8d327b71, PASS CONFIRMED):** R-1 (the input is bounds along the whole tower m → ∞ plus
rationality, not one extension degree; §0.7, §7, record sentence) and nits (non-inert after the all-inert ceiling; INERT3 finite
places; FF-1 anchor gate0.md :91–93; "on record" restored). Pre-edit copy MEMO_c6b223ba.md. No number changed.

Binding: rk3/RULES.md; rk3/PLAN.md c3709403 (KT-RK3 §4 IN FORCE); F/PREREG_LEAD.md 81a8fd82 (unedited); **F/PREREG.md 6f9cb4e7**
(mtime 17:36:43; md5 sent to the lead before any source read, proof write-up or deciding run). No PREREG_AMEND.
Inputs: rk2/A/MEMO.md 8195263e (Theorems C, O, Cor. O′); rk3/H/MEMO.md aaec161f (C_T, O_T, O′_T, R); orth2/tensor/MEMO.md f63c874a
(N1, N2); ff1/C/harness.md (FF fake, G2F3, G2F5); CORE.md 066f9c35; KT_INDEX.md 9859ad51.

Labels: PROVED (argued here, unaudited) · CITED-READ (read at source this session, location given) · CITED-RECORD (file:line) ·
EXACT (integer arithmetic, PARI/gp or Python ints) · CERTIFIED (python-flint 0.9.0 Arb: LDL pivots as balls > 0, or a Rayleigh
quotient of an exact rational vector as a ball < 0) · COMPUTED (mpmath float, uncertified) · SKETCH · HEURISTIC · FROM MEMORY.

---

## 0. One screen

1. **Verdict: the positive control PASSES (P7 HIT). Gate for ζ: NO (calibration only).**
   - Over F_q(T), RK-type window positivity holds **unconditionally at every window L** (Theorem F-2). The only input beyond the
     explicit formula is Weil's RH.
   - The RK-2 type class ceiling **exists** in the function field, at e^L ≍ genus. It is **exactly** the class law (Theorem F-3).
   - **Weil's RH removes it.** The ceiling is not removed by Hasse–Weil bounds at the window's own scale: F-4, and an in-class
     counterfeit that obeys Hasse–Weil for every m ≤ 27 yet has a certified negative window at M = 6.
   - What removes it is the **spectral** form of RH: finitely many (2g) Frobenius eigenvalues, all on the circle. Then the window
     matrix is a Gram matrix, T_M = V*V.
2. **F-1, the explicit formula is a Toeplitz matrix (PROVED, no RH; COMPUTED check to ≤ 9e−16).**
   - For any rational Z with the functional equation, the window form on L²[−L, L] is unitarily λ·T_M, fibred over [0, λ).
   - Here M = ⌈2L/λ⌉ and T_M = (S_{|r−s|}), with S_0 = 2g and S_m = q^{−m/2}Σ_j α_j^m.
   - The pole cancels **exactly** against ℙ¹'s prime term, so no pole penalty appears. There is no archimedean place. The second
     scale is the genus: diagonal 2gλ = ℓ_C + 2λ, with ℓ_C = log q^{2g−2}.
3. **F-2, the Weil window law (PROVED from CITED-READ Weil/Bombieri; CERTIFIED on 39 curves).**
   - R_C ≥ 0 on L²[−L, L] for every L. The margin λ·λ_min(T_M) is > 0 for L ≤ dλ/2 (d = number of distinct roots; here d = 2g
     always) and = 0 beyond.
   - Positivity at every L ⇔ RH for C.
   - **Certified:** 39 curves over F_3, F_5, F_7, of genus 1–30 (exact charpolys from PARI hyperellcharpoly, ff1's G2F3/G2F5, and a
     curve inert on every place of degree 1 and 3). Each has RH EXACT and λ_min(T_d) > μ > 0 in Arb (smallest μ = 9.2e−4, H7_g25).
     So windows up to L = gλ (58.4 at g = 30, q = 7) are certified with a strictly positive margin.
4. **F-3, class law = class ceiling (PROVED; CERTIFIED for g ≤ 10⁶).**
   - The double-cover class 𝓒_q(g) is 0 ≤ N_m ≤ 2(q^m+1), the analogue of RK-2's 0 ≤ Λ_K ≤ 2Λ.
   - On it: R ≥ λ(2g − λ_max(N_M))‖g‖², and the **all-split member attains it**.
   - So L_cert = L_ceil = M*λ/2 exactly, with e^{L_ceil} ≈ 2g√q(1 − 1/q). Certified: M* = 7 at g = 30, q = 3 (L_ceil = 3.85)
     against the Weil margin to L = 33.0.
   - The all-inert member's ceiling is M* or M* + 1. Both RK-2 witnesses recur.
5. **F-5, the Corollary O′ analogue is automatic (PROVED from Weil).**
   - Positivity beyond the ceilings needs a non-split place (all-split ceiling) and a non-inert place (all-inert ceiling), each of
     degree < M ≈ 2 + 2 log_q(2g).
   - Weil supplies both at norm ≲ q(2g + 2)² (odd degree), unconditionally. This is the function-field "Ankeny" bound. Over ℚ it is
     GRH-strength (rk2/A §5.3).
   - CRT realises arbitrary patterns only up to norm ≍ genus (F-6). That is the RK-2/H shape, but here the gap is closed by a
     theorem.
6. **Failing controls (P6): all PASS.** Each counterfeit has the FE, integer P and RH failing EXACT, and each gets a certified
   negative window.
   - (a) ff1's FF fake: negative at M = 3 (Rayleigh ≤ −1.181). It is outside 𝓒_3(2) (N_2 = 24 > 20).
   - (b) 1260 in-class counterfeits found. Certified at M = 4 for P = 1 − u − 3u² − 3u³ + 9u⁴ (q = 3),
     1 − u − 6u² − 5u³ + 25u⁴ (q = 5) and 1 − 7u + 23u² − 49u³ + 49u⁴ (q = 7). Each is positive at M = 3 (certified). The class law
     certifies them up to M* and refuses nothing.
   - (c) The **Hasse–Weil-blind** counterfeit 1 − u² − 7u³ − 3u⁴ + 27u⁶ (q = 3, "g" = 3): |N_m − q^m − 1| ≤ 6·3^{m/2} for every
     m ≤ 27, yet the window at M = 6 is certified negative (Rayleigh ≤ −0.04900).
   - (d) Bombieri's own example (α = q, 1; p. 239): negative at M = 2, exactly.
   - Every refusal happens at F-2's step |w_j| = 1 and nowhere earlier.
7. **The exact geometric input (lead's item).**
   - It is Weil's RH in its spectral form: S_m = Σ_{j≤2g} w_j^m with |w_j| = 1.
   - It is proved from point-count bounds along the WHOLE tower F_{q^m}, m → ∞ (BS's (5) for every q^m > (g+1)⁴, two-sided via the
     Galois-cover lower bound), plus **rationality** (the "approximation argument", Bombieri p. 239). No single extension degree
     suffices: counterfeit (c) obeys Hasse–Weil for every m ≤ 27, well past genus⁴, and is still negative (bb R-1).
   - Over Spec ℤ, rationality with finitely many eigenvalues has no analogue on record (orth2/tensor N2), and nor does the F_{q^r}
     tower at fixed genus on record (FF-1 gate0.md :91–93).
8. **Cost.** gp 13 s; Arb/mpmath about 2.5 CPU-min in total (p1 33 s, cert 37 s, fake search ≈ 90 s, inert 5 s). Disk under 1 MB.
   No gp or python process left running.

---

## 1. Objects (PREREG §0; fixed before any result)

- C/F_q is smooth projective of genus g, with λ = log q and Z(C, u) = P(u)/((1 − u)(1 − qu)), where P = Π_{j≤2g}(1 − α_j u) ∈ ℤ[u].
  N_m = q^m + 1 − p_m with p_m = Σ_j α_j^m. Set w_j = α_j/√q, S_0 = 2g and S_m = S_{−m} = p_m q^{−m/2}.
- **Sources (CITED-READ).**
  - Bombieri, Sém. Bourbaki 430 (1973), ff1/E/out/sources/bombieri_430.pdf (PDF read this session):
    - p. 234: (1) v_r = q^r − Σω_i^r + 1, (2) ω_iω_{2g−i} = q (FE), (3) |ω_i| = q^{1/2} (RH), and "(1) and (2) are easy consequences
      of the Riemann–Roch theorem … (3) lies deeper. The first general proof of (3) was obtained by Weil [3], as a consequence of the
      inequality (4) |v_r(C) − (q^r + 1)| ≤ 2g q^{r/2}";
    - p. 236: Theorem 1: q = p^α, α even, q > (g + 1)⁴ ⇒ v_1 < q + (2g + 1)q^{1/2} + 1;
    - p. 239: "by a well-known approximation argument, it is sufficient to prove v_1 = q + O(q^{1/2})", and the example
      "v_r = q^r − ω_1^r − ω_2^r + 1 and ω_1 = q, ω_2 = 1 then (2) is verified, v_r is always 0 but (3) is false";
    - pp. 239–240: the lower bound via a Galois cover C′ → ℙ¹ and (8)–(10).
  - Bombieri, Clay problem description (wall1/A/refs/bombieri_clay.txt):
    - :346–362: FE q^{(g−1)s}ζ(s, C) = q^{(g−1)(1−s)}ζ(1 − s, C); poles at s = 2πim/log q, 1 + 2πim/log q; RH "easy to verify if
      g = 0, because the numerator is 1";
    - :450–457: "Weil also proved that the Riemann hypothesis is equivalent to the negativity of the right-hand side for all
      functions … In the geometric case of curves over a finite field, this negativity is a rather easy consequence of the algebraic
      index theorem for surfaces".
- **The window form** (a prime-side definition, valid for any sequence b_m in place of N_m). For g ∈ L²[−L, L], let
  h(a) = ∫g(v + a)·conj g(v) dv. Then
  R_b(g) := POLE(g) + ℓ_C‖g‖² − λΣ_{m≠0} b_{|m|} q^{−|m|/2} h(mλ), where
  POLE(g) := λΣ_m h(mλ)(q^{m/2} + q^{−m/2}) and ℓ_C := (2g − 2)λ.
- **Classes.**
  - 𝓒_q(g): 0 ≤ b_m ≤ 2(q^m + 1). Every double cover of ℙ¹ lies in it, since fibres of C → ℙ¹ over an F_{q^m}-point have 0, 1 or 2
    points.
  - 𝓗_q(g): 𝓒_q(g) together with termwise Hasse–Weil, |b_m − q^m − 1| ≤ 2g q^{m/2}.
  - 𝒲_q(g): genuine Weil data, |w_j| = 1.

## 2. F-1: explicit formula and Toeplitz reduction (PROVED; RH not used)

**(a) Pole cancellation.**
- Substitute N_m = q^m + 1 − p_m into R_C:
  R_C(g) = 2λh(0) + (2g − 2)λh(0) + λΣ_{m≠0}p_{|m|}q^{−|m|/2}h(mλ) = **λΣ_{m∈ℤ} S_{|m|}h(mλ)**.
- The pole, plus ℙ¹'s prime term, contributes exactly 2λh(0). This is ℙ¹'s own form: genus 0 has ℓ = −2λ, and its form is ≡ 0
  (no zeros).
- **Over F_q(T) the base's Weil form vanishes identically, so a class can be centred at the base for free.** Over ℚ the base is ζ
  itself (§7).

**(b) Zero side.**
- For g ∈ C_c^∞(−L, L) and z ∈ ℂ, apply Poisson to the C_c^∞ function v ↦ h(v)e^{−izv}:
  Σ_k ĥ(z + 2πk/λ) = λΣ_m h(mλ)e^{−izmλ}.
- At z = ±i/2 this gives POLE as Σ_k[ĥ(±i/2 + 2πk/λ)]: Weil's pole terms at s = 0, 1 and their period copies (Clay :349).
- At the 2g values z_j with e^{iz_jλ} = w_j, the FE closure {w} = {1/w} gives Σ_j w_j^{−m} = S_{|m|}.
- Hence **R_C(g) = Σ over all zeros ρ = ½ + iz (with period copies) of ĥ(z_ρ)**: Weil's explicit formula for C, proved here
  from rationality + FE only.

**(c) Fibres.**
- Put x_r(v₀) := g(−L + v₀ + rλ) for v₀ ∈ [0, λ) and 0 ≤ r < M = ⌈2L/λ⌉, taken as 0 outside [−L, L].
- Then h(mλ) = ∫_0^λ Σ_r x_{r+m}·conj x_r dv₀. So R_C(g) = λ∫_0^λ x(v₀)* T_M x(v₀) dv₀ and ‖g‖² = ∫_0^λ|x|².
- Fibres with v₀ ≥ 2L − (M − 1)λ carry only M − 1 coordinates, i.e. the principal submatrix T_{M−1}, whose λ_min is ≥ λ_min(T_M)
  by interlacing.
- **Hence inf_{g≠0} R_C(g)/‖g‖² = λ·λ_min(T_{⌈2L/λ⌉}).** Every x ∈ ℂ^M gives an explicit g (a step function on a thin fibre
  band) with R/‖g‖² = λx*Tx/|x|². ∎

**Check P1 (COMPUTED, out/p1.out f9ba1196).**
- Objects: G2F3, E5_1, H7_g3 and the FF fake; L ∈ {2.3, 3.1}; g = (L² − v²)² and v(L² − v²)² (closed-form transforms, |k| ≤ 400).
- Results: zero side = prime side to ≤ 5.7e−16 relative (the truncation tail); pole Poisson ≤ 9.1e−16; definition ≡ prime side to
  1e−39. The FF fake's complex zeros enter through ĥ(z) = ĝ(z)·conj ĝ(z̄).
- **NOT RUN:** the registered discretised-L² minimisation cross-check of λ·λ_min. The fibre identity (c) is exact algebra and is
  not re-tested numerically.

## 3. F-2: the window law from Weil's RH (PROVED; CERTIFIED)

**Theorem F-2.** Let C be any curve over F_q, and let d be the number of distinct w_j.
- R_C(g) ≥ 0 for every L and every g ∈ L²[−L, L].
- The margin inf R_C/‖g‖² = λ·λ_min(T_{⌈2L/λ⌉}) is > 0 iff ⌈2L/λ⌉ ≤ d.
- Conversely, R_C ≥ 0 at every L implies RH for C.

**Proof.**
- By Weil, |w_j| = 1 (Bombieri p. 234 (3), CITED-READ). So S_{r−s} = Σ_j w_j^r·conj(w_j^s), i.e. T_M = Σ_j v_jv_j* with
  v_j = (w_j^r)_{r<M}, which is ⪰ 0.
- Its kernel is the orthogonal complement of span{v_j}. Vandermonde vectors of distinct nodes are independent, so the rank is
  min(M, d). Apply F-1(c).
- Converse: positivity at all L makes (S_m) a positive-definite sequence, so |S_m| ≤ S_0 = 2g for all m.
  - Σ_m S_m u^m = Σ_j w_ju/(1 − w_ju) then has radius ≥ 1.
  - That forces every pole 1/w_j to have |1/w_j| ≥ 1, so |w_j| ≤ 1. The FE ({w} = {1/w}) gives |w_j| = 1. ∎
- This is Weil's criterion in window form (Clay :450–457).

**Remark.** Only |w_j| = 1 is used, beyond the algebraic identity F-1. The margin dies at L ≈ gλ, not because positivity
weakens: H¹ has finite rank 2g, so a window of length > 2gλ can annihilate all of it. Contrast Y1's doubly-exponential margin
over ℚ (CITED-RECORD ww1 W3.2, memory), where the "rank" is infinite.

**CERTIFIED** (out/cert.out 83f8911c, cert_AB.json 6d00491d; curves out/curves_gp.txt 7ba6812e from f_curves.gp ba49cc3b).
- Coverage: 39 curves.
  - 9 elliptic (3 random each over F_3, F_5, F_7).
  - 27 hyperelliptic y² = f, deg f = 2g + 1, g ∈ {2, 3, 5, 8, 12, 16, 20, 25, 30}, over each of F_3, F_5, F_7 (seeded random
    squarefree f).
  - G2F3 and G2F5 (ff1), and INERT3_g14: f = 2 + (x²⁷ − x)k(x) over F_3, so every FINITE place of degree 1 and 3 is inert (the place at ∞ is ramified).
- For each:
  - FE EXACT;
  - RH EXACT (every root of the real Weil polynomial certified real with x² < 4q; flint complex_roots, exact-zero imaginary parts);
  - d = 2g;
  - 0 ≤ N_m ≤ 2(q^m+1) and termwise Hasse–Weil for m ≤ 200 (EXACT);
  - λ_min(T_d) > μ by Arb LDL (prec 256).

| curve | g | M* (class) | L_ceil = M*λ/2 | strictly positive Weil margin up to L = dλ/2 | certified λ_min(T_d) > | λ_min(T_{M*+1}) (vs class bound < 0) |
|---|---|---|---|---|---|---|
| G2F3 (q = 3) | 2 | 2 | 1.099 | 2.197 | 0.1325 | 0.558 |
| INERT3_g14 (q = 3) | 14 | 6 | 3.296 | 15.38 | 0.00223 | 16.18 |
| H3_g30 | 30 | 7 | 3.845 | 32.96 | 0.1791 | 53.02 |
| H5_g30 | 30 | 5 | 4.024 | 48.28 | 0.0539 | 54.34 |
| H7_g30 | 30 | 4 | 3.892 | 58.38 | 0.0445 | 55.89 |
| (all 39) | 1–30 | | | d = 2g > M* for every g ≥ 2 | min 9.2e−4 (H7_g25) | |

- For M > d: λ_min(T_M) = 0 is PROVED. Floats give |·| ≤ 2e−74 at M = d + 1.
- The registered numerical scan "never < 0 for M ≤ 60" is replaced by the proof (T_M = V*V for every M, given EXACT RH). It was not
  run as a scan.

## 4. F-3, F-4: the class ceiling in the function field (PROVED; CERTIFIED)

**Theorem F-3 (class law = class ceiling).**
- **Setting.** Let ν_k = q^{k/2} + q^{−k/2}, and let N_M be the zero-diagonal Toeplitz matrix with entries ν_{|r−s|}.
- **Bound.** For every b ∈ 𝓒_q(g) and g ∈ L²[−L, L], with M = ⌈2L/λ⌉: R_b(g) ≥ λ(2g − λ_max(N_M))‖g‖².
- **Attained.** The all-split member b_m = 2(q^m+1) has T = 2gI − N_M, so the bound is attained.
- **Proof.** b ∈ 𝓒 ⇔ |S_m| ≤ ν_m. Then x*Tx ≥ 2g|x|² − |x|ᵀN|x| ≥ (2g − λ_max N)|x|². For the all-split member, take the Perron
  vector. ∎
- **Consequence.** No law valid on 𝓒_q(g) certifies M > M*(g) := max{M : λ_max(N_M) < 2g}, and the class law certifies every
  M ≤ M*. So L_cert = L_ceil exactly: there is no Schur slack, and no pole penalty (the pole is already cancelled, F-1(a)).
- **All-inert member** b ≡ 0 (T = 2gI + N_M; out/inert.out 59b0a3fa, every failure certified): its ceiling M*_inert ∈ {M*, M* + 1}.
  - Bombieri's p. 239 example is this member at g = 1. T_2 = [[2, ν_1], [ν_1, 2]] with ν_1 = √q + 1/√q > 2, so it is negative at
    M = 2 (EXACT).

**Theorem F-4 (termwise Hasse–Weil keeps a ceiling).**
- On 𝓗_q(g) the same argument gives the exact law 2g − λ_max(N′_M), with N′ entries min(2g, ν_k).
- It is finite for every g ≥ 1: the all-ones vector gives λ_max(N′_M) ≥ (M − 1)·min(2g, ν_1).
- Certified: M*_HW = M* at every (q, g) on the grid. At g = 1, M = 2 is PSD with zero margin, and the failure at M = 3 is exact.
- **So Hasse–Weil at the window's own scale does not move the ceiling at all.**

**Certified ceilings** (cert.out; LDL success at M*, certified negative Rayleigh at M* + 1, every row):

| q | g = 2 | 5 | 30 | 100 | 10³ | 10⁴ | 10⁶ |
|---|---|---|---|---|---|---|---|
| 3: M* (L_ceil) | 2 (1.10) | 4 (2.20) | 7 (3.85) | 9 (4.94) | 14 (7.69) | 18 (9.89) | 26 (14.28) |
| 5: M* | 2 | 3 | 5 | 7 | 10 | 13 | 18 |
| 7: M* | 2 | 3 | 4 | 6 | 8 | 11 | 15 |

- **P3.** M* lies within ±2 of 1 + 2 log_q(2g(1 − 1/q)) at all 54 grid points.
- **Comparison constant.** c_O^FF := L_ceil − log(2gλ) ∈ [−0.67, −0.005] (q = 3), [−0.72, 0.08] (q = 5), [−0.87, 0.13] (q = 7).
  - The spread is the lattice: L moves in steps of λ/2.
  - The continuous asymptote log(√q(1 − 1/q)/λ) = 0.05, 0.11, 0.15 (HEURISTIC, from a test vector) matches the upper ends.

**Comparison with RK-2 and H (PROVED statements, side by side).**

| | RK-2 (ℚ(√D), A0) | H0 (ζ at height T) | F (C/F_q, this memo) |
|---|---|---|---|
| second scale | ℓ = log\|D\| | log(T/2π) | 2gλ = ℓ_C + 2λ (genus) |
| class | 0 ≤ Λ_K ≤ 2Λ | \|c\| ≤ Λ, any phases | 0 ≤ N_m ≤ 2(q^m + 1) |
| certification | log ℓ − c_C, c_C → log 3 (pole + Schur slack) | log log(T/2π) − c_cert, c_cert → 0 | **= ceiling exactly** |
| ceiling | log ℓ + [−0.27, 0.14] | log log(T/2π) + [−0.11, 0.06] | log(2gλ) + [−0.87, 0.13] (lattice) |
| ceiling witnesses | all-inert (odd), all-split (even) | aligned, Liouville | all-split (Perron, exact), all-inert (≤ +1 step) |
| true object | GRH needed beyond the ceiling | RH needed (misalignment, O′_T) | **Weil's RH: certified at every L** |

## 5. F-5, F-6: Corollary O′ is automatic over F_q(T); realisability

**Corollary O′_q (PROVED).** Let C be any double cover and M > M*(g).
- If R_C ≥ 0 at window M, then N_m < 2(q^m + 1) for some m < M. That is a non-split F_{q^m}-point of ℙ¹, i.e. an inert or ramified
  place of degree dividing m. (Otherwise T_M = 2gI − N_M, F-3.)
- Likewise, beyond M*_inert, some N_m > 0 (m < M) is forced, i.e. a NON-INERT place (split or ramified; not necessarily split) of
  degree dividing m.
- Mirror of rk2 Cor. O′, with the roles of the witnesses as in RK-2.

**Theorem F-5 (function-field "Ankeny", PROVED from Weil).**
- **Setting.** C: y² = f, q odd, f squarefree with deg f ∈ {2g+1, 2g+2}.
- **Statement.** For the least ODD m with q^m − 2g q^{m/2} > 2g + 3, there is a split place AND a non-split place of degree
  dividing m.
- **Proof.**
  - Σ_{x∈F_{q^m}} χ_m(f(x)) = −Σα_j^m − δ, with δ ∈ {0, ±1} from the points at infinity. By Weil it is ≤ 2g q^{m/2} + 1 in modulus.
  - So #{x : f(x) a nonzero square} and #{x : f(x) a non-square} are both ≥ (q^m − (2g + 2) − 2g q^{m/2} − 1)/2 > 0.
  - For m odd, a ∈ F_{q^e} (e | m) is a square in F_{q^m} iff it is one in F_{q^e}, since (q^m − 1)/(q^e − 1) ≡ m/e ≡ 1 (mod 2). ∎
- **Scale.** q^m ≍ (2g)²: the same scale as the ceiling's prime range q^{M*} ≈ q(2g)²(1 − 1/q)².
- **Checked (weak, P5).** Least split degree ≤ m0 on every hyperelliptic curve (EXACT gp; max observed 3, at H3_g30). INERT3_g14
  has every finite degree-1 and degree-3 place inert, least split degree 2, and Weil margin certified to L = 15.38 (§3). This is the
  "Siegel-type" pattern at small degree, and it costs nothing.

**F-6 (realisability; PROVED except the squarefree choice, which is SKETCH + exhibited).**
- Prescribe ε_π = ±1 on all monic irreducibles of degree ≤ d. Let Π be their product, of degree D = Σ_{e≤d} e·I_e ≤ q^{d+1}/(q − 1).
- CRT gives r mod Π with the prescribed quadratic characters. Every f ≡ r (mod Π) realises the pattern, with genus ≤ (deg f)/2.
- So arbitrary patterns are realised up to norm y_real ≍ genus, against the ceiling's y_ceil = q^{M*} ≍ genus².
  - Example: INERT3, pattern (all inert) on the finite places of norm ≤ 27 at genus 14.
- This is the same shape as RK-2 (CRT ≈ log|D| vs Ankeny (log|D|)²) and H Theorem R (log T·log log T vs (log T)²). In F the gap
  between y_real and y_ceil is closed by a THEOREM (F-5 + F-2), not left open.

## 6. Failing controls (P6; out/fake.out 64d73510, fake_cert.json 4b1122ec, fake_search.json 5c6a6983)

**Search (EXACT, then COMPUTED guide).**
- Scope: genus 2 over q = 3, 5, 7 (|c₁| ≤ 4q, |c₂| ≤ 2q²) and genus 3 over q = 3 (|c₁| ≤ 8, |c₂| ≤ 20, |c₃| ≤ 40).
- Filters:
  - FE;
  - RH failing EXACT;
  - max|α| < q;
  - 0 ≤ N_m ≤ 2(q^m+1) for m ≤ 300, plus the tail bound 2g(ρ/q)^{301} < ½;
  - place counts n_d ∈ ℤ_{≥0} for d ≤ 300.
- **Result: 1260 in-class counterfeits.** Every one is negative at some M ≤ 6 (float guide). None is negative at M ≤ M* (q = 3, g = 3:
  M_neg ≥ 4 > M* = 3; g = 2: M_neg ≥ 3 > 2). That is consistent with F-3 on 1260 objects (COMPUTED).

**Certified controls.** "first negative M" is an Arb Rayleigh quotient < 0 for an exact rational vector; T_{M−1} is LDL-certified PD.

| control | P(u) | in 𝓒? | RH failure (EXACT) | first m with Hasse–Weil violated | first negative window M (Rayleigh ≤) |
|---|---|---|---|---|---|
| (a) ff1 FF fake, q = 3 | 1 − 2u + 9u² − 6u³ + 9u⁴ | no (N_2 = 24 > 20) | h has non-real roots 1 ± i√2; \|α\|² = 6.835, 1.317 | 2 | **3** (−1.181) |
| (b) q = 3 | 1 − u − 3u² − 3u³ + 9u⁴ | yes; N = 3, 3, 9, 75, 168, 639 | h root 3.5414 > 2√3 | 5 | **4** (−0.4523) |
| (b) q = 5 | 1 − u − 6u² − 5u³ + 25u⁴ | yes | h root 4.5311 > 2√5 | 5 | **4** (−0.2574) |
| (b) q = 7 | 1 − 7u + 23u² − 49u³ + 49u⁴ | yes | h root 5.3028 > 2√7 | 5 | **4** (−0.002159) |
| (c) HW-blind, q = 3, "g" = 3 | 1 − u² − 7u³ − 3u⁴ + 27u⁶ | yes; N = 4, 8, 7, 68, 209, 725 | h root 3.46686 > 2√3 = 3.46410 | **28** | **6** (−0.04900) |
| (d) Bombieri p. 239, any q | (1 − qu)(1 − u) | yes (b ≡ 0) | α = q | 1 | **2** (2 − ν_1 < 0, EXACT) |

**Reading.**
- Each counterfeit satisfies every hypothesis of F-1 (rational, FE, so the Toeplitz identity and explicit formula hold) and of F-3
  (in-class, so it is certified for M ≤ M*). It fails exactly F-2's hypothesis |w_j| = 1, and its window form is certified
  negative. **Refusal is at the Weil step and nowhere earlier**, as the lead's control requires. (a) is additionally refused at the
  trivial bound (disclosed in PREREG).
- (c) is the sharpest. The window at M = 6 sees only S_1..S_5, and every one of them obeys the Hasse–Weil bound; Hasse–Weil holds
  through m = 27. The negativity is the joint (Toeplitz) constraint.
  - Hence the input that certifies a genuine curve at M = 6 is NOT window-scale short-sum control. It is the spectral statement,
    which Weil/BS reach through bounds at every large m plus rationality (Bombieri p. 239's approximation argument: v_1 bounds for all
    extensions ⇒ |ω| = √q).
- Explicit negative test functions: g = Σ_r x_r 1_{[−L + rλ, −L + rλ + ε)} gives R_F(g) = λε·xᵀT_Mx < 0 (F-1(c)).

## 7. The exact geometric input, and what is missing over Spec ℤ (lead's item (2))

**In FF.** The input is |w_j| = 1 for the 2g Frobenius eigenvalues on H¹ (Bombieri (3)), used as T_M = V*V (F-2).
- **Weil's route:** RR on C × C plus the algebraic index theorem (Clay :454–457).
- **BS route:** RR on C, the Frobenius fixed-point vanishing count (p. 236 Thm 1), the Galois-cover lower bound (pp. 239–240) and
  rationality (p. 239).
- **Where short sums enter.** Short-sum bounds enter only through BS's (5), for q^m > (g + 1)⁴ (norm ≳ genus⁴, BEYOND the window
  ceiling's genus²), and they are needed along the whole tower m → ∞: any finite range of m is not enough (counterfeit (c), §6;
  bb R-1). Rationality then turns the bounds for all large m into |w_j| = 1, and hence into positivity at every window.

**Missing over ℤ on record, each with a record anchor.**
1. **Rationality / finite rank.**
   - Over F_q, positivity at window L is a fixed 2g-rank Gram statement, and bounds at large m determine each eigenvalue.
   - Over ℚ the zeros are infinitely many and no finite-rank Gram representation is on record (orth2/tensor N2: "rationality with known
     poles … has no analogue"; the k → ∞ trick gains nothing).
2. **The tower F_{q^r} at fixed genus.** BS proves (5) along the extensions F_{q^r} and lets r → ∞ at fixed g. Over ℤ there is no
   "degree separate from scale" (FF-1 gates/gate0.md fba0a8b6 :91–93, CITED-RECORD; a survey result).
3. **The base.** F_q(T)'s own form is ≡ 0 (F-1(a)), so the class is centred at a base whose RH is trivial (genus 0, Clay :358).
   - Over ℚ the base is ζ. Centring RK-2's class at ζ would need ζ's positivity, which is RH. That is why RK-2 pays c_C = log 3 and F
     pays nothing.
4. **The analogue of the decisive H0 question.**
   - H's Corollary O′_T needs misalignment of p^{iT} on p ≤ (log T)², which RH implies and the VK gap leaves open (rk3/H §4).
   - In FF the analogue (a non-split / split place below norm ≍ genus²) is F-5, a theorem from Weil.
   - **The FF positive control confirms that the ceiling-beating input in RK-2/H is exactly "RH for the object itself, in spectral
     form". It does not supply that input over ℤ.**

**(Derived sign lost), CORE :104–127.**
- (i) is avoided: no multiplicative prime weight. The sign is a Gram matrix of eigenvectors.
- (ii) is avoided: the pole cancels exactly against the base's prime term, and there is no archimedean place.
- **But the sign is not derived from prime data.** Counterfeit (c) has prime data obeying every window-scale bound through m = 27
  and is negative. The sign is geometric (index theorem / BS + rationality).
- So the FF control does NOT meet CORE's refutation clause ("sign derived from prime data … survives the completion"). It confirms
  the pattern's scope: where the completion is harmless (FF), the sign still comes from outside the primes.

## 8. KT-RK3 scoring (CALIBRATION, not exclusion; PLAN §4)

| item | status |
|---|---|
| 0 Statement exact | No exclusion for ζ is claimed. FF statements are exact: F-2 for every curve and every L; F-3/F-4 for every q, g, with M* certified on the grid g ≤ 10⁶; F-5 for odd q. |
| 1 Labels | Every step labelled. Load-bearing: Weil's RH (Bombieri 430 p. 234 (3), CITED-READ), Weil's criterion (Clay :450–457, CITED-READ). F-1 PROVED here (Poisson + FE). Numbers CERTIFIED/EXACT. FROM MEMORY: Y1's collapse rate (context only, not load-bearing). |
| 2 Uniformity | F-2 is a theorem for every curve and every L (the analogue of "every T"). F-3 is a theorem for every class member. The 39 curves are calibration instances. |
| 3 No circularity | (3a) For ζ: none, since no ζ input is used. For FF: the short-sum input is Weil's RH itself. That is legitimate there (a theorem) and it is exactly what over ℤ would be RH-strength (F-5 ↔ rk2 §5.3; Theorem R ↔ F-6). (3b) Realisability F-6: CRT, PROVED; squarefree selection SKETCH plus exhibit. (3c) Euler-product input named: N_m are point counts, i.e. the place (Euler) structure of the double cover, 0 ≤ N_m ≤ 2(q^m + 1). |
| 4 Detection | In FF detection is EXACT, not W1C: any off-circle w makes T_M indefinite for some M (F-2 converse). Certified at M = 2–6 for every control. W1C's Theorem A is not used, so not scored. |
| 5 Calibration | Closure rule by hypotheses: DH, EP5, TW, G, Weng, BDR are number-field objects and outside this track's class, not run. The FF counterpart of CORE (i)–(v): genuine curves certified at every L, counterfeits refused at the Weil step (P6, including an in-class and a Hasse–Weil-blind one). Minimal pair (vi): (G2F3, FF fake) share c₁, c₃, c₄ and N_1 = 2 and are separated at M = 3, where the fake goes negative while G2F3 stays positive to L = 2.197 and nonnegative beyond. FF fake is refused at the trivial bound as well. |
| 6 Known limits | Consistent with Weil/BS (a theorem being checked). Nothing beyond VK is claimed for ζ. AH and (Phase) are not engaged. Within FF, F-3/F-4 are the analogues of RK-2 Theorem O and H Theorem O_T. |
| 7 Governance | bb: PASS (CONFIRMED), REVIEW_RK3_F 80e10172. Nothing leaves the team without the user's word. |

**Gate: NO (for ζ).** Positive control: PASS.

**Proposed record sentence** (for the lead; not applied):
> RK-3 F: over F_q(T) the window form is exactly λ·T_M (Toeplitz in Frobenius traces; the pole cancels against ℙ¹, no
> completion loss). The double-cover class has an RK-2 type ceiling at e^L ≍ genus, attained exactly by the all-split member.
> Termwise Hasse–Weil at window scale does not move it. A counterfeit obeying Hasse–Weil for m ≤ 27 is negative at M = 6. Weil's
> RH in spectral form (2g eigenvalues on the circle: T_M = V*V) certifies every window, and makes the least-split-place condition
> (RK-2's Cor. O′, Ankeny scale) a theorem. The input is rationality + finite rank + point-count bounds along the whole tower
> F_{q^m}, m → ∞ (no finite range of m suffices), which has no Spec ℤ analogue on record.

## 9. PREREG predictions against outcomes (PREREG 6f9cb4e7)

| prediction | outcome |
|---|---|
| P1 prime = zero side ≤ 1e−10 | **HIT** (≤ 9.1e−16). The discretised-minimisation sub-check was **NOT RUN** (§2) |
| P2 curves: RH EXACT, λ_min(T_M) > 0 for M ≤ d, never negative | **HIT** on 39 curves. "Never negative to M = 60" is PROVED (T = V*V), not scanned |
| P3 M* = 1 + 2 log_q(2g(1 − 1/q)) ± 2; certified windows exceed M* for g ≥ 3; d/M* ~ g/log g | **HIT** (54/54 in band; d = 2g > M* for all g ≥ 2; 60/7 at g = 30, q = 3) |
| P4 M* ≤ M*_HW ≤ M* + 2 | **HIT** (gap 0 everywhere; g = 1 non-strict at M = 2) |
| P5 least split within F-5 bound (weak) | **HIT** (as stated in PREREG for m0; the proof needs odd m, which only weakens the bound and changes no check) |
| P6(a) FF fake: certified, first negative M = 3 | **HIT** |
| P6(b) in-class counterfeit exists; certified for M ≤ M*; negative at some M; refused only at the Weil step | **HIT** (1260 found; 3 certified at M = 4) |
| P6(c) Hasse–Weil to M₀ − 1 but negative at M₀ | **HIT** (Hasse–Weil to m = 27, negative at M = 6) |
| P6 falsifiers (counterfeit PSD to 60; in-class counterfeit refused by F-3) | **not triggered** (all 1260 negative by M = 6; none negative at M ≤ M*) |
| P7 verdict: positive control PASSES; gate NO | **HIT** |

## 10. OPEN

1. **Squarefree selection in F-6** is SKETCH (exhibit only). The standard count of squarefree polynomials in a progression mod Π
   (FROM MEMORY, Carlitz-type) is not cited at source.
2. **Analytic F-2 margin law.** A lower bound on λ_min(T_M) for M ≤ 2g in terms of root separation is not derived. The certified
   values (as small as 9.2e−4) depend on how close the Frobenius angles are.
3. **Higher-degree covers** (degree n over ℙ¹, class 0 ≤ N_m ≤ n(q^m + 1)), the analogue of RK for non-quadratic K: not run. Same
   Perron argument expected, with n in place of 2.
4. **The Weil-island cross-check.** Axiom's Weil formalisation (memory reference_axiom_weil_lean; not read at source this session)
   could kernel-check the RH input for specific curves. Deferred by the user's priority, as PREREG_LEAD says.
5. **A transfer to ℤ is not proposed.** §7's three missing inputs (rationality / finite rank, the fixed-genus tower, a base with
   trivial RH) are recorded obstructions already (orth2/tensor N2; FF-1). Nothing here suggests a way around them, and the positive
   mindset found none: each candidate ζ-side substitute (a finite-rank truncation of the zero sum; height-T as a tower; centring at
   ζ) is RH-equivalent or circular by KT1/KT39.

## 11. Files (rk3/F/; md5 first 8)

- **Pre-registration:** PREREG.md 6f9cb4e7; PREREG_LEAD.md 81a8fd82 (unedited).
- **Scripts:** f_curves.gp ba49cc3b; f_lib.py eca3b578; f_p1.py dc07fa75; f_cert.py 9ec911d2; f_fake.py 1f46f82e; f_inert.py 54fb16ab.
- **Outputs:**
  - out/curves_gp.txt 7ba6812e;
  - p1.out f9ba1196, p1.json e84ec4e7;
  - cert.out 83f8911c, cert_AB.json 6d00491d;
  - fake.out 64d73510, fake_search.json 5c6a6983, fake_cert.json 4b1122ec;
  - inert.out 59b0a3fa, inert.json 640390db.
  - DONE files: p1.DONE, cert_AB.DONE, fake.DONE.
- **Environment:** python-flint 0.9.0 + mpmath 1.3 ([local venv]), PARI/gp (exited via quit), BLAS threads 1,
  1 worker.
