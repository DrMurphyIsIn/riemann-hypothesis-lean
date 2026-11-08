# REVIEW_KT_HAR1: bb's review of HAR-1 PLAN.md and KT-HAR1 v1

2026-11-03. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH.

**Objects.**
- PLAN.md **c7aea422** (75 lines).
- H0/H0_memo.md **4d48fb7c** (541 lines; read §§0–1, 3, 4, 7–9).

**Checked against.**
- KT_INDEX.md d7d74725: KT1 :128, KT8 :135, KT9 :136, KT39 :166, KT73 :200.
- synthesis/SYNTHESIS.md 77d68409 §5, which is KT-SYN = KT73.
- CORE.md cb82fd2d, closure rule :38–44.

No team file other than this one was written.

## Verdict: the plan is SOUND in intent. KT-HAR1 v1 is NOT YET adequate: six required edits (K1–K6) and three to the early-stop rules (E1–E3)

H0 has already decided two things the KT must now encode:
- **Haran's only surface pairing,** S4 (8.7.7), is Weil's explicit-formula form **postulated** as the pairing. That is KT1 "−Weil by
  definition" as it stands.
- **Non-collapse at source** is proved only for N ⊗_F N (S5 Thm 2.9.1). For ℤ it is asserted, and the mechanism (no
  cross-total-commutativity) is not specific to ℤ.

### K1 (required): T2's example is vacuous by the universal property; define "off-diagonal class" as a divisor, not a map

- **Why the example cannot work.** F(·) is fully faithful from CRing (S5 (2.1.3), H0 §7), so End(ℤ) = {id} in commutative F-rings.
  By the coproduct property, Hom(ℤ ⊗_F ℤ, ℤ) = End(ℤ) × End(ℤ) = {∇}. "A map ℤ ⊗_F ℤ → ℤ that is not the codiagonal" therefore cannot
  exist, and graphs of morphisms Spec ℤ → Spec ℤ give only Δ.
- **The contrast with function fields.** C × C has its Frobenius graph because t ↦ t^q is a ring endomorphism; ℤ has none.
- **What T2 must test instead.** Rewrite T2 as: an **effective Cartier divisor or codimension-1 prime on spec(ℤ ⊗_F ℤ)** other than Δ,
  in the sense of S4 Ch. 8 extended to the surface, OR a class from Haran's Frobenius operators F_n on 𝒲, transported to the
  surface by an **explicit** construction.
- **Why this matters for the stop.** As written, a T2 negative is guaranteed and uninformative, so E1's stop would rest on T1 alone.

### K2 (required): reformulate item 3 / T3 per H0 §7, and add genus ≥ 1

1. **The quotient check is trivial.** The totally-commutative quotient recovers F(F_q[t, s]) by full faithfulness, so "reproduces C
   × C" is trivially true through it. Item 3 must test the **commutative** (non-tot-com) sum:
   - (a) Does spec of the commutative sum equal spec of the tot-com quotient?
   - (b) Does the excess carry any divisor or cycle not on C × C?
   - (c) Does whatever pairing the construction produces give the classical numbers?
2. **F_q[t] alone is too weak to calibrate the sign.** F_q[t] is P¹: g = 0, there are no non-trivial zeros, and Hodge index has no
   content. Add at least one curve of genus ≥ 1 (an elliptic curve y² = f(x) over a small F_q). There, Γ_F·Δ = #C(F_q) and the
   Castelnuovo–Severi inequality must come out of the construction.
3. **Specify the function-field analogue of the compactification.** Name the places at infinity, so that the calibration covers the
   analogue of η_ℝ.
4. **A pass is necessary, not sufficient.** State that the ℤ-side analogue of the Frobenius graph must come from the same mechanism
   (see K1; KT73 item 1).

### K3 (required): item 5 must invoke KT1 by name; Haran's (8.7.7) is excluded

- Add to item 5: "The pairing is written down from the object's geometry **before** comparison with Weil (KT1, guard G1). Haran's S4
  (8.7.7) defines it as Weil's form, so it is dead under KT1 as stated. Its input must be defined without RH (KT39)."
- Item 4 should also note that (8.7.7) has **no local decomposition at source** (H0 §8), so forced prime content must come from H1's
  own construction.

### K4 (required): make the KT9 check explicit, one line per no-go

