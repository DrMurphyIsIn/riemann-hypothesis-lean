# STAGE45_PLAN: Stage 3's lower slab, Stage 4 (the Turing band [11004, T1]) and Stage 5 (the compose and the capstone)

am-ladder agent, 2026-11-08. This is a **plan only**: no Lean, no build, and no emitter writing into the island has run for it.
Internal: nothing is pushed, opened as a PR, or written to the registry. This is finite verification below 3·10^12, not RH;
conjecture1_proved = False.

**Governs the run.** These rules bind the run, and nothing in this plan relaxes them:
- STAGE1_RULES.md (b52786a4), item L-3:
  - `bin/bmany2.py` (d4a46e71) with a PRED row for every module;
  - kill when CPU > 3 × pred, with a 30 s floor;
  - df ≥ 41 GB;
  - SLOTS ≤ 4, for the ladder only (user, 2026-11-07: "Allow 4 for ladder only");
  - SEG ≤ 10000 for any newly emitted edge or slab;
  - copies before edits.
- Plain `lean -o` through `bin/blean.sh`, never lake.
- **Nothing runs until bb has checked this plan and the lead relays bb's OK verbatim.**

**Pre-run disclosure (Python only, seconds).** To make the predictions below concrete, two untrusted planners ran. They wrote only
into `am_ladder/STAGE45/`: no Lean and no island write. Their outputs (md5s):

| File | md5 |
|---|---|
| `plan_band.py` | 38a3b549 |
| `plan_band.out` | 4cdc9e17 |
| `encl_band.pkl` | f1f67109 |
| `plan_slab_L.py` | f5518e3c |
| `plan_slab_L.out` | 51633ba8 |
| `slab_L11004.pkl` | 13891d0f |

They took 0.03 s and 0.51 s of user time.

**The inputs this plan relies on** (island md5s in `[Arda checkout]`):

| Input | md5 | Provenance |
|---|---|---|
| `H280K/Line/Top.lean` | 6630d05f | Stage 1; bb 9db3bb8c |
| `H280K/Edge/T560037_2.lean` | c60a5187 | G4 |
| `H280K/Slab/U560037_2.lean` | ed9065d5 | G4 |
| `H11K_h11000.lean` | 74f658a6 | granted, = origin/main |
| `H11K_Turing.lean` | 4ec3de24 | = main |
| `Arb4_Compose_h8000.lean` | 718380f4 | = main |

The base oleans for `H11K_h11000`, `Arb4_h8000`, `Arb4_Compose_h8000`, `HeightFloor` and `AllZerosUpToHeight` are in the clone
(standalone base, L4_MANIFEST).

## 0. Summary of the shape

```
capstone H280K_h280000.all_nontrivial_zeros_up_to_height_280000
  = (≤ 280000 ≤ T1) ∘ height_chain 11004 T1
        H11K_h11000.all_nontrivial_zeros_up_to_height_11004     (granted, unchanged)
        H280K.Band.Segment.segment_11004_T1                      (new: segment_of_box H280K.Band.Box.box)
H280K.Band.Box.box : BoxCert (1/4000000) (3999999/4000000) 11004 (560037/2)
  = H280K.Band.Parts.box_of_parts  Top.hLine  S_L11004_clear  S_U560037_2_clear  E_T560037_2_hAH  E_T11004_hAH
H11K_Compose_h280000.ladder_h280000_of_parts : (8 BandHyps) → BoxCert 8000 11004 → LineHyp → 2 slabs → 2 edges → statement
  (no certificate module in its closure; for the compositional judge)
```

T1 = 560037/2 = 280018.5 (G2). The band [11004, T1] holds n = 421176 zeros:
- **flint (G2):** N(T1) = 432505 and N(11004) = 11329;
- **bb, independently (mpmath):** the same counts;
- **kernel:** `H280K.Line.Top.zeros : BandZeros 11004 (560037/2) 421176`.

## 1. Stage 3: the lower slab S_L11004 (one module)

**Why it is needed.** The band's bottom edge reuses the granted `H11K.Edge.E_T11004_hAH`. `BoxCert_of_parts_sharp` needs
`SlabClear (d.T0 - δ0) d.T0` below T0 (H11K_Turing.lean:269). The granted `H11K.Slab.S_U11004_clear` lies ABOVE 11004
(H11K_h11000.lean:87-88), so a new slab is required.

