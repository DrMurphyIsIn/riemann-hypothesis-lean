# WALL-6 Q4: Turing-certified moiré holes

Track Q4 of WALL-6 ("moiré meets Turing"), 2026-10-15. Lead: session e4. Auditor: bb, via the lead. All of
this is AI work, and none of it has been audited yet. **conjecture1_proved = False.** This is **not progress on RH.**
Turing's method certifies finite heights only, and section D says exactly why it cannot do more.

Labels used below:
- **ARB**: certified with python-flint interval arithmetic. The cert JSONs are in `certs/` and record the method
  and precision. Arb is not a kernel check.
- **COMPUTED**: double-precision floats.
- **PROVED**: an elementary argument, written out here.
- **FROM MEMORY**: a literature claim I did not re-read.

The Arda repo was used read-only: `telperion.arb_fakes`, `telperion.arb_edges`, and the `emit_turing_band` pinning
sum, from the worktree `[Arda checkout]`. That worktree's copies are identical to origin/main for every file
used. The repo was not modified. There was no Lean and no git.

## What Q4 is (framing)

- N − S is Turing's method (1953).
- With S = M and R = L exact, "deficit nonzero exactly in the off-line bands" is the identity deficit = 2R.
- The content of Q4 is a negative-control CALIBRATION of our Turing implementation and mesh, on fakes with known
  off-line zeros. Our mesh missed no on-line DH zero up to 2000.
- It is not a new detector; KT46 records this.

## The story in one paragraph

Q3 found a float statistic: in DH up to T = 2000, every one of the 84 off-line pairs sits in one of the 84 largest
unfolded on-line gaps. Q4 turns that into a certified statement, and it uses the Turing pipeline as the instrument.

For every band, we certify two numbers:
- the band count N, by an argument-principle winding (computed two independent ways for DH);
- the number S of sign changes of the real completed function on the critical line.

Their difference, the **deficit**, is a rigorous count of "missing on-line zeros". On DH it is nonzero in exactly
the bands that contain off-line zeros, and zero everywhere else. That holds for T ≤ 300 (5 defect bands) and for
T ≤ 2000 (80 defect bands carrying all 84 pairs, and 120 clean bands). We then certify each of the 84 off-line pairs as filling a specific **certified on-line hole**:
a height window holding exactly that pair and nothing else, with certified on-line zeros on both sides. Those 84
holes are exactly gap ranks 1 to 84 (COMPUTED ranks).

For ζ, the twelve largest unfolded gaps below 2000 are certified to have deficit 0 (ARB illustration). The real
certificate there is the smallest governed kernel node covering these heights: AND_ladder_h8000 (Arb4_Compose_h8000),
labelled KERNEL-SELF-ATTESTED.

The punchline is a false-positive floor, at the same height and in the same units. ζ's largest *natural* hole
(unfolded 2.202) is larger than DH's smallest *defect* hole (unfolded 2.059). Each is unfolded by its own object's
N(T); see the units note in §C.

So unfolded gap size does not separate a fake's defects from ζ's GUE fluctuations, even at T ≤ 2000. **A counting
certificate does separate them**: a certified S, with the mesh sufficient per KT45. The deficit separates only AFTER
the mesh is sufficient (see the Lehmer example), and that step is the RvM/Turing verification itself. No
finite procedure does it uniformly in height, because that would be RH.

---

## A. Turing's method as moiré-defect detection (exact statement)

### A.1 Setting

The hypotheses (H1)–(H3) hold for ζ, DH and EP5 with the data given below.

- **(H1)** f is meromorphic, with a completing factor γ(s) that has no zeros and no non-real poles.
  - Λ = γ f satisfies Λ(s) = Λ(1−s) and Λ(s̄) = conj Λ(s).
  - Hence Z(t) := Λ(1/2+it) is real for real t. Each Λ's only poles are real.
