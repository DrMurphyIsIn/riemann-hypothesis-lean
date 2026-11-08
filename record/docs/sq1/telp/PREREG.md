# PREREG, track telp of round SQ-1 (2026-11-05), written before any computation

RULES.md 22f84669 and PLAN.md 1dad7f4f bind. conjecture1_proved = False. Nothing below is progress on RH: it is a
kernel check of a NEGATIVE (a form that is NOT positive) and a costing.

## Object (fixed now)

The Habiro Gram of twoleg/W2 witt_surface.md (53157e30) section 4.2, row 1: label family {1, ..., 12}, s = 0.04, world
zeta, rule Habiro, exactly as scripts/w2_2_harness_witt.py defines it (read in full this session):

  D_ij = log n_i - log n_j,  F_ij(x) = s sqrt(pi) exp(-(x - D_ij)^2 / (4 s^2)),  G_ij = F_ij(0)   (the L^2 Gram)
  poles_ij = 2 pi s^2 e^{s^2/4} (sqrt(n_j/n_i) + sqrt(n_i/n_j))
  arch_ij  = (-log pi - gamma) F_ij(0) + int_0^inf [2 F_ij(0) - e^{3t/2} (F_ij(t) + F_ij(-t))] / (e^{2t} - 1) dt
  prime_ij = sum over prime powers k = p^a of k^{-1/2} log p [ (phi(n_j)/n_j) F_ij(log k) + (phi(n_i)/n_i) F_ij(-log k) ]
  M = poles + arch - prime   (real symmetric 12 x 12)

The record says (COMPUTED): inertia of (M, G) = (11, 0, 1), lambda_min = -2.243e-1. This is the cleanest failing window
(one negative direction; the other two windows have 4 and 2).

## What will be done, in order

1. Arb (python-flint 0.9.0, venv314): enclose every entry of M and G as a ball (integral by acb.integral on [delta, T]
   with a mean-value bound on [0, delta] and a closed-form tail beyond T; prime sum truncated at K0 with an explicit
   tail bound). CERTIFIED label.
2. From the Arb midpoints: the generalised eigenvector of the negative eigenvalue, rounded to an integer vector v
   (COMPUTED). Then the Arb value of v^T M v (CERTIFIED, both sides).
3. Rational box: S = 10^12, Mint = round(S * mid), rho = max radius + 1/(2S). Telperion emitter `rayleigh_gram`
   (research-main, unmodified) with J = -Mint, I = identity, c = v, theta >= S * rho * 12: the kernel re-does
   c^T J c - theta c^T I c > 0 by norm_num. One bridge lemma of my own (Lean, Mathlib only): for every real symmetric A
   with |A_ij - Mint_ij / S| <= rho, sum_ij v_i v_j A_ij < 0 (Cauchy-Schwarz: (sum |v_i|)^2 <= 12 sum v_i^2), and the
   instance theorem that applies it to the emitted certificate.
4. Lean v4.34.1 in an APFS clone of rec1/kr_build (`cp -cR`), only via `ARDA_LEAN_SLOTS=1 leanlock.sh`;
   `#print axioms` must be a subset of [propext, Classical.choice, Quot.sound]; lean4export; export size recorded;
   nanoda 37cb87b7 clean run; must-reject: one literal of Mint (occurs once in the export) changed to an ABSENT value;
   the failure must be in src/tc.rs (def_eq), not src/parser.rs.
5. Scope of a POSITIVE certificate (no computation beyond what 1-4 measures), from y1kc/MEMO.md e92234f1 rates.

## Predictions (what would falsify each)

P1. The Arb midpoints of M agree with the harness's float M (recomputed with the record's script, same labels and s)
    to max entry difference < 1e-9, and the Weil rule (r = 1) run through the same Arb code gives lambda_min > 0
    (record: +2.276e-4). Falsified by a difference > 1e-6 or a negative Weil lambda_min: then my transcription (or the
    harness) is wrong and nothing is emitted until the discrepancy is explained.
P2. lambda_min(M, G) from the Arb midpoints is in [-0.2250, -0.2236] (record -0.2243). Falsified outside that band.
    If lambda_min >= 0 the W2 negative is a float artefact (that would be the finding; report it, emit nothing).
P3. An integer witness v with max |v_i| <= 10^4 has v^T M v certified < 0 with the Arb ball's upper endpoint negative
    and its relative radius < 1e-8. Falsified if no such v exists at that scale (then widen the scale; a failure at
    10^6 means the margin is not what the record says).
P4. Every Arb entry radius is < 1e-20 at 200 bits, so rho ~ 5e-13 is set by S, and the kernel margin
    c^T J c - theta c^T I c is at least 0.9 times -S v^T M v. Falsified if the radii exceed 1e-13 (then raise S).
P5. Kernel: lake build exit 0; axioms standard; export non-empty (> 1 MB, dominated by the Mathlib closure of norm_num);
    nanoda exit 0; must-reject exit non-zero with a tc.rs assertion. Falsified if nanoda accepts the tampered export:
    then the kernel claim is WITHDRAWN and only the Arb label stands.
P6. Cost: under 0.5 CPU-h of Lean for the whole negative (the record's comparable 12 x 12 norm_num theorems take
    seconds; the Mathlib import dominates).
P7. Scope (ESTIMATE, from y1kc section 5): a label-family (finite subspace) Gram certificate for K <= 25 labels is a
    rayleigh/PSD check of seconds; a FULL window floor (every test function supported in [-L, L]) for a square
    construction at L = 0.5 and 1.0 costs what y1kc's rows say (head PSD 0.02 MEASURED / 0.5-3 CPU-h; Gram assembly
    2-20 / 1e2-1e3 CPU-h) plus NEW Lean for the construction's own archimedean term, with the prime side a one-line
    change of multiplicities. Nothing here can be falsified by this track; it is an estimate with a band.

## Not done, by design

No subagents. No edits outside sq1/telp/ and the clone. No change to this file after it is written
(amendments, if any, in PREREG_AMEND.md).
