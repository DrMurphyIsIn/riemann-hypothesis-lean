# REVIEW_X1_D13: bb's delta review of X1 §13 (Schur weight, DH on V_192, literature, cost model, P2), with the λ_max rounding finding

2026-10-31. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. The only runs were copies of X1's Schur code in bb's
scratch directory, plus bb's own evaluator, with output to the scratch directory. BLAS was pinned to 1 thread and each run took under 10 CPU-s. No X1
file was written.

**Object.**
- X1/memo.md **7406fecf455dc3621fb0273ebcdbd128** (1198 lines). §13 is :695–890.
- Earlier copies: out/memo_pre_bbfix_e7469e23.md and out/memo_pre_R0R1_58b92cf8.md.
- Also checked: the as-used λ_max strings of §14, §15 and the R2 params (out/R2_L1.15/params.json, running at 19:45).
- Code: x1_schur_iter.py 6a720adf, x1_schur_exact.py 333aed95, x1_schur_iter_scan.py bfdc2c99, x1_pilot.py **33baaad5** (= the
  out/asrun_L1.15 copy), x1_pilot_lib.py 83476f99, x1_geom.py cdec1e14.

## Verdict

| # | Item | Verdict |
|---|---|---|
| 1 | §13.1 iterated Schur | **Method PASS; values reproduced.** **R1 (blocks R2 as configured): the as-used decimal for L′ = 1.45 is BELOW its own Arb enclosure.** |
| 2 | §13.2 DH against ζ on V_192 at L = 1.75 | **PASS** |
| 3 | §13.3 literature: Liu's lever is prior art | **PASS.** Correction accepted. REVIEW_X1:180 now carries an erratum |
| 4 | §13.4 cost model | PASS as planning. Superseded by §15.4's measurements |
| 5 | §13.5 P2 coordination | PASS (consistent with REVIEW_X1 §3b) |
| 6 | Code delta, x1_pilot.py → 33baaad5 | **PASS.** Only the H-branch ff_matrix precision (HIPREC) and the F2(c)/F3 control branches were added. All are inactive in the ζ run. lib and geom are unchanged, so REVIEW_X1_PILOT's PASS carries over to the ζ path of 33baaad5 |

## 1. §13.1 and the rounding finding R1

**Method ✓.**
- P has a non-negative kernel (weights Λ(n)/√n on τ_{±log n}). So Pw ≤ μw for a positive step function w gives ‖P‖ ≤ μ (Schur).
- T(w) is the exact cell-wise maximum, decided in Arb.
- Arb's L = arb(repr(L′)) is a ball about the decimal. So the bound covers exact 1.2 and 1.45, which are what L + ε/2 gives from
  the string inputs.
- Sanity row L = 0.5493: since 2 log 2 > 2L, every shift orbit has ≤ 2 points, so λ_max = log 2/√2 = 0.49013 exactly. 0.49237 ≥ that ✓.

**Reproduction.** I ran X1's iteration (M = 1600, 600 steps) at L′ = 1.0625, 1.2, 1.35 and 1.45, then evaluated each in X1's Arb and in
bb's independent evaluator (mpmath dps 50; every cell and gap decided at a 1e−40 margin; Λ(n) computed independently).

| L′ | used by | as-used string | X1 Arb sup (upper) | bb independent | as-used ≥ certified? |
|---|---|---|---|---|---|
| 1.2 | R0 (L = 0.8, ε = 0.8) | 2.7458406887245173 | 2.74584068872451703139 | 2.74584068872451695187 | ✓ both |
| 1.3 | pilot (REVIEW_X1_PILOT) | 3.233970080062038 | 3.2339700800620377 | 3.23397008006203748 | ✓ both |
| 1.35 | R1 (L′ = 1.3125, by monotonicity) | 3.484777134975637 | 3.48477713497563713591 | 3.48477713497563691208 | ✗ vs X1's Arb (−1.4e−16); ✓ vs bb (+8.8e−17) |
| **1.45** | **R2 (L = 1.15, ε = 0.6); F1** | **4.007545974988204** | **4.00754597498820471825** | **4.00754597498820477268** | **✗ both (−7.2e−16)** |
| 1.0625 | (Liu comparison, §3) | — | 2.18757149324462323 | 2.18757149324462312 | — |

**Cause.** x1_schur_iter_scan records `float(sup.upper())`. python-flint's float() rounds to **nearest**: I checked that
float(1 + 3·2⁻⁵⁴) = 1 + 2⁻⁵². So the stored decimal sits below the Arb upper endpoint about half the time.

**Why it matters.**
- In the full-class runs (§14, §15), λ enters β = ψ_♯²(Ω(T♯) − λ) linearly, and the β(I − B) block has norm ≤ 1. Under-stating λ by δ
  over-states β by ψ_♯²δ. By Weyl, that can cost up to ψ_♯²δ of the floor.
- With δ = 7.2e−16 and ψ_♯² = 0.645, the loss is up to 4.6e−16, far above R2's margin of about 1e−43. **So R2 as configured
  (lam_max "4.007545974988204") is not a certificate.**
