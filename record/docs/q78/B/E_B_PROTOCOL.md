# E-B pre-registration: does the reflected dual energy beat the column length? (v1.5, B1 re-freeze, 2026-10-28; v1.4 173b7d1d plus bb's Addendum 6 (REVIEW_E_B_PROTOCOL.md md5 09a284f8, lines 404-418) VERBATIM as section 10, which REPLACES Add.5 D1's R-term bullet and its "7 of 8" clause in section 8; section 9 item 5 reworded per Add.6 section 1)
(9338ee45) F10. AGREED by bb, to be FROZEN at B1 with the class modulus, per-class formulas and final row counts)

**v1.5 note.** Section 10 (bb Addendum 6 section 3) replaces section 8's R-term bullet (the eight h9 families, which are PROVED identical to the main family) and section 8's "at least 7 of the 8" clause. Everything else in section 8 stands.

**v1.4 note.** Where sections 2-5 below conflict with section 8 (bb Addendum 5: the term rule D1, the per-class run D2, the second-cusp replacement D3, and the combined verdict), section 8 governs. The superseded v1.3 passages are marked [SUPERSEDED, see section 8].

Status (v1.3 text): a PROPOSAL for bb's agreement BEFORE any run, as Q78_SCOPE §5 and §4.2 require. Nothing has been run. Execution comes after
the gate (Wed 2026-10-28 16:00 ET), and after CMP-3's S2/S2b/S2c by the user's priority. Labels follow Q78_SCOPE.

## 1. The question (H-DUAL's premise, Q78_SCOPE §4.2)

OpenAI's Part II bounds the mean square over the row index h of the reflected dual theta sums (paper2.tex:384-389, CITED-READ,
md5 3b401f5d):

    D_h(N) = sum_{0 != m in O, N(m) ~ N} d_theta(m) alpha(m) chi_h(m)^3 w(N(m)/N) / sqrt(N(m))

with the quadratic large sieve (Goldmakher-Louvel), which gives sum_{N(h) ~ H} |D_h(N)|^2 << (H + N) * (normalised coefficient
energy) up to (HN)^eps (paper2.tex:405-409). L2, the dual-length wall `M + ell <= 1`, is the regime N >> H, where the bound is
dominated by the column length N.

**H-DUAL** says no coefficient-agnostic sieve can do better than N there. **E-B asks a narrower, empirical question**: for THESE
coefficients (cubic-theta coefficients times the paper's twists), at small finite scales, does the actual energy track the
large-sieve shape max(H, N), or does it stay near H when N >> H?

E-B can only falsify the premise "these coefficients carry no structure that helps". It cannot prove any bound.

**Correction to v0 (bb F1).** v0 expected random coefficients to give the large-sieve shape max(H, N). They do not. With independent
phases the energy is about #rows times C, so rho = E/(C #rows) is about 1 at every N/H. The large sieve's N term is the WORST case:
coefficients aligned with a row. So "stays near H" (tracking random phases) is the CANCELLATION outcome, which says the premise is
FALSE at these scales. "Grows like the column length" is the outcome where the premise stands. v0's labels were reversed; v1
fixes them.

**Prior (bb F9, stated in advance).** Generic arithmetic coefficients are EXPECTED to behave like random phases. The
Heath-Brown-Patterson bias contributes about X^{2/3} per row against C ~ X, which is subdominant (INFERRED). So the likely outcome
is CANCELLATION, and that is WEAK evidence for a provable L2 relaxation. B4 must say that the needed lemma is a
square-root-cancellation-on-average statement, which the large sieve cannot give, and price it as conjecture-strength until it is
proved. A CANCELLATION verdict is not progress by itself. The informative outcomes are column-length growth and resonant rows,
either of which closes Track B.

## 2. Objects (to be fixed by Track B1 BEFORE the run; nothing below is load-bearing until B1 confirms it)

- **The field.** O = Z[omega], K = Q(sqrt -3), and lambda = sqrt(-3).
- **d_theta(m).** The coefficient at Fourier index lambda^{-4} m in a cusp expansion of conj(theta) (paper2.tex:390-393). For
  squarefree m it is given by Patterson's formula through cubic Gauss sums (FROM MEMORY; B1 must read the paper's appendix on
  the fixed-ray reflection, `app:fixed-ray`, and Prop. `lem:reflection`, and state the exact formula, its normalisation and its
  support). E-B uses ONE cusp expansion (the one at infinity) for the main run, and a second cusp as a robustness check. [SUPERSEDED, see section 8, D3: only the infinity cusp occurs in the E-B family; the second-cusp run is replaced by the R-term families.]