**Tool and inputs.**
- The tool is `research/h11k/emit_slab_chunked.py` on branch anduril/h280000-stage0 (fed582822 + d3803ac52):
  `EDGE_OUT=am_ladder/STAGE45 emit_slab_chunked.py L 11004 3/1000 H280K.Slab.L11004 --seg 10000 --layout single`.
- **The pkl.** `plan()` reloads `STAGE45/slab_L11004.pkl` if present. That file is the pre-run planner's output, produced by the
  same calls as `plan()` for kind L:
  - `Arb4_emit_seg.plan_slab_rowed("L11004", 11004 - 3/1000, 11004)`;
  - `lower_forms`, `qc_sub` and `qc`.
- **The plan.** 1 row, 3 cells, N = `slab_N(11004)` = 3302, budget F = 0.52 (plan_slab_L.out).
- **Segments.** N - 2 = 3300 < SEG = 10000, so each cell has ONE segment (the K = 1 branch, tested in G0 R3). This satisfies
  L-3.1.
- **The output.** `H280K/Slab/L11004.lean` (namespace H11K.Slab), written by the emitter into `STAGE45/H280K/Slab/` and then
  copied into the island. It is one module and imports `H11K_SlabChunked`. It contains:
  - `S_L11004 : SlabD`;
  - 3 states `S_L11004_c<j>_1`;
  - 3 segment decides;
  - 3 run theorems (K = 1);
  - 3 `cellOK_of_C` cell theorems;
  - `S_L11004_head` (`slabHeadOK`, one decide);
  - `S_L11004_cells` (`interval_cases`, m = 3);
  - **`S_L11004_clear : EdgeClearGlue.SlabClear ((11004 : ℝ) - 3 / 1000) (11004 : ℝ)`**.

**The gap check (untrusted numerics, already run, plan_slab_L.out):**
- python-flint gives the zeros as γ_11329 = 11003.28354 and γ_11330 = 11004.78023, so the gap below 11004 is **0.7165** and the
  gap above is 0.7802. The h11000 read-back gave "0.72/0.78".
- The slab [11004 - 0.003, 11004] lies 0.7135 above γ_11329. The script asserts `γ_11329 < 11004 - 3/1000`.
- **The cap condition** (BandGlue.lean:199-205 `CapGeom.of_sqrt`, hlo): q ≤ (cim - t0 + δ0)² holds.
  - With H = cim - t0 = 134507.25 and q = H² + 4, it needs δ0 ≥ 2/H ≈ 1.49e-5.
  - δ0 = 3/1000 passes: 4 ≤ 2Hδ0 + δ0² = 807.04. This is exact in plan_band.py, `geo['cap_lo'] = True`.
- **In the kernel:** the slab's `slabOK` budget and every cell's `checkCell` (|ζ| bounded away from 0 on each cell) are what
  certify the slab. The planner only proposes it.

**Prediction (pred row, PROJECTION).**
- 3 cells × 3300 terms × 0.85 ms + 2.0 s import + head ≈ **11 s**. The h11000 single-decide U11004 took 19 s (READBACK:246).
- PRED = 12. The watchdog limit is max(30, 36) = 36 s.

**Expected-fail controls** (`Ctl280K/`, each a copy of the emitted module with ONE change):

| Control | Change | Expected error |
|---|---|---|
| `Ctl280K.S45_SlabL_Stretch` | `lo := (Q.sub (Q.ofNat 11004) (Q.frac 103 1000))`, the cells unchanged | `error: Tactic `decide` proved that the proposition … cellOKC S_L11004 <j> … = true is false` at the cell theorems. The `le (qabs (sub S.lo (tQ …))) C.hh` conjunct fails. Mirrors h11000's "slab stretched". |
| `Ctl280K.S45_SlabL_Bit` | the low bit of `llo` in `S_L11004_c1_1` flipped | `error: Tactic `decide` proved that the proposition (ArbEcon.Off.runO … 3300 …).beq S_L11004_c1_1 = true is false` at `S_L11004_c1_seg1` |

## 2. Stage 4: the Turing band [11004, T1] (mirroring H11K_h11000.lean:36-94)

Split into a part with no certificate (`Parts`), and a link module (`Box`) that instantiates it with the certificates. The split
keeps the compose closure clean (§3).

### 2.1 The untrusted K6b/Gamma bracket planner (PLAN §1 Stage 4, "UNVERIFIED"): RAN, Python only

