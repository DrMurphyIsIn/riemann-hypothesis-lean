# DUAL_WALL: the dual-length wall L2 (Q78 Track B). Parts B1 and B2 (E-B, verdict CANCELLATION, confirmed by bb Add.9); 2026-10-28

*AI work by the Q78 Track B agent. NOT an operator read-back.* Sources, read-only, md5 checked against Q78_SCOPE §0 in the
same session: `paper.tex` (Sept 30) md5 992dd73f08fb41539475846001674622, `paper2.tex` (Oct 5) md5
3b401f5da164b527a48f0fb7e6a5f845. Every statement below is CITED-READ at the line given unless it carries another label.
[Updated after Stage 2:] E-B was run on the v1.5 freeze `eb_frozen_v15/`, and its section is Part B2 below. The stream is CLOSED.

## B1.1 The proved reflected energy (what Part I and Part II actually use)

**Objects.** Fix (all CITED-READ, `paper.tex:2888-2950`, Definition `def:unmarked-reflected-block`):
- `Z >= 2`, `X = Z^N`, a fixed finite-ray character `Psi_0` and the common modulus `L` of Proposition
  `prop:completed-reflection` (`paper.tex:1676-1697`), and `M_ref = lambda^12 L^4`;
- a frozen finite set `F` of good primes with exponents `j_p in {0..5}`;
- rows `R`: squarefree primary good ideals, coprime to `F`, in ONE fixed class modulo `M_ref^2`, in a smooth annulus
  `q_R ~ Z^H`;
- one reflection branch: `h_0 mod L`, the active/inactive choice at each `j_p = 0` prime of `F`, one Ramanujan summand at
  each `j_p = 4` prime; the extracted factors `N_F`, `B_F` and log-norms `A_0, S_0, N_0, B_0` (`paper.tex:2908-2923`);
- one dual unit `u`, one ramified exponent `k >= -4`, and dual annuli `mu = u lambda^k N_F n (B_F b)^3` with
  `q_n ~ Z^v`, `q_b ~ Z^{ell_b}`, `q_{lambda^k} = Z^{e_lambda}` (`paper.tex:2925-2949`).

**Structure** (`paper.tex:2970-2985`, Lemma `lem:unmarked-reflected-block`): the block is
`U(R) = (1/3) Z^{-nu_0} rho(R) sum_{n,b} beta(n,b) chi_R(nb)^3 F_Y(y_R, y_n, y_b)`, with `|rho| <= 1`, `|beta| <= 1`,
`beta` independent of `R`, and the zero-extended quadratic symbol `chi_R(nb)^3` the ONLY arithmetic factor coupling the row
to the dual variables. `beta` is the normalised source coefficient
`delta(n,b) = d(mu) alpha(mu) vartheta(lambda^4 mu) / (27 * 3^{k/6} |B_F b|)` times fixed local factors
(`paper.tex:3019-3046`).

**The proved bound** (`paper.tex:2987-2996`): for every `epsilon > 0` and fixed `A >= 0`,

    sum_{R in I_H} |U(R)|^2 << Z^{E_0 + epsilon},
    E_0 = max(H, v + ell_b) - S_0 - B_0 - ell_b - 2 e_lambda/3 - (1/2) (T_0 - v - 3 ell_b - e_lambda)_+ ,
    T_0 = 2H + 2A_0 - N - N_0 - 3B_0 .

The term `max(H, v + ell_b)` is exactly the factor `K + NB` of the quadratic large sieve in the zero-preserving completed
form (`paper.tex:2722-2726`, used at `:3065-3069`), i.e. Goldmakher-Louvel (`paper.tex:2644-2650`; `paper2.tex:1886-1897`).
Part II's marked version is Lemma `lem:reflected-energy` (`paper.tex:7747-7800`), same `max(H, v + ell_b)` with the extra
slot length `z_a` and the hybrid saving `u = min{v, z_a, (v + z_a)/3}` from Heath-Brown's cubic sieve (`paper.tex:7491-7500`).

## B1.2 Where L2 enters

