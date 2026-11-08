# SYN-1: the programme, melded (lead, [session id], 2026-10-19) — DRAFT v5, for bb's byte-check

Revision v5 re-pins the atlas to v2 (ef00b652) and tightens the region-B height in §3 IV and §6 (bb's minor note, REVIEW_SYN1
02bc5289); pre-edit copy out/SYNTHESIS_pre_v5.md (3f101988). Revision v4 fixed §2's counterexample-region sentence (bb's binding item, REVIEW_SYN1 fadda8ca: region B lies OUTSIDE the
zero-free regions; the lead's error since v1) and the §6 pointers; pre-edit copy out/SYNTHESIS_pre_v4.md (e0404977). Revision v3 applied bb's v2 delta residuals R1–R3 and three minor points (REVIEW_SYN1 d6ea7b36; pre-edit copy out/SYNTHESIS_pre_v3.md,
9d8eb46a). Revision v2 applied bb's REVIEW_SYN1 ([auditor's tree]/review_syn1/REVIEW_SYN1.md, md5 dcf5f0b6; AI review, NOT an operator read-back)
binding items S1–S10 and minor items M1–M8, on the user's instruction ("Apply all"). The user also decided that the "one wall"
observation stays in this synthesis and does NOT enter CORE's standing-obstruction list. Pre-edit copy: out/SYNTHESIS_pre_v2.md
(e6b481db). §4 cites only joins bb graded SUPPORTED, now labelled in atlas v2.

conjecture1_proved = False. All the work is AI work. **The Riemann hypothesis is not closed, and nothing here proves or disproves
it.** This document puts every gate of record side by side (the atlas, ATLAS.md v2 ef00b652 (bb's A1–A6 applied; v1 b3c606aa is the version bb graded) — 27 gates plus CORE.md v.11 263fc7da and KT_INDEX v.7
8de681ab), states what the programme has established, and asks whether the walls it found are one wall. Every generalisation across
gates is labelled **SYNTHESIS**: an observation about the record, not a theorem of mathematics.

---

## 1. The answer, in one paragraph (SYNTHESIS)

Every route the programme tried — positivity window by window, geometry over Spec Z, zero statistics and density, and the
counterexample side — ended without a mechanism that passes its kill test. Read side by side, the failures share a shape. A proof of
RH has to use some property of ζ's Euler product that no calibration fake shares (CORE's closure rule). Every mechanism we classified
(§4, table) either used only properties some fake also has; or became ζ-specific only by definition or by assuming the conclusion; or was ζ-specific
in principle but its argument discarded the ζ-specific part — the phases of prime sums, the prime data at the precision ζ's margin
needs, or the direction of the bound; or lacked a stated ingredient. The **SYNTHESIS hypothesis** of this document is that these are
four faces of one gap: the gap between "true of every object with ζ's statistics" and "true of ζ". The record does not prove that
hypothesis, and it does not say the gap cannot be crossed. It says no mechanism on record crosses it, and it locates, gate by gate,
what one would have to supply (§5).

---

## 2. What the programme has established (the positive record)

Everything here is verification, calibration or a located obstruction. None of it is progress toward a proof of RH.

