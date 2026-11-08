# V0b: sandboxed build, audit and Comparator run of zeta-density-39-over-17-lean at ee2a8a32

> **Erratum 1 (2026-10-18, added by the lead with the user's approval; body below unchanged; pre-erratum copy
> out/verify_pre_erratum1.md, md5 e67f9e9b).** This memo does not record that the build tree also took two
> prebuilt barrels from reservoir.lean-lang.org: batteries' build.barrel (13:25 UTC; the 192 batteries
> oleans) and lean4export's build.barrel (13:21 UTC; Export.c/Main.c, with the exporter binary compiled and
> linked locally). Found by bb's review of V0c (REVIEW_V0c.md 0bf720b7, check 2). No verdict changes: V0c's
> from-source build reproduced all 8915 downloaded module oleans byte-identically, and bb rebuilt
> lean4export 6cea9778 and Comparator 32bd61da from git, network-denied with no barrel, getting binaries
> identical to those used here (sha256 3898472f, 39bf35f5; REVIEW_V0c check 3). Where this memo's trust
> base implies "no download beyond cache.mathlib.org", read it as "cache.mathlib.org and
> reservoir.lean-lang.org, both since removed from the trust base by V0c".

Track V0b of round LV-1 (lead: [session id]). Written 2026-10-18 by the V0b agent
(an AI; this is AI work, not an operator read-back). Unreviewed until bb records it.
conjecture1_proved = False. Nothing here is progress on RH: a zero-density bound is not N(sigma, T) = 0
(CORE's (W)). Everything below is phrased about the artefact at the pinned commit, never about its author.
Governance (PLAN.md Addendum 1, section D): no contact, no issues/PRs/comments/stars/forks, nothing public;
the repository is AGPL-3.0-only for new material, so no code from it was copied outside lv1/V0/.

Protocol followed: PLAN.md Addendum 1 section D, items (i)-(vii), plus bb's advisory (relayed by the lead)
that the sandbox self-test must show a denied network call AND a denied write outside the work directory.

Labels. PROVED = kernel-checked here. COMPUTED = produced by a tool run here (hashes, timings, build output).
CITED-READ = read in a file at a stated path. Nothing in this memo is FROM MEMORY except where marked.

## 0. Outcome in one paragraph

VERIFIED, with an extraordinary-claim caveat: kernel-checked, not refereed (bb's form, REVIEW_V0b fde6668c). Trust
base: the official Lean v4.35.0-rc2 release (kernel) plus nanoda 3a240721 as second kernel; Mathlib at 065356127b1d
for every definition, taken from its cache.mathlib.org oleans on both sides; the definitions of section 7
(zetaDensityCount over Mathlib's riemannZeta with analyticOrderNatAt). The repository at ee2a8a32 builds from source in a network-denied sandbox on its pinned toolchain
(Lean v4.35.0-rc2, upstream Mathlib 065356127b1d, no patches), its 39/17 theorem `GuthMaynard.Improvement.global_density_uniform`
has axioms exactly [propext, Classical.choice, Quot.sound], and a short one-way bridge written by us derives from it
V0a's blind challenge statement (both variants: with multiplicity and distinct zeros), which leanprover/comparator
v4.35.0-rc2 accepted against the blind challenge with both the Lean kernel and nanoda, while rejecting a tampered
challenge. Two intermediate lemmas in its closure (A ≤ 2 and A ≤ 3/(2σ) for every σ > 3/4) are, if they mean what
they say, far beyond the published record; the kernel accepts them and I found no way to read them as weaker than
they look (sections 7.2 and 9). Exactly one of them, `zeta_density_bound` (the density hypothesis N(σ,T) ≤ C T^{2(1-σ)+ε}
for every σ > 3/4, proved from a Weyl bound that is itself proved in the tree), is in the 39/17 theorem's dependency
cone (80 352 constants) and was replayed by both kernels; the other (`stronger_density_bound_native`, 3(1-σ)/(2σ)) is
not in that cone. The headline does not mathematically need `zeta_density_bound` (bb: the record gives A ≤ 20/9 < 39/17
on (3/4, 1]); the repository's proof uses it. A second blind challenge isolating that lemma was also bridged and
Comparator-verified with both kernels (9.7). These are the things for bb and the lead to examine next. Nothing here is
progress on RH.

## 1. What was pinned (item i)

Work directory: lv1/V0/build/. Everything the protocol touched lives under it: repo/ (the copy of
the repository), comparator/ (leanprover/comparator), controls/ (our Comparator controls), scratch/ (axiom
probe), bin/landrun-sbx (sandboxing shim), sandbox.sb (the profile), logs/ (every log named below), out/.

The repository copy. Cloned locally from L0's read-only clone (lv1/L0/ext/zeta-density-39-over-17-lean,
remote origin https://github.com/mrklwk/zeta-density-39-over-17-lean.git), then checked out at the pinned commit:

    git clone lv1/L0/ext/zeta-density-39-over-17-lean repo
    git -C repo checkout ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0
    HEAD = ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0   (2026-10-09, "Declare author-approved relationship for hosted preflight")
    git status --short | wc -l  -> 0 (clean)                                            [COMPUTED, logs/repo_clone.log]

The commit hash is content-addressed, so a local clone of a clone pins the same tree as GitHub does. The
repository ships SHA256SUMS (899 entries); `shasum -a 256 -c SHA256SUMS` reported no non-OK line
[COMPUTED, logs/repo_clone.log]. Four commits in the history: 6a2c941 (the "Release" commit, the public
Lean 4.34.1 release the repository's own README refers to), 0769917, 98542ac, ee2a8a32 (the 4.35 "private
compatibility candidate"). md5 of the files quoted in this memo: lean/Challenge.lean dbdb0a08, lean/Solution.lean
3fc1f1e8, lean/lakefile.toml fbc4c376, lean/lake-manifest.json 96ce36ec, lean/lean-toolchain 1a78339d.

Shape of the tree [CITED-READ]: 829 .lean files (826 project modules under lean/MathCollab (zero counting,
detectors, mollifiers, moment inputs), lean/GuthMaynard (231 files under Improvement/, plus NativeSource/,
AffineSource/, exponential-sum files), lean/WeylPort, and the three interface files lean/Challenge.lean,
lean/Solution.lean, lean/VerificationStatements.lean), plus verification/{StatementChecks,TrustReplay,
CoefficientChecks}.lean outside the Lake project. third_party/twelfth/ holds only JSON provenance manifests
and two licence texts (no code). .github/workflows/palomar-preflight.yml is a manual-dispatch (workflow_dispatch)
caller of PalomarRegistry/PalomarSubmission; it does not run on push and we did not run it.

### 1.1 Lakefile and manifest audit, done BEFORE any lake command

lean/lakefile.toml (declarative TOML, 692 bytes, md5 fbc4c376) [CITED-READ, quoted in full]:

    name = "math_collab"; version = "0.1.0"; defaultTargets = ["GuthMaynard", "Solution", "VerificationStatements"]
    [[require]] name = "mathlib"  git = "https://github.com/leanprover-community/mathlib4.git"
                rev = "065356127b1dc0016f66b7283ce0ce2c4055aa55"
    [[lean_lib]] MathCollab  globs = ["MathCollab.+"]
    [[lean_lib]] GuthMaynard globs = ["GuthMaynard.+"]  leanOptions = { autoImplicit = false }
    [[lean_lib]] WeylPort    globs = ["WeylPort.+"]     leanOptions = { autoImplicit = false }
    [[lean_lib]] Challenge roots = ["Challenge"]; Solution roots = ["Solution"]; VerificationStatements roots = [...]

No moreLeanArgs, no weakLeanArgs, no precompileModules, no moreLinkArgs, no extern_lib, no scripts, no
lean_exe, no post-update hooks. A TOML lakefile is data, not code: lake does not execute anything from it.
The only executable configuration that lake runs during a build is therefore the dependencies' own
lakefiles (Mathlib's lakefile.lean and the standard deps'), all upstream at pinned revisions (verified in 1.2).

lean/lake-manifest.json (md5 96ce36ec) [CITED-READ]: nine packages, all from leanprover-community or
leanprover, all with full 40-hex revs:

    mathlib           065356127b1dc0016f66b7283ce0ce2c4055aa55   (inputRev = same hash, inherited=false)
    plausible         e50948299c4dc4a4c21b1c34b6a6a4fddc19f912
    LeanSearchClient  95e037bfdc31d3916ac615446847fb01960e2719
    importGraph       10930f8138f0462dbd744a91fc03a16fae0e046f
    proofwidgets      4c70ac059693669e5756e32a7a94b57ee1e99dc5
    aesop             75d936c7af167cc93fac0d31237682fc2204591d
    Qq                786b7acdca7eb4e9c76c5d1d5bd810e7e5c56334
    batteries         ed9b316aabe389fec1ef43c3326ab48c7e59be42
    Cli               2842b9871b04862f944c032e34052cb9448ccb71   (inputRev v4.35.0-rc2)

lean/lean-toolchain: `leanprover/lean4:v4.35.0-rc2` (confirms the brief). The repository's VERIFICATION.json
says compiler commit 11acb17ec6b07a8f9e9173e6845197929540936b; the toolchain elan installed reports the same
commit (section 3).

Other executable content in the tree [CITED-READ]: exactly one `run_cmd` (verification/TrustReplay.lean, the
repository's own fresh-replay harness, which also does `IO.FS.writeFile "target-proof-dependencies.txt"`),
no `#eval`, no `initialize`, no `macro_rules`, no `elab`, no `partial def` (the 68 "partial" hits are
"partial sums"/"partial fractions" in comments and docstrings). Full list in logs/grep_audit.txt and in
section 5. TrustReplay.lean is untrusted code that runs at elaboration time; we did not run it (our own
`#print axioms` and the Comparator kernel replays cover what it claims to check).

### 1.2 Dependency audit (item ii)

Dependencies were fetched with plain `git` only, so no lake code ran with network access. For each manifest
entry: `git init; git remote add origin <url>; git fetch --depth 1 origin <rev>; git checkout FETCH_HEAD`
(script fetch_deps.sh, generated from lake-manifest.json; log logs/fetch_deps.log). Afterwards every package's
`git rev-parse HEAD` equals its manifest rev (all nine print OK in the log) [COMPUTED]. Mathlib's checkout at
065356127b1d is clean (`git status --short` empty) and its own lean-toolchain is v4.35.0-rc2, i.e. the
repository builds against an unpatched upstream Mathlib at the manifest commit: the checkout IS the upstream
commit, so there is nothing to diff. Mathlib's upstream lakefile.lean has no moreLeanArgs/precompileModules/
extern settings at that commit (only a commented-out weakLeanArgs) [CITED-READ, informational].

Mathlib's prebuilt oleans were then fetched with `ARDA_LEAN_SLOTS=1 leanlock.sh lake exe cache get` from
repo/lean, outside the sandbox (this is the one network step; it builds Mathlib's own `cache` executable from
the pinned upstream source and downloads from cache.mathlib.org): "Decompressed 8915 file(s)", EXIT=0,
13:24:4x-13:26:11 UTC [COMPUTED, logs/cache_get.log]. 8555 Mathlib .olean files landed under
repo/lean/.lake/packages/mathlib/.lake/build/lib. Comparator's README states that trusting the Mathlib cache
is acceptable; we did, and we did not rebuild Mathlib from source. The repository's own code was NOT built in
this step (the targets of `lake exe cache get` are Mathlib's).

## 2. The sandbox (item i, bb's advisory)

macOS has no landrun. [local path] tools]/bin/landrun is a pass-through shim (not a sandbox). Every lake command on
the repository ran under macOS `sandbox-exec` with this profile, lv1/V0/build/sandbox.sb
(sha256 35a3bf18...fd68a99, md5 66973db4):

    (version 1)
    (allow default)
    (deny network*)
    (deny file-write*)
    (allow file-write* (subpath "the internal tree/lv1/V0/build"))
    (allow file-write* (subpath "[temp dir]"))     ; TMPDIR
    (allow file-write* (subpath "/private/tmp"))
    (allow file-write* (literal "/dev/null"))
    (allow file-write* (regex #"^/dev/tty"))
    (allow file-write* (regex #"^/dev/fd/"))

Self-test, run before any lake command on the repository [COMPUTED, logs/sandbox_selftest.log, 13:22:10 UTC]:

    1.  sandbox-exec -p "$P" curl -sS -m 10 https://github.com       -> curl: (6) Could not resolve host: github.com, http_code=000, exit=6
    1b. sandbox-exec -p "$P" curl -sS -m 10 http://1.1.1.1           -> curl: (7) Failed to connect ..., exit=7   (so not just DNS)
    1c. control OUTSIDE the sandbox: curl https://github.com         -> http_code=200, exit=0
    2.  sandbox-exec -p "$P" sh -c 'echo x > [local path]'  -> Operation not permitted, exit=1; file absent afterwards
    2b. ... > [local path]                             -> Operation not permitted, exit=1; file absent
    2c. ... > lv1/L0/ext/zeta-density-39-over-17-lean/sandbox_probe_test -> Operation not permitted, exit=1; file absent
    3.  ... > lv1/V0/build/sandbox_probe_ok && cat it     -> "ok", exit=0
    4.  sandbox-exec -p "$P" lake --version / lean --version         -> Lake 5.0.0-src+11acb17 (Lean 4.35.0-rc2); Lean 4.35.0-rc2 commit 11acb17e...

So inside the profile: network denied (DNS and direct IP), writes outside the work directory denied (home,
[local path], L0's clone), writes inside allowed, toolchain usable. Both of bb's required demonstrations are in
the log.

### 2.1 Narrowing after bb's second advisory (profile v2)

bb pointed out that profile v1 allowed writes to all of /private/tmp, which contains other sessions' scratch
and task outputs under [scratch directory] Before the remaining sandboxed runs (bridge typechecks, bridge
build, both Comparator runs on the blind pair) the profile was narrowed to a dedicated directory and TMPDIR
pointed at it (profile v2, md5 c3529273; v1 kept as out/sandbox_v1.sb, md5 66973db4):

    (allow file-write* (subpath "[temp dir]"))      replaces  (subpath "/private/tmp")
    the (subpath "[temp dir]") line was removed; TMPDIR=[temp dir] is exported by the
    driver shell and by bin/landrun-sbx (md5 now 79ec91f2) for Comparator's children.

Self-test v2 [COMPUTED, logs/sandbox_selftest_v2.log, 17:50:12 UTC]: curl to github.com denied (exit 6);
write to [scratch directory] denied ("Operation not permitted", file absent); write to
[temp dir] denied; write to the default DARWIN_USER_TEMP_DIR denied; write to ~ denied; write to
[temp dir] OK; write inside the build dir OK; `lake env lean ../scratch/Trivial.lean` runs
and prints "'t' does not depend on any axioms" (so Lean works with TMPDIR narrowed).

The repository build (section 4), the axiom scratch run, the three controls and the BlindChallenge compile
check ran under v1 (before the advisory); everything from 17:50 UTC on ran under v2. Section 6.3 lists what
changed under [scratch directory] during the v2 window.

For Comparator, which wraps its children (`lake build Challenge`, `lean4export`, and the solution build) in
"landrun", a landrun-flag-compatible shim lv1/V0/build/bin/landrun-sbx (md5 855a62fb) parses
landrun's flags exactly as the e9 pass-through shim does, exports `--env K=V`, preserves the `--` separator
(the lean4export footgun in reference_comparator_integration), and then `exec sandbox-exec -f sandbox.sb <cmd>`.
Self-test [logs/landrun_sbx_selftest.log]: `landrun-sbx --ro /usr --rwx /tmp --env FOO=bar -- /bin/sh -c '...' a -- b`
printed FOO=bar, args=`-- b` (separator preserved), and curl inside it failed with exit 6.

Caveat, stated plainly: sandbox-exec is deprecated by Apple but still functional on Darwin 25.6; it is a
real kernel-enforced sandbox, unlike the pass-through shim, but it is not landrun and the trusted computing
base includes macOS. The decisive guarantee is still the kernel replay (Lean kernel + nanoda) in section 6,
as Comparator's README itself says.

## 3. Toolchain, Comparator and nanoda for v4.35.0-rc2 (item iii)

- `elan toolchain install leanprover/lean4:v4.35.0-rc2` (it was absent; rc3, rc4 and 4.35.0 were installed):
  "Lean (version 4.35.0-rc2, arm64-apple-darwin24.6.0, commit 11acb17ec6b07a8f9e9173e6845197929540936b, Release)",
  EXIT=0 [logs/elan_install_rc2.log]. The commit matches VERIFICATION.json's "compiler".
- leanprover/comparator has a tag for this exact toolchain (logs/comparator_tags.txt lists v4.34.0 ... v4.35.0-rc4):
  tag **v4.35.0-rc2 = 32bd61da1d68fbaa310234964e9b820b03a0f82f**, lean-toolchain `leanprover/lean4:v4.35.0-rc2`,
  lean4export pinned at 6cea97789dc088ea47fcea15692db85685aedac5 (its lean-toolchain also v4.35.0-rc2).
  Cloned to lv1/V0/build/comparator and built with `lake build lean4export comparator`: EXIT=0, 14 s
  [logs/comparator_build.log]. Binaries: .lake/build/bin/comparator sha256 39bf35f5...febe59;
  .lake/packages/lean4export/.lake/build/bin/lean4export sha256 3898472f...49b9f8.
  (So, unlike the v4.34.1 case in reference_e9_comparator_tools, no toolchain edit was needed.)
- nanoda: reused [local path] tools]/nanoda/target/release/nanoda_bin (ammkrn/nanoda_lib 3a2407216ee84a75f9e1aead6803d0578be06ae7,
  sha256 c6796ae8154083ffded75ecc14dc8ba9a5df7558ae64ba47ad50be48ca2df6f1), the same binary that handled the
  v4.35.0-rc3 export in papers/2610.00200/REPLAY_REPORT.md. The export format is unchanged between
  the v4.34 and v4.35 lean4export pins (only toolchain bumps), and the controls below show it accepts and
  rejects correctly on the rc2 export.
- Comparator at this tag compares statements with structural `==` on ConstantInfo (Comparator/Compare.lean:64,
  error at :85 "Challenge and solution theorem statement do not match"), so the instance-path footgun of
  reference_comparator_instance_path applies as before. It supports `enable_nanoda: true` (Main.lean:326-351,
  with the COMPARATOR_NANODA override).

Controls (section 6.1) were run after the repository build so that one leanlock slot served everything.

## 4. The build (item iv)

Command (script build_repo.sh; log logs/build.log), run from repo/lean with the sandbox profile v1 of section 2
(the /private/tmp narrowing of section 2.1 came after bb's later advisory; the build itself ran under v1):

    ARDA_LEAN_SLOTS=1 leanlock /usr/bin/time -l /usr/bin/sandbox-exec -f sandbox.sb \
        lake build MathCollab GuthMaynard WeylPort Solution VerificationStatements Challenge

These are the six targets the repository's README names (its `defaultTargets` are a subset). Result [COMPUTED]:

    START 13:26:49 UTC   END 13:33:52 UTC
    Build completed successfully (9762 jobs).     EXIT=0
    407.86 real   3431.58 user   2759.16 sys       (wall 6 min 48 s)
    maximum resident set size  4 931 403 776 bytes (4.93 GB; this is the largest child, i.e. one lean worker)
    peak memory footprint        539 292 096 bytes (the direct child)
    disk before/after: 97 GiB / 93 GiB free; swap used 1.6 GB before and after (never near the 8 GB stop rule)

826 project modules were "Built" (`grep -c 'Built '` = 826; this equals VERIFICATION.json's project_modules).
The other ~8936 jobs were Mathlib/dependency oleans from the cache, replayed not compiled. No `error:` line.
Warnings: deprecated-import warnings in the vendored NativeSource files (the README predicts these), four
`declaration uses sorry` warnings, all in lean/Challenge.lean (the repository's own Comparator challenge
stubs, section 5), and one `ring` fallback info. 818 `depends on axioms: [propext, Classical.choice, Quot.sound]`
info lines were printed by the repository's own in-source `#print axioms` commands; the remaining
`depends on axioms` lines are the same three axioms wrapped over two or three lines, or a subset
(`[propext, Quot.sound]`) [COMPUTED, `grep 'depends on axioms' logs/build.log | grep -v '\[propext, Classical.choice, Quot.sound\]'`].

Network was denied for the whole build (section 2); nothing was fetched, which also confirms that
proofwidgets' npm/release download target was not needed (the cache supplied its oleans).

The repository's VERIFICATION.json reports 94.5 s for the same command with warm caches on the author's
machine; our 408 s cold build of 826 modules on one lake process is consistent with that.

## 5. Axioms and the source grep (item v)

### 5.1 `#print axioms`, in a scratch file outside the repository tree [PROVED]

scratch/Axioms.lean imports GuthMaynard.Improvement.GlobalDensity, .CurveBoundaryAudit, .MiddleLargeValues
and Solution, and prints the axioms of the nine top-level theorems. Run sandboxed from repo/lean:
`ARDA_LEAN_SLOTS=1 leanlock.sh sandbox-exec -f sandbox.sb lake env lean ../../scratch/Axioms.lean`,
EXIT=0, 13:35:00-13:35:41 UTC [logs/axioms.log]. Every one of the nine is exactly

    [propext, Classical.choice, Quot.sound]

for: GuthMaynard.Improvement.global_density_uniform (the 39/17 theorem), .combined_density_curve,
.combined_density_curve_uniform_away_boundary, .full_density_curve_uniform_left, .middle_range_large_values,
and the four GuthMaynardStatement.{global_uniform, full_curve, uniform_away_boundary, middle_large_values}
in lean/Solution.lean. No sorryAx, no custom axiom, no ofReduceBool (so no native_decide anywhere in the closure).

The same scratch run printed the statement and the defining chain of the counted object (quoted in section 7).

### 5.2 Grep over all 829 .lean files [COMPUTED, logs/grep_audit.txt]

    sorry             4 hits, all in lean/Challenge.lean (:39, :45, :53, :66) = the repository's own challenge stubs
    native_decide     0        ofReduceBool 0        ofReduceNat 0        implemented_by 0
    extern            0        unsafe 0              debug.skipKernelTC 0 opaque 0
    axiom (decl)      0        admit 0 (3 textual hits are the English word in docstrings)
    partial def       0 (68 textual "partial " hits are "partial sums/fractions")
    run_cmd           1 (verification/TrustReplay.lean:10, not imported by any theorem; not run by us)
    #eval 0  initialize 0  macro_rules 0  elab 0  IO. 2 (both in TrustReplay.lean)
    set_option      819: autoImplicit false (542), backward.isDefEq.respectTransparency false (122),
                         backward.isDefEq.respectTransparency.types false (105), maxHeartbeats 600000..4000000 (45)
                         and maxHeartbeats 0 (1, TrustReplay.lean), maxRecDepth 2000 (4)
    decide           16 hits, all `by decide` on closed numeral facts (2 ≠ 0, 1 ≤ 4, Even 14, ...)
    instance         21 declarations; 1 `local instance` (a Coe (E → ℝ) (E → ℂ) in a vendored PNT file)

Nothing here weakens the kernel check: `backward.isDefEq.respectTransparency` only affects the elaborator's
defeq heuristics, every term still passes the kernel, and the Comparator replay (section 6) re-checks the whole
closure in two independent kernels. The grep is supporting evidence only, as the protocol says.

## 6. Comparator against the blind statement (item vi)

### 6.1 Controls (positive, changed statement, forbidden axiom) [COMPUTED, logs/control_*.log]

A separate Lake project controls/ (same toolchain, `packagesDir = "../repo/lean/.lake/packages"`, so the same
Mathlib oleans; manifest copied from the repository with the packagesDir adjusted) holds four one-theorem files,
all `import Mathlib`, namespace V0Control, theorem `two_mul_eq_add (n : ℕ) : 2 * n = n + n`:
ControlChallenge (`:= by sorry`), ControlSolution (`:= by ring`), ControlChallengeTampered (statement
`2 * n = n + n + 0`, `sorry`), ControlSolutionAxiom (`axiom v0_cheat : ∀ p : Prop, p`; proof `v0_cheat _`).
Built sandboxed (BUILD_EXIT=0), then three Comparator runs via run_comparator.sh (COMPARATOR_LANDRUN =
bin/landrun-sbx, COMPARATOR_LEAN4EXPORT and COMPARATOR_NANODA as in section 3, `enable_nanoda: true`,
permitted axioms propext/Classical.choice/Quot.sound, one leanlock slot):

    positive   (ControlChallenge vs ControlSolution):           "nanoda kernel accepts the solution" /
               "Lean default kernel accepts the solution" / "Your solution is okay!"      EXIT=0   21 s
    tampered   (ControlChallengeTampered vs ControlSolution):   "uncaught exception: Challenge and solution
               theorem statement do not match: 'V0Control.two_mul_eq_add'"                EXIT=1   19 s
    axiom      (ControlChallenge vs ControlSolutionAxiom):      "uncaught exception: Illegal axiom detected:
               'V0Control.v0_cheat'"                                                      EXIT=1   16 s

So at this toolchain the pipeline (sandboxed lake build of the challenge, lean4export, statement comparison,
axiom whitelist, Lean kernel replay, nanoda replay) accepts what it should and rejects both kinds of tamper.

### 6.2 The blind pair

The challenge of record is V0a's lv1/V0/blind/BlindChallenge.lean, md5 4cab7cece9cae7c3123fdb6af820a30c
(recorded by bb, REVIEW_V0a.md 57f4e5eb per the lead), read by me only after the build and the axiom audit were
done (sections 4-5). It was copied unchanged into bridge/BlindChallenge.lean (same md5) and compiled at the
external pin (Lean v4.35.0-rc2, Mathlib 065356127b1d) WITHOUT any edit: `lake build BlindChallenge` sandboxed,
"Built BlindChallenge (24s)", exactly the two expected `declaration uses sorry` warnings (lines 42 and 55),
all five sanity lemmas compile, EXIT=0 [logs/bridge_blind_build.log]. So item 4 of the lead's framing (any edit
needed for the pin must be recorded and checked by bb) is moot: the diff is empty.

The two challenge theorems, verbatim from the blind file:

    theorem riemannZeta_zero_density_39_17_with_multiplicity :
        ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
          ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞)
            ≤ ENNReal.ofReal (C * T ^ ((39 / 17 : ℝ) * (1 - σ) + ε))

    theorem riemannZeta_zero_density_39_17_distinct :
        ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
          (({ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0}.encard : ℕ∞) : ℝ≥0∞)
            ≤ ENNReal.ofReal (C * T ^ ((39 / 17 : ℝ) * (1 - σ) + ε))

How they differ from the repository's statement (section 7), exactly: (a) region: one-sided ordinates
`0 < Im ρ ≤ T` versus the repository's `|Im ρ| ≤ T` with `0 < Re ρ < 1`; (b) count: `tsum` in ℝ≥0∞ of
`analyticOrderAt` (ℕ∞) over the subtype of an inline set, or `Set.encard`, versus a `Finset.sum` of
`analyticOrderNatAt` (ℕ) over a `Set.Finite.toFinset`, cast to ℝ; (c) right side: `ENNReal.ofReal (C * T ^ ...)`
versus the real `C * T ^ ...`; (d) no `0 < C` conjunct in the blind form. These are formulation differences,
not differences of mathematical content; the repository's theorem implies both blind variants, and that
implication is what the bridge proves. Following the lead's framing, we did NOT compare the two Exprs and did
not tune the challenge: Comparator compares the blind challenge with our own restatement.

### 6.3 The bridge Solution (ours; separate file; kernel-checked) [PROVED]

bridge/BridgeSolution.lean (md5 9e244e88), 100 lines, in the Lake project bridge/ (toolchain v4.35.0-rc2,
`packagesDir = "../repo/lean/.lake/packages"`, and `[[require]] name = "math_collab" path = "../repo/lean"`
so that the repository copy is a path dependency and its already-built oleans are reused; manifest derived
from the repository's with the path package added). The file restates the two blind theorems BYTE-FOR-BYTE
(checked: the statement text from `theorem ...` to `:= by` was extracted from both files with awk and `diff`
reports no difference for either variant; both files have exactly `open Complex ENNReal` in force at the
theorems) and proves them from the external theorem. Quoted in full:

    /-
    V0b bridge Solution (LV-1, 2026-10-18). Restates the two BLIND challenge theorems of
    lv1/V0/blind/BlindChallenge.lean (md5 4cab7cec) byte-for-byte and proves them
    from the external repository's theorem `GuthMaynard.Improvement.global_density_uniform`
    (zeta-density-39-over-17-lean at ee2a8a32). The bridge runs ONE way: external theorem
    => blind statements. Nothing in the challenge was tuned toward the external statement.
    -/
    import Mathlib
    import GuthMaynard.Improvement.GlobalDensity
    
    open Complex ENNReal
    
    namespace V0Bridge
    open MathCollab.Density
    
    /-- The blind region (one-sided ordinates) is contained in the repository's finite zero
    set `zetaZeroFinset σ (-T) T` (both signs, open strip). Uses `1/2 ≤ σ` for `0 < Re ρ` and
    Mathlib's non-vanishing on `Re s ≥ 1` for `Re ρ < 1`. -/
    lemma region_subset {σ T : ℝ} (hσ : 1 / 2 ≤ σ) :
        {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0} ⊆
          (↑(zetaZeroFinset σ (-T) T) : Set ℂ) := by
      intro ρ hρ
      obtain ⟨h1, h2, h3, h4⟩ := hρ
      rw [Finset.mem_coe, mem_zetaDensityFinset]
      refine ⟨⟨h4, by linarith, ?_⟩, h1, ?_⟩
      · by_contra h
        exact riemannZeta_ne_zero_of_one_le_re (not_lt.mp h) h4
      · rw [abs_le]
        exact ⟨by linarith, h3⟩
    
    /-- On the repository's zero set the blind summand (`analyticOrderAt`, in `ℕ∞`, cast to
    `ℝ≥0∞`) equals the repository's multiplicity (`analyticOrderNatAt`, in `ℕ`), because the
    order is finite there (`zetaMultiplicity_cast`, proved in the repository). -/
    lemma summand_eq {σ T : ℝ} {ρ : ℂ} (hρ : ρ ∈ zetaZeroFinset σ (-T) T) :
        ((analyticOrderAt riemannZeta ρ : ℕ∞) : ℝ≥0∞) = (zetaMultiplicity ρ : ℝ≥0∞) := by
      have hne : ρ ≠ 1 := nontrivialZetaZero_ne_one (mem_zetaDensityFinset.mp hρ).1
      rw [← zetaMultiplicity_cast hne, ENat.toENNReal_coe]
    
    /-- The blind multiplicity count is at most the repository's `zetaDensityCount`. -/
    lemma blind_count_le (σ T : ℝ) (hσ : 1 / 2 ≤ σ) :
        ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
            ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞)
          ≤ (zetaDensityCount σ T : ℝ≥0∞) := by
      calc ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞)
            ≤ ∑' ρ : (↑(zetaZeroFinset σ (-T) T) : Set ℂ),
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞) :=
            ENNReal.tsum_mono_subtype
              (fun ρ : ℂ => ((analyticOrderAt riemannZeta ρ : ℕ∞) : ℝ≥0∞)) (region_subset hσ)
        _ = ∑ ρ ∈ zetaZeroFinset σ (-T) T, ((analyticOrderAt riemannZeta ρ : ℕ∞) : ℝ≥0∞) :=
            Finset.tsum_subtype' (zetaZeroFinset σ (-T) T)
              (fun ρ : ℂ => ((analyticOrderAt riemannZeta ρ : ℕ∞) : ℝ≥0∞))
        _ = ∑ ρ ∈ zetaZeroFinset σ (-T) T, (zetaMultiplicity ρ : ℝ≥0∞) :=
            Finset.sum_congr rfl (fun ρ hρ => summand_eq hρ)
        _ = (zetaDensityCount σ T : ℝ≥0∞) := by
            rw [zetaDensityCount, zetaSlabCount, Nat.cast_sum]
    
    /-- Distinct count ≤ multiplicity count (each counted zero has order ≥ 1). -/
    lemma encard_le_tsum (σ T : ℝ) :
        (({ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0}.encard : ℕ∞) : ℝ≥0∞)
          ≤ ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞) := by
      rw [Set.encard, ← ENNReal.tsum_one]
      refine ENNReal.tsum_le_tsum fun ρ => ?_
      have hρ1 : (ρ : ℂ) ≠ 1 := by
        intro h
        have := ρ.2.2.1
        rw [h, Complex.one_im] at this
        exact lt_irrefl _ this
      have hA : AnalyticAt ℂ riemannZeta ρ := analyticOn_riemannZeta ρ hρ1
      have h : 1 ≤ analyticOrderAt riemannZeta ρ :=
        Order.one_le_iff_ne_zero.mpr (hA.analyticOrderAt_ne_zero.mpr ρ.2.2.2.2)
      exact_mod_cast h
    
    end V0Bridge
    
    /-! ## The two blind challenge theorems, restated byte-for-byte -/
    
    theorem riemannZeta_zero_density_39_17_with_multiplicity :
        ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
          ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞)
            ≤ ENNReal.ofReal (C * T ^ ((39 / 17 : ℝ) * (1 - σ) + ε)) := by
      intro ε hε
      obtain ⟨C, _hC, h⟩ := GuthMaynard.Improvement.global_density_uniform hε
      refine ⟨C, fun σ T hσ hσ1 hT => ?_⟩
      calc ∑' ρ : {ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0},
              ((analyticOrderAt riemannZeta (ρ : ℂ) : ℕ∞) : ℝ≥0∞)
            ≤ (MathCollab.Density.zetaDensityCount σ T : ℝ≥0∞) := V0Bridge.blind_count_le σ T hσ
        _ = ENNReal.ofReal (MathCollab.Density.zetaDensityCount σ T : ℝ) :=
            (ENNReal.ofReal_natCast _).symm
        _ ≤ ENNReal.ofReal (C * T ^ ((39 / 17 : ℝ) * (1 - σ) + ε)) :=
            ENNReal.ofReal_le_ofReal (h σ T hσ hσ1 hT)
    
    theorem riemannZeta_zero_density_39_17_distinct :
        ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
          (({ρ : ℂ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0}.encard : ℕ∞) : ℝ≥0∞)
            ≤ ENNReal.ofReal (C * T ^ ((39 / 17 : ℝ) * (1 - σ) + ε)) := by
      intro ε hε
      obtain ⟨C, hC⟩ := riemannZeta_zero_density_39_17_with_multiplicity ε hε
      refine ⟨C, fun σ T hσ hσ1 hT => ?_⟩
      exact (V0Bridge.encard_le_tsum σ T).trans (hC σ T hσ hσ1 hT)
    
    #print axioms riemannZeta_zero_density_39_17_with_multiplicity
    #print axioms riemannZeta_zero_density_39_17_distinct

Typecheck history: three sandboxed `lake env lean BridgeSolution.lean` runs (logs/bridge_typecheck_{1,2,3}.log).
The first two failed only on higher-order unification of the summand in `Finset.tsum_subtype'` and
`ENNReal.tsum_mono_subtype` (the function argument had to be given explicitly); no proof idea changed. The third
run: EXIT=0 and

    'riemannZeta_zero_density_39_17_with_multiplicity' depends on axioms: [propext, Classical.choice, Quot.sound]
    'riemannZeta_zero_density_39_17_distinct' depends on axioms: [propext, Classical.choice, Quot.sound]

What the bridge uses from the repository: the theorem `global_density_uniform` itself, and three small facts
proved in lean/MathCollab/Density/ZetaCounting.lean about its counting apparatus (`mem_zetaDensityFinset`,
`nontrivialZetaZero_ne_one`, `zetaMultiplicity_cast`). From Mathlib: `riemannZeta_ne_zero_of_one_le_re`
(for Re ρ < 1), `ENNReal.tsum_mono_subtype`, `Finset.tsum_subtype'`, `ENat.toENNReal_coe`, `Nat.cast_sum`,
`ENNReal.ofReal_natCast`, `ENNReal.ofReal_le_ofReal`, `ENNReal.tsum_one`, `ENNReal.tsum_le_tsum`,
`analyticOn_riemannZeta`, `AnalyticAt.analyticOrderAt_ne_zero`, `Order.one_le_iff_ne_zero`. The direction is
one way, external theorem => blind statements; nothing is claimed about the converse. The distinct variant is
derived from the multiplicity variant via `encard_le_tsum` (the same argument as V0a's sanity lemma
`zetaZeroRegion_encard_le_tsum_analyticOrderAt`, re-proved here because the Solution must not import the Challenge).


### 6.4 Comparator + nanoda on the blind pair [COMPUTED, logs/blind_positive.log, logs/blind_tampered.log]

Config bridge/cfg_blind.json (md5 40cf35f6): challenge_module BlindChallenge, solution_module BridgeSolution,
theorem_names [riemannZeta_zero_density_39_17_with_multiplicity, riemannZeta_zero_density_39_17_distinct],
permitted_axioms [propext, Classical.choice, Quot.sound], enable_nanoda true. Run with run_comparator.sh from
bridge/ (profile v2, TMPDIR narrowed, landrun-sbx 79ec91f2, Comparator 39bf35f5..., lean4export 3898472f...,
nanoda c6796ae8...), under one leanlock slot:

    START 17:54:01 UTC
    Building BlindChallenge ... Build completed successfully (8932 jobs).
    Exporting #[Quot, ..., riemannZeta_zero_density_39_17_with_multiplicity, riemannZeta_zero_density_39_17_distinct,
               propext, Classical.choice, Quot.sound, Nat.add, ... ] from BlindChallenge
    Building BridgeSolution ... Build completed successfully (9455 jobs).
    Exporting #[... the same two theorem names ...] from BridgeSolution
    Running nanoda kernel on solution
    nanoda kernel accepts the solution
    Running Lean default kernel on solution.
    Lean default kernel accepts the solution
    Your solution is okay!
    244.17 real   276.17 user   29.19 sys     maximum resident set size 7 334 035 456 (7.33 GB)     EXIT=0
    END 17:58:06 UTC

So: the blind challenge's two statements and our restatement are syntactically identical after elaboration
at the external pin (no instance-path mismatch arose: the Solution's import closure, which includes the whole
repository plus Mathlib, elaborates `analyticOrderAt riemannZeta ρ` along the same instance path as the
Mathlib-only Challenge; had it not, Comparator would have printed "statement do not match", as it did for the
tampered control). The full transitive closure of the two proofs (the repository's 39/17 theorem, its ~800
supporting modules, the vendored material and the Mathlib it uses) uses only propext, Classical.choice and
Quot.sound, and is accepted by the Lean kernel on a fresh replay and by nanoda, an independent kernel.

Negative control on the real pair [COMPUTED, logs/blind_tampered.log]: bridge/BlindChallengeTampered.lean is the
blind file with the four occurrences of `(39 / 17 : ℝ)` replaced by `(2 : ℝ)` (diff in the log of this memo's
commands; md5 4b110d87), config cfg_blind_tampered.json (md5 01f51854) otherwise identical. Result:

    Building BlindChallengeTampered ... Build completed successfully (8932 jobs).
    Building BridgeSolution ... Build completed successfully (9455 jobs).
    uncaught exception: Challenge and solution theorem statement do not match:
        'riemannZeta_zero_density_39_17_with_multiplicity'
    135.20 real     maximum resident set size 7 333 953 536     EXIT=1     (17:58:06-18:00:22 UTC)

So the acceptance in the positive run is not vacuous: a one-token change to the challenged exponent is rejected.

### 6.5 What the sandboxed runs touched under /private/tmp [COMPUTED]

Window marker out/window_marker_v2 (13:50:41 local = 17:50:41 UTC), set before the first v2 run. After the last
sandboxed run (the Axioms2 scratch run, 18:03:25 UTC), `find [scratch directory] -newer out/window_marker_v2
-type f`, excluding this session's own task-output directory ([session ref]-...), lists 11 files, all under
[scratch directory] (a git
object store: `index`, `refs/heads/main`, nine `objects/xx/...`), owner root, mtimes 13:57:18, 13:59:03 and
14:02:48-49 local. That directory is the Claude Code harness's edit-diff snapshot repository for THIS session's
primary working directory (its tracked tree is [local path]]/memory: MEMORY.md and the
memory files), and the three mtimes coincide with my own unsandboxed Bash calls that wrote files (verify.md edits
at 13:57 and 14:00, logs/lv_arith.txt at 13:58:44, scratch/Axioms2.lean at 14:02:49). The harness writes those
snapshots as uid 0 outside any sandbox (this agent's shell runs as root: `id -u` = 0, which is also why some
files under logs/ and [temp dir] are owned by root). Nothing in [scratch directory] was written by a
sandboxed process: the self-test shows such writes are denied, and no other session's directory changed in the
window (count of modified files outside bash-edit-diff and outside this session's own directory: 0). The
dedicated [temp dir] contains only my probe and the awk extracts of sections 6.3 and 9.7; Lean left no
temp files there.

Scope of this check, stated plainly (bb's wording point): it covers only the v2 window (from 17:50 UTC). The main
repository build (section 4), the axiom scratch run, the controls and the first BlindChallenge compile ran under
profile v1, which allowed writes to all of /private/tmp, and no equivalent listing was taken for that window. The
residual risk is negligible for a reason independent of the profile: the built tree contains no IO-capable
construct (section 5.2: no `#eval`, `initialize`, `run_cmd`/`run_elab` (the one `run_cmd` is in
verification/TrustReplay.lean, which is outside the Lake project and was not built or run), `macro_rules`, `elab`,
`implemented_by`, `extern`, or `unsafe`), lake itself writes only under the project's .lake and TMPDIR, and
network was denied throughout under both profiles.



## 7. Statement fidelity: what the Lean theorem says

The 39/17 theorem at the pinned commit, printed by `#check`/`#print` in our scratch run [PROVED/COMPUTED,
logs/axioms.log; source lean/GuthMaynard/Improvement/GlobalDensity.lean:14-17]:

    theorem GuthMaynard.Improvement.global_density_uniform : ∀ {ε : ℝ}, 0 < ε →
      ∃ C, 0 < C ∧ ∀ (σ T : ℝ), 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
        ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (39 / 17 * (1 - σ) + ε)

with (lean/MathCollab/Density/ZetaCounting.lean:16-84; `#print` output in logs/axioms.log)

    zetaDensityCount σ T      := zetaSlabCount σ (-T) T                                   : ℕ
    zetaSlabCount σ a b       := ∑ ρ ∈ zetaZeroFinset σ a b, zetaMultiplicity ρ
    zetaZeroFinset σ a b      := (zetaZeroRegion_finite σ a b).toFinset                   : Finset ℂ
    zetaZeroRegion σ a b      := {ρ | IsNontrivialZetaZero ρ ∧ σ ≤ ρ.re ∧ a ≤ ρ.im ∧ ρ.im ≤ b}
    IsNontrivialZetaZero ρ    := riemannZeta ρ = 0 ∧ 0 < ρ.re ∧ ρ.re < 1
    zetaMultiplicity ρ        := analyticOrderNatAt riemannZeta ρ                          : ℕ

So N(σ, T) here is: the sum, over the (proved finite) set of zeros ρ of Mathlib's `riemannZeta` with
0 < Re ρ < 1, σ ≤ Re ρ and -T ≤ Im ρ ≤ T, of the analytic order of vanishing (as a natural number). Points to
note, all read from the source:
- ζ is Mathlib's `riemannZeta` (ZetaCounting.lean imports Mathlib.NumberTheory.LSeries.ZetaZeros); no local ζ.
- Both ordinate signs are counted (|Im ρ| ≤ T). bb (V0b wording) notes that TTY Def. 37 and Guth-Maynard (1.2)
  also use |Im ρ| ≤ T, so this IS the classical N(σ, T), not twice it; the blind challenge's one-sided
  0 < Im ρ ≤ T is the smaller count, and the bridge direction (external ⇒ blind) is the one that needs the inclusion.
- Multiplicity: `analyticOrderNatAt` is `(analyticOrderAt f z).toNat`, which sends ⊤ to 0. The repository proves
  the order is never ⊤ at a nontrivial zero (`zeta_analyticOrder_ne_top`, ZetaCounting.lean:23) and is ≥ 1
  (`zetaMultiplicity_pos`, :38), so the ℕ-valued count is the genuine multiplicity; and the Finset is the
  `toFinset` of a proved-finite set, so the count cannot be vacuously small. Our bridge (section 6) uses exactly
  these two facts to pass to V0a's `analyticOrderAt`/`ℝ≥0∞` formulation, in which vacuity is impossible by
  construction.
- Quantifiers: ∀ ε > 0, ∃ C > 0, ∀ σ ∈ [1/2, 1], ∀ T ≥ 2. C depends on ε only. There are no hypotheses
  beyond these and no instance arguments.
- The exponent is `39 / 17 * (1 - σ) + ε` over ℝ (real numerals 39 and 17; `T ^ ·` is `Real.rpow`).

Where the 39/17 is assembled [CITED-READ, lean/GuthMaynard/Improvement/GlobalDensityIngham.lean:16-44 and
CombinedDensityCurve.lean:20-28; this is a reading of the import structure, not a mathematical audit]:
`global_density_uniform := global_density_uniform_of_ingham ingham_lower_density hε`, and
`global_density_fixed_sigma_of_ingham` splits σ into four cases, each bounded by 39/17 (1-σ) via
`global_density_coefficient_comparisons` / `nlinarith`:

    σ ≤ 9/13          ingham_lower_density      exponent 3(1-σ)/(2-σ)      (NativeIngham.lean; "classical endpoint density")
    9/13 < σ ≤ 5/7    short_density             exponent 18(1-σ)/(7σ+3)    (WeakShortDensity.lean; built on the
                                                                             middle-range large-values theorem)
    5/7 < σ ≤ 3/4     upper_density             exponent (9/4)(1-σ)
    3/4 < σ           zeta_density_bound        exponent 2(1-σ)            (MathCollab.Density.DensityTheorem.lean:16, from the
                                                                             Weyl bound; NOT the twelfth-moment lemma, which
                                                                             only the curve theorems use; see 7.2 and 9.1)

(Correction after bb's V0b-B1: an earlier version of this table put the twelfth-moment lemma in the 3/4 < σ row; the
headline route uses `zeta_density_bound`, the Weyl-bound lemma with exponent 2(1-σ). Pre-edit copy out/verify_pre_v2.md.)
39/17 = 3/(2 - 9/13) is Ingham's value at the crossover 9/13, and the piece that makes the maximum sit at 9/13
rather than at Guth-Maynard's 7/10 is `short_density` on (9/13, 5/7], whose exponent 18(1-σ)/(7σ+3) comes from
`GuthMaynard.Improvement.middle_range_large_values` (MiddleLargeValues.lean:14): for N^{6/5} ≤ T ≤ N^{5/3},
|W| ≤ C_ε N^ε (N^2/V^2 + N^{18/7} T^{6/7}/V^4). That estimate is the claimed new input; the mathematical reading
of where it comes from is V0's item 4 for the lead/bb, not part of this build track.

### 7.1 Which kind of new input it is (the lead's (a)/(b)/(c), from L1 item 5; reading only, not the verdict)

L1 (largevalues.md 339cd93a, section 2.3 and item 5, CITED-READ; corrected by bb, REVIEW_L1 f5abcfef L1-B1, as relayed
by the lead) shows that C1, i.e. LV(σ, 17/13) ≤ 3 - 3σ on (9/13, 46/65), SUFFICES for a uniform 39/17 (PROVED via TTY
Cor. 43); the converse is TTY's Heuristic 54 / (44) discussion, which TTY call not fully rigorous, so C1 is the natural
input within Cor. 41-43, not a necessary one. The lead's classification of possible inputs: (a) C1 or something stronger
(a new large-value estimate at τ = 17/13); (b) a ζ-specific large-value input at τ ≈ 34/13; (c) a zero-detection device
outside TTY Cor. 43.

The repository's input is of kind (a). It lives in lean/GuthMaynard/Improvement/Target.lean:18
(`CandidateMiddleRangeEstimate`, the statement) and MiddleLargeValues.lean:14 (`middle_range_large_values`, the
proof, assembled from `middle_large_values_low` and `middle_large_values_high`; its dependency files are the
Middle*/Cubic*/Amplifier*/Ordinary* modules under Improvement/). It is coefficient-agnostic (any `a : ℕ → ℂ` with
‖a n‖ ≤ 1 on (N, 2N]; well-separated points W in a window of length T; `|D(t)| ≥ V`), and it reads, for
N^{6/5} ≤ T ≤ N^{5/3}:

    |W| ≤ C_ε N^ε ( N^2 / V^2 + N^{18/7} T^{6/7} / V^4 ).

In TTY's normalisation (T = N^τ, V = N^σ) this is LV(σ, τ) ≤ max(2 - 2σ, 18/7 + 6τ/7 - 4σ) on τ ∈ [6/5, 5/3].
Exact arithmetic [COMPUTED, logs/lv_arith.txt; Python Fractions]:
- At τ = 17/13 the τ-term is 48/13 - 4σ, and 48/13 - 4σ ≤ 3 - 3σ iff σ ≥ 9/13. So the estimate implies C1 on
  [9/13, 46/65], with equality at σ = 9/13 (both 12/13) and strictly stronger inside: at σ = 7/10 it gives
  58/65 against C1's 9/10 (better by 1/130) and against min(MVT, GM) = 59/65 (L1 l.143) by 1/65; at σ = 46/65
  it gives 56/65 against 57/65. Against GM's τ-term at 17/13 (241/65 - 4σ, L1 l.143) it is 240/65 - 4σ:
  the same σ-slope (-4) and exactly N^{1/65} better, for every σ.
- Its density conversion agrees with TTY Cor. 43's heuristic A ≤ 3/τ0: solving 18/7 + 6τ0/7 - 4σ = 3 - 3σ gives
  τ0 = (3 + 7σ)/6 ∈ [6/5, 5/3] for σ ∈ [9/13, 5/7], and 3/τ0 = 18/(7σ + 3), which is exactly the repository's
  `short_density` exponent 18(1-σ)/(7σ+3) on (9/13, 5/7]; 18/(7σ+3) ≤ 39/17 iff σ ≥ 9/13, equality at 9/13.
- It is never below 2 - 2σ (the max keeps Montgomery's shape), so KT-LV1 item 5's extremal-example clause is not
  triggered on its face; the τ-term is above the trivial τ + 2 - 4σ by (4 - τ)/7 > 0.

What this reading does NOT do: it does not audit the proof of `middle_range_large_values` (the chain's own
docstrings speak of a "truncated fourth moment in the full middle range", "classical bad-cell terms", a
"sixth-power contribution" and "packing"; MiddleFourthMoment.lean, MiddleLargeValueBranches.lean,
MiddleLowLargeValues.lean). The kernel has checked that proof; where its gain over Guth-Maynard comes from
mathematically is the reading that KT-LV1 item 4 / gate (a) asks of the lead and bb, and L1's statement that
"I know no method for [C1]" now has a kernel-checked counterexample to examine. ζ-specificity (item 4): the
estimate itself is coefficient-agnostic, so the ζ-step of the density bound is in the detector/mollifier layer
(WeakShortDensity.lean imports ShortTypeICount, WeakTypeIICount, ShortDetectorCounting), as L1 item 5 expects.

### 7.2 L0's item 10: the sigma > 3/4 branches (the lead's five questions) [PROVED/COMPUTED, logs/axioms2.log]

L0 reports (baseline.md dd260879 item 10, CITED by the lead) that the σ > 3/4 part of the 39/17 proof goes through
`MathCollab.Density.zeta_density_bound` (A ≤ 2 for all σ > 3/4, i.e. the density hypothesis on (3/4, 1)) and the
curve's (3/4, 1] branch through `Stronger.stronger_density_bound_native` (A ≤ 3/(2σ) for all σ > 3/4), both far
beyond the published record (Bourgain: DH from 25/32; TTY Table 2: 3/(2σ) from 1867/2347). Checked with a second
scratch file (scratch/Axioms2.lean, sandboxed `lake env lean`, EXIT=0):

1. The Weyl bound is PROVED inside the development, not assumed. `MathCollab.Density.actual_zeta_weyl_input :
   ∀ {η₀ : ℝ}, 0 < η₀ → ∃ C, 0 < C ∧ ∀ t : ℝ, ‖riemannZeta (1/2 + t I)‖ ≤ C (1 + |t|)^(1/6 + η₀)` (WeylInput.lean:13),
   obtained from `WeylPort.exists_riemannZeta_critical_weyl_all_heights : ∀ {ε}, 0 < ε → ∃ C, 0 < C ∧ ∀ t,
   ‖riemannZeta (criticalPoint t)‖ ≤ C (max 1 |t|)^(1/6 + ε)` with `criticalPoint t := 1/2 + t I`
   (WeylPort/Reflection.lean:12). Axioms of both: [propext, Classical.choice, Quot.sound]. The density theorem
   `zeta_density_bound {σ ε} (3/4 < σ) (0 < ε) : ∃ C, 0 < C ∧ ∀ T, 2 ≤ T → zetaDensityCount σ T ≤ C T^(2(1-σ)+ε)`
   is `zeta_density_bound_of_weyl` applied with η₀ = 1/96 to that theorem; `zeta_density_bound_of_weyl` takes the
   Weyl bound as an explicit hypothesis (`∀ t, ‖riemannZeta (1/2 + t I)‖ ≤ Cw (1+|t|)^(1/6+η₀)`, with 0 ≤ η₀ < 1/48),
   and that hypothesis is discharged. Axioms: standard, for both.
2. The twelfth-moment statement is PROVED, not assumed. `Stronger.zeta_twelfth_physical_native : ∀ ε, 0 < ε →
   ∃ K, 0 < K ∧ ∀ᶠ T in atTop, ∫ t in Icc 0 (3T), zetaMomentCriticalNorm t ^ 12 ≤ K T^(2+ε)` with
   `zetaMomentCriticalNorm t := ‖riemannZeta (1/2 + t I)‖` (Stronger/CriticalMoment.lean:19), i.e. Heath-Brown's
   twelfth-moment bound ∫_0^{3T} |ζ(1/2+it)|^{12} dt ≪ T^{2+ε} for large T; proved via `zeta_twelfth_dyadic_native`
   and `zeta_twelfth_physical_of_dyadic`. `stronger_density_bound_of_twelfth_moment` takes exactly this as a
   hypothesis and `stronger_density_bound_native` discharges it (σ ≥ 1 handled separately by the zero count being 0).
   Axioms: standard.
3. The top theorem has no hypothesis or argument beyond ε (and σ, T under the ∀). Its full type with
   `pp.explicit` (logs/axioms2.log, quoted in part): `∀ {ε : Real}, @LT.lt Real Real.instLT 0 ε → ∃ C, And (0 < C)
   (∀ (σ T : Real), 1/2 ≤ σ → σ ≤ 1 → 2 ≤ T → @Nat.cast Real Real.instNatCast (zetaDensityCount σ T) ≤ C * T ^ (39/17 * (1-σ) + ε))`,
   all instances the standard Real ones (Real.instLT, Real.instLE, Real.instNatCast, Real.instPow,
   instOfNatAtLeastTwo ...); no instance arguments, no implicit arguments other than ε.
4. Quantifier order is ∀ε ∃C ∀σ ∀T with C depending on ε only (the fixed-σ curve theorems let C depend on σ, as
   the README says, but the 39/17 theorem does not). The region is 0 < Re ρ < 1, σ ≤ Re ρ, -T ≤ Im ρ ≤ T, weighted by
   `analyticOrderNatAt`, exactly as L0 read it. |Im| ≤ T versus the blind 0 < Im ≤ T does not matter for the
   bridge: the blind region is a subset of the repository's (section 6.3, `region_subset`), and the direction of
   the bridge (external ⇒ blind) is the one that needs the subset.
5. `#print axioms`: zeta_density_bound, zeta_density_bound_of_weyl, actual_zeta_weyl_input,
   WeylPort.exists_riemannZeta_critical_weyl_all_heights, stronger_density_bound_native,
   stronger_density_bound_of_twelfth_moment, zeta_twelfth_physical_native, and also ingham_lower_density,
   short_density, upper_density: every one is [propext, Classical.choice, Quot.sound].

What this means, stated carefully. The Lean kernel and nanoda accept, with standard axioms and Mathlib's
`riemannZeta`, the statements "N(σ, T) ≤ C_{σ,ε} T^{2(1-σ)+ε} for every σ > 3/4" and "N(σ, T) ≤ C_{σ,ε}
T^{3(1-σ)/(2σ)+ε} for every σ > 3/4", as lemmas of the closure of the 39/17 theorem. I looked for a way in which
these statements could mean less than they say and found none: ζ is Mathlib's (the bridge's `region_subset`
unifies the repository's `riemannZeta ρ = 0` with the blind file's, which imports only Mathlib), the count is a
`Finset.sum` over the `toFinset` of the full zero set in the region with the analytic order (never ⊤, proved) as
weight, T ≥ 2 is real, the exponent is a real `rpow`. So either these two lemmas are genuinely new theorems
(the density hypothesis on (3/4, 25/32), and A ≤ 3/(2σ) on (3/4, 1867/2347), neither of which contradicts any
known theorem or example: both are implied by RH, and no unconditional lower bound on N(σ, T) is known for
σ > 1/2), or there is an unsoundness in Lean v4.35.0-rc2's kernel AND in nanoda AND consistency of Mathlib at
065356127b1d, which I have no evidence for. The kernel does not tell us which; the mathematical read of these
two chains (Weyl bound ⇒ DH on (3/4, 1) is not Ingham's convexity theorem, which would give 8/3 (1-σ) from c = 1/6;
twelfth moment ⇒ 3/(2σ) likewise exceeds what TTY record from that input) is the reading KT-LV1 item 1/4 asks of
the lead and bb, and is NOT done here. I flag it as the single most important thing for bb to look at: the
repository's README does not mention that these intermediate results exceed the literature. The 39/17 theorem
needs them only on (3/4, 1], where what the record (TTY Table 2, as reproduced by L0) gives relative to 39/17 is for
L0/L2 to state; bb (REVIEW_V0b fde6668c) states that the published record already gives A ≤ 20/9 < 39/17 on
(3/4, 1], so the TRUTH of the headline there does not need `zeta_density_bound`; only the repository's proof uses it.
For the headline claim, the new input at σ ∈ (9/13, 46/65) is the large-value estimate of 7.1; on [5/7, 3/4] the
headline uses `upper_density` (WeakUpperDensity.lean:51, which proves the 39/17 exponent directly there, not 9/4); and
on (3/4, 1] it uses exactly ONE over-strong lemma, `zeta_density_bound`. The second over-strong lemma,
`stronger_density_bound_native` (twelfth moment, 3(1-σ)/(2σ)), is NOT in the 39/17 theorem's dependency cone
(9.1); it enters only the fixed-σ curve theorems.

## 8. Outcome (item vii)

**VERIFIED, with an extraordinary-claim caveat: kernel-checked, not refereed** (bridge-verified, in the lead's and
bb's framing; trust base as in section 0 and the "Trust base, named" item below): the Lean theorem `GuthMaynard.Improvement.global_density_uniform`
at mrklwk/zeta-density-39-over-17-lean commit ee2a8a32be49a4f73c7386e9dffdea24d7e3d8c0, built from source in a
network-denied sandbox on Lean v4.35.0-rc2 with unpatched upstream Mathlib 065356127b1d, proves

    ∀ ε > 0, ∃ C > 0, ∀ σ ∈ [1/2, 1], ∀ T ≥ 2:  N(σ, T) ≤ C T^{(39/17)(1-σ)+ε}

with N(σ, T) the multiplicity-weighted count of zeros of Mathlib's riemannZeta with 0 < Re ρ < 1, σ ≤ Re ρ,
|Im ρ| ≤ T; its axioms are exactly propext, Classical.choice, Quot.sound; and our kernel-checked one-way bridge
(section 6.3) derives from it both of V0a's blind statements, variant 1 (with multiplicity, via `analyticOrderAt`
in ℝ≥0∞) and variant 2 (distinct zeros, `Set.encard`), which Comparator accepted against the blind challenge with
both the Lean kernel and nanoda (section 6.4), while a tampered challenge was rejected. Since variant 1 is the one
with multiplicity, this is VERIFIED and not "STATEMENT DIFFERS (distinct zeros only)".

Evidence, in ten lines:
1. Pinned copy at ee2a8a32 (clean, SHA256SUMS all OK); lakefile.toml declarative; manifest = 9 upstream packages at
   full hashes; deps fetched with git only and HEADs all equal the manifest revs; Mathlib checkout clean at 065356127b1d.
2. Sandbox: sandbox-exec, network denied (DNS and IP), writes confined; self-tests v1 and v2 in logs/.
3. Toolchain v4.35.0-rc2 (commit 11acb17e); Comparator tag v4.35.0-rc2 = 32bd61da; lean4export 6cea9778; nanoda 3a240721.
4. Controls: positive accepted by both kernels; tampered statement rejected; forbidden axiom rejected.
5. Build: 826 project modules, 9762 jobs, EXIT=0, 408 s, 4.93 GB max RSS, under leanlock, network denied.
6. #print axioms on the nine top-level theorems and on the eight σ > 3/4 / branch lemmas: all standard.
7. Grep: 4 sorry (all in the repository's own Challenge stubs), 0 native_decide/implemented_by/extern/unsafe/axiom/opaque.
8. Blind challenge 4cab7cec compiles at the pin with no edit; restatement byte-identical; bridge 100 lines, one way,
   axioms standard.
9. Comparator + nanoda: "Your solution is okay!" on the blind pair (244 s, 7.33 GB RSS); tampered pair rejected.
10. Statement fidelity read from source (section 7): Mathlib ζ, honest count, ∀ε ∃C ∀σ ∀T.

Separately extraordinary component, flagged as bb asked: `MathCollab.Density.zeta_density_bound` (DensityTheorem.lean:16),
the density hypothesis at every σ > 3/4 from the proved Weyl bound, IS in the headline's dependency cone and was
kernel-checked twice (9.1, 9.6) and bridged to a blind statement of its own (9.7). The 39/17 headline does not
mathematically need it: on (3/4, 1] the published record already gives A ≤ 20/9 < 39/17 (bb, REVIEW_V0b); only the
repository's proof routes through it.

Not established here (and said plainly):
- Nothing about the TRUTH of the mathematics beyond what the kernel certifies; in particular no hand audit of
  `middle_range_large_values` (the (a)-type new input, 7.1) or of the σ > 3/4 lemmas that exceed the
  literature (7.2, 9). The latter is the thing to look at first.
- No sandbox is a security proof: sandbox-exec is deprecated-but-functional Apple tooling, not landrun; the shell
  that ran everything is root.
- Trust base, named: the official Lean v4.35.0-rc2 release (kernel + elaborator; the Comparator and lean4export
  binaries were built with it), nanoda 3a240721 as the second kernel, Mathlib at 065356127b1d as the source of all
  definitions (riemannZeta, analyticOrderAt/NatAt, Set.Finite.toFinset, ENNReal, rpow), and the Mathlib OLEAN CACHE
  from cache.mathlib.org: the kernel replay re-checks every proof in the export, but the definitions and statements on
  BOTH sides (challenge and solution) are taken from the cached oleans, not re-elaborated from Mathlib source. A
  tampered cache could change what a statement means without failing the replay; we trusted it (Comparator's README
  permits this) and did not rebuild Mathlib from source.
- The repository's own Challenge.lean/comparator.json were not used for the verdict (noted only: four `sorry`
  stubs there, Solution proves them from the same theorems; the repo's VERIFICATION.json claims a 15-root fresh
  replay with the same three axioms, which we did not re-run).
- The recorded Table 2 comparison, where 39/17 is new, is L0/L2's; the stop rule and gate are the lead's.
- KT-LV1 items 0-5 and 7 are not scored here; item 6 (independent check, Lean protocol) is what this memo does.
- conjecture1_proved = False. A zero-density bound, even this one, is not N(σ, T) = 0.

## 9. Extraordinary-claim checks (asked by the lead and bb after L0's item 10 and bb's REVIEW_L0_item10 6fc8477a)

Pre-edit copy of the memo before this section: out/verify_pre_v2.md (md5 632df0e9).

### 9.1 Dependency closure of the 39/17 theorem [COMPUTED, logs/closure.log; our own closure walker scratch/Closure.lean, run sandboxed]

The walker collects `getUsedConstantsAsSet` transitively (plus inductive siblings and constructors) from the
environment that imports the built modules. Results:

    closure of GuthMaynard.Improvement.global_density_uniform:  80 352 constants
      MathCollab.Density.zeta_density_bound                      IN
      MathCollab.Density.zeta_density_bound_of_weyl              IN
      MathCollab.Density.actual_zeta_weyl_input                  IN
      WeylPort.exists_riemannZeta_critical_weyl_all_heights      IN
      GuthMaynard.Improvement.middle_range_large_values          IN
      GuthMaynard.Improvement.{ingham_lower_density, short_density, upper_density}   IN
      MathCollab.Density.Stronger.stronger_density_bound_native  not in
      MathCollab.Density.Stronger.zeta_twelfth_physical_native   not in
      sorryAx, Lean.ofReduceBool                                 not in
      axioms in closure: [Classical.choice, propext, Quot.sound]; unsafe/partial declarations: 0
      by namespace: MathCollab.Density 1008, GuthMaynard 1948, WeylPort 53, Mathlib.* 389 (private/aux names), other 76 954 (Mathlib and core)

    closure of GuthMaynard.Improvement.combined_density_curve (the piecewise curve, NOT the 39/17 theorem): 82 977 constants
      stronger_density_bound_native, stronger_density_bound_of_twelfth_moment, zeta_twelfth_physical_native   IN
      zeta_density_bound, upper_density                                                                      not in
      axioms: the same three; unsafe/partial: 0

    closure of MathCollab.Density.zeta_density_bound alone: 67 770 constants (MathCollab.Density 720, WeylPort 53, GuthMaynard 0); axioms: the same three
    closure of GuthMaynard.Improvement.middle_range_large_values alone: 68 870 constants (GuthMaynard 910, MathCollab.Density 360, no riemannZeta); axioms: the same three

So: YES, `zeta_density_bound` (the density hypothesis for every σ > 3/4) IS in the dependency cone of the 39/17
theorem, and the kernel checked it as part of that cone. `stronger_density_bound_native` (A ≤ 3/(2σ)) is NOT in
the 39/17 cone; it is in the cone of the fixed-σ piecewise curve `combined_density_curve` and of the Solution
module's `full_curve`/`uniform_away_boundary` (not bridged here). The σ > 3/4 route of the 39/17 proof is:
`global_density_uniform := global_density_uniform_of_ingham ingham_lower_density` →
`global_density_fixed_sigma_of_ingham` (GlobalDensityIngham.lean:16-44), whose fourth case `¬ σ ≤ 3/4` is
`zeta_density_bound (lt_of_not_ge hupper) hε` followed by `rpow_le_rpow_of_exponent_le` with `nlinarith`
(2(1-σ) ≤ (39/17)(1-σ)). Its third case (5/7, 3/4] is `upper_density` (WeakUpperDensity.lean:51), which proves
the 39/17 exponent directly on [5/7, 3/4] (not 9/4; 9/4 is `upper_curve_density`, curve only).

### 9.2 Exact Lean statements, verbatim from `#check` (logs/axioms2.log), with every binder

    @MathCollab.Density.zeta_density_bound : ∀ {σ ε : ℝ},
      3 / 4 < σ → 0 < ε → ∃ C, 0 < C ∧ ∀ (T : ℝ), 2 ≤ T →
        ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (2 * (1 - σ) + ε)

    @MathCollab.Density.zeta_density_bound_of_weyl : ∀ {σ ε η₀ Cw : ℝ},
      3 / 4 < σ → 0 < ε → 0 ≤ η₀ → η₀ < 1 / 48 → 0 ≤ Cw →
        (∀ (t : ℝ), ‖riemannZeta (1 / 2 + ↑t * Complex.I)‖ ≤ Cw * (1 + |t|) ^ (1 / 6 + η₀)) →
          ∃ C, 0 < C ∧ ∀ (T : ℝ), 2 ≤ T → ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (2 * (1 - σ) + ε)

    @MathCollab.Density.actual_zeta_weyl_input : ∀ {η₀ : ℝ},
      0 < η₀ → ∃ C, 0 < C ∧ ∀ (t : ℝ), ‖riemannZeta (1 / 2 + ↑t * Complex.I)‖ ≤ C * (1 + |t|) ^ (1 / 6 + η₀)

    @WeylPort.exists_riemannZeta_critical_weyl_all_heights : ∀ {ε : ℝ},
      0 < ε → ∃ C, 0 < C ∧ ∀ (t : ℝ), ‖riemannZeta (WeylPort.criticalPoint t)‖ ≤ C * max 1 |t| ^ (1 / 6 + ε)
      with  WeylPort.criticalPoint (t : ℝ) : ℂ := (1/2 : ℂ) + (t : ℂ) * I          (WeylPort/Reflection.lean:12)

    @MathCollab.Density.Stronger.stronger_density_bound_native : ∀ {σ ε : ℝ},
      3 / 4 < σ → 0 < ε → ∃ C, 0 < C ∧ ∀ (T : ℝ), 2 ≤ T →
        ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (3 * (1 - σ) / (2 * σ) + ε)

    @MathCollab.Density.Stronger.stronger_density_bound_of_twelfth_moment : ∀ {σ ε : ℝ},
      3 / 4 < σ → σ < 1 → 0 < ε →
        (∀ (ν : ℝ), 0 < ν → ∃ D, 0 < D ∧ ∀ᶠ (T : ℝ) in Filter.atTop,
            ∫ (t : ℝ) in Set.Icc 0 (3 * T), MathCollab.Density.Stronger.zetaMomentCriticalNorm t ^ 12 ≤ D * T ^ (2 + ν)) →
          ∃ C, 0 < C ∧ ∀ (T : ℝ), 2 ≤ T → ↑(MathCollab.Density.zetaDensityCount σ T) ≤ C * T ^ (3 * (1 - σ) / (2 * σ) + ε)

    MathCollab.Density.Stronger.zeta_twelfth_physical_native : ∀ (ε : ℝ), 0 < ε → ∃ K, 0 < K ∧
      ∀ᶠ (T : ℝ) in Filter.atTop, ∫ (t : ℝ) in Set.Icc 0 (3 * T), MathCollab.Density.Stronger.zetaMomentCriticalNorm t ^ 12 ≤ K * T ^ (2 + ε)
      with  zetaMomentCriticalNorm (t : ℝ) : ℝ := ‖riemannZeta (((1 / 2 : ℝ) : ℂ) + (t : ℂ) * Complex.I)‖   (Stronger/CriticalMoment.lean:19)

    @GuthMaynard.Improvement.middle_range_large_values : CandidateMiddleRangeEstimate, which unfolds (Target.lean:18) to
      ∀ ε : ℝ, 0 < ε → ∃ C : ℝ, 0 < C ∧ ∀ (N T V t₀ : ℝ) (a : ℕ → ℂ) (W : Finset ℝ),
        2 ≤ N → N ^ (6/5 : ℝ) ≤ T → T ≤ N ^ (5/3 : ℝ) → 0 < V →
        (∀ n ∈ Finset.Ioc ⌊N⌋₊ ⌊2 * N⌋₊, ‖a n‖ ≤ 1) → (∀ t ∈ W, t₀ ≤ t ∧ t ≤ t₀ + T) →
        (∀ t ∈ W, ∀ u ∈ W, t ≠ u → 1 ≤ |t - u|) → (∀ t ∈ W, V ≤ ‖boundedPolynomial N a t‖) →
        (W.card : ℝ) ≤ C * N ^ ε * (N ^ 2 / V ^ 2 + N ^ (18/7 : ℝ) * T ^ (6/7 : ℝ) / V ^ 4)
      with  boundedPolynomial N a t := ∑ n ∈ Finset.Ioc ⌊N⌋₊ ⌊2 * N⌋₊, a n * Complex.exp (((t * Real.log ((n : ℝ) / N) : ℝ) : ℂ) * Complex.I)

Meaning of every defined constant down to Mathlib primitives: `zetaDensityCount`, `zetaSlabCount`, `zetaZeroFinset`,
`zetaZeroRegion`, `IsNontrivialZetaZero`, `zetaMultiplicity` as unfolded in section 7 (all terminate in Mathlib's
`riemannZeta`, `Complex.re/im`, `Set.Finite.toFinset`, `Finset.sum`, `analyticOrderNatAt`); `criticalPoint` and
`zetaMomentCriticalNorm` as above (Mathlib's `riemannZeta`, `norm`, `Complex.I`); `boundedPolynomial` as above
(Mathlib's `Finset.Ioc`, `Nat.floor`, `Complex.exp`, `Real.log`). All implicit arguments are the real parameters
shown in braces; there are no instance arguments in any of these statements (the `pp.explicit` print of the top
theorem in logs/axioms2.log shows only the standard `Real.inst*` instances inside the terms).

### 9.3 Are the analytic inputs proved? YES, all of them

`actual_zeta_weyl_input` (Weyl bound ‖ζ(1/2+it)‖ ≤ C(1+|t|)^{1/6+η₀}) and `zeta_twelfth_physical_native` (twelfth
moment ∫_0^{3T}|ζ(1/2+it)|^{12} ≤ K T^{2+ε} eventually) are theorems with no hypothesis beyond the positivity of
their exponent slack; `zeta_density_bound` and `stronger_density_bound_native` consume them through
`zeta_density_bound_of_weyl` (hypothesis instantiated with η₀ = 1/96) and `stronger_density_bound_of_twelfth_moment`.
Nothing is an axiom, an `opaque`, a structure field, a `variable`, or a parameter of the final theorem (9.1, 5.2).

### 9.4 `#print axioms` directly on each (logs/axioms2.log; lemma by lemma, not only the top theorem)

    zeta_density_bound, zeta_density_bound_of_weyl, actual_zeta_weyl_input,
    WeylPort.exists_riemannZeta_critical_weyl_all_heights, stronger_density_bound_native,
    stronger_density_bound_of_twelfth_moment, zeta_twelfth_physical_native,
    ingham_lower_density, short_density, upper_density, middle_range_large_values (logs/axioms.log),
    global_density_uniform, and the four bridged theorems (logs/bridge_typecheck_3.log, logs/bridge_dh_typecheck_1.log):
        every one: [propext, Classical.choice, Quot.sound]

### 9.5 Mathlib and toolchain integrity [COMPUTED]

Mathlib: repo/lean/.lake/packages/mathlib, `git rev-parse HEAD` = 065356127b1dc0016f66b7283ce0ce2c4055aa55 =
the manifest rev; `git status --porcelain` empty; `git diff HEAD --stat` empty; `git fsck --connectivity-only`
exit 0; HEAD commit "chore: bump toolchain to v4.35.0-rc2 (#43874)", 2026-09-16, remote
https://github.com/leanprover-community/mathlib4.git. The working tree is therefore byte-identical to the
upstream commit object (git's hash is content-addressed; a clean tree at that HEAD is that commit's tree).
The same holds for the other eight packages (logs/fetch_deps.log). Oleans: `lake exe cache get` from
cache.mathlib.org, keyed by source hash (trusted; Comparator README).
Toolchain: lean-toolchain `leanprover/lean4:v4.35.0-rc2`; `lean --version` = "Lean (version 4.35.0-rc2,
arm64-apple-darwin24.6.0, commit 11acb17ec6b07a8f9e9173e6845197929540936b, Release)"; installed by elan 4.2.3
from the official release URL https://releases.lean-lang.org/lean4/v4.35.0-rc2/lean-4.35.0-rc2-darwin_aarch64.tar.zst
(logs/elan_install_rc2.log line 3); the export header records the same githash. This is the official rc2
release, not a locally built Lean.

### 9.6 The full cone was replayed by both kernels [COMPUTED, logs/blind_positive.log, logs/cone_export_nanoda.log]

Comparator's export of the Solution is lean4export's export of the two bridged theorem names plus the builtin
targets, which is by construction the full transitive dependency cone. To report its size and contents we re-ran
the identical export ourselves (same constant list as Comparator's "Exporting #[...] from BridgeSolution" line),
sandboxed: out/export_bridge.ndjson, 1 075 865 596 bytes, 20 119 087 lines, sha256 00c29bc8...5bf1b7, header
`{"exporter":"lean4export 3.1.0","lean":{"githash":"11acb17e...","version":"4.35.0-rc2"}}`, 62 s. Names are
stored as hierarchical components in this format, so presence is checked by the final component: in the name
table `"zeta_density_bound"`, `"middle_range_large_values"`, `"exists_riemannZeta_critical_weyl_all_heights"`,
`"actual_zeta_weyl_input"`, `"global_density_uniform"` and `"riemannZeta_zero_density_39_17_with_multiplicity"`
each occur exactly once; `"stronger_density_bound_native"`, `"zeta_twelfth_physical_native"`, `"sorryAx"` and
`"ofReduceBool"` do not occur at all. This agrees with the environment-side closure of 9.1. Comparator's positive
run (6.4) fed this cone to nanoda ("nanoda kernel accepts the solution") and to a fresh Lean kernel environment
("Lean default kernel accepts the solution"), so both kernels replayed `zeta_density_bound` and
`middle_range_large_values` and everything beneath them.

Kept-export evidence (bb's V0b-B2; Comparator's own temp export is deleted after the run). Both kept files are
under the work directory, written by the sandboxed lean4export:

    out/export_bridge.ndjson     (blind 1, BridgeSolution)    1 075 865 596 bytes, 20 119 087 lines, md5 c5089fe1497055c527c6a416bb1b1abe,
                                 sha256 00c29bc8...5bf1b7, name table 502 281 entries, 3 axiom records
    out/export_bridge_dh.ndjson  (blind 2, BridgeSolutionDH)    545 862 880 bytes, 10 205 244 lines, md5 25b5712e101df801661d26572cc59af3,
                                 name table 422 715 entries, 3 axiom records

Hit lines with the hierarchical names resolved (resolve_names.py; logs/export_names_blind1.log, logs/export_names_blind2.log):

    blind 1:  line 18611981 {"in":489881,"str":{"pre":329423,"str":"zeta_density_bound"}}                      => MathCollab.Density.zeta_density_bound
              line 11606047 {"in":464988,"str":{"pre":373908,"str":"middle_range_large_values"}}               => GuthMaynard.Improvement.middle_range_large_values
              line 18527021 {"in":489373,"str":{"pre":484286,"str":"exists_riemannZeta_critical_weyl_all_heights"}} => WeylPort.exists_riemannZeta_critical_weyl_all_heights
              line 18528361 {"in":489378,"str":{"pre":329423,"str":"actual_zeta_weyl_input"}}                  => MathCollab.Density.actual_zeta_weyl_input
              line 20113799 ... => GuthMaynard.Improvement.global_density_uniform;  line 6442131 => riemannZeta;  line 7755661 => analyticOrderNatAt;
              line 7755723 => MathCollab.Density.zetaDensityCount;  lines 20114779 / 20119011 => the two bridged theorems.
              NOT PRESENT: zeta_twelfth_physical_native, stronger_density_bound_native, sorryAx, ofReduceBool.
    blind 2:  line 10199548 => MathCollab.Density.zeta_density_bound;  line 10198092 => MathCollab.Density.zeta_density_bound_of_weyl;
              line 8619343 => WeylPort.exists_riemannZeta_critical_weyl_all_heights;  line 8620795 => MathCollab.Density.actual_zeta_weyl_input;
              lines 6442131 / 7755661 / 7755723 => riemannZeta / analyticOrderNatAt / MathCollab.Density.zetaDensityCount;
              lines 10200690 / 10205162 => the two bridged DH theorems.
              NOT PRESENT: global_density_uniform, middle_range_large_values, zeta_twelfth_physical_native, stronger_density_bound_native, sorryAx, ofReduceBool.

On the lead's item "confirm the export contains zeta_density_bound, middle_range_large_values, actual_zeta_weyl_input
and zeta_twelfth_physical_native": the first three are in the blind-1 export; `zeta_twelfth_physical_native` is in
NEITHER export, correctly so, because it is not in the dependency cone of the 39/17 theorem nor of the DH lemma (9.1);
it is used only by the fixed-σ curve theorems, which were not bridged. The blind-2 export, as designed, contains the DH
lemma's cone and not the large-value estimate.

Direct nanoda replay of the kept blind-1 export (logs/cone_export_nanoda.log), outside Comparator, sandboxed, config
out/nanoda_cfg.json (permitted propext/Classical.choice/Quot.sound, unpermitted_axiom_hard_error, nat and string
extensions, 4 threads): exit 0, 24.3 s, 2.88 GB RSS. Negative control (logs/nanoda_negative_control.log): the same
export with `permitted_axioms: []` fails immediately with `Error: export file declares unpermitted axiom "propext"`,
exit 1, so nanoda is reading and checking this file.


### 9.7 Second blind challenge: the DH lemma in isolation (bb's item 4)

V0a's lv1/V0/blind2/BlindChallengeDH.lean (md5 67c8df9d37f64cd6e58ab2617cf90f7e; README 31ac8011),
written blind, states for 3/4 < σ < 1, ε > 0, ∃ C, ∀ T ≥ 2, the same two ℝ≥0∞ counts as before (multiplicity via
`analyticOrderAt`; distinct via `Set.encard`) over `{ρ | σ ≤ ρ.re ∧ 0 < ρ.im ∧ ρ.im ≤ T ∧ riemannZeta ρ = 0}`
are ≤ `ENNReal.ofReal (C * T ^ (2 * (1 - σ) + ε))`, quantifier order σ, ε, C, T. Copied unchanged into
bridge/BlindChallengeDH.lean. Our bridge bridge/BridgeSolutionDH.lean (md5 605e32ea; self-contained, imports
only Mathlib and MathCollab.Density.DensityTheorem, so its cone is `zeta_density_bound`'s plus glue) restates
both theorems byte-for-byte (awk/diff check: IDENTICAL for both) and proves them from
`MathCollab.Density.zeta_density_bound hσ hε` with the same region-inclusion / multiplicity-cast / ofReal steps
as the first bridge (its lemmas are the first bridge's, re-proved under namespace V0BridgeDH). Typecheck
(logs/bridge_dh_typecheck_1.log): EXIT=0, both theorems `[propext, Classical.choice, Quot.sound]`.
Tampered challenge BlindChallengeDHTampered.lean (md5 b838a031): `2 * (1 - σ) + ε` → `(1 - σ) + ε` (five
occurrences). Configs cfg_dh.json (fe2573eb), cfg_dh_tampered.json (acb87990).

Comparator + nanoda on the DH pair [COMPUTED, logs/dh_positive.log, logs/dh_tampered.log; profile v2]:

    positive (cfg_dh.json):  Building BlindChallengeDH ... (8932 jobs); Building BridgeSolutionDH ... (9065 jobs);
                             "nanoda kernel accepts the solution"; "Lean default kernel accepts the solution";
                             "Your solution is okay!"   134.5 s, 6.31 GB RSS, EXIT=0   (18:14:51-18:17:07 UTC)
    tampered (cfg_dh_tampered.json, exponent 2(1-σ)+ε -> (1-σ)+ε):
                             "uncaught exception: Challenge and solution theorem statement do not match:
                              'riemannZeta_density_hypothesis_with_multiplicity'"   87.6 s, EXIT=1   (18:17:07-18:18:35 UTC)

Outcome for the isolated DH lemma, same vocabulary: VERIFIED, with the extraordinary-claim caveat (kernel-checked,
not refereed). The blind DH statement with multiplicity (variant 1) and the distinct variant are both proved from
`MathCollab.Density.zeta_density_bound` at ee2a8a32, whose cone (67 770 constants; 720 MathCollab.Density, 53 WeylPort,
no GuthMaynard) uses only the three standard axioms and was replayed by both kernels. The bridge is one way, from the
repository's lemma; its statement for σ ∈ (3/4, 1) says: N(σ, T) ≤ C(σ, ε) T^{2(1-σ)+ε}, the density hypothesis on
(3/4, 1). V0a's observation that C = 0 would be a valid witness if RH held is a property of the mathematics, not of
the encoding; the repository's lemma supplies 0 < C and the bridge discards that conjunct because the blind form has
none.

