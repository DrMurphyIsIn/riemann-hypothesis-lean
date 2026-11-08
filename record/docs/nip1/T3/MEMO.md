# NIP-1 T3: Proposition N3 (the zero-detector floor) and the certified DH floor. Not RH progress.

2026-11-04, nip1-scope, on the user's word ("proceed"); bb PASS REVIEW_NIP1_T3 48831a26, two wording fixes applied (pre-copies
MEMO_pre_fix_11cead5f.md, t3a_dh_floor_arb_pre_fix_3903b030.py; the script's computation is unchanged). Script t3a_dh_floor_arb.py (md5 3903b030637c76465b334720ae5e6a39) → t3a_dh_floor_arb.out (md5 d685dff45545c4d3c4bd3df1842ef4ba);
python-flint 0.6.0 (Arb), 300 bits, wall time 0.2 s, BLAS pinned to 1. Labels as in ../SCOPE.md.

## 1. Proposition N3 (PROVED)

**Setting.** H := L²((0,1], dx), χ := 1_{(0,1]}. For h ∈ H and Re s > 1/2 put ĥ(s) := ∫_0^1 h(x) x^{s−1} dx.

**Lemma N3.0 (the kernel bound).** For h ∈ H and σ = Re s > 1/2, the integral converges absolutely and
  |ĥ(s)| ≤ ‖h‖_H · (2σ − 1)^{−1/2}.
Proof: Cauchy–Schwarz with ∫_0^1 x^{2σ−2} dx = 1/(2σ − 1). Also s ↦ ĥ(s) is analytic on Re s > 1/2 (dominated convergence). ∎

**Proposition N3.** Let Φ ⊂ H be any family and ρ₀ a point with β₀ := Re ρ₀ > 1/2 such that ĝ(ρ₀) = 0 for every g ∈ Φ. Then for
every finite linear combination G of members of Φ,
  ‖χ − G‖_H ≥ √(2β₀ − 1) / |ρ₀|.
Proof. χ̂(s) = 1/s, so (χ − G)^(ρ₀) = 1/ρ₀ − 0; apply Lemma N3.0 to h = χ − G. ∎
Equivalently: dist(χ, span Φ) ≥ √(2β₀−1)/|ρ₀| > 0, so χ ∉ closure(span Φ). The bound is the reproducing-kernel bound
|⟨h, k_{ρ₀}⟩| ≤ ‖h‖‖k_{ρ₀}‖ with k_{ρ₀}(x) = x^{ρ̄₀−1}, ‖k_{ρ₀}‖² = 1/(2β₀−1); it is Manzur–Noor's (21) (CITED-READ 2610.03568 p. 5–6)
in the Mellin picture, and Burnol's "Hilbert space vectors perpendicular to B_λ" (CITED-READ math/0103058 §3–5) at one zero.

**Where the hypothesis ĝ(ρ₀) = 0 holds (the families).**
(ζ, Bagchi's family; Telperion's.) g_k(x) := {1/(kx)} − {1/x}/k, k ≥ 2, supported in (0,1] (for x > 1 both terms equal 1/(kx)).
  For 0 < σ < 1 Titchmarsh (2.1.5) (CITED-READ as quoted by Báez-Duarte math/0202141 p. 4: −ζ(s)/s = ∫_0^∞ x^{s−1}{1/x} dx) gives
  ĝ_k(s) = −(ζ(s)/s)(k^{−s} − k^{−1}); the left side is ∫_0^1 since supp g_k ⊂ (0,1]. Hence ĝ_k(ρ₀) = 0 at every zero ρ₀ of ζ with
  1/2 < Re ρ₀ < 1. (Zeros with Re ρ₀ ≥ 1 do not exist.) So for ζ: dist(χ, span{g_k}) ≥ sup_{ζ(ρ₀)=0, β₀>1/2} √(2β₀−1)/|ρ₀|, which is
  0 iff RH. The converse (RH ⇒ dist → 0) is Báez-Duarte 2003 / Bagchi 2006 Thm 7 (CITED-RECORD telperion README:258); not needed here.