`STAGE45/plan_band.py` mirrors `research/h11k/plan_rest.py` with this band's values:
- `Arb4_emit_seg.gam_cert` at both ends;
- `k6_encl`;
- the d6 pins of `H11K.validBS` (H11K_Turing.lean:227-232);
- the cap geometry of `CapGeom.of_sqrt`, `validBS` and `hs1`, all as exact Fractions.

Cost: 0.03 s user. Its outputs (plan_band.out):

**Ends of the band.**
- `G0 = gam_cert(11004)` equals the shipped `G_T11004 = ⟨Q.ofNat 11004, 25, 12, 25, 12, 1, 2, 1, 2⟩` (H11K_h11000.lean:37), so it
  is **REUSED by value**.
- `G1 = gam_cert(560037/2)` gives `noncomputable def G_T560037_2 : GamD := ⟨(Q.frac 560037 2), 35, 36, 35, 36, 1, 1, 1, 1⟩`.

**The enclosures.**
- K6b: L4, H4, L5, H5 = 16539560283379/12500000, 132316482271759/100000000, 1323164822604841/1000000000 and
  1323164822652111/1000000000, i.e. about 1323164.82267, .82272, .82260 and .82265 rad. The Γ_R brackets over the 2.7e5-high
  band are narrow: widths 4.7e-5 and 4.7e-5 rad.
- K6a: L1, H1 = ∓249/250.
- Top edge (G4): L2, H2 = −318349/250000, −151091/125000.
- Bottom edge (granted E_T11004, H11K_Edge_T11004.lean Lo/Hi): L3, H3 = 1041271/1000000, 1075553/1000000.

**The pins.**
- pl/2π = 421175.753213 and ph/2π = 421176.403049, which brackets n = 421176.
- Sharp-pin slack: **lo 4.4408 rad, hi 3.2002 rad**. Both are > 0 by a wide margin, so **one band with the shipped d6 pins
  suffices** (PLAN §1 Stage 4). No d20 change is needed.

**The ball and caps.**
- cim = 582045/4 = (11004 + T1)/2 and q = 289475204905/16 = (cim - 11004)² + 4.
- validBS ball ✓, cap_above (q ≤ cim²) ✓, cap_lo ✓, cap_hi (δ1 = 3/1000, the G4 slab) ✓, hs1 (1/4 + cim² ≥ q) ✓.

**The rerun.** At run time, `make_stage45.py` (below) reloads `encl_band.pkl` and re-asserts all of the above before it writes
any Lean, as `emit_cap.py:16-21` did.

### 2.2 Module `H280K.Band.Parts` (no certificate import)

- **File:** `H280K/Band/Parts.lean`, written by `STAGE45/make_stage45.py` from `encl_band.pkl` and a template. Before writing, the
  script mirrors every literal in Python and asserts it.
- **Imports:** `H11K_Turing`, `AllZerosUpToHeight`, `HeightFloor`. It reaches `BandGlue`, `Arb4_Seg`, `Arb4_Gamma`,
  `ZeroFreeBridge` and `EdgeClearGlue` through those. It must NOT import `H11K_h11000` (which imports `Arb4_h8000`), and it imports
  nothing under `H280K.Line`, `.Edge` or `.Slab`, nor `H11K_Edge_*`, `H11K_Slab_*` or `RS5_Band_*`.
