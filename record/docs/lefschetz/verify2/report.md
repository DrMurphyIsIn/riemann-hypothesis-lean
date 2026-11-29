# Second referee: Route A for Conjecture 4 (unit-shell local term)

2026-10-12. Referee: `lefschetz-verify2`. Target: `verify/report.md` Claim 4, items 1–4 ("Conjecture 4 PROVED modulo (L)
plus a tube lemma (T)"). I wrote only under `verify2/`. No Lean, no git. conjecture1_proved = False. Nothing here touches
positivity.

Files:
- `verify2/route_a_checks.py` (pure Python, imports nothing from the other directories)
- `verify2/route_a_checks_output.txt` (ALL CHECKS PASSED)

Grades: CONFIRMED / GAP / WRONG. I checked HKW §5.3 against `lit/hkw.txt` l. 3926–4092.

---

## Step 1. Interpolation lemma — CONFIRMED

**Setting.**
- g, g′ ∈ Aut(F̄_p[[X]]) with g(X) − X = aX^m + … and g′(X) − X = a′X^m + …, where m ≥ 2.
- Rescale X ↦ cX with c^{m−1} = a/a′ so that a = a′. Transport of structure leaves loc unchanged.
- Put h_s(X) = X + (1−s)(g − X) + s(g′ − X).
- h_s is **affine-linear in s**: h_s(x) − x = x^m·B_s(x), where B_s(x) = a + G(x) + s·Δ(x) and G, Δ ∈ X·F̄_p[[X]].

**1(a) Is Fix(h_s) the zero section, uniformly over the base? Yes, if and only if the base is the closed disc |s| ≤ 1.**
- Take test points (R, R⁺) with x ∈ R°° and s ∈ R⁺. Then G(x) and sΔ(x) lie in R°°, because R⁺·R°° ⊂ R°° and R°° is
  closed. Their sum converges, since the coefficients of Δ are linear in s.
- So B_s(x) ∈ a + R°° ⊂ (R⁺)^×, by the geometric series.
- Then h_s(x) = x forces x^m = 0, and x = 0 because R is perfectoid and hence reduced.
- So Fix(c_T) = 0_T ≅ T as v-sheaves, uniformly over T and not only pointwise. It is proper over T, and closed-open
  because it is all of Fix.
- **Outside the disc the claim fails.** If |s| > 1, then sΔ(x) can cancel a with x topologically nilpotent. The fixed
  points then enter from the boundary |x| → 1 as |s| → 1⁺, so Fix over the s-line would not be proper.
- The referee's T is "the closed perfectoid unit disc over Spd C". That is the right choice, and it is necessary.
- **Do not replace T by (A¹)^♦ over ∗.** In HKW's convention (Spec R)^♦(A, A⁺) = Hom(R, A), s would range over all of R.
- Script part (3), s = 1/t: one non-zero fixed point appears in the open disc. Every s in the closed disc gives 0.

**1(b) HKW hypotheses.**
- f : D_T → T is the base change of BC(O(1)) → ∗, so it is representable in locally spatial diamonds, partially proper
  (hence compactifiable) and cohomologically smooth. So Λ is f-ULA.
- c = (id, h) is a closed immersion into D_T ×_T D_T, because D_T → T is separated.
- h is an automorphism over T: h_s(X) = X + O(X²) is invertible in F̄_p[s][[X]]. So c₂^! = c₂^*, and u_T : Λ → h^!Λ is
  the canonical map. Its base changes to s = 0 and s = 1 are the canonical maps for g and g′. This uses HKW's description
  of u_T just before Prop. 5.3.1.
- Prop. 5.3.1 (l. 4032) holds for an arbitrary morphism a : T′ → T of small v-sheaves. Apply it to the classical points
  s = 0, 1 : Spd C → T (T is connected), and again to Spd C → ∗.
- Result: loc_0(g) = loc_0(g′) ∈ Λ.

**1(c) Does matching only m and the leading coefficient suffice? Yes.** The non-leading terms are swallowed by
"a + R°° is a unit". I searched for counterexamples with Newton polygons over F_p((t)). The script took the actual pair
(Artin–Schreier germ σ̂, [1+p^n] on Ĝ_m), whose leading coefficients are both 1, for p^n ∈ {4, 3, 9, 5}, with s ∈ F_p,
s = t, s = t + c, and s = 1/t.

| Case | Non-zero fixed points in the open disc |
|---|---|
| Matched pair, every s in the closed disc | 0 |
| s = 1/t | 1 (as predicted) |
| Unmatched leading coefficients (1 vs 2) at s = s₀ + t, where s₀ = 1/(1 − a′/a) | 1 (as predicted) |
| Different m (p vs p²) at s = 1 + t | p² − p (as predicted) |

So the leading-coefficient matching and the closed-disc base are both load-bearing. With both in place, there is no
counterexample. **CONFIRMED.**

**1(d) Consistency probe (not a refutation).** Route A implies that loc depends only on m. It also produces the value
m = d+1 from the Artin–Schreier curves y^p − y = x^d for every d prime to p. In particular, loc is 2 for m = 2 and p for
m = p.
- So Route A would be **refuted** if some automorphism of the v-sheaf Spd F̄_p[[X^{1/p^∞}]] conjugated an order-p germ
  into an order-2 germ.
- **The natural candidate.** ψ(x) = x + x^{1+1/p} formally conjugates an order-m germ into one whose leading exponent is
  1 + m/p. For m = p that exponent is 2.
- **The candidate fails.** ψ is not injective: δ := x − x′ with δ^{(p−1)/p} = −x′/(1 + x^{1/p}) gives ψ(x) = ψ(x′).
  The same happens for any series with a non-integral exponent.
- So I found no conjugacy that changes m. Route A in fact *predicts* that m is a conjugacy invariant on this class. That
  is consistent with the first referee's remark (a): m is not a valuation-theoretic invariant, but it can still be a
  dynamical one.

## Step 2. Artin–Schreier witness — CONFIRMED

The curve is C : y^p − y = x^d with d = p^n − 1, and σ : y ↦ y + 1.

| Claim | Check | Verdict |
|---|---|---|
| Genus (p−1)(d−1)/2 | Riemann–Hurwitz with different exponent (p−1)(d+1) at ∞ (script part 2) | CONFIRMED |
| tr(σ \| H¹) = −(d−1) | H¹(C) = H¹_c(C∖∞) = ⊕_{ψ≠1} H¹_c(A¹, L_ψ(x^d)). Each summand has dimension d − 1 (χ_c = 1 − Sw, Sw = d). σ acts by ψ(±1), and Σ_{ψ≠1} ψ(±1) = −1. | CONFIRMED |
| Lefschetz number p^n | 1 + (d−1) + 1 = d + 1 = p^n. This is the same for σ and σ^{-1}, so the HKW direction convention does not matter. | CONFIRMED |
| Unique fixed point ∞ | No affine fixed points. d is prime to p, so ∞ is a single, totally ramified point. | CONFIRMED |
| i_∞(σ) = d + 1 = p^n | See below | CONFIRMED |

**The fixed-point multiplicity.**
- An explicit parameter is z = y/x^{p^{n−1}}. Here pα + dβ = −1 with β = 1 and α = −p^{n−1}, and v(z) = 1.
- With w = 1/x, the relation is w = z^p − z·w^{p^n − p^{n−1}}, and σ̂(z) = z + w^{p^{n−1}}.
- Script part (1) checks σ̂(z) − z = z^{p^n}·(1 + …), with leading coefficient 1, and σ̂^{∘p} = id, for
  (p, n) ∈ {(2,1), (2,2), (2,3), (3,1), (3,2), (5,1), (5,2), (7,1)}.
- **Germ equivalence within the class the argument allows** (same m and leading coefficient after rescaling):
  - [u] has m = p^{v(u−1)} and leading coefficient (u−1)/p^n mod p.
  - For u = 1 + p^n the coefficient is already 1. In general, rescale by c with c^{p^n − 1} = ratio.
  - So σ̂ and [u] are in the same class, and Step 1 applies.
- **Independent sanity check (p = 2, n = 2).** The curve y² + y = x³ is supersingular, and σ = [−1].
  - The Lefschetz number is deg(1 − [−1]) = deg[2] = 4 = p^n, and there is exactly one fixed point, O.
  - This also matches the height-h formula from the first report, with q = 4 and v(2) = 1.

## Step 3. Transfer (HKW 5.3.2, then (L), then (T)) — CONFIRMED modulo (L); (T) as stated is WRONG, but the fix is easy

**HKW 5.3.2 (l. 4060–4092).** The hypotheses hold:
- C^perf is separated and perfectly of finite type.
- c₁ = id, and f∘c′ is perfectly proper.
- Λ is ULA.
- Fix(σ) as a scheme is Spec F̄_p[z]/(z^{p^n}). Its perfection is a reduced point, and Fix(c)^♦ = ∗ is proper.

**Small GAP: deperfection.** The schematic local term on C^perf must equal the one on C. Perfection is a universal
homeomorphism, so this is formal. HKW use it without comment in the proof of 5.6.2. It should be cited, not proved.

**(L)** is needed to pass from C^♦ to the open U. Fix ∩ U = Fix, so the β-conditions hold. Same status as in the first
report: GAP, formal.

**(T) as literally stated is WRONG.** The statement reads: "z an étale coordinate at ∞ on affine V with z^{-1}(0) = {∞};
U = ∩{|f_i| < 1}; z : U ≅ Spd F̄_p[[z^{1/p^∞}]]". The sets {|z| < 1} ⊂ V^♦ (or ∩{|f_i| < 1}) also contain the punctured
residue discs of points of C ∖ V where z, viewed as a rational function on C, vanishes.

**Concrete counterexample, from the referee's own parameter.**
- z = y/x^{p^{n−1}} vanishes at (0,0) to order p^n − 1 − p^{n−1}. That order is > 0 unless (p, n) = (2, 1).
- z has poles at (0, c) for c ∈ F_p^×. The degrees balance: p^n − p^{n−1} on each side.
- So take V = C ∖ {x = 0}. It is affine, z is regular and étale at ∞, and z^{-1}(0) ∩ V = {∞}. All of Lemma T's
  hypotheses hold.
- Yet {|z| < 1} ∩ V^♦ contains the punctured residue disc at (0,0). z maps it to D ∖ 0 with degree p^n − 1 − p^{n−1}. So
  z is not injective on {|z| < 1}, and that set is not the tube.
- A toy version is z = t(t−1) on A¹ ∖ {1}.

**Fix (CONFIRMED).**
- Define U as the referee's step 3 already says, by reduction: U = {x ∈ V^♦ : |g_j(x)| ≤ 1 for algebra generators g_j
  of F̄_p[V], and |z(x)| < 1}.
