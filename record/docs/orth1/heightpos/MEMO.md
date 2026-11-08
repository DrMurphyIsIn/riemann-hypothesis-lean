# MEMO — ORTH-1 track heightpos: positivity of heights of NON-torsion objects as a sign source for R

Track heightpos, round ORTH-1, 2026-11-05. RULES.md 21e04f36, PLAN.md 653a920c bind. Pre-registration: PREREG.md 2afce905
(unchanged) + PREREG_AMEND.md (one script normalisation, no prediction changed). conjecture1_proved = False. Nothing here is
progress on RH. Labels per RULES: PROVED / CITED-READ / CITED-RECORD / COMPUTED / CERTIFIED / FROM MEMORY.

## 0. Verdict (first)

NO against KT-ORTH1 v1 (PLAN §3), at items 3, 4(N1 reading), 5 and 6, with one theorem-grade result and one decided test:

- Non-torsion objects escape the canonical-height mirror exactly as hoped (ĥ > 0, nothing cancels), but on the only
  geometry-fixed non-torsion family on the record's CM surface — the division points S_m = [m]^{-1}(P) of a non-torsion P, the
  torsion family T_m being the case P = O — the prime side that non-torsion produces is the ELLIPTIC DIVISIBILITY SEQUENCE of P,
  not ζ_K's. Theorem HP (§3, PROVED; test P1/P2 PASS, 55 pairs, 257 valuation cells, PREREG 2afce905): at every good prime the
  finite intersection of S_m and S_n is supported on p | B_{n−m}B_{n+m} and, for coprime labels, equals v_p(B_{n−m}) + v_p(B_{n+m});
  the Lubin–Tate torsion valuations that carry Λ_K(𝔞/𝔟) in lam Prop C survive only underneath EDS support. So torsion ⇔ dilation
  law (prime side a function of n/m, = Λ_K, mirrored) and non-torsion ⇔ translation law (prime side a function of n ± m, = the
  finite part of ĥ([n ± m]P), not mirrored): ζ_K content and non-vanishing height are mutually exclusive in this family
  (Corollary HP). The height Gram of the family is ⟨[m]P, [n]P⟩ = mn·ĥ(P) (rank 1, Lemma W: G-H mode (ii)); the finite part is
  ĥ_PARI(P)(m² + n²) − Λ(n−m) − Λ(n+m) with Λ(k) the archimedean + bad local heights of [k]P (no good prime, no ζ_K: item 3), the
  one arithmetic datum being ĥ(P), as lam D's was Ô². Landing: NOTHING (no zeros, no L-function). (bb H-1 rewording applied.)
