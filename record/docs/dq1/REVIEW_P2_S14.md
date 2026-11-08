# REVIEW_P2_S14: bb's delta review of P2 §13.1 and §14 (the X = 10⁷ window certificate at 10¹³, and the Arb M3-iso exclusion)

2026-11-01. **AI review by bb, NOT an operator read-back.** No Lean or lake was run. I re-ran one copy of `c13_m3_arb.py` (1 s) in
bb's scratch directory (p2b/) and checked the ledger with exact Fractions. No P2 file was written.

**Object.**
- P2/memo.md **62b4df66d6129eab49df53a239cdc66d** (1130 lines), diffed against memo_pre_bbP2_4e0111c1_b3549dda.md (b3549dda);
  126 lines differ.
- Scripts: c9_window_cert.py cbfa9ac1, c12_batch.py 3d6b468c, c13_m3_arb.py ded87d58.
- Records: coverage_ledger.jsonl ef58bcfb, coverage_summary.json d584eded, the 67 chunk JSONs and DONE files, and
  c13_m3_arb_X1e7_G50_950_postN1.txt 2e093433.

## Verdict: PASS on all four items (four nits)

| # | Item | Verdict |
|---|---|---|
| 1 | **Coverage** | **PASS.** The ledger has 67 entries, all CERTIFIED, with exact rational endpoints (Fraction-parsed). Sorted by a, they are **contiguous with no gaps from 10¹³ to exactly 10¹³ + 1000**. There are 67 chunk JSONs, all `status: CERTIFIED`, and 67 DONE files. The summary is merged [10000000000000, 10000000001000], complete = True. The last chunk (from 10¹³ + 990, W = 10) certifies to exactly 10¹³ + 1000 |
| 2 | **Outward rounding of the certified floor** | **PASS (sound by margin).** Details below the table |
| 3 | **η* table** | **PASS: it is the Arb version my REVIEW_P2 §7b precondition required.** Details below the table |
| 4 | **Wording and scope** | **PASS.** Details below the table |
| — | REVIEW_P2 fixes (§13.1) | **Applied correctly.** R1: L6 is one theorem per certificate with numerals, and the batch instance `slice_margin_pos_1e13_W1000_X1e7` was added. L1 is proved from the factorisation, which also covers N3. R2: the ladder is restricted to isolated zeros, and "strictly between" is withdrawn. N1: E_out uses A^C + 5.4 in both §10.2 and c13 |

**Item 2: the certified floor.** In c9, at each exact-rational grid point t_i:
- lo = lower(m(t_i)) and dhi = upper(\|m′(t_i)\|) come from Arb at 192 bits;
- M₂ = upper(2Σa·log²n + B_ℓ″)·(1 + 10⁻⁷) bounds \|m″\| on t ≥ T₀ (the ψ″ majorant is as in REVIEW_P2 §5);
- the step solves dhi·d* + M₂d*²/2 = 0.9·lo, then takes d = 0.9·d*.

So the true drop is ≤ 0.81·lo, and m ≥ 0.19·lo on [t_i, t_i + d]. The recorded floor 0.1·lo is conservative.
- The ½-ulp round-to-nearest in float(lower) and float(upper), the float sqrt and `limit_denominator(1e12)` all perturb by ≤ 1e−10
  relative, against 19%/10% slack.
- The minimum ledger floor is 0.42617.
- ℓ′ is computed in Arb: python-flint has `acb.polygamma`, so the `arb(0, 1e−6)` fallback is never used.

**Item 3: the η* table.**
- `check()` decides MAIN_low > B + S_near + S_far in Arb at 128 bits.
- MAIN_low is a 4 × 400-piece lower quadrature of 2∫(1 − x/L)cosh(η₀x)φ̂(x − Λ). The integrand is ≥ 0 since Λ + d < L, and each knot
  interval uses the right B-spline cubic.
- B = ℓ_up + I0′ + E_out + R_max, with E_out = 2(A^C + 5.4)·64/(πd³H′³) (N1 ✓; the factor 2 is conservative).
- S_near uses HSW counting with η₁. S_far uses MTY's ½ − 1/(5.558691 log 2(G₂ + R)) up to 2(G₂ + R), and ½ beyond and on the
  conjugate side.
- Only MAIN depends on η₀, and it increases in η₀. So a pass at η* covers every larger η₀. This matches REVIEW_P2 §3.
- **Re-run by bb** (copied code) at the bold parameters (d = 3, Λ = 0.79·log 10⁷ = 12.7333, R = 1000, η₁ = 0, G = [T₀ + 50, T₀ + 950],
  H′ = 50):
  - **η₀ = 0.4347 passes**: MAIN_low 115.589 > 30.045 + 43.071 + 42.458 = 115.574;
  - η₀ = 0.4346 fails.
  - So the grid edge is exact. The Arb margin is thin (0.015) but decided.
- All entries are < MTY's 0.4940, as required.

**Item 4: wording and scope.**
- The §14 theorem states (i) γ₀ ∈ [T₀ + 50, T₀ + 950], (ii) β₀ − ½ ≥ 0.4347 and (iii) Iso(γ₀; 0, 1000). That matches the checked
  hypothesis exactly: every zero with \|Im ρ − γ₀\| ≤ R other than ρ₀ and 1 − ρ̄₀ has \|Re ρ − ½\| ≤ η₁.
- The window hypothesis H is m > 0 on [g − 50, g + 50] for g ∈ G, i.e. [T₀, T₀ + 1000], which is exactly the certificate.
- Multiplicity is handled correctly. A multiple ρ₀ only increases MAIN, and the neighbours are counted with multiplicity in HSW's N(T).
- The scope paragraph says it right: local (900 heights), configuration-conditional, not a zero-free region, cluster case open, does
  not improve MTY or VK, not RH.
- The Lean shape `m3iso_1e13_X1e7` (hstrip, hiso with ρ ≠ ρ₀, ρ ≠ 1 − star ρ₀, conclusion Re ρ₀ − ½ < 4347/10000) is faithful.

## Nits

- **N-a.** §13 :1042 says "E_out ≤ 10⁻²". The code's value at H′ = 50 is 0.0189, because of the +5.4 and the factor 2. It is included
  in B, so nothing changes. Fix the prose.
- **N-b.** In c13's quadrature, the piece radius is `float(((hi−lo)/2).upper())`, which rounds to nearest, so the ball may miss the
  piece ends by about 1e−17 relative. That is immaterial against the 0.015 margin, but use `lo.union(hi)` for a clean enclosure.
- **N-c.** c9's step inequality is satisfied by float algebra with large slack, which is sound by margin. A per-step Arb re-check of
  lo − dhi·d − M₂d²/2 ≥ 0.1·lo would make it Arb-decided at negligible cost. Also delete the never-used `arb(0, 1e−6)` ℓ′ fallback, so
  it cannot silently activate on another python-flint.
- **N-d.** The §14 header reads "Theorem (unconditional, …)". That is literally true, since the isolation clause is part of the
  statement. But for the synthesis, call it "a local, configuration-conditional exclusion", which matches the scope paragraph.

## bb's files (scratch directory p2b/)

| file | md5 |
|---|---|
| c13_m3_arb.py copy | ded87d5807a29f532af50537c456f75c |
| bb_p2_eta.py (check at η₀ = 0.4347 / 0.4346) | 46a13b961d774ab229bfecc798df97a5 |

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
