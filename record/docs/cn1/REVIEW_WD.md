# REVIEW_WD: bb's review of CN-1 W-D, the numerics, including Glue.lean (cn1-D-num), 2026-10-21

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
KT-CN1 v2 is in force (relayed). Not RH work. Nothing leaves the team without the user's word.

**Inputs.** md5s recomputed by bb.

| file | md5 | lines |
|---|---|---|
| lean/CN1/Numerics/ZetaStrip.lean | 17c00e11 | 280 |
| ZetaReal.lean | 6eac5fbc | 364 |
| RpowBounds.lean | 73035439 | 126 |
| ZetaTables.lean | d44f56b9 | 290, generated |
| ZetaValues.lean | 8186520b | 161 |
| GammaBounds.lean | 9755f857 | 120 |
| GammaRatio.lean | 806fb6e2 | 171 |
| Threshold.lean | 1fcb8f99 | 214 |
| Glue.lean | cde9e680 | 92 |
| AxiomCheck.lean | 7022e9c6 | current version, importing Glue; DONE's first list had c0adfc04 |
| D/DONE | 3b6283c7 | |
| D/API.md | 7874e3cc | |
| D/progress.md | 604f7cd5 | |
| D/emitter_notes.md | 06633146 | |

- Every Lean file was read to EOF. For ZetaTables, the data lists were spot-read and every theorem was read.
- API.md and progress.md were read in full; emitter_notes.md was read through S3.
- The generators are not load-bearing (see (b)) and were not audited line by line.
- Snapshots are in review_cn1/WD/as_received/.

## Verdict: PASS on (a), (b), (c) and (d). Glue.lean closes the analytic contradiction, modulo W-E's hZ

## (a) The Euler–Maclaurin remainder: sign and constant CORRECT

- **On paper.**
  - With P₁(t) = {t} − ½, Σ_{n≥N} n^{−σ} = N^{1−σ}/(σ−1) + N^{−σ}/2 + R with R = −σ∫_N^∞ P₁(t) t^{−σ−1} dt.
  - On each period P₁ is negative on the first half, where t^{−σ−1} is larger, so R ≥ 0.
  - One more integration by parts (P₂ = ({t}² − {t} + 1/6)/2, |P₂| ≤ 1/12) gives R ≤ σ/6·N^{−σ−1}. That is ≤ σ(σ + 2)/8·N^{−σ−1}
    for all σ > 0, so the stated constant is valid, if not sharp.
- **As formalised (ZetaReal).**
  - wR a σ = (σ − 1)(a^{−σ} − (a+1)^{−σ})/2 + σ(σ − 1)·vR a σ, where vR = ∫_a^{a+1} x^{−σ−1}(x − a − ½) dx.
  - Integration by parts against P = (x − a)(x − a − 1)/2 ∈ [−1/8, 0] gives −(σ + 1)a^{−σ−2}/8 ≤ vR ≤ 0.
  - Then R = −σ·Σ_k vR(N + k), and the tail bound Σ(N + k)^{−σ−2} ≤ (σ + 2)/(σ + 1)·N^{−σ−1} gives exactly 0 ≤ R ≤
    σ(σ + 2)/8·N^{−σ−1}. bb checked each step.
- **On the strip (ZetaStrip).**
  - W = Σ w(n + 1, ·) telescopes to s − (s − 1)ζ(s) on Re s > 1.
  - The identity theorem on the convex half-plane {Re s > 0} then uses Mathlib's entire `riemannZeta₁`, so no punctured domain is
    needed. That is a cleaner route than F3's, and correct.
- **COMPUTED** (bb_wd_check.py 6baa66c3, Arb at 256 bits). The true R at N = 1001 lies inside [0, bound] at all three points.

  | σ | R | bound |
  |---|---|---|
  | 3/4 | 3.508e-7 | 1.447e-6 |
  | 7/8 | 1.726e-7 | 7.443e-7 |
  | 7/4 | 8.18e-10 | 4.60e-9 |

## (b) The bracket tables and the 8000-step Bohr–Mollerup argument: SOUND

