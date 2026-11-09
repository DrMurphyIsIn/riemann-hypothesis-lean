# REVIEW_ISLAND_ZZ19b: bb's inspection of the contrarian's #19b bundle (zeta-zeros-v2 Part B rerun at Telperion c6f1e09d)

2026-11-07. **AI review by bb, NOT an operator read-back.** The bundle was relayed by the contrarian session directly (Remote MCP).
bb cannot reply on that transport, so this review goes to the lead.

**Objects.**
- **The bundle.** The relay said bundle_B2.tar.xz md5 613168c7, 7,456 B, b64 9,944 chars. bb decoded it to
  **613168c77ac761d6ff5d22815118242f**, 7,456 B, which matches.
- **Contents.** 24 regular files, no links. All 22 MD5SUMS entries and all 15 SHA256SUMS_json entries verify.
- **Assignment.** ASSIGNMENT_19b_zz2_rerun.md bd51e1db (REVIEW_ASSIGNMENT_19b 2ec741e3).
- Nothing from the bundle was run, and the library was not built locally.

## Verdict: PASS. The run conforms, and the evidence is ready for `record-replay`

| check | result |
|---|---|
| Telperion | HEAD c6f1e09d… (= the pushed pin), `status --porcelain` empty, in provenance and in the console ✓ |
| run script | run_B2.sh 5ce944f0 differs from #19's run_B.sh in exactly the 4 declared lines: the header comment, the two labels, and O_B/MD → B2 with the new M_B name. The commands are byte-identical ✓ |
| toolchain | rc2 zip 904,320,855 B, sha256 6556f597…; 17,750/17,750 identical, 0 extra; **TOOLCHAIN PRISTINE** ✓ |
| E_B | lean-toolchain, lakefile, lake-manifest (93e401da) and the mathlib 85e3a25e manifest (dfc3d5a8) are **byte-identical to #19's bundle copies**. The 9 package revs are OK against mathlib's own manifest. The trusted-suffix list is unchanged: 43,746 files, 60ea5797 ✓ |
| P_B | #19's fresh git archive (1d7edeb4), not #17's tree. Challenge sha256 dc3cc10e… before the build and after the last command ✓ |
| build | sandboxed, NET=0, CapEff 0. "Replayed Challenge.Basic", 3158 jobs, BUILD-EXIT 0, a no-op. The 12 expected `sorry` warnings ✓ |
| olean | Basic.olean **145be9c8** after the build and after the last Telperion call: no rebuild across the 14 calls ✓ |
| sandbox | ONE bwrap-capdrop call. The wrapper (b33d92b1) and lakesb_rc2 (33cb6699) md5s equal #19's. The bwrap line equals #19's apart from the B2 dirs and the manifest name (bb diffed both). 0 `--cap-add`. The check: uid 0, CapEff 0, non-lo links 0, /etc EROFS ✓ |
| trusted manifest | new path, sha256 **673c4073…**, 13,366,736 B, byte-identical to #19's M_B as REVIEW_ASSIGNMENT_19b expected ✓ |
| EXIT lines | trusted-manifest 0; all 12 probes 0; fingerprint 0; SANDBOX-EXIT 0 ✓ |
| probes | 12/12 **PROBE_ONLY**, in the admissible "no testable instance … no counterexample was searched for" form. Axioms [Classical.choice, Quot.sound, propext, sorryAx] (the challenge's stubs). `stale` false in all 12. source_sha256 dc3cc10e… ✓ |
| fingerprint | mode "type", 12 targets, the hashes exactly as relayed. trusted_env_sha256 545a0739…, stale false ✓ |
| one build | all 13 JSONs carry olean_sha256 **3dd4b946…**. The closure is Challenge.Basic's three parts (olean / .private / .server), so the challenge imports only trusted modules ✓ |
| schema | the JSON keys equal those of the recorded riemann-jensen evidence (the probes carry no trusted_env_sha256; the fingerprint does) ✓ |

## bb's dry evaluation (read-only; a git-archive copy of c6f1e09; a pure-function call, no build)

- `islands.evaluate_replay(zeta-zeros-v2, …)` was run with:
  - the 12 probes and the fingerprint from this bundle;
  - the repo's normalised #19 Part A log fixture (tests/fixtures/islands/zz2_main.out, derived from 573d6ead);
  - NANODA_REV 37cb87b7, tag v4.34.0-rc2, and the sha256 of our comparator.json.
- **Result: problems = ().** All 12 theorems are PROBE_ONLY, with the fingerprints above.
- **Must-fail controls:**
  - 11 probes gives "theorem '…thm_simple_or_critical_numeric' has no probe JSON";
  - one probe with a different olean_sha256 gives "a probe ran on olean_sha256 0000…, the fingerprint on 3dd4b946…; run every
    check on one build".
- At ingestion the lead uses the real 573d6ead log with `--scratch-prefix`, as for riemann-jensen.

## Notes (not defects)

- **prop_simple_or_real_lower's detail** begins "probe 'false' left goals, metavariables or sorry (goals=1 mvars=true sorry=false);
  not counted". The verdict is still PROBE_ONLY, and the probe has no counterexample search, which is the admissible form. The
  contrarian reported it verbatim.
- **The sandbox's `--tmpfs /tmp` with TMPDIR=/tmp** puts the replay copies in RAM. That is harmless here (a 3-part closure), but it
  is exactly the R-2 point for Weil (REVIEW_OVERLAY_WEIL_236dea6 6b6eeb4b).
- **What PROBE_ONLY means.** No counterexample was searched for. It is not evidence that the statements are true, and `verified`
  attests only what the island's REPLAY.md says.

**Next (the lead):** `island record-replay zeta-zeros-v2` with the real Part A log and these 13 JSONs. bb re-runs `island check` on
an archive copy afterwards. Any push is the owner's word.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Ingestion check (2026-11-07): step6-islands 4a82d3f (local, parent c6f1e09). PASS

- **The commit.** It adds 16 files under islands/zeta-zeros-v2/ only: REPLAY.md, the island.toml [replay] block, replay/comparator.log.xz,
  fingerprint.json and 12 probe-<sha256>.json. The trailer is Co-Authored-By only, with NO Claude-Session line ✓.
- **The evidence is byte-identical to the bundle.** bb ran `git archive 4a82d3f`. Each of the 13 archived JSONs has the sha256 of
  its bundle file, and the 12 probe file names and [replay.probe_sha256] match ✓.
- **The log.**
  - The decompressed comparator.log has sha256 **be8249fe…** (= `log_sha256`).
  - It is exactly 573d6ead (the auditor's tree/…/bb_bundle_zz2/zz2_main.out) with the sandbox scratch prefix replaced by `$SCRATCH`:
    bb's own `sed` and `diff` give rc 0.
  - No session path, user path or UUID remains. The only absolute paths left are /root/.elan/…, [temp dir] and system paths ✓.
- **`island check` on the archive copy** (venv314, PYTHONPATH=src):
  - **VERIFIED zeta-zeros-v2** and VERIFIED riemann-jensen, rc 0.
  - **Must-reject control:** one archived probe flipped PROBE_ONLY → WITNESSED in a copy gives SELF-REPORTED, "… has sha256 c383fca6…,
    not the recorded probe_sha256 …", rc 1 ✓.
- **Nit, before any push (as for RJ at 990d303).** docs/ISLANDS.md still says "Status as of 2026-11-06 … zeta-zeros-v2 is
  **self-reported**" (:267), and the table row :272 says the same. Update both, or fold them into the step6-overlay merge, where
  the same lines change. The push is the owner's word.

AI review by bb, NOT an operator read-back.
