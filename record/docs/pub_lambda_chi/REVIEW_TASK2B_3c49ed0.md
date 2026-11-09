# REVIEW_TASK2B_3c49ed0: bb's review of Telperion step 6 Task 2b (fingerprint declaration closure)

2026-11-05. **AI review by bb, NOT an operator read-back.**

**Object.**
- Commit **3c49ed0** on `step6-fp-closure`, in worktree [local path].
  - Parent: f90d983.
  - Local, NOT pushed: there is no origin branch.
  - Author is the noreply identity; the only trailer is Co-Authored-By, with no Claude-Session trailer ✓.
- Diff: `scratch_task2b/task2b_3c49ed0.diff` **d95d7e2d**. It equals `git diff f90d983 3c49ed0` up to index lines.
- Files: `src/telperion/checks/fingerprint.py`, `tests/test_fingerprint.py`, and the plan **3280fa18**.
- Report: REPORT.md **cee4b022**.
- Read to EOF: both code diffs, the plan, the report, and the relevant parts of `lean_replay.py` (axiom collection) and
  `missions/process.py` (statement files).

## Verdict: the code is CORRECT; no code change is required. Two required DOC fixes (R-1 provenance, R-2 the sorry guard). It can stay on the local branch; any push or merge is the owner's word

### The decision to scrutinise: every non-library theorem accepted by type ✓ (sound, with the premise now pinned)

- **The premise.** Hashing a theorem constant as `(prf <type>)` is exact only if its type is a Prop: then, by proof irrelevance, any
  two proofs are defeq.
- **bb's probe** (`scratch directory/telp2b/BbNonPropThm.lean`, core-only, through leanlock): `addDecl (.thmDecl …)` with type `Nat` is
  rejected by the kernel on both **v4.34.1 and v4.35.0** with "(kernel) type of theorem 'bbNatThm' is not a proposition".
  - The replay re-adds every untrusted constant through that kernel. So any `thmInfo` that reaches `tpIsProof` has a Prop type,
    and the policy is exact.
- **Without that kernel check** a non-Prop "theorem" (value 5 vs 6) would collapse two different statements. The check is
  load-bearing.
  - **Recommended:** say so in the docstring.
  - **Optional, defence in depth:** have `tpIsProof` require that the type's sort is Prop (`Meta.isProp` on `ci.type`), so a
    future kernel or env change cannot silently break it.
- **The departure from plan requirement 2 is justified.** The docstring's argument holds: a name test protects nothing, since a user
  lemma inlined into a definition is lifted to `f._proof_1` anyway, and it would make the hash depend on a name.
  - Tests (e) and (g): `⟨3, lem⟩` hashes the same as `⟨3, by omega⟩`; a user `foo._proof_1` hashes the same as `bar.lem` of the
    same type; and `foo._proof_1 : False` gives a different statement.
  - All three show that what is hashed is the TYPE, and that a false-typed lemma cannot impersonate an honest one.

### Required (documentation only)

- **R-1 (provenance).** The docstring ("POLICY (owner amendment 1 to the Task 2b plan, …)"), the test comments and
  `test_render_has_declaration_closure_tags` all cite an **owner amendment 1**.
  - But the plan committed in the SAME commit (3280fa18) still reads, at requirement 2, "Every other non-library theorem stays
    REFUSED".
  - No amendment record exists in the plan or in scratch_task2b.
  - Either add a dated "Amendments" section to the plan with the owner's word, or reword the docstring to the actual decision
    (e.g. "lead decision on bb's pre-flag option, 2026-11-0x; owner approval pending").
  - Plan and code must not contradict each other in one commit of a public repo.
- **R-2 (which guard catches a sorry in a proof).** The docstring and the commit message say a sorry inside a proof "is reported by
  the replay's axiom collection … which the fingerprint carries and the gate reads". In the main use, that is not the operative
  guard:
  - Mission statement files must end in the statement's own `:= by sorry` (`missions/process.py` :1479–1488), and the fingerprint
    run uses `allow_sorry=True`.
  - So `sorryAx` is ALWAYS in `Fingerprints.axioms` for type-mode statement fingerprints, and a sorry inside a supporting lemma is
    indistinguishable from it.
  - **The guard that actually holds** is the proof-side axiom audit (`CLEAN_AXIOMS`, `missions/provenance.py` :992–995). Any proof
    of the statement transitively reaches the definition's value, then the lemma, then `sorryAx`.
  - bb checked that the replay's `collectAxioms` runs on constants it ADDS (replayed), not imported ones (`lean_replay.py`
    :595–628). So the `exportedAxiomsExt` cache issue (bb reference, 2026-10-22) does not arise for untrusted modules.
  - Say "the proof-side axiom audit". `Fingerprints.axioms` shows it only when the fingerprinted module has no sorry of its own,
    e.g. value mode or the tests' bodies.

### Checked ✓

- **The pins** (f39bccc9, e4f5ccc4, beac8a0d, 06a9258f, 36b29ce8, value 8923733b) are unchanged vs f90d983.
  - The test `PINS` equal `scratch_task2b/baseline.json`, recorded 2026-11-01 15:28 by `baseline.py` ("run BEFORE editing").
  - **bb recomputed two independently with the parent code**, extracted read-only by `git archive f90d983` and run through the
    pinned env. proj = **06a9258f…6222** and true = **e4f5ccc4…26c9**, identical.
  - Byte identity also holds by construction:
    - with no local inductive and no non-library theorem, `ctx.aux` and `ctx.groupOf` are empty, `tpSer` emits exactly the old
      text, and `tpSerBlocks` emits nothing;
    - the only behavioural change for such inputs is that the offense check now runs before the size check. That affects the
      refusal message, never a hash. Note: with `tpOffense` memoized, the doubling-chain control still refuses quickly.
