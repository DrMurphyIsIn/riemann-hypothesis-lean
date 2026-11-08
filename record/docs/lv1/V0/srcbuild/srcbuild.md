# V0c: from-source Mathlib rebuild and Comparator rerun of zeta-density-39-over-17-lean at ee2a8a32

Track V0c of round LV-1 (lead: [session id]). Written 2026-10-18 by the V0c agent
(an AI; this is AI work, not an operator read-back). Unreviewed until bb records it.
conjecture1_proved = False. Nothing here is progress on RH: a zero-density bound is not N(sigma, T) = 0
(CORE's (W)). Everything below is phrased about the artefact at the pinned commit, never about its author.
Governance (PLAN.md Addendum 1, section D): no contact, no issues/PRs/comments/stars/forks, nothing public;
the repository is AGPL-3.0-only for new material, so no code from it was copied outside lv1/V0/.

Purpose. V0b (lv1/V0/build/verify.md) verified the 39/17 theorem with Mathlib's prebuilt oleans
taken from cache.mathlib.org (`lake exe cache get`, 8915 files). This track removes that download from the
trust base: Mathlib and every other dependency are rebuilt FROM SOURCE at the pinned revisions, the repository
is rebuilt against them, and V0b's Comparator + nanoda runs on the blind challenges are repeated. Nothing under
lv1/V0/build/ was modified (the sandbox used here denies writes there; section 2).

Labels. PROVED = kernel-checked here. COMPUTED = produced by a tool run here (hashes, timings, build output).
CITED-READ = read in a file at a stated path. Nothing in this memo is FROM MEMORY.

Revision history. v1 (509f9097): sections 0-8. v2 (5c85106f): section 9 added; pre-edit copy out/srcbuild_pre_v2.md.
v3 (this file): bb's binding wording item V0c-B1 and the non-blocking wording points of REVIEW_V0c.md (0bf720b7)
applied, no rerun: download inventory 8915 = 8537 + 186 via cache.mathlib.org + 192 batteries via a Reservoir barrel
(5, 8); Reservoir out of the trust base via bb's tool rebuild (8); --no-cache scope (1.2); 5/4 wrapped children (6.2);
bridge build's 229 local Replayed lines (6.1); package-lock.json.hash side effect and the 4-minute gap (9 Q3).
Pre-edit copy of v2 as reviewed: out/srcbuild_pre_v3.md (md5 5c85106f; the name _pre_v2 was already taken by the
copy made before section 9).

## 0. Outcome in one paragraph

OUTCOMES MATCH V0b, with the Mathlib cache removed from the trust base. Mathlib 065356127b1d and its seven
built dependencies were compiled from git-fetched source by Lean v4.35.0-rc2 in a network-denied sandbox with every
Lake and Mathlib cache mechanism disabled and checked (8930 jobs, 23 min); the repository at ee2a8a32 was then built
against that tree (9762 jobs, 826 modules, 0 errors, the same four `sorry` stubs in its own Challenge.lean); V0b's
bridge projects were rebuilt on it unchanged; and leanprover/comparator v4.35.0-rc2 with the Lean kernel AND nanoda
accepted both blind challenges (blind 1 = the 39/17 bound, two variants; blind 2 = the DH lemma on (3/4, 1), two
variants) against our bridges, standard axioms only, while rejecting both tampered challenges. The olean-independent
facts (`#check` with and without pp.explicit, `#print axioms` on global_density_uniform, zeta_density_bound and
middle_range_large_values) are identical on the cached and the from-source trees. Beyond what was asked: every one
of the 8537 Mathlib oleans, the 378 dependency oleans and the 826 project oleans produced here is byte-identical to
the corresponding file in V0b's cache-based tree, so the two tracks' kernels replayed the same bytes. One correction
to the lead's reading: no npm fetch happened (4.1); the only network traffic was the nine git fetches. What this
does NOT change: V0b's statement-fidelity reading and its flag on the two over-strong sigma > 3/4 lemmas stand as
written; the mathematics is kernel-checked, not refereed; nothing here is progress on RH.

## 1. Fresh copies and pins (task item 1)

Work directory lv1/V0/srcbuild/ (created empty by this track). Contents: repo/ (the repository and,
under repo/lean/.lake/packages/, the nine dependencies), bridge/ (copies of V0b's bridge projects), scratch/
(probe files), logs/ (every log named below), bin/landrun-sbx, sandbox.sb, sandbox_net.sb, env.sh,
fetch_deps.sh, build_pw_js.sh, build_all.sh, run_step3.sh, run_comparator.sh, out/, lakecache/ and mathlibcache/
(both empty, see 1.2). (npm_config_cache pointed at srcbuild/npmcache, which was never created because npm never ran, 4.1.)

### 1.1 The repository [COMPUTED, logs/repo_clone.log]

    git clone lv1/L0/ext/zeta-density-39-over-17-lean repo
    git -C repo checkout ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0
    HEAD = ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0  (2026-10-09, "Declare author-approved relationship for hosted preflight")
    git status --short | wc -l -> 0 (clean)
    tree hash f6e2e307d2f0ece678c6c427cdb1ee98e2149a1a = V0b's repo/ tree hash (same content, independently checked out)
    shasum -a 256 -c SHA256SUMS: 899 entries, 0 non-OK lines
    .olean files in repo/: 0;  .lake directories: 0   (a fresh clone has no build products)
    md5: lakefile.toml fbc4c376, lake-manifest.json 96ce36ec, lean-toolchain 1a78339d (leanprover/lean4:v4.35.0-rc2),
         Challenge.lean dbdb0a08, Solution.lean 3fc1f1e8  -- all equal to the values in verify.md section 1

L0's clone and V0b's copy both report HEAD ee2a8a32 (logged). The lakefile/manifest audit of verify.md 1.1
applies verbatim (same bytes); it is not repeated here.

### 1.2 Dependencies, git only, no cache [COMPUTED, logs/fetch_deps.log]

fetch_deps.sh was generated from repo/lean/lake-manifest.json by a 20-line Python script (all nine entries
have type "git"); for each: `git init; git remote add origin <url>; git fetch --depth 1 origin <rev>;
git checkout FETCH_HEAD`, then `git rev-parse HEAD` is compared with the manifest rev and `git status --short`
counted. All nine print `OK dirty=0`:

    mathlib           065356127b1dc0016f66b7283ce0ce2c4055aa55   lean-toolchain v4.35.0-rc2
    plausible         e50948299c4dc4a4c21b1c34b6a6a4fddc19f912
    LeanSearchClient  95e037bfdc31d3916ac615446847fb01960e2719
    importGraph       10930f8138f0462dbd744a91fc03a16fae0e046f
    proofwidgets      4c70ac059693669e5756e32a7a94b57ee1e99dc5
    aesop             75d936c7af167cc93fac0d31237682fc2204591d
    Qq                786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334
    batteries         ed9b316aabe389fec1ef43c3326ab48c7e59be42
    Cli               2842b9871b04862f944c032e34052cb9448ccb71

After the fetch: `find repo -name '*.olean' | wc -l` = 0; repo/ is 181 MB of sources. `lake exe cache get`
was never run anywhere under srcbuild/, and no file was copied from [local path] or from V0b's tree
except the bridge SOURCE files listed in section 3 (plain .lean/.json/.toml text, no build products).

How the three caches are excluded, each by a mechanism that is checked rather than assumed:

1. Mathlib's cache tool (`lake exe cache`). It reads MATHLIB_CACHE_DIR, else XDG_CACHE_HOME, else
   [local path] (Cache/IO.lean:57-70 at the pin, CITED-READ). It is a separate executable that only runs
   when invoked; it is not invoked. Belt and braces: env.sh sets MATHLIB_CACHE_DIR=srcbuild/mathlibcache (empty
   directory), and the sandbox denies writes to [local path] (self-test line 2, section 2).
2. Lake's own cache (new in Lake 5.0 / Lean 4.35: `lake cache`, `--no-cache`, LAKE_CACHE_DIR). Read from the
   toolchain's Lake source ([local path],
   CITED-READ): LAKE_CACHE_DIR set-but-empty means "system cache disabled" (:47-48); LAKE_NO_CACHE parsed as a
   bool (:176); LAKE_ARTIFACT_CACHE and LAKE_RESTORE_ARTIFACTS likewise (:177-178). env.sh sets
   LAKE_CACHE_DIR= (empty), LAKE_NO_CACHE=true, LAKE_ARTIFACT_CACHE=false, LAKE_RESTORE_ARTIFACTS=false, and every
   `lake build` issued by this track's scripts passes --no-cache. (Comparator's internal `lake build` children and the
   `lake env lean` probe runs do not carry the flag; they inherit env.sh's variables because run_comparator.sh and the
   probe commands source env.sh, run network-denied, and operate on already-built trees.) Independently of the settings, the default LAKE_CACHE_DIR
   ([local path]) does not exist on this machine (COMPUTED:
   `ls` fails), and [local path] does not exist, so there was nothing to consult.
