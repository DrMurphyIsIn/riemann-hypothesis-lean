# C0 loss ledger: where the QRH exponent 7/8 comes from, and what could move it

Date: 2026-10-07. Author: teammate C0 "exponent-reader" (read-only on all sources; no Lean builds; nothing pushed).

`conjecture1_proved = False`. Nothing here is a theorem. Every "would give" below is conditional on a
stated hypothesis and on my reconstruction of the paper's bookkeeping, which I validated against the
paper's own numbers (section 1.4) but did not prove.

Sources, cited by line:
- `paper.tex:N` means `[local path]`.
- `paper2.tex:N` means the October-5 paper's `build/paper2.tex`.
- Lean paths are under `[local path]`.
- Scripts and their saved outputs are in `C/scripts/`. Every number quoted here is printed by one of them.

---

## 0. Summary

**Headline.** With the paper's own lemmas, re-optimising the geometry gains nothing measurable: the best
boundary my model finds is 0.87498, against the published 7/8. The architecture has two floors I can derive
exactly:

| Floor | Value | What fixes it |
| --- | --- | --- |
| Proved low-side lemmas, any high side | 13/15 = 0.86667 | reflected-energy range `M + ell <= 1` together with `2M >= 1 + 3 ell` |
| Every input idealised except sixth-power sparsity | 5/6 = 0.83333 | `sigma_low = 5/6 + (M - 2 ell)/12 + excess/2` and the rescaling constraint `M >= 2 ell` |

Neither floor reaches the Polymath target. At 5/6 our corollary gives `Lambda <= 2(1/3)^2 = 2/9 = 0.2222`,
which is just above 0.22. A half-plane with `theta < 0.83166` is therefore out of reach of this architecture
as I read it.

**Only one specified input reaches below 0.85.** It is a `K + D` sextic large sieve with no `(KD)^{2/3}` term,
applied to the *unreflected* completed row. That is the higher-order large-sieve conjecture, which is open
as far as I know. Under it, the model gives `theta = 11/12 - ell/12`, which equals 0.85 at prime length
`ell = 0.8`. That is about five times the paper's `ell = 1/6`, in a regime where the paper's high-side
side-conditions were never checked.

**Corrections to the prior analysis** (`PART_A_RH.md` section 1.7):
- **Bottleneck (1)**, the fourth-moment lemma for `kappa >= 3/4`, does not bind. For any target below 7/8
  the lemma can be run at `kappa = 3/4`, because its hypothesis is only `beta_* <= (1+kappa)/2`.
- **Bottleneck (4)**, the principal Euler region `Re s >= 7/8`, does not bind. The paper's own local bounds
  give holomorphy for `Re s > 2/3`.
- **Bottlenecks (2), (3) and (5)** cost nothing at the published point.

**Gate recommendation: NO-GO.** Close thread C with this ledger. See section 6.

| # | Bottleneck | Where | Binding inequality | Cost at 7/8 | Class | Best theta if fixed |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | plain fourth moment, `kappa in [3/4,1]` | Lemma `lem:plain`, `paper.tex:12531` | `n1+n2+6 kappa z <= M`, hypothesis `beta_* <= (1+kappa)/2` | 0 | not binding | n/a (run at `kappa = 3/4`) |
| 2 | prime supply | Prop `prop:detector-counts`, `paper.tex:15195,15382,16271` | `ell/d > 7/37`; margin `8/39 - 7/37 = 23/1443` | 0 | not binding | n/a |
| 3 | endpoint certificate | Lemma `lem:balanced-endpoint`, `paper.tex:15994` | `-E* >= 49/440640`; true minimum 2.2815e-4 | slack about 2e-4 in E(h) | computation specified | 0.87498 (gain under 1e-4) |
| 4 | principal Euler region `D_2` | Lemma `lem:local-euler`, `paper.tex:4010,5571` | normal convergence of `Q^{4-6x-6z}` needs `x > 2/3` at `z = 1/6` | 0 | computation specified (cheap) | n/a; extends to `Re s > 2/3` |
| 5 | `(KD)^{2/3}` in the sextic sieve | Lemma `lem:sextic-large-sieve`, `paper.tex:4707`; Prop `prop:sextic-row-count`, `paper.tex:5181` | `R_I` branch `4/3 - delta`; unreflected energy | 0 at both published points | specified, but an open conjecture | `11/12 - ell/12`: 0.85 at `ell = 0.8`, limit 5/6 (high side extrapolated) |
| 6 | reflected-energy range (new) | Lemma `lem:reflected-energy`, `paper.tex:7746`; application `paper.tex:8246-8325` | `M + ell <= 1` (dual not longer than row) and `2M >= 1 + 3 ell` | defines the 13/15 floor | structural | 13/15 even with ideal row counts |
| 7 | floor-bin trivial count (new) | `paper.tex:15726` eq. `common-high-exponent`; floor bound `paper.tex:15846` | `(1-l_y)/2 + 5h/6 - ell/2 <= sigma0` | slack 1/48 at 7/8 | structural; no row count can help | meets #6 at the triple point `ell = 1/5`, `M = 4/5`: 13/15 |
| 8 | sixth-power sparsity (new framing) | residue of `zeta_F(6z)` at `z = 1/6`, `paper.tex:5583`; Gram `P_a^{1/6}`, `paper.tex:8534`; amplification `alpha = 5/6`, `paper.tex:12362` | `sigma_low >= 5/6` | the reason for 7/8 | structural | 5/6 = 1 - 1/k |

