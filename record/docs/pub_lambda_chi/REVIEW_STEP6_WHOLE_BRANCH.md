# REVIEW_STEP6_WHOLE_BRANCH: bb's final whole-branch review of Telperion step6-islands (main 49f930b..43e7b58) before the merge to main

2026-11-08. **AI review by bb, NOT an operator read-back.** It covers a local branch. Pushing and merging to main are the owner's
word; the lead relays the user's approval subject to this review.

**Method.**
- bb's workflow [workflow run] ran 3 lenses: delta and merge, test evidence, public hygiene.
- **Its adversarial verifiers did not run**: the Fable subagents hit the weekly usage limit.
- **bb verified every load-bearing finding below itself, at source** (marked ✓bb). The remaining "ok" items are single-agent reads,
  consistent with the lead's figures.
- Git was read-only, with --no-optional-locks.

## Verdict: NOT YET PASS for main. PASS after S-1 to S-4, which are docs, licence notices and evidence only; no engine change. Nits can follow

### Checked ✓
- **The reviewed commits are on the branch as reviewed.** 4a82d3f (bb 591ba80c), 15acfdd and 236dea6 (bb 6b6eeb4b), 4d6d7bc and
  7f7d3bd (bb ea125570), and c6f1e09 (= origin; REVIEW_RC2 cb037705).
- **ae05dd1** implements bb's N-1 to N-3 and nothing else.
- **The merge 498dad9.** Outside docs/ISLANDS.md, it is the union of both sides, with nothing lost.
- **The ISLANDS.md conflict resolution** (zz2 verified, weil self-reported with its replay deferred) agrees with the registry: weil
  has no [replay].
- **43e7b58** (✓bb) fixes the one semantic merge conflict git did not report. The overlay-side test still asserted that zz2 was "not
  replayed"; it now asserts island_problems == [] for both upstream islands. That is stricter, and the byte-for-byte round-trip is
  kept. The author is the noreply identity, with a Co-Authored-By trailer only.
- **Collect-only counts** (archive copies, TELPERION_LEAN_ENV set).
  - The six Lean files give 652 at ae05dd1 and at 498dad9, which equals the lead's 650 passed + 2 failed. The one new test is
    ae05dd1's tmpfs warning.
  - The full suite is 4966 at ae05dd1 and at 43e7b58, which equals 4650 + 316.
  - E-1's earlier 589 is superseded (never explained). bb's 649 / 651 reproduce.
- **No trust-boundary file changed** in c6f1e09..43e7b58 outside the bb-reviewed commits. fingerprint.py and its tests are unchanged.

### Required before main
- **S-1 (a wrong public status line; F2 ✓bb).** docs/ISLANDS.md:482 at 43e7b58 still heads zeta-zeros-v2's history with
  "**Negation probes and fingerprint: not yet run successfully.**", a few lines above "done (rerun)" and the "verified" table row.
  Rewrite it the way riemann-jensen's bullet was rewritten ("done (second run). The first run, at `289f078`, ended in ERROR …").
