# Q3. What does a trace on Div¹ give for the p-term of Weil's explicit formula?

2026-10-12. Checks: `gate2/q3/checks.py` (output `checks_output.txt`); FS text read in `gate2/q3/fs.txt`. conjecture1_proved = False.

Labels: PROVED (cited or proved here), COMPUTED (derived here), CONJECTURED, SPECULATIVE.

## Verdict: ANSWERED-TRIVIALLY, with one OPEN refinement

1. **Trivial coefficients on Div¹ give zero.** RΓ(Div¹, Q_ℓ) ≅ Q_ℓ ⊕ Q_ℓ[−1], the cohomology of a circle, and every
   Lefschetz number of Frobenius on it is 1 − 1 = 0 (COMPUTED, §1a).
2. **The p-term is a Frobenius trace in exactly one sense**, which is the classical one:
   W_p(f) = Σ_{k≠0} log p · p^{−|k|/2} · tr(Frob^{k} | H⁰(I_p, Λ)) · f(k log p).
   Here H⁰(I_p, Λ) is the stalk of the trivial local system pulled back to Spd Q̆_p, a one-dimensional unramified line
   on which Frobenius acts by 1 (COMPUTED, §2). On Div¹ this is the stalk at the unique point, not a Lefschetz trace on
   RΓ(Div¹). It is the definition of the local L-factor, and Weil already wrote explicit formulas this way on Weil
   groups in 1972.
3. **Div¹ adds nothing beyond W_{Q_p}.** Fargues-Scholze Prop. IV.7.1 says étale sheaves on Div¹ are exactly
   W_{Q_p}-equivariant objects (fully faithful pullback from [∗/W_E]). Every trace computed on Div¹ with locally constant
   coefficients is therefore a computation in the representation theory of W_{Q_p} (PROVED, §1).
4. **Neither factor comes from Div¹.** log p is the length of the circle R/(log p)Z = log|Art(W_{Q_p})|, also the
   radius circle of the Fargues-Fontaine curve. p^{−|k|/2} is Connes's transverse weight |u|^{−1/2}/|1−u^{−1}|_p, which
   off the unit shell depends only on |u| because the absolute value is ultrametric. That is why the p-term looks like
   a pure Frobenius sum (COMPUTED, §2-§3).
5. **What abelianising loses.** For ζ, nothing. The unit shell |u| = 1 of Connes's integral, invisible to Div¹ with
   locally constant coefficients, carries m log p · f(0) = log(conductor) · f(0) for ramified χ of conductor p^m, the
   ε-factor term (COMPUTED, §3). Div¹ with L_χ gives RΓ = 0: right for k ≠ 0, blind to the conductor.
6. **Archimedean check: the recipe fails.** W_R has no Frobenius and no inertia, and |W_R^{ab}| = R_{>0} is not discrete.
   The whole archimedean term is the transverse weight e^{|x|/2}/sinh|x| plus a principal value at x = 0. That is
   Connes's scaling trace on L²(R), with no Weil-group content beyond the sign character (COMPUTED, §4).
7. **OPEN refinement.** FS Cor. II.2.4 gives Div¹ ≅ (BC(O(1)) ∖ {0}) / Q_p^×, a punctured Q_p-"line" modulo scaling,
   the shape of Connes's local space. Open (§6): does a Lefschetz-Verdier local term at 0 for u acting on BC(O(1))
   reproduce 1/|1−u|_p, including the conductor? We found no paper attempting it.

## 1. What "a trace on Div¹ with trivial coefficients" can mean

**Setup (PROVED, FS arXiv:2102.13459).** Work over Perf_k with k = F̄_p. Div¹ = Spd Q̆_p / φ^Z, where φ is a geometric
Frobenius (FS §I.2 and §IV.7; over Perf_{F_q} FS also write Div¹ = Spd E/φ^Z, §II.1.3). Div¹ → ∗ is proper and
cohomologically smooth (Prop. II.1.21). There is a map ψ: Div¹ ≅ [Spd C / W_E] → [∗/W_E], where C is the completed
algebraic closure (§IV.7). **Prop. IV.7.1:** ψ*: D_ét([∗/W_E], Λ) → D_ét(Div¹, Λ) is fully faithful for Λ killed by n
prime to p. **Prop. IV.7.3:** it is an equivalence on locally constant objects with perfect fibres. Sheaves
D_lc(Div¹, Λ) are therefore continuous W_E-representations on perfect Λ-complexes.

