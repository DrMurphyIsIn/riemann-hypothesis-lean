# DQ-1 repair wave, P2: LY-1 (torus-wide Lee–Yang / Hermite–Biehler; twist invariance; heat as Curie–Weiss)

Agent P2, 2026-10-31. Brief: dq1/REPAIR_WAVE.md (md5 80372801). conjecture1_proved = False. Nothing here is progress on RH;
no gate has been run on it.

**Inputs read (md5):**
- ly1/gates/gate0.md 33b55381;
- ly1/A/map.md e68076a9;
- ly1/B/torus.md 434df612;
- ly1/E/novelty.md 14b5a3a3;
- ly1/E/THEOREM.md cfeb76b2;
- CORE.md 9b58f3f3;
- dq1/RESEARCH_DIVE_2.md 5e06c5ba;
- dq1/SYNTHESIS.md (v2).

**Labels.**
- **CITED-READ:** read at source with the alphaXiv tools; the page or section is given.
- **PROVED:** proved here; the argument is in this memo.
- **COMPUTED:** produced by a script in P2/scripts, with its output in P2/out.
- **CERTIFIED:** an Arb interval-arithmetic winding count from Telperion's `arb_winding`. This is not a Lean kernel proof.
- **SKETCH:** an argument whose outline is given but not every step is checked.
- **FROM MEMORY:** never load-bearing here.
- Earlier LY-1 memos are records, not sources. Everything load-bearing below is re-derived, recomputed or re-read.

## Summary

1. **Theorem M (the main new tool).** This is an exact, unconditional formula for the LINE-level first-order Hermite–Biehler
   margin of a Cesàro-weighted ("Fejér") Euler model D_X = exp(Σ_{n≤X} Λ(n)(1 − log n/log X)/log n · n^{−s}):
   - m_X(t) = 2Σ_ρ Re K_L(ρ − s) − 2 Re K_L(1 − s) + (trivial-zero terms), with K_L(u) = (e^{uL} − 1)/(u²L) and L = log X.
   - For a zero on the line, Re K_L is the Fejér kernel (1 − cos vL)/(v²L), which is ≥ 0.
   - It is PROVED by the standard residue argument (the same derivation as Gonek's eq. (11), with his weight changed to
     Cesàro). It is COMPUTED against 10⁵ zeros to 1e-5 at 25 (t, X) points, with X up to 10⁷.
2. **The X-growth obstruction (O9/O2/O26) goes away under RH and moves elsewhere unconditionally.**
   - Under RH, m_X(t) ≥ −2(√X + 1)/((¼ + t²)L) − π/(tL) for every X (PROVED from Theorem M). The pole-corrected margin is
     ≥ −π/(tL) for every X.
   - COMPUTED: min m_X > 0 at every (T, X) scanned, T from 10² to 10¹² and X from 2 to 10⁷. LY-1's sharp model fails from
     X_line(T) ≈ 3 (T = 10³), 100–200 (10⁶), 10³ (10⁸), 10⁴ (10¹⁰) and 3·10⁴ (10¹²).
   - The sharp model fails because its kernel is the sign-changing sinc. Gonek's weight Λ_X is a DIFFERENCE of two Fejér
     weights: his kernel (cos vL − cos 2vL)/v² (CITED-READ, Gonek 0704.3448 eq. (44), p. 21) changes sign, and that is
     why his simplicity theorem needs X ≤ exp(C log t/Φ(t)).
