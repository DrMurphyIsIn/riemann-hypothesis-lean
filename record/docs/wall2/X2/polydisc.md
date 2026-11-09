# WALL-2 track X2: the wall seen from the infinite polydisc

2026-10-14. Flanking track X2 of WALL-2 (see `../PLAN.md`). This is research documentation, not progress on RH.
**conjecture1_proved = False.** Same-session AI work. It has had one independent AI review (bb,
`[auditor's tree]/review_wall2_X2/REVIEW_wall2_X2_2026-10-14.md`); the changes are applied and listed in "Review
applied" at the end. The pre-review copy is `out/polydisc_prereview_2026-10-14.md`.

Labels: PROVED (argument given here, elementary unless said otherwise), COMPUTED (script path),
CITED-READ (read in the source text, file in `refs/`), CITED-ABS (abstract or a secondary source only),
FROM MEMORY, CONJECTURED, SPECULATIVE.

Sources read are in `refs/` (pdf plus pdftotext `.txt`). WALL-1's copy of Lee 2012 was also read.

| file | what it is |
|---|---|
| `refs/nikolski2012` | N. Nikolski, *In a shadow of the RH: cyclic vectors of Hardy spaces on the Hilbert multidisc*, Ann. Inst. Fourier 62 (2012) 1601–1626 (full text, numdam) |
| `refs/danguo` | H. Dan, K. Guo, *The periodic dilation completeness problem: cyclic vectors in the Hardy space over the infinite-dimensional polydisk*, arXiv 1908.03113v2 (JLMS 103, 2021) |
| `refs/nevanlinna` | K. Guo, J. Ni, Q. Zhou, *Nevanlinna class, Dirichlet series and Szegő's problem*, arXiv 2201.01993v2 |
| `refs/noor1809` | S. W. Noor, *A Hardy space analysis of the Báez-Duarte criterion for the RH*, arXiv 1809.09577v4 (Adv. Math. 350, 2019) |
| `refs/wcs2111` | J. Manzur, W. Noor, C. Santos, *A weighted composition semigroup related to three open problems*, arXiv 2111.05398v2 (first page only read) |
| `refs/zfhp2606` | J. Manzur, W. Noor, G. Quintero, *A Hardy space approximation supporting zero-free half-planes for the ζ-function*, arXiv 2606.16097v1 (June 2026) |
| `refs/lattices` | arXiv 2511.18188, *On the cyclicity of dilated systems in lattices* (downloaded, **not read**) |
| `../../wall1/A/refs/1204.6297` | Y. Lee, *On the zeros of Epstein zeta functions*, Forum Math. 2014 (read for Borchsenius–Jessen) |

Not read: Hedenmalm–Lindqvist–Seip 1997, Bayart 2002, Queffélec–Queffélec's book, Neuwirth–Ginsberg–Newman 1970,
Borchsenius–Jessen 1948, Bagchi 2006, Báez-Duarte 2003, Diamond–Montgomery–Vorhauer 2006. Where I use them, it is
through the papers above, and I say so.

---

## 0. Verdict

**NO. The obstruction is named below and stated as kill test KT18 (renamed from KT15; KT15 is now the reconciled
definability/almost-periodicity test). There is one small OPEN item (§5.3).**

1. **The finite-n vs n = ∞ idea is wrong at the first step.** For the H²(D^∞) cyclicity problem the zero-set
   criterion is not special to finite n.
   - On the polydisc side, Euler products are the *easiest* case. A product of one-variable factors in disjoint
     variables is cyclic if and only if every factor is (Dan–Guo Thm 4.2; Hartman and Kozlov for multiplicative
     coefficients; CITED-READ).
   - So every Euler-product lift is cyclic and outer in H²(D^∞_2) at every shift c > 1/2 (review: SOUND; in degree 1
     this is already Nikolski Cor 3.7, "every reproducing kernel is cyclic"). That covers ζ, Dirichlet L-functions,
     the DMV Beurling systems (as formal lifts) and FF fakes alike.
   - The wall is not where infinitely many variables meet zeros. It is where the Kronecker curve κ(s) = (p^{−s})_p
     meets the half-plane where the lift is not defined.
2. **ℓ²-blindness (PROVED, elementary and essentially folklore, §2.2).** If a diagonal Hilbert space of Dirichlet
   series contains ζ_c(s) = ζ(s + c) and has a bounded evaluation at s0, then c + σ0 > 1. In ζ's own variable u = s + c,
   no such space evaluates ζ at a point with Re u ≤ 1; in the space variable the threshold is Re s0 ≤ 1 − c. The real
   content is simpler: in a diagonal space, bounded evaluation at s0 forces every element to converge absolutely at s0.
   - In particular ℋ² = H²(D^∞_2), and every ℋ^p, sees ζ only on Re s > 1.
   - This is the exact "+1/2" loss: ζ(s+c) ∈ ℋ^p needs c > 1/2, and ℋ^p evaluates only on Re s > 1/2.
   - The critical strip of ζ is never inside the space where the polydisc function theory lives. Nyman–Beurling,
     Báez-Duarte and Bagchi all have to use the non-diagonal space H²(C_{1/2}).
3. **The RH content in polydisc terms (PROVED, §2.3).** On D^∞_2 the lift of ζ splits as exp(ℓ(z))·E(z).
   - E is holomorphic, zero-free and harmless on D^∞_2.
   - ℓ(z) = Σ_p z_p is a linear functional that is unbounded on ℓ².
   - So RH is exactly the statement that ℓ∘κ = Σ p^{−s} plus log(s−1) continues holomorphically to Re s > 1/2.
   - All of H²(D^∞_2)'s structure concerns holomorphic functions *on* D^∞_2, and ℓ is not one. Moreover the
     automorphisms of D^∞_2 act transitively and preserve the cyclicity lattice (§2.4, PROVED sketch). The lift of a
     shifted Euler product is a reproducing kernel, and every reproducing kernel is equivalent to the constant 1.
4. **The polygon (§3, with a COMPUTED check).** The polydisc sees exactly two columns of the calibration polygon.
   - It sees the Euler product, as factorisation of the lift. EP5 and DH fail it: their lifts are sums of two
     products, and their Jensen functions are strictly convex. Their shifted lifts have zeros in D^∞_2 and are not
     cyclic **only for shifts c below a threshold**. For large c, EP5(s + c)/2 = 1 + small is zero-free and cyclic.
   - It sees (F), as density of the Kronecker line in the torus. FF fails it: the line closes up onto a
     one-dimensional subtorus of measure zero.
   - It does not see the functional equation (FE) or integrality.
   - DMV fails nothing that the polydisc can see. Its lift is a product of outer factors with Jensen function ≡ 0,
     exactly like ζ's.
   - **KT14 therefore refutes every purely polydisc mechanism for the empty step.**
   - Check: the Jensen function of the *random polydisc model* predicts the off-line zero densities of EP5 and DH
     computed independently by WALL-1/C (to T = 3000 and 10⁴):

     | σ0 | EP5 observed | EP5 predicted | DH observed | DH predicted |
     |---|---|---|---|---|
     | 0.7 | 0.1250 | 0.124–0.127 (bb: 0.1217 ± 0.003) | 0.0238 | 0.028 (bb: 0.0243 ± 0.0014) |
     | 0.8 | 0.0623 | 0.060–0.062 (bb: 0.0601 ± 0.002) | 0.0062 | 0.005–0.006 (bb: 0.0045 ± 0.0008) |
     | 0.9 | 0.0170 | 0.016 | | |

     This is Lee Thm 1.3 / Borchsenius–Jessen, i.e. the same content as WALL-1's Test J, in polydisc vocabulary. Its
     only use is to cross-validate track C's zero counts. It carries no weight on the empty step.

     The figures are zeros with Re > σ0, per unit height. The prediction is pre-asymptotic below σ ≈ 0.6.
   - For ζ the same function is ≡ 0, which gives density o(T) and nothing more.
