# DQ-1 waves 2–3: synthesis (lead, 2026-11-01)

This synthesis covers dive 2 (S1–S4), the repair wave (P1–P5), the combination wave (X0–X4) and the Lean build. Every claim
below has been AI-reviewed by bb (named REVIEW_* files in dq1/). None is an operator read-back. conjecture1_proved =
False. **Nothing here is progress on RH.** It consists of certified records, proved lemmas, sharpened obstructions and new
calibration objects.

The user's framework, applied throughout: "Let's have a positive mindset … if you find obstructions then the next step should
always be to attempt a creative way around the obstruction … utilize Telperion … try combinations of all the prior rounds."

## 1. Headline results

| # | Result | Trust class | Where | Status |
|---|---|---|---|---|
| 1 | **Full-class Weil-positivity window at L = 1.15:** 1.4125e-43 ≤ λ*(1.15) ≤ 4.8118e-43. It is past Liu's 17/16 and past H's crossing at 1.1295, with H certified NEGATIVE at the same L and parameters. Also 3.7558e-35 ≤ λ*(17/16) ≤ 7.5211e-35 (Liu: 2^-49162) and λ*(1.0) ≥ 4.2169e-30 | Arb certificate; uses kernel RH to 11000 (banking); bb reproduced it bit-for-bit | X1 memo 1a36b1d3; REVIEW_X1_FINAL abf22096 | **INTERNAL** (the user: "Keep internal for now") |
| 2 | **C2: unconditional large-conductor Λ_χ.** For χ real primitive with m ≥ 1e8, Λ_χ ≤ T(L) + b/2. This is 0.27643 at 1e8 and < 9/32 for every m ≥ 1e8, and asymptotically ~ √5·loglog m/log m. No GRH, no OAI 7/8, Siegel zeros allowed | Arb certificates, sources read at source (FGMPS, Planat, H-B, BMOR, DLMF), AI proofs; "< 9/32 ∀ m ≥ 1e8" is also a **Lean theorem** (no Arb input) | P5 memo e3676c4c §A.13; REVIEW_P5_FINAL 9ae4f16c; DQ1_P5.lean | **COMPLETE (re-closed 2026-11-01).** Y3 found certifier defects B1–B3 and bb added B4. All four were fixed. Then G1 was re-run (Y3/g1_rerun: 67,679 leaves, 0 failed, worst −0.9999990867) and LX was re-run (y3_big2 aafeba32 → 5aa52aef, 3,069 boxes, 0 failed). bb reproduced both bit-for-bit (REVIEW_Y3_G1 4b4d8aab). P5's ledgers and LX are SUPERSEDED (P5/SUPERSEDED.md). Release is the user's decision. The Lean '< 9/32' theorem is unaffected |
| 3 | **Twist tolerance ("precision = phase"), the first certified instance.** Full-class brackets 3.4499999e-5 ≤ θ*(2L = 1.07) ≤ 3.6785e-5 and 1.3199999e-5 ≤ θ*(log 3) ≤ 1.4465e-5. θ* is linear in the margin. KT74 quantified: no 2-twist-invariant property implies window positivity past L = 0.3634 | Arb plus Telperion psd; bb-reviewed | X2 memo 194b3384; REVIEW_X2_FINAL 6a150aea | Internal |
| 4 | **A local, configuration-conditional exclusion above the RH-verified height (not a zero-free region).** m_{1e7} > 0 is certified on [1e13, 1e13 + 1000]. It follows that there is no zero with γ ∈ [1e13 + 50, 1e13 + 950] and β − ½ ≥ 0.4347 whose neighbours within 1000 are on the line. It does NOT beat MTY/VK for clusters | Arb; 20.4 CPU-h | P2 memo 62b4df66 §14; delta with bb | Internal; the cluster clause is open (Y2, wave 4) |

## 2. Proved theorems (bb-reviewed)
- **P1 G3 + P7.1, and X2 Theorem C.** In degree 1, an Euler product with Λ ≥ 0, a Γ-FE and finitely many poles forces
  F = ζ (finite order assumed). Positivity plus a pole budget excludes every graft fake. Removing the grafts exposes CORE's core
  (a closed loop).
- **P2 Theorem M.** The Cesàro Euler-model margin is a Fejér sum over the zeros, i.e. Weil's form on modulated boxes. This is
  LY-1 Gate 9's "missing object". Also O28 (the positivity–approximation dichotomy) and M3-iso.
