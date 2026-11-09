# ASSEMBLER_REPORT: real-dirichlet-dbn-lean (pub_assembler, 2026-10-29)

*AI work (pub_assembler). Nothing public was created: no GitHub repo, no remote, no push, no Zenodo. No lake, no
lean and no external code was run.*

## Summary

- **Repository.** `[local path]`, branch `main`, one local commit `6a1930d1` by
  "Dr. Murphy <[the author's GitHub no-reply e-mail]>" (repo-local identity), with the trailer
  `Co-Authored-By: Claude Opus 5.5` and NO Claude-Session line. There is no remote. The tree is
  chown [owner]:staff, and 126 files are tracked.
- **Lean chain** for `bb_real_primitive_meaning_oai`: 29 modules.
  - 7 island modules;
  - 13 Gen modules;
  - 6 Gauss modules plus GaussBridge;
  - BbOaiRealPrim and BbOaiMeaning.

  The 7 check/ref/tamper/control files are also included.
- **md5 cross-check.**
  - Every one of the 73 md5s quoted in bb's reviews MATCHES, with 0 mismatches.
  - All 26 island/Gen/Gauss modules match bb's full-md5 build log (oaiport `progress.txt` 3978e272).
  - GaussBridge and BbOaiMeaning match `meaning_progress.txt` (ca072e77).
  - 58 of 59 entries match bb's MD5SUMS.txt files. The one exception is a deliberately redacted log; see below.
  - **Nothing is missing, and nothing was substituted.**
- **Island provenance.**
  - 5 of the 7 island files are byte-identical to `DrMurphyIsIn/qrh-debruijn-newman@afd94c7:lean/dbn`.
  - DBNHadamardMean and DBNHadamardProduct differ by exactly the contrarian's 2-line port.
  - I regenerated that port as `lean/patches/0001,0002`. Applying them to afd94c7 reproduces bb's bytes; this was
    checked with `patch` and `cmp`.
  - The DBNHadamardMean repair (`by linarith [norm_nonneg (P₀ z)]`) is NOT the same text as qrh-debruijn-newman's
    own 0002 patch (`neg_one_lt_zero.le.trans …`). It is bb's audited version.
- `paper/`: pub_writer's files (main.tex, refs.bib, and build products) were present at commit time. They are
  left untracked and were not touched. The `chown -R` did change the owner of pub_writer's root-owned build
  products.

## Where the bytes came from

