# Z2: local rigidity of exact values (wave 5, agent Z2, 2026-11-01)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: dq1/WAVE5.md §3 Z2 as amended by Amendment 1 (F2, F4; md5 2ad590b4),
which supersedes the original §3 Z2 text (e574af4a) where they conflict; §1 records how F2 and F4 are met.

**Post-review (bb, REVIEW_Z2 8fdd48ca: CONFIRMED (PASS)).** Nits N1–N3 applied in place (§3.3 proof wording; the fine region's
upper end 562.5125; Lean numeral 1523/10000). N4: pre-edit copy memo_pre_bbnits_2cbc6e20.md (2cbc6e20). The user-approved
full-window fine grid (B-Z2.3) is §6.4, added after the review.

**Inputs read (md5, first 8).**
- dq1/WAVE5.md e574af4a (all); dq1/WAVE4.md §1–§2; dq1/Y2/memo.md f4b0133c (§0–§11, all); REVIEW_Y2.md (all, incl. the N-1
  nit), REVIEW_Y2_DELTA.md (N-1 row), REVIEW_Y2_FLINT.md and REVIEW_Y2_FLINT_DELTA.md (all); dq1/P2/memo.md 85ac1daa (§2.1–§2.2,
  §9.3, §10, §14, §14.1); P2/scripts/c9_window_cert.py, c13_m3_arb.py (head), common2.py (read only).
- P2's batch P2/out/batch_X10000000_T1e+13 (READ ONLY): coverage_summary.json, chunk JSONs. **Finding:** the batch stores only
  per-chunk `min_certified_lower_bound` (P2 §14.1: "the batch did not store per-step data"). So WAVE5 §0's "P2's batch holds Arb
  values of m_{10⁷}" is true only as positivity floors. The equality values were therefore recomputed here, prime side only
  (§4), with P2's exact formula; one of P2's cross-check values is reproduced to 28 digits (§4.1).
- The FLINT window Y2/out/flint_window/ (READ ONLY): 25 zero chunks (4471 ordinates as Arb balls, radius ≤ 6.3·10⁻¹¹),
  counts.json, window_summary.json c98588d9.
- Sources at source (alphaXiv): HSW 2107.06506 (Cor. 1.2, p. 2); MTY 2212.06867 (Thm 1.3, p. 3); Moitra 1408.1681 (Thm 2.2–2.3,
  pp. 6–8; Thm 3.1, pp. 9–11); Candès–Fernandez-Granda 1203.5871 (Thm 1.2 p. 5; §1.7 pp. 9–10; Thm 1.5 p. 9).

**Labels.** PROVED (argued in full here) · CERTIFIED (ARB) (python-flint balls, prec 192, exact rational inputs; as-run script
and md5 given) · FLINT (FLINT 3.0.1 zero isolation, Y2 §11, bb CONFIRMED) · COMPUTED (float; never a margin) · CITED-READ ·
SKETCH · FROM MEMORY (never load-bearing).

---

## 0. One screen

1. **The equality data exist now, and they are consistent with the FLINT truth.** P2's batch stored only positivity floors, so
   m_{10⁷}(t) was recomputed prime-side at 6751 exact rational t in [10¹³, 10¹³ + 1000] (Arb, prec 192, 1.39 CPU-h; P2's
   cross-check value reproduced to 28 digits). Subtracting the 4471 FLINT zeros' k₀ terms leaves the far field r(t) exactly
   (Theorem M). **CERTIFIED:** |r(t)| ≤ 8.1·10⁻⁴·Ψ(t) at every interior point, where Ψ is a PROVED envelope of the far field
   from HSW + MTY (Ψ = 3.25 at the centre). COMPUTED reading: at the centre r = 0.0022096, and the mean value of an on-line far
   field of density ρ is 0.0022194 — a 0.1% match.
2. **Theorem E-iso (PROVED): equality data turn P2's isolation-conditional 0.4347 into ≤ 0.1522, by the same hypothesis.** If a
   zero ρ₀ = ½ + η₀ + iγ₀ has all other in-window zeros on the line (positions unknown), then 2·min_{|v|≤r} k_{η₀}(v) ≤
   m_X(t) − R_X(t) + Ψ(t) for |γ₀ − t| ≤ r: the on-line neighbours are dropped by k₀ ≥ 0 instead of being bounded in absolute value
   (P2's 40–60 envelope), and the pair's main term 2k_{η₀}(0) = 4(cosh(η₀L) − 1)/(η₀²L) must fit under the actual VALUE of m_X.
   **CERTIFIED on 5001 cells tiling [10¹³ + 437.4875, 10¹³ + 562.5125] (557 zeros): η* ≤ 0.1522 everywhere, and η* = 0 (no pair,
   no multiple zero) on 54.9% of the cells.** No zero input: the certificate is prime-side plus HSW plus MTY.
3. **Planted clusters with the other positions known (Theorem LR, pointwise):** at the hardest site, the closest interior pair
   (gap 0.0293), an off-line pair replacing it at the midpoint is excluded for η ≥ 0.07 (margin 0.43 against Ψ), not at 0.05;
   added pairs and two-pair clusters are excluded at every η ≥ 0.01.
4. **The universal non-periodic rigidity theorem is located, not proved.** Theorem LR gives an exact Plancherel stability
   inequality (bb N-1 supplies only the uniqueness half, per Amendment 1 F2; the constants come from Plancherel and the HSW/MTY
   envelope, not from N-1). Turning it into a bound on configurations needs a lower bound for a weighted exponential
   sum: for mean-spacing-separated atoms this is Beurling–Selberg (Moitra Thm 2.2–2.3, CITED-READ) with the explicit constant
   (1 − L′/L)²(2L′ − 2πρ) ≈ 0.0096 — Y2's wall B > πρ with a number; for clustered atoms (gaps down to 0.015 here) no constant exists
   (Moitra Thm 3.1; Slepian via Candès–Fernandez-Granda §1.7). Position recovery is the wrong target; off-line detection is the
   right one, and its linearisation on the real configuration (COMPUTED) puts the no-isolation threshold for one planted pair at
   ≈ 0.2–0.3, the same order as Y2's W_g (0.234).
5. **New avenue:** super-resolution / Vandermonde conditioning (Moitra 2015; Candès–Fernandez-Granda 2014), read at source.
6. **Compute:** 1.42 CPU-h total, 2 workers, longest job 1300 s. Not progress on RH: the window is already verified by FLINT; the
   content is a certificate TYPE (prime-side exact values ⇒ local displacement bound under isolation) and its measured constants.

---

## 1. Target, exactly

**T (WAVE5 §3 Z2).** A NON-periodic, quantitative local rigidity theorem: equality data at X = 10⁷ (the exact values
m_{10⁷}(t) on a window), plus far-field control, determine a zero configuration in the window up to explicit stability constants;
then the test on the FLINT window (FLINT trust class, local only): are the data consistent with the FLINT configuration to the
certified accuracy, and would they exclude a planted cluster? Goal: a statement in which prime-side exact values certify a local
configuration, or the exact location of what blocks it.

**Amendment 1 (F2, F4), how it is met here.**
- F2: bb's N-1 is used ONLY as the uniqueness half (Theorem LR(ii), first clause: a compact change with the far configuration
  held fixed is visible at any band). It supplies no constant. The far field and every constant come from explicit N(T) bounds
  (HSW Cor 1.2) and the zero-free region (MTY Thm 1.3): Lemmas 3.1–3.2 and the envelope Ψ (§3.3), plus Plancherel for the
  signature (Theorem LR(i)). That the visible difference can be arbitrarily small is exactly the clustered-atom obstruction of
  §3.4, stated there with Moitra's/Slepian's exponential constants; the stability constant for the universal problem remains
  the open Level-3a problem, as F2 says.
