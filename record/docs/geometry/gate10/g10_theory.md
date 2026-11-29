# G10 theory: can a correction at the archimedean end of A_Q/Q^× see the phases n^{−iγ}? (2026-10-13)

Agent g10-theory. AI work, not reviewed; no session has audited it. conjecture1_proved = False. Nothing here is progress on RH.
Labels: PROVED (cited and read, or a complete elementary argument here), PROVED-sketch (adapts a cited proof; not checked line by
line), CONJECTURED, SPECULATIVE. Full texts are in `gate10/theory/*.txt` (pdftotext of the arXiv PDFs). Every arXiv ID below was
checked against the arXiv API listing (title and authors) on 2026-10-13. Items marked FROM MEMORY were not checked.

## Verdicts

**T1 (dependence): NO for every term that really belongs to the end. YES only for global objects built from the Q^×-summation map
E, and those fall under T2.**
- Semilocal (finite S): the end term, meaning the H_∞ fixed-point term W_∞ together with the divergent 2h(1) log′Λ, gets
  contributions from q = ±1 only. A prime-phase twist (the dual action of the Bohr torus on S(A_S) ⋊ Γ_S) changes only the W_p,
  p ∈ S. PROVED-sketch, from Connes's proof of Theorem 4.
- In the Λ → ∞ (or t → 0) asymptotics, every coefficient is archimedean. The primes enter at a fixed order Λ⁰ as bulk fixed-point
  terms, or beyond all orders (e^{−(log n)²/4t}). PROVED; the heat-kernel version assumes RH (Connes 2602.04022, Thm 7.3).
- Globally the cutoff formula is open, so the global NO is CONJECTURED. It is the only reading consistent with Connes Thm 5 (below).

**T2 (origin): RESTATEMENT.** Every known term that does depend on the phases goes through E(f)(u) = u^{1/2} Σ_n f(nu), whose
Mellin transform is ζ(½ − is)·f̃(s) (Riemann-Müntz), or through finite Euler products Π_{p∈S} L_p(½ − is). That is the explicit
formula, or the convergent Euler product, re-read. The end has its own geometry: near x_∞ = 0 the space is the Bost-Connes quotient
suspended over R, and the product formula couples x_∞ to every prime there. But this coupling adds no fixed points, so it adds no
term to the trace (§1).

**T3 (sign): NO.** No positivity in the literature has a phase-dependent part. The archimedean Sonin positivity (CC 2006.13771) is
pure Γ_R. The semilocal measure Π|L_v|² is positive for every phase. Theorem 1.1 of CCM 2511.22755 puts zeros on the line by
self-adjointness for any "even-simple" real symmetric form, so it is twist-blind as a sign. The quasi-inner ∞-to-p coupling
(CC 2008.10974) is a modulus effect (§4). The one global sign statement, Connes's Thm 5, is RH itself.

**DH control:** the end expansion exists for DH and vanishes identically, exactly as it does for every non-principal Dirichlet
character. The end cannot tell ζ from DH. The difference lies in the bulk: DH is not an isotypic vector for the compact part Ẑ^×
of C_Q (§5).

**What would have to be new.** Three things together:
1. a term in the Λ → ∞ expansion of the global Tr(Q_Λ U(h)), or of its χ-twisted version, that is supported in the germ of
   A_Q/Q^× along x_∞ = 0;
2. that changes under the dual-action twist;
3. that is not, by construction, the zero side of the Weil distribution.

The one place such a term could live is the Bost-Connes structure of the end (§1). The only invariant of that structure we know,
the partition function Σ χ(n) n^{−β}, sees the phases only for β > 1 (§2c).

## 1. Geometry of the end (Q1)

