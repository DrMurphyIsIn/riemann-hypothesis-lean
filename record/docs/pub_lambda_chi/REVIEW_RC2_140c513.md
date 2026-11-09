# REVIEW_RC2_140c513: bb's pre-check of the Telperion rc2 fix (sameConst without a derived BEq ConstantInfo)

2026-11-06. **AI review by bb, NOT an operator read-back.** It is a pre-check of a local, unpushed diff. Any push, pin or rerun is
the owner's word.

**Object.**
- [local path] **d22bebaf**. It is byte-identical to bb's own
  `git diff 990d303 140c513` in [local tools]/research-main (read-only git).
- Commits: f84eb11 (replay: sameConst field by field), 90c6542 (ISLANDS.md) and 140c513 (exhaustive ReducibilityHints and
  DefinitionSafety).
- Size: 4 files, +423/−15. Read in full.
- The closure-audit callback rc2 commit is still pending (lead), so it is NOT covered here.

## Verdict: PASS (pre-check) on the code. The test evidence listed under "Needed" must come with the final commit

### Checked ✓ (bb's ZZ19 recommendations and the four pre-flags)

- **Field-for-field against Lean's own source.**
  - bb diffed [local path] v4.34.0-rc2 and v4.35.0 `src/lean/Lean/Declaration.lean`. They differ in **exactly** the four `deriving` lines
    :302, :416, :420 and :439 (InductiveVal, QuotKind, QuotVal, ConstantInfo), as the new docstring says.
  - Every positional pattern matches its structure's fields, in order:
    - ConstantVal: name, levelParams, type;
    - AxiomVal: + isUnsafe;
    - DefinitionVal: + value, hints, safety, all;
    - TheoremVal: + value, all;
    - OpaqueVal: + value, isUnsafe, all;
    - InductiveVal: + numParams, numIndices, all, ctors, numNested, isRec, isUnsafe, isReflexive;
    - ConstructorVal: + induct, cidx, numParams, numFields, isUnsafe;
    - RecursorRule: ctor, nfields, rhs;
    - RecursorVal: + all, numParams, numIndices, numMotives, numMinors, rules, k, isUnsafe;
    - QuotVal: + kind.
  - All 8 ConstantInfo constructors are covered. Anything else falls to `| _, _ => false`.
