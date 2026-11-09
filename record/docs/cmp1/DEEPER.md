# CMP-1 deeper: where each family stops, and what CMP-2 would need (lead, 2026-10-25; for bb)

KT-CMP1 v1 is IN FORCE (the user's approval, 2026-10-25). The user confirmed the CMP-2 target (2026-10-25): the strongest unconditional
Heegner-free bound with a kernel check. This memo works out where the current methods stop.

## 1. The sigma0 family is one curve, with a hard floor (CERTIFIED; rcs_curve.py 62502740, rcs_grh.py bfcf5805)

One reduction (Chowla-Selberg on the principal form, rcs_edge.py's M and B) on a real-zero-free segment (sigma0, 1) gives
D0(sigma0) = d_M(sigma0).

| sigma0 needed | D0 obtained | what supplies sigma0 today |
|---|---|---|
| -> 1/2+ | 199.1208 = 64 pi^2 e^(-2 gamma) (bb H2) | GRH (conditional); only "no real zero in (1/2 + 1/800, 1)" is used |
| 0.52871 | 200 | none |
| 0.69655 | 250 | none |
| 0.75404 | 300 | none |
| 0.81337 | 400 | none |
| 0.84563 | 500 | none |
| **0.86101** | **570 (the current record)** | **none** |
| 0.86646 | 600 | none |
| 0.875 | 653.99 | OpenAI's 7/8 (unrefereed; Lean-formalised; inside our kernel-checked CN-1 closure) |
| 0.91668 | 1152 | OpenAI's 11/12 |

d_M is increasing on the SAMPLED grid (bb H4), which bears on optimality only.

Each value in the table was certified: d = D passes M - B > 0 at a sigma just below sigma_D.

- **Negative result (theorem-shaped).** Inside this family, beating 570 needs, uniformly for every real chi of conductor
  >= 570, no real zero in (0.86101, 1). No unconditional result supplies that: 7/8 stops at 0.875. The Siegel-zero theorems
  (Banks, Kimura) give 1 - beta >= c/log q, which is useless at q ~ 600 (Kimura chain_1: 1 - beta >= 9e-5). Classical explicit
  zero-free regions near 1 give 1 - beta >~ 0.1/log q, also useless.
- **Corollary (zero location).** A hypothetical tenth discriminant d in (199.12, 653.99) forces a real zero beta > sigma_d of
  L(s, chi_{-d}). For example, d = 570 forces beta > 0.861.

## 2. The current record, q < 570 (twinheterodox v6.1; artefacts pinned 44c7d6fc; CITED, not yet verified by us)

- **Mechanism.** Light machinery with no zero-free input:
  - an auxiliary inert prime (van Dijk) makes Green's derivative interpolation determinant nonzero;
  - Frobenius divisibility against complex size forces a smoothed noninert-prime sum T(X) to be large;
  - a positive kernel average against the quadratic norm Euler product (Poisson at real s > 1) gives the incompatible upper
    bound.
- **Inputs.** Rosser-Schoenfeld; v5 (q < 2000, "previously audited") disposes of q >= 2000.
- **Margins.** Five exact rational band certificates cover [570, 2000]. The tightest band is [570, 580]: lower 10.9754, upper
  10.9650, gap 0.0104, i.e. about 0.095%. For comparison, [580, 600] has gap 0.0219 and [1050, 2000] has 1.447.
- **Their own limit** (RESEARCH.md): "Moderate-degree kernel searches at 560 did not yield a positive gap in the tested family.
  That failure does not prove 560 impossible." They list as possible improvements a sharper joint estimate, new compatible
  valuation factors, a different positive kernel, or a genuinely different argument.
- **Audit status.** The README says "Independent mathematical audit pending" for v0.6.0; comment 698514 says "independently
  verified (by a second model)"; Larsson's blind GPT-Pro audit (698516/698595) was first UNRESOLVED, then a Stage C. Verifying it
  is CMP-1 group H'.

## 3. BMOR (Larsson's paper, l.70-77; CITED via Larsson, to be read at source)

Bennett-Martin-O'Bryant-Rechnitzer 2018, Proposition 1.10: L(1, chi) > 12/sqrt(q) for primitive quadratic chi with q > 6677.
That gives h > 12/pi > 3 for |D| > 6677, so D0 = 6677 for class number one (and for h <= 3). It does NOT beat 570. Its inputs
(FROM MEMORY, to check): explicit zero-free regions plus computed zeros for small moduli.

## 4. Candidate routes for CMP-2 (proposals only; nothing has been started)

1. **H-78: a hybrid of the determinant method and the 7/8 half-plane.**
   - v6's upper bound comes from the norm Euler product at real s > 1. With 7/8 there are no zeros of zeta_K for Re s > 7/8
     (zeta and L both), so -zeta_K'/zeta_K is analytic there apart from the pole at 1. The comparison might then run at
     smoothed s in (7/8, 1], where the split-prime side is weighted more heavily.
   - The two families use disjoint inputs, so their information could add.
   - Category: unconditional and Heegner-free, but "with QRH". Tao lists QRH as heavier machinery, so the table must show the
     category. The current best WITH 7/8 is 653 (ours/LemmaLab), so even a result between 570 and 653 would be a record in that
     category.
   - Kernel-check path: 7/8 is already in our CN-1 closure.
2. **K-570: a kernel-checked light-machinery bound.** Formalise a <= 570-type argument in our own code, crediting
   twinheterodox. Their repo has NO LICENCE, so we use the mathematics with credit and copy nothing.
   - This would make the best kernel-checked bound equal to the best posted one.
   - It is the prerequisite for "best, kernel-checked" by any light route.
   - Large: v6.1 is about 15 pages with five band certificates.
3. **P-v6: push v6 itself** (kernels, joint estimates, valuation factors). Its authors report diminishing returns, and the
   margin at 570 is only about 0.1%.

**Lead's recommendation.** After CMP-1's group H' verifies v6.1, scope H-78 first. It is the only route above with a new source
of information. K-570 is the kernel-check vehicle for whichever argument wins.

**Governance.** Proposals only. CMP-2 needs its own plan and kill test, bb's review and the user's approval. Nothing is posted.