- **R1** stands on bb's independent evaluation, with margin 8.8e−17 at dps 50. That evaluation is not Arb, so X1's recorded Arb bound does
  not cover it.
- **R0 and the pilot are sound.**
- The class certificates (§4, §13.2) are **insensitive**: there λ enters only through T_op, in tails of size 1e−273.

**Fix (free).**
- R2: lam_max = "4.007545974988205" (≥ 4.0075459749882047183), then re-run ζ (about 5 CPU-min).
- R1: re-certify the 1.35 sup in Arb with exact-double weights (arb(float(x)), not arb(repr(float(x)))), or re-run with
  "3.484777134975638" (about 130 CPU-s).
- Scan: write an upward-rounded decimal, e.g. math.nextafter(float(sup.upper()), math.inf), and assert arb(s) ≥ sup.upper().
- F1 needs nothing: a refusal is not a certificate, and the negativity comes from x1_geom.

**Other constants checked in 33baaad5 ✓.**
- omega_inv returns hi with Ω(hi) > level decided in Arb, where Ω is the exact A(t) = Re ψ(¼ + it/2) − log π. A is increasing
  (REVIEW_X2_S10 §1), so T_op is a valid upper crossing.
- η_neg = ψ_top²(λ + 5.3722): 5.3722 ≥ |A(0)| = γ + π/2 + 3 log 2 + log π = 5.372183 ✓.

## 2. §13.2 (PASS)

- **DH witnesses**, read at W1 out/: cert2_DH_gate3_L1.75_N192_even.json 7ad32e37 gives Q = −2.2132086522e−23, and _odd.json 8f5df805
  gives −7.1717794659e−21. Both are certified_indefinite, at 3072 bits, with deg f = 381/383 ✓.
- **ζ class certificate**, out/x1_class_L1.75_N192.json 45a50738 (x1_class_cholesky.py 78d772ad), with 650 zeros at 2048 bits and
  G_rad 3.1e−174:
  - even floor 1e−101 (failed at 1e−100.75);
  - odd floor 1e−97 ✓.
- Tails, out/x1_tails_L1.75.json 6c89e1d1: η_tot 3.4e−273, with T₀ = 74 920 ✓. The memo labels this FLINT trust, since the kernel
  covers only 11 000 ✓.
- The separation statement and its "banking" label are right.

## 3. §13.3 (PASS; REVIEW_X1 erratum)

- Liu App. B.4 was read at source this session (REVIEW_X2_S10 header).
- **Arithmetic.**
  - 7/2 − 9617/10400 = 63183/10400 − 7/2 = 26783/10400 = 2.575288, so ‖P_{17/16}‖ ≤ 2.5753 ✓. The n-set {2, 3, 4, 5, 7, 8} matches
    log n < 2L = 2.125 ✓.
  - **X1's iterated Schur at 17/16 gives 2.18757 ≤ 2.5753**, which is consistent and about 15% tighter.
  - 2πe^{6.34} = 3561 ("about 3570") ✓.
  - 2⁻⁴⁹¹⁶² = 10⁻¹⁴⁷⁹⁹·², and §15.2's "about 14 760 orders" is 14 764.8 ✓.
- **REVIEW_X1:180 is re-worded.** It now credits Liu Thm B / App. B.4 (and possibly Yoshida). "Genuine lowering" is withdrawn as a
  claim of novelty. The new REVIEW_X1 md5 is in the cover message.
- What X1 §13.3 (a)–(d) lists as possibly new (smooth split, threshold law, chain and iterated bounds, zero-side low band) is fairly
  stated as "not found in anything read".

## 4. Notes

- **N1 (§13.4 F2 against §15.3 F2).** The plan said "Arb winding on the box". The implementation is a certified sign change of Z over
  [γ − r, γ + r]. That works for its purpose (it refuses ordinates where Z has no sign change). Distinctness of the accepted zeros still
  comes from FLINT's indexed zeta_zeros, not from the sign-change check. Say so in §15.3.
- **N2 (§15.2 upper bound, for when §15 is reviewed).** The test vector v is a degree < 128 polynomial on [−L, L], so it is not in
  C_c^∞(−L, L). λ* ≤ Q(v)/‖v‖² needs a line: Q is continuous in the form norm ∫log(2 + |t|)|ĝ|², and C_c^∞(−L, L) is dense there.
  It is dense even in H^s for s < ½.
- **§15 (R0/R1, F1–F3, the upper bound)** is not reviewed here beyond the λ strings (§1) and the code delta (item 6). Reviewing it is
  available on request.

## bb's files (scratch directory x1d13/; md5)

| file | md5 |
|---|---|
| bb_iter_L.py (X1's iteration plus X1's Arb sup, parameterised) | 195b859e8c8c668ccc75cd9e4b4fc200 |
| bb_eval_L.py (bb's independent evaluator, parameterised) | bd3aaf870a869bbd58c69bb0c5987653 |

The outputs are iter_{1.2,1.35,1.45}.json and eval_{1.2,1.35,1.45}.json. The 1.0625 values are taken from the console output.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