- **P3 Theorem A′.** QC-1's "exponential margin" holds only in prime coordinates; the true separator is D-stability.
- **P4.** The route-B reduction is exact, and route B is closed below σ = 3/4 for every Atkinson-dual method (Telperion-certified
  at sketch level).
- **X4 Lemma W-B.** No fixed-L statement can see a pole budget. Also the AMP barrier: it is equivalent to the subconvexity
  bound 13/84 → 9/68.
- **S1.**
  - Lemma F's converse: the cosh flow is exact, with h_* = sup β − ½.
  - Pólya's growth classes form a dichotomy: faithful or easy, never both.
  - Lemma H′: the excursion rule, with ER-global ⇔ RH.
- **S2.** Lemma HC (Hecke-commuting multipliers are ±1 twists) and Lemma CI. The Knopp family Z_{s0} is not an LP-preserver.
- **S3.** The rank lemma, the exact Hecke-Grössencharacter splitting, the QGRH ladder via Kronecker, and O-mono.
- **S4.** Lemma E, now **KT75**: unitary axis = Euler edge. BG coverage is per operator, and the extra FE term is rank one.
- **X3.** A1, the Bessel-free Rouché certificate for Q(√−163), together with the proved S0′ threshold 4πe^{−γ}. Folded into
  KT17(c).

## 3. Calibration zoo: new certified fakes
- the 2/5-geodesic function (exact self-dual FE, off-line zeros);
- the Leech Epstein zeta (conditional on Deligne);
- Z1, the Gaussian-window model-set zeta of Q(√5) (hand tails reviewed by bb);
- Z2, the ray-class mod-7 window fake (pure Arb);
- D-arith over F₃[T] (θ = 0, a real planted zero at 0.631);
- the Knopp Z_{s0}, the closest fake (float, RH-true to ~115).

## 4. Located obstructions recurring across agents (CORE-line candidates; Y0 and Y4 now examining them)
1. **Location-free eigenvector vs positivity** (S4 §12.1, S2, S3, S1, P2). Every construction either sees every zero or carries
   a sign, never both.
2. **The isolation/cluster clause** (P2, X1/AC1). Window positivity excludes isolated off-line zeros, not clusters.
3. **Faithful vs easy** (S1, S2, P5). A flow is either exact about the zeros' displacement or eventually easy, never both.
4. **The three-way reason from dive 1** (twist-invariant / archimedean-only / the t = 0 value), now quantified by KT74 and X2.

## 5. Index and governance changes
- KT74 (Kronecker–Hurwitz) and KT75 (unitary axis = Euler edge) are numbered. KT17(c) is annotated with X3's evidence.
- KT_INDEX is at v.11.1, and CORE at v.15. The CORE pointer is one version behind; it gets bumped at the next CORE edit.

## 6. Lean
- 143 statements: 116 PROVED, all with standard axioms only, no sorry, rebuilt independently. About 23 of the 116 are
  content-free by design.
- 3 FALSE: P1 T6 and T9, and X1 high_band_operator. The last is a Lean ∫-precedence bug, confirmed as the only instance.
- 3 ILL-TYPED, 11 NEEDS-MACHINERY, 3 CITED-INPUT, 7 OPEN.
- bb: the build is FAITHFUL (REVIEW_LEAN_DQ1 e4e14877).
- Comparator was not used, because there is no local v4.35 Comparator. The check was kernel elaboration, #print axioms and a
  per-theorem faithfulness audit.

## 7. Soundness bugs caught by review (all fixed; now WAVE4.md §2)
- the λ_max float() rounding to nearest, which voided the first L = 1.15 run;
- the x1_geom missing boundary term;
- P5's lgre_box midpoint-only Γ enclosure;
- the R-x coverage gap at τ*;
- X2's hard-coded padding constant;
- Telperion `prove` emitting a vacuous `0 ≤ c` (P3);
- the Lean ∫ precedence bug;
- python-flint misuse (the mid() of a wide ball), not a flint bug.

