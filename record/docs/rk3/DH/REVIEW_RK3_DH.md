# REVIEW_RK3_DH: bb's check of RK-3 track DH (the Siegel-zero dichotomy against RK-2's windows)

2026-11-06. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH or GRH, and nothing here excludes any
zero. conjecture1_proved = False.

**Objects** (md5s verified; read to EOF):
- rk3/DH/MEMO.md **15c7b15b**;
- PREREG.md 549e25ea (mtime 17:38:46; logged 17:39:14);
- PREREG_LEAD.md 9cf3bbf9;
- dh_arb.py c0f2f487;
- out/dh_arb.out 778a6ec7 and run.log.

**Sources read at source by bb:** BGTZ arXiv:2410.06082v3, all 15 pages (alphaXiv). Also the local Platt copy
wall7/R/refs/platt_grh_1305.3087.txt l.10–23.

## Verdict: PASS (CONFIRMED). Landau–Page strength, no more; NO, with no candidate and no STOP. Nits only

**Reproduction.** bb ran a copy of dh_arb.py (same md5) in its scratch directory. With timing lines stripped, **dh_arb.out is IDENTICAL**:
- sup δ_DH ≤ 0.049764052 on ℓ ≤ 2995.5;
- the analytic bound 0.0500022993;
- ℓ₀ = 15.02710409 and ℓ₁ ∈ [17.58, 17.59];
- L_D″ ≥ 66.3411;
- the control widths.

### The lead's three questions

- **BGTZ constants at source ✓.**
  - (1.2) McCurley: Re s > 1 − 1/(10 log max{q, q|Im s|, 10}), at most a single zero, simple, real, real quadratic χ₁ (p. 1).
  - Cor. 1.1 (p. 1):
    - hypotheses T ≥ 4, q > 400 000, β₁ > 1 − 1/(10 log q), β > ½, |γ| ≤ T;
    - c₁ = 10, c₂ = 1, c₃ = 107, c₄ = 1/16, in exactly the form of (1.3).
  - Thm 1.3 (pp. 2–3): M = Kq^{8θ+2ε}T^{4θ}. Cor. 1.1 = θ = ¼ with A = 3 (Prop. 2.3: 2.97655), and ε = ½ with B = 100 (Thm 2.7:
    "Hypothesis 2.5 holds with ε = ½ and B = 100", from Bordignon 800 (odd) and 100 (even)) (§3, p. 6).
  - Hypothesis 2.5: β₁ < 1 − B/(q^ε log²q), for L_q's real zero in McCurley's region. So ε_min = 100/(√q log²q) ✓.
  - Lemma 2.8: 0.72 ≤ L(1, χ₁)/(1 − β₁) ≤ 0.18 log²q, for q > 4·10⁵ ✓.
  - (4.2) a(n) = Σ_{d|n}χ₁(d) is nonnegative and multiplicative, with ζL(s, χ₁) ✓. (4.3) is an Euler product ✓.
  - Prop. 5.1's proof has F = L(s, χ)L(s, χχ₁) ✓. The positivity is (5.4) ✓.
  - Cor. 1.2 is ineffective and is correctly not used.
  - Lemma DH-0's lcm route uses ε_min at the LCM modulus. That is the smallest admissible ε₁, so the most favourable to DH: the right
    direction for the "DH is weak" claims.
- **The DH-2 proof ✓.**
  - Under case (i), the natural certificate does take the form B + E:
    R_K(g) = pair_η + Σ_on ĥ + Σ_off ĥ, and Σ_on ĥ ≤ Σ_on F̂ = pole_F + arch_F − primes_F − F̂(±iη) − Σ_off F̂,
    so R_K(g) ≤ B(g, F) + |Σ_off ĥ| + |Σ_off F̂|.
  - So firing means B + E < 0, and E ≥ 0 gives B < 0.
  - bb re-checked S's Theorem X̃ proof in REVIEW_RK3_S. Steps 1–5 bound the EXPRESSION B(g, F) from below using only F ≥ 0,
    F̂ ≥ |ĝ|², η < ½, Ω ≥ Ω(0) ≥ 0 (ℓ ≥ 7.60277) and Lemma A.0. No zero hypothesis enters.
  - B0's cover uses only ℓ < X̃. So the reduction is valid on [11.54667, 2995.455), and in particular on BGTZ's ℓ ≥ 12.90 ✓.
