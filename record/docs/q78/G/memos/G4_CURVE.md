# G4: certify the requirement curve (G_PROGRAMME v1.6 §3, items (1)-(3)); AI work, NOT an operator read-back

*G4 agent, 2026-10-28. Brief: BRIEF_G124.md 2125a14d. Plan: G_PROGRAMME.md 562e8f95. Governance: wed1/COMMON.md 3aee8efb.*
*Branch Z yardstick. This memo states NO candidate and claims NO "improvement". It certifies the target that any zero-input
result is scored against.*

## Verdict

All three items are **CERTIFIED** with Arb (python-flint 0.9, outward rounding). The two pinned scripts were copied, md5-asserted
and not edited.

- **(1) PASS.** d_M is strictly increasing on (1/2, 1). This is PROVED from an Arb certificate, which runs in about 6 seconds.
  - The proof first rewrites the function exactly, using the functional equation:
    log d_M(1/2 + x/2) = 2 log(2/pi) + 2 Phi(x)/x, with Phi odd.
  - It then certifies Phi'' > 0 on (0, 1), with Taylor models and Cauchy-circle tails.
  - Consequences:
    - inf d_M = lim_{s->1/2+} d_M = 64 pi^2 e^{-2 gamma} = 199.1207700375704, and the infimum is NOT attained;
    - rcs_grh's open H4 is CLOSED;
    - with the pinned B carried, (1/2, lo(q)] ⊆ I_q ⊆ (1/2, hi(q)) for every q tested, with hi - lo < 1.6e-12.
  - The expansion at 1/2 is certified (§1.4):
    log d_M(1/2 + delta) = log(64 pi^2 e^{-2 gamma}) + 8 c_3 delta^2 + 32 theta delta^4, with c_3 = 0.666740772154301 and
    theta in [-3e-7, 0.40101] for delta <= 1/40.
    So d_M = 199.1208 + 1062.0955 delta^2 + ..., which confirms bb's "1.07e3 delta^2".
- **(2) PASS.** There are 137 fundamental q in [200, 652] (-q fundamental; the first is 203, the last 651). For every one of them,
  sigma*(q) = sup I_q is enclosed in a certified bracket [lo, hi] of width at most 1.54e-12.
  - lo is a certified INTERIOR point of I_q.
  - The CLOSED-window requirement "every real zero beta of L(s, chi_{-q}) has beta < sigma*(q)" is implied by beta <= lo(q).
    No window starting at or above hi(q) suffices for this route.
- **(3) PASS.** c_req(q) = (1 - sigma*(q)) log q is certified on 6564 grid points in [200, 1e8]: every integer from 200 to 1000,
  then steps of ratio at most 1.002.
  - Between grid points the envelope is PROVED from the monotonicity of I_q in q. For q >= 1000 its relative slack is at most
    2.43e-3.
  - kappa_req = (1 - sigma*) sqrt q falls from 6.67 (q = 200) to 1.9158 (q = 1e8). This is consistent with the 6/pi = 1.9099
    limit (INFERRED).
  - The 7/8 row crosses exactly between 653 and 654.
  - c_req(6.5e7) = 0.00427754.

V2's exploratory table (G_VARIATIONS) and bb's bb_window_check are **REPRODUCED** to every printed digit, as is the pinned
rcs_curve's output to 12 digits.

**One new observation for bb, on G3 calibration (INFERRED).** bb's eight ladder zeros of the principal-form Z_Q (203 ... 1003)
coincide with sigma*(q) to all 4 printed digits (§2.3). The ladder controls sit exactly at the closed-window edge.

## 0. Files (all under q78/G/memos/g4/; every md5 was computed in the command that wrote the file)

