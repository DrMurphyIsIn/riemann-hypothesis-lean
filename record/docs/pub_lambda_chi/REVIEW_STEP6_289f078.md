# REVIEW_STEP6_289f078: bb's review of Telperion step 6 islands commits bf161a3, f823ec5 and 289f078

2026-11-06. **AI review by bb, NOT an operator read-back.**

How the review was done:
- Read-only: [Telperion checkout] at 289f078, with a clean tree.
- GitHub API reads (lean4 compares, comparator tags) and two raw manifest reads.
- One `pytest --collect-only` on a `git archive 289f078` copy in bb's scratch directory. Nothing was executed beyond collection.

**Object.**
- Branch step6-islands, origin = 289f07858bd0ecf8b552c74cfc2fb9e02ca07c7d (ls-remote), parent d4ca981; main untouched.
- Diff [local path] **513651f3**, which equals `git diff d4ca981 289f078` byte for
  byte (12 files, +891).
- docs/ISLANDS.md at the pin, e30c176d (309 lines), read to EOF.

## Verdict: PASS. No code change is required. Two doc nits and one pre-existing COMPARATOR.md error (for the user). The test-count change is explained and benign

### (1) The kernel-policy exception reason ✓ (the agent's correction is right)

Checked through the GitHub API (compare):
- **v4.34.0-rc1...v4.34.0-rc2** (15 commits) contains:
  - #14582 a068033d3 (uniform datatype occurrences);
  - #14806 a221d8246 (order-independent is_def_eq cache);
  - #14807 4576c1cf6 (is_prop requires a sort);
  - #14808 408d2ade2 (type-check generated recursors);
  - #14843 c740e4df1 (#14807 applied to inductive.h);
  - #14849 bf8db3df0 (Nat numeral size bound).
  So rc2 has all five v4.33.1 kernel fixes, and the plan's draft "pinned before the v4.33.1 kernel fixes" is false.
- **v4.34.0-rc2...v4.34.0** is 3 non-kernel backports (#15104, #15106, mimalloc #14938).
- **v4.34.0...v4.34.1** adds:
  - #15241 27e473f28 (sticky counts in deletion cascades);
  - #15288 e71b3cccb (children of objects whose single-threaded count overflowed);
  - #15307 846ad6cd6 (panic instead of wrapping counts in sharecommon_quick_fn).

  These are the runtime reference-count fixes that rc2 lacks. The reason text is accurate.
- **Exceptions:** 22 → 23 entries ✓.
- **Nit (wording).**
  - The reason and ISLANDS.md :220–221 say the island "is verified only from a recorded sandbox replay with nanoda". It is not yet
    verified (self-reported); write "can be verified only from …".
  - f823ec5's message "no nanoda replay is recorded yet" means "not yet ingested". #17 did run nanoda (REVIEW_ISLAND_ZZ2).
- **COMPARATOR.md :89–91 (pre-existing, a8a8ba1; for the user).** "v4.34.1 is the first tagged release that carries the complete set"
  is **false**.
  - The same paragraph says v4.33.1 landed all five fixes, and v4.34.0-rc2 and v4.34.0 carry them as backports.
  - If v4.34.1 stays the floor, the honest reason is that it is the first v4.34 release that also has #15241, #15288 and #15307,
    which is the owner's choice.

### (2) ISLANDS.md accuracy ✓ (checked against islands.py, cli.py, kernel_policy.py at the pin, and the plan's owner decisions)

- **Sandbox rule.** Matches the plan's "Amendment, 2026-10-31: owner decisions" (items 1 and 2): replays run only in the
  contrarian's cap-drop sandbox, add and ingest run locally, and new projects default to v4.35.0.
- **Commands and behaviour.**
  - `add`: clones into [local tools]/islands/<name>/src, reads lean-toolchain, Comparator/comparator.json and the licence, and
    refuses an unknown tag via `_known_tag(…, "register")`.
  - `record-replay`: on FAIL it writes only a REPLAY.md section and drops `[replay]`.
  - `island check`: exits 1 unless every island checked is verified.
  - `require_verified` raises IslandError, unknown names included.
- **The `verified` bullet list** equals `evaluate_replay` plus `_common_json_problems`:
  - the header, the three accept lines, NANODA_REV and the export set per tag, with `COMPARATOR_EXPORTS` = {v4.35.0, v4.34.0-rc2};
  - the tag equals the toolchain;
  - one probe per theorem, PROBE_ONLY or WITNESSED;
  - a type-mode fingerprint covering exactly the theorems;
  - module, source_sha256, not stale, one olean_sha256.

  The residual-bindings paragraph is honest: no commit, toolchain or env digest is bound, and comparator_tag is not parsed from the
  log.
- **Kernel policy.** Islands are projects whose toolchain comes from island.toml, and a lean-toolchain inside islands/<name> is an
  error (kernel_policy.py :45–90). The shrink-only check reports "exception added" (:129–138).
- **Fingerprint section.** It matches bb's d4ca981 review, including the nested-inductive refusal (`No such recursor Rose.rec_1`).
  Neither challenge declares one: RJ has IsDedekindZetaContinuation; ZZ2 has IsAdmissible and IsConjInvariant, both Prop.
- **Current islands.**
  - Registered 2026-11-05 (commit dates).
  - #16 and #17 were run on 2026-10-31 (REVIEW_ISLAND_RJ, REVIEW_ISLAND_ZZ2), and #18 is dated 2026-11-01 (RJ18).
  - The descriptions match those reviews.
- **The open item ✓.** Comparator's tags are v4.34.0, v4.34.0-rc1/rc2, v4.35.0-rc1 to rc4 and v4.35.0 (GitHub API). There is no
  v4.34.1.
- **Doc nit.** ":250–251 The kernel enforces that premise". bb's probe established this for v4.34.1 and v4.35.0. On v4.34.0-rc2 the
  fingerprint's own `Meta.isProp` re-check is the operative guard. Add "(checked on v4.34.1 and v4.35.0)".

### Registration files ✓

- **Challenge copies** hash eeae0da9…354c and dc3cc10e…a0b7, equal to island.toml and the #16/#17 headers.
- **Theorem lists** equal the upstream Comparator configs.
- **RJ comparator.json** is byte-identical to the rj_spec run's config: md5 1c619f6c = rj_spec.out line 4.
- **ZZ2 comparator.json** (md5 7fd5e94f) is JSON-equal but not byte-equal to #17's comparator_zz2.json (4bc0dc46, list
  whitespace) and to Axiom's (6d8f8d14).
  - This is harmless. #17's log has only a `config … md5` line and no `COMPARATOR_CONFIG sha256` line, so ingestion binds the
    config through the export-list check (C1), which is content-level.
