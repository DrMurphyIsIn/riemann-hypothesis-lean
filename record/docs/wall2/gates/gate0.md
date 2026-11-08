# WALL-2 Gate 0 (lead, session e4), 2026-10-14. Reviewed by bb (fixes G1–G4 applied); all seven tracks reviewed

conjecture1_proved = False. All the work is AI work.
- Every track was independently reviewed by session bb, and its corrections are applied.
- Reviews: [auditor's tree]/review_wall2_{F1,F2,X1,X2,X3,H,T}/ and review_baez_duarte/.

## Verdict: the wall HOLDS, and is now mapped precisely. No mechanism survived. Not progress on RH.

**The wall (from WALL-1).** Given density, RH is the step from "density zero" to "empty". Density is PROVED; a
sufficient ingredient set is Broucke's (R) + (F).

**What WALL-2 adds.** On the frontal side the empty step is a LOWER bound, and every tool examined in WALL-1/2 gives only UPPER
bounds.
- (F1) A hypothetical off-line zero ρ0 forces its own recurrence set to have measure at most ≈ T^{θ*(β0−r)}, by
  Rouché counting plus Selberg's exponent. Ruling ρ0 out would need ≥ T^{θ*+δ}. That is "one off-line zero forces
  ≥ T^{θ*+δ} zeros", which for every disc is ⇔ strong recurrence ⇔ RH.
- (F1) The random-model probability of the target is exactly 0 (Prop A, trivial given density). So all of the
  recurrence is finite-T error of Bagchi's limit theorem at a null ball.
  - The needed input is a lower bound on large values of the non-Euler remainder at probability ~T^{−c}.
  - Every tool examined in WALL-1/2 that uses the functional equation or integrality gives upper bounds.
  - The large-values conjecture gives only a density-hypothesis-level cap.

## Track outcomes
| track | verdict | named obstruction / result |
|---|---|---|
| F1 effective self-approximation | NO | KT19 (support test, scoped to density-o(T) objects; its escape clause ⇔ RH). Would-suffice statement above. EP5 contrast: model recurrence q ≈ 2.05e−4 (bb), consistent with WALL-1. Four EP5 recurrences Arb-certified as Rouché instances (reviewed by bb: SOUND; the core certificates need only acb Hurwitz zeta, and only the f1_tel_winding cross-check uses arb_fakes from the unpushed branch). One of them, τ = −14317/1000, maps ρ0 onto EP5's own lowest zero (15.668): a genuine Rouché instance, but another zero, not a near-coincidence, so it is not evidence of recurrence frequency. |
| F2 rung ladder | target found | Best frontal target: N(σ,T) ≪ T^ε for all σ > 3/4 (implied by Lindelöf via Halász–Turán; every polygon fake fails it, where the polygon means EP5, EPQ2, DH, DMV and FK5; FF fakes with an off-line zero at σ ≤ 3/4, e.g. q = 8 (β = 2/3) and q = 11, DO satisfy it; open window (3/4, 0.875]†, or (3/4, 1) classically). "Finitely many off-line zeros" does not collapse to RH by any known route. Selberg zeta functions are a calibration case (real exceptional zeros; (R)/(F) unverified). |
| X1 homogeneous dynamics | NO | KT17, the tempered/unitary-axis ceiling. Horocycle exponents restate the zero-free ladder. Duke/ELMV are EP5-blind. Deuring cusp dominance separates h = 1 from h = 2 only to finite height (D−163 to 34.37; EP5 to 9.19 < 15.668; heights are mpmath continuum values, float, not certified), capped by Heegner–Baker–Stark. |
| X2 infinite polydisc | NO | KT18 (automorphism-invariant / almost-every-base-point statements are dead). Every Euler-product lift is cyclic (Dan–Guo/Nikolski), and ℓ²-blindness holds below Re s = 1. Báez-Duarte separates ζ from EP5 at Arb level (4% margin, low-height only) and cannot reach DH. |
| X3 o-minimality | NO | KT15 (definability / almost periodicity). Padgett–Speissegger: ζ is not definable at unbounded height. The dimension count is a heuristic. Gonek's "FE inert" holds only for his conjugated construction (GAP). |
| H harness | infrastructure | Validated evaluators and zero lists to T = 2000 (95 new near-line zeros). BZ, a Beurling object whose off-line zero set is exactly {ρ, ρ̄}, at β = 0.85: beyond its line in theory; (F) at θ = 1/2 CONJECTURED, with seed-dependent finite-range evidence. Li λ_n on the fakes: EPQ2 first negative at 246, EP5 at 5713 (both reproduced by bb), DH at 328997 (same-session, float) (all zero-driven; "nothing ζ-specific" is tautological). |
| T Telperion | core SOUND (bb) | ARB (arb_fakes, bb-reviewed; arb_fakes is on the unpushed branch wall2/telperion-fakes): zero boxes and off-line counts to T = 1000 (all 18 match track C), the EP5 knife edge, EPQ2/EP5 negative Li (first at 246 and 5713, reproduced to every printed digit by contour quadrature). Negative controls: the two function-level emitters (winding_box_zero, grid_modulus) rejected every fake; the others are not function-level tests. li_rung_certificate has a provenance GAP, not a soundness bug. Ramification.lean is KERNEL (decide; Dedekind–Kummer only in comments). T found the arb_dh unsoundness. |

## New and amended kill tests
- **KT14 (calibration polygon), CORRECTED.**
  - It only refutes mechanisms; it never certifies them.
  - DMV-type objects refute "Euler product + (R) + density" only with (F) at θ > 1/2.
  - No Beurling system with ζ-strength (F) and an off-line zero beyond its line is known. That is itself a finding:
    a mechanism using Euler product + (R) + ζ-strength (F) + density is refuted by no known object.
- **KT15**: definability / almost periodicity (X3, reconciled wording).
- **KT16**: folded into KT14.
- **KT17**: tempered/unitary-axis ceiling (X1).
- **KT18**: Bohr lift (X2, restricted wording).
- **KT19**: support test (F1, scoped).

## The sharpest statement of what is missing (after WALL-1 + WALL-2)
A LOWER bound on the frequency of near-coincidences of ζ's non-Euler remainder near a hypothetical zero, at
probability T^{−c}, that holds for ζ and fails for every calibration fake. Since the step is ⇔ RH, this is a
reformulation, not leverage. Its value is in naming the ingredients:
- functional equation;
- integrality;
- ζ-strength (F).
These are the ingredients ζ has and the known fakes each lack. No known object isolates any one of them at ζ
strength. (The earlier inference "Selberg zeta ⇒ integrality" is withdrawn as a GAP: it is confounded by order 2, weak
(F) and the lack of a limit law, and Selberg's (R)/(F) are unverified.)

## Telperion soundness work arising (MERGED, by the user's instruction)
- **PR #740 (5d1c8c579).**
  - arb_dh.winding_number was node-sampled, not rigorous. Rigorous segment winding is now the default.
  - dh_zeros.json re-issued; DH has 5 off-line zeros to T = 300, not 4 (the missing one is
    ρ = 0.8695305796 + 240.4046723514i).
  - Completeness proved: 214 = 204 + 2·5.
- **PR #739 (8a278b28b).** The old Báez-Duarte family is not an RH criterion (d² ≥ 1/2 − (ln 2)²). It now uses
  Bagchi's g_k.
- **Open:**
  - Zenodo: the Newman/QRH deposits are NOT affected (newman-v1.x and qrh-liu-v1.1.0 are Arda git tags only). The affected deposits are riemann-hypothesis-lean v1.0.0 and v1.0.1 (concept 10.5281/zenodo.23352050); a v1.0.2 sync, with a CHANGELOG note and any staged arXiv build moved to v1.0.2, is the user's call;
  - the TELPERION_REQUIRE_FLINT CI hardening;
  - li_rung_certificate's provenance gap;
  - wall2/telperion-fakes is unpushed.

## Paper v1.2 change list
See obstruction/V1.2_CHANGES.md. Releasing it is the user's call.
