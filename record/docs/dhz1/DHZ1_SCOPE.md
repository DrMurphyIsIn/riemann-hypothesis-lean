# DHZ-1: kernel-checked off-line zeros of the EP5 and DH fakes -- scoping plan (v1, 2026-10-23)

By dhz1-scope-o, for the lead. This is a proposal. Nothing is built until bb has reviewed this scope and the user has
approved it. The kill test in section 7 is **KT-DHZ1 v1 (proposed)**; it is not in force until the user says so.

**v2 (2026-11-02), bb REVIEW_DHZ1_SCOPE 078ded9c updates U1–U4 applied; the user selected DHZ-1 on 2026-11-02.**
**USER DECISIONS (2026-11-02):** KT-DHZ1 v2 APPROVED for **EP5 ONLY** (DH target 2 deferred). The FE is to be **PROVED, NOT
cited**: the FE-CITED fallback is REFUSED. If R2 overruns, it counts against K-1 (10 days); stop and report. The
"PLANS ONLY until 10-28" status below is STALE (U4). The build still waits for the user's approval of KT-DHZ1 v2 (§7).

**Round status (historical, 2026-10-23): PLANS ONLY.** Nothing is executed before Wed
2026-10-28, 16:00 ET, when usage limits reset. This round is reading and writing only: no Lean or lake runs and no long
numerical jobs (a short mpmath check of a zero's location is allowed).
- **Disclosure.** Two Lean probes and a few minutes of numerical scans were run BEFORE that instruction reached me:
  - the contraction lemma, at both pins;
  - the 18-module port of Arda's Euler-Maclaurin island to d13f23b;
  - the disc -23 grid scan.

  Their results are kept below, labelled PROBED (pre-instruction), because they were observed. They are NOT
  load-bearing: they are scheduled again as the first build tasks P0-a and P0-b (section 6), and the plan stands on the
  P0 re-runs.
- After the instruction, only short mpmath checks were run (data/dh2442_check.py, about 3 s).

v1 adds the **second target** the lead requested for Q78 (Q78_SCOPE.md KT-Q78 item 4b, md5 86fc9125…): the
Arb-certified DH zero above 7/8, at σ ≈ 0.89775, t ≈ 2442.530 (section 3.4). v0 is kept as DHZ1_SCOPE_v0_b3474a9f.md.

conjecture1_proved = False. **This is not progress on RH.** A zero of a function that is not zeta says nothing about
zeta's zeros. What DHZ-1 would add is a *barrier made into a theorem*: today the zoo fakes of CORE's closure rule are
certified only numerically (Arb). A kernel-checked fake turns "any argument that uses only the properties this fake
shares with zeta cannot prove RH" from a numerical observation into a Lean theorem.

Labels, as in HCN_SCOPE.md:
- **PROVED**: a kernel-checked Lean declaration that already exists. That means one of three things: Mathlib at the
  pin; the HCN/CN-1 tree at hcn/lean; or Arda's zeta_reflection island on origin/main af4fde89.
- **PROBED (pre-instruction)**: compiled here on 2026-10-23, in dhz1/probe/, before the plans-only
  instruction arrived. Not load-bearing; re-run as P0-a / P0-b.
- **CITED-READ**: read at source (file and line given).
- **COMPUTED**: an mpmath or Arb script of ours, in dhz1/data/. These are not proofs.
- **INFERRED**: our reasoning.
- **FROM MEMORY**: not checked at source and not load-bearing.

Canon read to EOF before writing:
- CORE.md v2026-10-19.14 (md5 9b58f3f3d2b1f2d8bde108f2845aaea1): the closure rule, the zoo, and P* in degree 1.
- KT_INDEX.md v.8.2 (md5 a8a9d4dd39a45f55d7ee6ca5a128dceb): KT4 names the DH zero; KT12 is EP5/EPQ2; KT54 is DH
  rigidity; KT73 is KT-SYN.
- SYNTHESIS.md v5 (77d6840902dcc3704e5d958741334c4c) section 5.

All file reads are from my own fresh worktree, [Arda checkout], detached at origin/main
af4fde8972eb6d4e78c7d9a95933b18b81adf52d. I did not use [the shared Arda checkout].

--------------------------------------------------------------------------------------------------------------------

## 0. Summary and recommendation

- **Which F: EP5.** It is the Epstein zeta function of x^2 + 5y^2 (discriminant -20, class number 2). It is already
  the zoo's "EP5" in CORE's closure rule. In Lean it is defined from Mathlib primitives as
  `F(s) = ζ(s) L(s, χ₋₂₀) + L(s, χ₋₄) L(s, χ₅)`.
  - The off-line zero is ρ = 0.932969697485414104762827571862 + 15.6682495312784723623949315209 i (COMPUTED,
    mpmath dps 50). It agrees with the bb-reviewed Arb box already on main: [0.923, 0.943] × [15.658, 15.678], winding 1.
  - Among the candidates, EP5 is the one whose missing Selberg-class property is EXACTLY the Euler product (section 1):
    - its coefficients a(n) = r_Q(n) are non-negative even integers, and F/2 has a(1) = 1;
    - F/2 satisfies a Γ-type functional equation of conductor 20;
    - it has one simple pole, at s = 1;
    - it satisfies a(n) ≤ 2 d(n);
    - but a(2)a(3) = 0 ≠ 2 = a(6) for F/2, so it has no Euler product.
  - EP5's zero is also the lowest of the candidates: height 15.7. DH's is at 85.7, EPQ2's at 41.8, and disc -23's at
    16.3, though -23 has no cheap Lean definition.
- **How to certify the zero: a contraction, not a winding number.**
  - The pinned Mathlib has no Rouché, no winding number, no argument principle and no Euler-Maclaurin.
  - It does have the Banach fixed-point theorem, the mean value inequality on convex sets and the Cauchy estimates.
  - The route is a Newton-Kantorovich contraction on a closed disc of radius 1e-4. Its general lemma
    `exists_unique_zero_of_contraction` is **PROBED (pre-instruction; re-run in P0-a)**: it compiled at Lean v4.34.1 / Mathlib d13f23b AND at
    v4.32.0 / Mathlib 81a5d257, with axioms [propext, Classical.choice, Quot.sound].
  - The certificate needs only three inputs:
    - F at two points, to about 1e-6;
    - a crude real-arithmetic bound on |F| over a disc of radius 1/10;
    - rational arithmetic.
  - Nothing is sampled. Every bound holds uniformly on a set, by a theorem, so the arb_dh failure (node-sampled
    winding) cannot recur (section 2.2).
  - The contraction also proves that the zero is UNIQUE in its disc. So "two zeros counted as one" is impossible by
    construction.
- **How to evaluate F: Hurwitz Euler-Maclaurin, NOT Chowla-Selberg.**
  - The general CS formula converges everywhere. But at t = 15.7 its proved remainder bound (HCN's σ-only majorant)
    gives |E_Q| ≤ 12,835, against a true |E_Q| of 0.867 (COMPUTED). The cause is the factor 1/Γ(s) ≈ 8.6e9.
  - Using CS would need certified complex-order K-Bessel values to an absolute accuracy of 1.2e-15. No emitter for
    that exists, and N1-N6 are all real-variable.
  - Instead: Mathlib's `DirichletCharacter.LFunction` is literally `N^{-s} Σ_j χ(j) hurwitzZeta(j/N, s)`.
  - Arda main already has a kernel-checked general-order complex Euler-Maclaurin for `riemannZeta` (continued to
    Re s > 1 - 2K), a Nat-only off-line evaluator for Σ m^{-s} at s = σ + it, and a Taylor-model/Cauchy disc checker.
    These are 18 modules and 9,022 lines, Mathlib-only.
  - **The one new lemma is a Hurwitz generalisation of that Euler-Maclaurin** (shift x ↦ x + a), tied to Mathlib's
    `hurwitzZeta`. A small weighted-sum extension of the evaluator comes with it.
- **Pin.** The 18-module island compiled UNCHANGED at the lead's pin d13f23b (PROBED, pre-instruction; re-run as
  P0-b). One module needs
  `maxHeartbeats` raised: EMZetaComplex.lean:506 exceeds the default 200000. Recommend building at d13f23b in a
  private project, dhz1/lean, which:
  - vendors those 18 files md5-pinned, as HCN vendored CN-1;
  - keeps HCN's Chowla-Selberg and ClassPartition in the same environment for the optional Epstein track.
- **Second target, for Q78 (KT-Q78 4b): the DH zero above 7/8.** ρ_DH = 0.89775015497701096385 + 2442.5302924684860315 i
  (COMPUTED, mpmath; inside the Arb box of Berzai row n = 82; Re ρ − 7/8 = 0.02275).
  - DH is defined directly as Mathlib's `ZMod.LFunction` of the table Φ = (0, 1, κ, −κ, −1) on ZMod 5, so no quartic
    character is needed for the definition.
  - It shares the Hurwitz EM (L1), the evaluator and the contraction lemma with EP5.
  - It is NOT harder in kind:
    - planned margins are better than EP5's (q ≈ 0.10 at r = 1e-4, Cauchy radius R = 0.2);
    - no Riemann-Siegel is needed;
    - the Euler-Maclaurin remainder is 3.0e-8 per Hurwitz value at a cut of x = 1600 with K = 6, inside Arda's checked
      K ≤ 6.
  - It is about 27× more expensive in kernel time than the low DH zero (t = 85.7, x = 60, about 300 terms): about
    8,000 integer terms per evaluation point, with q = 88 Newton amplitude brackets at σ = 79/88. That cost is the one
    unmeasured quantity (P0-c).
  - Extra effort: 1.5-2.5 agent-days for the zero, plus 1.5-2.5 if DH's FE is proved rather than CITED (section 3.4).
- **Effort: about 14 agent-days** (range 11.5-17) for the EP5 core (section 6):
  - the Hurwitz EM is the main risk (3-5 days);
  - the root numbers in the FE are the second (1.5-2.5 days).
  The optional identification of F with the lattice sum Σ'(m^2 + 5n^2)^{-s} in Lean is 3-6 more days. It is not
  needed for the barrier.
- **Recommendation: GO on EP5, under KT-DHZ1 v1, once bb has reviewed the scope and the user approves.**
  - Do it in the order: pre-flight, then Hurwitz EM, then the evaluator and the certificate.
  - The property proofs (coefficients, FE, pole, no Euler product) run in parallel.
  - DH is the natural second object afterwards (DHZ-1b, section 1.4, about 3-5 more days). It is the only fake in
    degree 1.

--------------------------------------------------------------------------------------------------------------------

## 1. Which F (question 1)

### 1.1 The candidates

The zeros below are COMPUTED unless marked; the scripts are in data/.

| | EP5 (disc -20) | EPQ2 (disc -20, non-principal) | disc -23, principal | DH (mod 5) |
|---|---|---|---|---|
| Function | Σ'(m²+5n²)^{-s} = ζ L(χ₋₂₀) + L(χ₋₄) L(χ₅) | Σ'(2m²+2mn+3n²)^{-s} = ζ L(χ₋₂₀) − L(χ₋₄) L(χ₅) | Σ'(m²+mn+6n²)^{-s} | Σ c(n) n^{-s}, c = [1, κ, −κ, −1, 0] mod 5 |
| Off-line zero used | **0.932969697485414 + 15.668249531278472 i** (data/ep5_zero.py, dps 50; matches fakes_library.py:464 and the Arb box) | 0.86238551488 + 41.76697325913 i (fakes_library.py:482, Arb box) | 0.953260474794661 + 16.290215720390391 i (data/epstein_cs_scan.py, CS + mpmath, re-checked at dps 30, \|Z'\| = 3.91; first found in a grid scan to T = 40, not a census) | 0.808517182456637 + 85.699348485378 i (data/dh_zero.py; KT4's "0.8085 + 85.70i") |
| \|F'(ρ)\| | 3.833 | (not computed) | 3.91 | 1.256 |
| Prior certificate | Arb segment-enclosure box [0.923, 0.943] × [15.658, 15.678], winding 1, bb-reviewed (telperion/examples/wall2_fakes/certs/offline_zero_boxes.cert.json, md5 857aa9dc…) | same file, Arb box | none | 1,268 Arb pairs ([an internal note]) |
| Dirichlet coefficients | r_Q(n) ∈ 2ℤ≥0, a(1) = 2, so F/2 has a(1) = 1 | r_Q(n) ≥ 0, but **a(1) = 0**, a(2) = 2: cannot be normalised to a(1) = 1 | r_Q(n) ≥ 0, a(1) = 2 | real but irrational and signed: κ = 0.28407904384…, c(3) = −κ, c(4) = −1 |
| Euler product | NO: b(2)b(3) = 0 ≠ 2 = b(6) for b = a/2 | NO | NO | NO: a(2)a(3) = −κ² ≠ a(6) = 1 |
| Functional equation | Λ(s) = 20^{s/2} Γℝ(s)Γℝ(s+1) F(s) = Λ(1−s); degree 2, conductor 20, root number 1 | the same | degree 2, conductor 23 | Γℝ(s+1), conductor 5, degree 1 (data/dh_zero.py checks the FE to 1e-42) |
| Poles | one, simple, at s = 1 (from ζ L(χ₋₂₀); residue L(1, χ₋₂₀) ≠ 0) | the same | one, simple, at s = 1 | **entire** (no pole) |
| Ramanujan | a(n) ≤ 2 d(n) | the same | a(n) ≤ 2 d(n) | \|c(n)\| ≤ 1 |
| Selberg class | in S♯ (extended), not in S | in S♯ only with a(1) = 0 | in S♯, not in S | in S♯, not in S |
| Defined from Mathlib primitives? | **yes**: `riemannZeta` and `DirichletCharacter.LFunction` of three Mathlib-built real characters | yes | only as the lattice sum on Re > 1 plus HCN's CS continuation; its non-genus part is a Hecke L-function of a cubic class character (or of η(z)η(23z)), which is not in Mathlib | yes, but needs the quartic character mod 5 (χ(2) = i) and κ through nested `Real.sqrt` |
| Lean evaluation at the zero | Hurwitz EM at t = 15.7 (section 3) | Hurwitz EM at t = 41.8 | needs certified complex-order K-Bessel values (section 3.1); no tool exists | Hurwitz EM at t = 85.7 with about 5× the terms; \|D'\| is 3× smaller, so the margins are tighter |

Checks behind the table (COMPUTED, data/ep5_zero_out.txt, md5 242e2079…):
- the L-function form of EP5 equals the direct lattice sum at s = 2 + 3i, to the lattice-truncation error 1.6e-6;
- a(n) = Σ_{d|n} [χ₋₂₀(d) + χ₋₄(d) χ₅(n/d)] equals r_{x²+5y²}(n) for every n ≤ 2000;
- a(1..12) = 2, 0, 0, 2, 2, 4, 0, 0, 6, 0, 0, 0.

The Chowla-Selberg evaluation of the -20 form reproduces F(2+3i) to 12 digits, and gives |Z(ρ)| = 1.4e-15 at EP5's ρ
(data/epstein_cs_scan_out.txt, md5 6ade59a7…).

One correction made along the way. The remembered Bessel constant 2^{s+2} of the classical CS formula is wrong by √2. The
right constant, 2^{s+5/2}, follows from HCN's E_Q (GeneralCS.lean:63-67) and was checked numerically. The remembered
constant would have produced a spurious -23 "zero" at 0.8192 + 16.2828i; that output was discarded. This is a reminder
that FROM MEMORY formulas are never load-bearing.

Literature (FROM MEMORY, not load-bearing):
- Potter and Titchmarsh (1935) gave off-line zeros of Epstein zeta functions.
- Davenport and Heilbronn (1936) proved infinitely many zeros in σ > 1 for class number > 1, and gave the mod-5
  combination.
- Voronin, and Kaczorowski-Kulas, gave ≫ T zeros in 1/2 < σ1 < σ < σ2 < 1 (fakes_library.py:462 cites
  "Voronin / Lee, via memo S 3.1" as C).

### 1.2 Recommendation: EP5

1. **Its defect is exactly the Euler product.** Measured against the Selberg axioms, F/2 has:
   - (S1) a Dirichlet series with a(1) = 1, here with non-negative integer coefficients;
   - (S2) meromorphic continuation with one simple pole at s = 1 (finite order is CITED; see 4.7);
   - (S3) a Γ-type FE;
   - (S4) Ramanujan.

   It fails only (S5), the Euler product. The other three candidates miss more:
   - DH also lacks integrality, positivity and the pole;
   - EPQ2 also lacks a(1) ≠ 0;
   - disc -23 matches EP5 axiom for axiom, but costs far more to evaluate.

   This is the cleanest barrier the lead asked for: "prefer an F whose missing property is EXACTLY the Euler product".
2. **It is already in the zoo,** by name, in CORE's closure rule ("DH, EP5/EPQ2: no Euler product") and in KT12. A
   kernel-checked EP5 upgrades an existing calibration object. It does not add a new one.
3. **Every ingredient of its definition and properties is in Mathlib at the pin** (section 4): `riemannZeta`,
   `DirichletCharacter.LFunction`, the FE for primitive characters with `rootNumber`, `LFunction_apply_one_ne_zero`,
   `LSeries_convolution'`, and LSeries coefficient uniqueness (`LSeries_eq_iff_of_abscissaOfAbsConv_lt_top`,
   Injectivity.lean:231).
4. **The lowest zero, and a derivative of size 3.8.** These give the widest contraction margins (section 2.4).

### 1.3 What F lacks, and what it shares (the input to the barrier, section 5)

Compared with ζ, F/2 differs in four places:
- the Euler product (absent);
- the degree (2 against 1);
- the conductor (20 against 1);
- consequently, everything the Euler product gives ζ. That includes:
  - multiplicativity;
  - log ζ as a prime sum;
  - Λ(n) ≥ 0 in -ζ'/ζ;
  - the classical zero-free region at σ = 1 (by DH 1936, FROM MEMORY, EP5 even has zeros in σ > 1).

It shares everything else in the list of 1.2. CORE explains why the degree and conductor differences cannot be removed:
in degree 1 with conductor 1, the class S♯ with a pole is {c ζ} (CORE "In degree 1, P* = {ζ}", Kaczorowski-Perelli
1999, CITED-SECOND in CORE). So no fake can share ζ's degree-1, conductor-1 Γ-datum, and an argument that uses that
datum is "a proof about ζ alone" in CORE's sense. The barrier is stated for the class that contains both ζ and F/2
(section 5).

### 1.4 DH: now a second target (for Q78), and an optional barrier object

v1 note: the lead's Q78 request puts one DH zero in scope as **target 2**. It is the zero above 7/8, at t ≈ 2442.53
(section 3.4), and it is calibration for KT-Q78 (4b), not part of the EP5 barrier class.
- The low DH zero (KT4's 0.8085 + 85.70i) is then REDUNDANT for Q78, since any σ0 below 0.8085 is also below 0.8978.
- It stays optional: it is cheap (about 300 terms) once target 2 exists.
- What follows was v0's assessment of DH as a barrier object.

DH is the only zoo fake of degree 1 (conductor 5, Γℝ(s+1)). A kernel-checked DH zero would refute arguments that use
"degree 1" but not "conductor 1". That case is KT54's territory: "any mechanism separating ζ from DH must use the
Euler product or the pole".

Once the Hurwitz evaluator exists, the extra cost is:
- the quartic character mod 5 as a `DirichletCharacter`;
- κ through `Real.sqrt` brackets (`algebraic_bracket` emitter);
- the FE through the explicit Gauss sum of the quartic character;
- an evaluation at t = 85.7.

Estimate 3-5 agent-days (INFERRED). v1 revises this: the definition through `ZMod.LFunction Φ` (section 3.4) avoids
the quartic character, and κ is needed only as a rational bracket in the final interval combination.

--------------------------------------------------------------------------------------------------------------------

## 2. Certifying the zero in Lean (question 2)

### 2.1 What the pinned Mathlib has

Checked by grep at [local path] rev d13f23b723b8a846827a245b89c10fc7d3f11612, and repeated at
Arda's Mathlib v4.32.0 = 81a5d257 (read-only, in another worktree's .lake).

| Tool | d13f23b | Notes |
|---|---|---|
| Rouché's theorem | **absent** | `grep -rli rouch` returns nothing |
| winding number | **absent** | nothing on "windingNumber" / "winding number" |
| argument principle | **absent** | nothing |
| Euler-Maclaurin | **absent** | only a docstring mention in Leibniz.lean; REFLECTION_TRACK_DESIGN.md:20-21 says the same for v4.32.0 |
| Banach fixed point | **present** | `ContractingWith.exists_fixedPoint'` (Topology/MetricSpace/Contracting.lean:154), `ContractingWith.fixedPoint` |
| mean value inequality, complex, convex sets | **present** | `Convex.norm_image_sub_le_of_norm_deriv_le` (Analysis/Calculus/MeanValue.lean:728) |
| Cauchy estimates | **present** | `Complex.norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le` (Analysis/Complex/Liouville.lean:44), `norm_deriv_le_of_forall_mem_sphere_norm_le` (:76); the center-only form, which suffices because it is applied at each point of the small disc |
| circle integrals / Cauchy-Goursat | present | used by Telperion's argument_principle atoms; not needed here |
| Brouwer (for Poincaré-Miranda) | not in Mathlib | present in the OAI root's `fixed-point-theorems` package (unbuilt). It is not used, because it would widen the trusted closure |

Telperion (Arda main) has argument-principle ATOMS: `argument_principle`, `full_argument_principle`,
`rect_winding` (winding 1 about an interior point, from scratch), and `slit_loop_winding_zero` ("the homotopy-free heart
of Rouché"). There is no complete Rouché and no existence-of-zero theorem.

### 2.2 The arb_dh pitfall, and why route C cannot repeat it

CITED-READ: telperion/src/telperion/arb_winding.py:1-48 (md5 fa57acf6…) and [an internal note]. The old `arb_dh.winding_number` evaluated f in Arb balls only at boundary
NODES and summed the quadrant advances between consecutive nodes. Each ball was rigorous; the integer was not.
- Nothing bounded the argument between nodes.
- bb's counterexample: a zero pair 1e-9 from an edge, at x = 1/7, which is never a node, is counted as 1 at every
  density.
- The fix (#740) encloses f on every SEGMENT: a centred form |f − c| ≤ r sup|f'| ≤ |c|/2.
- The fixed routine is an Arb trust class, not a kernel proof.

Route C is safe by construction:
1. **No counting.** The conclusion is existence and uniqueness of a fixed point of g(z) = z − F(z)/c. There is no
   argument, no winding and no integer to get wrong.
2. **Every non-point bound is uniform over a set and comes from a theorem:**
   - the derivative bound holds on the whole closed disc (mean value inequality);
   - |F''| is bounded on the disc by Cauchy's estimate from a sup bound M of |F| on a larger closed ball;
   - M itself comes from a formula valid at every point of that ball (absolute-value Euler-Maclaurin), never from
     samples.

   The only pointwise data are F(z0) and F(z0 + ih). They enter only through inequalities whose remainders are
   bounded on the segment and the disc.
3. **The pole is excluded by proof.** The large ball lies in Im s ≥ 15.5, so s = 1 is far outside it. Differentiability
   on the ball is proved from Mathlib's `differentiableAt_riemannZeta` and `differentiable_LFunction`. So no "zeros
   minus poles" confusion is possible.
4. **Two zeros cannot pass.** A contraction has exactly one fixed point. A disc holding two zeros of F forces F' to
   vary so much that q < 1 fails, and the checker refuses. KT control (2d) makes this executable, including bb's
   near-edge configuration.
5. The Arb box already on main is a CROSS-CHECK only. It never enters the Lean proof.

### 2.3 Route C, step by step (the proposed certificate)

**General lemma** (PROBED pre-instruction, re-run in P0-a: dhz1/probe/ContractionZero.lean, md5 82ad1108…, 92 lines; compiled in about 30 s
at both pins; axioms [propext, Classical.choice, Quot.sound], output ContractionZero.out, md5 2458e3c0…):

```lean
theorem exists_unique_zero_of_contraction {F : ℂ → ℂ} {z₀ c : ℂ} {r q : ℝ}
    (hr : 0 ≤ r) (hc : c ≠ 0) (hq0 : 0 ≤ q) (hq1 : q < 1)
    (hF : ∀ z ∈ closedBall z₀ r, DifferentiableAt ℂ F z)
    (hD : ∀ z ∈ closedBall z₀ r, ‖1 - deriv F z / c‖ ≤ q)
    (h0 : ‖F z₀ / c‖ ≤ (1 - q) * r) :
    ∃ z ∈ closedBall z₀ r, F z = 0 ∧ ∀ w ∈ closedBall z₀ r, F w = 0 → w = z
```

It is proved from `Convex.norm_image_sub_le_of_norm_deriv_le` (g is q-Lipschitz on the disc), the maps-to estimate, and
`ContractingWith.fixedPoint` on the complete subtype. The probe also contains `re_mem_of_mem_closedBall` and a toy
instance.

**Instance data** (COMPUTED, data/cert_plan2.py, md5 9e2ae8c6…; output md5 f4c83eab…).

The centre is chosen for Arda's evaluator, which needs σ = (a − b)/q with q small and t dyadic
(EMZetaOfflineEval.lean:1-18):
- z0 = 167/179 + i · 16429350/2^20, with |ρ − z0| = 8.8e-6;
- disc radius r = 1/10^4, Cauchy ball radius R = 1/10;
- second point z0 + ih with h = 2^-14, purely imaginary so that σ is unchanged.

The chain of inequalities:
- (i) **M** ≥ sup over closedBall(z0, R) of |F|, by absolute-value EM (real arithmetic only): planned M = 36.3.
- (ii) **K2** = 2M/(R − r)² ≥ sup over closedBall(z0, r) of |F''|: Cauchy at each z, on the circle of radius R − r
  around z, which lies inside closedBall(z0, R). K2 = 7271.
- (iii) **D** = (F(z0+ih) − F(z0))/(ih) satisfies |F'(z0) − D| ≤ h·K2: the mean value inequality for
  w ↦ F(w) − F'(z0)·w on the segment.
- (iv) **c** = 3.8159 − 0.3613 i (rational). Then

  q = (|D̃ − c| + 2η/h + h K2 + r K2)/|c|,

  where D̃ is the difference quotient of the two enclosure centres and η is the evaluation radius.
- (v) **h0**: (|f0| + η)/|c| ≤ (1 − q) r, where |f0| = |F(z0)| = 3.4e-5.

| η (evaluation radius at both points) | q | needed: \|F(z0)\| + η ≤ (1−q) r \|c\| | slack |
|---|---|---|---|
| 1e-5 | 0.391 | 4.4e-5 ≤ 2.33e-4 | 5.3× |
| 1e-6 | 0.314 | 3.5e-5 ≤ 2.63e-4 | 7.5× |
| 1e-8 | 0.306 | 3.4e-5 ≤ 2.66e-4 | 7.8× |

- r = 3e-4 also passes (q = 0.69).
- r = 1e-3 fails with the crude M. Above about 3e-4, the Taylor-model route of 2.5 is needed.
- The resulting theorem box is Re ρ ∈ [0.93286, 0.93306] and Im ρ ∈ [15.66815, 15.66835]. That is strictly inside
  (1/2, 1), with margins 0.43 below and 0.067 above.

These numbers are planning-level: mpmath, conservative in form but not interval arithmetic. The Lean-provable M will be
somewhat looser. Kill condition K-2 allows a 3× loss before the Taylor-model fallback is needed.

### 2.4 Alternatives considered

- **Rouché-lite:** if |F(w) − c(w − z0)| < |c| R on the circle, then F has a zero inside. It would be built from
  `circleIntegral.integral_sub_inv_of_mem_ball` plus Telperion's slit-loop winding-zero atom. It needs the same data
  as route C (F(z0), F'(z0) or D, and K2), and it adds contour integrals and log branches. Route C is simpler and also
  gives uniqueness.
- **Full argument principle:** Telperion's atoms presuppose the zero divisor in the log-derivative split (circular for
  an existence proof). Not used.
- **Poincaré-Miranda:** needs Brouwer, which is outside Mathlib. Not used.
- **Taylor model on the disc** (Arda's SpeiserDerivCore.lean:1-29, md5 cb9cba1d…; PROBED pre-instruction to compile at d13f23b). It
  gives a polynomial model M(h) with sup_{‖z−c‖≤r+ρ} ‖ζ(z) − M(z − c)‖ ≤ F_ρ, then Cauchy bounds ζ' − M'. It is
  sharper (no crude M), but more code to generalise to L-functions. **It is the fallback** if the crude margins fail
  (kill condition K-2).

--------------------------------------------------------------------------------------------------------------------

## 3. Evaluating F rigorously at complex s (question 3)

### 3.1 Does the general Chowla-Selberg formula suffice? No, not at t = 15.7

HCN's (A1) `CS_main_general` (GeneralCS.lean:166, md5 a8a7238c…) is the identity ½Z_Q = mainTermg + Eg on Re s > 1,
with holomorphy of the right side on Re s > 1/2 (:221). The only remainder bound proved is at s = 7/8
(`norm_Eg_seven_eighths_le`, :294), through the σ-only majorant |I(s; A, B)| ≤ I(σ; A, B) (CSAux.norm_tsum_T_le). At
complex s with large t that majorant throws away the oscillation of t^{it}.

Measured at s = ρ (COMPUTED, data/cs_cost.py, md5 b4cffb22…; output e929aac5…):

| Quantity | Value |
|---|---|
| prefactor \|π^s/(2Γ(s))\| | 8.61e9 |
| σ-majorant of S_Q(s) | 1.49e-6 |
| resulting bound on \|E_Q(s)\| | 12,835 |
| true \|E_Q(ρ)\| (= \|main term\|, since F(ρ) = 0) | 0.867 |
| to reach 1e-5 with an exact head | 3 complex-order values K_{s−1/2}(π√20 n) (n = \|k\|\|y\| ≤ 2), each to absolute accuracy 1.2e-15 |

So the CS route would need four things:
- a certified quadrature (or uniform asymptotics) for complex-order K-Bessel functions, to about 1e-9 relative to their
  σ-majorants. That means an oscillatory integral with an analytic error bound: a hard new Lean development, with no
  emitter;
- complex Γ(s) (Arda has `StirlingBinet`);
- ζ(2s) and ζ(2s − 1) at height 31.3;
- the 1/Γ amplification paid exactly.

Telperion's N1 (`nat_root_bracket_table`), N2 (`bohr_mollerup_gamma_ratio`), N3 (`quadratic_order_root_table`) and N6
(`range_completeness_decide`) are all REAL-variable kinds (their design docs, telperion/docs/*_2026-10-22.md, read).
They help only with real brackets: N1 serves the crude bound M of 2.3(i).

**Verdict:** CS stays useful for the OPTIONAL identification of F with the lattice sum (section 4.8). The evaluation
goes through Dirichlet L-functions.

### 3.2 The L-function route

Mathlib (CITED-READ):
- `DirichletCharacter.LFunction χ s := ZMod.LFunction χ s` (DirichletContinuation.lean:61);
- `ZMod.LFunction Φ s = N^{-s} Σ_{j : ZMod N} Φ j · hurwitzZeta (j/N) s` (ZMod.lean:85);
- `hasSum_hurwitzZeta_of_one_lt_re`: hurwitzZeta a s = Σ_n (n + a)^{-s} for a ∈ [0, 1], Re s > 1
  (HurwitzZeta.lean:74).

Since N^{-s}(n + j/N)^{-s} = (Nn + j)^{-s} for real positive bases, every complex power in the evaluation has an
INTEGER base. That is exactly what Arda's evaluator handles.

**What exists on Arda main.** Lean v4.32.0, PROVED in Arda CI (memory: h1000-h11000 ladder, SpeiserDerivBox #753). The
closure is 18 modules, 9,022 lines, Mathlib-only, measured with an import walk:
- EMZetaHigh.lean (md5 d16f27b5…, 881 lines): the general-order complex EM for `riemannZeta` with explicit remainder,
  `em_zeta_orderK_enclosure` (even saw) and `_odd`;
  - |B̃_{2K}| ≤ |B_{2K}| from Mathlib's Bernoulli Fourier series;
  - the critical-line forms with a rational Pochhammer majorant.
- EMZetaOfflineCore.lean (md5 564150eb…): the continuation of the order-m identity to Re s > 1 − m, via the tail as a
  Mellin transform and the identity theorem (`em_zeta_order_ext`, `em_zeta_orderK_enclosure_ext`).
- EMZetaOfflineEval.lean / EMZetaOfflineSound.lean (md5 624e9310… / 2c87ef61…): a Nat-only kernel evaluator for
  Σ_{m≤n} (log m)^k m^{-s} at s = σ + it, with σ = (a − b)/q and t dyadic:
  - Newton q-th-root amplitude brackets validated in the kernel;
  - log increments;
  - π/2-reduced cos/sin Horner kernels;
  - soundness proved.
- SpeiserDerivCore.lean: the Taylor-model/Cauchy disc checker (the fallback of 2.4).

**What is new** (the "new emitter or lemma" of question 3):

- **L1, the Hurwitz Euler-Maclaurin of order 2K, with continuation.** For a ∈ (0, 1], Re s > 1 − 2K and s ≠ 1:

  hurwitzZeta a s = Σ_{n<N}(n+a)^{-s} + (N+a)^{1−s}/(s−1) + (N+a)^{-s}/2 + Σ_{j=1}^{K} B_{2j}/(2j)! · (s)_{2j−1} (N+a)^{−s−2j+1} + R,

  with |R| ≤ |B_{2K}|/(2K)! · ‖(s)_{2K}‖ · (N+a)^{−σ−2K+1}/(σ+2K−1), and the odd-saw companion.
  - This is EMZetaHigh plus EMOff with the integrand x^{-s} replaced by (x + a)^{-s}. The Bernoulli-saw machinery is
    unchanged.
  - The base identity on Re s > 1 comes from `hasSum_hurwitzZeta_of_one_lt_re`. The continuation reuses EMOff's Mellin
    argument.
  - The identity theorem runs on a convex open set that avoids s = 1 and reaches both Re s > 1 and z0. EMOff's strip,
    or {1 − 2K < Re s} ∩ {Im s > 1/2}, both work.
  - **Mathlib has no Euler-Maclaurin and no Hurwitz bound beyond the Dirichlet series.** This is the main proof risk
    (R1).
- **L2, weighted evaluator:** Σ_{m ≤ M} w(m) m^{-s} with w a character table, as accumulators per character (or per
  residue class). It is a small extension of EMZetaOfflineEval's step and its soundness lemma.
- **L3, EM correction factor at a rational shift:** x = N + j/q. With the prefactor N^{-s} of `ZMod.LFunction`, every
  boundary power becomes (qN + j)^{-s-k} times a rational. This generalises EMZetaHighCheck's `corrData` /
  `emCorrRe/Im` (closed real forms).
- **L4, the crude ball bound M:** the L1 identity with absolute values. It uses (n+a)^{-σmin} brackets (N1, or the
  evaluator's Newton brackets) and the Pochhammer majorant ∏(|z0| + R + j). Real arithmetic only.

**Precision budget** (COMPUTED, data/em_budget.py, md5 2d445629…; output 8cbb2641…):
- at x = N + a = 8 and K = 8, the EM remainder bound is 2.4e-8 per Hurwitz value;
- at K = 10 it is 9.8e-11;
- at x = 10 and K = 12 it is 3.6e-14;
- the bound dominates the actual error in every tested case.

The certificate needs η ≈ 1e-6 at F (2.3), so x = 8, K = 8 is ample. The integer terms needed are:
- m ≤ 180 coprime to 20 for L(χ₋₂₀): 72 terms;
- m ≤ 36 odd for L(χ₋₄): 18;
- m ≤ 45 coprime to 5 for L(χ₅): 36;
- m ≤ 9 for ζ.

Over two points, that is about 2 × 180 evaluator steps. Arda's ladders run thousands of steps per band. The one
unmeasured cost is the Newton bracket at q = 179 (P = 64, so about 11,500-bit integers). It is measured in pre-flight
(risk R3; fallbacks σ = 153/164 or 14/15, with a larger r on the Taylor route).

The **remainder bound at the zero's height** is cheap: each extra EM order multiplies the bound by about
|s + j|/(2π x), which is 0.3 at t = 15.7 and x = 8.

### 3.3 The pin (PROBED pre-instruction; re-run as P0-b)

dhz1/probe/port/port_probe.py (md5 f6faa448…) copies the 18 Arda modules from af4fde89, UNCHANGED, and
compiles them in dependency order against Lean v4.34.1 / Mathlib d13f23b (the OAI root's packages).
- **Run 1, default heartbeats:** five modules pass; EMZetaComplex.lean:506 hits a deterministic `whnf` heartbeat
  timeout (200000) (port_probe_run1.log).
- **Run 2, `-DmaxHeartbeats=1000000`:** all 18 modules compile, each in 0-20 s (port_probe_run2.log, md5 12fa79fb…).
  `#print axioms` on `EMOff.em_zeta_orderK_enclosure_ext`, `EMHigh.em_zeta_orderK_enclosure` and
  `SpD.cell_deriv_ne_zero` gives [propext, Classical.choice, Quot.sound]. That is the cached form; the KT's
  closure-walk audit is still required ([an internal note]).

Recommendation:
- build in a private project dhz1/lean at **v4.34.1 / d13f23b**;
- share [local path]'s package directory, as HCN does;
- vendor the 18 files md5-pinned from af4fde89, with ONE recorded diff: `set_option maxHeartbeats 1000000 in` before
  EMZetaComplex.lean:506.

This keeps HCN's GeneralCS / ClassPartition / CN-1 numerics in the same environment, which track O needs.

(U1) The v4.32.0 "equivalent alternative" is DROPPED: the kernel soundness fixes are in v4.33.1, so the pin is v4.34.1 /
d13f23b ONLY. Record P0-b as the island's first fixed-kernel check.

Licensing note for any later public artefact: [an internal note] records the Arda split. Nothing here is
public.

### 3.4 Target 2: the DH zero above 7/8 (the lead's request for KT-Q78 item 4b)

**The request** (Q78_SCOPE.md, KT-Q78 (4b), md5 86fc912547399992fc9eee15ae5ad499, CITED-READ). A kernel-checked DH zero
refutes "DH has no zero in Re s > σ0" for every σ0 below its real part. KT4's zero covers only σ0 < 0.8085. For the range
that matters, σ0 ∈ [0.8085, 0.875), Q78 asks for the Arb-certified DH zero in the box
Re ∈ [3511/4000, 3671/4000], Im ∈ [244250029/100000, 244256029/100000]. That is row n = 82 of
external/berzai_dh/certs/arb_all_above2000.jsonl (line 23: CERTIFIED, winding 1, prec 96/144; our arb_fakes
layer, bb-reviewed CROSSCHECK; [an internal note]). Its lower Re edge, 0.87775, is above 7/8.

**Location** (COMPUTED, data/dh2442_check.py, md5 348ef42445fd69b85be73df64fb44d23; output md5
bc5885c8254feb98f07d4fa207bc0498; short mpmath run, about 3 s):
- ρ_DH = 0.89775015497701096385 + 2442.5302924684860315 i, with |D(ρ)| = 7e-29;
- it lies inside the Arb box above; Re ρ − 7/8 = 0.02275;
- |D'(ρ)| = 2.061, |D''(ρ)| = 5.70.

The normalisation is arb_fakes / arb_dh / Berzai's: c = [1, κ, −κ, −1, 0] mod 5, κ = (√(10−2√5) − 2)/(√5 − 1). Both
packages vanish at the Spira zero, per the memory file.

**Definition from Mathlib primitives** (proposed):
- `κ := (Real.sqrt (10 - 2 * Real.sqrt 5) - 2) / (Real.sqrt 5 - 1)`, `Φ : ZMod 5 → ℂ := ![0, 1, κ, -κ, -1]`,
  `DH s := ZMod.LFunction Φ s` (ZMod.lean:85).
- This needs no Dirichlet character at all. `ZMod.LFunction` takes any Φ, and its Dirichlet series on Re s > 1
  (`ZMod.LFunction_eq_LSeries`) and its entireness (`ZMod.differentiableAt_LFunction`, since Σ Φ = 0) come from
  Mathlib.
- Φ is odd (Φ(−x) = −Φ(x)), so the FE route is `ZMod.completedLFunction_one_sub_odd` (ZMod.lean:509), with the
  discrete Fourier transform 𝓕Φ computed explicitly. That computation is where κ's defining property enters
  (5th roots of unity, √5, √(10 ± 2√5)).
- The FE is OPTIONAL for Q78. Q78's tampered statement is refuted by the zero alone. The FE is what makes DH a fair
  fake (KT4, KT54).
- **Coordination with Q78:** the exact Lean `DH` must be the object Q78's tampered statement names. Agree on this
  definition in the F0 review (section 7 (0)).

**Certificate.** The same route C (2.3), centred at z0 = 79/88 + i·tn/2^tq:
- 79/88 = 0.8977273 is within 2.3e-5 of Re ρ. Alternatives: 281/313 (1.3e-5) and 360/401 (5.5e-6).
- tn/2^tq is a dyadic within 1e-7 of Im ρ.
- r = 1/10^4, and the second point is z0 + i·2^-14.
- Planned margins (COMPUTED, crude M with absolute-value EM at x = 800, K = 8):

| Cauchy radius R | crude M | K2 = 2M/(R−r)² | q (r = 1e-4) | need \|D(z0)\| + η ≤ |
|---|---|---|---|---|
| 0.1 | 12.1 | 2431 | 0.24 | 1.6e-4 |
| 0.2 | 20.8 | 1042 | 0.10 | 1.9e-4 |
| 0.3 | 37.1 | 826 | 0.08 | 1.9e-4 |

At σ = 79/88, |D(z0)| ≈ 2.06 × 2.3e-5 = 4.7e-5, so the slack is about 4× at R = 0.2.

The resulting box is Re ρ ∈ [0.89763, 0.89783] (above 7/8 by 0.0226) and Im ρ ∈ [2442.53019, 2442.53039]. The
statement is in 7 (0).

**How much harder than the low DH zero (σ ≈ 0.8085, t ≈ 85.7)?** Not in kind. In cost:

| | low DH zero (t = 85.7) | target 2 (t = 2442.5) |
|---|---|---|
| EM cut for ≤ 3e-8 per Hurwitz value at K = 6 | x = 60 (1.5e-8) | x = 1600 (3.0e-8); x = 1200 gives 9.3e-7 |
| integer terms per evaluation point (5x) | about 300 | about 8,000 |
| \|D'(ρ)\| | 1.256 | 2.061 |
| contraction margins (r = 1e-4) | (not computed) | q ≈ 0.10, about 4× slack |
| Riemann-Siegel needed? | no | no (Arda's design puts the end of the kernel EM era at t ≈ 1-3·10^4, REFLECTION_TRACK_DESIGN.md:97-100) |

The EM bound scales like (|s|/(2πx))^{2K}. Holding the remainder fixed, the cut x and the term count grow linearly in
t: x/t ≈ 0.70 at the low zero and 0.66 at target 2. So target 2 is about 27× the evaluator work of the low zero. It is
about 45× EP5's (about 180 terms per point).

**Remainder bounds at t ≈ 2442** (COMPUTED, data/dh2442_check_out.txt; per Hurwitz value, even-saw bound
4‖(s)_{2K}‖/(2π)^{2K} x^{−σ−2K+1}/(σ+2K−1)):

| x | K = 4 | K = 6 | K = 8 | K = 12 |
|---|---|---|---|---|
| 400 | 0.74 | (not run) | 0.29 | 0.16 |
| 800 | 3.1e-3 | 1.2e-4 | 4.8e-6 | 1.0e-8 |
| 1600 | 1.3e-5 | 3.0e-8 | 7.9e-11 | 6.4e-16 |

- x = 400 is useless at every K: the per-order ratio |s|/(2πx) is about 0.97.
- **Plan: x = 1600, K = 6.** That is inside the K ≤ 6 range of Arda's `EMZetaHighCheck.corr_eq` (hK6), so no new
  Bernoulli constants are needed.
- K = 8 or 12 at x = 800 halves the terms, but needs B_14..B_24 added (a small `norm_num` task on Mathlib's
  `bernoulli`). That trade is decided in P0-c by measured kernel time.
- The Pochhammer majorant ‖(s)_{12}‖ ≈ 2442^{12} is a rational upper bound, as in `em_line_remainder_le`'s Q. It is
  harmless.

**What is new beyond EP5's tracks:**
- the definition and Φ's oddness (`decide` on ZMod 5);
- κ as a rational bracket: `algebraic_bracket` (on main) or `Real.sqrt` monotonicity;
- residue-class sums (integer weights) combined at the end as S₁ − S₄ + κ(S₂ − S₃), in interval arithmetic;
- the instance at t ≈ 2442 (about 8,000 evaluator steps per point);
- optionally, DH's FE.

**Risks:**
- **R9, kernel time:** 2 × 8,000 terms, each with a validated q = 88 Newton amplitude bracket (about 5,600-bit
  integers at P = 64). Arda's evaluator is measured at this scale on the h1000-h11000 ladders, but at σ = 1/2 and with
  different amplitude kernels. Mitigations: chunking ([an internal note]: chunk ≤ 300), and
  K = 8-12 at x = 800.
- **R10, DH's FE:** the explicit DFT with nested radicals. Fallback: CITED, plus our numerical check to 1e-42
  (data/dh_zero.py).

**Kill condition K-5** (target 2 only; it does not stop EP5): P0-c projects more than 4 hours of kernel time for the
two DH evaluations at every (x, K, σ) option.

--------------------------------------------------------------------------------------------------------------------

## 4. Non-vacuity: F's properties in Lean (tracks A and B)

These are all statements about the SAME `F` as the zero theorem. Section 7 item (0) sends them to an F0-style
statement review.

**4.1 Characters (B).** χ₋₄ = `ZMod.χ₄.ringHomComp (Int.castRingHom ℂ)`; χ₅ = `(quadraticChar (ZMod 5)).ringHomComp
…`; χ₋₂₀ = `changeLevel (4∣20) χ₋₄ * changeLevel (5∣20) χ₅`.
- Each is non-trivial.
- Primitivity goes through `factorsThrough_iff_ker_unitsMap` (DirichletCharacter/Basic.lean:150): for each proper
  divisor d of 20, exhibit a unit u ≡ 1 mod d with χ₋₂₀(u) = −1 (d = 10, 5: u = 11; d = 4: u = 13; d = 2, 1 follow).
- Value tables come by `decide` on ZMod.

**4.2 Dirichlet series (A).** On Re s > 1, F = LSeries a, with a = 1 ⍟ χ₋₂₀ + χ₋₄ ⍟ χ₅
(`LSeries_one_eq_riemannZeta`, Dirichlet.lean:307; `LSeries_convolution'`, Convolution.lean:149;
`LFunction_eq_LSeries`).

**4.3 Coefficients (A).** a(n) ∈ ℤ is non-negative and even, a(1) = 2, and a(n) ≤ 2·#divisors(n).
- Proof by multiplicativity of both convolutions, then prime powers: for p ∤ 20, χ₋₂₀(p) = χ₋₄(p)χ₅(p), so the genus
  factor at p^e is ±(the ζ_K factor) when χ₋₂₀(p) = 1, and 0 or ±1 when χ₋₂₀(p) = −1; p = 2 and p = 5 are checked
  directly.
- Hence |g| ≤ k and g ≡ k (mod 2) locally, and a = k + g ≥ 0 and even.
- INFERRED proof; COMPUTED a(n) = r_Q(n) for n ≤ 2000.

**4.4 No Euler product (A).** `¬ ∃ b : ArithmeticFunction ℂ, b.IsMultiplicative ∧ ∀ s, 1 < s.re → LSeries b s = F s / 2`.
- Coefficient uniqueness (Injectivity.lean:231) gives b = a/2.
- Then b(2)b(3) = 0 ≠ 2 = b(6), by `decide`.
- An absolutely convergent Euler product is the same thing as multiplicative coefficients, so this IS "no Euler
  product".

**4.5 Pole (B).** F is differentiable on {1}ᶜ (`differentiableAt_riemannZeta`, `differentiable_LFunction` for χ ≠ 1).
(s−1)F(s) → L(1, χ₋₂₀) ≠ 0 (`riemannZeta_residue_one`, RiemannZeta.lean:242; `LFunction_apply_one_ne_zero`,
Nonvanishing.lean:408). The residue value π/√5 is FROM MEMORY and not needed.

**4.6 Functional equation (B; risk R2).** Write Λ̃_χ(s) = N^{s/2}·`completedLFunction χ s`. With root number 1 and
χ⁻¹ = χ (real characters), `IsPrimitive.completedLFunction_one_sub` (DirichletContinuation.lean:284) gives
Λ̃_χ(1−s) = Λ̃_χ(s). With `completedRiemannZeta_one_sub`:

ΛF(s) := Λζ(s)Λ̃₋₂₀(s) + Λ̃₋₄(s)Λ̃₅(s) satisfies ΛF(1−s) = ΛF(s),

and for s ∉ ℤ, ΛF(s) = 20^{s/2}Γℝ(s)Γℝ(s+1)F(s) (`LFunction_eq_completed_div_gammaFactor`, gamma factors by parity).

The root numbers need explicit Gauss sums (`rootNumber` = gaussSum/I^a/N^{1/2}, DirichletContinuation.lean:272):
- g(χ₋₄) = 2i;
- g(χ₅) = √5, from `Real.quadratic_root_cos_pi_div_five` (Trigonometric/Basic.lean:821);
- g(χ₋₂₀) = 2(ζ + ζ³ + ζ⁷ + ζ⁹) = 4i(sin(π/10) + sin(3π/10)) = 2i√5, with ζ = e^{2πi/20}.

All three root numbers are 1 (INFERRED by hand). If this overruns its estimate, the user may choose to state the FE as
CITED. That would weaken the barrier, because F/2's class membership would then rest on a cited clause, and it must be
flagged in the KT.

**4.7 Not proved (CITED or OPTIONAL).**
- Finite order / polynomial growth (S2): CITED, or proved from L1's bound (optional, +0.5-1 day; it then joins the
  barrier class).
- Real coefficients and the symmetry of zeros about the line follow from 4.3 and 4.6.

**4.8 Track O (OPTIONAL, not load-bearing): F(s) = Σ'(m² + 5n²)^{-s} on Re s > 1.**
- Needs r_{x²+5y²}(n) = a(n), i.e. genus theory for Q(√-5).
- Route: HCN's ClassPartition (½Z_{x²+5y²} = principal-class partial zeta, ClassPartition.lean:333/:503, md5
  16f66a75…) plus a genus character on Cl(Q(√−5)) identified with χ₋₄(N𝔭).
- 3-6 agent-days, at d13f23b (another reason for that pin).
- Without it, every artefact says: "F is the Epstein zeta function of x² + 5y² (classical; CITED), COMPUTED for
  n ≤ 2000".

--------------------------------------------------------------------------------------------------------------------

## 5. The barrier statement (as precise as possible)

**Formal (proposed for the F0 statement review).**

```lean
/-- Every Selberg-class axiom except the Euler product, in the shape ζ and F/2 share. -/
structure ZetaLikeNoEP (G : ℂ → ℂ) : Prop where
  coeff : ∃ b : ℕ → ℕ, b 1 = 1 ∧ (∀ n, b n ≤ 2 * n.divisors.card) ∧
            ∀ s : ℂ, 1 < s.re → G s = LSeries (fun n => (b n : ℂ)) s
  holo  : DifferentiableOn ℂ G {1}ᶜ
  pole  : ∃ c : ℂ, c ≠ 0 ∧ Tendsto (fun s => (s - 1) * G s) (𝓝[≠] 1) (𝓝 c)
  fe    : ∃ (Q : ℝ) (e : ℕ), 0 < Q ∧ e ≤ 1 ∧ ∀ s : ℂ, (∀ n : ℤ, s ≠ n) →
            (Q : ℂ) ^ (1 - s) * Gammaℝ (1 - s) * Gammaℝ (2 - s) ^ e * G (1 - s)
              = (Q : ℂ) ^ s * Gammaℝ s * Gammaℝ (s + 1) ^ e * G s

theorem zetaLikeNoEP_zeta : ZetaLikeNoEP riemannZeta                 -- e = 0, Q = 1
theorem zetaLikeNoEP_F    : ZetaLikeNoEP (fun s => F s / 2)          -- e = 1, Q = √20
theorem F_no_euler_product : ¬ ∃ b : ArithmeticFunction ℂ, b.IsMultiplicative ∧
    ∀ s : ℂ, 1 < s.re → LSeries (⇑b) s = F s / 2
theorem barrier : ¬ ∀ G : ℂ → ℂ, ZetaLikeNoEP G →
    ∀ ρ : ℂ, G ρ = 0 → 0 < ρ.re → ρ.re < 1 → ρ.re = 1 / 2
```

**What it refutes.** Any argument whose premises about ζ hold for every member of `ZetaLikeNoEP`, or follow from such
premises, and which concludes RH (or any zero-free statement inside 1/2 < Re s < 1 that would exclude F/2's ρ). These
premises include:
- "a Dirichlet series with non-negative integer coefficients and a(1) = 1";
- "the Ramanujan bound a(n) ≤ 2 d(n)";
- "real or self-dual coefficients";
- "meromorphic with a single simple pole at 1 of non-zero residue";
- "a Γ-type FE Λ(s) = Λ(1−s) of degree ≤ 2 with Γℝ factors";
- the symmetries these imply.

Such an argument "proves" that F/2 has no zero at ρ, and the Lean theorem refutes it. In the closure rule's terms: run
on EP5, a candidate mechanism must FAIL at a step that uses the Euler product (or something else outside the class). If
it does not fail there, it is wrong, now as a theorem.

**What it does not refute.**
- (a) Arguments that use the Euler product or any of its consequences: multiplicativity, a prime-sum logarithm,
  Λ(n) ≥ 0, the explicit formula over primes, non-vanishing on Re s ≥ 1.
- (b) Arguments that use ζ's degree-1, conductor-1 Γ-datum (Γℝ(s) alone, Q = 1). By CORE's degree-1 theorem
  (Kaczorowski-Perelli, CITED-SECOND), the class then shrinks to {ζ}, so no fake can ever refute such an argument. CORE
  already records this ("Any proof of RH from P* is therefore a proof about ζ alone").
- (c) Arguments that use finite-order growth, unless 4.7's optional growth clause is added to the class.
- (d) Any statement about ζ's actual zeros.

DH (DHZ-1b) would narrow (b) to arguments that use conductor 1 specifically.

**Honest framing.**
- The barrier is a logical triviality once the zero and the class membership are kernel-checked. Its value is that both
  are kernel-checked. The mathematics is classical (Potter-Titchmarsh 1935, Davenport-Heilbronn 1936; FROM MEMORY).
- It is NOT progress on RH. It refutes no published argument by itself. It locates no zero of ζ.
- It does not change CORE. Any change to the closure rule's EP5 entry, for example "EP5: off-line zero kernel-checked
  (DHZ-1)", goes through a dated new CORE version with the user's approval.

--------------------------------------------------------------------------------------------------------------------

## 6. Tracks, effort, risks

Agent-days are rough (INFERRED), measured as in HCN_SCOPE against CN-1's record of about one day per track. A single
Lean slot stretches wall time.

| Track | Content | Days | Depends on |
|---|---|---|---|
| P0 pre-flight (first build tasks) | **P0-a**: re-run the contraction probe (probe/ContractionZero.lean) under leanlock at d13f23b only (U1). **P0-b**: vendor the 18 Arda files, md5-pinned, with the one heartbeat diff, and build at d13f23b (re-running port_probe). **P0-c**: time the evaluator, (i) 180 terms at σ = 167/179 for EP5 (risk R3), (ii) 300 and 8,000 terms at σ = 79/88, t ≈ 2442.53 for DH target 2 (risk R9, K-5). F0 statement review (section 7 (0)), including the DH definition agreed with Q78. Compile the three character definitions and Φ. Untrusted Arb producer (arb_fakes `fake_eval("EP5", …)` already gives F(z0) = −1.95e-9 − 8.9e-10 i at the 1e-9 centre). | 1-1.5 | bb + user approval |
| A coefficients | 4.2-4.4: LSeries form, multiplicativity, prime-power analysis, non-negativity / evenness / Ramanujan, no Euler product | 1.5-2.5 | P0 |
| B FE and pole | 4.1, 4.5, 4.6: primitivity, the three Gauss sums, the FE in `ZetaLikeNoEP` format, residue | 1.5-2.5 | P0 |
| G Hurwitz EM | L1: order-2K identity for hurwitzZeta, continuation, both remainder forms | 3-5 | P0 |
| V evaluator | L2, L3, L4: weighted sums, rational-shift corrections, crude ball bound M, the two point enclosures | 2-3 | G |
| Z zero | 2.3: the general lemma (probed), K2 by Cauchy, D by MVT, assembly into `F_offline_zero` | 1 | V |
| X close | controls (7 (2)), closure audit, Comparator both kernels, bb replay, notes, the `barrier` theorems | 2 | A, B, Z |
| **Core total (EP5)** | | **12-17.5 (about 14.5)** | |
| D2 DH target 2 (Q78 4b) | 3.4: DH definition, Φ odd, κ bracket, residue-class combination, the t ≈ 2442 instance, `DH_offline_zero_above_seven_eighths` | 1.5-2.5 | G, V, Z |
| D2-FE (optional) | DH's FE via `ZMod.completedLFunction_one_sub_odd` and the explicit DFT (R10) | 1.5-2.5 | P0 |
| O (optional) | 4.8: Epstein identification through ClassPartition and a genus character | 3-6 | A |
| 1b (optional, later) | the low DH zero (t = 85.7) and DH as a barrier object (section 1.4); about 0.5 day for the zero once D2 exists | 0.5-3 | D2 |

Sequencing: P0, then (A ∥ G), then (B ∥ V), then Z, then (X ∥ D2), all from 2026-10-28 16:00 ET at the earliest.
Q78 needs only D2's zero theorem; D2 follows Z, because the contraction instance code is shared.

**Risks** (with mitigations):
- **R1, Hurwitz EM (G).** The extension of EMZetaHigh/EMOff to shifts a ∈ (0, 1]. The tie goes only through
  `hasSum_hurwitzZeta_of_one_lt_re`, since Mathlib's hurwitzZeta is defined via even/odd Mellin pieces. Medium. Kill
  condition K-1.
- **R2, root numbers and primitivity (B).** Friction with Mathlib's DirichletCharacter API: changeLevel, conductor, and
  Gauss sums over ZMod 20 with explicit trig values. Medium. Fallback: FE CITED, the user's call, flagged.
- **R3, kernel cost of the q = 179 Newton amplitude brackets.** Low-medium; measured in P0. Fallbacks: σ = 153/164; or
  σ = 14/15 with r ≈ 1e-3 on the Taylor route; or an exp(−σ log m) amplitude kernel (TaylorKernels.lean has the exp
  bounds).
- **R4, crude margins.** The planned q = 0.31 has 7.5× slack in h0. If the Lean-provable M is more than about 3×
  looser, use the Taylor-model route (+1-2 days). Low. Kill condition K-2.
- **R5, pin and vendoring.** The one heartbeat bump is measured. A future Mathlib bump could break the vendored copy,
  but the pin is frozen for the round. Low.
- **R6, statement risk.** `ZetaLikeNoEP` must admit ζ provably (FE format, s ∉ ℤ guard, junk values of Γ at poles). It
  goes to the F0 review first. Low. Kill condition K-4.
- **R7, overclaiming.** "Barrier" can be read as more than it is. Mitigated by KT item (7) and section 5's "does not
  refute" list.
- **R8, `#print axioms` cache footgun.** Mitigated by the closure-walk audit (KT (1a)).
- **R9, R10 (target 2):** see 3.4, which covers kernel time at t ≈ 2442 and DH's FE.

--------------------------------------------------------------------------------------------------------------------

## 7. KT-DHZ1 v1 (proposed kill test)

It is modelled on KT-HCN v1 (HCN_SCOPE.md section 6, md5 16c9c788…) and KT-ELEM v1 (ELEM_SCOPE.md, md5 330111f8…).
- **Pin:** Lean v4.34.1, Mathlib d13f23b (unchanged from CN-1/HCN), plus the vendored Arda island (18 files, md5s
  recorded, one heartbeat diff).
- **KT number:** none. Per KT_INDEX's rule, KT74+ is assigned only at round closure.

DHZ-1 counts as done iff, in writing:

**(0) Statement review (F0 pattern), before any build.** bb reviews the exact Lean statements:
- the three characters and `F` (4.1);
- the main theorem:

  ```lean
  theorem F_offline_zero : ∃ ρ : ℂ, F ρ = 0 ∧
      9328 / 10000 < ρ.re ∧ ρ.re < 9331 / 10000 ∧ 15668 / 1000 < ρ.im ∧ ρ.im < 15669 / 1000
  theorem F_offline_zero_strip : ∃ ρ : ℂ, F ρ = 0 ∧ 1 / 2 < ρ.re ∧ ρ.re < 1
  -- and the uniqueness form: ∃! ρ, ρ ∈ closedBall z₀ (1/10^4) ∧ F ρ = 0, z₀ = 167/179 + 16429350/2^20 · I
  ```
- the property statements 4.2-4.6;
- `ZetaLikeNoEP` with `zetaLikeNoEP_zeta`, `zetaLikeNoEP_F`, `F_no_euler_product` and `barrier` (section 5).

Constraints on the statements:
- `F` is defined ONLY from Mathlib primitives (`riemannZeta`, `DirichletCharacter.LFunction`, Mathlib's χ₄ and
  `quadraticChar`). No hand-typed character table appears in the statement.
- The rational bounds are regenerated from the certificate by script, never typed by hand.

**(0-DH) Target 2 statements** (also at the F0 review, with the Q78 scope owner present through the lead):

```lean
noncomputable def κ : ℝ := (Real.sqrt (10 - 2 * Real.sqrt 5) - 2) / (Real.sqrt 5 - 1)
noncomputable def Φ : ZMod 5 → ℂ := ![0, 1, (κ : ℂ), -(κ : ℂ), -1]
noncomputable def DH (s : ℂ) : ℂ := ZMod.LFunction Φ s
theorem DH_offline_zero_above_seven_eighths : ∃ ρ : ℂ, DH ρ = 0 ∧
    8976 / 10000 < ρ.re ∧ ρ.re < 8979 / 10000 ∧ 2442530 / 1000 < ρ.im ∧ ρ.im < 2442531 / 1000
theorem DH_offline_zero_gt_seven_eighths : ∃ ρ : ℂ, DH ρ = 0 ∧ 7 / 8 < ρ.re ∧ ρ.re < 1
-- non-vacuity: DH s = LSeries (c ·) s on Re s > 1 with c the 5-periodic table; DH entire; (optional) DH's FE
```

The rational bounds are regenerated from the certificate by script, never typed by hand.

**(1) Closure audit and Comparator.**
- Comparator accepts with nanoda on, so the solution is replayed by BOTH the Lean kernel and nanoda.
- (U3) Tools pinned: the [local tools] Comparator (v4.34.0 tag, toolchain bumped to v4.34.1); nanoda at 37cb87b7 (NOT HEAD); the
  sandboxed shim with `--cap-drop ALL`.
- Standard axioms only (propext, Classical.choice, Quot.sound); no `sorry`, no `native_decide`.
- The tree is frozen with md5s, each computed with `md5 -q` before it is quoted.
- **(1a) Closure-based axiom check**, as KT-ELEM (1a) / KT-HCN (1a):
  - walk the full closure of `F_offline_zero` and of `barrier` (types, proof terms, definition bodies), with every
    `axiomInfo` among the three;
  - cross-check against `collectAxioms`;
  - no module re-declares a target name ([an internal note]).
- **(1b) Wrap-safe guard** for any CI step that parses `#print axioms`, as KT-HCN (1b): join lines, one closed list per
  header, `grep -F` allow-list, exact header count, and an executed test on real wrapped output.

**(2) Negative controls.** Each must be REFUSED by the honest generator. Its FORCED emission, built through an adapter,
must FAIL to build. Values from data/controls_plan.py (md5 a1d9258e…; output 653067f7…); the threshold to beat is
(1−q) r |c| ≈ 2.6e-4.
- (2a) **ζ at the same centre.** |ζ(z0)| = 1.098, |ζ'(z0)| = 0.684: no zero within r.
- (2b) **The Euler-product half alone**, ζ·L(χ₋₂₀) = ζ_K: |G(z0)| = 0.933.
- (2c) **The other class**, EPQ2 = ζL(χ₋₂₀) − L(χ₋₄)L(χ₅): |G(z0)| = 1.867.
- (2d) **Two zeros in one disc** (the arb_dh lesson):
  - G(z) = (z − z0)² − (r/2)², where q < 1 is unsatisfiable;
  - bb's configuration: a zero pair 1e-9 inside the boundary at a non-node abscissa.
- (2e) **Perturbed F**, F_ε = ζL(χ₋₂₀) + (11/10)L(χ₋₄)L(χ₅): its nearest zero 0.933994 + 15.691321 i is 0.023 from z0,
  so the disc certificate must fail. (F_ε still has an off-line zero, since it is again not an Euler product. Its
  coefficients are not integers, so it is not in `ZetaLikeNoEP`.)
- (2f) **Character-table corruption:** χ₋₂₀(3) flipped in the evaluator's weight table. The build must fail. This
  shows the numbers are tied to Mathlib's χ through the LFunction/hurwitzZeta identity, not to a typed table.
- (2g) **Claim-side:** the box with 0.94 < Re ρ < 0.95, and the statement "ρ.re = 1/2" in the box. Neither may build
  from the certificate.
- (2h) **Proof-side:**
  - one evaluator chunk replaced by `sorry`;
  - the EM remainder stated as an axiom;
  - a `native_decide`.
  The audit must reject each.
- (2i) **Pole guard:** a forced certificate centred at 1 + i/100. The differentiability hypothesis must be unprovable.
- (2j) **DH target-2 controls:**
  - the forced certificate with Φ(2) and Φ(3) swapped (κ ↔ −κ) must fail;
  - a forced certificate claiming a zero in the reflected box Re ∈ (0.1022, 0.1024) at the same t must fail (DH's FE
    pairs the zero with 1 − ρ̄; a disc there holds the reflected zero only if the evaluator is run there, and a
    certificate copied from ρ's disc must not build);
  - the claim 0.9 < Re ρ must not build from the certificate.

**(3) Non-vacuity.** (For target 2: DH's Dirichlet series and entireness are PROVED in Lean. Its FE is PROVED or, by
the user's decision, CITED with the numerical check, and is named either way.)
- 4.2-4.6 are PROVED in Lean about the same `F`, and `zetaLikeNoEP_zeta` / `zetaLikeNoEP_F` are proved. So the class
  provably contains ζ, and the barrier is about a class to which ζ belongs.
- Anything left CITED (finite order; the FE only if R2's fallback is taken) is listed by name in the notes and in the
  class's docstring.
- An independent Arb cross-check of ρ and of the margins is recorded as COMPUTED:
  - arb_fakes' bb-reviewed winding box;
  - bb's own code under (6).

**(4) Numerics about the real objects.**
- Every enclosure is a theorem about Mathlib's `riemannZeta` and `DirichletCharacter.LFunction`, through Mathlib's
  `hurwitzZeta`.
- The evaluator's outputs enter only through soundness lemmas tied to those objects.
- No separately defined stand-in function appears in any statement of (0).
- The EM remainder is proved for the development's own Hurwitz identity, not assumed.

**(5) The barrier, stated and scoped.**
- `barrier` and `F_no_euler_product` are proved.
- The notes carry section 5's "refutes" and "does not refute" lists verbatim.
- The closure-rule link: EP5 fails at, and only at, the Euler product.

**(6) bb's independent work.** bb:
- re-derives the contraction inequalities, the crude bound M and the Hurwitz EM remainder;
- recomputes ρ, D, c and the margins with separate code (Arb);
- re-runs the controls of (2);
- replays the artefact with both kernels;
- reviews the barrier wording.

**(7) Framing.** Every artefact says three things:
- "not progress on RH; conjecture1_proved = False";
- "a kernel-checked instance of a classical fact" (Potter-Titchmarsh / Davenport-Heilbronn, CITED);
- "the identification with Σ'(m²+5n²)^{-s} is CITED (and COMPUTED for n ≤ 2000)", unless track O is done.

The round does not edit CORE.md or KT_INDEX.md. Their changes go through dated new versions with the user's approval.

**(8) Governance.**
- The user's read-back. An AI read-back by another session may stand in only as recorded in [an internal note], never under the user's identity and never as a self-audit.
- Nothing pushed, nothing public (no Zenodo, arXiv, Zulip or upstream Mathlib PR) without the user's word.
- Lean only through `ARDA_LEAN_SLOTS=1 leanlock`; `df -g /` before builds, stop below 40 GB; never
  `lake update`.
- (U2) Since 2026-10-24: NO lake command of any kind on the [local path] packagesDir. Build with plain `lean` + LEAN_PATH
  (boclean.sh).
- (U4) The EM island is not in standalone Telperion (absent at f90d983), so vendoring stays pinned to Arda af4fde89 + md5s
  (local origin/main is still af4fde89), or re-verify against a later main. VENDORED.json is optional.
- F0 note (bb): `divisors 0 = ∅` forces b 0 = 0, so ζ's witness is (0 at 0, else 1), not `fun _ => 1`.
- R2 (bb): the g(χ₋₂₀) Gauss sum via changeLevel could take 2×. The FE-CITED fallback remains a USER decision. K-1 stays
  at 10 days.

**Kill conditions** (stop and report; do not patch around them):
- **K-1:** the Hurwitz EM (L1) cannot be tied to Mathlib's `hurwitzZeta` with the continuation to Re s > 1 − 2K within
  2× its estimate (10 agent-days).
- **K-2:** the Lean-provable crude bound M at R = 1/10 exceeds 3× the planned 36.3, AND the Taylor-model fallback (2.4)
  also fails to give q < 1.
- **K-3:** the kernel time of the two point evaluations exceeds 2 hours at every fallback σ.
- **K-4:** `ZetaLikeNoEP` cannot be stated so that `zetaLikeNoEP_zeta` is provable. Redesign the statement before
  building anything else.

- **K-5 (target 2 only; does not stop EP5):** P0-c projects more than 4 hours of kernel time for the two DH
  evaluations at every (x, K, σ) option in 3.4.

The FE's root-number cost is NOT a kill condition. It is a user decision between proving it and citing it (R2). The
same holds for DH's FE (R10).

--------------------------------------------------------------------------------------------------------------------

## Appendix: files (all under dhz1/, md5 by `md5 -q`)

| File | md5 | What |
|---|---|---|
| progress.md | (living) | progress log |
| probe/ContractionZero.lean | 82ad11086644a13266f9e82f0f837f8a | PROBED (pre-instruction) general lemma + toy instance |
| probe/ContractionZero.out / _v432.out | 2458e3c0343f5a8b2e2fda950aa9ba26 (both) | axiom output at both pins |
| probe/port/port_probe.py | f6faa448de1787d4592c6c1be92b4979 | pin port probe (copies to the scratch directory only) |
| probe/port/port_probe_run1.log, port_probe_run2.log | run2 12fa79fb1e2876140b357869827db2f0 | default vs 1e6 heartbeats |
| data/ep5_zero.py / _out.txt | e6ac7e885be7efc08f7d50b99a860645 / 242e20795e7950e7fdd73222322c8f0b | ρ, F', F'', lattice and coefficient checks |
| data/em_budget.py / _out.txt | 2d445629f3bdf085fbc07c7b26393b23 / 8cbb2641104fcc73c92807f808847f43 | EM remainder budget |
| data/cert_plan.py / _out.txt | 1bfa12bcb7060e76b2b327d70c284ec3 / 017659e06ed08040d09af5c88a05dc31 | margins at the 1e-9 centre |
| data/cert_plan2.py / _out.txt | 9e2ae8c638d07bdfe70771966bae127c / f4c83eab53d0a73206c8cda2db55d14d | margins at the evaluator centre (the plan of record) |
| data/cs_cost.py / _out.txt | b4cffb222056ffe8e2d7feec3680c352 / e929aac52f139a465b8b9253b410ea43 | why CS fails at t = 15.7 |
| data/dh_zero.py / _out.txt | 6c06fb7c02c1bcb64805286ff6912490 / bb0a01b9790d9d142bfc9ddb38b945e3 | DH zero and FE check |
| data/epstein_cs_scan.py / _out.txt | 16b1de242bd42e31ce0e11824bc7294d / 6ade59a75a13d99d9afad94dd898e6a9 | CS check and disc -23 scan |
| data/controls_plan.py / _out.txt | a1d9258ee1a6577e4cf00060aa129aee / 653067f739d460ca80970a726d2d2235 | negative-control values |
| data/dh2442_check.py / _out.txt | 348ef42445fd69b85be73df64fb44d23 / bc5885c8254feb98f07d4fa207bc0498 | target 2: location, \|D'\|, EM budget at t ≈ 2442, margins (post-instruction, about 3 s) |
| DHZ1_SCOPE_v0_b3474a9f.md | b3474a9f1f585d12ce0f89f39d9bf9cd | v0 as first delivered |

External sources cited, with md5s:
- HCN: GeneralCS.lean a8a7238c9ae321646d09d3290e04bc3b; ClassPartition.lean 16f66a752a1f90f5fd3fab26603340c5;
  CN1/Numerics/ZetaStrip.lean 17c00e111f47370108583b0977a31ab2.
- Arda at af4fde89:
  - EMZetaHigh.lean d16f27b5c30956bbe54078287747f3c7;
  - EMZetaOfflineCore.lean 564150ebaab5bf1a2ac1f43a2f43b4bb;
  - EMZetaOfflineEval.lean 624e9310556890492cb59febf1a18175;
  - EMZetaOfflineSound.lean 2c87ef61aa547c30dff89c328ed29bbe;
  - SpeiserDerivCore.lean cb9cba1d2a16d2df36a39fe6637c17b8;
  - arb_winding.py fa57acf60f8d568240df6ed718296cda;
  - fakes_library.py 9bfdce5d3efddaa9641cdb7634953a62;
  - wall2_fakes/certs/offline_zero_boxes.cert.json 857aa9dcb3574adfa99d6d8d58ddb252;
  - docs/REFLECTION_TRACK_DESIGN.md 8fb31c47552af19cce4f5ab82b7f5b8b.

conjecture1_proved = False.

## Dated scope note, 2026-11-05 (bb REVIEW_DHZ1_CLOSE d2a210a0, F2; the user's approval 2026-11-05)

The approved text above is unchanged. In section 5's "does not refute" item (b), read the Kaczorowski–Perelli step as:
"...by CORE's degree-1 theorem (Kaczorowski–Perelli, stated for S#, i.e. with finite order; CITED-SECOND), the class
**with finite order added** shrinks to {ζ}...". K–P's classification is for S#, which includes finite order (S2's growth
clause), and ZetaLikeNoEP omits finite order (item (c)). The conclusion of (b) is unchanged: EP5 has degree 2.
On the same date the user approved bb's close review (KT item 6 PASS) after the read-back, and KT-DHZ1 v2 was numbered KT77.

---

**Erratum (2026-11-08, appended; the text above is unchanged).** The auditor's release-sample review (S32) found that the §3.3
licensing note's "Nothing here is public" was true of the internal draft and is false for the published copy in the survey
record. The note referred to the licence of a private repository. For the published record, the licence is the one in the
public repository's LICENSE file.