---

## 1. Exponent bookkeeping, re-derived

### 1.1 The Mellin exponent C(s)

The high representation (`paper.tex:5583-5615`, Definition `def:stage-high-data`) carries the weight

```
W(X,Y,Z; s,w,z) = X^{1/2 - z} Z^{s+z-1} Y^{w-1} e^{(s+z-1)^2} M(z) What_1(w),   X = Z^{l_x}, Y = Z^{l_y}.
```

The principal signal comes from two poles: `zeta_F^S(w)` at `w = 1` and `zeta_F^S(6z)` at `z = 1/6`. The `1/6`
here is the sixth-power frequency `u a^6`. The compensation slots of total length `ell` contribute `Z^{ell z}`
(`paper.tex:15560-15580`, with `A_T(Z) = (-1)^K Z^{-ell/6} prod S_i`). At the residue point:

```
C(s) = s + l_x(1/2 - 1/6) + (1/6 - 1) + ell/6 = s + l_x/2 - 1 + h/6,   h := 1 - l_x + ell.
```

This is `paper.tex:5590` exactly. It gives `C_I = s - 2/3` and `C_II = s - 11/16`; the check is in
`exact_bookkeeping.py`, section 1. **Lemma that pins it:** Lemma `lem:local-euler` (`paper.tex:4010`) supplies
the scalar quotient `zeta_F^S(6z) L^S(w,.) / L^S(s,.)`. Lemma `lem:principal-residue-interface` turns the
residues into `c_S f_eta`.

`h` is the dual row length: rows `u` live at norms up to about `Z^h` (`paper.tex:15853-15919`).

### 1.2 The low exponent l_x/2 + b/12

The compensated low estimate (Prop `prop:probe-low`, `paper.tex:8564`) applies Cauchy-Schwarz to two inputs.
Write `M = l_x + l_y`, `b = l_y - l_x` and `P_a = Y/X = Z^b`.

- **Additive Gram bound** (Prop `prop:probe-gram`, `paper.tex:8341`):
  `sum |A_m|^2 << (Q/Y')(1 + P_a^{1/6} + P_a^2/Y')`. The `P_a^{1/6}` comes from the *exceptional
  frequencies* `k = a_1^6 e` (`paper.tex:8534-8557`). That is sixth-power sparsity again.
- **Reflected row energy** (Lemma `lem:probe-row-norm`, `paper.tex:8106`): `sum |B_m|^2 << Z^{M' + excess}`.

For a rescaled subset of length `d` in `[0, ell]` the tuple bound is `X'^{1/2} P_a^{1/12} Z^{excess/2}`. The
tuple count and the `q^{-3/2}` weights add `f(d) = -d` (`paper.tex:8628`). So the low exponent is

```
L = max over d in [0,ell] of  l_x/2 - d + (1/2) max(b/6, 2b - (l_y - d)) + (1/2) excess(d).
```

### 1.3 The boundary identity, and where b and h come from

Setting `C(sigma0) = L` with no excess and the Gram term at `b/6`:

```
sigma0 = 1 - h/6 + b/12 = 5/6 + M/12 - ell/6        (exact_bookkeeping.py, section 2)
```

Three consequences follow.

- **The asymmetry b cancels.** For fixed `M` and `ell`, the low side does not depend on `b`. Moving mass from
  `l_x` to `l_y` costs `b/12` in the low bound and saves exactly `b/12` in `C`. So `b` is a free parameter that
  only the high side sees. Part II's `b = 1/8` is pinned by the high side and the Gram range, not by the low side.
- **h is a function of M, b and ell.** It is `h = 1 - (M - b)/2 + ell`. Part II takes `M + ell = 1`, the largest
  `M` the reflected-energy application allows (section 3, item 6). That gives `sigma0 = 11/12 - ell/4`, and
  `ell = 1/6` gives 7/8.
- **Which lemma pins each value.**
  - `ell = 1/6`: the endpoint certificate. At `ell > 1/6` the actual row counts make the high side fail; see
    scenario A in section 4.
  - `M = 1 - ell`: the dual-length step in the reflected-energy application (`paper.tex:8246`,
    "Since M' + ell' - 1 = -3d").
  - `b = 1/8`: the high side, inside the Gram range `l_y - d - 11b/6 >= 1/12` (`paper.tex:8600`).

### 1.4 The high exponent, reconstructed in general form

Lemma `lem:high-bin` (`paper.tex:15726`) gives, relative to `C(sigma0)`, on the contour `Re z = 17/50`:

```
E(d) = a - sigma0 + h(17/50 - 1/6) - a l_y - ell/2 + q ell + d (R + delta/2 - 17/50),   a = (1+delta)/2.
```

Here `R` is the row-count exponent and `q <= delta/2` is the prime-amplitude mean. The requirement is
`E(d) <= beta_* - sigma0` for every live bin `delta <= 2 beta_* - 1`.

I re-derived this from `W`, the numerator bound `U^{delta/2}` and the slot sizes `P^{z - 1/2 + g}`. It
reproduces the paper's second line `C0 + 2 delta/3 + q/6 - h(1-R) + ...` with `C0 = -1/48`; the check is in
`exact_bookkeeping.py`, section 7.

