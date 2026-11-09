# Cross-check: the DH census at Zenodo 21910255 against our certified DH data

2026-10-15. WALL-6 side task, lead: session e4. All AI work, one agent, one session; nothing here has been audited.
**conjecture1_proved = False. This is not progress on RH.** It is a data cross-check between two independent
enumerations of the zeros of one fixed function.

Labels: **ARB** = certified here with python-flint interval arithmetic through `telperion.arb_fakes` at
origin/main `36f821b5` (clean `git archive` extract, not the worktree, which carries an unmerged 6-line patch to
`arb_fakes.py`); Arb is not a kernel check. **COMPUTED** = double-precision float comparison, script named.
**CITED-READ** = read in the package's text. **THEIRS** = a number the package (Zenodo 21910255) states that I did not reproduce.

External data: `DH_review_package.zip` (970,049 bytes) from `https://zenodo.org/api/records/21910255`, extracted
in this directory. Record: Zenodo 21910255, 2026-08-12/13, CC-BY-4.0, "with AI assistance
(Anthropic Claude)". Our data: `dh_zeros.json` on Arda origin/main (PR #740 re-issue, T <= 300, 5 off-line, ARB),
`wall2/H/out/DH_zeros_{on,near}.npy` plus wall1/C's sigma > 0.55 list (float, to T = 9992), and
WALL-6 Q4's certificates (84/84 off-line pairs to 2000, ARB).

## 0. Verdict in five lines

1. **Same function.** Their D(s) is our DH, coefficient for coefficient, same kappa, same character mod 5 (section 1).
2. **Exact agreement where we overlap.** 5/5 to 300, 28/28 to 1000, 84/84 to 2000, max coordinate difference
   5.1e-9 (their 8-decimal rounding); on-line count to 1000 is 848 on both sides (sections 2-3).
3. **Their "certified" is a heuristic winding, ours is an interval one.** Their winding samples the contour at nodes
   and unwraps (mpmath dps 15 or float64 Euler-Maclaurin); it is exactly the node-sampling method that
   `arb_fakes` refuses to call rigorous. Every row we touched was nevertheless right (section 4).
4. **ARB spot-check: 10/10 of their zeros above 2000 certified**, plus the full catalogue run in section 4.3.
   Also ARB: **five zeros that our wall1/C scan has and their census lacks** (2000 < t < 9992, sigma > 0.55), and
   the memo's near-line specimen at 0.50456 + 14453.648i, which is **absent from their CSV**.
5. **Usable as a 10x extension of our off-line list, as a certified SUBSET of DH's off-line zeros to T = 20000,
   not a census** (>= 1,237 known pairs), with three caveats: it is incomplete (they say ~4.9%; we found 5 misses in
   the slice we can check independently, so no hole statistic to 20000 may assume completeness), it carries no
   on-line zeros above 1000 (so Q3/Q4's hole analysis needs our own on-line sequence and our own rigorous N(T) to
   20000), and its own certificates are COMPUTED (sampled winding); the ARB layer comes from our run in `certs/`,
   cited per row as "ARB (bb-reviewed arb_fakes, origin/main 36f821b5); package coordinates as seed only" (section 7).

## 1. Normalisation: the same D(s)

**Theirs (CITED-READ, `dh_defs.py`, `linearization_section.tex` eq. DHdef, kappa).** chi the odd character mod 5
with chi(1..5) = (1, i, -i, -1, 0);

    L(s,chi) = 5^{-s} [zeta(s,1/5) + i zeta(s,2/5) - i zeta(s,3/5) - zeta(s,4/5)]
    D(s) = (1 - i kappa)/2 L(s,chi) + (1 + i kappa)/2 L(s,chibar)
    kappa = (sqrt(10 - 2 sqrt5) - 2)/(sqrt5 - 1) = 0.28407904384...
    xi_D(s) = (pi/5)^{-s/2} Gamma((1+s)/2) D(s)

