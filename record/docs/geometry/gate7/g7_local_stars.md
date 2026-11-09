# Gate 7: short windows of the scaling line as Cartwright stars

Date 2026-10-12. Agent g7-stars. `conjecture1_proved = False`. This is research, not progress on RH. AI work, not reviewed.
Code and logs are in `gate7/stars/`. Nothing outside `gate7/` was modified, and no Lean was run.
Revised after e9's refinement: the primary question is now a block-diagonal **lift**. The coupling numbers are
secondary (§B).

## Verdict: REDUCES

Local lifts exist. They are exact, with one positive direction per block, but they exist only for star covers that
pair every cell with every other cell, and only on short windows. Their existence carries no information about the
sign: it survives when B is pushed across the Weil boundary.

What Cartwright's argument then needs is the relation count p(M|ι(V)^⊥) ≥ #blocks − 1. By Sylvester that count
**equals** p(B) ≤ 1, which is Weil's criterion on the window. Its margin is the Weil margin, and the margin is
measurably the same number. Principal hats cannot exist on test functions at all.

## A. The lift (primary)

**Setup.** V is the Legendre-class test space on [−L, L], split into n cells, and B = −W_nopole = −(archimedean +
prime). Its orientation is fixed in §B1. A lift is a space Ṽ = ⊕_s Ṽ_s, a form M = ⊕_s M_s with p(M_s) = 1, and an
embedding ι with ι*M = B. A **local** lift has Ṽ_s = ⊕_{k∈S_s} V_k (copies of the cells in a star S_s), with
ι(g)_s = (g_k)_{k∈S_s}. Copying a cell into the stars of its prime-translates is the construction the brief proposes.

**A1. Without locality the question is empty (PROVED, Sylvester/Witt).** A nondegenerate B embeds isometrically in
(Ṽ, M) iff p(B) ≤ p(M) and q(B) ≤ q(M). The one-block lift M = B exists iff p(B) ≤ 1, which is the statement itself.
An n-block lift exists abstractly whenever p(B) ≤ n, so it exists even when Weil fails.

**A2. Locality forces every pair of cells into a common star (PROVED given COMPUTED non-vanishing).** The (k, l) block
of ι*M is Σ over stars containing both k and l, so any pair whose B-block is nonzero must share a star. The cross
blocks of B do not decay. The maximum ‖B_kl‖ at each separation is 0.56–1.30 for every separation up to 2L
(L = 0.5–1, cells ¼–½), because the coupling is the Fourier transform of the zero measure (§B2).

- **Window stars fail.** Stars made of w < n consecutive cells leave pairs uncovered. A tolerance lift then has error
  ≥ max uncovered ‖B_kl‖ = 0.56–1.30. A tolerance lift preserves the count only if its error is below the Weil margin
  (Weyl), which is 1e-2 to 1e-11 here.
- **Prime-translate stars cover everything.** For cells ≥ ¼ and L ≥ 0.75, the bands |d − log q| < |I| together with
  nearest neighbours hit every separation. So the brief's enlargement amounts to the **pair cover** (every pair of
  cells is a star), of lift dimension (n − 1)·dim V. Smaller lifts do not exist.

**A3. Exact one-positive lifts: where they exist (COMPUTED, SDP).** I solved B = Σ_s R_sᵀ(α_s u_s u_sᵀ − N_s)R_s with
N_s ⪰ tI, maximising t, so t* > 0 means a lift exists. The direction u_s is either the top eigenvector of B on the
star or the restriction of B's positive vector. Cells have N = 6, solved with CLARABEL in float64; the lift error is
1e-11 to 1e-12. Each entry gives the best t* of the two direction choices.

| L | cells (length) | pairs | triples | (n−1)-sets | whole (t* = Weil margin) |
|---|---|---|---|---|---|
| 0.5 | 4 (¼) | **+0.197** | +0.211 | – | +1.2e-2 |
| 0.625 | 4 (0.31) | **+0.159** | +0.019 | – | +1.4e-5 |
| 0.75 | 4 (0.375) | −0.054 | +6e-5 | – | +3e-7 |
| 0.875 | 4 (0.44) | −0.211 | −0.025 | – | +8e-7 |
| 1.0 | 4 (½) | −0.222 | −0.015 | – | (5e-7, below SDP accuracy) |
| 0.75 | 6 (¼) | **+0.098** | +0.127 | +0.015 | +6e-7 |
| 1.0 | 8 (¼) | +8.9e-5 | **+0.099** | +3e-6 | +1e-7 |
| 2.0 | 8 (½), N = 24 | −0.430 (ζ), −0.263 (DH) | – | – | – |