| File | md5 | Role |
|---|---|---|
| rcs_grh_bfcf5805.py | bfcf5805fd4d2106bd3b41612a00d2ed | pinned copy (M, B, dM); never edited; md5-asserted on every load |
| rcs_curve_b7980f94.py | b7980f943ec799869f629a25305d5302 | pinned copy, run as a cross-check |
| rcs_curve_b7980f94.out | 57c5a0f69723a1b084b8ba94e56eff28 | its output |
| g4_dM_monotone.py | 30c1cd4313325f3b4887d49f7026e459 | item (1) certificate |
| g4_dM_monotone.out | 3856ad2e8ee5a1118b3a534d129645e8 | its output (VERDICT True) |
| g4_sigma_curve.py | 64e68a9165cadbc332f26936617f9400 | items (2) and (3) |
| g4_sigma_fund.out | 0c4b1f7583377dc36815d3f568db451b | item (2): the 137-row table |
| g4_curve.out | e38ed6ec6baa5ad52ab04ae397f4adcc | item (3): summary, selected values, 7/8 crossing |
| g4_curve.csv | 57c9b7c9b5f39327a8c5591a899419fc | item (3): 6564 rows q, lo, hi, c_req and kappa_req bounds (outward-rounded) |
| g4_ladder_compare.py / .out | cefbead55511d10d4bab350261f5986b / 0e274db363770646c6a6844bf31f0c90 | §2.3 side check |

Superseded drafts are kept, not used:
- g4_dM_monotone_v0_51a49162.py: its Lagrange remainder used ball evaluation of Arb's zeta series, which comes out nan on balls
  touching 0;
- g4_sigma_curve_v0_921a87ba.py: lo was bisected to 1e-16, so L could not be certified;
- g4_sigma_curve_v1_9138efb0.py: one ball [1/2, 1] for B gives nan;
- g4_sigma_curve_v2_e8d0af79.py: rounded-to-nearest decimals;
- g4_sigma_curve_v3_2467cc96.py: a name-shadowing crash in the curve part. Its fund output is byte-identical to the final one.

Compute: one process at a time, BLAS threads 1, total CPU under 2 minutes. Disk: 132 GiB free.

## 1. Item (1): d_M is strictly increasing on (1/2, 1)

### 1.1 Exact reformulation (PROVED)

**Setup.** The pinned function is d_M(s) = F(s)^{1/(s-1/2)}, with:
- F = -C(s) zeta(2s-1)/zeta(2s);
- C = 2^{2s-1} sqrt(pi) Gamma(s-1/2)/Gamma(s).

Put x = 2s - 1, which lies in (0, 1).

**The functional equation.** DLMF 25.4.3-25.4.4 (CITED-READ, dlmf.nist.gov/25.4): xi(u) = (1/2) u(u-1) Gamma(u/2) pi^{-u/2} zeta(u)
satisfies xi(u) = xi(1-u). Since u(u-1) is symmetric too, pi^{-u/2} Gamma(u/2) zeta(u) is symmetric under u <-> 1-u. At u = 1 + x
this gives Gamma((1+x)/2) zeta(1+x) = pi^{x+1/2} Gamma(-x/2) zeta(-x).

**Simplifying.** Gamma(z+1) = z Gamma(z) gives Gamma(x/2)/Gamma(-x/2) = -Gamma(1+x/2)/Gamma(1-x/2). Hence

  F = (2/pi)^x · Gamma(1 + x/2)/Gamma(1 - x/2) · zeta(x)/zeta(-x),

  log d_M(1/2 + x/2) = 2 log(2/pi) + 2 Phi(x)/x,

  Phi(x) = lgamma(1 + x/2) - lgamma(1 - x/2) + log(-zeta(x)) - log(-zeta(-x)),

where Phi is ODD. On (0, 1) both zeta(x) and zeta(-x) are negative.

**Splitting off the pole.** Write zeta(y) = 1/(y-1) + Zd(y), where Zd is Arb's deflated zeta, which is entire. Then

  Phi(x) = 2 artanh(x) + Psi(x),

  Psi(x) = lgamma(1+x/2) - lgamma(1-x/2) + log f1(x) - log f2(x),

with f1(z) = (1-z)(-zeta(z)) and f2(z) = (1+z)(-zeta(-z)). Both are ENTIRE, so Psi is analytic near [0, 1], and the pole at
s = 1 is carried by the explicit artanh.

**Check against the pinned code.** COMPUTED: the reformulation agrees with the pinned dM at 10 points in (1/2, 1), with
|ratio - 1| <= 1.0e-53.

### 1.2 Sufficient condition (PROVED)