**(a) Cohomology and Lefschetz numbers.** By full faithfulness, RΓ(Div¹, ψ*V) = RHom(Λ, V) on [∗/W_E] = RΓ(W_E, V), the
continuous group cohomology (PROVED, from Prop. IV.7.1). For V = Q_ℓ trivial, apply Hochschild-Serre for
1 → I → W → Z → 1. The wild inertia is pro-p and invisible, and the tame quotient is Π_{ℓ'≠p} Z_{ℓ'}(1). So
H⁰(I, Q_ℓ) = Q_ℓ, H¹(I, Q_ℓ) = Hom(Z_ℓ(1), Q_ℓ) = Q_ℓ(−1), and H^j(I) = 0 for j ≥ 2. Geometric Frobenius acts on
Q_ℓ(−1) by p ≠ 1, so its invariants and coinvariants vanish. Hence (COMPUTED):

    RΓ(Div¹, Q_ℓ) = RΓ(Z, RΓ(I, Q_ℓ)) = Q_ℓ ⊕ Q_ℓ[−1].

This is the cohomology of the circle BZ. Any Frobenius element acts on group cohomology by an inner automorphism, hence
trivially (Brown, *Cohomology of Groups*, III.8.3). The absolute Frobenius of Div¹ also acts trivially, by topological
invariance of the étale site. **All Lefschetz numbers are 1 − 1 = 0** (COMPUTED; `checks.py` C1). This formulation
gives nothing.

**(a′) Frobenius on the geometric fibre.** Pull back to Spd Q̆_p = [Spd C/I]. Then RΓ(Spd Q̆_p, Q_ℓ) = RΓ(I, Q_ℓ) carries
φ, and tr(φ^k | RΓ(I, Q_ℓ)) = 1 − p^k (COMPUTED). Its generating function is

    Σ_{k≥1} log p (1 − p^k) p^{−ks} = −d/ds log[ ζ_p(s) / ζ_p(s−1) ]      (sympy-verified, C1),

which is not the p-term. The H¹(I) piece Q_ℓ(−1) contributes a spurious shifted factor. To recover W_p you must keep
only H⁰(I). That is Grothendieck's definition L(V, s) = det(1 − Frob p^{−s} | V^{I})^{−1}, a stalk trace, not an Euler
characteristic.

**(b) Grothendieck-Lefschetz with a correspondence.** Correspondences with locally constant kernels are Hecke-type,
through (Div¹)^I and Drinfeld's lemma (FS Cor. IV.7.2); with G trivial they reduce to W_E acting on itself, with one
fixed point (|Div¹| is a point) whose local term is the stalk trace (COMPUTED, as a reduction).

**(c) Regular representation of W pushed to W^{ab} ≅ Q_p^×.** Write W^{ab} = Z_p^× × p^Z. Use the measure normalised by
vol(Z_p^×) = log p, which pushes forward to Lebesgue measure on R under log|·|. The trace of the regular representation
of R on L²(R/(log p)Z) is, by Poisson summation,

    Σ_{n∈Z} f̂(2πn / log p) = log p Σ_{k∈Z} f(k log p)          (COMPUTED; numerically equal, C4).

This is the Guillemin-Sternberg trace of a circle of length log p. It produces log p and the sum over k, but with weight
1 instead of p^{−|k|/2}, and with a k = 0 term (for f = e^{−0.7x²}, p = 2: 2.1185 against W_p(f) = 0.9062). The missing
ingredient is the transverse weight (§2).

**(d) Categorical trace and the stack of L-parameters.** Take G = GL_1, so Bun_{GL_1} = ⊔_{d∈Z} [∗/Q_p^×] (FS §III) and
Loc = Hom(W^{ab}, G_m) × BG_m. The Frobenius-trace philosophy (Zhu arXiv:2008.02998; Hemo-Zhu) turns the trace of
Frobenius on Shv(Bun_{GL_1}) into, in each degree, Hochschild homology of C_c^∞(Q_p^×), i.e. the test functions h
(SPECULATIVE in this precise form). Weil's local distribution is one linear functional on that space; the categorical
trace does not select it. On the spectral side the L-factor is a function on Loc, identically 1 on ramified components,
where the conductor is locally constant (COMPUTED): the H⁰(I) recipe again, in families.

**Best formulation:** (c) with coefficients, restricted to the unramified line. That is, (a′) with H⁰(I) only, plus
the transverse weight from Connes's local space.

## 2. The computation in the best formulation

