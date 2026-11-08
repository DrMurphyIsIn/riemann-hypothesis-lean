# Q78 Track A: why 7/8, and what a lower boundary would have to change (WHY_7_8, v1.1, 2026-10-28)

Author: the Q78 Track A agent (Day 1 work stream, after the 16:00 ET reset), for the lead and for bb's review.
**This is an AI review, NOT an operator read-back.** Nothing here was published, posted, or sent to anyone outside the team.
**v1.1 (fix round 1):** applies bb's REVIEW_WHY_7_8.md (c72ca3f5; PASS with three corrections). The pre-edit copy is
WHY_7_8_925c6047.md. Changes: §0, §2.1, §4.2, §5, §6 item 7, §7 and §8. In short: O1's two halves are stated separately;
the E_wt floor row is replaced by timbalud's cited form (73/84); and the floor delta0 of each record is cited or marked INFERRED.
Scope: Q78_SCOPE.md v2.0 (§0, §1, §1.6, §2, §3, §4.1, §5 Track A), parts A1-A4. conjecture1_proved = False. This is not RH
work: a zero-free half-plane Re s > sigma0 with sigma0 > 1/2 says nothing about Re s = 1/2.

Labels (COMMON.md): **PROVED**, **CITED-READ** (file:line, read today), **COMPUTED** (script and output md5 in §8),
**MODEL** (the thread-C exponent model; a reconstruction of the paper's bookkeeping, not a theorem about the Lean),
**EXPLORATORY**, **INFERRED**, **FROM MEMORY**. Nothing FROM MEMORY is load-bearing here.

---

## 0. Verdict

**7/8 is the point ell = 1/6 on the low-side law sigma0 = 11/12 - ell/4, and every road below it runs into the same low
side.** The paper's boundary identity is sigma0 = 1 - h/6 + b/12 = 5/6 + (M - 2 ell)/12. The geometry M + ell = 1 puts it
on 11/12 - ell/4, and ell = 1/6 gives 7/8. All of this is COMPUTED in a1_numbers.py, and the 112 line anchors behind it
pass in a1_anchors.py (CITED-READ). With the paper's own lemmas, the exact vertex is Liu's B_L = 0.8749570698 (COMPUTED,
MODEL). The binding high-side constraint there is the balanced witness bin.

O1 is sharper than the scope states it (COMPUTED exact, MODEL). It has two halves, and they have different status:
- **The barrier is the low side alone (O1-low).** Given L1 and L2 as proved, sigma0 >= 13/15 for ANY high side. That is
  Levy's identity, read in his manuscript and re-verified here; bb reproduced it. Witness-bin counts never enter, and
  neither does the cubic-sieve excess (L3).
- **The floor bin is not a barrier (O1-floor).** The floor bin is a HIGH-side row (H3). Its value depends on the
  floor-bin estimate and on delta0, which is a free parameter.
  - With the floor-bin estimates in use at delta0 = 1/50: 167/192 = 0.8697917 (the paper's E_old), or 73/84 = 0.8690476
    (timbalud's cited form).
  - Either way it tends to 13/15 as delta0 -> 0.

The paper's own reflected-energy lemma, maximised exactly over its dyads, prices the dual-longer regime at exactly
M + ell - 1 (COMPUTED exact, e_ref_lp.py). So L2 is a kink, not a wall. Pricing it instead of forbidding it moves
neither B_L nor O1 (COMPUTED).

**A2 is settled.** The 0.86685 versus 0.8690 disagreement is a sampling artefact of optimize_v3's fixed ell list; no
constraint differs. The two models agree to 1e-6 at identical geometries. The exact optimum at delta0 = 1/1000 is
6509/7509 = 0.8668265 (COMPUTED).

**A3.** I read the five named records and the current best: Collet #69, Gao #68, ArviFoxy #67, timbalud #48/#50, Levy #6,
and ArviFoxy #76 of 10-26.
- Each sits EXACTLY on 11/12 - ell/4 with M + ell = 1, in its own Lean constants or manuscript (CITED-READ, COMPUTED).
- Each relaxes only H1, the high side, by new numerator, moment or counting inputs.
- None touches L1, L2, L3 or the floor bin. O1 therefore applies to all of them, and none falsifies it.
- The best record (0.8746075) has used 7.5% of the room between 7/8 and O1.

**Consequence for the round, resting on 13/15 alone:** T-565 (0.8600403) and sigma*(548) (0.8566156) both lie below
13/15 = 0.8666667, the low-side floor. So no improvement of the crowd's kind, and no high-side improvement at all, can
reach either, at any detector floor and with any floor-bin estimate. That is an exact statement in the MODEL. It
confirms the scope's conclusion that only a change to the low side (Track B, H-DUAL) is in play.

**A4** gives dated correction wording for the "optimum of the method" sentences (§5); nothing is edited.

---

## 1. A1, part 1: the mechanism, line-anchored (Q78_SCOPE §1)

Sources, with the md5s checked by a1_anchors.py:
- paper.tex 992dd73f08fb41539475846001674622 and paper2.tex 3b401f5da164b527a48f0fb7e6a5f845 (openai/math adc7f124);
- the replayed Lean under [local path] replay tools]/OAI/NumberTheory/DirichletL/ (`DL/`).

Every anchor below is checked mechanically: 112/112 PASS (a1_anchors.out). Every number is reproduced exactly:
a1_numbers.out has 54 OK lines and 0 FAIL.

### 1.1 The continuation principle (CITED-READ)
- beta_* is the supremum of the real parts of the zeros of ALL primitive finite-order Hecke L-functions over Q(sqrt -3)
  (paper.tex:376-386, label at 384).
- Prop. lem:continuation-criterion (paper.tex:400-432) needs a low contract `|J| << Z^{C(sigma0)+omega}` (:426) and a
  high contract `|J - f| << Z^{C(beta_*)-sigma}` (:428), with C(s) = s + c of slope one. The proof (paper.tex:434-502)
  uses the Gaussian e^{(s-5/6)^2} only for convergence, so **no exponent depends on the test function**.
- Part I uses C(s) = s - 2/3 (:509); Part II uses C(s) = s - 11/16 with C(7/8) = 3/16 (:514).
- Lean: `PrimitiveContract` is at DL/Hecke/CommonProbe.lean:13, with `x^(3/16+ω)` at :19 and `x^(beta-11/16-σ)` at :21.
  `continuationMargin`, which holds the literal 7/8, is at DL/Supremum.lean:10.

### 1.2 Möbius to theta coefficients (paper 2's outline; CITED-READ)
The scope's paper2 line numbers are off by 20 to 30 lines. The corrected anchors are:

| step | scope said | actual line |
|---|---|---|
| power saving for A_1 gives a half-plane | 208-232 | eq:power-savings at paper2.tex:228 (Step 1 is 214-232) |
| mean square over rows u | 274-300 | eq:intro-ms at :272 |
| `|A_1|^2 << D H^{5/6} + D^2 H^{-1/3}`, giving 11/12 | 300-306 | :292 and :298 |
| Hasse-Davenport absorption `mu gamma_{-1} = chi_n(-1) G^{-1} conj(alpha) gamma_2` | 345-352 | :322 (outline), :850 (eq:convert2, appendix) |
| Patterson's formula `3^{5/2}|b| ...` | 370-376 | :365 |
| quadratic twist `chi_p^{-1} chi_p^{-2} = chi_p^3` | 400-410 | :410 |
| Goldmakher-Louvel "avoids (ML)^{2/3}" | 411-414 | :412 |

### 1.3 Part I's 11/12 (COMPUTED)
The balance `(1 + 5(1+theta)/6)/2 = 11/12 + 5 theta/12` gives 11/12 at theta = 0 (paper2.tex:292-298; a1_numbers P2
rows). The `1/(2k)` deficit result (moment_cap.py) is the ledger's and is not re-run here.

### 1.4 The low side (CITED-READ, COMPUTED)
- **The geometry:** b = 1/8, h = 13/16, ell = 1/6, l_x = 17/48, l_y = 23/48, M = 5/6, and "M + ell = 1" is written in
  the paper itself (paper.tex:6860-6864).
- **The normaliser.** Its general form is `C(s) = s + l_x/2 - 1 + h/6` for any geometry, as Def. def:stage-high-data
  (paper.tex:5583-5590). Part II's instance is `s - 11/16` (:8641, :8794).
- **The low estimate:** `Z^{l_x/2 + b/12} = Z^{3/16}` (prop:probe-low, :8564, display at :8570).
- **The boundary identity:** sigma0 = 1 - h/6 + b/12 = 5/6 + (M - 2 ell)/12, and b cancels (COMPUTED). On M = 1 - ell it
  equals 11/12 - ell/4. *Wording refinement to scope §0:* L2 does not by itself "force sigma0 >= 11/12 - ell/4". The low
  side increases in M, and L2 caps M at 1 - ell, where the low side equals 11/12 - ell/4. Taken alone, the low side's
  floor is 13/15 (§2.1).
- **The Gram factor:** `(Q/Y')(1 + P_a^{1/6} + P_a^2/Y')` (prop:probe-gram, :8340, display at :8353). The exceptional
  frequencies `(k) = a_1^6 e` (:8535) are the sixth-root count. P_a = Z^b (:8586-8588).
- **The length inequalities at d = 1/6 (L4-L6):**
  - `M' >= 1/2` (:8593);
  - `l_x - d >= 3/16`, `l_y - d >= 5/16` (:8596);
  - `l_y - d - 11b/6 >= 1/12` (:8597).

  Lean: DL/Parameters.lean:12-27, with 3/16 at :17 and the 1/12 Gram line at :16. The tuple exponent is f(d) = -d (:8631).
- **The dual-length step (L2):** "Since M' + ell' - 1 = -3d" (:8246) gives `max(H, v + ell_b) = H` (:8264).
- **The excess branch (L3):** `M' + (d - 1/6 - 2 Delta_H)/4` (:8306-8317), with `Z^{M' + ((d-1/6)/4)_+}` in
  lem:probe-row-norm (:8111, display at :8116). The 1/4 comes through the hybrid saving `u = min{v, z_a, (v+z_a)/3}`
  (old-eq:4.7, :7780) of lem:hybrid-energy (:7510), which is built on Heath-Brown's cubic sieve (eq:cubic-large-sieve, :7491).

### 1.5 The high side (CITED-READ, COMPUTED); one upgrade to the model's status
- **Upgrade:** the paper states the **general-geometry high exponent** itself:
  `E_{sigma0}(d;R,g) = a - sigma0 + h(z_0 - 1/6) - a l_y - ell/2 + g + d(R + delta/2 - z_0)` (eq:stage-high-exponent,
  paper.tex:6090-6092). Its Part II instance is lem:high-bin's E(d) (:15699; equation at :15726-15734, C0 = -1/48 at :15734).
  a1_numbers checks the identity exactly. So the thread-C model's high-side formula is the paper's own, CITED-READ, not a
  reconstruction. Only the row counts R at non-published geometries remain model inputs.
- **The counts:**
  - R_* = L(t) at the balanced cutoff (eq:target-cutoff, :15962-15966);
  - the amplification e(r) = max{1, (1+5r)/6} is displayed at :12383 and :15275. The scope's :12362 is the start of
    lem:inverse-amplification;
  - marked moment lem:marked :9250, plain moment lem:plain :12531, row counts prop:detector-counts :15185.
- **H1, the endpoint certificate:** `-E_* >= 49/440640` (lem:balanced-endpoint :15994, bound at :16000, identity at
  :16037-16048; Lean DL/Endpoint.lean:58, :70).
  - The certificate identity and the closed form of -E_* against E(h) are both re-verified (COMPUTED).
  - **The true minimum** is (35 sqrt 16354)/12696 - 1491/4232 = 2.2814736e-4, at y = 0 and **delta\* = 185/138 -
    35 sqrt(16354)/4692 = 0.386638** (COMPUTED; grid cross-check 2.2814737e-4). *Correction:* the scope and ledger give
    "delta ~ 0.3875".
  - The model's sigma_high at the geometry is 7/8 - 2.2815e-4 = 0.8747719 (COMPUTED).
- **The bootstrap:** 0 < Delta <= 1/24 and kappa = 2 beta_* - 1 = 3/4 + 2 Delta (:6816-6820, :15501).

### 1.6 The constraint table (one row per constraint; for bb, and for G1 of the 199 programme)
Slack is in the constraint's own units. The "sigma-slack" column gives how far sigma0 could fall at the published geometry
before the row fails, where that is defined (for a high-side row it is -E, since E carries -sigma0). "Binds" means the row
fails first when the geometry moves toward smaller sigma0.

The k-dependence column (the symbol order, k = 6 here) is **INFERRED**. It follows the ledger's pattern match (§3, §8),
is not derived, and is supplied for G1.

| # | constraint | source (paper.tex / Lean) | value at 7/8 | slack | sigma-slack | binds? | k-dependence (INFERRED) |
|---|---|---|---|---|---|---|---|
| L1 | boundary identity `sigma0 = 1 - h/6 + b/12 = 5/6 + (M-2ell)/12` | :5588, :8570, :8641; Parameters.lean:17 | equality | definition | -- | sets 7/8 | h/k (residue of zeta_F(kz) at 1/k) and b/(2k) (Gram P_a^{1/k}); floor 1 - 1/k |
| L2 | dual-length range: `M + ell <= 1`, priced at e >= M + ell - 1 beyond it | :6864, :8246, :8264; old-eq:4.6 :7785 | M + ell = 1 | **0** | 0 | **YES** (low side); a kink, not a wall (§2.2) | needs a reflection; for k = 2 the reflection is circular (ledger §5.2) |
| L3 | cubic-sieve excess `((1 + 3ell - 2M + d)/4)_+` | :8306-8317, :8116; :7491, :7780 | 0 for d <= 1/6 | zero up to ell = 1/5 on M = 1 - ell | 0 | no; irrelevant to O1 (§2.1) | the 3 of 6 = 2 x 3 (cubic theta, Heath-Brown) |
| L4 | Gram range `l_y - d - 11b/6 >= 1/12` | :8597; Parameters.lean:16 | 1/12 at d = 1/6 | 1/12 (only > 0 is needed; Levy :189) | -- | no | 11/6 = 2 - 1/6 |
| L5 | `l_x - d >= 3/16`, `l_y - d >= 5/16` | :8596; Parameters.lean:14-15 | equalities | 3/16, 5/16 (need > 0) | -- | no | none |
| L6 | `M' >= 1/2` | :8593; Parameters.lean:13 | = 1/2 | an artefact: any M' > 0 gives Q >= 1 | -- | no | none |
| L7 | `P_a = Z^b >= 1`, b >= 0 | :8586-8588 | b = 1/8 | 1/8 | -- | no | none |
| H1 | balanced endpoint `-E_* >= 49/440640` | :15994-16048; Endpoint.lean:58-80; CentralExponent.lean:36-51 (:42); ParametersHighData.lean:43 | true min 2.2815e-4 at y = 0, delta\* = 0.38664 | 2.28e-4 | 2.2815e-4 | **YES** (high side); every crowd record relaxes this row (§4) | alpha = 5/6 = 1 - 1/k; capacity 1/(6 kappa) |
| H2 | large-delta endpoint `E(h) <= -1/48 - delta/16` | :15943-15945; CentralExponent.lean:53-58 | -7/96 at delta = alpha = 5/6, where it is used | 7/96 | 0.0729 | no | through alpha |
| H3 | floor bin, `E(h) <= C0 + 3 delta0/4 = -7/1200` (trivial count R = 1, no witness) | :15846-15849; ParametersHighData.lean:47 | -7/1200; delta0-coefficient 3/4 | 7/1200 | 0.00583 | no at 7/8; **with L1 + L2 it sets O1** | 5h/6 = h(1 - 1/k) |
| H4 | intermediate rows d <= 1/2: `<= -529/2400 + 25 delta/96 <= -49/14400` | :16151-16160 | -49/14400 at delta = 5/6 | 49/14400 | 0.0034 | no | through 1/6 |
| H5 | small rows: `h(17/50 - 1/6) - l_y/2 = -79/800`, plus 2 d_min, gives -63/800 | :15877-15886; ParametersHighData.lean:44 | -63/800 | 63/800 | 0.0788 | no | 17/50 - 1/k |
| H6 | large rows (z_inf free; B_0 = 53/32) | :15891-15918 (B_0 at :15900) | free | unlimited | -- | no | none |
| H7 | prime supply `ell/d >= 8/39 > 1/5 > 7/37`; extension `zeta < 5 ell - h = 1/48` | :16116-16125 | margin 23/1443; above h, 2/185 | 0.0159 | -- | no | 7/37 through alpha and c = 2/9 |
| H8 | principal margins `m_w = 23/960`, `m_z = 13/9600`, `kappa_P < (7/8) min ell_i`; `m_hi = (51/64) Delta` | :15619, :15674-15675, :16182-16183; ParametersHighData.lean:45 | positive | positive | -- | no | 1/600 through the z-contour |
| H9 | principal Euler region D_2: `Re s >= 7/8` | :5574; :4054-4058; local defect :4150-4151 | 7/8 | the estimate needs only x > 401/600 = 0.66833 at z = 33/200 (2/3 at z = 1/6) | 31/150 = 0.2067 | no | 4 - 6x - 6z (from t = 6r + 6) |
| H10 | fourth moment at `kappa = 2 beta_* - 1 = 3/4 + 2 Delta` | lem:plain :12531; :6819 | 3/4 | hypothesis free below 7/8 (ledger item 1); **but the capacity (1-2m)/(6 kappa) is a lever, and the crowd uses it** (kappa* = 2 theta - 1, slot price 6 kappa) | -- | no as a hypothesis; yes as an input to H1 | 6 kappa z |
| H11 | bootstrap `Delta <= 1/24` (from 11/12) | :6817, :15501 | -- | -- | -- | no | 1 - 1/(2k) |

**The Lean's budgets** (ParametersHighData.lean:41-47, CITED-READ):
- count <= 1/32;
- central <= 49/440640 (:43), which is H1;
- geometric <= 63/800, which is H5;
- principal <= 17/48000, which is H8;
- floor <= 7/1200, which is H3.

**Geometry literals in the Lean** (COMPUTED, a1_anchors.out; 2926 .lean files under DL/), as files containing each
literal, first as a substring and then as a digit-bounded token:
- 7/8: 80 / 84
- 3/16: 54 / 36 (the substring count includes 13/16)
- 17/48: 56 / 56
- 23/48: 53 / 54
- 13/16: 38 / 39
- 11/16: 21 / 22
- 49/440640: 16 / 16

*Correction:* the scope lists 87, 57, 57, 54, 39, 22 and 16, which neither convention reproduces. Its point stands: a new
geometry means a fork.

---

## 2. A1, part 2: the barriers (Q78_SCOPE §4)

### 2.1 O1, restated exactly (MODEL; COMPUTED exact; o1_exact.py)
Model: sigma_low = 5/6 + (M - 2 ell)/12 + e/2, where e is the lemma's completed-row excess. Its exact maximum over the
lemma's dyads is `max(0, (1 + 3 ell - 2M)/4, M + ell - 1)` at d = 0 (§2.2).

- **(O1-low) The low side alone gives 13/15. This is the barrier.** This is Levy's identity (levy_weighted_numerator_proof.tex:476-489,
  CITED-READ; there it is `physical_low_barrier` in his Lean, not checked by us):

      5/6 + (M - 2ell)/12 + e/2 - 13/15 = (1/5)[e - (1+3ell-2M)/4] + (1/60)[e - (M+ell-1)] + (17/60) e.

  It is re-verified symbolically, and bb reproduced it (bb_o1_check.py 27ee3c23). Equality holds only at
  (ell, M, e) = (1/5, 4/5, 0). This holds for **any** high side: counts, numerators, moments.
  - (bb (a)) Under the paper's HARD L2 (M + ell <= 1, whose application is at :8246-8264), O1-low needs no LP: g2 =
    e - (M + ell - 1) >= 0 holds trivially. e_ref_lp.py matters only for the "kink, not a wall" claim beyond M + ell = 1
    (§2.2).
- **(O1-floor) Adding the floor bin: a high-side result, not a barrier.** The floor bin is row H3. It has delta0, the
  trivial count R = 1, q = delta0/2 and d = h; its exponent is the paper's eq:stage-high-exponent at R = 1. Its value
  depends on which floor-bin estimate is used and on delta0, which is free. Then:

  | floor form | sigma_F(delta0) (exact) | delta0 = 1/50 | 1/200 | 1/1000 | limit |
  |---|---|---|---|---|---|
  | E_old (paper's pointwise numerator; :6090, :15846) | (18 delta0 + 13)/(3(6 delta0 + 5)) | **167/192 = 0.8697917** | 0.8674619 | 6509/7509 = 0.8668265 | 13/15 |
  | timbalud's floor_reserve (marked-high LocalReserves.lean:146, CITED-READ, not replayed): `51/100 + h/3 + 51 ell/100` at delta0 = 1/50, which is E_wt's shape (-l_y/2, no d delta/2 term) WITHOUT the q(2 l_y - d)/(12 kappa) saving; general-delta0 shape `(1+delta0)/2 - l_y/2 + 5h/6 - ell/2 + delta0 ell/2` | (7 delta0 + 13)/(3(2 delta0 + 5)) | **73/84 = 0.8690476** (ell\* = 4/21) | -- | -- | 13/15 |
  | HYPOTHETICAL: E_wt WITH the saving (v1 called this "the crowd's floor form"; no cited source uses it in a floor bin, and Levy uses E_old for delta <= 1/3, :272-273) | (76 delta0 + 117)/(3(23 delta0 + 45)) at kappa = 3/4 | 5926/6819 = 0.8690424 | 0.8672651 | 0.8667866 | 13/15 |

  - The optimum is at b = 0 and M = 1 - ell, at ell\* = (1 - 2 delta0)/(5 + 6 delta0) (E_old); ell\* = 0.1875 at 1/50.
  - A 2001 x 2001 grid with the priced L2 and no hard M + ell <= 1 cut reproduces the E_old values to 3e-5. bb's own grid,
    with the hard L2, gives 0.86984 and 0.86688.
  - In the same coordinates E_old - timbalud = delta0 ell (COMPUTED, o1_exact.py (f)): timbalud gains exactly delta0 ell.
  - d sigma_F / d delta0 at 0 is 0.16 (E_old), so sigma_F is strictly above 13/15 for delta0 > 0. That says how this
    floor-bin estimate behaves; it is not a lower bound for the method.
- **What this changes in the scope's O1 statement:**
  - (i) The hypothesis "ANY row counts R >= 1 - delta" is unnecessary. The witness bins never enter; only the floor bin
    does.
  - (ii) L3 is irrelevant: the optimum ell\* <= 1/5 lies where the excess vanishes on M = 1 - ell. This agrees with the
    scope's own vertex_routes_partial "noexcess" row (0.86981).
  - (iii) "0.8698 at delta0 = 1/50" is a high-side value. It depends on the floor-bin estimate (0.86979 E_old; 0.86905
    timbalud's form) and on delta0. It is not a barrier.
  - (iv) **13/15 is a valid lower bound for the low side as proved, at any delta0.** The ledger's original item 6 sentence
    ("proved low-side lemmas, any high side: 13/15") was therefore correct as a lower bound. Addendum 2 was right that it
    is not attainable with the paper's counts. Both statements hold; they answer different questions.
  - (v) The scope says three independent models agree. vertex_routes.py re-implements the ledger's bookkeeping, so the two
    are one model; the independent confirmations are tomoto0's barrier B (CITED-SECOND via the scope, not re-read here)
    and Levy's identity (CITED-READ).
- **What would falsify O1:** O1-low is falsified by a verified record below 13/15 that keeps L1 + L2 unchanged. A record
  below sigma_F(1/50) with L1 + L2 kept would only show a better floor-bin estimate or a smaller delta0; it is not a
  falsification. §4 checks the current records: none is below either.

### 2.2 L2 is priced, not forbidden, and the price is the diagonal term (COMPUTED exact; INFERRED ranges)
- The lemma's exponent (old-eq:4.4-4.7, paper.tex:7759-7790) contains `max(H, v + ell_b)` (:7785). So lem:reflected-energy
  has no hypothesis M + ell <= 1; only its application uses it (the ledger said this too).
- e_ref_lp.py maximises E_ref exactly, as six rational LPs by vertex enumeration over (v, ell_b, z_a, B_0, A_0, N_0, O, H),
  under the application's ranges (paper.tex:8214-8245: H <= M' - O, 2A_0 <= O, N_0 <= A_0, z_a <= ell'). The maximum is
  **exactly** `M' + max(0, (1 + 3 ell' - 2M')/4, M' + ell' - 1)` at all 11 test points, for example:
  - (M', ell') = (3/5, 1/5): +1/10, the paper's branch;
  - (1, 1/5): +1/5, the dual-longer branch.
- The paper's branch is attained with a nonzero powerful part O. A first grid check that omitted O gave a smaller value
  and was discarded; it is not used.
- **L2 is a kink, not a wall.** Beyond M + ell = 1 the lemma pays M + ell - 1 in energy: half of it in sigma, so the low
  side's slope in M goes from 1/12 to 7/12.
- **It does not move B_L.** At Liu's vertex, with t = M + ell - 1 >= 0: d low = -dl/4 + 7 dt/12, and the balanced bin
  moves by d high = 1.08288 dl - 0.69429 dt (its b-coefficient vanishes at R_* = 2/3). Both decrease only if
  dl > 2.333 dt and dl < 0.641 dt, which is impossible for dt > 0 (COMPUTED). The same holds for O1-floor.
- **For H-DUAL** (scope §4.2): the lemma's own price for a dual longer than the row is exactly the column-minus-row
  length. That is consistent with H-DUAL's premise. It is still a hypothesis about every coefficient-agnostic bound, not
  checked. It is Track B's to test by E-B.

### 2.3 O2, the architecture floor 5/6 (COMPUTED in the ledger's floor_analysis, which the scope re-ran byte-identically)
- With e = 0 and no L2: sigma_low = 5/6 + (M - 2 ell)/12 >= 5/6, since M >= 2 ell + b (l_x >= ell, the rescaling).
- 5/6 is reached at ell >= 1/2, M = 2 ell, where the floor bin 4/3 - ell (delta0 -> 0, b = 0) is <= 5/6. This needs L2 gone.
- Not re-derived beyond this check.

---

## 3. A2: 0.86685 versus 0.8690 at delta0 = 1/1000 (settled; COMPUTED; a2_models.py)

- **No constraint differs at the optimum.** At identical geometries (b = 0) the ledger's model (geometry_lp,
  optimize_geometry, optimize_v2 and optimize_v3, run unchanged from copies) and vertex_routes agree to 1e-6 in both
  sigma_low and sigma_high, for example 0.866826 / 0.866826 at (ell\*, 1 - ell\*). The floor bin binds in both.
- **The cause is sampling in optimize_v3.**
  - Its scenario-D scan evaluated ell only on {0, 1/6, 0.18, 0.2, 0.3, ...}.
  - Its M grid has step (2.5 - 0.4)/220 = 0.00955, whose largest admissible point at ell = 0.2 is 0.7914, not 1 - ell = 0.8.
  - The published 0.86900 is its value at ell = 0.18 exactly; the exact restricted optimum there is 0.868976.
  - At ell = 0.2 its grid gives 0.873204 (published 0.87323), against an exact 0.867467 at M = 0.8.
- **Re-running both models:** optimize_v3's own best_at_ell, on a fine ell grid with M = 1 - ell included, gives 0.866867;
  vertex_routes.refine gives 0.866850. The exact value is **6509/7509 = 0.8668265** at ell\* = 0.199361 (o1_exact.py).
- **The re-run:** optimize_v3.py re-run unchanged reproduces its saved output **byte-identically** (md5 a02ea710; 45.8 s).
- *Correction:* the ledger's "0.8690 at delta0 = 1/1000" and its scenario-D "0.8701 at delta0 = 1/50" are grid values.
  The exact values are 0.8668265 and 167/192 = 0.8697917.

---

## 4. A3: the leaderboard records

### 4.1 What was read (source reading only)
- All fetches were read-only HTTP GETs of public pages: GitHub API, raw.githubusercontent and the Gao PDF.
- I used curl rather than WebFetch, to keep exact bytes, since WebFetch summaries are lossy (scope §2.2).
- No build, no execution of external code, no contact, no PR or comment.
- Files and md5s are in §8. I did NOT read the records' proofs: Collet's submission alone is 3,548 Lean files and 30.8 MB.
- What I read was the records' manuscripts, PR bodies, metadata, and the Lean files that fix their geometry and their
  low-side reflected-length lemma.
- Collet's "standalone paper" URL returned 404 at fetch time. Her earlier Cycle61 paper (the affine step all later records
  use) was fetched; it was skimmed only for vocabulary.
- **Vocabulary trap for the reviewer:** the crowd's "LOW/HIGH" (for example ArviFoxy's "LOW children", Gao's "LOW
  continuations") are rows of the moment dictionary, split at a junction q_0. They are NOT the probe's low and high sides
  (L-rows and H-rows of §1.6).

### 4.2 Results (CITED-READ inputs, COMPUTED checks; a3_records.py)
In the table, theta - (11/12 - ell/4) and M + ell - 1 are checked exactly with rationals, and "room used" is
(7/8 - theta)/(7/8 - sigma_F) with the E_old floor at delta0 = 1/50.

| record (PR; verified) | theta | ell | theta - (11/12 - ell/4) | M + ell - 1 | source of the geometry | room used | relaxes |
|---|---|---|---|---|---|---|---|
| Levy, weighted numerator (#6; 10-10) | 10499/12000 = 0.8749167 | 167/1000 | 0 | 0 | manuscript :146-150, :194 | 1.6% | **H1** through the exponent itself: E_old -> E_wt (:257-269), a weighted fourth moment of the reflected numerator; kappa = 3/4; "the direct [low] estimate ... follows from the original estimates without a new cancellation input" (:174-194) |
| timbalud, marked high-zero count (#48; 10-15) | 437429/500000 = 0.874858 | 62713/375000 | 0 | 0 | Lean Cycle62/Arithmetic/Constants.lean:28, :46 | 2.7% | **H1** through the counts R: prime-slot amplitudes kept in high-zero (marked) counting, plus common-allocation width conservation (PR body); kappa\* = 2 theta - 1 (Constants :14, :31) |
| timbalud, asymmetric + radical (#50; 10-14) | 0.8748559 | 1254323/7500000 | 0 | 0 | Lean Cycle63/Arithmetic/Constants.lean:28, :46 | 2.8% | **H1** through the counts: separate inverse and plain slot selections, and a coupled radical penalty |
| ArviFoxy, two-level affine (#67; 10-20) | 0.874817065 | 11/3 - 4 theta | 0 (definition :40) | 0 (:156) | Lean Cycle63/Arithmetic/Constants.lean:24, :40, :156 | 3.5% | **H1** through the moment input: a second affine step in Collet's source construction, with the slot price kappa_2 = 0.698 in place of kappa = 0.750 and joint zero-density counting of the returned HIGH rows (PR body). Its low-side lemma takes H <= (1 - ell) - 2d (LowReflectedLength.lean:18) |
| Gao, five-step affine (#68; 10-21) | 0.8748087 | 11/3 - 4 theta | 0 | 0 (y = h - 2 ell, x = 1 + ell - h) | paper p. 4 (proof of Thm 1) | 3.7% | **H1** through the moment input: a whole-root moment on the window m1 + m2 + lambda s <= B, native price kappa_0 = 4499/6000 < 3/4, and an affine-plain count R_aff; the final comparison (12) is Levy's E_wt form |
| **Collet, finite ordinary source moments (#69; 10-22)** | 0.8747729897 | 4c - 1/3 = 0.16757 | 0 | 0 | Lean Record1252270103Finite/ReturnConstants.lean:6-16 | 4.4% | **H1** through the moment input: a finite global induction over 64 seed plus 221 derived source faces `m1 + m2 + lam s <= B M` (Source/Core/Contract.lean; Graph/GraphContract.lean: seedK, finalK for 6(2 beta - 1)) |
| ArviFoxy, repeated marks on Sil's face (#76; 10-26; outside the five) | 349843/400000 = 0.8746075 | 4c - 1/3 = 0.16824 | 0 | 0 | Lean FinalReturn/ReturnConstants.lean:8-18 | 7.5% | **H1**: Sil's fourth-power source face (slot cost 3.72 in place of 9/2) plus repeated marks (catalogue method line only) |

- **Common structure** (CITED-READ, COMPUTED):
  - every record keeps the paper's normaliser `C(s) = s - 5/6 + l_x/3 + ell/6` (for example Cycle63 Assembly/Geometry.lean,
    `signal_at_boundary : signal theta = x/2 + (y - x)/12`);
  - each sits on L2 (M + ell = 1) with L3 slack ((5 ell - 1)/4 is about -0.04);
  - the floor delta0, where it is visible (fix round 1, bb (c); a3_records.py):
    - **#69:** `d0 := 1/200` in ReturnConstants.lean:21 is the oldSmall d-edge, NOT the floor. The floor bin is
      `reserve_floor` at ReturnConstants.lean:135-137 (CITED-READ). It equals exactly (theta - E_old floor at a = 51/100,
      i.e. delta0 = 1/50, R = 1, d = h) - 1/200 - (67/100)(dp - h), with residual 0 (COMPUTED). Its coefficients
      51/100 y and 67/100 = 1 + 1/100 - 17/50 identify a = 51/100.
    - **#48/#50:** floor_reserve's constant 51/100 (LocalReserves.lean:146).
    - **Levy:** :202 and :326.
    - **#67, #76, Gao #68:** not visible in the files read, so **INFERRED** (inherited layouts; #76's ReturnConstants
      header says it follows Collet's final stage).
  - E_old floor-bin slack at each record's own geometry is 0.008 to 0.012, and supply ell/h is about 0.21 > 7/37;
  - the crowd's gains all come from letting ell grow from 1/6 (to 0.16824 at best) along the low-side law, by relaxing H1.
- **Check against O1:**
  - all records keep L1 and L2, so O1 applies to each;
  - the best record is 0.0079 above 13/15 (the barrier), and 0.0048 above sigma_F(1/50) with E_old (0.0056 above timbalud's
    73/84). The "room used" column assumes the E_old sigma_F(1/50);
  - **none falsifies O1.** KT-Q78 stop rule S6 is not triggered.
- **The catalogue snapshots** (CITED-READ; the scope's files):
  - as_of 2026-10-22: 27 records, 22 below B_L;
  - as_of 2026-10-26: 32 records, 27 below B_L, best 0.8746075.

  The record has moved again since the scope. Quote it with as_of.
- **The crowd's lever, H10.** The ledger is right that kappa >= 3/4 does not bind as a hypothesis. But the plain capacity
  (1 - 2m)/(6 kappa), the "slot price" 6 kappa, is what the affine and fourth-power source constructions improve
  (6 kappa_2 = 4.19 in #67, 3.72 in #74/#76, against 9/2). So the scope's H10 note "kappa-freedom worth 5e-8" (Mori, FROM
  MEMORY) understates the lever. It is still a high-side lever, capped by O1.

---

## 5. A4: dated correction text for Q78_SCOPE §2.3 (wording only; the user's decision; nothing edited)

**The target sentences**, in telperion/docs/SEXTIC_BOTTLENECK_2026-10-11.md at af4fde89, md5 df5783ac
(CITED-READ):
- §1 line 17: "the optimum of the whole architecture at kappa = 3/4 is 0.87495707";
- §4 lines 70-71;
- §7 lines 282-285: "Liu's result is therefore this route's limit, and Lambda <= ... 0.2811856 is the best the method can
  give";
- §8 lines 296-297: "the optimum is Liu's 0.874957 ... 0.874957 as the formalized optimum of the method".

The explorer and artifact wording is FROM MEMORY (scope §2.3); I did not locate it.

**Proposed note, to append at the head of §8, or as a dated note under §1:**

> **Correction (2026-10-28).** In this note, "the optimum of the architecture", "this route's limit", "the best the method
> can give" and "the formalized optimum of the method" mean the optimum **with OpenAI's own lemmas** at kappa = 3/4: the
> paper's row counts, moments and pointwise numerator bound. They do not mean a limit of the method.
>
> As of 2026-10-26, the public QuasiRiemannTracker leaderboard (GTimG/QuasiRiemannTracker, catalogue as_of 2026-10-26)
> lists 27 framework-verified records below 0.874957. The best is 0.8746075 (ArviFoxy, PR 76). This programme has not
> replayed any of them.
>
> Each record we read keeps OpenAI's low estimate unchanged: boundary 11/12 - ell/4 with M + ell = 1, in the record's own
> Lean constants or manuscript. Each lowers the boundary by new high-side inputs: a weighted numerator moment, and new
> moment and counting estimates for the detector rows.
>
> What survives is this. With OpenAI's lemmas the optimum is 0.874957 (Liu). With OpenAI's low estimate and any high-side
> input, no boundary below 13/15 = 0.8667 is possible; with the floor-bin estimates in use at delta0 = 1/50, about
> 0.869-0.870. Only the 13/15 is a barrier: the second figure is a high-side value that depends on the floor-bin estimate
> and on delta0. Both are model results (Q78 Track A, WHY_7_8.md §2.1), not theorems about the Lean. "Nothing in it
> reaches 0.87" remains true of every record to date. The sentence "Lambda <= 0.2811856 is the best the method can give" is
> withdrawn in the same sense.

**Short form for the explorer or artifact** (anywhere "optimum of OpenAI's method" appears):

> "Liu's 0.874957 is the optimum with OpenAI's own lemmas (kappa = 3/4). Public framework-verified records below it exist
> (best 0.8746075 as of 2026-10-26; not replayed by this programme). All keep OpenAI's low estimate, which caps any such
> route at 13/15 (model)."

---

## 6. Corrections to Q78_SCOPE v2.0 found by this pass (for the lead and bb)

1. **§1.2 paper2 anchors:** off by 20-30 lines; corrected in §1.2 above.
2. **§1.5 and §1.6 H1:** the argmin is delta\* = 0.386638 at y = 0, not "~0.3875". The minimum 2.2815e-4 is right.
3. **§1.5:** the general high exponent is the paper's own (paper.tex:6090), so the high-side formula is CITED-READ, not a
   reconstruction.
4. **§1.6 Lean literal counts:** 80/54/56/53/38/21/16 (substring) or 84/36/56/54/39/22/16 (token), not
   87/57/57/54/39/22/16.
5. **§1.6 H2:** -7/96 at delta = alpha, where it is used (-1/48 is only the delta -> 0 bound).
6. **§0, low side:** "L2 forces sigma0 >= 11/12 - ell/4" holds on M = 1 - ell. The low side alone has floor 13/15.
7. **§3 and §4.1 O1:**
   - the counts hypothesis is unnecessary and L3 is irrelevant;
   - O1's two halves differ in status. O1-low (13/15) is the barrier. O1-floor is a high-side row (H3) whose value
     depends on the floor-bin estimate (0.86979 E_old, 0.86905 timbalud's 73/84) and on delta0;
   - the limit 13/15 is exact;
   - the "three independent models" are two (the ledger and vertex_routes are one model) plus tomoto0, with Levy's
     identity as a fourth, independent confirmation of the 13/15 part.
8. **§3 model disagreement:** settled. It is a grid artefact; exact 6509/7509.
9. **§2.2:** as of 10-26 there are 27 of 32 records below Liu, best 0.8746075. The scope's text has 22 of 27 as of 10-22.
10. **§1.6 L2:** the reflected-energy lemma prices M + ell > 1 at exactly M + ell - 1 (e_ref_lp.py). The wall is a kink,
    and pricing it moves neither B_L nor O1.

---

## 7. For bb (review) and for the user (decisions)

**For bb:**
- (a) Check e_ref_lp.py's reading of the lemma's variable ranges (paper.tex:8214-8245). That reading is INFERRED; the
  optimisation itself is exact.
- (b) Re-derive O1-floor's closed forms, and Levy's identity, by your own code.
- (c) Confirm or refute the A3 classification. It rests on manuscripts, PR bodies and geometry constants, not on the full
  proofs.
- (d) Is the E_wt floor legitimate? RESOLVED by bb: not as attributed. It is replaced by timbalud's cited form (73/84); the
  E_wt-with-saving row is kept only as HYPOTHETICAL.
- (a), (b) and (c) were answered by bb in REVIEW_WHY_7_8.md: consistent, reproduced, and confirmed, with the delta0 point
  now fixed in §4.2.

**For the user:**
- (e) Whether to apply the §5 correction to SEXTIC_BOTTLENECK and the explorer. It is a public-record change, so it is
  your word.
- (f) Nothing here suggests building anything. The "relax H1" route (the crowd's) is capped by the 13/15 low-side floor (O1-low) below both T-565 and the
  547 target, so KT-Q78 (8) bars it for this programme. Track B (L2 / H-DUAL) remains the only route in play.

**Not done (outside A1-A4):** the KT-Q78 (4a) confirmations "Track A to confirm" for the TW and G fakes (scope §6) were
not attempted.

---

## 8. Files (md5 computed in the command that listed them; the stream directory is q78/A/)

| file | what | md5 |
|---|---|---|
| scripts/a1_anchors.py / .out | 112 line anchors (all PASS) and Lean literal counts | 71a3106162399e0d7a4cf5f48e15a6bc / 1e8c5e7b4d7a470cb400bab044e8de9f |
| scripts/a1_numbers.py / .out | every §1 and §1.6 number, exact (54 OK, 0 FAIL) | f766159cf2e277a4912b6d6af0b03e3d / fc3c7a3fbce21086740fca82e102e11f |
| scripts/o1_exact.py / .out (v1.1; adds part (f), timbalud's floor form) | O1-low (Levy identity), O1-floor laws, A2 exact value, the B_L stability check | 65fcdef582c37a74cf8cd14647ccbdf2 / b0ab195451a4f427b3d1f38d9c75a074 |
| scripts/o1_exact_328bbe5e.py, o1_exact_77eb9c9a.out | pre-edit copies (v1) | 328bbe5e1d3981b6218b0f666100fc44 / 77eb9c9ac47a454d1ae4b12ef5712098 |
| scripts/e_ref_lp.py / .out | exact LP maximum of E_ref (L2 price, L3 tightness) | 90ff604f54176568990a126ba40da9f2 / 4dbdebadcecca2c635bbd50ba9496b97 |
| scripts/a2_models.py / .out | the ledger's model and vertex_routes, side by side | 34451c7594a72896cd702adc53daa2d2 / f855680b8493ef0905720f316815b55e |
| scripts/a3_records.py / .out (v1.1; adds the #69 reserve_floor identity) | records against the low-side law and O1 | 197b321d75e7650c43331c4c165878d3 / 122aa435aa11a1c81df94afd4098accd |
| scripts/a3_records_d4117b94.py, a3_records_c6e6e2bb.out | pre-edit copies (v1) | d4117b945682feb52db8afed9a263a74 / c6e6e2bbd5e8c6a3d8a121df4f3a9479 |
| WHY_7_8_925c6047.md | pre-edit copy of this memo (v1) | 925c6047774d61437b0f33cdaacbed84 |
| REVIEW_WHY_7_8.md | bb's review (PASS with three corrections) | c72ca3f567bd03096ea1d1d102456eca |
| scripts/copies/{geometry_lp,optimize_geometry,optimize_v2,optimize_v3}.py | read-only copies; identical to C/scripts | 23d849b8bb6e62659b764268e1793817, 9f2b1b86854da1f736b10c62a2f84f7f, 69a9e2dee159a8e3ac81f4b4001ee03e, 2ef57445c888fd6cfc55f4585218a282 |
| scripts/copies/optimize_v3.out, optimize_v3.rerun.out | saved output and today's re-run (byte-identical) | a02ea710d8df17cacb075496cf8fdb62 (both) |
| scripts/copies/vertex_routes.py / .out | read-only copy of the scope's script | 36a0d8c1f0949dabc4542edcbd14756b / 9430a30470bb2432168b8455de312fc2 |
| refs/levy_weighted_numerator_proof.tex, _lemma.tex | GTimG@d716ecaa public/proofs/akashlevy-... | b95233f8a808f279b5e5ef81df1e5c65, 83513c65b66231ca16767d72bc811421 |
| refs/gao_five_step_paper.pdf | Gaozhongpai@5085baa8 submissions/gao-five-step-affine-20261020/paper | 27651dba7daa0f3bab70bdab3d2e05fe |
| refs/collet_cycle61_paper.tex | HaileyStorm.github.io main, research/cycle61-qrh-boundary | b68af908ca556c6a2e30d9b608912d31 |
| refs/pr_{6,48,50,67,68,69}.json | PR bodies (GitHub API) | bf3821db975b7f9bc720146b08d8da3a, 82113532a5215cc06066c416c20ca77b, f88237d30b6fdaae9e70db52f4f5ca0b, 075b724e92ea2b40e48580167cdd014a, 4bedebc6cc7a5f007a0fe62380b6bf7f, 262ccc5052e8ffc1878833b688abff4c |
| refs/meta_*.json | submission metadata at GTimG@ac76d5ef | listed in the shell log; not load-bearing |
| refs/lean/collet69__Record1252270103Finite_ReturnConstants.lean | Collet #69 geometry (ac76d5ef) | b82c177082d3688840fb07cdfee69c62 |
| refs/lean/two-level-af__Candidate_Cycle63_Arithmetic_Constants.lean | ArviFoxy #67 geometry | df4931469be70efa3c8b431de55a2bb8 |
| refs/lean/marked-high-__Candidate_Cycle62_Arithmetic_Constants.lean | timbalud #48 geometry | ce2008e767e952edee66589044267987 |
| refs/lean/radical-asym__Candidate_Cycle63_Arithmetic_Constants.lean | timbalud #50 geometry | cd0b62a4d77691a503d6a4cfb91565c7 |
| refs/lean/arvi76__FinalReturn_ReturnConstants.lean | ArviFoxy #76 geometry (GTimG@2fd55e03) | 24de490a99017f2a6f564b803510ffaa |
| refs/lean/marked-high-__Cycle62_Arithmetic_LocalReserves.lean | timbalud floor_reserve (:146; E_wt's shape without the saving; sigma_F = 73/84) | be9f321d14dc4d0f1c0787f294c39c8c |
| refs/lean/two-level-af__..._LowReflectedLength.lean | the records' low-side lemma with H <= (1 - ell) - 2d | 61511e226ec8cb3b8d62d99752be8807 |
| refs/tree_ac76d5ef...json | GitHub tree listing at Collet's source commit (7.4 MB) | 1af28695fd29e14c7aac64b49d9d77ff |

The external sources are pinned as follows:
- **Records:** Apache-2.0 per the catalogue. They were read only; nothing is reused.
- **The paper:** openai/math adc7f124.
- **The Lean:** the replayed tree under [local path] replay tools], read only.
- **The sextic note:** read at [Arda checkout] af4fde89, read only. It was not edited.
