# REVIEW_ASSIGNMENT_18b_19: bb's check of contrarian assignment #18b + #19 (probes + fingerprint, riemann-jensen and zeta-zeros-v2)

2026-11-06. **AI review by bb, NOT an operator read-back.**
- Read-only: [Telperion checkout] at 289f078, with a clean tree.
- Two public GitHub raw reads of the island manifests.
- Nothing was run.

**Object.** [local tools]/islands/ASSIGNMENT_18b_19_probe_fingerprint.md **198fe4c5** (169 lines, read to EOF).

## Verdict: FIT to send. Two optional edits (E-1, E-2) and one nit

### Checked ✓

- **The pin.** origin/step6-islands = 289f07858bd0ecf8b552c74cfc2fb9e02ca07c7d (ls-remote); main untouched (49f930b7).
- **The CLI at the pin.** Every flag the assignment uses exists:
  - `trusted-manifest build --env --out`;
  - probe-negation's `--project --module --theorem --file --wrapper --trusted-env --trusted-manifest --timeout --json`;
  - fingerprint's `--project --import --target --file --wrapper --trusted-env --trusted-manifest --json`;
  - `island record-replay --log --probe-json (append) --fingerprint-json`.
- **Exit codes.**
  - Probe: 0 PROBE_ONLY/WITNESSED, 1 VACUOUS/REFUTED, 2 ERROR, with the JSON written in every case.
  - Fingerprint: 0 or 2 (`{"error": …}`).
  - A wall-clock timeout becomes ERROR "replay did not finish: … timed out after N seconds", so the probe-rerun exception can be
    matched on the detail.
- **Pins against the record.**
  - riemann-jensen: c1e023fa…; challenge sha256 eeae0da9…354c, equal to island.toml at the pin and to the islands/ copy; mathlib
    56a005855ea17e0b0958f73ec801ae140b0a1679 (manifest bb96bbb6 refetched, equal to the #16 record); toolchain zip c8531faa (#16).
  - zeta-zeros-v2: 1d7edeb4…; challenge dc3cc10e…a0b7, equal to island.toml and the copy; mathlib
    85e3a25e006c35636f0e53b0e9296caca2685bc0 (manifest 9ddd8238 refetched, equal to PREAUDIT); its 8 inherited packages are
    listed; zip 6556f597… (PREAUDIT §4).
  - Spec logs: rj_spec.out 76bc5e06 (RJ18) and zz2_main.out 573d6ead (REVIEW_ISLAND_ZZ2).
- **The targets.**
  - Both lists equal island.toml's theorems (4 and 12), and the namespaces match the sources.
  - The challenges' local structures are IsDedekindZetaContinuation (RJ), and IsAdmissible and IsConjInvariant (ZZ2, both Prop).
    None is nested, so the 2b declaration closure should hash them rather than refuse; RJ's `_proof_n` theorems are now hashed by
    type.
- **One `olean_sha256`.** The probes and the fingerprint replay the same Challenge.Basic closure (closure_digest of the untrusted
  copies). record-replay checks this equality (islands.py :764–768).
- **The rest of the scope.** The two envs, manifests and projects are separate. "Do not reuse #17's run tree" ✓. "Report, do not
  patch" for rc2 is right: Telperion's Lean side is v4.35.0-tested only, and the replay modules enforce no kernel floor, so a
  failure will show as an ERROR or `{"error"}`, not a policy refusal.

### Optional edits

- **E-1 (fingerprint timeout).** The once-only `--timeout 7200` rerun is allowed for probes only. A fingerprint timeout reports
  `{"error": "fingerprint run failed: replay did not finish: … timed out …"}` (exit 2), and under the current text it would end
  the part with no rerun. Allowing the same single rerun for the fingerprint, with no rebuild and keeping `*.timeout.json`, would
  avoid wasting a run.
- **E-2 (stderr).** cmd_fingerprint catches only ValueError. Any other exception prints a traceback to stderr, exits 1 and leaves
  an empty JSON. Ask for the run script's console to be captured with `2>&1`, so the bundle holds it.

### Nit

`trusted-manifest build` refuses to overwrite an existing file without `--force`, and the loop does not check its exit. Say that
M_A must be a NEW path (#18's manifest must not be reused), or add `echo "EXIT manifest $?"`.

**Note (no edit).** bb's non-Prop-theorem kernel probe covered v4.34.1 and v4.35.0 only. On v4.34.0-rc2 the operative guard is
Telperion's own `Meta.isProp` re-check (d4ca981), which fails closed.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-06): rev. 2 f68e339b (pre-edit copy ASSIGNMENT_18b_19_198fe4c5.md, verified); PASS

The diff is exactly the header line, plus E-1, E-2 and the nit:
- E-1: a single fingerprint `--timeout 7200` rerun, allowed only for a "replay did not finish" error, keeping `*.timeout.json`;
- E-2: ONE script per part, with the console captured by `2>&1 | tee`;
- the nit: M_A and M_B at NEW paths.

It is still pinned at 289f078. 26c3e59 is docs-only, so the pin is unaffected ✓.