## 8. Telperion backlog (from this work)
- `prove`: refuse or flag variable-free and unused-variable goals, and record the input and reparametrisation in the header.
- `psd`: read the matrix from a file, since ARG_MAX blocks it above ~N = 200.
- `arb_winding`: give it a CLI verb taking a custom function; agents had to import it as a library.
- A shared outward-rounding helper for Arb → decimal strings.
- Telperion step 6, Task 3 (registering the riemann-jensen island) still waits on contrarian assignment #18, which needs the
  user's send.

## 9. Decisions for the user
1. **C2 release:** a v2 of, or companion to, the Λ_χ paper (Zenodo 10.5281/zenodo.23840082), or keep it internal.
2. **X1's window certificates:** currently internal by the user's decision. Revisit after wave 4's zero-free rung (Y1).
3. **Assignment #18** (riemann-jensen probes) for Telperion step 6, which is drafted and waiting.

## 10. Wave 4 (running; WAVE4.md 1a847b4f)
- Y0: matrix v2.
- Y1: the zero-free X1 rung, a non-banking ζ/DH separation.
- Y2: the cluster clause.
- Y3: C2 for all conductors.
- Y4: no-go or escape for the location-free eigenvector requirement.

## 11. Wave 4 results so far (2026-11-01)
- **Y3 (bb PASS, REVIEW_Y3 799a8fa8).** Given OAI 7/8, Λ_χ ≤ 0.27912 < 9/32 for every real primitive χ. Unconditionally, Λ_χ ≤
  0.49330 for every χ. That is the first all-conductor bound below ½ with no half-plane, no GRH and no zero verification. For
  m ≥ 1e8 both rest on C2.
- **Y4 (REVIEW_Y4 bd73844d).** PASSED:
  - Theorem NG (a)–(c), the location-free no-go;
  - Lemma K (Krein index = number of off-line zeros);
  - Lemma J;
  - Theorem HI: RH ⇔ ν₋(R) = 1, which is equivalent to Weil's criterion; ν₋ ≥ 1 holds unconditionally.

  Corrections:
  - NG(d) is conditional only.
  - Corollary H holds by a CH-free route.
  - κ_DH(1.75) ≥ 2 is CERTIFIED and is now the zoo calibrator.
  - Windowed parity is OPEN.

  The proposed KT-LF is sound after four edits; its numbering is the user's decision.
- **Y0.** matrix_v2 (Q1–Q8 ranked); bb passed the delta (REVIEW_Y0_DELTA c6c4714e). The O-XI scope nit is applied.
- **Y2 (memo b3d284e5; bb PASS, REVIEW_Y2 eb9a3c06 + DELTA cc2ecf97; CLOSED).** The cluster clause is LOCATED, not escaped. Blind-zone theorem: below X = √(t/2π), no positivity test (or equality test without far-field control) tells non-local off-line lattices from on-line ones. Arb configurations pass P2's slices at η = 0.4939 and X1's all-g form at η = 0.234. P2's batch is complete (floor 0.426), so M3-iso is now firm. Next: a stability theorem for exact values (periodic case proved).
- **Y2 FLINT window (user-approved; memo §11 f4b0133c; bb CONFIRMED, REVIEW_Y2_FLINT 8324f543 + DELTA 1c4096e1; CLOSED).** All 4471 zeros with ordinate in the closed window [1e13, 1e13+1000] are on the line and simple. This is FLINT's trust class and classical in kind (local RH verification). Rosser's rule holds in all 660 blocks. It is not new and leaves MTY and NG1/NG2 unchanged.
- **Y1 §13 (memo d31309bd; bb CONFIRMED, REVIEW_Y1_L175 965a9b4c + DELTA 69260eba; CLOSED).** Full-class Weil positivity at **L = 1.75, zero-free**: Q ≥ 1.8266e−167‖g‖². The DH twin with identical parameters is refused at the head, which is certified indefinite. So the zero-free ladder now separates ζ from every certified fake crossing, DH included. The Euler product is not isolated as the cause.
- **Y1 (memo 0438fab0; bb PASS, REVIEW_Y1 5dcc2b16, 1.495 rerun reproduced).** Full-class Weil positivity, certified with NO zero input on L ∈ [0.5, 1.495] (floor 2.9648e−96 at 1.495), past EP5's crossing. Gdiv, H and EP5 are refused or certified negative at full class with the same parameters. DH is separated at 1.75 only on class V_192; the full-class DH rung (user-approved 11-01, cap 16 CPU-h) is running. Lemma B (PROVED): band-split certificates cannot work.