(A general Dirichlet series F, the DH family.) Let F(s) = Σ a_n n^{−s} with bounded partial sums A(x) = Σ_{n≤x} a_n and F entire
  (c_F = 0), e.g. DH. Put g_k^F(x) := −A(1/(kx)) on (0,1], k ≥ 1; g_k^F ∈ L^∞ ⊂ H, supported in (0, 1/k]. For σ > 1,
  ĝ_k^F(s) = −Σ_n a_n ∫_0^{1/(kn)} x^{s−1} dx = −k^{−s} F(s)/s, and both sides are analytic on σ > 1/2 (Lemma N3.0; F entire), so
  the identity holds there and ĝ_k^F(ρ₀) = 0 at every zero ρ₀ of F with β₀ > 1/2. For ζ this family is g_k^ζ = −⌊1/(kx)⌋, whose
  1/x-part is not in H; Bagchi's correction removes it, which is why ζ needs c_F = 1 handled (the "{·}" instead of "−⌊·⌋").
  DH: a_n = c(n mod 5), c = [1, κ, −κ, −1, 0], κ = (√(10−2√5)−2)/(√5−1) (record convention, telperion arb_dh.py); Σ over a period
  is 0, so |A| ≤ 1 + κ + κ + 1 < 2.6: bounded. D is entire (a combination of L(s,χ), L(s,χ̄), χ odd mod 5; telperion arb_dh.py
  docstring, CITED-RECORD). So Prop N3 applies to DH's family with every off-line zero of D.

## 2. The certified DH floor (COMPUTED, Arb)
- κ enclosed from integer surds; D(s) = 5^{−s}[ζ(s,1/5) + κζ(s,2/5) − κζ(s,3/5) − ζ(s,4/5)] with acb_series Hurwitz zetas (derivative
  rigorous as the order-1 Taylor coefficient over a ball).
- Krawczyk operator on square boxes X = x₀ + Q, Q = [−r, r] + i[−r, r] (an acb ball is a box, not a disc), half-sides r = 10⁻⁸ … 10⁻⁴⁰
  around the Newton-refined point: K(X) ⊂ int X and D′(X) ∌ 0 at every r. With c := 1 − Y D′(X), K(X) ⊂ int X gives cQ ⊂ int Q, and
  the corner of Q gives |c| < 1 on the whole enclosure, so g(z) = z − Y D(z) is a contraction of the convex box into itself: D has
  EXACTLY ONE zero in X, it is SIMPLE (D′ ≠ 0 on X), and it lies in
    ρ₀ = 0.80851718245663738555335196060684412785067026830501657287757530091606114406919 ± 5.4·10⁻⁷⁸
       + i·85.69934848537759217192926770894172903798782942340757667362756774163076579637703 ± 3.6·10⁻⁷⁸.
  The D(ρ₀) enclosure contains 0 (radius 4.9·10⁻⁷⁷). β₀ > 1/2 certified: an off-line zero, the one KT4 cites as "0.8085 + 85.70i"
  (KT_INDEX.md:131; the 4-decimal values are its rounding).
