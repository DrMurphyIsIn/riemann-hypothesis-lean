# REVIEW_NEXT1104_BATCH: bb's review of the 4 Nov steps (CORE delta draft + five track memos)

2026-11-05. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH. Nothing enters CORE without the
user. No team file was written except this one; bb's computations ran in the scratch directory, with Lean read-only.

**Objects** (md5 -q, taken at review time):

| file | md5 |
|---|---|
| core/CORE_DELTA_DRAFT.md | 64ba5ccb |
| esc1/GATE_ESC1.md | 17d43f9f |
| he/MEMO.md | 7351bbb1 |
| he/PROPOSED_EDITS.md | f6350c9e |
| xi/MEMO.md | 76b656d9 |
| modp/MEMO.md | dd977f8d |
| y1kc/MEMO.md | e92234f1 |
| cal/WENG_ZOO_DRAFT.md | 87feec46 (context only) |

## Summary

| item | verdict | load-bearing edits |
|---|---|---|
| ESC-1 (A1–A3, L1–L3) | **PASS**; A2(c) holds in both directions | CORE line: "every published construction" overreaches; restrict, and cite Z5 for Connes–Consani (C1) |
| he, Theorem T + Lemma 4.1 | **PASS** (inequality form; S3 FROM MEMORY) | very likely Faltings 1984's own route; must not be worded as new; "M3 collapses" is conditional on (W1)–(W4) (H1) |
| CORE delta, Part A | **NOT READY** as worded | the universal claim collides with Theorem T; restrict the scope to Weil's form / ζ-objects (A1) |
| CORE delta, Part B | **PASS with two fixes** | the T < 1 failure is the L–S p. 4 remark, not "L–S Thm 2" (B1); bb verified the on-line counts and their minimality (B2) |
| CORE delta, Part C | **PASS after C1** | as above |
| CORE delta, Part D | ✓ | — |
| xi (Theorem A, census) | **PASS** | bb confirmed the ξ*₂ zero independently; one display typo |
| modp (emitter + W2) | **PASS** | bb confirmed W2's dimensions independently; nanoda's must-reject should exercise the type checker (M1) |
| y1kc (costing + smoke rung) | **PASS** | the 40 GB ceiling breach is disclosed |

## 1. ESC-1 (GATE_ESC1.md 17d43f9f)

### Theorem A2(c), both directions ✓ (bb, by hand)

- **(⇒)** Let L be linear with Q_Ṽ∘L = R, and let N be negative definite for R. For w ∈ N \ 0, Q_Ṽ(Lw) = R(w) < 0. So L|_N is
  injective and L(N) is Q_Ṽ-negative, giving dim N ≤ ν₋(Q_Ṽ) = 1 (d > 0). With F2 this is ν₋(R) = 1, and RH follows by F3's
  hard direction (Theorem K∞, T3).
- **(⇐)** RH gives ν₋(R) ≤ 1 elementarily: R = Q − Q_pole, where under RH Q = Σ m_z|ĝ(z)|² ≥ 0, and for real g,
  Q_pole = 2·a(g)·b(g) is a product of two real functionals, of signature (1,1).
  - Set P := R − B(·,g₀)²/R(g₀). Then g′ = g − (B(g,g₀)/R(g₀))g₀ has B(g′,g₀) = 0 and R(g′) = P(g). If P(g) < 0, span{g₀,g′}
    is a negative plane (independence: g′ = cg₀ forces c = 0).
  - So P ≥ 0. It is continuous by F1, so Ĥ_P is separable and embeds isometrically in H.
  - Check: −d·n² + π⁻¹‖φ‖² = −B²/|R₀| + P = B²/R₀ + P = R.
- **Note.** The first "iff" (an isometric L exists ⇔ ν₋(R) ≤ 1) is pure linear algebra plus F1 and F2. The second (⇔ RH) is F3,
  T3 trust. Say so in the CORE line: "iff ν₋(R) ≤ 1, which is RH by Theorem K∞".