In Part II's balanced application (`paper.tex:8236-8265`): the available dual length is
`T_d = 2H + 2A_0 + 2z_a - 1 - ell' - theta_N - N_0 - 3B_0`, and "since `M' + ell' - 1 = -3d`", `T_d - (H - 3d) <= 2 epsilon_Z + |theta_N|`.
Retention `y = v + 3 ell_b + e_lambda <= T_d + epsilon_0` then gives `max(H, v + ell_b) = H + O(epsilon)`. So the
dual squarefree length never exceeds the row length, and the sieve's column term never costs anything.
- **INFERRED (one line of algebra from the cited display):** the same subtraction gives
  `T_d - H <= (M' + ell' - 1) + O(epsilon)`, with near-equality at the top row dyad. If `M' + ell' > 1`, then `T_d - H` can
  be positive, retained dual blocks with `v + ell_b > H` exist, and the bound charges `v + ell_b`, the column length. That is the dual-length wall L2 (`M + ell <= 1`, Q78_SCOPE §1.6 row L2).

## B1.3 The statement whose extension would relax L2 (the H-DUAL object)

**(DUAL-EXT), stated on the paper's objects. INFERRED as the needed statement; NOT proved; NOT claimed.**
For every fixed choice of the data in B1.1 (`Psi_0, L, h_0`, the class of `R` mod `M_ref^2`, `F` with its `j_p`, the branch
choices, `u`, `k`), with `beta(n,b)` the SPECIFIC reflected theta coefficients of that block (not arbitrary coefficients),
for every bounded range of log-lengths `(H, v, ell_b, e_lambda)` with `v + ell_b > H`, and every `epsilon > 0`, there are
`C, Z_0` such that for all `Z >= Z_0`

    sum_{R in I_H} |U(R)|^2 <= C Z^{E_0' + epsilon},   E_0' = E_0 with max(H, v + ell_b) replaced by H .

Equivalently, at `b = 1` and after the common smooth separation (`paper.tex:2869-2880`), with `q_n ~ U = Z^v > Z^H = K`:

    sum_{R sf good, q_R ~ K, fixed class} | sum_{n sf, q_n ~ U} beta(n) chi_R(n)^3 |^2  <<_epsilon  (KU)^epsilon K sum_n |beta(n)|^2 .

- For ARBITRARY `beta` this is false in general: the large-sieve term `U` is attained by `beta` aligned with one row
  (bb F1, `REVIEW_E_B_PROTOCOL.md`), which is why no coefficient-agnostic sieve relaxes L2 (H-DUAL, Q78_SCOPE §4.2).
- For the actual coefficients it is a square-root-cancellation-on-average statement for quadratic twists of cubic-theta
  coefficients beyond the row range (bb F9). Its truth is unknown. E-B (B2) probes only its finite-N, `b = 1`,
  single-block shadow; it cannot prove it.

## B1.4 The coefficient in the E-B family (the input E-B would measure)

For E-B (`xi` trivial, `f = 1`, rows `k_0` primary squarefree coprime to 6), see `B1_FREEZE.md` §2 for the labelled
derivations. In brief:
- **Only the infinity cusp occurs** (INFERRED from `paper2.tex:1661-1668, 1981-1983, 3076-3086` plus COMPUTED
  `eb_phihat.py`): the surviving finite-Fourier terms `h_0` all have `lambda^2` exactly dividing the denominator `c_F`, so
  `3 | c` and the cusp matrix is `H = I`.
- **The squarefree, `(u,k) = (1,-3)` block** has `d_0(lambda^{-3} n) = 3^{5/2} gtilde_3(n)` (`paper.tex:1992-1993`;
  `paper2.tex:362-366` at `b = 1`), `alpha(lambda^{-3} n) = i alpha(n)` (`paper.tex:2307`), and twist
  `vartheta(lambda n) = e(-abar_F k_0^{-2} n / (lambda^2 c_F))` (PROVED from `paper.tex:2096-2117, 2207-2222`;
  `B1_FREEZE.md` F4). Its normalised column coefficient is `gtilde_3(n) alpha(n) vartheta(lambda n) / sqrt(q_n)`, up to a
  constant.
- **Not available from the sources:** `d_0` on the other `(u,k)` blocks and the cusp sequences `d_+-` are given only by
  Dunn-Radziwill (5.7), (5.13), (5.14) and Appendix A (`paper.tex:1941-1945`; `paper2.tex:3102-3113`). No local copy of DR
  exists (searched 2026-10-28).

---

# Part B2: E-B, the H-DUAL falsifier (Stage 2, run 2026-10-28)

*AI work by the Q78 Track B agent. NOT an operator read-back.* Every number below is COMPUTED: frozen code `eb_frozen_v15/`
(MANIFEST 94d54ecfc1a41cdf6e602d6bd24a73f2, 17/17 entries re-verified immediately before the run), frozen outputs
`eb_run_v15/OUTPUTS_MD5.txt` (md5 cd30f3412742f0b4dd0e8c0dd19e074d, 37 entries, written BEFORE any fit), decision output
`eb_run_v15/DECISION.txt` (md5 d2b6599e89ba2a202681ff7052ff9121, from the frozen `eb_decide.py` 835d3a3e). Protocol v1.5
(13877d3a), §5 + §10 applied verbatim. These are finite-N numerical estimates, not certificates.

**Run record.**
- `df -h ~`: 156 GB free. 8 workers, BLAS threads pinned to 1. The 34 grid cells took 50 s of CPU in total.
- The Gauss-sum cache rebuilt by `prepare` is byte-identical to the frozen one (f179543c).
- Rows and columns per cell equal the frozen counts: 74 / 139 / 294 / 583 / 1145 rows, 74 to 36992 columns.
- **Consistency check (bb Add.8).** Cell e10_r16 reproduces bb's recorded v1.4 values bit-for-bit: fam0 1.0441910263651715,
  T3 0.940310886369804, p1 9.042363077312631, with h0 = (34, -9). The h9 identity holds to 8e-20 there, and to 7.5e-15·C
  over the whole grid.
- Floating-point bound on |D|^2 relative to C: at most 7.9e-9 over all cells.

## Final verdict (bb Addendum 9 §3, VERBATIM; REVIEW_E_B_PROTOCOL.md md5 20691a9e, lines 647-657)

> **E-B verdict: CANCELLATION**, a finite-N numerical estimate at H = 2^8-2^12, N/H ≤ 64 (32 at 2^12), N(m) < 2^18. It is not
> a certificate.
>
> - For the reflected cubic-theta coefficients of the paper's E-B family (infinity cusp; every distinct finite-Fourier term,
>   10 aggregate tests), the reflected dual energy stays at the random-phase level. ρ/ρ_c2 at N/H = max lies in [0.80, 1.19],
>   with slopes in [−0.15, +0.07], and there are no resonant rows.
> - So the H-DUAL premise ("these coefficients carry no structure beyond the large sieve's column term") is FALSE at these
>   scales, at the rule's calibrated sensitivity. That sensitivity detects a single-row aligned component of amplitude
>   η = 0.3, not η = 0.1.
> - **This is weak evidence (F9).** Generic arithmetic coefficients were expected to behave so. Relaxing L2 would need DUAL-EXT,
>   a square-root-cancellation-on-average statement beyond the row range, which the large sieve cannot give.

