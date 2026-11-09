# CLAIMS: obstruction-map paper ("What a Weil-type geometric proof of the Riemann Hypothesis must supply"), claim-to-source table (draft of 2026-10-14)

conjecture1_proved = False. This table is for the co-owner's accuracy review of `paper.tex`. It is not a report.

Every tagged claim in the paper carries an id (`[status | id]`), and this table maps that id to its source. Path prefixes:
- `G:` = `` (the geometry session, read-only; `A` = `ASSESSMENT_RH_2026-10-12.md`);
- `R:` = `` (the window session);
- `E:` = `[auditor's tree]/` (the formalization session);
- Lean files are under `[local path]` (names verified by grep at Arda commit 50b100025);
- `P` = `[local path]`.

Review column: **unrev** = AI, unreviewed; **same** = same-session check only; **AI** = cross-session AI review; **human** = author read-back.

## 1. Introduction (I)

| id | claim (short) | status | review | source | paper |
|---|---|---|---|---|---|
| I1 | Weil's proof via Hodge index on C×C; Grothendieck's derivation from RR | CITED | classical | RR paper §1 (`[local path]`) | §2.1 |
| I2 | Γ_m·Γ_n = q^min N_{\|m−n\|}; W_L = −ℓ × primitive Gram | PROVED, checked exactly | unrev | G:gate6/g6_ff_dictionary.md; A §11; script G:gate6/ffdict/t1_ns.py | §2.2 |
| I3 | fibres = pole terms; Δ² = 2−2g genus term; Lefschetz = explicit formula (≤1e−8) | PROVED+COMPUTED | unrev | A §11 gate-6 results; G:gate6/ffdict/ | §2.2 |
| I4 | Castelnuovo–Severi = Weil positivity; 6000 random divisors, 0 violations | PROVED+COMPUTED | unrev | A §11; G:gate6/ffdict/t2_cs.py | §2.2 |
| I5 | sign from ampleness of f₁+f₂ via RR; finite NS gives kernel; threshold L > rℓ/2 | PROVED | unrev | A §11 (incl. correction to exp 1) | §2.2 |
| I6 | FF floor is ℓ·Toeplitz staircase, exact 0 beyond threshold; ζ 6e−30 vs genus-8 0.02–0.9 | COMPUTED (arb brackets) | unrev | G:gate1/exp1_function_field.md; A §5.1; G:gate1/funcfield/ | §2.2 |
| I7 | Lemma A: Hodge index ⇔ CS ⇔ Connes criterion ⇔ RH on V | PROVED | AI (e9 item 6, CONFIRMED) | G:gate6/g6_transport.md; A §11; A §17 "Independent review results" item 6 | §2.3 |

## 2. Exact equivalences (E)

