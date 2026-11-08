# WALL-9 / P: pointwise sharpness. Is θ_pw > θ_ms real for the integer-weight constructions, or a Perron artefact?

2026-10-15. Follow-up track P of WALL-9 (PLAN.md "Follow-up tracks", item P). All AI work.
**conjecture1_proved = False. Nothing here is progress on RH.** Every statement is about fake objects (BDR-deletion(α),
PP(γ₁), TW) or about the Perron method; none constrains a zero of ζ.

**Labels.** PROVED, PROVED (sketch), ARB (python-flint ball arithmetic via Telperion's conventions; not kernel), COMPUTED,
CITED-READ, CITED-SECOND (a source's statement as quoted in another source
that I read), CITED-ABS (abstract only, arXiv abs page or API, 2026-10-15), FROM MEMORY, HEURISTIC, CONDITIONAL (on
named hypotheses). Every result also carries its **scope**:
- DET: deterministic;
- A.S.: almost surely in the Broucke–Vindas (BV) selection;
- REAL: one computed realisation (seed).

**Inputs read.**
- wall9/PLAN.md; CORE.md version 2026-10-15.6 (md5 bde38ded88bab6640d84d3c1b9892d92);
- wall5/D1/frontier.md §0, §A, §D.1–D.4, §E; wall5/gates/gate0.md:93–98;
- wall8/B/divisor_positivity.md §5.3 and its footnote; wall8/T/pp_check.md §§0–2, 7–9; wall8/gates/gate0.md;
- wall7/R/rigidity.md §7;
- bb's scope notes [auditor's tree]/review_wall9/CHECKLIST_followups.md P-1..P-8 and bb's review REVIEW_P.md (§1–§5 of
  revision 1; §6 of revisions 2–3, the version with md5 41ca0c43dcc4c323f40b89bc5fbbd24f);
- read in full: BDR = arXiv 2309.01567 §1 and §5 (pp. 1–4, 17–23, with Lemma 5.1 and Remarks 5.2–5.3);
- read: BDV = arXiv 2004.11501 pp. 1–3; MOT = Mossinghoff–Oliveira e Silva–Trudgian, arXiv 1912.04972v2 pp. 1–3.

Local copies and md5s are in §9. Nothing outside wall9/P/ was written; no git, no Lean.

