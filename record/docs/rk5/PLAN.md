# RK-5: joint plan from the three blind proposal lists (round plan, v1.1, IN FORCE 2026-11-07: bb FIT ad5fdbb2 + the user's approval; after bb REVIEW_RK5_PLAN 6c44db7c R-1..R-9 + nits, and the contrarian's objections CONTRARIAN_OBJECTIONS_W_D2.md 2ef4577d; v0 kept as PLAN_v0_27cfd7b4.md, v1 as PLAN_v1_9ec4b7d5.md)

The user asked for a joint plan with the parallel sessions (2026-11-07). The plan merges three hash-committed lists:
- LEAD_PROPOSALS.md eccaaa82 (committed first);
- CONTRARIAN_PROPOSALS.md a5994561 (its request named the lead's top direction; disclosed);
- BB_PROPOSALS.md fdccfba1 (bb's breach was re-run blind; exposures disclosed in its §0).
The exchange record is rk5/LOG.md.

Before any track runs, the plan needs: bb's KT review of the WHOLE plan (§1–§5), the contrarian's objection (§2), and the user's
word.

Independence, disclosed: KT-RK5's items, the deciding-test text and W's controls come from bb's own workflow, so bb's review is in
part an author review. The contrarian's objection step is the mitigation. conjecture1_proved = False. Nothing here is progress on
RH.

## 0. What the three lists agree on, and what was dropped

**Agreement.**
- All three expect the gate to close NO.
- No attack angle scored above 3/10 with bb's critics.
- The contrarian's attack priors are low: ≤ 0.1 for a strict LP improvement; ~0.3 for its rank-4 pivot, which is not an attack on
  ζ's wall.
- bb proposed consolidation, and the contrarian's ranks 1–3 are close to it. The lead's list proposed NO consolidation; it is
  adopted here on the other two lists' case.

**Dropped, with corrected attributions (bb nits).**
- **The lead's rank 1** (unconditional zero-repulsion against the cluster case). Two objections:
  - the contrarian: unconditional repulsion near σ = 1 (Deuring–Heilbronn, Linnik, Turán) is proved from the same inputs, so it is
    circular;
  - bb's PROPOSER ruled out DH-type repulsion.
  bb's critic verdict "dead 2, weak 3" scored a different angle, log-free density / cluster non-DMV. That angle's killing line is
  that Beurling systems carry forced clusters (Révész Thm 3, wall2/F1/refs/2012.09045.txt:1036–1051). It bears on this direction
  only by analogy.
- **The lead's ranks 2–3** (real quadratic R_K; family averaging over characters). Dropped on the lead's OWN registered expectations:
  - "the same wall shape; constants only";
  - "Linnik-type log-free density at best; KT13, no exclusion".
  bb's "dead 2, dead 2" scored bb's own ζ-target family race, which bears on these only by analogy (the Siegel face,
  rk3/SYNTHESIS_RK.md:19).
- **The contrarian's rank 2** (sensitivity map). The contrarian says it "may be already known (literature check needed)" (Ford /
  MTY parameter studies). It is a diagnostic, not a theorem, so it is deferred. V3's frame-(A) inertness does NOT address a map of
  classical constants, so that is not a reason.
- **The contrarian's rank 1** (a no-go on zero-free CONSTANTS for arguments with a growth input, at classical scale). This is a
  DIFFERENT object from W's band ∃∀ barrier (bb R-5b). It is recorded as a candidate for a future round, not merged into W.
- **The contrarian's rank 4** (pivot to controlled-cluster settings). Prior ~0.3; "not RK anymore". Recorded as a future-round
  candidate.

## 1. Tracks (Fable; at most 3 concurrent, which includes the two AM agents now running, so ONE RK-5 slot at a time)

### W (FULL): a band-restricted ∃∀ barrier in the RK window frame (bb's W; the contrarian's rank 3 LP used as a SEARCH tool only)

- **The class (restored, bb R-3e).**
  - S_L(κ), and W^P_T with four P (dlVP, Fejer4, EFS4, EFS8) at heights jT, with the explicit j = 0 tail;
  - the N-cone;
  - (R2) Turán detectors with ν/n ∈ (0, 2π), X ≤ C·log T.
  - The band is L ≤ L₁ = min(8 log log T, 0.95 L_w), with L_w = ¼ log(T/2π), at T ∈ {1e100, 1e1000}. That gives L₁ = 43.51 against
    L_w = 57.11 at 1e100, and 61.93 against 575.19 at 1e1000; 1e20 is dropped, since 4 log log T > L_w.
- **The prime side (bb R-3d).**
  - For 𝒟 and the N-cone, the prime term is one-signed and is dropped.
  - For S_L(κ) members off the cone, name an explicit ψ bound valid to e^{2L₁} (10^37.8 at 1e100), read at source. Otherwise
    restrict S_L(κ) to the certified L range; Platt–Trudgian Cor 1 reaches x ≤ 2.169e25, i.e. L ≤ 29.17. Report the band per family.
- **Admissibility at the actual depth (bb R-3e).**
  - KLN 2101.12263, or an explicit Ingham-type density, read at source;
  - Bellotti 2405.12545 only for σ ≥ α₀ (Table 2);
  - the 0b′ local counts;
  - zero-free inputs per T, attributed at source. At BOTH W heights that is Littlewood (2.3): 1 − β ≥ 1.113e-3 at 1e100 and
    1.583e-4 at 1e1000 (sharper than MTY).
- **Method.**
  - (a) Prove Y2's embedding (dq1/Y2/memo.md:189–195, SKETCH) with explicit R′, Arb tails and a tapered profile.
  - (b) The LP over configurations, with every detector's constraints AT ONCE, is a SEARCH AND CALIBRATION TOOL ONLY; float solver
    status never decides anything (bb R-2). **A BARRIER is certified only by a primal witness re-evaluated in Arb against every
    detector of the class. Any LP dual or Farkas certificate is ∀Z∃d, i.e. a STOP.**
  - (c) Record RK-4's cluster case as forced clustering at the Beurling/DMV level only (bb R-6b), since Révész Thm 3 is vacuous for
    ζ below T ≈ 1e113.9.
- **What a W BARRIER adds beyond the already-PROVED NG1 (bb C-10):** an explicit R′ and tail; admissibility at the actual depth; the
  boundary and taper detectors.
- **Scope (restored, bb R-4).**
  - Grid points are calibration unless the barrier is proved for every T in a stated range.
  - No claim on RK-4's full-𝒟 ∀P or V4 items beyond the band.
  - Even a BARRIER is method scope only.
  - Even a full BARRIER covers only L ≤ L₁, about 15–60% of RK-4's firing range L_hi (EFS₈ at 1e100) (bb C-4).
- **Registered expectation:** bb's unaudited prior, BARRIER ~0.5, OPEN ~0.35, NO-BARRIER ("route closed for family F") ~0.1.
- **The contrarian's mapping (corrected, bb R-5a).** Its "strict LP improvement, ≤ 0.1" is a ∀Z∃d exclusion, i.e. the STOP class.
  It is not NO-BARRIER.
- **Controls.**
  - **In-space (bb R-6a; KT 5e), at 1e100 and 1e1000:**
    - must-detect: the bare target alone fires (CERTIFIED);
    - must-detect: a planted non-cancelling configuration still fires;
    - must-pass: an NG1 core patch is scored non-firing on interior centres.
  - **DMV.** At 1e100, on a NAMED Beurling system. At 1e1000 it is live for ζ: the 0e grid 1.58e-4 to 6.33e-4 lies in
    (1.583e-4, 1e-3).
  - **Code regressions only** (outside W's space): V-lat's first visible L = 7.054, ratio 1.004 (dq1/W1/memo.md:108–114); DH by
    name with Y2's DH clusters; M-C +2374.606 → −30937.140 (rk4/M/out/mc.out).
  - **Quadrature:** rk4/RULES.md 2fd49512 rule; Poisson sum against finite sum, k_η, tail bound; ≥ 3 points including small L; and
    test_m0_lib_quadrature.py must give FAILS 0.
- **Precision (bb C-6).** m0_lib sets ctx.prec = 160 on import (m0_lib.py:15). Set prec ≥ 320 AFTER the imports, and assert it.
- **Budget.** ≤ 2 CPU-h, ≤ 4 workers. Re-price it in the PREREG: V1 estimated an Arb cover at ~10^7 boxes and left Q2 at these heights
  NOT RUN (bb C-5). Keep the 2× stop.
- **Phase 2 (only after W's memo passes bb, and on the user's word):** a Lean statement of W's barrier (bb R-5). Gate: R-9 (§3, 0f).
  Its own budget is set at that point.

### D2 (partner, ONE memo, read-only): the ζ alignment read (RK-3 H0 OPEN 4)

- **The question.** Do unconditional theorems force p^{it} to be misaligned somewhere on p ≤ y, for y_real(T) < y ≤ (log T)²? Or do
  they give lower bounds on alignment heights?
- **The χ_D face (bb C-7).** DROPPED from RK-5: there is no test or threshold for it here. It is recorded as OPEN in RK-2's record.
- **The STOP boundary (bb R-8).** A misalignment claim at y ≤ y_real(T) = max{y : π(y)·log 20 ≤ log T} is a presumptive error;
  y_real = 388 at 1e100 (rk3/H/MEMO.md:228–235), NOT the asymptotic log T·log log T. A D2 PASS anywhere means STOP and bb checks.
- **Registered expectation:** FAIL ~0.9, PASS ≤ 0.03, OPEN ~0.07.
- **Controls.**
  - Positive: the RH-conditional Cor O′_T must score PASS-CONDITIONAL. The F analogue, a theorem via Weil (rk3/GATE_RK3.md:58–62),
    must score PASS.
  - Negative: H-R (rk3/H/MEMO.md:228–240). DH by name (no Euler product; Λ_DH(3) = −0.31209).
  - DMV: generic Beurling primes are Kronecker-alignable on any finite set, so a valid input must use integer primes.
- **Sources.** The six already read (rk3/H/MEMO.md §4), plus wall3/R/refs/0708.3990, 1507.05840, 1704.06158 and
  rk4/M/refs/math_0501232.
  - Not on disk: LLS 1309.3595, Graham–Ringrose, Montgomery's GRH Ω, AMM. They are fetched only on the lead's word.
  - A source that is not read scores OPEN, not FAIL.
- **Budget:** ≤ 0.5 CPU-h, disk ≈ 0.

### U′ (optional): Lemma U′, ∀d∃Z companion cancellation over the firing range

- **When it runs:** only if a slot frees AND the user wants RK tidied, and after W's PREREG (it shares m0_lib).
- **The firing range:** [L_lo, L_hi], with L_hi = log(a₁/a₀)/(2ε) (rk4/V3/MEMO.md:92), via c_{η′}(u) = 2∫C_φ cosh(η′y) cos(uy) dy.
  Companions carry multiplicity, and η′ ranges over 0b.
- **It is a per-detector lemma, never a barrier** (0c).
- **Budget:** ≤ 1 CPU-h.

## 1a. The contrarian's objections (CONTRARIAN_OBJECTIONS_W_D2.md 2ef4577d) and how the plan answers them

**W. Turán makes the ∃∀ barrier false by a classical theorem.** Turán's second main theorem (and its Sós–Turán / Makai
refinements) is a ∀Z∃d statement. Once the power-sum range X ≥ the number n of in-band companions, no Z cancels every Turán detector.
That is a STOP carrying no new information, unless the class is trimmed.
- This is consistent with the record. RK-4 V4 (a1), bb's PROVED line, says Turán's guaranteed signal is not exponentially small for
  k = 1–2 companions. V2-A (rk4/N/V2 rev 1b) says companion-robust Turán detection needs L ≥ 0.15–0.28 log T.
- Against the band L ≤ L₁, that threshold is 34.5–64.5 vs L₁ = 43.51 at 1e100 (an OVERLAP), and 345–645 vs L₁ = 61.93 at 1e1000
  (Turán is absent from the band).
- **Plan change (adopted from the contrarian): W runs in TWO ARMS.**
  - **Arm 1:** 𝒟 ∪ cone ∪ S_L(κ), with no Turán detectors. This is the arm that can yield a BARRIER.
  - **Arm 2:** (R2) added, with X swept against the admissible n(L). W's PREREG registers the predicted crossover
    X ≈ n_adm(L) at which Turán forces the STOP. A STOP at or beyond the predicted crossover is scored "classical Turán STOP (known)",
    not a candidate. Only a STOP BEFORE the crossover goes to bb as a presumptive error.
- **Secondary: certifiability of the continuum.** Lipschitz constants grow like X·log T, so a cell count at 1e1000 may make a
  continuum-uniform primal witness infeasible. W's PREREG must give the cell-count estimate per arm and per T BEFORE any run. If the
  estimate exceeds 2× budget, that T is dropped and recorded OPEN (infeasible to certify). A primal witness certified only on samples
  is never read as ∃∀ (R-3a).

**D2. The prime range carries little weight.** COMPUTED by the contrarian, for 388 < p ≤ (log T)²:
- Σ 1/p = 0.595 (1e100) / 0.948 (1e1000);
- Σ p^{−1/2} = 45.7 / 343.9.
- **The lead's caution.** The 1/p weight is the σ ≈ 1 regime. The RK window forms are Weil forms on the critical line, with prime
  weights Λ(n) n^{−1/2} C(log n) (rk3/H/MEMO.md), so the relevant scale may be the Σ p^{−1/2} one. bb adjudicates which weight
  applies to the ceiling question that D2 addresses.
- **Plan change (adopted): D2's FIRST step, before any literature read, is an arithmetic pre-check.**
  - Compute, at the stated depth L and with the CORRECT weights, the ceiling deficit that a misalignment theorem would have to close:
    ρ(L) − log(T/2π) − E⁺ at L_ceil, per rk3/H Theorem O_T.
  - Compute the maximum a full misalignment on (y_real, (log T)²] could contribute.
  - If max contribution < deficit, D2 is CLOSED BY ARITHMETIC (FAIL, recorded with the numbers) and the read is skipped.
  - Even a PASS is pre-registered with its maximum contribution stated, so it is not over-read.
- y_real(1e1000) must be computed in the PREREG (rk3/H/MEMO.md:228–235 rule), not taken as 388.

## 2. Order

1. The lead adopts v1. bb then reviews KT-RK5 over the WHOLE plan, §1–§5.
2. DONE: the contrarian's objections are on file (2ef4577d) and answered in §1a.
3. The user's word.
4. D2 writes its PREREG, with the md5 sent to the lead. bb pre-checks that a success could actually pass (G-6,
   orth1/GATE_ORTH1.md:38–41). Then D2 runs, read-only, in the one free slot.
5. W's PREREG follows when an AM agent finishes, with the same G-6 pre-check.
6. U′ comes after W's PREREG, if it runs at all.
7. The gate. RK-5 is HELD with RK-2..4 unless the user closes them. Phase 2 needs W's memo bb-PASSed and the user's word.

## 3. Deciding tests and kill test KT-RK5 (DRAFT; in force on bb's FIT and the user's approval)

**DT-W (bb R-1, verbatim).** The quantifier is ∃∀ (0b, 0c). For each T in the stated range and each ε on the 0e grid, take a target
that ALONE fires some d in the class (CERTIFIED). Then:
- **BARRIER** = an explicit configuration Z_ε with integer multiplicities, quartet symmetry, exact rational data and an explicit far
  field, meeting every 0b clause at the actual depth (Arb), with F(d; Z_ε) ≤ 0 for EVERY d in the named class, proved over the whole
  parameter continuum.
- **OPEN** = anything else, including an LP primal not realised as such a Z_ε, and "route closed for family F".
- **STOP** = any certified ∀Z∃d, including any LP/Farkas dual: a presumptive error. Claim nothing; bb checks 6c and 5d first.

**The ∀d deciders, fixed in W's PREREG BEFORE any run (bb R-3a–c).**
- **(a) The continuum.** Use a proof over the whole parameter continuum: NG1's identity for the core, and an Arb covering with stated
  Lipschitz bounds elsewhere. A finite grid decides only "does not cap".
- **(b) The target.** It must fire ALONE (CERTIFIED) at every 0e depth.
- **(c) Fixed in advance:**
  - the profile family: a named, parametrised η(v) with a constant core, a C^m taper of stated length, and the parameter box;
  - ALL detector centres v ∈ ℝ, including the core edge and the taper, which are proved separately from Y2's interior estimate;
  - R′(T, ε) and the admissibility table, computed first.
  NO-BARRIER is scored only as "route closed for family F".

**DT-D2 (bb R-8).**
- **PASS** = a CITED-READ unconditional theorem that forces, for every T in a stated region-B range, |θ_p| ≥ δ₀ for some
  p ≤ (log T)², with explicit constants. Or an alignment-height lower bound that puts y_ceil out of reach. PASS anywhere means STOP,
  and bb checks.
- **FAIL** = nothing beyond the trivial VK bound at N = (log t)² (rk3/H/MEMO.md:243–245).
- **Calibration** = results in (y_real, y_ceil).
- **OPEN** = a needed source is not read.

**DT-U′.**
- **PASS** = f_* ≥ 1/K_adm(3e12), PROVED.
- **FAIL** = a certified firing profile with f_* < 1/K_adm. It is then scored against MTY: classical-scale if it fires only at
  L ≍ log T; otherwise STOP.
- **Controls:**
  - a two-point profile (1/8) and a non-rotating Fejér·sech design, both planted;
  - a weakened admissibility must report "resists";
  - DH by name;
  - M-C and V3 72/72;
  - quadrature for f (sign −cos), and the B-spline φ̂ at complex arguments.

**KT-RK5.** This is bb's draft (BB_PROPOSALS.md §2 §4) adopted verbatim. That means KT-RK4 in full, by reference:
- KT-RK3 items 0–7 (rk3/PLAN.md c3709403);
- 0a/4a/4b/5a/5b/6a (rk4/PLAN.md ac2dc7ae);
- 0b/0b′/5c/6b/6c and the presumptive-error STOP (rk4/PLAN_II.md 72579e68);
- PLUS 0c, 0d, 0e, 1c, 3d, 5d, 5e, 5f, 6d and 7a.

The lead adds one item:
- **0f (bb R-9; required before ANY phase 2), so that "formalised" cannot be reached vacuously:**
  - (a) **Freeze first.** The Lean statement is frozen and read back by bb BEFORE any proof or solution compile.
  - (b) **Mirror the code.** Definitions mirror the quadrature-tested code (m0_lib da786b9f), not memo prose. rk4/M/MEMO.md:104 still
    prints the wrong sinh form.
  - (c) **Non-vacuity in Lean.** Prove in Lean that the class detects the bare target (F > 0). This guards against junk values (∫ of
    a non-integrable function = 0, x/0 = 0) and against ∫ binder precedence.
  - (d) **The checks.**
    - Axioms are read from the EXPORTED closure against an exact allow-list.
    - The empty-export guard requires size AND that the export declares the theorem.
    - The planted digit is a unique literal changed to an ABSENT value, with a type-checker rejection.
    - The toolchain is pinned at ≥ v4.33.1.
    - leanlock with ARDA_LEAN_SLOTS=1, an own .lake or APFS clone, never lake on a shared packagesDir, never lake update.
  - (e) **Honest scope.** The analytic functionals cannot today be kernel-checked end to end. State the named-hypothesis seams, as
    RK-1 did.

Gate default: NO. Early stops: (a) a proved barrier or cap; (b) a fitted per-T parameter.

## 4. Common requirements (bb R-7)

rk4/RULES.md (2fd49512) applies to rk5 tracks, mutatis mutandis:
- write only in your own directory under rk5/;
- PREREG first, with its md5 sent to the lead and its mtime checked;
- every claim labelled;
- Arb (python-flint) for deciding inequalities;
- BLAS threads = 1 and ≤ 4 workers;
- no subagents;
- pre-edit copies of every file that has run;
- the quadrature rule and shared-library re-runs;
- a (Derived sign lost) statement.

## 5. Resources and stop rule

- **Agents:** Fable; one RK-5 agent at a time while the AM agents run.
- **Compute:** ≤ 3.5 CPU-h for phase 1; stop and report at 2× budget.
- **Disk:** < 100 MB in phase 1. The floor is 40 GB; ~65.5 GiB (~70 GB decimal) is free since the user-approved sweep. No Lean in
  phase 1.
- **Stop rule:** no automatic next round. Nothing public, and no CORE/KT text, without the user's word.
