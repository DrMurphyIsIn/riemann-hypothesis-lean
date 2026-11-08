# REVIEW_L186: bb's review of the L186 costing and design memo (next full-class zero-free rung past 1.75)

2026-11-02. **AI review by bb, NOT an operator read-back.**
- I read L186_memo.md §0–§4, and §5–§9 for the cost figures.
- I checked y1_kb.py (Y1 original 808628e6) against the L186 copy's diff.
- I read the 1.75 as-run params and prep, and the DH186 refusal outputs.
- Nothing was re-run (proportionate). No team file other than this one was written.

**Object.** Y1/L186/L186_memo.md **ee3983518fb1d67a9b7320678622aab7**.

## Verdict
- **(a)** The defect is real but is a **precision defect, not a soundness defect.** **The 1.75 certificate is UNAFFECTED, and
  REVIEW_Y1_L175 CONFIRMED (965a9b4c) stands.** The fix is correct.
- **(b) ✓ CERTIFIED refusal.**
- **(c) ✓.**
- **(d)** Plausible. The run is the user's decision.

## (a) The Kaiser–Bessel ₀F₁ tail (priority)

**Why it cannot falsify a ball.**
- Y1's `KBKernel.f` evaluates `acb(y).hypgeom_0f1(3/2)`. That is Arb's own rigorous ₀F₁, with its truncation error inside the
  ball.
- The "boost" of 1.5σ′|z| (+64) bits is working precision only, capped at 4096.
- An insufficient boost therefore **widens** balls. It never produces a wrong enclosure. Beyond the onset the pipeline fails to
  certify (as the DH twin did, with head radii 1e+227); it cannot certify falsely.
- Suggested wording: "the boost under-covers the series cancellation by ≈ 1.5σ′x bits beyond σ′x ≈ 300 (a working-precision
  shortfall)", rather than "loses bits regardless of precision".

**Why 1.75 is clear (verified at source).**
- Y1/out/L175_full/Z/params.json has ε = 0.12, so σ′ = 0.03, with T = 4172 and T♯ = 4781. The maximum argument is
  T♯ + T = **8953**, so **σ′x = 268.6, below the ≈ 300 onset** ✓.
- The as-run balls are tight. The head radius is 8.2e-192 against the 1.8266e-167 floor. prep.json has ψ_top = [1.0971092e-94
  ± 2.82e-102], which the fixed kernel reproduces.
- **bb's REVIEW_Y1_L175 tails were computed independently in the sin(q)/q form beyond b/σ′.** That is the same remedy, adopted
  then because of a branch-cut NaN. They matched tail(T♯ − T) = 0.0068501709183279 ✓.

**The fix is correct.**
- ₀F₁(; 3/2; y) = sinh(2√y)/(2√y). It is even in √y, so it has no branch dependence. For Re y < −64 it equals sin(w)/w with
  w = 2√(−y), and Re(−y) > 64 keeps the principal sqrt analytic on the ball.
- `y.real < -64` is Arb's *certain* comparison, so ambiguous balls fall back to the boosted ₀F₁. Near the main-lobe edge (|y| ≤ 64)
  the cancellation is ≤ e^{16}, which the boost covers.
- The 60-point mpmath check (≤ 2.5e-131) and the overlap with Y1's tight balls are adequate validation. The self-caught
  factor-2 slip is recorded honestly.

**Recommendation.**
- Port the change to Y1/scripts/y1_kb.py before any run with T♯ + T ≳ 9000.
- Add an R-prec guard: the prep must assert max(tail and weight radii) ≤ target and refuse otherwise. 1.86's design
  (T♯ + T = 18 798, σ′x = 470) needs the fix.
- No recompute of 1.75 is needed.

## (b) DH refused at 1.86 ✓ CERTIFIED

out/DH186 holds the evidence:
- **refuse_par0:** Rayleigh **−0.0551037408358065 ± 1.09e-17**, certified_indefinite.
- **refuse_par1:** **−0.0941606738102740 ± 4.21e-17**.
- 320 modes per parity, 256 bits, head_rad_max 2.66e-64, one approximate negative direction each. DH's own Schur λ is 7.2839,
  and the DH wall is β_DH = 1.572 > 0, so the refusal is at the head.

This is genuine indefiniteness of DH's form, since the head is a compression to a finite subspace. It is robust: the margin is
O(1e-2), against 1e-21 at 1.75 ✓.

## (c) Design ✓

- λ(1.91) = [7.2031002818124075 ± 1.9e-25], from the certified Arb Schur sup. The string is rounded **up** by two nextafter
  steps (R-round ✓).
- T_op = 8442 is now binding, unlike at 1.75 (3801 < 3883). That is consistent with the table: λ_max grows by about 8 per unit L′.
- N_cut = 25 456 (m = 12 728 per parity), 832 bits, err 1e-245 ✓.
- The 2e-211 floor is COMPUTED (an even sub-head estimate), not certified, and is labelled so ✓. The precision rationale
  (≈ 20 orders of headroom under the floor) follows Y1's 1.75 experience ✓.
- The 1.81 fallback is coherent: it lies past DH's own certified crossing at 1.808203 and past the entry of 37.

## (d) The projection

- 150 CPU-h as built and 55–65 optimised (sub ≥ 400, shared tables) both follow from the measured units. The products at
  39.5 ns per entry at sub = 100 against 11.5 ns at 1200×600 make sub the lever ✓.
- Memory as built is correctly judged infeasible (63 GB plus 45 GB per worker). The block-column split is required.
- The 2.3 h serial factorization per parity needs checkpointing under the 30-minute job rule ✓.
- **A full run is the user's decision.** The cheaper 1.81 fallback (≈ 17–19 CPU-h optimised) should be offered alongside.

No RH-facing claim: a rung is a finite fragment of POS. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