- **(H2)** f(s) ≠ 0 for Re s ≥ σ1, where σ1 > 1.
  - By (H1), every zero of f with Im s > 0 lies in the open strip 1−σ1 < Re s < σ1.
  - DH and EP5: σ1 = 2, certified by a dominant-term bound (ARB; `right_halfplane_nonvanishing`).
  - ζ: σ1 = 2 (classical).
- **(H3)** For a band B = [T0, T1] with 0 < T0 < T1, f has no zero on the boundary of the rectangle
  Q_B = [1−σ1, σ1] × [T0, T1].

Each object's completing factor:

| object | γ(s) | conductor |
|---|---|---|
| ζ | π^{−s/2} Γ(s/2) | 1 |
| DH | (π/5)^{−(1+s)/2} Γ((1+s)/2) = 5^{(1+s)/2} Γ_R(s+1) | 5 |
| EP5 | A^s Γ(s), with A = √20/(2π) | 20 |

**Definitions.**
- N(B) := (1/2π) Δ_{∂Q_B} arg f, which is the number of zeros in Q_B counted with multiplicity.
- Take a grid T0 = t_0 < t_1 < … < t_m = T1 with every Z(t_j) ≠ 0. Then S(B) := #{ j : sgn Z(t_j) ≠ sgn Z(t_{j+1}) }.
- **deficit δ(B) := N(B) − S(B).**

Split the zeros in Q_B into two kinds:
- the on-line zeros 1/2 + iγ_k, with multiplicities m_k; write N_on = Σ m_k;
- the zeros with Re > 1/2, P of them counted with multiplicity.

By (H1), ρ ↦ 1 − ρ̄ maps zeros to zeros and keeps the height. So the zeros with Re < 1/2 number exactly P too, and
N = N_on + 2P.

### A.2 Proposition A (PROVED, elementary)

1. **δ(B) = 2P + (N_on − S) ≥ 0, and δ(B) is even.**
   - By the IVT, each sign change between t_j and t_{j+1} needs a zero of Z of odd order in (t_j, t_{j+1}). So
     S ≤ #(odd-order zeros) ≤ N_on.
   - Parity: S ≡ [sgn Z(T0) ≠ sgn Z(T1)] ≡ Σ m_k ≡ N_on (mod 2).
2. **δ(B) = 0 ⇔ P = 0, every on-line zero in B is simple, and no grid cell holds more than one zero.**
   - In particular, δ(B) = 0 certifies RH in the band. This is Turing's conclusion, here with N from the argument
     principle rather than from an S(T) bound.
3. **δ(B) > 0 ⇔ at least one of these holds:**
   - P > 0;
   - an on-line zero is multiple;
   - some grid cell is under-resolved, meaning it holds zeros of total order ≥ 2.
   - If every on-line zero is simple, then δ → 2P as the mesh goes to 0. So **the refined deficit is exactly twice
     the number of off-line pairs in the band.** It is the multiplicity-free count of missing on-line zeros.
4. **Separation (the form actually certified below).** Fix 0 < η < 1/2. Define:
   - R := #zeros in [1/2+η, σ1] × B;
   - L := #zeros in [1−σ1, 1/2−η] × B, so R = L by the symmetry;
   - M := N − R − L, the number of zeros with |Re − 1/2| < η.

   Then S ≤ N_on ≤ M. If S = M, every zero with |Re − 1/2| < η is a simple on-line zero, P = R, and **δ = 2R
   exactly.** All four quantities N, R, L, S are certifiable with Arb. We use η = 1/100.

### A.3 Relation to the moiré hole (PROVED identity, plus a COMPUTED heuristic)

Write the counting function as N(t) = N_sm(t) + 𝒮(t), where:
- N_sm is the smooth Riemann–von Mangoldt main term, (1/π) arg γ(1/2+it) + const;
- 𝒮 is the fluctuating "S(T)" term (calligraphic, so it is not confused with the sign-change count).

Unfold the on-line zeros with the full count, x_k = N_sm(γ_k), as Q3's V1 does. Then summing the unfolded gaps in
the band gives

  Σ_{band} (unfolded on-line gap) = N_sm(T1) − N_sm(T0) + O(1) = N(B) − Δ_B 𝒮 + O(1),

