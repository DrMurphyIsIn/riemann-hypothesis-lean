# REVIEW_RK5_PLAN: bb's KT review of rk5/PLAN.md v0 (27cfd7b4, the lead's joint plan)

2026-11-07. **AI review by bb, NOT an operator read-back.** It covers planning only; no track has run.

**Method.**
- bb read the plan itself.
- bb's read-only workflow [workflow run] then ran 4 lenses: LP/barrier soundness, fidelity of the merge, phase-2 Lean, and
  gate/governance. Each lens had an adversarial verifier, followed by a completeness critic.
- bb re-checked the critic's three unverified required items (C-1 to C-3) at source and by arithmetic.
- Full findings: scratch directory kt_review_result.json, available on request.

**Independence (disclosed).** KT-RK5's items, the deciding-test text and the W controls come from bb's own workflow (BB_PROPOSALS
§2), so this review is in part an author review. Mitigations: a fresh adversarial panel, and the contrarian's objection step (R-7).

## Verdict: v0 is NOT FIT. It is FIT after R-1 to R-8; R-9 is needed before any phase 2

**Checked ✓**
- **Integrity.** The hashes match the three lists and LOG.md. The KT-RK5 item list (0c, 0d, 0e, 1c, 3d, 5d, 5e, 5f, 6d, 7a) and the
  early stops match bb's draft. The by-reference anchors are at their pinned md5s (rk3/PLAN c3709403, rk4/PLAN ac2dc7ae,
  PLAN_II 72579e68, RULES 2fd49512).
- **The band arithmetic.** L₁ = 8 log log T = 43.51 against L_w = 57.11 at 1e100, and 61.93 against 575.19 at 1e1000. Both are below
  the NG1 wall, and dropping 1e20 is right.
- **The gates.** The user's-word gates hold: no track before bb and the user; no Lean in phase 1; phase 2 only after W's memo passes
  bb, on the user's word; RK-5 HELD with RK-2..4.
- **The slot arithmetic.** D2 first fits.
- **The NG1 route.** It is the right tool for the ∀d half, since NG1 is a whole-class identity. The core margin at 1e100
  (≈ 1.6e19 against a tail ≲ 8e16) does not defeat the BARRIER prior. The open part is the boundary and the taper (C-2).

### Required

**R-1. Put the deciding tests in force.**
- PLAN uses BARRIER, OPEN, NO-BARRIER, PASS and FAIL, but defines none of them. It imports only W's controls and the KT.
- DT-W, DT-D2 and DT-U′ stay in BB_PROPOSALS, which says it is "not in force", so no outcome can be scored.
- Write all three into PLAN. DT-D2 and DT-U′ are given in full under R-8. For DT-W:

> **DT-W.** Quantifier ∃∀ (0b, 0c). For each T in the stated range and each ε on the 0e grid, with a target that ALONE fires some d
> in the class (CERTIFIED):
> - **BARRIER** = an explicit configuration Z_ε with integer multiplicities, quartet symmetry, exact rational data and an explicit
>   far field, meeting every 0b clause at the actual depth (Arb), with F(d; Z_ε) ≤ 0 for EVERY d in the named class, proved over the
>   whole parameter continuum.
> - **OPEN** = anything else, including an LP primal not realised as such a Z_ε, and "route closed for family F" (R-3c).
> - **STOP** = any certified ∀Z∃d, including any LP/Farkas dual: a presumptive error. Claim nothing; bb checks 6c and 5d first.

**R-2. "Certify the dual" certifies the wrong side** (:41, :47). This follows from LP duality (Farkas).
- A dual certificate proves infeasibility, or bounds an optimum. That is ∀Z∃d, the record's STOP/CANDIDATE form (PLAN_II :80–81,
  :97–98, :123–125).