**Ours (`telperion/src/telperion/arb_fakes.py` origin/main, `fake_series`; wall2/H `harness.py` DH class).**

    D(s) = 5^{-s} [zeta(s,1/5) - zeta(s,4/5) + kappa (zeta(s,2/5) - zeta(s,3/5))]
    kappa = ((10 - 2 sqrt5)^{1/2} - 2)/(sqrt5 - 1)          (arb_fakes._kappa, identical expression)
    xi(s) = (pi/5)^{-(1+s)/2} Gamma((1+s)/2) D(s)            (arb_fakes docstring, Q4 lam_line)

Expanding theirs: the zeta(s,2/5) coefficient is i(1 - i kappa)/2 - i(1 + i kappa)/2 = kappa, and the zeta(s,3/5)
coefficient is -kappa; zeta(s,1/5) and zeta(s,4/5) carry +1 and -1. So their D(s) **is** ours, as a function, not
only up to a constant. The periodic coefficient sequence is (1, kappa, -kappa, -1, 0) mod 5 on both sides. The two
completed functions differ by the constant factor (pi/5)^{-1/2}, which moves no zero and flips no sign.

Their `linearization_section.tex` warns that a brace-placement corruption of kappa (sqrt(10 - 2 sqrt5 - 2)) circulates
in machine-extracted texts and gives a non-self-dual combination; `dh_defs.py` even carries the corrupted form in its
comment while the code is right. Our kappa was fixed to the correct value independently (harness validation reproduces
the Spira zero 0.808517182457 + 85.699348485378i to 5e-12, and the Arb functional-equation self-check passes).

**Numerical confirmation of the line function (COMPUTED, `scratch compare of Zline.csv vs harness.hardy`).** Their
`Zline.csv` column `ZD_re` (their Hardy-type Z for D, defined in `fast_em.py` as Re of e^{i phi_D} D(1/2+it) with
phi_D = Im log Gamma((1+s)/2) + (t/2) log(5/pi)) equals our `harness.get("DH").hardy(t)` to all six printed digits at
t = 0.05, 10, 100, 500, 999.95 (ratio 1.000000). Same sign convention, same normalisation, so sign-change counts are
directly comparable.

