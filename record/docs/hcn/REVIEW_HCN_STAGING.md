# REVIEW_HCN_STAGING, part 1: the staged hcn/ tree at the committed head e0ef2f5 (pre-review)

AI review by bb, NOT an operator read-back. Written 2026-10-22, 18:54 EDT. conjecture1_proved = False. This is not RH work.

**Scope.** [local path], branch hcn-route, two local commits on main 4386572 (v1.1.0), neither pushed:
- 43ea960: the formalization, the certificates and the generators;
- e0ef2f5: the READMEs, LICENSING/NOTICE/.gitignore and .github/workflows/hcn.yml.

bb read only the committed state, through git show and git archive. The worktree carries uncommitted edits by the staging
session, to README.md, hcn/README.md, gen_sets.py, Threshold.lean, the challenge, formalization/README.md, VERIFICATION.md and
the lakefile. **This is a pre-review.** The READMEs and VERIFICATION.md, and every file changed after e0ef2f5, will be
reviewed at the final head the lead sends, and bb will re-run the equivalence there.

**Verdict at e0ef2f5:** nothing blocking. Two medium items need settling before any push or merge:
- **H1:** the hcn workflow has never run, and its memory headroom is unproven;
- **H2:** the published Threshold.lean docstring does not yet carry the correction the paper claims.

bb confirmed the equivalence of the Lean sources independently (section 1).

**Method.**
- bb's own Lean equivalence chain (section 1).
- Three read-only lanes (bb workflow [workflow run]): CI and scripts, Lean text and certificates, and scrub and metadata.
  Both medium findings were adversarially verified and held.
- Evidence is under [auditor's tree]/review_cn1/hcn_pub/.

## 1. Equivalence of the Lean sources: confirmed independently by bb

Chain run_equiv.sh (`04017389f2c46bc9c80f620745c635bb`), Lean under leanlock. bb built two trees itself:
- **R:** bb's HCN replay workspace, the checked tree (manifest 1c1156d3, bb's own build).
- **P:** R's build configuration (lakefile, manifest and toolchain: OAI from the local path, the shared packagesDir), with the
  PUBLISHED Lean sources of e0ef2f5 in place of R's. Those are HCN/, CN1/ and HCNChallenges/, taken unmodified by
  `git archive`; logs/P_files_md5.txt is `1ea51b91`.

`lake build HCN CN1 HCNChallenges` exited 0 in both. P compiled all 76 project modules from source and no dependency.

| output | P (published sources) | R (checked tree) | |
|---|---|---|---|
| lean4export of both theorems' closure, from HCN.Main | `22a3868d30e60d350092b0029767a2eb`, 1,812,089,180 B | the same | IDENTICAL |
| structural hashes of all 7,567 HCN/CN1 constants (BBConstHashes.lean `789c050c`) | `a749bd965db0b34a7bc924a6aaf31f53` | the same | IDENTICAL |
| lean4export of the challenge's two statements, from HCNChallenges | `ca7a7f6b…`, 213,975,975 B | `afd206cc…`, 213,975,946 B | differ: values only, see below |

Both IDENTICAL values equal the staging's own figures (its log: export 22a3868d, ConstHashes 7,567 / a749bd96), now
reproduced by bb's builds.

**The challenge export difference is explained, and harmless.**
- The published challenge's module docstring was scrubbed of internal strings. Its md5 is now 1ab2d193; the checked one was
  e0166de7.
- That shifts the source lines of its two `sorry`s, and Lean v4.34.1 labels each `sorry` with its position (the `_sorry`
  name, hygiene number and line literal).
- The 245 differing lines (equiv/chal_diff.txt `1308f581`) are the last ~125 records: the two theorems' VALUES.
- bb compared the export DAGs structurally. Both theorems' **types** (the statements Comparator compares) are identical;
  only the values differ.

So the published challenge states exactly the statements of record.

Not tested by bb: the public lakefile's git dependency on openai/math with its patches applied. The staging's fresh build
covered that (3,686 s, exit 0, per its log).

## 2. Required before any push or merge (medium)

**H1. The hcn workflow has never run** (CI-1, verified). A read-only gh query shows that the repository's only workflow runs
are the determinant ones, and hcn-route is not pushed.
- HCN.Assembly.Range proves its range by `decide +kernel`, with a 26.5 GB peak resident set on the M3 Ultra; the fresh
  build's maximum RSS was 26,626,179,072 B.
- A standard ubuntu-latest runner has 16 GB. The workflow adds 24 GB of swap, so OOM is unlikely, but thrashing or a
  timeout is possible.
- The project's own modules are never cached, so a cache resume cannot rescue a slow Range.

Gate: push the branch and run workflow_dispatch (or the PR trigger) BEFORE any merge. Record the run in VERIFICATION.md §3:
date, runner, wall time, and Range's peak on Linux. Until then, no document may say the hcn workflow passed. If Range
thrashes, see the verifier's staged-build variant in verify_CI-1/.

**H2. The paper claims a docstring correction that the published file does not have** (LEAN-M1, verified).
- At e0ef2f5, HCN/Numerics/Threshold.lean (lines 24-25, md5 f5ac4f7b) still says that the Gamma enclosure "cannot resolve
  (worst case -6.7e-5)", crediting −6.7e−5 to the Gamma enclosure alone.
- The current paper (paper.tex 69719c1a, §7.8, l.685) says that docstring "is corrected to the three cases of
  \cref{sec:yzero}".
- VERIFICATION.md §1 and formalization/README.md mention only removing internal references.
- The worktree's uncommitted edit to Threshold.lean may already be this fix; bb will check it at the final head.

Make the comment-only correction (−6.4e−5 from Gamma alone; −6.7e−5 with the zeta enclosures as well; −1.3e−3 for the full
chain). Name it as a docstring correction in VERIFICATION.md §1 and formalization/README.md, with LEAN-L1 below. Comments do
not reach the export, so the export and hashes of section 1 stand.

