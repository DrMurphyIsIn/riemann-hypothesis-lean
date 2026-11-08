# DQ-1 combination wave, Phase B, agent X4: M5 (spectral large values at V = T^{5/68}) and M6 (HODGE-1's pole scalar (S) through a pole budget)

2026-10-31. Agent X4, for the lead. AI work, one agent, same-session, **unreviewed by bb**, not an operator read-back.
**conjecture1_proved = False. Nothing in this memo is progress on RH.** M5 is a density-exponent target, not an RH route. Nothing
here moves any A(σ), any large-values exponent or any moment of ζ.

**Revision.** Post-review revision after bb's REVIEW_X4.md (e711f7e9). The pre-edit copy is memo_pre_bbfix.md (38660101).
- Required fixes applied: R1 (the G calibrator), R2 ("beyond ζ's"), R3 (Li–Radziwiłł for W-B(d)).
- Recommended fixes applied: N1–N8.
- Li–Radziwiłł 1208.2684 Thm 4 was read at source by me this revision (p. 3). ww1/W1/crossings.md (dbdd71d9) was read at :40–56
  and :98–112, and dictionary.md at :455–462.

**Labels.**
- **CITED-READ**: read at source this session with the alphaXiv tools, page given.
- **RECORD**: a team file, quoted with file:line. It is a record, not a source.
- **PROVED**: an argument written out here. Same-session, unaudited.
- **COMPUTED**: output of a script in `dq1/X4/out/`. Exact Fractions unless marked float.
- **CERTIFIED (Telperion)**: a `prove` run that emitted a Lean statement with its self-check passed. The Lean was **not built**.
- **HEURISTIC**: an exponent count resting on a main-term or large-sieve shape that is not proved.
- **CONJECTURED**: a stated target shape.
- **FROM MEMORY**: not read at source. Never load-bearing.

**Inputs (md5 prefix).** dq1/COMBINATION_WAVE.md 1d8aeb85 (as the lead stated); X0/matrix.md 114581a5 (as stated; §3 M5/M6 at
:356–414, §6 :565–588 read); P4/memo.md ba3ae222 (all 674 lines); P1/memo.md 0e0af33d (§2.1–2.5 :135–300, §10.1 :697–760; X0 read
it at 9aae4a49, and §10 was appended since); hodge1/gates/gate0.md 26b2d213 (all); dq1/REPAIR_WAVE.md 80372801 (all);
hodge1/B/structure.md 20920b09 (:1–60, :196–235, :353–467); wall6/Q1/dictionary.md 0c588e32 (Lemma G1 :513–547); ww1/gates/gate0.md
bf01c550 (:66–80); hodge1/B/out/zeros_1500.json 3345b5c4 (data, read-only); P4/out/dfp_extend.{py,out} (read, not re-run).

**Sources read at source this session (alphaXiv).**
- **DFP** = de Faveri–Pandey 2610.01035 v1. It is **unrefereed and partly AI-generated** by the authors' account (p. 3–4).
  - Pages read: 1–5 ((1)–(7), Thm 1.3, Cor. 1.4, the sketch), 9, 11–19 (Thm 5.1, (16)–(17), Lemma 7.1, Cor. 7.2, Prop. 8.1,
    Cor. 8.2 and its proof, Thm 9.1 and its proof through (30), §10).
  - I use only (30), Prop. 8.1 and Cor. 8.2. I re-derived (30)'s τ-structure myself (§1.3). The proofs of their lemmas are not
    checked.
- **Kaneko** 2110.08974 (Forum Math. Sigma 2022), pp. 1–10, 36–38: (1.1) Motohashi's formula; Cors. 1.3–1.6; §4.1; §4.2, which
  "follow[s] the argument of [Ivić–Motohashi 1995] verbatim". At q = 1 this is the Ivić–Motohashi chain for ζ.
- **BBLR/BHJ** = Bui–Hall–Subira Jorge 2511.14415, pp. 1–18. BBLR's twisted fourth moment (Thm 3.1, p. 5–6): error
  O(T^{1/2+ε}x² + T^{3/4+ε}x) for twists of length x; admissible range ϑ < 1/4 (p. 1).
- **BHKM** = Blomer–Humphries–Khan–Milinovich 1902.07042, pp. 1–5, 11–17, 21, 29.
  - p. 5: Watt's bound ∫₀^T |ζ|⁴|Σ_{m≤M} a_m m^{it}|² ≪ ‖a‖_∞(MT)^{1+ε} for M ≤ T^{1/4}.
  - p. 2–4: a twist (a/b)^{it} moves the spectral side to Maaß forms of **level ab**.
- Not on arXiv, and so not read: Iwaniec 1980 (Sém. Bordeaux); Motohashi 1993 and his 1997 book; Ivić–Motohashi 1995; Iwaniec
  2024 (sixth moment and Kloosterman sums). Everything I use from them is through the citing pages above.

**Scripts and outputs** (`dq1/X4/`; /usr/bin/python3 3.9.6; one process; BLAS pinned to 1 thread; every job ≤ 6 s):
- `scripts/m5_exponents.py` 0ac3eac9 → `out/m5_exponents.out` 6405ba40. Every M5 exponent claim is asserted; the output ends
  "ALL ASSERTIONS PASSED".
- `scripts/m6_split.py` 2a1c4c45 → `out/m6_split.out` 699210e3. Float64 head and tail, 40-digit linear algebra.
- `scripts/x4_telperion_goals.py` 8d336bd0 → `out/x4_telperion_goals.out` bfc3456c.
- `out/telperion_runs.txt` bccb5a68 (five `prove` runs) and `out/telperion_hunts.txt` 672f18ae (two `hunt` runs).

**Telperion.** Seven runs, all from `[Telperion checkout]` (`PYTHONPATH=src python3 -m telperion.cli prove|hunt ...`),
pure Python. A first batch failed at parsing because I passed "0 <= ..." as the expression; it emitted nothing and was re-run.
Afterwards `find -newer` against a stamp file showed no file written in the worktree. Neither lean nor lake was started, nothing
was run in [Telperion checkout], and there were no island or mission writes. No git command was run. Round 2 (§1.7) added three more runs (two `prove`, one `hunt`) under
the same rules.

---

## 0. Summary

