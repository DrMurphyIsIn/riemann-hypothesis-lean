# REVIEW_KT77_DELTA: bb's delta check of the KT77 numbering edits (DHZ-1)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH.

Each file was diffed against its pre-edit copy, with md5 -q taken at review time.

| file | md5 | pre-edit copy (md5) | finding |
|---|---|---|---|
| dhz1/DHZ1_SCOPE.md | e8c5ca09 | DHZ1_SCOPE_pre_F2note.md (c99850b4 = the text bb reviewed) | ✓ |
| KT_INDEX.md v.13 | 126f88f4 (418 lines) | KT_INDEX_pre_v13.md (d7d74725) | ✓ |
| CORE.md v16.3 | 6a923603 | CORE_pre_v16_3.md (cb82fd2d) | **NOT DONE**: only the version line changed |
| dhz1/X4/run_controls.sh | 3a374b08 | run_controls.pre_bbF1.sh (1e9a15f5) | ✓, one nit |

**DHZ1_SCOPE.md ✓.**
- The edit is append-only: lines 933–940, with the text above unchanged.
- The note states F2 exactly: K–P is for S# (with finite order), "with finite order added" shrinks to {ζ}, and (b)'s
  conclusion is unchanged.
- It records the approval and the numbering.

**KT_INDEX.md v.13 ✓.**
- Four edits: the version line; the numbering line ("KT1–KT77 … KT77: DHZ-1, v.13"); the new KT77 row (defining text §7 + the
  dated note e8c5ca09, bb PASS d2a210a0, the user's read-back 2026-11-05); and the gaps line ("KT78 and above: none
  assigned", with three drafts named).
- The "exactly one defining text" line is now KT1–KT77.
- The KT77 row's description matches the 22 frozen statements, and DH target 2 is marked deferred.

**CORE.md v16.3: the pointer was not updated.**
- The diff is the version line (line 3) only.
- The pointer paragraph (line 80) still reads "KT_INDEX.md (version 2026-11-01.12.2, md5 d7d74725, 417 lines, KT1–KT76 …)".
  d7d74725 is now the pre-edit copy.
- The numbers list ends at "KT76 DQ-1 Y4 (KT-LF …)".
- "History of this paragraph" has no 2026-11-05.16.3 entry.
- Needed:
  - pointer → version 2026-11-05.13, md5 126f88f4, 418 lines, KT1–KT77;
  - append to the list ", KT77 DHZ-1 (kernel-checked off-line zero of the EP5 fake; barrier for the class without Euler
    product)";
  - add the history line "2026-11-05.16.3: KT index pointer at v.13 (KT77 = KT-DHZ1 v2). Core paragraph unchanged. Pre-edit
    copy CORE_pre_v16_3.md."

**run_controls.sh ✓ (F1 fixed).**
- `rc=$?` is captured immediately after each of the three subshells (build, export, nanoda), before any `$(…)`. The olean md5
  is printed. `bash -n` passes.
- **Nit:** the md5 is printed, not asserted. A failed control build leaves the copied base olean in place and still prints a
  plausible md5. Adding `[ "$new" != "$(md5 -q "$X4/proj/.lake/build/lib/lean/$M.olean")" ] || { echo "CONTROL NOT BUILT"; exit 3; }`
  would enforce what the print only shows.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Addendum (2026-11-05): fixes verified

- **CORE.md v16.3 915e4890 ✓.** Against CORE_pre_v16_3.md the edits are:
  - line 3, the version;
  - line 80, the pointer (version 2026-11-05.13, md5 126f88f4, 418 lines, KT1–KT77);
  - line 85, "KT77 DHZ-1 …" added to the list;
  - lines 92–94, the history entry.
  The pointer's md5 equals KT_INDEX.md's current md5.
- **run_controls.sh df65769d ✓.** The base olean md5 is taken before the build, and exit 3 ("CONTROL NOT BUILT") fires if it
  is unchanged; `bash -n` passes. **Nit (fail-safe):** the base comes from the control dir itself. A second run of the
  script, with the control olean already in place from the first, would trip exit 3 falsely. Comparing against the honest
  `$X4/proj/.lake/build/lib/lean/$M.olean` avoids this.