## 3. Low and info

**CI and scripts.**
- check_axioms.sh is a whole-output strict match for the two reports in order. On a git archive the committed self-test
  gives ALL 58 CASES OK (ci/selftest_committed.txt `5bf0ec45`). On 43 constructed adversarial fixtures and 68 determinant
  fixtures adapted to two reports, every case is correct apart from CI-2 (ci/adv/ax_results.txt `17af68ef`); `#evil[` in
  either report is rejected.
- check_no_sorry.sh pins exactly two sorry warnings at distinct positions in the challenge and fails closed
  (ci/adv/sorry_results.txt `849bb880`).
- The pins are verified by gh api: checkout v4.3.1, cache v4.3.0, upload-artifact v4.6.2, and the elan v4.2.4 sha256.
- apply_oai_patches.sh is byte-identical to the first proof's. AxiomCheck imports only HCN.Main. lean's exit status is not
  piped away.
- **CI-2 (low):** the optional `info:` prefix `[^']*` can swallow a quote-free `error:` line. Plain `lake env lean` never
  prints that prefix, so CI is not affected. The same gap is in the published determinant script. A tightened candidate is
  ci/fixcand/check_axioms_tight.sh (`6195dc53`), with ALL 60 CASES OK.
- **CI-3 (low):** the cache keys lack run_attempt, so a re-run cannot save progress.
- **CI-4 (low):** the swap file can compete with the build for disk.
- **Info:** CI-5 to CI-8 cover cached openai/math being trusted beyond HEAD, the sorry line numbers not being pinned,
  axioms.err not being shown on failure, and hardening shared with determinant.yml.

**Lean text and certificates.**
- All 79 published modules are code-identical to the checked ones by the lane's own exact strip-compare: 34 HCN, the
  challenge, 3 tampers and 41 CN1.
- The 41 CN1 files are byte-identical to the first entry's public formalization/CN1. The checked CN1Challenges is not
  published, and no published module needs it.
- Only the three tampered statements are published. No published file declares an axiom.
- The lakefile requires openai/math from git at adc7f124 (subDir lean), with no local path. The manifest's 42 revisions
  match openai/math's own.
- regenerate_and_diff.sh: ALL OK (24 generated files). The data files and producer programs reproduce byte for byte.
- **LEAN-L1 (low):** the GeneralCS Bg_mono docstring gained a sentence (the c ≥ 1/8 side condition). It is true and
  comment-only, but it is an addition. Disclose it with H2.
- **LEAN-L2 (low):** the challenge docstring points to CN1Challenges/ClassNumberOne.lean, which is not in hcn/formalization.
  The worktree is editing the challenge and gen_sets.py, which may be this fix.
- **LEAN-L3 (low):** stale "sorry" phrases in three published docstrings (LowerBound.lean:19-20, Threshold.lean:10-11,
  GeneralCS.lean:344).
- **Info:**
  - LEAN-I1: the lakefile's "Heegner-free" and Main's "without Heegner, Baker or Stark" should match the paper's R1
    wording;
  - LEAN-I2: residual planning labels in docstrings;
  - LEAN-I3: data provenance details;
  - LEAN-I4: Comparator on the published challenge and tampers is not yet run.

**Scrub and metadata.**
- Nothing internal in hcn.yml, the scripts, the fixtures (no private paths in the captured logs) or the comparator configs.
- Both commits carry Co-Authored-By only.
- **S1 (low):** hcn/paper is referenced but not yet committed, giving four broken links.
- **S2 (low):** the plan label "A" survives in the data filename cert_norm_A_4777.csv.
- **Info:**
  - S3: NOTICE's openai/math bullet still describes one manifest and one theorem;
  - S4: the rule "or proves a theorem with `sorry`" also describes the challenge and the tampers;
  - S5: "CN-1" in the generator templates, which follows published precedent;
  - S6: gzip headers carry basenames and mtimes;
  - S7: sizes;
  - S8: the release metadata still describes v1.1.0, as expected before the release;
  - S9: the challenge scrub is disclosed with both md5s; the lead's decision should be recorded.

## 4. Evidence (md5 -q)