| id | claim | status | review | source | paper |
|---|---|---|---|---|---|
| E1 | RH ⇔ pole-free Weil positivity | KERNEL `RvMBridgePF.rh_iff_poleFree_weil_positivity` (rvm_bridge/lean/PFConverseC.lean) | registry object = shape `polefree_weil_converse` (RegRRChain.lean l.172): granted #729, judged, AI read-back #728 | P §3.1 | §3.2 |
| E2 | exact one-prime identity, 2L ≤ log 3 | KERNEL `Hodge1.re_weilForm_eq_archW_sub_prime` | AI (#715); theorem assumes only ĝ(i/2) = 0 (stronger than stated) | P §3.3 | §3.3 |
| E3 | pole-free positivity L ≤ 9/20 and ≤ 5493/10000 | KERNEL `Hodge1.weil_positivity_poleFree2_window45`, `..._window5493` | AI (#721); Lean kernel only | P §3.3; R:hodge1/gates/gate0.md | §3.3 |
| E4 | prime-free strip inequality, margin 3/100 | KERNEL `Hodge1.arch_strip_window45` | same (lead verified) | R:hodge1/gates/gate0.md "Phase 1 COMPLETE"; Hodge1_Window45.lean:237 | §3.3 |
| E5 | RH ⇔ positivity for supports not inside [−0.5493, 0.5493] | KERNEL `Hodge1.rh_iff_poleFree2_outside_window5493` | AI (#721) | P §3.3; Hodge1_RHReduction.lean:32 | §3.3 |
| E6 | negative controls q = 2.1, weight 1.05c₂ | KERNEL `certE5493_negative_control_q21`, `certE5493_negative_control_w105` | same | R:hodge1/gates/gate0.md "Phase 1b-B"; rvm_bridge/lean/Hodge1_Ldl5493Q.lean and sibling | §3.3 |
| E7 | prime content sits in even pole Schur scalar (S); margin 1.2e−3 (L=0.3466) → 4.3e−8 (0.549) | COMPUTED | same | R:hodge1/gates/gate0.md; R:hodge1/B/src/, R:hodge1/C/src/ | §3.3 |
| E8 | ‖P_S θ(2) P_S‖ = 1 | PROVED | same | R:hodge1/gates/gate0.md; A §2 item 5 | §3.3 |
| E9 | full one-prime positivity by structure: NO-GO | COMPUTED/assessment | same | R:hodge1/gates/gate0.md "Decision" | §3.3 |
| E10 | RR axioms + degree bound / domain ⇒ Hodge index | KERNEL `RRSquare.hodge_index`, `RRSquare.hodge_index_of_domain` | ported; registry objects = shapes `rr_square_hodge_index`, `rr_square_hodge_index_domain` (RegRRChain.lean l.117, l.133): granted, judged (nanoda run 38457305451), AI read-back. [e9-authored] | P §3.2; A §11 | §3.4 |
| E11 | countermodel on R³ | KERNEL `RRSquare.countermodel` | not a registry node | P §3.2 | §3.4 |
| E12 | collapse | KERNEL `RRSquare.collapse` | ported; registry object = shape `rr_square_collapse` (RegRRChain.lean l.149): granted, judged, AI read-back. [e9-authored] | P §3.2 | §3.4 |
| E13 | windows ⇒ RH; RH ⇔ windows exist | KERNEL `RvMBridgePF.rh_of_rr_windows` (#712), `RvMBridgePF.rh_iff_exists_rr_windows` (#726) | first: shape `rr_windows_imply_rh` (RegRRChain.lean l.179) granted; second: axiom-guarded, node MM_rr_windows_of_rh drafted (#735) and read back (#736), NOT yet granted/merged. [e9-authored] | P §3.2 | §3.4 |
| E14 | FF instances G2F5 / FK2 / FK3 | KERNEL `RRSquare.FF.G2F5_hodge`, `G2F5_model`, `FK2_hodge_fails`, `FK2_no_model`, `FK3_model`, `FK3_graphs_meet_negatively` | not registry nodes | weil_form_enclosure/lean/RRSquareFF.lean (names grepped) | §3.4 |
| E15 | λ_min = zero sum (300 zeros 88–98%), decay exp(−(60..80)L²), verification to height e^{2L} | COMPUTED | unrev | A §2 item 1; G:gate0/weil_ladder.md | §3.5 |
| E16 | HODGE-1 Schur margin ~exp(−57L²) | COMPUTED | same | R:hodge1/gates/gate0.md; A §2 item 5 | §3.5 |
| E17 | pole-free margins 0.8749, 1.188e−2, 7.54e−10, 1.54e−23, ≤1.24e−64 | COMPUTED (896 bits) | unrev | G:gate12/g12_extension_theory.md §3; G:gate12/ext/e3_margin_arb.py | §3.5 |
| E18 | dichotomy: (i) inf W = 0 under RH; (ii) −∞ with any off-line zero; ∀c: W + c‖g‖² semibounded on pole-free tests ⇔ RH | KERNEL for (ii) (contrapositive) and the ∀c equivalence, written W + c‖g‖² (δ at x = 0): `RvMBridgePF.rh_iff_poleFree_weil_semibounded`, `RvMBridgePF.rh_iff_poleFree_weil_shift_semibounded` (rvm_bridge/lean/PFSemibounded.lean l.300, l.309; registry shapes `polefree_weil_semibounded_iff_rh`, `polefree_weil_shift_semibounded_iff_rh` in RegSemibounded.lean); (i) sharpness inf = 0 remains PROVED in memo | registry MM_polefree_weil_semibounded / _shift_semibounded "proved", cross-session AI read-back (window session), operator grant; #732/#734, Arda main 9d1c7afe6 (names grepped there; not in the 50b100025 copy). Probably known, NO novelty claim | G:gate12/g12_extension_theory.md Thm 2; A §19.4; E:review_g12/REVIEW_g12_dichotomy.md | §3.5, §8 table, abstract |
| E19 | DH λ_min +5.16 … −3611 for X = 0..12, rate 0.6186 vs 0.6170 | COMPUTED | unrev | same memo; G:gate12/ext/e4_dichotomy.py | §3.5 |

## 3. Guards and fakes (G)

| id | claim | status | review | source | paper |
|---|---|---|---|---|---|
| G1 | DH definition (a(n) mod 5 = 0,1,κ,−κ,−1; κ = (√(10−2√5)−2)/(√5−1)); combination of L(s,χ), L(s,χ̄); FE; no Euler product | CITED | — | coefficient pattern and κ from G:gate0/dh_diagnostic/weil_arb.py `kappa()`, `dh_a()`; literature refs (DH 1936, Titchmarsh §10.25) **from my memory, not from a source file** | §4.1 |
| G2 | DH window failure at L ≈ 1.713 (+3.3e−30 at 1.71, −5.97e−30 at 1.715); 1.86 superseded | COMPUTED | unrev | A §8 near-kernel; G:gate3/g3_near_kernel.md; G:gate3/nearkernel/dhneg.py, dhz_refine.py | §4.1 |
| G3 | DH has zeros with Re s > 1 (Saias–Weingartner) | CITED (listing only) | — | A §10 gate-5 numerics; **bibliographic details of SW in the bib are from my memory** | §4.1 |
| G4 | DH end constant −0.62115, band \|t\| < 1.2116; ζ −5.3721834, \|t\| < 6.2898 | COMPUTED | unrev | A §15 Computation; G:gate10/g10_compute.md | §4.1 |
| G5 | FF DH1–DH3: DH1 four off-line zeros (two on), DH2 all four off, DH3 real off-line pair; each fails at predicted step | COMPUTED | unrev | G:gate1/exp1_function_field.md §2 (l.45–47); G:gate1/funcfield/run_dh_fail.py | §4.1 |
| G6 | FK5: roots (5±√5)/2, N_n > 0, d·a_d > 0 (d ≥ 5 proved, d ≤ 80 exact) | PROVED | same (lead by hand) | R:twoleg/B/local.md §1.4; R:twoleg/gates/gate0.md | §4.1 |
| G7 | FK table (P(T), max\|α\|/√q); FK3 passes Hodge, fails effectivity | COMPUTED | same | R:twoleg/B/common_ff.py; R:twoleg/B/out/b1_ff_model.txt; G:gate6/g6_ff_dictionary.md | §4.1 |
| G8 | Carlitz analogue indefinite where RH true, λ_min ≈ −1.55 d log q; Σ_χ d_χ\|â(χ)\|² | COMPUTED | unrev (formalization session) | A §4 Q2 addendum; E:q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md | §4.1 |
| G9 | partial-scaling Lefschetz square: derived, passes G2–G5, Gram = −Weil | COMPUTED | same | R:twoleg/gates/gate0.md finding 6; R:twoleg/C/design_i_partial_scaling.py | §4.2 |
| G10 | harness: 21/21 true curves pass, 3/3 off-circle fakes fail, FK3 separate | COMPUTED | same | R:twoleg/C/out/calibrate.txt line ~98; R:twoleg/C/harness.md | §4.2 |
| G11 | band: index ≈ 2Lr₀/π (4, 8, 12 at L=1,2,3 vs 1 for C₂/F₅); first negative squares 0.1072, 0.37161, 0.5958 | COMPUTED | unrev / same | A §8 arch polarization; R:scale1/gates/gate0.md; G:gate3/archpol/c4_negindex.py; R:scale1/B/band.py | §4.2 |

## 4. Obstruction results (O)

| id | claim | status | review | source | paper |
|---|---|---|---|---|---|
| O1 | cone thins at floor rate; slopes 1.00±0.05; Euler vs anti-Euler 3% | COMPUTED | unrev | A §5.2; G:gate1/exp2_cone_geometry.md; G:gate1/cone/ | §5.1 |
| O2 | RV basis exact diagonal, never nonnegative (19 dilations); BRS = zero sum | COMPUTED; CITED | unrev | A §5.3; G:gate1/exp3_interpolation.md | §5.1 |
| O3 | stack of norms: right group, no periodic orbits; premature | CITED/COMPUTED | unrev (citation not re-fetched) | A §4 Q1; G:gate2/q1_stack_of_norms.md | §5.1 |
| O4 | polarized dynamics: vacuous globally; prime kernel exact (1.8e−15); wrong arch term; smoothed sign only | PROVED+COMPUTED | unrev | A §4 Q2; G:gate2/q2_polarized_dynamics.md; G:gate2/q2/ | §5.1 |
| O5 | Div¹: Lefschetz numbers 0; p-term = classical Frobenius trace | PROVED; CITED | unrev | A §4 Q3; G:gate2/q3_div1_trace.md | §5.1 |
| O6 | Q_∞ = form of Burnol's H; inf spec = c_∞ (Beckner) | CITED (checked 1e−20) | unrev | A §8; G:gate3/g3_arch_polarization.md (Burnol math/9902080) | §5.1 |
| O7 | Q_∞ = c_∞‖g‖² + E_∞ (jump density e^{u/2}/sinh u) | COMPUTED (14 digits) | unrev | same; G:gate3/archpol/c1_identities.py | §5.1 |
| O8 | ground state ≈ truncated Φ; zeros match; W(Φ∗φ) = 0 regardless of RH; DH shares | COMPUTED | unrev | A §8 near-kernel; G:gate3/nearkernel/ | §5.1 |
| O9 | conductor operator = W_∞; semilocal sign changes 0.372/0.558/0.811; Eisenstein σ=1, ≥ 0.092; DH passes | PROVED+COMPUTED | unrev | A §8 coupling; G:gate3/g3_coupling.md; G:gate3/coupling/ | §5.1 |
| O10 | Lefschetz–Verdier local term 1/\|1−u\|_p, p^{v(u−1)}, conductor via Artin; well-definedness HKW §5.3; j_! = −Swan a GAP, not claimed | PROVED mod (L) and deperfection (corrected (T) proved in verify2) | same (2 referees) + AI (CONFIRMED MODULO) | R:lefschetz/STATUS.md; G:gate3/lv_referee/report.md; A §8 | §5.1 |
| O11 | τ_d > 0 if no zeros right of σ; Liu ⇒ d > 0.7499141; RH ⇔ τ_d > 0 ∀d > 0 (proved in memo; Lagarias cited for differenced functions) | PROVED (one-line justification added: τ_d → −∞ as σ → β⁻); CITED | unrev | A §10 gate-5 numerics; G:gate5/g5_dladder_numerics.md | §5.1 |
| O12 | intertwining shift exactly 1; Weil = d → 0 limit | PROVED; COMPUTED | unrev | A §9; G:gate4/g4_axis_half.md; G:gate4/axis/ | §5.1 |
| O13 | Theorem Q (maximal parabolics of split groups, trivial Levi data, spherical vector); 33 split + 23 cover cases NOT independent; script checks algebra, not normalisation; quasi-split → Hecke L; non-principal Arthur SL₂ CONJECTURED | PROVED | AI (CONFIRMED, scope narrowed; GL_n cuspidal Speh gap) | A §10 structures; A §17 "Independent review results" item 2; G:gate5/g5_dladder_structures.md; G:gate5/struct/s1_gk_quantisation.py | §5.1, KT9, Table 1 |
| O14 | continuous d only Krein; de Branges/LP encode θ; Krein–Langer count | PROVED+COMPUTED | unrev | A §10; G:gate5/struct/; E:krein_filter/KREIN_POSITIONS_FILTER_2026-10-12.md | §5.1 |
| O15 | genus log² growth archimedean; DH zero move changes D ≤ 1.1e−5 | COMPUTED | unrev | A §10 genus window; G:gate5/g5_genus_window.md; G:gate5/genus/wtrace.py | §5.1 |
| O16 | X(1): ζ only in ζ(s)ζ(s−1); CM prime kernel exact at 76 entries; sign in cusp term | PROVED+COMPUTED | unrev (citations from memory) | A §9 Hecke; G:gate4/g4_hecke.md; G:gate4/hecke/ | §5.1 |
| O17 | de Branges = damped Weil minus explicit term; edge = on-line measure; Schur product; heat flow only | PROVED; COMPUTED | unrev | A §11 zeta bridge + ffdict; G:gate6/g6_zeta_bridge.md; G:gate6/zbridge/; G:gate6/ffdict/t3_debranges.py | §5.1 |
| O18 | Cartwright stars reduce; signature (+1, −(n−1)); Weil margins −2e−14, −7e−22, −8e−26; lift blind | PROVED+COMPUTED | unrev | A §12; G:gate7/g7_local_stars.md, g7_prime_edge_complex.md, g7_frustration.md; scripts in G:gate7/ | §5.1 |
| O19 | CC square vs RR-□: undefined/prescribed/by fiat; excess intersection along Δ_B | CITED+PROVED | unrev | A §13; G:gate8/g8_cc_square.md | §5.1 |
| O20 | Lemma S step 1: graph coefficients zero on compact C_p × C_p | PROVED (elementary) | unrev (formalization session) | A §14 "Lemma S step 1"; E:lemma_s/LEMMA_S_STEP1_2026-10-13.md | §5.1 |
| O21 | SP ⇔ RR-□ ⇔ RH; 764 integer Euler products pass effectivity, fail positivity | PROVED; COMPUTED | same | R:scale1/gates/gate0.md Phase 0; R:scale1/B/similitude.md | §5.2 |
| O22 | Route J: nef stability; χ(nΘ+D) from Λ, Γ_R (1e−39); hyperbolicity ⇔ RH | PROVED+COMPUTED | same | R:scale1/gates/gate0.md Phase 1; R:scale1/J/jacobian.md, routej.py, zeta_hermite.py | §5.2 |
| O23 | CC Jacobian = Pic/R*₊ monoid, no ample/theta/RR/Rosati | CITED (read in full) | same | R:scale1/gates/gate0.md | §5.2 |
| O24 | compact Kähler + continuous flow impossible | PROVED | same | R:scale1/gates/gate0.md | §5.2 |
| O25 | SCALE-1: each of its five candidates supplies at most two of the three properties (footnote: after review, "pure (weight-graded) H¹") | survey | same | R:scale1/gates/gate0.md; A §13 SCALE-1; A §17 "Independent review results" item 3 | §5.2 |
| O26 | gate 9: four candidates (W, C, C1, C3) meet all three; none meets them for ζ while passing G1–G5; C4 no polarization | PROVED+COMPUTED | unrev | A §14 + synthesis; G:gate9/g9_automorphic.md, g9_charone.md, g9_foliated.md | §5.2, Table 1 |
| O27 | weight lemma (corrected: pure odd-weight H¹; does not exclude spectral realisation) | PROVED | AI (GAP; corrected) | A §17 "Independent review results" item 3 | §5.2 |
| O28 | Lemma C (corrected: Hodge-metric conformality; discreteness; per-prime ω_p); A4 frame-dependence noted | PROVED | AI (GAP; corrected) | A §17 "Independent review results" item 4 | §5.2 |
| O29 | Haar lemma | PROVED | AI (CONFIRMED) | A §14 foliated addendum; A §17 "Independent review results" item 5 | §5.2 |
| O30 | gate-9 "modulus versus phase" pattern | survey | unrev | A §14 synthesis | §5.3 |
| O31 | T_N ⪰ 0 ∀N ⇔ \|z_j\| = 1 for all phases | PROVED | same | R:twoleg/gates/gate0.md finding 1; R:twoleg/A/landscape.md §1.2 | §5.3 |
| O32 | per-place twists break G2F5 Hodge index 20/20, linear in θ; λ_max 2e−7–8e−6 at N(0,1e−6) | COMPUTED | same | R:twoleg/B/local.md §1.5; R:twoleg/B/b1_ff_model.py | §5.3 |
| O33 | local pieces reproduce Weil Gram; each local Gram indefinite (PSD part − constants) | COMPUTED | same | R:twoleg/gates/gate0.md finding 3; R:twoleg/B/local.md; b2_q_local.py | §5.3 |
| O34 | gluing obligation (K)+(E)+(H); gate-10 corner data = (H1), no sign | PROVED+COMPUTED | same | R:twoleg/gates/gate0.md finding 4; A §17 TWOLEG item 2 (not review item 2) | §5.3 |
| O35 | LY-1 twist invariance | PROVED | same (two agents cross-checked; NOT re-derived by the lead) | R:ly1/gates/gate0.md l.10 and "Why NO-GO" 3 | §5.4 |
| O36 | torus-wide HB fails from N = 3; zero 0.762805+1020.288158i (4e−29) | COMPUTED | same (lead, 30 digits) | R:ly1/gates/gate0.md; R:ly1/B/, R:ly1/A/scripts/z3.py | §5.4 |
| O37 | heat coupling rank-one Curie–Weiss; no feature at 0.2812 | PROVED (algebra) | same | R:ly1/gates/gate0.md item 4 | §5.4 |
| O38 | FS local two-leg base, disjoint graph divisors, no intersection theory | CITED | same | R:twoleg/gates/gate0.md finding 5; R:twoleg/A/landscape.md | §5.5 |
| O39 | Witt ghost intersections (1+min v_p) log p; Δ-row = Λ(n)n^{−1/2}; 852 pairs | PROVED (Dwork) + COMPUTED | same (lead reran) | R:twoleg/gates/gate0.md; R:twoleg/A/scripts/witt_graphs.py | §5.5 |
| O40 | ambient = A¹_Z ⊃ μ_∞, ruled, NS rank 2; Res = p^{φ(a)} (150 pairs); Arakelov cancellation; grafting fails | PROVED+COMPUTED | same (lead sympy) | R:twoleg/gates/gate1.md; R:twoleg/W2/witt_surface.md | §5.5 |
| O41 | FF calibration: W_S(S) reproduces Δ-row; dense in S×_k S via equal-char Teichmüller only | COMPUTED; CITED | same (not re-run by lead) | R:twoleg/gates/gate1.md; R:twoleg/W1/witt_ff.md, W1/scripts/ | §5.5 |
| O42 | TWOLEG trichotomy; missing absolute point Spec k (Borger: none known) | survey | same | R:twoleg/gates/gate1.md verdict | §5.5 |
| O43 | Bohr-torus Fourier split (k≠0 = primes, k=0 = arch+poles) | PROVED | AI (CONFIRMED, scoped) | A §15 charone; A §17 "Independent review results" item 1; G:gate10/g10_charone.md | §5.6 |
| O44 | twist-average λ_min −0.752 (arch −1.357); 4000 random θ negative | COMPUTED | AI (reproduced) | A §15; G:gate10/charone/g10c_checks.py | §5.6 |
| O45 | finite-S cutoff: end terms S- and twist-independent; remainder = unresolved Euler product | PROVED+COMPUTED | unrev | A §15 Computation; G:gate10/g10_compute.md; G:gate10/compute/ | §5.6 |
| O46 | FF end-place term identical to 1e−10 across true/fake; limit exists iff RH (10 cases) | COMPUTED | unrev | A §15 (T4 from computation); G:gate10/compute/p5_positions.py, p2_funcfield.py | §5.6 |
| O47 | end sees only Kronecker-line twists; exists for DH; end terms count (GOS) | PROVED+COMPUTED | unrev (GOS from memory) | A §15 theory/charone/verdict | §5.6 |
| O48 | Δ² δ-mass scheme-dependent: Lévy 5.37218 vs character 2.41509, gap π/2 + 2 log 2; invisible to Id_ε | PROVED+COMPUTED | AI (two numbers to 25 digits by window session) | A §18A, §18D; G:gate11/g11_delta_squared.md; G:gate11/g11a/delta2_numerics.py | §5.7 |
| O49 | c_∞ = −2ζ′/ζ(½) (FE identity); FF analogue holds for fakes (FK5) | PROVED; COMPUTED | unrev | G:gate11/g11_delta_squared.md §0–1 | §5.7 |
| O50 | conjugation symmetry; θ = 0 locally isolated (memo Prop 6) | PROVED | unrev | A §18C; G:gate11/g11_perprime_phases.md | §5.7 |
| O50b | θ = 0 only PSD point found: 3000 Haar-random θ + Powell runs at L = log 100, T^25; 65,536 sign vectors {0,π}^16 at L = log 54; global uniqueness (memo Prop 7) | COMPUTED; uniqueness CONJECTURED | unrev | G:gate11/g11_perprime_phases.md; G:gate11/perprime/ | §5.7 |
| O51 | Theorem N, topological form: fixed point of a leafwise conformal flow (α ≠ 0) on a compact Riemann-surface lamination ⇒ Euclidean leaf, χ_Co = 0 for some invariant transverse measure supported in the leaf closure | PROVED (Fact A + Candel 4.3) | cross-session AI review: CONFIRMED; the reviewer's independent proof avoiding Candel is itself unreviewed | R:referee/thmN/report.md items 1, 6; G:gate11/g11_spectral_foliation.md §2.2; candel.txt l.433–434 | §5.7, Table 1 |
| O51b | arithmetic reading "only K = Q" and the covering corollary: GAPS (verdicts by cross-session AI review). Reviewer's own arguments, unreviewed: naturality (dim H̄² = 1, Θ = α ≠ 0 ⇒ χ_Co = 0 for every K; conflict internal to the dictionary); cover does not inherit unique measure; ramified orbit obstructs α = 1 | GAP (stated as such, not used) | verdicts: cross-session AI review; replacement arguments: unreviewed | R:referee/thmN/report.md items 2–4 | §5.7, Table 1 (separate row) | **Superseded in v1.2: see V1.2-O51b.**
| O52 | independent of Thm N: Fact B (α = 1 ⇒ additive Haar; A_Q/Q^× is the leaf space); rotations never enter trace (8e−16); flat twists break Thm 4.1 400/400; G5 ⇔ Hecke characters | PROVED conditionally (Thm 4.1 hypotheses, twisted trace formula) + COMPUTED | unrev | A §18B; G:gate11/g11_spectral_foliation.md §2.3–2.5; G:gate11/spectral/ | §5.7 |
| O53 | extension family: Lévy + cδ only; no homogeneous extension | PROVED (elementary) | unrev | G:gate12/g12_extension_theory.md Thm 1; G:gate12/ext/e1_extension.py | §5.8 |
| O54 | principles table: torsor / FE fixes c_∞ no sign / RG no fixed point / Hecke torsor / local positivity 5.372 off / global iff RH | PROVED+COMPUTED | unrev | same memo §2 | §5.8 |
| O55 | prolate ≈ Gram (rms 3e−5, 204 eigenvalues); residual ζ 0.231 vs Gram 0.237 (corr 0.99996); DH 0.203; L(χ₅) 0.237 | COMPUTED | unrev | G:gate12/g12_prolate.md; G:gate12/prolate/ | §5.8 |
| O56 | W_sa\|Sonin ≤ 0 is Γ_R-only | CITED+COMPUTED | unrev | A §19.2; G:gate12/g12_prolate.md | §5.8 |


## 4b. After gate 12: three further tests (A), revision 3

All window-session work, same-session, unreviewed. Gate record R:next/gates/gate0.md.

| id | claim | status | review | source | paper |
|---|---|---|---|---|---|
| A1 | finite S does not fix δ at u = 1 (no compact open subgroup along R*₊); only Poisson self-duality of Z[1/S] pins it at c_∞ (FE, no sign; same for DH, χ₅) | PROVED (elementary) + CITED | same | R:next/semi/semilocal.md summary 1, §1 | §6 |
| A2 | W_S = ∫\|ĝ\|² dN_S; PSD ⇔ N_S′ ≥ 0, fails (N_S′(0) < 0); indefinite past S (λ_min −0.03 to −0.96); = Weil inside S | PROVED; COMPUTED | same | semilocal.md summary 2; R:next/semi/s3_harness_semilocal_form.py | §6 |
| A2b | W_S = W once S covers the window; semilocal Hodge-index phrasing with Δ² as input — RH-equivalent reformulations | KERNEL `RvMBridgePF.weilFormS_zero_eq_of_window`, `rh_iff_semilocal_positive`, `semilocalHodgeIndex_iff`, `rh_iff_semilocal_hodge_index` (SemilocalWeil.lean l.83, 96, 137, 152; Arda main 9d1c7afe6, #732) | [e9-authored]; not independent of the e9 review | names grepped on origin/main | §6 |
| A3 | gate-12 kill test passed by Gonek (C1: 0.2369 → 0.0069 at P = 9973, verbatim conventions, Gram rows 0.2369/0.2031; DH fails P ≥ 7) and the CCM zeta spectral triple arXiv:2511.22755 (C2: ~10³ better on ζ; on DH fails from [20,68] at L = 1.75 and at L ≥ 1.86 on [20,85], where the comparison window reaches the zero at 85.70; distinct from the restricted form's first failure at 1.713) | COMPUTED | same | semilocal.md summary 3–4, §0b table, l.213–215; s7_gate12_exact.py; out/s7_gate12_exact.txt l.48–51; s2_semilocal_phase.py, s5_ccm_spectral_triple.py | §6, KT8 |
| A4 | positions and sign decouple; convergence P → ∞ is RH or stronger | COMPUTED; general claim CONJECTURED | same | semilocal.md summary 5–6 | §6 |
| A5 | HODGE-2 margins 6.6e−5 (0.60), 2.3e−6 (0.65), 9.9e−8 (log 2), 3.3e−12 (log 5/2) ≈ exp(10.6 − 56L²) | COMPUTED (float64) | same | R:next/hodge2/hodge2.md summary 1; R:next/hodge2/src/ | §6 |
| A6 | prime content moves to pole-free step; p = 3 pinned 10²–10⁴× looser; no S-unit structure; DH positive up to log(5)/2: full-form λ_min 0.138 (0.60), 0.017 (0.75); pole-free 1.654 (0.60) | COMPUTED | same | hodge2.md summary 3–5; R:next/hodge2/out/lfun.txt l.32, l.78 | §6 |
| A7 | certificate at 0.60/0.65 at 20–40× 1b-B cost; infeasible past log 2; no Lean | COMPUTED (cost estimate) | same | hodge2.md summary 2, 6; R:next/gates/gate0.md | §6 |
| A8 | Z ⊗_S Z is the square, THH(Z) its derived Δ²; π_0 S = Z ⇒ rational collapse, no off-diagonal class, NS, Hodge index | PROVED (standard) | same | R:next/abs/sphere.md summary 1, §0–1 | §6, KT9 |
| A9 | weight flow = CC's Θ, spectrum integer Tate weights ⇒ Γ-factors only; Δ-row Λ(n) without n^{−1/2} | PROVED; COMPUTED (n ≤ 60) | same | sphere.md summary 2–3; R:next/abs/scripts/abs1_sphere.py | §6 |
| A10 | c_∞ = ψ(½) − log 2π − π/2; THH sees ψ(½) only; W2's −½ log 2π = half the MS-bar point (scheme choice) | PROVED + COMPUTED (20 digits) | same | sphere.md summary 4, §3.5 | §6 |
| A11 | FF calibration: π_0(A⊗_S A) = A⊗_{F_p}A, Hodge index reproduces Hasse (p = 5, 7, 101) | COMPUTED | same | sphere.md summary 5 | §6 |
| A13 | on the absolute-point route (heuristic), the missing base would need π_0 strictly below Z | CONJECTURED (heuristic) | same | R:next/abs/sphere.md summary 6; R:next/gates/gate0.md track 2 | §6 |
| A12 | net: sign from geometry, not RH-equivalent by collapse, on derived intersection numbers incl. Δ²; positions without signs / diagonal without square / flatness without arithmetic | survey | same | R:next/gates/gate0.md "Net" | §6, §7 |
| KT8 | kill test amended: also require a derived sign not RH-equivalent by collapse | adopted (lead) | same | R:next/gates/gate0.md track 1 | §7 |

## 5. Missing piece and kernel table (M, K)

| id | claim | status | review | source | paper |
|---|---|---|---|---|---|
| M1 | missing piece: semilocal/global construction coupling primes to ∞ with derived intersection numbers incl. Δ² and a sign from geometry, not from the δ constant; net after tracks 1–3: a sign derived from geometry, not RH-equivalent by collapse, on derived intersection numbers incl. Δ²; base with π_0 strictly below Z only under the labelled absolute-point heuristic | CONJECTURED (necessary target for a Weil/Grothendieck-type construction, §2.3 (i)–(v); no claim about other proof strategies) | — | A §19.3, §19.4; R:next/gates/gate0.md "Net"; R:next/abs/sphere.md summary 6; R:twoleg/gates/gate1.md; heuristic from R:next/PLAN.md | §7, abstract |
| K-dbn | Λ ≥ 0 | KERNEL root-namespace `dbn_newman` (dbn/lean/DBNNewman.lean l.218, after `end DBNSaddle`) | human read-back | origin/main grep after git fetch | §8 |
| K1 | full-class L ≤ 1/2 heavy module, not in CI, not registered | KERNEL (`weil_positivity_window_half`) | not counted | P §4 | §8 |

The kill tests (§7) and the obstruction table (Table 1, end of §5) are compiled from the claims above and carry no new claims. The kernel table (§8) restates E1–E14 plus `RvMBridge5.rh_implies_weil_positivity`, `RvMBridge9.weil_positivity_implies_rh`, `weil_positivity_prime_free_window`, `weil_positivity_window_two_fifths`, `cc_cor_2_3`, `dbn_newman`, `dbn_real_zeros_ge_2811857`, with review states from P §§2–4.

## Corrections used (paper §8)

DH 1.713 not 1.86 (A §8); gate-5 DH window and "if, not iff" (A §10); Q1 Lemma C holomorphic lead fails (A §8, R:lefschetz/STATUS.md); RR-□ derivation gap (A §11); gate-8 Grams pair non-Cartier classes (A §14); "mostly archimedean" refuted and p-line closed form asymptotic only (A §12, §13); Theorem Q / weight lemma / Lemma C in reviewed form (A §17); **gate-10 "Lemma C forces the Kronecker line" WITHDRAWN and not used** (A §18C; G:gate11/g11_perprime_phases.md lines 125, 270); FF threshold L > rℓ/2 (A §11).

## Claims I could not trace to a source file

1. **Bibliographic details from memory, not from any source file:** Davenport–Heilbronn 1936 (journal pages), Titchmarsh §10.25, Saias–Weingartner (journal, pages; the source only says "listing only"), Candel 1993 (journal, pages), the Fargues–Scholze arXiv number 2102.13459, the Hansen–Kaletha–Weinstein title, and the identification of DH as the χ(2) = i combination of L(s,χ), L(s,χ̄) (the code gives only the coefficients). These need checking before any release.
2. **Liu bibliography:** no paper reference for Liu's θ = 0.874957 appears in the sources I read; the paper cites the Lean formalization instead.
3. **"On the Jacobian of Spec Z", arXiv:2602.15941:** the title is in A §4 (line 107); the authorship as Connes–Consani is inferred from SCALE-1's "CC arXiv:2602.15941". Not re-fetched.
4. Everything else in the paper traces to the files listed above. I did not re-run any script; all numbers are as stated in the memos and gate records.

## Revision log (co-author accuracy check, 2026-10-14)

Source: `review_obstruction/coauthor_check.md`. This is an accuracy check by the co-author session, not independent review. Every item was applied; the PDF was rebuilt (24 pages).

| report item | change |
|---|---|
| 1 (error) O25, Table 1 gate-9 row | "at most two" now restricted to SCALE-1's five candidates. §5.2 now says four gate-9 candidates (W, C, C1, C3) meet all three and none meets them for ζ while passing G1–G5. Table 1 row and §8 Numerics sentence fixed. New O26 row text. |
| 2 (overstatement) M1, abstract, §6 | "Equivalently: an arithmetic absolute point" removed. M1 restated per A §19.3–19.4: the δ-term is one constant fixed by the FE, the saturated threshold, not the sign's source; for every c, pole-free W + cδ semibounded ⇔ RH. The missing piece is now derived intersection numbers incl. Δ² plus a sign from geometry. The absolute point appears only as a labelled heuristic analogy. Abstract rewritten the same way. |
| 2 (follow-on) E18, Thm 3.4 | Statement made unconditional per e9 AI review (A §19.4; F removable by the reviewer's sketch; o(e^{2δX}) wording); "probably known, no novelty claim" added. |
| 3 (overstatement) O13, KT9, Table 1 | Tag now says the 23 cover cases are not independent and the script checks algebra, not normalisation; quasi-split → Hecke L; Arthur SL₂ conjectured. KT9 and Table 1 restricted to maximal parabolics of split groups, trivial Levi data, spherical vector. |
| 4 (overstatement) KT9, Theorem N | KT9 now reads "under Deninger's dictionary (Theorem N: not a proved no-go here; unreviewed, independent review pending)". The list header now says "PROVED unless stated". Table 1 and the §6 opening say "under Deninger's dictionary". |
| 5 DH1 | "four zeros off the line, two on it". |
| 6 O50 | Split into O50 (local isolation, PROVED) and O50b (computed support: L = log 100 / 25 primes for random points and optimiser runs; L = log 54 / 16 primes for the 65,536 sign vectors; uniqueness CONJECTURED). |
| 7 O52 | Tag now "PROVED conditionally (Thm 4.1 hypotheses, twisted trace formula)". Text separates the Theorem-N-dependent claim (∞ an end) from those that do not depend on it. |
| 8 non-toric H¹ | Footnote at property (3): after review the relevant notion is a pure (weight-graded) H¹. The abstract now attributes the three-way obstruction to the window session's candidates. |
| 9 O11 | RH ⇔ τ_d > 0 ∀d attributed to the memo; Lagarias cited only for differenced functions. |
| 10 abstract, §1 review labels | "not reviewed by any human mathematician"; the only human review is the author's Lean read-back. |
| 11 O10 | Corrected (T) now noted as proved; open inputs are (L) and deperfection; j_! = −Swan noted as a gap not claimed; HKW cited for well-definedness (§5.3); Artin's formula uncited (classical). |
| 12 O28 | A4 frame-dependence note added. |
| 13 CLAIMS.md sources | Review items now cited as 'A §17 "Independent review results" item N'; O34 cites "A §17 TWOLEG item 2". |
| note O35 | Review label now "same-session (two agents cross-checked; not re-derived by the lead)". |
| note dbn_newman | Paper's kernel table now gives `DBNSaddle.dbn_newman`. |
| provenance | §8 Review and Provenance paragraphs label the check as "an accuracy check by the co-author session, not independent review"; the §8 corrections list records the four overstatements. |

## Revision log, revision 3 (Theorem N verdict and tracks 1–3, 2026-10-14)

| item | change |
|---|---|
| Theorem N review (R:referee/thmN/report.md, CONFIRMED-CONDITIONAL) | Theorem N (§5.7) restated in topological form, tagged "PROVED (Fact A + Candel 4.3); cross-session AI review" (O51). The K = Q reading and the covering corollary are described as GAPS (O51b) and not used; the naturality argument (χ_Co = 0 for every K; conflict internal to the dictionary) is stated. "Only for K = Q" removed everywhere except where reported as a gap. The "conditional on Theorem N: ∞ must be an end" sentence removed; replaced by "neither closed nor opened by N; reduces to gates 10–12". Table 1 Deninger row rewritten. |
| Kill test 9 | Theorem N removed from the no-go list. Added "a base whose π_0 is Z, such as the sphere spectrum" (A8). |
| New §6 "After gate 12: three further tests" | SEMI-1 (A1–A4), HODGE-2 (A5–A7), ABS-1 (A8–A11), net (A12), each tagged same-session/unreviewed. Two Table 1 rows added (semilocal objects; sphere spectrum). Abstract and §2.4 updated. |
| Kill test 8 | Amended: Gonek's product and CCM pass the gate-12 test, so a candidate must also supply a derived sign not RH-equivalent by collapse. |
| M1 / opening of §7 (missing piece) | Closing paragraph adds the net from R:next/gates/gate0.md; π_0 strictly below Z stated only under the labelled absolute-point heuristic. |
| §9 (limitations) Review paragraph and corrections list | Theorem N review recorded as cross-session AI review (window-session referee); post-gate-12 tests labelled same-session, unreviewed; two revision-3 corrections listed. |
| Length | 26 pages. |

## Revision log, revision 4 (second co-author accuracy check, 2026-10-14)

Source: `review_obstruction/coauthor_check_rev3.md`. This is an accuracy check by the co-author session, not independent review. Every item was applied; the PDF was rebuilt (26 pages).

| report item | change |
|---|---|
| N1 π_0 below Z stated flatly in §6 | Now "On the absolute-point route, which is a heuristic analogy (§7), the missing base would need π_0 strictly below Z ...", tagged CONJECTURED (heuristic), new id A13. The revision-3 log claim is now true. |
| N2 CCM citation | New bib entry `CCMtriple` (Connes–Consani–Moscovici, Zeta spectral triples, arXiv:2511.22755); A3 and kill test 8 now cite it. `CCM` (2310.18423) is still used only for the prolate operator (§5.8), which is correct. |
| N3 1.86 vs 1.713 | A3 now explains that 1.75–1.86 are where the spectral triple's comparison windows reach the off-line zero at 85.70 ([20,68] at L = 1.75; [20,85] at L ≥ 1.86; s7_gate12_exact.txt, semilocal.md l.213–215), and that this does not contradict DH's first restricted-form failure at 1.713. Corrections list in §9 records it. |
| N4 DH 0.138 | Relabelled "full-form λ_min = 0.138 at 0.60 and 0.017 at 0.75; larger on pole-free tests, e.g. 1.654 at 0.60" (hodge2/out/lfun.txt l.32, l.78). |
| N5 O51/O51b provenance | Tags now say the GAP verdicts are cross-session AI review while the naturality, ramified-orbit and Candel-free arguments are the reviewer's own and unreviewed; the naturality sentence in §5.7 says the same. |
| N6 Table 1 Deninger row | Split into two rows: Theorem N (fixed point ⇒ Euclidean leaf, χ_Co = 0 for some ν) and Deninger's dictionary (reviewer's naturality argument: χ_Co = 0 for every K). |
| N7 CLAIMS stale | O52 first clause removed; section numbers refreshed (kill tests §7, kernel table §8, M1 §7, K1 §8, KT8 §7). |
| N8 §9 "except the six items" | Now "except the six items it sent for review, Theorem N and the gate-12 dichotomy (both below)". |
| N9 attribution | §6 opening: gate 12 proposed the semilocal test; HODGE-2 and ABS-1 are credited to the window session's plan (R:next/PLAN.md). |
| optional: leaf support | Theorem N now says "supported in the closure of that Euclidean leaf" (Candel 4.3 OCR ambiguity). |
| optional: PR #732 | Not mentioned in the paper (unchanged); if added later it must read "draft PR #732, read-back pending, not granted; probably known". |
| optional: two checks | §9 Review now says "two accuracy checks by the co-author session ... not independent review". |

## Revision log, revision 4a (dichotomy kernel-checked, 2026-10-14)

| item | change |
|---|---|
| E18 now kernel-checked (#732/#734, Arda main 9d1c7afe6) | E18 tag changed from "PROVED; AI review" to KERNEL with `RvMBridgePF.rh_iff_poleFree_weil_semibounded` and `..._shift_semibounded` (names and statements verified on origin/main). The tag notes that the kernel version gives only W ≥ 0 under RH, so part (i)'s sharpness (inf = 0) stays PROVED in the memo. "Probably known; no novelty claim" kept. New row in the §8 kernel table, marked as on Arda main and not in the 50b100025 copy. Abstract sentence says "(kernel-checked; probably known)". §9 Review notes the kernel check (formalization session) and read-back (window session). Still 26 pages. |

## Revision log, revision 5 (e9 independent review)

Source: `[auditor's tree]/review_obstruction/REVIEW_obstruction_paper_2026-10-14.md`. This is an independent AI review by the formalization session (cross-session). Items touching Lean that session authored are marked [e9-authored] and are not independent of it. It is not human review. Lean names were re-verified on Arda origin/main 9d1c7afe6 after `git fetch` (in [Arda checkout]). The PDF rebuilt at 28 pages with no overfull boxes.

| review item | change |
|---|---|
| R1 scope (REQUIRED) | Retitled "What a Weil-type geometric proof of the Riemann Hypothesis must supply: an obstruction map from machine-checked and computational experiments". Scope sentences added to the abstract, to §2.3 ("Scope." after items (i)–(v)) and to the M1 tag (necessary for a construction of the §2.3 type; no claim about other proof strategies; an analytic proof need not supply Δ²). |
| L1 | `DBNSaddle.dbn_newman` → `dbn_newman` (root namespace; verified DBNNewman.lean l.218, after `end DBNSaddle` at l.215). |
| L2 | E1, E10, E12, E13 tags and kernel-table rows now name the granted, judged, read-back registry objects as the RegRRChain shapes `polefree_weil_converse`, `rr_square_hodge_index`, `rr_square_hodge_index_domain`, `rr_square_collapse`, `rr_windows_imply_rh` (all verified on main); the RRSquare.* names are given as the ported originals. |
| L3 | §2.3: Lemma B is "kernel-checked in its windows form (`RvMBridgePF.rh_iff_exists_rr_windows`, with `collapse`)". |
| L4 (optional) | E2 tag notes the theorem assumes only ĝ(i/2) = 0. |
| L5 | E13 and kernel row: `rh_iff_exists_rr_windows` registry node drafted and read back (#735/#736), not yet granted. |
| L6 | New A2b with the SemilocalWeil theorems (verified on main), tagged KERNEL, RH-equivalent, e9-authored, not independent. |
| B1(a) | Dichotomy tag: KERNEL for (ii), as the contrapositive, and the final sentence. |
| B1(b) | Convention paragraph added in §3.1 (δ at u = 1 multiplicatively = x = 0 additively; adds c f(0) = c‖g‖²); the dichotomy now says W + c‖g‖². |
| B1(c)/E2 | Yoshida, Adv. Stud. Pure Math. 21 (1992) 281–325, added and cited ("compare Yoshida; we have not checked that he states this"); "probably known; no novelty claim" kept. |
| B4 (optional) | O11: one-line justification for "iff over all d > 0". |
| C2 | §7 now defines "not RH-equivalent by collapse": the sign must be established without passing through Weil positivity; existence must not follow from RH by collapse / rh_iff_exists_rr_windows. |
| E1 | CCArch: Selecta Math. 27 (2021), Paper No. 77, doi 10.1007/s00029-021-00689-4. |
| E3 | Cartwright: "Dustin Cartwright", Combinatorial tropical surfaces, arXiv:1506.02023. |
| E4 | Deninger22 title and journal (Ann. Sc. Norm. Super. Pisa Cl. Sci.); CCJac title "On the Jacobian of \overline{Spec Z}". |
| E5 | Liu: B. Liu, Slightly improved zero-free half-planes for the quasi-Riemann hypothesis, arXiv:2610.12234 (2026) (title from the QRH paper's bib). Arda and riemann-hypothesis-lean marked as public repositories; RHLean gives concept and v1.0.1 DOIs; Arda bib notes later results cited at main 9d1c7afe6. |
| Provenance | §9 Review: "Revision 5 incorporates an independent AI review by the formalization session (cross-session). Items touching Lean that session authored are marked ... not independent. It is not human review." Corrections list has a revision-5 bullet. |
| [TO FILL] | None present in paper.tex or CLAIMS.md (grep). |
| D1, D2, B2, B3, B5, B6, C1 | Reviewer found these fine; no change. |
| E6 | Classical references still unchecked against external records (noted; unchanged). |

## Version 1.1 additions (ids prefixed V1.1- to avoid clashing with earlier review-item ids)
Reviewed by: e9's independent cross-session AI review of the v1.1 text ([auditor's tree]/review_obstruction/REVIEW_obstruction_paper_v1.1_2026-10-14.md; accept with revisions; S1 narrowing applied) and the co-author accuracy check (review_obstruction/coauthor_check_v1.1.md; not independent). Only the EP5/EPQ2 zeros were recomputed across sessions.
| id | claim | status | source |
|---|---|---|---|
| V1.1-B1 | EP5/EPQ2 off-line zeros; 18 for EP5 in 1/2<σ≤1.2, t<200 | COMPUTED; three zeros recomputed by both sessions | R:bridge/B1/t3b_epstein_zeros.py; R:search2/M1/s1b_toeplitz_and_epq2.py |
| V1.1-B2 | EP5 = two-leg theta graph zeta; = E(i√5,s) up to 5^{s/2}/(2ζ(2s)) | PROVED by inspection | R:bridge/B1; R:search2/M2 §4 |
| V1.1-B3..B6 | theta-square: FF calibration fails; not an RR-square model; Δ² from Poisson = FE identity; EP5 has theta-type h⁰ + exact RR | PROVED/COMPUTED | R:bridge/B1/theta_square.md |
| V1.1-B7..B8 | Fesenko = Landau; Suzuki: sign from GRH; ζ never a pole within FRS; FF calibration fails | CITED-READ (Suzuki arXiv only)/PROVED/COMPUTED | R:bridge/B2/fesenko.md |
| V1.1-B9 | multiplicative PD/ID: σ>1 only; strip failure (proved under RH, numerical otherwise); collapses | PROVED/CITED-READ/COMPUTED | R:search2/M1/mult_positivity.md |
| V1.1-B10 | Hurwitz approximants fail at convergence; EP5 Jensen numerically hyperbolic d≤8,n≤400 | PROVED (classical)/CITED-READ/COMPUTED | R:search2/M2/approximants.md (+ addendum) |
| V1.1-B11 | Maass–Selberg pole/zero bookkeeping | PROVED (elementary) | this paper |
| V1.1-B11b | "only near the edge" reading; Sarnak04 zero-free region | CONJECTURED; UNVERIFIED | this paper |
| V1.1-B12 | synthesis, among the mechanisms tested, "all the way to Re s = 1/2" | survey; recorded by 23 (§23.1), not checked by it | R:search2/gates/gate0.md |
| V1.1-KT12, KT13 | kill tests: sums of Euler products; reaching the line | — | this paper |

## Version 1.2 additions and changes (ids prefixed V1.2-; paper ids in brackets)
Reviewed by: session bb (cross-session AI review, not human). Change list: obstruction/V1.2_CHANGES.md; application map: obstruction/V1.2_APPLIED.md. conjecture1_proved = False.
| id | claim | status | source |
|---|---|---|---|
| V1.2-B1 [B1] | EP5/EPQ2 zeros; the "18" off-line count removed from the tag | COMPUTED; zeros recomputed by both sessions | as V1.1-B1 |
| V1.2-B1b [B1b] | EP5: 35 off-line zeros, 0.5001 < σ ≤ 1.2, 0 < t ≤ 200; earlier 18 incomplete; = 31 with σ > 0.6 (Arb-boxed by T) + 4 in (0.5001, 0.6] (float, two sessions) | COMPUTED; ARB for the 31 (arb_fakes, unpushed branch wall2/telperion-fakes); bb CONFIRMED | wall1/C/counts.md; wall1/C/out/tables.md; [auditor's tree]/review_wall1_C/REVIEW_wall1_C_2026-10-14.md; wall2/T/report.md §1b; wall1/gates/gate0.md |
| V1.2-B1c [B1c] | lowest EP5 off-line zero 0.932969697485 + 15.668249531278i | COMPUTED; 30 digits by bb; ARB (T's arb_fakes, bb-reviewed); lowest with σ ≥ 0.51 by X1 arb_slivers (bb spot-check) | wall2/H/README.md §1; wall2/T/report.md §1a; wall2/X1/arb_slivers.py, wall2/X1/out/arb_slivers.*; [auditor's tree]/review_wall2_T/REVIEW_wall2_T_2026-10-14.md |
| V1.2-FE [§7 EP5/EPQ2 display] | Λ(s) = Λ(1−s), root number +1, for EP5 and EPQ2; relative residual ≤ 5e-43 | COMPUTED, cross-session (bb) | [auditor's tree]/review_fakes/REVIEW_fakes_EP5_EPQ2_2026-10-14.md §(a) |
| V1.2-B3 [B3] | "Spec Z̄ over its own generic point does not exist" marked definitional/heuristic | HEURISTIC (bb) | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md §5 |
| V1.2-B6b [B6b] | h⁰ ≥ 0 and h⁰(D) − h⁰(K−D) = deg D hold for every positive lattice (Poisson), so EP5 satisfying them is automatic | PROVED (Poisson summation); COMPUTED to 3e-39 (both forms + 6 random lattices); bb | [auditor's tree]/review_fakes/REVIEW_fakes_EP5_EPQ2_2026-10-14.md §(b) |
| V1.2-B7 [B7] | Fesenko–Suzuki collapse modulo hypotheses (no real zeros in (1,2); simple zeros + moment bound) | CITED-READ; bb SOUND | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md §4 |
| V1.2-B9 [B9] | ID break is Σ p^(−σ) < ∞; Bohr–Jessen survives to σ > 1/2, density only; FF Bohr–Jessen degenerate; EPQ2 Φ ≥ 0 proved analytically (shortest vector Q = 2, w = 2π/√5 > 2) | PROVED/CITED-READ/COMPUTED; bb R3; Φ proof by bb | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md R3; [auditor's tree]/review_fakes/REVIEW_fakes_EP5_EPQ2_2026-10-14.md §(c); search2/M1/mult_positivity.md |
| V1.2-B10 [B10] | Gonek Thms 3.5/5.1: RH ⇒ approximation ⇒ finitely many zeros right of 1/2 + C log log t / log X; fixed half-plane equivalence classical | PROVED (classical)/CITED-READ; bb R2 | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md R2; search2/M2/approximants.md |
| V1.2-B12 [B12] | pointwise crossings (classical region; Liu, unrefereed) stop at a zero-free region / quasi-RH half-plane; v1.1 universal WITHDRAWN | survey; bb R1 as corrected | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md R1; [auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md §0 |
| V1.2-B13 [B13] | density crossing: specificity to every σ > 1/2 in measure only (Carlson, Selberg; Lee 2014 Thm 1.3; Kaczorowski–Kulas; Nakamura–Pańkowski 2012; Lee JMAA 2020; Broucke (R)+(F); DMV robust, not exact); requirement amended (WALL-2) | bb §5 text verbatim; CITED-READ/CITED-ABS as tagged | [auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md §5; [auditor's tree]/review_wall2_H/REVIEW_wall2_H_2026-10-14.md; wall1/A/density.md §6; refs wall1/A/refs/ |
| V1.2-O51b [O51b] | arithmetic reading GAP; covering corollary replaced by Corollary N′ (dynamical Riemann–Hurwitz: singular cone-2πe metric, or leave the manifold/functorial class); 2204.02714 (2.10) citation withdrawn (gate-11 memo) | GAP / PROVED-WITH-CORRECTED-SCOPE (bb) | thmN_gap/corollary_fix.md; thmN_gap/multiplier_check.py (illustrative); [auditor's tree]/review_thmN_gap/REVIEW_corollary_N_prime_2026-10-14.md; [auditor's tree]/review_thmN_gap/cone_check.py |
| V1.2-W1 [W1] | density o(T) at every σ > 1/2 separates ζ from EP5/EPQ2/DH | CITED (Kaczorowski–Kulas CITED-ABS); bb SOUND | wall1/A/density.md; [auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md |
| V1.2-W2 [W2] | (R)+(F) sufficient (Broucke Thm 1.3); ζ(1+c·6^(−s)) counterexample; fakes lack (R), σ* ≈ 1.1339 / 1.1204; FF lacks (F), KT2 vacuous | CITED-READ/PROVED/COMPUTED (bb) | wall1/A/density.md §2–3; [auditor's tree]/review_wall1_A/r1_sigma_star.py, out_sigma_star.txt |
| V1.2-W3 [W3] | DMV: (R), θ-weak (F), density for α > (1+θ)/2, off-line zeros; θ > 1/2 only; not Broucke's Thm 6.3 system | CITED-READ via Broucke §6.2; bb | wall1/A/density.md §1.3, §4; wall1/A/refs/2409.10051.txt; wall1/gates/gate0.md |
| V1.2-W4 [W4] | amplification ≡ RH given density (Bagchi); SR restates nonvanishing; fakes strongly universal; d → 0 GAP; "sharpest statement" withdrawn | CITED-READ (via Nakamura–Pańkowski, Pańkowski)/FROM MEMORY (Bagchi originals)/PROVED; bb | wall1/B/amplification.md; [auditor's tree]/review_wall1_B/REVIEW_wall1_B_2026-10-14.md |
| V1.2-W5 [W5] | track C counts; N ~ cT with c ≈ 0.12/0.12/0.02 at σ0 = 0.7; no exponent at σ0 = 0.55/0.6 | COMPUTED (float); bb CONFIRMED | wall1/C/counts.md; [auditor's tree]/review_wall1_C/REVIEW_wall1_C_2026-10-14.md |
| V1.2-W6 [W6] | F1 would-suffice: one off-line zero forces ≥ T^(θ*+δ) zeros; ⇔ SR ⇔ RH per disc | PROVED (elementary); bb SOUND | wall2/F1/effective.md §0, §2; [auditor's tree]/review_wall2_F1/REVIEW_wall2_F1_2026-10-14.md |
| V1.2-W7 [W7] | model probability exactly 0 (Prop. A); missing ingredient is a LOWER bound; tools give upper bounds; I_σ(L) | PROVED (trivial)/COMPUTED (float; bb reproduced) | wall2/F1/effective.md §3; wall2/F1/out/f1_ldp.txt; wall2/gates/gate0.md |
| V1.2-W8 [W8] | EP5 q ≈ 2.05e-4; four Arb Rouché recurrences; τ = −14317/1000 maps onto the 15.668 zero | ARB (bb SOUND)/COMPUTED | wall2/F1/f1_arb_rouche.py, wall2/F1/out/f1_arb_rouche.txt; wall2/F1/f1_tel_winding.py; wall2/F1/out/f1_ep5_frozen.txt |
| V1.2-W9 [W9] | HT(3/4) target; implied by Lindelöf (Halász–Turán); every polygon fake fails it | CITED-ABS / FROM MEMORY (bib)/PROVED; bb SOUND | wall2/F2/ladder.md §4; [auditor's tree]/review_wall2_F2/REVIEW_wall2_F2_2026-10-14.md |
| V1.2-W10 [W10] | window (3/4, 0.875]† or (3/4, 1) classically; † provenance (7/8 OpenAI, θ0 Liu: unrefereed; Lean replays); FF fakes q = 8, 11 satisfy HT(3/4) | COMPUTED (bb confirmed); provenance per registry | wall2/F2/ladder.md (provenance box, §0 item 4); wall2/F2/f2_ff_fakes.py, wall2/F2/out/f2_ff_fakes.txt; [auditor's tree]/review_wall2_F2/r1_ff_fakes_check.py |
| V1.2-W11 [W11] | "finitely many off-line zeros" does not collapse to RH by a known route | PROVED (reading of hypotheses); bb | wall2/F2/ladder.md §3 |
| V1.2-W12 [W12] | Selberg zeta calibration: real exceptional zeros in (1/2,1); (R)/(F) UNVERIFIED; Selberg ⇒ integrality withdrawn | FROM MEMORY (standard); bb spot-check wording | wall2/F2/ladder.md §0 item 5, §3(c), review items 10–11; wall2/gates/gate0.md |
| V1.2-W13 [W13] | BZ: Euler product, (R), exact zero set {ρ, ρ̄}, β = 0.85 beyond its line in theory; (F) at θ = 1/2 CONJECTURED, seed-dependent (x^0.7 to 1e6 in bb's seeds) | PROVED/COMPUTED/CONJECTURED; bb | wall2/H/README.md (BZ); wall2/H/beurling.py, bz_audit.py; [auditor's tree]/review_wall2_H/REVIEW_wall2_H_2026-10-14.md, out_r6_bz085.txt, out_r7_bz_Ncheck.txt |
| V1.2-W14 [W14] | EPQ2 a(1) = 0 caveat: σ > 1 zeros dominate its σ0 = 0.8 count and drive its first negative Li | PROVED/COMPUTED; bb | wall2/H/README.md §1, §4; wall1/gates/gate0.md |
| V1.2-W15 [W15] | X1: tempered ceiling; Duke/ELMV EP5-blind; Deuring box heights (float) | CITED/COMPUTED; bb | wall2/X1/homogeneous.md; [auditor's tree]/review_wall2_X1/REVIEW_wall2_X1_2026-10-14.md |
| V1.2-W16 [W16] | X2: Euler-product lifts cyclic (Dan–Guo); polydisc blind to FE and integrality; Báez-Duarte separates ζ from EP5 at Arb level, 4% margin | PROVED/ARB (arb_fakes, unpushed branch); bb | wall2/X2/polydisc.md §0, §7; [auditor's tree]/review_wall2_X2/REVIEW_wall2_X2_2026-10-14.md; [auditor's tree]/review_baez_duarte/ |
| V1.2-W17 [W17] | X3: ζ not definable at unbounded height; Bohr dichotomy; count HEURISTIC; Gonek "FE inert" GAP | CITED-READ/PROVED/HEURISTIC; bb | wall2/X3/ominimal.md; [auditor's tree]/review_wall2_X3/REVIEW_wall2_X3_2026-10-14.md |
| V1.2-W18 [W18] | first negative Li: EPQ2 246, EP5 5713 (bb-reproduced; T's ARB), DH 328997 (same-session, float); tautological; finite Li prefix fake-compatible | COMPUTED/ARB (arb_fakes, bb-reviewed) | wall2/H/README.md §4; wall2/H/li_analysis.py, wall2/H/out/li_analysis.txt; wall2/T/report.md §2; [auditor's tree]/review_wall2_H/out_r4_li.txt |
| V1.2-W19 [W19] | track T: Arb boxes and counts to T = 1000, knife edge, negative Li; the two function-level emitters (winding_box_zero; grid_modulus_nonvanishing, numeric) rejected every fake, the others are not function-level tests; li_rung_certificate provenance gap, not a soundness bug; Ramification KERNEL; arb_dh winding not rigorous (fixed, #740); paper uses no arb_dh | ARB (arb_fakes; bb core SOUND); KERNEL (decide) | wall2/T/report.md; wall2/T/TOOLS.md; [auditor's tree]/review_wall2_T/REVIEW_wall2_T_2026-10-14.md; branch wall2/telperion-fakes in [Arda checkout] |
| V1.2-W20 [W20] | net: the missing piece is a LOWER bound on near-coincidences at probability T^(−c); ingredients FE, integrality, ζ-strength (F) | survey; gate records bb-reviewed | wall2/gates/gate0.md; wall1/gates/gate0.md |
| V1.2-KT13 | kill test 13 amended: pointwise, not only in measure; DMV qualifier; vacuous FF test | adopted (track A + bb fixes 3, 4) | wall1/A/density.md §6; [auditor's tree]/review_wall1_A/REVIEW_wall1_A_2026-10-14.md §5 |
| V1.2-KT14 | calibration polygon; refutes only; no ζ-strength (F) fake known; former KT16 folded in | adopted (gate0 "CORRECTED") | wall2/gates/gate0.md; wall2/PLAN.md; wall2/X3/ominimal.md §6 |
| V1.2-KT15 | definability; uniform almost periodicity | bb-endorsed wording, verbatim | wall2/X3/ominimal.md §6; wall2/F2/ladder.md §3 |
| V1.2-KT17 | tempered / unitary-axis ceiling | reviewed wording, verbatim | wall2/X1/homogeneous.md §6 |
| V1.2-KT18 | Bohr-lift test | bb's wording, verbatim | wall2/X2/polydisc.md §5.2 |
| V1.2-KT19 | support test, scoped to density-o(T) objects; escape clause ⇔ RH | rescoped per bb | wall2/F1/effective.md §5 |
| V1.2-Liu | Liu tagged as an unrefereed preprint (O11, B12, W10, bib) | bb R4(b) | [auditor's tree]/review_search2_bridge/REVIEW_search2_bridge_trichotomy_2026-10-14.md R4 |

## Version 1.2 review fixes (bb's v1.2 review, [auditor's tree]/review_v12/REVIEW_obstruction_v1.2_2026-10-14.md)
| id | change | status | source |
|---|---|---|---|
| V1.2-KT14 (rev) | BZ's refutation in the Killed list is now "conditional on BZ's (F) at θ = 1/2, CONJECTURED; W13" | review R1 | [auditor's tree]/review_v12/REVIEW_obstruction_v1.2_2026-10-14.md; wall2/H/README.md (BZ) |
| V1.2-Provenance (rev) | session bb described as a fourth AI session set up as an auditor, distinct from the geometry, window and formalization sessions, with files stored under E:; caveat that bb's review of its own adopted wording (B13, KT15, B10 Gonek, B9 Bohr–Jessen) is not independent | review R2 | as above |
| V1.2-B1c (rev) | X1 arb_slivers check: "checked by session bb in correspondence (no report file)" | review nit | as above |
| V1.2-O51b (rev) | branch set stated as a finite union of closed orbits and fixed points; table row exit renamed "profinite-isotropy" | review nit | as above; thmN_gap/corollary_fix.md §1 |
| V1.2-§7 opening (rev) | "stop at or near the pole" restricted to the mechanisms tested in §7 | review nit | as above |
| V1.2-W13 (rev) | "x^0.7 in some of session bb's seeds" | review nit | as above; [auditor's tree]/review_wall2_H/out_r7_bz_Ncheck.txt |
| V1.2-bib (rev) | Halász–Turán title verified; Dan–Guo J. London Math. Soc. (2) 103 (2021) 1–34; Zagier 1981, Bagchi 2006, Báez-Duarte 2003 added and cited (KT17, W16); RHLean footnote on the bundled superseded arb_dh winding code | review nits | as above |
