# bb: read-only pre-audit of island zeta-zeros-v2 (AxiomMath/ZetaZerosV2 @1d7edeb4), before any run

*AI review by bb, NOT an operator read-back.* 2026-10-31.

**What bb did.** It cloned the public repositories into its scratch directory and *read* them, with no build and no `lake`, and used the
GitHub API. **Nothing was run.** The run itself waits on the lead's go and the user's direct approval to the runner.

## Verdict

Safe to replay, with **one route constraint**: Lean v4.34.0-rc2 has no built-in `lake comparator`/`--paranoid` (§5). The source
and dependency provenance are clean. The "possible sorryAx" does not appear in the statically scanned closure, but Comparator's
axiom check is the decisive test.

## 1. The island

- **Commit:** HEAD = 1d7edeb4e67096f9da1b37cd4b763e8b73886655 (Kenny Lau, 2026-10-03, "feat: make main theorem
  unconditional (#2)"). 105 tracked files, 28,382 .lean lines.
- **lean-toolchain:** leanprover/lean4:v4.34.0-rc2.
- **lakefile.toml** (241b8c8a): TOML, so no configuration code. lake-manifest.json is 9ddd8238.
- **Challenge/Basic.lean:**
  - md5 fe4fcd4c; sha256 dc3cc10e3fb36af0c966a5de73e1ac37ff379825a627807f973920b396fda0b7;
  - it imports **Mathlib only** (6 modules), so the trusted statements do not depend on the PNT+ fork;
  - it has 12 `theorem`s with 12 `sorry` stubs: prop_simple_real_lower, prop_distinct_lower, prop_simple_plus_real_lower,
    prop_simple_or_real_lower, thm_simple, thm_distinct, thm_average, thm_simple_or_critical, and the four `_numeric` variants.
  - Its definitions (nontrivialZeros, zeroMultiplicity = analyticOrderNatAt riemannZeta, zeroCount, …, fourierC, IsAdmissible,
    testKernel, …) are part of the trusted statement.
- **Axiom's Comparator/comparator.json:** exactly those 12 `ZetaZeros.Challenge.*` names; permitted axioms propext, Quot.sound
  and Classical.choice; `enable_nanoda: true`. Our config can be content-identical, as for riemann-jensen.
- **Static scan of the non-challenge sources:**
  - 0 `sorry` / `admit` / `sorryAx`;
  - no axiom, unsafe, extern, implemented_by, native_decide, ofReduceBool, #eval, run_cmd, IO or addDecl;
  - one meta file, ZetaZeros/Meta/Attr.lean (`public meta import Lean`). It registers the `zz_tag` ParametricAttribute (a
    string label, like `@[stacks]`) with an `initialize`. That is benign: it runs at import and does no IO.

## 2. Dependencies (manifest 9ddd8238; all git, **no path packages**)

| Package | Source | Rev | Config | Check |
|---|---|---|---|---|
| mathlib | leanprover-community | 85e3a25e | lakefile.lean | = the mathlib4 tag **v4.34.0-rc2** (GitHub API) |
| PrimeNumberTheoremAnd | **AxiomMath**/PrimeNumberTheoremAnd | c19697c7 | lakefile.toml | §3 |
| plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries | leanprover-community | | | equal to mathlib's own manifest at 85e3a25e |
| Cli | leanprover/lean4-cli | | | equal to mathlib's own manifest at 85e3a25e |
| checkdecls | PatrickMassot/checkdecls | 3d425859 | **lakefile.lean** | equal to PNT+'s manifest; read below |
| LeanArchitect | hanwenzhu/LeanArchitect | d9013cc0 | **lakefile.lean** | equal to PNT+'s manifest; read below |

**The two third-party lakefile.lean files,** read in full at their pinned revisions:
- they declare only targets (lean_lib, lean_exe), blueprint facets, and a `blueprintConvert` script;
- there is no top-level IO and no `initialize`;
- the facets and the script run only if invoked explicitly.

So evaluating these configurations, as any host-side `lake` call on the island tree would, runs no code with side effects.

## 3. The PNT+ fork (AxiomMath/PrimeNumberTheoremAnd)

- **It is not a GitHub fork** (`fork: false`). Upstream AlexKontorovich/PrimeNumberTheoremAnd has no v4.34.0-rc2 tag. AxiomMath's
  annotated tag v4.34.0-rc2 (c28ad12e, 2026-09-22, "Release v4.34.0-rc2") dereferences to **c19697c7**, which equals the
  manifest.
- **Its lakefile.toml** is TOML. It requires LeanArchitect, checkdecls, and mathlib v4.34.0-rc2 (the same 85e3a25e).
- **The closure.** The 12 PNT+ modules the island imports have an import closure of **85 modules** (34,890 lines). Its external
  roots are Mathlib, Batteries and Architect (LeanArchitect, imported by 12 of the 85).
- **Static scan of that closure:**
  - `sorry`: 1 grep hit, inside a **commented-out** lemma (PerronFormula.lean l. 376, `--   sorry`), so **0 real**;
  - `admit` / `sorryAx`: 0;
  - `axiom`: 2 grep hits (`axiom qc`, `axiom hqc`), both **inside a docstring's example block** in Tactic/AdditiveCombination.lean,
    so 0 real;
  - no IO, unsafe, extern, implemented_by, native_decide, ofReduceBool, #eval, run_cmd or addDecl;
  - custom tactics (e.g. additive_combination via `elab_rules`) and LeanArchitect's `@[blueprint …]` attributes elaborate inside
    the sandbox.
- **The "possible sorryAx"** is therefore not present in the statically scanned closure. The decisive check is still
  Comparator's axiom check on the export, plus nanoda with `unpermitted_axiom_hard_error` on the standalone path.

## 4. Toolchain

lean-4.34.0-rc2-linux.zip: 904,320,855 B, sha256 6556f597afc0509a6a3f70330ee59d07c32f3b1ea584409840d6f2a6f0388b4b (published
2026-08-21; bb, GitHub API). Do the file-for-file pristine check against it, as for v4.35.0.

## 5. Route constraint, and the recommended run spec

**v4.34.0-rc2's Lake has no `comparator` subcommand and no `--paranoid`.** Lake/CLI/Main.lean at v4.34.0-rc2 mentions neither;
v4.35.0-rc3 and v4.35.0 do. So the riemann-jensen "primary" route does not exist for this island.

**Recommended run spec** (the Telperion-spec shape, as rj_spec):
- standalone comparator **v4.34.0-rc2** tag, lean4export **v4.34.0-rc2** tag (both exist), nanoda_lib **37cb87b7** (NANODA_REV)
  built with `--locked`;
- COMPARATOR_LANDRUN = landrun-bwrap.sh **13a13e8b** (cap-drop);
- our config, content-identical to Axiom's (12 names, 3 axioms, enable_nanoda true);
- a fresh `git archive 1d7edeb4` directory;
- every lake call sandboxed (deps and `cache get` with network; builds without), and no host lake call (LEAN_PATH from a sandboxed
  `lake env`);
- first log line `ISLAND-HEADER island=zeta-zeros-v2 commit=1d7edeb4e67096f9da1b37cd4b763e8b73886655
  challenge_sha256=dc3cc10e3fb36af0c966a5de73e1ac37ff379825a627807f973920b396fda0b7`;
- one must-reject tamper of a challenge statement, preferably a weakening as for riemann-jensen;
- a fresh-dir check of the challenge closure against a freshly downloaded Mathlib cache;
- the toolchain pristine check against §4;
- the logs as a byte-exact bundle.

**Optional extra kernels.** A paranoid-equivalent set would need a separate standalone run with `external_kernels` (nanoda then
registered in the list, so not enable_nanoda), using checkers that read v4.34.0-rc2 exports. For example, the pristine v4.35.0
release's leanchecker-paranoid, con-leche and con-ron, cross-version, as Λ_χ did with rc3. Whether that's wanted is the lead's
call.
