# GATE_RK3 (lead, DRAFT, 2026-11-06): round RK-3 against KT-RK3 (rk3/PLAN.md c3709403 §4, IN FORCE)

rev. 3, FINAL: bb PASS (REVIEW_GATE_RK3 38bac195 → 1374ab7d; G-1..G-5 and both nits applied as worded; pre-edit copies GATE_RK3_ca047c50.md, GATE_RK3_35fb4c99.md). Once bb has
checked the gate as a whole, the record decisions go forward under the user's standing approval of 2026-11-06 ("I give you full reign
and permission and approval for proceeding"). Anything public still gets flagged. The user is holding RK-2 open, and this gate does
not change that. Nothing here is progress on RH. conjecture1_proved = False. Gate default: NO.

**The kill test.**
- KT-RK3 is v1.1. bb: FIT with P-1..P-3 (a3a419fb), then delta PASS (e4d41093, a18fee72).
- Approved by the user on 2026-11-06.
- PREREG log: rk3/PREREG_LOG.md. The disclosed exceptions:
  - H0's PREREG_AMEND was a mapping note written after the runs; bb confirmed it changes no prediction or class.
  - S's AMEND was post-observation, and S's rev 2 went unreported at first.
  - DH's runs 1–2 left no mtimes; they are timed from tool logs, all after the PREREG.

## 1. Verdict per track

| Track | Final memo (md5) | bb review | Verdict | Record content |
|---|---|---|---|---|
| H0, height as the second scale (FULL) | H/MEMO.md aaec161f (pre 491b6688 → 3dc97b9a) | REVIEW_RK3_H0 906ac736 → 5686710c (PASS, CONFIRMED) | NO; early stop (a) | See H0 below |
| S, RK-2's O(1) race | S/MEMO.md 56bca47c (rev 3 156092d7 plus the lead's status line; pre f163de10 → 52977570) | REVIEW_RK3_S d59277fa → 6fdf94db (PASS, CONFIRMED) | NO; a barrier theorem for the Λ ≥ 0-majorant detector family | See S below |
| DH, the Deuring–Heilbronn dichotomy | DH/MEMO.md a1eb458f (pre 15c7b15b) | REVIEW_RK3_DH e389dd5f → d5c30a3d (PASS, CONFIRMED; no open items) | Landau–Page strength, no more (registered expectation HIT) | See DH below |
| F, the function-field positive control | F/MEMO.md 33cfbdd6 (R-1 + nits; pre c6b223ba) | REVIEW_RK3_F 8d327b71 → 80e10172 (PASS, CONFIRMED; no open items) | Control PASSES; ζ gate NO (calibration) | See F below |

### H0: height as the second scale

- **The class.** V_L is modulation-invariant, so the work is on the frequency-localised class S_L(κ) (bb P-1).
- **Certification.** L_cert(T) = log log(T/2π) − c, with c ∈ [0.014, 0.28], and no pole penalty.
- **The ceiling.** An aligned member of the class sits at log log(T/2π) + c_O.
- **Realisability.** Granville–Soundararajan Lemma 6.1 (CITED-READ) aligns phases only on p ≲ log T·log log T, while the ceiling
  needs about (log T)². This is the RK-2 shape.