bb CONFIRMED this verdict in Add.9 §1. bb also checked provenance: cells e10_r16 and e11_r8 are bit-identical to bb's own
run_cell dumps. The section below is the Stage-2 report as first written; this final wording and the post-run note at the
end govern.

## Verdict: CANCELLATION (at these finite scales)

All of the following hold:
- No VOID condition fires.
- The main family fam0 is CANCELLATION.
- **All 11 R-term families are CANCELLATION**; the rule needs at least 10 of 11, and none is COLUMN-LENGTH.
- There are no D2 flags.

The premise of H-DUAL, that these coefficients carry no structure helping beyond the column length, is **FALSE at these
scales** (H <= 2^12, N/H <= 64, N(m) < 2^18). For these specific reflected cubic-theta coefficients, the energy tracks random
phases (rho about 1), not the column length.

**F9 caveat** (protocol §1, stated in advance). Generic arithmetic coefficients were EXPECTED to behave like random phases,
so CANCELLATION is WEAK evidence for a provable L2 relaxation. The lemma that would be needed is DUAL-EXT (B1.3), a
square-root-cancellation-on-average statement that the large sieve cannot give. B4 must price it as conjecture-strength until
it is proved. **A CANCELLATION verdict is not progress by itself.**

**Degenerate-result flag** (COMMON.md). The measured rho of the actual coefficients equals the random-phase null (c2) within
its scatter. In the sense of the honesty rule, the probe "found nothing" beyond random-phase behaviour: no structure, no
resonant rows, and no column-length growth. That is exactly what CANCELLATION means here. It says nothing about whether
square-root cancellation holds asymptotically. The IDEAL statement (DUAL-EXT for all large Z) and the REACHABLE one (these
34 cells) must be kept apart.