The row counts `R` were rebuilt from their ingredients in `geometry_lp.py`:
- the witnesses, Prop `prop:detector-witness` (`paper.tex:4510`);
- the marked and plain moments, at capacities `(1-r)/2` and `(1-2m)/(6 kappa)`;
- sixth-power amplification `e(r) = max(1, (1+5r)/6)`.

The rebuilt counts match the paper's closed form `R_*` (`paper.tex:15994-16010`) to within 1e-4 at every test
point (`check_count.out`).

**Validation of the whole model:**

| Published point | Model `sigma_low` | Model `sigma_high` | Comment |
| --- | --- | --- | --- |
| Part II | 0.875000 | 0.87488 | the high side has 1.2e-4 of room, consistent with the certificate |
| Part I | 0.916667 | 0.7082 | the high side has about 0.2 of slack, so Part I is pinned by its low side alone |

---

## 2. Independent checks of numeric claims

All checks are exact (sympy) or at 30-digit precision (mpmath), in `exact_bookkeeping.py`.

- **Endpoint certificate identity** (`paper.tex:16047`): verified symbolically.
- **True minimum of `-E*`** on `delta in [0, 5/6]`, `y in [0, 1/2]`: about 2.2815e-4.
  - It is attained on the edge `y = 0` (`x = 1/2`), at `delta` about 0.3875.
  - The exact value is an algebraic number with a `sqrt(16354)` factor.
  - The stated bound 49/440640 = 1.1120e-4 is valid but loose by a factor of about 2. This confirms
    PART_A's figure of 2.28e-4.
- **Other stated margins, all exact:**
  - prime supply `23/1443`;
  - small-row constant `-79/800`;
  - Gram margin `1/12`;
  - extension `zeta < 1/48`;
  - `C0 = -1/48`.
- **Paper 2's 11/12** (`paper2.tex:216-248`): `|A_1|^2 << D H^{5/6} + D^2 H^{-1/3}` balances at `H = D` to give
  `D^{11/12}`. I generalised this to `2j`-th moments; see section 5.1.

---

## 3. The bottlenecks, one by one

For each item: location, the exact inequality that binds, its exponent cost, and its k-dependence.

### (1) Fourth moment stated only for kappa >= 3/4

- **Location:** Lemma `lem:plain` (`paper.tex:12531-12575`).
- **Statement:** for `z > 0` the bound `<< Z^{M+eps}` holds when `n1 + n2 + 6 kappa z <= M`.
- **Hypothesis:** if `kappa < 1`, it assumes `beta_* <= (1+kappa)/2`. The range is `3/4 <= kappa <= 1`.
- **Use:** the plain capacity is `z_P(m) = (1-2m)/(6 kappa)` (`paper.tex:15177`).

**Cost: zero for any boundary below 7/8.**
- To attack `sigma0 < 7/8`, one may assume `beta_* <= 7/8`, since Part II already excludes larger `beta_*`.
- Then `kappa = 3/4` satisfies the lemma's hypothesis `beta_* <= (1+kappa)/2 = 7/8`.
- The capacity becomes the paper's own baseline `2(1-2m)/9`, and the `Delta/4` capacity loss
  (`paper.tex:15402`) disappears.
- The bin ceiling `delta <= 2 beta_* - 1 < 3/4` is compatible.
- A version for `kappa < 3/4` would *raise* capacity slightly (`1/(6 kappa)`). In the range of interest
  (`kappa` about 0.74) the change is under 2 percent of the capacity, which is negligible.
- **Class:** not a bottleneck. PART_A's claim that "a lower boundary needs this lemma re-proved for
  `kappa < 3/4`" is unnecessary as stated.

**k-dependence.**
- The `6` in `6 kappa z` and the induction threshold `A <= 5M/6` (`paper.tex:12594`, "sixth-power form" of the
  Theta-inducing rows) look like `k` and `(k-1)/k`.
- That is a pattern match, not a derivation. The induction is about 2,500 lines and I did not re-derive it for
  other `k`.

### (2) Prime supply

- **Location:** Prop `prop:detector-counts` (`paper.tex:15185-15195`); margins at `paper.tex:15382, 16116, 16271`.
- **Binding inequality:** the inverse capacity is at most `(1 - r_*)/2` with `r_* >= 23/37`, so selection
  needs `ell/d > 7/37`. At `d = h`: `ell/h = 8/39`, a margin of 23/1443. Exact check done.
- **Cost:** zero at the published point; it is a feasibility margin. In every re-optimised geometry with
  `ell >= 1/6` the supply only grows. My model enforces it explicitly as `min(capacity, ell/d)`.
- **k-dependence:**
  - `23/37` comes from `r_*(1) = (2 - 13x/9)/(3 - 17x/9)`, which involves `2/9 = 1/(6 kappa)` and `alpha = 5/6`.
  - For general `k` it would be `r_*(1)` with `2/9 -> 1/(k kappa)` and `alpha -> 1 - 1/k`, *if* the moments
    generalise verbatim. Not derived.
- **Class:** not binding.

### (3) Near-critical endpoint certificate

- **Location:** Lemma `lem:balanced-endpoint` (`paper.tex:15994-16068`) and its use at `paper.tex:16104`.
- **Binding inequality:** `E(h) <= -49/440640`, uniformly in `delta <= 5/6` and amplitude `x`. The true worst
  case is -2.2815e-4.
- **Exponent cost:** none. It is slack. Spending the whole slack on geometry moves `sigma0` by under 1e-4.
  - The local search ("A base (paper lemmas), local" in `optimize_v2.out`) finds 0.87498 at
    `ell = 0.1667, M = 0.8332, b = 0.111`. That is a gain of 2e-5, inside my model's grid error of about 1e-4.