### The rest of ESC-1

- **A1's "no finite part" ✓.** d̂eg of a Hermitian line bundle over Spec ℤ is −log‖s‖ for a ℤ-generator s; a PID leaves no index
  term. bb did not re-read 2206.14242. Cor 6.2.3 is taken as esc1 quotes it (CITED-READ).
- **A3.** The finiteness conclusion (iii) does not need step (i)'s "no vertical component": a noetherian scheme has finitely
  many components, and a vertical one lies over a single prime. Keep (iii); drop the dependence on (i).
- **L1–L3 ✓** as far as checked. bb confirmed that the level-N ideal count C(2N+2, N+1) is the number of up-sets of an
  (N+1)×(N+1) grid. **Wording:** Lorscheid defines no intersection theory, so "NS = the fibre plane only" should read "its only
  closed curves are the two fibre families (no graph is closed)".

### C1 (Part C wording)

"Closed against every published construction" overreaches: the gate examines three objects.
- Its trichotomy of bases (no addition / one shared addition / two additions) omits **characteristic-one** bases. The record
  covers Connes–Consani's scaling-site square in **Z5** (§4.2/§4.4, B1: "no intersection pairing on the square of the scaling
  site with the two identities; HH₂-pairing located, not constructed"), not in ESC-1.
- **Proposed fix:** "…is closed against the published constructions on record: Bost–Charles, Lorscheid and Haran (ESC-1), and
  Connes–Consani's scaling-site square (Z5 B1)…".
- Also add "(for pseudoconcave Ṽ; none exists when d̂eg N̄_P ≤ 0)" after "an isometric g ↦ D_g into it exists iff ν₋(R) ≤ 1".
- Re-pin the gate md5 at adoption.

## 2. he (MEMO 7351bbb1; PROPOSED_EDITS f6350c9e)

### Theorem T and S0–S9 ✓ (bb, step by step)

- **S0.** Changing the metric by e^{−φ} subtracts a Dirichlet energy, and the cross term vanishes since c₁(M_adm) = 0.
- **S1.** RR with (Mⁿ, Mⁿ⊗ω^∨) = n²(M,M) − n(M,ω).
- **S2.** h¹ ≥ 0 gives χ ≤ h⁰ + h².
- **S5.** The ranks are ≤ d and ≤ g·d.
- **Lemma 6.1.**
  - Inversion gives θ_E(1) ≤ t′^{r/2}θ_E(t′) for t′ = λ₁⁻² (θ_{E^∨} is decreasing).
  - Scaling to first minimum 1 then gives Bost Cor 3.1.2.
  - Hence h⁰_θ ≤ C_r + r·log(1/λ₁).
- **S7.** The sup/L² constant is n-independent, because the flat unitary frames have norm 1.
- **S8.**
  - J = 2g−1 points beat the ≤ 2g−2 zeros.
  - The evaluated element is integral, so deg ≥ −Σε_w log‖t‖_w.
  - The left side is affine in n and the right side quadratic.
- **Lemma 4.1 (the filtration route).** Correct and cleaner: at most e+1 jets, each injecting with norm ≤ C·r^{−i}. Each piece
  has h⁰_θ = O(n) by Bost 2.7.3, so the total is O(n) against n²(M,M)/2.
- **S3** (analytic torsion bounded above on the flat Pic⁰ family) is FROM MEMORY, though standard (Quillen/BGS). It needs only
  log det Δ ≤ C, which holds because det Δ_L → 0 at the trivial bundle.

### H1 (wording for Z5 / CORE)