**Semilocal (PROVED, elementary).** Take S = {∞, p₁, …, p_k} and Γ_S = ±Π p_j^Z. The open set R × Π_j Q_{p_j}^× is Γ_S-stable.
Every orbit meets R × Π Z_{p_j}^× in a {±1}-orbit, so this open set modulo Γ_S is (R × Π Z_{p_j}^×)/{±1}. It contains the generic
points {0} × Π Z_{p_j}^× of H_∞. On it the module is |x| = |x_∞|. So near generic points of H_∞, X_S is a product of the archimedean
line with a fixed compact finite piece, and the cutoff P_Λ cuts the archimedean coordinate only. The primes reach H_∞ only along the
codimension-2 strata H_∞ ∩ H_p. Connes (math/9811068 §VII preamble and Thm 4) shows these orbits contribute nothing to the trace.
Inside the trace, the primes come in through P̂_Λ = F P_Λ F^{−1}: the p-adic Fourier transform moves Z_p^× off the chart, and
returning to the chart costs a factor p^k ∈ Γ_S. Those are the q = ±p^k terms, and they feed W_p. They do not feed the end.

**Global (PROVED, elementary; this corrects the naive picture).** The ideles R × A_f^× are neither open nor of positive measure in
A_Q, so globally there is no product chart. Write x_f = q·y with y ∈ Ẑ. Then the neighbourhood of the end is

  (R × Ẑ)/~ ,  (x_∞, y) ~ (n x_∞, n y) for n ∈ N^× (with inverses where they stay in Ẑ), modulo ±1,

and the stratum itself is H_∞ = A_f/Q^× = Ẑ/N^×, the Bost-Connes quotient. The product formula |n|_∞·|n|_f = 1 is exactly this
identification. Stretching x_∞ by n is paid for by y ↦ ny shrinking p-adically. By Borel-Cantelli (Σ 1/p = ∞), a Haar-typical
y ∈ Ẑ has y_p ∈ pZ_p for infinitely many p, so a typical point near the end is identified with infinitely many points of smaller
|x_∞|. **So yes: near the end the Q^× quotient couples x_∞ to all primes at once, and the end is not a product.** For the trace,
however, only isotropy matters. A generic point of H_∞, unit or not, has isotropy R^× embedded at ∞ (Connes §VI (5)-(7)). Larger
isotropy R^× × Q_p^× occurs only on H_∞ ∩ H_p. The N^× identifications create no fixed points. So in the Lefschetz picture the
coupling at the end is topological (non-Hausdorff orbit closures) and contributes no term. (SPECULATIVE: this is the precise sense
in which "the end is the BC system". CCM math/0703392 obtains A_Q/Q^× as the dual of the BC endomotive, FROM MEMORY.)

The survey 2602.04022 Thm 7.2 (read) says the same at the level of sheaves. S(A_S) ⋊ Z_S^× is the sheaf O ⋊ G_m over Spec Z.
Its stalk at the generic point is S(A_Q) ⋊ Q^×. **Its global sections are S(R) ⋊ {±1}: the archimedean place alone.** The prime-phase
twist acts on the sections Z_S^× over S^c. It acts on the global sections only through χ(−1).

## 2. The global cutoff (Q2)

**(a) What is proved.**
- Connes math/9811068 Thm 4 (read, §VII): for finite S, Tr(R_Λ U(h)) = 2h(1) log′Λ + Σ_{v∈S} ∫′ h(u^{−1})/|1 − u| d*u + o(1),
  and the error is O(Λ^{−N}) (Lemma 2). Gate 3 checked this at S = {∞} to 2e−7.
- The global analogue (16) is "left open". In positive characteristic, Thm 5 proves that (16) is EQUIVALENT to RH for all Hecke
  L-functions.
- For Q, §VIII asserts that ψ ↦ ψ ⊗ 1_R (prolate functions at ∞) gives "the analogue of Lemma 1, Theorem 5, and Lemma 3", without
  a separate proof.
- Meyer math/0311468 (read, intro and §5 outline) avoids the cutoff altogether. He uses nuclear spaces and S(C_K)_{><}, which
  imposes growth conditions at the two ends |x| → 0 and |x| → ∞ of C_K. His character is exactly Weil's distribution. Positivity is
  equivalent to GRH, and he says plainly that he could not do Connes's geometric computation.
