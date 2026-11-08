# WALL-4 / W: calibrating the weak target from the "no" side

2026-10-15. Track W of WALL-4 (lead: session e4). AI work by one agent, same-session, **unreviewed**. Not progress on
RH. **conjecture1_proved = False.**

**Verdict: GO.** There are objects with an off-line zero whose recurrence near that zero is bounded (so sub-polynomial),
and they violate the weak target. The cleanest one is unconditional and built from published inputs: the Selberg zeta
function Z_Γ of a finite-index subgroup Γ ⊂ SL₂(Z) with an exceptional eigenvalue λ₁ < 5/36. It has an Euler product, a
functional equation, a proved universality theorem in 5/6 < σ < 1, and finitely many off-line zeros. Track H's BZ is a
second one (Euler product + (R) + F_{1/2} + density), and §1.3 gives a logical third, with ≍ T zeros in the strip. Track S's TW is a fourth, conditional on ζ having T^{o(1)} zeros in its strip (§2.5). The weak
target is therefore not a consequence of any of these ingredient sets (§3). Proposed kill tests: KT28 and KT29 (§6; numbers from KT26 up as the lead instructed; S proposes KT26–27).

**Weaker target, stated up front (PLAN rule).** This track does not try to prove anything about ζ. Its target is a
*calibration*: an object that FAILS the one-disc T^κ statement, with a list of the ingredients it has. A positive
recurrence result for ζ coming out of this memo would be a bug.

Labels:
- **PROVED**: argued in full here. It is elementary, same-session and unaudited.
- **COMPUTED**: double precision; the script is in this directory.
- **ARB**: none in this memo (§5 says why).
- **CITED-READ**: I read the source text; the file is in `W/refs/` or in another track's `refs/`, which is named.
- **CITED-2ND**: another track's reading of a source; the track is named.
- **CITED-ABS**: title, abstract or listing only.
- **FROM MEMORY**: not checked this session.
- **CONJECTURED** and **SPECULATIVE** are as in PLAN.

Inputs read:
- `wall4/PLAN.md`;
- `wall2/F1/effective.md`, all of it, including "Review applied";
- `wall3/E/fe.md`: §0, the ingredient table, KT22 and "Review applied";
- `wall2/H/README.md`, together with `beurling.py`;
- Broucke arXiv:2409.10051 §6.2 (`wall2/H/refs/2409.10051.txt`, CITED-READ);
- Hashimoto arXiv:2305.18672 (`W/refs/2305.18672.txt`, CITED-READ: §1 and parts of §4);
- Risager arXiv:0707.2332, Remark 1.2 (`W/refs/0707.2332.txt`, CITED-READ).

---

## 0. Summary

