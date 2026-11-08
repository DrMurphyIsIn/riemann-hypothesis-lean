# WALL-2 / X3: unlikely intersections and o-minimality

2026-10-14. Flanking track X3. All AI work. **conjecture1_proved = False.** This is not progress on RH.

**Verdict: NO** for o-minimal counting and Zilber–Pink-type finiteness as a route to the empty step.
- There are four named obstructions, O1–O4. O3 is marked as a **GAP** after review.
- One proposed kill test, KT15 (§6), uses the reviewer's wording. The former KT16 is folded into KT14.
- By-products: the Bohr dichotomy for uniformly almost periodic shadows (§2.3), and Gonek's finite-level RH toy (§3.2).

**Revised 2026-10-14 after the independent AI review** by bb
(`[auditor's tree]/review_wall2_X3/REVIEW_wall2_X3_2026-10-14.md`). The pre-review text is saved at
`out/ominimal_prereview_2026-10-14.md` (md5 16ad7a05580217ffb824503a42348ec3). Every change is listed in
"Review applied" at the end.

Labels follow PLAN.md:
- PROVED means argued in full here. It is elementary, and it has not been audited.
- COMPUTED gives a script path.
- CITED-READ means I read the theorem text in the source.
- CITED-ABS means I read only the abstract or a summary.
- FROM MEMORY means I did not check it this session.

Scripts and outputs are in this directory:
- `count_offline.py` and `count_offline.out` (double precision);
- `validate.py` and `validate.out`;
- `arb_recount.py`, with `arb_recount_T*.cert.json`, `arb_recount_T2000.out` and `arb_control.out` (Arb, Telperion
  `arb_fakes`);
- `out/strip_05_06.out`: the post-review count in the omitted strip 1/2 < σ < 0.6.

The harness H was not ready when I started, so the numerics here are self-contained (numpy and mpmath, single thread).

---

## 1. Definability

### 1.1 What is definable

- **Bounded boxes (trivial).** On a compact box K away from s = 1, ζ|K is a restricted analytic function, so it is
  R_an-definable. [PROVED: this is the definition of R_an.] Pila–Wilkie applied to it says nothing, because ζ|K already
  has finitely many zeros.
- **Bounded imaginary part, unbounded to the left.** Padgett–Speissegger, *Definability of complex functions in
  o-minimal structures* (arXiv 2506.15119), Theorem 1(1): for any t ∈ R and s > 0, ζ restricted to {Re z > t,
  |Im z| < s} is definable in R_{an*,exp}. [CITED-READ, from the arXiv HTML; I read the statement but not the proof.]
- **Real ζ.** Earlier results [CITED-ABS, as reported in that paper's introduction]:
  - ζ|(1,∞) is not definable in R_{an,exp} (van den Dries–Macintyre–Marker).
  - ζ|(1,∞) is definable in R_{an*,exp} (van den Dries–Speissegger).

### 1.2 What is not definable, and why it is not about zeros

- **The theorem.** Padgett–Speissegger, Theorem 1(2): the restriction of ζ to *any* set Ω ⊆ {Re w > 2} with unbounded
  imaginary part is not definable in any o-minimal expansion of R_{an*,exp}. [CITED-READ]
- **Padgett–Speissegger's own proof** [per bb's review, which read the proof; I had read only the statement]. The
  proof is the winding of the single dominant term 2^{−w}:
  - ζ(w) − 1 = 2^{−w}(1 + G̃(w)) with |G̃| < 1. This is why the hypothesis is Re w > 2.
  - Curve selection then gives a definable curve along which the argument crosses the real axis in infinitely many
    components.
  - So the theorem does not use almost periodicity or the Kronecker flow. One oscillating exponential suffices: it is
    the same reason e^{it} is not definable on R.
- **X3's extension, not part of the paper** [PROVED, elementary; for vertical lines only]. The claim that this holds in
  every o-minimal structure, not just expansions of R_{an*,exp}, is my argument, not Padgett–Speissegger's. Take
  σ0 > 1 and the set A = {t > 0 : Re ζ(σ0+it) > ζ(σ0) − ε} for small ε > 0.
  - On {σ = σ0}, ζ is a Bohr almost periodic function of t. Its supremum ζ(σ0) is approached on a relatively dense set
    of t (Kronecker), and it is bounded away from that on a relatively dense set of t.
  - So A has infinitely many connected components. In an o-minimal structure, a definable subset of R has only finitely
    many components.
  - This covers vertical lines. For a general set Ω of unbounded height, one needs the dominant-term plus
    curve-selection route above. bb notes that curve selection holds in any o-minimal expansion of the real field.
- **Consequence.** The obstruction to definability is oscillation in t; already a single exponential suffices. It is
  already present in σ > 2, where there are no zeros at all.
  - Zeros would only add a second obstruction, since infinitely many zeros on σ = 1/2 make a discrete definable set
    infinite.
  - So "ζ is definable on {σ > 1/2 + δ}" is false in every o-minimal structure for reasons unrelated to RH. Neither it
    nor any weakening that keeps unbounded height can serve as the hypothesis of a Pila–Wilkie argument.