5. **The P → ∞ limit (§4).** One thing survives the limit:
   - the truncations ζ_P → ζ converge in Besicovitch mean on every line σ > 1/2 (Lee Prop 2.3, CITED-READ);
   - the lifts converge in H²;
   - cyclicity, outerness and Jensen equality are preserved.

   Through Borchsenius–Jessen, what transfers to ζ is exactly **zero density o(T)**, which is the proved density
   half. Pointwise zero-freeness is lost because mean transfer is blind to sets of t of density zero. So the
   preserved statement is strictly weaker than RH. DMV satisfies it (CONJECTURED in DMV's range) and still has
   zeros.
6. **Known reformulations (§1).**
   - Nyman–Beurling, Báez-Duarte, Bagchi and Noor are RH-equivalent.
   - For the continuous-dilation version, equivalence follows from Beurling–Lax plus "no singular inner factor"
     (Nikolski's sketch, CITED-READ). That is a collapse in the sense of kill test 1: zero-freeness ⇔ cyclicity by
     general Hardy-space theory.
   - None of them is a *periodic* (H²(D^∞)) cyclicity statement. Nikolski says so explicitly: "in the RH we deal
     mostly with the DCP, and not with the PDCP".
   - The cleanest illustration of the wall: Noor/Dan–Guo prove unconditionally that (I − S)·span{h_k} is dense,
     while density of span{h_k} itself is RH. The polydisc proves the version with the factor (1 − z) attached,
     and RH is the removal of that factor. Reading that factor as "ζ's pole" is a heuristic gloss (SPECULATIVE): the
     Bohr transform is not multiplicative for ordinary multiplication by (1 − z) in H²(D).

7. **Negative control of the cyclicity face (§7, added at the lead's request; ARB plus COMPUTED).** I ran the same
   Bagchi/Báez-Duarte construction on the fakes, in an exact step-function form valid for any Dirichlet series.
   - **ARB:** d²_N(EP5) ≥ 0.012253 for *every* N. This comes from 13 Arb-certified off-line zeros of EP5 with
     t ≤ 100, via reproducing kernels.
   - **ARB:** d²_60(ζ) ≤ 0.011782 (bb's float value: 0.011488).
   - So the face separates ζ from EP5 at N = 60, rigorously at Arb level (not kernel), with a 4% margin. The zeros
     were certified by `telperion.arb_fakes`, which exists only on branch `wall2/telperion-fakes`, not on main. EPQ2 has floor 0.116864 (ARB); its d²_N plateaus near 0.585
     (COMPUTED).
   - DH's floor is only 0.000349 (ARB, 27 zeros). At reachable N, DH's d²_N tracks the GRH-believed L(s, χ₅)
     (0.0299 vs 0.0289 at N = 200, COMPUTED), so DH is not separable in practice.
   - Two structural facts (PROVED).
     - The Bagchi target 1/s is the reproducing kernel at s = 1, so for entire F the Bagchi normalisation gives
       d² ≡ 1. That is a normalisation artefact. EP5 has the same pole, so the ζ-vs-EP5 separation comes from zeros,
       not from the pole.
     - A finite rung certifies only a low-height zero-free region; it does not reach the line (KT13).
   - Telperion's own Báez-Duarte family is not an RH criterion: d²_N ≥ 1/2 − (ln 2)² ≈ 0.019547 for every N,
     unconditionally (review; §7.5).

**New kill test KT18 (Bohr-lift test), §5.2**, in the review's wording, verbatim:

> **KT18 (Bohr-lift test).** A mechanism for the empty step, formulated through the Bohr lift, is dead if every
> ζ-specific input it uses is either
> (a) a property of the shifted lift that is invariant under the Möbius automorphisms of D^∞_2;
> (b) invariant under coordinate rotations z_p ↦ e^{iθ_p}z_p (witness: θ_p ≡ π gives ζ(2s)/ζ(s), zero at s = 1); or
> (c) true for Haar-almost every base point of the Kronecker flow, as opposed to a statement singling out the base
>     point (the latter type includes strong recurrence, which is ≡ RH).
> KT18 can refute and never certify (as with KT14).

*Killed* (by (a)–(c) as restricted): Wintner/Hartman/Dan–Guo cyclicity of Euler-product lifts; outer-function and
Jensen-equality arguments; "product structure ⇒ cyclic"; the finite-n zero-set criterion pushed to n = ∞. *Not killed:*
Bohr–Landau o(T) and Bagchi/Voronin universality are consistent with (c), since neither claims the empty step.
Bagchi's strong-recurrence criterion is a base-point statement and is ≡ RH, so it is no mechanism.

---

## 1. Q1: the known H² and polydisc reformulations of RH, and which are collapses

### 1.1 The statements

- **Nyman 1950, Beurling 1955** (CITED-READ as restated by Nikolski 2012, §"Abridged story", p.1605–1606). With
  ρ(x) = {x} and φ(x) = ρ(1/x) on (0,1), RH ⇔ span_{L²(0,1)}{φ(tx) : t ≥ 1} = L²(0,1) ⇔ χ_(0,1) ∈
  span_{L²(0,∞)}{φ(tx) : t ≥ 1}.
- **Báez-Duarte 2003** (CITED-READ via Nikolski p.1606 and Noor Thm 1). The same holds with t ∈ N only. In ℓ²_ω
  form: 1 ∈ closure of span{r_k : k ≥ 2}, with r_k(n) = k{n/k} and weight 1/(n(n+1)).
- **Bagchi 2006** (CITED-READ via Manzur–Noor–Quintero, Thm 2.2). RH ⇔ E(s) = 1/s lies in the closed span of
  G_k(s) = (k^{−s} − k^{−1}) ζ(s)/s, k ≥ 2, in H²(C_{1/2}), the Hardy space of the half-plane Re s > 1/2.
- **Noor 2019** (CITED-READ, Thm 6, Thm 8, Thm 9). Set h_k(z) = (1−z)^{−1} log((1+z+…+z^{k−1})/k) in H²(D), and
  N = span{h_k}.
  - RH ⇔ 1 ∈ closure of N (Thm 6), and RH ⇔ N is dense (Thm 8).
  - Unconditionally, (I − S)N is dense (Thm 9).
  - The weighted composition semigroup W_n f(z) = (1 + … + z^{n−1}) f(z^n) satisfies T_n(I − S) = (I − S)W_n,
    where T_n f(z) = f(z^n) are the periodic dilations.
- **Dan–Guo 2020, Prop 6.6** (CITED-READ). For m ≥ 2, φ_m(z) = log(1−z^m) − log(1−z) − log m is T_n-cyclic.
  Proof: the Bohr transform of φ_m + log m is (ζ^{α(m)} − 1)ψ, with ψ = B(log(1−z)) cyclic. This strengthens Noor's
  Thm 9. Dan–Guo add: "if span{W_n h_2} is dense … then the Riemann hypothesis holds, although we have known that
  (I − S)span{W_n h_2} is dense".
- **Manzur–Noor–Quintero 2026** (CITED-READ).
  - Σ_k μ(k)G_k → E in H²(C_α) for every α > 1 (Thm 3.1, Cor 3.1).
  - For any α ≥ 1/2, E ∈ the closed span of {G_k} in H²(C_α) ⇒ ζ ≠ 0 on C_α (Prop 3.1).
  - Convergence for 1/2 ≤ α ≤ 1 is open. They give numerics only (s_n decreasing for α ∈ [0.90, 0.99]).

### 1.2 The polydisc (periodic) problem is a different problem

**The bridge** (CITED-READ, Nikolski Lemma 2.1, Cor 2.2; Dan–Guo §2.1).
- The Bohr transform U sends H²_0(D) onto H²(D^∞_2), with U(z^n) = ζ^{α(n)}.
- It intertwines the periodic dilations T_n with multiplication by the monomial ζ^{α(n)}.
- Hence the periodic dilation completeness problem (PDCP) is the same as cyclicity in H²(D^∞_2) under the
  coordinate shifts.
- D^∞_2 = ℓ² ∩ D^∞ is exactly the set of bounded point evaluations, with ‖k_λ‖² = Π(1−|λ_k|²)^{−1}.

**What is known about cyclicity in H²(D^∞_2)** (CITED-READ unless marked).

- *Necessary condition* (Beurling 1945; Nikolski §3): a cyclic function has no zeros in D^∞_2.
- *Polynomials*: Neuwirth–Ginsberg–Newman 1970 (and Kozlov) show that for polynomials, in any finite number of
  variables, this condition is also sufficient (CITED-READ as stated by Nikolski and Dan–Guo; primary not read).
  - So the brief's "known for n = 1, 2 and partially beyond" is a conflation, and it is wrong in both directions
    (review sharpening). For H²(D^n), polynomials are settled in every finite n (review: SOUND). For *general* H²
    functions only n = 1 is characterised: Dan–Guo l.140, cyclic vectors of H²(D^n) "are completely characterized
    only when n = 1". The two-variable results of Knese and of Bénéteau–Knese–Kosiński–Liaw–Seco–Sola concern
    Dirichlet-type spaces D_α, where zero-freeness on the *closed* polydisc and the boundary zero set matter
    (FROM MEMORY).
- *Finitely many variables, holomorphic near the closed polydisc*: cyclic ⇔ zero-free (Nikolski Thm 3.4, via
  Łojasiewicz). Dan–Guo Thm 3.1 extends this to the infinite polydisc algebra A_{R,∞}, R > 1.
- *Infinitely many variables*: no general criterion. Dan–Guo: "it seems impossible to give a universal criterion".
  A sharp example (HLS, Nikolski; CITED-READ via Dan–Guo p.4): F = 1 + Σ a_n ζ_n is cyclic iff Σ|a_n| ≤ 1. That is
  strictly stronger than zero-freeness on D^∞_2, which only needs ‖a‖_2-type control.
  - So zero-free ⇏ cyclic in D^∞_2, already for linear functions. This is the only genuine "n = ∞" phenomenon I
    found. It concerns sums, not products.

### 1.3 Kill test 1 classification

| statement | collapse? | why |
|---|---|---|
| Nyman–Beurling (continuous t) | **yes** | After Mellin–Fourier the closure is a translation-invariant subspace of H²(C_+). Its inner function has zeros at ζ's zeros and no singular factor (ζ is holomorphic on Re s = 1/2). Nikolski p.1606: "For our days, the proof is quite simple." Zero-free ⇔ cyclic by Beurling–Lax. |
| Báez-Duarte / Bagchi (t ∈ N) | equivalent to RH; the "⇐ RH" direction needs real work ("more involved reasoning", Nikolski) | The arithmetic content is that the discrete semigroup n^{−s} generates the same invariant subspace as the continuous one. That is a dilation-completeness fact, not a sign. Same verdict as kill test 1: the easy direction is point evaluation; the hard one is approximation theory, which transfers RH rather than proving it. |
| Noor Thm 6/8 | yes, unitarily equivalent to Báez-Duarte (Noor's own proof: "just Bagchi's result transferred") | |
| PDCP / H²(D^∞) cyclicity | **not an RH reformulation at all** | Nikolski: "Do not forget, however, that in the RH we deal mostly with the DCP, and not with the PDCP." |
| MNQ family Q(α): E ∈ the closed span of {G_k} in H²(C_α) | Q(1/2) ⇔ RH; Q(α) ⇒ quasi-RH(α); Q(α) holds for α > 1 | A rung family; see §4.3 |

---

## 2. Q2: Euler products in D^∞. Where the strip enters

### 2.1 "Euler product ⇒ cyclic" is a theorem, and it is cheap

- **Dan–Guo Thm 4.2** (CITED-READ, proof read, p.19–22). Let F_n be functions in mutually independent variables,
  and suppose Π F_n converges pointwise to a nonzero F ∈ H²_∞. Then F is cyclic ⇔ each F_n is cyclic.
  - Prop 4.1: convergence is equivalent to Π‖F_n‖ converging together with Π_{m>n} F_m(0) → 1.
  - The proof uses only ‖FG‖ = ‖F‖‖G‖ for independent variables.
- **Hartman / Kozlov** (CITED-READ as stated by Dan–Guo p.23). If F = Σ a_n ζ^{α(n)} has multiplicative
  coefficients, then F is cyclic ⇔ each local factor f_p = Σ_k a_{p^k} z^k is outer in H²(D).
- **Wintner 1944** (CITED-READ, Nikolski Cor 3.7–3.8). Σ k^{−a} z^k is T_n-cyclic for Re a > 1/2. Its lift is
  the reproducing kernel k_λ with λ = (p^{−a}), which equals Π_p (1 − λ_p ζ_p)^{−1}.

**Consequence (PROVED from the above).** Take any Euler product F(s) = Π_p Π_{j≤d}(1 − α_{p,j} p^{−s})^{−1} with
|α_{p,j}| ≤ 1 and a shift c > 1/2. Its shifted lift is a product of outer one-variable factors with
Σ_p p^{−2c} < ∞. So it is cyclic and outer in H²(D^∞_2). **GAP (review):** an earlier version added "and in every
H^p". Nikolski Cor 3.7 gives only *membership* in H^p (‖k_λ‖_p < ∞), not cyclicity. The claim is withdrawn; nothing
in this memo uses it.

The same holds for any Beurling system indexed by its generalised primes p_j, provided Σ p_j^{−2c} < ∞. That is
true for c > 1/2 whenever π_P(x) ≪ x, so it covers DMV. It also holds for function-field zeta functions (variables
indexed by places, radii q^{−c deg P}). The theorem therefore uses the product structure fully, and it is true for
fakes that violate RH. **So it is not, and cannot be, an "Euler product ⇒ zero-free in the strip" mechanism.**

### 2.2 ℓ²-blindness: where the strip does (not) enter

**Lemma 1 (PROVED).** Let 𝓗_ω be the completion of Dirichlet polynomials in the norm ‖Σ a_n n^{−s}‖² = Σ|a_n|²ω_n,
with ω_n > 0. This covers every Hilbert space of Dirichlet series in which the monomials n^{−s} are orthogonal,
for instance ℋ², weighted Bergman and Dirichlet-type spaces, and Bohr lifts with monomial weights. Suppose
f = Σ a_n n^{−s} ∈ 𝓗_ω and evaluation at s0 is bounded on 𝓗_ω. Then Σ|a_n| n^{−Re s0} < ∞.

*Proof.* Evaluation at s0 is bounded iff Σ n^{−2σ0}/ω_n < ∞, where the kernel has coefficients n^{−s̄0}/ω_n.
Cauchy–Schwarz then gives Σ|a_n|n^{−σ0} ≤ (Σ|a_n|²ω_n)^{1/2}(Σ n^{−2σ0}/ω_n)^{1/2}. ∎

*Corollary (PROVED).* No diagonal Hilbert space of Dirichlet series contains ζ(s + c), for any shift c, and has a
bounded point evaluation at a point s with Re s + c ≤ 1. Every element of such a space is "seen" only inside its
own half-plane of absolute convergence.

*The H^p version* (CITED-READ plus PROVED).
- Nikolski Cor 3.7: for λ ∈ D^∞_2, ‖k_λ‖_p^p = Π_s ‖(1 − λ_s z)^{−1}‖^p_{H^p(T)} < ∞, with factors
  1 + (p²/4)|λ_s|²(1 + o(1)).
- For independent variables, H^p norms multiply (Fubini). So ζ(s + c) ∈ ℋ^p iff Σ p^{−2c} < ∞ iff c > 1/2, for
  every 0 < p < ∞. (Review: the "only if" direction for p < 1 needs a word, since projections onto finitely many
  variables are not contractive for p < 1.)
- Point evaluations on ℋ^p are bounded exactly on Re s > 1/2 (Bayart; FROM MEMORY, not read).
- So ℋ^p sees ζ only on Re s > 1, for every p.

This is the same +1/2 loss that makes MNQ's Thm 3.1 need τ > 1/2. Their loss is μ(k)k^{−τ} ∈ ℓ² ⇔ τ > 1/2, the same
Cauchy–Schwarz step, not a citation of Lemma 1. MNQ's α > 1 result is itself trivial in substance, since
Σμ(k)k^{−s}ζ(s) = 1 converges absolutely there. MNQ's Thm 3.1 thus needs τ > 1/2 and therefore α = 1/2 + τ > 1 (CITED-READ, §3.1–3.2: the
operator M_τ goes from ℋ² to H²(C_{1/2+τ})).

**Where the strip enters.** Only through the Kronecker curve κ(s) = (p^{−s})_p:
- κ(s) ∈ D^∞_1 = ℓ¹ ∩ D^∞ iff Re s > 1;
- κ(s) ∈ D^∞_2 \ D^∞_1 iff 1/2 < Re s ≤ 1.

For Re s > 1 everything is classical Bohr theory:
- ζ(s) = F(κ(s)) pointwise, with F the lift;
- t ↦ ζ(σ+it) is uniformly almost periodic (σ > σ_u = 1);
- values on a line are dense in the values of F on the torus slice {|z_p| = p^{−σ}}, by Kronecker;
- the Birkhoff–Oxtoby transfer of means holds (Guo–Ni–Zhou §4.1, eq. 4.1, CITED-READ, for σ_u < 0 after shift).

For 1/2 < Re s ≤ 1, the point κ(s) is in D^∞_2 but ζ's lift Π(1 − z_p)^{−1} is not in any H^p, and the product
diverges at κ(s). ζ(s) there is an analytic continuation *along the curve*, not a value of a function on D^∞_2.

### 2.3 The RH content is one unbounded linear functional

**Lemma 2 (classical: Landau's log ζ = P + (holomorphic on σ > 1/2); proof written out here).** On D^∞_2 set E(z) = Π_p (1 − z_p)^{−1} e^{−z_p}. Then
log E(z) = Σ_p Σ_{k≥2} z_p^k/k converges absolutely and locally uniformly on D^∞_2: each term is
≤ |z_p|²/(1 − sup|z_p|), and sup|z_p| < 1 because z_p → 0. So E is holomorphic and zero-free on D^∞_2, and
for Re s > 1

  ζ(s) = exp(P(s)) · E(κ(s)),  P(s) = Σ_p p^{−s} = ℓ(κ(s)),  ℓ(z) = Σ_p z_p.

The right-hand factor E∘κ is holomorphic and zero-free on Re s > 1/2. Hence ζ has no zeros in Re s > 1/2 iff
log ζ continues holomorphically there (away from s = 1), iff **P(s) + log(s − 1) continues holomorphically to
Re s > 1/2**. ∎ (Precisely: (s − 1)ζ(s) is zero-free there iff P(s) + log(s − 1) has a single-valued holomorphic
continuation. Note that ℓ∘κ = P(s) only for Re s > 1.)

ℓ is the coordinate-sum functional. Its coefficient vector (1,1,1,…) is not in ℓ², so ℓ is unbounded on ℓ², is not
in H²(D^∞_2) (‖ℓ‖² = Σ 1), and is not defined off ℓ¹. Every theorem of H²(D^∞_2) function theory (§1.2, §2.1)
is about holomorphic functions on D^∞_2. **The RH-carrying object is not one.** The part that is a function on
D^∞_2, namely E, is zero-free for trivial reasons. This is the polydisc form of KT13: the ζ-specific information
sits in cancellation *across* primes, Σ_p p^{−s}, while the polydisc's product structure treats primes one at a
time.

### 2.4 Homogeneity: the polydisc sees no special point

**Lemma 3 (PROVED, sketch).** Let λ ∈ D^∞_2. For each coordinate let U_a f(z) = (1−|a|²)^{1/2}(1 − āz)^{−1}
f(φ_a(z)), with φ_a(z) = (a − z)/(1 − āz). This is unitary on H²(D) and maps 1 to the normalised kernel at a.

- ‖U_a 1 − 1‖² = 2 − 2(1−|a|²)^{1/2} ≈ |a|², so the infinite tensor product U_λ = ⊗_p U_{λ_p} converges strongly
  on H²(D^∞_2) when Σ|λ_p|² < ∞.
- U_λ conjugates M_{z_p} to M_{φ_{λ_p}(z_p)}. Since φ_a is an involution, holomorphic on a disc of radius
  1/|a| > 1, z is a uniform limit of polynomials in φ_a(z) and conversely. So U_λ preserves the lattice of
  shift-invariant subspaces and in particular preserves cyclicity.
- It sends k_λ/‖k_λ‖ to 1.

The shifted lift of any degree-one Euler product is a reproducing kernel k_λ with λ = (α_p p^{−c}) ∈ D^∞_2. So,
up to automorphisms of D^∞_2, ζ's lift, a Dirichlet L-function's lift, a twisted lift and DMV's lift are all the
constant function 1.

**Restriction (review: SOUND-BUT-OVERSTATED).** The lift k_λ *itself* determines λ = (p^{−c}), and hence ζ. What
is true is only this: no property **invariant under Aut(D^∞_2)** distinguishes them. Cyclicity, outerness,
zero-freeness on D^∞_2 and membership qualify. Jensen values log|F(0)| and H^p norms with p ≠ 2 are not obviously
invariant. "Every kernel is 1 up to automorphism" is a statement about transitivity. The ζ-information lives in the
point λ and in the curve κ, not in the orbit class. This is the reason behind KT18(a), as restricted.

**DMV.** The formal lift, with one variable per generalised prime, exists in H²(D^∞_2) after a shift c > 1/2 whatever
the arithmetic of the p_j, so Thm 4.2 and Lemma 3 apply verbatim. Q-independence of the log p_j is needed only for
the Bohr/Kronecker identification of the line with the torus (§3.1, the Jensen dictionary), and it remains
CONJECTURED/assumed.

---

## 3. Q3: the polygon in polydisc language

### 3.1 The map

| object | lift exists, frequencies | lift factors? | shifted lift cyclic/outer (c > 1/2) | Kronecker line in the torus | Jensen function φ(σ) on 1/2 < σ < 1 | RH |
|---|---|---|---|---|---|---|
| ζ | yes, log n, Q-independent log p | yes | yes (Wintner) | dense, uniquely ergodic | ≡ 0 | ? |
| EP5 = ζL₋₂₀ + L₋₄L₅ | yes (integer frequencies) | **no**: a sum of two products, which differ only at p = 2 and p ≡ 3, 7 (mod 20) (PROVED, local factors below) | **no** for 1/2 < c < Re ρ − 1/2 (cyclic for large c), where ρ is a zero with Re ρ > 1 (Davenport–Heilbronn 1936 via Lee p.4; CITED-READ second-hand): k-evaluation at κ(ρ − c) ∈ D^∞_2 vanishes | dense | strictly convex; c(σ1,σ2) > 0 (Lee Thm 1.3, CITED-READ) | fails |
| DH | yes | **no**: a1 Π(1−χ(p)z)^{−1} + a2 Π(1−χ̄(p)z)^{−1}, differing at p ≡ 2, 3 (mod 5) | no for shifts 1/2 < c < Re ρ − 1/2: DH has ≍T zeros in 1/2 < σ1 < σ2 < 1 + η, in particular in Re s > 1 (Saias–Weingartner 2009, Acta Arith. 140, 335–344; CITED-ABS via the review). Track C's file has none with Re > 1 up to t = 10⁴ (max σ = 0.898), which is consistent with η small. Cyclic for large c | dense | convex, nonlinear (COMPUTED below) | fails |
| DMV (θ > 1/2) | as a formal power series in variables indexed by generalised primes, yes. A torus model needs log p_j Q-independent (CONJECTURED/assumed; DMV's discretisation not read) | yes | **yes** (Σ p_j^{−2c} < ∞ for c > 1/2) | dense if Q-independent | ≡ 0 for every truncation. ≡ 0 in the limit wherever truncations converge in mean (CONJECTURED for α ≥ (1+θ)/2, matching Broucke's moment hypotheses) | fails at (1+θ)/2 |
| FK5 | over places | yes | yes | **collapsed**: z_P = w^{deg P}, a 1-dim subtorus of Haar measure 0 | per-factor mean 0, but mean convergence of truncations fails (WALL-1 A §3.2) | fails |
| true curves | over places | yes | yes | collapsed, as for FK5 | as for FK5 | holds (Weil) |

**EP5 local factors (PROVED).** EP5 = A + B, with A = ζ·L(χ₋₂₀) and B = L(χ₋₄)L(χ₅), as in WALL-1/C `core.py`.
The local factors agree:
- at inert p, where both are (1 − z²)^{−1};
- at split p with χ₋₄(p) = χ₅(p) = +1, where both are (1 − z)^{−2};
- at p = 5, where both are (1 − z)^{−1}.

They differ:
- at split p with χ₋₄(p) = χ₅(p) = −1 (p ≡ 3, 7 mod 20), where A_p = (1−z)^{−2} and B_p = (1+z)^{−2};
- at p = 2, where A_2 = (1−z)^{−1} and B_2 = (1+z)^{−1}.

So EP5's lift is C(z)·(U(z) + V(z)) with C a common product of outer factors. The non-factorisation lives on a set
of primes of density 1/4.

**Which fake fails which polydisc property.**
- EP5 and DH fail factorisation, and with it cyclicity and outerness of the lift.
- FF fakes and true curves fail density of the Kronecker line, which is (F). The lift is fine, but its
  almost-everywhere properties say nothing about a measure-zero subtorus.
- **DMV fails nothing visible on the polydisc.** Its failure is in the arithmetic of its frequencies (no FE, no
  integrality), and Lemma 3 makes that invisible to the lifted function.

So the polydisc sees the columns "Euler product" and "(F)" and is blind to "FE" and "integrality". By KT14 the
empty step must use FE or integrality, so no polydisc-internal mechanism can do it.

FE is not even expressible here: it relates κ(s) to κ(1 − s), and for Re s > 1/2 we have κ(1 − s) ∉ ℓ², i.e.
outside D^∞_2 (PROVED: Σ p^{−2(1−σ)} = ∞ for σ ≥ 1/2).

### 3.2 COMPUTED: the polydisc Jensen function predicts the fakes' strip zeros

**Dictionary** (CITED-READ, Lee 2012 Thm 3.1, restating Borchsenius–Jessen 1948 Thm 1, and Lee Prop 2.3). Suppose
the finite Euler-product truncations f_n converge to f in mean (index p > 0) in a strip. Then:
- φ_f(σ) = lim (1/T)∫ log|f(σ+it)| dt exists and equals lim φ_{f_n};
- the relative frequency of zeros in σ1 < Re s < σ2 is (φ′(σ2) − φ′(σ1))/2π, when φ′ is continuous;
- Lee Prop 2.3 proves the mean-square convergence for every Hecke L-function and every Epstein ζ, on [1/2, ∞].

Since f_n is a trigonometric polynomial in finitely many independent phases, φ_{f_n}(σ) = E_w log|F_n(p^{−σ}w)|.
This is the Jensen integral of the *lift* over the torus slice. For an Euler product it is 0 by harmonicity, so
ζ has φ ≡ 0 on σ > 1/2, which is density o(T) again (Lee §3.1 states φ_L ≡ 0).

**Script** `jensen_lift.py` (COMPUTED). It does a Monte Carlo of E log|U + V| over the torus. Primes ≤ P are
simulated exactly; the tail p > P is a complex Gaussian with the exact first-order covariance, using common random
numbers across the σ grid. Output is in `out/jensen_*.json` and `out/run_*.txt`, with M = 2·10⁵ samples, seeds 1
and 2. Observed counts are from WALL-1/C (`wall1/C/out/{EP5,DH}_zeros_all.csv`, T = 3000 for EP5 and
10⁴ for DH; WALL-1/C's numerics are themselves unreviewed). The table gives N(σ0, T)/T, the number of zeros with
Re > σ0, 0 < t < T, per unit height:

| σ0 | EP5 observed | EP5 predicted (P = 2·10⁴ + tail; seeds 1/2) | DH observed | DH predicted (same) |
|---|---|---|---|---|
| 0.55 | 0.2613 | 0.541 / 0.549 | 0.0531 | 0.266 / 0.266 |
| 0.60 | 0.2120 | 0.266 / 0.270 | 0.0458 | 0.098 / 0.099 |
| 0.70 | 0.1250 | 0.124 / 0.127 | 0.0238 | 0.0276 / 0.0284 (fixed code) |
| 0.80 | 0.0623 | 0.060 / 0.062 | 0.0062 | 0.0049 / 0.0059 (fixed code) |
| 0.90 | 0.0170 | 0.016 / 0.016 | 0.0000 | 0.0001 / 0.0007 |
| 1.00 | 0.0003 | 0.0005 / 0.0001 | 0.0000 | 0.0000 / 0.0005 |

Sanity checks:
- φ(1.6) = 0.6927 for EP5, against φ(∞) = log 2 = 0.6931, since a(1) = 2.
- φ(1.6) ≈ 0 for DH.

**Code fix (review).** The DH branch of `jensen_lift.py` swapped a1 and a2. With X = log(A/B), DH = B(a1 e^X + a2),
so the integrand is log|a1| + log|a2/a1 + e^X|. This is fixed, and DH was rerun (`out/run_DH_{main,seed2}_fixed.txt`;
the pre-fix script is `out/jensen_lift_prereview.py`). The DH columns above (0.55–0.60 and 0.90–1.00 rows are the
pre-fix runs; the fix moves them by less than the MC noise) and the 0.7/0.8 rows give the fixed values. The swap
exchanges the classes 2 and 3 mod 5 and does not change the asymptotic law.

**Independent check (review, bb's `jensen_spot.py` / `dh_spot.py`).** Using full random products, P = 2·10⁴, no
tail, and centred differences:
- EP5: ν(0.7) = 0.1217 ± 0.003, ν(0.8) = 0.0601 ± 0.002;
- DH: ν(0.7) = 0.0243 ± 0.0014, ν(0.8) = 0.0045 ± 0.0008.

bb's DH value at 0.7 matches the counts better than mine. Most of my DH gap is my own MC/tail noise.

**Reading.** This is Lee Thm 1.3 / Borchsenius–Jessen, the same content as WALL-1's Test J. Its only use is to
cross-validate track C's zero counts.
- For σ0 ≥ 0.7 the random polydisc model predicts EP5's off-line zero density within MC error (about ±0.003). For
  DH, my runs are within about 15–20%, and bb's within 2%. The DH formula is applied heuristically: Lee proves continuity of φ′ only for two-term
  combinations with one principal character.
- Near σ = 1/2 the asymptotic prediction is far above the counts at T ≤ 3000 and T ≤ 10⁴. The variance
  Σ_{p∈S} p^{−2σ} diverges as σ → 1/2, and at height ≤ T only primes up to a power of T are effectively
  equidistributed. Cutting the model at P = 300, 1000 or 3000 with no tail (`out/run_*_notail_*.txt`) gives
  0.23 / 0.26 / 0.29 for EP5 at σ0 = 0.55, which brackets 0.261. I read this as a pre-asymptotic effect
  (SPECULATIVE; it is not a theorem).
- What the check establishes: the polydisc's *averaged* data, the Jensen function of the lift over torus slices,
  is exactly the density data. It is nonzero for sums of Euler products and ≡ 0 for Euler products. It is the
  density half in polydisc clothing, quantitatively correct on the fakes.

---

## 4. Q4: the limit P → ∞

### 4.1 What is preserved (PROVED from CITED-READ inputs)

Let F_{σ,P}(z) = Π_{p≤P}(1 − p^{−σ}z_p)^{−1}, for σ > 1/2.

1. **H² convergence.** ‖F_σ − F_{σ,P}‖² = Σ_{n not P-smooth} n^{−2σ} → 0. Each F_{σ,P} is cyclic and invertible in
   H^∞, and the limit is cyclic (Dan–Guo Prop 4.1, Thm 4.2).
2. **Outerness / Jensen equality.** log|F(0)| = ∫ log|F*| is preserved, with both sides 0. Guo–Ni–Zhou Prop 2.17
   shows outer ⇔ Jensen equality in N_*(D^∞_1), and outer ⇒ zero-free on D^∞_2 (Cor 2.20).
3. **On the line.** ζ_P(σ+i·) → ζ(σ+i·) in Besicovitch B²: Lee Prop 2.3 with the trivial character gives
   limsup_T (1/T)∫_1^T |ζ − ζ_P|² ≪ p_n^{1−2σ+ε}. That proof uses the approximate functional equation, so FE does
   enter here, though Broucke-type mean values can replace it (WALL-1 A §1.3).
4. **Transfer.** By Borchsenius–Jessen, φ_ζ = lim φ_{ζ_P} = 0 on σ > 1/2. The zero frequency in every strip
   1/2 < σ1 < σ2 is 0, i.e. N(σ1, σ2; T) = o(T).

So the statement preserved in the limit is **zero density**, the proved density half. It is not equivalent to RH.

### 4.2 What is lost, and why it must be lost (as restricted by the review: for Haar-a.e. statements)

A statement about a B^p class, or a Haar-a.e. statement on T^∞, cannot see sets of t of density zero (PROVED,
trivially: changing a function on a density-zero set does not change its B^p class). Zeros come with neighbourhoods
of size ≍ 1/log t, so finitely many zeros, or o(T) zeros, are invisible to the transfer. "Density zero vs empty"
in polydisc language is therefore "**Haar-a.e. / Birkhoff-mean on T^∞ vs the single Kronecker orbit**". That is
exactly X1's genericity question. Infinitely many variables are not the cause: FF is a one-variable (circle) case,
and there the mean already sees everything.

DMV is the witness that nothing in the lift or its a.e. structure forces emptiness. Its lift is a product of outers
with φ ≡ 0, and it has zeros on 1 − a/log t (CITED-READ via WALL-1 A §1.3). The mean-convergence hypothesis for DMV
in α ≥ (1+θ)/2 is CONJECTURED here (Broucke assumes the needed moments).

### 4.3 The one statement that is "empty-type": MNQ's Q(α)

Q(α): E = 1/s lies in the closure of span{G_k} in H²(C_α).
- Q(α) ⇒ ζ ≠ 0 on C_α (MNQ Prop 3.1, CITED-READ).
- Q(1/2) ⇔ RH (Bagchi).
- Q(α) is proved for α > 1, by the ℋ² route with the +1/2 loss of Lemma 1.

The converse "quasi-RH(α) ⇒ Q(α)" is CONJECTURED, not checked. A naive mollifier argument diverges because of the
|t| growth of the tails, so it would need Bagchi's invariant-subspace argument in H²(C_α).

**SPECULATIVE reading.** H²(C_α) with weight |s|^{−2} sums all heights at once. Q(α) asks for one Dirichlet
polynomial D with ∫|Dζ − 1|²|s|^{−2} small on Re s = α, i.e. mollification uniform in height. Selberg's density
argument uses a mollifier of length T^θ that depends on T. So the density/empty wall reappears as "T-dependent
mollifier vs one mollifier for all heights".

This is not a polydisc statement: H²(C_α) is non-diagonal, which is why Lemma 1 does not block it. It belongs to
F2's ladder (quasi-RH rung) and to F1.

---

## 5. Verdict, kill test, open item

### 5.1 Verdict: NO

The infinite-polydisc formulation does not move the wall. Specifically:
- (i) the product structure is fully exploited by an elementary theorem (Dan–Guo Thm 4.2) that is true for
  RH-violating Euler products;
- (ii) diagonal function spaces see ζ only on Re s > 1 (Lemma 1);
- (iii) the RH content is the continuation of an unbounded linear functional along the Kronecker curve (Lemma 2),
  invisible to a function theory on D^∞_2 that is homogeneous (Lemma 3);
- (iv) the averaged data that *does* transfer through the limit P → ∞ is exactly the density half (§3.2, §4.1).

The question "is density zero vs empty a finite-n vs n = ∞ phenomenon?" gets the answer **no**. It is an
a.e.-vs-one-orbit phenomenon, and that is X1's question, not a polydisc function-theory question.

### 5.2 New kill test KT18 (Bohr-lift test; renamed from KT15)

The review's suggested wording, adopted verbatim:

> **KT18 (Bohr-lift test).** A mechanism for the empty step, formulated through the Bohr lift, is dead if every
> ζ-specific input it uses is either
> (a) a property of the shifted lift that is invariant under the Möbius automorphisms of D^∞_2;
> (b) invariant under coordinate rotations z_p ↦ e^{iθ_p}z_p (witness: θ_p ≡ π gives ζ(2s)/ζ(s), zero at s = 1); or
> (c) true for Haar-almost every base point of the Kronecker flow, as opposed to a statement singling out the base
>     point (the latter type includes strong recurrence, which is ≡ RH).
> KT18 can refute and never certify (as with KT14).

Notes:
- (a) is restricted to Aut(D^∞_2)-invariant properties because the lift itself determines ζ (§2.4). Thus restricted,
  Dan–Guo and Nikolski witness it: all shifted degree-1 lifts are cyclic, including DMV's.
- (b) is KT6, with the witness w_p ≡ −1: Π(1 + p^{−s})^{−1} = ζ(2s)/ζ(s), which has a zero at s = 1.
- (c) is restricted to Haar-a.e. statements. The earlier justification, "a.e./mean statements yield at most o(T)",
  was false as a general principle. Bagchi's strong recurrence ⇒ RH is a true implication whose input is a
  base-point-specific, self-referential positive-density statement.
- Run it on DMV (must fail), on EP5/DH (the lift must be non-factoring at the relevant shifts), and on FK5 (the
  Kronecker subtorus has measure zero).

### 5.3 OPEN (small, not this track's mainline)

Is Q(α) ⇔ "ζ ≠ 0 on C_α" for 1/2 < α < 1? That is, does Bagchi's invariant-subspace argument run in H²(C_α)?

- If yes, MNQ's numerics are a numerical probe of quasi-RH and nothing more.
- If the ⇐ direction fails, Q(α) would be a rung strictly above quasi-RH(α).

This is a literature/approximation-theory check for F2, roughly 1 day; I did not do it. It cannot by itself pass
KT14: Q(α) is a statement about ζ alone, and its proof route for α > 1 (§2.2) works equally for DMV wherever DMV's
Dirichlet series lives in ℋ².

---

## 6. Caveats and checks for bb

1. Lemma 3's tensor-product unitary is a sketch. Convergence of ⊗U_{λ_p} and preservation of the invariant-subspace
   lattice are standard in one variable. Please check that the infinite-product version has no subtlety
   (strong convergence on polynomials plus uniform boundedness).
2. "ℋ^p point evaluations are bounded exactly on C_{1/2}" (Bayart) is FROM MEMORY. Lemma 1 itself (the diagonal
   case) does not depend on it.
3. DMV's lift: whether the discrete DMV primes have Q-independent logarithms, and whether their truncated Euler
   products converge in mean for α ≥ (1+θ)/2, are both unchecked (CONJECTURED). KT18(a) does not need either:
   Lemma 3 only needs Σ p_j^{−2c} < ∞.
4. The DH Jensen prediction uses Borchsenius–Jessen's formula without a proof that φ′_DH is continuous. EP5 is
   covered by Lee Thm 1.3 (h = 2).
5. The near-1/2 mismatch in §3.2 is attributed to finite height. That is SPECULATIVE.
6. The Neuwirth–Ginsberg–Newman, HLS, Hartman, Kozlov, Beurling 1945, Wintner and Bagchi results are used as stated
   in Nikolski, Dan–Guo, Noor and MNQ. The primaries were not read.
7. `refs/lattices.pdf` (arXiv 2511.18188) was downloaded but not read. Its title suggests multiplicative-sequence
   cyclicity results that may refine §2.1. They cannot change KT18(a), which only needs the product theorem.

---

## 7. Addendum: the Báez-Duarte / Bagchi face on the fakes (negative control, Telperion)

Added 2026-10-14 at the lead's request ("use Telperion; run the same Báez-Duarte construction on EP5/DH as a negative
control"). Trust labels: ARB means interval arithmetic (python-flint) plus telperion's Arb-certified zero boxes; it is
not a kernel theorem. KERNEL: none in this section, since Lean builds are out of scope this round.

### 7.1 One construction for any Dirichlet series (PROVED)

Let F = Σ a_n n^{−s} and A(y) = Σ_{n≤y} a_n.

- Suppose A(y) = Ry + Δ(y) with ∫_1^∞ Δ(y)² y^{−2} dy < ∞, where R is the residue at s = 1 (R = 0 for entire F).
  Then F(s)/s − R/(s−1) is the Mellin transform of h(x) = (A(1/x) − R/x)·χ_(0,1)(x), which lies in L²(0,1).
- A direct computation gives the following. The Bagchi functions G_k(s) = (k^{−s} − k^{−1}) F(s)/s, k ≥ 2, are
  the Mellin transforms of ψ_k(x) = A(1/(kx)) − k^{−1}A(1/x) on (0,1); the R-terms cancel exactly. The target
  E(s) = 1/s is the transform of χ_(0,1).
- Substitute y = 1/x. All the functions are constant on [n, n+1), so by Plancherel

  d²_N(F) = min_c Σ_{n≥1} w_n (1 − Σ_{k=2}^N c_k ψ_k(n))²,  w_n = 1/(n(n+1)),  ψ_k(n) = A(⌊n/k⌋) − A(n)/k.

- For ζ, ψ_k(n) = −{n/k}. This is exactly **Bagchi 2006, Thm 2** (H²(C_{1/2}) form; Thm 1 is the ℓ²_ω form and
  Thm 7 the L²(0,1) form), with **both directions proved** there: for ζ, d²_N → 0 ⇔ RH. That paper (Proc. Indian Acad.
  Sci. 116 (2006) 137–146, arXiv:math/0607733) was read in full by the reviewer and is CITED via the review here. It
  is also Noor Thm 1 (CITED-READ). Check: N = 2 gives exactly 1 − ln 2 = 0.306853, since odd n carry {n/2} = 1/2 and
  Σ_{n odd} 1/(n(n+1)) = ln 2.
- G_k ∈ H² for EP5 needs ∫Δ²y^{−2} < ∞. That follows from the classical ellipse lattice-point bound Δ = O(y^{1/3}),
  which is asserted here and not written out.
- **The normalisation is tied to the pole; the discriminating content is the zero set** (PROVED; rewritten per
  review). E = 1/s is the reproducing kernel k_1 of H²(C_{1/2}) at s = 1, so ⟨G_k, E⟩ = G_k(1).
  - Bagchi's k^{−1} subtraction exists to cancel ζ's pole, so that G_k ∈ H². For F regular at 1 it makes the target
    orthogonal to the span by construction, so d²_N ≡ 1 whatever the zeros do (COMPUTED: DH gives 1.000000). That is
    a normalisation artefact, not a property that distinguishes ζ.
  - For entire F I therefore use the "plain" variant G_k = k^{−s}F(s)/s, k ≥ 1, i.e. ψ_k(n) = A(⌊n/k⌋). It shows the
    same zero-floor mechanism.
  - EP5 and EPQ2 have the same simple pole at s = 1 as ζ. So the pole contributes nothing to separating ζ from them;
    all of that separation comes from their zeros (§7.2). The link to KT13 is interpretive only.

### 7.2 The certified floor (PROVED argument; ARB numbers)

Suppose F(ρ_i) = 0 with Re ρ_i > 1/2. Then every element of the span vanishes at ρ_i, so it is orthogonal to the
kernels k_{ρ_i}(s) = 1/(s + ρ̄_i − 1). For any fixed vector v,

  d²_N(F) ≥ |Σ v̄_i/ρ_i|² / (v*Kv),  K_ij = 1/(ρ_i + ρ̄_j − 1),

uniformly in N, in both the Bagchi and the plain variant.

Script `bd_floor_arb.py`, run in track T's environment. Each zero from WALL-1/C is enclosed in a box of half-width 10⁻⁹
that `telperion.arb_fakes.certify_zero_box` certifies to contain exactly one zero (segment-enclosure winding,
rechecked at 1.5× precision). The quotient is then evaluated in Arb with the zeros as balls covering the boxes.
Sidecars: `out/bd_floor_{EP5_T100,EPQ2_T100,DH_T1000}.cert.json`.

| object | certified zeros used | floor, all N (ARB) | float bound with all WALL-1/C zeros (COMPUTED, `bd_kernel_bound.py`) |
|---|---|---|---|
| EP5 | 13 (t ≤ 100) | **d²_N ≥ 0.012253** ([0.012253493 ± 7e-11]) | 0.01422 (784 zeros, t ≤ 3000) |
| EPQ2 | 12 (t ≤ 100) | **d²_N ≥ 0.116864** | 0.12070 (622 zeros) |
| DH | 27 (t ≤ 1000) | **d²_N ≥ 0.000349** | 0.00038 (531 zeros, t ≤ 10⁴) |

### 7.3 The curves (COMPUTED, `bd_fakes.py`, Y = 10⁶; outputs `out/bd_*_Y1000000_N200.json`)

| object | variant | N = 2 | 7 | 20 | 60 | 100 | 200 |
|---|---|---|---|---|---|---|---|
| ζ | Bagchi | 0.30685 | 0.02439 | 0.01654 | 0.01149 | 0.01020 | 0.00893 |
| ζ_K = ζ·L(χ₋₂₀) (Euler product, matched to EP5) | Bagchi | 0.5355 | 0.1883 | 0.1627 | 0.1183 | 0.1102 | 0.1004 |
| EP5 | Bagchi | 0.8902 | 0.4043 | 0.3122 | 0.2433 | 0.2222 | 0.2120 |
| EPQ2 | Bagchi | 0.8767 | 0.6284 | 0.5951 | 0.5882 | 0.5868 | 0.5854 |
| L(χ₅) (real, conductor 5, matched to DH) | plain | 0.7196 | 0.1692 | 0.0826 | 0.0459 | 0.0333 | 0.0289 |
| L(χ₋₄) | plain | 0.2146 | 0.0526 | 0.0361 | 0.0293 | 0.0261 | 0.0232 |
| DH | plain | 0.1461 | 0.0604 | 0.0469 | 0.0361 | 0.0338 | 0.0299 |

Validation and caveats:
- For ζ, d²_200 = 0.00893. The Báez-Duarte–Balazard–Landreau–Saias asymptotic (2 + γ − log 4π)/log N gives
  0.0087 at N = 200 (constant FROM MEMORY).
- ζ and DH have bounded ψ, so the truncation error per Gram entry is < (1 + 1/k)²/Y.
- EP5's Δ is unbounded. Changing Y from 10⁶ to 4·10⁶ moves d²_100 from 0.22219 to 0.22255.
- Condition numbers are ≤ 10⁵, and no eigen-directions were dropped.

### 7.4 The separation, and what it means

**ARB, `bd_zeta_upper_arb.py`, sidecar `out/bd_zeta_upper_N60_Y200000.cert.json`.** The method:
- fix c (dyadic rationals from the float optimum);
- sum the head n ≤ 2·10⁵ exactly (integer numerators, Arb summation);
- bound the tail by sup f/(Y+1), using sup f ≤ 59.16 from 0 ≤ {n/k} ≤ (k−1)/k.

The result is d²_60(ζ) ≤ 0.011782 (head 0.01148599, tail ≤ 2.96·10⁻⁴). So, Arb-certified:

  **d²_60(ζ) ≤ 0.011782 < 0.012253 ≤ inf_N d²_N(EP5).**

The cyclicity face separates ζ from EP5 at N = 60. It also separates ζ from EPQ2 at N = 3 (0.0957 < 0.1169;
COMPUTED for ζ, ARB for the floor).

How to read this:
1. It is the **easy direction** of the criterion, point evaluation at zeros. The floor exists because EP5 has
   off-line zeros, and the finite-N value of ζ is small because ζ has no low off-line zeros. Conversely
   (PROVED from §7.2 with one conjugate pair), d²_N(ζ) ≤ U excludes zeros ρ whose **exact** pair bound
   B(ρ) = e*K^{−1}e over {ρ, ρ̄} exceeds U.
   - The earlier formula 2(2σ−1)/|ρ|² dropped the cross-kernel term 1/(2ρ−1) and over-claimed a thin sliver (review:
     SOUND-BUT-OVERSTATED).
   - At σ = 1 and U = 0.011782 the true boundary is |ρ| = 13.0096 (COMPUTED by root-finding on the 2×2 formula;
     it agrees with the review). The earlier claim was 13.029.
   - The region labelled PROVED is therefore {ρ : B(ρ) > U}, e.g. |ρ| < 13.0096 at σ = 1. The single-zero
     (2σ−1)/|ρ|² > U is a safe, smaller sub-region.
   - Either way this is far below the first zero at height 14.13, and σ = 1 is classically zero-free.
   **A finite rung of this face is a low-height RH verification, as the Weil-window rungs are (paper E15).** It does
   not reach the line (KT13), and it does not say why ζ has no such zeros.
2. **DH is out of practical reach.** Its floor 0.000349 sits far below every reachable d²_N. At N = 200 DH is at
   0.0299 against L(χ₅)'s 0.0289. If d²_N ≈ C/log N with C ≈ 0.15 (fitted to L(χ₅); SPECULATIVE), reaching
   DH's floor would need N ≈ e^{430}. KT11 (exactness) in this face: the zero-induced floor shrinks like
   (2σ−1)/t², so a fake whose first off-line zero is high is indistinguishable at every computable N.
3. The matched pairs order as expected: ζ < ζ_K < EP5 < EPQ2 and L(χ₋₄) < L(χ₅) ≈ DH. But the finite-N values of the
   true Euler products (ζ_K at 0.10, L(χ₅) at 0.029) are themselves far from 0 and decreasing slowly. Only the
   certified floor is diagnostic, never the curve.
4. **Polydisc remark.** None of this uses the H²(D^∞) structure. H²(C_{1/2}) is a non-diagonal space, which Lemma 1
   permits; this is the "DCP, not PDCP" side, consistent with §1.3. So the addendum does not change the verdict: the
   working RH-face lives outside the polydisc, and on the fakes it sees exactly their zeros (the Euler-product
   column), as §3 predicts.

### 7.5 Notes for track T on the frozen Telperion Báez-Duarte example (not changed; that repo is read-only for X2)

Both flags below were CONFIRMED by the review (`[auditor's tree]/review_baez_duarte/`).

- **Flag (a): the frozen bounds are valid but loose.** `examples/baez_duarte/lean/BaezDuarte.lean` gives
  U_N = 0.5157, 0.3773, 0.3129, 0.2695, 0.2702, 0.2890 for N = 2..7. These are not monotone, although the docstrings,
  README and test say "DECREASING".
  - The review shows the bounds are valid but 2.8–5.8× loose.
  - The true values of Telperion's quantity are monotone: 0.181, 0.083, 0.069, 0.055, 0.055, 0.050.
  - Causes: the [0, δ] tail bounded by the full δ = 1/(4N), weighted by the coefficient products; and c solved on
    enclosure midpoints that include the tail inflation (e.g. c₂ = 1.3885 against the optimum 1.4671).
- **Flag (b): Telperion's variant is not an RH criterion.** The review confirms this, and it is worse than I said.
  - Telperion's family {1/(kx)}, 2 ≤ k ≤ N, in L²(0,1) drops the −k^{−1}{1/x} term of Báez-Duarte/Bagchi.
  - On (1/2, 1), {1/(kx)} = 1/(kx) for k ≥ 2, so every element of the span equals C/x there.
  - Hence d²_N ≥ dist²_{L²(1/2,1)}(1, span{1/x}) = 1/2 − (ln 2)² ≈ **0.019547 for every N, unconditionally**
    (PROVED, elementary; the review's argument, checked here).
  - So "RH ⇔ d²_N → 0" is **FALSE** for Telperion's variant: "RH ⇒ → 0" fails, and "→ 0 ⇒ RH" is vacuous.
  - This replaces my earlier "RH ⇒ → 0 not checked".
  - The right comparison at N = 2 is: Bagchi 0.3069; Telperion true value 0.1814; Telperion frozen bound 0.5157.
  - The review recommends switching the family to Bagchi's g_k (X2's ℓ²_ω form), correcting the README row and
    registry island, and adding the 0.0195 floor as a negative-control test.
- `telperion psd` was not needed. The floor is a Cauchy–Schwarz quotient for one fixed v, so it needs no PSD
  certificate. The upper bound is a single explicit Q(c).


---

## Review applied (2026-10-14)

Independent AI review by session bb: `[auditor's tree]/review_wall2_X2/REVIEW_wall2_X2_2026-10-14.md`.
The NO verdict stands. The pre-review copy is `out/polydisc_prereview_2026-10-14.md`. Changes:

1. **Kill test renamed KT15 → KT18.** KT15 is now the reconciled definability/almost-periodicity test. The KT18 text
   in §0 and §5.2 is the review's suggested wording, verbatim:
   - (a) is restricted to Aut(D^∞_2)-invariant properties;
   - (b) is kept, with the witness z_p ↦ −z_p sending ζ to ζ(2s)/ζ(s), which vanishes at s = 1;
   - (c) is restricted to statements true for Haar-a.e. base point. Bohr–Landau and Bagchi/Voronin are not killed, and
     strong recurrence (≡ RH) is a base-point statement.
2. **Dan–Guo Thm 4.2** is marked SOUND in H²(D^∞_2). Each Euler factor satisfies its hypotheses exactly when c > 1/2,
   and in degree 1 this is Nikolski Cor 3.7.
   - "Cyclic in every H^p" is withdrawn as a GAP (§2.1): Nikolski gives membership only.
3. **EP5/DH non-cyclicity** now depends on the shift c: they are non-cyclic below a threshold and cyclic for large c
   (§0.4, §3.1).
   - DH zeros in Re s > 1 are no longer "open": Saias–Weingartner 2009 gives ≍T of them (CITED-ABS via the review).
4. **"(1 − z) = ζ's pole"** (Noor/Dan–Guo) is labelled a heuristic gloss, SPECULATIVE (§0.6).
5. **NGN** is marked SOUND for polynomials at every finite n. Added: for general H² functions only n = 1 is
   characterised (Dan–Guo) (§1.2).
6. **Lemma 1** is marked elementary/folklore, with the condition c + σ0 > 1. The headline is restated in ζ's own
   variable. The ℋ^p "only if" for p < 1 is flagged. The MNQ "precisely why" is softened to "the same +1/2 loss",
   noting that MNQ's α > 1 result is trivial in substance (§0.2, §2.2).
7. **Lemma 2** is credited as classical (Landau), with the precise (s − 1)ζ form and the note that ℓ∘κ = P only for
   Re s > 1.
   - **Lemma 3** is restricted to Aut-invariant properties, since the lift itself determines ζ.
   - DMV lifts formally; only the Kronecker identification needs Q-independence (§2.4).
8. **Jensen prediction** is labelled as Lee Thm 1.3 / Borchsenius–Jessen, the same content as Test J, useful only to
   cross-validate track C.
   - The DH a1/a2 swap in `jensen_lift.py` is fixed and DH rerun: 0.0276/0.0284 at σ0 = 0.7 and 0.0049/0.0059 at 0.8,
     essentially unchanged.
   - The reviewer's values are reported: EP5 ν(0.7) = 0.1217 ± 0.003, ν(0.8) = 0.0601 ± 0.002; DH ν(0.7) =
     0.0243 ± 0.0014 (§0.4, §3.2).
9. **§4.2's "a.e. transfer is blind"** argument is restricted to Haar-a.e. statements, consistent with KT18(c).

### Review of §7 applied (2026-10-14)

Independent AI review by bb: `[auditor's tree]/review_baez_duarte/REVIEW_baez_duarte_2026-10-14.md`. The
verdict is SOUND for the construction, and the EP5/EPQ2/DH floors reproduce independently (mpmath, 30 digits). The
pre-change copy is `out/polydisc_pre_bdreview_2026-10-14.md`. Changes:

10. §7.1 now cites **Bagchi 2006 Thm 2** as the construction, with both directions proved. Added the 1 − ln 2 check
    at N = 2 and the lattice-point remark for G_k ∈ H² for EP5.
11. Noted (§0.7) that `telperion.arb_fakes`, which certified the zero boxes, exists only on branch
    `wall2/telperion-fakes`, not on main.
12. The ζ-vs-EP5 separation is now stated as rigorous at **Arb level, not kernel, with a 4% margin**. Added the
    reviewer's float value d²_60 = 0.011488.
13. The exclusion region is corrected (§7.4.1). The 2(2σ−1)/|ρ|² formula dropped a cross-kernel term. The exact pair
    bound gives the boundary |ρ| = 13.0096 at σ = 1, not 13.029, so the PROVED region is shrunk accordingly.
14. Pole-keying is rewritten (§0.7, §7.1). d² ≡ 1 for entire F is a normalisation artefact, and EP5 has the same
    pole, so the ζ-vs-EP5 separation comes from zeros.
15. §7.5 is updated:
    - Flag (b) is CONFIRMED and worse: Telperion's variant has d²_N ≥ 1/2 − (ln 2)² ≈ 0.019547 for every N, so
      "RH ⇔ d²_N → 0" is false for it.
    - Flag (a): the frozen bounds are valid but 2.8–5.8× loose. The true values are monotone (0.181, 0.083, 0.069,
      0.055, 0.055, 0.050).

### DH model values: systematic offset, unresolved, not material (bb, 2026-10-14)
- **Finding:** in two tracks, the DH model values from this session exceed both the independent model and the observed
  density, by 15–30%.
  - WALL-1 B: about 30% above bb's model.
  - WALL-2 X2: ν(0.7) = 0.0276–0.0284, against bb's 0.0243 ± 0.0014 and the observed 0.0238 (wall1/C).
- **Cause:** not identified. Candidates are the Gaussian prime tail and the DH coefficient/phase normalisation.
- **Consequence:** DH model values are not quoted as results. No further work unless a verdict comes to depend on them.