**Statement (COMPUTED; elementary, using only −L′/L).** Let V be a continuous W_{Q_p}-representation with local
L-factor L(V, s) = det(1 − Frob p^{−s} | V^I)^{−1}. Then −L′/L(V, s) = Σ_{k≥1} log p · tr(Frob^k | V^I) p^{−ks}
(C1). In Weil's formula the p-term for V is this series at s = ½ ± ix, paired with f. Positive k comes from V and
negative k comes from V^∨ through the functional equation:

    W_p(f; V) = log p Σ_{k≥1} p^{−k/2} [ tr(Frob^k | V^I) f(k log p) + tr(Frob^k | (V^∨)^I) f(−k log p) ].

For V = 1 this is W_p(f). In Div¹ language, V^I = H⁰(Spd Q̆_p, L_V), the "something" of the task. It is the
one-dimensional unramified line H⁰(I, Λ), with Frobenius acting by 1. It is a stalk at the unique point of |Div¹|, not
H⁰(W_{Q_p}, ·) and not a cohomology group of Div¹ with a Lefschetz trace.

**Where log p comes from (COMPUTED / PROVED).**
1. Analytically, log p = d/ds of p^{−s}. Equivalently it is the volume of Z_p^× in the Haar measure compatible with
   dx on R under log|·|, the normalisation in Connes math/9811068 Thm 4 and Weil 1952.
2. Geometrically, log p is the length of R/(log p)Z = R_{>0}/p^Z, the image of W_{Q_p}/I = Z under log|Art(·)|. It is
   also the target of log rad, where rad = log|[ϖ]|/log|p| : |Y_C| → (0,∞) and φ multiplies rad by p (FS §II.1,
   PROVED). |Div¹| itself is a point (FS introduction: Div¹ "is still just a point"), so the circle appears only on the
   curve X_C = Div¹ × Spa C, matching Connes-Consani's periodic orbit C^×/p^Z (arXiv:2606.06604).

**Where p^{−|k|/2} comes from (COMPUTED, C2).** Connes's local space is L²(Q_p, dx), with u ∈ Q_p^× acting unitarily by
ξ ↦ |u|^{−1/2} ξ(u^{−1}x). Its distributional trace, from the kernel |u|^{−1/2}δ(y − u^{−1}x), is the weight
|u|^{−1/2} / |1 − u^{−1}|_p. If |u| = p^{−k} with k ≠ 0, the ultrametric inequality gives |1 − u^{−1}| = max(1, |u|^{−1}).
So the weight is min(|u|^{1/2}, |u|^{−1/2}) = p^{−|k|/2} (checked for 0 < |k| ≤ 6 and p = 2, 3, 5). Two pieces combine:
- the half-density |u|^{−1/2}, which is the half Tate twist and needs a choice of √p in ℓ-adic terms;
- the transverse fixed-point factor 1/|1 − u^{−1}|, from the fixed point 0 of the additive line Q_p.

In the non-unitary normalisation the weights are 1 for k > 0 and p^{−k} for k < 0, the familiar asymmetric form
φ(p^k) + p^{−k}φ(p^{−k}). **Neither piece is produced by Div¹ with locally constant coefficients.** The half-twist is
put in by hand. The transverse factor is a fixed-point contribution on a space Div¹ does not contain unless it is
presented as (BC(O(1)) ∖ 0)/Q_p^× (§6).

**Why the p-term looks like a pure Frobenius trace (COMPUTED).** Off the unit shell, 1/|1−u|_p depends only on |u|, so
the transverse factor collapses to a function of the Frobenius degree k. Integration over the inertia coset Frob^k·I
then reduces to tr(Frob^k | V^I), because averaging over I projects onto V^I. This is special to the ultrametric
place. At ∞ the transverse factor is not a function of |u| (§4).

## 3. Relation to Connes's local trace; the ramified case

**Proposition (COMPUTED from Connes and Weil).** Let h(u) = χ(u) f(log|u|) with χ a character of Q_p^×. Let T_p(h) be
Connes's local term ∫'_{Q_p^×} h(u) |u|^{−1/2}/|1−u^{−1}| d*u, with vol(Z_p^×) = log p and Weil's finite part on the
unit shell. Then:

1. **k ≠ 0 shells.** The integrand factor is p^{−|k|/2} times χ(p^k) ∫_{Z_p^×} χ. This is log p · p^{−|k|/2} χ(p)^k if
   χ is unramified and 0 if χ is ramified (`checks.py` C3 confirms |avg χ| < 10^{−16} for primitive χ mod 3, 5, 7, 9, 25).
   Via Art: W^{ab} ≅ Q_p^×, χ(p)^k = tr(Frob^k | L_χ^I) and ∫_{Z_p^×}χ = dim L_χ^I. **So for k ≠ 0, Connes's trace is
   exactly the Div¹ stalk trace of §2 pushed through the abelianisation (COMPUTED).**
