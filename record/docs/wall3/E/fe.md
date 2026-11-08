# WALL-3 / E: the functional equation as a lower-bound source

2026-10-14 (round dated 2026-10-15 in PLAN). Track E of WALL-3 (lead: session e4). AI work by one agent. **Reviewed** by session
bb (`[auditor's tree]/review_wall3_E/REVIEW_wall3_E_2026-10-14.md`); corrections applied, see "Review
applied" items 6–12. Pre-review copy: `out/fe_prereview_2026-10-14.md` (md5 72db60d36312c7e08cb147578e17584d). **conjecture1_proved = False.** This is not progress on RH.

**Verdict: NO.** The obstruction is named in §4 and proposed as **KT22** (number assigned by the lead).

**Target (stated up front, per the auditor's binding framing note relayed by the lead).** If F1's (W) holds for every
disc, that is equivalent to RH. So this track targets only a **weaker** statement: a lower bound for ONE fixed disc
D around ONE hypothetical ρ0, with a power T^{κ} for some κ > 0. The power may be strictly below T^{θ*}; that much
would already be a new kind of statement (a power-law recurrence forced by the FE). A full T^{θ*+δ} bound coming out
of FE inputs would be treated as a bug to hunt, not as a finding.
- Outcome: no FE-only route produced even the weak target. Every route examined reduced to F1's (W), or (for the
  separate-return strategy only) to a constraint (§2.2–2.3), so no "too-strong" output arose that would need a bug hunt.
- **The weak target has no "no"-side calibration object (bb).** DH and the FF fake both SATISFY it: DH by Voronin's
  joint universality for L(s, χ), L(s, χ̄) mod 5 plus Rouché (≫ T recurring zeros; FROM MEMORY), and the FF fake
  because its zero recurs exactly (periodic in t). They calibrate only the full-strength (W), not T^κ.
- DH and EP5 were run as the first calibration (§3): `e1`, `e2`, `e4` and `e6` all include them.
- The would-suffice inequality (W_E) in §2.3 is written at full strength θ* only so that it can be compared with F1.
  The weak target is the same inequality with θ* replaced by any κ > 0. The split-gap failure in §2.3 kills the
  factorised (separate-return) attempt at the weak target too, and nothing else: xy ≍ T forces
  max(x, y) ≥ √(T/2π), so freezing both sides costs at least exp(−c√T/log T), below every power.

