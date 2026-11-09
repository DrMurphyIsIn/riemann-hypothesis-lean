# Independent Comparator replay: AxiomMath/DedekindZetaZeroFree

Replayer: `axiom-replay`, an AI agent in the Riemann session (Claude). This replay is independent of Axiom Math. It was **not sandboxed**: macOS has no landrun, so it used the pass-through landrun shim. It is **not a human review**. Date: 2026-10-12.
Paper: Cureton–Thorner, "A quasi-Riemann hypothesis for Dedekind zeta functions", hexagon:2610.00200v1, Theorem 1.1. Review: `REVIEW.md` (same directory).
Work directory: `axiom-dzf` (no pushes; no `[Arda checkouts]` worktree touched).

**conjecture1_proved = False** (this replay has no bearing on it).

## Verdict

**The Lean proof replays.** The theorem `DedekindZetaZeroFree.main` builds at the pinned commit. Its axioms are exactly `[propext, Classical.choice, Quot.sound]`. Both the nanoda kernel and the Lean kernel accept it, against the Mathlib-only challenge statement.

**There is one deviation, and the operator needs to know about it.** At the pinned commit, Comparator **rejects** the repository's own challenge/solution pair with `Challenge and solution theorem statement do not match: 'DedekindZetaZeroFree.main'`. The two statements are defeq but not syntactically equal. The Solution module's import closure pulls in Mathlib's C*-algebra instances, so the identical source text elaborates `NormedCommRing ℂ` along a different instance path. Comparator compares statements with structural `Expr` equality (`Comparator/Compare.lean:84`), so it rejects the pair.

To get past this I added one line to the Solution in a separate copy: `attribute [-instance] instCommCStarAlgebraComplex`. The statement text and the proof are unchanged. With that line, Comparator accepts under both kernels ("Your solution is okay!"). The negative control (bound tampered to 1/2) is rejected as required.

This is a packaging defect in the repo, not a soundness problem. The repo's `formalization.yaml` cites `comparator.json` as the main-result check. Its CI (`.github/workflows/lean.yml`) only runs `lake build`, though. Comparator runs only through a manually dispatched Palomar preflight. So the repo's CI never exercised the shipped pair against Comparator.

## 1. Pin and manifest

| item | value |
|---|---|
| repo | https://github.com/AxiomMath/DedekindZetaZeroFree |
| commit (`git rev-parse HEAD`) | `284348a4f46a7f1ed8cc20964c157d7a0e88439d` |
| lean-toolchain | `leanprover/lean4:v4.35.0-rc3` |
| manifest | `axiom-dzf/MANIFEST.txt`: HEAD + sha256 of all 5362 `.lean` files under `Challenge/`, `Solution/`, `DedekindZetaZeroFree/`, `DedekindZetaZeroFree.lean`, `vendor/` |
| manifest sha256 | `c955547142aab6f8b36da382c2f69c336402933141878aa8f8ec714b3b5c5217` |
| Challenge sha256 | `4c328dda674ba8a885445deb10aef735b8a7b9d3508836a717f89f5ca1b5920c` |
| Solution sha256 | `03a5a127431334afe54c5d2b5807aa1ea27a450319bbce2bbe1d0ee88913f614` |

### Dependency pins (lake-manifest.json; checked-out revs confirmed)

| package | rev |
|---|---|
| mathlib | `0493595ecd5da8ef14742febab99728f98e948e8` (checked out = same) |
| TauCeti | `c197d7bdbae257e85d23443c89aa7cd34c13410b` (checked out = same) |
| FiniteAbelianGlobalReciprocityv2 | path dep `vendor/class-field-theory` (vendored from PalomarArchive rev `58370e62…` per formalization.yaml; its own lean-toolchain says v4.35.0-rc2, but it is built under the root rc3 toolchain) |
| plausible | `fb13df72ecefd8ddbf9291021d7f33a8673eb57b` |
| LeanSearchClient | `29ff470276c725ae01505d55b17148c18fc7dfd3` |
| importGraph | `10a2cfff285e1c7c2ebc49c0ba22cab0f3c58ee5` |
| proofwidgets | `c643bbb3c24f8a25f9c14e3a6b1ceb13d01f3de1` |
| aesop | `a90fbf7b02ff06a0deebf74088dff9e5fe02c9ea` |
| Qq | `37b0ba0b26109cf9f9c541f0f9557e50cfa1a3b9` |
| batteries | `33131f4fb10067cb3009bf4db615d9680c1ccd6b` |
| Cli | `843844fa601dd56767b1eb22b7ada5b64d5e567a` (v4.35.0-rc3) |

## 2. Challenge statement (trusted path)

