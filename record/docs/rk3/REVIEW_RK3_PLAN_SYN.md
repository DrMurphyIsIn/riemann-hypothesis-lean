# REVIEW_RK3_PLAN_SYN: bb's check of rk3/PLAN.md (KT-RK3 DRAFT) and rk3/SYNTHESIS_RK.md

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk3/PLAN.md **550c0047** (138 lines);
- rk3/SYNTHESIS_RK.md **0d8459a2** (60 lines).

Cross-checked against A0 8195263e, A1 fc255bf0 (bb REVIEW_A1_FINAL), B fad25f25 and W1C c810a8ca / REVIEW_W1C.

## Verdict

- **PLAN / KT-RK3:** FIT after one structural edit (P-1) and two smaller ones (P-2, P-3).
- **SYNTHESIS:** usable as SYNTHESIS, but two claims overreach (S-1, S-2). It is NOT a promotion candidate yet (S-3).

## PLAN / KT-RK3

- **P-1 (structural: track H needs a non-modulation-invariant class, or there is no second scale).**
  - V_L = C_c^∞(−L, L) is closed under modulation: g ↦ g·e^{iTx} maps V_L ONTO V_L. So R ≥ 0 on V_L "at height T" is the same
    statement for every T.
  - This is why ζ's plain window positivity does not grow with T: Y1 sits at 1.75.
  - The conductor log(T/2π) helps only on a FREQUENCY-LOCALISED class, e.g. U_{L,K}(T) = {φ·e^{iTx} : φ ∈ V_L, φ̂ concentrated in
    |t| ≲ K}. That class is a cone or subspace that is NOT modulation-invariant. On it, Ω(t) ≈ log(t/2π) near ±T, the pole term
    decays (Paley–Wiener), and the prime term carries the phases n^{−iT}.
  - **Required in H0(a) and KT item 0:**
    - define W_T on an explicit class of this kind, with K and its tail cost (φ̂'s mass outside |t| ≲ K);
    - make certification (H0(a), (b)) and detection (H0(d): W1C's packets) live on the SAME class.
    - Otherwise the race compares incompatible statements, and the "second scale" is an artefact of the definition.
- **P-2 (H0(e): the right unconditional input).** At polylog lengths y = (log T)^{O(1)}, the measure of T where Σ_{p≤y} p^{−1/2−iT}
  is badly aligned is governed by mean-value and high-moment theorems for SHORT Dirichlet polynomials (Montgomery–Vaughan type;
  near-independence of log p, a random model). Guth–Maynard concerns lengths N = T^{Θ(1)}.
  - Name the moment input for the "how often" step (CITED-READ).
  - Keep Guth–Maynard and Ingham/Huxley for the comparison with known density only (item 6).
  - As written, "GM bounds how often bad phase patterns occur" is likely the wrong tool.
- **P-3 (§0 "expected outcome").** "Reproduces the classical zero-free region and no more" is not what the RK-2 analogy predicts.
  - A0's gap persists as η → ½ (log 6 against Theorem D; log 2 against the ceiling). The classical region comes from 3–4–1 positivity,
    a different mechanism.
  - Register it as a failable PREDICTION ("reproduces the classical region", or "an O(1) gap even there"), not as an expectation.
- **KT-RK3 otherwise ✓.**
  - Items 2 and 3a–3c mirror KT-RK2 v1.1 correctly; 3a names Littlewood's conditional bounds as RH-strength.
  - Item 4 keeps W1C at the valid 4.7 / 33.1 with (Iso) proved or carried CONDITIONAL.
  - Item 5: DH's certified heights. Item 6: VK and density as presumptive-error lines.
  - Early stops (a) and (b) ✓.
  - Add to item 5: certification must REFUSE DH at the Euler-product input (its coefficients are signed and non-multiplicative), not only
    "through the margin". The margin refusal tests the pipeline; the input refusal tests the law (as K-2 / B (vi)).

## SYNTHESIS_RK

- **S-1 (§1, "(Derived sign lost) (ii) confirmed": the inference overreaches and is contradicted at L = 2).**
  - "Fields with ALL small primes inert certify FURTHER (A1, windows 17/18) … the primes consume positivity and never supply it" does
    not follow.
  - A1's window clause measures the PIPELINE's REACH, which is cost-capped (the joint Schur bound λ_K against ℓ; PREREG_A1 §0 and
    bb REVIEW_A1_FINAL). It does not measure where R_K stops being positive.
  - At certified strength A1's margins REVERSE between L = 1 (records larger, 11:0) and L = 2 (contrasts larger, 4:1 on the 18
    registered pairs). So a split prime does not uniformly consume positivity.
  - The prime term −⟨P g, g⟩ is indefinite, so it raises the form on some directions. "Never supply" is false as a statement about
    forms.
  - What IS supported:
    - Theorem O: the class-uniform worst case is set by prime terms, and the all-split pattern binds first.
    - A0 §8: the class-uniform sign dies at the POLE term.
  - Cite those for (ii), not A1's windows.
- **S-2 (§2, "every face reduces to one missing input"): method-relative, and necessary rather than sufficient.**
  - Corollary O′ shows that beating the CLASS CEILING by a window-certification law needs a split prime ≤ (c log|D|)². That is a
    NECESSARY condition for this ROUTE.
  - It does not show that Siegel-zero exclusion reduces to it, and it does not show the input SUFFICIENT: beyond the ceiling, the law
    must still reach L_det, which is OPEN with a sharp detector (A0 §11.1; track S).
  - The ζ-at-height-T clause is HEURISTIC (fine as labelled). Its natural form is Littlewood's: under RH, ζ(1 + iT) is approximated by
    the Euler product over p ≤ (log T)^{2+ε}.
  - Rewrite as: "for window-certification routes, passing the class ceiling needs polylog-length Euler-product information of RH
    strength: proved for χ_D (O′, Ankeny scale); HEURISTIC for ζ at height T (Littlewood scale)".
- **S-3 (promotion).** Not a CORE promotion candidate now. The reduction is method-relative, its ζ half is HEURISTIC, and its strongest
  support (S-1) does not hold. Re-assess after H0(c) settles ζ's realisability.
- **§1 minor wording.** "the class ceiling IS (Phase) in arithmetic form" should read "is analogous to". "Passing the ceiling needs a least
  split prime of SIZE about (log|D|)²" should read "a split prime ≤ e^{2L′} ≈ (c log|D|)², for D with no small prime factor".
- **§3 ✓.** It ranks the combinations honestly and claims no breach. Combination 1's "(Reach) … exactly where windows are strongest" is
  true but trivial: the gain is log log T, monotone. It does not supply (Iso) near T. Add that sentence.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): PLAN v1.1 941ae4e2 (pre-edit copy PLAN_v1_550c0047.md) and SYNTHESIS d96ddf2c (pre-edit copy SYNTHESIS_RK_0d8459a2.md); PASS