and the number of on-line gaps is N_on + O(1). So the **total excess unfolded length in the band equals
N(B) − N_on − Δ_B𝒮 + O(1) = 2P − Δ_B𝒮 + O(1).**

- An off-line pair removes two levels from the on-line sequence, which leaves a hole of excess about 2 (unfolded
  length about 3) near γ0.
- Q3's host medians are 2.8 (DH) and 2.8 (EP5). Some of the excess leaks into neighbouring gaps. Example: EP5's
  non-host gap at (94.18, 95.95), rank 12, sits right next to the host (95.95, 97.48) of 0.8503 + 96.107i; it is
  certified empty (`certs/nonhost_EP5_100.json`).
- **The deficit is the exact, boundary-corrected version of "integrated hole excess":**
  - the winding supplies the Δ𝒮 boundary term exactly;
  - the sign-change count replaces "on-line levels" by levels that are certified to exist.
- Turing's original method gets N(B) on the line alone, from θ(T) plus an a priori bound on ∫𝒮 (Turing / Lehman;
  FROM MEMORY). In that form the band count is a pinch, and an off-line pair shows up as a pinch that **fails to
  close by 2**. We did not implement the ∫𝒮 bound for DH. Whether Turing's Littlewood-lemma argument transfers with
  σ1 = 2 in place of σ1 > 1 is plausible but NOT CHECKED. The winding gives N(B) with no such bound.

---

## B. Negative control: the Turing pipeline on fakes (main deliverable)

### B.1 Method

Scripts: `q4lib.py`, `q4b_turing.py`, `q4d_dh_holes.py`, `q4e_nonhost_check.py`. Bands are 10 units wide; the first
band starts at 1/20. Each band cut is checked to be a zero-free horizontal edge, and is shifted by up to ±3/4 if not;
no shift was needed. All counts are ARB.

- **N**, direct method: `arb_fakes.rigorous_winding` of f around [−1, 2] × B. This is the segment-enclosure centred
  form: every boundary segment's image lies in the disc |w − c| ≤ |c|/2. It is computed twice: at precision 96 with
  8 initial pieces per side, and at precision 144 with 13. The two must agree.
- **N_rvm** (DH only): an **independent assembly of the same count**, by the RvM / functional-equation edge
  decomposition. This is the T5 Turing-band shape of `arb_edges`, adapted from ζ to DH outside the repo.
  - With G(s) = 5^{s/2} Γ_R(s+1) and D(−1+it) = G(2−it) D(2−it) / G(−1+it), the left vertical is replaced by the
    right one plus Γ terms:

      2π N = 2·AV(D, 2) + AV(Γ_R, 3) + AV(Γ_R, 0) + (T1−T0) log 5 + AH(D, T1: 2→−1) − AH(D, T0: 2→−1)

    (`q4lib.rvm_count_DH`).
  - The Γ_R verticals use `arb_edges._gammaR_vert_lgamma`. D's edges use the segment test.
  - **N_rvm = N in every DH band**: 30 of 30 to T = 300, and 200 of 200 to T = 2000. This independently checks the FE
    form of the T5 decomposition on an object with a different Γ-factor and conductor.
- **R and L**: windings of [51/100, 2] × B and [−1, 49/100] × B.
- **S**: certified signs of Λ(1/2+it) at the midpoints between consecutive float on-line zeros, plus the band ends.
  - Precision is 128 bits, escalating to 512.
  - Every evaluation also checks that the imaginary-part ball contains 0. This guards against a wrong completed
    function; it never fired.
  - If S < M, the grid is refined 8×. That was never needed.
- **Low box** [−101/100, 2] × [−1/20, 1/20]: winding 1 for DH (only the trivial zero −1). For EP5 the winding is 0,
  which is the trivial zero −1 minus the pole at 1. So there are no zeros with 0 < Im < 1/20.