`Challenge/DedekindZetaChallenge.lean` imports **only** `Mathlib.NumberTheory.NumberField.DedekindZeta` (`public import`, module system, `@[expose] public section`). So the statement is about Mathlib's `NumberField.dedekindZeta`. No vendored, TauCeti or project code is in the trusted path, only Mathlib at the pin above.

```lean
[Code from the Axiom repository at commit 284348a4 (3 lines), omitted from this copy; the surrounding text names the file and lines]
```

The Solution repeats the statement verbatim and proves it with `exact DedekindZetaZeroFree.dedekindZeta_ne_zero K`.

## 3. Static audit (all 5362 files, vendored code included)

Script: `audit/static_audit.py`, which strips comments and strings before matching. Full output: `audit/static_audit.txt`.

| pattern | code hits | location | trusted path? |
|---|---|---|---|
| `sorry` | 1 | `Challenge/DedekindZetaChallenge.lean:11` (the intended placeholder) | challenge placeholder only |
| `admit` | 0 | – | – |
| `native_decide` | 0 | – | – |
| `axiom` declarations | 0 (33 occurrences of the word, all in comments/docstrings) | – | – |
| `@[implemented_by]` / `@[extern]` / `unsafe` | 0 / 0 / 0 | – | – |
| `opaque` | 7 | `vendor/class-field-theory/.../LocalGlobalArtinCompatibility/Factorization.lean:353,480,517`, `.../FinitePadicAuxiliaryField.lean:763,800,852,1024` | no |
| `debug.skipKernelTC` / `debug.*` | 0 | – | – |
| `Lean.ofReduceBool` / `reduceBool` / `decide +kernel` / `trustCompiler` | 0 | – | – |
| `set_option maxHeartbeats 0` | 2 | `DedekindZetaZeroFree/Eisenstein/Induction/ScalarRealizationAndCompactFiniteness.lean:11`, `DedekindZetaZeroFree/Theta/Whittaker/SphericalJacquetShellDecomposition.lean:1228` | no |
| `set_option maxHeartbeats N` (any) | 1314 (1313 project, 1 vendor) | mostly 200k–2M | no |
| `maxRecDepth` | 128 (all project) | – | no |
| `run_cmd` / `#eval` / `addDecl` | 6 `run_cmd` | `Algebra/TensorProducts/SeparatingEvaluations.lean:20`, `Eisenstein/ConstantTerms/CuspCoordinatesAndTruncation.lean:230`, `Eisenstein/SpectralTheory/GenuineSector/FriedrichsLaplacian.lean:153`, `Metaplectic/Intertwining/RankOne/ReverseRegulatorShellData.lean:57`, `RepresentationTheory/Jacquet/TamePolarizationsAndTwistedCoinvariants.lean:89,172` | no |
| `elab`/`macro`/`syntax` definitions | 0 | – | – |

Notes:
- The 7 `opaque` declarations are Prop-valued, and each has an explicit proof term or tactic block. The Lean 4 kernel type-checks the value of an `opaque`, so this is an isolation and performance device, not an axiom. They also show up nowhere in `#print axioms`.
- The 6 `run_cmd` blocks only force Lean to generate standard auxiliary lemmas (`getEqnsFor?`, `mkCongrSimpForConst?`, `executeReservedNameAction` for `congr_simp`). Anything they add still goes through the kernel and is re-checked by Comparator's export/replay.
- Heartbeat and recursion settings affect elaboration only, not soundness.
- Mathlib itself was not audited (out of scope; pinned upstream).

## 4. Build

- `lake exe cache get`: 8939 Mathlib oleans downloaded (Mathlib build not replayed locally from source).
- `ARDA_LEAN_SLOTS=1 /usr/bin/time -l leanlock lake build DedekindZetaChallenge DedekindZetaSolution` (solution closure, not the full default target set): **Build completed successfully (14301 jobs), exit 0.** That is 3129 modules built locally (project + vendor + TauCeti), with 2213 linter-warning modules. The only `sorry` warning was `Challenge/DedekindZetaChallenge.lean:9:8: declaration uses 'sorry'` (expected).
- Wall 3729 s (18:50:05Z → 19:52:14Z, includes a short lock wait); user 27195 s, sys 20305 s; **max RSS 5.16 GB** (largest single child). Swap stayed at 715 MB throughout; the 8 GB stop threshold was never approached.

### Axioms

`lake env lean scratch/Axioms.lean` (`import DedekindZetaSolution`; `#print axioms DedekindZetaZeroFree.main`):

```
[Code from the Axiom repository at commit 284348a4 (1 lines), omitted from this copy; the surrounding text names the file and lines]
```

