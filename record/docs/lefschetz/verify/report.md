# Referee report: Lefschetz local term at 0 on BC(O(1))

2026-10-12. Referee: `lefschetz-verify`. Subject: `lefschetz/memo.md` (agent `lefschetz-local`), its scripts, and
`gate2/q3_div1_trace.md` §6. I wrote nothing outside `verify/`. conjecture1_proved = False; nothing here bears on positivity.

My files:
- `verify/indep_checks.py` and `verify/indep_checks_output.txt` are independent re-implementations. They do not import the
  memo's code. (A) builds the Lubin–Tate endomorphism [u]_f for f = pX + X^p by solving f∘g = g∘f over Z/p^K. It does not
  use (1+X)^u. It also checks that the multiplicity is invariant under conjugation by random invertible series. (B, C) are
  the Artin and Swan sums for every character mod 2^6, 3^4, 5^3, 7^3, with the conductor taken from its definition.
  (D) recomputes the cut-off trace as an explicit operator trace. ALL OK.
- `verify/lit/var20.pdf` and `var20.txt` hold the text of Varshavsky, arXiv:2003.06815, which I used to check the citations
  below.

Grades: CONFIRMED / GAP (exactly what is missing) / WRONG (with a correction).

---

## Claim 1. The local term is defined in HKW, with no properness needed — CONFIRMED