- **EP5 needs a workaround.** flint's ζ series returns **nan** on wide balls with Re < 0, and also on some vertical
  balls at σ = 2. `arb_fakes._segment_arg_change` then **raises** (ValueError from `man_exp`) instead of bisecting.
  - So for EP5, Q4 winds the completed function Λ_EP5 instead. It is evaluated through Λ(s) = Λ(1−s) when
    Re(centre) < 1/2, and it has the same zeros at Im > 0 (`q4lib.lam_EP5`).
  - Q4 also uses a nan-tolerant edge sum, `q4lib.winding_edges`, with the same segment test, where a nan ball
    triggers a bisection.
  - See the "Bugs / hazards" section.

### B.2 Results

**DH, T ≤ 300** (`certs/turing_deficit_DH_300.json`, ARB):

| band | N (= N_rvm) | S | R = L | deficit | float off-line zero |
|---|---|---|---|---|---|
| [80, 90] | 7 | 5 | 1 | **2** | 0.8085 + 85.699i |
| [110, 120] | 7 | 5 | 1 | **2** | 0.6508 + 114.163i |
| [160, 170] | 8 | 6 | 1 | **2** | 0.5744 + 166.479i |
| [170, 180] | 8 | 6 | 1 | **2** | 0.7243 + 176.702i |
| [240, 250] | 9 | 7 | 1 | **2** | 0.8695 + 240.405i |
| the other 25 bands | – | S = N | 0 | **0** | none |