- **alpha(m).** The paper's fixed periodic twist. B1 fixes its exact form, or E-B runs it with alpha = 1 and with alpha = the
  paper's twist.
- **chi_h(m)^3.** The quadratic character from the cubic residue symbol (paper2.tex:401-403). h runs over squarefree primary h
  with (h, 6) = 1 and N(h) ~ H. Ray classes (bb F3 as amended by F10; paper2.tex:398-401: the coefficient sequences are
  independent of h only within a fixed ray class):
  - The main run POOLS all classes. Each row h uses its OWN class's d_theta, alpha and weight data, supplied per class by B1. This
    is the paper's family-wide mean square, so the pooled row counts of §4 apply.
  - A per-class sub-analysis is the robustness run, at the largest H and at any H where a class has at least 70 rows. [SUPERSEDED, see section 8, D2.]
  - If B1 cannot supply per-class sequences, the single-class fallback (a larger N limit, or fewer H with a matching k-of-n rule)
    must be RE-PRE-REGISTERED with bb before any run, not improvised.
  - B1 fixes the modulus. For illustration (bb, INFERRED modulus 9): 9 primary classes, so about 8 / 15 / 33 / 65 / 127 rows per
    class. That is why a single-class main run is infeasible.
- **Columns (bb F4).** The main run uses SQUAREFREE columns only (b = 1), matching paper2.tex:412-414, where the quadratic large
  sieve acts on the squarefree column variable. The cube completion c_theta(n b^3) (paper2.tex:362-366) is a robustness run.
- **w.** A FIXED smooth bump supported in [1, 2], the same for every run (pre-registered: w(y) = exp(-1/((y-1)(2-y))) on (1, 2),
  0 elsewhere). The paper's V*^sharp is not used: E-B tests the coefficients, not the weight.

## 3. Measured (bb's text, adopted)

