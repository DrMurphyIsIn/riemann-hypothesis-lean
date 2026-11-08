# B1_FREEZE: the E-B freeze (Q78 Track B). Verdict: FROZEN as v1.5 in `eb_frozen_v15/` (94d54ecf, bb Add.8); Stage 2 RUN, CANCELLATION (DECISION d2b6599e)

*AI work by the Q78 Track B agent, 2026-10-28. NOT an operator read-back.*
- **Protocol:** `E_B_PROTOCOL.md` **v1.5** (md5 13877d3a19939674625b614b6d2af91e). It is v1.4 (173b7d1d, kept as
  `E_B_PROTOCOL_v1.4_173b7d1d.md`) plus bb's Addendum 6 §3 replacement rule, verbatim as §10, and the §9 item 5 rewording.
- **bb's review:** `REVIEW_E_B_PROTOCOL.md`, md5 09a284f8 (Addendum 6 from line 342).
- **Sources** (read-only): `paper.tex` 992dd73f08fb41539475846001674622 and `paper2.tex` 3b401f5da164b527a48f0fb7e6a5f845.
- **Not done:** no external code was run, nothing is public, and Dunn-Radziwill was NOT fetched.
- **Run:** the E-B grid, once, in Stage 2, from `eb_frozen_v15/` after the lead's release (see §0). bb's blind cells were run by bb
  only; I did not look for bb's numbers before Stage 2.
- **Pre-edit copies of this memo:** `B1_FREEZE_91b40ee2.md` (the stop), `B1_FREEZE_192ccd46.md` (the v1.4 freeze),
  `B1_FREEZE_f6740ebc.md` (the v1.5 freeze), `B1_FREEZE_8cbbb547.md` (the v15a note), `B1_FREEZE_5400dc1f.md` and
  `B1_FREEZE_b960ac36.md` (later edits).

## 0. Status (2026-10-28, after Stage 2)

- **The freeze of record is `B/eb_frozen_v15/`** (protocol v1.5, MANIFEST 94d54ecfc1a41cdf6e602d6bd24a73f2). That follows
  bb's Addendum 8, which reviewed it, found its eb_grid.py rewrite benign, and tested it bit-for-bit: e10_r16 against v1.4, and
  a hashed blind cell. It also follows the lead's ruling.
- **`B/eb_frozen_v15a/`** (MANIFEST f96db91506fdf704f6226eaf30b24c1d) was built additively. It is SUPERSEDED, it was NOT used
  for any run, and it has not been reviewed by bb. It is kept untouched as a record. See the dated history note below.
- **Stage 2 was run on `eb_frozen_v15/`.** The manifest was re-verified at launch (17/17). The outputs were frozen before any
  fit (`eb_run_v15/OUTPUTS_MD5.txt`, cd30f3412742f0b4dd0e8c0dd19e074d). The decision rule was applied verbatim.
  **Verdict: CANCELLATION** (`eb_run_v15/DECISION.txt`, d2b6599e89ba2a202681ff7052ff9121), with bb's F9 caveat. The
  write-up is DUAL_WALL.md Part B2.
- The mistaken p1 caveat is removed, per bb Add.8 §2(c); the removal is noted below.

## History note (dated 2026-10-28): the v15a episode, kept for the record (superseded by §0)

*This note is historical. Where it calls `eb_frozen_v15/` superseded, that reflects my view before bb's Addendum 8; §0 governs.*

**[Update after bb Addendum 8 and the Stage-2 release.]** bb's delta check (Add.8) reviewed and PASSED `B/eb_frozen_v15/` (MANIFEST 94d54ecf), found its eb_grid.py refactor benign, and tested it bit-for-bit (e10_r16 against v1.4, and a hashed blind cell). The lead released Stage 2 on `eb_frozen_v15/`, so **Stage 2 runs from `eb_frozen_v15/`**. **`eb_frozen_v15a/` (MANIFEST f96db91506fdf704f6226eaf30b24c1d) was built additively but is SUPERSEDED and UNUSED.** It is kept untouched as a record (V14EQ bitwise against v1.4); bb has not reviewed it, and no run used it. **Stage 2 was run on `eb_frozen_v15/` (MANIFEST 94d54ecf), per bb Add.8 and the lead's ruling**; results are in `eb_run_v15/` (OUTPUTS_MD5 cd30f341, DECISION d2b6599e) and DUAL_WALL.md Part B2. The mistaken p1 caveat is removed (see below, per Add.8 §2(c)). Original text of this correction: `B/eb_frozen_v15a/` was proposed as the v1.5 freeze of record. Its `MANIFEST.md5` has md5 f96db91506fdf704f6226eaf30b24c1d.

