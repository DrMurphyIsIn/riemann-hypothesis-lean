# bb: review of the release repository [local path] (HEAD e676c49)

*AI review by bb, NOT an operator read-back.* Fri 2026-10-30. Read-only: nothing was edited, built or pushed.

## Verdict

**The artifacts are SOUND.** Every byte that carries the result traces to bb's audited records. **The prose is STALE in places**:
the README and the metadata predate the sandboxed Comparator result, and two paper-level errors recur in the README. There are
no secrets and no personal paths. History is clean.

## 1. Artifacts: md5 trace against bb's records

- **Method.** bb built an index of 908 files from its own records ([auditor's tree]/review_cn1/p1p6, pub_lambda_chi,
  synthesis_1029/bb), then matched every tracked file by md5.
- **160 tracked files; 136 are byte-identical to a bb record.** That covers every Lean source in lean/island, gen, gauss,
  main and checks (with checks/rc3_audit), all of challenge/ and challenge/preflight, and every log in
  logs/five_checker/{meaning,realprim}, logs/oai_env and logs/rc3_audit, with one exception, below.
- **The one changed log:** `logs/numerics/bb_gauss_numeric.out` (e384f03a; bb's original is 5ef0d24b).
  - The diff is one line: the absolute path in a SymPy deprecation warning, `/Users/…`, became `[home]/…`.
  - logs/README.md l. 65 documents this and gives the original md5. Acceptable.
- **The 23 other unmatched files** are the assembler's own: README, the metadata, LICENSE/LICENSING/NOTICE, the scripts,
  verify.yml, OAI_PIN, the lakefile stanza, the manifests and the provenance notes.
- **lean/patches/0001 and 0002** are exactly the two hunks of bb's island_port.diff (6c7e9709): prod_le_prod₀ at
  DBNHadamardProduct:204, and the posLog hypothesis at DBNHadamardMean:113.
- **provenance/ISLAND_SOURCE** pins DrMurphyIsIn/qrh-debruijn-newman afd94c7, lean/dbn, the 7 modules and the 2 patched
  modules. That is correct.
- **The repo's own manifests verify:** lean/MD5SUMS.txt 55/55, logs/MD5SUMS.txt 57/57, challenge/MD5SUMS.txt 8/8,
  challenge/preflight/MD5SUMS.txt 22/22. Zero mismatches.
- **Hygiene:**
  - no `/Users/` or scratch directory paths in any tracked file;
  - no token, secret or key strings in the metadata, scripts or workflow;
  - 6 commits, all authored "Dr. Murphy <…noreply…>", with no Claude-Session trailers (public-repo rule);
  - paper/ is untracked so far.
- **.zenodo.json `isDerivedFrom 10.5281/zenodo.23324360`** is correct. That is the qrh-debruijn-newman v1.1.0 version DOI, and
  afd94c7 is v1.1.0 plus one commit that touched only CITATION, README and paper files, with no `lean/` change
  (`git diff v1.1.0 afd94c7 -- lean/` is empty).

## 2. README.md (fd004c37): fixes

**R1 (stale; l. 3–6, the status box).** "replayed by five independent checkers … written independently by the auditor … the
sandboxed run against it is still pending". New:
> **Status: local release candidate, not yet public.** The Lean proof is complete. Five checkers from three implementation
> lineages replayed it locally, and a sandboxed Comparator run against a separately written challenge (`challenge/`) accepted
> it (`logs/comparator_sandboxed/`). The paper is being written (`paper/`). No DOI has been assigned yet.

**R2 (stale; l. 171–181).** Replace the "local build environment" bullet's last two sentences and the "What has not been done
yet" paragraph with the result:
> The sandboxed Comparator run (`logs/comparator_sandboxed/`) rebuilt OpenAI's environment from the public pins, with Mathlib
> from its official build cache at `d13f23b`. Its solution export is byte-identical to the one bb made from this local tree
> (md5 `5ca44ad5…`), which closes the unhashed-checkout gap for the theorem's closure, relative to that cache. That run:
> - was in a bwrap sandbox (uid 0, all capabilities dropped);
> - used Comparator v4.34.0 with Lean's kernel and nanoda, then the paranoid set (leanchecker-paranoid, nanoda, con-leche,
>   con-ron, Lean's kernel; lean4lean N/A);
> - accepted the theorem, and rejected both tampered challenges.
>
> Its logs were relayed to bb (REVIEW_COMPARATOR_LAMBDA_CHI.md).

**R3 (l. 4, l. 135; "independent" checkers).** "Five independent checkers" → "Five checkers, from three implementation
lineages (Lean's kernel, twice; nanoda; the con-leche/con-ron pair)". This matches the paper's §5.2.

**R4 (l. 74; the constant count, the same error as paper C2).** Old: "uses 43 constants for the first half and the same
vocabulary for the second. Every one of them comes from Mathlib or Lean's core library, except `DBN.Gen.Hchi` and
`DBN.Gen.parityK`". New:
> The first half uses 43 constants, the whole conjunction 59. Every one comes from Mathlib or Lean's core library except
> `DBN.Gen.Hchi` (both halves) and `DBN.Gen.parityK` (second half).

**R5 (l. 101–102; the same error as paper C4).** "This is the only place primitivity is used." → "Primitivity is used here
(the functional equation), in the theta functional equation, and in Gauss's theorem."

**R6 (l. 125–126; a self-contradiction, the same point as paper C12).** "The port diff against the audited sources is empty,
apart from two one-line proof repairs in the island". New:
> All 27 chain files are byte-identical to the versions audited at Lean v4.35.0-rc3; the island files differ from the island's
> release afd94c7 by two one-line proof repairs (`lean/patches/`).

**R7 (l. 166–167; meaning).** "The second half of the theorem is what lets a reader check that `Hchi` means what this README
says." New:
> The second half, with Fourier uniqueness, is what lets a reader check that `Hchi` means what this README says: the reader
> need only check that `Hchi χ t z = ∫₀^∞ e^{tu²} F(u) cos(zu) du` for one function F independent of t and z.

**R8 (optional; l. 185).** Add the FGMPS facts, matching the paper:
> For conductors up to 400, FGMPS's unconditional bounds already beat 9/32 for 136 of the 242 characters (χ₋₄ ≤ 0.26).
> Granting OpenAI's half-plane, their own D = 3/4 search improves on 9/32 for 149.

**R9 (minor; l. 148 and l. 306).** "independent audit" and "independent session (bb)" → "separate". This matches the paper's
F1 correction.

**R10 (optional; l. 159–161).** After "no patch can add an axiom unseen", add:
> and the statement uses no constant from a patched package: only Mathlib, Lean's core library and the two definitions above.

## 3. Metadata: fixes

- **.zenodo.json `description`** and **CITATION.cff `abstract`:**
  - "five independent checkers" → "five checkers from three implementation lineages";
  - in .zenodo.json, "those replays were local and unsandboxed, and a sandboxed Comparator run is pending" → "those replays
    were local and unsandboxed; a sandboxed Comparator run against a separately written challenge also accepted it".
- **Both:** no tokens; title, creators and license are fine.

## 4. logs/comparator_sandboxed/ (PLACEHOLDER): recommendation

The run is done. Archive here:
- bb's REVIEW_COMPARATOR_LAMBDA_CHI.md (603fa0db);
- the relayed md5 list.

**Better:** archive the contrarian's actual logs: main.out fc80db0a, tamperA 78a706f6, tamperB d1f16445, paranoid fb164675,
post.out 27620fb9, fresh_check.out b2cb533c. They are small (main.out is 2,620 lines). bb has asked the contrarian to send them
inline. With them, bb can verify their md5s and read them, which upgrades the record from RELAYED to INSPECTED. Then update the
placeholder README.

## 5. Not checked

- The scripts' and the workflow's behaviour. bb read check_manifest.sh in full earlier, but has not run any script and has
  not reviewed materialize.sh or verify.yml line by line. The README itself says the Lake route has not been run.
