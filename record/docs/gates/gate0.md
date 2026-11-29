# Gate 0 (Phase 0 scoping), 2026-10-07

## Thread C: going below 7/8. Decision: NO-GO (closed with the ledger)
Source: C/loss_ledger.md (exponent-reader). The lead re-ran C/scripts/exact_bookkeeping.py.
- Boundary identity: sigma0 = 5/6 + (M - 2 ell)/12 + excess/2; it reproduces 11/12 and 7/8. The endpoint certificate is
  exact (true min 2.2815e-4 against the stated 1.11e-4).
- Bottlenecks (1)-(5) named by the prior analysis are NOT binding (or gain < 1e-4). The binding ones are new:
  - (6) the reflected-energy range, M + ell <= 1 and 2M >= 1 + 3 ell, a floor of 13/15 with proved inputs;
  - (7) the floor-bin trivial count.
- Architecture floor: sixth-power sparsity gives theta >= 5/6, hence Lambda >= 2(5/6 - 1/2)^2 = 2/9 = 0.2222 > 0.22. So no
  version of this method beats Polymath15 even with full success. (At 13/15, Lambda would be 121/450 = 0.2689.)
- The best specified theta is 7/8 with proved inputs. Getting to about 0.85 needs an OPEN conjecture (a K+D sextic large
  sieve on the unreflected row) and an unverified high side. Not a "specified computation", so the gate is not met.
- k = 2 fails at the completed reflection (self-dual Moebius x Gauss sum); only k = 6 absorbs Moebius via Hasse-Davenport
  plus Patterson's cubic theta.
- Value kept: a precise ceiling result ("this architecture cannot beat 5/6").
- Caveats:
  - The 13/15 and 5/6 floors come from the reader's model of the paper's bookkeeping. The model reproduces both published
    boundaries, but these floors are not proofs.
  - The claim "explicit m-fold theta coefficients are known only for m <= 3" is from memory; the lit cache has no source.
- Correction to [local path]: the fourth-moment lemma (kappa >= 3/4) and the principal Euler region are NOT
  binding obstacles at 7/8.

## Thread A: beating 0.22 via Polymath15. Decision: NO-GO (kill the formalization; keep the curve)
Source: A/lambda_curve.{csv,md} (dbn-scoper). All numbers are floating numerics, not Arb.

| X/2 | Lambda_min | barrier margin |
|---|---|---|
| <= 1e3 | none <= 1/2 | – |
| 1e4 | 0.678 | 0.96 |
| 1e5 | 0.510 | 0.94 |
| 6.4e5 | 0.429 | 0.94 |

- The binding hypothesis is (ii), the canopy: the phase-free triangle bound, which is P15 section 10's 1/log X barrier.
  - (iii) is trivial everywhere. (i) is free here: the Lean form needs only the strip sigma >= (1+sqrt(2 Lambda))/2, and
    QRH covers it whenever Lambda > 9/32.
  - Zeroing the Thm 1.3 error changes Lambda by < 0.002, so a better approximation does not help.
- Fit: Lambda ~ 5.06/log(X/4pi) - 0.012 (max residual 0.0016).
  - Lambda = 9/32 needs X/2 ~ 1.9e8; 0.27 needs X/2 ~ 3.7e8.
  - The fit predicts 0.215 at X/2 = 3e10, consistent with P15's 0.22.
- Lead verification:
  - The fit was re-evaluated.
  - p15_replicate.py was re-run. With c = e^{0.02y} it gives 0.0266 / 0.0473 / 0.0933 against the published
    0.0263 / 0.0470 / 0.093. The script's default c = 1.03 is lower by about 0.006. This is a convention difference in
    the gamma-bound constant: P15's printed F values used 1.004. canopy.py uses Thm 1.3's own bound, and c = 1.03 is
    conservative, so it could only raise Lambda_min.
- Caveat: the barrier time direction was sampled at 41 points rather than bounded. Not decision-relevant.
- Result kept: the curve Lambda_min(X) at kernel-feasible heights, which was previously unknown (Route C section 7.3).
  Formal improvement below 9/32 by this route needs X/2 >~ 1.9e8.

## Thread B: QRH-conditioned Weil positivity. Decision: NO-GO (kill; keep the horizon note as a barrier result)
Source: B/horizon.md (weil-scoper). Float64 numerics; the step-3 argument is analytic.
- Reconciliation:
  - 0.36 is where the archimedean-only form goes negative (about L = 0.37). It equals the Weil form only while
    2L <= log 2.
  - With the n = 2 prime term kept, the Weil form stays positive. Floors (half-width L): 1.8e-4 at L = 0.4, 9.4e-7 at
    0.5, 5e-8 at 0.55, 1.6e-9 at 0.6.
  - The Lean floors sit 2.7 to 4.5 times below these, which is consistent.
  - So the frontier (2/5 default, 1/2 heavy) is a certificate-cost frontier, not a truth threshold.