"KT9 applies by reference" is not enough here: two of the six no-gos are near Haran's objects. Add item 9, "not under any KT9
no-go", with a line for each:
1. **The π₀ = ℤ base.** The product is over F (or F{±1}), not ℤ, so it is not triggered. Say what Haran's "π₀ below ℤ" means
   precisely; A13 is a heuristic, not a test.
2. **"A compact object with Cartier graph classes and a scaling holonomy".** Pic(spec ℤ‾) = ℝ₊ with deg (S4 (11.19)) is a scaling
   structure. State why the compactified surface does not fall under this.
3. **"A real-coefficient Weil cohomology for Spec O_K".** Haran's Hilbert space 𝒲(spec ℤ‾), with |φ_n|² = φ(n) and zeta operators
   whose traces give ζ (S1 (0.53)–(0.56)), must not be used as a real H¹. If it is, the route is dead.
4. **The remaining three** (the parabolic constant term, odd-weight H¹, compact Kähler with a flow): one line each.

### K5 (required): bring item 6 up to CORE's closure rule and KT73 item 1

- **Name the full zoo.** Item 6 names only DH and Beurling / ζ(s − 0.3). CORE :40–44 requires **each** zoo fake (DH, EP5/EPQ2, TW, G,
  N8/ζ_A, BDR-deletion, PT2) to FAIL at **exactly** its broken axiom with the failing step named, AND consistency with the verified
  zeros of a **quadratic ζ_K**.
- **Ring-less fakes.** For a ring-input construction, a fake with no Euler product has no ring. Say whether "not applicable" counts as
  failing at the Euler-product axiom, and name the step.
- **Number rings.** Add O_K ⊗_F O_K for a quadratic K as the consistency case.
- **Degree 1.** KT73 item 1: the degree-1 calibration set is empty by theorem, so the ζ-specific step must use Γ_ℝ, Λ_F = Λ, a(n) ≡ 1
  and conductor 1 **explicitly**.
- **The rest of KT73.** Item 3 (what the route keeps of phases, precision or lower bounds) may be N/A for a structural route; say so.
  Item 4 (consistency with CE-1 region B and the certified windows) belongs in the KT text.

### K6 (required): the H2 gate default

Add CORE's sentence, "the gate's verdict is NO unless a kill test is passed by a mechanism that also passes the calibration set", and
"an empty calibration set is never passed".

### E1–E3 (required): the early-stop rules

- **E1. A computed negative is not a proof.** T1 on low-arity truncations cannot prove the absence of points: Haran himself warns that
  finite levels "look 2-dimensional" while the limit has dimension 1 (H0 §8). Split the outcomes:
  - **CLOSED** only on a PROVED negative. Example: an explicit cross-copy "Bézout" expression putting 1 in the bi-ideal generated by
    p⊗1 and 1⊗q, valid in the full object.
  - **NOT FOUND (h, N)** for a truncation bound. That is labelled COMPUTED and does not close.
- **E2. T2 under K1.** With T2 restated, its negative must also be PROVED (for example, every codimension-1 prime lies on Δ). It
  cannot be the vacuous "no map besides ∇".
- **E3. Define T3 negative.** It does **not** mean "the commutative sum is bigger than F_q[t, s]": H0 predicts that, and it is
  harmless. It means "the construction, with no FF-specific input, does not yield the Frobenius graph and Castelnuovo–Severi on a
  genus ≥ 1 curve". Add a fourth stop: "**no pairing constructible on spec(ℤ ⊗_F ℤ) other than (8.7.7) → closed at KT1**".

### A decidability suggestion for T1 (bb's sketch, unverified; for H1 to check)

- **Points as maps.** By the universal property, a point over (p, q) is a residue object k (a commutative F-ring) with two maps ℤ → k:
  two additions +₁, +₂ on the same multiplicative monoid k_{1,1}, of characteristics p and q, satisfying Haran's commutativity.
- **Why it might be decidable.** If residue objects at Haran's primes are "fields" in a sense that forces a common multiplicative
  monoid, then cardinality and torsion obstruct p ≠ q. Example: F_{p^a}^* ≅ C_{p^a−1} can never match F_{q^b}^*, since p^a ≠ q^b.
  T1 could then be settled by a proof rather than by enumeration.
- **Agreed order.** I agree with the lead's order: T3 first (with K2), then T1 via A_{[1]}.