**Why I first treated `eb_frozen_v15/` as superseded (later overruled by Add.8 and the lead, see §0).** The lead required that `eb_core.py`, and every code path computing fam0, T3 and p1,
stay byte-identical to the v1.4 freeze. The first v1.5 freeze, `B/eb_frozen_v15/` (MANIFEST 94d54ecf, reported earlier),
broke that constraint, although it gave the same numbers:
- its `eb_grid.py` (591ae712) had REFACTORED `theta_tables()` and the family loop;
- so the fam0 and p1 code paths, and the cube completion's fam0, were textually changed. The mathematics was the same,
  because fam0 uses the same term. T3's lines were untouched.

No such change was necessary. (At the time, `eb_frozen_v15/` was left in place as a superseded record; it is now the freeze of record, see §0.) Its refactored driver is also kept,
as `eb_code/eb_grid_v15refactor_591ae712.py`.

**What `eb_frozen_v15a` is.** Its `eb_grid.py` (md5 00d22e6de15285f587bf953ffd1eca92) is the v1.4 `eb_frozen/eb_grid.py`
**plus insertions only**. `diff` shows only `a` operations (5 hunks) and no changed or deleted line. The insertions are:
- a docstring paragraph;
- the constants L1, L2, FAMILY_LABELS, ID_LABELS and `family_term`;
- a new function `theta_tables_r`, a copy of the twist formula for the R-terms;
- a block after the v1.4 family loop. It relabels the v1.4 h9 families fam1..fam8 as h9id1..h9id8, then adds fam1..fam11.

Everything else is unchanged:
- `eb_core.py` is 947ddcdc, byte-identical;
- `eb_decide.py` (835d3a3e) changes only the decision rule, the family list and the reporting;
- `eb_checks_grid.py` (bf3938dc) changes only the extended checks.

**New check V14EQ** (`eb_checks_v14eq.py` be1cb1f7). It loads both drivers and runs them only at OFF-grid cells:
H = 2^7, N/H = 4 for `run_cell`, and H = 2^6, N/H = 8 for `run_cube_cell`. It requires `np.array_equal` for fam0, T3, p1,
c1, c2 and p2, and for the cube runs, and it requires v1.4's fam1..fam8 to equal v1.5's h9id1..h9id8. **Result: PASS.**
Every v1.4 output is bitwise identical under v1.5. No coefficient value is printed.

**All pre-run checks were re-run from `eb_frozen_v15a/`, and all PASS:**
- C1-C6: 8 PASS lines;
- G1-G7: ALL PASS, with the same values as reported for v15. G3a: 32 terms, max 5.0e-16. G7: min pairwise deviation
  1.504·C, h9 identity 2.8e-15·C.
- `eb_counts.out`, `eb_phihat.out` and `eb_prep_v15a/cache.npz` are byte-identical to the v1.4 freeze.

**The acceptance comparison against bb's blind cell** is run from the v1.4 freeze `eb_frozen/` (MANIFEST 055f2105), per the
lead. No grid cell has been run with any freeze.

**Files of the v15a freeze:** eb_grid.py 00d22e6d, eb_checks_v14eq.py be1cb1f7, eb_grid_spec.json d90dc6b4 (it names
`eb_frozen_v15a` in the Stage-2 command). The others are as in §7: eb_core 947ddcdc, eb_decide 835d3a3e, eb_checks_grid
bf3938dc, eb_checks ff783e2b, and eb_counts, eb_phihat and eb_twist unchanged. Protocol v1.5 is 13877d3a, unchanged.