- **Fail closed.** The patterns are positional anonymous constructors. A toolchain that adds a field fails to compile ("insufficient
  arguments"), and so does one that drops a field, because the last fields are not structures. Each position is compared with the same
  position, so even a reordering of same-typed fields is still compared in full.
- **Expr.equal everywhere an Expr occurs** (types, values, recursor-rule rhs). The source docstrings say Expr.eqv is "alpha equivalent,
  binder annotations ignored" and is `BEq Expr`, while Expr.equal "takes binder names and annotations into account". Every other
  field uses `==`, exactly as the derived instance does. So **sameConst ⇒ derived ==**: it is never looser, and it is stricter only
  on binders. This is also stricter than the old 289f078 code on recursor rules: the old `a == b` compared rhs with eqv.
- **Enums.** ReducibilityHints (opaque / abbrev / regular h), DefinitionSafety (unsafe / safe / partial) and QuotKind
  (type / ctor / lift / ind) are matched pairwise, with no wildcard for an equal pair. A new constructor is therefore unequal, which
  fails closed.
- **Nothing is version-gated.** The same sameConst runs on every toolchain, as recommended.
- **Tests.**
  - SAME_CASES has 8 same-pairs plus a one-field flip for every field, including binder-name and binder-info flips inside the type,
    value and rec rhs. The flips are non-vacuous: `check_same_lines` asserts "false" for every non-same label, so a flip that changed
    nothing would fail the test.
  - CB-SAME-REFL requires every environment constant to equal itself (n > 1000, bad = 0), which guards against over-strictness.
  - test_k3 (v4.35 env only) asserts never-looser for all cases, and stricter exactly on the `-binder-` labels.
  - test_rc2_compile compiles the replay template and SAME_CB on a bare rc2 toolchain. It compares fingerprints with v4.35.0
    (bare env) and runs the probe controls (VACUOUS / REFUTED / PROBE_ONLY / WITNESSED) plus the six pins on a Mathlib rc2 env.
- **ISLANDS.md** records the 289f078 failure, the fix and "rerun on the owner's word" correctly.

### Needed with the final commit (evidence, not code changes)

1. **v4.35.0 regression, per ZZ19:** the full Lean suite on the v4.35.0 env (TELPERION_LEAN_ENV) passes, including test_k2 and test_k3,
   and the existing fingerprint pins are byte-identical. The pins are what bind past island results.
2. **rc2 runs:** test_rc2_compile with TELPERION_LEAN_ENV_RC2 set (the probe controls and the six pins), and logs that show the env
   tests RAN, not skipped (`-rs`).
3. **The closure-audit callback** (the pending commit) compiled and exercised on rc2, with a must-reject control. ZZ19 noted that the
   callbacks hold most of Telperion's Lean code and had never been compiled on rc2.
4. Then a new pin, a fresh assignment and the #19 rerun, on the owner's word.

### bb's own run

- **Setup.** `git archive 140c513` into bb's scratch directory, run with PYTHONPATH set to the copy's src. TELPERION_LEAN_ENV and
  TELPERION_LEAN_ENV_RC2 were unset, so no shared env was touched. Lean ran through default_wrapper (leanlock, SLOTS=1). bb checked
  that _compile_body and lean_replay use plain lean, not lake.
- **Result:** `pytest tests/test_rc2_compile.py -rs`: **3 passed, 6 skipped** (32 s).
  - The bare rc2 toolchain compiles the replay template, and SAME_CB passes `check_same_lines`.
  - The fingerprint callback compiles, including the list_declared variant, and matches the bare v4.35.0 fingerprints. The v4.35.0
    toolchain is installed, so the cross-version comparison RAN.
  - The declaration-ranges script works.
  - The 6 skips are the Mathlib rc2 env tests (item 2 above). bb left them to the owner's run, because the lead's session was using
    the envs.

AI review by bb, NOT an operator read-back. Nothing is pushed or published without the user's word.

## Evidence status (2026-11-06 ~18:30; bb read the lead's logs read-only and reran nothing)

- **Item 2, the rc2-env tests: ✓.** rc2all.log has **11 passed, 0 skipped**, with TELPERION_LEAN_ENV_RC2 set: 3 bare + 6 env + 2 new
  closure-audit tests.
- **Item 3, the closure-audit callback on rc2: ✓ in substance, NOT YET COMMITTED.**
  - test_rc2_closure_audit_callback runs the audit on the bare rc2 toolchain. Its must-fail control (a `sorry` in the closure)
    returns FAIL. test_rc2_env_closure_audit_callback runs it on the Mathlib rc2 env.
  - No src change was needed, so the callback compiles on rc2 as is.
  - The test file change is still uncommitted in [Telperion checkout] (HEAD 140c513, ` M tests/test_rc2_compile.py`). The 11/11 is
    therefore a dirty-tree result. Commit it and rerun, or record the dirty diff's md5.
- **Item 1, the v4.35 regression: OPEN.**
  - The only v4.35 run of tests/test_lean_replay.py is lean435.log (ended 13:15). That is BEFORE f84eb11 (13:16) and 140c513
    (13:51).
  - In that run **test_k3** (never looser than the derived BEq) **FAILED on a 1800 s list-run timeout**: 1 failed, 536 passed. The
    timeout includes the leanlock wait, so contention is the likely cause, but k3 has never passed.
  - The final sameConst (exhaustive hints/safety, 140c513) has not been through the v4.35 replay suite. lean435b (fingerprint,
    negation probe, islands; running) does not include test_lean_replay.
  - bb does not run test_lean_replay itself: _build uses `lake env lean` inside the shared lean-env.
  - The non-Lean suite at 140c513 + the dirty test change: 4595 passed, 316 skipped (nonlean2.log).
- **Verdict on evidence: not yet complete.** Pin and #19 rerun wait on item 1 (k2/k3 passing at the final commit) and on the
  commit for item 3. The owner's word is still needed after that.

AI review by bb, NOT an operator read-back.

### Update (2026-11-06 18:58): lean435b

- `TELPERION_LEAN_ENV=lean-env (v4.35) pytest tests/test_fingerprint.py tests/test_negation_probe.py tests/test_islands.py` at
  HEAD 140c513: **500 passed, 0 failed** (1:13:16, EXIT 0). The dirty file test_rc2_compile.py is not in this set.
- So the final sameConst runs through the v4.35 fingerprint, probe and island replays, and the fingerprint **pins hold** on v4.35
  (test_fingerprint's PINS). That covers the "pins byte-identical" half of item 1.
- **Still open in item 1:** tests/test_lean_replay.py on v4.35 at the final commit, with k2 and k3 passing. The lead relayed this to
  tp-rc2-fix, together with lock-wait logging and the clean-tree commit for item 3.

AI review by bb, NOT an operator read-back.

## FINAL go/no-go (2026-11-07): step6-islands at c6f1e09. PASS (CONFIRMED) for the pin

**Objects.**
- [Telperion checkout] step6-islands = c6f1e09d, clean tree. On top of 140c513:
  - dfe1f13 (rc2 closure-audit tests);
  - c6f1e09 (the planted-change must-reject).
- The diff 140c513..c6f1e09 touches tests/test_rc2_compile.py only (+45/−1); bb read it in full.
- origin: step6-islands = 990d303, main = 49f930b (untouched).

**Checked.**
- **Code.** bb's pre-check of 140c513 stands. The new commits change only tests, and need no src change, so the closure-audit callback
  compiles on rc2 as is. c6f1e09's control is meaningful: the same AuditSpec (TpPlanted.lem required absent) PASSes on the clean module
  and FAILs once TpS.t is re-proved through the lemma, with absent_constants {lem: FAIL ↔ present}. The `sorry` must-fail is kept.
- **Logs** (read-only, from the lead's scratch directory):
  - final_head.txt: HEAD c6f1e09, dirty = 0 (18:59).
  - f_rc2.log: **11 passed**, EXIT 0, 337 s (ended 19:04:56).
  - f_lean435.log: **597 passed**, EXIT 0, 5304 s (ended 20:33).
  - full_suite.txt (non-Lean, after c6f1e09): 4642 passed / 316 skipped / 0 failed.
- **Coverage, independently.** bb ran pytest --collect-only on a git-archive copy of c6f1e09 over the six Lean files (lean_replay,
  closure_audit_replay, statement_tie_lean, fingerprint, negation_probe, islands) with TELPERION_LEAN_ENV set. It collects **597**,
  including test_k2 and test_k3. "597 passed, 0 skipped" therefore means k3 RAN on v4.35 and PASSED. That closes the open item.
- **Lock.** slotmon.log has 188 samples, 18:59–20:33.
  - The lean-env-rc2 and bare-toolchain holders fall only inside the rc2 stage (19:02–19:04).
  - During the v4.35 stage the holders are the suite's own lean-env jobs and `lake env lean` builds in lean-env/.tp_replay_* and
    .tp_au*, which also shows that test_lean_replay ran.
  - No foreign holder appears.
- **Public-history hygiene.** All five commits to be pushed (f84eb11, 90c6542, 140c513, dfe1f13, c6f1e09) carry `Co-Authored-By`
  only, with NO `Claude-Session` trailer. That matches the user's rule for public repos and the 20 commits already public on the
  branch.

**Verdict:** technically PASS (CONFIRMED) for the new Telperion pin at c6f1e09, and for the #19 rerun at that pin.

**Governance.** Pushing to the public repo is the user's word. bb cannot verify a relayed "Take it to the goal", and bb's PASS is
technical, not an authorisation. On the earlier push (990d303) the user's word was explicit.

AI review by bb, NOT an operator read-back.