Suppose Phi'' > 0 on (0, 1), and let g = x Phi' - Phi. Then g(0) = 0 and g' = x Phi'' > 0, so g > 0 on (0, 1). Hence
(Phi/x)' = g/x^2 > 0, and log d_M is strictly increasing.

### 1.3 Certificate (COMPUTED: g4_dM_monotone.py 30c1cd43, output 3856ad2e; then PROVED by 1.2)

The interval [0, 1] is split into two regions.

**Region A, x in [0, 1/32].**
- Phi''' = A''' + Psi''', with A = 2 artanh and A''' = 4(1+3x^2)/(1-x^2)^3 >= 4.
- Certified enclosure: Phi''' in [4.00044, 4.00044] (± 5e-6).
- Since Phi''(0) = 0 (Phi is odd), Phi'' > 0 on (0, 1/32].

**Region B, 16 cells [c - 1/32, c + 1/32] with c = i/16.** The cells are contiguous and cover [1/32, 1].
- Phi'' >= A''(c - 1/32) + Psi'', since A'' = 4x/(1-x^2)^2 is increasing.
- The minimum certified lower bound is 0.12526, on the first cell. The last cell gives 1023.7.

**How Psi^(n) is bounded on a cell.**
- Arb Taylor coefficients at the EXACT centre are used up to order 23.
- The tail uses the Cauchy bound |a_j(c)| <= M_c/R^j on the circle |z - c| = R = 7/32. M_c ranges over 0.26-1.34.
- M_c is bounded by covering each circle with 8000 complex Arb boxes at 53 bits.
- On every box, Re f1 > 0 and Re f2 > 0 is CHECKED; the minimum is 0.1165. Since f1 and f2 are entire, the minimum principle for
  the harmonic function Re f gives Re f > 0 on the closed disc. So the principal logs are analytic there and agree with the real
  logs on the axis.
- Re(1 ± z/2) > 0 holds on each disc, so lgamma is analytic there too.

**Result:** VERDICT True.

**Degenerate-output check.** The zeta-zero part is tiny: Psi'' lies in [1.39e-5, 4.53e-4] on [1/32, 1]. So the monotonicity is
carried by the elementary term 2 artanh(x)/x. This was checked rather than assumed (§1.5). It is a property of the function, not
an artifact of the probe.

**Consequences (PROVED from 1.2-1.3).**
- d_M is strictly increasing on (1/2, 1) and tends to +infinity at 1-.
- inf over (1/2, 1) of d_M = lim_{1/2+} = (2/pi)^2 e^{2 c_1}, with c_1 = Phi'(0) = 2 log(2 pi) - gamma (Arb: the difference
  contains 0 at ± 9e-60).
- So inf d_M = 64 pi^2 e^{-2 gamma} = 199.120770037570384 (± 5e-16), and the infimum is NOT attained.
- The closed form here is EXPECTED by this proof, not a degenerate probe value.
- **rcs_grh H4 is CLOSED:** "sigma -> 1/2+ is optimal" is now proved, not sampled.

### 1.4 Expansion at 1/2 (COMPUTED, same script)

Phi = sum over odd n of c_n x^n, with Taylor coefficients certified at the exact point 0:

| Coefficient | Value |
|---|---|
| c_1 | 3.09853846791715811 |
| c_3 | 0.666740772154301404 |
| c_5 | 0.399999713962657695 |
| c_7 | 0.285714287021197471 |
| c_9 | 0.222222222215939029 |

All have radius below 5e-18.

Remainder: Phi(x)/x = c_1 + c_3 x^2 + theta(x) x^4, with:
- theta in [-2.9e-7, 0.401002] for x <= 1/20 (delta <= 1/40);
- theta in [-3.4e-4, 0.404374] for x <= 1/10 (delta <= 1/20).

Hence, for delta = s - 1/2:

  log d_M(1/2 + delta) = log(64 pi^2 e^{-2 gamma}) + 8 c_3 delta^2 + 32 theta delta^4.

The flatness coefficient d_M(1/2+) · 8 c_3 = 1062.095488. bb recalled about 1.07e3: CONFIRMED.

(These are the script's two remainder rows, "x in [0, 1/20]" and "x in [0, 1/10]", with delta = x/2. The lower ends are
slightly negative only because the Cauchy tail is carried as a symmetric ball.)

### 1.5 Structure (INFERRED and EXPLORATORY, not load-bearing)

**A closed-form envelope (PROVED from the certified bounds).** On [0, 1], 0 <= Psi'' <= 4.53e-4. This combines region B with
region A's Psi''' ≈ 4.4e-4 and Psi''(0) = 0. It follows that

  d_M(1/2 + x/2) = 64 pi^2 e^{-2 gamma} · exp(4 (artanh(x)/x - 1)) · (1 + eps), with 0 <= eps <= 4.6e-4.