- **D-2 FAIL:** no unconditional cancellation at polylog length was found in the sources read.
- **The race.** Detection minus certification ≥ 0.707 for every η (≥ 1.562 against W1C's 4.7/33.1). It excludes nothing.
- **Almost all T.** T^{1−η/2}, which is weaker than Ingham.
- **ζ's own prime term** provably ADDS positivity in 26 of 48 cells (FC-ζ). Beyond the ceiling ζ keeps its sign only through
  misalignment, which RH implies and which is not derived (D-2).

### S: RK-2's O(1) race

- **Comparison theorem (S-A1).** The bottom of the pole-free form is antitone in the comb. This fails as forms and at the pole.
- **Detector floor (Theorem X̃).** Every Λ ≥ 0-majorant detector has κ ≥ 1.27–1.31.
- **Theorem B0 (CERTIFIED for ℓ ∈ [11.55, 2995)).** Every such detector fires only where an all-split class member is already
  indefinite. B0 does not depend on all-split extremality (bb).
- **The open family.** Non-majorant detectors.

### DH: the Deuring–Heilbronn dichotomy

- **Repulsion.** BGTZ 2410.06082 Cor 1.1 (CITED-READ, bb-verified) gives a repulsion width ≤ 0.05, vacuous for q ≤ 3.4·10⁶. It
  never proves Theorem D′'s far field.
- **DH-2.** B0 holds verbatim with DH input.
- **Firing point.** The natural DH detector fires only at L ≥ 66 (HSW Maple caveat).
- **Explicit Landau–Page.** From McCurley via BGTZ (1.2). LZZ 2602.03626 (unrefereed, not reproduced) supplies only the verified
  range |D| ≤ 10¹⁰.

### F: the function-field positive control

- **The same shape as over ℚ.** The certification law, a ceiling at e^L ~ genus attained by all-split, and CRT realising patterns
  only to norm ~ genus.
- **The O′ analogue is a THEOREM.** A least split place at norm ~ genus², from Weil.
- **Unconditional positivity.** R_C ≥ 0 at every L (CERTIFIED on 39 curves, g = 1–30).
- **The input, as bb R-1 corrects it.** Weil's RH in spectral form, i.e. bounds along the whole tower (m → ∞) plus rationality.
  Counterfeit (c) shows that Hasse–Weil up to m = 27 is not enough. Neither has a Spec ℤ analogue on record.

## 2. What the round established (proposed record entries; method-relative)

1. **The wall's shape for window-certification laws, confirmed in a second family.** H0 reuses RK-2's method, so this is a second
   family, not an independent one (bb G-2). For ζ at height T, as for imaginary quadratic fields:
   - window positivity reaches log log(conductor) − c;
   - a class ceiling sits at log log(conductor) + O(1);
   - for a window-certification law to pass that ceiling, it is NECESSARY to control the Euler-product pattern on primes up to
     about (conductor-log)². This is a necessary condition for window laws only, not a general requirement (bb G-2).
   - The constructive guarantees reach only about conductor-log (CRT for χ_D; Dirichlet via Granville–Soundararajan Lemma 6.1 for
     ζ, with an extra log log factor). No memo proves that patterns are not realisable beyond that (bb G-1).

   Over function fields the corresponding control is a theorem (Weil's RH along the whole tower plus rationality), and the ceiling
   is passed.
2. **A cap on the Λ ≥ 0-majorant detector family (S's Theorem B0, with three qualifiers, bb G-3).**
   - It is CERTIFIED only for ℓ ∈ [11.55, 2995).
   - It caps CLASS-UNIFORM laws, not per-field computations.
   - It survives Deuring–Heilbronn input (DH-2).
   - What stays open is the family outside it: non-majorant (counting) detectors, density / large-sieve detectors, and non-local
     class-information detectors.

## 3. Proposed gate verdict

NO under KT-RK3. No height-scale exclusion, no candidate, no STOP triggered. All four tracks are bb-CONFIRMED, F after R-1.

## 4. Decisions (to be taken under the user's standing approval; the public ones are flagged)

- **Hold or close.** RK is HELD OPEN (the user, for RK-2). The lead proposes holding RK-3 open too, consistent with that.
- **CORE.** No CORE edit while RK is held open. The candidate "Two scales" extension is drafted in §2.1 for when the user closes RK.
- **KT number.** None while held open. By round order it would be KT86, after RK-2 = KT85 and ORTH-1/2 = KT83/84.
- **Next work (internal).** The open items:
  - non-majorant detectors;
  - multi-height (3-4-1-type) laws, from H0's OPEN list;
  - the Weil-island Lean check of F, deferred;
  - real quadratic fields, RK-2 D, deferred.
- **Public (flagged).** The RK-2 C Lean package is a release candidate. bb has no open items apart from the path fix, which is still
  pending. Publishing it is a public step. bb treats the user's standing approval, as relayed by the lead, as covering internal steps only; publishing needs the user's own word.
