# The 199 programme (G1-G4): closing record (lead, 2026-10-28)

**Status: CLOSED as a written negative, under stop rule SG1.** G1 found the k = 2 continuation DEGENERATE, and G3 NAMES NO INPUT.
- Every verdict below has passed bb's review. These are AI reviews, NOT operator read-backs, and there is no human check.
- This is not RH or GRH work. Nothing is public.
- Plan of record: G_PROGRAMME.md v1.7 (fbb06402). KT-G0 v1.4 was approved by the user on 2026-10-27, and the budget stop SG2 is
  3.5 agent-days.

## What was asked

Is there a route to (S): a uniform real-zero-free strip sigma in (sigma0, 1) for every odd primitive real character of
conductor at least D_min?
- Through the Chowla-Selberg edge reduction, (S) gives h = 1 => d < about 200.
- Any uniform strip below 0.8746 would be a new theorem in its own right.

**Scope ruling (lead, 2026-10-28; BRIEF_G124 2125a14d).** After Chung's D <= 331, all memos were scoped to Branch Z (zero-input
candidates).
- Chung's result is an h = 1 determinant argument: the same class as ours, with its six margins not independently reproduced.
  See chung331/REVIEW_331.md (21771d7c).
- Every class-number milestone above 331 (548, 400, 300) is therefore superseded AS A CLASS-NUMBER BOUND.

## Results

| Memo | Verdict | Final md5 | bb review |
|---|---|---|---|
| G1, the k = 2 memo | **DEGENERATE**, within the scope "OpenAI's architecture at k = 2". The continuation principle (paper.tex:400-432) states verbatim; the signal identity eq:signal (paper.tex:964-969) is the only entry point of mu, and at k = 2 its sole analogue is Gamma(c)^2 = chi_c(-1), a ray character with no mu (PROVED). Leaving mu out breaks the Euler contract for every eta (Prop 4 and 4', the latter INFERRED). Inserting mu by hand gives a fixed point. | 474e06b7 (v1.1) | REVIEW_G1 70254490, PASS; delta PASS |
| G2, the literature map at source | **No source gives (S) uniformly below 7/8** for odd conductors 200-652. Each result is per-conductor, a positive proportion only (ConSo chi_{-8d}, ODD; it was earlier misrecorded as even), Deuring-Heilbronn (silent here), or a strip shrinking like 1/log q. Low's criterion is our reduction run backwards. Goldfeld-Schinzel's route is circular (V4 CLOSED). | 955822d3 (v1.1) | REVIEW_G2 8b29aeb7, PASS |
| G4, the requirement curve | **CERTIFIED (Arb).** d_M is strictly increasing on (1/2, 1), with inf 64 pi^2 e^{-2 gamma} = 199.12077, not attained (rcs_grh H4 CLOSED). sigma*(q) is certified for all 137 fundamental q in [200, 652], each bracket at most 1.54e-12 wide. c_req is certified to 1e8, and the 7/8 crossing reproduces d <= 652. | 14ba0632 | REVIEW_G4 1c638fac, PASS |
| G3, the hybrid scoping memo | **NAMES NO INPUT (Branch Z).** Every h = 1-side input (R1, P*, R2, R3, T(R), Chung's split set, U_q) fails Gate 1 on all 8 ladder controls (COMPUTED). The only survivor, twinheterodox's inert-mass upper bound, reaches 1 - beta >= about 0.0165, 7.6-26x short of the windows, a structural shortfall (constants CITED-READ + PROVED). No other right-direction input reaches the windows. | 499c9409 (v1.0.2) | REVIEW_G3 e32485f9, PASS |

## Lasting outputs (reusable whatever happens next)

- **The certified yardstick (G4).** sigma*(q) and the c_req curve are the scale against which any future zero-input result is
  scored.
- **The Gate-2 ladder is structural** (REVIEW_G4). The principal-form Z_Q equals 2(M + E) with |E| <= e^{-pi sqrt q}. So its real
  zero is sigma*(q) + O(1e-12), and every useful claim sigma0 < sigma*(q) is falsified on Z_Q unless the argument uses L's Euler
  product. Gate 2 therefore has maximal power and needs no recalibration.
- **The named obstruction for OpenAI-type architectures at k = 2** is the missing mu in the quadratic signal identity (G1).
- **Corrections recorded:**
  - REVIEW_G_PROGRAMME Add.3 (f2ca79cc): the Conrey-Soundararajan family is ODD.
  - G_PROGRAMME v1.7 carries that correction.

## Budget

About 1.7 agent-days of the 3.5 (SG2): G1 about 0.4, G2 about 0.5, G4 about 0.3, G3 about 0.5 (agent-reported).

## What would reopen it

Any of these, each judged under KT-G0 with the gates and the ladder:
- a k = 2 signal design that escapes both of G1's horns, which bb knows of none (REVIEW_G1 (c));
- a right-direction input, i.e. an upper bound on inert mass or a lower bound on split mass, strong enough to reach c_req;
- a uniform sign result for L(sigma0, chi) that is not a corollary of a zero-free region (G2 V3: none found).

## Files

- `q78/G/memos/`: G1_K2.md, G2_LITMAP.md (with g2refs/), G3_HYBRID.md (with g3/), G4_CURVE.md (with g4/),
  REVIEW_G1-G4.md, BRIEF_G124.md. Every pre-edit copy is kept beside its file.