**Kernel-checked in Lean (on main unless noted).**
- **Newman's conjecture, Λ ≥ 0** (proved by Rodgers–Tao; formalized along Dobner's route, arXiv 2005.05142), judged and merged (#679),
  released (Zenodo concept 10.5281/zenodo.23287832).
- **Λ ≤ 9/32 and Λ ≤ 0.2811857 from quasi-RH inputs**, by de Bruijn's theorem in its correct direction (a zero-free strip gives a bound
  on Λ). QRH(7/8) gives 9/32 (#662): the QRH input is an external Lean development (openai/math family 003), kernel-replayed in the
  programme (Comparator with nanoda; CI oai-qrh-bridge) and granted with the user's operator read-backs (#667/#669); the manuscript is
  not refereed. Liu's QRH(0.874957) (arXiv 2610.12234) gives 0.2811857 (#692/#697/#698), likewise replayed (Comparator, nanoda on), not
  refereed. Platt–Trudgian's refereed Λ ≤ 0.2 (arXiv 2004.09765, §3.4) is stronger as a bound on Λ.
- **Riemann–Siegel with an explicit C0 remainder**: (3/5)·t^(-3/4) for t ≥ 4250 and 21/25 for t ≥ 509 (RSC0, #751; `RSInt.rs_Z_C0'`),
  rebuilt locally and used as the remainder basis of CE-1's window.
- **Zeros on the line to height 11 000** (AND_ladder_h11000_kernel, #748), and the ζ′ Speiser box (#753; granted #760).
- **Weil positivity windows**: KWin2 at L ≤ 1/2; HODGE-1's PoleFree2 at L ≤ 0.5493 (#710); the prime-free window 2L ≤ log 2 (PROVED).
- **Reformulations and sufficient conditions governed formally**: RR-square ⇒ RH (one-way; #711/#712/#727–#731); the Weil criterion and
  Li ladder (#593–#598; their audits are self-attested, governance #607). These are reformulations, recorded as such.
- **LV-1: the external 39/17 zero-density claim (Lewko, commit ee2a8a32) VERIFIED**: kernel-checked; its ℓ² form accepted by two kernels;
  Mathlib and its dependencies rebuilt from source with no cache (the Lean toolchain is the official release); statement faithful;
  argument reconstructed with no gap found; **not refereed**. Under LV-1's governance its verdict leaves the team only on the user's word.

**Certified by interval arithmetic.**
- **CE-1's window**: all 20 000 zeros between Gram points g_a < H0 and g_b ≈ H0 + 4671.5 are simple and on the line, reproduced
  independently; jointly with Platt–Trudgian, RH holds to g_b. CE-1 is CLOSED (gate 7d48a441, recorded by bb); the dataset is published
  (Zenodo 10.5281/zenodo.23486196, verified by bb).
- **Davenport–Heilbronn**: 1 268 ARB-certified off-line pairs to T = 20 000. The other calibration fakes (EP5, EPQ2, TW, G, N8/ζ_A,
  BDR-deletion, PT2) are in the fake library (#741), each with the axiom it breaks (CORE's closure rule); this synthesis does not
  re-establish each one's certification status.

**Proved or proved-sketch (on paper, reviewed) — the structural results that sharpen the walls.**
- **Rigidity (CX-1, X5)**: (∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, with equality iff RH (PROVED-sketch modulo W3.2's admissibility, which is not
  verified; not ζ-specific).
- **The precision law (KF-1, F1–F2)**: the Krein/Levinson layer flow's relative conditioning with respect to its prime data is 1/λ_min.
- **Twist invariance (LY-1)**: any positivity continuous on the prime torus is blind to completely multiplicative unimodular twists.
- **Random energy (MQ-1, M1)**: every mean-value-size large-value set in the critical window has additive energy at the random floor.
- **The counterexample region (CE-1)**: any off-line zero has γ > H0 and lies in region B, δ(γ) ≤ β ≤ 1 − δ(γ), i.e. outside the
  explicit zero-free regions; the de Bruijn–Newman
  constant bounds nothing about β (its converse fails: H_0 = z⁴ − 1 has a zero at height 1 yet Λ = √3/6 < 1/2).
- **Turing's method (CE-1/TC)**: Amberger's factor of 2 for the Gram-block count is correct (the 6π statements are unproved as written,
  not refuted); Platt–Trudgian's verification, which uses the integral form, is not affected.
- WALL-2 F2's "target found" (wall2:27) is also on the record.

**Soundness fixes to the programme's own tools**: the arb winding number made rigorous (#740), the Báez-Duarte family relabelled as not
an RH criterion (#739), the fake library (#741).

---

## 3. The walls, by family

**I. Positivity, window by window (the Weil criterion).** HODGE-1, KWin2, WW-1, CX-1, KF-1, Phase 0 thread B.
Weil positivity on a window of size L is a theorem for small L; the question is whether it can be carried to all L without the zeros.
WW-1 found no inductive step: the larger window's form contains the smaller exactly, and the new block is two prime-free windows
coupled by E(u) = 4 sinh(u/2) − Ψ(u) (ww1:87). ζ's certified margin lies below a doubly exponential envelope at every computed L, and
for all L as a sketch (ww1:82); the gate lists as not verified Lemma 3 term by term, Theorem W3.2's constant chase, Gate 3's Ritz values
and 26 of 27 W1 certificates (ww1:114–122). CX-1: class theorems fail because a certified fake satisfies their premises; the method
cannot refute an argument that uses ζ's exact data (cx1:15–18). KF-1: the Krein layer flow is WW-1's S_K in new coordinates
(kf1:74–76), with conditioning 1/λ_min (kf1:89–90), so a kick step needs the prime atoms at the precision of S_K's tolerance law.
**Face: precision**, with the WW-1 qualifiers above.

**II. Geometry over Spec Z (the function-field model).** SCALE-1, LY-1, TWOLEG 0–1, BRIDGE, SEARCH-2, next-steps, FF-1, QC-1.
Weil's proof for curves gets its sign from a surface C×C built independently of the Euler product. Over Q the candidates on record
end in four ways: collapse to −Weil by definition (Connes; twoleg:3–6); twist-invariance, hence ζ-blind (ly1:18–19, :41–43); loss of
ζ-specificity at the pole (search2:32–34); or missing pieces — an absolute point (twoleg gate 1 :35–36), a base with π₀ below Z
(next:35–36), FF-1's three pieces (a scale Riemann–Roch, a relative Frobenius with a ψ-type fixed count, a non-circular unbounded genus;
"a literature survey result, not a theorem", ff1:91–93), and QC-1's disjoint regimes (qc1:86). **Face: sign source.**

**III. Zero statistics and density.** WALL-1 to WALL-9, LV-1, MQ-1.
Density is proved; RH is the step from density zero to empty, and on the frontal side that step needs a lower bound on
near-coincidences where the tools give upper bounds (wall1:11–13; wall2:12–13). (W) for every admissible disc is ⇔ RH; per disc it is a
conditional lower bound (CORE:48–49). The Alternative Hypothesis blocks counts from correlation statistics. WALL-3 to WALL-9 shrank the
uncalibrated core to P*, whose degree-1 calibration set is empty by theorem (CORE:8–36). LV-1 verified the strongest known density bound;
no density bound gives N(σ, T) = 0. MQ-1: every D-agnostic bound of the |R|-functional stays at or above the mean-value theorem, in M2's
recorded scope, with the phases of R discarded at GM Prop. 7.1; the unaligned Farey configuration is neither exhibited nor excluded
(mq1:58–66). **Faces: direction and phase.**

**IV. The counterexample side.** CE-1 (FINAL, 7d48a441).
No off-line zero with 0 < γ ≤ g_b ≈ H0 + 4671.5 = 3 000 175 337 471.5; any one above lies in region B. The detection horizons (memo §3; **the contrarian's, not reviewed
by bb**): Li ~10²⁵ (resting on Oesterlé's unpublished theorem, CITED-SECOND), Robin ~10^(10²⁴) (heuristic), Báez-Duarte, Riesz,
Hardy–Littlewood none finite. **Face: reach.**

---

## 4. The meld (SYNTHESIS)

**Classification of the mechanisms we classified.** Not exhaustive: the rows are the mechanisms whose gates state a reason for failure.
Classes: **S** shared (a certified fake has every property used); **C1** collapsed by definition (the sign or Gram is −Weil, or RH, by
construction; KT1's first branch); **C2** collapsed by assumption (the construction exists only if RH holds, or the sign is assumed;
KT1's second branch, KT39); **T** truncated (ζ-specific in principle, but the argument discards the ζ-specific part); **I** incomplete
(a stated ingredient is missing).

| gate | mechanism | class | what fails | anchor |
|---|---|---|---|---|
| BRIDGE | theta-square (h⁰ ≥ 0, exact RR) | S | EP5 has both | bridge:14–17 |
| BRIDGE | Fesenko–Suzuki boundary function | C2 | the sign is assumed (Landau) | bridge:20–21 |
| SEARCH-2 | multiplicative positivity | T | ζ-specificity dies at the pole | search2:7, :32–34 |
| SEARCH-2 | Hurwitz approximants | C2 | the limit step is RH; convergence near the line ⇔ a zero-free half-plane (the ζ-specific branch) | search2:17–21 |
| TWOLEG 0 | design (i) Lefschetz square | C1 | primitive Gram = −Weil | twoleg:3–6 |
| TWOLEG 1 | Witt/Habiro surface | I | no absolute point, no Δ² | twoleg1:35–36 |
| SCALE-1 | similitude polarization SP | C1 | SP ⇔ RR-□ ⇔ RH, records RH | scale1:4–5 |
| SCALE-1 | Route J (ample Θ) | I | three ingredients, at most two supplied | scale1:26–29 |
| LY-1 | torus-wide Lee–Yang | S | twist-invariant | ly1:18–19 |
| FF-1 | Bombieri–Stepanov over Spec Z | I | pieces (i)–(iii) (literature survey) | ff1:91–93 |
| QC-1 | toric smooth-number model | I | Lee–Yang and ζ-like regimes disjoint | qc1:86 |
| HODGE-1 | structural one-prime positivity | I | (S) has no structural route | hodge1:22–26 |
| WALL-1 | amplification | S | holds for the fakes | wall1:25 |
| WALL-2/3 | frontal lower-bound tools | T | upper bounds only (direction) | wall2:12–13; wall3:14–15 |
| Phase 0 A | Polymath15 canopy | T | phase-free triangle bound | gates/gate0:34 |
| Phase 0 B | QRH-conditioned Weil positivity | T | needs an on-line lower bound | gates/gate0:76 |
| WW-1 | inductive window step | T | precision (ww1 qualifiers) | ww1:9–11, :87 |
| CX-1 | class theorems | S | a certified fake satisfies the premises | cx1:15–18 |
| KF-1 | Krein layer-flow invariant | T | precision, conditioning 1/λ_min | kf1:11–13 |
| MQ-1 | Farey / random-energy route | T | phase (D-agnostic, M2's scope) | mq1:58–66 |

So among the twenty mechanisms classified: S 4, C1 2, C2 2, T 7, I 5. No mechanism in the table fell outside these classes, and none
passed its kill test.

**The four faces (SYNTHESIS).** The truncated and incomplete rows each name what is missing, and the missing items group into four:
| face | what is missing | where located |
|---|---|---|
| precision | prime data at ζ's own margin without the zeros (at every computed L; for all L a sketch; ww1:114–122 not verified) | WW-1, KF-1; CX-1 X3 |
| sign source | something over Spec Z that orients positivity (FF-1's pieces are a literature survey, not a theorem) | TWOLEG 1, next, FF-1, QC-1 |
| phase | the phases of prime sums, not only their sizes | LY-1 (ly1:60–61), Phase 0 A, MQ-1 (M2's scope) |
| direction | a lower bound where the tools give upper bounds | WALL-1/2/3, (W) |

**Joins on record between faces and rounds.** The atlas's 62 cross-reference rows were graded by bb's verifiers: 43 SUPPORTED, 15
WEAKER-IN-SOURCE, 4 UNSUPPORTED. The supported joins used here: KF-1's flow is WW-1's S_K (kf1:74–76, :84); CX-1 uses WW-1's banking item and W1's certified margin
U_L (cx1:88, :91–92); QC-1 repeats FF-1's piece (i) (qc1:102); LY-1's wall is SCALE-1's seen from the Bohr side (ly1:41). Weaker: CX-1's
title names WW-1's crux as its target (cx1:1), and its Theorem T1 takes inputs from W3 (cx1:95); KF-1's class tolerances agree with CX-1's X3 tolerances within a factor of 2–4 (COMPUTED, not certified;
kf1:93–94, :122–123); QC-1's interior-point count lies in FF-1's window but is not the genus (qc1:104–106).

**The hypothesis (SYNTHESIS, unproved).** That the four faces are one gap: precision and phase are the same requirement in two
coordinates (exact prime data at the margin of the Weil form is information the size-based tools discard), and sign source and direction
are the same requirement read geometrically and analytically (a positivity that only ζ's Euler product can orient, and a lower bound
that only it can supply). Nothing on record proves this; the supported joins are consistent with it, and none contradicts it.

**What it is not.** Not a theorem that RH is unprovable by these methods: CX-1's scope sentence says the barrier cannot refute an argument
that uses ζ's exact data (cx1:15–18). Not new: it is a programme-wide form of the folklore that RH needs the Euler product essentially.
What the programme adds is that each face is located to a named step.

---

## 5. What a proof would have to do (a combined kill test, proposed: KT-SYN)

Any candidate route must, in writing:
1. **Name its ζ-specific step** and show it fails on each calibration fake at that fake's defect (CORE's closure rule); in degree 1 the
   calibration set is empty by theorem, so the step must use Γ_R, Λ_F = Λ, a(n) ≡ 1, conductor 1 explicitly (KT53, KT_INDEX:178).
2. **Not be a collapse**, by definition or by assumption (KT1, KT_INDEX:126; KT39, circular converses, KT_INDEX:164).
3. **Keep what the record shows is discarded**: phases (if it passes through sizes of prime sums, say where they re-enter), precision at
   ζ's margin (if window-positive, say how it obtains the data at precision τ(L) without the zeros), or a lower bound (if statistical, say
   what excludes the Alternative Hypothesis).
4. **Be consistent with the counterexample side**: CE-1's region B and every certified window.

Proposed as a single test for future rounds (KT73), numbered with the others below.

---

## 6. Kill-test numbering and CORE v.12 (user-approved; APPLIED 2026-10-19 after bb's §6 PASS: KT_INDEX v.8 526071df → v.8.1 eb7c1aa5 (cosmetic); CORE v.12 368bb671 → v.13 30195b36,
correcting the (Reach) line, on the user's word)

**KT numbering** (bb: the order PASSES under KT_INDEX's round-order rule, by PLAN creation time): **KT65 KT-FF1**, **KT66 KT-WW1**,
**KT67 KT-QC1**, **KT68 KT-CX1**, **KT69 KT-KF1**, **KT70 KT-LV1**, **KT71 KT-MQ1**, **KT72 KT-CE1**, **KT73 KT-SYN**.

**CORE v.12.** The core paragraph (CORE:8–36) stays verbatim. Four standing named obstructions are added, each located in a gate, with
the gate's qualifiers:
- **(Precision)** WW-1/KF-1 (with CX-1): window-by-window Weil positivity has no inductive step; a step needs prime data at ζ's margin,
  below a doubly exponential envelope at every computed L (for all L a sketch; Lemma 3 and the constant chase not verified, ww1:82,
  :114–122), and the layer flow's conditioning is 1/λ_min.
- **(Sign source over Z)** FF-1/QC-1: Bombieri–Stepanov positivity transfers to Spec Z but nothing orients it; the three missing pieces
  are a literature-survey result, not a theorem (ff1:91).
- **(Phase)** MQ-1: every D-agnostic large-value route through |R| stays at the mean-value theorem, in M2's recorded scope; the unaligned
  Farey configuration is neither exhibited nor excluded (mq1:58–66).
- **(Reach)** CE-1: any off-line zero lies in region B, above g_b ≈ H0 + 4671.5 (jointly with Platt–Trudgian); the de Bruijn–Newman
  constant gives no bound on β. (CORE v.13 :71 writes the bound as 3·10¹² + 4671, which is true but looser by about 1.75·10⁸.)

The "one wall" hypothesis (§4) is NOT added to that list (the user's decision, on bb's recommendation): it is SYNTHESIS, not an
obstruction a gate located. CORE v.12 may carry a one-line pointer to this document as a labelled SYNTHESIS note outside the list, if
the user wants one. LV-1 enters as a positive-record pointer only.

---

## 7. Not established

- §1's and §4's hypothesis that the four faces are one gap: SYNTHESIS, consistent with the supported joins, proved by none.
- The §4 classification is not exhaustive: it covers the mechanisms whose gates state a failure reason.
- The QRH and Liu manuscripts are not refereed; LV-1's 39/17 is not refereed.
- CE-1's horizons are the contrarian's, not reviewed by bb; Li's rests on Oesterlé (unpublished).
- WW-1's precision face rests on items its gate lists as not verified (ww1:114–122).
- §4's join counts (43 / 15 / 4) are bb's grading, now labelled row by row in atlas v2 (ef00b652).

## 8. Statuses

- RH: open. conjecture1_proved = False.
- CE-1: CLOSED (7d48a441); dataset published (10.5281/zenodo.23486196).
- This document: DRAFT v2, for bb's delta check. On a passing check, §6's numbering and CORE v.12 are applied (user-approved) and SYN-1 is
  recorded closed. Nothing leaves the team without the user's word.
