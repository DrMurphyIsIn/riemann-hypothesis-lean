# AND_ladder_h280000 on the RS5 route, then AND_ladder_1e6: a plan

am-ladder agent, 2026-11-07. This covers MAP.md P4 and P5 (`am_revisit/MAP.md` md5 313edf58, :318-319). It is
a plan only: no builds, no Lean, no lake, and no long compute were run. The only computation was a few seconds of
Python evaluating the COSTING cost model and a GUE integral (both labelled COMPUTED below). Arda was read with
`git show` on origin/main at af4fde897. One `git fetch` was run in [Arda checkout]-wt-provegoal, and it moved only the
remote-tracking refs. [Arda checkout] was read with `git show` only.

**conjecture1_proved = False.** This is finite verification below 3·10^12 (Platt-Trudgian), not progress on RH.

Labels, as in COSTING: **MEASURED** means a figure from a log on this host. **COMPUTED** means the COSTING fit applied
to new endpoints. **ESTIMATE** means a model or an extrapolation, and each one says what it rests on.

Short names used below:
- COSTING = `anduril/costing/COSTING.md` (f81d763b).
- MAP = `am_revisit/MAP.md`.
- main: = `git show origin/main:<path>` in [Arda checkout]-wt-provegoal.
- chunk: = `git show <commit>:<path>` in [Arda checkout].
- LEAN = `telperion/examples/zeta_reflection/lean/`.
- MEM: = `[local path]]/memory/`.

---

## 0. One-screen summary

- **The h280000 route is one new Turing band, [11004, T1], with T1 just above 280000.** COMPUTED: 421,145 zeros
  (N(280000) = 432,474 and N(11004) = 11,329). The new band is chained onto h11000 with `height_chain`. That
  exactly matches the H11K template (main: LEAN/H11K_h11000.lean:134-137).
  - The shipped d6 pi pins hold it, so **no `H11K_Turing` change is needed for h280000.** The cap is ~1.7e6 zeros per
    band (COSTING :38-40, :170-173), and the pin loss here is ~0.55 rad of the 2.23 rad slack.
  - The bottom edge `E_T11004_hAH` is reused unchanged.
  - Three things are new:
    - a lower slab `S_L11004` (a small single-run slab);
    - a chunked top edge at T1;
    - a chunked upper slab at T1.
- **Cost (COMPUTED from the COSTING fit): about 24-26 CPU-h in total.**
  - Lines: 20.8 CPU-h (9.0 kernel + 9.0 emitter + 2.8 chunk overhead; 1,418 chunks).
  - Top edge: ~1.3 CPU-h (N = 84000, ~54 pieces).
  - Everything else: ~1-3 CPU-h.
  - Comparison: the lead's sizing doubled for the emitter is 80 CPU-h (MAP :171-172). I propose 40 CPU-h as the
    stop-and-recost budget.
  - Wall time:
    - ~22 h at `ARDA_LEAN_SLOTS = 1`;
    - ~6 h at 4 slots;
    - ~4 h at 6 slots, which is the RAM ceiling: 6 x ~9.5 GB per chunk process.
- **Disk is the binding constraint, not CPU.** Free space is 42 GB (MEASURED, `df -g`, /System/Volumes/Data) against
  the 40 GB floor.
  - h280000 adds ~2.2 GB of resident oleans and sources, and every chunk olean has to stay until the capstone builds.
    A Lean import needs all the oleans it depends on, directly or indirectly, so this cannot be streamed.
  - **So h280000 does not fit with margin as things stand.** Two things are needed:
    - a sweep to ≥ 46 GB free before Stage 1, or ≥ 50 GB if the read-back runs on the same host;
    - the base build cloned (APFS `cp -c`) from an existing tree. A fresh build costs ~21 GB (MEASURED in the h11000
      read-back).
  - 1e6 on top of that needs ~9 GB resident, so a sweep to ≥ 52 GB is needed first.
- **The chunked evaluator is sound in shape, with three gaps.** I read all of 49d10eac2 and 59c4367ba.
  1. No slab split lemma (`slabOK` from head plus cells).
  2. No chunked slab emitter.
  3. The scale builds (T = 1.2e5 and 2e5) live only in a scratch directory.
  - It needs the review list in §4 before use. The list includes 8 must-fail controls.
- **Two new structural risks that the record did not name:**
  1. **Lake's LEAN_SRC_PATH grows by one entry per `lean_lib`.** Adding ~1,840 libs (h280000) or ~6,000 (1e6) to a
     lakefile that already has 263 risks the E2BIG failure documented in that lakefile (main: LEAN/lakefile.toml:21-23).
     The fix is one globbed `lean_lib` per campaign.
  2. **The expected margin-bound pairs sit mostly in h280000's range:** COMPUTED 0.45 of the 0.63 expected to 1e6, so
     P(≥ 1) ≈ 36% under the GUE model, which is itself uncertain by a factor of 2.
     - No rescue certificate exists (COSTING :365-366).
     - This is the main no-go point, and an untrusted dry run settles it before any Lean is run.