- **(a) Novelty.** bb's recollection, also from memory, agrees with memo §9.2: Faltings's 1984 Hodge-index proof is
  RR + Minkowski + a degree on a section. Theorem T is then that proof in θ-language. The proposed Z5 edit must say "a
  re-derivation (likely Faltings 1984's route; to be checked at source)", not imply a new mechanism.
- **(b) Conditionality.** "M3 collapses into M1 + finite genus" should read: "given (W1)–(W4) for the square, the sign follows
  (Theorem T); none of (W1)–(W3) is supplied by any construction on record".
- **(c) Remark (b).** "The only sign input is the product formula" → "the only non-trivial sign input" (h⁰_θ ≥ 0 and h¹ ≥ 0
  are the trivial positivity of theta sums).
- **(d) Numbering.** The KT_INDEX "KT-HE" line is a calibration fact, not a kill test as worded. Numbering is the user's call.

## 3. CORE delta draft (64ba5ccb)

### Part A: NOT READY as worded (A1)

- **The collision.** "Every construction on record that DERIVES a sign from the primes loses it in one of two ways" is
  contradicted inside this batch. Track he's Theorem T derives the arithmetic Hodge-index sign from the finite places (the
  product formula: log #(Λ/O t) ≥ 0), and keeps it, on genuine arithmetic surfaces.
- **The fix.** Restrict the scope to "every construction on record that derives a sign **for Weil's form R (or for a ζ-indexed
  object)** from the primes". Add: "(contrast: on arithmetic surfaces over O_K the product formula does supply the Hodge sign,
  next1104/he Theorem T; for the square its preconditions (W1)–(W3) are what is missing)".