bb's `synthesis_1029/bb/` subdirectories hold only some of the chain sources: GenStrip, GaussBridge,
BbOaiRealPrim, BbOaiMeaning and the check files. The island, 12 Gen and 6 Gauss sources exist only in bb's build
tree, `[auditor's tree]/review_cn1/p1p6/oaiport/src/`. That is the tree whose md5s bb's `progress.txt` records and
whose port diff against `orig/` bb reports as empty.
- I copied the files that exist in `synthesis_1029/bb/` from there.
- I copied the rest from `oaiport/src/`.
- Where both exist they are identical (checked).
- `BbDefsClosure.lean` in that src dir (root-owned, 16:51, probably bb's ChallengeDefs work) was NOT taken.

## File inventory (md5 prefix; cross-check status)

| File | md5 | Status |
|---|---|---|
| lean/OAI_PIN | d1608201 | written by the assembler (new file) |
| lean/checks/BbOaiMeaningCheck.lean | 1d916b9c | review-quoted 1d916b9c (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/checks/BbOaiMeaningRef.lean | e536c8cf | review-quoted e536c8cf (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/checks/BbOaiMeaningTamper.lean | 120230eb | review-quoted 120230eb (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/checks/BbOaiRealPrimCheck.lean | a4a6d612 | review-quoted a4a6d612 (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/BbOaiRealPrimRef.lean | 38ade31b | review-quoted 38ade31b (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/BbOaiRealPrimTamper.lean | dc3fa3e1 | review-quoted dc3fa3e1 (REVIEW_GAUSS_SIGN_AND_OAI(B.5)): MATCH |
| lean/checks/BbOaiSkip.lean | 8ed96895 | not quoted in reviews; byte copy of synthesis_1029/bb/oaiport/BbOaiSkip.lean (= bb build tree) |
| lean/checks/rc3_audit/BbD2bCheck.lean | eff46318 | review-quoted eff46318 (REVIEW_D2b_BRIDGE): MATCH |
| lean/checks/rc3_audit/BbD2bTamper.lean | 825405c9 | review-quoted 825405c9 (REVIEW_D2b_BRIDGE): MATCH |
| lean/checks/rc3_audit/BbD2bpCheck.lean | 6e928e9f | review-quoted 6e928e9f (REVIEW_D2bp_CHI4): MATCH |
| lean/checks/rc3_audit/BbD2bpTamper.lean | ef39dcf6 | review-quoted ef39dcf6 (REVIEW_D2bp_CHI4): MATCH |
| lean/checks/rc3_audit/BbD2cCheck.lean | 3a297289 | review-quoted 3a297289 (REVIEW_D2c_STRIP): MATCH |
| lean/checks/rc3_audit/BbD2cTamper.lean | 911b2350 | review-quoted 911b2350 (REVIEW_D2c_STRIP): MATCH |
| lean/checks/rc3_audit/BbGauss3Check.lean | 7465025b | review-quoted 7465025b (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/rc3_audit/BbGauss3Tamper.lean | 25d18562 | review-quoted 25d18562 (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/rc3_audit/BbGaussBridgeCheck.lean | 4634e1fe | review-quoted 4634e1fe (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/checks/rc3_audit/BbGaussBridgeTamper.lean | 120230eb | review-quoted 120230eb (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/checks/rc3_audit/BbGaussCheck.lean | 655f0d76 | review-quoted 655f0d76 (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/rc3_audit/BbGaussTamper.lean | 71f455cd | review-quoted 71f455cd (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| lean/checks/rc3_audit/BbGenAx.lean | 0852b857 | review-quoted 0852b857 (REVIEW_GEN_D1_D2a): MATCH |
| lean/checks/rc3_audit/BbGenCheck.lean | 2a6ad518 | review-quoted 2a6ad518 (REVIEW_GEN_D1_D2a): MATCH |
| lean/checks/rc3_audit/README.md | 66f26a16 | written by the assembler (new file) |
| lean/gauss/GaussBridge.lean | 4f746054 | review-quoted 4f7460543cf4dc51909bacec1ae45b5b (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/gauss/GaussCRT.lean | dce09dba | review-quoted dce09dba (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gauss/GaussPow.lean | 16bd30ef | review-quoted 16bd30ef (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gauss/GaussPrime.lean | 6fb94967 | review-quoted 6fb94967 (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gauss/GaussQuad.lean | 51b4e494 | review-quoted 51b4e494 (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gauss/GaussSign.lean | 03883647 | review-quoted 03883647 (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gauss/GaussTwo.lean | 3800b2cc | review-quoted 3800b2cc (REVIEW_GAUSS_SIGN_AND_OAI(A.1)): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenBridge.lean | 5691f87d | review-quoted 5691f87d (REVIEW_D2b_BRIDGE,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenChi4.lean | 9acc262c | review-quoted 9acc262c (REVIEW_D2bp_CHI4,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenDefs.lean | c5c6e856 | review-quoted c5c6e856 (REVIEW_GEN_D1_D2a,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenFourier.lean | 261aa493 | review-quoted 261aa493 (REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenHeatApprox.lean | 282fe6c7 | review-quoted 282fe6c7 (REVIEW_GEN_D1_D2a,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenM1Approx.lean | 23f22b65 | review-quoted 23f22b65 (REVIEW_GEN_D1_D2a,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenM1Parametric.lean | 99f5dfdc | review-quoted 99f5dfdc (REVIEW_GEN_D1_D2a,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenMellin.lean | cb5c2820 | review-quoted cb5c2820 (REVIEW_D2b_BRIDGE,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenMellin2.lean | 67e1af81 | review-quoted 67e1af81 (REVIEW_D2b_BRIDGE,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenScale.lean | 6f608628 | review-quoted 6f608628 (REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenStrip.lean | 8aa81558 | review-quoted 8aa81558 (REVIEW_D2c_STRIP,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenTheta.lean | 3dbf6dec | review-quoted 3dbf6dec (REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/gen/GenThetaFE.lean | 8aeec9b0 | review-quoted 8aeec9b0 (REVIEW_D2bp_CHI4,REPORT_OAI_PORT): MATCH; bb progress.txt full md5: MATCH |
| lean/island/DBNHadamard.lean | 46c3b886 | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 byte-identical |
| lean/island/DBNHadamardCount.lean | e76f64ba | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 byte-identical |
| lean/island/DBNHadamardLinear.lean | 1ca47174 | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 byte-identical |
| lean/island/DBNHadamardMean.lean | 8069c2da | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 + port patch |
| lean/island/DBNHadamardProduct.lean | da8f08cd | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 + port patch |
| lean/island/DBNHurwitz.lean | b4d07462 | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 byte-identical |
| lean/island/DBNStep.lean | f6e28cd1 | bb progress.txt 3978e272 full md5: MATCH; = qrh-debruijn-newman afd94c7 byte-identical |
| lean/lakefile-stanza.lean | b2a0cedc | written by the assembler (new file) |
| lean/main/BbOaiMeaning.lean | 23ea25e9 | review-quoted 23ea25e9 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| lean/main/BbOaiRealPrim.lean | 4c569252 | review-quoted 4c569252 (REVIEW_GAUSS_SIGN_AND_OAI(B.2)): MATCH |
| lean/patches/0001-prod_le_prod0-rename.patch | 5cbeceb6 | written by the assembler (new file) |
| lean/patches/0002-posLog_le_posLog-hypothesis.patch | b622f7f8 | written by the assembler (new file) |
| logs/README.md | f1db811b | written by the assembler (new file) |
| logs/comparator_sandboxed/README.md | 218aa2be | written by the assembler (new file) |
| logs/five_checker/meaning/km_ctrl_con-leche.out | 0be9c25a | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_ctrl_con-ron.out | b6de81d2 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_ctrl_leanchecker-paranoid.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_ctrl_leanchecker.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_ctrl_nanoda.out | b9778deb | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_meaning_con-leche.out | 8a3b30ac | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_meaning_con-ron.out | 0eaef7e3 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_meaning_leanchecker-paranoid.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_meaning_leanchecker.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/km_meaning_nanoda.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/meaning/meaning.sh | 4d453817 | review-quoted 4d453817 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/five_checker/meaning/meaning_progress.txt | ca072e77 | review-quoted ca072e77 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/five_checker/realprim/kernels_realprim.sh | 8f7ce056 | review-quoted 8f7ce056 (REVIEW_GAUSS_SIGN_AND_OAI(B.6)): MATCH |
| logs/five_checker/realprim/kernels_realprim_progress.txt | cf9b447e | review-quoted cf9b447e (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| logs/five_checker/realprim/kr_ctrl_con-leche.out | 0be9c25a | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_ctrl_con-ron.out | 326ab1ed | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_ctrl_leanchecker-paranoid.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_ctrl_leanchecker.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_ctrl_nanoda.out | bdf39d9b | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_realprim_con-leche.out | ccbb8840 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_realprim_con-ron.out | 74fe90c4 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_realprim_leanchecker-paranoid.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_realprim_leanchecker.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/five_checker/realprim/kr_realprim_nanoda.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/numerics/bb_d2b_numeric.out | 8fda5547 | review-quoted 8fda5547 (REVIEW_D2b_BRIDGE): MATCH |
| logs/numerics/bb_d2b_numeric.py | 6735bae3 | review-quoted 6735bae3 (REVIEW_D2b_BRIDGE): MATCH |
| logs/numerics/bb_gauss3_numeric.out | 41b89bc3 | review-quoted 41b89bc3 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/numerics/bb_gauss3_numeric.py | 1de99c29 | review-quoted 1de99c29 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/numerics/bb_gauss_numeric.out | e384f03a | REDACTED copy (home path -> [home] in line 1); original 5ef0d24b quoted in REVIEW_GAUSS_SIGN_AND_OAI and in bb MD5SUMS |
| logs/numerics/bb_gauss_numeric.py | 87fdbf9a | review-quoted 87fdbf9a (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/oai_env/BbOaiMeaning.out | d41d8cd9 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/oai_env/BbOaiMeaningCheck.out | 27869d87 | review-quoted 27869d87 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/oai_env/BbOaiMeaningRef.out | beda0c3d | review-quoted beda0c3d (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/oai_env/BbOaiMeaningTamper.out | 51057f8a | review-quoted 51057f8a (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/oai_env/BbOaiRealPrimCheck.out | df0f7fa4 | review-quoted df0f7fa4 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/oai_env/BbOaiRealPrimRef.out | 6ec3ef7a | review-quoted 6ec3ef7a (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/oai_env/BbOaiRealPrimTamper.out | 7804cd81 | review-quoted 7804cd81 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/oai_env/build.sh | b0edbe53 | review-quoted b0edbe53 (REVIEW_GAUSS_SIGN_AND_OAI(C),REPORT_OAI_PORT): MATCH |
| logs/oai_env/progress.txt | 3978e272 | review-quoted 3978e272 (REVIEW_GAUSS_SIGN_AND_OAI(C)): MATCH |
| logs/rc3_audit/BbD2bCheck.out | 5bfa52e3 | review-quoted 5bfa52e3 (REVIEW_D2b_BRIDGE): MATCH |
| logs/rc3_audit/BbD2bTamper.out | b15daa47 | review-quoted b15daa47 (REVIEW_D2b_BRIDGE): MATCH |
| logs/rc3_audit/BbD2bpCheck.out | 875300e2 | review cites "out of the fixed run" without md5; byte copy of synthesis_1029/bb/d2bp/ |
| logs/rc3_audit/BbD2bpTamper.out | 92ff7c0b | review-quoted 92ff7c0b (REVIEW_D2bp_CHI4): MATCH |
| logs/rc3_audit/BbD2cCheck.out | a2700ab0 | review-quoted a2700ab0 (REVIEW_D2c_STRIP): MATCH |
| logs/rc3_audit/BbD2cTamper.out | 7a1d37b6 | review-quoted 7a1d37b6 (REVIEW_D2c_STRIP): MATCH |
| logs/rc3_audit/BbGauss3Check.out | 94180a80 | review-quoted 94180a80 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/rc3_audit/BbGauss3Tamper.out | acb9a69f | review-quoted acb9a69f (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/rc3_audit/BbGaussBridgeCheck.out | b6b03b17 | review-quoted b6b03b17 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/rc3_audit/BbGaussBridgeTamper.out | af3f6da3 | review-quoted af3f6da3 (REVIEW_GAUSS_BRIDGE_ADD1): MATCH |
| logs/rc3_audit/BbGaussCheck.out | e01ba12f | review-quoted e01ba12f (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/rc3_audit/BbGaussTamper.out | 3d9d6a15 | review-quoted 3d9d6a15 (REVIEW_GAUSS_SIGN_AND_OAI): MATCH |
| logs/rc3_audit/BbGenAx.out | 8eeb3b41 | review-quoted 8eeb3b41 (REVIEW_GEN_D1_D2a): MATCH |
| logs/rc3_audit/BbGenCheck.out | 8313d2e1 | review-quoted 8313d2e1 (REVIEW_GEN_D1_D2a): MATCH |
| logs/rc3_audit/GaussBridge.out | 26c56f95 | not quoted in reviews; matches bb MD5SUMS.txt |
| logs/rc3_audit/gen_build_progress.txt | c35438f4 | review-quoted c35438f4 (REVIEW_GEN_D1_D2a): MATCH |

The repo also contains the following files outside the manifests (all written by the assembler):
- README.md
- NOTICE.md
- LICENSE (Apache-2.0, a byte copy of newman's LICENSE, 3b83ef96)
- LICENSING.md
- CITATION.cff
- .zenodo.json (no token; JSON validated)
- .gitignore
- .github/workflows/verify.yml
- scripts/verify_md5.sh
- scripts/materialize.sh
- provenance/ISLAND_SOURCE
- challenge/README.md

`scripts/verify_md5.sh` passes: 55 + 57 entries, no unlisted files.

## Reproduction recipe (also in README "Reproducing it")

bb did NOT use Lake. bb compiled with plain `lean` (v4.34.1), one module at a time, against the built tree
`[local path] replay tools]`. That tree is a materialised copy of openai/math `lean/` at `adc7f1241b42e322a6451854ab7e4b4c146bf78a`.

**Pins, recorded in `lean/OAI_PIN`:**

| Item | Pin |
|---|---|
| lakefile.lean | c8078fb2 |
| lake-manifest.json | 8c3ec864 |
| Mathlib | d13f23b723b8… |
| lean-toolchain | `leanprover/lean4:v4.34.1` (fe6195d0) |
| Nonvanishing.lean | ea8efdb1 |
| DirichletSevenEighths.lean | 4870cf09 |

- **Patches.** The only patches bb describes are OpenAI's own 23 `lean/patches/*-lean4341.patch`, which
  OpenAI's lakefile applies, plus our 2-line island port. Our port is vendored already applied, with the patch
  files kept as provenance.
- **Not vendored.** Nothing of OpenAI's is vendored. There is no separate lakefile or manifest of ours: OpenAI's
  lakefile must be the workspace root, because its hooks patch dependencies before resolution. So the pin IS
  their lakefile and manifest, md5-checked by `materialize.sh`.

**Build order** (bb's oaiport/build.sh, plus EXTRA_MODULES in meaning.sh):

```
DBNHadamardCount DBNHadamardLinear DBNHadamardMean DBNHadamardProduct DBNStep DBNHurwitz DBNHadamard
GenFourier GenDefs GenHeatApprox GenM1Approx GenM1Parametric GenScale GenTheta GenMellin GenMellin2 GenBridge
GenStrip GenThetaFE GenChi4 GaussQuad GaussPrime GaussCRT GaussPow GaussTwo GaussSign GaussBridge
BbOaiRealPrim BbOaiMeaning
```

Each is compiled with `lean -R . -o M.olean`. LEAN_PATH is:
- the toolchain's `lib/lean`;
- the build directory;
- `[local replay tools]/.lake/build/lib/lean`;
- every `[local replay tools]/.lake/packages/*/.lake/build/lib/lean`.

**The Lake route** (`scripts/materialize.sh`, `lean/lakefile-stanza.lean`, `.github/workflows/verify.yml`) is
modelled on qrh-debruijn-newman's materialize pattern, which has passed CI before. It:
1. clones openai/math at the pin;
2. checks all six pin md5s;
3. copies our 36 .lean files flat into the root, refusing module-name collisions;
4. appends five lean_lib stanzas, which restore `autoImplicit := true` to match bb's plain-lean defaults;
5. optionally (`--check-island`) re-derives `lean/island/` from afd94c7 plus the patches.

**This Lake route has NEVER been run**, and the README says so. verify.yml greps both axiom lines and the
`agree = true` counts, checks that the Ref output equals the tail of the Check output (validated on bb's logs),
and requires the tampers to fail with exactly 3 and 2 errors.

## Missing, caveats, and items for the lead

1. **Sandboxed Comparator: placeholders only.** `challenge/` has a README only. bb's drafts in
   `pub_lambda_chi/challenge/` (Challenge.lean, ChallengeDefs.lean, tampers, configs, 16:54) were NOT copied,
   because they are unverified. `logs/comparator_sandboxed/README.md` is a placeholder.
2. **The ndjson exports are not vendored.** meaning.ndjson is 6888b248 and 1.73 GB; realprim.ndjson is ae0c51bd;
   ctrl.ndjson is bf973608. Their md5s are recorded in `logs/README.md`.
3. **A provenance observation, not a finding against bb.**
   - `[local path] replay tools]/.lake/packages` has mtime 10-24, and a sibling `packages_reclone_2026-10-24/` exists.
   - The mathlib checkout HEAD is d13f23b, and its Mathlib.olean is dated 10-07.
   - bb's provenance check (REPORT_OAI_PORT (b)) covered OAI sources, the lakefile, the manifest, the toolchain
     and patches/. It did not cover each dependency package checkout.
   - bb's statement that nothing in `[local path] replay tools]` is newer than 15:04 still holds.
4. **One modified log.** In `logs/numerics/bb_gauss_numeric.out`, the `/Users/[owner]` prefix in a SymPy
   warning was replaced with `[home]`. The original is 5ef0d24b, the copy is e384f03a, and this is documented in
   `logs/README.md`. No other committed text has a local absolute path. bb's recorded scripts (`*.sh`) use
   `[home]/...`, and their comments mention `[local path] replay tools]`; I kept them as records.
5. **bb's wording slip in REVIEW_D2bp_CHI4.** It calls the first-run output "BbD2bpCheck_run1.out (8994119b)", but
   8994119b is the first-run `.lean` (`BbD2bpCheck_run1_8994119b.lean`); the `.out` is f1e1f7c9. Neither run1 file
   is vendored, since they are superseded. The fixed-run `BbD2bpCheck.out` (875300e2) has no md5 quoted in the review.
6. **Not vendored, by scope.** The χ₋₄ composition (BbOaiComp, BbOaiBridge, k_* logs) and the prime-conductor
   composition (BbOaiPrime, kp_* logs) are not included. They are not in the closure of the headline. The README
   history does not depend on them.
7. **Items to confirm.**
   - The AI-use statement in README, NOTICE and CITATION names two sessions: "one session developed the Gen,
     theta/Mellin, Gauss and meaning-link modules" (the contrarian, per bb's file headers) and bb for the audit,
     compositions and checks. The paper should use the same wording, and the user should confirm it.
   - The title of arXiv:2610.27343 is not cited, because I could not verify it; it is cited by authors and id
     only.
   - CITATION.cff has no `repository-code` URL and no date, and .zenodo.json carries version v1.0.0. Both are
     to be set at the publication gate.

## Addendum 1 (challenge files, commit 50000fa)

- **Copied byte-identically.** The source was `pub_lambda_chi/challenge/` (bb's MD5SUMS.txt 6c933c84; I verified it
  myself before relying on it). Copied: ChallengeDefs, Challenge, TamperA/B, config{,_tamperA,_tamperB}.json,
  CHALLENGE_NOTES.md, both MD5SUMS files, and preflight/ (22 files, preflight/MD5SUMS.txt 9a359979).
- **md5 checks.** All 8 + 22 entries match, and `diff -rq` against the source is empty apart from our README.
- **Verbatim definitions.** I checked that ChallengeDefs contains GenTheta lines 16–28 and GenThetaFE lines 19–23,
  29 and 264–273 verbatim, as contiguous blocks.
- **Local paths.** None in the copied files. preflight.sh uses `[home]/...`, kept as a record.
- **challenge/README.md replaced.** It explains:
  - the trusted base (Mathlib d13f23b plus the 6 constants thetaC, PhiC, PhiC._proof_1/_2, parityK and Hchi,
    verbatim);
  - that the solution must NOT import ChallengeDefs, because Comparator compares ConstantInfo across the two
    environments;
  - that the pre-flight is local and not Comparator;
  - that the sandboxed run is PENDING.
- **Other files updated.** The top README now has the status line, the trust-base bullet and the layout entry.
  `scripts/verify_md5.sh` now also checks the two challenge manifests; all four pass. The verify.yml trigger paths
  now include challenge/.
- Still no remote and no push, and paper/ is still untracked.

## Addendum 2

provenance/PROVENANCE.md added (local [local path] replay tools] .lake/packages not hashed; sandboxed run rebuilds from public pins). Challenge copy re-checked identical to bb (6c933c84). paper/ still untracked.