**Direct evaluation at the certified zero (bb's check 1; COMPUTED for theirs, ARB for ours; `scripts/eval_at_zero.py`).**
rho = 0.808517182457 + 85.699348485378i, the Spira zero, certified on our side in `dh_zeros.json` (box
[0.77, 0.85] x [85.659, 85.739], ARB). Their `dh_defs.DH` at mpmath dps 30 and our `arb_fakes.fake_eval` at prec 128:

| point | theirs (mpmath) | ours (Arb, ball midpoint) |
|---|---|---|
| rho | 5.4536079e-13 + 4.149796e-13 i, \|D\| = 6.85e-13 | 5.454e-13 + 4.150e-13 i |
| 1 - conj(rho) | 1.067216e-12 - 2.2842958e-12 i, \|D\| = 2.52e-12 | 1.067e-12 - 2.284e-12 i |
| control 0.8 + 85 i | 0.28853674 - 1.1883105 i | 0.2885 - 1.188 i |

Both vanish at rho and at its partner to the floor set by the 12-digit input (|D'(rho)| ~ 1, so a 1e-12 coordinate
error gives |D| ~ 1e-12), and they agree with each other digit for digit, including at the control point where D is
O(1). At 20 random points with -1 < Re s < 2 and 0 < Im s < 3000 the relative difference between the two
definitions is 0.00e+00 in double precision. Their kappa prints as 0.284079043840412296..., ours as
[0.28407904384041 +/- 3e-15]. So the 5^{-s} factor and the kappa variant are both the same on the two sides; there
is no normalisation gap to adjust for before comparing lists.

**What they count as a "pair".** One CSV row per off-line zero with sigma > 1/2 and t > 0; the functional-equation
partner 1 - conj(rho) is implied, not listed. So "1,233 pairs" means 1,233 rows; the Zenodo abstract's "56 off-line"
below 1000 is 2 x 28 rows, both members of each pair counted. Our `off_line_count` and Q3/Q4's "84 off-line pairs"
use the same one-row-per-pair convention.

## 2. Off-line zeros where we overlap (COMPUTED, `scratch directory/compare.py`, tolerance 1e-3, greedy nearest match)

Their CSV `dh_zeros_master_v4.csv`: 1,235 rows, columns n, sigma, t, d (= sigma - 1/2), resid, wind, gain, src.
Three rows are **exact duplicates** (n = 476/477 at t = 10700.01932, 489/490 at 10963.54118, 516/517 at
11461.96020), leaving **1,232 distinct zeros**, not the 1,233 the abstract and memo state. t runs from 85.699 to
19982.673; sigma from 0.50615 to 0.89775; every row has wind = 1.0.

| range | ours | theirs (distinct) | matched | unmatched ours | unmatched theirs | max \|dz\| |
|---|---|---|---|---|---|---|
| t <= 300 | 5 (ARB, dh_zeros.json) | 5 | 5 | 0 | 0 | 4.6e-9 |
| t <= 1000 | 28 (float; 28 of Q4's 84 ARB holes) | 28 | 28 | 0 | 0 | 5.1e-9 |
| t <= 2000 | 84 (float; Q4 ARB 84/84) | 84 | 84 | 0 | 0 | 5.1e-9 |

Max |d sigma| = 3.6e-9 and max |d t| = 5.1e-9 over the 84 pairs. Their t is printed to 8 decimals for the
literature-seeded rows, so 5e-9 is their rounding, not a disagreement. Our four near-line zeros with
0.5 < sigma <= 0.55 below 2000 (t = 520.94, 1590.25, 1817.74, 1909.63) are all in their list, to 5e-9, 4e-12,
2e-12, 4e-12. Their count of sigma <= 0.55 rows below 2000 is 4, ours is 4.

Our five certified boxes in `dh_zeros.json` (ARB, T <= 300) each contain exactly one of their first five rows:
85.699 in [0.77, 0.85] x [85.659, 85.739]; 114.163 in [0.61, 0.69] x [114.123, 114.203]; 166.479 in
[0.56, 0.64] x [166.46, 166.54]; 176.702 in [0.70, 0.78] x [176.662, 176.742]; 240.405 in [0.83, 0.91] x
[240.365, 240.445]. (The json's `beta_approx` 0.74 for the fourth is a literature seed label; the certified box is
what counts, and their sigma 0.7242577 lies in it.)

**Extension beyond 2000 (COMPUTED, same script).** wall1/C's DH off-line scan lists 451 zeros with sigma > 0.55 and
2000 < t <= 9992 (float, their completeness never certified). Their census has 445 rows in that range with
sigma > 0.55, and **all 445 match ours** (max |dz| 5.0e-9). The **six** of ours without a partner are:

    0.695139506 + 3711.588013i
    0.714877078 + 6097.204217i
    0.635552615 + 8436.041179i
    0.572406183 + 9133.167224i
    0.787504300 + 9568.339809i
    0.569299234 + 9991.978210i   <- false alarm: their row 9991.97821... rounds just above our list's last t; it matches to 1e-9

So **five zeros of ours are missing from their census** in (2000, 9992]. All five are ARB-certified below
(section 4.2). None of the five lies inside any window of `hole_windows_20k.csv` (444 windows, unfolded gap
>= 2.50) or `hole_windows_c2.csv` (497 windows, gap in [1.90, 2.50)); their detector never flagged them. That is
consistent with the memo's own statement that ~63 pairs (4.9%) remain un-enumerated "in the sub-1.9 gap band".
Their census also has 32 rows with 0.5 < sigma <= 0.55 in (2000, 9992], which our wall1/C list excludes by
construction; one of them is ARB-certified below.

## 3. On-line count to 1000 (COMPUTED)

- Ours: `DH_zeros_on.npy` has **848** zeros with t <= 1000 (and 1861 to 2000, 204 to 300; our ARB `dh_zeros.json`
  says 204 on-line to 300, with 214 = 204 + 2 x 5 as the total winding).
- Theirs: **848** (THEIRS, memo item 4). Reproduced from their own `Zline.csv` (20,000 samples, step 0.05, t <= 1000):
  848 sign changes of `ZD_re`. The same file gives **904** sign changes of `ZL_re`, the control L(s,chi): N(1000)
  = 903.9 by the conductor-5 Riemann-von Mangoldt main term, so every zero of the control to 1000 is on the line
  (consistent with GRH for L(s,chi)) while D has 848 + 2 x 28 = 904. Their closure equation is exactly Q4's deficit
  identity N = N_on + 2P, at T = 1000, by float sign counting.

## 4. Certification: what "certified" means on each side

### 4.1 Theirs (CITED-READ: `wind.py`, `adjudicate_20k.py`, `adjudicate_c2.py`, memo "Certification hierarchy")

- `wind.py`: argument principle on the rectangle [0.505, 0.95] x [lo, hi], **140 + 30 nodes per side, mpmath dps 15**,
  argument differences unwrapped into (-pi, pi]; returns the float total/2pi and min |D| over the nodes.
- Campaign scripts: same rectangle (campaign 2 moves the left edge to sigma = 0.5005), 200 + 40 nodes per side,
  **float64 vectorised Euler-Maclaurin** (`fast_em.py`-style, N = 4t/2pi + 60 terms, Bernoulli to B16), one midpoint
  refinement for any step with |d arg| > 2.6, verdict UNRELIABLE if |w - round(w)| > 0.15 or min |D| < 1e-4.
  winding 1: secant locate, accept |D| < 1e-8, check the FE partner. winding 2: bisect and locate twice.
- Per-row `resid`: the 555 "this work" rows carry mpmath residuals ~1e-23 to 1e-25 (dps >= 25 Newton);
  the 666 campaign rows carry float |D| ~1e-12 to 1e-13 and an FE-partner residual; 9 rows are "pre-certified"
  (Spira 1994, Balanzario-Sanchez-Ortiz 2007).

**Verbatim (bb's check 2).** `wind.py`, the docstring and the loop:

[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
    ...
    for p in pts:
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
        a = mp.arg(v)
        if prev is not None:
            d = a - prev
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
            tot += d
        prev = a
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]

`adjudicate_20k.py`, header and winding routine:

[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
    ...
    a = np.angle(v)
    d = np.diff(a)
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]
[Code or text from the berzai_dh repository (code MIT; data and memos CC-BY 4.0) (1 line), omitted from this copy]

`results_memo.md`, item 5: "Every certificate: integer winding (+1 or +2) on a contour with min |D| bounded below
(typically >= 10^-2), Newton/secant refinement to |D| <= 10^-11, and functional-equation partner verification."
README: "`wind.py` | argument-principle winding count of DH zeros in a rectangle -- the certification primitive
behind every 'certified' claim".

**Classification: node-SAMPLED winding, not segment enclosure.** The argument is evaluated at discrete nodes
(140 + 30 or 200 + 40 per side) and consecutive differences are wrapped into (-pi, pi]; no bound on |f'| along the
segment, no enclosure of f between nodes, no interval arithmetic anywhere (mpmath dps 15 in `wind.py`, float64 in
the campaigns). The "min |D| bounded below" is the minimum over the same nodes, not over the contour. This is the
construction our own `arb_dh.winding_number` used before PR #740 and that `arb_fakes.rigorous_winding` replaced.
**Label for every certificate in the package: COMPUTED (sampled winding).**

This is node sampling with the assumption that the argument moves by less than pi between nodes. Nothing enforces
it; `arb_fakes` says so in its own docstring about `arb_dh.winding_number` and replaces it with per-segment
enclosure. The guards (|D| floor, step > 2.6 refinement) make a wrong count unlikely in practice, and in every case
we tested the count was right, but by our labelling their certificates are **COMPUTED**, not ARB. NO_ZERO verdicts
only cover sigma > 0.50005 (their own caveat), and the on-line count is a float sign count on a 0.05 grid.

### 4.2 Our ARB spot-check (`scratch directory/arbcheck.py`, results in `certs/arb_spotcheck.json`)

Method: `arb_fakes.certify_zero_box("DH", re0, re1, im0, im1, expected=1, prec=96)`: segment-enclosure winding
(centred form |f - c| <= |c|/2 on every boundary segment, bisecting on failure), run twice (prec 96 with 8 initial
segments per side, prec 144 with 13), both windings must equal 1. DH is entire, `POLES["DH"] = ()`, so the pole
guard is trivially satisfied and winding = zero count. Boxes are rational: sigma +- 0.02, t +- 0.03 (the near-line
specimen: sigma +- 0.002). Every box lies strictly right of Re s = 1/2, so the FE partner is excluded by construction.

| what | sigma | t | box | result |
|---|---|---|---|---|
| theirs n=582 (~2500) | 0.543415258522 | 2471.22131418521 | [0.5234,0.5634]x[2471.191,2471.251] | ARB winding 1 |
| theirs (~4000) | 0.587562078696 | 4002.36126848610 | +-0.02 / +-0.03 | ARB winding 1 |
| theirs (~7000) | 0.866288324800 | 7011.51193395000 | same | ARB winding 1 |
| theirs (~12000) | 0.615716728900 | 12001.75719441000 | same | ARB winding 1 |
| theirs (~16000) | 0.731228427631 | 16003.48865139203 | same | ARB winding 1 |
| theirs (~19500) | 0.734004310027 | 19501.78038702451 | same | ARB winding 1 |
| theirs n=476=477 (duplicate rows) | 0.608610108100 | 10700.01932412000 | same | ARB winding 1 (one zero, so the duplicate is a bookkeeping error, not a double zero) |
| theirs, 0.5 < sigma <= 0.55 | 0.536836249000 | 12018.77233439000 | same | ARB winding 1 |
| theirs, last row n=1235 | 0.645498950627 | 19982.67331844955 | same | ARB winding 1 |
| **memo specimen, NOT in CSV** | 0.504562639459 | 14453.648 | [0.5026,0.5066]x[14453.618,14453.678] | **ARB winding 1** |
| **ours, missing from theirs** | 0.695139506 | 3711.588013 | +-0.02 / +-0.03 | **ARB winding 1** |
| ours, missing from theirs | 0.714877078 | 6097.204217 | same | ARB winding 1 |
| ours, missing from theirs | 0.635552615 | 8436.041179 | same | ARB winding 1 |
| ours, missing from theirs | 0.572406183 | 9133.167224 | same | ARB winding 1 |
| ours, missing from theirs | 0.787504300 | 9568.339809 | same | ARB winding 1 |

15/15 certified; 1 to 24 s each (the near-line specimen is the slow one: thin box, many bisections). So: ten of
The package's zeros above 2000 are real (nine CSV rows and the memo's record near-line pair), the near-line specimen
exists but **is not in the published catalogue** (the CSV's smallest sigma is 0.50615 at t = 5861.53; the memo's
3.5x record is 0.50456), and the five zeros from our wall1/C list that their census lacks are real too.

Provenance of every row in this table and in section 4.3: **ARB (bb-reviewed arb_fakes, origin/main 36f821b5);
package coordinates as seed only.** The specimen's memo-vs-CSV disagreement is a discrepancy between
The package's memo and its CSV (they evidently come from different runs); it does not touch our certificate.

### 4.3 Full-catalogue ARB run above 2000 (`scratch directory/arball.py` -> `certs/arb_all_above2000.jsonl`)

Same method, one box per distinct CSV row with t > 2000 (1,148 rows; the 84 rows to 2000 are already Q4-ARB).
Box: sigma +- 0.02 (or half the distance to 1/2 when sigma < 0.52), t +- 0.03; no two catalogue rows are closer
than 0.07 in t, so boxes are disjoint and each excludes its neighbours.

**Result (ARB; totals checked independently by bb and by this agent from the JSONL, agreeing on every number):**

- **1,148 rows, 1,148 CERTIFIED, 0 refused**, every winding 1 at prec 96 and again at prec 144 with a different
  initial subdivision; t from 2007.919 to **19982.673**; 3,326 s total, slowest box 16.8 s.
- **Every box has re0 > 1/2** (minimum re0 = 0.50005, for the row at sigma 0.50615): every certified zero is
  strictly OFF the line, and the FE partner is excluded by construction.
- **The t-intervals of the boxes are pairwise disjoint**, so the run certifies **1,148 DISTINCT zeros**, one per row.
- With Q4's 84 ARB pairs below 2000 and the 5 extras of section 4.2 that their CSV lacks: **>= 1,237 ARB-certified
  off-line zero pairs of DH to T = 20000**, each upper-half-plane zero counted once (1,238 with the memo specimen,
  which is also ARB in section 4.2 but absent from their CSV).

Caveats: (i) the certificates were made from a clean `git archive` of origin/main `36f821b5`, not from the
`[Arda checkout]` worktree, whose `arb_fakes.py` carries an unmerged 6-line `is_finite` patch; (ii) "**>= 1,237,
not a census**" stands: this is a certified subset, and completeness to 20000 needs our own rigorous N(T) by
segment winding per band plus an on-line sign count, as Q4 did to 2000.

## 5. Their linearization theorem and Q3's beta-blindness (CITED-READ `linearization_section.tex`; Q3 `moire.md` section 0)

The package's draft proves (k = 1, 2 unconditionally via Montgomery-Vaughan and Topacogullari's fourth moment; general k
only under CFKRS) that int |D(1/2+it)|^{2k} = 2 ((1+kappa^2)/4)^k C_{2k} T log^{k^2} T + lower order: the 2k-th
moment of a finite linear combination of L-functions linearises over the component moments, the off-line zeros
and the missing Euler product change only the constant (1+kappa^2)/2 at k = 1 and (1+kappa^2)^2/8 at k = 2), never
the exponent. WALL-6 Q3's statement is the zero-side twin of this. Q3 says height statistics (pair correlation,
spacings, form factor, number variance) are functions of the multiset of heights {gamma}, and an off-line pair
rho, 1 - conj(rho) contributes one height whatever its beta, so those statistics see the pair only as a coincidence
(spacing 0) or as a hole in the on-line sequence, and detecting either is local, i.e. Turing's method; averages need
about sqrt(N) defects to move. the package's theorem is the same blindness on the value side: an integer moment is an
average over t of a polynomial in D and conj(D), it expands into component moments, and the component L-functions
satisfy GRH as far as anyone can tell, so the violation can leave no trace at leading order. The two together say
that both standard global instruments, moments of values and correlations of heights, are structurally blind to a
density-zero set of off-line zeros, and that the only channel that sees them is the local counting deficit
(Q4's delta = N - S, which is the package's "gap/hole channel" and its closure 848 + 2 x 28 = 904). The package adds one
thing Q3 did not say: the blindness also fails to be an Euler-product fingerprint, since the exponent k^2 is shared
by D and its honest components; Q3 adds one thing the package does not say: hole SIZE is beta-blind too (Spearman -0.04),
so even the sighted channel counts departures without measuring them. Neither bears on RH: both are statements
about which instruments cannot detect a violation, not about whether zeta has one.

