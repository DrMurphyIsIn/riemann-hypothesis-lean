# Q78-1: where OpenAI's 7/8 comes from, and whether it can be lowered -- scoping plan (v1.5, 2026-10-26; v1 2026-10-23)

**v2.0 (2026-10-27, the user's decisions; bb review 76d16e6f):** the round is TRIMMED to Track A and Track B (B1 and E-B). The Track Q memo is
DROPPED. B1 REMAINS E-B's freeze point. T-565 is restated as sigma*(548) = 0.8566156: the zero-free abscissa a uniform real-zero-free strip
must beat to improve the current cutoff 548 (v1.4.0). Integer step (bb N1): beating sigma*(548) only gives a real D0 < 548 and excludes no new discriminant. Excluding 547
(fundamental, prime, = 19 mod 24, a real candidate) needs sigma0 < sigma_547 = 0.8564073045. (Superseded v1.9 note:) the round was trimmed to Track A, Track B (B1 and E-B) and the Track Q memo.
Tracks C, D and R are DEFERRED (R is stale: the record has moved twice). The order is in schedule/WEDNESDAY_PLAN.md.

**v1.1 (lead, 2026-10-26, at the user's request):** adds section 7. It gives the round an explicit downstream target (T-565:
sigma0 < 0.8600, which would beat the released cutoff q < 565) and a new Track Q (a real-zero-free
strip for quadratic characters only). Sections 0-6 are unchanged from v1 (pre-edit copy Q78_SCOPE_v1_86fc9125.md). Section 7
is a PROPOSAL under the same execution gate and needs bb's review and the user's approval like the rest. v1.2-v1.5 (same day):
corrections and bb's review REVIEW_Q78_SCOPE_S7.md (c2e07e77) applied; see progress.md.

Author: q78-scope-o (scoping agent for the lead). Status: a PROPOSAL, planning only; no execution before Wed 2026-10-28 16:00 ET (section 5). Nothing in this file is in force, and nothing is built,
until bb has reviewed it and the user has approved it. The kill test in section 6 is **KT-Q78 v1 (proposed)**.

Scoping only. conjecture1_proved = False. This is not RH work: a zero-free half-plane Re s > sigma0 with sigma0 > 1/2 says
nothing about Re s = 1/2. No number in this file is a theorem unless it is labelled PROVED.

Labels:
- **PROVED**: kernel-checked Lean exists, with its location given.
- **CITED-READ**: read at source by this agent today, with file:line or URL given.
- **CITED-SECOND**: read only in a secondary source (named).
- **COMPUTED**: an exact (sympy) script of ours, re-run today, output saved.
- **MODEL**: a grid optimum of the thread-C exponent model. It is a reconstruction of the paper's bookkeeping, validated at the
  two published points, and is NOT a proof. Every MODEL number is a non-proof estimate.
- **INFERRED**: our reasoning, not load-bearing until checked.
- **FROM MEMORY**: taken from the team's memory files and not re-verified at source today.

Sources pinned today:
- **The paper.** openai/math adc7f1241b42e322a6451854ab7e4b4c146bf78a (2026-10-06):
  - `[local path]`, 16,677 lines, md5
    992dd73f08fb41539475846001674622. Cited below as `paper.tex:N`.
  - `.../The-Quasi-Riemann-Hypothesis-October-5-2026/build/paper2.tex`, 3,988 lines, md5 3b401f5da164b527a48f0fb7e6a5f845.
    Cited as `paper2.tex:N`.
- **The Lean.** `[local path] replay tools]/OAI/NumberTheory/DirichletL/`, the replayed tree at adc7f124, read only. Cited as `DL/...`.
- **Arda main.** A fresh detached worktree `[Arda checkout]` at origin/main af4fde897 (2026-10-22, the #766 merge).
- **The programme's prior work on this exact question:**
  - `C/loss_ledger.md`, md5 09bd652403fec7911a5330dea7dae0cf, with Addenda 1 and 2;
  - `gates/gate0.md`, md5 c851adc49afe2d14aa1ec734a6fc7c87;
  - `telperion/docs/SEXTIC_BOTTLENECK_2026-10-11.md`, md5 df5783ac9e83f1f910046bc2555afba2;
  - `mori/KILL_TEST_QRH_ROUTE_2026-10-15.md`, md5 68e220555d22d1f46c5e3c75db87958b;
  - `mori/hkappa_constraints.md`.
- **Canon.** CORE.md v2026-10-19.14 (md5 9b58f3f3d2b1f2d8bde108f2845aaea1) and KT_INDEX.md v2026-10-19.8.2 (md5
  a8a9d4dd39a45f55d7ee6ca5a128dceb). KT73 is SYNTHESIS v5 (md5 77d6840902dcc3704e5d958741334c4c) §5.
- **External, fetched today into `q78/refs/`:**
  - Tao's 2026-10-19 post, as raw HTML (md5 8e3ef73c50420a4dc4d501ab004895ec);
  - the public QRH leaderboard's data file, `qrt_catalogue.json` (as_of 2026-10-22; md5 421aba64b66088448620c7accfc0b5fd);
  - tomoto0's barrier analysis at b83a73c6 (md5 0861270afaef96023b105016d8062cd3).
- **Re-runs.** The ledger scripts were re-run today. `exact_bookkeeping.py`, `addendum2_highlaw.py` and `floor_analysis.py`
  reproduce their saved outputs **byte-identically** (`q78/rerun/`).

---

## 0. Summary and recommendation

**What 7/8 is.** In the paper as written, 7/8 is the LOW-side boundary at the chosen geometry. The low bound is
`Z^{l_x/2 + b/12}` and the Mellin normaliser is `C(s) = s + l_x/2 - 1 + h/6`, which give `sigma0 = 1 - h/6 + b/12`. At
`(l_x, l_y, ell) = (17/48, 23/48, 1/6)` this is exactly 7/8 (CITED-READ, `paper.tex:15511-15519, 8564-8648`).

The geometry cannot move far because two constraints meet at a vertex (COMPUTED/MODEL, re-run today):
- **Low side, the dual-length range `M + ell <= 1`** (`paper.tex:8246`). It forces `sigma0 >= 11/12 - ell/4`.
- **High side, the balanced witness-count bin** (`paper.tex:15962-16000`): `x = 1/2`, `delta = 49/48 - sqrt(921)/48`,
  `R_* = 2/3`. It forces `sigma0 >= 0.8747711 + 1.08288 (ell - 1/6)`.
- They cross at Liu's `B_L = (1507 - 2 sqrt 921)/1653 = 0.87495707`. With the paper's own lemmas, at kappa = 3/4, that is
  the end of the road.

**What is new since our 10-11 gate (CITED-READ today; not known to the programme's records).** A public leaderboard,
GTimG/QuasiRiemannTracker, lists 27 records. Each is "framework-verified": Comparator, then Lean, NanoDa and con-ron through
Palomar's checker.
- 22 of them lie below Liu (exact comparison, computed today). The best is **0.8747729897** (Hailey Collet, "finite ordinary source moments"; PR #69, merged
  2026-10-23T01:30Z).
- All of them build on OpenAI's framework. By their titles, they prove new moment and counting inputs (affine local
  moments, marked high-zero counting, asymmetric reserves), which is the HIGH side.
- So the programme's sentence "Liu's value is the optimum of the method" holds only for the paper's own lemmas. The crowd
  has already moved the high side by 1.8e-4, and is still moving it.
- None of these is replayed by us.

**Where the room is (MODEL; non-proof estimates; script `scripts/vertex_routes*.py`, re-runnable):**

| relax only this | sigma0 floor | Lambda <= 2(sigma0 - 1/2)^2 | what binds next |
|---|---|---|---|
| nothing (the paper's lemmas) | 0.874957 (Liu; exact law) | 0.28119 | -- |
| the high-side row counts, set to the ideal `R = 1 - delta` | 0.8698 at the paper's floor `delta0 = 1/50`; tends to 13/15 = 0.8667 as `delta0 -> 0` | 0.2735 to 0.2689 | the dual-length range and the floor bin |
| the cubic-sieve excess (Heath-Brown's `(UV)^{2/3}`) | 0.87496 (no gain) | -- | the dual-length range |
| the dual-length range `M + ell <= 1` | 0.849 | 0.2436 | the floor bin (`R = 1` at `delta0`) |
| everything except sixth-power sparsity | 5/6 = 0.8333 | 0.2222 | `1 - 1/k`, k = 6 (the symbol order) |

Read the table this way:
- **Every high-side improvement is capped at about 0.870**, and at 13/15 even with a vanishing detector floor. This is the
  crowd's route. Three independent models agree on that ceiling: the ledger's scenario D (0.8701), tomoto0's barrier B
  (13/15), and this scope's script.
- **Below 0.870, the low side must change.** Specifically, the reflected energy has to be bounded when the dual is LONGER
  than the row. INFERRED: that is the diagonal term of the quadratic large sieve, which is sharp for arbitrary coefficients.
  Beating it needs cancellation specific to the cubic-theta coefficients; this is hypothesis H-DUAL, section 4.
- **5/6 is a wall of the architecture.** Tao's thread asks for 5/6 or 3/4. Within OpenAI's method, 5/6 is the floor with
  everything else perfect, and 3/4 needs a different symbol order (k = 4), which is blocked by unknown quartic theta
  coefficients.

**Recommendation: GO on a bounded round, framed honestly as a "why 7/8" bottleneck round. Build no Lean until a candidate
exists.**
- **Track A (memo):** first, about 2 agent-days. It also classifies the crowd's records by which constraint each relaxes.
- **Track B (the dual-length wall and its falsifier):** the scientific core, about 3 agent-days.
- **Track C (high-side ceiling and its LV-1 links):** literature and model only, about 1 agent-day.
- **Track R (replay of the current external record):** optional, and the user's call.
- **No improvement claim** until KT-Q78 passes and the user has read it back.
- **The realistic output** is the memo, which gives a precise ceiling for every counting route and names the one input
  that would be needed below it. It answers the question asked on Tao's thread (an Anonymous comment, 10-19). Whether it
  is ever shared is the user's decision alone.

---

## 1. The mechanism (verified at source)

### 1.1 The continuation principle

The principle is Prop. `lem:continuation-criterion` (`paper.tex:400-432`). Let `beta_*` be the supremum of the real parts
of the zeros of all primitive finite-order Hecke L-functions over F = Q(sqrt -3) in [1/2, 1] (`paper.tex:378-387`).
Suppose `beta_* > sigma0`. For each target eta, one builds a character sum `J_eta(Z)` with two bounds:
- **low:** `|J| << Z^{C(sigma0)+omega}`;
- **high:** `|J - f_eta| << Z^{C(beta_*)-sigma}`.

Here `f_eta` is the Mellin integral of `Z^{C(s)} e^{(s-5/6)^2} H_eta(s)/L_F^S(s, eta)`, and `C(s) = s + c` has slope one.
The margins omega and sigma are uniform in eta. Together the two bounds continue `1/L` past `beta_* - epsilon_*`, which is
a contradiction.

- The test function `e^{(s-5/6)^2}` and the smooth weights enter only through `Z^epsilon` and target-dependent constants.
  **No exponent depends on them** (CITED-READ, `paper.tex:434-502`).
- In the Lean, `UniformCommonProbe` / `PrimitiveContract` (`DL/Hecke/CommonProbe.lean:13-27`) carry exactly these two
  contracts, `x^(3/16+ω)` and `x^(beta-11/16-σ)`. The literal 7/8 sits in `continuationMargin`
  (`DL/Supremum.lean:10`). PROVED (replayed and granted 10-07/10-09; FROM MEMORY for the grant record).

### 1.2 The identity that makes it work

This is the "Möbius to automorphic coefficients" link. Paper 2's outline is the clean account (CITED-READ,
`paper2.tex:206-420`).
1. **Reduce to a twisted Möbius sum.** `A_1(D) = sum mu(n) nu(n) W(N n / D)`. A power saving `A_1 << D^{1-delta}` gives a
   zero-free half-plane (`paper2.tex:208-232`).
2. **Embed it in a sextic family.** Put `A_u(D) = sum mu(n) nu(n) chi_n(u) W(...)`, with `chi_n(u) = (u/n)_6`. The rows
   `u = p^6` reproduce `A_1` up to `O(D/Y)` (`paper2.tex:274-300`).
3. **Poisson summation in u.** This produces sextic Gauss sums `gamma_{-1}(n)`. The Gauss-Jacobi (Hasse-Davenport)
   identity `mu(n) gamma_{-1}(n) = chi_n(-1) G(n)^{-1} conj(alpha(n)) gamma_2(n)` **absorbs the Möbius function** into a
   cubic Gauss sum (`paper2.tex:345-352`).
4. **Patterson's formula.** `c_theta(n b^3) = 3^{5/2} |b| conj(chi_n(lambda)^2) gamma_2(n)` identifies these sums with
   Fourier coefficients of Kubota's cubic theta function (`paper2.tex:370-376`).
5. **Theta automorphy.** The reflection gives dual sums twisted by `chi_h(m)^3`. At a prime of h, the Fourier and theta
   factors combine as `chi_p^{-1} chi_p^{-2} = chi_p^3`, which is the QUADRATIC symbol (`paper2.tex:400-410`).
6. **The quadratic large sieve.** Goldmakher-Louvel's sieve gives `M + L`, "avoiding the additional term `(ML)^{2/3}`" of
   the general higher-order sieve (`paper2.tex:411-414`).

The 6 is `2 x 3`, as SEXTIC_BOTTLENECK §4 records:
- the 2 is the quadratic character that Hasse-Davenport duplication needs;
- the 3 is the only odd order for which the absorbed coefficient is a theta coefficient with a formula.

### 1.3 Part I's 11/12, and the `1/(2k)` deficit

Amplifying with `u = p^6` gives `|A_1|^2 << D^{1+eps} H^{5/6} + D^2 H^{-1/3}` at `H = D^{1+theta}`, so `A_1 << D^{11/12}`
(`paper2.tex:300-306`). COMPUTED in the ledger (`moment_cap.py`): the deficit `1/(2k)` does not depend on the moment order,
so higher moments cannot help this route. Part I of the September paper reaches 11/12 the same way, with
`C_I(s) = s - 2/3` (`paper.tex:509-511`).

### 1.4 Part II's 7/8, low side

Part II adds three things: prime compensation slots of total length ell, asymmetric scales `X = Z^{l_x}`, `Y = Z^{l_y}`,
and two moment inductions (`paper.tex:257-308`).
- **The compensated low estimate.** `|I| << Z^{l_x/2 + b/12 + eps} = Z^{3/16}` (Prop. `prop:probe-low`,
  `paper.tex:8564-8572`). It is Cauchy-Schwarz of two factors:
  - **the additive Gram bound** `(Q/Y')(1 + P_a^{1/6} + P_a^2/Y')` (`paper.tex:8340-8357`). Its `P_a^{1/6}` counts the
    exceptional frequencies `a_1^6 e`, a sixth-root count (`paper.tex:8534-8545`);
  - **the reflected row energy** `Z^{M'}` (Lemma `lem:probe-row-norm`, `paper.tex:8111-8117`).
- **The normaliser.** `C_II(s) = l_x/2 + s - 1 + h/6 = s - 11/16`, with `h = 1 - l_x + ell` (`paper.tex:8638-8644`). The
  `h/6` is the residue of `zeta_F^S(6z)` at `z = 1/6`, from the rows `u a^6`.
- **The boundary identity.** Setting `C(sigma0)` equal to the low exponent gives `sigma0 = 1 - h/6 + b/12`. With
  `M = l_x + l_y` this is `5/6 + (M - 2 ell)/12`, and `b` cancels (COMPUTED, `exact_bookkeeping.py` s2, re-run today).
- **The dual-length step.** "Since `M' + ell' - 1 = -3d`" (`paper.tex:8246-8250`) keeps the dual no longer than the row,
  so `max(H, v + ell_b) = H` (`paper.tex:8259-8265`). The general energy exponent is `M' + ((1 + 3ell' - 2M' + ...)/4)_+`
  (`paper.tex:8294-8325`). The `1/4` there traces to Heath-Brown's cubic sieve `U + V + (UV)^{2/3}`
  (`paper.tex:7491-7500`, used in Lemma `lem:hybrid-energy` at `paper.tex:7510`).

### 1.5 Part II's 7/8, high side

- **The geometry** (`paper.tex:15511-15519`): `h = 13/16, ell = 1/6, l_x = 17/48, l_y = 23/48, C(7/8) = 3/16`.
- **The exponent of one row bin** (Lemma `lem:high-bin`, `paper.tex:15726-15736`):
  `E(d) = C0 + 2delta/3 + q/6 - h(1 - R) + (d - h)(R + delta/2 - 17/50)`, with `C0 = -1/48`. Here R is the row-count
  exponent of the bin (`#rows << U^R`), `delta = 2a - 1`, and `q <= delta/2` is the prime amplitude.
- **The counts.** They come from the zero detector's two polynomials (Möbius and plain) through the marked inverse moment
  (`lem:marked`, `paper.tex:9250`) and the plain fourth moment (`lem:plain`, `paper.tex:12531`), with sixth-power
  amplification `e(r) = max(1, (1+5r)/6)` (`paper.tex:12362`). The closed form is
  `R_* = 1 - delta + (alpha - delta) delta P_x/(2 J)`, with `alpha = 5/6` (`paper.tex:15962-15990`).
- **The endpoint certificate.** `-E_* >= 49/440640` (Lemma `lem:balanced-endpoint`, `paper.tex:15994-16000`). The true
  minimum is 2.2815e-4 (COMPUTED, ledger s2, re-run today).
- **The bootstrap.** `0 < Delta <= 1/24` from Part I's 11/12, and `kappa = 3/4 + 2 Delta` (`paper.tex:15500-15503`).

### 1.6 The table: every numerical constraint at 7/8, its slack, and whether it binds

The slack is measured in the constraint's own units. "Binds" means that moving the geometry toward a smaller sigma0
violates it first.

| # | constraint | where (paper / Lean) | value at 7/8 | slack | binds? |
|---|---|---|---|---|---|
| L1 | boundary identity `sigma0 = 1 - h/6 + b/12` | `paper.tex:8638-8648`; `DL/Parameters.lean:12-27` (`17/48/2 + 1/8/12 = 3/16`) | equality | 0 (definition) | sets 7/8 |
| L2 | dual-length range `M + ell <= 1` | `paper.tex:8246-8265` | `5/6 + 1/6 = 1` | **0** | **YES, low side** |
| L3 | cubic-sieve excess `((1+3ell-2M+d)/4)_+`, absorbed iff `2M >= 1+3ell` | `paper.tex:8294-8325`; `lem:probe-row-norm` `:8116` | 0 for `d <= 1/6` | tight at `d = ell = 1/6`, but costs nothing up to `ell = 1/5` | no (a cost threshold, not a cap; sextic note §7) |
| L4 | Gram range `l_y - d - 11b/6 >= 1/12` | `paper.tex:8597-8605` | `= 1/12` at `d = 1/6` | 1/12 (need only `>= 0`) | no |
| L5 | `l_x - d >= 3/16`, `l_y - d >= 5/16` | `paper.tex:8595-8597`; `Parameters.lean:14-15` | equalities at `d = 1/6` | 3/16, 5/16 (need only `> 0`) | no |
| L6 | `M' >= 1/2` | `paper.tex:8593-8594`; `Parameters.lean:13` | `= 1/2` | an artefact; any `M' > 0` works | no |
| L7 | `P_a >= 1`, i.e. `b > 0` | `paper.tex:8588-8591` | `b = 1/8` | 1/8 | no |
| H1 | balanced endpoint, `-E_* >= 49/440640` | `paper.tex:15994-16072`; `DL/Endpoint.lean:58-80`; `DL/Detector/CentralExponent.lean:36-51`; `DL/ParametersHighData.lean:42-43` (`central_budget <= 49/440640`) | true min 2.2815e-4 at `y = 0`, `delta ~ 0.3875` | 2.28e-4 in sigma (the model's sigma_high is 0.874772) | **YES, high side**; it is what moves to Liu's bin as ell grows |
| H2 | large-delta endpoint `-1/48 - delta/16` | `paper.tex:15943-15947`; `CentralExponent.lean:53` | `<= -1/48` | 0.021 | no |
| H3 | floor bin `E(h) <= C0 + 3delta0/4 = -7/1200` | `paper.tex:15843-15851`; `ParametersHighData.lean:47` (`floor_budget`) | -7/1200 | 0.0058 | no, at 7/8; it binds after L2 is relaxed |
| H4 | intermediate rows `d <= 1/2`: `<= -49/14400` | `paper.tex:16146-16165` | -0.0034 | 0.0034 | no |
| H5 | small rows: `-63/800` | `paper.tex:15876-15889`; `ParametersHighData.lean:44` (`geometric_budget`) | -0.079 | 0.079 | no |
| H6 | large rows | `paper.tex:15891-15918` | free (`z_inf`) | unlimited | no |
| H7 | prime supply `ell/d >= 8/39 > 7/37`; extension `zeta < 5ell - h = 1/48` | `paper.tex:16114-16126`; `prop:detector-counts` `:15185` | margin 23/1443; supply above 1/5 to `h + zeta` | 0.016 | no |
| H8 | principal margins `m_w = 23/960`, `m_z = 13/9600`, `kappa_P < (7/8) min ell_i` | `paper.tex:15617-15676`; `ParametersHighData.lean:45-46` | -- | positive | no |
| H9 | principal Euler region `D_2`, `Re s >= 7/8` | `lem:local-euler` `paper.tex:4010, 4056` | 7/8 | the estimate holds for `x > 2/3` (ledger item 4) | no |
| H10 | fourth moment, `kappa >= 3/4` | `lem:plain` `paper.tex:12531-12575`; 58 `3/4 <= κ` sites (mori/hkappa_constraints.md) | `kappa = 3/4 + 2 Delta` | Mori's kappa-freedom is worth 5e-8 | no (ledger item 1) |
| H11 | bootstrap `Delta <= 1/24` from 11/12 | `paper.tex:15501` | -- | -- | no |

**The Lean's own slack ledger.** `DL/ParametersHighData.lean:39-48` (CITED-READ) lists the loss budgets: `count_budget <= 1/32`,
`central_budget <= 49/440640`, `geometric_budget <= 63/800`, `principal_budget <= 17/48000`, `floor_budget <= 7/1200`. These
are the paper's margins H1, H3, H5 and H8, and they are consumed by the epsilon losses.

**Geometry literals in the Lean.** Counted in files under `DL/` today (CITED-READ, grep): 7/8 in 87, 3/16 in 57, 17/48 in 57,
23/48 in 54, 13/16 in 39, 11/16 in 22, 49/440640 in 16. Liu's re-instantiation for a new geometry needed 383 Lean files of
its own beside the vendored closure (`[local path]` at 7d10420, counted today). **Any new geometry means a fork of that size.**

---

## 2. What is already known

### 2.1 The programme's own record (do not redo; cite)

- **The ledger and gate C, 10-07, with Addenda 1 and 2 of 10-11:**
  - the boundary identity;
  - the corrections of PART_A (fourth moment and Euler region do not bind);
  - the k = 6 forcing (§5.2);
  - scenario D, ideal counts, 0.8701 (0.8690 at `delta0 = 1/1000`);
  - the architecture floor 5/6.

  NO-GO for a parameter route. Addendum 2: the paper-lemma optimum is Liu's `B_L`.
- **The sextic note (PR #684, on main), 10-11:**
  - the low law `1 - (1 + 3ell)/(2k)`;
  - the high side screen accepts k = 4 and 3;
  - the k = 4 Hasse-Davenport degeneracy (PROVED by hand by the contrarian and bb, 10-15);
  - the literature on quartic theta coefficients (dFDH 2607.07911 §1.2; DDHL 2306.11875);
  - `(KD)^{2/3}` sharp unconditionally (dFDH Thm 1.1);
  - the K + D sextic sieve expected false (dFDH Conj. 1.8).

  All the literature here is CITED-SECOND via that note.
- **Liu (arXiv 2610.12234).** `B_L` is PROVED in our replay and composition, on main via #692/#697/#698 (FROM MEMORY:
  `project_liu_qrh_improvement`). It is the crossing of L2 with H1's moved bin; the same `sqrt 921` appears (COMPUTED,
  re-run today).
- **Mori (Zenodo 23355293).** It frees kappa from 3/4 for 5.0e-8 (`theta* = 43747851/50000000`).
  - The rational core is kernel-checked on a LOCAL branch only (15d2db64b).
  - Props 3.1 and 4.1 are UNVERIFIED (FROM MEMORY: `project_mori_kappa_extension`).
  - It stalls at the bootstrap fixed point about 6e-11 below theta*, an unverified expectation.
- **The contrarian's kill test for the QRH route (10-15).** "Does it change k, or escape the low-side law and the high-side
  witness-count bin? If not, it is a hair." (`mori/KILL_TEST_QRH_ROUTE_2026-10-15.md` §1). This scope adopts it as KT-Q78
  item (8).

### 2.2 External, new to the programme's records (CITED-READ today)

- **The QRH leaderboard.** GTimG/QuasiRiemannTracker, `refs/qrt_catalogue.json`, as_of 2026-10-22, 27 records, all
  `framework-verified` by its own CI. Its Verification panel (`refs/qrt_index.js`) requires Comparator, then Lean,
  NanoDa and con-ron through Palomar's checker.
  - The records below Liu, in order: ProofCouncil 0.874957019 (10-09); nielstron (exact algebraic endpoint); Akash Levy's
    weighted numerator 10499/12000 = 0.874917; Collet's cycle-25 quartic boundary 0.874887; nielstron's local 22/5 moment 0.87487; Roegnvaldsson's affine local moment;
    Gao's asymmetric reserves; Collet's cycle 61; timbalud's marked high-zero counting 0.874858; Watson's CertB; DaysSky's
    detector-affine count; Gao's directional/balanced; ArviFoxy's "no hardcoding" and two-level affine 0.874817; Gao's
    five-step affine 0.8748087; and the current best, **Hailey Collet, 8747729897/10^10 = 0.8747729897**. That is PR #69,
    merged 2026-10-23T01:30Z, source commit ac76d5ef. Its method line reads: "finite global ordinary-source induction ...
    the research, drafting and Lean development were AI-assisted".
  - Gain over Liu: 1.84e-4; over 7/8: 2.27e-4.
  - **Status for us: NOT replayed. NOT read beyond the catalogue's method lines.** Which constraint each record relaxes is
    INFERRED from titles, as the high side's moment and counting inputs. Track A must confirm this by reading.
- **tomoto0's barrier analysis** (b83a73c6, Japanese; `refs/tomoto0_barrier_analysis_b83a73c6.md`).
  - Barrier A: `M + ell = 1` implies `sigma0 >= 2/3` (geometry only).
  - **Barrier B:** rows near the critical line force `R(0) = 1`, so `sigma0 > 13/15` "however much the counts improve,
    even at density-hypothesis strength `R = 1 - delta`".
  - The current counts give about 0.8745 under repeated bootstrap (their table, :45-46).
  - The tracker lists 13/15 as the "Limit of OpenAI's method".
  - This agrees with the ledger's scenario D and with this scope's MODEL row: the 13/15 ceiling is the limit of the
    COUNTING route, with `delta0 -> 0`.
  - Our ledger's Addendum 2 relabelled 13/15 as "an idealisation, not a proved-input floor". Both statements are right; they
    answer different questions.
- **Acer's 3/4 barrier** ("a further obstruction at theta = 3/4 ... overcoming it needs a new idea"; X post, 2026-10-06).
  CITED-SECOND via the tracker. The X post was not fetched.
- **Tao's thread** (2026-10-19 post, raw HTML saved).
  - At 12:13 pm an Anonymous comment asks: "Can the 7/8 bound for quasi-Riemann be pushed down to 5/6 or 3/4 using currently
    known techniques?"
  - The visible replies are two jokes and one Anonymous reply on 10-20 pointing to the tracker's 13/15.
  - **Correction for the lead.** A WebFetch summary today attributed to Tao a reply at 4:06 pm ("close to what one can
    extract ... haven't seen a detailed analysis"). **That text is NOT in the raw HTML** of pages 1 or 2. Treat it as
    unverified and do not quote it. This is the WebFetch footgun in reverse.

### 2.3 Consequence for our own public record (the lead's and the user's call)

SEXTIC_BOTTLENECK §8 on main says: "within k = 6 ... the optimum is Liu's 0.874957, a two-sided vertex ... nothing in it
reaches 0.87". The explorer and the artifact carry the related "optimum of OpenAI's method" wording, scoped on 10-15 only to
kappa = 3/4 (FROM MEMORY). Twenty-two verified public records now lie below 0.874957, so the honest scope is "the optimum with
OpenAI's own lemmas". Recommendation: a dated correction note, to be decided by the user. Nothing is edited by this agent.

---

## 3. Routes below 7/8

The record to beat for anything we do is **0.8747729897** (external, framework-verified, not replayed by us). Our own
kernel-checked record is `B_L` (Liu). Each route below names the constraint it relaxes.

| route | relaxes | ceiling (MODEL unless stated) | what it needs | assessment |
|---|---|---|---|---|
| R1 sharper numerics in the existing chain (certificate slack, epsilon budgets, geometry re-tune) | H1 slack only | gains < 1e-4; exhausted by Liu, ProofCouncil and nielstron | nothing new | **hair; excluded** by KT-Q78 (8) |
| R2 better high-side counts (moments, large values for the detector polynomials) | H1, then the other witness bins | 0.8698 at `delta0 = 1/50`; 13/15 as `delta0 -> 0` | new moment or large-value estimates for Möbius and plain Hecke polynomials over the sextic twist family, at the balanced bin `delta ~ 0.389`, `x = 1/2` | **this is the crowd's route; 1.8e-4 of the ~5e-3 available is taken.** Duplicating it competes with an active public effort |
| R3 reflected energy with the dual longer than the row | L2 | 0.849 (then the floor bin H3 binds; 5/6 needs `delta0 -> 0` too) | a bound for `sum_h |sum_m d_theta(m) alpha(m) chi_h(m)^3 V(...)|^2` that beats the column-length (diagonal) term when `N(m) >> N(h)` | **the scientific core (Track B).** Open, possibly blocked (H-DUAL) |
| R4 remove Heath-Brown's `(UV)^{2/3}` excess | L3 | no gain alone (L2 binds first) | a structured-coefficient cubic sieve; sharp for arbitrary coefficients (dFDH Thm 1.1, CITED-SECOND) | useful only with R3 |
| R5 lower the detector floor `delta0` | H3 | worth `~3 delta0/4`; combined with R2, from 0.8698 to 0.8669 | witnesses near the critical line; `R(0) = 1` is forced by zero counts (tomoto0 barrier B) | **capped at 13/15 by Barrier B** |
| R6 a different family or symbol order (k = 4 over Q(i), DDHL) | L1's `/6` | low law 13/16 (heuristic; high screen accepts) | an explicit quartic theta coefficient formula and Möbius absorption | **blocked at an open problem** (sextic note §4-§7); the literature refresh only |
| R7 a different test function or continuation principle | none | 0 | -- | **no effect**: the exponents do not see the test function (section 1.1) |
| R8 bootstrap or kappa freedom (Mori) | H10 | 5e-8 | -- | hair |
| R9 sharper large sieve for the K + D sextic sieve (ledger scenario C) | L2 via the unreflected row | `14/15 - ell/15`; 0.85 only at `ell = 5/4` | an open conjecture, expected FALSE (dFDH Conj. 1.8) | conditional only; no build |

**The experiments behind the ceilings.** They are re-runnable: `q78/scripts/vertex_routes.py` (md5
36a0d8c1f0949dabc4542edcbd14756b) and `vertex_routes_partial.py` (md5 4bb394902c12f4d961c0fa2908fa90b7). Outputs:
`vertex_routes.out` (md5 9430a30470bb2432168b8455de312fc2) and `vertex_routes_partial.out` (md5
21b2c2087dcfff80e1abced792243b80). These are non-proof estimates; caveats follow.
- **Grid resolution.** The grid misses Liu's exact optimum: it reports 0.87502 for "proved/proved" against the exact
  0.8749571 from the sympy law. That is a resolution artefact.
- **Model disagreement.** At `delta0 = 1/1000` with ideal counts, this script gives 0.86685 where the ledger's fuller
  model gives 0.8690. The 2e-3 disagreement is unresolved; Track A must settle it.
- **Extrapolation.** The "relax L2" optimum sits at `ell ~ 0.62`. The paper checked its compensation errors, mesh and
  normaliser only at `ell = 1/6` (ledger caveat iii). So the 0.849 is an upper bound on what an L2-relaxing lemma could buy
  in this model, not a prediction.

---

## 4. Barriers

### 4.1 O1, the counting-route ceiling (MODEL-PROVED; theorem-shaped within the model)

> In the thread-C exponent model of OpenAI's Part II, with the low side as proved (`M + ell <= 1`, the cubic-sieve excess)
> and ANY row counts `R(delta, x) >= 1 - delta` with the floor bin at `R = 1`, one has
> `sigma0 >= 0.8698` at `delta0 = 1/50`, and `sigma0 > 13/15` for every `delta0 > 0`.

- **Status.** Three independent models agree: the ledger's scenario D, tomoto0's barrier B, and this scope's script. It is
  not a theorem about the Lean; it is a theorem about the bookkeeping.
- **What would falsify it.** A verified record below 0.8698 that keeps OpenAI's low estimate unchanged. Track A checks the
  crowd's records against this.

### 4.2 H-DUAL, the dual-length wall (HYPOTHESIS, labelled; INFERRED, not checked)

> L2 is the diagonal term of the quadratic large sieve applied to the reflected dual sums
> `sum_m d_theta(m) alpha(m) chi_h(m)^3 V(N(m) X / N(h)^2)` (`paper2.tex:390-410`; `paper.tex:8259-8265`). When the dual
> length exceeds the row length, any bound valid for arbitrary coefficients is at least the column length, so no
> coefficient-agnostic sieve can relax L2. Relaxing it needs square-root cancellation on average in quadratic twists of
> cubic-theta coefficients beyond the row range. Their known first moments carry the Heath-Brown-Patterson `X^{5/6}` main
> term, so square-root cancellation fails in general; whether it holds on average in the needed range is unknown.

- **Falsifying experiment (Track B, E-B).** Compute numerically the actual reflected energy
  `sum_{N(h) <= H} |sum_{N(m) <= N} d_theta(m) alpha(m) chi_h(m)^3 w(N(m)/N)|^2` at small scales, using squarefree-index
  coefficients through Patterson's formula, i.e. cubic Gauss sums over Z[omega]. Compare it with `H + N` and with `H` as
  `N/H` grows.
  - If the energy tracks `max(H, N)`, H-DUAL's "no structure" premise stands.
  - If it stays near `H` with `N >> H`, the premise is FALSE for these coefficients, and the wall is technical: a target for
    a real lemma.
  - Either outcome is a finite-N estimate, not a proof. Norms up to about 1e5 are feasible in Python. Fix the N-range and the
    fitting rule before running, per bb's finite-N standard from MQ-1.
- **Checks against the canon.**
  - The barrier is about a method, not about zeta. A route that beats H-DUAL must use the cubic-theta coefficient
    structure. That is the analogue of KT73(1)'s "name the specific step", and it matches CORE's (Phase) line: discard the
    coefficient phases and you stay at the large-sieve level.
  - DH: the argument breaks for DH at the Euler-product steps (section 6, item 4). H-DUAL concerns the reflected
    theta sums, which exist for every target, so the fakes do not test H-DUAL itself. **The calibration set for H-DUAL is
    empty**, and it is never "passed" (CORE closure rule).

### 4.3 O2, sextic sparsity (MODEL; architecture floor `1 - 1/k = 5/6`)

- `sigma0 = 5/6 + (M - 2ell)/12 + excess/2 >= 5/6`, with rescaling `M >= 2ell` (ledger item 8, COMPUTED). The 1/6 enters
  four times: `h/6`, the Gram `P_a^{1/6}`, `alpha = 5/6` and `5h/6` at the floor bin.
- Moving below 5/6 needs `k < 6`, which is blocked at the quartic theta coefficients.
- This answers Tao's commenter in the method's own terms:
  - 5/6 is the architecture's floor, reachable only if L2, L3 and H3 all go;
  - 3/4 is the k = 4 law with an ideal low side, `1 - 1/k`, which needs an apparatus that does not exist;
  - Acer's "3/4 barrier" may name the same point, but was not read.
- **What would falsify O2:** an explicit Möbius-absorbing quartic theta identity, i.e. a literature check.

---

## 5. Tracks, effort, risks

**Execution gate (user decision, relayed by the lead on 2026-10-23).** This round is planning only. Nothing below is
executed before **Wed 2026-10-28, 16:00 ET**, when usage limits reset, and then only after bb's review and the user's
approval. Until then: no Lean or lake probes and no long numerical jobs; a few short mpmath estimates are allowed.

The model scripts in `scripts/` were short grid runs of a few minutes each, made before this decision. They are not re-run.

**First build tasks, in order, for after the gate:**
1. **B2/E-B, the H-DUAL falsifier** (section 4.2). First pre-register the N-range, weights and fitting rule with bb, then
   run it.
2. **A2, the model disagreement.** Re-run the ledger's `optimize_v3.py` beside `vertex_routes.py` at `delta0 = 1/1000` and
   name the constraint that differs.
3. **A3, reading the leaderboard records.** Source only: no build.
4. **B4, pricing an L2 relaxation** with a parametrised model, only if E-B says "structure".
5. **Track R, a Comparator replay of Collet's record.** Only on the user's word. This is the first Lean use, through
   `ARDA_LEAN_SLOTS=1 leanlock`, with `df -g /` checked first.

Every track writes only under `q78/`. Lean is not needed until a candidate exists. If a probe is needed, it runs only
through `ARDA_LEAN_SLOTS=1 leanlock`, with `df -g /` checked first; never `lake update`, and never touch
`[local path] replay tools]`.

- **Track A, the "why 7/8" memo (about 2 agent-days; first).**
  - A1: a referee-quality, line-anchored account of sections 1 and 4, with every number reproduced by an exact script.
  - A2: settle the 0.86685 versus 0.8690 model disagreement at `delta0 = 1/1000`.
  - A3: read the top 5 leaderboard records (Collet #69, Gao five-step, ArviFoxy two-level, timbalud, Levy). Classify which
    constraint each relaxes, and check each against O1. Source reading only: no build, no contact, no PR or comment.
  - A4: write the dated-correction text for §2.3, as wording only.
  - Output: `A/WHY_7_8.md`, sent to bb.
- **Track B, the dual-length wall (about 3 agent-days; the core).**
  - B1: read `paper.tex:1648-3313` (completed reflection, unmarked row energy) and `:7249-8060`. Write the exact
    reflected-dual-energy statement whose extension to `M + ell > 1` would relax L2, with its quantifiers.
  - B2: run E-B, the falsifier, under a pre-registered protocol (N-range, weights, fitting rule).
  - B3: the literature on large sieves for theta coefficients and quadratic twists of cubic Gauss sums (Heath-Brown-Patterson;
    Dunn-Radziwill §5; DDHL; dFDH). The session's web-search budget is exhausted, so this needs a fresh session or the user.
  - B4: if E-B says "structure", re-run the MODEL with a parametrised L2 relaxation to price it.
  - Output: `B/DUAL_WALL.md`.
- **Track C, the high-side ceiling and LV-1 (about 1 agent-day).**
  - Map the detector row-count problem onto LV-1's large-values language. The counts are large values of Möbius and plain
    polynomials of length D over a family of sextic Hecke twists. Is any LV-1 input (the Lewko (R) estimate, KT70; the
    (Phase) obstruction, KT71) family-transferable? The answer is literature plus MODEL only.
  - Do not compete with the leaderboard on R2 unless Track A finds that the crowd has missed a structural lever.
- **Track R, replay of the current external record (optional; the user's call; about 1 agent-day plus a build).**
  - Comparator plus nanoda in our own sandbox at Collet's source commit ac76d5ef, as for Liu: own blind challenge, closure
    audit, tampered control.
  - It gives the programme a verified record without competing. The licence is Apache-2.0 according to the catalogue; check
    the repo itself.
- **Track D, a symbol-order literature refresh (0.5 agent-day; optional).** Look only for an explicit quartic Möbius
  absorption.

**Total:** about 6 to 7.5 agent-days with R and D, or about 6 without.

**Risks (top first):**
1. **Hair chasing.** The temptation to formalise gains of 1e-5. KT-Q78 (8) bars this.
2. **A moving record.** The leaderboard took four new records between 10-19 and 10-21 (submission dates). Any number we quote is stale within days. Quote it
   with as_of and md5.
3. **Model risk.** The exponent model is a reconstruction (validated at 2 points; a 2e-3 disagreement is open), and the L2
   relaxation is extrapolated to `ell ~ 0.6`.
4. **Our own public record.** "Optimum of the method" wording is now contradicted by 22 verified records (§2.3).
5. **Lean cost.** If a candidate appears: a 383-file-scale fork with 87 files carrying 7/8 literals, and the
   namespace-squatting hazard (Liu's `namespace OAI`).
6. **Collapse.** A conditional theorem whose hypothesis is equivalent to the conclusion (the Mori ProbesIffDemo lesson).
7. **Literature blindness.** The web-search budget is exhausted this session; the leaderboard was found by direct fetch.
8. **Calibration gap.** A kernel-checked DH zero with real part above sigma0 is needed for KT-Q78 (4b). DHZ-1 may build only
   the 0.8085 zero (below).
9. **Governance.** Contact with the leaderboard, Tao or the authors is outward. It is the user's word only, as is any Zulip
   or blog post (Lean Zulip AI policy).

---

## 6. KT-Q78 v1 (proposed kill test)

Modelled on KT-HCN v1 and KT-LV1 v2, with KT73 applied. Pin: Lean v4.34.1 and Mathlib d13f23b, the OAI environment, unless a
candidate's own pin is replayed as for Liu.

**A claimed improvement sigma0 counts as established only if, in writing, all of the following hold:**

- **(0) Exact statement, reviewed first (F0 pattern).** The statement is bb-reviewed before any assembly. It is stated on
  Mathlib's own objects and matches the tracker's canonical form:
  - `theorem q78_dirichlet {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) {s : ℂ} (hs : (σ0 : ℝ) < s.re) (hpole : ¬ (χ = 1 ∧ s = 1)) : DirichletCharacter.LFunction χ s ≠ 0`
  - `theorem q78_zeta {s : ℂ} (hs : (σ0 : ℝ) < s.re) : riemannZeta s ≠ 0`, with s = 1 discharged by Mathlib's
    `riemannZeta_one_ne_zero` as in our Liu bridge.
  - sigma0 is an explicit rational or algebraic literal. Kernel-checked comparisons `σ0 < 7/8` and `σ0 < B_L` (and against
    the as-of record, if it is claimed) sit in the same file.
  - The claim is reported with its gain over 7/8, over `B_L` and over the leaderboard record, each with its as_of date.
- **(1) The proof.** Either kernel-checked on top of the replayed OAI tree, as a materialised overlay (never vendored, with no
  OAI-namespace declarations that shadow OAI names), or marked UNVERIFIED with a precise list of every step not checked.
  An UNVERIFIED claim is never called an improvement.
- **(2) Closure audit.** Standard axioms only (propext, Classical.choice, Quot.sound): no sorry, no native_decide, no new
  axiom. The audit walks the closure (types, terms, definition bodies) and is cross-checked against `collectAxioms`. No
  module re-declares a target name (the `#print axioms` cache footgun). Any CI guard is wrap-safe (KT-HCN v1 (1b)).
- **(3) Comparator.** A Mathlib-only challenge accepts with nanoda ON in our own sandbox.
  - A tampered statement is REJECTED: sigma0 below a kernel-certified DH zero, with DH in place of the L-function. This needs
    the DHZ-1 asset, see (4b).
  - A proof-side control is REJECTED: one load-bearing new lemma replaced by an axiom, and the new endpoint or slack
    certificate perturbed by one unit in its last place.
- **(4) Calibration (the CORE closure rule).**
  - **(4a)** The argument run on each zoo fake FAILS at that fake's defect, with the step named:
    - DH, EP5 and EPQ2 (no Euler product) fail at the Gauss-Jacobi absorption `mu gamma_{-1} = ... gamma_2`
      (`paper2.tex:345-352`), which needs multiplicativity, and at the Poisson-row Euler identity `lem:local-euler`
      (`paper.tex:4010`). They are also outside the family `beta_*` is taken over (`paper.tex:378-387`);
    - TW (functional equation plus continuation) fails at the Hecke functional equation used in the plain moment's
      reflection (`paper.tex:12602-`; INFERRED, Track A to confirm the exact step);
    - G (single pole plus Ramanujan) fails at the principal residue `zeta_F^S(6z)` at `z = 1/6` (INFERRED, Track A to
      confirm).

    The NEW step of the claim must be located on this list too. If the new input is coefficient-agnostic (true for fakes),
    the claim must say why the gain does not transfer to a fake.
  - **(4b)** Kernel-level DH control. DHZ-1's kernel-checked DH zero refutes "DH has no zero in Re s > sigma0" for every
    sigma0 below its real part. The KT4 zero 0.808517 + 85.699i covers only sigma0 < 0.8085.
    - For the range that matters, sigma0 in [0.8085, 0.875), DHZ-1 should also certify the ARB-certified DH zero at
      **sigma ~ 0.89775, t ~ 2442.530** (box Re in [3511/4000, 3671/4000], lower edge 0.87775 > 7/8; Berzai row n = 82 in
      `external/berzai_dh/certs/arb_all_above2000.jsonl`; COMPUTED, Arb).
    - This is a coordination request to dhz1-scope-o via the lead.
  - **(4c)** Consistency with the quadratic zeta_K: the claim implies no zero of any `L(s, chi_D)` in `Re s > sigma0`. That
    is consistent with Platt, Watkins and Lu-Zaman-Zhao. Per KT53(b), the Siegel-excluding step is OpenAI's uniform
    continuation, which must remain family-wide (beta_* over ALL primitive Hecke characters).
- **(5) No collapse (KT1, KT39).**
  - No hypothesis or premise implies `beta_* <= sigma0` unless it is itself a kernel-checked theorem. Bootstrap premises
    must be proved bounds, as Liu's premise is for Mori.
  - The contrarian's G1-G3 gate applies to any conditional theorem (no `boundary < beta` antecedent; fields are
    kappa-generic forms of named OpenAI lemmas; the 3/4 instance closes by OpenAI's own proof).
  - An open conjecture as input (the K + D sextic sieve, quartic theta coefficients, GRH-type) makes the result CONDITIONAL.
    It is recorded, never built, never called an improvement.
- **(6) KT73 in writing.**
  - (1) Name the family-specific step (here, the cubic-theta coefficient structure or the counting input) and its failure
    on the fakes, as in (4a).
  - (2) No collapse, as in (5).
  - (3) Say where phases re-enter if the route passes through sizes of polynomials (CORE (Phase)).
  - (4) Consistency with CE-1's region B (automatic for sigma0 > 1/2, but stated).
- **(7) bb replay.** bb builds in its own clone and sandbox: Comparator plus nanoda, the controls, an independent
  re-derivation of the new exponent arithmetic (sympy), and the certificate checked by bb's own code. A same-session
  audit does not count.
- **(8) The hair rule** (the contrarian's 10-15 test). Before any Lean build, a MODEL or exact computation must show:
  - either a change of k;
  - or relaxation of L2 (dual-length), H3 (floor) or O1 (the counting ceiling);
  - or a gain of **at least 1e-3** below the as-of external record.

  Anything smaller is recorded in the memo and not built.
- **(9) Governance.** Nothing public without the user's word: no push, PR, registry node, Zenodo deposit, arXiv paper,
  leaderboard PR, blog comment, Zulip post, or contact with OpenAI, Liu, Mori, Collet, the tracker or Tao. The word
  "improvement" appears in no message until (0)-(8) pass AND the user has read it back. AI read-backs come only from another
  session, never under the user's identity, and never as a self-audit.

**STOP rule (stop and report; do not patch around):**
- **S1.** Tracks A and B find no route that both (i) names a specific, in-principle-provable input beyond O1 and H-DUAL,
  and (ii) prices below 0.8698 in the MODEL. Then CLOSE with the memo. The verdict is NO, and the outcome is the bottleneck
  memo.
- **S2.** E-B shows the actual reflected energy tracking `max(H, N)` for `N >> H` over the pre-registered range. H-DUAL
  then stands: CLOSE Track B with a written negative.
- **S3.** A candidate fails (4a) or (5). Kill that candidate.
- **S4.** A candidate fails (8). Record it and do not build.
- **S5.** Budget: 7 agent-days without S1-S4 resolving, or a single Lean slot occupied for more than 24 h by Q78 probes.
  Stop and report to the lead.
- **S6.** The leaderboard (or the literature) posts a verified result that makes the round's question moot, for example one
  below 0.8698 that keeps OpenAI's low estimate (falsifying O1), or an explicit quartic Möbius absorption. Stop, and re-scope
  around reading it.

---

## 7. v1.1 addendum (2026-10-26): the tenth-discriminant target T-565, and Track Q (quadratic real zeros only)

**Why this was added.** CMP-2 released the analytic cutoff h(Q(sqrt D)) = 1 => |D| < 565 (tenth-discriminant v1.3.0,
10.5281/zenodo.23665245). It comes from the determinant method between 565 and 652, and from 7/8 above. The user asked whether
progress toward GRH is the way to narrow further. GRH gives 199 through the same reduction, and 163 is the true
floor, since h(-163) = 1.

**CORRECTION (lead, same day).** A first probe read "-0.00566 at degree 20 and 24 alike" as "envelope-limited, tops out near 563".
That reading was WRONG. -0.00566 is exactly the ramified term log 560/(2*559): at degrees 20-24 the kernel optimiser found NO
positive direction. A second probe read the optimiser's value directly. It is EXPLORATORY: mpmath eigenvalue, main gap only,
with no mode error, no band-uniformity check and no rounding to an integer kernel. On [560, 565], main gap minus the ramified
term:

| | degree 28 | degree 32 |
|---|---|---|
| base | -0.0016 | **+0.0019** |
| RS Table I epsilons x 1/2 | +0.0018 | +0.0054 |
| x 1/10 | +0.0054 | +0.0088 |
| 16 stages | unchanged | unchanged |

So the determinant method is **not shown to be at its limit** (bb: no mode error, no section 8.1 check, unchecked degree-32
conditioning; lever (i) needs a signed mode error about ten orders of magnitude below X1-abs's 4e7). Two levers may matter,
both outside Q78:
- higher kernel degree, which needs a signed (cancellation-aware) Poisson-mode error, since X1-abs's error at degree 28 is
  about 4e7;
- sharper explicit prime bounds than RS 1962.

These belong in a separate determinant-side round, proposed to the user as CMP-3 (the user asked for its plan, 2026-10-26). They are not Q78 tracks.

### 7.1 Target T-565: the translation from sigma0 to D0 (COMPUTED 2026-10-26)

**The translation.** The edge form of the Chowla-Selberg reduction (CMP-1 rcs_edge.py, rcs_curve.py; rcs_grh.py md5 bfcf5805
pinned) has the following consequence. Suppose L(s, chi_{-d}) has no real zero in (sigma0, 1) for every d >= d_M(sigma0).
Then h = 1 forces d < d_M(sigma0), up to the integer step. The values, in Arb at 300 bits, with sigma -> d_M(sigma):

| sigma0 | D0 = d_M | source |
|---|---|---|
| 0.875 (7/8) | 653.99 | OpenAI; kernel-checked d <= 652 (CN-1) |
| 0.87477299 | 652.43 | leaderboard best (Collet), as_of 2026-10-22 |
| 0.8746075 | 651.292 | leaderboard best as_of 2026-10-26 (ArviFoxy, "repeated-mark face family on Sil's fourth-power source face", framework-verified 2026-10-26; refs/qrt_catalogue_2026-10-26.json, md5 85076eb708dd4de73b75ecb22717223f; 32 records; not replayed by us) |
| 0.8698 | 620.0 | O1, the counting ceiling (MODEL) |
| **0.8600403** | **565** | **T-565: beats the released cutoff** |
| 0.8564073 | 547 | the next candidate prime q = 19 (mod 24) below the cut |
| 0.849 | 513.8 | R3, L2 relaxed (MODEL) |
| 0.8456250 | 500 | |
| 5/6 | 455.9 | O2, the architecture floor (MODEL) |
| 0.8133678 | 400 | |
| 3/4 | 295.4 | |
| 0.7540374 | 300 | |
| 2/3 | 233.4 | |
| 1/2+ | 199.12 | GRH; the family floor 64 pi^2 e^{-2 gamma} |

Integer step (bb): sigma0 < 0.8600403 gives D0 < 565 and beats the released cutoff; excluding the next fundamental
discriminant, 564, needs sigma0 < 0.8598448. All rows were reproduced by bb (bb_t565_check.py 7b967c8a).

- **Slope.** Near 0.861, dD0/dsigma0 is about 5.2e3, so 1e-3 in sigma0 is worth about 5 in D0.
- **What T-565 requires.** T-565 is 0.0146 below the as-of record (0.8746075, ArviFoxy, 2026-10-26) and **below O1**. In the MODEL it is reachable only by
  relaxing L2 (R3, Track B) or by Track Q below. It is therefore NOT a hair target; it is consistent with KT-Q78 (8).
- **Uniformity** (wording from bb's review, U1-U4). Above 652, 7/8 already supplies the zero-free input (CN-1: d <= 652). So
  T-565 needs the strip only for d in [565, 652]. That range has 26 fundamental discriminants. Genus theory and the inertness
  of 2 and 3 under h = 1 leave three: 571, 619 and 643 (h = 5, 5 and 3; bb COMPUTED).
  - **What does not count.** Checking them one by one is a finite search, equivalent to computing three class numbers. That
    covers class numbers, sign checks of L(sigma, chi_{-d}), and citing per-d real-zero computations (Watkins- or Platt-type).
  - **What T-565 requires.** For T-565 to measure a method, sigma0 must be one literal for which the strip is proved,
    unconditionally in d, for all d >= D with D <= ceil(d_M(sigma0)). Report D0 = max(D, d_M(sigma0)). The proof must use no
    property of an individual d. A certificate over a real interval of conductors (q-free, as CMP-2's bands) counts; a
    per-integer check does not.
  - **No h = 1 hypothesis.** A strip assumed only under h(-d) = 1 is excluded. On [ceil(d_M(sigma0)), 653] it is equivalent to
    h(-d) != 1, by the zero-location corollary of rcs_curve.py, so it would restate the cutoff: a collapse, KT-Q78 (5).
- **How T-565 enters the KT.** It does not change KT-Q78. It is a reporting target: any sigma0 the round reaches is reported
  with its D0 from this table. A sigma0 < 0.8600403 that passes (0) (or (0Q) for Track Q) and (1)-(9) would give the tenth-discriminant problem a second,
  independent route below 570. It would be released only on the user's word (KT-Q78 (9)).

### 7.2 Track Q: a real-zero-free strip for quadratic characters only (PROPOSAL; INFERRED unless labelled)

**Statement shape (for bb's F0 review before any work).**

    theorem q78_quadratic_real {q : ℕ} [NeZero q] (χ : DirichletCharacter ℂ q) (hχ : χ ^ 2 = 1) (hχ1 : χ ≠ 1)
        {σ : ℝ} (hσ : (σ0 : ℝ) < σ) : DirichletCharacter.LFunction χ σ ≠ 0

  (bb F0: on Mathlib's objects. Imprimitive characters are harmless, and Mathlib covers Re s >= 1, so there is no upper
  bound on sigma. Add a parity hypothesis only if a method needs it. The bridge to chi_{-d} is CN-1's existing one, FROM
  MEMORY.)

**(0Q), a KT-Q78 clause for Track Q (bb K1).** KT-Q78 (0) prescribes q78_dirichlet and q78_zeta. For Track Q, (0) is replaced
by (0Q): the statement above, bb-reviewed before any assembly, with sigma0 an explicit literal, together with the comparisons
sigma0 < 7/8 and sigma0 against the as-of record.

**Track Q controls (bb K2, replacing (3)'s tampered control and (4b) for this track).** The DH zeros used in (3) and (4b)
(0.8085 + 85.7i and 0.89775 + 2442.5i) are not real, so they cannot refute a REAL-zero statement and calibrate nothing for
Track Q. Use principal-form Epstein zetas instead. They have nonnegative coefficients, a functional equation and the CS
expansion, and they fail exactly the Euler-product step (Z_Q = 2 zeta_K iff h = 1). bb certified two in Arb, through the
pinned M +/- B, which bound Z_Q/2 for any h:
- x^2 + xy + 143y^2 (d = 571): a real zero in (0.86110, 0.86130);
- x^2 + xy + 251y^2 (d = 1003): a real zero in (0.90824, 0.90844), above 7/8, so this one control covers every sigma0 < 0.908.

A kernel version needs only two signs, via HCN's general CS with remainder (FROM MEMORY), and does not depend on DHZ-1.

**RELAYED, PENDING FILES** (bb, under CE-1's CE-B1 rule: relayed results are reviewable only as local files with md5s). This is a
certification by the contrarian cloud session, 2026-10-26, COMPUTED with its own derivation and code (epstein_cert.py,
validate_cs.py and epstein_cert.json in its scratch directory; python-flint 0.9.0, 256-bit Arb). It counts as an independent
certification only once those files are held here with md5s.
- **Method.** It re-derived CS from Poisson summation and proved the tail bound in place, |K_nu| <= K_{1/2} for
  0 <= Re nu <= 1/2. It established uniqueness and simplicity on each interval: F' enclosed by arb_series, plus a Cauchy bound
  for T'.
- **Results.** Both brackets certified, each with EXACTLY ONE simple zero:
  - d = 571: beta = 0.86119865391233084595507406(5) +/- 2e-28; Z' in [-14.1, -5.9].
  - d = 1003: beta = 0.90834112666529307367956406(9) +/- 2e-28; Z' in [-24.9, -23.1].
- **Agreement with bb.** bb's brackets are each zero +/- 1.0e-4.
- **Normalisation.** Validated against direct lattice sums at s = 3, 2 and 3/2 (relative agreement 2e-16 to 7e-10; numerical).
- Once the files are held here, the controls will have two independent AI implementations. The
tampered control for Track Q: the same statement with the L-function replaced by the d = 1003 Epstein function must be
REJECTED.

- This is much weaker than QRH. It concerns only real s, only real (quadratic) characters, and is uniform in d. Both the
  Chowla-Selberg edge argument and the CN-1 proof use exactly this: OpenAI's theorem is applied only at real points (CN-1
  Positivity.lean, FROM MEMORY of the HCN draft).
- A sigma0 below the as-of QRH record for this statement would be new (INFERRED). Known results give only
  `(1 - beta) log q >= c` (no-Siegel-zero type), or the fixed half-planes (OpenAI and the leaderboard), which cover all zeros.
  Optional citations (CITED-SECOND, via the contrarian's READ labels):
  - OpenAI's Landau-Siegel paper of 10-01, with a non-explicit c. It is now CITED-READ via bb's REVIEW_OAI_LS_PAPER.md
    (29c37e1b): no error found in Lemmas 2 and 7, (5.1) or (5.6)-(5.7); the Lean statement is faithful to Thm 1; two AI reads, no
    human check. The proof depends on the Euler product, consistent with S-Q2;
  - Kimura 2610.21511v2, explicit c = 5811e-7;
  - Guo, c = 1/100, with no Lean.

**Preliminary source finding for S-Q1** (lead, 2026-10-26; CITED-READ; Track A to confirm).
- **beta_* covers all characters.** beta_* (`paper.tex:378-387`) is the supremum over zeros of ALL primitive finite-order Hecke
  characters over F = Q(sqrt -3), complex zeros included.
- **The high side needs the whole half-plane.** It moves contours of the TARGET's reciprocal 1/L_F^S(s, eta) to
  Re s = beta_* + e ("the reciprocal stays in Re s > beta_*", `paper.tex:5844-5850, 6230-6232`). The logarithmic-control lemma
  (`paper.tex:1588-1590`) uses zero-freeness of the target in Re s > beta_* at every height.
- **Numerators need no zero-freeness.** For the numerator characters only entireness and strip bounds are used
  (`paper.tex:5855-5857`).
- **Consequence for "real zeros only".** OpenAI's architecture is intrinsically a half-plane (Mellin/contour) argument, so
  "real zeros only" cannot be fed into it. The inference is that Q1(a) closes NO for the real-zero restriction. Restricting the
  FAMILY (for example to quadratic targets) may be formally possible, because the high side seems to use zero-freeness of the
  target alone. It would change no exponent unless some constraint depends on the character's order. Track A checks this.
- **So Track Q needs a method that is not OpenAI's.** Its prior now rests on Q2 and Q3 (expected to close) and on a genuinely
  different idea. bb agrees (review section 4): Track Q currently has no named method.

**Questions, in order. Each ends in a written verdict.**
- **Q1, specialisation (source reading plus MODEL; about 1 agent-day; after Track A).** Re-run Track A's constraint table
  (section 1.6) with the target restricted to a REAL zero of a QUADRATIC character. Two things to decide:
  - (a) Does any constraint L1-L3 or H1-H3 depend on the zero being non-real, or on the character's order? Candidates
    (INFERRED): the high side's witness bins, through the symmetry s <-> conj(s); and the family supremum beta_* in the
    continuation principle (`paper.tex:378-387`). If beta_* must range over ALL Hecke characters for the bootstrap to close,
    restricting the target buys nothing, and Q1 closes NO.
  - (b) If something loosens, price it in the MODEL against T-565.
- **Q2, positivity (literature plus a short note; about 0.5 agent-day).** zeta_K = zeta * L(s, chi) has nonnegative
  coefficients. The classical uses of this give only one exceptional real zero near 1 (Landau, Page) and Deuring-Heilbronn
  repulsion: `1 - c/log q` shapes, not strips (FROM MEMORY). The question to settle in writing: is there a known reason
  positivity alone cannot give a fixed strip? Expected answer: yes, the parity barrier. CORE (Phase) and PAR-1 apply, since
  sizes of nonnegative coefficients are phase-blind. If so, Q2 closes with that reason recorded.
  - bb: Q2(i), positivity without the factorisation, is already answered by the principal-form Epstein controls above,
    which is a stronger obstruction than "the parity barrier" (COMPUTED). Q2(ii) (Landau, Page, Deuring-Heilbronn) gives at
    most one exceptional zero.
- **Q3, moments (literature only; about 0.5 agent-day).** Conrey-Soundararajan (2002, FROM MEMORY; to be read at source) prove
  that a positive proportion of quadratic L(s, chi_{8d}) have no real zero in (0, 1), by mollified moments. Settle whether
  any moment method can reach ALL d. Expected: no, since moments control proportions. Record the obstruction precisely.
  - bb: the Conrey-Soundararajan family is chi_{8d} with d > 0, i.e. EVEN characters (FROM MEMORY). The problem needs ODD
    chi_{-d}. Record the parity when reading the paper at source.
- **Q4, calibration (a candidate must fail here first).** These Epstein functions are not Euler products. Real zeros in (1/2, 1)
  occur for Epstein zeta functions of binary forms with k = sqrt(d)/(2a) ABOVE 4 pi e^{-gamma} = 7.0555 (Bateman-Grosswald
  1964, FROM MEMORY; to be read at source). This is the same constant as the CS family floor (CMP-1 rcs_grh.py docstring).
  - v1.1 had the direction backwards ("below"). It was corrected the same day after this check (lead, NUMERICAL, mpmath at 30
    digits on a 1/400 grid; not certified; scratch directory):
    - (1,1,50), d = 199, k = 7.0534: no sign change, max Z = -6.4e-4;
    - (1,1,51), d = 203, k = 7.1239: zero near 0.5575;
    - (1,1,100), d = 399, k = 9.987: zero near 0.8125, consistent with d_M(0.8134) = 400;
    - (2,1,50), (3,1,100) and (3,1,110), with k = 4.99, 5.77 and 6.05: no zero.
  - So every form with k above the threshold, including principal forms of large discriminant, has a real zero in (1/2, 1).
  So a Track Q argument must FAIL on those Epstein functions, and on the zoo fakes EP5 and EPQ2, at a named Euler-product step
  (KT-Q78 (4a)). An argument that uses only the Chowla-Selberg expansion and positivity would also "prove" a strip for them.
  It would be a collapse, and is killed (S-Q2 below).

**Stop rules for Track Q** (added to section 6's list; S1-S6 unchanged):
- **S-Q1.** Q1 finds every constraint unchanged by restricting to real zeros of quadratic characters, e.g. because the
  bootstrap needs beta_* over the full family. CLOSE Track Q with that finding. T-565 then rests on Track B alone.
- **S-Q2.** A candidate does not fail on the Bateman-Grosswald Epstein functions or on EP5/EPQ2 at a named Euler-product
  step. Kill it.
- **S-Q3.** Budget: 1 agent-day for Q1-Q3 combined, as an obstruction memo, unless a specific non-OpenAI method is named
  before the gate (bb's recommendation; the user may extend it to 2). Stop and report.

**Effort and order.** Track Q runs after Track A, which it needs (the constraint table). It may run beside Track B. The total
rises by about 1 agent-day (2 if the user extends S-Q3), to about 7-9.5 with R and D.

**Honest framing.** Neither T-565 nor Track Q is RH or GRH. A uniform real-zero-free strip for quadratic characters below
0.875 would be a new theorem. It would also be the widest uniform real-zero-free strip for quadratic characters yet, and the prior is low: the classical
routes (Q2, Q3) are expected to close with written obstructions. The realistic outputs are those obstructions, plus a
precise statement of which piece of OpenAI's argument, if any, could be specialised. conjecture1_proved = False.

---

## Appendix: files

| file | what | md5 |
|---|---|---|
| `scripts/vertex_routes.py` | the 2x2 relaxation table (MODEL) | 36a0d8c1f0949dabc4542edcbd14756b |
| `scripts/vertex_routes.out` | its output | 9430a30470bb2432168b8455de312fc2 |
| `scripts/vertex_routes_partial.py` | the L2-only and L3-only relaxations (MODEL) | 4bb394902c12f4d961c0fa2908fa90b7 |
| `scripts/vertex_routes_partial.out` | its output | 21b2c2087dcfff80e1abced792243b80 |
| `rerun/{exact_bookkeeping,addendum2_highlaw,floor_analysis}.out` | the ledger scripts re-run today; byte-identical to `C/scripts/*.out` | -- |
| `refs/qrt_catalogue.json` | the leaderboard data, as_of 2026-10-22 | 421aba64b66088448620c7accfc0b5fd |
| `refs/tomoto0_barrier_analysis_b83a73c6.md` | tomoto0's barrier analysis | 0861270afaef96023b105016d8062cd3 |
| `refs/tao_siegel_sketch_2026-10-19.html` | Tao's post, raw HTML, page 1 | 8e3ef73c50420a4dc4d501ab004895ec |
