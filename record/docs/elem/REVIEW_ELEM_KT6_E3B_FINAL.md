# REVIEW_ELEM_KT6_E3B_FINAL: bb's KT-ELEM v1 item (6), part 3 (E3b, the unconditional assembly, the trust sweep, E6 readiness), 2026-10-22 10:11 EDT

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back. conjecture1_proved = False; this is not RH work.

**Method.** bb ran a workflow (run [workflow run]) of four independent sub-reviewers and two adversarial verifiers of the
medium findings.
- **The rules.** All of them were read-only on the internal tree, ran Lean only through leanlock with `lake env lean` (no `lake build`), and
  wrote only to [auditor's tree]/review_cn1/elem/final/.
- **What bb checked itself.** bb read every result and spot-checked the key outputs: the two assembly logs, the audit JSON, and
  the location of the scratch module.
- **Evidence.** In [auditor's tree]/review_cn1/elem/final/{e3b, trust, assembly, e6, verify_0, verify_1}/. The key files, with md5s:

  | file | md5 |
  |---|---|
  | e3b/CheckE3b.out | 3c03801d |
  | e3b/CheckE3bSource.out | 2dfa9868 |
  | assembly/BBFinal.log | 6e950a33 |
  | assembly/BBFinalNamed.log | 7ea193c9 |
  | assembly/audit_result.json | 71f30033 |
  | assembly/closure.txt (69,292 lines) | feded8be |
  | assembly/component_scan.txt | ed52adf2 |
  | trust/s4_cache_hazard.out | 9847d0d6 |
  | trust/04_grep_summary.txt | 5364402e |
  | trust/01_cn1_byte_identity.txt | 43bc0b39 |

- **The scratch module.** BBFinalNamed.lean, which declares `CN1.classNumber_eq_one_iff`, lives in [auditor's tree]/…/assembly/. No
  BBFinal* file exists under elem/lean (bb re-checked: 0), and it was compiled only by `lake env lean`.

## Verdict: E3b PASSES. The UNCONDITIONAL theorem assembles with standard axioms and a clean closure, and the trust sweep finds nothing that widens the trusted base. E6 is ready for its run of record once the small items in §4 are settled. None is blocking

## 1. E3b: `ELEM.divisibilityBound : ELEM.DivisibilityBound`. PASS

- **The md5s.** The five modules (Divisibility 01010357, Det bf3aca0e, Rows 7725e701, Count b728a17a, Main d01c75fd) equal DONE, and
  the interface is unchanged (Hypotheses 0c121288, Defs 576ea707, Frobenius ee50e377).
- **The oleans.** `example : ELEM.DivisibilityBound := ELEM.divisibilityBound` exits 0, with axioms `[propext, Classical.choice,
  Quot.sound]`.
- **From source.** The four module bodies were copied verbatim into one file and compiled against only their non-E3b
  dependencies. It exits 0 with the same three axioms, so the kernel re-checked the md5-verified source and not just an .olean.
- **A self-written closure walk** finds 31,115 constants (equal to DONE), the three axioms, no unsafe constants, and no LSeries,
  zeta, Dirichlet or Euler-product module. The only analytic keyword hit is Mathlib.NumberTheory.Chebyshev, the elementary θ bound.
- **The mathematics is companion (12)–(14):**
  - `hgt p S r s = min (r/p) (S−1−s)`, by rfl;
  - the row replacement is U·M with U unitriangular (det 1);
  - p^h divides each transformed entry, by induction with d/dX(X^p − t) = pX^{p−1}, which is the same as the companion's ∂_z;
  - p^{2Σh} divides N(D₀);
  - (13) is in a slightly weaker, equivalent form;
  - (14) closes with exactly 79/18 = 3/2 + 26/9. The exact-rational check has slack 0 at the extreme case.

  The five declared deviations change no constant. The bound holds for EVERY column choice f, and p = 2 and p = R need no special
  case. The premises R prime, R inert and R ≤ q⁵ are unused, so the statement is stronger than the companion needs.
- **A sanity test** on small ℤ[ω] cases also passes: det(M̃) = det(M), and v_p ≥ Σh. With a split p it fails, as it must.

## 2. The unconditional theorem: assembled and audited

- **`bbFinal : type_of% @CN1.classNumber_eq_one_iff.{0}`** is `@ELEM.classNumber_eq_one_iff_of_hyps` applied to all eight delivered
  theorems: lemmaTwoA, splitBound, auxPrime, nonvanishing, sizeBound, **divisibilityBound**, endpoint and sieve. It exits 0 with
  axioms `[propext, Classical.choice, Quot.sound]`; bb read the log line itself.
- **`CN1.classNumber_eq_one_iff`, declared in the challenge's exact form** in a module that does NOT import the challenge, so there
  is no duplicate name, also exits 0 with the same three axioms.
- **PR #764's closure audit, over the glue and all eight theorems, gives PASS:**
  - 69,292 constants: Mathlib 60,927, Init 7,652, ELEM 412, Batteries 190, CN1 110, Aesop 1;
  - `closure_axioms` = the three, and `axioms_consistent` = true;
  - no `sorryAx`;
  - every one of the 14 deny-listed prefixes contributes 0 constants;
  - 0 constant scan hits, and no failures.
- **The component-boundary scan** finds 38 hits, all `RelSeries` (Mathlib order theory: "Rel"+"Series" contains "lseries"). It
  reaches the closure through Krull dimension in the CN-1 converse. lfunction, zeta, dirichlet, siegel and heegner each have 0 hits.
- **Real.Gamma** enters only through Mathlib's Minkowski convex-body volume, in the converse for the nine fields. That is geometry
  of numbers, as K-c records.
- **Tree stability.** Every source, lakefile, manifest, toolchain and .olean was byte-identical before and after the runs.
  - One context note: E6's staging chain had deleted Glue.olean and Main.olean at 08:51 so that Comparator's own build would
    recompile them. The assembly runner waited for that rebuild (08:53) and built nothing.

## 3. The trust sweep: nothing widens the trusted base

**Source level** (ELEM 42 files, CN1 15, CN1Challenges 1, the lakefile, the manifest, the toolchain):
- zero hits for skipKernelTC, implemented_by, extern, unsafe, partial, csimp, macro/syntax/elab, initialize, run_cmd, #eval, opaque,
  axiom, native_decide, ofReduceBool and trustCompiler. The only `sorry` is the challenge's;
- the only attribute is `@[simp]`, and the only `set_option` is `autoImplicit false`;
- there are no bidi, zero-width or homoglyph characters;
- the 16 vendored CN1 and CN1Challenges files are byte-identical to [local path];
- the lakefile sets only autoImplicit, and the build traces show no extra leanArgs, plugins or dynlibs;
- the 9 manifest packages are clean at their pins, and none is an openai/math patch target.

**Lean level** (under the lock):
- an uncached closure walk finds the three axioms;
- all 521 project constants in the proof closure were re-checked by the kernel on top of `import Mathlib`;
- the statement is `Expr.eqv`-equal to the challenge's (the same hash; it differs only in hygienic binder names), and its
  35,145-constant closure is identical in both environments;
- no project name collides with full Mathlib.

**T1 (verified; low, for the process).** `CN1.classNumber_eq_one_iff` is declared in FIVE modules of the project tree: the
challenge (sorry), ELEM.Main, ELEMNegControls.FakeBound, and the two Tamper files.
- **The behaviour.** Lean 4.34.1's `finalizeImport` silently merges same-type declarations. It keeps the LATER module's term and
  credits the EARLIER module, so `#print axioms` reads the credited module's cached entry. bb's sub-reviewer and an independent
  verifier both reproduced it:
  - `import ELEM.Main; import ELEMNegControls.FakeBound` prints clean axioms while the surviving term uses `fake_bound`;
  - `import ELEM.Main; import CN1Challenges…` prints clean axioms while the surviving term uses `sorryAx`.
- **E6's audit is unaffected.** It imports ONLY ELEM.Main, and its environment check confirms ELEM.Main is the only declaring module.
  Comparator elaborates the challenge and the solution separately.
- **The rule for the run of record.** Never import ELEM.Main together with the challenge or a control. Also add the F7 control
  below, so that the duplicate check is itself exercised.

**T2 (low).** packagesDir is the shared [local path] replay tools] tree, and the Mathlib .oleans are pre-built. bb's own kernel replay covered
the 521 project constants. Comparator's export and nanoda plus Lean-kernel replay re-check the full exported closure, Mathlib
included, so the run of record closes this. State the shared-tree caveat, as for KT-5.

**T5 (low).** ELEMNegControls/FakeBound.olean (08:24) predates the current Glue.olean (08:53). Regenerate the control against the
current build within the chain of record.

## 4. E6 readiness: (a)–(e) PASS. Small items before the run of record

- **(a) PASS.** ELEM/Main.lean declares `CN1.classNumber_eq_one_iff`. Its statement block is byte-identical to the challenge's lines
  23–35, with the trailing ` by` removed (cmp exit 0).
- **(b) PASS.** The audit imports only ELEM.Main, nothing in ELEM or CN1 imports CN1Challenges or ELEMNegControls, and Comparator
  builds and exports the two sides separately.
- **(c) PASS.** The audit is closure-based, cross-checked against collectAxioms: 69,295 constants pre-run, with the three axioms.
- **(d) PASS.**
  - The 14 deny prefixes match KT (3) as written, with `CN1.Assembly.Positivity`. bb's own run used the broader `CN1.Assembly`, and
    either is fine.
  - The name scan strips `_private` prefixes and matches on tokens.
  - Mathlib modules with L-function or zeta content outside the KT list (EllipticCurve.LFunction, NumberField.DirichletDensity,
    ArithmeticFunction.Zeta) own no closure constant.
- **(e) PASS (staging, not of record).** The controls are present and staged:
  - real ACCEPTED by nanoda and the Lean kernel;
  - DropSquarefree and Nine167 REJECTED;
  - the fake-bound and deny-list positive controls behave as expected;
  - the tree was unchanged during the chain.

**The items to settle in the chain of record.** All are low and none is blocking. Fixing F1 changes md5s, so a new chain is needed
anyway.
- **F1. bb's own E0 request was half done.** Only Sieve/Bridge.lean was moved out. ELEM.Sieve.exists_isWitness_of_dOf_lt
  (Range.lean:46), its four exclusive Defs lemmas, `not_sieveHit_survivors` and Glue's `ELEM.dOf_lt_of_classNumber_eq_one`
  (Glue.lean:313) are still in the tree, unmarked. Range.lean's docstrings still call them "the finite part". None is in the
  closure, so this is not a soundness issue. Drop them, or mark them "unused; not in the closure of CN1.classNumber_eq_one_iff",
  so that the reviewed surface is the used one.
- **F2. The KT (5) wording.** The p = 2 lemmas in the closure are the GLUE's (Glue.lean:128–141), not E5's, and both versions do a
  parity split (`rcases Nat.mod_two_eq_zero_or_one m`). They are symbolic in m, with no enumeration, which is within KT (5)'s
  intent. But the record should cite the glue lemmas and drop E5's "no cases on m".
- **F3. Make the name scan gate.** Scan and module-scan hits are printed but never pushed into `failures`. Make a hit fail the
  audit, or record "0 hits" as an explicit asserted line.
- **F4 (optional).** The `libraryRoots` allow-list is broader than KT (3) (Std, Qq, ProofWidgets, Plausible and others). There is
  no effect today, but tightening it would match the KT word for word.
- **F6. Record the reasons for each control.** For each control, record the expected and observed failure LINE, for example
  "(kernel) application type mismatch", and not only the exit code. E5/checks/Axioms.lean no longer compiles since the Bridge move,
  which shows why an exit code alone can mislead.
- **F7. Exercise the duplicate-declaration check.** Add one control in which the audit environment contains a second declaration
  of the root, or imports CN1Challenges or ELEMNegControls, and must FAIL. That is T1's hazard, tested.
- **F10 (cosmetic).** The Tamper files' header says "against the real solution `CN1.Main`". They are byte-identical copies of
  CN-1's, so leave them, and note in the write-up that ELEM's solution module is ELEM.Main.
- **F11.** No E6 step covers KT (4), "decide only in the sieve and the endpoint comparison". A grep finds `decide +kernel` only in
  Sieve/Chunk0–7 and Range.lean:62, so this is satisfied; add the grep to the chain. KT (7), "CI green on our runners", has no
  owner, and is the user's or lead's call.
- **F13.** Root-owned files appeared during the chain. Run the final chown after chain.DONE.

## Record

- **E3b PASSES:** the exact type, standard axioms both from oleans and from source, (12)–(14) with exactly 79/18, every f, and p
  = 2 and p = R.
- **All 8 hypotheses are now proved.** The unconditional `CN1.classNumber_eq_one_iff` elaborates in a duplicate-free module with
  `[propext, Classical.choice, Quot.sound]`.
- **The closure audit PASSES:** 69,292 constants, consistent axioms, 0 constants from any deny-listed module, and 0 component-scan
  hits beyond RelSeries.
- **The trust sweep is clean.** T1, the duplicate-name merging hazard, is real but does not affect E6's ELEM.Main-only audit.
- **E6:** (a)–(e) PASS. F1, F3, F6 and F7 should go into the chain of record, and the rest are wording or optional.
- **bb's next KT-6 step** is to replay the frozen artefact of record with bb's own nanoda (0541475b), once E6 posts chain.DONE.
  The run of record is no longer held by bb.

AI review by bb, NOT an operator read-back.