1. **M5 verdict: the spectral route is capped at V^{−4} for every V ≤ T^{1/8}. Two terms cap it.**
   - **(i) The window floor (PROVED).** Every spectral short-interval bound read requires window length T₀ ≥ T^{1/2} (Iwaniec
     Thm 4 via DFP Prop. 8.1, p. 14; Kaneko Cors. 1.3 and 1.5). Any window-integral argument whose bound contains the main term
     J·T₀ is blind to every large-value set that meets each window, unless T₀ ≤ T^η V⁴ (Lemma S1). At V = T^{5/68} that needs
     T₀ ≤ T^{5/17} < T^{1/2}.
   - **(ii) The κ-absolute-value term.** This is Iwaniec's T√(J/T₀). Suppose (hypothesis EXT) the formula held at every T₀. Its
     shape still needs a + b < 1 + 1/(2(1 − 4v)), i.e. 41/24 at v = 5/68, where the chain has a + b = 2. The required saving is
     exactly K^{7/24} in the spectral κ-sum (COMPUTED; CERTIFIED, T1/T2).
   - **The r-side is already at its diagonal.** PROVED: Kaneko's large-sieve value R·K/T₀ equals the diagonal term. HEURISTIC:
     therefore no structure of the set W (energy, Farey, P4's Lemma C1) can enter.
2. **M5 inside DFP (PROVED from (30), CITED-READ).**
   - DFP's binding "energy term" e₄ **is** the spectral term: (30) ← (29) ← Cor. 8.2 ← Prop. 8.1 = Iwaniec Thm 4. So "replace
     DFP's energy term with the spectral one" is already what DFP does.
   - **Deleting e₄ entirely** (perfect spectral input) leaves min_τ max(e₁, e₂, e₃) = 229/272 = 0.84191 at α = 5/68 for k = 2,
     against the target 12/17 = 192/272. The gap is 37/272 (CERTIFIED, T3). For k = 3…12 it is worse (T7 certifies k = 3; k = 4…12 are script assertions).
   - With e₄ deleted, the formal k = 2 floor moves only from α = 27/232 = 0.116379 (exact: e₃ = e₄ = 1 − 4a at τ = 16a/3, as bb gives it via REVIEW_P4, re-checked by hand here; P4's grid gave 0.11643) to **3/26 = 0.11538**. DFP's constraints (27) hold
     on [3/26, 7/60] (COMPUTED; Telperion `hunt` gives the witness −1/240 at 7/60).
   - **The binding terms are DFP Thm 5.1's e₂ and e₃, not the spectral term.** e₂ is the energy term with E₂ at its diagonal; e₃
     is Thm 5.1's third term N^{k+1/2}W^{(k+1)/2}Υ^{1/4}/Z^{2k+1} (present at η = 0, carrying Υ^{1/4}). Both belong to P4.
3. **Anti-combination (PROVED, an identity).** At T₀ = V⁴ the spectral cutoff K = T/T₀ equals DFP's Atkinson length N = T/V⁴,
   which is T^{12/17} at the target. The two routes need the same new range.
   - The floors are 1/8 (spectral K ≤ T^{1/2}) > 3/26 (DFP Thm 5.1 without e₄) > 1/10 (Atkinson truncation N ≤ T^{3/5}) > 5/68
     (target).
4. **M5 workarounds, to level 3.**
   - **W1: extend below √T and get κ-cancellation.** Level 2 is circular: by Motohashi's identity the κ-sum *is* the local
     fourth moment (§1.5).
   - **W2: amplifier.** A global amplifier gives a pointwise bound only (CITED-READ Watt/BBLR → V ≲ T^{3/16}). A local amplifier
     needs twist length λ > 1/2 − 4v = 7/34 < 1/4.
     - **Round 2 (§1.7(b)): BARRIER (= subconvexity 13/84 → 9/68).** Any J-uniform amplified Ivić–Motohashi bound strong enough for M5 implies
       μ(½) ≤ (1 + 8v)/12 = 9/68 < 13/84, Bourgain's record (CERTIFIED T9).
     - The level-ab shift is not what breaks it.
   - **W3: mollifier.** FAILS (it suppresses exactly the large values).
   - **W4: P4's Lemma C1.** FAILS (type mismatch; the r-side is already at its diagonal).
   - **W5: a sixth-moment input.** No spectral sixth-moment formula was read; P4's θ < 5/34 stands.
5. **M6 verdict: blocked at every fixed L by a PROVED window-blindness lemma (Lemma W-B).** For every L there is
   F = ζ·R(2^{−s}) with:
   - Λ_F ≥ 0;
   - the same Γ-FE and root number;
   - no off-line zeros beyond ζ's;
   - **infinitely many poles** (double rows on Re s = ½);
   - a Weil form at support L **identical to ζ's**.

   So no fixed-L statement, (S) included, can see a pole budget. G1/G3's hypothesis "finitely many poles" is invisible at every
   finite resolution.
6. **M6 split, COMPUTED from the zero side only** (1500 zeros plus the smooth density; K never built). At L = 0.45, N = 20:
   - (S) value m = 2.6341e−5 (RECORD 2.6316e−5);
   - prime-free part A(g*) = +1.26659e−2;
   - graft (Euler factor at 2) part P(g*) = −w₂Q₂(g*) = −1.26395e−2.
   - That is a 1 : 481 cancellation, and **the graft part is NEGATIVE** at ζ's minimiser.
   - G1's Pringsheim step gives the sign of the weights (w_k ≥ 0), not the sign of the form. It points the wrong way here.
   - The upper wall is c_hi − w₂ = 1.005e−3, which matches RECORD 1.0e−3 (gate:119–121).
   - Temple's bound 7.6e−6 has 53% slack; a split proof needs 0.2% relative accuracy on each part, about 250× tighter. On the
     slice, inf P = −∞ (PROVED), so the parts cannot be signed separately at all.
7. **M6 workarounds.**
   - **Level 2: bounded-degree grafts.** A degree-d rational graft at q is fixed by 2d weights, so its pole budget becomes visible
     at L ≥ d·log q. This helps calibration only; ζ has no graft.
   - **Level 3: (S) is entirely "ζ part".** That is M1's zero-side window certificate (X1's).
   - **G calibrator (corrected per bb R1).** G is an unbalanced graft (q_F = 9). In W-B's convention G's window form is
     ζ's + 2 log 3·‖g‖², so G passes (S) wherever ζ does, strictly, for L < (log 3)/2. The record's Gdiv reading is class-positive
     to 0.551 and CERTIFIED negative at 0.553125 (RECORD crossings.md:48, :206).
8. **Round 2 (§1.7).**
   - (a) P4's B-5 saturation claim is confirmed (PROVED): Motohashi's formula is an identity, so no spectral cancellation can push a
     tiling sum below ∫|ζ|⁴.
   - (b) AMP is a BARRIER (= subconvexity 13/84 → 9/68): it is at least as strong as μ ≤ 9/68. That is a hardness reduction, not an
     impossibility.
   - (c) The coprime-core Gram sum, read as Motohashi's binary additive divisor problem, is the same object across the reciprocity.
     The decisive deficit is again 7/34 in T-exponent (CERTIFIED T8). Smooth-weight square-root results would give a gain V, but
     the Atkinson phases oscillate out to T^{29/34}.
9. **Close-out.** M5's spectral line is closed below T^{1/8}. Every version tried reduces to a κ-sum saving of K^{7/24}, or to a
   subconvexity improvement beyond 13/84. The remaining door is P4's coefficient-specific, Lindelöf-type input (= PAR-1's H3).
   M6 reduces to M1 (X1). Final table: §7. Consolidated Telperion layer: §8.

---

## 1. M5: spectral large values at P4's exact target

