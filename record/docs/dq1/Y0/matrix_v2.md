# Wave 4 / Y0: matrix v2, the recursion bookkeeping (agent Y0, 2026-11-01)

Agent Y0, for the lead. AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which
is a status, not a prediction. **Nothing here is progress on RH.** Every combined mechanism in §3 is PROPOSED: a plan for wave 5,
not a result. The two small things this memo does prove or compute are labelled where they occur (Lemma K in §3 Q1, PROVED,
elementary; the first-moment pilot in §3 Q4, COMPUTED, float). Brief: dq1/WAVE4.md (1a847b4f), §4 Y0, followed item by item.

**Labels.** As in X0 (X0/matrix.md:7–9): CITED-READ = read at source this session (here: Telperion source docstrings, read-only);
RECORD = quoted verbatim from a team file with file:line (a record, not a source); PROVED = an elementary argument written here;
COMPUTED = mpmath float, not certified; FROM MEMORY = never load-bearing; PROPOSED = a combination to be attempted; ESTIMATE = a
cost that has not been measured by a pilot (WAVE4.md §1 item 4: none of these may be used without the pilot).

**Status column.** OLD = a blocker or asset from before wave 2 (gates to 10-19, PAR-1, G, DQ-1 plan and dive 1 R1–R4), carried from
X0. NEW-X0 = a wave-2 item that X0 already listed (from the P/S memos as they stood on 10-31), re-anchored here to the current
memo version. NEW = a wave-2 or wave-3 item that is not in X0 (closed P/S memos, X1–X4, the Lean build, the reviews).