- **Contents** (namespace `H280K.Band.Parts`):
  - `G0 : GamD := ⟨Q.ofNat 11004, 25, 12, 25, 12, 1, 2, 1, 2⟩`. This is G_T11004 BY VALUE. Its equality with
    `H11K_h11000.G_T11004` is checked by `rfl` in the AxiomGuard (§3.6), because importing H11K_h11000 here would pull a
    certificate into the compose closure.
  - `G1 : GamD := ⟨(Q.frac 560037 2), 35, 36, 35, 36, 1, 1, 1, 1⟩`.
  - `cB : ℂ := ⟨1 / 2, 582045 / 4⟩` and `RB : ℝ := Real.sqrt (289475204905 / 16)`. Then `hs1B : (1 : ℂ) ∉ Metric.ball cB RB`, by
    the h11000 proof (:45-53) with these numbers.
  - `band : BandGlue.BandData := ⟨11004, 560037 / 2, 421176, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, cB, RB, hs1B⟩`.
  - `E : EnclQ := ⟨Q.frac (-249) 250, Q.frac 249 250, Q.frac (-318349) 250000, Q.frac (-151091) 125000, Q.frac 1041271 1000000,
    Q.frac 1075553 1000000, L4, H4, L5, H5⟩`, with the L4..H5 values above as `Q.frac`.
  - **`chk : (H11K.validBS (Q.ofNat 11004) (Q.frac 560037 2) (Q.frac 582045 4) (Q.frac 289475204905 16) 421176 E && k6sideB G0 G1 E) = true := by decide +kernel`.**
    This is the ONE decide.
  - `hG : band.CapGeom (3 / 1000) (3 / 1000)` via `CapGeom.of_sqrt 11004 (560037/2) (582045/4) (289475204905/16) rfl rfl rfl rfl`
    plus 10 `norm_num` goals.
  - `theorem box_of_parts (hL : band.LineHyp) (hs0 : SlabClear ((11004:ℝ) - 3/1000) 11004) (hs1 : SlabClear (560037/2) (560037/2 + 3/1000)) (hH1 : argChangeHoriz riemannZeta (560037/2) 2 (-1) ∈ Set.Icc (Q.frac (-318349) 250000).val (Q.frac (-151091) 125000).val) (hH0 : argChangeHoriz riemannZeta 11004 2 (-1) ∈ Set.Icc (Q.frac 1041271 1000000).val (Q.frac 1075553 1000000).val) : BandGlue.BoxCert (1/4000000) (3999999/4000000) 11004 (560037/2)`.
    It is proved by `H11K.boxCert_of_parts_sharp band E … (validS_of_B … hc.1) hG hL hs0 hs1 (k6side_of_B _ G0 G1 E hT0 hT1 hc.2) hH1 hH0`,
    mirroring :70-94.
  - `haC_T1 : (1 / 4000000 : ℝ) ≤ ZeroFreeBridge.dlvpRateC / Real.log (560037 / 2)`.
    - It uses log T1 ≤ 13, since 2.7^13 = 405,255 ≥ 280018.5.
    - Then (1/4000000)·13 = 3.25e-6 ≤ 9/1369088 = 6.57e-6 ≤ dlvpRateC (`dlvpRateC_lower`).
    - The proof is the h11000 one (:97-109) with 10 → 13.
  - `theorem segment_of_box (box : BoxCert (1/4000000) (3999999/4000000) 11004 (560037/2)) : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → (11004 : ℝ) ≤ ρ.im → ρ.im ≤ 560037 / 2 → ρ.re = 1 / 2`.
    It uses `AllZerosUpToHeight.all_nontrivial_zeros_in_segment_on_line` (AllZerosUpToHeight.lean:176) with a one-band partition
    `bnd`, `hB : 100 ≤ 560037/2` and `HeightFloor.height_floor (560037/2)`, mirroring :112-130.
- **Pred:** 30 s (PROJECTION). The h11000 band module was part of 67 s for 5 glue modules (READBACK:247); here the GamD at T1
  has 35/36-term log series. The limit is 90 s.

**Expected-fail controls** (`Ctl280K/`, copies of `Parts.lean` with ONE change each):

| Control | Change | Expected error |
|---|---|---|
| `S45_Band_nm1` | n = 421175 in `band` and `chk` | `Tactic `decide` proved that the proposition (validBS … 421175 E && k6sideB G0 G1 E) = true is false`. The upper pin fails: ph/2π = 421176.403 > 421176·3.141592/π ≈ 421175.913. |
| `S45_Band_np1` | n = 421177 | the same decide is false. The lower pin fails: pl/2π = 421175.753 < 421176·3.141593/π ≈ 421176.046. |
| `S45_Band_ballq` | radius² = half-height² + 2 (q = 289475204873/16) | the decide is false: `9/4 + (cim - t0)² < q` fails |
| `S45_Band_pin314` | `Arb4.validB` (the 3.14 pins) in place of `H11K.validBS` | the decide is false: the 3.14 pins cap a band at ~700 zeros (H11K_Turing.lean:3-6) |
| `S45_Band_G1wrong` | G1 with `T := Q.frac 560039 2` (T1 + 1), the other fields unchanged | the `k6side_of_B … hT1` proof `(Q.cv_frac 560037 2).symm` fails: `error: type mismatch` (expected `band.T1 = G1.T.val`). Mirrors h11000's "wrong-height Gamma certificate". |
| `S45_Band_G0wrong` | G0 with `T := Q.ofNat 11005` | `error: type mismatch` in `hT0` |

**Line level.** `Ctl280K.TopNm1` and `TopNp1` (Stage 1, bb 9db3bb8c) already show that the count 421176 is bound. Their
counterparts here (`nm1` and `np1` above) show that the *band* rejects n ± 1 independently of the line.

