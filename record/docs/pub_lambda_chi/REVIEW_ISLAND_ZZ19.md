# REVIEW_ISLAND_ZZ19: bb's inspection of contrarian #19 Part B (zeta-zeros-v2 probes + fingerprint at Telperion 289f078, v4.34.0-rc2)

2026-11-06. **AI review by bb, NOT an operator read-back.** Inspection only:
- bb decoded the bundle, listed it before extracting, checked md5 and sha256, and read every file.
- Further checks: GitHub reads of lean4's Declaration.lean at both tags and of mathlib's manifest at 85e3a25e; a render of Telperion's
  replay template from a `git archive 289f078` copy (a pure function: no Lean, no build).

Nothing from the bundle was run, and the library was not built locally.

**Object.**
- **The bundle.** bundle_B.tar.xz **8b387c0eabb5da40ea9b85d82b11660a** (7,468 B), decoded from a 9,960-character b64. The decoded md5
  matches the message.
- **Contents.** 26 regular files under bundle_B/, with no links. All 24 match MD5SUMS, and all 15 sha256s match SHA256SUMS_json.
- **Assignment.** ASSIGNMENT_18b_19 rev 2 **f68e339b**, Part B.

## Verdict: INSPECTED. The run CONFORMS to the assignment, and its outcome is the anticipated failure

- All 12 probes and the fingerprint end in ERROR (exit 2), from ONE Telperion-side incompatibility with v4.34.0-rc2. bb CONFIRMED the
  cause independently, as stated below.
- Nothing about the library is decided. zeta-zeros-v2 stays **self-reported**.
- Per the assignment ("report it, do not patch it"), the route is now the lead's decision.

### The run ✓

