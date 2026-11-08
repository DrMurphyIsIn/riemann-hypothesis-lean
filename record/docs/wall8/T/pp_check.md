# WALL-8 / T: COMPUTED check of PP(γ₁) (B §5.3) in the wall5/D1 sieve pipeline

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Everything below is COMPUTED unless
labelled otherwise; the one analytic remark (§7) has PROVED parts (almost surely), one CONDITIONAL part and a HEURISTIC reading of the data, marked. Input memo: wall8/B/divisor_positivity.md §5.3
and §0 item 4 (the object was built from B §5.3 as it stood at revision 2, md5 d0b43b86a15d23086b203628616195ff; B's status
split as in B revisions 4–5; B's version of record: see the WALL-8 gate). Criteria: [auditor's tree]/review_wall8/CHECKLIST.md
T1–T6. Sieve X = 10⁹ (headline; D1's scale) and X = 4·10⁹ (extension, PP seeds 1–3 and one control); selection and residue
to X_A = 8·10⁹. Three seeds for PP, two for each control. Python /usr/bin/python3 (3.9.6, numba 0.56.4, the interpreter the
D1 pipeline's `py39` numba caches were built with); BLAS pinned to one thread in every script.
Revision 2 (2026-10-15): bb REVIEW_GATE.md T-N4..T-N9 applied (§7 and §6 re-derived per bb's correction to T-N1, with the
matching lines of §0 and §8); pre-edit copy `out/pp_check_pre_rev2.md`, md5 cc7492fb5cc11a02d140dc9ed306eb12. History in §9.
Revision 3 (2026-10-15): bb REVIEW_GATE.md Round 2 applied (T-R2-1: PP(γ₁)'s labels split as in B revision 4; bb's
decisions on the four leftovers; §6 label; nits; also header :5 (input revision named; no version-of-record claim) and
"(sketch)" at the three split sites); pre-edit copy `out/pp_check_pre_rev3.md`, md5
61e330a41186bcf80f7cc61619f383c1. No data changes. History in §9.

## 0. The short version (one screen)

**What this does and does not say about C1 and C2 (CHECKLIST T1).** It says: at every scale reached, PP(γ₁) behaves as
B §5.3 predicts, and the two controls behave as their own predictions say; nothing observed contradicts the Claim, the
poles at ρ₁, ρ̄₁, θ_ms ≤ 1/4 or θ_pw ≤ 2/5. It does NOT say: that C1 (the (5.5)-type discrepancy transfer, an
almost-sure theorem about an infinite selection, uniform in t) holds, or that C2 (two classical mean values of ζ) is
anything a sieve could test. B revision 4 splits PP(γ₁)'s labels: the continuation, the poles, the singularities at
s₀ = ¼ ± iγ₁/2 and θ_ms ≥ 1/4 are **PROVED almost surely (sketch), unconditionally**; θ_ms ≤ 1/4 needs **C1 + (M2)**; θ_pw ≤ 2/5
and the refutation of the Dedekind direction need **C1 + C2**. A slope to 4·10⁹ is consistency evidence only. The §7
remark opens nothing: its PROVED parts hold almost surely, and θ_ms = 1/4 exactly is CONDITIONAL on B's upper bound
(C1 + (M2)), as marked there.

1. **Object built exactly as specified.** p ≥ 5, f_±(p) = 2cos^±(γ₁ log p)p^{−1/2}, two independent Broucke–Vindas
   selections (seeded, §1), A a multiset, D a set, A ∩ D = ∅ (asserted), m_p = 1 + mult_A(p) − [p ∈ D]. To 8·10⁹: |A| = 5761,
   |D| = 5242, no prime doubly hit in any selection (so m_p ∈ {0, 1, 2} in every computed run; in the construction double hits
   are a.s. finitely many (expected 0.011 for +, 0.10 for −), §1; 0 observed), 4413–4414 altered primes below 10⁹. The residue A = ∏_p (1 − 1/p)^{−e_p} is COMPUTED
   from the construction (product over the selected primes to 8·10⁹ plus the expected tail 2Re E1((½ − iγ₁) log X_A) =
   −6.7·10⁻⁸; the random part of the tail is ≤ 4/X_A by the Broucke–Vindas bound |S − F| ≤ 1); A ∈ {0.7227, 0.7944, 0.7023}
   for seeds 1–3. Not fitted.
2. **(i) N-error.** L² proxy for θ_ms: rms of E(n + ½) = N(n + ½) − A(n + ½) over each dyadic block [2^k, 2^{k+1}); pointwise
   proxy for θ_pw: sup over the block. PP, three seeds, X = 10⁹ (4·10⁹ in brackets): rms slope on blocks 16–28
   **0.218 / 0.224 / 0.219** [0.222 / 0.222 / 0.215], sup slope **0.252 / 0.248 / 0.220** [0.244 / 0.243 / 0.227];
   rms/x^{1/4} flat at 0.15–0.22 over the last three blocks, sup/x^{1/4} at 0.6–0.8, sup/x^{2/5} falling (0.03–0.04).
   |E(10⁷)| ≤ 2.3. Consistent with θ_ms ≤ 1/4 and θ_pw ≤ 2/5, and sits below both; the sieve cannot separate 1/4 from 2/5
   as an upper bound for the pointwise exponent (it only shows that nothing at level x^{2/5} is present yet).
3. **(ii) Möbius.** M(x) = Σ μ_P(n): dyadic sup slope **0.46 / 0.46 / 0.45** [0.47 / 0.46 / 0.46], sup|M|/x^{1/2} ≈ 0.23–0.30,
   against the predicted 1/2 (zeros of ζ on Re s = ½ other than ρ₁, ρ̄₁; ζ's own control gives 0.52). The sharp test is
   the x^{iγ} projection of M(x)x^{−1/2} on 2²⁰ ≤ x ≤ X: the **γ₁ coefficient is 0.0005–0.0010 for PP against 0.0895 for
   ζ** (predicted ABSENT: ζ_{P_m}(ρ₁) ≠ 0), while the γ₂ and γ₃ coefficients match 1/(ρ_j ζ′(ρ_j) F_m(ρ_j)), with F_m from the
   continued form, to **0.3–3 %** (ratios 1.003–1.033, phases to 0.04 rad).
4. **(iii) Selection discrepancy** Δ_±(x, t) = Σ_{selected ≤ x} p^{−it} − ∫₁^x u^{−it} dF_± for both selections, t ∈ {0, 1, 5,
   γ₁, γ₂, 50, 100}, x ≤ 8·10⁹, three seeds: |Δ(x, 0)| ≤ 0.87 (the deterministic BV bound is 1); for t ≠ 0, max_x |Δ| ≤ 12
   and the pooled slope of |Δ| in x is **0.02–0.07**, so |Δ|/x^{1/4} ≤ 0.07 and falling like x^{−1/4}. The Broucke–Vindas
   discretisation realises a discrepancy far below the x^{1/4} shape of C1 (HEURISTIC reason in §4); C1 is therefore
   nowhere near binding in the data, and the data cannot test C1 as a theorem. The selection sum S(x) = Σ e_p tracks its
   prime-sum mean Σ f(p) to within 1.3 (and its x^{1/2}/log x continuous mean to within a constant ≈ 6); the mean's slope
   0.488 is the x^{1/2} of the poles, not the C1 quantity (CHECKLIST T2).
5. **(iv) Controls, seeds recorded.** *Unselected* (e ≡ 0): N(x) = ⌊x⌋ recovered exactly (sup = 1 in every block, slope 0),
   M's γ₁ coefficient 0.0895 against 1/(ρ₁ζ′(ρ₁)) = 0.0891. *Random phase* (cos(γ₁ log p + φ_p), seeds 1–2): rms slope
   0.154 / 0.233, sup slope 0.198 / 0.245, no coherent singularity, M keeps the ρ₁ term (coefficient 0.117 / 0.061, matching
   1/(ρ₁ζ′(ρ₁)F_m(ρ₁)) with F_m(ρ₁) = 0.76 / 1.45 from the truncated sum, ratios 1.003 / 1.002). *Non-ordinate* (same
   construction with γ₀ = 17.0, seeds 1–2; "the poles moved", T4): F_m then has poles at ½ ± 17i that ζ does not cancel, so
   ζ_{P_m} has a genuine pole there; rms slopes **0.49–0.51**, sup slopes **0.46–0.49**, with sup/x^{1/4} growing, and the projection of
   E(x)x^{−1/2} on x^{17i} is **0.0368 / 0.0376 against the predicted Res/(½ + 17i) = 0.0366 / 0.0375** (ratios 1.004 /
   1.002, phase to 0.01 rad), Res = ζ(½+17i)ζ(1+34i)e^{R}. The residue predicted from the continued form is thus confirmed
   by the sieve at the one place where it produces a visible term.
6. **(v) Continued-form pole check (COMPUTED digits (no truncation error bound); existence of D(ρ₁) and ζ_{P_m}(ρ₁) ≠ 0 PROVED a.s., §7).** F_m(s) = ζ(s+½−iγ₁)ζ(s+½+iγ₁)e^{R(s)}, R = D + E2 − C(w_−) − C(w_+), with
   mpmath for the ζ factors and C(w) = Σ_{k≥2} P(kw)/k exact, and only D_x(s) = Σ_{p≤x}(e_p − f(p))p^{−s} truncated (its convergence on Re s > 0 PROVED
   almost surely, §7; no truncated product at Re s = ½ anywhere; bookkeeping checked against the direct Euler product at s = 2+3i to 10⁻¹²).
   D_x(ρ₁) stabilises: |D_x − D_{8·10⁹}|·x^{1/4} ≤ 0.03 from 2²⁰ on. Res_{ρ₁}F_m = ζ(1+2iγ₁)e^{R(ρ₁)} = 0.298 / 0.337 /
   0.319 in modulus for seeds 1–3, so **ζ_{P_m}(ρ₁) = ζ′(ρ₁)·Res = 0.236 / 0.268 / 0.253 ≠ 0**; r|F_m| on the circle
   |s − ρ₁| = 0.05 is 0.26–0.36 (= |Res| up to O(r)). Stabilisation to 8·10⁹ is consistency evidence for the truncated values;
   the convergence itself is the §7 argument.

No new mechanism, no new track. Hand-back to B / the lead: PP(γ₁) is COMPUTED-consistent; labels as in B revision 4
(the continuation, the poles, the singularities at s₀ = ¼ ± iγ₁/2 and θ_ms ≥ 1/4 are PROVED almost surely (sketch),
unconditionally; θ_ms ≤ 1/4 needs C1 + (M2); θ_pw ≤ 2/5 and the refutation of the Dedekind direction need C1 + C2).
The one thing worth carrying is §7 (re-derived in revision 2 per bb's correction to T-N1): by the deterministic
Broucke–Vindas bound and partial summation, D(s) = Σ_p(e_p − f(p))p^{−s} is holomorphic on Re s > 0 almost surely, with no
use of C1, so ζ_{P_m} has (s − s₀)^{−1/2} singularities at s₀ = ¼ ± iγ₁/2 and θ_ms ≥ 1/4 (PROVED almost surely, by the
Landau/Mellin argument); θ_ms = 1/4 exactly is CONDITIONAL only on B's upper bound (C1 for the growth of R, plus (M2) of
C2). The observed 0.22 is that exponent with the log-type correction of an algebraic branch point (HEURISTIC reading).

---

## 1. What was built (COMPUTED; scripts `out/pp_select.py`, `out/pp_sieve.py`, `out/pp_analyze.py`)

**Selection (`pp_select.py`).** Primes to X_A = 8·10⁹ by a segmented sieve (367,783,654 primes). f_+(p) = 2cos⁺(γ₁ log p)
p^{−1/2}, f_−(p) = 2cos⁻(γ₁ log p)p^{−1/2}, zero at p = 2, 3; both < 1 (asserted; 2/√5 = 0.894). Broucke–Vindas procedure
as in D1's `sample_S`: F(x) = Σ_{p≤x} f(p), U_j ~ U(j−1, j], P_j = the first prime with F(P_j) ≥ U_j, for j = 1, …, ⌊F(X_A)⌋+1
(the last draw kept only if it lands below X_A, so the finite selection is exactly the infinite system's restriction;
cross-check: a seed-1 test run with X_A = 10⁷ gave A = 0.7227074782 against 0.7227074864 at 8·10⁹, the difference 8·10⁻⁹
being the change in the expected tail, as it must be if the two selections agree below 10⁷; the sets were not compared
element by element). Seeds: `default_rng(1000·seed + 1)` for the + selection, `+ 2` for the − selection, `+ 3`
for the phases of the random-phase control. A = the + multiset, D = the support of the − selection; disjointness asserted.

| selection (X_A = 8·10⁹) | |A| | doubly hit in A | |D| | doubly selected in − | altered p ≤ 10⁹ | altered p ≤ 4·10⁹ | A (residue) |
|---|---|---|---|---|---|---|---|
| PP seed 1 | 5761 | 0 | 5242 | 0 | 4414 (m=0: 2286, m=2: 2128) | 8134 | 0.7227074864 |
| PP seed 2 | 5760 | 0 | 5242 | 0 | 4413 | 8132 | 0.7943925285 |
| PP seed 3 | 5761 | 0 | 5242 | 0 | 4413 | 8133 | 0.7023005400 |
| NONORD(17.0) seeds 1, 2 | 5359 | 0 | 5798 | 0 | 4395 | 8053 | 0.8155577473, 0.9757548878 |
| RPH seeds 1, 2 | 5544, 5541 | 0 | 5542, 5543 | 0 | 4370, 4367 | — | 1.4135943200, 0.9531183052 |

F_+(8·10⁹) = 5760.8, F_−(8·10⁹) = 5241.8 (counts track F to < 1, the BV bound). **Double hits: none, in any run.** B's
bound ≪ x^{1/4} for the doubly-hit set is an upper bound; the expected number is Σ over the one prime p_j straddling
each integer j of F of (j − F(p_j−))(F(p_j) − j) ≤ Σ_j f(p_j)²/4 ≤ Σ_j 1/p_j < ∞ (f(p)² ≤ 4/p; F(p_j) ≥ j and
F(x) ≪ x^{1/2}/log x), i.e. O(1) in total, so by Borel–Cantelli a realisation has finitely many double hits almost surely
(PROVED; consistent with 0 observed). So m_p = 3 does not occur, and D as a set equals the − multiset, in every computed
run; in the construction double hits are a.s. finitely many (expected 0.011 for +, 0.10 for −).

**Residue.** log A = Σ_{altered p ≤ X_A} −e_p log(1 − 1/p) + tail, tail = ∫_{X_A}^∞ 2cos(γ₁ log u)u^{−3/2}du/log u =
2Re E1((½ − iγ₁) log X_A) = −6.70·10⁻⁸ (PP), +5.37·10⁻⁸ (NONORD), 0 (RPH, mean-zero phases). Error budget: the random
part of the tail is ≤ 2·(1/X_A + ∫_{X_A}^∞u^{−2}du) = 4/X_A = 5·10⁻¹⁰ (partial summation of |S − F| ≤ 1); the prime-sum vs
integral (PNT) error is ≲ γ₁/(X_A log X_A) ≈ 8·10⁻¹¹. Multiplied by x ≤ 4·10⁹ these are < 2.5, against E ≍ 30–150. So,
unlike D1's BDR runs, no block has to be excluded for residue drift; slopes use blocks 16..K−1 (K = 29 at 10⁹, 31 at 4·10⁹).

**Sieve (`pp_sieve.py`).** a(n) = ∏_{p^k ∥ n} binom(m_p + k − 1, k) (int32), μ_P(n) = ∏ (−1)^k binom(m_p, k) (int16), built
with D1's loops extended to m ∈ {0, 1, 2, 3}; D1's `stats` kept verbatim (sup over x just before/after each integer, rms
of E(n + ½) over the block) plus values of E and M on the log-uniform grid x_j = 2^{20 + j/256} for the projections.
Error hunt: a ∗ μ = δ exactly for random m ∈ {0,…,3} on 400 primes, n ≤ 2·10⁴; a(n) agrees with brute force for n ≤ 3000;
the unselected run gives N(x) = ⌊x⌋ exactly. Run time 13 s per object at 10⁹, 55 s at 4·10⁹; swap stayed at 0.

**Slopes** as in D1: least squares of log(stat_k) on k log 2 over blocks 16..K−1 ("16+") and 22..K−1 ("22+"). Ratios
stat_k / x^θ use x = 2^{k+1} (D1's convention).

## 2. (i) N-error against θ_ms ≤ 1/4 (L² proxy: dyadic rms) and θ_pw ≤ 2/5 (dyadic sup)

X = 10⁹ (full table `out/pp_summary.txt`; 4·10⁹ in `out/pp_summary_X4e9.txt`):

| run | A | E(10⁷) | rms slope 16+ / 22+ | sup slope 16+ / 22+ | rms/x^{1/4} (last 3 blocks) | sup/x^{1/4} (last 3) | sup/x^{2/5} (last 3) |
|---|---|---|---|---|---|---|---|
| PP s1 | 0.72270749 | 2.1 | 0.218 / 0.217 | 0.252 / 0.254 | 0.151 0.165 0.163 | 0.644 0.640 0.773 | 0.039 0.035 0.038 |
| PP s2 | 0.79439253 | −2.3 | 0.224 / 0.235 | 0.248 / 0.254 | 0.183 0.176 0.178 | 0.719 0.618 0.803 | 0.043 0.034 0.039 |
| PP s3 | 0.70230054 | 1.6 | 0.219 / 0.204 | 0.220 / 0.207 | 0.219 0.190 0.189 | 0.744 0.637 0.652 | 0.045 0.035 0.032 |
| NONORD s1 | 0.81555775 | −197.5 | 0.494 / 0.505 | 0.464 / 0.491 | 4.69 5.57 6.99 | 7.9 9.4 10.8 | 0.48 0.51 0.53 |
| NONORD s2 | 0.97575489 | −228.9 | 0.496 / 0.504 | 0.468 / 0.485 | 4.88 5.64 7.12 | 8.3 9.5 11.3 | 0.50 0.51 0.56 |
| RPH s1 | 1.41359432 | −30.2 | 0.154 / 0.147 | 0.198 / 0.218 | 0.484 0.493 0.461 | 1.63 1.76 1.72 | 0.099 0.096 0.084 |
| RPH s2 | 0.95311831 | −33.1 | 0.233 / 0.214 | 0.245 / 0.261 | 0.252 0.226 0.229 | 0.856 0.851 0.820 | 0.052 0.046 0.040 |
| ZETA | 1 | 0 | 0 / 0 | 0 / 0 | 0.005 0.004 0.003 | 0.009 0.008 0.007 | 0.0006 0.0004 0.0003 |

X = 4·10⁹ (blocks to k = 30): PP rms slope 0.222 / 0.222 / 0.215 (16+), 0.228 / 0.226 / 0.201 (22+); sup slope 0.244 /
0.243 / 0.227 (16+); rms/x^{1/4} 0.16–0.19, sup/x^{1/4} 0.61–0.80, sup/x^{2/5} 0.025–0.032, all flat or falling; NONORD s1
rms slope 0.495 / 0.503, sup/x^{1/4} 10.8 → 15.4. Per-block (k: rms/sup) for PP s1: 20: 7/27, 22: 9/36, 24: 13/49,
26: 16/69, 28: 25/118, 30: 34/135.

Reading. The three PP seeds agree to 0.03 in rms slope (D1's ±0.1 single-seed scatter at α = 0.75 is not seen here,
because the residue is exact and the altered set is sparse). rms ≍ x^{0.22}, with rms/x^{1/4} flat to slightly falling
over 2²⁶–2³⁰: consistent with θ_ms = 1/4 carrying a negative-power-of-log correction (§7), and with B's θ_ms ≤ 1/4 + ε.
sup ≍ x^{0.22–0.25}, with sup/x^{2/5} falling monotonically: consistent with θ_pw ≤ 2/5 and with anything ≥ 1/4; the sieve
says nothing about whether the true pointwise exponent is 1/4, 2/5 or between. The NONORD control is what a pole on Re s =
½ that is NOT cancelled looks like at these scales (slope ½ from 2¹⁶ on, E(10⁷) ≈ −200): PP shows none of it.

## 3. (ii) Möbius sum against the predicted 1/2, and the x^{iγ} projections

| run | M slope 16+ / 22+ (10⁹) | (4·10⁹) | sup|M|/x^{1/2} (last 3, 10⁹) |
|---|---|---|---|
| PP s1 / s2 / s3 | 0.460/0.431, 0.462/0.412, 0.453/0.439 | 0.469/0.466, 0.463/0.436, 0.463/0.468 | 0.23–0.30 |
| NONORD s1 / s2 | 0.531/0.471, 0.521/0.511 | 0.508/0.442 | 0.33–0.44 |
| RPH s1 / s2 | 0.505/0.496, 0.521/0.506 | — | 0.33–0.54 |
| ZETA | 0.519/0.511 | — | 0.38–0.40 |

Predicted 1/2 for every run: the rightmost singularities of 1/ζ_{P_m} = 1/(ζ·F_m) are ζ's zeros on Re s = ½ (PP: all
but ρ₁, ρ̄₁, where F_m's poles make ζ_{P_m}(ρ₁) ≠ 0; NONORD: all, and additionally zeros of 1/ζ_{P_m} at ½ ± 17i; RPH, ZETA:
all). HEURISTIC explanation of the PP slopes 0.45–0.47 below ½: with the dominant ρ₁ term removed, the remaining
amplitudes are smaller and the sup over a block is a max of fewer oscillations, so the sup reaches its x^{1/2} law more
slowly, as ζ's own Mertens sup does; sup|M|/x^{1/2} is flat at 0.23–0.30 (COMPUTED).

Projection (least squares of M(x)x^{−1/2} on 1 and x^{±iγ}, γ ∈ {γ₁, …, γ₆, 17}, over the log-uniform grid 2²⁰ ≤ x ≤ 10⁹;
"c" is the complex coefficient of x^{iγ}, prediction 1/(ρ_j ζ′(ρ_j) F_m(ρ_j)) with F_m from the continued form, §6):

| run | |c_{γ₁}| fitted / predicted | |c_{γ₂}| fitted / predicted (ratio, Δphase) | |c_{γ₃}| fitted / predicted (ratio) |
|---|---|---|---|
| PP s1 | **0.0010** / 0 (cancelled) | 0.0393 / 0.0392 (1.003, 0.01) | 0.0171 / 0.0166 (1.033) |
| PP s2 | **0.0008** / 0 | 0.0298 / 0.0293 (1.018, 0.02) | 0.0293 / 0.0290 (1.011) |
| PP s3 | **0.0006** / 0 | 0.0416 / 0.0412 (1.011, 0.02) | 0.0159 / 0.0157 (1.010) |
| NONORD s1 / s2 | 0.0677 / 0.0677 (1.001); 0.0676 / 0.0674 (1.003) | 0.0205 / 0.0205; 0.0479 / 0.0480 | 1.012; 1.016 |
| RPH s1 / s2 | 0.1174 / 0.1170 (1.003); 0.0614 / 0.0613 (1.002) | 1.001; 1.010 | 1.001; 1.017 |
| ZETA | 0.0895 / 0.0891 (1.004) | 0.0420 / 0.0418 (1.004) | 0.0295 / 0.0291 (1.014) |

At 4·10⁹ the PP γ₁ coefficients are 0.0009 / 0.0009 / 0.0005 and the γ₂ ratios 1.008 / 1.012 / 1.014. The γ₁ term, which is
the largest term of ζ's own M(x) (0.089), is suppressed by two orders of magnitude in PP and only there; every uncancelled
term, in every run, has the amplitude and phase the continued form predicts to 0.1–3 %. The residual 0.0005–0.0010 at γ₁
is the leakage level of the fit (the E-projections, predicted zero, give 0.0000–0.0002 at γ₁ for all runs).

E(x)x^{−1/2} projections: PP, RPH, ZETA: |c| ≤ 0.0002 at γ₁ and at 17 (predicted 0: no singularity of ζ_{P_m} on Re s = ½).
NONORD at γ = 17: **0.0368 / 0.0376 fitted against 0.0366 / 0.0375 predicted** (ratios 1.004 / 1.002, phases −1.15 / −0.99
vs −1.15 / −0.99), prediction Res_{½+17i}ζ_{P_m}/(½+17i) with Res = ζ(½+17i)·ζ(1+34i)·e^{R(½+17i)} = 0.623 / 0.637 in
modulus. This is the sieve confirming the continued-form residue where it is visible.

## 4. (iii) Selection discrepancy for both selections, several t, three seeds (the C1-relevant quantity)

Δ_±(x, t) = Σ_{p ≤ x, selected, with multiplicity} p^{−it} − Σ_{p ≤ x} f_±(p)p^{−it} (the second sum is ∫₁^x u^{−it}dF_±
exactly, F_± being a step function on the primes). x ≤ 8·10⁹ at dyadic checkpoints. Pooled slope = slope in x of the rms
over t ≠ 0 of |Δ(x, t)|, 2¹⁶ ≤ x ≤ 8·10⁹.

| selection | pooled slope + / − | max_x |Δ(x, 0)| + / − | max_x |Δ(x, t)| over t ∈ {1, 5, γ₁, γ₂, 50, 100}, + / − | |Δ_+(8·10⁹, t)|/x^{1/4}, t = 5, γ₁, 100 |
|---|---|---|---|---|
| PP s1 | 0.024 / 0.067 | 0.72 / 0.81 | ≤ 8.6 / ≤ 7.6 | 0.029, 0.015, 0.024 |
| PP s2 | 0.062 / 0.020 | 0.82 / 0.86 | ≤ 11.8 / ≤ 8.1 | 0.009, 0.008, 0.039 |
| PP s3 | 0.031 / 0.039 | 0.82 / 0.81 | ≤ 6.7 / ≤ 9.7 | 0.015, 0.015, 0.012 |
| NONORD s1 / s2 | 0.026 / 0.017; 0.035 / −0.011 | ≤ 0.95 | ≤ 11.0 | ≤ 0.033 |
| RPH s1 / s2 | 0.045 / −0.027; 0.030 / −0.013 | ≤ 0.92 | ≤ 15.5 | ≤ 0.050 |

Full per-t table in `out/pp_summary.txt` §(iii). Reading: at t = 0 the deterministic bound |Δ| ≤ 1 holds; at t ≠ 0 the
discrepancy is a few units and essentially **flat in x** (slopes 0.02–0.07 against the 0.25 of C1's shape), growing
slowly with t (max ≈ 4–9 at t ≤ 50, ≈ 8–15 at t = 100). HEURISTIC reason: the BV procedure places one prime per unit
interval of F, so the j-th term of Δ is p_j^{−it} minus the F-average of u^{−it} over an interval of logarithmic width
≈ 1/(uF′(u)) = log u/(2|cos(γ₁ log u)|√u); the per-term error is ≲ t·log u/(|cos|√u) and these errors are square-summable
against dF, except near the zeros of cos where intervals are long. BDR's (5.5) bound x^{α/2}(1 + √(log(|t|+1)/log x)) is an
upper bound; the observed discrepancy is far below it. Consequence for this memo: C1 asks for ≪ x^{1/4+ε}; the realised
selections are consistent with that by a wide margin, and the sieve therefore cannot probe C1's margin. Consequence for
B's Claim: nothing changes (R holomorphic on Re s > 1/4 is all it needs; §7 says why 1/4 stays the barrier anyway).

Selection sum S(x) = Σ_{p≤x} e_p against its means (PP s1; seeds 2–3 identical to the digits shown except S):

| x | S(x) | prime-sum mean Σ_{p≤x} 2cos(γ₁ log p)p^{−1/2} | continuous mean 2Re[Ei((½+iγ₁)log x) − Ei((½+iγ₁)log 5)] | S − prime mean |
|---|---|---|---|---|
| 2²⁰ | 4 | 4.73 | 9.87 | −0.73 |
| 2²⁶ | −24 | −24.27 | −18.62 | +0.27 |
| 2³⁰ | −224 | −223.45 | −217.52 | −0.55 |
| 8·10⁹ | 519 | 518.95 | 525.10 | +0.05 |

|S − prime mean| ≤ 1.3 in all runs (= Δ_+(x,0) − Δ_−(x,0)); the prime-sum mean has slope 0.488 in |·| on 2²⁰–8·10⁹ (the
x^{1/2}/log x of the poles' residues; NOT the C1 quantity, T2); the constant offset ≈ 6 between the two means is the small
primes plus the PNT error, irrelevant to C1. For RPH the mean is O(1) (±2) as it should be.

## 5. (iv) Controls (seeds in §1)

- **Unselected (ZETA).** e ≡ 0, A = 1: sup|E| = 1 in every block, rms = 0.5 exactly (E(n+½) = −½), slopes 0; M slope 0.52, γ₁ coefficient 0.0895 vs 1/(ρ₁ζ′(ρ₁)) = 0.0891. The pipeline recovers ζ.
- **Random phase (RPH, seeds 1–2).** Same move sizes, no coherent singularity: rms slopes 0.154 / 0.233, sup 0.198 /
  0.245; rms/x^{1/4} flat (0.47, 0.23); M keeps the ρ₁ term with the amplitude 1/(ρ₁ζ′(ρ₁)F_m(ρ₁)) predicted from the
  truncated sum F_m(ρ₁) = exp(Σ e_p p^{−ρ₁} + E2) = 0.762e^{−0.54i} / 1.454e^{+0.53i} (ratios 1.003 / 1.002). The log F_m
  partial sums stabilise at Re s = ½ (|D_x − D_end|x^{1/4} ≤ 0.03): D_x by the same partial summation (BV bound given the phases); the RPH mean part converges a.s.
  by independence of the phases (Σ f²p^{−1} < ∞).
- **Non-ordinate (NONORD, γ₀ = 17.0, seeds 1–2).** "Poles moved" (T4): identical construction with cos(17 log p);
  F_m = ζ(s+½−17i)ζ(s+½+17i)e^R has poles at ½ ± 17i where ζ(½+17i) = 2.143 ≠ 0, so ζ_{P_m} has a simple pole there with
  residue 0.623 / 0.637 (modulus). Observed: rms slopes 0.49–0.51, sup slopes 0.46–0.49, from 2¹⁶ on, sup/x^{1/4} growing 8 → 15 over
  2²⁷–2³⁰, E(10⁷) = −198 / −229, and the x^{17i} projection of E x^{−1/2} matching the predicted residue term to 0.4 %
  (§3). M keeps the ρ₁ term (0.0677 vs 0.0677 predicted with F_m(ρ₁) from the continued form at w_∓ = 1 + i(γ₁ ∓ 17)).

## 6. (v) Continued-form pole check near ρ₁ (COMPUTED digits (no truncation error bound); existence of D(ρ₁) and ζ_{P_m}(ρ₁) ≠ 0 PROVED a.s.)

What is computed (T3). log F_m(s) = Σ_p e_p p^{−s} + Σ_{k≥2}Σ_p e_p p^{−ks}/k, and log ζ(w) = Σ_p p^{−w} + C(w) with
C(w) = Σ_{k≥2}P(kw)/k, P(u) = Σ_j μ(j)/j·log ζ(ju) (mpmath, exact, Re(kw) ≥ 1.5 throughout). With w_∓ = s + ½ ∓ iγ₁,
Σ_p f(p)p^{−s} = Σ_p (p^{−w_−} + p^{−w_+}), so:

  F_m(s) = ζ(w_−)ζ(w_+)·e^{R(s)},  R(s) = D(s) + E2(s) − C(w_−) − C(w_+),
  D_x(s) = Σ_{p≤x}(e_p − f(p))p^{−s} (the discrepancy sum, the only truncated piece; the limit D(s) exists and is
  holomorphic on Re s > 0 almost surely, by partial summation against the bounded Σ_{p≤x}(e_p − f(p)), §7, no use of C1),
  E2(s) = Σ_{k≥2}Σ_p e_p p^{−ks}/k (absolutely convergent for Re s > 1/4, summed over the altered primes to 8·10⁹, k ≤ 12).

Bookkeeping check at s = 2+3i (absolute convergence): |Σ_{altered} −e_p log(1 − p^{−s}) − [log ζ(w_−) + log ζ(w_+) + R]| =
1.0·10⁻¹² (PP s1–3), 9.8·10⁻¹³ (NONORD), 2·10⁻¹⁶ (RPH, where F_m = e^{Σe_p p^{−s} + E2} with no ζ factors). No truncated
Euler product or Dirichlet series is evaluated at Re s = ½.

| PP seed | D_{8·10⁹}(ρ₁) | |D_x − D_end|x^{1/4} at x = 2²⁰, 2²⁴, 2²⁸, 2³² | R(ρ₁) | Res_{ρ₁}F_m = ζ(1+2iγ₁)e^{R} | ζ_{P_m}(ρ₁) = ζ′(ρ₁)·Res | r|F_m| on |s−ρ₁| = 0.05 (4 points) |
|---|---|---|---|---|---|---|
| 1 | −1.5404 + 0.0086i | 0.017, 0.030, 0.004, 0.001 | −1.8792 + 0.1207i | 0.2904 − 0.0649i, |·| = 0.2976 | 0.2356 − 0.0147i, |·| = **0.2361** | 0.333, 0.263, 0.286, 0.314 |
| 2 | −1.4522 + 0.4456i | 0.024, 0.013, 0.006, 0.003 | −1.7539 + 0.4673i | 0.3346 + 0.0426i, |·| = 0.3373 | 0.2568 + 0.0751i, |·| = **0.2676** | 0.365, 0.311, 0.331, 0.344 |
| 3 | −1.4735 + 0.2702i | 0.009, 0.022, 0.009, 0.000 | −1.8092 + 0.4316i | 0.3179 + 0.0290i, |·| = 0.3192 | 0.2454 + 0.0623i, |·| = **0.2532** | 0.352, 0.286, 0.338, 0.305 |

E2(ρ₁) = −0.046 + 0.010i / −0.009 − 0.080i / −0.043 + 0.060i; C(1) = 0.31572 (= Σ_{k≥2}P(k)/k), C(1+2iγ₁) = −0.0229 −
0.1017i. At σ < ½ the convergence is faster, as it should be (|D_x − D_end|x^{σ−1/4} ≤ 0.04 at σ = 0.4, 0.3). Reading:
w_− = 1 at s = ρ₁ is a pole of ζ(w_−), so F_m has a simple pole at ρ₁ with the residue shown, and ζ_{P_m}(ρ₁) = ζ′(ρ₁)·Res
is a definite nonzero number for each seed: the planted pole cancels ζ's simple zero, which is B §5.3's point and the
correction to position_twist §Q-C. The values r|F_m| on the circle bracket |Res| as the O(r) variation of the regular
factor ζ(w_+)e^R allows. Label: COMPUTED digits (no truncation error bound); existence of D(ρ₁) and ζ_{P_m}(ρ₁) ≠ 0
PROVED a.s. (ζ_{P_m}(ρ₁) = ζ′(ρ₁)ζ(1+2iγ₁)e^{R(ρ₁)}, each factor nonzero). The limit D(ρ₁) exists almost surely (PROVED, §7:
D is holomorphic on Re s > 0 by partial summation, with no use of C1), so the simple pole of F_m at ρ₁ and
Res_{ρ₁}F_m = ζ(1+2iγ₁)e^{R(ρ₁)} hold almost surely; the printed values are COMPUTED from D truncated at 8·10⁹, and the
partial sums stabilising to 10⁻³ by 2³² is consistency evidence for those digits, not an error bound. The one
sieve-side confirmation of this machinery is NONORD's E-projection (§3, 0.4 %), where the same continued form predicts
a term the sieve can see.

## 7. Remark: the k = 2 term forces θ_ms ≥ 1/4, and θ_ms = 1/4 under B's upper bound (re-derived in revision 2 per bb's correction to T-N1)

**PROVED (almost surely): D is holomorphic on Re s > 0 (bb's partial-summation argument, which applies at k = 1 too).**
Write e_p = e⁺_p − e⁻_p with e⁺_p = mult_+(p) and e⁻_p = [p ∈ D] (D a set). Each Broucke–Vindas selection satisfies
|Δ_±(x, 0)| = |Σ_{p≤x}(mult_±(p) − f_±(p))| ≤ 1 deterministically, so for Re w > 0 partial summation gives
  Σ_{p≤x}(mult_±(p) − f_±(p))p^{−w} = Δ_±(x, 0)x^{−w} + w∫_1^x Δ_±(u, 0)u^{−w−1}du,
absolutely convergent as x → ∞. e⁻_p differs from mult_−(p) only at primes the − selection hits twice, so the statement
holds almost surely (every realisation whose − selection has finitely many double hits; expected count ≤ Σ 1/p_j < ∞,
§1; none occurred in any run): then Σ_{p≤x}(e_p − f(p)) = Δ_+(x, 0) − Δ_−(x, 0) + #{doubly hit p ≤ x} is bounded, and
Σ_p(e_p − f(p))p^{−w} is holomorphic on Re w > 0. With w = s (k = 1): D(s) = Σ_p(e_p − f(p))p^{−s} is holomorphic on
Re s > 0 almost surely, with no use of C1. Partial summation alone gives only |D(σ + it)| ≪ |s|/σ; C1 is needed for the
growth R ≪ √log(|t| + 2), hence for θ_ms ≤ 1/4 and θ_pw ≤ 2/5, not for holomorphy. With w = ks, k ≥ 2: the fluctuation
parts Σ_p(e_p − f(p))p^{−ks}/k of every k ≥ 2 term of log F_m are holomorphic on Re s > 0, almost surely, without any
variance accounting.

**PROVED (almost surely): ζ_{P_m} has (s − s₀)^{−1/2} singularities at s₀ = ¼ ± iγ₁/2.** The mean parts are
½Σ_p f(p)p^{−2s} = ½[Σ_p p^{−(2s+½−iγ₁)} + Σ_p p^{−(2s+½+iγ₁)}] = ½[log ζ(2s+½−iγ₁) + log ζ(2s+½+iγ₁)] + (absolutely
convergent for Re s > 0) for k = 2, and singular only on Re s ≤ 1/6 for k ≥ 3. Hence the k ≥ 2 part of F_m is
ζ(2s+½−iγ₁)^{1/2}ζ(2s+½+iγ₁)^{1/2}·(holomorphic and zero-free on Re s > 1/6), with algebraic branch points of type
(s − s₀)^{−1/2} at 2s + ½ ∓ iγ₁ = 1, i.e. **s₀ = ¼ ± iγ₁/2** (unconditional); no other singularity on Re s > 1/6 under
QRH(5/6) (implied by QRH(0.6)); on Re s ≥ 1/4 nowhere else, unconditionally. (On 1/6 < Re s < 1/4 the factor
ζ(2s + ½ ∓ iγ₁)^{1/2} branches at zeros of ζ with real part > 5/6.) At s₀ every other factor of
ζ_{P_m} = ζ(s)·ζ(s+½−iγ₁)ζ(s+½+iγ₁)·e^{D(s)}·(k ≥ 2 part) is regular and nonzero (the display omits
e^{−C(w₋) − C(w₊)}; C is holomorphic on Re w > ½, and Re w_∓ = ¾ at s₀; conclusion unaffected): ζ(s₀) itself; the k = 2 cofactor
ζ(1 ± 2iγ₁) (ζ has no zero on Re s = 1); the k = 1 factors at ¾ ∓ iγ₁/2 and ¾ ± 3iγ₁/2; and e^{D}, D being holomorphic at
s₀ almost surely. ζ(s₀) and ζ(¾ ∓ iγ₁/2) are nonzero because ζ has no zero with 0 < |Im s| < 14.13; ζ(¾ ± 3iγ₁/2) is
nonzero by the verified zeros at that height. COMPUTED (mpmath, 30 digits, recomputed for revision 2; a one-off mpmath evaluation, no script saved):
ζ(¼ + iγ₁/2) = 1.031 + 0.453i, ζ(¾ − iγ₁/2) = 1.037 − 0.348i, ζ(¾ + 3iγ₁/2) = 0.284 + 0.092i, ζ(1 + 2iγ₁) = 1.837 − 0.651i
(the conjugate points by ζ(s̄) = conj ζ(s)). So, almost surely, ζ_{P_m} has (s − s₀)^{−1/2} singularities at ¼ ± iγ₁/2.

**PROVED (almost surely): θ_ms ≥ 1/4.** The standard Landau/Mellin argument: if ∫_X^{2X}|E|² ≪ X^{1+2θ+ε} with θ < 1/4, the
Mellin transform of E converges absolutely on Re s > θ (Cauchy–Schwarz on dyadic blocks), so
ζ_{P_m}(s) = As/(s − 1) + s∫_1^∞E(x)x^{−s−1}dx would be holomorphic there apart from s = 1, contradicting the singularity
at s₀.

**CONDITIONAL: θ_ms = 1/4 exactly**, conditional only on B's upper bound θ_ms ≤ 1/4 + ε, i.e. C1 (for the growth of R)
plus (M2) of C2.

**HEURISTIC (reading of the data).** A (s − s₀)^{−1/2} singularity contributes ≍ x^{1/4}/√log x to E(x), which is the
shape the rms data has (rms/x^{1/4} flat-to-falling at 0.15–0.19, rms slope 0.22 over 2¹⁶–2³⁰; COMPUTED).

The same bookkeeping applies to BDR-deletion (a branch point at s = α/2 from Σ_{p∈S}p^{−2s}/2, with the fluctuation part
holomorphic on Re s > 0 by the same deterministic bound; D1's "Π_S − π_S converges absolutely for Re s > α/4" understates
this: the k = 2 sum over the deleted primes, density p^{α−1}, converges absolutely for Re s > α/2, and that is exactly where
the (5.5) barrier sits too). Nothing here moves B's upper bounds; it adds the a.s. lower bound θ_ms ≥ 1/4 and says which term owns the 1/4; carried
as B §5.3 footnote (revisions 3–4). Not a new track. Labels (PROVED almost surely: D holomorphic on Re s > 0, the singularities at
s₀, θ_ms ≥ 1/4; CONDITIONAL on C1 + (M2): θ_ms = 1/4 exactly).

## 8. What is not established

- C1 and C2 are untouched. As in B §5.3 (revisions 4–5): the continuation, the poles, the singularities at s₀ = ¼ ± iγ₁/2 and θ_ms ≥ 1/4 are PROVED almost surely (sketch), unconditionally; θ_ms ≤ 1/4 needs C1 + (M2); θ_pw ≤ 2/5 and the refutation of the Dedekind direction need C1 + C2. The sieve shows consistency to 4·10⁹ in
  N, to 8·10⁹ in the selection, and the pointwise exponent is not resolved between 1/4 and 2/5.
- The continued-form numbers (§6) are COMPUTED from D truncated at 8·10⁹ (the limit exists almost surely, §7; no
  truncation error bound is computed); their one sieve-visible prediction (NONORD's residue term) is confirmed to 0.4 %, the PP prediction (no term) is confirmed by absence.
- In §7, D holomorphic on Re s > 0, the singularities of ζ_{P_m} at ¼ ± iγ₁/2 and θ_ms ≥ 1/4 are PROVED almost surely;
  "θ_ms = 1/4 exactly" is CONDITIONAL on B's upper bound (C1 + (M2)); the x^{1/4}/√log x reading of the rms data is
  HEURISTIC.
- Single realisations: existence is almost-sure and non-explicit, as D1 says of BDR-deletion; three seeds agree.
- Nothing here constrains any zero of ζ. conjecture1_proved = False.

## 9. Files (all under wall8/T/; nothing written elsewhere; no git, no Lean)

- `pp_check.md` (this memo).
- `out/pp_select.py` (md5 d41617e056470a4ecb11e37c41f3482b): selection to 8·10⁹, residue, discrepancies, continued-form sums.
- `out/pp_sieve.py` (ba29b8027b8909858f113e0bf97b7e09): generalised-integer sieve, D1 conventions, m ∈ {0,1,2,3}.
- `out/pp_analyze.py` (f1703d1ce2998d81cd764544a5d96b72): tables; `out/pp_summary.txt` (96761c75191ebf1cc75215254bbf59f0,
  X = 10⁹) and `out/pp_summary_X4e9.txt` (7280cf088d0a926aab15c0b046791ba6).
- `out/sel_<kind>_g<γ₀>_s<seed>.{npz,json}`: selections, residues, discrepancy and continued-form arrays (json md5s:
  PP s1 128659dc…, s2 523961e9…, s3 4ec3014b…; NONORD s1 35b6b5d7…, s2 f2b5b2bf…; RPH s1 614eddf7…, s2 e717d9b2…).
- `out/sieve_<tag>_X1e+09.{json,npz}` (eight runs) and `out/sieve_<tag>_X4e+09.{json,npz}` (four runs); logs `out/select.log`,
  `out/sieve_lane_*.log`, `out/sieve4e9_lane_*.log`; numba cache `out/numba_cache/`.
- `out/pp_check_pre_bbnits.md` (pre-edit copy of revision 0, md5 058fcc099272821717a4ca68b5785fad, bb's version of
  record before T-N1..N3). Revision 1 was T-N1: §7 split PROVED/HEURISTIC; T-N2: §3 label; T-N3: §0 wording.
- `out/pp_check_pre_rev2.md` (pre-edit copy of revision 1, md5 cc7492fb5cc11a02d140dc9ed306eb12, REVIEWED by bb, before
  bb REVIEW_GATE.md T-N4..T-N9). This file is revision 2 (T-N4: §7 and §6 re-derived per bb's correction to T-N1, with
  §0 and §8 aligned; T-N5: §7 singularity wording; T-N6: "almost surely", §1 double-hit estimate PROVED; T-N7: §0 label;
  T-N8: NONORD slopes; T-N9: cofactor names, ζ values recomputed with mpmath).
- `out/pp_check_pre_rev3.md` (pre-edit copy of revision 2, md5 61e330a41186bcf80f7cc61619f383c1, REVIEWED by bb, not of
  record, before bb REVIEW_GATE.md Round 2). This file is revision 3 (T-R2-1: §0, the §0 hand-back and §8 state the split of
  B revision 4 instead of "CONDITIONAL on C1 and C2 exactly as B left it"; bb's decisions on the four leftovers: §0 item 1
  and §1 double hits, §5 RPH convergence reason, §7 closing paragraph; §0 item 6 and §6 label; nits: §7 omitted factor
  e^{−C(w₋) − C(w₊)}, ζ provenance; also header :5 (input revision named; no version-of-record claim) and "(sketch)" at
  the three split sites). No data changes.
- Note on outputs: the (v) headers of `out/pp_summary.txt` and `out/pp_summary_X4e9.txt` carry revision 0's label
  ("HEURISTIC: … converges on Re s = 1/2 only under C1"), superseded by §6–§7; the outputs were not regenerated.
- Provenance of ζ values: the four values in §7 (ζ(¼ + iγ₁/2), ζ(¾ − iγ₁/2), ζ(¾ + 3iγ₁/2), ζ(1 + 2iγ₁)) are a one-off
  mpmath evaluation at 30 digits, no script saved; the ζ and ζ′ evaluations behind §3, §5 and §6 are made by mpmath inside
  `out/pp_select.py` and `out/pp_analyze.py`.
