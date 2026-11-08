# Combination wave, Phase A: the blocker/asset matrix (agent X0, 2026-10-31)

Agent X0, for the lead. AI work, same-session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a
status, not a prediction. **Nothing here is progress on RH.** Every combined mechanism below is PROPOSED: a plan for Phase B, not a
result. Brief: dq1/COMBINATION_WAVE.md (ae17623e), Phase A, followed item by item.

**Labels.** CITED-READ = read at source this session with the alphaXiv tools, page given. RECORD = quoted verbatim from a team file,
with file:line (a record, not a source; anything load-bearing is re-derived or flagged). PROVED = an elementary argument written
here. COMPUTED = mpmath float, not certified. FROM MEMORY = never load-bearing. PROPOSED = a combination to be attempted.

**Anchor convention.** `gate:NN` lines below are against the md5s in §0. All 26 pre-10-19 gate files hash identically to
ATLAS.md v2's input table (re-hashed this session), so ATLAS v2's verbatim quotes and anchors are valid against the current files.

---

## 0. Inputs (all read to EOF unless marked; md5 first 8 hex)

| file | md5 | note |
|---|---|---|
| dq1/COMBINATION_WAVE.md | ae17623e | the brief |
| synthesis/ATLAS.md v2 | ef00b652 | base (27 gates to 10-19) |
| synthesis/SYNTHESIS.md v5 | 77d68409 | §4 twenty-mechanism table; §5 KT73 = KT-SYN |
| CORE.md v2026-10-19.14 | 9b58f3f3 | core :8–36, closure rule :38–44, obstructions :46–73 |
| KT_INDEX.md v.9 | 1e2aa4d2 | KT1–KT74 (KT74 = Kronecker–Hurwitz, row :201) |
| 26 gate files (gates/, hodge1, scale1, ly1, twoleg 0/1, bridge, next, search2, wall1–9, ww1, ff1, qc1, cx1, kf1, lv1, mq1, ce1) | = ATLAS v2 table | read through ATLAS v2 Part 1 plus direct reads of ly1 (all), hodge1 :1–60, ff1 :76–130, cx1 :100–154, ww1 :66–100, wall6 :30–58, wall7 :53–110 |
| gates/kwin2_one_prime_decision.md | 5b18f659 | :26–28, :62–71 |
| par1/gates/gate0.md (DRAFT rev 6, HELD OPEN) | d483fa4a | all 146 lines |
| par1/gates/REVIEW_GATE0.md | 6a97a898 | grepped (Siegel row, H2/H3) |
| par1/C/addendum_siegel.md rev 3 | fc58dcb8 | :160–264 |
| memory project_g_programme_closed.md | — | orientation only; superseded by the file it names |
| q78/G/G_CLOSE.md | cd166668 | all 57 lines |
| q78/G/memos/G3_HYBRID.md | 499c9409 | grepped :20–170, :314–318 |
| wall6/Q1/dictionary.md | 0c588e32 | Lemma G1 :513–547 |
| dq1/PLAN.md | a6cb431c | all |
| dq1/REVIEW_PLAN_DQ1.md | 1edd7c26 | all |
| dq1/SYNTHESIS.md v2.1 | c0c3ad09 | re-read at its current version (was 43a4cc19 at my first read) |
| dq1/RESEARCH_DIVE.md, RESEARCH_DIVE_2.md, REPAIR_WAVE.md, DIVE_LOG.md | 9febf88e, 5e06c5ba, 80372801, 5fbcf0f4 | all |
| dq1/R1–R4/memo.md | 9b8b7c3d, 7db5a160, 8953356b, ee94b4ab | all |

**Live inputs (repair wave P1–P5, dive 2 S1–S4), as present at my last check (2026-10-31, end of drafting).**

| memo | present? | md5 / lines | read |
|---|---|---|---|
| P1 (WALL-6) | yes | 9aae4a49 / 693 | §0 summary :39–83, Lemma G3 :192–215, §3.2 :357–388, §7 :609–634 |
| P2, P3 | **absent** | — | — |
| P4 (MQ-1) | yes (landed while drafting) | ba3ae222 / 674 | §0 summary :57–110, §2.2 :248–270, §10 :569–599 |
| P5 (DQ-1 plan + dive 1 + E3) | yes (landed while drafting) | 7b31865b / 571 | §0 table :35–52, §B :205–230, §5 :469–490 |
| S1 (Hurwitz/LP transfer) | yes (with repairs addendum) | a58fe3a2 / 667 | outline; addendum R2 :504–633 |
| S2 (additive ℕ, modularity) | yes (v1; DIVE_LOG says sent back for repairs) | 037f8456 / 421 | all |
| S3 (model sets) | yes | 6549beaf / 332 | verdict :13–47, top candidate :282–300 |
| S4 (modular surface) | yes, rev 2 | 8a910017 / 544 (rev 1 4437e267 read in full first) | rev 1 all; rev 2 :270–544 |

---

## 1. BLOCKERS (verbatim, with file:line, SYN-1 face, and the DQ-1 three-way letter where it applies)

Faces (SYNTHESIS v5 §4): **P** precision, **S** sign source, **Ph** phase, **D** direction, plus **R** reach (CE-1) and **2s** "two
scales" (CORE :54). DQ-1 letters (dq1/SYNTHESIS.md :27–29): (a) torus-wide, twist-invariant; (b) archimedean only, DH-shared;
(c) the t = 0 value, i.e. RH.