- F4: the FLINT window is labelled FLINT trust class and local wherever it enters (§2, §5, §6.2 and the tables). The zero-side
  prediction of m_{10⁷} sums over ALL zeros: the window's 4471 zeros are summed explicitly, and the zeros outside it are
  bounded by the certified far-field tail Ψ(t) (§3.3; R-tail in Lemma 3.2). Every comparison in §5–§6 is "|m − R − zs| ≤ Ψ",
  never "m − R = zs". Theorem E-iso (§3.3, §6.1) does not use the window at all.

**Reassortment (WAVE5 §1).** Y2 asset (Lemma R / FLINT window / N-1 crack) × P2 blocker (M3-iso's isolation clause and its
η* = 0.4347 floor) × Y4 blocker B4 (no visibility-length law). The new avenue is super-resolution theory (Moitra; Candès–
Fernandez-Granda; Slepian), §3.4.

---

## 2. Setting and notation (P2's conventions, bb PASS; re-derived where marked)

- X = 10⁷, L = log X = 16.118…, T₀ = 10¹³, I = [T₀, T₀ + 1000].
- m_X(t) = ℓ(t) − 2 Re Σ_{n≤X} Λ(n)(1 − log n/L) n^{−½−it}, ℓ(t) = Re ψ(¼ + it/2) − log π (prime side; no zero input).
- **Theorem M, cosine form (P2 §10.1 (C), PASS):** for t not an ordinate, m_X(t) = Σ_ρ k_{η_ρ}(γ_ρ − t) + R_X(t), each zero once,
  η_ρ = β_ρ − ½, k_η(v) = 2∫₀^L (1 − x/L) cosh(ηx) cos(vx) dx, R_X(t) = −2Re K(1 − s) + 2Σ_{k≥1} Re K(−2k − s),
  K(u) = (e^{uL} − 1)/(u²L), s = ½ + it.
- **Closed forms (PROVED, one line each).** With F(a) := (e^{aL} − 1 − aL)/(a²L) = ∫₀^L (1 − x/L)e^{ax}dx:
  k_η(v) = Re[F(η + iv) + F(−η + iv)]; k₀(v) = 2(1 − cos vL)/(v²L) ≥ 0, k₀(0) = L; ∫_ℝ k_η(v) dv = 2π for every η.
- **Configurations.** An admissible configuration Z is a multiset of points ½ + η + iγ (η ∈ (−½, ½)), symmetric under η ↦ −η,
  whose counting function obeys HSW and whose displacements obey MTY (both below). m_Z(t) := Σ_{ρ∈Z} k_{η_ρ}(γ_ρ − t). By
  Theorem M, m_X − R_X = m_{Z_ζ} for the true configuration Z_ζ. **"Equality data on I"** means the values m_X(t) − R_X(t) for
  t ∈ I (as Arb balls at the sample points we hold).
- **FLINT window (Y2 §11, bb CONFIRMED, trust class FLINT):** Z_ζ ∩ {γ ∈ I} consists of exactly 4471 simple on-line zeros, the
  ordinates known as balls of radius ≤ 6.3·10⁻¹¹.

**Explicit inputs (CITED-READ this session).**
- **HSW** (2107.06506, Cor. 1.2, p. 2): for T ≥ e, |N(T) − (T/2π) log(T/2πe)| ≤ E(T) := 0.1038 log T + 0.2573 log log T + 9.3675.
- **MTY** (2212.06867, Thm 1.3, p. 3): no zeros with |t| ≥ 2 and σ ≥ 1 − 1/(5.558691 log|t|); p. 3: this is the widest known
  region for 3·10¹² < |t| ≤ exp(64.1). At 10¹⁴: η ≤ η_A := ½ − 1/(5.558691 log 10¹⁴) = 0.494418…

---

## 3. The theorems

### 3.1 Lemma 3.1 (kernel envelope; PROVED)

For every real v and 0 ≤ η < ½: |k_η(v)| ≤ (2 cosh(ηL) + 2)/((η² + v²) L) ≤ C(η)/v², C(η) := (2 cosh(ηL) + 2)/L.

*Proof.* k_η(v) = Re[F(η+iv) + F(−η+iv)] and Re[−aL/(a²L)] = Re(−1/a) = ∓η/(η² + v²) for a = ±η + iv, which cancel in the
sum. So k_η(v) = Re[(e^{(η+iv)L} − 1)/((η+iv)²L) + (e^{(−η+iv)L} − 1)/((−η+iv)²L)], and |e^{aL} − 1| ≤ e^{Re a·L} + 1,
|a|² = η² + v². ∎ (C(0) = 4/L = 0.248; C(η_A) = 178.9; C(½) = 196.3.)

### 3.2 Lemma 3.2 (far-field sums under HSW; PROVED)

Let t > 0, d > 0, ρ(u) := (1/2π) log(u/2π) (so that the HSW main term has derivative ρ), E as in HSW. Then
- (lower side) Σ_{0<γ≤t−d} (t − γ)^{−2} ≤ ρ(t)/d + 2E(t)/d²;
- (upper side) Σ_{γ≥t+d} (γ − t)^{−2} ≤ ρ(t)/d + (1/2π)[log(1 + d/t)/d + log((t + d)/d)/t] + [E(t + d) + E(2t)]/d²
  + (10 log(2t) + 5)/t²;
- (conjugate side) Σ_{γ>0} (t + γ)^{−2} ≤ ρ(t)/(4t) + 3E(t)/(4t²) + 2(log t + 1)/t.