**Id convention.** B01–B50 and A01–A48 keep X0's ids. New blockers are B51–B112 and new assets A49–A114. Second-order combinations
are Q1–Q14 (X0's first-order ones were M1–M12). Recurring obstruction families are O-I to O-XI.

---

## 0. One screen

1. **Ledger size.** 112 blockers (45 OLD, 5 NEW-X0, 62 NEW) and 114 assets (37 OLD, 11 NEW-X0, 66 NEW). Of X0's 50 blockers, 23 have
   moved since X0: 2 resolved or addressed as readings (B04 by banking, B36 as precision = phase), 4 quantified (B08, B22, B26, B47)
   and 17 re-located. One more (B32) gets a proposal (Q1). See §1a.
2. **Top three second-order combinations** (§3, §6):
   - **Q1, the Weil index κ(L).** X1's operator high band and X1/W1's certified window Grams, read through a one-paragraph lemma
     proved here (Lemma K: the Weil form at window L has negative index κ(L) ≤ 2·#off-line quadruples, κ non-decreasing in L,
     κ ≡ 0 ⇔ RH), turn three recurring obstructions (location-free vs sign, the cluster clause, the no-induction precision law) into
     one integer-valued, zero-free, location-free invariant. Cheapest attempt: certify κ_DH(L) on DH's real-even class Grams (N = 192) across
     L ∈ [1.6, 2.0] with Telperion's existing IntervalGramInertia emitter (kernel-certified inertia of an interval box; A112), and
     compare the staircase with DH's certified off-line zeros. It feeds Y4 (a concrete Pontryagin-space candidate) and Y1/Y2.
   - **Q2, local Arb argument-principle boxes above Platt–Trudgian.** X3's A1 boundary certificate type plus Telperion's
     segment-enclosure winding, run on [½ + η, 3/2] × [T₀, T₀ + W] at T₀ = 10¹³, exclude ALL zeros with β ≥ ½ + η in the window,
     clusters included. It needs ζ evaluations, which P2's prime-side slices avoid. That is the anti-combination AC10: **the cluster
     clause is the price of being zero-free on the input side.** Overlaps Y2's goal by a different mechanism: hand it to Y2 first.
   - **Q6, Lean replay of the class-restricted certificates.** Telperion already has `psd_form` (exact-rational LDLᵀ → Lean) and
     IntervalGramInertia. Interval PSD = `psd_form` on M − (c + n·w)I plus a one-line interval-Weyl lemma. This removes the LEAN
     report's "no psd emitter" blocker (B110) for X1/X2's class certificates, with the Arb entry boxes as cited inputs.
3. **Recurring located obstructions** (§4): eleven families, each written as one statement with the agents that reached it. The three
   the brief named are O-I (location-free vs sign: S4, S3, S2, S1, P2, X1, R4), O-II (isolation/cluster/visibility: P2, S1, X2, X1,
   S4, P5) and O-III (faithful vs easy: S1, R3, S2, P5, R2, S4, S3, X2). Eight more recur: thin escapes from (a), scalar ζ, the
   Euler edge, finite resolution, rigidity collapse (empty calibration), precision = phase = reach, average blindness, and (non-RH)
   the coefficient door at 9/13.
4. **Ranked top 8 for wave 5** (§6): Q1, Q2, Q6, Q3 (multi-prime twist spectrahedron at L = 1.15), Q4 (degree-2 graft rigidity at
   σ* = ½ by a first moment on the progression, not a proportion; a 70-CPU-s pilot supports the predicted main terms), Q5 (the
   certified precision law, for CORE's (Precision) line), Q7 (the finite-resolution statement, for a CORE line), Q8 (E-node
   calibration fakes).
5. **Not RH.** No combination below is an RH route on paper. Each one's (c) status is stated. The value claimed is: a removed or
   quantified blocker, a certified calibration, or a CORE-line candidate.
6. **Process.** No subagents, no Lean, no lake, no external code. Telperion source files were read (docstrings), not run. **Slip:** one
   read-only `git log -1` in [Telperion checkout] (to record the commit, 49f930b), against WAVE4.md §5's no-git rule. It
   changed nothing. One mpmath pilot (70 CPU-s, 1 core) was run in Y0/.

---

## 0b. Inputs (md5, first 8 hex; all read at the sections named, closing tables and final summaries in full)

| file | md5 | read |
|---|---|---|
| dq1/WAVE4.md | 1a847b4f | all |
| dq1/X0/matrix.md | 114581a5 | all (645 lines) |
| dq1/DIVE_LOG.md | 127011eb | all (158 lines; it grew while I read it, from 154 lines) |
| dq1/SYNTHESIS_WAVES.md | 8e6848a0 | all (orientation; the lead's waves 2–3 synthesis, consistent with §1–§2 below) |
| dq1/SYNTHESIS.md v2.1 | c0c3ad09 | :20–69 |
| CORE.md v.15 | 22615e55 | :1–30, :40–100 |
| S1/memo.md | 117d576a | :1–40, §F.1, §F.3, §G.5–§G.9 |
| S2/memo.md | 7802741e | §10.1, §10.4–10.5, §12 |
| S3/memo.md | f60377f1 | Verdict, §FINAL F.1, F.3, F.4 |
| S4/memo.md | bed7b9c5 | :38–72, §6.0 table, §12, Rev 5 |
| P1/memo.md | c3fb1a42 | §10.3–10.4, §13 |
| P2/memo.md | 85ac1daa | Summary, §10.4–§11, §13, §14 (P2 FINAL; bb REVIEW_P2_S14 PASS) |
| P3/memo.md | bc247d4c | §0, §10 |
| P4/memo.md | 93035d9e | §17.0 |
| P5/memo.md | e3676c4c | §0, §A.13, §4, §5 |
| X1/memo.md | 1a36b1d3 | §0, §1b, §7–§9, §12, §13, §18 |
| X2/memo.md | 194b3384 | :1–120, §13.3, §14.4 |
| X3/memo.md | c75f2257 | §0, §4, §7, §10 |
| X4/memo.md | c9cfae36 | §0, §2.3 (W-B), §7 |
| R1–R4/memo.md | 9b8b7c3d, 7db5a160, 8953356b, ee94b4ab | anchors only (grep) |
| LEAN/REPORT.md | ff28f118 | §0, §1, the status rows (grep) |
| REVIEW_*.md (38 files) | listed in §10 | verdict sections of every file; REVIEW_S4 §1.3, §6; REVIEW_P2 §4, §7b; REVIEW_P2_S14 all; REVIEW_X4 R1–R3 |
| src/telperion/emit_interval_gram_inertia.py | 882a4207 | docstring :1–98, :223–240, :626–660 |
| …/emit_psd_form.py | 0b22ca0a | docstring :1–45 |
| …/emit_winding_box_zero.py | de5500d3 | docstring :1–40 |

**Not read:** the scripts and out/ files of the memos (only their recorded md5s are cited); the gate files behind X0's OLD rows
(X0's verbatim quotes and anchors are carried, as X0 did from ATLAS v2).

---

## 1. BLOCKERS

Faces (SYNTHESIS v5 §4, as in X0): **P** precision, **S** sign source, **Ph** phase, **D** direction, **R** reach, **2s** two scales;
plus **cert** for a certification-infrastructure blocker (new here). Letters (dq1/SYNTHESIS.md:27–29): (a) torus-wide, twist-invariant;
(b) archimedean only, DH-shared; (c) the t = 0 value, i.e. RH.

### 1a. X0's blockers B01–B50, with their status now

The verbatim column is X0's (truncated with "…" where long; the full quote is at the X0 line in brackets). The anchor is X0's source
anchor, re-anchored to the current memo for the NEW-X0 rows. The last column records what wave 2/3 did to the blocker.

| id | status | blocker (verbatim, X0) | file:line [X0 row] | face | letter | wave 2/3 update |
|---|---|---|---|---|---|---|
| B01 | OLD | "The binding hypothesis is (ii), the canopy: the phase-free triangle bound, which is P15 section 10's 1/log X barrier." | gates/gate0.md:34 [X0:63] | Ph | — | — |
| B02 | OLD | "(B) a barrier: strip information adds nothing to Weil positivity without on-line lower bounds" | gates/gate0.md:76 [X0:64] | D | — | — |
| B03 | OLD | "The ladder shows that positivity rungs below L of about 1.86 cannot separate zeta from Davenport-Heilbronn." | gates/kwin2_one_prime_decision.md:26–28 [X0:65] | P (calibration) | (b) | MOVED, banking only: ζ full-class to L = 1.15 (A85) and same-class ζ/DH separation on V_192 at 1.75 (A89). The zero-free DH rung is Y1. |
| B04 | OLD | "**The binding cost is the minorant, not the head.**" | kwin2:62 [X0:66] | P | — | ADDRESSED (banking): the minorant is replaced by zeros plus the operator high band (A85, A87). |
| B05 | OLD | "**(S) has no structural route.**" … "It is a pole problem, open conceptually even without a prime." | hodge1:22, :24 [X0:67] | P | — | Re-located: (S) is entirely ζ's part (X4 O-M6.4, X4/memo.md:718), i.e. a window certificate (X1). |
| B06 | OLD | "Entirely in (S): the even-sector pole scalar. The margin is set by the low zeros gamma_2 to gamma_5 plus the tail, not by gamma_1" | hodge1:57–58 [X0:68] | P | — | As B05; the graft split cancels 1:481 (B109). |
| B07 | OLD | "Route J needs three things at once, and every existing object supplies at most two: (1) … (2) … (3) a non-toric H¹." | scale1:26–29 [X0:69] | S | — | — |
| B08 | OLD | "Any positivity continuous on the prime torus is translation-blind (twist-invariant), hence cannot be ζ-specific." | ly1:41–43 [X0:70] | Ph, S | (a) | QUANTIFIED: no 2-twist-invariant premise gives window positivity past L = 0.3634 (A96). Escapes are thin (O-IV). |
| B09 | OLD | "the positivity must be non-translation-invariant on the Bohr torus, i.e. it must see the position of the Kronecker line relative to the arc … | ly1:49–50 [X0:71] | Ph | (a) | Partly met: window positivity is twist-sensitive with tolerance θ* (A93); P3 Lemma C′ locks the archimedean phase in codimension 1 (B82). |
| B10 | OLD | "**Missing object:** a two-leg object over Q, the analogue of C×C with partial Frobenii, whose sign constrains the phases." | ly1:62–63 [X0:72] | S, Ph | — | P2: gate 9's missing object = Weil's form on modulated boxes (A70; X1/memo.md:127–130). |
| B11 | OLD | "It is 1-dimensional: there are no fibres, no Δ², and no ample class." | twoleg/gates/gate0.md:46 [X0:73] | S | — | — |
| B12 | OLD | "an arithmetic analogue of the absolute point Spec k over which Spec Z × Spec Z is a genuine product, carrying fibres and Δ². Borger states … | twoleg/gates/gate1.md:35–36 [X0:74] | S | — | — |
| B13 | OLD | "EP5 shows that a sign source must use something EP5 lacks: essentially ONE Euler product, built into the geometry" | bridge:30–31 [X0:75] | S | — | — |
| B14 | OLD | "**The missing ingredient** is a mechanism that carries Euler-product specificity ACROSS the pole at s = 1 into the strip." | search2:32–33 [X0:76] | S | (b)/(c) | X3: the doubled edge carries the Euler product across only at h = 1, d ≤ 163 (B102–B104). |
| B15 | OLD | "**Missing:** a base with π_0 strictly below Z, so that Z ⊗ Z has off-diagonal rational rank, with a non-Tate H¹ and the archimedean periods … | next:35–36 [X0:77] | S | — | — |
| B16 | OLD | "Amplification also holds for the fakes (strong universality), so it is the part that cannot tell ζ from the fakes." | wall1:25 [X0:78] | D | — | — |
| B17 | OLD | "On the frontal side the empty step is a LOWER bound, and every tool examined in WALL-1/2 gives only UPPER bounds." | wall2:12–13 [X0:79] | D | — | — |
| B18 | OLD | "a propagation statement, "one off-line zero forces ≥ T^κ zeros in its own strip", using something ζ has that Z_Γ and BZ both lack." | wall4:49–50 [X0:80] | D | — | — |
| B19 | OLD | "So finitely many zeros are unconstrained unless the multiplicities are integers." | wall5:29 [X0:81] | D | — | Sharpened by X4 W-B: pole budgets are invisible at every finite L (B108); Q7. |
| B20 | OLD | "The quasicrystal picture is a faithful dictionary of the wall, not a lever." | wall6:84 [X0:82] | all | (a) | — |
| B21 | OLD | "**The integers alone are capped, and the cap is the zeros**" | wall7:53 [X0:83] | P, D | — | — |
| B22 | OLD | "ζ alone has one scale and no second conductor, so there is no self-referential version" ; "**Two scales**: Conrey–Iwaniec needs a second co … | wall7:83–84 ; CORE:54 [X0:84] | 2s, D | — | X3 measured the two-scale law and its stops (B103, B104); CORE 'Two scales' stands. |
| B23 | OLD | "every UNCONDITIONAL near-coincidence statement about on-line zeros gives Λ ≥, never Λ ≤" | CORE:32–33 [X0:85] | D | (c) | — |
| B24 | OLD | "stability of the FE-data class under the SUM T_p, for one prime outside the support, is what must be proved" | wall8:132–135 [X0:86] | S | — | — |
| B25 | OLD | "A ζ-only input would have to deliver (W₀) from the Dirichlet-polynomial side with a collective return of the phases via Poisson on ℤ" (HEUR … | wall9:121–123 [X0:87] | Ph, D | — | — |
| B26 | OLD | "An inequality on Λ over [1, e^{2L+2δ}], from multiplicativity and integrality alone, controlling the boundary coupling ∫(g_in ⋆ w̃) dE to r … | ww1:126–129 [X0:88] | P | — | X1: exchange law 'zeros to T_op(L), digits to −log λ*(L)/2' (B92); no inductive step (stands). |
| B27 | OLD | "its new block is two prime-free windows coupled by the fluctuation dE, E(u) = 4 sinh(u/2) − Ψ(u)" (Lemma 3, not verified, ww1:119) | ww1:87–88 [X0:89] | P | — | — |
| B28 | OLD | "**The positivity step transfers to Z; it does not point the right way**" | ff1:84 [X0:90] | S, D | — | — |
| B29 | OLD | "(i) a Riemann–Roch at a scale where it bounds ψ, with degree separate from scale, (ii) a Frobenius whose RELATIVE fixed set carries a ψ-typ … | ff1:91–93 [X0:91] | S | — | — |
| B30 | OLD | "**The Lee–Yang regime and the regime that resembles ζ are disjoint**" | qc1:86 [X0:92] | S | (a) | — |
| B31 | OLD | "The barrier method refutes only arguments whose premises a certified fake satisfies." ; "Nine nodes are UNDETERMINED: {E}, {S}, {R}, {E, U} … | cx1:15–16 ; cx1:116–117 [X0:93] | P | — | 4 of 9 nodes collapse to {ζ} (A97, Theorem C); the 5 E-nodes stay OPEN (B100); Q8. |
| B32 | OLD | "An a-priori bound on the canonical-system (de Branges) coefficient that prevents blow-up and is provable from arithmetic data at moderate p … | kf1:128–129 [X0:94] | P | — | Q1 proposes the indefinite (Pontryagin) continuation, with the negative index as the invariant. |
| B33 | OLD | "a zero-density bound, however sharp, never gives N(σ, T) = 0 (CORE's (W))" | lv1:3–4 [X0:95] | D | — | — |
| B34 | OLD | "every D-AGNOSTIC bound of the \|R\|-functional … stays at or above MVT" ; "**Not addressed by M2's obstruction (its recorded scope):** meth … | mq1:58–63 ; mq1:64–66 [X0:96] | Ph | — | P4/X4: the DFP class is closed below σ = 3/4; the remaining door is H3 (B84, B107). |
| B35 | OLD | "any off-line zero ρ = β + iγ (γ > 0) lies in region B … the de Bruijn–Newman constant gives no bound on β" | CORE:71–73 [X0:97] | R | (c) | P2 §14: a local, isolation-conditional exclusion at 1e13 (A73). The cluster case is open (B78). Q2. |
| B36 | OLD | "precision needs the prime coefficients exactly, while phase's sufficient condition needs none." | par1/gates/gate0.md:132–133 [X0:98] | P vs Ph | — | RESOLVED as a reading: precision = phase, log 2·θ* = κ√(up·down) (A95). |
| B37 | OLD | "while the ABSOLUTE route ζ needs is missing (on ζ the method gives only a Chebyshev-direction bound, PROPOSED)" | par1:114 [X0:99] | S | — | — |
| B38 | OLD | "**A sufficient input to move 39/17 is a large-values estimate, beating the mean value theorem at (9/13, 17/13), for powers of ζ's own parti …** | par1:86–87 [X0:100] | Ph | — | As B34. |
| B39 | OLD | "The only survivor, twinheterodox's inert-mass upper bound, reaches 1 - beta >= about 0.0165, 7.6-26x short of the windows" ; "the missing m … | G_CLOSE:29 ; :38 [X0:101] | D, 2s | — | — |
| B40 | OLD | "(a) a torus-wide property, which is twist-invariant (Kronecker–Hurwitz); (b) the archimedean factor alone, which is shared with DH; (c) the … | dq1/SYNTHESIS.md:27–29 [X0:102] | all | (a)(b)(c) | (a) quantified (A96); (b) DH-blindness of T1 windows stands (B98); (c) stands. |
| B41 | OLD | "The Λ_χ paper's machinery is a post-processor (R4 Lemma L0: strip contraction gives Λ ≤ 0 only from D = 0)." | dq1/SYNTHESIS.md:31 [X0:103] | S | (c) | P5 C2 escapes L0 by changing the input from a region to a log-derivative floor (A81); not RH. |
| B42 | OLD | "It escapes Kronecker–Hurwitz only through *finiteness*: a Kronecker segment of length about √T inside a torus of dimension π(√(T/2π))." | R1/memo.md:15–17 [X0:104] | Ph | (a) | P5 B: certified; what the window carries is (c) (B86). |
| B43 | OLD | "**The heat flow.** It leaves the class at every t > 0 (C1). Crystalline structure exists only at t = 0" | R2/memo.md:28–30 [X0:105] | — | (c) | Unchanged; P5 G (B89) is its heat-closed form. |
| B44 | OLD | "any quantity along the flow is ζ-specific only through its value at t = 0." | R3/memo.md:10–11 [X0:106] | — | (c) | Unchanged; S2 Knopp is the modular instance (B61). |
| B45 | OLD | "Suzuki's proof uses only that the arithmetic part of Q_W^a is a finite sum (p.6). … the construction, and its unconditional real-rootedness … | R4/memo.md:321–323 [X0:107] | P | (b) | Unchanged. |
| B46 | NEW-X0 | "So ζ alone gets no second scale from modularity." | S2/memo.md:182 [X0:108] | 2s | — | — |
| B47 | NEW-X0 | "the unitary axis Re s = 1/2 of the Laplacian corresponds to the line Re w = 1 of the L-functions in the scattering matrix" ; "it is the sec … | S4/memo.md:6 ; :238 [X0:109] | S, 2s | (b) | X3 measured the h = 1 law; family limit → Euler edge (B104). |
| B48 | NEW-X0 | "**New obstruction O2‴ (factorisation tautology, PROVED).** The whole d-family carries ζ(s) as a common **scalar** factor." | S4/memo.md:446 [X0:110] | 2s | (c) | Generalised by X3 Lemma W (B103) and S3 (ζ divides every ζ_{K_N}). |
| B49 | NEW-X0 | "**A regularising flow does not bound β (KT72); a faithful one is as hard to bound as the strip.**" | S1/memo.md:579 [X0:111] | R, D | (c) | PROVED structure behind it: δ-conservation and the growth dichotomy (B51, B52). |
| B50 | NEW-X0 | "Every zero-free source of such a lower bound is capped below the needed precision. **FAILS at level 2.**" | P1/memo.md:60 [X0:112] | P, D | — | Closed loop: removing the grafts exposes the core (B75). |

### 1b. NEW blockers B51–B112 (wave 2/3, not in X0)

| id | from | blocker (verbatim) | file:line | face | letter |
|---|---|---|---|---|---|
| B51 | S1 §N+1 | "FAILS by δ-conservation: the easy region is the blind region; t→h is lossless in δ, hence circular." | S1/memo.md:1117 | R, D | (c) |
| B52 | S1 §N+1 | "no universal factor both eases and is faithful" (growth dichotomy, bounded vs unbounded induced shift; bb R2) | S1/memo.md:1118 | D | (c) |
| B53 | S1 R1.1 | "every known real-rooted ξ-derived base is crystalline at large height (meta-obstruction M)" | S1/memo.md:1106 | S | — |
| B54 | S1 N.2 | Euler-factor operators T_p and the Bohr-lift preserver: "they insert non-real zeros or poles, and are twist-equivariant (KT74)" | S1/memo.md:1108–1109 | Ph | (a) |
| B55 | S1 §G.5 | "Global ER is EXACTLY RH (PROVED, given CH)." | S1/memo.md:1389 | D | (c) |
| B56 | S1 §G.5 | the remaining target is "a pairing mechanism: a reason, specific to the Euler product, why each negative maximum of Ξ/ξ* must be followed by a negative minimum" | S1/memo.md:1410–1411 | S | (c) |
| B57 | S1 §N+1 | "The boundary h² + 2t = D² holds only for the isolated pair." | S1/memo.md:1005 | R | — |
| B58 | REVIEW_S1 | (the Laguerre and h_c failures are positional) "It detects; it does not exclude." | REVIEW_S1.md:168 | D | — |
| B59 | S2 §10.1 | "So every Hecke-commuting multiplier flow is a ±1 prime twist: a subgroup of the Bohr torus. That is obstruction (a)." | S2/memo.md:732 | Ph | (a) |
| B60 | S2 §10.1 | (Hecke-algebra positivity) "It reaches the edge σ = 1 (dlVP) and no further." | S2/memo.md:742 | S | (b) |
| B61 | S2 §12.2 | "any property of Z_{s₀} at s₀ ≠ 0 is ζ-specific only through s₀ = 0" | S2/memo.md:1134 | — | (c) |
| B62 | S2 §12.2 | "the non-heat part is the mismatch between the cusp and the elliptic point of Γ_θ" (no primes) | S2/memo.md:1127 | S | (b) |
| B63 | S3 C3 | "The only scheme with the right module has the Bohr torus as its internal space." (rank lemma) | S3/memo.md:26 | Ph | (a) |
| B64 | S3 F.1 r2 | "every hull-averaged correlation (diffraction, n-point patch frequencies, position-averaged variances) is window-translation-invariant (PROVED)" | S3/memo.md:976 | Ph | (a) |
| B65 | S3 F.1 r4 | R2* "Needs exactly Conrad's condition = GRH(χ), not the DRH" | S3/memo.md:978 | — | (c) |
| B66 | S3 F.1 r5 | "**O-mono** (PROVED): sign-definite local quantities are decided by the PNT-in-AP main term, unconditionally." | S3/memo.md:979 | S, D | (b) |
| B67 | S3 F.1 r8 | "**O-Fourier** (PROVED): linear and L² family identities cannot see one coefficient's zeros." | S3/memo.md:982 | S | — |
| B68 | S3 C3(iii) | "A Meyer zero set, after unfolding, is AH-type" | S3/memo.md:47 | D | — |
| B69 | S4 §12.1 | "Each candidate on record fails one of the two clauses." ; "The missing piece is exactly a positivity that holds before location is known" | S4/memo.md:1032–1033 ; :1057–1058 | S | (c) |
| B70 | S4 row 6 | Herglotz obstruction: "**FAILS**: proved for every construction; the d-family is a scalar tautology" | S4/memo.md:1070 | S | — |
| B71 | S4 row 9 | completeness for all zeros: "**FAILS**: in BG's family it is tautologically RH" | S4/memo.md:1073 | S | (c) |
| B72 | S4 row 11 | multiplicity signature: "**FAILS** to separate: the excess tracks non-isotypy, not off-line zeros" | S4/memo.md:1075 | D | — |
| B73 | S4 row 14 | Krein J from the arithmetic reflection: "a genuine J is unconstructed" | S4/memo.md:1078 | S | (c) |
| B74 | REVIEW_S4 = KT75 | "If it passes (1), it sees only Re w ≥ 1: F5's Euler half-plane." | REVIEW_S4.md:65–76 | S | (b) |
| B75 | P1 §11.2 | graft-only blockers "**unblocked, then FAILS as a route**: the rows collapse to RH (degree 1) and GRH for ζ_K (degree 2)" | P1/memo.md:1395 | all | (c) |
| B76 | P1 §4 | "**FAILS**: L² blind at every α (Montgomery's O(x log x) off-diagonal)" | P1/memo.md:1400 | P | — |
| B77 | P1 §10.3 | G3₂ strong form at σ* = ½: "joint non-vanishing of ζ·L(χ_D) on vertical progressions (Li–Radziwiłł's ⅓ each is not enough)" | P1/memo.md:890 ; :872–880 | P | — |
| B78 | P2 §11 | "Cluster-proof M3 \| OPEN; obstruction = (Reach) in local form" ; "**The cluster case is open by P2's own §10.5**" | P2/memo.md:953 ; REVIEW_P2.md:110 | R | (c) |
| B79 | P2 §10.5 | "The explicit Turán constants are (c·ΔΛ/Λ)^{n} with n ~ log t terms. That forces X ≥ t^{c/η}" | P2/memo.md:926–927 | R | — |
| B80 | P2 §14 | "The losses are the absolute-value envelope for the near zeros and the ½-displacement allowance for the far zeros (CORE (Reach))" | P2/memo.md:1113–1114 | R | — |
| B81 | P3 Lemma C | "**Twist-invariance blocks every frozen model with a free archimedean frequency (Lemma C, PROVED).**" | P3/memo.md:49 | Ph | (a) |
| B82 | P3 Lemma C′ | "lattice-locked frequency: one phase direction (Lemma C′), and whole-line real-rootedness is false (CERTIFIED);" | P3/memo.md:642 | Ph | (a)/(c) |
| B83 | P3 R1 (bb) | "The regimes remain disjoint, but the separator is D-stability, not the lcm." | P3/memo.md:661 | P | (a) |
| B84 | P4 §17.0 | route B's next is "the Lindelöf-type ζ input (= PAR-1 H3 in kind, §16.5)"; the DFP class: "**Closure TC1/TC2 certified**" | P4/memo.md:1116 ; :1136 | Ph | — |
| B85 | P4 §17.0 | "No candidate, no A(σ) change, nothing RH-facing." | P4/memo.md:1139 | — | — |
| B86 | P5 B | "But the information carried is exactly the target function's own zeros plus truncation artefacts." | P5/memo.md:44 | Ph | (c) |
| B87 | P5 D | "DH's kernel is positive (COMPUTED), so the sign is DH-blind." | P5/memo.md:46 | S | (b) |
| B88 | P5 F | "A region shaped by the zero-free region is blocked by a possible Siegel zero." | P5/memo.md:48 | D | — |
| B89 | P5 G | "Every chirped class that is closed under heat either restates t ≥ Λ (c) or contains DH (b)." | P5/memo.md:49 | — | (b)/(c) |
| B90 | P5 E | "Injecting a second scale through ζ·L(·, χ_m) makes both landing bounds ≍ log log m / log m." | P5/memo.md:47 | 2s | — |
| B91 | X1 O-X1.1 | "The margin to protect is λ*(1.15) ~ 10⁻⁴³." ; "Zhu §15 (3) records that hard cuts in Legendre order leave O(1) prime-shift coupling." | X1/memo.md:471 ; :473 | P | — |
| B92 | X1 O-X1.3 | "So WW-1's no-induction verdict stands. The exchange law is now "zeros to T_op(L), digits to −log λ*(L)/2"." | X1/memo.md:516 | P, R | — |
| B93 | X1 §8 | "KT-SYN item 3, "without the zeros", FAILS." ; "Any certificate here is banking" | X1/memo.md:528 ; REVIEW_X1.md:50 | R | (c) |
| B94 | X1 §8 | zero-free DH rung at 1.75: "The margin there is ~10⁻¹⁶⁰ (law), so it needs ~5·10⁴ modes at ~200 digits." | X1/memo.md:551 | P | (b) |
| B95 | X1 §1b | Gröchenig needs a global gap: "ζ's zero set fails that for every L > 0.111" | X1/memo.md:125 | — | — |
| B96 | X1 §0 | gap step: "KERNEL sign points alone do NOT certify it" | X1/memo.md:106 | — | — |
| B97 | X1 §13.2, §9 | "Arb's bessel_j at large argument (x = Lγ ~ 3000) loses about 220 digits at 1024 bits" ; "Telperion `psd` cannot take a matrix this size through argv." | X1/memo.md:770–771 ; :580 | cert | — |
| B98 | X2 §0 | ζ-pin: "It escapes (a), but it is DH-blind at T1, which is face (b): AC7." | X2/memo.md:79 | Ph | (b) |
| B99 | X2 §3.3 | "**(c) What a sharper margin buys. FAILS at level 2.** Every perturbative transfer of positivity to ζ has radius O(margin)." | X2/memo.md:81–82 | P | (c) |
| B100 | X2 §4.4 | "The five E-nodes stay undetermined." | X2/memo.md:92 ; :1298 | P | — |
| B101 | X2 row 15 | AC1 detection law c₀/y: "**REVISED**: onset is height and frame margin; y is weak" | X2/memo.md:1299 | R | — |
| B102 | X3 §0 | "So the mechanism fails F6, and its only ζ-specific input is h = 1." | X3/memo.md:55 | S | (b) |
| B103 | X3 §0 | "**Scalar ζ, a long empty window and class number one are one condition for GL₁ data. In degree n the window is at most polylogarithmic in the conductor.**" | X3/memo.md:88–89 | 2s | — |
| B104 | X3 §4.2 | "as d → ∞ through class-number-one or isotypic families, the contractive region does **not** cover any fixed box of ζ's strip" | X3/memo.md:461–462 | 2s, R | — |
| B105 | X3 §0 | M4: "S4's identity (re-checked) gives \|M_θ − M\| ≤ 1 turn for every θ" | X3/memo.md:90 | D | (c) |
| B106 | X4 §0 | "**(i) The window floor (PROVED).** … Any window-integral argument whose bound contains the main term J·T₀ is blind to every large-value set that meets each window, unless T₀ ≤ T^η V⁴ (Lemma S1)." | X4/memo.md:63–66 | Ph | — |
| B107 | X4 §0 | "**Round 2 (§1.7(b)): BARRIER (= subconvexity 13/84 → 9/68).**" | X4/memo.md:90–91 | Ph | — |
| B108 | X4 §0 | "**M6 verdict: blocked at every fixed L by a PROVED window-blindness lemma (Lemma W-B).**" ; "a Weil form at support L **identical to ζ's**" | X4/memo.md:96 ; :102 | P | — |
| B109 | X4 §0 | "That is a 1 : 481 cancellation, and **the graft part is NEGATIVE** at ζ's minimiser." | X4/memo.md:110 | P | — |
| B110 | LEAN | "Needs a verified digamma enclosure and a kernel replay of the Arb step list" ; "(no psd emitter)" | LEAN/REPORT.md:189 ; :220 | cert | — |
| B111 | lead audit | "Synthesis caveat: a Telperion prove certificate = the emitted statement, read it." ; "bb's split of the 116 PROVED: ~23 content-free" | DIVE_LOG.md:80 ; :152 | cert | — |
| B112 | Telperion | "TELPERION BACKLOG: psd should read its matrix from a file" ; IntervalGramInertia: "Only the REAL-SYMMETRIC case is certified here" and "a definite box is ``psd_form``'s job" | DIVE_LOG.md:92 ; emit_interval_gram_inertia.py:55, :69 | cert | — |

---

## 2. ASSETS

Status as the source labels it: PROVED / CERTIFIED (Arb or Telperion; with the trust class) / KERNEL (Lean) / CITED-READ / COMPUTED.
"bb" = AI-reviewed by bb in the named REVIEW file.

### 2a. X0's assets A01–A48, with their status now

| id | status | asset (verbatim, X0) | source status | file:line [X0 row] | wave 2/3 update |
|---|---|---|---|---|---|
| A01 | OLD | "Lambda <= 9/32 (PR #662, independently audited) stands as the team's formal output." | KERNEL (QRH input external, replayed) | gates/gate0.md:78; SYNTHESIS v5:39–43 [X0:123] | — |
| A02 | OLD | "`Hodge1.weil_positivity_poleFree2_window5493`: positivity on PoleFree2 for every L <= 5493/10000." ; window45 "L <= 9/20" | KERNEL (#710) | hodge1:141 ; hodge1:97–98 [X0:124] | Still the best KERNEL-checked window. The best certified full-class window (Arb trust class, banking) is now A85 at L = 1.15. |
| A03 | OLD | "The strip bound \|Q2(g)\| <= \|\|g 1_strips\|\|^2 (PROVED, also for complex g, L < log 2; C confirmed it)" ; "Every fake input … breaks (S) … | PROVED | hodge1:16 ; :25–26 [X0:125] | — |
| A04 | OLD | "The prime part's operator norm is exactly √2·log 2/2 on the one-prime window (PROVED)." | PROVED | ww1:78–79 [X0:126] | — |
| A05 | OLD | "λ_min(L) ≤ W(h_L)/‖Φ_L‖² unconditionally (PROVED modulo admissibility of Φ and h_L), at most 16π⁴e^{9L}e^{−2πe^{2L}}" | PROVED-sketch | ww1:82–83 [X0:127] | Consistent with certified λ* brackets (A85, A86); Q5. |
| A06 | OLD | "Where each fake breaks (W1; 27 CERTIFIED negative Rayleigh quotients, upper bounds on the crossing). TW 0.358, EPQ2 0.4139, G's … Gdiv … 0. … | CERTIFIED (W1; 26 of 27 not re-run) | ww1:71–74 [X0:128] | Used as X1's controls (H refused and certified negative, A90). |
| A07 | OLD | "a "positive" value is trustworthy against a zero at height γ only if the basis size N ≳ γL." | COMPUTED | ww1:76 [X0:129] | — |
| A08 | OLD | "**Theorem T1** … in ζ's frame it collapses onto log 2: log 2 + [−1.19e−4, +6.5e−6] at 2L = 1.07" | CERTIFIED (both ends, bb) | cx1:95–97 [X0:130] | — |
| A09 | OLD | "(∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, with equality iff RH: no finite perturbation of ζ's prime weights is positive on every window." | PROVED-sketch (mod W3.2 admissibility; not ζ-specific) | cx1:126–128 [X0:131] | Hermitian analogue PROPOSED by X2 (A93); Θ_∞ = {0} is RH. |
| A10 | OLD | "PROVED: v_edge² ≤ λ_min/ε (F1); dε_n/dt = −ã^T Σ ã with ‖ã‖² ≤ ε/λ_min" ; "POS(L) ⇔ the chain exists to type L (Suzuki 2206.03682 Thm 1.3 … … | PROVED ; CITED-READ | kf1:89–90 ; kf1:80–81 [X0:132] | Q1: the chain's blow-up = the first L with κ(L) ≥ 1. |
| A11 | OLD | "Over Z a one-sided bound already reaches zeros for ζ by Landau's theorem" | RECORD (bb's N4) | ff1:96–97 [X0:133] | — |
| A12 | OLD | "For y = c·log x with c < 1, the interior-point count grows like e^{(H(c)+o(1)) log x / log log x}: a count in FF-1's window, proved without … | PROVED | qc1:103–105 [X0:134] | — |
| A13 | OLD | "**Twist invariance (PROVED).**" ; "**Heat coupling.** It is a rank-one Curie-Weiss ferromagnetic coupling along the Kronecker direction (PR … | PROVED | ly1:18 ; ly1:21 [X0:135] | — |
| A14 | OLD | "ζ's specialness is a property of the line, not of the torus." ; "Possible small theorem … RH for the holomorphic Euler model E_X + X·E_X(1− … | RECORD | ly1:28 ; ly1:34–35 [X0:136] | — |
| A15 | OLD | "the ghost graphs Γ_m, Γ_n meet with length (1 + min v_p) log p when n/m = p^{±k} … The Δ-row is EXACTLY Λ(n)n^{-1/2}: a DERIVED prime side. … | PROVED via Dwork + COMPUTED ; RECORD | twoleg:41–43 ; twoleg:22 [X0:137] | — |
| A16 | OLD | "χ(nΘ + D) is computable from Λ(n) and Γ_R without zeros. Its power sums match the 60-zero sums to 1e-39." | COMPUTED | scale1:18–19 [X0:138] | — |
| A17 | OLD | "**Density: PROVED.** N(σ,T) = o(T) for every σ > 1/2" | PROVED (classical) | wall1:13 [X0:139] | — |
| A18 | OLD | "Best frontal target: N(σ,T) ≪ T^ε for all σ > 3/4 … "Finitely many off-line zeros" does not collapse to RH by any known route." | RECORD | wall2:27 [X0:140] | — |
| A19 | OLD | "**Lemma G1 (PROVED, bb-checked):** any single-prime graft with non-negative weights and an off-line zero forces an infinite pole row" | PROVED | wall6:38–40; dictionary.md:513–547 [X0:141] | Extended: G2, G3 + Lemma F, P7.1, Theorem C (A68, A97). |
| A20 | OLD | "The hole in the on-line zero sequence IS the Turing deficit N − S = 2 × #off-line pairs" ; DH to 2000 "deficit 168 = 2×84" | CERTIFIED (ARB) | wall6:48–51 [X0:142] | Q1: an integer off-line count of the same kind as κ(L). |
| A21 | OLD | "**The degree-1 calibration set is empty by theorem, not by our failure to build a fake.**" | PROVED (KP, CITED-SECOND) | wall7:38 [X0:143] | — |
| A22 | OLD | Conrey–Iwaniec: "it trades TWO scales, the conductor q against the height T … VERIFIED" | CITED-READ (bb page images) | wall7:74–83 [X0:144] | — |
| A23 | OLD | "Lehmer pairs give LOWER bounds on Λ (… 7005 pair ⇒ Λ ≥ −7.1e−4, COMPUTED, bb recomputed)" ; first 10⁵ zeros "FLINT balls" | COMPUTED | wall7:86–87 ; :94–95 [X0:145] | — |
| A24 | OLD | "Zeros on the line to height 11 000 (AND_ladder_h11000_kernel, #748)" | KERNEL | SYNTHESIS v5:46 [X0:146] | Load-bearing for A85–A86 (banking). |
| A25 | OLD | "all 20000 zeros with g_a < t ≤ g_b … are simple and on the critical line" ; "Combined with Platt–Trudgian (CITED): RH holds up to height g_ … | CERTIFIED, REPRODUCED by bb | ce1:62–64 ; ce1:71–72 [X0:147] | — |
| A26 | OLD | "(R) LV(σ, τ) ≤ max(2 − 2σ, 3 − 4σ + τ/2) for σ > 3/4, τ ∈ [1, 3]" ; 39/17 "VERIFIED … kernel-checked, not refereed" | KERNEL (external, replayed) | lv1:40–41 ; lv1:10–11 [X0:148] | — |
| A27 | OLD | "**The quasicrystal branch is empty (M1, PROVED).** Every MVT-size large-value set in the window has additive energy at the random floor" | PROVED | mq1:54–57 [X0:149] | — |
| A28 | OLD | "CERTIFIED failures in the class {c ≥ 0.997Λ} at L = 1/2, where ζ is PROVED positive (KWin2)" | CERTIFIED (bb re-certified 9 witnesses) | par1:65–67 [X0:150] | — |
| A29 | OLD | "sup_{τ≥2} LV_ζ(9/13, τ)/τ = 12/17 (Ingham) is attained only at τ = 34/13 … **H2:** a power saving over MVT for squares of ζ's partial sums … | PROVED (bb PASS, computation verified) | par1:90–96 [X0:151] | — |
| A30 | OLD | "A Frobenius route to parity-breaking over Z exists, and it is RELATIVE." (Banks 2610.15483 Lemma 6.1; Green 2610.00311 Lemma 5.1) | CITED-READ (unrefereed preprints) | par1/C/addendum_siegel.md:171–175 [X0:152] | — |
| A31 | OLD | "The principal-form Z_Q equals 2(M + E) with \|E\| <= e^{-pi sqrt q}. So its real zero is sigma*(q) + O(1e-12)" ; "sigma*(q) is certified fo … | CERTIFIED (Arb) | G_CLOSE:35–37 ; :28 [X0:153] | — |
| A32 | OLD | "**Kronecker–Hurwitz lemma** (bb, PROVED; lead re-checked). … **Numbered KT74**" | PROVED | dq1/SYNTHESIS.md:35–36 [X0:154] | — |
| A33 | OLD | "Λ(cos z + a cos 2z) = max(0, (1/3) log(1/\|a\|))" | PROVED | REVIEW_PLAN_DQ1.md:91 [X0:155] | ERRATUM of record: Λ(cos z + a cos 2z) = ⅓ log(1/\|a\|) for every a ≠ 0; the max(0, ·) was wrong (REVIEW_DQ1_DIVE §7; dq1/SYNTHESIS.md:46). |
| A34 | OLD | L2 "the zeros of G with σ ∈ [½+ε, A] are, up to o(1), the zeros of D there" ; C4 "**FALSE**" at the Spira pair and the 7005 Lehmer pair; C4′ … | PROVED-here sketch ; COMPUTED | R1/memo.md:83–85 ; :274–283 [X0:156] | — |
| A35 | OLD | "**(d) Quantified damping.** … damped relative to t = 0 by the factor b_n^t · n^{−(t/2)Re α(s)}" (numerics match to 0.2%) | PROVED here (unreviewed) ; COMPUTED | R2/memo.md:174–175 ; :218–222 [X0:157] | — |
| A36 | OLD | "**Cone preservation.** … a(·, t₀) ≥ 0 implies a(·, t) ≥ 0 for all t ≥ t₀." ; C2 "Λ_χ ≤ (√5 + o(1)) log log m / log m unconditionally" (CONJ … | PROVED here ; CONJECTURED | R3/memo.md:97–98 ; :143–144 [X0:158] | C2 is now PROVED for m ≥ 1e8 (A81). |
| A37 | OLD | Suzuki 2606.09096 Thm 1.5: "for every a and every λ < λ_a, W(a,θ;z) is entire and **all its zeros are real, unconditionally**" | CITED-READ (R4) | R4/memo.md:73–74 [X0:159] | — |
| A38 | NEW-X0 | "With it, D = 3/8 and **h_*(ζ) ≤ 3/8**" (cosh flow) ; "DH's zero (D = 0.3085) is absorbed at h_c ∈ (0.29, 0.30]" | PROVED (Lemma S) ; Arb-CERTIFIED | S1/memo.md:526 ; :553 [X0:160] | — |
| A39 | NEW-X0 | "Φ = x^{5/4}(2xψ″ + 3ψ′): the additive heat equation is used up in building Φ" ; the 2/5-geodesic self-dual fake, off-line from height 6.6 | DERIVED ; COMPUTED | S2/memo.md:262 ; K1 :198–231 [X0:161] | — |
| A40 | NEW-X0 | "ζ sits in the intersection, which is Hecke theory." | DERIVED (synthesis line) | S2/memo.md:412 [X0:162] | — |
| A41 | NEW-X0 | **Lemma E** "If Ξ is entire of order 1, real on ℝ, and satisfies Ξ(w) = Ξ(1−w), then \|Ξ(2−w)/Ξ(w)\| < 1 on Re w > 1 holds if and only if Ξ … | PROVED (unconditional for ζ) | S4/memo.md:67–72 [X0:163] | Numbered KT75 (user-approved; REVIEW_S4.md:65–76). bb fix: only the "if" direction is unconditional; "only if" needs non-degeneracy (S4/memo.md:1191–1192). |
| A42 | NEW-X0 | BG: "θE_s = (√d_k/2)^s ζ_k(s)/ζ(2s)" ; "Lax–Phillips cut-off Laplacian: a^s + c_s a^{1−s} = 0 only for s ∈ ½ + iℝ or [0, 1] (p.3)" | CITED-READ (S4, BG 2002.07929 pp.3, 6) | S4/memo.md:53 (L6 row) [X0:164] | — |
| A43 | NEW-X0 | Arb winding: "ζ (SL₂(ℤ)) … **0** … no off-line resonance up to height 80 in w" ; DH 1, fake ξ·Q 1 | TELPERION arb_winding (CERTIFIED) | S4/memo.md:334–340 [X0:165] | — |
| A44 | NEW-X0 | "With a Gaussian window the model-set zeta F of ℚ(√5) has a functional equation s ↔ 1 − s (PROVED; COMPUTED), real coefficients and the full … | PROVED ; COMPUTED | S3/memo.md:38–39 [X0:166] | — |
| A45 | NEW-X0 | "**no fake can have positive Bragg atoms, a Γ-functional equation, finitely many poles and an off-line zero.**" (Lemma G3, degree 1, in Ragh … | PROVED modulo the tie GAP | P1/memo.md:48 [X0:167] | UPGRADED: weak form PROVED with Lemma F; strong form PROVED in degree 1 by X2 Theorem C (finite order) (A97). |
| A46 | NEW-X0 | "So **RH ⇔ Σ_{n≤y} Λ(n)/√n ≥ 2√y − C(log y)^N for all y.**" (one-sided, Landau) | PROVED (classical in spirit) | P1/memo.md:373 [X0:168] | — |
| A47 | NEW-X0 | "on TTY's Lemma 39 route, Ingham's A(σ) for σ ∈ (1/2, 7/10] is pinned at τ = 4 − 2σ. The bound beats Ingham as soon as ζ's large values on t … | PROVED from cited lemmas, COMPUTED ; DFP CITED-READ, unrefereed | P4/memo.md:83–89 [X0:169] | Route B closed below 3/4 for the DFP class; door = H3 (B84). |
| A48 | NEW-X0 | "ζ's sections have 10 off-line zeros in 14 windows; its Liouville and random twists have 119 and 133. … On DH all 7 counted zeros are DH's g … | Arb-CERTIFIED counts (`kh_window`) | P5/memo.md:44 [X0:170] | Certified; the content is (c) (B86). |

### 2b. NEW assets A49–A114 (wave 2/3, not in X0)

| id | from | asset (verbatim) | status | file:line |
|---|---|---|---|---|
| A49 | S1 Lemma F | "h_* = sup β − ½ exactly; also for any ξ(s + g(s))" (for general g only (⇒) is claimed, bb R1) | PROVED (bb PASS) | S1/memo.md:1113 ; :1491–1492 |
| A50 | S1 Lemma H′ | "Lemma H′: pairs leave at negative local MAXIMA of ξ/ξ* and return at negative local MINIMA; ER: P(X) = M(X)" | PROVED (ledger under CH) | S1/memo.md:1124 |
| A51 | S1 §G | "ζ obeys the "Pólya-point law" (no collisions; \|N_Ξ − N_ξ*\| ≤ 1) through height 10⁴" ; "no count-type excursion of ζ's Pólya homotopy on [10⁴, 15620.8] ∪ [19000, 23143.8]" | COMPUTED (float) | S1/memo.md:1406 ; :1480 |
| A52 | S1 §G.3–4 | "DH 0→1 on t ∈ (0.80, 0.85], EP5 0→1 on (0.68, 0.72]" (certified departures; each lands on the fake's off-line zero) | CERT (Bessel-K ξ*) | S1/memo.md:1126 |
| A53 | S1 Liu–Mao | "DH has L₁ < 0 at all 11 grid points of [85.45, 85.95]; ξ has L₁ > 0 on [85, 88]" | CERT (pointwise) | S1/memo.md:1123 |
| A54 | S2 §10.1 | Hecke separator H-M: "**Outcome: WORKS as a separator.**" (ζ, L(χ₅), Δ defect 0; every fake class > 0) | COMPUTED; "a characterisation … not a sign" | S2/memo.md:724–725 |
| A55 | S2 Lemma CI | "So "conductor-1 reversing involution" EXCLUDES the 2/5 function and every c ≥ 2 elliptic-geodesic fake, and keeps exactly Riemann's line." | DERIVED (bb PASS) | S2/memo.md:823–824 |
| A56 | S2 §12 | "𝒦_{s₀} is NOT an LP-preserver. The Knopp family is not a de Bruijn-type flow." Kept as the closest fake (RH-true to 110–115) | COMPUTED | S2/memo.md:1109 ; :1140–1145 |
| A57 | S2 zoo | "2/5 geodesic (off-line 0.861+19.669i, 0.750+39.636i; …), EP5 (52.743, 58.508), Leech (3 zeros, 5.4–6.3 off centre; Deligne via Xiong)" | CERT (Arb winding) | S2/memo.md:1171 |
| A58 | S2 §7.1 | the GK-shift lemma: "**Level 3: why the edge, in the modular language (DERIVED, the GK-shift lemma).**" | DERIVED | S2/memo.md:481 |
| A59 | S3 Z1 | "So **all 42 are on Re s = ½ and simple; there are 0 off-line zeros in the strip for 1 < t < 100.**" (+ 8 zeros in the Re ≈ 4.09 row) | CERT (Arb; hand tails reviewed by bb) | S3/memo.md:1069–1072 |
| A60 | S3 Z2 | "Exactly one zero in [0.55, 0.65] × [51.4, 51.53] (float **0.589688156 + 51.464492939i**)" (ray-class mod-7 window fake, no hand tails) | CERT (pure Arb) | S3/memo.md:1096 |
| A61 | S3 §N+1 | "Graded real form: convergence at real w > θ ⇔ QGRH(θ) (PROVED, Kronecker's lemma; probably classical)" | PROVED | S3/memo.md:978 |
| A62 | S3 C1 | "model-set zeta decomposes exactly over the angular Hecke Grössencharacter family {L(s, λ_m)}" | PROVED; COMPUTED | S3/memo.md:36 |
| A63 | S3 F.1 r3 | κ-ladder: "c_κ ∈ C(H) ⇔ κ > k + 1" | PROVED | S3/memo.md:977 |
| A64 | S4 row 5 | "**WORKS** for calibration: EP5 has 3 off-line zeros, both isotypic components 0" | CERT (Telperion winding) | S4/memo.md:1069 |
| A65 | S4 row 7 | "every on-line zero of every θE is an eigenvalue for infinitely many a (PROVED; EP5 too, so RH-blind)" | PROVED | S4/memo.md:1071 |
| A66 | S4 row 10 | "identity arg φ_θ − arg φ = −2 arg H₋ (PROVED)" | PROVED | S4/memo.md:1074 |
| A67 | S4 row 3 | Maass–Selberg Gram: "rev-1 sign artifact withdrawn by certificate (9/9 PD)" | CERT (Arb LDL, 1600 bits) | S4/memo.md:1067 |
| A68 | P1 | "Lemma G3, with Lemma F (Fejér) for ties \| **PROVED (weak form)**" ; "**Theorem P7.1** (positivity replaces twist control) \| … **PROVED**" ; G2, G3₂ weak | PROVED (bb REVIEW_P1) | P1/memo.md:1390–1394 |
| A69 | P1 §12.3 | "**D-arith is FALSE over F₃[T]** (θ = 0, real planted zero at Re s = 0.631; PROVED, exact check T9)" | PROVED | P1/memo.md:1409 |
| A70 | P2 Thm M | "**Theorem M (the main new tool).** This is an exact, unconditional formula for the LINE-level first-order Hermite–Biehler margin" | PROVED (bb) | P2/memo.md:27–28 |
| A71 | P2 Lemma D | "Lemma D: positivity–approximation dichotomy \| PROVED (Bochner)" | PROVED (bb) | P2/memo.md:941 |
| A72 | P2 §9.3 | "Arb slice-positivity certificates at 10¹³ (X ≤ 10⁷) and 10²⁰ \| CERTIFIED (Arb)" | CERT | P2/memo.md:949 |
| A73 | P2 §14 | "**Certificate (CERTIFIED, Arb; Telperion trust class, not Lean).** m_{10⁷}(t) > 0 for all t ∈ [10¹³, 10¹³ + 1000]." ; no zero with γ₀ ∈ [T₀ + 50, T₀ + 950], β₀ − ½ ≥ **0.4347** and Iso(γ₀; 0, 1000) | CERT + PROVED (bb REVIEW_P2_S14 PASS) | P2/memo.md:1077 ; :1086–1092 |
| A74 | P2 §9.2 | "Detection law η·log X_onset ∈ [1.00, 1.43] (DH) \| COMPUTED" | COMPUTED | P2/memo.md:948 |
| A75 | P2 §9.1 | "Near-sharpness of the RH bound for X ≥ T (gap 2.7–6%) \| COMPUTED" | COMPUTED | P2/memo.md:946 |
| A76 | X1 §3b | "P2's Cesàro margin m_X(t) is this memo's Weil form restricted to the modulated boxes" (box within 6% of the worst g) | PROVED dictionary; COMPUTED | X1/memo.md:127–130 |
| A77 | P3 Thm A′ | "Then the frozen Hardy form D(s) + ηQ^{−it}D̄(1−s) is the line restriction of a KS stable pair whenever **max(supp) < Q**" | PROVED; CERT instance | P3/memo.md:35–41 |
| A78 | P3 Lemma D | "Truncated Euler products with prime content y ≤ (log N)^{2−ε} are D-stable once N is large" | PROVED | P3/memo.md:43 |
| A79 | P3 R2 | B1(150) "has the off-line pair s = 1/2 ± 0.068669366 + 774.968775i" | CERT (Arb winding) | P3/memo.md:670 |
| A80 | P4 §17 | "PROVED and new on the record: Lemma A1 (J-floor), Lemma A2, Lemma C1/C2/C3 (Farey cut-norm), Lemma E (energy hierarchy) …" | PROVED (bb REVIEW_P4) | P4/memo.md:1140–1142 |
| A81 | P5 C2 | "**FINAL (2026-10-31): Theorem C2 is COMPLETE in the Arb trust class.**" ; "**Λ_χ ≤ T(L) + b/2.**" (χ real primitive, m ≥ 10⁸; < 9/32 ∀ m ≥ 10⁸) | Arb + AI proofs (bb, 4 reviews); "< 9/32" is a Lean theorem | P5/memo.md:37–39 ; :1367 |
| A82 | P5 §A.12 | Confinement P2′ (Lemma Z′), "61 440 boxes, 0 failed" | PROVED; Arb constants | P5/memo.md:1404 |
| A83 | P5 §A.11 | G1 Arb box certifier: "440 993 certified leaves, 0 failures" | CERT (bb REVIEW_P5_A11) | P5/memo.md:1400 |
| A84 | P5 C | "Λ(cos √2z + a cos z) = log\|a\| for every a ≠ 0" (upper bound PROVED) | PROVED | P5/memo.md:45 |
| A85 | X1 R2 | "**Q(g) ≥ 1.4125·10⁻⁴³‖g‖² for every complex g ∈ C_c^∞(−1.15, 1.15).**" ; "λ*(1.15) ≤ 4.8118e−43" | CERT (Arb; KERNEL RH to 11 000 + FLINT; banking; bb reproduced) | X1/memo.md:31 ; :24 |
| A86 | X1 R0/R1/pilot | "**3.7558e−35 ≤ λ*(17/16) ≤ 7.5211e−35**" ; "Q(g) ≥ 4.2169·10⁻³⁰‖g‖²" at L = 1.0 ; R0 L = 0.8 "Q ≥ 1.1220e−17‖g‖²" | CERT (as A85) | X1/memo.md:42 ; :50 ; :39 |
| A87 | X1 §3, §13.1 | the high band "bounded below by ∫\|ĝ₁\|²(Ω − λ_max(P_{L′}))" ; T_op rigorous: 78.1 (1.15), 453.2 (1.4939), 2444.7 (1.75), 1.875e4 (2.0) | PROVED + ARB Schur (Liu's lever, smooth split) | X1/memo.md:70–73 ; :730–742 ; :812 |
| A88 | X1 §2 | "At L = 1.15 the total tail is η ≤ 7.8·10⁻⁶⁰‖g‖²" | PROVED; ARB | X1/memo.md:18 |
| A89 | X1 §13.2 | ζ on V_192 at L = 1.75: "**Q(g) ≥ 1.0·10⁻¹⁰¹‖g‖² (even sector), ≥ 1.0·10⁻⁹⁷‖g‖² (odd sector)**", against DH ≤ −2.2e−23 / −7.2e−21 on the same class | CERT (FLINT RH to 74 920; banking) | X1/memo.md:760 ; :767 |
| A90 | X1 §16.3 | "ζ passes, H is refused, and H is certified negative at L = 1.15 at −0.311100 (geometric side)" | CERT | X1/memo.md:33–34 |
| A91 | X1 F2 | input verifier: bypassing it "would "certify" 1.68e−10 … So **input integrity is load-bearing**" | CERT control | X1/memo.md:44–45 |
| A92 | X1 §6 | "FLINT: max gap on [651, 2·10⁴] ≤ 2.5949 < π/L = 2.7318." | FLINT | X1/memo.md:105 |
| A93 | X2 §14.4 | "**3.4499999e-5 ≤ θ*(2L = 1.07) ≤ 3.6785e-5,   1.3199999e-5 ≤ θ*(2L = 1.0986) ≤ 1.4465e-5**" | CERT full class (bb REVIEW_X2_FINAL) | X2/memo.md:1582 |
| A94 | X2 §2.3 | "θ* = √(λ_even·λ_odd)/\|d\| to 0.2%" ; "θ* ≈ 250·λ_min" | COMPUTED inside a PROVED sandwich (Lemmas T1, T2) | X2/memo.md:57–59 |
| A95 | X2 §2.4 | "**log 2 · θ* = κ·√(up·down)**" ; "The admissible set K_L of complex c(2) is convex (PROVED)" | PROVED (convexity); COMPUTED (κ) | X2/memo.md:61–63 |
| A96 | X2 §3.1 | "**(a) Quantitative KT74, PROVED + CERTIFIED.**" (barred past 2L₀ = 0.7268; Liouville PD at 0.7188, not at 0.7268) | PROVED + CERT | X2/memo.md:72–74 |
| A97 | X2 §4.2 | "**Theorem C (PROVED from Raghunathan Thm 5.1(1)+(2), CITED-READ; bb: HOLDS, REVIEW_X2).**" (degree 1: EP + Λ ≥ 0 + Γ-FE + finitely many poles + finite order ⇒ F = ζ) | PROVED; "vacuous as a mechanism" (REVIEW_X2.md:33) | X2/memo.md:85–91 |
| A98 | X2 §2, §13.1 | Lemma T1 "θ* ≥ 2 arcsin(λ_min/(2√2 log 2))" ; "β₀ = 7/4 (admissible, PROVED) + the Rodrigues tail bound (PROVED)" | PROVED | X2/memo.md:67–69 ; :1290 |
| A99 | X2 §3.2 | ζ-pin: arc half-width ≤ 3.68e-5 in ζ's frame; "L(χ₅) 0.4934 (certified bracket [0.490, 0.497])"; DH, Gdiv, H whole circle (float) | CERT (ζ, χ₅); COMPUTED (others) | X2/memo.md:75–78 |
| A100 | X3 A1 | "\|Λ_K − CT\| < \|CT\| is CERTIFIED on the boundary of [0.52, 3/2] × [1/10, 35.5]" ⇒ Rouché, zero-free through the mechanism | CERT (Arb, Bessel-free; bb) | X3/memo.md:59–61 |
| A101 | X3 §3.1 | "ζ(s)L(s, χ_{−163}) has no zero in [0.505, 3/2] × [1, 36] ∪ [0.52, 3/2] × [1/10, 36], and all 38 zeros in [0.4, 0.6] × [1, 36] are simple and on the line" | CERT | X3/memo.md:57–58 |
| A102 | X3 U1 | "**PROVED (U1):** for y > 4πe^{−γ} = 7.0555 the constant term has a real zero in (½, 1)" | PROVED (bb upgrade) | X3/memo.md:67–68 |
| A103 | X3 Lemma W | "**Lemma W (corrected, PROVED):** for deg π = n ≥ 2, an empty window [2, X] … forces π to be ramified at every p ≤ X^{1/n}" | PROVED | X3/memo.md:83–84 |
| A104 | X3 N5 | "**Upper bound for the proxy (N5, bb; PROVED).**" S_σ(d) ≤ ζ_K(σ)/ζ(2σ) − 1 | PROVED | X3/memo.md:392–394 |
| A105 | X4 §0 | "**Anti-combination (PROVED, an identity).** At T₀ = V⁴ the spectral cutoff K = T/T₀ equals DFP's Atkinson length N = T/V⁴" ; Lemma S1, S2 | PROVED (bb) | X4/memo.md:81–82 ; :63–69 |
| A106 | X4 AMP | "Any J-uniform amplified Ivić–Motohashi bound strong enough for M5 implies μ(½) ≤ (1 + 8v)/12 = 9/68 < 13/84" | PROVED (exact algebra; T9) | X4/memo.md:90–91 |
| A107 | X4 W-B | the W-B family F = ζ·R(2^{−s}): Λ_F ≥ 0, ζ's FE, no off-line zeros beyond ζ's, infinitely many poles (Li–Radziwiłł Thm 4), "a Weil form at support L **identical to ζ's**" | PROVED (bb, with R2/R3 fixes) | X4/memo.md:96–104 ; :494 |
| A108 | X4 §2.1 | (S) at L = 0.45: m = 2.6341e−5; A = +1.26659e−2; P = −1.26395e−2 | COMPUTED (bb reproduced) | X4/memo.md:106–110 |
| A109 | LEAN | "Combined totals over 13 memos: PROVED 116" (standard axioms; ~23 content-free, B111) | KERNEL (bb: FAITHFUL) | LEAN/REPORT.md:325 |
| A110 | LEAN | "TS3 is proved, not just stated." (Λ for χ₅ FE unconditional, incl. rootNumber χ₅ = 1) | KERNEL | LEAN/REPORT.md:34 |
| A111 | LEAN | "C2bound_lt_9_32 PROVED analytically for all m ≥ 1e8 … so it needs NO Arb input" | KERNEL | DIVE_LOG.md:149 ; LEAN/REPORT.md:308 |
| A112 | Telperion | "Interval-Gram-inertia emitter -- kernel-certified inertia (posIndex, defect) of EVERY Hermitian matrix inside a rational interval box" (real-symmetric only; island v4.32.0; refuses definite boxes) | CITED-READ (source docstring) | emit_interval_gram_inertia.py:1–2, :55, :69 |
| A113 | Telperion | "Positive-definite quadratic-form emitter — a deterministic, cvxpy-free PSD certificate via exact rational LDLᵀ congruence" | CITED-READ (source docstring) | emit_psd_form.py:1–2 |
| A114 | Telperion | winding_box_zero over arb_winding's "segment-enclosure argument principle"; "**This is an Arb-trust-class kind, NOT a kernel theorem**" | CITED-READ (source docstring) | emit_winding_box_zero.py:8–9, :20 |

(Telperion files are under src/telperion/, commit 49f930b, md5 in §0b.)

---

## 3. Second-order combinations (a NEW asset meeting a NEW or OLD blocker)

Each entry gives: **(A)** the pair; **(B)** the exact combined mechanism; **(C)** letters (a)/(b)/(c) and SYN-1 faces; **(D)** what is new
against X0's M1–M12 and the closed memos; **(E)** the cheapest first attempt and its cost (ESTIMATE unless measured); **(F)** the Y1–Y4
link. Ranked in §6.

### Q1. The Weil index κ(L): one integer for the location-free, cluster and precision obstructions (S + R + P)

**(A)** Assets A87 (X1's operator high band, Ω − λ_max(P_{L′}) ≥ 0 above T_op, prime side only), A85/A86/A89/A90 (certified full-class and
class-restricted Weil forms; DH and H certified negative on fixed classes), A112 (Telperion IntervalGramInertia: kernel-certified
signature of every symmetric matrix in a rational box) × blockers B69 (location-free vs positivity), B78/B57/B101 (the cluster clause;
"isolated pair only"; c₀/y fails), B32 (OLD: KF-1 needs an a-priori bound preventing the canonical-system blow-up), B92 (no inductive
step).

**(B) Mechanism. Lemma K (PROVED here, elementary).** Fix L > 0. For complex g ∈ C_c^∞(−L, L) put ĝ(z) = ∫ g(x)e^{izx}dx. Then
|ĝ(z)| ≤ ‖g^{(k)}‖₁ e^{L|Im z|}|z|^{−k} for every k (k integrations by parts). Write the Weil form as its zero side,
W_L(g) := Σ_ρ ĝ(γ_ρ)·conj ĝ(conj γ_ρ), with ρ = ½ + iγ_ρ over the nontrivial zeros counted with multiplicity. The sum converges
absolutely, since |Im γ_ρ| < ½ and N(T) ≪ T log T (Trudgian, CITED-READ by X1, X1/memo.md:150). By the explicit formula, W_L(g)
equals the pole + archimedean − prime expression (X1's normalisation at X1/memo.md:176–183; the constant does not matter here). So
W_L is computable from Λ(n), n < e^{2L}, without any zero. Define the **Weil index** κ(L) := sup{dim_ℂ V : V ⊂ C_c^∞(−L, L) finite-
dimensional, W_L < 0 on V ∖ 0}, and κ⁺(L) the same (real dimension) over real even g. Zeros are counted with multiplicity throughout.
- **(i) Monotone.** L ↦ κ(L) is non-decreasing, since C_c^∞(−L, L) ⊂ C_c^∞(−L′, L′) for L < L′ and the form is the same sum.
- **(ii) Bounded by the off-line count.** Let N_off := N_{γ>0} + N_real, where N_{γ>0} counts the zeros with β > ½ and γ > 0 and
  N_real counts the real zeros with β > ½ (both with multiplicity; N_real = 0 for ζ). Then κ(L) ≤ 2N_{γ>0} + N_real ≤ 2N_off and
  κ⁺(L) ≤ N_off (bb N-K1).
  - *Proof.* On-line zeros contribute |ĝ(γ)|² ≥ 0. An off-line ρ = ½ + y + iγ (y, γ > 0) comes with 1 − ρ̄, ρ̄, 1 − ρ, i.e. the four
    values a = γ − iy, ā, −a, −ā. With u = ĝ(a), v = ĝ(ā), the pair {a, ā} contributes ĝ(a)conj ĝ(ā) + ĝ(ā)conj ĝ(a) =
    2Re(u v̄) = ½|u + v|² − ½|u − v|² ≥ −½|u − v|². The pair {−a, −ā} gives the same with u′ = ĝ(−a), v′ = ĝ(−ā). So
    W_L(g) ≥ −½Σ(|u_ρ − v_ρ|² + |u′_ρ − v′_ρ|²) over the off-line ρ with γ > 0. If N_off < ∞ and V is negative definite with
    dim V > 2N_off, some g ≠ 0 in V satisfies the 2N_off linear conditions u_ρ = v_ρ, u′_ρ = v′_ρ, and then W_L(g) ≥ 0: a
    contradiction. If N_off = ∞ there is nothing to prove. (A real off-line zero, i.e. γ = 0 and β > ½, gives only the pair
    {−iy, iy} and one condition. ζ has none, since ζ < 0 on (0, 1); a fake may have some, and they are counted in N_real.)
  - *Real even g.* Then conj ĝ(z̄) = ĝ(−z) = ĝ(z), so each term is ĝ(γ_ρ)², real on ℝ, and the quadruple contributes
    2·2Re(ĝ(a)²) = 4[(Re ĝ(a))² − (Im ĝ(a))²] ≥ −4(Im ĝ(a))². That is one real-linear condition per quadruple, so κ⁺ ≤ N_off. ∎
- **(iii)** κ(L) = 0 ⇔ POS(L), by definition. So RH ⇔ κ(L) = 0 for all L (Weil's criterion, as recorded at X1/memo.md:522).
- **(iv) Reach (SKETCH, not proved).** By X1's band split, the high band is ≥ β‖g₁‖² > 0 above T♯(L), unconditionally. Off-line
  quadruples with γ ≫ T♯ contribute rank-one pieces of size ≲ |φ_low(γ − iy)|·|ĝ(γ ± iy)|², which a Plancherel–Pólya bound would put
  under that margin. Then κ(L) ≤ 2·#{off-line quadruples with γ ≤ T♯(L) + O(1)}: **a window sees only off-line zeros below its reach.**
  The Plancherel–Pólya step is not written.
- **(v) Consequence of (ii) (PROVED).** Let F be a fake with an explicit formula of the same shape (DH, EP5 and H have W1's; RECORD
  ww1/W1). If a class Gram of F's prime-side Weil form at L has certified negative index q, then F has at least q off-line
  quadruples (real-even sector). That is **a zero-free, location-free, certified lower bound on a count of off-line zeros**.
  The certified witnesses are Legendre polynomials on [−L, L], not C_c^∞ functions. This is harmless: the form is continuous for
  the form norm, C_c^∞(−L, L) is dense, and strict negativity on a finite-dimensional subspace survives a small perturbation of a
  basis. So a q-dimensional negative Legendre subspace yields a q-dimensional negative C_c^∞ subspace (the same density step as X1's
  N2; bb REVIEW_Y0).

**What this does to the three recurring obstructions.**
- O-I (location-free vs sign): W_L is location-free (it sums every zero) and its sign is carried as an integer, κ(L). Its vanishing
  for all L is RH, so it is not a mechanism. But it is the location-free signed object that S4 §12.1 found missing, in the weakest
  form (a count, not an eigenvector family).
- O-II (cluster): the cluster clause is exactly the missing LOWER bound, κ(L) ≥ #{visible off-line quadruples}. (ii) is the upper
  bound, and it holds for clusters too.
- Precision (B92): the rung-to-rung step becomes "κ stays 0 from L to L + δ". The jump points of κ are where off-line zeros become
  visible (AC1's onset), so the no-induction verdict reads "κ has no a-priori monotone bound except (ii)".
- B32 (KF-1): the canonical-system chain blows up at the first L with κ(L) ≥ 1. A Pontryagin (negative-index) continuation of the
  chain past that L is the natural object (Kaltenbäck–Woracek's indefinite de Branges spaces: FROM MEMORY, not load-bearing).

**(C)** Escapes (a): window forms are twist-sensitive (A96). Escapes (b): the prime side enters. Does NOT escape (c): κ ≡ 0 for all L is
RH. Faces S (the sign as an index), R (iv), P.

**(D) New.** Not in X0. X0's AC1/AC7 have the reach and onset in prose. S4 §12.1 lists Krein/Pontryagin realisations with "the negative
index … the number of off-line zeros (FROM MEMORY for the Weil-form version)" (S4/memo.md:1052). Lemma K proves the upper half of
that for the window form, at every L. The certifiable form (v) is new.

**(E) Cheapest first attempt.**
1. Desk (done here): Lemma K (i)–(iii), (v). Open: (iv) (the Plancherel–Pólya absorption), about 1 hour.
2. Pilot (ESTIMATE ≤ 0.5 CPU-h; measure first). DH's crossing is high-frequency: X1 found no DH witness on V_64 and DH COMPUTED
   positive there at 1.75, because N ≳ γL ≈ 150 is needed (X1/memo.md:751–752). So the pilot uses **N = 192**. It starts from W1's
   certified DH witnesses on V_192 at L = 1.75 (3072 bits; even sector ≤ −2.2e−23; RECORD via X1/memo.md:754–757), and rebuilds the
   real-even Gram with W1's prime-side evaluator. The rebuild cost is the first thing measured.
   - Round the Arb entries outward to a rational box (R-round). About 40 digits suffice, since the box must satisfy w·S < δ with
     δ ~ 1e−23.
   - Get the signature (p, q) two ways: an Arb residual-verified LDLᵀ (X1's ladder method, Arb trust class), and Telperion's
     `interval_gram_inertia_certificate` (A112) on the compression of step 4. The emitter does exact sympy elimination, so it is
     not run on the full 192 × 192 box.
   - Telperion refuses definite boxes, so ζ's controls go to `psd_form`.
   - Expected: q ≥ 1 at 1.75; q = 0 on the same class below DH's onset (≈ 1.71).
3. The staircase (ESTIMATE 2–4 CPU-h): L-grid {1.60, 1.65, 1.70, 1.72, 1.75, 1.80, 1.90, 2.00}, N ∈ {64, 128, 192}. Compare
   q(L, N) with DH's certified off-line zeros (0.8085 + 85.70i first; 84 pairs to height 2000, A20) and with the reach T♯(L). Same
   on EP5 (L ∈ [1.45, 1.60]; first off-line zero 0.933 + 15.668i) and H (L ∈ [1.10, 1.20]).
4. Lean: compress the Gram to a small subspace. Take X = [negative witnesses v₁…v_q | one or more positive directions], with
   rational columns, and enclose XᵀGX in Arb. A compression with q negative eigenvalues gives κ⁺ ≥ q for the full form (it is negative
   definite on a q-dimensional subspace). The box is (q + 1) × (q + 1), so the inertia emitter accepts it (p, q ≥ 1) and the kernel
   check is small. Low-degree principal blocks will not do: DH's negative directions need N ≳ 150. The island is v4.32.0 (B112).
   The lead builds.
- Pass/fail: q(L, N) ≤ κ⁺(L) ≤ DH's off-line quadruple count (Lemma K(ii)); a violation means a bug. Lemma K(i) makes κ(L)
  monotone, but the class values q(L, N) need not be, since the Legendre class V_N(L) is not contained in V_N(L′). The certified
  staircase is therefore max over N, and over L′ ≤ L, of q(L′, N), which is a valid lower bound for κ⁺(L).

**(F) Links.** It feeds **Y4** (a concrete Krein space with controlled negative index, and a chain with a monotone integer parameter:
exactly the escape class WAVE4.md:91–93 names). It feeds **Y1** (κ_ζ(L) = 0 certified zero-free at L is Y1's target; the DH staircase
locates DH's onset) and **Y2** (visibility). Do not run step 3 before Y4 reports, unless the lead decides otherwise.

### Q2. Local Arb argument-principle boxes above Platt–Trudgian: cluster-proof, at the price of ζ evaluations (R)

**(A)** Assets A100 (X3's A1: a boundary inequality certified on 44 875 segments, Bessel-free), A114 (Telperion's segment-enclosure
winding), A73/A72 (P2's Arb machinery and certified slices at 10¹³) × blockers B35 (OLD: Reach), B78/B79/B80 (the cluster clause,
Turán, P2's two named losses).

**(B) Mechanism (PROPOSED).** On B = [½ + η, 3/2] × [T₀, T₀ + W], with T₀ = 10¹³:
- Evaluate ζ on ∂B in Arb. The number of zeros in B is the winding number of ζ along ∂B. A winding of 0 certifies that there is **no
  zero with β ≥ ½ + η and γ ∈ (T₀, T₀ + W)**: no isolation clause, clusters included.
- The segment count is set by min |ζ| on ∂B and by a derivative bound. An optional Rouché comparator, the Cesàro Euler model D_X
  (zero-free, since it is an exponential of a Dirichlet polynomial; P2's object, with A^C_X exact in Arb), lets the boundary be
  certified through |ζ − D_X| < |ζ| + |D_X| where D_X is a good approximation, which needs fewer segments.
- The ζ evaluator at 10¹³ off the line is the cost driver. The Riemann–Siegel formula with rigorous remainder (Arb's
  `acb_dirichlet_zeta_rs`, Arias de Reyna's bounds) is FROM MEMORY and must be read at source before use.

**AC10 (anti-combination, PROVED).** Where Q2 runs, it subsumes M3-iso. M3-iso's conclusion is "no zero with β − ½ ≥ η*" (under
Iso(η₁, R)); for reference, P2's table has η* > η₁ in every entry (P2/memo.md:1035–1039).
So a winding-0 box at ½ + η* already excludes everything M3-iso excludes at that threshold, for every η₁ and R, and more (bb
REVIEW_Y0). The fair cost comparison is therefore a box at ½ + η* (e.g. η* = 0.4347 at 10¹³), not at ½ + η₁. **The cluster clause is the price of a
prime-side (zero-free-input) certificate. A zero-side certificate (argument principle) does not have it, but pays in ζ evaluations.**

**(C)** (a) escaped (specific zeros); (b) escaped (ζ itself is evaluated); not (c) (a finite verification; its uniform form is KT46).
Face R.

**(D) New relative to the record.** The team's Arb windings and box certificates on record ran at heights up to about 5·10³ (the highest found is P3's [5000, 5020] window on a model, P3/memo.md:659–660; X3's A1 and S2–S4's are at ≤ 115). P2 ran prime-side slices at 10¹³. No team
record runs an argument-principle box above Platt–Trudgian's 3·10¹². Literature novelty is NOT established: local RH verification at
large heights exists in float (Odlyzko; FROM MEMORY), and a literature check is the first desk step.

**(E) Cheapest first attempt.** Pilot (ESTIMATE ≤ 1 CPU-h; it IS the measurement):
- T₀ ∈ {10⁶, 10⁸}, W = 10, η ∈ {0.4, 0.2, 0.1};
- measure: Arb ζ evaluation cost per point (python-flint), segments per unit height, the minimum |ζ| on the left edge, and the
  D_X-comparator ratio;
- controls: a DH box around 0.8085 + 85.70i must give winding 1, and EP5 around 0.933 + 15.668i must give 1;
- then extrapolate to 10¹³ by the MEASURED scaling only (WAVE4.md §1 item 4), and put the full run to the lead and the user.

**(F) Links.** Same goal as **Y2** (zero-free certificates above 3·10¹² that exclude clusters), by a different mechanism (zero-side, not
P2 × X1). Hand it to Y2 as its level-2 workaround if Y2's route locates a block; if Y2 succeeds by its own route, Q2 is the cross-check.
Do not launch it in parallel with Y2 without the lead.

### Q3. The multi-prime twist spectrahedron at L = 1.15 (Ph + P; KT74 in four primes)

**(A)** Assets A85 (the full-class pipeline at L = 1.15), A95 (convexity of the admissible coefficient set), A93/A98 (X2's twisted-form
certificate method and lemmas) × blockers B08/B40(a) (OLD: KT74), B98 (DH-blind at T1), B82 (escapes are thin).

**(B) Mechanism (PROPOSED).** At L = 1.15 the window sees n < e^{2.3} ≈ 9.97: the primes 2, 3, 5, 7 and the powers 4, 8, 9.
- Twist by θ ∈ T⁴: c(p^k) = e^{ikθ_p}Λ(p^k). The form is affine in the coefficient vector c(n), so the admissible c-set is a convex
  spectrahedron. Its trace on the torus, Θ_{1.15} ⊂ T⁴, is the window-positive twist region around ζ's point 0.
- Certify inner and outer brackets of Θ_{1.15} along the four coordinate axes and along the Liouville diagonal (θ_p = π, already
  barred from L = 0.3634, A96).
- Predict each bracket first with X2's two-state law θ*_p ≈ √(λ_e λ_o)/|d_p| (A94), and certify only the two ends.
- Calibration: the real primitive characters of conductor 3, 4, 5, 8 sit at torus points with θ_p ∈ {0, π, ±π/2}. All must lie
  outside Θ_{1.15} in ζ's frame.

**(C)** (a) escaped quantitatively (it is a non-twist-invariant, ζ-specific statement); still DH-blind (b), since DH has no torus
point; (c) in the limit (Θ_∞ = {0} is RH, X2's PROPOSED Hermitian rigidity). Faces Ph + P.

**(D) New.** X2 certified θ* at p = 2 only, at 2L = 1.07 and log 3 (L ≤ 0.5493). This is past Liu's 17/16 and H's crossing, with four
primes.

**(E) Cheapest first attempt.**
- Desk: write the four-prime twisted form and check that X1's Gram code takes complex c(n) (the complex Hermitian form doubles the
  real size; Telperion inertia is real-only, B112).
- Pilot: one axis (p = 2) at L = 1.15, two θ values from the two-state prediction (ESTIMATE ~2 × 25 CPU-min; X1's real run was 330
  CPU-s, A85).
- Full: 5 directions × 2 ends (ESTIMATE 3–6 CPU-h; HELD until the pilot is measured).

**(F) Links.** It complements Y1: Q3 is banking (it uses RH to 11 000 through X1's zero-side head), so it does not compete with Y1's
zero-free rung.

### Q4. Degree-2 graft rigidity at σ* = ½ by a first moment on the progression, not a proportion (P; calibration)

**(A)** Assets A107/REVIEW_X4 R3 (Li–Radziwiłł 1208.2684 Thm 4, read at source by bb; REVIEW_X4.md:60), A97 (Theorem C's
polynomial-local-factor step) × blocker B77 (P1's G3₂ strong-form GAP: "Li–Radziwiłł's ⅓ each is not enough").

**(B) Mechanism (PROPOSED; the pilot below is COMPUTED).**
- The GAP needs only that the graft's pole row s_k = ½ + 2πik/log p contains infinitely many points with ζ_K(s_k) ≠ 0 (then
  infinitely many poles survive, against the finite pole budget). P1 tried a proportion of joint non-vanishing (⅓ + ⅓ < 1) and then
  a mollified second moment (P1/memo.md:872–880). Neither is needed.
- **A first moment suffices.** (1/T)Σ_{k∈[T,2T]} ζ_K(s_k) → B_p(½) := Σ_j b(p^j)p^{−j/2}, the local Euler factor of ζ_K at p evaluated
  at ½. This is the resonant n = p^j part of the approximate functional equation. The predicted value is nonzero:
  - (1 − p^{−½})^{−1}(1 − χ_D(p)p^{−½})^{−1} for p ∤ D;
  - (1 − p^{−½})^{−1} for p | D.
- If the non-resonant terms and the dual sum are o(T), then ζ_K(s_k) ≠ 0 for infinitely many k, and the GAP closes. The heuristic
  count of stationary phases in the dual sum gives O(√T·log T), but that bound is not written.
- For a multi-prime S, use the progression of each prime separately: one surviving row suffices.

**Pilot (COMPUTED, mpmath dps 20, 1 core, 70 CPU-s; Y0/y0_ap_first_moment.py 97cedfc6 → Y0/y0_ap_first_moment.out 5363bc6b).**
Running mean of ζ_K(½ + 2πik/log 2) over k ≤ K:

| field (p = 2) | predicted B_2(½) | mean at K = 100 | K = 200 | K = 300 |
|---|---|---|---|---|
| ζ alone | 3.4142 | 3.129 | 3.205 | 3.184 |
| ℚ(i) (2 ramified) | 3.4142 | 3.734 | 3.558 | 3.358 |
| ℚ(√−3) (2 inert) | 2.0000 | 1.895 | 1.912 | 2.083 |
| ℚ(√−7) (2 split) | 11.6569 | 9.546 | 10.933 | 11.372 |

(Real parts shown; for K ≥ 100 every imaginary part is ≤ 0.49 in absolute value.) The running means approach the predicted local
factors slowly, consistent with a nonzero main term and an o(T) error. This is float evidence, not a proof.

**(C)** Not an RH route; it completes a calibration theorem: the degree-2 graft class over ζ_K with Λ ≥ 0, ζ_K's FE and finitely many
poles is {ζ_K}. Face P. P1 says the strong form "does not matter for calibration" (P1/memo.md:895), which caps the payoff.

**(D) New.** The first-moment route is not in P1, X2 or X4.

**(E) Cheapest first attempt.**
- Desk: read Li–Radziwiłł at source for a first-moment statement along a progression, then write the AFE remainder for degree 2
  (ESTIMATE 2–4 h).
- Extend the pilot to K = 2000 (ESTIMATE ~0.5 CPU-h at 1 core).

**(F) Links.** None with Y1–Y4.

### Q5. The certified precision law, for CORE's (Precision) line (P)

**(A)** Assets A85/A86 (two-sided certified λ* brackets: L = 1.0 [4.2169e−30, 6.283e−30]; 17/16 [3.7558e−35, 7.5211e−35]; 1.15
[1.4125e−43, 4.8118e−43]; 0.8 inside Zhu's enclosure), A94 (θ* ≈ 250·λ_min) × blocker B26 / CORE (Precision) ("for all L a sketch",
CORE.md:63–65), B92.

**(B) Mechanism.** Fit Zhu's law −ln λ* ≈ 2π²N(T*)/ln N(T*), T* = 2πe^{2L} (CITED-READ by X1, X1/memo.md:471–472), to the certified
brackets, with the residual stated as an interval. Then state the exchange as certified data points:
- λ*(L), certified at L = 1.0, 17/16 and 1.15;
- θ*(L) ≈ 250 λ*(L), certified at 2L = 1.07 and log 3;
- T_op(L) Arb-bounded (A87).

Prediction for Q3: θ*_2(1.15) ≈ 250 × [1.41, 4.81]e−43 ≈ [3.5e−41, 1.2e−40] (COMPUTED, a two-state extrapolation).

**(C)** Not a route. Face P. The obstruction becomes quantified on certified data.

**(D) New.** X1 states the law as consistent; no record fits the certified brackets.

**(E)** Desk, ≤ 1 hour, no compute.

**(F)** Feeds Y1: the zero-free rung's margin target at 1.75 (~10⁻¹⁶⁰, B94) is an extrapolation of this law.

### Q6. Lean replay of the class-restricted window and twist certificates (certification face)

**(A)** Assets A113 (Telperion `psd_form`: exact-rational LDLᵀ → a Lean `ring; positivity` theorem), A112 (interval inertia), and the
TPSD data of X1 §4 and X2 §1.4 (exact LDLᵀ already found by the `psd` verb) × blockers B110 ("no psd emitter"; the Arb step list has
no kernel replay), B111, B112.

**(B) Mechanism (PROPOSED).** Interval PSD = point PSD + Weyl.
- For an Arb box lo ≤ G ≤ hi of size n with midpoint M and half-width w, emit `psd_form` for the exact rational matrix M − (c + n·w)I.
- Prove once, in Mathlib (v4.35.0, DQ1 env), the interval lemma: for every x, x^T(G − M)x ≥ −w(Σ|x_i|)² ≥ −n·w·|x|². Hence G ⪰ cI.
- The Arb enclosure of the true Gram (zeros, Bessel values, prime sums) stays a CITED-INPUT hypothesis, as the LEAN report already
  treats P2's L6 and P5's TL floor.
- Output: kernel-checked linear algebra for a Weil-positivity certificate. This is the same restatement bb accepted for X2's R1
  ("Weyl Δ", X2/memo.md:1551–1555).

**(C)** No letter (infrastructure). It moves the certification face only.

**(D) New.** The LEAN report lists X1's head as NEEDS-MACHINERY for want of a psd emitter (LEAN/REPORT.md:220). The emitter exists in
Telperion. What is missing is the interval lemma and the island/Mathlib version match (`psd_form` emits `import Mathlib`;
IntervalGramInertia is pinned to v4.32.0).

**(E) Cheapest first attempt.** Emit `psd_form` for X2's V_32 certificate at log 3, then for X1's V_64 H-crossing class. Measure the
Lean kernel time at n = 16 and 32 before trying 64 or 128 (ESTIMATE: emission minutes; kernel time unknown, so it must be
measured). The lead builds. bb's view (REVIEW_Y0): the real blocker may be the Lean kernel time for `ring` on the LDLᵀ identity at
n = 64 with 60-digit rationals. That is unmeasured, which is why the n = 16/32 pilot comes first.

**(F)** It gives Q1 step 4 its definite-box half (ζ's controls).

### Q7. The finite-resolution statement: W-B grafts pass every fixed-resolution test that ζ passes (P + D)

**(A)** Assets A107 (W-B grafts), A97 (Theorem C), A54 (H-M separator) × blockers B19 (OLD, WALL-5: finitely many zeros unconstrained),
B108, B105/KT46.

**(B) Mechanism (PROPOSED, desk).** For every finite prime-side datum (window L; coefficients n ≤ N), choose K with
K·log 2 > max(2L, log N). Then F_K = ζ·R_K(2^{−s}) agrees with ζ on the datum:
- the same Weil form at L (X4 W-B(e));
- the same coefficients for n < 2^K;
- multiplicative, so it passes H-M's computed half, the (E) test on mn ≤ N. H-M's (M) half (the completion is the Mellin
  transform of a modular form) is a global axiom, and F_K fails it through its infinitely many poles (Hamburger-type uniqueness,
  FROM MEMORY, not load-bearing);
- Λ ≥ 0, ζ's FE, no off-line zeros beyond ζ's;
- but infinitely many poles on Re s = ½.

So **no finite prime-side datum separates ζ from the W-B family. A separation must use a global axiom (finitely many poles, Theorem
C) or a height-indexed pole or zero count.** That is O-VII's exact form.

**(C)** Not a route. Faces P, D. It sharpens CORE's closure rule for window and coefficient tests.

**(D) New.** X4 proved the window half. The coefficient and H-M halves and the statement as a CORE line are new.

**(E)** Desk ≤ 2 hours. Lean: the coefficient-agreement part is a finite statement about a rational Euler factor (`decide`-sized).

**(F)** Feeds Y4: a no-go candidate for every finite-resolution construction.

### Q8. Degree-1 E-node fakes by S3's finite-adelic window method (P; calibration)

**(A)** Assets A60 (S3's Z2 method: a finite-adelic window with a DH phase keeps the FE and removes the row), A57, A114 × blockers B100
(X2's five E-nodes undetermined), B31 (OLD).

**(B) Mechanism (PROPOSED).** Search real periodic degree-1 objects F = Σ_χ P_χ L(s, χ) (Raghunathan's 5.1(1) shape, the only shape in
degree 1) with a pole at s = 1 and real coefficients. Choose the η phase as in Z2 so that F has ζ's FE type, and test N (Λ_F ≥ 0) on
n ≤ 10⁴. Then certify off-line zeros with Arb winding. A hit populates an E-node. A proved emptiness, extending X2's Lemma P, would
collapse that node instead.

**(C)** Calibration only. Face P.

**(E)** COMPUTED search over q ≤ 30, then Arb on the hits (ESTIMATE ≤ 1 CPU-h).

### Q9–Q14: pairings seen, not ranked (each one line, as WAVE4.md §1 item 3 asks)

- **Q9. C2 × S1's dichotomy (explanatory).** C2 (A81) lives in the heat direction, which S1 classes as the "easy" side (B51, B52). A
  heat bound never gives a zero-free region in general (de Bruijn's converse is false; CE-1 Erratum 1). Its easy regime stops at the
  Siegel scale: by bb's sanity rule (REVIEW_P5.md:181–184), an unconditional Λ_χ = o(1/log m) would exclude Siegel zeros. The
  direction "a Siegel zero forces Λ_χ ≳ 1/log m" is HEURISTIC here: a real zero pair at height ≤ 1 is pulled to the axis at a rate set
  by the zero density, about log m. **AC12:** sharpening C2 below 1/log m is as hard as the Siegel problem. That is a located barrier,
  not a route.
- **Q10. Pólya–Rosser counting × the Knopp collision test.** S1's 0.3 s-per-zero rule (A51) would make S2's skipped 7005 Knopp test
  cheap, if a Knopp evaluator existed at that height (S2 §12.3 says hours of development). Calibration only.
- **Q11. ER-density × mollified proportion-on-line.** ER-density is "100% on the line" (S1/memo.md:1400), so a Levinson/Conrey-type
  count of correct Pólya intervals would be a proportion theorem in the Pólya frame. Low plausibility of anything new.
- **Q12. X3's empty window × the Weil form at h = 1.** For F = Λ_K/Λ(2s) at d = 163 the Λ-coefficients vanish for n < 41 and the
  archimedean density is the constant log y. So F's window form is prime-free up to L = ½ log 41 ≈ 1.857 (DERIVED here from the
  inert local factor (1 − p^{−2s})^{−1}/(1 − p^{−2s})^{−1} = 1). Prediction: it is KT75-blind (the Blaschke fake passes). Desk ≤ 1 h.
- **Q13. The H3 door × GL(3).** P4/X4 locate the 9/13 input as H3 (B84). The tool for d₃ shifted convolutions is GL(3) spectral
  theory, which is not on record. Not attempted.
- **Q14. Knopp × S1's dichotomy.** The Knopp family is outside S1's PROVED dichotomy (it is not an LP-preserver, A56), but S2 measures
  it as heat to first order plus a bounded modular multiplier with no primes (B62). So it falls on the "easy + blind" side plus
  arithmetic-free data: located.

---

## 4. Recurring located obstructions (CORE-line candidates)

Each family is written as ONE exact statement, followed by the agents that reached it (with anchors) and its status. "Located" means a
desk survey of the record with named instances, not a theorem, unless a PROVED part is marked. CORE's standing list (CORE.md:46–73)
already holds (W), AH, Deuring–Heilbronn, Two scales, Theorem A, the pole budget, (Precision), (Sign source over Z), (Phase) and
(Reach). The candidates below are new lines, or refinements of those lines (marked).

### O-I. Location-free versus sign (the brief's "location-free eigenvector requirement")

> **(LF)** Every object on record that is built from all zeros without knowing where they are has no sign proved without RH. These are
> E(·, ρ), Connes's cut-off trace, the Weil functional, the Krein/Pontryagin realisations, S1's excursion ledger, P2's Theorem M Fejér
> sum, and the Knopp family. Every object with a proved sign falls into one of three groups. (1) It sees only on-line zeros:
> Lax–Phillips/BG, Connes's δ-Sobolev space, BG's per-operator coverage. (2) It sees only Re w ≥ 1: Lemma E contractivity, and S4's Lemma S (Sarnak's method is edge-confined, S4/memo.md:1066).
> (3) It takes zero locations as input: X1's window certificates (banking), P2's M3-iso (the isolation clause). In the window case the
> sign is carried by an integer, the Weil index κ(L) of Lemma K (Q1): κ(L) ≤ 2·#off-line quadruples, and κ ≡ 0 ⇔ RH.

**Reached by:**
- S4 §12.1 (S4/memo.md:1030–1058; table row 12, :1076);
- S3 F.1 row 6 ("Located by S4 … location-freedom against positivity", S3/memo.md:980);
- S2 (Knopp: "ζ-specific only through s₀ = 0", S2/memo.md:1134; RH ⇔ T(s₀) → ∞ needs a no-collision input, DIVE_LOG.md:38);
- S1 (global ER ⇔ RH, S1/memo.md:1389; the pairing mechanism is missing, :1410);
- P2 (Theorem M is a positive-kernel sum only on the line, P2/memo.md:30; its converse needs Iso, P2/memo.md:953);
- X1 (banking, X1/memo.md:528);
- R4 Lemma L0 (dq1/SYNTHESIS.md:31).

**Status.** Located, not a theorem (REVIEW_S4.md:147: "It is not a theorem."). Lemma K (PROVED) adds the upper half of the index
statement for the window form. Y4 is attacking the no-go and escape question.

### O-II. The isolation / cluster / visibility clause

> **(Iso)** Every local converse on record has the form "positivity at resolution ℓ (window L, Dirichlet length X = e^{2L}, flow time
> t) near height γ₀ ⇒ no zero ρ₀ near γ₀ with β₀ − ½ ≥ η". Each one needs a hypothesis on the other zeros within R ≫ 1/ℓ of γ₀ (on
> the line, or within η₁). The detection onset is set by height and frame margin, not by the displacement alone. Using several
> resolutions at once costs X ≥ t^{c/η} (Turán). Prime-side certificates inherit the clause. Zero-side certificates (the argument
> principle) do not, but they evaluate ζ (AC10). In the index form, the clause is the missing lower bound κ(L) ≥ #{visible off-line
> quadruples}.

**Reached by:**
- P2 (P2/memo.md:953, :1050, :1111; REVIEW_P2.md:110);
- S1 (h² + 2t = D² "holds only for the isolated pair", S1/memo.md:1005);
- X2 (the c₀/y law fails; onset = height + frame margin, X2/memo.md:1299);
- X1/X0 AC7 (X1/memo.md:525–526);
- S4 (the multiplicity signature tracks non-isotypy, S4/memo.md:1075);
- S1/bb (positional detection, REVIEW_S1.md:168);
- P5 B (window counts carry the target's zeros, P5/memo.md:44);
- P2 Turán (P2/memo.md:926–927).

**Status.** Located. AC10 (PROVED from P2's table) shows that the clause disappears in the zero-side certificate type. Y2 is attacking
the prime-side version.

### O-III. Faithful versus easy (the h-side dichotomy for flows and deformations)

> **(FE)** For every one-parameter deformation of ξ on record, the sign property at parameter h falls on one of two sides. The
> deformations are the heat flow, the cosh/Lagarias shift, Pólya's homotopy, Pick depth, the κ-ladder and the Knopp pole transport.
> **Faithful:** the property is equivalent to a zero-free region of the same width, so proving it is as hard as the strip; δ is
> conserved, and the t → h transfer is lossless, hence circular. **Easy:** the property is eventually true, and then DH has it too
> (blind). Within linear LP-preservers this is PROVED (S1's growth dichotomy: bounded induced shift = faithful and never easy,
> unbounded = eventually easy and blind). Outside that class (Knopp, Pólya's homotopy) it is only observed.

**Reached by:**
- S1 (S1/memo.md:579, :1117, :1118);
- R3 Lemma U (the flow is ζ-specific only at t = 0; dq1/SYNTHESIS.md:22);
- S2 (Knopp ≈ heat to first order, plus a bounded modular multiplier with no primes, S2/memo.md:1127, :1134);
- P5 G (P5/memo.md:49);
- R2 C1 (R2/memo.md:29);
- S4 row 2 (Pick depth h = a zero-free region, S4/memo.md:1066);
- S3 (the κ-ladder regularity ⇔ a zero-free strip; graded QGRH(θ), S3/memo.md:977–978);
- X2 (c) (transfer radius O(margin); ζ is extreme in its data cone, X2/memo.md:81–82);
- X0 AC8; KT17; KT72.

**Status.** PROVED inside linear LP-preservers (S1 §N+1 L3, bb REVIEW_S1 R2). Located elsewhere. The one non-LP escape on record
(S1 §F.3, Pólya's homotopy with excursion bookkeeping) reduces globally to ER ⇔ RH (B55); its density form is open and weaker
(S1/memo.md:1400).

### O-IV. Escapes from (a) are thin (refines KT74)

> **(Thin)** Every escape from Kronecker–Hurwitz on record is thin. It is one of three things. (1) A margin-radius neighbourhood of ζ's
> torus point: window positivity, θ* ≈ 250·λ_min (a PROVED sandwich plus a certified bracket). (2) A codimension-1 locking of the
> archimedean phase (P3 Lemma C′), where whole-line real-rootedness is false (certified). (3) A finite window that carries the target's
> own zeros (P5 B). Every Hecke-commuting, Euler-factor or Bohr-lift operation is a torus translation. **Quantified:** no
> 2-twist-invariant premise implies window positivity in ζ's frame past L = 0.3634.

**Reached by:**
- X2 (X2/memo.md:72–79);
- P3 (P3/memo.md:49, :642);
- S2 Lemma HC (S2/memo.md:732);
- S1 N.2 (S1/memo.md:1108–1109);
- S3 (rank lemma and hull invariance, S3/memo.md:26, :976);
- P5 B (P5/memo.md:44);
- R1 (dq1/SYNTHESIS.md:20);
- dq1 KT74.

**Status.** The quantified sentence is PROVED + CERTIFIED (bb REVIEW_X2). The family statement is located.

### O-V. Scalar ζ (refines CORE "Two scales")

> **(Scalar)** Every family on record that contains ζ non-trivially contains it as a common scalar factor. The families are ζ·L,
> ζ_K, ζ_{K_N}, Rankin–Selberg, Heegner orbits and conductor injection. So family positivity reduces to positivity of the factor.
> For GL₁ data, a long empty Dirichlet window, scalar ζ and class number one are one condition. In degree n ≥ 2 the empty window
> is ≤ (1 + o(1))(log N_π)^n (PROVED, X3 Lemma W). The one non-scalar construction (bilinear, Motohashi-type) turns zero detection
> into moments.

**Reached by:**
- S4 O2‴ (S4/memo.md:446);
- S3 ("ζ divides every ζ_{K_N}", S3/memo.md:975);
- X3 (X3/memo.md:83–89);
- S2 (S2/memo.md:182);
- P5 E (P5/memo.md:47);
- P1's degree-2 closed loop (P1/memo.md:1395);
- X0 AC4.

**Status.** Lemma W is PROVED. The family statement is located.

### O-VI. The Euler edge (KT75, generalised)

> **(Edge)** Every positivity on record drawn from the Euler product or from Eisenstein spectral theory constrains zeros only in
> Re s ≥ 1, the edge of absolute convergence. This covers Lax–Phillips contractivity, Hecke-algebra positivity, sign-definite local
> quantities, Rankin–Selberg, and Weng/Lagarias–Suzuki. The one exception is a CM-period evaluation at h = 1, which moves the edge to
> Re s = ½ only up to height ≈ π√d, and only for d ≤ 163 (KT17(c)). Through the Heegner orbit the edge returns to σ = 1, by Siegel
> (evidence).

**Reached by:**
- S4 (KT75; S4/memo.md:1065; REVIEW_S4.md:65–76);
- S2 (S2/memo.md:742);
- S3 O-mono and Rankin–Selberg (S3/memo.md:979, :981);
- X3 (X3/memo.md:461–465);
- S1 (Weng sees only β ≥ 1, S1/memo.md:1110);
- X0 AC5.

**Status.** KT75 is a numbered test. The CORE line would be the generalisation above. bb folded X3's part into KT17(c)
(REVIEW_X3.md:33).

### O-VII. Finite resolution

> **(Res)** Any statement checkable at a fixed resolution also holds for an object outside P* that has the same data. The
> resolutions are a window L, coefficients n ≤ N, a height T, or one detector. The W-B grafts share ζ's Weil form at every L and its
> coefficients below 2^K (Q7). Windows with L < 1.7 are DH-blind. The φ_θ winding moves by ≤ 1 unit. The uniform version of any such
> statement is RH (KT46).

**Reached by:**
- X4 Lemma W-B (X4/memo.md:96–104);
- X1 AC7 (X1/memo.md:525);
- X2 (X2/memo.md:79);
- X3 M4 (X3/memo.md:90);
- S4 row 10 (S4/memo.md:1074);
- P1 O19 (KT46 ×3, P1/memo.md:1404);
- S3 O-Fourier (S3/memo.md:982).

**Status.** The W-B window half is PROVED (bb). The coefficient half is Q7 (desk). The family statement is located.

### O-VIII. Rigidity collapse: the hypotheses that exclude every fake leave no calibration set

> **(Empty)** Every hypothesis set on record that is strong enough to exclude all zoo fakes pins the class to {ζ} (degree 1) or to
> {ζ_K} (degree-2 grafts). The sets are: P* in degree 1 (Kaczorowski–Perelli); Euler product + Λ ≥ 0 + Γ-FE + finitely many poles
> + finite order (Theorem C); and conductor-1 involution + Hecke (S2 CI + H-M). CORE's closure rule therefore cannot be passed on
> them. Removing the fakes removes the calibration set and exposes the core. A mechanism using such a set must name the step that
> fails on a fake from a relaxed class (conductor ≥ 2, degree 2, grafts with infinitely many poles).

**Reached by:**
- CORE.md:18–24;
- P1 (P1/memo.md:1395, :1512; REVIEW_P1.md:158);
- X2 Theorem C ("vacuous as a mechanism", REVIEW_X2.md:33);
- S2 (CI + H-M leave ζ alone, S2/memo.md:823, :831, :848).

**Status.** Each instance is PROVED. The family statement is located.

### O-IX. Precision = phase = reach (refines CORE (Precision) and (Reach))

> **(Exchange)** At window L three quantities are one exchange:
> - the margin λ*(L), certified in [1.4125e−43, 4.8118e−43] at L = 1.15;
> - the phase tolerance θ*(L) ≈ 250·λ*(L), certified at 2L = 1.07 and log 3;
> - the reach T_op = Ω⁻¹(λ_max(P_{L′})) with L′ = L + ε/2, Arb-bounded; Ω⁻¹(λ_max(P_L)) ≈ 2π e^{0.35·A_L} is its ε → 0 limit.
>
> A rung costs zeros up to T_op(L) and digits to −log λ*(L)/2. There is no inductive step.

**Reached by:**
- X1 (X1/memo.md:471, :516, :730–742);
- X2 (X2/memo.md:57–61);
- X0 AC1;
- P2's losses (P2/memo.md:1113–1114);
- P1 (P1/memo.md:60);
- X4 (the (S) split needs 250× tighter, X4/memo.md:113);
- CORE (Precision) and (Reach).

**Status.** The data are certified. The law is a fit (Q5). The no-induction part stands as in CORE.

### O-X. Average blindness

> **(Avg)** Every linear or quadratic (L²) average over a family or a hull is blind to the zeros of a single member. This covers
> diffraction and patch frequencies, Fourier modes over θ, the α-threshold form factor, mollified sums over d, and mean-square
> detectors. Zero information sits in rates or pointwise values (face (c)).

**Reached by:**
- S3 (hull invariance and O-Fourier, S3/memo.md:976, :982);
- P1 (KT50 at every α, P1/memo.md:1400);
- X3 (many d at once = pointwise mollification, controlled only in mean, X3/memo.md:447–449);
- X4 W3 (the mollifier suppresses the large values);
- S4 (the d-family tautology, S4/memo.md:446).

**Status.** The S3 instances are PROVED. The family statement is located.

### O-XI. The coefficient door at σ = 9/13 (non-RH; refines CORE (Phase))

> **(Door)** Every route on record to beat Ingham at σ = 9/13 needs one of two inputs. The first is a ζ-coefficient-specific,
> Lindelöf-type input: H3, a power saving in ∫|Z_N|⁶ at N ≈ T^{13/34}. The second (for the amplified spectral route) is a
> subconvexity bound μ(½) ≤ 9/68, below Bourgain's record 13/84. Atkinson-dual methods of the duality–Poisson–stationary-phase–Hölder–energy type using only |a_n| ≤ 1 are closed below σ = 3/4 (TC1/TC2; P4/memo.md:955–957; P4's trace pipeline is NOT closed), and the spectral cutoff equals the Atkinson length
> (K = N).

**Reached by:**
- P4 (P4/memo.md:822, :935, :1116, :1136; closed only for coefficient input |a_n| ≤ 1, :957);
- X4 (X4/memo.md:81, :90, :131);
- PAR-1 H2/H3 (A29);
- MQ-1 (B34).

**Status.** The reductions are PROVED (bb REVIEW_P4, REVIEW_X4). This is a density statement, not RH.

---

## 5. Anti-combinations (new; several blockers that are one object)

| id | blockers | the one object | status |
|---|---|---|---|
| AC10 | B78 (P2 cluster) ≡ B80 (P2's two losses) ≡ B93 (banking) | the input side of a certificate. Prime-side (zero-free) certificates need isolation. Zero-side certificates (the argument principle, or X1's zero-side head) do not, but they consume ζ evaluations or verified zeros | PROVED: a winding-0 box at ½ + η* subsumes M3-iso for any η₁ and R (comparison at η*, per bb REVIEW_Y0); Q2 is its test |
| AC11 | B69 (location-free) ≡ B78 (cluster) ≡ B92 (no induction) ≡ B32 (KF-1 blow-up) | the Weil index κ(L) (Lemma K): location-free, an integer, monotone, bounded above by the off-line count, and missing a lower bound | the upper half PROVED here; the lower half is the open clause |
| AC12 | B41 (L0) ≡ B51 (δ-conservation) ≡ the Siegel sanity rule (REVIEW_P5.md:181–184) | heat is the easy direction. C2 bounds Λ_χ, and in general never β; its easy regime stops at the Siegel scale 1/log m, since a bound o(1/log m) would exclude Siegel zeros | a reading from PROVED pieces plus a HEURISTIC lower-bound direction. A barrier: do not pursue as a route |
| AC13 | B108 (W-B) ≡ the H-M separator's finite range ≡ B98 (DH-blind at T1) ≡ B105 (\|M_θ − M\| ≤ 1) | finite resolution (O-VII) | W-B PROVED; the rest is Q7 |
| AC14 | B52 (growth dichotomy) ≡ B99 (ζ extreme in its data cone) ≡ B61 (Knopp only at s₀ = 0) ≡ R3 Lemma U | the transfer radius of any perturbation or flow is the margin, and the parameter carrying ζ-information is the endpoint | instances PROVED; family located (O-III, O-IX) |
| AC15 | B103 (Lemma W) ≡ B48 (O2‴) ≡ S3's m = 0 mode ≡ B90 (P5 E) | scalar ζ (O-V) | Lemma W PROVED |
| AC16 | B84 (route B) ≡ X4's K = N ≡ PAR-1 H3 | the coefficient door (O-XI) | PROVED reductions |

---

## 6. Ranked top 8 for wave 5

Criteria (the brief): payoff, plausibility, and whether the combination yields something certifiable by Telperion/Arb or Lean. Payoff
is graded honestly: none of these is an RH route on paper. "High" means it removes or quantifies a named blocker, or yields a
certified statement of a new kind. Costs are ESTIMATES unless marked measured. Every row starts with its pilot (WAVE4.md §1 item 4).

| rank | combination | payoff | plausibility | certifiable | cheapest first attempt | estimated cost |
|---|---|---|---|---|---|---|
| **1** | **Q1** Weil index κ(L): Lemma K + DH/EP5/H staircases | medium–high. One integer for O-I, O-II and the precision law. A zero-free, location-free, certified count of off-line zeros on fakes (Lemma K(v)). A concrete Krein-space candidate for Y4 | high (the lemma is elementary; W1's DH witnesses and evaluator exist) | **Arb → Lean** (IntervalGramInertia, A112), the strongest certification story here | DH real-even V_192 Gram at L = 1.75 (rebuilt with W1's evaluator), then 1.70 and 1.80: Arb residual LDLᵀ signature; Lean via a (q+1)×(q+1) compression to the witness subspace; ζ controls via `psd_form` | pilot ≤ 0.5 CPU-h; staircase 2–4 CPU-h; Lean n = 16/32 first (lead) |
| **2** | **Q2** local Arb argument-principle boxes at 10¹³ | medium–high. Cluster-proof exclusion above Platt–Trudgian, with no isolation clause; it dissolves B78 by AC10 | medium (the cost of Arb ζ at 10¹³ off the line is unknown; the RS remainder must be read at source) | Arb (Telperion winding, Arb trust class, not kernel) | pilot at T₀ = 10⁶ and 10⁸, W = 10, η ∈ {0.4, 0.2, 0.1}; DH and EP5 boxes as controls; measure cost per unit height | pilot ≤ 1 CPU-h; full run to be measured, then the lead and the user decide |
| **3** | **Q6** Lean replay of class certificates (psd_form + interval Weyl) | medium. Removes B110 for X1/X2's class certificates; kernel-checked linear algebra of a Weil-positivity certificate | medium (the Lean kernel time at n ≥ 32 is unknown) | **Lean** (Arb entry boxes as cited inputs) | `psd_form` on X2's V_32 certificate at log 3, then X1's V_64 H-crossing class; measure the kernel time at n = 16, 32 | emission minutes; build time to be measured (lead) |
| **4** | **Q3** four-prime twist spectrahedron at L = 1.15 | medium–low. KT74 quantified past H's crossing; χ-frames certified outside; the thin-escape law in four primes | high | Arb + Telperion psd (complex → 2n real) | p = 2 axis, two θ from the two-state prediction (Q5's [3.5e−41, 1.2e−40]) | pilot ~1 CPU-h; full 3–6 CPU-h |
| **5** | **Q4** degree-2 graft rigidity by a first moment | low–medium. Completes G3₂'s strong form (degree-2 graft calibration class = {ζ_K}) | medium–high (pilot supports the main terms) | no (analytic); a Lean statement layer only | read Li–Radziwiłł at source for the first moment; write the degree-2 AFE remainder; extend the pilot to K = 2000 | desk 2–4 h; ≤ 0.5 CPU-h |
| **6** | **Q5** the certified precision law | low–medium. Turns CORE (Precision)'s "for all L a sketch" into certified data points, and predicts Q3's bracket | high | data already certified | fit Zhu's law to the four brackets, with an interval residual | desk ≤ 1 h |
| **7** | **Q7** the finite-resolution statement | low–medium. A CORE line (O-VII) that sharpens the closure rule for window and coefficient tests | high | Lean for the finite coefficient part | write F_K's agreement with ζ on (L, n ≤ N); check H-M on F_K | desk ≤ 2 h |
| **8** | **Q8** degree-1 E-node fakes | low (calibration) | medium | Arb winding on any hit | COMPUTED search q ≤ 30 for Λ_F ≥ 0 on n ≤ 10⁴, then Arb | ≤ 1 CPU-h |

**Suggested wave-5 split** (after Y1–Y4 report; each item conditional as stated):
- **Z1:** Q1 (staircase + Lean emission), plus Q4. It waits on Y4's verdict for step 3.
- **Z2:** Q2, if Y2 hands it over or locates a block it addresses; otherwise Q2 is Y2's cross-check.
- **Z3:** Q6 + Q5 (Lean and precision bookkeeping; the Lean part goes through the lead).
- **Z4:** Q3 + Q8 (calibration on certified classes).
- **Desk to Y0 or the lead:** Q7, and the CORE-line drafting of O-I to O-XI for bb.

**Where Y1–Y4 feed these combinations (no duplication intended):**

| Y agent | feeds | what flows |
|---|---|---|
| Y1 (zero-free rung, DH onset 1.71–1.75) | Q1, Q5 | a zero-free certificate of κ_ζ(L) = 0 at L past 1.15 is Y1's own target. Q1's DH staircase locates DH's onset independently. Q5's law sets Y1's margin target. Inputs Y1 may want: X2's frame-margin reproduction of the 1.71 onset (X2/memo.md:1299; DIVE_LOG.md:118) and P2's detection law (A74) |
| Y2 (P2 × X1 cluster clause) | Q2, Q1 | Q2 is a zero-side alternative with no isolation clause (AC10). Q1's index states the clause exactly: a lower bound on κ |
| Y3 (C2 for all conductors) | — | not paired here. Its inputs on record: S1's Lemma S (h_* ≤ D, A38) and OpenAI's 7/8 for a q₀; P5's G1 certifier (A83); FGMPS for m ≤ 400. AC12 marks the Siegel-scale barrier (relevant only below 1/log m, far from 9/32) |
| Y4 (location-free no-go or escape) | Q1, Q7 | Q1 is a concrete escape candidate (a Pontryagin form with monotone index). Q7 is a no-go candidate for finite-resolution constructions |

---

## 7. Hand-off table for this memo (obstruction | workaround | outcome | next)

| # | obstruction met while building the matrix | workaround attempted | outcome | next |
|---|---|---|---|---|
| 1 | X0's anchors for wave-2 items point to older memo versions | re-anchored every NEW-X0 row to the current md5 (§1a, §2a) | WORKS | — |
| 2 | the three named families were stated loosely (SYNTHESIS_WAVES §4) | one exact statement each, with agent anchors (O-I to O-III) | WORKS (located, not theorems) | bb to review as CORE-line candidates |
| 3 | O-I has no integer invariant; O-II has no exact form | Lemma K: the Weil index κ(L), monotone, ≤ 2·#off-line, ≡ 0 ⇔ RH | WORKS (PROVED, elementary); (iv) reach is SKETCH | the Plancherel–Pólya step; then Q1's staircase |
| 4 | the cluster clause looked intrinsic to window certificates | compare M3-iso with a box certificate at ½ + η* (AC10) | WORKS: intrinsic only to prime-side inputs | Q2 pilot |
| 5 | P1's G3₂ GAP needs joint non-vanishing (⅓ + ⅓ < 1) | a first moment on the progression in place of a proportion | PARTIAL: mechanism written; float pilot consistent (70 CPU-s) | the AFE remainder for degree 2; read LR at source |
| 6 | the LEAN report has "no psd emitter" | read Telperion's source: `psd_form` and IntervalGramInertia exist | WORKS (located): the missing pieces are an interval-Weyl lemma and the island/Mathlib version match | Q6 |
| 7 | eight further recurring patterns, unnamed | O-IV to O-XI | located | bb |
| 8 | Telperion inertia refuses definite boxes and complex matrices | ζ controls via `psd_form`; complex forms via the 2n real embedding (not built in Telperion) | located | Q1 and Q3 must use the real-even sector or build the embedding |

## 8. NEW ASSETS and NEW BLOCKERS from this memo (for the ledger)

- **NEW ASSET (Lemma K):** the Weil index κ(L) is non-decreasing in L, κ ≤ 2N_off (κ⁺ ≤ N_off), κ ≡ 0 ⇔ RH; a certified negative
  index of a fake's prime-side class Gram is a certified lower bound on its off-line quadruple count. PROVED. Y0/matrix_v2.md §3 Q1.
- **NEW ASSET (AC10):** a winding-0 box (argument-principle) certificate at ½ + η* subsumes M3-iso at threshold η*, for every η₁
  and R. PROVED. Y0/matrix_v2.md §3 Q2.
- **NEW ASSET (Q4 pilot):** COMPUTED running means of ζ_K(½ + 2πik/log 2) approach the local factor B_2(½) for ζ, ℚ(i), ℚ(√−3) and
  ℚ(√−7). Y0/y0_ap_first_moment.out (5363bc6b), from Y0/y0_ap_first_moment.py (97cedfc6).
- **NEW ASSET (located infrastructure):** Telperion's `psd_form` and IntervalGramInertia emitters exist (A112, A113). They answer most
  of B110.
- **NEW BLOCKER (Q1 iv):** the reach bound κ(L) ≤ 2·#{off-line with γ ≤ T♯(L)} needs a Plancherel–Pólya absorption of the high
  off-line pieces, which is not written. Y0/matrix_v2.md §3 Q1 (iv).
- **NEW BLOCKER (Q1 E):** IntervalGramInertia is real-symmetric only and pinned to the v4.32.0 island; the DQ1 Lean env is v4.35.0.
  emit_interval_gram_inertia.py:55.
- **NEW BLOCKER (Q2):** the cost of a rigorous Arb ζ evaluation at 10¹³ off the critical line is unmeasured, and the RS remainder
  source is unread. Y0/matrix_v2.md §3 Q2 (B).

## 9. Lean statement layer (for the lead; nothing built here; no lean or lake run)

```lean
import Mathlib

namespace DQ1.Y0

/-- Lemma K(ii), abstract real form: a nonnegative form plus k terms of the shape 2·u·v
    (u, v linear) has negative index at most k. -/
theorem neg_index_le_of_rank_one_pairs {E : Type*} [AddCommGroup E] [Module ℝ E]
    (k : ℕ) (P : E → ℝ) (hP : ∀ x, 0 ≤ P x)
    (u v : Fin k → (E →ₗ[ℝ] ℝ)) (Q : E → ℝ)
    (hQ : ∀ x, Q x = P x + ∑ j, 2 * u j x * v j x)
    (V : Submodule ℝ E) [FiniteDimensional ℝ V]
    (hV : ∀ x ∈ V, x ≠ 0 → Q x < 0) :
    Module.finrank ℝ V ≤ k := by
  sorry -- for the lead: on V ∩ ⋂ ker (u j - v j), 2uv = ((u+v)^2 - (u-v)^2)/2 ≥ 0, so Q ≥ 0 there;
        -- negativity forces that intersection to be 0, whose codimension in V is ≤ k.

/-- Q6: the interval-Weyl step. If every entry of G is within w of M, then
    xᵀ(G − M)x ≥ −w (Σ|xᵢ|)² ≥ −n·w·‖x‖². -/
theorem interval_weyl {n : ℕ} (G M : Matrix (Fin n) (Fin n) ℝ) (w : ℝ) (hw : 0 ≤ w)
    (h : ∀ i j, |G i j - M i j| ≤ w) (x : Fin n → ℝ) :
    -(n : ℝ) * w * (∑ i, x i ^ 2) ≤ ∑ i, ∑ j, x i * (G i j - M i j) * x j := by
  sorry -- for the lead: |Σ xᵢ(G−M)ᵢⱼxⱼ| ≤ w(Σ|xᵢ|)² and (Σ|xᵢ|)² ≤ n Σ xᵢ² (Cauchy–Schwarz).

end DQ1.Y0
```

Faithfulness notes (WAVE4.md §2 R-vac, R-prec):
- Neither statement has an unused binder. Both are TRUE as written (the proof sketches are in the `sorry` comments).
- No `∫` appears, so the precedence bug cannot occur.
- Lemma K(i) (monotonicity in L) is a subspace inclusion and is not stated: it would be content-free. The analytic content of Lemma K
  (absolute convergence, the explicit formula) is not formalised; only its linear-algebra core is.
- `interval_weyl` is the load-bearing piece for Q6. Cauchy–Schwarz in the last step is the source of the factor n.

## 10. What is not new; not established; files

**Not new.**
- Weil's criterion RH ⇔ POS(L) ∀L, and the Krein/Pontryagin reading of the Weil distribution (classical; FROM MEMORY for the
  literature form; S4 §12.1 records it). Lemma K's upper bound is elementary and probably known in some form. The certifiable use
  (v) is the new part.
- Argument-principle verification of zeros (classical). AC10's comparison and the 10¹³ Arb plan are the new parts.
- First moments of ζ on vertical progressions (FROM MEMORY: Putnam, Li–Radziwiłł). Their use for P1's GAP is the new part.

**Not established.**
- Every Q-entry is PROPOSED. Only Lemma K (i)–(iii), (v) and AC10 are PROVED here; Q1 (iv) is SKETCH.
- The Q4 pilot is float at K ≤ 300, and the error term is unproved.
- Q2's cost and Q6's kernel time are unmeasured.
- The Telperion emitters were read, not run.
- The OLD rows carry X0's verbatim quotes and anchors without re-reading the gate files (X0 did the same from ATLAS v2).
- The verbatim column of §1a/§2a truncates long quotes; the full text is at the X0 line given.
- Families O-I to O-XI are located statements, not theorems, except for the PROVED instances named in each.

**Reviews read (md5, first 8 hex).**
- REVIEW_CORE_V15_DELTA 3e7e0693; REVIEW_DQ1_DIVE 079d10c5; REVIEW_KT74_DELTA ba83f6a1; REVIEW_KT75_DELTA e51829a5;
  REVIEW_LEAN_DQ1 e4e14877; REVIEW_PLAN_DQ1 1edd7c26.
- REVIEW_P1 6d519383; REVIEW_P2 af9bf132; REVIEW_P2_S14 5b52d05c; REVIEW_P3 d24f063a; REVIEW_P3_DELTA 3454f20d; REVIEW_P4 1444e925.
- REVIEW_P5 e909a59c; REVIEW_P5_DELTA 206b88e7; REVIEW_P5_A11 e570fc33; REVIEW_P5_A12 f6cade54; REVIEW_P5_FINAL 9ae4f16c.
- REVIEW_S1 79c36755; REVIEW_S1_DELTA 0f63d08e; REVIEW_S2 ac702e36; REVIEW_S2_DELTA 1fc3308e; REVIEW_S3 4acc87ec;
  REVIEW_S3_DELTA 08b98e9a; REVIEW_S4 03103ace; REVIEW_S4_DELTA ef18cfbc.
- REVIEW_X1 84b1b1aa; REVIEW_X1_D13 f739878a; REVIEW_X1_PILOT b7f4c8e0; REVIEW_X1_S1517 427b1cdc; REVIEW_X1_FINAL abf22096.
- REVIEW_X2 0445278e; REVIEW_X2_S10 73f3c3aa; REVIEW_X2_D13 1ea31cf4; REVIEW_X2_FINAL 6a150aea.
- REVIEW_X3 f9572d44; REVIEW_X3_DELTA 32773aa8; REVIEW_X4 e711f7e9; REVIEW_X4_DELTA 9d098af8.

**Files written (all in dq1/Y0/).**
- matrix_v2.md (this file).
- y0_ap_first_moment.py, md5 97cedfc6 (as run).
- y0_ap_first_moment.out, md5 5363bc6b.

**Rev 2 (bb REVIEW_Y0.md 50ce9595 applied; pre-edit copy Y0/matrix_v2_pre_bbfix_0b6d5a01.md).** Lemma K (v) density line; N-K1
(N_{γ>0} + N_real); AC10 compared at η*; anchors O-I (P2:30), O-VIII (S2:831/:848), O-XI (P4:822/:935, |a_n| ≤ 1 at :957);
O-IX T_op via P_{L′} with the ε → 0 limit; Q6 kernel-time caveat.

conjecture1_proved = False.