## Main family (fam0, T1)

The slope s is fitted over N/H in [4, max], with max = 64 (32 at H = 2^12). rho_c2 is the mean of rho over seeds 11-15.

| H | s_actual | rho_actual(max) | rho_c2(max) | ratio | top-5 share at max | cancel clause |
|---|---|---|---|---|---|---|
| 2^8 | -0.145 | 0.745 | 0.925 | 0.81 | 0.285 | yes |
| 2^9 | -0.119 | 0.730 | 0.909 | 0.80 | 0.116 | yes |
| 2^10 | +0.018 | 0.960 | 0.929 | 1.03 | 0.087 | yes |
| 2^11 | -0.017 | 0.930 | 0.937 | 0.99 | 0.050 | yes |
| 2^12 | -0.014 | 0.890 | 0.953 | 0.93 | 0.040 | yes |

The cancellation clause (s <= 0.2 and ratio <= 2) holds at 5 of 5 H. The column clause (s >= 0.6 and ratio >= 5) holds at
0 of 5, and the resonant clause (top-5 share >= 0.5) at 0 of 5. The largest per-row |D_h|^2/C anywhere in the grid is 9.9.

**Controls (no VOID).**
- c1: |s| <= 0.030, rho 0.90-1.01.
- c2: |s| <= 0.009, rho 0.86-0.98.
- p1 (aligned): s = 0.854 / 0.860 / 0.875 / 0.847 / 0.848, with rho(max) from 17 to 35.

## R-term families, T3, and the cube completion

- **fam1..fam11: all CANCELLATION.** Slopes lie in [-0.10, +0.07] and rho(max)/rho_c2 in [0.87, 1.19].
- **A redundancy found after the run (COMPUTED; mechanism INFERRED).** fam1 and fam11 are exact row permutations of each
  other, and so are fam7 and fam9: their sorted per-row energies agree to 1e-12 in every checked cell, and their aggregate rho
  agrees to 1e-14 in every cell.
  - The likely mechanism is complex conjugation of the rows, k0 -> conj(k0). It maps h4 = (0,1) to (3,3) and (0,2) to (2,2),
    i.e. family 1 to family 11 and family 7 to family 9.
  - Every §5 statistic is invariant under permuting the rows, so these pairs count as one test each. The 11 R-terms give
    **9 independent aggregate tests**, and all 9 are CANCELLATION. The verdict is unaffected.
  - Pre-run check G7 tested per-row distinctness (which holds: the minimum is 6.4·C over the grid), NOT distinctness up to a
    permutation of rows. **For bb:** a future pre-registration should test the sorted energies.
- **T3** (twist-free, no verdict weight): CANCELLATION descriptively. Slopes are -0.02 to +0.03.
- **Cube completion** (no verdict weight): CANCELLATION descriptively. Slopes are -0.13 to +0.01, and the ratio against its
  own c2 is 0.82-1.00. **No annotation is needed:** the cube completion is not COLUMN-LENGTH.

## p2 sensitivity (the power of the rule)

| eta | class | slopes over H | rho(max)/rho_c2 | top-5 share at max |
|---|---|---|---|---|
| 0.03 | CANCELLATION | -0.02 to +0.08 | 0.95-1.18 | 0.05-0.30 |
| 0.1 | CANCELLATION | +0.06 to +0.17 | 1.23-1.52 | 0.19-0.49 |
| **0.3** | **COLUMN-LENGTH** | +0.37 to +0.50 | 2.7-4.5 | 0.63-0.83 |

**The smallest eta classified COLUMN-LENGTH is 0.3.** It is detected ONLY through the resonant-rows clause (5 of 5 H); the
slope-and-ratio clause is never met. A planted row correlation of relative size 0.1 is NOT detected. So the CANCELLATION
verdict excludes correlations of the actual coefficients with a single row of size about 0.3·|beta| or more, at these scales.
It does not exclude weaker structure.

## D2 per-class run (H = 2^12, fam0)

**No flag.**
- Two classes have s >= 0.6 (both 0.78, with 10 rows each), but their rho(32) is 0.74 and 0.83 times the per-class c2 maximum.
- No class reaches rho(32) >= 5 times the per-class c2 maximum; the largest ratio is 2.0.