1. **Theorem W1 (PROVED): sub-polynomial zero count in the strip ⇒ the weak target fails.** This is F1's Lemma 1 with
   Rouché's *equality* of zero counts, weighted by multiplicity:

   n_D · meas E(T) ≤ Σ_{ρ ∈ strip} mult(ρ) · 2√(r² − (β−β0)²).

   So if the strip |σ − β0| < r holds T^{o(1)} zeros up to height T, then κ = 0. If it holds finitely many, meas E(T)
   is bounded for all T. Only meromorphy on the strip, with no pole in D, is used. The finitely-many case is
   direct (auditor's note) and is stated only as a short corollary (W1′(ii)).
1b. **Infinitely many but sparse off-line zeros (§1.6, the auditor's converse).** These are Beurling objects BZ∞ with
   an Euler product, (R), density, and infinitely many planted off-line zeros on σ = β.
   - Log-sparse (N_off ≍ log T): the weak target FAILS at every zero (PROVED, construction in outline).
   - T^η-sparse with η up to ≈ 1: FAILS under a parity mismatch (PROVED). With simple zeros and a random tail it
     probably HOLDS with κ = η (CONJECTURED).
   - So counting decides the weak target only below every power of T.
   - BZ∞ has Euler product + (R) + density only. **No (F) is established** (the discrete (F) is CONJECTURED), so
     BZ∞ is not a θ-calibrated object. "PROVED in outline" rests on H's exactness proof carrying over to the
     infinite discretisation, which has not been independently checked.
2. **The converse is false (Proposition W2, PROVED).** "Few zeros ⇒ fails" is a theorem; "many zeros ⇒ holds" is not.
   F = BZ · (1 − 2^{β0−s})² has ≍ T zeros (with multiplicity) on the line σ = β0 inside the strip. Yet E(T) ⊂ [0, r),
   because Rouché demands exactly n_D = 1 zero in the shifted disc and every other zero in the strip is double. The
   correct statement is one-directional: weak target ⇒ ≥ T^κ zeros in the strip. That is necessary, not sufficient.
3. **The positive side (Lemma W3, PROVED).** If F is uniformly almost periodic (Bohr) on a closed strip containing D,
   then meas E(T) ≥ cT (κ = 1). This covers the FF fake and every Dirichlet polynomial. Combined with W1, an object
   with density and an off-line zero is **not** almost periodic in that strip. ζ itself is therefore not almost periodic
   in any strip containing a hypothetical off-line zero, which is the easy half of Bohr's criterion.
4. **Calibration objects (§2).**

   | object | off-line zeros in the strip | weak target | status |
   |---|---|---|---|
   | Z_Γ, exceptional λ₁ < 5/36 | finitely many, real | FAILS, with E(T) ⊂ [0, r) | PROVED from CITED-READ inputs |
   | BZ (H's toy) | exactly ρ (and ρ̄, outside τ ≥ 0) | FAILS, with E(T) ⊂ [0, r) | PROVED; float scan in §4 |
   | BZ · (1 − 2^{β0−s})² | ≍ T | FAILS | PROVED |
   | BZ∞, log-sparse | infinitely many, ≍ log T | FAILS, meas E ≪ log T | PROVED in outline, §1.6(A) |
   | BZ∞, T^η, parity mismatch | infinitely many, ≍ T^η | FAILS, with E(T) ⊂ [0, r) | PROVED in outline, §1.6(C) |
   | BZ∞, T^η, simple | ≍ T^η | κ ≤ η; probably holds | CONJECTURED, §1.6(B) |
   | TW_fix, TWI (WALL-3 B; S §4.3, CLOSED) | exactly ρ0 | FAILS, meas E ≤ 2r (r < 0.35) | UNDER RH; a valid kill for any RH programme, not an unconditional counterexample, §2.5 |
   | DMV | finitely many from the zero curve in any fixed strip; others not determined | OPEN | §2.3 |
   | DH | ≫ T | holds | FROM MEMORY, via track E |
   | genus-2 FF fake | infinitely many (periodic in t), so not in the finite class | holds, κ = 1 | PROVED (W3) |
5. **What a proof of the weak target for ζ would need (§3).** By W1, the weak target at one disc is the statement that
   **one off-line zero forces ≥ T^κ zeros in its own strip**: a propagation statement.
   - It is false for Z_Γ (there, finiteness is *forced* by the self-adjointness of the Laplacian) and false for BZ
     (finiteness by construction).
   - So a proof must use something that ζ has and **both** of these lack. That leaves the integers being ℤ (ζ-strength
     F_0; coefficient integrality), and a Selberg-class functional equation of degree 1 and order 1.
   - Under RH, TW removes integer frequencies, the rational-prime Euler product, positive weights and the ζ-sign of
     the off-line term from that list. Integer coefficients are removed by BDR-deletion (under QRH(0.6), preferred; WALL-5 D1 §D.4, KT37: a single real off-line zero α beyond its line, support ⊆ ℙ, no Lemma L) and by TWI (under RH + Lemma L, secondary; W1 itself needs only RH). What is left is **a Selberg-class FE
     or ζ-strength (F) together with integer multiplicities (or arithmetic positions)**. ζ-strength (F) alone is
     ruled out unconditionally, because WALL-5's N8 (continuous, F_0, ARB) and ζ_A (atomic real weights, θ = 0)
     fail the weak target (§3.2, bb part 2).
   - It must also rule out "isolated" off-line zeros. For Dirichlet L-functions that includes the isolated real
     exceptional zero. The known conditional theory of exceptional zeros points the other way, towards repulsion
     (FROM MEMORY).
6. **Numerics (§4, COMPUTED).**
   - On BZ, the zero disc recurs only at τ ∈ [0, r) up to T = 4000.
   - Three zero-free control discs on the same object, under the same relative rule, recur on 32–81% of τ ∈ [0, 2000).
   - The converse example (§1.3) recurs only at [0, r) up to T = 400 (89 strip zeros). Its simple-zero contrast also
     shows no recurrence there (min sup/m = 1.24).

---

## 1. Theory

### 1.1 Setting

Throughout:
- F is meromorphic on an open set containing the closed half-strip S = {|σ − β0| ≤ r, t ≥ γ0 − r}, F is not ≡ 0,
  and F has **no pole in D** (poles elsewhere in S are allowed);
- ρ0 = β0 + iγ0 satisfies F(ρ0) = 0;
- D = {|s − ρ0| ≤ r};
- F has no zero on ∂D and n_D ≥ 1 zeros, counted with multiplicity, in D°;
- m := min_{∂D} |F| > 0;
- for 0 < ε ≤ m, E_ε(T) := {τ ∈ [0, T] : max_{s∈∂D} |F(s+iτ) − F(s)| < ε}, and E(T) := E_m(T).

The **weak target** at (ρ0, r) is the statement κ(ρ0, r) := limsup_{T→∞} log meas E(T) / log T > 0. Equivalently,
meas E(T) ≥ T^κ for some κ > 0 and a sequence T → ∞. This is wall3/E §0's one-disc target and PLAN's "weak target".

For ζ, F1 adds r < min(β0 − 1/2, 1 − β0), which keeps the strip inside 1/2 < σ < 1 and away from the pole. W1 below
needs less: poles of F in the strip, away from D, are harmless.
- Rouché's theorem for meromorphic functions equates zeros minus poles.
- Since D itself carries no pole, "zeros − poles = n_D ≥ 1" in D + iτ still forces at least n_D zeros there.
- This matters for TW and SYM (§2.5), which have poles in or near the strip.
- **Status:** the meromorphic Rouché step is **CLOSED** by bb's referee of S
  (`[auditor's tree]/review_wall4_S/`, item (5)). The unconditional objects here (Z_Γ, BZ, BZ∞, BZ·Q²) are pole-free on
  S in any case.

### 1.2 Theorem W1 (Rouché counting, multiplicity form; PROVED)

**(a) Exact count.** For τ ∈ E_ε(T), F(· + iτ) has no zero and no pole on ∂D, and in D° its number of zeros minus its
number of poles, with multiplicity, is exactly n_D. If F has no poles in D + iτ, it has exactly n_D zeros there. In
every case it has at least n_D zeros.

*Proof.* Put h(s) = F(s+iτ). On ∂D, |h − F| < ε ≤ m ≤ |F|.
- So h is finite on ∂D, with no pole there, and |h| ≥ |F| − |h − F| > 0, with no zero there.
- |h/F − 1| < 1 on ∂D, so h/F has winding number 0 around ∂D.
- By the argument principle, (zeros − poles of h in D°) = (zeros − poles of F in D°) = n_D − 0. ∎

**(b) Measure bound.** Let Z(T) be the multiset of zeros ρ = β + iγ of F with |β − β0| < r and
γ0 − r < γ < γ0 + T + r, and let N_S(T) := |Z(T)|, counted with multiplicity. Then

  n_D · meas E_ε(T) ≤ Σ_{ρ ∈ Z(T)} mult(ρ) · 2√(r² − (β − β0)²) ≤ 2r · N_S(T).

*Proof.* By (a), for τ ∈ E_ε(T),

  n_D ≤ Σ_ρ mult(ρ) · 1[|ρ − ρ0 − iτ| < r], with equality when F has no poles in D + iτ.

This is a finite sum, since only ρ ∈ Z(T) can contribute when τ ∈ [0, T]. Integrate over τ ∈ E_ε(T) and enlarge the
domain of each indicator to all of [0, T]. Then n_D · meas E ≤ Σ_ρ mult(ρ) · meas{τ : |ρ − ρ0 − iτ| < r}, and that
set is an interval of length 2√(r² − (β−β0)²). ∎

This sharpens F1's Lemma 1 in two ways:
- it divides by n_D;
- it uses equality of counts. F1 used only "≥ 1 zero", which is what W2 below exploits.

**(c) Trivial lower bound.** D carries no pole, so for some small η > 0 F is analytic, hence uniformly continuous, on
the compact set ∂D + i[0, η]. So there is δ = δ(ε) > 0 with
[0, δ) ⊂ E_ε(T) for all T ≥ δ. Hence 0 ≤ κ, and meas E(T) ≥ δ.

**Corollary W1′.**
- (i) If N_S(T) = T^{o(1)}, then κ(ρ0, r) = 0: the weak target **fails** at (ρ0, r).
- (ii) If N_S(∞) < ∞, then meas E(T) ≤ 2r · N_S(∞)/n_D for every T: **bounded** recurrence.
- (iii) If every zero of F in the strip S is real, then E(T) ⊂ [0, r). A real ρ needs (β − β0)² + τ² < r², so τ < r.
- (iv) Contrapositive: weak target at (ρ0, r) ⇒ N_S(T) ≥ (n_D/2r) · T^{κ} infinitely often. **One recurring zero
  forces polynomially many zeros in its own strip.**

### 1.3 Proposition W2: the converse fails (PROVED)

*Claim.* "Polynomially many zeros in the strip" does not imply the weak target, even with ≍ T zeros on a single line
inside the strip.

*Construction.* Let H be any function satisfying §1.1 with a simple zero at ρ0 and no other zero in S with
Im ≥ γ0 − r. BZ with ρ0 = 0.85 + 14.134725i, r = 0.04 is one; its only other off-line zero, ρ̄0, has Im < 0. Put
- Q(s) = (1 − 2^{β0 − s})², whose double zeros are at β0 + ikh, k ∈ Z, with h = 2π/log 2 = 9.0647;
- F = H·Q.

Then:
- D contains no zero of Q: |γ0 − h| = 5.07 > r and |2h − γ0| = 3.99 > r. So n_D = 1.
- F has 1 + 2·#{k : kh ∈ (γ0 − r, γ0 + T + r)} = (log 2/π) T + O(1) zeros with multiplicity in the strip. That is
  ≍ T, so density fails maximally.
- For τ ≥ r, D° + iτ does not contain ρ0. It contains at most one zero of Q, since h > 2r. So its zero count is 0 or
  2, never 1. By W1(a), τ ∉ E(T).
- Hence **E(T) ⊂ [0, r) for all T, and the weak target fails.** ∎

*What it shows.* Lemma 1 and W1 turn recurrence into a zero count. They do not turn a zero count back into
recurrence. Recurrence needs the shifted function to match on ∂D, and that is a statement about *shape*, of which the
count is one invariant among many. The parity trick is the cheapest way to see this.

*Ingredients of F.* It is BZ times a finite Dirichlet polynomial in 2^{−s}: a product over primes with one inverted
local factor at a new prime "2", whose root has modulus 2^{β0} > 1. So it keeps a product over primes, loses (R) at
one prime, and loses density. It is a *logical* calibration (it refutes "many zeros ⇒ recurrence"), not an
arithmetic one.

*Variant without the parity trick.* For the simple-zero factor Q₁ = 1 − 2^{β0 − s}, W1 leaves recurrence possible
whenever D + iτ meets a zero of Q₁. §4.3 checks this numerically.

### 1.4 Lemma W3: almost periodicity gives κ = 1 (PROVED)

*Claim.* Let F be analytic and uniformly almost periodic in Bohr's sense on a closed strip S̄ = {a ≤ σ ≤ b} ⊃ D. Then
there are c > 0 and T0 with meas E(T) ≥ cT for T ≥ T0. Hence κ = 1, and by W1 N_S(T) ≫ T.

*Proof.*
1. For ε > 0, let A_ε be the set of τ ∈ ℝ with sup_{s∈S̄} |F(s+iτ) − F(s)| < ε. Bohr's definition says A_ε is
   relatively dense: every interval of length L(ε) meets it.
2. An almost periodic function is uniformly continuous on S̄. So there is δ > 0 with |F(s+ih) − F(s)| < m/2 for all
   s ∈ S̄ and |h| < δ.
3. If τ ∈ A_{m/2} and |h| < δ, then τ + h ∈ A_m. So A_m ∩ [0, T] contains at least ⌊T/(L(m/2) + 2δ)⌋ − 1
   disjoint intervals of length δ.
4. Finally E(T) ⊇ A_m ∩ [0, T], because ∂D ⊂ S̄. ∎

*Consequences.*
- **The genus-2 FF fake** (wall3/E §3.3; Z rational in q^{−s}, periodic in t with period 2π/log q) is continuous and
  periodic on any closed strip avoiding its poles at σ = 0, 1. So it is almost periodic, and its off-line zero has
  κ = 1. Every exact period lies in E(T). This makes wall3/E's "recurs exactly" a theorem with κ = 1.
- **Dirichlet polynomials** (Gonek's finite toys; truncated Euler products): κ = 1 at every zero.
- **Density + an off-line zero ⇒ not almost periodic on any closed strip containing D** (W3 + W1(b)).
  - For ζ, take Selberg's density N(σ, T) = o(T): if ζ has an off-line zero ρ0, then ζ is not almost periodic on any
    closed strip a ≤ σ ≤ b with 1/2 < a < b < 1 that contains a disc around ρ0. The pole s = 1 is outside such a
    strip, so ζ is analytic on it.
  - This is the easy direction of Bohr's criterion for L(s, χ), restated in F1 §1.1 from Garunkštis'
    Introduction (CITED-2ND, via F1). It is folklore-level.
- **The almost-periodic route to the weak target is closed for any density object.** A mechanism that would get
  recurrence near a hypothetical ζ-zero from almost periodicity assumes what it would prove.

### 1.5 The exact boundary

Taken together:
- **Fails** ⇐ N_S(T) = T^{o(1)} (W1′(i)). Also fails in some cases with N_S(T) ≍ T (W2).
- **Holds** ⇐ almost periodicity on a strip containing D (W3), or universality with a law that charges zero-carrying
  balls, which by F1's Prop. A means density fails (DH; FROM MEMORY via wall3/E §0).
- **ζ under the hypothesis** lies in neither sufficient class. It has 1 ≤ N_S(T) ≤ T^{θ*(β0−r)+o(1)} (F1, Corollary
  1), it is not almost periodic there (§1.4), and its law does not charge the ball (F1, Prop. A).

So the answer to the lead's question "are the violators exactly the objects with finitely many off-line zeros near
β0, up to the counting?" is **no, in two ways**:
- the violators include every object with T^{o(1)} zeros in the strip, finite or not;
- they also include objects with ≍ T zeros (W2).

The exact statement is one-directional: violation ⇐ T^{o(1)} count. The converse fails (W2). Among objects that
satisfy density there is no known sufficient condition for the weak target at all.

### 1.6 Infinitely many but sparse off-line zeros (the auditor's converse; PROVED in outline + CONJECTURED)

The auditor's binding note: the finitely-many case is direct (it is W1′(ii), a one-line consequence of F1's Lemma 1).
The interesting case is infinitely many off-line zeros that are sparse, N_off ≍ log T or T^{small}.

This section builds such objects inside the Beurling class, using H's planting mechanism, and decides the weak target
for them where it can.

**Construction BZ∞ (PROVED in outline).** Fix β ∈ (1/2, 1), heights γ_0 < γ_1 < … → ∞ and multiplicities
m_k ∈ {1, 2}. Plant ρ_k = β + iγ_k.

- **Density.** Set x_k := (5(k+1))^{1/(1−β)} and
  w(x) = (1 − 1/x)[1 − Σ_k m_k 1{x ≥ x_k} 2x^{β−1} cos(γ_k log x)]/log x.
- **Positivity.** At most x^{1−β}/5 indices are active at x. So the subtracted sum is ≤ 4·(x^{1−β}/5)·x^{β−1} = 0.8,
  the bracket is ≥ 0.2, and w ≍ 1/log x.
- **Continuous zeta.** As in H's docstring, ζ_C(s) = exp ∫_1^∞ x^{−s}w dx = s/(s−1) · Π_k [R_k(s) e^{E_k(s)}]^{m_k}, with
  - R_k = (s−ρ_k)(s−ρ̄_k)/((s−ρ_k+1)(s−ρ̄_k+1));
  - E_k(s) = ∫_1^{x_k} x^{−s} 2Re(x^{ρ_k−1})(1−1/x)/log x dx, which is entire.
- **Convergence.** Integrate by parts in u = log x, with g(u) = (1 − e^{−u})/u (bounded, with integrable g′). This
  gives |E_k(s)| ≤ C(1 + x_k^{max(0, β−σ)})/min(|t − γ_k|, |t + γ_k|), and also R_k − 1 = O(1/|t ∓ γ_k|).
  - Fix r_* ∈ (0, β − 1/2) and suppose **Σ_k m_k x_k^{r_*}/γ_k < ∞**.
  - Then the product and Σ m_k E_k converge locally uniformly on {σ > β − r_*}, away from the ρ_k.
  - So **ζ_C is meromorphic on σ > β − r_*, with its only pole at s = 1 and zeros exactly at ρ_k, ρ̄_k, of
    multiplicity m_k.** The other poles of R_k lie at Re = β − 1 < 0.
- **Discretisation.** Draw one prime per unit-mass interval of w (H/DMV/Broucke–Vindas). H's exactness proof (README
  §3) applies verbatim, because it uses only |I_j| ≪ log x_j, which holds since w ≍ 1/log x. So ζ_P = ζ_C e^{Z}, with
  Z analytic on σ > 1/2.
  - Hence the discrete Beurling system has **exactly the same zeros, with multiplicities**, on
    σ > max(1/2, β − r_*).
  - It has an Euler product, and (R) holds a.s. (μ_P ∈ {0, ±1}; products of continuous draws are a.s. distinct).
  - Density holds trivially whenever the γ_k are sparse.

**(A) Log-sparse: the weak target FAILS (PROVED, given the construction).**
- Take γ_k = γ_0·8^k and all m_k = 1. Then Σ x_k^{r_*}/γ_k < ∞ for every r_*, since x_k is polynomial in k.
- The strip |σ − β| < r holds N_S(T) = log_8 T + O(1) zeros up to height T.
- By W1(b), meas E(T) ≤ 2r·log_8 T + O(1) at **every** planted zero, for every admissible r. So κ = 0.
- This is an object with **infinitely many** off-line zeros, all on σ = β, that violates the weak target at every one
  of them.
- Growth: on |σ − β| ≤ r, |log ζ_C| ≪ 1 + x_{k(t)}^{r} ≪ (log t)^{r/(1−β)}, which is ≪ log t when r < 1 − β (PROVED
  from the bound on E_k). So ζ_C has polynomial growth and polynomial decay there: mild, Lindelöf-type behaviour.
- (F) for the discrete system: not established. A Broucke–Vindas Perron argument looks feasible given the growth
  bound, but it is CONJECTURED and not written out.

**(B) Power-sparse, all zeros simple: W1 gives only κ ≤ η (PROVED). Whether κ = η is CONJECTURED.**
- Take γ_k ≍ k^{1/η}. The convergence condition Σ (k+1)^{r_*/(1−β)} k^{−1/η} < ∞ holds iff η < (1−β)/(1−β+r_*).
  So η can be taken close to 1 when r_* is small.
- Then N_S(T) ≍ T^η, and W1 caps meas E(T) at 2r·T^{η+o(1)}.
- The weak target with κ = η needs a positive fraction of the planted zeros to be *shape* matches. That is,
  ζ_P(s + i(γ_k − γ_0)) must be within m of ζ_P(s) on ∂D, and not merely have a zero inside.
  - Near each ρ_k, ζ_P = (s − ρ_k)·G_k(s). G_k contains the random factor e^{Z}, whose values near different heights
    are asymptotically independent.
  - So a Bagchi-type support heuristic predicts a fixed positive matching probability per zero. That gives
    meas E(T) ≍ T^η, and **the weak target would HOLD with κ = η**.
  - CONJECTURED (heuristic only). Testing it numerically is out of reach here: x_k grows like k^{1/(1−β)}, so a few
    zeros already need primes beyond 10⁸.

**(C) Power-sparse with a parity mismatch: the weak target FAILS (PROVED, given the construction).**
- Take m_0 = 1 and m_k = 2 for k ≥ 1, with γ_k ≍ k^{1/η} as in (B).
- The gaps γ_{k+1} − γ_k ≥ (1/η)·k^{1/η−1} > 2r once r < 1/2, and D around ρ_0 contains no other planted zero.
- **Region (bb).** D must lie where the zero set is exact: take r < r_*, so that the strip |σ − β| < r lies inside
  {σ > max(1/2, β − r_*)}, where ζ_P is meromorphic and has exactly the planted zeros. The same restriction applies
  to (A) and (B).
- Then exactly W2's argument applies: for τ ≥ r, D + iτ contains 0 or 2 zeros, never 1. So **E(T) ⊂ [0, r), while
  N_S(T) ≍ T^η.**
- This is the arithmetic (Beurling) form of W2. It has an Euler product, (R), density, and T^η off-line zeros in the
  strip, with η allowed close to 1, yet bounded recurrence.

**Label discipline (bb).**
- (A)–(C) establish Euler product + (R) + density only. They do **not** establish any (F): the discrete (F) of BZ∞
  is CONJECTURED/OPEN. BZ∞ is nowhere a θ-calibrated object, and it calibrates nothing that uses (F).
- "PROVED in outline" rests on H's exactness proof (README §3) applying verbatim to the infinite-product
  discretisation. Nobody has checked that independently.

**What (A)–(C) say about the converse.**
- Among Beurling objects with Euler product + (R) + density:
  - log-sparse infinitely many off-line zeros ⇒ the weak target fails (a theorem);
  - T^η-sparse ⇒ undecided by counting alone. It can fail (C, a theorem). It probably holds when the zeros are
    simple and the tail is random (B, CONJECTURED).
- So the weak target is not a function of the zero count. It is a function of the count *and* of the shape
  statistics at the zeros. W1 is the only direction that counting decides.
- For ζ under the hypothesis this means two things:
  - even a proof that one off-line zero forces T^κ companions (the (3.1) propagation statement) would **not** by
    itself give the weak target;
  - one would also need the companions to be shape matches, which is F1's (W) again at power κ.

---

## 2. Candidates and their ingredients

### 2.1 Selberg zeta with an exceptional eigenvalue: the unconditional calibration object

**The function.** Let Γ ⊂ SL₂(R) be discrete with vol(Γ\H) < ∞. Then
Z_Γ(s) = Π_{γ ∈ Prim(Γ)} Π_{n≥0} (1 − N(γ)^{−s−n}), for Re s > 1.

From Hashimoto §1.2 (CITED-READ):
- Z_Γ continues meromorphically to C and has order 2. Here and below, "order 2" means the growth order of Z_Γ, which
  is the order its FE completion carries; it is not a Selberg-class degree.
- **Its singular points in 1/2 < Re s ≤ 1 are a simple zero at s = 1 and at most finitely many zeros on the real
  line.**
- Prime geodesic theorem: π_Γ(x) = li(x) + Σ_{1/2<ρ<1} li(x^ρ) + O(x^{3/4+η}). For SL₂(Z), principal congruence
  subgroups and quaternion groups the exponent is better (25/36, 7/10).

The real zeros s_j ∈ (1/2, 1) are the exceptional eigenvalues λ_j = s_j(1 − s_j) < 1/4 (FROM MEMORY, standard).

**Existence with s₁ in the universality strip (PROVED in outline + CITED).**
- Γ(2)/{±1} is free of rank 2 (FROM MEMORY, standard), so it surjects onto Z. Let Γ_n be the kernel of
  Γ(2) → Z → Z/n. It has index n in Γ(2), hence finite index in SL₂(Z) (taking preimages in SL₂).
- **Test-function bound.** Γ_n\H is n copies F_0, …, F_{n−1} of a fundamental domain of the Z-cover, glued
  cyclically.
  - The gluing arcs are cusp-to-cusp, because every non-trivial map F₂ → Z is non-zero on some parabolic generator.
    So some cusps of Γ_n have width ≍ n.
  - Take u = cos(2π j/n) on F_j, interpolated linearly across a fixed-width collar of each gluing arc below height
    Y₀, and cut off with χ(y/Y₀) above Y₀ in the wide cusps, then subtract the mean.
  - The Dirichlet energy is conformally invariant, ∫(u_x² + u_y²) dx dy. In the wide cusps the x-variation costs
    ≍ Y₀/n and the cutoff costs ≍ n/Y₀. The compact parts of the collars cost ≍ n·(1/n)² = 1/n. Meanwhile
    ‖u‖² ≍ n.
  - With Y₀ = n this gives λ₁(Γ_n) ≤ C/n → 0. The continuous spectrum begins at 1/4, so for large n this is a
    discrete eigenvalue.
  - PROVED in outline only. The construction is the standard cyclic-cover / amenable-cover argument (Selberg;
    Brooks; attributions FROM MEMORY). The constants have not been written out.
- Risager, Remark 1.2 (CITED-READ): "For general Riemann surfaces of finite volume it is known that small eigenvalues
  may occur – both residual and cuspidal."
- Congruence groups have λ₁ ≥ 975/4096 (Kim–Sarnak, CITED-READ as quoted by Risager §1). So Γ_n with
  λ₁ < 975/4096 is necessarily **non-congruence**.
- Taking λ₁ < 5/36 gives s₁ = 1/2 + √(1/4 − λ₁) > 5/6.

**Recurrence near s₁ (PROVED: W1′(ii)–(iii)).**
- Take D = {|s − s₁| ≤ r} with r < min(s₁ − 1/2, 1 − s₁) and r below the distance from s₁ to the other real zeros.
- On S = {|σ − s₁| ≤ r, t ≥ −r}, the only zeros of Z_Γ are the real ones, and there are finitely many (Hashimoto).
  There are no poles there either.
- So **E(T) ⊂ [0, r) for all T. The weak target fails at s₁, with bounded recurrence.**
- n_D is the multiplicity of λ₁. The bound needs no knowledge of it.

**The same object recurs everywhere else (CITED-READ, Hashimoto Thm 1.4).** Let Γ be a finite-index subgroup of SL₂(Z),
"not necessarily congruence". Let K be compact with connected complement in 5/6 < Re s < 1, and let f be non-vanishing
and continuous on K, analytic inside. Then

  liminf (1/T) meas{τ ∈ [0, T] : max_K |Z_Γ(s+iτ) − f(s)| < ε} > 0.

Hashimoto's proof works on a rectangle U ⊂ {5/6 < Re s < 1} "not including the zeros of Z_Γ(s)" (§4, CITED-READ).
So real zeros in the strip are allowed and avoided. Applied with f = Z_Γ on a zero-free disc, this gives κ = 1
self-recurrence at every zero-free disc in 5/6 < σ < 1, on the same Z_{Γ_n} whose zero disc has bounded recurrence.

This is the sharpest calibration available. One object has, unconditionally and side by side:
- positive-density recurrence at every zero-free target, from a genuine Voronin-type limit theory;
- O(1) recurrence at its off-line zero.

**Ingredients of Z_{Γ_n}.**

| ingredient | Z_{Γ_n} | label |
|---|---|---|
| Euler product | yes, over primitive geodesics. Local factors Π_{n≥0}(1 − N^{−s−n}) have infinite degree. The Beurling form ζ_Γ := Z_Γ(s+1)/Z_Γ(s) = Π_γ (1 − N(γ)^{−s})^{−1} | PROVED (telescoping) |
| Dirichlet series over ℤ | **no**. The frequencies are log N(γ), with N(γ) = ε(t)² and ε(t) = (t + √(t²−4))/2 for integer trace t (quadratic units) | CITED-READ (Hashimoto §4) |
| integrality | partial: the traces are integers, the norms are not | CITED-READ |
| Q-linear independence | for a subfamily T of traces, {log ε(n) : n ∈ T} is Q-independent (Hashimoto Lemma 4.1). The full set has huge multiplicities | CITED-READ |
| limit law / universality | yes, 5/6 < σ < 1 (Thm 1.4) | CITED-READ |
| functional equation | yes, with a non-Γ-type archimedean factor (Barnes double gamma / scattering determinant), order 2; N(T) ≍ T² zeros on σ = 1/2 | FROM MEMORY (order 2: CITED-READ) |
| Selberg-class Γ-factor (degree d, order 1) | **no** | PROVED (order 2) |
| (R) | **no** in both senses. Automorphic: the Selberg eigenvalue conjecture (the GL₂ archimedean Ramanujan analogue) fails by construction. Coefficient sense: the norm multiplicities are class-number sized | first PROVED by construction; second FROM MEMORY |
| (F) | prime side: π_Γ = li + li(x^{s₁}) + O(x^{3/4+η}). Integer side: ζ_Γ has a pole at s₁, so N_Γ(x) = Ax + Bx^{s₁} + …, and F_θ fails for θ < s₁ | CITED-READ; PROVED (Perron/Tauberian, routine) |
| density | yes, trivially: finitely many off-line zeros | CITED-READ |
| sign in the explicit formula | **opposite to ζ's hypothetical zero.** The zero of Z_Γ at s₁ is a pole of ζ_Γ and enters the prime count as +li(x^{s₁}), like the main term. It is an eigenvalue of a self-adjoint Δ ≥ 0, so Weil-type positivity holds | PROVED (from the li(x^ρ) sign and ζ_Γ = Z(s+1)/Z(s)); spectral reading FROM MEMORY |
| why the zeros are finite | spectral: Δ is self-adjoint, so zeros lie on σ = 1/2 or on [0, 1], and the small eigenvalues are discrete and finite | FROM MEMORY, standard |

### 2.2 BZ (track H): Euler product + (R) + F_{1/2} + density

The facts are from H's README (CITED-2ND, via H; bb-reviewed).
- Euler product (a genuine Beurling system).
- (R): μ_P ∈ {0, ±1}.
- F_{1/2}: COMPUTED to 2·10⁶, CONJECTURED asymptotically. ζ-strength F_0 FAILS.
- Off-line zero set in σ > 1/2 exactly {ρ, ρ̄}, ρ = 0.85 + 14.134725i, for every realisation (PROVED by H/bb).
- Density by construction.
- No FE, no integrality.

**Recurrence (PROVED).** Take r < 0.15. The only zero in S with τ ≥ 0 relevant is ρ, since ρ̄ has Im < 0. So
E(T) ⊂ [0, r) by W1(b) applied to the single zero; F1's τ ≈ −2γ hit is at negative τ. **The weak target fails, with
bounded recurrence.** F1's scan (§4.5 there) is the float check up to T = 400. WALL-3 R (`wall3/R/resonance.md` §3.3, CITED-2ND via R)
found 0 hits for τ ∈ [1, 150) under every resonator weight, with min 16-point sup/m = 2.95. R also found that every
resonator-reweighted law gives the zero-carrying ball measure 0 for density objects. §4 here extends the scan.

**The numerical object.** H's `value` evaluates BZ_X = ζ_C · exp(Z_X), with discrete primes ≤ X and the continuous
density beyond. Its zero set in Re s > 0 is also exactly {ρ, ρ̄} (PROVED). log ζ_C has log(s − ρ) terms and a pole
only at s = 1 in σ > 0. Z_X is a finite sum of −log(1 − p^{−s}), analytic for σ > 0, minus an entire integral. So
**W1 applies to the numerically evaluated object exactly**, at every X, and not only to the limit. It is a mixed
(discrete + absolutely continuous) generalized number system with an Euler product in the measure sense.

**Sign.** ρ is a pole of 1/ζ_P and enters the prime count with −li(x^ρ), as a hypothetical ζ-zero would. In this
respect BZ is closer to ζ than Z_Γ is.

**Zero-free recurrence.**
- log P_j are a.s. Q-linearly independent (PROVED: each rational relation is a null set for continuous draws).
- A Bagchi/universality theorem for BZ is **not proved**: it would need mean-square input in the strip, which needs
  (F) and is CONJECTURED.
- §4 gives float evidence that zero-free discs do recur.

### 2.3 DMV

Facts read: Broucke §6.2, `wall2/H/refs/2409.10051.txt`, CITED-READ.
- DMV construct, for each θ ∈ (1/2, 1), a Beurling system with N(x) = Ax + O(x^θ) and "infinitely many zeros on the
  contour σ = 1 − a/log(|t|+2)".
- For fixed α > θ, N(ζ_DMV; α, T) = Ω(T^{2λ(1−α)}).

**What W1 says.** Take a disc around a zero ρ0 on the curve, with r < 1 − β0. The curve leaves the strip
|σ − β0| < r for t > exp(a/(1 − β0 − r)), so only **finitely many curve zeros** lie in the strip (PROVED). If those
were all of DMV's zeros there, the weak target would fail at every DMV disc.

The Ω-bound does not decide this. N(α, T) counts every zero with β ≥ α, including the curve zeros at large height,
which lie at β → 1, *outside* the strip. So the Ω-bound is compatible with a finite strip count (PROVED: the curve
zeros alone have β ≥ α eventually, for every α < 1). Whether DMV has other zeros in a fixed strip is not in the read
sources. "No zero to the right of the curve" (CITED-ABS) constrains only the right side.

**Status: OPEN**, not "probably satisfies". No mechanism for recurrence is known. Broucke's density theorem gives
o(T) only in α > (1+θ)/2, and by Prop. A (F1) any limit law gives the zero ball probability 0 there. The most likely
outcome is that DMV also FAILS, but that is SPECULATIVE.

DMV's ingredients: Euler product, F_θ (θ > 1/2), density in α > (1+θ)/2, no FE, no integrality (F1 §4.1,
CITED-2ND).

### 2.4 Other objects with FE + Euler product and finitely many off-line zeros

- **Ihara and graph zetas** (FROM MEMORY). For a finite regular graph, Z is rational in u = q^{−s}, so it is
  periodic in t. A non-Ramanujan graph gives off-line singularities that recur exactly, so κ = 1 by W3. For metric
  graphs, det(I − B(s)) is an exponential polynomial and hence almost periodic in vertical strips: κ = 1 again, with
  ≍ T zeros. These are **not** calibrations of the "no" side.
- **Epstein zeta functions** (FROM MEMORY). They have an FE and no Euler product. For class number > 1 they have
  ≫ T off-line zeros (Davenport–Heilbronn type, as for DH and EP5), and some have real zeros in (1/2, 1). They are on
  the "holds" side or undetermined, not a "no"-side calibration.
- **Dirichlet L with a real zero in (1/2, 1)**, the Siegel scenario. This is hypothetical, not an object. If such a
  zero were isolated in its strip, it would be a ζ-strength "no"-side object. The weak target for L-functions excludes
  exactly this (§3).
- **Function-field L-functions of curves.** RH holds, so there is nothing to calibrate. The FF fakes are periodic:
  κ = 1.
- **Selberg-class elements** (FROM MEMORY / CONJECTURED). No element with an off-line zero is known (GRH is expected
  for all of S). Track S's "almost-S" fakes are the natural place to look for one with *finitely many* off-line
  zeros. I know of none: dropping one axiom in the known constructions (sums of Euler products, Epstein) produces
  ≫ T off-line zeros, not finitely many.

### 2.5 TW and TWI (WALL-3 B; S §4.3, CLOSED by bb's referee): ordinary primes. UNDER RH; a valid kill for any RH programme, not an unconditional counterexample. ADOPTED.

Sources:
- the objects: `wall3/B/beurling3.md` (CITED-2ND, B unreviewed);
- the hypothesis checks: S §4.3 (CITED-2ND);
- the review: `[auditor's tree]/review_wall4_S/REVIEW_wall4_S_2026-10-14.md` item (5) and Addendum (CITED-READ; AI review
  by session bb, not a human referee). It marks §4.3 **CLOSED**.

**The object is the FIXED TW**, track B's real object (`wall3/B/twist.py`):
- TW_fix(s) = [finite untwisting product] · ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0));
- ρ0 = 0.85 + iγ0, γ0 = 14.134725141734693;
- the primes p < x₁ = 2^{1/(1−β0)} ≈ 101.6 are left **untwisted**.