- Floor: √(2β₀ − 1)/|ρ₀| = 0.0091655351876034154220275191135930498881959326077752371456799684039715449257190 ± 7.7·10⁻⁸⁰,
  certified in (0.00916, 0.00917). (The SCOPE's 0.0091652 was computed from the rounded 0.8085 + 85.70i; superseded.)
- Consequence: for DH, dist(χ, span{g_k^D}) ≥ 0.0091655 for EVERY finite combination, unconditionally. The NB-type criterion
  "χ ∈ closure" fails for DH through its zero, with an explicit floor; no step of the construction used or missed an Euler product.

## 3. The families closed by Prop N3, with the exact theorem and where RH enters

| Family | Space / positivity | The RH-equivalence (exact theorem, CITED-READ unless marked) | Where RH enters | Zero-detector step (Prop N3) | Closed at |
|---|---|---|---|---|---|
| Nyman–Beurling | B_λ ⊂ L²(0,∞) (or L²(0,1)), spanned by ρ(θ/x), λ ≤ θ ≤ 1; positivity = the L² norm | Nyman 1950, Beurling 1955: RH ⇔ χ ∈ ∪_λ closure B_λ (as quoted, Burnol math/0103058 Thm 1.1, p. 3) | Beurling's invariant-subspace theorem in H²(Re s > 1/2): the span is dense iff ζ(s)/s (pole-normalised) is OUTER, i.e. no zeros in Re s > 1/2; Burnol p. 3: "what is at work is the factorization of functions belonging to the Hardy space of a half-plane" | ĝ(ρ₀) ∝ ζ(ρ₀) = 0 for every dilate; floor √(2β₀−1)/|ρ₀| | KT39 (circular converse: the input is ζ's own zero set through the inner factor); the record's M1 §23.1 (NB = outerness = the global object's RH content) |
| Báez-Duarte (natural approximants) | B_nat = span{ρ_a : a ∈ ℕ} ⊂ L²(0,∞) | math/0202141 Thm 1.1: RH ⇔ χ ∈ closure B_nat; Cor. 3.1: RH ⇔ f_{ε,n} = Σ_{a≤n} μ(a)a^{−ε}ρ_a converges in H for all small ε > 0 | ⇒: Littlewood's theorem (Σ μ(a)a^{−s} → 1/ζ(s) for Re s > 1/2 under RH), via Balazard–Saias Lemma 2.1 (p. 3) and Lemma 2.2 (p. 3, unconditional Γ-ratio bound); ⇐: the NB theorem. The ONLY Euler-product input in the whole family is μ, and its use is Littlewood's theorem = a zero-free half-plane | same as NB | KT39; the Euler side is a QRH restatement, not a sign |
| Bagchi / Telperion family | g_k = {1/(kx)} − {1/x}/k in L²(0,1) | Bagchi 2006 Thm 2 / Thm 7 (CITED-RECORD telperion README:258): RH ⇔ d²_N → 0 | as NB (Hardy space H²(Re s > 1/2) of ∫_0^1 h x^{s−1}dx) | §1 above, explicit | KT39; finite rungs U₂..U₇ certified in the record are "finitely many" (KT63) |
| Noor's Hardy-space H²(𝔻) | N = span{h_k}, h_k = (1−z)^{−1} log((1+z+…+z^{k−1})/k) | Noor 2019 (as quoted, Manzur–Noor 2610.03568 (A)): RH ⇔ N dense in H²; Thm 5.1: RH ⇔ N̄ is T_τ-invariant | (D): k_s ∈ N^⊥ ⇔ ζ(s) = 0 for Re s > 1/2, from (C): ⟨h_k, k_s⟩ = −(ζ(s)/s)(k^{1−s} − 1). So N^⊥ is the span of the kernels at the off-line zeros: the zero set IS the input | (21): dist(T_τ h_k, N̄) ≥ \|ζ(ρ−iτ)\|\|k^{1−ρ+iτ}−1\|/(\|ρ\|‖k_ρ‖) > 0 at an off-line zero; our floor is the same bound with f = χ-analogue (the constant 1): dist(1, N̄) ≥ \|⟨1,k_ρ⟩\|/‖k_ρ‖ = (1/\|ρ\|)/‖k_ρ‖, ‖k_ρ‖² = \|ρ\|^{−2}(1 + Σ_{j≥1}\|(j+1)^{1−ρ̄} − j^{1−ρ̄}\|²) from (B) | KT39 |
| Burnol's Sonin spaces, co-Poisson | K_λ = L²((λ,∞)) ∩ F₊L²((λ,∞)); W_λ = closure of co-Poisson sums Σ α(t/n)/n; Z_λ = span of zero-evaluators Z^λ_{ρ,k} | math/0112254 Thm 6.14: K_λ = W′_λ ⊥ Z_λ (0 < λ < 1), K_λ = Z_λ (λ ≥ 1); Thm 6.20: Z_λ^⊥ = {ζ(s)s(s−1)β(s): β entire, type ≤ log(1/λ)}; math/0103058 Thm 1.3: lim inf D(λ)√log(1/λ) ≥ √(Σ m_ρ²/\|ρ\|²) | The structure is UNCONDITIONAL; Z_λ is spanned by evaluators at the zeros WHEREVER they are (Def. 6.13), so the Sonin picture is a zero-detector by definition; its RH content is NB (§5 of math/0112254, the Báez-Duarte–Balazard–Landreau–Saias theorem), and Burnol says so (math/0103058 p. 3, quoted in §1) | the evaluator Z^λ_{ρ,0} is ⊥ W_λ iff ρ is a zero (Thm 6.29/6.30 for L(s,χ); the ζ case p. 37): one zero gives dist(f, W′_λ) ≥ \|[f, Z^λ_{ρ,0}]\|/‖Z^λ_{ρ,0}‖ | KT5 (archimedean operator alone) + KT39 |
| Hankel–Stieltjes / Toeplitz minors / Laguerre–Pólya | moments m_n of R = F′/F, ξ(s) = F((s−½)²); Hankel H_N, H_N^{(1)} ≻ 0 | Min–Kang 2609.riemann-xi-pairing-hankel-stieltjes Thm 2.2: RH ⇔ Z(F) ⊂ (−∞,0); Thm 3.2: RH ⇔ R is a positive Stieltjes function; Thm 3.3: RH ⇔ H_N, H_N^{(1)} ≻ 0 for every N | (i)⇒(ii) uses the genus-0 Hadamard product (2.7) over the ZEROS, ν = Σ λ_k^{−1}δ_{1/λ_k}; (ii)⇒(i) the Stieltjes moment theorem plus the ODE y′ = Sy. The paper itself: "the step of proving those conditions non-circularly from the Riemann kernel remains open" (p. 1); the Euler product appears nowhere | an off-line zero u₀ ∉ (−∞,0) of F gives R a pole off the slit plane, so the Stieltjes representation fails and SOME finite minor is ≤ 0 (contrapositive of Thm 3.3); the order N at which DH fails is not computed here (optional) | KT39 + KT63 ("finitely many ⇒ none": §7.4 of the paper says so itself) |
| Suzuki's equalities (screw line) | H_W, K(Θ_ξ) | 2301.00421 Thm 1.2: RH ⇔ ‖P̂_{Dψ}‖² = π⟨ψ,ψ⟩_W ∀ψ; Cor. 1.1 | ⇒: Prop. 4.1 (orthonormal basis F_γ of K(Θ) under RH); ⇐: an off-line γ₀ makes ⟨ψ,ψ⟩_W negative for a test ψ concentrated at γ₀ (proof of Thm 4.2, p. 11–12) | the same test ψ is the detector, with detector value ⟨ψ,ψ⟩_W = −m_{γ₀} + O(ε) (a sign, not a distance floor) | KT39; Theorem N1 (SCOPE §2) |