### 2.3 Module `H280K.Band.Box` (the link)

- **File:** `H280K/Band/Box.lean`.
- **Imports:**
  - `H280K.Band.Parts`;
  - `H280K.Line.Top`;
  - `H280K.Edge.T560037_2` (G4);
  - `H280K.Slab.U560037_2` (G4);
  - `H280K.Slab.L11004` (§1);
  - `H11K_Edge_T11004` (granted).
- **Content:** `theorem box : BoxCert (1/4000000) (3999999/4000000) 11004 (560037/2) := Parts.box_of_parts H280K.Line.Top.hLine H11K.Slab.S_L11004_clear H11K.Slab.S_U560037_2_clear H11K.Edge.E_T560037_2_hAH H11K.Edge.E_T11004_hAH`.
  - The edge theorems' types use `E.Lo.val` and `E.Hi.val`. These are defeq to the literals in `Parts` by δ-unfolding, which G4's
    `T1Guard.lean` showed with `exact`.
  - `Top.hLine`'s type is `band.LineHyp` up to defeq: the same literals 11004, 560037/2 and 421176 (Top.lean, H11K_Line.lean:54
    shape).
- **Pred:** 6 s (import mmap ~2 s, measured for Top: 2.12 s). The limit is the 30 s floor.

**Expected-fail controls:**

| Control | Change | Expected error |
|---|---|---|
| `S45_Box_SlabSwap` | pass `H11K.Slab.S_U11004_clear` (above 11004) as `hs0` | `type mismatch: SlabClear 11004 (11004 + 3 / 1000)` against the expected `SlabClear (11004 - 3 / 1000) 11004` |
| `S45_Box_EdgeHi` | a `Parts` copy (`S45_PartsHi`) whose E.H2 and `box_of_parts`' hH1 bound are lowered by 1/10, then fed `E_T560037_2_hAH` | `type mismatch` on hH1. The certified enclosure is not the claimed one; mirrors h11000 "edge Hi lowered 1/10". |
| `S45_Box_LineShort` | pass `H280K.Line.G00.zeros.hLine` (its own interval and count) as hL | `type mismatch` on hL |

**Bit-level.** The certificate controls for the edge and slab chains are G0's M1-M8 (G0_G4.md §2). This stage makes no new
certificate modules except L11004 (§1).

### 2.4 The read-back numerics that bb still owes, folded into the run (untrusted, Python, < 5 CPU-min)

`STAGE45/readback_numerics.py`, run after the builds. It is independent of every emitter: mpmath plus python-flint.
- the gaps either side of T1 (G2: 0.521 and 0.533);
- the edge's argument change at T1 (G0 X1: −1.244403 ∈ [−1.273396, −1.208728]);
- the slab minima of |ζ| on a grid over [11004 − 0.003, 11004] and [T1, T1 + 0.003];
- the signs of `mpmath.siegelz` at the samples of 50 random chunks;
- the 10 smallest-margin pairs (G2 hardest table).

## 3. Stage 5: the compose modules, the capstone, AxiomGuard and the controls

### 3.1 `H280K.Band.Segment`

- **Imports:** `H280K.Band.Box`.
- **Content:** `theorem segment_11004_T1 : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → (11004 : ℝ) ≤ ρ.im → ρ.im ≤ 560037 / 2 → ρ.re = 1 / 2 := Parts.segment_of_box Box.box`.
- **Pred:** 6 s.

### 3.2 `H11K_Compose_h11000`

**Status on main.** It is not on origin/main as last fetched (af4fde897): `ls-tree` shows only `Arb4_Compose_h8000` and the
H11K_* files. At run time, a refs-only fetch and `ls-tree` re-check this. If main has it by then, it is used as is and this module
is not written.

- **File:** `H11K_Compose_h11000.lean` (top level, its own lean_lib for the eventual PR).
- **Imports:** `Arb4_Compose_h8000`, `BandGlue`, `AllZerosUpToHeight`, `HeightFloor`. Statements and glue only: no `Arb4_h<H>`,
  `Arb4_H<H>{Edges,Slabs,Lines}_*`, `H11K_h11000`, `H11K_Line`, `H11K_Edge_*` or `H11K_Slab_*`.