- **1e6 should chain from the h280000 rung**, with `depends_on = ["AND_ladder_h280000"]`. That makes the current edge
  (main: nodes/AND_ladder_1e6.toml:2) correct again instead of stale (MAP :187).
  - The [T1, 1e6] band holds 1.315e6 zeros. That is under the d6 cap, though with less margin (ESTIMATE).
  - Cost: ~128-131 CPU-h and ~6.6 GB new.
  - h280000 + 1e6 together come to ~152-157 CPU-h. Going directly from h11000 costs ~150 CPU-h and needs d20 pins or
    2 bands.

---

## 1. The h280000 route, in stages

What exists to reuse (main: LEAN/H11K_h11000.lean:1-23):
- [0, 8000] = `Arb4_h8000`;
- [8000, 11004] = one sharp-pi band;
- a top edge at 11004, `H11K.Edge.E_T11004_hAH` (:89-91);
- a slab above it, `H11K.Slab.S_U11004_clear` (:87-88);
- the capstone `all_nontrivial_zeros_up_to_height_11004` (:134-137).

The new capstone is
`height_chain 11004 T1 H11K_h11000.all_nontrivial_zeros_up_to_height_11004 segment_11004_T1`, plus `≤ 280000 ≤ T1`.
It has the same shape as :136-143.

**Stage 0: prerequisites (internal; no new mathematics).**
- **Base:** an APFS clone (`cp -c`, ~0 real bytes) of a tree that already holds the built closure:
  - `[Arda checkout]` LEAN/.lake: 642 oleans including `Arb4_h8000`, `Arb4_Compose_h8000`, `H11K_h11000`
    and `H11K_Turing` (MEASURED by `ls`);
  - its packages, and the zzl_core / ZeroFreeBridge path packages.
  - Its key sources are byte-identical to origin/main. I checked this for H11K_h11000, H11K_Turing, H11K_EdgeSplit,
    Arb4_Slab, Arb4_Edge, Arb4_Side, EMZetaOfflineEval/Sound, RS5_Band and RS5_BandSharp with git hash-object.
  - Its Mathlib is the same as [Arda checkout]'s (81a5d257, from both manifests).
  - **That tree is live in another session.** While I was reading, a process was running `git diff`/`lsof` in it. So it
    must be cloned at a moment that is recorded, and every olean hashed. Never build in it.
  - The sharp lane (`RS5_ZSharp`, `RS5_EvalSharp`, `RS5_BandSharp`) is built in [Arda checkout], not in standalone.
    Either clone those oleans as well (same Mathlib) or rebuild them from source with plain `lean` (minutes).
- **Build with plain `lean -o` and an explicit LEAN_PATH, never with lake.**
  - Do not use lake on a tree that another session owns, and do not run lake in any form on a shared packagesDir. Lake
    resolves and repairs dependencies even with `--no-build` (MEM: feedback_never_lake_on_shared_packagesdir.md:11-21).
  - Leave out `-i` so that no `.ilean` files are written.
- **Add, append-only:**
  - EMZetaOfflineChunked, H11K_EdgeChunked and H11K_ChunkedAxiomGuard (chunk: 49d10eac2);
  - a new **`slabOK_of_parts`**: `slabHeadOK S = true → (∀ j < S.m, cellOK S j = true) → slabOK S = true`.
    This is trivial from main: LEAN/Arb4_Slab.lean:247-248;
  - a **chunked slab emitter** that wraps `research/h11k/emit_slab.py` the way emit_edge_chunked wraps emit_edge.
- **Lakefile shape (for the eventual PR):** one globbed `lean_lib` per campaign directory, for example `H280K/Line/*`,
  `H280K/Edge/*` and `H280K/Slab/*`. **Not one lib per module.** See §7 R4.
- Modules: 4-10. CPU: < 0.3 CPU-h. Disk: < 0.1 GB.

**Stage 1: RS5 sign-change lines on [11004, T1].**
- The format is lane H11K sharp `RS5.bandOK'`, with margin (3/5) t^-3/4 and mesh 2^-6 (COSTING :68-81).
- Tools are on main: research/h11k/{emit5h,write_chunk,rs4_certgen,zeros}.py.
- Shape: chunks of ~297 samples, so 1,418 chunks. The glue is a **tree, not a chain**:
  - 45 group modules of 32 chunks each, using `BandZeros.glue` as in main: LEAN/H11K_Line.lean:35-51;
  - 1 top Line module that proves `LineHyp` for the band.
  - A 1,418-deep nested `.glue` term risks the same depth cliff as COSTING §4.
- Expected refusals:
  - **mesh:** ~1.5 at 2^-6 (census: 1 per 2.9e5 gaps), cured at a local 2^-7 (COSTING :296-297, :314-315);
  - **margin-bound:** COMPUTED 0.45 expected (§7 G2).