*Proof.* Partial summation with n(v) := #{γ : distance ∈ [d, v]} and f(v) = v^{−2}: Σ = ∫_d^∞ n(v)·2v^{−3} dv. Lower side:
n(v) = N(t−d) − N(t−v) ≤ ∫_{t−v}^{t−d} ρ ≤ (v−d)ρ(t), plus E(t−d) + E(t−v) ≤ 2E(t) (E increasing; for t − v < e use N ≥ 0 and
main(e) < 0), giving ρ/d + 2E/d². Upper side: n(v) ≤ ∫_{t+d}^{t+v} ρ(u)du + E(t+d) + E(t+v); integrating by parts,
∫_d^∞ [∫_{t+d}^{t+v}ρ]·2v^{−3}dv = ∫_d^∞ ρ(t+v)v^{−2}dv = ρ(t)/d + (1/2π)∫_d^∞ log(1+v/t)v^{−2}dv, and the last integral equals
log(1+d/t)/d + log((t+d)/d)/t. For the E-part split at v = t: E(t+v) ≤ E(2t) for v ≤ t; for v ≥ t use E(u) ≤ 10 log u (u ≥ e)
and t + v ≤ 2v, ∫_t^∞ 20 log(2v) v^{−3} dv = (10 log(2t) + 5)/t². Conjugate side: Σ_{γ>0}(t+γ)^{−2} = ∫₀^∞ 2N(u)(t+u)^{−3}du;
for u ≤ t, N(u) ≤ uρ(t) + E(t) and ∫₀^t u(t+u)^{−3} = 1/(8t), ∫₀^t (t+u)^{−3} = 3/(8t²); for u ≥ t ≥ 10¹³, N(u) ≤ u log u
(HSW: (1/2π) < 1 and E(u) ≤ (1 − 1/2π) u log u), and ∫_t^∞ 2u log u·u^{−3} du = 2(log t + 1)/t. ∎ (R-tail: every majorant is
integrable on the whole range; R-dir: all are upper bounds; R-ball: d > 0 is asserted, the edge points t = T₀, T₁ are excluded.)

### 3.3 Definition (the far-field envelope Ψ) and Theorem E-iso (PROVED)

For t ∈ (T₀, T₁) put d₋ = t − T₀, d₊ = T₁ − t and
  Ψ(t) := C(η_A)·[S₋(d₋) + S₊(d₊) + S_conj(t)] + C(½)·[S₊(10¹⁴ − t) + S₊(10¹⁴ + t)] + C(½)·10/(t − 3)²,