- **The controls' vacuity is disclosed correctly ✓.**
  - §0.6 and §5 say plainly that, as numerical exclusion tests, FC-A to FC-D cannot fail: no exclusion law exists, every control
    sits outside McCurley's width, and q < 4·10⁵.
  - Their content is the named failing step, structural, not a test. The failable tests are T1–T3 and the falsifiers of T4 and T6.
  - The named steps are right:
    - F_t: signed coefficients, not supported on prime powers;
    - E_Q: multiplicativity / the (4.3) Euler product, NOT positivity (c_E ≥ 0 to n ≤ 400).
  - bb recomputed the McCurley widths: q = 20: 0.03338; 232 / 235 / 403 / 427: 0.01836 / 0.01832 / 0.01667 / 0.01651 ✓.

### Checked ✓

- **DH-1 algebra.**
  - Numerator: ℓ/2 + 2 log ℓ − log 1600 − log M.
  - Monotone in ε₁, and in T where δ ≥ 0 (d/dM[log(a/M)/M] < 0 when log(a/M) > −1).
  - The all-q bound: (log ℓ − a)/ℓ ≤ e^{−(a+1)}.
  - bb hand-checked the values at ℓ = 2995.5 (0.049764) and at ℓ₀ and ℓ₁ ✓.
  - DH-1(d)'s non-implication (F_h) ⇍ DH is logically right: the strip ½ < β ≤ 1 − δ_DH has width ≥ 0.449.
- **DH-3.** The firing condition, steps 1–6, checks out:
  - I₀ ≥ e^{uL} − 1 − L for u ≤ 1;
  - Δ′ = δ*(ε₁) − ε₁ ≤ δ*(ε_min);
  - (1 + L)e^{−2ηL} decreasing for L ≥ L₀ ≥ 1.
  - Using McCurley's or DH's width at ALL heights favours the detector, so the bound L ≥ 66.34 is conservative for the claim.
  - The case D ≠ D₁ (target repelled, margin ≤ 0) ✓.
- **DH-5 and DH-4 (inspection) ✓.**
- **DH-6.** Two such D give q = lcm ≤ Q², and 1/(20 log Q) ≤ 1/(10 log q), so there are two zeros, counted with multiplicity, in
  McCurley's region for L_q, which (1.2) excludes ✓.
- **DH-1(e).** Platt, local copy l.10–23: t₀ = max(10⁸/q, 7.5·10⁷/q) + 200 (even q), resp. 3.75·10⁷ (odd q), for primitive χ with
  q ≤ 4·10⁵. So t₀ ≥ 450 ✓.
- **Scoring.** The T2 ℓ₁ MISS (17.58, against the registered [20, 80]) is honest. T1 and T3–T8 are HIT. LZZ is used only for T8 and
  is never load-bearing ✓.

### Nits

- **N-1 (Lemma R).**
  - "≤ 0.014 for ℓ ≥ 12.9" omits the factor ((sinh L + L)/(sinh L − L))^{1/2}, which is ≈ 1.47 at L ≈ 2.7. That gives ≈ 0.015.
  - "Relative order" also needs a lower bound on |O_η(g)| (the memo gives an upper one).
  - Label it an order-of-magnitude estimate. It is not load-bearing.
- **N-2 (DH-3 label).** The CERTIFIED bound L ≥ 66.34 uses N_K(1) from HSW, whose constants are Maple-numerical (rk2/A :238 label
  caveat). Carry that caveat. "Certified given HSW's count" is the accurate phrase.
- **N-3 (runs).** The header says "the only deciding run … 17:43:23–26", but §9 discloses three runs with code edits between them.
  Give the times of runs 1–2, confirm they postdate the PREREG (17:38:46), and call 17:43 "the run of record".
- **N-4.** MEMO :3 says "NOT reviewed by bb": update it.

**Final: PASS (CONFIRMED).** The proposed CORE sentence is fit as written.

AI review by bb, NOT an operator read-back. Nothing leaves the team without the user's word.

## Delta (2026-11-06): MEMO a1eb458f (pre-edit copy MEMO_15c7b15b.md verified); PASS

- **N-1 ✓.** Lemma R now says ≈ 0.015, with the factor ((sinh L + L)/(sinh L − L))^{1/2} ≈ 1.47 shown.
- **N-2 ✓.** DH-3 says "CERTIFIED given HSW's Maple-numerical count", in §0 and in §2 with the caveat (rk2/A :238).
- **N-3 ✓.** Three runs are listed, all after the PREREG: 17:42:44 (crashed), 17:43:01, and 17:43:23 (of record). The times come
  from tool-result timestamps, since runs 1–2 left no mtimes; this is disclosed, and logged in rk3/PREREG_LOG.md :8. bb cannot
  verify those times independently. They are consistent with the 17:39:14 PREREG log and with out/ at 17:43:26.
- **N-4 ✓.** The header and the §6 governance row are updated.
- PREREG, PREREG_LEAD and out/dh_arb.out are unchanged, and the diff is confined to the listed edits.
- **Final: PASS (CONFIRMED).** No open items.

AI review by bb, NOT an operator read-back.
