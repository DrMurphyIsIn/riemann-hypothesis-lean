# REVIEW_OVERLAY_WEIL_236dea6: bb's check of option A (overlay islands), the Weil island, and draft assignment #20

2026-11-07. **AI review by bb, NOT an operator read-back.** It covers a local branch that has not been pushed, and a draft
assignment. Any push, any assignment sent out, and any publication is the owner's word.

**Objects** (md5s verified; read to EOF):
- [local path], branch step6-overlay: 15acfdd, then 236dea6. Clean tree.
- The diff c6f1e09..236dea6, overlay_236dea6.diff **19693515**. It is byte-identical to bb's own `git diff` (read-only git), and
  touches 10 files. All of it was read: COMPARATOR.md, ISLANDS.md, islands/weil/{REPLAY.md, challenge.lean, comparator.json,
  island.toml}, kernel_policy_exceptions.toml, cli.py, islands.py and tests/test_islands.py.
- islands/weil/challenge.lean: md5 8e78f786, sha256 012753bf… (= island.toml `overlay_sha256`).
- The draft [local tools]/islands/ASSIGNMENT_20_weil.md **a2fe31a4**.
- **Upstream at the pin** was fetched read-only into bb's scratch directory and never built or run:
  - AxiomMath/Weil @27cdb204 and AxiomMath/Stacks @012108f6 (tarballs);
  - Weil's lake-manifest.json d9842361 and lakefile.toml;
  - Mathlib 16edf57d's lake-manifest.json.

## Verdict

- **Points (1)–(3), the overlay and its trust surface: PASS.**
- **Point (4) and the assignment: NOT FIT as drafted.** Fix R-1 to R-3 first.
  - R-1 is a soundness-model point. It also applies to `replay_island`.
  - R-2 and R-3 are about where the bytes go, and how many there are.

### (1) The statements against upstream, token by token ✓

- **Both theorems are byte-identical to upstream from `theorem` to `:=`.** The only differences are that the `@[weil …]` tags are
  dropped (no string literals are allowed) and that each proof is `:= by sorry`.
  - `Weil.exists_zetaSeries_mul_prod_even_eq_prod_odd` is at WeilRiemannHypothesisForm.lean:206.
  - `AlgebraicGeometry.exists_mul_zetaSeries_eq` is at ZetaRationality.lean:170.
  - Both pointers are right.
- **The context in scope at each upstream declaration is reproduced.**
  - **WeilRiemannHypothesisForm:**
    - :35 `@[expose] public noncomputable section`;
    - the `open` commands at :37–38;
    - `universe u` at :40;
    - `namespace Weil` at :42;
    - the `variable` commands at :44 and :117–118;
    - the `omit … in` at :199.
  - **ZetaRationality:**
    - :50, then the `open … PowerSeries` at :52;
    - `universe` at :54;
    - `namespace AlgebraicGeometry` at :113, after the `namespace Weil` block :56–111, which is closed;
    - `open Stacks.ZariskiAndSeparation.ReducedInducedLocallyClosed` at :115;
    - `variable {k} [Field k] [Finite k]` at :117.
- `zetaSeries` is `AlgebraicGeometry.zetaSeries` (Definitions:87), so both statements name the same constant.

### (2) No name clash, and the solution reaches both proofs ✓

- **Each theorem is declared exactly once** in Weil plus Stacks (bb's declaration scan over all 63,955 .lean files).
  - The first is declared in WeilRiemannHypothesisForm.
  - The second is declared in ZetaRationality.
- **Weil.Definitions' import closure** has **17,773** local modules (2 Weil, 17,771 Stacks; 5.36 M lines). Its external roots are
  Lean, Mathlib and Std only. **Neither home module is in it.**
- **The solution's closure** has **20,478** local modules (51 Weil, 20,427 Stacks; 6.07 M lines) and contains both home modules.
  - ZetaRationality is reached through CharpolyIntegrality.
  - Definitions is reached through LAdicTraceFormulaFinal.
  - The Definitions closure is a subset of the solution's closure, so **2,705 modules (0.72 M lines) are solution-only.**
- **Method, and a correction of bb's own first count.**
  - bb's first header-only parser stopped at a `public import` whose module sits on the next line (e.g.
    DeligneSystemSourcePresentation :6–7), and so undercounted the closure (17,275).
  - A token-level header parser (nested comments, module on the next line) and a whole-file `import` regex now give **identical
    sets**. The lead's figures (≈20,400 / 6.1 M / ≈17,760) are right to within 0.05 %.
