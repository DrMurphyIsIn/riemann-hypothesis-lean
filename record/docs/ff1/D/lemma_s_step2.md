# Lemma S, step 2: the single-orbit square on compact character-twisted models (FF-1 track D, 2026-10-17)

Lead's instruction (2026-10-17, after PLAN.md Addendum 3: the e9 session is closed, Lemma S is ours): run Lemma S step 2
as laid out in compare.md §7, on the statement corrected by bb's REVIEW_D D7 ("for D nef" restored; claim (2) restored;
"non-circular", not "decidable"; neither model exists yet; test the DEPRIORITISED / ζ-blind prediction). AI work, not
reviewed. conjecture1_proved = False. Nothing here is progress on RH. Exact rationals throughout; the zeros of ζ are
never used. No Lean built. Scripts and outputs: `ff1/D/out/step2/` (md5s in §10).

Labels: PROVED (argument written here or in a cited source, at the level of rigour of CC 1603.03191 §5) / COMPUTED
(exact arithmetic, reproducible) / CITED-READ / CITED-SECOND / CONJECTURED.

## 0. Result in one paragraph

On the compact single-orbit square X_p = (ℝ*₊)²/(p^ℤ)², a Frobenius twist by a character of (p^ℤ)² is the only twist on
record (LEMMA_S_STEP1:36–38). For every such character, the graph classes Γ_μ become Cartier-ready but at least one of the
two fibre classes ξ₀, ξ₁ loses its coefficient by the same monodromy argument that killed the graphs in step 1 (§3, PROVED
for supports in general position). So the statement Lemma S asks about, on span{ξ₀, ξ₁, Γ_r}, is not posable on any
compact character-twisted model. On the one twist that keeps ξ₀ (a = 1), the twisted square is isomorphic to the
untwisted X_p in the chart (t, s) = (λ₂/λ₁, 1/λ₁), with the graphs turned into fibres of the second factor (§4, PROVED).
There the Dim_ℝ-growth pairing is exactly computable in shape: Γ_μ·Γ_ν = 0, ξ₀·ξ₀ = 0, and ξ₀·Γ_μ grows linearly in μ
(§5–6; PROVED lower bounds, COMPUTED checks). It has rank 2 and signature (1, 1) on span{ξ₀, Γ_r}: the Hodge index holds
trivially and the graph span is degenerate. This confirms the ζ-blind prediction of ASSESSMENT_RH:1319–1321 on compact
models, by a sharper mechanism than the one predicted: not "moduli only" but "all graphs become parallel fibres". The
mixed-area pairing of step 0 and the topological pairing are both excluded on these models (§6). Step 2 cannot separate ζ
from DH and does not try to (§8). The cylinder Y_p is not treated: it has no compactification on record (§2).

## 1. The statement under test, as the record has it

**g8_cc_square.md:180–189, verbatim.**

> **Lemma S (2-dimensional type-II Riemann-Roch on the single-orbit square).**
> - *Setup.* Let X_p = (ℝ*₊)²/(p^Z)². Its structure sheaf is the sheaf of continuous convex piecewise-affine functions
>   with gradients in H_p², invariant under (λ₁,λ₂) ↦ (pλ₁,λ₂) and (λ₁,pλ₂). Define the sheaf of fractions K_p and
>   Cartier divisors K_p^×/O_p^× as in 1603.03191 Prop 5.2.
> - *Sections and dimension.* H⁰(D) = {f ∈ K(X_p) : D + (f) ≥ 0}. ‖f‖_p = max over points of |∇f|_p/λ, componentwise as
>   in Def 5.14. Dim_R H⁰(D) := lim_{n→∞} p^{−2n} dim_top H⁰(D)^{p^n}.
> - *Claim.* For D in span_Z{ξ₀, ξ₁, Γ_r : r ∈ Q_{>0}}, with Γ_r = {λ₂ = rλ₁} Cartier and ξ_j the fibres:
>   1. the limit exists, and Dim_R H⁰(nD) = ½ n² q(D) + O(n) for D nef, for an explicit quadratic form q;
>   2. Dim_R H⁰(D) + Dim_R H⁰(−D) ≥ ½ q(D) for all such D;
>   3. q is identified. It is either the topological form, Γ_r·ξ₁ = 1, or CC's real-degree form, Γ_r·ξ₁ = r.