Spot check: at s = 7/8 the closed form gives 653.97, against 653.9876.

**Hadamard read-out (EXPLORATORY).** c_n = (2/n)(1 - S_n), with S_n = sum over rho of rho^{-n}, the Keiper-Li type power sums
(the Hadamard product is FROM MEMORY). 1 - n c_n/2 gives:

| n | From c_n | From the first 500 zeros (2 Re sum rho^{-n}) |
|---|---|---|
| 3 | -1.11158231e-4 | -1.11156688e-4 |
| 5 | 7.1509336e-7 | 7.1509335e-7 |
| 7 | -4.5741911e-9 | -4.5741911e-9 |
| 9 | 2.827437e-11 | 2.827437e-11 |

**A second, analytic proof route (INFERRED, not used).** If |S_n| < 1 for all odd n >= 3, then every c_n with n >= 3 is positive,
and that alone gives monotonicity on the whole of (0, 1). The bound would come from |rho| > 14. Recorded for bb; the Arb
certificate above does not depend on it.

## 2. Item (2): certified sigma*(q) for the 137 fundamental q in [200, 652]

### 2.1 Method (PROVED given item (1); COMPUTED: g4_sigma_curve.py 64e68a91, output 0c4b1f75)

**Definitions.** I_q = {s in (1/2, 1): M(s, q) - B(s, q) > 0} and sigma*(q) = sup I_q, using the pinned M and B at 300 bits.

**Bisection.** Exact-rational bisection with certified comparisons gives two points:
- hi, with d_M(hi) > q;
- lo, with d_M(lo) < q(1 - 1e-12). The back-off keeps L = log(q/d_M(lo)) certifiably positive, because the pinned dM carries ball
  radii up to about 1e-13.

**(U) The upper end.** For s >= hi, d_M(s) > q by item (1). Then M = zeta(2s)[1 - (d_M/q)^{s-1/2}] < 0, so M - B < 0, because
B > 0. Hence sigma*(q) <= hi.
- The identity for M is exact algebra; bb checked it to 12 digits.

**(L) The lower end.** For s in (1/2, lo], put delta = s - 1/2.
- M >= zeta(1 + 2 delta)(1 - e^{-delta L}) >= 1 - e^{-L/2}. This uses:
  - zeta(u) > 1/(u - 1) for u > 1 (integral comparison: PROVED);
  - (1 - e^{-t})/t is decreasing (PROVED);
  - delta < 1/2.
- B(s, q) <= Bmax(q), the maximum of the Arb enclosures of B over 16 cells covering [1/2, 1].
- The script certifies 1 - e^{-L/2} > Bmax(q), so (1/2, lo] ⊆ I_q. It also checks M - B > 0 at lo directly.

**Degenerate-bracket flag.** The flag fires if either end never moved off its start value. It is False for all q.

### 2.2 Result

There are 137 fundamental q (-q a fundamental discriminant), matching bb's count. **All are certified.** The maximum width
hi - lo is 1.54e-12, at q = 203. Selected rows from g4_sigma_fund.out, rounded OUTWARD:

| q | lo (certified interior) | hi | c_req = (1 - sigma*) log q in |
|---|---|---|---|
| 203 | 0.559884279501226 | 0.559884279502765 | [2.3384254776, 2.3384254777] |
| 211 | 0.602890356609285 | 0.602890356610151 | [2.1252744748, 2.1252744749] |
| 235 | 0.669934476695 | 0.669934476696 | (see .out) |
| 299 | 0.753171010318 | 0.753171010319 | (see .out) |
| 403 | 0.814600471309 | 0.814600471310 | (see .out) |
| 571 | 0.861198653912 | 0.861198653913 | (see .out) |
| 647 | 0.873975700047217 | 0.873975700047314 | [0.8156729108, 0.8156729109] |
| 651 | 0.874564741215979 | 0.874564741216075 | [0.8126335335, 0.8126335336] |