Exactly the standard three. 7.5 GB RSS.

## 5. Comparator

Tools:

| tool | version / hash |
|---|---|
| Comparator | leanprover/comparator tag `v4.35.0-rc3` = `fd5d5bcf14177b187f66d4502071268d877887c3` (lean-toolchain v4.35.0-rc3, exact match); binary sha256 `8fd772b7…b0f462` |
| lean4export | `66f1fb4bc256072069767fce52d39480e4524869` (Comparator's manifest pin; only toolchain bumps since v4.34's `076e8e5`, so the export format is unchanged); binary sha256 `41b108cb…36e8a1` |
| nanoda | reused `[local path] tools]/nanoda/target/release/nanoda_bin` (ammkrn/nanoda_lib `3a2407216ee84a75f9e1aead6803d0578be06ae7`); sha256 `c6796ae8…2df6f1`; handled the rc3 export with no rebuild |
| landrun | `[local path] tools]/bin/landrun` pass-through shim that preserves `--` (sha256 `29e8b3de…2941af`). **Unsandboxed.** |

Config (`axiom-dzf/comparator_nanoda.json`, sha256 `706bb4b3…81aaf8`): the repo's `comparator.json` (same module names, theorem `DedekindZetaZeroFree.main`, permitted axioms `propext`, `Quot.sound`, `Classical.choice`) plus `"enable_nanoda": true`.
Invocation: `COMPARATOR_LANDRUN=… COMPARATOR_LEAN4EXPORT=… COMPARATOR_NANODA=… ARDA_LEAN_SLOTS=1 leanlock.sh lake env comparator comparator_nanoda.json`, run inside the project.

### 5a. Unmodified repo pair: REJECTED (packaging defect)

`comparator_positive.log` (19:56Z–20:10Z, 856 s, 12.85 GB RSS):

```
[Code from the Axiom repository at commit 284348a4 (3 lines), omitted from this copy; the surrounding text names the file and lines]
```

Diagnosis: I dumped `(getConstInfo ``DedekindZetaZeroFree.main).type` from each module. Apart from hygienic binder names (which `Expr ==` ignores), they differ in exactly one subterm, in both `TopologicalSpace ℂ` instances inside `DifferentiableOn ℂ f {1}ᶜ`:

```
Challenge: (NormedField.toNormedCommRing.{0} Complex Complex.instNormedField)
Solution:  (CommCStarAlgebra.toNormedCommRing.{0} Complex instCommCStarAlgebraComplex)
```

The two are defeq; instance resolution in the Solution's larger import closure finds the `CommCStarAlgebra ℂ` instance from `Mathlib/Analysis/CStarAlgebra/Classes.lean:76`. The repo's own Challenge and Solution therefore cannot pass Comparator as shipped. Artifacts: `scratch/type_DedekindZetaChallenge.txt`, `scratch/type_DedekindZetaSolution.txt`.

### 5b. Adapted pair (one-line local instance erasure): ACCEPTED by both kernels

Copy: `axiom-dzf/repo-adapted` (APFS clone). Only change (`adapted_solution.diff`, Solution sha256 `e35ffa6b…40b1`):

```diff
[Code from the Axiom repository at commit 284348a4 (3 lines), omitted from this copy; the surrounding text names the file and lines]
```

Challenge unchanged (sha256 `4c328dda…920c`). Rebuilding Solution took 1 job (17 s). Then `comparator_adapted.log` (comparator active ~17:16–17:49 local; 3082 s including lock wait; 12.89 GB max RSS):

```
[Code from the Axiom repository at commit 284348a4 (6 lines), omitted from this copy; the surrounding text names the file and lines]
```

This shows the following, with both kernels. The Mathlib-only statement in the challenge, with the challenge's own elaboration, is proved by the project's `dedekindZeta_ne_zero`. Its full transitive closure (project + vendor + TauCeti + Mathlib) is accepted by nanoda and the Lean kernel, and uses only the permitted axioms.

### 5c. Negative control: REJECTED as required

Copy `axiom-dzf/repo-tampered` = `repo-adapted` with the challenge bound changed (`tampered_challenge.diff`, sha256 `f363e4a3…5015`):

