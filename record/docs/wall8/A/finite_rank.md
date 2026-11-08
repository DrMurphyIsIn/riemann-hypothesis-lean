# WALL-8 / A: Theorem A at finite rank (Q-N5)

2026-10-15. Track A of WALL-8 (round lead: Research Partner, session [session ref]; auditor: bb). All AI work, same-session,
unreviewed. conjecture1_proved = False. Nothing here is progress on RH.

**Revision note.**
- Revision 0, md5 4885f6ece08ebfae5a115006096440f7 (judged by bb, PASS; copy at out/finite_rank_pre_bbnits.md).
- Revision 1, md5 843a306e8b0f706e40287f691ec0b28e (then the version of record, superseded by revision 4; copy at
  out/finite_rank_pre_revnote.md).
  Changes, bb's A-N1–A-N5: the Γ_C-type extension of Theorem A′₂ to q_F ∈ {2, 3, 4} restricted to entire F and polar
  F with k = 1 (Hecke's converse theorem admits poles only at w = 0 and w = k; a polar F with Γ_C(s + (k−1)/2) has
  its pole at w = (k+1)/2), carried into §0, §2.3 and the §3 table; KP VII's "defined for α > 0" quoted in Theorem
  A′₁; Lemma H's constants made explicit and the Maass variant's non-adjunction stated; CITED-SECOND / CITED-ABS
  labels on the two OPEN rows of the §3 table and on the q_F ∈ {2, 3, 4} row.
- Revision 2: note-only changes at the lead's request: this revision note added; [RSV]'s journal
  reference added (refereed: Proceedings of the Royal Society of Edinburgh, Section A: Mathematics, published online
  2024, pp. 1–41, per bb's arXiv API check of 2604.02803v1). No other change. md5 fb1f3aa7b1db22d63d69b2750e894e9d
  (copy at out/finite_rank_pre_kta1.md).
- Revision 3: §7a added, the kill test KT-A1 (provisional label; statement, protocol, calibration, "kills no
  theorem"), at the lead's request from the Riemann researcher's KT index. md5 b5a3d3b10bfab017bb3dbf453a0071e0
  (copy at out/finite_rank_pre_kta1nits.md). bb: KT-A1 PASS.
- Revision 4, md5 b2e2285da4a3a1810bb36200f7116b9e (version of record; copy at out/finite_rank_pre_rev5.md): bb's
  KT-A1-N1 (§7a step 3: the conductor-invariance parenthesis now separates the V_p part,
  which has conductor p²q_F, from the twist average U_pF, and says that stability under the sum is what must be
  proved; the equation T_pF = εp^{k−1}p^{−s}F holds only under U_pF = 0, as in §0 and Proposition 2(c)) and
  KT-A1-N2 (§7a calibration: ζ_K's cell made exact: imaginary quadratic |D| ∈ {3, 4} settled (Γ_C-type, polar k = 1),
  imaginary |D| > 4 and all real quadratic K OPEN). No other change.
- Revision 5 (this file): the auditor's A nits ([auditor's tree]/review_wall8/REVIEW_GATE.md): the non-arithmetic Hecke
  lattice cell is q_F = 4cos²(π/m) with m = 5 or m ≥ 7, not m ≥ 5 (m = 6 gives q_F = 4cos²(π/6) = 3, arithmetic), in §0
  and the §3 table (§7a has no such phrase); this revision note made consistent (revision 4 is the version of record;
  only revision 5 is "this file"). No other change.

Inputs read: wall8/PLAN.md; wall5/D2/archimedean.md in full (Theorem A, Proofs 1–3; §2.4 N5-M, Proposition C,
Corollary C.1, Q-N5); wall5/LEAD_NOTES.md §N5 and bb's analysis; wall7/R/rigidity.md §1.1 and §3; wall7/gates/gate0.md;
wall6/Q1/dictionary.md §§2.2, 3.1, 4.1.

Primary sources read this round (all in local text form, line numbers given where quoted):
- [KP VII] Kaczorowski–Perelli, Ann. of Math. 173 (2011) 1397–1441, wall4/S/refs/kp7_annals.txt: pp. 1398–1403
  ((1.1)–(1.2) standard twist and spectrum; Theorem 1.1 transformation formula; Theorem 1.2(i) A_0(α); the shift
  operator S "acts trivially on the nonlinear twists"; the "integer k_n are fundamental" remark; reference [11]).
- [KP16] Kaczorowski–Perelli, arXiv 1506.07630, wall4/S/refs/arx_1506.07630.txt l.200–235 (the lifts F_k, eq. (7)
  σ_a ≥ 1/2 + 1/(2d), eq. (8)).
- [KP22] Kaczorowski–Perelli, "Classification of L-functions of degree 2 and conductor 1", arXiv 2009.12329v2,
  wall7/R/refs/kp_deg2cond1_2009.12329.txt: Introduction, Theorem 1.1, Corollaries 1.1–1.2, Lemma 4.1.
- [RSV] Roy–Sahoo–Vatwani, "Equivalence between the functional equation and Voronoï-type summation identities for
  a class of L-functions", arXiv 2604.02803 (v1, Apr 2026) = Proceedings of the Royal Society of Edinburgh, Section
  A: Mathematics, published online 2024, pp. 1–41 (refereed; journal_ref per bb's arXiv API check), §1 (Definition 1.1, Theorems 1.1–1.5, and their verbatim restatement of
  Bochner 1951 and Chandrasekharan–Narasimhan 1961/1962, including the Ω-exponent). Read in full for §1.
- [HK] Hawkins–Knopp-type account of Hecke groups: arXiv 0808.1270 §2 (definition of G(λ); "Hecke showed that the
  values of λ between 0 and 2 for which G(λ) is discrete are λ = 2cos(π/p)"; reference to Hecke, Math. Ann. 112
  (1936) 664–699).