- **Content:**
  - `haC_11004`, copied from H11K_h11000.lean:97-109.
  - `segment_8000_11004_of_box (box : BoxCert (1/4000000) (3999999/4000000) 8000 11004)`, the proof of :120-130 with `box` as a
    binder.
  - **`theorem ladder_h11004_of_parts (b1000 : AllZeros_h1000.BandHyp) … (b8000 : AllZeros_h8000.BandHyp) (box : BoxCert (1/4000000) (3999999/4000000) 8000 11004) : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 11004 → ρ.re = 1 / 2`**
    `:= height_chain 8000 11004 (Arb4_Compose_h8000.ladder_h8000_of_bands b1000 … b8000) (segment_8000_11004_of_box box)`.
- **Its parts** for the judge are the 8 existing `Arb4_h<H>.hbands` plus `H11K_h11000.box`.
- **Pred:** 8 s.

**Expected-fail controls:**

| Control | Change | Expected result |
|---|---|---|
| `S45_C11_Height` | the statement claims `ρ.im ≤ 11005` | `error: type mismatch`: `height_chain 8000 11004 …` has type `… ρ.im ≤ 11004 …` |
| `S45_C11_Forbidden` | adds `import H11K_h11000` | It BUILDS. Its closure, scanned by `STAGE45/closure_scan.py`, must be **FLAGGED** for `H11K_h11000` and `Arb4_h8000`. This is a check of the scan, not of Lean. |

### 3.3 `H11K_Compose_h280000`

- **File:** `H11K_Compose_h280000.lean`.
- **Imports:** `H11K_Compose_h11000`, `H280K.Band.Parts`. No certificate module.
- **Content:**
  - **`theorem ladder_h280000_of_parts (b1000 … b8000) (box8000 : BoxCert (1/4000000) (3999999/4000000) 8000 11004) (hL : H280K.Band.Parts.band.LineHyp) (hs0 : SlabClear ((11004:ℝ) - 3/1000) 11004) (hs1 : SlabClear (560037/2) (560037/2 + 3/1000)) (hH1 : …T1 edge interval…) (hH0 : …11004 edge interval…) : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 280000 → ρ.re = 1 / 2`**.
    It is proved by `height_chain 11004 (560037/2) (ladder_h11004_of_parts … box8000) (Parts.segment_of_box (Parts.box_of_parts hL hs0 hs1 hH1 hH0))`,
    then `≤ 280000 ≤ T1` by `linarith`.
  - **`ladder_h280000_of_groups`**, the same with `hL` replaced by the 45 group statements `H280K.Line.G<k>.zeros`' TYPES
    (`BandZeros a_k b_k K_k` with literal endpoints). Inside, they are glued exactly as Top.lean:60-105, which is pure
    `BandZeros.glue`/`mono` with no certificate.
    - So the judge's parts are the 45 groups (32 chunks each; one ≈ 32 × 25 s to build, which suits the 300-min runner job)
      instead of one 1,423-chunk closure (PLAN §3).
    - The text comes from `make_stage45.py` reading each `Group_G<k>.lean`'s `theorem zeros :` line. The script asserts the
      literals against GLUE_MANIFEST.md5 and windows.tsv.
- **Its parts:**
  - 8 `hbands`;
  - `H11K_h11000.box`;
  - `Top.hLine`, or the 45 `G<k>.zeros`;
  - `S_L11004_clear`, `S_U560037_2_clear`;
  - `E_T560037_2_hAH`, `E_T11004_hAH`.
- **Pred:** 10 s.

**Expected-fail controls:**

| Control | Change | Expected error |
|---|---|---|
| `S45_C28_GroupGap` | the binders of G05 and G06 are given with G06's lower endpoint moved to the next chunk's (a gap) | `type mismatch` at the `.glue` of G05/G06. Contiguity is a kernel type check (bb 9db3bb8c). |
| `S45_C28_Height` | the statement claims `ρ.im ≤ 280019` | `linarith failed`: 280019 > T1 = 280018.5 |
| `S45_C28_Forbidden` | adds `import H280K.Line.Top` | It builds. `closure_scan.py` must FLAG `H280K.Line.*` and `RS5_Band_*`. |

### 3.4 The capstone `H280K_h280000`