- **U is open.** {|g| ≤ 1} is rational. {|z| < 1} = ∪_n {|z|^n ≤ |ϖ|} on every perfectoid test object, and openness of a
  sub-v-sheaf is tested there.
- **x ∈ U lands at ∞.** Such an x is a map F̄_p[V] → R⁺. Mod R°° (a radical ideal, so R⁺/R°° is reduced) it factors
  through F̄_p[V]/(z) = F̄_p, because z is étale with z^{-1}(0) = {∞}. Hence m_∞ ↦ R°°.
- **x extends to the completion.** m_∞ is finitely generated, so m_∞^k → 0 in R⁺. So x extends uniquely to a continuous
  map Ô_{C,∞} = F̄_p[[z]] → R⁺.
- **The converse direction:** every continuous F̄_p[[z]] → R⁺ composes back to give a point of U.
- Hence U(R, R⁺) = Hom_cont(F̄_p[[z]], R⁺) = R°°, compatibly with σ ↔ σ̂, because evaluation factors through the
  completion.
- The referee's henselian-pair sketch also works with this U. (R⁺, R°°) is henselian because R°° = √(ϖR⁺).
- Fix(σ) ∩ U = {∞}, and U is σ-stable.

**Gloss.** With HKW's convention C^♦(R, R⁺) = C(R) and C proper, "reducing to ∞" also needs points in C(R) to extend to
C(R⁺). That holds v-locally, on products of points, by the valuative criterion. It is routine, but it belongs in the
write-up of (T).

