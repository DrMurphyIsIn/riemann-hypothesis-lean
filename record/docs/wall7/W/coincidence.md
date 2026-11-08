# WALL-7 track W: near-coincidences. Where a LOWER bound on them already excludes off-line zeros, and why that instance does not transfer to ζ

2026-10-15. Track W of WALL-7 (lead: session e4, "Riemann researcher"). AI work by one agent, same-session, unreviewed
until bb's review. Not progress on RH. **conjecture1_proved = False.**

Labels: PROVED (argued here; elementary), COMPUTED (script path under `W/`), CITED-READ (I read the source text:
the arXiv PDF, extracted with pdftotext, or the page images), CITED-ABS (abstract, or a tool summary of a page I did
not read in full), FROM MEMORY, CONJECTURED, SPECULATIVE. Every number in a table carries one of these.

Inputs read: `wall7/PLAN.md`; `wall6/gates/gate0.md`, `wall5/gates/gate0.md`, `wall3/gates/gate0.md`;
`wall2/F1/effective.md` (all of it; (W) is quoted from it verbatim in §1); `wall6/Q3/moire.md` §§0, 2.5, 4;
`wall6/Q4/turing_moire.md` (story, §C, §D); `wall1/B/amplification.md` §3. Track T's `gaps.md` was polled during the
run; see §6 for what was and was not there at close.

## 0. Summary (one screen)

1. **The realised instance exists and is exactly one theorem: Conrey–Iwaniec 2002, Theorem 1.2 (CITED-READ).** If
   the zeros of ζ on the critical line have, up to every height T ≥ 2001, at least ≫ T(log T)^{4/5} nearest-neighbour
   spacings below (1/2)(1 − 1/√log γ) of ζ's mean spacing 2π/log γ (multiple zeros count as spacing 0, off-line
   zeros are allowed but not counted, no RH assumed), then L(1, χ_{−q}) ≫ (log q)^{−90} for every fundamental
   discriminant −q, with an effectively computable constant. That excludes SIEGEL zeros, the real exceptional zero
   near s = 1 that survives the classical zero-free region, of quality E ≫ (log q)^{91} (β = 1 − 1/(E log q)), for
   the degree-2 P\* objects ζ_K = ζ·L(s, χ_{−q}). It does not exclude a bounded-quality exceptional zero, and it says
   nothing about any other off-line zero of L(s, χ_{−q}): GRH for L(s, χ_{−q}) stays open. "Siegel zero" and
   "off-line zero of L(s, χ)" are kept apart throughout this memo.
2. **The hypothesis is beyond proved technology, and the authors say so.** The record is μ < 0.50895 (Inoue, April
   2026, under RH, infinitely often), after four decades at 0.515–0.518; Conrey–Iwaniec need a *count* ≫
   T(log T)^{4/5} below 1/2 − o(1), uniformly in T, and the best positive-proportion result is 0.6039 (RH). The
   best unconditional statement is 1 − 10^{−10^{13}}. Bondarenko–Heap (August 2026) prove the converse direction on
   RH: an infinite family of high-quality Siegel zeros forces μ < 0.4733. So the two halves of "near-coincidence ⇒
   no Siegel zero" are proved in complementary places and still do not meet; the count is what is missing. CI's
   hypothesis is implied by Montgomery's pair-correlation conjecture (CI p. 7), i.e. it is a GUE-type COUNTING
   conjecture, and the record misses it on both counts: fraction (0.50895 > 1/2 > the threshold) and density
   (infinitely often, against ≫ T(log T)^{4/5} for every T).
3. **Direction (§4, PROVED-structural).** Near-coincidences push the de Bruijn–Newman constant UP. A Lehmer pair
   gives Λ ≥ λ_k with λ_k ≈ −(γ_{k+1} − γ_k)²/2 < 0 (Csordas–Smith–Varga); the classic 7005 pair gives
   Λ ≥ −7.1·10⁻⁴ (COMPUTED); Rodgers–Tao's Λ ≥ 0 is itself *deduced from* a near-coincidence lower bound (a positive
   proportion of gaps ≤ 0.77·mean, CGGGH-B 1985). That is true of Rodgers–Tao's PROOF; Arda's kernel-checked Λ ≥ 0
   (registry node RH_dbn_newman, theorem `dbn_newman`) follows Dobner's route and uses no information about ζ's
   zeros, so the kernel node does not depend on CGGGH-B. An off-line pair gives Λ > 0. RH is Λ ≤ 0, and every upper bound
   on Λ comes from an absence-of-zeros input (de Bruijn, Polymath15, the QRH bridges). No unconditional
   near-coincidence statement about on-line zeros has ever produced an upper bound; the one near-coincidence
   statement with RH content, (W), is conditional on a hypothetical off-line zero and is the open half.
