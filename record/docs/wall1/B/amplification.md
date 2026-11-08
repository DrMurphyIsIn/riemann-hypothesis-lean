# WALL-1 track B: the amplification half

2026-10-14. Track B of WALL-1 (lead: session e4). AI work by one agent, same-session. Independent AI review by session bb (2026-10-14; [auditor's tree]/review_wall1_B/), corrections applied in place (see the last section). conjecture1_proved = False.
Nothing here is progress on RH. This memo is research documentation: it checks whether "amplification" (one off-line
zero forces ≫ T off-line zeros near the same real part) is a separate, well-posed half of RH. The answer is that it is
not, and the reasons are set out below.

Labels: PROVED (argued here, standard, same-session), COMPUTED (script path), CITED-READ (read in the source text),
CITED-ABS (abstract or listing only), FROM MEMORY, CONJECTURED, SPECULATIVE. Downloaded sources are in `B/refs/`.

## 0. Verdict in one paragraph

The decomposition RH = [density] + [amplification] is correct as logic: it is exactly the structure of Bagchi's proof
that strong recurrence implies RH. But it is degenerate. Since density (Bohr–Landau) is proved, amplification on its
own is equivalent to RH, so it cannot be a weaker or separate target. Every amplification mechanism found is one of
three kinds:

- **(a) Bagchi type** (universality plus Rouché). For ζ, Bagchi's mechanism holds on a compact set K exactly when ζ has
  no zero in the interior of K (Lemma 1.3). So it never applies to a seed zero; it restates zero-freeness one K at a time. The same
  mechanism *does* apply for EP5, EPQ2 and DH, because each of them is strongly universal (Lemma 1.4). So the
  mechanism is blind to the fakes by design: they satisfy it and fail density, and all of the ζ-specific content sits
  in the density half.
- **(b) Near-pole arguments** (the classical zero-free region, Deuring–Heilbronn repulsion, Turán power sums). These
  work only within O(1/log t) of σ = 1, and they repel zeros rather than multiply them.
- **(c) Ω-type results.** These turn one zero into oscillations of the primes, not into more zeros.

The self-approximation theorems of Nakamura and Pańkowski hold for every d ≠ 0. A version uniform in d as d → 0
implies Bagchi's d = 0 statement (the converse is a gap), so the d → 0 attack is SR in disguise.

An earlier version gave a "sharpest statement" in random-model language: the base point X ≡ 1 lies in the support of
the limit law. That statement is **withdrawn** after review (§5): it is a tautology for "ζ has no zeros in D", and its
reading in terms of the pole at s = 1 was wrong. What remains is that amplification is not a new missing piece and is
not better posed than Weil positivity.

**Correction to the brief.** In generalized strong recurrence ζ(s+idτ) ≈ ζ(s+iτ), the case **d = 0** is Bagchi's
statement, which is equivalent to RH, and **d = 1** is trivial (Nakamura–Pańkowski 2012, Introduction; Pańkowski 2015,
Introduction: "the Riemann Hypothesis is equivalent to the generalized strong recurrence property for ζ(s) with
parameter d = 0"). CITED-READ. So the limit that matters is d → 0, not α → 1.

## 1. Bagchi: strong recurrence ⇔ RH

**Theorem (Bagchi 1981 thesis; Acta Math. Hungar. 50 (1987) 227–240).** Write D = {1/2 < σ < 1}. RH holds if and only
if, for every compact K ⊂ D with connected complement and every ε > 0,

  liminf_{T→∞} (1/T) meas{τ ∈ [0,T] : max_{s∈K} |ζ(s+iτ) − ζ(s)| < ε} > 0.   (SR)

Status: CITED-READ as Theorem A of Nakamura–Pańkowski, arXiv:1203.1393, and eq. (1) of Pańkowski, arXiv:1503.06931.
The originals are not read. Bagchi's thesis and the 1987 paper are FROM MEMORY via those reference lists, and the
Math. Z. 181 (1982) paper is the joint-universality paper. Bagchi extended the result to Dirichlet L-functions (GRH ⇔
SR for L(s,χ)), and Steuding, LNM 1877, Thm 8.4, extends it to general universal L-functions (CITED-READ as cited by
Pańkowski). Bagchi's theorem itself is Steuding Thm 8.3 and Matsumoto's survey (arXiv:1407.4216) Thm 20 (per review;
TOC/survey checked by the reviewer, not by this track).

Bohr's precursor: for a non-principal χ, RH for L(s,χ) holds if and only if L(s,χ) is almost periodic, in Bohr's
uniform sense, in σ > 1/2 (CITED-READ as stated in Garunkštis, arXiv:1006.1507, Introduction). The theorem is
stated for non-principal χ. (An earlier version read this as a sign that the pole is the obstruction; that reading is
withdrawn, see §1.5.)

### 1.1 The proof that SR implies RH (this is the amplification step)

PROVED (standard). It is the argument sketched in Nakamura–Pańkowski, Thm 2.1, which is CITED-READ, and in
Lamzouri–Lester–Radziwiłł, Introduction, also CITED-READ.

Suppose ζ(ξ) = 0 with ξ = β + iγ and 1/2 < β < 1. Choose r > 0 such that the closed disc K = {|s − ξ| ≤ r} lies in D
and ζ has no zero on ∂K. Put ε := min_{∂K} |ζ| > 0.

For every τ in the set E = {τ : max_K |ζ(s+iτ) − ζ(s)| < ε}, Rouché's theorem applies on ∂K:
|ζ(s+iτ) − ζ(s)| < |ζ(s)|. So ζ(s+iτ) has as many zeros in K as ζ(s) does, which is at least one. In other words ζ
has a zero in the disc K + iτ.

One zero ρ lies in K + iτ only for τ in an interval of length at most 2r. So
#{zeros in [β − r, β + r] × [0, T + r]} ≥ meas(E ∩ [0,T]) / (2r).

By (SR) the right-hand side is ≥ c T. But the Bohr–Landau theorem gives N(β − r, T) = o(T). Contradiction.

So the step "SR ⇒ amplification" is just Rouché applied to each recurrence time, and the step "amplification ⇒ RH" is
just density. The decomposition the brief proposes is literally this proof.

### 1.2 The proof that RH implies SR

This is Voronin universality with target f = ζ|_K. That target is allowed only because, under RH, ζ has no zero on K.
CITED-READ, Pańkowski 2015 / Nakamura–Pańkowski 2012: "If the Riemann hypothesis is true we can apply Voronin's
universality theorem." The target must be non-vanishing (Lamzouri–Lester–Radziwiłł, p. 2: "if f were allowed to
vanish then ... Rouché ... would produce ≫ T zeros ... contradicting the simplest zero-density theorems"). CITED-READ.

### 1.3 Lemma 1.3: Bagchi's theorem is K-local

**Lemma 1.3.** Let K ⊂ D be compact with connected complement, and write SR(K) for (SR) for all ε on this one K.
- (i) If ζ has no zero on K, then SR(K) holds.
- (ii) If ζ has a zero in the interior K° of K, then SR(K) fails.

The two-sided statement holds only for interior zeros: **SR(K) ⇔ ζ has no zero in K°**. A zero ρ on ∂K does not
break SR(K). The reviewer's argument: take g_η(s) = ζ(s)(s − ρ − η)/(s − ρ) with ρ + η ∉ K, so the zero is pushed
out; then g_η is non-vanishing on K and ‖g_η − ζ‖_K → 0 as η → 0, and Voronin applies to g_η. In particular SR(K)
holds unconditionally for every K with empty interior.

Status: (i) and (ii) PROVED from Voronin's theorem (CITED) plus the argument of §1.1 applied to a small disc around the
zero inside K°, since SR(K) implies SR on every sub-disc. This is Matsumoto's survey, Thm 11 / Cor. 2 ("strongly
universal ⇒ ≫ T zeros"; "ζ is not strongly universal") localised to one disc, and Steuding Thm 8.3 (both as identified
by the reviewer). The ∂K refinement is the reviewer's, checked here and accepted.

**Consequence.** Bagchi's amplification never applies to a seed zero. Its hypothesis on a disc around the zero, SR(K),
is false exactly when the zero exists. So "SR ∧ zero ⇒ ≫ T zeros" is vacuous, and the only content of (SR) for ζ is
"ζ ≠ 0 on K°", one K at a time. In the paper's classification (§After the map, Synthesis) it belongs with Nakamura's
criterion: category (iii), a restatement of nonvanishing. It is **not** a collapse in the narrow sense of kill test 1,
because no Weil positivity or RR-square appears. But its only proof is "nonvanishing on K plus universality", so its
existence follows from (local) RH, which is the broad sense of kill test 1.

Unconditionally, SR(K) is a **theorem** for every K below the verified height of RH and for every K inside the
zero-free region. That is a K-local "reaching the line" that carries no information beyond the zero computations
themselves.

### 1.4 The fakes: amplification holds, because they are strongly universal

**Lemma 1.4.** EP5, EPQ2 and DH are strongly universal on D: they approximate every f that is continuous on K and
analytic in its interior, including f with zeros, for a set of τ of positive lower density. In particular each of
them satisfies SR(K) for every K, including discs around its own off-line zeros.

Proof. PROVED, standard, given Voronin's joint universality for pairwise non-equivalent Dirichlet characters. Joint
universality is FROM MEMORY: Voronin 1975, Gonek 1979 thesis, Bagchi 1982 (Math. Z. 181, title CITED-READ via
Pańkowski's reference list), and Steuding LNM 1877 Thm 12.8 (cited by Pańkowski, Remark 1.2, as "twists ... with
pairwise non-equivalent Dirichlet characters").

Literature for the conclusion (identified by the reviewer from Matsumoto's survey; not read by this track):
- Nakamura–Pańkowski, "On universality for linear combinations of L-functions", Monatsh. Math. 165 (2012) 433–446
  (Matsumoto Thm 31). Σ P_j L_j is strongly universal under hybrid joint universality; this covers DH directly. EP5 is a
  sum of *products*, so for EP5 the four-function argument below is the route.
- Nakamura–Pańkowski, "On zeros and c-values of Epstein zeta-functions", Šiauliai Math. Semin. 8 (2013) 181–195: the
  Epstein-specific reference.
- Kaczorowski–Kulas (below) via Gonek's hybrid joint universality: ≫ T zeros for Σ P_j L(s,χ_j). CITED-ABS.
- Laurinčikas–Šiaučiūnas is *not* a citation for EP5; their strong universality concerns periodic and periodic-Hurwitz
  zeta functions. (This memo did not cite them; the note is kept so that it is not added later.)

A simpler split, from the reviewer, also works: ζ ≈ f + M, L(χ−20) ≈ 1, L(χ−4) ≈ −M, L(χ5) ≈ 1.

- EP5 = ζ·L(χ−20) + L(χ−4)·L(χ5). The four characters 1, χ−20, χ−4, χ5 are primitive and distinct, so they are
  non-equivalent. Given f on K, take M > max_K |f| + 1, so that h1 := f + M and h2 := −M are non-vanishing. Write
  h1 = e^{u1}·e^{u1'} and h2 = e^{u2}·e^{u2'}, splitting the logarithms in half. Joint universality approximates
  (ζ, L(χ−20), L(χ−4), L(χ5)) by (e^{u1}, e^{u1'}, e^{u2}, e^{u2'}) uniformly on K for τ of positive lower density.
  Then EP5(s+iτ) ≈ h1 + h2 = f.
- EPQ2 is the same with h2 → −h2.
- DH = ((1−iκ)L(χ) + (1+iκ)L(χ̄))/2 with χ mod 5 complex. χ and χ̄ are non-equivalent, so the same argument works
  with two functions.

Consequences:

- The zero counts. Voronin (Trudy MIAN 142 (1976)) shows that Epstein zetas with h > 1 have ≥ c(σ1,σ2)·T zeros in
  σ1 < σ < σ2 for every 1/2 < σ1 < σ2 < 1. Lee (arXiv:1204.6297, Thm 1.3) gives the asymptotic c·T + o(T), with
  c > 0 for Q1 = m²+5n² (EP5) and Q2 = 2m²+2mn+3n² (EPQ2) whenever 1/2 < σ1 < σ(Qi). CITED-READ (Lee's statement of
  Voronin; Lee's theorem).
- For DH the analogous ≫ T result is classical. It is FROM MEMORY (Voronin; Karatsuba–Voronin, Ch. VI–VII), and it
  also follows from Lemma 1.4.
- Kaczorowski–Kulas (Monatsh. Math. 150 (2007) 217–232) prove, for degree 1 in the extended Selberg class, that a
  non-trivial density estimate forces an Euler product. CITED-ABS. It is a converse on the density side and relevant
  to track A.

So for the fakes the amplification mechanism applies at every seed zero, and its conclusion holds anyway because
density fails. **The amplification mechanism is the ζ-blind half, by design.** The fakes satisfy SR and fail density. So kill test
12, which asks a candidate *sign* to reject the fakes, does not bite on this half by itself; the half is disqualified by
A ⇔ RH (§5) and Lemma 1.3, not by KT12. It does not separate ζ from the fakes. The density
half does.

COMPUTED illustration (`B/b1_jensen_model.py`, part 4; output in `B/out/b1_jensen_model.txt`). Starting from EP5's
seed zero ρ0 = 0.93767 + 29.98340i, on the disc of radius 0.04, the Rouché test fired at 4 distinct shifts with τ ≤ 600,
each confirmed by the argument principle (§7). The first was τ = −14.32 (sup over 16 circle points,
0.0548 < ε0 = 0.0638). The argument principle and findroot then confirmed a zero at
**0.932969697485 + 15.668249531278i**, which is *not* in the BRIDGE B1 list of 18 zeros for t < 200
(`bridge/B1/t3b_epstein_zeros.py`). That list is therefore incomplete; track C has been told. This is same-session
evidence only. The 16-point sup is not a rigorous Rouché certificate, but the zero itself was checked by the argument
principle with 400 points (winding 1.0000).

### 1.5 The random-model reading (pole interpretation withdrawn)

The model (Bagchi; CITED-READ in Lamzouri–Lester–Radziwiłł §1): ζ(s+iU_T) with U_T uniform on [T, 2T] converges in law
in H(K) to ζ(s,X) = ∏_p (1 − X_p p^{−s})^{−1}, with X_p independent and uniform on the unit circle. The product
converges almost surely for σ > 1/2. The support of the law is {non-vanishing f} ∪ {0}; this is how Voronin's theorem
is reduced to a support statement (CITED-READ, same paragraph). The orbit τ ↦ (p^{−iτ})_p is a Kronecker flow on the
torus T^∞ starting from the point X ≡ 1, and ζ = "ζ(·, 1)".

**Observation 1.5.**
- WITHDRAWN: "X ≡ 1 is the one atypical point that carries the pole". This is **wrong**. Every point X_τ = (p^{−iτ})_p
  of the Kronecker orbit makes Σ X_p p^{−s} = Σ p^{−(s+iτ)} diverge for σ < 1 in exactly the same way, with its pole at
  1 − iτ. The whole orbit is a null set outside the almost-sure convergence set, and nothing singles out τ = 0. The
  random product is not defined at X ≡ 1 on D at all. (Reviewer bb, §4; accepted.)
- RH ⇔ for every K, ζ|_K ∈ supp(law of ζ(·,X)|_K) (with closed sup-norm supports, ⇔ no zero in K°). PROVED, but
  **tautological**: the support is {non-vanishing} ∪ {0}, so by Hurwitz the statement just says ζ has no zeros in D. It
  uses no property of the law beyond its support.
- Density (Bohr–Landau), in this language: the limit law gives zero mass to functions with zeros. (The *proof* of
  Bohr–Landau uses mean values, not the model, but the two statements match: Littlewood's lemma gives N(σ,T) = o(T)
  ⇔ φ_ζ(σ) := lim (1/T)∫ log|ζ(σ+it)| dt = 0 for σ > 1/2, and E log|ζ(σ,X)| = Re E log ζ(σ,X) = 0 exactly.)

What survives: density is a property of the law (ζ-specific, proved, reaching the line), and amplification is
fake-blind as a mechanism, since the fakes' laws have full support. The earlier "pole / B12" interpretation (the base
point fails to be typical where the pole lives) is **dropped**: by the first bullet, it is not supported. If anything,
the atypicality that matters is membership of the Kronecker orbit, not the pole; this is not pursued here.

## 2. Self-approximation (generalized strong recurrence) and the limit d → 0

Statement GSR(d): for every compact K ⊂ D with connected complement and every ε > 0,
liminf (1/T) meas{τ ≤ T : max_K |ζ(s+iτ) − ζ(s+idτ)| < ε} > 0.

What is proved (all CITED-READ in arXiv:1203.1393 §1 and arXiv:1503.06931 §1 unless marked):

| d | result | source |
|---|---|---|
| 0 | GSR(0) ⇔ RH | Bagchi; log ζ version: Nakamura–Pańkowski Thm 2.1 |
| 1 | trivial | |
| algebraic irrational | GSR(d); also almost all d | Nakamura, Acta Arith. 138 (2009) 357–362 |
| every irrational | joint universality (Theorem A of 1503.06931), hence GSR(d). By the six-exponentials theorem only finitely many primes enter a linear relation among {log p} ∪ {d log p} | Pańkowski, Shaker 2009, pp. 305–315 (FROM MEMORY for the paper itself; content CITED-READ via 1503.06931) |
| rational ≠ 0 | claimed by Garunkštis (JNT 131 (2011) 1286–1295) and Nakamura (Arch. Math. 95 (2010) 549–555); **gap**: they proved only \|ζ(s+idτ)/ζ(s+iτ) − 1\| < ε (Remark 2.3) | 1203.1393 |
| all real d ≠ 0, for log ζ | GSR for log ζ | Nakamura–Pańkowski Thm 2.2 |
| rational a/b, gcd 1, \|a−b\| ≠ 1 | GSR(d) for ζ | Nakamura–Pańkowski Thm 3.1 (Arch. Math. 99 (2012) 43–47) |
| all rational ≠ 0, ±1 | joint universality of (ζ(s+iaτ), ζ(s+ibτ)) for ab ≠ ±1 (Thm 1.1), hence GSR(d) for every d ≠ 0 | Pańkowski, arXiv:1503.06931 (JNT 2016) |
| (related) | self-approximation for ζ | Nakamura–Pańkowski, Bull. Austral. Math. Soc. 87 (2013) 452–461 (per review; not read) |
| effective | "Effective version of self-approximation for the Riemann zeta function" | Nakamura, Math. Nachr. (2017), title only, CITED-ABS |

So GSR(d) is known for **every d ≠ 0**. That is the status Pańkowski's abstract states (CITED-READ).

**What blocks d → 0.** PROVED (elementary, given the theorems above).

1. *The proofs never use ζ|_K itself.* GSR(d) for d ≠ 0 is deduced from joint universality: choose one
   non-vanishing h and approximate both ζ(s+iτ) ≈ h and ζ(s+idτ) ≈ h. Nothing about ζ|_K itself enters, so nothing
   about its zeros enters. At d = 0 the second shift is frozen at ζ|_K, and the argument has nothing to approximate.
2. *The limit law jumps at d = 0.* For d such that {log p} ∪ {d log p} is Q-linearly independent (algebraic
   irrational d, almost all d), the joint law of (ζ(·+iτ), ζ(·+idτ)) is μ⊗μ, the same for all such d. This is
   *not* true for every irrational d: Pańkowski shows only that finitely many primes can enter a relation, and for
   d = log 2/log 3 we have 3^{−idτ} = 2^{−iτ}, which couples coordinates. (Corrected after review.) For those d the natural lower bound P(‖X − Y‖ < ε), with X and Y
   independent copies of law μ, does not depend on d. At d = 0 the law is δ_{ζ|K} ⊗ μ, and the bound becomes μ(B(ζ|_K, ε)), which is
   0 if ζ has a zero in K. No continuity in d at 0 is available, because the limit object is discontinuous there.
3. *A single zero is not amplified for any fixed d ≠ 0.* A zero near height γ0 is transported to the τ with dτ within
   r of γ0, an interval of length 2r/|d|, which has density 0 in [0, T].
4. *Uniformity in (d, T) implies RH.* Suppose there exist c > 0 and T0 such that for all T ≥ T0 and all
   d ∈ (0, 1], (1/T) meas{τ ≤ T : ‖ζ(·+iτ) − ζ(·+idτ)‖_K < ε} ≥ c. Let d → 0 with T fixed. By continuity of ζ, and
   dominated convergence on the indicator of an open condition, the d = 0 set satisfies the same bound up to the
   boundary. That gives SR(K), hence RH. PROVED (elementary; needs c and T0
   independent of d for each ε).

   The converse (RH ⇒ uniform GSR) is a **GAP**. An earlier version said that at scale d ≍ 1/T "the statement *is* SR
   for a thickened K"; that is not an argument, because the target ζ(·+idτ) moves with τ, and a T0 uniform over all
   d ∈ (0,1] is not addressed. CONJECTURED true; not proved here.

   So the d → 0 attack is SR in disguise (only the proved direction is needed for this). Whether uniformity fails is
   not known.

Rates: the effective universality theorem gives convergence of (1/T) meas to the model probability only at rate
(log T)^{−(3/4−r)/11+o(1)} (Lamzouri–Lester–Radziwiłł, Thm 1.1, CITED-READ). Garunkštis (2003) gave explicit
positive-density lower bounds that are astronomically small in ε (FROM MEMORY via LLR's discussion and search results;
CITED-ABS). This is why direct recurrence-density numerics at small ε are hopeless.

## 3. Deuring–Heilbronn, Turán's power sums, and the classical zero-free region

All FROM MEMORY unless marked. Montgomery, *Topics in Multiplicative Number Theory*, LNM 227 (1971), contains Turán's
method and the Deuring–Heilbronn phenomenon; the chapter numbers are not verified.

**Why the classical zero-free region stops near σ = 1.** PROVED, standard. For σ > 1 we have
Re[−3ζ'/ζ(σ) − 4ζ'/ζ(σ+it) − ζ'/ζ(σ+2it)] ≥ 0, from Λ(n) ≥ 0 and 3 + 4cos θ + cos 2θ ≥ 0. The Hadamard product gives:

- −ζ'/ζ(σ) ≤ 1/(σ−1) + O(1);
- −Re ζ'/ζ(σ+it) ≤ −1/(σ−β) + C log t, if β + it is a zero (the other zeros contribute with a good sign and are dropped);
- −Re ζ'/ζ(σ+2it) ≤ C log t.

Hence 4/(σ−β) ≤ 3/(σ−1) + C' log t. With σ − 1 = λ(1−β) and λ > 3 this gives 1 − β ≥ c/log t, and nothing more.

The positivity is available only at σ > 1, where the Dirichlet series converges. It reaches a zero only through the
kernel 1/(σ−β), whose size decays with the distance σ − β, and it must beat the O(log t) contributed by Γ and the
zeros at height up to t. For β = 0.7 the left side is O(1) and the inequality is empty. The argument's "information
radius" is about 1/log t from the pole's line. It is also a single-zero contradiction argument: no other zeros are
produced.

**Deuring–Heilbronn.**

- *Repulsion* (Linnik; Montgomery; Bombieri): if L(β1, χ1) = 0 with β1 = 1 − λ1/log Q, λ1 small, then every other zero
  of L(s,χ) with conductor ≤ Q and |t| ≤ T satisfies 1 − β ≥ c·log(1/λ1)/log(QT). The mechanism is the positivity of
  the coefficients of ζ L(χ1) L(χ) L(χχ1), or power sums, near s = 1. It is **repulsion near σ = 1**, the opposite of
  amplification. For a zero with 1 − β ≍ 1 it gives nothing, because the strength log(1/λ1) needs λ1 → 0.
- *Class-number form* (Deuring 1933; Heilbronn 1934): if ζ has a zero off the line, then h(−d) → ∞. This is a global
  consequence of one off-line zero, but in the **conductor aspect**, not in height, and it says nothing about zero
  counts. Its mechanism is the Chowla–Selberg/Hecke expansion of Epstein zetas, the same objects as EP5 and EPQ2; it
  compares ζ_K(ρ) = 0 with the Epstein main terms a^{−s}ζ(2s) + …. (FROM MEMORY.)

**Turán's power sums.** Turán's second main theorem bounds max_{m<ν≤m+n} |Σ b_j z_j^ν| from below. In prime number
theory it gives:

- (i) zero-density estimates near σ = 1 (Turán; Halász–Turán), the "density" side again, near σ = 1;
- (ii) *localized Ω-results*: if ζ(ρ0) = 0, then |ψ(x) − x| is ≥ x^{β0} exp(−c log x · log₃x / log₂x) for some x in
  every interval [Y, Y^{c}] (Turán; Knapowski; Pintz 1980; Kaczorowski–Pintz on the number of sign changes).

Item (ii) is amplification of one zero into **many prime-side oscillations**, not into more zeros. Each oscillation is
produced by ρ0 itself, so it does not contradict N(σ,T) = o(T). Turning it into a contradiction would need a
prime-side upper bound of square-root quality, which is RH. Sieve bounds such as Brun–Titchmarsh are Euler-product
specific but lose a factor of 2 (the parity barrier); they can see only Siegel-type zeros with 1 − β ≪ 1/log.
SPECULATIVE as a summary; each ingredient is FROM MEMORY. Search results confirm the Turán–Knapowski–Pintz programme
only in general terms (CITED-ABS).

## 4. Other candidates for "one zero ⇒ ≫ T zeros"

- **Weak recurrence** (infinitely many recurrence times τ, without positive density) gives infinitely many zeros near
  Re = β. That is compatible with N(σ,T) = o(T), so it does not imply RH. **Positive upper density** of the recurrence
  set does imply RH, by §1.1, since Bohr–Landau holds for all T. So the dividing line is exactly "positive density",
  the scale of the density theorem. PROVED (elementary).
- **Finite jets.** Voronin's multidimensional denseness theorem says (ζ, ζ', …, ζ^{(n)})(σ+it) is dense in C^{n+1}
  (FROM MEMORY). Recurrence of a finite jet, even of a jet (0, z1, …) at a hypothetical zero, therefore has positive
  density unconditionally, and cannot detect RH. Only the sup norm on an open set, through Rouché, sees zeros. PROVED
  given the cited theorem.
- **a-points.** For a ≠ 0, ζ has ≍ T a-points in every substrip, with density given by the Jensen function
  φ_{ζ−a}'' / 2π (Borchsenius–Jessen; Lee, Prop. 2.1 is the |f'|²-weighted version, CITED-READ). At a = 0 the density
  is 0. The discontinuity at a = 0 is the density theorem; there is no amplification statement here. FROM MEMORY,
  except Lee's proposition.
- **The explicit formula / Ingham.** One zero gives ψ(x) − x = Ω±(x^{β0−ε}) (Landau–Ingham, via Landau's lemma). This
  is again a prime-side consequence of one zero, and by itself it is compatible with density. FROM MEMORY.
- **Functional equation and Galois.** One zero gives four (ρ, ρ̄, 1−ρ, 1−ρ̄), and by Aramata–Brauer it is a zero of
  every Dedekind zeta. That is finite, or across fields, not ≫ T in height.

No unconditional mechanism of the required form was found. CONJECTURED: none exists that is not RH in disguise,
because given density any such mechanism is equivalent to RH (§5).

## 5. Answers

**Is the decomposition RH = density + amplification correct?** As logic, yes: Bagchi's proof (§1.1) is exactly
density + (SR ⇒ amplification). But write A for "one off-line zero ⇒ ≫ T off-line zeros nearby" and D for Bohr–Landau.
Then A ∧ D ⇒ RH, and RH ⇒ A vacuously. Since D is proved, **A ⇔ RH**. PROVED (trivial). So the decomposition does not
split RH into two pieces of lower strength. It splits RH into a proved ζ-specific piece and a piece that is RH again.

**Is amplification better posed than Weil positivity, in the sense of kill tests 1, 12 and 13?**

| kill test | Bagchi SR / amplification |
|---|---|
| 1 (derivation, collapse) | Not a collapse in the narrow sense: no Weil form, no RR-square. But SR(K) ⇔ ζ has no zero in K° (Lemma 1.3), so its existence follows from RH and its only proof is local nonvanishing plus universality. It is a restatement of nonvanishing, in category (iii) of the Synthesis. **Fails in the broad sense.** |
| 12 (sums of Euler products) | **Does not bite on this half by itself.** The half is fake-blind by design: the fakes satisfy SR (Lemma 1.4; COMPUTED example §1.4) and fail density. KT12 tests a candidate sign; SR is not one. The disqualification is A ⇔ RH plus Lemma 1.3 (KT1, broad sense). (Corrected after review; earlier "Fails".) |
| 13 (reaching the line) | SR(K) reaches the line K by K, but only as a restatement of zero-freeness on K. GSR(d), d ≠ 0, reaches the line and is proved, but it is fake-blind: it extends to "the wide class of L-functions for which universality is proved by Voronin's approach" (Pańkowski Remark 1.2, CITED-READ), and it is silent on zeros. **Passes only vacuously.** |

So amplification is **not** better posed than Weil positivity. Both are RH, and the amplification form, through
Lemma 1.3, is a K-local restatement of nonvanishing.

**Sharpest statement of what is missing: WITHDRAWN.** The earlier version stated "RH ⇔ the base point X ≡ 1, the unique
point carrying the pole, gives ζ|_K ∈ supp μ_K". The equivalence is true but tautological (supp μ_K is the closure of
the non-vanishing functions, so it says "ζ has no zeros"), and "unique point carrying the pole" is wrong (§1.5). The
pole / B12 reading is dropped. What can be said without overreach: the density theorems carry ζ-specificity to the line
as a property of the limit law of vertical shifts; turning that into pointwise zero-freeness is RH itself (§5, A ⇔ RH),
and no mechanism for it was found.

**Proposed amendment wording, for the lead.** In B12 / kill test 13, add: "Zero-density estimates (Bohr–Landau,
Selberg) carry ζ-specificity to the line, but only as a property of the limit law of vertical shifts. The step from
density to pointwise zero-freeness (Bagchi's strong recurrence; generalized strong recurrence as d → 0) is K-locally
equivalent to zero-freeness in the interior of K, holds for EP5, EPQ2 and DH by strong universality (they satisfy it
and fail density), and is therefore not an independent half. Killed: Bagchi SR and GSR(d → 0) as amplification mechanisms; Deuring–Heilbronn repulsion and Turán power sums
(near σ = 1 only)."

## 6. A concrete, falsifiable test for track C

Direct recurrence-density measurement is hopeless. The rate in Lamzouri–Lester–Radziwiłł is (log T)^{−small}, and
Rouché certification requires sup-norm closeness on a circle. In the pilot it fired at 4 distinct shifts out of about 31,000 (see
§7). The feasible test measures the mechanism through its integrated form, the Jensen function. It needs no zero
finding.

**Status after review: Test J is a consistency check, not a test of the amplification half.** For EP5 and EPQ2, the
statement it checks (P1) is a theorem: Lee, arXiv:1204.6297, Thm 1.3, proves that the zero density converges to the
random-model Jensen-function value. A match at T ≈ 10³ confirms Lee's theorem and the code numerically. A mismatch
would indicate slow convergence or a bug; it could not refute Lemma 1.4, which is a theorem anyway. (P3) is true by
construction, since the ζ model gives φ ≡ 0 by E log ζ(σ,X) = 0. So Test J carries no weight on the amplification
question; it is kept as a cross-check of track C's counts.

**Test J (random model vs the actual function).** For F ∈ {ζ, EP5, EPQ2, DH} and σ on a grid in [0.55, 1.3]:

1. *Model.* Compute φ_F^model(σ) = E log|F(σ, X)| by Monte Carlo over random Euler products. The prediction is
   ν_F^model(σ) = −(φ_F^model'(σ) + log n0)/(2π), the number of zeros with Re > σ per unit height, where n0 is the
   first n with a(n) ≠ 0. For ζ the model gives φ ≡ 0 and ν ≡ 0 **exactly**, since Re E log ζ(σ,X) = 0. For the fakes
   it gives explicit positive values.
2. *Function.* Compute φ_F^emp(σ) = (1/T)∫ log|F(σ+it)| dt for T = 10³ to 10⁴. Littlewood's lemma turns it into
   ν_F^emp(σ). Cross-check against C's argument-principle counts N_off(σ0, T)/T at σ0 = 0.6, 0.7 and 0.8.
3. *Falsifiable predictions.*
   - (P1) For EP5, EPQ2 and DH, N_off(σ0,T)/T → ν^model(σ0), within Poisson error √N/T plus a slow convergence term.
     For EP5/EPQ2 this is Lee's theorem (see the status note above); for EPQ2, compare strip-only densities
     ν(σ0) − ν(1), because EPQ2 = 2·2^{−s} + 2·3^{−s} + … has zeros in σ > 1 at density about log(3/2)/2π = 0.0645.
     Differentiate φ with a fine step (h ≤ 0.01), not a coarse grid.
   - (P2) For ζ, ν^emp(σ) = O(log T / T) for σ ≥ 0.55. Any stable positive value would contradict the numerical
     verification of RH, so this is a control.
   - (P3) The **separation between ζ and the fakes lies entirely in φ^model**, a property of the law. Plugging the same
     T and the same estimator into the fakes gives ν ≍ 0.05–0.2.

   This test shows that the "amplification side" adds no separation of its own: once the law is fixed, the actual
   function behaves as a typical sample for the fakes, and for ζ the law already forbids zeros.
4. *Optional seeded-recurrence add-on.* From each fake's known zero ρ0, scan τ ≤ T and count Rouché-certified
   recurrences (circle radius r = 0.04, at least 64 circle points). Each hit must yield a zero (argument principle).
   Compare the hit density with the model probability P(‖F(·,X) − F|_D‖_{∂D} < ε0), estimated by the same Monte Carlo.
   Expect tiny but nonzero values for the fakes. For ζ the test cannot be set up, because there is no seed. That is
   §1.3 in numerical form.

## 7. Pilot run

See `B/out/b1_jensen_model.txt`: T = 1000, dt = 0.02, primes ≤ 2·10⁵, 3000 model samples, common random numbers in σ.
Evaluator `B/fastL.py`: Euler–Maclaurin per residue class mod 20, maximum relative error 3.9e−9 against mpmath at
heights 30–2500 (COMPUTED). The numbers are filled in below from the output.

All COMPUTED, same-session, unreviewed. The table gives ν(σ), the number of zeros with Re > σ per unit height; "emp"
is Littlewood on t ∈ [5, 1000].

Original pilot table (b1; model ν from np.gradient on a 0.05 σ-grid; **the model columns are superseded below**):

| σ | ζ emp | ζ model | EP5 emp | EP5 model | EPQ2 emp | EPQ2 model | DH emp | DH model |
|---|---|---|---|---|---|---|---|---|
| 0.60 | −0.0001 | −0.0008 | 0.192 | 0.298 | 0.156 | 0.232 | 0.024 | 0.107 |
| 0.70 | 0.0000 | −0.0037 | 0.121 | 0.130 | 0.120 | 0.133 | 0.017 | 0.032 |
| 0.80 | 0.0000 | −0.0041 | 0.066 | 0.064 | 0.098 | 0.101 | 0.008 | 0.011 |
| 0.90 | 0.0000 | −0.0040 | 0.022 | 0.020 | 0.085 | 0.084 | 0.0004 | 0.005 |
| 1.00 | 0.0000 | −0.0037 | 0.0002 | −0.0003 | 0.075 | 0.076 | 0.0001 | 0.004 |

**Recheck after review** (`B/b5_model_fine.py`, `B/out/b5_model_fine.txt`): same model, per-sample centred difference
with h = 0.01, 8000 samples, primes ≤ 2·10⁵ plus a Gaussian tail. Naive standard errors; the per-sample derivative has a
heavy (about 1/r) tail near model zeros, so they are indicative only.

| σ | EP5 model (fine) | reviewer bb | EP5 emp | EPQ2 strip-only model (fine): ν(σ) − ν(1) | EPQ2 strip-only emp | DH model (fine) | reviewer bb | DH emp |
|---|---|---|---|---|---|---|---|---|
| 0.6 | 0.264 ± 0.011 | 0.243 ± 0.010 | 0.192 | 0.126 | 0.081 | 0.097 ± 0.008 | 0.086 ± 0.007 | 0.024 |
| 0.7 | 0.136 ± 0.006 | 0.123 ± 0.007 | 0.121 | 0.040 | 0.045 | 0.031 ± 0.005 | 0.022 ± 0.005 | 0.017 |
| 0.8 | 0.062 ± 0.005 | 0.065 ± 0.006 | 0.066 | 0.016 | 0.023 | 0.0095 ± 0.002 | 0.007 ± 0.002 | 0.008 |

How the discrepancy with the reviewer resolves:
- **EP5 at σ = 0.6: the original 0.298 was a coarse-gradient artefact**, as the reviewer said (centred difference over
  [0.55, 0.65] where ν is steep and convex). With h = 0.01 it is 0.264. The remaining gap to bb's 0.243 is 1.4 combined
  standard errors, within the (understated) noise.
- **DH: the "about 30% high" is not confirmed as a systematic error.** My fine-step values are 0.8–1.3 combined standard
  errors above bb's. bb's own batches scatter widely (in `model_mc_out.txt`: ν_DH(0.7) = 0.034, 0.018, 0.015, 0.020
  across four seeds of 2000). One systematic difference may contribute: b1/b5 add a Gaussian tail for primes > 2·10⁵,
  which adds variance to log F and hence slightly more model zeros; bb's scripts show no tail term. Not resolved; the
  honest statement is ν_DH^model(0.7) ∈ [0.02, 0.03].
- **EPQ2 strip-only:** most of EPQ2's ν at σ ≥ 0.7 comes from zeros with Re > 1 (ν(1.0) ≈ 0.075). Strip-only, the
  model and the function agree only roughly (0.040 vs 0.045 at 0.7, 0.016 vs 0.023 at 0.8), and not at 0.6.
- ζ's model value should be exactly 0; the −0.004 in the original table is Monte Carlo/truncation bias.

Findings:

- **EP5 matches the model at σ = 0.7 and 0.8, within the noise** (about 10% at N ≈ 120). This confirms Lee's theorem
  numerically and nothing more. At σ = 0.6 the empirical 0.192 is below the model 0.24–0.26; the gap is real at
  T = 1000, and "slower convergence near the line" is a plausible but untested explanation. EPQ2: see the strip-only
  column above; the earlier "match for σ ≥ 0.7" was dominated by zeros with Re > 1.
- **DH lags the model clearly only at σ = 0.6** (0.024 vs about 0.09); at 0.7 and 0.8 the empirical values are
  within about 1–2 standard errors of the recomputed model. Diagnostic (`B/b2_dh_diag.py`, `B/out/b2_dh_diag.txt`): DH vanishes where
  R = L(χ)/L(χ̄) equals −(1+iκ)/(1−iκ), at arg = −0.824π. On |R| ≈ 1 the arg law is far from uniform; it is
  concentrated near 0, because only primes ≡ 2, 3 mod 5 enter log R to first order. The target phase lies in a
  low-probability bin (empirical 0.013, model 0.021), so convergence there is slow. CONJECTURED explanation: finite T,
  not a model failure. Track C's larger T should decide it. The earlier "prediction ν_DH^emp(0.7) → about 0.03" is withdrawn as
  stated: the target itself is uncertain by about 30% (0.02–0.03). What remains testable is ν_DH^emp(0.6) rising
  from 0.024 towards about 0.09 as T grows.
- **ζ:** ν^emp = 0 to 4 decimals for σ ≥ 0.55, as expected from RH's verification. It is a control, not a test.
- **The BRIDGE B1 EP5 list is incomplete.** Argument principle on [σ0, 1.3] × [5, 200] (`B/b3_ep5_low.py`, integer
  windings) gives 31 / 22 / 15 / 7 zeros for σ0 = 0.6 / 0.7 / 0.8 / 0.9 (count of zeros with Re s > σ0, 5 ≤ t ≤ 200).
  **Independently CONFIRMED** by reviewer bb (own evaluator from lattice sums, adaptive argument principle on
  [σ0, 1.6] × [0.05, 200], with edge justifications): 31 / 22 / 15 for σ0 = 0.6 / 0.7 / 0.8 on 0 < t ≤ 200, and 191 /
  119 / 66 zeros with Re s > σ0 on 5 < t ≤ 1000, which reproduce the Littlewood column (0.192 / 0.121 / 0.066) exactly.
  **The σ0 = 0.8 cutoff is a knife edge**: there is a zero at 0.79977772317496 + 61.14025571028268i, 2.2·10⁻⁴ left of
  σ = 0.8; bb finds 16 for σ0 = 0.7995 and 15 for σ0 = 0.8005. Any citation of these counts must state the cutoff as
  "Re s > σ0" with σ0 exact and name this zero. The B1 list has 15 / 10 / 9 / 3. The paper's
  "18 for EP5 in 1/2 < σ ≤ 1.2, 0 < t < 200" (claim B1, which the paper already labels same-session) should be
  re-counted before any revision. Track C has been told. Track C has since given a consistent count with its own script (`C/count.py`): 35 zeros with σ > 0.55, 0 < t ≤ 200, including 0.93297 + 15.668i. That is a separate script in the same session, so it is not independent verification.
- **Seeded recurrence** (part 4): from ρ0, on the disc of radius 0.04, over 31,200 shifts with τ ≤ 600, there were 6
  Rouché hits (16-point sup, so not rigorous). They cluster at 4 distinct τ (−14.32, 140.14, 340.27, 371.42). Each was
  confirmed by the argument principle (400 points, winding 1.000; `B/b4_rouche_check.py`). That is about 4 seeded
  recurrences in about 625 units of height, a density of about 3·10⁻⁴ in τ-measure. So amplification visibly fires for
  EP5, but at a rate too low for small-ε statistics, which is why Test J is the recommended form.

## Sources

- Nakamura, Pańkowski, *Corrigendum for "The generalized strong recurrence for non-zero rational parameters"*,
  arXiv:1203.1393, Arch. Math. 99 (2012). Read: `refs/1203.1393.txt`.
- Pańkowski, *Joint universality and generalized strong recurrence with rational parameter*, arXiv:1503.06931; JNT
  (2016). Read: `refs/1503.06931.txt`.
- Garunkštis, *Self-approximation of Dirichlet L-functions*, arXiv:1006.1507v4; JNT 131 (2011). Introduction read.
- Lee, *On the zeros of Epstein zeta functions*, arXiv:1204.6297. Thm 1.1 (Voronin), Thm 1.3 and Prop. 2.1 read.
- Lamzouri, Lester, Radziwiłł, *An effective universality theorem for the Riemann zeta function*,
  math.mcgill.ca/radziwill/universality.pdf. Introduction and Thm 1.1 read.
- Kaczorowski, Kulas, Monatsh. Math. 150 (2007) 217–232: abstract only.
- Nakamura, Math. Nachr. (2017), effective self-approximation: title only.
- From memory: Bagchi (thesis 1981; Acta Math. Hungar. 1987); Voronin 1975/1976; Steuding LNM 1877; Montgomery LNM 227;
  Deuring 1933; Heilbronn 1934; Turán, Knapowski, Pintz; Ingham.

## Review applied (2026-10-14)

Review: [auditor's tree]/review_wall1_B/REVIEW_wall1_B_2026-10-14.md (AI review by session bb; not a human referee). Its
main verdict, that given Bohr–Landau amplification ⇔ RH and the decomposition is degenerate, is unchanged. The memo
before these edits is saved as `B/out/amplification_prereview.md`. Changes, in place:

1. **Lemma 1.3 (§1.3, §0, §5 table).** Kept the two one-way implications. Stated that the two-sided form is
   "SR(K) ⇔ no zero in K°" (a zero on ∂K can be pushed out; SR(K) is unconditional for K with empty interior). Cited
   Matsumoto's survey Thm 11 / Cor. 2 and Steuding Thm 8.3 (as identified by the reviewer).
2. **Lemma 1.4 citations (§1.4).** Added Nakamura–Pańkowski, Monatsh. Math. 165 (2012), for linear combinations, and
   their Šiauliai Math. Semin. 8 (2013) paper for Epstein. Laurinčikas–Šiaučiūnas: not cited anywhere in this memo; added
   a note not to cite it for EP5. Replaced "fails KT12" (§5 table, §1.4) with: the fakes satisfy SR and fail density, so
   KT12 does not bite on the amplification half by itself.
3. **Self-approximation (§2, §0).** "Uniform in (d, T) ⇒ SR" kept. "Uniformity ⇔ RH" changed to ⇒ only; the converse is
   a GAP (CONJECTURED). "Joint law μ⊗μ for every irrational d" restricted to d with {log p} ∪ {d log p} Q-independent,
   with the counterexample d = log 2/log 3. Added Nakamura–Pańkowski, Bull. Austral. Math. Soc. 87 (2013).
4. **"Sharpest statement" withdrawn (§0, §1.5, §5, Bohr remark in §1).** It is tautological; "X ≡ 1 is the unique
   atypical point carrying the pole" is wrong (every Kronecker-orbit point diverges for σ < 1, with its pole at 1 − iτ).
   The pole / B12 reading is dropped, including from the proposed amendment wording.
5. **Test J (§6, §7).** Marked as a consistency check: (P1) is Lee's theorem for EP5/EPQ2. EPQ2 compared strip-only,
   since its σ ≥ 0.7 match was mostly zeros with Re > 1. Model values rechecked with `B/b5_model_fine.py`: the EP5
   σ = 0.6 value 0.298 was a coarse-gradient artefact (now 0.264 ± 0.011, vs bb's 0.243 ± 0.010). The DH values
   (0.097 / 0.031 / 0.0095) are within about 1.3 combined standard errors of bb's (0.086 / 0.022 / 0.007), so the "30%
   high" is not confirmed as systematic; a possible contributor is the Gaussian prime tail in b1/b5, absent in bb's
   scripts. The DH "→ 0.03" prediction is withdrawn as stated.
6. **EP5 counts (§7).** Recorded bb's independent confirmation (31 / 22 / 15 on t ≤ 200; 191 / 119 / 66 on 5 < t ≤ 1000)
   and the knife edge at σ0 = 0.8 from the zero 0.79977772317496 + 61.14025571028268i, with cutoffs stated precisely.

Not changed: the verdict (amplification has no non-collapse, independently testable form; given density, A ⇔ RH), §3,
§4, and the BRIDGE B1 incompleteness finding.

### Model-value discrepancy: unresolved, not material (closed by bb, 2026-10-14)
- **EP5 at σ = 0.6:** this memo gives 0.264 ± 0.011 (b5_model_fine.py); the reviewer gives 0.243 ± 0.010, about 1.4σ apart.
- **DH:** this memo gives 0.097 / 0.031 / 0.0095; the reviewer gives 0.086 / 0.022 / 0.007.
- **Status:** unresolved, not material. The DH prediction is withdrawn, and Test J does not bear on Lemma 1.4. Neither
  model value is to be quoted as a result.

### DH model values: systematic offset, unresolved, not material (bb, 2026-10-14)
- **Finding:** in two tracks, the DH model values from this session exceed both the independent model and the observed
  density, by 15–30%.
  - WALL-1 B: about 30% above bb's model.
  - WALL-2 X2: ν(0.7) = 0.0276–0.0284, against bb's 0.0243 ± 0.0014 and the observed 0.0238 (wall1/C).
- **Cause:** not identified. Candidates are the Gaussian prime tail and the DH coefficient/phase normalisation.
- **Consequence:** DH model values are not quoted as results. No further work unless a verdict comes to depend on them.
