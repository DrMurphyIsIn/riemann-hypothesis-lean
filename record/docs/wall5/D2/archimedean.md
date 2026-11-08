# WALL-5 / D2: the archimedean place and the function-field / Q asymmetry

2026-10-15. Track D2 of WALL-5 (lead: session e4; auditor: bb). All AI work, same-session, unreviewed.
conjecture1_proved = False. This is not progress on RH.

Inputs read:
- PLAN.md and LEAD_NOTES.md N4;
- wall3/E/fe.md §3.3 and "Review applied" (the genus-2 FF fake, q = 3, P = 1 − 2T + 9T² − 6T³ + 9T⁴);
- obstruction/paper.tex §§3, 4.7 (Gate 10), 8 (KT1–KT19);
- wall4/S/selberg.md, in full. It landed during this track. I use its axiom list, its ZP object and its §1.3 table,
  and I do not repeat its audit.

Primary sources read (in wall4/S/refs):
- Kaczorowski–Perelli, Annals 173 (2011) [KP VII], pp. 1397–1400 and 1440–41;
- Kaczorowski–Perelli, arXiv 1506.07630 [KP16], §§1–3;
- Perelli, arXiv 1605.02354 [Pe16], §§3.1–3.3;
- Zheng's survey, Example 10.

Not read (CITED-SECOND, through the sources above):
- KP I (Acta Math. 1999);
- Conrey–Ghosh (Duke 1993);
- KP, "A remark on solutions of functional equations of Riemann's type" (2004);
- Selberg (Amalfi 1992).

Labels: PROVED (here, elementary, with the proof given); CITED-READ (I read the statement in the source named);
CITED-SECOND; FROM MEMORY; COMPUTED (script and output named); CONJECTURED.

## 0. Target, stated up front, and the bug rule

Suppose a statement says "archimedean Γ-factor + the S axioms ⇒ RH". Then it is GRH for S, and that includes GRH for
every Dirichlet L-function (S §1.4). Any such statement found here is a BUG to hunt. None arose.

**Weaker target (what this track actually tries to do):** make N4 precise as a statement about *which objects* an
archimedean Γ-factor excludes, and about nothing else.
- What does positive degree force on the frequency set, the almost-periodicity class and the zero counts?
- Do the FF fakes lack exactly that?
- Is the Γ-factor necessary (or merely sufficient) for excluding them?

None of this says where any zero of any object in S lies.

## 1. Summary

1. **Theorem A (PROVED, elementary; §2.1; the lattice argument is due to session bb, written out in full there). Periodicity forces degree 0.**
   - Let F ≢ 0 be meromorphic on C with an FE of Selberg type: Q^s ∏Γ(λ_j s + μ_j) F(s) = ω · conj of the same at 1 − s̄.
     Here λ_j > 0 and the μ_j ∈ C are arbitrary.
   - If F(s + iT0) ≡ F(s) for some T0 > 0, then d = 2Σλ_j = 0.
   - So Beurling systems with all norms in q^N, Dirichlet series in p^{−s} alone, and every FF zeta, L-polynomial or
     fake admit no Γ-factor of positive degree. N4's conjecture is TRUE in its rank-1 form.
2. **Theorem A′ (PROVED; §2.2).** Suppose F is Besicovitch-B² almost periodic on two symmetric lines Re s = σ and
   1 − σ, with σ ≠ 1/2, with a finite mean square on the left line and a positive mean square on the right one. Then
   d = 0.
   - **Role, stated plainly (bb review).** A′ is the contrapositive of "Lemma S + Parseval". Its left-line hypothesis
     (bounded mean square on σ < 1/2) IS the unproved part of N5 for every object of rank ≥ 2. The only known way to
     get it is absolute convergence on that line, which is B1/B2. So A′ adds nothing to N5 beyond B1/B2.
   - Combined with "S♯₀ = Dirichlet polynomials" (Kaczorowski–Perelli, Acta Math. 182 (1999) [KP I]; CITED-SECOND via
     KP16 p. 2 and Zaghloul 1903.06145 Thm 1, read by bb), this gives, inside S♯:
     **d = 0 ⇔ Dirichlet polynomial ⇔ almost periodic on some symmetric pair of lines.**
   - Periodicity is the rank-1 special case. It is NOT equivalent to degree 0: P1(2^{−s})P2(3^{−s}) is degree 0 and
     only quasi-periodic.
   - COMPUTED: at σ = −1/2 the mean square over [T, 2T] grows with slope 2.00 (ζ, DH, H), 4.00 (EP5) and 0.00 (FF fake,
     true curve), against the predicted 2d.
3. **Theorem B (PROVED; §2.3). Infinitely many Q-independent frequencies.**
   - **In S:** a nonconstant F ∈ S has infinitely many primes in its support. This needs only axiom (v), or (iv), plus
     the FE.
   - **In S♯₁:** the same holds, from the α-periodicity of the linear twist (KP spectrum theorem, CITED-READ in
     KP VII and Pe16).
   - **In S♯_d for d ≥ 2, with no coefficient bound:** OPEN. Finite rank forces max_{n≤x}|a(n)| ≥ x^{1/2+1/(2d)−ε}
     along a sequence (KP16 (7)); closing it needs a coefficient bound or a lower bound on the number of nonzero
     coefficients, and neither is known.