2. **k = 0 shell, ramified χ of conductor p^m.** Truncate at |1−u| ≥ p^{−N}. The divergent counterterm is proportional
   to χ(1) f(0), independent of χ, so the difference from the trivial character does not depend on the finite-part
   convention. Split Z_p^× into shells v(1−u) = n:
   - shells n ≤ m−2 integrate χ to 0;
   - shell n = m−1 gives −p^{m−1}·vol(1+p^mZ_p) = −1/(p−1);
   - shells n ≥ m give 1 each, as for the trivial character, whose shells contribute (p−2)/(p−1) at n = 0 and 1 for
     each n ≥ 1.

   Hence

       Pf_triv − Pf_χ = (p−2)/(p−1) + (m−1) + 1/(p−1) = m      (units of log p · f(0)).

   COMPUTED. Exact enumeration mod p^{m+4} gives 1.000000000000 for (p, m) = (3,1), (5,1), (7,1) and 2.000000000000
   for (3,2), (5,2) (C3). Weil's p-term for the trivial character has no f(0) term (PROVED: Weil 1952; Connes
   math/9811068 reproduces it). So the χ-twisted p-term is −m log p · f(0) = −log(cond χ_p) · f(0). Entering Weil's
   formula with a minus sign, this is the +log q term of the completed Dirichlet L-function. It agrees with the
   ε-factor: ε(s, χ, ψ) = ε(0, χ, ψ) p^{−ms} for unramified ψ (Tate's thesis, PROVED), so −d/ds log ε = m log p.

**Div¹ in the ramified case (COMPUTED).** Let L_χ be the rank-one local system on Div¹ attached to χ∘Art^{−1}. For χ
ramified, χ|_I has finite image through a quotient I/K. Then H^j(I, χ) = H^j(I/K, H^*(K, Q_ℓ) ⊗ χ). The finite quotient
kills the non-trivial character and acts trivially on H¹(K, Q_ℓ) = Q_ℓ(−1). So RΓ(I, L_χ) = 0 and RΓ(Div¹, L_χ) = 0.
The k ≠ 0 terms vanish correctly. **The conductor term is invisible**: it comes from the ramification
filtration, which in function-field geometry enters only through Swan terms (Grothendieck-Ogg-Shafarevich) and Laumon's
local ε-factors, never through inertia cohomology.

**Answer to Task 3.** Through W → Q_p^×, the Div¹ stalk trace equals Connes's trace on every shell |u| ≠ 1 and misses
the unit-shell finite part (0 if unramified, log(conductor)·f(0) if ramified). **For ζ they agree exactly; Div¹ adds
nothing.** For nonabelian V, W_{Q_p} sees tr(Frob^k | V^I) and Q_p^× cannot, but that is Weil 1972, and its Connes-type
counterpart is GL_n(Q_p) via Godement-Jacquet, not Div¹.

## 4. Archimedean analogue

FS do not define Div¹ for E = R; Scholze's twistor-P¹ draft proposes an analogue, which we did not verify. Run the
recipe on W_R = C^× ∪ jC^× instead. There is no Frobenius-inertia decomposition, and the image of log|Art| is all of R.
So no discrete sum over k can arise. Connes's weight on R^× with x = log|u| is
e^{x/2}/|1−e^x| for u > 0 and e^{x/2}/(1+e^x) for u < 0. These sum to e^{x/2}/sinh x for x > 0 (COMPUTED, C5 at
x = 0.3, 1.1, 2.5). The archimedean term is then

    W_∞(f) = −(log 4π + γ) f(0) − ∫₀^∞ (2f(x) − 2f(0)e^{−x/2}) e^{x/2}/(e^x − e^{−x}) dx
           = (1/2π) ∫ f̂(t) [Re ψ(¼ + it/2) − log π] dt,

which holds numerically to 15 digits (−2.76648717471213 both ways, f = e^{−0.7x²}; C5). The Weil-group input is only
the sign character of W_R^{ab} = R^×, which splits the weight into its u > 0 and u < 0 pieces. **Everything else is the
transverse factor 1/|1−u|_∞, which here depends on more than |u|.** So the recipe "trace of Frob^k on the inertia
invariants" fails at ∞ for two reasons: there are no Frobenius powers, and the transverse factor does not collapse.
So at p the transverse geometry is hidden only by the ultrametric inequality.

## 5. Literature check

- **Weil, "Sur les formules explicites de la théorie des nombres", Izv. 36 (1972).** Explicit formula for L-functions
  of finite-dimensional Weil-group representations, all local terms in one form (PROVED; abstract checked, full text
  not re-read). This is formulation (c) on W_{Q_p}.
- **Connes math/9811068; Meyer math/0311468.** Each local term is the distributional trace of scaling on functions on
  Q_v (PROVED, verified in our survey). Our §2-§3 computations are the shell decomposition of that trace.
- **Fargues-Scholze 2102.13459.** Div¹, π₁ = W_E, Prop. IV.7.1/IV.7.3 and Cor. II.2.4 (read here). A text search finds
  no L-function, explicit formula or Lefschetz number on Div¹.
- **Hansen-Kaletha-Weinstein 1709.06651.** Lefschetz-Verdier traces compute characters of G(E), not Frobenius sums.
- **Zhu 2008.02998, Hemo-Zhu, Zhu's categorical trace notes, "Special cycle on shtukas and categorical trace"
  2509.05526.** Categorical traces produce function spaces on Loc_G or global function-field cycles. None states local
  L-factors or explicit-formula terms as Lefschetz traces on Div¹ or Bun_G.
- **Deninger (math/0505354), Leichtnam math/0603576, Morishita 2508.15971.** The closest "transverse" literature.
  Leichtnam proves a Lefschetz formula "very similar to the explicit formula" on laminated spaces with **p-adic
  transversals**, the right shape for §6 (abstract only; we did not check for 1/|1−u|_p). Deninger's archimedean
  transverse factor |1 − e^{κt}|^{−1} matches §4.
- **Searches** for "explicit formula" with Fargues-Fontaine/Div¹, "local L-factor" with Lefschetz on Bun_G, and
  Gaitsgory-style trace of Frobenius for local L-factors found nothing stating the explicit formula as a trace on Div¹,
  on Bun_G, or on the stack of L-parameters (negative search result, not a proof of absence).

## 6. The open sub-problem

**Fact (PROVED, FS Cor. II.2.4, after Fargues [Far18, Prop. 2.12]).** (BC(O(1)) ∖ {0}) / Q_p^× ≅ Div¹, with
BC(O(1)) ≅ Spd F̄_p[[X^{1/p^∞}]], cohomologically smooth (Prop. II.2.2, II.2.5(iii)). The resulting Q_p^×-torsor
recovers the Artin map (FS, following Cor. II.2.4). So Div¹ is the quotient of a punctured Q_p-"line" by Q_p^× scaling,
the same shape as Connes's local picture of Q_p ∖ 0 and Q_p^×.

**Open problem (CONJECTURED as a question; we found no attempt).** For u ∈ Q_p^× acting on BC(O(1)) with isolated fixed
point 0, define a Lefschetz-Verdier or Fujiwara-Varshavsky local term at 0 for the constant sheaf, or for its
χ-twisted equivariant version. Two things must be checked:
1. Is it 1 for |u| < 1 and |u|^{−1} for |u| > 1? Contracting fixed points have naive local terms (Fujiwara's theorem);
   expanding ones need the dual correspondence. This would give Connes's 1/|1−u^{−1}|_p geometrically.
2. On |u| = 1, does a χ-twisted version produce the conductor m, presumably through the ramification of the Lubin-Tate
   tower BC(O(1)) ∖ 0 → Div¹?

A positive answer would make the p-term, including ramified ε-terms, a genuine fixed-point trace on a Div¹-related
diamond. That is more than W_{Q_p} representation theory.

**SPECULATIVE caution.** ℓ-adic local terms reach |u|^{±1} only through Tate twists (|u| is the cyclotomic character on
W^{ab}). If multiplication by p acts on H²_c(BC(O(1))) = Λ(−1) by p^{±1}, as a heuristic suggests, then
tr(u | RΓ_c) is the single character |u|^{±1}, which differs from 1/|1−u^{−1}|_p on one side; the boundary of the
open disc must contribute, and nobody has computed it. Until then: **Div¹ reproduces the k ≠ 0 part of W_p only as
W_{Q_p} representation theory; the transverse factor and the conductor term live only in Connes's L²(Q_p).**

Consequence for H1 (assessment §4, row 1): downgrade "the natural home of the p-term is a trace on Div¹". Div¹ houses
only the sum over Frobenius powers, the trivial part. The non-trivial part of every local term is the transverse factor,
which needs the additive line Q_p (or BC(O(1))) with its fixed point 0; at ∞ that factor is the whole of W_∞.
