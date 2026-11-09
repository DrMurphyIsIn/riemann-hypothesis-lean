# Review: CMP-1 GRH group (CONDITIONAL), cmp1/reduction/rcs_grh.py (e10bc67f), 2026-10-25, night

*AI review by bb, NOT an operator read-back.* bb read the file to EOF, reran it, and wrote independent code (mpmath at 60
digits; it shares no code with the lead's Arb script). The files, in [auditor's tree]/review_cn1/cmp1/ with copies in
cmp1/bb/:

| file | md5 |
|---|---|
| bb_rerun_rcs_grh_e10bc67f.out | `63cce4bb` |
| bb_grh_check.py | `85dd4a30` |
| bb_grh_check.out | `4a848d47` |

## Verdict

- **PASS.** "h = 1 and d > 4 ⇒ d ≤ 199" is REPRODUCED-independent, CONDITIONAL.
- **The hypothesis actually used is much weaker than GRH (H1).** The label should say so, and the row then belongs to the
  σ0 family of A and B.
- **The constant has a closed form, and is classical (H2).**
- **Two low notes (H3, H4).**

## What bb checked

**The logic is right.** Two facts do the work:
- if L(σ, χ) ≥ 0, then ζ_K(σ) = ζ(σ)L(σ, χ) ≤ 0, since ζ < 0 on (0, 1);
- for σ ∈ (½, 1), C > 0 and ζ(2σ − 1) < 0, so M increases in d, while B decreases. The B bound's hypotheses (ν ∈ [0, ½],
  1 − 2σ < 0, nˢ ≤ 2ⁿ⁻¹) hold at σ = ½ + 1/800.

So M(σ, D) − B(σ, D) > 0 excludes every d ≥ D. M has the same shape for both principal forms, (1, 1, (d+1)/4) and
(1, 0, d/4), since a = 1. Only the Bessel term depends on b, and it is bounded in absolute value.

**The rerun** gives exactly the lead's values:
- σ = ½ + 1/800, d_M = 199.122429575;
- at D = 200: M = 0.0022019213 and B ≤ 3.817·10⁻²⁰.

**bb's mpmath:**
- **The point values.** M(200) = 0.0022019213 and B(200) = 3.817·10⁻²⁰ are the same. M(199) = −0.000308, so at this
  σ, 200 is the exact edge.
- **The table.** d_M(0.55) = 201.81, and d_M(7/8) = 653.9876348, which is row A's value.
- **The shape of d_M.** It is increasing on σ = ½ + k/2000 for k = 1, …, 999. That is sampled, not proved; see H4.
- **The limit, in closed form.** With ε = σ − ½, log(−Cζ(2σ−1)/ζ(2σ)) = ε(4 log 2 + 2 log 2π − 2γ) + O(ε²). Hence:
  - d_M(σ) → **64π²e^{−2γ} = (8πe^{−γ})² = 199.12077003757**;
  - against which bb's d_M is 199.120770038 at ε = 10⁻⁸, 199.120770039 at 10⁻⁶ and 199.120780659 at 10⁻⁴. These agree
    with the lead's 199.12077 / 199.12078.
- **The bound is optimal for this method.** The infimum, 199.1208, is above 199. So no σ excludes d = 199, and d ≤ 199
  is the best integer this route gives.

**The finish.** For d > 163, genus theory gives d prime ≡ 3 (mod 8). Since 2 and 3 must be inert (p < d/4), d ≡ 19
(mod 24). This is Pratt 698460, which cites Silberman; thread alt-text line 129.
- The only d ≡ 19 (mod 24) in (163, 199] is 187 = 11 × 17, which is composite. So there is no tenth discriminant under
  the hypothesis.
- The attributions check out at source:
  - twinheterodox 698514 gives "q ≤ 200", the Stopple p. 868 statement and the 187 finish (alt-text :358–362);
  - Stopple 698534 asks "verify that the constant 200 suffices" (:452);
  - twinheterodox 698578 answers "d/a² ≥ 200 works" (:460).

## H1 (medium, the label): the certificate needs far less than GRH

**What the certificate uses.** It is made at the one point σ0 = ½ + 1/800, and needs only L(σ0, χ_{−d}) ≥ 0. That
follows from: **L(s, χ_{−d}) has no real zero in (½ + 1/800, 1)**, by continuity and L(1, χ) > 0, as in rcs_edge step
(1). The docstring's "ζ_K(σ) < 0 for EVERY σ in (½, 1)" is more than is needed.

**The fix:**
- Label the row "CONDITIONAL: no real zero of L(s, χ_{−d}) in (½ + 1/800, 1), implied by GRH for χ_{−d}". The general
  form is "no real zero in (σ0, 1) ⇒ d < d_M(σ0)".
- Place it in the σ0 family. Rows A and B use the same reduction, rcs_edge, on the same kind of input: a real segment
  (σ0, 1) free of zeros. Their half-planes are only used on that segment.
- So one curve, d_M(σ0), gives all three rows:
  - 653.99 at 7/8 (A);
  - 1151.66 at 11/12 (B);
  - 199.12 as σ0 → ½⁺ (GRH).
- COMPARISON.md should show that curve. It is the cleanest way to show how D0 depends on σ0 alone.

## H2 (low, credit): the constant is classical

**The closed form.** In the form √d/2 > 4πe^{−γ} = 7.0555080, the bound is the statement that the Epstein zeta function
of a form with k = √d/(2a) > 7.0556 has a real zero in (½, 1).
- bb RECALLS this as Chowla–Selberg's constant (S. Chowla and A. Selberg, "On Epstein's zeta-function", J. reine angew.
  Math. 227 (1967), 86–110; announced in PNAS 1949). It is presumably what Stopple's p. 868 "d/a² > 200" restates.
- bb has not read either source. **The memo must read Stopple p. 868, and CS 1967 if it can be obtained, before
  crediting.**

**How to record the row:**
- **The result:** REPRODUCED-independent, of a classical theorem. Credit twinheterodox 698514/698578, Stopple 698534 and
  Pratt 698460 for the thread's use of it.
- **Our addition:** the closed form 64π²e^{−2γ}, the Arb certificate, and the weaker hypothesis (H1). The memo should
  give the ε-expansion above, which shows where the limit comes from.

## Low notes

- **H3.** The message says it is "also certified at ε = 10⁻⁶", but that is not in rcs_grh.py. Either add it to the file
  with its output, or drop the claim. It is not needed: 1/800 already certifies D = 200.
- **H4.** "d_M decreases toward ½" is sampled on a grid, not proved. It bears only on optimality, never on soundness:
  the bound is certified at one σ. The closed-form limit already shows that 199 cannot be improved by this method. Say
  "sampled".
