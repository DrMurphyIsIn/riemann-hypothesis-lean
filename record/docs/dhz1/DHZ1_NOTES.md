# DHZ1_NOTES: the EP5 proof tree, for bb's close review (KT-DHZ1 v2, EP5 only)

**conjecture1_proved = False. This is NOT progress on the Riemann Hypothesis.** A zero of a function that is not ζ
says nothing about ζ's zeros.

Written 2026-11-03 by the DHZ-1 build agent (track X2 fork). Labels as in DHZ1_SCOPE.md: **PROVED** = a kernel-checked
Lean declaration in this tree at Lean v4.34.1 / Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612; **CITED** = classical,
not formalised; **COMPUTED** = a Python/mpmath script of ours; **INFERRED** = our reasoning. Every md5 is `md5 -q`,
computed before being quoted. The full per-file manifest is lean/FROZEN.md.

Inputs that govern this tree: DHZ1_SCOPE.md v2 (c99850b4f3a346edc383c3ae0b066a18) with the user's 2026-11-02 decisions
(EP5 ONLY; DH target 2 deferred; the FE PROVED, never cited); bb's scope review (U1–U4); bb's F0 review
REVIEW_DHZ1_F0.md (9838c5d5e367a5b4decf83c2861156eb; PASS with notes N1–N3).

## 1. The three framing sentences (KT (7)), which every artefact carries

1. Not progress on RH; conjecture1_proved = False.
2. A kernel-checked instance of a classical fact: that the Epstein zeta function of x² + 5y² has zeros off the
   critical line (Potter–Titchmarsh 1935, Davenport–Heilbronn 1936; FROM MEMORY, not yet checked at source).
3. The identification of `F` with Σ'(m² + 5n²)^{-s} is CITED (classical) and COMPUTED for n ≤ 2000
   (data/ep5_zero_out.txt); it is not proved here and appears in no statement (track O was optional and not done).

## 2. What is PROVED: the 22 F0 statements

