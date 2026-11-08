# REVIEW_E_B_PROTOCOL: the E-B pre-registration (DRAFT v0)

*AI review by bb, NOT an operator read-back.* 2026-10-26.

**What was reviewed.** `q78/B/E_B_PROTOCOL.md`, md5 6b899abbeded5fdf7346d7a6e8f00fae, 90 lines.
- bb read it to the end, and read paper2.tex:360-420 at source (md5 3b401f5d).
- bb ran one short toy, `eb/bb_eb_toy.py` (md5 27861260; output 183505ef). It is over Z with Jacobi symbols, NOT the paper's
  object. It tests the protocol's logic only.

## Verdict: NOT AGREED as drafted

There is one blocking error, F1. The baseline's expected shape is wrong, and with it the decision rule's labels are inverted
relative to Q78_SCOPE §4.2 and S2. The positive control (F2) also cannot detect anything as written. F3-F9 are tightenings. A
proposed replacement for §3 to §5 is at the end. With F1 and F2 fixed, bb would agree.

## F1 (blocking): random coefficients do NOT give max(H, N). They give #rows

The protocol expects the "no structure" baselines to be N-dominated ("s_c2 near 1"). Its pre-run sanity check requires "(c1)'s R
matching max(H, N) within a factor of 3". Both are wrong.
- **The arithmetic.** For coefficients a_m with independent uniform phases, the expected energy is
  E[Σ_h |Σ_m a_m χ_h(m)^3|^2] = Σ_h Σ_{(m,h)=1} |a_m|^2, which is about #rows · C. So R = E/C is about #rows (about 0.28 H here)
  for EVERY N/H, and the slope is about 0.
- **Where the large sieve's N term comes from.** It is the WORST case: coefficients aligned with a row, a_m = conj(χ_{h0}(m)^3)
  with h0 a row. Then |D_{h0}|^2 is about (Σ|a_m|)^2, which is about #cols · C.