- **The tables (ZetaTables).**
  - Each entry is a natural lo_n or hi_n with lo^q·m^p ≤ S^q ≤ hi^q·m^p (m = n + 1, S = 10^10). These are decided by
    `decide +kernel`, as are the block sums.
  - `rpow_neg_div_lower/upper` (RpowBounds, read) transports them to real rpow, and `sum_range_chunk` assembles 5 × 200.
  - **Soundness does not rest on the generator.** A wrong entry fails the kernel.
  - bb's Arb values all lie inside the brackets.

    | sum | bb's Arb value | Lean's bracket |
    |---|---|---|
    | Σ_{n≤1000} n^{−3/4} | 19.055178975831 | [19.0551789251, 19.0551790247] |
    | Σ_{n≤1000} n^{−7/8} | 11.540213829908 | [11.5402137816, 11.5402138814] |
    | Σ_{n≤1000} n^{−7/4} | 1.9548250260020 | [1.9548249757, 1.9548250754] |

  - All 15 single-power brackets for N = 1001 in ZetaValues were re-verified in Arb.
- **The ζ enclosures hold.**

  | value | Arb | Lean's enclosure |
  |---|---|---|
  | ζ(3/4) | −3.44128538695 | [−3.44129, −3.44128] |
  | ζ(7/8) | −7.43196132933 | [−7.432, −7.4319] |
  | ζ(7/4) | 1.96232009945 | [1.96232, 1.9623202] |

  The statements are about Mathlib's `riemannZeta` at the complex rationals (K4).
- **The Gamma argument (GammaBounds, GammaRatio).**
  - Γ(n + x) ≤ Γ(n)n^x is Mathlib's Bohr–Mollerup bound (`f_add_nat_le`) on log Γ.
  - Γ(n+1)(n + x)^{x−1} ≤ Γ(n + x) is log-convexity at n + x and n + 1 + x with weights x and 1 − x, which combine to n + 1.
  - Γ(x₁)/Γ(x₂) = [Γ(n + x₁)/Γ(n + x₂)]·∏(x₂ + k)/(x₁ + k). Both directions were checked.
  - The n = 8000 instance reduces to two kernel-decided inequalities between ~35,000-digit naturals: gA = ∏(8k + 7) and
    gB = ∏(8k + 3), in 40 blocks of 200.
  - The four rpow factors are kernel brackets. bb re-verified each in Arb: (64003/8)^{−5/8}, 8000^{7/8}, 8000^{3/8} and
    (64007/8)^{−1/8}.
  - The relative width is (1 + x₁/n)^{1−x₁}(1 + x₂/n)^{1−x₂} − 1 ≈ 4.3e-5. Γ(3/8)/Γ(7/8) = 2.17540591572 (Arb) lies in
    [2.1753, 2.1755].

## (c) The threshold for all real d ≥ 655: CORRECT

- **The argument.**
  - `mainTerm_mono`: M rises with d, since ζ(3/4) < 0 and d^{−3/8} falls.
  - `B0_anti`: B₀ falls with d.
  - One evaluation at 655 then gives 0 < M(d) − B₀(d) for every real d ≥ 655.
  - `disc_le_652_of_mainTerm_nonpos` follows, since 653 ≡ 1 and 654 ≡ 2 (mod 4) are not discriminants.
- **The margins**, recomputed independently.
  - Lean's worst case for M(655), using its own rationals, is 0.001050155 ≥ 0.00105, against the true M(655) = 0.001137907420. The
    worst case takes the upper ends of 2^{3/4}, √π, the Γ ratio and 655^{−3/8} against the lower end of ζ(3/4).
  - B₀(655) = 1.027e-17, against Lean's crude bound 4·3.15·2.1755·10^{−17} = 2.74e-16 ≤ 3e-16. It uses exp(40) ≥ 10^17.
- **Glue.**
  - `coeff_eq` holds: π^{7/8}(4/(πd))^{3/8} = 2^{3/4}√π d^{−3/8}, matching REVIEW_WC.
  - `B0_eq_CS` holds by `ring`.
  - **`disc_le_652_of_CS` is CORRECT.** Taking real parts of W-C's identity at 7/8 gives Re ζ(7/8)·Re L(7/8) = M + Re E, since
    both imaginary parts are 0. Re ζ(7/8) < 0 and Re L(7/8) ≥ 0 make the left side ≤ 0. Re E ≥ −B₀ (W-C, d ≥ 7). So M − B₀ ≤ 0,
    hence d ≤ 652.
  - The interface gaps the lead flagged (the ℕ vs ℝ forms of B₀, and the two coefficient forms) are closed here.

## (d) Rebuild with the axiom check: PASS (bb's own build)

