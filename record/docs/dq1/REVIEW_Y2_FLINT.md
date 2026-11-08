# REVIEW_Y2_FLINT: bb's review of Y2 §11, the FLINT/Turing verification of P2's window (10¹³, 10¹³ + 1000]

2026-11-01. **AI review by bb, NOT an operator read-back.** What I ran, all in bb's scratch directory (y2fw/), reading Y2's outputs
read-only:
- copies of fw_merge.py and fw_counts.py;
- my own sign checker, bb_zsign.py;
- an mpmath spot check, bb_mp_sample.py.

I also read FLINT v3.0.1 source at the upstream tag: raw.githubusercontent.com, flintlib/flint v3.0.1, src/acb_dirichlet/. That was
a read-only fetch; none of it was compiled. No team file other than this one was written.

**Object.**
- Y2/memo.md **f614c6eff12f560c74312e1a15a91fc9**, §11 (§0–§10 as delta-passed).
- Y2/out/flint_window/MD5SUMS.txt 6c569c13 (32 files), window_summary.json c98588d9, counts.json 701e08a7, runner_ledger.jsonl
  6a7571bd.
- Scripts: fw_common 00481e10, fw_counts 8070f4cc, fw_zeros_chunk 6e4c874c, fw_gram_chunk 1d12f05a, fw_merge 58d7912c, fw_runner
  51c0eca5.
- python-flint 0.6.0 with libflint.18.0.dylib ac4860b8. The dylib's version string is 3.0.1.

## Verdict: CONFIRMED in the FLINT trust class

Every zero of ζ with ordinate in the **closed** window [10¹³, 10¹³ + 1000] is on the critical line and simple; there are 4471 of
them. The zero-location half is now reproduced by a second driver. Three wording corrections follow (W1–W3); none changes the
result.

## What I checked

| item | result |
|---|---|
| integrity | All 32 MD5SUMS entries match. My copy of fw_merge.py, run on a copy of the outputs, regenerates **window_summary.json byte-identical** (c98588d9) |
| counts reproduced | My copy of fw_counts gives N(10¹³) = 43 124 192 297 102 and N(10¹³ + 1000) = …301 573, with …101 at T0 − 0.1 and …574 at T1 + 0.1. Identical values, same dylib md5 |
| count sanity | θ(T)/π + 1 (mpmath, 40 digits) is …297 101.9355 at T0 and …301 573.5097 at T1. So S(T0) ≈ +0.064 and S(T1) ≈ −0.510, both small as expected |
| **independent driver: sign changes** | bb_zsign.py (02574a16) builds 4472 points: T0, a ball strictly between each consecutive pair of FLINT zero balls (checked by Arb comparison), and T1. It evaluates Z(t) = Re(e^{i·Im lgamma(¼ + it/2)}·π^{−it/2}·ζ(½ + it)) with acb.lgamma and acb.zeta. It does **not** use acb_dirichlet_hardy_z, hardy_theta or any isolate_/Turing code. **All 4472 signs are decided at 128 bits, and they alternate at every step: 4471 sign changes in 4471 disjoint intervals, each holding exactly one FLINT zero ball.** \|Im\| ≤ 1.2·10⁻²² throughout, which confirms the phase. Z(T0) < 0 and Z(T1) > 0. Cost 4 × 222 s |
| independent implementation (non-rigorous) | mpmath 1.3.0 siegelz (its own Riemann–Siegel, 30 digits) at 50 of those points: T0, T1, the three points around each of the **10 closest zero pairs** (smallest gap 0.01516, zeros 4462/4463), and 18 random points (seed 20261101). **50/50 signs agree with FLINT.** All 10 close pairs alternate; \|Z\| at the closest midpoint is 1.8·10⁻³ |
| the logic | The argument is sound and does not need FLINT's indexing. There are ≥ 4471 zeros of odd order on the line in (T0, T1), in disjoint intervals, and exactly 4471 with multiplicity by Turing. So all are on the line and simple |
| process incident | The ledger has 30 jobs, all rc 0 and ok, wall total 8.39 h. The 4 chunks in flight at the duplicate's start (08:32:02), 298543, 298723, 298903 and 299083, completed at 08:48–08:50, from the original runner. Their contents are covered anyway by the alternation check above. Only .log files were touched, and they are not used ✓ |

**Closed window (an upgrade).**
- N(T0) − N(T0 − 0.1) = 1. Off-line zeros come in pairs with the same γ (ρ and 1 − ρ̄), so the single zero in (T0 − 0.1, T0] is
  on the line.
- Z(T0) ≠ 0 (decided sign), so that zero is not at T0.
- Z(T1) ≠ 0 as well.
- Hence the statement holds for [10¹³, 10¹³ + 1000], **P2's window exactly** (§8b, line 301). It contains Theorem I's
  [10¹³ + 50, 10¹³ + 950]. "Supersedes Theorem I on this window; η* = 0, no isolation clause" is right.