3. **New obstruction O28, "positivity–approximation dichotomy" (PROVED).** No weight gives both a nonnegative line
   kernel and power-saving off-line approximation of ζ. Fejér pays with a factor exp(ζ'/ζ/L). This is why Gonek chose
   the sign-changing weight.
4. **The line-level survivor (O6/O10) is realised and calibrated.**
   - LHB-C: "m_F,X(t) ≥ 0 for X ≤ t⁴". It holds for ζ, L(χ₄) and L(χ₅), each with its own FE (0 negative values at 36
     (family, X, T) cells).
   - It FAILS for DH near exactly its off-line zeros: negativity at 114.6, 1012.8, 1018.2 and 10021.5, against the zeros
     114.16, 1012.02, 1018.80 and 10020.95.
   - It FAILS for FE-mismatched twists (χ₅ coefficients with ζ's FE: up to 43% negative) and for random completely
     multiplicative ±1 fakes (up to 28% negative).
   - So it is NOT twist-invariant (escapes (a)), and it uses primes non-trivially (escapes (b)).
   - It does NOT escape (c): it is RH up to a log log t/log t neighbourhood of the line (SKETCH).
5. **Gate 9's missing object (O11).**
   - m_X(t) is the Fejér average of the Weil symbol Ψ (CITED-READ, Zhu 2608.24827 eq. (3), p. 3). Equivalently, it is
     Weil's quadratic form on the modulated box e^{−itx}1_{[−L/2, L/2]}.
   - So the "two-leg object over Q whose sign constrains the phases" exists: it is Weil's form on (log-scale)², and its
     modulated-box slice is LY-1's line-level HB.
   - Proving its sign unconditionally FAILS at the alignment wall, the condition log t > (mass of the prime comb), which
     is LY-1's torus threshold. Zhu §16 (CITED-READ, p. 32) finds the same wall independently and calls it "an
     arithmetic problem, concerning simultaneous Diophantine properties of {log p}".
6. **The small theorem (O9).**
   - Re-proved (PROVED). The per-prime lemma is an exact factorisation, sent to Telperion `prove` (§6).
   - Sharpness is CERTIFIED by Arb: Z₂ has an off-line zero at 0.8960 + 725.1956i, below the proved height 794 (winding 1),
     and none in [0.505, 0.9] × [794, 900] (winding 0). Z₃ has an off-line zero at 0.8988 + 66308.44i, below 71 100.
   - The Cesàro version has no pole shadows and much lower heights: T^C_X ≈ 2π·exp(8√X/log X), e.g. 10³⁶ against 10¹⁷⁷ at
     X = 10⁴, y = 0.01.
7. **Heat (O4/O25).** An N-replica Curie–Weiss coupling (Ξ^N at coupling λ/N) has a large-N inviscid-Burgers threshold.
   - For an isolated pair it is 2y² against Λ = y²/2 (PROVED by characteristics). The finite-N thresholds are exact
     (Sturm): 0.5, 0.667, 0.772, …, 1.307 at N = 24 (c = 1), increasing slowly toward 2.
   - This is a genuinely different coupling, but it is (c) again: its sign is RH. There is no feature at Λ.
8. **Most promising open workaround: §5.** Unconditional positivity of the Weil form on modulated boxes beyond the
   alignment wall, via cancellation of the prime comb along the actual line. Its first concrete step is an exact
   reformulation as a large-values problem for Σ Λ(n)(1 − log n/L)n^{−1/2−it}, plus a resonance-method test of the RH bound.

---

## 1. Obstruction ledger

Quotes are verbatim, with file:line under ly1/. "Type" gives the brief's priority class:
- **S:** the round's survivor or "what would change the verdict" line;
- **U:** unproved or narrowly scoped;
- **P:** proved.

| # | Verbatim (abridged only by "…") | file:line | type |
|---|---|---|---|
| O1 | "Torus-wide HB fails for ζ's Dirichlet lifts from N = 3 at every height … For N ≥ 19 it fails up to σ ≥ 1." | gates/gate0.md:14–15 | P |
| O2 | "Euler-product lifts. The torus sup factorises over primes. Full-strip HB fails at every height for every X. Near-line HB needs Q > exp(S_X), i.e. X ≲ (log Q)²/16, so it fails in the approximation regime and as X → ∞." | gate0.md:16–17 | P |
| O3 | "Twist invariance (PROVED). z_p → e^{iθ_p}z_p preserves the torus-wide condition. It therefore cannot distinguish ζ from any completely multiplicative unimodular twist." | gate0.md:18–20 | P |
| O4 | "Heat coupling. It is a rank-one Curie-Weiss ferromagnetic coupling along the Kronecker direction … There is no feature at t = 0.2812: 'Lee-Yang at coupling Λ' is a restatement." | gate0.md:21–23 | P |
| O5 | "Knauf's chain is a proved ferromagnet, but the zeros sit past its phase transition, where Lee-Yang does not apply." | gate0.md:24–25 | P |
| O6 | "ζ's specialness is a property of the line, not of the torus. In the regime N ≈ √(t/2π), the position of a short Kronecker segment relative to the archimedean phase is what matters." | gate0.md:28–29 | S |
| O7 | "FE-mismatched fakes give 13-31%, but those controls are unfair (their FE is mismatched by construction)." | gate0.md:30–31 | U |
| O8 | "Any statement of this kind that is uniform in N is RH-equivalent: Bagchi's strong recurrence, or Lagarias's Re ξ'/ξ > 0 on the curve." | gate0.md:32–33 | S |
| O9 | "Possible small theorem … RH for the holomorphic Euler model … above the explicit height Q_X(y_c) … It does not approach ζ: X is fixed, and Q_X grows like exp(c√X)." | gate0.md:34–38 | S |
| O10 | "the positivity must be non-translation-invariant on the Bohr torus … The Dyson/Lee-Yang machinery (ACV, Kurasov-Sarnak) is intrinsically translation-invariant on the torus, so it cannot supply this." | gate0.md:49–51 | S |
| O11 | "Every known sign (unitarity, Rosati, Hodge index, Δ ≥ 0, ...) constrains the MODULUS only … Missing object: a two-leg object over Q, the analogue of C×C with partial Frobenii, whose sign constrains the phases." | gate0.md:59–63 | S |
| O12 | "So for a Dirichlet polynomial in prime coordinates, 'zero-free on the whole slice tori' is equivalent to real-rootedness by Kronecker and Levin's lemma. It is not stronger." | A/map.md:31 | P |
| O13 | "Every infinite-frequency extension found needs bounded spectrum and absolute convergence. ζ violates both." | A/map.md:144 | P |
| O14 | "Conrey-Li …: de Branges's positivity conditions, which would imply GRH, fail for the de Branges spaces of ζ and L(s, χ_4)." | A/map.md:203 | P |
| O15 | "Newman-Wu show that this two-component, log-correlated class does not inherit Lee-Yang." | A/map.md:75 | P |
| O16 | "At N = √(t/2π) the same count allows up to about half the zeros off the line. The HB mechanism gives nothing in the AFE regime." | A/map.md:186 | U |
| O17 | "He rejects the holomorphic P_X(s) + χP_X(1−s) as 'not a good guess' for approximation reasons" | A/map.md:195 | U |
| O18 | "Q3 (UNTESTED): is there a sign-definite 'Lee-Yang pair' structure … a cone K (Alon-Kummer) adapted to the curve" | A/map.md:265 | U |
| O19 | "It has the WRONG sign for N ≥ 5, so there is no same-sign polynomial representation in prime coordinates." | B/torus.md:25 | P |
| O20 | "So HB with E = A_N fails on about 7% of the line slice near the line, while only about 1% of zeros leave the line. It is far from necessary." | B/torus.md:84 | U |
| O21 | "So Q1 must exclude a neighbourhood of σ = 1 at every height" (pole shadows; Rouché, torus.md:196) | B/torus.md:179, 196 | P |
| O22 | "CONJECTURED: the line threshold scales like the extreme values of Σ_{p≤X} log p·p^{−1/2}cos(t log p) … Over unbounded t, Kronecker brings the line arbitrarily close to the worst phase" | B/torus.md:230 | U |
| O23 | "This separation is again 'single Euler product vs not'. It is twist-blind (ζ ≈ L(χ) ≈ multiplicative fakes)" | B/torus.md:250 | U |
| O24 | "Over F_q … the 'torus' is one-dimensional … The function-field baseline therefore cannot calibrate a multivariate torus statement." | B/torus.md:272 | P |
| O25 | "No threshold at Λ. X_tor(t,y) is smooth and monotone in t through 0.2812." | B/torus.md:299 | U |
| O26 | "It isn't: anything about ζ. X is fixed, and the height e^{S_X} … outruns the regime … Near σ = 1 (y → 1/2) it degenerates, because of the pole shadows of E_X(1−s)." | E/THEOREM.md:58–59 | S |
| O27 | "Verdict: APPARENTLY NEW as a stated theorem, but folklore-grade." | E/novelty.md:4 | U |

New obstructions found in this memo:
- **O28:** the positivity–approximation dichotomy (§2.4);
- **O29:** the alignment wall for an unconditional line margin (§2.5);
- **O30:** the Cesàro model has growth-shadow zeros near σ ≥ 0.9 (§3, O21).

## 2. The core construction: Theorem M and what it does

### 2.1 Setting
- Let L = log X, s = ½ + it and w(y) = (1 − y)_+.
- The Cesàro (Fejér) Euler model is D_X(s) = exp(Σ_{n≤X} Λ(n) w(log n/L) n^{−s}/log n). It is entire and zero-free.
- Write F_C = −D_X'/D_X = Σ_{n≤X} Λ(n)(1 − log n/L)n^{−s}. The model is Z^C_X(s) = D_X(s) + χ(s)D_X(1 − s).
- Define g_t(δ) = log|χ(s_δ)| + log|D_X(1 − s_δ)| − log|D_X(s_δ)|, with s_δ = ½ + δ + it.
- **HB at height t:** g_t(δ) < 0 for 0 < δ ≤ y. This excludes zeros of Z^C_X there, because D_X never vanishes.
- **The first-order margin** is m_X(t) := −g_t'(0) = ℓ(t) − 2 Re F_C(½ + it), where ℓ(t) = Re ψ(¼ + it/2) − log π.
  - PROVED: differentiate, using the real coefficients and ∂_σ log|χ| = log π − ½Re ψ((1−s)/2) − ½Re ψ(s/2) (THEOREM.md
    step 3, re-derived).
- **For the sharp model** E_X, the same margin is ℓ(t) − 2 Re Σ_{p≤X, k≥1} log p · p^{−k(½+it)}. This is exactly the Weil
  symbol Ψ of Zhu (2608.24827 eq. (3), p. 3, CITED-READ), with the cutoff log n < 2L there playing the role of log X here
  (prime powers of p ≤ X aside).

### 2.2 Theorem M (exact margin identity). PROVED, and COMPUTED to 1e-5
For X > 1 and t not the ordinate of a zero,

  ℓ(t) − 2 Re Σ_{n≤X} Λ(n)(1 − log n/L) n^{−½−it} = 2 Σ_ρ Re K_L(ρ − s) − 2 Re K_L(1 − s) + 2 Σ_{k≥1} Re K_L(−2k − s),

where K_L(u) = (e^{uL} − 1)/(u²L), the sum is over all nontrivial zeros, and it converges absolutely, since
K_L(ρ − s) ≪ X^{β−½}/|γ − t|².

*Proof.*
1. **Perron with a Cesàro weight.** For c > ½, Σ_{n≤X} Λ(n) log(X/n) n^{−s} = (1/2πi)∫_{(c)} (−ζ'/ζ)(s+u) X^u du/u². This
   uses (1/2πi)∫_{(c)} y^u du/u² = (log y)_+, which converges absolutely.
2. **Shift left and collect residues.**
   - u = 0 is a double pole, with residue (−ζ'/ζ)'(s) + L(−ζ'/ζ)(s).
   - u = 1 − s gives X^{1−s}/(1−s)².
   - u = ρ − s gives −X^{ρ−s}/(ρ−s)².
   - u = −2k − s gives −X^{−2k−s}/(2k+s)².
   - The horizontal segments and the left contour vanish by the standard bounds. This is the argument of Titchmarsh
     Thm 14.20, which Gonek uses for his eq. (11) (CITED-READ, 0704.3448 p. 7). Only the weight differs.
3. **Divide by L and expand −(ζ'/ζ)'/L** by the Hadamard product: Σ_ρ 1/((s−ρ)²L) − 1/((s−1)²L) + Σ_k 1/((s+2k)²L).
   - The "1" terms pair with the residues into −Σ_ρ K_L(ρ−s) + K_L(1−s) − Σ_k K_L(−2k−s).
   - This gives F_C(s) = −ζ'/ζ(s) + K_L(1−s) − Σ_ρ K_L(ρ−s) − Σ_k K_L(−2k−s).
4. **On the line,** Re ξ'/ξ(½+it) = 0 unconditionally. The pairing ρ ↔ 1 − ρ̄ gives equal distances, and
   |ξ(½+δ+it)| = |ξ(½−δ+it)|.
   - Hence 2 Re(−ζ'/ζ)(½+it) = ℓ(t) exactly. The pole terms Re(1/s + 1/(s−1)) vanish on the line.
   - Substituting gives the identity. ∎
- *All δ (not needed below, but PROVED in the same way):* the margin at σ = ½ + δ is −g_t'(δ) = Σ_ρ Re[K(ρ−s) + K(ρ−1+s̄)]
  − Re[K(1−s) + K(s̄)] + trivial terms. It uses Re ξ'/ξ(s) + Re ξ'/ξ(1 − s̄) = 0.
- **COMPUTED (`c1_margin_identity.py`, `out/c1_margin_identity.json`).**
  - Points: t ∈ {100.3, 1000.7, 7005.08 (the Lehmer close pair), 20000.2, 50000.6} × X ∈ {10, 10³, 10⁵, 10⁶, 10⁷}.
  - The two sides agree to ≤ 1.0e-5 at every point. Example: t = 7005.08, X = 10⁷ gives 32.317824 on both sides.
  - The residual is the mean-density tail beyond the 10⁵-th zero.
- **Prior art.** This is the Cesàro twin of Gonek's identity (44) (CITED-READ, p. 21), which is the same statement for his
  weight Λ_X. Gonek's weight is exactly 2·Cesàro(X²) − Cesàro(X) (PROVED: Λ_X(n)·L = log(X²/n) − (log(X/n))_+). So his
  kernel C(v)/v² = [(1 − cos 2vL) − (1 − cos vL)]/v² is a difference of two Fejér kernels. As an identity, Theorem M is
  standard. What follows is its use.

### 2.3 Consequences
**(M1) RH ⇒ the margin is nonnegative for every X (PROVED from Theorem M).**
- For ρ = ½ + iγ, Re K_L(i(γ − t)) = (1 − cos((γ−t)L))/((γ−t)²L) ≥ 0.
- |K_L(1−s)| ≤ (√X + 1)/((¼ + t²)L), and 2Σ_k |K_L(−2k−s)| ≤ π/(tL), using Σ_k 2/((2k)² + t²) ≤ π/(2t).
- Hence, under RH, m_X(t) ≥ −2(√X + 1)/((¼+t²)L) − π/(tL) for all X ≥ 2 and t > 0.
- The pole-corrected margin m*_X := m_X + 2 Re K_L(1−s) satisfies m*_X ≥ −π/(tL) for every X. It is the margin of
  D*_X = D_X·exp(−∫K), the Cesàro analogue of Gonek's P*_X (CITED-READ, p. 30).

**(M2) Where the X-growth obstruction now sits (COMPUTED, `c2_frontier.py`; `out/c2_frontier_*.json`).**
- Method: windows [T, T+W] with W = 40 (X ≤ 10⁴), 10 (10⁵), 4 (10⁶) and 2 (10⁷); grid step 0.08/L, refined by bounded
  Brent on the 20 lowest cells. Values are min m over each window.

| T | X_tor (S_X < ℓ) | sharp E_X: first X (grid) with min < 0 | sharp min at X = 10⁶ | Cesàro min over all X ≤ 10⁶ (10⁷) |
|---|---|---|---|---|
| 10² | < 2 | 2 | −24.96 | 0.060 (0.058) |
| 10³ | 2 | 3 | −12.25 | 0.123 (0.190) |
| 10⁴ | 3 | 5 | −12.45 | 0.301 |
| 10⁵ | 5 | 50 | −9.31 | 0.252 (0.659) |
| 10⁶ | 7 | 200 | −13.74 | 0.700 (0.854) |
| 10⁸ | 10–20 | 1000 | −15.80 | 3.365 |
| 10¹⁰ | 20–30 | 10⁴ (3·10³ still +0.53) | −1.69 | 11.10 |
| 10¹² | 30–50 | 3·10⁴ | −7.86 | 15.84 |

Readings:
- The Cesàro margin is never negative anywhere scanned, as M1 predicts. RH is verified up to 3·10¹², per Platt–Trudgian
  as cited in Grigutis–Turčinskas 2509.18963 p. 1 (CITED-SECOND).
- The sharp model's line threshold sits 10–1000 times above the torus threshold, which is B's (a) gap, but it still
  fails. Its failure is the sinc kernel's sign, not ζ's zeros.
- **(M2′) For ζ itself, the Cesàro margin breaks only at X ≈ t⁴,** through the pole term. COMPUTED by `c7_pole_break.py`;
  see §3, O9 (level 3). The pole-corrected m* does not break.

**(M3) Converse direction (SKETCH, not checked by a second party).**
- Suppose ζ had a zero ρ₀ = ½ + η + iγ₀ with η ≥ C log log γ₀/log γ₀.
- In Theorem M at t near γ₀, the pair term 2X^η Re[e^{i(γ₀−t)L}/((η + i(γ₀−t))²L)] rotates with frequency L in t. Over
  one period it reaches about −2X^η/((η² + π²/L²)L).
- The on-line background is 2ΣF_L = O(log γ₀ + L·#{zeros within 1/L}).
- So for X = γ₀^{a}, with 2 ≤ a ≤ 3 chosen to avoid phase cancellation among several off-line zeros (an almost-periodic
  sum in L), m_X(t) < 0 at some t with |t − γ₀| ≤ π/L.
- Hence LHB-C ("m_X(t) ≥ −ε for all t ≥ t₀ and X ≤ t³") ⇒ no zeros with β − ½ ≥ C log log t/log t. With M1, LHB-C is
  RH up to a log log/log neighbourhood of the line. It is a reformulation, of type (c).

### 2.4 New obstruction O28: the positivity–approximation dichotomy (PROVED)
**Lemma D.** Let w: [0, ∞) → [0, 1] be continuous, compactly supported, with w(0) = 1. Let k_w be the line kernel of the
w-weighted model, i.e. the even function with k̂_w(ξ) = π w(|ξ|/L). It is the on-line zero kernel of the w-analogue of
Theorem M: Re K_w(iv) = k_w(v), with K_w(u) = u^{−1}∫(−w'(y))e^{uLy}dy. Check: for w = (1 − y)_+,
k_w = (1 − cos vL)/(v²L), whose Fourier transform is π(1 − |ξ|/L)_+. For Gonek's w = min(1, 2 − y)_+,
k_w = (cos vL − cos 2vL)/(v²L).

If k_w ≥ 0, then w(x) < 1 for every x > 0.

*Proof.*
1. If k_w ≥ 0, then by Bochner k_w(v)dv is a finite positive measure whose Fourier transform is the continuous function
   πw(|ξ|/L).
2. If w(x₀) = 1 for some x₀ > 0, put ξ₀ = x₀L. Then ∫(1 − cos(ξ₀v)) k_w(v) dv = k̂(0) − k̂(ξ₀) = 0. So k_w is supported on
   (2π/ξ₀)ℤ, and k̂ is ξ₀-periodic.
3. Then w(m x₀) = 1 for every m, contradicting compact support. ∎

**Consequence.**
- The model's off-line approximation error is Σ_ρ K_w(ρ − s) with K_w(u) = u^{−1}∫(−w'(y))e^{uLy}dy.
- If w < 1 near 0, then −w' has mass in every [0, ε], and K_w(u) does not decay like X^{−c(σ−β)}.
- So **a weight whose Euler model has a sign-definite (RH-positive) line margin cannot also approximate ζ off the line
  with a power saving**, and vice versa.
  - Gonek's w = min(1, 2 − y) is 1 on [0, 1]: it approximates (his Thm 3.1, CITED-READ p. 7), and its kernel changes sign.
  - Fejér is positive, and log D_X = log ζ + (ζ'/ζ)/L + O(X^{½−σ}…).
- This is the precise reason Gonek set the holomorphic model aside (O17).

### 2.5 New obstruction O29: the alignment wall for the UNCONDITIONAL line margin
- Unconditionally, m_X(t) ≥ ℓ(t) − 2Σ_{n≤X} Λ(n)(1 − log n/L)/√n, with equality approached at aligned phases.
- The right side is positive iff ℓ(t) > A^C_X := 2ΣΛ(n)(1 − log n/L)/√n ≈ 8√X/log X (PROVED: the integral
  ∫₀^L (1 − u/L)e^{u/2}du = 4(e^{L/2} − 1)/L − 2).
- This is the Cesàro form of LY-1's torus threshold and of Zhu's comb-alignment threshold T₁ = 2πe^{A_L}.
  - Zhu (CITED-READ, Lemma 3.2 via p. 4 and §16 p. 32): "the supremum of the prime comb equals A_L exactly …
    within pointwise-envelope certificates the threshold T₁ is optimal."
- Beyond it, an unconditional proof of m_X ≥ 0 at all t ∈ [T, 2T] needs one of two things:
  - (i) zero information, which is circular by Theorem M;
  - (ii) anti-alignment of ≍ X/log X phases t log p along the actual line, which is a Diophantine statement. Baker-type
    bounds handle only about log log t primes (FROM MEMORY, not load-bearing). Vinogradov–Korobov handles only very
    long sums (FROM MEMORY).
- **This is the (Phase) obstruction of CORE.md (MQ-1), met from the Lee–Yang side.**

## 3. Per-obstruction workarounds and attempts (priority order: S, then U, then P)

Each entry gives (i) the workaround, (ii) which of (a)/(b)/(c) it escapes and how each fake fails it, (iii) the attempt and
outcome, and (iv) recursion.

### O6 / O10 (the survivor: a line-level, non-translation-invariant statement)
**(i) Workaround.** LHB-C(F, A): m_{F,X}(t) := ℓ_F(t) − 2 Re Σ_{n≤X} c_F(n)(1 − log n/L)n^{−½−it} ≥ −ε_F(X, t) for all
t ≥ t₀ and 2 ≤ X ≤ t^A. Here:
- c_F are the coefficients of −F'/F;
- ℓ_F(t) = log(q/π) + Re ψ((½ + a + it)/2) is F's own archimedean margin;
- ε_F is the explicit pole and trivial-zero term.

It is a statement on the actual line, with the chirped archimedean term (ℓ_F grows like log t). Its kernel is
translation-sensitive: t enters as a modulation, not as a torus point.

**(ii) Escapes and fakes.**
- **(a) escaped.** It is not twist-invariant: a twist that keeps ζ's FE fails it (COMPUTED below). The FE–coefficient
  coherence is what it sees.
- **(b) escaped.** DH (same Γ-type as L(χ₅): q = 5, a = 1, root number 1) fails it.
- **(c) not escaped** (M3).

COMPUTED (`c3_calibration.py`, `out/c3_calibration.json`). Windows [T, T+30], T ∈ {10², 10³, 10⁴}; X ∈ {10², …, 10⁵};
step 0.05/L.

| family (FE used) | cells with min < 0 | worst min | max neg% | where negative |
|---|---|---|---|---|
| ζ (own) | 0/12 | +0.068 | 0 | — |
| L(χ₅) (own, q = 5, a = 0) | 0/12 | +0.112 | 0 | — |
| L(χ₄) (own, q = 4, a = 1) | 0/12 | +0.138 | 0 | — |
| χ₅ coefficients, ζ's FE (mismatched twist) | 8/12 | −1.497 | 42.6 | generic t |
| random completely multiplicative ±1, ζ's FE (3 seeds) | 25/36 | −11.31 | 28.1 | generic t |
| DH, own −F'/F coefficients and own FE | 7/12 | −5.602 | 4.95 | t = 114.6, 1012.8, 1018.2, 10021.5 |

- DH's tabulated off-line zeros (external/berzai_dh/dh_zeros_master_v4.csv) in these windows are 0.6508 + 114.163i,
  0.6914 + 1012.020i, 0.6981 + 1018.796i and 0.6456 + 10020.951i (plus 0.586 + 1029.005i).
- The DH negativity sits within 0.5–0.8 of each of them, so the statement fails for DH **at the step "its own zeros are
  off the line"**, as Theorem M says it must.
- Fakes not run, with the failing step they would hit by Theorem M:
  - EP5/EPQ2 and Epstein: off-line zeros, as for DH.
  - TW: no FE or continuation, so ℓ_F has no meaning and Theorem M's step 4 is unavailable.
  - G: extra poles or a non-Ramanujan Euler factor add K-terms of the wrong sign.
  - N8/ζ_A: real weights; the step-4 line identity fails.
  - BDR-deletion and PT2: no FE, so step 4 fails.
  - These are predictions, NOT computed.

**(iii) Outcome: WORKS as a separator; PARTIAL as a route.** The statement exists, is line-level, is calibrated and passes
the fair FE-consistent controls (this also repairs O7). Its truth for ζ is RH up to near-line zeros (M3), i.e. (c).

**(iv) Level 2: escape (c) by proving LHB-C without zeros.**
- Attempt (PROVED): LHB-C holds unconditionally whenever ℓ(t) > A^C_X ≈ 8√X/log X. That is X ≲ (log t · log log t)²/64,
  only slightly better than torus.
- FAILS beyond, at the alignment wall O29.

**Level 3: use the known RH-verified range.**
- By Theorem M with all zeros below 3·10¹² on the line, LHB-C holds for t ≤ 10¹² and every X up to about 10²⁴: the
  off-line tail beyond 3·10¹² contributes ≤ X^{½}·log H/H.
- This is a theorem, but it is circular for RH. It reports the verification, it does not extend it.

### O9 / O26 / O2 / O17 (the small theorem; X fixed; Q_X ~ exp(c√X); pole shadows)
**Level 1: the small theorem itself.**
- Re-proved, PROVED. Steps 1–5 of THEOREM.md re-derived independently.
- The per-prime step is an exact factorisation: (1−a)²(1+b²−2bc) − (1−b)²(1+a²−2ac) = 2(1−c)(b−a)(1−ab). It is ≥ 0 for
  c ≤ 1 and 0 ≤ a < b < 1. Telperion: §6.
- **Sharpness (CERTIFIED,** `c4b_arb_certs.py`, `out/c4b_arb_certs_*.json`, prec 128, segment enclosure):
  - Z₂ box [0.89, 0.90] × [725.1, 725.3]: winding 1. The zero is 0.896003418 + 725.195558i (mpmath, 30 digits), below
    the proved y = 0.4 height 794.
  - Z₂ box [0.505, 0.9] × [794, 900]: winding 0 (2586 segments). This agrees with the theorem.
  - Z₃ box [0.89, 0.90] × [66308.3, 66308.6]: winding 1. The zero is 0.898809056 + 66308.439095i, below 71 100.
- So the torus-sharp height is attained to within 9% (X = 2) and 7% (X = 3), as THEOREM.md says. Now it is certified
  rather than floating-point.

**Level 2 (workaround for "X fixed" and the pole shadows): the Cesàro model Z^C_X.**
- *Torus-sharp version, PROVED.* The same proof works, with step 2 replaced as follows.
  - For each prime, the phase function Σ_k (w_{p^k}/k) p^{−k/2}·2 sinh(kδ log p) cos(kθ) has nonnegative coefficients, so
    it is maximised at θ = 0.
  - Hence RH holds for Z^C_X in 0 < |σ − ½| ≤ y above 2π exp(Λ^C_X(y)), where
    Λ^C_X(y) = (1/y)Σ_{n≤X} Λ(n)(1 − log n/L)·2 sinh(y log n)/(√n log n).
  - Λ^C_X(y) is finite for every y, because D_X(1 − s) has no poles.
- COMPUTED (`c6_thresholds.py`), log₁₀ of the height:

| X | y = 0.01 | 0.25 | 0.49 | sharp at 0.01 / 0.49 |
|---|---|---|---|---|
| 100 | 5.3 | 5.6 | 6.7 | 18.4 / 76.3 |
| 10⁴ | 35.9 | 51.7 | 131.6 | 176.9 / 2802.9 |
| 10⁶ | 250 | 654 | 4928 | 1746 / 148151 |

- *CERTIFIED:* Z^C_30 has no zeros in [0.505, 0.9] × [10000, 10020] (winding 0), where the sharp Z_30 has one (winding 1).
  Z^C_1000 has none in [0.505, 0.9] × [1000, 1020] (winding 0).
  - The sharp Z_1000 on the same box, and on [0.505, 0.9] × [1000, 1002]: NOT CERTIFIED. Both runs were stopped at the
    30-minute budget, because the segment enclosure of the 168-factor product is too costly.
  - Float triage (`c4a_model_zeros.py`) shows many zeros there, but its counts are unreliable: phase unwrapping fails
    and gives negative counts. So the certified contrast is X = 30: sharp 1, Cesàro 0.
- *Outcome: PARTIAL.* X is still fixed in the unconditional theorem. The height drops from e^{4√X} to e^{8√X/log X}.
  The pole-shadow failure is gone, but see O21/O30.

**Level 3 (workaround for "X grows with the height"): M1 + M2.**
- Under RH, the line margin of Z^C_X is ≥ 0 up to the explicit pole term, for every X. Hence first-order HB at every
  height, uniformly in X ≤ t^{4−ε}. The pole-corrected D*_X has no X limit at all.
- So the "X fixed / Q_X ~ exp(c√X)" obstruction is an artefact of (1) the sharp weight's sign-changing kernel and (2)
  phase-blind proofs.
- Where it breaks for ζ: X ≈ t⁴, through the pole term (COMPUTED, `c7_pole_break.py`, `out/c7_pole_break.txt`).
  - Windows [T, T+10], T ∈ {15, 20, 30, 50}, X ∈ {10⁴, …, 10⁷}.
  - The first negative m_X appears at X/t⁴ = 0.20 (T = 15), 0.63 (T = 20), 1.23 (T = 30) and 0.16 (T = 50).
  - Negative shares reach 39% at X/t⁴ ≈ 200.
  - The pole-corrected m* is positive in all 16 cells, with min +0.0073; the proved floor is −π/(tL) ≈ −0.015.
  - So the M1 bound is the true behaviour.
- Unconditionally it breaks at O29.
- *Outcome:* WORKS conditionally on RH (which is circular); FAILS unconditionally at the alignment wall. Recursion: §5.

### O11 (gate 9's missing object: a sign on the PHASES, a two-leg object over Q)
**(i) Construction.**
- Weil's quadratic form Q on test functions on ℝ (log-scale), written as a pairing on (log-scale)² with the kernel
  Σ_n Λ(n)n^{−½}[δ(x − y − log n) + δ(x − y + log n)] + archimedean diagonal + pole.
- Its cycles x − y = ±log n are the scaling-flow graphs at time log n: the Q-analogue of the Frobenius graphs Γ_{F^n} on
  C×C. RH ⇔ Q ≥ 0 (Weil 1952; CITED-READ via Zhu §1.1, p. 2).

**(ii) Phase sensitivity.**
- On the modulated box f_{t,L}(x) = e^{−itx}1_{[−L/2, L/2]}(x), the multiplier side of Q is the Fejér average of Zhu's
  symbol Ψ at t.
- PROVED: (1/2πL)∫ 2(1 − cos vL)/v² · cos((t+v) log n) dv = (1 − log n/L)_+ cos(t log n), because the Fourier transform
  of 2(1 − cos vL)/v² is 2π(L − |ξ|)_+.
- So m_X(t) = (Fejér_L ∗ Ψ)(t) + O(log t/(tL)), and on the zero side Q(f_{t,L})/L = 2ΣF_L(γ − t) under RH, which matches
  Theorem M.
- The sign therefore sees the phases t log n jointly with the chirped ℓ(t). It is not twist-invariant: twisting changes
  Λ(n) → Λ(n)ψ(n) inside a fixed archimedean term, and fails (COMPUTED, O6 table).
- (a) and (b) are escaped as for LHB-C. DH fails it (it has off-line zeros); the twists fail it (FE incoherence).

**(iii) Attempt to prove the sign.**
- PROVED in the torus range L ≤ 2 log log t − O(1) (O29).
- FAILS beyond. Zhu proves unconditional positivity only for supp f ⊂ [−0.8, 0.8] (Thm 1.2, CITED-READ p. 4), and states
  that passing the wall "requires cancellation in the prime comb, a concrete arithmetic problem" (p. 2).
- *Outcome: PARTIAL.* The object exists and has the required phase sensitivity. Its sign is RH-equivalent (Weil), and
  unconditional control stops at the alignment wall.

**(iv) Level 2: use the second leg, i.e. average the modulation (mean square in t).**
- Positivity for all t outside an exceptional set follows from zero-density estimates. The measure of
  {t ∈ [T, 2T] : m_X(t) < 0} is ≪ N(½ + δ, 2T)/L, by Theorem M (SKETCH).
- That is known-strength (zero density), not new. FAILS as an RH route.

### O8 (uniform statements are RH-equivalent)
- LHB-C confirms O8 rather than evading it (M3).
- No workaround was found that makes the margin's sign come from objects defined without zeros beyond O29.
- Recorded honestly as **OPEN: the (c) wall stands for this route**.

### O16 / O22 / O20 (no HB in the AFE regime; the line threshold conjecture; HB "far from necessary")
- **O20 is repaired.** The Cesàro margin is negative on 0% of every window (COMPUTED), against B's 7% for the Dirichlet
  truncation and the sharp model's 0.2–48% (`c2` neg% column).
- **O22 is answered.** By Theorem M the sharp model's line margin is −2× a sinc-kernel zero sum. So its first failure as
  X grows is a sinc-sign event, not an extreme value of the prime sum relative to the torus.
  - M2 gives X_line(T) of about 200 at T = 10⁶ and 10³–3·10⁴ at T = 10⁸–10¹², against X_tor of 7–50.
  - B's conjecture is superseded by an exact identity.
- **O16 (the AFE regime N ≈ √(t/2π)).** The Cesàro Euler model works at X = t^{1/2} and far beyond (M1, M2), but only as
  an RH-implied statement.
- Outcome: WORKS (explanatory); the route is the same (c) wall.

### O7 (unfair FE-mismatched controls)
- Fair controls were run: genuine L-functions with their own FE, and DH with its own FE and its own −F'/F (O6 table).
  The separation persists with fair controls. **WORKS.**

### O23 (Euler-model separation is twist-blind)
- At the torus level it stays twist-blind (PROVED; Cor. D is unchanged for Z^C_X, since |ψ(p)| = 1 leaves Λ^C_X(y)
  unchanged).
- At the line level, LHB-C separates genuine twists (L(χ) with own FE: pass) from FE-less twists (fail). **WORKS** at the
  line level; the torus statement is unchanged.

### O4 / O25 (heat is rank-one Curie–Weiss; no feature at Λ)
**(i) Workaround: an N-replica Curie–Weiss coupling.**
- Z_N(z) = ∫e^{(λ/N)(Σu_i)²}e^{izΣu_i}∏Φ(u_i)du_i = e^{−(λ/N)∂²}[Ξ^N](z) (PROVED, as for N = 1: e^{−λ∂²}e^{izu} =
  e^{λu²}e^{izu}).
- Its coupling matrix is J_ij = λ/N, rank-one in replica space. In the prime variables it is no longer a function of log n
  alone: Ξ^N is a product over replicas.

**Large-N limit (PROVED, characteristics).**
- With P = e^{Nφ}, φ_λ = −φ''/N − φ'² → φ_λ = −φ'². G = φ' satisfies inviscid Burgers, G_λ = −2GG_z, with
  characteristics z = ζ + 2λG₀(ζ).
- For one pair ±i√c, G₀ = 2ζ/(ζ² + c). The branch points solve (ζ² + c)² + 4λ(c − ζ²) = 0. They are real iff λ ≥ 2c.
- So λ_∞ = 2c = 4Λ(f) for an isolated pair.
- COMPUTED (`c5_replica_cw.py`, exact Sturm counts on rational coefficients), c = 1:

| N | 1 | 2 | 3 | 4 | 6 | 8 | 12 | 16 | 24 |
|---|---|---|---|---|---|---|---|---|---|
| λ_N | 0.500 | 0.667 | 0.772 | 0.848 | 0.957 | 1.033 | 1.139 | 1.211 | 1.307 |

  - It increases monotonically toward 2, slowly (2 − λ_N ≈ 1.5·N^{−0.25} on this range).
  - N = 48 (mpmath polyroots triage, not exact): λ₄₈ = 1.4552, against 1.5·48^{−0.25} → 1.43.
  - N = 96 was stopped at the 30-minute budget.

**(ii) Escapes.**
- The threshold functional λ_∞(Ξ) is a non-linear functional of the zero set, so R3's Lemma U (linear flow) does not
  apply verbatim.
- But λ_∞ ≤ 0 ⇔ RH. If all zeros are real then Ξ^N is real-rooted. Conversely, a non-real cluster cannot be made real
  by local Hermite spreading: the e^{−τ∂²} spreading of (z − z₀)^N is horizontal (Hermite roots are real) at height
  Im z₀. That converse is a SKETCH.
- So the coupling is (c)-type. It has no feature at Λ = 0.2812 either: for an isolated pair λ_∞ = 4Λ, and the factor is
  configuration-dependent.

**(iii) Outcome: FAILS** as a route. It is a genuinely different coupling, but its sign is RH. Recorded as the honest
answer to the brief's heat question: "a different coupling exists, its threshold is a Burgers (Hopf–Lax) functional,
and it has no feature at Λ".

**(iv) Level 2: a per-prime ("diagonal") coupling b_{p^k} = e^{−τk²log²p}, which keeps the Euler product.**
- It commutes with prime twists (b depends only on α(n)), so by the Kronecker–Hurwitz lemma (KT74) every torus-wide
  statement stays twist-blind. FAILS (a), PROVED in one line.
- The only coupling found that escapes (a) is the one tied to the archimedean coordinate: the Fejér bandwidth L = A log t
  of LHB-C. Its "feature" is at X ≈ t⁴ (the pole term), not at Λ.

### O21 → O30 (pole shadows near σ = 1)
- The Cesàro model removes poles. But D_X(1 − s) = exp(Σ c_n n^{s−1}) grows like exp(X^{σ−1}…) for σ > 1, so Rouché-type
  "growth-shadow" zeros appear near σ ≈ 1 + O(log log t/log X) instead.
  - CERTIFIED: Z^C_1000 has 13 zeros in [0.9, 1.3] × [1000, 1005] (winding 13, 1186 segments), and 0 in
    [0.505, 0.9] × [1000, 1020].
  - The location formula is a heuristic (|χ| ≈ t^{½−σ} balanced against exp(X^{σ−1}…)); it is not proved.
- Outcome: PARTIAL. The strip theorem must still stop short of σ = 1, but the cut is now a growth condition, not a pole.

### O12 / O19 (ACV only after a monomial change; wrong-sign archimedean frequency in prime coordinates)
- Workaround: abandon polynomial (ACV) representations and work in the log/exponential form log D_X, which is linear in
  n^{−s}. The archimedean frequency then never has to be absorbed into a monomial. Theorem M is that log-form statement.
- Outcome: WORKS (it sidesteps the obstruction); the obstruction itself is unchanged and PROVED.

### O13 (FQ theory needs bounded spectrum and absolute convergence)
- Workaround: band-limit at the height-dependent bandwidth L(t) = A log t (spectrum ⊂ [0, L]), with the compensator ℓ(t).
  This is the "compensated crystalline pair" idea (Gonçalves's difference trick, via A/map.md:134).
- Attempt: Theorem M is exactly such a band-limited explicit formula. It is a valid identity but not an FQ (the zero side
  is unbounded density).
- Outcome: PARTIAL (it gives an identity, not a classification).

### O1 (Dirichlet lifts fail torus-wide HB from N = 3)
- Workaround by changing the hypothesis: exponentiate. D_X = exp(Dirichlet polynomial) is zero-free on every slice torus,
  trivially. That is O2's Euler route, now with Fejér weights. Outcome: WORKS for the torus-zero failure. The remaining
  obstruction is O29.

### O3 (twist invariance, PROVED)
- The hypothesis changed: line-level, FE-coherent statements (O6). Outcome: WORKS, at the price of (c).

### O5 (Knauf: past the phase transition)
- NOT ATTEMPTED within budget. Candidate: the Fejér smoothing of the chain's Fisher-plane partition function at bandwidth
  tied to Im β. No computation was done.

### O14 (Conrey–Li: de Branges positivity fails)
- NOT ATTEMPTED. LHB-C is not a de Branges-space positivity: it is a margin of an explicit model at each height. Whether
  the de Branges space of D_X + χD_X(1−s) satisfies Conrey–Li's conditions is a clean question, recorded and unrun.

### O15 (Newman–Wu: log-correlated fields do not inherit LY)
- NOT ATTEMPTED.

### O18 (Q3: a curve-adapted stable-pair cone)
- Partial answer: the Fejér-modulated slice of Weil's form (O11) is a "cone adapted to the curve", but it is a positivity
  of a quadratic form, not a KS stable pair. A stable-pair identity was not found. OPEN.

### O24 (the function-field baseline is one-dimensional)
- Workaround: the LHB-C calibration uses Q-objects (L(χ), DH, twists) directly, so no function-field baseline is needed.
  WORKS for calibration purposes.

### O27 (folklore-grade)
- The Cesàro small theorem and LHB-C are also folklore-grade (§7). No upgrade.

## 4. Table

| Obstruction | Workaround | Outcome | Next step |
|---|---|---|---|
| O6/O10 survivor | LHB-C: Fejér-Euler line margin with own FE | WORKS as separator (ζ, χ₄, χ₅ pass; DH, twists fail); PARTIAL as route ((c)) | §5 |
| O8 uniform ⇒ RH | prove LHB-C without zeros | FAILS beyond O29 | §5 |
| O9/O26 small thm, X fixed | Cesàro model; RH ⇒ margin ≥ 0 for all X ≤ t⁴; pole-corrected for all X | PARTIAL (unconditional still X ≲ (log t log log t)²/64) | §5 |
| O2/O16/O17 Euler lifts, AFE regime, Gonek | Theorem M + Lemma D | WORKS (explains); new O28 | none (structural) |
| O11 two-leg object | Weil form on modulated boxes = LY-1 line margin | PARTIAL (exists; sign unproved beyond the wall) | §5 |
| O4/O25 heat | N-replica CW / Burgers threshold λ_∞ = 4Λ (pair) | FAILS ((c); no feature at Λ) | none |
| O7 unfair controls | own-FE controls | WORKS | — |
| O20/O22 | exact identity replaces the conjecture | WORKS | — |
| O23 twist-blind | line level with own FE | WORKS (line) | — |
| O21 pole shadows | Cesàro (no poles) | PARTIAL → O30 growth shadows (CERTIFIED: 13 zeros in [0.9, 1.3] × [1000, 1005]) | find the growth-shadow law in σ |
| O12/O19 | log-form instead of ACV polynomial | WORKS (sidestep) | — |
| O13 | band-limit at L = A log t | PARTIAL | — |
| O1/O3 | exponentiate / line-level | WORKS (moves the wall to O29/(c)) | — |
| O5/O14/O15 | — | NOT ATTEMPTED | O14: test Conrey–Li on D_X's de Branges space |
| O18 | modulated Weil slice | PARTIAL | — |
| O24/O27 | — | WORKS / unchanged | — |
| O28 (new) | — | PROVED obstruction | — |
| O29 (new) | §5 | OPEN | §5 |

## 5. The single most promising open workaround and its next step
**Workaround: cross the alignment wall O29 along the actual line, by cancellation of the Fejér prime comb.**

**Statement (exact).**
- For A ≥ 1 and t ≥ t₀, let P_X(t) = Re Σ_{n≤X} Λ(n)(1 − log n/log X) n^{−½−it}.
- RH ⇒ sup_{t∈[T,2T]} [P_X(t) − ½ℓ(t)] ≤ (√X + 1)/(T²L) + π/(2TL) for every X (M1). The converse holds up to
  log log/log-close zeros (M3).
- So the route is the one-sided large-values inequality **P_X(t) ≤ ½ℓ(t) + o(1) uniformly in X ≤ t^A**. It is phase-
  sensitive (it fails for twists), and it is a pure statement about primes on the line.

**Why it is the most promising.**
- It is the common point of three rounds: LY-1's survivor (line-level HB), gate 9's two-leg object (Weil's form on
  modulated boxes) and MQ-1's (Phase) obstruction.
- Zhu's independent certified work (2608.24827) isolates exactly this arithmetic problem as "the" wall.
- It is falsifiable from the prime side alone. A single t and X with P_X(t) > ½ℓ(t) + (√X+1)/(t²L) + π/(2tL) would
  DISPROVE RH. A resonance-method lower bound for max P_X tests how close the RH bound is to sharp.

**Next concrete step (cheap, ≤ 1 day, no Lean).**
1. Run the resonance method on [T, 2T] for P_X with X ∈ {T^{1/2}, T, T²}, T ∈ {10⁶, 10⁹}, and compare max P_X with
   ½ℓ(T). COMPUTED values so far: min(½ℓ − P_X) = m/2 ≥ 0.03 at T = 10², 0.15 at 10⁴, 0.35 at 10⁶ and 1.7 at 10⁸.
   - If the resonance max approaches ½ℓ(T) at some X, the RH bound is nearly sharp there. The near-sharp configurations
     are exactly where any proof must use the zeros' positions, which identifies the minimal input.
   - If it stays a fixed fraction below, the gap ½ℓ − max P_X is the "room" an anti-alignment theorem would need. Its
     size, about log t − O(√(log t log log t)), is the quantity to attack with Diophantine methods for {log p}.
2. Certify with Telperion (Arb) m_X(t) ≥ 0 on one window beyond the Platt–Trudgian height, e.g.
   t ∈ [10¹³, 10¹³ + 10], X = 10⁵. That is a finite Weil-positivity fragment past the verified range. Not RH, but a new
   kind of certificate, and the natural Telperion object here (statement layer §6.4).
3. bb review of Theorem M, Lemma D and M3 (SKETCH) before anything is called new.

## 6. Telperion statement layer
Runs were from [Telperion checkout] with PYTHONPATH=src. No lean or lake was run. Lean is for the lead.

- **6.1 Arb winding (CERTIFIED, `telperion.arb_winding.rigorous_winding`, segment enclosure, prec 128; imported as a
  library; no CLI verb exists for custom functions).** Results are listed in §3, O9. JSON in `out/c4b_arb_certs_*.json`.
- **6.2 `prove` on the per-prime lemma** (`out/telperion_prove_perprime.txt`).
  - Input: (1−a)²(1+b²−2bc) − (1−b)²(1+a²−2ac) with the substitutions a = u/(1+u), b = (u+w)/(1+u+w) and c = 1 − e
    (u, w, e ≥ 0). These encode 0 ≤ a < b < 1 and c ≤ 1 exactly. The case a = b is w = 0.
  - Telperion normalised the expression to (2we + 4uwe + 2w²e)/((1+u)²(1+u+w)²). That is 2e(b−a)(1−ab) in these
    coordinates, which agrees with the factorisation.
  - It emitted a `positivity` discharge, theorem `perprime_ratio.perprime_ratio`, input hash b1396f882ddad009.
  - NOT BUILT: the build is for the lead.
  - The emitted statement is the NORMALISED rational form. Linking it back to the original expression needs one
    `field_simp; ring` step, which the lead should add, or check that the emitted form is accepted as the goal.
- **6.3 Lean statements ready for the lead (exact; not built):**

```lean
-- Per-prime monotonicity (THEOREM.md step 2; exact factorisation 2(1-c)(b-a)(1-ab)).
theorem perprime_ratio_le (a b c : ℝ) (ha : 0 ≤ a) (hab : a < b) (hb : b < 1) (hc : c ≤ 1) :
    (1 - b)^2 * (1 + a^2 - 2*a*c) ≤ (1 - a)^2 * (1 + b^2 - 2*b*c)

-- Fejér kernel nonnegativity (the on-line kernel of Theorem M).
theorem fejer_kernel_nonneg (v L : ℝ) (hL : 0 < L) (hv : v ≠ 0) :
    0 ≤ (1 - Real.cos (v * L)) / (v^2 * L)

-- Cesàro-weight torus threshold (Section 2.5): the triangle-weighted half-sum.
theorem cesaro_comb_integral (L : ℝ) (hL : 0 < L) :
    ∫ u in (0:ℝ)..L, (1 - u / L) * Real.exp (u / 2) = 4 * (Real.exp (L / 2) - 1) / L - 2

-- Lemma D (positivity–approximation dichotomy), stated for a finite positive measure:
-- if μ is a finite positive Borel measure on ℝ whose Fourier transform is the continuous function
-- ξ ↦ w (|ξ| / L) with w compactly supported, w 0 = 1, then w x < 1 for all x > 0.
```

- **6.4 Window certificate shape (for §5 step 2).** "∀ t ∈ [T₀, T₁], ℓ(t) − 2Re Σ_{n≤X} Λ(n)(1 − log n/L)n^{−½−it} ≥ 0".
  - This is a SturmPositive/ZeroSumMajorant-type certificate in one real variable. The function is a finite exponential
    sum plus digamma.
  - Lipschitz constant ≤ 2Σ Λ(n)(1 − log n/L) log n/√n + O(1/t). A grid at that spacing plus Arb evaluations closes it.

## 7. What is not new
- Theorem M as an identity: the Cesàro twin of Gonek's (44) and of Titchmarsh 14.20 (CITED-READ, Gonek pp. 7, 21).
- "RH ⇔ Weil positivity" and the Weil-symbol form: Weil, Bombieri and Zhu §1–2 (CITED-READ, Zhu pp. 2–3).
- The alignment threshold e^{A_L} is Zhu's T₁ (CITED-READ, p. 4). The torus threshold S_X is LY-1's own.
- The torus-sharp small theorem: THEOREM.md, folklore-grade per novelty.md. The Cesàro variant is the same argument.
- "Re ξ'/ξ > 0 on σ > ½ ⇔ RH": Hinkkanen and Lagarias, as cited in Grigutis–Turčinskas 2509.18963 p. 2 (CITED-SECOND).
- One-sided RH bounds for Re Σ Λ(n)n^{−½−it}·weight are standard in kind (Selberg, Montgomery, Gonek Thm 7.4). The Fejér
  version with the explicit X-uniform constant may be known: NOVELTY UNCHECKED. A forward-citation sweep of Gonek 2012
  and of the Carneiro–Chandee–Milinovich extremal-function literature is needed before any claim.
- Possibly new (pending bb): Lemma D (dichotomy) as a stated obstruction; the identification "LY-1 line HB margin =
  Fejér-averaged Weil symbol"; the replica Burgers threshold 4Λ for an isolated pair; the calibration table. None is
  progress on RH.

## 8. Files
All under dq1/P2/.

| script | content |
|---|---|
| `scripts/common2.py` | helpers |
| `c1_margin_identity.py` | Theorem M check |
| `c2_frontier.py` | sharp vs Cesàro X-frontier |
| `c3_calibration.py` | fakes |
| `c4a_model_zeros.py`, `c4a2_x2_zeros.py` | float triage of model zeros |
| `c4b_arb_certs.py` | Telperion Arb certificates |
| `c5_replica_cw.py` | replica heat |
| `c6_thresholds.py` | small-theorem heights |
| `c7_pole_break.py` | X ≈ t⁴ break |

Outputs are in `out/`. Compute: ≤ 2 processes, each < 30 min, BLAS pinned to 1 thread.
- Exception noted: the first c2 attempt imported scipy before pinning and ran multithreaded for 0.6 s before it crashed.
  It was fixed and rerun.

---

## 9. Follow-up (lead, 2026-10-31): (i) the resonance search and the strength of the prime-side bound; (ii) Arb window certificates beyond Platt–Trudgian

Notation:
- P_X(t) := Re Σ_{n≤X} Λ(n)(1 − log n/L) n^{−½−it}, with L = log X.
- The bound under study is **B(X, t): P_X(t) ≤ ½ℓ(t) + ε(X, t)**, where ε(X, t) = (√X + 1)/((¼ + t²)L) + π/(2tL).
- By Theorem M, B ⇔ m_X(t) ≥ −2ε, and RH ⇒ B for every X and t (M1).

### 9.1 (i) How close does max P_X come to ½ℓ? (COMPUTED, `c8_resonance.py`, `out/c8_T*.log`, `out/c8_resonance_T*.json`)

**Method: constructive resonance.**
1. Score candidate heights in [T, 2T] by the small-prime part S₁₃(t), the Cesàro-weighted prime powers of p ≤ 13.
   - For T ≤ 10⁶ the scoring is on a full grid (step 0.04).
   - For T = 10⁹ it is on the lattice t_k = 2πk/log 2 (p = 2 exactly aligned; 1.1·10⁸ points).
2. Keep the top 200 candidates (top 30 for X > 2·10⁶, plus the 30 best from the previous X). Maximise the FULL P_X locally
   (bounded Brent, ±0.25).
3. Add 4000 uniform random heights (400 for X > 2·10⁶) as a baseline. Refine the best random point too.
- Every reported max is a found value, i.e. a LOWER bound for the true sup. The true gap ½ℓ − sup P_X can only be smaller.
- X = T² is feasible only for T ≤ 10⁴, and X = T only for T ≤ 10⁶. At T = 10⁹ the largest X run is 10⁷ = T^{7/9}.

| T | X | max P_X found | ½ℓ(t*) | gap = ½ℓ − max | gap/(½ℓ) | random sd | random max | resonance-mechanism B_res |
|---|---|---|---|---|---|---|---|---|
| 10³ | 31.6 = T^{1/2} | 1.954 | 2.788 | 0.834 | 30% | 0.63 | 1.95 | 1.13 |
| 10³ | 10³ = T | 2.661 | 2.771 | 0.110 | 4.0% | 1.31 | 2.66 | 1.72 |
| 10³ | 10⁶ = T² | 2.771 | 2.872 | **0.101** | 3.5% | 2.60 | 2.77 | 2.01 |
| 10⁴ | 10² = T^{1/2} | 3.214 | 3.963 | 0.749 | 19% | 0.84 | 3.01 | 1.81 |
| 10⁴ | 10⁴ = T | 3.805 | 3.965 | 0.160 | 4.0% | 1.82 | 3.80 | 2.52 |
| 10⁴ | 10⁸ = T² | 3.905 | 4.012 | **0.107** | 2.7% | 3.39 | 3.82 | 2.88 |
| 10⁶ | 10³ = T^{1/2} | 5.711 | 6.268 | 0.557 | 8.9% | 1.30 | 4.72 | 3.23 |
| 10⁶ | 10⁶ = T | 6.044 | 6.294 | **0.250** | 4.0% | 2.72 | 5.87 | 4.10 |
| 10⁹ | 3.16·10⁴ = T^{1/2} | 8.398 | 9.730 | 1.333 | 14% | 2.04 | 7.51 | 5.33 |
| 10⁹ | 10⁶ = T^{2/3} | 9.090 | 9.692 | 0.602 | 6.2% | 2.74 | 8.53 | 5.83 |
| 10⁹ | 10⁷ = T^{7/9} | 9.173 | 9.738 | **0.565** | 5.8% | 3.36 | 9.04 | 6.04 |

B_res is the long-resonator lower-bound mechanism of Zhao 2604.04510 (eqs. (6.5)–(6.6), resonator r(p) = 1 − (p/X₀)^σ on
p ≤ X₀ ≍ log T log log T; CITED-READ pp. 19–20). It is transferred here to t-aspect at σ = ½ with κ ∈ {¼, ½, 1, 2}. The
constants are NOT proved, so it is a heuristic floor only.

Readings:
- **Consistency.** All 11 gaps are positive, as Theorem M plus the verified RH below 3·10¹² forces. The RH floor −ε is
  at most 3·10⁻⁴ here.
- **The RH bound is nearly sharp for X ≥ T.** The constructive search reaches within 2.7–6% of ½ℓ at every T tested. The
  relative gap grows slowly with T: about 3–4% at T ≤ 10⁶ and about 6% at T = 10⁹.
  - The resonance mechanism's analytic floor (B_res) sits at 60–75% of the found max. The analytic method, as transferred,
    is far from the truth at these heights.
- **Why near-sharp is not a contradiction.** By Theorem M, ½ℓ − P_X = ΣF_L(γ − t) (Fejér zero sum) + O(ε).
  - Near-saturating heights are heights where the zeros avoid a 1/L-neighbourhood of t.
  - Of the four saturating t* checked against the zero list, three sit inside large gaps: at t* = 1604.59 the gap is 1.65×
    the mean (rank 66 of 867 in [10³, 2·10³]), and at t* = 19199.30 it is 2.24× the mean (rank 65 of 12 348 in [10⁴, 2·10⁴]).
    The fourth, t* = 1961.80, sits in a gap of 0.80× the mean.
  - So **large values of the prime comb along the line occur exactly where the zeros leave room**. Any unconditional proof
    of B has to reproduce that matching to within a few percent of ½ℓ. That is the precision the wall demands, now measured.
- **X = T^{1/2} (the AFE midpoint) leaves 9–30% room.** In this range B is closest to provable, but it is still far beyond
  the trivial range (§9.2, R0).

### 9.2 Strength of B: weaker than RH, RH restated, or neither? It depends on the X-range

Let B[𝒳] mean "B(X, t) for all t ≥ t₀ and all X ∈ 𝒳(t)". Then:

| range 𝒳(t) | status unconditionally | zero information it carries | relation to RH |
|---|---|---|---|
| **R0:** X ≤ X_triv(t), the largest X with A^C_X := 2ΣΛ(n)(1 − log n/L)/√n ≤ ℓ(t). A^C_X ≈ 8√X/log X, so X_triv ≈ (log t · log log t)²/64 | **PROVED** (triangle inequality; §2.5) | none: the detection scale (below) is η ≳ ½ there | weaker than everything; vacuous |
| **R1:** X ≤ (log t)^A, A > 2 fixed | open | excludes **isolated** zeros with β − ½ ≥ c/A (isolated zeros only, M3-iso; clusters open). SKETCH; c ≈ 0.6–0.9 in this c/A normalisation (the DH measurement η·log X ≈ 1.0–1.43 at log log t ≈ 1.5–2.2) | ⇐ RH. ⇒ no isolated zero with η ≥ c/A. RH ⇒ B[R1] ⇒ (no isolated zero with η ≥ c/A) is what holds; it is **between; strictness unknown** (bb R2). QRH(½ + δ) gives B only with o(log t) error, not o(1) |
| **R2:** X ≤ exp((log t)^θ), 0 < θ < 1 | open | excludes **isolated** zeros with β − ½ ≥ C log log t/(log t)^θ (isolated zeros only, M3-iso; clusters open; SKETCH) | ⇐ RH. For isolated zeros only: no isolated zero with σ > ½ + o(1). The Lindelöf-strength consequence would need the cluster case, which is open |
| **R3:** X ≤ t^A, A ≤ 4 − ε | open | excludes **isolated** zeros with β − ½ ≥ C log log t/log t (isolated zeros only, M3-iso; clusters open; SKETCH) | ⇐ RH. For isolated zeros: RH up to the window's resolution 1/log X ~ 1/log t. Zeros within C log log t/log t of the line cannot be resolved by any band-limited prime sum of this length. The cluster case is open |
| **R4:** all X, pole-corrected (m*_X ≥ −π/(tL)) | open | every off-line zero: X^η eventually dominates as L → ∞ (SKETCH) | **⇔ RH** (sketch) |

The de Bruijn converse trap, stated for this route:
- **Detection law (COMPUTED on DH's certified zeros, `c10_detection_law.py`, `out/c10_detection_law.txt`).** The onset X
  (the first X on a grid of step 10^{1/8} with min m_DH < 0 within |t − γ| ≤ 1.5) satisfies η·log X_onset ∈ [1.00, 1.43]:
  - 1.33 at η = 0.3085 (γ = 85.7);
  - 1.00 at η = 0.1508 (114.2);
  - 1.27 at η = 0.1914 (1012.0);
  - 1.43 at η = 0.1981 (1018.8);
  - 1.30 at η = 0.1456 (10021.0).
- So a bound B proved at one X (or with log X ≤ Λ₀) says **nothing** about zeros with β − ½ < ≈1.3/Λ₀. To bound β − ½ ≤ η
  near height γ, the X-range must reach X ≥ exp(≈1.3/η) **at that height**.
  - R0 reaches only log X ≈ 2 log log t, i.e. η ≳ 0.65/log log t. Even that is only a heuristic floor: the triangle bound
    gives no detection at all.
- **Cross-check with X1/AC1.** In X1's window variable L_X1 = (log X)/2, the slice onset at DH's 85.7 zero is
  L_X1 = 2.16, against AC1's all-g onset of 1.71. Their products with η are c₀ = 0.666 (slice) and 0.528 (all g). The slice
  detects later, as it must (a slice is a subset of the test functions), and with the same 1/η law.
- **Comparison with P1 §3.2** (P1/memo.md:357–388, read).
  - P1's one-sided bound is Σ_{n≤y}Λ(n)/√n ≥ 2√y − C(log y)^N. It sits at a single frequency t = 0, over all scales y, with
    polynomial-log precision. It is ⇔ RH via Landau (a sign of a Laplace transform).
  - B is the transverse version: every frequency t, o(1) precision, scale X tied to t.
  - P1's needs the whole scale range at one point. B trades the scale range against the η-resolution, height by height.
  - Both are "precision" statements in AC1's sense. Neither is provable from a pointwise envelope beyond the alignment wall:
    Zhu Lemma 3.2, CITED-READ p. 4, which is P1's level-2 FAILS and my O29.

**Verdict (i): PARTIAL.**
- The near-sharpness of B is now quantified (within 3–6% for X ≥ T), and its strength is classified by X-range.
- What holds for R1 is RH ⇒ B[R1] ⇒ (no isolated zero with η ≥ c/A); strictness at either end is unknown (bb R2; earlier
  wording "strictly between QRH and RH" withdrawn). It is still the most tractable target. Even there, a proof needs
  cancellation in the prime comb along the line, at about 10–20% precision of ½ℓ (the R1/T^{1/2} rows of the table).
- No unconditional proof was attempted beyond R0. None is in reach of the methods on record.

### 9.3 (ii) Arb window certificates of m_X ≥ 0 beyond the Platt–Trudgian height (CERTIFIED, `c9_window_cert.py`)

**Method.**
- m_X(t) = ℓ(t) − 2 Re Σ c_n n^{−½}e^{−it log n}, with c_n = Λ(n)(1 − log n/L) ≥ 0. It is evaluated in Arb (python-flint,
  prec 192) at exact rational heights t_i, with m'(t_i) enclosed as well.
- Rigorous second-order stepping. On [t_i, t_i + d], m ≥ lo(m(t_i)) − hi|m'(t_i)|·d − M₂d²/2, with:
  - M₂ = 2Σ c_n log²n/√n + ½[(T₀/2)^{−3} + (T₀/2)^{−2}] ≥ sup|m''|, using |ψ''(z)| ≤ 2[(Im z)^{−3} + (Im z)^{−2}] for
    Re z > 0;
  - d chosen so that the loss is ≤ 0.81·lo. The certified floor on each step is ≥ 0.1·lo(m(t_i)).
- Cross-check: m at t = 10¹³ + ⅓, X = 10⁵, is 20.41990910658608549242502031… (Arb, radius 9e-42), against
  20.41990910658608549242502031922… (independent mpmath, 40 digits).
- It is not a Lean proof. It is Telperion's Arb trust class (the same as `arb_winding`).

| T₀ | W | X | L_X1 = ½ log X | terms | M₂ ≤ | steps | certified floor of m on [T₀, T₀+W] | status | seconds |
|---|---|---|---|---|---|---|---|---|---|
| 10¹³ | 100 | 10⁴ | 4.61 | 1 280 | 3 000 | 890 | ≥ 1.55 | CERTIFIED | 1.9 |
| 10¹³ | 10 | 10⁵ | 5.76 | 9 700 | 14 112 | 195 | ≥ 1.53 | CERTIFIED | 2.6 |
| 10¹³ | 1000 | 10⁵ | 5.76 | 9 700 | 14 112 | 19 191 | ≥ 0.945 | CERTIFIED | 1214 |
| 10¹³ | 100 | 10⁶ | 6.91 | 78 734 | 60 376 | 3 961 | ≥ 1.04 | CERTIFIED | 449 |
| 10¹³ | 5 | 10⁷ | 8.06 | 665 134 | 242 999 | 406 | ≥ 1.00 | CERTIFIED | 396 |
| 10²⁰ | 100 | 10⁵ | 5.76 | 9 700 | 14 112 | 1 514 | ≥ 3.01 | CERTIFIED | 21 |

(The certified floor is 0.1 × the smallest grid lower bound. The smallest grid value itself is about 10× larger: for
example, min over the grid of lo(m) is 9.45 for X = 10⁵, W = 1000.)

**What these certificates are.**
- Each is an unconditional, finite fragment of Weil positivity on the modulated-box slice, Q(f_{t, log X}) > 0 for every t
  in the window, at heights where RH is NOT verified (above 3·10¹²; Platt–Trudgian, CITED-SECOND via 2509.18963 p. 1).
- They are at window half-widths L_X1 = 4.6–8.1. X1's all-g window certificate is at L ≈ 1.15, and Zhu's at 0.8.
- They lie entirely beyond the alignment wall. The prime-only triangle threshold for the slice at X = 10⁵ is
  t ≥ 2π exp(A^C_X) with A^C_X ≈ 220 ≫ ℓ(10¹³) ≈ 28. So no pointwise envelope gives them. They use the actual phases
  t log n at those heights, computed exactly.
- Relation to X1 (coordinated by message, 2026-10-31; X1/memo.md did not exist when this was written):
  - X1 certifies all g at small L_X1, for all t. These certify one slice at large L_X1, for a t-window only.
  - X1's all-g certificate at L_X1 implies m_X ≥ −2ε for X = e^{2L_X1} at every t (dictionary: §3 O11, and the message to
    X1).
  - On the slice, the comb mass is the Fejér-weighted A^C ≈ 4e^{L}/L, not the pointwise comb sup A_L ≈ 4e^{L}. So the slice's
    prime-only threshold is 2π exp(A^C).
  - **CORRECTION (X1, messages of 2026-10-31; X1/memo.md §3b, §13.3, §13.5).** My message to X1 said this improvement is
    confined to slices. That is wrong. For general g the comb enters only through ⟨P_L g, g⟩, so the all-g alignment constant
    is the operator norm ‖P_L‖ = λ_max(P_L), not the pointwise sup A_L.
    - **Prior art for this mechanism: Liu**, alphaxiv 2609.weil-positivity-riemann-zeta-bounds, Thm B and App. B.4. It bounds
      the full prime-shift operator by a weighted Schur test: (7/2)I − Σ c_n J_{log n} ⪰ 0.9247·I at L = 17/16.
    - The citation is CITED-SECOND via X1, who read Liu in full. I have not read Liu at source. It is not load-bearing here.
    - X1's Arb-certified upper bounds: λ_max(P_L) ≤ 2.520 (L = 1.15), 4.278 (1.4939), 5.964 (1.75) and 8.001 (2.0). The data
      are in X1/out/x1_schur_iter_scan.jsonl. The earlier float ratios to A^C were 1.107 (L = 1.0), 1.060 (1.15), 1.049 (1.4),
      1.050 (1.4939), 1.052 (1.75) and 1.058 (2.0).
    - So my slice constant A^C sits 5–6% below ‖P_L‖, i.e. the modulated box is within about 6% of the worst test function.
    - The full-form wall is ℓ(t) > ‖P_L‖, which also sharpens my O29.
- No duplication: no zero-side Gram or PSD was computed here.

**What they are NOT.**
- They do not certify that the window is free of off-line zeros. m_X > 0 is an inequality on the Fejér zero sum, and
  several off-line zeros could in principle combine to keep it positive.
- The M3 converse would turn positivity into a zero-free statement, but it is a SKETCH, not explicit. The empirical
  detection law (η·log X ≈ 1.0–1.4 on DH) suggests that an isolated zero with η ≳ 1.3/log X (0.11 at X = 10⁵, 0.094 at
  10⁶) and ordinate well inside the window would have shown up. That is evidence, not proof (the de Bruijn converse trap,
  §9.2).
- A NEGATIVE value would have disproved RH. None was found. That is the falsifier's content.

**Verdict (ii): WORKS** as a certificate type: unconditional, rigorous Arb, beyond the verified height, beyond the alignment
wall. It is PARTIAL as RH content (a slice-positivity fragment, not zero-freeness).

### 9.4 Next step
1. **Make M3 explicit for the slice.** Prove: if m_X(t) ≥ 0 for all t ∈ [γ − 1, γ + 1] and all X ∈ [X₁, X₂], then there is
   no zero with |Im ρ − γ| ≤ ½ and β − ½ ≥ η(X₁, X₂, γ), with an explicit η.
   - Ingredients: the background bound needs an explicit N(t + 1) − N(t) (Trudgian-type, CITED-SECOND via 2509.18963
     Lemma 3) and the almost-periodic choice of L among several X's.
   - With it, the §9.3 certificates become **zero-free certificates for strongly off-line zeros in windows above 3·10¹²**.
     That is a new certificate type, with honest scope: only η ≳ 1/log X.
2. **Then let bb review** Theorem M, Lemma D, M3, and the §9 classification table (in that order).
3. **Lean shape for the lead** (window-certificate statement; corrected per bb R1: one theorem per certificate, with numerals.
   The general-binder form was FALSE: T0 = 0, X = 2, t = 0 gives Re ψ(¼) − log π = −5.37 < 0):

```lean
-- one theorem per certificate, all parameters numerals (here: the §9.3 row T0 = 10^13, W = 1000, X = 10^5)
theorem slice_margin_pos_1e13_W1000_X1e5 :
    ∀ t ∈ Set.Icc (10^13 : ℝ) (10^13 + 1000),
      0 < (Complex.digamma (1/4 + (t/2) * Complex.I)).re - Real.log Real.pi
          - 2 * ∑ n ∈ Finset.Icc 2 (10^5), (ArithmeticFunction.vonMangoldt n : ℝ)
              * (1 - Real.log n / Real.log (10^5)) / Real.sqrt n * Real.cos (t * Real.log n)
```

The Arb steps (t_i, d_i, lo_i, |m'|_i, M₂) are the certificate data, about 2·10⁴ steps for the largest run.

---

## 10. Explicit M3 for the slice (lead request, 2026-10-31): which direction is proved, with explicit constants

### 10.1 Two identities used (PROVED; COMPUTED checks)
**(C) Cosine form of Theorem M.** For real t, not an ordinate,

  m_X(t) = Σ_ρ k_{η_ρ}(γ_ρ − t) + R_X(t),  where k_η(v) := 2∫₀^L (1 − x/L) cosh(ηx) cos(vx) dx and η_ρ := β_ρ − ½.

- The sum runs over all nontrivial zeros, each counted once, and converges absolutely, since |k_η(v)| ≤ C(η, L)/v² after
  two integrations by parts.
- R_X(t) = −2Re K(1−s) + 2Σ_k Re K(−2k−s) is the explicit pole and trivial-zero term.
- *Proof.* K(u) = L∫₀¹(1 − y)e^{uLy}dy + 1/u. The pairing ρ ↔ 1 − ρ̄ cancels the 1/u parts in the real part, and
  Re[K(η+iv) + K(−η+iv)] = k_η(v). ∎
- COMPUTED: max deviation 2.1e-14 over 27 (L, η, v) triples (`c11_m3_explicit.py`).
- Consequence: m_X(t) = (1/L)∫₀^L m^{sharp}_{e^{L'}}(t) dL'. **The Cesàro margin is the log-scale average of the sharp
  margins (Zhu's symbol at every cutoff ≤ X).**

**(P) A prime-free test integral.** Let φ ≥ 0 have φ̂ supported in [−δ, δ]. Then
∫ m_X(t) φ(t − c) dt = ∫ ℓ(t)φ(t − c) dt − 2Re Σ_{log n < δ} c_n n^{−½} e^{−ic log n} φ̂(log n).
- For δ ≤ log 2 the prime sum is empty.
- In general it is a fixed finite sum, so I₀ is explicit and has no zero input.

### 10.2 Theorem M3-iso (PROVED; the explicit constants are evaluated in floating point by `c11_m3_explicit.py`)
**Weight.** Let φ(u) = (3a/4π) sinc⁴(au/2), with a = δ/2 and sinc x = sin x/x. Then φ ≥ 0, φ̂ = (τ_a ∗ τ_a)/(2a/3) is
supported in [−δ, δ] with φ̂(0) = 1, and ∫_{|u|>H}φ ≤ 64/(πδ³H³).

Put w(t) = φ(t − c)[1 + cos(Λ(t − c) + θ)] ≥ 0, with 2δ < Λ < L − δ.

**Hypothesis H(c, H′, X).** m_X(t) ≥ 0 for all t ∈ [c − H′, c + H′].

**Steps.**
1. *Lower bound on the weighted integral.* ∫ m w ≥ −E_out, where E_out = 2(A^C_X + 5.4)·64/(πδ³H′³). This uses H on the window,
   and m ≥ ℓ − A^C_X ≥ −A^C_X − 5.4 outside it, since ℓ(t) ≥ ℓ(0) = ψ(¼) − log π = −5.372 (bb N1; the first version said
   "ℓ ≥ 0 outside", which fails for small t; the effect is invisible at c ~ 10¹³).
2. *Split the integral.* ∫ m w = I₀ + I₁.
   - I₀ = ∫ m φ(· − c) is explicit by (P). It is ≤ log((c + H′)/2π) + 2Σ_{log n<δ} c_n n^{−½}φ̂(log n) + 10⁻⁶. This uses
     |ψ(z) − log z| ≤ 1/(2|z|) + 1/(2|z|²) (THEOREM.md step 3) and the φ-tail.
   - By (C), I₁ = Re[e^{iθ}Z] + O(ε_R), with Z = Σ_ρ Z_ρ and Z_ρ = ∫(1 − x/L)cosh(η_ρx) e^{i(γ_ρ − c)x} φ̂(x − Λ) dx.
   - Choosing θ gives I₁ = −|Z| + O(ε_R). Hence **|Z| ≤ B := I₀ + E_out + ε_R**.
3. *Main term.* Put c = γ₀ for a zero ρ₀ = ½ + η₀ + iγ₀. The pair ρ₀, 1 − ρ̄₀ contributes the positive real number
   Main(η₀) = 2∫(1 − x/L)cosh(η₀x)φ̂(x − Λ)dx.
4. *Bounds on every other zero.*
   - Each satisfies |Z_ρ| ≤ cosh(η_ρ(Λ+δ))·min(m̂, v̂(η_ρ)/a_ρ²), where m̂ = (1 − (Λ−δ)/L)·(3δ/4) and
     v̂(η) = (1 − (Λ−δ)/L)∫|φ̂''| + 2(1/L + η)∫|φ̂'| + (2η/L + η²)∫φ̂. This comes from two integrations by parts, and
     φ̂ ∈ C¹.
   - Near zeros (|γ_ρ − γ₀| ≤ R): use partial summation against N(T) with the explicit HSW bound
     |N(T) − (T/2π)log(T/2πe)| ≤ 0.1038 log T + 0.2573 log log T + 9.3675 for T ≥ e (Hasanalizade–Shen–Wong 2107.06506,
     Cor. 1.2, CITED-READ p. 1).
   - Far zeros: use the classical zero-free region η ≤ ½ − 1/(5.558691 log t) (Mossinghoff–Trudgian–Yang 2212.06867,
     Thm 1.3, CITED-READ p. 2; it is the widest known region for 3·10¹² < t ≤ exp(64.1), p. 3).

**Conclusion.** If Main(η₀) > B + S_near(η₁) + S_far, then H fails. Equivalently: **under H there is no zero ρ₀ with
Im ρ₀ = c and β₀ − ½ ≥ η* such that every other zero within R of it has |β − ½| ≤ η₁.** ∎

**Which direction is proved (the de Bruijn converse trap, stated exactly).**
- PROVED: H (positivity of the certified slice) ⇒ no **displacement-isolated** zero with β − ½ ≥ η*. The isolation clause
  is load-bearing.
- NOT proved: H ⇒ no zero with β − ½ ≥ η* at all. A crowd of comparably displaced zeros within R of each other is not
  excluded.
  - The obstruction is explicit. The near-zero envelope (log t/2π)·∫min(m̂, v̂/a²)da ≈ (log t/2π)·4√(m̂v̂), plus the HSW
    error term, is about 40–60 at t = 10¹³. That is ~10²× the main term's prefactor.
  - A displaced neighbour therefore has to be beaten by e^{(η₀−η₁)Λ}. COMPUTED: at X = 10¹², a displacement gap
    η₀ − η₁ ≥ 0.3 is needed.
- PROVED earlier: RH ⇒ H (M1). The equivalence is with RH, not with any single-X statement.

### 10.3 Numbers (COMPUTED, `c11_m3_explicit.py`, `out/c11_m3_explicit.json`; grid over δ ≤ 3, Λ/L ∈ [0.3, 0.9], R ≤ 500)

| setting | η*_iso (full isolation, η₁ = 0) | classical bound at that height (MTY Thm 1.3) | empirical onset 1.3/log X (§9.2, DH) |
|---|---|---|---|
| certified X = 10⁵, W = 1000 at 10¹³ | **none < ½** (vacuous) | 0.4940 | 0.113 |
| certified X = 10⁶, W = 100 at 10¹³ | **none < ½** | 0.4940 | 0.094 |
| certified X = 10⁷, W = 5 at 10¹³ | **none < ½** | 0.4940 | 0.081 |
| certified X = 10⁵, W = 100 at 10²⁰ | **none < ½** | 0.4961 | 0.113 |
| X = 10⁷ with W = 1000 (would need certifying) | 0.458 | 0.4940 | 0.081 |
| X = 10⁸, W = 1000 | 0.430 | 0.4940 | 0.070 |
| X = 10⁹, W = 1000 | 0.414 | 0.4940 | 0.063 |
| X = 10¹², W = 1000 | 0.390 | 0.4940 | 0.047 |
| X = 10¹⁶–10²⁰, W = 1000 | 0.376 | 0.4940 | 0.03 |
| X = 10³⁰, W = 1000 | 0.445 (worse: far zeros dominate at large Λ) | 0.4940 | 0.019 |

**Calibration on DH (as requested).**
- At DH's measured onsets (X = 75–7500, η·log X ∈ [1.00, 1.43]), the explicit η*_iso is vacuous (> ½).
- So the rigorous statement never claims to exclude a DH zero that the slice in fact detects. It is consistent with the
  measurement, and about 6× weaker than it.
- The HSW counting constants are for ζ. DH's own explicit N(T) constants were not available, so the DH comparison is
  qualitative.

**Structural reason for the floor η* ≈ 0.38** (PROVED in shape from the bounds above).
- Near zeros force η*Λ ≳ log(c₁ log t).
- Far zeros, which could be displaced by up to ½ as far as anything known, force (½ − η*)Λ ≲ log(c₂R).
- Optimising Λ gives η* ≈ ½·log(c₁ log t)/log(c₁c₂R log t). That stays near 0.4 unless the certified window R grows like a
  power of X.
- This is CORE's (Reach) obstruction in local form: an unconditional local certificate cannot see past the unknown far
  zeros. The classical region only moves ½ to 0.494.

### 10.4 Verdict on M3 and on the §9.3 certificates as zero-free certificates
- **M3-iso: WORKS** as a theorem (explicit, rigorous in its derivation; the numbers are float-evaluated).
- **As applied to the §9.3 certificates: FAILS.** None of them excludes even a fully isolated zero with β − ½ < ½ at 10¹³
  or 10²⁰. The certificates stay slice-positivity fragments, not zero-free certificates.
- **Hypothetically PARTIAL.**
  - A certificate at X ≥ 10⁷ over a window of width ≥ 1000 would exclude isolated zeros with β − ½ ≥ 0.458 at 10¹³. That
    beats the classical zero-free region (0.494) for isolated zeros only. It is of a different shape (local and
    isolation-conditional) and does not beat Vinogradov–Korobov in its own sense, since VK's region is unconditional.
  - Cost of the X = 10⁷, W = 1000 certificate: about 79 000 s (≈ 22 h on one core; ~44 jobs of 30 minutes). It is
    feasible as a batch, but not run.
- **Relation to MTY §10** (CITED-READ, pp. 25–26). MTY note that "if a new method was developed to exclude zeros in small
  finite regions at known locations within the critical strip, then immediate improvements to Theorem 1.1 are possible".
  Their regions sit at t ≈ exp(4·10⁴)–exp(5·10⁷), far beyond any slice certificate of this type. The connection is recorded,
  not exploited.

### 10.5 The way around the new obstruction (level 2, attempted on paper only)
- **(i) Several X at once.** The crowd must cancel ρ₀'s term for every X in a range. The phases e^{iγ_ρΛ} then vary, and a
  Turán-type lemma bounds the cancellation.
  - The explicit Turán constants are (c·ΔΛ/Λ)^{n} with n ~ log t terms. That forces X ≥ t^{c/η}, which is
    counterproductive at these heights.
  - FAILS (on paper).
- **(ii) All test functions instead of the slice (X1's M1).** The crowd cannot be invisible to every g.
  - Full window positivity for all L is RH (Weil). At fixed L it is X1's object, whose exchange law (AC1) is doubly
    exponential.
  - This is the right next object but not a quick win. Handed to X1's line.

## 11. Final table (whole memo)

| item | status | where |
|---|---|---|
| Theorem M (exact line-margin identity, Cesàro Euler model) | PROVED; COMPUTED to 1e-5 | §2.2 |
| Cosine form (C); Cesàro margin = log-average of sharp margins | PROVED; COMPUTED to 2e-14 | §10.1 |
| M1: RH ⇒ m_X ≥ −2(√X+1)/((¼+t²)L) − π/(tL) for every X | PROVED | §2.3 |
| Lemma D: positivity–approximation dichotomy | PROVED (Bochner) | §2.4 |
| O29: alignment wall (with the operator-norm correction; mechanism prior art: Liu Thm B, via X1) | PROVED / COMPUTED | §2.5, §9.3 |
| LHB-C calibration (ζ, χ₄, χ₅ pass; DH and twists fail) | COMPUTED | §3 O6 |
| Small theorem; Arb sharpness (Z₂, Z₃); Cesàro version | PROVED; CERTIFIED | §3 O9 |
| Replica Curie–Weiss threshold (4Λ for a pair) | PROVED (characteristics); exact to N = 24 | §3 O4 |
| Near-sharpness of the RH bound for X ≥ T (gap 2.7–6%) | COMPUTED | §9.1 |
| X-range ladder R0–R4 (R1: RH ⇒ B ⇒ no isolated zero with η ≥ c/A; strictness unknown) | PROVED (R0); SKETCH (R1–R4; isolated zeros only, clusters open) | §9.2 |
| Detection law η·log X_onset ∈ [1.00, 1.43] (DH) | COMPUTED | §9.2 |
| Arb slice-positivity certificates at 10¹³ (X ≤ 10⁷) and 10²⁰ | CERTIFIED (Arb) | §9.3 |
| M3-iso (isolated-zero converse), explicit | PROVED; float-evaluated | §10.2 |
| §9.3 certificates as zero-free certificates | FAILS (vacuous at certified X) | §10.4 |
| Hypothetical X ≥ 10⁷, W ≥ 1000 | PARTIAL: excludes isolated zeros with η ≥ 0.46–0.38 | §10.3 |
| Cluster-proof M3 | OPEN; obstruction = (Reach) in local form | §10.3, §10.5 |

**Most promising open workaround (updated).**
1. Certify the slice at X = 10⁷ on a window of width ≥ 1000 above 3·10¹² (a ~22 h batch). Combine it with X1's all-g window
   at small L to attack the cluster clause. The isolated-zero exclusion then becomes an unconditional, local, Arb-certified
   statement that beats the classical region for isolated zeros.
2. bb review order: Theorem M → Lemma D → M3-iso (§10.2) → §9.2 ladder.

## 12. Consolidated Telperion / Lean statement layer (for the lead; nothing here was built)

```lean
-- (L1) per-prime lemma (small theorem, step 2).  The Telperion-emitted theorem perprime_ratio (hash b1396f88) is the
--      NORMALISED form in (u, w, e) and does not carry the substitution a = u/(1+u), b = (u+w)/(1+u+w), c = 1 - e (bb N3).
--      Simplest route (no back-substitution needed): the exact factorisation, then positivity.
theorem perprime_ratio_le (a b c : ℝ) (ha : 0 ≤ a) (hab : a < b) (hb : b < 1) (hc : c ≤ 1) :
    (1 - b)^2 * (1 + a^2 - 2*a*c) ≤ (1 - a)^2 * (1 + b^2 - 2*b*c) := by
  have key : (1 - a)^2 * (1 + b^2 - 2*b*c) - (1 - b)^2 * (1 + a^2 - 2*a*c) = 2 * (1 - c) * (b - a) * (1 - a*b) := by ring
  have h1 : 0 ≤ 1 - c := by linarith
  have h2 : 0 ≤ b - a := by linarith
  have h3 : 0 ≤ 1 - a*b := by nlinarith
  nlinarith [mul_nonneg (mul_nonneg h1 h2) h3]
--      (Alternative, if the emitted form is used: substitute, `field_simp`, `ring`, then apply perprime_ratio.)

-- (L2) Fejér kernel nonnegativity (on-line kernel of Theorem M)
theorem fejer_kernel_nonneg (v L : ℝ) (hL : 0 < L) (hv : v ≠ 0) :
    0 ≤ (1 - Real.cos (v * L)) / (v^2 * L)

-- (L3) cosine form of the pair kernel
theorem pair_kernel_cosine (η v L : ℝ) (hL : 0 < L) (hv : v ≠ 0) :
    ((Complex.exp ((η + v * Complex.I) * L) - 1) / ((η + v * Complex.I)^2 * L)
      + (Complex.exp ((-η + v * Complex.I) * L) - 1) / ((-η + v * Complex.I)^2 * L)).re
    = 2 * ∫ x in (0:ℝ)..L, (1 - x / L) * Real.cosh (η * x) * Real.cos (v * x)

-- (L4) Cesàro comb mass (the alignment-wall constant on the slice)
theorem cesaro_comb_integral (L : ℝ) (hL : 0 < L) :
    ∫ u in (0:ℝ)..L, (1 - u / L) * Real.exp (u / 2) = 4 * (Real.exp (L / 2) - 1) / L - 2

-- (L5) Lemma D (dichotomy), measure form: a finite positive measure μ on ℝ whose Fourier transform equals
--      ξ ↦ w (|ξ| / L) with w continuous, compactly supported, w 0 = 1, satisfies w x < 1 for every x > 0.

-- (L6) slice window positivity: ONE THEOREM PER CERTIFICATE, numerals only (bb R1; the free-binder version was FALSE,
--      counterexample T0 = 0, X = 2, t = 0).  Data = the Arb step list (t_i, d_i, lo_i, |m'|_i, M₂) in out/c9_* / batch dirs.
--      Instances: (10^13, 100, 10^4), (10^13, 1000, 10^5), (10^13, 100, 10^6), (10^13, 5, 10^7), (10^20, 100, 10^5),
--      and after the batch (10^13, 1000, 10^7).  Template:
theorem slice_margin_pos_1e13_W1000_X1e7 :
    ∀ t ∈ Set.Icc (10^13 : ℝ) (10^13 + 1000),
      0 < (Complex.digamma (1/4 + (t/2) * Complex.I)).re - Real.log Real.pi
          - 2 * ∑ n ∈ Finset.Icc 2 (10^7), (ArithmeticFunction.vonMangoldt n : ℝ)
              * (1 - Real.log n / Real.log (10^7)) / Real.sqrt n * Real.cos (t * Real.log n)

-- (L7) the B-spline weight tail used in M3-iso
theorem bspline_weight_tail (δ H : ℝ) (hδ : 0 < δ) (hH : 0 < H) :
    ∫ u in Set.Ioi H, (3 * (δ/2) / (4 * Real.pi)) * (Real.sin (δ * u / 4) / (δ * u / 4))^4 ≤ 32 / (Real.pi * δ^3 * H^3)
```
- Arb-certified (not Lean): the §3 winding counts and the §9.3 window certificates. Their JSON is in out/c4b_* and
  out/c9_*.
- Float-evaluated (to be redone in Arb before any claim): the §10.3 η* table.

---

## 13. M3-iso with Arb constants (pre-batch; prepared for bb's review; the X = 10⁷ batch is approved but GATED, not run)

**Script.** `c13_m3_arb.py`. Every bound is an Arb ball (python-flint, prec 128), and the inequality is decided on the
balls (lower end of Main versus upper end of the rest).
- A^C_X is the exact Arb sum: A^C_{10⁷} = 1563.71789639047057090241735333906 ± 6e-30.
- Main is lower-bounded by Arb quadrature on the B-spline knot intervals (4 × 400 subintervals, lower ends of the
  enclosures). This replaces the lossy Jensen bound of §10.2.
- Far zeros use MTY Thm 1.3 for heights ≤ 2(G₂ + R). Beyond that, and for the conjugate side, η ≤ ½ is used.
- The other constants are as in §10.2: HSW Cor 1.2, φ̂ = (3/2)M₄(ξ/a) with a = δ/2, ∫φ̂ = 3δ/4, ∫|φ̂'| = 2,
  ∫|φ̂''| = 8/δ (exact), and the tail ∫_{|u|>H}φ ≤ 64/(πδ³H³).
- Outputs: `out/c13_m3_arb_X1e7*.txt` and `.json`.

**Theorem M3-iso(Arb), conditional on the certificate H.** Put T₀ = 10¹³.

*Hypothesis H (to be supplied by the batch):* m_{10⁷}(t) > 0 for all t ∈ [T₀, T₀ + 1000].

*Isolation hypothesis Iso(γ₀; η₁, R):* every nontrivial zero ρ with |Im ρ − γ₀| ≤ R, other than ρ₀ and 1 − ρ̄₀, satisfies
|Re ρ − ½| ≤ η₁. Zeros are counted with multiplicity. η₁ = 0 means all of them lie on the critical line.

*Conclusion:* there is no zero ρ₀ = β₀ + iγ₀ with γ₀ ∈ [T₀ + 50, T₀ + 950], Iso(γ₀; η₁, R), and β₀ − ½ ≥ η*. The values of
η* are certified in Arb on a 10⁻⁴ grid. They are monotone, since Main is increasing in η₀ and nothing else depends on it.

| η₁ \ R | 300 | 450 | 700 | 1000 |
|---|---|---|---|---|
| 0 | 0.4797 | 0.4622 | 0.4459 | **0.4347** |
| 0.05 | 0.4859 | 0.4695 | 0.4545 | 0.4445 |
| 0.10 | — | 0.4891 | 0.4768 | 0.4688 |

The comparison is MTY's classical region at T₀: η ≤ 0.4940 (CITED-READ, Thm 1.3).
- The certificate window needs only H′ = 50 around each γ₀ (E_out ≤ 0.019 at δ = 2.5; it is already included in B; bb N-a corrected the earlier "≤ 10⁻²"). That is why a 1000-wide window covers the 900
  heights in [T₀ + 50, T₀ + 950].
- Example parameters for the bold entry: δ = 3, Λ = 12.733, R = 1000. Main_low = 115.59 > B 30.05 + S_near 43.07 +
  S_far 42.46.

**Honest scope.**
- Iso with R = 1000 asks that the roughly 4500 neighbouring zeros lie on (or within η₁ of) the line. It is a strong
  configuration hypothesis.
- The result beats the classical region only for zeros that are isolated in this sense. Its shape is local and conditional
  on the configuration. It does not beat, and is not comparable to, an unconditional zero-free region (CORE (Reach)).

**Batch plan (ready: `c12_batch.py`, smoke-tested on X = 10⁴).**
- X = 10⁷ on [10¹³, 10¹³ + 1000], in 67 chunks of 15 units.
- Each chunk is about 1200 s against a budget of 1700 s, so every job stays under 30 minutes. At most 4 workers.
- BLAS/OMP threads are pinned in the environment, and only flint is imported.
- Each job writes a DONE file. The runner keeps `coverage_ledger.jsonl` and a merged `coverage_summary.json` with exact
  rational endpoints. Partial chunks are re-queued from their certified end.
- Expected about 22 CPU-hours, about 6 h wall.

### 13.1 Post-review (bb, REVIEW_P2.md md5 af9bf132): fixes applied, and the run precondition met
- **Fixes.**
  - R1: L6 is now one theorem per certificate, with numerals, in §9.4 and §12. L1 is proved directly from the
    factorisation; this note also covers N3.
  - R2: the §9.2 ladder is restricted to isolated zeros, and "strictly between" is withdrawn. The constant is now
    c ≈ 0.6–0.9 in the c/A normalisation.
  - N1: E_out now uses A^C + 5.4. It is in both §10.2 and `c13_m3_arb.py`.
  - Pre-edit copy: memo_pre_bbP2_4e0111c1_b3549dda.md.
- **Precondition (rigorous η* for the exact planned run).** The run is X = 10⁷ with the certificate on [10¹³, 10¹³ + 1000],
  so G = [10¹³ + 50, 10¹³ + 950] and H′ = 50.
  - Arb re-evaluation after N1 (`out/c13_m3_arb_X1e7_G50_950_postN1.txt`) leaves the §13 table unchanged to 10⁻⁴.
  - η* = 0.4347 (η₁ = 0, R = 1000), 0.4459 (η₁ = 0, R = 700), 0.4622 (η₁ = 0, R = 450), 0.4445 (η₁ = 0.05, R = 1000).
  - All are below MTY's 0.4940. **Precondition MET.** The run proceeds on the user's approval.

## 14. RESULT: the X = 10⁷ window certificate and the Arb M3-iso exclusion at 10¹³ (2026-11-01)

**Certificate (CERTIFIED, Arb; Telperion trust class, not Lean).** m_{10⁷}(t) > 0 for all t ∈ [10¹³, 10¹³ + 1000].
- Method: §9.3, run by `c12_batch.py` → `c9_window_cert.py`.
- 67 jobs of 15 units each, all CERTIFIED. Each job wrote a DONE file; the largest job took 1141 s (< 30 min). At most 4
  workers ran at once.
- 79 648 rigorous Taylor steps. 73 285 CPU-s in total (20.4 CPU-h). Wall time 19:26–00:38 EDT.
- Certified floor min over all chunks: m ≥ 0.426 (the floor is 0.1 × the smallest grid lower bound).
- Coverage ledger: `out/batch_X10000000_T1e+13/coverage_ledger.jsonl` (md5 ef58bcfb). Merged summary:
  `coverage_summary.json` (md5 d584eded), interval [10000000000000, 10000000001000] exact, complete = True.

**Theorem (unconditional, given the Arb certificate above and the cited explicit inputs).** Let T₀ = 10¹³. There is no
nontrivial zero ρ₀ = β₀ + iγ₀ of ζ such that all three of the following hold:
- (i) γ₀ ∈ [T₀ + 50, T₀ + 950];
- (ii) β₀ − ½ ≥ **0.4347**;
- (iii) the isolation clause **Iso(γ₀; 0, 1000)**: every nontrivial zero ρ with |Im ρ − γ₀| ≤ 1000, other than ρ₀ and 1 − ρ̄₀,
  lies on the critical line (counted with multiplicity).

The same holds with these weaker isolation radii and larger thresholds:
- η* = 0.4459 with Iso(γ₀; 0, 700);
- η* = 0.4622 with Iso(γ₀; 0, 450);
- η* = 0.4797 with Iso(γ₀; 0, 300);
- η* = 0.4445 with Iso(γ₀; 0.05, 1000), i.e. the neighbours only need |β − ½| ≤ 0.05.

The full Arb table is §13 and `out/c13_m3_arb_X1e7_G50_950_postN1.txt`.

Inputs:
- Theorem M and its cosine form (§2.2, §10.1; bb PASS).
- The prime-free test integral (§10.1).
- Hasanalizade–Shen–Wong, explicit N(T): 2107.06506, Cor. 1.2.
- Mossinghoff–Trudgian–Yang, classical zero-free region: 2212.06867, Thm 1.3.
- The B-spline weight tail L7 (bb TRUE).

**Comparison and scope.**
- MTY's classical region gives η ≤ 0.4940 for every zero at 10¹³. This result lowers the threshold to 0.4347, but **only
  for zeros satisfying the isolation clause**. It is local (900 heights) and conditional on the configuration.
- It is not a zero-free region. The cluster case is open: a crowd of comparably displaced zeros within R is not excluded.
  So it does not improve MTY or Vinogradov–Korobov.
- It is far from the measured detection onset (η·log X ≈ 1.0–1.4 on DH, i.e. about 0.07 at X = 10⁷). The losses are the
  absolute-value envelope for the near zeros and the ½-displacement allowance for the far zeros (CORE (Reach)), §10.3.
- Not progress on RH. conjecture1_proved = False.

**Lean statement layer (for the lead; not built).** The certificate instance is L6 `slice_margin_pos_1e13_W1000_X1e7`
(§12). The exclusion theorem as a statement:

```lean
-- conditional on L6 (instance X = 10^7, [10^13, 10^13 + 1000]) and the cited explicit inputs (HSW Cor 1.2, MTY Thm 1.3) as axioms
-- or imported lemmas; ζ-zero predicate `IsNontrivialZero`.
theorem m3iso_1e13_X1e7 (ρ₀ : ℂ) (h0 : riemannZeta ρ₀ = 0) (hstrip : 0 < ρ₀.re ∧ ρ₀.re < 1)
    (hγ : ρ₀.im ∈ Set.Icc (10^13 + 50 : ℝ) (10^13 + 950))
    (hiso : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.re → ρ.re < 1 → |ρ.im - ρ₀.im| ≤ 1000 →
              ρ ≠ ρ₀ → ρ ≠ 1 - star ρ₀ → ρ.re = 1/2) :
    ρ₀.re - 1/2 < 4347/10000
-- (multiplicity: hiso as stated also forbids a second copy of ρ₀ being off-line only through ρ ≠ ρ₀; the analytic proof
--  counts ρ₀ with its multiplicity m ≥ 1 in Main, which only helps.)
```

### 14.1 bb's §14 delta (REVIEW_P2_S14.md, md5 5b52d05c): PASS; nits applied
Pre-edit copies: memo_pre_S14nits_62b4df66.md, scripts/c9_window_cert_pre_Nc.py, scripts/c13_m3_arb_pre_Nb.py.

- **N-a (prose).** §13 now reads E_out ≤ 0.019 (δ = 2.5), not "≤ 10⁻²". E_out was already inside B, so no number changes.
- **N-b.** In `c13_m3_arb.py` each quadrature piece is now the exact hull lo.union(hi). The old radius went through float(),
  which rounds to nearest.
  - Re-run (`out/c13_m3_arb_X1e7_G50_950_postNb.txt`): every η* entry is unchanged to 10⁻⁴, and η* = 0.4347 (η₁ = 0,
    R = 1000) stands.
- **N-c.** In `c9_window_cert.py`:
  - The unused 1e-6 ℓ′ fallback is deleted.
  - Each step now checks lo − |m′|·d − M₂d²/2 ≥ lo/10 in Arb, with exact rational d and Arb lo, |m′| and M₂. A failure
    aborts the chunk.
  - A smoke test of the patched script (X = 10⁴, scratch output) gives CERTIFIED.
- **The existing certificates were not re-run, as instructed.**
  - The batch did not store per-step data, so the Arb re-check cannot be applied to them after the fact.
  - They remain valid by the step construction. d = 0.9·d₀, where d₀ solves |m′|d + M₂d²/2 = 0.9·lo in floating point. The
    loss is convex with loss(0) = 0, so loss(d) ≤ 0.9·loss(d₀) ≈ 0.81·lo.
  - Floating-point error in d₀ is ~10⁻¹⁵ relative, and float() rounding of lo and |m′| is 1 ulp. M₂ carries a 1 + 10⁻⁷
    factor. All of these are absorbed by the gap between the guaranteed floor (≥ 0.19·lo) and the recorded floor (0.1·lo).
  - So the recorded floors (≥ 0.426 for the X = 10⁷ batch) are conservative.
  - Any future certificate run uses the Arb-checked step.
