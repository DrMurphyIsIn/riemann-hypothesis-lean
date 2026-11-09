# G3: the hybrid scoping memo. Can a determinant-method input enter a family zero-free argument for the V2 windows? (v1.0.2 FINAL, 2026-10-28)

**v1.0.2 (FINAL)** applies bb's REVIEW_G3 (e32485f9, PASS; no re-review needed). The pre-edit copy is G3_HYBRID_2d408006.md.
- The explicit formula is relabelled CITED-READ + PROVED (§4.2).
- Row 7 is called the right direction (§4.1).
- §0 now reads "every h = 1-side statement".
- §4.4 adds the Page-shape comparison in c units.
- §7 records bb's (a)-(d).
- One small discrepancy: bb's table gives R(651) = 6.7396 where ours gives 6.7374. Recomputed by hand from w = 0.125435:
  9.11572 - 2.66689 + 0.28861 = 6.73744. The 0.002 difference changes nothing.

v1.0.1 applies the lead's three FYIs; the verdict is unchanged. The pre-edit copy is G3_HYBRID_4c17a5e7.md.
- bb confirmed G1 (REVIEW_G1 70254490), so SG1 now waits only on bb's review of G3.
- The σ*(q) yardstick is now G4's certified table (G4_CURVE 14ba0632; bb PASS, REVIEW_G4 1c638fac).
- Per bb's ruling (REVIEW_G4:82-94), §5 now states σ0(q) at every ladder q.
- Prop 4′ is noted in §6.

Author: the G3 agent (G programme), for the lead and for bb's review.
**This is an AI review, NOT an operator read-back.** Nothing here was published, posted or sent to anyone outside the team. No
external code was run (twinheterodox's note and v7 were READ only; their `verify_*.py` were not opened or run). No Lean. No
subagents. Requirement: G_PROGRAMME.md v1.6 §3 G3 and §4 KT-G0 (562e8f95); brief BRIEF_G124.md (2125a14d) plus the lead's G3
message. This is not RH work.

## KT-G0 branch (stated first): **Branch Z.** Programme D taken as a FAMILY ZERO-FREE argument (G_PROGRAMME:99-100).
Per the lead's 10-28 ruling (BRIEF_G124:13-23), Branch H (h = 1-using, V5, and D as a class-number argument) is out of scope and
is not assessed here.

Labels (COMMON.md): **PROVED** (proof in this memo), **CITED-READ** (file:line, read today), **COMPUTED** (g3_gates.py
11e2e763, output 4a9ac2d6; part letter A-F), **INFERRED**, **FROM MEMORY** (never load-bearing). `N:n` = the inert-mass note
`notes/quadratic-intervals/intervals.tex` at 18a1d9b (md5 a6eebdae); `P:n` = twinheterodox `versions/v7/proof.tex` at 18a1d9b
(md5 561df301); `V7R:n` = wed1/V7READ/V7READ.md (0e9b3796); `CH:n` = chung331/REVIEW_331.md (21771d7c).

---

## 0. Verdict: NAMES NO INPUT. SG1 is triggered.

**No determinant-method input that survives Gate 1 can reach the V2 windows.** The inputs fall into two classes, and both fail:

1. **h = 1 inputs. All are KILLED at Gate 1 (COMPUTED, part B).** These are R1 (p < q/4 inert), P_* = 500 inertness, R2
   (primitive principal values below (q/4)^2 are prime) and R3 (split primes are principal norms). Every h = 1-side
   statement in our sources is derived only through them. That includes the auxiliary inert prime, i.e. the lower bound for
   inert mass in intervals; the T(R) envelope; Chung's exact split set and L_norm; and U_q. (The note's Theorem 1, row 9, is
   determinant-side but not h = 1-side.)
   - Each of R1, R2 and R3 is FALSE on all eight ladder controls, at a small prime or value (q = 571, h = 5: the prime 5 splits,
     5 is not a principal norm, and 143 = 11·13 is a primitive principal value).
   - All of them HOLD on the h = 1 control q = 163.