## FLINT 3.0.1 semantics (closes caveat 2; caveat 1 is addressed)

- **The vendored copy is not 3.0.1, but its logic is identical.**
  - CE-1's isolate_hardy_z_zero.c (ab715d7e) is a later FLINT: "part of FLINT", flint_throw.
  - 3.0.1's is "part of Arb", flint_printf + flint_abort.
  - Apart from the licence header, the #includes and the throw/abort pairs, the only difference is a rename. 3.0.1's public
    `acb_dirichlet_hardy_z_zeros` *is* the Riemann–Siegel isolation; the later copy makes it a static `_…_rs` behind a
    dispatcher.
  - turing_method_bound.c, backlund_s_bound.c and zeta_rs_bound.c differ only cosmetically.
- **The path in 3.0.1** (all in isolate_hardy_z_zero.c):
  - `acb.zeta_zeros` → `acb_dirichlet_zeta_zeros` (zeta_zeros.c) → `acb_dirichlet_hardy_z_zeros` (:1395) →
    `_separated_list` (:1029) → `_separated_turing_list` (:866), since n > ROSSERS_RULE_MAX.
  - `arb.zeta_nzeros` → `acb_dirichlet_zeta_nzeros` (:1438) → `_exact_zeta_multi_nzeros` (:1245) on the same separated list.
  - There is **no Platt code on either path in 3.0.1**.
  - The list builder aborts on "unexpected number of sign changes" and loops instead of returning when blocks don't close. So a
    returned count or isolation is Turing-certified **by construction**. I read it to the end of the file.
  - Not recording the end-blocks is therefore not a gap within the FLINT trust class.
- **Turing constant.** `acb_dirichlet_turing_method_bound` uses ⌈min(0.0061 log²g + 0.08 log g, 0.0031 log²g + 0.11 log g)⌉. That is
  Lehman/Brent (2.2) and Trudgian 2011 Cor. 2.3, **checked at source** (ce1/turing_constant/sources/trudgian2011.txt:149, :178). At
  g ≈ 10¹³ it gives 7 blocks.
- **CE-1 relay defect (low; not Y2's fault).** ce1_relay/flint_sources_cited/zeta_nzeros.c is a 14-byte "404: Not Found" body, not
  source. In 3.0.1 the function lives in isolate_hardy_z_zero.c:1438.

## Wording corrections (W1–W3)

- **W1. "Independent code path" (the Gram table heading, and fw_merge's docstring).** The Gram run is independent of the
  isolation/Turing *driver* but not of the ζ *evaluator*. acb.zeta → acb_dirichlet_zeta, which calls acb_dirichlet_zeta_rs when
  |t| ≥ 24·prec^{3/2}, i.e. always at 10¹³. FLINT's Hardy Z (hardy_z → l_jet → acb_dirichlet_zeta) uses the same Riemann–Siegel
  evaluator and the same zeta_rs_bound. The same holds for my bb_zsign check. Say "independent of FLINT's isolation and Turing
  logic; same Riemann–Siegel evaluator". The only implementation-independent check is the mpmath sample, which is non-rigorous.
- **W2. The source cite.** "isolate_hardy_z_zero.c:845–935" points into the vendored later-FLINT copy. Cite 3.0.1:
  `_separated_turing_list` :866 ff., zeta_nzeros :1438. Add "the vendored copy differs from 3.0.1 only in error reporting and an
  RS/Platt dispatcher rename (REVIEW_Y2_FLINT)". Relatedly, §4/§8 say "FLINT Turing/Platt" (memo :413, :491). In python-flint 0.6.0
  / FLINT 3.0.1 the route is **Turing + Riemann–Siegel isolation**, with no Platt. Fix this when §8 is next touched.
- **W3. Statement.** You may state the result on the closed window [10¹³, 10¹³ + 1000] (above). "Re exactly ½" is by construction
  (zeta_zeros sets Re = 0.5). It is not evidence; the on-line conclusion comes from the sign changes plus the count. The table row
  wording ("returned as") is already accurate.

**Scope.** This is local RH verification in FLINT's trust class: classical, not new, not progress on RH. It is not a zero-free
region beyond the window, and it does not change MTY's global result or NG1/NG2.

## bb's files (scratch directory y2fw/)

| file | md5 |
|---|---|
| bb_zsign.py | 02574a16 |
| zs_0_1118.json | fda9988e |
| zs_1118_2236.json | 9cae973d |
| zs_2236_3354.json | a8d326da |
| zs_3354_4472.json | bdef8e23 |
| bb_mp_sample.py | 23065f50 |
| mp_0.json | ef6f9970 |
| mp_1.json | f5534f33 |

Also merge/ (the copies; regenerated window_summary c98588d9) and flint301/ (the upstream v3.0.1 sources read).

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