Pre-edit copy of this memo: `B1_FREEZE_f6740ebc.md`. The text below is the v1.5 memo as it was. Where it says
`eb_frozen_v15`, read `eb_frozen_v15a` for the code of record.

---

## Verdict

**B1 is RE-FROZEN under protocol v1.5**, in a NEW directory, `B/eb_frozen_v15/` (`MANIFEST.md5`, md5
94d54ecfc1a41cdf6e602d6bd24a73f2). `B/eb_frozen/` (MANIFEST 055f2105) is untouched, as the v1.4 record.

bb's Addendum 6 found that Add.5's eight h9 R-term families are PROVED identical to the main family. Every surviving h9 is
`(2,0) mod 3`, so the twist changes by a row constant. v1.5 therefore replaces them with the 2-part terms:
- **Families.** j = 0..11, with `h9 = (2,0)` and `h4 = L1[j mod 4]` for rows of square class 1, `L2[j]` otherwise.
  fam0 is the main family T1, unchanged.
- **Verdict.**
  - COLUMN-LENGTH if any of the 12 families is.
  - CANCELLATION if fam0 is, at least 10 of the 11 R-terms are, and none is COLUMN-LENGTH.
  - Otherwise INCONCLUSIVE.
- **Unchanged.** VOID, D2, T3, the cube completion, p1 and p2 all stay on fam0. Both §9 rulings stand as agreed by bb:
  - the cube completion has no verdict weight, with an annotation if it is COLUMN-LENGTH under a CANCELLATION verdict;
  - VOID uses the seed-mean rho at every fitted N/H, with p1 at 4 of 5 H.
- **Identity check.** The eight h9 families are kept only as a reported identity check (h9id1..h9id8).

All pre-run checks were re-run from `eb_frozen_v15/`, and all pass (§4). Two of them are new:
- the twist check over all 32 terms used;
- **G7, pairwise distinctness** of the 12 families at an off-grid cell (H = 2^7). The minimum, over the 66 pairs, of the
  per-row energy difference is 1.5·C. The h9 identity holds there to 2.8e-15·C.

G7 is the check that would have caught Add.5's degeneracy.

**[Removed 2026-10-28 per bb Addendum 8 §2(c).]** An earlier version here claimed that p1's acceptance comparison needed
sum p1__E / sum fam0__C. That was MISTAKEN. The protocol rho for p1 is sum p1__E / sum p1__C, with h0's class using its own
zero-extended C. That is what run_cell stores, what eb_decide uses, and what bb's blind value used; they agree to 2e-16. The
alternative would differ by 8e-7. The frozen code is unchanged. Pre-edit copy: `B1_FREEZE_8cbbb547.md`.

## 1. The B1 items

