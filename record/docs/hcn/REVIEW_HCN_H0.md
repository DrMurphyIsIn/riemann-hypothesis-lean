# REVIEW_HCN_H0: bb's F0-style statement review for KT-HCN v1 (0) and (0a), 2026-10-22 08:27 EDT

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back, and NOT the user's
read-back. conjecture1_proved = False; this is not RH work.

**Inputs.** All md5s were recomputed by bb:
- H0/STATEMENTS.md 71268155, read in full;
- HCNChallenges/ClassNumberLeTwo.lean e0166de7, read in full;
- HCN/Statements/GeneralCS.lean fa72d6b6, read in full;
- HCN/Statements/ClassPartition.lean 0d5659d5, read in full;
- gen_sets.py 1e79489d;
- the plan, HCN_SCOPE.md fa36b0be.

For comparison, bb read CN-1 at 5238145 ([local path], read-only): `CN1.CS.CS_main` (MainTerm.lean:150), `B`
(Remainder.lean:49) and `norm_E_seven_eighths_le` (Remainder.lean:320).

**bb's Lean check** ran in hcn/lean under leanlock: [auditor's tree]/review_cn1/hcn_H0/BBHCNStatements.lean (93c81771), with
output 0e81bcff, exit 0. The "local changes" warnings it prints are the OAI environment's patched packages (the KT-5 caveat). They
are expected.

## Verdict: (0) PASS, (0a)(A1) PASS, (0a)(A2) PASS. Tracks C, E and N may proceed

## (0) The two challenge statements: PASS

- **Binders.** `HCN.classNumber_le_two_iff` and `HCN.classNumber_eq_two_iff` have CN-1's binders exactly. The conclusions are
  `classNumber K ≤ 2 ↔ m ∈ S27` and `classNumber K = 2 ↔ m ∈ S18`.
- **bb checked both definitionally.** `example : type_of% @HCN.classNumber_le_two_iff.{0} = ∀ (K : Type) [Field K] [NumberField
  K], … := rfl` holds, with the 27-element set re-typed by bb, and likewise for the 18-element set.
- **The sets are correct.** bb's independent bb_h.c gives exactly these: h = 1 at the nine radicands of CN-1, and h = 2 at d = 15,
  20, 24, 35, 40, 51, 52, 88, 91, 115, 123, 148, 187, 232, 235, 267, 403, 427, which are the radicands 15, 5, 6, 35, 10, 51, 13, 22,
  91, 115, 123, 37, 187, 58, 235, 267, 403, 427 (REVIEW_HCN §4). There is no other h ≤ 2 field with d ≤ 340,000. The order inside
  a Finset literal is immaterial.
- **The file imports Mathlib only,** like CN-1's challenge.
- **Negative controls.** The KT (2) controls (dropping `Squarefree`, swapping 427 for 431 with h(−431) = 21) apply to these
  statements unchanged.
- **Optional.** CN-1's F0 had a kernel-checked non-vacuity witness. A one-line `example` instantiating the hypotheses (say
  K = ℚ(√−5), m = 5) would do the same here. It is not required.

## (0a)(A1) General Chowla–Selberg: PASS. The statements are TRUE and specialise to CN-1

bb re-derived each object from the Poisson computation in CN-1's normalisation, Q^{−s} = π^s/Γ(s) ∫ t^{s−1} e^{−πtQ} dt:
- **The x-sum.** The x-sum of e^{−πta(x + by/2a)²} is (ta)^{−½} Σ_k e^{2πik·by/(2a)} e^{−πk²/(ta)}. So the y-slice is
  π^s/Γ(s)·a^{−½}·Σ_k phase(k, y) I(s; πDy²/(4a), πk²/a), with **A_y = `ayg`** and **B_k = `bkg`**. The phase order (k, y) in
  `Rtermg` is consistent.
- **`mainTermg`.** Its second term, π^s Γ(s−½)/Γ(s) a^{−½} (4a/(πD))^{s−½} ζ(2s−1), equals √π 2^{2s−1} Γ(s−½)/Γ(s) a^{s−1}
  D^{½−s} ζ(2s−1), which is half the Z-level k = 0 term bb derived in REVIEW_HCN §3. The y = 0 slice gives the a^{−s} ζ(2s) term.