3. Reservoir / GitHub release downloads by lake (`--try-cache`, proofwidgets' release fetch). Network is denied
   by the sandbox for every lake command on the Lean sources (section 2).

### 1.3 Toolchain and tools

Lean toolchain leanprover/lean4:v4.35.0-rc2 already installed by V0b (`lean --version` inside the sandbox:
4.35.0-rc2, commit 11acb17ec6b07a8f9e9173e6845197929540936b; Lake 5.0.0-src+11acb17). Comparator, lean4export
and nanoda are V0b's binaries, used read-only [COMPUTED, logs/tool_hashes.txt, all equal to verify.md section 3]:

    comparator   sha256 39bf35f5c5ac70c72360a383637a6e4fb604a07529b3dc41026a2c678bfebe59  (git 32bd61da = tag v4.35.0-rc2)
    lean4export  sha256 3898472f1581ae8f2983d51d35a047a19a002eadb53ab7d7a7c481f28b49b9f5  (git 6cea9778)
    nanoda_bin   sha256 c6796ae8154083ffded75ecc14dc8ba9a5df7558ae64ba47ad50be48ca2df6f1  (nanoda_lib 3a240721)

## 2. The sandbox

Two macOS sandbox-exec profiles, both confining writes to srcbuild/ and [temp dir] (TMPDIR), /dev/null,
/dev/tty*, /dev/fd/*:

    sandbox.sb      (md5 1da6c0b9)  additionally (deny network*)     -- used for EVERY lake/lean command on Lean sources
    sandbox_net.sb  (md5 fdf729ff)  network allowed                   -- used ONCE, for the npm step of section 4.1

bin/landrun-sbx (md5 b7ad66cf) is V0b's shim with three edits (diff in the shell log of this memo's commands):
profile path -> srcbuild/sandbox.sb, TMPDIR -> [temp dir], comment. It preserves `--` for lean4export.

Self-test, before any lake command [COMPUTED, logs/sandbox_selftest.log, 18:19:08 UTC]:

    curl https://github.com      -> (6) Could not resolve host, exit 6      curl http://1.1.1.1 -> (7) Failed to connect, exit 7
    control outside the sandbox  -> http 200
    write denied ("Operation not permitted", file absent afterwards) at: ~, [local path], lv1/V0/build,
      L0's clone, [scratch directory] /private/tmp, [local path], and the default DARWIN_USER_TEMP_DIR
    write allowed: srcbuild/sandbox_probe_ok ("ok"), [temp dir] ("ok")
    sandbox_net.sb: curl https://registry.npmjs.org/ -> http 200; write to ~ denied
    lake --version / lean --version run inside the profile; landrun-sbx passes --env, keeps `-- b`, curl inside exits 6

The write denial on lv1/V0/build is what makes "V0b's tree was not modified" a checked fact rather than
a promise: every sandboxed command of this track ran under one of these two profiles.

Caveat as in verify.md: sandbox-exec is deprecated-but-functional Apple tooling, not landrun; the shell is root
(`id -u` = 0). The decisive guarantee is the kernel replay (Lean kernel + nanoda), as Comparator's README says.

## 3. Bridge projects copied [COMPUTED, logs/bridge_copy_md5.txt, 18:22:58 UTC]

From lv1/V0/build/bridge/ into srcbuild/bridge/: the thirteen source/config files (no .lake/). md5s
all equal to V0b's: BlindChallenge.lean 4cab7cec (= lv1/V0/blind/BlindChallenge.lean), BlindChallengeTampered.lean
4b110d87, BridgeSolution.lean 9e244e88, BlindChallengeDH.lean 67c8df9d (= lv1/V0/blind2/BlindChallengeDH.lean),
BlindChallengeDHTampered.lean b838a031, BridgeSolutionDH.lean 605e32ea, cfg_blind.json 40cf35f6,
cfg_blind_tampered.json 01f51854, cfg_dh.json fe2573eb, cfg_dh_tampered.json acb87990, lakefile.toml 7a505431,
lake-manifest.json 2664cf3d, lean-toolchain 1a78339d. The lakefile's `packagesDir = "../repo/lean/.lake/packages"`
and `[[require]] name = "math_collab" path = "../repo/lean"` are relative, so with bridge/ beside repo/ under
srcbuild/ they resolve to the from-source tree without any edit (checked: `ls -d srcbuild/bridge/../repo/lean`).
(The blind2 bridge was copied while V0b's own blind2 Comparator run was still in flight; its md5 is re-checked
against V0b's file before section 6.)

## 4. The build (task item 2)

### 4.1 ProofWidgets' JS bundle: no npm fetch happened [COMPUTED, logs/pw_js_build.log]

Mathlib requires proofwidgets `with errorOnBuild = "ProofWidgets failed to reuse pre-built JS code..."` (its
lakefile.lean, CITED-READ), i.e. when ProofWidgets is a dependency, lake refuses to run npm and expects the
bundle to be present. In V0b's tree the bundle came with the Mathlib cache. To find out whether a from-source build
would need npm, I first ran, as the single step allowed network, from repo/lean/.lake/packages/proofwidgets
(where proofwidgets is the root package, so errorOnBuild is unset):

    ARDA_LEAN_SLOTS=1 leanlock.sh /usr/bin/time -l sandbox-exec -f sandbox_net.sb lake build --no-cache -v widgetJsAll
    (network allowed, writes confined; npm_config_cache=srcbuild/npmcache)   18:21:55 UTC, queued ~14 min on leanlock

Result: `[5/6] Replayed proofwidgets/widgetPackageLock`, `[6/6] Replayed proofwidgets/widgetJsAll`. "Replayed"
is Lake's word for "up to date; printing the stored log": the `trace:` lines that follow ("[third-party build path]>
npm clean-install ... added 363 packages ...") are the stored log of the maintainer's build, replayed from
widget/js/lake.trace, NOT an npm run here. Checked three ways: (i) `git ls-files widget/js` lists 24 files
including lake.trace, and widget/package-lock.json.trace is tracked too, i.e. ProofWidgets at 4c70ac05 ships its
built bundle in git; all have mtime 18:20:30 UTC = the git checkout, and `git status` is clean; (ii) widget/node_modules
does not exist and srcbuild/npmcache was never created (npm writes its cache on any install); (iii) the 24 bundle
files are byte-identical (`cmp`) to the cache-supplied copies in V0b's tree. So the lead's reading "npm fetched
packages" is corrected: nothing was fetched from registry.npmjs.org; the lockfile (sha256 3850e21b0823d6200db6da336ce1bd17a463db97ce314585ae47ed81a7327a7d,
387 `resolved` entries all at https://registry.npmjs.org) was not acted on. The only network traffic of this track
is the nine `git fetch` calls of 1.2 (the repository clone is local). The one artefact of this step is
proofwidgets/.lake/config/0/lakefile.olean (Lake's elaborated lakefile, the "oleans before: 1" in build_all.log).

### 4.2 Stage 1, Mathlib from source [COMPUTED, logs/build_all.log lines 1-8955]

build_all.sh, from repo/lean, env.sh in force (LAKE_CACHE_DIR= LAKE_NO_CACHE=true LAKE_ARTIFACT_CACHE=false
LAKE_RESTORE_ARTIFACTS=false MATHLIB_CACHE_DIR=srcbuild/mathlibcache TMPDIR=[temp dir] LEAN_NUM_THREADS=16),
guards passed (78 GB free, 1.5 GB swap):

    ARDA_LEAN_SLOTS=1 leanlock.sh /usr/bin/time -l sandbox-exec -f sandbox.sb lake build --no-cache @mathlib/Mathlib

    START 18:40:56 UTC   END 19:04:13 UTC      Build completed successfully (8930 jobs).   EXIT=0
    1396.55 real  18596.37 user  13592.87 sys  (wall 23 min 17 s)
    maximum resident set size 2 828 058 624 (2.83 GB, largest child)   peak memory footprint 453 913 872
    Mathlib .olean files produced: 8537;  .lake/packages/mathlib/.lake = 13 GB;  free disk after 65 GB; swap 1.5 GB

(A first launch at 18:39:12 failed in 0.03 s with "unknown short option '-j'": Lake 5.0 has no -j; the log is kept
as logs/build_all_attempt1_badflag.log, nothing was built. Concurrency was then bounded with LEAN_NUM_THREADS=16,
which the Lean runtime reads (the string is in libleanshared.dylib); the monitor saw 15 concurrent `lean` workers
at 18:42, 18:52 and 19:02 and swap flat at 1517 MB throughout.) The 8930 jobs are Mathlib's 8537 modules plus the
dependencies batteries (192), aesop (132), Qq (14), proofwidgets (13), plausible (13), importGraph (10),
LeanSearchClient (4) and their facets; every one printed `Built`, none `Replayed`, none fetched: `grep -c Replayed`
= 0 over the whole log, no "download" line, 0 `error:` lines. Network was denied for the whole stage.

### 4.3 Stage 2, the repository against the from-source tree [COMPUTED, logs/build_all.log lines 8956-11081]

    ARDA_LEAN_SLOTS=1 leanlock.sh /usr/bin/time -l sandbox-exec -f sandbox.sb lake build --no-cache \
        MathCollab GuthMaynard WeylPort Solution VerificationStatements Challenge     (V0b's six targets)

    START 19:04:15 UTC   END 19:10:33 UTC      Build completed successfully (9762 jobs).   EXIT=0
    378.63 real  3169.91 user  2199.28 sys     (wall 6 min 19 s;  V0b: 9762 jobs, 407.86 s)
    maximum resident set size 4 932 567 040 (4.93 GB; V0b: 4 931 403 776)
    project .olean files: 826 (= V0b's 826 = VERIFICATION.json project_modules);  repo/lean/.lake total 17 GB
    free disk after 62 GB; swap 1.5 GB

Warnings: the same deprecated-import warnings in the vendored NativeSource files as V0b saw, and exactly four
`declaration uses sorry`, at Challenge.lean:36, :42, :49, :57 (the repository's own challenge stubs; V0b: the same
four). 0 `error:` lines. The whole log has 9741 `Built` lines and 0 `Replayed`.

## 5. Cross-tree comparison of build products [COMPUTED, logs/olean_compare.log, logs/olean_compare_deps_project.log]

Byte comparison (`cmp`) of every .olean under srcbuild/ with the file of the same path under V0b's build/:

    mathlib        8537 from-source oleans: 8537 identical, 0 differing.  The cached tree has 18 more: Cache/*.olean
                   (Mathlib's cache tool, built by V0b's `lake exe cache get`; not Mathlib proper, not imported by anything here)
    batteries      192 identical, 0 differing  (cached tree has 1 more: runLinter.olean, Mathlib's lintDriver, built by the cache step)
    aesop 132, Qq 14, proofwidgets 13, plausible 13, importGraph 10, LeanSearchClient 4: all identical, 0 differing
    Cli            0 oleans in either tree (not imported by any built target)
    project        826 identical, 0 differing  (both built locally: V0b against the cached Mathlib, V0c against the from-source one)

So all 8915 module oleans that V0b downloaded (its cache_get.log: "Decompressed 8915 file(s)"; = 8537 Mathlib + 378
dependency modules, the files compared above) are, module for module, byte-identical to what Lean v4.35.0-rc2 produces
from the pinned sources on this machine (Mathlib declares `platformIndependent := true`; here that is observed, not
assumed). Inventory of V0b's downloads, corrected per bb's REVIEW_V0c (0bf720b7) item 2, which examined V0b's tree:
8537 Mathlib + 186 dependency oleans (aesop, Qq, proofwidgets, plausible, importGraph, LeanSearchClient) came from
cache.mathlib.org; batteries' 192 module oleans (plus runLinter.olean) came from a reservoir.lean-lang.org build.barrel
fetched at 13:25 UTC. (The earlier figure "8555" in this memo was the count of Mathlib .olean files in V0b's tree:
8537 downloaded + 18 Cache/*.olean built locally by the cache tool; it was not the download count.) The from-source
tree has no barrel; its batteries oleans, built from source, are byte-identical to the barrel's. This is stronger than the task asked for: it means the cached-tree and from-source-tree Comparator
runs load the same bytes, so agreement of outcomes in section 6 is expected and any disagreement would have pointed
at the Comparator pipeline rather than the oleans. Git integrity of the from-source Mathlib checkout
[logs/mathlib_integrity.log]: HEAD 065356127b1d ("chore: bump toolchain to v4.35.0-rc2 (#43874)", 2026-09-16),
porcelain empty, `git diff HEAD --stat` empty, `git fsck --connectivity-only` exit 0, lakefile.lean md5 6ee40d65
(= V0b's).

## 6. Bridges and Comparator + nanoda on the from-source tree (task item 3) [COMPUTED, logs/step3_driver.log]

Before this step the thirteen copied bridge files were re-hashed against V0b's current files (V0b's blind2 run
had finished at 18:18 UTC): all thirteen unchanged, md5s as in section 3. The tampered controls are V0b's:
blind 1 `(39 / 17 : ℝ)` -> `(2 : ℝ)` (four occurrences), blind 2 `2 * (1 - σ) + ε` -> `(1 - σ) + ε` (five
occurrences); `diff` output in the shell log.

### 6.1 Bridge build

    cd srcbuild/bridge; ARDA_LEAN_SLOTS=1 leanlock.sh /usr/bin/time -l sandbox-exec -f sandbox.sb \
        lake build --no-cache BlindChallenge BlindChallengeTampered BridgeSolution BlindChallengeDH BlindChallengeDHTampered BridgeSolutionDH

    19:14:46-19:16:06 UTC, Build completed successfully (9465 jobs), BRIDGE_BUILD_EXIT=0; oleans in bridge/ before: 0.
    (This build's log has 229 `Replayed` lines: Lake re-printing the stored logs of repository modules built in stage 2 of
    this same tree, which the bridge imports. They are local, not cache; the "zero Replayed" of 4.2/4.3 and 9 Q1(d) refers
    to the stage 1 and stage 2 logs, where everything was compiled.)
    Exactly the expected `sorry` warnings: BlindChallenge :42 :55, BlindChallengeTampered :42 :55, BlindChallengeDH :44 :55,
    BlindChallengeDHTampered :44 :55 (the challenge stubs); the two Solutions print
    'riemannZeta_zero_density_39_17_with_multiplicity' / '..._distinct' / 'riemannZeta_density_hypothesis_with_multiplicity' /
    '..._distinct' depends on axioms: [propext, Classical.choice, Quot.sound].

### 6.2 Four Comparator runs (run_comparator.sh: COMPARATOR_LANDRUN = srcbuild/bin/landrun-sbx, lean4export and nanoda of 1.3,
one leanlock slot each; the shim prints a `[landrun-sbx] sandbox-exec ...` line before each wrapped child: 5 per positive
run (lake build challenge, lean4export challenge, lake build solution, lean4export solution, nanoda) and 4 per tampered run,
which stops at the statement mismatch before nanoda. The Lean default-kernel replay runs inside Comparator's own process,
which is not sandboxed, as in V0b.)

    blind 1 positive  cfg_blind.json     Building BlindChallenge (8932 jobs); Building BridgeSolution (9455 jobs);
                                         "nanoda kernel accepts the solution"; "Lean default kernel accepts the solution";
                                         "Your solution is okay!"           227.44 s, 7.31 GB RSS, EXIT=0   19:16:07-19:19:55 UTC
                                         (V0b: 244.17 s, 7.33 GB, EXIT=0)
    blind 1 tampered  cfg_blind_tampered "uncaught exception: Challenge and solution theorem statement do not match:
                                         'riemannZeta_zero_density_39_17_with_multiplicity'"   141.03 s, EXIT=1   19:19:55-19:22:17
                                         (V0b: 135.20 s, EXIT=1)
    blind 2 positive  cfg_dh.json        Building BlindChallengeDH (8932 jobs); Building BridgeSolutionDH (9065 jobs);
                                         nanoda accepts; Lean kernel accepts; "Your solution is okay!"
                                                                            142.85 s, 6.31 GB RSS, EXIT=0   19:22:17-19:24:40
                                         (V0b: 134.51 s, 6.31 GB, EXIT=0)
    blind 2 tampered  cfg_dh_tampered    "... statement do not match: 'riemannZeta_density_hypothesis_with_multiplicity'"
                                                                            108.04 s, EXIT=1               19:24:40-19:26:29
                                         (V0b: 87.57 s, EXIT=1)

Job counts (8932 / 9455 / 9065) equal V0b's. The exported constant lists ("Exporting #[Quot, ..., the two theorem
names, propext, Classical.choice, Quot.sound, Nat.add, ...]") are V0b's. Comparator deletes its temp exports; no
export was kept here (the kept-export evidence of verify.md 9.6 is unaffected, since the oleans are identical,
section 5). After the four runs [temp dir] holds only my probe file and an empty node-compile-cache/
directory (created 18:21 UTC by `node`/`npm --version` in build_pw_js.sh, under TMPDIR); free disk 59 GB; srcbuild/ is 17 GB.

## 7. Cross-tree comparison of the olean-independent facts (task item 4) [COMPUTED, logs/compare_cached_tree.log, logs/compare_srcbuild_tree.log]

scratch/Compare.lean (md5 bc5ee6c1) imports GuthMaynard.Improvement.GlobalDensity, .MiddleLargeValues and
MathCollab.Density.DensityTheorem and prints, for global_density_uniform, zeta_density_bound and
middle_range_large_values: `#check` with `pp.explicit true`, `#check` without, and `#print axioms`. It was run with
`lake env lean` under srcbuild/sandbox.sb (so no write to either tree was possible; the run on V0b's tree is
read-only by construction, and the profile denies writes there) from repo/lean of each tree:

    cached tree (V0/build):      START 18:39:14 UTC  EXIT=0   64 lines
    from-source tree (srcbuild): START 19:14:48 UTC  EXIT=0   64 lines
    diff of the two outputs with the START/CMD/EXIT/DONE lines stripped: EMPTY (IDENTICAL_PROBE_OUTPUT)

The facts themselves (from-source log, lines 3-62; the cached log has the same bytes):

    @GuthMaynard.Improvement.global_density_uniform : ∀ {ε : ℝ}, 0 < ε → ∃ C, 0 < C ∧ ∀ (σ T : ℝ),
        1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T → ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (39 / 17 * (1 - σ) + ε)
    @MathCollab.Density.zeta_density_bound : ∀ {σ ε : ℝ}, 3 / 4 < σ → 0 < ε → ∃ C, 0 < C ∧ ∀ (T : ℝ),
        2 ≤ T → ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (2 * (1 - σ) + ε)
    GuthMaynard.Improvement.middle_range_large_values : GuthMaynard.Improvement.CandidateMiddleRangeEstimate
    (pp.explicit forms, lines 3-49: all instances Real.instLT / Real.instLE / Real.instNatCast / Real.instPow /
     instOfNatAtLeastTwo / Real.instDivInvMonoid etc., as quoted in verify.md 7.2 item 3)
    'GuthMaynard.Improvement.global_density_uniform'     depends on axioms: [propext, Classical.choice, Quot.sound]
    'MathCollab.Density.zeta_density_bound'              depends on axioms: [propext, Classical.choice, Quot.sound]
    'GuthMaynard.Improvement.middle_range_large_values'  depends on axioms: [propext, Classical.choice, Quot.sound]

Together with section 5 (every olean byte-identical) this is the strongest form the comparison can take: not only
do the pretty-printed types and axiom sets agree, the compiled environments agree byte for byte.

## 8. Outcome and what is not established

OUTCOME: V0b's verdicts are REPRODUCED WITHOUT THE MATHLIB CACHE. Blind 1 (39/17, both variants) and blind 2 (DH on
(3/4, 1), both variants) are accepted by Comparator v4.35.0-rc2 with the Lean v4.35.0-rc2 kernel and nanoda, standard
axioms only, on a tree in which every olean was produced here from the pinned sources, with the tampered controls
rejected. The trust base for "the 39/17 theorem at ee2a8a32 is kernel-checked" no longer contains cache.mathlib.org
or reservoir.lean-lang.org. The Mathlib/dependency side is this track (sections 4-5). The tool side is bb's check 3 in
[auditor's tree]/review_lv1/V0c/REVIEW_V0c.md (md5 0bf720b7), which this track did not do: V0b's comparator build had
fetched a Reservoir barrel for lean4export (its ir/Export.c, ir/Main.c and oleans carried the barrel's uid), so bb
rebuilt lean4export 6cea9778 and Comparator 32bd61da from local git clones, network-denied (`deny network*`),
`LAKE_CACHE_DIR=` `LAKE_NO_CACHE=true` `LAKE_ARTIFACT_CACHE=false` `LAKE_RESTORE_ARTIFACTS=false` `lake build --no-cache`,
no barrel created: lean4export sha256 3898472f1581ae8f2983d51d35a047a19a002eadb53ab7d7a7c481f28b49b9f5 and comparator
sha256 39bf35f5c5ac70c72360a383637a6e4fb604a07529b3dc41026a2c678bfebe59, identical to the binaries used by V0b, by this
track (1.3) and by bb's replay. What remains in the trust base: the git objects at the pinned hashes (content-addressed),
the official Lean v4.35.0-rc2 release (kernel, elaborator and compiler; elan-installed, verify.md 9.5; not built from
source), nanoda_bin 3a240721 as built by e9, macOS sandbox-exec run as root, and this machine.

Evidence, in ten lines:
1. repo/ at ee2a8a32, clean, tree hash = V0b's, SHA256SUMS 899/899 OK; zero oleans before the build.
2. Nine deps git-fetched at the manifest revs, all HEAD = rev, all clean; Mathlib fsck exit 0, lakefile.lean md5 = V0b's.
3. Caches excluded by setting AND by check: LAKE_CACHE_DIR= / LAKE_NO_CACHE / LAKE_ARTIFACT_CACHE / --no-cache; the default
   Lake cache dir does not exist; MATHLIB_CACHE_DIR -> empty dir and `lake exe cache` never run; [local path] write-denied.
4. Sandbox self-test: network denied (DNS + IP); writes to ~, [local path], V0/build, L0, /private/tmp(/claude-0), [local path] denied.
5. No npm fetch: the JS bundle is git-tracked in ProofWidgets 4c70ac05; Lake "Replayed" it; node_modules and npm cache absent.
6. Stage 1 Mathlib: 8930 jobs, EXIT=0, 1396.6 s, 2.83 GB RSS, 0 Replayed, 0 errors. Stage 2 repo: 9762 jobs, EXIT=0, 378.6 s, 4.93 GB.
7. 8537 Mathlib + 378 dependency + 826 project oleans: ALL byte-identical to V0b's cache-based tree.
8. Bridges rebuilt unchanged (md5s = V0b's); Comparator + nanoda: blind 1 okay (227 s), blind 2 okay (143 s); both tampers rejected.
9. Probe outputs on the two trees identical (64 lines each); the three theorems on [propext, Classical.choice, Quot.sound].
10. Resource guards never near the stop rules: free disk 92 -> 59 GB (floor 40), swap 1.5 GB flat (ceiling 8 GB).

Not established here, said plainly:
- Nothing about the TRUTH of the mathematics beyond what two kernels certify; V0b's flag (verify.md 7.2: the two
  sigma > 3/4 lemmas exceed the published record) is untouched by this track and remains the first thing for bb.
- The Lean compiler and kernel themselves are the official release binaries, not built from source here; nanoda's
  independence is the mitigation, as in V0b.
- sandbox-exec is deprecated-but-functional Apple tooling, not landrun; the shell is root. The decisive guarantee is
  the double kernel replay.
- The byte-identity of section 5 shows the cache served the same files Lean produces here; it does not by itself prove
  anything about cache.mathlib.org's or reservoir.lean-lang.org's integrity in general, only that for these 8915 files
  nothing differed.
- The repository's own Challenge.lean/comparator.json/TrustReplay.lean were not used; its VERIFICATION.json replay was not re-run.
- Items 0-5 and 7 of KT-LV1 v2 are not scored here; this track is part of item 6 (independent check, Lean protocol).
- conjecture1_proved = False. A zero-density bound, even this one, is not N(sigma, T) = 0.

Files. srcbuild.md (this memo; pre-edit copy out/srcbuild_draft_pre_v1.md md5 9110e314, taken before sections 0 and 6-8
were written). Scripts: env.sh, fetch_deps.sh, build_pw_js.sh, build_all.sh, run_step3.sh, run_comparator.sh; profiles
sandbox.sb (1da6c0b9), sandbox_net.sb (fdf729ff); bin/landrun-sbx (b7ad66cf). Logs: sandbox_selftest, repo_clone,
fetch_deps, pw_js_build, build_all (11081 lines), build_all_attempt1_badflag, step3_driver, blind_positive, blind_tampered,
dh_positive, dh_tampered, compare_cached_tree, compare_srcbuild_tree, olean_compare, olean_compare_deps_project,
mathlib_integrity, tool_hashes, bridge_copy_md5. No git pushes, nothing public, nothing under V0/build modified.

## 9. bb's three questions, answered explicitly (added as revision v2; pre-edit copy out/srcbuild_pre_v2.md, md5 509f9097)

**Q1. What proves the build used no cache?** Five independent facts, each checked, not assumed:
(a) No `lake exe cache get` (or any `lake exe cache`) was ever run under srcbuild/: every lake command of this track
is listed in the scripts env.sh, build_pw_js.sh, build_all.sh, run_step3.sh, run_comparator.sh and in the logs; the
only `lake exe` is absent. The Mathlib cache tool's own oleans (Cache/*.olean), which `lake exe cache get` necessarily
builds first, do not exist in srcbuild/ (section 5: they are among the 18 files present only in V0b's tree).
(b) The build's environment, printed at the top of logs/build_all.log: MATHLIB_CACHE_DIR=srcbuild/mathlibcache, an
empty directory (still empty); LAKE_CACHE_DIR= (empty string = Lake "noSystemCache", Env.lean:47-48); LAKE_NO_CACHE=true;
LAKE_ARTIFACT_CACHE=false; LAKE_RESTORE_ARTIFACTS=false; and every `lake build` carries --no-cache. The default Lake
cache directory does not exist on this machine. [local path] (3.9 GB, V0b's download) exists but is write-denied
and is read only by the cache tool, which did not run; Lake itself never reads it.
(c) Zero .olean files existed under srcbuild/repo before stage 1 (`find` count 0 after the git fetches; the "1" in
build_all.log is proofwidgets' lakefile.olean, Lake's elaborated config from 4.1, not a module).
(d) Stage 1 compiled all of Mathlib from source: `lake build --no-cache @mathlib/Mathlib`, 8930 jobs (8537 Mathlib
modules + 378 dependency modules + facets), every module line reads `Built`, zero `Replayed` lines in the whole
11081-line log, zero `error:`, wall 1396.55 s = 23 min 17 s, 18596 s user, max RSS 2.83 GB; 8537 oleans produced,
13 GB. Stage 2 then built the repository's 826 modules against it: 9762 jobs, 378.63 s, 4.93 GB.
(e) Network was denied for both stages (sandbox.sb; self-test logs/sandbox_selftest.log: DNS and direct-IP curl both
fail), so neither cache.mathlib.org, Reservoir nor GitHub releases could have supplied anything.

**Q2. What exactly do olean_compare and compare_srcbuild_tree compare, and what is decisive?**
- logs/olean_compare.log and logs/olean_compare_deps_project.log: a byte-for-byte `cmp` of each .olean produced here
  (8537 Mathlib, 378 dependency, 826 project) against the file at the same path in V0b's tree, where the Mathlib and
  dependency oleans were downloaded (8537 + 186 via cache.mathlib.org, batteries' 192 via a Reservoir barrel; section 5)
  and the project oleans came from V0b's own local build. Result: 9741 of 9741
  identical, 0 differing. bb is right that oleans need not be bit-reproducible across builds in general; here they
  happened to be (Mathlib declares `platformIndependent := true`, and the cache is built with the same release
  toolchain). Had they differed, this track's conclusion would have been unchanged; the comparison is a bonus fact,
  not a premise. That they did NOT differ is what makes the following statement true: V0b's two kernels replayed
  exactly the bytes Lean v4.35.0-rc2 produces from the pinned sources on this machine.
- logs/compare_cached_tree.log vs logs/compare_srcbuild_tree.log: the same probe file (scratch/Compare.lean, md5
  bc5ee6c1) run with `lake env lean` on each tree, printing `#check` with pp.explicit on and off and `#print axioms`
  for global_density_uniform, zeta_density_bound and middle_range_large_values. These are environment-level facts
  (statements and axiom closures), independent of olean byte layout. Result: the two 64-line outputs are identical
  after stripping timestamps; all three theorems depend on [propext, Classical.choice, Quot.sound] on both trees.
- The DECISIVE check is neither of these. It is section 6: leanprover/comparator v4.35.0-rc2 run in srcbuild/bridge
  against the from-source environment (its children sandboxed through bin/landrun-sbx), which built the blind
  challenge and our bridge Solution from the from-source oleans, exported the full dependency cone of the two bridged
  theorems with lean4export, checked the statements structurally against the blind challenge, enforced the axiom
  whitelist, and replayed the cone in nanoda ("nanoda kernel accepts the solution") and in a fresh Lean kernel
  environment ("Lean default kernel accepts the solution"), for blind 1 (39/17, two variants) and blind 2 (DH, two
  variants), with both tampered challenges rejected. The olean and probe comparisons say the from-source environment is
  the same as V0b's; the Comparator runs say that environment proves the blind statements.

**Q3. The ProofWidgets npm fetch.** There was none. What the log shows and what was checked (section 4.1, logs/pw_js_build.log):
- The step `lake build --no-cache -v widgetJsAll`, run from the proofwidgets package directory under sandbox_net.sb
  (network allowed, writes confined), at 18:21:55 UTC, BEFORE build_all.sh (18:40:56 UTC) and in a different lake
  invocation and sandbox profile; it never touched Mathlib or the repository.
- Lake printed `Replayed proofwidgets/widgetPackageLock` and `Replayed proofwidgets/widgetJsAll`. "Replayed" is Lake's
  status for an up-to-date target whose stored log is being re-printed. The `trace:` lines beneath ("[third-party build path]>
  npm clean-install ... added 363 packages, and audited 364 packages in 11s ...") are that stored log, written on the
  maintainer's machine and committed in widget/js/lake.trace; they describe the maintainer's npm run, not one here.
- Checks: `git ls-files widget/js` lists the 24 bundle files including lake.trace, and widget/package-lock.json.trace is
  tracked too (ProofWidgets 4c70ac05 ships its built bundle); all have mtime 18:20:30 UTC = the git checkout, git status
  clean; widget/node_modules does not exist; the npm cache directory npm_config_cache=srcbuild/npmcache was never created
  (npm creates it on any install); the 24 bundle files are byte-identical to the cache-supplied copies in V0b's tree.
- So: registry contacted: none. Packages fetched: none. The lockfile that WOULD have governed a fetch is
  widget/package-lock.json, sha256 3850e21b0823d6200db6da336ce1bd17a463db97ce314585ae47ed81a7327a7d (md5 4813392a),
  387 `resolved` entries, all at https://registry.npmjs.org; it was not acted on. The side effects of the step are
  proofwidgets/.lake/config/0/lakefile.olean (Lake's elaborated lakefile), widget/package-lock.json.hash (16 bytes,
  gitignored, Lake's input hash of the lockfile, mtime 18:36:42 UTC) and an empty node-compile-cache/ under TMPDIR
  from `npm --version`.
- Confirmation it was outside the repository build: the step was launched at 18:21:55 UTC, waited about 14 min on
  leanlock, and ended at 18:36:42 UTC (its log's END line and mtime); stage 1 began at 18:40:56 UTC, about 4 min
  later, in a separate process under sandbox.sb with network denied (self-test). There was no overlap in either
  direction. The stage 1/2 log contains no npm, download or fetch line; the sandbox_net.sb profile was used exactly
  once, for the step above.