- **Not checkable without building:** a clash with a Mathlib name. That would be a build error, which fails closed, not a
  soundness gap.

### (3) The overlay trust surface ✓

- **`_place_overlay` order:**
  1. the registered sha256 of challenge.lean;
  2. the strict clean-tree guard on the fresh clone:
     - status with `core.excludesFile=/dev/null`, `--untracked-files=all` and `--ignore-submodules=none`;
     - any non-comment pattern in .git/info/exclude is refused; a missing file reads as empty, so a template-less `git init`
       passes;
     - assume-unchanged and skip-worktree flags are refused;
     - a `.git` that is not a directory is refused;
  3. `upstream_problems` against the tree;
  4. an `O_CREAT|O_EXCL|O_NOFOLLOW` write;
  5. `_overlay_tree_problem`: the status must be exactly `?? <overlay_path>`, and the placed file must have the registered sha.
  - `--check-only` re-runs step 5 after the run.
  - The ignored `/.lake` (Weil's own .gitignore) does not count, by design.
- **The header binding.**
  - `evaluate_replay` refuses `challenge_sha256=` on an overlay island, and `overlay_sha256=` on an upstream island.
  - It also refuses any sha other than the registered one.
- **The tests reject** the cases the lead named, among others:
  - an extra untracked file;
  - an edited upstream file;
  - an edited placed overlay (sha mismatch);
  - a non-pristine tree, and a wrong HEAD (test_overlay_place_and_check_with_real_git);
  - a changed or weakened statement, a wrong pointer line, a namespace change, an extra import or a clash;
  - def / instance / attribute / private / set_option, a non-sorry proof, a missing pointer, a string literal, an unbalanced
    `end`, a late import, a dangling `omit`, a solution that does not import a home module, and an overlay path that already exists in the tree.
- **cli.py.** The overlay flags are all-or-nothing, and `place-overlay` prints and exits 1 on any exception, which fails closed.
- **Docs and config.** comparator.json has exactly the 2 theorems, the 3 axioms and nanoda on. The kernel-policy exception
  mirrors zeta-zeros-v2's.

### Required, for the assignment (and R-1 also for the code)

- **R-1. The solution is compiled before Comparator builds and exports the challenge.**
  - Part A runs `lake build <solution> Weil.TelperionChallenge` and only then runs Comparator, so Comparator's own builds are no-ops.
  - That breaks **Comparator's assumption 2** (README :32–34: "You have not previously tried to compile the `Solution` file or
    any other potentially adversarial files"). bb's ZZ2 review relied on that assumption holding "by the main run's own
    ordering".
  - The challenge cone is already untrusted library code, so assumption 1 is waived for overlays. Part B's fingerprint and the
    replay carry that. Even so, the 2,705 solution-only modules (the proofs) are where a cheat would live. Keeping them from
    running before the challenge export costs nothing.
  - **Fix:**
    - Pre-build only `Weil.TelperionChallenge`. That is 17,773 of the 20,478 modules, about 88 % of the lines, and the two
      resumptions stay where they are.
    - Then snapshot the **sha256** of every artifact under `.lake/build/lib/lean` and `.lake/packages/Stacks/.lake/build/lib/lean`,
      as a file list.
    - Let Comparator build the solution after its challenge export. Report its shim-call order, as in #17 and #19.
    - A Comparator run killed during the solution build may be rerun once, and only if the snapshot re-verifies byte-identical.
    - Bonus: Part B's `olean_closure` entries (module, part, sha256) can then be matched against the pre-solution snapshot, which
      ties the replayed closure to the challenge closure as built before any proof code ran.
  - **The code has the same issue.** `replay_island` (islands.py:2361) runs `lake build <solution> <challenge>` before
    `lake env comparator`. For ordinary islands it runs a default-target `lake build`; that was pre-existing at c6f1e09 :1718, and
    whether it compiles the solution depends on the library's defaultTargets.
    - `replay_island` has never produced evidence: every island run so far was by hand.
    - Fix the code before it is ever used. ISLANDS.md's "Comparator builds the two modules separately" holds only without a
      pre-build.
- **R-2. The two largest transient items go to the temp dir, not to `.`.**
  - Comparator's export is a Lean temp file (RJ's was `tmp.XX6fRzAY`).
  - Telperion's private replay copy is `tempfile.mkdtemp(prefix="telperion_replay_")` (lean_replay.py:928, removed in `finally`
    at :1022).
  - In the #17/#18 sandbox shape (lakesb.sh: `--clearenv`, tmpfs over /tmp), both land in **RAM**:
    - 5–15 GB of export sits next to nanoda;
    - 12–14 GB of copies sit next to a replay that is given `--memory-mb MemTotal − 4096`;
    - and the gate's `df -h .` measures the wrong filesystem.
  - **Fix:**
    - bind a disk-backed `$WORK/tmp` and pass `--setenv TMPDIR $WORK/tmp` for every Comparator and `telperion` call;
    - report `df` of it;
    - gate Part B on it.
  - **Nit:** a run killed from outside the Python process skips the `finally`. Record and remove any leftover
    `telperion_replay_*` before the next run.