**Label: CONVERGENT EVIDENCE FROM AN INDEPENDENT SOURCE.** The package's draft (2026-08-12) predates WALL-6 Q3
(2026-10-15), is an independent package, and reaches the value-side half of
Q3's beta-blindness by a different route (moment linearisation rather than the height-multiset argument). It is
not a review of Q3 and Q3 is not a review of it; the agreement is two independent derivations of a compatible
conclusion, each unaudited.

## 6. Matched control and pre-registration (CITED-READ, `results_memo.md`, `paper_skeleton.md`)

- **Matched control.** They compare D(s) against its own component L(s,chi), chi mod 5: same conductor, same gamma
  factor, same Hurwitz-zeta pipeline (the four zeta(s,j/5) values are shared, so evaluator artefacts cancel in
  ratios), only the linear combination differs. Their headline use: the fourth-moment exponent read off a windowed
  fit over [1e3, 2e4] is 2.978 for the control against a proven asymptote of 4 (zeta reads 4.038, D reads 2.709),
  so ~90% of the D-vs-zeta exponent gap at reachable heights is a conductor/finite-height effect, and earlier
  "suppressed exponent fingerprints the missing Euler product" claims are confounded. For the gap detector, the
  control calibrates the false-alarm rate (predicted ~4 tail events at threshold 2.5, campaign found 5). This is
  the calibration philosophy Q4 arrived at independently with zeta as the control for DH's holes (zeta's largest
  natural hole, unfolded 2.202, exceeds DH's smallest defect hole, 2.059), except that the package's control is better
  matched: same conductor and same gamma factor remove the main-term mismatch that zeta-vs-DH carries. If Q3/Q4
  extend to 20000, L(s,chi) mod 5 is the right null, and `Zline.csv`/`critline_values.csv` give it to 1000 for free.
