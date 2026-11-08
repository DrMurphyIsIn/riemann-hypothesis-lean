# REVIEW_RK2_RELEASE_v110: bb's pre-push review of riemann-hypothesis-lean release/v1.1.0 (73e1d72; 4 commits on origin/main 3e04e44)

2026-11-08. **AI review by bb, NOT an operator read-back.** Publishing is the user's word, which the lead reports as given.

**Method.**
- bb's workflow [workflow run] ran 2 lenses: content integrity, and public hygiene with metadata.
- **Its adversarial verifiers did not run** (rate limit). bb verified the load-bearing items itself (✓bb).
- Git was read-only, with --no-optional-locks. No credential file was opened.

## Verdict: technical PASS (content, assets and integrity). Fix W-1 to W-4 (wording, all cheap) before the push; the rest are nits

### Checked ✓
- **f6163bc** is the reviewed package minus the 4 large certificates. MANIFEST md5 34c17910; 106/110 rows match from the archive, and
  the 4 missing are exactly K3_L2_{even,odd} and K4_L2_{even,odd}. No commit ever held the 4 large files.
- **3b0a06b** changes only run_export.sh, and only as bb's nit asked: it logs each tool's md5, and a missing tool is a logged FAIL.
- **The assets.** All 4 local .xz assets pass xz -t and decompress to exactly the MANIFEST md5/size and the originals' sha256.
- **fetch_assets.sh** checks the .xz sha256, then the .lean sha256, size and md5. It fails closed, uses mktemp with a trap, and has
  no curl|sh or eval. The URL is pinned to the v1.1.0 tag and the content to sha256. Offline pass and fail runs behave.
- **107/110 MANIFEST rows** are recomputed from git archive 73e1d72 plus the local fetch. The 3 that differ are exactly the
  RELEASE_ASSETS.md list: README append-only, exp_emit.py docstring only, run_export.sh per 3b0a06b.
- **The kernel-check claims** in README §11, the CHANGELOG, .zenodo.json and the notes match REVIEW_RK2_C: 11/18 KERNEL; the
  hypothesis sets; three axioms; Lean 4.34.1 plus nanoda. A static grep finds no native_decide, sorry, admit, skipKernelTC, extern
  or axiom. The table floors round down correctly. The unpublished, unrefereed Theorem RK memo is stated.
- **Hygiene.** No Claude-Session trailer; no absolute paths, usernames, emails or UUIDs in the diff; CITATION and .zenodo.json parse,
  with Apache-2.0, version 1.1.0, no token and no DOI claimed.

### Fix before the push (public wording; W-1 to W-4)
- **W-1 (✓bb).** The package README's first line still says "(release candidate, DRAFT)" (rk2-weil-floors/README.md:1), and it keeps
  internal process wording. Make it the release title.
- **W-2 (✓bb).** README §11 :266–267 says "the kernel checks a negative direction of its head matrix, so there is no floor". The
  kernel-checked refusal assumes the ARB box (EP5_E1_even_neg.lean :238–240: `hbox → vᵀGv < 0`). Write "given the ARB box, the
  kernel checks a negative direction …".
- **W-3.** The top-level docs call every cell's paper hypothesis "Theorem RK", but EP5's is Theorem RK′, the signed self-dual variant
  (Asm_EP5_L145.lean:6; bb's earlier N-1). Fix in README §11, the CHANGELOG, the Zenodo description and the notes.
- **W-4.** The release notes, CHANGELOG and Zenodo text leave out what README §11 says: the Theorem RK paper proof is AI-written and
  unrefereed. Add it. Set date-released and the CHANGELOG date to the actual push date (they say 2026-11-07).

### Nits
- check_export.sh and run_export.sh use BSD-only `stat -f` and `md5 -q`. On GNU the 1 MB guard degrades, though the nanoda
  "Checked N > 0" check still blocks a vacuous pass. State "macOS/BSD" in "How to check", or use wc -c later.
- fetch_assets.sh leaves a pre-existing wrong file in place if a replacement fails, and ignores unknown arguments.
- If a Zenodo v1.1.0 is made, upload the 4 .xz assets there too.
- The trailers name Claude Opus 5.5, while PREP says the authoring agent ran Fable 5.1. Make the trailer accurate in future
  commits; rewriting history is not needed.
- "Changes nothing else" understates the edits: LICENSING.md, README, CITATION and .zenodo.json also change. PREP's "5 relative
  names" undercounts, though README :105 covers them all. Unchanged top-level README text is slightly stale with v1.1.0 added.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-08): fix commit a076cad on release/v1.1.0 (unpushed). PASS

- **The diff from 73e1d72 to a076cad** touches only 5 files (14 lines added, 11 removed).
- **W-1 ✓.** The package README title is now "rk2-weil-floors: kernel-checked floors of Weil's form R_K on fixed windows". The
  provenance line no longer cites internal reviews or "the user's decision".
- **W-2 ✓.** The refusal sentence now reads "given the ARB box, the kernel checks a negative direction …".
- **W-3 ✓.** RK′ is named for EP5 in README §11, the CHANGELOG, .zenodo.json and RELEASE_NOTES (62ab326d).
- **W-4 ✓.** The notes say "AI-written and AI-reviewed, and it has not been refereed" (CHANGELOG, .zenodo.json, notes). The dates are
  2026-11-08 in the CHANGELOG and CITATION.
- **The BSD stat/md5 caveat** is in "How to check".
- **.zenodo.json** parses, with v1.1.0 and Apache-2.0.
- **The commit identity** is the same author identity as main's history. The trailer is Co-Authored-By only.

**Verdict.** The release is technical PASS, and ready to push and tag on the user's word. It needs a Zenodo version only if the user
supplies the token; bb never handles it.

AI review by bb, NOT an operator read-back.

## Post-publication check (2026-11-08)
- **The remote, by ls-remote.**
  - refs/heads/main = 8c45caa, which is a076cad plus the DOI note only: 2 lines in CITATION.cff and README.md, adding
    10.5281/zenodo.24053448.
  - refs/tags/v1.1.0 (annotated, afc097d6) peels to a076cad, the reviewed commit ✓.
  - The trailer is Co-Authored-By only.
- **The Zenodo record (10.5281/zenodo.24053448)** is as reported by the lead. bb did not access Zenodo or any token.