**Revision history.**
- Revision 0: md5 d56400b2…, copy `out/pointwise_pre_rev1.md`.
- Revision 1: bb's P-1..P-8; md5 a0536475…, copy `out/pointwise_pre_rev2.md`.
- Revision 2 applies bb's REVIEW_P binding items 1–5 and its nits (md5 b6b9a9bb…):
  1. Prop P2 is withdrawn, since its hypothesis (MOM) was false as stated, and both (MOM) windows are withdrawn.
  2. The boundary is now the exact (5 − √17)/2 ≈ 0.4385, rounded up.
  3. KT-P1 step 1 is restricted to real zeros in ((1+θ)/2, min(2θ, 4/5)).
  4. "Exactly what Perron can give" is restricted to contours on Re s ≥ σ* + δ. The reason the random objects resist moving
     the contour left is now given, with an exact BV variance computation. C1⁺ is dropped: it is contradicted by the
     variance scaling (COMPUTED to t = 6400; HEURISTIC beyond), as §2.3 now words it.
  5. §0 now states each object exponent with its conditions.
  - Nits: the squarefree chain is corrected from MOT (Montgomery–Vaughan's RH bound is x^{1/3+ε}; revision 1's 9/28,
    8/25, 17/54 are withdrawn); BDR blocks now 15–25 as D1; the CORE second-sentence edit; DMV for θ ≥ 3/5; what is new
    versus frontier; the frontier §D.4 l.486 hand-off; the Durkan–Pearce-Crump label; the KT-P1 tolerance.
  - **Telperion amendment (lead's request).** Pre-amendment copy `out/pointwise_pre_rev2tel.md`, md5 b6b9a9bb….
    - The closed-form numbers the arguments use as inputs (the calibration edge, the BDR branch-point cofactor signs,
      PP's ζ values) are ARB enclosures (`out/p_arb.py`). Plain decimals of rational expressions, such as §1.2's 0.573
      and 0.439, are not.
    - My first draft of `p_arb.py` asserted 0.4384472 < θ*, and the script raised on it. That refusal is not recorded in
      `p_arb.txt`, which records the certified negation θ* < 0.4384472 (θ* = 0.43844718…). bb's "0.4384472" was an
      upward rounding, not a lower bound.
    - A box claim, "no zeros in [29/40, 1] × [−100, 100]", was run through telperion.fakes_library.calibrate(recertify=True)
      (§6, `out/p_ktp1_calibrate.*`). It is not KT-P1's clause; see §6.
    - Kernel candidates are drafted in §8 (not built).
- Revision 3 (md5 13cfa9a1…, copy `out/pointwise_pre_rev4.md`): the f656b332 → 13cfa9a1 edit changed only §0 2(a)'s
  sentence on a ≥ ½ − σ* (the lower side on F). The copy of f656b332 is `out/pointwise_pre_rev3.md`.
- Revision 4 (md5 b198f767…) applies REVIEW_P §6 (md5 41ca0c43…):
  - binding items R1–R9:
    - R1: Perron does not reproduce Landau for ζ_K;
    - R2: the DMV label;
    - R3: what (5.5)/C1 give;
    - R4: the QRH(η) label in §3.3;
    - R5: the t^{1−2σ/α} law is HEURISTIC;
    - R6: the calibrate run tested a box claim, not KT-P1;
    - R7, R8: the M_A and M_C labels;
    - R9: Arb balls quoted exactly.
  - all §6.3 nits.
  - Nothing else changed.
- **Revision 5 (this file)** (pre-edit copy `out/pointwise_pre_rev5.md` = b198f767…) applies REVIEW_P §7 (md5 98575a33…).
  - S1 (§6, M_B reading), S2 (§6, M_A reading: FF has EP and integer data but fails (F)), S3 (§6a, TW poles accumulate
    at Re s = σ₁).
  - The lead's listed nits: exact A2 upper ends; "rounded" PP values; C1⁺ history wording; "σ₀ < ½" for ζ_K; M_B's gate
    label; the N8 provenance note; the calibrate script's docstring (docstring only).
  - Nothing else changed.

## 0. The short version (one screen)

1. **Definitions (§1.0).** E(x) := N_P(x) − Ax.
   - θ_ms = inf{θ : ∫_X^{2X}|E|² ≪ X^{1+2θ+ε}}; θ_pw = inf{θ : E ≪ x^{θ+ε}}. Then θ_ms ≤ θ_pw (PROVED, DET).
   - Landau/Mellin: θ_ms ≥ Re of every singularity of ζ_P other than s = 1 (PROVED, DET).
2. **Answer: undecided.** "Perron artefact" (θ_pw < 1/(3 − 2σ*)) is NOT established for BDR-deletion, PP or TW, even
   conditionally. Nothing shows the Perron value is attained either. What is established:
   - (a) **The conditional Perron lemma (PROVED, elementary; §2.1).** Suppose ζ_P = ζ·F is holomorphic on Re s > σ* except
     s = 1, and the first-moment exponent of ζF on Re s = σ* + δ is a. Then Perron with the contour on Re s ≥ σ* + δ gives
     θ_pw ≤ (σ* + a)/(1 + a).
     - For ζ, ∫_T^{2T}|ζ(σ+it)|dt ≍ T^{3/2−σ} for 0 < σ < ½ (PROVED, standard; inputs (V1) and Titchmarsh §4.11, FROM
       MEMORY). With the upper side of this (a = ½ − σ*), the object exponents 1/(3 − 2σ*) hold as follows:
       - BDR: 1/(3 − α), CONDITIONAL on QRH(1 − α/2) for ζ only and BDR (5.5); A.S.
       - PP: 2/5, CONDITIONAL on C1 and C2, where F is t^{o(1)} only in L⁴ mean (Hölder (2,4,4)), not pointwise; A.S.
       - TW: 1/(5 − 2β₀ − 2η), CONDITIONAL on QRH(η) for ζ; DET.
     - Separately, the method cannot do better on such contours, i.e. a ≥ ½ − σ* whatever is assumed about |ζ|,
       provided also ∫_T^{2T}|F|^{−2} ≪ T^{1+ε}, the lower side on F (§2.1, "Sharpness").
       - BDR: this lower side holds under the standing hypotheses.
       - PP: it needs L⁴ (or pointwise) control of 1/ζ on Re w = ¾ + δ, for example QRH(¾), together with C1.
   - (b) **Moving the contour left of σ* (§2.3).** That needs a Hankel loop round the isolated rightmost singularities
     plus growth control of F left of σ*.
     - For BDR's deterministic skeleton this works: under RH it gives 1/(4 − 2α) < 1/(3 − α) (PROVED (sketch),
       CONDITIONAL on RH, DET; §3.3). So RH does move the exponent for that skeleton.
     - For the random objects, BDR (5.5) and C1 give no control left of σ*. For BDR-deletion, Var W₁(σ+it) =
       t^{1−2σ/α+o(1)} there (HEURISTIC: the cell-randomisation heuristic, which also carries a (log t)^{−2σ/α} factor).
       COMPUTED: exact BV-law variances at α = 0.75 for seven t in [100, 6400], with slopes 0.543 / 0.275 / 0.165 at
       σ = 0.15 / 0.25 / 0.30, 10–18 % below 1 − 2σ/α (`out/p_bvvar.txt`). For PP the analogue is HEURISTIC and not
       computed. No gain is in sight by this route.
   - (c) **Smoothed counts sit at θ_ms** (PROVED (sketch), on the same conditions as θ_ms ≤ σ*). The open question lives
     only in the sharp cutoff.
   - (d) **No strictly smaller bound in this memo.** Revision 1's Prop P2 is withdrawn: its moment hypothesis was false as
     stated (bb's counterexample c = δ_p). §3.3 keeps a HEURISTIC accounting, plus one deterministic bound on the mean part
     that is CONDITIONAL on QRH(η) for ζ.
   - (e) **Calibration (§6a).** Perron's value is beaten on the deterministic objects where the truth is known:
     - ⌊x⌋ (PROVED);
     - squarefree numbers under RH: Perron 2/5 against Montgomery–Vaughan's x^{1/3+ε} and Liu's x^{11/35+ε}, both
       CITED-SECOND via MOT;
     - the quadratic ζ_K: absolute-value Perron gives 1/2 at every contour σ₀ < ½ (degree 2; PROVED, elementary, given
       the same standard inputs as for ζ), against
       Landau's x^{1/3} (CITED-SECOND via BDR Rem. 5.3(3)).
     - BDV attain a vertical-growth-driven N-bound by design (Ω±, CITED-READ). So the question is genuine.
3. **Lower bounds (§1).** Nothing above θ_ms by a power.
   - BDR-deletion: ζ_{P'} has a real (s − α/2)^{1/2} branch point, so θ_ms ≥ α/2 and E = Ω(x^{α/2}(log x)^{−3/2}).
     PROVED (sketch), A.S., with no hypothesis on ζ.
   - PP: E = Ω(x^{1/4}(log x)^{−1/2}), PROVED (sketch), A.S.
   - Mean square plus monotonicity alone gives θ_pw ≤ (1 + 2θ_ms)/3, sharp for general monotone N (PROVED, DET).
4. **Literature (§3).**
   - BDR prove M_S ≪ x^{α/2+ε}, by Perron with no ζ factor.
   - BDR prove N_{P'} = x/ζ_S(1) + O(x^{2α/(α+2)+ε}), by the hyperbola method.
   - BDR Rem. 5.3(2) leaves room for "more advanced technology" (all CITED-READ).
   - Random multiplicative function results (Harper; Caich; the unrefereed preprint of Durkan–Pearce-Crump; all
     CITED-ABS) assume i.i.d. unimodular prime values. The BV selection does not have them, so none is applied.
5. **Numerics (§4; COMPUTED, REAL, consistency only).** Consistent with any θ_pw in [1/4, 2/5] (PP) and
   [α/2, 1/(3 − α)] (BDR). Not evidence for θ_pw = θ_ms.
6. **CORE (v6; §5).**
   - (a) "0.437" lies below the exact edge (5 − √17)/2 = 0.43844718… of the pointwise calibration (ARB:
     0.4384471 < θ* < 0.4384472). Write the exact value, or "≈ 0.4385" rounded up.
   - (b) **PROVED (sketch), CONDITIONAL on BDR's standing inputs** (QRH(1 − α/2) for ζ only; BDR (5.5) A.S.).
     A mechanism whose proof uses (F) only through the Dirichlet series also runs on mean-square (F). BDR-deletion then
     calibrates it for θ ∈ (1/3, 3/5), and DMV calibrates θ > 1/2 (CITED-SECOND via BDV p. 1), so its core is
     θ ≤ 1/3.
   - (c) The only CONDITIONAL window stated: if θ_pw(BDR) = α/2 (OPEN), the pointwise window is θ ∈ (1/3, 2/5). The
     (MOM) windows 0.420 and 0.382 of revision 1 are withdrawn.
7. **KT-P1 (§6).** A mechanism using (F) at θ must declare whether it uses Mellin-side or x-space information. If it is
   Mellin-side and forbids a real zero in ((1+θ)/2, min(2θ, 4/5)), it is refuted by BDR-deletion in mean square
   (CONDITIONAL on QRH(1 − α/2) for ζ only and BDR (5.5); A.S.).
   - Telperion's calibrate() tested only a box claim of a different form, and on the present registry KT-P1's clause
     cannot be tested (§6).

---

## 1. Definitions and lower bounds on θ_pw

**1.0 Definitions (P-1).** For a Beurling system with N_P(x) = Ax + E(x):
- θ_ms := inf{θ : ∫_X^{2X}|E|²dx ≪_ε X^{1+2θ+ε} ∀ε > 0};
- θ_pw := inf{θ : E(x) ≪_ε x^{θ+ε}}. BDR's β in (1.2) is θ_pw (BDR p. 2, footnote 2: "β = lim sup log|N_P(x) − ax|/log x").
- σ* := the abscissa right of which Ê(s) = ζ_P(s)/s − A/(s − 1) is holomorphic with the growth bounds used below.

Facts:
- (i) θ_ms ≤ θ_pw (PROVED, DET).
- (ii) Landau/Mellin: Ê is holomorphic on Re s > θ_ms. So θ_ms ≥ Re s₀ for every singularity s₀ ≠ 1 of ζ_P (PROVED, DET;
  B §5.3 footnote (c)).
- (iii) Plancherel: θ_ms ≤ σ if ∫|Ê(σ'+it)|²dt is bounded for σ' ≥ σ + δ (frontier §A.1).

Scope of the objects: TW is DET. BDR-deletion and PP are BV constructions, so their statements are A.S. when proved for
almost every selection and REAL when computed for one seed.

**1.1 (PROVED, DET).** θ_pw ≥ θ_ms.

**1.2 Mean square plus monotonicity (PROVED, DET, any N with a(n) ≥ 0).**
- If E(x₀) = V > 0, then E ≥ V/2 on [x₀, x₀ + V/(2A)]; symmetrically for E(x₀) = −V.
- So V³/(8A) ≤ ∫_X^{3X}|E|², which gives **θ_pw ≤ (1 + 2θ_ms)/3**.

Sparse spikes of height V and width V/A show this is sharp for general monotone N. Any better bound must use analytic or
arithmetic structure. Perron's 1/(3 − 2σ*) ≤ (1 + 2σ*)/3 always, since (1 + 2θ)(3 − 2θ) − 3 = 4θ(1 − θ). At α = 0.72 the
bridge gives 0.573 and Perron 0.439.

**1.3 BDR-deletion: a real branch point at s = α/2 (PROVED (sketch), A.S., no hypothesis on ζ).**
- *Model (P-4; CITED-READ, BDR p. 18).* "One considers independent random variables P_j" with P(P_j ≤ x) = F(x) − j + 1
  for j − 1 < F(x) < j, and "the counting function of the sequence p_j is at most 1 apart from F". BV Thm 1.2 as restated
  by BDR p. 3 gives |π_P − F| ≤ 2. So the cells are independent, one prime is chosen per cell, and the prime indicators
  are not independent Bernoullis. Here dE ≡ 0 (BDR Rem. 5.2; D1 §D.4).
- *Double hits (CITED-READ, BDR pp. 21–22).*
  - P(D_j = 1) ≤ q_j^{2α−2}/4. The even and odd subsequences are independent. E(B) ≪ q_J^{3α−2}/log q_J.
  - BDR conclude π_D ≪ x^{α/2} A.S. (Hoeffding, α < 4/5).
  - **Addition (PROVED (sketch), A.S.):** Markov plus Borel–Cantelli along dyadic J, with B monotone, give
    **π_D(x) ≪ x^{max(0,3α−2)+ε}**, sharper than Rem. 5.2's x^{α/2} for α < 4/5.
- *Decomposition near α/2.* log ζ_{P'} = log ζ − Σ_k k^{−1}Σ_{p∈supp S}p^{−ks}.
  - k = 1: the mean part equals −log ζ(s+1−α) plus a term holomorphic on Re s > α − ½. The fluctuation ∫u^{−s}d(π_S − F)
    is holomorphic on Re s > 0 (bounded partial sums). The double-hit sum is holomorphic on Re s > 3α − 2.
  - k = 2: the mean part −½Σ_p p^{α−1−2s} equals −½ log ζ(2s+1−α) plus a term holomorphic on Re s > α/2 − ¼. The
    fluctuation is holomorphic on Re s > max(0, (3α−2)/2).
  - k ≥ 3: absolutely convergent on Re s > α/3.
- Hence, A.S., **ζ_{P'}(s) = (2s − α)^{1/2}G(s) near α/2**, with G holomorphic and
  G(α/2) = ζ(α/2)ζ(1 − α/2)^{−1}·(nonzero exponentials)·lim((2s−α)ζ(2s+1−α))^{−1/2} ≠ 0.
  - **ARB** (`out/p_arb.txt` A2): ζ(σ) < 0 on all of σ ∈ [1/4, 2/5] (the range of α/2) and on σ ∈ [3/5, 3/4] (the range
    of 1 − α/2), for α ∈ [1/2, 4/5], by 64 balls each. The largest upper ends (quoted exactly from `p_arb.txt` l.15–16) are
    [−0.77767902898334271318946803175364834715 ± 1.45e−39] and [−1.9108556211567296286880923705808754676 ± 3.28e−38].
  - At α = 0.75 (quoted exactly from `p_arb.txt`): ζ(0.375) ∈ [−1.07008792593645936819516389734 ± 3.20e−30] and
    ζ(0.625) ∈ [−2.11741828216738148131423212320 ± 2.99e−30].
  - The exponential factors are realisation-dependent. They are nonzero as exponentials of finite numbers, but their
    values are not certifiable (A.S. objects).
- *θ_ms ≥ α/2 (PROVED (sketch), A.S., unconditional)* by 1.0(ii). With frontier §D.4's upper bound, **θ_ms(BDR) = α/2,
  CONDITIONAL on QRH(1 − α/2) for ζ and BDR (5.5).**
- *Pointwise Ω (PROVED (sketch), A.S.).* If |E| ≤ εx^{α/2}(log x)^{−3/2} for x ≥ x₀, then
  |Ê''(σ)| ≤ C + εΓ(3/2)(σ − α/2)^{−3/2}. This contradicts Ê''(σ) ~ −(√2/4)(G(α/2)/(α/2))(σ − α/2)^{−3/2}. So
  **E = Ω(x^{α/2}(log x)^{−3/2})**.
- *Hand-off to frontier §D.4 l.486.* "Π_S − π_S … converge absolutely for Re s > α/4" should read α/2, since the k = 2 sum
  over S carries the branch point (T §7 made the same correction).
- *Reading.* The singularity exists because c_p ∈ {0, −1} gives c_p² = |c_p| (Prop D(int)'s step 6), so Prop D(int)'s
  floor is attained by a singularity.

**1.4 PP(γ₁) (PROVED (sketch), A.S.).** The (s − s₀)^{−1/2} singularities at s₀ = ¼ ± iγ₁/2 with c ≠ 0 are PROVED A.S.
(T §7; B rev. 5 footnote, which also gives θ_ms ≥ 1/4 A.S.).
- T's four deterministic cofactor values (a one-off mpmath evaluation, no script) are now ARB (`out/p_arb.txt` A3). γ₁
  comes from acb.zeta_zero(1), with γ₁ ∈ [14.134725141734693790457251983562470271 ± 2.99e−37] (exact quote). Each modulus is
  certified > 1/10. Values below are ≈ (rounded to 13 decimals; rounding differs from truncation for three components, −0.6511975965223,
  0.2840046272223 and 0.0923923171302); the exact balls are in `p_arb.txt` lines 24–30:
  - ζ(¼ + iγ₁/2) ≈ 1.0314221249980 + 0.4525564282203i;
  - ζ(1 + 2iγ₁) ≈ 1.8367353534028 − 0.6511975965223i;
  - ζ(¾ − iγ₁/2) ≈ 1.0371583675874 − 0.3476571825626i;
  - ζ(¾ + 3iγ₁/2) ≈ 0.2840046272223 + 0.0923923171302i.
  - All radii in `p_arb.txt` are below 1e−29; T's 3-digit values are confirmed. The argument of 1.3 with Ê itself in place of Ê'' gives
**E = Ω(x^{1/4}(log x)^{−1/2})**.

**1.5 TW (DET).** θ_ms = β₀ − 1 + η_true, Ω for γ₀ outside a countable set (frontier §A.1). Nothing above θ_ms.

**1.6 Ω above θ_ms elsewhere: none by a power.**
- Divisor and circle problems: log powers only. Soundararajan math/0302010; Lamzouri 2605.21476 (both CITED-ABS).
- Random multiplicative functions: (log log x)^{1/4+o(1)} (§3.1).
- Squarefree numbers: Ω(x^{1/4}) unconditionally (Evelyn–Linfoot 1931, CITED-SECOND via MOT p. 2: "established the
  unconditional lower bound that R_k(x) = Ω(x^{1/2k})").

## 2. Upper bounds: where 1/(3 − β) comes from, and what each hypothesis does

**2.1 The conditional Perron lemma (PROVED, elementary).** Assume:
- a(n) ≪ n^ε;
- Ê holomorphic on Re s > σ*;
- ∫_U^{2U}|ζF(σ+it)|dt ≪ U^{1+a+ε} on σ = σ* + δ.

Truncated Perron with the contour on Re s = σ gives a vertical part ≪ x^σT^{a+ε}, horizontals likewise (T chosen as in
frontier §A.2), and truncation ≪ x^{1+ε}/T. Hence

  **θ_pw ≤ (σ* + a)/(1 + a).**

Only the upper side of the first moment is used.
- *ζ on 0 < σ < ½ (PROVED, standard).* |ζ(σ+it)| = |χ||ζ(1−σ+it)| with |χ| ≍ t^{1/2−σ}, and
  ∫_T^{2T}ζ(c+it)dt = T + O(T^{1−c+ε}) for c ∈ (½, 1). So ∫_T^{2T}|ζ(σ+it)|dt ≍ T^{3/2−σ}.
  - Inputs: (V1) and the approximate formula (Titchmarsh §4.11, FROM MEMORY).
  - With F of growth t^{o(1)} pointwise, or in mean square, or with the upper side obtained via Hölder (2,4,4) as for PP,
    a = ½ − σ*, giving 1/(3 − 2σ*). A first-moment bound on F alone is not enough for the upper side.
- *Per object:*
  - BDR: 1/(3 − α), CONDITIONAL on QRH(1 − α/2) for ζ only and BDR (5.5); A.S.
  - PP: 2/5, CONDITIONAL on C1, C2; F is t^{o(1)} only in mean, via Hölder (2,4,4) with (M2), (M4); A.S.
  - TW: 1/(5 − 2β₀ − 2η), CONDITIONAL on QRH(η); DET.
  - These are frontier §A.2, §D.4 and B §5.3.
- *Sharpness on such contours (PROVED, given the stated mean value).*
  - Hölder gives ∫|ζ| ≤ (∫|ζF|)^{1/2}(∫|ζ|²)^{1/4}(∫|F|^{−2})^{1/4}. With ∫|F|^{−2} ≪ T^{1+ε}, it follows that
    ∫_T^{2T}|ζF| ≫ T^{3/2−σ−ε}. So no bound on |ζ| improves a on Re s ≥ σ* + δ.
  - BDR: ∫|F|^{−2} ≪ T^{1+ε} holds under the standing hypotheses, since F^{−1} = ζ(s+1−α)/H with H^{±1} ≪ t^ε (BDR p. 20)
    and Re(s+1−α) > ½.
  - PP: F^{−1} contains two shifted 1/ζ factors and e^{−R}, so it needs L⁴ (or pointwise) control of 1/ζ on
    Re w = ¾ + δ, for example QRH(¾), together with C1.
- *No ζ factor (a = 0)* gives θ ≤ σ* + ε with T = x. **This is how BDR prove M_S ≪ x^{α/2+ε}** (CITED-READ, BDR p. 20:
  "both ζ_S(s) and 1/ζ_S(s) are ≪_ε |t|^ε on each half-plane Re s ≥ α/2 + ε … delivers that N_S(x) = ax^α +
  O_ε(x^{α/2+ε})", then "M_S(x) ≪_ε x^{α/2+ε}"). BDR use RH for ζ^{±1}; QRH(1 − α/2) suffices on the half-plane needed.

**2.2 Smoothed counts (PROVED (sketch)).** For φ ∈ C_c^∞(0, ∞), Σ a(n)φ(n/x) = AΦ(1)x + O(x^{σ*+ε}).
- Scope: DET for TW under QRH(η); A.S. for BDR/PP under the θ_ms-upper-bound hypotheses.
- The open question is the sharp cutoff. Unsmoothing at width xh is the same balance as Perron (frontier §A.2).

**2.3 What each input does (P-3).** "Contour on Re s ≥ σ* + δ" means the Perron route of 2.1. "Contour left of σ*" means a
Hankel loop round the isolated rightmost singularities plus Perron further left.

| input | status | contour on Re s ≥ σ* + δ | contour left of σ* |
|---|---|---|---|
| (i) Lindelöf (LH) for ζ | CONDITIONAL | no change (PROVED: (V2) already gives the FE size; LH would replace (M4) for PP) | does not supply growth control of the random factor |
| (ii) RH for ζ | CONDITIONAL | TW: σ* = β₀ − ½, giving 1/(4 − 2β₀). BDR, PP: no change on this contour | DET skeleton D_α of BDR: **moves** to 1/(4 − 2α) (§3.3, PROVED (sketch), CONDITIONAL on RH). Full random BDR/PP: RH gives no control of the random factor left of σ* (reason below) |
| (iii) BDR (5.5) / C1 (selection discrepancy) | CITED-READ (BDR) / CONDITIONAL (C1 for PP) | bounds only the random cofactor (e^{−R}, resp. e^{R}) by t^{o(1)} on Re s ≥ σ* + δ. F itself is t^{o(1)} there for BDR only with QRH(1 − α/2) as well, and for PP only in L⁴ mean with C2 (pointwise would need μ(¾) = 0) | gives nothing left of σ* |

**Why the random objects resist the Hankel route (BDR-deletion; the law is HEURISTIC, the variances are COMPUTED).**
- The BV cells are independent, so Var W₁(σ+it) = Σ_j Var(P_j^{−s}). W₁ is the k = 1 fluctuation sum, i.e. the log of the
  k = 1 factor.
- *Law (HEURISTIC).* Cells up to about t are randomised in phase. That gives Var W₁ ≍ Σ_{j≲t} q_j^{−2σ}. With
  q_j ≈ (j log j)^{1/α}, this is t^{1−2σ/α}(log t)^{−2σ/α}, i.e. **Var W₁ = t^{1−2σ/α+o(1)}** for σ < α/2. bb reports that
  Σ_{j≤t} q_j^{−2σ} over the actual cells has slopes 0.53 / 0.25 / 0.15 (REVIEW_P §6.1 R5), close to the data.
- *COMPUTED* (`out/p_bvvar.py`, exact variances under the BV law, primes ≤ 10⁸, α = 0.75, seven t in [100, 6400]):
  - slopes **0.543, 0.275, 0.165** at σ = 0.15, 0.25, 0.30, 10–18 % below 1 − 2σ/α = 0.600, 0.333, 0.200;
  - at σ = 0.45 > α/2 the slope is −0.011 (bounded);
  - bb's referee got 0.548/0.294/0.196 on a different t-range.
- So e^{−W₁} is presumably not polynomially bounded left of α/2 (HEURISTIC). For PP the analogue is HEURISTIC and was not
  computed.
- **The named condition C1⁺ of revision 1, Δ(x, t) ≪ (log x)^C(1+|t|)^ε, is dropped.** It is contradicted by the variance
  scaling Var Δ(x, t) ≈ c·t (COMPUTED to t = 6400; HEURISTIC beyond). At x = 10⁸ the data cannot contradict it for C ≥ 3/2,
  since Var Δ ≤ 4817 < (log 10⁸)³ = 6251. Var Δ(10⁸, t)/t = 0.80, 0.79, 0.78, 0.78, 0.77, 0.76, 0.75 for t = 100…6400
  (COMPUTED; bb's referee ≈ 0.8t).

**2.4 What would remove the loss.**
- N(x) − Ax = −Σ_d b(d)ψ(x/d) + (a = 0 terms).
- Perron with absolute values is the trivial bound on the truncated Voronoi-type expansion Σ_d b(d)Σ_{h≤Td/x}e(hx/d)/h.
- Square-root cancellation there would give θ_ms. That is a HEURISTIC prediction, which settles nothing (P-2).
- The deterministic part of b needs exponential sums, the "more advanced technology" of BDR Rem. 5.3(2). The random part
  would need a moment theory for the BV chaos (§3.3). I know of none, but made no literature search for one.

## 3. The random part and the literature (P-4, P-5)

**3.1 Random multiplicative functions (CITED-ABS).** Model: f(p) i.i.d. uniform on the unit circle with f completely
multiplicative (Steinhaus), or f(p) i.i.d. ±1 with f supported on squarefree n (Rademacher). These definitions are FROM
MEMORY; the abstracts name the models without defining them.
- Harper, arXiv 2012.15809: "there almost surely exist arbitrarily large values of x for which |∑_{n ≤ x} f(n)| ≥ √x (log
  log x)^{1/4+o(1)}".
- Caich, arXiv 2304.00943: "≪ √x (log₂ x)^{3/4+ε}" almost surely.
- Durkan–Pearce-Crump, arXiv 2607.29429, an **unrefereed arXiv preprint** (v1 31 Jul 2026, v2 1 Oct 2026; CITED-ABS):
  its abstract claims "almost surely |∑_{n≤x}f(n)|≪_{ε,f}√x(log log x)^{1/4+ε}".
- Wintner 1944: x^{1/2+ε} (FROM MEMORY).

**3.2 Model check: the hypotheses fail for BV.**
- (a) The prime values are {0, 1}-valued, with cells independent and primes within a cell exclusive, and
  |Δ(x, 0)| ≤ 1 deterministically. They are not i.i.d. unimodular.
- (b) N's series carries ζ(s). In the a = 0 part (M_S, Σh) BDR's Perron already gives θ_ms.
- So no cited theorem applies to N_{P'} or N_{P_m}. Salem–Zygmund and Kahane-type bounds are not applied.

**3.3 BDR's skeleton (kept) and the withdrawn Prop P2.**
- *Skeleton decomposition (PROVED (sketch), A.S.).* ζ_{P'} = D_α(s)·W(s) with D_α := ζ(s)ζ(s+1−α)^{−1}ζ(2s+1−α)^{−1/2}.
  W is holomorphic on Re s > max(α/3, α − ½, 3α − 2) and ≪ t^ε on Re s ≥ α/2 + δ (BDR (5.5), CITED-READ, p. 20; for
  α ∈ [2/3, 4/5) via Rem. 5.2).
- *Skeleton count (PROVED (sketch), DET, CONDITIONAL on QRH(η) for ζ, σ₁ := η + α − 1 ≤ α/2).* A Hankel loop round the
  branch point at α/2, plus Perron on Re s = σ₁ + δ, gives
  E_α(y) = c_α y^{α/2}(log y)^{−3/2}(1 + o(1)) + O(y^{θ_d+ε}), θ_d = 1/(3 − 2σ₁). Under RH, θ_d = 1/(4 − 2α). This is
  the example in 2.3(ii).
  - The Hankel term is always swamped by the remainder, since θ_d > α/2 for every admissible η ≥ ½.
- *The mean part of w (PROVED (sketch), DET given the law, CONDITIONAL on QRH(η) for ζ, since it uses the skeleton
  count).* E w(n) does not vanish: E w(p²) ≈ ½p^{α−1}, and E w(pp′) = −π_pπ_{p′} for two primes in one cell, with
  π_p := P(p ∈ S). These coefficients are absolutely summable against n^{−σ} for σ > α/2. So Σ_n E w(n)E_α(x/n) is
  ≪ x^{max(θ_d, α/2)+ε}.
- **Prop P2 is WITHDRAWN.**
  - Revision 1's hypothesis (MOM) was E|Σc_n w̃(n)|^{2q} ≪ x^ε(Σ v(n)|c_n|²)^q. It is false as stated. bb's counterexample
    (PROVED, elementary): for c = δ_p, the left side is ≈ π := P(p ∈ S) ≈ p^{α−1}, while the right side is ≈ x^ε π^q.
    Sparse Bernoulli variables are not hypercontractive.
  - So P2's bound and the windows built on it (revision 1's 0.420 under QRH(0.6) and 0.382 under RH) are withdrawn.
- *What a corrected hypothesis would have to contain (HEURISTIC accounting, no claim).*
  - A Rosenthal or chaos form keeps the spike terms: E|Σc_n w̃(n)|^{2q} ≪ x^ε[(Σ v|c|²)^q + Σ v|c|^{2q} + (mixed
    higher-chaos terms)].
  - For c_n = E_α(x/n) the first-chaos spike term is Σ_n v(n)(x/n)^{2qθ_d} ≪ x^{2qθ_d}, which would not change the
    exponent. The mixed terms are not controlled here.
  - The mean part is handled above, CONDITIONALLY. A valid moment theorem for the fluctuation would therefore point to
    max(α/2, θ_d). That is not α/2, and not even a conditional result here.
- *PP.* The skeleton ζ(s)ζ(s+½∓iγ₁)ζ(2s+½∓iγ₁)^{1/2} (T §7) has its rightmost singularities on Re s = ¼. On contours
  Re s ≥ ¼ + δ its Perron value is again 2/5.
  - Under RH the Hankel argument would apparently move the skeleton's value, as for D_α (HEURISTIC, not worked out).
  - For the full PP the Hankel route needs growth of the C1-controlled factor left of ¼, as in 2.3.

**3.4 Pointwise statements actually proved for BDR's and related random Beurling systems (P-5; CITED-READ unless marked).**
- BDR, p. 20 (BDR's dE-version, α < 2/3; Rem. 5.2 extends to α < 4/5): M_S(x) ≪ x^{α/2+ε}, N_S(x) = ax^α + O(x^{α/2+ε}),
  and Σ_{nl≤x, l∈N_S}μ_S(l) = x/ζ_S(1) + O(x^{2α/(α+2)+ε}). The last is N_{P'} by Lemma 5.1, the hyperbola method. D1's
  Perron 1/(3 − α) beats it.
- BDR Thm 1.3 (p. 4): "Assume RH. Then there exists a [1/2, β]-system for each 0 ≤ β < 1/2 and an [α, β]-system for
  1/2 < α < 2/3 and 2α/(α + 2) ≤ β < 1/2." There θ_pw = β is pinned by a planted real singularity at s = β above the
  method's loss (p. 21: "not better … as that would entail that … ζ_{α,β}(s) … is analytic at s = β"). So BDR achieve
  θ_pw = θ_ms by dominating the loss, not by removing it.
- BDR Rem. 5.3(2) (p. 22): "We do not exclude the possibility that certain error terms in the calculation of N_{α,β}(x) can
  be improved with more advanced technology than Dirichlet's hyperbola method."
- BV, Thm 1.2 as restated by BDR p. 3 (CITED-SECOND): |π_P − F| ≤ 2 and the exponential-sum discrepancy (1.3) ≪ √x + ….
  BV 2102.08478 itself was read at abstract level only.
- BDV, Thm 1.1 (p. 2): "π(x) = Li(x) + O(√x)" and "N(x) = ρx + Ω±(x exp(−c√(log x log log x)))" for any c > 2√2. This
  attains Hilberdink–Lapidus's N(x) = ρx + O(x exp(−c√(log x log log x))) (their Thm 1.2, CITED-SECOND via BDV p. 2).
  - That upper bound is driven by vertical growth; BDV's construction is "inspired by a classical example of H. Bohr for
    optimality of the convexity bound".
  - This is the "RH with large oscillation of N" phenomenon: a prime side with RH quality does not control N pointwise.
  - It shows a vertical-growth-driven bound can be attained by design. Our objects' growth is ζ's own FE growth, which
    for ζ itself is not attained (⌊x⌋).

## 4. Numerics (COMPUTED, REAL; consistency only, P-6)

**Setup.**
- `out/p_sup.py` (md5 18cb3a64f92bbbbcaff0974ec1d91445) → `out/p_sup.txt` (md5 6b4ace653c8a70fa82703ba181134aed). It reads
  T's and D1's outputs read-only, with BLAS pinned.
- sup_k = sup|N − Ax| on [2^k, 2^{k+1}) at x = 2^{k+1}. Residual slope b of log(sup_k/g(x_k)) against log x; pooled means
  a common slope with seed intercepts; se reflects scatter only. Log power λ: a pooled fit of
  log(sup_k/x^θ) = c_j + λ log log x.
- T's data reach 4·10⁹, so the last complete block is [2^30, 2^31).
- Revision 1's numerics files (p_sup.py md5 3f19cbb6a03c39626349e6b28e46a229, p_sup.txt md5
  108d1899981f7d39e6a26936999ed682) were overwritten in revision 2. Their numbers survive in the text of
  `out/pointwise_pre_rev2.md` §4.
- All se values below are OLS standard errors and reflect scatter only.

**PP(γ₁), X = 4·10⁹, 3 seeds, blocks 15–30.** Raw sup slopes 0.241 / 0.237 / 0.227. λ against x^{1/4}: **−0.24 (se 0.06)**.

| envelope | residual slope s1 / s2 / s3 | pooled (se) | last3/first3 |
|---|---|---|---|
| x^{1/4} | −0.009 / −0.013 / −0.023 | −0.015 (0.004) | 0.90 |
| x^{1/4}(log x)^{−1/2} | +0.023 / +0.018 / +0.009 | +0.016 (0.004) | 1.20 |
| x^{1/4}√(log log x) | −0.020 / −0.025 / −0.034 | −0.026 (0.004) | 0.81 |
| x^{1/4}√(log x) | −0.040 / −0.045 / −0.054 | −0.046 (0.004) | 0.68 |
| x^{2/5} | −0.159 / −0.163 / −0.173 | −0.165 (0.004) | 0.23 |

Controls at 10⁹:
- NONORD is a positive control: a genuine pole on Re s = ½. It shows the envelope fits do detect an x^{1/2} term: +0.064
  and +0.068 against x^{2/5}.
- RPH, with random phases and no coherent singularity, gives −0.051 and −0.004 against x^{1/4}.

**BDR-deletion, X = 10⁹, blocks 15–25** (26–28 excluded as in D1: `bdr_deletion_d1.py`, top = K − 3). Pooled residual
slopes, and λ against x^{α/2}:

| run set | x^{α/2} | x^{α/2}(log x)^{−1/2} | x^{1/(4−2α)} | x^{1/(3−α)} | λ (se) |
|---|---|---|---|---|---|
| DEL α = 0.60 (2) | −0.066 | −0.031 | −0.123 | −0.182 | −0.94 (0.13) |
| DEL α = 0.75 (4) | −0.043 | −0.009 | −0.068 | −0.113 | −0.61 (0.13) |
| DEL α = 0.78 (3) | −0.058 | −0.024 | −0.078 | −0.119 | −0.84 (0.09) |
| CTRL α = 0.75 (2) | −0.056 | −0.021 | −0.081 | −0.125 | −0.80 (0.11) |

**Reading.**
- Over the ranges reached, the sups grow more slowly than x^{2/5} (PP) and x^{1/(3−α)} (BDR).
- The residual against x^{α/2}/√log x is negative in all four BDR run sets, with fitted log powers −0.6 to −0.9.
- This describes finite-range growth of these realisations. It is **consistent with any θ_pw in [1/4, 2/5] (PP; T's
  statement, pp_check §2) and in [α/2, 1/(3 − α)] (BDR)**. A term at the larger exponent with a small constant or late
  onset is not excluded, and the data are not evidence for θ_pw = θ_ms.
- DEL and CTRL are indistinguishable (KT37(iii); KT-P1 step 3).

## 5. Consequence for the core (CORE.md v2026-10-15.6, md5 bde38ded88bab6640d84d3c1b9892d92; not edited)

CORE v6 reads "integer multiplicities with pointwise (F) at θ ≤ 0.437 (in particular θ = 0)" (l.9) and "the θ ≤ 0.437
clause contains the ideal systems of the quadratic ζ_K at θ_K = 1/3" (l.31–32).

**5.1 The number (PROVED, arithmetic, on the standing BDR inputs).**
- BDR(α) calibrates pointwise θ ∈ [1/(3 − α), 2α − 1) for α ∈ (α*, 4/5), with α* = (7 − √17)/4 ≈ 0.7192236. At α* both
  ends equal θ* = (5 − √17)/2 = 0.43844718….
  - **ARB** (`out/p_arb.txt` A1): 0.7192235 < α* < 0.7192236; 0.4384471 < θ* < 0.4384472;
    |1/(3 − α*) − θ*| < 10⁻³⁰; and 0.437 < θ*, 0.438 < θ*, θ* < 0.4385.
  - So the pointwise-calibrated set is θ > θ*, open at θ*. Both "0.437" and "0.438" leave an uncovered sliver, while 0.4385
    (and bb's 0.4384472) are valid upward roundings.
- Source of "0.437": WALL-5 gate0.md:95–98, bb's wording, from frontier §D.4 l.517 "(0.4384, 0.4545]".
- The slice (0.437, (5 − √17)/2] is neither calibrated nor in CORE's core. Write "θ ≤ (5 − √17)/2 ≈ 0.4385", rounded up.
  Revision 1's "0.438" rounded the wrong way, as bb notes; bb also records that "0.437" was bb's own mis-rounding.

**5.2 Mellin-side mechanisms (PROVED (sketch), CONDITIONAL on BDR's standing inputs: QRH(1 − α/2) for ζ only, where
QRH(0.6) suffices for α ≤ 0.8; BDR (5.5), A.S.).**
- *Transfer lemma (PROVED, DET).* Suppose ∫_X^{2X}|E|² ≪ X^{1+2θ+ε}. Plancherel bounds ∫|Ê(σ+it)|²dt for σ ≥ θ + δ/2.
  Cauchy's estimate on discs of radius δ/2 then gives |Ê| ≪_δ 1 on Re s ≥ θ + δ. So mean-square (F) delivers everything
  a mechanism can draw from (F) through the Dirichlet series: continuation, polynomial or L² growth, the divisor of ζ_P/ζ,
  explicit formulae, Prop D, D-arith, smoothed sums.
- *Calibration.* BDR-deletion(α) satisfies mean-square (F) at any θ > α/2 and has a real zero at α. It has a zero beyond
  (1+θ)/2 for some admissible α iff θ ∈ (1/3, 3/5), with α ∈ ((1+θ)/2, min(2θ, 4/5)). For θ ≥ 3/5 (indeed θ > 1/2) the
  integer-multiplicity calibration is DMV's. DMV calibrates θ > 1/2 (CITED-SECOND via BDV p. 1, `refs/BDV.txt` l.24–33):
  N(x) = ρx + O(x^θ) for any 1/2 < θ < 1, with primes realising the de la Vallée Poussin error term, so zeros approach
  Re s = 1. Frontier §A.3 l.146's CITED-READ label belongs to Broucke's Thm 6.3, which does not calibrate; its zeros sit
  on (1+θ)/2 (frontier §B.4). **So the uncalibrated core for Mellin-side mechanisms is θ ≤ 1/3**, Prop D(int)'s floor.
- *New versus frontier.* The mean-square window α ∈ (2/3, 4/5) is already in frontier §0 l.40, §D.2 l.441 and §D.4 l.511.
  New here: (1) the transfer lemma from mean-square (F), (2) the extension of the calibrated range to 3/5 through 2α − 1,
  (3) the Mellin/x-space split of KT-P1.

**5.3 Pointwise (x-space) mechanisms: windows (P-7).**

| status | BDR pointwise bound | beyond-line α-window | core boundary |
|---|---|---|---|
| PROVED (sketch), A.S.; CONDITIONAL on QRH(0.6) for ζ and BDR (5.5) (the standing calibration) | 1/(3 − α) | ((7 − √17)/4, 4/5) | θ ≤ (5 − √17)/2 ≈ 0.4385 |
| CONDITIONAL on "θ_pw(BDR(α)) = α/2" (OPEN; no proof, no heuristic weight claimed) | α/2 | (2/3, 4/5) | θ ≤ 1/3 |

The brief's "(0.36, 0.40)" corresponds to the second row's θ ∈ (1/3, 2/5). With θ_pw = α/2 the beyond-line condition is
α > 2/3, not α > α* ≈ 0.71922. Revision 1's (MOM) rows are withdrawn (§3.3).

**5.4 Proposed wording for the lead** (the lead's decision).
- First sentence of the core:

  > Under QRH(0.6) assumed for ζ only (…), the mechanisms not yet calibrated by any fake are those using integer
  > multiplicities with (F) at θ ≤ 1/3 if (F) enters only through the Dirichlet series (continuation and growth of ζ_P,
  > which mean-square (F) already gives; KT-P1), or with pointwise (x-space) (F) at θ ≤ (5 − √17)/2 ≈ 0.4385 (in
  > particular θ = 0), or lying beyond Prop D's controlled-ratio class, or using a Γ-type functional equation not covered
  > by KT30 / Theorem A.

- Consequential edit of CORE l.31–32:

  > Over ℕ-support both θ-clauses contain the ideal systems of the quadratic ζ_K (each at Landau's θ = 1/3, which gives
  > pointwise and hence mean-square (F) at 1/3), so the ℕ-form of D-arith is Siegel-hard; …

  Landau's x^{1−2/(n+1)} is CITED-SECOND via BDR Rem. 5.3(3). The sentence does not rest on θ_ms(ζ_K) = 1/4, which is
  FROM MEMORY.

## 6. Provisional kill test KT-P1 (number at closure)

*Statement.* A mechanism M using "(F) at θ" for an integer-multiplicity system must declare which form it uses:
- **(Mellin)**: continuation and growth of ζ_P on Re s > θ, the divisor of ζ_P/ζ, explicit formulae, Prop D or D-arith,
  or smoothed sums;
- **(x-space)**: sharp-cutoff values N_P(x), as in a sieve, a Gelfond–Schnirelman-type integrality step, or a count at a
  fixed x.

*Protocol.*
1. (Mellin): run M with mean-square (F) at θ (§5.2 transfer lemma). If M forbids a real zero of ζ_P at some
   β ∈ ((1+θ)/2, min(2θ, 4/5)), with θ ∈ (1/3, 3/5), it is refuted by BDR-deletion(α = β). The conditions are QRH(1 − α/2)
   for ζ only and BDR (5.5), A.S. The failing clause to name is "no support / FE" (KT37). Exclusions outside that interval
   are not tested by KT-P1 (for example Landau-type zero-free regions).
2. (x-space), θ ∈ (1/3, (5 − √17)/2]: M must state whether its argument survives with θ replaced by the mean-square
   exponent. If yes, apply step 1. If no, record "pointwise-only, uncalibrated"; it waits on θ_pw(BDR) (OPEN).
3. Numeric check (REAL): on D1's 10⁹ BDR sieves at α = 0.75, a detector built from sup|E| must not separate DEL from CTRL.
   Tolerance: |pooled DEL − pooled CTRL residual slope against x^{α/2}| ≤ 2 combined standard errors. Observed
   −0.043 (0.009) against −0.056 (0.008): difference 0.012 ≤ 0.024 (`out/p_sup.txt`).

*Kills no theorem*, within the restriction of step 1.

**Telperion negative-control run of a BOX claim. This is not a test of KT-P1's clause.**
- Script and rows: `out/p_ktp1_calibrate.py` (now md5 63b81294a533fe90fb981d493d5e1656; only its docstring changed in
  revision 5, and the rows were produced by the identical logic at md5 e72d328b528a826ba1e6780ad2f159e9), `out/p_ktp1_calibrate.json`
  (md5 5006b730789711d912a45fc72a48316c), `.log` (md5 0aa0b0050dca8f3f3419a5c6d9b5c37f).
- Call: calibrate(…, recertify=True) at prec 128, imported read-only from telperion/src.
- Provenance per REVIEW_P §6.3:
  - the checkout was [Arda checkout] at 2e897286c (branch wall3/telperion-certs);
  - recertify uses arb_fakes.rigorous_winding, the fixed segment-enclosure routine;
  - the pole exclusions ran at 96 bits, not 128;
  - bb's referee reproduced the JSON on 2941bd528, which also has the outward _ein_taylor tail bound N8 needs.
- The registry is EP5, EPQ2, DH, TW_raw, TW_fix, ZP, ZP5, SH, SYM, FF, H, N8. **BDR-deletion and PP(γ₁) are NOT in it.**
  They are random BV constructions with almost-sure existence and no certified evaluator. PP does not calibrate this
  clause anyway, since its singularities sit at Re s = ¼, so only BDR-deletion is missing.
- calibrate() judges only claims "no off-line zeros in the closed box". The claim run was the BOX claim "no zeros in
  Re s ∈ [29/40, 1], Im s ∈ [−100, 100]", with 29/40 = (1+θ)/2 at θ = 9/20.
- KT-P1 step 1, as restricted, forbids a REAL zero in ((1+θ)/2, min(2θ, 4/5)) = (0.725, 0.8). That is a different form.
  - Every contradicting reference zero below is non-real, and all but ZP5's (≈ 0.7990 + 3.9040i; zero box [0.79898, 0.79902] × [3.90395, 3.90398]) have Re s > 4/5.
  - M_B ("EP = has ∧ integer_coefficients = has ∧ F_theta ∈ {has, partial} ⇒ no zeros in the box", KT-P1's class) had no
    member.
  - **So nothing about KT-P1 was tested, and on this registry it cannot be.**

| mechanism | claims on entries with | contradicted (zero box re-certified, 1 zero, winding 1) | declined |
|---|---|---|---|
| M_A: "integer coefficients alone ⇒ no zeros in the box" ((F) not gated) | integer_coefficients = has | EP5, EPQ2, ZP5, FF, H | the other 7 |
| M_B: "EP = has ∧ integer_coefficients = has ∧ F_theta ∈ {has, partial} ⇒ no zeros in the box" (the strict KT-P1 class) | EP = has, integer_coefficients = has, F_theta ∈ {has, partial} | none | all 12 |
| M_C: "registry field F_theta ∈ {has, partial} ⇒ no zeros in the box" (θ unchecked; an x-space field) | F_theta ∈ {has, partial} | TW_raw, TW_fix, ZP, N8 (TW pole exclusions re-certified at 96 bits: 0, 0; N8's verdict is outward-rigorous only as reproduced on checkout 2941bd528, since the shipped 2e897286c run lacks the outward _ein_taylor tail bound) | the other 8 |

- **Reading.**
  - M_A gates only on integer coefficients. F_theta is "not recorded" for all five contradicting entries, and none of
    them is an integer-multiplicity Beurling system with (F) at θ = 9/20: EP5, EPQ2 have no EP; ZP5, H have negative
    coefficients; FF has EP and integer data but fails (F) for θ < 1. So "integer coefficients alone" dies without BDR. The multiplicities-plus-(F) form is untested here.
  - M_C gates only on the F_theta field. TW_raw (positivity lacks) and ZP (EP partial, positivity lacks) are outside
    KT33's class. TW_fix's (F) holds only under RH (CONDITIONAL), and N8's (F) is HEURISTIC at registry status. So the
    contradictions are consistent with KT33 only with these conditions. They are not a test of KT33's class.
  - **M_B, gated on EP = has ∧ integer_coefficients = has ∧ F_theta ∈ {has, partial} (the class KT-P1 is about), has no
    registry member.** In the registry
    its only calibrator for this clause, BDR-deletion, is missing (PP does not calibrate it; see above).
- Registering BDR-deletion would need an evaluator for a single realisation. A truncated Euler product over a seeded
  selection is not a certified continuation to Re s < 1, so that is the researcher's call, not done here.
- A.S. objects remain calibrators by proof (§1.3, frontier §D.4), not by ARB.

## 6a. Calibration on TW and the deterministic zoo (P-8)

| argument | run on | required (known) behaviour | outcome |
|---|---|---|---|
| Perron lemma 2.1 | ζ (N = ⌊x⌋, DET) | E = O(1) | Perron at σ₀ gives 1/(3 − 2σ₀), and only σ₀ → −∞ recovers 0. Perron's value is not intrinsic. Consistent |
| Perron lemma 2.1 | squarefree ζ(s)/ζ(2s) under RH (DET) | Perron 1/(3 − 2·¼) = 2/5 (PROVED, elementary, CONDITIONAL on RH); MV 1981 x^{1/3+ε}; Liu 2016 (J. Number Theory 159 (2016) 202–222) x^{11/35+ε} (both CITED-SECOND via MOT p. 2) | beaten; the lemma claims no more |
| Perron lemma 2.1 | quadratic ζ_K (DET) | Landau x^{1/3} (CITED-SECOND via BDR Rem. 5.3(3)) | **beaten**. Degree 2: |χ_K| ≍ t^{1−2σ₀}, a = 1 − 2σ₀, so (σ₀ + a)/(1 + a) = 1/2 for every σ₀ < ½. Perron gives 1/2 at every contour (PROVED, elementary); Landau's 1/3 needs the FE factor's oscillation |
| Perron lemma 2.1 | TW (DET) | frontier §A.2 | reproduced |
| Hankel + Perron (2.3(ii), §3.3) | BDR skeleton D_α (DET) | must not beat the skeleton's θ_ms = α/2 | gives max(α/2, θ_d), with θ_d > α/2 for η ≥ ½. Consistent |
| Hankel + Perron | TW | TW's rightmost singularities are infinitely many poles accumulating at Re s = σ₁ (on it under RH for ζ, CONDITIONAL); no branch cut | no loop applies; same as 2.1 |
| smoothed 2.2 | TW; ζ | θ_ms exactly; x∫φ + O(x^{−K}) | consistent |
| branch-point 1.3 | quadratic ζ_K | must not fire (ζ_K entire apart from s = 1) | the k = 2 term ½ log ζ(2s) is compensated by the k = 1 sum Σχ(p)p^{−s}; the hypothesis "k = 1 part holomorphic" fails. Passes |
| branch-point 1.3 | TW | no extra singularity | k = 2 terms absolutely convergent for Re s > β₀ − ½. Passes |
| Ω 1.3–1.4 | TW | Ω at Re σ₁ | Landau/Mellin gives Ω(x^{σ₁−ε}). Consistent |
| KT-P1 | N8 / ζ_A | real weights already calibrated at θ = 0 | not applicable (integer multiplicities only), as required |

Withdrawn row: Prop P2 (§3.3).

## 7. What is not established

- Any θ_pw for BDR, PP or TW strictly below the Perron value, even conditionally (P2 withdrawn). Also no Ω showing the
  Perron value attained. The main answer is "undecided".
- A moment theory for the BV chaos; a squarefree-type bound for BDR's skeleton; growth control of the random factor left
  of σ*.
- FROM MEMORY: Wintner 1944; the Steinhaus/Rademacher definitions; θ_ms(ζ_K) = 1/4; Titchmarsh §4.11.
- Revision 1's 9/28, 8/25 and 17/54 for squarefree numbers are withdrawn. MOT p. 2 gives Montgomery–Vaughan's RH bound as
  x^{1/(k+1)+ε}, i.e. x^{1/3+ε} at k = 2. MOT's 17/74 is Baker–Powell's θ₃ (k = 3); MOT p. 2 does not give 17/54 for
  k = 2. bb has recorded this correction in REVIEW_P (version 41ca0c43).
- The t^{1−2σ/α} law is HEURISTIC; only the variances at seven t are COMPUTED (§2.3).
- KT-P1's clause was not tested by Telperion; only a box claim was (§6).
- Durkan–Pearce-Crump is an unrefereed preprint (CITED-ABS). BV 2102.08478 was read only via BDR (CITED-SECOND).
- §4 is REAL finite-range consistency evidence for specific seeds.
- Nothing here constrains any zero of ζ or of any L-function. conjecture1_proved = False.

## 8. Kernel candidates (DRAFT, not built; Lean-like statements; registry entries are the researcher's job)

Facts the memo uses, stated so that a Mathlib proof is plausible: K1–K5 are real arithmetic, and K6–K7 are analytic.
Nothing below was compiled, and the tactic hints are suggestions only.

The lemmas K1 and K3 are pure arithmetic. The calibrations they feed are CONDITIONAL on QRH(1 − α/2) for ζ and BDR (5.5),
so a registry entry for K1/K3 must not record the calibration itself as formalised.

```lean
-- K1 (memo 5.1, KT-P1 step 2): the pointwise calibration edge.  Hint: 0 < 3 - α; reduce to 2α² - 7α + 4 < 0;
-- nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 17 by norm_num), Real.sqrt_nonneg 17].
theorem P_edge (α : ℝ) (h₁ : (7 - Real.sqrt 17) / 4 < α) (h₂ : α < 4 / 5) :
    1 / (3 - α) < 2 * α - 1

-- K2 (memo 5.1): the rounding statements Arb certified (ARB in out/p_arb.txt A1).
-- Hint: 4.1231 < √17 < 4.1232 via Real.lt_sqrt / Real.sqrt_lt' and norm_num.
theorem P_theta_star_bounds :
    (0.438 : ℝ) < (5 - Real.sqrt 17) / 2 ∧ (5 - Real.sqrt 17) / 2 < 0.4385

theorem P_edge_identity : 1 / (3 - (7 - Real.sqrt 17) / 4) = (5 - Real.sqrt 17) / 2   -- field_simp; nlinarith [Real.sq_sqrt]

-- K3 (memo 5.2, KT-P1 step 1): the mean-square calibration window is non-empty exactly on (1/3, 3/5).
theorem P_ms_window (θ : ℝ) : ((1 + θ) / 2 < min (2 * θ) (4 / 5)) ↔ (1 / 3 < θ ∧ θ < 3 / 5)   -- cases min; constructor; linarith

-- K4 (memo 1.2): Perron never loses to the soft bridge.
theorem P_bridge_vs_perron (σ : ℝ) (h₀ : 0 ≤ σ) (h₁ : σ ≤ 1) :
    1 / (3 - 2 * σ) ≤ (1 + 2 * σ) / 3                                                   -- rw [div_le_div_iff₀]; nlinarith

-- K5 (memo 2.1): the Perron balance algebra with a = 1/2 - σ.
theorem P_perron_balance (σ : ℝ) (h : σ < 1 / 2) :
    (σ + (1 / 2 - σ)) / (1 + (1 / 2 - σ)) = 1 / (3 - 2 * σ)                            -- field_simp; ring

-- K6 (memo 1.3, the Ω step's integral): for 0 ≤ a < σ,
--   ∫ x in Ioi 1, x ^ (a - σ - 1) * Real.log x ^ (1/2 : ℝ) = Real.Gamma (3/2) * (σ - a) ^ (-(3/2 : ℝ)).
-- Substitute x = exp u; then the Gamma integral ∫₀^∞ u^(s-1) e^(-r u) du = Γ(s)/r^s.  The Mathlib lemma name for the
-- latter is FROM MEMORY (Real.integral_rpow_mul_exp_neg_mul_Ioi or similar).
theorem P_omega_integral (a σ : ℝ) (ha : 0 ≤ a) (h : a < σ) :
    ∫ x in Set.Ioi (1:ℝ), x ^ (a - σ - 1) * (Real.log x) ^ ((1:ℝ)/2)
      = Real.Gamma (3/2) * (σ - a) ^ (-(3/2 : ℝ))

-- K7 (memo 1.2, the soft bridge, measure-theoretic; harder): N monotone, A > 0, E x = N x - A * x, V > 0, E x₀ = V
-- ⇒ V ^ 3 / (8 * A) ≤ ∫ x in Set.Icc x₀ (x₀ + V / (2 * A)), (E x) ^ 2.
```

Not candidates: the BDR and PP statements, which are almost sure and rest on cited analytic inputs; the Perron lemma,
which needs contour integration of ζ; and anything about the realisations.

## 9. Files (all under wall9/P/)

- `pointwise.md` (revision 5).
- `out/pointwise_pre_rev1.md` (revision 0, md5 d56400b23a1a68b8a56bcd83ff6e5e4f).
- `out/pointwise_pre_rev2.md` (revision 1, md5 a0536475707e531234dcd0288008ddd4).
- `out/p_sup.py` (md5 18cb3a64f92bbbbcaff0974ec1d91445), `out/p_sup.txt` (md5 6b4ace653c8a70fa82703ba181134aed): dyadic
  sup envelopes. Revision 2 refit BDR on blocks 15–25 and added λ fits and the KT-P1 tolerance. The PP numbers are unchanged.
- `out/p_bvvar.py` (md5 e8f365394ccb330c629c9670c444bb13), `out/p_bvvar.txt` (md5 61c9596692227fae2a0a91594b279512): exact
  BV-law variances.
- `out/p_arb.py` (md5 fccbff615097c4ea847092b2cf4dcc7b), `out/p_arb.txt` (md5 554f36c5dd496c8c545cd0b8da33a495): ARB
  enclosures, using Telperion's tightest_ball and refusing on any undecided inequality.
- `out/p_ktp1_calibrate.py` (md5 63b81294a533fe90fb981d493d5e1656; revision 5 changed only the docstring, which now carries
  §6's labels; the logic is identical to md5 e72d328b528a826ba1e6780ad2f159e9, which produced the rows), `out/p_ktp1_calibrate.json`
  (md5 5006b730789711d912a45fc72a48316c), `out/p_ktp1_calibrate.log` (md5 0aa0b0050dca8f3f3419a5c6d9b5c37f): the
  calibrate() box-claim run.
- `out/pointwise_pre_rev2tel.md` (revision 2 before the Telperion amendment, md5 b6b9a9bb1f7f0e3cce075567b4710699).
- `out/pointwise_pre_rev3.md` (the Telperion-amended revision 2, md5 f656b3322c8c6d962a5899ce24932da4).
- `out/pointwise_pre_rev4.md` (revision 3, md5 13cfa9a14f5f5a79b3ec8c5f63d5b9c1).
- `out/pointwise_pre_rev5.md` (revision 4, md5 b198f767e7595ce3053f6791e48668f2).
- `out/refs/`:
  - BDR_2309.01567.pdf (md5 6144cfafda42981dc7e87cfa416227ce), BDR.txt (8e315c424ef5d6f38d1f83772bfbeaf1);
  - BDV_2004.11501.pdf (0ec47314436da761d890493406fe10b7), BDV.txt (b91eab2826e77146c75cbc9cce1393ef);
  - MOT_1912.04972v2.pdf (4f8df55c634d785428bfb5820726d61a), MOT_p1-3.txt (f484c49d1e3f02b316d0d809878da6f5).