- Totals: N = 214, S = 204, R = L = 5, deficit 10 = 2 × 5.
- Exact accounting S = M holds in every band.
- **Independent agreement.** This reproduces main's #740 inventory, the completeness equation 214 = 204 + 2·5
  (dh_zeros.json, PR #740/#741 re-issue), by a different route. That route is band-local and Turing-shaped, and it uses midpoint grids instead of zero boxes.
- **Deficit ≠ 0 holds exactly in the 5 bands with off-line zeros. No DH defect is missed, and there are no spurious
  deficits.**
- History worth recording: main's earlier node-sampling issue (commit 5f7cf159c) had only 4 off-line zeros and
  missed 0.8695 + 240.405i. The deficit pipeline catches it with no seed list, because deficit = 2 in [240, 250].

**DH, T ≤ 2000** (`certs/turing_deficit_DH_2000.json`, ARB; 200 bands, 5073 s):
- Totals: N = 2029, S = 1861, R = L = 84, deficit 168 = 2 × 84.
- Every band passes all four checks: exact accounting S = M; N = N_rvm; R = L; and R equals the float off-line
  count (harness list). No grid refinement was needed anywhere.
- The deficit histogram is: 120 bands with 0, 76 bands with 2, and 4 bands with 4. The deficit-4 bands each hold two
  off-line pairs: [1010, 1020], [1210, 1220], [1600, 1610] and [1800, 1810]. That makes 76 + 2·4 = 84 pairs in
  80 defect bands.
- **The deficit is nonzero in exactly the 80 bands holding off-line zeros (including the four near-line ones,
  β − 1/2 = 0.016–0.045, which the deficit detects), and 0 in all 120 others.**

**EP5, T ≤ 100** (`certs/turing_deficit_EP5_100.json`, ARB):
- Totals: N = 105, S = 79, R = L = 13, deficit 26 = 2 × 13. Exact accounting holds in every band.
- **Independent agreement.** 26 = 2 × 13 matches the 13 certified off-line zeros of EP5 below 100 in the
  Báez-Duarte addendum.
- 9 of the 10 bands are defect bands: deficits 2, 2, 2, 4, 4, 4, 4, 2, 2; the band [0.05, 10] has deficit 0.
- At EP5's defect density, 10-unit bands are too coarse to localise anything. The hole certificates below are the
  informative object.

### B.3 Cross-tab with Q3: certified holes (`q4d_dh_holes.py`; ARB counts, COMPUTED ranks)

For each off-line zero ρ0, take the neighbouring on-line heights γ_i < γ0 < γ_{i+1} and d = (γ_{i+1} − γ_i)/20.
The certificate has four parts:
- the hole box [−1, 2] × [γ_i + d, γ_{i+1} − d] has N = 2;
- its right part has R = 1;
- it has no sign change, S = 0;
- each collar [γ_i ± d] and [γ_{i+1} ± d] has exactly one certified sign change.

Together these say the pair ρ0, 1 − ρ̄0 is the **only** zero content at those heights, with certified on-line zeros
on both sides. **The pair fills a certified on-line hole.**

| object | holes | all certified | host ranks | smallest host gap | largest non-host gap (certified empty) |
|---|---|---|---|---|---|
| DH, T ≤ 300 | 5 | yes | exactly 1–5 of 203 | 2.783 | 1.929 (rank 6), N_hole = 0 |
| DH, T ≤ 2000 | 84 | yes | **exactly 1–84 of 1860** | 2.059 | 2.023 (rank 85), N_hole = 0 |
| EP5, T ≤ 100 | 13 | yes | 1–11, 13, 14 of 78 | 1.950 | 2.382 (rank 12), N_hole = 0 |

The ranks of the five largest-but-empty DH gaps below 2000 (85–89) are certified empty too
(`certs/nonhost_DH_2000.json`).

The near-line DH zeros are all certified hosts:

| zero | β − 1/2 | host gap | rank |
|---|---|---|---|
| 0.5159 + 520.944i | 0.016 | 2.495 | 67 |
| 0.5428 + 1590.254i | 0.043 | 2.357 | 77 |
| 0.5311 + 1817.742i | 0.031 | 2.873 | 38 |
| 0.5447 + 1909.630i | 0.045 | 3.048 | 18 |

So the hole does not shrink as β → 1/2 at this height. It is a counting effect (two missing levels), not a
proximity effect.

**Statement (ARB + COMPUTED).** In DH with 0 < Im ≤ 2000:
- every off-line pair fills a certified on-line hole;
- those 84 holes are precisely the 84 largest unfolded on-line gaps;
- the next five gaps are certified empty.

For DH ≤ 2000, Q3's "precision at k = 84 is 1" is therefore a certified fact about the zero set; only the ranking
uses floats. For EP5 it is false at k = 13: one natural gap outranks two defect holes.

---

## C. ζ: the biggest moiré holes are natural, certified

Script `q4c_zeta_holes.py`, cert `certs/zeta_moire_holes.json`.

**The real certificate is a governed kernel node, not this Arb run.**
- The smallest governed registry node covering every hole below is **AND_ladder_h8000** (Lean target
  `Arb4_Compose_h8000`): every ζ zero with 0 < Im ≤ 8000 lies on Re = 1/2.
- Label: **KERNEL-SELF-ATTESTED**. It is checked by the Lean kernel only, and its read-back is self-attested.
- Every hole below lies under 2000, so that node already gives deficit 0 there.
- The h11000 result (AND.ladder_h11000_kernel, commit 93c06d438) is **DRAFT, ungoverned**: it has CI success but
  closure_clean = false, and no grant, no Comparator and no independent read-back. It is NOT cited as a certificate
  here. (This corrects the brief, per bb's provenance check.)

The ARB run is an **illustration** of the same Turing pipeline. The gap list uses ζ's 1517 zeros below 2000, giving
1516 unfolded gaps in Q3's convention. For each gap the band is [(γ_{i−1}+γ_i)/2, (γ_{i+1}+γ_{i+2})/2]. Each band
certifies the following:
- N from **the repo's own T5 edges** (`arb_edges.enclose_band_edges`, precision 192, with the
  `turing_band_certificate` pinning sum);
- an independent segment winding N_w;
- R = L = 0;
- S;
- the hole box [γ_i + d, γ_{i+1} − d] × [−1, 2], with winding 0. So there is no zero at all at heights inside the
  hole.

| rank | unfolded gap | hole | N_T5 = N_w = S | deficit | hole box | GUE P(s > g) |
|---|---|---|---|---|---|---|
| 1 | 2.202 | (650.669, 653.650) | 2 | 0 | 0 | 6.6e−3 |
| 2 | 2.177 | (1657.567, 1660.020) | 2 | 0 | 0 | 7.6e−3 |
| 3 | 2.162 | (1177.106, 1179.701) | 2 | 0 | 0 | 8.2e−3 |
| 4 | 2.153 | (1966.118, 1968.472) | 2 | 0 | 0 | 8.5e−3 |
| 5 | 2.153 | (1267.571, 1270.119) | 2 | 0 | 0 | 8.5e−3 |
| 6 | 2.150 | (1377.178, 1379.683) | 2 | 0 | 0 | 8.7e−3 |
| 7 | 2.106 | (1548.871, 1551.274) | 2 | 0 | 0 | 1.1e−2 |
| 8 | 2.096 | (1720.498, 1722.845) | 2 | 0 | 0 | 1.1e−2 |
| 9 | 2.081 | (1067.990, 1070.535) | 2 | 0 | 0 | 1.2e−2 |
| 10 | 2.058 | (1794.179, 1796.465) | 2 | 0 | 0 | 1.4e−2 |
| 11 | 2.045 | (896.632, 899.222) | 2 | 0 | 0 | 1.4e−2 |
| 12 | 2.024 | (1748.564, 1750.823) | 2 | 0 | 0 | 1.6e−2 |

**GUE comparison (COMPUTED).** P(s > g) is −dE(0; s)/ds from the sine-kernel Fredholm determinant (q3lib).
- With 1516 GUE spacings you expect about 10 gaps ≥ 2.2 and a maximum near 2.61, where n·P(s > g) = 1.
- ζ has 1 gap ≥ 2.2, 15 gaps ≥ 2.0 (GUE: 26.8) and 54 gaps ≥ 1.8 (GUE: 63.8).
- **This is the EXPECTED finite-height effect, not a finding.** At T ≤ 2000, ζ's large-gap tail sits below the
  N → ∞ GUE limit, as the Bogomolny–Keating-type finite-size corrections predict (effective matrix size
  ~ log(T/2π); FROM MEMORY).
- It is not evidence about ζ versus the fakes. Its only role here is to set the false-positive floor below, at
  this height.

**False-positive floor (COMPUTED gaps, ARB emptiness).** At the same height and in the same unfolded units:

**Units.** Every gap number in this memo is an UNFOLDED gap, measured with that object's OWN smooth count N(T), in Q3's V1 convention (q3lib.N_smooth). For ζ that is ζ's RvM main term; for DH it is the conductor-5 main term. So both sets of numbers are in units of mean spacing, and no comparison is made in raw t. DH is about 28% denser at T = 2000, so raw t-gaps would not be comparable.

- ζ's largest natural holes (2.20, 2.18, 2.16, …) are **larger** than DH's smallest defect hole (2.0587): 9 of
  them exceed it, and ζ's 10th gap, 2.0581, falls short by 6·10⁻⁴;
- they are larger than EP5's smallest defect holes (1.95, 2.06) too.

A gap-size threshold that catches all of DH's defects below 2000 (≤ 2.0587) would flag 9 of ζ's natural holes as
defects. A threshold that clears ζ (> 2.2025) misses 3 of DH's 84 holes: 2.059 (0.6952 + 1835.683i), 2.123
(0.6305 + 1990.174i) and 2.150 (0.6330 + 1635.929i). **At T ≤ 2000 unfolded gap size cannot separate the objects. A counting certificate (a certified S, with the mesh
sufficient per KT45) separates them in every band.**

---

## D. The limit, stated precisely

1. **Complete at every finite height (PROVED, given the Arb inputs).**
   - For any T and any f satisfying (H1)–(H3), choose band cuts on zero-free horizontals. They exist because the
     zeros are discrete.
   - If all on-line zeros below T are simple, the procedure (winding N, sign grid, refine while S < M, separation
     windings R, L) terminates. Its output is exactly: δ(B) = 2·#(off-line pairs in B) for every band.
   - A multiple on-line zero makes the refinement loop run forever. It must be caught separately, by a
     derivative-winding certificate.
   - So below any finite height, Turing/moiré detection is complete. It finds every defect, and at refinement
     termination it has no false positives.
2. **The asymmetry.** δ = 0 certifies RH in the band. δ > 0 alone certifies nothing: it may be an under-resolved
   grid. Example on ζ (ARB, `certs/lehmer_pair_7005.json`):
   - on the band [7004, 7006.5], which contains Lehmer's pair 7005.0629 / 7005.1006, N_T5 = N_w = 3;
   - a uniform grid with mesh 1/4 gives S = 1 and deficit 2;
   - mesh 1/40 gives S = 3 and deficit 0.

   A deficit becomes a *counterexample* only with a second, localising certificate, R > 0. For ζ that certificate
   is a disproof of RH.
3. **It cannot be made uniform.**
   - The work is per-band data: Arb numbers whose amount grows with T. The Turing scoping doc (§5, "Non-goal") says
     the template is uniform while the data is irreducibly per-band.
   - A *uniform* rule, "δ(B) = 0 for every band", is RH itself.
   - The float proxy fails more visibly. Under GUE statistics (FROM MEMORY: conjectural for ζ; unconditional
     results on large gaps exist under RH), natural gaps of every size recur among the ~(T/2π) log T zeros. The
     expected maximal unfolded gap grows like √(log n); COMPUTED: 2.26, 2.61, 2.90, 3.50 at n = 2·10², 1.5·10³,
     10⁴, 10⁶.
   - DH-type defect holes have a size of about 3 that does not grow. So **at large heights ζ's natural holes exceed
     any fixed defect-hole size**, and a gap-threshold detector has false positives on ζ infinitely often.
   - That is KT19, the support test, in moiré language: off-line zeros form a density-zero defect set, and averaged
     statistics cannot see them.
   - Only the deficit, a local count with exact boundary correction, sees them. It is per-band and finite.
4. **The negative control passes.** The Turing pipeline — the same RvM/FE-edge shape as the repo's T5 template, run
   on a fake that has an FE, a Γ-factor and a Dirichlet series — **must** flag the fake's off-line zeros, and it
   does: 5/5 to T = 300, 84/84 to T = 2000 (80 defect bands, 120 clean), and 13/13 for EP5 to T = 100. Nothing in the template is ζ-specific
   except the input data. That is the point: the template cannot prove RH, because DH satisfies it everywhere
   except where DH's data breaks it.

### Proposed kill tests (KT44 and up; the lead assigns final numbers)

- **KT44 (gap-threshold detector).** Any proposed defect detector based on unfolded gap size, or any fixed local
  correlation statistic, must be run on ζ's natural holes. It fails if ζ produces at least as many flags as a fake
  with the same number of zeros.
  - At T ≤ 2000: a threshold of 2.0587 flags 9 ζ holes, all ARB-certified empty.
  - At large height: the GUE maximum grows like √(log n).
  - Data needed: ζ zeros at large height. That needs Odlyzko's tables or a platt-zeros run, which is not in the
    repo — FROM MEMORY.
- **KT45 (unrefined-deficit false alarm).** Any claim that reads δ > 0 as a defect must survive grid refinement on
  ζ's Lehmer pairs. Here, mesh 1/4 at 7005 gives a false deficit of 2. Lehmer pairs are small-gap GUE events, so
  they recur.
- **KT46 (uniformity = RH).** Any argument that turns the per-band Turing template into a height-uniform statement
  has to say which input separates ζ from DH. Without one, it is refuted by the DH certificate above, where the
  template holds except at DH's defect bands. If its only input is "δ(B) = 0 for all B", it is circular.
  - The same applies to Q4 itself. N − S is Turing's method (1953), and "deficit nonzero exactly in the off-line
    bands" is the identity deficit = 2R once S = M and R = L.
  - So Q4 is a calibration of our implementation and mesh on fakes, not a new detector.
- **KT47 (near-line sensitivity).** A moiré/hole claim that its detection power vanishes as β → 1/2 (or holds
  uniformly) must match the DH near-line data. At T ≤ 2000, holes with β − 1/2 = 0.016–0.045 have sizes 2.36–3.05,
  all certified. The certified separation needs R with η < β − 1/2: the localising certificate gets harder as
  β → 1/2, while the deficit does not.

---

## Bugs / hazards found (hunted, reported, not fixed: the repo is read-only for Q4)

1. **`arb_fakes._segment_arg_change` crashes on non-finite flint balls.** flint's ζ series gives nan on wide balls
   with Re < 0, and on some balls at σ = 2 with height ≥ 40.
   - `_upper(d.abs_upper())` then raises `ValueError: man_exp requires an exact, finite value` instead of returning
     None so the caller would bisect.
   - It fails closed (an exception, never a wrong count), but it blocks `rigorous_winding("EP5", …)` and EPQ2 on
     any box reaching Re ≤ 0.
   - Suggested fix for the repo's owner: catch non-finite enclosures in `_segment_arg_change` and return None.
     Q4's `q4lib.winding_edges` does this.
   - Status: the bug is on main and the lead has already routed it to T. Q4 takes no action.
2. **No surprises in the counts.** Across every certified band and hole (DH to 2000, EP5 to 100, ζ hole bands):
   - no spurious deficit, no missed defect;
   - N = N_rvm everywhere;
   - R = L everywhere;
   - the R count matches the float off-line list (harness) band by band.

   One thing could have been a surprise but is not: EP5's non-host gap of rank 12 outranks two defect holes. It is
   certified empty (N_hole = 0); it is the neighbour of the defect hole at 96.107i.

## Files

- `q4lib.py`: line sign function, sign-change counter, nan-tolerant edge winding, DH RvM/FE count, ζ T5 count,
  Λ_EP5.
- `q4b_turing.py`: band deficits. Logs in `out/q4b_*.log`; certs in `certs/turing_deficit_{DH_300,DH_2000,EP5_100}.json`.
- `q4d_dh_holes.py`: certified holes. Certs in `certs/holes_{DH_300,DH_2000,EP5_100}.json`.
- `q4e_nonhost_check.py`: largest non-host gaps certified empty. Certs in
  `certs/nonhost_{DH_300,DH_2000,EP5_100}.json`.
- `q4c_zeta_holes.py`: ζ's top 12 holes. Cert in `certs/zeta_moire_holes.json`.
- `q4f_lehmer.py`: the transient deficit at Lehmer's pair. Cert in `certs/lehmer_pair_7005.json`.

## Change log

- 2026-10-15: §B.2 (DH, T ≤ 2000) reworded per bb's gate review. The four near-line zeros (σ = 0.5159, 0.5311,
  0.5428, 0.5447) are off-line zeros the deficit DETECTS, and they are among the 84 in the cert. The earlier
  wording could be read as placing them in zero-deficit bands.
- 2026-10-15: three framing fixes from the auditor and a contrarian session:
  - (1) Added the "What Q4 is" framing near the top: N − S is Turing's method (1953); Q4 is a negative-control
    calibration, not a new detector (KT46 updated to match).
  - (2) "The deficit, not gap size, separates" is softened to "a counting certificate (a certified S, with the mesh
    sufficient per KT45) separates; unfolded gap size does not", in the summary and in §C.
  - (3) Units are now stated explicitly. Every compared gap (ζ 2.2025 vs DH 2.0587, and the rest) is unfolded by its
    own object's N(T) (q3lib.N_smooth: ζ's main term vs DH's conductor-5 main term). I checked the code paths:
    q4c uses q3lib.unfold('zeta','all'), and q4d/q4e use q3lib.N_smooth(name, ·). No comparison was in raw t, so no
    numbers changed.