**What a zero-free input must deliver (PROVED, conditional only on the inputs named).** Suppose that for an odd primitive real
chi_{-q} with q in this list, every real zero beta satisfies beta <= lo(q). Then h(-q) != 1 by the CS route.
- Under h = 1, L(s, chi_{-q}) < 0 on (1/2, lo] ⊆ I_q, while L > 0 on (lo, 1].
- Under U3, such a statement counts only if it comes from a UNIFORM argument (G_VARIATIONS V2). The table is the yardstick for
  that argument, not a finite check.

### 2.3 The Epstein ladder sits on the window edge (COMPUTED plus INFERRED: g4_ladder_compare cefbead5, output 0e274db3)

sigma*(q) at bb's ladder conductors (the ladder is CITED from G_PROGRAMME §4, bb_epstein_ladder.py 3df1abdb):

| q | h | sigma*(q) | Ladder zero |
|---|---|---|---|
| 203 | 4 | 0.5598843 | 0.5599 |
| 211 | 3 | 0.6028904 | 0.6029 |
| 235 | 2 | 0.6699345 | 0.6699 |
| 251 | 7 | 0.6980946 | 0.6981 |
| 299 | 8 | 0.7531710 | 0.7532 |
| 403 | 2 | 0.8146005 | 0.8146 |
| 571 | 5 | 0.8611987 | 0.8612 |
| 1003 | 4 | 0.9083411 | 0.9083 |

All 8 agree to the 4 printed digits.

**Reading (INFERRED).** The principal form's Z_Q equals 2(M + E), with |E| <= B, which is about e^{-pi sqrt q}. So its real zero
is sigma_M(q) up to roughly e^{-pi sqrt q}/|dM/ds|.

**Consequence for G3 (bb to judge).** Each Gate-2 ladder control is a real zero of Z_Q sitting essentially AT the closed-window
endpoint sigma*(q). So a candidate claiming any sigma0 must "break" on Z_Q exactly where the CS requirement sits. That is
consistent with KT-G0 (3), and it makes the ladder the natural calibration for the V2 windows.

## 3. Item (3): the c_req curve to 1e8 (COMPUTED: g4_sigma_curve.py 64e68a91, outputs e38ed6ec and csv 57c9b7c9)

**Grid.** 6564 grid points: every integer in [200, 1000], then steps of ratio at most 1.002, plus 1e8. Every point is certified
by the §2.1 method, with no degenerate bracket.

**Between grid points (PROVED).**
- At fixed s, M increases in q and B decreases in q (rcs_edge (3)), so I_q grows with q and sigma*(q) is non-decreasing.
- So on [q_i, q_{i+1}]:

  (1 - hi(q_{i+1})) log q_i <= c_req(q) <= (1 - lo(q_i)) log q_{i+1}.

- For conductors in [200, 1000], every integer is itself a grid point.
- For q >= 1000 the envelope's relative slack is at most 2.43e-3, worst on [1032, 1035].
- The real-q slack on [200, 201] is 3.0e-2, because sigma* rises steeply where d_M is flat. That is irrelevant for integers.

**Selected values (outward-rounded, from g4_curve.out):**

| q | sigma*(q) | w = 1 - sigma* | c_req | kappa_req = w sqrt q |
|---|---|---|---|---|
| 200 | 0.52871182257 | 0.4712881774 | 2.4970343351 | 6.66502132 |
| 260 | 0.71106194496 | 0.2889380550 | 1.6066925351 | 4.65898614 |
| 300 | 0.75403736302 | 0.2459626369 | 1.4029173782 | 4.26019784 |
| 400 | 0.81336783679 | 0.1866321632 | 1.1181999892 | 3.73264326 |
| 500 | 0.84562501085 | 0.1543749891 | 0.9593800577 | 3.45192969 |
| 652 | 0.87471087189 | 0.1252891281 | 0.8118791332 | 3.19916901 |
| 1000 | 0.90814958762 | 0.0918504123 | 0.6344801710 | 2.90456507 |
| 1e4 | 0.97772626549 | 0.0222737345 | 0.2051486761 | 2.22737345 |
| 1e5 | 0.99359317838 | 0.0064068216 | 0.0737612598 | 2.02601488 |
| 1e6 | 0.99804667661 | 0.0019533233 | 0.0269861598 | 1.95332338 |
| 1e7 | 0.99939094317 | 0.0006090568 | 0.0098168361 | 1.92600679 |
| 6.5e7 | 0.99976222539 | 0.0002377746 | 0.0042775409 | 1.91700017 |
| 1e8 | 0.99980842312 | 0.0001915768 | 0.0035289765 | 1.91576878 |