| Item | Fixed value | Label |
|---|---|---|
| Field, symbols | `O = Z[omega]`, `lambda = 1 + 2 omega`; primary = `1 mod 3`; `chi_n(u) = (u/n)_6`, `(u/n)_3 = chi_n^2`, `(u/n)_2 = chi_n^3` | CITED-READ `paper2.tex:186, 243-263` |
| Rows | squarefree primary `h`, `(h,6) = 1`, `N(h)` in `[H, 2H)` | CITED-READ `paper2.tex:1886-1898` (sieve rows), protocol §2 |
| `chi_h(m)^3` | the zero-extended QUADRATIC symbol `(m/h)_2` (protocol §2 calls it "from the cubic residue symbol"; it is the cube of the SEXTIC symbol) | CITED-READ `paper2.tex:263, 1743-1746, 2001-2007` |
| `d_theta`, main run | infinity cusp `d_0`; squarefree block `mu = lambda^{-3} n` (`u = 1`, `k = -3`, `b = 1`): `d_0(lambda^{-3} n) = 3^{5/2} gtilde_3(n)`, `gtilde_3(n) = q_n^{-1/2} sum_{v mod n} (v/n)_3 breve-e(v/n)`, `breve-e(z) = exp(2 pi i (z + zbar))`. Equivalently `3^{5/2} conj((lambda/n)_3) gamma_2(n)` | CITED-READ `paper.tex:1956-1959, 1985-2001`; `paper2.tex:362-366` |
| `d_theta` normalisation | `d_0` is the coefficient of `v K_{1/3}(4 pi |mu| v) breve-e(mu z)` in `conj(theta)`, theta normalised as DR (5.6) with constant term `3^{5/2} v^{2/3}/2`; dual sum weight `d(mu) alpha(mu) / sqrt(q_mu)` | CITED-READ `paper2.tex:1650-1655, 1769-1777, 1807-1812` |
| `d_theta` support | `d_sigma(mu) = 0` unless `mu = u lambda^k n b^3`, `k >= -4`, `n` squarefree primary, `b` primary; `|d| <= 27 * 3^{k/6} |b|` | CITED-READ `paper2.tex:1859-1868`; `paper.tex:1797-1802` |
| `d_theta` on other blocks | `d_0` at `u != 1` or `k != -3`, and `d_+-` everywhere: given only in DR (5.7), (5.13), (5.14) | CITED-READ (absence) `paper.tex:1941-1952, 1985-1990`; `paper2.tex:3102-3113` |
| `alpha` | `alpha(a) = a/|a|`; on the block, `alpha(lambda^{-3} n) = i alpha(n)` | CITED-READ `paper2.tex:323`; `paper.tex:574-575, 2307` |
| Fixed periodic twist | the additive character `vartheta(x) = e(-delta'_F r^{-1} x / D_F)`, `D_F = lambda^3 c_F`; explicit per class in F4 | CITED-READ `paper.tex:2207-2222`; `paper2.tex:3219-3230`; explicit form PROVED (F4) |
| Ray-class modulus | as stated by the paper: `M_ref^2 = (lambda^12 L^4)^2`, `L` "sufficiently divisible" with `(18) | (L)` (unspecified). Effective dependence for E-B: the row's class mod 36 (mod 9 and its square class mod 4) | CITED-READ `paper.tex:1682-1697, 2092-2099, 7345-7347`; `paper2.tex:3039-3046`; effective modulus PROVED/COMPUTED (F2-F4) |
| Cube identity | `J(chi_p^2, chi_p^2) = -p` and `gamma_2(p)^3 = -alpha(p)` for primary primes `p` outside `S`; equivalently `gtilde_3(p)^3 = -alpha(p)`, i.e. `G(p)^3 = -N(p) p` with `G = sum (v/p)_3 breve-e(v/p)` | CITED-READ `paper2.tex:2728-2769`; bridge `paper.tex:1999-2001`; COMPUTED (checks C4, C5) |
| Cusp roles | main run: infinity (`sigma = 0`, `H = I`, because `3 | c`). Robustness cusp: does not occur in the family; replaced by the 11 2-part R-term families (Add.5 D3, corrected by Add.6 §3) | CITED-READ `paper2.tex:3076-3086`; F3 |
| Columns, main | squarefree primary `n`, `(n,6) = 1`, `b = 1`, weight `w(q_n/N)`, `w(y) = exp(-1/((y-1)(2-y)))` on `(1,2)` | protocol §2 (bb F4); `paper2.tex:2097-2132` |
| Columns, cube completion | `d_0(lambda^{-3} n b^3) = 3^{5/2} |b| gtilde_3(n)` for every primary `b` (no coprimality with `n`); `alpha(nb^3) = alpha(n) alpha(b)^3`; `chi_h(nb^3)^3 = chi_h(nb)^3` | CITED-READ `paper.tex:1992-1996`; `paper2.tex:2001-2007` |
| Row counts (pooled) | 74 / 139 / 294 / 583 / 1145 at H = 2^8..2^12 (reproduces bb exactly) | COMPUTED `eb_counts.py` |

## 2. Derivations behind the table