- **Step 1a, before any Lean (go/no-go G2):** an untrusted dry run of the emitter over the whole range. It finds the
  zeros, places the samples, and checks margin and mesh, with no `#reduce`. If it reports a margin-bound pair, stop.
- Modules: ~1,464. CPU: COMPUTED 20.8 CPU-h, with ±25% on b (COSTING :155).

**Stage 2: the chunked top edge at T1.**
- T1 is placed in the widest local gap just above 280000. This is the template edge rule (MEM:
  project_h11000_governance_granted.md:28-29).
- Parameters:
  - EM cut N = 0.3 T1 ≈ 84000 terms;
  - ~54 pieces (COSTING :163-164 fit; ESTIMATE);
  - SEG = 20000, so 5 segments per piece (4 x 20000 + 3998).
- Split layout (chunk: 59c4367ba, emit_edge_chunked.py:14-19, :199-224), 327 modules:
  - 1 data module;
  - 270 segment modules;
  - 54 glue+piece modules;
  - 1 rest module;
  - 1 top module.
  - The endpoint boxes reuse the runs of pieces 0 and m-1 (`edgeRest_of_C`; chunk: LEAN/H11K_EdgeChunked.lean:163-173).
- CPU, kernel: 84000 x 0.81 ms x 55.1 runs ≈ 1.04 CPU-h, plus 327 imports x 2.3 s ≈ 0.2 h, so ~1.3 CPU-h.
  - The 0.81 ms per term per run is MEASURED after chunking (MEM: project_ww1_weil_windows.md:96-101).
  - The total is COMPUTED.
- CPU, planner and emitter (Python mirror `offline_model`): 54 x 84000 terms. This is UNMEASURED; ESTIMATE ≤ 1 CPU-h.
- Peak RSS per segment ≈ 8.3 GB (MEASURED at T = 2e5, the same memory file :97-98).

**Stage 3: slabs.**
- **Upper slab** above T1: N = 84000, 3 cells (as main: LEAN/H11K_Slab_U11004.lean:15-31, at N = 3302).
  - Each cell is chunked through `cellOK_of_C` (chunk: LEAN/H11K_EdgeChunked.lean:110-115) and glued by
    `slabOK_of_parts`.
  - ~20 modules, ~0.1 CPU-h.
- **Lower slab** `S_L11004`, below the reused bottom edge:
  - N = 3302, a single run, 1 module, under 2 minutes.
  - Needed because the h11000 band's lower slab sits at 31851/4, and U11004 lies *above* 11004 (main:
    H11K_h11000.lean:85-88).
  - The planner must check that `SlabClear (11004 - δ0) 11004` fits in the 0.72 gap below 11004 (read-back numerics,
    main: nodes/AND_ladder_h11000_kernel.toml:48).

**Stage 4: the Turing band [11004, T1].**
- One module that mirrors `box` (main: H11K_h11000.lean:36-94):
  - the band data, with n = the exact count;
  - the ball `1/2 + i (11004+T1)/2`, with radius² = half-height² + 4;
  - a new GamD at T1;
  - `G_T11004` reused (:37);
  - **ONE `decide +kernel`** of `validBS && k6sideB`;
  - `boxCert_of_parts_sharp`.
- Pins: d6. The loss is 421,145 x ~1.3e-6 ≈ 0.55 rad against 2.23 rad of slack (COSTING :170-175; ESTIMATE).
- **Before writing the module:** run the untrusted planner on the K6b/Gamma brackets over a 2.7e5-high band. This is
  UNVERIFIED (COSTING :174-175, :359-360).
- ~0.1-0.2 CPU-h. At h11000 the band checks were 1.7% of job-seconds (MEM: project_h11000_governance_granted.md:23).

**Stage 5: the H11K-style compose.**
- New modules:
  - `segment_11004_T1`, via `all_nontrivial_zeros_in_segment_on_line` (as :120-130);
  - **H11K_Compose_h11000:** the implication from the 8 h8000 BandHyps and the [8000, 11004] band to height 11004. It
    reuses `Arb4_Compose_h8000`. Today h11000 cannot be judged without it (main: nodes/AND_ladder_h11000_kernel.toml:10);
  - **H11K_Compose_h280000:** the implication from all the parts to the node statement;
  - the capstone `H11K_h280000`;
  - AxiomGuard;
  - the tamper-control modules of §3.
- ~8-12 modules, ~0.5-1 CPU-h. This includes the top Line module importing 1,418 oleans and the 6-8 expected-fail
  controls.

## 2. Per-stage cost, wall clock, disk and modules

How the wall clock is computed:
- Wall at k slots is CPU / k, plus leanlock's 15 s poll per contended acquisition (`leanlock:4-14`).
- Slots are machine-wide directories `/var[temp dir]`. A job with N = 1 only ever tries slot 1, so it
  queues behind every other session's slot-1 user. Slot 1 was held while I read.