- **Negative entries.** With fixed rank-one directions a negative t* is a heuristic "not found". It becomes a proof
  of non-existence for directions in a given span when a relaxation fails too. I used A_s ⪰ 0 of any rank on the
  first k Legendre modes per cell. For pairs at L = 1 with cells of length ½ it fails at k = 1 (t* = −0.23) and at
  k = 2 (−0.15).
- **Minimal local lift (COMPUTED).** With cells of length ¼ it is the pair cover up to L = 0.75, and the triple cover
  (dimension C(n−1, 2)·dim V) at L = 1. With four cells (length L/2), local lifts stop between L = 0.625 and 0.875. Beyond
  that I found only the whole-window block, which is the tautological lift of A1. Lifts reach further with smaller cells, but their
  dimension grows like n²·dim V or n³·dim V.

**A4. The relation step is Weil's criterion, with Weil's margin (PROVED identity; COMPUTED margins).** For
nondegenerate M and ι(V), Ṽ = ι(V) ⊕ ι(V)^⊥, so **p(M) = p(B) + p(M|ι(V)^⊥)**. A lift alone only gives
p(B) ≤ #blocks. Cartwright gets ≤ 1 from the principal hats, which contribute #blocks − 1 to the complement for
geometric reasons. Here that contribution is **equivalent** to p(B) ≤ 1. On every lift found:

| case | p(M) = p(B) + p(complement) | smallest positive eigenvalue on ι(V)^⊥ | Weil margin of B |
|---|---|---|---|
| ζ, L = 0.5, pairs | 6 = 1 + 5 | 4.0e-3 | 1.2e-2 |
| ζ, L = 0.625, pairs | 6 = 1 + 5 | 4.8e-6 | 1.4e-5 |
| ζ, L = 0.75, six cells, pairs | 15 = 1 + 14 | 1.3e-8 | 6.3e-8 |
| ζ, L = 1, eight cells, triples | 56 = 1 + 55 | 2.5e-12 | 5.3e-11 |
| DH, L = 1, pairs | 6 = 0 + 6 | 1.2e-5 | 3.7e-5 |

The relations' margin is the Weil margin, within a factor of 3 to 20. If B degenerates, a vector in
ι(V) ∩ ι(V)^⊥ appears and the complement degenerates with it (PROVED). The complement is the space of "copy
discrepancies": vectors in Ṽ that are M-orthogonal to every consistently copied test function. Its positive part plays
the role of Cartwright's hats and their duals.

**A5. Lift existence is blind to Weil (COMPUTED).** I perturbed B to B′ = B + c·m·vvᵀ, with m the Weil margin and v
the near-kernel vector, so that p(B′) = 2: a Weil-violating "fake DH". The lift on the same cover survives with an
unchanged margin. At L = 0.75 (six cells, pairs) t* = 0.098 for both c = 2 and c = 1000, and p(M) = 15 = 2 + 13. At
L = 0.5, t* = 0.197 and 0.087, with 6 = 2 + 4. Existence is an open condition with margin about 0.1, while the sign
lives at 1e-2 to 1e-11. The violation shows up only as one positive direction missing from the relation complement.
Real DH at L = 2 tells nothing either way, because ζ's pair lift also fails at that size.

**A6. Why the hats cannot be principal on test functions (PROVED).** For h supported in a window J,
‖Wh‖ ≥ λ_min(W|J)‖h‖ > 0, and B is nondegenerate on every window tested (smallest |eigenvalue| 2e-14 at L = 1). The
hats are principal in Cartwright because Cart(Δ) → NS has a kernel, whereas test functions are already "NS".
Measured hat defects are 0.07–0.8 against ‖W‖ = 4.3.

## B. Secondary results (tasks 1, 2, 4)

**B1. Orientation and stars.** W_full, with poles, is positive definite on every cell of length ≤ 1. So the
intersection-form analogue is B = −W_nopole = P − W_full, where P = 2G(½)G(−½) plays the role of 2(D·H)(D·V). Under
translation invariance every cell carries the same form (PROVED). The star condition holds for ζ (COMPUTED, 192 and
384 bits):