- 2020-2026 (all papers listed below): no paper proves a global cutoff expansion or computes terms beyond
  2h(1) log Λ + Σ W_v + o(1). The later work is semilocal or infrared/ultraviolet.

**(b) Where the zeros appear: the absorption picture, which is category (a).** Connes Lemma 3 (positive characteristic, read)
gives, unconditionally, Tr((S_Λ − Q′_Λ)V(f)) → Σ_ρ ∫ f̂ dμ_ρ, where μ_ρ is the harmonic measure of ρ relative to the critical
line. The missing vectors are η_z(n) ∝ z^n on |n| ≤ N. When |z| ≠ 1 (an off-line zero) η_z is **exponentially localised at the
cutoff ends |g| ≈ Λ^{±1}**. When |z| = 1 it is spread out. So the end does "see" off-line zeros, as modes localised at the end with
the zero's own phase. That is T1-yes for the end of the cutoff interval in C_K. It is pure category (a), though: the modes are cut
out by the conditions ∫ ξ χ |x|^ρ = 0 at the zeros (Lemma 3 (28), from Weil's Riemann-Roch). The deviation of the global trace
from (16) is Σ_ρ [f̂(ρ) − ∫ f̂ dμ_ρ]. It vanishes iff all zeros are on the line. This is the explicit formula, not new.

The same holds at ∞ in Connes's N(E) computation (§VIII (34)-(44)). The smooth term ⟨N(E)⟩ is the failure of E to be surjective,
a twist-invariant Γ_R quantity. "7/8 + N_osc(E)", which carries the phases through arg ζ, is "what the trace formula is doing":
the explicit formula.

**(c) Terms by category.**

| term in the cutoff trace | category | twist (T1) | origin (T2) |
|---|---|---|---|
| 2h(1) log′Λ (volume of the cutoff interval, both ends) | (c) | invariant | module only |
| W_∞: transverse weight at H_∞ plus the finite part ψ(¼) − log π | (c) | invariant (only q = ±1) | local Γ_R |
| W_p, p ∈ S | bulk H_p fixed points | changes (χ(p)^k) | local, at H_p, not at the end |
| global deviation from (16): Σ_ρ [f̂(ρ) − ∫ f̂ dμ_ρ] | (a) | changes | zero side: the explicit formula |
| Poisson end expansion of E(f) as u → 0 (below) | (c) | invariant across Hecke χ | Tate/Poisson |
| BC partition function Σ χ(n) n^{−β} (below) | (b)? | changes | convergent Dirichlet series, β > 1 |

*The end expansion of E (PROVED, Poisson).* For even Schwartz f,

  E(f)(u) = ½ u^{−1/2} f̂(0) − ½ u^{1/2} f(0) + O(u^∞)  as u → 0.

This holds for φ ⊗ f with any φ ∈ S(A_f): the coefficients become φ̂(0) f̂(0) and φ(0) f(0). This is Meyer's statement that π₊ is
two-dimensional with spectrum the two poles. **At the end of C_Q the global object has exactly two terms, the poles. The zeros never
appear in the end expansion; they appear only in the cokernel.**

Under a Hecke twist the expansion changes only discretely (poles present iff χ is trivial). Under a non-Hecke dual-action twist,
Σ χ(n) f(nu) has no such expansion. It would need Fourier quasi-invariance of the twisted Dirac comb Σ χ(q) δ_q, i.e. a functional
equation. By the degree-1 Selberg-class classification (Kaczorowski-Perelli, FROM MEMORY) that forces χ to be Hecke. So T1 holds
here only in a degenerate sense: the end of the twisted object stops being regular, and it carries no γ-information.

*Twisted semilocal cutoff (PROVED-sketch).* Let χ be a character of Γ_S. Complete S(A_S) for Σ_q χ(q)⟨f, U(q)f⟩, the L² sections
of the flat bundle with holonomy χ; this is positive. Then F(U(q)f) = U(q^{−1})F f, so F is unitary from L²_χ̄ to L²_χ, and
R_Λ = F P_Λ F^{−1} P_Λ acts on L²_χ. The trace is Σ_q χ(q) I_q. Choose f supported where |g_p| = 1 for all finite p ∈ S. Then, as in
Connes (32)-(34), only q = ±1 meet k_∞^× and only q = ±p^k meet k_p^×. Hence

  Tr_χ(R_Λ U(f)) = 2 log′Λ·(f(1) + χ(−1) f(−1)) + W_∞(f) + Σ_{p∈S} log p Σ_k χ(p)^k (…) + o(1).

**The end is untouched.** Equivalently, measure-theoretically the twist conjugates the p-adic Fourier transforms by an unramified
ω_p with ω_p(p) = χ(p), and leaves F_∞ fixed.

*(b)-candidate: the BC partition function (elementary; its role is SPECULATIVE).* The germ in §1 is (R × Ẑ) ⋊ N^×. The dual action
puts χ(n) on the N^× arrows, so the germ itself does change with χ. Its natural invariant, the BC partition function
Tr(χ(N) e^{−βH}) = Σ χ(n) n^{−β}, depends on the phases. It is defined only for β > 1, which is the σ = 1 observation of gate 3.
Reaching β = ½ + iγ needs continuation, which is the functional equation, which is the explicit formula. BC's phase transition at
β = 1 (Bost-Connes 1995, FROM MEMORY) is exactly where the end stops being an honest trace.

## 3. Semilocal versus global (Q3)

- **Archimedean term as primes are added (PROVED).** Connes Thm 4: W_∞ is the same distribution for every finite S ∋ ∞. CCM
  2310.18423 Thm 2 (read): θ_S induces a hilbertian isomorphism from the Sonin space S_λ(R) to S_λ(X_S) for every S. The end object
  (functions that vanish, together with their Fourier transform, on |x| ≤ λ) is S-stable as a topological vector space. CC
  2008.10974 Thm (ii) (read): the semilocal Sonin spaces form an inductive system under multiplication by Π(1 − p^{−z}).
- **What does change with S, and with the phases (PROVED, CCM Prop 4.1-4.2, read).** The cyclic pair (scaling, ξ_S) has spectral
  measure dm_S(s) = |Π_{v∈S} L_v(½ − is)|² ds. The reason is the end chart's Q^×-normalisation, η_S(f)(u) = Σ_{γ∈Γ₊∩Z} f(γu), whose
  Mellin transform is Π_p L_p(½ − is)·f̃. Under the twist, |1 − χ(p) p^{−1/2+is}|^{−2} changes with χ(p). So the semilocal Hilbert
  METRIC on the end object, along with the Hermite/prolate Jacobi matrices built from it (2403.01247: q-series in 1/p), depends on
  the phases. Two limits on this:
  - T2: it is the finite Euler product on the critical line.
  - T3: |·|² ≥ 0 for every phase. As S → Q it does not converge: |ζ(½ + is)|² is not the Euler product.
- **∞-p coupling (PROVED for χ = 1, CC 2008.10974 Thm 4.1, read).** The ratio ρ_p = (1 − p^{z−1})/(1 − p^{−z}) is NOT quasi-inner
  (Fact 3.6), but ρ_∞ ρ_p is. The proof splits ρ_∞ by Gauss multiplication so that one factor absorbs each prime. This is the one
  genuine place in the literature where the archimedean factor must interact with each prime. Its mechanism is the decay of
  |Γ| ~ e^{−π|t|/4} on Re z = 0, which absorbs ρ_p's poles at (2πi/log p)Z. **CONJECTURED twist-invariant:** χ(p) moves those poles
  vertically along Re z = 0, and the estimates (Lemma 4.2) are uniform in t. A modulus effect, again.

## 4. Sign (Q4)

- CC 2006.13771 Thm 1 (read): W_∞(g ∗ g*) ≥ Tr(ϑ(g) S ϑ(g)*) for supp g ⊂ [2^{−1/2}, 2^{1/2}]. No primes are involved; pure Γ_R.
  The authors say the ingredients "make sense" semilocally, but no semilocal positivity theorem exists.
- CC 2106.01715 Thm 1.1 (read): the scaling spectrum on (Σ_μ E(S₀^ev))^⊥ is exactly the zeros on the critical line. It is real
  by unitarity of rotations, sees only critical zeros, and carries no sign. Its numerics show the sign of QW_λ is sensitive to
  moving p by 10^{−3}. That is a modulus (log p) sensitivity, not a phase sensitivity.
- CCM 2511.22755 Thm 1.1 and Def 5.3 (read): the zeros of ξ̂ are real whenever the truncated form is even-simple. The sign comes
  from self-adjointness (Carathéodory-Fejér), not from the arithmetic. For real twists χ(p) = ±1 the form stays real symmetric and
  the theorem applies verbatim, so the twisted approximants are also on the line. CONJECTURED for complex χ, with the evenness
  replaced by γ composed with conjugation. Position: yes. Phase-dependent sign: no. The LY-1 pattern again.
- Connes Thm 5: the global formula (16), in effect the sign of the end deficiency ∆_Λ ≥ 0 (24)-(25), is equivalent to RH. That is
  RH by construction.

## 5. Davenport-Heilbronn (Q5)

DH = Σ a(n) n^{−s} with a periodic mod 5, a(0) = 0 and mean 0. Take φ_DH = Σ_a a(a)·1_{a+5Ẑ} ∈ S(A_f). Then E(φ_DH ⊗ f) is defined,
its Mellin transform is DH(½ − is)·f̃, and the end expansion of §2 holds with both coefficients zero (φ(0) = φ̂(0) = 0). It is
identical to the expansion for L(χ, s) with χ mod 5 non-principal. **The end exists for DH and does not distinguish it.**

Where it breaks: DH is not a twist, because a is not multiplicative, so it is not a character of N^×. And φ_DH is not isotypic for
Ẑ^×: it mixes χ and χ̄ mod 5 with complex weights. The C_Q-spectral objects (Connes's trace, Meyer's π) see L(χ, s) and L(χ̄, s)
separately and never see DH's zeros. The Euler product is isotypy under the compact part of C_Q, which is a bulk property, not an
end property. The ζ-versus-DH difference is invisible at the end and visible only in the bulk representation, which carries no sign.

## 6. Precise obstruction

Three facts, each PROVED in the semilocal case, together force the verdict.

**(i) The end contributes only through isotropy R^× at ∞.** The BC-type N^× coupling near x_∞ = 0 makes no fixed points, so no
trace term can be supported there except the Γ_R one.

**(ii) The Λ-asymptotics are prime-blind to all orders.** Primes are Λ⁰ bulk constants at H_p, or O(e^{−c/t}) in heat language.

**(iii) Every phase-dependent object factors through E, i.e. through ζ·f̃ or Π L_p.** These are:
- Connes's absorption deficit;
- CCM's dm_S;
- ζ-cycles;
- the zeta spectral triples;
- the BC partition function.

The end of the global object has exactly the two pole terms (Meyer).

A new result would have to break (i) or (ii). It would need a regularisation at the end whose finite part depends on the N^×
holonomy χ at a fixed order in Λ, and whose sign does not reduce to ∆_Λ ≥ 0. Nothing in the literature does this. The candidate
invariant of the end germ that we know (the twisted BC partition function) exists only for β > 1. This matches e9's
characteristic-one prediction (gate 9): the end constant ψ(¼) − log π is a modulus, and every end term computed here is a modulus
or a pole.

## Citations (arXiv listings checked 2026-10-13; PDFs and text in gate10/theory/)

Read in the parts cited above: Connes math/9811068; Meyer math/0311468; CC 2006.13771, 2106.01715, 2008.10974; CCM 2310.18423 (its
title is "Zeta zeros and prolate wave operators"), 2511.22755; Connes 2602.04022. Abstracts only: CC 2207.10419, 2403.01247.
FROM MEMORY: Bost-Connes (Selecta 1995), CCM math/0703392 (content), Kaczorowski-Perelli.