2. **Field-general inputs. They PASS Gate 1, but cannot reach any window.** These are the inert-mass note's Theorem 1, an UPPER
   bound for inert mass (N:69-73), and its Corollary, L'/L(σ, χ) ≤ B_q = t/2 + 3 log(t+33) + 45 for σ ≥ 1 (N:184-193).
   - Both are proved for every primitive real χ (N:30-37, :60-62). Both hold on all 139 tested fields (COMPUTED, part C).
   - **But** the note disclaims any fixed zero-free half-plane (N:195-197, CITED-READ). The one route we know from them to real
     zeros is the explicit formula. That formula is CITED-READ (Kedlaya ch. 11, HTML:446-449), with Re B = -Σ Re 1/ρ
     PROVED (bb, REVIEW_G3:71-75). Its constants were also checked numerically to 3e-5 at q = 163 (COMPUTED, part F).
     That route gives at best 1 - β ≥ x_note(q) ≈ 0.0165-0.0168 on [200, 652].
   - That is short of the windows w(q) = 1 - σ*(q) ∈ [0.1254, 0.4401] by a factor of **7.6 to 26.1** (COMPUTED, part D).
   - It is weaker than QRH's 1 - β ≥ 1/8 at EVERY conductor (PROVED, §4.3), while every window lies strictly beyond QRH
     (σ*(q) < 7/8 for q ≤ 652).
   - **Structurally:** even the leading term t/2 alone exceeds the route's budget at 12 of the 137 conductors (q = 203-239). Where
     it does not, the budget leaves at most 3.50 for the additive constant, against the note's ≈ 56 (COMPUTED, §4.4). The note's
     own relaxation saturates t/2 (N:635-647).

**The two inputs the brief names, specifically:**
- **"A lower bound for inert-prime mass in intervals."** It is h = 1-derived (via R3; P:774-775, V7R:82-101), so Gate 1 kills it.
  It also points the WRONG WAY for a zero-free argument: inert primes enter L'/L(σ) with a + sign (PROVED, §4.1).
- **"Prime sparsity under character conditions."** Split sparsity below q/4 is R1: killed, and also the wrong direction.
  "Split primes are principal norms" is R3: killed. The note's split-gap corollary (N:512-525) is field-general but is derived
  from Theorem 1 (N:518-524), so it adds no information (INFERRED).

**Gate 2.** The survivor's implied σ0(q) = 1 - x_note(q) is between 0.9832 and 0.9836 at the eight ladder q. Every value is
ABOVE that q's Z_Q zero σ*(q), by 0.075 (q = 1003) to 0.423 (q = 203) (COMPUTED, g3_ladder_sigma0 4df04a17).
- So the survivor falls in bb's harmless blind spot (REVIEW_G4:87-88): it passes the controls trivially and fails on usefulness,
  not on Gate 2.
- For any strengthening that claims σ0(q) < σ*(q), the ladder has maximal power. The argument must then provably not apply to
  Z_Q (REVIEW_G4:84-93).
- The named step that Z_Q lacks is the Euler product N:485-496. It is FALSE for Z_Q at all eight controls and TRUE at 163
  (COMPUTED, part E; §5).

**SG1 (G_PROGRAMME:124).** G1 is DEGENERATE (G1_K2.md 51fbb077), and bb has confirmed it, scoped to OpenAI's architecture at
k = 2 (REVIEW_G1.md 70254490). G3 NAMES NO INPUT. **So SG1 is triggered, and the G programme closes with the memos as a written
negative.** bb's review of this memo is a PASS (REVIEW_G3.md e32485f9; KT-G0 (5) met).

---

## 1. Sources (md5 computed today, in the command that listed them)