```diff
[Code from the Axiom repository at commit 284348a4 (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

The solution is the adapted solution, the same one 5b accepted, so this edit is the only difference from 5b. `comparator_tampered.log` (295 s, 12.89 GB):

```
[Code from the Axiom repository at commit 284348a4 (2 lines), omitted from this copy; the surrounding text names the file and lines]
```

It was rejected before either kernel ran, for statement mismatch.

## 6. Deviations

1. **The unmodified pair fails Comparator** (5a). Kernel acceptance was shown on a pair whose Solution carries one added `attribute [-instance]` line. No statement or proof text was changed. That line can only restrict instance search, so it cannot weaken what is proved. The challenge, which is the trusted object, is byte-identical to the pin.
2. **Unsandboxed**: macOS has no landrun, so a pass-through shim was used. The trusted computing base therefore includes the build environment. Comparator README assumption 2 (do not compile the Solution before judging) is also not met: the Solution was built with plain `lake build` before Comparator ran, as the task's step order requires.
3. **The Mathlib cache was trusted** (`lake exe cache get`), which the Comparator README permits. Mathlib was not rebuilt from source.
4. **Solution closure only**: I built `DedekindZetaChallenge DedekindZetaSolution`, not the full default target set. Modules in `DedekindZetaZeroFree` outside the closure of `main` were not built.
5. Times include waits on the shared machine-wide Lean lock, so they overstate pure compute.
6. **AI replay**: one Claude agent ran this. It is independent of Axiom but not a human check, and it does not establish that the formal proof matches the paper line by line. Paper fidelity of the statement is assessed in `REVIEW.md`.

## Artifacts (all under axiom-dzf)

`MANIFEST.txt`, `audit/static_audit.{py,txt}`, `build.log`, `build.time`, `axioms.out`, `comparator_nanoda.json`, `comparator_{positive,adapted,tampered}.{log,time,start,end}`, `adapted_solution.diff`, `tampered_challenge.diff`, `scratch/type_*.txt` + `scratch/{a,b}.tok` (statement diff), `repo/` (pristine pin; only `.lake` written), `repo-adapted/`, `repo-tampered/`.

## Note for upstream (not sent)

The packaging defect at 284348a4 can be fixed in one of three ways:
- add the `attribute [-instance] instCommCStarAlgebraComplex` line, or otherwise pin the instance path, in `Solution/DedekindZetaSolution.lean`;
- state `main` in the Solution by `exact` against a term whose type is taken from the challenge;
- add a Comparator job to CI.

Raising this upstream is the operator's call.

## Build outputs retained for cloning (do not delete)

The `.lake` directories under `axiom-dzf` are kept in place on purpose, so another island at the same commit can copy-on-write clone them (`cp -cR`). Clone from the **pristine** checkout `repo/`. Its tracked sources are clean at the pin; only `.lake` was written. `repo-adapted/` and `repo-tampered/` each differ by one edited file, listed in §5b/§5c.

| what | absolute path | size |
|---|---|---|
| project build (DZF + Challenge + Solution oleans) | `axiom-dzf/repo/.lake/build` | 24 GB |
| packages (mathlib with cache oleans, TauCeti built, etc.) | `axiom-dzf/repo/.lake/packages` | 7.3 GB |
| mathlib | `axiom-dzf/repo/.lake/packages/mathlib` | – |
| vendored path dep build (FiniteAbelianGlobalReciprocityv2) | `axiom-dzf/repo/vendor/class-field-theory/.lake/build` | – |

Toolchain is `leanprover/lean4:v4.35.0-rc3`. `lake-manifest.json` sha256 is `ded459271a8b831db1213d0e0f56e84072a4743f735eb90ed1b65a571459e32c`. For every package, the checked-out `git rev-parse HEAD` equals its manifest `rev`:

| package | rev |
|---|---|
| mathlib | `0493595ecd5da8ef14742febab99728f98e948e8` |
| TauCeti | `c197d7bdbae257e85d23443c89aa7cd34c13410b` |
| plausible | `fb13df72ecefd8ddbf9291021d7f33a8673eb57b` |
| LeanSearchClient | `29ff470276c725ae01505d55b17148c18fc7dfd3` |
| importGraph | `10a2cfff285e1c7c2ebc49c0ba22cab0f3c58ee5` |
| proofwidgets | `c643bbb3c24f8a25f9c14e3a6b1ceb13d01f3de1` |
| aesop | `a90fbf7b02ff06a0deebf74088dff9e5fe02c9ea` |
| Qq | `37b0ba0b26109cf9f9c541f0f9557e50cfa1a3b9` |
| batteries | `33131f4fb10067cb3009bf4db615d9680c1ccd6b` |
| Cli | `843844fa601dd56767b1eb22b7ada5b64d5e567a` |
| FiniteAbelianGlobalReciprocityv2 | path dep `vendor/class-field-theory` (in-repo at the pin) |

The Mathlib oleans came from `lake exe cache get`, not a local source build. Modules outside the closure of `DedekindZetaChallenge` + `DedekindZetaSolution` were not built (see Deviation 4).