- **k-dependence:** the polynomial certificate is specific to `k = 6`.
- **Class:** computation specified (re-run the certificate at a perturbed geometry). Its effect is nil.

### (4) Principal Euler region requires Re s >= 7/8

- **Location:** Lemma `lem:local-euler`, region (two) `x_r >= 7/8, z_r >= 33/200, w_r >= 19/20`
  (`paper.tex:4056`). It is used for `H_eta` holomorphic with `|H_eta - 1| <= 1/2` on `Re s > 7/8`
  (`paper.tex:5520-5530`).
- **Binding inequality.** For the principal row `u = 1` every prime is good. The defect is bounded by
  `|E_p| << Q^{4 - 6x_r - 6z_r} + Q^{1 - x_r - w_r - 6z_r}` (`paper.tex:4149-4151`).
  - Normal convergence needs `4 - 6x_r - 6z_r < -1`.
  - Near the residue `z = 1/6` this is `x_r > 2/3`.
  - At `z_r = 33/200`, the contour used to pass the pole, it is `x_r > 0.6683`.
  - The other terms `DV, DW, VW` are at most `Q^{-5/3}` there.
  - The paper chose 7/8 because that was the boundary it needed, not because the estimate stops there.
- **Cost:** zero for any target `sigma0 > 0.67`. Extending the region is a short recomputation of the same
  exponents.
- **k-dependence:** the exponent `4 - 6x - 6z` comes from the family `t = 6r + 6` in the local table
  (`paper.tex:4086`). For general `k` I would *guess* `x > 1 - 2/k` at `z = 1/k`. Not derived.
- **Class:** computation specified and cheap, but irrelevant until something else moves.

### (5) The (KD)^{2/3} loss in the sextic large sieve

- **Location:** Lemma `lem:sextic-large-sieve` (`paper.tex:4707`): `K + D + (KD)^{2/3}`, by the
  Blomer-Goldmakher-Louvel recursion.
- **Its only use** is the Part I row envelope (`paper.tex:5181`):
  `R_I(delta) = min{1, max(1 - delta/2, 4/3 - delta)}`.
  - The `4/3 - delta` branch is the third entry of `e_o(r)` (`paper.tex:5379-5420`).
  - The `1 - delta/2` branch is the powerful-part count `V^{1/2}`.
  - With a `K + D` sieve, `R_I = min(1, 1 - delta/2)`.
- **High-side cost: zero at both published points.** Part I's high side has about 0.2 of slack. Part II uses
  the witness counts of Prop `prop:detector-counts`, which are better than `R_I` wherever it matters.
  - The `nosieve23` scenarios in `optimize_refine.out` and `optimize_v2.out` give identical optima with and
    without the `(KD)^{2/3}` term.
- **Where it really costs: the low side.**
  - Reflection exists to turn the dual twist quadratic, so that the Goldmakher-Louvel sieve `M + L` applies
    (`paper2.tex:409-420`, "Crucially, this avoids the additional term `(ML)^{2/3}`").
  - Reflection only helps while the dual is not longer than the row. The application needs `M + ell <= 1`;
    see item 6.
  - Beyond that range the natural input is the sextic sieve on the *unreflected* completed row: `Z^{M'}` rows,
    columns of length `N' = Z^{1+ell'}`.
- **Low-side excess under BGL.** It is `max(0, N'-M', (2N'-M')/3)`. In my model it yields `sigma0 >= 1` along
  that whole branch, so it is useless ("B BGL unreflected" in `optimize_v3.out`).
- **Low-side excess under a K + D sextic sieve.** It is `max(0, N'-M')`. On `M = 1 + ell` the boundary is
  `sigma0 = 11/12 - ell/12` ("C K+D sieve" in `optimize_v3.out`):

  | `ell` | `sigma0` |
  | --- | --- |
  | 0.5 | 0.875 |
  | 0.7 | 0.8583 |
  | 0.8 | 0.8500 |
  | 0.9 | 0.8418 |
  | 1.0 | 0.8333 = 5/6 |

  It stops at `ell = 1` because `X' >= 1` needs `l_x = (1+ell)/2 >= ell`.
- **Caveats, which make the high side of this scenario a hand-wave:**
  - (i) The unreflected energy model ignores cube factors `n^3` and powerful rows. I checked heuristically that
    the principal sixth-power rows (Heath-Brown-Patterson size `N^{5/6}` sums) and the cube and square rows
    (cubic and quadratic sieves) stay below the main term on `M = 1 + ell`. This assumes `K + D` cubic sieves
    too. Not a proof.
  - (ii) The high side in my model never binds on this branch: `sigma_high` reaches its floor 0.5, because
    large `ell` and `l_x = l_y` about `(1+ell)/2` make `E(d)` very negative.
  - (iii) The paper verified its compensation errors, slot mesh, normaliser and Gram ranges only at
    `ell = 1/6`. Extrapolating them to `ell = 0.8` is not verified.
- **k-dependence:** the BGL sieve is stated for every order `n >= 3` with the same `(KD)^{2/3}`, so the
  `4/3 - delta` branch is `k`-independent. The `K + D` conjecture for `n >= 3` is open as far as I know. The
  quadratic case `n = 2` is Heath-Brown's theorem.