- **Witnesses.** The three witnesses (EXOTIC #1/#2, DYSON #1) are not bb-reviewed. Keep "unaudited", as drafted, and keep the
  note outside the list.

### Part B: PASS with two fixes

- **B1 (citation).** "RH-FALSE for every T < 1 (L–S Thm 2)" is wrong: Thm 2 is the T ≥ 1 positive result. The T < 1 failure
  is L–S p. 4 ("It can be shown … by an argument principle method as in Hejhal"), **stated without proof**. Write: "L–S p. 4
  (remark, unproved in the source); off-line zeros Arb-certified at T = 0.5, 0.8, 0.95 (bb)".
- **B2 (counts, verified).** bb checked the zoo numbers:
  - **W_0.5:** exactly **2** on-line zeros (t = 4.95, 7.03) below the first off-line zero 0.1473 + 9.9905i.
  - **W_0.8:** **3** (t = 6.99, 10.61, 12.85) below −1.4089 + 15.6080i.
  - **No lower off-line zeros.** The argument-principle winding of the normalised 1 − ε_T over σ ∈ (0.503, 12], Im ∈ (0.001,
    t_off − 0.05) is 0.0000 for both, with no real-axis zero on (½, 12].
  - **Consistency with cal.** The draft's "PF-order fails at r = d + 1 (3 resp. 4)" matches these counts exactly.
- **Clause names.**
  - Clause (iv) is the within-family counterfeit, not the "counterfeit-lift"; the lift is (v). Rename (iv) "Within-family
    counterfeits".
  - Its "must FAIL at (DOM)" should read "must FAIL, at the step its theory attributes to the loss of dominance (DOM)".
- **Clause (v)** is bb's corollary, worded correctly. The DH evidence paragraph is pending cal's final cells; bb will
  delta-check it.

### Part C: PASS after C1

C1 is in §1.

### Part D ✓

## 4. xi (MEMO 76b656d9): PASS

- **Step 0 ✓** (bb, by hand). The substitution x = e^{4u} gives (1/4)·(2Γ(s/2+2)π^{−2} − 3Γ(s/2+1)π^{−1})π^{−s/2}n^{−s} =
  (1/8)s(s−1)π^{−s/2}Γ(s/2)n^{−s}.
  - **Typo.** The first display omits the factor n⁴: it should read n⁴(πn²)^{−s/2−2} = π^{−s/2−2}n^{−s}.
  - **DYSON's constant** is off by 4, as the memo says.
- **Theorem A ✓.**
  - The tail is φ_n(−u) ≈ −3πn²e^{−5u}, so e^{tu²}Φ_N ∉ L¹ for t > 0.
  - The poles of G(1−s)D_N(1−s) sit at s = 3, 5, … (z = ±5i, ±9i, …), with residues ∝ D_N(−2k) > 0.
  - **Λ(ξ*_N) undefined** is right. So is A6, that Pólya's ξ* ≠ ξ*₁.
- **ξ*₂ decision, independently confirmed.** bb's own Arb Krawczyk on F₂ = G(s)(1+2^{−s}) + G(1−s)(1+2^{s−1}) certifies a
  simple zero at s = 1.47359593308 + 4.25928388520i ± 4e-12, i.e. z = 8.518567770 − 1.947191866i. This matches the memo's
  ±8.51857 ± 1.94719i.
- **Lemma B** is sketch-level, as labelled. The full census was not re-run.
- **H2 plan** (Rouché-free, via conjugation symmetry plus injectivity on real-centred discs) is sound.
- **Proposed edits** (the KT_INDEX line and the DYSON erratum) ✓.

## 5. modp (MEMO dd977f8d; branch research/modp-rank e1a7ddd): PASS

- **Repository state (read-only git).** The branch exists locally on [Telperion checkout] and **on no remote**, and the worktree
  is clean. ModpRankBridge 905e4fc8 and ModpRank f67278e7 in the commit equal out/final.
- **Bridge ✓** (read in full). X·Y = A gives rank ≤ r (rank_mul_le_right, rank_le_card_height). S·A·T = 1_r gives rank ≥ r.
  The cokernel has dimension n − rank. The statement is about the integer literal cast in-kernel, so there is no second
  copy.
- **W2 algebra (a)–(g) ✓.**
  - p = p·(1,…,1) ∈ m, so p·m ⊆ m².
  - Hence m/m² = Z^n/rowspace(M) = coker(M mod p).
  - Localisation is trivial on an F_p-module.
- **Independent check** (bb's own HNF/SNF code; it builds L from the marks vectors, m by a₁ ≡ 0 mod p, and m² from products):

  | S | p | dim m/m² (bb) | memo |
  |---|---|---|---|
  | {1, 2, 4} | 2 | 3 | 3 |
  | {1, 3, 9} | 3 | 3 | 3 |
  | {1, 5, 25} | 5 | 3 | 3 |
  | {1, 2, 4, 8} | 2 | 4 | 4 |
  | {1, 2, 3, 6} | 2 | 2 | 2 |
  | {1, 2, 3, 6} | 3 | 2 | 2 |
  | div 12 | 2 | 3 | 3 |

  For the chains, the SNF invariants of m/m² are all p (M ≡ 0 mod p), exactly the memo's "honest finding".
- **M1.** nanoda's must-reject is a sorryAx twin, which is refused at the axiom gate and never reaches nanoda's type checker.
  Add a planted-digit tamper of one matrix literal in the export, as y1kc and the kernel route do; the expected outcome is
  exit 101. The Lean-side forged-rank control is fine.
- **Before any merge.** Run the example's hand-assembled lake-manifest once in a fresh build (the memo flags this). Merging into
  public Telperion main is the user's call.

## 6. y1kc (MEMO e92234f1): PASS

- **`floor_of_certOK` ✓** (bb, by hand).
  - The scales are consistent: M ≈ S·A, Lm ≈ S·L, and the residual is at S². This gives A = (cS/S)I + (Lm/S)(Lm/S)ᵀ + E with
    |E_ij| ≤ W/S² + ρ.
  - Cauchy–Schwarz gives the loss n(W/S² + ρ).
  - The even floor is 6.5822722e-7 − 116·(1.39e-14 + 5e-15) ≈ 6.58225e-7, as the memo states.
- **The four certifier checks** (§7) are done correctly. hA's ball covers the rounding plus the Arb radius.
- **The second kernel** has a genuine type-checker must-reject (tampered literal, exit 101).
- **The label** "head floors KERNEL-CHECKED, chain CERTIFIED" is honest.
- **Costing.**
  - The cost table and verdict (head-only up to L ≈ 1.2; 1.495 out of reach on the Gram assembly) are reasonable ESTIMATEs
    from measured rates.
  - The 47.9 GB run broke the 40 GB ceiling for 12 minutes. It is disclosed, and the follow-on runs were cancelled.
  - The KW files' rounding defect is disclosed, and they are timing only.

No RH-facing claim. AI review by bb, NOT an operator read-back.

## Delta (2026-11-05): the CORE delta draft fixes, verified

core/CORE_DELTA_DRAFT.md is now **46f7bcd3**, diffed against CORE_DELTA_DRAFT_pre_bbbatch.md (= 64ba5ccb, the reviewed text).
Only the intended lines changed:
- **A1 ✓.** The scope is now "a sign for Weil's form R (or for a ζ-indexed object)", with the Theorem T contrast ("a
  re-derivation likely of Faltings 1984's route"; (W1)–(W3) missing for the square). **Part A is READY as a SYNTHESIS note**
  (still outside the list; the witnesses are still unaudited).
- **B1 ✓.** The citation is now "L–S p. 4, a remark, unproved in the source; Thm 2 is the T ≥ 1 positive result", plus bb's
  certified T values. (iv) is renamed "Within-family counterfeits" and worded "at the step its theory attributes to the loss
  of dominance". The B2 counts are cited. **Part B** waits only on cal's DH evidence paragraph.
- **C1 ✓.** The draft now names the three constructions plus Connes–Consani (Z5 B1), adds the pseudoconcave clause, and has
  Lorscheid's "only closed curves the two fibre families". **Part C is READY.** Optional (not required): append "(the second
  iff is Theorem K∞)" after "iff RH".
- **Part D ✓.**

## Delta (2026-11-05): modp M1 closed (ADDENDUM_planted_digit.md e07657d3)

- **bb's own re-run (scratch directory, read-only).** The pinned lean4export over lean_env's oleans with an explicit LEAN_PATH and no
  lake regenerates the export **byte-identically** (147,632,742 bytes, 949c726d). nanoda 37cb87b7 accepts it (rc 0).
- **A certificate-specific plant.**
  - The lead's plant (interned 5 → 22) changes **every** use of 5 in the closure, Mathlib included. Its rc 101 shows the type
    checker is live, not that modp's data is checked.
  - bb planted instead the literal 48828125 = 5¹¹. This is the det of w2_chain_p5_k4, it occurs **once** in the export, and it
    belongs to the certificate's own data. bb changed it to the absent value 48828127.
  - nanoda gave **rc 101**, "assertion failed: self.def_eq(u, v)" at src/tc.rs:981 (planted file md5 896f0506, deleted after
    the run). So the modp theorems themselves are inside the type-checked closure. **M1 CLOSED.**
- **The parser trap.** Planting a value already present makes nanoda refuse at the parser ("duplicate Expr"), which proves
  nothing. bb agrees this belongs in FORMAT/RULES. Suggested wording: "plant an ABSENT value into a literal that occurs ONCE in
  the export and belongs to the certificate's own data; record that the failure is the type checker's (def_eq), not the
  parser's".

## Delta (2026-11-05): CORE.md v17 (57e9b63e) and KT_INDEX.md v.14 (8618c4f2), user-approved Parts A, C, D

Each file was diffed against its pre-edit copy: CORE_pre_v17.md = 915e4890 (v16.3), KT_INDEX_pre_v14.md = 126f88f4 (v.13).

### KT_INDEX v.14 ✓

- **The edits** are the version line, the numbering line (KT1–KT80), three rows (KT78–KT80), the gaps line ("KT81 and above:
  none assigned; no draft awaits numbering") and the defining-text line.
- **The defining texts** match their md5s: rec1/KT_REC1_v2.md 6eaae52f, har1/PLAN.md 95869b8b, nip1/SCOPE.md 85fdb5e3.
- **Round order** by creation time (stat birth) is 2026-10-25 16:03 (REC-1) < 11-03 18:05 (HAR-1) < 11-03 19:41 (NIP-1).
- **bb's NIP-1 edit** (T1's early stop via Krein, Jorgensen–Tian / JPT16 + Bochner–Schwartz) is present at SCOPE:317–318.
- **The row texts** agree with bb's reviews: REC1_P35, KT_HAR1 Add.2 / HAR1_H1, NIP1_N1/T2/T3.

### CORE v17 ✓, two precision nits

- **The draft.** The version line cites 23ebbe0a. Against bb's PASSed 46f7bcd3 (= CORE_DELTA_DRAFT_pre_partD.md), only Part D
  housekeeping and the bb-note line changed ✓.
- **The pointer** reads v.14 / 8618c4f2 / 421 lines / KT1–KT80. Its md5 and line count equal KT_INDEX.md's ✓. The list adds
  KT78–KT80 and the history adds 17 ✓.
- **SYNTHESIS note 2** is the A1-fixed text (scope Weil's form R / ζ-objects, plus the Theorem T contrast) ✓, outside the list
  ✓, with "promote only when all three witnesses are bb-verified" ✓.
- **N1 (ESC-1 sentence).** The shortened text says Bost–Charles's isometric g ↦ D_g "exists iff RH". That holds only for
  **pseudoconcave** Ṽ: for d̂eg N̄_P ≤ 0 none exists even under RH (A2(b)). The approved draft had the clause, and the
  shortening dropped it. Fix: "for pseudoconcave Ṽ an isometric g ↦ D_g exists iff RH".
- **N2 (note 2 (ii)).** "GATE_ESC1 Thm A1, PROVED, bb-checked" should read "bb-checked against Bost–Charles Cor 6.2.3 as
  quoted by esc1". bb checked the derivation and the "no finite part" claim, and did not re-read 2206.14242.
- **(iii) cites next1104/cal**, a track still running and unreviewed by bb. This is covered by the note's "unaudited"; pin cal's
  md5 when it is final.

## Delta (2026-11-05): Part B final (CORE_DELTA_DRAFT.md 76ebada8), with spot-checks of cal (MEMO 5910cef5, WENG_ZOO_DRAFT ce46af09)

- **The diff** against CORE_DELTA_DRAFT_pre_partBfinal.md (= 23ebbe0a) touches only the Part B status line and the evidence
  paragraph ✓.
- **Every number in the paragraph matches cal's MEMO** §3, §3.1 and §5: the d/d+1/d+2 signatures EP5 7/8/9, W_0.5 2/3/4,
  W_0.8 3/4/5, G 0/1/2 and DH 43/44/45; the ζ/χ₅/W passes; ten small-order certificates kernel-checked plus a tampered
  must-reject; DH/ζ order 44 emitted only; the Taylor family blind; DH x = 25, 15 and 28 incomplete.

### Spot-check 1: DH's count d = 43 ✓ (bb's own code)

bb built Λ_DH(s) = (5/π)^{s/2}Γ((s+1)/2)D(s), with D(s) = 5^{−s}[ζ(s,1/5) + κζ(s,2/5) − κζ(s,3/5) − ζ(s,4/5)] and κ =
(√(10−2√5) − 2)/(√5 − 1) = 0.28408.
- **The function checks.** The functional equation holds to 1e-25, Λ is real on the line, and |D| = 1e-14 at the certified
  off-line zero 0.808517182456637 + 85.699348485378i.
- **On-line count.** Λ(½ + it) has **43 sign changes** on (0.01, 85.699) at step 0.005. The first is at 5.095 and the last at
  83.11.
- **Argument principle.** The winding over [−1, 2] × [0.3, 85.60] is **43.0000** (max arg step 0.012 rad). There are no zeros
  for σ ≥ 2, since |D − 1| < 1 there, and by the FE none for σ ≤ −1. So all 43 are simple and on the line, and nothing lies off
  the line below 85.60.
- **Conclusion.** d_DH = 43, and DYSON's "about 30" is a miscount. The Riemann–von Mangoldt estimate ≈ 44 agrees. The window
  (85.60, 85.699) holds no on-line zero; bb's winding did not cover it, which is immaterial to d.

### Spot-check 2: the certified DH FAIL cell at x = 20 ✓

- **Independent corroboration** (bb's own COMPUTED model, not certified).
  - Λ_DH(x) = Σ_on (−1/Z′(γ))e^{−γx} + 2Re[i e^{ixy₀}/Λ′(s₀)], using bb's own 56 on-line zeros below 106 and the pair
    y₀ = s₀ − ½.
  - This reproduces cal's certified Λ(18), Λ(20) and Λ(22) with **ratio 1.0000000** (same normalisation).
  - The 43/44/45 × 43/44/45 Hankel determinants at 1400 digits then give:

    | minor | sign | log₁₀\|M\| (bb) | cal (certified) |
    |---|---|---|---|
    | M₄₃(20) | + | −15145.959 | +1e-15146 |
    | **M₄₄(20)** | **−** | **−15736.862** | −1.3730302e-15737 |
    | M₄₅(20) | + | −16328.751 | +1e-16329 |

    The log₁₀ values agree to every digit printed. For r ≤ 45 the truncation at 106 is safe by Cauchy–Binet: omitted
    subsets lie ≥ 20·(106 − 85.7) in exponent above the dominant one.
- **Precision is adequate.** A determinant near 1e-15737 is certified at D = 1000 because ball LU needs precision only for the
  smallest pivot ratio (about M₄₄/M₄₃ ≈ 1e-591 against entries up to about 1e16), not for the whole determinant.
- **Reproduction.** A re-run of cal's own pf_scan.py (scratch directory copy, flint 0.9.0, D = 1000, x = 20) is in progress. Its
  outcome will be appended here; bb will message only if it disagrees.

### Precision nits (wording; Part B is otherwise READY)

- **Grid.** "passes at d_F and d_F + 2" is on the computed x-grid (cal: "PASS[grid], not PF_k proved"). Add "on the computed
  x-grid".
- **Kernel scope.** "Kernel-checked at small order (10 inertia certificates …)": the kernel checks the INERTIA of the
  outward-rounded Arb box, and the box is a CITED-INPUT of Arb trust class (cal §5). Add "(inertia of the Arb box)".

## Delta (2026-11-05): CORE.md v18 (47c6162d), Part B in the closure rule

- **The diff** against CORE_pre_v18.md (= v17.1, 5c7e9540) has three parts: the version line; the closure rule (v17.1 :42–43
  became v18 :42–53, i.e. clauses (iii)–(v) and the Weng objects); and the history line. The rule's text is the approved Part B
  wording verbatim:
  - the positive control, the within-family counterfeits "at the step its theory attributes to the loss of dominance", and lift
    blindness via Φ = ξ·P;
  - W and W_T with the L–S p. 4 remark labelled unproved;
  - Arb-certified zeros at T = 0.5, 0.8, 0.95;
  - the 2-below / 3-below counts.
  bb's two Part B wording nits are present in the draft b0fdc93a ("computed x-grid", "inertia of the Arb box"). **PASS.**

### The line-anchor question (the lead's)

Cite-by-version+md5 keeps old citations resolvable, but it is not enough for **KT_INDEX**, which is in force and cites CORE by
bare line number with no version.
- **The shift.** v18 inserts 10 lines: v17.1 lines ≥ 44 are v18 lines + 10. Lines ≤ 41 are unchanged.
- **The anchors now wrong.** bb mapped every KT_INDEX anchor into CORE across v16.3, v17.1 and v18:
  - KT_INDEX:146 "CORE.md:48–49" (the (W) obstruction) now lands in clause (v);
  - KT_INDEX:146 and :175 "CORE.md:50–52" (the AH obstruction) now land in the Weng definitions;
  - KT_INDEX:184 ":53" (Deuring–Heilbronn) and :260 ":55–57" (Theorem A) are both off by 10;
  - KT_INDEX:180 ":40–44" (the closure rule) now needs :40–54.
- **Anchors already stale before v18.** KT_INDEX:185 ":67", :254 ":66–67" and :353 ":65" did not point at their items in
  v17.1 or v16.3 either. They were left behind by earlier versions.
- **Recommendation.** Do not rely on a history-line map alone. Make a KT_INDEX v.14.1 housekeeping edit (no numbering change,
  so no user word is needed) that does one of two things:
  - (a) re-anchors the 11 CORE citations to v18 by ITEM NAME plus version ("CORE v18 (W) bullet", "CORE v18 closure rule
    (i)–(v)"), which is robust to future insertions; or
  - (b) updates the numbers and adds "(CORE v18)" to each.
  Also add one line to CORE's history: "v.18 inserts 10 lines after :41; v17.1 lines ≥ 44 are v18 lines + 10".

## Delta (2026-11-05): KT_INDEX v.14.1 (d9e5fefd) re-anchoring + CORE v18.1 (b7b80ff2) ✓

- **KT_INDEX (diff against KT_INDEX_pre_v14_1.md = 8618c4f2).** All 8 current-meaning anchors are re-cut to the right item
  with "CORE v18": the (W) bullet and the AH bullet (now :147), the AH bullet (:176), the closure rule (:181), the
  Deuring–Heilbronn-direction bullet (:185), and the kill-test-index paragraph (:186, :255).
  - The Theorem A / lattice support bullet (:261) is re-cut too.
  - **The rule (:32–34).** It now keeps bare CORE.md:NN only for the core paragraph :1–37. bb verified the premise: CORE lines
    1–37 are identical across v16.3, v17.1 and v18.1 except the version line :3.
  - **The remaining bare anchors** are :32 (:1–37), :192 (:8–12) and :258 (:8), all in the core paragraph, plus :354's
    "CORE.md:65", which is a quotation inside a historical change note, as is :409's "CORE :52–53". All acceptable.
  - **Cosmetic only:** :185 now reads "CORE v18's Deuring–Heilbronn-direction bullet carries the Deuring–Heilbronn-direction …"
    (doubled wording).
- **CORE v18.1 (diff against CORE_pre_v18_1.md = 47c6162d).** The version line, the pointer (v.14.1 / d9e5fefd / 422 lines; md5
  and line count equal KT_INDEX.md's) and the history line with the line map are the only changes ✓.

### Addendum to the Part B spot-check: the re-run of cal's certified DH x = 20 cell ✓

bb ran a scratch directory copy of cal's scripts (pf_scan.py 276f6f33, lamderivs.py 2775b8c0, calzoo.py 878fe7a2) under flint 0.9.0,
venv314: `pf_scan.py DH 45 20 1000 1000`. Run statistics: rc 0, 2783 s, 70 MB RSS.
- **The status string** `+++++++++++++++++++++++++++++++++++++++++++-+` is identical to cal's.
- **All 45 minor balls and Λ(20) are byte-identical strings** to cal's out/pf_DH.jsonl record:
  - M₄₃ = [1.09815e-15146 ± 2.25e-15152];
  - **M₄₄ = [−1.37303e-15737 ± 2.21e-15744]**;
  - M₄₅ = [1.77447e-16329 ± 1.58e-16335].
- So the certified cell reproduces, and bb's independent model (§ above) agrees with it to every digit it printed. No message
  was sent: the outcome agrees.