**Obstruction O1 (non-definability is structural).** The unbounded direction in which "infinitely many / density zero /
none" lives is exactly the direction that o-minimality must cut off. In the Pila–Zannier setting, the unbounded
direction is quotiented out by a *discrete group*, such as a lattice for an abelian variety or SL_2(Z) for the modular
curve. A fundamental domain is then definable (Peterzil–Starchenko). [FROM MEMORY]

For ζ, the analogous quotient of t-translation is the Kronecker flow t ↦ (t log p)_p on T^∞, which is a *dense*
one-parameter subgroup. It is not a discrete group action, so it has no definable fundamental domain.
[SPECULATIVE / FROM MEMORY, as a heuristic. A single exponential does have a discrete period group, so this paragraph
explains why the Pila–Zannier template fails. It is not the mechanism of Padgett–Speissegger's non-definability proof.]

### 1.3 Definable objects attached to the zeros

| candidate | definable? | useful? |
|---|---|---|
| ζ on bounded boxes | yes, R_an [PROVED] | no: finitely many zeros trivially |
| ζ on horizontal half-strips {Re > t, \|Im\| < s} | yes, R_{an*,exp} [CITED-READ] | no: bounded height |
| finite Euler product lift F_P(σ,θ) = Π_{p≤P}(1 − p^{−σ}e^{iθ_p})^{−1} on [σ0,σ1]×T^{π(P)}, σ0 > 0 | yes, R_an (compact domain, real-analytic) [PROVED] | no: nowhere zero for σ > 0 [PROVED], so its zero set is empty |
| Dirichlet polynomial lift D_N(σ,θ) on T^{π(N)} | yes, R_an [PROVED] | it has zeros, but see §2: they are "likely" and number ≍ T |
| Bohr lift on T^∞ | not a finite-dimensional object; no o-minimal structure applies [PROVED in the sense that o-minimality is finite-dimensional] | n.a. |
| period map / uniformization | none known for ζ [FROM MEMORY: I know of no such literature] | n.a. |

I searched for papers that combine o-minimality with Dirichlet series, or Pila–Wilkie with ζ. I found only the
definability papers above. I found no Pila–Wilkie or Zilber–Pink application to zeros of ζ or of Dirichlet series.
[Search negative, so it is not a proof that none exist.]

---

## 2. Exponential polynomials, fewnomials, and approximants

### 2.1 Approximants are exponential polynomials

- ζ_P(s) = Π_{p≤P}(1 − p^{−s})^{−1} is a rational function of the π(P) "monomials" z_p = p^{−s}. Its zero set is empty
  in σ > 0. [PROVED]
- D_N(s) = Σ_{n≤N} a_n n^{−s} is an exponential polynomial with frequencies −log n.
  - Langer/Pólya: its zeros lie in a vertical strip, and the count in a rectangle of height r is
    (w/2π) r + O(number of terms), where w = log N is the frequency width. [CITED-ABS, via the Heittokangas–Wen abstract
    and survey summaries]
  - Heittokangas–Wen (arXiv 1908.09491) extend this to zero counts in each vertical sub-strip. [CITED-ABS]
- Partial sums ζ_N have zeros in σ > 1 for large N, extending to σ ≈ 1 + (4/π − 1) log log N / log N (Montgomery 1983;
  Montgomery–Vaughan). Gonek–Ledoan count them. [FROM MEMORY]

### 2.2 What Khovanskii and Pfaffian counting give

Khovanskii's fewnomial bounds, and the Pfaffian / Gabrielov–Vorobjov / Binyamini–Novikov effective versions, bound the
number of zeros in a *compact* box in terms of the Pfaffian complexity. [FROM MEMORY, general statements]

For e^{iλt} on [0,T], the complexity is uniform in λ only once T is fixed. As a function of T, the honest count is linear
in T, which is Langer's (w/2π)T. No o-minimal bound can be uniform in T: a family {e^{it} : 0 ≤ t ≤ T}_T that is
uniformly definable in T would define Z. [PROVED, standard]

Fewnomial bounds are also super-exponential in the number of monomials, which is π(P) or N here. So there is no
uniformity in N or P. [FROM MEMORY on the shape of the bounds]

**No uniformity passes to the limit.** COMPUTED (`count_offline.py`).
- **Cutoff.** "Off-line" in this table means 0.6 ≤ σ ≤ 2.5. It **excludes 1/2 < σ < 0.6**, which hides many more zeros.
  - DH X = 13 has 34 more zeros there up to T = 2000 (85 in total, so the table shows 60%).
  - DH X = 50 has 86 more (165 in total).
  - These are COMPUTED post-review (`out/strip_05_06.out`, 0.5005 ≤ σ ≤ 0.6, double precision, not Arb). bb found the
    same 34 independently.
- **Growth.** The counts grow linearly in T *asymptotically*: each object is uniformly almost periodic in σ ≥ 0.6 and
  has a zero, so §2.3 applies. The per-unit rates are **not flat** over this range for DH X = 50 (0.020 → 0.040) or
  DH X = 200 (0.028 → 0.048).
- **Object.** P_X here is the *plain* product Π_{p≤X}, not Gonek's weighted exp-sum to X². bb found this changes the
  counts slightly (weighted X = 13: 11 vs plain 13 at T = 500), but not the conclusion.

| object | zeros in 0.6 ≤ σ ≤ 2.5, 0 < t ≤ 2000 | per unit height |
|---|---|---|
| ζ_N, N = 5 | 138 | 0.069 |
| ζ_N, N = 10 | 153 | 0.077 |
| ζ_N, N = 20 | 208 | 0.104 |
| P_X for ζ (Euler product), X = 50 | 0 | 0 |
| DH-type sum of two finite Euler products, X = 13 | 51 | 0.026 |
| same, X = 50 | 79 | 0.040 |
| same, X = 200 | 96 | 0.048 |

- **Trust class: arb.** Every entry at T = 250 and T = 2000 was re-counted with Telperion's rigorous
  segment-enclosure winding (`telperion.arb_fakes.count_offline`, track T's venv, branch `wall2/telperion-fakes`), with
  10-unit strips at prec 96. The script is `arb_recount.py`; sidecars are `arb_recount_T250.cert.json` and
  `arb_recount_T2000.cert.json`, and the log is `arb_recount_T2000.out`. All 14 Arb counts agree exactly with the double
  precision counts.
- Negative control (`arb_control.out`): 1 − 2^{0.8−s} has zeros at σ = 0.8, t = 2πk/log 2, so 27 up to T = 250, and
  the tool returned 27.
- These are Arb-certified, not kernel-checked, and not proved. The Arb run was done here by X3, so it is not an
  independent replay.
- **Independent review.** bb reproduced the double-precision counts exactly with their own code (adaptive contour
  bisection, different box offsets: DH X = 13 and X = 50 at T = 500 and T = 2000). bb read
  `arb_fakes._segment_arg_change` and `rigorous_winding`, found them rigorous between samples, and confirmed that both
  certificate files match the memo strip by strip.
  - bb's caveat: the sidecars name objects by label only, and the definitions live in `arb_recount.py`.
  - The certificates do not address the 1/2 < σ < 0.6 omission or the weighted-vs-plain difference.
- The counts at T = 250, 500 and 1000 are in `count_offline.out`.
- The counter is the argument principle on unit boxes, with a phase-step assertion. `validate.py` located the zero that
  the counter reported in [5, 6] for DH X = 13 (ρ ≈ 0.6955 + 5.0270i, |f| ≈ 7·10^{−16}). That is a one-box check;
  bb's recount and the Arb run supersede it.
- The off-line counts for the Dirichlet-polynomial approximants of ζ are ≍ T, and they *grow* with N. The approximants
  are integral (frequencies log n) but have no Euler product and no FE, so for this purpose they are polygon fakes.

### 2.2b Telperion's per-rung certificates (two-frequency sections)

These are Telperion examples in `telperion/examples/`. I read the generator source and the
Lean statement text. I did not run a Lean build, so I have not seen a kernel check myself; the kernel step is via the
island CI jobs named in the generators.

- **`TwoFreqRigidity.lean`** (quasicrystal island) defines twoFreq(c₁,c₂;λ₁,λ₂)(x) = c₁e^{iλ₁x} + c₂e^{iλ₂x}.
  - `twoFreq_realRooted_iff`: for c₁, c₂ ≠ 0 and λ₁ ≠ λ₂, every zero has Im x = 0 ⇔ ‖c₁‖ = ‖c₂‖.
  - [Lean statement read; trust class kernel *if* the island job builds it]
  - For two-frequency exponential polynomials, this is exactly the codimension count of §3.1. "All zeros on the line"
    is one real equation on the coefficients (equal modulus, i.e. self-inversive / FE-type symmetry). Generic
    coefficients put the zeros off the line.
- **`examples/selfinversive_rigidity`** (offline mode) and **`examples/twofreq_offline`** apply the ⇒ direction
  negatively to the Euler-factor section 1 − p^{−s} on s = 1/2 + ix, which is twoFreq(1, −1/√p; 0, −log p), for
  p = 2, 3, 5.
  - Since 1 ≠ 1/p, each section is certified *not* real-rooted. The witness is x = i/2, i.e. s = 0.
  - Displacement mode (p = 2, 3) additionally certifies that every zero sits at Im x = 1/2, which is σ = 0.
  - The p = 2 theorem `euler_factor_section_offline` is the MIRRORMERE registry node MM_euler_factor_section_offline.
  - The generator docstring says: "per-rung line-membership FAILS, so critical-line membership can only be an
    infinite-N continuation phenomenon."
- **How this bears on X3.** Each finite rung has zeros, and none of them on Re s = 1/2:
  - a single Euler factor has zeros on σ = 0, as a pole of the local zeta;
  - ζ_N has ≍ T zeros at σ > 1/2 (Arb-certified above);
  - DH-type sums of finite Euler products have ≍ T zeros at σ > 1/2 (Arb-certified above).
  - Reviewer's note: a single Euler factor's zeros are on σ = 0, not in σ > 1/2. So these examples say nothing about
    the polygon. They are consistent with O2, and nothing more.

  So an o-minimal or fewnomial count done rung by rung counts the *wrong zeros*. Membership of the line is not
  inherited by any finite truncation, so no finite-N uniformity can pass to the limit as line-membership. This is
  consistent with O1–O3 and supports them. It is a statement about truncations, not about ζ.

### 2.3 By-product for F2: the Bohr dichotomy

**Bohr dichotomy** [PROVED; standard Rouché plus almost periods; bb confirms]. Let f be *uniformly (Bohr)* almost
periodic and holomorphic on an open
vertical strip S = {a < σ < b}. If f has a zero ρ in S and f ≢ 0, then for every slightly larger closed sub-strip
S' ∋ ρ, the number of zeros of f in S' with 0 < t ≤ T is ≥ cT for some c > 0.

*Proof.*
1. Take a small circle C around ρ with no zeros of f on it, and let m = min_C |f| > 0.
2. The ε-almost periods τ with ε < m form a relatively dense set, and for each of them sup_S |f(s+τ) − f(s)| < m.
3. By Rouché, f has a zero inside C + iτ for each such τ.

So for almost periodic functions, "finitely many zeros in a strip" collapses to "no zeros in any strictly smaller
strip".

- In σ > 1, ζ is almost periodic, so the dichotomy holds trivially: there are no zeros.
- In 1/2 < σ < 1, ζ is *not* almost periodic in the uniform Bohr sense. The finite Dirichlet approximants are almost
  periodic and obey the dichotomy (≍ T, as computed above).
- A mechanism that sees ζ only through a *uniformly* almost periodic shadow can only output "≍ T" or "none". Examples
  are a finite-dimensional Bohr lift, a Dirichlet polynomial, a finite product, or a finite sum of these.
- **Scope (corrected after review).** This does **not** extend to:
  - **Besicovitch-class objects.** ζ is itself B²-almost periodic on every line σ > 1/2, so such a clause would kill ζ.
  - **Non-almost-periodic approximants.** At fixed X, the analytic model A_X = P_X(s) + χ(s)P_X(1−s) has only finitely
    many zeros in σ0 ≤ σ ≤ 1 for each σ0 > 1/2, because |χ| → 0 while the P_X ratio is bounded in t. Yet it has some:
    bb found 498 for X = 50 up to t = 500, four Newton-validated. χ destroys almost periodicity.
  - **Gonek's conditional converse.** Its output is "finitely many".
- Bagchi's theorem is the statement that ζ is strongly recurrent **iff** RH. [CITED via WALL-1/A, FROM MEMORY here]

**Former F2 hand-off, withdrawn as circular.** I had suggested asking whether "one off-line zero ⇒ ≫T off-line zeros"
holds for ζ. As bb points out, any unconditional statement of that form, combined with Selberg's N(σ,T) = o(T), would
prove RH outright. So it is **RH-strength**, and assuming Bagchi recurrence assumes RH. It is not a cheap collapse of
the "finitely many" rung; it is an open problem equivalent in difficulty to RH.

---

## 3. Unlikely-intersection readings

### 3.1 The dimension count for Dirichlet polynomials

Write z = (p^{−s})_{p≤P} ∈ (C^*)^k. The curve γ = {exp(−sL) : s ∈ C}, with L = (log p)_{p≤P}, is a translate-free
one-parameter subgroup image.

- Since the log p are Q-linearly independent, γ is Zariski dense in (C^*)^k. That is, γ lies in no proper torsion coset.
  This follows directly from Q-independence; Ax is not needed. [PROVED / standard]
- A zero of D_N is a point of γ ∩ V with V = {D(z) = 0}, a hypersurface.
- Complex count: dim γ + dim V − dim(C^*)^k = 1 + (k−1) − k = 0. So the zeros are **likely** intersections. Isolatedness
  is automatic for a non-constant holomorphic function of one variable, and nothing here says where the zeros are.
- Real count, restricted to the critical line: γ_{1/2} = {σ = 1/2} is a real curve (real dim 1), V has real codim 2,
  and the expected dimension is 1 − 2 = −1.
  - So **zeros on the line are the unlikely ones**, and off-line zeros are generic.
  - The functional equation reverses this. It makes the Hardy function Z(t) real on the line, which cuts the real
    codimension of "zero on the line" to 1, so on-line zeros become sign changes and are likely.
  - Off-line zeros of an FE-symmetric object come in pairs ρ, 1 − ρ̄. A pair is created when two on-line zeros collide
    and leave the line, which is a codimension-0 event once it has happened. So off-line zeros are *still* likely.
- **[HEURISTIC.]** The arithmetic of the count is correct, but the count is a heuristic throughout.

**Obstruction O2 (the Dirichlet-polynomial count is polygon-blind)** [HEURISTIC]. This count uses only:
1. that the frequencies are Q-independent (integrality / prime logs);
2. that V is a hypersurface;
3. the FE (real-valuedness on the line).

Over **Dirichlet-polynomial** models, it assigns the same expected dimension, 0, to off-line zeros of ζ, EP5, EPQ2 and
DH. EP5 and DH have ≫ T off-line zeros, so a heuristic predicting emptiness for ζ from this count would predict it for
them too. **It fails KT14.**

The claim "same for ζ, EP5, DH" holds *only* for Dirichlet-polynomial models. For ζ's Euler-product model, the zero
locus V is empty (§3.2), so there the count does separate ζ from the fakes.

The naive count therefore cannot be an unlikely-intersection principle for the empty step.

### 3.2 The reading that does separate the fakes, and why it is just the wall again

The Euler product changes V. For ζ_P, the "zero locus" on the torus is **empty**: Π(1 − z_p)^{−1} has no zeros. For EP5
or DH, the finite model is a *sum* of two Euler products, and its zero locus V_P is a non-empty hypersurface. So at
finite level:

- ζ: γ ∩ V = ∅ structurally. This is an *impossible* intersection, not an unlikely one.
- EP5/DH: γ ∩ V_P ≠ ∅, ≍ T points (COMPUTED above: X = 13, 50, 200).

**Gonek's toy makes this exact.** S. M. Gonek, *Finite Euler products and the Riemann hypothesis*, Trans. AMS 364 (2012)
2157–2191, arXiv 0704.3448. [CITED-READ; I read §§5, 6 and 11 in the arXiv text]

- **The definition.** P_X is Gonek's *weighted, smoothed* product, P_X(s) = exp(Σ_{n≤X²} Λ_X(n) n^{−s}/log n). It is not
  the plain product Π_{p≤X}.
  - The non-analytic model is **ζ_X(s) = P_X(s) + χ(s)·conj(P_X(s))**, used in σ ≥ 1/2. It agrees with
    P_X(s) + χ(s)P_X(1−s) on the line.
  - Gonek explicitly rejects the analytic version P_X(s) + χ(s)P_X(1−s) ("not a good guess").
- **Theorem 6.2** (RH for ζ_X; **unconditional**, and about *all* such zeros): every zero with 0 ≤ β ≤ 1 and γ ≥ C0
  (C0 < 6.3) has β = 1/2.
  - Proof: a zero needs |P_X| = |χ||P_X|, so |χ| = 1, so σ = 1/2 (Lemma 6.1).
  - It uses only that P_X is *nowhere zero*, together with |χ(σ+it)| ≠ 1 off the line.
  - Being nowhere zero holds for exp of any Dirichlet polynomial, so no arithmetic of the Euler product is used. One
    could graft ζ's χ onto DMV's finite product and get an RH toy too. So the finite-level separation tests only "is
    the finite model zero-free", and says nothing about the limit.
- **§11**: for linear combinations of L_X(s, χ_j) with the same FE (the DH/Epstein analogue), off-line zeros come
  exactly from zeros of the sum of Euler products P_X(s) = Σ b_j e^{iα_j} P_X(s, χ_j). Gonek does not analyse them
  ("rather elaborate", "relatively few" expected *on* the line).
  - My computation shows that they are plentiful *off* the line: 0.026–0.048 per unit height in 0.6 ≤ σ ≤ 2.5 for
    X = 13–200. [COMPUTED]
- **Theorems 3.5 / 5.1 (these ASSUME RH):** ζ = ζ_X(1 + O(log^{(1−C)/2} τ)) for 1/2 + C log log 2τ / log X ≤ σ ≤ 1,
  2 ≤ X ≤ t², C > 1.
  - The logical shape is RH ⇒ (36) ⇒ finitely many zeros beyond the curve. Gonek proves a sandwich, not an equivalence.
  - **Conversely**, if that approximation holds in the region, then ζ has *at most finitely many* zeros to the right of
    σ = 1/2 + C log log 2τ / log X.
  - Proof: if the approximation holds, |ζ P_X^{−1} − 1| ≤ B log^{(1−C)/2} τ, and this forces γ ≤ exp(B^{2/(C−1)}).
  - [CITED-READ]

At finite level, Gonek's conjugated toy sorts the polygon as follows. This tests only whether the finite model is
zero-free (see the Thm 6.2 remark above).

| object | Euler product: finite model zero-free? | FE: χ modulus ≠ 1 off line? | off-line zeros of the finite-level toy |
|---|---|---|---|
| ζ | yes | yes | none for t ≥ C0 (Gonek Thm 6.2) |
| EP5/DH | no (sum of products) | yes | ≍ T (COMPUTED, DH) |
| DMV | yes | no FE, so no toy | n.a. |
| FK5 (genus 1) | yes | \|χ\| ≡ 1 | mechanism silent |
| genus g ≥ 2 FF objects | yes | \|χ\| = q^{(2g−2)(1/2−σ)} ≠ 1 | the toy would assert RH for *any* such object, including a fake that fails RH (bb). My earlier reason, "χ periodic in t", was not the operative one. |

The passage X → ∞ is the approximation statement ζ ≈ P_X in σ > 1/2 + C log log τ / log X.

**Obstruction O3 — GAP (corrected after review).** The pre-review text said "the FE is inert at the limit step". That
holds **only via Gonek's conjugation construction**, where |reflected/main| = |χ| exactly, so the χ term is negligible.
It is not a general fact about the FE in σ > 1/2.

- **The analytic model contradicts it** [bb, `r2_fe_term_size.py`; COMPUTED by the reviewer, not by me]. In
  A_X = P_X(s) + χ(s)P_X(1−s), the reflected term dominates on 20–46% of t ∈ [100, 600] (σ = 0.6–0.9), and the share
  grows with X. A_X for ζ's own product has 498 off-line zeros in 0.6 ≤ σ ≤ 0.95, t ≤ 500, at X = 50.
- **What survives** is KT14 applied to the *statement* ζ ≈ P_X(1 + o(1)):
  - that statement is FE-free;
  - it implies near-zero-freeness (Gonek's converse);
  - so by KT14 it cannot follow from the ingredients DMV shares (Euler product + (R) + (F) + density).
- **The FE does enter the available proof route.** Gonek's Thm 3.1, ζ = P_X Z_X(1 + O(·)), comes from the explicit
  formula (continuation, Hadamard product, hence the FE). The whole question is then pushed into Z_X ≈ 1, which is a
  statement about the zeros themselves.
- So "FE inert" is true of the statement and false of the proof route.

[Reading of Gonek Thms 3.1, 3.5, 5.1, 6.2 + PLAN KT14; the general "FE inert" claim is withdrawn]

### 3.3 Zilber–Pink proper

Zilber–Pink needs:
- a family of *special* subvarieties (torsion cosets here);
- a *subvariety* (or definable set) X whose intersections with special subvarieties of too-large dimension are
  controlled.

In our setting neither ingredient fits.
- γ is not algebraic. Its intersections with torsion cosets are points where (t log p) satisfies rational relations mod
  2π. These are Kronecker resonances and have nothing to do with zeros.
- The relevant "bad set" for ζ in 1/2 < σ < 1 is the set N_σ ⊂ T^∞ where the random Euler product Π(1 − ω_p p^{−σ})^{−1}
  fails to converge to a non-zero value.
  - That set has Haar measure 0: the random product converges a.s. and is a.s. non-zero by Kolmogorov's three-series
    theorem [PROVED, standard].
  - It is comeagre (Baire). [PROVED sketch, wording corrected: {sup_n |S_n| = ∞} for the partial sums S_n of
    Σ ω_p p^{−σ} is a dense G_δ contained in the divergence set, using Σ p^{−σ} = ∞]
  - It is not algebraic. T^∞ is infinite-dimensional, so no o-minimal or algebraic structure applies. (The pre-review
    word "non-definable" was a category error.)
  - Refinement (bb): an off-line zero at β puts the whole vertical line σ < β into N_σ. Classically, the Euler product
    converges in σ > 1/2 ⇔ RH.
- An off-line zero of ζ is a point of the Kronecker line that is non-generic for this observable.

**Obstruction O4 (no special geometry).** The only "special set" that separates ζ from EP5/DH is a null, comeagre
divergence locus in the infinite-dimensional torus T^∞, where no o-minimal or algebraic structure applies. The statement "the Kronecker line avoids it" is X1's genericity
formulation of the wall, not a Zilber–Pink instance. No known unlikely-intersection theorem applies to such sets.

[PROVED that this is the reduction; the claim "no theorem applies" is FROM MEMORY / search-negative]

---

## 4. Transcendence

- **Schanuel at a zero of a Dirichlet polynomial** [PROVED, assuming Schanuel's conjecture (SC)]. Take s ∉ Q. Then
  {log p_i} ∪ {s log p_i} are 2k Q-linearly independent numbers.
  - SC gives tr.deg Q(log p_i, s log p_i, p_i, p_i^{−s}) ≥ 2k.
  - The generators reduce to the 2k + 1 numbers log p_i, s, p_i^{−s}.
  - A zero of D with algebraic coefficients imposes one algebraic relation, D(z) = 0. That is allowed, so SC is
    *consistent* with the zero and says nothing about Re s.
  - Off-line zeros of ζ_N exist (§2), so no Schanuel-type statement can forbid off-line zeros of Dirichlet polynomials.
- **Re s = 1/2 is not visible to transcendence statements.** "σ = 1/2" means 1 − s = s̄. That condition uses complex
  conjugation, which is not part of (C, +, ·, exp) and is not preserved by the field automorphisms under which
  transcendence-degree conclusions are stated. Lower bounds on transcendence degree are "generic" conditions, and they
  cannot single out a real-codimension-1 locus. [SPECULATIVE in the sense of a meta-principle; I know no counterexample]
- **Known results on zeros.**
  - Linear independence of the ordinates γ over Q (LI) is conjectured (Wintner/Ingham; used by Rubinstein–Sarnak).
  - Whether any γ is irrational or transcendental is, as far as I know, open. [FROM MEMORY]
  - Neither bears on location.
- **Shapiro's conjecture** says that two exponential polynomials with infinitely many common zeros have a common factor.
  It is proved under SC by D'Aquino–Macintyre–Terzo (arXiv 1206.6747), and extended by D'Aquino–Fornasiero–Terzo.
  [CITED-ABS]
  - This is the only "finitely many zeros from transcendence" theorem I found. It concerns *common* zeros of two
    exponential polynomials.
  - The natural application would be D_N(s) and its FE-reflection. But the reflection χ(s)D_N(1 − s) is not an
    exponential polynomial, because χ is a Γ-ratio.
  - Even for the pair D_N(s), D_N(1 − s), common zeros are not off-line zeros of anything relevant.
  - So it does not apply. [PROVED that it does not apply directly]
- **Other model theory.** Zilber's exponential-sums paper (J. LMS 2002) and Bays–Kirby–Wilkie (Bull. LMS 2010, a
  Schanuel property for real powers x^λ, λ exponentially transcendental) are about *existence* and genericity of
  solutions. They are not about where solutions are located. [CITED-ABS]

---

## 5. What this establishes and what it does not

**Established** (elementary, unaudited):
1. ζ is not definable on unbounded-height sets, by oscillation in t (Padgett–Speissegger Thm 1(2): a single
   dominant exponential, Re > 2). It holds already where there are no zeros, so o-minimal counting cannot be applied to
   the unbounded direction.
2. The naive unlikely-intersection count over Dirichlet-polynomial models is polygon-blind (O2, HEURISTIC).
3. Gonek's conjugated model separates ζ from EP5/DH at finite level (Thm 6.2, plus my DH counts, which are
   Arb-certified). But it only tests whether the finite model is zero-free. The limit statement ζ ≈ P_X falls under
   KT14 (O3, GAP: "FE inert" holds only for the conjugated construction).
4. The Bohr dichotomy: *uniformly* almost periodic shadows of ζ cannot output "finitely many but some".

**Not established:**
- any new statement about ζ's zeros;
- any rung strictly between density and RH. Whether "finitely many" collapses to "empty" for ζ is RH-strength
  (§2.3), not a ladder simplification.

---

## 6. Verdict and proposed kill tests

**NO.** One proposed new kill test, in the reviewer's endorsed wording (verbatim):

> **KT15 (definability; uniform almost periodicity).**
>
> (a) A mechanism is dead if it requires ζ to be definable in an o-minimal structure on a set of unbounded imaginary
> part. The same holds for any function that, along such a set, has a non-constant uniformly almost periodic or
> dominant oscillating-exponential behaviour in t. Sources: Padgett–Speissegger Thm 1(2) for i-unbounded
> Ω ⊆ {Re > 2} in o-minimal expansions of R_{an*,exp}; the elementary oscillation argument for vertical lines in any
> o-minimal expansion of the real field.
>
> (b) Let f be holomorphic and **uniformly (Bohr) almost periodic** on an open vertical strip S, such as a Dirichlet
> polynomial, a finite Euler product in σ > 0, a finite-dimensional Bohr lift, or a finite sum of these. Then f has
> either no zeros in S or ≫T zeros, up to height T, in every closed sub-strip containing a zero. A mechanism that sees
> ζ only through such an f cannot output "finitely many but some".
>
> (b) does **not** extend to Besicovitch/Stepanov-almost periodic objects (ζ is B²-AP in σ > 1/2). It does not extend
> to non-AP approximants (P_X(s) + χ(s)P_X(1−s) at fixed X; or Gonek's conditional converse), and those can output
> "finitely many".

**Former KT16, folded into KT14 as a corollary** (no separate test):
- An approximation ζ = M_X(1 + o(1)) in a region, with M_X zero-free there, implies that ζ has finitely many zeros
  there (Gonek Thm 3.5 converse). It therefore falls under KT14.
- The demand "say where FE or integrality enters the approximation step" stands as part of KT14.
- The general claim "the FE is inert" is dropped.

**No OPEN hand-off.** The former F2 suggestion is RH-strength and circular (§2.3).

## Sources

- A. Padgett, P. Speissegger, Definability of complex functions in o-minimal structures, arXiv 2506.15119 (Theorem 1,
  read in HTML).
- S. M. Gonek, Finite Euler products and the Riemann hypothesis, Trans. AMS 364 (2012); arXiv 0704.3448 (§§5, 6, 11
  read).
- S. M. Gonek, H. L. Montgomery, Zeros of a family of approximations of the Riemann zeta-function, IMRN 2013 (abstract
  only: uses Dirichlet polynomials F_N, 100% of zeros on the line for N ≤ T^{o(1)}; not "all").
- A. Roy, K. You, arXiv 2411.08364 (abstract only).
- J. Heittokangas, Z.-T. Wen, arXiv 1908.09491 (abstract only).
- P. D'Aquino, A. Macintyre, G. Terzo, From Schanuel's conjecture to Shapiro's conjecture, arXiv 1206.6747 (abstract
  only).
- M. Bays, J. Kirby, A. Wilkie, Bull. LMS 42 (2010), arXiv 0810.4457 (abstract only).
- B. Zilber, Exponential sums equations and the Schanuel conjecture, J. LMS 2002 (abstract only).

## Review applied (2026-10-14)

Source: bb's review, `[auditor's tree]/review_wall2_X3/REVIEW_wall2_X3_2026-10-14.md`, as relayed by the lead with eight
instructions. The pre-review copy is `out/ominimal_prereview_2026-10-14.md`. The NO verdict is unchanged.

1. **O1 (§1.2).**
   - The Padgett–Speissegger mechanism is now described as the winding of the dominant term 2^{−w} (hence Re > 2) plus
     curve selection, not almost periodicity.
   - "Every o-minimal structure" is labelled as X3's own extension, valid for vertical lines.
   - The fundamental-domain paragraph is relabelled SPECULATIVE/FROM MEMORY.
   - §5 item 1 is updated to match.
2. **O2 (§3.1).**
   - The count is labelled HEURISTIC.
   - "Same for ζ/EP5/DH" is restricted to Dirichlet-polynomial models, with the note that ζ's Euler-product model has
     an empty zero locus.
   - The unnecessary Ax / Ax–Schanuel attributions are removed.
3. **O3 (§3.2), marked GAP.**
   - Gonek's ζ_X = P_X(s) + χ(s)·conj(P_X(s)) is stated with the weighted P_X.
   - Thm 6.2 is marked unconditional.
   - Thms 3.5/5.1 are marked as assuming RH, with the shape RH ⇒ (36) ⇒ finitely many. "Equivalent" is removed.
   - "FE inert" is restricted to the conjugation construction. The reviewer's analytic-model data are added (reflected
     term dominant on 20–46% of t ∈ [100, 600], growing with X; 498 off-line zeros to t = 500 at X = 50), attributed to
     the reviewer.
   - What survives is stated as KT14 applied to ζ ≈ P_X, and Thm 3.1's route is noted to use the FE.
   - Also corrected: the remark that Thm 6.2 needs only that P_X is nowhere zero, and the FK5 / genus ≥ 2 table row.
4. **§2.3.** The F2 hand-off "one off-line zero ⇒ ≫T" is withdrawn: with Selberg it would prove RH, so it is
   RH-strength and circular. The OPEN item in §6 is removed.
5. **O4 (§3.3).** "Non-definable" on T^∞ is removed as a category error. Null and comeagre are kept, the dense-G_δ
   wording is fixed, and bb's refinement is added.
6. **KT16** is folded into KT14 as a corollary. There is no separate test.
7. **Numerics (§2.2).**
   - The 0.6 ≤ σ cutoff is stated explicitly. I re-counted the omitted strip 0.5005 ≤ σ ≤ 0.6 (`out/strip_05_06.out`,
     COMPUTED, double precision): +34 for DH X = 13 (matching bb) and +86 for X = 50.
   - "Flat in T" is removed: the rates are not flat for X = 50 or X = 200, and are linear only asymptotically.
   - The plain-vs-weighted P_X difference is noted.
   - Recorded that bb reproduced the counts exactly and found `arb_fakes.count_offline` rigorous, with both
     certificates matching.
   - Also noted that validate.py is a one-box check, and that the §2.2b single-factor examples do not bear on the
     polygon.
8. **KT15** is replaced by bb's endorsed wording, verbatim (§6). §2.3's "Besicovitch-class limits" clause is deleted,
   and its scope is restricted to uniformly almost periodic shadows, with the A_X and Gonek-converse exceptions.

No numbers attributed to bb were re-run by me except the omitted-strip count in item 7.