- A BARRIER (∃Z∀d) is certified only by a primal witness.
- Fix:
  - The LP is a search and calibration tool only, and float solver status never decides anything.
  - At :41, replace "Certify the dual" with: "a BARRIER is certified only by a primal witness re-evaluated in Arb against every
    detector of the class; any LP dual is a STOP".
  - At :47, replace "a certified-dual check" with "a certified primal-witness check".

**R-3. The ∀d half: fix the objects that decide it.**
- **(a) The continuum.** The class is a continuum. A finite grid decides only "does not cap" (REVIEW_GATE_RK4 :14; V4 :56). A BARRIER
  needs a proof over the whole parameter continuum: NG1's identity for the core, and an Arb covering with stated Lipschitz bounds
  elsewhere.
- **(b) The target.** It must fire ALONE (CERTIFIED) at each 0e depth. A barrier at a non-firing target is vacuous; M-C rev 1–3 was
  retracted for exactly that (rk4/M/MEMO.md:246–247).
- **(c) The PREREG fixes, before any run** (C-2):
  - the profile family: a named, parametrised η(v), with a constant core, a C^m taper of stated length, and the parameter box;
  - ALL detector centres v ∈ ℝ, including the core edge and the taper, not V4's span ± 3;
  - R′(T, ε) and the admissibility table, computed first: Bellotti's C·T^{B(1−σ)} for σ ≥ α₀, KLN/Ingham below that, and the 0b′
    local counts.

  Y2's estimate (:191) covers interior centres only, so boundary and taper detectors are proved separately. NO-BARRIER is scored
  only as "route closed for family F". Without this, the profile can be chosen after admissibility has been seen.
- **(d) The prime side** (C-3; bb verified: e^{2L₁} = 10^37.8 at 1e100, and Platt–Trudgian Cor 1 holds only to x ≤ 2.169e25, i.e.
  L ≤ 29.17).
  - For 𝒟 and the N-cone, the prime term is one-signed and is dropped.
  - If S_L(κ) members off the cone are in the class, name an explicit ψ bound valid to e^{2L₁}, read at source. Otherwise restrict
    S_L(κ) to the certified L range and report the band per family.
- **(e) Restore what the merge dropped from bb's W:**
  - the class: S_L(κ) and W^P_T with four P, heights jT and the explicit j = 0 tail;
  - the admissibility-at-depth inputs: KLN 2101.12263; Bellotti only for σ ≥ α₀; zero-free inputs per T at source. At BOTH W
    heights that is Littlewood (2.3), sharper than MTY: 1−β ≥ 1.113e-3 at 1e100 and 1.583e-4 at 1e1000.

**R-4. The scope words.**
- Restore:
  - "Grid points are calibration unless the barrier is proved for every T in a stated range" (KT-RK3 item 2 governs exclusions,
    not barriers);
  - "No claim on RK-4's full-𝒟 ∀P or V4 items beyond the band";
  - "Even a BARRIER is method scope".
- Delete "restricted to a band where it is decidable" (:38).
- State what a W BARRIER adds to the already PROVED NG1 (C-10): explicit R′ and tail, admissibility at actual depth, and the
  boundary/taper.
- Add C-4: even a full BARRIER covers only L ≤ L₁, about 15–60% of RK-4's firing range L_hi (EFS₈ at 1e100).

**R-5. Mapping and labels.**
- **(a)** The contrarian's "strict LP improvement, ≤ 0.1" is a ∀Z∃d exclusion, which is the STOP class. It is not NO-BARRIER.
- **(b)** The contrarian's rank 1 is a no-go on zero-free CONSTANTS for arguments with a growth input, at classical scale. W's
  band ∃∀ barrier is a different object.
- Relabel :44–48: phase 2 is "a Lean statement of W's barrier". "Pooled" means bb's unaudited prior.

**R-6. Controls inside the search space, and the DMV control's live range.**
- **(a) In-space controls.** No listed control sits in W's (T, L ≤ L₁) space. V-lat is at 1e13, M-C at 3e12 and the DH clusters at
  t ≈ 4e3–2e4. Those count as code regressions only. Add in-space controls at 1e100 and 1e1000, as 5e requires:
  - must-detect: the bare target, and a planted non-cancelling configuration;
  - must-pass: an NG1 core patch scored non-firing on interior centres.