**F1. The main-run block.** The paper's sieve is applied after fixing the dual unit `u` and ramified exponent `k`
(`paper2.tex:2017-2033`, then `:2097-2132`; `paper.tex:2850-2863`). The block `(u, k) = (1, -3)` at `b = 1` is the one
whose coefficient the sources give explicitly (`paper.tex:1985-1993`): there `lambda^3 mu = n` is primary. Its row coupling
is `chi_{k_0}(lambda^4 mu)^3 = chi_{k_0}(lambda)^3 chi_{k_0}(n)^3` (`paper2.tex:2001-2007`); the first factor is a unimodular
row scalar and drops out of `|.|^2`. Label: CITED-READ for the structure; the choice of this block as E-B's main run is a
B1 choice within protocol §2's "B1 fixes".

**F2. The fixed multiplier for the E-B family** (INFERRED from `paper2.tex:1661-1668, 1973-1983, 2907-2914`; `paper.tex:2484-2499`).
With `xi = 1`, `f = 1` and primary squarefree rows `k` prime to 6, `Psi_k(n) = chi_n(k) = R(n,k) chi_k(n)` (sextic
reciprocity `paper2.tex:840`, `R` from `paper2.tex:2828-2851`), so `Psi_0(n) = R(n,k)` on primary `n` prime to `S`, and
`phi(x) = (lambda/x)_3 R(x,k)` there. `(lambda/x)_3` is periodic mod 9 on primary `x` (`paper.tex:2003-2004`; COMPUTED
constant on each class mod 9 over all primes of norm < 20000, `eb_phihat.out`); `R(x,k)` depends on the square classes mod 4.
So `L = 36` works and `phihat(h_0) = phihat_9(h_9) phihat_4(h_4)` with `h_0/36 = h_9/9 + h_4/4`.

**F3. Only the infinity cusp occurs** (COMPUTED `eb_phihat.py`, md5 e1e82717, output 5ef98ddc):
- `phihat_9(h_9) != 0` for exactly 9 residues `h_9 mod 9`, all with `lambda` not dividing `h_9` (they are the `h_9 = 2 mod 3`),
  each `|phihat_9| = 1/9`. The other 72 vanish, including every `h_9` divisible by `lambda`.
- `lambda` not dividing `h_9` makes the reduced denominator `c_F` of `lambda^2 h_0/L` exactly divisible by `lambda^2`
  (`lambda^2 h_9/9 = h_9/lambda^2`), so `3 | c = c_F k_0` and the cusp matrix is `H = I`, `d = d_0`
  (`paper2.tex:3076-3080`; `paper.tex:2129-2135`).
- `phihat_4`: for `k` in the square class of 1, nonzero at `h_4 = 0` (3/4) and the three `h_4` of 2-denominator 2 (1/4 each);
  for the other three square classes, `phihat_4(0) = 0` (the average of `R(., k)` over `(O/4)^x` is 0, COMPUTED
  `eb_counts.out`) and the 12 nonzero `h_4` all have 2-denominator 4 (1/4 each).