| id | round | blocker (verbatim) | file:line | face | letter |
|---|---|---|---|---|---|
| B01 | Phase 0 A | "The binding hypothesis is (ii), the canopy: the phase-free triangle bound, which is P15 section 10's 1/log X barrier." | gates/gate0.md:34 | Ph | — |
| B02 | Phase 0 B | "(B) a barrier: strip information adds nothing to Weil positivity without on-line lower bounds" | gates/gate0.md:76 | D | — |
| B03 | KWin2 | "The ladder shows that positivity rungs below L of about 1.86 cannot separate zeta from Davenport-Heilbronn." | gates/kwin2_one_prime_decision.md:26–28 | P (calibration) | (b) |
| B04 | KWin2 | "**The binding cost is the minorant, not the head.**" | kwin2:62 | P | — |
| B05 | HODGE-1 | "**(S) has no structural route.**" … "It is a pole problem, open conceptually even without a prime." | hodge1:22, :24 | P | — |
| B06 | HODGE-1 | "Entirely in (S): the even-sector pole scalar. The margin is set by the low zeros gamma_2 to gamma_5 plus the tail, not by gamma_1" | hodge1:57–58 | P | — |
| B07 | SCALE-1 | "Route J needs three things at once, and every existing object supplies at most two: (1) … (2) … (3) a non-toric H¹." | scale1:26–29 | S | — |
| B08 | LY-1 | "Any positivity continuous on the prime torus is translation-blind (twist-invariant), hence cannot be ζ-specific." | ly1:41–43 | Ph, S | (a) |
| B09 | LY-1 | "the positivity must be non-translation-invariant on the Bohr torus, i.e. it must see the position of the Kronecker line relative to the archimedean coordinate" | ly1:49–50 | Ph | (a) |
| B10 | LY-1 / gate 9 | "**Missing object:** a two-leg object over Q, the analogue of C×C with partial Frobenii, whose sign constrains the phases." | ly1:62–63 | S, Ph | — |
| B11 | TWOLEG 0 | "It is 1-dimensional: there are no fibres, no Δ², and no ample class." | twoleg/gates/gate0.md:46 | S | — |
| B12 | TWOLEG 1 | "an arithmetic analogue of the absolute point Spec k over which Spec Z × Spec Z is a genuine product, carrying fibres and Δ². Borger states that no such analogue is known." | twoleg/gates/gate1.md:35–36 | S | — |
| B13 | BRIDGE | "EP5 shows that a sign source must use something EP5 lacks: essentially ONE Euler product, built into the geometry" | bridge:30–31 | S | — |
| B14 | SEARCH-2 | "**The missing ingredient** is a mechanism that carries Euler-product specificity ACROSS the pole at s = 1 into the strip." | search2:32–33 | S | (b)/(c) |
| B15 | next | "**Missing:** a base with π_0 strictly below Z, so that Z ⊗ Z has off-diagonal rational rank, with a non-Tate H¹ and the archimedean periods inside it." | next:35–36 | S | — |
| B16 | WALL-1 | "Amplification also holds for the fakes (strong universality), so it is the part that cannot tell ζ from the fakes." | wall1:25 | D | — |
| B17 | WALL-2 | "On the frontal side the empty step is a LOWER bound, and every tool examined in WALL-1/2 gives only UPPER bounds." | wall2:12–13 | D | — |
| B18 | WALL-4 | "a propagation statement, "one off-line zero forces ≥ T^κ zeros in its own strip", using something ζ has that Z_Γ and BZ both lack." | wall4:49–50 | D | — |
| B19 | WALL-5 | "So finitely many zeros are unconstrained unless the multiplicities are integers." | wall5:29 | D | — |
| B20 | WALL-6 | "The quasicrystal picture is a faithful dictionary of the wall, not a lever." | wall6:84 | all | (a) |
| B21 | WALL-7 I | "**The integers alone are capped, and the cap is the zeros**" | wall7:53 | P, D | — |
| B22 | WALL-7 W / CORE | "ζ alone has one scale and no second conductor, so there is no self-referential version" ; "**Two scales**: Conrey–Iwaniec needs a second conductor; ζ alone has one scale" | wall7:83–84 ; CORE:54 | 2s, D | — |
| B23 | CORE (from WALL-7 W) | "every UNCONDITIONAL near-coincidence statement about on-line zeros gives Λ ≥, never Λ ≤" | CORE:32–33 | D | (c) |
| B24 | WALL-8 A | "stability of the FE-data class under the SUM T_p, for one prime outside the support, is what must be proved" | wall8:132–135 | S | — |
| B25 | WALL-9 F | "A ζ-only input would have to deliver (W₀) from the Dirichlet-polynomial side with a collective return of the phases via Poisson on ℤ" (HEURISTIC in source) | wall9:121–123 | Ph, D | — |
| B26 | WW-1 | "An inequality on Λ over [1, e^{2L+2δ}], from multiplicativity and integrality alone, controlling the boundary coupling ∫(g_in ⋆ w̃) dE to relative precision of the size of ζ's margin, with a margin defined without the zeros" | ww1:126–129 | P | — |
| B27 | WW-1 | "its new block is two prime-free windows coupled by the fluctuation dE, E(u) = 4 sinh(u/2) − Ψ(u)" (Lemma 3, not verified, ww1:119) | ww1:87–88 | P | — |
| B28 | FF-1 | "**The positivity step transfers to Z; it does not point the right way**" | ff1:84 | S, D | — |
| B29 | FF-1 | "(i) a Riemann–Roch at a scale where it bounds ψ, with degree separate from scale, (ii) a Frobenius whose RELATIVE fixed set carries a ψ-type count, and (iii) a non-circular genus unbounded and e^{o(log x)} along the scales" | ff1:91–93 | S | — |
| B30 | QC-1 | "**The Lee–Yang regime and the regime that resembles ζ are disjoint**" | qc1:86 | S | (a) |
| B31 | CX-1 | "The barrier method refutes only arguments whose premises a certified fake satisfies." ; "Nine nodes are UNDETERMINED: {E}, {S}, {R}, {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R}" | cx1:15–16 ; cx1:116–117 | P | — |
| B32 | KF-1 | "An a-priori bound on the canonical-system (de Branges) coefficient that prevents blow-up and is provable from arithmetic data at moderate precision." | kf1:128–129 | P | — |
| B33 | LV-1 | "a zero-density bound, however sharp, never gives N(σ, T) = 0 (CORE's (W))" | lv1:3–4 | D | — |
| B34 | MQ-1 | "every D-AGNOSTIC bound of the \|R\|-functional … stays at or above MVT" ; "**Not addressed by M2's obstruction (its recorded scope):** methods that keep the phases of R that GM discard at Prop. 7.1 … methods that use D itself to bound the \|R\|-functional" | mq1:58–63 ; mq1:64–66 | Ph | — |
| B35 | CE-1 (Reach) | "any off-line zero ρ = β + iγ (γ > 0) lies in region B … the de Bruijn–Newman constant gives no bound on β" | CORE:71–73 | R | (c) |
| B36 | PAR-1 | "precision needs the prime coefficients exactly, while phase's sufficient condition needs none." | par1/gates/gate0.md:132–133 | P vs Ph | — |
| B37 | PAR-1 | "while the ABSOLUTE route ζ needs is missing (on ζ the method gives only a Chebyshev-direction bound, PROPOSED)" | par1:114 | S | — |
| B38 | PAR-1 | "**A sufficient input to move 39/17 is a large-values estimate, beating the mean value theorem at (9/13, 17/13), for powers of ζ's own partial sums.**" | par1:86–87 | Ph | — |
| B39 | G programme | "The only survivor, twinheterodox's inert-mass upper bound, reaches 1 - beta >= about 0.0165, 7.6-26x short of the windows" ; "the missing mu in the quadratic signal identity (G1)" | G_CLOSE:29 ; :38 | D, 2s | — |
| B40 | DQ-1 | "(a) a torus-wide property, which is twist-invariant (Kronecker–Hurwitz); (b) the archimedean factor alone, which is shared with DH; (c) the value at t = 0 itself, which is RH." | dq1/SYNTHESIS.md:27–29 | all | (a)(b)(c) |
| B41 | DQ-1 / R4 | "The Λ_χ paper's machinery is a post-processor (R4 Lemma L0: strip contraction gives Λ ≤ 0 only from D = 0)." | dq1/SYNTHESIS.md:31 | S | (c) |
| B42 | R1 | "It escapes Kronecker–Hurwitz only through *finiteness*: a Kronecker segment of length about √T inside a torus of dimension π(√(T/2π))." | R1/memo.md:15–17 | Ph | (a) |
| B43 | R2 | "**The heat flow.** It leaves the class at every t > 0 (C1). Crystalline structure exists only at t = 0" | R2/memo.md:28–30 | — | (c) |
| B44 | R3 | "any quantity along the flow is ζ-specific only through its value at t = 0." | R3/memo.md:10–11 | — | (c) |
| B45 | R4 | "Suzuki's proof uses only that the arithmetic part of Q_W^a is a finite sum (p.6). … the construction, and its unconditional real-rootedness, go through for DH verbatim." | R4/memo.md:321–323 | P | (b) |
| B46 | S2 | "So ζ alone gets no second scale from modularity." | S2/memo.md:174 | 2s | — |
| B47 | S4 | "the unitary axis Re s = 1/2 of the Laplacian corresponds to the line Re w = 1 of the L-functions in the scattering matrix" ; "it is the second scale of the family {χ_d}, not of ζ." | S4/memo.md:5–6 ; :213 | S, 2s | (b) |
| B48 | S4 rev 2 | "**New obstruction O2‴ (factorisation tautology, PROVED).** The whole d-family carries ζ(s) as a common **scalar** factor." | S4/memo.md:421 | 2s | (c) |
| B49 | S1 addendum | "**A regularising flow does not bound β (KT72); a faithful one is as hard to bound as the strip.**" | S1/memo.md:571 | R, D | (c) |
| B50 | P1 | "Every zero-free source of such a lower bound is capped below the needed precision. **FAILS at level 2.**" | P1/memo.md:60 | P, D | — |

---

## 2. ASSETS (verbatim, status, file:line)

Status: PROVED / CERTIFIED / KERNEL (Lean, kernel-checked) / CITED-READ (in the source round) / COMPUTED / CONJECTURED, as the
source labels it.

