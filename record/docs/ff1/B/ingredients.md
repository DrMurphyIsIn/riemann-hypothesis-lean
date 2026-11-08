# FF-1 track B: the three missing ingredients over Spec Z

Date 2026-10-17. Round FF-1 (lead's brief ff1/PLAN.md, opening md5 0b7bd730edf9620cb1cddc27358a9db2, read to
EOF). **Revision 2 (same day):** re-run against KT-FF1 v2, PLAN.md Addendum 5, on bb's review
[auditor's tree]/review_ff1/REVIEW_KTFF1.md (K1–K12, read to EOF). Pin extent (K7): the md5 8fcda4cde750f9033d2d02e939b69cac quoted
in revision 2 is "## Addendum 5" to EOF of PLAN.md as it stood at file md5 106b7ea0, so it INCLUDES Addendum 6; the file md5
0d44250ab7c08ec772c514ee35436971 also quoted there was taken earlier, before Addendum 6 was appended. At revision 4 the file is
5dfdcdbca360d7705115e439185d2ff6 (Addenda 1–7); Addendum 5 alone (heading to just before Addendum 6) is aed1ae9f548e45174e58dda255b6ef80.
Addendum 6 (errata E1, E2, user-approved) is applied here: E1, Ramanujan is G's axiom, not a consequence of the Euler product;
E2, the "kills no theorem" calibration runs items 1, 2 (function-field reading), 3 (curve pair), 4 and 5a on BS and on Weil's
proof, with 5b's curve form "genus fixed along F_{q^m}". Revision 2 had an intermediate in-place state a81e7ad9 (461 lines) of
which no copy was kept (bb D14); it is superseded by e8bf4569.
Pre-edit copy: B/out/ingredients_pre_ktv2.md (md5 7c3e97487a821006c6d9a40a3723cb7c). §§1–4 (ingredients, dossiers,
synthesis) were unchanged in revision 2; §0 and §§5–8 were rewritten for v2 items 0–6 and the two stop rules.
**Revision 3 (same day):** bb's REVIEW_B ([auditor's tree]/review_ff1/REVIEW_B.md, md5 4692363220a55dddb8567fa14d06b6f5, read
to EOF; B1–B13 applied as stated). Pre-edit copy: B/out/ingredients_pre_rev3.md (md5 e8bf45696e90e0bec0dbfb3672f881f2).
**Revision 4 (same day):** bb's REVIEW_B §"Revision 3" (file md5 b0cf928b93943e5db3d71b3e8c5158db, read to EOF; R1–R10 applied,
plus wording items D4, D6–D8, D12–D14, K7). Pre-edit copy: B/out/ingredients_pre_rev4.md (md5 068b9d7c31367eac6acd41830ddabe29).
Agent: ff1-B. AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH.

Labels: PROVED / COMPUTED / CITED-READ (PDF fetched and the cited passage read; file under B/out/pdf, text under
B/out/txt) / CITED-ABS (abstract or secondary exposition only) / FROM MEMORY. Where a label is CITED-READ the theorem or
line number is the one in the extracted text (`B/out/txt/<id>.txt`), so it can be re-checked without the PDF.