Labels follow PLAN.md:
- PROVED means argued in full here. It is elementary and has not been audited.
- COMPUTED gives a script path in this directory; everything is double precision.
- ARB means python-flint ball arithmetic, with the zero boxes certified by `telperion.arb_fakes.certify_zero_box`.
  Provenance: arb_fakes, Arda main 2dfc6eeee (PR #741).
- CITED-READ means I read the source text. CITED-2ND means I read another track's reading of it, and I name the track.
- FROM MEMORY means I did not check it this session.
- CONJECTURED and SPECULATIVE are as in PLAN.

Inputs read: PLAN.md; X3 `ominimal.md` (§3.2 O3 and "Review applied"); bb's X3 review together with
`r2_fe_term_size.py` and `out_fe_term.txt`; F1 `effective.md` §§0–4 (§4.4 in particular); H's README; paper v1.2
KT4/KT12–KT19 (`obstruction/paper.tex` l.538–612). No primary analytic-number-theory source was opened this session,
so every classical theorem below is FROM MEMORY unless it says otherwise. The Titchmarsh statements (4.11, 4.15,
7.2, (4.12.3)) were checked against the source by the reviewer (CITED-2ND, via bb's review).

Scripts and outputs (`out/`):

| script | what it does | output |
|---|---|---|
| `afe.py` | shared helpers: chi_F, main sum D_x, dual sum D*_y, splits | |
| `e1_dominance.py` | share of t on which the dual dominates, by split, σ and T, for zeta/DH/EP5, plus the AFE error | `e1_dominance.txt` |
| `e2_zero_sites.py` | main and dual at actual zeros (zeta on-line; DH and EP5 off-line and on-line) and at random points | `e2_zero_sites.txt` |
| `e3_ff_fake.py` | genus-2 function-field fakes with FE, Euler product, integer point counts and an off-line zero | `e3_ff_fake.txt` |
| `e4_arb.py` | Arb enclosures of main and dual on certified zero boxes | `e4_arb.txt`, `e4_arb.cert.json` |
| `e5_meansquare.py` | predicted against measured mean-square ratio of dual to main | `e5_meansquare.txt` |
| `e6_small_values.py` | small-value frequencies P(\|F\| < ε): zeta against DH/EP5 | `e6_small_values.txt` |
| `e7_chi_phase.py` | the χ shift cocycle: modulus and phase against Stirling | `e7_chi_phase.txt` |

---

## 0. Summary

1. **The dual term is the tail (Lemma E1, PROVED given the AFE).** In σ > 1/2 the reflected term of the
   approximate functional equation is, up to the AFE error, the analytic continuation of the Dirichlet tail:
   χ(s)D*_y(1−s) = ζ(s) − D_x(s) − E.
   - So a main/dual "coincidence" D_x(ρ0) = −χ(ρ0)D*_y(1−ρ0) is the identity D_x(ρ0) = −(ζ − D_x)(ρ0). It holds for
     every split x·y = t/2π at once, and it carries no information beyond ζ(ρ0) = 0.
   - Whether the dual term "dominates" depends on the split, not on ζ.
   - The FE partner 1−ρ̄0 gives the same equation again (Lemma E2).
2. **Regime (§2.1, COMPUTED; mean square PROVED given the classical mean value).**
   - The dual-to-main mean-square ratio is (ζ(2σ) − H_x(2σ))/H_x(2σ), with H_x(2σ) = Σ_{n≤x} n^{−2σ}. That is about
     x^{1−2σ}/((2σ−1)ζ(2σ)), a function of the split x only. `e5` matches it to within 30%.
   - **Fixed x:** the dual dominates on a share of t that tends to a constant, steady from T = 3·10³ to 3·10⁵ (`e1`).
     For x = 2.5 it is 0.12–0.39 across σ = 0.6–0.9, and it is smaller for larger fixed x. (bb's X3 20–46% concerns
     Gonek's model, whose dual is not ζ's tail; it is not an instance of this regime, and the two shares move in
     opposite directions in the truncation parameter.)
   - **x = N^a, a > 0:** the share falls with T. At the symmetric split it is ≤ 0.07 at σ = 0.6, and 0.0000 at σ = 0.9
     for T = 3·10⁵.
3. **The χ phase does not propagate in separate-return strategies (§2.2, PROVED).**
   - Under a vertical shift τ, χ picks up the cocycle χ(s+iτ)/χ(s). Its modulus is (1+τ/t)^{1/2−σ} → 0 and its phase is
     −τ log(t/2π) − τ²/2t + O(τ³/t²). `e7` checks both to 6 digits.
   - In the linear window |τ| ≪ √γ0 the χ phase adds exactly one extra frequency, log(γ0/2π), to the Kronecker
     system. For strategies in which main and dual must return SEPARATELY this is one more constraint, not a source.
     A near-zero needs only the sum to return, so this says nothing about other strategies.
   - That window is O(1) as T → ∞ in any case.
   - |χ| → 0 is compensated by the growth of the dual's length: the dual's size is ≍ x^{1/2−σ}, a function of the
     split alone (E1). The cocycle's modulus carries no invariant information. (The pre-review claim "the FE works
     against recurrence" is WITHDRAWN.)
4. **Would-suffice and failure (§2.3).** The FE form (W_E) is equivalent to F1's (W) (PROVED via E1, and trivial).
   The factorised (separate-return) attempt needs both x ≲ log T and y ≲ log T to freeze both sides, but xy ≍ T forces
   max(x, y) ≥ √(T/2π): this is the **split gap**. It kills only factorised / separate-return attempts.
5. **Calibration (§3).**
   - DH and EP5 have the same FE type. At their off-line zeros, **at the symmetric split** (ARB on 6 certified boxes;
     COMPUTED on 480), the reflected term has its typical size (sizeR 0.63–0.79 against 0.68–0.88 at random points)
     and the main sum is atypically small (depth 0.14–0.25 against 0.63–1.0).
   - By E1 this is a statement about the split, consistent with (not evidence for) the FE being inert. The same DH
     zero is a balanced coincidence of two typical-size terms at x = 2.5 (depthM 0.82, sizeR 0.81; bb).
   - EP5 has an ARB-certified zero at β = 1.011, where |χ| ≤ 0.00102 and the series converges absolutely, and the
     "coincidence" there looks the same.
   - At ζ's on-line zeros |M| = |R| identically, since |χ| = 1. That is the Hardy mechanism, which lives on the line
     and is shared by DH and EP5.
   - **The extra ingredient** an FE mechanism needs is that small values of the main side are rare: the Euler-product
     lower tail.
     - `e6` measures it. For DH and EP5, P(|F| < ε) scales as ε², with ratio 0.09–0.13 per factor 3 against 1/9.
     - For ζ, no point with |ζ(σ+it)| < 0.03 (σ = 0.6) or < 0.1 (σ ≥ 0.75) occurs on t ∈ [100, 3100].
   - **The formal triple is not enough.** There is an explicit genus-2 function-field object with FE + Euler
     product with non-negative integer place counts + integer coefficients + an off-line zero (verified by session
     bb; certified by track T): q = 3, P = 1 − 2T + 9T² − 6T³ + 9T⁴, zero at Re s = 0.87479 (§3.3).
     - It refutes mechanisms whose only inputs are formal: an FE Λ(s) = Λ(1−s) with |χ| ≠ 1 off the line, an Euler
       product over places with non-negative integer place counts, and integer coefficients (Gonek's finite toy
       among them). It is **not** a calibration object for mechanisms that use an archimedean Γ-factor (its
       χ = q^{1−2s} has t-independent modulus and a unimodular shift cocycle), Q-linear independence of the log p
       (its norms are all powers of q, so it is periodic in t, with no Bohr–Jessen limit law and no Euler-product
       lower tail), or an analytic conductor growing with t. Against the weak target (one disc, T^κ) it is not a
       refuter: its off-line zero recurs exactly.
     - FE + an Euler product over Q-independent primes (Bohr–Jessen lower tail) is therefore currently
       uncalibrated, not refuted.

---

## 1. The main/dual coincidence, made exact

### 1.1 The representations

- **Symmetric AFE** (Hardy–Littlewood; Titchmarsh, *Theory of the Riemann zeta-function*, 2nd ed., (4.12.4), proved
  as **Thm 4.15**; Thm 4.13 is the weaker form with O(x^{−σ} log|t|). CITED-2ND: checked against the source by bb).
  For 0 < σ < 1 and 2πxy = t with x, y ≥ h > 0:

  ζ(s) = Σ_{n≤x} n^{−s} + χ(s) Σ_{n≤y} n^{s−1} + O(x^{−σ}) + O(t^{1/2−σ} y^{σ−1}).

  Here χ(s) = π^{s−1/2} Γ((1−s)/2)/Γ(s/2), so ζ(s) = χ(s)ζ(1−s).
- **Riemann–Siegel** (Siegel 1932; Titchmarsh Thm 4.16; FROM MEMORY). Take x = y = N = ⌊√(t/2π)⌋. On the line,
  Z(t) = 2Σ_{n≤N} n^{−1/2} cos(θ(t) − t log n) + (−1)^{N−1}(t/2π)^{−1/4} Ψ(p) + O(t^{−3/4}), with p the fractional part
  of √(t/2π). Gabcke (1979, Göttingen thesis) gives explicit bounds for the remainders after each correction term,
  for example |R| ≤ 0.127 t^{−3/4} after the first correction for t ≥ 200 (FROM MEMORY, constant not checked).
  Off the line, the first-order error at x = y is O(t^{−σ/2}) (Titchmarsh 4.16 for complex s; FROM MEMORY).
- **Hardy–Littlewood** (Titchmarsh Thm 4.11; CITED-2ND via bb). Uniformly for σ ≥ σ0 > 0 and |t| < 2πx/C, C > 1:
  ζ(s) = Σ_{n≤x} n^{−s} − x^{1−s}/(1−s) + O(x^{−σ}). This has no dual term and no χ.
- **The other objects** (harness conventions; χ_F(s) := ε G(1−s)/G(s), so F(s) = χ_F(s)F(1−s) exactly, PROVED from
  Λ = GF = εΛ(1−s)):
  - DH (degree 1, q = 5) and EP5 (degree 2, q = 20) have real coefficients and are self-dual with ε = +1.
  - The sharp AFE F = D_x + χ_F D*_y(1−·) + E with xy = q(t/2π)^d is FROM MEMORY for degree 1 (each L(s, χ mod 5)
    has one and DH is a combination). For degree 2 with sharp cutoffs it is only an empirical statement here.
  - COMPUTED (`e1`, last column; also a direct check): at the symmetric split the relative r.m.s. AFE error is
    0.01–0.09 for all three objects, at σ ∈ {0.6, 0.75, 0.9} and t ∈ [300, 3100]. At σ = 1/2 it is 0.11–0.15 for ζ
    near t = 1000–3000 in absolute r.m.s. (about 0.05 relative), which is the (t/2π)^{−1/4}Ψ term.

### 1.2 Size and phase of χ (PROVED, Stirling; numerically checked)

- |χ(σ+it)| = (t/2π)^{1/2−σ}(1 + O(1/t)).
- arg χ(σ+it) = −t log(t/2πe) + π/4 + O(1/t), i.e. χ(1/2+it) = e^{−2iθ(t)}.
- **Shift cocycle.** χ(s+iτ)/χ(s) has modulus (1+τ/t)^{1/2−σ}(1 + O(1/t)) and argument
  −[τ log(t/2π) + (t+τ) log(1+τ/t) − τ] + O(1/t), which is −τ log(t/2π) − τ²/2t + O(|τ|³/t²).
- COMPUTED (`e7`, mpmath, 30 digits, σ ∈ {0.6, 0.85}, t ∈ {100, 1000}, τ ≤ 3000): the modulus agrees with
  (1+τ/t)^{1/2−σ} to 6 digits, and the unwrapped phase agrees with the closed form to ≤ 4·10^{−4}. The quadratic
  truncation fails once τ ≳ √t, as it should: at t = 100 it is off by 0.4 at τ = 30.

### 1.3 Why the dual looks small off the line, and the identity behind it

**Lemma E1 (the dual is the tail; PROVED, given the AFE).** For σ > 1/2 and any admissible split,
χ(s)D*_y(1−s) = (ζ − D_x)(s) − E(s). For σ > 1 the right side is literally Σ_{n>x} n^{−s} − E. In 1/2 < σ ≤ 1 it is
the analytic continuation of that tail. The proof is a rearrangement of the AFE. ∎

**Mean square (PROVED, given the classical mean value).** Use (1/T)∫_T^{2T} |ζ(σ+it)|² dt → ζ(2σ) for σ > 1/2
(Titchmarsh Thm 7.2; CITED-2ND via bb). Use the diagonal evaluation of (1/T)∫ ζ conj(D_x) and of |D_x|², which is
Montgomery–Vaughan with x fixed. Together these give

  (1/T)∫ |ζ − D_x|² → ζ(2σ) − H_x(2σ),   (1/T)∫ |D_x|² → H_x(2σ),   H_x(2σ) := Σ_{n≤x} n^{−2σ}.

So the dual-to-main mean-square ratio is (ζ(2σ) − H_x(2σ))/H_x(2σ) ~ x^{1−2σ}/((2σ−1)ζ(2σ)) as x → ∞.
- At finite t the tail is effectively cut at n ≈ t/2π, which gives (H_{t/2π} − H_x)/H_x.
- COMPUTED (`e5`, ζ, T = 3·10⁵, a 100-unit window): the measured ratios are 0.0071 at x = 219, σ = 0.9 (predicted
  0.0089) and 0.0438 at x = 219, σ = 0.75 (predicted 0.0508). All 21 rows agree to within 30%, which is consistent
  with window noise.

**Why this seems to kill FE-forcing off the line.**
- For every split with x → ∞, the dual is negligible in mean square, at size x^{1/2−σ}.
- So a zero at σ > 1/2 is a point where the main sum is atypically small, about as small as the tail.
- The FE term looks like a passive correction of size t^{−(σ−1/2)/2} at the symmetric split.

**Why "dual small" is the wrong reading (PROVED).** By E1 the size of the dual is a property of the split. Moving x
along xy = t/2π moves terms between the two sides, and the HL form (x ≍ t) has no dual at all. The invariant content
of "main + dual = 0 at ρ0" is "ζ(ρ0) = 0". The FE adds a *formula* for the tail (a short sum of length y times χ),
not a constraint on where the tail can cancel the head.

**Lemma E2 (the partner gives the same equation; PROVED).** Write the AFE at 1−s with the roles of x and y swapped.
Multiplying it by χ(s), and using χ(s)χ(1−s) = 1, gives back the AFE at s. Since the coefficients are real (ζ, DH,
EP5), F(1−ρ̄0) = conj F(1−ρ0) = 0 is the same equation as at ρ0, conjugated. So the pairing ρ0 ↔ 1−ρ̄0 supplies no
second independent coincidence. It is a symmetry of the zero set *at fixed height*, and gives no transport in t. ∎

---

## 2. The attempt

### 2.1 When is the dual not negligible for σ > 1/2? (COMPUTED `e1`; regimes PROVED or CONJECTURED as marked)

`e1` measures the share of t ∈ [T, T+100] (dt = 0.01) on which |χD*_y(1−s)| > |D_x(s)|. N := q(t/2π)^d.

| ζ, σ = 0.75 | x = N^0.1 | N^0.25 | N^0.5 (symmetric) | N^0.75 | x = 2.5 | x = 13.5 | x = 50.5 |
|---|---|---|---|---|---|---|---|
| T = 3·10² | 0.275 | 0.277 | 0.043 | 0.058 | 0.269 | 0.058 | – |
| T = 3·10³ | 0.320 | 0.162 | 0.033 | 0.020 | 0.229 | 0.064 | 0.035 |
| T = 3·10⁴ | 0.234 | 0.078 | 0.025 | 0.006 | 0.236 | 0.049 | 0.032 |
| T = 3·10⁵ | 0.199 | 0.063 | 0.004 | 0.000 | 0.201 | 0.065 | 0.039 |

The same table at σ = 0.9 and T = 3·10⁵ reads 0.121, 0.019, 0.0000, 0.0000 | 0.123, 0.021, 0.0000. At σ = 0.6 it reads
0.356, 0.257, 0.046, 0.100 | 0.36, 0.26, 0.14. DH behaves the same way: σ = 0.75, x = 2.5 gives 0.125 at both
T = 3·10³ and 3·10⁴, and the symmetric split gives 0.015 → 0.009. EP5 (T ≤ 3000): symmetric split 0.054 → 0.024 at
σ = 0.75.

**Characterisation.**
1. **Fixed truncation x (PROVED in outline + COMPUTED).**
   - As t → ∞ the pair (D_x(σ+it), (ζ − D_x)(σ+it)) has a limit law: Bohr–Jessen/Bagchi applied to a fixed polynomial
     and to ζ (FROM MEMORY).
   - So the share tends to a constant p(σ, x) ∈ (0, 1). `e1` shows it flat from 3·10³ to 3·10⁵: x = 2.5 gives
     0.39/0.38/0.36 at σ = 0.6 and 0.23/0.24/0.20 at σ = 0.75.
   - bb's 20–46% (`r2_fe_term_size.py`) is NOT an instance of this regime (corrected after review). Both are
     pointwise shares, but of different objects: Gonek's model A_X = P_X(s) + χ(s)P_X(1−s) uses a "dual" that is an
     Euler product evaluated at Re = 1−σ < 1/2, which is not ζ's tail. bb's share GROWS with X (σ = 0.9: 0.23, 0.40,
     0.46 for X = 13, 50, 200), while the fixed-x AFE share FALLS with x (σ = 0.75, T = 3·10⁴: 0.236, 0.049, 0.032
     for x = 2.5, 13.5, 50.5). The ranges overlap by accident.
     - At fixed X, log|P_X(1−s)/P_X(s)| is a *bounded* almost periodic function of t, of size at most G(X, σ) := Σ Λ_X(n)(n^{σ−1} + n^{−σ})/log n.
     - Its dominance therefore disappears once (σ − 1/2) log(t/2π) > G(X, σ) + O(1/t) (PROVED; G uses |Λ_X|).
     - For X = 50 that happens far beyond t = 600.
2. **Growing truncation x = N^a, a > 0 (COMPUTED; rate CONJECTURED).**
   - The share falls with T for every a > 0 and every σ tested.
   - Dominance requires |ζ| ≤ |D_x| + |ζ − D_x| < 2|ζ − D_x| + |E|, so it is a small-value event of ζ at scale
     x^{1/2−σ} (PROVED, triangle inequality).
   - In the Euler-product model its probability is exp(−I_σ(a(σ−1/2) log N + O(1))), with I_σ(L) ≍
     L^{1/(1−σ)}(log L)^{σ/(1−σ)} (the lower-tail rate, F1 §3.3). That is smaller than any power of T: CONJECTURED,
     since no unconditional small-value result for ζ at polynomial scale is known.
   - For DH/EP5, whose limit laws charge 0 with density, the model gives a share ≍ x^{1−2σ} = T^{−a d(2σ−1)}
     (CONJECTURED, model).
   - The two rates are NOT separated at accessible heights. At σ = 0.6 and the symmetric split, ζ gives 0.066, 0.063,
     0.046 and DH gives 0.031, 0.048, 0.047 at T = 3·10³, 3·10⁴, 3·10⁵.
3. **Near the line, σ − 1/2 ≲ 1/log x.** Here x^{1−2σ} ≈ 1 and (2σ−1)ζ(2σ) ≈ 1, so the dual and main are comparable
   for every split, and the dual dominates about half the time. This is the only regime where the FE is genuinely
   two-sided. It is the critical-line regime, and it is the same for DH and EP5 (σ = 1/2: |M| = |R| identically, §3).

So, exactly: **the dual is non-negligible either because the split is short (fixed x), which is a property of the
representation, or because σ is within O(1/log x) of 1/2.** At fixed σ > 1/2 and any growing split, its dominance is
a small-value event of ζ itself.

### 2.2 Does a zero at ρ0 propagate through the χ phase? (PROVED, elementary)

Fix ρ0 = β0 + iγ0 and shift by τ. In the shifted AFE (split at height γ0+τ), dual term n carries:
- modulus factor |χ(ρ0+iτ)/χ(ρ0)| = (1+τ/γ0)^{1/2−β0}(1 + O(1/γ0));
- phase change −τ log(γ0/(2πn)) − τ²/(2γ0) + O(|τ|³/γ0²) (§1.2, plus n^{iτ}).

The main term n carries phase −τ log n.

Three conclusions follow.

- **(a) Linear window, |τ| ≪ √γ0.** The quadratic term is negligible. For the main and dual to return together, τ
  must satisfy τ log n ≈ 0 mod 2π for n ≤ max(x, y), *and* τ log(γ0/2π) ≈ 0 mod 2π. So the χ phase contributes
  exactly one extra frequency, log(γ0/2π), which is the only non-integral one (it is θ′ doubled). The joint return set
  is a subset of the main-only return set. **For the separate-return strategy, the χ phase is a constraint, not a
  source of returns.** A near-zero needs only the *sum* main + dual to return, so the factorisation is sufficient but
  not necessary, and this says nothing about strategies that do not factor (bb).
- **(b) The window is O(1).** (W) needs measure ≥ T^{θ*+δ} → ∞ with γ0 fixed and T → ∞. A window of length
  ≍ √γ0 contributes O(1). The "smooth non-linear
  θ(t)" structure at the base point is therefore irrelevant at the scales (W) needs.
- **(c) Beyond the window, |τ| ≫ √γ0 (CORRECTED after review; the pre-review claim is WITHDRAWN).**
  - At height ≈ τ ≫ γ0 the dual is a different polynomial: its length y ∝ t grows while |χ| ≈ (τ/2π)^{1/2−β0} decays.
  - **Withdrawn:** "the dual is smaller by (τ/γ0)^{1/2−β0}, so the FE makes recurrence harder as T grows". That
    ignored the length. |χ| multiplies Σ_{n≤y} n^{s−1}, of typical size ≈ y^{σ−1/2}, and the product is ≈ x^{1/2−σ},
    exactly as E1 and the mean-square formula say.
    - At fixed x the dual's size is flat in height: e1's ms ratio at x = 2.5, σ = 0.75 is 0.78, 0.89, 0.91, 0.87 for
      T = 3·10², …, 3·10⁵; bb measures rms dual 1.06, 1.37, 1.17 at T = 10³, 10⁴, 10⁵ (the withdrawn factor would
      predict 1, 0.56, 0.32).
    - At the symmetric split the decay is t^{(1/2−σ)/2}, half the withdrawn exponent, and by E1 it is a property of
      the coordinate, not of ζ.
  - **Replacement:** |χ| → 0 is compensated by the growth of the dual's length; the dual's size is ≍ x^{1/2−σ}, a
    function of the split alone (E1). The cocycle's modulus carries no invariant information.
  - In the HL form the dual polynomial is just the long tail Σ_{x<n≲t} n^{−s}. All its phases are τ log n, which are
    linear, so this is F1's withdrawal (§4.4) restated: the chirp is the tail seen through a different coordinate.

### 2.3 The inequality that would suffice, and where it fails

**(W_E).** For some admissible disc D = {|s − ρ0| ≤ r}, with m = min_{∂D}|ζ|, and some δ > 0, along a sequence T → ∞:

  meas{τ ≤ T : max_{s∈∂D} |A_τ(s) − A_0(s)| < m − 2 sup_{∂D+iτ}|E|} ≥ T^{θ*(β0−r)+δ},

where A_τ(s) = D_{x_τ}(s+iτ) + χ(s+iτ) D*_{y_τ}(1−s−iτ) is the AFE approximant at height γ0+τ, with x_τ y_τ = (γ0+τ)/2π.

- **(W_E) ⇔ (W) (PROVED via E1; trivial).** At τ = 0, take A_0 := ζ, or a split at the base point with |E| ≪ m. For τ → ∞ at
  the symmetric split, sup|E| = O(τ^{−σ/2}) → 0. So (W_E) and F1's (W) differ only by an o(1) change of ε. The FE
  form is (W) restated.
- **The factorised attempt** bounds (W_E) below by P(main returns) · P(dual returns | main returns).
  - Main returns. Freezing D_x by effective Kronecker costs (2η)^{π(x)} = exp(−(1−σ)x(1+o(1))) (F1 §3.1). That stays
    above T^{θ*−1+δ} only if **x ≲ (1−θ*−δ) log T/(1−σ)**.
  - Dual returns. With x ≲ log T, y ≍ T/log T. By E1 the dual is the entire tail, and "dual returns" is exactly F1's
    step (iv) (the non-Euler remainder recurring at probability T^{−c}). That is the RH-equivalent statement, with
    nothing gained.
  - Freezing the dual costs exp(−cy) in the same way, so it needs y ≲ log T (corrected after review; the pre-review
    "y = O(1), i.e. x ≍ T" was too strong).
  - **This is where it fails: the split gap.** xy ≍ T forces max(x, y) ≥ √(T/2π), so freezing both sides costs at
    least exp(−c√T/log T), below every power T^{−A}. This is exact, and it kills **only factorised / separate-return
    attempts** (the near-zero needs only the sum to return).
- **What is missing, in FE language.** A lower bound on the joint recurrence of (D_x, χD*_y(1−·)) at probability
  T^{θ*−1+δ}, at a pair of values the limit law does not charge (KT19). E1 identifies this with the lower bound F1
  asks for. The FE supplies a formula for the second coordinate, not a law for the pair.

---

## 3. Calibration on DH, EP5 and ζ

### 3.1 The logic (PROVED)

DH (degree 1, q = 5) and EP5 (degree 2, q = 20) have the same FE type as an L-function: Λ(s) = Λ(1−s), ε = +1,
real coefficients, the same AFE shape and the same χ size and phase (§1.2 with q). Both have off-line zeros:
- DH: 84 to T = 2000 and 535 listed to T = 10⁴;
- EP5: 532 to T = 2000 (H README, COMPUTED; boxes in §3.2 are ARB).

So every mechanism whose input is the FE, the AFE coincidence, or the size or phase of χ alone is refuted:
- KT4 (DH): "the construction must fail for DH at a definite step";
- KT12 (sums of Euler products: EP5).

This applies to §2.2 and §2.3 verbatim, since nothing there uses anything DH lacks. **Scope (bb):** this refutes
FE-only routes to the full-strength (W). It cannot refute FE-only routes to the weak T^κ target, because the weak
target is TRUE for DH (Voronin joint universality for L(s, χ), L(s, χ̄) mod 5 + Rouché; FROM MEMORY) and for the FF
fake (exact recurrence).

### 3.2 Main and dual at the actual zeros

**COMPUTED (`e2`).** Symmetric split (every label below is relative to this split; see (5b) of the review). depthM = |D_x(ρ)| / r.m.s. of D_x over [γ−5, γ+5] at σ = β, and
sizeR = |R(ρ)| / r.m.s. of R. Each row is a median over a quarter of the sample.

| object, points | n | median β | depthM | sizeR | rmsR/rmsM | median distance to a zero of D_x alone |
|---|---|---|---|---|---|---|
| ζ on-line zeros (t ≤ 2000) | 200 | 0.5 | 0.43–0.63 | = depthM (\|M\| = \|R\|) | 1 | 0.20–0.26 |
| ζ random, σ = 1/2 | 200 | 0.5 | 0.67–0.95 | = depthM | 1 | 0.26–0.39 |
| ζ random, σ = 0.85 | 200 | 0.85 | 0.67–0.90 | 0.74–0.93 | 0.28–0.42 | 0.36–0.38 |
| DH off-line zeros, β > 0.6 (t ≤ 10⁴) | 240 | 0.69–0.73 | **0.21–0.25** | 0.66–0.77 | 0.27–0.38 | 0.12–0.17 |
| DH random, same β | 240 | 0.70 | 0.86–1.01 | 0.74–0.88 | 0.30–0.39 | 0.26–0.35 |
| EP5 off-line zeros, β > 0.6 (t ≤ 3000) | 240 | 0.68–0.74 | **0.14–0.20** | 0.63–0.79 | 0.26–0.32 | 0.08–0.11 |
| EP5 random, same β | 240 | 0.70–0.75 | 0.63–0.91 | 0.68–0.74 | 0.21–0.31 | 0.17–0.24 |
| DH / EP5 on-line zeros | 120 each | 0.5 | 0.66–0.90 / 0.46–0.53 | = depthM | 1 | 0.17–0.33 |

**ARB (`e4_arb.py`, `out/e4_arb.cert.json`; independently rechecked and ACCEPTED by track T, `wall3/T/certs/E_e4_recheck.cert.json`: boxes re-certified, EP5 r_Q(n) by exact lattice count, χ checked against F(s)/F(1−s) to ≤ 1e−41, all 9 rows overlap).** For each row, `certify_zero_box` proved exactly one zero in the box
[β ± 10⁻⁶] × [γ ± 10⁻⁶] (two windings at 96 and 144 bits that agree). The enclosures then hold over the whole box.

| object | zero (centre) | x = y | \|χ\| | \|M\| | \|R\| | \|M + R\| (AFE error) |
|---|---|---|---|---|---|---|
| ζ | 0.5 + 14.1347i | 1 | [0.99998, 1.00002] | [1, 1] | [0.99998, 1.00002] | [0.3144, 0.3145] |
| ζ | 0.5 + 812.7711i | 11 | [0.99998, 1.00002] | [1.71854, 1.71857] | [1.7185, 1.7186] | [0.1220, 0.1222] |
| ζ | 0.5 + 1981.7488i | 17 | [0.99998, 1.00002] | [0.21510, 0.21515] | [0.21508, 0.21516] | [0.1208, 0.1209] |
| DH | 0.60002 + 8116.1706i | 80 | [0.41582, 0.41584] | [0.66230, 0.66237] | [0.65735, 0.65746] | [0.0395, 0.0397] |
| DH | 0.70541 + 7121.0180i | 75 | [0.16944, 0.16945] | [0.28620, 0.28625] | [0.26574, 0.26582] | [0.0249, 0.0250] |
| DH | 0.89775 + 2442.5303i | 44 | [0.049197, 0.049199] | [0.14281, 0.14283] | [0.17152, 0.17154] | [0.0293, 0.0294] |
| EP5 | 0.60042 + 493.2268i | 351 | [0.30814, 0.30817] | [1.1165, 1.1172] | [1.1203, 1.1212] | [0.3192, 0.3208] |
| EP5 | 0.72485 + 64.9919i | 46 | [0.17830, 0.17831] | [0.93550, 0.93562] | [0.95684, 0.95705] | [0.0240, 0.0243] |
| EP5 | **1.01105** + 1193.9464i | 849 | [0.0010137, 0.0010139] | [0.12012, 0.12025] | [0.11484, 0.11491] | [0.0209, 0.0211] |

**What the numbers say.**
- **ζ on the line:** |M| = |R| exactly (PROVED: on σ = 1/2, R = χ·conj(M) and |χ| = 1). A zero is a *phase*
  coincidence of two equal-size terms. This is the Hardy mechanism (Z(t) real) and it is FE-forced. The same holds
  verbatim for DH and EP5 (last row of the e2 table; H counts 1861 and 2923 on-line zeros to T = 2000).
  - It is the one genuine FE lower-bound mechanism known: Hardy's infinitely many zeros, Selberg's positive
    proportion, Levinson and Conrey (all FROM MEMORY).
  - All of it lives on σ = 1/2, so it counts on-line zeros and is silent about off-line ones.
- **At the symmetric split** the reflected term is of typical size at the fakes' off-line zeros (sizeR 0.63–0.79
  against 0.68–0.88 at random points of the same β), and the main sum is 4–7 times smaller than typical (depth
  0.14–0.25 against 0.63–1.0). By E1 this is a statement about the split, consistent with (not evidence for) the FE
  being inert. (Corrected after review: the pre-review "main-side event, FE a bystander" is not split-invariant.)
  - At a zero |M| ≈ |R|, so depthM ≈ sizeR·(rmsR/rmsM); with rmsR/rmsM ≈ 0.3 a depth near 0.2 is nearly forced.
  - bb, same DH zero 0.7054 + 7121.018i at four splits: x = 2.5 gives depthM 0.82, sizeR 0.81; N^0.25 gives 0.60,
    0.81; symmetric gives 0.21, 0.52; N^0.75 gives 0.13, 0.70. At x ≍ t (Hardy–Littlewood) there is no dual at all.
    The invariant statement is the trivial one: |ζ| is small there.
- **The EP5 zero at β = 1.011** (ARB-certified box) lies where Σ a_n n^{−s} converges absolutely and |χ| ≤ 0.00102.
  It still shows the same "coincidence" |M| ≈ |R| ≈ 0.12, because R there is just the tail Σ_{n>849} a_n n^{−s} (E1).
  This is the sharpest illustration that the coincidence picture records the zero and nothing about the FE.

### 3.3 The extra ingredient, tested

A surviving version must make **small values of the main side rare**, at the scale x^{1/2−σ} of the tail (§2.1(2)).
For ζ the source is the Euler product: the limit law is the law of a random Euler product, it does not charge 0, and
its lower tail is exp(−I_σ(L)) (F1 §3.3; Bohr–Jessen FROM MEMORY). DH and EP5 lack it: each is a sum of Euler
products, whose law has a density at 0, so P(|F| < ε) ≍ ε² (CONJECTURED as a model statement; standard heuristic).

**COMPUTED (`e6`, t ∈ [100, 3100], dt = 0.005, 6·10⁵ points, about 3·10⁴ of them effectively independent):**

| object | σ | P(\|F\|<0.3) | P(<0.1) | P(<0.03) | P(<0.01) | P(<0.1)/P(<0.3) (ε²-law: 0.111) |
|---|---|---|---|---|---|---|
| ζ | 0.60 | 9.0e−2 | 1.8e−3 | **0** | **0** | 0.020 |
| ζ | 0.75 | 2.2e−2 | **0** | 0 | 0 | 0 |
| ζ | 0.90 | 2.8e−3 | **0** | 0 | 0 | 0 |
| DH | 0.60 | 3.8e−2 | 3.6e−3 | 3.4e−4 | 3.5e−5 | 0.095 |
| DH | 0.75 | 2.0e−2 | 1.9e−3 | 1.9e−4 | 1.7e−5 | 0.095 |
| EP5 | 0.60 | 1.7e−2 | 1.6e−3 | 1.2e−4 | 1.3e−5 | 0.091 |
| EP5 | 0.75 | 1.4e−2 | 1.8e−3 | 1.5e−4 | 1.5e−5 | 0.125 |

(DH and EP5 at σ = 0.9 are in the output file. Their ratios are 0.026 and 0.119, and DH there is limited by sample
size.)

The ingredient separates cleanly at small ε. **But at the scale of the reflected term it does not separate yet.**
P(|F| < |R|) at the symmetric split is 0.29/0.076/0.004 for ζ against 0.19/0.022/0.002 for DH (σ = 0.6/0.75/0.9). ζ
is the *larger* one, because the reflected term's scale, about 0.3–0.6 at these heights, is still above the ε where
the Euler lower tail bites.

**The formal triple FE + product over places + integrality is not enough (COMPUTED `e3`, exact integer arithmetic).**
- **The object (verified by session bb; this text revised under "Review applied" item 1).**
  Z(T) = P(T)/((1−T)(1−qT)) with T = q^{−s}, q = 3, P(T) = 1 − 2T + 9T² − 6T³ + 9T⁴.
  - **FE.** The coefficients satisfy c4 = q²c0 (9 = 9·1) and c3 = q·c1 (−6 = 3·(−2)). So
    Λ(s) = q^{s}Z(q^{−s}) = Λ(1−s), with χ(s) = q^{2(1/2−s)} and |χ| ≠ 1 off the line.
  - **Off-line zero.** The inverse roots have moduli 2.614 and 1.147, giving Re s = 0.87479 and its mirror 0.12521,
    not 1/2. So P is not the L-polynomial of any curve: Weil forces |α| = √q.
  - **Genuine Euler product.** The place counts n_d = (1/d)Σ_{e|d} μ(d/e)N_e, from N_m = q^m + 1 − Σα^m, are
    non-negative integers. They are 2, 11, 18, 3, 0, 104, …, with N_1 = 2 and N_2 = 24, and n_5 = 0 is allowed. They
    are exact for d ≤ 1500 (`e3`) and ≥ 0 for every d, since the q^d term dominates (every |α| ≤ 2.61 < 3), with
    n_d ~ q^d/d. So Z = Π_d (1 − T^d)^{−n_d}, a product over "places".
    - Integer coefficients a_d ≥ 0 of Z alone would NOT give this; the place counts do.
  - **Certification (track T, ACCEPTED).** The inverse-root moduli are ARB: |α| = 2.61445798887572 and
    1.14746536864035, giving Re s = 0.874791603842524 and 0.125208396157476, both certified off the line.
    - The FE relations are EXACT.
    - n_d ≥ 0 is EXACT for d ≤ 1500, and an elementary tail bound from d = 11 extends it to every d.
    - `FFFake.lean` (fe_rel, place_counts_ok for d ≤ 12, place_counts_nonneg, N1_N2): KERNEL (finite arithmetic on
      local definitions; the link to the fake's Z(T) is definitional, not kernel-checked). These theorems are `decide` over a
      hand-coded Newton recurrence `psums`, a local `mu` and N m = q^m + 1 − p_m (core Lean, axioms [propext] only).
      The kernel certifies that these integer recurrences produce these numbers. It does NOT certify that `psums` are
      P's inverse-root power sums, that `mu` is Möbius, or anything about Z(T) or its zeros.
    - The substantive cross-check is that the values match bb's independent computation (2, 11, 18, 3, 0, 104, …;
      N_1 = 2, N_2 = 24) and `e3`.
    - A negative control (n_5 = 1) is rejected.
    - Files: `wall3/T/lean/FFFake.lean`, `wall3/T/certs/E_ff_fake.cert.json`.
  - **Integer coefficients.** P, and hence Z, have integer coefficients.
  - **Scope (review text).** It refutes mechanisms whose only inputs are formal: an FE Λ(s) = Λ(1−s) with |χ| ≠ 1
    off the line, an Euler product over places with non-negative integer place counts, and integer coefficients
    (Gonek's finite toy among them). It is **not** a calibration object for mechanisms that use an archimedean
    Γ-factor (its χ = q^{1−2s} has t-independent modulus and a unimodular shift cocycle), Q-linear independence of
    the log p (its norms are all powers of q, so it is periodic in t, with no Bohr–Jessen limit law and no
    Euler-product lower tail), or an analytic conductor growing with t. Against the weak target (one disc, T^κ) it
    is not a refuter: its off-line zero recurs exactly.
  - What actually separates it from a curve is Weil's positivity (Hodge index on C × C), which a formal P lacks; not
    FE, Euler product or integrality (bb).
- There are 17 (q = 3), 79 (q = 4) and 198 (q = 5) such P in the search box.
- So the formal triple does not force RH. In particular Gonek's finite toy mechanism (zero-free Euler
  product + |χ| ≠ 1 ⇒ zeros only where |χ| = 1; X3 §3.2, CITED-2ND), insofar as it uses only these inputs, asserts
  RH for these objects, and they fail it.
  This confirms bb's remark in X3 with explicit objects.
- What they lack is density (their zeros are periodic in t, so ≍ T at each off-line abscissa), (R) (1/Z has
  coefficients ≍ q^{βd} = n^β) and ζ-strength (F). In the FF world "N_d = q^d + O(q^{d/2})" *is* RH, so (F) at that
  strength is the theorem itself.

**Where that leaves the ingredient list.**

| ingredient set used by an FE mechanism | refuted by |
|---|---|
| FE only (AFE, χ size/phase, ρ ↔ 1−ρ̄) | DH, EP5 (KT4, KT12) |
| FE + sum of Euler products | EP5, EPQ2 (KT12) |
| FE + Euler product over places + integrality, **without** archimedean place and with commensurable log-norms (no lower tail) | genus-2 FF fake q = 3 (`e3`, verified by bb) |
| FE + Euler product over Q-independent primes (Bohr–Jessen lower tail) + integrality, no density | **no known clean refuter** (Selberg zeta with exceptional eigenvalue is a confounded candidate) |
| FE + Euler product + density, no integrality | Selberg zeta with an exceptional eigenvalue: finitely many real off-line zeros. FROM MEMORY; confounded by order 2, real zeros and unverified (R)/(F) (gate0), so a candidate refuter only |
| Euler product + (R) + F_θ (θ > 1/2) + density, no FE | DMV (KT14) |
| FE + Euler product + integrality + density + ζ-strength (F)/(R) | **no known object**: the missing calibration object of PLAN |

---

## 4. Verdict: NO

No FE-based lower bound on near-coincidences was found, and the ways the FE could supply one are blocked by
statements that are PROVED here (E1, E2, §2.2(a)–(c), the split gap) and that hold verbatim for DH and EP5.

**Proposed KT22 (functional-equation transport test; rescoped after review).** *Scope, part of the test:* KT22
applies only to FE inputs offered as the source of a LOWER bound for near-recurrence of an off-line (σ > 1/2) zero at
full (W) strength. It does not apply to on-line counts (Hardy, Hardy–Littlewood, Selberg, Levinson, Conrey), to
equivalences (Speiser, Levinson–Montgomery), to upper-bound uses of the FE, or to the weak T^κ target, for which DH
and the FF fake are positive instances. Within that scope, a mechanism is dead if the FE enters only through:
- (a) the reflection ρ ↦ 1−ρ̄, or any statement at a single height. It is height-preserving and gives no second
  equation (E2).
- (b) a main/dual coincidence of an approximate functional equation. The dual term is the Dirichlet tail up to the AFE
  error (E1), so the coincidence is split-dependent and is a restatement of F1's step (iv)/(W) (§2.3). For
  factorised / separate-return attempts the split gap max(x, y) ≥ √(T/2π) applies in addition.
- (c) the size or phase of χ.
  - |χ| → 0 is compensated by the growth of the dual's length; the dual's size is ≍ x^{1/2−σ}, a function of the
    split alone (E1). The cocycle's modulus carries no invariant information.
  - In the linear window the phase adds one Kronecker frequency, log(γ/2π), which is a constraint for
    separate-return strategies.
  - That window has length O(√γ0), which is O(1) against T^{θ*}.

*Calibration.* Each of (a)–(c) holds verbatim for DH and EP5 (same FE type, ≫ T off-line zeros; KT4, KT12). These
refute FE-only routes to the full (W) only. The weak target currently has **no** calibration object on the "no" side:
DH and the FF fake satisfy it.

*Not killed.*
- The FE's genuine lower-bound mechanism, the equal-modulus |χ| = 1 phase coincidence on σ = 1/2 (Hardy, Selberg,
  Levinson, Conrey). It is a theorem, but it counts on-line zeros only, and it holds for DH and EP5 too.