| id | round | asset (verbatim) | status | file:line |
|---|---|---|---|---|
| A01 | Phase 0 / pub_lambda_chi | "Lambda <= 9/32 (PR #662, independently audited) stands as the team's formal output." | KERNEL (QRH input external, replayed) | gates/gate0.md:78; SYNTHESIS v5:39–43 |
| A02 | KWin2/HODGE-1 | "`Hodge1.weil_positivity_poleFree2_window5493`: positivity on PoleFree2 for every L <= 5493/10000." ; window45 "L <= 9/20" | KERNEL (#710) | hodge1:141 ; hodge1:97–98 |
| A03 | HODGE-1 | "The strip bound \|Q2(g)\| <= \|\|g 1_strips\|\|^2 (PROVED, also for complex g, L < log 2; C confirmed it)" ; "Every fake input … breaks (S) only." | PROVED | hodge1:16 ; :25–26 |
| A04 | WW-1 | "The prime part's operator norm is exactly √2·log 2/2 on the one-prime window (PROVED)." | PROVED | ww1:78–79 |
| A05 | WW-1 | "λ_min(L) ≤ W(h_L)/‖Φ_L‖² unconditionally (PROVED modulo admissibility of Φ and h_L), at most 16π⁴e^{9L}e^{−2πe^{2L}}" | PROVED-sketch | ww1:82–83 |
| A06 | WW-1 W1 | "Where each fake breaks (W1; 27 CERTIFIED negative Rayleigh quotients, upper bounds on the crossing). TW 0.358, EPQ2 0.4139, G's … Gdiv … 0.5531, H … 1.1295 …, EP5 1.4939, Davenport–Heilbronn 1.75" | CERTIFIED (W1; 26 of 27 not re-run) | ww1:71–74 |
| A07 | WW-1 | "a "positive" value is trustworthy against a zero at height γ only if the basis size N ≳ γL." | COMPUTED | ww1:76 |
| A08 | CX-1 | "**Theorem T1** … in ζ's frame it collapses onto log 2: log 2 + [−1.19e−4, +6.5e−6] at 2L = 1.07" | CERTIFIED (both ends, bb) | cx1:95–97 |
| A09 | CX-1 | "(∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, with equality iff RH: no finite perturbation of ζ's prime weights is positive on every window." | PROVED-sketch (mod W3.2 admissibility; not ζ-specific) | cx1:126–128 |
| A10 | KF-1 | "PROVED: v_edge² ≤ λ_min/ε (F1); dε_n/dt = −ã^T Σ ã with ‖ã‖² ≤ ε/λ_min" ; "POS(L) ⇔ the chain exists to type L (Suzuki 2206.03682 Thm 1.3 …)" | PROVED ; CITED-READ | kf1:89–90 ; kf1:80–81 |
| A11 | FF-1 | "Over Z a one-sided bound already reaches zeros for ζ by Landau's theorem" | RECORD (bb's N4) | ff1:96–97 |
| A12 | QC-1 | "For y = c·log x with c < 1, the interior-point count grows like e^{(H(c)+o(1)) log x / log log x}: a count in FF-1's window, proved without the zeros" | PROVED | qc1:103–105 |
| A13 | LY-1 | "**Twist invariance (PROVED).**" ; "**Heat coupling.** It is a rank-one Curie-Weiss ferromagnetic coupling along the Kronecker direction (PROVED, algebra)." | PROVED | ly1:18 ; ly1:21 |
| A14 | LY-1 | "ζ's specialness is a property of the line, not of the torus." ; "Possible small theorem … RH for the holomorphic Euler model E_X + X·E_X(1−s) in the strip" | RECORD | ly1:28 ; ly1:34–35 |
| A15 | TWOLEG | "the ghost graphs Γ_m, Γ_n meet with length (1 + min v_p) log p when n/m = p^{±k} … The Δ-row is EXACTLY Λ(n)n^{-1/2}: a DERIVED prime side." ; "a derived, real Gram is automatically twist-sensitive" | PROVED via Dwork + COMPUTED ; RECORD | twoleg:41–43 ; twoleg:22 |
| A16 | SCALE-1 | "χ(nΘ + D) is computable from Λ(n) and Γ_R without zeros. Its power sums match the 60-zero sums to 1e-39." | COMPUTED | scale1:18–19 |
| A17 | WALL-1 | "**Density: PROVED.** N(σ,T) = o(T) for every σ > 1/2" | PROVED (classical) | wall1:13 |
| A18 | WALL-2 | "Best frontal target: N(σ,T) ≪ T^ε for all σ > 3/4 … "Finitely many off-line zeros" does not collapse to RH by any known route." | RECORD | wall2:27 |
| A19 | WALL-6 Q1 | "**Lemma G1 (PROVED, bb-checked):** any single-prime graft with non-negative weights and an off-line zero forces an infinite pole row" | PROVED | wall6:38–40; dictionary.md:513–547 |
| A20 | WALL-6 Q4 | "The hole in the on-line zero sequence IS the Turing deficit N − S = 2 × #off-line pairs" ; DH to 2000 "deficit 168 = 2×84" | CERTIFIED (ARB) | wall6:48–51 |
| A21 | WALL-7 R | "**The degree-1 calibration set is empty by theorem, not by our failure to build a fake.**" | PROVED (KP, CITED-SECOND) | wall7:38 |
| A22 | WALL-7 W | Conrey–Iwaniec: "it trades TWO scales, the conductor q against the height T … VERIFIED" | CITED-READ (bb page images) | wall7:74–83 |
| A23 | WALL-7 / ATLAS | "Lehmer pairs give LOWER bounds on Λ (… 7005 pair ⇒ Λ ≥ −7.1e−4, COMPUTED, bb recomputed)" ; first 10⁵ zeros "FLINT balls" | COMPUTED | wall7:86–87 ; :94–95 |
| A24 | SYN-1 / #748 | "Zeros on the line to height 11 000 (AND_ladder_h11000_kernel, #748)" | KERNEL | SYNTHESIS v5:46 |
| A25 | CE-1 | "all 20000 zeros with g_a < t ≤ g_b … are simple and on the critical line" ; "Combined with Platt–Trudgian (CITED): RH holds up to height g_b ≈ H0 + 4671.5" | CERTIFIED, REPRODUCED by bb | ce1:62–64 ; ce1:71–72 |
| A26 | LV-1 | "(R) LV(σ, τ) ≤ max(2 − 2σ, 3 − 4σ + τ/2) for σ > 3/4, τ ∈ [1, 3]" ; 39/17 "VERIFIED … kernel-checked, not refereed" | KERNEL (external, replayed) | lv1:40–41 ; lv1:10–11 |
| A27 | MQ-1 | "**The quasicrystal branch is empty (M1, PROVED).** Every MVT-size large-value set in the window has additive energy at the random floor" | PROVED | mq1:54–57 |
| A28 | PAR-1 | "CERTIFIED failures in the class {c ≥ 0.997Λ} at L = 1/2, where ζ is PROVED positive (KWin2)" | CERTIFIED (bb re-certified 9 witnesses) | par1:65–67 |
| A29 | PAR-1 | "sup_{τ≥2} LV_ζ(9/13, τ)/τ = 12/17 (Ingham) is attained only at τ = 34/13 … **H2:** a power saving over MVT for squares of ζ's partial sums at (9/13, 17/13); **H3:** a power saving in ∫\|Z_N\|⁶ at N ≈ T^{13/34}" | PROVED (bb PASS, computation verified) | par1:90–96 |
| A30 | PAR-1 C | "A Frobenius route to parity-breaking over Z exists, and it is RELATIVE." (Banks 2610.15483 Lemma 6.1; Green 2610.00311 Lemma 5.1) | CITED-READ (unrefereed preprints) | par1/C/addendum_siegel.md:171–175 |
| A31 | G programme | "The principal-form Z_Q equals 2(M + E) with \|E\| <= e^{-pi sqrt q}. So its real zero is sigma*(q) + O(1e-12)" ; "sigma*(q) is certified for all 137 fundamental q in [200, 652]" | CERTIFIED (Arb) | G_CLOSE:35–37 ; :28 |
| A32 | DQ-1 / bb | "**Kronecker–Hurwitz lemma** (bb, PROVED; lead re-checked). … **Numbered KT74**" | PROVED | dq1/SYNTHESIS.md:35–36 |
| A33 | DQ-1 / bb | "Λ(cos z + a cos 2z) = max(0, (1/3) log(1/\|a\|))" | PROVED | REVIEW_PLAN_DQ1.md:91 |
| A34 | R1 | L2 "the zeros of G with σ ∈ [½+ε, A] are, up to o(1), the zeros of D there" ; C4 "**FALSE**" at the Spira pair and the 7005 Lehmer pair; C4′ with C₀ "The Lehmer pair comes back" | PROVED-here sketch ; COMPUTED | R1/memo.md:83–85 ; :274–283 |
| A35 | R2 | "**(d) Quantified damping.** … damped relative to t = 0 by the factor b_n^t · n^{−(t/2)Re α(s)}" (numerics match to 0.2%) | PROVED here (unreviewed) ; COMPUTED | R2/memo.md:174–175 ; :218–222 |
| A36 | R3 | "**Cone preservation.** … a(·, t₀) ≥ 0 implies a(·, t) ≥ 0 for all t ≥ t₀." ; C2 "Λ_χ ≤ (√5 + o(1)) log log m / log m unconditionally" (CONJECTURE; t = 0 and axis parts checked) | PROVED here ; CONJECTURED | R3/memo.md:97–98 ; :143–144 |
| A37 | R4 | Suzuki 2606.09096 Thm 1.5: "for every a and every λ < λ_a, W(a,θ;z) is entire and **all its zeros are real, unconditionally**" | CITED-READ (R4) | R4/memo.md:73–74 |
| A38 | S1 addendum | "With it, D = 3/8 and **h_*(ζ) ≤ 3/8**" (cosh flow) ; "DH's zero (D = 0.3085) is absorbed at h_c ∈ (0.29, 0.30]" | PROVED (Lemma S) ; Arb-CERTIFIED | S1/memo.md:520 ; :545 |
| A39 | S2 | "Φ = x^{5/4}(2xψ″ + 3ψ′): the additive heat equation is used up in building Φ" ; the 2/5-geodesic self-dual fake, off-line from height 6.6 | DERIVED ; COMPUTED | S2/memo.md:254–255 ; :190–221 |
| A40 | S2 | "ζ sits in the intersection, which is Hecke theory." | DERIVED (synthesis line) | S2/memo.md:404 |
| A41 | S4 | **Lemma E** "If Ξ is entire of order 1, real on ℝ, and satisfies Ξ(w) = Ξ(1−w), then \|Ξ(2−w)/Ξ(w)\| < 1 on Re w > 1 holds if and only if Ξ has no zero with Re w > 1." | PROVED (unconditional for ζ) | S4/memo.md:58–59 |
| A42 | S4 | BG: "θE_s = (√d_k/2)^s ζ_k(s)/ζ(2s)" ; "Lax–Phillips cut-off Laplacian: a^s + c_s a^{1−s} = 0 only for s ∈ ½ + iℝ or [0, 1] (p.3)" | CITED-READ (S4, BG 2002.07929 pp.3, 6) | S4/memo.md:40 |
| A43 | S4 rev 2 | Arb winding: "ζ (SL₂(ℤ)) … **0** … no off-line resonance up to height 80 in w" ; DH 1, fake ξ·Q 1 | TELPERION arb_winding (CERTIFIED) | S4/memo.md:§6.0 table |
| A44 | S3 | "With a Gaussian window the model-set zeta F of ℚ(√5) has a functional equation s ↔ 1 − s (PROVED; COMPUTED), real coefficients and the full inflation structure, and **no Euler product**" | PROVED ; COMPUTED | S3/memo.md:34–35 |
| A45 | P1 | "**no fake can have positive Bragg atoms, a Γ-functional equation, finitely many poles and an off-line zero.**" (Lemma G3, degree 1, in Raghunathan's A₁(1)) | PROVED modulo the tie GAP | P1/memo.md:48 ; :192–215 |
| A46 | P1 | "So **RH ⇔ Σ_{n≤y} Λ(n)/√n ≥ 2√y − C(log y)^N for all y.**" (one-sided, Landau) | PROVED (classical in spirit) | P1/memo.md:373 |
| A47 | P4 | "on TTY's Lemma 39 route, Ingham's A(σ) for σ ∈ (1/2, 7/10] is pinned at τ = 4 − 2σ. The bound beats Ingham as soon as ζ's large values on the critical line beat the fourth moment, N(T, V) ≪ T^{1−η}V^{−4}, for V near T^{α(σ)} … 5/68 at σ = 9/13"; DFP "the first improvement on the fourth moment since Hardy–Littlewood. It covers only V ∈ [T^{7/60}, T^{5/38}]" | PROVED from cited lemmas, COMPUTED ; DFP CITED-READ, unrefereed | P4/memo.md:83–89 |
| A48 | P5 | "ζ's sections have 10 off-line zeros in 14 windows; its Liouville and random twists have 119 and 133. … On DH all 7 counted zeros are DH's genuine off-line zeros, and on ζ all 10 are artefacts. That is (c)." | Arb-CERTIFIED counts (`kh_window`) | P5/memo.md:40 |

**One new external input, read at source this session (CITED-READ).** Gröchenig's maximal-gap sampling theorem, as stated by
Antony Selvan, arXiv 2007.11282, p. 2: "Gröchenig in [9] proved that if sup_i(x_{i+1} − x_i) < π/σ, then any bandlimited function can
be reconstructed uniquely and stably from its nonuniform samples {f(x_i)}" (B_σ = entire functions of exponential type ≤ σ, L² on ℝ;
p. 1). The explicit lower frame bound for k = 1, from Thm 4.2 (p. 10–11) with k = 1: A = (1 − δσ/π)²/2 for the gap-weighted sum
Σ|f(x_i)|²(x_{i+1} − x_{i−1}), δ the maximal gap. (I read the k-general statement; the k = 1 specialisation is mine, PROVED by
substitution: C(1) = 1, μ_0 = 1, γ^0 = 1.) This is the load-bearing input of M1's middle band.

---

## 3. The MATCH list

Each entry: (A) the pair; (B) the exact combined mechanism; (C) letters and faces; (D) what is new relative to SYN-1's
twenty-mechanism table (SYNTHESIS v5 §4) and to later records; (E) paper check against KT-SYN (KT73: items 1–4) and the zoo (CORE
closure rule: DH, EP5/EPQ2, TW, G, N8/ζ_A, BDR-deletion, PT2); (F) the obstruction met on paper, and the way around it.

### M1. Verified zeros as the minorant of a Weil window: the zero-side window certificate (Reach → Precision)

**(A)** Blockers B03, B04, B26 (KWin2, WW-1: no discriminating rung; the minorant binds; precision at ζ's margin) ← assets A24, A25,
A23 (zeros certified on the line: kernel to 11 000; first 10⁵ zeros as FLINT balls; CE-1 window + Platt–Trudgian to g_b), A06 (the
fakes' certified crossings), and Gröchenig's theorem (CITED-READ above).

**(B) Mechanism (PROPOSED; the identity part PROVED from the explicit formula).** Fix a window L; g ∈ L²[−L, L], h = g ⋆ g̃, so ĝ has
exponential type L and ĥ = ĝ·conj ĝ(z̄) has type 2L. The Weil form is Q(g) = Σ_ρ ĥ(γ_ρ). Write the explicit formula with its
archimedean density a(t) = (1/2π)(Re ψ(¼ + it/2) − log π) ≈ (1/2π) log(|t|/2π) and its prime multiplier
m_L(t) = (1/π) Σ_{n ≤ e^{2L}} Λ(n) n^{−1/2} cos(t log n) (only n ≤ e^{2L} survive, by support).
- Take an entire partition of unity 1 = φ_low + φ_mid + φ_high, each ≥ 0 on ℝ and of exponential type ε (ε ~ 10⁻⁶: it moves the prime
  cut-off from e^{2L} to e^{2L+ε} only), with φ_high exponentially small on |t| ≤ T₂(L) and φ_low + φ_mid exponentially small on
  |t| ≥ H (polynomial tails (k/εw)^k with k ~ 100 suffice; the numbers are in the attempt below).
- Then Q(g) = Σ_ρ ĥφ_low(γ_ρ) + Σ_ρ ĥφ_mid(γ_ρ) + Σ_ρ ĥφ_high(γ_ρ), exactly.
- Low and middle bands: on the zero side. All zeros with |γ| ≤ H are on the line (certified), so these terms are
  Σ_{|γ|≤H} |ĝ(γ)|²(φ_low + φ_mid)(γ) ≥ 0, plus a tail from |γ| > H bounded by the φ tails times e^{2L|y|} ≤ e^{L}.
- High band: on the prime side. Σ_ρ ĥφ_high(γ_ρ) = ∫ ĥφ_high (a − m_{L+ε}) dt + (pole terms at ±i/2, which carry φ_high(±i/2) ≈ 0).
  Since |m_L| ≤ (1/π)S_L with S_L := Σ_{n≤e^{2L}} Λ(n)/√n, the multiplier a − m_L is ≥ 0 for |t| ≥ **T₂(L) := 2π exp(2S_L)**. So the high
  band is ≥ −(tails).
- Strict positivity needs a quantitative lower bound: in the low band, the head computed at high precision from the low zeros (the
  margin minimiser lives there: HODGE-1's "margin is set by the low zeros", B06); in the middle band, Gröchenig: wherever consecutive
  certified zeros have maximal gap δ < π/L (the Nyquist gap for type L), Σ|ĝ(γ_j)|² dominates the local L² mass with constant
  (1 − δL/π)²/2 / (max weight).
- **Output:** POS(L) as a theorem from certified zeros up to H(L) ≈ T₂(L), with an explicit exchange law between verification height
  and window: T₂(L) = 2π exp(2Σ_{n≤e^{2L}} Λ(n)/√n) ≈ 2π exp(4e^{L}).

**First numbers (COMPUTED, X0/scripts/x0_m1_numbers.py 58e99e83 → x0_m1_numbers.out 22791446; 1500 zeros by mpmath, 280 s, 1 core).**

| L | e^{2L} | S_L | T₂(L) | Nyquist height 2πe^{2L} | π/L | last gap ≥ π/L among zeros ≤ 1981 |
|---|---|---|---|---|---|---|
| 1.1295 (G's H-form crossing) | 9.57 | 3.538 | 7.43·10³ | 60 | 2.781 | t ≈ 650.7 |
| 1.15 | 9.97 | 3.538 | 7.43·10³ | 63 | 2.732 | t ≈ 650.7 |
| 1.2 | 11.02 | 4.260 | 3.15·10⁴ | 69 | 2.618 | t ≈ 650.7 |
| 1.25 | 12.18 | 4.260 | 3.15·10⁴ | 77 | 2.513 | t ≈ 1267.6 |
| 1.4939 (EP5) | 19.84 | 6.508 | 2.82·10⁶ | 125 | 2.103 | ≥ 1966 (more zeros needed) |
| 1.75 (DH) | 33.12 | 9.060 | 4.65·10⁸ | 208 | 1.795 | ≥ 1975 |
| 2.0 | 54.60 | 12.192 | 2.44·10¹¹ | 343 | 1.571 | — |

Reading (COMPUTED, float):
- At L ≈ 1.15–1.2 the whole construction lives inside data the team already holds: T₂ ≈ 7.4·10³ (below the kernel-checked 11 000) or
  3.2·10⁴ (inside the first 10⁵ FLINT-ball zeros), and above t ≈ 651 every consecutive gap among the zeros computed is below π/L. That
  window is past four of the six certified fake crossings (TW 0.358, EPQ2 0.4139, Gdiv 0.5531, G's H-form 1.1295; A06) and twice
  the best certified window (0.5493, A02).
- EP5 (1.4939) and DH (1.75) need certified gap data to 2.8·10⁶ and 4.7·10⁸. Platt–Trudgian's verification reaches 3·10¹² > T₂(2.0),
  but its zero positions are not on record here.
- The exchange law H(L) ≈ 2π exp(4e^{L}) is doubly exponential, the same shape as WW-1's envelope e^{−2πe^{2L}} (A05). That is the
  anti-combination AC1 below.

**(C)** Escapes (a): window positivity is not twist-invariant (M2 shows why, exactly). Escapes (b): primes enter through m_L and the
zeros through the bands. Does not escape (c) in the KT-SYN sense: it uses the zeros. Faces: **P + R** (and D locally, see AC1).

**(D) New.** SYN-1's table classes window positivity as T/precision (WW-1, KF-1) and the counterexample side as a separate face. No
record turns verified zeros into a window certificate, or states the verification-height/window exchange law. KWin2's own reopening
condition was a cheaper minorant (kwin2:37–38, :64): M1 replaces the minorant by zero data.

**(E) Paper check.**
- KT-SYN item 1 (name the ζ-specific step): the certified zero list and Λ(n) on [1, e^{2L}]. Item 2 (no collapse): POS(L) at fixed L is
  not RH (RH ⇔ every L), and no step assumes RH above H. Item 3 (keep the precision): yes, but **with the zeros**: KT-SYN's "without the
  zeros" clause FAILS. This is "banking" (KT-WW1 item 6, cx1:88), stated as such. Item 4: consistent with region B by construction.
- Zoo: every fake fails at its own certified crossing, and the failing step is named. TW, EPQ2 and G (both readings) fail at L ≤ 1.13
  through a wrong-size coefficient (ww1:74–75); EP5 and DH fail because their off-line zeros (15.67, 85.70) sit below T₂(L). So the
  zero-side input itself fails on them (no Euler product ⇒ off-line zeros at low height), and on DH the step is the one KT4 names.
  N8/ζ_A, BDR-deletion and PT2 have no certified window record; run them in Phase B.

**(F) Obstruction on paper, and the way around it.**
- O-M1.1: the middle band needs certified zero positions (maximal gaps) up to T₂(L), not only RH-to-height. **Way around:** a Turing
  verification stores one sign-change point per zero (wall7:98, "Kernel ladders store one sign point per zero"), and consecutive
  sign-change points bound every gap from above. So the h11000 ladder already certifies the gaps to 11 000, enough for L ≈ 1.15.
- O-M1.2: L beyond ~1.3 needs T₂(L) far above 10⁵, because the crude bound |m_L| ≤ S_L/π is attained only at Kronecker alignment.
  **Way around, level 2 (M8):** replace the crude sup by a certified max of m_L over the finite range, which is a finite-torus
  computation on π(e^{2L}) angles (11 primes at L = 1.75). Telperion's `hunt` and `margins` do exact minimisation and maximisation of this
  shape; Baker-type effective bounds control near-alignment.
- O-M1.3 (structural, and not removable): the exchange law means an inductive step from L to L + δ costs a multiplicative jump in
  verification height. That is WW-1's no-induction verdict (B26) read on the zero side. The positive content is the dictionary itself
  (AC1), plus a certified DH-separating rung if O-M1.1 and O-M1.2 are paid for at L = 1.75.

### M2. Twist-angle tolerance: the Kronecker–Hurwitz direction, restricted to a window, is a single-prime graft (Phase = Precision)

**(A)** Blockers B08, B40(a) (KT74: torus-wide properties are twist-blind) and B36 (PAR-1: precision and phase "pull opposite ways") ←
assets A19 (Lemma G1: grafts with off-line local zeros carry pole rows), A08/A09 (CX-1: the certified c(2) interval; rigidity), A05
(margin envelope).

**(B) Mechanism (PROVED as an identity; the tolerance law PROPOSED).** For a prime p and an angle θ, put
F_θ(s) := ζ(s)(1 − p^{−s})/(1 − e^{iθ}p^{−s}). This is the one-prime completely multiplicative twist: −F_θ′/F_θ = Σ Λ(n)χ_θ(n)n^{−s} with
χ_θ(p^k) = e^{ikθ}. In the strip its zeros are exactly ζ's. Its local ratio adds a zero row s = 2πik/log p and a pole row
s = (iθ + 2πik)/log p, **both on Re s = 0, at distance ½ from the line.** Hence, by the explicit formula with ζ's archimedean term:
- the twisted (Hermitian) window form satisfies **W_L(θ; g) = Q_ζ(g) + R_θ(g)**, with R_θ(g) = Σ_k [ĥ(γ_k^{zero}) − ĥ(γ_k^{pole})] summed
  over the two rows (Im γ = ±½);
- R_θ is O(|θ|): the pole row is the zero row translated by θ/log p.
- So the admissible twist set at window L, Θ_L(p) = {θ : W_L(θ) ⪰ 0}, contains 0 and has half-width **θ*(L) ≍ λ_min(L)/‖R‖_L**: the
  phase tolerance is the precision margin.
- WW-1's unconditional envelope (A05) then gives θ*(L) ≲ 16π⁴e^{9L}e^{−2πe^{2L}}/‖R‖_L (PROPOSED; ‖R‖_L needs a lower bound in the
  minimiser's direction).

**(C)** This is the exact reason window positivity escapes (a): twisting a window is grafting a pair of off-line rows. It addresses
**Ph + P**, from LY-1/DQ-1 (KH) and WW-1/CX-1/WALL-6 (grafts). That is the two-faces-from-two-rounds target of the brief.

**(D) New.** SYNTHESIS v5 §4 states as an unproved hypothesis that "precision and phase are the same requirement in two coordinates".
No record proves any instance. M2 is a one-prime instance, with an explicit exchange θ* ≍ margin. PAR-1's "opposite pull" (B36) is
reconciled: the window's phase tolerance is literally its precision. No record identifies KH twists with WALL-6 grafts.

**(E) Paper check.** A structural theorem, not an RH route, so KT-SYN items 1–3 do not apply as a route test; item 2 holds (no
collapse; θ*(L) > 0 at each finite L is unconditional). Zoo: not a separator. As a calibration, L(s, χ₅) is the θ_p ∈ {0, π} member
at p = 2, 3 (twist control): it must fail POS once L exceeds the window where θ = π leaves Θ_L. The CX-1 F₀ = ζ(s)(1 − 2^{−s}) data
point (barred at L ≤ 0.377, cx1:111) is the nearest record value.

**(F) Obstruction and way around.** O-M2.1: the Hermitian twisted form at near-degenerate even/odd ground states (cx1:124–126, "a thin
slab … bounded by the even and odd ground states' half-spaces") may make R_θ act at first order through even–odd coupling, so the
law could be θ* ≍ margin or ≍ √margin. **Way around:** compute both sectors. Telperion `psd` on the two-sector Gram at two θ values
brackets θ*. O-M2.2: "Θ_∞ = {0} unconditionally" needs R_θ to have a negative direction in the shrinking minimiser space. **Way around:**
the two rows are off-line at distance ½ for every θ ≠ 0, so the Weil criterion applied to F_θ (whose "zeros" include them) is
indefinite at some L: this is Lemma G1's pole-row logic (A19), and would give it unconditionally.

### M3. The doubled Euler edge at a Heegner point: Lemma E makes the critical line a contractive axis, up to a two-scale height (S + 2s)

**(A)** Blockers B14 (SEARCH-2: carry Euler-product specificity across the pole), B22/B46/B47 (one scale) ← assets A41 (Lemma E,
unconditional contractivity on Re w > 1), A42 (BG: θE_s = (√d/2)^s ζ_k(s)/ζ(2s); constant term zeros only on ½ + iℝ ∪ [0, 1]), A31 (the
G Epstein ladder Z_Q = 2(M + E), |E| ≤ e^{−π√q}).

**(B) Mechanism (PROPOSED; ingredients CITED-READ in S4 and PROVED in G4).** For h(−d) = 1, the CM evaluation gives
ζ(s)L(s, χ_{−d}) ∝ ζ(2s)·[CT_y(s) + NC_y(s)] with y = √d/2, where CT_y(s) = y^s + φ(s)y^{1−s} is the Eisenstein constant term and NC_y is
the Bessel (non-constant) part.
- CT_y has its zeros only on ½ + iℝ ∪ [0, 1] (A42). This is Lemma E with w = 2s: the Euler half-plane Re 2s > 1 of ζ(2s) **is** the
  critical half-plane Re s > ½. The doubling carries the Euler product across, which is exactly B14's missing move.
- Rouché against NC_y, which is exponentially small in 2πy only for |γ| ≲ 2πy, gives a zero-free region {β > ½, |γ| ≲ c·2πy} for ζ.
- The second scale is y = √d/2 (B22 asked for one). The price is h(−d) = 1, so d ≤ 163 and y ≤ 6.4.

**(C)** Escapes (a) (CM point, additive lattice) and (b) (the Euler product of ζ(2s)). Not (c): it is a finite-height zero-free region.
Faces **S + 2s + R**.

**(D) New relative to SYN-1 and to S4.** SYN-1 does not classify Deuring–Heilbronn as a mechanism; CORE lists it only as a direction
obstruction (CORE:53). S4 rev 2 R2.4 runs the d-family and finds the factorisation tautology (B48), which concerns infinitely many d at
once. M3 is the single-point, finite-height version, with a **height law T(y) ≈ c·2πy** that can be calibrated. The calibration is new:
EP5 = E(i√5, s) (y = √5, 2πy ≈ 14.05) has its lowest off-line zero at 15.668 (wall1:62), just above that height. If c ≈ 1 the law
predicts EP5's first off-line zero to within 12%.

**(E) Paper check.** KT-SYN 1: the ζ-specific step is h(−d) = 1, i.e. the CM orbit is one point, so Z_Q = ζ_K has an Euler product. It
fails on EP5 (h = 2: one point of a two-point orbit, so the value is not an Euler product) at exactly the axiom EP5 breaks. DH, TW, G,
N8, BDR-deletion and PT2 have no CM-value realisation: they fail at construction, which the closure rule accepts only if that is the
fake's missing axiom (for DH it is: no Euler product, hence no Hecke-orbit value). KT-SYN 4: consistent (heights ≤ 40 ≪ H0).

**(F) Obstruction and way around.** O-M3.1: only 9 discriminants have h = 1 (classical). **Way around, level 2:** sum over the Hecke
orbit (h > 1). It fails on paper: non-principal forms have heights y_Q = √d/(2a_Q) = O(1) (Duke equidistribution, FROM MEMORY), so
their NC terms are not small. That failure is the Deuring–Heilbronn class-number phenomenon itself, and in the d-family limit it is
S4's O2‴. **Level 3:** a generic point z = x + iy with y large. The CT-dominance height is then Epstein-shared, so it fails F6 at every
thin lattice. **What survives:** the exact two-scale law, and a certified negative answer to "is the cusp height a second scale for ζ?":
it is, but only at the 9 points where the Euler product is present. Value: calibration of CORE:54.

### M4. Counting through the Heegner pseudo-Laplacian: S4's φ_θ winding against WALL-6's Turing deficit (S + D)

**(A)** Blocker B47/S4 C3 (completeness; BG's 94%; O2″: off-line zeros neither eigenvalues nor resonances) ← assets A20 (deficit =
2·#off-line pairs, certified on DH), A43 (Arb winding on the modular-surface models), S4 rev 2's own next step (the Weyl-law identity
N_θ + M_θ = N + M + O(1); second-order visibility of (θE)²).

**(B) Mechanism (PROPOSED).** S4 R2.2 notes that (θE)² has a double zero at an off-line ρ₀, so the winding M_θ of φ_θ sees ρ₀ with
multiplicity 2. WALL-6 Q4's identity is that the Turing deficit equals 2·#off-line pairs. The combination: compute M_θ(T) − M(T) on
bands, and compare it band by band with the certified Turing deficit of ζ_k on the same bands. This is a counting observable from
self-adjoint spectral theory that has a certified calibrator (DH's 84 pairs to 2000; for the modular version, Q(i) against i√5).

**(C)** (a) escaped; (b) escaped through ζ_k; (c) not escaped: a deficit of 0 on every band is RH (KT46). Faces S + D.

**(D) New.** S4 R2.2 has the winding; WALL-6 Q4 has the calibrated deficit. Joining them names the observable and the calibrator.

**(E) Paper check.** KT46 ("uniformity = RH") applies by name: per band it certifies; uniformly it restates RH. Zoo: EP5 = δ at i√5
must show deficits (A20-type), which is the right axiom (no Euler product).

**(F) Way around KT46.** None on paper: the counting observable is a detector, not a mechanism. Keep it as a calibrated detector for
S4's R2.2 (value: it falsifies or confirms R2.2's "second-order visibility" claim cheaply).

### M5. Spectral large values for squares of ζ's partial sums: MQ-1's unaddressed "use D itself / keep phases" through Kuznetsov (Ph)

**(A)** Blockers B34 (MQ-1: methods keeping the phases of R, or using D itself, are not addressed) and B38 (PAR-1: the sufficient input
is large values for powers of ζ's own partial sums) ← assets A29 (the exact binding point (9/13, 17/13), H2), A26 (LV-1's verified (R)),
A27 (random energy: the structured branch is empty), A40/A41 (Hecke and Eisenstein spectral theory as the tool for additive-divisor
sums).

**(B) Mechanism (PROPOSED).** Z_N(t)² = Σ_{n≤N²} d_N(n) n^{−½−it} has divisor-type coefficients. The off-diagonal of the |R|-functional
for a large-value set W is a sum of Z_N²(t − t′) over pairs, i.e. shifted-convolution sums Σ d_N(n) d_N(n + h) w(n). These are exactly
the sums that the spectral theory of SL₂(ℤ) (Eisenstein plus Maass, Kuznetsov; the Deshouillers–Iwaniec / Motohashi line, FROM
MEMORY) evaluates **with their phases**, through Kloosterman sums, instead of bounding them in absolute value. Target: a power saving
over MVT for squares of partial sums at (σ, τ) = (9/13, 17/13). By PAR-1 B3 (TTY Lemma 39) that is sufficient to move 39/17.

**(C)** Escapes (a) via additive shifts n ↦ n + h (dq1/RESEARCH_DIVE_2.md F10); (b) via d(n). Not an RH route (LV-1: density never gives
N = 0). Face **Ph** (MQ-1's own scope sentence), with PAR-1's binding point as the target.

**(D) New.** MQ-1 named "methods that use D itself"; PAR-1 named H2; neither names a tool. S2's "ζ sits in the intersection, which is
Hecke theory" (A40) is the reason the tool exists for d(n) and not for d₃(n) (H3 needs GL(3)).

**(E) Paper check.** KT-SYN does not apply (density target); KT-LV1 v2 / KT-MQ1 v2 do (items 0–7, Q1–Q4). Zoo for density: DH and EP5
have periodic or Epstein coefficients, so their "squares of partial sums" have different shifted-convolution structure; the method
must be run on them, and must not give a density bound that DH violates.

**(F) Obstruction and way around.** O-M5.1: this is the frontier of a very active field (Guth–Maynard), and the saving may be known or
known to fail at this point. **Update from P4 (landed while drafting):** P4 read ANTEDB and made PAR-1's reduction exact (A47). On TTY's
Lemma 39 route the target is now one input: large values of ζ(½ + it) beating the fourth moment, N(T, V) ≪ T^{1−η}V^{−4}, at
V ≈ T^{5/68}. DFP (unrefereed) beats the fourth moment only on [T^{7/60}, T^{5/38}], and P4 finds that its binding terms below 7/60 are the
Υ-perturbation and energy terms (P4:588–589); Ivić Thm 8.2 cannot reach (P4:92). **So M5 becomes a combination with P4's route
(B):** the fourth moment of ζ in short intervals has an exact spectral expansion over the Eisenstein and Maass spectrum of SL₂(ℤ)
(Motohashi's formula, FROM MEMORY, to be read at source). That expansion keeps the phases that a pure fourth-moment bound discards,
which is what MQ-1's scope sentence asks for (B34). The PROPOSED attempt: test whether a large-values bound obtained from the spectral
short-interval fourth moment (the Kuznetsov/Kloosterman side kept, not bounded in absolute value) beats V^{−4} at V = T^{5/68}, i.e.
whether it can replace DFP's energy term there. O-M5.2: the d_N truncation breaks the exact divisor structure at the edges. **Way
around:** smooth the truncation (standard).

### M6. HODGE-1's pole scalar (S) through Lemma G1/G3: a pole budget in place of a near-coincidence lower bound (P + D)

**(A)** Blockers B05/B06 (the even-sector pole step (S) has no structural route; "Every fake input … breaks (S) only", A03) and
B17/B22 (direction: tools give upper bounds) ← assets A19 (Lemma G1: positivity + off-line local zero ⇒ infinite pole row), A45 (P1's
Lemma G3: in degree 1, Λ_F ≥ 0 + finitely many poles + FE ⇒ F = ζ·graft, with no off-line zero beyond ζ's), A11/A46 (Landau one-sidedness).

**(B) Mechanism (PROPOSED).** In the one-prime window the Schur scalar (S) is the pole direction. Lemma G1/G3 turn "an off-line zero" into
"extra poles", and "at most one pole" is an UPPER-bound statement, which is the direction tools supply. So: express (S) ≥ 0 at L as "the
one-prime graft model F_w = ζ·(local factor with weights w at p = 2) has no extra pole visible at resolution L", and prove it by
Pringsheim/Landau positivity of the local log-series (G1's step 2).

**(C)** (a): grafts are twist-sensitive (M2). (b): uses the prime. (c): at fixed L, not RH. Faces **P + D** (a direction flip).

**(D) New.** HODGE-1 found that fakes break (S) only; WALL-6 found that grafts with positive weights and off-line local zeros have pole
rows; P1 extended this to degree 1. None connects (S) to a pole count.

**(E) Paper check.** KT-SYN 3: precision. The (S) margin is set by ζ's low zeros γ₂–γ₅ (B06), while G1 sees only the local factor's zeros,
so the global part of (S) is not reached. Zoo: G (single pole + Ramanujan) is the right calibrator: it must fail (S) by its pole row.
Gdiv's certified crossing is at its "single-pole step 0.5531" (ww1:72), which is consistent.

**(F) Obstruction and way around.** O-M6.1 (the global/local mismatch above). **Way around:** split (S) into its graft part, which G1
controls, and ζ's own part, which M1 controls by low zeros. This is a hybrid of M1 and M6 at L ≤ 0.55. Expected outcome: a structural
(non-certificate) proof of HODGE-1's PoleFree2 + (S) at small L. Not new as a statement (KWin2 covers L ≤ 1/2); new as a method, which
is what HODGE-1 itself said would make Phase 1b worthwhile (hodge1:44–45).

### M7. Quantitative Kronecker (Baker) as the non-twist-invariant input LY-1 asked for (Ph, via M1's middle band)

**(A)** Blocker B09 (LY-1: "it must see the position of the Kronecker line relative to the archimedean coordinate"), B42 (R1:
finiteness is the only escape) ← M1's high band (needs sup_t m_L(t) ≤ a(t)), A32 (KH: the torus sup is attained by density, so only
the rate of approach can matter).

**(B) Mechanism (PROPOSED).** At height t, m_L(t) is a trigonometric polynomial on the torus T^{π(e^{2L})} evaluated on the Kronecker line
(t log p)_p. KH says its sup over the torus is S_L/π. The value along the line up to height T is controlled by how closely
Σ k_p log p approaches 2πℤ for |k| ≤ K, which is the subject of Baker's theory of linear forms in logarithms (FROM MEMORY; to be read at
source). An effective upper bound on max_{t≤T} m_L(t) < S_L/π lowers T₂(L) in M1. This is precisely "the position of the Kronecker line
relative to the archimedean coordinate a(t)".

**(C)** The input is a property of the specific line t·(log p), not of the torus: under a twist θ the target point moves, and Baker gives
bounds only for algebraic e^{iθ_p}. So it is not twist-invariant in KT74's sense. Face **Ph**. Letters: escapes (a) by construction.

**(D) New.** No record uses effective Kronecker. R1's escape clause (finite Kronecker segment) is its qualitative shadow.

**(E) Paper check.** The twist control L(s, χ₅) (algebraic θ) behaves as ζ, as it should. DH's prime-side weights Λ_DH(n) are not
supported on prime powers, so it has no line on a prime torus: it fails at the construction step, i.e. at its missing Euler product.

**(F) Obstruction and way around.** O-M7.1: Baker's bounds are very weak (doubly exponential in the number of logs, FROM MEMORY), so the
gain in T₂ may be nil. **Way around:** do not use Baker. Compute max m_L over t ≤ T exactly with Telperion `hunt` (exact adversarial
maximisation) on the finite torus with a certified Lipschitz grid. This is a finite certificate, ~10⁹ evaluations at L = 1.75: heavy;
start at L = 1.3.

### M8. Landau one-sidedness reclassifies the "direction" of FF-1 and PAR-1 as FF-1's piece (i): sign source becomes precision (S → P)

**(A)** Blockers B28 (FF-1: "does not point the right way"), B37 (PAR-1: on ζ the relative route gives "only a Chebyshev-direction
bound") ← assets A11 and A46 (one-sided bounds suffice: RH ⇔ Σ_{n≤y} Λ(n)/√n ≥ 2√y − C(log y)^N), A30.

**(B) Mechanism (PROVED as a reading).** By Landau, either one-sided bound suffices, provided its error term is O(√y·(log y)^N) against
the main term 2√y. In Bombieri–Stepanov over F_q the upper bound N_m ≤ q^m + O(q^{m/2}) suffices for RH by the same one-sided trick. So
the deficit in FF-1's and PAR-1's transcriptions is **not** the direction: it is the loss of the main term (a Chebyshev constant
θ(x) ≤ a/k, or Σ(log p)/p ≤ (1 + O(1/C)) log X) instead of x + O(x^{½+ε}). Getting the main term exactly is FF-1's piece (i), "a
Riemann–Roch at a scale where it bounds ψ, with degree separate from scale".

**(C)** Faces: S re-read as P. No letter (a reading).

**(D) New.** FF-1 records Landau (ff1:96–97) and P1 records the one-sided equivalence (P1:373), but neither re-reads the direction
complaint (ff1:84) or PAR-1's (par1:114) as piece (i). It moves the sign-source face onto the precision face for the polynomial-method
family.

**(E)** Not a route. Calibration: TW, DH and EP5 oscillate two-sidedly (P1:375–376), so the one-sided target is fair.

**(F)** The way around is to find a scale Riemann–Roch with an exact degree (FF-1 (i)). QC-1's toric RR has "degree … tied to scale"
(qc1:102), so it fails. Recorded as a reclassification only.

### M9. P1's Lemma G3 settles four of CX-1's nine undetermined nodes in degree 1 (completing an obstruction; P)

**(A)** Blocker B31 (CX-1: obstruction item (d) "NOT met (nine undetermined nodes)", cx1:139) ← asset A45 (Lemma G3).

**(B) Mechanism (PROVED modulo G3's tie GAP; bookkeeping).** CX-1's properties are P* = {E, N, I, U, Γ, S, R} (cx1/X1b/lattice.md:359). G3's
hypotheses are E (with growth, not Ramanujan), N (Λ_F ≥ 0), Γ (degree-1 FE), and finitely many poles (weaker than S); I and R are not
assumed. So every degree-1 member of the nodes {S}, {R}, {I, S}, {I, R} is ζ·(finite graft), and has no off-line zero beyond ζ's. In
degree 1 those four nodes **collapse** (CX-1's "collapse theorem read" branch).

**(C)** Face P. (a) escaped (G3 kills twists and grafts at once).

**(D) New.** CX-1 lists the nine nodes as having "no fake on record, no collapse theorem read"; P1 does not mention CX-1. The join is new.

**(E)** It completes an obstruction, which is not a route. What it leaves: {E}, {E, U}, {E, I}, {E, S}, {E, R} (no Euler product) and all of
degree 2, which is P1's own next step (P1:621–625).

**(F)** Way around for the E-nodes: candidate fakes from this wave are S3's Q(√5) model-set zeta (A44: FE, real coefficients, no Euler
product; but off-line zeros only at Re s ≈ 4.09, outside the strip) and S2's 2/5-geodesic function (not real-symmetric). Test both on
CX-1's lattice properties N, I, U, S, R.

### M10. The Riemann–Siegel window as the Poisson brick: WALL-9 §5 tested with R1's corrected sections and Telperion's LehmerPair emitter (Ph + D)

**(A)** Blocker B25 (WALL-9: a "collective return of the phases via Poisson on ℤ") ← assets A34 (R1: C4 false, C4′ recovers the 7005
pair), A14 (LY-1: the line, not the torus), A23 (Lehmer pairs).

**(B) Mechanism (PROPOSED).** The approximate functional equation is Poisson on ℤ applied to the Dirichlet series. The coupled RS section
of order k (C4^(k)) is the finite form of WALL-9's "collective return". Test: at Lehmer pairs at heights 10⁶–10¹², compare |Z(mid)| with
the first omitted RS term (R1's own proposed falsifier). Telperion's LehmerPairEmitter certifies the pair geometry.

**(C)** Escapes (a) by finiteness (R1). Does not escape (c): the uniform form is Turing/Gram verification (KT46). Faces Ph + D.

**(D) New.** The identification of WALL-9 §5 with R1 C4/C4′ (AC6).

**(E)** KT46 applies by name. A calibration, not a route.

**(F)** No way around (c) on paper. Keep as a cheap calibration of the "Poisson brick" heuristic.

### M11. The faithful cosh flow and the doubled Euler edge are one ladder (AC8 as a usable fact)

**(A)** Blocker B49 (S1: a faithful flow is as hard as the strip) ← assets A38 (S1: h_* ≤ 3/8 from QRH; Arb-certified faithfulness), A41
(S4 Lemma E = depth 0 below the edge; S4 R1.1 Pick depth h ⇔ zero-free Re w > 1 − h), R2 C4 (c* = Θ − ½).

**(B) Mechanism (PROVED as an identification).** Lagarias's shift E_a(s) = ξ(s + a), S1's cosh flow A_h, S4's Pick depth and R2's distance to
the class are the same one-parameter ladder: each is HB/contractive exactly up to the zero-free half-plane. The usable fact: the record
now has **certified faithfulness** on this ladder (S1: h_c/D ∈ (0.984, 1]). That makes the ladder a certified detector of a zero-free
half-plane, which is exactly the input M1's high band could use above Platt–Trudgian's height.

**(C)** Face R (quasi-RH ladder; KT17's collapse onto it). (c) not escaped.

**(D)** The join is new (AC8). Each piece is in its own memo.

**(E)** KT13 ("does not reach the line") and KT17 apply.

**(F)** No way around: improving the ladder's h is the classical zero-free-region problem. Value: it rules out M1's use of the ladder
above H, and it gives Phase B a single object instead of four.

### M12. CI's two scales run backwards through certified class numbers (Deuring) — dominated

**(A)** B22 (one scale) + B35 (reach) ← A31 (Epstein ladder), the team's certified class-number lists (memory: EHC-1/CN-1; records, not
re-read here, NOT load-bearing), M3.

**(B)** An off-line zero of ζ at height γ ≪ √d forces h(−d) ≥ 2 (Deuring's argument = M3's CT dominance for the principal form). With
certified lists of all d with h(−d) ≤ H, this gives a zero-free region up to height ~√d_max(H).

**(E)/(F)** Dominated: d_max(H) ~ H²log²H gives heights ~ H log H, far below Platt–Trudgian. Recorded so that Phase B does not spend on it.

---

## 4. TRIPLES

- **T1 (M1 + M7 + PAR-1/MQ-1): Precision = Reach + Large values, at one window.** POS(L) ⟸ [certified zeros, with their gaps, up to
  T₂(L)] ∧ [max of the SHORT prime polynomial m_L below a(t) above that height]. The second clause is a large-values statement for a
  Dirichlet polynomial of length e^{2L} supported on prime powers, while PAR-1's phase pointer (B38) is large values for ζ's long
  partial sums. So PAR-1's "opposite pull" (B36) is a difference of LENGTH, not of kind. Three faces, three rounds (WW-1, CE-1, PAR-1/MQ-1).
- **T2 (KH + G1 + CX-1): twist = graft = c(2)-perturbation (M2).** The KT74 torus direction at p, the WALL-6 single-prime graft, and the
  CX-1 lattice perturbation of c(p) are one family F_θ. Its window tolerance is the margin.
- **T3 (Lemma E + BG + Epstein ladder + CI): the cusp height is a second scale, ζ-specific exactly at the 9 points with h = 1 (M3).**
  Four rounds (S4, G, WALL-7 W, BRIDGE's EP5).
- **T4 (Landau + FF-1 (i) + PAR-1 relative Frobenius + WALL-7 I): the polynomial-method family's failure is precision of the main term,
  not direction (M8).**
- **T5 (P1 G3 + CX-1 + M2): positive grafts.** G3 collapses the degree-1 graft class; M2 says twists are grafts with Re s = 0 rows; CX-1 T1
  certifies the c(2) tolerance. Together: the only degree-1, positive-weight perturbations of ζ that survive a window are inside CX-1's
  certified interval, and in the limit only ζ (CX-1 rigidity, with G3 removing the Euler-product-graft escape).

---

## 5. ANTI-COMBINATIONS (two or more blockers that are one object; solving one solves all)

| id | blockers | the one object | status |
|---|---|---|---|
| AC1 | B26 (WW-1 precision) ≡ B35 (CE-1 reach) | POS(L) ⟸ RH with certified gaps to T₂(L) ≈ 2π exp(4e^{L}); conversely an off-line pair with displacement y is detected only once L ≳ c₀/y (DH: y = 0.3085, onset 1.71, so c₀ ≈ 0.53; ww1:73–75) | one direction PROPOSED with explicit constants (M1); converse PROPOSED (detection law, to be calibrated on W1's six fakes) |
| AC2 | B08/B40(a) (KT74) ≡ WALL-6 graft row ≡ CX-1 node perturbation | the one-prime twist F_θ (M2) | PROVED as an identity |
| AC3 | B43 (R2 de-crystallisation) ≡ S2 "instant de-modularisation" ≡ B44 (Lemma U) ≡ WW-1's windows | the de Bruijn flow destroys the finite-window (Bragg/prime-support) structure at every t > 0; windows and margins never coexist | on record in part (S2 says it restates R2 C1); the WW-1 link is new |
| AC4 | B12 (TWOLEG absolute point) ≡ B15 (next: base below Z) ≡ B37 (PAR-1: missing ABSOLUTE route) ≡ B47 (S4: "second scale of the family {χ_d}, not of ζ") ≡ B48 (S4 O2‴) ≡ B22 (CORE two scales) | ζ is the base object: every relative or second-scale tool on record (Galois-relative Frobenius, Heegner families, regulators, the CI conductor) sees ζ_K/ζ or carries ζ as a scalar factor | PAR-1 joined TWOLEG and the absolute route; adding S4 and CORE :54 is new |
| AC5 | B15 (non-Tate H¹) ≡ B07(3) (non-toric H¹) ≡ B47 (Lemma E: the unitary axis is the Euler edge) ≡ A40 | on every arithmetic surface on record ζ lives in the Eisenstein/boundary (Tate) part, whose positivity reaches only Re w = 1 | new |
| AC6 | B25 (WALL-9 §5) ≡ B42 (R1 C4/C4′) ≡ A14 (LY-1 line-level survivor) | the coupled Riemann–Siegel window: a √T Kronecker segment against the archimedean phase. P5's certified window counts (A48: 10 off-line zeros for ζ's sections against 119/133 for its twists) show that the escape from (a) is real and that what it carries is (c) | new as a triple; P5 supplies the certificate |
| AC7 | B03 (KWin2: rungs below 1.86 cannot separate DH) ≡ B45 (R4: Suzuki's W transfers to DH) ≡ AC1's detection law | windows shorter than c₀/y are blind to off-line pairs of displacement y ≤ ½: every certified window (L ≤ 0.5493) is DH-blind for a quantitative reason | new (the reason) |
| AC8 | B49 (S1 faithfulness trade-off) ≡ S4 R1.1 (Pick depth) ≡ A41 (Lemma E) ≡ R2 C4 (c* = Θ − ½) ≡ KT17 ≡ B41 (L0) | the shift ladder ξ(s + a): every one of these is HB or contractive exactly up to the zero-free half-plane | new as a join (M11) |
| AC9 | Telperion SelfInversiveRigidity ≡ R1 C2 (Gonek's model RH) ≡ A14 (LY-1's small theorem) ≡ R1 L2 with an empty torus zero set | a finite Euler product P_X never vanishes on the torus (Σ_N = ∅), so by R1 L2 the coupled section has no off-line zeros above a height: the LY-1 small theorem is a corollary of L2 | PROPOSED (one line from L2; twist-invariant, so not RH-relevant) |

---

## 6. Ranked top 10 (plausibility × payoff), each with its cheapest first attempt

Payoff is graded honestly: none of these is an RH route on paper. "High" means it removes a named blocker or proves a SYN-1 join.

| rank | match | plausibility | payoff | cheapest first attempt (Phase B) |
|---|---|---|---|---|
| **1** | **M1** zero-side window certificate (Reach → Precision; AC1, AC7) | high at L ≈ 1.15 (all data in hand) | high: first window rung past G's H-form crossing; the exchange law; KWin2's minorant blocker removed by zeros | (i) desk: write the three-band inequality with explicit ε, k, w tails at L = 1.15 (T₂ = 7.43·10³ < 11 000). (ii) certify the gaps: max consecutive gap on [651, 2·10⁴] from the h11000 ladder's sign points and the FLINT-ball zeros, against π/L = 2.732. (iii) head: Gram of Σ_{γ≤~700}\|ĝ(γ)\|² on a PW_L basis at 60 digits, its min eigenvalue by Telperion `psd`. (iv) calibrate: the same pipeline must FAIL on G's H-form (crossing 1.1295) |
| **2** | **M2** twist-angle tolerance (Ph = P; T2, AC2) | high | high (structural): first proved instance of SYN-1's precision = phase hypothesis | Hermitian one-prime form at p = 2 with atoms × e^{ikθ}, both sectors, at 2L ∈ {1.07, log 3} (CX-1's T1 windows); bisect θ* with Telperion `psd` at the bracket; compare θ* with CX-1's certified interval (A08) and with the WW-1 envelope (A05) |
| **3** | **M5** spectral large values at P4's exact target (Ph; joins P4 route (B)) | low–medium | very high in its own frame (the first improvement on Ingham at σ = 9/13; A(9/13) < 39/17), zero for RH | literature only, coordinated with P4's owner: read Motohashi's spectral fourth-moment formula and its large-values corollaries at source; decide whether the kept Kloosterman/spectral terms beat V^{−4} at V = T^{5/68}, i.e. replace DFP's energy term there. Telperion `prove`/`hunt` on each exponent comparison, as P4 did. Stop if the spectral route is recorded as capped at V^{−4} |
| **4** | **M3** doubled Euler edge at a Heegner point (S + 2s; T3) | high (calibration) | medium: makes CORE:54 quantitative; a calibrated two-scale law | mpmath: \|NC_y\| against \|CT_y\| on σ ∈ (½, 1), \|γ\| ≤ 60, for y = √163/2 and y = √5 (EP5). Prediction: EP5's first off-line zero (15.668) sits near the CT-dominance height. Then Telperion `arb_winding` on ζ_{Q(√−163)} in the dominance box |
| **5** | **T1** precision = reach + short large values (the write-up of M1 + M7) | medium | medium–high (SYNTHESIS-level join; reconciles PAR-1's opposite pull) | desk, after M1(i): state POS(L) ⟸ (zeros to T) ∧ (max_{t≥T} m_L(t) ≤ a(t)); compute max m_L on t ≤ 10⁵ at L = 1.3 by Telperion `hunt` on the 6-prime torus |
| **6** | **M6** (S) by pole budget (G1/G3) + M1's low zeros | medium–low | medium (a structural proof of PoleFree2 + (S) at small L: what HODGE-1 said makes Phase 1b worthwhile) | desk: write (S) at L = 0.45 as graft part + ζ part; check the graft part's sign by G1's Pringsheim step; numerically compare with HODGE-1's Temple bound 7.6e−6 (hodge1:32–33) |
| **7** | **M9** G3 closes 4 CX-1 nodes in degree 1 | high | low–medium (completes an obstruction; isolates the E-nodes and degree 2) | desk table: CX-1 X1b node list (cx1/X1b/lattice.md:359–370) against G3's hypotheses; run S3's Q(√5) zeta and S2's 2/5 function against N, I, U, S, R |
| **8** | **M7** effective Kronecker for T₂(L) | low | medium (moves M1 toward EP5's 1.4939) | Telperion `hunt` for max m_L on [0, 3·10⁶] at L = 1.4939 (7 primes plus powers); compare with S_L/π |
| **9** | **M4** φ_θ winding against the Turing deficit | low | medium (tests S4 R2.2's only open claim) | after S4 step 1 (κ fixed): band-wise M_θ − M against the certified deficit for Q(i) vs i√5, heights ≤ 40 |
| **10** | **M10** Poisson brick at Lehmer pairs | medium (as a calibration) | low | R1's falsifier with Telperion's LehmerPairEmitter on known close pairs at 10⁶–10⁷: \|Z(mid)\| against the first omitted RS term |

Not ranked: M8 (a reclassification, done here on paper), M11 (an identification, done here), M12 (dominated), the anti-combinations
(record them; they need no attempt beyond AC1's converse, which is inside M1).

**Suggested Phase-B split.** X1: M1 + T1 (with M7 as its level-2). X2: M2 + M9 (T2, T5). X3: M3 + M4 (both modular, with S4's owner).
X4: M5 (literature) + M6.

---

## 7. Telperion statement layer (for the lead; nothing built; no lean or lake run here)

Only the pure-Python CLI's help was run (`telperion.cli --help`, from research-main) to confirm the verb names (`psd`, `hunt`,
`margins`, `prove`). Candidate exact statements, Mathlib-style, for the lead's leanlock build:

```lean
import Mathlib

namespace DQ1.X0

/-- M1, the high band: the archimedean density beats the crude prime multiplier above T₂.
    (S = Σ_{n ≤ e^{2L}} Λ(n)/√n is a rational-interval input; this is the scalar step.) -/
theorem high_band_scalar (S t : ℝ) (hS : 0 ≤ S) (ht : 2 * Real.pi * Real.exp (2 * S) ≤ t) :
    S / Real.pi ≤ Real.log (t / (2 * Real.pi)) / (2 * Real.pi) := by sorry

/-- M1, the middle band, k = 1 Gröchenig constant is positive below the Nyquist gap. -/
theorem grochenig_const_pos (δ σ : ℝ) (hδ : 0 ≤ δ) (hσ : 0 < σ) (h : δ * σ < Real.pi) :
    0 < (1 - δ * σ / Real.pi) ^ 2 / 2 := by sorry

/-- M2: the one-prime twist's local ratio has all its zeros and poles on Re s = 0
    (zeros of 1 - p^{-s}; poles where p^{s} = e^{iθ}). -/
theorem twist_rows_on_imag_axis (p : ℕ) (hp : 2 ≤ p) (θ : ℝ) (s : ℂ)
    (h : 1 - Complex.exp (Complex.I * θ) * (p : ℂ) ^ (-s) = 0) : s.re = 0 := by sorry

end DQ1.X0
```

---

## 8. What is NOT new (do not re-open in Phase B)

- FF-1 × the Siegel-zero relative Frobenius: done by PAR-1 C (par1/C/addendum_siegel.md:171–262). The inert-mass bound × the G
  programme's c_req: done in G3 (G3_HYBRID.md:314–318; Banks "270× to 830× below c_req").
- The Heegner d-family as a second scale for ζ: S4 rev 2 R2.4 (factorisation tautology). M3 differs: single point, finite height, calibrated.
- Landau one-sidedness: FF-1 (ff1:96–97) and P1 §3.2. M8 adds only the reclassification.
- Lagarias shifts, KT17, R2 C4: classical or on record; M11 adds only the join.
- Deuring–Heilbronn and Chowla–Selberg (M3, M12): classical (FROM MEMORY), used here only as framing.
- Gröchenig's maximal-gap theorem: classical (CITED-READ via Antony Selvan).

## 9. Not established

- Every M-entry is PROPOSED. M1's three-band inequality is not written with constants. Its middle band rests on Gröchenig (CITED-READ)
  but needs a localised version with leakage terms, which I have not derived. Its numbers are float (1500 mpmath zeros), not certified.
- The explicit-formula normalisation behind T₂(L) (factor 2 in "log(t/2π) ≥ 2S_L") was re-derived from S(t)'s prime expansion, not read
  at source. Phase B must fix it against a standard statement before any certificate.
- M2's tolerance exponent (margin or √margin) is open (O-M2.1).
- M3's height constant c is unknown; the EP5 coincidence is a prediction, not a check.
- AC1's converse (the detection law y·L ≳ c₀) rests on one data point (DH). W1's other fakes cross through coefficients, not zeros
  (ww1:74–75), so they do not test it.
- Memory notes were used for orientation only. Nothing load-bearing rests on them.
- P2 and P3 were absent at my last check. P4 and P5 landed while I was drafting; I read their summaries, P4 §2.2 and §10, and P5 §B
  and §5, not to EOF. Their ledgers (29 and ~35 obstructions) are not itemised in §1. Phase B should re-scan P2–P5 against §1 and §2.
- P5's §A (R3 C2 made uniform; one lemma TL left) and §C (Λ(cos √2z + a cos z) = max(0, log a), PROVED) are non-RH results. They are
  not used in any match.

conjecture1_proved = False.