- The emitter's own Lean `#reduce` takes a slot too. That is the 2,695 s wait that COSTING measured (COSTING :311-313).
- RAM ceiling: ~9.5 GB per kernel chunk at 2.8e5 (interpolated from the MEASURED 7.8/9.95 GB at N = 126/282, COSTING
  :72-73), against 96 GiB and other live sessions. **So use at most 6 kernel slots.** The emitter can run wider, at
  2.8 GB each.

Disk is the real growth, measured by `df` only, because clones make `du` wrong (MEM: reference_disk_lake_sweep.md).
Headroom today is 42 - 40 = **2 GB**.

| Stage | Modules | CPU-h (label) | Wall @ 1 slot | Wall @ 4 | Wall @ 6 | Peak new disk | Fits in 2 GB? |
|---|---:|---:|---:|---:|---:|---:|---|
| 0 prereqs + base clone | 4-10 | < 0.3 (ESTIMATE) | 0.3 h | 0.3 h | 0.3 h | < 0.1 GB (clone ≈ 0 real) | yes |
| 1 lines [11004, T1] | ~1,464 | 20.8 (COMPUTED; +25% → ~23) | ~21-23 h | ~5.5 h | ~3.7 h | 0.21 src + 1.80 olean + ~0.15 scratch ≈ 2.2 GB | **no** |
| 2 top edge T1 | 327 | ~1.3 kernel + ≤ 1 emitter (ESTIMATE) | ~2.3 h | ~0.6 h | ~0.4 h | ≤ 0.06 GB (ESTIMATE) | only after the sweep |
| 3 slabs (upper chunked, S_L11004) | ~21 | ~0.1 | 0.2 h | 0.1 h | 0.1 h | < 0.01 GB | yes |
| 4 Turing band | 1 | 0.1-0.2 | 0.2 h | 0.2 h | 0.2 h | < 0.01 GB | yes |
| 5 compose, capstone, guard, controls | ~8-12 | 0.5-1 | 1 h | 0.5 h | 0.5 h | < 0.1 GB | yes |
| **Total h280000** | **~1,830** | **~24-26** (budget 40; envelope 80) | **~25-28 h** | **~7 h** | **~5 h** | **~2.3 GB resident at Stage 5** | **no: sweep first** |

What can and cannot be streamed:
- **Cannot be streamed:** chunk and edge oleans. Every one is a dependency of the capstone, and Lean loads them all at
  import, so the 1.8 GB has to be resident at Stage 5.
- **Can be streamed:**
  1. The emitter's per-chunk scratch (band JSON, `#reduce` output). Delete it as soon as its chunk has built, keeping
     a manifest of sha256 values.
  2. `.ilean` files. Never write them.
  3. A local second-kernel check. Pipe `lean4export` straight into nanoda on stdin, with no export file on disk. The
     export of 1,418 literal-data proofs is plausibly 0.6-2 GB (ESTIMATE).
  4. After the capstone, the guard and the read-back are done:
     - record the sha256 of every olean;
     - then delete the new oleans (1.8 GB). Re-creating them costs ~10 CPU-h of kernel time.
     - Delete them before the read-back only if the read-back runs on this host. See §3.
  5. COSTING's probe oleans (`anduril/costing/probes`, ~1 GB apparent). Their logs are the evidence. The
     `.olean` files of CE_* and CP_* can go once the lead agrees.
- **The sweep itself** is the dormant-`.lake` lever (MEM: reference_disk_lake_sweep.md). Deleting other trees needs
  **the user's word**, given with literal-path batches.
- **Targets:**
  - ≥ 46 GB free before Stage 1 (2.3 GB plus a margin of ≥ 1.5 GB);
  - ≥ 50 GB if the independent read-back also rebuilds here (§3).
- **Watchdog for every stage:** stop builds if `df` < 41 GB.

## 3. Independent read-back and the heavy judge

**The read-back copies the h11000 pattern** (main: nodes/AND_ladder_h11000_kernel.toml:42-48; MEM:
project_h11000_governance_granted.md:11-35).

- **Who:**
  - an AI session distinct from the author's session, under the owner's 2026-10-12 acceptance of AI read-backs;
  - auditor_identity = an AI read-back placeholder address, never the user's;
  - a second statement-level reading by bb.
- **Statement first:**
  - Read main: telperion/missions/anduril/lean/Statements/AND_ladder_h280000.lean:11-12 before the artifact.
  - Typecheck a pure-Mathlib restatement against the capstone.
  - Confirm that nothing in the import closure shadows `riemannZeta`.
  - Bad restatements must fail to elaborate (height T1 + 1, wrong n).
- **Rebuild from source** in a fresh worktree at the PR head:
  - Mathlib comes from its cache. Every island module is compiled from source, as h11000 was (READBACK_A1.md:82-88).
  - Disk: a fresh build took 156 → 135 GB, i.e. 21 GB (:87).
  - With Mathlib cloned from an existing build, the island's local modules plus the new 1,830 come to ~6-7 GB
    (ESTIMATE). **That needs the ≥ 50 GB target**, or else the author's new oleans are deleted first, once their
    hashes are recorded.
  - CPU: ~10-11 CPU-h for the new kernel work plus ~8.5 CPU-h for the h11000 closure (30,706 job-s, READBACK_A1.md:229).