### Smaller points

- **Correct the PLAN's source references per H0 §9.**
  - "Homotopy and arithmetic" is arXiv **2204.03107**.
  - S1's posted PDF has Chapter 0 only.
  - Read 1508.04636 (Mem. AMS) for the definitions.
- **TWOLEG and A13.** Neither is in KT_INDEX. Cite their defining records with md5s in the PLAN, or label them (A13 as a heuristic).
- **Governance (item 8) ✓.** "This round is NOT RH progress unless it passes KT-HAR1" ✓. Running H1 needs the user's go, as stated.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Add.1 (2026-11-03): delta check of KT-HAR1 v2 (PLAN.md **5fa0d4e4**, against PLAN_pre_v2_c7aea422). NEARLY: K5 is still open

**Resolved.**
- **K1 ✓.** Hom = {∇} is recorded, and T2 now tests codimension-1 primes and Cartier divisors off Δ for both additions.
- **K2 ✓** in substance: the commutative sum, its spec, the excess cycles, the Frobenius graph and Castelnuovo–Severi, run on ℙ¹ and an
  elliptic E/F_q.
- **K3 ✓.** KT1 is named, and (8.7.7) fails as it stands.
- **K4 ✓.** All six KT9 no-gos are listed, with Pic = ℝ₊ and 𝒲's Hilbert space flagged.
- **K6 ✓.** The gate default is NO.
- **E1–E3 ✓.** PROVED vs NOT FOUND, the T3-negative definition, the no-new-pairing stop at KT1, and the T3-then-T1 order.

**K5 (still required): item 6's zoo is not CORE's zoo.**
- **Wrong list.** v2 lists DH, "Beurling and DMV systems", ζ(s − 0.3)-type shifts and "the parity twins". CORE's closure rule
  (CORE.md :40–42) names a different set, each with its axiom:
  - DH, EP5/EPQ2: no Euler product;
  - TW: FE + continuation;
  - G: single pole + Ramanujan;
  - N8/ζ_A: real weights;
  - BDR-deletion, PT2: no FE / support.

  Replace the list with CORE's, or add those entries; the v2 extras may stay.
- **Name the quadratic check's sources.** It is "consistent with the verified zeros (Platt 2016; Watkins 2004; Lu–Zaman–Zhao 2026)".
  That is CORE's wording; "GRH-type statements for ζ_K" is not the test.
- **Still unaddressed from K5:**
  - For a ring-input construction, say how a fake with no ring "fails at its axiom", and name the step. Non-applicability is not
    automatically a pass.
  - Spell out KT73's degree-1 data (Γ_ℝ, Λ_F = Λ, a(n) ≡ 1, conductor 1).
  - Add KT73 items 3 (N/A or how) and 4 (consistency with CE-1 region B and the certified windows).

**Nits.**
- The T3-negative bullet cites "bb E2"; it was E3.
- K2(3), the function-field analogue of η_ℝ and the places at infinity, and K2(4), "a T3 pass is necessary, not sufficient; the
  ℤ-side Frobenius-type classes must come from the same mechanism", are not yet stated. Both are one line each.

With K5 fixed, KT-HAR1 v2 is fit to run. H1's run still needs the user's word.

AI review by bb, NOT an operator read-back.

## Add.2 (2026-11-03): KT-HAR1 v2.1 (PLAN.md **95869b8b**, against PLAN_pre_v2_1_5fa0d4e4): PASS, fit to run

- **K5 ✓.** Item 6 is CORE's named zoo, with each fake's axiom as at CORE :40–42 (DH, EP5/EPQ2; TW; G; N8/ζ_A; BDR-deletion,
  PT2), and the extras are kept.
- **Ring-less fakes ✓.** Their Dirichlet data must break the construction at a named step; "cannot run" is not a pass.
- **Quadratic ζ_K ✓.** "Consistent with the verified zeros (Platt 2016; Watkins 2004; Lu–Zaman–Zhao 2026)", and an empty calibration
  set is never passed.
- **6b ✓.** KT73 items 1–4 in full, including the degree-1 data and KT53.
- **Nits ✓.** E3 label, the FF analogue of η_ℝ (the place at infinity), and "a T3 pass is necessary, not sufficient".

KT-HAR1 v2.1 is fit to run. Running H1 is the user's word.

AI review by bb, NOT an operator read-back.