- **P-1 ✓.**
  - §0 has the structural correction: V_L is modulation-invariant; U_{L,K}(T) is defined with its tail cost; certification and
    detection sit on the same class.
  - H0(a) defines W_T on U_{L,K}(T), "NOT on V_L".
- **P-2 ✓.** The "how often" step uses MV-type mean values and high moments (§0 and H0(e)). Guth–Maynard is kept for comparison only.
- **P-3 ✓.** The O(1)-gap expectation is a failable prediction, and "reproduces the classical region" is NOT assumed. Item 5: DH is
  refused at the Euler-product input as well as through the margin.
- **S(a) ✓.** A1 is a check only (pipeline reach; the margin reversal).
- **S-1 ✓.** (ii) rests on Theorem O and A0 §8, not A1. "Primes never supply positivity" is not claimed.
- **S-2 ✓.** O′ is a method-relative NECESSARY condition, not a reduction and not sufficient (the L_det race is OPEN). The text says
  NOT a promotion candidate.
- **Open nits (minor wording, not blocking):**
  - SYNTHESIS :23, "The class ceiling IS (Phase) in arithmetic form": write "is analogous to".
  - :17, "a least SPLIT prime of size about (log|D|)²": write "a split prime ≤ e^{2L′} ≈ (c log|D|)²".
  - :48, the (Reach) sentence: add "this gain is log log T and monotone, and (Reach) does not supply (Iso) near T".
- **Final:** KT-RK3 v1.1 is FIT for the user's approval. SYNTHESIS is usable as SYNTHESIS and NOT a promotion candidate.

AI review by bb, NOT an operator read-back.

**In force (2026-11-06):** PLAN c3709403 (pre-edit copy PLAN_v1_1_941ae4e2.md) differs only in the status line and the §4 header
(KT-RK3 IN FORCE, user-approved) ✓. SYNTHESIS 38476ba6 (pre-edit copy d96ddf2c) applies the three wording nits exactly: :17, :23,
:48–49 ✓. No open items.
