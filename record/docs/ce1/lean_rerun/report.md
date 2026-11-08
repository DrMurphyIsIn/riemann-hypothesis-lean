# CE-1/LR: local Lean re-run of the three theorems behind the CE-1 certificate

Date: 2026-10-19 (run 17:34:09 to 17:41:18 local). Track CE-1/LR. AI work; conjecture1_proved = False.
Nothing here bears on the Riemann Hypothesis: the three theorems are a finite-height Riemann-Siegel
remainder inequality and two functional-equation reflection lemmas.

Result in one line: all three theorems rebuild locally from source and `#print axioms` gives exactly
`[propext, Classical.choice, Quot.sound]` for each. No `sorryAx`, no `Lean.ofReduceBool`, no new axiom.
Source statements match CE1_MEMO.md section 2.1 (rs_Z_C0') and section 1.1 (the two reflections) up to
one wording imprecision in the memo, noted in section 7 below.

## 1. Commit

Worktree: `[Arda checkout]` (read-only, detached).

```
HEAD = 5b8eea03df1cec310b4c65f49394c4e66ab09be0
git merge-base --is-ancestor d612435cb HEAD   -> exit 0 (ANCESTOR_OK)
d612435cb = d612435cba4f2ff5a44262e4459312de923b793f  2026-10-16 13:53:38 -0400
            Merge pull request #751 from DrMurphyIsIn/lean/rs-c0-sharper
```

`git status --short` in the worktree is empty before and after the run (no tracked file touched; the
only new content is the gitignored `.lake/` build output of the two Lake projects).

## 2. Toolchain

From `lean --version` / `lake --version` run inside each project directory (elan selects the toolchain
from the project's `lean-toolchain` file), each through the leanlock prefix (`toolchain.log`):

| project | lean-toolchain file | `lean --version` | `lake --version` |
|---|---|---|---|
| telperion/examples/zeta_reflection/lean | `leanprover/lean4:v4.32.0` | `Lean (version 4.32.0, arm64-apple-darwin24.6.0, commit 8c9756b28d64dab099da31a4c09229a9e6a2ef35, Release)` | `Lake version 5.0.0-src+8c9756b (Lean version 4.32.0)` |
| telperion/examples/dbn/lean | `leanprover/lean4:v4.34.0-rc1` | `Lean (version 4.34.0-rc1, arm64-apple-darwin24.6.0, commit 3447a668783dbce1a8fdb97101dd067687b2b418, Release)` | `Lake version 5.0.0-src+3447a66 (Lean version 4.34.0-rc1)` |

Mathlib pins (from each `lake-manifest.json`): zeta_reflection -> mathlib `81a5d257c8e4` (tag v4.32.0);
dbn -> mathlib `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`. Both were supplied by `lake exe cache get`
from the local `[local path]` store ("No files to download"; 8451 resp. 8690 already-cached files
decompressed), so no Mathlib module was compiled locally; only the island modules were.

## 3. Exact commands

Driver: `ce1/lean_rerun/run.sh` (md5 cd25efe658dad33c4762b58121138743). Every Lean/Lake command
was run as `ARDA_LEAN_SLOTS=1 leanlock <cmd>` from the project directory shown.
Per-step stdout+stderr is in `<step>.log`, exit code in `<step>.rc`; `steps.log` is the timeline.

```
# cwd = telperion/examples/zeta_reflection/lean
ARDA_LEAN_SLOTS=1 leanlock lake exe cache get                                  # zr_cache_get  RC=0  17:34:09 -> 17:36:48
ARDA_LEAN_SLOTS=1 leanlock lake build RS_BridgeSharp RS_AxiomGuardSharp         # zr_build      RC=0  17:36:48 -> 17:38:24
ARDA_LEAN_SLOTS=1 leanlock lake env lean RS_AxiomGuardSharp.lean                # zr_guard      RC=0  17:38:24 -> 17:38:30
ARDA_LEAN_SLOTS=1 leanlock lake env lean ce1/lean_rerun/ZR_scratch.lean   # zr_scratch  RC=0  17:38:30 -> 17:38:35

# cwd = telperion/examples/dbn/lean
ARDA_LEAN_SLOTS=1 leanlock lake exe cache get                                  # dbn_cache_get RC=0  17:38:35 -> 17:40:59
ARDA_LEAN_SLOTS=1 leanlock lake build M6gapZetaZeroConfinement M6gapDlvpZetaSymmetry   # dbn_build RC=0  17:40:59 -> 17:41:12
ARDA_LEAN_SLOTS=1 leanlock lake env lean ce1/lean_rerun/DBN_scratch.lean  # dbn_scratch RC=0  17:41:12 -> 17:41:18

# toolchain capture (afterwards, same prefix, same cwds)
ARDA_LEAN_SLOTS=1 leanlock lean --version
ARDA_LEAN_SLOTS=1 leanlock lake --version
```

Scratch files (outside the repository):

`ZR_scratch.lean` (md5 2b08f99b84dab68cee5a3da752324068):
```lean
import RS_BridgeSharp
#print axioms RSInt.rs_Z_C0'
#check @RSInt.rs_Z_C0'
```

`DBN_scratch.lean` (md5 b32ed230ff74a15a46b6b883c4a10df5):
```lean
import M6gapZetaZeroConfinement
import M6gapDlvpZetaSymmetry
#print axioms M6gap.ZetaZeroConfinement.zeta_zero_reflect
#print axioms M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero
#check @M6gap.ZetaZeroConfinement.zeta_zero_reflect
#check @M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero
```

Scope note. For zeta_reflection the repository's own guard module `RS_AxiomGuardSharp` was built AND run
with `lake env lean` (all 71 of its `#print axioms` lines were checked, see section 5). For dbn the
repository guard `AxiomGuardDBN.lean` imports every module of the island (dozens of modules, ~15 GB of
build in sibling worktrees), so per the task's "only the modules needed" rule it was NOT run; the two
needed modules (each `import Mathlib` only) were built and queried from `DBN_scratch.lean` instead.
`AxiomGuardDBN.lean` lines 810 and 818 were confirmed to be exactly the two `#print axioms` lines quoted
in section 5 (the scratch file issues the same two commands).

## 4. Build success lines

zeta_reflection (`zr_build.log`, md5 e1c490dbc604064c860e90126158ed3e), the island modules compiled
(everything before them in the 8680-job graph was Mathlib / dependency oleans from the cache):
```
✔ [8657/8680] Built ArctanTaylor (4.3s)
✔ [8658/8680] Built LambdaLineReal (5.6s)
✔ [8659/8680] Built RS_Strip (6.4s)
⚠ [8660/8680] Built ThetaValue (2.5s)
⚠ [8661/8680] Built DlvpTheta (7.2s)
✔ [8662/8680] Built ThetaConverge (3.8s)
✔ [8663/8680] Built RS_Kernel (6.7s)
✔ [8664/8680] Built XiLineZeros (10s)
✔ [8665/8680] Built RS_Mellin (6.5s)
✔ [8666/8680] Built ZeroSignDecomp_t14 (3.9s)
✔ [8667/8680] Built RSTheta (9.2s)
✔ [8668/8680] Built RS_Fold (4.6s)
✔ [8669/8680] Built RS_Entire (4.9s)
✔ [8670/8680] Built RS_B2 (5.2s)
ℹ [8671/8680] Built RS_C0 (6.6s)
✔ [8672/8680] Built RS_B3 (5.6s)
⚠ [8673/8680] Built RS_B3Bound (13s)
✔ [8674/8680] Built RS_Bridge (5.1s)
✔ [8675/8680] Built RSSeam_B3Bound (12s)
✔ [8676/8680] Built RS_B3Sharp (10s)
✔ [8677/8680] Built RS_BridgeSharp (4.8s)
ℹ [8679/8680] Built RS_AxiomGuardSharp (3.9s)
Build completed successfully (8680 jobs).
```

dbn (`dbn_build.log`, md5 303ea4557e296e04394b498a30bda35d):
```
⚠ [8707/8710] Built M6gapZetaZeroConfinement (9.4s)
✔ [8709/8710] Built M6gapDlvpZetaSymmetry (9.5s)
Build completed successfully (8710 jobs).
```

The `⚠` markers are linter warnings only (no errors): `push_neg` deprecation in
M6gapZetaZeroConfinement.lean:62,67,96 and ThetaValue.lean:81,85; unused-variable / `<;>` style /
no-op `push_cast` in DlvpTheta.lean:111,357,589; `<;>` style in RS_B3Bound.lean:187. The `ℹ` markers are
the `#print axioms` info messages emitted by RS_C0 and RS_AxiomGuardSharp during the build.

## 5. Verbatim `#print axioms` output

From `zr_guard.log` (the repository guard, 71 lines, md5 4f5bbee220e38a301993691f522de3a7), line 68:
```
'RSInt.rs_Z_C0'' depends on axioms: [propext, Classical.choice, Quot.sound]
```
Census of the whole guard output: 71 "depends on axioms" lines, all 71 exactly
`[propext, Classical.choice, Quot.sound]`; `grep -ci 'sorryAx\|ofReduceBool'` = 0.

From `zr_scratch.log` (md5 74e5ef6bf761ea023bd460985a9ebc28), line 1 (identical):
```
'RSInt.rs_Z_C0'' depends on axioms: [propext, Classical.choice, Quot.sound]
```

From `dbn_scratch.log` (md5 d8c0108c1c0838666a21b5cdef68677f), lines 1-2:
```
'M6gap.ZetaZeroConfinement.zeta_zero_reflect' depends on axioms: [propext, Classical.choice, Quot.sound]
'M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Repository guard anchors confirmed at HEAD:
`telperion/examples/zeta_reflection/lean/RS_AxiomGuardSharp.lean:87` = `#print axioms RSInt.rs_Z_C0'`;
`telperion/examples/dbn/lean/AxiomGuardDBN.lean:810` = `#print axioms M6gap.ZetaZeroConfinement.zeta_zero_reflect`;
`telperion/examples/dbn/lean/AxiomGuardDBN.lean:818` = `#print axioms M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero`.

## 6. Statements as found in source

### 6.1 `RSInt.rs_Z_C0'` -- telperion/examples/zeta_reflection/lean/RS_BridgeSharp.lean:83-92

```lean
theorem rs_Z_C0' {t : ℝ} (ht : 4250 ≤ t) (hp : 0 < rsFrac t)
    (hcos : Real.cos (2 * π * rsFrac t) ≠ 0) :
    ∃ M φ : ℝ, 0 < M ∧ Gammaℝ ((1 / 2 : ℂ) + t * I) = (M : ℂ) * cexp (I * φ) ∧
      |φ - rsThetaMain t| ≤ 1 / t ∧
      |(completedRiemannZeta ((1 / 2 : ℂ) + t * I)).re / M -
          (2 * ∑ n ∈ Finset.Icc 1 (rsNn t), (n : ℝ) ^ (-(1 / 2 : ℝ)) * Real.cos (φ - t * Real.log n) +
            (-1 : ℝ) ^ (rsNn t + 1) * (t / (2 * π)) ^ (-(1 / 4 : ℝ)) * rsPsi (rsFrac t))| ≤
        3 / 5 * t ^ (-(3 / 4 : ℝ)) :=
  rs_Z_of_remainder (by linarith) fun _ hφ => rs_remainder_C0' ht hp hcos hφ
```
The elaborated `#check` output in `zr_scratch.log` lines 2-13 agrees with the above term for term.

### 6.2 `M6gap.ZetaZeroConfinement.zeta_zero_reflect` -- telperion/examples/dbn/lean/M6gapZetaZeroConfinement.lean:44-45

```lean
theorem zeta_zero_reflect {ρ : ℂ} (him : ρ.im ≠ 0) (hzero : riemannZeta ρ = 0) :
    riemannZeta (1 - ρ) = 0 := by
```
`#check`: `∀ {ρ : ℂ}, ρ.im ≠ 0 → riemannZeta ρ = 0 → riemannZeta (1 - ρ) = 0`.

### 6.3 `M6gap.ZeroFreeBridge.riemannZeta_reflect_line_eq_zero` -- telperion/examples/dbn/lean/M6gapDlvpZetaSymmetry.lean:103-104

```lean
theorem riemannZeta_reflect_line_eq_zero {ρ : ℂ} (h0 : 0 < ρ.re) (h1 : ρ.re < 1)
    (hz : riemannZeta ρ = 0) : riemannZeta (1 - (starRingEnd ℂ) ρ) = 0 := by
```
`#check`: `∀ {ρ : ℂ}, 0 < ρ.re → ρ.re < 1 → riemannZeta ρ = 0 → riemannZeta (1 - (starRingEnd ℂ) ρ) = 0`.

Supporting lemmas in the same file, for section 7: `riemannZeta_one_sub_eq_zero` (line 30: `0 < ρ.re →
ρ.re < 1 → riemannZeta ρ = 0 → riemannZeta (1 - ρ) = 0`) and `riemannZeta_conj_eq_zero` (line 59:
`riemannZeta ρ = 0 → riemannZeta ((starRingEnd ℂ) ρ) = 0`, no hypothesis on ρ).

## 7. Comparison with CE1_MEMO.md (relay 2026-10-19, ce1_text/CE1_MEMO.md)

### 7.1 Section 2.1, item 1 (`rs_Z_C0'`) -- MATCHES

Memo: "For t ≥ 4250, 0 < p and cos 2πp ≠ 0, with Γℝ(1/2+it) = M e^{iφ}, |φ − θ_main| ≤ 1/t:
|Re Λ(1/2+it)/M − (2 Σ n^{−1/2} cos(φ − t log n) + (−1)^{N+1}(t/2π)^{−1/4} Ψ(p))| ≤ (3/5) t^{−3/4}",
cited at RS_BridgeSharp.lean:83 and RS_AxiomGuardSharp.lean:87.

Source agrees: hypotheses `4250 ≤ t`, `0 < rsFrac t`, `cos(2π rsFrac t) ≠ 0`; conclusion existential in
`M φ` with `0 < M`, `Gammaℝ(1/2 + it) = M e^{iφ}`, `|φ − rsThetaMain t| ≤ 1/t`, and the displayed
inequality with sum over `n ∈ Icc 1 (rsNn t)`, sign `(−1)^(rsNn t + 1)`, factor `(t/2π)^(−1/4) rsPsi(rsFrac t)`,
margin `3/5 t^(−3/4)`. Line numbers 83 and 87 are correct at HEAD. The memo's p, N, Ψ, θ_main are
`rsFrac t`, `rsNn t`, `rsPsi`, `rsThetaMain t`. The memo does not state `0 < M`, which the theorem also
gives (harmless: it only strengthens the theorem). The memo's "Re Λ/M is Hardy's Z(t) exactly" is the
memo's gloss, not part of the theorem; the theorem speaks only of `(completedRiemannZeta (1/2+it)).re / M`.

### 7.2 Section 1.1, row "reflection β ↦ 1 − β" -- MATCHES with one wording imprecision

Memo row: "ζ(ρ) = 0, Im ρ ≠ 0 ⇒ ζ(1 − ρ) = 0; and ζ(ρ̄) = 0", citing `zeta_zero_reflect` and
`riemannZeta_reflect_line_eq_zero` (AxiomGuardDBN anchors 810, 818); next row "γ < 0: by conjugation,
same lemma file (`riemannZeta_conj_eq_zero`)".

- `zeta_zero_reflect` is exactly the first clause (hypothesis `ρ.im ≠ 0`, conclusion `ζ(1 − ρ) = 0`). Match.
- `riemannZeta_reflect_line_eq_zero` does NOT state "ζ(ρ̄) = 0". It states ζ(1 − ρ̄) = 0 (the Im-preserving
  reflection across Re = 1/2), under the hypotheses 0 < Re ρ < 1 (not Im ρ ≠ 0). The bare conjugation
  ζ(ρ̄) = 0 is `riemannZeta_conj_eq_zero` (line 59, no hypothesis), which the memo's next row cites
  correctly. So the memo's row attaches the conclusion of one lemma to the name of another; the
  mathematics the memo uses (the four points β ± iγ, 1 − β ± iγ are all zeros, for a strip zero with
  γ ≠ 0) is fully covered by the three lemmas together, and every strip zero satisfies 0 < β < 1, so the
  extra hypothesis costs nothing in B. Suggested correction to the memo row: "ζ(ρ) = 0, Im ρ ≠ 0 ⇒
  ζ(1 − ρ) = 0 (`zeta_zero_reflect`); ζ(ρ) = 0, 0 < Re ρ < 1 ⇒ ζ(1 − ρ̄) = 0
  (`riemannZeta_reflect_line_eq_zero`)". Anchors 810 and 818 are correct at HEAD.

No other discrepancy found. Nothing in the memo's labels needs changing: both rows remain PROVED
(kernel-checked), now also re-run locally.

## 8. Caveats for the reviewer

- This session ran as uid root (`id -un` = root) with HOME=/Users/[owner]. Files written by the run
  (`ce1/lean_rerun/*`, the new `.lake/` trees under the two project directories in
  `[Arda checkout]`, and any new entries in `[local path]`) are therefore root-owned. The
  worktree's tracked files were not modified.
- Disk: 72 GB free before, 56 GB free after (the two `.lake` trees).
- `lake exe cache get` reported "No files to download" for both projects: the Mathlib oleans came from
  the local `[local path]` store, which is the same store the sibling worktrees have used. They were
  not recompiled here; the island modules listed in section 4 were.
- The dbn repository guard `AxiomGuardDBN.lean` as a whole was not re-run (see scope note, section 3).

## 9. Files in ce1/lean_rerun (md5)

```
525136c1a57710881cd72c3d3df952f0  steps.log
75e70d36191123f6d4d87a74386ab0b3  zr_cache_get.log
e1c490dbc604064c860e90126158ed3e  zr_build.log
4f5bbee220e38a301993691f522de3a7  zr_guard.log
74e5ef6bf761ea023bd460985a9ebc28  zr_scratch.log
368271ff7e148d833f7b3c1d3918676d  dbn_cache_get.log
303ea4557e296e04394b498a30bda35d  dbn_build.log
d8c0108c1c0838666a21b5cdef68677f  dbn_scratch.log
b8160f6dba8dc8b591903426d082b81c  toolchain.log
cd25efe658dad33c4762b58121138743  run.sh
2b08f99b84dab68cee5a3da752324068  ZR_scratch.lean
b32ed230ff74a15a46b6b883c4a10df5  DBN_scratch.lean
```