3a. **Finite rank r ≥ 2 (§2.4; the lead's N5 and bb's C–N route).**
   - **N5-M (PROVED):** finite rank + positive-degree Γ-FE is impossible IF the r-variable function f continues
     meromorphically to a neighbourhood of a torus T_σ0, σ0 ≪ 0. Corollary: no finite Euler product with rational local
     factors (e.g. ∏(1 − p_j^{−s})^{−1}) has a positive-degree Γ-FE.
   - Without that hypothesis, the same argument shows only this: f has no bounded continuation along a neighbourhood of
     any radial segment from the convergence domain to T_σ0. So N5 is OPEN exactly as question (Q-N5) of §2.4
     (bb's natural-boundary objection is the real gap).
   - **Proposition C (SOUND per bb; elementary, presumably classical; any real frequencies):** a positive-degree FE
     Δ(s)φ(s) = Δ(δ−s)ψ(δ−s) (δ the reflection centre, d = 2A) forces σ_a(φ) + σ_a(ψ) ≥ δ. Self-dual this is
     σ_a ≥ 1/2, weaker than KP16 (7).
   - **The S♯ statement, credited to KP16 eq. (7) (σ_a ≥ 1/2 + 1/(2d), CITED-READ):** with coefficient exponent
     c := limsup log|a(n)|/log n and support exponent κ := limsup log N(X)/log X, an F ∈ S♯_d needs
     c + κ ≥ 1/2 + 1/(2d). Finite rank is κ = 0. So "positive degree ⇒ infinite rank" holds whenever
     c < 1/2 + 1/(2d) (in particular under Ramanujan).
   - **The C–N counting route cannot close the rest as proposed:** FE theory gives coefficient MASS lower bounds, which a
     sparse support with large coefficients satisfies. The missing step is an FE-derived lower bound on the SUPPORT
     count (an uncertainty principle). C–N and Bochner primaries were not accessible (paywalled): their exponents are
     FROM MEMORY and not relied on.
4. **N4's "necessary" half is FALSE as stated (§3.1, PROVED).** The FF fakes are excluded by four independent
   properties. Any ONE of them suffices, and the Γ-factor is only one of them:
   - (a) positive degree (Theorem A);
   - (b) a single pole, axiom (ii), or Beurling (R): a periodic function with a pole at 1 has poles at
     1 + 2πik/log q (PROVED, gap argument for (R));
   - (c) Selberg's ϑ < 1/2 read over the rational primes. A Dirichlet polynomial in p^{−s} has ϑ ≥ 1/2 (S §3.2;
     Perelli's remark that ϑ < 1/2 "rules out from S all non-trivial Dirichlet polynomials", CITED-READ Pe16 p. 15);
   - (d) Q-independence of the log-norms.

   So "FF fakes refute anything not using Γ" is wrong. They refute only mechanisms that use none of (a)–(d). Within S,
   positive degree is not even an independent axiom: S₀ = {1} (Conrey–Ghosh, CITED-READ in KP VII / Pe16).
5. **The Γ-factor does not exclude periodic ZERO SETS (§3.2, PROVED + COMPUTED).**
   - Take H(s) = ζ(s)·P_fake(3^{−s}), the bb-verified genus-2 fake grafted on as the Euler factor at 3. It has:
     - Γ_R(s), d = 1, conductor 81;
     - an exact FE;
     - integer coefficients with |a(n)| ≤ 11 (Ramanujan);
     - one pole;
     - an Euler product over all rational primes.
   - It violates only ϑ < 1/2 (ϑ = 0.874792). Its off-line zeros are exactly periodic, at 0.874792 + i(1.184895 +
     5.719202k).
   - H is a variant of S's ZP (S §3.2), with E's fake as the local factor. It is not a new refuter.
   - Exclusion of periodic zeros inside an L-function with a Γ-factor is the job of ϑ < 1/2, not of Γ.
6. **What the Γ-factor actually contributes (§4).** DH and L(s, χ₅) (χ₅ odd) have literally the same γ(s) and Q.
   So anything that depends only on the Γ-factor is DH-shared; no enumeration of invariants is needed. That fits
   Gate 10 (O43–O47).
   - (i) It excludes globally almost periodic objects (Theorems A and A′).
   - (ii) It sets the counting scale N(T) ~ (d/2π) T log T against ≍ T in degree 0. COMPUTED: the FF fake has 0
     on-line zeros at all heights; ζ/DH/EP5 on-line density grows like log t.
   - (iii) Hardy-type on-line zeros: known for d ≤ 2 under mild coefficient conditions, and only conditionally for
     d > 2 (CITED-SECOND via bb: Mukhopadhyay–Rajkumar–Srinivas, arXiv 0804.0715). The phase speed of χ does not by
     itself force sign changes; mean-value input is needed.
   - (iv) KP rigidity:
     - the degree classification below 2;
     - σ_a ≥ 1/2 + 1/(2d) and 1/2 − 1/(2d) ≤ σ_c;
     - the spectrum theorem.

     All of it is CITED-READ, and all of it needs **integer** frequencies. With general frequencies "every functional
     equation … has uncountably many linearly independent solutions" (KP VII p. 1398, citing KP 2004).
   - (v) A sharp reformulation: **in degree 0 the empty step is free; positive degree is what makes it a problem.**
     u.a.p. ⇒ "no zeros or ≫ T zeros" (KT15(b)), so in degree 0 density ⇒ empty on open sub-strips. Positive degree
     pushes the u.a.p. half-plane to σ ≥ σ_u. For F ∈ S that is σ_u = σ_a ≥ 1/2 + 1/(2d) (KP16, CITED-READ), so it never
     reaches the line.
7. **Verdict: N4 is SPLIT.**
   - The frequency theorem: **GO** (A, A′, B; PROVED; partly classical). Finite rank: GO under a coefficient bound
     (Proposition C) or under meromorphic continuation of f (N5-M); OPEN in general, reduced to (Q-N5).
   - "Γ is necessary": **NO as a verdict on N4's argument only.** The FF fakes are redundantly excluded, so they do
     not establish necessity. This is not evidence that Γ-free mechanisms survive: TW (FE-free; conditional on RH)
     already refutes them.
   - "Γ is not sufficient": **YES**, already shown by DH and EP5 (KT4, KT12). H, a variant of S's ZP, adds only
     this: the Euler product over all primes and integer coefficients are kept, while ϑ < 1/2 is still broken and
     density still fails.
   - "The archimedean place's only contribution to the empty step is excluding periodic fakes": the exclusion is not
     unique to it, and it does other things (the T log T count; on-line zeros for d ≤ 2; jointly with a mean-square
     bound, the off-line-proportion rung; KP rigidity jointly with integrality). The simple support: DH and L(s, χ₅)
     have identical Γ-factors, so anything purely archimedean is DH-shared and cannot by itself do the empty step.
   - Kill tests (§6): KT30 (re-scoped; confirmed by the lead). D2's former local-graft proposal is merged into S's KT26
     as a calibration addendum; its provisional number is retired (KT31–35 now belong to D1).

## 2. Frequencies and degree

Notation:
- F(s) = Σ a(n) n^{−s}, or a general Dirichlet series.
- Φ(s) = Q^s γ(s) F(s), with γ(s) = ∏_{j≤r} Γ(λ_j s + μ_j).
- The FE is Φ(s) = ω Φ̄(1 − s), where f̄(s) := conj f(s̄).
- d = 2Σλ_j.
- Rearranged:

      F(s) = ω G(s) F̄(1 − s),   G(s) = Q^{1−2s} γ̄(1 − s)/γ(s).

**Lemma S (PROVED; Stirling).** For fixed σ and |t| → ∞,

    |G(σ + it)| = (Q² ∏_j (λ_j|t|)^{2λ_j})^{1/2 − σ} (1 + o(1)).

*Proof.* Use log|Γ(x + iy)| = (x − 1/2) log|y| − π|y|/2 + ½ log 2π + O(1/|y|) for bounded x.
- The numerator factor Γ(λ_j(1−σ) + μ̄_j − iλ_j t) and the denominator factor Γ(λ_jσ + μ_j + iλ_j t) have imaginary
  parts −(λ_j t + Im μ_j) and +(λ_j t + Im μ_j). These have the same modulus, so the exponential terms cancel.
- The real parts differ by λ_j(1 − 2σ), and the Re μ_j cancel.
- Hence |G| ≍ |t|^{d(1/2−σ)}. No condition on μ_j is needed. ∎

### 2.1 Theorem A: the lattice case, periodic ⇒ degree 0 (PROVED, elementary; argument due to session bb)

This is the track's item-1 result. The lattice argument (Proof 1) is bb's own, so bb's review of it is not an
independent audit (bb found it SOUND and faithful). Proof 2 is D2's variant; Proof 3 is the referee's (bb's)
Stirling-free argument.

**Hypotheses.**
- (H1) F(s) = Σ_{k≥0} c_k q^{−ks}, with q > 1, converges absolutely for σ > σ_a. Write k0 for the least k with c_k ≠ 0,
  so F ≢ 0.
  - Any rank-1 frequency set, i.e. frequencies in log λ0 + (log q)N, reduces to this after multiplying by λ0^s.
  - Ordinary Dirichlet series supported on {p^k} and Beurling ζ_P with all norms in q^N are of this form.
- (H2) F continues meromorphically to C.
- (H3) Φ(s) := Q^s γ(s) F(s) = ω Φ̄(1 − s), with:
  - Q > 0 and |ω| = 1;
  - γ(s) = ∏_{j≤r} Γ(λ_j s + μ_j), λ_j > 0, and μ_j ∈ C arbitrary (Re μ_j ≥ 0 is not needed);
  - f̄(s) := conj f(s̄).
- No Euler product, Ramanujan bound, conductor condition, pole-count condition or finite-order condition is used.

**Conclusion.** r = 0, i.e. d = 2Σλ_j = 0. The FE is then the degree-0 relation Q^s F(s) = ωQ^{1−s}F̄(1−s).

**Proof 1 (bb's, written out).**
1. *Periodicity continues.* On σ > σ_a, F(s + 2πi/log q) = F(s) term by term. Both sides are meromorphic on C (H2) and
   agree on a half-plane, so they agree on C (identity theorem). Write T0 = 2π/log q.
2. *Boundedness on a pole-free line.* The poles of F form a discrete, T0-periodic set, so their set of real parts E is
   countable. Fix σ0 ∉ E. On the compact segment {σ0 + it : 0 ≤ t ≤ T0}, F is
   continuous, hence |F| ≤ M. By periodicity, |F(σ0 + it)| ≤ M for all t ∈ R.
3. *A lower bound for the reflected side.* Choose σ0 ∉ E with u := 1 − σ0 > max(σ_a, 0) large. Then F̄(u − it) =
   Σ conj(c_k) q^{−k(u−it)} converges absolutely, and
   |F̄(u − it)| ≥ |c_{k0}| q^{−k0 u} − Σ_{k>k0} |c_k| q^{−ku} = q^{−k0 u}(|c_{k0}| − Σ_{k>k0}|c_k| q^{−(k−k0)u}).
   The bracket tends to |c_{k0}| > 0 as u → ∞, by dominated convergence against the absolutely convergent series at any
   u1 > σ_a. So for u ≥ u*, |F̄(u − it)| ≥ c := ½|c_{k0}|q^{−k0 u} > 0, uniformly in t.
4. *The exact Stirling statement used.* For fixed x ∈ R, Im-part y → ±∞ and fixed complex shift:
   log|Γ(x + iy)| = (x − ½) log|y| − (π/2)|y| + ½ log 2π + O(1/|y|) (DLMF 5.11.9; uniform for x in compacts).
   Apply it to each factor of G(s) := Q^{1−2s} γ̄(1 − s)/γ(s) on the line s = σ0 + it, |t| ≥ t1. Then (Lemma S)
   |G(σ0 + it)| = C(σ0) |t|^{d(1/2 − σ0)} (1 + o(1)), with C(σ0) = Q^{1−2σ0} ∏ λ_j^{λ_j(1−2σ0)} > 0.
   - The imaginary parts of the numerator and denominator arguments are −(λ_j t + Im μ_j) and +(λ_j t + Im μ_j), of
     equal modulus, so the (π/2)|y| terms cancel exactly (bb). The O(1/|y|) terms are o(1). Hence
     |G| ≥ c'|t|^{d(1/2−σ0)} for |t| ≥ t1.
   - The poles of γ(s) and γ̄(1−s) lie on the finitely many horizontal lines Im s = −Im μ_j/λ_j, so G is holomorphic and
     non-zero on the line for |t| ≥ t1.
5. *Contradiction.* From (H3), F(s) = ω G(s) F̄(1 − s). On the line, for |t| ≥ t1:
   M ≥ |F(σ0 + it)| = |G(σ0 + it)| |F̄(1 − σ0 − it)| ≥ c' c |t|^{d(1/2 − σ0)}.
   Since σ0 < 0 < 1/2, the right side → ∞ if d > 0. So d = 0, i.e. r = 0. ∎

**Proof 2 (variant; same hypotheses with (H1) weakened to "F ≢ 0 meromorphic and iT0-periodic").**
1. F̄(1 − s) is also iT0-periodic, so G = F/(ωF̄(1−·)) is a periodic meromorphic function.
2. The zeros and poles of F and of F̄(1−·) form a discrete set. Its set of real parts is countable, so choose σ < 1/2
   outside it.
3. Then |G(σ + it)| is continuous, positive and T0-periodic in t, hence bounded above and below on R.
4. Lemma S gives |G(σ + it)| ≍ |t|^{d(1/2−σ)} → ∞ if d > 0. Contradiction. ∎

**Proof 3 (the referee's, bb; Stirling-free; F ≢ 0 meromorphic and iT0-periodic).** G = Q^{1−2s}γ̄(1−s)/γ(s) has
poles at s = 1 + (k + μ̄_j)/λ_j, k ∈ N. For large k they are not cancelled, since γ(s) has no poles with large real
part. So if r ≥ 1, G has infinitely many poles, all on finitely many horizontal lines. But G = F/(ωF̄(1−·)) is
iT0-periodic, so its pole set is iT0-invariant and cannot lie on finitely many horizontal lines unless empty.
Contradiction; so r = 0. ∎ (bb COMPUTED: Γ((1−s)/2)/Γ(s/2) has a pole at s = 3, while at 3 + 2πi/log 3 its modulus
is 0.067.)

Proof 1 uses the Dirichlet-series structure only for the leading-term lower bound; the "every meromorphic object"
claim rests on Proofs 2 and 3. Proof 2 needs no Dirichlet series
at all. Both use rank 1 essentially in step 1: in rank 1, continuation of F in s IS continuation of the one-variable
function f(z) = Σ c_k z^k to C* (z = q^{−s}), so the periodicity survives continuation. That is exactly what fails in
rank ≥ 2 (see §2.4 below).

*Remarks.*
- (a) The conductor is unconstrained. In degree 0, G = ωQ^{1−2s} is periodic iff Q^{2iT0} = 1. This is the FF case:
  Q = q^{g−1} for Z and q^g for P, and T0 = 2π/log q.
- (b) HEURISTIC (not a proof as stated): by counting, a periodic F has ≍ T zeros in a vertical strip, while a
  degree-d FE forces (d/2π)T log T. Making this rigorous needs Riemann–von Mangoldt, i.e. finite order and a
  convergent series somewhere. It is the "end term counts zeros" of O47 in one line.
- (c) It applies to objects outside S♯ that have infinitely many poles. That covers the full FF zeta
  Z = P/((1−T)(1−qT)), and Beurling ζ_P with norms q^d of multiplicity n_d.
  - **Corollary (PROVED):** no Beurling system with all norms in q^N, and no Dirichlet series supported on {p^k},
    satisfies any FE with a Γ-factor of positive degree.
  - This disposes of PLAN examples 2(b) and 2(c) in rank 1.

### 2.2 Theorem A′: almost periodic on a symmetric pair ⇒ degree 0 (PROVED)

*Statement.* Let σ < 1/2. Suppose:
- M(|F(σ + it)|²) := lim sup (1/T)∫_T^{2T} |F(σ+it)|² dt < ∞;
- F̄(1 − σ − it) is B²-almost periodic with positive mean square.

Then d = 0. This holds in particular if F is B²-a.p. with nonzero Bohr–Fourier spectrum on both lines.

*What A′ does and does not do (bb review).* The right-line hypothesis is automatic whenever 1 − σ > σ_a. The
left-line hypothesis is the whole content, and for d > 0 it is exactly what Lemma S forbids, so A′ is the
contrapositive of "Lemma S + Parseval". For a finite-rank frequency set the left-line hypothesis is NOT automatic:
left of absolute convergence F's values come from continuation in s, not from f on the Kronecker torus, and
Estermann-type natural boundaries show f need not continue. So A′ does not advance N5; its only route onto a left line
is absolute convergence there, which is B1/B2.

*Proof.* By the FE and Lemma S,

    (1/T)∫_T^{2T}|F(σ+it)|² dt ≍ T^{d(1−2σ)} · (1/T)∫_T^{2T}|F̄(1−σ−it)|² dt.

The second mean tends to Σ|c_λ|² > 0 by Besicovitch–Parseval. So the left side tends to ∞ if d > 0. ∎

**Corollary A′.1 (PROVED given CITED-READ).** For F ∈ S♯ the following are equivalent:
- (1) d_F = 0;
- (2) F is a Dirichlet polynomial;
- (3) F is B²-a.p. with positive mean square on some symmetric pair of lines.

(2) ⇒ (3) is trivial. (1) ⇔ (2) is Kaczorowski–Perelli, Acta Math. 182 (1999) 207–241 [KP I]: F ∈ S♯₀(q, ω) ⇒
q ∈ N and F = Σ_{n|q} a(n)n^{−s}, and V♯₀(q, ω) is a real vector space of dimension d(q). (CITED-SECOND: the
statement is read in KP16 p. 2, and in Zaghloul 1903.06145 Thm 1 by bb; KP I itself unread.) (3) ⇒ (1) is A′.
The equivalence is stated inside S♯ only.

**Structure of S♯₀ (PROVED from (2)).** Write F = Σ a(n)n^{−s}, a finite sum. Match the terms Q^s n^{−s} against
Q^{1−s} m^{s−1}. This forces nm = Q² =: q_F ∈ N and

    a(n) = ω · conj a(q_F/n) · n/√q_F,   so supp a ⊆ {n : n | q_F}.

- The FF fake's numerator P(3^{−s}) is an element of S♯₀ with q_F = 81. The check: a(1) = a(81)/9 = 1, and
  a(3) = a(27)·3/9 = −2.
- So **"periodic in t" ⇔ "supp a ⊆ {m^k : k ≥ 0} for a single integer m ≥ 2"** (corrected; "q_F a prime power" was
  WRONG: bb's counterexample F = 1 + a·6^{−s} + 6·36^{−s}, a real, has q_F = 36, satisfies 6^sF(s) = 6^{1−s}F̄(1−s)
  and is (2π/log 6)-periodic). And **"degree 0" = "finitely many frequencies, all dividing q_F"**. The Q-rank is at most
  ω(q_F).
- N4's phrase "periodicity is degree-0-like" is made exact by Theorem A (periodic ⇒ d = 0) and by the P1(2^{−s})P2(3^{−s}) example
  (degree 0 does not imply periodic).

*COMPUTED (`d2_calib.py` §A → `out/d2_calib.txt`).* (1/T)∫_T^{2T}|F(−1/2+it)|², T = 50…800:

| object | d | fitted slope | predicted 2d |
|---|---|---|---|
| ζ | 1 | 1.997 | 2 |
| DH | 1 | 2.001 | 2 |
| EP5 | 2 | 4.001 | 4 |
| H = ζ·P_fake(3^{−s}) | 1 | 1.999 | 2 |
| FF fake (q = 3) | 0 | −0.004 | 0 |
| G2_F3 (true curve) | 0 | −0.007 | 0 |

The FF fake's periodicity defect is |F(s + 2πi/log 3) − F(s)| = 3e−14.

### 2.3 Theorem B: infinitely many Q-independent frequencies

The Q-dimension of span{log n : a(n) ≠ 0} equals the number of primes dividing some n in the support (PROVED: unique
factorisation). "Infinitely many Q-independent frequencies" therefore means "infinitely many primes in the support".

**B1 (PROVED, after KP16's remark "σ_b ≥ 1/2 for d > 0 since F is unbounded for σ < 1/2 by the FE").** Let F ∈ S♯
with d > 0, and suppose its Dirichlet series converges absolutely at some σ0 < 1/2. Contradiction.
- *Proof.* F is bounded on Re s = σ0.
- F̄(1 − σ0 − it) is an absolutely convergent series with mean square Σ|a(n)|² n^{−2(1−σ0)} > 0.
- Theorem A′ applies. ∎

**B2 (PROVED). Finitely many primes P in the support, with a(n) ≪ n^c for some c < 1/2 (for instance (iv)) ⇒ d = 0.**
- #{n ≤ x : n ∈ ⟨P⟩} ≪ (log x)^{|P|}, so σ_a ≤ c < 1/2.
- Then apply B1.
- In S, (v) alone gives the same conclusion: each F_p = exp Σ b(p^k)p^{−ks} converges absolutely for σ > ϑ, so a finite
  product of them has σ_a ≤ ϑ < 1/2.
- Then d = 0 and F = 1 (S₀ = {1}).
- **So every nonconstant F ∈ S has infinitely many primes in its support.**
- **Strengthened (bb; PROVED from KP16 (7), CITED-READ).** For F ∈ S♯ with d ≥ 1, σ_a ≥ 1/2 + 1/(2d). Finite rank plus
  a(n) ≪ n^c gives σ_a ≤ c. So finitely many primes in the support is impossible for every c < 1/2 + 1/(2d) (for
  d = 2, c < 3/4), not just c < 1/2. More generally, with κ := limsup log N(X)/log X the support exponent,
  σ_a ≤ c + κ, so an F ∈ S♯_d needs c + κ ≥ 1/2 + 1/(2d) (see §2.4).

**B3 (PROVED given the CITED-READ spectrum theorem). S♯₁.**
- For d = 1 the standard twist is the linear twist F(s, α) = Σ a(n)e(−nα)n^{−s}. It is trivially 1-periodic in α
  because n ∈ Z.
- It has a pole iff a(n_α) ≠ 0, where n_α = q_F α (KP VII p. 1399, Pe16 Thm 3.1; CITED-READ).
- Hence supp a is invariant under n ↦ n + q_F, so it contains an infinite arithmetic progression.
- An AP has ≫ x elements up to x, while ⟨P⟩ has ≪ (log x)^{|P|}. So the support involves infinitely many primes.
- This is the mechanism of Pe16's "general Hamburger" proof (Spec(F) = N).

**B4 (OPEN; see §2.4 for what is now proved around it).** F ∈ S♯_d with d ≥ 2, with no bound on the coefficients beyond (i), and with finitely many primes in its
support.
- B1 needs σ_a < 1/2, but in S♯ only σ_a ≥ 1/2 + 1/(2d) is known (KP16 (7), CITED-READ). That bound is consistent with
  a support of finite rank.
- For d ≥ 2 the standard twist e(−n^{1/d}α) is not periodic in α.
- **Refinement (bb, PROVED from KP16 (7)).** Finite rank forces max_{n≤x}|a(n)| ≥ x^{1/2+1/(2d)−ε}/(log x)^r along a
  sequence, i.e. coefficients far beyond Ramanujan. S♯ allows that (absolute convergence for σ > 1 permits a(n) up to
  n^{1−ε}). Closing B4 needs either a coefficient bound (then it is B2, strengthened) or a lower bound on the number of
  nonzero coefficients. Neither is known; bb's literature search found no result on finite-rank support for d ≥ 2.
- Where to look: Hecke's degree-2 FEs for the groups G(λ), λ > 2, which have uncountable-dimensional solution spaces
  (FROM MEMORY; cf. KP VII's remark on general Dirichlet series). Is there a lacunary solution supported on {2^a3^b}?
  The test must require polynomial coefficient growth (σ_a < ∞): Hecke-group solutions can grow too fast for the
  Dirichlet series to converge anywhere (FROM MEMORY, via bb).
- Not needed for any conclusion below.

**B5 (PROVED). Beurling caveat: rank is the wrong invariant outside N.** For generalised norms, the group ⟨2, 3⟩ ⊂ R_{>0}
is dense.
- Perturb the primes of any Beurling system with (R) to nearby elements of ⟨2, 3⟩, moving p_k by ≤ p_k^{−C}.
- This keeps N(x) = Ax + O(x^θ), but the log-norms now span Q-rank 2.
- So for Beurling systems, the condition that excludes FF-type objects is discreteness in rank 1 (Theorem A and (R)
  below), not "infinite rank".

### 2.4 Finite rank r ≥ 2: what is proved, and the exact open point (lead's N5 and bb's C–N route)

Setting: generators g_1, …, g_r > 1 with log g_1, …, log g_r linearly independent over Q (for ordinary integers:
distinct primes), and

    F(s) = Σ_{m ∈ N^r} c_m g^{−m·s},   g^{−m·s} := ∏_j g_j^{−m_j s},   f(z) := Σ_m c_m z^m   (z ∈ C^r),

absolutely convergent for σ > σ_a. So F(s) = f(g_1^{−s}, …, g_r^{−s}) on σ > σ_a, with f holomorphic on the open
polydiscs |z_j| < g_j^{−σ}, σ > σ_a. Write T_σ := {|z_j| = g_j^{−σ} ∀j} (a real r-torus).

**Proposition N5-M (PROVED; the lead's N5 heuristic, with the hypothesis it needs made explicit).**
Assume (H2)–(H3) of §2.1 for F (meromorphic continuation and a Γ-FE), F ≢ 0, and in addition:
- (M) there is σ0 with 1 − σ0 ≥ u* (the leading-term threshold of §2.1 step 3, applied to F̄) and a connected open
  Ω ⊂ C^r containing the closed Reinhardt shell R = ∪_{σ0 ≤ σ ≤ σ1} T_σ for some σ1 > σ_a, such that f continues
  meromorphically to Ω. (Since Ω is open and R compact, Ω also contains R′ = ∪_{σ0−ε′ ≤ σ ≤ σ1} T_σ for some ε′ > 0.)

Then d = 0.

*Proof.*
1. *Slice identity.* s ↦ f(g^{−s}) is meromorphic on the open strip σ0 − ε′ < σ < σ1, which contains the line
   σ = σ0 used in step 3 (corrected per bb; the map s ↦ g^{−s} sends the strip into R′ ⊂ Ω; meromorphic f composed with a holomorphic map whose image is not contained in the polar set is
   meromorphic, and the image is not contained in it because f(g^{−s}) = F(s) is finite on σ > σ_a). It equals F on
   σ > σ_a, so equals F's continuation on the strip (identity theorem).
2. *Regular points are dense in T_σ0.* Near any point of Ω, the polar set P is {h = 0} for a holomorphic h ≢ 0. The
   torus T_σ0 is a maximally totally real submanifold of C^r (locally z_j = ρ_j e^{iθ_j}, θ ∈ R^r). A holomorphic
   function vanishing on a non-empty open piece of it vanishes on an open subset of C^r (its Taylor series in the
   complexified θ vanishes), hence identically on the connected component. So P ∩ T_σ0 has empty interior in T_σ0.
   Pick z* ∈ T_σ0 \ P and a closed ball B ∋ z* in C^r with B ∩ P = ∅; then |f| ≤ M on B.
3. *Kronecker returns.* The curve t ↦ g^{−σ0 − it} runs along T_σ0 with angle vector t·(log g_1, …, log g_r) mod 2π.
   By Q-independence and Kronecker–Weyl, this one-parameter linear flow is minimal, so it enters the open set
   B ∩ T_σ0 for a sequence t_k → +∞. Hence |F(σ0 + it_k)| = |f(g^{−σ0 − it_k})| ≤ M.
4. *FE growth.* As in §2.1 steps 3–5: |F(σ0 + it)| ≥ c'c|t|^{d(1/2 − σ0)} for |t| ≥ t1. With t = t_k → ∞ this
   contradicts step 3 unless d = 0. ∎

**Corollary N5-M.1 (PROVED).** Every finite Euler product with rational local factors,
F(s) = ∏_{j≤r} R_j(p_j^{−s}), R_j ∈ C(z), R_j(0) = 1 (for instance ∏_j (1 − p_j^{−s})^{−1}, or products of FF-type
factors P_j(p_j^{−s}) at distinct primes), admits no Γ-FE of positive degree: f = ∏R_j(z_j) is meromorphic on C^r.
More generally so does every finite-rank F whose f is rational, or meromorphic on (C^*)^r ∪ polydisc.
(The lead asked whether this is known: it is the r-variable form of the classical fact; I did not find it stated in
the sources read. Label: PROVED here; likely folklore.)

**What the argument gives without (M) (PROVED; corrected per bb).** For σ0 as above the FE gives
|F(σ0 + it)| ≥ c|t|^{d(1/2−σ0)} for ALL large t. The reverse argument needs the slice identity at σ0 + it_k, and that
requires f to continue along a neighbourhood of the whole radial segment {g^{−σ−iθ} : σ0 ≤ σ ≤ σ1} at the angle
θ_k = t_k·log g, not merely near its endpoint on T_σ0. What is proved is therefore:

> If F has finite rank and a Γ-FE of positive degree, then for every angle θ (by Kronecker density and openness), f has
> no bounded (in particular no meromorphic) continuation along any neighbourhood of the radial segment at angle θ from
> the convergence domain to T_σ0. Equivalently, the obstruction set of f meets every radial segment between the
> convergence domain and T_σ0.

It does not follow that the singularities sit on T_σ0, nor is local boundedness excluded at points of T_σ0 reached
along other paths (continuation in C^r can be many-valued). (The earlier wording "reachable … through a connected
domain containing the shell" built (M) into the hypothesis and was vacuous; withdrawn.) So finite rank + positive
degree is not refuted; it is shown to require f's obstruction set to cut every radial segment, with F's
one-dimensional slice nevertheless continuing in s. bb's point stands: left of
absolute convergence F's values come from the continuation in s, not from f, and nothing proved here forces f to
continue. Estermann (1928; Dahlquist, Kurokawa; CITED via bb, primary unread) shows such natural boundaries are the
norm for infinite Euler products ∏h(p^{−s}). For **finite** rank no gap theorem forces one: the Fabry–Pólya gap theorems
for Σ a_k e^{−ν_k s} need gaps or finite density, while ν_k = log n_k, n_k ∈ ⟨P⟩, has count ≍ V^r up to V (infinite
density) and shrinking gaps (FROM MEMORY for the gap theorems).

**N5 status: OPEN**, now in this exact form:
> (Q-N5) Is there a finite-rank series F (r ≥ 2) whose continuation in s is meromorphic of finite order on C, while
> the obstruction set of f meets every radial segment between the convergence domain and T_σ, σ ≪ 0? If no such F
> exists, finite rank + positive degree is impossible (by N5-M).

bb remarks that building such an F, even without any FE, seems to run into Baker-type lower bounds for
|n log 2 − m log 3| (FROM MEMORY), so Q-N5 is not a soft question.

**Proposition C (PROVED; SOUND per bb; elementary, presumably classical folklore, not new; general frequencies).**
Notation: φ and ψ are the two sides of a Bochner / Chandrasekharan–Narasimhan pair (ψ = φ̄ in the self-dual S♯
normalisation). δ is the reflection centre (δ = 1 in S♯, δ = k for weight-k Hecke forms); it is not degree-related.
The degree is d = 2A.
Let φ(s) = Σ a_n λ_n^{−s}, ψ(s) = Σ b_n μ_n^{−s} (0 < λ_n ↑ ∞, 0 < μ_n ↑ ∞, any real frequencies, not identically zero)
with abscissae of absolute convergence σ_a(φ), σ_a(ψ) < ∞, and suppose Δ(s)φ(s) = Δ(δ − s)ψ(δ − s) as meromorphic
functions, with Δ(s) = ∏_ν Γ(α_ν s + β_ν), α_ν > 0, β_ν ∈ C, A := Σα_ν (the Bochner / Chandrasekharan–Narasimhan
shape; degree d = 2A). If A > 0 then

    σ_a(φ) + σ_a(ψ) ≥ δ.

*Proof.* Suppose σ_a(φ) < δ − σ_a(ψ). Choose σ0 ≠ δ/2 with σ_a(φ) < σ0 < δ − σ_a(ψ). On Re s = σ0, φ is an absolutely
convergent series: bounded, uniformly almost periodic, mean square M_φ = Σ|a_n|² λ_n^{−2σ0} > 0. Likewise ψ on
Re = δ − σ0, with M_ψ > 0. By Stirling (as in Lemma S; the β_ν shift the e^{−π|y|/2} factors only by bounded
constants), |Δ(δ − s)/Δ(s)| ≍ |t|^{A(δ − 2σ0)} on s = σ0 + it, |t| ≥ t1. If σ0 < δ/2, then
(1/T)∫_T^{2T}|φ(σ0+it)|² dt ≍ T^{2A(δ−2σ0)} M_ψ (1 + o(1)) → ∞, contradicting boundedness. If σ0 > δ/2, exchange
the roles of φ and ψ. ∎
(Presumably classical: σ_a ≥ δ/2 in Hecke/Bochner theory. Self-dual it gives σ_a ≥ 1/2, strictly weaker than
KP16 (7)'s 1/2 + 1/(2d), which uses the standard twist and integer frequencies. Its own contribution is the
general-frequency, not-necessarily-self-dual case. C–N's sharper statements are not read, see below.)

**Corollary C.1 (PROVED; restated per bb as a support-density result).** Let N_φ(X) := #{n : λ_n ≤ X},
κ := limsup log N_φ(X)/log X (support exponent) and c := limsup log|a_n|/log λ_n (coefficient exponent; a lower bound on
it is only "infinitely often"). Then σ_a(φ) ≤ c + κ (dyadic blocks: the sum over λ_n ∈ (2^k, 2^{k+1}] is
≤ 2^{k(c+κ−σ)+o(k)}). Hence:
- general frequencies (Proposition C): a positive-degree FE needs (c + κ) + (c′ + κ′) ≥ δ; self-dual, c + κ ≥ 1/2;
- **ordinary integers, F ∈ S♯_d (credited to KP16 eq. (7), σ_a ≥ 1/2 + 1/(2d), CITED-READ; not to Proposition C):**
  c + κ ≥ 1/2 + 1/(2d).
- Finite rank over N gives N(X) ≪ (log X)^r, i.e. κ = 0. Hence "positive degree ⇒ infinite rank" whenever
  c < 1/2 + 1/(2d), in particular under Ramanujan (this recovers B2 without (v)). This is the same refinement as B2's
  strengthening and B4's.
- The residual window is c ∈ [1/2 + 1/(2d), 1] in S♯ (S♯ forces σ_a ≤ 1). It is non-empty, and Proposition C does
  not close it.

**Assessment of the counting route as proposed (PROVED negative, with the missing step named).**
- What FE theory delivers is a lower bound on coefficient MASS: lower bounds for σ_a (Proposition C; KP16 (7)), and,
  from Chandrasekharan–Narasimhan, Ω-results for P(x) = Σ_{λ_n≤x} a_n − (residue term) and for Riesz means of order ρ
  (FROM MEMORY: P_ρ(x) = Ω(x^{δ/2 − 1/(4A) + ρ(1/2 − 1/(4A))}) under conditions on the b_n; C–N 1962 and Bochner 1958
  primaries are paywalled and UNREAD; label CITED-SECOND / FROM MEMORY, do not rely on the exponent).
- Any such bound has the form Σ_{λ_n ≤ X}|a_n| ≫ X^{κ} (infinitely often). It is compatible with
  N(X) ≪ (log X)^r as soon as max_{λ_n ≤ X}|a_n| ≫ X^{κ}(log X)^{−r}. So **mass bounds cannot exclude finite rank; they
  only force the coefficients to be large** (Corollary C.1 is the sharp form of this). bb reached the same conclusion
  independently. Known gap and non-vanishing results for modular-form coefficients (Serre; Balog–Ono;
  Alkan–Zaharescu, FROM MEMORY via bb) use Hecke operators or arithmeticity, not the FE alone.
- **The missing step** is a lower bound on the SUPPORT count, #{n : a_n ≠ 0, λ_n ≤ X} ≫ X^{c} (or ≫ (log X)^{K} for
  every K), derived from the FE: an uncertainty principle for the FE's Mellin–Barnes kernel (in degree 2, for Hecke-type
  FEs, "a form and its image under τ ↦ −1/τ cannot both have Fourier support of zero logarithmic density-type").
  I do not know such a theorem. In degree 1 it holds in S♯ (B3: the linear twist's α-periodicity puts an arithmetic
  progression in the support), and in rank 1 it is Theorem A. That is the whole known range.
- **Concrete test case for (Q-N5) / the missing step:** Hecke's FEs for the Hecke groups G(λ), λ > 2 (degree 2,
  Γ(s), frequencies 2πn/λ; solution space infinite-dimensional, FROM MEMORY, Hecke 1936). Is there a solution with
  Fourier coefficients supported on n ∈ ⟨2, 3⟩? A yes would be a finite-rank S♯-type object of positive degree (with
  large coefficients, by C.1); a no for all λ would be evidence for the theorem.

**Almost-periodic hybrids (the lead's question).**
- Globally a.p. objects (a.p. on a symmetric pair of lines): excluded by A′ (PROVED).
- Finite-rank, a.p. only right of σ_a (= σ_b by Bohr: for finitely many generators, boundedness on σ > σ0 gives a
  bounded holomorphic f on the polydisc via Kronecker density, and then Cauchy estimates give absolute convergence for
  σ > σ0; Bohr's theorem σ_u = σ_b CITED-SECOND): this is exactly the residual case above; OPEN.
- Hybrids F = L·f(p^{−s}) with an a.p. *factor* (ZP, H): exist (§3.2); these have infinite rank, so they are not
  finite-rank examples.
- Beurling systems with log-norms of finite Q-rank but dense group (B5): rank is the wrong invariant there; Proposition
  C applies to them with their actual counting function, which can be ≍ X. Whether a positive-degree Γ-FE is possible
  for such a system: OPEN, and KP VII p. 1398 (CITED-READ: for general frequencies every FE has uncountably many
  independent solutions, citing KP 2004) suggests no obstruction from the FE alone.

## 3. Hybrids, and the necessary / not-sufficient statement

### 3.1 Four independent exclusions of the FF fakes; Γ is one of them (PROVED)

Let 𝔉 be the FF fake (E §3.3): Z = P/((1−T)(1−3T)) and its numerator P(3^{−s}). Each line below excludes 𝔉 on its own.

| property | excludes Z? | excludes P(3^{−s})? | reason |
|---|---|---|---|
| (a) Γ-factor of degree d > 0 | yes | yes | Theorem A |
| (b) one pole, at s = 1 (axiom (ii)); in the Beurling setting (R) N(x) = Ax + O(x^θ), θ < 1 | yes | n/a (P is entire; it is not a Beurling zeta, a(3) = −2 < 0) | periodic + pole at 1 ⇒ poles at 1 + 2πik/log q. For (R): ⟨q⟩ ∩ [x/2, x] has O(1) points, so N is constant on a gap of length ≫ x, where Ax moves by ≫ x ≫ x^θ |
| (c) ϑ < 1/2 in (v), over the rational primes | yes (b(3^m) = N_m/m ≍ 3^m/m: ϑ = 1) | yes (b(3^m) = −p_m/m ≍ 3^{0.8748m}) | for a factor in p^{−s} with FE, the product of the inverse roots is p^g, so max\|α\| ≥ √p and ϑ ≥ 1/2 (S §3.2; Pe16 remark, CITED-READ; Zheng Ex. 10, CITED-READ) |
| (d) Q-independent log-norms (Bohr–Jessen) | yes | yes | rank 1 |

- In the FF world itself, 𝔉's Euler product is legitimate per place: n_d places of norm q^d, each with b = 1/k.
- Over Q, all n_d ≍ q^d/d places collapse onto the single prime q. **That collision is what (c) measures.** It is the
  same fact as (d), and as periodicity, seen from the Euler-product side.

Consequences for N4:
- **"The Γ-factor is NECESSARY, since FF fakes refute anything without it": FALSE as stated.**
  - A mechanism that uses (b), (c) or (d) and never uses Γ is not refuted by any FF fake.
  - The FF fakes refute exactly the mechanisms whose inputs are all of the form: FE of degree 0, a per-place Euler
    product with free multiplicities, integrality, and periodicity. This is E's "formal triple", and E's scope note
    already says so.
- **Inside S, positive degree is a theorem, not an axiom.** S₀ = {1} (Conrey–Ghosh) and S_d = ∅ for 0 < d < 1 (Richert,
  Bochner, Conrey–Ghosh); both are CITED-READ in KP VII and Pe16. So "a mechanism using the S axioms but not Γ" is not
  well-posed: once F ≠ 1, (v) + the FE already force d ≥ 1.
- **What survives of N4's necessity (PROVED).**
  - Among the four exclusions, (a) is the only one that is *archimedean*.
  - It is also the only one that works for objects with no Euler product at all and no pole, such as P(3^{−s}) as an
    element of S♯₀, and arbitrary sums of such.
  - The FF fakes have the FE and a conductor. **The Γ-property they lack is the degree**: the Stirling exponent of
    |χ(σ+it)| ≍ |t|^{d(1/2−σ)}, equivalently the t-growth of the analytic conductor. Degree, Stirling growth and
    analytic-conductor growth are one invariant; d is defined by them.
  - The FF fakes have no "Γ-factor" because over F_q(T) the place ∞ is non-archimedean, with a periodic local factor
    (1 − q^{−s})^{−1}. By Theorem A, any periodic object must lack positive degree.

### 3.2 A hybrid with the genuine Γ-factor and a periodic zero set (PROVED + COMPUTED)

H(s) = ζ(s)·P(3^{−s}), with P = 1 − 2T + 9T² − 6T³ + 9T⁴ (E's bb-verified fake).

- **FE (PROVED).** 9^s P(3^{−s}) = 9^s − 2·3^s + 9 − 6·3^{−s} + 9·9^{−s} is invariant under s ↦ 1 − s. So
  Λ_H = π^{−s/2}Γ(s/2)9^s H(s) = Λ_H(1 − s), with d = 1, Q = 9/√π, q_F = 81, ω = 1.
  - COMPUTED (mpmath, 30 digits): |Λ_H(s)/Λ_H(1−s) − 1| ≤ 2.3e−30 at 3 points.
- **(i), (ii), (iv) (PROVED).**
  - a(n) = c_{v₃(n)}, where c_k are the partial sums of P's coefficients: 1, −1, 8, 2, 11, 11, … So |a(n)| ≤ 11 and the
    coefficients are integers.
  - The only pole is at s = 1, since P(1/3) = 1 − 2/3 + 1 − 2/9 + 1/9 ≠ 0.
- **(v) except ϑ (PROVED).** log H = log ζ + Σ_m (−p_m/m)3^{−ms}, so b is supported on prime powers and
  b(3^m) = (1 − p_m)/m.
  - ϑ = log₃ 2.614458 = 0.874792.
  - COMPUTED: log|b|/log 3^m = 0.706, 0.719, 0.748, 0.773 at m = 5, 10, 20, 40, rising to ϑ like S's ZP.
- **Zeros (PROVED from T's ARB moduli).** s = log₃α + 2πik/log 3, i.e. 0.874792 + i(1.184895 + 5.719202k) and the
  mirror 0.125208 + ….
  - COMPUTED: |H| ≤ 2e−14 at k = 0, 3, 50.
  - Their density is ≍ T and they recur exactly, so H fails density and satisfies the weak target.
- **Status: a variant of S's ZP (S §3.2), not a new refuter.**
  - DH and EP5 already show that Γ is not sufficient.
  - What H (like ZP) adds beyond DH/EP5: it keeps the Euler product over all rational primes and integer coefficients.
    It still breaks ϑ < 1/2 and still fails density.
  - The specific use of the variant: the local factor is literally E's bb-verified FF fake. So the FF fake's periodic
    off-line zeros sit inside an object with the genuine Γ_R and an exact FE.
  - The FE does not see the graft. Theorem A forbids a *globally* periodic F; it does not forbid a periodic *factor*.
- **For E's ingredient table.** ZP (and its variant H) bear on the row "FE + Euler product over Q-independent primes +
  integrality, no density → no known clean refuter", with one caveat that must stay attached. The local factor at 3 vanishes in σ > 1/2, so H has no
  Euler-product lower tail near its zeros. The lower-tail escape clause of KT22 survives.
  - The ingredient that carries the load is ϑ < 1/2, which implies zero-free local factors in σ > ϑ (it is not
    equivalent: (1 − αp^{−s})^{−1} with |α| = p^{0.6} is zero-free and has ϑ = 0.6). That is a non-archimedean
    condition. (H's local factor at 3 is the rational function P(3^{−s})/(1 − 3^{−s}), of degree (4, 1).)

### 3.3 Γ is not sufficient (PROVED/CITED)

Each of the following has a genuine Γ-factor of positive degree and off-line zeros:
- DH (Γ_R(s+1), d = 1; no Euler product);
- EP5 and EPQ2 (Γ_C, d = 2; sums of Euler products);
- ZP and its variant H (Γ_R, d = 1; an Euler product over Q, ϑ > 1/2).

DH and EP5 already settle "not sufficient". ZP/H add only that the Euler product over all primes and integer
coefficients may be kept: they still break ϑ < 1/2 and fail density, and they lack the Euler-product lower tail at the
grafted prime. So Γ + FE + Euler product + Ramanujan + integer coefficients + a single pole does not imply RH. Every such example
breaks one non-archimedean axiom ((v), or ϑ in (v)), and every one fails density (S §4.1). The S memo's table already
shows that density does the work of (v), ϑ and (iv) in all fakes built. The Γ-factor is never what separates them.

## 4. What the archimedean place contributes, and the tie to Gate 10

Everything found is listed below. The clean reason they are all DH-shared (bb): DH and L(s, χ₅) (χ₅ odd) have
literally the same γ(s) and Q, so every datum of the Γ-factor is shared, with no need to enumerate invariants (a list
such as (d, q_F, θ_F) would be incomplete anyway: KP's invariants also include η_F and the H-invariants H_F(n)).

1. **It excludes globally (almost) periodic objects** (Theorems A and A′).
   - This holds for every meromorphic object, so it is the one exclusion that also works in the Beurling and
     no-Euler-product world.
   - Its content is that, in S♯, d = 0 objects are exactly the finite-spectrum objects (Corollary A′.1). Outside S♯
     the degree-0 ⇒ polynomial argument also works for general frequencies, but only under finite order.
2. **The counting scale.** N(T) = (d/2π) T log T + O(T) for d > 0 (CITED-READ, Zheng Thm 2.15). In degree 0, N(T) ≍ T
   per strip.
   - COMPUTED (`§B`): on-line zeros per unit height in [100,200], [300,400], [1000,1100]:
     - ζ: 0.50, 0.64, 0.81;
     - DH: 0.70, 0.83, 0.97;
     - EP5: 1.04, 1.30, 1.54.

     Each grows like (d/2π) log(q_F t/2π).
   - The FF fake has **0** on-line zeros at every height, since all four inverse roots are off the circle. The true
     curve G2_F3 has a constant 0.350 per unit height.
3. **On-line zeros** (Hardy–Selberg–Levinson). The phase of χ on the line turns at speed ≍ (d/2) log t → ∞; in
   degree 0 the speed is the constant log Q.
   - Relabelled (bb): the phase speed alone does not force sign changes; Hardy's method needs mean-value estimates.
     For general F ∈ S, infinitely many critical-line zeros is known for d ≤ 2 under mild coefficient conditions and
     only conditionally for d > 2 (CITED-SECOND via bb: Mukhopadhyay–Rajkumar–Srinivas, arXiv 0804.0715).
   - Where it holds, it is the one genuine *lower-bound* mechanism attached to the FE (KT22, "not killed"). It counts
     on-line zeros and holds for DH. The FF fake shows that without d > 0 even "some zeros on the line" can fail.
4. **The proportion leg.**
   - For d > 0 with an O(T) mean square on σ > 1/2 (e.g. DH, d = 1), Littlewood's lemma gives N(σ, T) ≪_σ T = o(N(T)):
     almost all zeros lie near the line (Bohr–Landau type; standard, FROM MEMORY for DH).
   - In degree 0 the off-line proportion can be positive (FF fake: 100% off).
   - COMPUTED (`§C`): DH has N_off(T) = 10, 28, 50, 84 at T = 500…2000; EP5 has 110, 243, 387, 532. The abscissae are
     spread (DH β ∈ [0.516, 0.898], 534 distinct among 535), with no recurrence at a fixed β. Against this, all of the
     FF fake's off-line zeros sit at one β and recur with period 5.7192.

   So the ladder is:
   - d = 0: off-line zeros can be a positive proportion;
   - d > 0: o(N(T)) (Γ);
   - d > 0 + Euler product: o(T) (density);
   - RH: empty.

   The archimedean place pays for the first rung only, and only jointly with a mean-square bound
   Σ|a(n)|²n^{−2σ} < ∞ on σ > 1/2, which is a coefficient condition, not Γ (bb).
5. **Rigidity (KP), CITED-READ.**
   - S♯_d = ∅ for d ∈ (0, 1) ∪ (1, 2).
   - S₁ = {ζ, L(s+iθ, χ)}.
   - σ_a ≥ 1/2 + 1/(2d) and 1/2 − 1/(2d) ≤ σ_c ≤ 1 − 2/(d+1).
   - Spec(F) through the standard twist.

   Two caveats:
   - **All of this uses integer frequencies.** KP VII p. 1398: "integer k_n are fundamental in all proofs of
     nonexistence results, and are usually exploited via the periodicity of e(αk_n)". With general k_n the degree
     conjecture "badly fails".
   - So the archimedean place's *rigidity* comes from Γ jointly with the non-archimedean periodicity of e(αn). It does
     not come from Γ alone.
   - Its output is *identification* (converse theorems), not zero location. S §1.4 shows where it ends: in degree 1 it
     reduces the missing calibration object to a GRH counterexample for a Dirichlet L-function.
6. **The empty step is free in degree 0 (PROVED from KT15(b)), and Γ is what removes that.**
   - A u.a.p. function on an open strip has no zeros or ≫ T zeros in each closed sub-strip containing one.
   - So for a degree-0 object, density N(σ, T) = o(T) on a strip ⇒ no zeros there.
   - With d > 0, uniform almost periodicity holds only for σ > σ_u. For F ∈ S, σ_u = σ_a ≥ 1/2 + 1/(2d) (KP16 Thm 1 and
     (7), CITED-READ), and σ_a = 1 is expected. So the "free" mechanism never reaches the line.
   - **The archimedean place does not do the empty step. It is the reason the empty step is not automatic.**

**The tie to Gate 10 (paper v1.2 §4.7).**
- O43–O47: the archimedean end is the k = 0 Haar mode, twist-invariant, DH-blind, and "counts zeros, never locates them".
- Items 1–6 make that sharp for the Γ-factor as such. Every archimedean contribution found is a statement about
  *counts or classes*:
  - the T log T scale;
  - on-line counts (d ≤ 2; conditional beyond);
  - proportions;
  - which objects exist;
  - where uniform almost periodicity stops.
- Theorem A has a counting reading (Remark (b), HEURISTIC).
- **Combined statement (PROVED for the items listed; scope as stated).** The archimedean place is
  - (α) *sufficient but not necessary* for excluding periodic fakes, since (ii), (v) and (R) each do it too;
  - (β) *not sufficient* for RH (DH, EP5, H/ZP);
  - (γ) its effects found are DH-shared counts and identification.
- **Is there evidence it contributes more to the empty step? No, and there is a simple reason (bb):** DH and
  L(s, χ₅) have identical Γ-factors, so any purely archimedean datum is DH-shared and cannot by itself separate a
  genuine L-function from DH (KT4). An archimedean datum can still be a load-bearing step *jointly* with non-archimedean
  input; that is for KT4/KT26 to filter, not this section.

## 5. Conjecture and calibration remarks

**S-RH(ϑ) (CONJECTURED; the analogue of Beurling-RH(θ), N3).**
- Let S(ϑ0) be axioms (i)–(iv) plus (v) with exponent ϑ0 ∈ [1/2, 1).
- Conjecture: every F ∈ S(ϑ0) has all non-trivial zeros in Re s ≤ max(1/2, ϑ0) (and, by the FE, ≥ 1 − ϑ0).
- **Extremality (PROVED):** H and ZP attain β = ϑ0 exactly. Local-factor grafts sit on the line, as twists do for
  Beurling-RH(θ).
- **Strength (PROVED):** S ⊂ S(ϑ0) for every ϑ0 ≥ 1/2, so S-RH(ϑ0) implies quasi-GRH β ≤ ϑ0 for all of S. That is open
  for ζ at every ϑ0 < 1. Letting ϑ0 ↓ 1/2 gives GRH for S.
- So this conjecture is GRH-hard at every level. A refutation would need an object in S(ϑ0) that is not a local graft.
  None is known (TW and SYM break (ii)/(iii)).

**Calibration of the periodic / non-periodic dichotomy** (COMPUTED, `d2_calib.py` → `out/d2_calib.txt`; double
precision, BLAS pinned; about 3 min).

| object | d | frequency rank (primes in support, n ≤ 10⁴) | almost-periodicity class | off-line zeros |
|---|---|---|---|---|
| ζ | 1 | 1229/1229 | u.a.p. σ > 1; B² for σ > 1/2; not a.p. on σ < 1/2 (A′) | none known |
| DH | 1 | 1228 (all but 5) | u.a.p. σ > 1 | ≍ T, β spread |
| EP5 | 2 | 484 (inert p enter as p² > 10⁴: cutoff) | u.a.p. σ > 1 | ≍ T, β spread |
| H = ζ·P(3^{−s}) | 1 | all | not a.p. on σ < 1/2; the factor is periodic | ≍ T, all at β = 0.874792, exactly periodic |
| FF fake (q = 3) | 0 | 1 ({3}) | periodic everywhere | ≍ T, exactly periodic, 100% off |
| true curve G2_F3 | 0 | 1 | periodic everywhere | none (RH by Weil) |

T's Arb certification is not needed for any conclusion here:
- H's zeros are P's roots, already ARB (E, track T);
- H's FE and coefficients are exact algebra;
- the mean-square slopes and zero densities are illustrations, not inputs.

The lead may ask T to box |H| at s = 0.874792 + 1.184895i if wanted.

## 6. Verdict and kill-test proposals

**Verdict on N4: SPLIT.**
- **GO, proved and elementary: the frequency theorem.**
  - Theorem A: periodic ⇒ d = 0, for every meromorphic object.
  - Theorem A′: a.p. on a symmetric pair ⇒ d = 0.
  - Corollary A′.1: in S♯, d = 0 ⇔ Dirichlet polynomial ⇔ a.p.
  - B2/B3: infinitely many primes in the support, in S and in S♯₁.
  - B4 (S♯_d, d ≥ 2, unbounded coefficients) is OPEN; finite rank forces coefficients ≥ n^{1/2+1/(2d)−ε} along a
    sequence (KP16 (7)), and closing it needs a coefficient bound or a nonzero-count lower bound, neither known.
  - Finite rank r ≥ 2 (§2.4): N5-M (PROVED, needs f meromorphic near a torus T_σ0); Proposition C and Corollary C.1
    (Proposition C SOUND, presumably classical; the S♯ bound c + κ ≥ 1/2 + 1/(2d) is KP16 (7)); open core = (Q-N5) /
    an FE support-count lower bound. Hecke-group G(λ), λ > 2, is the concrete test case.
- **NO: "Γ is necessary", as a verdict on N4's argument only.** The FF fakes are excluded independently by (ii)/(R),
  by ϑ < 1/2 over Q and by Q-independence, so the FF-fake argument does not establish necessity. Inside S, d ≥ 1 is a
  theorem. This is NOT evidence that Γ-free mechanisms survive: whether Γ (or the FE) is necessary is decided, at
  present, by TW (FE-free, conditional on RH: Euler product with ϑ = 0, frequencies in N, (R), a zero at 0.85), not by
  the FF fakes.
- **YES: "Γ is not sufficient".** Already shown by DH and EP5. S's ZP, and its variant H, add only that the Euler
  product over all primes and integer coefficients can be kept. They still break ϑ < 1/2, fail density, and lack the
  Euler-product lower tail at the grafted prime.
- **"The archimedean place's only contribution to the empty step is excluding periodic fakes": not accepted as
  stated, and not replaced by a stronger "NO".**
  - That exclusion is not unique to it.
  - It does other things: the T log T counting scale; on-line zeros (known for d ≤ 2, conditional beyond); jointly
    with a coefficient mean-square bound, the off-line proportion o(N(T)); KP rigidity jointly with integrality; the
    end of the u.a.p. half-plane.
  - The decisive point is simpler (bb): DH and L(s, χ₅) have identical Γ-factors, so anything purely archimedean is
    DH-shared (Gate 10) and cannot by itself do the empty step.

**Proposed KT30 (lead to renumber; RE-SCOPED after bb's review): the periodic-exclusion redundancy test.**
- *Scope.* Only claims of the form "the Γ-factor supplies the missing ingredient *because it excludes FF / periodic /
  degree-0 objects*". It does not apply to mechanisms that use the FE's growth (Lemma S) or Hardy-type counting as a
  load-bearing step together with an Euler product; KT4 and KT26 are the filters for those.
- *Statement.* Within that scope the claim is dead: the exclusion of FF/periodic/degree-0 objects is redundant. Each
  such object is also excluded by (ii)/(R), by ϑ < 1/2 over Q, or by having finitely many frequencies (§3.1; in S♯,
  d = 0 ⇒ Dirichlet polynomial by KP I, hence finitely many frequencies; with an Euler product, also ϑ ≥ 1/2). A
  surviving claim must name a different Γ-datum, and since DH and L(s, χ₅) have identical Γ-factors, that datum is
  DH-shared, so KT4 applies to it.
- *Meaning of (d).* "Finitely many frequencies, or frequency support exponent κ = 0 with Ramanujan-size coefficients"
  — not "rank": for Beurling systems rank is the wrong invariant (B5).
- *Gap fixed.* The previous clause (b) asked for an object excluded by Γ but by none of the other properties. No such
  object exists inside S♯ (and, under finite order, outside it), so (b) could never be met and the old KT30 was a
  blanket kill of every "Γ load-bearing" claim. That overreach is withdrawn.
- *Calibration:* the FF fakes and P(3^{−s}) ∈ S♯₀ (excluded by all of (a)–(d)); DH vs L(s, χ₅) for the routing to KT4.
- *Killed:* "the archimedean place excludes FF fakes, hence supplies the missing ingredient" (N4's necessity half in
  its strong form).
- *It refutes only.*

**D2's former local-graft proposal (provisionally "KT31"; that number is retired and KT31–35 now belong to D1) is
withdrawn as a separate test and MERGED into S's KT26 (bb review)** as a calibration addendum:
"ϑ-calibrators: ZP, ZP5, H". KT27 is disjoint (σ > 1/2 inputs, calibrated by TW, at weak strength). The addendum text,
for the lead to fold into KT26:
- *Calibrators.* Run the candidate on S's ZP, ZP5 and the variant H = ζ(s)·P_fake(3^{−s}).
  - These have the genuine Γ_R, an exact FE, integer bounded coefficients, one pole and an Euler product over all
    rational primes.
  - Only ϑ < 1/2 fails (ϑ = 0.874792 resp. 0.82388).
  - Their off-line zeros are exactly periodic at β = ϑ.
- The candidate must state where it uses ϑ < 1/2 (which implies zero-free local factors in σ > ϑ, but is not
  equivalent to it). That input is non-archimedean.
- A mechanism using Γ + FE + Euler product + integrality without that input is dead.
- *Scope.* H fails density and satisfies the weak target, so it calibrates only density-free mechanisms and the full
  (W). It does not touch the Euler-product lower-tail escape clause of KT22, which H lacks at the prime 3.
- *Bears on:* E's table row "FE + Euler product over Q-independent primes + integrality, no density" (ZP5 already
  kills it; H's addition is expository, the literal identification with E's object).

## 7. Reproduce

```sh
cd wall5/D2
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 d2_calib.py > out/d2_calib.txt
```

It uses wall2/H (harness, ff) read-only, together with mpmath and sympy.

## Review applied (2026-10-15)

1. **Early note from bb's review (relayed by the lead; the full review is pending at [auditor's tree]/review_wall5_D2/).**
   - "Γ not sufficient" was already shown by DH and EP5. The summary (§1 item 7), §3.3 and the verdict (§6) now say so
     and no longer present H as strengthening it.
   - H = ζ·P_fake(3^{−s}) is now presented as a **variant of S's ZP** (§1 item 5, §3.2 Status, KT31), not as a new
     refuter.
   - What H adds beyond DH/EP5 is stated exactly: it keeps the Euler product over all primes and integer coefficients.
     It still breaks ϑ < 1/2 and fails density.
   - The caveat stays: H has no Euler-product lower tail at the grafted prime 3, so the KT22 lower-tail escape clause
     survives.
[SUPERSEDED by "Review applied (bb)" items 1–11]    - The rest is held for the full review: A′'s hypothesis versus the Estermann boundary, KT31 versus KT26/27, and the
     meromorphic lattice write-up.

## Review applied (bb) (2026-10-15)

Source: [auditor's tree]/review_wall5_D2/REVIEW_wall5_D2_2026-10-15.md, main review and addendum (AI review by session
bb, not a human referee), relayed by the lead. N4's SPLIT verdict is endorsed. Pre-edit copy:
out/archimedean_prereview_bb.md.

Required edits:
1. **"Periodic = S♯₀ with q_F a prime power" was WRONG** (§2.2). Now: periodic ⇔ supp a ⊆ {m^k} for a single integer
   m ≥ 2. bb's counterexample: 1 + a·6^{−s} + 6·36^{−s}, q_F = 36 (COMPUTED by bb to 1e−38).
2. **"Γ's only contribution: NO" was overstated** (§1 items 6–7, §4, §6).
   - Hardy-type on-line zeros relabelled: known for d ≤ 2 under mild coefficient conditions, conditional beyond
     (CITED-SECOND via bb, arXiv 0804.0715). The phase speed alone does not force sign changes.
   - The off-line-proportion rung is now stated as joint with a coefficient mean-square bound.
   - The (d, q_F, θ_F) enumeration (incomplete: η_F, H_F(n)) is replaced by bb's simpler support: DH and L(s, χ₅) have
     identical Γ-factors, so anything purely archimedean is DH-shared.
3. **KT30 re-scoped** (§6). Clause (b) had a GAP: no object in S♯ is excluded by Γ alone, so as written it killed every
   "Γ load-bearing" claim. KT30 now applies only to claims that Γ supplies the missing ingredient *because it excludes
   FF/periodic/degree-0 objects*; FE-growth or Hardy-type steps used jointly with an Euler product are left to
   KT4/KT26. Exclusion (d) is defined via finitely many frequencies / κ = 0, not rank.
4. **KT31 merged into S's KT26** as the calibration addendum "ϑ-calibrators: ZP, ZP5, H" (§6). KT27 is disjoint.
   Wording fixed: ϑ < 1/2 implies zero-free local factors in σ > ϑ but is not equivalent to it (also §3.2). H's local
   factor at 3 is the rational function P(3^{−s})/(1 − 3^{−s}), of degree (4, 1).
5. **Theorem A′'s role stated plainly** (§1 item 2, §2.2): its left-line almost-periodicity hypothesis IS the unproved
   part of N5 for rank ≥ 2, so A′ adds nothing beyond B1/B2. "Degree 0 in S♯ = Dirichlet polynomial" is now cited to
   Kaczorowski–Perelli, Acta Math. 182 (1999) [KP I] (CITED-SECOND via KP16 p. 2 and Zaghloul Thm 1; KP I unread).
   Corollary A′.1 is stated inside S♯ only; §4 item 1 carries "in S♯".
6. **Cross-reference** in §2.1 now points to §2.4, which exists in this version ("see §2.4 below"). Remark (b) is
   labelled HEURISTIC (needs Riemann–von Mangoldt: finite order and a convergent series).

Addendum:
7. **§2.1 SOUND.** Proof 1 is bb's own argument, so bb's review of it is not independent; this is now said in §2.1. The
   referee's third, Stirling-free proof from the Γ-ratio pole positions is added as Proof 3. Stirling note: the
   (π/2)|y| terms cancel exactly; the Γ-ratio's poles lie on Im s = −Im μ_j/λ_j (was "±").
8. **N5-M** (§2.4).
   - The slice strip now includes σ0 (σ0 − ε′ < σ < σ1, using that Ω is open).
   - "Nowhere locally bounded on the torus" is replaced by what is proved: f has no bounded continuation along any
     neighbourhood of a radial segment from the convergence domain to T_σ0 (the obstruction set meets every radial
     segment). Q-N5 is reworded to match.
   - The wording that built (M) into the hypothesis ("reachable … through a connected domain containing the shell")
     is withdrawn as vacuous.
   - bb's remark recorded: constructing such an F seems to hit Baker-type bounds (FROM MEMORY).
9. **Proposition C**: marked SOUND, elementary, presumably classical (σ_a ≥ δ/2), not new. δ is the reflection centre,
   d = 2A. "c < 1/2 + 1/(2d) ⇒ infinite rank" is credited to KP16 eq. (7), not to C. Corollary C.1 is restated as the
   support-density result c + κ ≥ 1/2 + 1/(2d) (c, κ as limsup exponents; coefficient lower bounds only infinitely
   often), and B2 is strengthened accordingly (§2.3).
10. **B4** (§1 item 3, §2.3, §6): finite rank forces max_{n≤x}|a(n)| ≥ x^{1/2+1/(2d)−ε} along a sequence; closing it
    needs a coefficient bound or a nonzero-count lower bound, and none is known. The Hecke-group test case now
    requires σ_a < ∞ (polynomial coefficient growth).
11. **"Γ necessary: NO"** (§1 item 7, §6) is now stated as refuting N4's argument only. It is not evidence that Γ-free
    mechanisms survive: TW (FE-free, conditional on RH) already refutes them.

Not changed: the numerics (bb: consistent; illustrations only). bb's caveat on §B noted: the printed comparison
column used q_F = 1 for all three objects, so it is not a fit for DH/EP5 (the text's formula (d/2π)log(q_F t/2π)
stands).

Lead confirmation (2026-10-15): KT30 (redundancy, re-scoped) is D2's. The provisional "KT31" is retired, merged into
KT26; KT31–35 are D1's. Mentions of "KT31" in the "Review applied" logs above refer to the retired D2 proposal, not to
D1's tests.