Background read first: PLAN.md; CORE.md v2026-10-15.11; [auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md
to EOF including its Correction (:82–89); [auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md;
gate5/g5_genus_window.md. Nothing in those files is redone here; they are cited.

## 0. Verdict in one paragraph (revision 3, KT-FF1 v2, after bb's REVIEW_B)

**Headline (a survey result, not a theorem).** No construction on record supplies the three ingredients together: every
candidate is ABSENT or PARTIAL in at least one of (i) a Riemann–Roch at a scale where it bounds ψ, (ii) a Frobenius whose
relative fixed set carries a ψ-type count, (iii) a non-circular genus that is unbounded and e^{o(log x)} along the scales
(§2, with the source read for each cell). The two-of-three cases split along one line, and the split is a reading of the
literature, not a proved dichotomy. The objects with a Riemann–Roch with a free degree (CC's Spec Z-bar over S[±1] and
S, CC's C_p, the Arakelov θ-RR of vdG-S / Borisov / Bost / Groenewegen, Gillet–Soulé) have a bounded genus-like constant
(0 in the S version's own words; 1 or ½ log|Δ_Q| = 0 as elliptic-type formulas; no genus is stated in the S[±1] version),
no Frobenius with a finite relative fixed set, and identities or inequalities (Bost's h^0_θ ≥ deg, vdG-S Prop 3,
Groenewegen's Clifford bound) that take no zero as input. The objects that carry the zeros (scaling site, Jacobian of Spec
Z, Deninger's flows) have no Riemann–Roch and, in CC's own heuristic, "should be regarded as a curve of infinite genus".
The one theorem nearby is narrow: Borger's Non-example 2.9 shows that a smooth proper curve of genus ≥ 1
over Z[1/M] has no Λ-structure (no commuting Frobenius lifts ψ_p at every p ∤ M; for g ≥ 2 even a single ψ_p is excluded,
for g = 1 the argument needs all sufficiently large p); it says nothing about Spec Z-bar, C_p or any Arakelov or CC
object. The expectation that a global Frobenius and a positive genus exclude each other over Z is this memo's (B's)
expectation, not a theorem.

Under KT-FF1 v2 (§5): every BS-shaped candidate FAILS item 0 (bounded genus against Littlewood), passes item 1 only by
BS's own function-field half, FAILS item 2 (undefined at the input step on DH, EP5, EPQ2 and on G), PASSES 3 and 4, FAILS
5a/5b and 6. CC's Weil-square strategy (RR-square's CC form; K4: the comparison, not a candidate) PASSES 0, 1 and 3, FAILS
2 (its (12)–(14) is an equivalence valid for any L-function with a functional equation and explicit formula; on DH it
fails because RH_DH fails, which names no step), FAILS 4 (its only dimension is the zero count), 5 and 6. Deninger's
framework PASSES 4 (foliation cohomology is defined without the zeros) and first FAILS at 5. **Stop rules:** the user's
condition (items 1 and 2) FIRES: nothing passes items 1 and 2. The lead's screen (items 4 and 5) FIRES: nothing passes
item 5. Nothing here softens the NO.

## 1. The three ingredients, made checkable

The template (:14–18 of PLAN.md; BS_TEMPLATE Correction :82–89) names them. For the table below I use these operational
forms; track A owns the anatomy, and these are the shapes B needs to recognise in a candidate.

(i) **Riemann–Roch with degree separate from scale.** A theorem h^0(D) − h^1(D) = deg D + 1 − g (or the one-sided
l(D) ≥ deg D + 1 − g that BS actually uses) on an object X, in which deg D can be chosen freely, g does not move when
deg D moves, and X also carries a count N_1 (the F_q-points) at a scale q, with q independent of deg D. Over F_q the
scale is q and the tower F_{q^m} raises it with g fixed. The g5 obstruction is the ζ-side candidate where g grows with the
degree (nullity/degree = 1/(2L)).

(ii) **Frobenius high-order vanishing lemma.** Three parts: (a) a global operator Fr on functions with (Fr f) = q·(f) on
divisors, or equivalently a derivative that kills q-th powers; (b) a finite set Fix(Fr) of cardinality N_1, the thing to
be counted; (c) the linear-algebra step that forces an auxiliary function of controlled pole order to vanish to order
≥ m at every point of Fix(Fr) at once. Part (b) is the one that is usually forgotten: without a fixed-point set there is
nothing to vanish at.

(iii) **Fixed-genus tower.** A family X_m, m → ∞, with g(X_m) = g fixed and non-circular (item 4), Fr_{X_m} = Fr^m, and
N_1(X_m) the count at scale q^m; for ζ the scale is x and the count is ψ(x) (or its smoothed version).

## 2. The table

Legend: P = PRESENT, Pa = PARTIAL, A = ABSENT. "genus" is the genus the candidate's own RR assigns (or the dimension of
its H^1 when there is no RR).

| candidate (source READ) | (i) RR, degree free of scale | (ii) Frobenius vanishing | (iii) fixed-genus tower | genus |
|---|---|---|---|---|
| CC, Spec Z-bar over S[±1] (2205.01391 Thm 1.1/4.3, 3.4, Prop 4.1, Thm 1.2) | **P-formal**: deg D ∈ R free; **no scale, no count** | **A**: no Frobenius on Spec Z-bar; H^0 is a set of integers in [−e^a, e^a] | **A** (trivially fixed: one object) | no genus stated; formula ⌈deg′D + log′2⌉′ − 1_L with deg′K = −2 log 2/log 3 ≈ −1.26; reading it as genus 0 is the memo's, via the S version |
| CC, Spec Z-bar over S (2306.00456 Thm 1.1/5.1, 3.3, Prop 4.2; 2307.06748 Thm 4.2) | **P-formal**, as above | **A** | **A** | 0 in the authors' words: "perfect analogy with the Riemann-Roch formula holding for curves of genus 0" (2306.00456 :63–64) |
| CC, periodic orbit C_p (1603.03191 Thm 5.17, 5.6, §5.2, Lemma 5.18) | **P-formal**: deg D ∈ R free, Dim_R real-valued; one prime only; no count | **Pa**: absolute Frobenius Fr_h f = h f with (Fr_h f) = h·(f) [part (a) present]; BS's finite set X(F_q) is the fixed set of the RELATIVE Frobenius, and on C_p the relative factor Fr^r_h rotates the circle, with no fixed points unless h ∈ p^Z, where it is trivial (Lemma 5.8), while the arithmetic factor Fr^a_μ multiplies degrees by μ (Lemma 5.7): no finite fixed set carries a ψ-type count [part (b) absent]; no (c) | **A**: a single circle of length log p; the union over p has genus π(x) (template) | 1 (elliptic-type: Dim_R H^0(D) − Dim_R H^0(−D) = deg D) |
| CC, scaling site / adele class space / RR strategy (1805.10501 §3, (12)–(14), §3.4 steps 1–5; 1507.05818) | **A**: "the key missing step is provided by the implementation of a Riemann-Roch formula" (:815–818); step 3 "most problematic" (:1037) | **Pa**: Frobenius correspondences Ψ_λ, λ ∈ R*_+, of degree λ (:130, :808–812); continuous, no finite fixed-point set; no function-level vanishing | **A** | ∞ in the authors' reading (2307.06748 fn. 3, verbatim: "the number of zeros of ζ_Q is infinite, and so is the dimension of the (mysterious) cohomology H^1(C)"); no RR and no dim H^1 is defined |
| CC, Jacobian of Spec Z (2602.15941 Intro :121–135, :230, :830, :2178–2192) | **A** (Picard/Jacobian monoid; no RR) | **Pa**: trace formula via translations by C_Q, explicitly "a decisive departure from the function field analogy" where Frobenius acts on the Jacobian (:428–432) | **A**: the authors' heuristic: "Here, the arithmetic curve has infinite genus (g = ∞)" (:230) and "Spec Z should be regarded as a curve of infinite genus" (:830); no RR and no dim H^1 is defined | ∞ (heuristic, motivated by the zeros, :121–126) |
| CC, absolute twistor line (2609.00299 Prop 7.3, Prop 7.5, Thm 1.2, §6–7) | **A** (no RR stated) | **Pa**: absolute Frobenius Fr_n(x) = x^n, n odd. On the complex points C_∞(C) ≅ P^1(C) (Thm 1.2) it acts by z ↦ z^n for n ≡ 1 (mod 4) and z ↦ −1/z^n for n ≡ 3 (mod 4) (Prop 7.5), so there IS a finite fixed set, of P^1 type (for n ≡ 1 mod 4 and n ≥ 5 the equation z^n = z has the n + 1 solutions 0, ∞ and the (n − 1)-th roots of unity, PROVED one line; n = 1 is the identity); it carries no ψ-type count. Prop 7.3 concerns Frobenius-invariant global SECTIONS (the constants F_{1^2}), not points | **A** | archimedean part "genus zero" (:167) |
| van der Geer–Schoof (math/9802121 Prop 1, §3 :237–239, Prop 3, §6) | **P-formal**: h^0(D) − h^0(κ − D) = deg D − ½ log|Δ|; deg free; no count | **A**: no Frobenius; h^0(D) is real-valued and never exactly 0, but Prop 2 / Cor. 1 make it doubly-exponentially small for deg D < 0, "the analogue of the geometric fact that H^0(D) = 0" for negative degree (:707); its inequalities (Prop 3, conditional; Groenewegen's Clifford bound) take no zero input | **A** (one number field; a tower changes Δ) | ½ log|Δ| ↔ g − 1; = 0 for Q; "h^0(κ) should be viewed as the analogue of the genus" (§6 :870) |
| Borisov (math/9807151 Thm 5.1, Cor 5.1, Thm 5.3, §6) | **P-formal**: same RR with an intrinsic h^1 (ghost-spaces) | **A** | **A** | as vdG-S |
| Bost (1512.08946 (2.2.3), (2.2.6), Prop 2.3.1, (2.3.2)) | **P-formal**: h^0_θ − h^1_θ = deg E − ½ log|Δ_K| rk E; Riemann inequality h^0_θ ≥ deg E; Bost himself compares to an elliptic curve | **A**; h^0_θ, h^1_θ > 0 for every E of positive rank (Prop 2.3.1) and h^0_θ ≥ deg E (2.3.2): a Riemann inequality with no zero input, not a vanishing lemma | **A** | elliptic-type for Q |
| Groenewegen (JTNB 13 (2001), Numdam; abstract and §§2,7 READ, inequality garbled in extraction) | adds an arithmetic Clifford bound on the vdG-S h^0 (CITED-READ for existence of the theorem, CITED-ABS for its constant) | **A** | **A** | as vdG-S |
| Gillet–Soulé arithmetic RR (CITED-READ via Bost, Sém. Bourbaki 731 §1.4; GS Invent. Math. 110 (1992) CITED-ABS, paywalled) | **P-formal** in higher dimension: Arakelov degree of det R π_* E with Quillen metric; a formula, no inequality, no count | **A** | **A** | not a genus statement |
| Durov (0704.2030 :95, :3435, :15981, :16375, :16533) | **A**: Minkowski-type lattice-point bounds "might be thought of as some Riemann–Roch theorems for Spec Z-hat" (:3435); an arithmetic RR is "postponed" (:16375, :16533) | **A** | **A** | none |
| Haran (1508.04636 :706, §2.9, §14.2 :720–760) | **A**: quotes CC that the Weil transposition "would require an adequate version of the Riemann–Roch theorem in characteristic 1" (:706); none proved | **Pa**: an "even derivation" d: Z → Ω^1 with Leibniz and d(n) = Σ_p v_p(n)(n/p) d(p), Ω^1 free on the d(p) (§14.2); it measures prime factorisation, has no vanishing order and kills nothing | **A** | none |
| Lorscheid (1801.05337 §1.2, §3.1 :980–987, :526, :557) | **A** (survey; §3.1 lists the compactifications and arithmetic surfaces of Durov, Haran, Lorscheid 2014 and Takagi, "none of these ideas have been pursued further", and refers the reader to Connes–Consani's programme around RH, :983–987) | **A** (reports Borger's Frobenius-lift definition) | **A** | none |
| Borger Λ-rings (0906.3146 Intro :186–224, Non-example 2.9) | **A** (no RR) | **Pa**: Λ-structure = commuting Frobenius lifts ψ_p at every p ∤ M; Non-example 2.9 (proof READ): a smooth proper curve of genus ≥ 1 over Z[1/M] has no Λ-structure (g ≥ 2: even a single ψ_p is excluded; g = 1: the argument needs all sufficiently large p). This is a statement about schemes over Z[1/M]; it says nothing about Spec Z-bar, C_p or any Arakelov or CC object. Toric varieties DO carry the toric Λ-structure (:189); Borger's hope is the converse, that every Λ-variety is built from toric pieces (:191–192). "Says nothing about the archimedean place" (:222) | **A** | not applicable (the genus in 2.9 is that of C_Q) |
| Buium p-derivations (1308.5194 §1.2.1 :199–220) | **A** | **Pa**: δ_p a = (a − a^p)/p is a derivative with constants {a ∈ Z : a^p = a} = {0, ±1} for odd p and {0, 1} for p = 2 (PROVED, one line) — the bases S[±1] of 2205.01391 and S of 2306.00456; local at one p, no global Fix set, no order-of-vanishing lemma | **A** | none |
| Deninger foliated systems (0709.2801 :106, :233–236; 1807.06400 Intro :81–110, :200–240) | **A**: no RR; explicit formula = transversal index / Lefschetz (g5 §4 agrees) | **Pa**: "if X/Z is flat there is no Frobenius" (0709.2801 :106); the flow generator θ "plays a similar role as the Frobenius" (:233); 1807.06400 builds commuting injective F_p with periodic orbits of length log p, no fixed points ("There are no fixed points of the flow", :100) | **A** | ∞ ("infinite dimensional Fréchet spaces", :235); defined without the zeros (foliation cohomology) |
| Iwasawa Z_p-tower (1211.4140 Thm 1, Thm 2 READ; constant-field analogy FROM MEMORY: Iwasawa, Bull. AMS 65 (1959)) | **A**: no RR at any layer | **Pa**: the generator γ of Γ = Z_p acting on X_∞ = lim A_n is the Frobenius acting on a Tate module; cohomological only, no function-level vanishing | **Pa**: a genuine tower (the cyclotomic Z_p-extension) with a non-circular invariant λ(L/l) of the whole tower (Thm 1); Thm 2 is a Riemann–Hurwitz-type comparison of λ across a degree-p cover L/K of Z_p-fields, λ_L = [L:K]λ_K + (p−1)(h_2 − h_1) + Σ_{w∤p}(e(w) − 1), under which λ changes; the genus analogue ½ log|Δ_{K_n}| grows superlinearly in the degree p^n (log|Δ| ~ n p^n log p for Q(ζ_{p^{n+1}}), FROM MEMORY), while the root discriminant |Δ|^{1/p^n} ≈ p^{n+1−1/(p−1)} grows linearly; the invariant controls p-parts of class numbers, not complex zeros | λ per tower (λ ≤ 2g in the constant-field model, FROM MEMORY); ½ log|Δ_{K_n}| → ∞ superlinearly |
| BC / F_{1^n} tower (0806.2401 (1), (17), §6.2, Prop 5.1) | **A** | **Pa**: σ_n = Frobenius correspondence on the BC endomotive (Prop 5.1, §6.2) | **Pa**: F_{1^n} ⊗ Z = Z[T]/(T^n − 1), the authors' analogue of extension of constants ((1), (17)); the authors say it is "unjustified to consider the inductive limit F_{1^∞} = lim F_{1^n} of the extensions (17) as the algebraic closure of F_1" (:292–293); genus of Q(ζ_n) ~ ½ φ(n) log n, not fixed (template :64); Z[T]/(T^n−1) is not a domain | → ∞ along the tower |

Nothing is marked P without the qualifier "formal", because no candidate has a scale: no theorem in the table has a
count N_1 or a quantity at a scale x to be separate from. That qualifier is v2's item 5a (§5.1, U5; K4).

## 3. Dossiers (what was read and why the cell says what it says)

### 3.1 Connes–Consani, Riemann–Roch for Spec Z-bar (CITED-READ)

- 2205.01391 Thm 1.1 = Thm 4.3: dim_{S[±1]} H^0(D) − dim_{S[±1]} H^1(D) = ⌈deg'D + log'2⌉' − 1_L, deg' = deg/log 3, 1_L
  the indicator of a set of finite measure 1.14099… (3.4). Thm 3.4: dim H^0(D) = ⌈(deg D + log 2)/log 3⌉ − 1_L for deg D ≥
  −log 2; H^0(D) = {*} when deg D < 0 (:710). Prop 4.1: dim H^1 = ⌈(−log λ − log 2)/log 3⌉ for λ = e^{deg D} < ½, else 0.
  Thm 1.2/5.3: Serre duality with K = −2{2}, deg K = −2 log 2. Intro: Lang's asymptotic log #H^0(D) ~ deg D + log 2 and the
  vdG-S/Bost theta approach are the precedents; the real-valued h^0 "remains virtual" because it is not an integer (:58–63).
- 2306.00456 Thm 1.1 = 5.1: over S itself, dim_S H^0(D) − dim_S H^1(D) = ⌈deg_2 D⌉' + 1, deg_2 = deg/log 2; Thm 3.3: dim_S
  H^0(D) = ⌈deg_2 D⌉ + 1 for deg D ≥ 0; the authors list "perfect analogy with the Riemann-Roch formula holding for curves
  of genus 0" (:63–64). 2307.06748 :59–60: "the Riemann-Roch theorem for the ring Z … whose formula shows that the genus of
  Spec Z is zero"; :66 "the field Q has genus zero [Weil]".
- Ingredients. (i) The degree is a free real number and the genus does not move: formally the separation BS needs. But the
  theorem has no scale: nothing in it counts anything at an x, and there is no map from H^0(D) to primes ≤ x. (ii) No
  Frobenius acts on Spec Z-bar in these papers; H^0(D) is the set of integers n with |n| ≤ e^a (or an ideal's elements)
  and dimension is "minimal number of generators with coefficients in {0, ±1}" (or {0,1}); nothing vanishes to high order
  anywhere. (iii) A single object; its genus is fixed because there is one of it.
- Template consequence (PROVED as stated in BS_TEMPLATE :36–38, conditional on the transcription shape |ψ(x) − x| ≤
  (2g + 1)√x): genus 0 contradicts Littlewood. So no sound BS-shaped argument can be built on this RR; whatever one wrote
  would be refuted at ζ itself. This is independent of KT-FF1 and already closes the candidate as a carrier.

### 3.2 Connes–Consani, periodic orbits C_p (CITED-READ)

- 1603.03191 Thm 5.17: for D ∈ Div(C_p), Dim_R H^0(D) exists and Dim_R H^0(D) − Dim_R H^0(−D) = deg D (type II, real
  dimensions as normalised limits of covering dimensions, (28)); Thm 5.6: Div(C_p)/P ≅ R × Z/(p − 1)Z, so "the degree of a
  divisor can be any real number" (:158). §5.2 defines three Frobenii: arithmetic Fr^a_μ f(λ) = μ f(μ^{−1}λ), moving
  points H ↦ μH and multiplying degrees by μ (Lemma 5.7); relative Fr^r_h f(λ) = f(hλ), degree-preserving (Lemma 5.8);
  absolute Fr_h f = h f, which "is trivial on the points, i.e. it fixes Support(D)" and multiplies the degree by h
  (Lemma 5.9). Lemma 5.18(ii): f ↦ p^n f is a twisted isomorphism H^0(D)^{p^n} → H^0(p^n D)^1 with (p^n f) = p^n (f).
- Ingredients. (i) Free real degree, fixed genus 1 — formal P; no count (one prime, a circle of length log p, no N_1).
  (ii)(a) is PRESENT in tropical form: the absolute Frobenius multiplies every vanishing order by h, exactly "f^q has
  divisor q(f)". (ii)(b) is ABSENT: BS's finite set X(F_q) is the fixed set of the relative (geometric) Frobenius, and
  over F_q the absolute Frobenius fixes every point too, so "Fr_h fixes Support(D)" (Lemma 5.9) carries no information.
  The relative factor Fr^r_h rotates the circle and has no fixed points unless h ∈ p^Z, where it is trivial (Lemma 5.8);
  the arithmetic factor Fr^a_μ moves H to μH and multiplies degrees by μ (Lemma 5.7). No finite fixed set on C_p carries
  a ψ-type count. (iii) The only tower available is the union over p, whose genus is π(x) (template :39–40). (Lemma
  5.18's p^n-filtration, where p^n normalises Dim_R and ‖f‖_p bounds the p-adic slopes, is at most an analogy with the
  g5 coupling of degree and scale; the genus never moves in it. Revision 1 called it the coupling itself; withdrawn.)
- 1805.10501 :764–766 (READ): in [26] = 1603.03191 "H^0 is defined using global sections while H^1 is introduced by turning
  Serre duality into a definition". So the type-II RR has no independent H^1; its RR is the definition of H^1 plus
  Thm 5.17(i). Track A should note this when it asks which direction of RR BS uses: the lower bound l(D) ≥ deg D + 1 − g
  is the content, and on C_p that content is Thm 5.17(i), Dim_R H^0(D) = deg D for deg D ≥ 0 — true, real-valued, and about
  piecewise-affine functions on one circle.

### 3.3 Connes–Consani, the Riemann–Roch strategy and the zero-carrying objects (CITED-READ)

- 1805.10501 §3: RH ⇔ s(f, f) ≤ 0 for all f with ∫f d*u = ∫f du = 0 (12), s(f, g) = N(f ⋆ g̃) with N(h) = Σ Λ(n) h(n) +
  archimedean term (13); s(f, f) = D • D for D = ∫ f(λ)Ψ_λ d*λ on the square of the scaling site (14). "The key missing
  step is provided by the implementation of a Riemann-Roch formula whose topological side is ½ D • D" (:815–818); the
  five steps (:1022–1036), step 3 (the HRR on Γ²) "the most problematic" (:1037); the strategy is Weil's square route
  (Mattuck–Tate, Grothendieck), not Bombieri–Stepanov. The existence part of RR "is the hard part" (:77–78).
- 2307.06748 §2: the counting function N(u) = (d/du) Σ_{n<u} n Λ(n) + κ(u) with N(1) = −∞ "reflects the density of the
  zeros" (:224–229); footnote 3: "the number of zeros of ζ is infinite, and so is the dimension of the (mysterious)
  cohomology H^1(C)". The curve C is X_Q = Q^×\A_Q/Ẑ^× with the scaling action of R*_+ "in analogy with the action of the
  Frobenius automorphism on the points of a curve over the algebraic closure" (:240–246).
- 2602.15941 (Feb 2026) Intro (:121–126, paraphrased, two sentences): the "apparent paradox concerning the genus of the
  arithmetic curve Spec Z": the trivial ideal class group "suggest[s] a curve of genus zero", while the spectral
  realization of the zeros and the explicit formulas "strongly suggest" a curve of infinite genus. Verbatim later: "Here,
  the arithmetic curve has infinite genus (g = ∞)" (:230) and "Spec Z should be regarded as a curve of infinite genus"
  (:830). This is the authors' heuristic; the paper defines no Riemann–Roch and no dim H^1, and the only source it gives
  for the value ∞ is the zeros. "a decisive departure from the classical
  function field analogy. There, the spectral theory arises from the action of the Frobenius endomorphism on the
  Jacobian. Here, we rely on the action of the idèle class group acting by translations" (:428–432); translations have no
  non-trivial fixed points, and the fixed points recovering the explicit formula live on the boundary monoid (:432–436).
- 2609.00299 (Aug 2026) Prop 7.3: global sections of the compactified absolute curve are the Frobenius fixed points and
  reduce to the constants F_{1^2}; Frobenius restricted to odd n; the archimedean component is "genus zero" (:167).
- Ingredients for this family. (i) ABSENT: there is no RR on the scaling site, its square, the adele class space or the
  Jacobian; CC say so. The degree of Ψ_λ is λ, continuous, and this is exactly the "degree-averaged Hecke = R_{>0}
  scaling" direction the function-field filter located (FUNCFIELD_FILTER §3–4). (ii) PARTIAL: the Frobenius exists as a
  one-parameter family of correspondences with no finite fixed set carrying a count; in the trace formula the local
  terms come from fixed points of the C_Q-translations on the Abel–Jacobi range (2602.15941 :432–436) and, in Deninger's
  picture, from periodic orbits of length log p. Part (c) of the vanishing lemma has no functions to act on. (iii)
  ABSENT; the authors' own heuristic is g = ∞.
- The authors have thus themselves written down the template's genus dichotomy: the Picard side is genus 0 and the
  spectral side is genus ∞. A BS transcription needs something strictly between (template: Ω(logloglog x) ≤ g(x) =
  e^{o(log x)}); neither of CC's objects is there, and the Jacobian paper's answer is the heuristic g = ∞, which belongs
  to the square route (track D), not to BS.

### 3.4 Arakelov effectivity: van der Geer–Schoof, Borisov, Bost, Groenewegen, Gillet–Soulé

- vdG-S math/9802121 (CITED-READ). Prop 1: h^0(D) − h^0(κ − D) = deg D − ½ log|Δ|, proved by Hecke's functional equation
  / Poisson (:316–333); ½ log|Δ| "may be seen as the analogue of g − 1" (:313–315); "we do not have a definition of h^1(D)
  without recourse to duality" (:339–340). Effectivity e(D): "if one of the x_σ becomes negative, the effectivity tends
  doubly exponentially fast to 0" (:237–239). Prop 2 and Cor. 1 (:647–707): for deg D < 0, h^0(D) is doubly-exponentially
  small, "the analogue of the geometric fact that H^0(D) = 0 whenever D" has negative degree (:707); h^0 is never exactly 0. Prop 3: h^0(D) ≤ deg D + h^0(O_F) for deg D ≥ 0, conditional on
  the conjecture that h^0 on Pic^0 is maximal at the trivial class (:815–824; proved for quadratic fields by Francini).
  §6: η(F) = k^0(O_F), η(Q) = π^{1/4}/Γ(3/4); "h^0(κ) should be viewed as the arithmetic analogue of the genus" (:868–870).
  Clifford analogue conjectured (:843–851).
- Borisov math/9807151 (CITED-READ). Thm 5.1: H^1(D) as a compact ghost-space with a measure; Cor 5.1 h^1(D) = h^0(K − D);
  Thm 5.3: h^0(D) − h^1(D) = deg D − ½ log Δ "recovering the RR theorem of van der Geer and Schoof (first proven by Tate in
  his thesis)" (:937–938). §6(3): ζ_F as ∫_{Pic} e^{s h^0(D) + (1 − s) h^1(D)} d[D]; "We leave it to the RH specialists to
  figure out if it could be of any use" (:985–986).
- Bost 1512.08946 (CITED-READ). (2.2.1)–(2.2.3): h^0_θ(E) = log Σ e^{−π‖v‖²}, h^1_θ(E) = h^0_θ(E^∨), h^0_θ − h^1_θ = deg E,
  "similarity … with the Serre duality and the Riemann-Roch formula for vector bundles over an elliptic curve"
  (:1334–1336); (2.2.6) with −½ log|Δ_K|·rk E; Prop 2.3.1: h^0_θ, h^1_θ ≥ 0 and > 0 for positive rank; (2.3.2) h^0_θ(E) ≥
  deg E (Riemann inequality).
- Groenewegen JTNB 2001 (Numdam, CITED-READ for the structure; the inequality in Thm 2.1/7.4 did not survive text
  extraction, so its constant is CITED-ABS): an arithmetic Clifford theorem for the vdG-S h^0 of metrized line bundles.
- Gillet–Soulé 1992 (CITED-ABS; Springer paywalled). Statement READ in Bost's Bourbaki exposé 731 §1.4: the arithmetic RR
  problem is to compute the Arakelov degree of the determinant of cohomology λ(E) with its Quillen metric; the "naive"
  form counts sections s with sup‖s‖ ≤ 1 (:338–352); GS's formula "makes appeal to arithmetic intersection theory and
  arithmetic characteristic classes" (:438–442).
- Ingredients. (i) Formal P throughout: deg D free, the genus-like constant ½ log|Δ| fixed; no scale, no count. The BS
  positivity step "non-zero section ⇒ deg ≥ 0" is PRESENT only for the integer-valued H^0 (f ∈ Q^×, |f|_v ≤ e^{D_v} for all
  v forces deg D ≥ 0 by the product formula — PROVED, standard; the same is CC's :710). For the real-valued h^0 it is
  replaced by inequalities: Bost's h^0_θ ≥ deg (2.3.2) with h^0_θ > 0 always (Prop 2.3.1), vdG-S Prop 3 (conditional
  upper bound h^0 ≤ deg + h^0(O_F)), Groenewegen's Clifford bound. So the family does have inequalities, not only the
  Poisson identity (revision 1 said "counting identities"; withdrawn); they fail BS's purpose because none takes a zero
  of any L-function as input. g5 §4 computed that vdG-S cannot produce the archimedean log² term (COMPUTED there; cited).
  (ii) ABSENT: no Frobenius on Arakelov divisors; no derivative; no fixed points. (iii) ABSENT: a tower of number fields
  raises ½ log|Δ| (½ log|Δ| ~ ½ n p^n log p along the cyclotomic Z_p-tower, superlinear in the degree p^n, while the root
  discriminant ≈ p^{n+1−1/(p−1)} grows linearly, FROM MEMORY; ½ log|Δ| ~ ½ φ(n) log n for Q(ζ_n), template :64).

### 3.5 F_1 approaches: Durov, Haran, Lorscheid, Borger, Buium

- Durov 0704.2030 (CITED-READ at the cited lines): "there are a lot of interesting theorems offering bounds for the
  number of lattice points inside a convex set, starting with Minkowski theorem. So one might think of these theorems as
  some 'Riemann–Roch theorems' for Spec Z-hat" (:3430–3436); intersection theory "suitable e.g. for a discussion of
  arithmetic Riemann–Roch theorem" is a goal (:16370–16376) and the geometric properties needed "for proving any sort of
  Riemann–Roch theorem" are "postponed … until a subsequent work" (:16531–16534). No RR, no Frobenius.
- Haran 1508.04636 (CITED-READ at the cited lines): the arithmetical plane Spec Z ⊗_{F{±1}} Spec Z (§2.9, §13); he quotes
  CC14: "This translation would require in particular an adequate version of the Riemann-Roch theorem in characteristic
  1" (:706) and proves none. §14.2 (:720–760) gives an even derivation d: Z → Ω^1 with d(nm) = n d(m) + m d(n),
  d(n + m) = d(n) + d(m) + {n choose m}-type correction, d(n) = Σ_p v_p(n)(n/p) d(p), Ω^1 free abelian on the d(p). This is
  a Frobenius-free "arithmetic derivative" that reads off factorisation; there is no notion of order of vanishing at a
  point of Spec Z beyond v_p, and d does not kill p-th powers (d(n^p) = p n^{p−1} d(n) ≠ 0). Not a vanishing lemma.
- Lorscheid 1801.05337 (CITED-READ §1.2, §3.1): the survey's RH section recalls Weil's proof through the diagonal and the
  Frobenius twist in C × C (:526) and Borger's definition of an F_1-variety as a scheme with Frobenius lifts (:557). §3.1
  (:980–987) lists the compactifications of Spec Z and the arithmetic surface Spec Z ×_{F_1} Spec Z of Durov, Haran,
  Lorscheid 2014 and Takagi ("none of these ideas have been pursued further to the authors knowledge") and points to
  Connes–Consani's programme around the Riemann hypothesis (:983–987). The survey itself states no RR.
- Borger 0906.3146 (CITED-READ). Λ-structure = commuting Frobenius lifts ψ_p for all p. Non-example 2.9: a connected
  smooth proper curve C/Q of genus g ≥ 1 with a smooth proper model over Z[1/M] "has no Λ-structure", proof read (g ≥ 2:
  ψ_p would be a finite-order automorphism on the generic fibre yet Frobenius on C_{F_p}; g = 1: ψ_p = translation + ϕ
  with ϕϕ̄ = p, impossible to hold at all p). Intro: translating Weil's proof "should be done", but "since the current
  version of our theory says nothing about the archimedean place of Q, it is hard to imagine this succeeding without
  further ideas" (:219–224). What 2.9 proves is exactly this and no more: a smooth proper curve of genus ≥ 1 over Z[1/M]
  (an arithmetic surface; the genus is that of C_Q) has no Λ-structure, i.e. no commuting family of Frobenius lifts ψ_p at
  every p ∤ M; the g ≥ 2 argument excludes even a single ψ_p, the g = 1 argument needs all sufficiently large p. Non-example
  2.9 says nothing about Spec Z-bar, C_p or any Arakelov or Connes–Consani object, none of which is a scheme over Z[1/M];
  "the only endomorphism of Z is the identity" is true (PROVED, trivial) but carries no genus information. On toric
  varieties Borger's text runs the other way from revision 3's wording (which copied bb's B1): toric varieties DO carry
  "a certain natural, 'toric' Λ-structure" (:189), and the hope is the converse, "if all Λ-varieties can indeed be built
  from toric varieties with the toric Λ-structure" (:191–192). The broader rigidity statement in the paper (Thm 0.1,
  h^{i,j} = 0 for i ≠ j on a smooth proper Λ-scheme) was not used here. Revision 1's "theorem-level dividing line" is
  withdrawn; the expectation that a global Frobenius and a positive genus exclude each other over Z is this memo's (B's)
  expectation, unattributed to any source.
- Buium 1308.5194 (CITED-READ §1.2.1): δ_p a = (a − a^p)/p, the analogue of d/dt, with δ(ab) = a^p δ(b) + b^p δ(a) + p δ(a)
  δ(b); φ(a) = a^p + p δ(a) is a Frobenius lift. Constants δ(a) = 0 ⇔ a^p = a, i.e. a ∈ {0, ±1} for odd p and a ∈ {0, 1} for
  p = 2 (PROVED, one line) — the bases S[±1] of 2205.01391 and S of 2306.00456, which is pleasing but not an ingredient. δ_p is local at one prime, acts on numbers not on
  functions with zeros, and there is no statement of the form "δ_p^{(k)}(f^p) = 0 for k < p"; the characteristic-p
  identity d(f^p) = 0 has no lift because p is not zero in Z.

### 3.6 Deninger's foliated dynamical systems (CITED-READ)

- 0709.2801: "If X/Z is flat, there is no Frobenius and hence no analogy with a discrete time dynamical system" (:106);
  the flow's generator θ "plays a similar role as the Frobenius morphism on étale or crystalline cohomology" (:233–234);
  "In general, the cohomologies will be infinite dimensional Fréchet spaces" (:235); the explicit formula is read as a
  transversal index theorem (§3), which g5 §4 independently found to be the shape of the window form ("Lefschetz-shaped,
  not Riemann-Roch-shaped").
- 1807.06400: constructs spaces with commuting injective Frobenius endomorphisms F_p; closed points x_0 ↔ compact packets
  of periodic orbits of length log N(x_0); "There are no fixed points of the flow" (:100); the systems are infinite
  dimensional (:219–221); H^0 of the foliation is one-dimensional.
- Ingredients: (i) ABSENT (no RR; Lefschetz instead); (ii) PARTIAL (continuous Frobenius, no fixed points, no functions
  with vanishing orders); (iii) ABSENT (dim H^1 = ∞). The foliation cohomology is defined without the zeros (:226–236),
  so under item 4 it is not circular. Under v2's run the framework's first failing item is 1 (it has no steps that derive
  Weil's bound over F_q), then 2; item 5 fails as well (no RR, no scale).

### 3.7 Towers: Iwasawa and F_{1^n}

- Iwasawa (1211.4140 Thm 1–2 CITED-READ; the constant-field analogy FROM MEMORY, Iwasawa 1959): a Z_p-extension K_∞/K
  is modelled on F_{q^{p^∞}}·X; A_L ≅ (Q_p/Z_p)^λ ⊕ M, with λ = λ(L/l) an invariant of the Z_p-field L, i.e. of the whole
  tower (Thm 1). Thm 2 is a Riemann–Hurwitz-type comparison across a degree-p cover L/K of Z_p-fields, λ_L = [L:K] λ_K +
  (p − 1)(h_2 − h_1) + Σ_{w∤p}(e(w) − 1), under which λ changes; it is not a statement that a genus stays fixed up a tower.
  What is non-circular here is λ itself (defined from class groups and ramification, item 4 PASS). But the theory
  controls the p-primary class groups (the analogue of #J(F_{q^n}) through the p-adic L-function), not the complex zeros
  of ζ; there is no RR at any layer and no inequality on zero positions; and the genus analogue ½ log|Δ_{K_n}| grows
  superlinearly in the degree p^n (log|Δ| ~ n p^n log p for Q(ζ_{p^{n+1}}), FROM MEMORY), while the root discriminant
  |Δ|^{1/p^n} ≈ p^{n+1−1/(p−1)} grows linearly; neither behaves like a fixed genus. In Iwasawa's analogy the Z_p-extension
  itself plays the constant-field tower F_{q^{p^∞}}·X, and for a curve one has λ ≤ 2g with μ = 0 (FROM MEMORY): λ is the
  tower's invariant, bounded by twice the genus, not a genus function of a scale.
- F_{1^n} (0806.2401 CITED-READ): F_{1^n} ⊗_{F_1} Z := Z[T]/(T^n − 1) (1), F_{1^n} ⊂ F_{1^m} for n | m (17), the authors
  warn that it is "unjustified to consider the inductive limit F_{1^∞} = lim F_{1^n} of the extensions (17) as the
  algebraic closure of F_1" (:292–293; revision 1 cited this line for the opposite, corrected), σ_n = Frobenius
  correspondence (Prop 5.1, §6.2). As an analogue of extension of constants
  this is Weil's 1939 remark (cyclotomic ↔ constant field; CC cite Weil [32]) made into a system. The genus is not fixed
  (template :64) and Z[T]/(T^n − 1) is not a domain, so there is no curve at level n to carry an RR.

## 4. Synthesis

1. **No single construction supplies all three.** The strongest two-of-three cases:
   - CC's C_p: (i) formal + (ii)(a). Missing: a finite relative-Frobenius fixed set carrying a count (Fr^r_h rotates the
     circle; Fr^a_μ rescales degrees) and a tower (union = genus π(x)).
   - CC's Spec Z-bar (both versions) and the Arakelov theta-RRs: (i) formal + (iii) trivially. Missing: any Frobenius, any
     count, any scale; and the genus is bounded, which the template's Littlewood argument (PROVED as stated) excludes.
   - Iwasawa: (iii) partial + (ii) at the cohomological level. Missing: an RR (and the complex zeros).
   - The scaling site / Jacobian of Spec Z / Deninger: (ii) partial. Missing: an RR (CC's own "key missing step") and a
     finite genus (CC: g = ∞; Deninger: infinite-dimensional).

2. **The dividing line is a reading of the literature, not a theorem.** The objects on which CC prove a Riemann–Roch
   are the bounded-genus ones (genus 0 in the S version's words; elliptic type on C_p), and on them the Frobenius either
   does not exist (Spec Z-bar) or has no finite relative fixed set carrying a count (C_p: Fr^r_h rotates, Fr^a_μ
   rescales). The objects that carry ζ's zeros are, in CC's heuristic, of infinite genus (2602.15941), and their Frobenius
   is a one-parameter family whose trace-formula local terms come from fixed points on the Abel–Jacobi range (CC) or
   from periodic orbits (Deninger), not from a finite set X(F_q). The only theorem nearby is Borger's 2.9, about curves
   of genus ≥ 1 over Z[1/M], which does not reach any of these objects. BS needs the middle: a finite relative fixed set
   of size N_1, a finite non-circular g along the scales, and an RR. The genus window (template, Correction) says the
   middle for ζ is g(x) unbounded but e^{o(log x)}; no object on record is there, and the two literatures each sit on one
   side of it. That is a survey finding.

3. **Agreement with the earlier filters.** The function-field filter put the sign on the degree-averaged Hecke = R_{>0}
   scaling; that is where CC's Ψ_λ live, and that object has no RR. g5 found the window form Lefschetz-shaped; Deninger
   reads the explicit formula the same way; CC §9.1 of 2602.15941 reads it as a Lefschetz trace formula for translations.
   Every zero-carrying structure in the literature is a trace formula, and no trace formula is a Riemann–Roch inequality.

4. **What is PRESENT that A should know.** The BS positivity step in its integer form ("a non-zero f with D + (f) ≥ 0
   forces deg D ≥ 0") holds on Spec Z-bar with the set-theoretic H^0 (product formula; CC :710). The absolute Frobenius on
   C_p multiplies vanishing orders (Lemma 5.18(ii)). These are real, and they are not enough: positivity without a count
   bounds nothing.

## 5. KT-FF1 v2, items 0–6 on paper, per candidate (K11: B owns this run)

### 5.0 How a candidate becomes a mechanism, and the three shapes

A Riemann–Roch theorem is not a mechanism. To run items 0–6 I attach to each candidate C the mechanism M_C it is a
candidate for, in one of three shapes:

- **BS-shaped.** M_C is the Bombieri–Stepanov dependency graph (track A) with slot (i) filled by C's Riemann–Roch, slot
  (ii) by C's Frobenius and slot (iii) by C's tower; empty slots are recorded as empty. Over F_q every slot reverts to the
  curve's own RR, Frobenius and constant-field tower, so M_C restricted to function fields is BS itself. Over Z the first
  step of M_C, used identically in U2 (item 2) and U3 (item 3), is: INPUT STEP — "from F, form the compactified arithmetic
  curve X̄_F := Spec O_K-bar of the smallest number field K such that F divides ζ_K as a product of Artin L-factors, with its
  divisor theory". For ζ, K = Q; for L(s, χ_5), K = Q(√5); for DH, EP5, EPQ2 and G no such K exists (DH is entire, EP5 and
  EPQ2 have no Euler product, G has a double pole at 1 and pole rows on Re s = 0 and Re s = 1, none of which a product of
  Artin L-factors of a number field has). That is what C's RR is about. Candidates: CC Spec Z-bar (S[±1] and S), CC C_p, vdG-S / Borisov / Bost / Groenewegen,
  Gillet–Soulé.
- **Weil-square-shaped.** Two readings are scored separately (R6). (W-CC) CC's Riemann–Roch strategy as written
  (1805.10501 §3, five steps), built on Q's Scaling Site and adele class space: over F_q it is Weil's proof; over Z its RR
  (step 3, HRR on Γ²) is the open target; on a fake F ≠ ζ it has no object, since the Scaling Site is Q's. (W-gen) the
  generic Weil criterion (12), RH_F ⇔ s_F(f, f) ≤ 0, formulable for any L-function with a Γ-type functional equation and an
  explicit formula. By K4 and Addendum 7 RR-square (hence W-CC) is the round's comparison and not a stop-rule candidate,
  recorded as "has the 5a shape; 5b does not apply; not a KT-FF1 candidate"; I run the items anyway. Both readings fail
  item 2, so neither affects either stop rule (§6).
- **Frameworks.** Objects with no step that produces a bound on anything: Jacobian of Spec Z, twistor line, Deninger's
  systems, the Iwasawa and F_{1^n} towers, Borger, Buium, Durov, Haran, Lorscheid. Items 1 and 2 cannot be run on them
  (no steps); under v2 this is recorded as FAIL with the item named, not as out of scope (K4's last sentence, applied by
  analogy).

Inputs used for the fakes (all CITED-READ from wall6/Q1/dictionary.md and bb's review): DH is entire with
r = 0, x-support log n for 5 ∤ n, real sign-indefinite non-integral weights, Γ_R(s+1), d = 1, q = 5 (dictionary :357);
EP5 and EPQ2 have the pole at 1 and no Euler product (:355–356); G = ζ·Z_fake(3^{−s}) has an Euler product over the actual
primes with positive integer weights c(3^k)/log 3 = 1 + N_k, Γ_R, a double pole at 1 and simple poles at 1 + 2πik/log 3
and 2πik/log 3, k ≠ 0, and ζ's zeros plus the FF rows (:371, §4.2, Lemma G0); the FF fake has P = 1 − 2T + 9T² − 6T³ + 9T⁴,
q = 3, |α| = 2.6145 > √3, N_8 = 8964 > 6967 (REVIEW_KTFF1 K3; dictionary :365).

### 5.1 Uniform arguments (so the table can be short)

**U0 (item 0, BS-shaped).** The only conclusion a BS-shaped M_C can state for ζ is the template's |ψ(x) − x| ≤ (2g + 1)√x
with g the genus of C's RR: g = 0 (CC over S, 2306.00456 :63–64, 2307.06748 :59–60; the S[±1] version states no genus and is read the same way), g = 1 (C_p, Thm 5.17 elliptic type; the
Arakelov θ-RR, where ½ log|Δ_Q| = 0 plays g − 1 and Bost compares to an elliptic curve), or vdG-S's genus analogue
h^0(κ_Q) = log η(Q) = log(π^{1/4}/Γ(3/4)) = 0.0829 (§6). All bounded. Littlewood's Ω±(√x logloglog x) refutes every one
of them (template :36–38, PROVED as stated). Büthe's 0.94√x up to 10^19 is consistent with all of them, which is why
numerics cannot see this (template :38). A candidate that declines to transcribe has no conclusion, which item 0 also
rejects ("no RH content cannot PASS"). FAIL 0 for every BS-shaped candidate; this is bb's K5 example made general.

**U1 (item 1, BS-shaped).** M_C over F_q is BS. Item 1 then passes exactly if BS passes it, which is track A's anatomy
and the gate's "kills no theorem" calibration (N2), not anything C supplies. The FF negative control fails at BS's first
step that uses the curve: the Riemann–Roch spaces L(D) on X are undefined for the FF fake because no curve has that zeta
(its inverse roots have |α| = 2.6145 > √3, PROVED by Weil's bound; K3). I record "PASS by BS, vacuous for C": a pass
earned entirely in the half of the dictionary where C plays no part says nothing about C.

**U2 (item 2, BS-shaped).** M_C's INPUT STEP (§5.0) needs a number field K with F | ζ_K as a product of Artin L-factors.
None exists for DH (entire; every Artin L-factor of a Dedekind zeta continues to a function with at most a simple pole at 1
and ζ_K itself has one), for EP5 or EPQ2 (no Euler product; Artin L-functions have one), so M_C is undefined on all three
at the input step. K6 says such a failure counts only if M_C is also DEFINED on G and fails there at the single pole or
Ramanujan (Addendum 6 E1: Ramanujan is G's own axiom). G is not of the form either (double pole at 1; pole rows on
Re s = 0 and Re s = 1; dictionary :371), so M_C is undefined on G at the same input step. The vacuous-pass clause
therefore applies and item 2 is FAILED. Independently, a BS-shaped M_C has an empty slot (ii) (§2: no candidate supplies a
Frobenius with a finite fixed-point set), so even on ζ the chain stops before any Stepanov step; there is no
"upper-bound step" for DH to fail at (bb N4). FAIL 2 for every BS-shaped candidate.

**U3 (item 3, any candidate with an object-dependent step).** Scored with the SAME input step as U2 (R5). For BS-shaped
M_C it is the INPUT STEP of §5.0: on (genus-2 curve over F_3, FF fake) the function-field form "the curve X with ζ_X = F"
is defined for the curve and undefined for the fake (no curve has P as its L-polynomial, Weil's bound); on (L(s, χ_5), DH)
the step is defined for L(s, χ_5), with K = Q(√5) (L(s, χ_5) = ζ_K/ζ is an Artin factor of ζ_K), and undefined for DH,
which divides no ζ_K. For the frameworks that take a number field or arithmetic scheme as input (Iwasawa, Deninger) the
analogous step "from F, form the arithmetic object whose L-function F divides" is defined for Q(√5) and undefined for DH. PASS 3 for every BS-shaped candidate, for the
Weil-square strategy, for Deninger and for the Iwasawa tower. Item 3 in its v2 form does not discriminate among these;
the candidates with no object-dependent step at all (frameworks without F as input) have no named step and FAIL 3.

**U5 (item 5).** 5a needs "a Riemann–Roch valid at every divisor degree at each fixed scale x"; K4 rules that a RR with
no scale x fails item 5. No candidate has both an RR and a scale: the RRs (CC, Arakelov, GS) have no scale, and the
objects with a scale (ψ-bounding routes) have no RR. 5b needs g(x) unbounded and e^{o(log x)}, PROVED without the zeros or
marked as the open target: the bounded-genus RRs are not unbounded (Littlewood); the zero-carrying objects have no
genus function at all (CC's g = ∞ is a heuristic, 2602.15941 :230; Deninger's dim H^1 = ∞, :235, is not a function of a
scale); the towers' genus analogue ½ log|Δ| grows superlinearly in the degree with no ψ-scale attached. FAIL 5 for every
candidate.

**U2′ (item 2, Weil-square; B11, R6, R9).** (W-CC) CC's strategy is built on Q's Scaling Site; on DH, EP5, EPQ2 and G it
has no object (there is no DH Scaling Site), so it is undefined at its first step on all four, including G: by K6 the
undefinedness does not count, and item 2 FAILS vacuously. (W-gen) The generic criterion (12), RH_F ⇔ s_F(f, f) ≤ 0, is an
equivalence whose derivation (explicit formula, then the rewriting of N(f ⋆ f̃) as a quadratic form) is valid for any
L-function with a Γ-type functional equation and an explicit formula; no step of it uses multiplicativity, the single pole
or Ramanujan as an inference. On DH the equivalence holds and the inequality fails because RH_DH fails (gate 3: the window form's bottom even
eigenvalue first turns negative at L* ≈ 1.713, −5.97e−30 at N = 192, COMPUTED there, g3_near_kernel.md :129–133; the
inequality's failure is PROVED from any certified off-line zero). That is a numerical failure of the conclusion, which K7
and K12 say names no step. The same on EP5 and EPQ2 (pole at 1, functional equation, off-line zeros). G is argued
separately (R9): G has the Euler product, a Γ_R functional equation, a double pole at 1 and pole rows on Re s = 0, 1
(dictionary :371). The criterion (12) as written, with the two normalisations removing the poles at 0 and 1 only, is not
an equivalence for G; after the pole rows are moved into the explicit formula's pole term the adjusted inequality fails
because G's FF rows lie off the line (Re s = 0.8748). That is again a failure of the conclusion; no step with the single
pole or Ramanujan as its inference becomes false, so G's case names nothing either. Revision 2's "undefined at the
site-construction step" (for W-gen) and "fails on G at the pole normalisation" were wrong. FAIL 2 under both readings.

**U6 (item 6).** A candidate that produces no statement about zeros of ζ_K cannot declare what it concludes about a real
zero of L(s, χ_D); "agrees with the verified zeros" is then vacuous. FAIL 6 for every BS-shaped candidate and framework.
(CC's RR is Q-specific: Z = S[X] with 1 + 1 = X + X², a d = 1 presentation that would be a KT53(a) step if M_C ever reached
a conclusion. The Arakelov θ-RR is uniform in K and has no d = 1 step and no Siegel-excluding step.) The Weil-square
strategy fed ζ_K is the GRH-for-every-ζ_K branch of CORE :22–24 (Connes' trace formula is for any global field, so no
d = 1 step is named) with no effective Siegel-excluding step: FAIL 6 by the item's "either … or".

### 5.2 The table

PASS/FAIL per item; "by BS" = passed by BS's function-field half with no contribution from C; "n/a→FAIL" = the item has
nothing to run on and v2 records that as a failure with the item named.

| candidate (shape) | 0 conclusion for ζ | 1 curves + FF control | 2 DH/EP5/EPQ2 + G | 3 same-count pairs | 4 non-circular | 5a / 5b | 6 Siegel |
|---|---|---|---|---|---|---|---|
| CC Spec Z-bar / S[±1] (BS) | FAIL: g = 0 → \|ψ−x\| ≤ √x, Littlewood (U0) | PASS by BS; FF fails at L(D) on X (U1) | FAIL: undefined on DH/EP5/EPQ2 and on G (U2) | PASS (U3) | PASS: g = 0 as the memo's reading (2205.01391 states no genus); deg free; no scale used | FAIL / FAIL (U5) | FAIL (U6; d=1 presentation exists but no conclusion) |
| CC Spec Z-bar / S (BS) | FAIL: g = 0 | PASS by BS | FAIL | PASS | PASS | FAIL / FAIL | FAIL |
| CC C_p (BS) | FAIL: g = 1 → \|ψ−x\| ≤ 3√x, Littlewood | PASS by BS | FAIL (input: one prime and Spec Z; undefined on every fake incl. G) | PASS | PASS: elliptic-type RR by Thm 5.17 (no genus stated; g = 1 is the memo's reading); deg ∈ R free | FAIL / FAIL (one circle; union has g = π(x)) | FAIL |
| vdG-S / Borisov / Bost / Groenewegen (BS) | FAIL: g − 1 = ½log\|Δ_Q\| = 0, or h^0(κ_Q) = 0.083 | PASS by BS | FAIL (U2) | PASS | PASS: ½log\|Δ\| non-circular | FAIL / FAIL | FAIL (uniform in K, no d=1 step, no Siegel step) |
| Gillet–Soulé (BS, higher-dim) | FAIL: no ψ-conclusion (a formula) | PASS by BS | FAIL (U2) | PASS | PASS | FAIL / FAIL | FAIL |
| CC RR strategy on the scaling site (Weil-square, readings W-CC and W-gen; K4 / Addendum 7: "has the 5a shape; 5b does not apply; not a KT-FF1 candidate") | PASS: RH, hence Schoenfeld \|ψ−x\| < √x log²x/(8π), g(x) = (log²x/(8π) − 1)/2, consistent with Littlewood and Büthe; RH-strength | PASS as Weil's Hodge-index proof (N2 calibration); FF fails at X × X / Frobenius graph, a step using the curve | FAIL (U2′): W-CC is undefined on every fake including G (Q's Scaling Site), vacuous under K6; W-gen is an equivalence valid for any L-function with FE and explicit formula, and on DH, EP5, EPQ2 the inequality fails because their RH fails, a failure of the conclusion naming no step (K7, K12); G argued separately, same outcome | PASS (U3) | FAIL: the only dimension the framework offers, dim H^1(C) = number of zeros (2307.06748 fn. 3; 2602.15941 heuristic g = ∞), is circular; the dimensions of step 3's HRR cannot be exhibited because the theorem is the open target | recorded per Addendum 5/7: "has the 5a shape; 5b does not apply; not a KT-FF1 candidate" (RR on Γ² is the open step 3; bounds ψ at no scale) | FAIL: GRH-for-all-ζ_K branch, no effective Siegel step |
| CC Jacobian of Spec Z (framework) | FAIL: no conclusion | n/a→FAIL | n/a→FAIL (Spec Z only) | n/a→FAIL | FAIL: g = ∞ chosen to fit the zeros | FAIL / FAIL | FAIL |
| CC twistor line (framework) | FAIL | n/a→FAIL | n/a→FAIL | n/a→FAIL | PASS (vacuous; genus 0 archimedean) | FAIL / FAIL | FAIL |
| Deninger (framework) | PASS as a stated target (RH via spectral positivity of θ on H^1), but no step derives it | FAIL: over F_q the framework recovers étale cohomology and uses Weil/Deligne, it does not derive the bound | FAIL: undefined on DH/EP5/EPQ2 (no arithmetic scheme) and on G (Z_fake is not the zeta of any F_3-scheme: finite-type zero-dimensional zetas have no zeros, positive-dimensional ones have \|α\| = 3^{w/2} by Deligne, CITED-ABS; 2.6145 is not) | PASS (U3) | PASS: foliation cohomology is defined without the zeros (0709.2801 :226–236); dim H^1 = ∞ is an output | FAIL / FAIL | FAIL (first failing item under v2's order: 1) |
| Iwasawa Z_p tower (framework) | FAIL: p-parts of class numbers, no zero-free half-plane for ζ ("no RH content") | FAIL: over F_q gives the structure of Jac[p^∞] over F_{q^{p^∞}}, not Weil's bound | FAIL: input is a number field; undefined on all four fakes | PASS (U3) | PASS: λ, μ, ramification, non-circular | FAIL (no RR) / FAIL (λ is a tower invariant, not a genus along ψ-scales; ½ log\|Δ_{K_n}\| ~ ½ n p^n log p, superlinear in the degree) | FAIL (nothing on complex real zeros) |
| F_{1^n} / BC tower (framework) | FAIL | n/a→FAIL | n/a→FAIL | n/a→FAIL | PASS (discriminants) | FAIL / FAIL | FAIL |
| Borger Λ-rings (framework) | FAIL | n/a→FAIL | n/a→FAIL | n/a→FAIL | PASS (vacuous) | FAIL / FAIL | FAIL |
| Buium, Durov, Haran, Lorscheid (frameworks) | FAIL | n/a→FAIL | n/a→FAIL | n/a→FAIL | PASS (vacuous) | FAIL / FAIL | FAIL |

Nothing in this table is algorithmic, so there is nothing for track C to run numerically on B's candidates (K11); the
automatic numerical failure of the transcribed conclusion on DH and EP5 (K12) names no step and is not used here.

## 6. The two stop rules (consequences of the corrected cells)

- **The user's condition (items 1 and 2).** FIRES. No BS-shaped candidate passes item 2: each is undefined at its input
  step on DH, EP5 and EPQ2 and equally undefined on G, so K6's vacuous-pass clause bites, and each has an empty slot (ii)
  so there is no Stepanov step for DH to fail at. No framework passes item 1 or item 2. The Weil-square strategy (CC
  1805.10501 = RR-square's CC form), which K4 and Addendum 7 already remove from candidacy, also fails item 2 in both
  readings (U2′): as CC's strategy it is undefined on every fake including G; as the generic criterion it fails on DH only
  because RH_DH fails, which names no step. So nothing passes items 1 and 2, under any reading of item
  1's bullets. Revision 2's two "readings for the gate to fix" are withdrawn (B13); none is needed.
- **The lead's screen (items 4 and 5).** FIRES. Item 5a has no instance (no candidate has an RR at a scale at which it
  bounds ψ); item 5b has no instance (no candidate has a non-circular genus function that is unbounded and e^{o(log x)}).
  Item 4 is passed by the bounded-genus RRs, by Deninger (B12) and by the towers, and failed by the scaling-site strategy
  and the Jacobian (K8 refuted by bb: the Jacobian's only source for ∞ is the zeros); it does not matter, because 5 fails
  everywhere.
- **Independent kill (item 0, K5).** Every BS-shaped candidate's transcribed conclusion has bounded genus and is refuted
  by Littlewood.

## 7. Calibration discipline (CORE :40–44, quoted in Addendum 5), on paper

- **BS-shaped candidates.** They take no L-function as input: the Arakelov divisors of Spec Z-bar are the same object
  whether one is thinking of ζ, DH, EP5 or G. Run on a fake they are undefined at the input step, and the input step's
  inference uses nothing a fake breaks (it uses the existence of a number field). So the failing axiom cannot be named
  (KT54 blindness), and by CORE (i) they do not pass the calibration set. CORE (ii), consistency with the verified zeros
  of quadratic ζ_K, is vacuous for a mechanism with no zero statement. NOT PASSED.
- **Weil-square strategy (for the record; not a candidate).** DH, EP5, EPQ2, G: the equivalence RH_F ⇔ s_F(f,f) ≤ 0 is
  valid for each (they have a functional equation and an explicit formula), and s_F(f,f) ≤ 0 fails for each because its
  RH fails: a failure of the conclusion, naming no step (B11; K7, K12). So on these four fakes the criterion does not
  fail "at exactly the axiom that fake breaks, with the failing step named": CORE (i) is not met. TW, BDR-deletion, PT2:
  (12) is not formulable (no Γ-FE / no explicit formula with prime-power support), so the criterion is undefined at its
  first line; that does name the right axiom, but a mechanism must name it on every fake. N8 / ζ_A: no FE, same. Quadratic
  ζ_K: s_{ζ_K}(f, f) ≤ 0 for test functions concentrated below the verified heights is consistent with the verified zeros
  (no contradiction known). Calibration NOT PASSED; kill test failed at 2, 4, 5 and 6; verdict NO.
- **Frameworks.** No steps to run. NOT PASSED.

## 8. What would change the verdict (smallest statements), without proposing to prove them

- A Riemann–Roch theorem on a single object X_ζ with (a) a genus g(x) defined without the zeros, unbounded but e^{o(log x)}
  (5b), (b) a global Frobenius with a finite fixed-point set whose cardinality is a ψ-type sum at scale x (so that 5a's
  "scale" exists), and (c) a degree free of x (5a). If X_ζ were a smooth proper curve of genus ≥ 1 over
  Z[1/M], (b) in the form of commuting Frobenius lifts at every p ∤ M would contradict Borger's 2.9 (§3.5); for every
  other kind of object, which is every candidate here, no theorem forbids (a)+(b), and the incompatibility is B's
  expectation; CC's two objects sit at genus 0 (their words, S version) and at the heuristic g = ∞ (§3.3). The literature contains no candidate
  object; it is not that a candidate failed a step.
- **The user's condition (items 1 and 2), R10.** A candidate passing items 1 and 2 would be a mechanism M whose over-Z
  steps take F as input (not a number field), whose first false or undefined step on DH, EP5 and EPQ2 is one whose own
  inference uses the Euler product over the actual primes with non-negative integer local data or its consequences
  (prime-power support, Λ_F ≥ 0, integrality; not Ramanujan, Addendum 6 E1) — on a ψ-bound route, the Stepanov-type
  upper-bound step (bb N4) — and which is DEFINED on G and fails there at the single pole or at Ramanujan. No candidate
  in §2 has an over-Z step that takes F as input at all; that, not any item-4/5 consideration, is why the user's
  condition fires.
- The Weil-square strategy's step 3 (HRR on Γ², 1805.10501 :1026–1032) is RR-square's open construction (track D). From
  B's side it supplies (i) in Grothendieck's n → ∞ form (PLAN :24–25), nothing of (ii)(b) or (iii), and the authors call it
  the most problematic step.

## 9. Files

- B/out/pdf/: 2205.01391, 2306.00456, 2307.06748, 2602.15941, 2606.06604, 2609.00299, 1603.03191, 1805.10501, 1507.05818,
  1502.05585, 1703.02325, 2112.05500, 0806.2401, math_9802121, math_9807151, 1512.08946, groenewegen_2001 (Numdam),
  bost_bourbaki_731 (Numdam), 0704.2030, 1508.04636, 1801.05337, 0906.3146, 1308.5194, 1807.06400, 0709.2801, 1211.4140.
  Two wrong-ID downloads (math_0010110, 1605.05308) are unrelated papers and were not used; gillet_soule_1992.pdf and
  consani_publ.pdf are HTML stubs (paywall / listing). B/out/txt/ holds the pdftotext -layout extractions the line
  numbers above refer to.
- Not read (CITED-ABS or FROM MEMORY, labelled where used): Gillet–Soulé Invent. Math. 110 (1992); Iwasawa Bull. AMS 65
  (1959) and Annals 98 (1973); Kida JNT 12 (1980); Weil 1939 "Sur l'analogie…" (cited through CC); Lang's asymptotic
  formula (cited through CC :50–52); Bombieri Sém. Bourbaki 430 and Iwaniec–Kowalski ch. 11 (track A's sources).
- Also read for revisions 2–3: wall6/Q1/dictionary.md (:355–357, :365, :371, §4.2), gate3/g3_near_kernel.md
  (:120–135), [auditor's tree]/review_ff1/REVIEW_KTFF1.md and REVIEW_B.md (to EOF), PLAN.md Addendum 5.
- math-inc/RiemannHypothesisCurves: cited only (PLAN :27), not fetched.

No pushes; nothing edited outside ff1/B/; no Lean.