- Upper-bound uses of the FE (shortening to √T in density proofs).

*Escape clause.* A surviving FE mechanism must use the FE **jointly with** an input that makes the main side's small
values rare at the tail scale x^{1/2−σ}, at probability T^{−c}. The known source is the Euler product (lower tail
exp(−I_σ)). The FF fake refutes FE + Euler product + integrality only in the formal sense. It lacks the
Euler-product lower tail, so it does not bear on the escape clause's ingredient. A surviving mechanism must use the
FE jointly with a lower-tail input at scale x^{1/2−σ} and probability T^{−c}. No known object with an off-line zero
has FE + an Euler product over Q-independent primes, so this ingredient is currently uncalibrated, not refuted. As
with KT14 and KT19, the test refutes and never certifies. Its escape clause is the F1 lower bound in different
coordinates, and that is equivalent to RH.

**What this establishes.**
- In σ > 1/2 the AFE's reflected term is the Dirichlet tail (E1).
- "The dual dominates" is a property of the split. It is a fixed-truncation effect or a near-line effect
  (σ − 1/2 ≲ 1/log x). (bb's X3 20–46% is a different object.)
- For separate-return strategies the χ phase constrains recurrence rather than producing it. The cocycle's modulus
  carries no invariant information (the dual's size depends on the split alone).
- At the symmetric split, at DH's and EP5's off-line zeros, the reflected term has typical size and the main sum is
  atypically small (480 zeros COMPUTED, 6 boxes ARB). This label is split-dependent.
- An Euler-product-type small-value lower tail separates ζ from DH/EP5 numerically at ε ≤ 0.1, but not yet at the
  reflected term's own scale.
- The formal triple FE + product over places + integrality admits off-line zeros (explicit genus-2 FF object).

**What it does not establish.**
- Any statement about ζ's zeros.
- Any lower bound.
- The super-polynomial rarity of ζ's dual-dominance at growing splits. That is CONJECTURED, through the random model.
- The degree-2 sharp AFE for EP5, which is used only empirically, with its error measured.
- The Selberg-zeta row of the ingredient table, which is FROM MEMORY and confounded.
- Anything about the weak T^κ target beyond the factorised attempt; DH and the FF fake satisfy it.

Reviewed by bb (corrections applied below); promotion is the lead's and the user's call.

## 5. Reproduce

```sh
cd wall3/E
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 e1_dominance.py > out/e1_dominance.txt          # ~3 min
python3 e2_zero_sites.py > out/e2_zero_sites.txt        # ~2 min
python3 e3_ff_fake.py > out/e3_ff_fake.txt              # ~2 min
python3 e5_meansquare.py > out/e5_meansquare.txt        # needs e1's output
python3 e6_small_values.py > out/e6_small_values.txt    # ~3 min
python3 e7_chi_phase.py > out/e7_chi_phase.txt
wall2/T/venv/bin/python e4_arb.py > out/e4_arb.txt   # Arb; arb_fakes, Arda main 2dfc6eeee
```

## Review applied (2026-10-15)

Source: the lead, relaying session bb's checks.
1. **Genus-2 FF fake (§0 item 5, §3.3, ingredient table, KT22 escape clause).** bb VERIFIED the q = 3 object
   P = 1 − 2T + 9T² − 6T³ + 9T⁴. The description is now exact:
   - the FE coefficient relations c4 = q²c0 and c3 = q·c1;
   - Re s = 0.87479 and its mirror 0.12521, so it is not any curve's L-polynomial;
   - non-negative integer place counts n_d for all d (2, 11, 18, 3, 0, 104, …; N_1 = 2, N_2 = 24), which is a genuine
     Euler product;
   - recorded as "FE + Euler product with non-negative integer place counts + integer coefficients + an off-line zero
     (verified by session bb)";
   - the caveat (no archimedean place, rational in q^{−s}) is added, and the scope of "kills FE + EP + integrality"
     for ζ is marked PENDING the auditor's E review.
2. **Kill-test number.** KT20 → KT22, because track P holds KT20 and KT21.
3. **Provenance.** arb_fakes is now on Arda main, 2dfc6eeee (PR #741); the "unpushed branch" wording is replaced.
4. **Framing.** The weak target (one disc, T^κ, κ > 0) is stated up front, per the auditor's binding note.
5. **Track T certification.** The e4 table was rechecked and is ACCEPTED (ARB). The e3 fake is ACCEPTED: ARB roots,
   EXACT FE relations and n_d ≥ 0 for all d, KERNEL (finite arithmetic on local definitions; the link to the fake's Z(T) is definitional, not kernel-checked) for
   `decide` on n_1..n_12, cross-checked against bb's independent values. The arb_fakes on main is identical to
   72470dd5f.
6. **Independent review** (`[auditor's tree]/review_wall3_E/REVIEW_wall3_E_2026-10-14.md`, session bb; pre-review copy
   `out/fe_prereview_2026-10-14.md`). NO stands. E1/E2 SOUND. Citation fix: the log-free AFE is Titchmarsh Thm 4.15
   ((4.12.4)); Thm 4.13 carries O(x^{−σ} log t). Thm 4.11 uniformity is σ ≥ σ0 > 0, |t| < 2πx/C, C > 1.
7. **Reconciliation dropped.** "bb's 20–46% sits in the fixed-x regime" is withdrawn: different objects, opposite
   monotonicity in the truncation (§0 item 2, §2.1(1), "What this establishes").
8. **χ cocycle.** SOUND, now stated to apply only to separate-return strategies (§0 item 3, §2.2(a)). §2.2(c) and
   KT22(c) were WRONG: "dual smaller by (τ/γ0)^{1/2−β0}, the FE works against recurrence" ignored the dual's length
   and is WITHDRAWN; replaced by "the dual's size is ≍ x^{1/2−σ}, split-determined (E1); the cocycle's modulus
   carries no invariant information".
9. **Split gap.** The exact gap is max(x, y) ≥ √(T/2π) (cost ≥ exp(−c√T/log T)), not y = O(1). §0 item 4, §2.3,
   the Target paragraph and KT22(b) now say it kills only factorised / separate-return attempts.
10. **"Main-side event".** Now defined relative to the symmetric split, with bb's four-split counterexample; the
    evidential role of §3.2 is reduced to "consistent with, not evidence for, the FE being inert".
11. **FF fake.** The PENDING marks (§0 item 5, §3.3, ingredient table, KT22 escape clause) are replaced by the
    review's text: it refutes only the formal triple; it has no archimedean place, is periodic in t, has no Euler
    lower tail, and its zero recurs exactly, so it satisfies the weak target. A row "FE + Euler product over
    Q-independent primes → no known clean refuter" is added.
12. **KT22 rescoped.** The carve-out is now in the test statement (applies only to FE inputs offered as a source of a
    lower bound for off-line near-recurrence at full (W) strength; not to Hardy, Selberg, Levinson, Conrey, Speiser,
    Levinson–Montgomery, upper-bound uses, or the weak target). DH and the FF fake are stated to satisfy the weak
    target, so they calibrate only full-strength (W).
13. **FFFake.lean relabelled** (lead, from the auditor's reading). Its theorems are `decide` over local definitions
    (`psums`, `mu`, N m = q^m + 1 − p_m). They are now labelled "KERNEL (finite arithmetic on local definitions;
    the link to the fake's Z(T) is definitional, not kernel-checked)", not as kernel-checked place counts of the fake. Agreement
    with bb's independent computation is stated as the substantive cross-check. The ARB root moduli and the E_e4
    recheck labels are unchanged.