- **S-2 (licence notices for third-party text; H-R1 ✓bb).** LICENSE defines the Licensed Work as everything outside examples/ and
  docs/, "(c) 2026 Peter W. Murphy", under the BSL, and LICENSING.md's third-party section covers only examples/hermitian_moment.
  But the island challenges are verbatim third-party text:
  - islands/zeta-zeros-v2/challenge.lean is a byte copy whose header reads "Copyright (c) 2026 Axiom Math … Released under Apache 2.0
    license as described in the file LICENSE". In this repo the file LICENSE is the BSL.
  - islands/riemann-jensen/challenge.lean is a byte copy of AxiomMath/RiemannJensen (upstream NOTICE: "Copyright 2026 Axiom Math").
  - islands/weil/challenge.lean copies upstream statements and docstrings verbatim.

  Fix in licence files only. Do NOT edit any challenge.lean: they are sha256-pinned, and an edit drops the island to self-reported.
  - Add islands/LICENSE as a byte copy of LICENSE-APACHE, as for hermitian_moment.
  - Add an islands/NOTICE with the Axiom Math copyright line(s).
  - Add a LICENSING.md "Third-party code" paragraph naming the three files, their upstream, licence and copyright, and why they are
    byte-identical.
  - Exclude islands/*/challenge.lean from the Licensed Work in LICENSE.
  - The owner decides the exact licence text.

  ISLANDS.md :44–45 ("an island directory never holds library source") needs the same correction.
- **S-3 (the new skip).** The non-Lean suite went from 4650/316 (ae05dd1) to 4649/317 (43e7b58). The lead is identifying the test
  that moved from pass to skip (the -rs diff). It must be named and explained, or restored, before main.
- **S-4 (final evidence at the final HEAD, with logs).**
  - Run the six Lean files and the non-Lean suite at the commit that goes to main, and keep the logs: the command, the HEAD, the
    file set, and the passed/skipped/failed line.
  - Use `env -u TELPERION_LEAN_ENV pytest -q tests` for the non-Lean run. `-m "not lean"` filters nothing, because no lean marker is
    registered (T-10).
  - For the two test_fingerprint timeouts (1800 s, lock contention), run test_fingerprint serially in-suite, or archive the solo-run
    logs (544 s) with the test ids.

### Nits (they can follow, or ride with S-1/S-2)
- **The weil section** ISLANDS.md :530–532 is stale. Say: overlay checked by the auditor (2026-11-07); replay #20 deferred by the
  owner (disk); self-reported until a replay is recorded.
- **README** :402/:408 says "two islands"; there are three (weil is an overlay island, self-reported).
- **"bb" and private REVIEW_* file names** appear in public docs and code. Define "bb, the independent auditor" once, or use "the
  auditor". This is not a hygiene breach: no personal data, paths or sessions.
- **CHANGELOG.md** has no step-6 entry.
- **refs/original/refs/heads/step6-islands** (local) holds a pre-scrub commit with a real sandbox session path. It is unreachable
  from HEAD and from origin. Never mirror-push. Dropping the ref is the owner's call.
- **Provenance.** Name where Tasks 0–2 (f70bd0a..99c2a1b, pushed earlier) were reviewed (the SDD rulings and ledger) in the step-6
  ledger.

AI review by bb, NOT an operator read-back. My PASS, when given, is technical; main is the owner's word.

## Delta (2026-11-08): 9aef4f8 on step6-islands (S-1, S-2)

- **S-1 ✓.** ISLANDS.md:482 now reads "first attempt failed (2026-11-06)".
- **S-2 ✓ (technically).**
  - islands/LICENSE is byte-identical to LICENSE-APACHE (md5 3b83ef96).
  - islands/NOTICE attributes the three challenge files to Axiom Math (Apache-2.0, upstream commits named).
  - LICENSE's Licensed Work now excludes islands/, and LICENSING.md has an Islands paragraph.
  - The hash-pinned challenge files are unedited (the diff over the three challenge paths is empty).
  - The author is the noreply identity, with a Co-Authored-By trailer only.
- **Still open from S-2:**
  - (a) ISLANDS.md:45 still says an island directory "never holds library source". Correct it, since the challenge files are
    verbatim third-party source.
  - (b) The NOTICE says weil's overlay quotes "two theorem statements". The panel found the docstrings copied verbatim too; say
    "statements and their docstrings".
  - (c) **The owner's call:** 9aef4f8 relicenses the WHOLE islands/ directory to Apache-2.0, including Telperion-authored
    registrations, replay records and REPLAY.md, not just the third-party challenge files. bb asked only for a carve-out of the
    challenge files. That licensing decision is the owner's, so confirm it with the user.
- **S-3 and S-4 are pending:** the skip diff, and the final logs at HEAD.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-08): S-2(c) and S-3
- **S-2(c).** The user chose to keep all of islands/ under Apache-2.0 (relayed by the lead), so it is settled. (a) ISLANDS.md:45 and (b) the
  NOTICE's "statements and their docstrings" are being fixed; bb will check the commit.
- **S-3: ACCEPTED as an environment difference, not a merge regression.**
  - In one environment (TELPERION_LEAN_ENV unset), ae05dd1 and 9aef4f8 both give 4649 passed / 317 skipped. Their -rs skip reasons
    and counts are identical, apart from paths.
  - The earlier 4650/316 came from the agent's own environment, so the code introduced no new skip.
  - The one single-test env gate (TELPERION_CLOSURE_AUDIT_LIVE, test_closure_audit.py:441) needs examples/closure_audit/lean built,
    in both trees alike.
  - Condition: S-4's final evidence states its environment (the env vars set or unset) and keeps the -rs output, so later runs can be
    compared like for like.

AI review by bb, NOT an operator read-back.

## Delta (2026-11-08): 00f2a1b (docs only). S-2 CLOSED
- (a) ISLANDS.md:45 now says each island holds one byte-exact challenge copy (or an overlay quoting statements verbatim) and no other
  library source, and it points to islands/NOTICE ✓.
- (b) The NOTICE says weil copies "the statements, and their docstrings" ✓.
- Only 2 files changed. The author is noreply, with a Co-Authored-By trailer only.
- **What remains: S-4 only.** That is the serial test_fingerprint log and the non-Lean run at the final HEAD, with the environment
  stated and the -rs output kept.

## Delta (2026-11-08): S-4, part 1, the non-Lean run
- final_nonlean_00f2a1b.log: the header records HEAD 00f2a1b, the time 13:07:51Z, TELPERION_LEAN_ENV unset (env -u), Python 3.14.6, the
  host and the command with -rs.
- Result: **4649 passed, 317 skipped, 0 failed**, with 202 SKIPPED reason lines kept ✓. This matches S-3's same-environment figure.
- **Remaining:** the serial test_fingerprint log (at 9aef4f8; the delta to 00f2a1b is docs only, so it applies). Then bb gives the
  final PASS for main.

AI review by bb, NOT an operator read-back.

## Final (2026-11-08): S-4 complete. **PASS for main at 00f2a1b** (technical)

- **The serial fingerprint run.** final_fingerprint_serial_9aef4f8.log gives tests/test_fingerprint.py **93 passed, 0 failed, 0
  skipped** in 2537 s. 93 equals the collect count. The header records the HEAD, the env (ARDA_LEAN_SLOTS=1, TELPERION_LEAN_ENV set)
  and the command. 9aef4f8 → 00f2a1b is docs only.
- **The evidence covers HEAD.** `git diff ae05dd1 00f2a1b -- src tests` touches only tests/test_islands.py, the 43e7b58 fix to a
  non-Lean test. The other changes are registry data and docs. So the Lean evidence at HEAD is:
  - the six-file run at ae05dd1 (650 passed; the 2 failures were the fingerprint timeouts);
  - this serial fingerprint run (93/93).

  The non-Lean evidence is 4649/317/0 at 00f2a1b, with -rs. The island check at HEAD gives RJ and ZZ2 VERIFIED, weil self-reported.
- **Public hygiene over main..00f2a1b (34 commits).** Every commit is by the noreply identity; there are 0 Claude-Session trailers,
  and the tree is clean.
- **S-1 to S-4 are all closed.** The nits that can follow: the weil "Next" bullet; README "two islands"; defining "bb"; a CHANGELOG
  step-6 entry; never mirror-push (refs/original); Tasks 0–2 provenance in the ledger.

**Verdict: PASS for the merge of step6-islands (00f2a1b) to main** (technical). Pushing and merging are the owner's word; the lead
relays the user's approval, subject to this review.

AI review by bb, NOT an operator read-back.

## Post-merge check (2026-11-08)
- **ls-remote (bb).** refs/heads/main = 6f400692, refs/heads/step6-islands = 00f2a1be ✓.
- **6f40069** is a --no-ff merge with parents 49f930b (the old main) and 00f2a1b (the reviewed tip). The author is noreply, with a
  Co-Authored-By trailer only.
- **The merged tree differs from the reviewed 00f2a1b by main's own pre-existing commit 49f930b only** (tests/test_fingerprint.py,
  +4/−2):
  - the doubling-definitions must-refuse control's timeout goes from 60 to 300 s, with a comment that the wall clock includes a 64 s
    Mathlib import on GitHub runners;
  - the control still requires the "too-large" refusal;
  - the change was on main before this review, and is the owner's.
- **The island check on merged main** gives RJ and ZZ2 VERIFIED and weil self-reported, as reported by the lead. There was no mirror
  push and no tags.

**Step 6 is on main.**

AI review by bb, NOT an operator read-back.