- **Pre-registration ledger.** Five predictions registered before the T = 20000 data existed; 2 passed (the
  fourth-moment constant, 0.1729 measured against 0.167 +- 0.008 predicted; the control-above-DH ordering), 3 failed
  (two convergence-rate bands, and a frozen detector threshold whose operating point proved height-dependent: the
  low-height spacing tail is more rigid than GUE and the separation valley narrows with T, so they present a ROC
  rather than one threshold). One in-session conjecture was formed and killed: misses are not sigma-selective
  (missed sigma-median 0.6608 vs catalogued 0.6635), they are t-coverage gaps. Two points bear on us: (i) the
  threshold failure is the same lesson as Q3's "size version fails asymptotically" (zeta's natural gaps >= 2.8
  reach GUE rate by n ~ 1e9) and Q4's false-positive floor, reached by a different route; (ii) their residual of
  ~63 pairs is declared in the package as un-enumerated, and our five ARB misses are exactly that population.
  **Label for (i): CONVERGENT EVIDENCE FROM AN INDEPENDENT SOURCE** (same sense as in section 5): their P5 failure
  was registered and scored before Q3 existed, on their own data to 20000, with their own control; it is an
  independent observation that a frozen gap-size threshold does not survive increasing height, which is Q3's
  "size version fails asymptotically" in empirical form.
