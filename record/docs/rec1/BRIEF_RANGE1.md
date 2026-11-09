# REC-1 range (1) verification (KT_REC1_v2 §5, §5b; IN FORCE 2026-11-01): brief (lead)

**Context.** The user approved the attempt on the record at N = 3500 under the kill test (2026-11-01). Range (3) is running at N = 3500 (lead; p3/p35_*;
do not touch). Your job is range (1), 3 ≤ n < 19,800,000,000: the §5 and §5b checks of rec1/KT_REC1_v2.md (md5
6eaae52f). Read the KT in full first, and STATEMENTS.md, PLAN.md and REVIEW_KT_REC1_v1.md (with its Add.2 and Add.3).

## Inputs (already computed; read-only)
- **L1:** range1.c output, rec1/p2c/full/r*.txt plus the .sum files (log in p2c/full_run.log). Source p2c/range1.c.
- **L2:** PARI qfbclassno listing, rec1/p2/out/c*.txt plus the .sum files (driver p2/run_list.py; log p2/run_full.log).
- **Jaswal's list:** rec1/p0/classno-3000-data (plus the v2 and v3 change zips). Zenodo metadata is in
  p0/jaswal_zenodo_23251366.json.
- **Kimura's list:** rec1/p0/cln-imq-2k-1.4 (tarball kimura_cln-imq-2k_v1.4.tar.gz).
- **HJKMP per-h table:** find it under ehc1/best/refs or rec1. If it is absent, say so and skip it
  (consistency only).

## Checks to perform (each PASS/FAIL, with md5s)
1. **Pins.** Record the md5s of range1.c and any range1 binary, run_list.py, the gp binary (with `gp --version-short` if gp is
   on PATH), and the logs.
   - Confirm the HMAX/N used was 3500 for both lists. If either was run with a different N, STOP and report.
2. **Coverage.**
   - Both segment sets tile [3, 19,800,000,000) with no gap or overlap. Use the .sum files' lo/hi.
   - Every segment's summary line is present, and none failed. Check the logs; an earlier attempt lost chunks to a gp stack
     overflow (silent exit 0), and that output is in p2/out_bad_stack and must NOT be used.
3. **L1 = L2.** Normalise both to sorted "n h" lines (h ≤ 3500, fundamental −n), then compare by sha256 and line count. They
   must be byte-identical.
4. **Fundamental counts.** Both programs' summed fundamental counts must EQUAL Jaswal's 6,018,478,352.
5. **External checksums.**
   - L1 restricted to h ≤ 3000 equals Jaswal's list (normalised "n h"; K5: list exactly which entries his v2/v3 changes alter,
     if any).
   - L1 restricted to h ≤ 2000 equals Kimura's list.
   - Report the sha256 of each normalised list.
6. **K6.** Write the per-h counts for h = 1..3500 (COMPUTED) to range1_per_h.txt. Also give the counts and max n for h ≤ 2000,
   ≤ 3000 and ≤ 3500, and compare the first two with Kimura's (16,453,493; max 1,062,350,083) and Jaswal's (36,993,853; max
   2,562,211,723).
7. **T3 unit tests.** If range1.c has a self-test mode, run it (it is our code, so running is fine). Report the result.

## Outputs
Write everything to rec1/r1check/ only:
- the normalised lists, or their sha256s if they are too large to keep twice (note the disk: ~140 GB free; keep it under 10 GB);
- range1_per_h.txt;
- a script you wrote, plus its md5.

Your final message is your report: every check PASS/FAIL with md5s, and anything unexpected.

## Rules
- Read-only outside r1check/. No git. No Lean or lake. No editing [local path].
- Do not run any external party's code (Jaswal's or Kimura's code). Their DATA files are fine to read.
- No subagents. At most 4 cores, BLAS pinned to 1. Single jobs under 30 min (split if needed).
- No pgrep waiters: use DONE files and foreground waits.
- Scratch goes in r1check/, never /tmp.
- Do NOT touch p3/ or any running process.