Checked against `lit/hkw.txt`.
- **HKW §5.3** (hkw.txt l. 3926–4030) sets the following hypotheses: S is a small v-sheaf; f : X → S is representable in
  nice diamonds (Def. 4.1.3: compactifiable, representable in locally spatial diamonds, locally of finite dim.trg);
  c : C → X ×_S X is representable in nice diamonds; F is f-ULA; u ∈ Hom(c₁*F, Rc₂^!F). The class tr_c(u,F) ∈
  H⁰(Fix(c), K_{Fix(c)/S}) exists in this generality. loc_β(u,F) is defined for **β ⊂ Fix(c) closed-open with β → S
  proper**. Properness of c₁ is used only to make u act on Rf_!F. Properness of f is used only for "tr = Σ loc" ("If S is
  a geometric point, f and c are proper, … the usual Lefschetz trace formula holds"). There is **no transversality,
  contraction or "isolated in a strong sense" condition** in the definition. Def. 4.3.11 is the special case x ≅ S.
- **Check for BC(O(1)).** FS Prop. II.2.5(iii) (read in `gate2/q3/fs.txt` l. 3462) says BC(O(1)) → ∗ is "relatively
  representable in locally spatial diamonds, partially proper, and cohomologically smooth". Compactifiability follows from
  partial properness, and the fibres are open perfectoid discs, so dim.trg is finite. FS say neither of these two things in
  so many words, but both are routine. Λ is ULA because the map is cohomologically smooth (FS IV.2). The graph of g_u is a
  closed immersion because the map is separated.
- **The fixed locus.** For every S-point x, ux = x ⇒ (u−1)x = 0 in the Q_p-vector space BC(O(1))(S) ⇒ x = 0. So
  **Fix(g_u) = the zero section ≅ S exactly**, for every u ≠ 1. It is reduced and proper, so β = {0} qualifies. One
  consequence the memo does not stress: the perfectoid fixed locus has no multiplicity. The number p^{v(u−1)} is
  invisible to the fixed-point v-sheaf and can only enter through the local term.
- The HKW quotes ("highly inexplicit", "only settled very recently by Varshavsky", "constant in families", l. 3797–3803)
  are accurate.

## Claim 2. loc_0(u) = 1/|1−u|_p for |u| ≠ 1 — CONFIRMED modulo (L), and (L) is formal

- **Prop. 1 (P¹ toy).** Correct.
  - x ↦ ζx^q with ζ ∈ F_p^× is the F_q-Frobenius of a form P′. P′ ≅ P¹_{F_q} by Lang.
  - Aut(P′)(F_q) ≅ PGL₂(F_q) commutes with g and is transitive on P′(F_q).
  - Transport of structure makes all local terms equal.
  - LV on the proper perfection gives the global traces 1+q and 1+q^{-1}, the latter from (g*)^{-1} on H² = Λ(−1).
  - The brute-force counts in `p1_toy.py` are right.
  - For g itself (contracting, d(Frob) = 0), loc = 1 is also Varshavsky's contracting theorem [Va, Thm 2.1.3], cited in
    2003.06815 Lemma 4.7. That is a consistency check.
- **HKW Prop. 5.3.2** (l. 4060–4092).
  - **Hypotheses:** k perfect; X is separated and perfectly of finite type; c₁ and f∘c′ are perfectly proper; F is
    f-ULA. For the graph of an automorphism of P^{1,perf} all of these hold.
  - **Important convention:** HKW's ♦ is **(Spec R)^♦(A,A⁺) = Hom_k(R, A)**, i.e. points with values in A, not A⁺. So
    (A^{1,perf})^♦(S) = R and BC(O(1))(S) = R°° ⊂ R. This is an open subfunctor (∪_n{|x|^n ≤ |ϖ|}), so the memo's
    description in (i) is right.
  - The schematic local term on the perfection equals the one on imperfect P¹ by deperfection. HKW use the same step in
    the proof of Prop. 5.6.2 and call it "formal nonsense".
- **Lang conjugation (ii).** I recomputed it. With g₀ = [p^kζ] we get g₀^{-1}φg₀(X) = X + Σ(ζ^{j−1}a_j)^{1/q}X^j, and
  φ^{-1}g_uφ = g₀ ⇔ σ(φ)φ^{-1} = [ε′].
  - σ is the inverse of a Steinberg endomorphism (Frob_q twisted by the finite-order ad[ζ]) of the connected unipotent
    truncations G/G_{≥N}. Lang–Steinberg for σ′ = σ^{-1} gives surjectivity of φ ↦ σ(φ)φ^{-1}, via ψ = σ(φ).
  - The fibres are torsors under finite groups. An inverse limit of non-empty finite sets is non-empty, so the map is
    surjective on G(F̄_p) = lim G/G_{≥N}(F̄_p).
  - [ε′] ∈ G holds because [ε′](X) ≡ X mod X², and this also holds for p = 2.
  - CONFIRMED.
- **(L), locality.** It is not stated verbatim in HKW for general correspondences. But:
  - HKW **Lemma 4.3.7** proves it for the identity correspondence (characteristic classes, open immersion U ⊂ X). The
    proof is the single sentence "All constructions are local on X."
  - The proof of HKW Prop. 5.6.2 uses it for perfect schemes ("loc_x(g,A) is insensitive to replacing X, A by U, A|_U
    for U ⊂ X any g-invariant open neighbourhood of x").

  Precise lemma, which I believe is a half-page diagram chase:

  > **Lemma L.** In the HKW §5.3 setting, let j : U → X be open, C_U := c₁^{-1}(U) ∩ c₂^{-1}(U), c_U = c|_{C_U},
  > u_U = u|_{C_U} ∈ Hom(c_{1,U}*F|_U, c_{2,U}^!F|_U) (using j^* = j^! and base change for open immersions). Then
  > F|_U is ULA, Fix(c_U) = Fix(c) ×_C C_U is open in Fix(c), and tr_{c_U}(u_U, F|_U) = tr_c(u,F)|_{Fix(c_U)}.
  > Hence loc_β agree for every β that is closed-open in both fixed loci and proper over S.

  *Proof sketch.* tr_c is the composite Hom(c₁*F, c₂^!F) ≅ H⁰(C, c^!(D F ⊠ F)) → H⁰(C, c^!Δ_*K_X) ≅ H⁰(Fix, K_Fix). Its
  three ingredients are the ULA isomorphism m (Prop. 4.3.5), evaluation, and base change (BC2). Each one commutes with
  restriction along open immersions. **Difficulty: low.** Grade: GAP that is formal. It should be written out once, but I
  see no risk.
- **Conventions.**
  - Pullback by x ↦ ux has Atiyah–Bott weight 1/|1−u|_p.
  - Connes's U(u)ξ(x) = ξ(u^{-1}x) has weight 1/|1−u^{-1}|_p = |u|/|1−u|_p. These are the same statement after u ↔ u^{-1}.
  - The unitary versions agree: |u|^{-1/2}/|1−u^{-1}|_p (the "23" normalisation) = |u|^{1/2}/|1−u|_p (the memo's
    version) = p^{−|k|/2} for |u| = p^{−k}.
  - With χ, Connes's h(u^{-1}) means using χ̄ in place of χ. That is harmless, because cond χ̄ = cond χ.
  - CONFIRMED.

## Claim 3. Stalk for contracting u, costalk for expanding u — values CONFIRMED; as a principle, heuristic

- I recomputed the values independently. Over C, i₀^!Λ[2] ≅ H¹(D∖0, Λ) ≅ Λ(−1) (Kummer class of X).
  - g_p* sends X to X^p, so it multiplies the class by p.
  - Units send X to X·(unit), and the unit is an ℓ-th power, so they act trivially.
  - So tr(g_p | stalk) = 1 = loc and tr(g_{1/p} | costalk) = 1/p = loc, while tr(g_p | costalk) = p ≠ loc. That matches
    the memo.
- **Contracting ⇒ stalk** is a theorem **for schemes**: [Va] = math/0505564, Thm 2.1.3, generalised in Var20 (2003.06815)
  Thm 4.10 and Cor. 4.11 (checked in `verify/lit/var20.txt`). **For v-sheaves it is not a theorem.** Here it holds only
  because the value was computed separately (Prop. 1 plus the transfer).
- **Expanding ⇒ costalk:** I found no theorem, for schemes or v-sheaves. For a perfect-scheme automorphism like Frob^{-1},
  Varshavsky's results do not apply: there is no differential, and the true local term q^{-1} ≠ naive 1.
- Grade: the identities are CONFIRMED for the cases computed. The "principle" is a heuristic and should be labelled that
  way, not "standard".

## Claim 4. The unit shell

- **Prop. 3: CONFIRMED.**
  - The memo's algebra is right: (1+X)^u − 1 − X = (1+X)((1+X^{p^n})^w − 1), with leading term wX^{p^n}.
  - My independent check (A) builds [u]_f for f = pX + X^p by functional equation, not by binomials. It confirms
    ord = p^{v(u−1)}, and conjugation invariance under random invertible series.
  - A general height-1 Lubin–Tate group gives the same answer: [u]_F(X) −_F X = [u−1]_F(X) = [w]_F([p]^n X) ≡ [w](X^{p^n})
    mod p, and X −_F Y = (X−Y)·unit. For a uniformiser π with residue field F_q, the general formula is q^{v_π(u−1)}.
- **Corollary i(u) = i_G(σ_u): CONFIRMED.**
  - v_L(ζ^{u−1} − 1) = φ(p^N)/φ(p^{N−n}) = p^n.
  - Upper jump n, ψ_cyc(n) = p^n − 1, so i = 1 + ψ(n). This matches Wintenberger's compatibility of ramification with
    the field of norms.
- **Special cases.**
  - μ_{p−1}: CONFIRMED modulo (L). The transversality citation is now verified: Var20 **Cor. 4.11(b)**. It needs only
    that d_x(f) − Id is invertible and gives LT = Tr(u_x) = 1 for Λ. Cor. 5.6 covers finite prime-to-p order as well.
  - p = 2, u = −1: recomputed. t ↦ 1/t on P¹_{F̄_2} has the single fixed point t = 1, with (1/t − t) = (1+t)²/t of
    order 2, and tr = 1 + 1 = 2. For p = 2, Ĝ_m *is* the Lubin–Tate group of f = 2X + X², exactly. CONFIRMED modulo (L).
    **WRONG label:** the memo calls this "proved outright" (Prop. 1′ and §7). It uses the same transfer (HKW 5.3.2 plus
    (L)) as Theorem 2, so it is "PROVED modulo (L)".
- **Two overstatements.**
  - (a) "Every imperfect model gives the same i(u)." This was checked only for the Frobenius twists X^{1/p^k}, X^{p^k}.
    The perfectoid disc carries no intrinsic multiplicity. The infimum of v(σx − x) − v(x) over x ∈ m_perf is 0. So the
    conjecture is a statement about this model, and any proof must go through an imperfect or algebraic model.
  - (b) §5: "g_u is not conjugate to anything algebraic of finite order (except p = 2, u = −1)", with the reason i(u) ≠ 1.
    **The reason is wrong.** Finite-order algebraic automorphisms with i = p^n exist (Artin–Schreier, below). The correct
    reason is that g_u has infinite order. The conclusion still holds.
- **Conjecture 4: UPGRADED by the referee to PROVED modulo (L) and a tube lemma (T).** Here is the argument. It should be
  re-checked by someone else; it is mine, not the memo's.
  1. **Interpolation lemma (from HKW Prop. 5.3.1).** Let g, g′ ∈ Aut_{F̄_p}(F̄_p[[X]]) with g(X) − X = aX^m + …, g′(X) − X
     = a′X^m + …, a, a′ ≠ 0, and the same m ≥ 2.
     - Conjugating g′ by X ↦ cX with c^{m−1} = a/a′ (F̄_p^× is divisible) gives a = a′.
     - Over T = the closed perfectoid unit disc in s over Spd C (connected), put h_s(X) = X + (1−s)(g(X)−X) + s(g′(X)−X).
       Then h_s(x) − x = x^m(a + Σ_k e_k(s)x^k), with e_k ∈ F̄_p[s] bounded.
     - For x ∈ R°° and s ∈ R⁺ the bracket is a unit, so **Fix(c_T) is exactly the zero section ≅ T**. It is proper over T,
       and Λ is ULA on the cohomologically smooth D_T → T.
     - HKW Prop. 5.3.1 (base change of loc_β ∈ H⁰(T,Λ) = Λ to s = 0 and s = 1) gives **loc_0(g) = loc_0(g′)**.
     - So loc_0 depends only on m = ord(g(X) − X). This replaces the memo's "finite-jet statement" (step 1 of §9), and
       needs no deformation to the normal cone.
     - Varshavsky's own constancy result (Var20 Prop. 2.5) needs a topologically constant fixed locus. That holds here,
       which is why matching the leading coefficient matters: interpolating different m would split fixed points.
  2. **An algebraic witness for m = p^n.**
     - C: y^p − y = x^d with d = p^n − 1 (prime to p), and σ : y ↦ y + 1.
     - σ fixes only the point ∞.
     - Take z = x^α y^β with pα + dβ = −1. Then p ∤ β, and σ(z) − z = z((1 + 1/y)^β − 1) has valuation 1 + d = p^n.
     - tr(σ | H*) = 1 + (d − 1) + 1 = d + 1, because H¹ = ⊕_{ψ≠1} H¹_c(A¹, L_ψ(x^d)) has dimension d − 1 per ψ and
       Σ_{ψ≠1} ψ(1) = −1.
     - Schematic LV (C is proper, with one fixed point) gives **loc_∞(σ) = p^n**. No Weil pointwise theorem and no
       Katz–Gabber are needed.
  3. **Transfer.** HKW 5.3.2 (C^perf proper, c₁ = σ proper, finite Fix) moves loc_∞ to C^{perf,♦}. (L) then restricts it
     to the tube U = {points reducing to ∞}. This needs:

     > **Lemma T (tube).** Let z be an étale coordinate at ∞ on an affine V ⊂ C with z^{-1}(0) = {∞}. Then
     > z : U → Spd F̄_p[[z^{1/p^∞}]] is an isomorphism, compatible with σ ↔ σ̂.

     *Sketch:* (R⁺, R°°) is a henselian pair, so the étale algebra F̄_p[V] ⊗_{F̄_p[z]} R⁺ has a unique section lifting ∞.
     U = ∩{|f_i| < 1} is open and σ-stable. Difficulty: low.
  4. Combining 1–3 with [u] (m = p^n): **loc_0(u) = p^n = 1/|1−u|_p for every u ∈ Z_p^× ∖ 1**, and every p.
  - The same interpolation (m = 1, leading coefficient −1 or cX^{1/q}) reproves Theorem 2 without Lang.
  - The case p = 2, n = 1 of the Artin–Schreier witness is the memo's t ↦ 1/t (genus 0), so the two agree.

## Claim 5. Question (2): conductor, via Artin's formula — CONFIRMED (conditional on Conj. 4, now on (L) and (T))

- f(χ) = (a_G, χ) = |G|^{-1}Σ_{s≠1} i_G(s)(1 − χ(s)), using a_G(s) = −i_G(s) and the fact that the extension is totally
  ramified (Serre VI §2).
- The integrand (1−χ)/|1−u| vanishes on 1 + p^N Z_p, so the "Pf" difference is an honest convergent integral.
- Independent check (B) is exact in Z[ζ], up to a final numerical comparison. It covers **all characters mod 2^6, 3^4,
  5^3, 7^3**, including p = 2, which the memo did not run. Zero failures.
- The p = 2, conductor-4 value 2 is confirmed.
- **j_! = −Swan.**
  - The arithmetic is right: sw_G(s) = 1 − i_G(s) for s ≠ 1, and the integral (1−χ)(i−1) gives m − 1 = Swan exponent.
    Check (C) passes for all characters.
  - j_!Λ is ULA: Λ and i_{0*}Λ are ULA (proper pushforward), and ULA is stable under cones.
  - **GAP:** additivity of local terms along j_! → Λ → i_*. Varshavsky proves filtered additivity for schemes
    (math/0505564, per its abstract). I found no statement for v-sheaves. It is expected via the ∞-categorical
    formalism, but it is not in HKW.
  - Grade: PROVED modulo additivity.

## Claim 6. Global traces and the boundary bookkeeping

- tr RΓ(D) = 1 and tr RΓ_c(D) = |u|^{-1} are **CONFIRMED**: H¹(D) = 0, H²_c = Λ(−1), and u* acts by the degree. The table
  arithmetic is right.
- **The boundary language is WRONG as a topological statement.** The Teichmüller points μ_{q−1} lie at |x| = 1. They are
  classical points outside the closure of D, which adds only a type-5 point. So they are not "the boundary of D".
- What is true is an accounting on P¹:
  - Contracting: tr RΓ(P¹) = tr RΓ_c(D) + tr RΓ(Z), with Z = {|x| ≥ 1} and tr RΓ(Z) = 1 = loc_∞.
  - Expanding: tr RΓ_Z(P¹) = q^{-1} = loc_∞.
  - In both cases the defect equals Σ over Teichmüller points of loc. It is consistent bookkeeping, not a boundary term.
- For the unit shell there is no algebraic P¹ model, so "the boundary carries 1 − p^n" is just the definition of a defect.
- **Mieda remark: imprecise.**
  - The type-5 point in the residue direction 0 at the Gauss point is fixed by **every** g_u, contracting ones included,
    because D is g_u-stable. So it is not special to the unit shell.
  - Mieda (1011.1720; abstract checked) treats separated smooth adic spaces *of finite type*, and D is not of finite
    type. So his hypothesis is not the relevant test here.

## Claim 7. The proposed next lemma and route

- **The lemma is plausible and is now essentially proved** (Claim 4 above), modulo (L) and (T).
- In the memo's route:
  - Step 1 (jet dependence via Verdier specialisation, as in Var20 §6) is **unnecessary**. Only the leading coefficient
    matters, and HKW 5.3.1 does the deformation.
  - Step 2 (Nottingham order-p element plus Katz–Gabber) works but is overkill. Klopsch's normal form X(1 − aX^d)^{−1/d}
    with d = p^n − 1 matches [u] mod X^{p^n+1}, which is a trivial computation, so `nottingham_jet.py` is not needed. The
    explicit Artin–Schreier curve does the job, and the global LV computation replaces "Weil's pointwise formula".
  - Step 3 (HKW 5.3.2) is fine.
- **Nothing in the route is known to be false.**
- One trap to avoid: interpolating between maps with different m. The fixed points then split, and Varshavsky's Prop. 2.5
  (topologically constant Fix) no longer applies. HKW 5.3.1 still applies with β = Fix ∩ (small closed disc) if that is
  proper, but then it only gives a sum rule.

## Citation audit (the memo's UNVERIFIED items)

| Citation | Verdict |
|---|---|
| Lu–Zheng 2005.08522, Forum Math. Sigma 10 (2022) e10 | CONFIRMED (title, venue, abstract: "local acyclicity is equivalent to dualizability"). |
| Varshavsky 2003.06815 "Local terms for transversal intersections" | CONFIRMED. Main results are **Thm 4.10, Cor. 4.11** (LT = naive when N_x(f) has no non-zero fixed points, in particular when d_x f − Id is invertible), Cor. 5.4/5.6 (finite prime-to-p order, semisimple), and Prop. 2.5 ("constant in families", needs Fix topologically constant). HKW 5.6.2 cites "Thm 4.10(b) and Cor 5.4(b)", which matches. |
| Varshavsky math/0505564 | CONFIRMED (title "Lefschetz–Verdier trace formula and a generalization of a theorem of Fujiwara"). Contracting theorem = Thm 2.1.3, per Var20's references to it. Includes additivity of filtered traces. |
| Mieda 1011.1720 | CONFIRMED as described: finite type, smooth, not proper, "absence of set-theoretical fixed points on the boundary". Its relevance is overstated (Claim 6). |
| HKW Thm 4.3.8, Def. 4.3.11, Props 5.3.1, 5.3.2, Thm 4.6.1 | CONFIRMED against the text. Add **Lemma 4.3.7** (open restriction of cc) as the nearest printed form of (L). |
| Fujiwara; Burnol math/0101068; Serre, Wintenberger | Not re-read. The Serre statements used (a_G, i_G, f(χ) = (a_G, χ), sw_G) are standard and I recomputed them. |

## Overall verdict

- **PROVED (no new lemma needed):**
  - The local term is well defined (HKW §5.3; Fix = zero section, proper).
  - i(u) = p^{v(u−1)} = i_G(σ_u), the multiplicity in the Lubin–Tate model.
  - The classical cut-off traces and the Artin/Swan character identities, for all characters tested, including p = 2.
  - The global traces 1 and |u|^{-1}.
- **PROVED MODULO (L)**, which is formal (HKW Lemma 4.3.7 type) and low difficulty:
  - Theorem 2: loc_0 = 1/|1−u|_p for |u| ≠ 1.
  - u ∈ μ_{p−1}.
  - p = 2, u = −1. (The memo's "proved outright" is wrong.)
- **PROVED MODULO (L) and (T)**, both routine and sketched above, by the referee's interpolation-plus-Artin–Schreier
  argument, which needs independent re-check:
  - Conjecture 4, for all u ∈ Z_p^× ∖ 1.
  - Hence Prop. 5: Pf_triv − Pf_χ = m log p · f(0). That is a positive answer to Q3 §6(2).
- **PROVED MODULO additivity of local terms for v-sheaves:** loc(j_!) = −χ·Swan.
- **HEURISTIC / CONJECTURED:**
  - The "contracting = stalk, expanding = costalk" principle as a general statement on v-sheaves.
  - The "boundary term on Teichmüller points / unit shell" interpretation (bookkeeping only).
  - The equivariant-distribution reading of Weil's finite part at u = 1 (memo §8; untouched).
- No global statement, and no positivity.

---

# Addendum: referee of memo §10 (`coherent_vs_ladic.py`)

## (a) Fontaine's sequence and "loc_0^{ℓ} = |holomorphic local term|_p" — CONFIRMED, but it is a tautology

- **The sequence is CONFIRMED.**
  - 0 → Q_p t → BC(O(1))_C → (A¹_{C♯})^♦ → 0 comes from H⁰ of 0 → O → O(1) → i_{∞*}C♯ → 0 with H¹(O) = 0 (FS II.2.5(ii)).
    Concretely it is the logarithm on the universal cover, with kernel V_p.
  - The map θ is Q_p-linear and g_u is multiplication by the scalar u. So the sequence is u-equivariant and u acts
    linearly on the line.
  - The holomorphic (Atiyah–Bott) term of x ↦ ux at 0 is 1/(1−u).
- **The identity has no content beyond Theorem 2 and Conjecture 4.** |1/(1−u)|_p = 1/|1−u|_p because the absolute value
  is multiplicative.
  - So "loc_0^{ℓ}(u) = |1/det(1 − dg_u)|_p" is just "loc_0^{ℓ}(u) = 1/|1−u|_p" written differently.
  - It holds exactly where that is proved, and it supplies no independent evidence.
  - Script part (2) compares abs_p_inv(1−u) with a `loc` that, on the unit shell, *is* abs_p_inv(1−u). It is vacuous.
- **It is not a principle.**
  - The ℓ-adic local term of x ↦ ux on the untilted line A¹_{C♯} itself is **1**, for every u ≠ 1. The fixed point is
    transversal in characteristic 0 (Var20 Cor. 4.11(b) plus a rigid comparison). It is not |1/(1−u)|_p.
  - Likewise, the transversal fixed points ζ ∈ μ_{p^n} of t ↦ t^u in (b) have |1/(1−u)|_p = p^n but ℓ-adic local term 1.
  - So "ℓ-adic local term = p-adic norm of the holomorphic one" is false on a single space. The memo's identity is a
    cross-space matching (ℓ-adic on BC(O(1)), holomorphic on the line), and it holds numerically because both sides
    equal Connes's weight.
- The "factorisation through the fibre Q_p t" heuristic is consistent with this (1 × 1/|1−u|_p) and is correctly labelled
  CONJECTURED.
- The tilt-side residue computation is correct: Res = 1/(1−u) mod p in the transversal case, e.g. 2 for p = 3, u = 2. It
  is also irrelevant to the ℓ-adic question. **Grade: CONFIRMED as stated, but the "PROVED" identity should be described
  as a reformulation, not as a new result.**

## (b) The integer-u reduction over O_C — CONFIRMED; it is a valid second proof route

**Geometry, recomputed.**
- **Degree.** (1+X)^u − 1 − X = (1+X)((1+X)^{u−1} − 1). With u − 1 = p^n m′ and p ∤ m′, mod p this is
  (1+X)((1+X^{p^n})^{m′} − 1), whose first unit coefficient is m′X^{p^n}. **Weierstrass degree p^n: CONFIRMED.** The
  script's 18 cases agree.
- **Generic-fibre fixed points.** In the disc |t − 1| < 1, t^u = t ⇔ t^{u−1} = 1 (t = 0 lies outside the disc). A root of
  unity ζ of exact order N has |ζ − 1| < 1 iff N is a power of p. If N has a prime factor r ≠ p, then ζ^{p^a} has order
  r-power > 1 and its reduction is a non-trivial root of unity in F̄_p, so |ζ − 1| = 1.
  - So the fixed points in the disc are the ζ with ζ^{u−1} = 1 and p-power order, i.e. **exactly μ_{p^n}, n = v_p(u−1),
    p^n distinct points**.
  - They are the X-roots ζ − 1 of the degree-p^n Weierstrass polynomial, each simple. The count matches the degree, so
    there is no multiplicity at the generic fibre.
  - The derivative at each is u·ζ^{u−1} = u ≠ 1, so they are transversal. CONFIRMED.
  - Global sanity check on P¹_{C♯}: there are u + 1 fixed points (0, ∞, μ_{u−1}) and tr = 1 + u (H² has degree u).
    CONFIRMED.
- **Special fibre.** Spd O_C[[X]] ×_{Spd O_C} Spd F̄_p = Spd F̄_p[[X]] = Spd F̄_p[[X^{1/p^∞}]], with [u] the
  characteristic-p Ĝ_m action. Ĝ_m is a Lubin–Tate group for f = (1+X)^p − 1, so this fibre is BC(O(1)) with g_u.
  CONFIRMED. Spd F̄_p → Spd O_C exists because O_C → F̄_p → R⁺ is continuous.
- **Base change.**
  - HKW 5.3.1 is stated for an arbitrary small v-sheaf S. Spd O_C is connected, so H⁰(Spd O_C, Λ) = Λ, and both
    specialisations are restrictions of a constant.
  - β = Fix = Spd(O_C[X]/W(X)) is finite, hence proper, over Spd O_C. It is all of Fix(c) inside the open disc (the
    other fixed points X = −1 and ζ − 1 with ζ ∈ μ_{u−1} ∖ μ_{p^n} have |X| = 1), so it is closed-open.
  - The argument is valid.

**The listed unchecked inputs.**

| Input | Grade |
|---|---|
| (L) locality | GAP, formal (as in Claim 2). Needed only on the generic fibre, to pass from P¹_{C♯} to the disc \|t−1\| < 1. The special fibre *is* BC(O(1)), so no restriction is needed there. |
| Rigid-vs-diamond comparison of local terms in characteristic 0 | **GAP, the main one.** HKW 5.3.2 covers only perfect schemes over a perfect field k → Spd k (char p). The analogue for X ↦ (X^{an})^♦ over Spd C (C of char 0) needs Huber's comparison (c* compatible with f*, Rf_!, a map c*Rf^! → Rf^{♦!}c*, preservation of ULA) and then the "formally identical" proof of 5.3.2. I see no obstruction, but it is not in print in this form. Difficulty: low to moderate. |
| Λ ULA for Spd O_C[[X]] → Spd O_C | **CONFIRMED (routine).** Every perfectoid test object T → Spd O_C is analytic, and the pullback is the open unit disc over the untilt T♯: an increasing union of closed balls, smooth over T♯. Hence the map is cohomologically smooth of ℓ-dimension 1 (ECoD §24), and Λ is ULA (FS IV.2). Representability in locally spatial diamonds, partial properness and separatedness are the same as for FS II.2.5. |
| Varshavsky's transversal theorem | **CONFIRMED** (Var20 Cor. 4.11(b), read in `verify/lit/var20.txt`). Setting: k algebraically closed, any characteristic, ℓ ≠ char k; d_x f − Id invertible gives LT_x = Tr(u_x), which is 1 for Λ. It can also be avoided. On P¹_{C♯}, t ↦ ζ′t (ζ′ ∈ μ_{u−1}) commutes with t ↦ t^u and is transitive on μ_{u−1}, and t ↦ 1/t commutes and swaps 0 and ∞. With loc_0 = 1 (contracting, [Va] Thm 2.1.3), LV gives 2 + (u−1)a = 1 + u, so a = 1. |

- **Missing from the memo's list:** the fibre over Spd C must be identified with the rigid open disc over C♯ *as an open
  piece of (P¹_{C♯})^{an,♦}*. That is the char-0 analogue of my tube lemma (T). It is trivial here because t is a global
  coordinate.
- **Verdict on (b):** Conjecture 4 for every integer u ≥ 2 prime to p is PROVED modulo (L) and the char-0 comparison.
  Such integers are dense in every unit shell, as claimed.
- **Compared with my route (Claim 4 above, interpolation plus Artin–Schreier):**
  - Mine stays in characteristic p. It uses HKW 5.3.2, which is in print, plus (L) and (T).
  - It reaches every u ∈ Z_p^× directly.
  - The two routes are independent and agree, which is good evidence.
- **Extension.** For any u ∈ Z_p^×, (1+X)^u − 1 still lies in Z_p[[X]], so the same family over O_C exists. The generic
  map t ↦ t^u is then analytic but not algebraic.
  - In characteristic 0, |u| = 1 and u is not a root of unity, so Herman–Yoccoz linearisation converges. That is the
    non-archimedean Siegel theorem, which holds in characteristic 0; it fails in characteristic p.
  - So near each ζ, the map is analytically conjugate to x ↦ ux on a small stable disc.
  - With (L), the comparison, and Var20 for the linear map on P¹, the memo's option (b) closes for all u without
    density.

## (c) Local constancy of u ↦ loc_0(u) via HKW Thm 4.6.1 — APPLICABLE, with one caveat

- **Setting** (hkw.txt l. 3387 ff.): X is a nice *diamond* over S; G is a cohomologically smooth S-group diamond; A is ULA
  on [X/G].
  - **BC(O(1)) over ∗ is not a diamond**, so work over S = Spd C, where X_C is the open perfectoid disc. Prop. 5.3.1
    moves the result back to ∗.
  - G_S = underline(Q_p^×) × S: for a locally pro-p group, G_S → S is cohomologically smooth of dimension 0, with
    dualising complex the Haar measures (HKW Ex. 4.2.2 and 4.2.4, §4.4).
  - Λ on [X_C/G] is ULA, because ULA is local for the smooth cover X_C → [X_C/G].
- **The remark after Thm 4.6.1** (l. 3669–3679) applies to U = Q_p^× ∖ {1}, which is open and conjugation-invariant since
  G is abelian. Fix(c̃) over U is {0} × U ≅ U, which is étale over U. So the characteristic class restricts to a section
  of H⁰(U_S, Λ), namely the function u ↦ loc_0(u).
  - For Λ = Z/ℓ^k this is locally constant.
  - For Z_ℓ or Q_ℓ it is ℓ-adically continuous. That suffices: a continuous function equal to p^{v(u−1)} on the dense
    integers of each shell equals p^{v(u−1)} on the shell.
- **The quotient [X/G] is not even needed.** The "universal local term" tr(c̃, ũ) over the base G_U already lives in
  H⁰(Fix(c̃), K) = H⁰(U_S, Λ). HKW 5.3.1, applied to the family over U_S with β = Fix(c̃) ≅ U_S proper over U_S, gives
  the same continuity.
- My interpolation lemma (Claim 4) gives more: loc_0 depends only on ord([u](X) − X), so it is constant on each shell,
  with no density argument needed.
- **Verdict:**
  - The revised next lemma is **APPLICABLE and essentially immediate**.
  - Combined with (b), it proves Conjecture 4 for all u ∈ Z_p^× ∖ 1, modulo only (L) and the char-0 comparison.
  - Combined with my route, the same conclusion holds modulo (L) and (T), with the comparison step (HKW 5.3.2) in print.

## Updated overall status

- **Conjecture 4** (loc_0(u) = p^{v(u−1)} on the unit shell) now has **two independent reductions to formal lemmas**:
  - Route A (referee): characteristic-p interpolation plus Artin–Schreier. Needs (L) and (T).
  - Route B (memo §10): O_C deformation plus integer density plus (c). Needs (L) and the char-0 comparison.

  Neither route needs a new idea; each needs its lemmas written out. Status: **PROVED MODULO formal lemmas, pending a
  write-up and a second check.** That includes Prop. 5, the conductor answer to Q3 §6(2).
- §10(a) is correct, but it is a restatement of the weight, not an independent confirmation. It should not be counted as
  evidence.

## Which route has fewer unproved inputs (requested comparison)

| | Route A (referee, Claim 4) | Route B (memo §10, integer u + (c)) |
|---|---|---|
| Locality (L) | needed | needed (generic fibre only) |
| Scheme → v-sheaf comparison | HKW 5.3.2 (char p), **in print** | char-0 rigid analogue of 5.3.2, **not in print** |
| Tube / open-piece identification | (T) for the Artin–Schreier point at ∞: needs a henselian-pair argument | trivial (t is a global coordinate on P¹) |
| Fixed-point theorem | none (global LV on a proper curve with one fixed point) | Varshavsky Cor. 4.11(b) (in print) or the symmetry trick |
| Extension to all u ∈ Z_p^× | built in (interpolation: loc depends only on ord) | needs (c) (HKW 4.6.1 or 5.3.1 over U = Q_p^× ∖ 1) plus density |

- Counting unproved inputs:
  - Route A has **two**: (L) and (T). Both are elementary.
  - Route B has **two**: (L) and the char-0 comparison. The comparison is the heavier of the two, because it needs
    Huber's six-functor compatibilities.
- On that count Route A is slightly lighter, and its comparison step is citeable today.
- Route B is closer to the memo's narrative: the Lubin–Tate deformation is the tower that carries the conductor.
- Per the lead's instruction, Route A's own correctness is left to the independent re-check. This table compares only
  what each route *declares* it needs.
