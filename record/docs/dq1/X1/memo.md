# X1: M1 (zero-side window certificate), T1 and M7 — combination wave, Phase B (agent X1, 2026-10-31)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: dq1/COMBINATION_WAVE.md (1d8aeb85) Phase B; dq1/X0/matrix.md (114581a5)
§3 M1, M7, §4 T1, §5 AC1/AC7, §6 ranks 1, 5, 8; dq1/REPAIR_WAVE.md (80372801).

**Labels.** PROVED = argued in full here (elementary). CERTIFIED(k) = machine-checked with trust class k: KERNEL (Lean kernel
artefact on disk, not re-run), ARB (python-flint ball arithmetic), FLINT (acb_dirichlet_zeta_zeros balls; rigour and
completeness as FLINT documents them, not independently certified), TPSD (Telperion `psd`: exact-rational LDLᵀ found and
re-verified by the pure-Python verb). COMPUTED = mpmath/float, not certified. CITED-READ = read at source this session with the
alphaXiv tools (page given). RECORD = a team file, quoted with file:line. FROM MEMORY = never load-bearing.

---

## 0. One screen

1. **The three-band inequality is written, with explicit tails, and its tails are negligible** (§2, PROVED; constants ARB).
   It is really two bands: a zero side (low/mid) and a prime side (high). At L = 1.15 the total tail is η ≤ 7.8·10⁻⁶⁰‖g‖²,
   using only the kernel-checked RH to height 11 000. X0's ε ~ 10⁻⁶ was far too cautious: the low band never touches the primes,
   so ε may be large (0.2–0.4), and the tails become super-exponentially small.
00000. **λ_max ROUNDING BUG (bb, 2026-10-31) and its fix (§17). The §16 R2 output is VOID.** The R2 and R1 certificates were
       re-run with upward-rounded λ_max strings:
       - **R2 (fixed): Q ≥ 1.4125e−43‖g‖² (even), ≥ 7.0794e−40 (odd), full class at L = 1.15.**
       - **R2 matching certified upper bound: λ*(1.15) ≤ 4.8118e−43.** So **1.4125e−43 ≤ λ*(1.15) ≤ 4.8118e−43**, a factor of 3.4.
       - **R1 (fixed): ≥ 3.7558e−35**, unchanged.
       - The values are identical to the void runs. The bug was a soundness gap of about 1e−16 in β, not a numerical effect at
         these margins.
       - The headline in item 0000 below now refers to the §17 re-run.
0000. **R2, L = 1.15 (§16; VOID as run, see 00000 and §17): approved by the user, gated on bb's PASS (REVIEW_X1_PILOT c674f388).
      Re-run CERTIFIED full class:**
      **Q(g) ≥ 1.4125·10⁻⁴³‖g‖² for every complex g ∈ C_c^∞(−1.15, 1.15).** By sector: even ≥ 1.4125e−43, odd ≥ 7.079e−40.
      - This is the first certified full-class window past Liu's 17/16, and past H's certified crossing 1.129493.
      - Paired control, same run, identical parameters: ζ passes, H is refused, and H is certified negative at L = 1.15 at
        −0.311100 (geometric side).
      - Cost: 330 CPU-s, 186 s wall, 1.0 GB for ζ; 407 CPU-s and 3.9 GB for the H run. An earlier attempt with 40-point quadrature
        refused itself: its quadrature radii of 8e−44 were too wide for a 1e−43 margin.
      - This is banking (it uses RH to 11 000), not RH progress. Release is the user's decision.
000. **Staged validation R0/R1 and controls F1–F3 (§15).** All pass. Everything below is CERTIFIED, full class, for all complex g.
     - **R0, L = 0.8:** Q ≥ 1.1220e−17‖g‖². That lies **inside Zhu's certified enclosure [8.9e−18, 2.27e−17]** and is sharper than
       Zhu's lower bound. Odd sector ≥ 1.122e−14, inside Zhu's odd [8.21e−15, 2.35e−14]. Cost: 11.7 CPU-s.
     - **R1, L = 17/16:** Q ≥ 3.7558e−35‖g‖², against Liu's 2⁻⁴⁹¹⁶² ≈ 10⁻¹⁴⁷⁹⁹. Combined with a new geometric-side certified upper
       bound 7.5211e−35, this gives **3.7558e−35 ≤ λ*(17/16) ≤ 7.5211e−35** (bounds rounded outward; §18). Cost: 128.5 CPU-s, 83 s wall, 0.97 GB.
     - **F1:** H is certified negative on the full class (−0.170514 at L = 1.14).
     - **F2:** the input verifier accepts 221/221 genuine zeros and refuses 75/75 of H's FF-row ordinates. Bypassing it would
       "certify" 1.68e−10 at L = 0.8, above Zhu's certified upper bound. So **input integrity is load-bearing** (bb N-f, §17).
     - **F3:** zeros rounded to 18 digits are refused at both R0 and R1, because the Arb balls explode.
     - **Measured total, all runs to date: about 22 CPU-minutes.** Extrapolated R2 (L = 1.15): about 4–6 CPU-minutes, 3–4 minutes
       wall, ~1.5 GB. **R2 is NOT approved and NOT run.**
00. **PILOT (§14, approved by the user 2026-10-31): a FULL-CLASS certificate at L = 1.0.**
    - **Q(g) ≥ 4.2169·10⁻³⁰‖g‖² for every complex g ∈ C_c^∞(−1, 1).** By sector: even ≥ 4.2169e−30, odd ≥ 1.0592e−26.
    - Combined with W1/gate0's certified upper bound 6.283e−30, this gives 4.2169e−30 ≤ λ*(1.0) ≤ 6.283e−30, a factor of 1.49. Zhu's
      reference value is 5.88e−30.
    - Measured cost: 56 CPU-seconds, 32 s wall at 8 workers, peak RSS 0.54 GB.
    - Built-in H control at L = 1.14: the same pipeline refuses H, and its proposal yields a CERTIFIED full-class witness
      Q^H(v)/‖v‖² = −0.170514 < 0 from an independent geometric evaluator.
    - Extrapolated cost at L = 1.15: ~5 CPU-minutes. The L = 1.15 run is NOT approved and has not been run.
    - Same-session AI work, not yet reviewed by bb.
    - bb's REVIEW_X1 (864097ed) fixes K1, K2 and C1–C3 are applied. The pre-edit copy is out/memo_pre_bbfix_e7469e23.md.
0. **CORRECTION (§13.3, after reading Zhu and Liu in full): the operator-norm lever in item 2 is NOT new.**
   - Liu's Thm B (17/16 window) already writes the prime part as an operator and proves it is bounded:
     M = (7/2)I − Σ c_n J_{log n} ⪰ (9617/10400)I, by a weighted Schur test (App. B.4, CITED-READ pp. 4, 14–15). That is
     ‖P_{17/16}‖ ≤ 2.5753 used in place of A_L = 6.34, with the archimedean floor A(t) ≥ 7/2 beyond Ω = 256.
   - Item 2's inequality is therefore prior art (Liu). What remains this memo's:
     - the smooth, exponential-type split, which makes the high band an exact Weil form of g₁ ∈ C_c^∞(−L′, L′) and avoids Liu's
       sharp-band complement estimate (δ = 2⁻⁴⁹¹⁵⁸);
     - the zero-side low band;
     - the path-graph chain bound and the iterated-weight Schur bounds across L (§13.1);
     - the T_op table.
   - The lead's description of it as a "genuine new lever" should be withdrawn.