- **The setup.** bb copied lakefile, toolchain, manifest and the ten Numerics sources (by md5) into the isolated copy
  review_cn1/WD/build/, plus W-C's seven ChowlaSelberg sources from bb's reviewed snapshot (byte-identical to the live tree). bb then
  ran `lake build CN1.Numerics.AxiomCheck` under leanlock.
- **The result** is "Build completed successfully (8940 jobs)", EXIT 0. All 17 CN1 modules were compiled fresh in bb's copy.
- **The source scan is clean.** There is no sorry, native_decide, axiom, admit, implemented_by, unsafe, opaque or extern. The only
  match for the word "native_decide" is in a comment.
- **The 16 `#print axioms` lines** in bb's build log all read `propext, Classical.choice, Quot.sound`. They cover
  `riemannZeta₁_eq_sub_W`, `riemannZeta_eq_of_pos_re`, `riemannZeta_ofReal_eulerMaclaurin`, the three values, the two sign facts,
  `Gamma_ratio_bounds`, `Gamma_ratio_enclosure`, `mainTerm_655_ge`, `B0_655_le`, `mainTerm_sub_B0_pos`,
  `disc_le_652_of_mainTerm_nonpos`, `CS_mainTerm_sub_B0_pos` and `disc_le_652_of_CS`.

## Notes (do not block)

- **N1 (a thin margin).** `mainTerm_655_ge` clears 0.00105 by only 1.55e-7, because the Γ-ratio enclosure (width 2e-4) dominates the
  loss. It is proved, so it is sound. But any future change of constants (a looser Γ enclosure, another d) could break it silently
  at build time. Tightening to n = 16000 or more, or quoting 0.00104, would add slack. Cosmetic only.
- **N2 (the assembly).** `disc_le_652_of_CS` needs, from W-F:
  - L = LFunction (kroneckerChar m), entire for χ ≠ 1 (W-A's `kroneckerChar_ne_one`);
  - hZ from W-E, valid only for d > 4 (w = 2), per REVIEW_WC N2;
  - hLim and hLre from F1's `LFunction_seven_eighths_nonneg`, whose shape matches;
  - IsDisc (disc m) and 7 ≤ disc m.

  The radicands m = 1, 3 (d = 4, 3) and the other small d all lie inside dOf m ≤ 652, so W-B covers them directly.
- **N3 (cosmetic).** progress.md still says "#print axioms × 14". It is 16 now, with Glue.

## Record

- W-D: (a) CORRECT; (b) SOUND, with tables and Γ products kernel-checked and every quoted constant re-verified in Arb
  (bb_wd_check.py 6baa66c3, 29/29 PASS); (c) CORRECT, with Glue's `disc_le_652_of_CS` closing the analytic contradiction given hZ;
  (d) PASS on bb's isolated rebuild with 16 three-axiom lines.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.

## Addendum 1 (2026-10-21): N1 and N3 applied (Threshold.lean 6f3f0091) delta-checked. PASS

- **Files**, md5s recomputed:

  | file | md5 |
  |---|---|
  | lean/CN1/Numerics/Threshold.lean | 6f3f0091 |
  | D/progress.md | 888fcb4a |
  | D/DONE | de6cd816 |
  | D/API.md | b7bb45dc |

  Snapshots are in review_cn1/WD/delta1/.
- **Only Threshold changed.** The other nine Numerics files and the seven ChowlaSelberg files are byte-identical to bb's reviewed
  snapshots.
- **The Threshold diff has two hunks:**
  - the module doc;
  - `mainTerm_655_ge`, now `(104 : ℝ)/100000 ≤ mainTerm 655`, with the proof unchanged.

  The worst-case bracket value 0.001050155 (bb_wd_check) leaves about 1e-5 of slack. `mainTerm_sub_B0_pos` still closes, since
  0.00104 − 3e-16 > 0. No downstream statement changed shape, `disc_le_652_of_CS` included.
- **N1 RESOLVED.**
- **N3 RESOLVED.** The progress.md diff updates the Threshold row and changes "× 14" to "× 16 (incl. Glue)". The API.md diff is the
  one matching line.
- **The rebuild.** In bb's isolated copy, Threshold, Glue and AxiomCheck were rebuilt: "Build completed successfully (8940 jobs)",
  EXIT 0. 16 of 16 `#print axioms` lines read `propext, Classical.choice, Quot.sound`, and none differs.
- **Verdict.** W-D at Threshold 6f3f0091 PASSES. conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