**What step 1 did to it (LEMMA_S_STEP1:6–12, :27–28, PROVED elementary; Lean core LemmaSCore.lean:64–73).** On X_p with
the setup above and untwisted gluing, every Cartier divisor supported on fibres and graphs has zero graph coefficient. So
"with Γ_r Cartier" in the setup is false, and "as posed on span{ξ₀, ξ₁, Γ_r}, Lemma S is ill-posed" (STEP1:27). Step 1's
"Next" (STEP1:49–51, verbatim): "step 2 is the section count on the Frobenius-twisted (or compactified-cylinder) model.
That is where a graph pairing, if any, is defined; on a single orbit it is expected to be ζ-blind (Route J)."

**Neither model exists on the record (REVIEW_D D7).** The twisted model is a sketch: "allow gluing modulo the char-one
Frobenius f ~ p^n f (CC Lemma 5.18(ii)) … Sections are then twisted-equivariant (degree −1 under δ) … This is not
defined in CC's papers" (STEP1:36–38). The cylinder Y_p "needs a compactification … at that end" (STEP1:33–35) and none
is given. So step 2 is posable only once a model is defined. §2 defines the twisted family precisely and says what it
does and does not commit to.

**The prediction to test (ASSESSMENT_RH_2026-10-12.md:1319–1321, verbatim).** "e9 on Lemma S after gate 9: the cylinder
Y_p and its Δ_B end are built entirely from functions piecewise affine in λ ∈ (R*₊)², i.e. in |z|, so (CC 2606.06604
Thm 5) any boundary term there, the excess at the end included, depends only on moduli and the e^t = p monodromy, never
on angles: predicted ζ-blind. Lemma S step 2 on Y_p alone is DEPRIORITISED." The prediction is about Y_p; this memo tests
it on the compact twisted models, where the same question has an answer, and records what it says about Y_p (§7).

## 2. The models

Cover (ℝ*₊)² with coordinates (λ₁, λ₂); generators γ₁(λ₁,λ₂) = (pλ₁, λ₂), γ₂(λ₁,λ₂) = (λ₁, pλ₂); diagonal δ = γ₁γ₂.
Classes: fibres ξ₀ = {λ₁ = c}, ξ₁ = {λ₂ = c}; graphs Γ_μ = {λ₂ = μλ₁}, μ ∈ ℚ_{>0} (g8:186; STEP0:9–10). Local sections
are continuous PL functions with gradients in H_p² (g8:182–183); local equations of Cartier divisors are PL functions
modulo affine ones (STEP1:9–10). Fibres, graphs and all lines are creases of such local equations.

**Character-twisted square X_p^tw(a), a ∈ ℤ (DEFINED here; the only twist type on record).** Sections over an open set
U ⊂ X_p are PL functions F on the preimage of U in the cover with

    F(γ₁ x) = p^a F(x),   F(γ₂ x) = p^{1−a} F(x),   hence F(δ x) = p F(x),

i.e. a twist by the character χ(γ₁) = p^a, χ(γ₂) = p^{1−a} of (p^ℤ)² with χ(δ) = p. The constraint χ(δ) = p is forced:
it is exactly what absorbs the factor 1/p that step 1 found around the diagonal loop (STEP1:21–23; §3(A) below). Since
p^ℤ-valued characters of (p^ℤ)² are determined by the two exponents, these are all the twists of the kind STEP1:36–38
describes. (A twist by a non-character, or a different structure sheaf, would be a different model; none is on record.)
For the p-adic filtration ‖·‖_p (CC Def 5.14) to make sense on the chart of §4 the constant terms of F are also taken in
H_p; this is noted where it matters and does not affect §3.