**A labelling discrepancy, for bb (the run is as frozen).**
- The frozen code groups rows by the literal residue k0 mod 36 in O: **108 classes, with 5-13 rows each** at H = 2^12. p1, p2
  and the frozen D2 all use this grouping, and so did bb's own blind p1 ("3 rows in h0's class" at H = 2^10).
- Add.5 D2's parenthesis, "36 classes with 24-35 rows", came from my B1_FREEZE §3 table. That table's "mod 36" column actually
  counted (k0 mod 9) x (square class mod 4), which is coarser.
- The twist depends on k0^{-2} mod 4, which takes 3 values within each square class (COMPUTED). So the literal 108-class
  grouping is the coefficient-determining one, and the "36" was my mislabel at B1.

## F7 distribution test (descriptive, no verdict weight)

The two-sample KS test of the per-row |D_h|^2/C against the pooled c2 seeds gives p < 0.01 in **5 of 34 cells** for fam0
(smallest p = 2.7e-5 at e9_r16), and in 5 of 34 for T3.
- About 0.3 such cells would be expected under the null without multiple-testing correction. The pooled-c2 comparison is not
  independent across cells.
- So the per-row DISTRIBUTION of the actual energies departs from the random-phase one at several cells, while the TOTAL
  energy cancels. This is an observation only. It has no bearing on the pre-registered verdict, and it is not investigated
  (no extension without a new pre-registration).

## Post-run note (2026-10-28, after bb Addendum 9; NO v1.6 protocol revision)

These items are recorded after the run, as bb recommends. Revising the protocol after the run would move the goalposts.

1. **Conjugate pairs (COMPUTED by bb).** fam1/fam11 and fam7/fam9 are related by complex conjugation of the rows:
   E_fam1(k) = E_fam11(conj k) to 1.1e-13, and E_fam7(k) = E_fam9(conj k) to 6.9e-14, relative to the mean. fam0 is
   self-conjugate: E_fam0(k) = E_fam0(conj k) to 9.8e-14. No other pair coincides, even up to permutation.
   - That leaves **10 distinct aggregate tests** (fam0 plus 9 R-terms), and all 10 are CANCELLATION.
   - The 10-of-11 rule only became STRICTER for CANCELLATION, because two duplicated families count twice. It is unchanged for
     COLUMN-LENGTH.
   - B2's "mechanism INFERRED" above is upgraded to COMPUTED.
   - Neither G7 nor bb's Add.6 test compared energies up to a permutation of rows; that miss is shared.
2. **Power.** The run excludes column-length growth, and strong single-row resonance (an aligned component of order
   eta >= 0.3 in a row), at these scales. It does NOT exclude weaker correlations (eta about 0.1 per row). The column clause's
   power against distributed alignment was not calibrated, because p2 plants a single row.
3. **D2.** The correct count is **108 classes** (the primary residues prime to 2 in O/36), with 5-13 rows each. The "36 classes
   with 24-35 rows" in Add.5 was an error, originating in my B1 §3 table. The run is VALID as run, but has low power.
   - The largest per-class slopes (0.784) belong to one conjugate pair of classes. Their rho at N/H = 32 is 1.006, which is
     0.74-0.83 of the per-class c2 maximum.
   - So the slope reflects a low starting rho, not growth.
4. **The KS departures are an artefact.** fam0's rows come in exact conjugate pairs, which roughly halves the effective sample.
   - Taking one row per pair, only **1 of 34 cells** has p < 0.01 (e9_r16, p = 2.4e-3; COMPUTED by bb). That is consistent with
     chance.
   - After accounting for the conjugation symmetry, the per-row distribution is not distinguishable from random phases.
   - The F7 statement in B2 above ("5 of 34 cells") is superseded by this. It is descriptive and carries no verdict weight.

## B4: an OPEN POINTER only (not run)

The lemma needed to relax L2 is DUAL-EXT (B1.3): square-root cancellation on average for these coefficients beyond the row
range. It is an unproved, conjecture-strength hypothesis, and it is beyond the quadratic large sieve.

B4 would:
- price an L2 relaxation in the exponent model with DUAL-EXT as a labelled hypothesis;
- keep the IDEAL statement (DUAL-EXT for all large Z) apart from the REACHABLE one (these 34 cells).

**Running B4 is outside the approved Q78 scope.** Q78_SCOPE v2.0 trimmed Track B to B1 and E-B, so B4 is the user's call.
E-B's CANCELLATION is not progress by itself.

**The E-B stream is CLOSED.**