| file (under [auditor's tree]/review_cn1/hcn_pub/) | md5 |
|---|---|
| run_equiv.sh | `04017389f2c46bc9c80f620745c635bb` |
| logs/equiv_result.txt | `fe19a6b75bb6e5b8b8acb928b51341d2` |
| logs/P_files_md5.txt | `1ea51b91f52bb3df1da741d01b602c06` |
| equiv/BBConstHashes.lean | `789c050ca4f8fb189d6e63a0c7420909` |
| equiv/hashes_P.txt = equiv/hashes_R.txt | `a749bd965db0b34a7bc924a6aaf31f53` |
| equiv/chal_diff.txt | `1308f58180495badabdb2aa896e023f8` |
| ci/selftest_committed.txt | `5bf0ec45c66aeac4094ae60ced9fe319` |
| ci/adv/ax_results.txt | `17af68ef4e6974de78d417cf5b271422` |
| ci/adv/sorry_results.txt | `849bb880cd9d96f2d1480ef209a31741` |
| ci/fixcand/check_axioms_tight.sh | `6195dc53d6a68219f13a85a3f7bc4d81` |

The export files themselves (export_P/R.ndjson, 1.8 GB each, and chal_P/R.ndjson) are kept until the final-head re-run, then
deleted with their md5s recorded here.

---

## Add.1 (2026-10-22, 20:50 EDT): the final head of PR #2, c817d937

AI review by bb, NOT an operator read-back.

**Scope.** PR #2 into main, at head c817d9376537000794efb4724af9f2c352ac11e1. It has five commits on 4386572: 43ea960,
e0ef2f5, 39d38c1, 14398930 and c817d937, all Co-Authored-By only.

How bb reviewed it:
- bb froze the worktree at 20:13 (snap_2013, manifest of 1,267 files `56b0742f`).
- 14398930 equals that snapshot file for file except VERIFICATION.md (now `6dc8a414`). bb read that diff: Comparator Run 2 on
  the final sources, the from-scratch rebuild of B, and the final challenge md5. That resolves the docs lane's D1.
- c817d937 adds only hcn/paper/: paper.tex `d2000b24`, paper.pdf `76d13bf6` (26 pp), refs.bib `0241ba6c` and README.md
  `fd3277b1`.

Lanes (bb workflows [workflow run] and [workflow run]): docs, the delta since e0ef2f5, and the paper (rev 11 against
rev 5). Seven medium-or-blocking findings were adversarially verified, and all held. The eighth (DELTA-M1) is D1, which is
fixed at c817d937.

**Verdict: CHANGES REQUESTED.** The Lean, the scripts and the certificates PASS. The remaining items are in the docs and the
paper. Merging also needs green CI at the merge head and the user's read-back of the final paper.

### What passes

- **Equivalence at the final sources, bb's own builds** (snap_2013/equivrun; logs/equiv_result.txt `bf4a1b49`). The
  snapshot's Lean sources are the c817d937 sources: the paper lane compared the 76 module md5s.

  | comparison | P (published) vs R (checked) |
  |---|---|
  | closure export of both theorems | `22a3868d`, 1,812,089,180 B, IDENTICAL |
  | challenge statements export | `afd206cc`, IDENTICAL; the line-count fix took effect |
  | structural hashes of all 7,567 HCN/CN1 constants | `a749bd96`, IDENTICAL |
  | challenge theorems, compared structurally | TYPE and VALUE identical, both theorems |

- **Lean text.** All 79 published modules are code-identical to the checked tree; the repository's strip script and the
  lanes' exact comparison agree.
- **The challenge.** `00b03da3`, 41 lines, the checked file's count. Lines 19-41 are byte-identical to the checked file, and
  only the module docstring differs.
- **Pre-review items, all fixed:**
  - H2: the Threshold docstring now gives the three cases −6.437e−5, −6.697e−5 and −1.30e−3;
  - LEAN-L1 to L3: the docstring corrections are made and disclosed as the four named corrections;
  - CI-2 to CI-4 and CI-7;
  - S1: hcn/paper is now present;
  - S2: the data file is renamed and every reference updated; regenerate_and_diff ALL OK;
  - S3: NOTICE.
- **Scripts.** check_axioms.sh rejects the info-prefixed error cases, using bb's two fixtures (md5-identical to bb's), and
  test_checks.sh gives ALL 61 CASES OK.
- **Scrub.** No internal strings; Co-Authored-By only.
- **The paper.** A1 and A2 and every Add.1 low of REVIEW_HCN_PAPER are fixed. Exactly one `\pending` remains, CI, and nothing
  says CI passed. The DOI is 10.5281/zenodo.23578359 (reserved v1.2.0) with concept 23550257. The equivalence and fresh-build
  numbers match VERIFICATION.md and the logs, the cross-references and the 22 citations resolve, and the PDF matches the tex.

### Required before merge

- **F1 (blocking; paper P-1, verified): the author's check.**
  - Paper §7.9 (l.701) says "The author read back the final paper and the verification record on 22 October 2026, and
    approved them."
  - The recorded read-back (HCN_SCOPE.md, about 17:00) covers paper rev 6 (pdf 5d8f5804), the staged hcn/README.md and the
    draft VERIFICATION.md. Revs 7 to 11 added the DOI, the §7.8 results, the published-pair Comparator, the final challenge md5
    and the four corrections.
  - The lead has confirmed this and is asking the user to read back the rev 6→11 delta, recorded with md5s: paper.tex
    `d2000b24`, paper.pdf `76d13bf6`, VERIFICATION.md `6dc8a414`.
  - If the user declines, narrow the sentence to what was read.
- **F2 (medium; P-2, verified).** Paper l.697 says "Comparator was not run in it", meaning the fresh copy. That contradicts
  l.695 and VERIFICATION.md §4 Run 1, which ran in the fresh copy. Suggested text:

  > Mathlib's compiled files came from its official cache and were not produced from source. In this copy, Comparator's
  > first run above replayed the exported closure through both kernels, its Mathlib constants included; the rest of Mathlib
  > was not replayed through a kernel here.

- **F3 (medium; D2 and R-1, verified): the classical history in the READMEs.** These places say "Baker and Stark solved the
  class number two problem in 1971": hcn/README.md:11, :102 and :171, README.md:341, and hcn/paper/README.md:15 and :32. Use
  the paper's R3 wording: the 1971 papers made the problem effectively solvable, and the list of eighteen was completed by
  Montgomery and Weinberger (1974) and by Stark (1975).
- **F4 (medium; D3 and R-4, verified): the replay overclaim in the READMEs.** These places say "rebuilt the project" or
  "replayed the run of record": hcn/README.md:155-156 and :194-196, README.md:202-203 and :374-376, and
  hcn/paper/README.md:39-40. Use the paper's wording: the review session re-ran Comparator and the closure audit with its own
  build of the project's modules and of nanoda, and ran five controls of its own; the dependencies were not rebuilt.
- **F5 (medium; D4, verified): a sign error.** hcn/README.md:43-44 calls the term "a negative multiple of ζ(3/4)". The Lean
  coefficient (GeneralCS.lean:261-267) is positive and ζ(3/4) < 0. Write "plus a negative term, a positive multiple of
  ζ(3/4) < 0, of size about d^(−3/8)".
- **F6 (H1, open): CI.** hcn proof runs 39877766137 (push) and 39877769711 (pull_request) at c817d937 were in progress at
  20:48 EDT, the first ever. The merge needs both green at the merge head, and the run recorded in VERIFICATION.md §3: the
  runner, the wall time, and Range's memory on Linux. README.md:247-249 and :276 and hcn/README.md:134 describe the workflow
  in the present tense (D5). They are acceptable once it is green; otherwise say "is set up to".

### Before tagging v1.2.0 (P-7)

At c817d937, .zenodo.json, CITATION.cff and README.md's Citing/Versions still describe v1.1.0. Bump them to v1.2.0, with DOI
23578359 and the third entry, as b03f08c did for v1.1.0. At tag time, also drop "(reserved, not yet published)" from
hcn/paper/README.md:10.

### Low (any time; fixes in the lane outputs)

- **The paper.**
  - P-3 (l.697): the fresh copy's rebuild came before corrections (c) and (d).
  - P-4 (l.685): the sorry rule also describes the challenge and tampers; add the by-design qualifier.
  - P-5 (l.215): three stale sorry remarks survived until publication.
  - P-6 (l.181): the path-dependency sentence is true only of the run of record.
  - P-8 (l.697): "every package except Mathlib compiled from source" is unconfirmed.
  - P-9 (l.300, l.654): Bg_mono's docstring also keeps 3π/4.
- **The paper README.** R-2: no licence line. R-3: "explicit ideal witnesses", though 11 of the 18 certificates use none.
- **The docs.**
  - D6 and DELTA-I2: the Heegner wording without the modular-objects clause (README.md:31-33,
    hcn/formalization/README.md:3-5, the lakefile docstring, and HCN/Main.lean:12, generated from Main.lean.in).
  - D7: the credits omit the commenters' AI-use statements and Nielsen.
  - D8: the patched-package claim is broader than the record.
  - D9: "a local checkout of commit adc7f124", where the record has an unversioned copy.
  - D12: VERIFICATION.md:31 names `HCN.Statements.GeneralCS.Bg_mono`; the constant is `HCN.CS.Bg_mono`.
  - D13: "five methods agree on every one".
  - hcn/README.md:59: "a zero-free half-plane bounds the class number of every field", the A2-style looseness fixed in the
    paper.
  - DELTA-I4: one more "CN-1" label in a docstring.
  - DELTA-I5: the axiom step's failure message.
  - D15 to D18: units, evidence retention, the unpublished ConstHashes script, and nits.

### Evidence (md5 -q)

| file (under [auditor's tree]/review_cn1/hcn_pub/) | md5 |
|---|---|
| snap_2013/snapshot_md5s.txt | `56b0742fec95c23180b75706dca78be6` |
| snap_2013/VERIFICATION_1439893.md | `6dc8a414e87dda6fd268eaae433b1b09` |
| snap_2013/equivrun/logs/equiv_result.txt | `bf4a1b49496ab776041298598877279a` |
| run_equiv_snap.sh | `3749c201f54cf8b0c8b9fa5b8d33980f` |
| chal_types.py | `612e91826347719de246dfd7e4825c36` |

Lane evidence is under final_docs/, final_delta/, final_paper/ and final_verify_*/. The pre-addendum review is kept as
REVIEW_HCN_STAGING_pre_add1_4759d760.md.

---

## Add.2 (2026-10-23, 02:44 EDT): the deltas c817d937..1052154 and 1052154..30c56fa, the merge gate

AI review by bb, NOT an operator read-back.

**Scope.** PR #2 now has two more commits, each with Co-Authored-By only:
- **1052154:** the fixes for F2-F5 and the D-lows, D6, the hcn.yml axiom-step messages, paper rev 12 and the round-4 equivalence;
- **30c56fa:** docs only. VERIFICATION.md §3 records the four CI runs (md5 `239e306ca7bf31676232e8a433a86ad9`), README.md gains
  one sentence, and the paper is rev 13 (tex `33a9273f8aa2a38c2550038f29350685`, pdf `72c54583ae5592e36cbc78b6ba0f81e1`,
  27 pp, 0 PENDING).

Lanes: bb workflow [workflow run] (docs, and code). bb reviewed 30c56fa itself.

**Verdict: PASS for merging PR #2 at 30c56fa,** provided its two hcn CI runs (39912371402 and 39912377468, in progress when
this was written) end green. 30c56fa changes no .lean, script or workflow file, and the same Lean sources passed CI at
1052154. Merging is the user's decision.

**Equivalence at 1052154, bb's own builds.** The Lean sources at 30c56fa are those of 1052154. P (published, by git archive)
against R (checked), logs/equiv_result.txt `bf4a1b49496ab776041298598877279a`:

| comparison | result |
|---|---|
| closure export | `22a3868d`, IDENTICAL |
| challenge statements export | `afd206cc`, IDENTICAL |
| 7,567 constant hashes | `a749bd96`, IDENTICAL |
| challenge theorems, structurally | TYPE and VALUE identical |

**The code lane at 1052154: PASS.**
- HCN/Main.lean, Threshold.lean and lakefile.lean are comment-only against c817d937, and Main and Threshold are
  comment-only against the checked tree. All 79 modules are code-identical.
- regenerate_and_diff: ALL OK, and the generated Main.lean is `233a954b`, byte-identical to the committed file.
- In hcn.yml only the axiom step changed: lean's exit status is captured, the two failure messages are distinct, and both
  fail. This was checked with a fake-lake harness over 8 scenarios.
- test_checks: ALL 61 CASES OK. Scrub clean.

**The required items:**
- **F1, resolved.** HCN_SCOPE.md (`16c9c788`; bb read the addenda) records three read-backs: paper rev 12 approved ("Read
  back approved", about 20:55); rev 13 accepted as covered, since its only change is §7.10 ("thats fine", about 02:40); and
  the final VERIFICATION.md at 30c56fa approved ("looks right", about 02:45). The author's-check sentence now holds as
  written.
- **F2-F5, fixed everywhere reported** (docs lane). That covers the paper's l.697 text, the history wording in six places, the
  re-ran wording in five places, and the sign. A grep of the tree finds none of the old phrases left in hcn/.
- **F6, CI, green.** bb checked it with gh:
  - all four hcn proof runs at c817d937 and 1052154 have conclusion success, with 17 steps succeeded and 1 skipped (the
    timed-out-build fallback);
  - each log shows "Build completed successfully (11948 jobs)", HCN.Assembly.Range at 9,001 s, 9,358 s and 10,715 s, and
    `[propext, Classical.choice, Quot.sound]`; the fourth run's log could not be retrieved, as the table says;
  - VERIFICATION.md §3 and paper §7.10 (rev 13) state exactly these facts.
- **The lows**, fixed: P-3 to P-6, P-8, P-9, R-2, R-3, D6, D8, D10, D11, D12 and hcn/README.md:59.

**Before tagging v1.2.0 (P-7, still open).** At 30c56fa, .zenodo.json, CITATION.cff and README.md's Citing/Versions still
describe v1.1.0. Bump them to v1.2.0 (DOI 23578359, with the third entry) before the tag and the Zenodo upload. At tag time
also check that hcn/paper/README.md no longer says "(reserved, not yet published)".

**Low, any time** (the record's wording; no effect on the result):
- **CODE-L1, DOCS-4:** the "we list them all" list in VERIFICATION.md §1 and the READMEs' "nothing else changed" leave out
  the D6 rewording of HCN.Main's docstring (and of Main.lean.in).
- **CODE-L2, DOCS-3:** VERIFICATION.md §1 says "three times" but lists four rounds.
- **CODE-L3, DOCS-2:** the Run 2 note names only Main.lean as edited afterwards; Threshold.lean was edited too. Paper l.695 and
  l.697 call the round-3 sources "the final published sources". Round 4 shows the closure export is unchanged.
- **DOCS-5 (D13):** "agree on every one of them". Only two sources reach 340,000.
- **DOCS-6 (D9):** VERIFICATION.md:77 still says "openai/math at adc7f124" for the run of record.
- **D7 and CODE-I2:** Kimura without "according to its abstract"; small wording mismatches.
- **Info:**
  - DOCS-7: final4.log was overwritten by a re-run at 02:34. The docs lane kept a byte-exact copy
    (d1052154_docs/evidence/final4_2143_reconstructed.log, md5 58d1730e). Future rounds should get new log names.

The pre-addendum review is kept as REVIEW_HCN_STAGING_pre_add2_8b134976.md.

---

## Addendum 3: the release commit 4844a93 (30c56fa..4844a93), 2026-10-23 about 04:30 EDT

*AI review by bb, NOT an operator read-back.* Lanes: bb workflow [workflow run] (facts, framing, mechanics; every
medium-or-worse finding went to two adversarial verifiers). bb re-fetched the blocking finding R1 itself.

**Verdict: HOLD. Do not tag v1.2.0, make the release, upload or merge yet.** The commit's text is accurate except for one
thing. It binds release v1.2.0 to Zenodo DOI 10.5281/zenodo.23578359. That record is not a reserved draft. It is already
published, and it holds v1.1.0's content. So the plan's step "upload to Zenodo 23578359" cannot be done as an ordinary
draft upload. How to repair the record is the user's decision (R1 below). The rest of the commit passes. A fix-up commit
can carry the lows, which bb recommends but does not require.

### R1 (high, blocking): Zenodo 23578359 is already published, with v1.1.0's content

bb read these with read-only fetches at 08:27Z. The saved copies are in scratch directory rel4844/bb/:

| file | md5 |
|---|---|
| r23578359.json | `6ed22626b60c0a2a90c1b24b6bdd20f6` |
| dc23578359.json | `617d17fad364aa257ad844074db8de3d` |
| r23563656.json | `dd7287a775ba1ab1117260a2b4617696` |

What the fetches show:
- **zenodo.org/api/records/23578359:** status `published`, created 2026-10-22T23:45:53Z (19:45 EDT on 10-22),
  publication_date 2026-10-22, `version: None`, resource type publication/preprint.
- **Title:** v1.1.0's ("Two kernel-checked Lean 4 proofs of the class number one theorem without Heegner: ...").
- **Files:** `tenth-discriminant-v1.1.0.zip` (md5 d65fc854580f0b9fdafa5132cf4708f7) and `determinant-paper.pdf` (md5
  b6016974ece2e2a4cf49d11dbfe32c15). Those are the same checksums as v1.1.0's record 23563656.
- **DataCite:** state `findable`, registered 2026-10-22T23:45:54Z.
- **Resolution:** both doi.org/10.5281/zenodo.23578359 and zenodo.org/records/23550257/latest resolve to records/23578359.

The record went public before 30c56fa (06:34Z) and before 4844a93 (08:05Z), so the "(reserved, not yet published)"
wording was already stale at 30c56fa. The team's records, bb's included, still call the record reserved. **This is public
now, whatever happens to the PR.** The concept DOI, which all three papers cite, lands on a copy of v1.1.0 that has no
version number.

At 4844a93, the DOI is presented as v1.2.0 "with all three entries and their papers" in seven places:
- CITATION.cff:14, :17-18 and :88
- README.md:355-356 and :362
- hcn/paper/README.md:11-12
- hcn/paper/paper.tex:78, and so page 1 of paper.pdf (`72c54583`, rev 13, the version the user read back)

Two routes. The choice is the user's:
- **(a) Keep 23578359 and repair the record.**
  - The owner can always edit a published record's metadata: title, description, version v1.2.0, publication date.
  - Replacing its files is another matter. The record's API exposes a `file_modification` link. Whether Zenodo will let the
    owner replace these files has to be checked in the Zenodo web UI. bb has not tried it and requested nothing.
  - If Zenodo allows it, put the v1.2.0 archive and the HCN paper in place of v1.1.0's files. 4844a93's text then becomes
    true as written, and the paper needs no rebuild.
  - Make the dates agree. CITATION.cff and README.md say 2026-10-23; the record says 2026-10-22.
- **(b) Make a new version, with a new DOI.**
  - Reserve a new DOI and replace 23578359 in all seven places in a fix-up commit.
  - Rebuild the paper. The pdf gets a new md5, and the user reads back the one changed line.
  - 23578359 stays public as a duplicate of v1.1.0. At least edit its metadata to say so (version, and a sentence pointing
    to v1.1.0 and to the real v1.2.0). The `request_deletion` link is the route to asking Zenodo to remove it.

bb recommends trying (a) first, because it repairs the public record and keeps the read-back paper unchanged. Fall back to
(b) if Zenodo will not replace the files.

With either route, the webhook re-check before tagging still matters (condition 4). If the GitHub-Zenodo integration is on,
the tag would create yet another version from .zenodo.json, which says `upload_type: software`, whereas the live records
are publication/preprint (I3).

### What passes at 4844a93

**Scope and hygiene:**
- origin/hcn-route is 4844a9306c69, one commit on 30c56fa. It changes exactly .zenodo.json, CITATION.cff, README.md,
  hcn/README.md and hcn/paper/README.md.
- The hcn/formalization, hcn/certificates and .github trees are byte-identical to 30c56fa's. The merge base is still main
  4386572b.
- The trailers across the whole PR (8 commits) are Co-Authored-By only, with no session URL. The internal-string scrub of
  the diff and the 5 files is clean. Telperion appears only in the unchanged licensing sentence; every 8-hex token is a
  public pin or DOI digits.

**Parse:** .zenodo.json passes json.load, and its description HTML is balanced (p, b, sup) with valid entities.
CITATION.cff passes yaml.safe_load: version v1.2.0, date-released 2026-10-23, 4 identifiers (v1.1.0's 23563656 kept) and 3
references. The concept DOI is 23550257.

**Facts**, checked against the Lean files, the paper and bb's evidence; several were recomputed independently:
- **The eighteen radicands** match `classNumber_eq_two_iff` in HCNChallenges/ClassNumberLeTwo.lean. An independent
  reduced-form count gives the same h = 1 and h = 2 lists. They are radicands, not discriminants.
- **Hermite basis, leading coefficient in [1, (2/3)√d]:** HCN/Statements/ClassPartition.lean:523-530 and paper.tex:84,
  :111. The metadata does not claim the sharp √(d/3).
- **d ≤ 4777, and the margins:** about 2·10⁻⁵ without the y = 0 term (mpmath: F(4778) = +2.0494·10⁻⁵), about 0.069 with it
  (P+T = 0.06876), and at least 0.0674 from the rational brackets (exact Fractions: 0.067428). These are the words of
  paper.tex:84 and :400-408.
- **The certificates:**
  - 1,429 = 1,456 − 27; Certs.lean has `length_hcnGe3 = 1429` by `decide +kernel`;
  - 18 ramified-prime certificates in HCN/Finite/ClassTwo.lean;
  - the nine come from CN1.classNumber_eq_one_iff.
- **Comment 698478:** LemmaLab, "Extension to all class numbers", in the saved page of Tao's comments.
- **The Heegner framing in .zenodo.json** matches paper.tex:132. The history sentence matches paper.tex:95 and refs.bib:
  Baker and Stark 1971 (Ann. of Math. 94), Montgomery–Weinberger 1974 (Acta Arith. 24), Stark 1975 (Math. Comp. 29).
  Class number two is nowhere called elementary, and the determinant route's "not called elementary" is kept.
- **The verification sentences are true:**
  - three tampers rejected (VERIFICATION.md:228-233);
  - 135,435 constants, with the 7/8 theorem walked as a theorem;
  - the published sources export byte for byte to the checked closure (equiv_result.txt: both exports `22a3868d`,
    1,812,089,180 bytes);
  - the replay facts (REVIEW_HCN_KT5_REPLAY: own module and nanoda builds, no dependency rebuilt, five controls).
- **hcn.yml** builds the project and checks the axioms of both theorems.
- **"The first two entries ... unchanged":** `git diff --quiet v1.1.0 4844a93 -- formalization determinant paper
  certificates computations notes telperion` exits 0. Outside hcn/, the only changes are hcn.yml (new), .gitignore and the
  metadata and README text.

**Kimura (D7 resolved):** hcn/README.md:118 now hedges as paper.tex:99 does. The live arXiv abstract supports "the two
steps ... are proved in Lean". arXiv 2610.21511 is now at v2 (22 Oct, "Added references to prior and related work"), but
the normalized abstract is unchanged, so the hedge is still accurate.

**related_identifiers:** unchanged from v1.1.0. Leaving out the HCN paper is reasonable: its DOI is this record's own, and
v1.1.0 did not list the determinant paper either.

### Lows (two lanes rated the first two medium; all four verifiers rated them low, consistent with D6)

- **L1. The modular-objects clause is missing from the CFF abstract.** CITATION.cff:55-57 makes the scoped Heegner claim
  for the third entry without "it does use modular objects". The other nine carriers in the tree have that clause (the
  paper, .zenodo.json, the READMEs, the lakefile, HCN/Main). Add "(it does use modular objects: the Jacobi theta function
  and its modular transformation and, through OpenAI's proof, non-holomorphic Eisenstein series)". A related point: the new
  opening says all three entries are "without Heegner's method", but the clause sits only on the third, although the first
  proof's closure holds the same OpenAI Eisenstein machinery. That is an asymmetry, not a falsehood.
- **L2. The HCN replay sentence in .zenodo.json leaves out two things its siblings say.** Both sibling sentences carry
  "with the same Comparator and lean4export binaries, on the same machine; local, not sandboxed", and paper.tex:646 says the
  Lean-kernel half is not independent. The sentence also omits the outcomes: the closure audit agreed, up to
  Lean.Syntax.rec_1 and rec_2, and all five controls failed as required. Match the determinant sentence.
- **L3. CITATION.cff:65, "made the problem effectively solvable".** Write "the class number two problem". Baker and Stark's
  class number one results are 1966-67, so the bare "the problem" can mislead.
- **L4. "Splits into one Epstein zeta function per ideal class" drops the ½.** This is in .zenodo.json and the CFF. Compare
  ClassPartition.lean:529-530, paper.tex:84 ("half") and README.md:194.
- **L5. Wording in .zenodo.json:**
  - the first paragraph has two fragments ("Two proofs, by different routes, of ...", "And a third entry, which proves
    ...");
  - "class number exactly two exactly";
  - "The statement uses only Mathlib definitions" should be plural now.
- **L6. README.md:368:** the v1.1.0 entry has no date (2026-10-22). Every other version has one.
- **L7. hcn/README.md:118** is 157 characters against a wrap of about 128, and the commit message does not mention the
  Kimura edit.
- **L8. Optional:** the paper's no-priority sentence and its Kimura note are not in the metadata. Nothing in the metadata
  claims priority, so this is not misleading.
- **L9. For a later revision:** "no j-invariant or singular moduli occur in the closure" is true. bb's closure.tsv
  (`d143e029`) has 0 EllipticCurve constants and no jInvariant, kleinJ or ComplexMultiplication names. But the paper's own
  name scan (paper.tex:591) does not include those words, so the claim rests on bb's paper-review count (R1). Add the words
  to the documented scan, or cite the count.

### Info

- **I1. "No hcn run is triggered" holds for push only.** Pull-request path filters are matched against the whole PR diff,
  so run 39922273770 (pull_request, 4844a930) started at 08:06Z and was still running at 08:28Z. Its inputs are identical
  to those of 30c56fa's green runs. Let it finish green before the merge.
- **I2. CFF references:** only the HCN paper reference has a DOI (the others could take 23550992 and 23563656), and the
  identifiers leave out v1.0.0 (23550258). Both were already so before this commit.
- **I3. upload_type:** .zenodo.json says `software`; the live records are publication/preprint. Decide which one v1.2.0
  carries before pasting metadata into the record.
- **I4. The PR #2 body is stale.** It says the workflow "is untested on a GitHub-hosted runner". Do not use it as the
  merge-commit message.
- **I5. The commit's author address** contains "arda". It is the established public identity, the same on every commit on
  main.

### Conditions for the release, restated

1. The user decides R1, route (a) or (b). Under (b), a fix-up commit and a paper rebuild with read-back come first, and bb
   reviews that delta.
2. The PR run 39922273770 ends green. If a fix-up commit is pushed, its own pull-request run must end green.
3. Merge pinned with `--match-head-commit` to the head bb has passed. That is 4844a93 under (a), or the fix-up head
   under (b).
4. Re-check the Zenodo webhook before the tag and the GitHub release, so the tag cannot mint another version.
5. The deferred lows stay recorded as open: CODE-L1 to L3, DOCS-2 to DOCS-6, D13 and L1 to L9. Merging and publishing
   remain the user's decisions.

The pre-addendum review is kept as REVIEW_HCN_STAGING_pre_add3_11cf2fad.md.

---

## Addendum 4: after the merge, before Publish (route (a)), 2026-10-23 about 07:10 EDT

*AI review by bb, NOT an operator read-back.* bb ran every check itself, read-only. The lead reports that the user chose
route (a) and that Zenodo accepted the file modification (grace-period policy, request 2z4h0).

**Verdict: the repository side is VERIFIED.** bb cannot see the Zenodo edit draft without the user's token, and it did
not use the token. So the draft itself is unchecked; see the last section.

**What bb checked:**
- **The merge.** main is cdffef57c661. Its parents are 4386572b and 4844a93. Its tree, `2725fbad`, is identical to
  4844a93's tree, the head bb passed in Add.3. The merge was pinned as agreed.
- **The tag.** v1.2.0 is an annotated tag on cdffef57, with message "v1.2.0 (DOI 10.5281/zenodo.23578359)".
- **The CI runs:**
  - run 39922273770 (pull_request, 4844a930) ended success at 10:24Z;
  - two push runs at cdffef57 are in progress: 39943807484 (main) and 39943826604 (tag v1.2.0);
  - the tag run is expected, since GitHub does not apply path filters to tag pushes.
- **The release.** GitHub release v1.2.0 is published, not a draft. Its asset hcn-paper.pdf has md5
  `72c54583ae5592e36cbc78b6ba0f81e1`, the rev 13 paper that the user read back.
- **The zip.** The local tenth-discriminant-v1.2.0.zip (`696336d23ab99c8a90056d1bb6513824`, 7,432,263 bytes) is exactly
  `git archive --format=zip --prefix=tenth-discriminant-v1.2.0/ v1.2.0`. bb reproduced the md5. The same command
  reproduces v1.1.0's zip (`d65fc854`), so the convention is the same as before.
- **The public record.** At 11:10Z, 23578359 still shows v1.1.0's files and version None. That is expected until the edit is
  published.

**Release notes, three lows.** The notes are editable at any time, and the Zenodo record does not draw on them: the webhook
count is 0.
- **RN1.** The Heegner sentence has no "it does use modular objects" clause. This is the same point as L1.
- **RN2.** "The route follows a comment in Tao's tenth-discriminant thread" does not name LemmaLab or comment 698478. The
  paper and hcn/README.md credit LemmaLab by name.
- **RN3.** The replay sentence ("its own build of the project and of nanoda") leaves out the caveats: the dependencies were
  not rebuilt, and the replay used the same Comparator and lean4export binaries on the same machine. This is the same point
  as L2.
- The other claims hold. "Comments only" is VERIFICATION.md §1's wording for the Lean sources. "About three hours" is
  consistent with the run table. The 1,429 count, the history, and "the first two entries are unchanged" are right.

**Info.** The merge commit's author is the GitHub account identity. v1.1.0's merge 4386572 has the same author, so this is
not new.

**Before the user clicks Publish:** have the edit draft checked against the merged .zenodo.json. To let bb check it, the
lead saves the draft's JSON (`GET /api/records/23578359/draft`, token kept out of the file) and sends its path and md5.
Otherwise, bb checks the public record right after Publish. Either way, the record should have:
- title and description byte-equal to cdffef57:.zenodo.json;
- version v1.2.0, publication_date 2026-10-23, resource type publication/preprint;
- creators, license and keywords as in .zenodo.json;
- exactly two files, `696336d2` (the zip) and `72c54583` (the paper).

The pre-addendum review is kept as REVIEW_HCN_STAGING_pre_add4_00e64dd7.md.

---

## Addendum 5: the Zenodo edit draft of 23578359, 2026-10-23 about 07:25 EDT

*AI review by bb, NOT an operator read-back.* bb checked the lead's saved copy of the draft,
hcn/zenodo_draft_23578359.json (md5 `872b22f7075fcf3e488ae2c106de4060`, 13,245 bytes; it is `GET
/api/records/23578359/draft`). A grep of the file finds no bearer, token or authorization string.

**Verdict: PASS. The draft is ready for the user's Publish click.**

**How the draft compares with the merged cdffef57:.zenodo.json** (bb compared each field in Python):
- **Byte-equal:** title (134 bytes), description (8,065 bytes), keywords (13), version v1.2.0 and related_identifiers (5).
- **Creators:** the name "Murphy, Peter W." is equal. Zenodo added `affiliation: null`.

**Fields set by the lead, as the lead stated:**
- publication_date 2026-10-23, matching CITATION.cff and README.md;
- resource_type publication/preprint, matching the live v1.1.0 record;
- license `apache2.0`, the legacy id for .zenodo.json's Apache-2.0, as on v1.1.0's live record;
- access_right open.

**Identifiers:** DOI 10.5281/zenodo.23578359, concept 23550257, and the version relation is index 3, is_last.

**Files, exactly two:**
- tenth-discriminant-v1.2.0.zip, md5 `696336d23ab99c8a90056d1bb6513824`, 7,432,263 bytes. bb reproduced this one from the
  tag in Add.4.
- hcn-paper.pdf, md5 `72c54583ae5592e36cbc78b6ba0f81e1`, 674,693 bytes. This is the rev 13 paper the user read back, the
  same as the GitHub release asset.

The v1.1.0 copies are gone.

**The GitHub release notes** (md5 `edbb2a07`) fix RN1, RN2 and RN3:
- RN1: the clause on the Jacobi theta function and the non-holomorphic Eisenstein series is in.
- RN2: "LemmaLab's comment 698478".
- RN3: "the dependencies were not rebuilt, and it used the same Comparator and lean4export binaries on the same machine",
  with the outcomes: both kernels accepted, the closure audit agreed, and all five controls failed.
No internal strings.

**For the follow-up PR** (add to the deferred lows): .zenodo.json still says `upload_type: software`, while the record is a
preprint (I3). Align the file with the record, so that a future webhook or copy does not reintroduce `software`.

**After Publish,** bb will re-check the public record: status published; version v1.2.0; the two files above;
records/23550257/latest resolves to it; DataCite metadata updated.

The pre-addendum review is kept as REVIEW_HCN_STAGING_pre_add5_870a3d02.md.

---

## Addendum 6: the published record, 2026-10-23 at 12:03Z

*AI review by bb, NOT an operator read-back.* bb's own read-only fetches; the saved copies are in scratch directory rel4844/bb/:

| file | md5 |
|---|---|
| pub_23578359.json | `13dc60fe9901f9a21978f2684e843e58` |
| pub_dc23578359.json | `a5966549b03ea033994d315ae4f0ad99` |
| pub_dc_concept.json | `5566d749a12aff1a2379fa8224e191e6` |

**Verdict: VERIFIED. v1.2.0 is published as intended, and R1 is closed.**

**Zenodo:**
- Record 23578359 is published, updated 12:01:59Z. It carries version v1.2.0, publication_date 2026-10-23, preprint,
  apache2.0 and open access.
- Its title, description, keywords and related_identifiers are equal to cdffef57:.zenodo.json.
- It holds exactly two files. bb downloaded both from the public record and hashed them:
  - hcn-paper.pdf, `72c54583ae5592e36cbc78b6ba0f81e1`, 674,693 bytes;
  - tenth-discriminant-v1.2.0.zip, `696336d23ab99c8a90056d1bb6513824`, 7,432,263 bytes.
- The concept has four versions: v1.2.0 23578359 (10-23), v1.1.0 23563656, v1.0.1 23550992 and v1.0.0 23550258 (all 10-22).

**Resolution.** doi.org/10.5281/zenodo.23578359, doi.org/10.5281/zenodo.23550257 and records/23550257/latest all
resolve to records/23578359.

**DataCite.** Both the version DOI and the concept DOI are findable, with version v1.2.0, updated 12:02:00Z, Issued
2026-10-23, type Preprint, the three-entry title, and a description that begins "... three papers". The duplicate of
v1.1.0 is gone from DataCite's view of both DOIs.

**CI.** The push runs at cdffef57 were still running at 12:03Z: 39943807484 on main and 39943826604 on tag v1.2.0. Their
inputs are identical to the green runs at 4844a93 and 30c56fa. bb will check their conclusions when asked.

**Open for the follow-up PR:**
- L1 to L7;
- .zenodo.json upload_type;
- CODE-L1 to L3 and DOCS-2 to DOCS-6 (VERIFICATION.md's "three times" should be four, the Run 2 note, the §1 list, D9,
  D13);
- L9 (scan words), for a later revision.

**Housekeeping.** The four large export files in final_1052154/equiv/ (export_P/R 22a3868d, chal_P/R afd206cc) were
re-hashed, appended to deleted_exports_md5.txt, and deleted. The hashes and logs are kept.

The pre-addendum review is kept as REVIEW_HCN_STAGING_pre_add6_a14bfb04.md.