- **Class:** the low-side input is specified (a concrete inequality), but its truth is an open conjecture. The
  high-side extension is a hand-wave.

### (6) New: the reflected-energy range

- **Location:** Lemma `lem:reflected-energy` (`paper.tex:7746-7790`); its application in Lemma
  `lem:probe-row-norm` (`paper.tex:8246-8325`).
- **Binding inequalities:**
  - The excess at rescaled length `d` is `((1 + 3 ell - 2M + d)/4)_+`. It vanishes for every `d` iff
    `2M >= 1 + 3 ell`.
  - The derivation needs `max(H, v + ell_b) = H`, which needs `M' + ell' <= 1`, i.e. `M + ell <= 1` at `d = 0`.
    The lemma itself has no such hypothesis; the application does.
- **Consequence:** `ell <= 1/5`, and the low side satisfies `sigma_low >= 7/8 - ell/24 >= 13/15`, attained at
  `ell = 1/5`, `M = 4/5` (`exact_bookkeeping.py`, section 4).
  - At Part II's `ell = 1/6` the low side alone could reach 125/144 = 0.8681 with `M = 3/4`.
  - The paper does not use this because the high side wants large `M` (small `h`).
- **Class:** structural for the proved inputs. Moving it needs a new energy bound in the regime
  `M + ell > 1`. Item (5) is one such bound; any other bound for that regime would be a new idea, i.e. a
  hand-wave.

### (7) New: the floor-bin trivial count

- **Location:** at the detector floor `a = 51/100` there is no zero witness, so the count is the trivial
  `R = 1` (`paper.tex:5442-5446, 15846`).
- **Binding inequality:** letting `delta -> 0` in `E(h)` gives `(1 - l_y)/2 + 5h/6 - ell/2 <= sigma0`. In
  `(M, b, ell)` coordinates this is `sigma0 >= 4/3 - 2M/3 + b/6 + ell/3` (`floor_analysis.py`). At Part II it
  equals `7/8 - 1/48`, which is exactly `C0`.
- **Consequence:** no improvement to zero counting, moments or sieves can touch this line.
  - Balanced against the clean low side at `b = 0`: `M = 2(1+ell)/3`, `sigma0 = 8/9 - ell/9`.
  - With item 6 this meets at the triple point `ell = 1/5`, `M = 4/5`, `sigma0 = 13/15`. All three constraints
    are tight simultaneously.
  - Scenario D (ideal counts `R = 1 - delta`, proved low side) gives 0.8701, or 0.8690 with a lower detector floor (`optimize_v3.out`),
    above 13/15 because the floor bin's own `delta0` costs about `3 delta0/4`.
- **k-dependence:** `5h/6 = h(1 - 1/k)`.
- **Class:** structural. Beating it would need cancellation *across rows* at the floor, i.e. a first moment
  of `L(w, chi(u))` over the sextic row family. That is a hand-wave, and it is close to the original problem.

### (8) New framing: sixth-power sparsity is the whole loss

- **The `1/6` enters four times:**
  - the principal residue `z = 1/6`, giving `h/6` in `C`;
  - the Gram exceptional frequencies `a_1^6 e`, giving `b/12` in the low exponent;
  - the amplification slope `alpha = 5/6` (`paper.tex:12362`);
  - `5h/6` at the floor bin.
- **What survives in the low side:** with `M = 2 l_x + b >= 2 ell` (rescaling: `X' = X/Z^d >= 1` for every
  subset, `paper.tex:8587-8600`),

  ```
  sigma_low = 5/6 + (M - 2 ell)/12 + excess/2  >=  5/6.
  ```

  So even a perfect energy bound and perfect row counts stop at 5/6 ("G" and "H" scenarios in
  `optimize_v2.out`).
- **Paper 2's route** stops at 11/12 for the analogous reason (section 5.1).

---

## 4. Re-optimised geometry: scenario table

`sigma0 = max(sigma_low, sigma_high)`, minimised over `(ell, M, b)` with `b >= 0`, `l_x, l_y >= ell` and the
small-row condition. The live bins are `delta <= 3/4` when `sigma0 < 7/8`, because Part II gives
`beta_* <= 7/8`.

| Scenario | Inputs | Best `sigma0` | Geometry `(ell, M, b)` | Class |
| --- | --- | --- | --- | --- |
| A | paper's lemmas exactly | 0.87498 | (0.1667, 0.833, 0.111) | proved inputs; the gain is within grid error |
| A, `ell = 0` | Part I machinery plus Part II no-slot counts | 0.8950 | (0, 0.74, 0.01) | proved inputs; a better Part I than 11/12, but worse than 7/8 |
| B | A + BGL sieve on the unreflected row | 0.87498 | as A | proved inputs; no help |
| C | A + `K + D` sextic sieve (open) | `11/12 - ell/12`; 0.8500 at `ell = 0.8`; limit 5/6 | `M = 1 + ell`, `b` about 0 | specified-conditional; high side extrapolated |
| D | ideal counts `R = 1 - delta`, proved low side | 0.8701 at the paper's `delta0 = 1/50`; 0.8690 at `delta0 = 1/1000` (floor 13/15) | (0.18, 0.79, 0) | hypothetical counts; capped by #6 and #7 |
| G/H | perfect low side (with or without ideal counts) | 0.83333 = 5/6 | `M = 2 ell` | architecture floor |