- Step 3 (decisive): each off-line quadruple contributes 2(|C|^2 - |S|^2), with S pairing g against e^{i gamma u} sinh(delta u).
  This is indefinite for every L > 0 and delta > 0; the strip only caps |S|. The lead checked the identity by hand: ghat at
  gamma +- i delta = C -+ S, and Re[(C-S) conj(C+S)] = |C|^2 - |S|^2.
- Numbers, reproduced by the lead re-running step3.py and reconcile.py (identical output):
  - at L = 0.55, one quadruple at delta = 3/8 subtracts about 3.1e-2, against a true margin of 5.3e-8;
  - at L = 1, delta 0.05 gives -3.3e-3 and delta 3/8 gives -0.193, against a margin of 3.3e-13.
  So the gain in L over 1/2 is 0%, without an on-line lower bound.
- Detection horizon L*(delta, gamma) tracks (1/2) log(gamma/2pi) within about 15%; delta moves it by only 10-25%.
  Off-line zeros exist only above 3e12, so detecting one needs L of about 13.
- In-strip counterfeit: xi times a symmetric rational factor merges two zeros into an off-line quadruple. It goes negative from
  L about 0.34-0.43 at height 17.6. The L = 1/2 certificate separates zeta from it only through the Euler product.
  This is a synthetic control, not an L-function.

## Summary
All three Phase 0 threads are NO-GO. No Phase 1 starts. The results kept are:
- (A) the Lambda_min(X) curve: kernel-feasible heights give only about 0.51; 9/32 needs X/2 ~ 1.9e8;
- (B) a barrier: strip information adds nothing to Weil positivity without on-line lower bounds;
- (C) a ceiling: the sextic-sparsity architecture cannot get below theta = 5/6, i.e. Lambda >= 2/9.
Lambda <= 9/32 (PR #662, independently audited) stands as the team's formal output. conjecture1_proved = False.

## Addendum (2026-10-11): scenario C corrected (verdict unchanged)
An outside reading by session [owner]-23 (followups/defaveri_vs_row_family.md) found that ledger item 5
omitted an inherent row term.
- The cause: the probe rows are all m prime to S (paper.tex:3397-3412, 8106-8110), not sixth-power-free. Reducing a sextic
  sieve to them via m = m1 m2^6 adds Q^{1/6} N, giving excess N' - 5M'/6.
- Confirmation: the ledger author confirmed it, and the lead re-ran C/scripts/scenarioC_rowterm.py.
- Corrected scenario C (conjectural K+D sieve): sigma0 = 14/15 - ell/15 for ell in [1/2, 3/2].
  - That is 0.8667 at ell = 1 (not 0.85) and 0.85 at ell = 5/4.
  - The 5/6 floor is reached at ell = 3/2, about 7.5 times the verified prime length, with an extrapolated high side.
- Gate C: still NO-GO. The route rests on an open conjecture (expected false for arbitrary coefficients, per de Faveri-Dunn-Hoffstein
  Conj. 1.8), and the 5/6 floor still gives Lambda >= 2/9 > 0.22.

## Addendum 2 (2026-10-11): 13/15 is an idealisation; the proved-input optimum is Liu's B_new
Sources: the high-side sweep by session [owner]-23 (followups/highside_sweep_ell_1_6_to_1_5.md) and the
ledger author's Addendum 2 (C/loss_ledger.md, scripts/addendum2_highlaw.py; the lead re-ran it).
- For ell > 1/6 the binding high constraint is the balanced witness-count bin of Lemma 20.2 / Prop 19.2: x = 1/2,
  delta = 49/48 - sqrt(921)/48 = 0.38858, R_* = 2/3, and b drops out.
  - The law is sigma0 > 97/96 - sqrt(921)/96 + ell (65 - sqrt(921))/32 = 0.8747711 + 1.08288 (ell - 1/6).
  - It crosses the corrected low side 11/12 - ell/4 at ell = 0.166838, sigma0 = 0.87495707, with prime supply 0.222 > 7/37.
- This equals Liu (arXiv:2610.12234) B_new = (1507 - 2 sqrt 921)/1653 = 0.8749570698 to 8 digits. So Liu's result is exactly
  the proved-input optimum of OpenAI's architecture, and Lambda <= 0.2811856 is this route's limit.
- The ledger's 13/15 (floor bin only, delta0 -> 0, no witness bins) is an idealised bound, NOT a proved-input floor.
  - Superseded: section 0 "proved low-side lemmas, any high side: 13/15", item 6 "13/15 even with ideal counts", and item 7
    read as a floor.
  - Unchanged: scenarios A (0.87498) and D (0.8701), and the 5/6 architecture floor.
- Cross-check: the ledger's tables agree with the paper's full (20.4)-(20.11) system to within 1.1e-4.
- Gate C: NO-GO, reinforced.