For each (H, N): E = sum over ALL rows h (all classes) with N(h) ~ H of |D_h(N)|^2, each with its own class's coefficients; and
**rho = E / sum_h C_{class(h)}** (bb F10). With one class, this reduces to E/(C * #rows).

Concentration statistics (bb F7), reported for every run:
- max_h |D_h|^2 / C;
- the top-5 rows and their share of E;
- a two-sample test of the per-row distribution against c2's.

Baselines and controls (same code, same rows):
- **(c1)** i.i.d. unimodular coefficients, seeds 1-5.
- **(c2)** |d_theta alpha| with random phases, seeds 11-15. Expected: rho about 1, slope about 0.
- **(p1) aligned.** d_theta replaced by |d_theta alpha| * conj(chi_{h0}(m)^3) for one pre-registered row h0 IN the family,
  using h0's own class sequence (F10).
  Expected: rho about 1 + c * #cols/#rows, slope about 1.
- **(p2) planted.** |d_theta alpha| (r_m + eta * conj(chi_{h0}(m)^3)), with eta in {0.03, 0.1, 0.3} and seed 21. This is the
  power calibration: report the smallest eta that the rule classifies as COLUMN-LENGTH.
- **To state at the B1 freeze (bb, Addendum 2):** whether (p1) and (p2) replace the coefficient sequences of ALL classes or only
  h0's class. The signature holds either way, but the frozen grid must say which. The defaults, unless B1 finds a reason otherwise
  (bb Addendum 3, e657a291):
  - **p1:** only h0's class is replaced, and every other class keeps its actual d_theta. p1 only has to show column-length
    growth, and the actual coefficients cannot hide it.
  - **p2:** the background is random phases (the c2 construction, seed 21) in EVERY class, and the planted term
    eta * conj(chi_{h0}(m)^3) |d_theta alpha| goes in h0's class only. If p2's background were the actual d_theta, the eta
    threshold would measure detection on top of the very unknown under test, which is circular. With this background the
    threshold is a property of the rule alone.

## 4. Grid (bb's text, adopted)

- H in {2^8, ..., 2^12}. Rows POOLED over classes, as counted by bb: 74 / 139 / 294 / 583 / 1145. At least 70 rows are
  required. The final counts are set at B1. [v1.4: FINAL, COMPUTED at B1 (eb_counts.out 0db5c665): 74 / 139 / 294 / 583 / 1145.]
- N/H in {1, 2, 4, 8, 16, 32, 64}, and up to 32 at H = 2^12, so N(m) stays at most about 1.3e5.
- The main run pools all ray classes of h, each with its own class data (F10), over squarefree columns. Robustness runs: the
  per-class sub-analysis, and the cube completion. [v1.4: the per-class sub-analysis is the D2 run of section 8; the R-term
  families of section 8 D1 are added; the cube completion is kept, with no verdict weight (section 9 item 7).]
- Every pair in the grid is run. No pair is added or dropped after the first result.

## 5. Decision rule (bb's text, adopted; fixed once bb agrees)

The slope s is the least-squares fit of log rho against log(N/H) over N/H in [4, max], with equal weights.
- **VOID** if (c2) or (c1) fails |s| <= 0.15 with rho in [0.5, 1.5] for 4 of 5 values of H, or if (p1) fails s >= 0.7.
- **CANCELLATION** (the premise is FALSE at these scales; open B4): s_actual <= 0.2 AND rho_actual(H, max) <= 2 * rho_c2(H, max),
  for 4 of 5 values of H. The verdict carries the F9 caveat (section 1).
- **COLUMN-LENGTH** (the premise stands; S2; close Track B): s_actual >= 0.6 AND rho_actual(H, max) >= 5 * rho_c2(H, max), for
  4 of 5 values of H. ALSO COLUMN-LENGTH if the top-5 rows carry at least 50% of E at N/H = max, for 4 of 5 values of H (resonant
  rows).
- Otherwise **INCONCLUSIVE**, with no extension without a new pre-registration.
- [v1.4: this classification is applied PER FAMILY; the combined verdict over the 9 families, and the D2 flag, are as in section 8, D1 and D2. The VOID test is unchanged and runs on the main family.]
- The (p2) sensitivity is reported with any verdict.

## 6. Controls and rigour

- **Arithmetic.** The cubic residue symbols and Gauss sums are computed exactly, in integers and algebraic arithmetic over
  Z[omega]. Floating point is used only for the final sums, in double or mpmath, with the summation error bounded and reported.
  This is a finite-N numerical estimate, not Arb certification. The scope says so, and the verdict is phrased as an estimate.
- **Checks before the run:**
  - the cubic reciprocity and quadratic-character identities on 1000 random pairs;
  - |g(m)| = sqrt(N(m)) for the Gauss sums, at every squarefree m used;
  - the cube identity for primary primes, g(pi)^3 = p * pi up to a fixed unit and normalisation (bb F8; FROM MEMORY, B1 fixes the
    exact form);
  - the VOID conditions on (c1), (c2) and (p1) (section 5).
- **Cost (bb F8).** g(pi) needs about N(pi) terms per prime, about 4e8 terms to 1.3e5. The code is vectorised, and squarefree m
  come from the primes by twisted multiplicativity.
- **Freezing.** The code and the grid are md5-frozen and sent to bb before the run. The outputs are frozen before the fits.
- **Independence.** bb re-runs H = 2^10, N/H = 16 with its own code, including its own Gauss sums and a brute-force check of
  d_theta at 100 values of m, once B1 has fixed the formula.

## 7. Effort

About 1 agent-day for B1's formula plus E-B's code and run, in Python, at most 8 workers, with no Lean.

## 8. bb Addendum 5, D1-D3 (VERBATIM from REVIEW_E_B_PROTOCOL.md md5 8e7003431069bdd0f2854056c44cac55, lines 274-329)

### D1. Term rule: T1 for the main run, with a pre-registered sweep over the other terms. EXACT FROZEN RULE:

- **(T1, main).** Each row k₀ (primary, squarefree, (k₀, 6) = 1) has square class s(k₀) ∈ {1, −1, λ, −λ} in (O/4)^×. Its
  ONE term is h₀, with h₀/36 = h₉/9 + h₄/4:
  - h₉ = (2, 0) in O/9 (coordinates a + bω);
  - h₄ = (0, 0) if s(k₀) = 1, and h₄ = (1, 0) otherwise.

  Its coefficient is β_{k₀}(n) = g̃₃(n)α(n)ϑ_{k₀}(λn)w(q_n/N)/√q_n, with ϑ the LITERAL e(−δ'_F r⁻¹λ⁴μ/D_F) of B1_FREEZE F4.
  For this term that is T1a, e(4k₀n/9), or T1b, e(19k₀⁻²n/36).
  - φ̂(h₀) and the constants 81i and 3^{5/2} are omitted: they are unimodular row scalars or row weights. Every row has weight 1,
    and the same weight is used in the actual coefficients and in every control.
  - The class of a row is k₀ mod 36.
- [SUPERSEDED by section 10: the eight h9 families are degenerate (Add.6 section 3).] **(R-terms, robustness).** Eight further families, identical except that h₉ is each of the other surviving frequencies:
  (2, 3), (2, 6), (5, 0), (5, 3), (5, 6), (8, 0), (8, 3), (8, 6), with the same h₄ rule.
  - Each twist is evaluated by the literal formula.
  - eb_twist is extended to all 9 × 2 (h₉, h₄) combinations on 300 random pairs each, with maximum error ≤ 1e-10, before
    freezing.
  - Implementation: per row, accumulate the partial sums S_h(ρ) over n ≡ ρ in O/36; every family is then a finite sum over ρ.
    The extra cost is negligible.
- **(T3, side run).** The twist-free ϑ ≡ 1. It is NOT a family term, so it is reported (ρ, slope, F7) with no verdict weight.
- **(T2)** is not run. It adds nothing to the per-term statement, and it dilutes.
- **The combined verdict** (this replaces §5's last step; §5's VOID test and the per-family classification are unchanged):
  - The VOID checks (c1, c2, p1) run once, on the main family. c1 and c2 depend only on |β|, which is term-independent. p1 uses
    h0's own T1 sequence.
  - Each of the 9 families (main + 8) is classified by §5 against the same c2 baseline.
  - **COLUMN-LENGTH** if ANY family is COLUMN-LENGTH, including by the resonant-rows clause. One non-cancelling term already
    defeats a per-term L2 relaxation.
  - **CANCELLATION** if the main family is CANCELLATION, at least 7 of the 8 R-term families are CANCELLATION, and none is
    COLUMN-LENGTH. [SUPERSEDED by section 10: at least 10 of the 11 R-terms.]
  - Otherwise **INCONCLUSIVE**.
  - The p2 sensitivity is reported for the main family.
- **The p1/p2/c1/c2 clarifications of B1_FREEZE §5 are AGREED.** "Class" means k₀ mod 36. A shared random-phase sequence for c1
  and c2 is fine, because |β| is class-independent. h0(H) is the first row in the order (norm, a, b) with N(h) ≥ 3H/2.

### D2. Per-class robustness: REPLACE it

Do not use classes mod 9. A mod-9 class mixes all four square classes, hence two different terms and four twist sequences. It is
neither one coefficient sequence nor the paper's object.

**The replacement:**
- **Scope.** H = 2^12, main family only.
- **Classes.** By k₀ mod 36. This is the coefficient-determining class, and a union of the paper's classes mod M_ref², which
  carry identical sequences there; so each mod-36 class IS the paper's single-class sieve object. There are 36 classes with
  24-35 rows each.
- **What is reported**, at N/H ∈ {4, 8, 16, 32}: per class, ρ_class = E_class / Σ_class C and the slope, with the same per class
  for c2 seeds 11-15.
- **Flag.** A class is flagged if s_class ≥ 0.6 AND ρ_class(32) ≥ 5 × max over seeds of ρ_{c2,class}(32).
- **Effect.** Any flag annotates the verdict and turns a CANCELLATION into INCONCLUSIVE. It has no other effect. The ≥ 70-row
  requirement does not apply: the analysis is descriptive, against a per-class null.

### D3. The second cusp: REPLACE it by the R-terms (D1); do NOT fetch Dunn-Radziwiłł

The second cusp does not occur in the E-B family (F3, now confirmed independently, and resting on F2, now CITED-READ). A
second-cusp run would measure an object outside the family. The R-term sweep is the meaningful second-infinity-term robustness,
generalised to all eight. bb agrees with the lead.


## 9. Implementation clarifications fixed at the B1 freeze (agent; for bb's delta-check)

These make sections 3-5 and 8 computable. None changes a threshold or adds or drops a grid pair.
1. **Columns.** Squarefree primary n with (n, 6) = 1 and N(n) in (N, 2N), weight w(N(n)/N) (section 2). The family coefficient
   is gtilde_3(n) alpha(n) vartheta_{k0}(lambda n) w / sqrt(q_n), with vartheta by the literal formula of B1_FREEZE F4 for the
   reduced, normalised fraction a_F/c_F = lambda^2 h0/36 (h0 = 4 h9 + 9 h4). vartheta(lambda n) depends on n mod 36 only, so each
   family is a sum of the per-row partial sums S_{k0}(rho) over the 108 residues rho of primary n prime to 2 mod 36 (section 8).
2. **C and rho.** C_class = sum over the cell's columns of |a(n)|^2 for that class's coefficient a (the zero-extended symbol
   is NOT applied in C). rho = sum_rows |D_h|^2 / sum_rows C_class(h). Every row has weight 1.
3. **c1** is a(n) = u_n w(N(n)/N) (unimodular phases times the bump, without 1/sqrt(q_n)); **c2** is a(n) = |beta(n)| u_n =
   u_n w / sqrt(q_n). Phases u_n are uniform on the circle, drawn by numpy default_rng([seed, log2 H, N/H]) in the column order
   (N(n), a, b); one sequence per seed is shared by all classes (section 8). p2's background uses seed 21 the same way. The
   cube completion's c2 uses default_rng([seed, log2 H, N/H, 7, j]) for its j-th b block.
4. **Seed means.** In the VOID test and in rho_c2(H, max), c1 and c2 enter as the mean of rho over their 5 seeds. The VOID
   null test requires |s| <= 0.15 AND rho in [0.5, 1.5] at every fitted N/H, for 4 of 5 H. The p1 test s >= 0.7 is also
   applied as 4 of 5 H. In D2, the null is the MAX over the 5 c2 seeds, as section 8 says. [AGREED, Add.6 section 2.]
5. **Family classification.** A family is COLUMN-LENGTH if the column clause holds for 4 of 5 H, OR the resonant-rows clause
   holds for 4 of 5 H (two separate counts). Otherwise it is CANCELLATION if the cancellation clause holds for 4 of 5 H, and
   otherwise INCONCLUSIVE. [v1.5 wording, per Add.6 section 1.]
6. **p1 and p2 rows.** h0(H) is the first row in the order (N, a, b) with N(h) >= 3H/2. "h0's class" is the set of rows with
   the same k0 mod 36. p1 rows in that class use |beta(n)| (n/h0)_2. p2 rows in that class use
   |beta(n)| (u_n + eta (n/h0)_2), and every other row uses |beta(n)| u_n.
7. **T3 and the cube completion** are reported (rho, slope, F7, and the section 5 rule applied descriptively), with NO verdict
   weight. [AGREED, Add.6 section 2: if the cube completion is COLUMN-LENGTH while the verdict is CANCELLATION, this
   is stated prominently in the write-up as an annotation.] The cube completion is the main family over (n, b), with b primary and coprime to 6. Its coefficient is
   gtilde_3(n) alpha(n) alpha(b)^3 vartheta(lambda n b^3) w(q_n q_b^3/N) / (sqrt(q_n) q_b) (paper.tex:1992-1996), its coupling
   is (n/k0)_2 (b/k0)_2, and it is compared against its own c2.
8. **F7 two-sample test.** A two-sample Kolmogorov-Smirnov statistic, with its asymptotic p-value, compares the per-row
   |D_h|^2/C_h with the pooled c2 values (5 seeds) of the same cell. It is implemented in numpy because scipy is absent.
9. **Floating point.** Gauss sums and twists are exact up to the final double-precision sums (twists: exact rational traces).
   Each cell reports the bound max_h (2 err_h |D_h| + err_h^2)/C, with err_h = (n_cols u + 5e-12) sum |terms|.
10. **Freezing of outputs.** eb_decide.py refuses to run unless OUTPUTS_MD5.txt lists every cell file with a matching md5.
    That manifest is written immediately after the grid finishes, before any fit.

## 10. bb Addendum 6 section 3, the replacement rule (VERBATIM from REVIEW_E_B_PROTOCOL.md md5 09a284f85e606883188f24889cff9542, lines 404-418)

**REPLACEMENT RULE (replaces Add.5 D1's R-term bullet and the "7 of 8" clause).**

Let L1 = [(0,0), (0,2), (2,0), (2,2)] and L2 = [(1,0), (0,1), (0,3), (1,1), (1,2), (1,3), (2,1), (2,3), (3,0), (3,1), (3,2), (3,3)].

- **Family j, for j = 0..11**, uses h9 = (2, 0) for every row. Rows of square class 1 take h4 = L1[j mod 4]; other rows take
  h4 = L2[j]. Twists are by the literal formula.
- **j = 0 is the main family (T1)**, unchanged. j = 1..11 are the R-terms. Together they cover every distinct term of every row.
- **Twist check before the re-freeze.** eb_twist's literal-versus-implementation check covers all (h9 = (2,0), h4) pairs used, on
  300 random pairs each, with maximum error ≤ 1e-10.
- **The combined verdict:**
  - COLUMN-LENGTH if ANY of the 12 families is COLUMN-LENGTH;
  - CANCELLATION if family 0 is CANCELLATION, AT LEAST 10 OF THE 11 R-terms are CANCELLATION, and none is COLUMN-LENGTH;
  - otherwise INCONCLUSIVE.
- **Unchanged:** VOID, D2, T3, the cube completion, p1 and p2 all stay on family 0, and every threshold and grid pair is unchanged.
- **The 8 h9 families** need not be run. They may be kept as a REPORTED identity check, which they pass trivially.

**Implementation at the v1.5 freeze (agent).** Families j = 0..11 are computed in every cell, with h9 = (2,0) and h4 =
L1[j mod 4] (rows of square class 1) or L2[j] (other rows), using the literal twist. The eight h9 families of Add.5 are kept
only as a REPORTED identity check, labelled h9id1..h9id8. Each uses h9 in {(2,3), ..., (8,6)} with the Add.5 h4 rule. The
check reports max_h | |D_h|^2 - |D_h^fam0|^2 | / C, and it carries no verdict weight. The pre-run checks add a
pairwise-distinctness test of the 12 families: for every pair, max_h | |D_i|^2 - |D_j|^2 | / C must be above 1e-6, at an
OFF-grid cell. They also add the identity test of the h9 families at the same cell: that maximum must be at most 1e-12.