| check | result |
|---|---|
| Telperion | HEAD 289f07858bd0…, porcelain empty ✓ |
| challenge | sha256 **dc3cc10e…a0b7** before the build and after the last command; source_sha256 in all 12 probe JSONs ✓ |
| project | P_B is a FRESH `git archive 1d7edeb4` in a new dir (not #17's tree). lakefile 241b8c8a, manifest 9ddd8238, Basic.lean md5 fe4fcd4c (= PREAUDIT) |
| deps | Island-only deps (PNT+ c19697c7, checkdecls 3d425859, LeanArchitect d9013cc0) fetched by a sandboxed `lake env true` with network: the fetch step only. The other packages come from E_B (trusted-suffix files HARDLINKED, others copied; link_packages.py 48498bed, as in Part A). **All 12 package revs equal the island manifest** (manifest-check OK ×12) ✓ |
| build | `lake build Challenge.Basic`, cap-drop, NET=0: [3158/3158], BUILD-EXIT 0. Exactly 12 `sorry` warnings, at :146 … :276 = the 12 theorem lines ✓ |
| no rebuild | Basic.olean md5 145be9c8… before the first and after the last Telperion call ✓ |
| commands | run_B.sh = the assignment's commands (NEW path M_B, the 12 probes, then the fingerprint, with `--wrapper "" --trusted-env E_B --trusted-manifest M_B --json`), in one script with its console captured ✓. No retry, flag change, patch or substitute env; no timeout was involved ✓ |
| sandbox | The same shape as Part A: ONE bwrap call; `--ro-bind / /`; tmpfs homes and /tmp; read-only Telperion, venv, E_B, P_B and elan; writable only O_B and the manifest dir; `--unshare-all --clearenv`. Inside: uid 0, CapEff 0, 0 non-lo links, /etc EROFS. `--cap-add` 0 ✓ |
| env E_B | Separate from E_A. lean-toolchain v4.34.0-rc2; lakefile `mathlib rev = "v4.34.0-rc2"`; lake-manifest 93e401da = mathlib 85e3a25e + exactly mathlib's own manifest at 85e3a25e. The bundled copy (dfc3d5a8) is **byte-identical to bb's GitHub raw fetch**, and its revs equal the island's. The official cache was fetched into an EMPTY dir (8,747 files). Mathlib oleans 8,381, list aa2d1f04 = #17's ✓ |
| toolchain | v4.34.0-rc2: 17,750/17,750 identical to the release zip, sha256 6556f597… (= PREAUDIT §4), PRISTINE ✓ |
| trusted manifest | Built (EXIT 0) at a NEW path, not M_A: sha256 673c4073…, 13,366,736 B. Trusted-suffix list 43,746 files, md5 60ea5797 |

### The outcome, and its cause (bb CONFIRMED)

- **What the JSONs show.**
  - All 12 probe JSONs: verdict ERROR, no olean_sha256, one detail (modulo the temp dir): `list run: lean exited 1:
    Replay.lean:268:2: failed to synthesize instance of type class BEq ConstantInfo`, then `Replay.lean:293:0: Aborting evaluation since
    the expression depends on the 'sorry' axiom`.
  - The fingerprint JSON is `{"error": "fingerprint run failed: list run: …"}`, with the same two errors.
- **Telperion side.** bb rendered the LIST-run script at 289f078 (`render_replay_script(["Lean"], …, list_only=True)`). Line 268 is the
  first conjunct of `sameConst`:
  ```
  267 def sameConst (a b : ConstantInfo) : Bool :=
  268   a == b && a.type.equal b.type &&
  ```
  Line 293 is the `#eval` that depends on it, so it aborts because the failed definition elaborated to `sorry`.
- **Lean side** (GitHub, src/Lean/Declaration.lean). `inductive ConstantInfo` ends at :439 with `deriving Inhabited` at
  **v4.34.0-rc2**, and with `deriving Inhabited, BEq` at **v4.35.0**. v4.35.0 also adds `BEq` to the value structures (:302, :416,
  :420). So the replay template cannot compile on rc2. That holds for any island.
- **Scope of what is known.** Lean reports every elaboration error in a file, and only :268 (plus its cascade) appeared, so this is the
  template's ONLY compile error on rc2. But the list run compiles the template with `_NO_CALLBACK`. The probe and fingerprint
  CALLBACKS, which hold most of Telperion's Lean code (the serializer, the declaration closure, the `Meta.isProp` re-check), **have
  still never been compiled on rc2**. Fixing :268 may expose further gaps.

### For the lead (the route is yours; any Telperion change is the owner's)

- **`sameConst` is soundness-relevant.** It decides whether a re-added constant equals the expected one. A portable replacement must be
  **at least as strict** as v4.35.0's derived `BEq ConstantInfo`: every field of every constructor, compared structurally. Comparing
  only name and kind would be a soundness hole.
- **Recommended fix.** A hand-written `ciSame` mirroring the derived instance field by field, with `Expr.equal` (stricter than `==`,
  which ignores binder annotations). Version-gate nothing.
- **Show it changes nothing on v4.35.0.** All existing pins (the fingerprint pins and the test suite) must stay byte-identical.
- **Then a new Telperion pin and a re-run of Part B.** That needs a fresh assignment, a bb pre-check of the diff, and the user's word.
- **Alternative routes.**
  - Leave zeta-zeros-v2 self-reported. The island is pinned below the floor anyway, by exception.
  - Port the island to v4.35.0. That means a new commit and is not the authors' pin, so it is not recommended.
- **Rule for rc2 work.** Until the callbacks compile on rc2, no rc2 probe or fingerprint evidence exists. ISLANDS.md's "whether they run
  on rc2 is still an open question" is now answered **no, at 289f078**. Update it whenever the route is decided.

**Low notes.**
- **Hardlinking and the manifest order.** E_B's trusted-suffix files were hardlinked into P_B, as in Part A. The build wrote only
  Challenge.Basic. M_B was built AFTER the build, so it cannot by itself show that E_B was untouched. Here this is moot, because no
  replay ran.
- **Disk.** E_B and P_B were kept or freed per the contrarian's own record; that is not inspected here.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the owner's word.