Not accessible (paywalled or bot-walled; CITED-SECOND through [RSV] or FROM MEMORY): Bochner, Ann. of Math. 53
(1951) 332–363 (NB: the brief's "Bochner 1958" is a misdating; [RSV] ref. [13] gives 1951); Chandrasekharan–Narasimhan,
Ann. of Math. 74 (1961) 1–23 and 76 (1962) 93–136 (JSTOR challenge page only); Hecke 1936; KP 2004 (Funct. Approx.
32, 51–55, [KP VII] ref. [11]); the Functiones et Approximatio note on Hecke's FE and S♯ (Project Euclid bot wall).

Labels: PROVED (here, with proof) / COMPUTED (script and output named; float unless stated) / CITED-READ (I read the
statement in the source named) / CITED-SECOND (statement read in a secondary) / FROM MEMORY / HEURISTIC / CONJECTURED.

## 0. Summary (one screen)

**Starting point (bb's A1, binding).** The C–N route was withdrawn in WALL-5: archimedean.md l. 84 and §2.4
l. 459–460 record that FE theory (Bochner / C–N Ω-results, Proposition C, KP16 (7)) bounds coefficient MASS while
"(log X)^r frequencies" is a SUPPORT statement. This memo starts there. §4 only pins the C–N exponents (CITED-SECOND
now, with one FROM-MEMORY coefficient of D2 corrected) and confirms that nothing on that route sees the support.
The support-side inputs found are: in degree 1, the α-periodicity of the linear twist (an arithmetic progression in
the support, §2.1); in degree 2, a Hecke operator T_p (Lemma H, §2.2: the line that sees the support is step (3),
the coefficient of e(p^{m*}n_0 τ)). Both are group actions on the support, supplied by a converse theorem, and that
is exactly why the remaining cells are open (§3).

**Verdict: Q-N5 is settled in degree 1 and in degree 2 at the arithmetic conductors, and is OPEN otherwise, with
the open point now named exactly: closure of the extended Selberg class under a Hecke-type operator.** The C–N
route cannot close it (recorded failure, confirmed), and the numerical negative control proves nothing either way
(bb's A2): it is blind beyond a few dozen frequencies at any fixed precision (§6), and within its range it is
consistent with non-existence.

1. **Integer model = ordinary Dirichlet series.** The frequencies 2^a 3^b are integers, so the model F is an element
   of S♯ (if (i)–(iii) hold) with support in the semigroup ⟨2, 3⟩. Q-N5 for the model is therefore the question
   "can an element of S♯_d have support of finite rank?" (§1). For finite rank σ_c = σ_a = σ_u = σ_b = c, the
   coefficient exponent (Proposition 1, PROVED), and KP16 (7) leaves the window c ∈ [1/2 + 1/(2d), 1].
2. **Theorem A′₁ (degree 1; PROVED given [KP VII] (1.1)–(1.2) CITED-READ).** No F ∈ S♯_1 has finite-rank support:
   the spectrum is 1-periodic and the pole criterion of the linear twist forces supp a ⊇ an arithmetic progression
   of difference q_F. This is D2's B3 with the citation pinned.
3. **Theorem A′₂ (degree 2, conductor 1; PROVED given [KP22] Thm 1.1 CITED-READ and standard Hecke theory).** No
   F ∈ S♯_2 with q_F = 1 has finite-rank support, whatever the Γ-factor. Tool: Lemma H (PROVED, elementary): in a
   finite-dimensional space of q-expansions stable under a Hecke operator T_p, a non-constant element has a
   nonzero coefficient at some multiple of p. The same gives the Γ_C-type case for q_F ∈ {2, 3, 4} (the four
   arithmetic Hecke groups; covolume count PROVED given standard areas FROM MEMORY), for ENTIRE F and for POLAR F
   with k = 1 only: Hecke's converse theorem admits poles of the completed function only at w = 0 and w = k, and a
   polar F ∈ S♯₂ with Γ_C(s + (k−1)/2) has its pole at w = (k+1)/2, which is Hecke's location only for k = 1
   (ζ_{Q(i)} at conductor 4). Polar F with k ≥ 2 at these conductors is not covered (bb's A-N1).
4. **The exact open point (§3).** For F ∈ S♯ with support avoiding p, the formal Hecke operator
   T_p F := p^{s−1} Σ_{j mod p} F(s, j/p) + χ p^{k−1} p^{−s}F(s) equals χ p^{k−1} p^{−s}F(s), which lies in S♯ with
   conductor p² q_F (PROVED, one line). So "S♯(same FE data) is T_p-stable for one prime p outside the support"
   kills finite rank by conductor invariance; this is a theorem exactly where a converse theorem supplies a group
   with Hecke correspondences (modular forms: any level, holomorphic or Maass), and unknown otherwise. In degree 2
   with Γ_C-factor the FE is Hecke's for the group G(λ), λ = √q_F: arithmetic for q_F ≤ 4, a non-arithmetic lattice
   for q_F = 4cos²(π/m), m = 5 or m ≥ 7 (finite-dimensional solution spaces, no Hecke operators: the natural first test case),
   and a group of the second kind with infinite-dimensional solution space for q_F > 4. KP VII's transformation
   formula at d = 2 maps the linear twist at j/p to one at A_0 p/j (Thm 1.2(i)) but gives no singularities, so it
   does not substitute for T_p.
5. **The C–N route (§4).** Via [RSV]'s restatement (Roy–Sahoo–Vatwani, Proc. Roy. Soc. Edinburgh A, online 2024 =
   arXiv 2604.02803; CITED-SECOND): Bochner/C–N give FE ⇔ modular relation ⇔ Riesz
   identity for general frequencies, and the Ω-theorem Re[S_ρ(x) − Q_ρ(x)] = Ω_±(x^θ), θ = (d'δ + ρ(d−1) − 1/2)/d
   (d = 2A, d' = A), i.e. x^{(d−1)/(2d)} at ρ = 0 in Selberg normalisation: the lead's "(d−1)/(2d)" is confirmed.
   This is a mass bound weaker than KP16 (7); both are satisfied by a finite-rank support with coefficients
   ≫ x^{(d−1)/(2d)}: the recorded failure point, unchanged. The missing step is a support-count bound; I state it
   as Conjecture U (κ_F ≥ 1/d_F, §4.3), consistent with every known element of S♯ and with KP16's lifts (support on
   k-th powers, κ = 1/k, degree kd). bb's suggested "mass per dyadic block under absolute convergence" cannot work
   as a mass statement either: §4.2 shows a single frequency per dyadic block with |a_n| = n^{3/4} satisfies every
   known bound in degree 2.
6. **Why integer frequencies matter (brief items (a), (b); §5). Context only (bb's A3):** Estermann's natural
   boundaries and KP VII's "integer k_n are fundamental" remark explain why N5-M's hypothesis fails and where KP's
   methods stop; neither is an argument for or against finite rank. For general λ_n the three places integrality
   enters are: U_p as an average of linear twists (needs e(nα) periodic); the pole criterion n_α ∈ N; and the shift
   operator S(f) = f + ξ acting trivially on twists ([KP VII] p. 1403). Almost periodicity gives nothing beyond
   D2's A′: F is Bohr a.p. exactly on σ > c, F/G is a.p. on σ < 1 − c, and no affine normaliser makes the Kronecker
   returns a normal family across the strip (Lemma N, PROVED). By Theorem A, KP 2004's uncountably many solutions
   cannot have lattice frequencies; whether they can have finite-rank ones is Q-N5 for general λ_n, open.
7. **COMPUTED (§6; out/finite_rank_lsq.py float64, out/finite_rank_lsq_mp*.py mpmath 100–120 digits). Proves
   nothing either way (bb's A2).** What the residual sizes would mean: a residual at the truncation-tail level
   (e^{−49}…e^{−120}, i.e. 1e−21…1e−52) with coefficients |a_n| ≤ n, persisting as Y grows at a fixed conductor,
   would have been evidence FOR a finite-rank solution and a lead to construct one; a residual floor far above the
   tail level, at the same (Q, n₀) as Y grows, is consistent with non-existence but is not evidence of it, because
   the floor also depends on the effective rank of the kernel matrix at the working precision. The theta
   relation θ(u) = ω u^{−1}θ(1/u) + R₁(u^{−1} − ω) is tested as a constrained least-squares problem (first nonzero
   coefficient pinned). Positive controls (ζ, Δ) and the degree-1 full-support scan reproduce KP's q_F ∈ N for d = 1.
   The kernels are exponentially ill-conditioned, so float64 is blind beyond ≈ 40 visible frequencies: the
   degree-2 full-support control at λ = 1.9 (no solution by Hecke) returns 8e−14. At 100 digits (tail levels 1e−52 in
   degree 1, 1e−26 in degree 2): the degree-1 theorem-level controls separate (ζ, q = 5: ≤ 6e−76; q = 5.5, 2.5: 6e−14,
   4e−6), and the sparse ⟨2, 3⟩ instances at q ∈ {1, 5, 20}, ω = ±1, n₀ ∈ {1, 2}, Y ≤ 10⁴ have floors 5e−8 … 0.18 even
   with unbounded coefficients: consistent with Theorem A′₁, which already decides degree 1. In degree 2 the sparse
   floors at Y ≤ 10⁴ are 1e−4 (λ = 1), 6e−11 (λ = √10), 3e−15 (λ = 2π): consistent with non-existence, no more; but
   the full-support control at λ = 1.9 (no solution, Hecke) reaches 6e−67, and with the smoother lifted kernel
   Γ(3s + 9/2) both the theorem-level control (cubes, λ = 1.9: 1e−61 with |a_n| ≤ n) and the sparse case (⟨2, 3⟩, λ = 1,
   N = 101: 4e−73 with |a_n| ≤ n) sit far below the tail level. So the control is informative only where the kernel's
   log-width is small against the support's log-density, and it never certifies existence. Numbers final (§6).
8. **Calibration (§7).** Every zoo object of positive degree has infinite rank; the finite-rank objects (FF fake,
   P_fake(3^{−s}), the graft factors of H and G, D2's P₁(2^{−s})P₂(3^{−s})) have degree 0 or are factors, not
   elements of S♯. The new theorems exclude nothing in the zoo that Theorem A did not already exclude; they close
   two cells of the (degree, conductor) table and name the rest.

What this does not establish: nothing about zeros of anything; no statement about S♯_d, d ≥ 2, q_F ∉ {1,2,3,4};
nothing for non-integer finitely generated frequency groups beyond Proposition C and Lemma N.

## 1. The question, and the integer model is an ordinary Dirichlet series

**Setting (from D2 §2.4).** g_1, …, g_r > 1 with log g_j linearly independent over Q, F(s) = Σ_{m ∈ N^r} c_m g^{−m·s},
absolutely convergent for σ > σ_a, (s−1)^m F entire of finite order, and the Selberg-type FE
Φ(s) = Q^s ∏_{j≤r'} Γ(λ_j s + μ_j) F(s) = ω Φ̄(1 − s), d = 2Σλ_j > 0. Theorem A (D2, PROVED) is the case r = 1.

**Model.** g = (2, 3). Then every frequency n = 2^a 3^b is a positive integer, so F(s) = Σ_n a(n) n^{−s} is an
ordinary Dirichlet series, and the hypotheses (i)–(iii) of the Selberg class (rigidity.md §1.1, CITED-READ) say
exactly F ∈ S♯_d. So:

> (Q-N5, integer model) Is there F ∈ S♯_d, d > 0, whose support {n : a(n) ≠ 0} lies in a finitely generated
> multiplicative semigroup ⟨p_1, …, p_r⟩ (equivalently: involves only finitely many primes)?

The general-frequency version (g_j arbitrary reals) is treated in §5; the integer model is where the team's
question has content for the zoo (every zoo object with an FE has integer or lattice support).

**Proposition 1 (PROVED, elementary). Abscissae of a finite-rank series.** Let F = Σ_{n∈⟨P⟩} a(n)n^{−s} with
|P| = r < ∞ and F not convergent everywhere. Write c := limsup log|a(n)|/log n (coefficient exponent). Then
σ_c = σ_a = σ_u = σ_b = c.
*Proof.* Order the support n_1 < n_2 < …; #{n ∈ ⟨P⟩ : n ≤ x} ≪ (log x)^r gives k ≪ (log n_k)^r, so for the general
Dirichlet series Σ a_k e^{−ν_k s}, ν_k = log n_k, the classical bound σ_a − σ_c ≤ limsup (log k)/ν_k = 0 (Hardy–Riesz,
"The general theory of Dirichlet's series", FROM MEMORY for the theorem number; the proof is partial summation
against Σ_{k≤K} e^{−ν_k ε} ≤ K) gives σ_a = σ_c. σ_a = c by dyadic blocks (D2 Corollary C.1 with κ = 0). Bohr's theorem σ_u = σ_b for
ordinary Dirichlet series, and σ_u ≤ σ_a; conversely boundedness on σ > σ_0 implies, by Kronecker density of
(p_j^{−it})_{j≤r} on the r-torus, a bounded holomorphic f(z_1,…,z_r) = Σ c_m z^m on the polydisc |z_j| < p_j^{−σ_0}, hence
absolute convergence for σ > σ_0 by Cauchy estimates (D2 §2.4 "almost-periodic hybrids", made explicit); so
σ_b ≥ σ_a. ∎

**Consequences inside S♯ (CITED-READ + PROVED).** [KP16] (7): σ_a ≥ 1/2 + 1/(2d) for F ∈ S♯_d, d ≥ 1 (text l.209–213:
"thanks again to the properties of the standard twist … σ_a(F) ≥ 1/2 + 1/(2d); this follows from Theorem 1 of [11]").
With Proposition 1 a finite-rank F ∈ S♯_d has coefficient exponent c ∈ [1/2 + 1/(2d), 1]: large coefficients,
Ramanujan (iv) violated, the Selberg class S excluded (this is D2's B2/C.1). Everything below is about S♯.

**Remark (lifts; CITED-READ [KP16] §2, l.200–208).** For F ∈ S♯ and k ≥ 1, F_k(s) := F(ks − (k−1)/2) =
Σ a(n) n^{(k−1)/2} (n^k)^{−s} has support on k-th powers, degree kd, Γ-data (kλ_j, μ_j − λ_j(k−1)/2), and lies in S♯ iff
Re μ_j ≥ λ_j(k−1)/2 for all j ("the normalized L-functions of eigenforms of weight K may be lifted inside S♯ with k up
to their weight"). Two uses here: (a) S♯ contains elements of support exponent κ = 1/k for every k, so any FE-only
argument against finite rank must distinguish κ = 0 from κ = 1/k for all k; (b) finite rank in degree d lifts to
finite rank in degree kd (under the μ-condition, or unconditionally in D2's Theorem-A class where μ_j is
arbitrary), so the question is monotone upward in degree.

## 2. What is proved

### 2.1 Degree 1 (Theorem A′₁; PROVED given CITED-READ)

**Statement.** No F ∈ S♯_1 has support of finite rank.

**Input ([KP VII] p. 1399, (1.1)–(1.2), CITED-READ, verbatim):** the standard twist, "defined for α > 0 and
F ∈ S♯_d with d > 0 by" F_d(s, α) = Σ a_F(n) e(−n^{1/d}α) n^{−s}, "is meromorphic on C and, writing n_α = q_F d^{−d} α^d, a_F(n_α) = a_F(n_α) if
n_α ∈ N, 0 if n_α ∉ N, it is entire if a_F(n_α) = 0, while if a_F(n_α) ≠ 0 it has a simple pole at
s_0 = (d+1)/(2d) − iθ_F/d". For d = 1, n_α = q_F α and the twist is the linear twist F(s, α) = Σ a(n)e(−nα)n^{−s}.

*Proof.* F(s, α + 1) = F(s, α) identically (n ∈ Z), and both α = n/q_F > 0 and α + 1 > 0 are in the range "α > 0" of
the quoted statement. Let n ∈ supp a and α := n/q_F. Then n_α = n and F(s, α) has the pole; so F(s, α+1) has it too, so n_{α+1} = n + q_F ∈ N with a(n + q_F) ≠ 0. (In particular q_F ∈ N, which is KP's
theorem for d = 1.) Hence supp a ⊇ {n + k q_F : k ≥ 0}, which has ≫ x elements up to x, while ⟨P⟩ has ≪ (log x)^r. ∎

(This is D2's B3; the pole-case subtlety is absent because the statement quoted is for all F ∈ S♯_d.)

### 2.2 Lemma H: a Hecke operator sees every prime (PROVED, elementary)

**Setting.** Let M be a finite-dimensional complex vector space of holomorphic functions on H of the form
g(τ) = Σ_{n≥0} a_g(n) e(nτ) (q-expansions), let p be a prime, and suppose M is stable under the Hecke operator
(T_p g)(τ) = Σ_{n≥0} [a_g(pn) + ε p^{k−1} a_g(n/p)] e(nτ) (a_g(x) := 0 for x ∉ Z_{≥0}; k ∈ Z, ε ∈ C^×). This is the
standard T_p on M_k(Γ_0(N), χ) with ε = χ(p), p ∤ N (Diamond–Shurman Prop. 5.3.1, CITED-ABS/FROM MEMORY for the
formula; the lemma only uses the formula as stated).

**Lemma H.** If g ∈ M has a_g(n) = 0 for every n ≥ 1 with p | n, then a_g(n) = 0 for all n ≥ 1.

*Proof.* Write V g(τ) := g(pτ) = Σ a_g(n) e(pnτ), so a_{Vg}(x) = a_g(x/p). Let M′ := M + C·1, where 1 is the constant
function (M may or may not already contain it; if g is a cusp form, a_g(0) = 0 and the adjunction is never used);
M′ is finite-dimensional and T_p-stable (T_p 1 = (1 + εp^{k−1})·1). The constants that appear below are: a_g(0) (the
constant term of g) and εp^{k−1} (from the T_p formula); nothing else is adjoined.
(1) From the formula and the hypothesis, T_p g = a_g(0) + ε p^{k−1} V g, so V g ∈ M′.
(2) For m ≥ 1, if V^m g ∈ M′ then T_p(V^m g) = Σ_n [a_g(pn/p^m) + εp^{k−1}a_g(n/p^{m+1})]e(nτ) = V^{m−1}g + εp^{k−1}V^{m+1}g,
    so V^{m+1}g ∈ M′. Hence V^m g ∈ M′ for all m ≥ 0.
(3) dim M′ < ∞, so Σ_{m=0}^{L} c_m V^m g = c·1 with some c_m ≠ 0 (a relation among L + 1 > dim M′ elements of M′, with
    the constant function allowed on the right; it affects only the coefficient of e(0·τ)); let m* be the least index
    with c_{m*} ≠ 0. Suppose
    g is not constant and let n_0 ≥ 1 be the least index with a_g(n_0) ≠ 0; by hypothesis p ∤ n_0. The coefficient of
    e(p^{m*} n_0 τ) in V^m g is a_g(p^{m*−m} n_0): zero for m < m* (a multiple of p, and ≥ 1), a_g(n_0) for m = m*,
    and zero for m > m* (non-integer index). So c_{m*} a_g(n_0) = 0, a contradiction. ∎

*Variants (PROVED by the same proof).* (a) Maass cusp forms: replace e(nτ) by the Whittaker modes
√y K_{iκ}(2π|n|y)e(nx), V by u ↦ u(pz) (same Laplace eigenvalue), and T_p by its Maass form; cusp forms have no
constant term, so M′ = M (no constant function is adjoined, and no cusp form is added); linear independence of
distinct x-frequencies gives step (3). (b) Any finite union of such spaces with the same (k, ε), e.g. the ± Fricke eigenspaces.

### 2.3 Degree 2, conductor 1 (Theorem A′₂; PROVED given CITED-READ)

**Input ([KP22] Theorem 1.1, CITED-READ, verbatim):** "Let F ∈ S♯ of degree 2 and conductor 1 be normalized. Then
χ_F ∈ R and (i) if χ_F > 0 then there exists a holomorphic cusp form f of level 1 and even integral weight
k = 1 + √(2χ_F) such that F(s) = L(s + (k−1)/2, f); (ii) if χ_F = 0 then F(s) = ζ(s)²; (iii) if χ_F < 0 then there
exists a Maass form u of level 1, weight 0 and with eigenvalue 1/4 + κ² = (1 − 2χ_F)/4 such that F(s) = L(s, u)."
Normalisation (Lemma 4.1, CITED-READ) is a vertical shift s ↦ s + iθ and a constant factor; both preserve the support.
Corollary 1.1: every F ∈ S♯ of degree 2 and conductor 1 is of one of these three forms modulo normalisation.

**Statement.** No F ∈ S♯_2 with q_F = 1 has support of finite rank.

*Proof.* Normalise. Case (ii): supp = N. Case (i): a_F(n) = a_f(n) n^{−(k−1)/2}, so supp F = supp f \ {0}; apply Lemma H
to M = M_k(SL_2(Z)) (T_p-stable for every p; standard) with any prime p ≥ 5 outside the support: f is constant, so
F ≡ 0 (not in S♯). Case (iii): Lemma H(a) in the finite-dimensional, T_p-stable eigenspace of level-1 Maass cusp
forms with eigenvalue 1/4 + κ² (standard). ∎

**Extension to q_F ∈ {2, 3, 4} with Γ_C-type factor, for entire F and for polar F with k = 1 (PROVED modulo the
FROM MEMORY facts named).** Scope (bb's A-N1): Hecke's converse theorem admits poles of the completed function
Q^wΓ(w)φ(w) only at w = 0 and w = k (the Eisenstein places). A polar F ∈ S♯₂ with γ(s) = Γ_C(s + (k−1)/2) has its pole
at s = 1, i.e. at w = 1 + (k−1)/2 = (k+1)/2, which equals k only for k = 1 (example: ζ_{Q(i)} = ζ(s)L(s, χ_{−4}),
conductor 4, Γ_R(s)Γ_R(s+1) = Γ_C(s)). So the statement below covers entire F of any integer weight k ≥ 1 and polar
F with k = 1; whether a polar F with k ≥ 2 and Γ_C-type factor exists in S♯₂ at these conductors is not decided
here. If γ(s) = Γ_C(s + (k−1)/2) with k ∈ Z_{≥1}, the FE of F ∈ S♯_2 is Hecke's: with φ(w) := F(w − (k−1)/2) = Σ c(n)n^{−w}, Q^wΓ(w)φ(w) = ωQ^{k−w}Γ(k−w)φ̄(k−w),
i.e. signature (λ, k, ω) with λ = 2πQ, q_F = (2π)²Q² = λ². Hecke's converse theorem (Hecke 1936; CITED-SECOND via
[HK] and [KP22] intro: "If the functions F ∈ S satisfy a functional equation with very special Γ-factors and, if the
conductor q is greater than 4, certain twists … also satisfy suitable functional equations, then the latter
conjecture is known thanks to the classical converse theorems of Hecke, Maass, Weil") gives f(τ) = Σ c(n)e(nτ/λ)
with f(τ+λ) = f(τ), f(−1/τ) = ω(τ/i)^k f(τ): a form for G(λ). Put q := q_F = λ² and g(τ′) := f(λτ′) = Σ c(n)e(nτ′).
Then g(τ′+1) = g(τ′) and g(−1/(qτ′)) = f(−1/(λτ′)) = ω(λτ′/i)^k g(τ′): g is a weight-k form for the group ⟨T, W_q⟩, which
is conjugate (by diag(q^{1/4}, q^{−1/4})) to G(λ). For q ∈ {1, 2, 3, 4}, G(λ) is the (2, 3, ∞), (2, 4, ∞), (2, 6, ∞),
(2, ∞, ∞) triangle group with covolume 2π(1/2 − 1/m) = π/3, π/2, 2π/3, π, and the Fricke extension Γ_0(q)^+ ⊇ ⟨T, W_q⟩
has covolume (π/3)·[SL_2(Z):Γ_0(q)]/2 = π/3, π/2, 2π/3, π (index 1, 3, 4, 6): equal covolumes force
⟨T, W_q⟩ = Γ_0(q)^+ (PROVED given the standard areas, FROM MEMORY). Hence g ∈ M_k(Γ_0(q)^+) ⊂ M_k(Γ_0(q)), which is
T_p-stable for p ∤ q; Lemma H applies with p ≥ 5 outside the support. ∎ (Hecke's converse theorem needs Φ bounded in
vertical strips and entire, or with poles at w = 0 and w = k only; for F ∈ S♯ the boundedness follows from (ii) and
the FE by Phragmén–Lindelöf, standard, and the pole condition is the scope restriction above. Hecke 1936 is
CITED-SECOND via [HK] and [KP22]'s introduction; the covolumes are standard, FROM MEMORY.)

*Corroboration (CITED-ABS, FROM MEMORY):* Serre's lacunarity theorem (1981) gives for holomorphic forms of weight
≥ 2 and any level that the non-CM part has a(n) ≠ 0 for a positive proportion of n and the CM part for ≫ x/√log x
of n ≤ x; both are ≫ (log x)^r. Lemma H is the elementary replacement.

## 3. The exact open point: T_p-stability of S♯

**Proposition 2 (PROVED, elementary).** Let F ∈ S♯ (any degree, conductor q_F) with a(n) = 0 whenever p | n, p a prime.
(a) p^{−s}F(s) ∈ S♯ with the same γ, ω and Q′ = pQ, hence conductor p² q_F (q_F = (2π)^d Q² ∏λ_j^{2λ_j} is an invariant of
F ∈ S♯: [KP VII] p. 1397–98, CITED-READ in rigidity.md §1.1).
(b) The linear twists F(s, α) = Σ a(n)e(−nα)n^{−s} satisfy, for σ > σ_a, p^{s−1} Σ_{j=0}^{p−1} F(s, j/p) = Σ_m a(pm)m^{−s} =: U_pF.
(c) Hence U_pF ≡ 0, and for every k ∈ Z, ε ∈ C^×, the formal Hecke operator T_p^{(k,ε)}F := U_pF + εp^{k−1}p^{−s}F(s)
satisfies T_p^{(k,ε)}F = εp^{k−1}·p^{−s}F(s), an element of S♯ of conductor p²q_F ≠ q_F.
*Proof.* (a) (pQ)^s γ(s) p^{−s}F(s) = Φ(s) = ωΦ̄(1−s) = ω·conj[(pQ)^{s}γ(s)p^{−s}F(s)](1−s̄). (b) Σ_j e(−nj/p) = p·1_{p|n}.
(c) immediate. ∎

**Corollary (PROVED).** If for some prime p outside the support the class S♯(d, q_F, γ, ω) of functions with F's FE
data is stable under some T_p^{(k,ε)}, then F cannot have finite-rank support. Conversely, Theorem A′₂ IS this
corollary in the cases where T_p-stability is a theorem: modular forms of any level (holomorphic or Maass),
because the Hecke operators are the double cosets Γ_0(N) diag(p,1) Γ_0(N) and commute with the Fricke involution.

**So Q-N5 (integer model, d ≥ 2) is exactly:** does the single FE of axiom (iii) force T_p-stability for one p
outside the support? This is weaker than a converse theorem (one needs only that the finite-dimensional space
spanned by F and the "p-dilates" p^{−ms}F be reachable from F by twist-averages that preserve the FE), but it is of
the same nature: it needs a group acting on the support. Where things stand, by degree and conductor:

| d | q_F | status | reason |
|---|---|---|---|
| 0 | any | finite rank EXISTS | D2: P₁(2^{−s})P₂(3^{−s}), degree 0, rank 2 |
| (0,1) ∪ (1,2) | any | vacuous | S♯_d = ∅ ([KP VII] Theorem, CITED-READ; Conrey–Ghosh for d < 1) |
| 1 | any | IMPOSSIBLE | Theorem A′₁ |
| 2 | 1 | IMPOSSIBLE | Theorem A′₂ ([KP22] + Lemma H) |
| 2 | 2, 3, 4 | IMPOSSIBLE for Γ_C-type, integer weight, F entire or (polar, k = 1); polar k ≥ 2 not covered | Hecke's converse theorem (CITED-SECOND) + covolume count (standard areas FROM MEMORY) + Lemma H |
| 2 | 4cos²(π/m), m = 5 or m ≥ 7 | OPEN; finite-dimensional (CITED-SECOND) | G(λ_m) non-arithmetic lattice; "dim D(λ,k,ω) finite for 0 < λ ≤ 2" (Hecke 1936 via the web summary of the Functiones et Approximatio note, CITED-ABS; discreteness for λ = 2cos(π/m) CITED-SECOND via [HK]); no Hecke operators on non-arithmetic groups (FROM MEMORY) |
| 2 | other, > 4 | OPEN; infinite-dimensional (CITED-ABS) | G(λ), λ > 2, of the second kind; "infinite for λ > 2" (same web summary, CITED-ABS; Hecke 1936 unread, FROM MEMORY for the mechanism) |
| 2 | ≠ 1, non-Γ_C factor | OPEN | no converse theorem known |
| ≥ 3 | any | OPEN | no converse theorem from a single FE; no Hecke structure |

**What [KP VII] Theorem 1.1 gives at d = 2 (CITED-READ) and why it does not close the gap.** For the linear twist
(f(ξ,α) = αξ, κ_0 = 1, N = 0) and d = 2: κ_0* = κ_0/(dκ_0 − 1) = 1, s* = s, D_f = {0}, and Theorem 1.2(i) gives
A_0(α) = A_0 α^{−1/(dκ_0−1)} = A_0/α with "a certain constant A_0 > 0". So for entire F ∈ S♯_2 with θ_F = 0,
F(s, j/p) = Σ_{i≤J} W_i(s) F̄(s + η_i, A_0p/j) + G_j(s), W_i, G_j holomorphic for σ > 0, W_0 ≠ 0. This is the τ ↦ −1/τ
relation at the level of Dirichlet series, valid for ALL of S♯_2 (no modularity assumed). Summing over j and using
U_pF = 0 gives only that Σ_j W_0^{(j)}(s)F̄(s, A_0p/j) continues holomorphically to σ > max(0, σ_a − η_1): no
contradiction, because the singularities of linear twists in degree 2 are not known for general F ∈ S♯_2 (the KP
iteration T S_k ⋯ T S_1 of §1 of [KP VII] is for 1 < d < 2 and its length "tends exponentially to ∞ as d_F → 2",
rigidity.md §3). For modular F the twists at rationals are entire or have the Eisenstein pole, and the missing
information is exactly the Hecke structure.

**Why the Kronecker route (N5-M) is the same gap in different clothes.** N5-M needs f(z_1, z_2) to continue to the
Reinhardt shell; a converse theorem would provide an automorphy group acting on the torus variables (τ ↦ τ + 1,
τ ↦ −1/τ act on the q-expansion variable; p-dilations act on the support); without a group neither route moves.

## 4. The Bochner / Chandrasekharan–Narasimhan route

### 4.1 What the theorems say (CITED-SECOND through [RSV] §1, Proc. Roy. Soc. Edinburgh A, online 2024 = arXiv 2604.02803; primaries paywalled)

Bochner's class ([RSV] (1.18)–(1.20), restating Bochner 1951 [RSV ref. 13]): φ(s) = Σ a(n)λ_n^{−s}, ψ(s) = Σ b(n)μ_n^{−s}
(λ_n, μ_n strictly increasing to ∞, finite σ_a, σ_b), (2π)^{−s}Γ(s)φ(s) = (2π)^{s−δ}Γ(δ−s)ψ(δ−s) via a function χ holomorphic
outside a compact set with χ(σ+it) → 0 uniformly in strips; "Bochner proved that the functional equation (1.19) is
equivalent to the modular relation (1.20): Σ a(n)e^{−λ_n x} = P(x) + (2π/x)^δ Σ b(n)e^{−4π²μ_n/x}". Chandrasekharan–
Narasimhan 1961 ([RSV] ref. 18): the same with arbitrary real δ and the relaxed growth e^{−ε|t|}χ(σ+it) = O(1),
0 < ε < π/2, and the Riesz identity (1.21) S_ρ(x) := (1/Γ(ρ+1)) Σ′_{λ_n≤x} a(n)(x−λ_n)^ρ = (1/2π) Σ b(n)(x/μ_n)^{(δ+ρ)/2}
J_{δ+ρ}(4π√(μ_n x)) + Q_ρ(x), "for x > 0 and ρ ≥ 2σ_b − δ − 1/2 is equivalent to the functional equation".
Chandrasekharan–Narasimhan 1962 ([RSV] ref. 19, multiple Γ-factors Δ(s) = ∏Γ(α_i s + β_i), A = Σα_i, "d_F = 2A",
"d′_F = A"): Riesz identity (1.13) for ρ > (2σ_b − δ)d′_F − 1/2, and the Ω-theorem ([RSV] p. 4, verbatim modulo
typesetting): "if Re b(n) ≠ 0 for at least one value of n, then Re[S_ρ(x) − Q_ρ(x)] = Ω_±(x^θ) … θ =
(1/d_F)(d′_F δ + ρ(d_F − 1) − 1/2)". [RSV] Theorems 1.1–1.5 (CITED-READ) extend the equivalences FE ⇔ modular relation
⇔ Riesz identity to the weaker growth exp exp(θπ|s|/(σ_2−σ_1)) and to their class C, which contains S♯ (Definition
1.1 has Q^sF(s) = ωQ^{δ−s}G(δ − s̄), Re β_i ≥ 0: the Selberg shape with δ = 1).

*Check of the exponent (PROVED, stationary phase on the Mellin–Barnes kernel; agrees with [RSV]'s formula).* The
n-th term of the right side of (1.13) is ωx^{δ+ρ}Q^{−δ}b̄_n K(μ_n x/Q²) with K(y) = (1/2πi)∫ Γ(δ−s)Δ̄(s)/[Γ(1+δ+ρ−s)Δ(δ−s)]
y^{−s}ds. On the line, |Δ̄(s)/Δ(δ−s)| ≍ |t|^{A(2σ−δ)} with phase 2At log|t| + O(t), so the stationary point is t_0 ≍ y^{1/(2A)}
and K(y) ≍ y^{−σ} t_0^{−1−ρ+A(2σ−δ)+1/2} = y^{−δ/2 − (1+2ρ)/(4A)}. Hence the term is x^{δ/2 + ρ(1−1/(2A)) − 1/(4A)}, i.e.
θ = (Aδ + ρ(2A−1) − 1/2)/(2A) = (d′δ + ρ(d−1) − 1/2)/d. In Selberg normalisation (δ = 1, A = d/2) at ρ = 0 this is
θ = 1/2 − 1/(2d) = (d−1)/(2d): the lead's exponent, confirmed; for ζ (d = 1) it is 0, for the divisor and circle
problems (d = 2) it is 1/4.

### 4.2 Against finite rank: a mass bound, not a count bound (the recorded failure, archimedean.md l. 84 / 459–460, confirmed)

Correction to D2's FROM-MEMORY exponent (l. 459): D2 wrote P_ρ(x) = Ω(x^{δ/2 − 1/(4A) + ρ(1/2 − 1/(4A))}); the C–N
exponent as restated by [RSV] and re-derived above is δ/2 − 1/(4A) + ρ(1 − 1/(2A)) (at A = 1: ρ/2, not ρ/4). The
conclusion D2 drew from it does not change.

For F ∈ S♯_d with finite-rank support and coefficient exponent c, the sharp partial sums satisfy
|S_0(x) − Q_0(x)| ≤ Σ_{n≤x, n∈⟨P⟩}|a(n)| ≪ x^{c+ε}. The C–N Ω-theorem therefore forces c ≥ (d−1)/(2d) and nothing more;
KP16 (7) forces c ≥ 1/2 + 1/(2d), which is stronger by 1/d. (For d = 2: C–N gives c ≥ 1/4, KP gives c ≥ 3/4; S♯
allows c ≤ 1.) With Riesz order ρ the Ω-exponent (d−1)/(2d) + ρ(d−1)/d is matched by the Riesz mean's own growth
x^{c+ρ}: again c ≥ (d−1)/(2d). So the counting route as proposed ("Ω of a positive power against (log x)^r
frequencies") cannot close: a support with (log x)^r elements and coefficients of size x^{3/4} up to x carries
mass x^{3/4}, more than the Ω-term needs. This confirms D2's assessment with the exponent now CITED-SECOND rather
than FROM MEMORY.

The same holds for the mean-square version (C–N 1964 Acta Math., FROM MEMORY, unread: ∫_1^X (S_0 − Q_0)² ≍ X^{1+2θ}):
mass again. And bb's "mass per dyadic block" variant: absolute convergence for σ > 1 bounds Σ_{n∈(X,2X]}|a(n)| ≤ X^{1+ε}
from above; the FE's growth bounds mass from below (Ω-terms, σ_a ≥ 1/2 + 1/(2d)); a support with ONE frequency per
dyadic block and |a(n)| = n^{3/4} (d = 2) meets both. Only the growth of max|a(n)| per block is constrained, never the
number of nonzero terms. To see the support one needs a second identity relating a(n) to a(pn) or a(n + q): the two
inputs of §2 are exactly of that form (a(n) ≠ 0 ⇒ a(n + q_F) ≠ 0; T_p relates a(pn), a(n), a(n/p)).

### 4.3 The missing step, stated as a conjecture

**Conjecture U (support-count uncertainty principle; CONJECTURED, HEURISTIC).** For every F ∈ S♯_d with d ≥ 1
(and for D2's Theorem-A class with arbitrary μ_j), the support exponent κ_F := limsup log #{n ≤ x : a(n) ≠ 0}/log x
satisfies κ_F ≥ 1/d_F.

Evidence: κ = 1 for all of S♯_1 (Theorem A′₁ gives an AP in the support), for S♯_2(q=1) (Serre, CITED-ABS), for every
Euler product in S (axiom (v) gives all n built from the support primes, which are infinitely many by D2's B2);
κ = 1/k, d = kd_0 for the [KP16] lifts F_k, so κ·d = d_0 ≥ 1 with equality for the lifts of ζ (which live in the
Theorem-A class, μ′ = −(k−1)/4 < 0, not in S♯). Conjecture U is exactly what is missing from the C–N route: it is a
statement about the support, whereas every FE-derived bound available (Proposition C, KP16 (7), C–N Ω) is a
statement about Σ|a(n)|. In degree 1 it is a theorem by the periodicity of the linear twist (the "integer k_n"
mechanism); in degree 2 it would follow from T_p-stability (§3). I know no technique that produces a support-count
lower bound from an FE without a group; that is the open point in one sentence.

## 5. General frequencies, almost periodicity, and where integrality enters

**(b) Where KP's methods need integers (CITED-READ, [KP VII] p. 1398 and 1403).** Three places:
1. The linear twist's α-periodicity F(s, α+1) = F(s, α) (used for d = 1 and for polar F with 1 < d < 2: "choosing
   α = 1 the periodicity of the linear twist implies the nonexistence of polar F ∈ S♯_d for every 1 < d < 2").
   General λ_n: e(−λ_n α) is not periodic in α; the twist at α + 1 is a different function. Proposition 2(b) (U_p as a
   twist average) also dies.
2. The pole criterion n_α ∈ N in (1.1): with general λ_n the criterion becomes "α^d q_F d^{−d} is a frequency", which
   constrains nothing without an additive structure on the frequency set.
3. The shift operator S(f)(ξ,α) = f(ξ,α) + ξ, "which acts trivially on the nonlinear twists" (p. 1403): the entire
   iteration T S_k ⋯ T S_1 that proves S♯_d = ∅ for 1 < d < 2 rests on e(−n) = 1 for n ∈ Z.
KP's own summary (p. 1398–99): with general k_n "every functional equation in axiom iii) has uncountably many
linearly independent such solutions; see [11]" ([11] = KP 2004, unread). **Constraint from Theorem A (PROVED):**
those solutions cannot have lattice frequencies; whether any has finite-rank frequencies is Q-N5 for general λ_n,
and nothing read decides it. Proposition C (D2) is the only general-frequency bound: σ_a(φ) + σ_a(ψ) ≥ δ.

**(a) Almost periodicity and the Kronecker flow.** Let F have finite rank r ≥ 2 and a positive-degree FE, c = σ_a.
- On σ > c, F is Bohr (uniformly) almost periodic with frequency module ⟨log p_1, …, log p_r⟩, and σ_u = c
  (Proposition 1): F is a.p. on no line left of c in the uniform sense.
- On σ < 1 − c, F(s) = ωG(s)F̄(1−s) with F̄(1−s) uniformly a.p. and |G| ≍ |t|^{d(1/2−σ)} (Lemma S): F/G is a.p. there, F
  is not; F is not Besicovitch-B² a.p. with finite mean square on any line σ < 1/2 (D2's A′, contrapositive). In
  the strip 1 − c ≤ σ ≤ c nothing is known about almost periodicity.
- **Lemma N (no normal-family bridge; PROVED).** Let t_k → ∞ be Kronecker return times (angles t_k log p_j → θ_j
  mod 2π). There is no holomorphic normaliser N_k(s) = t_k^{−α(s)} with α affine such that {F(s + it_k)N_k(s)} is locally
  bounded on a domain meeting both σ > c and σ < 1 − c. *Proof.* Local boundedness on σ > c forces Re α ≥ 0 there,
  hence slope(α) ≥ 0; on σ < 1 − c it forces α(σ) ≥ d(1/2 − σ), hence slope(α) ≤ −d < 0. ∎ With α(σ) = (d/2)(c − σ)
  one gets a normal family on each closed half-strip separately, and Vitali reproduces Phragmén–Lindelöf and
  nothing else. So the Kronecker returns, which give F(s + it_k) → F_θ(s) := f(e^{iθ}·p^{−s}) on σ > c, carry no
  information into the strip without continuation of f: this is D2's "the slice continues, the torus function
  need not", quantified.
- **Twists are torus rotations (PROVED, one line).** For χ mod q with (q, p_1⋯p_r) = 1, F_χ(s) = f(χ(p_1)p_1^{−s}, …),
  so F_χ = lim F(s + it_k) along a Kronecker sequence, on σ > c. Hence a theorem "F ∈ S♯ ⇒ F_χ ∈ S♯" for finite-rank F
  would be a theorem about the continuation of the torus function along a dense set of angles; none is known
  outside modular forms (Weil). This is the twist-form of the open point.

**Beurling systems and uniform discreteness.** For a degree-1 FE with general real frequencies the theta relation
is Poisson's formula for the even measure Σ a_n(δ_{λ_n/Q} + δ_{−λ_n/Q}), i.e. a crystalline measure up to the pole
terms. Lev–Olevskii (dictionary §2.2, CITED-READ there) puts a uniformly discrete support with uniformly discrete
spectrum inside a finite union of lattice translates; a finite-rank support in Z/Q already satisfies that
conclusion, so their theorem does not exclude it (it excludes nothing sparse; it excludes non-lattice Delone
supports). Whether a crystalline measure can have support of zero density is, to my knowledge, open (FROM MEMORY;
Meyer's and Kurasov–Sarnak's examples all have positive density). Not pursued.

## 6. COMPUTED negative control (numbers final; proves nothing either way, bb's A2)

**What residual sizes would have meant.** A genuine finite-rank solution at conductor Q with first coefficient at
n₀ has, on the test window, a residual at the truncation-tail level (e^{−49} and e^{−45} in the float run, e^{−120}
and e^{−60} in the mpmath runs) with coefficients |a_n| ≤ n (Proposition 1 and axiom (i)); that signature,
persisting as Y grows at a fixed (Q, n₀), would have been evidence for existence and a construction lead. A residual
floor above the tail level under the coefficient bound is consistent with non-existence only; it is not evidence
of it, since the floor is set jointly by the support and by the effective rank of the kernel matrix at the working
precision. The theorem-level controls (full support at non-admissible conductors) calibrate that floor.

**Formulation (Hecke/Bochner; [RSV] Theorems 1.1–1.2 CITED-READ for the equivalence; the pole bookkeeping PROVED here).** For real a_n and ω = ±1, with
K(v) = e^{−v²}, M_K(s) = Γ(s/2)/2 (degree 1) or K(v) = v^μ e^{−v}, M_K(s) = Γ(s+μ) (degree 2), Φ(s) = Q^s M_K(s)F(s) =
∫_0^∞ θ(u)u^{s−1}du with θ(u) = Σ a_n K(nu/Q), and the FE Φ(s) = ωΦ(1−s) with at most a simple pole at s = 1 is
equivalent (Mellin inversion, contour shift past s = 1, 0, then the FE) to

    θ(u) = ω u^{−1} θ(1/u) + R₁(u^{−1} − ω),   u > 0,   R₁ = Q M_K(1)·Res_{s=1}F.

(Check: ζ, Q = π^{−1/2}: R₁ = 1/2, θ(u) = u^{−1}θ(1/u) + (1/2)(u^{−1} − 1), the Jacobi relation.) Truncating the support
at Y and sampling u ∈ [wQ/Y, Y/(wQ)] (w chosen so that the omitted terms n > Y with |a_n| ≤ n are below e^{−49} in
degree 1 and e^{−45} in degree 2 relative to the leading ones in the float run; e^{−120} and e^{−60} in the mpmath runs), the truncation of a genuine solution is a near-solution of the linear system
M·(a, R₁)^T = 0. The test statistic is the constrained least-squares value r := min_{a_{n0}=1} max_i |(Ma)_i| /
(|M||a|)_i (row-relative residual; 3 reweighting passes), scanned over Q, ω, and the first nonzero index n₀. A
genuine solution gives r ≈ tail level; the first formulation tried (smallest singular value of the normalised
matrix) is useless because coefficients near the truncation point are invisible on the window and give artificial
null vectors (recorded in the script header).

**Why the proposed control is weak in principle (COMPUTED + PROVED reasoning).** The column for frequency n is the
function u ↦ K(nu/Q) − ωu^{−1}K(n/(uQ)): a bump of fixed width in log u centred at log(Q/n) (and its mirror). A
support of finite rank r has ≍ (log Y)^r elements over a log-range of length log Y, so its columns overlap with
log-spacing → 0, and Gram matrices of such kernel families are exponentially ill-conditioned (Müntz/Laplace type).
At working precision ε the linear system has an effective rank ≈ C log(1/ε) regardless of the support, and once the
number of visible frequencies exceeds it the residual floor is ε for any support. This is visible in the float
run: the degree-2 full-support control at λ = 2πQ = 1.9 (non-discrete G(λ): no solution by Hecke 1936, FROM MEMORY)
returns r = 8.3e−14 with max|a| = 1.3 (as small as Δ's), and every degree-2 sparse instance returns 1e−14–1e−13. The
mpmath QR solver declares a 229 × 40 degree-2 matrix "numerically singular" at 60 digits (recorded in run_mp.log of
the first attempt; replaced by truncated SVD). Near-coincidences 2^a ≈ 3^b (2^19/3^12 = 1.0136 below 10^7) are not
the cause (that ratio is resolved at the 10^{−2} level); the cause is the density of the support in log-scale.
This is bb's Baker-type obstruction in numerical form.

### 6.1 float64 run (out/finite_rank_lsq.py → out/finite_rank_lsq.txt, .json; 118 s single-threaded)

Positive controls (full support, r at n₀ = 1; "known" = residual of the true truncated vector):

| object | Y = 50 | 100 | 200 | 400 | known vector |
|---|---|---|---|---|---|
| ζ (deg 1, Q = π^{−1/2}, pole) | 1.5e−13 | 6.2e−13 | 1.1e−12 | 5.3e−12 | 3.5e−16 … 5.1e−16 |
| Δ (deg 2, μ = 11/2, Q = 1/2π) | 7.0e−15 | 6.1e−14 | 2.0e−13 | 4.6e−13 | 1.1e−15 … 1.2e−15 |

Degree-1 full-support scan (Y = 200, Γ(s/2), ω = +1, pole allowed) — KP's q_F ∈ N for d = 1 reproduced: r ≤ 1.3e−12 at
every integer q ∈ [1, 17] (at q = 2, 3 the solutions are (1 + q^{1/2−s})ζ(s)-type, max|a| = 2.4, 3.0), and r = 2.8e−3,
4.0e−5, 6.2e−10 at q = 1.5, 2.5, 5.5 with max|a| = 5e8, 2e7, 5.7e2.

Degree-2 full-support scan (Y = 200, Γ(s + 11/2)): r ≤ 2.5e−13 at λ ∈ {1, √2, √3, 2, 2.2, 2.5, 3, 4, 6} as expected
(Hecke's finite- and infinite-dimensional spaces), but also 8.3e−14 at λ = 1.9 and 1.3e−11 at λ = 1.5 where no
solution exists: the float test is blind in degree 2 at N = 200.

Sparse support ⟨2, 3⟩, minimum over 41 values Q ∈ [0.05, 6] and n₀ ∈ {1,2,3,4,6,8,9,12}:

| kernel, ω, pole | Y = 10³ (N = 40) | 10⁴ (67) | 10⁵ (101) | 10⁶ (142) | 10⁷ (190) | median over (Q, n₀) |
|---|---|---|---|---|---|---|
| deg 1, +1, pole | 2.9e−11 | 2.9e−11 | 4.6e−11 | 1.3e−10 | 1.2e−9 | 2.1e−2 |
| deg 1, −1, pole | 2.3e−11 | 2.7e−11 | 3.4e−11 | 3.3e−10 | 7.3e−10 | 1.8e−1 |
| deg 1, +1, entire | 5.2e−11 | 5.6e−11 | 5.8e−11 | 6.0e−11 | 6.0e−11 | 5.4e−1 |
| deg 2 Γ(s), +1 | 3.3e−16 | 1.7e−14 | 1.8e−14 | 1.9e−14 | 2.0e−14 | 7e−12 |
| deg 2 Γ(s+11/2), +1 | 6.0e−16 | 2.0e−14 | 8.0e−14 | 2.6e−13 | 3.9e−13 | 9e−11 |
| deg 2 Γ(s+11/2), −1 | 7.2e−15 | 8.3e−15 | 8.5e−14 | 2.7e−13 | 2.6e−13 | 1e−10 |

Reading: in degree 1 the sparse minimum sits 2–4 orders above the ζ control at comparable N and does not decrease
with Y (it rises from 3e−11 to 1e−9 for ω = +1 with pole), while the median over conductors is O(1): consistent
with non-existence, not a proof of anything. In degree 2 the float numbers are at the blindness floor and say
nothing. The extended support {2^a3^b ≥ 1 : a, b ≥ −3} (N = 78, 173, 295) behaves the same (deg 1: 1.5e−13, 8.6e−12,
2.1e−9; deg 2: 1.5e−14, 1.9e−13, 8.2e−13).

### 6.2 mpmath runs at 100–120 digits (out/finite_rank_lsq_mp.py, _mp2.py, _mp3.py → out/run_mp.log, run_mp2.log, run_mp3.log)

Method change: truncated-SVD least squares (mpmath's Householder QR declares these matrices "numerically singular"
at 60 digits); tail levels e^{−120} ≈ 8e−53 (degree 1) and e^{−60} ≈ 9e−27 (degree 2); "cond" = σ_max/σ_min of the
weighted matrix. Run times: 19 min (mp), 13 min (mp2), 8 min for the six mp3 rows reported (mp3 was stopped there;
the remaining rows of its script were not run). The .json dumps of the mp scripts failed on mpf serialisation after
the logs were written; the logs are the record (out/finite_rank_lsq_mp.txt is the mp log, the 69-byte .json is
void).

(a) Degree 1, Γ(s/2), ω = +1, pole allowed, 100 digits (tail 8e−53):

| instance | Y | N | residual r | max\|a\| | known vector |
|---|---|---|---|---|---|
| full, ζ (q = 1, exists) | 30 | 30 | 2.3e−83 | 1.0 | 5.8e−57 |
| full, q = 5 (exists) | 30 | 30 | 5.9e−76 | 8.5e2 | |
| full, q = 5.5 (none: KP q_F ∈ N) | 30 | 30 | 6.2e−14 | 1.9e53 | |
| full, q = 2.5 (none) | 30 | 30 | 3.9e−6 | 1.8e70 | |
| ⟨2,3⟩, q = 1 | 10³ / 10⁴ | 40 / 67 | 9.1e−5 / 9.0e−5 | 2e80 / 4e80 | |
| ⟨2,3⟩, q = 5 | 10³ / 10⁴ | 40 / 67 | 3.4e−6 / 3.4e−6 | 2e70 / 3e80 | |
| ⟨2,3⟩, q = 20 | 10³ / 10⁴ | 40 / 67 | 5.6e−8 / 5.4e−8 | 2e63 / 5e70 | |
| ⟨2,3⟩, q = 1, ω = −1 | 10⁴ | 67 | 0.18 | 2e76 | |
| ⟨2,3⟩, q = 1, n₀ = 2 | 10⁴ | 67 | 9.0e−5 | 4e80 | |

Reading: in degree 1 the method separates theorem-level existence (≤ 6e−76) from theorem-level non-existence
(≥ 6e−14) at N = 30, and every sparse instance sits ≥ 5e−8, 45 orders above the tail level, even with unbounded
coefficients. This is consistent with Theorem A′₁ and adds nothing to it.

(b) Degree 2, Γ(s + 11/2), ω = +1, entire, 100 digits (tail 9e−27):

| instance | Y | N | window u_hi/u_lo | r | max\|a\| |
|---|---|---|---|---|---|
| full, Δ (λ = 1, exists) | 40 | 40 | 10 | 1.5e−52 | 5.0 (known vector 5.2e−29) |
| full, λ = √2 (exists) | 40 | 40 | 5 | 8.1e−56 | 26 |
| full, λ = 1.9 (none: G(λ) non-discrete) | 40 | 40 | 2.6 | 6.0e−67 | 1.5e3 |
| full, λ = 1.2 (none) | 40 | 40 | 7 | 6.3e−25 | 5e34 |
| full, λ = 2.5 (exists, infinite-dimensional) | 40 | 40 | 1.5 | 7.2e−88 | 2.6e3 |
| ⟨2,3⟩, λ = 1 (n₀ = 1, 2, 3, 4) | 10³ / 10⁴ | 40 / 67 | 3.9e3 / 3.9e5 | 9.7e−5 / 1.2e−4 (all n₀) | 3e55 / 1e76 |
| ⟨2,3⟩, λ = √10 | 10³ / 10⁴ | 40 / 67 | 3.9e2 / 3.9e4 | 5.2e−12 / 5.9e−11 | 1e37 / 2e56 |
| ⟨2,3⟩, λ = 2π | 10³ / 10⁴ | 40 / 67 | 1e2 / 1e4 | 1.3e−17 / 3.0e−15 | 9e30 / 1e43 |
| ⟨2,3⟩, λ = 1, Γ(s), ω = −1 | 10⁴ | 67 | 3.9e5 | 0.19 | 6e72 |

Reading: the sparse floors (1e−4 … 3e−15) are 10–22 orders above the tail level and do not fall with Y, consistent
with non-existence at these (λ, n₀); but the theorem-level control at λ = 1.9 reaches 6e−67 on its (narrow) window,
so a small residual would not have been evidence of existence either. The windows of the Y = 40 controls are too
narrow to be compared with the sparse instances; (c) repairs that with KP16's lifts.

(c) Lifted kernel Γ(3s + 9/2) (KP16 lift k = 3 of the weight-12 FE), ω = +1, entire, 120 digits, tail 9e−27,
Y = 10⁵: support "cubes" {n³ ≤ Y} (N = 46; F₃(Δ) exists at λ = 1, nothing exists at λ = 1.9, 1.2 by Hecke) against
⟨2,3⟩ (N = 101), same FE and comparable windows. mp2 = unconstrained; mp3 = coefficients bounded, |a_n| ≤ B n:

| support, λ | window | r (free) | max\|a\| free | r at B = 1000 | B = 10 | B = 1 |
|---|---|---|---|---|---|---|
| cubes, 1 (exists) | 2.9e3 | 1.3e−54 (mp2: 1.0e−53; known 4.4e−26) | 3.6e3 | 1.3e−54 | 1.3e−54 | 1.3e−54 |
| cubes, √2 (exists) | 3.6e2 | 2.8e−56 | 3.4e4 | 2.8e−56 | 2.8e−56 | 2.8e−56 |
| cubes, 1.9 (NONE) | 61 | 2.9e−64 | 3.3e6 | 2.9e−64 | 8.8e−62 | 1.1e−61 |
| cubes, 1.2 (NONE) | 9.7e2 | 4.1e−21 | 8e39 | 5.3e−8 | 9.6e−7 | 5.5e−6 |
| cubes, 2.5 (exists) | 12 | 8.3e−83 | 1.9e4 | 4.5e−81 | 2.5e−78 | 8.0e−69 |
| ⟨2,3⟩, 1 | 1.3e3 | 6.4e−98 (mp2: 5.1e−106) | 1.4e7 | 1.1e−94 | 2.0e−84 | 3.7e−73 |
| ⟨2,3⟩, √2 (mp2 only) | 1.6e2 | 1.1e−109 | 4.5e4 | | | |
| ⟨2,3⟩, 1.9 (mp2 only) | 27 | 5.1e−110 | 1.1e2 | | | |
| ⟨2,3⟩, 1, n₀ = 2, 3 (mp2) | 1.3e3 | 5.1e−106, 5.0e−106 | 1.7e6, 4.0e5 | | | |

Reading: under this kernel the theorem-level non-existence control at λ = 1.9 is satisfied to 1e−61 with
|a_n| ≤ n, and ⟨2,3⟩ at λ = 1 to 4e−73 with |a_n| ≤ n, both 35–47 orders below the tail level: the finite-window
theta relation with a kernel of log-width ≈ 3 (the lift multiplies the width by k) is satisfiable to arbitrary
precision by any log-dense support, and the control says nothing in either direction. The one control that still
separates (λ = 1.2: 5.5e−6 at B = 1) does so because its conductor puts the kernel bumps at a different place
relative to the support, not because of a property of the support. Conditioning numbers (1e51 … 1e140) make the
mechanism explicit.

**Bottom line for A2.** The proposed control cannot certify existence (every "exists" case is matched by a "none"
case at the same residual once the kernel is smooth or N is large), and its negative readings in degree 1 and in
degree 2 at N ≤ 67 are consistent with non-existence without being evidence for it beyond the theorem (degree 1)
or the open question (degree 2). A finite-rank theorem will not come from numerics of this kind.

## 7. Calibration on the zoo (dictionary §3.1)

| object | frequency rank | degree | what §§2–3 say |
|---|---|---|---|
| ζ, DH, EP5, EPQ2, ZP, ZP5, SH, SYM, TW, TWI, BDR-deletion, PT2 | ∞ (all primes, or all n, or all primes minus a set) | 1, 2, or none | out of scope; finite rank is not what they break |
| H = ζ·P_fake(3^{−s}), G = ζ·Z_fake(3^{−s}) | ∞ (the ζ factor) | 1 | out of scope as elements; their graft factors P_fake(3^{−s}), Z_fake(3^{−s}) are rank 1 and have no positive-degree FE of their own (Theorem A); the FE does not see the graft (D2 §3.2) |
| FF fake Z, P(3^{−s}) | 1 | 0 | Theorem A; Theorem A′₁/A′₂ add nothing |
| P₁(2^{−s})P₂(3^{−s}) (D2 §2.2) | 2 | 0 | the only finite-rank, rank ≥ 2 object with an FE; degree 0, so consistent with everything here |
| [KP16] lifts F_k (new calibration row, support on k-th powers) | ∞ | kd | in S♯; support exponent 1/k: shows mass bounds cannot see sparsity, and that Conjecture U needs κ·d ≥ 1 rather than κ > some absolute constant |
| N8, ζ_A, BZ, DMV | continuous / random reals, infinite rank | none | out of scope (no FE) |

No zoo object is a candidate counterexample to the finite-rank conjecture, and none is newly excluded. The
theorems close the cells (d = 1, any q) and (d = 2, q = 1) of the table in §3; the fakes method cannot populate the
open cells either, since a finite-rank element of S♯_2(q), q > 4, would have to be built as a G(√q)-form with
sparse Fourier support, and nobody has one.

## 7a. Kill test KT-A1 (finite-rank support test; provisional label, number assigned by the Riemann researcher at closure)

*Statement.* A mechanism M that asserts that an object with a positive-degree Γ-FE has support of finite rank, or
that uses finite-rank support (frequencies in a finitely generated multiplicative group, ≪ (log x)^r of them up to
x) as an input or as an intermediate conclusion, must exhibit the support-side input it uses: in degree 1 the
α-periodicity of the linear twist (Theorem A′₁, §2.1); in degree 2 at conductors q_F ∈ {1, 2, 3, 4} a Hecke-stability
argument (Theorem A′₂ / Lemma H, §§2.2–2.3, with the A-N1 scope at q_F ∈ {2, 3, 4}); at every other (d, q_F) a NAMED
Hecke-type operator T_p together with its conductor-invariance step (Proposition 2, §3), since the Bochner / C–N /
Proposition C / KP16 (7) route bounds coefficient mass and cannot see the support (§4.2, the recorded WALL-5 failure).

*Scope.* Any M whose hypotheses include a Selberg-type FE of positive degree (axiom (iii), r ≥ 1) and any statement
about which frequencies carry nonzero coefficients: "the support is sparse / finite rank / contained in ⟨p_1, …, p_r⟩",
"the Euler product has finitely many factors", "the Beurling primes are finitely generated", or a conclusion of that
shape drawn from an error term, a Riesz mean or a mean value. Objects with general real frequencies are in scope;
for them no support-side input is known at all (§5), and the test requires one to be named.

*Protocol.*
1. Locate the support-side step of M: the line at which a statement about the SET {n : a(n) ≠ 0} (its count, its
   rank, its primes) is derived or used. If M's only support statement is "the coefficient mass Σ_{n ≤ x}|a(n)| is
   ≫ x^c" or "the Riesz-mean error is Ω(x^θ)", there is no support-side step: route the claim to §4.2 (mass bounds:
   Proposition C, KP16 (7), C–N Ω with θ = (d−1)/(2d) + ρ(d−1)/d) and record that it says nothing about rank.
2. Read off (d, q_F) of the object at that step and place it in the §3 table. Degree 1: the step must be, or reduce
   to, the linear twist's periodicity (an arithmetic progression of difference q_F in the support); check that the
   frequencies are integers (the twist's periodicity needs e(nα) periodic in α, §5(b)). Degree 2, q_F = 1: the step
   must be, or reduce to, Hecke stability of a finite-dimensional space containing the object (Lemma H); q_F ∈ {2, 3, 4}:
   same, with the Γ_C-type factor and the entire / polar-k = 1 scope named.
3. For an OPEN cell (d = 2 with q_F ∉ {1, 2, 3, 4} or a non-Γ_C factor; any d ≥ 3; any non-integer frequency set) M must
   state explicitly the Hecke-type operator it uses (T_p = U_p + εp^{k−1}V_p or a named substitute), prove that the
   object's FE-data class is stable under it, and exhibit the conductor-invariance step (the V_p part
   εp^{k−1}p^{−s}F of T_pF = U_pF + εp^{k−1}p^{−s}F has conductor p²q_F, Proposition 2(a); U_pF is the twist average
   p^{s−1}Σ_j F(s, j/p), Proposition 2(b); stability of the FE-data class under the SUM is what must be proved, and
   T_pF = εp^{k−1}p^{−s}F holds only under the finite-rank hypothesis U_pF = 0 of Proposition 2(c)). KP VII's transformation formula at d = 2 (twist at j/p ↦ twist at A_0 p/j) is not such an
   operator (§3): it gives no singularities. Estermann-type natural boundaries and KP VII's "integer k_n" remark are
   context and do not count as the input (bb's A3).
4. Error-term and mean-value claims ("the FE forces an oscillatory term of size x^θ, which (log x)^r frequencies
   cannot carry") are routed to the mass bounds: check whether the claim survives one frequency per dyadic block
   with |a(n)| = n^{c}, c ∈ [1/2 + 1/(2d), 1] (§4.2). It does, so the claim is a mass statement; record FAIL for the
   support conclusion unless a support-side input is added.
5. Outcome. PASS: the support-side input is named, lives in a settled cell, and the step is checked against §2 (or,
   in an OPEN cell, the Hecke-stability input is proved; that would be new and goes to the auditor as a result in
   its own right). FAIL: no support-side step, or a mass bound presented as a support bound, or an OPEN cell without
   the named operator.

*Calibration.* Finite-rank objects in the zoo have degree 0 (FF fake Z, P(3^{−s}); D2's P₁(2^{−s})P₂(3^{−s})) or are
graft factors (P_fake(3^{−s}), Z_fake(3^{−s}) inside H and G), not elements of S♯ with positive degree; a mechanism run
on them must stop at "degree 0" (Theorem A, Proof 1–3) and never reach KT-A1's support step. Every positive-degree
zoo object (ζ, DH, EP5, EPQ2, ZP, ZP5, H, G, SH, SYM) has infinite rank; M must not conclude finite rank for any of
them, and in particular must not conclude it from their FE alone. ζ and every ζ_K must pass: ζ has support N (degree
1: the AP of difference 1 is the whole of N), ζ_K has support {N𝔞} of positive density. Its cell: degree 2 at
conductor |D|; for imaginary quadratic K the Γ-factor Γ_R(s)Γ_R(s+1) = Γ_C(s) is of Γ_C-type with k = 1 (polar), so
ζ_{Q(√−3)} (|D| = 3) and ζ_{Q(i)} (|D| = 4) sit in the SETTLED cell q_F ∈ {2, 3, 4} (polar, k = 1, within the A-N1
scope), while imaginary K with |D| > 4 are in the OPEN cell q_F > 4; for real quadratic K the factor is Γ_R(s)², not of
Γ_C-type, so real quadratic ζ_K are in an OPEN cell at every conductor. This is harmless for the calibration because
ζ_K's support is known directly, not through the finite-rank question. KP16's
lifts F_k (support on k-th powers, degree kd) must pass as well: their support exponent 1/k is positive, so no
finite-rank conclusion is available, and a mechanism concluding sparseness beyond κ = 1/k for them is wrong.

*Kills no theorem.* Theorems A, A′₁, A′₂ and Lemma H are theorems and are the test's own content; KP's degree-1
classification, KP 2022's conductor-1 classification and Hecke's converse theorem are theorems used as inputs; the
mass bounds (Proposition C, KP16 (7), C–N Ω) are theorems and are routed, not killed. KT-A1 kills only the claim that
a positive-degree FE, by itself or through its error terms, says anything about the rank of the support outside the
settled cells of the §3 table, and the use of finite-rank support as an input without a named source.

## 8. Lean-like statement (not built)

```
-- Theorem A′₂ (degree 2, conductor 1), conditional on KP22 as an axiom-shaped hypothesis.
structure SelbergSharpData where (d : ℝ) (q : ℝ) (Q : ℝ) (lam mu : List ℂ) (omega : ℂ)
def FiniteRankSupport (a : ℕ → ℂ) (P : Finset ℕ) : Prop :=
  ∀ n, a n ≠ 0 → ∀ p, p.Prime → p ∣ n → p ∈ P
theorem finite_rank_impossible_deg2_cond1
    (F : ℂ → ℂ) (a : ℕ → ℂ) (hF : IsSelbergSharp F a ⟨2, 1, _, _, _, _⟩)
    (KP22 : IsSelbergSharp F a ⟨2, 1, _, _, _, _⟩ →
            (∃ k f, IsCuspFormLevelOne k f ∧ ∀ n, a n = fourierCoeff f n * (n:ℂ)^(-(k-1)/2 : ℂ)) ∨
            (∀ n, a n = (Nat.divisors n).card) ∨
            (∃ u, IsMaassCuspFormLevelOne u ∧ ∀ n, a n = maassCoeff u n))
    (P : Finset ℕ) (hP : FiniteRankSupport a P) : ∀ n ≥ 1, a n = 0
-- proof: Lemma H (the finite-dimensional T_p-stable-space argument) in each branch, p ∉ P, p ≥ 5.
```
Lemma H itself is a statement about a finite-dimensional vector space with an operator and a filtration by
"p-divisibility"; it is formalisable without any modular-forms library. Not attempted (no Lean builds this round).

## 9. What is not established, and reproduction

- Nothing about zeros. Nothing about S♯_d for d ≥ 3, nor for d = 2 outside q_F ∈ {1,2,3,4} (q_F ∈ {2,3,4} also
  only for Γ_C-type factors and integer weight, with FROM MEMORY group-theoretic facts).
- Theorem A′₁ depends on [KP VII] (1.1)–(1.2) (CITED-READ), ultimately on KP VI Theorem 1 (unread). Theorem A′₂
  depends on [KP22] Theorem 1.1 (CITED-READ, unverified) and on standard Hecke theory (CITED-ABS).
- The C–N exponents are CITED-SECOND through [RSV] (Proc. Roy. Soc. Edinburgh A, online 2024 = arXiv 2604.02803);
  the 1961/1962 primaries were not accessible; my stationary-
  phase check of θ is independent and agrees.
- The numerical control proves nothing either way (§6.2 bottom line); its readings are consistent with Theorem A′₁
  in degree 1 and with non-existence in degree 2 at N ≤ 67, and it is blind for the lifted kernel at N ≈ 50–100.
  The mp3 script was stopped after six instances; its remaining rows were not run.
- Conjecture U is a conjecture.

Reproduce: `python3 out/finite_rank_lsq.py` (float, 2 min, BLAS pinned in-script; outputs out/finite_rank_lsq.txt,
.json, out/run2.log); `python3 out/finite_rank_lsq_mp.py` (100 digits, 19 min; out/run_mp.log = out/finite_rank_lsq_mp.txt);
`python3 out/finite_rank_lsq_mp2.py` (120 digits, 13 min to the window-empty assertion at λ = 2π; out/run_mp2.log);
`python3 out/finite_rank_lsq_mp3.py` (120 digits; out/run_mp3.log has the six rows used; the full script runs about
an hour). The .json dumps of the mp scripts fail on mpf serialisation (not fixed; logs are the record).