- The other height-positivity theorems land as follows (§2): Kronecker/Lehmer/Dobrowolski on the INTEGRALITY sign source
  (ff1 L0-b, CORE's Gelfond–Schnirelman cap: Lemma D, PROVED identification); Mahler-measure identities and cyclotomic-unit
  heights on SPECIAL VALUES (Smyth/Boyd L-values at integers, Dirichlet's class number formula at s = 1; CITED); the Jessen
  function (Mahler measure of ζ's partial sums, Jessen–Tornehave) on the ZERO DENSITY OF THE PARTIAL SUMS, which concentrates at
  Re s = 1/2 for DH's partial sums too (Dubon 2026 Thm 2.5/Rem 7.2, CITED-READ; KT4 fails); Zhang's inequality and
  Bilu/Szpiro–Ullmo–Zhang on canonical (Haar / Arakelov / Berkovich) measures and the archimedean Dirichlet energy — the
  quadratic form in the test function that heights DO produce is archimedean in every term (SYNTHESIS note 2 (ii)).
- Obstructions (§4): a height representation ĥ(D_g) = W(g ∗ g̃) linear in g is state-type (N1 applies: exists iff window PSD), and
  the dilation representation that heights carry (ψ_𝔞, normalised) has pure point spectrum at the CM characters (cm Thm C), so
  its Bochner measure is never in 𝒦_L (Lemma W); the mirror is escaped but only by losing the Λ_K content (Theorem HP); Lemma H′ is
  not even reached (no dilation law); KT1: any non-torsion family whose Gram is −R is chosen to fit R, the geometry-fixed one
  giving EDS Grams. Early stop of PLAN §3 applies: the direction reduces to recorded closed obstructions (mirror ∪ Lemma W ∪ N1)
  plus one new theorem-grade fact (HP).
- Calibration: the construction has no test-function form and no object on DH / EP5 / W / W_T (F6 UNDEFINED, PREREG §3): KT-ORTH1
  item 5 cannot be met by it. Nothing is certified in the Arb sense (exact integer arithmetic in gp + python Fractions; no floats
  in any pass/fail). Cost ≈ 0.05 CPU-h.

## 1. Record and sources

Record read (CITED-RECORD): CORE.md v18.3 (closure rule (i)–(v); (Sign source over Z) with SQ-1/SQ-2; SYNTHESIS note 2);
KT_INDEX.md v.16 rows KT1, KT4, KT39, KT73, KT80–KT82; sq2/GATE_SQ2.md §2 (the canonical-height mirror, :23–30); sq2/lam/MEMO.md
§3.4 Props C–D (:174–227; the torsion-multisection finite part φ_K(min)·log N𝔭 on prime-power ratios, Lubin–Tate valuations
1/(q^{k−1}(q−1)); the gp resultant test on y² = x³ − x, :206–211); sq2/cm (Thm C: the graph kernel is four characters of K^×,
never |r|^{it}); sq1/GATE_SQ1.md (Lemma W: R has infinite rank on every window; Lemma H′); twoleg/W2/witt_surface.md:8, :164–165
(cyclotomic mirror = product formula); nip1/SCOPE.md:188–195 (state-type source, definition) and :245–262 (Theorem N1);
ff1/gates/gate0.md:85–95 (integrality sign L0-b; the three missing pieces). Height-theorem names (Mahler, Lehmer bound,
Dobrowolski, Bilu, Szpiro–Ullmo–Zhang, successive minima, Néron–Tate) do not occur in the record outside SQ-2's torsion use of
Faltings–Hriljac; the record's "Lehmer" is Lehmer PAIRS (KT45/KT57), a different object.

Read at source this session (CITED-READ):
- Smyth, "The Mahler measure of algebraic numbers: a survey", arXiv math/0701397 (pdftotext): §1 p. 2, Jensen's formula and
  Kronecker's theorem ("M(P) = 1 occurs only if ±P is a power of z times a cyclotomic polynomial"); §4.2 p. 10, Dobrowolski:
  "for any prime p the resultant of the minimal polynomials of α and of α^p is an integer multiple of p^d … nonzero for α not a
  root of unity, [so] at least p^d in modulus", giving M(α) > 1 + (1/1200)(log log d / log d)³ (eq. (11)).
- Chambert-Loir, "Heights and measures on analytic spaces", arXiv 1001.2517 (alphaXiv page text): §3.1.3 heights of points as
  Σ_v log‖s‖_v^{−1}(P); §3.1.4 Zhang's inequality e(L̄) ≥ (ĉ_1(L̄)^{n+1}|X)/((n+1)(c_1(L)^n|X)) (arithmetic Hilbert–Samuel;
  Autissier for admissible metrics on curves); §3.3.2–3.3.3 the Szpiro–Ullmo–Zhang / Yuan equidistribution of generic small points
  to c_1(L̄)^n_v, proved by applying Zhang's inequality to variations of the metric; §3.4.1 Faltings–Hriljac
  (ĉ_1(L̄)²|X) = −2ĥ_NT([L]) + Σ_v D(f_v), D(f_v) = ∫ f_v dd^c f_v the (non-positive) Dirichlet energy at EVERY place, equality
  (ĉ_1(L̄)² = 0) iff [L] torsion and all f_v constant.
- Dubon, "Zero-density concentration for Dirichlet polynomials", arXiv 2609.17875 (2026, preprint, unaudited): Prop 3.3 (Bohr–Jessen
  identity: the Jessen function J_{P_N}(σ) = lim (1/2T)∫log|P_N(σ+it)|dt equals the torus Mahler measure ∫_{T^d} log|F_{P_N}(σ,z)|dm,
  via Jessen–Tornehave [12, Thm 5, Thm 7] and Kronecker–Weyl); Prop 3.4 = Jessen–Tornehave [12, Thm 31]: (1/2π)J″ is the vertical
  zero-density measure; Prop 3.6: 0 ≤ J ≤ ½ log Σ|a_n|²n^{−2σ}; Thm 2.4/2.5: for ζ_N and for every fixed Dirichlet character
  (principal or not, Remark 7.2) J_N/log N → (½ − σ)^+ and J″_N/log N → δ_{1/2}; Remark 6.2 (Mora: real parts of zeros of ζ_N are
  dense in the strip). Standing on the record for PARI: gp 2.17.4 (ellxn, elldivpol, polresultant, ellheight).
- FROM MEMORY (never load-bearing): Smyth's m(1+x+y) = (3√3/4π)L(χ_{−3},2) = L′(χ_{−3},−1); Boyd 1998 and Deninger 1997
  (m(P) as L-values / Deligne periods); Montgomery 1983 (zeros of ζ_N with Re s > 1); Kühn / Bost–Mestre–Moret-Bailly
  (ω̄² on modular curves in terms of ζ′(−1)); Silverman AEC V.3.1 (formal-group height 1 ordinary, 2 supersingular; used only as
  INPUT to the P2 multiset, whose SUM does not depend on it, §3 Lemma N); the EDS valuation formula v_p(B_k) = v_p(B_{r_p}) +
  v_p(k/r_p); PARI's ellheight normalisation (twice Silverman's), consistent with the fit in §5.

## 2. Candidate table (task 1): each height-positivity theorem, the ζ-data family one can feed it, and where it lands

| # | Theorem (sign, object) | Derived from | ζ-data family attempted | Lands on | Label |
|---|---|---|---|---|---|
| K | Kronecker: h(α) ≥ 0, = 0 iff root of unity (𝔾_m) | product formula + Northcott | torsion (cyclotomic units' roots): h = 0 = W2's mirror; non-torsion ζ-data in 𝔾_m(ℚ̄): the primes p (h = log p, trivial) and the CYCLOTOMIC UNITS (non-torsion, built from torsion): their heights/regulators | special values: Dirichlet's class number formula, Π_χ L(1, χ) (regulator), Stark units L′(0, χ) | CITED-READ (Kronecker, Smyth §1); FROM MEMORY (CNF) |
| D | Lehmer-type lower bounds, Dobrowolski (11) | the integrality sign: Res(P_α, P_{α^p}) ∈ p^dℤ∖{0} ⇒ ≥ p^d | any non-torsion α; summing over p ≤ x gives d·θ(x) ≤ Σ_{p≤x}Σ_{i,j} log|α_i^p − α_j| | Chebyshev's direction with a trivial exponent (θ(x) ≪ d² M x²·…); in the reverse direction a height bound. Lemma D (§2.1): = ff1's L0-b, i.e. CORE's integrality clause (GS cap c ≤ 0.86441, Littlewood for fixed weights) | PROVED (identification); CITED-RECORD (cap) |
| M | Mahler measure m(P) ≥ 0, = 0 iff cyclotomic-type (Boyd–Lawton–Smyth); Boyd/Deninger m(P) = L-values | Jensen's formula + integrality of coefficients | the partial sums ζ_N(s): m(ζ_N at σ) = Jessen function J_N(σ) (Bohr–Jessen identity, CITED-READ); e.g. m(1 + x + y) = J_3(0) = L′(χ_{−3}, −1) | (a) special values (L-values at integers, s = 2 or −1); (b) J_N convex with J″_N = 2π·(zero density of ζ_N): the partial sums' zeros, which have Re s > 1 (Montgomery) and are dense in the strip (Mora), while the normalised density → δ_{1/2} for ζ_N AND for every L_N(s, χ) from the L² energy alone (Dubon Thm 2.5, Rem 7.2): the route does not reject DH (KT4) | CITED-READ (Dubon; Smyth); FROM MEMORY (Smyth's value) |
| Z | Zhang: e_1(L̄) ≥ h_{L̄}(X) ≥ (1/(n+1))Σ e_i; ĉ_1(L̄)^{n+1} ≥ 0 for semipositive L̄ | arithmetic Hilbert–Samuel (positivity of the height of the variety under a semipositive metric) | P¹_ℤ with FS (rank 1, rr Lemma 2.4); E/O_K canonical metrics (every λ-eigenclass intersection 0: cal C, cm B); modular curves ω̄² | special values (ω̄² on X_0(N) ∋ ζ′(−1)/ζ(−1), FROM MEMORY); or vanishing | CITED-READ (Chambert-Loir §3.1.4) |
| B | Bilu; Szpiro–Ullmo–Zhang; Yuan: Galois orbits of small points → c_1(L̄)^n_v (Haar on the torsion circle for 𝔾_m; Arakelov measure; Berkovich measure) | Zhang's inequality applied to L̄ + εf (variational principle); the second-order term is the Dirichlet energy Σ_v D(f_v) ≤ 0 | the only quadratic form in a test function f that heights produce: −Σ_v ∫ f_v dd^c f_v, a Laplacian energy at each place separately (archimedean: Arakelov–Green; p-adic: reduction-graph Laplacian) | place-by-place Bochner positivity, no cross-place remainder, zero-blind; for 𝔾_m the limit measure is W2's torsion circle; SYNTHESIS note 2 (ii) in the strongest form (every term archimedean/local) | CITED-READ (§3.3–3.4) |
| N | Néron–Tate: ĥ(P) > 0 for P non-torsion; Faltings–Hriljac D̂² = −2ĥ(D) + Σ_v D(f_v) | Weil height ≥ 0 (product formula) + Tate's limit + Northcott; Hodge index | the division-point family S_m = [m]^{−1}(P) on the record's CM surface (the non-torsion twin of lam's T_𝔞) | Theorem HP (§3): finite part = EDS of P (translation law in n ± m), Gram ĥ(P)(m² + n²); no Λ_K, no zeros; TESTED | PROVED + test PASS (§5) |

2.1 Lemma D (Dobrowolski is the integrality sign; PROVED). Let α be a non-torsion algebraic integer of degree d with conjugates
α_i. Smyth §4.2: for every prime p, N_p := |Π_{i,j}(α_i^p − α_j)| = |Res(P_α, P_{α^p})|·(const) is a non-zero integer divisible by p^d,
hence log N_p ≥ d log p. Summing over p ≤ x: d·θ(x) ≤ Σ_{p ≤ x} Σ_{i,j} log|α_i^p − α_j| ≤ d² Σ_{p≤x} (log 2 + (p + 1) log⁺ max|α_i|).
The ONLY arithmetic input is "a non-zero integer divisible by N has absolute value ≥ N", which is ff1 L0-b (gate0.md:85–86,
Bombieri–Stepanov minus Frobenius transcribed) and CORE's integrality-only clause; the primes enter with the Chebyshev weight
log p and no phases, the zeros never. Dobrowolski's own direction (archimedean auxiliary function ⇒ h(α) ≥ c(log log d/log d)³/d)
consumes the prime side as a constant and yields a height, not a zero statement. Hence a Dobrowolski-type sign source for R
is capped by CORE's core paragraph (ψ(x) ≥ cx for no c > 0.86441 one-variable; fixed-weight B(w) < 1 by Littlewood). ∎

2.2 Candidate M in detail (why Mahler measure cannot carry R). With x_p := p^{−σ−it}, ζ_N(σ + it) = F_N(σ, (x_p)) for the
multivariate polynomial F_N(σ, z) = Σ_{n≤N} n^{−σ} z^{v(n)} (Dubon Prop 3.1/3.3), so m(F_N(σ,·)) = J_N(σ) is a Mahler measure of
a ζ-indexed non-cyclotomic polynomial with integer coefficients at σ = 0 (e.g. N = 3: 1 + x + y, m = 0.3230…, Smyth), positive by
Boyd–Lawton–Smyth. Its positivity is in ONE real variable σ, and its only "zero" content is J″_N = 2π × the vertical density of
zeros of ζ_N (Jessen–Tornehave Thm 31): the wrong object (ζ_N has zeros with Re s > 1 for large N, Montgomery; dense real
parts, Mora), and the only asymptotic statement, J_N/log N → (½ − σ)^+, follows from Σ|a_n|² n^{−2σ} alone and holds for every
L_N(s, χ) (Dubon Thm 2.5, Rem 7.2), so it assigns "1/2" to DH's partial sums too: KT4 fails, and the "corner at 1/2" is the L²
energy, not the Euler product (SYNTHESIS note 2 (i): the full-torus Mahler measure of the Euler product Π_p(1 − p^{−σ}x_p)^{−1} is
Σ_p m(1 − p^{−σ}x_p) = 0 for σ > 0, multiplicativity trivialises it). For a Weil form one needs Σ_ρ ĝ(ρ) for a two-parameter
family of test functions; Jensen gives only Σ_ρ (σ − Re ρ)^+-type weights averaged in Im ρ. The Mahler-measure identities (Boyd,
Deninger: m(P) = regulator / Deligne period = L-value at an integer) land at s ∈ {2, 3, −1, 0}, as the track brief anticipated.
This route belongs to the convex track's Jensen-function programme; here it is recorded as closed for heightpos.

## 3. The non-torsion division-point family: Theorem HP (PROVED)

Setting. E/ℚ an elliptic curve with Weierstrass model smooth over ℤ_(p) (p good), P ∈ E(ℚ) non-torsion with x(P), y(P) ∈ ℤ, so
that P̄ ≠ Ō at every p. For m ≥ 1 let S_m := {Q ∈ E(ℚ̄) : [m]Q = P} (m² points) and Ψ_m(x) := Π_{Q∈S_m}(x − x(Q)). Ψ_m is monic
in ℤ[x] (Ψ_m = A_m − x(P)·ψ_m² with x([m]Q) = A_m(x(Q))/ψ_m(x(Q))², A_m monic integral; asserted in the run: degree m², integral,
squarefree). Let B_k ≥ 1 be defined by x([k]P) = A/B_k² in lowest terms (the EDS of P), and R(m, n) := Res(Ψ_m, Ψ_n) =
Π_{Q∈S_m, Q′∈S_n}(x(Q) − x(Q′)) ∈ ℤ. Fix an embedding ℚ̄ ↪ ℚ̄_p and the valuation v with v(p) = 1; Ê := the formal group =
kernel of reduction, t(R) := −x(R)/y(R) its parameter, so v(t([k]P)) = v_p(B_k) when p | B_k.

Lemma C (coincidence). For Q ∈ S_m, Q′ ∈ S_n (m ≠ n): v(x(Q) − x(Q′)) > 0 only if Q̄ = ±Q̄′, i.e. R_ε := Q − εQ′ ∈ Ê for some
ε ∈ {±1}; then [mn]R_ε = [n]P − ε[m]P = [n − εm]P, so [n − εm]P ∈ Ê, i.e. p | B_{|n−εm|}.
Proof. x(Q), x(Q′) are algebraic integers (roots of monic integral polynomials), so Q̄, Q̄′ are affine points of the smooth
reduction; equal x̄ forces Q̄′ = ±Q̄ on a Weierstrass cubic. Ê is a subgroup and [mn] maps it to itself. Since P is non-torsion,
[n − εm]P ≠ O, and a point of E(ℚ) lies in Ê iff p divides the denominator of its x-coordinate. ∎

Theorem HP. (i) (support) For every good p: v_p(R(m, n)) > 0 ⟹ p | B_{n−m}·B_{n+m}. (ii) (exact valuation) If gcd(m, n) = 1 and
p is an odd good prime, then v_p(R(m, n)) = v_p(B_{n−m}) + v_p(B_{n+m}), with the convention v_p(B_k) = 0 if p ∤ B_k. (The
version proved below assumes P̄ ∉ E[2], i.e. p ∤ y(P); bb's S1 removes it: at a 2-torsion reduction both Q ∓ Q′ lie in Ê and
x(T + r) − e = (e − e′)(e − e″)/(x(r) − e) is a unit factor at odd good p, so v(x(Q) − x(Q′)) = v(t(Q − Q′)) + v(t(Q + Q′)) and
the ε-sum is unchanged; bb REVIEW_ORTH1_HEIGHTPOS 7841948d; all 20 p = 3 cells of the run are equalities.) (ii′) (non-coprime
pairs; bb's S2, PROVED by bb, checked exactly on all 9 non-coprime pairs of the run, same review) With d = gcd(m, n):
v_p(R(m, n)) = d²·[v_p(B_{(n−m)/d}) + v_p(B_{(n+m)/d})] for odd good p — the difference map hits one coset of E[lcm(m, n)] with
fibres of size d², and [lcm](Q − εQ′) = [(n − εm)/d]P; e.g. (3, 9): 9·ln(B^g_2 B^g_4) = 119.13 = ln R^g (out/gram_growth.txt).
(iii) (torsion limit) For P = O (the torsion family T_m) the same count gives lam Prop C: the solutions of [mn]R = O in Ê are
Ê[p^a], a = v_p(mn), with the Lubin–Tate valuations 1/(q^{j−1}(q−1)), supported exactly on prime-power label ratios.
Proof. (i) is Lemma C summed over pairs: v_p(R) = Σ_{Q,Q′} v(x(Q) − x(Q′)) (the product is an integer, so its p-adic valuation is
the sum of the v's of its factors in ℚ̄_p). (ii) Fix ε. The map (Q, Q′) ↦ R = Q − εQ′ from S_m × S_n to {R : [mn]R = [n−εm]P} is a
bijection when gcd(m, n) = 1 (given R, Q = Q_0 + T with T ∈ E[m] and the condition [n](Q − R) = εP is an equation [n]T = C_R in
E[m], uniquely solvable since [n] is an automorphism of E[m]); the two signs give disjoint pairs because Q̄ ∈ E[2] would force
P̄ = [m]Q̄ ∈ E[2]. For a pair with R ∈ Ê ∖ {O}: ȳ(Q̄) ≠ 0 (same reason), so x − x(Q) is a local parameter of the smooth model
at Q̄ and translation by −R is an automorphism of the formal completion; hence x(Q − R) − x(Q) = u(t(R)) with u ∈ O[[T]],
u(0) = 0, u′(0) = 2y(Q)·(unit) a unit, and v(x(Q) − x(Q′)) = v(t(R)). Therefore v_p(R(m,n)) = Σ_ε Σ_{R∈Ê, [mn]R = S_ε} v(t(R)),
S_ε := [n − εm]P, the inner sum empty unless S_ε ∈ Ê. Lemma N: for S ∈ Ê∖{O} and any integer N ≥ 1, Σ_{R∈Ê, [N]R = S} v(t(R)) =
v(t(S)). Indeed [N](T) − t(S) ∈ O[[T]] has Weierstrass degree p^{h·v_p(N)} (the solutions in the open disc are the roots of
its distinguished polynomial, by Weierstrass preparation), and the sum of the valuations of the roots of a distinguished
polynomial is the valuation of its constant term, which is v(t(S)) (the unit factor does not change it). Hence the inner sum is
v(t(S_ε)) = v_p(B_{|n−εm|}). ∎ (The pre-registered form of (ii) used the explicit Newton-polygon multiset V(a, b) of PREREG §2;
Lemma N says Σ V(a, b) = b, so the two forms agree, and the test as run checked the multiset form.)
(iii) With S = O the solutions are the torsion points Ê[p^a] and their valuations are the Lubin–Tate ones (lam Prop C's Newton
polygon), which is lam's count; the ratio condition arises because [mn]R = O ∈ Ê needs no condition on P, while the pairing
of T_m and T_n at p needs Q − εQ′ ∈ E[p^∞] ∩ (…) i.e. m/n a p-power (lam's argument). ∎

Corollary HP (mirror–content exclusivity in the family). In the division-point family of a point P, the Λ_K-carrying
coincidences are those with [n − εm]P ∈ Ê AND p | mn (solutions R = R_0 + T, T ∈ Ê[p^a], on top of a principal solution of
valuation v(t(S_ε)) − a-type); they are therefore gated by the EDS condition p | B_{n±m}, and their total contribution to v_p(R) is
still just v_p(B_{n±m}) (Lemma N). The prime side of the family is Σ_p log p·(v_p(B_{n−m}) + v_p(B_{n+m})) = λ_fin([n−m]P) +
λ_fin([n+m]P), the FINITE PART OF THE CANONICAL HEIGHT of the points [n ± m]P: a function of the label SUM and DIFFERENCE (a
translation law), never of the ratio (a dilation law), and its global size is ĥ_Sil([n−m]P) + ĥ_Sil([n+m]P) − Λ(n−m) − Λ(n+m) =
ĥ_PARI(P)(m² + n²) − Λ(n−m) − Λ(n+m), where ĥ_Sil is Silverman's canonical height, ĥ_PARI = 2ĥ_Sil is PARI's (ellheight; the
number 1.8995 of §5), and Λ(k) := λ_∞([k]P) + λ_2([k]P) + λ_5([k]P) (bb H-1). For P = O every B_k is ∞, the gate is always open, and the prime side collapses to the dilation law
Λ_K(𝔞/𝔟) which the Hodge index theorem then mirrors (lam D). So: a family carries ζ_K's prime side iff its height is zero iff the
mirror cancels it. The non-torsion family escapes the mirror by having nothing of ζ_K's to mirror.

What the family's "form" is (reworded per bb H-1). Two forms must be kept apart.
(a) The HEIGHT form, which is the positivity class H uses: since Σ_{Q∈S_m} Q = [m]P (Σ E[m] = O), the Néron–Tate Gram of the
family is ⟨[m]P, [n]P⟩ = mn·ĥ(P), of rank 1 by bilinearity (PROVED); it is the Arakelov total by Faltings–Hriljac. Lemma W
(infinite rank of R on every window) applies to THIS form: G-H failure mode (ii).
(b) The FINITE part F(m, n) = ln B^g_{n−m} + ln B^g_{n+m} (exact for coprime pairs, §5) = ĥ_PARI(P)(m² + n²) − Λ(n−m) − Λ(n+m).
The remainder Λ is NOT bounded: λ_∞([k]P) → +∞ along the k with [k]P → O in E(ℝ), bounded below and O(log k) above only through
lower bounds for linear forms in elliptic logarithms (David; FROM MEMORY); on the 46 coprime pairs of the run the remainder
ĥ_PARI(m² + n²) − F ranges over 1.64–10.88 (out/gram_growth.txt). As a kernel on labels −Λ(n−m) − Λ(n+m) is Toeplitz-plus-Hankel
and generically of INFINITE rank (a Hankel kernel c(n+m) has finite rank iff c is an exponential polynomial, Kronecker, FROM
MEMORY; an unbounded o(k) sequence is none). So Lemma W is NOT the reason the finite part fails; it fails item 3: its beyond-rank-2
content is the archimedean and bad-prime (2, 5) local heights of [n ± m]P — no good prime, no Λ_K, no |r|^{it}, no zeros of ζ_K at
any level (the non-torsion analogue of cm Theorem C). The torsion towers were closed by rank (ltower O, rank ≤ 2); this family is
closed by content.

## 4. Obstruction check (task 2; PLAN §2)

- N1 (state-type). A non-torsion height positivity is a positive definite Hermitian form ĥ on E(K̄) ⊗ ℝ (infinite-dimensional).
  Any candidate "R(g ∗ g̃) = ĥ(D_g)" with g ↦ D_g linear is a state-type source in nip1's sense (𝒜 = End(E(K̄)⊗ℝ), φ = the ĥ-pairing,
  π(g) = multiplication by the dilation action), so by Theorem N1(a) it exists on a window iff the window form is PSD — a collapse
  (KT1) — and by N1(c)(ii) its content is the Bochner measure of the dilation representation. On a CM curve the only
  geometry-fixed dilation action is ψ_𝔞 = [α] for 𝔞 = (α), and N𝔞^{−1/2}[α] is an isometry of ĥ with pure point spectrum at α/|α|:
  the Bochner measure is a finite sum of point masses at the CM characters' infinity types (cm Theorem C's "four characters of
  K^×, never |r|^{it}", here for heights), hence never a Krein extension of ζ_K's window form (Lemma W: infinite rank). The
  "non-invariance" lever of M1 escape (2) is not available: ĥ is invariant under the whole dilation action by construction.
  Verdict: the state reading is closed by N1 + Lemma W; the only non-state content a height could have is a DERIVED identity
  between a geometric Gram and −R, which §3 computes and which is EDS, not R.
- The canonical-height mirror (SQ-2). Escaped, by Theorem HP, in the only way possible: the prime side that was mirrored is gone.
  Differences of non-torsion points do not fall back into torsion (Q − εQ′ ∈ [mn]^{−1}([n ∓ m]P), non-torsion in general); what
  falls back is the Λ_K STRUCTURE, which lives only on the torsion coincidences (Lemma C: these need [n ∓ m]P ∈ Ê, and are then
  invisible in the valuation sum by Lemma N).
- Lemma W. Applies to the height form: the Néron–Tate Gram ⟨[m]P, [n]P⟩ = mn·ĥ(P) has rank 1 (§3(a)); a tower in P (e.g. P, 2P, …
  or a basis of E(K̄)⊗ℝ) adds rank, but as a sum of Néron–Tate inner products of CHOSEN points — the choice is KT1. The finite
  part's infinite-rank remainder is closed by item 3 (archimedean and bad local heights only), not by Lemma W (§3(b); bb H-1).
- Lemma H / H′. Not reached: the family has no dilation law to be incompatible with the Hecke algebra; it has a translation law.
- KT1 / KT39 / KT73. KT1: the only non-torsion families with a geometric reason are the division-point families (λ-compatible,
  P = O ↦ lam's T_𝔞); their Gram is derived (§3) and is not −R. A family of points P_g with ĥ(P_g) = R(g∗g̃) would be the
  Bost–Charles "isometric g ↦ D_g" of ESC-1 (exists iff RH for pseudoconcave Ṽ; posited). KT39: no converse route is used. KT73:
  item 1 (ζ-specific step) fails — there is none; item 3: no phases, no precision, no AH question arises because no zero
  information is produced. SYNTHESIS note 2: the height's sign avoids (i) (not a power of a linear form) and (ii) (it survives the
  archimedean place, ĥ > 0), and loses in a third way: (iii′) the prime side it derives is the construction's own (the EDS primes
  p | B_k, i.e. the primes where [k]P reduces to O), not the Euler product's. Proposed as a note for CORE's SYNTHESIS note 2 (not
  an edit; the lead decides): "(iii′) a height-type construction with non-zero canonical height derives a prime side, but it is the
  finite part of its own height (EDS primes), the Euler-product prime side appearing only on torsion, where it is mirrored
  (orth1/heightpos Theorem HP)".
- (Precision), (Phase), (Reach), AH, Two scales, Deuring–Heilbronn: not reached (no window form, no large-value estimate, no zero
  located, no statistic). Integrality (Lemma D) is capped by CORE's core paragraph.

## 5. The test (PREREG.md 2afce905; PREREG_AMEND.md; scripts/, out/)

Objects: E: y² = x³ − 25x (CM by ℤ[i], bad primes 2, 5), P = (−4, 6), ĥ_PARI(P) = 1.89948217… (COMPUTED), labels
L = {1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13}; Ψ_m from PARI ellxn (convention checked: x([m]Q) = A_m/B_m with A_m monic, B_m = ψ_m²,
out of scripts/ellxn_convention.gp); torsion control: integral primitive division polynomials for {3, 7, 9, 11, 21}. Runs:
scripts/resultants.gp → out/resultants.txt (55 pairs; valuations at p ≤ 200, the gcd-remainder test, log₁₀|R|);
scripts/torsion_control_int.gp → out/torsion_control_int.txt (10 pairs, factored parts prime to 10);
scripts/check_predictions.py → out/check_predictions.txt (exact Fractions; no floating point in any pass/fail);
scripts/gram_growth.py → out/gram_growth.txt (COMPUTED illustration, not pre-registered). Wall time < 2 min, single gp process.

Results (all COMPUTED in exact integer/rational arithmetic; none Arb-certified — nothing here is a real-number inequality):
- P1 (support): PASS on all 55 pairs — the good part of R(m, n) divides a power of B_{n−m}B_{n+m} (remainder 1 after iterated gcd
  division), and every listed good prime p ≤ 200 with v_p(R) > 0 divides B_{n−m}B_{n+m}. No ζ_K-type support (a prime-power label
  ratio with v_p > 0 and p ∤ B_{n±m}) occurred; prediction (B) of PREREG §0, not (A).
- P2 (exact valuations, coprime pairs, good p ≠ 3, p ≤ 200): PASS on all 237 cells with (observed, predicted) ≠ (0, 0); at p = 3
  the inequality form: PASS on 20 cells, all of them equalities (bb S1: the p = 3 hypothesis was unnecessary). bb's independent
  recursion (no ellxn) confirms R^g = B^g_{n−m}B^g_{n+m} as an integer identity on all 46 coprime pairs at every good prime, and the
  d² formula (ii′) on all 9 non-coprime pairs (REVIEW_ORTH1_HEIGHTPOS 7841948d). Examples: (1, 13) at 3, 7, 11, 23, 31, 37, 41, 61, 71, 83, 191, 197 — all equal to
  v_p(B_12) + v_p(B_14); (2, 13) at 13 (a = 1, b = v_13(B_15) = 1, Σ V(1, 1) = 13·(1/13) = 1 = observed); (7, 13) at 7 and 13.
- T1 (torsion control = lam Prop C on a new curve): PASS on all 10 pairs on the integral polynomials — parts prime to 10 are
  3^4 for (3, 9), 7^4 for (3, 21), 3^24 for (7, 21), and 1 for the other seven, exactly φ_K((m_min))/2 at the inert ratio prime
  (lam's conversion ½·½, log N𝔭 = 2 log p) and nothing elsewhere. The first run reported T1 FAIL because the script had divided the
  division polynomials by their leading coefficients (non-integral; PREREG_AMEND.md); the integral re-run is the verdict of
  record and reproduces lam's pattern bit for bit.
- Not pre-registered (COMPUTED, out/gram_growth.txt): for EVERY coprime pair the good part of R(m, n) equals
  B^g_{n−m}·B^g_{n+m} exactly (difference of logs 0.00 to two decimals; for m = 1, R(1, n) = B_{n−1}B_{n+1} exactly including
  the bad primes, which is the classical identity Ψ_n(x_P) = −ψ_{n−1}(P)ψ_{n+1}(P)); for non-coprime pairs the good part is
  strictly smaller, by bb's (ii′): e.g. (3, 9): ln R^g = 119.13 = 9·ln(B^g_2 B^g_4), vs ln B^g_6 + ln B^g_{12} = 165.13.
  The ratio ln R^g / (ĥ_PARI(P)(m² + n²)) rises to 0.98–0.995 at the largest labels (deficit = Λ(n−m) + Λ(n+m), the archimedean
  and bad local heights, 1.64–10.88 on the coprime pairs): F = ĥ_PARI(P)(m² + n²) − Λ(n−m) − Λ(n+m), as §3(b) says.
- Calibration clauses (PREREG §3): DH, EP5/ℚ(√−5), W, W_T — UNDEFINED (F6) for the construction (no curve, no multisections, no
  test-function form); recorded as a failure of KT-ORTH1 item 5 for it. For candidate M the clause IS defined and fails at KT4 by
  Dubon Thm 2.5 (CITED-READ), no run needed.

## 6. Verdict against KT-ORTH1 v1 (PLAN §3), item by item

0. Statement exact: yes (§3: objects S_m, the quantity R(m, n), the form F(m, n), its relation to R: none).
1. Labels: Theorem HP PROVED here (unaudited); Lemma D PROVED; Smyth, Chambert-Loir, Dubon CITED-READ; lam/cm/W2/N1/ff1
   CITED-RECORD; Kühn, Smyth's constant, Silverman's height theorem FROM MEMORY and not load-bearing (Lemma N removes the
   dependence of the tested sum on the formal-group height).
2. Derived sign: YES — ĥ(P) > 0 is a theorem about the construction and survives the archimedean place. This is the one item the
   heightpos direction genuinely satisfies, and it is why the track was worth running.
3. ζ content: NO. The derived form carries no L-function (Theorem HP, Corollary HP; test P1/P2); the ζ_K content of the record's
   family is exactly its torsion (mirrored) part. The other candidates give special values (K, M, Z) or the wrong zeros (M).
4. Orthogonality: escapes the mirror (by losing the content) and Lemma H (no dilation law); does NOT escape N1 in state form
   nor Lemma W (height form rank 1; chosen points = KT1); the finite part's remainder fails item 3, not Lemma W (bb H-1).
5. Calibration: cannot be run (F6 undefined on every zoo object): fails.
6. No collapse: the geometry-fixed family does not collapse (its Gram is honestly derived and honestly not R); a family fitted to
   R is KT1.
7. bb / governance: nothing leaves the directory; review requested in the report.
Gate default NO stands. Early stop (PLAN §3): the direction reduces to recorded closed obstructions — the mirror (for the ζ_K
content), Lemma W + KT1 (for any non-torsion family with content), N1 (for the state reading) — with the reduction made precise
by Theorem HP: in the division-point families, ζ_K content ⇔ torsion ⇔ mirror.

## 6a. The lead's gate G-H (PREREG_LEAD.md 9a4f898a, found in the directory after PREREG.md was written; answered, not amended)

G-H asks whether some construction in class H gives a quadratic form of INFINITE rank, not read off R, whose content is ζ's
Weil form. Answer: NO; every candidate falls into one of the gate's three failure modes, with the mode decided per row:
- (i) height FUNCTION, no quadratic form: K (Kronecker; h on 𝔾_m is a norm, h(α^n) = |n|h(α)), D (Dobrowolski: Lemma D, the sign
  is integrality, capped), M (the Jessen function is one-parameter in σ; its second derivative is a measure on ℝ, not a form on
  test functions; its zero content is ζ_N's, and it does not reject DH).
- (ii) finite-rank lattice form (Lemma W): N — the family's HEIGHT form ⟨[m]P, [n]P⟩ = mn·ĥ(P) has rank 1 (§3(a), PROVED); its
  finite part F = ĥ_PARI(m² + n²) − Λ(n−m) − Λ(n+m) is generically of infinite rank but fails at item 3 (the remainder is the
  archimedean and bad local heights of [n ± m]P; Theorem HP, test PASS); any infinite-rank Néron–Tate Gram is on CHOSEN points of
  E(K̄)⊗ℝ (KT1) and carries, as a dilation representation, pure point spectrum at the CM characters (N1 + cm C reading, §4).
- (iii) special values / a Hecke character's form only: K (regulators, L(1, χ)), M (Boyd/Deninger L-values at integers), Z
  (ω̄² on modular curves; canonical-metric vanishing on E/O_K).
- The one infinite-rank quadratic form in a test function that heights DO produce — the Dirichlet energy Σ_v ∫ f_v dd^c f_v of
  the Faltings–Hriljac / SUZ variational principle (row B) — is a sum of place-wise local Laplacian energies: not read off R, but
  with no cross-place remainder and no zero content (item 3 fails; SYNTHESIS note 2 (ii) in its strongest form). It is the only
  row that is infinite-rank and not read off R, and it fails G-H at "content is ζ's Weil form".
Scope of the claim (PREREG_AMEND.md §2, after bb's note): only sub-class H-N (the division-point family) had its hypotheses
pre-registered before the proof and the run; the readings of rows K, D, M, Z, B were made before their hypotheses were written and
by bb's rule close nothing on their own. Early stop (a) of G-H is therefore claimed for H-N only, subject to bb's check (item 7);
the other rows are a labelled literature reading for the lead to accept as such or to have re-read against the now-written
hypotheses.

## 7. Honest limits, open points, cost

- Theorem HP is proved for the ℤ-label division-point family on a CM curve with P integral and p good; the ideal-label family
  ψ_𝔞^{−1}(P) over O_K and curves of Shimura type over H (h_K > 1) are not computed, but Lemma C/N are label-agnostic and the
  argument transposes verbatim (the coincidence condition becomes [𝔟 − ε𝔞]-type: ψ_𝔞ψ_𝔟(Q − εQ′) = (ψ_𝔟 − εψ_𝔞)P ∈ Ê). Not
  tested on ℚ(√−5) (F6 undefined for the construction; sq2 S4 already covers the EP5 design question).
- Non-coprime pairs: closed by bb's (ii′) (d² formula, PROVED by bb, checked 9/9; credited to bb's review 7841948d), no longer open.
- The archimedean part of the family's pairing (Arakelov–Green values at the division points) was not computed; by Faltings–Hriljac
  it is ĥ_Sil-controlled in total (⟨[m]P,[n]P⟩ = mn·ĥ(P)) but its local values Λ(k) are unbounded (bounded below, O(log k) above by
  David, FROM MEMORY); it does not affect the content verdict (it carries no primes).
- Candidates Z and B are closed by reading (CITED-READ, Chambert-Loir) and by the record (cal C, cm B, rr 2.4, W2), not by a new
  computation; the Mahler route (M) by Dubon's theorem, which is a 2026 preprint (unaudited) — its use here is only the
  observation that its hypotheses are L²-energy conditions satisfied by DH's coefficients, which can be checked from its Thm 2.2
  statement independently of the proof.
- Nothing is Arb-CERTIFIED: every decided statement is an identity between integers (resultants, valuations) computed exactly in
  gp and checked with python Fractions; the only real numbers (ĥ(P), the ln-ratios) are COMPUTED illustrations.
- Cost: ≈ 0.05 CPU-h (gp < 2 min; python seconds). Two gp processes briefly sat idle at the REPL (gp enters interactive mode after
  a script unless stdin is closed; fixed with `< /dev/null`); both have since exited (harness-terminated, exit 144). No process
  of this track remains.

Files: PREREG.md (2afce905), PREREG_AMEND.md, scripts/{probe_curve.gp, ellxn_convention.gp, resultants.gp, torsion_control_int.gp,
check_predictions.py, gram_growth.py}, out/{resultants.txt, torsion_control_int.txt, check_predictions.txt, gram_growth.txt, DONE}.