- **Package gaps.** The memo lists `suite_20k.csv` (380k-row critical-line grid), the adjudication verdict ledgers
  (`adjudication_20k_results.csv`, `new_zeros_20k.csv`, campaign-2 equivalents) and `dh_clean.jsonl` among the
  package contents; none is in the zip. So the on-line zeros above 1000, the per-window verdicts, and the
  "5 false alarms" are THEIRS only. The memo's "extreme close on-line pair at t = 1400.532849 / 1400.543330" is
  also not reproducible from the package (Zline stops at 1000). A random mpmath re-certification of campaign zeros
  is listed as "planned before submission".

## 7. Is the census usable as a 10x extension of our DH data for Q3/Q4?

**Yes for the off-line list, with the ARB layer supplied by us; no as a complete hole census; and it does not supply
on-line zeros.**

**Labelling rules (bb, via the lead, 2026-10-15), applied throughout this file and to any downstream use:**

1. **Not a census.** The extended list is **a certified SUBSET of DH's off-line zeros to T = 20000, not a census**:
   >= 1,237 known pairs (their 1,232 distinct rows + our 5 missing ones; 1,238 with the memo specimen). Any hole
   statistic to 20000 must not assume completeness. Completeness needs our own rigorous N(T) by segment winding
   per band plus an on-line sign count, as Q4 did to 2000 (`arb_fakes.rigorous_winding` on [-1, 2] x band and
   `q4lib.sign_changes`); that is hours of work and the only route to "complete".