2. **The high band needs the compressed prime operator's top eigenvalue, not the comb's sup** (the mechanism is Liu's; see item 0)
   (§3). The high band is the Weil form of a smoothed test function g₁ = g ⋆ ψ̌, which is supported in [−L′, L′]. So it is bounded
   below by ∫|ĝ₁|²(Ω − λ_max(P_{L′})) (PROVED, one line), where P_{L′} = Σ Λ(n)n^{−1/2}(τ_{log n} + τ_{−log n}) is compressed to
   L²[−L′, L′].
   - λ_max(P_L) ≈ 0.35·A_L, where A_L = 2S_L is the comb's mass. A PROVED chain bound and an ARB Schur test give rigorous upper bounds.
   - The reach threshold falls from T₂ = 2π e^{A_L} to T_op = Ω⁻¹(λ_max), roughly T₂^{1/3}. The table below is at L′ = L, i.e. the
     ε → 0 limit (bb C1). The operative value at ε = 0.4, L = 1.15 is T_op(1.35) ≤ 527 (old Schur), ≤ 204.9 (§13.1) or ≤ 1596
     (chain only):

     | L | T₂ (X0) | T_op, rigorous | T_op, numeric |
     |---|---|---|---|
     | 1.15 | 7.4·10³ | 165 | 77 |
     | 1.4939 | 2.8·10⁶ | 1.0·10³ | 441 |
     | 1.75 | 4.6·10⁸ | 1.2·10⁴ | 2.4·10³ |
     | 2.0 | 2.4·10¹¹ | 4.9·10⁴ | 1.8·10⁴ |

   - This removes X0's O-M1.2 (reach), so M7's Baker/Kronecker step is not needed.
   - It also gets around Zhu's barrier theorem (CITED-READ, arXiv 2608.24827 v2, Thm 1.4, Lemma 3.2), which binds only *pointwise*
     envelopes of the comb.
3. **CERTIFIED class-restricted Weil positivity, from the zero side** (§4). This holds for all g in the Legendre class V_N (degree < N):

   | L | N | Q(g)/‖g‖² ≥ | note |
   |---|---|---|---|
   | 1.15 | 128 | 2.4688·10⁻⁴³ | even sector; odd sector 1.0596·10⁻³⁹ |
   | 1.4939 | 96 | 1.2184·10⁻⁵⁵ | |
   | 1.130664 | 64 | 2.1047·10⁻³³ | H's certified crossing class |
   | 1.495117 | 64 | 1.2977·10⁻⁴² | EP5's certified crossing class |

   Trust: KERNEL (RH to 11 000) + FLINT (2000 zero positions) + ARB (Gram, tails) + TPSD (exact LDLᵀ) + CITED-READ (Trudgian's N(T)).
   **This is class-restricted, not POS(L).**
4. **Calibration WORKS on the same class** (§5). On the identical finite class V_64, W1's ARB-certified witnesses give
   Q^H ≤ −2.38·10⁻³ at L = 1.130664 and Q^{EP5} ≤ −8.74·10⁻⁶ at L = 1.495117. ζ is certified positive there. The pipeline also
   fails at its own input on H (off-line FF rows at height 1.18), EP5 (off-line zero 0.933 + 15.668i, ARB hole), DH (0.8085 + 85.70i,
   ARB) and EPQ2, because it needs "zeros on the line to T₀".
5. **Gaps (step ii)** (§6):
   - FLINT: max gap on [651, 2·10⁴] ≤ 2.5949 < π/L = 2.7318.
   - KERNEL sign points alone do NOT certify it: the max bracket gap is 3.406, and 182 bracket gaps are ≥ π/L. X0's O-M1.1 workaround
     fails as stated.
   - Neither is load-bearing any more: the class certificate drops all zeros it does not use.
6. **The obstruction that remains is precision, i.e. full-class completion at a margin of ~10⁻⁴³** (§7). Going from V_N to all of
   L²[−L, L] needs a head resolving frequencies to T♯ ≈ T_op + D(margin), with N ≈ eLT♯/2 modes. With §3 this is ≈ 2.8·10³ modes at
   L = 1.15, against ≈ 2·10⁴ for Zhu's reduction at L = 1.19. That is a 10–30 CPU-hour certificate, outside this wave's 30-minute
   limit. It is the single best next step (§9).
7. **What POS(L) means** (§8):
   - Window positivity at fixed L is a finite fragment, not RH. Our derivation *uses* RH to 11 000, so it is banking: KT-SYN item 3's
     "without the zeros" fails, exactly as X0 said.
   - A full-class rung at 1.15 would beat the best certified window on record (Liu, L = 17/16, CITED-READ) and pass H's crossing.
   - A zero-free rung at 1.4939 or 1.75 is no longer "computationally void" after §3, but it is still ~10⁴–5·10⁴ modes.
8. **Step 0 (added at the lead's request): T₂ is now fixed rigorously** (§1b).
   - T₂(1.15) ∈ [7427.0400, 7427.0444], a two-sided Arb bracket for Ω(T) = A_L. X0's 2πe^{2S_L} = 7427.0402 lies inside it. So X0's
     constant was right, including the factor 2.
   - The normalization is checked numerically: prime side = zero side to 1.6·10⁻¹⁸ at L = 1.0 and 7·10⁻¹⁹ at 1.15.
   - T₂(1.15) is within the kernel reach of 11 000. It leaves that reach at L = log 11/2 = 1.19895, where T₂ jumps to 31 535. The way
     around is §3's T_op, which stays ≤ 527 up to L′ = 1.35.
   - Gröchenig's maximal-gap theorem is read at source (Selvan, arXiv 2007.11282, p. 2; Thm 4.2 at k = 1, pp. 10–11). It needs a
     **global** sup gap below π/σ, and ζ's zero set fails that for every L > 0.111, because of the hole (−14.13, 14.13). So it cannot be
     applied to the zeros as X0 proposed. It is not used anywhere in §2.
9. **P2 coordination** (§3b). P2's Cesàro margin m_X(t) is this memo's Weil form restricted to the modulated boxes
   e^{−itx}1_{[−L,L]}, with X = e^{2L}. Dictionary checked; normalizations agree.
   - Correction to P2's point 4(b): the improvement is not confined to the box slice. For *all* g, λ_max(P_L) = (1.05–1.06)·A^C
     at every L in [1.0, 2.0] (COMPUTED). So the box is within 6% of the worst test function.
   - No duplication: P2 works on the prime side at t ~ 10¹³ on the slice; X1 works on the zero side at all g, at low height.

---

## 1. Inputs read

| file | md5 (8) | read |
|---|---|---|
| dq1/COMBINATION_WAVE.md | 1d8aeb85 | all |
| dq1/X0/matrix.md | 114581a5 | :1–60, :181–263 (M1), :416–441 (M7), :531–645 |
| dq1/REPAIR_WAVE.md | 80372801 | all |
| ww1/gates/gate0.md | (not re-hashed) | :1–140 (verdict, W3.2, statuses) |
| ww1/W1/crossings.md | (not re-hashed) | :1–140; grep for rows; out/cert_witnesses.json, out/cert_all_*.json (witness metadata) |
| ww1/W4/window.md, gates/kwin2_one_prime_decision.md | — | :1–80; all |
| governance/h11000/…, [Arda checkout] docs AUDIT_TESTIMONY_AND_ladder_h11000_kernel_A1, ANDURIL_H11000_LANE_NOTES | — | :1–80; :1–60 |
| wall7/gates/gate0.md :80–100; wall7/T/out/t_zeta_zeros.py, ladder_brackets.py :1–60 | — | provenance of FLINT zeros and ladder formats |
| wall6/Q1/dictionary.md (grep: FF rows), wall6/Q4/certs/holes_EP5_100.json, wall7/T/out/dh_offline_certified.json | — | calibration records |

Literature, CITED-READ this session (alphaXiv):
- Trudgian, arXiv 1208.5846 v2, Thm 1 and Cor. 1 (p. 1–2): |N(T) − (T/2π)log(T/2πe) − 7/8| ≤ 0.111 log T + 0.275 log log T + 2.450 + 0.2/T₀.
- Zhu, arXiv 2608.24827 v2:
  - §1.2 Thm 1.1 (one-stroke reduction, T₁ = 2πe^{A_L}), Thm 1.2 (certified full class, L = 0.8, 8.9·10⁻¹⁸);
  - §3 Lemma 3.1 (Ω(t) ≥ log(t/2π) − 1/t for t ≥ 15/4), Lemma 3.2 (sup comb = A_L), Remark 3.3;
  - §6 Table 1 (window floors, e.g. 5.88·10⁻³⁰ at L = 1.0; 2.04·10⁻³⁸ at 1.1; 7.94·10⁻⁴⁹ at 1.2);
  - §7 (L = 1.19 retracted; corrected cost T♯ ≈ 1.2·10⁴, N ≈ 2·10⁴); §14 Thm 1.4 (barrier for pointwise envelopes); §15.
- Liu, alphaxiv 2609.weil-positivity-riemann-zeta-bounds v1:
  - Thms A/B, full class, 2⁻¹⁵¹ at L = 1 and 2⁻⁴⁹¹⁶² at L = 17/16;
  - App. B.3: a row-sum bound for the full prime operator, 9617/10400 I ⪯ M ⪯ 63183/10400 I;
  - Obstruction Theorem (tail-dropping fails past log 8/2).
  Read: abstract, §1–3, §5–6 excerpts and App. A–F excerpts, not to EOF.
- Antony Selvan, arXiv 2007.11282 v1 (all pages returned):
  - p. 2: "Gröchenig in [9] proved that if sup_i(x_{i+1} − x_i) < π/σ, then any bandlimited function can be reconstructed
    uniquely and stably from its nonuniform samples". [9] is Gröchenig, Math. Comp. 59 (1992), which I did not read.
  - p. 4: B_σ = entire functions of exponential type ≤ σ that are L² on ℝ.
  - p. 7: ν₁ = π.
  - pp. 10–11, Thm 4.2: for a separated X with δ = sup gap < ν_k/σ,
    A‖f^{(k−1)}‖² ≤ Σ_i Σ_l |f^{(l)}(x_i)|²(c_{i,l} + c_{i−1,l}), with A = (1 − δσ/ν_k)²·γ^{2(k−1)}/(2kC(k)μ_{2k−1}^{k−1}).
    At k = 1 (C(1) = 1, c_{i,0} = x_{i+1} − x_i) this is
    Σ_i |f(x_i)|²(x_{i+1} − x_{i−1}) ≥ ½(1 − δσ/π)²‖f‖₂².
- P2 memo, dq1/P2/memo.md (d78a468e), read: Summary (:25–76) and §2 (:119–250).

---

## 1b. Step 0 (lead's request): T₂(L) fixed rigorously, and the normalization checked

**Statement (PROVED; the constant is ARB).** Define the Weil symbol Ψ_L(t) = Ω(t) − Σ_{log n<2L} 2Λ(n)n^{−1/2}cos(t log n). Then,
for every real even g ∈ C_c^∞(−L, L):
- Q(g) = 2ĝ(i/2)² + (1/2π)∫|ĝ|²Ψ_L dt;
- Ψ_L(t) ≥ 0 for |t| ≥ T₂(L) := inf{T > 0 : Ω(T) ≥ A_L}, where A_L = Σ_{log n<2L} 2Λ(n)/√n.

Proof steps:
1. **Explicit formula, normalized as in §2.** This is Zhu (2)–(3) and Liu (1), both CITED-READ, which agree with W1 §1 (RECORD).
   - The prime term is Σ Λ(n)n^{−1/2}·2h(log n), with h = g ⋆ g̃.
   - Parseval gives h(u) = (1/2π)∫|ĝ|²cos(tu)dt, which converts it to the symbol form (PROVED).
   - The normalization is checked numerically (COMPUTED; scripts/x1_ef_check.py → out/x1_ef_check.out) with g = (1 − (u/L)²)⁴,
     2000 FLINT zeros, and ĝ in closed form through spherical Bessel functions:

     | L | prime side: pole + arch − prime | zero side 2Σ_{γ≤2515}|ĝ(γ)|² | difference |
     |---|---|---|---|
     | 1.0 | 2.2673687829878e−6 | 2.2673687829894e−6 | −1.6e−18 |
     | 1.15 | 1.0720753660628e−6 | 1.0720753660635e−6 | −7.1e−19 |

2. **The comb is bounded:** |Σ 2Λ(n)n^{−1/2}cos(t log n)| ≤ A_L (trivial). By Zhu's Lemma 3.2 (CITED-READ, p. 11), no smaller
   pointwise constant exists: Kronecker alignment.
3. **Ω is increasing on t > 0** (PROVED). ∂_t Re ψ(¼ + it/2) = −½ Im ψ′(¼ + it/2), and
   Im ψ′(σ + iy) = Σ_n Im (n + σ + iy)^{−2} = −Σ 2(n + σ)y/|n + σ + iy|⁴ < 0 for y > 0. So Ψ_L ≥ Ω − A_L ≥ 0 for t ≥ T₂.
4. **Envelope, for a closed-form check:** Ω(t) ≥ log(t/2π) − 1/t for t ≥ 15/4 (Zhu Lemma 3.1, CITED-READ p. 11, by Binet's second
   formula; Liu A.1 gives the same proof independently). So T₂ ≤ T₂^env, the root of log(T/2π) − 1/T = A_L. This is X0's
   2πe^{A_L}·(1 + O(1/T)).
   - X0 wrote "2π exp(2S_L)". Since A_L = 2S_L, X0's factor 2 is **correct**.

**Numbers** (ARB; scripts/x1_T2.py → out/x1_T2.jsonl). The brackets are two-sided: Ω − A_L is certified < 0 at the left end and
> 0 at the right end, and Ω is monotone.

| L | A_L | T₂ (Arb bracket) | T₂^env | X0's 2πe^{A_L} | ≤ 11 000 (kernel)? |
|---|---|---|---|---|---|
| 1.0 | 5.85246836435 | [2187.1292, 2187.1303] | 2188.13 | 2187.1299 | yes |
| 1.15 | 7.07500562853 | **[7427.0400, 7427.0444]** | 7428.04 | 7427.0402 | **yes** |
| 1.1989 | 7.07500562853 | [7427.0400, 7427.0444] | 7428.04 | — | yes |
| 1.199 | 8.52099088425 (n = 11 enters at log 11/2 = 1.19895) | [31535.45, 31535.47] | 31536.46 | 31535.46 | **no** |
| 1.4939 | 13.0156539834 | [2.823621e6, 2.823624e6] | — | 2.823622e6 | no |
| 1.75 | 18.1190481236 | [4.647105e8, 4.647108e8] | — | 4.647105e8 | no |

**What exceeds reach, and the way around.**
- For L ∈ [1.19895, ·), the pointwise threshold T₂ lies beyond the kernel's reach: 31 535 > 11 000 at L = 1.199, and 2.8·10⁶ at
  EP5's L.
- **Way around, level 1:** §3's operator-norm high band. Its threshold is T_op(L′) = Ω⁻¹(λ_max(P_{L′})):
  ≤ 527 at L′ = 1.35 (old Schur; 204.9 with the §13.1 Schur bound; 1596 with the chain bound alone), and this is the operative
  threshold at ε = 0.4 (bb C1). The 165 at L′ = 1.15 is the ε → 0 limit. Further: ≤ 1883 at L′ = 1.5939, ≤ 6187 at L′ = 1.8. All are inside the kernel's 11 000.
  The band split of §2 is exactly the lead's "splitting the band": zeros below the split, the operator bound above.
- **Level 2, if a referee rejects §3:** keep L < 1.19895, where T₂ = 7427 < 11 000 already. Or use FLINT RH-to-height (74 920,
  trust class FLINT), which covers T₂ up to L where A_L ≤ log(74920/2π) = 9.39, i.e. to L just under log 13/2 = 1.2825.
- **The certificates in §4 do not depend on T₂**, only on T_op and the tails, so they stand either way.

**Gröchenig, at source.**
- The k = 1 frame bound (Selvan Thm 4.2) holds for a bi-infinite separated sequence with a **global** sup gap δ < π/σ.
  ĝ ∈ B_L (type L), so σ = L.
- ζ's ordinates, symmetrized, have the gap (−14.1347, 14.1347) of width 28.27. So the hypothesis fails for every L > π/28.27 = 0.111.
- A local version with leakage terms is not in the source. X0's mid-band use therefore needs a new lemma (OPEN).
- §2 avoids it: zeros are only ever dropped, never sampled.
- The FLINT gap bound 2.5949 < π/L on [651, 2·10⁴] (§6) is the input such a local lemma would need. It matters only for §7 level 2(a).

---

## 2. Step (i): the band inequality, with explicit tails (PROVED; constants ARB)

**Setting** (normalization of W1 §1, Zhu (2), Liu (1); all agree):
- g ∈ C_c^∞(−L, L), complex allowed; ĝ(z) = ∫g(u)e^{−izu}du; ĥ(z) = ĝ(z)·conj ĝ(z̄).
- Q(g) := Σ_ρ ĥ(γ_ρ), with γ_ρ = (ρ − ½)/i. By the explicit formula:
  Q(g) = ĥ(i/2) + ĥ(−i/2) + (1/2π)∫|ĝ|²Ω dt − ⟨P_L g, g⟩, where
  - Ω(t) = Re ψ(¼ + it/2) − log π;
  - P_L = Σ_{log n < 2L} Λ(n)n^{−1/2}(τ_{log n} + τ_{−log n}), compressed to L²[−L, L], with τ_u g(x) = g(x − u).
- ‖g‖² = (1/2π)∫|ĝ|². RH ⇔ Q ≥ 0 for every L.

**Kernel.** Fix k even, ε > 0, a = ε/(2k), T > 0. Set:
- K₁(t) = c_k sinc(at)^k, with c_k = a/I_k and I_k = ∫sinc^k. So K₁ ≥ 0, ∫K₁ = 1, and K₁ has exponential type ε/2.
- χ = 1_{[−T,T]} ⋆ K₁ ∈ [0, 1]; ψ = 1 − χ ∈ [0, 1]; φ_lm = 1 − ψ² = 2χ − χ² ∈ [0, 1].
- All of these are entire. ψ and χ have type ε/2; φ_lm and ψ² have type ε; φ_lm + ψ² ≡ 1.

**Split.** Q(g) = Σ_ρ F_lo(γ_ρ) + Σ_ρ F_hi(γ_ρ), with F_lo = ĥφ_lm and F_hi = ĥψ² (linearity; absolute convergence by the
O(T log T) count).

**Low band, on the zero side.**
- Every zero with |γ| ≤ T₀ is on the line (KERNEL, T₀ = 11 000: `∀ ρ, riemannZeta ρ = 0 → 0 < ρ.im → ρ.im ≤ 11000 → ρ.re = 1/2`,
  AND_ladder_h11000_kernel, **GRANTED**: PR #748, merge a47b7ebe, 2026-10-15, after the independent read-back of 10-15; bb K1). For those zeros, F_lo(γ) = |ĝ(γ)|²φ_lm(γ) ≥ 0. So any subset S of
  them may be kept and the rest dropped.
- For the zeros with |γ| > T₀ (location unknown, |Im z| < ½):
  - |ĥ(z)| ≤ 2Le^{L}‖g‖² (Cauchy–Schwarz with e^{|Im z||u|} ≤ e^{L/2});
  - |φ_lm(z)| ≤ |χ|(2 + |χ|), with |χ(x + iy)| ≤ 2Tc_k(cosh(a/2)/(a(|x| − T)))^k;
  - the sum over zeros uses Stieltjes and N(t) ≤ t² for t ≥ T₀ (a consequence of Trudgian, Cor. 1, CITED-READ).
  This gives E_off.

**High band, on the prime side.**
- ψ is real on ℝ, so F_hi = |ĝ₁|² with ĝ₁ = ĝψ, i.e. g₁ = g ⋆ ψ̌.
- g₁ ∈ C_c^∞(−L′, L′) with L′ = L + ε/2 (ψ̌ = δ − χ̌, and χ̌ is bounded and supported in [−ε/2, ε/2]).
- So Σ_ρ F_hi(γ_ρ) = Q_{L′}(g₁), which is ≥ (1/2π)∫|ĝ|²ψ²(Ω − λ_max(P_{L′}))dt + F_hi(i/2) + F_hi(−i/2), because
  ⟨P g₁, g₁⟩ ≤ λ_max‖g₁‖². This is the one new line (§3).
- F_hi(±i/2) = ĥ(±i/2)ψ(±i/2)², with |ψ(±i/2)| ≤ 2c_k(cosh(a/2)/a)^k T^{1−k}/(k − 1). This gives E_pole.
- The negative part sits on |t| < T_op, where ψ(t) ≤ ψ_top := 2c_k a^{−k}(T − T_op)^{1−k}/(k − 1). There
  |ĝ|² ≤ 2L‖g‖² and λ_max − Ω ≤ λ_max + 5.3722 (Ω(0) = −5.372183, bb K2; Ω is increasing on t > 0, since ∂_y Re ψ(σ + iy) = −Im ψ′ > 0,
  PROVED). This gives E_neg.

**The inequality** (PROVED, for all g ∈ C_c^∞(−L, L)):

  Q(g) ≥ Σ_{γ∈S} 2(1 − ψ_S²)|ĝ(γ)|² + (1/2π)∫_{|t|≥T_op}|ĝ|²ψ²(Ω − λ_max) − (E_off + E_pole + E_neg)‖g‖²,

where S is any set of positive ordinates ≤ T₀ (both signs counted by the factor 2), and ψ_S = sup ψ on [0, max S].

**Constants** (ARB, scripts/x1_tails.py b5983a92; I_k is bounded below by 2∫₀¹(1 − x²/6)^k, using sinc ≥ 1 − x²/6 on [0, 1]):

| L | ε, k, T | λ_max bound used (L′) | ψ_S (S ≤ 2515.3) | E_off | E_pole | E_neg | η_tot | file |
|---|---|---|---|---|---|---|---|---|
| 1.15 (and 1.130664, which is monotone in L) | 0.4, 60, 6500 | 4.4293 (1.35, Schur) | 3.2e−68 | 7.8e−60 | 1.3e−159 | 7.2e−153 | **7.8e−60** | out/x1_tails_L1.15.json 576a3702 |
| 1.4939 | 0.2, 120, 5000 | 5.7025 (1.5939) | 1.0e−39 | 1.8e−73 | 1.5e−149 | 7.8e−98 | **1.8e−73** | x1_tails_L1.4939.json 0be14f79 |
| 1.495117 | 0.19, 120, 5000 | 5.7025 (L′ = 1.590117 ≤ 1.5939; λ_max is monotone in L′) | 4.6e−37 | 8.2e−71 | 3.0e−144 | 1.6e−92 | **8.2e−71** | x1_tails_L1.495117.json cfa1be59 |

(At k = 80, L = 1.15, η_tot = 2.0e−73: printed, not saved.) The tails are 17 or more orders below every certified head in §4.

---

## 3. The operator-norm high band: the way around O-M1.2 (and around Zhu's pointwise barrier)

**Claim (PROVED).**
- ⟨P_L f, f⟩ ≤ λ_max(P_L)‖f‖² for f ∈ L²[−L, L]. This is trivial; the content is the size of λ_max.
- Chain bound (PROVED): λ_max(P_L) ≤ Σ_n Λ(n)n^{−1/2}·2cos(π/(m_n + 1)), with m_n = ⌊2L/log n⌋ + 1.
  - Proof: [−L, L] splits, measure-preservingly, into orbits x₀ + j·u. On each orbit, compressed τ_u + τ_{−u} is the adjacency
    operator of a path with ≤ m_n vertices, whose norm is 2cos(π/(m + 1)). Then apply Weyl.
  - Every shift with log n > L contributes c_n·1, not 2c_n. At L ≤ log 3/2 the bound equals Λ(2)/√2 = √2 log 2/2, which is W3's
    PROVED operator norm (gate0 rec. 2): a normalization check.
- Schur test (ARB): for a symmetric operator with a non-negative kernel and any w > 0, λ_max ≤ sup(Pw)/w.
  - w is the floored top vector of the piecewise-constant compression. Pw is evaluated exactly on every sub-interval between the
    breakpoints e_j ± log n, with Arb comparisons.
  - Scripts: x1_schur_exact.py 333aed95, x1_schur_scan.py 6470c100. Output: out/x1_schur_scan.jsonl cb1db142.
- Lower bound (COMPUTED): λ_max of the compression is ≤ λ_max(P). It converges in M: 2.50378 / 2.50564 / 2.50623 at M = 400/1600/3200
  for L = 1.15 (out/x1_popnorm.out 34fafab1).

| L | A_L = 2S_L | λ_max (compression, COMPUTED) | chain (PROVED) | Schur (ARB) | T₂ = Ω⁻¹(A_L) | T_op rigorous | T_op numeric |
|---|---|---|---|---|---|---|---|
| 0.5493 | 0.9803 | 0.4901 | **0.4901** | 0.7965 | 16.7 | 10.3 | 10.3 |
| 1.0 | 5.8525 | 1.932 | 3.129 | 4.074 | 2187 | 144 | 43 |
| 1.15 | 7.0750 | 2.504 | 4.103 | **3.265** | 7427 | **165** | 77 |
| 1.35 | 9.9438 | 3.462 | 5.538 | **4.429** | 1.3e5 | 527 | 200 |
| 1.4939 | 13.016 | 4.252 | 7.273 | **5.108** | 2.8e6 | 1039 | 441 |
| 1.75 | 18.119 | 5.937 | 10.29 | **7.585** | 4.6e8 | 1.24e4 | 2381 |
| 2.0 | 24.383 | 7.973 | 13.72 | **8.964** | 2.4e11 | 4.91e4 | 1.82e4 |

**Why this does not contradict Zhu's Lemma 3.2 / Thm 1.4, or repeat his Remark 3.3 error** (CITED-READ, pp. 11, 31–32):
- Zhu proves sup_t comb(t) = A_L, so no *pointwise* envelope Ψ ≥ Ω − C with C < A_L exists. His retracted draft used the per-prime
  minimum A_eff: a lower bound on the comb, which is the wrong direction.
- Our bound is an *upper* bound on the comb's quadratic form over test functions supported in a window. It is the right direction,
  and it is not pointwise.
- It is strictly below A_L because a function supported in [−L′, L′] cannot have ⟨f, τ_u f⟩ = ‖f‖² for u > 0: its spectral measure
  has width ~1/L. This is the uncertainty principle, not a Diophantine fact.
- Kronecker still makes it sharp as t → ∞: aligned modulated wave packets give λ_max(P_θ) → λ_max(P₀), the Perron value. So λ_max is
  the correct twist-invariant constant.
- Zhu's §14.3 says that lowering T₁ "is a statement about linear forms in {log p}". For band-limited (smoothly split) test functions
  this is not so: the first factor ~3 in log T comes for free.
- Liu App. B.3 already bounds a full prime operator by row sums. This is a known device (§10). Using it to lower the frequency-split
  threshold, via an exponential-type smooth split, is not in the parts of either paper I read.

**Consequences.**
- (a) M1's reach requirement H(L) is T_op(L) + transition, not 2π exp(4e^L). It stays inside KERNEL (11 000) to L ≈ 1.8 and inside
  FLINT (74 920) to L ≈ 2.0. X0's exchange law is replaced by T_op ≈ 2π exp(λ_max(P_L)), with λ_max ≈ 0.33–0.36·A_L on the computed
  range.
- (b) M7 (Baker / effective Kronecker) is not needed anywhere a margin is computable. Its only possible use, a finite-range sup of
  P_{θ(t)} below T_op, would lower T_op from its ε → 0 value 165 (now 78.1, §13.1) to ≥ 77 at L = 1.15. The zeros already cover that range at no cost. Outcome:
  **FAILS-as-needed (moot)**, not attempted with `hunt`; reason in §7.
- (c) A prime-side version exists with no zeros at all: Q(f) ≥ (1/2π)∫|F|²Ψ_eff + pole, with Ψ_eff = Ψ_L + ψ²(comb_L − λ_max(P_{L′})) (corrected label, bb §2).
  - Ψ_eff ≥ Ω − λ_max > 0 wherever ψ ≈ 1. So Zhu's one-stroke reduction runs with T♯ ≈ T_op + D(margin) in place of T♯ > 2πe^{A_L}.
  - Same algebra as §2, using φ_lm + ψ² ≡ 1; the pole terms recombine exactly. PROVED as an identity plus the inequality; not run.

---

## 3b. Coordination with P2: m_X is this Weil form on modulated boxes (same object, one-parameter slice)

**Dictionary** (checked against §2; P2 memo d78a468e §2.1–2.5).
- Take f_t(x) = e^{−itx}1_{[−L,L]}(x), with L = L_X1 (half-width) and log X = 2L. Then ‖f_t‖² = 2L = log X and
  ĥ(z) = 2(1 − cos((z − t)·2L))/(z − t)².
- With w = ρ − s and z − t = w/i: ĥ = (e^{2Lw} + e^{−2Lw} − 2)/w² = (log X)·[K(w) + K(−w)], where
  K(u) = (e^{u log X} − 1)/(u² log X) is P2's kernel.
- Pairing ρ ↔ 1 − ρ̄ gives Q_zero(f_t) = log X · 2Σ_ρ Re K(ρ − s), so Q(f_t)/‖f_t‖² = 2Σ_ρ Re K(ρ − s).
- By P2's Theorem M this equals m_X(t) + 2Re K(1 − s) − 2Σ_k Re K(−2k − s). P2's statement agrees.
- Prime side: ⟨P_L f_t, f_t⟩/‖f_t‖² = Σ 2Λ(n)n^{−1/2}(1 − log n/log X)cos(t log n). This is P2's Cesàro comb, whose aligned value is
  A^C = 2ΣΛ(n)(1 − log n/log X)/√n.
- So **m_X is this memo's Q restricted to the box slice**, with half-width L = (log X)/2. My L = 1.15 is P2's X = 9.974.

**Correction to P2's 4(b).** P2 wrote that the slice threshold 2π exp(A^C) "only helps for modulated boxes, not general g". §3
shows the opposite:
- For all g, the comb's quadratic form is bounded by λ_max(P_L).
- The box is one test function, so A^C ≤ λ_max(P_L).
- COMPUTED: λ_max/A^C = 1.107 (L = 1.0), 1.060 (1.15), 1.049 (1.4), 1.050 (1.4939), 1.052 (1.75), 1.058 (2.0)
  (scripts/x1_p2_dictionary.py → out/x1_p2_dictionary.jsonl).
- So the general-g threshold is within a factor e^{0.06·A^C} of P2's slice threshold. The modulated box is nearly the Perron vector
  of the prime-shift operator.
- The rigorous Schur bounds are looser (1.2–1.4·A^C). P2 can use A^C exactly on the slice.

**Division of labour (no duplication).**
- P2 certifies m_X(t) > 0 on the prime side on short t-windows near 10¹³ for X = 10⁴–10⁶ (Arb Lipschitz stepping).
  That is the slice only, far up the line, and far beyond any window here (L = 4.6–6.9).
- X1 certifies all-g positivity on the zero side (FLINT zeros + kernel RH to 11 000 + Telperion psd), at L ≤ 1.5, on a finite class.
- Shared pipeline:
  - zero positions: x1_head_gram.zeros (acb.zeta_zeros at 1024 bits);
  - operator bound: x1_schur_exact.py (Arb Schur test for λ_max(P_L), the all-g alignment constant);
  - kernel tails: x1_tails.py.
  P2 needs zeros only for COMPUTED checks of Theorem M, so nothing is duplicated.
- One consequence for P2's §2.5 (O29): on the slice, the alignment wall is ℓ(t) > A^C. For the full Weil form it is
  Ω(t) > λ_max(P_L) ≈ 1.05·A^C, not Ω > A_L. So "general-g needs 4e^L" is the pointwise bound, not the true constant.

Files added for step 0 and for P2 (md5, first 8): scripts/x1_T2.py e4bce256 → out/x1_T2.jsonl 460c4617; scripts/x1_ef_check.py
dc2c464d → out/x1_ef_check.out 2314e20f; scripts/x1_p2_dictionary.py 85910514 → out/x1_p2_dictionary.jsonl 631c5cf6.

---

## 4. Step (iii): the head Gram on the zero side, and its certificates

**Gram** (scripts/x1_head_gram.py bd3460cd):
- Class: g = Σ_{j<N} c_jφ_j(u/L)/√L, φ_j = √((2j+1)/2)P_j. This is W1's and Zhu's class: ‖g‖² = |c|²,
  ĝ_j(t) = √(2L(2j+1))(−i)^j j_j(Lt).
- On ±γ, Σ|ĝ(γ)|² is cᵀ(D G D)c with G = 4L Σ_k b_k b_kᵀ, b_{kj} = √(2j+1) j_j(Lγ_k), per parity, and D = diag of signs.
- Arb at 1024 bits. Zeros: acb.zeta_zeros, 2000 zeros (γ ≤ 2515.29), FLINT. max rad(G) ≤ 6.1e−88.

**Cross-checks (COMPUTED; out/head_L1.0.jsonl 41b5cc5d, head_L1.15.jsonl f03b4937).**
- L = 0.5, N = 32, 500 zeros: λ_min = 9.03e−7. W1 has 9.334e−7, a certified upper bound. Below it, as a truncated zero sum must be.
- L = 1.0: λ_min = 2.36e−28 (N = 64), 5.94e−30 (N = 96), 5.48e−30 (N = 128). Zhu Table 1 gives 5.88e−30 (CITED-READ, p. 17); gate0
  gives ≤ 6.28e−30. Consistent.
- L = 1.15: 2.74e−43 (N = 128), 1.91e−43 (N = 160). Not converged in N. Zhu interpolated gives ~1e−43. Consistent.

**Certificates** (scripts/x1_psd_prep.py 7d2e77e1 → Telperion `psd`):
- Method: A = round(G_mid·10^D)/10^D − cI, with c = 0.9·λ_min(mid). TPSD then gives A ≽ 0 by exact LDLᵀ, re-verified, all diagonal
  pivots > 0. Hence λ_min(G) ≥ c − n(½·10^{−D} + max rad G) by Weyl.
- Combine with §2: Q(g) ≥ [(1 − ψ_S²)·λ_min(G) − η_tot]‖g‖² on V_N.
- Note: the prep script gained an X1DPS environment switch after the L = 1.15 runs (default 120 digits for the eigen-solve only). The rounding parameter D recorded in each json is the one used, e.g. D = 60 at
  L = 1.15. The md5 above is the current file.
- The Legendre class (ĝ ~ 1/t) is reached from C_c^∞(−L, L) by the standard density step, as in W1, Zhu and Liu (bb note).
- FLINT trust here is lighter than §12 states (bb §3): only the positions are load-bearing. Each ball must contain a zero, and the
  balls are disjoint. Completeness is not used, since zeros may be dropped.

| L | N | sector | λ_min(G), COMPUTED | certified floor (TPSD + ARB) | η_tot | **certified Q/‖g‖² on V_N ≥** | files |
|---|---|---|---|---|---|---|---|
| 1.15 | 128 | even | 2.7431e−43 | 2.46881e−43 | 7.8e−60 | **2.4688e−43** | psd_L1.15_N128.json 4c8554d0; par0.result 4b21d9f0 (57 s) |
| 1.15 | 128 | odd | 1.1774e−39 | 1.05965e−39 | 〃 | 1.0596e−39 | par1.result bf8cf79c |
| 1.15 | 64 | even/odd | 2.94e−34 / 2.93e−31 | 2.649e−34 / 2.640e−31 | 〃 | 2.649e−34 | psd_L1.15_N64.json c5edc29f |
| 1.4939 | 96 | even/odd | 1.354e−55 / 1.065e−52 | 1.21845e−55 / 9.584e−53 | 1.8e−73 | **1.2184e−55** | psd_L1.4939_N96.json 1ad5aa94; results 795768aa, 7cf01652 |
| 1.130664 | 64 | even/odd | 2.339e−33 / 4.000e−30 | 2.10474e−33 / 3.5998e−30 | ≤ 7.8e−60 | **2.1047e−33** | psd_L1.130664_N64.json f4bbdd40; 998acddb, 08feed35 |
| 1.495117 | 64 | even/odd | 1.442e−42 / 5.156e−41 | 1.29767e−42 / 4.640e−41 | 8.2e−71 | **1.2977e−42** | psd_L1.495117_N64.json bcafbf91; 691fe418, 56706748 |

**What these are.** For every complex g that is a polynomial of degree < N on [−L, L], Q(g) ≥ (floor)·‖g‖². They are
unconditional: the RH input is the kernel theorem to 11 000. They are certified **lower** bounds of the true Weil form on a finite
class.
- W1's class-positive column was COMPUTED float.
- Zhu's Table 1 entries past 0.8 are "reference values, not certificates".
- Liu's full-class certificates stop at L = 17/16.

**What they are not.** POS(L) on all of L²[−L, L]. The class V_N is finite-dimensional (§7).

---

## 5. Step (iv): calibration

| fake | where the pipeline fails (the step named) | on the same class, the fake's form | trust | outcome |
|---|---|---|---|---|
| H (G's zeros-only form; Ramanujan) | input "zeros on the line to T₀": FF rows at Re s = 0.874792, Im ±1.184895 + 5.719202k (wall6/Q1/dictionary.md:365; WALL-3 E, ARB roots). The rows come from c(3^k) ≍ 3^{0.875k}, the Ramanujan failure | V_64, L = 1.130664: Q^H ≤ −2.3764e−3 (W1 cert_witnesses.json, witness_H_N64, deg f 125) | ARB | **FAILS as required**; ζ is CERTIFIED ≥ 2.10e−33 on the same V_64 at the same L |
| EP5 (no Euler product) | input: off-line zero 0.932970 + 15.66825i (wall6/Q4/certs/holes_EP5_100.json, ARB hole certificate) | V_64, L = 1.495117: Q^{EP5} ≤ −8.7446e−6 (W1 witness_EP5_N64) | ARB | **FAILS as required**; ζ is CERTIFIED ≥ 1.30e−42 on the same class |
| DH (no Euler product) | input: off-line zero 0.808517 + 85.69935i (wall7/T/out/dh_offline_certified.json, ARB) | V_192, L = 1.75: −7.17e−21 (gate3 vector, W1 re-certified). Not compared: our psd route is capped at 64×64 blocks by ARG_MAX | ARB | input failure named; the same-class comparison is OWED |
| EPQ2 | input: off-line zero at height 7.63 (W1 :280) | — | record | fails at input |
| TW | no explicit formula, so no zero side; the pipeline cannot start (W1 §1: "It has no zero side") | — | record | fails at construction |
| Gdiv | pole rows on Re s = 0, 1: the band split's pole terms (exactly ±i/2) do not apply | — | record | fails at "single pole" |
| N8/ζ_A, BDR-deletion, PT2 | not run: no zero lists or window records on disk | — | — | OPEN |
| L(s, χ₅) twist control | runs verbatim (Γ_R(s+1), weights Λ(n)χ(n)); expected to pass like ζ | — | — | not run |

Honest reading:
- The input-step failures are **banking**: the pipeline fails on each fake because the fake has a low off-line zero, not because
  the pipeline sees its Euler-product defect.
- The same-class comparisons show the certificate is not vacuous: on the identical class, the two fakes are certified negative
  while ζ is certified positive.

---

## 6. Step (ii): gaps on [651, 2·10⁴] (scripts/x1_gaps.py 605dc13b → out/x1_gaps.json fb3a320e)

| source | trust | range | bound | against π/L = 2.7318 |
|---|---|---|---|---|
| wall7/T/out/zeta_zeros_100000(.npy, _rad.npy), python-flint acb.zeta_zeros, rad ≤ 1.8e−15 on the range | FLINT | [651, 2·10⁴], 22 111 gaps | max gap ≤ **2.594919** (at t = 1177.106) | **below** |
| Arb4_H*000Lines (AND_ladder_h8000_kernel, granted), from [Arda checkout], plus RS5_Band_* chunks with t ≥ 7962.75 (h11000, GRANTED PR #748), from [Arda checkout] | KERNEL data; parse COMPUTED | [651, 11 000] | 11 324 brackets ≤ 11 000 (= N(11000), a parse check); max gap upper bound **3.406** (t = 696.2, Arb4); 182 bracket gaps ≥ π/L | **not below** |

- The last gap ≥ π/L sits at t = 650.669 (FLINT), confirming X0's 650.7.
- X0's O-M1.1 workaround ("the h11000 ladder already certifies the gaps") FAILS: the ladders store one sign point per sign run, so
  their brackets are too coarse. That matches WALL-7 :94 ("certified gap proportions are the interval [0, 1]").
- Way around, level 1: use FLINT balls (done; trust FLINT).
- Way around, level 2: re-sample Z at Arb sign points between the 182 coarse brackets (≤ 182 × a few Hardy-Z evaluations). Not
  needed, because the §2 inequality drops every zero it does not use and so never invokes a sampling (Gröchenig) constant.
- Gap certification is therefore **not load-bearing** for M1 as rebuilt here. It would matter only for a Gröchenig-type full-class
  completion (§7, route (a)).

---

## 7. The remaining obstruction and the ways around it (two levels)

**O-X1.1 (precision ≡ completion).**
- The certified statements live on V_N. POS(L) needs every g ∈ L²[−L, L].
- The margin to protect is λ*(1.15) ~ 10⁻⁴³. This matches Zhu's law −ln λ* ≈ 2π²N(T*)/ln N(T*), T* = 2πe^{2L} (CITED-READ p. 1), and
  W3's envelope.
- Zhu §15 (3) records that hard cuts in Legendre order leave O(1) prime-shift coupling. So V_N → L² cannot be done by a Schur
  complement in order space.

**Way around, level 1: a frequency split, with §3 lowering its threshold.**
- Use the band inequality as a one-stroke reduction: R_Z(g) = Σ_S … + (1/2π)∫|ĝ|²ψ²(Ω − λ_max).
  - Its continuous weight is ≥ β > 0 pointwise past T♯ ≈ T + O(1/a).
  - Below T♯ it is exact.
  - Its Legendre matrix is β I + C, with C band-limited to |t| ≤ T♯. That gives super-exponentially small tail coupling past order
    eLT♯/2, by Zhu's Thm 1.1 argument, which transfers verbatim because S ⊂ [0, T♯].
- Requirement: ψ² must stay ≲ margin/(λ_max + 5.4) where the minimiser lives, |t| ≲ T* ≈ 63–200, then rise to ~1 by T♯.
- At L = 1.15, ε = 0.4: T_op ≤ 527 (rigorous, L′ = 1.35), D ≈ 700 (from ψ ≤ 10⁻²² at k ≈ 50), so T♯ ≈ 1.8·10³ and
  N ≈ e·1.15·1800/2 ≈ 2.8·10³ (1.4·10³ per parity).
  - Zhu needs T♯ ≈ 1.2·10⁴, N ≈ 2·10⁴ at L = 1.19.
  - A tighter Schur weight (T_op → 77) would cut N by another ~30%.
- These are COMPUTED estimates, not runs. Zhu's 950-mode, 70-digit run took 10 CPU-hours (CITED-READ p. 17); scaling as N³ puts
  ours at ~30 CPU-hours, beyond this wave's limits.
- The zero side helps exactly here. The 10⁻⁴³-sensitive low-frequency block becomes a finite sum over FLINT zeros, known to
  300 digits: no digamma quadrature at 45 digits, and no KWin2-style minorant.
  The continuous weight is needed only on [T_op, T♯], where local margins are O(1). There a crude piecewise-constant minorant of
  ψ²(log(t/2π) − 1/t − λ_max) suffices (Zhu Lemma 3.1, CITED-READ p. 11).
- **Outcome: PARTIAL (reduction PROVED, cost estimated, certificate not run).**

**Level 2, if the ~30 CPU-hour head is refused or fails.**
- (a) Two-block prolate decoupling. A K₁ × K₁ high-precision block of prolate (Slepian) functions for [−R₀, R₀] (R₀ ~ 200, K₁ ~ 150
  at 60 digits), plus a double-precision block with interval error bounds on [R₀, T♯], where local margins are O(1).
  - Coupling: zeros deep inside [−R₀, R₀] see the second block only through prolate leakage √λ_K, which is super-exponentially small.
  - This also needs the local sampling constant on [R₀, T♯]: Gröchenig with the FLINT gap bound 2.595 < π/L, §6. Here §6 becomes
    load-bearing.
  - Not attempted. The interface between the blocks is the place where Zhu's §15 order-space failure could recur; prolates, unlike
    Legendre orders, are frequency-localised, which is why this might work.
- (b) Lehmann–Goerisch lower bounds, using ρ from the operator inequality. Q ≥ M_{Ω − λ_max} with a rank-2 pole correction gives
  λ_{K+3}(Q) ≥ (Ω(R) − λ_max)(1 − λ_K) − (λ_max + 5.4)λ_K > 0 for K past the prolate plunge of [−R, R].
  - Example (COMPUTED): R = 300, K ≈ 230 gives ρ ≈ 1.3.
  - The method then needs residuals of trial vectors to ~√(λ*·ρ) ~ 10⁻²² in L². That requires the true minimiser to be analytic up to
    ±L, which is not known. OPEN.

**O-X1.2 (M7).** Moot, by §3(b). `hunt` was not run: the only certificate-shaped M7 statement, a finite-range sup of the twisted
operator norm, is not an expression in `hunt`'s grammar, and it is not needed.

**O-X1.3 (structural; X0's O-M1.3).** Still standing, in softened form:
- Each rung costs N ≈ eLT♯/2 modes at margin λ*(L), and λ* collapses at the Landau–Widom rate.
- §3 changes the reach from doubly exponential with constant 4 (T₂ = 2πe^{A_L}) to doubly exponential with constant ≈ 1.3
  (T_op = 2πe^{≈0.35A_L}). It does not change the precision law.
- So WW-1's no-induction verdict stands. The exchange law is now "zeros to T_op(L), digits to −log λ*(L)/2".

---

## 8. What POS(L) does and does not imply (item 3)

- POS(L): Q(g) ≥ 0 for all g ∈ C_c^∞(−L, L). RH ⇔ POS(L) for all L.
- At fixed L it is a finite, unconditional statement (Zhu p. 2: "a finite fragment of RH"). It implies **nothing** about any
  particular zero.
- AC7/AC1: a window shorter than c₀/y is blind to an off-line pair of displacement y (DH: y = 0.3085, onset 1.71). So POS(L) for
  L < 1.7 cannot exclude DH-type zeros at any height.
- Everything derived here *uses* RH to 11 000 (kernel). It is therefore a consequence of verified RH (banking; PR #604 and W4's
  framing). It carries no new information about zeros. KT-SYN item 3, "without the zeros", FAILS.

**Relation to the ladder** (full class unless marked):

| rung | half-width L | source |
|---|---|---|
| prime-free | 2L ≤ log 2 (0.3466) | Yoshida; KWin |
| KWin2 | 2L ≤ 1 (0.5) | kernel |
| HODGE-1 | 0.5493 = log 3/2, one prime | — |
| W4 (claimed, not granted) | 2L ≤ 1.05 | — |
| Zhu | 0.8 | CITED-READ |
| Liu | 17/16 = 1.0625 | CITED-READ |
| **X1, class V_N only** | 1.130664, 1.15, 1.4939, 1.495117 | CERTIFIED, §4 |

**What the next rung would buy.**
- (a) Full class at L = 1.15:
  - the first certified window past Liu's 1.0625;
  - past G's H-form crossing (1.1295), so ζ would be certified positive on the full class where H is certified negative;
  - n = 9 inside the window, the coefficient that breaks H.
  It stays banking: H's off-line rows at height 1.18 are below the verification height.
- (b) Full class at 1.4939 / 1.75: the first ζ-vs-EP5 / ζ-vs-DH full-class separations. Via zeros they are tautological (the fakes'
  off-line zeros sit below T₀). Only a **zero-free** (prime-side, §3(c)) rung at 1.75 would be the discriminating rung KWin2 asked
  for (kwin2 decision: "rungs below L of about 1.86 cannot separate").
  - §3 cuts its reach from 4.6·10⁸ to ~1.2·10⁴ + D. The margin there is ~10⁻¹⁶⁰ (law), so it needs ~5·10⁴ modes at ~200 digits.
  - That is no longer "computationally void" (Zhu §14.3), but it is far out of reach now.
- (c) No rung, at any L, is RH. KT-WW1 v2 (no inductive step) is untouched.

---

## 9. Summary table

| step | outcome | evidence | next |
|---|---|---|---|
| (0) T₂ fixed rigorously (lead's step 0) | **WORKS** | §1b: T₂(1.15) ∈ [7427.0400, 7427.0444] (Arb, two-sided); X0's 2πe^{2S_L} = 7427.0402 confirmed; normalization checked to 1.6e−18; within kernel reach for L < 1.19895, beyond it at L ≥ 1.199 (31 535), way around = §3 T_op | — |
| Gröchenig at source | **read; not applicable to zeros as stated** | §1b: Selvan 2007.11282 Thm 4.2 (k = 1) needs a global sup gap < π/L; ζ's hole (−14.13, 14.13) breaks it for L > 0.111 | local leakage lemma (OPEN), needed only for §7 level 2(a) |
| P2 dictionary | **same object (slice)** | §3b: m_X = Q on modulated boxes; λ_max(P_L) = 1.05–1.06·A^C for all g | shared scripts, no duplication |
| (i) band inequality with explicit tails at 1.15 | **WORKS** | §2 PROVED; η ≤ 7.8e−60 (ARB, x1_tails 576a3702) | — |
| X0 O-M1.2 reach / T₂ | **WORKS (removed)** | §3: λ_max(P_{L′}) ≤ chain (PROVED) / Schur (ARB). Operative T_op(1.35) ≤ 527 (≤ 204.9 with §13.1; ≤ 1596 chain-only) vs T₂ = 7427 (bb C1) | tighter Schur weight (T_op → 77) |
| (ii) certified max gap on [651, 2·10⁴] | **PARTIAL** | FLINT max 2.5949 < 2.7318 (WORKS); KERNEL sign points max 3.406 (FAILS; X0's O-M1.1 fix refuted) | Arb Z re-sampling in 182 brackets, only if route 7(a) is taken |
| (iii) head Gram, Telperion psd | **WORKS (class)** | Q ≥ 2.4688e−43 on V_128 at 1.15; 1.2184e−55 on V_96 at 1.4939 (KERNEL + FLINT + ARB + TPSD) | full-class head, §7 level 1 |
| (iv) calibration: H, EP5, DH | **WORKS (H, EP5 same class); PARTIAL (DH)** | §5: ζ certified > 0 where W1 certifies H < 0 and EP5 < 0 on the identical V_64; input failures named | DH at V_192 needs psd past ARG_MAX (lead) |
| push L up the ladder | **WORKS (class) to 1.495**; reach no longer binding to L ≈ 2 | §3 table; §4 | DH rung (FLINT T₀ = 74 920 needed: T_op(1.8) = 6187) |
| M7 effective Kronecker / Baker | **FAILS-as-needed (moot)** | §3(b): λ_max is the twist-invariant constant, sharp as t → ∞; M7 would only move T_op from 165 to ≥ 77 | none |
| T1 precision = reach + short large values | **PARTIAL** | the join holds, but its "short large values" clause is dominated by an operator norm, a band-limited Perron value, not a sup of m_L on a line. PAR-1's "opposite pull" read as LENGTH: confirmed in that the short object's effective size is λ_max(P_L) ≈ 0.35·A_L, set by window length | state T1 as "precision = reach(T_op) + margin(λ*)", §7 O-X1.3 |
| full class POS(1.15) | **OPEN (PARTIAL)** | reduction PROVED (§7 level 1); cost ≈ 2.8·10³ modes, ~30 CPU-hours estimated | **single best next step**, below |
| AC1 converse (detection law) | not attempted | — | — |

**Single best next step.** Run the §7 level-1 full-class certificate at L = 1.15:
- the zero-side head on ~1400 even and ~1400 odd Legendre modes at ~60 digits;
- FLINT zeros to ~1.8·10³;
- a piecewise-constant minorant of ψ²(log(t/2π) − 1/t − λ_max(P_{1.35})) on [T_op, T♯];
- Zhu's Thm 1.1 tail-coupling bound;
- a verified-Cholesky residual. Telperion `psd` cannot take a matrix this size through argv.

It needs the lead's approval to exceed the 30-minute, 2-core limit (estimated 20–40 CPU-hours). Cheaper first: a tighter Schur test,
to bring the rigorous λ_max(P_{1.35}) from 4.43 toward 3.46 and so shrink T♯.

---

## 10. Telperion statement layer (for the lead; nothing built; no lean or lake run here)

```lean
import Mathlib

namespace DQ1.X1

/-- §3 chain bound, finite form: the path-graph adjacency quadratic form on m vertices is at most
    2 cos(π/(m+1)) |x|². (Each compressed τ_u + τ_{-u} is an orthogonal sum of such paths.) -/
theorem path_adj_le (m : ℕ) (hm : 1 ≤ m) (x : Fin m → ℝ) :
    (∑ i : Fin m, ∑ j : Fin m,
        (if (i : ℕ) + 1 = j ∨ (j : ℕ) + 1 = i then (1 : ℝ) else 0) * x i * x j)
      ≤ 2 * Real.cos (Real.pi / (m + 1)) * ∑ i, x i ^ 2 := by sorry

/-- §2/§3 high band, the scalar step: Zhu's envelope (Lemma 3.1, CITED-READ) beats λ_max past T_op.
    At L' = 1.35 we use lam = 4.4293 (ARB Schur bound). With the envelope (not Ω itself) the threshold is 530, not 527:
    log(527/2π) − 1/527 = 4.4273 < 4.4293, but log(530/2π) − 1/530 = 4.4331. -/
theorem high_band_scalar (t lam : ℝ) (ht : 530 ≤ t) (hlam : lam ≤ 44293 / 10000) :
    lam ≤ Real.log (t / (2 * Real.pi)) - 1 / t := by sorry

/-- §4: the certified head, as a matrix statement (A is the 64×64 rational matrix in
    out/psd_L1.15_N128_par0.txt; Telperion psd found A = L D Lᵀ with all D_ii > 0). -/
theorem head_L115_even_posdef (A : Matrix (Fin 64) (Fin 64) ℚ)
    (hA : A = DQ1.X1.headL115Even /- data, by hash 4c8554d0 of the json recording it -/) :
    A.PosDef := by sorry

/-! ### Added for bb's review (§13): the operator lemma, the chain bound and the Schur test, with exact hypotheses.
    Conventions: ⟪g, h⟫ := ∫ x, g x * conj (h x); (τ_u f)(x) := f (x - u); f is supported in [-L, L] and in L².
    The prime quadratic form of the window is  primeForm f = ∑_n c_n · 2 · Re ∫ f(x) conj f(x - u_n),
    with c_n = Λ(n)/√n ≥ 0 and u_n = log n ∈ (0, 2L].  (Mechanism: Liu 2026 Thm B / App. B.4; not new, §13.3.) -/

/-- Chain bound, operator form: for 0 < u and f supported in [-L, L],
    2|Re⟪f, τ_u f⟫| ≤ 2 cos(π/(⌊2L/u⌋ + 2)) ‖f‖².  (Orbits x₀ + j u in [-L, L] have ≤ ⌊2L/u⌋ + 1 points;
    on each orbit τ_u + τ_{-u} acts as a path adjacency; `path_adj_le` gives the norm.) -/
theorem shift_pair_le (L u : ℝ) (hL : 0 < L) (hu : 0 < u) (f : ℝ → ℂ)
    (hf : MeasureTheory.MemLp f 2 MeasureTheory.volume)
    (hsupp : Function.support f ⊆ Set.Icc (-L) L) :
    2 * |(∫ x, f x * (starRingEnd ℂ) (f (x - u))).re|
      ≤ 2 * Real.cos (Real.pi / ((⌊2 * L / u⌋₊ : ℝ) + 2)) * ∫ x, ‖f x‖ ^ 2 := by sorry

/-- Schur test for a non-negative sum of compressed shifts (the ARB bounds of §13.1 instantiate it):
    if w is measurable, bounded above and below by positive constants on [-L, L], and
    ∑ c_i (1_{[-L,L]}(x - u_i) w(x - u_i) + 1_{[-L,L]}(x + u_i) w(x + u_i)) ≤ μ w(x) for a.e. x in [-L, L],
    then primeForm f ≤ μ ‖f‖². -/
theorem schur_shift_bound {r : ℕ} (L μ : ℝ) (c u : Fin r → ℝ) (hc : ∀ i, 0 ≤ c i) (hu : ∀ i, 0 < u i)
    (w : ℝ → ℝ) (hwm : Measurable w) (m M : ℝ) (hm : 0 < m)
    (hw : ∀ x ∈ Set.Icc (-L) L, m ≤ w x ∧ w x ≤ M)
    (hrow : ∀ᵐ x ∂MeasureTheory.volume, x ∈ Set.Icc (-L) L →
      ∑ i, c i * ((Set.Icc (-L) L).indicator w (x - u i) + (Set.Icc (-L) L).indicator w (x + u i)) ≤ μ * w x)
    (f : ℝ → ℂ) (hf : MeasureTheory.MemLp f 2 MeasureTheory.volume)
    (hsupp : Function.support f ⊆ Set.Icc (-L) L) :
    ∑ i, c i * (2 * (∫ x, f x * (starRingEnd ℂ) (f (x - u i))).re) ≤ μ * ∫ x, ‖f x‖ ^ 2 := by sorry

/-- Operator lemma for the high band (§2, §3), stated against an abstract Plancherel identity so that it is exact
    without an explicit formula in Mathlib: if ‖g‖² = (1/2π)∫|ĝ|² and primeForm g ≤ μ‖g‖², then
    (1/2π)∫|ĝ|²Ω − primeForm g ≥ (1/2π)∫|ĝ|²(Ω − μ).  (The content is the hypothesis `hP`, supplied by
    `schur_shift_bound` or `shift_pair_le` + Weyl; the high band is Q_{L'}(g ⋆ ψ̌) by the explicit formula, memo §2.) -/
theorem high_band_operator (Ω : ℝ → ℝ) (gh : ℝ → ℂ) (normSq primeForm μ : ℝ)
    (hInt : MeasureTheory.Integrable (fun t => ‖gh t‖ ^ 2 * Ω t))
    (hInt2 : MeasureTheory.Integrable (fun t => ‖gh t‖ ^ 2))
    (hPlanch : normSq = (1 / (2 * Real.pi)) * ∫ t, ‖gh t‖ ^ 2)
    (hP : primeForm ≤ μ * normSq) :
    (1 / (2 * Real.pi)) * ∫ t, ‖gh t‖ ^ 2 * (Ω t - μ)
      ≤ ((1 / (2 * Real.pi)) * ∫ t, ‖gh t‖ ^ 2 * Ω t) - primeForm := by sorry
-- [LEAN FIX, lead 2026-11-01, REVIEW_LEAN_DQ1 e4e14877 item 1] parenthesised: as originally written the ∫ binder (prec 60)
-- absorbed `- primeForm` (prec 65), making the statement FALSE (kernel witness DQ1_X1.lean:208); the intended form is
-- PROVED as high_band_operator_parenthesized (DQ1_X1.lean:251).

/-- Scalar threshold with the tightened bound (§13.1): at L' = 1.35, λ_max ≤ 3.4848 (ARB); Zhu's envelope needs t ≥ 206
    (log(206/2π) − 1/206 = 3.48514). -/
theorem high_band_scalar_135 (t lam : ℝ) (ht : 206 ≤ t) (hlam : lam ≤ 34848 / 10000) :
    lam ≤ Real.log (t / (2 * Real.pi)) - 1 / t := by sorry

/-- §2, the abstract band inequality, statement shape only. The analytic proof is in the memo; formalising it needs the
    explicit formula for C_c^∞ tests, which Mathlib does not have. -/
-- theorem band_inequality ... (deferred: no explicit formula in Mathlib)

end DQ1.X1
```

`head_L115_even_posdef` refers to a data constant that has to be emitted from the rational file. The lead's leanlock build would emit
it; KWin2-style chunked sums are needed at 64×64 with 60-digit entries.

---

## 11. What is not new

- **The zero-side Weil form, the Legendre/spherical-Bessel class, and λ*(L) as an object.**
  - Zhu (CITED-READ): (6), Table 1, and the zeros-side pipeline used as a proposal engine (§1.5). His upper-bound half and the
    Landau–Widom law are his. Our L = 1.0 value reproduces his 5.88e−30.
  - Connes–Consani (2106.01715) "very small eigenvalues": abstract only, FROM alphaXiv listing, not read.
- **One-stroke frequency-split reduction and its tail-coupling argument**: Zhu Thm 1.1 (CITED-READ). §7's use of it is his method.
- **The operator-norm treatment of the prime part, which sidesteps the pointwise comb sup: Liu, Thm B and App. B.4 (CITED-READ in
  full, pp. 4, 14–15).**
  - Liu takes M = (7/2)I − Σ c_n J_{log n} ⪰ (9617/10400)I, by a weighted Schur test with q(u) = 1 + (5/8)(u/L)². The Schur test and
    path-graph norms are classical.
  - Yoshida 1992 Lemma 3 gives a "prescribed positive lower constant on a sufficiently high Fourier complement" (as reported by Liu
    p. 2 and Suzuki p. 2). That is plausibly the earliest instance. Yoshida itself was NOT read (not on arXiv).
  - **Retracted:** the claim in §0 item 2 and §3 that the λ_max lever is new.
  - Not found in Zhu, Liu, Suzuki 2606.09096 or Desogus 2609.20367 (all read; Zhu and Liu to EOF):
    - the smooth exponential-type split, with the high band as the exact Weil form of g ⋆ ψ̌;
    - the general threshold law T_op(L) = Ω⁻¹(λ_max(P_{L′})) ≈ T₁^{1/3}, tabulated across L;
    - the zero-side low band.
    These are small engineering novelties at most. Two alphaXiv searches (§13.3) found no other use of prime-shift operator norms in
    window positivity.
- **Weil positivity at fixed L is not RH**: classical (Weil; Yoshida; Zhu p. 2; Liu p. 1).
- **The "banking" verdict on M1**: X0 §3 M1(E), KT-WW1 item 6.
- **The doubly exponential cost of rungs and the absence of an inductive step**: WW-1 gate0; Zhu Thm 1.4 / Remark 1.5.
- **The kernel ladders' coarse sign points**: WALL-7 gate0 :94.

## 12. Not established

- No full-class POS(L) at any L > 0.5493 here. Every certificate in §4 is class-restricted to V_N.
- The §3 claim is PROVED as an inequality, but its use inside a full-class certificate (§3(c), §7 level 1) is not run. The T♯ and N
  figures are estimates.
- FLINT zero positions and FLINT's completeness are trust class FLINT, not kernel. The kernel enters only as "on the line to 11 000".
  The 2000 positions in S are FLINT.
- The Arb Schur test certifies an upper bound on λ_max, conditional on the correctness of my own exact-breakpoint code; it is not
  independently re-run. The chain bound (PROVED) is the fallback (bb C2): chain(P_{1.35}) = 5.5375, T_op ≤ 1596, T − T_op = 4904, and η is
  unchanged at about 7.7e−60 (bb's recomputation).
- The ladder parse in §6 is my own code on kernel-checked data (COMPUTED). The count check (11 324 = N(11000)) passed.
- N8/ζ_A, BDR-deletion, PT2 and L(s, χ₅) were not run. The DH same-class comparison is done (§13.2, V_192, with FLINT trust for
  RH-to-height).
- Liu and Zhu were read in full at source (§13.3). Yoshida 1992 was not read: it is not on arXiv, and is known only through Liu's and
  Suzuki's descriptions.

---

## 13. Cheap steps requested by the lead (each run under 30 minutes, 1 core)

### 13.1 A tighter Schur weight: the new rigorous T_op

**Method** (scripts/x1_schur_iter.py 6a720adf, x1_schur_iter_scan.py bfdc2c99 → out/x1_schur_iter_scan.jsonl a815f7ac).
- Define T(w)_i = the exact maximum of (Pw)(x) over the sub-intervals of cell i. The sub-intervals are cut by the breakpoints
  e_j ± log n.
- T is monotone and positively homogeneous, and Pw ≤ T(w) pointwise. So T(w) ≤ μw implies λ_max(P) ≤ μ, by the Schur test.
- w is iterated as w ← T(w) + w, 600 times on M = 1600 cells. The final w is then certified by the exact Arb evaluation of
  x1_schur_exact.schur_sup, in which every comparison is decided in Arb.
- Sanity check at L = 0.5493, where the true value is the PROVED √2·log 2/2 = 0.49010: the bound is 0.49237, so it stays above the
  truth, as it must.
- A bug was found and fixed during the scan: the scan script originally imported T_of from x1_schur_scan.py, a module without a
  `__main__` guard, so the import re-ran its scan on the arguments. T_of is now defined locally.

| L′ | λ_max of the compression (COMPUTED, a lower bound for M → ∞) | **rigorous upper bound (ARB)** | old Schur | chain (PROVED) | **T_op rigorous** | old T_op | Zhu's T₁ = 2πe^{A_L} |
|---|---|---|---|---|---|---|---|
| 1.0 | 1.9405 | 1.9644 | 4.074 | 3.129 | **44.8** | 144 | 2187 |
| 1.15 | 2.5056 | 2.5201 | 3.265 | 4.103 | **78.1** | 165 | 7427 |
| 1.25 | 2.9593 | 2.9791 | — | 4.826 | 123.6 | — | 3.15e4 |
| 1.35 | 3.4648 | 3.4848 | 4.429 | 5.538 | 204.9 | 527 | 1.31e5 |
| 1.45 | 3.9877 | 4.0075 | — | — | 345.6 | — | — |
| 1.4939 | 4.2547 | 4.2783 | 5.108 | 7.273 | **453.2** | 1039 | 2.82e6 |
| 1.5939 | 4.8620 | 4.8853 | 5.702 | 7.927 | 831.4 | 1883 | 1.04e7 |
| 1.75 | 5.9390 | 5.9638 | 7.585 | 10.29 | **2444.7** | 1.24e4 | 4.65e8 |
| 1.8 | 6.3041 | 6.3259 | 6.892 | 10.29 | 3511.3 | 6187 | 4.65e8 |
| 1.85 | 6.6831 | 6.7065 | 7.717 | 10.88 | 5137.9 | 1.41e4 | 1.52e9 |
| 2.0 | 7.9740 | 8.0013 | 8.964 | 13.72 | **1.875e4** | 4.91e4 | 2.44e11 |

- The rigorous bound is within 0.3–1.2% of the compressed (numeric) value at every L′.
- The requested windows: T_op(1.15) = 78.1, T_op(1.4939) = 453.2, T_op(1.75) = 2444.7, T_op(2.0) = 18 754. These are at L′ = L, the
  limit ε → 0. With ε > 0 the high band uses L′ = L + ε/2 (see the cost model, §13.4).
- The §2 and §4 certificates remain valid with the old, looser bounds. The new bounds only shrink the head.

### 13.2 DH on the same class at its crossing

- **On V_64 there is no DH witness.** DH's crossing is high-frequency: the minimiser sees its off-line zero at height 85.7, and N ≳ γL
  ≈ 150 is needed (W1 :20–22, RECORD). On V_64 DH's form is COMPUTED positive at 1.75. So the honest same-class comparison is on V_192,
  where W1/gate3 hold the certified witnesses.
- **DH, on V_192 at L = 1.75** (W1 out/cert2_DH_gate3_L1.75_N192_{odd,even}.json; ARB at 3072 bits; deg f = 383/381, so g has
  degree < 192):
  - Q^DH ≤ −7.1718e−21 (odd sector);
  - Q^DH ≤ −2.2132e−23 (even sector).
- **ζ, on the identical V_192 at L = 1.75**, CERTIFIED (scripts/x1_class_cholesky.py 78d772ad → out/x1_class_L1.75_N192.json
  45a50738):
  - **Q(g) ≥ 1.0·10⁻¹⁰¹‖g‖² (even sector), ≥ 1.0·10⁻⁹⁷‖g‖² (odd sector), for every g of degree < 192.**
  - Trust: 650 FLINT zeros (γ ≤ 1001.35); Arb Gram at 2048 bits (max radius 3.1e−174); residual-verified Cholesky on a shift ladder:
    the approximate L is computed on midpoints, then the residual (G − cI) − LLᵀ is evaluated in Arb, and λ_min ≥ c − n·max|R|.
  - Tails: ε = 0.1, L′ = 1.8, λ_max ≤ 6.3259, T_op ≤ 3512, k = 600, T = 39 000, T₀ = 74 920. This needs RH to 74 920, which is trust
    class **FLINT**; the kernel's 11 000 is not enough here. η_tot ≤ 3.4e−273 (out/x1_tails_L1.75.json 6c89e1d1).
  - The ladder method was first validated at L = 1.15, N = 128. Its 1.778e−43 floor sits below the TPSD 2.4688e−43, as it should
    (ladder granularity is ¼ decade).
- **Separation on the same finite class:** ζ ≥ +10⁻¹⁰¹, DH ≤ −2.2·10⁻²³ (even) and ζ ≥ +10⁻⁹⁷, DH ≤ −7.2·10⁻²¹ (odd).
  - The pipeline also fails at its own input on DH: the ARB-certified off-line zero 0.808517 + 85.69935i lies below T₀.
  - So the separation is banking, as for H and EP5. **WORKS.**
- **Bessel precision note** (it matters for the full run): Arb's bessel_j at large argument (x = Lγ ~ 3000) loses about 220 digits at
  1024 bits (radius 4e−88 observed). Only 650 zeros were used at 2048 bits for this reason. The full run should use Miller recurrence
  or raise the precision with x.

### 13.3 Literature check: is the smooth-split use of λ_max new?

**Read in full at source (alphaXiv fullText, every line):**
- Zhu, arXiv 2608.24827 v2 (34 pp.);
- Liu, alphaxiv 2609.weil-positivity-riemann-zeta-bounds v1 (24 pp.).

**Read targeted:** Suzuki 2606.09096 v3 (pp. 1–33 returned); Desogus 2609.20367 v3 (pp. 1–69 returned).

**Searched (alphaXiv):** "Weil quadratic form, operator norm, prime, translation operators, compact support" and "Weil positivity,
Bombieri, Yoshida, small support, prime shift".

**Findings:**
1. **Zhu.** Every lower bound goes through the pointwise envelope Ψ_L ≥ log(t/2π) − 1/t − A_L (Lemma 3.1). Thm 1.4 is explicitly a
   barrier "for pointwise-envelope certificates". The only cost reduction proposed (§7, §16 (v)) is "certifying min Ψ_L directly on the
   finite range", which is still pointwise.
   - §15(3) treats the primes as shift operators, but only to note the O(1) coupling across a Legendre-order cut. There is no
     operator-norm bound of the comb.
   - **Not in Zhu.**
2. **Liu, Thm B (p. 4) and App. B.4 (pp. 14–15).** **This is the lever.**
   - Liu writes M = (7/2)I − Σ_{n∈{2,3,4,5,7,8}} c_n J_{log n}, with J_a the symmetrized compressed shift, and proves
     (9617/10400)I ⪯ M ⪯ (63183/10400)I by a weighted Young/Schur inequality with q(u) = 1 + (5/8)(u/L)² on seven rational cells.
   - Equivalently ‖P_{17/16}‖ ≤ 2.5753, against the pointwise A_L = 6.34. The archimedean constant 7/2 then absorbs the prime operator,
     and A(t) − 7/2 ≥ 123/1280 > 0 is needed only beyond Ω = 256. Zhu's T₁(17/16) would be about 3570.
   - That is exactly "an operator bound on the comb replaces the pointwise sup, and the threshold drops from 2πe^{A_L} to roughly
     2πe^{‖P‖}". **So §3's inequality is Liu's, at L = 17/16.**
   - Liu's split is sharp: band projection B_band with a sinc kernel. Its price is the band-complement estimate
     I − B_band ⪰ 2⁻⁴⁹¹⁵⁸ I (App. B.1), the source of his tiny constant 2⁻⁴⁹¹⁶².
   - His Obstruction Theorem shows that a tail-dropping localization fails past log 8/2. That is consistent with our modulated-packet
     picture: the c_8/2 coefficient is the half-norm of a shift > L.
3. **Yoshida 1992, Lemma 3.** Per Liu p. 2 and Suzuki p. 2 (both CITED-READ), Yoshida obtains "any prescribed positive lower constant
   on a sufficiently high Fourier complement". That is plausibly an operator-type high-frequency bound in 1992. I did not read
   Yoshida (not on arXiv), so this is second-hand.
4. **Suzuki (screw function) and Desogus.**
   - Suzuki: operator realization; no prime-operator norm threshold.
   - Desogus: operator-level shift routing (Mellin unit cells). It claims RH; that claim is unrefereed and irrelevant here. It has no
     smooth split.
   - Neither contains the smooth-split threshold.
5. **Verdict.**
   - The operator-norm lever is **prior art (Liu 2026, Thm B / App. B.4; possibly Yoshida 1992)**.
   - Not found anywhere read, so possibly new but small:
     - (a) the exponential-type smooth split, under which the high band is the exact Weil form Q_{L′}(g ⋆ ψ̌), so no band-complement
       estimate is needed;
     - (b) the threshold law T_op(L) = Ω⁻¹(λ_max(P_{L′})), with λ_max ≈ 0.33–0.36·A_L, tabulated against Zhu's T₁;
     - (c) path-graph chain bounds and iterated-weight Schur bounds for general L;
     - (d) the zero-side low band.
   - The §0 headline and §3 have been corrected (§0 item 0, §11). bb should review it as "Liu's lever, re-implemented with a smooth
     split", not as a new lemma.

### 13.4 Cost model for the full-class run (planning numbers; COMPUTED by scripts/x1_cost.py 35c5f84a → out/x1_cost.jsonl 298c4028)

**Design.** This is the zero-side variant of a Zhu-type one-stroke reduction with §2's smooth split. The head matrix per parity is

  H = Z_S + β(I − B_{T♯}) − η_neg·B_{T_op},

where:
- Z_S is the zero Gram over the zeros γ ≤ T♯, with weights 2φ_lm(γ) ≥ 2(1 − ψ²). Zeros above T♯ are dropped, which is allowed because
  their terms are ≥ 0.
- B_T is the band projection (1/2π)∫_{|t|<T}ĝ_jĝ_k. It has a closed form through Lommel's integral ∫J_μJ_ν dx/x, from values of
  J and J′ at LT.
- β = ψ(T♯)²(log(T♯/2π) − 1/T♯ − λ_max) is the floor beyond T♯, with Zhu Lemma 3.1 as the envelope.
- η_neg absorbs the ψ²-weighted negative band below T_op.

There is **no pole vector** in the head, because the pole enters only through F_hi(±i/2) ≤ E_pole. There is **no digamma quadrature**:
the continuous weight above T_op is dropped (it is ≥ 0) except for the floor β.

The tail coupling is Zhu's (13): |ĝ_n(t)| ≤ √(2L(2n+1))(Lt)^n/(2n+1)!!, which decays super-exponentially once n > eLT♯/2, for both Z_S
(S ⊂ [0, T♯]) and B_{T♯}. Zhu's Gershgorin and Schur estimates for ε_D and ε_B then transfer verbatim.

| target | ε | λ_max(L′) (ARB) | T_op | k | D (ψ ≤ ψ_req) | T♯ | β | Legendre orders (total / per parity) | zeros needed | digits |
|---|---|---|---|---|---|---|---|---|---|---|
| L = 1.15, margin 2e−43 | 0.4 | 3.4848 | 205 | 44 | 765 | 1185 | 1.42 | 1851 / 926 | 800 | ~65 (220 bits) |
| **L = 1.15 (best)** | **0.6** | 4.0076 | 346 | 44 | 513 | **1003** | 0.86 | **1566 / 784** | 650 | ~65 |
| L = 1.15 | 0.2 | 2.9792 | 124 | 44 | 1520 | 2073 | 2.28 | 3240 / 1621 | 1584 | ~65 |
| L = 1.19 (Zhu's retracted support), margin 1e−47 | 0.32 | 3.4848 | 205 | 48 | 1042 | 1540 | 1.63 | 2490 / 1246 | 1104 | ~70 |
| L = 1.4939 (EP5), margin 1e−93 | 0.2 | 4.8853 | 832 | 90 | 3168 | 4886 | 1.43 | 9921 / 4961 | 4399 | ~115 |

**Comparison.** Zhu's corrected cost for a valid one-stroke certificate at L = 1.19 is T♯ ≈ 1.2·10⁴ and 1.4–2·10⁴ orders, "out of reach
for a pure-Python pipeline" (CITED-READ p. 17). The smooth split plus λ_max needs about 2.5·10³ orders: 6–8 times fewer, which is
roughly 200–500 times less dense linear algebra. Zhu's actual 950-even-mode, 70-digit run took 10 CPU-hours in mpmath.

**Wall-clock at L = 1.15** (784 per parity, about 240 bits; estimated, not measured):

| item | method | estimate |
|---|---|---|
| (i) Bessel tables | Miller backward recurrence in Arb, 650 zeros plus about 1600 band nodes × 1566 orders; precision raised with x (see the §13.2 note) | ≤ 5 CPU-min |
| (ii) Z_S | arb_mat product, 784 × 650 × 784 per parity | ≤ 5 CPU-min |
| (iii) B_{T♯} | closed-form Lommel entries, 784² per parity | ≤ 10 CPU-min |
| (iv) verified Cholesky | midpoint LDLᵀ (784³/6 ≈ 8·10⁷ Python-level arb ops ≈ 3 CPU-min) plus Arb residual via arb_mat_mul | ≤ 10 CPU-min per parity |
| (v) tail constants ε_D, ε_B | Zhu §5.3 style | seconds |

- **Total about 1 CPU-hour** for ζ (both parities), and the same again per control below.
- **Wall-clock at 8 workers:** about 15–30 minutes, with the parities and controls in parallel. **Memory:** about 784² × 4 matrices ×
  ~150 B ≈ 0.4 GB per worker.
- This revises my earlier 20–40 CPU-hour estimate down. That figure assumed 1400 modes per parity, mpmath linear algebra and the
  looser T_op. Treat the new figure as unvalidated until the dress rehearsal below has run.
- L = 1.4939 is about 5000 per parity at 115 digits: of order 100 times more, ~1–3 CPU-days. That is the scale of Zhu's §16 (vi)
  remark.

**Staged plan, cheapest first, each stage gated on the previous one:**
- **R0 (dress rehearsal; estimated to fit the standing 30-minute, 1-core limit; I can run it on request):** L = 0.8, where Zhu's full-class certificate gives 8.9e−18 ≤ λ* ≤ 2.27e−17.
  The zero-side full-class bound must land inside [8.9e−18, 2.27e−17]. This independently reproduces a published certificate by a
  different (zero-side) route.
- **R1:** L = 17/16 against Liu's coercivity 2⁻⁴⁹¹⁶². Expect a far larger constant (~1e−34, from the class values in §4).
- **R2:** L = 1.15, the target.

**Falsification controls built into the same run** (the lead's request; same code, same parameters):
- **(F1) H on the full class at L = 1.15.**
  - Inputs: H's own zero multiset, which is ζ's zeros plus the FF rows 0.874792 ± i(1.184895 + 5.719202k). The rows are known in
    closed form, so no RH is needed for them. Off-line terms enter as their exact complex values ĝ_j(z)·conj ĝ_k(z̄).
  - H's own explicit formula: Γ_R(s)·9^s, weights c(3^k) = log 3·(1 − p_k), and λ_max(P^H) from the same Schur code with signed
    weights replaced by |c|.
  - Expected: the head matrix is indefinite. Its bottom vector, re-evaluated by W1's geometric-side certified Rayleigh code, gives
    Q^H < 0 (W1: −0.196 at 1.14, −1.66e−3 at 1.129493).
  - So the same run certifies H negative on the full class. A single negative witness already proves indefiniteness on any class
    containing it.
  - **Pass criterion: the ζ run certifies > 0 and the H run produces a certified negative witness.**
- **(F2) Input-integrity control.** Run the ζ pipeline with H's rows inserted as if they were on-line zeros (their ordinates only).
  The certificate must be refused at the input stage, because the RH-to-T₀ check (Arb winding on the box around 0.875 + 1.185i)
  certifies an off-line zero. This tests that the zero-side certificate's soundness rests on the input verifier.
- **(F3) Precision control.** Rerun ζ with the zeros rounded to 18 digits. That is below √margin ≈ 4e−22 at L = 1.15 (Zhu's Remark 11.2
  sizing). Either the residual accounting must refuse, or the certified floor must collapse. This shows the precision budget is real.
- **(F4) DH at L = 1.75** (optional; heavy). This is the full-class version of §13.2.

### 13.5 P2 coordination: is Q the same object as P2's m_X?

**Yes, on a one-parameter slice** (§3b, checked against P2's Theorem M; P2 memo d78a468e §2.2). Q(f_t)/‖f_t‖² = m_X(t) + 2Re K(1 − s)
− 2Σ_k Re K(−2k − s), with:
- f_t = e^{−itx}·1_{[−L,L]};
- log X = 2L;
- the pole and trivial-zero terms explicit.

What follows from this:
- P2's Cesàro comb A^C is the box value of ⟨P_L f, f⟩/‖f‖². Since λ_max(P_L) = (1.05–1.06)·A^C on L ∈ [1, 2], the box is within 6% of
  the worst g.
- So P2's slice wall ℓ(t) > A^C and the full-form wall Ω > λ_max(P_L) are the same wall to within 6%, not separate ones.
- No duplication: P2 works on the prime side, on the slice, near t ~ 10¹³; X1 works on the zero side, for all g, at low height.
- P2 has been sent the dictionary and the shared scripts. No reply had arrived when this section was written.

---

## 14. The approved PILOT at L = 1.0: full-class certificate, measured cost, H control, extrapolation

**Approval and limits** (lead, relaying the user, 2026-10-31): "pilot first, then decide". At most 8 workers, BLAS pinned to 1,
at most 4 CPU-hours, background run with a DONE file and foreground polling. The full L = 1.15 run is NOT approved and has NOT been run.

### 14.1 What is certified

**Theorem (CERTIFIED, same-session, unreviewed).** For every complex g ∈ C_c^∞(−1, 1),

  **Q(g) ≥ 4.2169·10⁻³⁰‖g‖²**

where Q is Weil's quadratic form in the normalization of §2/§1b (Zhu eq. (2), Liu eq. (1)). By parity: even sector ≥ 4.2169e−30,
odd sector ≥ 1.0592e−26.

**Trust chain:**
- KERNEL: RH to 11 000, AND_ladder_h11000_kernel, GRANTED PR #748.
- FLINT: the positions of the 221 zeros with γ ≤ 430. Only the positions are load-bearing (bb §3).
- CITED-READ: Trudgian's N(T), used in E_off.
- ARB for everything else, including:
  - λ_max(P_{1.3}) ≤ 3.233970 by the iterated Schur test (§13.1);
  - the kernel constants, with I_k computed both by Arb integration and in closed form, which agree;
  - the Bessel tables;
  - the quadrature with its disk remainder;
  - the Lommel entries;
  - Zhu-type tail and coupling bounds;
  - the verified Cholesky: a midpoint factor plus an Arb residual.

**Comparison.**
- Zhu's reference floor λ*(1.0) = 5.88e−30 (Table 1, CITED-READ). The certified lower bound is 72% of it.
- W1/gate0's certified Rayleigh upper bound is 6.282776e−30 (ww1 gate0, RECORD). So the two-sided certified enclosure is
  **4.2169e−30 ≤ λ*(1.0) ≤ 6.283e−30**, a factor of 1.49. Zhu's L = 0.8 enclosure has a factor of 2.6.
- Liu's Theorem A at the same window certifies 2⁻¹⁵¹ ≈ 3.5e−46 (CITED-READ). This certificate is 16 orders of magnitude stronger,
  at 56 CPU-seconds.
- The window is not new: Liu reaches 17/16 > 1.0.

**Method** (scripts/x1_pilot.py, run as out/x1_pilot_as_run_L1.0.py 583c9eda; library out/x1_pilot_lib_as_run_L1.0.py baad6871;
result out/pilot_L1.0/pilot_result.json 68a873ff; log 3ba35cef). For all g ∈ C_c^∞(−L, L), §2 gives Q(g) ≥ R(g), where

  R(g) = Σ_{γ∈S} 2w_γ|ĝ(γ)|² + β(‖g‖² − B_{T♯}(g)) − η‖g‖².

Parameters:

| parameter | value |
|---|---|
| L | 1.0 |
| ε | 0.6, so L′ = 1.3 |
| kernel | K₁ = c_k sinc(at)^k, k = 30, a = 0.01, exact c_k = a/I_k, I_k = 0.788692170388988… |
| T_op | 159.4689 |
| T | 403 |
| T♯ | 430 |
| T₀ | 11 000 |
| S | 221 zeros, γ ≤ 428.13, weights w_γ = χ(2 − χ) ∈ [0.379, 1] from Arb integrals of K₁ |

Constants (all ARB):

| constant | value | how |
|---|---|---|
| ψ_top | ≤ 3.209e−19 | ψ ≤ 2(½ − G(T − T_op)) on \|t\| ≤ T_op |
| η_neg | 8.862e−37 | ψ_top²(λ + 5.3722) |
| β | 0.6426 | ψ ≥ ½ + G(T♯ − T) = 0.8049 beyond T♯, times Ω(T♯) − λ |
| E_off | 9.4e−51 | |
| E_pole | 2.35e−39 | ψ(±i/2) by an Arb contour integral |
| η | 8.886e−37 | |

Head, per parity: the Legendre modes n < 760 (380 per parity), A = Z′ + β(I − B′) − ηI.
- Z′ is the zero Gram.
- B′ is the band projection. Off-diagonal entries come from Lommel's identity; diagonal entries from 40-point Gauss-Legendre on unit
  panels, with the disk remainder of Liu App. A.4, ≤ 4.3e−44 per entry.
- **Lommel against quadrature agrees to ≤ 3e−149** on 5 test pairs.
- Bessel ball radii ≤ 8.5e−223. Max entry radius 2.7e−41.

Tail and coupling (Zhu (13)), from analytic entry bounds |j_n(x)| ≤ xⁿ/(2n+1)!! with X = 430:
- ‖C_AD‖ ≤ 3.3e−83;
- ‖B′_DD‖ ≤ 6.5e−178;
- λ_min(D) ≥ 0.6426.

Shift ladder: the midpoint Cholesky plus Arb residual passes at c = 10^{−29.375} (even) and 10^{−25.975} (odd), and fails at the next
1/40-decade step up. So λ_min(R) ≥ min(λ_A, λ_D) − ‖C‖ ≥ 4.2169e−30 (4.216965…e−30; bounds round down).

**Dress rehearsal** (out/pilot_smoke, L = 0.5, N = 200): full class Q ≥ 7.94e−7, against the true 9.34e−7 (Zhu Table 1) and KWin2's
kernel-checked 3.5e−7. Lommel agrees with quadrature there to 1e−148.

### 14.2 Measured cost

| run | CPU | wall | peak RSS | notes |
|---|---|---|---|---|
| pilot, L = 1.0 | **56.3 CPU-s** | **32.0 s** at 8 workers | 0.54 GB (main) + 0.03 GB per worker | both parities, full ladder |
| H control, L = 1.14 | 160 CPU-s | 122 s | 0.96 GB | |
| geometric-evaluator validation | 96 CPU-s | 1 core | | |
| smoke runs | ~6 CPU-s | | | |

The total is well under the 4 CPU-hour cap. The earlier estimates (20–40 CPU-hours in §9, then ~1 CPU-hour in §13.4) were far too
pessimistic. The linear algebra is small: 380 per parity, where the crude-tail design of §13.4 would have needed ~480 at L = 1.0
(out/x1_pilot_design.jsonl), because the exact kernel tails replace the (aD)^{−k} bound. Python-flint's C-level arb_mat products also do the heavy lifting.

### 14.3 The built-in H control (L = 1.14, where H is certified indefinite by W1)

**Construction.** H = ζ·P(3^{−s}), and Q^H = Q^ζ + FF, with FF(g) = log 3·[4h(0) + 2Σ_k p_k 3^{−k/2} h(k log 3)]. This identity is
exact (PROVED by Poisson on the four FF rows in W1 §1, RECORD). So R^H := R^ζ + FF is a valid lower bound for Q^H.

**The same pipeline** (scripts/x1_pilot.py, with obj = H; params out/pilot_Hcontrol/params.json 35513f7f; result
out/pilot_Hcontrol/pilot_result.json b1d393da) builds R^H's head with the FF matrix added. The FF matrix is computed by exact
Gauss-Legendre overlaps and arb_mat products.

**(a) Refusal.** The verified Cholesky FAILS for both parities at every shift tried, down to 1e−39. **The pipeline refuses H.**
- This refusal is necessary but not very informative. At these relaxed parameters (η ≈ 2e−8, β = 0.235), R^H's high-frequency
  directions are spuriously negative: the high band carries ζ's minorant β, not H's own Ω, and FF's symbol can reach ≈ −8 there.
- An informative paired refusal needs certificate-grade ζ parameters at L ≥ 1.13. That is essentially the unapproved L = 1.15 run.

**(b) Certified negativity.**
- The bottom eigenvector of R^H's low-mode block (degree < 64, even sector, float eigenvalue −0.1824), evaluated by the INDEPENDENT
  geometric-side Arb evaluator (scripts/x1_geom.py cdec1e14; it uses no zero data), gives
  **Q^H(v)/‖v‖² = −0.17051388083 ± 4e−12 < 0**. This is CERTIFIED: one explicit v ∈ C_c-limit of the window.
- So **H is certified negative on the full class at L = 1.14.** ζ on the same v gives +0.79138.
- Calibration of the evaluator itself:
  - g = (1 − (u/L)²)⁴ reproduces bb's 2.2673688e−6 at L = 1.0 and 1.0720754e−6 at L = 1.15;
  - W1's certified H witness at L = 1.130664 is reproduced as −0.00237635582 ± 6e−12, against W1's −0.0023763558246.

### 14.4 Extrapolation to L = 1.15 (not approved, not run)

Exact-tail design (scripts/x1_pilot_design2.py 2e4c1cce logic, η target 1e−49 against a margin of ~2e−43):

| ε | k | L′ | λ_max (ARB) | T_op | T | T♯ | β | X = LT♯ | N_cut | per parity |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.2 | 40 | 1.25 | 2.9791 | 123.6 | 1107 | 1199 | 1.45 | 1379 | 1999 | 999 |
| 0.3 | 40 | 1.30 | 3.2340 | 159.5 | 815 | 876 | 1.09 | 1008 | 1494 | 747 |
| 0.4 | 40 | 1.35 | 3.4848 | 204.9 | 697 | 743 | 0.82 | 854 | 1285 | 642 |
| **0.6** | 40 | 1.45 | 4.0075 | 345.6 | 674 | **704** | 0.45 | 810 | **1224** | **612** |

Scaling from the measured pilot (380 per parity, X = 430):
- Bessel and quadrature tables ∝ X·N_cut, about 3.0×.
- Cholesky ∝ m³, about 4.2×.
- About 1.5× more ladder steps.
- Precision: prec 320 bits covers a 1e−43 margin; HIPREC 2048 covers the Bessel recurrence at X ≈ 810.

**Estimate: about 5 CPU-minutes, 2–3 minutes wall at 8 workers, ~1.5 GB peak.**

Risks:
- (i) the 1.15 margin, ~2e−43, sits 13 orders below 1.0's. The ladder needs precision headroom, which 320 bits give, and its range
  must be set to [1e−40, 1e−46].
- (ii) The Bessel-radius guard added after the pilot (x1_pilot_lib.py 83476f99) caught a radius blow-up at X ≈ 567. It is already
  in place.
- (iii) It still rests on the ARB Schur bound λ_max(P_{1.45}) ≤ 4.0075 (my code). With the PROVED chain bound alone, the best choice
  is ε = 0.4 (chain(1.35) = 5.5375, T_op = 1596), giving T♯ ≈ 2.1·10³, X ≈ 2.45·10³ and N_cut ≈ 3.4·10³ (1.7·10³ per parity). That is
  about 20× the Cholesky cost and 8× the tables: ~1–2 CPU-hours (estimate).

**What a 1.15 success would mean** (bb §6, unchanged):
- the first certified full-class window past Liu's 17/16 and past H's certified crossing 1.129493;
- banking (it uses RH to 11 000);
- not RH progress;
- release outside the team is the user's call.

### 14.5 Soundness notes for bb's review of the pilot

- Every inequality in R is one bb passed in REVIEW_X1 §1–2, with two refinements:
  - η_neg uses (1/2π)∫_{|t|<T_op}|ĝ|² ≤ ‖g‖², which is sharper than the memo §2's 2L·2T_op version;
  - β uses ψ(t) ≥ F(t − T) = ½ + G(t − T) for t ≥ T, from ψ = 1 − F(t + T) + F(t − T) and F ≤ 1.
- The zeros between T♯ and T₀ are dropped (termwise ≥ 0). Zeros above T₀ enter only through E_off.
- Gauss nodes and weights are Arb balls (arb.legendre_p_root). The remainder uses |j_n(z)| ≤ e^{|Im z|} (Poisson representation,
  |P_n| ≤ 1) and Liu A.4's disk argument with R = 4h. Both are PROVED.
- Lommel: ∫_0^X j_m j_n = X²(j_m′j_n − j_n′j_m)(X)/(m(m+1) − n(n+1)), from (x²y′)′ + (x² − n(n+1))y = 0. PROVED, and checked
  against quadrature to 1e−148.
- The coupling bound uses |j_m| ≤ 1 for head modes and xⁿ/(2n+1)!! for tail modes. ‖C‖₂ ≤ (‖C‖₁‖C‖_∞)^{1/2}, with column sums
  maximal at n = N because √(2n+1)K_n decreases for N > eX/2.
- Not independently checked:
  - my iterated Schur code at L′ = 1.3. bb reproduced the non-iterated procedure. The schur_sup Arb evaluator is the same function.
  - the pilot code as a whole.
- Recommended review: bb re-runs out/x1_pilot_as_run_L1.0.py, or writes an independent evaluation of A from the stored parameters.

### 14.6 P2's note (received)

- P2 applied the correction: the all-g alignment constant is λ_max(P_L), 1.05–1.11·A^C.
- P2 hands the "cluster clause" to this all-g line. On the box slice, P2's explicit converse excludes only displacement-isolated zeros:
  a crowd of comparably displaced zeros within R is not excluded, and unknown far zeros set a floor η* ≈ 0.4 unless the window grows
  like a power of X. Positivity for all g is the natural tool against crowds.
- Noted: this is a converse (detection) question, AC1/AC7, and was not attempted here. P2's explicit constants are in
  dq1/P2/scripts/c11_m3_explicit.py.

---

## 15. Staged validation R0 and R1, controls F1–F3, measured costs, extrapolated R2

The lead's instruction of 2026-10-31: R0 and R1 replace the single pilot; same limits (≤ 8 workers, BLAS = 1, ≤ 4 CPU-hours total);
"if R0 misses Zhu's enclosure, STOP". **R0 landed inside, so I proceeded.** R2 is not approved and was not run.

**Code.** scripts/x1_pilot.py (current dccdb9be; the L = 1.0 as-run copy is out/x1_pilot_as_run_L1.0.py) and scripts/x1_pilot_lib.py
(83476f99). The method is §14.1's, unchanged.

**Two fixes made during R0, before any R0 result was used:**
- (i) X = L·T♯ is now formed at 2048 bits from the decimal strings. At L = 0.8 the 256-bit X carried a radius of 1e−75, and the Bessel
  recurrence amplified it to entry radii of 4.5e−6, so the first R0 attempt refused itself. The L = 1.0 pilot is unaffected, because
  1.0 and 430 are exact.
- (ii) The Bessel-radius guard from §14.4.

### 15.1 R0: L = 0.8 (gate: Zhu's two-sided enclosure)

| item | value |
|---|---|
| ε / k / L′ | 0.8 / 20 / 1.2 (λ_max ≤ 2.7458, ARB iterated Schur; T_op = 97.88) |
| T / T♯ / X | 218 / 234 / 187.2 |
| modes | N_cut = 380 (190 per parity) |
| zeros | 99 (γ ≤ 234), w ∈ [0.371, 1] |
| η | 3.51e−24 (E_pole 1.5e−26, E_off 7e−37) |
| β | 0.5548 |
| ‖C‖ | 2.6e−63 |
| max entry radius | 4.7e−34 |
| Lommel against quadrature | ≤ 1.4e−65 |
| **certified (full class)** | **even ≥ 1.1220e−17, odd ≥ 1.1220e−14** |
| reference (CITED-READ, Zhu Thm 1.2, Thm 6.2, Table 1) | even: 8.9e−18 ≤ λ ≤ 2.27e−17 (floor 1.65e−17); odd: 8.206e−15 ≤ λ ≤ 2.347e−14 (floor 1.57e−14) |
| **gate** | **PASS**: both sectors inside Zhu's enclosures. Our even lower bound is 26% above Zhu's certified lower bound |
| cost | 11.7 CPU-s, 5.1 s wall, 0.17 GB |

Files: out/R0_L0.8/params.json 88b0ec1d → pilot_result.json 17229bf2.

### 15.2 R1: L = 17/16 (compare with Liu)

| item | value |
|---|---|
| ε / k / L′ | 0.5 / 36 / 1.3125 (λ_max ≤ λ_max(P_{1.35}) ≤ 3.4848 by monotonicity; T_op = 204.9) |
| T / T♯ / X | 550 / 585 / 621.6 |
| modes | N_cut = 980 (490 per parity) |
| zeros | 330 (γ ≤ 585), w ∈ [0.363, 1] |
| η | 7.54e−42 |
| ‖C‖ | 2.0e−59 |
| max entry radius | 5.2e−41 |
| **certified (full class)** | **even ≥ 3.7558e−35, odd ≥ 1.4125e−31** |
| Liu Thm B (CITED-READ in full) | Q ≥ 2⁻⁴⁹¹⁶²‖g‖² ≈ 10⁻¹⁴⁷⁹⁹ (sharp-band split; constant set by the band-complement estimate δ = 2⁻⁴⁹¹⁵⁸) |
| certified upper bound (new) | λ*(17/16) ≤ **7.5211e−35** (7.52103e−35 ± 4.1e−41, recomputed after bb's R-a fix; §18), see below |
| enclosure | **3.7558e−35 ≤ λ*(17/16) ≤ 7.5211e−35** (factor 2.0). Zhu's Table 1 log-interpolation between 1.0 and 1.1 gives ≈ 3e−35; that is not a bound |
| cost | 128.5 CPU-s, 83 s wall at 8 workers, 0.97 GB |

**The certified upper bound** (scripts/x1_upper.py e1e68607 → out/R1_L17_16/upper_bound.json 3052d351):
- Proposal: the even bottom eigenvector of the zero-side class Gram (N = 128, 2000 zeros; zero-side value 4.98e−35). A proposal needs
  no certification.
- Evaluation: x1_geom.Q_geom on the geometric side at 400 bits, with no zero data and the [0, δ] archimedean piece bounded
  analytically with δ = 1e−45.
- Result: Q(v)/‖v‖² = 7.52103e−35 ± 4.0e−41. After bb's R-a fix (§18): ± 4.05e−41, rounded-up string 7.521027119668286e−35.
- Cost: 658 CPU-s on 1 core (one 11-minute job). This is the most expensive single step so far. A degree-128 polynomial makes each
  h(x) evaluation O(n²).

**Comparison with Liu.**
- Same window, full class, complex g, unconditional. Liu's statement uses no zero data. Ours uses the kernel-checked RH to 11 000 and
  FLINT positions: banking, as always.
- The constant is about 14 760 orders of magnitude larger, and it is within a factor 2 of the truth.
- The difference in method: Liu's sharp band projection forces a band-complement estimate. The smooth split replaces it by tails that
  are super-exponentially small. Low frequencies are handled exactly by the zeros rather than by a 448-mode prime-side head.
- The operator-norm lever is Liu's (§13.3).

Files: out/R1_L17_16/params.json 525409f0 → pilot_result.json 866c4961.

### 15.3 Controls F1–F3, in the same code

| control | what must happen | result | evidence |
|---|---|---|---|
| **F1** H certified negative | same pipeline on H must refuse; a certified negative full-class witness must result | **PASS.** Refused in both parities (ladder down to 1e−39). Q^H(v)/‖v‖² = **−0.17051388083 ± 4e−12** at L = 1.14 (geometric side, Arb); ζ on the same v gives +0.79138 | §14.3; out/pilot_Hcontrol/pilot_result.json b1d393da |
| **F2** H's rows as fake zeros refused | input verifier: accept γ only on a certified sign change of Hardy Z across [γ − r, γ + r] | **PASS.** 221/221 genuine FLINT zeros below 430 accepted (r = 1e−30). **75/75 FF-row ordinates refused** (1.184895 + 5.719202k ≤ 430; e.g. Z(1.184895 ± 1e−6) = −0.6696, −0.6696) | scripts/x1_zero_verify.py 235b5cba → out/F2_verify.json f6d4ff84 |
| F2 (c) why input integrity matters | bypass the verifier: insert the 41 row ordinates below 234 as zeros at R0 | the pipeline then "certifies" Q ≥ **1.68e−10** at L = 0.8. That is **seven orders above Zhu's certified upper bound 2.27e−17, i.e. false**. So input integrity is load-bearing. Note that x1_zero_verify is a separate check, not wired into x1_pilot.py (bb N-f, §18) | out/F2c_R0/pilot_result.json 22c40c8f |
| **F3** 18-digit zeros fail the precision budget | zeros supplied to 18 significant digits, with honest balls of ½ ulp | **PASS (refused).** Entry radii explode to 2.5e+45 (R0) and 1.9e+187 (R1): the Bessel recurrence amplifies the 1e−16 input radius. Every ladder step fails at both R0 and R1 | out/F3_R0/pilot_result.json f2314b03; out/F3_R1/pilot_result.json b66b887c |

**F3 sizing note.** Zhu's Remark 11.2 sizing (δ ≲ √λ*) is for floating proposals. In ball arithmetic the zero radius enters the Gram
linearly and is amplified by the upward Bessel recurrence. So the rigorous requirement is δ ≪ λ*/amplification. FLINT's 2048-bit
balls (radius ~1e−600) meet it with an enormous margin.

### 15.4 Measured costs, and the extrapolated R2

| run | L | modes per parity | CPU-s | wall-s (8 workers) | peak RSS |
|---|---|---|---|---|---|
| R0 | 0.8 | 190 | 11.7 | 5.1 | 0.17 GB |
| pilot | 1.0 | 380 | 56.3 | 32.0 | 0.54 GB |
| R1 | 17/16 | 490 | 128.5 | 83.2 | 0.97 GB |
| R1 upper bound (1 core) | 17/16 | 64 (deg < 128) | 657.6 | 661 | — |
| F1 (H control) | 1.14 | 490 | 159.6 | 121.7 | 0.96 GB |
| F2 verifier | — | — | 0.5 | 0.5 | — |
| F2(c) | 0.8 | 190 | 16.1 | 10.1 | 0.19 GB |
| F3 R0 / R1 | 0.8 / 17/16 | 190 / 490 | 14.4 / 116.5 | 8.5 / 73.1 | 0.07 / 0.27 GB |
| smoke, geometric validation, Schur scans | — | — | ~150 | — | — |
| **total** | | | **≈ 1310 CPU-s ≈ 22 CPU-min** | | |

That is about 9% of the 4 CPU-hour budget.

**Extrapolated R2** (L = 1.15; the exact-tail design of §14.4: ε = 0.6, k = 40, T♯ ≈ 704, X ≈ 810, N_cut = 1224, 612 per parity;
margin ~2e−43, η target 1e−49):
- Measured scaling from R0 → pilot → R1 (190 → 380 → 490 per parity: 11.7 → 56 → 128 CPU-s) is about m^{2.3–2.5}, not m³; the
  Cholesky is not yet dominant.
- 490 → 612 therefore gives **≈ 230–280 CPU-s, ≈ 2.5–3.5 minutes wall at 8 workers, ≈ 1.5 GB**. Allow a factor of 2 for a longer
  ladder (the margin at 1.15 is 1e−43; set the ladder to [1e−40, 1e−46]): **≤ 10 CPU-min**.
- An optional matching certified upper bound (the x1_upper.py route) costs ~11 CPU-min per run at degree 128.
- Still to be validated at R2: the Bessel recurrence at X ≈ 810 up to n = 1224 (radius guard in place), and the 1.15 margin's ladder
  at 320 bits.
- With the proved chain bound alone, in place of the ARB Schur bound, estimate ~1–2 CPU-hours (§14.4).

### 15.5 What R0/R1 establish and do not establish

- **Established (CERTIFIED, same-session, unreviewed):**
  - the pipeline reproduces a published two-sided certified enclosure (Zhu, L = 0.8) in both parity sectors;
  - it improves the only published full-class constant at 17/16 (Liu) by ~14 760 orders, with a factor-2 two-sided enclosure;
  - it refuses H, refuses fake zeros, and refuses under-precise zeros;
  - all three controls show the failure mode named in the brief.
- **Not established:**
  - any window beyond Liu's 17/16. R2 at 1.15 would be the first, and it is unapproved;
  - independence: superseded, see §17 (bb re-ran the pilot and checked L′ = 1.3; the bounds at 1.2/1.35/1.45 are my code only);
  - anything about RH. These certificates consume RH to 11 000, so they are banking. KT-WW1 (no inductive step) is untouched.
- **Release outside the team** (the R1 constant, the 17/16 enclosure) is the user's decision (bb §6).

---

## 16. R2: the full-class certificate at L = 1.15 (approved, run) — **VOID AS RUN**

> **VOID:** every run in this section used lam_max = "4.007545974988204", which is 7.2e−16 BELOW the certified Arb upper bound
> 4.0075459749882047183 of λ_max(P_{1.45}). The floors printed here are not certificates. The valid re-run is §17 (R2 fixed,
> 5f3a64dd). Exception: the H twin's geometric quotient −0.31110 does not use λ_max, so it stands.

**Gate.**
- User approval, conditional on bb's re-run of the pilot. bb PASSED in REVIEW_X1_PILOT.md (c674f388): a bit-identical re-run, an
  independent mpmath Schur check (3.23397 at L′ = 1.3), a sound verified Cholesky, and a reproduced H control.
- The lead's GO followed.
- A **code-hash note for bb.** The review lists the current script as dbbf0ef6, but its F2 note describes the version with X computed
  at HIPREC and the F2(c)/F3 hooks. That is dccdb9be, the file current at the time.
  - R2 must use the X-at-HIPREC fix, because 1.15 is not dyadic (§15).
  - One further change was made **after** bb's review, in the H branch only: ff_matrix now runs at 2048 bits (see F1 below).
  - The ζ path is unchanged from dccdb9be.
- As-run code is archived in out/asrun_L1.15/:

  | file | md5 |
  |---|---|
  | x1_pilot.py | 33baaad5 |
  | x1_pilot_lib.py | 83476f99 |
  | x1_geom.py | cdec1e14 |
  | x1_head_gram.py | bd3460cd |

### 16.1 F1 first: the H control at L = 1.14 re-run with the current library (record replaced)

- bb found that the recorded H-control JSON (b1d393da) had blown-up quadrature balls. Cause: X at 256 bits, since 1.14 is not dyadic.
- The re-run with the current library **exposed a second defect**, in the H branch only. ff_matrix's ball Legendre recurrence at
  320 bits widens like (1+√2)^n, which gave infinite radius at n ≈ 980. It now runs at 2048 bits; max FF radius 3.5e−243.
- New record: out/pilot_Hcontrol/pilot_result.json **6c2ba90d**. The old one is kept as pilot_result_SUPERSEDED_oldlib_b1d393da.json.
  - Tables: Bessel radius 7.7e−121; Lommel against quadrature ≤ 1.6e−149; A radius 1.65e−41.
  - **Refused in both parities.**
  - The certified negativity is unchanged: Q^H(v)/‖v‖² = −0.17051388083 ± 4.3e−12 (geometric, independent of the tables).

### 16.2 The certificate at L = 1.15

Parameters (out/R2_L1.15/params.json fc300b92 → pilot_result.json **9ae746b4**):

| parameter | value |
|---|---|
| ε / k / L′ | 0.6 / 40 / 1.45 |
| λ_max(P_{1.45}) | ≤ 4.007546 (ARB iterated Schur, §13.1). The as-run string was void; the fixed string is 4.007545974988206, independently checked by bb (REVIEW_X1_D13 §1) |
| T_op | 345.65 |
| T / T♯ / T₀ | 674 / 705 / 11 000 |
| X | 810.75 |
| zeros S | 418 (γ ≤ 704.03), w ∈ [0.367, 1] |
| modes | N_cut = 1230 (615 per parity) |
| Gauss rule | **80**-point Gauss–Legendre on unit panels |

Constants (all ARB):

| constant | value | how |
|---|---|---|
| ψ_top | ≤ 8.29e−26 | |
| η_neg | 6.45e−50 | |
| E_pole | 9.0e−60 | |
| E_off | 2.7e−65 | |
| **η** | **6.45e−50** | |
| β | 0.4598 | ψ ≥ 0.8032 beyond T♯ |
| quadrature remainder | 5.5e−92 per entry | |
| Bessel radii | ≤ 7.7e−121 | |
| Lommel against quadrature | ≤ 1e−233 | |
| max entry radius | 2.9e−68 | |
| ‖C_AD‖ | ≤ 8.7e−55 | |
| ‖B′_DD‖ | ≤ 4.3e−122 | |
| λ_min(D) | ≥ 0.4598 | |

Shift ladder: the Cholesky passes at 10^{−42.85} (even) and 10^{−39.15} (odd), and fails at the next 1/40-decade step.

**Theorem (CERTIFIED; same-session; banking).** For every complex g ∈ C_c^∞(−1.15, 1.15), **Q(g) ≥ 1.4125·10⁻⁴³‖g‖²**. By
sector: even ≥ 1.4125e−43, odd ≥ 7.0794e−40.

Trust chain:
- KERNEL: RH to 11 000 (h11000, GRANTED PR #748).
- FLINT: the positions of 418 zeros.
- CITED-READ: Trudgian's N(T).
- ARB: everything else, including the iterated-Schur bound at L′ = 1.45.

**Consistency.** The value is not certified as an upper bound, and no certified upper bound at 1.15 was computed. It agrees with:
- the zero-side class value 1.9e−43 (N = 160, §4; COMPUTED, not a bound either way);
- the log-midpoint of Zhu's Table 1 floors at 1.1 (2.04e−38) and 1.2 (7.94e−49), which is about 1.3e−43.

**A failed first attempt** (kept as out/R2_L1.15_attempt1_gl40_quaderr/, pilot_result.json da3a81d8):
- With the pilot's 40-point rule, the disk remainder was 8.1e−44 per diagonal entry. Entry radii reached 5.8e−41, and the residual
  floor was c − n·max|r| ≈ −3.6e−38 at every shift. So the pipeline **refused itself**: the precision budget binding, as F3 predicts.
- Raising the rule to 80 points (4⁻¹⁶⁰) fixed it.
- That attempt cost 705 CPU-s.

### 16.3 The paired H control at L = 1.15 (certificate-grade, identical parameters, same code)

Run: out/R2_L1.15_H/params.json 668a5264 (the 16.2 parameters plus obj = H) → pilot_result.json **c0643d37**.

| | ζ (16.2) | H (same η, β, S, modes, ladder) |
|---|---|---|
| verified Cholesky | **passes**: 1.4125e−43 (even), 7.0794e−40 (odd) | **fails in both parities** at every shift from 1e−38 to 1e−47 |
| float λ_min of the full head | (positive) | −0.838, both parities: partly the high-frequency artefact of §14.3(a) |
| float λ_min of the low-mode block (degree < 64) | — | **−0.316 (even)**: where R ≈ Q, i.e. H's genuine direction |
| geometric certified quotient of that block's bottom vector | ζ: +0.69725 | **H: −0.31110012175 ± 1.5e−12 < 0, CERTIFIED** |

- **Why this is the informative paired refusal.** At identical certificate-grade constants (η = 6.5e−50, the same zeros, the same
  minorant), the ζ form is certified positive to 1.4e−43. The only change is H's exact FF-row correction, and it drives the head
  negative by O(1).
- Its genuine low-frequency negative direction is certified negative by the zero-free geometric evaluator.
- W1 certified H at 1.14 (−0.196, V_128) and at 1.2 (−0.712). The −0.311 at 1.15 sits between them.

### 16.4 Comparison: Liu's 17/16, and H's crossing 1.1295

- **Liu** (CITED-READ in full): full class at half-width 17/16 = 1.0625 with constant 2⁻⁴⁹¹⁶², the largest certified window in the
  literature I read. The literature checked is Zhu, Liu, Suzuki, Desogus and two alphaXiv searches (§13.3).
- **R2's window, 1.15, is 8.2% wider.** R1 shows that at Liu's own window the method gives 3.7558e−35 against Liu's 2⁻⁴⁹¹⁶².
- **H's crossing.** W1 certified H indefinite at 1.129493. R2 certifies ζ positive (full class) at 1.15 > 1.129493, and the same run
  certifies H negative at 1.15. This is the first full-class window that **separates ζ from G's zeros-only form H**, which fails at
  its Ramanujan step (c(9) = 15 log 3).
  - It is still banking: H's off-line FF rows at height 1.18 lie below the verification height, and our input verifier refuses them
    (F2).
  - So the separation is a consequence of verified RH, not of a zero-free mechanism.
- **What it does not do.** It says nothing about EP5 (crossing 1.4939) or DH (1.75), and nothing about RH. KT-WW1 (no inductive step)
  is untouched.

### 16.5 Measured cost (this stage)

| run | CPU-s | wall-s | peak RSS |
|---|---|---|---|
| F1 re-runs at L = 1.14 (current library; then with the FF fix) | 159 + 197 | 120 + 158 | 0.96 / 2.5 GB |
| R2 attempt 1 (40-point; refused itself) | 705 | 635 | 1.05 GB |
| **R2 certificate (80-point)** | **330** | **186** | **1.0 GB** |
| **R2 paired H control** | **407** | **304** | **3.85 GB** (FF matrix at 2048 bits) |
| total this stage | **≈ 1800 CPU-s ≈ 30 CPU-min** | | |

All runs so far total ≈ 52 CPU-minutes. My §15.4 extrapolation for R2 (4–5 CPU-min, ≤ 10 with a long ladder) was right for the
successful run (5.5 CPU-min). It missed the need for 80-point quadrature.

### 16.6 For bb (if re-run is wanted)

- `python3 out/asrun_L1.15/x1_pilot.py OUT 8 out/R2_L1.15/params.json` → expect 1.4125375446227544e−43 / 7.079457843841379e−40.
- The same with out/R2_L1.15_H/params.json → refusal, plus H_quotient −0.31110012175.
- Not independently checked:
  - λ_max(P_{1.45}) ≤ 4.007546 (x1_schur_iter at M = 1600, 600 iterations; the same method bb checked at 1.3);
  - the 80-point disk remainder (the same formula as Liu A.4 with m = 80).

---

## 17. The λ_max rounding bug (bb), the fix, the re-runs, and bb's notes N1–N2

**The bug** (found by bb, relayed 2026-10-31).
- x1_schur_iter_scan.py recorded the Arb upper bound as float(sup.upper()), which rounds to NEAREST.
- The decimal strings copied into the run parameters could therefore lie BELOW the Arb upper bound of λ_max(P_{L′}).
- β = ψ²(Ω(T♯) − λ) was then overstated by that gap. That is a soundness gap regardless of the margin's size.

| L′ | Arb sup (25 digits) | string used | status |
|---|---|---|---|
| 1.2 (R0) | 2.745840688724517031391345 ± 3e−25 | 2.7458406887245173 | ≥ upper: **sound** |
| 1.3 (pilot) | 3.233970080062037667637592 ± 7e−26 | 3.233970080062038 | ≥ upper: **sound** (bb's independent dps-50 check: 3.23397008006203748) |
| 1.35 (R1; L′ = 1.3125 by monotonicity) | 3.484777134975637135912722 ± 3e−25 | 3.484777134975637 | **1.4e−16 below**: record unsound; R1 stood only on bb's independent evaluation |
| 1.45 (R2 and all its twins) | 4.007545974988204718250462 ± 3e−25 | 4.007545974988204 | **7.2e−16 below**: R2 as run is **VOID** |

**The fix.**
- scripts/x1_schur_iter.py (5de59f8f; pre-fix copy out/x1_schur_iter_pre_roundup.py) now:
  - records schur_upper_str = repr of float(sup.upper()) after two nextafter steps upward;
  - asserts arb(string) − sup.upper() > 0;
  - records sup_arb to 25 digits.
- x1_schur_iter_scan.py (6a711d41) uses that string for T_op.
- Re-scan: out/x1_schur_iter_scan_roundup.jsonl (25651fc9). Upward strings: 2.745840688724518 (1.2), 3.2339700800620386 (1.3),
  3.484777134975638 (1.35), 4.007545974988206 (1.45).

**Marked VOID or SUPERSEDED (files kept):**
- out/R2_L1.15_VOID_lam_rounding/ (the §16.2 run), out/R2_L1.15_attempt1_gl40_quaderr/ and out/R2_L1.15_H/ all carry VOID.txt.
  - The H twin's certified negativity −0.31110 comes from x1_geom, which never uses λ_max, so it is unaffected.
  - Its refusal was never a certificate.
  - The L = 1.14 F1 record is likewise harmless.
- out/R1_L17_16/ carries SUPERSEDED.txt.

**Re-runs.** Same as-run code, out/asrun_L1.15/ (x1_pilot.py 33baaad5, lib 83476f99). Only the λ_max string changed.

| run | params | result json | certificate (full class) | CPU-s / wall-s / RSS |
|---|---|---|---|---|
| **R2 fixed**, L = 1.15, λ = "4.007545974988206" | 4d605019 | **5f3a64dd** | **even ≥ 1.4125375446227544e−43, odd ≥ 7.079457843841379e−40** | 324 / 185 / 1.0 GB |
| **R1 fixed**, L = 17/16, λ = "3.484777134975638" | cc9ea99f | **971c9fb1** | **even ≥ 3.7558298909019706e−35, odd ≥ 1.41253728994755e−31** | 132 / 84 / 0.9 GB |

**Note on bb's "parity 0 None 258.2".** That line is from out/R2_L1.15_attempt1_gl40_quaderr (the 40-point attempt, §16.2), whose
quadrature radii were too wide. With the 80-point rule the even sector certifies in both the void and the fixed runs.
- The ladder bracket for the even head's λ_min: it passes at 10^{−42.85} = 1.4125e−43 and fails at 10^{−42.825} = 1.496e−43 (midpoint
  Cholesky). So **λ_min(A_even) ∈ [1.4125e−43, 1.50e−43)**: the even margin of the reduced form R, to about 6%. The lower end is
  CERTIFIED. The upper end is COMPUTED: it comes from a midpoint-Cholesky failure, which is not a rigorous upper bound (bb N-l).
- The odd head: [7.0794e−40, 7.50e−40), with the same labels.

**The matching certified upper bound at L = 1.15** (lead's request; scripts/x1_upper.py 51c9da9b → out/R2_L1.15_fixed/upper_bound.json
9d1f8f9d):
- Proposal: the even bottom vector of the zero-side class Gram (N = 128, 2000 zeros; zero-side value 2.74e−43).
- Certification: geometric side, Arb at 448 bits, δ = 1e−52 for the analytic [0, δ] piece. Q(v)/‖v‖² = **4.81176e−43 ± 8.4e−49**. After bb's R-a fix (§18): ± 8.39e−49, rounded-up string 4.811768384939995e−43.
- Cost: 766 CPU-s, 1 core (the R-a re-run: 777 CPU-s).
- **Superseded record (final-delta nit).** out/R2_L1.15_fixed/upper_bound.json (9d1f8f9d), the pre-R-a run, is SUPERSEDED by out/R2_L1.15_fixed/upper_bound_Ra.json (0fcaaffa), which is the record of the bound quoted here. The old certified upper 4.811768364894258e−43 and the new 4.811768384939995e−43 differ by 2.0e−51, slightly more than the radius R-a adds (1.53e−51, bb's figure). So the old run was apparently made under slightly different settings, and it is not a pure "same run minus the boundary term" comparison. Nothing depends on it: the bracket uses 0fcaaffa only.
- **Bracket: 1.4125e−43 ≤ λ*(1.15) ≤ 4.8118e−43** (factor 3.4). The R1 bracket at 17/16 is factor 2.0; the pilot's at 1.0 is factor 1.49.

**N1 (bb).** The F2 input verifier (§15.3) is a certified sign-change check of Hardy Z across [γ − r, γ + r]. It is **not** the Arb
winding check that §13.4 planned.
- Distinctness of the accepted zeros comes from FLINT's indexed zeros, acb.zeta_zeros(1, M): the n-th zero for each n, with disjoint
  balls.
- A sign change certifies an odd number of zeros in the bracket. Exactly one per bracket follows from FLINT's isolation together with
  the kernel count N(11 000) = 11 324.

**N2 (bb).** The certified upper bounds (7.5211e−35 at 17/16, 4.8118e−43 at 1.15, and the H witnesses) use polynomial test functions
v ∈ L²[−L, L] that are not in C_c^∞(−L, L).
- They bound λ*(L) = inf over C_c^∞ by density in the form norm. Q is a closed, lower-bounded form; see Suzuki 2606.09096, p. 2–4 and
  §3.1, p. 13–15 (CITED-READ).
- The form norm is ∫(1 + log⁺|z|)|v̂|² + O(1)‖v‖² (Suzuki (2.7) and p. 15).
- Suzuki's p. 15 argument shows that a bounded function with |v̂(z)| = O(1/|z|) is a form-norm limit of C_c^∞(−a, a) functions
  (v·η_ε, with I_ε ≪ ε log(1/ε)). He proves it for his basis e_n; it applies verbatim to a polynomial v.
- Hence Q(v_k)/‖v_k‖² → Q(v)/‖v‖² for such a sequence, and the polynomial Rayleigh quotients are valid upper bounds for the C_c^∞
  infimum.
- For H the same holds: its form differs from ζ's by the bounded operator FF.

**Review scope (lead's correction).**
- bb DID independently re-run the pilot (REVIEW_X1_PILOT c674f388, PASS): bit-identical, with bb's own mpmath Schur check at
  L′ = 1.3 = 3.23397, a sound Cholesky, and a reproduced H control.
- **Correction (bb, REVIEW_X1_S1517 427b1cdc): bb DID check L′ = 1.2, 1.35 and 1.45 independently** (REVIEW_X1_D13 §1). All four
  regenerated upward strings exceed both my Arb sups and bb's independent values.
- bb's §13 delta check PASSED (REVIEW_X1_D13 f739878a), apart from the rounding.
- My §15.5 statement "bb has not re-run x1_pilot.py" is superseded.

**Cost of this section:** R2 fixed 324, R1 fixed 132, upper bound 766, scans 12. About 1234 CPU-s ≈ 21 CPU-min. **All runs to date:
≈ 73 CPU-min.**

---

## 18. bb's REVIEW_X1_S1517 (427b1cdc, PASS): fixes applied

- **The verdict.** bb reproduced the fixed R2 certificate exactly: 66 of 68 fields identical, and the other 2 are split-dependent
  diagnostics around 1e−233. All four regenerated λ_max strings exceed both my Arb sups and bb's independent values.
- **Pre-edit copies:** out/memo_pre_S1517fix_*.md, out/x1_geom_pre_Ra.py and out/x1_upper_pre_Ra.py.

**R-a (code fix; the numbers survive).**
- x1_geom's analytic bound on the archimedean [0, δ] piece omitted the boundary term of h′. Since
  h′(x) = −g(x−L)g(−L) − ∫g(v)g′(v−x)dv, the bound needs |h′| ≤ sup|g|² + ‖g‖‖g′‖.
- scripts/x1_geom.py (a4cf94a3) now adds sup|g|² ≤ (Σ|d_j|)²/L to bnd.
- x1_upper.py (b94c9da0) now rounds certified_upper UP (two nextafter steps) and asserts it.
- **New validation, for g not vanishing at ±L** (scripts/x1_geom_validate_boundary.py 993fcdc0 → out/x1_geom_validate_boundary.out 327f8b31): g = 1 and
  g = 1 + u/L at L = 1.0 and 1.15. In all four cases the x1_geom ball contains an independent mpmath dps-50 evaluation, done with a
  whole-interval tanh-sinh quadrature and no δ split, to 20 digits (e.g. 0.10668224834371133793 at L = 1, g = 1).

**Recomputed upper bounds** (1 core each, run concurrently, under 30 minutes each):

| L | result | json | CPU-s | rounded up |
|---|---|---|---|---|
| 17/16 | 7.52103e−35 ± 4.05e−41 | out/R1_L17_16_fixed/upper_bound_Ra.json d087d68d | 657 | **λ* ≤ 7.5211e−35** (bb: 7.521031e−35) |
| 1.15 | 4.81176e−43 ± 8.39e−49 | out/R2_L1.15_fixed/upper_bound_Ra.json 0fcaaffa | 777 | **λ* ≤ 4.8118e−43** (bb: 4.8118e−43) |

- The H witnesses (−0.17051 at 1.14, −0.31110 at 1.15) were computed with the old bound at δ = 1e−15.
- The omitted term adds at most 2(Σ|d_j|)²δ/(1.9L) ≤ 2·(N²/2)‖g‖²δ/(1.9L) ≈ 2e−12‖g‖² for N = 64.
- So both stay negative by a margin of 0.17 or more. Their radii grow by at most about 2e−12. I did not re-run them.

**N-r (outward rounding of quoted bounds).** Lower bounds now round down and upper bounds round up throughout §0, §14–§17:

| quantity | quoted as |
|---|---|
| pilot | 4.2169e−30 (4.216965…) |
| pilot odd | 1.0592e−26 |
| R2 odd | 7.0794e−40 |
| R1 | 3.7558e−35 ≤ λ* ≤ 7.5211e−35 |
| R2 | 1.4125e−43 ≤ λ* ≤ 4.8118e−43 |
| R0 | 1.1220e−17 and 1.122e−14 (already rounded down) |

**N-l.** The upper end 1.50e−43 of "λ_min(A_even) ∈ [1.4125e−43, 1.50e−43)" is now labelled COMPUTED: it comes from a midpoint-Cholesky
failure (§17).

**N-f.**
- x1_zero_verify.py is **not wired into x1_pilot.py**. What is load-bearing is input integrity: FLINT's isolated, indexed zeros plus
  the kernel-checked RH to 11 000. F2(c) shows what fails without it. The text in §0 and §15.3 now says this.
- As a separate check on the inputs actually used, the verifier on R2's input set accepts **418/418** zeros below 705 and refuses
  **124/124** FF-row ordinates (scripts/x1_zero_verify.py 0f515d02 → out/F2_verify_R2inputs.json c40c7bc5).

**§17 correction.** bb DID check L′ = 1.2, 1.35 and 1.45 independently (REVIEW_X1_D13 §1). This is now corrected in §17 and in the §16
table.

**Status of the claim (bb).** "ζ is full-class positive at L = 1.15, past Liu's 17/16 and past H's crossing at 1.1295, with H certified
negative at the same L" is **supported**.
- It is banking: it consumes RH to 11 000, and H's FF rows at height 1.18 lie below that.
- "First" is relative to the literature read in §13.3: Zhu, Liu, Suzuki, Desogus and two alphaXiv searches.
- Release is the user's decision.

**Cost of this round:** 1434 CPU-s for the two upper bounds, plus about 10 CPU-s of checks. **All runs to date: about 97 CPU-min.**

conjecture1_proved = False.