## Step 4. Characteristic and perfection bookkeeping — CONFIRMED

- **Everything is in characteristic p.** The Artin–Schreier curve lives over F̄_p. HKW 5.3.2 is stated for perfect
  schemes over a perfect field k → Spd k, which is exactly this world. No untilt is used.
- **BC(O(1)) = Spd F̄_p[[X]] = Spd F̄_p[[X^{1/p^∞}]].** Spd is insensitive to perfection. In the Lubin–Tate coordinate the
  u-action is X ↦ [u](X), because [u] ∈ F_p[[X]] commutes with Frobenius.
- **Integer exponents are needed for a different reason.** h_s is a series in integral powers of X, but Step 1's proof
  never uses integrality of exponents. It uses only that h_s is an automorphism and that (h_s − X)/X^m ∈ a + (top. nilp.).
  Integrality matters only because non-integral "germs" are not automorphisms (see 1(d)).
- **Imperfect model versus diamond.** The two are linked through the tube U ≅ D, which is an isomorphism of v-sheaves.
  The multiplicity p^n is never read off the perfectoid fixed locus, which is reduced. It enters only through the
  algebraic witness and is transported by the formalism. That is the correct logical shape, as remark (a) of the first
  report requires.

## Overall verdict

**Route A is correct.**

Conjecture 4, loc_0(u) = p^{v(u−1)} = 1/|1−u|_p for every u ∈ Z_p^× ∖ 1 and every p, is **PROVED modulo:**
1. **(L)**, locality of local terms for open restriction. This is formal.
2. **(T)**, the tube lemma, **with the corrected statement above**. The literal version is false, but the corrected
   proof is given here and is short.