Reading of the table. In every row the RH-equivalence is a statement about the zero set of ζ (or F) entering through an inner factor,
a Hadamard product, or a family of evaluators at the zeros; the only Euler-product input anywhere (Möbius, row 2) enters as a
zero-free half-plane. None of the rows produces a SIGN: each produces a norm, and Prop N3 shows the norm is bounded below by an
explicit function of one off-line zero. Run on DH, each row "breaks" exactly at DH's zero (certified: §2), not at the Euler-product
axiom; by CORE's closure rule (CORE.md:40–44) and KT39 ("if it does not visibly break there [at the axiom], it is wrong") they are not
mechanisms. This is the (C) class of SCOPE §0, now closed with a proved floor rather than by inspection.

## 4. Status
- Prop N3: PROVED (§1). The DH floor 0.0091655351876034… CERTIFIED (§2), together with the simple off-line zero itself.
- Families closed: Nyman–Beurling, Báez-Duarte, Bagchi/Telperion, Noor-H², Burnol, Hankel/Toeplitz/LP, Suzuki's equalities (§3),
  at KT39 (and KT63 for the finite-rung families). Hankel-minor failure order for DH: NOT computed (optional, low value).
- Not RH progress; nothing constrains a zero of ζ. bb to re-run t3a (0.2 s) and compare md5s.