- **(b) Révész Thm 3 is vacuous for ζ below T ≈ 1e113.9** (C-1, bb recomputed).
  - Its hypotheses are β₀ > 0.999 and 1−β₀ < 1/(40 log log γ₀).
  - The known region forces 1−β ≥ 6.26e-3 (3e12), 3.92e-3 (1e20) and 1.113e-3 (1e100), all above 1e-3. The threshold is
    log T = 262.3.
  - So (c), "RK-4's cluster case = forced clustering", is recorded at the Beurling/DMV level only.
  - At 1e100 the DMV check must run on a named Beurling system. At 1e1000 it is live for ζ: the 0e grid (1.58e-4 to 6.33e-4) lies
    in (1.583e-4, 1e-3).

**R-7. Common requirements and order.**
- **Common requirements.** Add the section v0 lacks. rk4/RULES.md (2fd49512) binds only rk4 tracks, so state that it applies to rk5
  mutatis mutandis:
  - write only in your own directory;
  - PREREG first, with the md5 to the lead and the mtime checked;
  - labels;
  - Arb for deciding inequalities;
  - BLAS = 1 and ≤ 4 workers;
  - no subagents;
  - pre-edit copies;
  - the quadrature rule and shared-library re-runs.
- **Order.** Restore "PREREG md5s to the lead; bb pre-checks that a success could pass (G-6)". Add the lead's own step: "the
  contrarian supplies its strongest objection to W and D2 before any PREREG". Its only objection on file targets the dropped
  repulsion direction.
- **bb's review scope** (:74, :8) must cover §1, not only §3. Most of the defects are in §1.

