# WALL-9 track Z2b: second audit pass on Zhang, arXiv:2211.02515v1, §§12–17, §18's (18.1)–(18.2), Appendix B, Lemmas 5.5–5.6, and the §§11–12 broken references

Agent wall9-Z2b, 2026-10-15. conjecture1_proved = False. All the work is AI work. This is a static audit of someone else's claim; it neither endorses nor refutes it, and it is not progress on RH. Claim labels: PROVED / COMPUTED / CITED-READ / FROM MEMORY / HEURISTIC. Step labels: VERIFIED (check shown) / PLAUSIBLE (technique named) / NOT VERIFIED (reason given). Line numbers ("l.") refer to `../out/zhang_2211.02515v1.txt` (md5 d80a0a5f…, 6472 lines). Page images were rendered by pdftoppm into `out/img/` to check formulas where text extraction loses brackets, bars or superscripts. Version of record of the first pass: `../landau_siegel_audit.md`, md5 b3577c13… (read in full). Chain rows #40–#55 are below in §G; track Z2a holds #23–#39.

Revision 1 (2026-10-15) applies bb's binding scope notes Z2-1 to Z2-6 (`[auditor's tree]/review_wall9/CHECKLIST_followups.md`). The pre-edit copy is `out/Z2b_pre_bbscope.md`, md5 31213ec8e66ded8277579d95953e0a0f. What changed:
- **Z2-1:** the coverage table is new, as §J.
- **Z2-2:** the precision and margin statement is new (§A.3, `out/precision_check.{py,txt}`). No back-solving is used anywhere.
- **Z2-3:** the whole-text search for Lemmas 5.5–5.6 is restated, and the comparison with BGTZ Cor. 1.1 is new (§B).
- **Z2-4:** every intended target is now labelled CONJECTURED with its content evidence, and step statuses were re-graded (§C). The κ₄ reading now rests on structural evidence only; the Q-values are reported as a consistency observation, not as a selection criterion.
- **Z2-5:** quadrature error is below 10⁻³⁰ for every b-integral.
- **Z2-6:** the outcome vocabulary is unchanged.

Revision 2 (2026-10-15) records Z2a's finding that Lemmas 15.3 and 16.2 are false as stated. I re-checked their local factors and added the extra pole at s = βⱼ for U₂ⱼ. See §0 item 7, the §D rows and chain rows #45–46. Pre-edit copy: `out/Z2b_pre_z2a_lemma153.md`, md5 ef8b451b0988e3d374e2aeb1532ba541.

Revision 3 (2026-10-15) records Z2a's reply. Pre-edit copy: `out/Z2b_pre_z2a_reply.md`, md5 dd5a422c102d7cf9adabb045ab9019fb. What changed:
- c₁₂: the label is deferred to the merge, and I withdraw my objection to Z2a's "gap located at l.2781 → (8.24)"; Z2a's rescue test is cited (§0 item 4).
- κ₄: positivity evidence added (§0 item 6, §C).
- (8.25)/(8.26): my τ₄-size estimate is withdrawn (§0 item 6, §C).
- The overwrite of Z2a's `c12_variants.py` is recorded (§H).
- Z2a's per-coefficient check of the l.5790 identity is noted: 2.4·10⁻⁶ and 4.8·10⁻⁶ on ι̅₃ and ι̅₄ with App. B's e″.

## 0. Summary (one screen)

0. **Coverage (Z2-1, §J).** Read line by line:
   - in scope: §§12–18 (l.3706–5873, pp.66–100) and Appendix B (l.6172–6396, pp.106–109);
   - for context: §§2, 5, 6, 8, 9, 11 and the reference list.
   - Read at named places only: §4, §7 and §10.
   - Not read: Appendix A after its first lines (l.5878–6171, Z2a's scope).
1. **c₃ is recomputable from displayed data, and it does not reproduce (18.2).** The first pass missed that every input of c₃ is printed. e₁, e₂, e₃ are in Lemma 15.1 (l.4980–5005), e′ and e″ at l.5783–5787, e₀ in (17.4) (l.5601), and e₁\*, e₂\* in §12 (l.4115–4124). The f, g functions are in (8.13)–(8.18). Two independent codes (mpmath; numpy) were run, after calibrating against the paper's own tables: c11, c22, c33 and c34 are reproduced to all printed digits. COMPUTED: **Re c₃ = −6.990926**. The paper states **Re c₃ < −6.9951** (l.5795). The gap is 4.2·10⁻³, about 420 times the stated tolerance ε of 10⁻⁵.
   - **Precision (Z2-5).** Re c₃ is a closed form in the printed constants, evaluated at 30 digits; no quadrature enters the final formula at l.5793. Each b-integral was computed by tanh-sinh and by 40-digit Gauss–Legendre, which agree to better than 10⁻³⁰.
   - **Recomputed against tabulated:** c11 3.6122616014 (+1.6·10⁻⁶), c22 1.3221492640 (−7.4·10⁻⁷), c33 3.6950725895 (+2.6·10⁻⁶), c34 −0.4526046899 + 0.1947419523i, all within the paper's ±10⁻⁵.
   - **Margins:** (18.2) misses by 0.0041745. The slack in (2.32) is 3.08·10⁻⁴ with the tabulated c₁.
   - Nothing was fitted or back-solved from the claimed inequality.
   - The step that uses (18.2) is the derivation of (2.32) at l.5796–5800. Because (2.32) itself survives on the tabulated c₁, the disagreement is a FINDING, not a refutation.
2. **(18.2) is also inconsistent with the paper's own numbers, without any recomputation (PROVED from the paper's statements).** Ξ₁ = Σ C\*|H₁ + ZH₂|²ω ≥ 0 by Lemma 2.3. The paper evaluates it as (c₁ + c₂ + 2Re c₃)a𝒫 + o(𝒫) with a ≫ 1, so c₁ + c₂ + 2Re c₃ ≥ 0. The tabulated c33, c34, c22 give c₂ = 6.98710 (first pass and bb). With (8.24) c₁ < 6.9955 and (18.2), the sum would be below 6.9955 + 6.98710 − 13.9902 = −0.0076 < 0. At least one of (8.24), (18.2), or the c₂ table is false.
3. **The target inequality (2.32) still holds on the tabulated c₁.** COMPUTED: c₁ + c₂ + 2Re c₃ = 6.995450 + 6.987092 − 13.981851 = **0.00069 < 0.001**. The paper's ι₂, ι₃, ι₄ (2.26) are close to the minimiser of this quadratic form (minimum 0.00056). So (18.2) is a wrong intermediate bound, and on these numbers it is not by itself a gap.
4. **The decisive open item is §8's c₁₂, which is Z2a's scope (reported to Z2a).** The printed formulas (8.21)–(8.22) at l.2744–2758 give c₁₂ = −0.457472 − 0.201383i (COMPUTED). The table at l.2781 says −0.45757 − 0.18179i. With the formula value, c₁ = 7.05010 and (8.24) fails. The form then equals 0.0553 at the paper's ι, and its minimum over all ι is 0.0249 > 0.001, so (2.32) would fail for every ι.
   - I re-derived (8.12) → (8.21)–(8.22) and found no slip. No variant among 243 tried reproduces the table.
   - The paper's ι are near-optimal only for the tabulated c₁₂. So the author computed with a c₁₂ close to the table value, by a route not printed.
   - **Label, for the merge.** Z2a proposes "gap located at l.2781 → (8.24)" (Z2a.md revision 1). Given the evidence below, I no longer object to that label; the merge decides.
     - Two independent re-derivations show that (8.21)–(8.22) are exactly what Lemmas 8.2, 8.4 and (8.10) give. Z2a's and mine agree on c₁₂ to about 10⁻¹².
     - No reading reproduces the table (243 variants here, 216 more by Z2a).
     - The contradiction is line-level: the value at l.2781 differs from the value of the formula displayed at l.2744–2758 by 0.0196, far beyond the stated ε/√2.
     - So whichever side is wrong, the written argument does not establish (8.24). If the formula is right, (8.24) is false: c₁ = 7.0501. If the table is right, it rests on a route that is not printed.
     - Z2a's rescue test (COMPUTED by Z2a, `out/Z2a_rescue*.txt`; not re-run by me) uses the exact (2.33) constant K = 2546.848 and the §10 Ξ₁\*(ι). Under the printed formulas, sup over (u₀, ι) of \|Ξ₁\*\|²/Q is 1037 < K. So no ι closes the paper's Cauchy route to Prop 2.5; under the tabulated c₁₂ the same sup is 51 526.
     - This item lies in §8, Z2a's scope. Within my own scope (§§12–18, App. B) the outcome stays "not located", and (18.2) is a FINDING.
5. **Lemmas 5.5–5.6: no proof or citation located anywhere in the text (Z2-3; exhaustive grep of all 6472 lines).** Appendix B proves only Lemmas 15.1 and 17.1. All uses are listed in §B: l.2005, 2458, 2533, 4542, 4750–4752, 4915, 5217–5218, plus the "similar to Lemma 8.4" passages.
   - **What the uses need.** No use pins the constants: the uses need only a saving D^{−c} (Lemma 5.6) and the zero-free box σ > 1 − 2/L, |t| < 2D (Lemma 5.5).
   - **Lemma 5.5 against BGTZ Cor. 1.1** (CITED-READ from `wall7/R/refs/bgtz…txt`; q = D, T = 2D; COMPUTED at the exponent level):
     - other zeros satisfy 1 − β > log((1/16)/((1−ρ̃)(11L + 108)))/(11L + 108); with 1 − ρ̃ ≪ L^{−2022} this is ≈ 2021·log L/(11L) ≈ 184·log L/L, far beyond the needed 2/L (c₄ = 1/16 sits inside the logarithm in (1.3));
     - the existence and the size 1 − ρ̃ ≪ L^{−2022} follow from Lemma 5.7 plus L″ ≪ L³ (VERIFIED modulo the standard L″ bound, FROM MEMORY).
   - **Lemma 5.6.** BGTZ with q = Dr ≤ D·exp(L^{1.1}), whose product L_q contains the character induced by χ, gives a repulsion of about 2021·log L/(10L^{1.1}) ≈ 202·log L/L^{1.1} for every θ ≠ χ (COMPUTED from Cor. 1.1; its hypothesis β₁ > 1 − 1/(10 log q) holds since 1 − ρ̃ ≪ L^{−2022}). The saving D^{−c} that the uses need follows by the explicit formula truncated at height D^A. PLAUSIBLE.
   - The printed exp(−L^{9/2}) with constant 1 in the exponent is stronger than either the classical or the BGTZ region gives directly; it is not needed by any use. The printed "P exp" should be "P² exp" (CONJECTURED from the use at l.2005–2008).
6. **Broken references in §§11–12 (Tao's list; Z2-4).** Every intended target below is CONJECTURED, with content evidence given in §C.
   - **"(5) and (5)" and "(4) and (4)" at l.3794** — CONJECTURED target: (4.2)–(4.3).
   - **"(10.)"** — no unique target is identifiable.
   - In all three cases the claimed statement was VERIFIED by a direct check that does not rely on the reference.
   - "(8.25)/(8.26)" (l.3609, 3702, 3761) has **no target in the paper**. The needed estimate is an unstated upper bound for discrete means with thin-window coefficients. The sketch at l.3762–3778 omits the ξ₀ⱼ weights. Revision 3 corrects my earlier "τ₄-size" estimate, following Z2a:
     - |ξ₀ⱼ(q)| ≤ 3 at primes and tends to 1 as log q/log P → 0 (COMPUTED, `out/kappa4_eig.txt`), so a Shiu-type absolute bound may suffice (Z2a's sketch: S_j ≪ L^{−30+ε}; uniformity in d, r unchecked).
     - NOT VERIFIED, by both tracks.
   - The missing reference before Lemma 12.3 leaves (12.11) without proof. NOT VERIFIED.
   - **"(4) and (4)" at l.3912 and "(15.)" at l.5732.** These steps stay NOT VERIFIED.
   - **κ₄ (l.5591).** CONJECTURED to be the mollifier's ϰ₂. Structural evidence: B = (H₁₄ + ι₂H₁₂)H₂ (12.2), and Lemma 15.1's second factor. Positivity evidence: every other reading makes Q(1, ι) negative for some ι (minimum down to −35.2), contradicting Ξ₁ ≥ 0 (Lemma 2.3).
7. **New text defects in scope (none is a located gap):**
   - **Lemmas 15.3 and 16.2 are false as stated** (found by Z2a; local factors re-checked here). Their main terms survive on a HEURISTIC repair sketch, so there is no effect on c₃ (§D).
   - "(12.7)" (l.3823) and "the proof of," (l.6311) have no target.
   - Lemma 15.1's printed e″₁ⱼ (l.5003–5005, = RHS of (B.3)) disagrees with the last line of its own proof (l.6320–6325). The proof's version is correct (derived two ways) and is the one the identity at l.5790 needs (residual 9.1·10⁻⁶ against 1.8·10⁻⁴).
   - The pointwise claims |ǫ₁ⱼ|, |ǫ₂ⱼ| < 10⁻⁵ of Lemmas 12.1 and 12.3 are false (up to 3.0·10⁻⁴ and 6.5·10⁻⁴). The integrals actually used move by at most 1.5·10⁻⁶.
   - (12.16) gives e₂\* where the value is its conjugate (imaginary part only).
   - α₁ is used from l.1936 on and never defined.
   - §11's "(6.2), (6.3), (5.2), (5.3)" should be (4.2)/(4.3).
8. **Hazards.** No circularity located: (A) enters only through Lemmas 3.1, 5.5–5.8, and Lemmas 5.5–5.6 are consequences of (A). No quantifier swap located. Every constant in c₃ is a D-free limit, and the error terms (α₁, L^{−k}, (pt₀)^β = ±1 + O(L^{−8}log L)) are uniform in p ~ P. **Gap: not located within scope.** The numerical core is now located more sharply, as items 1–4 above.

---

## A. c₃: definition, inputs, recomputation (priority target A)

### A.1 Where c₃ comes from (VERIFIED as bookkeeping)

- Ξ₁ = Ξ₁₁ + Ξ₁₂ + 2Re Ξ₁₃ (8.2), with Ξ₁₃ = Σ C\*Z(ρ,χψ)⁻¹H₁H̄₂ω (8.5, l.2383). The value |Z| = 1 on the line and C\* ≥ 0 make Ξ₁ ≥ 0.
- **§12.** H₁₁ = H₁₄ + H₁₅ splits at n = P^{1/2} (12.1). This gives Ξ₁₃ = Ξ₁₄ + Ξ₁₅ (12.3)–(12.5), with B = (H₁₄ + ι₂H₁₂)H₂ (12.2). Then Ξ₁₅ = (e₁\* + 2e₂\* + ǫ)a𝒫 (12.17, l.4180).
- **§13.** Ξ₁₄ = −i(Φ₁ + Φ₂ − Φ₃) + O(E) (13.7, l.4250). The algebra (13.1)–(13.6) closes exactly because β₃ − β₂ = β₁ and β₁ + β₂ = β₃ for the β of (2.13). The sign of the K₃\* term is Lemma 4.8: Z̃(ρ)⁻¹ = −G(ρ)F(1−ρ̄) + O(L⁻¹⁰⁰), checked from Lemma 4.4 with |G| ≪ L⁷⁹. VERIFIED.
- **§15.** Φ₁ = (e₁ + 2e₂ + e₃)a𝒫 (15.24). The weights 1, 2, 1 are R₁\*R₁ⱼ. With R₁\* = β₁β₂L′ (Lemma 5.8) and R₁ⱼ = P₄^{β₃−βⱼ}/((βⱼ₊₁−βⱼ)(βⱼ₊₂−βⱼ)L′), P₄^{iα(3−j)} → (−1)^{3−j}, I recomputed 1, 2, 1. VERIFIED.
- **§16.** Φ₂ = (e₁ + e₂)a𝒫 (16.17). The residues of (16.11) at s = −β₁ and s = −β₂ were recomputed; both equal −1/(β₁L′), so R₂\*R₂ⱼ = −1/L′. Also (pt₀)^{β₁} = −1 + O(L⁻⁸log L). VERIFIED.
- **§17.** Φ₃ = −(e₀ + e₁)a𝒫 (17.10). (pt₀)^{β₃} = −1 and (pt₀)^{β₂} = +1 (β₃ − β₁ = β₂). The identity 1∗µ∗χ∗χ∗υ∗1∗1 = ν holds at the level of Dirichlet series. VERIFIED.
- **Assembly.** Φ₁ + Φ₂ − Φ₃ = 3e₁ + 3e₂ + e₃ + e₀, hence c₃ = −i(3e₁ + 3e₂ + e₃ + e₀) + e₁\* + 2e₂\* + ǫ (18.1, l.5780). VERIFIED.

### A.2 The inputs, all displayed (CITED-READ; brackets checked on the page images)

- **f and g** (8.13)–(8.18), p.49: f_{jμ}(z) = (1 + i(b_μ − j)πz)e^{ib_μπz} and g_{jμ}(z) = A + (1 − A − iπCz)e^{−ib_μπz}. Here b₆ = 3/2, b₇ = 5/2, A = b_{j+1}b_{j+2}/b_μ², C = (b_{j+1}−b_μ)(b_{j+2}−b_μ)/b_μ.
  - These are F_{jμ}(P^z) and G_{jμ}(P^z) of Lemmas 8.2 and 8.4. I re-derived F and G as residues: double pole at βμ for F; poles at 0 and −βμ for G. VERIFIED.
- **e₂ⱼ, e₃ⱼ, e′₁ⱼ** (Lemma 15.1, p.86):
  - e₂ⱼ = (1 − 2j/5 + 8j/(25πi))e^{5πi/4} − 8j/(25πi)
  - e₃ⱼ = (1 − 2j/3 + j/(1.1205πi))e^{0.747πi} − j/(1.1205πi)
  - e′₁ⱼ = (1 − 2j/3 + j/(1.134πi))e^{0.756πi} − j/(1.134πi)
  - Re-derived from App. B's residues at s = 0 and s = β₇ (resp. β₆), l.6258–6280. Checks: 1.1205 = (9/4)(0.498), 1.134 = (9/4)(0.504), e^{0.756πi} = P₁^{β₆}, e^{0.747πi} = P₃^{β₆}, e^{1.25πi} = P₂^{β₇}. VERIFIED.
- **𝔢ⱼ** = (e₁ⱼ + ι₂e₂ⱼ)(ῑ₃e₃ⱼ + ῑ₄e₂ⱼ); e₁ⱼ = e′₁ⱼ − e″₁ⱼ; 𝔢′ⱼ and 𝔢″ⱼ as at l.5786–5787.
- **e₀** = (ϰ₁(1) + ι₂ϰ₂(1))(ῑ₃ϰ₃(1) + ῑ₄ϰ₄(1)) (17.4). The κ₄ reading is in §C.
- **e₁\*** = −πb\*(3e\*₁₁ + 6e\*₁₂ + 3e\*₁₃), with b\* = (1/0.504)∫₀^{0.004} z e^{3πiz/2}dz and e\*₁ⱼ = ∫₀^{0.496}(ῑ₃f_{j6}(0.498−z)/0.498 + ῑ₄f_{j7}(0.5−z)/0.5)dz (l.4115–4120, p.72).
  - The weights 3, 6, 3 are (Prop 7.1 weight ½, 2, 3/2) × (log P)βⱼ₊₁βⱼ₊₂/(πα) = 6, 3, 2. VERIFIED.
- **e₂\*** = (4/(0.504π))(−0.002ῑ₃/0.498 − 0.008ῑ₄ − 2πiῑ₄/250²) (l.4122–4124). The text file shows "2502"; the p.72 image shows 250². The first-order value of ∫f_{j7}(0.5−z)W_j dz is −0.004 − πi(0.004)², and πi(0.004)² = πi/250². VERIFIED.

### A.3 The recomputation (COMPUTED: `out/c3_check.py` → `out/c3_check.txt`; independent numpy re-implementation `out/xcheck_numpy.py`)

Calibration against the paper's own tables:

| constant | computed | paper |
|---|---|---|
| c11 | 3.6122616 | 3.61226 |
| c22 | 1.3221493 | 1.32215 |
| c33 | 3.6950726 | 3.69507 |
| c34, prefactor 1/((0.5)(0.498)π) | −0.452605 + 0.194742i | −0.4526 + 0.19474i |
| c34, printed prefactor 1/((0.504)(0.498)π) | −0.449013 + 0.193196i | (no match) |
| c12, from (8.21)–(8.22) | −0.457472 − 0.201383i | −0.45757 − 0.18179i (**not reproduced**) |

The printed (0.504) in (9.5)–(9.6) is therefore a misprint for log P₂/log P = 0.5, and c₂ = 6.987092. Track Z2a has been told about c12 (§A.5).

c₃ (CITED-READ formula, COMPUTED value):

| quantity | value |
|---|---|
| −i·3𝔢′₁, −i·3𝔢′₂, −i·𝔢′₃, −i·𝔢₀ | −1.29569+0.32445i, −1.64289−0.53212i, −2.22347−0.36494i, −1.87626+0.49163i |
| 2e₂\* | 0.047388+0.060676i |
| **c₃ by the paper's final formula** −i(3𝔢′₁+3𝔢′₂+𝔢′₃+𝔢₀)+2e₂\* (l.5793) | **−6.990926 − 0.020305i** |
| c₃ by (18.1) directly, e″₁ⱼ from App. B's proof | −6.990931 − 0.020312i |
| c₃ by (18.1) directly, e″₁ⱼ as displayed in Lemma 15.1 | −6.990998 − 0.020145i |
| c₃ with the two Ξ₁₅ window terms recomputed with exact W, W\* (§D, Lemmas 12.1/12.3) | −6.990922 − 0.080973i |
| paper (18.2) | Re c₃ < −6.9951 |

**Outcome (COMPUTED): Re c₃ = −6.99093 ± 10⁻⁵.** The spread comes from the paper's ǫ's and the exact-versus-linearised window terms. Re c₃ is not below −6.9951. The derivative of Re c₃ with respect to each ι component is at most 3.1 (finite differences, `c3_check.txt` §5). The ι of (2.26) are exact choices, not rounded outputs, so this sensitivity does not enter.

### A.4 What this does and does not show

- **(18.2) as printed is false on the displayed data (COMPUTED),** and it contradicts positivity together with (8.24) and the c₂ table (PROVED from the paper's statements; §0 item 2). Its companion bounds are uneven in the same way: (8.24) is tight (c₁ = 6.995450 against 6.9955), while (9.8) is loose by 0.0084.
- **The inequality the proof needs, (2.32) c₁ + c₂ + 2Re c₃ < 0.001, holds on the tabulated c₁ (COMPUTED).** The value is 6.995450 + 6.987092 + 2(−6.990926) = 0.000691. The error budget from the ǫ's is about ±1.5·10⁻⁴, so it stays below 0.001. The slack is 3·10⁻⁴ absolute, a relative cancellation of 2.2·10⁻⁵ against 13.98.
- **Stationarity test (COMPUTED, `out/c3_optim.{py,txt}`).** Q(ι) = c₁ + c₂ + 2Re c₃ is a positive-definite Hermitian form in ι. Its Hessian eigenvalues are 0.0129, 4.61, 8.06, each twice.
  - With the tabulated c₁₂: Q(paper's ι) = 0.000691 and min Q = 0.000555, at ι₂ = 0.9394 − 1.3745i, ι₃ = −1.00585 − 0.22759i, ι₄ = −0.68976 + 1.58987i. These are close to (2.26).
  - With the formula c₁₂: Q(paper's ι) = 0.0553 and min Q = 0.0249, at ι₂ = 0.93 + 0.14i, far from (2.26).
  - HEURISTIC inference: the author's ι were evidently optimised against a c₁₂ near the table value, and my c₃ agrees with the author's to roughly 10⁻³ in the gradient. The residual gradient at the paper's ι is 0.039, possibly from optimising before the final c₃. This inference is not used to fix any reading.
- **Consequence for the gate.** The contradiction stands or falls with c₁₂. The decisive check moves from l.5794 ("Direct calculation shows") to l.2744–2758 against l.2781.

### A.5 The c₁₂ item (Z2a's scope; flagged, not resolved here)

- (8.21)–(8.22) follow from (8.11) by x → P₂/x with P₁/P₂ = P^{0.004}T^{10}. I re-derived this (VERIFIED). F_{j7}(P₂/x)G_{j6}(P₁/x) becomes f_{j7}(z)g_{j6}(z+0.004), and F_{j6}(P₁/x)G_{j7}(P₂/x) becomes f_{j6}(z+0.004)g_{j7}(z). The same code reproduces the structurally identical c34 exactly.
- `out/c12_variants.{py,txt}` searched 243 variants: shift signs, ranges, prefactors, conjugation conventions. The closest misses the table by 2.4·10⁻³.
- **Two readings remain open:**
  1. The table is right and the printed (8.21)–(8.22) or (8.11) are not what the author computed. Then (2.32) holds on displayed data.
  2. The printed formulas are right. Then c₁ = 7.05010, (8.24) fails, and min over ι of Q is 0.0249 > 0.001, so (2.32) fails at every ι for these test functions. Whether the method could still close (Prop 2.5 needs (Q·K)^{1/2} < about 5 with K ≈ 2546, the "major contribution" of (2.33)) is HEURISTIC and outside scope.
- The page-50 definitions (c₁₂ = b₁₂ + b̄₂₁, c₂₁ = c̄₁₂) were checked on the image. Sent to wall9-Z2a on 2026-10-15.

## B. Lemmas 5.5–5.6 (priority target B)

- **Statements** (l.1427–1444, CITED-READ):
  - Lemma 5.5: "The function L(s, χ) has a simple real zero ρ̃ such that 1 − ρ̃ = O(L^{−2022}) and L(s, χ) has no other zeros in the region σ > 1 − 2L^{−1}, |t| < 2D."
  - Lemma 5.6: "For any primitive character θ(mod r) with r < T and θ ≠ χ, Σ_{p∼P} θ(p)p^{1+it} ≪ P exp{−L^{9/2}} if |t| ≤ D."
  - They are introduced by l.1427: "The next two lemmas are weaker forms of the Deuring-Heillbronn Phenomenon." Lemma 5.7 follows at l.1446 with no text between.
- **Search.** A grep of the whole text for "Lemma 5.5", "Lemma 5.6", "5.5 and 5.6", "(5.15)", "ρ̃", "Deuring", "Heil" gives these lines only: 51–57 (introduction), 1427–1444 (statements), 2005, 2458, 2533 (§7–8, Z2a), 4542, 4750–4752, 4915, 5217–5218 (§§14–16). There is no proof. The reference list has no Deuring, Heilbronn, Linnik or Bombieri item, and [7] Davenport is not cited at the lemmas. **Appendix B (l.6172–6391) proves only Lemma 15.1 and Lemma 17.1.** Appendix A proves Lemmas 8.3, 15.2, 15.3, 16.1, 16.2 (l.5875). Outcome: no proof or citation anywhere in the paper (CITED-READ, exhaustive grep).
- **Uses in scope.**
  - l.4542: Prop 14.1's non-main characters, 1 < r < D³, use Lemma 5.6. Note r < D³ < T.
  - l.4750–4752 and l.5217–5218: the Mellin integrals (15.8) and (16.4) "equal the residue at s = ρ̃", by Lemma 5.5; then ρ̃ → 1 by (5.15).
  - l.4915: the pole at ρ̃ − 1 of (15.16) is "an acceptable error".
  - Implicitly, every "in a way similar to the proof of Lemma 8.4": l.4903, 5063, 5328, 5497, and App. B l.6258 ("Lemma 8.1"). Lemma 8.4's proof uses Lemmas 5.5 and 5.6 (l.2533).
- **Can they be supplied?** PLAUSIBLE, with the technique named.
  - *Lemma 5.5, existence and size.* Under (A), Lemma 5.7 gives L′(1,χ) ≫ D/ϕ(D), and its proof does not use 5.5 or 5.6, so there is no circularity. With L″ ≪ L³ on |s − 1| ≤ 10α, Taylor gives L(1 − h, χ) < 0 for h = 2L(1,χ)/L′(1,χ). So a real zero exists in (1 − h, 1) with 1 − ρ̃ ≪ L(1,χ)/L′(1,χ) ≪ L^{−2022}. It is simple because L′(ρ̃) = L′(1) + O(L³·L^{−2022}) ≠ 0. VERIFIED modulo the standard L″ ≪ L³ (FROM MEMORY; partial summation with Pólya–Vinogradov).
  - *Lemma 5.5, the zero-free box.* This is classical Deuring–Heilbronn for the same character: other zeros satisfy 1 − β ≥ c·log(1/((1−ρ̃)L))/log(D(|t|+2)) ≥ c·2021 log L/(2L) > 2/L for large D and |t| < 2D. PLAUSIBLE (FROM MEMORY; e.g. Iwaniec–Kowalski ch. 5, BGTZ 2410.06082 explicit, CITED-READ by WALL-8).
  - *Lemma 5.6.* By Landau–Page with Q = T = exp(L^{1.1}), χ (conductor D < T, zero at 1 − O(L^{−2022})) is the only real primitive character of conductor < T with a zero beyond 1 − c/log T. Every θ ≠ χ then has the classical region 1 − β ≥ c/L^{1.1} for |t| ≤ D. The explicit formula on p ∼ P = exp(L⁹) (relative length L^{−68}) saves exp(−cL^{7.9}), far more than exp(−L^{9/2}). PLAUSIBLE (FROM MEMORY), and effective, because the exceptional character is χ itself.
  - **Printed bound.** Σ_{p∼P}θ(p)p^{1+it} has trivial size P²L^{−77}, so "≪ P exp{−L^{9/2}}" claims more than a prime sum can save. The use at l.2005–2008 gives "(hr/l)P²D^{−c}", which needs P²exp(−L^{9/2}). Read as a misprint for P² (HEURISTIC inference from the use).
- **Do the uses pin the constants? (Z2-3)** No.
  - Lemma 5.6 is used at l.2005–2008 and l.4542 only to get P²D^{−c}, i.e. a saving of D^{−c} = exp(−cL), for 1 < r < D or 1 < r < D³.
  - Lemma 5.5 is used for the box σ > 1 − 2/L, |t| < 2D: contour shifts to Re(1+s) = 1 − 1/L for |t| ≤ D in Lemma 8.2 (l.2449–2456), and residues at ρ̃ in (15.8) and (16.4).
  - The constants 2/L and exp(−L^{9/2}) are therefore not pinned by any use. T = exp(L^{1.1}) enters only as the range bound r < T, of which the uses need r < D³.
- **Comparison with explicit Deuring–Heilbronn (BGTZ arXiv:2410.06082v3, Cor. 1.1, CITED-READ at `wall7/R/refs/bgtz_deuring_heilbronn_2410.06082.txt` l.33–49).** For q > 400000 and β₁ > 1 − 1/(10 log q), any other zero ρ = β + iγ of L_q(s) with β > 1/2 and |γ| ≤ T satisfies β < 1 − log(c₄/((1−β₁)M))/M, where M = 10 log q + log T + 107 and c₄ = 1/16. At Zhang's scales (COMPUTED, exponent level):
  - **Lemma 5.5:** q = D, T = 2D, M = 11L + 108. With 1 − ρ̃ ≤ C·L^{−2022}, the repulsion is 1 − β ≥ (2022 log L − log(16·C·M))/M ≈ 184·log L/L. Zhang needs 2/L, so BGTZ delivers it, effectively, for every L with 2021 log L > 22 + o(1).
  - **Lemma 5.6:** q = Dr with r < T, M ≈ 10L^{1.1}. The product L_q contains both θ and the character induced by χ, so the repulsion for θ's zeros is ≈ 202·log L/L^{1.1}. With height D^A, the explicit formula on p ∼ P gives a saving of P^{−(1−β)} = exp(−202·L^{7.9}log L) plus a truncation error of D^{−A}: this beats the needed D^{−c} (PLAUSIBLE; the explicit-formula step is FROM MEMORY).
  - The printed exp(−L^{9/2}) with constant 1 would need zeros controlled up to height about exp(L^{4.5}), beyond BGTZ's T. It is not needed by the uses.
- **Status.** NOT VERIFIED in the paper (no proof, no citation). PLAUSIBLE from the literature as above. Neither lemma assumes L(1,χ) large or Theorem 2's region, so there is no circularity.

## C. The broken references of §§11–12 (Tao's list) and κ₄ (priority target C)

| line | printed | intended target: CONJECTURED (Z2-4), with content evidence | status of the step |
|---|---|---|---|
| 3521 | "By (5) and (5)" | (4.2) and (4.3), the two-sided tails of the smooth cutoff g (l.899–902): for n ≤ P^{0.5}η₋ every g(P^z/n), z ≥ 0.5, is 1 + O(exp(−L^{30}L^{−20})), so g̃₁(n) = −1 + 1 + O(ε); for n ≥ P^{0.504}η₊ every g ≈ 0 | **Yes**, VERIFIED. The tails are summable: ε·P^{0.26} = exp(−cL^{10} + 0.26L⁹) → 0 |
| 3609, 3702 (§11); 3761 (§12) | "(8.25) and (8.26)" | No equation exists; §8 ends at (8.24). From the uses, it must be an **upper bound for the discrete mean** Σ_{ψ∈Ψ₁}Σ_ρ C\*\|Σ_n c(n)χψ(n)n^{−ρ}\|²ω(ρ) for coefficients supported on thin windows (log-width L^{−10}): \|c\| ≪ L^{−10} (l.3609), \|c\| ≪ 1 near P^{0.5} (l.3759, 3761), and the E₂ of Lemma 11.2 (l.3702). Route: Lemma 8.1 + Prop 7.1 with a₁ = a₂ = c, then a bound on S_j(c, c̄) | **No: nothing in the text supplies it.** The sketch at l.3762–3778 bounds only Σ_d d⁻¹(Σ_l t(dl)/l)² ≪ L^{−10}. It omits the weights λ₀ⱼ(dr)/ϕ(r) and ξ₀ⱼ(n;d,r), and the size of ξ₀ⱼ. Revision 3 withdraws my earlier τ₄-type estimate (L^{17}): it used the crude bound \|ξ₀ⱼ\| ≤ τ₄. The prime values satisfy \|ξ₀ⱼ(q)\| ≤ 3 and tend to 1 for log q ≪ log P (COMPUTED from l.1677–1690, `out/kappa4_eig.txt`). So an absolute-value route with Shiu's short-interval bound is PLAUSIBLE (Z2a's sketch: S_j ≪ L^{−30+ε}; uniformity in d, r unchecked). χ-twisted cancellation is the alternative route. NOT VERIFIED |
| 3794 | "By (4) and (4)" | (4.2), (4.3), as above | **Yes**, VERIFIED |
| 3798 | "similar to the proof of (10.)" | A §10 g-integral evaluation; no unique label can be named. The claim at l.3799–3801 can be checked directly. For n = P^uDt₀ with u ∈ (0.496, 0.5) away from the ends by L^{−19}: g(P^{0.5−u}) = 1 + O(ε) and g(P^{z−u}) = 1_{z>u} + O(ε), so ∫_{0.496}^{0.5}(…)dz = u − 0.496 = log n/log P − α̃ − 0.496 | **Yes**, VERIFIED directly |
| 3912 | "By (4) and (4)" | (4.2), (4.3): sharp l-range → g-cutoffs, claimed error O(L^{−15}) | Partly. Replacing the sharp cutoff at P₂″ (where κ₁₃ ≠ 0) by g costs a Gaussian layer of log-width ≈ L^{−15}. Whether absolute values give O(L^{−15}) depends on the Shiu-type mean of \|ξⱼ\| over a layer of log-width L^{−15}; this was not checked (see the (8.25) row). **NOT VERIFIED** (the O(L^{−15}) claim was not checked; PLAUSIBLE route) |
| 3961–3962 | "The proof of (12.11) is similar to that of ." | Most likely Lemma 12.1's second case (κ₁₃ ≪ α₁ on P₁″/T ≤ n ≤ P₁″T, l.3858) or (12.10)'s proof. Also, (12.11)'s hypothesis is written for "n" where dr is meant | **No proof given.** NOT VERIFIED. The window has log-width L^{1.1}/L⁹, so o(α) is PLAUSIBLE |
| 5732 | "by Lemma 15.1 (see (15.))" | (15.21) with Lemma 15.1. The identification κ̄₂(m) = µ(m)ϱ₁(m) for squarefree m is VERIFIED: κ₂ (plain κ, §16) has series ζ(s+β₁)/ζ(s), so κ̄₂(q) = q^{β₁} − 1 = −ϱ₁(q). The replacement µ ↔ χ on (m,Q) = 1 is (B.1)'s argument | **NOT VERIFIED**: the error term "+ O" at l.5734 is empty, and the target of "(15.)" is only CONJECTURED. PLAUSIBLE modulo (B.1) |
| 5781 | "In view of (15.)" | Lemma 15.1's e₁ⱼ = e′₁ⱼ − e″₁ⱼ (l.4998) | Yes. The decomposition 𝔢ⱼ = 𝔢′ⱼ − 𝔢″ⱼ is bilinearity. VERIFIED |
| 6381–6382 | "similar to the proof of, … the integral (14)" | "(14)" = the unnumbered display at l.6335–6340. "the proof of" most likely Lemma 5.7 (same residue at 0 of ζ(1+s)L(1+s,χ)·…, with (A)) | **Yes.** Lemma 17.1 VERIFIED: the Euler factors for χ(p) = 1, −1, 0 were checked; residue = L′(1,χ)²∏(1−p⁻²)∏_{p\|D}(1+1/p)⁻¹ = a; the L(1,χ)-terms are ≪ L^{−2022}L^{c} |
| 5591, 5597, 5601 | κ₄ ("varkappa_4", p.96) | **ϰ₂**, the mollifier weight of (8.6). The coefficients of B = (H₁₄ + ι₂H₁₂)H₂, H₂ = ῑ₃H₁₃ + ῑ₄H₁₂ (12.2, 2.27), are χ(ϰ₁ + ι₂ϰ₂) ∗ χ(ῑ₃ϰ₃ + ῑ₄ϰ₂). Lemma 15.1's second factor (ῑ₃e₃ⱼ + ῑ₄e₂ⱼ) uses the ϰ₂-sum e₂ⱼ in that slot. In the PDF, ϰ (varkappa: the mollifier) and κ (§15 κ₁, §16 κ₂, other functions) are different glyphs, which explains the new symbol | CONJECTURED. The evidence is structural, as above, plus **positivity**, which is independent of the claimed inequality. Ξ₁ = Σ C\*\|H₁ + ZH₂\|²ω ≥ 0 for every ι by Lemma 2.3. Every reading other than ϰ₂ violates this: min over ι of Q(1, ι) = −35.21 (ϰ₁(1)), −29.60 (ϰ₃(1)), −3.26 (1), −0.67 (0), against +0.00056 for ϰ₂ (COMPUTED, `out/kappa4_eig.txt`; Z2a found the same with its own code). For reference only: with κ₄ := ϰ₂, Q = 0.00069; with ϰ₁(1), ϰ₃(1), 1 or 0 in that slot, Q = 9.02, 9.27, 15.3, 9.01 (COMPUTED, `c3_optim.txt`) |

Further missing or wrong targets in scope, not in Tao's list or the first pass:

- **"(12.7)" (l.3823).** No label (12.7) exists. Target: (12.6) or the unnumbered H̃₁₅ display (l.3784–3790). Target CONJECTURED. The deduction is VERIFIED conditionally on (12.6) and (12.8): Cauchy–Schwarz with C\* ≥ 0, \|Z\| = 1 and Ξ₁₂ ≪ a𝒫 gives Ξ₁₅ = Σ C\*H̄₁₆H₂ω + o(a𝒫). The step as a whole stays **NOT VERIFIED**, because (12.6) and (12.8) rest on the unresolved "(8.25)/(8.26)".
- **"similar to the proof of," (l.6311), in (B.3)'s proof.** Missing target, CONJECTURED to be the µ = 2 case just above. The claimed result was VERIFIED directly: the residue at s = 0 was recomputed, and the bracket vanishes at s = β₆, so there is no second pole. VERIFIED.
- **§11, Lemma 11.1's proof (Z2a's lines, needed for §12).**
  - "(6.2)", "(6.3)" (l.3555–3563, 3574–3580) and "(5.2) and (5.3)" (l.3590) point at existing but wrong equations. All mean (4.2)/(4.3).
  - "T^{0.502}η₊" (l.3550) is P^{0.502}η₊.
  - In the second case (l.3574–3577), "∫_{0.502}^{2u−0.504} g = 2u − 1.006 + O(ε)" should be ≪ ε, since z < u there. (11.2) still holds: g̃₁(y) = 500(0.504 − u) = f̃(u). VERIFIED.

## D. Ledger of §§12–17 and Appendix B (every lemma / proposition / displayed estimate in scope)

| item (lines) | inputs | status |
|---|---|---|
| (12.1)–(12.5) split (3707–3723) | (8.5) | VERIFIED (algebra) |
| κ₁₂ = ϰ₁ off the windows (3727–3759) | (4.2)–(4.3) | VERIFIED: for P^{0.5}η₊ < n < P₁η₋, (1/0.504)∫_{0.5}^{0.504}(g(P^z/n) − g(P^{0.5}/n))dz = 1 − log n/log P₁ |
| (12.6) (3739) | "(8.25)/(8.26)", sketch 3762–3778 | NOT VERIFIED (missing lemma; §C) |
| H̃₁₅ dual form (3781–3790) | Lemma 11.2 with s + β₆ | VERIFIED formally: z ∈ [0.5, 0.504] ↦ 1 − z ∈ [0.496, 0.5] and the sign check out |
| (12.8) (3806) | "similar to Prop 2.6" | NOT VERIFIED (inherits §11's (8.25)/(8.26)) |
| (12.9) (3831) | Lemma 8.1; a₁₅ = χκ₁₃ supported < P₂″ ≪ PT⁻² | VERIFIED (application) |
| Lemma 12.1 (3842–3879) | Lemma 5.8, Pólya–Vinogradov | Main term VERIFIED: the l-sums are ≈ L′(β₆−βⱼ) and −L′, giving (d/P₁″)^{−β₆}(−1 + (β₆−βⱼ)log(d/P₁″)). **The claim \|ǫ₁ⱼ\| < 10⁻⁵ is false pointwise**: max 2.96·10⁻⁴, 5.9·10⁻⁵, 1.78·10⁻⁴ for j = 1, 2, 3 (COMPUTED); the integrated effect is ≤ 10⁻⁶ |
| Lemma 12.2, (12.10) (3884–3962) | Lemmas 8.2, 8.4, 5.8 | VERIFIED: residue sum (P₂″^{β₆−w} − P₁″^{β₆−w})/(β₆−w), ∂_w ⇒ b\*. The O-term is printed without an argument; (12.11) has no proof (§C) |
| Lemma 12.3 (3963–4024) | as 12.2 | Residue algebra VERIFIED. **\|ǫ₂ⱼ\| < 10⁻⁵ is false pointwise**: max 6.5·10⁻⁴, 4.1·10⁻⁴, 1.8·10⁻⁴ (COMPUTED, exact W from the proof's own expression) |
| (12.12) (4039–4054) | Lemma 12.2, (8.10), Σ\|χ\|λ/ϕ asymptotic | VERIFIED: gives e₁\* with weights 3, 6, 3 |
| (12.13)–(12.14) (4056–4108) | linearisations | VERIFIED as COMPUTED: exact integrals ∫f_{j6}W = −0.0020010…−0.0020003 against the paper's −0.002 ± 10⁻⁶; ∫f_{j7}W = −0.0040015 − 5.034·10⁻⁵i (j = 1) against −0.004 − πi/250² = −0.004 − 5.027·10⁻⁵i; e₂\* moves by 4.4·10⁻⁶. Misprint: "f_{j6}" for f_{j7} at l.4101 |
| Θ₁(a₁₅, a₂₂), (12.16) (4126–4176) | Lemma 12.1, Lemma 8.4 | Structure VERIFIED. Stray display at l.4145–4149 (a garbled copy of the b\* term; the second sum is evaluated twice). **Value = ē₂\*, not e₂\*** (COMPUTED 0.0236929 − 0.0303347i against conj e₂\* = 0.0236940 − 0.0303378i). Harmless: only Re c₃ enters. "S₁(a₁₅, a₂₃)" misprint |
| (12.17) (4180) | | VERIFIED in real part |
| (13.1)–(13.7) (4188–4250) | Lemmas 5.1, 5.2, 6.1, 4.8, FE | VERIFIED (§A.1). L(1−ρ−β₃, ψ̄) = conj L(ρ+β₃, ψ) on the line (the bar is lost in the text) |
| (13.11) E = o(𝒫) (4262–4282) | Cauchy, Prop 7.1, Lemmas 5.9, 6.1, 3.3 | PLAUSIBLE (one example shown; mean-square with (2.34)) |
| Prop 14.1 (4303–4548) | Gauss sums, reciprocity, Lemma 5.3, 5.4, 5.6, large sieve | VERIFIED: Σ_ψ τ(χψ̄)ψ(m)ψ̄(n) = τ(χ)χ(p)(p−1)e(m·\overline{Dn}/p); \overline{a}/b + \overline{b}/a ≡ 1/(ab) (mod 1); τ(principal mod Dk) = µ(Dk); τ(χ induced mod Dk) = µ(k)χ(k)τ(χ); χ(−1)τ(χ)² = D. The non-main θ (14.8) and (14.6) are sketched by reference to Prop 7.1: PLAUSIBLE. Proved only for β = 0 ("almost identical") |
| (15.3)–(15.5) (4566–4688) | Lemma 8.1 analogue, (7.3) analogue | (15.4) VERIFIED in outline: the diagonal n = Dm vanishes because b(n)χ(n) = 0 when D \| n. The rest PLAUSIBLE |
| (15.7)–(15.17) (4699–4919) | Prop 14.1, Lemma 5.5, Mellin, Lemma 5.4 | Residue at ρ̃ then ρ̃ → 1: VERIFIED in size, (Dpk/l₂)^{ρ̃−1} = 1 + O(L^{−2022}L⁹). Needs Lemma 5.5 and a bound for 1/L(s,χ) in its zero-free box (standard, unstated): PLAUSIBLE. Contour error T^{−2/L} = exp(−2L^{0.1}) beats the stated α^{100}-type errors only for very large D, which is acceptable for an effective "D sufficiently large" (COMPUTED order of magnitude) |
| (15.18)–(15.23), Lemma 15.3 (l.5038–5049) | multiplicativity; Rankin; Lemmas 15.2–15.3 (App. A) | **Lemma 15.3 is false as stated** (found by Z2a, Z2a.md §2.6; local algebra re-checked here, VERIFIED). By (15.21), ϖ₁ⱼ(q) = χ(q) + q^{βⱼ} for q > D⁴, so the q-coefficient of U₁ⱼ is 2χ(q)(q^{βⱼ} − 1), not O(q^{−2σ}). Hence U₁ⱼ = (L(s−βⱼ,χ)/L(s,χ))²V(s), which has a double pole at ρ̃ under (A) and is neither analytic nor bounded near s = 1. The statement also writes "U₂ⱼ(1)" for U₁ⱼ(1). **Downstream (HEURISTIC sketch, agreeing with Z2a):** the integrand ζ(1+s)²L(1+s,χ)²U₁ⱼ(1+s) = ζ(1+s)²L(1+s−βⱼ,χ)²V(1+s) is analytic except at s = 0. Its residue there is L′²V(1)(1 + O(βⱼ log T)) = L′²V(1)(1 + O(L^{−7.9})), so (15.23) survives if V(1) equals the displayed product (Z2a: checked at α = 0, `out/appA_local.txt`). NOT VERIFIED as written; PLAUSIBLE after repair |
| R₁\*R₁ⱼ = 1, 2, 1; (15.24) (5088–5102) | Lemma 5.8 | VERIFIED |
| Lemma 15.1 (4980–5005) / App. B (6173–6325) | (B.1), (B.2), residues | Single-factor sums VERIFIED (residues recomputed; §A.2). The product 𝔢ⱼ = (…)(…) assumes Σ over n = n′n″ factorises on (n,Q) = 1 (cross terms need common primes ≥ D⁴); not argued in App. B; PLAUSIBLE. **Printed e″₁ⱼ ≠ the proof's last line** (§E) |
| (B.1) (6178–6206) | χ = µ ∗ ν; Lemma "3.2" | VERIFIED with **Lemma 3.1** instead: ν ≤ ν² and Σ_{D⁴<h≤P²}ν²/h ≪ L^{−2011}, times (log P)² = L^{18}, gives L^{−1993} ≪ L⁻⁸. Lemma 3.2's range D⁴…D⁸ does not cover h < P |
| (B.2) (6207–6227) | ϱⱼ(q) ≪ α log q | VERIFIED: ∏_{q<P}(1 + 3α log q/q) ≤ e^{3π}; Σ_{q<D⁴} α log q/q ≈ 4πL^{−8} |
| (B.3) (6285–6325) | Mellin | Proof VERIFIED to its last line; the displayed RHS is inconsistent with it (§E). "P^{12}" means P^{1/2} (p.108 image) |
| Φ₂: (16.1)–(16.17) (5106–5527), Lemma 16.2 (l.5472–5482) | Prop 14.1, Lemma 5.5, Lemmas 16.1–16.2 (App. A) | I₃⁻ ≪ ε VERIFIED in exponents: (PT⁻¹/(Dpt₀))^{L⁹} → 0. Residues and signs VERIFIED (§A.1). **Lemma 16.2 is false as stated** (Z2a; re-checked here). The q-coefficient of U₂ⱼ is (1 + 2χ(q))(q^{βⱼ} − 1), so ζ³L³U₂ⱼ = ζ(s)²L(s,χ)ζ(s−βⱼ)L(s−βⱼ,χ)²V(s) (HEURISTIC, local factors to first order). Compared with Z2a's sketch, that integrand **also has a simple pole at s = βⱼ** (from ζ(1+s−βⱼ)). Its residue carries L(1,χ)² ≪ L^{−4044} and is negligible. The s = 0 residue is L′³V(1)(1 + O(L^{−7.9})), so (16.16) survives on this sketch. NOT VERIFIED as written; PLAUSIBLE after repair. The innermost-sum claim "1 + O(1/L⁷)" (ϱ₂ⱼ(q) ≪ α₁ + ν(q), q^{βⱼ} − 1 ≪ L^{−7.9}) is PLAUSIBLE. Typos: "(16,5)" at l.5340; 𝔭 (Lemma 16.1) clashes with the prime p |
| Φ₃: (17.1)–(17.10) (5531–5767) | orthogonality, Lemma 17.1 | Off-diagonal m ≠ n: m ≡ n (mod p), n < D⁴ forces \|log(m/n)\| ≥ log(p/D⁴), killed by exp(−L₂²log²): VERIFIED. "A detailed analysis shows" (l.5594: κ₂(n₁) → δ, ϰ's → 𝔢₀, g̃ → 1): NOT VERIFIED (not given); the replacements are of relative size L⁻⁸ per prime (HEURISTIC). The I₄⁻ part: χτ₂ ∗ ν₁\* has series L²·ζ²/(ζL) = ζL ⇒ ν: VERIFIED. "I₃±" for I₄± (l.5623, 5638, 5652, 5760) are misprints |
| (18.1) (5777–5780) | (12.17), (13.7), (15.24), (16.17), (17.10) | VERIFIED |
| identity l.5790 "i(3𝔢″₁+3𝔢″₂+𝔢″₃) + e₁\* = ǫ" | e″ (App. B form = −ijπb\*) | COMPUTED: residual 9.1·10⁻⁶ (just inside \|ǫ\| < 10⁻⁵) with App. B's e″; 1.76·10⁻⁴ with Lemma 15.1's display. The "theoretical interpretation" is approximate: e\*₁ⱼ − (ῑ₃e₃ⱼ + ῑ₄e₂ⱼ) ≈ 0.0093 + 0.0120i for each j, and it is suppressed only by b\* = 1.6·10⁻⁵ |
| (18.2) (5794–5795) | | **NOT REPRODUCED**: Re c₃ = −6.990926 (COMPUTED); inconsistent with positivity + (8.24) + c₂ table (PROVED from the paper's statements) |
| (2.32) at l.5796–5798 | (8.24), (9.8), (18.2) | The printed derivation is invalid (it uses (18.2)). The inequality itself holds on the displayed data with the tabulated c₁₂: 0.000691 (COMPUTED); fails with the formula c₁₂: 0.0553 |
| (2.33) proof (5801–5870) | §§8, 10 | Arithmetic VERIFIED (first pass). "minor contribution" of βⱼ log and Y₁ⱼ: PLAUSIBLE, not computed here |

## E. Two located internal disagreements of the text (COMPUTED; neither is a gap in the argument)

1. **e″₁ⱼ.** The display in Lemma 15.1 (l.5003–5005), repeated as the RHS of (B.3), gives (j/0.756)∫₀^{0.004}(e^{(3/2)(0.504−z)πi} − e^{(3/4)πi})dz. The proof's last line (l.6320–6325, p.108) gives (1/0.504)(βⱼ/β₆)∫_{0.5}^{0.504}(P^{β₆(0.504−z)} − P^{0.004β₆})dz = −ijπb\*. These differ by a phase rotation of about e^{−πi/4}, with equal modulus up to 1%.
   - The proof's form is right. It is the residue at s = 0 (the bracket kills s = β₆). It also equals, by integration by parts, the direct estimate −βⱼ(log P)/0.504·∫₀^{0.004}v e^{1.5πiv}dv from the mean density 1/ζ(1−βⱼ) ≈ −βⱼ of ϱⱼ.
   - It is the version that makes l.5790's identity hold. The final c₃ formula does not use e″, so Re c₃ is unaffected (A.3).
2. **(12.16)'s right side is a·ē₂\*, not a·e₂\*.** First order gives −0.004 + πi/250² for the g-integral against −0.004 − πi/250² for the f-integral, with ι₃, ι₄ in place of ῑ₃, ῑ₄. Only Im Ξ₁₅ changes. So Ξ₁₅ = (e₁\* + 2Re e₂\* + ǫ)a𝒫, and Re c₃ is unchanged to 10⁻⁶.

## F. Hazards (brief's list)

- **Circularity:** not located. (A) enters §§12–17 only through Lemma 3.1 (via (B.1) and Lemma 17.1), Lemma 5.5 (residues at ρ̃), Lemma 5.6 (Prop 14.1), Lemma 5.8 (main terms), and Lemma 5.7 (a ≫ 1). Lemma 5.7's proof uses neither 5.5 nor 5.6. Nothing assumes L(1,χ) large or Theorem 2.
- **Quantifier swaps:** not located. Every Σ over Ψ₁ is extended to Ψ "similar to (7.3)" (Hölder with \|Ψ₂\| ≪ 𝒫L^{−739}), with the same lengths ≤ PT⁻² as in (7.2)/(14.2). One discrete mean over zeros becomes a contour integral via Lemma 8.1's rectangle (Prop 2.2), pointwise in ψ ∈ Ψ₁.
- **Uniformity in D and in p ~ P:** not located. Every constant of c₃ is the D → ∞ limit:
  - P₂^{β₇} = e^{1.25πi(1 − 20L^{1.1}/L⁹)} → e^{1.25πi}
  - (pt₀)^{β_k} = (−1)^k(1 + O(L⁻⁸log L)), uniform in p ~ P since log p = L⁹ + O(L^{−68})
  - α̃ = log(Dt₀)/log P ≈ L⁻⁸ → 0
  - c′αL → 0
  The undefined α₁ (§C) must be a quantity → 0 at least as slowly as L⁻⁸log L (from (pt₀)^{β₃} = −1 + O(α₁), l.1936). Its use as an error term is consistent with that.
- **Exponent bookkeeping:** the checks are in §D. One point to note: contour errors of size T^{−c/L} = exp(−cL^{0.1}) (§§15–16) are o(1) only as D → ∞ with effective but astronomically large thresholds. This is compatible with "D sufficiently large and effectively computable" (l.131–132) and is not a gap.

## G. Chain rows (format of `../out/chain.md`; numbering #40 onward; Z2a holds #23–#39)

| # | step (paper location) | statement | which clause / input enters | status |
|---|---|---|---|---|
| 40 | §12 (12.1)–(12.5), (12.9) (l.3707–3831) | Ξ₁₃ = Ξ₁₄ + Ξ₁₅; Ξ₁₅ reduced to Θ₁(a₁₂,a₂₅) + Θ₁(a₁₅,a₂₂) | split of H₁₁ at P^{1/2}; Lemma 11.2 with s + β₆ (FE of χψ) | split, dual form, (12.9) VERIFIED; (12.6), (12.8) NOT VERIFIED (rest on the non-existent (8.25)/(8.26); sketch omits ξ₀ⱼ weights) |
| 41 | Lemmas 12.1–12.3 (l.3842–4024) | window sums of κ₁₃ against χ and χξⱼ | Lemmas 5.8, 8.2, 8.4 (hence 5.5–5.6) | main terms VERIFIED; pointwise \|ǫ\| < 10⁻⁵ FALSE (max 6.5·10⁻⁴, COMPUTED), integrated effect ≤ 1.5·10⁻⁶; (12.11) unproved (missing reference l.3961–62) |
| 42 | (12.12)–(12.17) (l.4039–4180) | Ξ₁₅ = (e₁\* + 2e₂\* + ǫ)a𝒫 | Prop 7.1 weights; (8.13)–(8.18) | e₁\*, e₂\* derivation VERIFIED; e₂\* COMPUTED (exact W moves it 4.4·10⁻⁶); (12.16) is ē₂\* (Im only); misprints l.4101, 4145–4149, 4176 |
| 43 | §13 (13.1)–(13.11) (l.4186–4282) | Ξ₁₄ = −i(Φ₁ + Φ₂ − Φ₃) + o(𝒫) | Lemmas 5.1, 5.2, 6.1, 4.8; β₃ − β₂ = β₁, β₁ + β₂ = β₃ | algebra and signs VERIFIED; (13.11) PLAUSIBLE |
| 44 | Prop 14.1 (l.4285–4548) | second mean-value formula: (1/ϕ(D))Σ_p(pt₀)^β Σ … ∆(l/Dpk) | Gauss sums, reciprocity, χ-induced characters mod Dk; Lemma 5.6 (r < D³), large sieve | main-term identities VERIFIED; non-main characters PLAUSIBLE (sketch "similar to Prop 7.1") |
| 45 | §15 (l.4551–5102), Lemma 15.1 | Φ₁ = (𝔢₁ + 2𝔢₂ + 𝔢₃)a𝒫 | Lemma 5.5 (residue at ρ̃), Lemmas 15.2–15.3 (App. A), App. B | R₁\*R₁ⱼ = 1, 2, 1 VERIFIED; Lemma 15.1 factors VERIFIED (residues), product PLAUSIBLE; App. A not re-checked |
| 46 | §16 (l.5105–5527) | Φ₂ = (𝔢₁ + 𝔢₂)a𝒫 | Lemma 5.5; Lemmas 16.1–16.2 (App. A); (pt₀)^{β₁} = −1 | residues R₂ⱼ = −1/(β₁L′) and signs VERIFIED; I₃⁻ ≪ ε VERIFIED; rest PLAUSIBLE |
| 47 | §17 (l.5530–5767), Lemma 17.1 | Φ₃ = −(𝔢₀ + 𝔢₁)a𝒫 | diagonal over ψ mod p; ν = 1∗µ∗χ∗χ∗υ∗1∗1; κ₄ := ϰ₂ | diagonal and Dirichlet-series identities VERIFIED; "detailed analysis" (l.5594) NOT VERIFIED; Lemma 17.1 VERIFIED; κ₄ = ϰ₂ CONJECTURED on structural evidence (Q ≈ 9–15 for other readings: consistency observation only) |
| 48 | (18.1) (l.5777–5793) | c₃ = −i(3𝔢₁+3𝔢₂+𝔢₃+𝔢₀) + e₁\* + 2e₂\* + ǫ; identity i(3𝔢″₁+3𝔢″₂+𝔢″₃) + e₁\* = ǫ | (12.17), (13.7), (15.24), (16.17), (17.10) | bookkeeping VERIFIED; identity COMPUTED to 9.1·10⁻⁶ with App. B's e″ (1.8·10⁻⁴ with Lemma 15.1's display) |
| 49 | (18.2) (l.5794–5795) | Re c₃ < −6.9951 | all inputs displayed (A.2) | **NOT REPRODUCED**: COMPUTED Re c₃ = −6.990926 (two independent codes, calibrated on c11, c22, c33, c34). PROVED from the paper's statements: (18.2) + (8.24) + c₂ table + Lemma 2.3 are mutually inconsistent (sum would be < −0.0076) |
| 50 | (2.32) (statement l.505–510; derivation l.5796–5800) | c₁ + c₂ + 2Re c₃ < 0.001 | (8.24) c₁, (9.8) c₂, (18.2) | the printed derivation is invalid (uses (18.2)); the inequality holds on displayed data with the TABULATED c₁₂: 0.000691 (COMPUTED); fails with the c₁₂ of the printed (8.21)–(8.22): 0.0553, min over ι 0.0249. Decisive item: l.2744–2758 against l.2781 (§8, Z2a) |
| 51 | (8.21)–(8.22) against l.2781 (cross-check, Z2a's scope) | c₁₂ formula −0.457472 − 0.201383i; table −0.45757 − 0.18179i | f, g of (8.13)–(8.18), validated by c11, c22, c33, c34 | COMPUTED inconsistency; 243 variants, none matches (closest 2.4·10⁻³); the paper's ι are near-optimal only for the tabulated value. The written argument does not establish (8.24) either way. Z2a's rescue test (CITED; COMPUTED by Z2a) finds no ι that closes Prop 2.5 under the printed formulas. Label for the merge: Z2a proposes "gap located at l.2781 → (8.24)"; Z2b does not object |
| 52 | (9.5)–(9.6) prefactor (Z2a's scope, cross-check) | printed 1/((0.504)(0.498)π) | | misprint for 1/((0.5)(0.498)π): only the latter reproduces the tabulated c34 (COMPUTED) |
| 53 | Lemmas 5.5–5.6 (l.1427–1444) | Siegel zero exists, is simple, repels; prime sums of other characters save exp(−L^{9/2}) | Deuring–Heilbronn, Landau–Page | NO PROOF OR CITATION ANYWHERE (exhaustive grep; App. B proves only 15.1, 17.1). PLAUSIBLE: 5.5 from Lemma 5.7 + L″ ≪ L³ + classical DH; 5.6 from Landau–Page at Q = T + classical ZFR. Printed "P exp" should be P² exp (from the use at l.2005–2008) |
| 54 | App. B (B.1)–(B.3) (l.6173–6325) | Lemma 15.1's single sums | Lemma 3.1 (cited as 3.2) | (B.1), (B.2) VERIFIED (with Lemma 3.1); (B.3) proof VERIFIED to its last line; the displayed RHS of (B.3)/Lemma 15.1's e″₁ⱼ disagrees with it (§E); missing reference l.6311 |
| 55 | Lemma 17.1 (l.6326–6391) | Σ_{n<D⁴}ν(n)²/n = a + o(1) | Lemma 3.1; Euler product; (A) | VERIFIED; "(14)" and the missing reference at l.6381–6382 resolved (§C) |

## J. Coverage record (Z2-1)

Line ranges are of the text extraction (md5 d80a0a5f…). Page numbers are the paper's; a page-number line at l.N is the footer of that page.

| section | lines | pages | status | notes |
|---|---|---|---|---|
| §1 Introduction | 49–108 | 1–3 | AT NAMED PLACES (51–57, 86–102) | first pass read it in full |
| §2 Notation and outline | 109–550 | 3–11 | **LINE BY LINE** (context) | defines Ξ₁*, H, J, ι, a |
| §3 The set Ψ₁ | 551–774 | 11–16 | NOT READ by Z2b | first pass |
| §4 Zeros in Ω | 775–1177 | 16–23 | AT NAMED PLACES (776–967, 1160–1177) | g, (4.1)–(4.3), Lemma 4.4, Lemma 4.8 |
| §5 Analytic lemmas | 1178–1526 | 24–30 | **LINE BY LINE** | includes Lemmas 5.5–5.6 |
| §6 Approximate formula | 1527–1653 | 30–32 | **LINE BY LINE** | |
| §7 Mean value I | 1654–2262 | 32–41 | AT NAMED PLACES (1654–1768, 1925–2030, grep of labels) | Z2a's |
| §8 Ξ₁₁ | 2263–2788 | 42–50 | **LINE BY LINE** (calibration) | Z2a's; page images 49–50 |
| §9 Ξ₁₂ | 2789–2896 | 51–52 | **LINE BY LINE** (calibration) | Z2a's; page images 51–52 |
| §10 Prop 2.4 | 2897–3493 | 52–61 | AT NAMED PLACES (2895–2935; label grep) | Z2a's |
| §11 Prop 2.6 | 3494–3705 | 62–65 | **LINE BY LINE** | Z2a's; read for §12's dependencies |
| **§12 Ξ₁₅** | **3706–4185** | **66–73** | **LINE BY LINE** | page images 71–73 |
| **§13 Ξ₁₄** | **4186–4284** | **74–75** | **LINE BY LINE** | |
| **§14 Mean value II** | **4285–4550** | **76–79** | **LINE BY LINE** | |
| **§15 Φ₁** | **4551–5104** | **79–88** | **LINE BY LINE** | page image 86 |
| **§16 Φ₂** | **5105–5529** | **88–95** | **LINE BY LINE** | |
| **§17 Φ₃** | **5530–5771** | **95–99** | **LINE BY LINE** | page image 96 |
| **§18 Prop 2.5** | **5772–5873** | **99–100** | **LINE BY LINE** | page image 99 |
| Appendix A | 5874–6171 | 100–105 | AT NAMED PLACES (5874–5878 only) | Z2a's; not read |
| **Appendix B** | **6172–6396** | **106–109** | **LINE BY LINE** | page images 107–108 |
| References | 6397–6462 | 109–110 | **LINE BY LINE** | |

## H. Files and reproduce

Everything was written under `wall9/Z/pass2/`; nothing else was touched.

- `Z2b.md` (this file).
- `out/c3_check.py` → `out/c3_check.txt`: calibration, the c₃ inputs, c₃ four ways, Lemma 12.1/12.3 checks, sensitivity.
- `out/c3_optim.py` → `out/c3_optim.txt`: the quadratic form, its gradient, Hessian and minimiser for both c₁₂, and κ₄ readings.
- `out/xcheck_numpy.py`: independent numpy implementation of c₁₂, c34, c₃.
- `out/c12_variants.py` → `out/c12_variants.txt`.
  - Note: my first run of `c12_variants.py` overwrote a file of the same name that Z2a had already written. Z2a re-saved theirs as `out/Z2a_c12_variants.*`. Mine is the present `c12_variants.*`.
- `out/kappa4_eig.py` → `out/kappa4_eig.txt`: Hessian eigenvalues and min over ι of Q(1, ι) for each κ₄ reading, and the prime values of ξ₀ⱼ.
- `out/precision_check.py` → `out/precision_check.txt`: quadrature error budget (bb Z2-5).
- `out/Z2b_pre_bbscope.md`: pre-edit copy of revision 0.
- `out/Z2b_pre_z2a_lemma153.md`: pre-edit copy of revision 1 (md5 ef8b451b…), before revision 2 recorded Z2a's Lemma 15.3/16.2 finding.
- `out/img/pg-0{49,50,51,52,71,72,73,86,96,99,107,108}.png`: page images (pdftoppm −r 110).

Run with `python3 out/<script>.py` (mpmath 1.3.0, numpy); BLAS threads pinned to 1 in each script; total run time under 10 s.

## I. What is not established

- Whether the tabulated c₁₂ or its printed formula is right (§A.5). That is §8, Z2a's scope; the question has been sent to Z2a.
- Appendix A (Lemmas 8.3, 15.2, 15.3, 16.1, 16.2) was not re-checked. These are Z2a's.
- (2.33)'s "minor contributions" were not computed.
- The non-main-character bounds of Prop 14.1, (13.11), and the "detailed analysis" of l.5594 are sketches in the paper and were not reconstructed.
- The (8.25)/(8.26) lemma was not reconstructed or proved here.
- The claims about Lemmas 5.5–5.6 being derivable rest on standard results labelled FROM MEMORY or CITED-READ by WALL-8. They are not re-derived in full.
- The audit neither endorses nor refutes the paper. "Gap: not located within scope" stands. The numerical core is now located at (8.21)–(8.22) against l.2781 for c₁₂, and at l.5795 for c₃.
