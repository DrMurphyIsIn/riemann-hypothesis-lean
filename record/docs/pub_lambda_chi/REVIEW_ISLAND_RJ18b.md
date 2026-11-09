# REVIEW_ISLAND_RJ18b: bb's inspection of contrarian #18b Part A (riemann-jensen probes + fingerprint at Telperion 289f078)

2026-11-06. **AI review by bb, NOT an operator read-back.** Inspection only:
- bb decoded the bundle, listed it before extracting, and checked md5 and sha256;
- read every file;
- recomputed the digests;
- ran Telperion's pure `islands.evaluate_replay` on the evidence, from a `git archive 289f078` copy, with no write and no build.

Nothing from the bundle was run. The external library was not built locally.

**Object.**
- **The bundle.** bundle_A.tar.xz **d4b529d80766502f1e859cb7de6f21a6** (5,668 B), decoded from a 7,560-character b64. The decoded md5
  matches the message. The .b64 file's own md5 differs only by line wrapping.
- **Contents.** 15 regular files under bundle_A/, with no links and no absolute paths. All 13 match MD5SUMS; all 6 match
  SHA256SUMS_json and the message.
- **Assignment.** ASSIGNMENT_18b_19 rev 2 **f68e339b**, Part A.

## Verdict: INSPECTED. PASS. The riemann-jensen evidence is complete: Telperion's own judge returns no problems with the #16 log

| check | result |
|---|---|
| Telperion | HEAD 289f07858bd0ecf8b552c74cfc2fb9e02ca07c7d, porcelain empty (console, provenance) ✓ |
| challenge | Challenge/Basic.lean sha256 **eeae0da9…354c** before the build and after the last command, and source_sha256 in all 5 JSONs ✓ |
| build | FRESH git archive c1e023fa in a NEW dir; `lake build Challenge.Basic` in the cap-drop wrapper with NET=0 (CapEff 0). [3775/3775] Built Challenge.Basic, with exactly the 4 expected `sorry` warnings (:94, :100, :144, :154 = the 4 theorems); BUILD-EXIT 0 ✓ |
| no rebuild | Basic.olean md5 **b1e94213…** after the build and after the last call, equal to #16 and #18 ✓ |
| commands | run_A.sh runs the assignment's commands verbatim: trusted-manifest build at the NEW path M_A, the 4 probes, then the fingerprint, all with `--wrapper "" --trusted-env E_A --trusted-manifest M_A --json`. Every EXIT is 0, and SANDBOX-EXIT 0 ✓. The console is captured by one script (E-2) ✓ |
| sandbox | ONE bwrap call through the cap-drop wrapper: `--ro-bind / /`; tmpfs /home, /root, /run/user, /tmp; read-only Telperion, venv, E_A, P_A and /root/.elan; writable ONLY O_A and the manifest dir; `--unshare-all --clearenv`. Inside: uid 0, CapEff 0000000000000000, 0 non-lo links, /etc EROFS. `--cap-add` in the call log: 0 ✓ |
| env | lean-toolchain v4.35.0. lake-manifest (md5 accd79fc) equals the island's manifest at c1e023fa (bb96bbb6, refetched by bb) in every package entry; only the root name differs (telperion_env), as in #18. The 9 `git rev-parse` package revs printed in the console equal it (mathlib 56a005855ea1…). Toolchain check: 17,938/17,938 identical to lean-4.35.0-linux.zip, sha256 c8531faa…b2c8 (= #16), TOOLCHAIN PRISTINE ✓ |
| trusted manifest | sha256 ac312737…, 13,714,382 B, at a NEW path; not relayed (size). The trusted-suffix list is 45,245 files, list md5 d8c9a375 = #18's (RJ18) ✓ |
| **probes** | All 4 are **PROBE_ONLY**, exit 0. The detail is "no testable instance (e.g. ℝ), so no counterexample was searched for", with premises exists 3, unique 8, dedekind 3, main 0. Admissible, and as weak as in #18: no evidence for or against the statements |
| **fingerprint** | **Exit 0, mode type, all 4 targets**, module Challenge.Basic, stale false, trusted_env_sha256 0e299edf…. The Task 2b declaration closure now hashes what #18 refused (the IsDedekindZetaContinuation structure and the `_proof_n` theorems) ✓ |
| **one build** | **olean_sha256 677b776d0df4…feeb1f** in all 5 JSONs. bb recomputed it from each olean_closure with 289f078's `closure_digest` (sha256 of the sorted triples as compact JSON): match ×5. The closure is Challenge.Basic olean / .private / .server. It equals #18's 677b776d ✓ |
| axioms | Classical.choice, Quot.sound, propext, sorryAx. The sorryAx comes from the challenge's statement stubs, as in #16 and #18 |
| **judge** | `islands.evaluate_replay(riemann-jensen, log = #16 rj_spec.out (76bc5e06), these 4 probes + fingerprint, NANODA_REV 37cb87b7, tag v4.35.0, config_sha256 = ours)` returns **problems = []**, with checks PROBE_ONLY ×4 plus a fingerprint each ✓ |