**Cylinder Y_p = (ℝ*₊)²/⟨γ₁γ₂⁻¹⟩ (not treated).** Coordinates (P, t) = (λ₁λ₂, λ₂/λ₁): P ∈ ℝ*₊ is free (the two ends
P → 0, the cone point, and P → ∞), t ∈ ℝ*₊/p^{2ℤ}. On Y_p all three classes are Cartier (graphs {t = μ} are lines,
fibres {λ₁ = c} are the curves P = c²t); but Dim_ℝ needs a compactification at the ends, which is not defined
(STEP1:33–35; REVIEW_D D7). Not attempted here.

## 3. Result A (PROVED): every character twist kills a fibre class

**Lemma 3.1 (crossing; PROVED, elementary; COMPUTED check `step2_monodromy.py` part B).** Let two straight creases with
independent directions d, e cross transversally, and let a continuous PL function have constant gradients g₁..g₄ on the
four sectors (in angular order d⁺, e⁺, d⁻, e⁻). Continuity across each boundary ray r forces (g_after − g_before) ⊥ r,
so g₁ − g₄ = α n_d, g₂ − g₁ = β n_e, g₃ − g₂ = α′ n_d, g₄ − g₃ = β′ n_e, with n_d ⊥ d, n_e ⊥ e. Summing, (α + α′) n_d +
(β + β′) n_e = 0, and n_d, n_e are independent, so α′ = −α, β′ = −β: the normal jump across each crease is the same on
both sides of the other. (295/295 random exact trials; nullspace dimension 4 = 2 affine + 1 jump per crease.) This is
LemmaSCore's `ray_jump_preserved_vertical/_horizontal` (LemmaSCore.lean:25–49) with the roles of the two creases free.

