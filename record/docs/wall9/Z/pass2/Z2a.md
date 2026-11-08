# WALL-9 track Z2a: second audit pass on Zhang, arXiv:2211.02515v1, §7 after (7.8), §§8–9, §10, §11, Appendix A after (A.3)

Agent wall9-Z2a, 2026-10-15. conjecture1_proved = False. All the work is AI work. This is a static audit of someone
else's claim. It neither endorses nor refutes the paper (bb Z5), and it is not progress on RH. Nothing here is posted,
sent to the author or published (bb Z2-6).

Labels on claims: PROVED / COMPUTED / CITED-READ / FROM MEMORY / HEURISTIC / CONJECTURED (for intended targets of
broken references, bb Z2-4). Labels on the paper's steps: VERIFIED (re-derived or recomputed here, check shown),
PLAUSIBLE (standard, not re-derived, technique named), NOT VERIFIED (reason given).

Line numbers refer to `../out/zhang_2211.02515v1.txt` (pdftotext -layout, 6472 lines, md5 d80a0a5f…). Page numbers are
the paper's; they equal the PDF page numbers, checked on the rendered images. Every formula whose bars, signs or digits
matter was checked against a page image `out/pg-0NN.png`.

Base: the first-pass memo `../landau_siegel_audit.md` (md5 b3577c13…) and `../out/chain.md` (rows #0–#22). New chain
rows are #23–#39 in §5; Z2b holds #40 onward. Track Z2b (`Z2b.md`) covers §§12–18 and Appendix B.

**Lineage.** Revision 0, md5 8bd5af5abee6e985b3b450b8ec9143f6, pre-edit copy `out/Z2a_pre_bbscope.md`. Revision 1,
md5 5fdc27825b85d1e92c18f99d259b9fb0, pre-edit copy `out/Z2a_pre_c3.md`. Revision 2, md5
2daa8eddb597190a00aead127384dfdb, pre-edit copy `out/Z2a_pre_z2brev3.md`, made on the lead's request:
- §0 item 2: the combined reading with Z2b's c3, and a cross-reference to Z2b §A;
- §2.6: Z2b's refinement for U2j, one line.

This file is revision 3. It changes only the cross-references to Z2b, to match Z2b.md revision 3 (md5 eed86a6e…):
- the c12 label;
- the κ4 positivity check;
- the withdrawn τ4 estimate for (8.25)/(8.26).

Revision 1's changes:
- bb's binding scope notes Z2-1 to Z2-6 (`[auditor's tree]/review_wall9/CHECKLIST_followups.md`): coverage record §1.1;
  CONJECTURED targets and NOT VERIFIED steps under Z2-4 (§1.2, §3); quadrature error §2.2; outcome vocabulary §0.
- Z2b's finding that c3's inputs are displayed, and its recomputation. This corrects revision 0's statement that they
  are undisplayed.
- A new decisive computation (§2.7): no choice of ι closes the paper's route under the c12 of (8.21)–(8.22).
- Chain renumbered #23–#39 to fit Z2b's numbering.
- My `out/c12_variants.*` was overwritten by Z2b's file of the same name. It is recreated as `out/Z2a_c12_variants.*`.

## 0. Summary (one screen)

1. **Coverage (Z2-1, §1.1).**
   - Read line by line, all in scope: §7 after (7.8) (l.1889–2262, pp.36–42), §8 (l.2263–2788, pp.42–50), §9
     (l.2789–2896, pp.51–52), §10 (l.2897–3493, pp.53–62), §11 (l.3494–3705, pp.62–65), and Appendix A
     (l.5874–6171, pp.101–106), including the part before (A.3).
   - Read for context: §2, §5, §6 and §7 to (7.8).
   - Read at named places: §§15–16, for the definitions Appendix A needs.
   - Not read: §§3–4 (except g), §§12–14, §§17–18 (except (18.1)–(2.33)'s proof), Appendix B.
2. **Gap located at l.2781 → (8.24) l.2783 (proposed in the Z5/Z2-6 vocabulary; Z2b.md revision 3 no longer objects
   to this label and keeps "not located" within its own scope; the merge decides).** It is a line-level contradiction between the tabulated
   c12 = −0.45757 − 0.18179i (l.2781, p.50) and its own defining integrals (8.21)–(8.22) (l.2744–2758). Evidence:
   - **Recomputation.** The integrals give c12 = −0.4574716 − 0.2013834i (COMPUTED). The quadrature error is
     below 2.3·10⁻¹⁶ per b-integral (mpmath against scipy, Z2-5). Z2b's independent code agrees to 10⁻¹².
   - **Derivation.** The integrals are what the paper's own Lemmas 8.2 and 8.4 and (8.10) yield. Z2a and Z2b each
     re-derived (8.11) → (8.12) → (8.21)–(8.22).
   - **Calibration.** The same code reproduces c11, c22, c33 and c34 to all printed digits.
   - **Variants.** No reading of (8.21)–(8.22) reproduces the table: 216 combinations here, 243 by Z2b.
   - **Consequence.** With the derived c12, c1 = 7.050105, so "c1 < 6.9955" (8.24) is false, and the paper's
     derivation of (2.32) fails.
   - This is not a refutation of Theorem 1. The cause is unidentified. Z2b reports that the paper's ι are
     near-optimal only for the tabulated c12, which suggests the author computed c12 by a route not printed.
   - **Combined reading with Z2b's c3** (Z2b.md §A, CITED-READ; Z2b.md revision 2, md5 dd5a422c…). Every input of c3
     is displayed: Lemma 15.1 at l.4980–5005, l.5783–5787, (17.4) at l.5601, and §12 at l.4115–4124. Z2b recomputes
     Re c3 = −6.9909255 at 30 digits; two quadratures agree to 10⁻³⁰. With the c12 of the printed formulas
     (8.21)–(8.22) and the recomputed c3, (2.32) fails for every ι: the minimum of c1 + c2 + 2Re c3 over all ι is
     0.0249 > 0.001. With the tabulated c12 it holds: 0.00069, with 3.08·10⁻⁴ to spare. Which of l.2744–2758 and
     l.2781 is in error is not settled. This is a located discrepancy, decisive for (2.32), not a refutation.
   - It should be replicated independently by the auditor.
3. **No choice of ι rescues the paper's route under the derived c12 (COMPUTED, §2.7; new in revision 1).**
   - **Exact K.** The constant of (2.33) is K = 2546.848, computed from Lemmas 10.1–10.2. The paper's "major
     contribution" is 2546.48, and its crude bound 2801.
   - **The test.** (2.18) + Cauchy + Prop 2.6 give a contradiction iff |Ξ1*|² > Q·K, where Q = c1 + c2 + 2Re c3 and
     Ξ1*/(a𝒫) = d′ + d (§10).
   - **Derived c12: no.** The supremum of |Ξ1*|²/Q over all coefficient vectors (u0, ι2, ι3, ι4) ≠ 0 is 1037.3
     (1055.7 with Lemma 15.1's displayed e″). Both are below K = 2546.8, so the route fails for every ι.
   - **Tabulated c12: yes.** The supremum is 51 526 ≫ K, and the paper's ι give 40 625.
   - **Inputs.** Q's c3 part uses Z2b's reading of the displayed inputs (CITED-READ from Z2b's code, not
     re-derived here), including Z2b's CONJECTURED κ4 = ϰ2. The l.5790 identity used to simplify c3 holds
     coefficient by coefficient (residual ≤ 4.8·10⁻⁶).
   - **New evidence for κ4 = ϰ2.** Among the five κ4 readings tested, only κ4 = ϰ2 keeps the Q-form positive
     definite; the other four make it indefinite. Lemma 2.3 requires positivity, since Ξ1 = Σ C*|H1 + ZH2|²ω ≥ 0
     for every ι. Z2b confirmed this with its own code (`out/kappa4_eig.txt`), with u0 = 1. Minimum over ι of Q:
     −35.21 for ϰ1(1), −29.60 for ϰ3(1), −3.26 for 1, −0.67 for 0, and +0.00056 for ϰ2.
   - **Scope of the claim.** This concerns the paper's test functions (P1, P2, P3, f̃, J1, J2 fixed) and its Cauchy
     route. It says nothing about other choices.
4. **Prop 2.4's numerics VERIFIED (COMPUTED).** Re d′ = 5.145907 and Re d = 0.012958, so Re(d′ + d) = 5.1589 > 5.
   The conjugated reading of (10.1) gives d′ = 5.145907 + 1.165301i, which equals the paper's −8ι3/(0.498π) exactly.
5. **§7 after (7.8), Lemmas 8.1–8.4, (8.10)–(8.18), §9 and Lemmas 10.1–10.2 VERIFIED.**
   - c2 = 6.987092 < 6.9955, so (9.8) holds.
   - The printed prefactor (0.504)(0.498) in (9.5)–(9.6) is a misprint for (0.5)(0.498); only the latter
     reproduces c34.
   - One input is PLAUSIBLE: a zero-free region for ζ at σ = 1 − L⁻¹, |t| ≤ D. It needs Littlewood or
     Vinogradov–Korobov; de la Vallée Poussin does not reach it.
6. **§11 (Tao's section), under Z2-4.**
   - "(5) and (5)" (l.3521): target (4.2)–(4.3), CONJECTURED. The step stays NOT VERIFIED as written; its claim
     is PROVED here directly.
   - "(8.25), (8.26)" (l.3609, 3702) have no target. Both steps are NOT VERIFIED. A reconstruction via Lemma 8.1 +
     Prop 7.1 + Shiu-type mean bounds is PLAUSIBLE; Z2b now concurs (revision 3), see §2.5.
   - Lemma 11.1 has a slip in its second case (l.3574–3576), but its conclusion holds (COMPUTED). Lemma 11.2 is
     VERIFIED (algebra).
7. **Appendix A.** Lemmas 8.3, 15.2 and 16.1 are VERIFIED (local factors COMPUTED). **Lemmas 15.3 and 16.2 are false
   as literally stated** (PROVED here from (15.21)): the βj-shift is dropped from the normalisation, so U1j has a
   double pole at ρ̃. Their downstream uses plausibly survive (HEURISTIC; Z2b agrees).
8. **Hazards.**
   - Circularity: not located.
   - Quantifier swap: not located.
   - D-uniformity: not located; α1 is never defined.
   - Exponents: 21 checked, all consistent except Lemma 5.6's statement, which reads P where its use needs P².
   - Defects: §3 lists 44 broken references, misprints and slips (two of them, l.1504 and l.5853, outside scope, noted in passing).

---

## 1. Scope, coverage and conventions

### 1.1 Coverage record (bb Z2-1)

| section | lines | pages | status | notes |
|---|---|---|---|---|
| §1 Introduction | 49–108 | 1–3 | NOT READ by Z2a | first pass read it |
| §2 Notation and outline | 109–550 | 3–11 | **LINE BY LINE** (context) | page 9 by the first pass |
| §3 The set Ψ1 | 551–774 | 11–16 | NOT READ by Z2a | first pass |
| §4 Zeros in Ω | 775–1177 | 16–23 | AT NAMED PLACES: l.855–905 (g, ω1, (4.1)–(4.3)), 1170–1177 (Lemma 4.8) | |
| §5 Analytic lemmas | 1178–1526 | 24–30 | **LINE BY LINE** (context) | |
| §6 Approximate formula | 1527–1653 | 30–32 | **LINE BY LINE** (context) | |
| §7 to (7.8) | 1654–1888 | 32–36 | **LINE BY LINE** (context) | first pass |
| **§7 after (7.8)** | **1889–2262** | **36–42** | **LINE BY LINE** | |
| **§8** | **2263–2788** | **42–50** | **LINE BY LINE** | images pp.42, 43, 48, 49, 50 |
| **§9** | **2789–2896** | **51–52** | **LINE BY LINE** | images pp.51, 52 |
| **§10** | **2897–3493** | **53–62** | **LINE BY LINE** | image p.53 |
| **§11** | **3494–3705** | **62–65** | **LINE BY LINE** | images pp.62–65 |
| §12 | 3706–4185 | 66–73 | NOT READ by Z2a | Z2b |
| §§13–14 | 4186–4550 | 74–79 | NOT READ by Z2a | Z2b |
| §15 | 4551–5104 | 79–88 | AT NAMED PLACES: l.4640–4950, 5020–5075 | definitions for App. A |
| §16 | 5105–5529 | 88–95 | AT NAMED PLACES: l.5140–5160, 5280–5400, 5466–5500 | definitions for App. A |
| §17 | 5530–5771 | 95–99 | NOT READ by Z2a | Z2b |
| §18 | 5772–5873 | 99–100 | AT NAMED PLACES: l.5796–5873 ((2.32)'s derivation, proof of (2.33)) | for K, §2.7 |
| **Appendix A** | **5874–6171** | **101–106** | **LINE BY LINE** (whole appendix, including the part before (A.3)) | |
| Appendix B | 6172–6396 | 106–109 | NOT READ by Z2a | Z2b |
| References | 6397–6462 | 109–110 | AT NAMED PLACES: grep for [T], [13], [15] | |

### 1.2 Convention for broken references (bb Z2-4, as applied here)

- **(R1)** A reference to a non-existent label or a missing citation: Tao's list in this scope ("(5) and (5)",
  "(8.25)", "(8.26)"), plus "[T, 1.2.12]". The intended target is proposed only with content evidence and labelled
  CONJECTURED. The step stays **NOT VERIFIED**. Where its claim was proved here without the reference, that is said
  separately ("claim PROVED here directly").
- **(R2)** A reference to an existing but wrong label, for example "Lemma 5.1" where Lemma 5.3's content is used. The
  target is CONJECTURED with content evidence. The step's status comes from the direct check, and the citation defect
  is recorded in §3.
- R2 is my reading: Z2-4 names Tao's list, and I extend its strict rule (R1) to every non-existent label. **bb to
  rule** whether R2 steps should also be NOT VERIFIED. If so, the affected rows are the ones marked "R2" in §3.

## 2. Ledger (statement, inputs, status, check)

### 2.1 §7 after (7.8): the rest of Proposition 7.1 (l.1889–2262, pp.36–42)

- **(7.8)–(7.9), l.1889–1934.** For (l,k) = 1, e(−lp̄/k) = μ(k)/φ(k) + (1/φ(k))Σ′_{θ mod k}τ(θ̄)θ(l)θ̄(−p), whence
  Σ*_ψ I(ψ) = T11(p) + T12(p) + O(PT^{−c}).
  *Uses:* the finite Fourier expansion over characters mod k and c_k(1) = μ(k). *Status:* **VERIFIED.**
  e(a/k) = φ(k)⁻¹Σ_θ θ(a)τ(θ̄) for (a,k) = 1, and θ(−lp̄) = θ(l)θ̄(−p). (p,k) = 1 because k < PT⁻² < p.
  The reciprocity k̄/p + p̄/k ≡ 1/(pk) (mod 1) follows from kk̄ + pp̄ ≡ 1 (mod pk). The Gauss-sum average at l.1874–1877
  is Σ* = (p−1)e(lk̄/p) + 1. Its O(1)/p remainder gives O(PT⁻²L^c) per p.
  Notation drift: I1/I, a2/b, Δ1/Δ (l.1883–1902).
- **(7.11), (7.12)–(7.15), l.1948–2073.** Σ_{p∼P}p^{β3}T12(p) = o(𝒫).
  *Uses:* |τ(θ̄)| ≤ r^{1/2} for induced θ (FROM MEMORY, standard), Lemma 5.6 for 1 < r < D, Lemma 5.4(i), and the
  large sieve for R ≥ D. *Status:* **VERIFIED (exponents).**
  - The weight 1/(dhφ(hr)√r) of (7.13) re-derived.
  - **Lemma 5.6 as printed (l.1441) reads Σ_pθ(p)p^{1+it} ≪ P exp{−L^{9/2}}, but its use at l.2007 is the P² form.**
    The trivial bound is P²L^{−77}. CONJECTURED intended statement: P²exp{−L^{9/2}}; Z2b agrees. Lemma 5.6 has no
    proof anywhere in the text (Z2b, exhaustive search).
  - θ = χ cannot occur for r < D. For R ≥ D it is included, and the large sieve saves R^{−1/2}.
  - Both large-sieve displays (l.2059–2066) re-derived.
  - The S* display at l.2044 omits a factor hr; l.2069 has it.
  - "dhr < P1", "R < (dh)⁻¹P1" (l.1991, 2021) should be PT⁻² by (7.2). The bound survives on the larger range,
    since R^{1/2}P^{3/2} ≤ P²T⁻¹.
  - "By Lemma 5.1" (l.2027): R2, CONJECTURED target Lemma 5.3 (the Gaussian decay of Δ is the content used).
- **(7.16)–(7.21), l.2076–2260.** T11(p) = Σ_jR_jp^{1−βj}S_j + O(Pε1), with iR_jp^{−βj} = 1/(2α), 2/α, 3/(2α).
  *Status:* **VERIFIED**; the ζ zero-free region is PLAUSIBLE.
  - (7.17): PROVED here from gcd(d1l1, d1d2) = d1·gcd(l1,d2).
  - The factorisation via the unique split l = hr, and the Möbius bookkeeping from S_j* to S_j, re-derived.
  - **ε1 = exp(−cL^{1/10})** (l.2173) is (T²)^{−1/L}. The κ̃, λ bounds at σ = 1 − 1/L are ≪ (log L)^c.
  - **The zero-free region needed for ζ** at σ = 1 − 1/L, |t| ≤ D, requires Littlewood or Vinogradov–Korobov (FROM
    MEMORY, effective), hence PLAUSIBLE.
  - Residues: R1 ≈ −β1/((β2−β1)(β3−β1)) = i/(2α) and p^{−β1} ≈ −1, and similarly for j = 2, 3. All VERIFIED.
  - "Lemma 5.2 (i)" (l.2156) and "Lemma 5.2 (ii)" (l.2248): R2, CONJECTURED Lemma 5.4(i)/(ii); Lemma 5.2 has no parts.

### 2.2 §8: Lemma 8.1 and Ξ11 (l.2263–2788, pp.42–50)

- **Lemma 8.1 (l.2265–2268; p.42 image).** Σ_{ψ∈Ψ1}Σ_{ρ∈Z̃(ψ)}C*A(a1;ρ)A(a2;1−ρ)ω = Θ1(a1,a2) + conj Θ1(ā2,ā1) + o(𝒫).
  *Status:* **VERIFIED.**
  - Derived here: M(1−s̄) = conj M(s) (Schwarz reflection from (2.11), with βj imaginary), hence
    C̃(1−s̄) = −conj C̃(s) and −Ĩ1⁻(a1,a2) = conj Ĩ1⁺(ā2,ā1).
  - Horizontal sides are O(ε), since ω ≈ exp(−L^{10}/4). The error is 𝒫L⁻¹, as in the first pass.
  - "Hence, by (8.6)" (l.2319): R2, CONJECTURED (8.1).
  - Z̃(ψ) is never defined explicitly; Lemma 8.1 defines it by context.
- **(8.2)–(8.8), l.2366–2408.** *Status:* **VERIFIED.**
- **Lemma 8.2 (l.2432–2465).** *Status:* **VERIFIED.** The residue is x^{βμ}(1 + (βμ − βj)log x). The circle error is
  L^{−15}/α = L⁻⁶/π. "It follows by Lemma 5.6" (l.2458): R2. L(·,χ) is entire, so the circle step needs only Lemma 5.8
  (CONJECTURED target).
- **Lemma 8.3:** VERIFIED, see §2.6.
- **Lemma 8.4 (l.2501–2551).** *Status:* **VERIFIED.**
  - G re-derived from the residues at 0 and −βμ.
  - The circle error O(L^{−15}) is independent of L′.
  - 1/L(s,χ) ≪ L on σ = 1 − 1/L away from ρ̃ is PLAUSIBLE (sketch: Lemma 5.5 plus comparison with σ = 1 + 1/L).
  - "By Lemma 5.5 and 5.6" (l.2533): R2, CONJECTURED Lemma 5.8 on the circle, Lemma 5.5 for the contour.
  - "by Lemma 8.3 with x = …" (l.2560): R2, CONJECTURED Lemma 8.4.
- **(8.10)–(8.12), l.2592–2668.** *Status:* (8.10) and the change of variables **VERIFIED**. (8.11) is **NOT VERIFIED as
  written (R1)**: it cites "[T, 1.2.12]" (l.2643), which is not in the bibliography ([1]–[19]). The cited asymptotic
  Σ_{n<x,(n,D)=1}φ(n)/n² = (6/π²)Π_{q|D}(q/(q+1))log x + O(log L) is **PROVED here directly** (sketch): expand
  φ(n)/n = Σ_{d|n}μ(d)/d; then Σ_{m<y,(m,D)=1}1/m = (φ(D)/D)log y + O(Σ_{q|D}log q/q) = (φ(D)/D)log y + O(log L).
  The main term is the residue of ζ(1+s)/ζ(2+s) with the q | D factors. With that, (8.11)'s content holds.
- **(8.13)–(8.18), l.2676–2700 (p.49).** *Status:* **VERIFIED, all twelve f_{jμ}, g_{jμ}.** "Inserting these into
  (8.13)" (l.2726): R2, CONJECTURED (8.12).
- **(8.19)–(8.24), l.2733–2783 (pp.49–50).** The derivation of (8.19)–(8.22) is **VERIFIED** (re-derived
  independently; Z2b did the same). **The tabulated c12 contradicts it (COMPUTED):**

  | quantity | printed | recomputed: mpmath 30 dps tanh-sinh; scipy quad agrees to ≤ 2.3·10⁻¹⁶ per b (`out/Z2a_kappa4_quad.txt`); Z2b's Gauss–Legendre to 10⁻³⁰ |
  |---|---|---|
  | c11 = 2Re b11 | 3.61226 ± 0.5e-5 | 3.6122616014 |
  | c22 = 2Re b22 | 1.32215 ± 0.5e-5 | 1.3221492640 |
  | c12 = b12 + conj(b21) | −0.45757 − 0.18179i ± 0.71e-5 | **−0.4574715787 − 0.2013834354i** |
  | c1 | < 6.9955 | **7.0501046698** |

  - **Precision (Z2-5).** The c1 accuracy is about 10⁻¹⁵, far below the 10⁻⁶ that bb's note requires.
  - **Size of the miss.** The c12 discrepancy is 1.96·10⁻² in the imaginary part, about 2800 times the stated
    tolerance. (8.24) fails by 0.0546.
  - **Implied values.** The printed c12 would need b21 = −1.24761 − 0.00331i or b12 = 0.78994 − 0.16551i. Neither
    shift scan reaches these (`out/c12_probe.txt`).
  - **Readings tried.** None of 216 readings (`out/Z2a_c12_variants.txt`) or partial-shift slips
    (`out/c12_slips.txt`) gets within 3·10⁻³. Z2b tried 243 more.
  - **Internal control.** c34 runs through the same code path and reproduces.

### 2.3 §9: Ξ12 (l.2789–2896, pp.51–52)

*Status:* **VERIFIED (COMPUTED).** c33 = 3.6950725895. c34 = −0.4526046899 + 0.1947419523i, with prefactor
(0.5)(0.498); with the printed (0.504)(0.498) it is −0.449013 + 0.193196i, which does not match. c2 = 6.9870923 < 6.9955.
- (9.5)–(9.6)'s "(0.504)(0.498)π" (l.2863, 2868; p.52) is a misprint: log P2 = 0.5 log P.
- "a22(n) = conj a21(n)" ((9.2), l.2793; p.51) should be conj a12(n) (CONJECTURED from the next display).
- "Σ_{r<D}" at l.2825 is stray. "with with" appears at l.2792.

### 2.4 §10: Proposition 2.4 (l.2897–3493, pp.53–62)

- **(10.1) (p.53 image)** carries the conjugation bars. *Status:* **VERIFIED** from Lemma 8.1.
- **Lemma 10.1.** *Status:* **VERIFIED** for (10.2)–(10.4); (10.5) is PLAUSIBLE. The stated PV route gives
  L^{−6.8}, the Mellin route L⁻⁷; either suffices.
  - (10.6) checked on all four ranges.
  - Residues −1 − βj log(y/P^{0.5}) and 1 − βj log(P^{0.504}/y).
  - R2 references: "lemma 8.1" (l.2981) → CONJECTURED Lemma 8.2; "(11.3)" (l.2989) → CONJECTURED (10.3).
- **Lemma 10.2.** *Status:* **VERIFIED.**
  - (10.8): the second difference gives (log P/500)².
  - (10.9) and (10.10): Y1j and Y2j are reproduced exactly.
  - R2 references: "Lemma 8.1" (l.3068) → CONJECTURED 8.4; "5.8 and 8.2" (l.3069) → CONJECTURED 5.8 and 8.3.
  - The range at l.3080 is garbled.
- **The y-functions and β_{j+1}β_{j+2} log P = −(11 − 6j + j²)πα.** *Status:* **VERIFIED.**
- **d3j–d6j, d′5j, d′6j (l.3203–3456).** *Status:* **VERIFIED**, re-derived term by term.
- **Prop 2.4's numbers (l.3470–3490).** *Status:* **VERIFIED (COMPUTED, `out/d_check.txt`).** Re d′ = 5.145907,
  Re d = 0.012958 (Remark "Re d > 0" true), Re(d′ + d) = 5.158866 > 5. "(10.16)" (l.3487): R2, CONJECTURED (10.17).

### 2.5 §11: Proposition 2.6 (l.3494–3705, pp.62–65)

- **Reduction to (11.1).** *Status:* **VERIFIED** (Cauchy with C* ≥ 0, Ξ12 ≪ a𝒫 by (9.7)).
- **Tail claim, l.3521:** "By (5) and (5), … the terms with n ≤ P^{0.5}η− or n ≥ P^{0.504}η+ in J̃1 contribute ≪ ε".
  - *Target (R1):* (4.2)–(4.3) (l.899–902), **CONJECTURED**. Evidence: the claim is exactly the two-sided tail
    statement for g(P^z/n), and no other displayed statement concerns the tails of g.
  - *Status:* **NOT VERIFIED as written.** The claim is **PROVED here directly** from (4.2)–(4.3). L^{30}log²η± = L^{10},
    and the summed tail is ≪ P^{0.252}exp(−L^{10}). Z2b agrees.
- **Lemma 11.1 (l.3523–3592; pp.63–64).** *Status:* **VERIFIED (COMPUTED, `out/lemma11_1.txt`).**
  - Slip: in the second case, the middle integral at l.3574–3576 is O(ε), not 2u − 1.006. With the printed value the
    three displays would give 500(u − 0.502) ≠ f̃.
  - R2 references: "(6.2)", "(6.3)" (l.3555, 3561, 3574, 3578) and "(5.2), (5.3)" (l.3590), all CONJECTURED (4.2)/(4.3).
  - Other misprints: "T^{0.502}η+" (l.3550) should be P^{0.502}η+. The exponent "L log x" at l.3540 should be
    L^{15} log x. The doubled comma is at l.3532.
- **Step (11.5) → "By (11.3), (8.25) and (8.26), Σ C*|Σ_{n∈𝔍1}χψ(n)n^{−ρ}(f̃ − g̃1)(n)|²ω = o(a𝒫)" (l.3609–3613).**
  - *Target:* none. (8.25) and (8.26) do not exist; §8 ends at (8.24). By content, the needed statement is an upper
    bound for Σ_{ψ∈Ψ1}Σ_ρ C*|A(b;ρ,ψ)|²ω for b satisfying (7.2) with thin-window support.
  - *Status:* **NOT VERIFIED.**
  - *Reconstruction (PLAUSIBLE; the order of magnitude was estimated by hand and only partly computed):* Lemma 8.1
    gives 2Re Θ1(b, b̄) + o(𝒫). Prop 7.1 then gives ≪ (𝒫/α + 𝒫L²)Σ_j|S_j(b,b̄)| + o(𝒫).
  - With |b| ≪ L^{−10} on 𝔍1 (log-width 2L^{−10} at three points), the m- and n-sums are short-window sums of
    1/m and |ξ0j(n;d,r)|/n.
  - **The window mean of |ξ0j|.** The prime values satisfy |ξ0j(q)| ≤ 3 + O(1/q), and = 1 + O(α log q) for
    α log q ≪ 1 (Appendix A, Case 1). Shiu's short-interval bound (FROM MEMORY) for non-negative multiplicative
    functions then gives a window mean of O((log L)^c), not τ4-size.
  - Hence S_j ≪ L^{−30+ε} and the sum is ≪ L^{−21+ε}𝒫 = o(a𝒫).
  - **Z2b's earlier estimate of L^{17}** used the crude bound |ξ0j| ≤ τ4. Z2b withdrew it in revision 3, and now cites
    this Shiu sketch as PLAUSIBLE, adding leading-order maxima max|ξ0j(q)| = 2.66, 3.00 and 2.24 for j = 1, 2, 3, which
    tend to 1 as log q/log P → 0. The sketch's uniformity in d and r is not checked. Both tracks leave the step NOT
    VERIFIED.
- **Lemma 11.2 (l.3644–3681).** *Status:* **VERIFIED (algebra)**: the L(s,χψ) terms cancel and the g̃2 ranges are
  reproduced. The approximate FE is PLAUSIBLE (as Lemma 6.1). "E(s,ψ)" at l.3650 means E2.
- **E2 step (l.3698–3702, "by (8.25), (8.26) and simple estimates").** *Status:* **NOT VERIFIED** (no target).
  Reconstruction PLAUSIBLE: the margin L^{−136}·L^{30} against trivial S_j ≪ L^{18+9c0} gives about L^{−52}𝒫.

### 2.6 Appendix A (l.5874–6171, pp.101–106; read in full)

- **Lemma 8.3 (setup l.5881–5934, Cases 1–3 l.5935–5996).** *Status:* **VERIFIED.**
  - Local factors re-derived: (q,dr) = 1 gives 1; q | r gives 1/(1−vu); q | d with (q,r) = 1 gives
    (1−u−vu)/((1−u)(1−vu)). Their product is Π(d,r).
  - The q^{−s} coefficient cancels against L(s+β_{j+1})L(s+β_{j+2})/L(s).
  - The error is Π_{q<D}(1 + O(α log q/q)) = 1 + O(L⁻⁸).
  - The display "U_j = λ(dh,1−βj)ΠT_j" (l.5895, 5911) carries a factor that the definition does not produce. That is
    a slip in an intermediate display, not in the lemma.
- **Lemma 15.2 (proof l.6017–6096).** *Status:* **VERIFIED** (local identity COMPUTED for v = ±1 and v = 0, and by hand).
- **Lemma 15.3 ("sketch only", l.6098–6111).** *Status:* α = 0 local values **VERIFIED (COMPUTED)**.
  - **The statement is false as written for α > 0 (PROVED here).** By (15.21), ϖ1j(q) = χ(q)(1 + χ(q)q^{βj}) for
    q > D⁴. So U1j(q,s) = 1 + 2χ(q)(q^{βj} − 1)q^{−s} + O(q^{−2σ}), not 1 + O(q^{−2σ}) as l.6104 asserts.
  - Hence U1j = (L(s−βj,χ)/L(s,χ))²V(s), with a double pole at ρ̃ under (A), and U1j(1) ≳ L^{4026}·(claimed value).
  - Downstream (l.5053–5068): ζ²L²U1j = ζ²L(s−βj)²V is analytic near 1 except at s = 0. Its residue is
    L′²V(1)(1 + O(L^{−7.9})), and V(1) is the displayed product + O(αL). So the downstream line survives (HEURISTIC;
    Z2b re-checked the local factors).
  - "U2j(1)" (l.5047) means U1j(1).
- **Lemma 16.1 (proof l.6113–6147).** *Status:* **VERIFIED** (local factor COMPUTED). Its constant is named "p".
- **Lemma 16.2 ("sketch only", l.6148–6170).** *Status:* α = 0 local values **VERIFIED (COMPUTED)**; the 2-adic case
  is not checked. **False as written for α > 0**, as for 15.3: the q^{−s} coefficient is (1 + 2χ(q))(q^{βj} − 1).
  The one step using M2(q,1)/M2* = 1 + O(u) is HEURISTIC. The downstream residue survives (HEURISTIC).
  Refinement by Z2b (Z2b.md revision 2, CITED-READ): to first order ζ³L³U2j = ζ(s)²L(s,χ)ζ(s−βj)L(s−βj,χ)²V(s), so
  the l.5494 integrand also has a simple pole at s = βj. Its residue carries L(1,χ)² ≪ L^{−4044} and is negligible;
  the s = 0 residue L′³V(1)(1 + O(L^{−7.9})) is unchanged. U1j has no such pole.

### 2.7 New in revision 1: does any choice of ι close the paper's route? (COMPUTED; §§8, 10, 18 and Z2b's c3)

**The test.** The paper derives the contradiction from (2.18) |Ξ1*| ≤ Ξ2* + Ξ3*, Prop 2.6 (Ξ3* = o), and Cauchy
Ξ2* ≤ (Q·K)^{1/2}a𝒫 + o(𝒫), where:
- Q := c1 + c2 + 2Re c3, the constant of Ξ1 = Σ C*|H1 + ZH2|²ω, which is (2.32)'s quantity;
- K is the exact constant of Σ C*|J1|²ω = Ka𝒫 + o(𝒫), from (2.33).

So the route closes iff |Ξ1*/(a𝒫)|² > Q·K.

**Homogeneity.** Replacing H by λH multiplies Ξ1* by λ and Ξ2* by |λ|. So the best choice of the four mollifier
coefficients (u0 on H11, ι2, ι3, ι4) is the largest generalised eigenvalue of |Ξ1*|² against Q, a real 7-dimensional
quadratic problem.

**Inputs.**
- **Ξ1*/(a𝒫) as an affine function of ι.** From the §10 formulas, re-derived and VERIFIED above. Checked at the
  paper's ι against the direct value 5.1588659 + 1.2104900i.
- **c1, c2.** From §§8–9, VERIFIED above.
- **c3.** Z2b's reading of the displayed inputs (CITED-READ from `out/c3_optim.py`, not re-derived by Z2a), including
  Z2b's CONJECTURED κ4 = ϰ2. The simplified formula (l.5793) uses the identity i(3e″1 + 3e″2 + e″3) + e1* = ǫ (l.5790).
  I checked that identity separately on the coefficients of ῑ3 and ῑ4: residuals 2.4·10⁻⁶ and 4.8·10⁻⁶ with App. B's
  e″, and up to 4.5·10⁻⁴ with Lemma 15.1's displayed e″. As a cross-check I also used the full (18.1).
- **K = 2546.847703 (COMPUTED).** I evaluated l.5803–5866's split exactly with Lemmas 10.1–10.2, using Y2j in the
  third range where l.5853 prints Y1j (a misprint against (10.10)). The paper's "major contribution" is 8000/π =
  2546.479, and its crude bound 8800/π = 2801.1.

**Results (`out/Z2a_rescue.txt`, `out/Z2a_rescue_full.txt`, `out/Z2a_kappa4_quad.txt`):**

| c12 used | c3 form | Q at the paper's ι | \|Ξ1*\|²/Q at the paper's ι | sup over all (u0,ι) of \|Ξ1*\|²/Q | vs K = 2546.85 |
|---|---|---|---|---|---|
| from printed (8.21)–(8.22) | l.5793 | 0.055346 | 507.3 | **1036.7** | **fails** |
| from printed (8.21)–(8.22) | full (18.1), App. B e″ | 0.055335 | — | **1037.3** | **fails** |
| from printed (8.21)–(8.22) | full (18.1), L15.1 e″ | 0.055201 | — | **1055.7** | **fails** |
| tabulated (l.2781) | l.5793 | 0.000691 | 40 624.7 | 50 507.7 | closes |
| tabulated (l.2781) | full (18.1), App. B e″ | 0.000680 | — | 51 525.9 | closes |

**κ4 readings.** With the derived c12 and the full (18.1), κ4 ∈ {ϰ1(1), ϰ3(1), 1, 0} make the Q-form indefinite:
minimum eigenvalues −0.753, −0.764, −0.845 and −0.280. That contradicts Ξ1 ≥ 0 for every ι, which follows from
Lemma 2.3. κ4 = ϰ2 gives a positive-definite form (minimum eigenvalue 0.00388). This is content evidence for Z2b's
CONJECTURED κ4 = ϰ2, beyond its structural argument.

**Reading.** If c12 is as its defining integrals give, then for the paper's test functions no choice of ι makes the
paper's route to a contradiction work: the best ratio is 0.41 of what is needed. If the tabulated c12 were right, the
route would close with a factor about 20 to spare.

This does not show that Theorem 1 is false. Other test functions, other P_i, or a non-Cauchy treatment of Ξ2* are not
excluded. It does show that the argument as written stands or falls with l.2781.

## 3. Broken or wrong cross-references and misprints in scope (line: as printed → intended, with label)

"R1" means a non-existent label (step NOT VERIFIED as written, §1.2). "R2" means an existing but wrong label. Every
intended target is CONJECTURED, with the evidence noted.

| line | as printed | intended target (CONJECTURED) and evidence | rule | consequence |
|---|---|---|---|---|
| 1441 (§5; use 2007) | Lemma 5.6: ≪ P exp{−L^{9/2}} | P² exp{…}: the trivial bound is P²L^{−77}, and the use at l.2007 is "(hr/l)P²D^{−c}" | statement misprint | none; Lemma 5.6 unproved anyway |
| 1504 (§5) | "By (9.1)" in Lemma 5.9's proof | (5.16): the content used is the zero-sum formula for L′/L | R2 | none (outside scope, noted) |
| 1883–1902 | I(ψ), b(dk), Δ1/Δ | I1, a2, Δ | notation | none |
| 1936, 2626, 3005, … | α1 | undefined; ≍ αL in every use checked | — | §4.3 |
| 1991, 2021 | dhr < P1; R < (dh)⁻¹P1 | PT⁻² by (7.2) | misprint | none (checked on the larger range) |
| 2027 | "By Lemma 5.1" | Lemma 5.3: Gaussian decay of Δ for l ∉ I(Rh) | R2 | none |
| 2044 | S* bound lacks hr | ×hr as in (7.14) | misprint | none |
| 2156 | "Lemma 5.2 (i)" | Lemma 5.4(i): δ(s) ≪ L^c\|s\|^{−2} is what is used | R2 | none |
| 2248 | "Lemma 5.2 (ii)" | Lemma 5.4(ii): δ = 1 + O(α log L) near 1 | R2 | none |
| 2306–2308 | bars lost | complex conjugates (p.42–43 images) | extraction | none |
| 2319 | "Hence, by (8.6)" | (8.1): the residue identity just proved | R2 | none |
| 2268 ff. | Z̃(ψ) | undefined; zeros inside ℜ by Lemma 8.1's proof | — | none |
| 2366 | H2(s,ψ) | H2(ρ,ψ) | misprint | none |
| 2458 | "by Lemma 5.6" | Lemma 5.8 (circle); no zero-free input needed | R2 | none |
| 2533 | "Lemma 5.5 and 5.6" | Lemma 5.8 (circle), Lemma 5.5 (contour) | R2 | none |
| 2560 | "by Lemma 8.3" | Lemma 8.4: the ξ0j-sum with G | R2 | none |
| 2643 | "[T, 1.2.12]" | absent from the bibliography; the asymptotic is PROVED here | **R1** | step NOT VERIFIED as written; claim PROVED here |
| 2726 | "into (8.13)" | (8.12): the integrals being converted | R2 | none |
| **2781** | **c12 = −0.45757 − 0.18179i** | **(8.21)–(8.22) give −0.4574716 − 0.2013834i** | **contradiction** | **(8.24) false; (2.32) route fails for every ι (§2.7)** |
| 2792–2793 | "with with"; a22 = conj a21 | conj a12: the next display uses ι3κ̄3 + ι4κ̄2 | misprint | none |
| 2825 | stray Σ_{r<D} | — | misprint | none |
| 2863, 2868 | (0.504)(0.498)π | (0.5)(0.498)π: only this reproduces c34 | misprint | none |
| 2981 | "lemma 8.1" | Lemma 8.2: the same contour for an L(·,χ) integral | R2 | none |
| 2989 | "(11.3)" | (10.3): the residue just computed | R2 | none |
| 3058–3061 | missing 1/2πi; U0j | U_j(d,r;1+s) | misprint | none |
| 3068–3069 | "Lemma 8.1"; "5.8 and 8.2" | Lemma 8.4; Lemmas 5.8 and 8.3 (Π(d,r)) | R2 | none |
| 3080 | P^{0.5}/T < dr ≤ P^{0.502} | P^{0.5} < dr ≤ P^{0.502}/T | misprint | none |
| 3487 | "(10.16)" | (10.17): Ξ1* = (d′ + d)a𝒫 | R2 | none |
| **3521** | **"(5) and (5)"** | **(4.2) and (4.3): the only displayed tail bounds for g (l.899–902)** | **R1 (Tao)** | **step NOT VERIFIED as written; claim PROVED here** |
| 3532 | double comma | — | misprint | none |
| 3540 | −L log x | −L^{15} log x per (4.1) | misprint | none |
| 3550 | T^{0.502}η+ | P^{0.502}η+ | misprint | none |
| 3555, 3561, 3574, 3578 | (6.2), (6.3) | (4.2), (4.3): g ≈ 1 above, g ≈ 0 below | R2 | none |
| 3574–3576 | = 2u − 1.006 + O(ε) | O(ε), since z < u | slip | (11.2) still holds |
| 3590 | (5.2) and (5.3) | (4.2), (4.3) | R2 | none |
| **3609** | **(8.25), (8.26)** | **no target exists; the needed content is an upper bound for discrete means with thin-window coefficients** | **R1 (Tao)** | **step NOT VERIFIED; reconstruction PLAUSIBLE** |
| 3650 | E(s,ψ) | E2(s,ψ) | misprint | none |
| **3702** | **(8.25), (8.26)** | **as l.3609** | **R1 (Tao)** | **step NOT VERIFIED; reconstruction PLAUSIBLE** |
| 5047 | "U2j(1)" | U1j(1) | notation | collision with Lemma 16.2 |
| 5369 | constant "p" | another letter | notation | clash with the primes p ∼ P |
| 5853 (§18, cross-check) | (1 + Y1j(n)) | (1 + Y2j(n)) by (10.10) | misprint | used Y2j for K |
| 5895, 5911 | U_j = λ(dh,1−βj)ΠT_j | no λ(dh) factor | slip | Lemma 8.3 right |
| 6066 | "− −" | "−" | misprint | none |
| 6104 | U1j(q,s) = 1 + O(q^{−2σ}) | 1 + 2χ(q)(q^{βj} − 1)q^{−s} + O(q^{−2σ}) | false claim | Lemma 15.3 false as stated |

## 4. Hazards, for this scope

### 4.1 Circularity: not located
(A) enters only through Lemmas 5.5, 5.6, 5.7, 5.8 and (5.15). Lemmas 5.5–5.6 have no proof or citation anywhere in
the text (Z2b, exhaustive search). Nothing in scope uses L(1,χ) large or Theorem 2's region.

### 4.2 Quantifier swaps: not located
Lemma 8.1 sums over Ψ1 because it needs Prop 2.2 pointwise. Prop 7.1 passes from Ψ1 to Ψ by (7.3)–(7.5). §11 uses
C* ≥ 0 only on Ψ1. Lemma 11.2 holds pointwise for every ψ ∈ Ψ. The o(𝒫) terms are absolute.

### 4.3 Uniformity in D and p ∼ P: not located; one undefined symbol
The per-p errors are uniform and are summed over the ≈ PL^{−77} primes p ∼ P. The ε of (8.24) and (9.8) is a
numerical tolerance, and the b-integrals are D-free. **α1 is used from l.1936 on and never defined.** Every use I
checked is consistent with α1 ≍ αL.

### 4.4 Exponent bookkeeping (each checked here)

| place | exponent | check |
|---|---|---|
| (7.7) | O(PT^{−c}) | (1/p)Σ_n(1/n)·pnL^c = PT⁻²L^c |
| (7.14) | P²D^{−c} | exp(−L^{4.5}); needs Lemma 5.6 in its P² form |
| (7.15) | R^{1/2}P^{3/2} + R^{−1/2}P² | R ≥ D; R ≤ PT⁻² |
| l.2173 | exp(−cL^{1/10}) | (T²)^{−1/L} |
| (7.10) | O(L) per residue | O(αL) relative |
| Lemma 8.1 | L^{−114}, P²L^{36}, 𝒫L⁻¹ | L^{−123}·L⁹; 16L^{36}; P²L^{−78} |
| Lemma 8.2 | L⁻⁶ | L^{−15}/α |
| Lemma 8.3 | L⁻⁸ | αL |
| Lemma 8.4 | L^{−15} on the circle | independent of L′ |
| (8.13)–(8.18) | L⁻⁸ | αL |
| §8 boundary ranges | o(α) | about L^{−12.5} |
| (10.3) | L^{−15} | (500/L⁹)L^{−15}/α |
| (10.5) | L⁻⁷ | Mellin route; the PV route gives L^{−6.8} |
| Lemma 10.2 | L^{−15} at 13α | (13α)²L³ |
| (10.2) | T^{−c} | √D L/T |
| η± and g | L^{30}·L^{−20} = L^{10} | (4.2)–(4.3) |
| (11.3) | L^{−10} | the true error is about 500L^{−19} |
| (11.5) step | o(𝒫) | reconstruction L^{−21+ε} (Shiu; Z2b concurs, revision 3) |
| E2 step | o(𝒫) | reconstruction L^{−52} |
| Lemma 11.2 | L^{−68} | (5.4) |
| Lemmas 15.3/16.2 downstream | O(βj log T) | jπL^{−7.9} |

## 5. New chain rows (#23–#39; Z2b holds #40 onward)

| # | step (paper location) | statement | which clause / input enters | status |
|---|---|---|---|---|
| 23 | (7.8)–(7.9) (l.1889–1934) | e(−lp̄/k) over θ mod k; Σ*I = T11 + T12 + O(PT^{−c}) | characters mod k on ℕ-support | VERIFIED |
| 24 | (7.11)–(7.15) (l.1948–2073) | Σ_p p^{β3}T12 = o(𝒫) | **Lemma 5.6 (Deuring–Heilbronn under (A))** for r < D; large sieve for r ≥ D (χ included) | VERIFIED (exponents); Lemma 5.6 printed with P, used with P² (CONJECTURED P²); Lemma 5.6 itself unproved (#53) |
| 25 | (7.16)–(7.21) (l.2076–2260) | T11 = Σ R_jp^{1−βj}S_j + O(Pε1); iR_jp^{−βj} = 1/(2α), 2/α, 3/(2α) | ζ zero-free at σ = 1 − L⁻¹, \|t\| ≤ D | VERIFIED; ζ region PLAUSIBLE (Littlewood/VK) |
| 26 | Lemma 8.1, (8.2)–(8.8) (l.2265–2408; p.42) | Σ C*A(a1;ρ)A(a2;1−ρ)ω = Θ1(a1,a2) + conj Θ1(ā2,ā1) + o(𝒫); Ξ11 = 2Re Θ1(a11, ā11) | **reality of M on the line (2.11)**; Prop 2.2 | VERIFIED |
| 27 | Lemmas 8.2, 8.4 (l.2432–2551) | m-sums = L′F_{jμ}; ξ-sums = L′Π(d,r)G_{jμ} | **(A) via Lemma 5.8**; Lemma 5.5 (contour) | VERIFIED; 1/L ≪ L near σ = 1 − 1/L PLAUSIBLE |
| 28 | Lemma 8.3 (l.2478; App. A l.5881–5996) | U_j analytic σ > 9/10; = Π(d,r) + O(L⁻⁸) | real χ (v = ±1, 0) | VERIFIED; spurious λ(dh) in display |
| 29 | (8.10)–(8.18) (l.2592–2700; p.49) | n/φ(n) identity; S_j as integrals of F·G; twelve f, g | a = (6/π²)L′²Πq/(q+1) enters | (8.10), (8.12)–(8.18) VERIFIED; (8.11) NOT VERIFIED as written ("[T, 1.2.12]" absent, R1), claim PROVED here |
| 30 | (8.19)–(8.24) (l.2733–2783; pp.49–50) | b's; c11, c22, c12; c1 < 6.9955 | ι2 (2.26) | **COMPUTED: c11, c22 reproduce; tabulated c12 (l.2781) contradicts (8.21)–(8.22) (derivation VERIFIED by Z2a and Z2b): c12 = −0.4574716 − 0.2013834i, c1 = 7.050105 > 6.9955. Gap located at l.2781 → (8.24) (proposed; Z2b revision 3 does not object; merge decides)** |
| 31 | §9 (9.1)–(9.8) (l.2789–2891; pp.51–52) | c33, c34; c2 < 6.9955 | ι3, ι4 | VERIFIED (COMPUTED): c2 = 6.987092; (9.5)–(9.6) prefactor misprint |
| 32 | Lemmas 10.1–10.2 (l.2935–3096) | V1j, V2j on five ranges | (A) via Lemma 5.8; Pólya–Vinogradov | VERIFIED; (10.5) PLAUSIBLE |
| 33 | §10 d's, Prop 2.4 (l.3144–3490; p.53) | \|Ξ1*\| > 5a𝒫 | ι3 | VERIFIED + COMPUTED: Re(d′ + d) = 5.158866 |
| 34 | §11: (11.1), l.3521 tail, Lemma 11.1 (l.3495–3592; pp.62–64) | reduction; tails ≪ ε; f̃ − g̃1 ≪ ε, L^{−10} | positivity C* ≥ 0; (4.2)–(4.3) | reduction VERIFIED; l.3521 NOT VERIFIED as written ("(5) and (5)", R1; CONJECTURED (4.2)–(4.3)), claim PROVED here; Lemma 11.1 VERIFIED (COMPUTED), case-2 slip |
| 35 | (11.5) step (l.3599–3628) | mean square of J1 − J̃1 = o(a𝒫) "by (8.25), (8.26)" | Lemma 8.1 + Prop 7.1 as an upper-bound tool | NOT VERIFIED (no target, R1); reconstruction PLAUSIBLE (L^{−21+ε}, Shiu; Z2b concurs) |
| 36 | Lemma 11.2 + E2 step (l.3644–3702) | J̃1 = ZJ̃2 + O(E2); Σ C*E2²ω = o(a𝒫) | **FE of L(s,χψ), conductor Dp** | Lemma 11.2 VERIFIED (algebra), FE PLAUSIBLE; E2 step NOT VERIFIED (R1), reconstruction PLAUSIBLE (L^{−52}) |
| 37 | Lemmas 15.2, 16.1 (App. A l.6017–6147) | Euler products M1(1,1;1), M2*(1) | real χ; χ(2) = 1 case | VERIFIED (COMPUTED) |
| 38 | Lemma 15.3 (l.5038; App. A l.6098–6111) | U1j analytic bounded; U(1) = … | normalisation without the βj shift | α = 0 values VERIFIED; **statement FALSE for α > 0 (PROVED here)**; downstream survives (HEURISTIC) |
| 39 | Lemma 16.2 (l.5472; App. A l.6148–6170) and §2.7 rescue test | U2j analytic bounded; U2j(1) = …; and sup_ι \|Ξ1*\|²/Q vs K | same; (2.18) with Cauchy, (2.33) | 16.2: α = 0 values VERIFIED, **FALSE as stated for α > 0**, downstream HEURISTIC. **Rescue test COMPUTED: K = 2546.85; sup = 1037 (derived c12) < K, the route fails for every ι; 50 508 (tabulated c12) > K.** Inputs: c3 per Z2b's reading (κ4 = ϰ2 CONJECTURED, the only reading that keeps Q positive) |

## 6. What is not established

- **Why l.2781 differs from (8.21)–(8.22).** The printed formulas are the ones the paper's lemmas yield (two
  independent re-derivations). The table is not derivable from anything printed (459 readings tried between the two
  tracks). The author's unprinted computation is unknown. It needs bb's independent replication.
- **The §2.7 rescue test.** It covers only the paper's test functions and its Cauchy route. It uses Z2b's c3 reading,
  with κ4 = ϰ2 CONJECTURED, and the asymptotic constants with their o(1) dropped.
- **The (8.25)/(8.26) reconstructions** are sketches. Shiu's uniformity in d and r is not checked.
- **Lemmas 15.3 and 16.2.** Their downstream values are HEURISTIC sketches. The 2-adic case of 16.2 is not checked.
- **Unread here:** §§3–4, §§12–14, §§17–18 (beyond the named places) and Appendix B (Z2b).
- **Not established in general.** No mechanism and no new mathematics. The wall is where WALL-7/8 left it.

## 7. Files and reproduce

All under `wall9/Z/pass2/out/`. Run with `python3 <script>`; mpmath 1.3.0, scipy 1.13.1, sympy.
- `b_integrals.py` → `b_integrals.txt`: the b-integrals; c11, c22, c12, c33, c34 (both prefactors), c1, c2.
- `Z2a_c12_variants.py` → `Z2a_c12_variants.txt`: 216 readings. Recreated under this name because Z2b's script
  overwrote `c12_variants.*`.
- `c12_probe.py` → `c12_probe.txt`: scipy cross-check, implied b21/b12, shift scans.
- `c12_slips.py` → `c12_slips.txt`: partial-shift slips.
- `impact_232.py` → `impact_232.txt`: (2.32)/(2.33) arithmetic with the paper's own bounds (revision 0).
- `d_check.py` → `d_check.txt`: §10's d's.
- `lemma11_1.py` → `lemma11_1.txt`: Lemma 11.1.
- `appA_local.py` → `appA_local.txt`: Appendix A local factors.
- `Z2a_rescue.py` → `Z2a_rescue.txt`: K exactly; sup_ι |Ξ1*|²/Q with c3 per l.5793.
- `Z2a_rescue_full.py` → `Z2a_rescue_full.txt`: the l.5790 identity per coefficient; sup with the full (18.1).
- `Z2a_kappa4_quad.py` → `Z2a_kappa4_quad.txt`: κ4 readings and positivity; mpmath vs scipy quadrature agreement.
- `pg-042, 043, 048–053, 062–065.png`: page images.
- Pre-edit copy of revision 0: `Z2a_pre_bbscope.md` (md5 8bd5af5abee6e985b3b450b8ec9143f6).
- Z2b's files used here, read only: `c3_optim.py` (formulas for c3), `Z2b.md`.