| cell length | λ_min W_full | B's single positive eigenvalue | λ_min W_DH |
|---|---|---|---|
| 0.25 | 0.31735 | 0.1624 | 1.5677 |
| 0.5 | 0.033363 | 0.9145 | 0.93539 |
| log 2 | 1.3294e-3 | 1.2857 | 0.65571 |
| 1.0 | 9.40e-7 | 1.9873 | 0.29918 |

A cell of length π/r₀ = 0.4995 carries exactly one of the ≈ 2Lr₀/π archimedean positive directions. DH cells have
zero positive directions.

**B2. The coupling is the zero measure (PROVED via the explicit formula; COMPUTED to 1e-9 with 300 zeros).**
T(d)_ab = ℓ Σ_γ φ̂_a(γℓ) conj φ̂_b(γℓ) e^{iγd}. The global matrix is block Toeplitz with the weighted zero measure as
its symbol, and its positivity is Weil's criterion. The blocks do not decay: full-form norms stay at 0.6–1.0 from
d = 0.25 to 3.75. The pole and prime parts grow like e^{d/2} and cancel in mean (the prime number theorem); the
archimedean part decays like e^{−d/2}. In a bump2 test, T(2)₀₀ = −0.094 against T(0)₀₀ = 0.097.

**B3. Perturbative bounds (COMPUTED).** Block Gershgorin closes for ζ only up to a total window length of about 0.2;
Weyl (‖E‖ < 1) closes up to about 0.6. Neither beats KWin2's total ≤ 1. For two cells the Schur test is exact and
gives ‖E‖ = 1 − 3.2e-6 at total length 1, which is Weil's margin. Normalised, the arch, pole and prime cross blocks are
each 9–35 and cancel to 1 − 1e-6. The bounds reach further for DH: Gershgorin to about 0.8, Weyl to about 1.4.

**B4. Hat-span count (COMPUTED).** With one hat per cell, global B on the hat span has signature (+1, −(n−1)), where
the block-diagonal form has (+n, 0). The margins are 0.02–3 at L = 1, 1.5 and 2. The primes do this: with
archimedean terms alone the signature is (+3, −1) and (+6, −2). On the B-orthogonal complement the top eigenvalue is
−2e-14, −7e-22 and −8e-26. That is the same split as A4: the robust step is local, and the residual is Weil.

**B5. DH.** The stars are positive definite. At L = 2 (16 cells, N = 16) the eigenvalues −0.76 and −0.71 have their
probe peak at r = 84.6. The cells contribute +4.17, the cross terms −4.93, and essentially all of it comes from prime
cross terms at separations ≥ 1.25 (the arch part is ≤ 1e-3). The 1e-30 failure at L ≈ 1.713 (gate 3) is not resolved
in my class. It must lie in the coupling because the cells are positive definite; that is an inference, not a
measurement.

## C. Where it reduces, and what a geometry must supply

- **Lift existence** is cheap, local only with all-pairs (prime-translate) stars, and blind to the sign (A3, A5).
- **The count** p(B) ≤ #blocks − (#blocks − 1) needs #blocks − 1 positive directions on the copy-discrepancy
  complement ι(V)^⊥. By Sylvester this is identical to p(B) ≤ 1, Weil's criterion on [−L, L], with the same margin
  (A4).
- **A scaling-site geometry would have to supply** a space Ũ of local data on all-pairs stars (or prime-shift-adjacent
  stars) and local forms with one positive direction each. It would also have to supply a **geometric reason**, not
  derived from W, why the discrepancy space carries #blocks − 1 positive directions. Cartwright gets this from
  principal divisors (hat functions with Σφ = 1). The analogue would be "copies of the same function in different
  stars are linearly equivalent", with the product formula as the one relation (CONJECTURED as the target, SPECULATIVE
  as to existence). The reason must fail for DH, and A5 shows that only the relation count can fail.

## Reproduce

```
cd gate7/stars; PY=[local engine dir]/venv/bin/python; export RAYON_NUM_THREADS=1
$PY t_validate.py; $PY t_validate2.py; $PY t_zerosum.py
$PY task5_lift.py zeta "0.5:4:6,0.625:4:6,0.75:4:6,0.875:4:6,1:4:6,0.75:6:6,1:8:6"     # A2, A3
$PY task5b_lift_complement.py 0 1 2 3 4 5 6 7; $PY task5c_perturb.py                     # A4, A5
$PY task1_stars.py; $PY task2_scan.py zeta; $PY task3b_hatsig.py; $PY task4_dh.py 2.0 16 16   # B
```
