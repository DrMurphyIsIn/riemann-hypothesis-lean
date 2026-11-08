# WALL-2 / T: Telperion certification report

Track T, 2026-10-14. Saved by the lead from T's final message, because the harness blocked T's own write.
conjecture1_proved = False. Not progress on RH. REVIEWED by bb: core SOUND, with minor overstatements ([auditor's tree]/review_wall2_T/). The zero boxes, counts, knife edge and negative Li are now ARB (bb-reviewed). Wording fix: "no emitter accepted a fake" becomes "the two function-level emitters rejected every fake; the others are not function-level tests".

## Lead's notes (added when saving)
- **DH Li.** T's estimate that DH first goes negative near n ~ 1e5 is superseded. Track H finds the first negative at
  **n = 328997**, by two independent methods (wall2/H/README.md). bb's review of H confirms H's Li numbers.
- **arb_dh winding.** The soundness finding below was independently confirmed by bb as UNSOUND-WITH-DOWNSTREAM-IMPACT
  ([auditor's tree]/review_telperion_winding/). The fix is branch fix/arb-winding-rigor, under review.
- **arb_fakes.** bb's winding audit judged arb_fakes.rigorous_winding / count_offline SOUND, apart from the missing
  pole guard. That is an independent review, not T's self-audit.

## Trust classes
- **ARB:** a python-flint ball certificate. Rigorous if Arb and the code are right, but not a kernel theorem.
- **KERNEL:** Lean `decide`, standard axioms only.
- T wrote all the ARB code in telperion.arb_fakes. T's own check of its rigour is a self-audit; bb's audit is the
  independent check.

## Branch
wall2/telperion-fakes in [Arda checkout], from 43797a7c7. Not pushed, no PR, no registry.
- 7a3c32c9e: arb_fakes plus tests (10 pass).
- a8e0dfa69: examples/wall2_fakes with scripts, compact certs, Ramification.lean and a README.

Full outputs are in wall2/T/certs. TOOLS note: wall2/T/TOOLS.md.

## 1a. Zero boxes (ARB)
Each zero has winding exactly 1 in a 0.02 × 0.02 box, at precision 96 and 144:
- EP5: 0.93297+15.66825i and 0.93767+29.98340i.
- EPQ2: 0.86239+41.76697i and 0.83666+56.18315i.
- DH: 0.808517+85.699348i. arb_dh's existing certificate for this zero uses the node sampler, so it is not rigorous.

## 1b. Off-line counts (ARB)
All zeros in (σ0, σR) × (1/20, T).
- **Right edge.** σR is certified zero-free for Re s ≥ σR by a dominant-term bound: EP5 8/5, DH 8/5, EPQ2 5/2.
  EPQ2 has zeros with σ > 2, e.g. 2.0794+7.6289i.
- **Agreement.** Every height-10 strip matches track C's list.

Counts at σ0 = 0.6 / 0.7 / 0.8:

| object | T = 200 | T = 1000 |
|---|---|---|
| EP5 | 31/22/15 | 191/119/66 |
| EPQ2 | 23/19/18 | 152/118/97 |
| DH | 3/2/1 | 24/17/7 |

The knife-edge zero 0.79977772+61.14i is correctly excluded at σ0 = 0.8, with segments as short as 1.5e-4. This
upgrades WALL-1 C (to T = 1000) and the σ0-cut counts in claim B1 to ARB-CANDIDATE. They are pending bb's sign-off
on arb_fakes, which is already judged SOUND apart from the pole guard. B1's own region, (1/2, 1.2] × (0, 200] = 35,
is NOT covered by these boxes, because σ0 ≥ 0.6.

## 2. Li coefficients (ARB)
- **Setup.** The completed functions and FE data are in the arb_fakes docstring; the FE self-check error is below
  3e-36. ζ matches li_coeff and track H.
- **EPQ2.** λ_n is certified NEGATIVE from n = 246, with 56 negative runs up to 3000. The driver is the σ > 2 zero
  (the a(1) = 0 artefact).
- **EP5.** Certified NEGATIVE from n = 5713, with 34 runs up to 9000. The driver is 0.933+15.67i.
- **DH and ζ.** Positive for n ≤ 3000. DH's first negative is at n = 328997 (track H; see the lead's note).
- **Reading.** A finite Li prefix up to n = 5712 is satisfied by a fake that has ≫T off-line zeros.

## 3. Negative controls (layer 1)
No emitter accepted a statement that is false for a fake.
- **Refused for EP5/EPQ2/DH:** box_localization and empty_band (n_line = 0, n_total = 2).
- **Refused wrong counts:** winding_box_zero with a rigorous backend.
- **Refused on all 6 adversarial grids:** grid_modulus_nonvanishing.
- **dVP 3-4-1 input:** Arb-certified FALSE for DH (0.00257 at s = 1.02, t = 85.71) and, barely, for EP5/2
  (0.98960 at s = 1.25, t = 170.15).
- **li_rung_certificate: PROVENANCE GAP.** It accepts any lo > 0, including a fake's. It is kernel-sound: the hlo
  hypothesis is then false, so the theorem is vacuous. Fix: bind lo to li_coeff at certify time.
- **bagchi:** non-discriminating. Minor: it evaluates at float points, not at the rational points the certificate
  names.
- **FK5:** no function-field emitter exists, so it was not run.

## 4. Kernel
examples/wall2_fakes/lean/Ramification.lean, core Lean, checks in 6 s.
- For Q(i), Q(√5), Q(∛2), Q(ζ5) and each p < 30, `decide` checks the factorisation mod p, the irreducibility of each
  factor, Σ e f = n, and "ramified iff p | disc".
- Dedekind–Kummer and disc = d_K are CITED, not checked.
- A false row is rejected.

## 5. Soundness finding (independently confirmed by bb)
arb_dh.winding_number / certify_offline_zero, the DEFAULT winding_box_zero backend, samples only at nodes.
- **Test.** f = (z−a)(z−b), both zeros inside the box near an edge. It returns 1 at n_per_side 24 and 48, and
  winding_box_zero_certificate issues an "arb" sidecar claiming exactly 1 zero. The true count is 2; rigorous_winding
  gives 2.
- **Reproduce** with scripts/winding_soundness_demo.py and the pytest test.
- **Unaffected:** ζ's RH-in-box driver uses segment_winding_certificate.
- **Downstream:** bb has since audited the existing sidecars and inventories (review_telperion_winding).

---
# Addendum (T, saved by the lead): branch commit d75bf8a86

## Lead's notes on this addendum
- **§D is superseded.** bb's review ([auditor's tree]/review_baez_duarte/) found the old variant WRONG, not merely
  unsupported: d²_N ≥ 1/2 − (ln 2)² ≈ 0.019547 for every N. The fix is PR #739 (Bagchi's g_k family), which the
  auditor has cleared and which awaits the user.
- **§A labels.** "ARB-CANDIDATE (soundness audit pending)" applies to the arb_fakes certificates. bb's winding audit has
  since judged arb_fakes SOUND, apart from the pole guard, which is being added.

## A. The auditor's rigour standard
- Every winding-based sidecar is labelled "ARB-CANDIDATE (soundness audit pending)". That covers the zero boxes, the
  counts and the knife edge. TOOLS.md says the same.
- Existence and uniqueness: each named zero has an argument-principle count of exactly 1, in a box strictly inside
  Re s > 1/2 (σ ≥ 0.799).
- Knife edge: σ0 = 0.8 is kept, with a certified gap. certs/EP5_knife_edge.cert.json puts that zero (winding 1) in
  [0.7995, 0.79995] × [61.139, 61.1415], strictly left of 0.8 by 5e-5.

## B. What count_offline / rigorous_winding certify
- **Theorem used.** The argument principle on a rectangle R. f is holomorphic near R and has no poles in R (the fakes'
  only pole is s = 1, and every box has Im ≥ 1/20). There are no zeros on ∂R. Then #zeros = (1/2π) Δ_∂R arg f.
- **Segment setup.** For a segment [p, q] with midpoint m and half-length r:
  - B is an Arb ball covering the whole segment, of radius r(1 + 2^-40);
  - D is an Arb upper bound for |f'| over all of B, from an acb_series jet;
  - c is the exact centre of f(m);
  - ρ = rD + the half-widths of f(m).
- **Acceptance.** By the mean value inequality, |f(z) − c| ≤ ρ on the whole segment. The segment is accepted iff
  4ρ² < |c|², checked in exact Fractions.
- **What acceptance gives.** |f| > |c|/2 on the whole segment, so the edge is zero-free with an explicit lower bound.
  The continuous arg change on the segment is exactly Arg(f(q)/c) − Arg(f(p)/c), each term in [−π/6, π/6].
- **Subdivision.** 8 segments per edge to start, with adaptive bisection; it REFUSES after 40 levels.
- **Reading off the integer.** The total divided by 2π must lie within 1/4 of a unique integer, again in exact
  Fractions. Zero boxes are re-run at 1.5× precision with a different subdivision.
- **Trusted.** Arb's ball semantics for acb_series.zeta(s, a), and the python-flint bindings.

## C. Evidence that arb_dh.winding_number is not rigorous
- f = (z−a)(z−b) with a = 0.51 + 1e-4i and b = 0.51001 + 2e-4i, on the box [0,1]², with exact Arb balls.
- It returns 1 at n_per_side 24 and 48, and winding_box_zero_certificate(expected 1) ACCEPTS. The true count is 2.
- Files: examples/wall2_fakes/scripts/winding_soundness_demo.py and
  tests/test_arb_fakes.py::test_node_sampling_undercount_vs_rigorous.
- Missing step: no bound on the arg change between nodes, and no lower bound on |f| along segments.

## D. Báez-Duarte (superseded; see the lead's notes)
- The frozen bounds are non-monotone: 0.515727, 0.377303, 0.312866, 0.269479, 0.270180, 0.289010.
  - Cause: the [0, δ] tail with δ = 1/(4N).
  - The same coefficients at δ = 1e-4/N give 0.1839, 0.0858, 0.0714, 0.0572, 0.0569, 0.0514.
  - Each frozen rung is a valid but loose upper bound.
- The quantity is not Báez-Duarte's. T judged "RH ⇒ d² → 0" UNSUPPORTED for it; bb has since shown it FALSE.

## E. Cross-check with track H
- Li λ_n agree to within 6e-9 relative for n ≤ 3000 (EP5 to 9000).
- The negative sets are identical: EPQ2 first negative at 246, EP5 at 5713. Strip counts agree.
- Correction: DH's first negative is n = 328997 (H, two float methods). It is not Arb-checked, since the series route
  would need N ≈ 3.3e5 at about 3.3e5 bits, which is infeasible. T's earlier "~1e5" was wrong.

Commits on wall2/telperion-fakes: 7a3c32c9e, a8e0dfa69, d75bf8a86. Not pushed.