4. **Synthesis (§5).** Conrey–Iwaniec is "(W)-type lower bound ⇒ exclusion" for a different object, and its
   contrapositive runs in the Deuring–Heilbronn direction: an off-line (Siegel) zero forces FEWER near-coincidences
   (an upper bound, ≪ T(log T)^{4/5}, through lacunarity ⇒ near-periodicity of the root number). (W) needs the
   opposite coupling: one off-line zero forcing ≥ T^{θ\*+δ} near-coincidences of ζ with its own translate. No
   self-referential version exists, for four independent reasons: the mechanism needs lacunarity, which only a real
   zero near s = 1 of a real-character L-function supplies; the direction is wrong; CI trade two scales (the
   conductor q against the height T, window (10.4)) while ζ alone has one scale and no second conductor; and the only
   self-referential "statistics ⇒ on the line" theorems (pair correlation ⇒ 100% simple and on the line) are density
   statements. The implication is cross-object (ζ's ordinates ⇒ L(s, χ)'s real zero near 1), which is exactly why it
   is not a restatement of Weil's criterion. Wall-map entry (§5(d)): the arithmetic enters on the prime side of the
   degree-2 object (lacunarity of ζ_K's coefficients) and the conclusion is about L(s, χ), never about ζ's own zeros
   being on the line; W is not a crack in the wall but the escape the lead's symmetry framing locates. Bridge to R: a
   Siegel zero's signature in ζ is an ordinate anomaly (abnormal regularity), not a zero.
5. **Calibration (§6).** DH and EP5 have certified off-line zeros and GUE-like on-line spacings; their off-line pairs
   sit in HOLES (≈ 2.8 mean spacings), not in small gaps. GUE puts 11.3% of spacings below 1/2 (COMPUTED, Gaudin;
   T's independent table agrees to all digits). T's raw outputs (COMPUTED; T's memo `gaps.md` absent at close): ζ over
   100,000 zeros has 9.6% of gaps below 1/2, rising toward GUE with height; EP5 to 2000 has 21.4% of on-line gaps
   below 1/2 and 478 certified off-line pairs in the same range, none of them in a small gap. Small-gap existence,
   infinitely often or in positive proportion, is blind to RH; only the Siegel-zero coupling gives an exclusion.
6. **Kill tests KT56, KT57 (§7).** Verdict for the wall: **NO**. The instance is real, it is not about ζ's own
   off-line zeros, and its direction is the repulsion direction.

## 1. (W), quoted exactly

From `wall2/F1/effective.md` §2 (the lead's definition; reviewed by bb):

> **(W) The would-suffice statement.** *It would suffice to prove, for one hypothetical zero ρ0 and one admissible r,
> that κ(ρ0, r) > θ\*(β0 − r).* Explicitly, with Selberg: for some δ > 0 and a sequence T → ∞,
>
>   meas{τ ≤ T : max_{|s−ρ0|=r}|ζ(s+iτ) − ζ(s)| < min_{|s−ρ0|=r}|ζ(s)|} ≥ T^{1−(β0−r−1/2)/4+δ}.

and its transparent reading (same memo, §2, Remarks):

> **(W) says one off-line zero forces ≥ T^{θ\*+δ} off-line zeros near Re s = β0**, since by Lemma 1 the recurrence
> measure is a zero count. It is a conditional zero-density lower bound.

Three features matter below. (i) The hypothesis of (W) is an off-line zero of ζ; the conclusion is a LOWER bound on
near-coincidences (of ζ with its own vertical translate, equivalently of off-line zeros in a band). (ii) The
complementary half, the UPPER bound κ ≤ θ\* from Lemma 1 + density, is PROVED. (iii) "(W) for every admissible disc" is
RH (F1, bb). So any realised "lower bound on near-coincidences ⇒ exclusion" must be read against (i) and (ii): which
half does it supply, and in which direction does its coupling run.

## 2. Conrey–Iwaniec 2002: exact statements (CITED-READ: arXiv math/0111012, pp. 1–8 and §10, pp. 56–59)

**Source.** B. Conrey, H. Iwaniec, *Spacing of zeros of Hecke L-functions and the class number problem*, Acta Arith.
103 (2002) 259–312; arXiv:math/0111012 (1 Nov 2001), 60 pp. I read pages 1–8 (as page images) and §10 (pdftotext).

**Setting (p. 5).** K = Q(√−q), −q a fundamental discriminant, q > 4, χ(n) = (−q/n), h = π^{−1}√q L(1, χ) (1.3). For a
class group character ψ, L(s, ψ) = Σ_𝔞 ψ(𝔞)(N𝔞)^{−s} = Σ λ(n)n^{−s} (1.16), a Hecke L-function of degree 2 over Q,
conductor q, with
N(T, ψ) = (T/π) log(T√q/2π) − T/π + O(log qT) (1.18), so its zeros have average gap about π/log γ. For ψ = 1,
L(s, ψ) = ζ_K(s) = ζ(s)L(s, χ). Every such ζ_K satisfies P\* (WALL-6 Q1).

**The count (p. 6, (1.19)).** "Let ρ = 1/2 + iγ denote the zeros of L(s, ψ) on the critical line and ρ′ = 1/2 + iγ′
denote the nearest zero to ρ on the critical line (we assume that ρ′ ≠ ρ except when ρ is a multiple zero in which
case ρ′ = ρ). Note that we do not count zeros off the critical line, but we allow them to exist. For 0 < α ≤ 1 and
T ≥ 2 we put
D(α, T) = #{ρ; 2 ≤ γ ≤ T, |γ − γ′| ≤ π(1 − α)/log γ}."

**Theorem 1.1 (p. 6, verbatim).** "Let A ≥ 0 and log T ≥ (log q)^{A+6}. Suppose
D(α, T) ≥ cT log T/(α(log q)^A)   (1.20)
for some 0 < α ≤ 1, where c is a large absolute constant. Then
L(1, χ) ≥ (log T)^{−2}(log q)^{−2A−6}.   (1.21)"
"This result is a special case of Proposition 10.1. Taking A = 12 and log T = (log q)^{18} we get L(1, χ) ≥
(log q)^{−66}, provided D(α, T) ≥ α^{−1}cT(log T)^{1/3}."

So for a general class group character the gap threshold is (1 − α) times the ψ-average π/log γ ("subnormal" gaps
of L(s, ψ)), and the count must be a proportion ≥ c/(α(log q)^A) of all zeros, at heights log T ≥ (log q)^{A+6}.

**Theorem 1.2 (p. 6, verbatim; the ζ case).** "Let ρ = 1/2 + iγ be the zeros of ζ(s) on the critical line and
ρ′ = 1/2 + iγ′ be the nearest zero to ρ on the critical line (ρ′ = ρ if ρ is multiple). Suppose
#{ρ; 0 < γ ≤ T, |γ − γ′| ≤ (π/log γ)(1 − 1/√log γ)} ≫ T(log T)^{4/5}   (1.22)
for any T ≥ 2001. Then we have
L(1, χ) ≫ (log q)^{−90}   (1.23)
where the implied constant is effectively computable."
The same statement is Corollary 10.2 (p. 59), whose proof derives it from Proposition 10.1 with A = 14,
log T = (log q)^{20}, α = (log T)^{−1/2} = (log q)^{−10}, after thinning (1.22) to ≫ T(log T)^{−1/5} well-spaced
zeros (at most O(log t) zeros per unit interval). Their Remark (p. 59): "The normal average gap between consecutive
zeros ρ, ρ′ of ζ(s) is 2π(log γ)^{−1}. Hence the condition (10.14) refers to gaps slightly smaller than the half of the
average."

Read-off of the hypothesis, item by item:
- *Which zeros:* ζ's own, on the critical line, nearest neighbour on the line; multiple zeros count (|γ − γ′| = 0).
- *Which fraction λ:* (1/2)(1 − (log γ)^{−1/2}) of ζ's mean spacing 2π/log γ, i.e. λ → 1/2 from below. The
  threshold is exactly the ζ_K-mean spacing π/log γ (times 1 − α): "half" is not a free parameter but the mean
  spacing of the degree-2 object whose zeros are being regularised.
- *How many:* a count ≫ T(log T)^{4/5} up to T, for every T ≥ 2001, i.e. a proportion ≫ (log T)^{−1/5} of N(T).
  That is more than "infinitely often" (μ < 1/2 does not suffice) and less than a positive proportion.
- *Which L-functions in the conclusion:* L(s, χ_{−q}) for every fundamental −q, hence h(−q) ≫ √q (log q)^{−90}.
- *Effective:* yes, "effectively computable" (in terms of the implied constant in (1.22)). No RH assumed.

**What "excludes Siegel zeros" means here (PROVED, elementary, given a standard bound; the standard bound is FROM
MEMORY).** If L(β, χ) = 0 with 1 − 1/log q ≤ β < 1 then L(1, χ) = (1 − β)L′(σ\*, χ) for some σ\* ∈ (β, 1) and
L′(σ, χ) ≪ log² q there, so (1.23) gives 1 − β ≫ (log q)^{−92}. In Bondarenko–Heap's normalisation β = 1 −
1/(E log q) this excludes quality E ≫ (log q)^{91}. It does not exclude an exceptional zero of bounded quality, nor
any complex off-line zero of L(s, χ) or of ζ. "Siegel zeros excluded" below means this power-of-log statement. CI
themselves (p. 3) point to "quite precise relations between β and h" in Goldfeld–Schinzel and Goldfeld–Sarnak.
Terminology, fixed here (bb's point): a *Siegel zero* is the real exceptional zero of L(s, χ) that survives the
classical zero-free region (1.7)–(1.8), real and simple, β > 1 − c/log q; an *off-line zero of L(s, χ)* is any
violation of GRH for L(s, χ). CI's conclusion concerns only the former.

**Corollary 1.3 (p. 7, verbatim).** "Suppose there are points 2 ≤ t_1 < … < t_R ≤ T with t_{r+1} − t_r ≥ 1 such that
|L′(1/2 + it_r, ψ)| ≤ (log q)^{7/2} for r = 1, …, R, where R ≫ T = exp((log q)^6). Then L(1, χ) ≫ (log q)^{−18}."
"Considerations of Random Matrix Theory (see [Hu]) suggest that the hypothesis above is likely to be achieved."

**Proposition 10.1 (p. 58, verbatim).** "Let A ≥ 0 and log T ≥ (log q)^{A+6}. Suppose there is a set of points
S(T) = {s_r = 1/2 + it_r; 2 ≤ t_1 < … < t_R ≤ T, t_{r+1} − t_r ≥ 1} and a set of companions S′(T) = {s′_r = 1/2 +
it′_r} such that |t_r − t′_r| ≤ π(1 − α)/log t_r with 0 < α ≤ 1 (10.10), |(L(s_r) − L(s′_r))/(s_r − s′_r)| ≤
(log q)^{7/2} (10.11). Suppose R = |S(T)| ≥ cT/(α(log q)^A) (10.12), c a large absolute constant, effectively
computable. Then L(1, χ) ≥ (log T)^{−2}(log q)^{−2A−6} (10.13)." The points need not be zeros: s and s′ on a common
level curve of L (10.1) suffice. The window of heights in which the mechanism works is (10.4):
(log q)^{A+6} ≤ log T ≤ L(1, χ)^{−1/2}(log q)^{−A−3}, non-empty only if L(1, χ) ≤ (log q)^{−4A−18} (10.6).

**The mechanism, in one paragraph (CITED-READ pp. 3–4, 7–8, 49–50, 56–57; the chain is theirs, the wording mine).**
Landau's product Lan(s, f) = L(s, f)L(s, f ⊗ χ) has prime coefficients λ_f(p)(1 + χ(p)); "assuming the class number h
is small (or equivalently that L(s, χ) has an exceptional zero) we find that χ(p) = −1 and a_f(p) = 0 quite often if
p ≪ √q. In other words χ(m) pretends to be the Möbius function μ(m) on squarefree numbers … Lan(s, f) behaves like a
constant (no matter what s and f are!)" (p. 4). For the Hecke L-function the same lacunarity of λ(n) = Σ_{N𝔞=n} ψ(𝔞)
(1.17) appears "if the class number is assumed to be relatively small" (p. 5). A near-constant function with the
functional equation of conductor Q = √q/2π has its zeros where the root number X(1/2 + it) = Q^{−2it}Γ(1/2 −
it)/Γ(1/2 + it) = (e/(tQ))^{2it}{1 + ε(t)} (7.26) is near −1, i.e. near an arithmetic progression of step
π/log(tQ): "Our general result in Proposition 10.1 would also imply approximate periodicity in the distribution of
most of the zeros of ζ(s) (which is inherited from oscillation of the root number (7.26)), if we have assumed that the
class number was small. This clearly violates the distribution law of zeros according to the PCC" (p. 8). Lemma
7.5/Corollary 7.6 turn this into |x(s)| ≥ 2α log tQ for pairs closer than π(1 − α)/log tQ, and the principal estimate
(9.12) bounds Σ_s sin((t − t′) log t)/((t − t′) log t) ≪ (T/log T)(log q)^6 + T log T·L(1, χ)^{1/2}(log q)^3 (as (10.3);
Stopple's restatement (4) for ζ·L(s, χ_{−D})). Since each small gap contributes ≥ α to the left side (10.8), the number
of small gaps is ≪ α^{−1}T(log q)^{−A} when L(1, χ) ≤ (log q)^{−4A−18} (10.9). **The direction of the proved
implication is: Siegel zero ⇒ UPPER bound on near-coincidences.** The theorem is its contrapositive.

**Their own assessment of the frontier (p. 7, verbatim).** "Let us assume the Riemann hypothesis for ζ(s). First H.L.
Montgomery [M] showed that |γ − γ′| < 2πθ/log γ (1.24) infinitely often with θ = 0.68. This was subsequently lowered
to θ = 0.5179 by Montgomery and Odlyzko [MO], to θ = 0.5171 by Conrey, Ghosh and Gonek [CGG], and to θ = 0.5169 by
Conrey and Iwaniec (work in progress). We doubt that the current technology is capable to reduce (1.24) down to
θ = 1/2. Nevertheless it is an attractive and realistic proposition to get (1.24) with any θ > 1/2." And: "The well
justified Pair Correlation Conjecture (PCC) of H. Montgomery [M] does imply (1.24) with any θ > 0 for a positive
density of zeros." On charging RH (p. 7): "Although Theorem 1.2 does not require the Riemann hypothesis, we can
imagine that someone shows the condition (1.22) using the Riemann hypothesis. In this scenario one still cannot
conclude unconditional, effective bound (1.23)." Precursors they name (p. 8): Montgomery–Weinberger (zeros of fixed
real L-functions near 1/2, class numbers 1, 2), Jutila (zeros of L(s, χ) mod k ≤ X "tend to form an arithmetic
progression if the class number of K is relatively small"), and Heath-Brown's unpublished 1996 Seattle lecture "Small
Class Number and the Pair Correlation of Zeros", which "requires L(1, χ) ≪ q^{−δ} for some constant δ > 1/4". The
0.5169 "work in progress" was not located in any later publication (searched; CITED-ABS negative).

**Stopple's exposition (arXiv:1307.0867, CITED-READ).** Restates Proposition 9.2 for ζ(s)L(s, χ_{−D}) with S a set of
zeros of ζ spaced by ≥ 1 ("the left side depends only on the zeros of ζ(s), while the right side depends only on the
discriminant −D!"), derives ♯R(T) ≪ T(log T)^{4/5} for T in the window (7), which is non-empty only when h(−D) <
D^{1/2}/(log D)^{74} (his (9)), and notes the Deuring–Heilbronn reading: a Landau–Siegel zero "would influence the
spacing of the zero of ζ(s), tending to make them nearly periodic (over a certain range)". His numerics: among the
first 10⁷ zeros (height 4.992·10⁶) the proportion satisfying the CI condition (10) rises from 0.02375 (T = 5·10⁵) to
0.02998 (T = 4.992·10⁶), against his GUE figure 0.112 (the Wigner-surmise mass below 1/2). Caveat (COMPUTED, §6): at
those heights the CI threshold is 0.37 of the mean, where Gaudin gives 0.051, not 0.112; the deficit to 0.030 is the
finite-height rigidity Q3 already saw (ζ more rigid than GUE at low height).

**Related realised instances (same output, different near-coincidence input).**
- Farmer–Ki, arXiv:1002.1616 (CITED-ABS): "if the derivative of the Riemann zeta function has sufficiently many zeros
  close to the critical line, then the zeta function has many closely spaced zeros. This gives a condition on the
  zeros of the derivative of the zeta function which implies a lower bound of the class numbers of imaginary quadratic
  fields." Input: zeros of ζ′ near the line; output: via CI.
- Bondarenko–Heap, arXiv:2608.07399 (7 Aug 2026, CITED-READ pp. 1–4): the converse direction. "Theorem 1. Assume RH
  and that there exists an exceptional sequence of Siegel zeros with E = inf_j E_j sufficiently large. Then
  μ < 0.4733." Their restatement of CI: "the existence of a Siegel zero implies that the number of zeta zeros up to
  height T whose normalised gaps are less than 1/2 − ε is ≪ T(log T)^{4/5}. That is, almost no zeros are within < 1/2
  of each other provided the existence of a Siegel zero." Their Corollary 2 refutes, under RH + such a sequence, any
  asymptotic distribution (γ_{n+1} − γ_n)/(2π/log γ_n) ∈ (1/2)Z_{≥1} + o(1) (the strong Alternative Hypothesis). They
  stress: "this is not in contradiction with the results of Heath-Brown or Conrey–Iwaniec as we are not establishing
  a quantitative proportionality result", and "in order to establish proportionality results, one must input higher
  moments … Of course, in this setting Siegel zeros become a genuine barrier by Conrey–Iwaniec's result." Method:
  Montgomery–Odlyzko with the exceptional character as resonator and long Dirichlet polynomials (length T^{17/14−ε}
  via the Chen–Gupta–Li zero-density estimate; T^{5/4} under the Density Hypothesis would give only ≈ 0.467).

## 3. The small-gap frontier for ζ

Normalisation throughout: μ = liminf (γ_{n+1} − γ_n)/(2π/log γ_n) over the non-decreasing sequence of ordinates
(multiplicity counted: a multiple zero is a spacing 0); μ_D = inf{λ : liminf_T D(λ, T) > 0} with D(λ, T) the
proportion of consecutive spacings ≤ 2πλ/log T (positive-proportion version); μ_d, μ_{D_d} the same for DISTINCT
zeros (genuine gaps). Definitions as in Bui–Goldston–Milinovich–Montgomery (BGMM) §1 (CITED-READ). N(x, T) =
#{0 < γ, γ′ ≤ T : 0 < γ′ − γ ≤ 2πx/log T} is Montgomery's pair count (not necessarily consecutive).

| result | λ | type | conditional on | source | label |
|---|---|---|---|---|---|
| Selberg (unpublished), Fujii 1975, Heath-Brown (Titchmarsh §9.26) | μ_D ≤ 1 − δ, δ > 0 | positive proportion | none | BGMM §1; STTB §1 | CITED-READ |
| Simonič–Trudgian–Turnage-Butterbaugh 2020, Thm 1 | μ_0 < 1 − 2c_0c_1/(1 − 2c_1), c_0 = πe^{4.3}/exp(exp(30.76)) (≈ 1 − 10^{−10^{13}}) | positive proportion, explicit | none | arXiv:2010.10675 | CITED-READ |
| Montgomery 1973 | μ ≤ 0.68 | i.o. | RH | Inoue §1; BGMM §1 | CITED-READ (second-hand) |
| Montgomery–Odlyzko 1981 | μ < 0.5179 (and λ > 1.9799) | i.o. | RH | Inoue §1; CI p. 7 | CITED-READ (second-hand) |
| Conrey–Ghosh–Gonek 1984 (Bull. LMS 16) | μ < 0.5172 (CI quote 0.5171) | i.o. | RH | Inoue §1; BMN §1; CI p. 7 | CITED-READ (second-hand) |
| Conrey–Ghosh–Goldston–Gonek–Heath-Brown 1985 | μ_D ≤ 0.77 | positive proportion | RH | BGMM §1; Rodgers–Tao §9 | CITED-READ (second-hand) |
| Soundararajan 1996 | μ_D ≤ 0.6876 | positive proportion | RH | BGMM §1 | CITED-READ (second-hand) |
| Conrey–Iwaniec "work in progress" 2001 | θ = 0.5169 | i.o. | RH | CI p. 7 | CITED-READ; never located as a paper |
| Bui–Milinovich–Ng 2010 | μ < 0.5155 (λ > 2.69) | i.o. | RH | arXiv:0910.2052 abstract + §1 | CITED-READ |
| Feng–Wu 2012 (JNT 132) | μ < 0.5154 (abstract) = 0.515398 (as cited by Inoue) | i.o. | RH | arXiv:1003.0752 abstract; Inoue §1 | CITED-ABS / CITED-READ |
| Wu 2014 (PAMS 142) | μ_D ≤ 0.6653 (STTB print 0.6553; BGMM print 0.6653) | positive proportion | RH | BGMM §1; STTB §1 | CITED-READ (second-hand; two sources disagree in the third digit) |
| Preobrazhenskiĭ 2016 | μ < 0.515396 | i.o. | RH | arXiv:1505.05350 abstract | CITED-ABS |
| Goldston–Turnage-Butterbaugh 2019 | 0.50412 claimed | i.o. | RH | arXiv:1904.06001 | retracted by the authors' arXiv comment (the generalisation of Wu's weights holds only for symmetric functions) |
| Chirre–Gonçalves–de Laat 2020, Thm 4 | N(0.6039, T) ≫ N(T); N(0.5769, T) ≫ N(T) under GRH | pairs, positive proportion | RH + "(2)" N\*(T) ∼ N(T) (essentially all zeros simple); GRH + (2) | arXiv:1810.08843 §2 | CITED-READ |
| Bui–Goldston–Milinovich–Montgomery 2022, Thm 1 | μ_D ≤ 0.6039 | positive proportion | RH | arXiv:2208.02359 §1 | CITED-READ |
| BGMM 2022, Thm 2 | μ_d ≤ 0.991 (DISTINCT zeros) | i.o. (≫_ε T^{1−ε} per [T, 2T]) | RH | arXiv:2208.02359 §1 | CITED-READ |
| Inoue–Kobayashi–Toma 2025 (arXiv:2510.14309), as cited by Inoue | 0.508 = the limit of the Montgomery–Odlyzko method, on Inoue's statement | method ceiling | RH | Inoue §1 | CITED-SECOND (through Inoue only; the IKT abstract concerns extreme values of S(t) and r-gaps) |
| **Inoue 2026 (arXiv:2604.05733, 7 Apr 2026), Thm 1** | **μ < 0.50895** | i.o. | RH | §1 | CITED-READ |
| Bondarenko–Heap 2026 (arXiv:2608.07399), Thm 1 | μ < 0.4733 | i.o. | RH + an exceptional sequence of Siegel zeros with inf E_j large | §1 | CITED-READ |
| Montgomery's PCC / GUE | μ = 0; any θ > 0 for a positive density | conjecture | — | CI p. 7; BMN §1 ("Clearly, Montgomery's conjecture implies that μ = 0") | CITED-READ |
| **Conrey–Iwaniec need** | **count ≫ T(log T)^{4/5} below (1/2)(1 − 1/√log γ), all T ≥ 2001** | proportion ≫ (log T)^{−1/5}, with multiplicity | none | Thm 1.2 | CITED-READ |

**The distance, stated precisely.** The record misses CI's hypothesis on both counts, fraction and density, and
every entry below 1 − 10^{−10^{13}} is conditional on RH; the layers are kept separate in the table's "conditional on"
and "type" columns.
- *Threshold:* the record μ < 0.50895 sits 0.00895 above 1/2, and 1/2 − (log T)^{−1/2}/2 is below 1/2 at every
  finite height (0.4049 at T = 10^{12}; 0.4671 at T = 10^{100}; COMPUTED, `out/gue_thresholds.txt`).
- *Count:* every result below 0.6039 is "infinitely often", and CI need ≫ T(log T)^{4/5} per height. The best
  positive-proportion threshold is 0.6039 (BGMM, RH), 0.10 above 1/2. For DISTINCT zeros nothing below 0.991 is
  known (BGMM Thm 2): all small spacings proved so far might come from multiple zeros. For CI's purpose that is
  harmless (multiple zeros count), for Lehmer pairs it is not (§4).
- *Conditionality:* everything below 1 − 10^{−10^{13}} assumes RH, and CI note that an RH-conditional (1.22) gives
  only an RH-conditional (1.23).
- *Has anyone tried to close it:* CI's own 0.5169 (never published); Inoue states that the Montgomery–Odlyzko method
  has a ceiling 0.508, citing Inoue–Kobayashi–Toma (CITED-SECOND: through Inoue §1 only; the IKT abstract concerns
  extreme values of S(t) and r-gaps), so on his account weight optimisation cannot reach 1/2; Inoue's
  resonance-correlation method breaks 0.515 and he calls breaking 0.508 "an interesting open question … possibly
  combined with further assumptions such as the Generalized Riemann Hypothesis"; Bondarenko–Heap show that Siegel
  zeros are not a barrier to μ < 1/2 itself but "become a genuine barrier by Conrey–Iwaniec's result" for
  proportionality statements; Goldston–Turnage-Butterbaugh's 0.50412 was retracted by the authors' arXiv comment.
  For the Hecke L-functions of
  Theorem 1.1 (general ψ) no small-gap result of Montgomery–Odlyzko type was located at all (CITED-ABS negative).
- *The structural reading of "1/2".* Inoue §1: "the importance of the 0.5 barrier, which is deeply related to the
  Alternative Hypothesis and the Siegel zero problem. This connection was initially suggested by Heath-Brown
  (unpublished work) and Conrey [Notices AMS 2003], and was rigorously proved by Conrey and Iwaniec." The
  Alternative Hypothesis (normalised gaps in (1/2)Z + o(1)) is consistent with every proved correlation statement
  (Lagarias–Rodgers arXiv:1905.12123, CITED-ABS: an explicit point process in (1/2)Z "mimic[s] all statistics which
  are currently known about zeros of the zeta function"). So "many gaps below 1/2" is exactly the statement that no
  pair-correlation or higher-correlation input can give. (W)'s lower bound and CI's hypothesis are both lower bounds
  that correlation averages cannot supply; this is KT19/KT48 in a new costume.

## 4. The de Bruijn–Newman side: near-coincidences push Λ UP

**Setting (Rodgers–Tao §1, CITED-READ).** H_0(z) = (1/8)ξ(1/2 + iz/2), H_t(z) = ∫_0^∞ e^{tu²}Φ(u)cos(zu) du, the
backward heat flow ∂_t H_t = −∂_zz H_t. Newman: there is Λ ≤ 1/2 with H_t having only real zeros iff t ≥ Λ. RH ⇔
Λ ≤ 0. Zeros x_j of H_0 are x_j = 2γ_j. For Λ < t ≤ 0 the zeros are real, simple, and move by
∂_t x_k = 2 Σ_{j≠k} 1/(x_k − x_j) (CSV; RT (5)): in forward time they repel, in backward time they attract, and the
closest pairs collide and leave the real axis first.

**Csordas–Smith–Varga 1994 (Constr. Approx. 10, 107–129), as stated in Newman–Wu arXiv:1901.06596 Theorem 12
(CITED-READ there; the original not read).** With g_k = Σ_{j≠k,k+1}[(x_k − x_j)^{−2} + (x_{k+1} − x_j)^{−2}],
Λ ≥ λ_k := ((1 − (5/4)(x_{k+1} − x_k)² g_k)^{4/5} − 1)/(8 g_k) for every k; (x_k, x_{k+1}) is a *Lehmer pair* when
(x_{k+1} − x_k)² g_k < 4/5. Since (1 − y)^{4/5} < 1, λ_k < 0: **a Lehmer pair gives a negative LOWER bound on Λ**, and
for a pair of high quality (Δ_k g_k → 0), λ_k = −Δ_k/8 + O(Δ_k² g_k) = −(γ_{k+1} − γ_k)²/2 + … (PROVED, elementary
expansion). So the closer the pair, the closer to 0 the bound, from below.

**Check on the classic pair (COMPUTED, `W/w_lehmer_csv.py` → `out/lehmer_7005.txt`; zeros via python-flint
acb.zeta_zeros, 14000 zeros, FLINT balls not independently certified; tail of g_k beyond the window < 2·10⁻⁴).**
Zeros #6709, #6710 at γ = 7005.062866, 7005.100565 (the pair Q4 certified at mesh 1/40): gap 0.037698 = 0.0421 mean
spacings; g_k = 1.2195; Δ_k g_k = 6.93·10⁻³ < 4/5; λ_k = −7.112·10⁻⁴ (first-order −7.106·10⁻⁴). So this pair gives
Λ ≥ −7.1·10⁻⁴, in the direction and of the size the formula predicts.

**The chain of lower bounds (Rodgers–Tao Table 1, CITED-READ).** Newman 1976 −∞; Csordas–Norfolk–Varga 1988 −50;
te Riele 1991 −5; Norfolk–Ruttan–Varga 1992 −0.385; Csordas–Ruttan–Varga 1991 −0.0991; Csordas–Smith–Varga 1994
−4.379·10⁻⁶; Csordas–Odlyzko–Smith–Varga 1993 −5.895·10⁻⁹; Odlyzko 2000 −2.63·10⁻⁹; Saouter–Gourdon–Demichel 2011
−1.15·10⁻¹¹ (Math. Comp. 80 (2011) 2281–2287: Λ > −1.14541·10⁻¹¹, CITED-ABS); "the final four results use the method
of Csordas, Smith, and Varga", i.e. Lehmer pairs of increasing quality. Then **Rodgers–Tao 2020 (Forum Math. Pi):
Λ ≥ 0.**

**How Λ ≥ 0 is proved (Rodgers–Tao §1 and §9, CITED-READ).** Assume Λ < 0 (so RH holds and RH-conditional results
may be used). "In principle, one could settle Newman's conjecture by producing an infinite sequence of Lehmer pairs of
arbitrarily high quality. As suggested in [Odlyzko 2000], we were able to achieve this under the Gaussian Unitary
Ensemble (GUE) hypothesis … However, without the GUE hypothesis, the known upper bounds on narrow gaps between zeroes
(e.g. [CGG 1984]) do not appear to be sufficient to make this strategy work, even if one assumes the Riemann
Hypothesis." Instead they prove relaxation to local equilibrium: Λ < 0 forces x_{j+1}(0) − x_j(0) = (4π + o(1))/log T
for a fraction 1 − o(1) of j ∈ [T log T, 2T log T] (their (93)), i.e. the zeros of ζ locally in arithmetic
progression. §9: "this contradicts perhaps most strikingly results of Montgomery … Conrey, et. al. prove as their main
result of [CGGGH-B 1985] … that for any λ > .77 there exists a constant c(λ) > 0 such that at least a proportion c(λ)
of j ≤ T log T satisfy x_{j+1}(0) − x_j(0) ≤ λ·4π/log T. This contradicts (93) and therefore the assumption that
Λ < 0." **So Rodgers–Tao's PROOF of Λ ≥ 0 is literally "a near-coincidence LOWER bound (positive proportion of gaps
≤ 0.77·mean) ⇒ Λ ≥ 0".** The input is the same kind of statement as CI's hypothesis, at a much weaker threshold (0.77
instead of 1/2, positive proportion instead of a (log T)^{−1/5} proportion), and the output is the Λ ≥ 0 direction.
This describes Rodgers–Tao's proof only: Arda's kernel-checked Λ ≥ 0 (registry node RH_dbn_newman) follows Dobner's
route and uses no information about ζ's zeros, so it does not depend on CGGGH-B (next paragraph).

**Dobner (arXiv:2005.05142, CITED-ABS) and the project's kernel-checked node.** Dobner proves Λ_F ≥ 0 for the extended
Selberg class by a route that "does not require any information about the zeros of the zeta function": for every
t < 0 a Dirichlet series ζ_t(s) = Σ exp((t/4)log² n) n^{−s} approximates ξ_t and supplies zeros off the line. The
project's `dbn_newman : ∀ t < 0, ∃ z, DBN.H t z = 0 ∧ z.im ≠ 0` (DBNSaddle, Dobner's route, PR #679 merged, Comparator
PASS, operator read-back; per the project's memory index, not re-verified here) is KERNEL (governed). With the de
Bruijn node (Λ ≤ 1/2), the QRH bridge (Λ ≤ 9/32) and the Liu-based bound (Λ ≤ 0.2811857, #692/#697/#698) the
kernel-checked picture is 0 ≤ Λ ≤ 0.2811857. Literature upper bounds: de Bruijn 1950 Λ ≤ 1/2; Ki–Kim–Lee 2009
Λ < 1/2 (both CITED-READ via RT §1); Polymath15 2019 Λ ≤ 0.22 (RT, "added in press"); Platt–Trudgian 2021 Λ ≤ 0.2
(FROM MEMORY, Bull. LMS 53); an unreviewed 2026 computer-assisted claim is relegated to the footnote at the end of
this section and enters no statement here. **Every one of these is an absence-of-zeros input**: growth and Hadamard structure
(de Bruijn, Hadamard-factorisation node), zero-free regions (QRH bridges), or RH verified to a height plus a barrier
(Polymath15 and its refinements). None uses a near-coincidence.

**The direction asymmetry of (W), stated (PROVED-structural; each step elementary given the cited theorems).**
1. A near-coincidence of two on-line zeros at time 0 (Lehmer pair) gives Λ ≥ λ_k with λ_k ↑ 0 as the pair tightens.
   Lower bound.
2. A positive proportion of gaps ≤ 0.77·mean gives Λ ≥ 0 (RT). Lower bound.
3. An off-line pair at time 0 gives Λ > 0 (by definition of Λ). Lower bound.
4. RH is Λ ≤ 0, an UPPER bound, and all known upper bounds come from absence-of-zeros inputs.
So near-coincidences of ACTUAL on-line zeros and off-line zeros push Λ the SAME way; they are consistent with each
other, and both are consistent with Λ ≥ 0, which is proved. The precise statement: every unconditional
near-coincidence statement about on-line zeros (a Lehmer pair, μ < c, μ_D < c) yields a lower bound on Λ and nothing
else. The one near-coincidence lower bound with RH content is (W) itself, which is CONDITIONAL on a hypothetical
off-line zero (Λ > 0 as its hypothesis) and gets its RH force from contradicting the density theorems, not from the
flow. So a mechanism fed by an unconditional near-coincidence statement can at best re-prove Λ ≥ 0, and a mechanism
fed by a conditional (W)-type statement is KT19's. This is KT57 (§7), reduced to one line there.

Two side remarks. (i) The Lehmer-pair route needs the pair to be SIMPLE and on the line; the i.o. small-spacing
records (Inoue 0.50895) do not exclude that the detected spacings are multiple zeros (BGMM Thm 2: for distinct zeros
only 0.991 is known), which is one more reason RT bypass the pair route. (ii) For a fake with off-line zeros the
Λ-statements are vacuous: Dobner's Λ_F applies to the extended Selberg class, DH ∈ S^♯ (WALL-7 R brief), DH has
certified off-line zeros, so Λ_DH > 0 and every Lehmer-pair bound Λ_DH ≥ λ_k is true and empty.

Footnote (unreviewed; enters no statement of this memo): a computer-assisted claim Λ ≤ 0.1787854 (J. Gomila, August
2026, GitHub repository, "awaiting journal review", CITED-ABS) exists.

## 5. Synthesis for the wall

### (a) Is "(W)-type lower bound ⇒ off-line exclusion" realised anywhere? Yes, once, for a different object.

Conrey–Iwaniec Theorem 1.2 has hypothesis "many near-coincidences of ζ's on-line zeros" and conclusion "no Siegel
zeros of quality ≫ (log q)^{91} for L(s, χ_{−q})": the real exceptional zero near s = 1 of the degree-2 P\* object
ζ_K = ζ·L(s, χ_{−q}) is pushed away from 1 by a power of log q. No other off-line zero of L(s, χ_{−q}) is touched (GRH
for L(s, χ_{−q}) stays open). The exact quantifier of the hypothesis, verbatim (1.22): "#{ρ; 0 < γ ≤ T, |γ − γ′| ≤
(π/log γ)(1 − 1/√log γ)} ≫ T(log T)^{4/5} for any T ≥ 2001", a counting statement with multiplicity, uniform in T,
implied by Montgomery's pair-correlation conjecture (CI p. 7) and hence a GUE-type conjecture; neither "infinitely
often" nor "a positive proportion" is the same statement (the first is weaker, the second stronger). The gap to proved
technology is §3: threshold 0.50895 vs 1/2 − o(1), infinitely often vs a count ≫ T(log T)^{4/5}, RH-conditional vs
unconditional; the record misses on both fraction and density. The implication is CROSS-OBJECT: hypothesis in ζ's
ordinates, conclusion in L(s, χ_{−q})'s real zero near 1. That is exactly why it is not a restatement of Weil's
criterion, which is self-referential (ζ's explicit formula against ζ's own zeros), and why it has content at all.

But the structural reading is what matters for the wall. Write X = "ζ has few near-coincidences" (count ≪
T(log T)^{4/5} below 1/2 − ε). CI prove "Siegel zero ⇒ X"; the exclusion would follow from "not X", which is not
proved. (W) is the mirror image: write Y = "ζ has ≥ T^{θ\*+δ} recurrences near ρ0" (equivalently ≥ T^{θ\*+δ} band
zeros, F1 Lemma 1); "not Y" IS proved (Lemma 1 + density), and "ρ0 ⇒ Y" is what is missing.

| | hypothesis-side implication "off-line zero ⇒ …" | statement to contradict it with | status |
|---|---|---|---|
| Conrey–Iwaniec | ⇒ FEW near-coincidences (X): PROVED (Prop. 10.1) | many near-coincidences (not X) | OPEN: the small-gap count |
| (W) | ⇒ MANY near-coincidences (Y): OPEN | few near-coincidences (not Y) | PROVED: density theorems |

The two halves are proved in complementary places, and the proved half of each is useless to the other: CI's
"Siegel zero ⇒ few" is the repulsion direction (Deuring–Heilbronn, amplification.md §3, now in the t-aspect: the
regularity persists to heights log T ≤ L(1, χ)^{−1/2}(log q)^{−A−3}, (10.4)), while (W) needs attraction. Nothing
transfers.

### (b) Is there a self-referential version (near-coincidences of ζ's zeros excluding ζ's own off-line zeros)? NO.

None is known (searched; CITED-ABS negative), and four independent reasons say why none of the known tools can give
one: the three below, and the two-scale structure of Conrey–Iwaniec set out at the end of (c).

1. **The mechanism needs lacunarity, and only a Siegel zero supplies it.** CI's chain starts from "L(β, χ) = 0 with β
   near 1 ⇒ χ(p) = −1 for most p ≪ √q ⇒ λ(n) lacunary ⇒ L(s, ψ) nearly constant ⇒ zeros near the root number's
   progression". The first arrow is the Deuring–Heilbronn phenomenon in the conductor aspect, whose strength is
   log(1/λ_1) with 1 − β = λ_1/log q: it needs λ_1 → 0 and gives nothing for a zero at bounded distance from 1
   (amplification.md §3). A complex zero ρ0 = β0 + iγ0 of ζ with 1/2 < β0 < 1 enters the primes through the explicit
   formula as one term x^{ρ0}/ρ0 in ψ(x), of relative size x^{β0−1}: a small oscillation, not a sign bias of any
   Dirichlet coefficient. F1 Prop. A says the same prime by prime: the zero is not attributable to any finite set of
   primes nor to any tail. There is no "ζ behaves like a constant" step to start from.
2. **The direction is wrong either way.** If an off-line zero of ζ did regularise its neighbours (the only direction
   any known mechanism runs), the consequence would be "few near-coincidences", which contradicts nothing proved; the
   statements that would contradict it are exactly the unproved small-gap counts of §3. If instead it produced many
   near-coincidences (the (W) direction), the only proved thing that follows is Λ ≥ 0 (§4), which is already known
   and is not RH.
3. **The self-referential "statistics ⇒ on the line" theorems are density statements.** Goldston–Lee–Schettler–
   Suriajaya (arXiv:2507.06823, July 2025, CITED-ABS): assuming Montgomery's pair correlation conjecture (counting
   all zeros by ordinate, without RH), "asymptotically 100% of the zeros of ζ(s) are simple and on the critical
   line"; the same under their AH-Pairs + AH-Weak Density. Baluyot–Goldston–Suriajaya–Turnage-Butterbaugh
   (arXiv:2508.10857, CITED-ABS) likewise constrain densities. "100%" is N(σ, T) = o(N(T)) in a different normalisation;
   by WALL-2's gate, density zero is not empty, and the step from one to the other is (W).

**The numerical picture agrees (Q3, Q4; T).** In DH to T = 2000 every one of the 84 off-line pairs fills a certified
hole in the on-line sequence of about 2.8 mean spacings (Q3 §2.5.1, Q4 §B), and the hole size is independent of β
(Spearman −0.04, Q3 §2.5.4); EP5's and EPQ2's pairs sit in holes of about 3.3 and 3.2. Locally an off-line pair
REPELS the on-line zeros, in the Deuring–Heilbronn direction, and away from the holes DH's on-line spacings are GUE
("DH looks like one GUE", Q3 §1.3). So near-coincidences (small on-line gaps at the GUE rate) and off-line zeros
coexist in the same object, and the off-line pair itself is the ultimate near-coincidence in height (the two members
share one ordinate; Q3 §0: "every off-line pair ρ, 1 − ρ̄ has one height"). Nothing in the spacing statistics
distinguishes this from ζ; what distinguishes it is the counting deficit N − S = 2·#pairs, which is Turing's method,
per band, and uniform in height only as RH (Q4 §D).

### (c) What the coupling would have to be, and why the explicit formula does not supply it

In (W)'s terms a self-referential exclusion needs, for one hypothetical ρ0 and one disc D, a lower bound
meas E_m(T) ≥ T^{θ\*(β0−r)+δ}: the function ζ|_{∂D} must be reproduced, within m, by its own translates ≥ T^{θ\*+δ}
times. This is a near-coincidence of CONFIGURATIONS (function values on a circle), not of two zero heights. The
coupling that CI exploit is between a zero (real, near 1, of a real-character L-function) and the Dirichlet
COEFFICIENTS (lacunarity), which then forces the zero HEIGHTS of ζ_K onto a progression through the functional equation
(7.26). For a complex zero of ζ there is no coefficient-side effect to propagate, and the functional equation gives
no second equation (WALL-3 E, KT22). The explicit formula is linear in the zeros: ρ0 contributes one term, of weight
x^{β0−1/2}/N(T)-relative size in Montgomery's F(α), invisible for α ≤ 1 (Q3 §3.3, BGST Thm 1), and the density proofs
turn the same identity into UPPER bounds for large values of the mollified remainder (F1 §3.5). A recurrence lower
bound would need the single large value at τ = 0 to force T^{θ\*+δ} further large values, and no statement of the form
"one large value of a Dirichlet polynomial forces T^{c} large values" is known for any class (F1 §4.4; Guth–Maynard-
type structure theorems run the other way). In the Λ language of §4 the same gap reads: all inputs that mention
near-coincidences give Λ ≥ ·; the RH direction Λ ≤ 0 has never been fed by one. This is the wall, in (W)'s own terms,
and track W adds no lever to it.

**The two scales (the contrarian's candidate reason, verified against the paper; CITED-READ: (10.4), (10.6), (10.14)
and the proof of Cor. 10.2).** CI trade the conductor q of χ against the height T of ζ's zeros. Proposition 10.1
works only in the window (10.4), (log q)^{A+6} ≤ log T ≤ L(1, χ)^{−1/2}(log q)^{−A−3}, non-empty only when
L(1, χ) ≤ (log q)^{−4A−18} (10.6): the Siegel zero of conductor q regularises ζ's ordinates up to a height set by q
and by how small L(1, χ) is, and the proof of Corollary 10.2 picks log T = (log q)^{20} for the given q. That is why
Theorem 1.2 must hold "for any T ≥ 2001": the uniformity in T is what lets the conductor choose the height.
Deuring–Heilbronn repulsion is here a q-versus-T statement. ζ alone has one scale: its explicit formula has x against
T and no second conductor, a hypothetical zero ρ0 of ζ carries no q, and nothing selects a height at which ρ0 would
act on the other zeros. So an off-line zero of ζ need not repel ζ's own zeros, and in DH and EP5, which likewise have
no second conductor, off-line zeros and GUE-like small gaps coexist (§6). The candidate reason is confirmed by the
paper's own quantifiers.

### (d) Wall-map entry: which step of Conrey–Iwaniec is ordinate-side and which is prime-side

| step | side | content (CITED-READ) |
|---|---|---|
| hypothesis (1.22) | ordinate side of ζ | a count of nearest-neighbour spacings of ζ's on-line zeros, uniform in T |
| Siegel zero ⇔ L(1, χ) small, (1.3), (1.8), (10.6) | prime side of L(s, χ) | Dirichlet's class number formula; the conductor scale q |
| lacunarity (pp. 4–5): χ(p) = −1 for most p ≪ √q, so λ(n) = Σ_{N𝔞=n} ψ(𝔞) is sparse | prime side of ζ_K = ζ·L(s, χ) | the Euler-product / Dirichlet-polynomial side; this is where the arithmetic enters |
| root number (7.26), Lemma 7.5, Cor. 7.6 | functional equation of ζ_K | X(1/2 + it) = (e/(tQ))^{2it}{1 + ε(t)}: a near-constant L with this FE has zeros near a progression of step π/log(tQ) |
| mean value Thm 6.1, principal estimate (9.12), (10.3) | ordinate side of ζ_K, restricted to ζ's zeros | Σ_s sin((t − t′) log t)/((t − t′) log t) ≪ (T/log T)(log q)^6 + T log T·L(1, χ)^{1/2}(log q)^3 |
| (10.7)–(10.9) | ordinate side of ζ | each small gap contributes ≥ α; R ≪ α^{−1}T(log q)^{−A} |
| conclusion (1.23) | prime side of L(s, χ) | L(1, χ) ≫ (log q)^{−90}, hence h ≫ √q(log q)^{−90} |

The arithmetic enters through the prime side of the degree-2 object (lacunarity of ζ_K's coefficients), the
functional equation of ζ_K transports it to ζ_K's ordinates, and the conclusion is about L(s, χ), never about ζ's own
zeros being on the line. W is therefore not a crack in the wall; it is the escape the lead's symmetry framing locates
(track R for the degree-2 object): a statement that uses the prime side of a P\* object of degree 2 and lands on that
object's real zero near 1.

**Bridge to track R.** Run backwards, CI say what a Siegel zero would do to ζ: Proposition 10.1 "would also imply
approximate periodicity in the distribution of most of the zeros of ζ(s) (which is inherited from oscillation of the
root number (7.26)), if we have assumed that the class number was small" (p. 8). So the signature of a Siegel zero in
ζ is an ORDINATE ANOMALY (abnormal regularity: Heath-Brown's Alternative-Hypothesis picture, Bondarenko–Heap's
Corollary 2), not a zero of ζ. The degree-2 object and its Siegel zero are R's subject (KT53); W records only that the
sole realised near-coincidence exclusion lives there.

## 6. Calibration: small-gap existence by itself is blind to RH

**GUE reference (COMPUTED, `W/w_gue_thresholds.py` → `out/gue_thresholds.txt`; Gaudin CDF 1 + E′(s) from the sine-
kernel Fredholm determinant by Bornemann quadrature, 60 nodes; Wigner surmise and the small-s law (π²/9)s³ for
comparison; Stopple's Wigner integral 0.11200 reproduced).** Proportion of nearest-neighbour spacings below s:

| s | Gaudin | Wigner | what s is |
|---|---|---|---|
| 0.4733 | 0.0978 | 0.0968 | Bondarenko–Heap (Siegel zeros ⇒ μ <, RH) |
| 0.5000 | 0.1131 | 0.1120 | CI threshold, limit |
| 0.50895 | 0.1184 | 0.1173 | Inoue 2026 record (i.o., RH) |
| 0.515396 | 0.1224 | 0.1213 | Preobrazhenskiĭ 2016 |
| 0.6039 | 0.1829 | 0.1815 | BGMM positive proportion (RH) |
| 0.77 | 0.3215 | 0.3200 | CGGGH-B positive proportion (RH; Rodgers–Tao's input) |
| 1.0 | 0.5339 | 0.5331 | mean spacing |

CI's height-dependent threshold (1/2)(1 − 1/√log γ) and the GUE mass below it: 0.310/0.030 at γ = 10³, 0.365/0.048
at 10⁶, 0.390/0.058 at 10⁹, 0.405/0.064 at 10¹², 0.467/0.094 at 10¹⁰⁰, 0.5/0.113 in the limit. Against the needed
proportion ≫ (log T)^{−1/5} (0.515 at T = 10¹², with an unknown absolute constant c), GUE satisfies CI's hypothesis
only once c(log T)^{−1/5} < 0.11, i.e. for log T > (c/0.11)^5 (Stopple's (12)); at Stopple's heights the observed
proportion 0.030 is below the Gaudin value 0.051 at the actual threshold, the finite-height rigidity of ζ that Q3 §2.5.1
also saw (no gaps ≥ 2.8 below n ≈ 10⁵, tail approaching GUE only by n ≈ 10⁹).

**The fakes.** DH has ≥ 1,237 ARB-certified off-line pairs to T = 20000 (WALL-6 gate0, Berzai cross-check) and EP5
has off-line pairs carrying 27% of its heights below 2000 (Q3). Their on-line sequences, unfolded with their own N(T),
have GUE-like spacing laws (DH: "robust in every view", Q3 §1.3; EP5/EPQ2: between GUE and GUE2 at this height), so
their small-gap proportions below 0.5 are expected at or near the GUE rate 0.113, i.e. abundant. Their off-line pairs
occupy the LARGE gaps (holes of 2.8–3.3), never the small ones. Therefore: an object can have (i) a positive
proportion of on-line spacings below 1/2, far beyond anything proved for ζ, and (ii) infinitely many certified
off-line zeros, at the same time. Small-gap existence, infinitely often or in positive proportion, is blind to RH;
only the specific coupling of Conrey–Iwaniec (lacunarity from a real zero near 1) turns a small-gap count into an
exclusion, and that coupling is absent for ζ's own hypothetical zeros (§5(b)).

**Cross-check with track T's independent Gaudin table (`T/out/gaudin_cdf.txt`, read at 08:45 EDT).** T's
`gaudin.py` (different code, 60 and 120 nodes, plus a 30-term series and q3lib) gives P(s ≤ 0.5) = 0.11305539,
P(s ≤ 0.5155) = 0.12244160, P(s ≤ 1.0) = 0.53389857; this memo's script gives 0.11306, 0.12244, 0.53390. T's CUE
Monte Carlo (n = 300, 90,000 spacings) gives 0.11272 ± 0.00105 at 0.5. Agreement to all printed digits.

**Track T's numbers.** `wall7/T/gaps.md` was polled repeatedly between 08:20 and 08:50 EDT and was ABSENT at every
poll, including at close (08:50). T's raw outputs `T/out/gaps_zeta.txt` and `T/out/gaps_EP5.txt` appeared at 08:47
and are used here with T's own label (COMPUTED; FLINT ordinates not independently certified; not yet in T's memo,
not reviewed by bb). DH's gap table did not exist at close (T's DH scan to 20000 was still running against the
1,238-pair certified catalogue, `T/out/dh_scan_20000.stdout`; the scan to 2100 had reproduced all 84 pairs below 2000
by deficit, `T/out/dh_scan.log`).
- **ζ**, 100,000 ordinates to T = 74,921 (max radius 7.3·10⁻¹⁵), unfolded by the full N(T): proportion of consecutive
  gaps below 0.5 = 0.0958 ± 0.0009 (GUE 0.1131); below 0.5155 = 0.1048 (GUE 0.1224); below 0.6 = 0.1601 (GUE 0.1800);
  below 1.0 = 0.5340 (GUE 0.5339). The sub-half proportion rises monotonically with height: 0.073 over the first
  1,000 zeros, 0.090 over 20,000, 0.0958 over 100,000, and in T's far blocks of 20,000 zeros 0.0996 at n0 = 10⁵,
  0.1040 at 10⁶, 0.1077 at 10⁹, approaching GUE from below (Stopple's rigidity, Q3 §2.5.1's rigidity). Smallest
  normalised gap 0.0219 (n = 95,248); Lehmer's 7005 pair ranks 6th. So ζ, where it is verified on the line, has about
  10% of its gaps below CI's limiting threshold 1/2: Theorem 1.2's hypothesis is numerically plausible, as RMT
  predicts, and no closer to proved for it.
- **EP5**, 2,919 on-line zeros to T = 2000 with 478 certified off-line pairs (holes) in the same range (about a quarter
  of its zeros off the line; Q3: 27% of heights), on-line zeros unfolded with on-line mean 1: proportion below 0.5 =
  0.2138 (full-N normalisation 0.1223 ± 0.0061); below 0.5155 = 0.2258; below 0.6 = 0.2971. More small gaps than GUE,
  between GUE (0.113) and GUE2 (0.261), as Q3 §1.3 found. T's near-hole table: the 478 host gaps hold 2 small gaps
  (mean 2.03 on-line units); the gaps one to ten positions from a hole hold 23–29% small gaps.
- Reading: the object with abundant certified off-line zeros has TWICE ζ's proportion of sub-half gaps, and its
  off-line pairs sit in the large gaps. That is the calibration of §5(b) in numbers.
Nothing in §5 depends on these numbers: the argument needs only that DH/EP5 have off-line zeros and GUE-like on-line
spacings, both established in WALL-6. DH's proportions, and any ARB-ladder ζ figures, remain T's deliverable.

## 7. Kill tests

**KT56 (Conrey–Iwaniec gap test; statement per the lead, encoding CI's real counting hypothesis).** A mechanism
yielding, for ζ, the quoted CI density of gaps below 1/2 the mean spacing, i.e. (1.22) verbatim: at least
≫ T(log T)^{4/5} zeros up to T with nearest on-line neighbour within (π/log γ)(1 − 1/√log γ), for every T ≥ 2001,
has excluded Siegel zeros (effectively, at power-of-log quality). Check the gap lemma against the record on BOTH
fraction and density; "infinitely often" alone (the entire μ-record, 0.50895 included) does not meet the hypothesis,
and neither does a fraction above 1/2. Theorem-level reason (W1): Bondarenko–Heap (RH + a strong Siegel sequence ⇒
μ < 0.4733) show that small gaps INFINITELY OFTEN are not merely insufficient for Conrey–Iwaniec but consistent
with, indeed implied by, Siegel zeros under RH: a Siegel zero makes the normalised gaps cluster near half-integers
(Heath-Brown's picture as restated in Bondarenko–Heap §1, CITED-READ; the lead attributes the same paraphrase to
Farmer–Ki, CITED-ABS here), so gaps below 1/2 recur infinitely often without ever reaching CI's density
≫ T(log T)^{4/5} below (1/2)(1 − 1/√log γ); the original KT56 ("infinitely often") would therefore have been
refuted, not just weak.
Scope: any mechanism, lemma or heuristic that outputs small normalised gaps between zeros of ζ (or of a P\* object)
as a step toward anything.
Protocol:
1. Extract the output in CI's normalisation: the threshold λ (fraction of 2π/log γ), the count C(T) of zeros up to T
   whose nearest on-line neighbour is within λ·mean (multiplicity allowed), and the hypotheses (RH? GRH? a
   conjecture?).
2. If λ ≤ 1/2 − ε for a fixed ε > 0 and C(T) ≫ T(log T)^{4/5} for all T ≥ 2001, the mechanism has proved CI Theorem
   1.2's hypothesis, hence L(1, χ_{−q}) ≫ (log q)^{−90} effectively for every fundamental −q: an effective
   Landau–Siegel theorem of power-of-log quality, beyond Siegel (ineffective q^{−ε}) and beyond Goldfeld–Gross–Zagier
   (h ≫ log q). Mark SUSPECT and locate the step that beats the record: i.o. 0.50895 (Inoue, RH), positive proportion
   0.6039 (BGMM, RH), unconditional 1 − 10^{−10^{13}} (STTB). If the step uses RH, the conclusion is RH-conditional
   (CI p. 7), still beyond anything known.
3. If the output is only "infinitely often", or a proportion below (log T)^{−1/5}, it does not trigger CI and is
   consistent with Siegel zeros (Bondarenko–Heap: Siegel zeros themselves give μ < 0.4733 on RH).
4. Calibration: run the gap lemma on DH and EP5 (zoo data; T's gap statistics). If it produces the same small gaps
   there, it is zero-blind, as every pair-correlation / Montgomery–Odlyzko-type argument is (height statistics are
   β-blind, Q3 KT48); its small gaps are then no evidence about off-line zeros of anything.
Escape: a mechanism survives only by exhibiting a Conrey–Iwaniec-type coupling, i.e. a proved implication "off-line
zero of THIS object ⇒ a coefficient-side regularity (lacunarity) ⇒ an upper bound on near-coincidences", plus a proved
lower bound on near-coincidences that contradicts it. For ζ's own complex zeros the first arrow has no known source
(§5(b)1) and the second is the open small-gap count.

**KT57 (direction test; one line, per the lead).** Near-coincidence statements about actual on-line zeros (Lehmer
pairs, μ < c, μ_D < c) give LOWER bounds on Λ, the direction already proved (Λ ≥ 0: Rodgers–Tao, Dobner,
`dbn_newman`), so a mechanism that reads an RH-direction conclusion (Λ ≤ 0, or "no off-line zero") off such an input
must exhibit the step that turns attraction into absence of zeros at a time t > 0, and none is known. The only
near-coincidence statement with RH content is (W) itself, conditional on a hypothetical off-line zero, and that is
KT19's territory. Calibration: on DH every such bound is Λ_DH ≥ λ_k, true and empty (Λ_DH > 0). What KT57 adds beyond
§4 is the two-line check (which bound on Λ; where is the reversal step). If the gate judges that nothing, cut it.

**Verdict for the wall: NO.** The realised instance is real (Conrey–Iwaniec), it concerns Siegel zeros of ζ_K and not
ζ's own zeros, its hypothesis is 0.009 (threshold) and a (log T)^{−1/5}-proportion (count) beyond the RH-conditional
record and unreachable unconditionally, and its coupling runs in the repulsion direction. On the Λ side every
near-coincidence input gives the Λ ≥ 0 direction, which is proved and is not RH. No mechanism toward RH survived.

## 8. Files and trust

| item | class |
|---|---|
| CI Theorems 1.1, 1.2, Cor. 1.3, Prop. 10.1, Cor. 10.2, remarks pp. 7–8, (7.26), (10.3)–(10.9) | CITED-READ (arXiv math/0111012, pages 1–8 as images, §10 and §7 via pdftotext) |
| Stopple (4)–(13), Table 1 | CITED-READ (arXiv:1307.0867, pdftotext) |
| Inoue Thm 1, history, 0.5-barrier remark | CITED-READ (arXiv:2604.05733 §1, pdftotext) |
| Bondarenko–Heap Thm 1, Cor. 2, CI restatement, method remarks | CITED-READ (arXiv:2608.07399 §1, pdftotext) |
| BGMM definitions, Thms 1–2, history (Selberg, Wu 0.6653, Soundararajan, CGGGH-B, CGdL) | CITED-READ (arXiv:2208.02359 §1, pdftotext) |
| CGdL Thm 4 and definition of N(x, T), hypothesis (2) | CITED-READ (arXiv:1810.08843 §§1–2, pdftotext) |
| STTB Thm 1 and §1 history | CITED-READ (arXiv:2010.10675 §1, pdftotext) |
| BMN Thm 1.1 and §1 history | CITED-READ (arXiv:0910.2052, PAMS 138, pdftotext of the submitted version) |
| Rodgers–Tao abstract, §1 (Table 1, method, Remark 3), §9 | CITED-READ (arXiv:1801.05914v5, pdftotext) |
| Csordas–Smith–Varga theorem and Lehmer-pair definition | CITED-READ as Newman–Wu arXiv:1901.06596 Thm 12; CSV 1994 original NOT read |
| Feng–Wu, Preobrazhenskiĭ, GTB (retracted), Farmer–Ki, Dobner, Lagarias–Rodgers, GLSS 2025, BGSTB 2025, SGD 2011 | CITED-ABS |
| Inoue–Kobayashi–Toma 0.508 ceiling | CITED-SECOND (through Inoue §1 only) |
| Gomila 2026 Λ ≤ 0.1787854 (footnote in §4 only) | CITED-ABS, unreviewed; used in no statement |
| Montgomery 1973, MO 1981, CGG 1984, CGGGH-B 1985, Soundararajan 1996, Wu 2014, Montgomery–Weinberger, Jutila, Heath-Brown 1996, IKT 2025 | CITED-READ second-hand (via CI, Inoue, BGMM, STTB, BMN, RT) |
| L′(σ, χ) ≪ log² q near σ = 1; Platt–Trudgian Λ ≤ 0.2; Gaudin small-s law | FROM MEMORY |
| (W), Lemma 1, Prop. A, KT19 | from F1 (PROVED there, bb-reviewed) |
| Direction asymmetry §4, the two-halves table §5(a), KT56/KT57 | PROVED-structural (this memo; same-session, unreviewed) |
| Two-scale remark §5(c), wall-map entry §5(d), bridge to R | PROVED-structural, checked against CI (10.4), (10.6), (10.14), the proof of Cor. 10.2 and p. 8 (CITED-READ) |
| GUE table, CI-threshold table, Lehmer-7005 bound | COMPUTED (float; `W/w_gue_thresholds.py`, `W/w_lehmer_csv.py`; outputs in `W/out/`) |
| project nodes 0 ≤ Λ ≤ 0.2811857 | KERNEL per the project's memory index; not re-verified in this track |

Scripts: `W/w_gue_thresholds.py` (numpy only; Gaudin via Bornemann quadrature re-implemented, independent of
Q3's q3lib and of T's gaudin.py), `W/w_lehmer_csv.py` (python-flint 0.6.0 acb.zeta_zeros, 14000 zeros, 53 s;
BLAS pinned to one thread). No Lean was written or built. No git operations. No edits outside `wall7/W/`.
Sources with URLs: `W/SOURCES.md`.