- **File:** `H280K_h280000.lean`, top level.
- **Imports:** `H11K_h11000` (granted), `H280K.Band.Segment`.
- **Content:**
  - `all_nontrivial_zeros_up_to_height_280018_5 : ∀ ρ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 560037 / 2 → ρ.re = 1 / 2`
    `:= AllZerosUpToHeight.height_chain 11004 (560037 / 2) H11K_h11000.all_nontrivial_zeros_up_to_height_11004 H280K.Band.Segment.segment_11004_T1`.
  - **`all_nontrivial_zeros_up_to_height_280000 : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 280000 → ρ.re = 1 / 2`**
    `:= fun ρ hz h0 h1 => …_280018_5 ρ hz h0 (by linarith)`.
    - The declaration is byte-identical, up to `:=`, to `Statements/AND_ladder_h280000.lean:11-12` (md5 e39e1bed), as the grant
      gate's `statement_matches` requires (READBACK:68).
- **Pred:** 6 s.

**Expected-fail controls:**

| Control | Change | Expected error |
|---|---|---|
| `S45_Cap_280019` | the restatement at height 280019 | `linarith failed` |
| `S45_Cap_n` | `segment_11004_T1` replaced by a version that cites a `BoxCert 11004 280000` from a band with T1 = 280000, i.e. a band whose top is not at the edge | `type mismatch` (the box is 11004 → 560037/2) |
| `S45_Cap_Sorry` | `segment_11004_T1` proved by `sorry` | It builds with `warning: declaration uses 'sorry'`. The AxiomGuard copy (`S45_Guard_Sorry`) must show `sorryAx`. |

### 3.5 Compositional cross-check (in the AxiomGuard, no new theorem)

```lean
example : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 280000 → ρ.re = 1 / 2 :=
  H11K_Compose_h280000.ladder_h280000_of_parts Arb4_h1000.hbands Arb4_h2000.hbands … Arb4_h8000.hbands H11K_h11000.box
    H280K.Line.Top.hLine H11K.Slab.S_L11004_clear H11K.Slab.S_U560037_2_clear H11K.Edge.E_T560037_2_hAH H11K.Edge.E_T11004_hAH
```

Together with the `_of_groups` instance (the 45 `G<k>.zeros`), this checks that the implication's binders are exactly the parts'
statements, as the judge's verdict needs (heavy workflow yml :25-33).

### 3.6 `H280K_AxiomGuard`

- **Imports:** `H280K_h280000`, `H11K_Compose_h280000`, `H11K_Compose_h11000`, `H280K.Band.Box`, `H280K.Slab.L11004`, and the
  8 `Arb4_h<H>` (for the §3.5 example).
- **Prints `#print axioms` of:**
  - both capstone theorems;
  - `segment_11004_T1`, `Box.box`, `Parts.box_of_parts`, `Parts.chk`, `Parts.segment_of_box`;
  - `ladder_h280000_of_parts`, `_of_groups`, `ladder_h11004_of_parts`;
  - `S_L11004_clear`.
- **Also checks:**
  - **A pure-Mathlib restatement** `example : ∀ ρ : ℂ, _root_.riemannZeta ρ = 0 → 0 < Complex.im ρ → Complex.im ρ ≤ 280000 → Complex.re ρ = 1 / 2 := H280K_h280000.all_nontrivial_zeros_up_to_height_280000`,
    as READBACK:106 did for h11000.
  - `example : H280K.Band.Parts.G0 = H11K_h11000.G_T11004 := rfl`.
  - The §3.5 examples.
- **Expected output:** every line is `[propext, Classical.choice, Quot.sound]`.
- **Pred:** 10 s.

### 3.7 The closure scan (untrusted Python, no Lean)

`STAGE45/closure_scan.py` walks the `import` graph from the sources.
- It asserts that `H11K_Compose_h11000` and `H11K_Compose_h280000` reach NO module matching
  `^(Arb4_(h[0-9]+|H[0-9]+(Edges|Slabs|Lines)_[0-9]+)|RS5_Band_.*|H11K_(Line|h11000|Edge_.*|Slab_.*)|H280K\.(Line|Edge|Slab)\..*|H280K\.Band\.(Box|Segment))$`.
  This is the h8000 regex (AND_ladder_h8000_kernel.toml:40) extended to this campaign.
- It asserts that the capstone DOES reach them.
- It must FLAG `S45_C11_Forbidden` and `S45_C28_Forbidden`.
- It prints the closure sizes.

## 4. The run (after bb's OK, relayed verbatim)

**Logged first.** `STAGE45/RUN_LOG.md` records:
- the md5 of `make_stage45.py`, `make_ctl45.py`, `closure_scan.py`, `readback_numerics.py`, `stage45.sh` and `pred45.tsv`;
- the full command listing.

The lead gets those md5s before any step.