The `A, ell = 0` row is "Part I re-optimised": `l_x` about `l_y` about 0.37, using the plain lemma's zero-slot
case and amplification. It is a curiosity only; Part II already gives 7/8.

**Best theta reached by any specified improvement:**

| Inputs | Best theta | Status |
| --- | --- | --- |
| Proved inputs only | 7/8 | effectively unchanged |
| An open but concrete conjecture (`K + D` sextic sieve) | 0.85 at `ell = 0.8`, tending to 5/6 | the needed high-side extension is unverified |

The corresponding de Bruijn-Newman bounds, from `Lambda <= 2(theta - 1/2)^2`:

| theta | Lambda bound |
| --- | --- |
| 7/8 | 9/32 = 0.28125 |
| 13/15 | 121/450 = 0.2689 |
| 0.85 | 0.245 |
| 5/6 | 2/9 = 0.2222 |

All of these are above 0.22.

---

## 5. Dependence on the reciprocity degree k, and the quadratic case

### 5.1 Clean general-k statements

- **Paper 2's route** (mean square plus k-th-power amplification). The rows `u = p^k` reproduce `A_1`, and
  there are about `H^{1/k}` of them. With a `2j`-th moment at its large-sieve-optimal size `D^j(H + D^j)`:

  ```
  |A_1|^{2j} << D^j (H + D^j) H^{-1/k}   =>   A_1 << D^{1 - 1/(2k)}  at the optimum H = D^j, for every j.
  ```

  So the deficit `1/(2k)` is independent of the moment order (`moment_cap.py`). Higher moments cannot help.
  For `k = 6` this is 11/12. The bound needs `H >= D^j`, because square-root cancellation on average fails
  below that, so it is sharp for the method.
- **Part I / Part II boundary**, if every lemma generalised with `6 -> k`:
  - the boundary is `sigma0 = 1 - (1 + ell - M/2)/k`;
  - at the published `(M, ell) = (5/6, 1/6)` this is `1 - 3/(4k)`;
  - with all other inputs idealised, the architecture floor is `1 - 1/k`.

  | k | Paper 2 route `1 - 1/(2k)` | Architecture floor `1 - 1/k` |
  | --- | --- | --- |
  | 2 | 3/4 | 1/2 |
  | 3 | 5/6 | 2/3 |
  | 4 | 7/8 | 3/4 |
  | 6 | 11/12 | 5/6 |

  So **smaller k is the direction that would help**, and larger `k` (10, 14, ...) only hurts. These general-`k`
  formulas are hypothetical: they assume the theta and reflection machinery exists for that `k`. It does not;
  see section 5.2.

### 5.2 Why k = 6 is forced, and where k = 2 breaks

The mechanism needs two things at once (`paper2.tex:301-420`, Steps 3-4).

**(a) Mobius must be absorbed.** After Poisson summation in the row `u`, the dual coefficients are
`mu(n) gamma_{-1}(n)`, where `gamma_{-1}` is an order-`k` Gauss sum. For `k = 2m`, Hasse-Davenport duplication
with the quadratic character gives

```
gamma_{-1} gamma_{m-1} = (ray) gamma_{-2} gamma_m
```

up to ray-class factors.
- For `m = 3` this rewrites `mu(n) gamma_{-1}(n)` as a ray-class factor times the *cubic* Gauss sum
  `gamma_2(n)`. The Mobius sign comes from the Jacobi sum in the primary normalisation. This is the identity
  `mu(n) gamma_{-1}(n) = chi_n(-1) G(n)^{-1} alphabar(n) gamma_2(n)` (`paper2.tex:322`).
- For `m = 2` (`k = 4`) the relation degenerates to `|g|^2 = |g|^2`: it carries no information.
- For `m = 1` (`k = 2`) the order-1 "Gauss sum" is the Ramanujan sum `c_n(1) = mu(n)`, so nothing is absorbed.
- For odd `k` there is no quadratic character in the family, so duplication is unavailable and `mu`
  survives. This rules out `k = 3`.

**(b) The absorbed coefficient must be a theta coefficient with a known formula.**
- Patterson's formula `c_theta(n b^3) = 3^{5/2}|b| chibar_n(lambda)^2 gamma_2(n)` identifies cubic Gauss sums
  with Fourier coefficients of Kubota's cubic theta (`paper2.tex:363`). Automorphy then reflects the
  completed sum.
- To my knowledge, explicit squarefree-index coefficients of the `m`-fold metaplectic theta on `GL_2` are known
  only for `m = 2, 3`. This is the Kazhdan-Patterson uniqueness of the Whittaker model, which holds for
  `GL_2` only when `m <= 3`.
- So `k = 2m` with odd `m >= 5` fails at (b), and would have worse sparsity anyway.
- I did not check this against a source; the lit cache has no entry for it.

**The quadratic case, k = 2.** It breaks at Step 3 to 4, the completed reflection, not at the large sieve.
- After Poisson summation, `mu(n)` times the quadratic Gauss sum is `mu(n)` times a ray-class constant. So the
  dual family `B_h = sum mu(n) eps_n (h/n)` is again a Mobius sum twisted by quadratic characters: Poisson
  summation is an involution on this family.
- The only theta available is the classical one, whose coefficients are supported on squares. Its
  transformation law is Poisson summation itself, so no "reflection" makes progress.