- **isNested as a count ✓.** `numNested` is emitted. `isNested` is `numNested > 0`, so the count is strictly more information,
  self-delimiting, and documented.
- **The size cap counts blocks ✓.** `tpTotalSize` sums the statement and every group's inductive type and constructor types, with
  proof types inlined per occurrence (matching the serialization). The memo stores full subtree sizes, so the sum does not depend on
  HashMap iteration order.
- **bb's pre-flags (0aefdf7b) are all met.**
  1. There is no name pattern at all: `match_<n>` and `_proof_<n>` are gone.
  2. The sorry'd lifted-proof control exists (with R-2's scope). An inline sorry is refused, since `abstractNestedProofs` skips
     `hasSorry`; the report verified this with a probe.
  3. `.proj` notes the structure's group, and `tpOffense`/`tpLocals` treat a projection's structure like a constant. The
     projection-only-field test changes a field the statement never mentions.
  4. Order is first occurrence in the emitted text (`tpNote`); a mutual group is one unit keyed by `all.head`; the visited set is
     keyed by group; recursion into blocks is covered.
- **Faithfulness of the block.** It carries name, level count, type, numParams, numIndices, numNested, isRec, isUnsafe, isReflexive
  and constructors in order with numFields and type, all through the same `tpExpand`/`tpSer`.
  - Recursors and the auxiliary definitions (`casesOn`, `below`, `noConfusion`, sizeOf) are determined by the declaration or unfold.
  - The `injEq`/`inj` theorems go to `(prf …)`.
  - Axioms, opaques, quotients and irreducible_defs stay refused, inside blocks too: test (f) covers both the field case and the
    proof-type case.
- **Injectivity ✓.** The tags `(prf`, `(ind`, ` (ctor`, ` (grp` are distinct tokens from the existing ones, and blocks follow a
  self-delimiting statement.
- **Tests.** The report gives non-Lean 4591 passed, 304 skipped, and Lean fingerprint 90 passed (logs present). bb did not re-run the
  suites; bb re-ran the two pins above.

### Recommended (tests; not blocking)

- A NESTED inductive (`inductive Rose | node : List Rose → Rose`), to exercise `numNested > 0` and the auxiliary recursors' `all`.
- A universe-polymorphic local structure (`structure Wrap.{u} (α : Type u)`) used at a fixed level, so the block's positional level
  numbering and the use-site instantiation are both pinned.
- A local theorem whose TYPE mentions a local inductive, to cover closure across the two kinds.

### Nits

- `[temp dir]` (root, 18:13 today) is left over. That contradicts REPORT's "no [temp dir] left". It is not
  bb's to delete.
- The commit message's sentence on the sorry guard needs the same precision as R-2 if the commit is amended.

AI review by bb, NOT an operator read-back. Nothing leaves without the owner's word.

## Follow-up (2026-11-05): commit d4ca981 (parent 3c49ed0; local, not pushed; Co-Authored-By only ✓); diff 998be88c = `git diff 3c49ed0 d4ca981` ✓; PASS

- **R-1 ✓.**
  - The docstring, the test comments and the docstring test now say "lead ruling 2026-11-05, following bb's REVIEW_PLAN_FP_CLOSURE",
    and the test asserts "amendment 1" is gone.
  - The plan gains a dated "Ruling (lead, 2026-11-05)" section that says "No owner decision is on record", and requirement 2 points to
    it.
  - Plan and code now agree.
- **R-2 ✓.**
  - The docstring names the proof-side axiom audit (`CLEAN_AXIOMS` over the replay's `collectAxioms` of added constants) as the guard,
    and says `Fingerprints.axioms` always lists `sorryAx` for type-mode statement files.
  - The commit message corrects 3c49ed0's.
- **The premise and defence in depth ✓.** The docstring states the Prop premise and the kernel check (bb's probe), and why it is
  load-bearing. `tpBuildCtx` re-checks with `Meta.isProp` (`tpIsPropType`) and refuses `non-prop-theorem`.
  - A false negative from `isProp` (an exotic but genuine Prop type) would REFUSE, which fails closed; an exception propagates and also
    fails closed.
  - The unit test pins Nat → false and True / ∀-Eq → true.
- **The recommended tests ✓.**
  - Universe-polymorphic structure: a renamed level hashes the same, `.{w}` and `.{0}` differ, and a changed field differs.
  - A theorem whose TYPE is the only route to a local structure: a changed field changes the hash.
  - Nested inductive: the end-to-end path fails closed in the replay ("No such recursor Rose.rec_1"), pinned. The serializer's
    `numNested = 1` block is pinned without the replay.
  - Counts: Lean 93 passed (90 + 3), non-Lean 4591; bb did not re-run.
- **Nits (no re-review needed).**
  - The docstring's WHAT IS REFUSED list does not mention that a NESTED local inductive is refused by the replay. It is now a known,
    pinned limitation, so add one line.
  - Optional: one test with a universe-polymorphic PROOF constant (a lifted `_proof_1` of a `def f.{u}`), to pin `isProp` on a type
    with level parameters.
  - bb did not verify the claim "same logic as upstream Lean/Replay.lean v4.35.0". The behaviour fails closed either way.
- The leftover `[temp dir]` is gone ✓.
- **Final:** the code and docs are FIT on the local branch. Any push, merge or release is the owner's word.

AI review by bb, NOT an operator read-back.
