# PAR-1 track C addendum: the Siegel-zero proof as a Frobenius route to parity-breaking over Z (agent par1-C-siegel, 2026-10-21; rev 2)

conjecture1_proved = False. AI work. Nothing here is progress on RH. KT-PAR1 v3 is IN FORCE (PLAN.md 9fabf7ae); §5 is a
proposal for the gate, for bb and then the user. This file edits nothing: it is written for the lead to integrate after bb's
review. **Rev 2** applies bb's REVIEW_C_siegel (9b20d952): B1 (binding; §2(g′)'s closing sentences, §4's ζ bullet, §5's
branch-2 citation and the three lines) and notes N1 (§3) and N2 (§6). bb's verdict: PASS once B1 is applied; the face verdict
is unchanged. Pre-edit copy: addendum_siegel_pre_rev2_a58e9647.md. Labels: **CITED-READ** (read at source this session, file and line in par1/C/refs2/), **PROVED** (elementary, written
out here), **PROPOSED** (this agent's reading, for review), **FROM MEMORY**.

Scope sentence, first. The Siegel-zero regime is real zeros of L(s, χ_d) in (0, 1) near s = 1. The argument below never touches
the critical line, of ζ or of any L-function; the zero enters at exactly one classical step (§1). Everything said about the sign
face is said with that in view.

**Sources** (downloaded 2026-10-21 to par1/C/refs2/, text by `pdftotext -layout`; line numbers are in the .txt files; md5s by
`md5 -q`, computed before quoting):
- Banks, "On the OpenAI proof that Landau–Siegel zeros do not exist", arXiv:2610.15483v1 (pdf 332ad6c1, txt 357667df, 1079 lines).
- Kerr, "A simpler proof that there are no Landau–Siegel zeros", arXiv:2610.21099v1 (pdf 9a05808b, txt ac40ddfd, 370 lines).
- Green, "On Landau–Siegel zeros", hexagon:2610.00311v2. hexagonmath.org IS reachable; the PDF route is
  https://hexagonmath.org/pdf/2610.00311 (pdf 45bd676c, txt 5685b5b7, 289 lines).
- Tao, "A sketch of the proof of non-existence of Siegel zeroes", 2026-10-19 (html ea67d4e0; body extracted to tao_sketch.txt
  a94ba127, 245 lines, LaTeX taken from the image alt text).
- Not read, not load-bearing: the OpenAI manuscript itself ("Uniform exclusion of Landau–Siegel zeros", 2026-10-01, not on arXiv;
  Banks :1070, Kerr :356); Masser 1981 (Kerr's Lemma 6); Laurent 1991; Lu–Zaman–Zhao arXiv:2602.03626 (Banks's q < 10¹⁰
  input, which Banks says he has not verified, :1007); the Pescador and Barretto preprints Tao mentions (:28).
- Record anchors read: CORE.md 9b58f3f3 :21–28, :54, :66–68; ff1/gates/gate0.md fba0a8b6 :84–93; twoleg/gates/gate1.md 7d890e69
  :35; PLAN.md 9fabf7ae §3; C/memo.md 6e167acf (rev 2); C/REVIEW_C.md a68f3421; gates/gate0.md ef9b9c20 (DRAFT rev 5) :100–104,
  :114; cn1/BRIEFS.md section C.

## 1. What is proved, and where the zero enters (CITED-READ)

- **The unconditional statement** (Green Thm 1.1, :27–33): for χ a primitive real character of conductor q, C a large even
  integer and X = q^C,
  Σ_{p ≤ X, χ(p) = −1} (log p)/p ≤ (1/2 + O(1/C)) log X + O_C(1).
  "Note that the trivial bound for the LHS is essentially log X" (:34). Tao's form is his (2) (:19–21): a factor of about 1/2
  over Mertens for primes up to εR, R = N^{2−ε}, N ≥ |D|^{1/ε}. Banks's explicit form: (1 − β) log q ≥ δ₀ = 3.0 × 10⁻³ for
  q ≥ 10¹⁰ (:9–16).
- **Where the zero enters: once, classically.** "A zero with δ small forces χ(p) = −1 for most primes p" (Banks :121); the
  inequality (2.4) (:303–305) gives the inert primes nearly all the logarithmic mass up to X when δ = (1 − β) log q is small;
  "This inequality is classical, and it is the only place where the zero β enters" (:131–132; again at :1011, "The zero β enters
  only through Lemma 2.1"). It is the partial-fraction formula for L′/L with every zero but β discarded (:262–290). Kerr's
  Lemma 1 (:34–38) is the same input, citing Davenport.
- **The contradiction** is between this lower bound (inert mass ≈ log X) and the unconditional upper bound (≈ ½ log X). Nothing on
  the polynomial-method side assumes a zero. So the parity-breaking content, if any, sits entirely in the unconditional Theorem 1.1.

## 2. The mechanism, with the Frobenius congruence located (CITED-READ unless marked)

I follow Green's version (Tao presents it, :17); Banks's and Kerr's differ in ways noted.

**(a) One nonzero integer.** Λ = integer polynomials P(z, z′) of degree < R in z and < S in z′ (Tao :49). Sample P and its first
J z-derivatives on the grid E = {(x + y√d, x − y√d) : 0 ≤ x, y < N} (Tao :51; Green :48). M = det of the Gram matrix of the
sampled lattice, an integer (Green :51–56; Tao :69–75). The fundamental theorem of arithmetic gives Σ_p v_p(M) log p = log |M|
(Tao (3), :45; Green :219). Parameters: R = X, S = J = ⌊X/C⌋, N = 2X^{1/2} (Green (2.1), :42).

**(b) Nonvanishing: no prime data.** M ≠ 0 iff the sampled rows are independent: Green Lemma 3.1 (:72–130) by resultants plus
Schwarz–Zippel, needing nJ > 2RS + J(R + S); "almost nothing specific is used about the points P_i" (:70). Banks: Proposition 3.4
(interpolation, :454), "linear algebra and convex geometry" (:145–146), constants independent of d (Remark 7.2 (v), :1033–1035). Kerr: a result of
Masser (:24–25; Lemma 6, :258–263) bounds the degree of any polynomial vanishing on the grid from below, deg F ≥ ((N−1)/3)^{4/3}
> D (:343).

**(c) Archimedean bound: no prime data.** Hadamard on the monomial basis: log det G ≤ (½ + O(1/C)) R²S log X + O(X³) (Green
(4.2), :148–153); Tao Lemma 2, :79–82; Banks Lemma 5.1 outline :159–163.

**(d) The arithmetic input: the Frobenius congruence at inert primes.**
- Tao :86–95: "Suppose that p is an (odd) prime for which (D/p) = −1. From Fermat's little theorem we have D^{(p−1)/2} = −1 mod
  p and therefore √D^p = −√D mod p Z[√D]. From further application of Fermat's little theorem (and the Frobenius automorphism),
  this implies that (m + n√D)^p = m − n√D mod p Z[√D] for any integers m, n. In particular, from a p-adic point of view, the grid E
  lies close to the curve {(z₁, z₂) : z₁^p − z₂ = 0}." Then :99: "If the grid E happened to lie exactly on this curve, then the
  lattice TΛ would degenerate (contradicting Lemma 1) and M would now vanish. This of course does not happen; but the fact that E
  is p-adically close to the curve will force M to be p-adically close to zero".
- Green :168–172: "the key observation is that if ψ(z, z′) := z^p − z′ then ψ(P) ∈ pZ[√d] for any P = (x + y√d, x − y√d) …
  This is just the Frobenius relation that (√d)^p = d^{(p−1)/2}√d ≡ −√d (mod pZ[√d])".
- Banks Lemma 6.1 (Frobenius congruence), :812–834, in the biquadratic ring O = Z[a, b], a² = d, b² = 2: θ^p ≡ g_p(θ) mod pO
  for all θ ∈ O, with g_p = σ or στ according to (2/p). Proof (:823–827): "The ring O/pO has characteristic p, so its Frobenius
  endomorphism x ↦ x^p is a ring homomorphism, and it fixes the image of Z by Fermat's little theorem. By Euler's criterion, and
  since χ(p) = −1 in (1.1), a^p = a·d^{(p−1)/2} ≡ −a mod pO". Then :834: "In other words, g_p is the Frobenius element of Gal(K/Q)
  at p."
- Kerr :62–69: "For p ∤ 2q the action of Frobenius modulo p … gives (√q)^p ≡ χ(p)√q, (√2)^p ≡ (2/p)√2 (mod pO). Hence, if
  χ(p) = −1 then θ_n^p ≡ σθ_n (mod pO) if (2/p) = 1, θ_n^p ≡ στθ_n (mod pO) if (2/p) = −1."

  So in all four texts the sign χ(p) = −1 is used as the statement "Frob_p is the nontrivial automorphism σ of the quadratic
  field", and that statement is used as a ring congruence valid for every element of the order, not merely as a value at p.

**(e) From congruence to valuation.** Replace the monomial basis by z^{r−ph} ψ^h z′^s with h = min(⌊r/p⌋, S−1−s) (Green (5.1),
:177–179; Tao :171–176). Two facts: (1) every entry of the new row lies in p^h Z[√d], because ψ(P_i) ∈ pZ[√d] and "all
z-derivatives of ψ (of order at least 1) take values in pZ[√d]" (Green :188–189; Tao :169: differentiating (z₁^p − z₂)^k loses one
factor of p "but also produce[s] an additional factor of p z₁^{p−1} which restores that missing factor"); (2) the change of basis
is unitriangular in the lex order, so det G̃ = det G (Green :186–210; Banks Lemma 6.2 Steps 1–3, :836–895, where p > H makes the
exchanged rows lighter in the weight order). Hence e_p ≥ 2 Σ_{r,s} min(⌊r/p⌋, S−1−s) (Green Lemma 5.1, :159–163; Tao Lemma 3,
:101–102; Banks Lemma 6.2: ∆ ∈ p^{E_p}O, E_p = Σ ⌊α₁/p⌋). Kerr does not form a determinant: Lemma 4 (:130–160) counts residues
of the sampled values mod P = Π p^{k_p} using the same congruence, pigeonholes two polynomials with equal residues, and the
difference F vanishes on the grid because its norm is a nonzero integer divisible by P⁴ but of size < P⁴ (:223–236); Masser then
contradicts the degree bound (:343).

**(f) The comparison and the constant ½.** Summing (e) over inert p ≤ X and comparing with (c): R²S Σ_{inert} (log p)/p − O(X³)
≤ (½ + O(1/C)) R²S log X + O(X³) (Green :218–246). The ½ is the ratio log N / log X with N² ≈ X grid points: Archimedean growth
per degree is log N = ½ log X, p-adic gain per degree is Σ_{p ≤ R} (log p)/p ≈ log R = log X. Banks's biquadratic variant has
"rank four, but there are only three variables, and this is the reason for the relation log N = ¾ log M" (:182–183; Remark 7.2
(iv), :1031–1032), with main terms (13/16) S₁ log M against S₁ log M (:186–194). Tao: the auxiliary √2 is "somewhat artificial"
and Green's use of multiplicity removes it (:55). The multiplicity is Stepanov's (Tao :55: "Stepanov's method … is one well-known
example"; "One of the innovations in Green's treatment is to also take advantage of multiplicity"). Tao names the whole shape
"the 'adelic polynomial method'" (:38).

**(g) Why only inert primes contribute.** Banks Remark 7.2 (ii), :1018–1021: "The condition χ(p) = −1 ensures that the Frobenius
element at p is one of the two automorphisms σ and στ that appear among the variables. A prime with Frobenius element τ, that is,
with χ(p) = 1 and (2/p) = −1, cannot be used, since τ(θ) is not one of the three variables θ, σ(θ), στ(θ)."

**(g′) The split-prime computation (PROVED, elementary; PROPOSED as the ζ calibration).** At a split p (Frob_p = 1) the
congruence is Fermat's, α^p ≡ α mod p for all α ∈ Z[√d], so φ(z) := z^p − z vanishes mod p on E and the analogous basis
z^{r−ph} φ^h z′^s is again unitriangular. But φ′ = p z^{p−1} − 1 ≡ −1 mod p is a unit, so ∂_z^j(φ^h) ≡ h!/(h−j)! · φ^{h−j} (φ′)^j
plus multiples of p, and the j-th derivative entry is divisible only by p^{max(h−j, 0)}. A row carrying J derivatives therefore
has gcd exponent max(h − J + 1, 0), with h ≤ R/p = X/p and J = X/C; this is positive only for p < C, an O(1/C) effect. So at the
multiplicity Lemma 3.1 needs (J ≈ S; without it nJ > 2RS + J(R+S) fails for N² ≈ X, R ≈ X), primes with trivial Frobenius
contribute nothing. This is Remark 7.2 (ii) in Green's two-variable setting: the Frobenius image must land in a SEPARATE
coordinate (z′ = σ(z)) so that the curve z^p = z′ has z-derivatives ≡ 0 mod p. That is the one-variable loss only.

**(g″) The ζ calibration, corrected (bb, REVIEW_C_siegel B1; the multiplicity and independence steps are elementary, the
output bound is bb's heuristic, PROPOSED).** Rev 1 concluded from (g′) that for K = Q the mechanism extracts nothing because the
multiplicity is lost. That reading fails for the natural two-variable repair. Keep the second coordinate and put the points on the
diagonal, P_x = (x, x), 0 ≤ x < n. Then ψ(z, z′) = z^p − z′ gives ψ(x, x) = x^p − x ≡ 0 mod p at EVERY prime p (Fermat), and
∂_z ψ = p z^{p−1} ≡ 0, so Green's item (1) (:186–189) holds on Z × Z at every p and the basis change (5.1), which does not
depend on the points, is still unitriangular: the multiplicity survives. The rows also stay independent at Green's (2.1), R = X,
S = J = ⌊X/C⌋, once n ≥ R + S − 1: Lemma 3.1's hypothesis (2) fails for F = z − z′, but directly, if ∂_z^j F(x, x) = 0 for all
x < n and j < J then each ∂_z^j F(t, t), of degree ≤ R + S − 2 < n, vanishes identically; writing F in powers of u = z − z′
gives u^J | F, which deg_{z′} F < S = J forbids unless F = 0. (The diagonal has degree 1, so it does not degenerate the lattice
as Tao :99's degree-p curve would.) **What is lost is the rank, not the multiplicity.** The grid has rank one: n ≳ X distinct
integers have size ≈ X, so the Archimedean growth per degree is log X, not Green's log N = ½ log X (§2(f) locates the ½ there).
Run through §2(f), the comparison gives, over ALL primes, Σ_{p ≤ X} (log p)/p ≤ (1 + O(1/C)) log X + O(1): a
Chebyshev-direction upper bound, weaker than Mertens, and exactly ff1 :84–87's orientation. The ½ needs a rank-two lattice on
which Frob_p acts as a nontrivial σ at the inert primes. So "ζ gets nothing" survives, for this reason: Q/Q has
trivial Galois group, hence no rank-two grid with a nontrivial Frobenius image to place in the second coordinate.

## 3. In what sense this is parity-breaking

- **CITED-READ, as a remark.** Tao :30: "none of the classical analytic number theory methods are utilized in this proof. In
  retrospect this makes sense, as the infamous 'parity problem' blocks such methods from getting results such as (2) without
  some parity-breaking input: in this case, said input comes from the polynomial method, whereas in the QRH papers, it appears
  to be some (still poorly understood) automorphic miracle that is breaking the parity barrier." No source read proves a barrier
  theorem for Theorem 1.1; Tao's sentence is an expert remark.
- **An interpretive reading in the round's terms (PROPOSED; bb N1: close to tautological, since 2Λ lies in the premise class and
  equals c_λ on primes, so the barrier statement below holds almost by construction. Its content is that Theorem 1.1 says χ cannot
  imitate λ on primes up to q^C; the Siegel scenario is "χ ≈ λ" (Banks :121), a classical theme of the exceptional-character
  literature, FROM MEMORY).** Comb form of Theorem 1.1: for c_χ := Λ·(1 − χ) (twice log p at inert
  primes, 0 at split primes), Σ_{p ≤ X} c_χ(p)/p ≤ (1 + O(1/C)) log X + O_C(1) at X = q^C. Selberg twin: c_λ := Λ·(1 − λ), λ the
  Liouville function, i.e. 2Λ on prime powers with odd exponent. Then Σ_{p ≤ X} c_λ(p)/p = 2 log X + O(1) (Mertens; PROVED),
  violating the conclusion by the full factor 2 at every X; and c_λ/2 ∈ 𝒮_{1/2} iff Λ is (the even-exponent prime powers removed
  weigh O(√x)), i.e. by Bombieri–Vinogradov (CITED owed, a theorem). So by the barrier (PLAN §3; CX-1 reach lemma), no argument
  whose premises are only "c/2 ∈ 𝒮_{1/2} plus ζ's archimedean and pole data" proves Theorem 1.1 in comb form. Three scope caveats:
  (i) c_χ/2 is in 𝒮_{1/2} only in the q-uniform regime: at moduli q | q′ ≤ x^{1/2} the twisted sum has a main term χ(a)x/φ(q′),
  totalling about x log x / q, which is a power saving only when q is a power of x (X = q^C), not as x → ∞ with χ fixed. KT-PAR1's
  class is asymptotic in x for a fixed comb; the Siegel statement is uniform in q at a fixed scale. A q-uniform 𝒮 is not defined in
  PLAN. (ii) This is not a Weil-window crossing, so the barrier's Arb-certification clause has nothing to certify; the violation is
  elementary. (iii) The conclusion's scale X = q^C has no meaning for c_λ, which violates it at every scale.
- **The parity-breaking input, named (KT-PAR1 item 4 style; PROPOSED).** The realisation of χ as the Frobenius character of
  Q(√d)/Q: the ring congruence α^p ≡ σ(α) mod p on all of Z[√d] at inert p (§2(d)), fed to a Stepanov-type multiplicity argument
  (§2(e)) and closed by the product formula on a nonzero Gram determinant (§2(a), (f)). This is information about the ring
  structure of a specific quadratic order, not about the values χ(p). The twin c_λ has no such realisation: there is no d with
  (d/p) = −1 for every p (Dirichlet / Chebotarev; FROM MEMORY), so no order whose Frobenius is σ at every prime. The input is
  neither bilinear (Type II) nor multiplicative in the Matomäki–Radziwiłł sense (those routes still FROM MEMORY, per memo §3 and
  REVIEW_C (b)); it is a third kind, Galois-theoretic and geometry-of-numbers, and it is now CITED-READ.

## 4. Comparison with the function-field mechanism (memo §2); what changes in track C's text (PROPOSED)

| | F_q[T] (memo §2, CITED-READ there) | Siegel-zero proof over Z (this addendum, CITED-READ) |
|---|---|---|
| the sign | µ(f) = (−1)^{deg f} χ₂(disc f): the sign of the fixed q-power Frobenius permuting the roots of a varying f (Pellet) | χ(p) = (d/p): the sign of the varying Frob_p permuting the two roots ±√d of the fixed x² − d (Banks :823–827: a^p ≡ −a) |
| what varies | the polynomial f (the "integer") | the prime p (the Frobenius) |
| how parity is broken | bound Σ µ as a character sum: d(s^p) = 0, Deligne–Katz | turn the sign into a ring congruence α^p ≡ σ(α) mod p, sum valuations in one determinant against Hadamard |
| which parity statement | Chowla, twin primes, Möbius in short intervals (degree n, fixed q or q → ∞) | "inert primes carry at most half the log-mass up to q^C", uniform in q (Green Thm 1.1) |
| what it says about µ(n) | everything: µ IS the Frobenius sign | nothing: the sign is attached to p through Gal(K/Q), not to n |

- **A Frobenius route to parity-breaking over Z exists, and it is RELATIVE.** The memo's sentence "the Frobenius route to
  parity-breaking is missing over Z" (memo :70–71, after C1) should be narrowed: the ABSOLUTE route (µ(n) as the sign of a
  Frobenius on "roots" of n) is missing, for TWOLEG's reason (gate1 :35, verbatim: "an arithmetic analogue of the absolute point
  Spec k … Borger states that no such analogue is known"); the RELATIVE route (χ(p) as the Frobenius sign in Gal(K/Q), K a
  nontrivial extension) exists and breaks parity in the Siegel-zero regime. Memo §3's first "What Z lacks" bullet stands as
  written: the Siegel proof permutes the roots of x² − d, not of an integer.
- **The ζ calibration.** For K = Q, Frob_p = 1 at every p and the congruence is Fermat's. The two-variable diagonal repair keeps
  the multiplicity (§2(g″), elementary) but the grid has rank one, and the method yields only the Chebyshev-direction bound
  Σ_{p ≤ X} (log p)/p ≤ (1 + O(1/C)) log X over all primes (bb, PROPOSED), i.e. precisely FF-1's recorded orientation (ff1
  :84–87). So the route is unavailable for ζ not because Z lacks Frobenius, but because Q/Q has trivial Galois group: the ½ needs
  a rank-two lattice on which Frob_p acts as a nontrivial σ. This is a sharper form of C1.