Each row's bracket is at most 1e-10 wide in the last shown digit. The full enclosures are in the .out and .csv files.

**Scoring rule (PROVED).** Take an explicit bound (1 - beta) log q >= c(q) on the real zeros of every odd primitive real chi of
conductor q. At each q where c(q) >= (1 - lo(q)) log q, it excludes h(-q) = 1. Non-strict inequality suffices, because lo is an
interior point. Where c(q) <= (1 - hi(q)) log q, it does not exclude h(-q) = 1 by this route. Hence D0 = min{D: c(q) >= c_req(q)
for all q >= D}, read off the upper envelope.

**Rows checked against the curve:**
- **7/8 (OAI QRH, an open half-plane):** lo(q) >= 7/8 is certified for q = 654 and 655, and hi(q) <= 7/8 for q = 652 and 653.
  d_M(7/8) = 653.987634770106. This REPRODUCES CN-1's crossing: 7/8 covers q >= 654, so d <= 653. Since -653 is not fundamental,
  that means d <= 652.
- **Kimura:** c_req(6.5e7) = 0.0042775409. That fits the survey's crossing near 6.5e7 for Kimura's chain constant, about 0.0043
  (that constant is CITED-SECOND via G_VARIATIONS, not re-derived here).

**Asymptotics.** kappa_req decreases toward 6/pi = 1.9098593 (INFERRED from the s -> 1 expansion). At q = 1e8 it is 1.91577.

**Reproduction.** Every value printed in G_VARIATIONS V2 (c6eab0f8) and in bb_window_check.out (8ee0310f) lies in these
enclosures at the printed precision. Examples: sigma*(200) = 0.528712, sigma*(652) = 0.874711, c_req(1e8) = 0.00353. The pinned
rcs_curve's sigma_D for D in {200, 250, 300, 400, 500, 570, 600, 654, 1152} lies inside my brackets to 12 digits (rcs_curve.out
57c5a0f6).

**Milestones.** The G_PROGRAMME §0 scale is unchanged as a statement about strips: 0.8133678 -> 400, 0.7540374 -> 300, and
d_M(3/4) = 295.42. But its class-number readings above 331 (548, 400, 300) are SUPERSEDED as class-number bounds by Chung's
D <= 331. That is THEIR CLAIM: bb REVIEW_331 21771d7c, margins not reproduced. The sigma*(q) values keep their meaning as the
Branch Z strip yardstick.

## 4. For bb's review

1. **§1.1 algebra and the branch argument in §1.3.** The minimum principle on Re f1 and Re f2 justifies the principal logs. The
   Cauchy tail is |a_j| <= M_c R^{-j}, summed with the ratio bound (N+1)/(N+1-n) · r/R. That is assert-checked < 1 and equals
   about 0.15.
2. **§2.1 (L) chain.** In particular: M >= 1 - e^{-L/2} on (1/2, lo], and Bmax from 16 B-cells. The pinned B on the single ball
   [1/2, 1] returns nan, which is why v1 is superseded.
3. **Trust in Arb's deflated zeta series** (arb_series.zeta(..., deflate=1)) at exact points, and in acb zeta on small complex
   boxes. These are library calls, not re-derived.
4. **§2.3, ladder = window edge.** Does this change how G3's Gate 2 should be read?
5. **Minor:** the pinned dM loses about 220 of its 300 bits near 1/2 (radius about 3.5e-13 at x = 0.001). It is harmless here
   (the back-off absorbs it), but worth a line in rcs_grh's notes.

Nothing here needs the user's decision. Budget used: about 0.3 agent-day of the 0.5.