- The quadratic large sieve exists in sharp `K + D` form (Heath-Brown; Goldmakher-Louvel over number fields),
  but only for squarefree rows. The required bound
  `sum_{u <= H} |A_u|^2 << D^{1+eps} H` must include the square rows `u = j^2`, which contribute about
  `H^{1/2}|A_1|^2`. So that bound is equivalent to `A_1 << D^{3/4}`, which is the conclusion itself: the route
  is circular.
- For `k = 6` the cubic theta breaks this circularity. Its residue is the sparse `X^{5/6}` term
  (Heath-Brown-Patterson), and the reflected twist becomes quadratic over squarefree indices.
- **Answer to the brief:** the failure is a missing completed reflection, which is the same thing as the lack
  of a cubic Gauss-sum phase. It is not a missing large-sieve input. Supplying the reflection would be a
  hand-wave; I know of no candidate.

---

## 6. Gate recommendation

**NO-GO for thread C. Close it with this ledger.**

The gate asks for "a specified computation moving the threshold below 0.85". Read strictly, scenario C
qualifies on paper. It does not survive scrutiny, for three reasons:

1. **Its key input is an open problem.** The `K + D` higher-order large sieve for sextic characters is a known
   open conjecture, not a computation the team can carry out. A Phase-1 memo could only produce a conditional
   statement.
2. **Its high side is unverified.** It needs the paper's high-side machinery at prime length `ell >= 0.8`,
   about five times the verified value. The paper's compensation-error, mesh and normaliser checks exist only
   at `ell = 1/6`.
3. **Success would not reach the motivating target.** Even a full success stops at the architecture floor 5/6,
   giving `Lambda <= 2/9 > 0.22`. Every idealisation I tried agrees on this.

Everything that uses only proved inputs is stuck at 7/8 to within 1e-4.

**Durable results worth keeping:**
- the identity `sigma0 = 5/6 + (M - 2 ell)/12 + excess/2`, with `b` dropping out;
- the floors 13/15 (proved inputs) and 5/6 (architecture);
- the corrections to PART_A about bottlenecks (1) and (4);
- the explanation of why `k = 6` is forced and `k = 2` is circular.

**If the lead wants a cheap follow-up,** a one-page conditional note is possible without any Lean: "`K + D`
sextic sieve implies `11/12 - ell/12`". It would first need the compensation-error section (`paper.tex:8651-9209`)
re-checked at large `ell`. I do not recommend it for the Lambda goal.

## 7. Uncertainty register

- The general-form high exponent and the row-count rebuild are my reconstruction. They are validated at the
  two published points and against `R_*` to 1e-4, but not proved.
- The low side outside `M + ell <= 1` is modelled only by the sieve heuristics in item (5). Cube factors and
  powerful rows are handled heuristically.
- Small-row, large-row, extension (`d` in `(h, h + zeta]`) and principal margins are checked only through the
  small-row constant and positivity of slopes. The principal margins `m_w = l_y/20` and `m_z = h/600` grow
  with the geometry, so they should not bind.
- The general-k statements in 5.1 assume verbatim generalisation of k = 6 lemmas that do not exist for other
  `k`.
- The Kazhdan-Patterson statement is from memory; the lit cache has no entry for it.
- The Lean development hard-codes the published geometry: slot sum 1/6, 13/16, 49/440640, 63/800, 7/1200
  (`ParametersHighData.lean`, `Endpoint.lean`). So none of these re-optimisations has any Lean support.
- `HighData.κ` in `ParametersHighData.lean` is a loss-budget parameter in `detector_budget`, not the paper's
  `kappa = 2 beta_* - 1`. The paper's `kappa` is `kappaPlain = 3/4 + 2 Delta`
  (`Moments/DetectorPlainMomentParameters.lean:22`).

## 8. Files

| File | What it does |
| --- | --- |
| `scripts/exact_bookkeeping.py` (.out) | sympy: C(s), the boundary identity, energy excess, low floor, k-table, certificate identity and true minimum, stated margins |
| `scripts/floor_analysis.py` (.out) | trivial-count line, triple point 13/15, architecture floor `1 - 1/k`, Lambda values |
| `scripts/moment_cap.py` (.out) | paper-2 deficit `1/(2k)` is independent of the moment order |
| `scripts/geometry_lp.py` (.out) | the generalised exponent model and its validation at Parts I and II |
| `scripts/check_count.py` (.out) | rebuilt row counts against the paper's `R_*` |
| `scripts/optimize_geometry.py`, `optimize_refine.py`, `optimize_v2.py`, `optimize_v3.py` (.out) | scenario searches A to H |

---

## Addendum (2026-10-11): the inherent row term in scenario C

Prompted by a challenge from session [owner]-23 (`followups/defaveri_vs_row_family.md`).
Sections 0-8 above are left unchanged; this addendum supersedes their scenario C numbers.

**1. The probe rows are unrestricted. Confirmed.**
- In the general probe (`paper.tex:3397-3412`) the row sum is `sum_{m in O}`, weighted by `xi(m)`. The paper
  states only that "the masks in this definition remove nonunits at S". No squarefree or sixth-power-free
  condition is imposed.
- Lemma `lem:probe-row-norm` (`paper.tex:8106-8110`) bounds `sum_{0<q_m<<Q} |B^J_m|^2` over all those rows.

**2. Consequence for the K + D scenario.**
- The sieve is stated over sixth-power-free rows. To reach all rows, write `m = m_1 m_2^6`. Then
  `chi_A(m_2^6) = 1_{(A,m_2)=1}` is a fixed column restriction.
