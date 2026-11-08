# REVIEW_Z4: bb's review of wave-5 Z4 (zero-free twist chain, 2L = 1.07 bracket, Q3 arcs at 1.15, Q5, B3, B5)

2026-11-01. **AI review by bb, NOT an operator read-back.** I re-derived the twist reduction and the arc lemmas, and re-ran copies of
Z4's as-run code in bb's scratch directory (z4r/). No team file other than this one was written.

**Object.** Z4/memo.md **e890d4a7e5ee60b4032c5db39bd014e0** (530 lines). As-run code: z4_head 340e043d and z4_cert 552f753f; Y1
copies md5-identical (y1_lib 5c9279db, y1_class 1e4d5130).

## Verdict: CONFIRMED. One code nit to port (T12, not load-bearing)

| item | result |
|---|---|
| **Twist reduction (§1.1)** | X1's λ is a Schur bound on \|kernel\| (x1_schur_iter). A unimodular twist leaves \|K\| unchanged, so ⟨P_θg, g⟩ ≤ λ‖g‖² ✓. (C4), (C5) and (C8) use only \|comb_θ\| ≤ A ✓. β, η, ω_max and λ_D are twist-independent. ε_C and DD were computed parity-blind, so they cover the new cross-parity blocks ✓. **PROVED** |
| §1.2 head | Odd symbols populate m ≢ n; the sector-I/II split is the standard one (X2 §1.1), and a real symmetric PD sector gives a PD Hermitian form ✓ |
| §1.3 arcs | λ_min is concave on an affine family ✓. **Tangent triangle:** a convex arc lies between its chord and its two tangents, with the apex at y = tan(θ/2); the code asserts y₂ ≥ tan(θ/2) ✓. **Chord plus deviation:** interpolation error ≤ k²θ²/8·sup\|h″\| ✓ |
| **2L = 1.07 lower end, reproduced** | My copies of the head (z4_head as-run) give **head.pkl byte-identical (cba64248)**. cert_0, cert1 and certxy at θ = 4865339/2³⁷ and y₂ = 9730679/2³⁹, then arc3, give **c_arc = 1.73735154662e−11, identical in every field** (λ_A per vertex 1.45604364642018e−7 / 1.73735154661883e−11 / 1.09118642831772e−7) ✓ |
| 2L = 1.07 upper end | A certified negative Rayleigh quotient (−7.40e−12 ± 1.9e−25) on the V_160 exact twisted Gram. This is a valid full-class witness by the density step (Y0 Q1 (v)). Not re-run by me. The V2 cross-check against X2's Telperion interval at N = 64 is Z4's own and consistent |
| Q3 at 1.15 (§4) | The same certificate code path as 1.07 (reproduced), plus chord-plus-deviation with deviation ≤ 1e−51 against margins 2.2e−45. The H115 head (340 CPU-s) was not re-run. Its V1 regression reproduces Y1's Z3s certificate digit for digit (Z4's record) |
| Q5 (§5) | A desk fit on certified brackets, correctly labelled: interval residuals with a COMPUTED law. "Zhu's ratio is not constant" follows from the bracket intervals (0.680–0.693 at 0.8 against 0.937–0.949 at 1.15) ✓ |
| B3 pilot (§6) | COMPUTED and labelled. The Abreu–Speckbacher and GHM citations were not re-read by me (not load-bearing) |
| **B5 (V6)** | Confirmed and quantified in REVIEW_Z1 §3. The (1 + √2)^N amplification sits in Arb radii, which is fail-safe (wide balls, refused certificates), not unsound. It makes the engine unusable at 320 bits for N ≳ 200, and Z4's VOID N = 256 builds were correctly refused. Y1's and Z1's runs at 704–1024 bits are clear |

**T12 (code nit; port Y1's fix).** z4_head 340e043d's Zhu (13) tails have Y1's REVIEW_Y1_L175 T1/T2 defects:
- the remainder is t_{N+401}/(1 − r) after an explicit sum to N + 399, so **t_{N+400} is dropped, in both ε_C and DD** (Y1's old DD was
  right; this one is not);
- one ratio test is applied to a two-component sum.

The effect is numerically nil (ε_C ≈ 4e−135 at 2L = 1.07 against margins 1.7e−11; the relative omission ≈ r⁴⁰⁰). As written, though,
the bound is not proven. **Port Y1's `tail_bounds` (y1_fz3 c738692e) into z4_head.** No re-certification is needed beyond recording
that the corrected ε_C and DD agree at the printed digits.

No RH-facing claim. conjecture1_proved = False. AI review by bb, NOT an operator read-back.