Facts, as stated in bb's Addendum:
- The untwisting multiplies the raw TW by a finite product, holomorphic and non-zero for σ > β0 − 1. So the zero at
  ρ0 and the recurrence bound carry over unchanged.
- **a(n) > 0 for all n.** Every local coefficient is > 0; bb recomputed min a(n) = 0.0075 for n ≤ 2·10⁴.
- The raw TW has 1170 negative a(n) up to 2·10⁴, all coming from a(23) and a(53). "Mixed sign" remarks refer to the
  raw TW only.

**BDR-deletion: the preferred integer-coefficient witness (bb), with TWI secondary.** The object is from WALL-5 D1
§D.4 and KT37 (`wall5/D1/frontier.md`, CITED-2ND via D1). D1 read BDR = Broucke–Debruyne–Révész,
arXiv 2309.01567, §5.
- **Object.** P' = ℙ \ supp(P_S): a Broucke–Vindas random deletion of rational primes with F(x) = Σ_{p≤x} p^{α−1},
  for α ∈ (1/2, 4/5). Then ζ_{P'}(s) = ζ(s)·Π_{p∈supp S}(1 − p^{−s}).
  - Integer coefficients, with multiplicities 0/1 and support ⊆ ℙ.
  - Euler product over a subset of the rational primes.
  - (R).
- **Zeros (D1, PROVED in sketch; conditional on QRH(1 − α/2), on BDR's published a.s. statements, and needing no
  Lemma L).** On Re s > α/2, ζ_{P'}/ζ has exactly one zero, s = α, which is simple and **real**. It has no poles there,
  because the poles at ρ′ + α − 1 have Re ≤ α/2. So ζ_{P'} has zeros α and the ζ-zeros.
- **Weak target (PROVED here, by W1′(iii)).** Take D = {|s − α| ≤ r} with r < min(1 − α, 3α/2 − 1). Under
  QRH(1 − α/2), ζ has no zeros with Re ≥ α − r > 1 − α/2. So the strip's only zero is the real α, and
  **E(T) ⊂ [0, r): the weak target FAILS.**
  - At α = 0.75 this means r < 0.125, and QRH(0.625) suffices.
  - D1 notes that QRH(0.6) suffices on its pointwise window α ∈ (0.7192, 0.8).
  - The disc is centred on the real axis, so S contains t ∈ [−r, 0). It stays away from s = 1 because α + r < 1.
- **(F).** θ_pw ≤ 1/(3−α) + ε, and α lies beyond (1+θ_pw)/2 for α > 0.7192 (D1, under the same conditions).
- **Why it is preferred over TWI.**
  - It rests on QRH(1 − α/2), weaker than RH, and on a published a.s. estimate (BDR (5.5)), not on B's unwritten
    Lemma L.
  - Its single off-line zero is real, so the target fails with no ζ-zero hypothesis beyond QRH.
  - Status: conditional (QRH), almost-sure, non-explicit. A valid kill for any RH or QRH(1 − α/2) programme; not an
    unconditional counterexample.

TWI (secondary) is B's random integer-multiplicity version (B §3.2). Each prime p ≥ x₁ gets multiplicity m_p ∈ {0, 1, 2}, and the
generalized integers are the ordinary n with multiplicities a(n) ∈ Z≥0.

**The property that gives bounded recurrence** (PROVED given the cited zero sets; referee: SOUND, CLOSED).
- Hypothesis: **ζ(s) ≠ 0 in β0 − r ≤ σ ≤ β0 + r.** RH suffices.
- Then TW_fix's only zero in S = {|σ − β0| ≤ r, t ≥ γ0 − r} is ρ0, which is simple. Its cofactor is non-zero: ARB
  via S, and bb's |TW(ρ0 + 1e−8)|/1e−8 = 0.1240590 = |ζ(ρ0)/ζ(1+2iγ0)|. So n_D = 1 and N_S(∞) = 1.
- W1′(ii) gives **meas E(T) ≤ 2r for all T** (indeed E(T) ⊂ [0, r) by W1′(iii)-type reasoning, since ρ0 is the only
  zero). **The weak target FAILS.**
- **Radius: r < β0 − 1/2 = 0.35** (lead's override, from the referee).
  - Since τ ≥ 0, S has t ≥ γ0 − r > 0. So it excludes s = 1 and ρ̄0.
  - TW_fix is analytic on Re s = 1 away from t = 0, with no zeros in σ ≥ 1 (Euler product and ζ(1+it) ≠ 0).
  - The condition r < 1 − β0 is unnecessary.
  - Counting ρ̄0 (bound 2r·2) is needed only if τ ranges over [−T, T].
- **Meromorphic Rouché: CLOSED** (referee). W1(a) is the meromorphic form: it applies the argument principle to h/F,
  with |h/F − 1| < 1 on ∂D. It uses F only on D̄ + iτ. Poles elsewhere, including TW's at ρ_ζ + ρ0 − 1, are
  irrelevant, and a pole on ∂D + iτ is impossible for τ ∈ E.
- **TWI.** The same argument applies a.s. on Re s > β0/2, under RH (B §3.2). Its branch points at Re ≤ β0/2 = 0.425
  lie outside S. Lemma L is needed only for TWI's θ, not for W1.
- Numerics (CITED-2ND, bb): with r = 0.1, sampled τ give max|ΔTW|/m < 1 only at τ ≤ 0.04. This is consistent, not a
  proof.

**Logical status (referee's wording).** This is a conditional "no"-side calibration. An unconditional proof that
"TW-satisfied inputs ⇒ weak target" would disprove RH. **So it is a valid kill for any RH programme, but it is not an
unconditional counterexample.**

**Slightly weaker hypothesis (PROVED, W1(b)).** Unconditionally, meas E_TW(T) ≤ 2r·(1 + N_ζ^{S}(T)). So TW also fails
the weak target if ζ has only T^{o(1)} zeros in the strip. Unconditionally, its exponent is ≤ θ*(β0 − r).

**Ingredients TW/TWI have that Z_{Γ_n} and BZ lack** (the point of adding them):

| ingredient | TW | TWI | Z_{Γ_n} | BZ |
|---|---|---|---|---|
| Euler product over the **ordinary primes** | yes (ϑ = 0) | yes (multiplicities 0, 1, 2) | no (geodesics) | no (Beurling) |
| support in ℕ (integer frequencies) | yes | yes | no | no |
| **integer coefficients** a(n) ∈ Z | no (real, mixed sign) | **yes** (a(n) ∈ Z≥0) | no | no |
| positive prime weights | yes (1 − 2p^{β0−1}cos(γ0 log p) after the finite correction; S/B) | yes (multiplicities ≥ 0) | yes | yes |
| **a(n) > 0** | yes (TW_fix; bb Addendum) | yes (a(n) ∈ Z≥0) | yes (Z_Γ's ζ_Γ = Z(s+1)/Z(s) has a(n) ≥ 0) | yes (Beurling) |
| (R) | yes (\|coeff of 1/TW\| ≤ d₃(n)) | yes (\|μ\| ≤ 2^{ω(n)}) | no | yes |
| density | yes, every ζ exponent (unconditional) | yes (under RH, as for TW) | yes | yes |
| (F) θ < 1/2 | θ = 1/(4−2β0) = 0.435 (under RH; bb/B) | θ = 0.465 (under RH + Lemma L, which B marks CONJECTURED until written) | no (θ ≥ s₁) | θ = 1/2 (CONJECTURED) |
| FE | no | no | yes (order 2) | no |
| universality / limit law | not proved | not proved | yes | not proved |

So, conditional on RH, **the weak target is not a consequence of {Euler product over ℕ's primes, positive weights,
support in ℕ, (R), density, θ < 1/2}** (TW). Adding **integer coefficients** changes nothing:
- **BDR-deletion** shows this under QRH(1 − α/2), with support ⊆ ℙ and multiplicities 0/1. It is the preferred
  witness.
- **TWI** shows it under RH. Its θ needs Lemma L; W1 does not.

What remains uncalibrated is bb's disjunctive core, quoted by S §3.4: "integer coefficients, a Γ-FE, or (F) at
θ ≤ (3−√5)/2 ≈ 0.382, any one of them". BDR-deletion (preferred; under QRH(1 − α/2)) and TWI (secondary;
under RH) remove the first disjunct for the weak target. WALL-5's N8 and ζ_A remove ζ-strength (F) on its own (§3.2). That leaves **a Selberg-class (Γ-)FE, or ζ-strength (F) together with integer multiplicities**.

**SYM** (S §3.5) = ζ/∏ζ(s ± (1−ρ0)).
- It has an FE, with a Γ-ratio of degree −3.
- It has finitely many explicit off-line zeros, plus ζ's.
- Its poles lie on Re 0.65 under RH, outside S for r < 0.15.
- It fails the weak target by W1, under RH.
- It shows that "a non-Selberg FE + density" does not give the weak target. It is weaker evidence than Z_Γ, which is
  unconditional and has a natural FE.

**Conclusion of §2.** The "no"-side calibration objects with arithmetic content:
- **unconditional:** Z_{Γ_n} (finitely many off-line zeros), BZ (one pair), and BZ∞ (§1.6: infinitely many,
  log-sparse; or T^η with a parity mismatch);
- **under RH:** TW and TWI (one pair, ordinary primes; TWI with integer coefficients), and SYM.

F = BZ·Q² (§1.3) is logical only.

---

## 3. Consequence: what the weak target for ζ would need

**(3.1) The weak target is a propagation statement (PROVED, W1′(iv)).** For ζ at a hypothetical ρ0: weak target ⇒
N_S(T) ≥ (n_D/2r) T^κ infinitely often. So **one off-line zero would force polynomially many off-line zeros within
distance r of the line σ = β0.** Every r ↓ 0 is allowed, and the strip shrinks with it. Density caps this at
T^{θ*(β0 − r)} (F1, Corollary 1). So the weak target asks for a T^κ lower bound strictly inside an upper-bound window
that is already known. It is the T^κ version of F1's "honest form of (W)".

**(3.2) It must fail for Z_{Γ_n}, BZ, BZ∞, N8, ζ_A and (under RH or QRH) TW/TWI/BDR-deletion.** Any argument for (3.1) must use an input that is false
for all of them.
- Z_{Γ_n} has finitely many off-line zeros because of **spectral self-adjointness**. That is a positivity structure ζ
  is not known to have, and its sign in the explicit formula is opposite.
- BZ has them because it was planted on a continuous measure.

Ingredients ζ has and the "no"-side objects lack (PROVED as a table reading of §2.1, 2.2 and 2.5 and of WALL-5's N8 and
ζ_A, given those sources; the TW column is conditional on ζ having T^{o(1)} zeros in TW's strip). Two columns come from
WALL-5 (added after bb's part-2 review):
- **N8**: `wall5/LEAD_NOTES.md` §N8 (CITED-2ND; bb in-session check; ARB by T, `wall5/T/N8_continuous.cert.json`).
  It is the continuous Beurling system dΠ = (1 − 2u^{β0−1}cos(γ0 log u)) du/log u on [u0, ∞), with
  log ζ_P = E1((s−1)v0) − E1((s−ρ0)v0) − E1((s−ρ̄0)v0). It has:
  - an Euler product (exp of ∫u^{−s}dΠ, with dΠ ≥ 0);
  - (R) in the measure sense (|dM| ≤ dN);
  - **F_0: N = Ax + B + O(x^{−a})**;
  - exactly one off-line pair ρ0, ρ̄0, with ρ0 = 0.85 + 14.1347i;
  - density, trivially.

  By W1′(ii)–(iii) it fails the weak target **unconditionally**: E(T) ⊂ [0, r) for r < β0 − 1/2.
- **ζ_A**: `wall5/D1/frontier.md` §B.3 (CITED-2ND, D1, PROVED in sketch). It is the same construction with
  discrete (atomic) support and positive real weights. It has zeros exactly ρ0 and ρ̄0, growth ≪ |t|^ε, and N_A =
  Ax + O(x^{ε}), i.e. θ = 0 as an infimum. It fails the weak target unconditionally, by W1.

| ingredient | ζ | Z_{Γ_n} | BZ | N8 | ζ_A | TW / TWI (under RH, §2.5) | candidate for the extra input? |
|---|---|---|---|---|---|---|---|
| Euler product | yes | yes (geodesics, infinite-degree local factors) | yes | yes (measure) | yes (atomic) | yes (rational primes) | no |
| FE with archimedean factor | yes (degree 1, Γ(s/2)) | yes (FE of order 2) | no | no | no | no | only in its Selberg-class form |
| **Selberg-class FE (degree d, order 1)** | yes | no | no | no | no | no | **yes** |
| universality / limit law | yes | yes | not proved | not proved | not proved | not proved | no: Z_Γ has it |
| Q-independent frequencies | yes (log p) | subfamily | a.s. | n/a (continuous) | not checked | yes | no |
| integer frequencies (Dirichlet series over ℕ) | yes | no | no | no | no | yes | no: TW has it |
| integer coefficients / multiplicities | yes | no | no | no | no (real weights) | TW no; **TWI yes**; BDR-deletion yes | not alone: BDR-deletion (QRH(1 − α/2)) and TWI (RH) have them |
| ζ-strength (F): θ ≤ 0.382, or F_0 | yes | no (F_θ only for θ ≥ s₁) | no (F_{1/2}) | **yes (F_0)** | **yes (θ = 0, infimum)** | no (0.435 / 0.465; BDR-deletion ≤ 0.4545) | not alone: N8 and ζ_A have it |
| **ζ-strength (F) together with integer multiplicities (or arithmetic positions)** | yes | no | no | no | no | no | **yes** |
| (R) | yes | no | yes | yes (measure) | yes (measure) | yes | no |
| density | yes | yes | yes | yes | yes | yes | no |
| ζ-sign of the off-line term (Weil-positivity violating) | yes, hypothetically | no | yes | yes | yes | yes | no |

**Corrected conclusion (bb, part 2).** ζ-strength (F) **alone** is not a remaining candidate. N8 has F_0 and ζ_A has
θ = 0, and both fail the weak target unconditionally. Integer coefficients alone are not a candidate either, but only
conditionally (BDR-deletion under QRH(1 − α/2), TWI under RH).

So a proof of even the weak target for ζ must use one of the following, and use it to produce *propagation of
zeros*:
- **ζ-strength (F) TOGETHER WITH integer multiplicities (or arithmetic positions of the primes)**; or
- **a Selberg-class functional equation**.

By §1.6(C) it would also need *shape* control at the companions.
- Unconditionally, **real-weight F_0 is calibrated "no"** (N8, ζ_A).
- Integer coefficients without ζ-strength (F) are calibrated "no" only conditionally (BDR-deletion, TWI).
- No known object has both ζ-strength (F) and integer multiplicities together with an off-line zero. That
  combination, and the Selberg-class FE, are the uncalibrated core for the weak target.
- Every other listed ingredient is shared with a "no"-side object.

This is consistent with the PLAN's lattice. The full (W) needed "archimedean Γ-factor + FE + Euler product over
independent primes + density + ζ-strength (F)", and W finds that **the weak target needs the same core**: nothing in it
can be dropped on W's evidence. W's contribution is that universality / limit laws, the Euler product, an FE in
general (non-Selberg) form, (R), integer frequencies and density are each insufficient **even for T^κ**. E and F1 had
left that open for the weak form, and E had called the weak target uncalibrated.

**(3.3) What is known in the needed direction (FROM MEMORY; none of these sources was opened this session).**
- No theorem of the form "one off-line zero ⇒ infinitely many" is known for ζ or for any Selberg-class element. In
  particular "ζ has finitely many off-line zeros ⇒ RH" is, to this track's knowledge, open (CONJECTURED as a
  statement of the literature's state).
- Known one-zero-influences-others phenomena go the **opposite** way:
  - Deuring–Heilbronn repulsion: an exceptional real zero pushes other zeros of L(s, χ) mod q away from σ = 1.
  - Siegel-zero consequences for zero spacing (Conrey–Iwaniec, and Heath-Brown on twin primes) push zeros *onto* or
    *towards* the critical line at moderate heights.
  - Turán's method (WALL-3 P) turns one zero into large oscillation of primes, not into more zeros.
- So the weak target for Dirichlet L-functions would in particular say: **a real exceptional zero cannot be isolated
  in its own strip.** It must carry T^κ companions. That is not known, and it is opposite in direction to everything
  the Deuring–Heilbronn circle proves. (For a fixed β0 ∈ (1/2, 1), Deuring–Heilbronn's excluded region
  1 − c log(…)/log(qT) eventually leaves the strip, so there is no contradiction, only no support.)

**(3.4) Comparison with track S** (`wall4/S/selberg.md`, unreviewed, read after §§1–2 here were drafted).
- **Agreement.**
  - S finds the load-bearing S-axioms to be the standard-Γ FE (iii) together with (ii). Its unconditional "no"-side
    survey (DH, EP5, ZP, ZP5, SH keep the FE and fail density; TW and SYM keep density and break the FE) matches
    W's table: no known object has a Selberg-class FE, density, and an off-line zero.
  - S's KT27 (right-half-plane blindness) is W's KT28 restricted to σ > 1/2 inputs, calibrated by TW. W adds two
    unconditional calibrators. Z_Γ carries an FE and a universality theorem, which TW lacks. BZ carries a Beurling
    Euler product.
- **S's §4.3 TW claim: CONFIRMED by W (§2.5)**, under a weaker hypothesis than S's: T^{o(1)} ζ-zeros in the strip,
  rather than RH + Lindelöf.
- **S's §4.2 "weak target inside S: OPEN, not RH-equivalent"** agrees with (3.1)–(3.3). In S terms the weak target
  for F ∈ S at a counterfactual zero is propagation of zeros, and no S-internal theorem gives it.
- **The open interface, sharpened.** Is there an almost-S object that keeps the standard FE and (ii) and has
  finitely many (or T^{o(1)}) off-line zeros? By W1 it would be a weak-target "no" calibration for free, and it
  would show the FE is not load-bearing for the weak target. S reports none.
  - Every FE-keeping fake S built has ≫ T off-line zeros.
  - Z_Γ keeps an FE, but of order 2 and not over ℤ.
  - If no such object exists, then "an FE of Selberg type forces off-line zeros to be ≫ T or 0" is an S-internal
    rigidity statement. It is the (3.1) propagation statement in S language, and it is not known.
- SPECULATIVE: the ingredient most likely to carry propagation is the **degree-1 / order-1 FE combined with integer
  coefficients**, the only rows that every "no" object lacks. W gives no mechanism for it.

---

## 4. Numerics (COMPUTED, float)

All scans:
- use H's `beurling.BZ`, seed 20261014, with r = 0.04 and 64-point circles;
- use a 16-point prefilter, whose sup is a lower bound for the 64-point sup, and a 64-point recheck;
- use a τ grid, so the measure is estimated as (#hits)·dt;
- were single-threaded, with at most 2 processes.

A grid can miss recurrence intervals shorter than dt. For the zero discs this does not matter, because W1 is the
theorem and the scan is only a sanity check.

### 4.1 Zero disc of BZ, extended (`w_scan.py`, `out/w_scan_X1e6_zero.json`)

COMPUTED (float), BZ_X with X = 10⁶ (77 946 primes, same as F1); τ ∈ [400, 4000), step 0.04 (90 000 shifts).
- ε = m = 0.158754, float winding 1.0000.
- **0 hits.** The minimum 16-point sup/m over the whole range is **2.574**. The 16-point sup is a lower bound for the
  64-point sup, so the margin is at least that.
- Together with F1 (τ ∈ [−50, 400): hits only at |τ| ≤ 0.02 and τ ≈ −2γ) and WALL-3 R (τ ∈ [1, 150): 0 hits, margin
  2.95), the float evidence matches W1′(iii): E(T) ⊂ [0, r) up to T = 4000.
- The margin stays well above 1 (2.57 at worst), so the step-0.04 grid is not hiding near-misses. That would need
  sup/m to dip from ≥ 2.57 to < 1 between grid points, against the shift-Lipschitz scale of ζ_P. This is a heuristic
  argument, not a bound.

### 4.2 Zero disc vs zero-free controls on the same object (`w_scan.py`, `out/w_scan_X1e5_ctrl.json`)

COMPUTED (float), BZ_X with X = 10⁵ (9 745 primes), τ ∈ [0, 2000), step 0.02 (10⁵ shifts). Every disc uses **the
same rule**: ε = min_{∂D}|F| on its own circle, so the criterion is the relative one, |F(s+iτ)/F(s) − 1| < 1-ish.
The hits were rechecked on 64 points.

| disc centre | zero inside? | ε | float winding | hits | est. meas E(2000) | share of τ | hits per 250-block (8 blocks) | min sup/ε for \|τ\| > 1 |
|---|---|---|---|---|---|---|---|---|
| 0.85 + 14.1347i (= ρ) | yes | 0.1588 | 1 | 2 (τ = 0, 0.02) | 0.04 | 0 | 2, 0, 0, 0, 0, 0, 0, 0 | **2.574** |
| 0.85 + 30i | no | 1.432 | 0 | 80 513 | 1610 | 0.81 | 9866 … 9964 (flat) | 0.033 |
| 0.85 + 50i | no | 0.614 | 0 | 32 411 | 648 | 0.32 | 3680 … 4086 (flat) | 0.017 |
| 0.75 + 40i | no | 2.255 | 0 | 55 603 | 1112 | 0.56 | 6711 … 7334 (flat) | 0.030 |

Reading:
- On the **same object, under the same relative rule**, the three zero-free discs recur on a positive, stable share
  of τ (32–81%, flat across the eight blocks), which is κ = 1 behaviour. The zero disc recurs only on [0, r), with a
  margin of 2.57.
- The zero, not a lack of recurrence in BZ_X, is what kills E(T). That is W1's mechanism.
- Caveat: the relative criterion is coarse for zero-free discs. Where |F| is large and slowly varying on ∂D, it is
  easy to satisfy, so the high shares say little about Bagchi-type universality at small ε. They are a control for
  the comparison, not evidence for universality of BZ (still not proved, §2.2).
- At X = 10⁵ and τ up to 2000 > X^{1/2}, BZ_X is not a faithful proxy for the infinite BZ. W1 applies to BZ_X exactly,
  though (§2.2), so the zero-disc result is a statement about the object evaluated.
- The zero-disc minimum, 2.574 here at X = 10⁵, matches 2.574 at X = 10⁶ (§4.1). The near-miss is dominated by the
  small primes.

### 4.3 The converse example (`w_converse.py`, `out/w_converse.json`)

COMPUTED (float), BZ_X with X = 10⁵, τ ∈ [0, 400), step 0.02 (20 000 shifts).

| variant | ε = m | float winding | strip zeros up to T, with multiplicity | hits | hits with τ ≥ r | min sup/m for τ > 1 |
|---|---|---|---|---|---|---|
| F = BZ·(1 − 2^{0.85−s})², double companions (W2) | 0.5963 | 1.0000 | 89 | 2 (τ = 0, 0.02) | **0** | 1.32 |
| F = BZ·(1 − 2^{0.85−s}), simple companions (contrast) | 0.3077 | 1.0000 | 45 | 2 (τ = 0, 0.02) | **0** | 1.24 |

- The W2 object behaves as proved: 89 strip zeros and E ⊂ [0, r). Both hits are at τ < r = 0.04.
- **The simple-zero contrast also shows no recurrence up to T = 400.** W1 allows recurrence there, since each D + iτ
  meeting a companion has the right count. But none of the ≈ 44 companions is a shape match; the closest gets
  sup/m = 1.24.
- This is one float instance of §1.6's point that the count is necessary, not sufficient. It is not evidence about
  §1.6(B)'s CONJECTURED positive fraction: the companions here are deterministic copies of a single local factor at
  one prime, not random-tail zeros.

---

## 5. Why there is no ARB result

- W1, W2 and W3 are analytic theorems about all τ. No finite certificate adds to them.
- The hypotheses that matter are exact zero sets:
  - BZ's is PROVED (H/bb);
  - Z_Γ's finiteness is CITED-READ.
- `telperion.arb_fakes` (Arda main 2dfc6eeee) has evaluators for ζ, EP5, EPQ2 and DH only. It has none for BZ,
  whose ζ_C contains a quadrature integral with no rigorous error bound in the harness, and none for Z_Γ.
- An Arb certificate of a *control* recurrence on BZ would need a new rigorous BZ evaluator. That would have to be a
  track T request, and it is not needed for the verdict.

No Telperion `hunt`/`probe` run was meaningful, since there is no finite polynomial inequality here. None was
attempted.

---

## 6. Verdict and kill-test proposals

**Verdict: GO.** The weak target has "no"-side calibration objects with exact ingredient lists:
- **Z_{Γ_n}** (§2.1). It is unconditional. Its ingredients are an Euler product, an FE with archimedean factor of
  order 2, universality in 5/6 < σ < 1, a Q-independent frequency subfamily, integer traces, and density. It fails
  (R) (Selberg's conjecture) and F_θ for θ < s₁, and its off-line zero has positivity-compatible sign. Its recurrence
  is E(T) ⊂ [0, r).
- **BZ** (§2.2): Euler product, (R), F_{1/2}, density, and the ζ-sign. Its recurrence is E(T) ⊂ [0, r).
- **BZ∞** (§1.6): Euler product, (R), density, and **infinitely many** off-line zeros. The weak target FAILS:
  - when the zeros are log-sparse (meas E ≪ log T);
  - with T^η zeros (η up to ≈ 1) under a parity mismatch (E(T) ⊂ [0, r)).
  With T^η simple zeros it is undecided, CONJECTURED to hold with κ = η.
- **TW / TWI, under RH** (§2.5): Euler product over the ordinary primes, support in ℕ, positive weights, (R), density
  and θ < 1/2. TWI also has integer coefficients. Its recurrence is E(T) ⊂ [0, r).
- **BZ·(1 − 2^{β0−s})²** (§1.3): logical only. It refutes "many zeros ⇒ recurrence".

**Proposed KT28 (isolation test; lead assigns the number; S holds KT26–27 proposals).**
- *Scope.* Any mechanism offered as a source of the weak target (one disc, T^κ, κ > 0) at a hypothetical off-line
  zero.
- *Dead if* all its inputs hold for Z_{Γ_n}, BZ, log-sparse BZ∞, N8 or ζ_A (unconditional), or for TW/TWI (under RH) or
  BDR-deletion (under QRH(1 − α/2)).
- *Reason.* Both have T^{o(1)} (indeed finitely many) zeros in the strip. By W1 their recurrence is bounded. The test
  covers every mechanism whose inputs lie in (I_Sel) or (I_BZ): universality, limit laws, Euler product, an FE of
  general archimedean type, (R), F_{1/2}, density, Q-independence, and the explicit-formula sign.
- *Escape clause.* A surviving mechanism must use ζ-strength (F) together with integer multiplicities (or arithmetic
  prime positions), or a Selberg-class (degree-d, order-1) FE. ζ-strength (F) alone does not escape: N8 and ζ_A
  (WALL-5) are unconditional calibrators.
  Unconditionally, integer coefficients also escape; under RH, TWI closes that escape. It must also prove **zero propagation**: one off-line zero ⇒ ≥ T^κ off-line zeros in its own strip.
  For Dirichlet L-functions this includes "an exceptional real zero is never isolated", which is not known and runs
  opposite to Deuring–Heilbronn.
- *What it kills.* No true theorem. Hashimoto's universality, Voronin, Bagchi, and Lemma W3's almost-periodic κ = 1
  are all about zero-free targets or zero-dense objects. KT28 refutes and never certifies.

**Proposed KT29 (count ≠ recurrence).**
- *Dead* is any mechanism that infers the weak target, or any recurrence near a zero, from a lower bound on the
  number of zeros in the strip: density failure, ≫ T zeros near σ = β0, an Ω-theorem for N(σ, T).
- *Calibration.*
  - F = BZ·(1 − 2^{β0−s})² has ≍ T zeros in the strip and E(T) ⊂ [0, r) (W2).
  - The parity-mismatched BZ∞ (§1.6(C)) does the same inside the Beurling class, with Euler product, (R), density
    and T^η off-line zeros.
  - Lemma 1 goes only one way: recurrence ⇒ count.
- *Escape clause.* The mechanism must control the *shape* of F(· + iτ) on ∂D, not only the zero count. For ζ that is
  F1's (W) again.

A third candidate, the almost-periodicity route (§1.4), is recorded as a remark, not a kill test. An almost-periodic
argument for recurrence near a hypothetical ζ-zero is circular, by W3 + density. The lead may number it if wanted.

**Not established here:**
- DMV's status (OPEN);
- any almost-S object with finitely many off-line zeros (OPEN; question for S);
- any mechanism for propagation (none is known);
- universality for BZ (not proved; float evidence only);
- §1.6(B): whether T^η-sparse simple planted zeros recur (CONJECTURED yes, κ = η);
- (F) for the discrete BZ∞ (OPEN).

---

## 7. Files

- `weak.md`: this memo.
- `w_scan.py`: grid recurrence scan for BZ_X, with zero and control discs.
  - Outputs: `out/w_scan_X1e5_ctrl.json`, `out/w_scan_X1e6_zero.json`, plus `.log` files.
- `w_converse.py`: the W2 example and its simple-zero variant. Output: `out/w_converse.json`.
- `w_time.py`: a timing probe (no results).
- `refs/2305.18672.{pdf,txt}`: Hashimoto, universality of Selberg zeta functions for arithmetic groups (CITED-READ).
- `refs/0707.2332.{pdf,txt}`: Risager, Selberg's small eigenvalue conjecture and residual eigenvalues (CITED-READ,
  Remark 1.2 and §1).

Run (BLAS pinned to 1 thread inside the scripts; venv `wall2/T/venv/bin/python`):
```
python w_scan.py 1e5 0 2000 0.02 X1e5_ctrl 0.85,14.134725141734694 0.85,30 0.85,50 0.75,40
python w_scan.py 1e6 400 4000 0.04 X1e6_zero 0.85,14.134725141734694
python w_converse.py 400
```

## Review applied (bb, part 1)

bb's review covered §1.6 and §2.5 and found both **SOUND**, with four notes (relayed by the lead). The pre-edit copy is
`out/weak_pre_bb_part1.md`.

1. **§1.6(C), region.** It now states explicitly that D must lie inside the region where the zero set is exact:
   r < r_*, with the strip |σ − β| < r ⊂ {σ > max(1/2, β − r_*)}. The same applies to (A) and (B).
2. **Label discipline.** §1.6 and §0 item 1b now say that (A)–(C) establish Euler product + (R) + density, but NOT
   (F), since the discrete (F) is CONJECTURED. BZ∞ is not presented as a θ-calibrated object anywhere.
3. **"PROVED in outline"** is kept. It is now stated to rest on H's exactness proof applying verbatim to the
   infinite-product discretisation, which nobody has independently checked.
4. **Integer-coefficient witness.** BDR-deletion (WALL-5 D1 §D.4, KT37; `wall5/D1/frontier.md`) is added
   to §2.5 as the preferred witness, with TWI secondary.
   - It is conditional on QRH(1 − α/2) and needs no Lemma L.
   - Its single real off-line zero α gives E(T) ⊂ [0, r) by W1′(iii), with r < min(1 − α, 3α/2 − 1).
   - §2.5's conclusion and the §3 integer-coefficient row now name it first.

4b. §0 item 5 now uses the lead's wording: integer coefficients are removed by BDR-deletion (under QRH(0.6)) and TWI
   (under RH + Lemma L).

Also in this round (lead): the TW radius is r < β0 − 1/2 = 0.35, the object is the FIXED TW, the meromorphic step
is CLOSED, KT28/KT29 are confirmed, and §4.2–4.3 are filled.

## Review applied (bb, part 2)

bb found §2.1, §3.1, §4.2 and §4.3 SOUND. There was one substantive gap and one minor fix (relayed by the lead). The
pre-edit copy is `out/weak_pre_bb_part2.md`.

1. **§3 table.** It now has columns for WALL-5's **N8** (continuous Beurling system: Euler product, measure-(R),
   density, F_0, one off-line pair; ARB by T) and **ζ_A** (D1 §B.3: atomic support, real weights, θ = 0 as an
   infimum). Both are unconditional "no"-side objects for the weak target, by W1.
2. **§3 conclusion corrected.** "ζ-strength (F) alone" is no longer a candidate. The core is now ζ-strength (F)
   TOGETHER WITH integer multiplicities (or arithmetic positions), or a Selberg-class FE. Unconditionally, real-weight
   F_0 is calibrated "no". §0 item 5, the §2.5 conclusion and KT28's escape clause are updated to match.
3. **§2.1.** "Order 2" is now stated to mean the growth order of Z_Γ, which its FE carries, and not a Selberg-class
   degree.