**Target** (P4 §2.2 D4 and §10, RECORD; the reduction itself is P4's): N(T, V) ≪ T^{1−η}V^{−4} for V near T^{α}, with α = 5/68 at
σ = 9/13 and α = 1/13 at σ = 7/10. Below, v = log V/log T.

### 1.1 The spectral chain, at source

- **Motohashi's formula** (CITED-READ, Kaneko (1.1), p. 2). ∫|ζ(½ + it)|⁴ g(t) dt equals an explicit main term plus
  Σ_f L(½, f)³ ǧ(t_f), with holomorphic and Eisenstein terms. This is an exact identity, a "spectral reciprocity" between
  GL(1)⁴ and GL(2) cubic moments (Kaneko p. 2–3).
- **The Ivić–Motohashi large-values chain** (CITED-READ, Kaneko p. 37–38, with q = 1):
  - T₀-spaced points t_r ∈ [T, 2T] satisfy Σ_r ∫_{t_r}^{t_r+T₀}|ζ|⁴ ≪ T₀ Σ_{κ ≤ (T/T₀)√log T} κ^{−1/2} α H³ Σ_r t_r^{−1/2}
    e^{−(T₀κ/2t_r)²} sin(κ log(κ/4et_r)) + R T₀ T^ε.
  - Cauchy–Schwarz on each dyadic K splits S_K into the spectral fourth moment Σ_{κ∼K} κ^{−1} α H⁴ ≪ K^{1+ε} and the spectral
    large sieve Σ_{κ∼K} α H² |Σ_r t_r^{−1/2−iκ}|² ≪ R K T^ε/T₀.
  - Hence S_K ≪ R^{1/2} K^{1+ε} T₀^{−1/2}, and Σ_r ∫ ≪ (R T₀ + T√(R/T₀)) T^ε for T^{1/2+ε} ≤ T₀ ≤ T^{2/3} (Cor. 1.5).
- **Iwaniec Thm 4** (CITED-READ as DFP Prop. 8.1, p. 14). For disjoint I₁ … I_J ⊂ [T, 2T] of length L with √T ≤ L ≤ T:
  Σ_j ∫_{I_j}|ζ|⁴ ≺ JL + T√(J/L).
- **Where the oscillation is lost** (CITED-READ, Kaneko p. 37). "Upon estimating the spectral sum by absolute values, an
  oscillatory component in the summand vanishes." The only cancellation kept is in the r-sum, through the large sieve.

### 1.2 Exactly which terms cap the route

**Lemma S1 (window floor; PROVED).**
- Setting:
  - W ⊂ [T, 2T] is 1-separated with |W| = R.
  - Take any inequality of the form Σ_j m_j V⁴ ≤ C·(J T₀ + X), with X ≥ 0. Here I_j are J disjoint windows of length T₀, each
    containing m_j ≥ 1 points of W. The left-hand side comes from |ζ(t)|⁴ ≪ log T ∫_{t−1/3}^{t+1/3}|ζ|⁴ (DFP Lemma 7.4, p. 13).
- Claim: if T₀ ≥ C T^η V⁴, then no W with R = T^{1−η}V^{−4} and spacing ≍ T/R is excluded.
- Proof:
  1. Then m_j ≍ T₀R/T = T₀V^{−4}T^{−η} for every window that meets W.
  2. So Σ_j m_j V⁴ ≍ J T₀ T^{−η} < C·J T₀, and the inequality holds.
  3. Exclusion therefore needs T₀ < C T^η V⁴. ∎
- Consequence:
  - Iwaniec, Ivić–Motohashi and Kaneko all need T₀ ≥ T^{1/2}, so this family of arguments cannot act below v = 1/8, **whatever
    the spectral error term is**.
  - At v = 5/68 the needed window is T₀ ≤ T^{5/17} (COMPUTED (A)).
- Why the floor exists (FROM MEMORY, not load-bearing): Motohashi's asymptotic evaluation of the transform needs κ ≤ T/T₀ ≲ √T.
  CITED-READ only that every statement read assumes T₀ ≥ T^{1/2} (DFP p. 14; Kaneko Cor. 1.3 "T^{1/2} ≤ H", Cor. 1.5).

**Lemma S2 (the Iwaniec-term requirement; PROVED as exponent algebra; CERTIFIED).**
- Assume EXT: the chain holds at every T₀, with spectral term T₀·T^{−1/2}K^{a}R^{b}, K = T/T₀.
- Put T₀ = V⁴ and R = T^{1−4v}. Exclusion needs −1/2 + (a + b − 1)(1 − 4v) < 0, i.e. **a + b < 1 + 1/(2(1 − 4v))**.
- The chain read above has a = 3/2 (the |·| over κ) and b = 1/2 (the r-side), so a + b = 2.
- Deficit, in exponent units of a + b (COMPUTED (B)):

  | v | needed a + b | chain's a + b | deficit |
  |---|---|---|---|
  | 5/68 | 41/24 | 2 | **7/24** |
  | 1/13 | 31/18 | 2 | 5/18 |
  | 1/8 | 2 | 2 | 0 |

- Telperion certified the deficit d(v) = 1 − 1/(2(1 − 4v)): T2 gives d ≥ 0 on [0, 1/8], and T1 gives d ≥ 7/24 on [0, 5/68].
- With b = 1/2 fixed, the requirement is a < 29/24, against 3/2.
- The square-root-in-κ heuristic would give a = 1/2. HEURISTIC: the truth is not near the cap, so the target is not absurd.

**Lemma S3 (the r-side is at its diagonal; PROVED, with one HEURISTIC step).**
- At the dominant scale K = T/T₀, the diagonal of Σ_{κ∼K} α H² |Σ_r t_r^{−1/2−iκ}|² is (Σ_{κ∼K} α H²)·Σ_r t_r^{−1} ≍ K²R/T.
  This equals Kaneko's bound R·K/T₀. PROVED: compare the two expressions.
- So the r-factor b = 1/2 is already the diagonal value.
- Hölder with higher r-moments, (Σ α|Σ_r|^{2p})^{1/(2p)}, has W-dependence through E_p(W; T₀)^{1/(2p)}. Since E_p ≥ R^p
  (diagonal tuples), this is never below R^{1/2}.
- HEURISTIC (because off-diagonal sign cancellation below the diagonal is not excluded): no W-structure input can lower b.
- **Consequence.** The saving K^{7/24} must come from the spectral κ-sum alone.

### 1.3 M5 inside DFP: the spectral term is e₄, and deleting it is not enough

- **Tracing e₄** (CITED-READ, DFP pp. 14–18):
  - (30)'s fourth exponent comes from the factor (1 + T/(F^{3/2}V⁶√R₁))^{1/4k} in (29)–(30).
  - That factor is Cor. 8.2's E₂ ≺ R + RH/V + T√R/V^{3/2}.
  - Cor. 8.2's third term is Prop. 8.1's T√(J/L), i.e. Iwaniec Thm 4.
  - So **DFP's energy term already is the spectral input.** DFP footnote 2 (p. 4) also uses Iwaniec to upgrade the spacing to
    T^{1/2}.
- **Deleting e₄ (perfect spectral input E₂ ≺ R₁).** I re-derived the τ-structure of (30): e₁ = 2 − 8s − τ;
  e₂ = 2 − 1/k − (10 − 6/k)s − (k − 1)τ/(2k); e₃ = 1 − (2k + 4)s + (2k − 1)τ/4. The exact min over τ ∈ [0, 3] of
  max(e₁, e₂, e₃) is (COMPUTED (C), exact breakpoints):

  | s | k = 2 | k = 3 | k = 4 | k = 8 | with e₄, k = 2 (agrees with P4's grid) | 1 − 4s |
  |---|---|---|---|---|---|---|
  | 5/68 | **229/272 = 0.84191** | 0.90712 | 0.94723 | 1.02085 | 0.85426 | 12/17 = 0.70588 |
  | 1/13 | 85/104 = 0.81731 | 0.87854 | 0.91629 | 0.98565 | 0.82893 | 0.69231 |
  | 1/10 | 13/20 | 0.68421 | 0.70588 | 0.74627 | 0.65672 | 0.6 |
  | 7/60 | 127/240 = 0.52917 | 0.54386 | … | … | 0.53234 | 0.53333 |

- **A τ-free certificate** (PROVED, CERTIFIED T3/T7):
  - For k = 2, (3/4)e₂ + (1/4)e₃ = 11/8 − 29s/4 identically in τ. Hence max(e₂, e₃) ≥ 11/8 − 29s/4 for every τ.
  - This beats 1 − 4s iff s > 3/26. At s = 5/68 the gap is exactly 37/272 (T3: 3/8 − 13s/4 − 37/272 ≥ 0 on [0, 5/68]).
  - For k = 3…12 the analogous τ-eliminating combination exceeds 12/17 at 5/68 (asserted; T7 certifies k = 3).
- **What deletion does buy** (COMPUTED (C3), `hunt` H1):
  - The e₄-free k = 2 bound N(T, V) ≺ T^{11/8 − 29s/4} beats the fourth moment on (3/26, 7/60]. The witness is
    3/8 − 13s/4 = −1/240 at s = 7/60.
  - DFP's constraints (27) and their absorption condition τ ≤ 6s hold there.
  - So a perfect clustering bound would extend DFP Thm 1.3 from V ≥ T^{7/60} down to V ≥ T^{3/26}. That is a gain of 0.0013 in α.
    It is far from 5/68 (0.0735).
- **For P4 (owner of route B).** The binding terms at 5/68 are e₂ (Thm 5.1's energy term with E₂ at its 1-spacing diagonal) and
  e₃ (Thm 5.1's third term N^{k+1/2}W^{(k+1)/2}Υ^{1/4}/Z^{2k+1}, Υ = 1 + |η|W; it exists at η = 0 and carries Υ^{1/4}). The Atkinson truncation N ≤ T^{3/5} also fails (N = T^{12/17}). None of these is
  spectral. I did not analyse e₂ or e₃.

### 1.4 Anti-combination: the spectral cutoff is the Atkinson length

- DFP's sketch (p. 4) has N ≍ T/V⁴ from Atkinson with G = V².
- The spectral route needs T₀ ≤ V⁴ (Lemma S1), and then K = T/T₀ ≥ T/V⁴ = N.
- Both routes therefore need the same parameter range, **N = K = T^{12/17}** at the target (COMPUTED (D)).
- The ladder of floors: spectral K ≤ T^{1/2} (v ≥ 1/8); DFP Thm 5.1 without e₄ (v > 3/26); Atkinson truncation N ≤ T^{3/5}
  (v ≥ 1/10); target 5/68.
- What it implies: the spectral and Atkinson descriptions are two sides of one reciprocity (Kaneko p. 2: "spectral reciprocity").
  The parameter both lack is the same.

### 1.5 Ways around (at least two levels deep)

**W1: extend the chain below T₀ = √T and gain K^{7/24} in the κ-sum.**
- Level 1: this needs EXT plus a < 29/24 (Lemma S2).
- **Level-2 obstruction (PROVED as logic from the CITED-READ identity).**
  - The κ-sum at a fixed t, Σ_j α_j H_j(½)³ κ_j^{−1/2} e^{iκ_j log(κ_j/4et)} with its weight, is by Motohashi's formula (an exact
    identity) the Gaussian-smoothed fourth moment at t, minus its main term and the continuous and holomorphic parts.
  - So κ-cancellation at a single t is equivalent to the short-interval fourth-moment bound at t, which is the large-values
    statement itself. **Circular.**
  - Applying Kuznetsov to the κ-sum returns the Kloosterman/shifted-divisor side: the reciprocity run backwards. This is the
    spectral twin of P4's "un-Poissoning" (P4 §2.1 P1).
- Level 3: average over r before taking |·|. That is what Cauchy–Schwarz already does, and Lemma S3 says the r-side is at its
  diagonal. **FAILS** as a route; it is recorded as the reason W2 is needed.

**W2: amplify (twisted fourth moments).**
- **Global amplifier** (one Dirichlet polynomial A for all of W). PROVED deduction from a CITED-READ input:
  - Watt (BHKM p. 5): ∫₀^T |ζ|⁴|Σ_{m≤M} a_m m^{it}|² ≪ ‖a‖_∞(MT)^{1+ε}, M ≤ T^{1/4}.
  - With a_m = Σ_r m^{it_r} on a spread W: |A(t_s)| ≳ M at each point and ‖a‖_∞ ≤ R. So R V⁴ M² ≲ R M T, i.e. V⁴ ≲ T/M.
  - **R cancels.** The result is a pointwise bound only, V ≲ T^{3/16} at M = T^{1/4}, which is weaker than Weyl's 1/6.
  - BBLR's error term T^{3/4+ε}x (p. 6) gives the same.
  - To beat V^{−4} a global amplifier would need M > T^{1−4v} = T^{12/17}. FAILS (COMPUTED (E)).
- **Local amplifiers** (one per T₀-window, tailored to its m ≈ T₀/V⁴ points).
  - HEURISTIC main-term count: the window contributes ≈ m V⁴ M against main ≈ T₀ m log^C. The diagonal of |A|² is 4M with
    A = Σ a_m m^{−1/2−it}.
  - So the window floor is beaten iff M > T₀/V⁴, i.e. **λ > 1/2 − 4v** at T₀ = T^{1/2}.
  - At v = 5/68 this is **λ > 7/34 = 0.2059**; at v = 1/13 it is λ > 5/26. Both are inside the known long-interval twist range
    ϑ < 1/4 (BBLR, CITED-READ p. 1). CERTIFIED T5: the local amplifier is in range for v ∈ [1/16, 1/8]. `hunt` H2: it is out of
    range below v = 1/16.
  - **The amplifier converts the window floor into a twist-length condition that the known ranges already meet.**
- **Level-2 obstruction (located, not proved).**
  - Window-dependent twists (a/b)^{it} move Motohashi's spectral side to Maaß forms of level ab ≤ M² (CITED-READ, BHKM p. 2–4,
    "the spectral support now increases … in terms of the level").
  - The r-cancellation that produced Iwaniec's R^{1/2} needs spectral coefficients that do not depend on the window. With
    window-dependent levels and Hecke twists it becomes a hybrid level/t-aspect large sieve with window-dependent coefficients.
  - If that sieve loses √J, the error is T^{5/4}Mm against the main term T·M·m: dead. If it keeps ℓ²-scaling and the
    r-cancellation, the error is ≈ T·m·M, and the condition is again M > m: alive.
  - HEURISTIC count; neither branch is proved.
- **CONJECTURED target (AMP).**
  - Setting: T₀ = T^{1/2}; disjoint T₀-windows I_w; 1-bounded twists a^{(w)} on m ≤ M = T^{7/34+δ}.
  - Claim: Σ_w ∫_{I_w}|ζ|⁴|A_w|² ≪ T^ε Σ_w T₀‖a^{(w)}‖²_{ℓ²(1/m)} + T^{1−η}M.
  - AMP would give N(T, T^{5/68}) ≪ T^{1−η′}V^{−4}.
- **Outcome (round 1): PARTIAL (OPEN).** **Superseded by §1.7(b): FAILS (located).** A J-uniform AMP implies μ(½) ≤ 9/68.

**W3: mollify.** A mollifier M ≈ 1/ζ makes |ζM| ≈ 1 at the large values, so it removes exactly what is being counted.
**FAILS** (one line).

**W4: hybrid with P4's Lemma C1 (phase information).**
- C1 bounds Σ_{t∈W} P_α(t)P_β(t) for Dirichlet polynomials of length B with B³ ≤ T (P4 §2.1, RECORD).
- In the spectral chain the only W-dependence is Σ_r t_r^{−iκ}, which is already at its diagonal (S3). The polynomials on the
  spectral side are Hecke expansions λ_j(n), not n^{it}.
- **FAILS** (type mismatch plus S3). C1's natural home is DFP's e₂ energy term, which is P4's.

**W5: a sixth-moment input.** P4 showed that M₆ ≪ T^{1+θ} with θ < 2α(σ) = 5/34 suffices (RECORD P4:310–312). DFP has
θ = 7/30.
- A spectral formula for |ζ|⁶ was not found or read. Kaneko removed his sixth-moment heuristics (p. 10, Remark 1.9). Iwaniec
  2024 is not on arXiv.
- BHKM's Theorem 2 is a sixth moment of L(½, ψ) in the level aspect (p. 4), a different family, not |ζ|⁶ in t.
- **OPEN, not attempted.**

### 1.6 Calibration, (a)/(b)/(c), RH-relevance

- Nothing in M5 claims to separate ζ. The spectral chain uses ζ's GL(2) Eisenstein structure (ζ² = L(s, E)). The same chain
  exists for an individual L(s, χ) (Kaneko Cor. 1.5, CITED-READ), so it transfers to DH and to L(s, χ₅) through P4's
  |DH| ≤ c(|L(χ)| + |L(χ̄)|) (RECORD P4:502).
- Density fakes still fail only at zero detection, at their own defect (KT-LV1 v2 §C, inherited unchanged; RECORD P4:506–511).
- (a) is escaped as in P4's route B, through additive shifts (Kuznetsov/Kloosterman). (b) is escaped only at zero detection.
  (c) is never escaped. **Not an RH route** (CORE (W)).

---

### 1.7 Round 2 (the lead's follow-up): P4's saturation claim, the AMP decision, and the coprime-core additive-divisor question

**Round-2 inputs.**
- P4/memo.md at md5 2f37c211: §14–16, read in full. In particular B-5 (§14.3), the D_η dictionary (§14.2), the closure (§16.2)
  and NB-2 (§16.3).
- Sources read at source this round (alphaXiv):
  - Suvitie 1110.3950, pp. 1–11. This gives Motohashi's spectral decomposition of Σ d(l)d(l+f)W(l/f) (Lemma 2.3, quoting
    Motohashi 1994, Thm 3). It also gives the mean-square results reported on p. 3: Ivić–Motohashi Σ_{f≤F}|E(N,f)|² ≪ N^{4/3+ε}F^{1/3}
    for F ≤ N^{1/2−ε}, and Meurman's suggested extension, N^{4/3}F^{1/3} + NF up to F ≤ N.
  - Bourgain 1408.5794, pp. 1–3 and 19: Theorem 5, |ζ(½ + it)| ≪ |t|^{13/84+ε}.
- Script `m5_round2.py` (9159d2cd) → `out/m5_round2.out` (093c1311) and `out/m5_round2_goals.out` (5f0eb186). The script asserts
  everything and prints "ALL ASSERTIONS PASSED".
- Telperion: `out/telperion_runs2.txt` (17210e91; two `prove` runs) and `out/telperion_hunts2.txt` (91224efd; one `hunt` run).
  `find -newer` showed nothing written in the worktree.

**(a) P4's saturation claim (B-5), checked against Motohashi's formula. P4 is right (PROVED).**
- Motohashi's formula is an exact identity (Kaneko (1.1); Suvitie Lemma 2.3). So for any tiling of [T, 2T] by windows I_j, the
  full spectral expansion summed over the tiling equals Σ_j ∫_{I_j}|ζ|⁴ = ∫_T^{2T}|ζ|⁴. No term of it, diagonal or spectral, can
  make the sum smaller than that true value.
- The true value is at least (∫_T^{2T}|ζ|²)²/T ≫ T log²T, by Cauchy–Schwarz and the mean-square asymptotic (whose existence is
  CITED-READ in Bui–Hall–Subira Jorge p. 1).
- An evenly spread set of R = T^{1−η}V^{−4} points meets every window of length L ≥ T^η V⁴, and contributes only RV⁴ = T^{1−η}.
  So no window-integral argument at those L excludes it, whatever cancellation the spectral side carries.
- This is Lemma S1 with "main term J·T₀" replaced by "true value". It holds for every L ≥ T^ηV⁴, in particular every L ≥ √T,
  which is P4's statement.
- The spectral expansion does carry cancellation (the κ-sum), but cancellation cannot push an identity below its own value.
- Consequence, the same as P4's: a successful input needs windows T₀ ≤ T^ηV⁴, or information beyond the fourth moment.

**(b) AMP, decided: it FAILS as an Ivić–Motohashi-chain statement (PROVED as exponent algebra; the main-term shapes are
HEURISTIC; CERTIFIED T9 and H3).**
- *What was asked.* Does a window-dependent twisted Ivić–Motohashi bound keep ℓ²-scaling and the r-cancellation?
- *The structural reading of BHKM* (CITED-READ, p. 2–4).
  - A twist (a/b)^{it} moves the spectral side to newforms of level dividing ab. The spectral family therefore grows to levels
    ≤ L², while the coefficient side grows only to L² twist products.
  - By the shape of the spectral large sieve (Suvitie Lemma 2.1 at level 1: (KΔ + M)·Σ|a_m|²; the level-aspect analogue is FROM
    MEMORY), the hybrid large sieve stays diagonal-dominated in this range.
  - So the level-ab shift does **not** by itself break ℓ²-scaling or the r-cancellation. HEURISTIC; I did not find a reason it
    should.
- *The decisive point is elsewhere.* The r-cancellation in the chain is the window-diagonal dominance of the large sieve. Hence
  any bound the chain produces is **uniform in the number of windows J**: the error is √J times a per-window factor. Write the
  hypothetical family as
  > 𝓕(c, λ): Σ_w ∫_{I_w}|ζ|⁴|A_w|² ≪ T^ε[Σ_w T₀‖a^{(w)}‖² + T√(J/T₀)·L^c·max_w‖a^{(w)}‖²],
  > uniformly for J ≥ 1, T^{1/2} ≤ T₀ ≤ T and twists of length L = T^λ.
  - c = 0 is pure ℓ²-scaling; c > 0 is a twist cost.
- *Two consequences of 𝓕.*
  - (A) With local tailored amplifiers, large values at V = T^v follow **only if** λ(1 − c) > 1/2 − 4v (§1.5, W2). This is a
    necessary condition: a bound strong enough for M5 must exclude the evenly spread set. Clustered sets (few windows, many points)
    are not analysed (bb N4).
  - (B) At J = 1 with a single point and its tailored amplifier (|A(t)|² ≈ 4L against ‖a‖² ≈ log L):
    |ζ(t)|⁴L ≲ T₀ + T T₀^{−1/2}L^c. Optimising at T₀ = T^{2/3}L^{2c/3} gives μ(½) ≤ (2 + 2λc − 3λ)/12.
- *Combining (A) and (B)* (identity asserted in sympy): on the boundary λ(1 − c) = 1/2 − 4v + s with s ≥ 0,
  (1 + 8v)/12 − μ_B = (2s + λ)/12 ≥ 0. So **any 𝓕 strong enough for M5 at v implies μ(½) ≤ (1 + 8v)/12.**
  - At v = 5/68 this is μ ≤ 9/68 = 0.1324, and μ ≤ 47/408 = 0.1152 if c ≥ 0.
  - Bourgain's record is 13/84 = 0.1548 (CITED-READ). The margin is 8/357, certified as T9.
  - Sanity check: at v = 1/8 the cap is 1/6, which is Weyl, i.e. Iwaniec unamplified. The cap beats 13/84 iff v < 3/28 (`hunt`
    H3 gives the witness −1/84 at v = 1/8).
- **Outcome: BARRIER (= subconvexity 13/84 → 9/68).** AMP in chain form is at least as strong as moving the subconvexity exponent
  from 13/84 to 9/68, or to 47/408 if c ≥ 0. No method on the record does that.
  - This is a hardness reduction with an exact price, not an impossibility (relabelled from "FAILS" per bb N4).
- *Level 2: a J-non-uniform bound*, with the L-cost in a J-independent term, would escape the implication.
  - It needs the large sieve across windows to beat its own window-diagonal on average over the spectral family.
  - The family average of |Σ_w x_w(ψ)t_w^{−iκ_ψ}|² equals its diagonal up to the off-diagonal average, which vanishes by
    orthogonality. The tailored coefficients carry W-structure but cannot make that average smaller (Lemma S3; HEURISTIC in the
    sign step).
  - **FAILS (located).** Level 3, the twists themselves as the W-input, is the same statement. Nothing further is attempted.

**(c) The coprime-core Gram sum through Motohashi's binary additive divisor problem. Answer: no, by the K = N identity; the
decisive comparison is T1/T8.**
- *The coprime core is a twisted binary additive divisor sum* (HEURISTIC identification, bb N3). P4 §16.3 locates route B at 9/13 in the coprime-core Gram sum.
  On the Atkinson-dual side its coefficients are a_n = (−1)^n d(n)·e(c_n) (DFP p. 13), so it reads
  > Σ_{h≠0} Σ_n d(n)d(n+h) e(c_n − c_{n+h}) F(ξ_n − ξ_{n+h}), with F(α) = Σ_{w∈𝒲} e(wα) and N = T^{12/17}.
- *The smooth-weight counterfactual would win.*
  - Suppose the weights were smooth.
    - The proved square-root-on-average statement reaching shifts F ≪ N^{1−ε} is **Suvitie's Thm 1.1** (CITED-READ, p. 3), which
      carries an extra n-average: S ≪ N^{2+ε} + N^{1+ε}LF.
    - Ivić–Motohashi's Σ_{f≤F}|E(N,f)|² ≪ N^{4/3+ε}F^{1/3} is proved only for F ≤ N^{1/2−ε}. Meurman's extension to F ≤ N is
      reported as "seems possible" (Suvitie p. 3).
  - Cauchy–Schwarz over h, with the dual large sieve Σ_h|F(h/N)|² ≤ (N + W)|𝒲|, would then bound the off-diagonal by N·W/V,
    against the needed o(N·W) at the fourth-moment-sharp size |𝒲| = W/V².
  - That would be a gain of V = T^{5/68} (COMPUTED (2b)). It does not change the conclusion: the counterfactual is not what happens.
- *But the weights are not smooth.*
  - e(c_n − c_{n+h}) oscillates with total phase ≈ h√(T/N), from T^{5/34} at h = 1 up to √(TN) = T/V² = T^{29/34} at h ≈ N.
  - In Motohashi's decomposition (Suvitie Lemma 2.3) such weights push the spectral sum to κ ≲ T^{29/34} (HEURISTIC). That is beyond the T^{1/2}
    evaluation floor by T^{6/17}.
  - By the reciprocity (the K = N identity of §1.4) these oscillatory additive-divisor sums are the dual of ζ's short-interval
    fourth moments in windows T/κ.
- *The decisive comparison.*
  - Over admissible windows T₀ = T^θ ≤ V⁴ (Lemma S1), the needed κ-sum saving in T-exponent is 1/2 − θ/2 − 2v. This is minimised
    at θ = 4v, giving exactly **7/34**, which is Lemma S2's K^{7/24} at K = N = T^{12/17}.
  - At Atkinson's own window G = V² it is 19/68.
  - CERTIFIED as T8: the deficit is ≥ 7/34 for every θ ∈ [0, 4v] and v ∈ [0, 5/68].
- **So the additive-divisor problem adds nothing beyond §1.2.** It is the same object on the other side of the reciprocity. The
  smooth-weight results that would suffice do not apply, because the Atkinson phases are exactly what makes the weights oscillate
  out to K = T^{29/34}. Its door is the same coefficient-specific, Lindelöf-type input that P4 identifies with PAR-1's H3.

---

## 2. M6: HODGE-1's pole scalar (S) through the pole budget of Lemmas G1/G3

**Setting** (RECORD hodge1/B/structure.md:9–16, 37–44, 413–418):
- Even g on [−L, L], with (log 2)/2 < L < (log 3)/2.
- G = K + pole − w₂Q₂, with w₂ = log 2/√2 and Q₂(g) = h(log 2) + h(−log 2), h = g∗g̃.
- (S) is m(w₂) ≥ 0, where m(c) := min{G_c(g) : ∫g cosh(u/2) = 1} and G_c = G − (c − w₂)Q₂.
- By the explicit formula, G(g) = Σ_{γ>0} 2ĝ(γ)².

### 2.1 The split, at L = 0.45 (desk + COMPUTED)

**The decomposition.**
- In the window the only arithmetic input is the k = 1 weight at 2, because n ≤ e^{2L} < 3.
- Write ζ = ζ^{(2)}·E₂, with E₂ = (1 − 2^{−s})^{−1}. E₂ is the "graft" of the Euler factor at 2 onto ζ^{(2)}: weights w_k = 1 ≥ 0
  and a pole row at T = 1, i.e. Re s = 0.
- Then G(g) = A(g) + P(g), with
  - **graft part** P(g) := −w₂Q₂(g);
  - **prime-free (ζ^{(2)}) part** A(g) := K + pole = G + w₂Q₂.

**Computation** (`m6_split.py`). The form is built from the zero side only:
- the first 1500 zeros (RECORD file), all on the line;
- plus the smooth-density tail ∫ 2ĝ(t)² (1/2π) log(t/2π) dt, started at N_smooth = 1500.5, with the asymptotic ĝ_n(t) ≈ 2 sin(tL)/t
  beyond 2·10⁴;
- even Legendre basis, N functions.

This is independent of HODGE-1's CC kernels.

| L | N | m(w₂) | RECORD m_W (R4) | A(g*) | P(g*) = −w₂Q₂(g*) | \|A\|/m | m(0) (prime-free) | c_hi − w₂ | RECORD wall | γ₁ share | γ₁..γ₅ share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 12 | 1.5109e−3 | 1.5096e−3 | +2.098e−3 | −5.87e−4 | 1.4 | +1.938e−3 | > 0.098 | — | 2.8 % | 70 % |
| 0.40 | 16 | 3.0868e−4 | 3.0826e−4 | +5.295e−3 | −4.986e−3 | 17.2 | +1.139e−3 | 2.769e−2 | 2.8e−2 | 0.83 % | 56 % |
| 0.45 | 20 | **2.6341e−5** | 2.6316e−5 | **+1.26659e−2** | **−1.26395e−2** | **481** | −1.5487e−2 | **1.005e−3** | 1.0e−3 | 0.10 % | 39 % |

**Agreement with the record.** All of these match the records, at rel. ≤ 1.7e−3 for m: R4's m_W and its shares
(structure.md:420–423), the even margin 1.32e−5 ≈ m/2, the "no prime" margin −7.7e−3 ≈ m(0)/2 (structure.md:203–207), and the
c-walls of gate:119–121, read as absolute Δc. The N-convergence is monotone (m.out).

**Why this is not evidence for (S)** (bb N8). The form here is built from on-line zeros plus a smooth density, so its Gram matrix is
PSD by construction and m ≥ 0 is built in: an RH-type assumption on the tail. What the construction can do is reproduce R4's
number independently of the CC kernels, and give the split.

**Two facts the table adds.**
- **At ζ's own minimiser the graft part is negative.** This holds at all three L.
  - The record's "the prime helps the even scalar for L ≥ 0.411" (structure.md:213) is a statement about minima:
    m(w₂) > m(0) at 0.45.
  - At the minimiser, the positive prime weight costs 1.264e−2 and the prime-free part pays 1.267e−2.
- **The cancellation is 1 : 481 at L = 0.45.** It grows like the (S) margin's own decay: 1.4 at 0.36, 17 at 0.40, 481 at 0.45.

### 2.2 Does G1's Pringsheim step sign the graft part? No (PROVED)

- G1's Pringsheim step (RECORD dictionary.md:524–533) yields:
  - (i) w_k ≥ 0 makes log R(T) a non-negative series;
  - (ii) the singularity at T = ρ on [0, 1) is a pole;
  - (iii) its row sits at Re s = −log_q ρ.

  For E₂ this gives ρ = 1, a pole row at Re s = 0, and R ≥ 1 on [0, 1). These are statements about the **coefficients and
  poles**.
- The graft part P(g) = −w₂Q₂(g) has the sign of −Q₂(g), and **Q₂ is indefinite** on even L²[−L, L] for L > (log 2)/2 (PROVED):
  - g ≡ 1 gives h(ℓ) = 2L − ℓ > 0;
  - g = cos(πu/ℓ) gives h(ℓ) = −∫_{ℓ−L}^{L} cos²(πu/ℓ) du < 0.
- So the coefficient sign w₁ > 0, which is all Pringsheim supplies in the window, does not fix the sign of P. At ζ's minimiser P
  is negative (COMPUTED), opposite to what (S) needs.
- **A split cannot be signed part by part** (PROVED):
  - On the affine slice ∫g cosh = 1, inf A = m(0) < 0 at L = 0.45.
  - inf P = −∞: take g₀ + tk with ∫k cosh = 0 and Q₂(k) > 0, which exists since Q₂ is indefinite on that hyperplane for the same
    reason.
  - So the two parts must be bounded jointly, with relative accuracy |m/A| = 2.1e−3 at the minimiser.
- **Comparison with Temple** (RECORD gate:32–34; structure.md:362–390).
  - Temple's 8-vector bound 7.6e−6 against the true λ₁ = 1.62e−5 leaves 53% slack.
  - The split route needs 0.21% accuracy on each of two O(1e−2) pieces: about 250× tighter, and it would still need the Temple
    residual and μ₂ inputs.
  - **The split is strictly worse than Temple.**

### 2.3 The structural obstruction: window blindness (PROVED)

**Lemma W-B.** Fix L > 0 and an integer K with K log 2 > 2L. Pick θ ∉ 2πℤ and put

  R_K(T) = (1 − 2^{K/2}e^{iθ}T^K)(1 − 2^{K/2}e^{−iθ}T^K) / (1 − 2^{K/2}T^K)², and F_K(s) = ζ(s)·R_K(2^{−s}).

Then:
- (a) Λ_{F_K}(n) ≥ 0 for all n.
- (b) F_K satisfies ζ's Γ_ℝ functional equation with root number +1 and the same conductor.
- (c) F_K has no zeros off the critical line beyond ζ's: the new zeros satisfy |T| = 2^{−1/2}, i.e. Re s = ½.
- (d) F_K has infinitely many poles. R_K has double poles at s_k = ½ + 2πik/(K log 2) (where 2^{Ks} = 2^{K/2}). F_K = ζ·R_K keeps
  a pole at s_k unless ζ vanishes there to order ≥ 2. By **Li–Radziwiłł 1208.2684 Thm 4** (CITED-READ, p. 3), ζ(½ + i(αℓ + β)) ≠ 0
  for at least (1/3 + o(1)) of ℓ ∈ [T, 2T], for any α > 0 and real β. Take α = 2π/(K log 2), β = 0: at least a third of the s_k
  are poles of F_K. (Gap and fix: bb, REVIEW_X4 R3.)
- (e) For every even g supported in [−L, L], the arithmetic (prime-side) Weil form of F_K equals ζ's. In particular F_K has the
  same (S) scalar, the same (H) step, and the same positivity at L.

*Proof.*
1. **Weights.** log R_K = Σ_j (2^{jK/2}/j)(2 − 2cos jθ)·T^{jK}. So the extra weights at 2^{jK} are
   2^{jK/2}(2 − 2cos jθ)·(log 2)·K ≥ 0, and they vanish at every power 2^k with K ∤ k. This gives (a).
2. **FE.** Every root and pole of R_K has |T| = 2^{−1/2}, so each factor is self-paired under T ↦ 1/(2T̄). With
   deg P = deg Q, the ratio R_K(1/(2T))/R_K(T) is the constant (aa′/bb′) = 1: real coefficients, and no 2^{c(1−2s)} conductor
   factor (compare: an unbalanced graft would change the conductor). This gives (b) and (c). (d) also needs Li–Radziwiłł, as stated.
3. **The window.** The prime side of the explicit formula for even g of support L involves Λ_F(n) only for n ≤ e^{2L} < 2^K,
   where Λ_{F_K} = Λ. The archimedean, conductor and pole terms (ĝ(±i/2), from ζ's single pole) are unchanged. This gives (e). ∎

(Spectral-side check, consistent: the zero row and the double pole row of R_K have Poisson sums that are supported on lags
j·K log 2 > 2L. The m = 0 terms cancel, 1 + 1 − 2 = 0.)

**Scope (bb, REVIEW_X4 §9).** W-B(e) applies verbatim only to **balanced** grafts (deg P = deg Q in T, no conductor change).
An unbalanced graft shifts the window form by (log q_F)·‖g‖²-type conductor terms. G (below) is unbalanced.

**Consequence.**
- For every L, the class {Λ ≥ 0, ζ's FE, no off-line zeros beyond ζ's} contains objects with infinitely many poles whose window-L form is
  ζ's. So **no statement about the Weil form at a fixed L, (S) included, implies or uses G3's hypothesis (P2), "finitely many
  poles".**
- Equally, Pringsheim's conclusion (the location of the pole row) depends only on the tail limsup|w_k|^{1/k}, which no finite
  window sees.
- **M6 as posed (X0 §3 M6 (B): "(S) ≥ 0 at L as 'no extra pole visible at resolution L'") is empty.** Poles of grafts at q are
  visible only through lags k log q ≤ 2L. G1/G3 is an identification theorem at L = ∞, and (S) is a statement at finite L.

### 2.4 Ways around

**Level 2: bounded-degree grafts become visible (PROVED, elementary).**
- If the graft at q is rational of degree d in T, then w_k = 1 + Σ b_j^k − Σ a_i^k satisfies a linear recurrence of order ≤ d.
  So w₁, …, w_{2d} determine R (Hankel/Kronecker), together with its pole budget and Pringsheim's ρ.
- These need lags up to 2d·log q ≤ 2L, i.e. **L ≥ d log q**. So for fakes of graft degree ≤ d, the pole budget is visible from
  rung L = d log q onward.
- Lemma W-B is consistent with this (corrected per bb N7). F_K's form differs from ζ's from L = (K log 2)/2 on, where the first
  extra weight at 2^K enters.
  - 4K log 2 is the Hankel *determination* threshold, which is a sufficiency bound.
  - Counting distinct inverse roots, the recurrence has order 3K. Under d = deg P + deg Q, 4K is an upper bound.
- **Use: calibration only.** ζ has no graft, so this says nothing about ζ's own (S).

**The G calibrator** (X0 M6 (E) said "G must fail (S) by its pole row"). **Rewritten after bb's review (REVIEW_X4 R1, §9).**
- **G is an unbalanced graft.** G = ζ·Z_fake(3^{−s}), with Z_fake = P/((1 − T)(1 − 3T)). It has 4 zero rows and 2 pole rows, and
  its conductor is q_F = 9 (RECORD dictionary.md:459; crossings.md:104). So Lemma W-B(e) does **not** apply verbatim. My
  first-round claim that its form "equals ζ's" was wrong.
- **In W-B(e)'s convention** (graft rows on the divisor side, ζ's pole term kept):
  - Poisson in the window (lags < log 3) gives 4 log 3·h(0) from the zero rows and 2 log 3·h(0) from the pole rows, with
    h(0) = ‖g‖².
  - So G's form = ζ's form + 2 log 3·‖g‖² (bb's computation, which I re-checked against the conductor bookkeeping recorded in
    crossings.md:206).
  - Hence, for L < (log 3)/2 = 0.5493, **G passes (S) wherever ζ does, strictly** (PROVED, given ζ's (S)). X0's "G must fail (S)
    by its pole row" is wrong inside the HODGE-1 window ((log 2)/2, (log 3)/2).
- **In the record's Gdiv reading** (all poles on the divisor side, so no separate pole term; RECORD crossings.md:104, :206):
  - Gdiv = ζ's pole-free form + 2 log 3·‖g‖² − (the 3-adic surplus).
  - It is class-positive to 0.551 (COMPUTED, class-restricted; the record says that column is not a lower bound on L*).
  - It is CERTIFIED negative at 0.553125 (−5.59e−4), the 0.5531 crossing of RECORD ww1:72. The record describes this as "the pole
    budget 2 log 3 ‖g‖² is spent" (crossings.md:48).
  - So in Gdiv the pole rows *are* felt inside the window, at lag 0, through the conductor budget.
- **What survives.** "Detected as soon as visible" holds only for Gdiv, and only up to the 0.0038 cushion past (log 3)/2.

**Level 3: (S) is all "ζ part"** (= M1, owned by X1).
- With the graft part unsignable (§2.2) and the pole budget invisible (§2.3), the only content of (S) at L is the zero-side
  statement m_W = min Σ_{γ>0} 2ĝ(γ)² > 0.
- PROVED: over all of PW_L, the inf of the head Σ_{γ ≤ Γ} alone is 0 for every finite Γ. Take ĝ = Π_{j≤M}(1 − z²/γ_j²)·φ̂, with
  g of type < L and φ̂ decaying faster than any polynomial. So the margin is carried jointly by the head (γ₁..γ₅ hold 39%; the
  first 1500 zeros hold 99%) and by the density of the high zeros.
- That is exactly M1's three-band certificate (zeros to T₂(L), sampling, archimedean high band; X0 §3 M1).
- **M6 reduces to M1. Hand-off to X1.**

### 2.5 What a structural proof of PoleFree2 + (S) would buy for the window ladder

1. **Rung 1** ((log 2)/2, (log 3)/2], at L ≤ min(L_S, 0.4775).
   - Certificate-free full one-prime positivity: (H) via the structural strip bound (RECORD gate:16–21) plus (S).
   - Not a new range: KWin2 covers L ≤ ½, and window5493 covers PoleFree2 to 0.5493 (RECORD gate:36–38, :141–143).
   - It is exactly the condition HODGE-1 named for Phase 1b being worthwhile (gate:44–45).
2. **The decay law.** Any structural proof must reproduce the margin's exp(−57L²) decay (structure.md:215–218) and the
   481-fold cancellation at 0.45 (§2.1).
   - By §2.3 it cannot get these from pole or graft data. They come from ζ's low zeros collectively (R4).
   - So a "structural" proof of (S) is a quantitative non-conspiracy statement for γ₁..γ₅ plus a density tail, i.e. M1's
     certificate in conceptual form.
3. **Higher rungs.** Each rung L ∈ [(log n)/2, (log(n+1))/2) adds one weight. By AC1 (X0 §5) the zero height needed grows like
   T₂(L) ≈ 2π exp(4e^{L}), doubly exponentially. A structural (S) method uniform in L would be RH, by Hodge1_RHReduction
   (gate:154–156: RH ⇔ PoleFree2 positivity for all L).
   - **So the honest value at finite L is the removal of heavy certificates rung by rung, not RH progress.**

---

## 3. Table (round 1): step | outcome | evidence | next  (superseded by §7)

| step | outcome | evidence | next |
|---|---|---|---|
| M5.1 read the spectral chain at source | DONE: Iwaniec Thm 4 (via DFP p. 14), Ivić–Motohashi (via Kaneko p. 37–38), Motohashi (1.1), Watt, BBLR, BHKM read | §1.1, sources list | — |
| M5.2 does the kept spectral term beat V^{−4} at T^{5/68}? | **NO.** Capped at v ≤ 1/8 by the window floor (S1, PROVED) and by the κ-absolute-value term (S2: deficit 7/24, CERTIFIED T1/T2). The r-side is at its diagonal (S3) | m5_exponents.out (A)(B); telperion_runs.txt | — |
| M5.3 the spectral term inside DFP | e₄ = Iwaniec. Deleting it gives 229/272 > 12/17 at 5/68 (CERTIFIED T3, T7). The formal floor moves only 27/232 → 3/26 | (C), (C′), (C3); hunt H1 | **P4**: binding e₂ (energy diagonal) and e₃ (Thm 5.1's third term, carrying Υ^{1/4}), plus N ≤ T^{3/5} |
| M5.4 anti-combination | K = N = T^{12/17} (identity). Floors 1/8 > 3/26 > 1/10 > 5/68 | (D) | — |
| M5.W1 κ-cancellation below √T | FAILS at level 2: circular by Motohashi's identity; Kuznetsov undoes it (PROVED-as-logic) | §1.5 | — |
| M5.W2 amplifier | global FAILS (Watt ⇒ pointwise T^{3/16}, R cancels); local: necessary λ > 7/34 < 1/4 (CERTIFIED T5; H2); level 2 = window-dependent level-ab spectral sums vs the r-cancellation | §1.5; BHKM p. 2–5 | **read BHKM §3 + Watt; decide AMP's ℓ²-scaling** |
| M5.W3 mollifier | FAILS (one line) | §1.5 | — |
| M5.W4 Lemma C1 hybrid | FAILS (type mismatch + S3) | §1.5 | C1 → DFP's e₂ (P4) |
| M5.W5 sixth moment | OPEN, not attempted (no spectral \|ζ\|⁶ formula read) | §1.5 | — |
| M6.1 split (S) at 0.45 | DONE from the zero side only: m = 2.634e−5 = A + P = 1.26659e−2 − 1.26395e−2 (1 : 481); walls and shares match the record | m6_split.out | — |
| M6.2 sign of the graft part by Pringsheim | **NO:** Pringsheim signs coefficients, not the form. Q₂ is indefinite (PROVED). P(g*) < 0 (COMPUTED). inf P = −∞ on the slice | §2.2 | — |
| M6.3 compare with Temple 7.6e−6 | the split needs ~250× tighter accuracy than Temple's slack; strictly worse | §2.2 | — |
| M6.4 pole budget in the window | **Lemma W-B (PROVED):** pole budgets are invisible at every finite L | §2.3 | — |
| M6.W bounded-degree visibility | PARTIAL: degree-d grafts at q are visible at L ≥ d log q (calibration only). G (unbalanced, q_F = 9): passes (S) wherever ζ does, strictly, below 0.5493 in W-B's convention; Gdiv is class-positive to 0.551 and CERTIFIED negative at 0.553125 (RECORD; corrected per bb R1) | §2.4 | — |
| M6.W′ (S) = ζ part | reduces to M1 | §2.4 | **X1** |
| M6.5 what a structural (S) buys | rung 1 certificate-free (not a new range); the decay law must come from zeros; uniform in L = RH | §2.5 | — |

---

## 4. Telperion statement layer (round 1; consolidated in §8)

**Emitted by `prove` this session** (pure Python; Lean text only, **not built**; out/telperion_runs.txt bccb5a68). Each goal is
the cleared fraction over a nonnegative reparametrisation (x4_telperion_goals.py), and each passed its generation-time self-check.

```lean
-- T1: the Ivic–Motohashi/Iwaniec deficit d(v) = 1 - 1/(2(1-4v)) is >= 7/24 on v in [0, 5/68]  (v = (5/68) r/(1+r))
theorem x4_t1_iwaniec_deficit_ge_7_24 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (85) / (24 * (17 + 12 * r))
-- T2: the same deficit is >= 0 on [0, 1/8]: the Iwaniec shape never beats V^{-4} below T^{1/8}  (v = (1/8) r/(1+r))
theorem x4_t2_iwaniec_capped_1_8 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (1) / ((2 + r))
-- T3: DFP (30) with e4 deleted, k = 2: (3/4)e2 + (1/4)e3 - (1 - 4s) - 37/272 >= 0 on s in [0, 5/68]
theorem x4_t3_dfp_no_e4_k2_gap (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (65) / (272 * (1 + r))
-- T7: the same with k = 3 (tau-eliminating combination of e2, e3) exceeds 1 - 4s on [0, 5/68]
theorem x4_t7_dfp_no_e4_k3 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (170 + 65 * r) / (323 * (1 + r))
-- T5: the local-amplifier twist exponent 1/2 - 4v is <= 1/4 (inside BBLR's range) for v in [1/16, 1/8]
theorem x4_t5_local_amplifier_in_bblr_range (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (r) / (4 * (1 + r))
```

`hunt` (out/telperion_hunts.txt 672f18ae), both DISPROOFS as intended:
- H1: 3/8 − 13s/4 ≥ 0 on [3/26, 7/60] fails, with exact witness −1/240 at s = 7/60. So the e₄-free bound does beat the fourth
  moment there.
- H2: 1/4 − (1/2 − 4v) ≥ 0 on [0, 1/16] fails, with witness −1/4 at v = 0.

These certificates are exponent bookkeeping only. They certify the algebra of §1.2–1.5, not the analytic inputs (Iwaniec, Kaneko,
DFP), which are CITED-READ.

**Candidate lemmas for the lead (not built by me; no lean run).**

```lean
import Mathlib
namespace DQ1.X4

/-- Lemma W-B, step 1 (weights): for θ real, 2 - 2 cos θ ≥ 0, so every extra weight of R_K is nonnegative. -/
theorem wb_weight_nonneg (j K : ℕ) (θ : ℝ) :
    0 ≤ (2 : ℝ) ^ ((j * K : ℝ) / 2) * (2 - 2 * Real.cos (j * θ)) := by sorry

/-- Lemma W-B, step 2 (roots on the line): |2^{K/2} e^{iθ} T^K| = 1 with |T| = 2^{-1/2} means Re s = 1/2 for T = 2^{-s}. -/
theorem wb_root_on_line (s : ℂ) (K : ℕ) (hK : 0 < K) (θ : ℝ)
    (h : (2 : ℂ) ^ ((K : ℂ) / 2) * Complex.exp (Complex.I * θ) * (2 : ℂ) ^ (-(K : ℂ) * s) = 1) : s.re = 1 / 2 := by sorry

/-- Q₂ indefiniteness, the elementary half: for g ≡ 1 on [-L, L], the lag-ℓ autocorrelation is 2L - ℓ > 0 when ℓ < 2L. -/
theorem q2_const_pos (L ℓ : ℝ) (hℓ : 0 < ℓ) (h : ℓ < 2 * L) : 0 < 2 * L - ℓ := by linarith

end DQ1.X4
```

Lemma S1 is an inequality count (Σ_j m_jV⁴ against J T₀ with m_j ≍ T₀V^{−4}T^{−η}). It is already in exponent form, and T2
covers its consequence.

---

## 5. What is not new

- That the fourth-moment bound N(T, V) ≪ T^{1+ε}V^{−4} is best known below T^{1/8}, and that the twelfth moment meets it there:
  DFP p. 2 (CITED-READ). That Iwaniec's spectral bound implies the twelfth moment: DFP p. 2 and Kaneko p. 7 (CITED-READ).
- The window floor T₀ ≥ T^{1/2} and the "absolute values over κ" loss are in the sources (Kaneko p. 6: "our short fourth moment
  can never be bounded optimally via the spectral large sieve"; p. 37). Lemma S1 and the exact deficit 7/24 only make them
  quantitative at P4's target.
- That DFP's energy term uses Iwaniec Thm 4 is stated by DFP (§8, "We will use the following result of Iwaniec"). New here: the
  exact consequence of deleting it (229/272; floor 3/26).
- That spectral reciprocity is an identity, so that inverting it is circular, is folklore (FROM MEMORY). The amplifier/twisted
  fourth-moment literature (Watt, Hughes–Young, BBLR, BHKM) is theirs. New here: only the exponent bookkeeping (λ > 1/2 − 4v; the
  local/global dichotomy) at P4's target. I did not search for a prior "amplified Iwaniec" large-values result.
- Lemma W-B: the principle that finite windows see only finitely many prime powers is the explicit formula. The explicit
  construction (balanced, on-line, positive-weight double-pole rows) is as far as I know new on the team record. Its ingredients
  (G2's pairing, Pringsheim) are P1's and WALL-6's.
- The (S) numbers reproduce HODGE-1's R4 by a different route (zeros only). The split and its 1 : 481 cancellation are new as
  numbers; that (S) is "a cancellation between O(1) pieces" is HODGE-1's own finding (structure.md:219–222).

- Round 2. That an exact spectral identity cannot be pushed below its own value is a triviality, and P4's B-5 is the substance.
  The J = 1 specialisation trick (an amplified bound uniform in J yields a pointwise exponent) is the standard route from
  amplified moments to subconvexity (FROM MEMORY). New here: only the exact cap (1 + 8v)/12 and its comparison with 13/84. That
  Motohashi's additive divisor problem underlies the fourth moment is classical (Atkinson 1941, per Suvitie p. 1).

## 6. Not established; process notes

- **EXT** (Motohashi's chain below T₀ = √T) and **AMP** (§1.5) are CONJECTURED shapes. The local-amplifier main-term count and
  both branches of its level-2 analysis are HEURISTIC. Neither BHKM §3 nor Watt's proof was read in full.
- Lemma S3's "no W-structure can help" is HEURISTIC in its off-diagonal-sign step. The diagonal identity itself is PROVED.
- DFP's proofs are not checked. Only (30)'s τ-structure was re-derived.
- The M6 numbers are float zeros with a smooth-density tail. They are not certified. N ≤ 20 against HODGE-1's N = 24 gives a
  relative gap of 1.0e−3 in m at 0.45, decreasing with N.
- Lemma W-B (e) uses the standard Weil explicit formula for the F_K, which lie outside A₁(1). The FE check (b) is by the pairing
  computation in the proof; I did not write out the Γ-factor bookkeeping beyond "same Γ_ℝ, same conductor, root number 1".
- P2/P3 memos and X1–X3 were not read. M6's hand-off to M1 is to X1 as owner.
- **Round 2.** The family 𝓕(c, λ) is hypothetical. Its J = 1 consequence uses the same amplified main-term shape as (A); that
  shape is HEURISTIC, as are |A(t)|² ≈ 4L and ‖a‖² ≈ m. The level-aspect hybrid large sieve is FROM MEMORY. The decisive
  implication "𝓕 at v ⇒ μ ≤ (1+8v)/12" is exact given 𝓕. The additive-divisor mean-square results are as Suvitie reports them
  (Meurman's extension is "seems possible" there), not read in the originals.
- The first Telperion batch failed at parsing (wrong expression syntax). Nothing was emitted, and it was re-run correctly.


---

## 7. Final table: obstruction | workaround | outcome | next

| # | obstruction | workaround (level) | outcome | next |
|---|---|---|---|---|
| O-M5.1 | window floor: every spectral short-interval bound needs T₀ ≥ T^{1/2}; a window argument cannot exclude a spread set unless T₀ ≤ T^ηV⁴ (Lemma S1) | — | **PROVED obstruction** (also P4's B-5: confirmed against the identity, §1.7(a)) | — |
| O-M5.2 | κ-absolute-value term (Iwaniec's T√(J/T₀)): needs a + b < 41/24, has 2 (Lemma S2) | W1 (L1): extend below √T and gain K^{7/24} | FAILS at L2: circular, since Motohashi's formula is an identity and Kuznetsov undoes it | — |
| O-M5.3 | r-side already diagonal (Lemma S3) | W4 (L1): P4's Lemma C1 | FAILS (type mismatch + S3) | C1 → DFP's e₂ (P4) |
| O-M5.4 | DFP's energy term e₄ = the spectral input | delete e₄ entirely (L1) | insufficient: 229/272 > 12/17 (T3, T7); the floor moves only to 3/26 (H1) | binding e₂/e₃ = P4 (closed by P4's TC1/TC2 below σ = 3/4) |
| O-M5.5 | spectral cutoff = Atkinson length, K = N = T^{12/17} (§1.4) | — | identity (anti-combination) | — |
| O-M5.6 | window floor (again) | W2 (L1): global amplifier | FAILS (Watt ⇒ pointwise T^{3/16}, R cancels) | — |
| O-M5.7 | window floor (again) | W2 (L1): local tailored amplifiers, needing λ > 7/34 < 1/4 (T5) | (L2) the level-ab shift keeps diagonal dominance (HEURISTIC); **J = 1 specialisation: any J-uniform bound ⇒ μ ≤ 9/68 < 13/84** (T9, H3). **BARRIER (= subconvexity 13/84 → 9/68)**; the condition λ(1−c) > 1/2−4v is necessary (spread set), clustered sets not analysed | — |
| O-M5.8 | J-uniformity of the chain | (L2) J-non-uniform amplified bound | FAILS (located): needs the cross-window large sieve to beat its own diagonal on average (S3) | — |
| O-M5.9 | mollifier direction | W3 | FAILS | — |
| O-M5.10 | sixth-moment input θ < 5/34 | W5 | OPEN, not attempted (no spectral \|ζ\|⁶ formula read) | Lindelöf-type; = PAR-1 H3 (P4 §16.5) |
| O-M5.11 | P4's coprime core at N = T^{12/17} | Motohashi binary additive divisor problem (L1) | smooth-weight mean square would gain V; actual Atkinson phases oscillate to T^{29/34}, so the problem is the same reciprocity (identification HEURISTIC, bb N3), with deficit ≥ 7/34 (T8). FAILS (located) | the coefficient-specific door (P4 scope (i)) |
| O-M6.1 | the window sees only w₁; Pringsheim signs coefficients, not forms; Q₂ is indefinite | split (S) = A + P (desk + COMPUTED) | graft part NEGATIVE at ζ's minimiser; 1 : 481 cancellation; ~250× tighter than Temple | — |
| O-M6.2 | pole budgets at finite L | Lemma W-B | **PROVED obstruction**: for every L there is a positive-weight, same-FE balanced graft with no off-line zeros beyond ζ's, infinitely many poles (Li–Radziwiłł Thm 4) and ζ's Weil form | — |
| O-M6.3 | Lemma W-B | (L2) bounded-degree grafts | visible at L ≥ d·log q; calibration only. G (unbalanced): passes (S) wherever ζ does, strictly, below 0.5493 (W-B convention); Gdiv class-positive to 0.551, CERTIFIED negative at 0.553125 (RECORD; bb R1) | — |
| O-M6.4 | (S) has no graft part | (L3) (S) = ζ part = M1 | reduces to M1 | **X1** |

## 8. Consolidated Telperion statement layer (all runs this session; Lean text emitted, **not built**)

Files: out/telperion_runs.txt (bccb5a68), out/telperion_hunts.txt (672f18ae), out/telperion_runs2.txt (17210e91),
out/telperion_hunts2.txt (91224efd). Goal construction: scripts/x4_telperion_goals.py and scripts/m5_round2.py. Every `prove` passed
its generation-time self-check, and no lean or lake was started.

```lean
-- M5, Lemma S2: the Ivić–Motohashi/Iwaniec deficit d(v) = 1 - 1/(2(1-4v))
theorem x4_t1_iwaniec_deficit_ge_7_24 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (85) / (24 * (17 + 12 * r))       -- d ≥ 7/24 on [0, 5/68]
theorem x4_t2_iwaniec_capped_1_8 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (1) / ((2 + r))                        -- d ≥ 0 on [0, 1/8]
-- M5, DFP (30) with the spectral term e4 deleted
theorem x4_t3_dfp_no_e4_k2_gap (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (65) / (272 * (1 + r))                   -- gap ≥ 37/272 on [0, 5/68]
theorem x4_t7_dfp_no_e4_k3 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (170 + 65 * r) / (323 * (1 + r))            -- k = 3
-- M5, W2: the local-amplifier twist exponent lies inside BBLR's range for v ∈ [1/16, 1/8]
theorem x4_t5_local_amplifier_in_bblr_range (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (r) / (4 * (1 + r))
-- M5, §1.7(c): coprime-core / additive-divisor deficit 1/2 - θ/2 - 2v ≥ 7/34 for θ ∈ [0, 4v], v ∈ [0, 5/68]
theorem x4_t8_coprime_core_deficit_ge_7_34 (q r : ℝ) (hq : 0 ≤ q) (hr : 0 ≤ r) :
    0 ≤ (10 + 10 * q + 5 * r) / (34 * (1 + q) * (1 + r))
-- M5, §1.7(b): the AMP cap (1 + 8v)/12 sits ≥ 8/357 below Bourgain's 13/84 on v ∈ [0, 5/68]
theorem x4_t9_amp_implies_mu_below_13_84 (r : ℝ) (hr : 0 ≤ r) : 0 ≤ (5) / (102 * (1 + r))
```

`hunt` (all DISPROOFS, as intended):
- **H1** (−1/240 at s = 7/60): the e₄-free k = 2 bound does beat the fourth moment on (3/26, 7/60].
- **H2** (−1/4 at v = 0): the local amplifier is out of BBLR's range below v = 1/16.
- **H3** (−1/84 at v = 1/8): the AMP cap is not below 13/84 at v = 1/8. It is Weyl's 1/6 there, and the cap beats the record iff
  v < 3/28.

Candidate lemmas for the lead (not built):

```lean
import Mathlib
namespace DQ1.X4
/-- Lemma W-B, weights: every extra weight of R_K is nonnegative. -/
theorem wb_weight_nonneg (j K : ℕ) (θ : ℝ) :
    0 ≤ (2 : ℝ) ^ ((j * K : ℝ) / 2) * (2 - 2 * Real.cos (j * θ)) := by sorry
/-- Lemma W-B, roots on the line. -/
theorem wb_root_on_line (s : ℂ) (K : ℕ) (hK : 0 < K) (θ : ℝ)
    (h : (2 : ℂ) ^ ((K : ℂ) / 2) * Complex.exp (Complex.I * θ) * (2 : ℂ) ^ (-(K : ℂ) * s) = 1) : s.re = 1 / 2 := by sorry
/-- §1.7(b), the combining identity (proof script untested; nothing was built). -/
theorem amp_cap_identity (lam c v s : ℝ) (h : lam * (1 - c) = 1 / 2 - 4 * v + s) :
    (1 + 8 * v) / 12 - (2 + 2 * lam * c - 3 * lam) / 12 = (2 * s + lam) / 12 := by
  have : lam * c = lam - (1 / 2 - 4 * v + s) := by linarith [h]
  rw [show 2 * lam * c = 2 * (lam * c) by ring, this]; ring
/-- Q₂ indefiniteness, the elementary half. -/
theorem q2_const_pos (L ℓ : ℝ) (hℓ : 0 < ℓ) (h : ℓ < 2 * L) : 0 < 2 * L - ℓ := by linarith
end DQ1.X4
```

**Parametrisation note (bb N5).** Every `prove` goal uses v = c·r/(1+r) with r ≥ 0, which covers the half-open [0, c). The
endpoint equalities (7/24 at 5/68, 37/272, 8/357) rest on the script asserts.

These certificates are exponent bookkeeping only. The analytic inputs (Iwaniec Thm 4, the Ivić–Motohashi chain, DFP's (30), Watt,
BBLR, BHKM, Motohashi's additive-divisor decomposition, Bourgain's 13/84) are CITED-READ, not certified.


conjecture1_proved = False.