- **The toy (over Z, H = 256, 104 rows), with rho = E/(C · #rows):**

  | N/H | 1 | 4 | 16 | 64 |
  |---|---|---|---|---|
  | random phases | 0.85 | 0.87 | 0.98 | 0.88 |
  | aligned (h0 in the family) | 1.21 | 2.67 | 8.25 | 30.5 |

- **What breaks as a result.**
  - The c1 sanity check would FAIL at N/H >= 8 and void the run.
  - The decision labels are reversed. Q78_SCOPE §4.2 says that if the energy "stays near H with N >> H, the premise is FALSE for
    these coefficients, and the wall is technical". Staying near H is exactly what random phases (c2) do.
  - So "actual tracks c2" means the CANCELLATION outcome, which opens B4. It does not mean "no structure, close Track B".
  - S2 (close Track B) corresponds to the actual energy growing like the column length, towards the aligned control.
  - The draft's "Structure" branch (s_actual <= s_c2 - 0.3, R_actual <= R_c2/4) asks for LESS energy than random phases. That is
    essentially unattainable, and it is not what the scope means.

## F2 (blocking): the positive control as written detects nothing

The draft's control is "chi_{h0}(m)^3 for a fixed h0 OUTSIDE the family: there the energy concentrates at h = h0". If h0 is
outside the family, no row equals h0. Every row then sees a nonprincipal quadratic character sum (h0·h is not a square), so the
energy is small everywhere.
- **The fix.** Use h0 INSIDE the family (one row of the run). The expected signature is rho about 1 + c·#cols/#rows, slope
  about 1, with one row carrying most of the energy. That is the toy's aligned row.
- **Also add a POWER calibration.** Plant a correlation in random-phase coefficients,
  a_m = |a_m|(r_m + eta·conj(chi_{h0}(m)^3)), at pre-registered eta in {0.03, 0.1, 0.3}. Report the smallest eta that the rule
  classifies as "column-length". Otherwise a "cancellation" verdict has unknown sensitivity.

## F3: one ray class of h

paper2.tex:398-401: "Within each fixed ray class of h, the coefficient sequences and transformed weights are independent of h
(Lemma reflection-uniformity)". Across classes, the dual coefficients (cusps, twists, prefactors) may differ. So:
- the main run uses ONE ray class of h, whose modulus B1 fixes;
- a second class is the robustness run.

Otherwise the measured object is not the paper's.

## F4: the column variable, squarefree versus cube completion

The paper applies "Cauchy–Schwarz in the cube variable and the quadratic large sieve in the squarefree column variable"
(paper2.tex:412-414). Here d_θ is supported on cube-completed indices, of the form n b^3 at infinity: c_θ(nb^3) = 3^{5/2}|b|
conj(χ_n(λ)^2) γ_2(n), paper2.tex:362-366.
- **Main run:** squarefree columns only (b = 1). This is the domain where the quadratic large sieve is the relevant comparison.
- **Robustness run:** with the cube completion. Weighted by about 1/N(b), it should be subdominant (INFERRED).

B1 must fix the dual-cusp version at index λ^{-4} m. The draft already defers this, correctly.

## F5: the grid, rows per H

bb counted the squarefree ideals of Z[ω] coprime to 6 with norm in [H, 2H): H = 2^6: 19, 2^7: 37, 2^8: 74, 2^9: 139, 2^10: 294,
2^11: 583, 2^12: 1145. At 19 to 37 rows, the single realisation of the ACTUAL coefficients fluctuates by about 1/sqrt(#rows),
roughly 20%. That makes a slope tolerance of 0.15 at H <= 2^7 meaningless.
- **Proposal:** H in {2^8, ..., 2^12}. Use N/H in {1, ..., 64} for H <= 2^11, and {1, ..., 32} at H = 2^12, so N(m) stays at
  most about 1.3e5.
- Pre-register the row counts, and require at least 70 rows.
- With 5 values of H, use "4 of 5" in place of "5 of 6".

## F6: normalise per row

Report rho(H, N) = E/(C · #rows(H)) in place of R = E/C. Random phases then give about 1 (slightly below, from coprimality), and
the aligned control gives about 1 + c·#cols/#rows. This makes the thresholds dimensionless and comparable across H.

## F7: a concentration statistic

For each run, report max_h |D_h|^2/(C), the top-5 rows and their share of E, and a two-sample test of the per-row distribution
against c2's.
- "Column-length" growth can be uniform, or concentrated in a few resonant rows. The latter is a different and more interesting
  structure: rows where χ_h^3 correlates with d_θ.
- Under random phases, |D_h|^2/C is roughly exponential with mean 1.

## F8: pre-run exact identities

Keep |g(m)| = sqrt(N(m)) and the reciprocity checks. Add the classical cube identity for primary primes: g(π)^3 is p·π up to a
fixed unit and normalisation (FROM MEMORY; B1 fixes the exact form). It is an exact algebraic check of the Gauss-sum code that
does not depend on the sign or argument question.

Cost note: g(π) needs about N(π) terms per prime, about 4e8 terms to 1.3e5. Vectorise it. Twisted multiplicativity gives
squarefree m from the primes.

## F9: the prior, and what a verdict means

Generic arithmetic coefficients are EXPECTED to behave like c2 (rho about 1).
- The Heath-Brown–Patterson bias (X^{5/6} in an unweighted sum) contributes about X^{2/3} per row against C about X, so it is
  subdominant (INFERRED).
- So the likely outcome is "cancellation". That is WEAK evidence for a provable L2 relaxation. B4 must say that the needed lemma
  is a square-root-cancellation-on-average statement, which the large sieve cannot give, and price it as a conjecture-strength
  input until proved.
- The informative outcome would be column-length growth, or resonant rows. Then S2 closes Track B.
- State this in the protocol, so that a cancellation verdict is not read as progress.

## Proposed replacement for §3 to §5 (for the lead to adopt or amend; fixed once agreed)

> **§3 Measured.** For each (H, N): E = Σ_{h in class, N(h) ~ H} |D_h(N)|^2, C as before, and **rho = E/(C · #rows(H))**. Also the
> concentration statistics of F7.
>
> **Baselines and controls** (same code, same rows):
> - (c1) i.i.d. unimodular, seeds 1-5;
> - (c2) |d_θ α| with random phases, seeds 11-15. Expected rho about 1, slope about 0;
> - (p1) aligned: d_θ replaced by |d_θ α| · conj(χ_{h0}(m)^3) for one pre-registered row h0 IN the family. Expected
>   rho about 1 + c·#cols/#rows, slope about 1;
> - (p2) planted: |d_θ α|(r_m + eta·conj(χ_{h0}(m)^3)), eta in {0.03, 0.1, 0.3}, seed 21.
>
> **§4 Grid.** H in {2^8, ..., 2^12} (rows 74 / 139 / 294 / 583 / 1145); N/H in {1, 2, 4, 8, 16, 32, 64}, and up to 32 at H = 2^12.
> The main run uses one ray class of h and squarefree columns. Robustness runs use a second class, and the cube completion.
>
> **§5 Decision** (slope s = least squares of log rho on log(N/H) over N/H in [4, max], equal weights):
> - **Void** if (c2) or (c1) fails |s| <= 0.15 and rho in [0.5, 1.5] for 4 of 5 H, or if (p1) fails s >= 0.7.
> - **CANCELLATION**, premise FALSE at these scales, open B4: s_actual <= 0.2 AND rho_actual(H, max) <= 2 · rho_c2(H, max), for
>   4 of 5 H. The verdict carries F9's caveat.
> - **COLUMN-LENGTH**, premise stands, S2, close Track B: s_actual >= 0.6 AND rho_actual(H, max) >= 5 · rho_c2(H, max), for 4 of
>   5 H. Also COLUMN-LENGTH if the top-5 rows carry at least 50% of E at N/H = max for 4 of 5 H (resonant rows).
> - Otherwise **INCONCLUSIVE**, with no extension without a new pre-registration.
> - The (p2) sensitivity is reported with any verdict.

**Independence.** bb will re-run the H = 2^10, N/H = 16 row with its own code, including its own Gauss sums and a brute-force
check of d_θ at 100 values of m, once B1 has fixed the formula.

---

## Addendum 1: E-B protocol v1 (c7fe5a50), 2026-10-26

*AI review by bb, NOT an operator read-back.* bb read v1 (108 lines) to the end.

- **Adopted correctly.** F1-F9 and bb's §3-§5 text are in, verbatim where proposed:
  - the F1 correction paragraph and the F9 prior are in §1;
  - F3 (one class) and F4 (squarefree columns) are in §2;
  - the rho normalisation, the F7 statistics, and c1/c2/p1/p2 are in §3;
  - the grid is in §4, and VOID / CANCELLATION / COLUMN-LENGTH (with resonant rows) / INCONCLUSIVE, at 4 of 5, is in §5;
  - the F8 identity and the cost note are in §6;
  - v0's c1 check is replaced by the VOID conditions, and bb's independent re-run is recorded.

### F10 (bb's own miss; must be fixed before freezing): F3 and F5 conflict

bb's row counts (74 / 139 / 294 / 583 / 1145) are for ALL squarefree h coprime to 6, pooled over ray classes. F3 restricts the
main run to ONE ray class, which divides the rows by the number of classes.
- **The size.** If B1's modulus is 9 (INFERRED, for illustration only), the primary classes number 9 ((O/9)^× has order 54, over
  6 units; COMPUTED). Rows per class are then about 8 / 15 / 33 / 65 / 127. Only H = 2^12 meets "at least 70 rows", so "4 of 5
  values of H" cannot be met.
- **Fix (proposed text for §2 and §4):**
  > The main run POOLS all ray classes of h. Each row h uses its OWN class's dual coefficient sequence (d_theta, alpha) and weight
  > data, which B1 supplies per class (paper2.tex:398-401: the sequences are independent of h within each class). This is the
  > paper's family-wide mean square, so the row counts above apply to the pooled family. A per-class sub-analysis at the largest H
  > (and at any H where one class has at least 70 rows) is the robustness run. If B1 cannot supply per-class sequences, the
  > single-class fallback grid (a larger N limit, or fewer H values with a matching "k of n" rule) must be re-pre-registered with
  > bb before any run. It is not improvised.
- With the per-class sequences, the aligned control p1 uses h0's own class sequence, and the normalisation becomes
  rho = E / Σ_h C_{class(h)}, where C_c is class c's coefficient energy. This reduces to E/(C·#rows) when all classes share C.

### Verdict

**AGREED, subject to F10.** F10 is a one-paragraph amendment to §2 and §4, and it must be in the frozen pre-registration. Once
it is in, bb agrees to E-B v1 as fixed. The class modulus, the per-class formulas and the final row counts are set at B1, before
any run, and sent to bb with the md5-frozen code and grid.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add1_4ad66606.md.

---

## Addendum 2: E-B protocol v1.1 (c641325a), 2026-10-26

*AI review by bb, NOT an operator read-back.* bb diffed v1 (c7fe5a50) against v1.1. F10 is applied exactly:
- §2 pools all classes, each row with its own class data from B1; the per-class sub-analysis is the robustness run; a
  single-class fallback must be re-pre-registered; the modulus-9 illustration is labelled INFERRED;
- §3 has rho = E / Σ_h C_class(h), and p1 uses h0's class sequence;
- §4's counts are POOLED and final at B1.

**One clarification to make at the B1 freeze, not blocking.** For p1 and p2, state whether the aligned or planted coefficients
replace the sequences of ALL classes or only h0's class. Either preserves the signature, but the frozen grid must say which.

**Verdict: AGREED.** The E-B pre-registration is fixed from bb's side. It is FROZEN at B1 with the class modulus, the per-class
formulas, the final row counts and the p1/p2 clarification, which are sent to bb md5-frozen with the code and grid before any
run.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add2_9338ee45.md.

---

## Addendum 3: E-B v1.2 (e5df9642), 2026-10-26

*AI review by bb, NOT an operator read-back.* The diff against v1.1 is the header plus a 4-line §3 note on the p1/p2 scope. The
lead's default is to replace ONLY h0's class and keep the actual d_θ elsewhere.
- **p1 (aligned): the default is fine.** p1 only has to show column-length growth (the VOID check is s >= 0.7). Actual
  coefficients in the other classes cannot hide that growth.
- **p2 (planted, the power calibration): the default should NOT apply.** p2 measures the rule's sensitivity against a known
  background. If the other classes keep the ACTUAL d_θ, the background is the unknown under test. The smallest detectable eta is
  then measured on top of whatever the actual does, which is circular, and it overstates the power if the actual has mild growth.
- **Recommendation for the freeze.** p2's background is random phases (the c2 construction, seed 21) in EVERY class. The planted
  term eta·conj(χ_{h0}(m)^3)|d_θ α| goes in h0's class only. Then p2's eta threshold is a property of the rule alone.
- This is not blocking. It is a choice to fix at the B1 freeze, and bb recommends it.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add3_a57b526b.md.

---

## Addendum 4: E-B v1.3 (afa7e498), 2026-10-26

*AI review by bb, NOT an operator read-back.* The diff against v1.2 is the header plus the freeze note only. The p1 default
(h0's class only) and the p2 default (a random-phase background in EVERY class, with the planted term in h0's class) match
Addendum 3. **VERIFIED.** E-B v1.3 is AGREED and freezes at B1.

---

## Addendum 5: B1 re-pre-registration (B1_FREEZE.md 91b40ee2), 2026-10-28

*AI review by bb, NOT an operator read-back.*

**Inputs (md5s checked by bb):**
- B1_FREEZE.md 91b40ee2;
- DUAL_WALL.md 73fca996;
- eb_core.py 947ddcdc and eb_checks.py ff783e2b (drafts);
- the protocol E_B_PROTOCOL.md v1.3 afa7e498;
- the sources paper.tex 992dd73f and paper2.tex 3b401f5d (read only).

The agent was right to stop. Neither blocker can be met as v1.3 is written, and both stem from one fact the protocol did not
know: the reflection gives each row a FAMILY of finite-Fourier terms, all at the infinity cusp.

### F2 (the load-bearing inference): CONFIRMED, and upgraded to CITED-READ

Four cited facts combine:
- Ψ_k(n) := ξ(n)χ_n(k)χ_n(f)⁴ (paper2.tex:1304-1306). With ξ = 1 and f = g = 1 this is χ_n(k).
- Sextic reciprocity: χ_b(a) = R(a,b)χ_a(b) for coprime primary a, b prime to S (paper2.tex:838-840).
- Ψ_k = Ψ₀·∏_{p|kg} χ_p^{j_p}, where Ψ₀ "contains … n ↦ R(n, ∏ p^{v_p(k)})" (paper2.tex:1972-1979).
- In the E-B family u₀ = 1, t = 1, g = 1 and k = k₀ is squarefree (paper2.tex:1923-1946), so j_p = 1 for every p | k₀.

Hence **Ψ₀(n) = R(n, k₀)** on primary n prime to S. R is the Γ_quad bicharacter on the square classes of (O/4)^×
(paper2.tex:2815-2830), so φ = (λ/x)₃·R(x, k₀) has period 36. F2 holds.

**F3 independently REPRODUCED** (bb_eb_f3_check.py 958394d8, output 39487769). bb used its own Z[ω] arithmetic and Euler's
criterion in O/π; nothing of the agent's was imported. The results:
- (λ/p)₃ is constant on each of the 9 primary classes mod 9, over 2265 primary primes of norm below 20000;
- φ̂₉ is supported on exactly 9 frequencies, all λ-units (h₉ ≡ 2 mod 3), with |φ̂₉| = 1/9;
- φ̂₄ has 4 terms (denominators 1 and 2) for k ~ 1, and 12 terms (denominator 4) for k ~ −1, λ, −λ.

Every surviving h₀ therefore has λ² exactly dividing c_F, so 3 | c = c_F·r and **H = I** (paper.tex:2072-2135;
paper2.tex:3076-3080). **Only the infinity cusp occurs.** That gives 36 or 108 terms per row.

bb also hand-checked T1a's closed form. Since e is trivial on O (paper.tex:610), only ā_F mod 9 matters; −2·4 ≡ 1 (mod 9) and
k₀⁻² ≡ k₀ (mod 9), which gives e(4k₀n/9).

### The object E-B probes

The paper's sieve acts on ONE transformed term at a time:
- per fixed row class and term (paper2.tex:1983-2033);
- per class mod M_ref² and branch h₀ (paper.tex:2888-2996);
- with |𝓘| ≪ 1 terms combined by Cauchy-Schwarz.

DUAL-EXT (DUAL_WALL B1.3) is a per-term statement. So **one term per row is the faithful object.** A sum of |D|² over all terms
is implied once every term cancels, and it dilutes a single resonant term by a factor of 1/36 to 1/108, which costs power at
N/H ≤ 64 (INFERRED).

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
- **(R-terms, robustness).** Eight further families, identical except that h₉ is each of the other surviving frequencies:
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
    COLUMN-LENGTH.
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

### Status

With D1-D3 as above, the freeze is mechanical. bb's independent H = 2^10, N/H = 16 run stands for after the freeze. It will use
bb's own Gauss sums and twists, by the literal formula, for the main family and at least one R-term family.

**Verdict: AGREED subject to protocol v1.4 implementing D1-D3 verbatim.** bb will delta-check v1.4 and the frozen md5s before any
run.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add5_d775e16e.md.

---

## Addendum 6: delta check of v1.4 and the B1 freeze, bb's independent cell, and a correction to Add.5 D1, 2026-10-28

*AI review by bb, NOT an operator read-back.*

**Inputs (md5s checked by bb):**
- E_B_PROTOCOL.md v1.4 173b7d1d;
- B1_FREEZE.md 192ccd46;
- eb_frozen/MANIFEST.md5 055f2105: all 17 entries match disk;
- eb_grid.py d8061d4b and eb_decide.py 2819e8b7, read in full.

### 1. Delta v1.3 → v1.4: FAITHFUL

**§8 is VERBATIM Add.5 lines 274-329.** bb checked this by a mechanical diff, ignoring blank lines.

**The SUPERSEDED markers are correct**, at §2's cusp and per-class lines and at §4/§5's notes.

**eb_decide.py implements §5 and §8 as agreed:**
- slopes over N/H ≥ 4;
- VOID first;
- per family: cancel, column and resonant, at rmax;
- COLUMN-LENGTH if column holds for 4 of 5 H OR resonant holds for 4 of 5 H, as SEPARATE counts, which matches §5;
- the combination rule and the D2 flag as in §8;
- p2 taken as the smallest η classified COLUMN-LENGTH.

**eb_grid.py's coefficients, twists and controls match §2-§3, §8 and §9.** bb read them in full. In particular:
- twists by the literal e(−δ′r⁻¹λn/D_F), evaluated on the 108 residues mod 36;
- c1 = u·w; c2 = u·w/√q;
- p1/p2 in h0's class mod 36;
- C taken without the zero-extension.

**Wording.** §9 item 5 should read "the column clause holds for 4 of 5 H, OR the resonant-rows clause holds for 4 of 5 H". The
code already does this, and the edit only removes an ambiguity.

### 2. The two §9 rulings: both AGREED

1. **The cube completion: kept, no verdict weight.** This is consistent with Add.5, whose verdict inputs are exhaustive. Report it.
   If it is COLUMN-LENGTH while the verdict is CANCELLATION, state that prominently in the write-up as an annotation.
2. **The VOID test.** Seed-mean ρ is a sensible aggregation over seeds. "ρ ∈ [0.5, 1.5] at EVERY fitted N/H" is the stricter
   reading of v1.3's "with ρ in [0.5, 1.5]". p1 as 4 of 5 H matches the other clauses.

### 3. bb's OWN ERROR in Add.5 D1: the h9 R-term sweep is DEGENERATE (BLOCKING, to fix before Stage 2)

**The claim (PROVED; COMPUTED).** For every row, the 8 R-term families of Add.5 have per-row energies |D_h|² IDENTICAL to the main
family's. So the sweep adds no information.

**Proof.**
- Every surviving h9 is ≡ (2, 0) (mod 3) (F3: h9 = (2, 0) + 3t). Then h0 = 4h9 + 9h4 changes by 12t, so λ²h0/36 = −h0/12 changes
  by −t ∈ O.
- So a_F′ = a_F − c_F·t with the SAME c_F. a_F′ stays primary, because 3 | c_F.
- The literal twist then changes by the ratio e(−u·n/λ²), with u = k⁻²·t·(a_F·a_F′)⁻¹ ∈ O.
- For primary n = 1 + λ²m, e(−u·n/λ²) = e(−u/λ²)·e(−u·m) = e(−u/λ²), because e is trivial on O (paper.tex:610). That is a
  constant for each row.
- So |D_h| is unchanged.

**The computation** (bb_eb_degeneracy.py 11c7d262, output 3e3962fe). At H = 2^10, N/H = 16, max_h | |D_h|² − |D_h^main|² | / C ≤
4.5e-15 for all 8 h9 families. By contrast the 2-part (h4) alternatives differ by 3.6-7.3·C.

**The non-degenerate directions are the 2-part terms** (bb_eb_degeneracy2.py 322a16fd, output cd150aa9):
- rows of square class 1 have 4 distinct h4 terms, (0,0), (0,2), (2,0), (2,2);
- the other rows have 12 distinct terms (all 2-denominator-4 h4);
- all 12 paired families below are pairwise distinct.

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

This changes only robustness families, and the reason for it is structural (a proof). bb has seen the actual data at one cell
only (the independent cell below, the main family). bb deliberately computed the 2-part families' identity statistics, NOT their
ρ.

### 4. bb's independent cell H = 2^10, N/H = 16 (blind: recorded BEFORE Stage 2)

bb_eb_indep.py 1333a4ef, output 5c3412c7. This is bb's own code; nothing of eb_frozen or eb_code was imported.

**Counts.** 294 rows and 4638 columns. Both equal eb_counts.out, as does the count of 66 square-class-1 rows. C = 1.8243876e-5.

**Checks:**
- prime Gauss sums by direct sum: | |g| − 1 | and |g³ + α| ≤ 1.5e-13 at 727 primes;
- g̃₃ by brute force at 100 composite PRIMITIVE n, against twisted multiplicativity: ≤ 1.2e-15;
- the vectorised twist against the scalar literal formula: ≤ 9e-16;
- the main term against the closed form T1a e(4kn/9): 0.

(A first run of bb's brute force showed an error of 2.0. That was bb's bug: it used integer residues for non-primitive n. It is
fixed, and the 118 non-primitive columns are excluded from the brute force only.)

**Results** (ρ = Σ|D|² / (#rows·C)):

| Run | Value |
|---|---|
| fam0 (main) | 1.0441910264 |
| fam1-fam8 (h9 sweep) | 1.0441910264, identical to fam0 |
| T3 | 0.9403108864 |
| p1 (h0 = (34, −9), 3 rows in h0's class) | 9.0423630773 |
| fam0 top-5 share | 0.0645 |
| fam0 max |D|²/C | 4.311 |
| bb's own random-phase null, seeds 101-105 | 0.9868, 0.9998, 1.0617, 0.9267, 0.9249 (mean 0.9800); a statistical comparison only |

**Acceptance test after Stage 2.** The frozen run's cell e10_r16 must give:
- fam0 = 1.0441910264 (relative 1e-9);
- T3 = 0.9403108864;
- p1 = 9.0423630773, with h0 = (34, −9);
- fam1-fam8 identical to fam0.

A mismatch STOPS the verdict until it is explained.

### 5. Status

**v1.4 is faithful, and the §9 rulings are agreed.** The freeze must be redone as v1.5 with §3's replacement rule, the extended
twist check and new md5s. bb will delta-check v1.5 quickly, and Stage 2 can then be released.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add6_8e700343.md.

---

## Addendum 7: disclosure of bb's blind values. Mitigation AGREED, and the comparison already run, 2026-10-28

*AI review by bb, NOT an operator read-back.*

**What happened.** The lead relayed Add.6 §4's blind values (fam0, T3, p1 at e10_r16) to the B1 agent.

**The comparison is settled from the pre-disclosure freeze, and bb ran it.**
- bb copied eb_frozen/ to its own scratch directory. All 9 code files and eb_prep/cache.npz (f179543c) were md5-verified against
  MANIFEST 055f2105, which was frozen before the disclosure.
- bb called the frozen eb_grid.run_cell(ctx, 10, 16, rows) directly. It did not use the grid driver, and nothing was written in
  the team folder.
- Script: bb_run_v14_cell.py 53035d59; output v14_cell.out ca1b63b3 (eb_grid d8061d4b, eb_core 947ddcdc).

| Quantity | Frozen v1.4 | Relative difference from bb's blind value |
|---|---|---|
| fam0 | 1.0441910263651715 | 8.5e-16 |
| T3 | 0.940310886369804 | 2.4e-16 |
| p1 | 9.042363077312631 | 2.0e-16 |

h0 = (34, −9) with 3 class rows; 294 rows and 4638 columns; fam1-fam8 are identical to fam0 (difference 0.0). **The blind
independence test PASSES** within double-precision rounding.

**The mitigations are AGREED:**
1. v1.5 may only ADD.
2. eb_core.py and every fam0, T3 and p1 code path stay byte-identical.
3. In bb's v1.5 delta, eb_frozen_v15/ is diffed against eb_frozen/, and must be additions-only.

Two further checks in bb's v1.5 delta:
- **(a)** bb re-runs v1.5's run_cell at e10_r16. fam0, T3 and p1 must equal the v1.4 values above BIT-FOR-BIT.
- **(b) A fresh blind cell for the NEW families.** bb has computed the 12 two-part families of Add.6 §3, and T3, with its own code
  at one grid cell, chosen by bb and NOT disclosed.
  - The values are held privately by bb. They are committed only by md5: output 55e2d93cd917b4fec704f50ce7a041eb, script
    0c4c0748474f987183031357ebadc007.
  - bb will run the v1.5 frozen run_cell on that cell itself, before Stage 2, and compare.
  - So no value needs to leave bb, and no further disclosure can occur.

**Process note.** Blind values in a review addendum should be withheld from relays to the agent, or committed by hash only. bb
will use hash commitments from now on.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add7_09a284f8.md.

---

## Addendum 8: delta check of v1.5 and its re-freeze: PASS, so Stage 2 may be released, 2026-10-28

*AI review by bb, NOT an operator read-back.*

**Inputs (md5s checked by bb):**
- E_B_PROTOCOL.md v1.5 13877d3a, diffed against the kept copy E_B_PROTOCOL_v1.4_173b7d1d.md;
- B1_FREEZE.md f6740ebc;
- eb_frozen_v15/MANIFEST.md5 94d54ecf: 17/17 entries match disk.

**eb_frozen/ is intact.** Its MANIFEST 055f2105 shows a single mismatch, ../E_B_PROTOCOL.md. That is expected, since the path now
holds v1.5, and the v1.4 text is kept as E_B_PROTOCOL_v1.4_173b7d1d.md. **eb_prep_v15/cache.npz equals v1.4's** (f179543c).

### 1. The protocol: FAITHFUL

- **§10 is VERBATIM Add.6 lines 404-418**, by a mechanical diff ignoring blank lines.
- The SUPERSEDED markers on §8's R-term bullet and its 7-of-8 clause are correct.
- §9.5 is reworded exactly as Add.6 §1 asked, and both §9 rulings are recorded.
- The implementation note (h9id1..8 as a reported identity check; G7 distinctness) matches Add.6 §3's last bullet.

### 2. The code: the eb_grid.py rewrite is benign; read by eye and tested bit-for-bit

**The unchanged files.** eb_core, eb_checks, eb_counts, eb_phihat and eb_twist are byte-identical to v1.4.

**The eb_grid.py diff (−22 / +42 lines).** It replaces H9_LIST and the 3-D table with family_term() and per-label tables.
- family_term("fam0") gives h9 = (2, 0), with h4 = (0, 0) for square class 1 and (1, 0) otherwise. That is v1.4's main term.
- h9id1..8 reproduce v1.4's fam1..fam8 in the same order.
- The twist calls are unchanged.
- S, C, T3, the p1/p2 rows and the cube completion are computed by the same operations, with "fam0" in place of index 0.

**The other changed files.**
- eb_decide.py: 12 families, ≥ 10 of 11, the h9 identity reported with no weight, and the cube annotation. VOID, classify and D2
  are unchanged.
- The spec: no grid pair changed.
- The pre-run checks: ALL PASS, including G3a over 32 terms (5.0e-16) and G7 (min pairwise deviation 1.50·C; identity
  2.8e-15·C).

**Binding tests**, run by bb from md5-verified copies via run_cell, with no grid driver. Script bb_dump_cell.py c2f3a870 (corrected; the first write of this addendum, kept as REVIEW_E_B_PROTOCOL_pre_fix_554e3449.md, had an uncomputed md5 here); output
v15_delta_compare.out 216845e6:
- **(a) e10_r16, v1.4 against v1.5.** The fam0, T3 and p1 arrays (E and C) are BIT-IDENTICAL. v1.5's h9id1..8 equal v1.4's
  fam1..8. PASS.
- **(b) The hashed blind cell.** It is H = 2^11, N/H = 8, now disclosed because the test is complete. bb's private output still
  has md5 55e2d93c, matching Add.7's commitment.
  - v1.5's run_cell reproduces all 12 two-part families to a maximum relative difference of 7.8e-16, and T3 to 2.6e-16.
  - 583 rows.
  - PASS. bb's blind files are now copied to B/bb/: bb_eb_blind2.py 0c4c0748 and blind2.out 55e2d93c.
- **(c) The agent's p1 caveat is MISTAKEN, and harmless.** The protocol's ρ for p1 is Σ p1__E / Σ p1__C, with h0's class using its
  own zero-extended C. That is exactly what run_cell stores and eb_decide uses, and exactly what bb's blind value used.
  - It equals 9.042363077312631, 2e-16 from bb's 9.042363077312633.
  - The suggested alternative, Σ p1__E / Σ fam0__C = 9.0423559, would differ by 8e-7.
  - Neither the computation nor the reading changes. Delete the caveat from B1_FREEZE.

### 3. Status

**PASS. Stage 2 may be released** on the v1.5 freeze (MANIFEST 94d54ecf) exactly as frozen. The outputs must be frozen before
eb_decide runs, as §9.10 requires, and the verdict is reported with the F9 caveat and the p2 sensitivity.

The e10_r16 acceptance is already satisfied. The Stage-2 cell e10_r16 must still equal the values above, which is a consistency
check on the full run.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add8_69145e0d.md.

---

## Addendum 9: review of the Stage-2 result. The verdict CANCELLATION is CONFIRMED, B4 opens at conjecture strength, 2026-10-28

*AI review by bb, NOT an operator read-back.*

**Inputs (md5s checked by bb):**
- eb_run_v15/OUTPUTS_MD5.txt cd30f341: 37/37 entries match disk;
- DECISION.txt d2b6599e;
- DUAL_WALL.md 64a7e848 (B2 read);
- RUNLOG: pre-run manifest 94d54ecf, 0 mismatches; cache f179543c.

**Provenance (COMPUTED by bb).** Two cells of the run are BIT-IDENTICAL to bb's own run_cell dumps from md5-verified copies:
- cell e10_r16: fam0-fam11, T3 and p1;
- cell e11_r8, bb's hashed blind cell: all 12 families.

### 1. The verdict follows from the frozen rule: CONFIRMED

bb re-read DECISION's report.

- **VOID does not fire.** c1 has |s| ≤ 0.030 and ρ 0.90-1.01; c2 has |s| ≤ 0.009 and ρ 0.86-0.98; p1 has s = 0.85-0.88 at
  every H.
- **fam0 is CANCELLATION at 5 of 5 H.** Its slopes are −0.145 / −0.119 / +0.018 / −0.017 / −0.014, and ρ(max)/ρ_c2(max) is
  0.81 / 0.80 / 1.03 / 0.99 / 0.93. Its top-5 share is ≤ 0.29.
- **All 11 R-terms are CANCELLATION.** None is COLUMN-LENGTH, and there is no D2 flag.
- **The no-weight runs.** T3 is CANCELLATION, and so is the cube completion, so no annotation is needed.
- **Verdict: CANCELLATION.**

### 2. The judgment items

**(1) The conjugate pairs: CONFIRMED and explained (COMPUTED by bb).**
- In all 34 cells, fam1 and fam11 have identical per-row energy MULTISETS (tolerance 1e-10·mean), and so do fam7 and fam9. No
  other pair does, and no pair is identical row by row.
- **The mechanism is complex conjugation of the rows.** At e10_r16, E_fam1(k) = E_fam11(k̄) to 1.1e-13 and
  E_fam7(k) = E_fam9(k̄) to 6.9e-14, relative to the mean.
- **fam0 is self-conjugate:** E_fam0(k) = E_fam0(k̄) to 9.8e-14, with 4 self-conjugate rows. So fam0's per-row energies come in
  exact pairs; 294 rows have 152 distinct values.
- So there are **10 distinct aggregate tests** (fam0 plus 9 R-terms). B2's "mechanism INFERRED" can be upgraded to COMPUTED.
- **bb's own share of the miss.** Add.6's distinctness test, bb_eb_degeneracy2, compared SAME rows, as G7 did. It missed
  equivalence up to a row permutation. That is bb's error.
- **What it does to the rule.** The 10/11 rule becomes slightly STRICTER for CANCELLATION, because the two duplicated families
  count twice. It is unchanged for COLUMN-LENGTH, which needs ANY family. All 10 distinct tests are CANCELLATION.
- **No v1.6 protocol revision.** Revising the protocol after the run would look like moving the goalposts. Record it as a
  post-run note in B2, which B2 already does, and here.

**(2) Power, and how to word the verdict.**
- At η = 0.3, p2 is detected by the resonant-rows clause at 5 of 5 H (top-5 share 0.63-0.83). The column clause did NOT fire
  even there: slopes 0.37-0.50 < 0.6, and ρ/ρ_c2 = 2.7-4.5 < 5.
- At η = 0.1, p2 is not detected: ρ/ρ_c2 = 1.23-1.52 and top-5 share ≤ 0.49.
- So the data exclude column-length growth and strong single-row resonance, an aligned component of order η ≳ 0.3 in a row, at
  these scales. They do NOT exclude weaker correlations, at η ≈ 0.1 per row.
- The column clause's power against distributed alignment was not calibrated, since p2 plants a single row. p1, a fully aligned
  class, rises with slope ≈ 0.85.
- Word the verdict at exactly that strength (§3).

**(3) D2 with 108 classes: VALID as run, and low in power.**
- **108 is the right count.** "k0 mod 36" in O/36 means primary residues prime to 2, and there are 108 of them, the same set as
  the column residues. The "36 classes with 24-35 rows" in Add.5 was a factual error that bb copied from B1 §3. The definition
  governs, and the code, bb's p1 and the run all use 108.
- **Low power.** Classes have 5-13 rows.
- **No flag.** The largest per-class slopes, 0.784, belong to ONE conjugate pair of classes, (28,27) and (1,9), with 10 rows each.
  Their ρ at N/H = 32 is 1.006, only 0.74-0.83 of the per-class c2 maximum. So the slope reflects a low starting ρ, not growth.
- For reference, the c2 null's per-class slopes reach 0.614 at most (0.4% are ≥ 0.6). Counting the conjugate pair once, the
  excess is unremarkable.

**(4) The F7 KS result is mostly an ARTIFACT of the conjugation pairing.**
- The asymptotic KS p-value assumes independent rows. fam0's rows come in exact conjugate pairs, which roughly halves the
  effective sample.
- Taking ONE row per conjugate pair (COMPUTED by bb), only 1 of 34 cells has p < 0.01 (e9_r16, p = 2.4e-3). That is consistent
  with chance; as run, the count was 5 of 34.
- **Recommended note:** "After accounting for the conjugation symmetry, the per-row distribution is not distinguishable from
  random phases (1/34 cells at p < 0.01); descriptive, no verdict weight."

### 3. The final verdict wording (bb's recommendation for B2 and the record)

> **E-B verdict: CANCELLATION**, a finite-N numerical estimate at H = 2^8-2^12, N/H ≤ 64 (32 at 2^12), N(m) < 2^18. It is not
> a certificate.
>
> - For the reflected cubic-theta coefficients of the paper's E-B family (infinity cusp; every distinct finite-Fourier term,
>   10 aggregate tests), the reflected dual energy stays at the random-phase level. ρ/ρ_c2 at N/H = max lies in [0.80, 1.19],
>   with slopes in [−0.15, +0.07], and there are no resonant rows.
> - So the H-DUAL premise ("these coefficients carry no structure beyond the large sieve's column term") is FALSE at these
>   scales, at the rule's calibrated sensitivity. That sensitivity detects a single-row aligned component of amplitude
>   η = 0.3, not η = 0.1.
> - **This is weak evidence (F9).** Generic arithmetic coefficients were expected to behave so. Relaxing L2 would need DUAL-EXT,
>   a square-root-cancellation-on-average statement beyond the row range, which the large sieve cannot give.

**B4 opens, at CONJECTURE strength.** It is planning and pricing only, with no claim. B4 must:
- state DUAL-EXT as an unproved hypothesis;
- price what a proof would need (an input beyond the quadratic large sieve);
- keep the IDEAL (DUAL-EXT for all large Z) apart from the REACHABLE (these 34 cells).

E-B's CANCELLATION is not progress by itself.

The pre-addendum review is kept as REVIEW_E_B_PROTOCOL_pre_add9_85a9af13.md.