**R-8. The STOP clauses, and the D2/U′ tests.**
- **D2.** A D2 PASS anywhere is "STOP, bb" (as bb's §6). The presumptive-error boundary is y ≤ y_real(T) = max{y : π(y)·log 20 ≤ log T},
  which is 388 at 1e100 (rk3/H/MEMO.md:228–235). It is not the asymptotic log T·log log T (1252 at 1e100).
- **DT-D2**, restored in full:
  - CITED-READ, for all T in a stated region-B range, constants explicit;
  - FAIL = nothing beyond the trivial VK at N = (log t)²;
  - results in (y_real, y_ceil) are calibration;
  - the H-R negative control;
  - the source list and fetch rule: four sources are not on disk, and they are fetched only on the lead's word. "Not read" scores
    OPEN, not FAIL.
- **χ_D face.** Give it a test and threshold, or drop it (C-7).
- **U′.** Restore DT-U′, with its STOP and controls, the ≤ 1 CPU-h budget, "only if the user wants RK tidied" and "after W's PREREG
  (shared m0_lib)".

### Required before phase 2 (R-9: 0f, so that "formalised" cannot be reached vacuously)
- **(a) Freeze first.** The Lean statement is frozen and read back by bb BEFORE any proof or solution compile (Comparator
  assumption 2; PREREG timing).
- **(b) Mirror the code.** Definitions mirror the quadrature-tested code (m0_lib da786b9f), not memo prose. rk4/M/MEMO.md:104,
  the gate-cited version, still prints the wrong sinh form.
- **(c) Non-vacuity in Lean.** Prove in Lean that the class detects the bare target (F > 0). Junk values (∫ of a non-integrable
  function = 0, x/0 = 0) and ∫ binder precedence can otherwise make ∃Z∀d¬fires trivial.
- **(d) The checks:**
  - axioms are read from the EXPORTED closure against an exact allow-list;
  - the empty-export guard is size AND the export declares the theorem;
  - the planted digit is a unique literal changed to an ABSENT value, with a type-checker rejection;
  - the Lean toolchain is pinned (≥ v4.33.1 kernel fixes);
  - Lean hygiene as standing: leanlock with ARDA_LEAN_SLOTS=1, an own .lake or APFS clone, never lake on a shared packagesDir,
    never lake update.
- **(e) Honest scope.** The analytic functionals cannot today be kernel-checked end to end. State the named-hypothesis seams, as
  RK-1 did, and put phase 2 in the Order with its own budget and gate (C-8).

### Nits
- **Attributions.**
  - bb's critics never reviewed real-quadratic R_K or large-sieve family averaging. Their "dead 2, dead 2" scored bb's own ζ-target
    family race. Drop the lead's ranks 2–3 on the lead's own registered expectations, and on bb's verdict by analogy only.
  - "dead 2, weak 3" scored a log-free-density angle. It was bb's PROPOSER that ruled out DH-type repulsion.
  - The lead's list proposed no consolidation, and the contrarian's rank 4 prior is ~0.3.
  - The contrarian wrote "may be already known (literature check needed)", not "probably known". V3's frame-(A) inertness does not
    address a map of classical constants.
- **Anchors.** rk3/SYNTHESIS_RK.md:19 is the Siegel face (:21 is A1's reach). Révész Thm 3 is :1036–1051. Y2's SKETCH is :189–195.
- **Budget (C-5).** V1 estimated an Arb cover at about 10^7 boxes, and left Q2 at these very heights NOT RUN. Re-price W in its
  PREREG, keeping the 2× stop.
- **Precision (C-6).** m0_lib sets ctx.prec = 160 on import (m0_lib.py:15). Set prec ≥ 320 AFTER the imports, and assert it.
- **Disk.** Units are mixed. ~70 GB decimal = 65.5 GiB now; the floor is 40 GB.
- **The RK-4 gate erratum.** The V4-row fix is correct in substance: ce54c7b4 = head -n 82 of REVIEW_GATE_RK4, and :5 there reads
  "V4(a2): PASS". But:
  - GATE_RK4.md:131 still says "except V4 (a2), which bb is checking";
  - the header does not record the erratum;
  - BB_PROPOSALS had made hygiene conditional on the user closing RK. Whether an erratum on a held-open gate needs the user's word
    is the user's call.

AI review by bb, NOT an operator read-back. Nothing is in force without the user's word. My PASS verdicts are technical, not
authorisations.

## Delta (2026-11-07): the whole-plan review of PLAN v1 9ec4b7d5 (§0–§5; v0 kept as PLAN_v0_27cfd7b4.md). FIT

bb read v1 in full and checked each required item against its text.

- **R-1 ✓.** DT-W is verbatim (§3 :142–148). DT-D2 is at :160–166 and DT-U′ at :168–177, each with PASS/FAIL/OPEN and its STOP.
- **R-2 ✓.** The LP is search and calibration only. A BARRIER needs an Arb primal witness, and any dual or Farkas certificate is a
  STOP (:69–71, :148).
- **R-3 ✓.**
  - (a)–(c): the continuum, the fires-alone target, and the PREREG-fixed profile family, ALL centres and R′/admissibility table
    (:150–158).
  - (d): the prime side, with ψ to e^{2L₁} or a restriction (:57–60).
  - (e): the class and the admissibility inputs, with Littlewood at both heights (:51–66).
- **R-4 ✓.** The scope words, C-4 and C-10 (:74–80). "Decidable" is gone.
- **R-5 ✓.** The mapping (:82–83). The contrarian's rank 1 is kept as a separate future object (:42–43). Labels are fixed.
- **R-6 ✓.** In-space must-detect and must-pass controls at both heights. DMV runs on a named Beurling system at 1e100 and is live
  for ζ at 1e1000. (c) is at Beurling level only (:72–73, :84–94).
- **R-7 ✓.** §4 Common requirements. Order steps 1–7: bb's whole-plan review, the contrarian's objection before PREREG, the user's
  word, then each PREREG with the G-6 pre-check.
- **R-8 ✓.** The STOP boundary is y ≤ y_real(T), 388 at 1e100. D2 PASS anywhere is a STOP. χ_D is dropped. Sources and the fetch rule
  are given, and "not read" scores OPEN. U′ is restored with its conditions.
- **R-9 ✓.** 0f(a)–(e) (:186–199).
- **Nits ✓.** Attributions (§0), anchors (:19, :1036–1051, :189–195), the C-5 re-price, C-6 prec, disk units.
- **The RK-4 gate erratum (2258fc6f).** :131 is fixed, and the header carries an ERRATA line naming both pre-edit copies ✓. Whether
  to keep it is the user's call, as the lead says.

### Nits (no re-review needed; fix in the PREREGs)
- **N-1 (DT-D2 wording, my own inherited text).**
  - PASS says "for some p ≤ (log T)²", and "Calibration = results in (y_real, y_ceil)".
  - Read literally, a misalignment theorem at y ∈ (y_real, y_ceil) would be both PASS and calibration. It is in fact stronger than
    needed, and it is a PASS.
  - Say instead:
    - **PASS** = forced misalignment on p ≤ y for some y with y_real(T) < y ≤ y_ceil(T) (y_ceil = 52,839 at 1e100, against
      (log T)² = 53,019);
    - **calibration** = alignment-REALISATION results (Dirichlet/Kronecker constructions) that push y_real up inside
      (y_real, y_ceil);
    - **presumptive error** = misalignment at y ≤ y_real.
- **N-2.** W's PREREG names the constant C in (R2)'s X ≤ C·log T (V2-B's scope is X ≲ 1.5–2.8 log T) and the named Beurling system
  for the 1e100 DMV control.

**Verdict.** PLAN v1 is FIT as a plan (technical). It goes into force only after the contrarian's objection (Order step 2) and the
user's word. My PASS is not an authorisation.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-07): the contrarian's objections to W and D2 (Order step 2), and what PLAN v1 must take from them

**The relay.**
- File: rk5/CONTRARIAN_OBJECTIONS_W_D2.md, 4,453 B.
- Hashes: md5 2ef4577d2033ee7117fe6162f8dcf889 and sha256 12f940148858cacd…0ae04. Both match the commit (20:31Z), so the copy is
  byte-exact.
- The contrarian wrote it before seeing the other lists, and asks for the hash to be recorded before the text is read.

**W: "the Turán sub-class makes the ∃∀ barrier false by a known theorem". This holds at the record level, so it is REQUIRED (R-10).**
- The record agrees. V2-B (rk4/N/V2/MEMO.md:26–27, B-2) says Andersson's progression "CAPS the guaranteed zero-side signal at
  ≈ e^{−Cn}|z₀|^ν. It does not stop a detector from firing at Turán's threshold."
- Turán's second main theorem is a classical ∀Z∃d for power sums (FROM MEMORY, in the contrarian's and bb's reading). So with (R2)
  in the class, a BARRIER is impossible whenever (R2)'s "fires" means Turán's threshold.
- DT-W would then score that classical ∀Z∃d as a STOP ("presumptive error"). That is wrong: it is classical, not an error.
- Fix in W's PREREG (or PLAN v2):
  - **(i)** State (R2)'s firing criterion in the same F(d; Z) currency as 𝒟: the window-law certification threshold, not Turán's
    lower bound.
  - **(ii)** Run two arms. Arm 1: 𝒟 ∪ N-cone, with no (R2). Arm 2: with (R2) and X swept against n_adm(L). Register the predicted
    crossover X ≈ n_adm(L) before the run.
  - **(iii)** Amend DT-W's STOP: a ∀Z∃d that is a classical theorem (Turán power sums, at its own threshold) is recorded as KNOWN,
    not as a STOP and not as NO-BARRIER.
- The secondary point (Lipschitz constants ~ X·log T at 1e1000) is already covered by R-3a and C-5: a witness certified only on
  samples is not ∃∀.

**D2: "the range carries Σ1/p ≈ 0.60 / 0.95, so even a PASS buys O(1)". The arithmetic's premise does not match the frame, so this is a NIT. The recommended pre-check is ADOPTED.**
- Frame (A)'s prime side is −Σ Λ(n)n^{−1/2}·2C_φ(log n)cos(T log n) (rk4/M/MEMO.md:94, CITED-RECORD). The weights are n^{−1/2}, not
  1/p.
- Over (388, (log T)²], Σp^{−1/2} is 45.7 at 1e100 and 343.9 at 1e1000 (the contrarian's own figures), times C_φ.
- The contrarian's "near σ = 1" weighting is the frame-(B) picture. D2 bears on the frame-(A) ceiling.
- **Adopt in D2's PREREG:** before the read, compute, with the frame's actual weights, the detector deficit that a misalignment
  result would have to close at L_ceil. If no misalignment pattern can close it, D2 is moot by arithmetic, and is scored FAIL
  (moot), not read.

**Verdict on PLAN v1, amended.** v1 is FIT once R-10 (i)–(iii) are in W's PREREG or a v2, and D2's PREREG carries the deficit
pre-check. Nothing else changes.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-07): PLAN v1.1 34081921 (v1 kept as PLAN_v1_9ec4b7d5.md). FIT

**The diff from v1** is only the header, the new §1a, and Order step 2, which is now DONE. bb read all of it.

- **W ✓.**
  - Two arms. Arm 1 (𝒟 ∪ cone ∪ S_L(κ), no Turán) is the barrier arm. Arm 2 sweeps X against n_adm(L), with a registered crossover.
  - Scoring: a STOP at or beyond the crossover is "classical Turán STOP (known)". Only a STOP BEFORE it goes to bb as a presumptive
    error. That is bb's R-10 (ii)–(iii).
  - (R2) is put in the window-law currency through V2-A: companion-robust Turán detection needs L ≥ 0.15–0.28 log T. That is the
    overlap at 1e100 (34.5–64.5 against L₁ = 43.51), and no overlap at 1e1000. This meets R-10 (i) in substance.
  - A cell-count feasibility estimate is due per arm and per T before any run; a T over 2× budget is OPEN (infeasible) ✓.
- **D2 ✓.** An arithmetic pre-check comes first, and "CLOSED BY ARITHMETIC (FAIL, with numbers)" is a registered outcome. A PASS
  carries its maximum contribution. y_real(1e1000) is computed in the PREREG.

**bb's adjudication (the lead's question): which weight governs D2?**
- **The frame-(A) weights, Λ(n)n^{−1/2}·2C_φ(log n)·cos(T log n), govern** (rk4/M/MEMO.md:94; rk3/H §1). RK-3 H's ceiling L_ceil,
  Theorem O_T and Cor O′_T are statements about that critical-line Weil form. CITED-RECORD.
- The 1/p weighting is the frame-(B) / σ ≈ 1 picture, and does not apply to D2's question.
- **The pre-check must therefore:**
  - sum over ALL prime powers n = p^k (their phases are fixed by p's) with n ≤ e^{2L_ceil} = y_ceil, since C_φ is supported on
    |t| ≤ 2L;
  - take each term's full swing 2·Λ(n)n^{−1/2}·2C_φ(log n);
  - be in Arb, with exact π, as in rk3/H.
- The Σp^{−1/2} figures (45.7 / 343.9) are the right ORDER of scale, not the deciding number.

**Nits (for the PREREGs).**
- Label an Arm-1 BARRIER as a barrier for 𝒟 ∪ cone ∪ S_L(κ) WITH TURÁN EXCLUDED, i.e. a trimmed class (the contrarian's point).
- W's PREREG states (R2)'s firing criterion explicitly, as the window-law F(d; Z) > 0 at V2-A's threshold.

**Verdict.** PLAN v1.1 is FIT as a plan (technical). It is in force on the user's word. bb's PASS is not an authorisation.

AI review by bb, NOT an operator read-back.