- Hence 9 x 4 = 36 surviving terms per row in the square class of 1, and 9 x 12 = 108 otherwise, all at the infinity cusp.
  INFERRED (it rests on F2's form of `Psi_0`), with the arithmetic COMPUTED.

**F4. The per-class twist, explicitly** (PROVED from cited lines; COMPUTED check). For a surviving term with reduced
fraction `a_F/c_F` (`a_F` primary, `paper.tex:2072-2075`), every row prime is active and `r = k_0`
(`paper2.tex:3438-3446`). Moving terms of `a` are divisible by `M^2 c_F`, so `a = a_F r` mod `M^2` (`paper.tex:2094-2098`),
and `delta' = a^{-1}` at the primes of `c_F` modulo the `M c_F`-parts (`paper.tex:2102-2112`). `D_F = lambda^3 c_F` divides
those parts (`v_lambda(M) = 12 + 4 v_lambda(L) >= 3`, and the 2-part of `D_F` is that of `c_F`). So
`delta'_F = (a_F k_0)^{-1} mod D_F` and

    vartheta(lambda^4 mu) = e( -abar_F k_0^{-2} lambda^4 mu / D_F ),   abar_F = a_F^{-1} mod D_F.

On the main block, `lambda^4 mu = lambda n`. Since a primary `k` has `k^3 = 1 mod 9` (`(1+3t)^3 = 1 + 9t + 27t^2 + 27t^3`,
PROVED), `k^{-2} = k mod 9`. Two candidate terms (`L = 36`):
- **T1a** (square class of 1; `h_0 = 8`, i.e. `h_9 = 2`, `h_4 = 0`): `a_F/c_F = -2/3`,
  `vartheta(lambda n) = e(4 k_0 n / 9)`.
- **T1b** (the other three square classes; `h_0 = 17`, i.e. `h_9 = 2`, `h_4 = 1`): `a_F/c_F = -17/12`,
  `vartheta(lambda n) = e(19 k_0^{-2} n / 36)`, with `k_0^{-2}` taken mod 36 in `O`.

Both closed forms agree with the literal `e(-delta'_F r^{-1} x / D_F)`, using exact inverses in `O/D_F`, on 300 random
`(k_0, n)` pairs: max error 2.5e-12 (T1a) and 1.2e-11 (T1b) (COMPUTED `eb_twist.py` md5 b0b2fc5b, output 9744fc0e). Both
`phihat` factors are nonzero (F3). The per-class main-run coefficient under rule T1 (D1 below) is therefore, up to the
constant `81 i`:

    beta_{k_0}(n) = gtilde_3(n) alpha(n) vartheta_{k_0}(lambda n) w(q_n / N) / sqrt(q_n),

with class = `k_0 mod 36`. `|beta|` does not depend on the class.

## 3. Final row and column counts (COMPUTED `eb_counts.py` md5 c39fd7fb, output 0db5c665)

| H | 2^8 | 2^9 | 2^10 | 2^11 | 2^12 |
|---|---|---|---|---|---|
| rows, pooled | 74 | 139 | 294 | 583 | 1145 |
| rows per class mod 9 (min-max) | 6-11 | 12-20 | 30-34 | 63-70 | 123-131 |
| rows per class mod 36 (min-max; classes present) | 1-6 (28) | 2-7 (36) | 4-14 (36) | 11-20 (36) | 24-35 (36) |
| rows in the square class of 1 mod 4 | 16 | 41 | 66 | 145 | 286 |

Columns (squarefree primary, coprime to 6, `N(n)` in `(N, 2N)`), N/H = 1, 2, 4, ..., 64: from 74 (H = 2^8, N/H = 1) to 36992
(H = 2^11, N/H = 64, and H = 2^12, N/H = 32). Full table in `eb_counts.out`. The largest column norm is below 2^18.

Consequence for protocol §2's per-class robustness run ("at the largest H and at any H where a class has at least 70
rows"): with the effective modulus 36, no class reaches 70 rows at any H in the grid. With classes mod 9 it is reached only
at H = 2^12 (and by one class at 2^11, with exactly 70). Resolved by Add.5 D2: a descriptive per-class run by `k0 mod 36` at H = 2^12 against a per-class c2 null (no 70-row requirement).

## 4. Pre-run checks (re-run from `eb_frozen_v15/`; all PASS)

The checks ran with one process, except `prepare` (8 workers), with BLAS threads pinned to 1. Outputs are in
`eb_frozen_v15/checks/`. The Gauss-sum and column cache `eb_prep_v15/cache.npz` is byte-identical to v1.4's `eb_prep/cache.npz`.

| Check | Result |
|---|---|
| C1 cubic reciprocity; C2a, C2b quadratic symbol and sextic reciprocity (1000 pairs, exact) | 0 failures |
| C3/C4 exact `|G|^2 = N`, `G^3 = -N pi` (165 primes); floating point over all 22980 primes with N < 2^18 | 0 failures; max 3.4e-13, 1.2e-12 |
| C5 bridge; C6 brute force of `gtilde_3`, hence `d_0(lambda^-3 n)` (100 composite n) | max 5.2e-16; 7.4e-14 |
| G1 exact inverses in O/D (6000) | 0 failures |
| G2 all **32** terms used (16 family terms with h9 = (2,0), h4 in L1 + L2; 16 h9-identity terms): reduced fraction, primary `a_F`, `v_lambda(c_F) = 2` | 0 failures |
| G3a twist check, driver against an independent slow literal (50-digit mpmath), **32 terms x 300 pairs**; required <= 1e-10 | max 5.0e-16 |
| G3b closed forms T1a and T1b against the driver | max 5.0e-16 |
| G4 quadratic matrix against `eb_core.symbol` (2000 pairs, exact) | 0 failures |
| G5 cached `gtilde_3` against a direct sum (60 composite columns) | max 5.9e-14 |
| G6 off-grid smoke test (H = 2^6): all 36 runs present and finite; controls only | PASS |
| **G7 (new, Add.6)** off-grid H = 2^7, N/H = 4 (37 rows, 139 columns): min over the 66 family pairs of max_h \| \|D_i\|^2 - \|D_j\|^2 \|/C; max over the 8 h9 identity families of the same deviation against fam0 | 1.504 (> 1e-6); 2.8e-15 (<= 1e-12) |
| eb_counts, eb_phihat | byte-identical to B1 (0db5c665, 5ef98ddc) |

## 5. p1 / p2 (protocol §3)

Defaults adopted, no departure: **p1** replaces only `h0`'s class and keeps the actual coefficients in every other class;
**p2** uses the c2 random-phase background (seed 21) in every class and plants `eta conj(chi_{h0}^3) |beta|` in `h0`'s class
only. Clarifications, AGREED by bb in Add.5:
- "class" means the row class mod 36 that fixes the twist (F4), not the mod 9 class of the illustration;
- c1 and c2 use one random-phase sequence per seed, shared by all classes. This is equivalent to per-class sequences in
  law, because `|beta|` is class-independent.
- Pre-registered `h0(H)`: the first row, in the order (norm, a, b), with `N(h) >= 3H/2`.

## 6. Decisions: Add.5 (D1-D3) as corrected by Add.6 §3 (protocol v1.5 §8 and §10)

The term families are fam0..fam11 (the 2-part terms). T3 is a side run, and T2 is not run. D2 is the per-class run,
`k0 mod 36` at H = 2^12. D3: the R-terms replace the second cusp, and Dunn-Radziwill is not fetched. F2 is CONFIRMED and
CITED-READ.

## 7. The frozen set (`B/eb_frozen_v15/`, read-only; `MANIFEST.md5` md5 94d54ecfc1a41cdf6e602d6bd24a73f2)

| File | md5 |
|---|---|
| `eb_core.py` | 947ddcdc3141bebc9e5f2f604450e49b (unchanged) |
| `eb_grid.py` | 591ae712d84423acb285634abf8fe45c |
| `eb_decide.py` | 835d3a3ed13a7e2c927fcd0fc6aa0963 |
| `eb_checks.py` | ff783e2b7819017e800c2ae16b62be98 (unchanged) |
| `eb_checks_grid.py` | bf3938dc61a5b0c2819491b6aedbafe6 |
| `eb_counts.py`, `eb_phihat.py`, `eb_twist.py` | c39fd7fb, e1e82717, b0b2fc5b (unchanged) |
| `eb_grid_spec.json` | 91230b426bb4d969f870f062a81254c4 |
| `checks/eb_checks.out`, `checks/eb_checks_grid.out`, `checks/prepare.out` | 15856556, 6b051804, 82c81e01 |
| `../E_B_PROTOCOL.md` v1.5 | 13877d3a19939674625b614b6d2af91e |
| `../eb_prep_v15/cache.npz` | f179543ce29d87bb5666c7b8f3d8ca9f |

**Runs per cell, unchanged apart from the families:**
- fam0..fam11 and h9id1..h9id8 (the identity check);
- T3;
- c1 (seeds 1-5), c2 (seeds 11-15), p1, and p2 at eta 0.03, 0.1 and 0.3 (seed 21);
- the cube completion (fam0) with its own c2.

**The grid:** 34 cells, with rows 74 / 139 / 294 / 583 / 1145. At most 8 workers.

**Stage 2:** the command is in `eb_grid_spec.json`. Stage 2 runs from `eb_frozen_v15/`, and writes `OUTPUTS_MD5.txt`
before `eb_decide.py`. The v1.4 record is `B/eb_frozen/` (MANIFEST 055f2105).
