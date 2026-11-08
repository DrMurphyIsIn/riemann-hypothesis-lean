# Wave 5 / Z0: matrix v3, third-order combinations, CORE-line drafts, Q7 (agent Z0, 2026-11-01)

Agent Z0, for the lead. AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is
a status, not a prediction. **Nothing here is progress on RH.** Brief: dq1/WAVE5.md (2ad590b4, with Amendment 1 F1–F6 applied
throughout: HI in its F1 form, N-1 as uniqueness, FLINT = FLINT trust class and local only, Y3-derived results in trust class T3,
interlacing propagates lower bounds only), §3 Z0, followed item by item:
(1) refresh Y0's matrix with every Y1–Y4 asset and blocker and the FLINT window (§1–§2); (2) third-order combinations (§3);
(3) CORE-line drafts O-I to O-XI with REVIEW_Y4's corrections, for bb (§5; CORE.md is NOT edited); (4) Y0's Q7 as a proved lemma
with a Lean statement layer (§4); (5) a wave-6 top 6 (§7).

**Labels.** As Y0 (Y0/matrix_v2.md:8–11): CITED-READ = read at source this session; RECORD = quoted from a team file with file:line;
PROVED = an elementary argument written here; EXACT = a sympy symbolic/rational identity check run here (exact, not Arb, not
Lean); COMPUTED = float; FROM MEMORY = never load-bearing; PROPOSED = a combination to attempt. Ids continue Y0's: blockers B113+,
assets A115+, anti-combinations AC17+, third-order combinations T1–T13. The O-families keep Y0's numbers.

**Process.** Desk only. One sympy script (Z0/z0_fr_check.py, 0.6 CPU-s, 1 core, no BLAS). No git, no Lean, no lake, no
subagents, no external code, nothing under [local path] touched, nothing in /tmp. Read-only outside Z0/. One alphaXiv read (§6).

---

## 0. One screen

1. **Ledger delta.** Wave 4 adds 37 assets (A115–A151) and 22 blockers (B113–B134), §1. Of Y0's rows, 11 moved (§2): the cluster
   clause B78 is now a THEOREM for lattice adversaries (Y2 NG1) and is dissolved on P2's window by FLINT; the location-free clause
   B69 is Theorem NG and KT76; banking B93 is reversed to L = 1.75 (Y1, zero-free, the DH rung); the Reach line B35 gains an excised window
   [10¹³, 10¹³ + 1000]; Y0's Q2 is answered (run as Turing, 350× cheaper than boxes).
2. **Third-order combinations (§3).** Thirteen named; four carry a PROVED or EXACT piece written here:
   - **T1** Y1 A2 × Y4 HI/B5: a zero-free, certified windowed Hodge index, ν₋(R_L) ≤ 1 for every L ≤ 1.75 (PROVED from Y1's
     certificates by subadditivity; the equality ν₋(R_L) = 1 needs one Arb Rayleigh quotient per L, which is Z1's). Per Amendment 1
     F1/F3 this is calibration evidence for HI (RH ⇒ ν₋ = 1), not an exclusion: interlacing propagates lower bounds only.
   - **T2** Y2 NG1 × Y4 B4: a PROVED lower bound on the visibility length, L_vis(γ) ≥ ¼ log(γ/2π), for the lattice-adversary class
     (T_op < T_wall at the tabulated L is an observation, not a theorem);
     with Y0 A74's COMPUTED η-side, the first two-sided reading of "onset grows with height".
   - **T4** Y2 FLINT × CORE (Reach): a one-clause CORE delta (§5.12).
   - **T5** Y3 K3 × Y4 HI(β) × Y0 AC12: three Siegel-shaped walls are one object (AC17).
3. **Q7 done (§4). Lemma FR (finite prime-side resolution), PROVED with EXACT checks.** For every window L and coefficient length
   N there is F_K = ζ·R_K(2^{−s}) with Λ_F ≥ 0, ζ's FE and conductor, an Euler product over the actual primes, multiplicative
   coefficients equal to ζ's for n < 2^K, ζ's Weil form at every window below K log 2/2, and no off-line zeros beyond ζ's, which
   is outside P* through two GLOBAL axioms only: infinitely many poles (with a double pole AT s = ½) and Ramanujan. **New
   against Y0's Q7:** (i) zero-side resolution is NOT blind (a winding box of radius < π/(2L) around ½ separates every such F_K),
   so the statement has two clauses with two different fake families (W-B for prime-side data, Blaschke/lattice for zero-side
   data); (ii) F_K is RH-equivalent to ζ, so the RH-relevant clause is Y2's NG1, not W-B; (iii) no object on record matches a
   MIXED datum (prime side at L and any zero- or pole-side datum containing a neighbourhood of ½; "T ≥ π/(2L)" is sufficient,
   not sharp, bb Z-4) while lying outside P*: a located question (B135), not a theorem.
4. **CORE-line drafts (§5)**: O-I to O-XI rewritten with REVIEW_Y4's five corrections (NG (d) conditional; Pólya homotopy under
   (c); κ(1.75) ≥ 2 CERTIFIED as the DH calibrator; windowed HI gives κ ≤ 2; the NG (d)/B92 link removed), REVIEW_Y0_DELTA's O-XI
   nit (already in Y0 05088ff2), and wave-4's theorems folded in; plus three deltas to CORE's standing lines (Reach, Precision, Sign
   source over Z). For bb. Nothing in CORE.md is changed.
5. **New avenue (§6, CITED-READ):** converse theorems with poles (Neururer–Oliver 1809.06586, after Booker–Krishnamurthy and
   Raghunathan [Rag10]): "the trivial twist has at most finitely many poles" is the hypothesis a converse theorem needs, and it is
   exactly the axiom the W-B family breaks. The pole count is the resolution-free axiom in O-VII/O-VIII, and the literature already
   treats it as such. Not load-bearing.
6. **Wave-6 top 6 (§7):** certified inertia staircase + Lean replay (Z1's line); the mixed-datum calibration question (new);
   the visibility-length law on Y1's engine; non-periodic rigidity on the FLINT window (Z2's line); the unconditional 9/32
   ladder (Z3's line); the coupled multi-band certificate (Y1 B3, Z4's line). Conditional on Z1–Z5, whose directories were empty
   when this memo closed.

---

## 0b. Inputs (md5, first 8 hex)

| file | md5 | read |
|---|---|---|
| dq1/WAVE5.md | 2ad590b4 (Amendment 1 applied; the first draft of this memo was written against e574af4a) | all |
| dq1/WAVE4.md | 1a847b4f (as recorded by Y0; current file read in full) | all |
| Y0/matrix_v2.md | **05088ff2** | all (1047 lines). = da0c2481 + the O-XI nit of REVIEW_Y0_DELTA (:881), verified by diff |
| Y1/memo.md | **a38e27f0** (reviewed 0438fab0 + delta bb76c191 + §13; REVIEW_Y1_L175 965a9b4c CONFIRMS §13) | §0, §8b–§12, §13.4, cost/table lines |
| Y2/memo.md | f4b0133c | §0, §1, §3, §8, §8b, §9, §11 |
| Y3/memo.md | 3779ce49 | §0, §2, §6, §7 |
| Y4/memo.md | 9d9dbd1b | §0, §2, §6–§9, §11 |
| REVIEW_Y0 / _DELTA | 50ce9595 / c6c4714e | all |
| REVIEW_Y1 | 5dcc2b16 | all |
| REVIEW_Y2 / REVIEW_Y2_FLINT | eb9a3c06 / 8324f543 | verdicts |
| REVIEW_Y3 | 799a8fa8 | verdict |
| REVIEW_Y4 | bd73844d | all |
| CORE.md v.16.1 | fcea6760 | all (153 lines) |
| KT_INDEX.md v.12.1 | 64454eae | :3, :122, :144, :173 (KT46), :201–203 |
| KT76_KT-LF.md | 0edbbe97 | all |
| X4/memo.md | c9cfae36 | :483–515 (Lemma W-B, proof, scope) |
| S2/memo.md | 7802741e | :695–726 (H-M) |
| Neururer–Oliver 1809.06586 (alphaXiv text) | — | abstract; intro ll. 100–135, 160–175; l. 247 (Thm 1.1 head); ll. 480–490, 7975–7985 |

Not read: Y1–Y4 scripts and out/ files (their recorded md5s are cited through the memos and reviews); Z1–Z5 (empty at close).

---

## 1. Ledger delta: wave-4 NEW ASSETS and NEW BLOCKERS

Status as the source and its review label it. "bb" = REVIEW_Y<k>. Anchors are the memos' own §10/§8/§7/§8 lines.

### 1a. Assets A115–A151