2. **Provenance per row.** Cite rows as **"ARB (bb-reviewed arb_fakes, origin/main 36f821b5); package coordinates as
   seed only"**. The rows' own `wind`/`resid` columns are COMPUTED (sampled winding) and are not the certificate.
   The specimen 0.5045626 + 14453.648i is in the package's memo and absent from its CSV (CSV min sigma 0.50615): a
   discrepancy between the package's memo and CSV (evidently from different runs), not ours; our ARB box
   for it stands on its own.
3. **Convergent evidence.** The two independent agreements with Q3 (value-side beta-blindness, section 5; "size
   fails asymptotically" from their failed pre-registered threshold P5, section 6) are recorded as **convergent
   evidence from an independent source**, labelled as such, not as confirmation of Q3 by Q3's own author.

- Off-line zeros: 1,232 distinct rows, 100% agreement with ours wherever we can check (84/84 to 2000, 445/445 of
  the sigma > 0.55 rows to 9992), and 10 of 10 spot checks plus the full run in section 4.3 are ARB winding 1. For
  Q3-style "where do the off-line zeros sit relative to on-line gaps" or Q4-style "certify each pair as a hole",
  take their (sigma, t) as seeds and use `certs/arb_all_above2000.jsonl` as the certificate; do not cite their
  `wind`/`resid` columns as certification.
- Completeness: their census is **not** complete and says so (~95.1%). In the only slice we can test independently
  (sigma > 0.55, 2000 < t < 9992, 451 zeros of ours), it misses 5, i.e. 1.1% there, below their 4.9% overall
  estimate, which is plausible since misses concentrate at small unfolded gap. Any statement of the form "every
  off-line pair sits in a top-k gap" at T = 20000 would need our own completeness certificate (Q4's band-deficit
  machinery, N = N_on + 2P per band, which costs an on-line sign count to 20000).