- **`Eg`** = π^s/(2Γ(s))·a^{−½}·S_Q.
- **`Bg`** is exactly the sharp majorant. It uses |I| ≤ e^{−√(AB)} (2/A)^{σ−½} Γ(σ−½) (CN-1's `norm_I_le`), √(A_y B_k) = c|k||y|
  with c = π√D/(2a) (`cstg`), (2/A_y)^{3/8} = (8a/(πDy²))^{3/8} ≤ (8a/(πD))^{3/8}, and Σ_{y,k≠0} e^{−c|k||y|} ≤ 4e^{−c}/(1 −
  e^{−c})², by (k−1)(y−1) ≥ 0.
  - Together these give 2π^{7/8}Γ(3/8)/Γ(7/8)·a^{−½}(8a/(πD))^{3/8}·e^{−c}/(1 − e^{−c})².
  - bb checked that **2·Bg is exactly REVIEW_HCN's Rp**: the ratio is 2π^{½ + 3/8 − 7/8} = 2.
  - The FLAG is correct. CN-1's `B` (Remainder.lean:49) has (1 − e^{−c/2})², the weaker split, so `norm_Eg_seven_eighths_le` is a
    small NEW lemma, not a refactor. `Bg_one_le_B` is proved, with standard axioms.
- **The six sorried statements are all TRUE as stated:**
  - `CS_main_general` on Re s > 1, for a > 0 and D > 0;
  - `differentiableOn_mainTermg_add_Eg` on {Re s > ½} \ {1}. The poles of ζ(2s) and ζ(2s − 1) are at ½ and 1, Γ(s − ½) has no
    poles there, and I(s; A, B) with B > 0 is entire, with the y, k-sum converging locally uniformly;
  - `mainTermg_seven_eighths`;
  - `Eg_seven_eighths_im`, since pairing k ↔ −k conjugates the phase and fixes B_k;
  - `norm_Eg_seven_eighths_le`, for every a > 0; the range of a is not needed here;
  - `Bg_mono` on 0 < a ≤ a′ ≤ (2/3)√D. d/da log Bg = −1/(8a) + (c/a)(1 + 2e^{−c}/(1 − e^{−c})) > 0, with c ≥ 3π/4.
- **The regression holds.** At (1, bq d, cq d) the specialisations `Zg`, `mainTermg`, `phase`, `Rtermg` and `Eg` are proved with
  standard axioms. bb checked that `CS_main_principal` proves exactly CN-1's display `(1/2) * Z d s = mainTerm d s + E d s` under
  `IsDisc d`, `3 ≤ d` and `1 < s.re`, the same as `CN1.CS.CS_main`.
- **Downstream, the statements suffice for (A3).** Per class, the negative part of the main term is ≥ −(const)·a^{−1/8}d^{−3/8} ≥
  −(const)·d^{−3/8} for a ≥ 1, and |E| ≤ Bg(a, d) ≤ Bg((2/3)√d, d) by `Bg_mono`.

## (0a)(A2) Class partition: PASS. The class is named and the basis fixed, per H4

- **The form coefficients.** In `formA`, `formB` and `formC`, bb expanded N(xA + y(B + Cω)) = (xA + yB)² + t(xA + yB)(yC) + c(yC)²
  and divided by N(J) = AC. That gives a = A/C, b = (2B + tC)/C and c_J = (B² + tBC + cC²)/(AC), as stated. `IsHermite.norm_eq`
  is proved from them, and `disc_form` (= dOf m) and `isHermite_top` are proved, with standard axioms.
- **`IsHermite`** is right.
  - One nit: `A_least` is implied by `span_eq` with C ≠ 0. J ∩ ℤ = {xA + y(B + Cω) : yC = 0} = Aℤ. It is harmless to keep, and
    `exists_isHermite` just has to supply it.
- **The H4 sorries are TRUE:**
  - `exists_isHermite` is the Hermite normal form;
  - `absNorm_eq`: N(J) = AC, the lattice index (det = AC);
  - `C_dvd_A`: Aω ∈ J forces y·C = A. The doc's argument AC | A² is also valid.
  - Hence `one_le_formA` and `formA_le_absNorm`, which are proved from them, give 1 ≤ a ≤ N(J).
- **`hasSum_classSum` names the class correctly.**
  - The sum over {I nonzero integral : mk0 I = (mk0 J)⁻¹} is ½ Z_{Q_J}(s) on Re s > 1, for m ∉ {1, 3}.
  - This is the bijection β ↦ J⁻¹(β) on (J ∖ 0)/{±1}, with N(I) = |Nβ|/N(J) = Q_J(x, y), and I·J = (β) gives [I] = [J]⁻¹.
  - It is stated as a `HasSum`, which is good: no junk `tsum`.
- **`dedekindZeta_eq_sum_classes`** (any number field, Re s > 1) is TRUE. The inner `tsum`s are summable there, and the HasSum
  form above is what the assembly will use.
- **`exists_classReps` is TRUE and supplies exactly what (A3) needs:**
  - J_Cl ∈ Cl⁻¹, from `exists_ideal_in_class_of_norm_le` applied to Cl⁻¹;
  - Hermite data;
  - J₁ = ⊤ with (1, 0, 1), so the principal class is CN-1's principal form with a = 1 (`form_one_zero_one`). N(⊤) = 1 ≤ (2/3)√d
    because d ≥ 3;
  - N(J_Cl) ≤ (2/3)√d (Minkowski, Converse.lean:31);
  - ζ_K = Σ_Cl ½ Z_{Q_{J_Cl}}.

  Then a_Cl ∈ [1, (2/3)√d], exactly `Bg_mono`'s range.
- **The kill condition does not trigger.** Everything is stated over Mathlib's `ClassGroup.mk0`, `absNorm` and `dedekindZeta`,
  with no forms bridge.
- **The import is legitimate here.** `dedekindZeta` brings Mathlib.NumberTheory.NumberField.DedekindZeta, which is fine for HCN:
  the analytic side uses zeta. The deny-list of ELEM does not apply, and KT-HCN (3) correctly does not deny `riemannZeta`.

## Record

- (0): `classNumber_le_two_iff` and `classNumber_eq_two_iff` are correct, definitionally checked, with the sets confirmed.
- (0a)(A1): the general CS statements are correct and TRUE. The regression to CN-1's `CS_main` is proved. `Bg` is the sharp
  majorant (2·Bg = Rp) and needs a small new lemma, as flagged.
- (0a)(A2): the class is named, the Hermite basis fixed, and all statements TRUE. `exists_classReps` matches (A3)'s needs.
- Nits (optional): a non-vacuity example for (0); `A_least` is redundant.
- **Tracks C, E and N may proceed.** Track F and the pre-flight are next in bb's queue.

AI review by bb, NOT an operator read-back.