| Step | What | Modules | PRED (PROJECTION) | Driver |
|---|---|---|---|---|
| 0 | Refs-only fetch, then re-check that `H11K_Compose_h11000` is absent on main (§3.2) | – | – | git |
| 1 | `emit_slab_chunked.py L 11004 3/1000 H280K.Slab.L11004 --seg 10000 --layout single`, with `EDGE_OUT=STAGE45`, then a copy into the island | 1 | 12 | Python |
| 2 | `make_stage45.py`: re-asserts plan_band.out, then writes Parts/Box/Segment/Compose×2/capstone/AxiomGuard into the island and their PRED rows | 8 | 6–30 | Python |
| 3 | Build, in dependency order: L11004 → Parts → Box → Segment → H11K_Compose_h11000 → H11K_Compose_h280000 → H280K_h280000 → H280K_AxiomGuard | 8 | ≈ 108 s in total | bmany2, P ≤ 4, no KEEP_GOING |
| 4 | `make_ctl45.py` writes the controls in §1–§3 (copies with one change), then they are built | 21 | as their base module | bmany2, KEEP_GOING=1, separate log |
| 5 | `closure_scan.py`, then `readback_numerics.py` | – | – | Python |
| 6 | Report to bb | – | – | – |

- **Cost (PROJECTION):** < 0.2 CPU-h for Lean and < 0.1 CPU-h for Python.
- **RAM:** ≤ 6 GB per process (Top imports at 5.4 GB, measured), so 4 slots need ~24 GB.
- **Disk:** < 20 MB new.
- **The watchdog** applies the 30 s floor to every one of these.

**The controls list: 21 modules (20 controls plus the helper `S45_PartsHi`):**
- `S45_SlabL_Stretch`, `S45_SlabL_Bit`;
- `S45_Band_nm1`, `S45_Band_np1`, `S45_Band_ballq`, `S45_Band_pin314`, `S45_Band_G1wrong`, `S45_Band_G0wrong`;
- `S45_PartsHi` (the helper) and `S45_Box_EdgeHi`, `S45_Box_SlabSwap`, `S45_Box_LineShort`;
- `S45_C11_Height`, `S45_C11_Forbidden`;
- `S45_C28_GroupGap`, `S45_C28_Height`, `S45_C28_Forbidden`;
- `S45_Cap_280019`, `S45_Cap_n`, `S45_Cap_Sorry`, plus `S45_Guard_Sorry`.

**Expected outcomes:**
- **Rejected** (rc 1, with the stated error class): every control except `_Forbidden`, `S45_Cap_Sorry` and `S45_Guard_Sorry`.
- **Built:** `S45_PartsHi` (it is valid by itself; only its use in `S45_Box_EdgeHi` must fail).
- **Built but flagged:** `_Forbidden` (by the scan), and `S45_Cap_Sorry` / `S45_Guard_Sorry` (by `sorryAx`).

**Lakefile, for the eventual PR only** (L-3.7, bb's glob nit): add `H280K.Band.+` to the globs, and one-root libs
`H11K_Compose_h11000`, `H11K_Compose_h280000`, `H280K_h280000` and `H280K_AxiomGuard`. Never `H280K.+`. The local builds do not
need lake.

## 5. Points for bb's check

1. **The G4 edge was built at SEG 20000**, plus one piece re-split at 10000 (G0_G4.md §3–4), before L-3.1 bound SEG ≤ 10000 for
   *later* emissions. The lead's instruction reuses it as is. It is a valid kernel certificate (standard axioms; X1 inside the
   enclosure). Re-emitting it at SEG 10000 would cost ~1.1 CPU-h (COSTING addendum ac63134c), if bb prefers.
2. **G0 is reused by value, not imported** (§2.2), so that the compose closure stays clean. The `rfl` against
   `H11K_h11000.G_T11004` is in the AxiomGuard.
3. **δ0 = 3/1000 for the new lower slab**, against h11000's 30989/500000. Any δ0 ≥ 1.49e-5 satisfies CapGeom for this tall band;
   3/1000 matches the G4 upper slab.
4. **`ladder_h280000_of_groups`** is new. It makes the 45 groups the judge's line parts. It is optional for the local build and
   needed for a feasible heavy-judge split (PLAN §3).
5. **The pin slack of 3.20 rad on the upper side** is the smaller one. The edge enclosures add (H2 − L2) + (H3 − L3) = 0.0647 +
   0.0343 rad of width, so the bracket is far from binding.

conjecture1_proved = False.