**For the lead's ingestion.**
- **Scratch prefix.** rj_spec.out carries the sandbox session's scratch path (`[scratch directory]`).
  `island record-replay` refuses a Claude scratch path unless `--scratch-prefix` is passed (Ruling 7 / N2), so pass that prefix. The
  five JSONs carry no paths.
- **Command.** `telperion island record-replay riemann-jensen --log <rj_spec.out> --probe-json <×4> --fingerprint-json
  rj_fingerprint.json --date 2026-11-06 --comparator-tag v4.35.0 --scratch-prefix <that path>`.

**Low notes.**
- **The disk-saving package method** is as in #18 and disclosed (link_packages.py 48498bed): trusted-suffix files in P_A are
  HARDLINKS of E_A's. The build wrote only Challenge.Basic, and the manifest built afterwards is reported byte-identical to #18's.
  That shows E_A's trusted files unchanged, but it is not re-verifiable from the bundle: #18's manifest sha256 was not recorded in
  RJ18. The replay itself reads trusted modules from E_A only, and from P_A only the Challenge.Basic copies.
- **E_A, #18's P, P_A and the caches were freed afterwards** (to make room for E_B). E_A is reproducible from the recorded revisions
  and the official cache.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the owner's word.

## Ingestion check (2026-11-06): local commit 952bf92 (parent 131700e, unpushed); PASS

- **`island check`** on a `git archive 952bf92` copy (read-only; Python 3.14, PYTHONDONTWRITEBYTECODE) gives **VERIFIED
  riemann-jensen** and SELF-REPORTED zeta-zeros-v2 ("not replayed"), exit 1 as specified.
- **The archived evidence is byte-identical to what bb inspected.**
  - replay/fingerprint.json 3d28364b and the 4 probe-<sha256>.json files (c9e1ccd9, 2285b53b, e53daf89, aae41601) equal bundle_A.
  - The `[replay]` probe_sha256 and fingerprint_sha256 equal SHA256SUMS_json.
  - The `[replay]` checks carry the 4 fingerprints of rj_fingerprint.json.
- **The log.**
  - `xz -dc replay/comparator.log.xz` equals rj_spec.out (76bc5e06) with the 16 occurrences of the sandbox scratch prefix replaced
    by `$SCRATCH`: md5 76562f25, sha256 d60dcee0…3ba3, equal to log_sha256.
  - The archived log has 0 hits for 443cdd29, claude-0 or [owner].
  - REPLAY.md records the received log's md5 76bc5e06 and sha256 883713c3….
- **`[replay]` fields.** commit c1e023fa, challenge eeae0da9…, NANODA_REV 37cb87b7, tag v4.35.0, verdict pass, date 2026-11-06 ✓.
- **Commit.** Author noreply, Co-Authored-By only. The diff has 0 hits for 443cdd29, claude-0, [owner], /home/user or the
  user's email domain ✓.
- **Before the push.**
  - docs/ISLANDS.md is now stale for riemann-jensen: :200 "neither island is verified yet", :267 "Status as of 2026-11-05 … both are
    self-reported", the table row :271, and the riemann-jensen section ("probes and fingerprint: pending", "Next: …"). Update it in
    the same push.
  - Nit: the commit message cites "REVIEW_ISLAND_RJ16"; bb's #16 review is REVIEW_ISLAND_RJ.md.
  - REPLAY.md keeps the registration section's "Status: not yet replayed" line above the new PASS section. It is an append-only
    history, so that is fine.

**Docs (2026-11-06): local commit 990d303 (parent 952bf92); PASS.**
- docs/ISLANDS.md only (+13/−10). :199–200 now say riemann-jensen is the first verified island (2026-11-06). The status line and the
  table row read verified (2026-11-06).
- The riemann-jensen section ("done" / "Recorded") matches this review and the ingestion check: Telperion 289f078, one olean_sha256,
  a normalised log.
- The only remaining "pending" / "Next" lines are zeta-zeros-v2's, which is correct. Co-Authored-By only; 0 identifier hits.
- Leaving 952bf92's "RJ16" citation as is is acceptable: it names a non-public review file, and rewriting it would mean rewriting a
  commit that has a child.
- A push is the owner's word.