with S₋, S₊, S_conj the three bounds of Lemma 3.2. **Claim (PROVED):** for every admissible configuration Z and every t ∈ (T₀, T₁),
|Σ_{ρ∈Z, γ_ρ∉[T₀,T₁]} k_{η_ρ}(γ_ρ − t)| ≤ Ψ(t). *Proof.* Lemma 3.1 termwise; zeros with 2 ≤ |γ| ≤ 10¹⁴ have η ≤ η_A (MTY, and
η_A is the value at the top of that range), zeros with |γ| > 10¹⁴ have η < ½ (counted again, harmlessly, with the larger
constant), zeros with 0 < |γ| < 3 (where MTY's |t| ≥ 2 is not assumed) number at most N(3) ≤ 10 and sit at distance ≥ t − 3; then
Lemma 3.2 for the three ranges (upper-side formula for the conjugate zeros beyond 10¹⁴, since their counting density
ρ(v − t) ≤ ρ(t + v)). ∎

Also Ψ₀(t) := (4/L)·[S₋ + S₊ + S_conj] + (tier B and C as above): the envelope IF every far zero were on the line. Ψ₀ is a
COMPUTED comparator (its hypothesis is not known), never an input.

**Theorem E-iso (equality data + isolation ⇒ an explicit displacement bound; PROVED).** Let t ∈ (T₀, T₁) and suppose ζ has a zero
ρ₀ = ½ + η₀ + iγ₀ with |γ₀ − t| ≤ r ≤ 0.09, and that every other zero with ordinate in [T₀, T₁] (other than ρ₀ and 1 − ρ̄₀)
lies on the critical line (positions unknown; multiplicity allowed). Then
  2·min_{|v|≤r} k_{η₀}(v) ≤ m_X(t) − R_X(t) + Ψ(t).
Consequently, with κ(η, r) := min_{|v|≤r} k_η(v) (increasing in η for r ≤ 0.09), every η₀ ≥ η*(t, r) is excluded in the cell,
where η*(t, r) := inf{η : 2κ(η, r) > m_X(t) − R_X(t) + Ψ(t)}; and if 2κ(0, r) > m_X(t) − R_X(t) + Ψ(t) then **no** pair and no
multiple zero has an ordinate within r of t (η* = 0).

*Proof.* Theorem M at t (P2 states it for t not an ordinate; both sides are continuous in t, the prime side being a finite sum
plus Re ψ and the zero side converging locally uniformly since Σ|k_η| ≤ Σ C/v², so the identity holds at every t; bb N1): m_X(t) −
R_X(t) = 2k_{η₀}(γ₀ − t) + Σ_{other in-window} k₀(γ − t) + Σ_{far} k_{η}(γ − t) ≥ 2k_{η₀}(γ₀ − t) + 0 − Ψ(t), by k₀ ≥ 0 and §3.3.
Monotonicity: k_η(v) = 2∫₀^L (1 − x/L) cosh(ηx) cos(vx) dx with cos(vx) ≥ cos(0.09·L) = cos(1.4506) > 0 for |v| ≤ 0.09, and cosh(ηx)
is increasing in η. ∎

**How κ(η, r) is certified (the cell lower bound; PROVED).** κ(η, r) ≥ κ_lb(η, r) := k_η(0) − M₂(η) r²/2, with k_η(0) =
2(cosh(ηL) − 1)/(η²L) (k₀(0) = L) and M₂(η) := 2∫₀^L (1 − x/L) x² cosh(ηx) dx ≥ sup_v |k_η″(v)| (Taylor at 0; k_η is even, so
k_η′(0) = 0). Closed form: M₂(η) = J(η) + J(−η), J(a) = e^{aL}(L/a² − 4/a³ + 6/(a⁴L)) − 2/a³ − 6/(a⁴L) (elementary; checked
against mpmath quadrature at η = 0.1: 1104.906 both), and the crude M₂(η) ≤ cosh(ηL) L³/6 is used for η < 0.01 (cancellation).
The exclusion predicate is evaluated as an Arb ball comparison 2·lower(κ_lb) > upper(m_X − R_X + Ψ) and η* is found by
bisection (14 steps, from the exact rational 4939/10000 downward); monotonicity of the TRUE κ in η makes every η ≥ η* excluded
whatever the predicate's non-monotonicity in the lower bound. Cells: [t_i − r, t_i + r] with r = h/2 for the fine grids
(h = 1/40), so consecutive cells share endpoints and tile the fine regions with no gap (R-split); for the coarse grid (h = ½)
r = 0.09 and the cells cover only 36% of the window.

*Remarks.* (a) The hypothesis is exactly P2's Iso(γ₀; 0, R) with R = 1000 − |γ₀ − T₀| ... i.e. isolation within the window, and the
conclusion is of the same shape as P2's Theorem M3-iso (§14), with η* = 0.4347 there. The gain comes from using the VALUE of m_X(t)
rather than its positivity: P2 bounded the on-line neighbours in absolute value (their near-zero envelope is 40–60, P2 §10.2),
whereas here they are simply dropped by positivity, and the pair's main term 2k_{η₀}(0) = 4(cosh(η₀L) − 1)/(η₀²L) must fit under
the actual data value. (b) It is not cluster-proof: a second off-line pair near t contributes k_{η}(v), which is negative for
some v, so the isolation clause is load-bearing (Y2 NG1/NG2 explain why some clause must be). §3.6 gives the η₁-relaxation.

### 3.4 Theorem LR (local rigidity against compact modifications; PROVED) and the universal question

Let Z, Z′ be admissible and coincide outside a set of ordinates inside J ⊂ I. Put ν̂(x) := Σ_{ρ∈Z, γ∈J} cosh(η_ρ x)e^{iγ_ρ x} −
Σ_{ρ∈Z′, γ∈J} cosh(η_ρ x)e^{iγ_ρ x} and σ_ν := m_Z − m_{Z′} (the "signature"). Then
- (i) σ_ν(t) = ∫_{−L}^{L} (1 − |x|/L) ν̂(x) e^{−ixt} dx for all t ∈ ℝ, and ‖σ_ν‖²_{L²(ℝ)} = 2π ∫_{−L}^{L} (1 − |x|/L)² |ν̂(x)|² dx
  (Plancherel; the x-integral is of a finite exponential polynomial, so it is elementary and Arb-certifiable for any given ν);
- (ii) (uniqueness half = bb N-1, with the far configuration held fixed) if σ_ν vanishes on an interval then ν = 0; and, separately
  (quantitative half, from (i) and Lemma 3.1, not from N-1), for an interval I′ with dist(J, ℝ∖I′) ≥ D,
  sup_{I′}|σ_ν| ≥ ‖σ_ν‖_{L²(I′)}/√|I′| and ‖σ_ν‖²_{L²(I′)} ≥ 2π∫(1 − |x|/L)²|ν̂|² − 2C_max² n_ν²/(3D³), n_ν := #(Z∩J) + #(Z′∩J),
  C_max := max C(η) over the atoms;
- (iii) hence if Z and Z′ are both consistent with the equality data on I′ to accuracy ε, then
  2π∫_{−L}^{L}(1 − |x|/L)²|ν̂(x)|²dx ≤ 4ε²|I′| + 2C_max²n_ν²/(3D³): **an explicit stability inequality**, with no periodicity.

*Proof.* (i) is Theorem M's cosine form term by term, with (1 − |x|/L)cosh(ηx)e^{iγx} the Fourier representation of
k_η(γ − ·); Plancherel. (ii) σ_ν is entire of exponential type L, so vanishing on an interval forces σ_ν ≡ 0, hence
(1 − |x|/L)ν̂ = 0 a.e. on (−L, L), and a finite exponential polynomial vanishing on an interval vanishes identically, so all atoms
cancel (bb's argument, REVIEW_Y2 §1). The tail: |σ_ν(t)| ≤ Σ_{atoms} C(η)/(γ − t)² ≤ C_max n_ν/dist(t, J)², integrated over
ℝ∖I′. (iii) combine. ∎

**What (iii) does and does not give.** It bounds the weighted band energy of the difference ν̂. To turn that into a bound on
the configurations themselves one needs a LOWER bound of ∫(1 − |x|/L)²|ν̂|² in terms of ν's atoms: that is the Ingham /
Beurling–Selberg / super-resolution question, and it is where the explicit constant lives or dies:
- **Separated atoms (PROVED, explicit, via Moitra Thm 2.2 CITED-READ pp. 6–7).** If all atoms of ν are on the line with real
  frequencies γ_j pairwise ≥ g apart and weights a_j ∈ ℤ, then for every L′ < L with 2L′ > 2π/g,
  ∫_{−L}^{L}(1 − |x|/L)²|ν̂|² ≥ (1 − L′/L)² (2L′ − 2π/g) Σ|a_j|². (Moitra's argument with the Beurling–Selberg minorant c_E of the
  indicator of [−L′, L′], Fourier support [−g/2π, g/2π] in his normalisation, excess 1/Δ = 2π/g; the Dirac comb is replaced by
  Lebesgue measure, which only drops a step. This is the Montgomery–Vaughan inequality.) At 10¹³: 2π/g with g the mean spacing
  1/ρ = 0.2236 is 28.1 = 2πρ, so L′ > πρ = 14.05 is needed: **exactly Y2's rigidity wall B > πρ, now with a constant**:
  best (1 − L′/L)²(2L′ − 28.1) at L′ ≈ 14.7 is ≈ 0.0096 — positive, explicit, and tiny.
- **Clustered atoms (the obstruction, located).** The actual window has gaps down to 0.0293 (interior) and 0.0152 (near T₁,
  bb REVIEW_Y2_FLINT), against the mean 0.2236. For such sets no separation-type lower bound exists: Moitra Thm 3.1 (CITED-READ
  pp. 9–11) gives, below the threshold, condition numbers ≥ 2^{Ω(k)}, and Candès–Fernandez-Granda §1.7 (CITED-READ pp. 9–10, via
  Slepian) gives explicit unit-norm clustered signals with ‖P_W x‖ ≈ e^{−(0.4831 + 2 log SRF)k}. In our variables the Rayleigh
  scale is 2π/L = 0.39: the mean gap 0.224 is already 1.7× below it (the band L is only 15% above the critical density πρ), and the
  close pairs (gap 0.029, 0.015) are 13–26× below it, so a k-atom cluster is resolved only at the cost of a constant exponentially
  small in k. **So a universal, non-periodic rigidity constant for the
  positions of ON-LINE zeros does not exist at this band; it exists (and is ≈ 0.01) only for differences whose atoms are
  mean-spacing-separated.** This is the precise non-periodic analogue of Y2's degenerate N ≤ 12 families (Lemma R's a_{N/2−1} = 0).
- **But position rigidity is the wrong target for RH.** Moving on-line zeros within the resolution 2π/L is invisible AND
  harmless. The RH-relevant question is whether an OFF-line pair can be mimicked by on-line rearrangements plus the far field,
  i.e. the distance from the signature 2k_η(v − ·) to the set of differences of on-line configurations. Theorem E-iso answers it
  under isolation; §7 computes its linearisation on the real configuration (COMPUTED); the nonlinear universal version is the
  named blocker (§8).

### 3.5 Corollary (what the data exclude at a cell, both routes) — see §6 for the numbers

### 3.6 η₁-relaxation of the isolation clause (SKETCH with the constants named; not certified)

If the other in-window zeros may have |η| ≤ η₁, replace 0 by −Σ k⁻_{η₁}(γ − t) where k⁻ = max(0, −k). With M⁻(η₁) := sup_v k⁻_{η₁}(v)
and HSW, Σ_{|γ−t|≤D₀} k⁻ ≤ (2D₀ρ(t) + 2E(t))·M⁻(η₁) and the rest ≤ C(η₁)·(S₋(D₀) + S₊(D₀)). The HSW slack 2E ≈ 26.7 zeros
times M⁻(η₁) is the cost; for η₁ ≤ 0.05 it is a few units (COMPUTED estimate), so the threshold moves from ≈ 0.1 to ≈ 0.15 at the
centre. Not run; next step.

---

## 4. The equality data (CERTIFIED (ARB), prime side only; no zero input)

**4.1 Evaluator.** z2_common.PrimeSide (21e934ba) is P2's c9 evaluator re-implemented: all 665 134 prime powers n ≤ 10⁷,
c_n n^{−½} as Arb balls, e^{−it log n} by acb exp, ℓ(t) by acb digamma, prec 192, t an exact rational. R_X(t) is evaluated
exactly with kmax = 50 trivial-zero terms and a rigorous tail ball |tail| ≤ π/(tL) (R-tail). Pilot (z2_pilot.py 50ec1cb3 →
z2_pilot.json b619ca41): P2's cross-check value m_{10⁵}(10¹³ + ⅓) = 20.419909106586085492425020315… (P2 §9.3) is reproduced:
**20.4199091065860854924250203154 ± 2.65·10⁻²⁹**. Cost measured: 0.63–0.65 CPU-s per point at X = 10⁷ (pilot 0.69).

**4.2 Grids (all offsets t − T₀ exact rationals; z2_data.py e376b553, runner z2_run_data.sh 85a183f5).**

| tag | offsets | step | points | CPU-s | file (md5) |
|---|---|---|---|---|---|
| coarse | 0 … 1000 | ½ | 2001 | 1290 | z2_data_coarse.json 56c459d8 |
| centre | 475 … 525 | 1/40 | 2001 | 1300 | z2_data_centre.json 397d14a7 |
| site2 | 448 … 468 | 1/40 | 801 | 505 | z2_data_site2.json 8cd704ee |
| extA | 437.5 … 474.975 | 1/40 | 1500 | 956 | z2_data_extA.json a57a7d43 |
| extB | 525.025 … 562.5 | 1/40 | 1500 | 949 | z2_data_extB.json a4250494 |

6751 distinct points; 1052 offsets occur in two files (coarse ∩ fine, site2 ∩ extA) and the two independently computed balls
are **identical** at every one (printed to 30 digits with radius; z2_zero_side.log). Total 5000 CPU-s = 1.39 CPU-h, two workers,
longest job 1300 s. The fine grids tile [437.5, 562.5] at spacing 1/40 with no gap (checked as exact rationals).

Values: m_{10⁷}(T₀ + 500) = 31.40447003557569688549977 ± 2.2·10⁻²⁴; the window values range over about [4, 52] (the certified
E-iso upper bounds m − R + Ψ on the fine region range over [11.34, 51.73]).

## 5. The far-field residual on the FLINT window: consistency (CERTIFIED (ARB) + FLINT)

z2_zero_side.py (9fe8ed41) → z2_zero_side.json (783cff60). For every point: zs(t) = Σ over the 4471 FLINT ordinates of
k₀(γ − t) (balls; cells containing 0 use the alternating series 2(1 − cos w)/w² = 1 − w²/12 + [0, w⁴/360], R-ball), R_X(t), and
r(t) := m_X(t) − R_X(t) − zs(t), which by Theorem M equals the far field Σ_{γ∉[T₀,T₁]} k_η(γ − t) exactly.

**Result (CERTIFIED (ARB); the 4471 ordinates are FLINT trust class and local; the zeros outside the window enter only through
the certified tail Ψ, Amendment 1 F4): at all 6749 interior points, upper(|r(t)|) ≤ lower(Ψ(t)).** So the
equality data are consistent with the FLINT configuration (FLINT trust class, local) under the HSW + MTY far-field envelope, and max |r|/Ψ = 8.1·10⁻⁴
(a 1200× margin). Samples:

| t − T₀ | r(t) (far field) | Ψ(t) | Ψ₀(t) (COMPUTED comparator) |
|---|---|---|---|
| ½ | 1.55480267 ± 8·10⁻⁹ | 20768.7 | 28.72 |
| 5 | 0.114879 ± 2·10⁻⁷ | 352.92 | 0.4881 |
| 50 | 0.011369 ± 2·10⁻⁷ | 18.814 | 0.02602 |
| 500 | 0.0022096 ± 5·10⁻⁸ | 3.24792 | 0.004492 |
| 995 | 0.1098105 ± 4·10⁻⁸ | 353.48 | 0.4889 |

**A reading (COMPUTED, not a theorem).** Even against Ψ₀, the envelope that would hold if every far zero were on the line, the
residual never exceeds 0.59 Ψ₀. More sharply: on [475, 525] the residual is 0.002199–0.002250 (median 0.0022211), while the
MEAN value of an on-line far field of density ρ at distance ≥ 500 is ρ∫_{|v|>500} 2(1 − cos vL)/(v²L) dv ≈ 4ρ/(500L) = 0.0022194.
The agreement is 0.1%. The oscillatory part (cos vL, phases e^{iγL} of ~10¹³ far zeros) averages out, as it should. This is the
first "equality-data measurement" of the far field; a single far pair at the MTY edge within 10⁴ of the window would contribute
up to 2C(η_A)/v² ≈ 3.6·10⁻⁶ at v = 10⁴ (so individual far pairs at that distance ARE below this resolution: the measurement does
not exclude them; NG1 says band-limited data cannot see a displaced far lattice at all).

## 6. Theorem E-iso on the window: certified η*(t) profile; planted-cluster tests

**6.1 The certified profile (CERTIFIED (ARB); z2_eiso.json 2bdeb1bc).** For each fine cell [t_i − 1/80, t_i + 1/80],
t_i = T₀ + 437.5 + j/40, j = 0..5000 (5001 cells tiling [T₀ + 437.4875, T₀ + 562.5125], a region holding 557 of the FLINT zeros; bb N2):

| statistic over the 5001 fine cells | value |
|---|---|
| cells where the test is vacuous (η* ≥ 0.4939) | **0** |
| cells with η* = 0 (no pair and no multiple zero can have its ordinate in the cell, under in-window isolation) | **2746 (54.9%)** |
| 75th / 90th percentile of η* | 0.0705 / 0.0980 |
| **maximum η*** | **0.1522** (cell at T₀ + 518.125, where m − R + Ψ = 51.73) |
| by region: extA (437.5–475) / centre / extB (525–562.5) max η* | 0.1497 / 0.1522 / 0.1465 |

**Theorem (instance, CERTIFIED (ARB) + FLINT-free: no zero input at all).** Let ρ₀ = ½ + η₀ + iγ₀ be a zero of ζ with
γ₀ ∈ [10¹³ + 437.4875, 10¹³ + 562.5125] such that every other zero with ordinate in [10¹³, 10¹³ + 1000] lies on the critical line.
Then **η₀ < 0.1522**; and for γ₀ in 54.9% of the cells, no such ρ₀ exists at all (not even a double on-line zero). *Inputs:*
the Arb values of m_{10⁷} (prime side), Lemma 3.1–3.2, HSW, MTY. *Note the FLINT window is NOT an input here* (the on-line
neighbours enter only through k₀ ≥ 0); the FLINT window is what tells us the hypothesis is in fact true and the conclusion vacuous
for ζ. Compare P2 §14: the same hypothesis gives η₀ < 0.4347 (positivity only). The gain is the value of m_X(t) versus m_X ≥ 0.

Coarse cells (radius 0.09 around the 1748 coarse points at distance ≥ ½ from the edges; cover 36% of the window): 14 vacuous (near
the edges, where Ψ ≥ 10³), 205 with η* = 0, median η* = 0.135, maximum 0.492. The radius-0.09 Taylor loss M₂(η)r²/2 is what weakens
them; a 1/40 grid over the whole window (≈ 7 CPU-h) would give the fine profile everywhere.

**6.2 Planted alternatives with KNOWN other positions (CERTIFIED (ARB); z2_planted.json 2a5ddb0b).** Here Z′ = FLINT
configuration (FLINT trust class, local) with a local change, and the test is lower|r + σ_ν| > upper Ψ at some data point (Theorem LR(i) applied pointwise;
the far field of Z′ is free but bounded by Ψ). Two sites: the centre (v = T₀ + 500.07, nearest zeros at 499.945, 500.197) and
**site2 = the closest interior pair** (gap 0.0293 at T₀ + 457.906/457.935, v = T₀ + 457.92: the hardest case, an off-line pair
replacing a Lehmer-type close pair at its midpoint).

| site | Z′ | excluded for η ≥ | not excluded at | margin at the threshold |
|---|---|---|---|---|
| centre | A: pair at v replaces the 2 nearest zeros | 0.01 (all tested) | — | 6.54 at η = 0.01 (position change dominates: the removed zeros sit 0.126 off v) |
| centre | B: pair at v added, nothing removed | 0.01 (all) | — | 29.0 (two extra zeros' mass 2k_η(0) ≥ 2L = 32.2 vs Ψ = 3.25) |
| centre | C: two pairs at v ± 0.15 replace the 4 nearest | 0.01 (all) | — | 11.1 |
| **site2** | **A: pair replaces the close pair at its midpoint** | **0.07** (margin 0.43: \|r + σ\| ≥ 3.703 vs Ψ ≤ 3.2717) | 0.05 (\|r + σ\| = 1.929) | threshold in (0.05, 0.07] |
| site2 | B / C | 0.01 (all) | — | 24.8 / 5.05 |

Reading: with the other positions known, a Lehmer-type pair is certified not to be an off-line pair of displacement ≥ 0.07; the
signature there is ≈ (η² + δ²)|k₀″(0)| = 698(η² + 2.1·10⁻⁴) (δ = half-gap), which crosses Ψ = 3.27 at η ≈ 0.066, matching.
Against Ψ₀ (COMPUTED) every variant is excluded at η = 0.01.

**6.3 Both routes in one line.** Positions known: η ≥ 0.07 excluded at the hardest site. Positions unknown but on the line
(E-iso): η ≥ 0.1522 excluded everywhere on the 125-unit region, η ≥ 0 excluded on 55% of it. P2's positivity-only version:
0.4347. MTY unconditional: 0.4940.

## 7. Linearised stability on the real configuration (COMPUTED, float64; z2_lin.py 9feed0d7 → z2_lin.json 60fb747d)

Unknowns: displacements δ_j of all 4471 on-line zeros; data: the centre fine grid (2001 points) plus flanks every ½; model
δm(t_i) = Σ_j k₀′(u_j − t_i) δ_j = (Aδ)_i; weights 1/Ψ(t_i) (float proxy, Ψ(centre) = 3.2479 ✓ vs Arb 3.24792). Question: can the
centre planted pair (variant A) be absorbed by small on-line rearrangements?

| η | max_i \|s(t_i)\|/Ψ_i (signature) | residual max_i \|s − Aδ\|_i/Ψ_i after ridge LSQ (λ = 10⁻²) | max \|δ_j\| |
|---|---|---|---|
| 0.05 | 3.54 | 0.022 | 0.095 |
| 0.1 | 5.33 | 0.042 | 0.144 |
| 0.2 | 15.2 | 0.20 | 0.43 |
| 0.3 | 45.6 | **1.16** | 1.43 |
| 0.4347 | 215 | 18.7 | 7.6 |

Readings (all COMPUTED, and the linearisation is only meaningful for |δ| ≲ 2π/L·¼ ≈ 0.1):
- In the LINEAR model the signature of a pair with η ≤ 0.2 can be pushed below Ψ by moving on-line zeros by up to 0.1–0.4; at
  η = 0.3 it cannot (residual > Ψ even with |δ| = 1.4, far outside linear validity). So the universal (no-isolation,
  positions-free) threshold for a single planted pair, if the linear adversary is indicative, lies between 0.2 and 0.3 — the same
  order as Y2's certified all-g positivity adversary W_g (η = 0.234) and inside Y2's open interval (0.234, 0.494).
- The weighted Jacobian's singular values on the centre block (670 unknowns in [425, 575] against 2001 points in [475, 525]) have
  441 values < 1 and 434 < 0.1, mostly ~10⁻¹⁴–10⁻¹⁹: these are the zeros OUTSIDE the data window (446 of the 670; their columns are
  1/v² tails) plus the sub-resolution cluster directions; the window's own 223 zeros against ≈ L·50/π = 256 band-limited degrees
  of freedom leave a 15% margin, as the DOF count (Y2 Lemma R, Beurling density) predicts. Nothing certified here.

## 8. Obstruction → workaround → attempt; hand-off

| obstruction | workaround | outcome | next |
|---|---|---|---|
| P2's batch holds no equality values (only floors) | recompute m_{10⁷} prime-side on exact rational grids | DONE: 6751 Arb values, 1.39 CPU-h, P2's cross-check reproduced to 28 digits | 1/40 grid on the whole window ≈ 7 CPU-h (lead) |
| far field unknown (NG1: band data cannot see a displaced far lattice) | explicit envelope Ψ from HSW + MTY (Lemmas 3.1–3.2), three tiers | PROVED; Ψ(centre) = 3.25, Ψ(50) = 18.8; data consistent with FLINT at 1200× margin | tighten C(η) by the smooth B-spline weight (P2's L7) if the window is re-run |
| M3-iso's η* = 0.4347 (P2 §10.2: near-zero envelope 40–60 ≫ main term) | use the VALUE of m_X, drop on-line neighbours by positivity (Theorem E-iso) | **PROVED + CERTIFIED: η* ≤ 0.1522 on a 125-unit region, η* = 0 on 55% of it; same isolation clause** | η₁-relaxation (§3.6); Λ-modulation + value to push toward the detection law 1.3/L ≈ 0.08 |
| isolation clause (Y2 NG1/NG2: some clause is necessary for positivity data) | equality data: Theorem LR for specific alternatives; linearised universal test | LR PROVED; planted Lehmer pair excluded at η ≥ 0.07 (positions known); universal threshold COMPUTED ≈ 0.2–0.3 (linear) | nonlinear adversary search (NG2-style, now against equality values) |
| universal non-periodic constant (Level 3a) | Ingham / Beurling–Selberg (Moitra Thm 2.2–2.3) | PROVED for mean-spacing-separated atoms: constant (1 − L′/L)²(2L′ − 2πρ) ≈ 0.0096 at L′ = 14.7 — the Y2 wall B > πρ with a number; **NO constant for clustered atoms** (Moitra Thm 3.1 / Slepian: exponentially small) | restate the target as off-line detection, not position recovery (§3.4 last bullet) |
| coarse cells weak (r = 0.09 Taylor loss) | exact M₂(η) closed form | improved (205 cells at η* = 0, median 0.135) but still far from the fine profile | fine grid everywhere |

**Pairings with the ledger.**
- Y2 asset (FLINT window, N-1) × P2 blocker (isolation floor): the reassortment this memo is about; outcome above.
- Y4 B4 (visibility-length law): Theorem E-iso gives a law of a different kind: at band L and far-field distance D, a pair with
  2k_η(0) > m_X(γ₀) − R + C(η_A)(2ρ/D + 4E/D²) is visible; the D-dependence is the envelope (1/D), the η-dependence is cosh(ηL).
- Y2 NG2 witnesses: W_s's values range 1.15–170 (bb REVIEW_Y2 §2); ζ's range here is ≈ 4–52. Equality data therefore exclude the
  W_s/W_m-type adversaries pointwise, not only threshold-wise (COMPUTED comparison; the periodic adversaries are not embedded).
- Z0/Z1: the η*(t) profile is a window-local "inertia-like" object with no zero input; a certified ν₋ staircase (Z1) at 10¹³ would
  be the all-g analogue of the slice-value test here.
- MTY §10 (their "exclude zeros in small finite regions"): E-iso needs the equality value at the height in question, i.e. prime
  sums of length X with L > πρ(t); at t = e^{4·10⁴} that is X ≈ e^{2·10⁴}: not applicable, as Y2 already noted.

**NEW ASSETS (file:line).**
- Theorem E-iso (equality data + isolation ⇒ η₀ bound; PROVED): Z2/memo.md §3.3.
- Lemma 3.1 (kernel envelope (2cosh(ηL) + 2)/((η² + v²)L)) and Lemma 3.2 (three far-field sums under HSW): Z2/memo.md §3.1–3.2.
- The envelope Ψ(t) and its certified instance Ψ(T₀ + 500) = 3.2479216: Z2/memo.md §3.3, §5.
- 6751 Arb values of m_{10⁷} on P2's window (prime side, exact rational t), with P2's cross-check reproduced: Z2/out/z2_data_*.json, §4.
- Consistency certificate: far-field residual ≤ 8.1·10⁻⁴ Ψ at all 6749 interior points, and the on-line mean-value match 0.1%
  (COMPUTED reading): §5.
- Certified η*(t) profile: η* ≤ 0.1522 on [T₀ + 437.4875, T₀ + 562.5125], η* = 0 on 55% of the cells: §6.1, z2_eiso.json 2bdeb1bc.
- Lehmer-pair planted test: excluded at η ≥ 0.07 with positions known: §6.2.
- Theorem LR (Plancherel stability inequality for compact modifications; N-1 is its uniqueness half only) and the separated-atoms constant via
  Beurling–Selberg (Moitra, CITED-READ): §3.4.
- New avenue, read at source: super-resolution theory (Moitra 1408.1681 Thm 2.2–2.3, 3.1; Candès–Fernandez-Granda 1203.5871 Thm 1.2,
  1.5, §1.7) as the quantitative frame for Level 3a: §3.4.

**NEW BLOCKERS.**
- B-Z2.1: the isolation clause is still load-bearing in E-iso (a second off-line pair near t can be negative): §3.3 Remark (b).
- B-Z2.2: no universal non-periodic rigidity constant for clustered on-line atoms at band L = 1.147·πρ (Moitra Thm 3.1 / Slepian);
  position recovery is the wrong target; the right one (distance from an off-line signature to on-line rearrangements) is
  nonlinear and only its linearisation was computed (≈ 0.2–0.3): §3.4, §7.
- B-Z2.3: the coarse-grid cells (r = 0.09) are weak; the full-window fine profile costs ≈ 7 CPU-h: §6.1.
- B-Z2.4: Ψ is dominated by C(η_A) ≈ 179 (far zeros allowed at the MTY edge); any improvement of the far envelope needs either a
  wider zero-free region or a smoother weight (B-spline, P2 L7) that decays like 1/v⁴: §3.3.

**Best next step (one).** Run the 1/40 grid on the whole window (≈ 7 CPU-h, lead/user) and the η₁-relaxation (§3.6) with
certified M⁻(η₁): that gives the complete certified profile "under η₁-isolation, η₀ < η*(t)" on P2's window, with η* ≈ 0.15–0.2,
i.e. a window statement of a new kind (prime-side exact values certify a local displacement bound) that P2's positivity floors
could not give. Then attack B-Z2.1 by an NG2-style search for crowd adversaries against the equality VALUES (not thresholds).

## 9. Lean statement layer (for the lead; nothing built; one theorem per certificate, numerals per theorem, per bb R1)

```lean
-- (Z2-L1) Lemma 3.1, kernel envelope.  TRUE: Re(-1/a) cancels between a = η+iv and -η+iv; |e^{aL} - 1| ≤ e^{Re a·L} + 1.
theorem fejer_cosh_kernel_envelope (L η v : ℝ) (hL : 0 < L) (hη : 0 ≤ η) (hv : η ≠ 0 ∨ v ≠ 0) :
    |2 * ∫ x in (0:ℝ)..L, (1 - x / L) * Real.cosh (η * x) * Real.cos (v * x)|
      ≤ (2 * Real.cosh (η * L) + 2) / ((η ^ 2 + v ^ 2) * L)

-- (Z2-L2) Lemma 3.2 lower side, as a pure Abel-summation lemma (no ζ).  TRUE.
theorem inv_sq_sum_of_count_bound (d ρ E : ℝ) (hd : 0 < d) (hρ : 0 ≤ ρ) (hE : 0 ≤ E) (S : Finset ℝ)
    (hS : ∀ s ∈ S, d ≤ s) (hcount : ∀ v, d ≤ v → ((S.filter (fun s => s ≤ v)).card : ℝ) ≤ (v - d) * ρ + 2 * E) :
    ∑ s ∈ S, (1 / s ^ 2) ≤ ρ / d + 2 * E / d ^ 2

-- (Z2-L3) cell lower bound and monotonicity (Theorem E-iso's two analytic inputs).  TRUE (Taylor at 0, k even; cos(vx) > 0).
theorem keta_cell_lower (L η r : ℝ) (hL : 0 < L) (hη : 0 ≤ η) (hr : 0 ≤ r) (M₂ : ℝ)
    (hM : M₂ = 2 * ∫ x in (0:ℝ)..L, (1 - x / L) * x ^ 2 * Real.cosh (η * x)) :
    ∀ v, |v| ≤ r → 2 * ∫ x in (0:ℝ)..L, (1 - x / L) * Real.cosh (η * x) * Real.cos (v * x)
                   ≥ 2 * (Real.cosh (η * L) - 1) / (η ^ 2 * L) - M₂ * r ^ 2 / 2    -- (η = 0: the value L; state separately)
theorem keta_mono_in_eta (L v : ℝ) (hL : 0 < L) (hv : |v| * L ≤ 3 / 2) {η₁ η₂ : ℝ} (h : 0 ≤ η₁) (h' : η₁ ≤ η₂) :
    ∫ x in (0:ℝ)..L, (1 - x / L) * Real.cosh (η₁ * x) * Real.cos (v * x)
      ≤ ∫ x in (0:ℝ)..L, (1 - x / L) * Real.cosh (η₂ * x) * Real.cos (v * x)

-- (Z2-L4) Theorem E-iso, window instance [10^13 + 475, 10^13 + 525] (shape only; the Arb values m_X(t_i) at the 2001 grid points
-- and Ψ(t_i) are the certificate data, Telperion/Arb trust class, as P2's L6; the explicit-formula identity (Theorem M) is the
-- analytic input, not in Mathlib).  Numeral 1523/10000 > the certified maximum 0.15220343 on [475, 525] (bb N3).
theorem eiso_1e13_475_525 (ρ₀ : ℂ) (h0 : riemannZeta ρ₀ = 0) (hstrip : 0 < ρ₀.re ∧ ρ₀.re < 1)
    (hγ : ρ₀.im ∈ Set.Icc (10^13 + 475 : ℝ) (10^13 + 525))
    (hiso : ∀ ρ : ℂ, riemannZeta ρ = 0 → 0 < ρ.re → ρ.re < 1 → ρ.im ∈ Set.Icc (10^13 : ℝ) (10^13 + 1000) →
              ρ ≠ ρ₀ → ρ ≠ 1 - star ρ₀ → ρ.re = 1/2) :
    ρ₀.re - 1/2 < 1523/10000
-- (Z2-L5) Theorem LR (i): Plancherel for the signature.  TRUE; Mathlib: Fourier–Plancherel on L² plus the finite sum.
```

## 10. Soundness checklist (WAVE5 §2); files; compute

- **R-round.** Every certified comparison is an Arb ball comparison (upper(|r|) ≤ lower(Ψ); lower(2κ_lb) > upper(m − R + Ψ);
  lower(|r + σ|) > upper(Ψ)); the quoted decimals are rounded in the safe direction (η* = 0.1522 is the bisection's upper end
  0.15220343…; margins are lower ends). The one float in a certified path is none: Ψ's HSW/MTY constants enter as decimal strings
  through arb("…"), which are balls containing the decimal. Memory note "float(x.upper()) rounds nearest" respected: floats
  appear only in COMPUTED readings.
- **R-box.** The E-iso cells are intervals in γ₀; the Taylor bound κ_lb holds over the whole cell (sup|k″| ≤ M₂ on ℝ). The
  envelope Ψ(t) is evaluated at the exact t of each data point (it is not a cell statement; the data point is exact).
- **R-cover / R-split.** The 5001 fine cells [t_i − 1/80, t_i + 1/80] share endpoints and tile [437.4875, 562.5125] with no gap
  (checked as exact rationals after the dedup fix: the first run had kept coarse records at the 1052 coincident offsets; the final
  run keeps the fine ones, and the two independently computed values at every coincident offset are identical). The coarse cells
  (r = 0.09) are stated as covering 36% of the window only. Ψ's three tiers overlap (double counting only raises an upper bound).
- **R-vac.** No Telperion `prove`. Theorem E-iso has content (η* < 0.4939 in every fine cell; η* = 0 in 2746). Lemma 3.2 is used
  with d > 0 only (edge points t = T₀, T₁ carry no envelope and are excluded from every certified claim).
- **R-prec.** The Lean layer parenthesises every integral binder.
- **R-ball.** k₀ at balls containing 0 uses the alternating series with |w| < 1 asserted; k_η at v-balls is never used in a
  certified path (it was, in the first draft, and blew up to ±73; replaced by κ_lb). log and division arguments: t ± d > 0, η² + v² > 0.
- **R-dir.** Ψ is an upper bound on |far field|, used as m − R ≥ main − Ψ (lower side only). HSW/MTY used as upper bounds on counts
  and on η. M₂ is an upper bound on |k″| (exact closed form J(η) + J(−η), checked against quadrature); the crude cosh(ηL)L³/6 for
  η < 0.01.
- **R-tail.** Every far-field majorant is integrated over its whole range (Lemma 3.2 proofs); the R_X tail π/(tL).
- **R-asrun.** Scripts and outputs with md5 below; superseded: the first z2_zero_side outputs (overwritten in place; no file kept,
  the change is the dedup order and the exact M₂, both described). z2_pilot.json records the pilot.
- **R-label.** CERTIFIED (ARB): §4 values, §5 consistency, §6.1 profile, §6.2 exclusions. FLINT: the ordinates (§5 only). PROVED:
  §3.1–3.4 (LR, E-iso, lemmas). COMPUTED: §5 "reading", §7 entirely, the W_s comparison, the 0.2–0.3 heuristic. SKETCH: §3.6.
- **Process.** Two workers at most (checked with ps before every launch), BLAS/OMP/FLINT threads pinned to 1, every job < 30 min
  (longest 1300 s), DONE files, foreground waits (sleep loops on DONE files; no pgrep). No git, no Lean/lake, no subagents, nothing
  under [local path] touched, nothing outside Z2/ written. P2/, Y2/ read only.

**Files (dq1/Z2/; md5 first 8).**

| file | md5 | role |
|---|---|---|
| scripts/z2_common.py | 21e934ba | Arb evaluator (m_X, R_X, k_η, k₀, FLINT loader) |
| scripts/z2_pilot.py | 50ec1cb3 | pilot: P2 cross-check, timings |
| scripts/z2_data.py | e376b553 | equality data on exact rational grids |
| scripts/z2_run_data.sh | 85a183f5 | two-worker runner (coarse ∥ centre→site2); extA/extB launched by hand, 2 workers |
| scripts/z2_zero_side.py | 9fe8ed41 | zero sums, residual, envelope Ψ/Ψ₀, Theorem E-iso profile, planted tests |
| scripts/z2_lin.py | 9feed0d7 | linearised stability (float) |
| out/z2_pilot.json | b619ca41 | pilot record |
| out/z2_data_{coarse,centre,site2,extA,extB}.json | 56c459d8, 397d14a7, 8cd704ee, a57a7d43, a4250494 | the equality data (6751 points) |
| out/z2_zero_side.json | 783cff60 | residuals, envelopes, consistency at every point |
| out/z2_eiso.json | 2bdeb1bc | the certified η*(t) profile (6749 cells, fine and coarse) |
| out/z2_planted.json | 2a5ddb0b | planted-alternative exclusions |
| out/z2_lin.json | 60fb747d | linearised stability (COMPUTED) |

**Compute.** Data 5000 CPU-s (1.39 CPU-h); pilot ≈ 20 s; zero-side three runs ≈ 75 s; z2_lin 5 s; sanity snippets ≈ 30 s.
**Total ≈ 1.42 CPU-h**, under the 4 CPU-h cap. Measured, not estimated (per-job `seconds` fields).