All 22 theorem statements are byte-identical (whitespace-normalised) to F0_STATEMENTS.lean
(ded2981d53857946613e0b266c85764e, bb PASS), checked by X/check_f0_statements.py (22/22 IDENTICAL, each found in exactly
one tree file). Every one has `#print axioms` = [propext, Classical.choice, Quot.sound] (lean/logs/DHZ1_Main.out,
22 headers; guard X/axiom_guard.py PASS), and the seven load-bearing targets pass the independent closure walk of §6.
Definitions (frozen, sorry-free): lean/DHZ1Defs.lean b6bc97d1a6bd6620c404077dd85d6040 — `χm4` (= `ZMod.χ₄` into ℂ),
`χ5` (= `quadraticChar (ZMod 5)` into ℂ), `χm20` (= `changeLevel` product at 20), `F s = ζ s · L(χm20) s + L(χm4) s ·
L(χ5) s`, `z₀ = 167/179 + i·16429350/2²⁰`, `ZetaLikeNoEP`, `zetaCoeff` (= 0 at 0, else 1; bb's F0 note).

| # | theorem (namespace DHZ1) | content | file (md5) |
|---|---|---|---|
| 1–3 | χm4_ne_one, χ5_ne_one, χm20_ne_one | the characters are non-trivial | B/DHZ1B_Chars.lean (a15ba79a53a227dd439c34a1a92c4f9f) |
| 4–6 | χm4_odd, χ5_even, χm20_odd | parities | same |
| 7–9 | χm4_isPrimitive, χ5_isPrimitive, χm20_isPrimitive | conductors 4, 5, 20 | same |
| 10 | F_offline_zero | ∃ ρ, F ρ = 0 ∧ 0.9328 < Re ρ < 0.9331 ∧ 15.668 < Im ρ < 15.669 | Z/DHZ1Z_Zero.lean (fb7abe0c5c5f227274c9273c4f21555f) |
| 11 | F_offline_zero_strip | ∃ ρ, F ρ = 0 ∧ 1/2 < Re ρ < 1 | same |
| 12 | F_offline_zero_unique | ∃! ρ ∈ closedBall z₀ 10⁻⁴, F ρ = 0 | same |
| 13 | F_eq_LSeries | F = LSeries(1 ⍟ χ₋₂₀) + LSeries(χ₋₄ ⍟ χ₅) on Re s > 1 | A/DHZ1A_Coeff.lean (1bdc2d650eb53531b616dcc577ce1de0) |
| 14 | F_coeff | ∃ a : ℕ → ℕ, a 1 = 2, all a n even, a n ≤ 2 d(n), F = Σ a(n) n^{-s} on Re s > 1 | same |
| 15 | F_no_euler_product | no multiplicative b with LSeries b = F/2 on Re s > 1 | same |
| 16 | F_differentiableOn | DifferentiableOn ℂ F {1}ᶜ | B/DHZ1B_Chars.lean |
| 17 | F_residue_one | (s−1)F(s) → L(1, χ₋₂₀) ≠ 0 | same |
| 18 | F_functional_equation | 20^{(1−s)/2}Γℝ(1−s)Γℝ(2−s)F(1−s) = 20^{s/2}Γℝ(s)Γℝ(s+1)F(s) for s ∉ ℤ | B/DHZ1B_FE.lean (e2fc233b182d524449e8a3db5a580209) |
| 19 | zetaCoeff_spec | the three `coeff` clauses for ζ with the b 0 = 0 witness | X/DHZ1X_Class.lean (9a1601fad0d105dfeae2d7de99fb6297) |
| 20 | zetaLikeNoEP_zeta | ζ is in the class (non-vacuity) | same |
| 21 | zetaLikeNoEP_F | F/2 is in the class | same |
| 22 | barrier | ¬ ∀ G ∈ class, zeros in 0 < Re < 1 lie on Re = 1/2 | X/DHZ1X_Barrier.lean (b8afd1530fb65973e3f44996f66bb4c1) |

Root module: lean/DHZ1_Main.lean (99eca6bb274926afc4d71e13eec6df42): imports the tree, `#check`s the 22 statements,
`#print axioms` on all 22.

**The FE is PROVED** (the user's decision honoured; the FE-CITED fallback was never used). Root numbers: g(χ₋₄) = 2i,
g(χ₅) = √5, g(χ₋₂₀) = 2i√5, all three root numbers = 1, computed in Lean by direct evaluation over ZMod 4 / 5 / 20
(B/DHZ1B_FE.lean, `rootNumber_χm4/χ5/χm20`), exactly bb's hand values in REVIEW_DHZ1_F0 (b).

## 3. What is CITED, COMPUTED, INFERRED (not in any statement)

- CITED: F = Σ'(m² + 5n²)^{-s} (the Epstein identification; track O not done). Finite order / polynomial growth (S2's
  growth clause) — deliberately NOT in the class (scope §4.7). Potter–Titchmarsh / Davenport–Heilbronn (FROM MEMORY, not yet checked at source) as the
  classical source of off-line zeros. Kaczorowski–Perelli's degree-1 theorem (via CORE) in §5(b) below.
- COMPUTED: ρ ≈ 0.932969697485414 + 15.668249531278472 i (data/ep5_zero.py); a(n) = r_{x²+5y²}(n) for n ≤ 2000;
  the mpmath cross-checks of every kernel-checked ball (V/gen_v1.py); the margin planning (data/cert_plan2.py);
  arb_fakes' bb-reviewed Arb winding box [0.923, 0.943] × [15.658, 15.678] as a cross-check only (it enters no proof).
- INFERRED: nothing load-bearing. The route choices (contraction over Rouché; Hurwitz EM over Chowla–Selberg) are
  design, not claims.

## 4. The proof architecture, track by track

**Definitions (DHZ1Defs).** The F0 file with its 22 stubs stripped; the definitions are byte-for-byte those bb
reviewed. No hand-typed character table appears in any definition or statement: χ₋₄ is Mathlib's `ZMod.χ₄`, χ₅ is
Mathlib's Legendre symbol `quadraticChar (ZMod 5)`, χ₋₂₀ is their `changeLevel` product at 20; `F` uses
`riemannZeta` and `DirichletCharacter.LFunction` (Mathlib's analytic continuations).

**Track A (coefficients; A/DHZ1A_Coeff.lean, 405 lines).** ℤ-valued tables c4 = χ₄, c5 = quadraticChar(ZMod 5),
c20 = c4·c5 as `ArithmeticFunction ℤ` (completely multiplicative); kZ := ζ ∗ c20 (the ideal counts of ℚ(√−5)) and
gZ := c4 ∗ c5 (the genus part), both `IsMultiplicative`. At prime powers kZ(pᵉ) = Σ_{i≤e}(uv)ⁱ and gZ(pᵉ) = vᵉ·kZ(pᵉ)
with v = χ₅(p) ∈ {±1} (v = 0 separately), so |gZ| ≤ kZ and gZ ≡ kZ (mod 2); lifted to all n by
`Nat.recOnPosPrimePosCoprime`. Witness a := (kZ + gZ).toNat: a 1 = 2, even, ≤ 2·kZ ≤ 2·d(n); a 0 = 0 as the divisors
bound forces. The convolution form `F_eq_LSeries` ties the LSeries convolutions to kZ/gZ pointwise
(`LSeries.convolution_def`, `χm20_nat`: changeLevel product = cast of the table, unit and non-unit cases). No Euler
product: `LSeries.eq_of_LSeries_eventually_eq` forces b n = a n / 2 (the abscissa = ⊤ case excluded via
`LSeries.tendsto_atTop`, limit 1 ≠ 0), then b 6 = b 2 · b 3 contradicts a 2 = a 3 = 0, a 6 = 4 (`decide`). Note for bb:
a is NOT identified with r_{x²+5y²} (track O, as scoped); the identity χm20 n = χm4 n · χ5 n on ℕ uses
`MulChar.map_nonunit` when 2 ∣ n or 5 ∣ n.

**Track G (Hurwitz Euler–Maclaurin; G/DHZ1G_HurwitzEM.lean, 780 lines; the main risk R1).** For 0 < a ≤ 1, N ≥ 1,
s ≠ 1, Re s > 1 − 2K: `hurwitz_em_order_ext` (hurwitzZeta a s = hFiniteM m a s N + (−1)^{m−1} hTail a s N m / m!) and
`hurwitz_em_orderK_enclosure_ext` (‖hurwitzZeta a s − hFiniteM (2K) a s N‖ ≤ |B_{2K}|/(2K)! · ‖(s)_{2K}‖ ·
(N + a)^{−(σ+2K−1)}/(σ+2K−1)), mirroring Arda's `EMOff.em_zeta_orderK_enclosure_ext` with base N + a; plus the
evaluator-facing `hFinite`/`hCorr` form, the odd-saw variant, and `hurwitz_em_enclosure_zmod` (the `ZMod.LFunction`
summand, j ≠ 0, a = j.val/q). Route: the base identity on Re s > 1 straight from Mathlib's
`hasSum_hurwitzZeta_of_one_lt_re` and the vendored generic window EM `euler_maclaurin_one_window_cpow`; order raising
via the generic `em_saw_step_window_cpow`; continuation as a Mellin transform of the shifted saw cut y ↦ B̃_m(y − a) on
(N + a, ∞) (change of variables `integral_add_right_eq_self`), then the identity theorem on the punctured half-plane
{Re z > 1 − m} \ {1} anchored at s = 2. `hTail_norm_le` needs a > 0 (`integral_Ioi_shift_rpow`); a = 0 is ζ, covered by
the vendored EMOff. 0 heartbeat bumps. K-1 was not approached (about 2 hours).

**Track B (characters, pole, FE; B/DHZ1B_Chars.lean 206 lines, B/DHZ1B_FE.lean 336 lines; risk R2).** Non-triviality
by a unit with χ = −1; parity by the value at −1; primitivity via `factorsThrough_conductor`, divisor lists by `decide`,
`FactorsThrough.mono` to the maximal proper levels (10 and 4 for 20; 2 for 4; 1 for 5), refuted by the units 11, 13
(resp. 3). Pole: `riemannZeta_residue_one`, continuity of the three L-functions at 1, `LFunction_apply_one_ne_zero`.
FE: `IsPrimitive.completedLFunction_one_sub` with root number 1 and χ⁻¹ = χ (`IsQuadratic.inv`), the Γ-factor forms
off ℤ (`Gammaℝ_eq_zero_iff` guard), `completedRiemannZeta_one_sub` for ζ, and 20^w = 4^w·5^w. The Gauss sums were
evaluated DIRECTLY over ZMod 4 / 5 / 20 (`gauss{4,5,20}_expand`: sum over ZMod N → range N, tables by `decide`, exact
trigonometry from Mathlib's cos(π/5) = (1 + √5)/4 with double angles and shifts). For bb: Mathlib's `gaussSum_sq` (and
the GaussSumProd section) requires the source ring to be a FIELD, so it is unusable for ZMod 4 and ZMod 20; no CRT
multiplicativity was needed. 0 heartbeat bumps.

**Track V1 (the two point enclosures; V/DHZ1V_Ball/Class/z0/z1/Points.lean; generator V/gen_v1.py
d85e33ff1abde2cd2672a66ddb1fa425 on the bit-exact Python mirror of Arda's evaluator).** The vendored Nat-only
off-line evaluator (`ArbEcon.Off.runO`, soundness `chunkO_sound`/`InvO`) is UNCHANGED: it is run one term at a time at
σ = 167/179, t = 16429350/2²⁰ (and 16429414/2²⁰ for z₁ = z₀ + i·2⁻¹⁴), every state kernel-checked in one 319-step
`chainOK` by `decide +kernel`, and the m-th term ball is the difference of consecutive accumulators. Residue-class sums
Σ_{n<N} (qn + j)^{−s} are Finset sums of term balls; q^{−s}·hFinite K (j/q) s N = Σ_{n<N} (qn+j)^{−s} + X^{−s}·hCorr'
with X = qN + j and `hCorr_eq` the exact Gaussian rational (mirrors Arda's `corrDataG` with the extra q^{i+1}
factors); the K = 6 even-saw remainder as a rational EN/ED (`remH6_sound`, |B₁₂| = 691/2730, `rpow_neg_le_of_pow`
certificates with Rd = 2¹²⁸); character weights from track A's tables by `decide`; ζ as the a = 1 class through the
vendored `checkG`-free route (`zeta_sound`); complex ball calculus `CB`/`CBOK` with soundness (`CBOK_add/mul/
mulGauss/enlarge`). Parameters: N = 15 terms per residue class for every modulus, K = 6, Mmax = 319, `nfuel = 512`
explicit (bb N3) with the Lean theorem `noFallback … = true` (no amplitude bracket fell back to [0, 2^P m^b]) and the
generator asserting the same. Results (scale 2⁶⁴): F(z₀) = (−622373807717018 + 30410944728579 i)/2⁶⁴ ± 24665664794/2⁶⁴,
i.e. ≈ −3.37389517e-5 + 1.64858062e-6 i, η₀ ≈ 1.34e-9; F(z₁) = (−215604971050594 + 4326769050584098 i)/2⁶⁴ ±
24666349255/2⁶⁴, i.e. ≈ −1.16879689e-5 + 2.34554620e-4 i. mpmath (dps 40) cross-check: ζ, L(χ₋₂₀), L(χ₋₄), L(χ₅) and F
all enclosed at both points. Kernel time 7 s per point (K-3's 2 h ceiling is nowhere near). Negative control
`DHZ1V_z0neg` (centre + 1): refused by the kernel.

**Track V2 (the crude uniform bound; V2/DHZ1V2_Ball.lean, V2/DHZ1V2_Num.lean generated by V2/gen_v2.py
cb9df595c51b43d22d1be9e799f66dca).** `F_norm_le_on_ball : ∀ z ∈ closedBall z₀ (1/10), ‖F z‖ ≤ 2239/100` and
`F_differentiableOn_ball`. Real arithmetic only, every bound uniform on the ball (Re z ≥ 83/100, ‖z‖ ≤ 168/10,
|z − 1| ≥ 31/2): ‖L(χ, z)‖ ≤ Σ_{j coprime} ‖q^{−z} ζ(z, j/q)‖ (non-units contribute 0, |χ| ≤ 1), each class by track G's
`hurwitz_em_enclosure_zmod` with termwise bounds (qn + j)^{−σ} ≤ (qn + j)^{−83/100} certified by 74 kernel checks
`Rd¹⁰⁰ ≤ Rn¹⁰⁰·m⁸³`, ζ by the vendored `em_zeta_orderK_enclosure_ext`; N = 4, K = 5. Breakdown: Mζ ≤ 2.489,
M₂₀ ≤ 3.93, M₄ ≤ 2.76, M₅ ≤ 4.57, Mb = MζM₂₀ + M₄M₅ ≤ 22.39. The plan's crude value was 36.3 and K-2's threshold 109:
not approached.

**Track Z (the zero; Z/DHZ1Z_Contraction.lean, Z/DHZ1Z_Data.lean generated by Z/gen_z.py
e3f329e7cd2d24c53af9f3bb182ec389, Z/DHZ1Z_Zero.lean).** Route C of scope §2.3, nothing sampled. The general lemma
`exists_unique_zero_of_contraction` is the P0-a probe byte-for-byte (only the namespace line differs): Banach fixed
point of g(z) = z − F(z)/c on the closed disc from `ContractingWith.fixedPoint` and the mean value inequality
`Convex.norm_image_sub_le_of_norm_deriv_le`. Steps: (ii) Cauchy (`norm_iteratedDeriv_le_of_forall_mem_sphere_norm_le`
with n = 2 on balls of radius R − r inside V2's ball): ‖F''‖ ≤ K2 = 2·Mb/(R − r)² on closedBall z₀ r; (iii) F' is
K2-Lipschitz on the disc and the MVT on [z₀, z₁] for g = F − F'(z₀)·w gives ‖F'(z₀) − D̃‖ ≤ (η₀ + η₁)/h + K2·h with
D̃ = (c₁ − c₀)/(ih) from V1's centres; (iv) ‖1 − F'(z)/c‖ ≤ q on the disc, with ‖c‖ ≥ Re c; (v) ‖F(z₀)/c‖ ≤ (1 − q)·r;
then the unique zero, and the box from `re_mem_of_mem_closedBall` and its Im analogue. The instance data are
GENERATED (bb N1) from the proved V1/V2 numbers; gen_z.py refuses if q ≥ 1, if h0 fails, or if the F0 box does not
strictly contain the disc box. Since the disc box [0.932861, 0.933061] × [15.668149, 15.668349] lies strictly inside
the F0 box (0.9328, 0.9331) × (15.668, 15.669), **N1: no delta** — the F0 statements were kept verbatim.

**Certified constants** (Z/DHZ1Z_Data.lean, each a rational literal with a `norm_num` fact):
r = 10⁻⁴, R = 1/10, h = 2⁻¹⁴; Mb = 2239/100; K2 = 4478000000/998001 ≈ 4486.97; D̃ = 4296358105855519/2⁵⁰ −
50846104583303/2⁴⁷ i ≈ 3.8159325529 − 0.3612833025 i; c = 38159/10000 − 3613/10000 i; ‖D̃ − c‖ ≤ dc =
34656881603831/703687441776640000 ≈ 4.925e-5; q = 947/5000 = 0.1894 (q_exact ≈ 0.18938); h0: (|Re c₀| + |Im c₀| + η₀)/Re c
≈ 9.274e-6 ≤ (1 − q)·r ≈ 8.106e-5, slack 8.74×. Evaluator: σ = 167/179, N = 15 per class, K = 6, nfuel = 512, P = 64.

**Track X1 (class membership; X/DHZ1X_Class.lean, 118 lines).** ζ: witness `zetaCoeff`, `LSeries_congr` off n = 0 +
`LSeries_one_eq_riemannZeta`; holo from `differentiableAt_riemannZeta`; pole `riemannZeta_residue_one`; fe with Q = 1,
e = 0 via track B's Γℝ·ζ = Λ off 0 and `completedRiemannZeta_one_sub`. F/2: b = a/2 from `F_coeff` (evenness gives an
exact `Nat.cast_div`; `LSeries_smul`), Ramanujan by `Nat.div_le_of_le_mul`, holo `F_differentiableOn.div_const`, pole
c = L(1, χ₋₂₀)/2, fe with Q = √20, e = 1 through the one new identity `sqrt20_cpow : (√20 : ℂ)^w = 20^{w/2}` and
`F_functional_equation` halved.

**Track X2 (barrier and close-out; X/DHZ1X_Barrier.lean, DHZ1_Main.lean, the audit, guard, freeze).** `barrier` from
`zetaLikeNoEP_F` and `F_offline_zero` (F ρ = 0 ⇒ F ρ/2 = 0; 0 < 0.9328 < Re ρ < 0.9331 < 1; Re ρ ≠ 1/2 by linarith).

## 5. The barrier, stated and scoped (KT (5)); bb's N2 is binding

**The closure-rule link, relative to the class.** Among the axioms of `ZetaLikeNoEP` — a Dirichlet series with
natural-number coefficients, b(1) = 1 and the Ramanujan bound 2 d(n); holomorphy off s = 1; a simple pole with
non-zero residue at s = 1; a Γℝ-type functional equation of degree ≤ 2 for s ∉ ℤ — F/2 satisfies every one, and the
only Selberg axiom it fails is the Euler product (`F_no_euler_product`). So, **relative to the class's axioms**, EP5
fails at, and only at, the Euler product. Finite order (S2's growth clause) is NOT an axiom of the class; it is
classically true of F and CITED, but an argument that uses it is outside what the barrier tests (see (c) below).

The two lists below are copied VERBATIM from DHZ1_SCOPE.md §5 (c99850b4).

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

**Honest framing** (scope §5, verbatim). The barrier is a logical triviality once the zero and the class membership
are kernel-checked. Its value is that both are kernel-checked. The mathematics is classical (Potter-Titchmarsh 1935,
Davenport-Heilbronn 1936; FROM MEMORY). It is NOT progress on RH. It refutes no published argument by itself. It
locates no zero of ζ. It does not change CORE. Any change to the closure rule's EP5 entry, for example "EP5: off-line
zero kernel-checked (DHZ-1)", goes through a dated new CORE version with the user's approval.

## 6. The axiom audit (KT (1a), (1b)) and the frozen tree

- **Closure walk** (lean/X/DHZ1X_AuditLib.lean, run by lean/X/DHZ1X_Audit.lean; log lean/logs/DHZ1X_Audit.out):
  independent of the `#print axioms` / `collectAxioms` caches (memory reference_print_axioms_cached): from each target
  it walks every reached constant's type, value (proof / definition body / opaque value), constructors and recursor
  rules to a fixed point, requires the axiom set to be exactly {propext, Classical.choice, Quot.sound}, forbids
  `sorryAx`, `Lean.ofReduceBool`, `Lean.ofReduceNat` (the `native_decide` axioms), and cross-checks `collectAxioms`.
  PASS for all seven targets: closures F_offline_zero 59,487 constants, F_offline_zero_unique 59,486, barrier 62,350,
  zetaLikeNoEP_zeta 54,533, zetaLikeNoEP_F 60,067, F_functional_equation 58,034, F_no_euler_product 56,480; walked
  axioms = collectAxioms = {propext, Classical.choice, Quot.sound}; forbidden met: none. `#dhz1_dupcheck`: each of the
  22 F0 names is declared in exactly one imported module (the duplicate-import footgun, memory
  reference_lean_duplicate_import_silent). Negative control lean/X/DHZ1X_AuditNeg.lean (never built into the tree):
  `bad : False := sorry` → AUDIT FAIL [sorryAx]; `bad2` resting on a hidden `axiom` two levels down → AUDIT FAIL
  [hidden_axiom, propext]; exit 1 (lean/logs/DHZ1X_AuditNeg.out).
- **Wrap-safe guard** X/axiom_guard.py: joins wrapped lists (memory reference_print_axioms_line_wrap), one closed list
  per header, exact allow-list, exact header count 22, sorryAx/ofReduce* grep, error grep. Tests (X/guard_tests/):
  the real DHZ1_Main.out PASS; wrapped_ok (lists re-wrapped one-per-line in Lean's format) PASS; wrapped_sorry (sorryAx
  on a continuation line) FAIL; wrapped_21 (one header dropped) FAIL; wrapped_unclosed (truncated list) FAIL.
- **From-scratch rebuild** X/build_all.sh into the fresh dir lean/.lake/build_frozen (bin/dhzlean_frozen.sh; the
  working build dir is never on its LEAN_PATH): the 36 modules of X/build_order.txt (18 vendored Arda files at
  af4fde89 with the one recorded heartbeat diff, VENDORED.json re-verified 18/18 by X/freeze.sh; then DHZ1Defs, A, G,
  B, V, V2, Z, X, DHZ1_Main) then the guard. Result and timing: lean/FROZEN.md.
- **Manifest** lean/FROZEN.md: every file's md5 (X/freeze.sh), the pin, the build order, the generators
  (P0/gen_p0c.py f52b172514734f902dc8a54103f880bd, V/gen_v1.py d85e33ff…, V2/gen_v2.py cb9df595…, Z/gen_z.py
  e3f329e7…) and the Python mirror of the evaluator (offline_model.py 8e6e1ad175dde7cbf77729b8074b0bac,
  arbecon_model.py a92976c5d736bcdb6026aef6d5ca8757, copied from Arda af4fde89).

## 7. Governance record

- Pin: Lean v4.34.1 / Mathlib d13f23b ONLY (U1; the v4.32.0 alternative dropped). The 18 vendored Arda EM modules
  (origin af4fde8972eb6d4e78c7d9a95933b18b81adf52d, verified by reading the worktree's HEAD file, no git) received
  their first fixed-kernel check here (P0-b).
- Lean ran ONLY through lean/bin/dhzlean.sh (plain `lean` + explicit LEAN_PATH over [local path] replay tools]'s package builds,
  one leanlock slot, `df -g /` guard) and its frozen-dir twin. **No lake command of any kind was run** (U2), never on
  the shared packagesDir. No git command; nothing pushed, nothing public.
- One Lean slot: track Z's build waited ~27 min (then 50 min in the fork's own attempt) on another session's
  ehc1/release5 fresh `lake build` (pid 35000) that held /var[temp dir]; no second slot was taken.
- Disk: 121 GB free at start; 102 → 97 → 71 GB as other sessions built; never below the 40 GB stop.
- Numerics: Python/mpmath only, BLAS pinned to 1 thread; no job over 30 min (longest Lean job: 90 s for the 18
  vendored modules; the audit 45 s).
- No `sorry`, no `native_decide`, no `maxHeartbeats` bump anywhere in the DHZ-1 modules (the single recorded bump is
  the vendored EMZetaComplex.lean:506, VENDORED.json).
- Kill conditions: K-1 (Hurwitz EM) — not approached; K-2 (Mb > 109) — Mb = 22.39; K-3 (kernel time > 2 h) — seconds;
  K-4 (class cannot admit ζ) — `zetaLikeNoEP_zeta` proved. K-5 is DH-only (deferred).
- Agent-days: all tracks completed on 2026-11-02/03, well inside the scope's 12–17.5-day estimate.

## 8. Open items for the close (X3/X4, not in this tree)

- KT (2) negative controls (2a)–(2i): (2a) ζ at z₀, (2b) ζ·L(χ₋₂₀), (2c) EPQ2, (2d) two zeros in one disc incl. bb's
  near-edge pair, (2e) F_ε = ζL(χ₋₂₀) + (11/10)L(χ₋₄)L(χ₅), (2f) χ₋₂₀(3) flipped in the weight table, (2g) claim-side
  boxes, (2h) proof-side (sorry chunk / axiom remainder / native_decide — the audit's negative control already covers
  the sorry and hidden-axiom cases), (2i) pole guard at 1 + i/100. Done so far: V1's centre corruption refused; P0-c's
  two state corruptions refused; the audit's two controls refused.
- KT (1) Comparator with nanoda ([local tools] v4.34.0 tag with toolchain v4.34.1; nanoda 37cb87b7; sandboxed shim with
  `--cap-drop ALL`), both kernels.
- KT (6) bb's independent replay: re-derive the contraction inequalities, Mb and the Hurwitz EM remainder; recompute
  ρ, D̃, c, q with separate code; re-run the controls; replay with both kernels; review the barrier wording.
- KT (8) the user's read-back; KT number assigned at round closure (KT_INDEX rule).
- Optional, not load-bearing: track O (Epstein identification), finite order as a class clause, DH target 2
  (deferred by the user).

conjecture1_proved = False.

## Addendum (2026-11-04): close-out of the open items — controls (X3) and the two-kernel replay (X4)

conjecture1_proved = False.

- **Negative controls, KT (2a)–(2i): all nine PASS** (lean/X/CONTROLS.md 0e4fa4e7e271ad6304a6d083ba4158b9): for each, the honest
  generator refuses (transcript saved) AND the forced emission fails to build at the intended line. 2a ζ (|ζ(z₀)| = 1.098: q ≥ 1 and
  h0 fail), 2b ζ·L(χ₋₂₀) (h0), 2c EPQ2 (Re c < 0, q ≥ 1, h0), 2d two zeros in one disc (POSITIVE theorem `no_cert_of_two_zeros`: no
  (c, q < 1) satisfies the contraction hypotheses for a function with two distinct zeros in the disc — uniqueness is part of the
  lemma's conclusion; bb's 1e-9-inside-the-edge pair at abscissa 1/7 included), 2e F_ε (h0 fails: |F_ε(z₀)| = 0.093), 2f χ₋₂₀(3)
  flipped in the weight table (the kernel check `Fball_eq` reduces to false: the numbers are tied to Mathlib's χm20 through the
  LFunction/hurwitzZeta identity), 2g claim-side (shifted box; Re ρ = 1/2), 2h proof-side (sorry → AUDIT FAIL [sorryAx]; EM remainder as
  an axiom → AUDIT FAIL; native_decide → AUDIT FAIL on the aux axiom `…_native.native_decide.ax_1_1`), 2i pole guard (POSITIVE
  `pole_guard`: F is not DifferentiableOn the ball about 1 + i/100; the generator refuses a centre within 1/10 of 1). (2j) is DH-only,
  deferred with DH. Findings for bb are in CONTROLS.md ("Findings for bb" 1–4); the load-bearing one: the audit's axiom-SET
  check catches native_decide, the forbidden-NAME list alone would not (Lean.ofReduceBool is not in the walked closure).
- **Two-kernel replay, KT (1): ACCEPT** (X4/REPLAY_X4.md): lake-free Comparator (comparator-nolake 2da1112f, option A of bb's
  REVIEW_COMPARATOR_LAKEFREE), lean4export b8b81a76, nanoda PINNED 37cb87b7, challenge = F0_STATEMENTS (ded2981d) built fresh first,
  solution = the 36 frozen oleans (md5-identical to lean/.lake/build_frozen): all 22 statements match, `nanoda kernel accepts`,
  `Lean default kernel accepts`, EXIT 0 (106 s, 6.2 GB RSS). Must-reject controls: skipKernelTC bogus lemma → nanoda panic + Lean
  kernel reject; sorry → `Illegal axiom detected: 'sorryAx'`; tampered challenge box → `theorem statement do not match`. Standalone
  export 449 MB / 8.3 M lines with all 22 targets (not empty); direct pinned nanoda exit 0. **Deviation:** macOS has no
  landrun/bwrap, so the runs are NOT sandboxed (pass-through shim), as in the Q78 CT re-runs.
- **Still owed for close (KT (6), (8)):** bb's independent replay and recomputation (Arb cross-check of ρ, D, c, margins; re-run of
  the controls; both kernels), the user's read-back, and the KT number at closure. Nothing is public.

**Erratum (2026-11-08, bb REVIEW_PLAN2_HEATFLOW H-R9).** §1 called the Potter–Titchmarsh 1935 and Davenport–Heilbronn 1936
citations CITED, while §5 calls them FROM MEMORY. Neither has been checked at source, so both now read FROM MEMORY. REVIEW_DHZ1_CLOSE F4
(check both before any public use) still stands. Pre-edit copy: DHZ1_NOTES_ffeef867.md.