- **Axioms:** the guard covers the capstone, every new library theorem, `E_<T1>_hAH`, the slab theorems and the band
  `box`. All must be within [propext, Classical.choice, Quot.sound].
- **Tamper controls (the kernel must reject each one):**
  1. The h11000 set, moved to T1: Gamma certificate at the wrong height (both ends); edge at T1 + 1; edge Hi lowered
     by 1/10; slab stretched by +0.1; the old 3.14 pin.
  2. The band with n - 1 and with n + 1.
  3. One chunk dropped from a group glue.
  4. The chunk-specific controls M1-M6 of §4.
- **Own numerics** (the auditor's own mpmath or python-flint, not the author's emitters):
  1. N(T1) and N(11004) = 11329, and the band's n.
  2. The gaps either side of T1.
  3. The edge's argument change lies inside [Lo, Hi], and total/2π is an integer.
  4. The slab's minimum |ζ| on a grid.
  5. Z(t) sign checks with `mpmath.siegelz` on ~50 random chunks.
  6. The 10 smallest-margin pairs, re-derived.
- **Output:**
  - internal: `governance/h280000/READBACK_AND_ladder_h280000_A1.md`;
  - public, as part of the PR: testimony at `telperion/docs/AUDIT_TESTIMONY_AND_ladder_h280000_<date>_A1.md`.

**The heavy judge is compositional from the start** (MAP :318; main: .github/workflows/missions-comparator-heavy.yml).

How the workflow works (yml):
- It is dispatch-only (:3-5).
- It runs one Comparator job per part, on ubuntu-latest, with a 300-minute timeout (:110-111, :160-161).
- The verdict requires two things (:25-33):
  - the implication's hypotheses equal, byte for byte, the statements the parts judged;
  - no certificate module appears in the implication's closure.
- Every part is Lean-kernel-only (:40-41).

Proposed `[compose]` for AND_ladder_h280000, extending the h8000 one (main: nodes/AND_ladder_h8000_kernel.toml:39-46):
- `module = "H11K_Compose_h280000"`.
- `forbidden_modules` covers `Arb4_h*`, `Arb4_H*{Edges,Slabs,Lines}_*`, `RS5_Band_*` and `H280K.*` (the certificate
  directories).
- Parts:
  - the 8 existing h8000 segments;
  - **1** part for [8000, 11004]: H11K's line, edge, slab and band, plus H11K_Compose_h11000;
  - **~10** line parts, ~150 chunks each. A chunk at 2.8e5 is ≈ 31 s of kernel plus a 2.4 s import, so a part is
    ~1.4 h to build and roughly the same again for the Comparator replay. That is ≤ 300 min;
  - **1** edge part (~1.3 h to build);
  - **1** part for the slabs and the band check;
  - **1** compose part.
- That is ~22 parts and ~40 runner-hours (ESTIMATE). For scale, the h8000 compose is "roughly ELEVEN RUNNER-HOURS"
  (yml :4).

**Tooling needed first** (a public merge):
- The workflow's "segments" mode knows only `Arb4_h<H>.lean` ladder segments (yml :9-11). So `judge.py` and
  `telperion.missions.compose` need a generic part: module + theorem + statement.
- The part statements are island Props (`RS5.BandZeros a b n`, `argChangeHoriz … ∈ Icc`, `SlabClear …`).
- **Memory on the 16 GB runner is UNMEASURED** for RS5 chunks (yml :16).
  - So dispatch **one** pilot part first, after the user's word.
  - Measure its PEAK RSS before dispatching the full run.

**Second kernel (defence in depth, not a gate):**
- The heavy judge runs on the v4.32.0 Lean kernel, which predates the v4.33.1 kernel soundness fixes (MEM:
  reference_lean_kernel_soundness_v4331.md).
- So, as in MAP P3 (:317), run nanoda-direct, pinned at 37cb87b7, on the new parts. Stream the export from
  `lean4export` straight into nanoda through a pipe, with no file on disk.

## 4. Review list for the chunked evaluator (before any use)

What I read, all of 49d10eac2 and 59c4367ba:

**EMZetaOfflineChunked** (86 lines):
- `runO_add` is a Nat.rec induction. `runO_seg` rewrites with `runO_add` and closes with `StO.beq_eq`.
- `StO.beq_eq` is unconditional (main: LEAN/EMZetaOfflineSound.lean:396; `StO.beq` at EMZetaOfflineEval.lean:134).

**H11K_EdgeChunked** (190 lines):
- The `…C` checkers are `rfl`-equal to the originals.
- `pieceJ_of_C`, `edgeRest_of_C` and `cellOK_of_C` return the ORIGINAL Booleans, so `edge_sound_of_split` and
  `slabOK_sound` are consumed unchanged (chunk: LEAN/H11K_EdgeChunked.lean:1-23).