**Loophole (COMPUTED, part C; bb's refuter, trackD_s8.json row 6).** At a point where three creases meet, the continuity
system has one more solution (nullspace 6, not 5): a tropical-line component max(ℓ₁, ℓ₂, ℓ₃) whose three rays lie in the
three lines, across which the jump on a line differs on its two sides. So Lemma 3.1 and everything below assume the
support is in **general position**: no point of X_p lies on three of the chosen fibres and graphs (for a finite support,
this excludes finitely many coincidences c′ = μc). g8's span_ℤ{ξ₀, ξ₁, Γ_r} with constant coefficients is the general-
position case. Divisors with triple points and piecewise-constant coefficients are not covered, as in step 1.

**Lemma 3.2 (transport; PROVED, two-line derivative computation; table COMPUTED, part A).** For a twisted section,
differentiate the equivariance:

    F(δx) = pF(x)        ⇒ ∇F(δx) = ∇F(x)                       (a graph Γ_μ is mapped to itself by δ);
    F(γ₂x) = p^{1−a}F(x) ⇒ ∂₁F(γ₂x) = p^{1−a} ∂₁F(x)             (a fibre ξ₀ = {λ₁ = c} is mapped to itself by γ₂);
    F(γ₁x) = p^{a}F(x)   ⇒ ∂₂F(γ₁x) = p^{a} ∂₂F(x)               (a fibre ξ₁ = {λ₂ = c} is mapped to itself by γ₁).

The normal jump across Γ_μ is therefore transported by the factor 1 around the diagonal loop; across ξ₀ by p^{1−a} around
the γ₂-loop; across ξ₁ by p^a around the γ₁-loop. (Untwisted: graphs 1/p, which is STEP1:21–23; fibres 1.)

| twist exponent a | Γ_μ | ξ₀ | ξ₁ | classes whose coefficient can be non-zero |
|---|---|---|---|---|
| a = 0 | 1 | p | 1 | Γ_μ, ξ₁ |
| a = 1 | 1 | 1 | p | Γ_μ, ξ₀ |
| a ∉ {0, 1} | 1 | p^{1−a} | p^a | Γ_μ only |

**Proposition 3.3 (PROVED).** On X_p^tw(a), let D be a Cartier divisor supported on finitely many fibres and graphs in
general position. Then the coefficient of every ξ₁ vanishes if a ≠ 0, and the coefficient of every ξ₀ vanishes if a ≠ 1.
In particular no character twist makes ξ₀, ξ₁ and the Γ_μ simultaneously Cartier.

*Proof.* Follow a fibre ξ₁ = {λ₂ = c} from a point x to γ₁x along itself; this closes into a loop on X_p. Along the crease
the local equations differ by affine functions, so the normal jump J is constant between crossings (STEP1:14–16). At each
transversal crossing with a graph or with a fibre ξ₀, J is preserved (Lemma 3.1; general position excludes triple
points). So J(γ₁x) = J(x). By Lemma 3.2, J(γ₁x) = p^a J(x). Hence (p^a − 1)J = 0, and J = 0 unless a = 0 (LemmaSCore's
`jump_zero_of_monodromy`, LemmaSCore.lean:52–60, with p^a in place of 1/p). The same along ξ₀ with γ₂ and p^{1−a}. ∎

**Consequence for Lemma S.** The span in g8's Claim is never a span of Cartier classes on a compact character-twisted
single-orbit square. Lemma S as stated is not posable on any such model; it was already not posable on the untwisted
X_p (step 1). What remains posable is Lemma S on span{ξ₀, Γ_r} (a = 1) or on span{ξ₁, Γ_r} (a = 0); by the symmetry
λ₁ ↔ λ₂, μ ↔ 1/μ these are the same problem. §4–6 solve it.

## 4. Result B (PROVED): the a = 1 twisted square is the untwisted square in another chart

**Proposition 4.1 (PROVED; COMPUTED checks `step2_chart.py`).** Put G := F/λ₁ and (t, s) := (λ₂/λ₁, 1/λ₁). Then:
1. F(γ₁x) = pF(x) and F(γ₂x) = F(x) iff G(γ₁x) = G(x) and G(γ₂x) = G(x): twisted sections of X_p^tw(1) are ordinary
   periodic functions in the chart (t, s).
2. If F is affine with gradient (h₁, h₂) ∈ H_p² and constant c, then G = h₁ + h₂ t + c s, affine in (t, s) with slopes
   (h₂, c). So PL goes to PL; with constants c ∈ H_p the slope lattice is H_p² again, which is CC's structure.
3. Lines go to lines: ξ₀ = {λ₁ = c} ↦ {s = 1/c} (a fibre of the s-circle); Γ_μ = {λ₂ = μλ₁} ↦ {t = μ} (a fibre of the
   t-circle); ξ₁ = {λ₂ = c} ↦ {t = cs} (a ray through the origin of the (t, s) chart).
4. Convexity, and hence the sign of every kink, is preserved: G(t, s) = s·F((1, t)/s) is the perspective transform of F
   on the slice y = (1, t), and the perspective of a convex function is convex (standard; FROM MEMORY, Boyd–Vandenberghe
   §3.2.6); the inverse map is of the same form.
5. The group action in the chart is γ₁: (t, s) ↦ (t/p, s/p), γ₂: (t, s) ↦ (pt, s), which generates all (p^i t, p^j s):
   the quotient is the product C_p(t) × C_p(s) of two periodic orbits.

So **X_p^tw(1) ≅ C_p × C_p**, with Γ_μ ↦ [t = μ] × C_p, ξ₀ ↦ C_p × [s = 1/c], and ξ₁ ↦ the ray {t = cs}, which is
exactly the class step 1 kills on an untwisted square (it is now the one fixed by the chart's scaling γ₁). The two
results are one result: a character twist is a linear change of chart, and the monodromy obstruction of step 1 moves to
whichever class is a ray of the chart fixed by a scaling.

**Degrees in the chart (PROVED, by CC's conventions).** The graph's local equation max(0, μλ₁ − λ₂) becomes
max(0, μ − t): a point divisor of the t-circle at t = μ with slope jump 1, of CC degree μ·1 = μ (Prop 5.4(iii): the
value of a point divisor at H = μH_p is the real number μ·h). This reproduces "Ψ(λ) is of degree λ" (g8:18, :103) on the
single orbit. The fibre ξ₀ at λ₁ = 1 becomes the point s = 1 with degree 1. Degrees of fibres at other positions vary
with position, as CC's real degrees do (Thm 5.6: Div/P ≅ ℝ × ℤ/(p−1)).

## 5. The fibre plane of C_p × C_p (the lead's step (1); expected q = 2ab)

Take D = aξ₀ + bξ₁ on the untwisted X_p ≅ C_p × C_p (two fibres of the two factors, through the base point, with a, b ∈
H_p, a, b ≥ 0 for the nef case). Write Dim(D) for Dim_ℝ H⁰(D) with the 2-dimensional normalisation p^{−2m} (g8:185).

**5.1 Homogeneity (PROVED, from CC Lemma 5.18(ii)).** The Frobenius f ↦ p^k f gives H⁰(D)^{p^m} ≅ H⁰(p^k D)^{p^{m−k}}
preserving dim_top, so Dim(p^k D) = p^{2k} Dim(D) exactly. Hence q(D) := 2 Dim(D) satisfies Dim(nD) = ½n²q(D) exactly for
n a power of p. (For other n, only the bounds below.) Under this normalisation any term linear in n is invisible: the
2-dimensional Dim is an area-type quantity.

**5.2 Self-pairings vanish (PROVED).** A section of O(nξ₀) is, for each fixed λ₁, a convex PL function of λ₂ invariant
under λ₂ ↦ pλ₂ with no allowed concave kink; on C_p such a function is constant (Prop 5.4(v): all orders ≥ 0 and their
sum is 0). So H⁰(nξ₀) is the pullback of H⁰_{C_p}(n·{1}), whose dim_top at level p^m is p^m n a − p + 1 (Lemma 5.19(iv)
after Lemma 5.18(ii)), and p^{−2m}(p^m n a − p + 1) → 0. Hence Dim(nξ₀) = 0 and q(ξ₀, ξ₀) = 0; likewise q(ξ₁, ξ₁) = 0.
(This is also why the O(n) term in g8's Claim (1) is identically zero under the 2-dimensional normalisation.)

**5.3 Lower bound (PROVED at CC's level of rigour; COMPUTED checks `step2_kunneth.py` (a)–(c)).** Let N_s = p^m n a,
N_t = p^m n b be integers (m large). CC Lemma 5.19(ii) gives the extremal generators φ_j(λ₁) = max(−j(λ₁ − 1),
b_j(λ₁ − p)), j = 0..N_s − p, of E_{N_s,p} = H⁰(N_s{1})^1 on the λ₁-circle, and likewise ψ_k on the λ₂-circle. Each
φ_j(λ₁) + ψ_k(λ₂) is a section of O(N_s ξ₀ + N_t ξ₁) at filtration level 1 (the sum of sections of the two pullbacks;
CC (13)), so for any offsets T the max-plus polynomial F_T = ∨_{j,k}(φ_j(λ₁) + ψ_k(λ₂) − T_{jk}) is one too. Near (1, 1)
the monomials are the affine functions −jσ − kτ − T_{jk}, σ = λ₁ − 1, τ = λ₂ − 1 (Lemma 5.19(iii): φ_j = −j(λ₁ − 1) on
[1, 1 + (p−1)/(N_s − p + 1)]). For a strictly concave lifting, T_{jk} = ε((A_s − j)² + (A_t − k)²) with A = N − p, every
monomial is the strict maximum on a cell of positive area (in one variable, j wins exactly on σ ∈ (ε(2(A−j) − 1),
ε(2(A−j) + 1)); this is CC's h(t₀, …) with t_i increasing). On that open set of T the map T ↦ F_T is injective (F_T
determines T_{jk} on the cell where (j, k) is active), so, as in Lemma 5.19(iv), dim_top H⁰(N_s ξ₀ + N_t ξ₁)^1 ≥
(N_s − p + 1)(N_t − p + 1). With Lemma 5.18(ii), p^{−2m}(p^m n a − p + 1)(p^m n b − p + 1) → n² ab. Hence

    Dim(n(aξ₀ + bξ₁)) ≥ n² ab,   i.e.   q(aξ₀ + bξ₁) ≥ 2ab.

COMPUTED: (a) all φ_j lie in E_{N,p} exactly for p = 2, 3, 5 and N up to 17; (b) all (N_s−p+1)(N_t−p+1) monomials are
strictly active at exact rational points for (p, N_s, N_t) = (2,5,6), (2,7,9), (3,7,8), (3,11,10), (5,12,14), with the
cells inside the range where φ_j is linear; (c) the normalised count converges to n²ab (e.g. p = 5, m = 8: 0.999980).

**5.4 Upper bound (PROVED, sketch; not sharp).** A section F at level 1, restricted to the open fundamental square
(1, p)², is convex (its only concave kinks lie on ξ₀ and ξ₁, the boundary), so F is the max of its affine pieces and is
determined by one constant per attained gradient. Along each horizontal line the restriction lies in E_{N_s,p}, so by
Lemma 5.19(iv)'s argument its slopes lie in [−α, β] with α + pβ ≤ N_s, hence in [−N_s, N_s/p]; likewise vertically. The
attained gradients are integer points of a box with at most (N_s(1 + 1/p) + 1)(N_t(1 + 1/p) + 1) points, so
Dim(n(aξ₀ + bξ₁)) ≤ n² ab (1 + 1/p)². The sharp 2-dimensional analogue of α + pβ ≤ N is not established here.

**5.5 Conclusion for the fibre plane.** q(ξ₀, ξ₀) = q(ξ₁, ξ₁) = 0 and q(ξ₀, ξ₁) =: q₀₁ ∈ [1, (1 + 1/p)²]. Whatever
q₀₁ is in that bracket, q on span{ξ₀, ξ₁} is a hyperbolic plane of signature (1, 1): the expected answer, with the exact
constant open. STEP0:45–47's "expected Dim_R H⁰(nD) ~ n² ab" is confirmed as a lower bound and bracketed above.

## 6. Lemma S on span{ξ₀, Γ_r} of X_p^tw(1) (the lead's steps (2) and (3))

By §4, D = aξ₀ + Σ_r c_r Γ_{μ_r} on X_p^tw(1) is the box divisor C_p × E_s + E_t × C_p on C_p(t) × C_p(s), with
E_s = a·[s = 1] (degree a) and E_t = Σ_r c_r [t = μ_r] (degree Σ_r c_r μ_r, by §4's degree computation). D is nef when
a ≥ 0 and all c_r ≥ 0.

**6.1 Graph–graph pairing is zero (PROVED).** H⁰(n Σ c_r Γ_{μ_r}) is the pullback of H⁰_{C_p}(nE_t) by §5.2's argument
(sections are constant in s), so Dim = 0 and q(Γ_μ, Γ_ν) = 0 for all μ, ν, including μ = ν.

**6.2 Fibre–graph pairing (PROVED bounds).** For the multi-point E_t, CC's proof of Thm 5.17 gives isometric
ℝ_max-linear embeddings H⁰(α{1}) → H⁰(nE_t) for every α ∈ H_p with α < n deg E_t (via Lemma 5.18(i) and Thm 5.6).
Composing with §5.3's injection, Dim(n(aξ₀ + Σ c_r Γ_{μ_r})) ≥ n² a Σ_r c_r μ_r, and §5.4's box bound gives the factor
(1 + 1/p)² above. So

    q(ξ₀, Γ_μ) ∈ [μ, μ(1 + 1/p)²]   (ξ₀ at λ₁ = 1),   q(Γ_μ, Γ_ν) = 0,   q(ξ₀, ξ₀) = 0.

**6.3 Identification (g8 Claim 3; decided on this model).**
- *Topological form (Γ·fibre = 1, independent of μ):* EXCLUDED. q(ξ₀, Γ_μ) ≥ μ is unbounded in μ.
- *Mixed-area form (Γ_μ·Γ_ν = |μ − ν|, STEP0:13):* EXCLUDED. Graph–graph pairings vanish identically. Mixed area needs the
  cone point, which the compact model excludes; it can only be a boundary term of a compactified Y_p (STEP1:33–35).
- *CC real-degree form (Γ_μ·fibre = μ, Γ_μ·Γ_ν = 0; g8:103–105):* the pairing has exactly this shape, against the ONE
  surviving fibre ξ₀, up to the normalisation constant q₀₁ ∈ [1, (1 + 1/p)²] of §5.5. Against ξ₁ there is no pairing,
  because ξ₁ is not a divisor class here. g8's prescription Γ_μ·ξ₀ = 1, Γ_μ·ξ₁ = μ (both fibres) is not realised.

**6.4 Signature (PROVED).** On span{ξ₀, Γ_{μ_1}, …, Γ_{μ_k}} the Gram matrix is [[0, wᵀ],[w, 0_k]] with w_r = q(ξ₀, Γ_{μ_r})
> 0. It has rank 2 and eigenvalues ±|w|: signature (1, 1), with a (k − 1)-dimensional null space spanned by
Γ_{μ_r}/w_r − Γ_{μ_s}/w_s. The Hodge index holds trivially (one positive direction, which is the degree direction).

**6.5 Claims (1) and (2) on this model.** Claim (1), for D nef: Dim(nD) = ½n²q(D) exactly for n a power of p (§5.1),
with q(D) ∈ [2a Σ c_r μ_r, 2a Σ c_r μ_r (1 + 1/p)²] and no O(n) term; exact quadraticity for all n is not established.
Claim (2), for all D in the span: if the coefficient pattern makes both a·(Σ c_r μ_r) ≤ 0 then H⁰(D) = H⁰(−D) = 0 is not
automatic in general, but for D = aξ₀ − bΓ_μ (a, b > 0) a section would need a convex kink of size ≥ b along a fibre of a
circle on which it is convex and periodic, so H⁰(D) = 0, and similarly for −D; then 0 ≥ ½q(D) < 0 holds. For nef D the
claim reads Dim(D) + Dim(−D) ≥ Dim(D), which holds since Dim ≥ 0. So Claim (2) is satisfied, trivially, with q := 2 Dim.

**6.6 What the model says about `rr` and h¹.** There is no H¹ on this model (g8:25–26), so the index identity cannot be
tested. The Hodge index holds, so the contrapositive of `hodge_index_of_domain` (RRSquare.lean:193–219) does not refute
the conjunction of the axioms here (REVIEW_D X11). Nothing positive follows either: the pairing is degenerate of rank 2,
while Weil's pairing on a graph span has rank min(n, r) with r the number of distinct eigenvalues (g6_ff_dictionary.md
"Rank of the graph span = 2 + r"); a rank-2 degenerate form cannot be Weil's form on any span with two or more
independent graph directions.

## 7. The decision rule of compare.md §7, and the prediction

- *Branch reached:* Lorentzian (one positive direction), in its degenerate sub-case. Not the "≥ 2 positive directions"
  branch: the per-orbit route is not killed by `hodge_index_of_domain`; it is emptied, because the graph span collapses
  to one direction modulo null vectors.
- *ζ-blindness:* q depends only on the ratios μ_r, the position of ξ₀ and the constant q₀₁(p). No prime enters except
  through p itself, and no zero of anything enters anywhere. The prediction of ASSESSMENT_RH:1319–1321 is confirmed on
  compact character-twisted models. Its mechanism there ("functions PL in |z| depend only on moduli", for Y_p, CITED-
  SECOND via the assessment) is replaced here by a sharper one: in the chart that makes graphs Cartier they are parallel
  fibres of one factor, so they cannot see each other at all. On Y_p the prediction remains a prediction.
- *Non-circular:* every step above is about PL functions on (ℝ*₊)² and the lattices H_p; `collapse` (RRSquare.lean:304)
  is not involved because no pairing was assigned by fiat and the zeros were never used.

## 8. What step 2 cannot do, and does not claim

1. **It cannot separate ζ from DH.** A single orbit sees one prime and no zeros. The Euler-product half of RR-square
   (g6_transport.md:125; g8:21, "UNDEFINED. This is where the Euler product would enter") lives in the coupling of
   orbits at rational ratios and along Δ_B (g8:73–86, :116–117). No statement here bears on the calibration set.
2. **It does not prove Lemma S as stated.** It shows the statement has no model of the only kind on record (compact,
   character-twisted), and solves the remaining posable case.
3. **It does not treat Y_p.** The cylinder carries all three classes but has no Dim_ℝ until an end-compactification is
   defined; mixed area, if it is anything, is a boundary term there.
4. **Sharp constants are open:** q₀₁ ∈ [1, (1 + 1/p)²]; exact quadraticity of Dim(nD) off powers of p.
5. **General position** is assumed throughout (§3, loophole).

## 9. Consequences for the RR-square route and for Lemma S

- Lemma S status: step 0 (dichotomy), step 1 (graphs not Cartier on untwisted X_p), step 2 (this memo: no compact
  character twist carries all three classes; on the surviving span the pairing is rank-2 degenerate, real-degree-shaped,
  Lorentzian, ζ-blind). The single-orbit route to a Weil-shaped pairing is closed for compact character-twisted models.
- For RR-square's narrowed statement (RR_SQUARE_STATEMENT:118–124), item (i) "a square whose sections are ℝ_max-valued
  functions" is not the hard part on one orbit; items (iii)–(iv), which need the graph classes as divisors with a
  non-degenerate pairing, are. Any square carrying Weil's pairing on a graph span must couple orbits or have an end along
  the scaling flow (CONJECTURED import, as in compare.md §1(i)(d); PROVED only for single-orbit compact character twists).
- The natural next question is no longer on one orbit. It is the two-orbit square (C_p × C_q or its coupling at rational
  ratios, g8 §2(b)) and the Δ_B end of Y_p (g8:88–93, :197–200, SPECULATIVE). Neither is attempted here.

## 10. Files

`ff1/D/out/step2/`: `step2_monodromy.py` (md5 6d937f8c), `step2_chart.py` (d971d942), `step2_kunneth.py`
(16496a04), outputs `*_out.txt`. Python 3 with `fractions.Fraction` only; no floating point except the display in (c).
Sources read for this memo: CC 1603.03191 §5 (text in `gate8/ccsquare/1603.03191.txt`: Lemma 5.1,
Prop 5.2–5.5, Thm 5.6, Prop 5.11, Thm 5.12, Lemma 5.13, Def 5.14, Prop 5.15, Def 5.16, Thm 5.17, Lemma 5.18, Lemma 5.19,
proof of 5.17, App. A Prop A.2); g8_cc_square.md to EOF; LEMMA_S_STEP0/1 and their scripts; LemmaSCore.lean;
REVIEW_D.md; ASSESSMENT_RH:1315–1326. conjecture1_proved = False.