| id | from | asset | status | anchor |
|---|---|---|---|---|
| A115 | Y1 A1 | the zero-free full-class chain: X1's band inequality with the low band read on the prime side, Q ≥ POLE + (β − η)‖g‖² + C(g), no zeros | PROVED (bb C1–C9 re-derived) | Y1/memo.md:99–130; y1_fz2.py:129 |
| A116 | Y1 A2, A11 | zero-free full-class certificates at 0.5 … 1.75: λ ≥ 3.9736e−30 (1.0), 3.4663e−35 (17/16), 1.4208e−43 (1.15), 3.8649e−49 (1.2), 4.1678e−62 (1.3), 5.8947e−78 (1.4), 2.9648e−96 (1.495), **1.8266e−167 (1.75, Kaiser–Bessel kernel, ≈ 7.5 CPU-h, the DH rung; the same pipeline refuses DH at its head, certified indefinite −2.6897e−23 / −7.7812e−21)**. The KB pipeline's 2.4599e−96 at 1.495 against sinc^k's 2.9648e−96 is a design difference, not an error (bb) | CERT (Arb; bb REPRODUCED Z7s, Z6s_L1.4d; **1.75 CONFIRMED, REVIEW_Y1_L175 965a9b4c**) | Y1/memo.md:17–26, :879, §13; Z7s certificate.json 7694b4a0; L175_full/Z/certificate.json f3c527bf |
| A117 | Y1 A3 | ζ-positive / EP5-negative, full class, zero-free, at L = 1.495 > 1.493945 | CERT | Y1/memo.md §6.1 |
| A118 | Y1 A4 | ζ ∈ [7.9431e−101, 8.0235e−101] / DH ≤ −2.2132e−23 (even), −7.1717e−21 (odd) on V_192 at 1.75, both zero-free | CERT (bb item 5) | Y1/memo.md §6.2; DH_L1.75_N192_v2.json 1ab67a51 |
| A119 | Y1 A5 | zero-free class-Gram engine on V_N for ζ, DH, EP5, H, Gdiv (reproduces W1's witnesses to 12 digits) | CERT engine | y1_class.py:101, :155 |
| A120 | Y1 A6 | rigorous Bernstein-ellipse quadrature for Weil-symbol integrands (digamma rectangle bound) | PROVED/Arb (bb R-box ✓) | y1_lib.py:125; y1_fz2.py:61–93 |
| A121 | Y1 A7 | verified Cholesky at m ≈ 1850, 448 bits, ≈ 4 min | CERT method | y1_lib.py:273; y1_chol.py |
| A122 | Y1 A8 | **Lemma B**: a compactly supported symbol gives a PSD form on PW_L iff σ ≥ 0 a.e.; kills every separately certified band | PROVED (bb §3) | Y1/memo.md:309 |
| A123 | Y1 A9 | λ_max(P_L) is twist-invariant under modulation | PROVED (bb §3) | Y1/memo.md:273 |
| A124 | Y1 A10, A12 | cost laws, measured: CPU ≈ 5.0·(N/232)^2.24 s; margin slope 62 → 193 per unit L on [0.8, 1.495]; N_cut ≈ eLT♯/2, cut to 11 810 at 1.75 by the Kaiser–Bessel kernel (split distance ÷ e); next rung L ≈ 1.86 ≈ one order of magnitude more (COMPUTED extrapolation) | MEASURED | Y1/memo.md §4, §5.3, §13.4 |
| A125 | Y2 NG1 | **pair-lattice no-go**: for B < πρ (X < √(t/2π)) a lattice of off-line pairs at any η < ½ has the same band-B explicit-formula data as the on-line lattice; equality clause only without far-field control (bb N-1) | PROVED (bb) | Y2/memo.md §3.2 |
| A126 | Y2 Lemma P | periodic reduction: slice = trigonometric polynomial, all-g = Toeplitz T_K | PROVED (bb) | Y2/memo.md §2.3 |
| A127 | Y2 NG2 | certified witnesses at X = 10⁷: W_s (η = 0.4939, slice m ≥ 1.1549), W_m (passes P2's four slices at 10¹³), W_g (η = 0.2340, all-g T_K − 0.25I ⪰ 0; periodic exact, embedded only on localized classes) | CERT (Arb; bb byte-identical) | Y2/memo.md §3.3 |
| A128 | Y2 Thm S | all-g at band B sees every off-line pair of a periodic configuration once M = K + 1 ≥ N, i.e. X ≥ t/2π | PROVED (periodic; general SKETCH) | Y2/memo.md §3.4 |
| A129 | Y2 Lemma R | periodic rigidity of equality data for K ≥ ⌊N/2⌋ + 1 | PROVED (bb; a_{N/2−1} ≠ 0) | Y2/memo.md §4 |
| A130 | Y2 Thm I | P2's M3-iso with H discharged by P2's batch (67/67 chunks, floor 0.42617): η* = 0.4347 at (η₁, R) = (0, 1000) | CERT + PROVED (bb) | Y2/memo.md §3.1 |
| **A131** | Y2 §11 | **FLINT ground-truth window**: every zero with ordinate in [10¹³, 10¹³ + 1000] is on the line and simple; 4471 zeros; N(10¹³) = 43 124 192 297 102. **FLINT trust class, LOCAL ONLY** (Amendment 1 F4): it says nothing outside the window | FLINT trust class (bb CONFIRMED; second driver) | Y2/memo.md:659–671; window_summary.json c98588d9 |
| A132 | Y2 §5 | DH cluster calibration: 13 clusters, onsets η_max·log X ∈ [1.26, 2.51] | COMPUTED | Y2/memo.md §5 |
| A133 | Y2 §8b.1 | direct Arb argument-principle boxes: ζ [0.51, 1.1] × [T, T + 1] winding 0 at T = 10⁶ (64 s) and 10⁸ (61 s); DH/EP5 controls winding 1; 10¹³ cost ≈ 3 CPU-h per unit box, EXTRAPOLATED | CERT pilot (bb reproduced) | Y2/memo.md:472–490 |
| A134 | Y3 A1 | Theorem Y3: Λ_χ ≤ 0.27912 < 9/32 for every real primitive χ, given OAI's kernel-checked 7/8 | **trust class T3** (Amendment 1 F5; Arb; bb PASS; m ≥ 10⁸ via C2) | Y3/memo.md §0, §3.4 |
| A135 | Y3 A2 | U1: Λ_χ ≤ 0.49330 < ½ for every real primitive χ, no half-plane, GRH or zero input | **T3** (Arb; bb PASS; novelty checked) | Y3/memo.md §3.5 |
| A136 | Y3 A3 | U2: Λ_χ < 9/32 unconditionally for odd m ≥ 15 848 932, even m ≥ 36 307 806 (margins 1.36e−4, 9.67e−6) | **T3** (Arb; bb PASS) | Y3/memo.md §3.5 |
| A137 | Y3 A4 | p-general TL-floor certifier and sweep (40–125 s per band) | code | y3_sweep.py:1; y3_cert.py:13 |
| A138 | Y3 A5 | Lemma Z′ (P2′) for 3 ≤ m ≤ 10⁸ (76 800 boxes) | Arb (bb PASS) | p2z_small.py:58 |
| A139 | Y3 A6 | Lemma Γ↓: \|Γ(x + iy)\| ≥ Γ(x)e^{−π\|y\|/2}(1 + 4y²)^{−1/2}, x ≥ ½ | PROVED (bb re-derived) | Y3/memo.md §4.3 |
| A140 | Y3 A7 | the exact unconditional wall: from q₀ = 1 the one-step route needs k ≥ 3.765; with the exact floor it stops at 10^{7.03} (odd) / 10^{7.34} (even) | COMPUTED + PROVED (elementary) | Y3/memo.md §2; f0_threshold.py |
| A141 | Y3 §4.6 | C2's G1 re-run with the B1–B4 repairs: 67 679 leaves, 0 failed; LX 3 069 / 0 / −0.7689010122. C2 COMPLETE again (the lead's call). Everything built on Y3 or U1 (A134–A141, T5, §7 rank 5) inherits **trust class T3**; FGMPS 4.3/4.18 "for every N" is the team's reading, auditor-checked only (F5) | Arb, T3 | Y3/memo.md §4.5–4.6 |
| A142 | Y4 A1 | **Theorem NG** (a) LF ∧ ND ∧ P ⇒ RH; (b) inertia = Weil on the eigen-span (ν₋ = #distinct off-line); (c) the triple intersection must be fake-free; (d) an implication with a strong hypothesis (operator-norm continuity along backward heat or Blaschke moves ⇒ not coercive at ζ) | (a)–(c) PROVED (bb); (d) PASS as an implication with two corrections | Y4/memo.md:118, :126, :156, :177 |
| A143 | Y4 A2 | Lemma K (Y4): κ = ν₋(Q on C_c^∞) = #distinct off-line zeros (finite N_off); κ_a ↑ κ | PROVED (bb; infinite case SKETCH) | Y4/memo.md:214 |
| A144 | Y4 A3 | **Theorem HI** (Amendment 1 F1 form): RH ⇒ ν₋(R) = 1; ν₋(R) ≤ 1 ⇒ N_off ∈ {0, ∞}; ν₋(R) ≥ 1 unconditionally. The converse ⇐ needs Lemma K's infinite case (SKETCH, B128): **"RH ⇔ ν₋ = 1" is NOT established** | (i)–(iii) PROVED (bb); converse SKETCH | Y4/memo.md:243; REVIEW_Y4:48, :133; WAVE5 F1 |
| A145 | Y4 A4 | Lemma J (m = 2): a Hermitian form making J₂(λ) symmetric is degenerate or of signature (1, 1); CC-block positivity ⇔ RH ∧ simple | PROVED m = 2 (bb); general m FROM MEMORY (GLR) | Y4/memo.md:147 |
| A146 | Y4 A5 | Corollary H: the Pólya homotopy contains RH-false members unconditionally, by the CH-free Hurwitz route (any negative critical point of Ξ/ξ*) | PROVED (bb §1.3 route) | Y4/memo.md:187; REVIEW_Y4:96–104 |
| A147 | Y4 A6 | Lemma DS: ejecting collisions need opposite Krein signature | PROVED (bb) | Y4/memo.md:464 |
| A148 | Y4 A7 | Krein-index instrument: arithmetic-side Ψ_F + Nyström inertia; ζ: ν₋(G) = 0, ν₋(R) = 1 at every a; Blaschke 2/3; DH ≥ 2 by a ≈ 1.85–1.9 (resolution-limited) | COMPUTED (bb bit-identical) | Y4/memo.md:291 |
| A149 | Y4 A8 | Corollary C: a DH-uniform location-free inclusion cannot beat Re s > 1 + η_DH (Saias–Weingartner Thm 4, bb CITED-READ) | PROVED | Y4/memo.md:162 |
| A150 | lead | KT76 = KT-LF numbered (user-approved), defining text KT76_KT-LF.md 0edbbe97 | — | KT_INDEX.md:203 |
| **A151** | bb REVIEW_Y4 §3 | **κ_DH(1.75) ≥ 2 CERTIFIED** (W1 gate3 via X1:754–757; parity sectors Q-orthogonal), reproduced zero-free by Y1 (A118) | CERT | REVIEW_Y4.md:149–155 |

### 1b. Blockers B113–B134

| id | from | blocker | face | letter | anchor |
|---|---|---|---|---|---|
| B113 | Y1 B1 | **SUPERSEDED (Y1 §13; bb REVIEW_Y1_L175):** full class at L = 1.75 cost ≈ 200 CPU-h as first built; the Kaiser–Bessel route certified it in ≈ 7.5 CPU-h (user-approved cap 16). What remains is the next rung, L ≈ 1.86, an order of magnitude more (COMPUTED) | P, cert | (b) | Y1/memo.md:594, §13 |
| B114 | Y1 B2 | **SUPERSEDED at X ≤ 8367 (Y1 §13):** adaptive exact-midpoint Bessel tables with Lipschitz radii are true enclosures (bb: no validation range is needed for rigour); the upward recurrence still fails at X ≈ 16 000, so Miller is needed only beyond the 1.75 rung | cert | — | Y1/memo.md:544, :595 |
| B115 | Y1 B3 | band-local certificates cannot be PSD (Lemma B); a COUPLED multi-band certificate is needed to use the 54/54 positive local margins | P | — | Y1/memo.md §5.2(d) |
| B116 | Y1 B4 | full-class twins for Γ_C / Γ_R(s+1) fakes need Δ_F with an archimedean multiplier (Ω_F − Ω), not built | cert | (b) | y1_controls.py:41 |
| B117 | Y1 B5 | own-code trust, PARTLY resolved: bb re-ran Z7s and the 1.75 post-product stages from copies, spot-checked the products, and checked Bessel tables and KB tails independently (REVIEW_Y1_L175); a full independent head evaluator for the 1.75 head is still not on record | cert | — | Y1/memo.md §8; REVIEW_Y1 §4; REVIEW_Y1_L175 |
| **B118** | Y2 | **the B-wall**: band-limited explicit-formula data are cluster-blind for X < √(t/2π), for positivity and for equality without far-field control (NG1). bb's N-1 is a UNIQUENESS statement only (Amendment 1 F2): a compactly supported change is distinguishable at any band with the far configuration held fixed, and the difference can be arbitrarily small; it is not a far-field mechanism and not stability. At 10¹³: X = 1.2616·10⁶ | R | (c) | Y2/memo.md §3.2; WAVE5 F2 |
| B119 | Y2 | positivity wall at P2's band: slices at X ≤ 10⁷ cannot exclude MTY-edge clusters (W_s, W_m) | R | (c) | Y2/memo.md §3.3 |
| B120 | Y2 | all-g at X = 10⁷: the cluster-free threshold over periodic adversaries is in [0.234, 0.494], open | R | — | Y2/memo.md §3.3, §4 O-Y2.3 |
| B121 | Y2 | missing theorem: non-periodic, stable local rigidity of equality data above B = ½ log(t/2π) | R | — | Y2/memo.md §4 Level 3a |
| B122 | Y2 §8b.1 | direct Arb boxes at 10¹³ ≈ 3000 CPU-h per 1000 units (extrapolated, probably low); Turing does it in 8.4 CPU-h with η* = 0 | cert | — | Y2/memo.md:485–492 |
| B123 | Y2 | Theorem S for general configurations is SKETCH (Beurling-density lower bounds); X ≥ t/2π is infeasible at 10¹³ (1.6·10¹² terms) | R | — | Y2/memo.md:242–245 |
| B124 | Y3 K2 | small conductor: the one-step S-floor bridge gives k ≲ 0.06, gain ≲ 0.003 | — | — | Y3/memo.md §3.1 |
| B125 | Y3 K3 | the unconditional route cannot pass 10^{7.03} / 10^{7.34} in one step from q₀ = 1; the wall is Siegel-shaped (a real zero at height ≤ 1 keeps q₀ = 1) | D | — | Y3/memo.md §2 |
| B126 | Y3 §6.1(B) | the barrier-cap composition with FGMPS needs their region-(a)/(b)/(c) verifier (no public code found); 25–250 CPU-h extrapolated from mesh sizes | cert | — | Y3/memo.md:559–565 |
| B127 | Y3 | Theorem Y3's m < 10⁸ half rests on OAI's 7/8; without it the uniform bound is 0.49330 | — | — | Y3/memo.md §0 |
| B128 | Y4 B1 | Lemma K's infinite case with positive accumulation of Re ρ − ½ is SKETCH; KT76's "⇐" uses it (bb K-1) | S | — | Y4/memo.md:230; KT76_KT-LF.md |
| B129 | Y4 B2 | HI needs an independent proof of ν₋(R) ≤ 1: a surface Riemann–Roch / Hodge index over ℤ (= CORE (Sign source over Z)) | S | (c) | Y4/memo.md:353 |
| B130 | Y4 B3 | the CCM-on-DH failure test is not run (CC matrix formulas with DH coefficients) | — | (b) | Y4/memo.md:398 |
| B131 | Y4 B4 | no visibility-length law; onsets below M = 640 are resolution-limited (bb N-4: they support only an onset upper bound at that M) | R | — | Y4/memo.md:339; REVIEW_Y4:157 |
| B132 | Y4 B5 | the Krein pilot is float (Nyström); no Arb Gram certificate | cert | — | Y4/memo.md:343 |
| B133 | bb REVIEW_Y4 §4 | **windowed parity is OPEN**: Y4's two parity-failure examples were wrong (F_{1,0.1} has κ(1.0) = 2 at M = 320; DH's κ(1.85) = 1 contradicts A151); a failure would need a certified odd-sector negativity at an L where the even sector is proved ≥ 0 on all of C_c^∞ | S | — | REVIEW_Y4.md:164–168 |
| B134 | bb REVIEW_Y4 §1.2 | NG (d)'s hypothesis (operator-norm continuity) fails for Weil's own form on L²(−a, a) along Blaschke moves (ΔQ ≈ 2.1 at a = 1, η = 0.3), so no construction on record is shown to meet it; "any proof of P must be exact" does NOT follow | S | — | REVIEW_Y4.md:91–94 |

---

## 2. Moves on Y0's rows (what wave 4 did to the standing ledger)

| Y0 row | before | after wave 4 |
|---|---|---|
| B78 / AC10 (cluster clause) | OPEN; Q2 proposed | **THEOREM for lattice adversaries** (NG1, A125): no band-B positivity or far-field-free equality datum sees a displaced lattice below the wall. CERTIFIED at X = 10⁷ (NG2). On P2's window the question is dissolved by FLINT (A131): η* = 0 there, no isolation clause. Elsewhere B118–B121 |
| B35 / CORE (Reach) | region B: γ > 3·10¹² + 4671 | plus γ ∉ [10¹³, 10¹³ + 1000] (A131; FLINT trust class, local only, F4). CORE delta §5.12 |
| B69 (location-free vs sign) | located | Theorem NG (A142); KT76 numbered (A150); HI as the exact independent-bound shape (A144). The continuity clause is conditional (B134) |
| B93 (banking) | "any certificate here is banking" (X1) | **REVERSED to L = 1.75 full class, the DH-discriminating rung**: Y1's certificates use no zero (A115–A116; bb CONFIRMED at 1.75). KT-SYN item 3 "without the zeros" now PASSES there. What remains is Y1 §7: zero-free, ζ-specific, not RH |
| B94 (zero-free DH rung ~5·10⁴ modes) | estimate | **SUPERSEDED**: certified at 1.75 with N_cut = 11 810 (Kaiser–Bessel) in ≈ 7.5 CPU-h, Q ≥ 1.8266e−167 (A116); B113, B114 superseded at X ≤ 8367 |
| B92 / B26 (no inductive step) | exchange law "zeros to T_op, digits to −log λ*/2" | the zeros never bought reach; the operator bound did (Y1 §0.2). Exchange law now zero-free: "operator bound to T_op(L′), digits to −log λ*(L)/2", with the measured cost law A124. The no-induction verdict stands |
| Q1 (Weil index) | PROPOSED | Y4 §11 folds K_Y0 and Lemma K; A151 is the calibrator; Z1 runs the staircase. Y0's (iv) reach bound stays SKETCH. NG1 adds the complementary fact: a window of half-support L sees no lattice adversary above T_wall(L) = 2πe^{4L} (T2 below) |
| Q2 (Arb boxes at 10¹³) | PROPOSED | ANSWERED: piloted at 10⁶/10⁸ (A133); at 10¹³ boxes ≈ 3000 CPU-h vs Turing 8.4 (B122); Turing run and CONFIRMED (A131). Q2 is closed as "run as Turing" |
| Q5 (precision law) | 3 two-sided brackets | 8 zero-free LOWER bounds (A116) at 1.0 … 1.75, two-sided only ≤ 1.15 (X1's upper bounds). Fit = Z4's task |
| Q6 (Lean psd replay) | PROPOSED | unchanged; Z1 emits at n = 16/32 |
| Q7 (finite resolution) | PROPOSED | DONE here, §4 (Lemma FR) |
| B32 (KF-1 blow-up) | Q1 proposal | Y4 §11.2(1): completing C_c^∞/rad W_L gives a Pontryagin space Π_{κ(L)}; the Krein–Langer classes remain FROM MEMORY (B136 below) |
| B110 (no psd emitter) | located by Y0 | unchanged (Z1) |
| A73 (M3-iso 0.4347) | CERT | superseded ON ITS WINDOW by A131 (η* = 0); the theorem type stands elsewhere (Theorem I, A130) |

---

## 3. Third-order combinations (a wave-4 asset × a wave-4 blocker of a DIFFERENT agent)

Each: (A) the pair; (B) the mechanism; (C) letter/face; (D) what is PROVED here, if anything; (E) cheapest attempt. The
reassortment rule (WAVE5 §1) is met by T1, T2, T5 and T8, each of which crosses two Y agents.

### T1. Y1 A116 (zero-free certificates) × Y4 B132/B129 (HI pilot is float; HI needs an independent bound): a zero-free windowed Hodge index

**(A)** A116 × B132, B129, B133. **(B)** Write Q_L = Q_pole + R_L on C_c^∞(−L, L), as Y4 §2.5 does (Q_pole = 2Re(ĝ(i/2)conj ĝ(−i/2)),
a rank-two hyperbolic term, ν₋(−Q_pole) = 1). Y1 certifies Q_L ≥ c_L‖g‖² with c_L > 0 for every complex g ∈ C_c^∞(−L, L), L ≤ 1.75 (1.75: bb CONFIRMED),
with no zero input.

**(D) PROVED here (one line).** A Y1 certificate at L gives Q_L > 0, i.e. κ(L) = 0 (bb Z-1). R_L = Q_L + (−Q_pole), and ν₋ is
subadditive on sums of Hermitian forms, so ν₋(R_L) ≤ ν₋(Q_L) + ν₋(−Q_pole) = 0 + 1. Hence **κ(L) = 0 and ν₋(R_L) ≤ 1 for every
L ≤ 1.75, CERTIFIED zero-free (Arb trust class).** Windowed HI by itself (ν₋(R_L) ≤ 1 without a positivity certificate) gives only
κ(L) ≤ 2 (bb REVIEW_Y4 §4, "≤ 2 not ≤ 3").
What is NOT proved here: ν₋(R_L) ≥ 1 at fixed small L. Y4's amplification at ±i/2 needs support [−τ − c, τ + c] with τ → ∞, so it
gives the lower bound only for the global form (bb REVIEW_Y4:133). At fixed L, ν₋(R_L) ≥ 1 is COMPUTED by Y4 §4 (a ≥ 0.25) and
is certifiable by one Arb Rayleigh quotient on a single explicit g (a prime-free window suffices below log 2 /2 = 0.3466, where
R_L = W_∞ alone and Ω(t) = Re ψ(¼ + it/2) − log π < 0 for small |t|; so a bump g gives R_L(g) = (1/2π)∫|ĝ|²Ω < 0 if the mass of ĝ sits
where Ω < 0: that is a numerical fact, not proved here).

**(C)** Not (c): "ν₋(R_L) ≤ 1 for all L" is HI's hypothesis, which gives N_off ∈ {0, ∞} (F1), not RH; the converse is SKETCH.
**Scope (Amendment 1 F3).** Interlacing propagates LOWER bounds to larger classes: a fake's certified ν₋ ≥ 2 on V_N(L) holds on
every larger class, but ζ's ν₋(R_L) ≤ 1 on the full class gives at most "= 1" there, and ν₋ ≥ 1 is already unconditional. So T1 is
**calibration evidence**, a certified consistency of ζ with HI on [0, 1.75], and becomes an exclusion statement only when paired
with a visibility-length law (B131; T2 is its lattice half). Faces S (as an index), P. **(E)** Z1's: one Arb Rayleigh quotient per L
on Y1's engine (A119) turns "≤ 1" into "= 1". Cost: seconds per L (the engine runs V_N class Grams in minutes; one vector is far less).

### T2. Y2 A125 (NG1) × Y4 B131 (no visibility-length law): a PROVED lower bound on the visibility length

**(A)** A125 × B131, with Y0 A74 (DH detection law, COMPUTED) and A151. **(B)** Y4's B4 asks for a law L_vis(γ, η): the smallest
window at which an off-line zero at height γ, displacement η, contributes a negative direction (κ_L ≥ 1).

**(D) PROVED here, from NG1.** Y2's band B is the support length of the test function g ∈ L²[−B/2, B/2], so B = 2L in Y0/Y4's
normalisation (half-support L; bb REVIEW_Y4 §3 settles that this is also Suzuki's a). NG1 says: for 2L < πρ = ½ log(t/2π) the
displaced lattice Z_η at height t has the same Weil-form data as the on-line lattice, so κ_L(Z_η) = 0. Therefore, **for the
lattice-adversary class, L_vis(γ) ≥ ¼ log(γ/2π)**, i.e. a window of half-support L is blind to every lattice adversary above
T_wall(L) = 2πe^{4L}. Numbers: T_wall(1.75) = 6890.3 (Y2 §8b.3's 6.9·10³ ✓), T_wall(1.15) = 625.1, T_wall(2.0) = 1.873·10⁴ (bb Z-3).
Compare X1's operator reach T_op(L): 78.1 (1.15), 2444.7 (1.75), 1.875·10⁴ (2.0) (A87): T_op(L) < T_wall(L) at every tabulated L.
**That is an observation, not a theorem** (bb Z-3): no result relates the two quantities, and a lattice adversary placed between
T_op(L) and T_wall(L) would simply be invisible to the window.

**The two-sided reading (located, not a law).** The η-side is COMPUTED only: DH's onsets η·log X ∈ [1.00, 1.43] (A74), i.e.
L_onset ≈ [0.50, 0.72]/η; Y2's cluster onsets [1.26, 2.51] (A132). For DH's first zero (η = 0.3085, γ = 85.70) this gives
L ≈ 1.6–2.3 against the certified κ_DH(1.75) ≥ 2 (A151) and the lattice bound ¼ log(85.7/2π) = 0.65. So at low height the η-side
binds; at height γ > 2π·e^{4·0.6/η}, i.e. γ ≳ 2πe^{2.4/η}, the lattice bound binds (for η = 0.3: γ ≳ 1.9·10⁴; for η = 0.1: γ ≳ 10^{11}).
Candidate law: L_vis(γ, η) ≥ max(¼ log(γ/2π), c/η) with c ∈ [0.5, 0.72] COMPUTED. **Scope:** NG1 is a statement about a WHOLE
lattice, not about one displaced pair in an on-line configuration; bb N-1 says a compactly supported change is visible in equality
data at any band, and whether it is visible in POSITIVITY data (a negative direction) at band < wall is exactly B131. So the lower
bound is proved for the adversary class, and the single-pair law stays open.

**(C)** Face R. Not a route. **(E)** Z1's staircase gives the η-side certified on DH (κ_DH(L) for L ∈ [1.6, 2.0]); a height-side
test needs a fake with a certified off-line zero above 10⁴ (DH's catalogue stops at 2·10⁴: a DH zero search at height ~10⁴ with
η ≈ 0.3 would test the crossover). Desk + ≤ 0.5 CPU-h.

### T3. Y1 A122 (Lemma B) × Y2 B120 (the open all-g interval) through Lemma P

**(A)** A122 × B120, A126. **(B)** Lemma P turns all-g at band B for a periodic configuration into the Toeplitz form T_K; Lemma B is
the continuous statement that a band-LOCAL form is PSD only if its symbol is ≥ 0. The fixed-K question (B120) is the finite
version where T_K ⪰ 0 does not force the symbol ≥ 0, which is why W_g exists. The emptiness of the interval (0.234, 0.494) for all-g
witnesses is an SDP-dual question per cell size N (Y2 O-Y2.3, NOT ATTEMPTED); Telperion `psd` / `sonc` can certify a dual
witness exactly once one is found in float. **(C)** Calibration only. **(E)** per N ≤ 16: float dual search, then exact `psd`;
ESTIMATE ≤ 1 CPU-h. Low payoff: it sharpens a wall, not a route.

### T4. Y2 A131 (FLINT window) × CORE (Reach) / Y0 Q2 / P2 A73

**(D) PROVED (trivial from A131; FLINT trust class, local only, F4).** Region B of CORE's (Reach) line loses the interval
[10¹³, 10¹³ + 1000]. Theorem I (A130) is superseded on that window; M3-iso's isolation clause is void there. The CORE delta is
§5.12. Not a route; a bookkeeping delta. Cost 0.

### T5. Y3 B125 (q₀ = 1 wall is Siegel-shaped) × Y4 HI (β) (ζ_K-HI is Siegel-hard) × Y0 AC12 (C2 stops at 1/log m): AC17

**(D) Reading from PROVED pieces (located barrier, not a route; the Y3 inputs are trust class T3, F5).** Three walls are one object, the Siegel scale:
- Y3 §2: q₀ = 1 is unconditional exactly because a real zero at height ≤ 1 on iℝ (a Siegel zero) is not excluded; beating 9/32 from
  q₀ = 1 needs k ≥ 3.765 (A140);
- Y4 HI (ii): the parity step "N_off is even" uses "ζ has no real zero in (½, 1)", and for ζ_K that is the Siegel problem;
- AC12: an unconditional Λ_χ = o(1/log m) would exclude Siegel zeros (bb's sanity rule).
**AC17:** B125 ≡ HI(β) ≡ AC12: the Siegel zero is the one input every unconditional-χ bound and every ζ_K index statement is
missing; and it is excluded nowhere on record. Z3's multi-step contraction from q₀ = 1 must therefore either use OAI's 7/8 (a
zero-free half-plane that excludes it) or show a mechanism that is not Siegel-sensitive. Recorded so Z3's target is read
correctly: "unconditional for every χ" means "Siegel-zero-compatible".

### T6. Y1 A115 (the chain runs verbatim for real χ) × Y3 B124 (small-conductor gain) × Y4 B131

**(B)** Y1 §8b names the twisted chain: Γ_R(s + a), weights Λ(n)χ(n), the same Schur bound. A zero-free window certificate κ_χ(L) = 0
for L(s, χ) would replace Platt's verified pairs in FGMPS's barrier only if "κ_χ(L) = 0 ⇒ every zero below T_op(L) has displacement
< η(L)" were a theorem. That is B131 again (the lower half of Lemma K at fixed L). Also: for a REAL zero β ∈ (½, 1) (Siegel), real
even g cannot see it at all (the pair {±i(β − ½)} contributes 2(∫g cosh((β − ½)x))² ≥ 0; one condition in the odd/complex sector only,
consistent with Lemma K's N_real count). Located: the combination needs the visibility law, and the Siegel case needs the odd sector.

### T7. Y4 A146 (Corollary H, homotopy fakes) × Y1 A119 (class-Gram engine): AC18, input side fixes the calibration set

**(D) Located.** H_t = (1 − t)ξ* + tΞ has no prime side (it is built from ξ and ξ* alone), so a prime-side engine cannot be
calibrated on it; a zero-side instrument (Y4's Nyström on zeros, Arb winding) can. Conversely the Blaschke and homotopy fakes are
zero-side-only, while DH, EP5, H, Gdiv, TW, EPQ2 carry explicit formulae. **AC18:** the zoo splits by input side exactly as the
certificate types do (AC10): prime-side certificates are calibrated on prime-side fakes, zero-side detectors on zero-side fakes,
and no fake on record serves both unless it has both an explicit formula and a certified off-line zero (DH, EP5, H do). For
KT76's calibrators this means the Blaschke index (COMPUTED) can only ever be certified zero-side.

### T8. Y1 A123 (λ_max twist-invariant) × Y0 Q3 / X2 (twist brackets; Z4): the zero-free twisted cost

**(D) PROVED (from A123 + A115).** The zero-free chain's operator bound λ_max(P_{L′}) is the same for every twist, and the prime data
enter only through the head. So a zero-free twisted certificate at L costs Y1's measured ζ cost at L, times the complex-Hermitian
doubling: a real-even run of 237 CPU-s at 1.15 (A116) becomes a 2n real form, ≈ 2^{2.24} ≈ 4.7× by A124, i.e. ≈ 19 CPU-min per
twist end. Z4's five directions × two ends ≈ 3 CPU-h at 1.15 (ESTIMATE from measured scalings), against Y0's banking-based 3–6 CPU-h.
Named for Z4; not run here.

### T9–T13 (one line each)

- **T9.** Y2 A129 (Lemma R) × Y4 A128/Theorem S × Y4 Lemma J: the periodic rigid regime K ≥ N/2 + 1 and the inertia regime M ≥ N are
  the undercomplete regime of Y4's "sees every zero AND has a sign" (Y2 §3.4). Z2's.
- **T10.** Y3 A139 (Lemma Γ↓) × Y1 B116 (archimedean multiplier for Γ_C twins): not useful; Y1's own digamma rectangle bound (A120)
  already covers Ω_F − Ω, and what is missing is integration code, not a Gamma bound.
- **T11.** Y2 A131 × Y4 A148 × NG1: a null test for Z2: any windowed index built from prime-side data localized at 10¹³ must be 0
  (ground truth + Lemma K's upper bound), and any rigidity reconstruction must return the all-on-line configuration there. F4
  (R-tail): the zero-side prediction for m_{10⁷} sums over ALL zeros, so comparing P2's values with the window needs a certified
  far-field tail bound; the window alone (FLINT, local) supplies none.
- **T12.** Y1 A116 × Y0 Q5: seven zero-free lower-bound data points; Z4 fits them.
- **T13.** Y3 A141 (C2 complete) × AC12: no change; the Siegel-scale reading of AC12 is unchanged by the re-run.

---

## 4. Q7: the finite-resolution statement as a proved lemma (Lemma FR)

### 4.1 Setting and inputs (RECORD)

X4's Lemma W-B (X4/memo.md:485–497; bb PASS with R1–R3): for K log 2 > 2L and θ ∉ 2πℤ,
R_K(T) = (1 − 2^{K/2}e^{iθ}T^K)(1 − 2^{K/2}e^{−iθ}T^K)/(1 − 2^{K/2}T^K)², F_K(s) = ζ(s)·R_K(2^{−s}), and (a) Λ_{F_K} ≥ 0; (b) ζ's Γ_R FE,
root number +1, conductor 1; (c) no off-line zeros beyond ζ's; (d) infinitely many poles (Li–Radziwiłł 1208.2684 Thm 4, bb
CITED-READ); (e) the prime-side Weil form of F_K at support L equals ζ's for every even g. Scope: balanced grafts only (X4:512).
S2's H-M separator (S2/memo.md:697–702): (M) the completion is the Mellin transform of a modular form; (E) a(mn)a(1) = a(m)a(n)
for coprime m, n, tested on mn ≤ 120.

### 4.2 Lemma FR (PROVED here; EXACT checks in Z0/z0_fr_check.py 401a45d3 → z0_fr_check.out c81ae6bd)

Fix a finite PRIME-SIDE datum D = (L, N): a window half-support L > 0 and a coefficient length N ≥ 1. Choose an integer K with
K log 2 > 2L and 2^K > N, and θ ∉ 2πℤ. Write a := 2^{K/2}, c := cos θ. Then F_K has the following properties.

- **(i) Weil form, all g.** For every complex g ∈ C_c^∞(−L′, L′) with L′ < K log 2/2, the prime side of the Weil form of F_K equals
  ζ's. *Proof.* X4 proves it for even g. For general g the prime side is Σ_n Λ(n)n^{−½}(f(log n) + f(−log n)) with f = g ⋆ g̃ supported
  in [−2L′, 2L′], so only Λ_{F_K}(n) with log n ≤ 2L′ < K log 2 enter, and there Λ_{F_K} = Λ by W-B step 1 (the extra weights sit at
  n = 2^{jK}). The pole and archimedean terms are ζ's (W-B(b)). ∎ (Consequently the ZERO/POLE side agrees too, by the explicit
  formula for F_K, which X4:688 records as used.)
- **(ii) Coefficients.** The Dirichlet coefficients satisfy a_{F_K}(n) = 1 for every n < 2^K, and a_{F_K}(2^K) = 1 + 2a(1 − c) ≠ 1.
  *Proof.* As power series in T, (1 − ae^{iθ}T^K)(1 − ae^{−iθ}T^K) = 1 − 2acT^K + a²T^{2K} = (1 − aT^K)² + 2a(1 − c)T^K, so
  R_K(T) = 1 + 2a(1 − c)T^K(1 − aT^K)^{−2} = 1 + 2a(1 − c)Σ_{j≥1} j a^{j−1}T^{jK}. Hence R_K(2^{−s}) = Σ_n b(n)n^{−s} with b(1) = 1,
  b(2^{jK}) = 2a(1 − c)·j·a^{j−1}, b = 0 elsewhere. The Dirichlet convolution a_{F_K} = 1 ∗ b gives a_{F_K}(n) = Σ_{d|n} b(d) = 1
  for n < 2^K and 1 + b(2^K) at n = 2^K. ∎ EXACT: the polynomial identity and the vanishing of the T¹…T^{K−1} coefficients for
  K = 1, 2, 3 (symbolic θ); the coefficient list [1, 1, 1, 5, 1, 1, 1, 5, 1] for K = 2, θ = π/2.
- **(iii) Multiplicativity and Euler product.** a_{F_K} is multiplicative; F_K = Π_{p≠2}(1 − p^{−s})^{−1} · (1 − 2^{−s})^{−1}R_K(2^{−s})
  is an Euler product over the actual primes with a rational 2-factor. *Proof.* b is supported on powers of 2 with b(1) = 1, hence
  multiplicative (for coprime m, n > 1 one of them is odd, so both sides vanish); a convolution of multiplicative functions is
  multiplicative. ∎ EXACT: no violation of a(mn) = a(m)a(n) over coprime m, n with mn ≤ 120 (K = 2, θ = π/2). So F_K PASSES H-M's
  (E) test at every N, and passes (M)'s FE half (W-B(b)); whether S2's (M) is meant to exclude an infinite pole set is not stated at
  S2:697–702, and this memo does not claim F_K fails (M).
- **(iv) Integral local data are possible.** For K even and 2a(1 − c) ∈ ℤ (e.g. K = 2, θ = π/2: b(4^j) = 4j·2^{j−1}), all a_{F_K}(n)
  are non-negative integers. EXACT for K = 2, θ = π/2 (a(4) = 5, a(16) = 21, a(4⁵) = 517, a(4¹⁰) = 36 869).
- **(v) Why F_K ∉ P*: two GLOBAL axioms.** (v1) Poles: R_K has double poles at s_k = ½ + 2πik/(K log 2), k ∈ ℤ; at k = 0 that is
  s = ½, and ζ(½) ≠ 0 (ζ(½) < 0 from the alternating series η(½) = (1 − 2^{½})ζ(½) > 0, the same fact bb uses in HI (ii)), so
  **F_K has a double pole at s = ½ itself**, and infinitely many poles on the line by W-B(d). (v2) Ramanujan fails:
  a_{F_K}(2^{jK}) ≥ b(2^{jK}) = 2(1 − c)·j·2^{jK/2} = 2(1 − c)·j·n^{½} at n = 2^{jK}. ∎ Both axioms are global: no finite prime-side
  datum tests "finitely many poles", and a Ramanujan bound \|a(n)\| ≤ Cn^ε tested on n ≤ N is passed by F_K whenever N < 2^K.
- **(vi) Zero-side resolution is NOT blind.** The lowest singularity of F_K on the line is at height 0 (the double pole at ½), and
  R_K's zeros nearest to ½ are at heights ±θ/(K log 2) with \|θ\| ≤ π, i.e. below π/(K log 2) < π/(2L). *Proof.* 2^{Ks} = 2^{K/2}e^{±iθ}
  gives s = ½ + i(±θ + 2πk)/(K log 2); K log 2 > 2L. ∎ So an Arb winding box around s = ½ of radius < π/(2L) (or any holomorphy check
  at ½) separates every F_K admissible for the window L from ζ. **Sharpness (bb Z-4):** the double pole at ½ sits at height 0, so
  ANY zero- or pole-side datum containing a neighbourhood of ½ separates F_K; π/(2L) is the height of R_K's lowest extra ZEROS and
  is sufficient, not sharp. EXACT/COMPUTED heights: K = 2: next pole 4.53, lowest zero 1.13
  (θ = π/2), admissible L < 0.693; K = 4: 2.27 / 0.57 / 1.386; K = 8: 1.13 / 0.28 / 2.773.
- **(vii) RH-equivalence.** Z(F_K) ∖ Z(ζ) lies on the line (W-B(c)), so RH(F_K) ⇔ RH. F_K is a P*-fake, not an RH-fake.

### 4.3 What Lemma FR says, exactly (the finite-resolution statement, two clauses)

> **(Res-P*) PROVED.** For every finite prime-side datum D = (L, N) there is an object outside P* (F_K, K log 2 > 2L, 2^K > N) with
> Λ ≥ 0, ζ's Γ_R FE and conductor, an Euler product over the actual primes with multiplicative (optionally non-negative integer)
> coefficients, no off-line zeros beyond ζ's, and the same datum as ζ: the same Weil form on C_c^∞(−L, L) and the same coefficients
> on n ≤ N. It is outside P* only through the pole count (infinitely many; a double pole at ½) and Ramanujan, both global, and it is
> separated from ζ by ANY zero- or pole-side datum containing a neighbourhood of ½ (height 0); the bound "height < π/(2L)" is
> sufficient, not sharp (bb Z-4). The quantifier order is ∀D ∃F, never ∃F ∀D: K grows with D.
>
> **(Res-RH) PROVED (Y2 NG1), different fake family.** For every band B = 2L and height t with 2L < ½ log(t/2π), a lattice of
> off-line pairs at any displacement η < ½ has the same band-B explicit-formula data as the on-line lattice, in positivity and in
> equality without far-field control. Its fakes are zero-side configurations, not Dirichlet series. For ζ's OWN prime data (L, N)
> no RH-false Dirichlet series with Λ ≥ 0 and a Γ-FE sharing ζ's coefficients to N is on record (X2's five E-nodes, B100).
>
> **(Mixed) located, not a theorem.** No object on record matches a MIXED datum, prime side at L together with any zero- or
> pole-side datum that registers the pole at ½, e.g. a winding count on a box around ½ of any size, or a zeros-only list to
> T ≥ π/(2L) (a zeros-only list below that may miss F_K, whose lowest extra zeros sit at \|θ + 2πk\|/(K log 2); bb Z-4, Z-4b), while
> lying outside P*: W-B grafts fail at height 0, Blaschke and homotopy fakes fail Λ ≥ 0 / the Euler product, and
> the lattice adversaries are not Dirichlet series. X1's banking certificates are exactly mixed data (zeros to 11 000 plus primes to
> e^{2L}). Whether a P*-outside or RH-false matcher of mixed data exists is NEW BLOCKER B135.

**What changes against Y0's Q7 draft (Y0/matrix_v2.md:613–637).** Y0 had the window half (RECORD), the coefficient half as a plan,
and "H-M's (M) fails through infinitely many poles (FROM MEMORY)". Here: (ii)–(iv) are PROVED and EXACT; the H-M claim is
withdrawn to what is proved ((E) passes; (M)'s FE half passes; the pole clause is not in S2's (M) wording); (vi) is new and reverses
Y0's implicit "or a height T" resolution: height resolution is NOT blind to W-B; (vii) and the two-clause form are new; the
quantifier order is made explicit; the double pole AT ½ is new (it is also the simplest statement of why the family is not in P*:
F_K is not even holomorphic on the critical line).

### 4.4 Consequences for CORE's closure rule (for bb)

- A mechanism whose ONLY inputs are prime-side data at finite resolution (a window L, coefficients n ≤ N, a Ramanujan bound on
  n ≤ N) proves nothing that F_K does not also satisfy; in particular it cannot prove "finitely many poles", "Ramanujan" or
  "holomorphic at ½". This is the operational form of O-VII (§5.7) and sharpens X4's M6 verdict from "pole budgets are invisible at
  finite L" to "pole budgets AND Ramanujan are invisible at finite (L, N), and the pole they hide can sit at ½".
- A mechanism that uses a zero-side datum (a verified zero-free box, a count) escapes (Res-P*) at once, and (Res-RH) only above the
  wall (KT46's uniformity).
- (Res-P*) is calibration bookkeeping, not an RH obstruction, because of (vii). The RH obstruction is (Res-RH) = B118.

### 4.5 Lean statement layer for Lemma FR (for the lead; nothing built; no lean, no lake)

```lean
import Mathlib

namespace DQ1.Z0

open ArithmeticFunction

/-- Lemma FR (ii), the convolution half: if b 1 = 1 and b vanishes on 1 < n < M, then (a * b) n = a n for n < M. -/
theorem conv_eq_below_support (a b : ArithmeticFunction ℝ) (M : ℕ) (hb1 : b 1 = 1)
    (hb : ∀ n, 1 < n → n < M → b n = 0) :
    ∀ n, n < M → (a * b) n = a n := by
  sorry -- (a * b) n = ∑ d ∈ n.divisors, a (n / d) * b d; every divisor d ≠ 1 of n satisfies 1 < d ≤ n < M, so b d = 0;
        -- the d = 1 term is a n * b 1 = a n. (n = 0 is trivial: both sides are 0.)

/-- Lemma FR (ii), the polynomial half: (1 - a X^K)^2 + 2 a (1 - c) X^K = 1 - 2 a c X^K + a^2 X^(2K). -/
theorem wb_poly_identity (a c : ℝ) (K : ℕ) :
    (1 - Polynomial.C a * Polynomial.X ^ K) ^ 2 + Polynomial.C (2 * a * (1 - c)) * Polynomial.X ^ K
      = 1 - Polynomial.C (2 * a * c) * Polynomial.X ^ K + Polynomial.C (a ^ 2) * Polynomial.X ^ (2 * K) := by
  sorry -- ring (after C_mul / pow_mul normalisation)

/-- Lemma FR (ii), the factor identity over ℂ: (1 - a e^{iθ} X^K)(1 - a e^{-iθ} X^K) = 1 - 2 a cos θ X^K + a² X^{2K}. -/
theorem wb_factor_identity (a θ : ℝ) (K : ℕ) :
    (1 - Polynomial.C ((a : ℂ) * Complex.exp (Complex.I * θ)) * Polynomial.X ^ K)
      * (1 - Polynomial.C ((a : ℂ) * Complex.exp (-(Complex.I * θ))) * Polynomial.X ^ K)
      = 1 - Polynomial.C (2 * (a : ℂ) * (Real.cos θ : ℂ)) * Polynomial.X ^ K
          + Polynomial.C ((a : ℂ) ^ 2) * Polynomial.X ^ (2 * K) := by
  sorry -- exp(iθ) + exp(−iθ) = 2 cos θ (Complex.two_cos / exp_conj) and exp(iθ)·exp(−iθ) = 1; then ring.

/-- Lemma FR (v2): the 2-power coefficient b(2^{jK}) = 2a(1-c)·j·a^{j-1} dominates 2(1-c)·j·(2^{jK})^{1/2} when a = 2^{K/2}:
    stated as the real identity a * a^(j-1) = a^j with a = 2^(K/2), i.e. 2 a (1-c) j a^(j-1) = 2 (1-c) j (2^(K/2))^j. -/
theorem wb_coeff_growth (K j : ℕ) (c : ℝ) (hj : 1 ≤ j) :
    2 * (2:ℝ) ^ ((K:ℝ)/2) * (1 - c) * j * ((2:ℝ) ^ ((K:ℝ)/2)) ^ (j - 1)
      = 2 * (1 - c) * j * ((2:ℝ) ^ ((K:ℝ)/2)) ^ j := by
  sorry -- pow_succ with j = (j-1)+1.

/-- Lemma FR (vi): the lowest R_K zero height is below π/(2L) whenever K log 2 > 2L and |θ| ≤ π. -/
theorem wb_zero_height_lt (K : ℕ) (L θ : ℝ) (hL : 0 < L) (hK : 2 * L < K * Real.log 2) (hθ : |θ| ≤ Real.pi) :
    |θ| / (K * Real.log 2) < Real.pi / (2 * L) := by
  sorry -- |θ|/(K log 2) ≤ π/(K log 2) < π/(2L) since 0 < 2L < K log 2.

end DQ1.Z0
```

Faithfulness (WAVE4 §2 R-vac, R-prec): no `∫`, no junk values (`wb_zero_height_lt` needs hL for the division; hK gives
K·log 2 > 0). `conv_eq_below_support` is the content-bearing one; the two identities are `ring`-sized; `wb_coeff_growth` is an
exponent identity. The analytic content of Lemma FR (W-B(a)–(e), the explicit formula for F_K, Li–Radziwiłł) is not formalised;
it enters as RECORD.

---

## 5. CORE-line drafts, v3 (for bb; CORE.md NOT edited; each line ≤ one paragraph; Y0's O-numbers kept)

Conventions: PROVED parts are named; the rest is "located". REVIEW_Y4's corrections are marked [Y4-c1]…[Y4-c5]: c1 = NG (d)
conditional; c2 = Pólya homotopy under (c) only; c3 = DH calibrator κ(1.75) ≥ 2 CERTIFIED; c4 = windowed HI gives κ ≤ 2; c5 =
the NG (d)/B92 link is a category slip (the zero margin in L is CCM's μ_λ ↓ 0, Cor 3.8).

### 5.1 O-I. Location-free versus sign (KT76's family statement)

> **(LF)** For a Hilbert–Pólya datum (a Hermitian form B, a B-symmetric A, eigenvectors v_ρ with eigenvalue (ρ − ½)/i), LF ∧ ND ∧ P
> ⇒ RH (Theorem NG (a), PROVED). On its eigen-span every LF + ND + P₊ construction has Weil's inertia: ν₋ = #distinct off-line zeros
> (NG (b); Lemma K, PROVED for N_off < ∞, the accumulation case SKETCH). If LF, ND, P are proved on domains 𝔇_LF, 𝔇_ND, 𝔇_P, the
> triple intersection is fake-free (NG (c), PROVED); a DH-uniform inclusion cannot beat Re s > 1 + η_DH (Corollary C). **If** a
> construction's form is operator-norm continuous along backward heat or Blaschke moves, it cannot be coercive at ζ (NG (d),
> conditional [Y4-c1]); Weil's own form on L²(−a, a) fails that continuity along Blaschke moves, so no construction on record is
> shown to meet it, and "positivity must be exact" does NOT follow [Y4-c1]. The Pólya homotopy supplies RH-false domain fakes
> (Corollary H, CH-free) under (c), not (d) [Y4-c2]. Every object on record built from all zeros without knowing where they are
> (E(·, ρ), Connes's cut-off trace, the Weil functional, Krein/Pontryagin realisations, S1's excursion ledger, P2's Theorem M, the
> Knopp family) has no proved sign without RH; every object with a proved sign sees only on-line zeros (Lax–Phillips/BG, δ-Sobolev,
> BG coverage), only Re w ≥ 1 (Lemma E; Sarnak's edge), or takes zero locations as input (X1's banking windows to 1.15; now
> zero-free to 1.75 by Y1, DH's rung, still a window). The sign in the window case is the integer κ(L) ≤ 2N_{γ>0} + N_real, κ ≡ 0 ⇔ RH, and
> the independent bound HI reads: RH ⇒ ν₋(W_∞ − Σ_p W_p) = 1; ν₋ ≤ 1 ⇒ N_off ∈ {0, ∞}; ν₋ ≥ 1 unconditionally; the converse needs
> Lemma K's infinite case (SKETCH), so "RH ⇔ ν₋ = 1" is NOT established (F1). Windowed: an X1/Y1 certificate at L gives Q_L > 0,
> i.e. κ(L) = 0, and hence ν₋(R_L) ≤ 1; windowed HI alone gives only κ(L) ≤ 2 [Y4-c4; bb Z-1]. Either is calibration evidence only
> (interlacing propagates lower bounds, F3); windowed parity is OPEN
> (REVIEW_Y4 §4). Calibrators: DH κ(1.75) ≥ 2 CERTIFIED [Y4-c3]; Blaschke F_{1,0.3} index 2/3 COMPUTED (Arb pending); homotopy
> members certified for DH and EP5, existence-only for ζ.

Reached by: S4 §12.1 (:1030–1058); S3:980; S2:1134; S1:1389, :1410; P2:30, :953; X1:528; R4 L0; Y4 §2 (:118–:266); REVIEW_Y4;
KT76_KT-LF.md. Status: the theorem parts are PROVED (bb); the family statement is located; the escape is per-object P on a P* class
(KT76), or (Sign source over Z) for HI.

### 5.2 O-II. The isolation / cluster / visibility clause

> **(Iso)** Every prime-side local converse on record has the form "positivity at resolution ℓ near height γ₀ ⇒ no zero near γ₀ with
> β₀ − ½ ≥ η", with a hypothesis on the other zeros within R ≫ 1/ℓ (Theorem I at 10¹³: η* = 0.4347 under isolation, MTY's 0.493990
> without). **The clause is now a theorem for lattice adversaries** (NG1, PROVED): below the wall X < √(t/2π), band-limited
> positivity data, and equality data without far-field control (bb N-1 gives uniqueness with the far field held fixed, not
> stability, F2), cannot distinguish a lattice of off-line pairs at any η < ½ from the
> on-line lattice; at X = 10⁷, 10¹³, certified witnesses pass P2's four slices at η = 0.4939 and the all-g form at η = 0.234 (NG2);
> the all-g interval (0.234, 0.494) is open; above X ≈ t/2π the all-g form sees every off-line pair of a periodic configuration
> (Theorem S). In index form: κ_L(lattice adversary) = 0 whenever 2L < ½ log(t/2π), so a window of half-support L is blind above
> T_wall(L) = 2πe^{4L} (T2, PROVED); the single-pair visibility law is open (B131). The clause is the price of a prime-side input:
> zero-side certificates (the argument principle; Turing) have none, and at 10¹³ Turing is ≈ 350× cheaper than boxes (B122). On
> [10¹³, 10¹³ + 1000] the clause is dissolved by ground truth (FLINT trust class, local only, A131).

Reached by: P2:953, :1050, :1111; S1:1005; X2:1299; X1:525–526; S4:1075; REVIEW_S1:168; P5:44; P2:926–927; Y2 §3; REVIEW_Y2; Y4 B4.
Status: NG1, Lemma P, Theorem S (periodic) and Lemma R PROVED (bb); NG2 CERTIFIED; the family statement located; the open parts
are B120, B121, B123, B131.

### 5.3 O-III. Faithful versus easy

> **(FE)** As Y0 (PROVED inside linear LP-preservers by S1's growth dichotomy; located elsewhere), plus Y4 E2: every nested chain
> (de Branges, windows) has non-decreasing index (Chain lemma, PROVED), which is the wrong direction for a proof; universal
> index-decreasing flows move away from ζ and none arrives at ζ (S1 P1/P2); the Knopp flow does not decrease the index (S2 §12.1).
> Located: a non-universal flow that decreases the index, ends at ζ, and uses P* for the decrease.

Reached by: as Y0, plus Y4 §5 E2 (:380–397) and §7 row 5. Status unchanged.

### 5.4 O-IV. Escapes from (a) are thin

> **(Thin)** As Y0, plus Y1 A9: the operator wall λ_max(P_{L′}) is twist-invariant (PROVED), so a window's REACH T_op(L) is a torus
> constant and only its SIGN is twist-sensitive (θ* ≈ 250λ_min). Quantified: no 2-twist-invariant premise implies window positivity in
> ζ's frame past L = 0.3634; no frequency-local improvement of the operator wall exists (≤ 1%).

Reached by: as Y0, plus Y1 §5.1 (:273). Status: the quantified sentences PROVED + CERTIFIED; family located.

### 5.5 O-V. Scalar ζ — unchanged from Y0 (Lemma W PROVED; family located).

### 5.6 O-VI. The Euler edge

> **(Edge)** As Y0, plus Corollary C (Y4, PROVED from Saias–Weingartner Thm 4, bb CITED-READ): any vertically translation-invariant
> spectral inclusion proved together with LF on a domain containing DH contains the whole strip ½ < Re ρ < 1 + η_DH, so a
> DH-uniform location-free positivity cannot even reproduce the Euler product's region Re s > 1.

Reached by: as Y0, plus Y4 §2.3 (:162–167). Status: KT75 numbered; Corollary C PROVED.

### 5.7 O-VII. Finite resolution (two clauses; Lemma FR)

> **(Res-P*) PROVED (Lemma FR).** For every finite prime-side datum (window L, coefficients n ≤ N, a Ramanujan bound on n ≤ N) there
> is an object outside P* (the W-B graft F_K, K log 2 > 2L, 2^K > N) with Λ ≥ 0, ζ's FE and conductor, an Euler product over the
> actual primes with multiplicative (optionally non-negative integer) coefficients, no off-line zeros beyond ζ's, ζ's Weil form on
> C_c^∞(−L, L) and ζ's coefficients on n ≤ N. It leaves P* only through global axioms (infinitely many poles, one of them a double
> pole at s = ½; Ramanujan), and every zero- or pole-side datum containing a neighbourhood of ½ separates it (π/(2L) is the height
> of the lowest extra zeros: sufficient, not sharp). Quantifier order ∀D ∃F. A prime-side finite-resolution mechanism therefore
> cannot prove "finitely many poles", "Ramanujan" or "holomorphic at ½".
> **(Res-RH) PROVED (NG1).** Below the wall 2L < ½ log(t/2π), band-limited positivity data and far-field-free equality data do not
> distinguish an off-line lattice at any η < ½ from the on-line lattice (with the far field fixed, equality data are unique but
> not stable: F2). **(Mixed)** No object on record matches prime-side data at
> L together with a datum that registers the pole at ½, e.g. a winding count on a box around ½ (any size), or a zeros-only list to
> T ≥ π/(2L), while lying outside P* (B135; bb Z-4b). The uniform version of any finite-resolution statement
> is RH (KT46). The φ_θ winding moves by ≤ 1 unit (M4). (Z-4: the mixed clause's threshold is "a neighbourhood of ½", not π/(2L).)

Reached by: X4 W-B (:485–515); X1 AC7; X2:79; X3:90; S4:1074; P1 O19; S3:982; Y2 NG1; Z0 §4. Status: both clauses PROVED; the
mixed clause located.

### 5.8 O-VIII. Rigidity collapse (empty calibration)

> **(Empty)** As Y0 (P* in degree 1 = {ζ}, KP; Theorem C; CI + H-M), plus: the hypothesis "finitely many poles" is exactly the
> converse-theorem hypothesis of the literature (Hamburger; Raghunathan [Rag10] for polar level-1 Maass L-functions; Booker–
> Krishnamurthy; Neururer–Oliver 1809.06586, where the trivial twist may have at most finitely many poles and non-trivial twists
> arbitrary poles, CITED-READ §6). Lemma FR shows that dropping it admits the W-B family, which shares ζ's finite prime-side data.
> So the collapse is not an accident of our axiom list: it is the converse theorem.

Reached by: as Y0, plus Z0 §4, §6. Status: instances PROVED; family located.

### 5.9 O-IX. Precision = phase = reach (now zero-free)

> **(Exchange)** At window L the margin λ*(L), the phase tolerance θ*(L) ≈ 250λ*(L) and the reach T_op(L′) = Ω⁻¹(λ_max(P_{L′})),
> L′ = L + ε/2 (the ε → 0 limit is Ω⁻¹(λ_max(P_L))), are one exchange. **The exchange is zero-free** (Y1): the zeros never bought
> reach, the operator bound did; the zero-free rung costs the same as the banking rung (105 vs 324 CPU-s at 1.15) and is certified
> to 1.495 (2.9648e−96, bb REPRODUCED) and to 1.75 (1.8266e−167, bb CONFIRMED): KWin2's DH-discriminating rung, reached zero-free,
> with DH refused at the head by the identical pipeline. Measured: CPU ≈ 5.0(N/232)^2.24 s, N_cut ≈ eLT♯/2 (11 810 at 1.75 with the
> Kaiser–Bessel kernel), the margin slope rises 62 → 193 per unit L on [0.8, 1.495]; the 1.75 rung cost ≈ 7.5 CPU-h (≈ 200 as first
> built); each further rung is doubly exponential (N ∝ e^{λ_max(P_{L′})}, digits ∝ e^{2L}), so L ≈ 1.86 is an order of magnitude more
> (COMPUTED extrapolation). The cost is set by the split wall D(δ) and the Bessel precision, not by a verification height. There is no inductive step; the zero margin in L is CCM's
> μ_λ ↓ 0 under RH (Cor 3.8) [Y4-c5], not NG (d).

Reached by: X1 (:471, :516, :730–742); X2 (:57–61); Y1 §0, §4, §5; CORE (Precision), (Reach). Status: data certified; the law is a
fit (Z4); the no-induction part stands.

### 5.10 O-X. Average blindness — unchanged from Y0.

### 5.11 O-XI. The coefficient door at σ = 9/13 — Y0 05088ff2's text with REVIEW_Y0_DELTA's qualifier already applied ("Atkinson-dual methods of the duality–Poisson–stationary-phase–Hölder–energy type using only \|a_n\| ≤ 1 are closed below σ = 3/4 (TC1/TC2; P4:955–957; P4's trace pipeline is NOT closed)"). No change.

### 5.12 Deltas to CORE's standing lines (proposed wording; the lead decides, bb reviews)

- **(Reach)** append: "; moreover γ ∉ [10¹³, 10¹³ + 1000] (DQ-1 Y2 §11, FLINT trust class, LOCAL ONLY, bb REVIEW_Y2_FLINT
  8324f543: all 4471 zeros there on the line and simple)". The excised window is tiny and classical in kind; it is recorded because
  the line lists every excluded region, and labelled per Amendment 1 F4.
- **(Precision)** append: "; window-by-window Weil positivity is now certified ZERO-FREE (prime side + operator bound, no zero input)
  for every complex test function to L = 1.75 (DQ-1 Y1, Arb, bb REVIEW_Y1 PASS and REVIEW_Y1_L175 CONFIRMED), KWin2's
  DH-discriminating rung, which removes the banking caveat of CX-1/X1 below 1.75 and changes nothing about the inductive step".
- **(Sign source over Z)** append: "; the exact over-ℚ statement a Hodge index would have to supply is Theorem HI (DQ-1 Y4):
  ν₋(W_∞ − Σ_p W_p) ≤ 1 on C_c^∞, which gives N_off ∈ {0, ∞} (RH itself needs Lemma K's SKETCH infinite case; RH ⇒ ν₋ = 1 is
  PROVED); the pole plane supplies the one negative square unconditionally GLOBALLY, i.e. as the support → ∞ (amplification at
  ±i/2); at fixed window L, ν₋(R_L) ≥ 1 is COMPUTED only (T1; bb Z-7)".

---

## 6. New avenue (WAVE5 §1): converse theorems with poles, read at source

**Source.** Neururer–Oliver, "Weil's converse theorem for Maass forms and cancellation of zeros", arXiv 1809.06586v4 (alphaXiv text,
this session). CITED-READ: abstract (ll. 1–10): "the twists are allowed to be meromorphic … the quotient of the symmetric square
L-function of a Maass newform and the Riemann zeta function has infinitely many poles"; intro ll. 100–135: Booker's results (quotients
Λ(s, π₂)/Λ(s, π₁) have infinitely many poles), Raghunathan's Λ(Sym² g, s)/Λ(χ, s) [Rag99], and "the proof works by showing that were
the quotient to have finitely many poles, then it would be the L-function of a Maass form"; ll. 160–175: "Similarly to the work of
Booker–Krishnamurthy [BK11, BK13], we must allow the non-trivial character twists to have arbitrary poles and assume that the
trivial twist has at most finitely many poles. We must also avoid Euler products"; and "Raghunathan proved a version of the
Hecke–Maass converse theorem for level 1 Maass forms allowing for polar L-functions in [Rag10]"; Theorem 1.1 at l. 247 (hypotheses
not transcribed here); ll. 7975–7985 (the finitely-many-poles reduction).

**Why it is the right new object for Z0.** It is the literature form of the one axiom Lemma FR isolates: converse theorems take
"at most finitely many poles" as a hypothesis and return membership in a modular class; dropping it admits exactly the W-B family
(infinitely many poles, ζ's FE, ζ's twists trivially since conductor 1). The team's Theorem C (X2, via Raghunathan Thm 5.1) is the
degree-1 instance. So O-VIII's "the hypotheses that exclude every fake pin the class" has a name: it is the converse theorem,
and the finite-pole clause is where the W-B grafts enter.

**What it does NOT give.** Nothing RH-facing. "Cancellation of zeros" in the title concerns the symmetric difference of zero sets
of two L-functions (ll. 11–20), a different question from ours. FROM MEMORY and not used: whether a converse theorem with an
INFINITE but structured pole set (a lattice of poles on the line, as R_K has) exists. Named as a wave-6 desk item (§7, rank 2).

---

## 7. Ranked wave-6 top 6 (conditional on Z1–Z5, whose directories were empty at close)

Criteria as Y0 §6: payoff, plausibility, certifiability. None is an RH route.

| rank | target | payoff | plausibility | certifiable | first attempt | cost |
|---|---|---|---|---|---|---|
| **1** | **Certified inertia staircase + Lean replay** (Z1's line continued): ν₋(R_L) = 1 for ζ zero-free (T1) against κ_DH, κ_EP5, κ_H ≥ 2 on a (N, L) ladder; `psd_form` at n = 16/32 | medium–high: the strongest certification story; a zero-free, location-free, certified off-line count on fakes; calibrates KT76 | high | Arb → Lean | T1's Rayleigh quotients; Y4 §11.2(3)'s q × q compression; L = 2.0 for DH (30 digits suffice, Y4) | ≤ 2 CPU-h + lead's Lean time |
| **2** | **The mixed-datum calibration question** (B135, new): does any object outside P* (or RH-false) match prime-side data at L and any zero- or pole-side datum containing a neighbourhood of ½ (the W-B threshold is height 0, bb Z-4)? | medium: a proved emptiness would make X1's banking type a finite-resolution separation from every P*-outside object on record; a matcher would be a new calibrator | medium (degree-1 Raghunathan shapes are constrained; X2's E-nodes are the open set) | Arb winding on any candidate; Lean for the W-B height bound | desk: grafts at other primes/frequencies (pole lattices avoiding height < T are impossible for balanced single-prime grafts; prove or refute for multi-prime and unbalanced grafts); Y0 Q8's E-node search as the RH-false side | desk 2–4 h; ≤ 1 CPU-h |
| **3** | **The visibility-length law** (T2 + Y1 A119): certify DH onsets κ_DH(L) on L ∈ [1.6, 2.0] and on a DH zero at height ~10⁴ to test L_vis ≥ max(¼ log(γ/2π), c/η) | medium: turns B131 into a two-sided certified law and quantifies O-II | medium–high | Arb class Grams | DH zero search near height 10⁴ (winding), then V_N Grams at the predicted onset | ≤ 2 CPU-h |
| **4** | **Non-periodic local rigidity on the FLINT window** (Z2's line) | high if it works (a prime-side statement of a new kind); the only such on record | low–medium (B121 is the missing theorem; the cost floor X ≥ √(t/2π) is proved) | Arb on P2's batch | T11's null test first | desk; compute = P2's existing batch |
| **5** | **Unconditional 9/32 ladder** (Z3's line): multi-step contraction from q₀ = 1; FGMPS composition (A) as a free corollary | high for the published record; AC17 says it must be Siegel-compatible; inherits trust class T3 (F5) | medium | Arb (Y3's certifiers), T3 | stepped H-B with C_i(t) rising in t (Y3 §6 row 2); composition (A) for the 242 characters | ≤ 1 CPU-h + FGMPS Table 10 transcription |
| **6** | **Coupled multi-band certificate** (Y1 B3; Z4's line): block-tridiagonal LDLᵀ over overlapping bands using the positive local margins | medium: the DH rung is now certified (A116), so the payoff moves to the NEXT rung, L ≈ 1.86 (an order of magnitude by Y1's cost law); a coupled certificate is the one designed route that cuts the head size there | medium (Lemma B forbids the uncoupled version; the coupled one is undesigned) | Arb | design on the 1.15 band test (B3_L1.15_test), measure | ≤ 1 CPU-h pilot |

Lower: the all-g SDP dual (T3); Q8's E-node fakes; Y4 B3's CCM-on-DH test (Z5's); the Krein–Langer source read for Y4 §11's
FROM-MEMORY classes (B136).

---

## 8. Hand-off: obstruction | workaround | outcome | next

| # | obstruction | workaround | outcome | next |
|---|---|---|---|---|
| 1 | Y0's Q7 had the coefficient half as a plan and the H-M half FROM MEMORY | prove (ii)–(vi) by the power-series identity; check exactly in sympy | WORKS: Lemma FR PROVED + EXACT; H-M claim reduced to what is proved | bb; the lead builds §4.5 |
| 2 | O-VII was one clause; W-B is RH-equivalent to ζ, so it cannot carry the RH clause | split into (Res-P*) [W-B] and (Res-RH) [NG1] | WORKS (located structure) | bb |
| 3 | zero-side resolution assumed blind in Y0's draft ("or a height T") | compute F_K's pole/zero heights | REVERSED: any neighbourhood of ½ separates every admissible F_K (a box of radius < π/(2L) also catches the extra zeros) | the mixed-datum question (B135) |
| 4 | ledger lacked wave-4 items and bb's corrections | A115–A151, B113–B134 with REVIEW_Y4's five corrections applied | WORKS | Z1–Z5 items at wave-6 |
| 5 | CORE's (Reach), (Precision), (Sign source) lines predate wave 4 | three one-clause deltas | drafted (§5.12) | the lead decides; bb reviews |
| 6 | HI's windowed form was float only | subadditivity on Y1's certificates | ν₋(R_L) ≤ 1 zero-free CERTIFIED to 1.75 (PROVED here from A116) | Z1: "= 1" by one Arb quotient per L |
| 7 | no visibility-length law | read NG1 as a bound on L_vis | lattice-class lower bound PROVED; single-pair case open | rank 3 |
| 8 | new-avenue rule | alphaXiv read of 1809.06586 | converse theorems with poles = the finite-pole clause of O-VIII | desk item, rank 2 |

### 8a. NEW ASSETS and NEW BLOCKERS from this memo (for the ledger)

- **NEW ASSET (Lemma FR):** the finite prime-side resolution lemma, (i)–(vii), PROVED with EXACT checks; the two-clause O-VII.
  Z0/memo.md §4.2–4.3; z0_fr_check.py 401a45d3, .out c81ae6bd.
- **NEW ASSET (T1):** κ(L) = 0 and ν₋(R_L) ≤ 1 zero-free CERTIFIED for all L ≤ 1.75, by subadditivity on Y1's certificates. PROVED. §3 T1.
- **NEW ASSET (T2):** L_vis(γ) ≥ ¼ log(γ/2π) for the lattice-adversary class; T_wall(L) = 2πe^{4L} > T_op(L) at all tabulated L (an
  observation, bb Z-3). PROVED from NG1. §3 T2.
- **NEW ASSET (AC17, AC18):** the Siegel scale as one object across Y3 K3, HI (β) and AC12; the zoo splits by input side. Readings
  from PROVED pieces. §3 T5, T7.
- **NEW ASSET (CORE drafts v3):** §5, with REVIEW_Y4's corrections applied and three standing-line deltas.
- **NEW BLOCKER B135 (mixed datum):** no object outside P* on record matches a prime-side datum at L together with a datum that
  registers the pole at ½, e.g. a winding count on a box around ½ (any size), or a zeros-only list to T ≥ π/(2L) (W-B's double pole
  is seen by pole-registering data at height 0; a zeros-only list needs T ≥ π/(2L); bb Z-4, Z-4b); existence or emptiness is open. §4.3.
- **NEW BLOCKER B136 (Krein–Langer classes FROM MEMORY):** Y4 §11.2(1)'s identification of Π_{κ(L)} with Krein–Langer's G_κ for
  Suzuki's screw function is FROM MEMORY (Y4/memo.md:626–627); Kaltenbäck–Woracek / Krein–Langer not read at source by any wave.
- **B137 (Y1 memo drift): RESOLVED (bb Z-5).** Y1/out/memo_pre_L175_0438fab0.md is byte-identical to the reviewed 0438fab0, and
  Y1/delta_since_review.diff (bb76c191, verified by bb with cmp; md5 re-checked here) is the actual diff. Y1's reviewed numbers are
  citable; the L = 1.75 rung (Y1 §13) awaits REVIEW_Y1_L175 (Z-2, HELD).

### 8b. Soundness checklist (WAVE4 §2 + WAVE5 §2)

R-round/R-box/R-cover/R-ball/R-dir/R-tail/R-split: no Arb certificate is produced here; every number quoted is RECORD with its
file:line, and the EXACT checks are symbolic/rational (sympy), not floats. R-vac: the Lean statements of §4.5 have no unused
binders and no junk values (checked by hand); nothing emitted by Telperion. R-prec: no `∫`. R-asrun: z0_fr_check.py and its
output are archived with md5 (one re-run after the series-order fix; the first output, with a truncated a(4¹⁰), was overwritten, and
the fix is recorded in §10). R-label: EXACT is not CERTIFIED and not KERNEL; nothing in this memo is CERTIFIED by Z0.

---

## 9. Lean statement layer (summary)

§4.5 (Lemma FR: five statements, all TRUE as written, all finite). §3 T1 needs no new statement (ν₋ subadditivity is finite
linear algebra; Y0's `neg_index_le_of_rank_one_pairs` with k = 1 covers it once R_L is written as Q_L − Q_pole, and Y4's
`y4_index_le_hyperbolic` with m = 1 is the same). §3 T2 is a scalar inequality 2L < ½ log(t/2π) ⇔ t > 2πe^{4L}: content-free in Lean.

---

## 10. What is not new; not established; files

**Not new.** W-B(a)–(e) (X4). NG1, Theorem S, Lemma R (Y2). Theorem NG, Lemma K, HI (Y4). The subadditivity of ν₋ (linear algebra).
The power-series expansion of R_K (elementary; X4 wrote log R_K, not the series). Converse theorems with poles (literature).

**Not established.** The (Mixed) clause is located, not a theorem (B135). The single-pair visibility law (B131). ν₋(R_L) ≥ 1 at
fixed small L (COMPUTED by Y4). Whether S2's (M) excludes F_K (S2's wording does not say). Every T-entry's (E) is PROPOSED. The
wave-6 ranking does not see Z1–Z5's results. Y1's post-review memo state (B137).

**Files (all in dq1/Z0/).**
- memo.md (this file).
- z0_fr_check.py, md5 401a45d3 (as run; the first version used a 14-term series and gave a truncated a(4¹⁰) = 1285; the series
  order was raised to 24 and the script re-run; only the growth lines changed).
- z0_fr_check.out, md5 c81ae6bd (0.6 CPU-s, 1 core).

conjecture1_proved = False.

**Rev 2 (2026-11-01): WAVE5.md Amendment 1 (2ad590b4; bb REVIEW_WAVE5_BRIEF 2aa32112) applied.** F1: HI stated as RH ⇒ ν₋ = 1,
ν₋ ≤ 1 ⇒ N_off ∈ {0, ∞}, ν₋ ≥ 1 unconditional, converse SKETCH (A144, §5.1, §5.12). F2: bb N-1 = uniqueness, not stability
(B118, §5.2, §5.7). F3: interlacing propagates lower bounds only; T1 is calibration evidence (§0, T1, §5.1). F4: FLINT window =
FLINT trust class, local only (A131, §2, T4, T11, §5.2, §5.12); R-tail note for P2 comparisons (T11). F5: Y3-derived results in
trust class T3 (A134–A141, T5, §7 rank 5). F6 (Z5's) needs no change here. Pre-amendment memo md5 1e04d257 (not kept as a file;
the edits are the 20 listed sites).

**Rev 3 (2026-11-01): bb REVIEW_Z0 (888493ec) PASS; corrections Z-1, Z-3, Z-4, Z-5, Z-7 applied; Z-2 HELD pending REVIEW_Y1_L175;
Z-6 adopted (pre-copy memo_pre_rev3.md = 901b2519, kept for every revision from now on).** Z-1: an X1/Y1 certificate gives κ(L) = 0
and ν₋(R_L) ≤ 1; windowed HI alone gives κ ≤ 2 (§5.1, T1, §0). Z-3: T_wall(1.15) = 625.1; "T_op < T_wall" is an observation (T2, §0,
§8a). Z-4: the W-B family is separated by any neighbourhood of ½ (height 0); π/(2L) is sufficient, not sharp; B135 reposed with that
threshold (§0, §4.2(vi), §4.3, §5.7, §7 rank 2, §8, §8a). Z-5: B137 RESOLVED (Y1/out/memo_pre_L175_0438fab0.md; delta bb76c191,
md5 re-checked). Z-7: "one negative square unconditionally" holds globally; at fixed L it is COMPUTED (§5.12). No compute.

**Rev 4 (2026-11-01): Z-2 (bb CONFIRMS Y1 §13, REVIEW_Y1_L175 965a9b4c) and Z-4b applied; pre-copy memo_pre_rev4.md = 123eed1c.**
Z-2: A116 and T1 to L ≤ 1.75 (Q ≥ 1.8266e−167, ≈ 7.5 CPU-h, Kaiser–Bessel; DH refused at the head); B113 and B114 SUPERSEDED at
X ≤ 8367 (the Bessel tables are true enclosures, no validation range needed); B117 partly resolved; B94 and B93 rows in §2; A124;
Q5 row (8 data points); §5.1 and §5.9 O-IX (DH rung reached, next rung L ≈ 1.86 an order of magnitude, COMPUTED); §5.12 (Precision)
delta to 1.75; §7 rank 6's rationale (payoff moves to the next rung); §8 row 6 and §8a T1. The KB-vs-sinc^k gap at 1.495
(2.4599e−96 vs 2.9648e−96) is a design difference, not an error (bb). Z-4b: in §4.3 (Mixed), §5.7 and B135, "a fortiori zero side to
T > 0" replaced by "a winding count on a box around ½ (any size), or a zeros-only list to T ≥ π/(2L)": pole-registering data see
the double pole at height 0; a zeros-only list sees only the extra zeros at |θ + 2πk|/(K log 2). No compute.
