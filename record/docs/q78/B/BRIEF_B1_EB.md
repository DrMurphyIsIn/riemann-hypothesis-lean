# Brief: Q78 Track B, B1 (the freeze) and then E-B (lead, 2026-10-28)

The user said "proceed". The plan of record is WEDNESDAY_PLAN v11 (04e3f550), Days 2-3; KC-1a is parked, so Q78 B1 -> E-B is
next. This is AI work, NOT an operator read-back.

## Read first
- `q78/B/E_B_PROTOCOL.md` v1.3 (md5 afa7e498886a042d66acf3a0e7c67a86). It is AGREED by bb and is your pre-registration.
  Follow it exactly. Any deviation must be RE-PRE-REGISTERED with bb (through the lead) before the run.
- `q78/B/REVIEW_E_B_PROTOCOL.md`: bb's F1-F10 and Addenda 1-4.
- `q78/Q78_SCOPE.md` v2.0 (md5 2e14ac64): §4.2, the Track B section (around line 419), and the label rules.
- `wed1/COMMON.md`: the governance, compute and md5 rules. They apply in full.
- The sources (read-only; cite them as file:line):
  - `[local path]`;
  - `[local path]` (md5 3b401f5da164b527a48f0fb7e6a5f845).

  Check both md5s against Q78_SCOPE §0 before you cite anything.

## Stage 1: B1, the freeze (then STOP and report)
1. Read `paper.tex:1648-3313` and `:7249-8060`, and paper2.tex's `app:fixed-ray` and `lem:reflection`, together with
   paper2.tex:362-420.
2. Write the exact reflected-dual-energy statement whose extension to M + ell > 1 would relax L2, with all its quantifiers. This
   is the B1 part of `B/DUAL_WALL.md`.
3. Fix, CITED-READ with file:line:
   - **d_theta(m):** the exact formula, its normalisation and its support;
   - **alpha(m):** the exact form;
   - **the ray-class modulus**, with per-class coefficient sequences for every class;
   - the exact form of the cube identity for primary primes;
   - which cusp is the main run and which is the robustness cusp.
4. Set the FINAL pooled and per-class row counts for H = 2^8..2^12 (COMPUTED). If per-class sequences cannot be supplied, STOP:
   the single-class fallback must be re-pre-registered.
5. State the p1/p2 class-replacement choices. The defaults are in protocol §3: p1 replaces only h0's class; p2 uses a
   random-phase background in EVERY class and plants in h0's class only. Give a reason if you depart from them.
6. Write the E-B code. Run ONLY the pre-run checks of protocol §6:
   - reciprocity and quadratic-character identities on 1000 pairs;
   - |g(m)| = sqrt(N(m));
   - the cube identity;
   - plus a brute-force check of d_theta at 100 values of m.

   Do NOT run the grid.
7. md5-freeze the code and the grid in `B/eb_frozen/`, and write `B/B1_FREEZE.md`: a verdict paragraph, every item above
   labelled, and the md5s. Then STOP and reply to the lead in under 15 lines. The lead sends the freeze to bb (for agreement and
   for bb's independent H = 2^10, N/H = 16 check) BEFORE any run.

## Stage 2: E-B (only after the lead says the freeze is agreed)
- Run the full grid exactly as frozen: the controls c1, c2, p1, p2 and the robustness runs.
- Freeze the outputs BEFORE any fit. Then apply protocol §5 verbatim: VOID / CANCELLATION / COLUMN-LENGTH / INCONCLUSIVE, with
  the p2 sensitivity and bb's F9 caveat.
- Write the E-B section of `B/DUAL_WALL.md`.

## Constraints
- Python only: `[local Python]`. At most 8 workers, with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
  MKL_NUM_THREADS=1`. Check `df -h ~` first and stop if under 40 GB is free. No Lean.
- Exact arithmetic over Z[omega] for the symbols and Gauss sums; floating point only for the final sums, with the error reported.
  These are finite-N estimates, not certificates.
- Read-only on every external file; never run external code. No contact with external authors. Nothing public.
- Write only under `q78/B/`. Keep pre-edit copies as `<name>_<md5-8>.md`. Compute every md5 in the same command
  that wrote the file. `chown -R [owner]:staff` on everything you create.
- Poll DONE marker files when you wait; never `while pgrep -f`.
- Do not dispatch subagents.
- Budget: about 1 agent-day in total (protocol §7). If Stage 1 alone is heading past half a day, report and stop.