- **For gate0 :114's basis line.** "Over Z, parity is broken in specific problems without a sign source (FI x² + y⁴, HB x³ + 2y³,
  MR; FROM MEMORY)" can add: "and, CITED-READ, by the Frobenius-congruence polynomial method in the Siegel-zero regime (Banks
  2610.15483 Lemma 6.1; Green hexagon 2610.00311 Lemma 5.1; Tao 2026-10-19 :30)". It supplies no sign source for ζ (§5, §6).

## 5. Re-scoring the sign-source face under KT-PAR1 v3 §3 (PROPOSED, for bb and then the user)

Face: "Sign source over Z" (CORE :66–68). Recorded obstruction: Bombieri–Stepanov positivity transfers to Spec Z, nothing on
record orients it; the three missing pieces are a literature-survey result; the absolute point is absent (twoleg gate1 :35).

- **SUPPORTED: unavailable, unchanged.** It needs the obstruction shown to use only 𝒮_θ-premises and a certified twin reproducing
  it. There is still no 𝒮-premise argument of this obstruction and no twin on the round's list.
- **REFUTED, branch 1 (an 𝒮_θ-only argument passes the obstruction): does not fire.** The Siegel argument is not 𝒮_θ-only; its
  premises include the Frobenius realisation (§3, the named input). And it does not pass the sign-source obstruction. Its
  orientation is exactly the one FF-1 recorded as transferring to Z and "not point[ing] the right way" (ff1 :84–87, verbatim:
  "Lemma Z specialises (one way) to 'a non-zero integer divisible by N has |·| ≥ N' … an UPPER bound kθ(x) ≤ a in Chebyshev's
  direction"): Theorem 1.1 is an upper bound on a prime mass obtained from |nonzero integer| ≥ its divisibility. It becomes a
  theorem about zeros only because the Siegel hypothesis supplies the opposite inequality analytically (Banks Lemma 2.1, §1). For
  ζ's sign source the needed inequality is the other way and no zero is assumed. Run on ζ itself (K = Q), the mechanism produces
  precisely FF-1's Chebyshev-direction bound (§2(g″), bb PROPOSED), which sharpens the point.
- **REFUTED, branch 2 (the obstruction persists for a parity-breaking input): does not fire, for REVIEW_C's reason.** The Siegel
  proof is a parity-breaking input over Z (Tao :30 as a remark; §3's reading interpretive). In its presence the sign-source
  obstruction is untouched: the input is Galois-relative (the ½ needs a rank-two grid with Frob_p = σ ≠ 1) and, run on ζ (K = Q),
  yields only the Chebyshev-direction bound over all primes (§2(g″)). But untouched is not demonstrated-to-persist. The obstruction is an absence ("no such analogue is known"; CORE :68 "a
  literature-survey result, not a theorem"), so persistence cannot be demonstrated, exactly as REVIEW_C (b) and memo §4 say.
- **Verdict: UNDECIDED, leaning NOT parity. Unchanged as a verdict.** The lean is strengthened in one specific way: the record now
  has a read-at-source, over-Z, Frobenius-type parity-breaker that supplies no sign source for ζ, in addition to the bilinear and
  multiplicative routes still FROM MEMORY. The Pellet coincidence (one Frobenius is both sign source and parity-breaker) is
  confirmed as function-field-specific: over Z the relative Frobenius breaks parity for χ_d's inert primes while the absolute
  Frobenius, the one a sign source for ζ would need, remains absent.
- **Caveats on the lean.** Tao's "parity-breaking" is an expert remark, not a theorem; §3's twin is PROPOSED and lives at a fixed
  scale outside PLAN's asymptotic 𝒮_θ; and the whole argument is in the Siegel regime (real zeros near 1), not on the critical
  line. None of these affects the formal verdict, which is UNDECIDED either way.

## 6. What this means for CORE's "Sign source over Z" line (:66–68) (PROPOSED; the user's decision; no edit made)

CORE :66–68, verbatim: "(Sign source over Z) (FF-1 gate fba0a8b6; QC-1 gate babd3fd6): Bombieri–Stepanov positivity transfers to
Spec Z but nothing on record orients it; the three missing pieces (a scale Riemann–Roch, a relative Frobenius with a ψ-type
fixed count, a non-circular unbounded genus) are a literature-survey result, not a theorem (ff1:91); the toric model's Lee–Yang
and ζ-like regimes are disjoint (qc1:86) (KT65, KT67)."

- **"nothing on record orients it": stands.** The Siegel proof is a Stepanov-type polynomial-method argument over Z (Tao :38,
  :55) whose output is oriented, but the orientation is the recorded one (ff1 :84–87): Archimedean size bounds divisibility of a
  nonzero Gram determinant, giving an UPPER bound on a prime mass. The closing inequality comes from the zero. It orients nothing
  for ζ. Possible footnote, if the user wants one: "The 2026 Siegel-zero proof (OpenAI; Banks 2610.15483, Kerr 2610.21099, Green
  hexagon 2610.00311; Tao's sketch 2026-10-19) is a Stepanov-type argument over Z whose orientation is ff1 :84–87's (Green Thm 1.1,
  an upper bound on inert-prime mass); the closing inequality is supplied by the real zero (Banks Lemma 2.1). Read at source,
  PAR-1 C addendum; not refereed."
- **The three missing pieces, piece by piece.**
  - (i) a scale Riemann–Roch bounding ψ: the counting here is Green Lemma 3.1 / Banks Prop 3.4 / Masser, a dimension count of
    polynomials against vanishing conditions on a lattice grid with d-independent constants (Banks :1033–1035). It bounds nothing
    about ψ. Not (i).
  - (ii) a relative Frobenius with a ψ-type fixed count: a relative Frobenius IS load-bearing here, Frob_p ∈ Gal(K/Q), but through
    its GRAPH {z^p = σ(z)} mod p (§2(d)–(e)), not its fixed count; the prime count comes from the classical explicit formula with
    the zero (Banks 2.1). So (ii) is half-illustrated, graph side only. Not (ii) as stated.
  - (iii) a non-circular unbounded genus: the degree parameters R, S, J ≈ X, X/C with X = q^C are unbounded and assume no zero,
    but the comparison is Archimedean against p-adic, not a Riemann–Roch inequality for ψ. Not (iii).
- **CORE :21–24 (quadratic ζ_K; the Siegel zero "none has ever been found").** Siegel zeros are now excluded by two routes, both
  unrefereed preprints (bb N2): the QRH 7/8 for Dirichlet L-functions already in the record (reference_openai_math_qrh; the OpenAI
  Lean proof kernel-checked in the replay of 2026-10-07, locally, not sandboxed; Tao :15 names the QRH papers and :30 calls their
  parity-breaking "some (still poorly understood) automorphic miracle"), and independently this elementary route (Banks Thm 1.1
  explicit, Kerr, Green; none refereed; Banks's small-q constant for the second assertion, q ≥ 3, rests on Lu–Zaman–Zhao, "a
  computation that we have not verified", :1007). Any CORE wording must carry those labels; whether CORE :24 says so, and whether
  the :66–68 footnote above is added, are the user's decisions, not this addendum's.

## 7. Owed and not read

- The OpenAI manuscript; Masser 1981; Laurent 1991; Lu–Zaman–Zhao. Nothing above rests on them beyond what Banks, Kerr and Green
  state about them.
- Bombieri–Vinogradov for Λ at source (for c_λ/2 ∈ 𝒮_{1/2} in §3); the deviation estimate for c_χ/2 at moduli q | q′ is PROPOSED.
- "There is no d with (d/p) = −1 for all p" is FROM MEMORY (Dirichlet's theorem on primes in progressions suffices).
- §2(g′)'s derivative computation is PROVED (bb re-derived it). Rev 1's irreparability claim is WITHDRAWN (B1): the diagonal
  repair in §2(g″) restores the multiplicity; the loss is rank. The all-primes Chebyshev-direction output in §2(g″) is bb's
  heuristic, PROPOSED, not a full computation.

Proposed re-scoring, in three lines:
1. Sign source: UNDECIDED, leaning NOT parity. Unchanged as a verdict; SUPPORTED still unavailable; neither REFUTED branch fires.
2. Correction to track C: a Frobenius route to parity-breaking over Z EXISTS (Siegel-zero proof, CITED-READ) but it is RELATIVE
   (Frob_p ∈ Gal(K/Q), nontrivial K/Q); the ABSOLUTE route a sign source for ζ needs is still missing (TWOLEG gate1 :35). Run on
   ζ (K = Q) the mechanism keeps its multiplicity but loses rank, and yields only the Chebyshev-direction bound over all primes,
   FF-1's orientation (§2(g″), bb PROPOSED).
3. CORE :66–68 stands: the proof's orientation is ff1 :84–87's (upper bound on a prime mass); it fills none of the three pieces.

conjecture1_proved = False. Not RH work. Nothing leaves the team without the user's word.