- On-line zeros: not in the package above 1000. Q3/Q4's hole statistics need the on-line sequence; `harness.hardy`
  sign changes to 20000 are a few hours of float work (the 2000 run took minutes), and the control L(s,chi) can be
  obtained from the same Hurwitz values at no extra cost, as the package does.
- Bookkeeping to fix before use: drop the three duplicate rows (n = 477, 490, 517); add the near-line specimen
  0.504562639459 + 14453.648i (ARB here, box in section 4.2) and our five misses (ARB here); treat "1,233" as 1,232
  + 1 specimen + 5 = 1,238 known pairs to 20000, still ~58 short of their deficit-predicted ~1,296.

## Files

- `record.json`: Zenodo API record. `DH_review_package.zip` and its extraction: the package's files, unmodified.
- `certs/arb_spotcheck.json`: the 15 ARB boxes of section 4.2 (full `certify_zero_box` sidecars).
- `certs/arb_all_above2000.jsonl`: the full-catalogue run of section 4.3.
- Scripts (session scratch directory, copied here for the record): `scripts/compare.py`, `scripts/arbcheck.py`,
  `scripts/arball.py`.
- Our inputs were read only: Arda origin/main `36f821b5` via `git archive`; `wall2/H/out/*.npy`;
  `wall6/Q4/certs/`. Nothing in Arda or in wall2/wall6 was modified.
