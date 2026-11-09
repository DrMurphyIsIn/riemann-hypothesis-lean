# EHC-1 counted run 1: bb's KT item-6 replay (2026-10-25)

*AI review by bb, NOT an operator read-back.* bb did all of this by itself:
- it ran the replay from its own copies;
- it compared the results with the lead's counted run;
- it reran every control suite.

Every md5 below is bb's own `md5 -q`.

## Verdict: REPLAY PASS. Counted run 1 is reproduced.

- bb's replay, from bb's verified copy of the pinned harness and specs, ends with **`KT AUDIT PASS`**.
- Compared with the lead's counted1, field by field, there are **0 differences**.
- Every control suite reruns from bb's copy and passes: the gate, input verification, postcheck, stage-abort,
  Comparator and LEAN_PATH-pin controls.
- With this, KT-EHC1 v2 item 6 is satisfied for counted run 1.

What leaves the team (the public boundaries-of-class repo, any deposit, any announcement) is still the user's word.

## What was checked first

- **The lead's run.** These are as reported:
  - counted1/run_kt.log `6889a2ae7d9e8176a959e904a391dcc5`;
  - audit/COUNTED1_MD5S.txt `9f7c354f16b61151ced793a62d631ddd`;
  - COUNTED1_RESULT.md `673dce23`.

  bb rehashed all 69 files the list names, and all 69 match.
- **bb's copy** is [auditor's tree]/review_cn1/ehc1/replay_counted1/audit. It holds:
  - HARNESS_MANIFEST.json `7aeb5c3272939560aadb75bc846fb44f`, with all 17 files verified by verify_inputs at the
    start;
  - run_kt.sh `1d550c166355fad021733ddc06876494`;
  - specs_ch3, with MANIFEST `bb696ba486aedf1660286798cf519b2a` (58 files).
- **Inputs unchanged.** Challenge BoundaryV2.lean is `fc55db12…`, and its olean is `68836c0b…`, before and after.

## The replay

