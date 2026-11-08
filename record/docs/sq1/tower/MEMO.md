# SQ-1 track tower: towers of genuine arithmetic surfaces X_N and the Weil form (memo v1, 2026-11-05)

conjecture1_proved = False. Nothing here is progress on RH. RULES.md 22f84669 and PLAN.md 1dad7f4f bind; KT-SQ1 v1 is a
DRAFT (PLAN §3), so no gate verdict is claimed below, only a verdict "against KT-SQ1 v1 as drafted". Labels per RULES.md.
PREREG.md (md5 in §7) was written before any computation and is unchanged.

## 0. Summary (verdict first)

- The question was whether a tower of GENUINE arithmetic surfaces X_N (finite genus, so next1104/he Theorem T holds at
  every level) carries horizontal configurations whose Arakelov Gram, suitably normalised, converges to Weil's form R on
  windows. For the only tower with a derived prime side AND a positive-genus compact part, the modular tower X_0(N) with
  Hecke-generated configurations, the answer is NO by a three-line theorem (Lemma H, §2, PROVED): the Hecke algebra forces
  the relation G(2,4) = G(1,8) + G(1,2) on every Arakelov Gram of Hecke translates (unitary normalisation), while Weil's
  dilation structure has R(2,4) = R(1,2) and R(1,8) = (log 2)/√8 ≠ 0. Hence for every level N (N squarefree: PROVED; general odd N: CITED-pending,
  Menares Cor 3.8 unread), every class x̂, every SPECTRAL weighting and global normalisation c_N (label scalings other than
  the canonical m^{−1/2}, σ(m)^{−1/2} are excluded by K1 as fits to R, not by the lemma), the window error on {1,2,4,8} is
  ≥ (log 2)/(3√8) = 0.0817
  (CERTIFIED: Arb ball). No limit theorem of the required shape can hold. This is a proved negative for the
  Hecke-translate family, not a numerical one; the numerics (§4) only illustrate it (N up to 2003, exact integer traces).