| source | md5 | role |
|---|---|---|
| q78/G_PROGRAMME.md v1.6 | 562e8f95acc5f05f39f1d21b617e5e06 | requirement (§3 G3), KT-G0 (§4), SG1 (:124) |
| q78/G/memos/BRIEF_G124.md | 2125a14ddba0dcc083a0bec985d862ce | the lead's ruling (:13-23), constraints |
| q78/G/G_VARIATIONS.md v1.1 | 32f21168b7a417d5812ea61bb1cf0ae6 | V0 closed window (:18-24), V2 (:26-47), V5 (:76-89) |
| q78/REVIEW_G_PROGRAMME.md | 2ed45011c7acf7b04ec5b770b1b40a5e | F5 gates and ladder (:80-107) |
| q78/G/REVIEW_G_VARIATIONS.md | 9cddcc1a02494df90b57fc81b61717ae | U3 operational (:85-89), V5 (:120-134) |
| q78/G/memos/G1_K2.md | 51fbb077f8bf53ce02226b3f30adfedd | G1 = DEGENERATE (:18-56) |
| chung331/REVIEW_331.md | 21771d7c46b88179251046dd5558b484 | Chung's method class (CH:39-44, :150-191) |
| wed1/COMMON.md | 3aee8efbc039e7cd608bf54f2975b000 | governance |
| wed1/V7READ/V7READ.md | 0e9b37964e104b14d80ffbaa9a778900 | v7 h = 1 map (V7R:195-205); note reading (V7R:285-332) |
| twinheterodox intervals.tex @ 18a1d9b (clone wed1/V7READ/src, HEAD verified) | a6eebdae071dd604628b5e230b7954e2 | the field-general input |
| twinheterodox v7 proof.tex @ 18a1d9b | 561df301b74b60b2051fcc8b9f86b654 | R1 (P:137-140), S0 (P:141-143), R3 (P:774-775), P_* (P:814) |
| q78/bb_epstein_ladder.py / .out | 3df1abdbbec61cd06a3aa58763ca3e45 / 43df8f99d3241acb4028e3b7a24d4825 | ladder zeros |
| cmp1/reduction/rcs_grh.py (pinned; formula restated, file not imported or edited) | bfcf5805fd4d2106bd3b41612a00d2ed | d_M (rcs_grh:13, :19) |
| q78/G/memos/g4/g4_sigma_fund.out (G4, read only) | 0c4b1f7583377dc36815d3f568db451b | σ*(q) cross-check (part D) |
| q78/G/memos/G4_CURVE.md / REVIEW_G4.md / g4/g4_ladder_compare.out | 14ba0632c09bfb05c392cabc9eacd571 / 1c638fac90dee104b75cc9dcc13b96a5 / 0e274db363770646c6a6844bf31f0c90 | certified σ*(q) yardstick (bb PASS); ladder is structural (REVIEW_G4:70-94) |
| q78/G/memos/REVIEW_G1.md | 7025449008b975c1a2d5ffcaae209462 | G1 confirmed; Prop 4′ (:66-79) |
| q78/G/memos/REVIEW_G3.md | e32485f9d68117ed8c30009d3a59073c | bb PASS on G3; (a)-(d) |
| q78/G/memos/bb/ref_kedlaya_ch11_205e8a6e.html (bb's fetch of Kedlaya ch. 11) | 205e8a6e189330ed27346a81d5613322 | explicit formula, HTML:446-449 (read today) |

---

## 2. Inventory of determinant-method inputs, and Gate 1

"Uses h = 1 via" follows V7R:195-205 and CH:150-191. Gate 1 is a truth test of the INPUT itself on h > 1 fields
(G_PROGRAMME:106-108). The first counterexamples come from part B, which is exhaustive over the stated ranges.

| # | input | source | uses h = 1 via | Gate 1 |
|---|---|---|---|---|
| 1 | R1: p < q/4 ⇒ p inert | P:137-140 (h = 1 in the derivation, P:134-136) | itself | **KILLED.** False at all 8 controls |
| 2 | P_* = 500: p < 500 inert (v7 S2's G_small, G_res, G_coup) | P:814; V7R:105-106 | R1 | **KILLED.** First split prime 3, 5, 13, 3, 3, 11, 5, 11 |
| 3 | S0: q prime, q ≡ 3 (mod 8) | P:141-143 | R1 | **KILLED** at 203, 235, 299, 403 and 1003. TRUE at 211, 251 and 571 (h = 3, 7, 5). Even there it is a sub-family selection by an h = 1-like condition, which (S) forbids (G_PROGRAMME:15-17) |
| 4 | R2: primitive principal values < (q/4)^2 are prime | V7R:197 | itself | **KILLED.** First composite value 51, 55, 65, 63, 75, 121, 143, 253 |
| 5 | R3: split primes are principal norms (also Chung's "split primes ≤ P are exactly the prime values of N_D") | P:774-775; CH:170-173 | itself | **KILLED.** First non-principal split prime 3, 5, 13, 3, 3, 11, 5, 11 |
| 6 | Auxiliary inert prime in (U, 3U/2]: a LOWER bound for inert mass in intervals (v7 S1; our sieve) | V7R:82-101, :304-307 | R3 (plus the lattice shape from R1) | Its only proof is via R3, which is killed; for the family it is unproved (KT (1)). Wrong direction as well (§4.1) |
| 7 | Determinant envelope T(R) ≥ α log R - (β/4) log q - K (v7 S2; KC-1a S24) | V7R:103-106; CH:185-187 | P_* (R1) | **KILLED** with row 2. Its field-general residue is row 9 (INFERRED) |
| 8 | Chung's L_norm, and the outer U_q (Epstein = ζ_K) | CH:161, :170-173, :183 | R3 | **KILLED** with row 5 |
| 9 | **Note Thm 1:** I_χ(Y, X) ≤ (1/2) log(X/Y) + t/4 + log(t+33) + 18; **Cor.:** L'/L(σ, χ) ≤ B_q for σ ≥ 1; split-gap corollary | N:69-73, :184-193, :512-517 | none (any primitive real χ, either sign, any h; N:30-37, :60-62) | **PASSES** (§3) |
| 10 | van Dijk's cumulative bound, Kominers, Cairn's L'/L(1) < t/2 + 8 log t + 45 | quoted at N:105-110, :175-180 | none, per the note | Not read at source, so second-hand and not load-bearing. Same shape as row 9. Cairn's bound needs t ≥ 10, i.e. q ≥ 22027, which is outside the windows (N:179, CITED-READ) |
| 11 | KC-1a's field-general parts (Frobenius divisibility, the size bound); Chung's exact-rank theorem | CH:52-72; G_PROGRAMME:107-108 | none | These are nonvanishing and size tools, not prime-distribution inputs. Their field-general assembly IS row 9's mechanism (N:44-47, :115-122). INFERRED |

**Part A (COMPUTED), class numbers by reduced forms:** h = 4, 3, 2, 7, 8, 2, 5, 4 for d = 203, 211, 235, 251, 299, 403, 571,
1003. These match bb_epstein_ladder.out. The control 163 has h = 1.

**Part B control (COMPUTED).** At q = 163:
- no split prime < 163/4 (R1 holds);
- no composite primitive principal value < 1660 (R2 holds);
- no non-principal split prime ≤ 1e5 (R3 holds);
- the first split prime is 41, so P_* = 500 fails even at h = 1. That is consistent with v7 requiring q ≥ 2000 (P:816).

The test discriminates exactly as Gate 1 intends.

---

## 3. The survivor passes Gate 1 (COMPUTED, part C)

- **Theorem 1, as a truth test.** For each of the 139 fields (8 ladder controls, 163, and all 137 fundamental q in [200, 652])
  and all 1 ≤ Y ≤ X ≤ 1e7, computed exactly on the prime breakpoints:
  - the largest value of I_χ(Y, X) - (1/2) log(X/Y) is at most 0.046 of the note's allowance (worst case q = 163: 1.0515
    against 22.91);
  - at q = 571 it is 0.5100 against 23.26.
  - This is consistent with the theorem. It is NOT a proof; the theorem's proof is the note's.
- **The Corollary.** L'/L(1, χ_{-q}) was computed in Arb (acb_series.dirichlet_l). Controls: L(1, χ_{-163}) = π/√163 to 38 digits,
  and L(1) = πh/√d at 571, 203 and the others.
  - Over the window, L'/L(1) ranges over [-1.3124, 1.6758].
  - At the ladder controls: 571: -0.2073; 1003: 0.7142; 163: 2.1683.
  - B_q is about 58.6-59.3. So the Corollary holds everywhere tested, by a factor of about 35.
- **U3 (operational form, REVIEW_G_VARIATIONS:85-89).** The input is stated for every primitive real χ as a function of real
  t = log q, and uses no per-χ data. It satisfies U3 and U4 (INFERRED from N:60-73).

---

## 4. Why the survivor cannot reach the windows

### 4.1 Direction (PROVED)
For σ > 1, L'/L(σ, χ) = -Σ_p χ(p) log p · p^{-σ} / (1 - χ(p) p^{-σ}) (the Euler product; N:485-496).
- An inert p (χ(p) = -1) contributes +log p/(p^σ + 1) > 0.
- A split p contributes -log p/(p^σ - 1) < 0.
- So an UPPER bound for L'/L needs an upper bound for inert mass and a lower bound for split mass. That is row 9's direction.
- A LOWER bound for inert mass (row 6), or sparsity of split primes (rows 1 and 5), can only bound L'/L from below.
- INFERRED in general: inert excess is what a real zero near 1 produces, so such inputs are consistent with the zero, not
  against it.
- **Row 7 (T(R)) is the RIGHT direction.** It is a lower bound on split mass (bb, REVIEW_G3:54-59). It dies on its HYPOTHESES (P_*
  inertness and an inert auxiliary R, both false on most of the family), not on direction.

### 4.2 The route (the explicit formula: CITED-READ + PROVED; numerically consistent)
- **The source (CITED-READ, Kedlaya ch. 11, bb's copy G/memos/bb/ref_kedlaya_ch11_205e8a6e.html, HTML:446-449, read today).**
  For primitive χ of conductor N, with a = 0 or 1:
  L'/L(s, χ) = -(1/2) log(N/π) - (1/2) Γ'/Γ(s/2 + a/2) + B(χ) + Σ_ρ (1/(s - ρ) + 1/ρ).
- **The constant (PROVED; bb, REVIEW_G3:71-75; standard, Davenport ch. 12).** Re B(χ) = -Σ_ρ Re 1/ρ. This follows from the
  functional equation ξ(1 - s, χ̄) = ε ξ(s, χ), using B(χ̄) = conj B(χ) and the fact that ρ ↦ 1 - ρ̄ permutes the zeros.
- **The formula.** With a = 1 (odd χ) and ψ(1) = -γ, the result is exact:
  Σ_ρ Re 1/(1 - ρ) = L'/L(1, χ) + (1/2) log(q/π) - γ/2.
  Every term on the left, (1 - Re ρ)/|1 - ρ|^2, is positive.
- **The check (COMPUTED, part F; now a consistency check, not the basis).** At q = 163, 218 zeros with |γ| ≤ 100 were found on the line, against a main term of 218.4.
  Their sum plus the tail estimate is 3.85420, against 3.85423 for the right side. That is a difference of 3e-5.
- **The bound.** A real zero β ∈ [σ*, 1) brings its partner 1 - β (functional equation, real χ). Dropping all other zeros gives
  1/(1 - β) + 1/β ≤ L'/L(1) + (1/2) log(q/π) - γ/2.
  Inserting the Corollary gives 1/x + 1/(1 - x) ≤ E(q) := B_q + (1/2) log(q/π) - γ/2, with x = 1 - β.
- **Why σ = 1 is optimal (INFERRED).** For σ > 1 the left side decreases and ψ((σ+1)/2) increases, while B_q is constant.

### 4.3 What it gives against the windows (COMPUTED, part D; σ*(q) = d_M^{-1}(q))
σ*(q) is computed B-free in Arb. It agrees with G4's certified table (G4_CURVE 14ba0632, bb PASS) to within 1.5e-12 at all
137 q. That is consistent with G4's lo-hi widths of about 1e-12, which carry the e^{-π√q}-sized B correction. G4's table is the
yardstick; nothing below depends on digits beyond the fourth.

| q | h | σ*(q) | w = 1 - σ* | x_note | w / x_note | budget R(q) | t/2 | B_q | L'/L(1, χ_{-q}) |
|---|---|---|---|---|---|---|---|---|---|
| 203 | 4 | 0.55988 | 0.4401 | 0.01684 | 26.13 | 2.263 | 2.657 | 58.59 | -0.327 |
| 239 | 15 | 0.67774 | 0.3223 | 0.01679 | 19.19 | 2.701 | 2.738 | 58.69 | -1.088 |
| 244 | 6 | 0.68672 | 0.3133 | 0.01679 | 18.66 | 2.761 | 2.749 | 58.70 | -0.641 |
| 299 | 8 | 0.75317 | 0.2468 | 0.01673 | 14.76 | 3.390 | 2.850 | 58.82 | -0.897 |
| 403 | 2 | 0.81460 | 0.1854 | 0.01664 | 11.14 | 4.483 | 3.000 | 58.99 | 1.505 |
| 547 | 3 | 0.85641 | 0.1436 | 0.01655 | 8.68 | 5.841 | 3.152 | 59.17 | 0.696 |
| 571 | 5 | 0.86120 | 0.1388 | 0.01653 | 8.40 | 6.053 | 3.174 | 59.19 | -0.207 |
| 651 | 8 | 0.87456 | 0.1254 | 0.01649 | 7.60 | 6.737 | 3.239 | 59.27 | -0.632 |

- **The scale.** Over all 137 q, w/x_note runs from 7.60 (q = 651) to 26.13 (q = 203). The route's implied σ0(q) = 1 - x_note is
  at least 0.9831.
- **Weaker than QRH everywhere (PROVED, given the route).**
  - B_q > 45 and (1/2) log(q/π) - γ/2 > -0.32 for q ≥ 3, so E(q) > 44.
  - 1/x + 1/(1 - x) is decreasing on (0, 1/2) and equals 9.14 at x = 1/8. Hence x_note < 1/8 for every q.
  - The windows require MORE than QRH's 1 - β ≥ 1/8: w(q) > 1/8 for q ≤ 652 (G_VARIATIONS:24; REVIEW_G_VARIATIONS:46).
  - So no window is reachable by this route from this input.

### 4.4 Structural, not just a matter of constants (the IDEAL and the REACHABLE kept apart)
**Budget.** R(q) := 1/w + 1/(1 - w) - (1/2) log(q/π) + γ/2 is the largest uniform bound on L'/L(1) for which this route still
excludes [σ*(q), 1).

**IDEAL (per conductor; a FINITE check, which U3 forbids as a proof; orientation only).**
- The EXACT L'/L(1, χ_{-q}) lies below R(q) at all 137 q (smallest margin 1.159, at q = 232).
- So the route itself is not the obstacle. With perfect per-χ information it would exclude every window.

**REACHABLE by a determinant input of the note's shape, L'/L(1) ≤ t/2 + C.**
- **Leading term.** t/2 alone exceeds R(q) at 12 of the 137 q (203, 211, 212, 215, 219, 223, 227, 228, 231, 232, 235, 239). The
  worst deficit is 0.394, at q = 203. So at the bottom of the window even C = 0 fails, and a leading coefficient below 1/2 would be
  needed there.
- **Additive constant.** Elsewhere C must be at most R(q) - t/2, which is at most 3.50 (at q = 651). The note has
  C = 3 log(t+33) + 45, about 56: B_q - R(q) ≥ 52.5 over the whole window.
- **Coefficient 1/2 is where the note's own relaxation sits.** Its limiting model satisfies all the leading interval
  inequalities and has (1/t) L'/L(1) → 1/2 (N:635-647, CITED-READ). The note scopes that model as a relaxation only (N:649-655). It
  is therefore INFERRED, not proved, that interval-mass inputs cannot push the coefficient below 1/2.
- **The Page-shape framing (bb, REVIEW_G3:111-115; INFERRED, standard).** Any bound L'/L(1) ≤ (1/2 + o(1)) log q + C gives, by
  this route, only a Page-shaped width 1 - β ≳ 1/(log q + C').
  - In G4's units, the survivor delivers c = x_note·log q = 0.0895 (q = 203) to 0.1069 (q = 651). That is ≈ 0.09-0.11.
  - G4's c_req is 0.81-2.50 on [200, 652]: 2.338 at q = 203 and 0.813 at q = 651 over the fundamental q (g4_sigma_fund.out
    0c4b1f75), and 2.50 at q = 200 (V2).
  - Reaching the windows needs L'/L(1) ≤ R(q) ≈ 2.3-6.7, an O(1) bound, not an O(log q) one. No interval-mass input of the
    note's kind delivers that.

---

## 5. Gate 2 (COMPUTED, part E)

- **The ladder is structural (bb, REVIEW_G4:72-80, INFERRED there).** Z_Q = 2(M + E) with |E| ≤ e^{-π√q}, so each ladder zero
  is σ*(q) + O(1e-12). A claim σ0(q) < σ*(q) is exactly a claim that excludes h = 1 at q. Any argument that does not use L's
  Euler product would then also cover Z_Q, and so it would be falsified (REVIEW_G4:82-93).
- **σ0(q) at each ladder q, as bb requires (COMPUTED, g3_ladder_sigma0.py 46ed3ede, output 4df04a17).** σ0 = 1 - x_note.

| q (h) | 203 (4) | 211 (3) | 235 (2) | 251 (7) | 299 (8) | 403 (2) | 571 (5) | 1003 (4) |
|---|---|---|---|---|---|---|---|---|
| survivor's σ0(q) | 0.983157 | 0.983169 | 0.983202 | 0.983222 | 0.983275 | 0.983364 | 0.983467 | 0.983632 |
| Z_Q zero = σ*(q) (G4) | 0.559884 | 0.602890 | 0.669934 | 0.698095 | 0.753171 | 0.814600 | 0.861199 | 0.908341 |
| σ0 - σ* | 0.4233 | 0.3803 | 0.3133 | 0.2851 | 0.2301 | 0.1688 | 0.1223 | 0.0753 |

- **Coverage.** σ0(q) ≥ σ*(q) at every ladder q. That is bb's harmless blind spot (REVIEW_G4:87-88). The survivor passes the
  controls trivially and fails on USEFULNESS: it excludes h = 1 at no q (§4.3). **Gate 2 places no obligation on it.**
- **This memo does not rely on the ladder's discriminating power at the edge.** The kill is §4's usefulness gap, not Gate 2.
- **The named break, recorded for any strengthening aimed at the windows.** It is the Euler-product step N:485-496: the
  log-derivative is the prime-power series of a completely multiplicative ±1/0 function, with nonnegative prime-power terms.
  - Write Z_Q/2 = Σ a(n) n^{-s} with a(n) = r_Q(n)/2, and put L_Q = Z_Q/(2ζ) = Σ b(n) n^{-s}.
  - **At every control:**
    - -(Z_Q/2)'/(Z_Q/2) has a nonzero coefficient at a non-prime-power: n = 51, 55, 65, 63, 75, 143, 143, 253 for 203, ..., 1003
      (for example Λ_Q(143) = 9.9257 at 571).
    - b(n) differs from χ_{-d}(n) already at a prime (n = 3, 5, 5, 3, 3, 11, 5, 11).
    - b is not multiplicative (for example b(5·29) = 3 ≠ b(5) b(29) = 1 at 571).
  - **At 163 (h = 1), none of these occurs for n ≤ 3000.** There, Z_Q/2 = ζ_K and b = χ_{-163}.
- **The ladder zeros belong to Z_Q, not to L(s, χ_{-d}).** For example L(0.8612, χ_{-571}) = 0.69065 and
  L(0.9083, χ_{-1003}) = 0.37273, both > 0. So the input, which concerns χ, stays true on those fields, and no contradiction can
  arise from it there.
- **Note (INFERRED; the density statement is FROM MEMORY).** L_Q's prime coefficients are -1 on non-principal split primes. So a
  "χ_Q" version of Theorem 1 would see inert-like density 1 - 1/(2h) and would fail asymptotically. This is consistent with the
  break being at the Euler product.

---

## 6. KT-G0 checklist

- **(0)** No strip is claimed. The survivor's route would read: for odd primitive real χ of conductor q, no real zero in
  [1 - x_note(q), 1).
- **(1)** Load-bearing steps:
  - the Gate 1 kills (COMPUTED);
  - the survivor's statements and disclaimers (CITED-READ);
  - the direction lemma (PROVED);
  - "weaker than QRH everywhere" (PROVED, given the route).
  The explicit formula is CITED-READ (Kedlaya ch. 11, HTML:446-449) + PROVED (Re B; REVIEW_G3:71-75), and numerically
  consistent (part F). It carries the quantification in §4.2-§4.4. The verdict NAMES NO INPUT does not rest on it: the note itself claims no half-plane (N:195-197), and the brief's two named inputs are
  killed at Gate 1.
- **(2)** U3 and U4 hold for rows 9-11. Rows 1-8 fail U4.
- **(3)** Gate 1 was run first (§2). Gate 2 is §5. The DH zoo is not used: no member with a certified real zero in the strip was
  exhibited (G_PROGRAMME:115-116).
- **bb's Prop 4′ (REVIEW_G1:66-79, INFERRED there).** For a quadratic-only family, a fixed-ray-function signal breaks the Euler
  contract for EVERY target η: the trivial-class coefficient is 2η. So a Branch Z family argument cannot take its signal from the
  trivial class. G3 does not rely on this. The survivor's route builds no signal; it uses L's own Euler product (N:485-496). The
  two findings are consistent: what is missing is μ's sign at every prime (G1), or arithmetic of the right direction and strength
  (G3).
- **(4)** No parity claim. The determinant mechanism is the one Tao's sketch calls parity-breaking (G_PROGRAMME:53-54), but
  nothing here relies on that.
- **(7) Consequence audit.** The only consequence derived, 1 - β ≥ x_note(q), is implied by QRH at every q (§4.3). It is nothing
  false and nothing new. No "improvement" wording is used.
- **The lead's 10-28 ruling.** The windows at q ∈ (331, 652] correspond to the milestones 0.8564 (547) and 0.8134 (400) of
  G_PROGRAMME:19-24.
  - As class-number bounds these are superseded by Chung's D ≤ 331. That is THEIR CLAIM, not reproduced (CH:36).
  - As statements (S) about L-functions they are unaffected (BRIEF_G124:18-21).
  - Chung's own prime input (the exact h = 1 split set) is row 5. bb found that zero input adds nothing to their argument
    (CH:168-176), which is the converse of G3's question.

---

## 7. For bb (review), and the outcome

**bb's review (REVIEW_G3 e32485f9): PASS. "NAMES NO INPUT (Branch Z)" stands, and SG1 is triggered.** The four questions are
recorded here as answered:
- **(a) The Gate 1 table: CORRECT.** bb checked every first split prime and every first composite value by hand (REVIEW_G3:23-48),
  and confirmed that P_* = 500 is an R1 instance for q ≥ 2000 (:53).
- **(b) The route constants: CONFIRMED** from Kedlaya ch. 11 plus the Re B proof (REVIEW_G3:64-100). Applied in §4.2.
- **(c) The IDEAL/REACHABLE split: FAIR** (REVIEW_G3:102-115). The Page-shape framing was added in §4.4.
- **(d) Other right-direction inputs: none reach the windows** (bb, REVIEW_G3:117-127; FROM MEMORY there, not load-bearing).
  - The Siegel-zero determinant results (Green; Tao's sketch; OAI; Banks) are this same mechanism, "inert primes cannot
    dominate", and they are Page-shaped.
  - Banks gives (1 - β) log q ≥ 3.0e-3 for q ≥ 1e10 (G2 table; PAR-1 C). That is 270× to 830× below c_req, and outside the
    conductor range.
  - The field-general core of KC-1a and of Chung's method is nonvanishing and size tools. Their only prime inputs are the h = 1
    ones Gate 1 kills, or the note's mechanism.

**For the user:** nothing to decide. G1 is confirmed (REVIEW_G1) and G3 is PASSED (REVIEW_G3), so SG1 closes the G programme as a
written negative. The lead may write the closing record (REVIEW_G3:136-137). G2 and G4 are in flight. Whether they finish as part of the closing record is the lead's or the user's call. G4's
certified curve stays useful as the yardstick for any future zero-input result.

**Budget:** about 0.5 agent-day used, against the 1 estimated.

---

## 8. Files (q78/G/memos/g3/; md5 computed in the writing command)

| file | md5 |
|---|---|
| g3_gates.py | 11e2e763cf70997d5386eb8606cc5a75 |
| g3_gates.out (parts A-F; 101 s, single process, BLAS threads 1) | 4a9ac2d6114c5e7e4c271221249e6002 |
| g3_gates.err (timing only) | 6880517fcdd35a279b898ed433d9bb46 |
| g3_ladder_sigma0.py / .out (v1.0.1; §5 table) | 46ed3edea0557d035f241c393b1f4af0 / 4df04a17c28d4f54f224fadb6dbd21ff |
| G3_HYBRID_4c17a5e7.md (pre-edit copy, v1.0) | 4c17a5e79f6d7f91d6b8763b35466afe |
| G3_HYBRID_2d408006.md (pre-edit copy, v1.0.1) | 2d40800603adb2e4c25ee19b2d6808c3 |
| G3_HYBRID.md (this memo) | printed by the write command; see the reply |