**The command,** run from bb's copy, exactly as pinned except for bb's output directory:

    run_kt.sh 7aeb5c3272939560aadb75bc846fb44f specs_ch3 bb696ba486aedf1660286798cf519b2a ehc1/lean
      560fbda356eba90d77d10931292ab47a [auditor's tree]/review_cn1/ehc1/replay_counted1/bb_replay1
      ehc1/lean/BoundariesOfClassChallenges/BoundaryV2.lean fc55db128ee8596029634ec52e9dea15

**The run** went from 2026-10-25 08:35:11 to 10:10:44 EDT, with 45 GB free at the start and 44 GB at the end. The
log is bb_replay1/run_kt.log `80463c0290be9536f0c7a31dacdd33da`.
- **The early stages:**
  - INPUTS VERIFIED: counted mode, 28 roots = the challenge's theorems, 76 vendored sources;
  - GATE PASS: 37 solution files and 75 vendored;
  - EXT CHECK PASS: 112 oleans;
  - G3: 112/112 byte-identical;
  - INSTANCES ok.
- **COMPARATOR PASS:**
  - C1 PASS, with the challenge olean `68836c0b` equal to a fresh compile;
  - C4 OLEANS UNCHANGED;
  - the LEAN_PATH equal to the 12-entry pin;
  - comparator-nolake `2da1112f`, lean4export `b8b81a76` and nanoda `f6268f7a`;
  - **"nanoda kernel accepts the solution", "Lean default kernel accepts the solution", "Your solution is okay!"**
- **The roots:** 28/28 `ok=True` with POSTCHECK PASS. The closure sizes run from 43,787 to 129,020, the same as
  counted1.
- **The end:** OLEANS UNCHANGED, then **KT AUDIT PASS**.

## The comparison with counted1

compare_replay.py (`5cad80bb`, in replay_counted1/) gave this output (`17ec55c6`):

- **31 JSONs field by field:** the 28 roots, INSTANCES, ext and sources. **0 differ.**
  - The only fields excluded are run-specific: nonce, raw_tail, wall times, the pycache prefix and the extraction path.
  - The rendered audit scripts are compared with the nonce normalised.
  - Every provenance md5 is compared.
- **Byte-identical:**
  - 28 post.out files;
  - g3/OLEANS.json `504463ec`;
  - comparator/config.json `5f7eeb86`;
  - c1.log `09aafe25` and c4.log `6e71e20f`.
- **Equal:**
  - sources.json `ec5a90c6`;
  - G3_RESULT.json, with timings excluded;
  - comparator.log and env.log, with timestamps excluded;
  - run_kt.log, with timestamps, walls and df excluded.
- **The comparison script was checked both ways:**
  - dry3c against counted1 gives 0 differences, which agrees with the lead's report;
  - a tampered copy of counted1, with four planted changes (closure_size, edges, a rendered script and a post.out),
    gives exactly those 4.

## The controls, rerun from bb's copy

The controls log is controls/controls.log `af5aa7b8`, written by bb's runner run_controls_bb.sh `d0eb77c0`. The
control scripts are md5-identical to the lead's:
- gate_controls `f570f189`;
- verify_controls `b82d1e6f`;
- postcheck_controls `5c040138`;
- h45_controls `0e59c3e9`.

The Comparator controls ran as cmp_controls_bb.py `9ac78c14`. It is the lead's `d10a9627` with two path lines changed,
so that it uses bb's harness copy and bb's g3 directory.

**The gate, input and postcheck controls:**
- **gate_controls:** GATE CONTROLS PASS, with the fixture verdict GATE FAIL (90).
- **verify_controls:** V1–V11 each REFUSED for its registered reason, and the real inputs VERIFIED, so VERIFY CONTROLS
  PASS.
- **postcheck_controls,** positive on bb's own 28 results: 28 of 28 pass, and N1–N13 each FAIL as required, so
  CONTROLS PASS.
- **h45_controls:**
  - H4a aborts after the gate, with nothing later run;
  - H4b passes the gate, fails the extension check, and aborts before G3 and before any audit;
  - H5: the true record is UNCHANGED and the tampered record CHANGED, over 112 oleans.

  So H4/H5 CONTROLS PASS.

**The Comparator controls** each failed as required, so CMP CONTROLS PASS:
- **(c) skipKernelTC:**
  - with nanoda on, it was rejected by nanoda and by the Lean kernel;
  - with nanoda off, it was rejected by the Lean kernel ("declaration type mismatch").
- **(f)** "Illegal axiom detected: 'sorryAx'".
- **(b)** the tampered challenge (660 → 661): "statement do not match".
- **(d)** "REFUSED (lake-free patch)".
- **(e)** a stale challenge olean: REFUSED (C1).
- **(g)** an inherited LEAN_PATH: REFUSED.

**The LEAN_PATH-pin control (Add.8 L-b),** in pin2.log `5ecca58d`:
- It ran on a scratch copy of the harness whose run_comparator.sh, challenge_check.py and reverify_oleans.py are
  md5-identical to the pinned ones, with one pin entry dropped (rellich-kondrachov).
- C1 and C4 ran and passed, then "COMPARATOR REFUSED: LEAN_PATH != the pinned list" (exit 2).
- Comparator never ran.

**bb's own error, disclosed.** bb's first attempt at the pin control was invalid. bb's wrapper gave `env -i` a PATH
without /sbin, so the wrapper refused at the binary md5 check ("md5: command not found") before reaching the pin
check. It looked like a pass, but for the wrong reason. bb reran the control with the harness's own PATH
(/usr/bin:/bin:/usr/sbin:/sbin), and only that rerun counts.

**After all controls,** reverify_oleans against bb's G3 record gives OLEANS UNCHANGED, over 112 oleans
(post_controls_reverify.log `6e71e20f`). The challenge olean is still `68836c0b`. Nothing in the project changed.

## What this replay does and does not add

**It adds** an independent EXECUTION, by the review session, from separately held and verified copies. That execution
included:
- both kernels (Lean's and nanoda) re-checking the whole solution against the challenge;
- every closure audit and postcheck rerun;
- every control rerun;
- a field-level agreement with the counted run.

**It does not add:**
- **Independent tooling.** bb's harness copy is byte-identical to the lead's by design (that is what pinning means).
  So a bug in the pinned harness would be shared. The defence against that is the controls above, and bb's earlier
  reviews of every harness file (REVIEW_EHC1_V2 Add.1–Add.9, REVIEW_COMPARATOR_LAKEFREE).
- **An independent machine or package tree.** Same Mac, same toolchain (v4.34.1), same shared [local path] replay tools] packages.
- **Refereeing of the mathematics.** The proofs use OpenAI's 7/8 zero-free region (openai/math, not refereed) through
  exactly one edge, at real points only. They are kernel-checked, with axioms {propext, Classical.choice,
  Quot.sound}.

An outside replay, such as a fresh machine and clone running the same pinned command, would close the first two. That
can wait until the user decides on the public repo.

## Disk and resources

- **Lean:** at most 2 processes, always through leanlock; no lake and no git.
- **Disk:** the replay output is 429 MB, in bb's own directory. 44 GB are free, above the 40 GB floor.