- Where ζ's zeros enter a congruence surface is now named exactly (§1.2, CITED-READ): only in the scattering function
  φ_{0∞}(s) = √π Γ(s−½)/Γ(s) · N^{−s} ζ(2s−1)/ζ(2s) · Π_{p|N}(p^{2s}−p)/(p^{2s}−1), as poles at s = ρ/2 (Re s = ¼) and zeros
  at s = (1+ρ)/2 (Re s = ¾), i.e. in the CONTINUOUS spectrum, off the unitary axis Re s = ½ where |φ| = 1. Every Arakelov
  intersection number on X_0(N) evaluates φ only at s = 1 (scattering constants), the Selberg zeta at s = 1, Kronecker
  limit functions, local densities and log p. The precise statement (THEOREM, Lemma H′ §8.2 and §9): within KT-SQ1 v2.1's
  admissible normalisations (c_N > 0, pole-plane subtractions P_N ∈ Sym²(ℍ), the canonical label scalings m^{−1/2} or
  σ(m)^{−1/2}, any spectral weights) no sequence of level pairings of Hecke-translate type converges to −R even pointwise,
  for the prime-comb target and for the smeared harness target (s = 0.04) alike. OBSERVATION (supporting, not load-bearing):
  the compact part is the Hecke module J_0(N) ⊗ R, whose Gram is a Hecke Gram (Lemma H's structure) with N → ∞ limit the
  LOCAL Plancherel form L(m,n) = Σ_{d|(m,n), mn/d² = □} d/√(mn) (PREREG P1: N·max|G_N − L| ≤ 292 on the window for all
  tested N ≥ 200, exact + Arb). This is the record's KT75 ("unitary axis = Euler edge") in Arakelov form.
- The Habiro truncation tower (P¹_Z with the cyclotomic curves C_d, d | N) is the ONLY candidate with Weil's dilation
  structure (C_a · C_{ap^k} depends on the ratio p^k), which is why it is the record's one (α)+(β) instance; its failure is
  archimedean (twoleg/W2 §4–5, COMPUTED) and belongs to track habiro. Lemma H does not apply to it.
- Fermat curves and cyclotomic covers of P¹ supply no pairing content at all: their horizontal divisors are cusps, which
  are pairwise disjoint and torsion in the Jacobian (Rohrlich; Curilla–Kühn Prop 4.1, 6.2(i), CITED-READ), so the
  degree-0 Gram vanishes identically (Faltings–Hriljac), and ω² carries only log p, log |Δ| and constants.
- Against KT-SQ1 v1 (§6): the modular tower meets 0, 1, 3, 5 and has (γ)'s finite part DEFINED from Euler-product data
  (ideal lengths, local densities: Gross–Zagier, He–Zhu), but item 4's required THEOREM "relation to R" is false (Lemma H),
  and item 6 fails because the Gram takes no world as input (UNDEFINED on DH and on W: PREREG P4 confirmed, distances
  0.81 / 1.44 / 0.81 for ζ / DH / W at N = 2003, none tending to 0). Verdict: NO (closed at item 4 by a proved negative for
  Hecke-generated configurations; CM-discriminant configurations are not Hecke-generated and remain OPEN with no
  mechanism, §5).

## 1. Candidates at source (step 1)

### 1.1 Record check (CITED-RECORD)
- M1 §27 (dq1/M1/memo_pre_bb30_fd36a48c.md:939–981, bb REVIEW_M1_S27): Lemma 27.1, any σ-invariant positive functional
  of a Bost–Connes / GL₂ Hecke-pair system is block-diagonal in dilation degree, so KMS-type "Hecke" positivity cannot
  produce Weil's cross-degree couplings; canonical degree-0 couplings are wrong-signed. That closes STATE-type Hecke
  sign sources. It does not constrain geometric Hodge-index positivity, which is what this track tests.
- KT75 (KT_INDEX.md:203): self-adjoint / Lax–Phillips positivity of Eisenstein spectral theory on a congruence surface
  reaches only Re w ≥ 1; EP5 = E(i√5, s) sits at a Heegner point, so Eisenstein structure is blind to EP5
  (search2/M2/approximants.md:210–231). Hecke-equivariance (the Galois-orbit sum) is the only separator, i.e. the Euler
  product again, not a sign.
- twoleg/A/landscape.md §4.6, §5: Borger's W(Z) gives the derived Δ-row ⟨e_1, e_n⟩ = Λ(n) n^{−1/2}; no ambient surface.
  twoleg/W2/witt_surface.md §1.2, §4.2, §5.1: the q-surface P¹_Z with C_d is a genuine ruled surface, graph span of
  numerical rank ≤ 2, mirror cancellation of finite and archimedean parts, λ_min < 0 for ζ on every window.
- ff1/gates/gate0.md:91–96: the three missing pieces over Z (scale RR, relative Frobenius with ψ-count, non-circular
  unbounded genus) are a survey result; Borger's Non-example 2.9 reaches none of the Arakelov objects.
- next1104/he/MEMO.md §5 (7351bbb1): Theorem T and (W1)–(W4); §7: the mechanism is ζ-blind, the ζ-content is (W1)–(W3).

### 1.2 Sources read this session (CITED-READ; alphaXiv; locations given)
- Menares, 0911.0546 v3 (Correspondences in Arakelov geometry; Hecke operators on X_0(N)). Thm 4.5: T̂_l (l ∤ N) and ŵ_d
  act on ĈH¹(X_0(N)), preserve the μ_N-admissible group ĈH(N), T̂_l is SELF-ADJOINT for the arithmetic intersection
  product, and for N squarefree the algebra is commutative. Thm 4.16 (Hodge index): ĈH^num_R(N) = Eis ⊥ J, Eis spanned by
  (0, c), D̂_∞ and the fibre differences Ĝ_p, and J ≅ J_0(N)(Q) ⊗ R as HECKE MODULES. Cor 4.11(2): ⟨i_∞x, i_∞y⟩ =
  −⟨x, y⟩_NT (Faltings–Hriljac). Prop 4.17: T̂_l acts on F ⊕ RĜ_p by l + 1; T̂_l D̂_∞ = (l+1) D̂_∞ + (0, c_{N,l}),
  c_{N,l} = 12 (l−1) log l / [Γ_0(1):Γ_0(N)] (Lemma 4.8). Thm 1.4: ω̂²_Eis/(g_N−1)² = 576/[Γ_0(1):Γ_0(N)] · (½ζ(−1) + ζ′(−1))
  − Σ_{p|N} log p / (g_N − 2g_{N/p} + 1). Thm 1.5: ω̂²_f = −(h_NT((H_i)_f)^{1/2} + 2 h_NT((H_j)_f)^{1/2})², with, for N prime,
  h_NT((H_i)_f) = L(f, χ_{−4}, 1) L′(f, 1)/(2π²(f,f)) (Gross–Zagier, Bruinier–Yang).
- Mayer, 1212.1294 (X_1(N)). Prop 3.4/3.8: g_can(0, ∞_d) = 4π C_F − 2π lim_{s→1}(φ_{0∞}(s) − 1/(v_N (s−1))) + O(1/g_N),
  C_F the Laurent constant of the Rankin–Selberg transform of F = (1/g) Σ y²|f_j|². Lemma 6.1 / Cor 6.3: the only ζ-input
  is "a, the derivative of √π Γ(s−½)/(Γ(s) ζ(2s)) at s = 1", plus lim_{s→1}(Z′_Γ/Z_Γ(s) − 1/(s−1)) = O_ε(N^ε) (Jorgenson–
  Kramer 2001), plus Σ_{p|N} (rational) log p. Thm 7.7: ω²_N = 3 g_N log N + o(g_N log N); Prop 7.6's proof: cuspidal
  classes are torsion (Manin–Drinfeld), so their Néron–Tate height vanishes.
- Majumder–von Pippich, 2210.04452 v2 (canonical Green's functions at cusps). Prop 2.1 (Jorgenson–Kramer, Aryasomayajula):
  G_can(z,w) = G_hyp(z,w) − Φ(z) − Φ(w) with Φ built from the heat kernel, the Selberg zeta constant c_Y = lim(Z′/Z − 1/(s−1))
  and elliptic/parabolic sums. Spectral expansion (p. 8): K_hyp = Σ_n e^{−λ_n t} φ_n φ_n + (1/2π) Σ_cusps ∫_0^∞
  e^{−(r²+¼)t} E(z, ½+ir) E(w, ½−ir) dr: the continuous spectrum enters ONLY on the unitary axis s = ½ + ir. Eq. (2.21):
  φ_{a∞}(s) = √π Γ(s−½)/Γ(s) · ζ(2s−1)/ζ(2s) · φ(n)/φ((n, N/n)) · F(s), F an explicit finite Euler product over p | N;
  Lemma 4.1 (4.1): C_{0∞} is the Laurent constant at s = 1. Thm 1.1 bounds G_can(p_k, p_l) by scattering constants, Kronecker
  limit functions at elliptic points, c_Y and λ_1 ≥ 21/100; Thm 1.2: 2g(1−g) G_can(0,∞) = 2g log N + o(g log N) for all N.
- He–Zhu, 2502.19600 (intersections of Hecke correspondences). p. 1: on X_0(1)² = P¹ × P¹, T(m) = O(σ_1(m), σ_1(m)), and
  {σ_1(m)} are the Fourier coefficients of the weight-2 Eisenstein series G_2; Hurwitz's intersection T(m_1)·T(m_2) is a
  sum of Fourier coefficients of a genus-2 Siegel Eisenstein series. Thm 9.10.1: on the regular model M_0(N) of X_0(N)²
  (N odd squarefree), T̂(m_1)·T̂(m_2)·T̂(m_3) = −2 Σ_T E′_T(1, 0, Φ), derivatives at s = 0 of an incoherent genus-3 Siegel
  Eisenstein series on GSp_6, via local representation densities (eq. (1)); Thm 8.5.2: CM-cycle intersections = derived
  local densities ∂Den(S, M). So the arithmetic three-fold's intersection numbers are Eisenstein derivatives (Kudla).
- Curilla–Kühn, 0906.3891 (Fermat curves F_p). Prop 4.1: cuspidal divisors are torsion (Rohrlich) and (2g−2)S is
  canonical; Prop 6.2(i): two horizontal cusp divisors do NOT intersect; (ii): each meets one fibre component over (1−ζ_p)
  only. Thm 8.4: ω² ≤ (2g−2)(½ log|Δ_{Q(ζ_p)}| + (p−1)(κ_1 log p + κ_2) + (3p²−14p+15)/(p(p−3)) · log p); κ_1, κ_2 come
  from P¹ with three points (Kühn 0906.2056, Thm 3.6, not re-read).
- Ihara / Anderson (cyclotomy, Galois action on π_1(P¹ − {0,1,∞}), Fermat Jacobians, Gauss sums): FROM MEMORY only; the
  arithmetic there is ζ(k) at integers k ≥ 2 (Soulé characters, MZVs) and Jacobi sums; no Arakelov pairing and no zeros.
  Not load-bearing.

### 1.3 Candidate table

| candidate (tower in N) | genuine surface, Thm T per level | horizontal configuration | where ζ's zeros enter | finite part of pairing | (α) | (β) | (γ) | (W1)–(W4) | status |
|---|---|---|---|---|---|---|---|---|---|
| X_0(N), Hecke translates T_m x̂ (incl. Heegner/CM x̂) | yes (Katz–Mazur model; Menares Thm 4.16) | T̂_m x̂, (m,N)=1 | nowhere in NS; only φ_{0∞}(s) = …ζ(2s−1)/ζ(2s) evaluated at s = 1 (C_{0∞}) and Z′/Z(1): values, not zeros (Mayer L6.1, MvP (2.21), (4.1)) | DERIVED from ideal data / local densities (GZ; He–Zhu Thm 8.5.2) and log l shifts c_{N,l} (Menares L4.8) | limit only, plausible for CM configurations (GZ singular moduli, FROM MEMORY) | yes | finite part yes; relation to R: FALSE (Lemma H) | all hold per level; output = Faltings–Hriljac, ζ-blind | CLOSED (Lemma H, PROVED; window test §4) |
| X_0(N), cusps 0, ∞ and their Hecke translates | yes | cuspidal, degree 0 | same | log p only (Mayer Prop 7.5) | no (cusps meet only bad fibres) | yes | Gram ≡ 0 on degree 0 (Manin–Drinfeld + FH) | hold | CLOSED (trivial: NT = 0) |
| X_0(N), CM points of varying discriminant D | yes | y_D, D ranging | same; GZ singular moduli = derivative of a Hilbert Eisenstein series (FROM MEMORY) | DERIVED (GZ 1985 factorisation) | plausible in the limit | yes | finite part yes; no dilation structure (labels are discriminants, structure is genus-theoretic) | hold | OPEN, no mechanism; not Hecke-generated so Lemma H silent |
| X_0(N) × X_0(N) arithmetic 3-fold, Hecke correspondences (He–Zhu) | surface over Q at each level; the integral model is 3-dimensional | T̂(m) divisors | Siegel Eisenstein derivatives at s = 0: local densities and log p; no zeros | DERIVED (local densities) | n/a (not a surface over Z) | yes | Hecke-module Gram ⇒ Lemma H applies verbatim to tr(T_m T_n | H¹) (= the surface-over-Q intersection) | T3 bounded rank fails for a 3-fold's degree-0 part? not examined | CLOSED for the H¹ part (Lemma H) |
| Fermat F_p over Z[ζ_p] | yes (McCallum model) | cusps (0:ζ:1), … | nowhere; the Jacobian is CM, L = product of Hecke L's of Q(ζ_p) | log p and log|Δ| only (CK Thm 8.4) | no (cusps disjoint, Prop 6.2(i)) | yes | Gram ≡ 0 (torsion + disjoint) | hold | CLOSED (no pairing content) |
| cyclotomic covers of P¹ (Ihara, Anderson) | per cover yes | — | ζ(k), k ≥ 2, through Galois action on π_1 (FROM MEMORY) | — | — | — | no pairing | — | not a candidate (no Arakelov object) |
| Habiro truncation, P¹_Z with C_d, d | N (W2) | yes, genus 0 (ruled; NS rank 2) | C_d (= Borger ghost graphs) | nowhere derived; grafting Γ_R is the posited step (W2 §5.1) | DERIVED: log|Res(Φ_d, Φ_e)| = Habiro length | yes in the limit (C_a·C_{ap^k} = φ(a) log p) | yes | finite part yes; archimedean = torsion circle, mirror of the finite part; λ_min < 0 for ζ at every window (W2 §4.2, COMPUTED; telp kernel-checks) | hold (trivially: genus 0) | the only dilation-structured tower; its repair = track habiro |

### 1.4 The obstruction, named exactly (PROVED by inspection of the cited formulas)
On a congruence surface Y = Γ_0(N)\H, ζ enters only through the scattering function φ_{a b}(s), i.e. the constant term
of the Eisenstein series, and ζ's zeros are its poles at s = ρ/2 (Re = ¼) and zeros at s = (1+ρ)/2 (Re = ¾). Every
Arakelov quantity on X_0(N) on record uses: (i) the canonical metric μ_can = (i/2g) Σ|f_j|², built from the COMPACT part
(weight-2 cusp forms, a Hecke module with real eigenvalues λ_f(m), |λ_f(p)| ≤ 2√p); (ii) the hyperbolic Green's function
through its spectral expansion on the UNITARY axis s = ½ + ir, where |φ| = 1 and the zeros are invisible; (iii) the
scattering constants C_{ab} (φ at s = 1), the Selberg zeta constant c_Y (Z′/Z at s = 1), Kronecker limit functions, λ_1;
(iv) finite intersection numbers: logs of primes with rational coefficients. None evaluates φ at Re s = ¼ or ¾. The
Néron–Tate pairing (the Hodge-index part) is a Hecke-module Gram on J_0(N) ⊗ R. So: the sign (Hodge index) lives on the
compact part, which is ζ-free; ζ's zeros live in the continuous part, which carries no sign and enters only through its
boundary values at s = 1 and on the unitary axis. This is KT75's "unitary axis = Euler edge" in Arakelov form.

The theorem-grade form of "no normalisation helps" is Lemma H′ (§8.2, §9) within K1's admissible normalisations; "zero
information" is not a defined notion. OBSERVATION (three supporting structural facts, not load-bearing):
(a) the compact-part Gram is a Hecke Gram and converges (unitary normalisation, weights 1) to the local Plancherel form
L(m,n) (§4, P1), a product of local factors, blind to every global datum; (b) with Gross–Zagier weights h_f ≥ 0 it is
still a Hecke Gram (§4, P5), and the weights are central values of L(f/K, s), zero-free data of other L-functions; (c)
the Eisenstein part has rank ≤ 2 (D̂_∞ and (0,1); the Ĝ_p are vertical) and its Hecke action carries the shift
c_{N,m} = (12/[Γ_0(1):Γ_0(N)]) Σ_{d|m} (d − m/d) log d (from Menares Lemma 4.8's computation with the σ_1(m) cosets;
PROVED, elementary), the logarithmic derivative of the divisor function, supported on ALL m (e.g. m = pq), i.e. the
ζ(s)ζ(s−1) edge structure, not Λ. In all three the arithmetic is "Re ≥ 1 or centre of another L", never ζ's zeros.

## 2. Lemma H (Hecke–dilation incompatibility; PROVED, elementary)

Setting. X = X_0(N) (Katz–Mazur model), N odd, ⟨·,·⟩ the arithmetic intersection pairing on ĈH¹(X)_{μ_N} (Menares §4.2);
for primes l ∤ N the self-adjoint operators T̂_l (Thm 4.5(1),(3)); for general m coprime to N define T̂_m by the Hecke
recursions T̂_{p^{k+1}} = T̂_p T̂_{p^k} − p T̂_{p^{k−1}}, T̂_{mn} = T̂_m T̂_n for (m,n) = 1. These are polynomials in commuting
self-adjoint operators (Thm 4.5(4), N squarefree; for general odd N the correspondences T_m on Div commute, Shimura
Prop 3.32 as quoted by Menares, and Cor 3.8 would lift commutation to ĈH; Cor 3.8 and Shimura Prop 3.32 were NOT read this session, so the scope is:
Lemma H and H′ PROVED for N squarefree (towers along primes are covered), CITED-pending for non-squarefree odd N), hence
self-adjoint, and satisfy the standard
identity T̂_m T̂_n = Σ_{d | (m,n)} d T̂_{mn/d²} (an identity in the abstract Hecke algebra; FROM MEMORY as standard, and
CHECKED exactly on S_2(Γ_0(1009)): T_2 T_4 − T_8 − 2 T_2 = 0, scripts/tower_hecke.gp control).

Lemma H. Let x̂ ∈ ĈH¹(X)_{μ_N} ⊗ R be any class, G(m,n) := ⟨T̂_m x̂, T̂_n x̂⟩ for (mn, N) = 1, and G̃(m,n) := G(m,n)/√(mn)
(the unitary normalisation, matching Weil's e_m = m^{−1/2} Γ_m). Then
  (H1) G̃(m,n) = Σ_{d | (m,n)} G̃(1, mn/d²);   in particular G̃(2,4) = G̃(1,8) + G̃(1,2).
Let T(m,n) := Λ(n/m)(n/m)^{−1/2} when n/m or m/n is a prime power and 0 otherwise (Weil's off-diagonal graph Gram, the
Borger Δ-row; the M1 identity −⟨D_g, D_g⟩ = R(g) makes it the Arakelov-sign target off the diagonal). If c·T(m,n) = G̃(m,n)
for (m,n) ∈ {(1,2), (2,4), (1,8)} then c = 0. Quantitatively: for any c ∈ R,
  (H2) max_{(m,n) ∈ {(1,2),(2,4),(1,8)}} |c G̃(m,n) − T(m,n)| ≥ T(1,8)/3 = (log 2)/(3√8) = 0.08168818 (CERTIFIED, Arb).
Proof. (H1): G(m,n) = ⟨x̂, T̂_m T̂_n x̂⟩ = Σ_d d ⟨x̂, T̂_{mn/d²} x̂⟩ = Σ_d d·G(1, mn/d²) by self-adjointness and the identity;
dividing by √(mn) and using d·(mn/d²)^{1/2}/√(mn) = 1 gives (H1). For (H2): T(2,4) = T(1,2) = (log 2)/√2 and
T(1,8) = (log 2)/√8, so T(2,4) − T(1,8) − T(1,2) = −T(1,8) ≠ 0 while, by (H1), cG̃(2,4) − cG̃(1,8) − cG̃(1,2) = 0; the
difference of the two combinations is bounded by three times the maximal entry error. ∎
Remarks. (i) The same holds in the unnormalised form G(m,n) = Σ_d d·G(1, mn/d²) against c·T: from (1,2) and (2,4),
G(1,8) = −c T(1,2), against G(1,8) = c T(1,8) > 0 (scripts/tower_window.py prints the witness). (ii) Nothing about ζ,
zeros, N, the class x̂ (cusp, CM point, ω̂, anything) or the weights entered: the lemma is a statement about the Hecke
algebra versus the group Q₊^× of dilations. The FF analogue makes the point: on C × C over F_q the graphs Γ_{F^a} compose
as a GROUP (Γ_a · Γ_b depends on a − b), while Hecke correspondences compose as an algebra with the Σ_d d T_{mn/d²} law.
(iii) Smeared windows: every entry of the harness Gram R_K (twoleg/C) is a function of log(n/m) (Gaussian overlaps, the
archimedean kernel and the pole outer products all are), so R_K is dilation-invariant and (H1) excludes it too, by the
same three entries plus the (1,4)/(2,8) witness of §4 (L(1,4) = ½ ≠ L(2,8) = ¾).

Consequence (the limit theorem that would be needed, and its status). The tower would need
  (L) classes x̂_N and normalisations c_N ≠ 0 such that for every window W = {m ≤ K} and ε > 0 there is N₀ with
      |c_N ⟨T̂_m x̂_N, T̂_n x̂_N⟩/√(mn) − T(m,n)| < ε for all m ≠ n in W, N ≥ N₀, (N, W) = 1.
Posited in (L): x̂_N, c_N. Forced: (H1). By (H2), (L) is FALSE for every choice as soon as W ⊇ {1,2,4,8} and ε < 0.0817.
This is a theorem-grade closure of the Hecke-translate tower, independent of RH and of any computation.

## 3. The limit that DOES exist: local Plancherel (P1; PROVED-sketch + exact numerics)
For weights h_f = 1 (equivalently the H¹-part of the intersection of the correspondences T_m, T_n on X_0(N) × X_0(N)),
G̃_N(m,n) := tr(T_m T_n | S_2(Γ_0(N)))/(g_N √(mn)). The Eichler–Selberg trace formula in weight 2 gives g_N^{−1} tr T_k →
[k = □] as N → ∞ (identity term (N+1)/12 · k^{k/2−1}|_{k=2} = const; class-number and divisor terms O_k(1)), hence
G̃_N(m,n) → L(m,n) := Σ_{d | (m,n), mn/d² = □} d/√(mn), with error O_K(1/N) (FROM MEMORY for the trace formula; the
numerics below are exact and confirm the rate). L is the Gram of the unramified Hecke algebra in its Plancherel
(Sato–Tate at p, p-adic) normalisation: a product of local factors, supported on square ratios, with NO log p and no
global input. Compare Weng's W: its prime side c(p^{2k}) = 2 log p is also squares-only (CORE closure rule text), which
is why the tower limit sits at the same distance from ζ and from W (§4, P4).

## 4. Window test (K = 12; PREREG P1, P2, P4, P5)
Scripts: scripts/tower_hecke.gp (PARI 2.17.4, exact integer traces, 20 levels: primes 11…2003 and composites 15…1001,
labels coprime to N; 90 s), scripts/weng_zeros.py (Arb prec 200, 201 certified sign changes of ξ_W on Re s = ½ for
0.5 < t < 200, grid 0.05; first five 7.76908011158, 11.0190040157, 13.1107983282, 15.5805258185, 17.0736709291 = the
record's values), scripts/tower_window.py (Arb prec 120 on the tower side; the harness targets are COMPUTED floats),
scripts/tower_gz.gp (P5). Outputs in out/, md5s in §7.
- P1 PASS. N·max_{m,n ≤ 12}|G̃_N − L| for N prime ≥ 200: 173.8, 148.5, 192.8, 147.9, 222.9, 144.1, 195.9, 249.7
  (N = 211 … 2003), sup ≤ 249.72 (Arb); composites 1001: 290.8. Bounded, as predicted (C_K ≈ 300); the limit is L.
- P2 PASS (CERTIFIED at N = 2003): |G̃(1,2)| = 0.00847 < 0.05 while T(1,2) = 0.4901; G̃(1,4) = 0.4910 > 0.4 → ½ while
  T(1,4) = 0.3466 has the OPPOSITE sign in the same (Arakelov) convention (the J-part enters ⟨,⟩ as −NT). Entries (1,2),
  (1,3) of every prime level N ≥ 601 are below 0.035 in absolute value and change sign with N; (1,8) → 0.
- P4 as predicted. Off-diagonal max-distance of G̃_N to −R_world/(s√π) (family N1-12, s = 0.04; ζ from the zero side over
  2000 zeros, closure 3.0e-15; DH from the explicit formula; W from the 201 zeros, Gaussian tail 1.6e-14): at N = 2003,
  0.805 (ζ), 1.436 (DH), 0.806 (W); at every N the three are within a factor 2 and none decreases below 0.80. The tower
  Gram takes no world as input: on DH and on W it is UNDEFINED (Amendment F6), so closure-rule items (i) and (iii) cannot
  be met; it "passes" W only in the vacuous sense that it is PSD at every level (Hodge index) for every world.
- P5 (exploratory, N = 37, D = −7, Heegner: (−7/37) = 1). Newforms f_1 (λ = 1,0,1,−2,0,0,−1,0; L(f,1) = 0.7257, the twist
  vanishes at 1, L′(f⊗χ,1) = 2.1107) and f_2 (λ = 1,−2,−3,2,−2,6,−1,0; L(f,1) = 0, L′(f,1) = 0.3060, L(f⊗χ,1) = 1.8531);
  h_f = L′(f/K,1)/(f,f) = 597.13 and 57.96 (both > 0; (f,f) in PARI's 1/[Γ:Γ_0(N)] normalisation, a common factor);
  lfuncheckfeq of the twists −133, −138. The GZ-weighted Gram on labels 1..8 is PSD (min eigenvalue −3.9e-36), rank 2,
  obeys G(2,4) − G(1,8) − 2G(1,2) = 0 to 1e-36, and its normalised first row G(1,n)/(√n G(1,1)) =
  (1, −0.125, 0.373, −0.823, −0.079, 0.217, −0.378, 0) has signs (−,+,−,−,+,−,0) at n = 2..8 against Weil's comb
  (0.490, 0.634, 0.347, 0.720, 0, 0.735, 0.245), nonzero at n = 6 where Λ(6) = 0 and zero at n = 8 where Λ(8) ≠ 0.
  COMPUTED (PARI floats, 38 digits), illustrative only; the structural statement is Lemma H.

## 5. What survives, and what the growth track should take from this
- (α), (β), (γ)-finite-part can be met by a modular tower with CM configurations (finite intersections from ideal
  data; every prime met in the limit, plausibly), and (W1)–(W4) hold at every level. What cannot be met is the THEOREM
  relating the pairing to R: for Hecke-generated configurations it is refuted (Lemma H); for discriminant-indexed CM
  configurations there is no dilation structure at all and every explicit formula on record (GZ heights, GZ singular
  moduli, He–Zhu) is an Eisenstein derivative whose arithmetic content is L-values and local densities. OPEN there means
  "no mechanism named", not "untested in principle".
- For PLAN §1: at level N the degree-0 section lattices have rank ≤ g_N + 2 (bounded in n at fixed N), and the level sees
  NO height window of ζ at all (no zero information at any level), so the tower does not even pose the r_n versus T(n)
  question; the growth question stays with a single non-noetherian object (track growth) or with the Habiro repair
  (track habiro), the one dilation-structured tower.
- Proposed CORE/record edits (none made; for the lead): add to the (Sign source over Z) line, after "is ruled (W2)":
  "and the modular tower X_0(N) with Hecke-generated configurations is closed by the Hecke–dilation incompatibility
  (sq1/tower Lemma H): the Hecke relation G(2,4) = G(1,8) + G(1,2) contradicts Weil's R(2,4) = R(1,2), R(1,8) ≠ 0,
  for every level, class, weighting and normalisation; ζ's zeros enter congruence surfaces only through the scattering
  function at Re s = ¼, ¾ (KT75 in Arakelov form)" — with the qualifiers "(for the prime-comb target and the s = 0.04
  smeared harness target; N squarefree PROVED, general odd N CITED)". bb REVIEW_SQ1_TOWER a0a7aeec: NO confirmed; the
  proposal goes through the lead and the user.

## 6. Verdict against KT-SQ1 v1 (PLAN §3; DRAFT, so no gate verdict)
0 statement exact: yes at every level (scheme, classes, pairing, lattices, RR all standard). 1 labels: as marked; the
load-bearing steps are CITED-READ (Menares Thm 4.5, 4.16, Cor 4.11, Lemma 4.8) and PROVED (Lemma H). 2 (α): limit-only,
plausible for CM configurations, FROM MEMORY, not load-bearing. 3 (β): yes. 4 (γ): finite part DEFINED from
Euler-product data (yes); relation to R: a THEOREM, and it is NEGATIVE (Lemma H) for Hecke-generated configurations;
no choice "made to fit R" is even available. 5: (W1)–(W4) hold per level; Theorem T returns Faltings–Hriljac, ζ-blind.
6 calibration: UNDEFINED on DH and W (fails (i), (iii) by Amendment F6); (iv), (v) not reached. 7 no collapse: nothing to
collapse. 8 bb: pending. Verdict: NO; the modular tower is CLOSED at item 4 for Hecke-generated configurations by a
proved negative; Fermat and cyclotomic covers are CLOSED (no pairing content); the Habiro truncation tower is the one
dilation-structured tower and belongs to track habiro. conjecture1_proved = False.

## 7. Files (all under sq1/tower/; md5s in out/MD5SUMS.txt)
PREREG.md (unchanged after writing); scripts/tower_hecke.gp, scripts/weng_zeros.py, scripts/tower_window.py,
scripts/tower_gz.gp; out/hecke_traces.txt (exact integers), out/weng_zeros.txt, out/tower_window.txt, out/tower_gz.txt.
Cost: ~0.03 CPU-h (PARI 90 s + Arb 3 s), one worker.

## 8. Addendum 1 (2026-11-05, after KT-SQ1 v2.1 and track growth's Lemma W): the limit theorem in the required terms

Read: PLAN.md v2.1 §3 at md5 29e839d7 (K1, K3, K4/D2, K5); growth/MEMO.md at md5 40650018 (§6.4 Lemma W: R has infinite
rank on every window, so a finite-genus level pairing can only approximate −R pointwise, never uniformly; truncation by
zeros is read off R; prime-side truncation does not truncate zeros). PREREG_AMEND.md records K3 per object (§A) and the
strengthened lemma (§B) before its error-floor run.

### 8.1 The limit theorem the best candidate would need (stated exactly in growth's terms)
Candidate: the modular tower X_0(N) (N odd, N → ∞), ONE object per level: the arithmetic intersection pairing
⟨·,·⟩_N on ĈH¹(X_0(N))_{μ_N} ⊗ R restricted to V_N := span{T̂_m x̂_N : (m, N) = 1}, with x̂_N a class defined from the
geometry (a cusp, a CM/Heegner divisor, or ω̂). Its finite part is prime data (lengths of T_m x ∩ T_n x at every p:
ideal counts, local densities), its archimedean part is the canonical Green's function of μ_can (forced by the
geometry, no parameter), its sign is the Hodge index (Faltings–Hriljac), and its rank is ≤ g_N + 2 < ∞ (K4/D2's
B_n = 0 case at fixed N; Theorem T holds level by level). So it meets K1's "defined from prime and geometric data,
finite rank, one object, sign from the geometry" at every level. What it would have to satisfy is
  (L*) there exist c_N > 0 and P_N ∈ Sym²(ℍ) (ℍ = span of the two pole classes ℓ_±(m) = m^{∓1/2}, the only subtraction
       K1 allows) such that, for every fixed pair (m, n), m ≠ n,
         c_N ⟨s_m T̂_m x̂_N, s_n T̂_n x̂_N⟩_N − P_N(m, n)  →  −R(e_m, e_n) = T(m, n) + (archimedean kernel at log(n/m))
       as N → ∞ (pointwise on each window, the only form Lemma W permits), with s_m the label scaling m^{−1/2} (Weil's
       e_m) or σ(m)^{−1/2} (the degree of T_m), and with the Habiro/Borger finite part T(m,n) = Λ(n/m)(n/m)^{−1/2}.
Posited in (L*): x̂_N, c_N, P_N. Forced at every level: the Hecke relation (H1) G̃_N(m,n) = Σ_{d|(m,n)} coef(d) G̃_N(1, mn/d²)
(self-adjointness, Menares Thm 4.5(3), + the Hecke identity), the Hodge sign, and the finite part as ideal data.
(The archimedean kernel is a function of log(n/m) and is dilation-invariant like T, so the FORM of the argument below
is unchanged; but the certificate's determinant is linear in its first column, so the smeared target needs its own
certificate (bb R1). It is supplied in §9 for the harness target at s = 0.04; §8.2 as written is for the prime comb T,
i.e. for the normalised unsmeared limit s → 0.)

### 8.2 Theorem (Lemma H′; PROVED + CERTIFIED): (L*) is false, pointwise, on the window K = 16, for every choice
Let Φ[F](m,n) := F(m,n) − Σ_{d|(m,n)} coef(d; m,n) F(1, mn/d²), coef(d; m,n) = d s_m s_n/(s_1 s_{mn/d²}) (= 1 for
s_m = m^{−1/2}). For every Hecke Gram Φ[G̃_N] = 0. If (L*) held pointwise then, on the four pairs (2,3), (2,4), (2,6),
(2,8) (first-row partners up to (1,16)), Φ[T] + Φ[P_N] → 0, i.e. Φ[T] would lie in span{Φ[A], Φ[B], Φ[D]} (A, B, D the
three symmetric pole-plane forms). CERTIFIED (Arb, scripts/tower_lemmaH2.py, out/tower_lemmaH2.txt): the 4×4 matrix
[Φ[T], Φ[A], Φ[B], Φ[D]] on those pairs has determinant 0.1155245301 (s_m = m^{−1/2}) resp. 0.04761868611
(s_m = σ(m)^{−1/2}), balls excluding 0; the distance δ of Φ[T] from the pole-plane span is 0.16337636 resp.
0.22889978, giving the uniform pointwise error floor
   max over the entries involved of |c_N G̃_N − P_N − T| ≥ δ/(2κ) = 0.027229393 resp. 0.043703116   for EVERY N, x̂_N, c_N, P_N.
So no sequence of level pairings of Hecke-translate type converges to −R even pointwise on the 11 entries (1,2), (1,3),
(1,4), (1,6), (1,8), (1,12), (1,16), (2,3), (2,4), (2,6), (2,8). This is independent of RH, of the weights (Gross–Zagier
heights or any other), of N and of the archimedean metric. A per-label scaling s_m chosen freely would evade the
certificate but is itself a fit to R, excluded by K1.
Reading. Lemma W says a level pairing is at best a finite-rank pointwise approximation of −R; Lemma H′ says the modular
tower's approximation error is bounded below by 0.027 on a fixed finite set of entries, uniformly in the level. The
reason is structural: Weil's R is a function of n/m (the dilation group Q₊^×: Frobenius graphs compose as a group),
the tower's pairing is a Hecke-module form (correspondences compose as an algebra, T_m T_n = Σ_d d T_{mn/d²}). The two
structures agree only on the Eisenstein character (m ↦ σ_1(m)), which is the pole plane itself.

### 8.3 Posited versus forced, and what remains
- Forced: finite part (ideal lengths/local densities), archimedean part (μ_can Green's function), sign (Hodge index),
  finite rank, the Hecke relation. Nothing in the modular tower is fitted; that is exactly why it fails: the forced
  Hecke relation contradicts R's dilation structure (Lemma H′).
- The one tower whose forced structure IS dilation-invariant is the Habiro truncation (C_a·C_{ap^k} = φ(a) log p depends
  on the ratio), with finite rank 2 per level (W2 §5.1: numerical rank ≤ 2) — so by Lemma W it can never approximate
  −R beyond the pole plane: its level objects are too small, not too large; a repair must enlarge the Néron–Severi
  rank (a non-ruled surface with the cyclotomic configuration) while keeping the dilation law, which is track habiro's
  question and not a modular curve (Lemma H′ excludes Hecke-generated configurations on any Shimura curve the same way).
- CM-discriminant configurations on X_0(N) (labels = discriminants) are not Hecke-generated; Lemma H′ is silent, but
  no dilation structure is present and every formula on record is an Eisenstein derivative (§1.3). OPEN, no mechanism.
- K3 (PREREG_AMEND §A): the object consumes no Euler product; on W, W_T, DH, EP5 it is UNDEFINED, not vacuous; the
  comparison with each object's target was run (P4) and discriminates nothing.
Verdict unchanged: NO; the modular tower is closed at item 4 by Lemma H′ (now also against K1's rescaling and
pole-plane subtraction), with a certified error floor; bb to check the four-line proof and the Arb certificate.
Files added: PREREG_AMEND.md, scripts/tower_lemmaH2.py, out/tower_lemmaH2.txt (md5s in out/MD5SUMS.txt, regenerated).

## 9. Addendum 2 (bb REVIEW_SQ1_TOWER a0a7aeec: R1, Q1–Q3; pre-edit copy MEMO_pre_bb1_1448b452.md)

R1 (the smeared-target certificate, bb's option (b)). scripts/tower_lemmaH3.py recomputes the harness target with Arb
balls: F_s(m,n) := −R_s(m,n)/(s√π), R_s = arch − prime (twoleg/C/harness.py and W2 conventions, b = ¼, log q = 0,
s = 0.04, labels 1..12; the pole term is omitted because it lies in the pole plane B exactly, bb R1). Prime sum over
prime powers k ≤ 60 with a rigorous tail bound (4.7e-180); archimedean integral split into [0, 10⁻⁷] (bounded by hand,
removable singularity), [10⁻⁷, 4] (acb_calc, holomorphic integrand) and [4, ∞) (exact plus a bound 8s√π e^{−(4−log 12)²/4s²}
e^{−2}). Consistency: F_s(1,2) = 0.624501 ± 6e-7 reproduces the harness float −0.6245 (§4, sign = Arakelov). Then the same
Hecke-defect matrix as §8.2 on the pairs (2,3), (2,4), (2,5), (2,6), (3,4) (first-row partners ≤ 12):
  s_m = m^{−1/2}:   Φ[F_s] = (0.130481, −0.38329, −0.174151, −0.52417, −0.232558); certified minor on (2,3),(2,4),(2,5),(2,6)
                    det = −0.12543 ± 4e-6; δ = 0.2041, κ = 3 ⇒ pointwise error floor ε ≥ 0.03401 (CERTIFIED);
  s_m = σ(m)^{−1/2}: Φ[F_s] = (0.130481, −0.17151, −0.174151, −0.220089, −0.232558); det = −0.04189 ± 6e-6; δ = 0.20407,
                    κ = 2.601 ⇒ ε ≥ 0.03923 (CERTIFIED).
Lemma H's own witness on the smeared target: F_s(1,8) = 0.383287 ≠ 0 and Φ[F_s](2,4) ≠ 0 (both certified). So (L*) of §8.1
is refuted pointwise for the smeared window Gram as well, with no restriction to s → 0. Output out/tower_lemmaH3.txt.
Q1 applied (§0, §2): Lemma H/H′ PROVED for N squarefree (Menares Thm 4.5(4)); general odd N CITED-pending (Cor 3.8, Shimura
Prop 3.32 unread). Q2 applied (§0): "every weighting" → every spectral weighting and global normalisation; other label
scalings are K1-excluded as fits (bb's 2⁸-chain elimination is evidence only, not used). Q3 applied (§0, §1.4): the
"zero information" sentence replaced by the Lemma H′ statement within K1's admissible normalisations; §1.4 (a)–(c)
labelled OBSERVATION. Verdict NO unchanged (bb CONFIRMED under v2.1). conjecture1_proved = False.