- **R-3. Part A is about 41 GB, not "about 38".**
  - The table's own midpoints sum to 39.8 GB.
  - It also omits the package clones other than Stacks. The measured analogue, lean-env-rc2/.lake/packages (Mathlib 85e3a25e on
    rc2), is **7.8 GB** against the table's 6.5 GB:
    - mathlib build 6.5;
    - mathlib .git 0.50;
    - mathlib source 0.11;
    - batteries 0.51;
    - aesop 0.14;
    - the rest 0.08.
  - With the exports on disk (R-2), Part A's central figure is **≈ 41–42 GB**, which is at or over a ~40 GB session.
  - Part B is **≈ 52 GB**: E at 7.8 GB measured, plus a copy of 12.7–14.0 GB (lib only, 17,771 modules). The lead expected it not
    to fit, and it does not.
  - Since every probe and the fingerprint must share one build, bb recommends running all of #20 in the larger sandbox. Do not
    spend hours of Stacks build in a session that is likely to stop at the export. That is the lead's or the owner's call.

### Checked ✓ in the assignment

- **Package revs.** All 10 revs match the pin's manifest (d9842361). The 8 non-Stacks, non-Mathlib revs equal Mathlib 16edf57d's own
  manifest, so E's "Mathlib's own at 16edf57d" holds.
- **The tamper `sed`.**
  - On a scratch copy it changes exactly line 67, the `‖z‖ = …` norm clause, which sits inside the RH-form theorem (:61).
  - Its BRE characters behave the same in GNU sed.
  - A no-op `sed` would be caught, because check-tamper must exit 1.
- **The expected rejection** "Challenge and solution theorem statement do not match: '…'" is Compare.lean:83 (v4.33.0-rc2 copy;
  the v4.34.0-rc2 tag was not read).
- **The closure-scan claim "no `axiom`".** There are 14 line-initial `axiom` hits in the Definitions cone, and all 14 are prose
  inside block comments. Nested inductives were not checked.
- **Stacks build estimate.** Mathlib's measured 6.5 GB (lib 6.0 + ir 0.45 + bin 0.1) for 8,370 modules and 2.30 M lines gives
  15.9–17.3 GB for the cone. That is inside the lead's 13–19 GB.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.