- Each of the roughly `Q^{1/6}` values of `m_2` then pays the sieve's `D` term. The bound becomes
  `Q + N + Q^{1/6} N`. For arbitrary coefficients this term cannot be avoided.
- So the excess is `max(0, N' - M', N' - 5M'/6)`, not `max(0, N' - M')`.
- My caveat (i) in item 5 checked only the principal sixth-power rows, using the Heath-Brown-Patterson
  cancellation of the actual coefficients. That check does not cover rows with `m_1 != 1`, where the sieve
  must be used. The challenge is correct.

**3. Recomputed scenario C.** The modified copy is `scripts/optimize_v2_rowterm.py`, driven by
`scripts/scenarioC_rowterm.py`, with output in `.out`. The original scripts are unchanged.
- At `d = 0`, below `M = 6N/5`: `sigma0 = 4/3 + ell/3 - M/3`.
- At the optimum `M = 6(1+ell)/5`: `sigma0 = 14/15 - ell/15` (exact, sympy). The model reproduces this to
  3e-4 at every tested `ell`.

| `ell` | `sigma0` |
| --- | --- |
| 1 | 13/15 = 0.8667 |
| 5/4 | 0.85 |
| 3/2 | 5/6 |

- **One refinement to the challenge.** On this branch the rescaling constraint is `l_x = 3(1+ell)/5 >= ell`,
  i.e. `ell <= 3/2`, not `ell <= 1`. So the architecture floor 5/6 is still reached, at `ell = 3/2`.
- **This makes scenario C less plausible.** Reaching 0.85 now needs about 7.5 times the verified prime length
  1/6, and the high side there is still extrapolated.

**4. Gate C: NO-GO is unaffected.** The input is still an open conjecture, and the required `ell` is larger.
The 5/6 floor still gives `Lambda <= 2/9 > 0.22`.

---

## Addendum 2 (2026-10-11): 13/15 is an idealisation, not the proved-input optimum

Prompted by `followups/highside_sweep_ell_1_6_to_1_5.md` (session [owner]-23, modelled).
Earlier text is left unchanged. Check script: `scripts/addendum2_highlaw.py`, output in `.out`.

**Claims (a) and (b): reproduced exactly.**
- I used the general `E(h)` (`paper.tex:15726`) with the paper's closed-form `R_*` (`paper.tex:15962-15975`,
  `alpha = 5/6` as fixed at `paper.tex:15101`), `M = 1 - ell`, and `b` minimised.
- For every `ell` in `[1/6, 1/5]` the binding bin is the balanced witness bin. It sits at `x = 1/2`,
  `delta = 49/48 - sqrt(921)/48 = 0.38858`, where `R_* = 2/3`.
- `b` drops out there, because the `b`-coefficient of `Phi` is `(R - 2/3)/2`.
- The law is exact (sympy):

  ```
  sigma_high >= 97/96 - sqrt(921)/96 + ell (65 - sqrt(921))/32 = 0.8747711 + 1.08288 (ell - 1/6).
  ```

- The grid minimum over `b` matches this law to five decimals at `ell = 1/6, 0.17, 0.18, 0.19, 0.2`.
- It crosses the low side `11/12 - ell/4` at `ell = 0.166838`, `sigma0 = 0.87495707`, so
  `Lambda = 0.28119`. Prime supply there is `ell/h = 0.2224 > 7/37`.

**Claim (c): correct.**
- The 13/15 of items 6 and 7 and the section 0 table balances the low side only against the floor-bin line,
  with `delta0 -> 0`. It omits every witness-count bin, which is what binds for `ell > 0.1668`.
- So 13/15 is a lower bound under two idealisations: witness bins treated as non-binding, and `delta0 -> 0`.
  It is neither attainable nor a proved-input floor.
- **Superseded:**
  - the section 0 label "Proved low-side lemmas, any high side: 13/15";
  - item 6's "13/15 even with ideal row counts" (scenario D gave 0.8701);
  - item 7's triple point read as a floor.
- **Proved-input optimum (modelled): 0.874957**, a gain of 4.3e-5 over 7/8, inside model error. This replaces
  scenario A's 0.87498 as the precise value. Scenarios A (0.87498) and D (0.8701) stand.

**Claim (d):** `alpha = 5/6` is what my scripts use, so it does not affect the ledger.

**Claim (e):** the low side I used (`M + ell <= 1`, excess `(5 ell - 1)_+/8` on `M = 1 - ell`) never imposed
`M' >= 1/2`. The ledger is unaffected.

**Gate C: NO-GO is unchanged.** The 5/6 architecture floor (item 8) does not involve the witness bins, so it
is unaffected. The modelled proved-input optimum is now 0.874957.

**Addendum 2, cross-check note.** My own high-side tables were already correct. `count(0.3886, 0.5)` returns
0.66656, against the paper's `R_* = 2/3`. With `M = 1 - ell` and `b` minimised, `build_table(False)` gives:

| `ell` | `sigma_high`, my tables | `sigma_high`, exact law |
| --- | --- | --- |
| 1/6 | 0.87483 | 0.87477 |
| 1/5 | 0.91093 | 0.91087 |

This agrees with [owner]-23's cross-check of the full (20.4)-(20.11) system. The 13/15 came only from the
hand arithmetic of items 6 and 7, which never used these tables. So it is a relabel: 13/15 is an idealisation
that drops the witness bins and sends `delta0 -> 0`. The proved-input optimum is about 0.874957.