**The emitter (231 lines):**
- The checkpoint bounds are `range(seg, total, seg) + [total]`, at emit_edge_chunked.py:54-62.
- The glue chain is at :93-113.

The lead re-ran the guard independently: 18 theorems, standard axioms (MEM: project_ww1_weil_windows.md:103).

**Code review items:**
- R1. `StO.beq` compares every field that a consumer reads: `acc` (checkOct, checkG, checkCell) and `lhi` (geomOK, the
  slab's `L` check). `beq_eq` makes this a kernel fact, so the review only confirms that its statement has no
  hypotheses. It has none.
- R2. Missing **`slabOK_of_parts`** (Stage 0). Missing **chunked slab emitter**. Without both, there is no upper slab
  above T ≈ 1.2e5, because slab cells use the same N (main: H11K_Slab_U11004.lean:15-18).
- R3. Emitter edge cases, each needing a unit test against the Python mirror and a T = 1000 build:
  - total = seg, total = k·seg, total < seg (the K = 1 branch, :107-111), seg = 1;
  - the final `rfl` on `m + n = E.N - 2` (:101);
  - the fuel mirror assert `nfuel == 256` (:51) against `Arb4.PieceD.oc` (main: LEAN/Arb4_Side.lean:192).
- R4. The `interval_cases j` in `pieces_theorems` (:128-136) at m = 54 (and 84 at 1e6): time the elaboration.
- R5. Scale builds are in the record only as a scratch directory (MEM: project_ww1_weil_windows.md:103). Rebuild them
  committed: piece 0 at T = 2e5, and edgeRest at T = 1.2e5.

**Tests:**
- T1. **Equivalence on the granted edge.** Run the chunked path on the shipped `E_T11004` data (N = 3302, SEG = 1000, so
  4 segments). `E_T11004_hAH` must come out the same statement, with byte-identical EdgeD.
- T2. **Full edge at T1** (Stage 2 run as a probe, 327 modules). Record per-segment CPU and RSS against the 0.81 ms law.
- T3. **SEG sweep** at N = 84000 with SEG ∈ {10k, 20k, 30k, 40k}, to find where a segment fails. The stack limit is a
  data-dependent byte budget: a single run of N = 36000 overflows even asynchronously, while the same run as one
  `StO.beq` segment passes (MEM: project_ww1_weil_windows.md:98-100). Keep SEG ≤ half the failing value. **Repeat at
  T = 1e6 before the 1e6 campaign**, because the literals there are larger.

**Independent cross-checks** (untrusted, but independent of `offline_model`):
- X1. Arb (python-flint) or mpmath at 50+ digits: argChangeHoriz ζ along [2, -1] + iT1, by fine-step argument tracking
  or adaptive quadrature of ζ'/ζ. The value must lie inside the emitted [Lo, Hi].
- X2. Decode the head accumulator of `s_j_K` at 3 piece centres. Compare it with an Arb evaluation of the EM sum there.
- X3. At 3 checkpoints k·SEG, compare the decoded partial sum with mpmath Σ_{n ≤ k·SEG} n^-s.
- X4. The band identity: (2·argVert + edges + Gamma)/2π equals an integer, which equals N(T1) - N(11004).

**Must-fail controls (the kernel must reject each one; record the error text):**
- M1. Flip one bit of a middle checkpoint `s_j_k`. Segments k and k+1 must fail.
- M2. Shift a segment boundary by 1, keeping the states.
- M3. Drop a segment and claim N - 2. The `rfl` must fail.
- M4. Give piece j' the state chain of piece j.
- M5. Correct states, tampered EdgeD (Hi lowered by 1/10; tn for T1 + 1).
- M6. A state from the right piece but the neighbouring tq/tn config.
- M7. *Expected failure, not a soundness control:* the unchunked `pieceJ` at N = 84000 under the 1800 s cap. It
  documents why chunking is needed (COSTING :94, :104-105).
- M8. A copy of a segment module with `sorry` or an extra axiom. The guard must flag it.

**Go:** R1-R5 closed, T1-T3 run, X1-X4 inside their enclosures, and M1-M6 and M8 rejected.

## 5. The 1e6 plan (COSTING Stages A-D, chained from the h280000 rung)

**Recommended route.** Chain from the h280000 rung. Its top edge at T1 becomes the bottom edge, which saves ~1-2 CPU-h.
Set `depends_on = ["AND_ladder_h280000"]` (main: nodes/AND_ladder_1e6.toml:2). The edge is then correct, which MAP :187
says holds only if h280000 is rebuilt as a rung.

**Alternative, direct from h11000.** Use `depends_on = ["AND_ladder_h11000_kernel"]`. This costs 137 CPU-h for the lines
(COSTING :26-27). The band then holds 1.736e6 zeros, above the ~1.7e6 d6 cap, so it needs either d20 pins or 2 bands
(COSTING :38-40, :320-324).

**Retitle.** Both nodes need it. Drop "T5 machinery, wall-clock only" (MAP :185) and the h280000 T5 text (MAP :164-167).

**Stage A, lines [T1, 1e6+]:**
- COMPUTED: 1,314,672 zeros and 4,427 chunks.
- CPU: 53.6 kernel + 53.6 emitter + 8.9 overhead = **116.1 CPU-h**.
- Disk: 0.65 GB source + 5.63 GB olean.
- Glue tree: ~139 groups of 32, then 5 super-groups, then the top.
- RSS is up to 10.8 GB per chunk (COSTING :74). That leaves **6 slots**.
- Wall time:
  - ~116 h (4.8 d) at 1 slot;
  - ~29 h at 4 slots;
  - ~20 h at 6 slots.
- Expected refusals: 0.18 margin-bound pairs (COMPUTED) and ~4.5 mesh refusals.

**Stage B, the top edge at 1e6+:**
- N = 3e5, ~84 pieces, 15 segments per piece. That gives ~1,347 modules: 1,260 segment modules + 84 piece modules + rest
  + top + data.
- CPU: COMPUTED 5.7-6.0 CPU-h. The memory note's figure is ~7 CPU-h (MEM: project_ww1_weil_windows.md:101). Add an
  UNMEASURED Python mirror over 2.5e7 terms, ~1-3 CPU-h (ESTIMATE).
- **Gate:** T3 at 1e6 first.

**Stage C, the band [T1, 1e6+]:**
- 1.315e6 zeros against the ~1.7e6 d6 cap. The pin loss is ~1.7 of 2.23 rad, so the margin is thin, and the cap itself
  is an ESTIMATE.
- The planner decides among three options:
  - (i) d6, one band;
  - (ii) a new append-only `H11K_TuringD20`, using `Real.pi_gt_d20` / `pi_lt_d20` (COSTING :172-173), ~1 CPU-h;
  - (iii) 2 bands with a mid edge at ~6.4e5: N = 1.92e5, ~3 CPU-h, plus 2 slabs.
- K6b/Gamma brackets over a 7.2e5-high band: run the planner first.

**Stage D:**
- A lower slab at T1 (chunked, N = 84000) and an upper slab at 1e6+ (N = 3e5, 3 cells x 15 segments). ~0.35 CPU-h in
  total.
- Then segment, compose, capstone, guard and tamper controls (~1 CPU-h).
- Judge parts (ESTIMATE):
  - A line part at ~90 chunks is ~1.35 h to build plus replay;
  - so ~50 line parts and ~5 edge parts. Plus slabs/band, compose, and the h280000 statement as a part already judged.
  - That needs compose tooling that can cite a previous run's verdict.
  - Total ~60 parts and ~170 runner-hours.

| 1e6 route | Lines CPU-h | Edges + slabs + band + compose CPU-h | Total CPU-h | New disk | Resident at compose | Modules |
|---|---:|---:|---:|---:|---:|---:|
| **from h280000 (recommended)** | 116.1 | 9-15 | **~128-131** | ~6.6 GB | ~8.9 GB (h280000's 2.3 GB is a dependency of the capstone) | ~5,970 |
| from h11000 directly | 137.0 | 9-16 (+d20 or a 2nd band) | ~150 | ~8.3 GB | ~8.3 GB | ~5,850 |
| h280000 + 1e6, chained | 137.0 | ~18-20 | **~152-157** | ~8.9 GB | ~8.9 GB | ~7,800 |

**Disk for 1e6:**
- It needs **≥ 52 GB free** (8.9 GB plus margin) before Stage A.
- An independent read-back on this host adds ~9-12 GB, so either ≥ 64 GB free, or delete the author's oleans after the
  manifest.
- **Neither fits today without a sweep, which needs the user's word.**

## 6. What is PUBLIC

As MAP :310-311 says, every merge to Arda main and every registry grant or deprecation is public and needs **the user's
own word**.

The public steps:
1. The chunked-evaluator PR (49d10eac2, 59c4367ba), `slabOK_of_parts`, the chunked slab emitter and its tests.
2. The judge-tooling PR: generic compose parts in judge.py, `telperion.missions.compose` and the heavy workflow.
3. The certificate PR:
   - the H280K/* modules (~0.21 GB of source into Arda's git history; ~0.86 GB more for 1e6);
   - the band, compose and capstone;
   - the lakefile libs;
   - the testimony doc.
4. **Any `workflow_dispatch` of missions-comparator-heavy.** It runs on the shared GitHub runners and its log is visible
   with the repository. That includes the one pilot part.
5. `mission comparator-record` and its commit.
6. **Every registry edit to a node:**
   - h280000: re-scope the title, change `depends_on` to `["AND_ladder_h11000_kernel"]` (optionally plus
     AND_rs_remainder_c0_sharp / _seam_sharp, proved), add `[proof]` and `[compose]`, and set `judge_via = "heavy"` and
     `heavy_certificates = true`;
   - 1e6: retitle and fix `depends_on`.
   - The statements are unchanged. **Check:** the statement module's header comments describe T5 (main:
     Statements/AND_ladder_h280000.lean:2-8). Does regenerating them change `statement_sha256`?
7. **`mission grant`**, for each node.

Internal: everything local, i.e. builds, dry runs, scratch, read-back drafts and local nanoda.

Also needs the user's word, though it is not public: deleting other trees' `.lake` in the disk sweep. Raising
`ARDA_LEAN_SLOTS` for the campaign is something to coordinate with the lead, because the slots are machine-wide and
other sessions use them.

## 7. Risks and go/no-go points

**Go/no-go, in order:**
- **G0, evaluator review (§4).** NO-GO if any of M1-M6 or M8 is accepted, or if T1 differs.
- **G1, disk.** `df` ≥ 46 GB before Stage 1 (≥ 50 GB with a local read-back; ≥ 52 GB before 1e6 Stage A). The watchdog
  stops at < 41 GB. NO-GO until the user approves a sweep.
- **G2, margin-bound pairs.** The untrusted dry run (Stage 1a) over [11004, T1] at mesh 2^-6 and k = 3/5.
  - COMPUTED expectation: 0.45 pairs in range, i.e. P(≥ 1) ≈ 36%. That comes from the GUE fit 2.5e-6 (t/4e4)^-1.09
    per gap (COSTING :297-299), which is uncertain by a factor of 2.
  - Against that, the census saw 0 margin refusals in 288,665 gaps (COSTING :296-297).
  - Any margin-bound pair means NO-GO. h280000 then waits for a rescue certificate. The candidates are a kernel-checked
    Gabcke-size C0 (MEM: project_h11000_governance_granted.md:24-27) or a derivative argument. Neither is authored.
- **G3, band planner.** The d6 pin budget and the K6b/Gamma brackets over [11004, T1] must hold with margin.
- **G4, scale probe first.** Run Stage 2 (the edge at T1, ~1.3 CPU-h) and T3 before the 20 h line campaign. The edge is
  the structural risk; the lines are proven machinery.
- **G5, glue depth.** Build 2 groups and a 2-group top Line module early.
- **G6, read-back PASS and bb concurrence** before any registry edit.
- **G7, pilot judge part.** Measure its PEAK RSS on the 16 GB runner before the full dispatch.

**Risks:**
- R1. **Margin-bound pair** (G2). This is the only risk with no workaround on record.
- R2. **N-cliff variants.** Every new `decide` shape needs a probe at scale (COSTING :354-356). This covers the segment
  at 1e6, the 1,418-import top module, and `interval_cases` at m = 84.
- R3. **Disk** (G1). The h280000 peak is 2.3 GB against 2 GB of headroom today. Running out of disk in the middle of a
  build damages other sessions' trees too.
- R4. **E2BIG.** Lake v4.32 builds LEAN_SRC_PATH from every `lean_lib` without deduplication, at ~81 B each (main:
  LEAN/lakefile.toml:21-23: 27k libs give ~2.2 MB).
  - The 263 existing libs plus ~1,840 new ones come to ~170 KB in one environment string. That is over Linux's 128 KiB
    per-string limit on the CI runners (ESTIMATE; this host is macOS, so it would pass locally).
  - Mitigation: a few globbed libs (Stage 0).
- R5. **Base drift.** The base tree belongs to a live session. Mitigation: clone it, hash it, and pin the clone moment
  in the record.
- R6. **RAM.** 6 x ~9.5-10.8 GB plus other sessions. A single `lake build` over many targets opens one lean process
  per module, and leanlock does not cap that (MEM: reference_lake_parallel_lean_processes.md:7-16). So use plain `lean`
  with `xargs -P k` under leanlock, and no lake.
- R7. **The judge cannot replay in one job.** It needs a compositional part split, and new tooling for it. Runner memory
  is UNMEASURED.
- R8. **Lean v4.32.0 kernel soundness fixes** (v4.33.1). The judge is Lean-kernel-only. Mitigation: nanoda-direct,
  streamed (§3).
- R9. **Repository growth.** ~1.1 GB of certificate source in Arda's history across both rungs.
- R10. **Fit basis.** Three line chunks, one host. A factor of [1, 2] applies beyond 1e6, not here, and the edge's
  Python emitter cost is unmeasured (COSTING :362-363).
- R11. **The d6 cap at 1e6** is thin (Stage C). If the planner says no, the fallback costs ~1-3 CPU-h.

**Recommended order:**
1. G0 review (internal);
2. the user's word on the sweep;
3. G4 (edge probe at T1);
4. G2 (dry run);
5. G3 (band planner);
6. Stages 0-5;
7. read-back;
8. the user's word on PR 1 and PR 2, then the pilot dispatch;
9. the user's word on PR 3, the full dispatch, the record and the grant;
10. only then the 1e6 sweep and its Stage B probe.

conjecture1_proved = False.