- **REPLAY.md** "matches ours" ✓. The README paragraph ✓.
- **fingerprint.py** gains only the docstring line for the nested-inductive refusal (bb's d4ca981 nit) ✓.
- **Commits.**
  - The author is the noreply identity; the only trailer is Co-Authored-By; there are 0 Claude-Session lines.
  - A diff scan for claude-0, scratch directory, /Users/, /home/user, the user's email domain, token and password finds nothing ✓.

### (4) The non-Lean count, 4591/304 → 4590/308 ✓ (explained; benign)

- **The "304" was a typo in the 2b REPORT.md (:20).** Its own log, scratch_task2b/nonlean_full.log (11-05 19:39), says **4591 passed,
  307 skipped** (4898 tests).
- **The 289f078 run** (the lead's pytest.out) says 4590 passed, 308 skipped (4898).
  - The two pytest progress-dot streams differ at exactly ONE position (0-based 3797, `.` → `s`).
  - Collecting at the pin (an archive copy, `--collect-only`, 4898 IDs) puts
    `tests/test_missions_schema.py::test_atomic_write_text_preserves_owner_as_root` there. It is marked
    `skipif(os.geteuid() != 0, reason="chown to another owner needs root")`.
  - So the 289f078 run was not as root, and nothing regressed. The diff touches no test file.

### For the user (no action by the lead)

- **CI.** `kernel-policy check --base origin/main` reports "exception added" for islands/zeta-zeros-v2 until the owner accepts the
  exception. This is by design (ISLANDS.md :223–225).
- **The COMPARATOR.md floor sentence**, as above.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the owner's word.

## Delta (2026-11-06): local commit 26c3e59 (parent 289f078, unpushed); PASS

- **Commit hygiene ✓.** 3 files (+8/−6), docs and the reason string only, no code. Author noreply; Co-Authored-By only.
- **Wording.** "can be verified only from" is applied in both the exception reason and ISLANDS.md ✓. The Prop premise is scoped to
  v4.34.1 and v4.35.0, with the `Meta.isProp` re-check carrying it on rc2 ✓.
- **COMPARATOR.md ✓.** "All five are already in v4.33.1 (and backported to v4.34.0-rc2); the floor … also carries … #15241, #15288,
  #15307". bb re-checked v4.33.0...v4.33.1 (GitHub compare): #14582, #14806, #14807, #14808, #14849 and #14843 are present. The doc
  does not claim the refcount fixes were the floor's reason ✓.
- **The TOML** parses (Python 3.14 tomllib): 23 exceptions ✓.
- **Nit (commit message only, unpushed).** It says "The floor is v4.34.1 for the later runtime reference-count fixes". That asserts
  the very rationale the doc deliberately avoids. If the commit is amended, write "the floor also carries …".
- **Optional.** docs/superpowers/plans/2026-10-27-step3-kernel-policy.md :27 still says "the first release line carrying the v4.33.1
  kernel soundness fixes". It is a dated plan record, so leave it, or add a one-line dated note pointing to COMPARATOR.md.
- **Final.** 289f078 + 26c3e59 are FIT. A push is the owner's word.

**Amend (2026-11-06): 131700e replaces 26c3e59; PASS.**
- Its parent is 289f078, and `git diff 26c3e59 131700e` is empty, so the tree is identical.
- The message now says "The floor, v4.34.1, also carries the later runtime reference-count fixes".
- Co-Authored-By only. Unpushed; a push is the owner's word.