3. **Deperfection** of schematic local terms (C versus C^perf). This is a citation-level item.

Nothing else is needed. No transversality theorem, no Katz–Gabber, no char-0 comparison, no density argument.

Two corrections to fold into the first report:
- Restate (T) by reduction, and note the (0,0) counterexample for the natural z.
- State explicitly that T must be the *closed* s-disc. Over the s-line, Fix is not proper.

---

## Summary (6 lines)

1. Interpolation (Step 1): CONFIRMED. Fix(h_s) is exactly the zero section, uniformly, because h_s is affine in s and
   (h_s − X)/X^m ∈ a + R°°. This holds only over the closed s-disc. At s = 1/t a fixed point splits off (computed).
2. Leading-coefficient matching is necessary and sufficient. The Newton-polygon search found splitting only for
   unmatched leading coefficients, for different m, or for |s| > 1, and never for the actual (σ̂, [1+p^n]) family.
3. Artin–Schreier (Step 2): genus, tr H¹ = −(d−1), L = p^n, the unique fixed point, and ord(σ̂(z) − z) = p^n with
   leading coefficient 1 are all CONFIRMED, checked by script for eight (p, n) and by the supersingular [−1] at p = 2.
4. Transfer: HKW 5.3.2 applies as stated. (L) is formal. Deperfection is citation-level.
5. Lemma (T) as written is WRONG. With the referee's z = y/x^{p^{n−1}} on V = C ∖ {x=0}, {|z| < 1} also contains the
   punctured disc at (0,0). Defining U by reduction fixes it, with a proof via Hom_cont(F̄_p[[z]], R⁺) = R°°.
6. Overall: the unit-shell term p^{v(u−1)} is PROVED modulo (L), the corrected (T), and deperfection. Nothing more is
   needed.
