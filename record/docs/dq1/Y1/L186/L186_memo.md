# L186: costing and design of the next full-class zero-free rung beyond L = 1.75 (DQ-1 decidable item, 2026-11-02)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: lead's message (target L near 1.86, probes and pilots, cost
projection, no full run). Everything below lives in `dq1/Y1/L186/`; no file outside it was written, and no Y1 file was
edited (the scripts are copies; the one deliberate code change is in the COPY `L186/scripts/y1_kb.py`, §4).

Labels as in Y1/memo.md: PROVED, CERTIFIED (python-flint 0.6.0 Arb balls), COMPUTED (float or non-certificate Arb), MEASURED
(timings, memory), RECORD (team file, file:line + md5). Nothing FROM MEMORY is load-bearing.

---

## 0. One screen

1. **Target: L = 1.86** (ε = 0.10, L′ = 1.91). Justification in §2: KWin2's "1.86" is gate0's superseded modulated-class figure;
   the certified DH-discriminating rung is already 1.75 (Y1 §13). What 1.86 adds is (a) a DH refusal that is **robust, not deep**:
   DH's class minimum is −0.055 (even) / −0.094 (odd) at 1.86 against −2.7e-23 / −7.8e-21 at 1.75, and (b) the first rung past
   the entries of the primes 37 (L = 1.8055) and 41 (L = 1.8572) into the window.
2. **DH is refused at 1.86 by the identical pipeline, CERTIFIED** (this session): the leading 640-order DH head is
   certified indefinite, Rayleigh quotients **−0.0551037408358 (even), −0.0941606738103 (odd)**, head radii 2.7e-64, one negative
   direction per parity; DH passes the operator wall (β_DH = 1.572 > 0), so the refusal is at the head, as at 1.75 (§6).
3. **The head at 1.86 is 2.15× the 1.75 head and the cost is 8–20× the 1.75 cost.** Design (two sweeps, §3): both walls now bind
   together — T_op(1.91) = 8442 from λ_max(P_{1.91}) = 7.2031, split distance T* + D = 5867 — giving T♯ = 9854, X = 18 328,
   **N_cut = 25 456** (m = 12 728 per parity), 72 304 nodes, 832 bits. The ε ≤ 0.09 sweep lowers N_cut by only 4% (24 501).
4. **A load-bearing defect in Y1's Kaiser–Bessel tails was found and fixed in the copy (§4).** Beyond σ′x ≈ 300 the ₀F₁ evaluation
   loses ≈ 1.5σ′x bits regardless of precision: tail radii 1e-187 at x = 18 000 at 832 bits, 1e+231 at 256 bits. At 1.75 the
   arguments stayed below ≈ 8950 and the certificate is unaffected (its balls were rigorous, only wider than needed; bb's
   independent tails agree). At 1.86 the as-built kernel makes the ζ head uncertifiable (weight radii ≫ margin) and the DH twin
   uncertifiable (head radii 1e+227). Fix: evaluate the same entire function as sin(w)/w, w = 2√(−y), in the sidelobe region.
   Validated against a 120-digit mpmath reference (rel. error ≤ 2.5e-131 at 60 points), against Y1's balls where tight, and against
   Y1's 1.75 constants (ψ_top 1.0971092e-94 and tail(T♯−T) = 0.0068501709183279 reproduced). With it, every ζ weight at 1.86 has
   radius ≤ 1.5e-238.
5. [internal operating detail omitted from this copy]
6. **Full-run projection (§8)** at L = 1.86, N 25 456, 72 304 nodes, 832 bits: the serial factorization per parity needs
   checkpointing, and **memory as built is infeasible at m = 12 728 per parity**: the products must be split by block
   columns (§9). Expected floor: the even sub-head estimate over all 72 304 nodes gives **λ̂ = 2.1456e-211** (COMPUTED, §7), so
   the certificate would be ≈ 1.9e-211, 44 orders below the 1.75 rung; 832 bits leave 27 orders of headroom.
7. **Cheapest credible configuration (§9):** L = 1.86, ε 0.10, b 140, λ = 7.203100281812409, T₁ 259.27, T 8944, T♯ 9854,
   N_cut 25 456, 832/960 bits, err 1e-245, bs 512, **sub 400**, block-column product split (8 column groups × 2 parities, tables
   computed once per node and written to the group's accumulators), DH twin as run here. The fallback **L = 1.81** (N 17 034, 768 bits) is cheaper and already sits past DH's own certified crossing 1.808203 and the entry of 37.
8. No full run was started.

---

## 1. Inputs read (RECORD; md5 first 8)

| file | md5 | read |
|---|---|---|
| Y1/memo.md | d31309bd | all 948 lines: §2 chain, §4 ladder and margin law, §5.1–5.3 cost anatomy and the 1.75 probe, §6, §7, §12, §13 |
| REVIEW_Y1_L175.md, REVIEW_Y1_L175_DELTA.md | 965a9b4c, (delta) | all (T1, T2, D1, P1; bb's independent tails) |
| gates/kwin2_one_prime_decision.md | 5b18f659 | all (:26–27 the "1.86" claim; :15–35) |
| gate0/weil_ladder.md | — | :5, :10, :84, :91, :103 (the origin of 1.86: modulated class, DH L* = 1.860–1.888) |
| ww1/W1/crossings.md | dbdd71d9 | :30–60, :165–168, :230–243, :259–261 (L*_DH = 1.75 certified; own witness 1.808203; gate3 onset 1.710–1.715 COMPUTED) |
| ww1/W1/out/scan_summary.csv | — | ζ and DH class minima, N = 192/256/320, L ∈ [1.70, 1.95] |
| Y1/scripts/* (c738692e, 455375c0, 808628e6, c0be512b, 2956dc0f, 807c13a5, 3b08bd1c, 577c7d35 design_kb2, 5c9279db lib) | — | all; copied to L186/scripts |
| Y1/out/L175_full/{Z,DH}/*.json, design_kb2_m175.json, schur_*.json, run_*.sh, V1495/* | — | as-run parameters, timings, memory |
| WAVE5.md §2 | — | the checklist (R-round … R-asrun; R-ball, R-dir, R-tail, R-split) |

---

## 2. The target L, and what a rung beyond 1.75 adds

**Where KWin2's 1.86 comes from.** gates/kwin2_one_prime_decision.md:26–27 ("rungs below L of about 1.86 cannot separate ζ from
DH") quotes gate0's weil_ladder.md (:10, :84): DH first went negative at L* = 1.860–1.888 in the MODULATED class e^{−iγu}×Legendre,
and "unmodulated, it needs Legendre degree N ≈ 160". That figure is superseded (W1/crossings.md:37–40, :51): the certified
crossing is **L*_DH = 1.75** (gate3's N = 192 witnesses, re-certified by W1, −7.1718e-21 odd, −2.2132e-23 even), DH's own witness
at 1.808203 is −6.33e-6, and gate3's onset 1.710–1.715 is COMPUTED. Y1 §13 then certified ζ positive on the full class at 1.75
with DH refused by the identical pipeline. **So the DH-discriminating rung is already reached, and KWin2's "1.86" is not a
threshold for separation.**

**What a rung at L ≥ 1.81 adds (and what it does not).**
- *Robust rather than deep DH refusal.* At 1.75 DH's negativity is in the near-kernel regime (1e-21 … 1e-23, needs N ≥ 160 and
  high precision; W1 :58–60). W1's float scan (scan_summary.csv, N = 192/256/320): DH λ_min = −2.5e-7 at 1.800, −3.7e-4 … −8.8e-4
  at 1.825, **−3.5e-2 … −4.6e-2 at 1.85**, −0.16 … −0.17 at 1.875. So at 1.86 the DH side of the separation is O(1e-2): visible in
  float64 at N = 192, certifiable at 256 bits on 320 modes per parity, 20 orders of magnitude more robust than at 1.75. This
  session certifies it (§6).
- *New prime entries.* The window first sees p when 2L ≥ log p: 37 at L = 1.8055, 41 at 1.8572; L′ = 1.91 puts 43 into the comb.
  A certificate at 1.86 is the first that consumes the entries of 37 and 41 (at 1.75 the window ended at 32).
- *The margin law.* The ladder's slope (62 → 193 → 279 per unit L on [0.8, 1.75]) gets one more point at ≈ 1e-206 … 1e-212 (§7).
- *Not:* an inductive step, isolation of the Euler product (DH differs also in Γ-factor and conductor), or anything RH-facing.
  POS(1.86) would be one more finite fragment (Y1 §7, KT-WW1 v2 untouched).

**Choice.** L = 1.86: it is the figure the KWin2 record names, it lies past the entry of 41, and the DH refusal there is robust.
The cost (§8) is 8–20× the 1.75 run. If the budget is smaller, **L = 1.81** gives the robust-ish DH
refusal (DH own witness −6.3e-6 at 1.808; scan −2.5e-7 at 1.800, −3.7e-4 at 1.825) and the entry of 37 at ≈ 1/3 of the cost; it is
the recommended fallback, not the recommendation.

---

## 3. Design at 1.86 (COMPUTED; y1_design_kb2's rule, l186_design.py 8ddd3cb6)

**Operator bounds (CERTIFIED Arb Schur sup, x1_schur_iter 5de59f8f copy, M = 1600, 600 iterations; probes/schur_zeta.jsonl
85a7fd3f; strings rounded UP by two nextafter steps, R-round):**

| L′ | λ ≥ Arb sup | string used | T_op = Ω⁻¹(λ) |
|---|---|---|---|
| 1.81 (regression) | [6.405054467283567230916148 ± 3.9e-25] | 6.405054467283569 = Y1's (schur_L1.81.json) ✓ | 3800.7 |
| 1.855 | — | 6.743… (design2 lams) | 5332 |
| 1.86 | [6.784986035415274030750442 ± 5.0e-25] | 6.784986035415276 | 5557 |
| 1.895 / 1.90 / 1.905 | — | 7.0803 / 7.1218 / 7.1626 | 7467 / 7783 / 8107 |
| **1.91** | [7.203100281812407538144177 ± 1.9e-25] | **7.203100281812409** | **8442** |
| 1.92 | [7.285549231574612708459482 ± 2.3e-25] | 7.285549231574614 | 9168 |
| 1.93 | [7.374650790868042053260880 ± 2.3e-25] | 7.374650790868044 | 10 022 |
| 1.95 / 1.96 | — | 7.553780423208228 / 7.645736702470557 | 11 988 / 13 143 |

λ_max grows ≈ 8.0 per unit L′ here, so T_op ≈ 2π e^{λ} doubles every ΔL′ ≈ 0.087. This is the wall that was NOT binding at 1.75
(T_op 3801 < T* + D = 3883) and is binding at 1.86.

**Sweep 1** (ε ∈ {0.10, 0.12, 0.14}, b ∈ {110, 125, 140, 155}, β_min 0.05, margin target 1e-220 at 1.86, slack ln(1/margin) + 40;
probes/design.json 9f941774) and **sweep 2** (ε ∈ {0.07, 0.08, 0.09}; design2.json a8f14200):

| L | ε | b | L′ | T_op | T* + D | T | T♯ | X = L T♯ | N_cut |
|---|---|---|---|---|---|---|---|---|---|
| 1.81 | 0.09 | 125 | 1.855 | 5332 | 5786 | 5859 | 6725 | 12 173 | **17 033** |
| 1.81 | 0.10 | 125 | 1.86 | 5557 | 5230 | 6032 | 6831 | 12 364 | 17 293 |
| 1.86 | 0.07 | 140 | 1.895 | 7467 | 8270 | 8270 | 9476 | 17 625 | **24 501** |
| 1.86 | 0.08 | 140 | 1.90 | 7783 | 7268 | 8410 | 9493 | 17 656 | 24 543 |
| **1.86** | **0.10** | **140** | **1.91** | **8442** | **5867** | **8944** | **9853** | **18 327** | **25 455 (run as 25 456)** |
| 1.86 | 0.12 | 140 | 1.92 | 9168 | 4932 | 9586 | 10 380 | 19 306 | 26 785 |
| 1.90 | 0.10 | 155 | 1.95 | 11 988 | 6473 | 12 516 | 13 517 | 25 683 | 35 498 |

Readings: the two walls balance at ε ≈ 0.08 and the N_cut floor at 1.86 is ≈ 24 500; the ε = 0.10 design used for the pilots is
4% above it and keeps the smaller kernel argument range (T♯ + T = 18 798 against 19 700 at ε 0.07, which matters for §4). The
grid step of the tail table is ≈ 25 in t, so T♯ carries ± 25 (± 60 modes). At 1.90 the head would be 35 500 modes: 2.8× the
1.86 products.

**Parameters run in the pilots (out/Z186/params.json 20e074b4):** L 1.86, ε 0.10, kb b = 140, λ 7.203100281812409, T₁ 259.27
(= T* = 2πe^{3.72} = 259.272 rounded down; any T₁ < T is admissible in C5), T 8944, T♯ 9854, N_cut 25 456 (even, so m = 12 728
per parity; slack 546 over eX/2 = 24 910), prec 832, gl_prec 960, h = b = 64, err_target 1e-245, bs 512, sub 100.

**Precision.** Head radii must sit ≈ 20 orders below the certificate (at 1.75: 8e-192 against 1.8e-167, residual 2.5e-189). With
c(1.86) ≈ 1e-206 … 1e-212 (§7) the head radius should be ≲ 1e-232; at 1.75, 672 bits (202 digits) gave 8e-192, i.e. ≈ 10 digits
lost in the 31k-node accumulation; 832 bits (250 digits) leaves ≈ 240 − 10 = 230 digits. 768 bits is marginal if the floor is
1e-212; 832 costs 7% more in the products (unit.json) and is the design choice. For L = 1.81 (floor ≈ 1e-188) 768 bits suffice.

---

## 4. The Kaiser–Bessel tail defect (found on the DH twin; load-bearing for 1.86; not for 1.75)

**Symptom.** The DH twin at 1.86 (Y1's y1_kb 808628e6, 256 bits) came back with head radii 1.37e+227 and an uncertifiable Rayleigh
quotient; the prep's node weights had radii growing from 1e-30 at t ≈ 4250 to 2.3e+231 at t ≈ 9850 (out/DH186_oldkernel_VOID/).
**Isolation** (probes/kbtail_probe.txt 2987c082): the tail radii of K.tails(x) grow like 2^{1.5σ′x} beyond σ′x ≈ 300, at EVERY
precision (1.86 kernel: 2.2e-248 for x ≤ 12 000, 1.8e-221 at 15 000, 3.9e-187 at 18 000, 1.4e-175 at 19 000 at 832 bits; at 256
bits 1.5e-44 at 12 000 and 5.4e+119 at 19 000; the 1.75 kernel at 256 bits: 6.7e-64 at 8000, 9.6e-21 at 9500, 1.2e+49 at 12 000).
The loss slope equals the precision boost in y1_kb.f (1.5σ′|z| bits), so the ₀F₁ series cancellation at large negative argument
is about twice what the boost assumed, and the boost is consumed exactly.

**Why 1.75 is unaffected.** The largest tail argument at 1.75 is T♯ + T = 8953 (σ′x = 269), below the onset; the as-run head
radius 8.2e-192 and bb's independent sinh/sin-form tails (REVIEW_Y1_L175 §2) confirm it. Arb balls are rigorous in any case; the
defect only widens them. **Why 1.86 cannot be run without the fix:** T♯ + T = 18 798 (σ′x = 470); the ζ weights would carry radii
≈ 1e-180 against a 1e-210 floor.

**Fix (in the COPY L186/scripts/y1_kb.py 9a9e6b3c only; y1_kb.f, Y1's form kept as f_0f1).** With y = (b² − σ′²z²)/4,
₀F₁(;3/2;y) = sinh(2√y)/(2√y). For Re y < −64 the same entire function is evaluated as sin(w)/w with w = 2√(−y) (sinh(iw)/(iw) =
sin(w)/w; Re(−y) > 64 so the principal square root is analytic on the ball; no cancellation, no boost). Near y = 0 (the main-lobe
edge, |z| ≈ b/σ′ = 5600) Y1's ₀F₁ with the boost is kept. My first version of the fix dropped the factor 2 in w and was caught by
the reference check (probes/kb_overlap_detail.txt c5b9ccc7: 2.48e-3 against 1.87e-3 at z = 5700); the corrected one is
kb_overlap_detail_v2.txt 4607edc2.

**Validation of the fixed kernel.**
- 60 points z = x + iy, x ∈ {0, 100, 3000, 5500, 5610, 5700, 8000, 12 000, 18 000, 19 500}, y ∈ {0, 0.05, 0.5}, at 256 and 832
  bits: |new.mid − mpmath hyp0f1 (120 digits)|/|ref| ≤ **2.5e-131**; the new ball overlaps Y1's ₀F₁ ball at every point where the
  latter is tight.
- Tail radii flat: 2.6e-248 at 832 bits and 5.7e-75 at 256 bits for all x ≤ 20 000 (1.86 kernel); 3.2e-200 at 672 bits for the
  1.75 kernel.
- Y1's 1.75 constants reproduced at 672 bits: ψ_top = 2 tail(T − T₁) = [1.0971092e-94 ± 2.8e-102] (Y1 prep.json 1.0971092e-94),
  tail(T♯ − T) = [0.0068501709183279 ± 3.3e-18] (bb: 0.0068501709183279).
- kb_selftest (Kaiser's transform against direct Arb quadrature at t = 0, 100, 700, 2300, b = 140): all overlap.
- The ζ prep at 1.86 with the fixed kernel: max weight radius **1.52e-238** (at x = 204.6, the main-lobe region), all 72 304 nodes.

**Recommendation for Y1/bb:** port the two-line change to Y1/scripts/y1_kb.py before any run with T♯ + T ≳ 9000 (σ′x ≳ 300),
and note it under R-prec. The 1.75 certificate needs no recompute.

---

## 5. Measured unit costs (MEASURED; probes/unit.json db19b66b, bessel_big.json e823ed4b, pilot_*.json)

[internal operating detail omitted from this copy]

**(b) Bessel tables, y1_bessel.table (c0be512b), exact-midpoint upward recurrence, prec 832 (800 in bessel_big):**

| x | N | P used (bits) |
|---|---|---|
| 8367 (Y1's top node) | 11 911 | 12 075 |
| 9500 / 10 500 / 11 500 / 12 500 | 13 451 … 17 529 | 13 425 … 17 001 |
| 14 500 / 16 000 / 17 800 | 20 253 / 22 292 / 24 738 | 19 362 / 21 151 / 23 296 |
| **18 328 (1.86 top node)** | **25 456** | **23 975** |
| x/2, x/4 of the above | same N | 7177 … 12 741 / 4675 … 5913 |

All radii are below 2^{-(prec+32)} at the first precision (no retry triggered up to P ≈ 24 000). (The `max_rad` fields of
unit.json/bessel_big.json are my probe's own input-ball radii — one node was built before ctx.prec was raised — not the
tables'; the diagnostic in the session showed every recurrence radius below float's subnormal range.)

[internal operating detail omitted from this copy]

---

## 6. The DH twin at 1.86 (CERTIFIED refusal; out/DH186/)

Identical design parameters (L 1.86, ε 0.10, b 140, T₁ 259.27, T 8944, T♯ 9854, N_cut 25 456), DH's own data (Ω_DH, W1's Arb b(n),
no pole), λ^DH = 7.28391855926601 (Arb Schur sup of P^{|b|}_{1.91}: [7.283918559266008408620644 ± 4.8e-26],
schur_dh_L1.91.json 1c156d31, 31 terms), prec 256, err 1e-60, n_sub 640 (320 modes per parity), fixed kernel.

- **Operator wall (dh_wall.json 36c2b488):** signed DH λ_max ≥ 4.43873089423 (certified Rayleigh, M = 800); Ω_DH(9854) = 8.967
  against λ^DH = 7.284 (for ζ: Ω_ζ(9854) = 7.358 against λ = 7.203, β = 0.061); **β_DH = 1.572 > 0**, A_|b| = 24.37 ≥ λ^DH (D1
  assert passes). So DH passes step C4 at 1.86 as at 1.75; the refusal must come from the head.
- **Prep (prep.json 922bf316):** 159 panels, 35 360 nodes, quad err 3.3e-67, η 7.3e-147, ‖C_AD‖ 1.14e-236, DD 3.9e-483.
- **Products:** head radii **2.7e-64** (against 1e+227 with Y1's kernel).
- **Refusal (y1_refuse 2956dc0f; refuse_par0.json 419d597d, refuse_par1.json 8fd070fc):** certified Rayleigh quotients
  **−0.0551037408358065 ± 1.1e-17 (even)** and **−0.0941606738102740 ± 4.2e-17 (odd)**; approximate λ_min −0.0551037408358 /
  −0.0941606738103; exactly one negative approximate eigenvalue per parity. By interlacing no verified-Cholesky
  certificate exists for DH at these parameters.
- Reading: W1's float class minima at 1.85 / 1.875 are −3.5e-2 … −4.6e-2 / −0.16 … −0.17 (N 192–320); our R̃^DH values on 320
  modes per parity lie between them and below, as R̃ ≤ Q requires. As in Y1 §13, this is a statement about the pipeline; DH's own
  negativity at 1.86 is W1's (certified from 1.75 on, Y1 §6.1, since Q_L does not depend on L beyond supp g).

So the DH half of a 1.86 rung is already in hand; the whole cost of the rung is the ζ half.

---

## 7. Expected floor at 1.86 (COMPUTED)

Zhu's ln-law shape (Y1 §4 "margin law"), −log₁₀λ* ≈ 2π²N(T*)/(ln N(T*) ln 10) with T* = 2πe^{2L}, against the certified ladder:

| L | 0.8 | 1.0 | 17/16 | 1.15 | 1.2 | 1.3 | 1.4 | 1.495 | 1.75 |
|---|---|---|---|---|---|---|---|---|---|
| Zhu | −24.5 | −33.6 | −37.9 | −45.2 | −50.1 | −61.8 | −76.5 | −93.7 | −162.0 |
| certified | −16.97 | −29.40 | −34.46 | −42.85 | −48.41 | −61.38 | −77.23 | −95.53 | −166.74 |
| diff | +7.5 | +4.2 | +3.4 | +2.3 | +1.7 | +0.4 | −0.8 | −1.8 | −4.7 |

The offset drifts by ≈ −1 per 0.1 L. Zhu at 1.81 / 1.86 / 1.90 = −184.3 / −205.1 / −223.4; with the drift, **c(1.81) ≈ 1e-189,
c(1.86) ≈ 1e-210 (range 1e-206 … 1e-212), c(1.90) ≈ 1e-229**. The Zhu slope at 1.86 is 439 per unit L. The design margin
1e-220 is 8–14 orders conservative, which the slack (546) and ‖C_AD‖ = 9.8e-237 absorb; η = 7.5e-240, DD = 3.3e-483, quadrature
4.9e-251 are all ≥ 25 orders below the expected floor (R-tail, R-split satisfied by the prep's own asserts: A = 21.61 ≥ λ, β > 0).

**Sub-head estimate (COMPUTED, inverse iteration on the leading 2048-order even sub-block of R̃ over all 72 304 nodes, the
y1_bchol est of Y1 §13.3):** **λ̂_even(1.86) = 2.14555450342e-211** (out/Z186sub/est_par0.json 21a158db; inverse iteration 2.4999e-211 → 2.1456e-211, stable to 12 digits over 6 steps; the 1024 × 1024 even sub-head has radius 1.45e-238, i.e. 27 orders of headroom at 832 bits). This lands inside the Zhu-with-drift window 1e-206 … 1e-212 and fixes the expected certificate at **c(1.86) ≈ 0.9 × 2.1e-211 ≈ 1.9e-211** (f = 0.9 as at 1.75), 44 orders below the 1.75 rung (1.8266e-167), slope 400 per unit L on [1.75, 1.86]. (At 1.75 the same estimate, 2.0296e-167, was 11% above the
certificate; the minimiser lives at t ≲ T* = 259, i.e. Legendre orders ≲ 660, inside the 2048-order block.)

---

[internal operating detail omitted from this copy]

---

## 9. Recommended configuration (cheapest credible)

- **L = 1.86, ε 0.10, b 140, λ 7.203100281812409, T₁ 259.27, T 8944, T♯ 9854, N_cut 25 456, prec 832 / gl 960, err 1e-245,
  bs 512** (out/Z186/params.json; the prep.pkl 079b1fb9 is already computed with the fixed kernel and can be reused as is).
- **sub = 400** (inner dimension of the block products; cuts the dominant term ≈ 2.5–3×).
- **Block-column split of the products** (the one structural change): each worker owns a contiguous range of block columns J and
  accumulates only the pairs (I ≤ J) in its range (the groups should be balanced by pair count, not by column count). Tables
  are computed ONCE per node per worker; to avoid recomputing them per group, the workable form is one process per (parity, node-chunk) computes the tables for
  its sub-chunk and multiplies into ALL column groups, writing each group's partial accumulator to disk at the end of the chunk,
  so the accumulator in memory is one group at a time. Main assembly then sums the partials per group (as stage_assemble does now, per part). This keeps y1_fz3's
  mathematics byte-identical (the same (I, J) block sums in a different order; Arb addition is associative up to ball
  rounding, so the result is a valid enclosure either way) and changes only the bookkeeping.
- **Cholesky:** as y1_bchol, with a per-block-row checkpoint in `factor` and residual rows split 4 ways (the row ranges tile; the
  assert is already there).
- **DH twin:** as run here (out/DH186/); already certified.
- [internal operating detail omitted from this copy]
- **Fallback L = 1.81** (ε 0.09, b 125, L′ 1.855, λ 6.743…, T♯ 6725, N_cut 17 034, 768 bits): a smaller head (N_cut 17 034 against 25 456).

---

## 10. Risks

1. **The kernel defect (§4) is in Y1's shipped y1_kb.** Any Y1-pipeline run with σ′(T♯ + T) ≳ 300 without the fix produces
   uncertifiable heads (the DH twin here, out/DH186_oldkernel_VOID) or widened ζ balls. The fix must be reviewed (bb) before a
   full run; it is two lines plus the identity ₀F₁(;3/2;y) = sinh(2√y)/(2√y).
2. **Memory as built is infeasible** at m = 12 728 per parity. The block-column split (§9) is new code on the products stage and
   needs its own validation at a small L (byte-identical head against the as-built path at 1.15 or 1.495, as Y1 did in §13.2).
3. **The factorization** at m = 12 728 is serial and needs checkpointing.
4. **The products anchor** is 2.4× worse per entry than Y1's 1.75 as-run rate; whether the shape penalty persists at sub = 400
   is not measured. A 10-node pilot at sub = 400 and m = 12 728 with the split code would pin it (not run).
5. **Bessel precision** at x = 18 328 is P ≈ 24 000 bits with no retry; the ball growth prediction held at every probed x ≤
   18 328 (zero retries), but the tables should be computed once per node, not per parity.
6. **The floor** could be below 1e-212 if the Zhu-law drift accelerates; then 832 bits leave < 20 orders of headroom and the
   run should use 896 bits (+14% products). The sub-head λ̂ (§7) settles this before any products are run.
7. **Scope.** A 1.86 rung is one more finite fragment; it does not change the status of any RH-facing claim, and the lead's
   "roughly an order of magnitude more" (Y1 §13.4) is confirmed at the low end (8×) only with the structural changes above.

---

## 11. Soundness checklist (WAVE5 §2) for what was CERTIFIED here (the DH refusal) and the design constants

| item | how it is met |
|---|---|
| R-round | λ^DH string 7.28391855926601 rounded up by two nextafter steps and asserted above the Arb sup (y1_schur_dh); λ(1.91) likewise (x1_schur_iter, assert); T₁ rounded DOWN (any T₁ < T is admissible), T and T♯ to integers with β recomputed rigorously by prep (β = 0.0612 ζ, 1.572 DH) |
| R-box / R-ball | unchanged from Y1 (rectangle bounds, pole asserts); the new sin(w)/w branch is entered only for Re y < −64, certain on the ball, so the principal sqrt is analytic (no cut crossing) |
| R-cover | the grid-based tail design has ± 25 in t; the prep recomputes every constant rigorously, the design only sizes the head |
| R-dir | `assert A >= lam` (D1) holds: ζ 21.61 ≥ 7.20, DH 24.37 ≥ 7.28 |
| R-tail | ε_C and DD by per-component ratio-test remainders (bb T1/T2 code, c738692e): ζ 9.8e-237 / 3.3e-483, DH 1.1e-236 / 3.9e-483 |
| R-split | x₁ = L T₁ a panel breakpoint, high/low by panel midpoint (unchanged); ψ formula unchanged; the kernel branch is a different evaluation of the same entire function, checked against an independent reference at both sides of the switch (z = 5500, 5610, 5700) |
| R-prec | the defect of §4 found, fixed, validated; the Bessel retry loop never triggered; `max_rad` artefact in my probes explained (§5b) |
| R-asrun | code in L186/scripts (md5s §12); every output directory has params.json, logs, DONE files; VOID directories carry VOID.txt |
| R-label | the DH refusal is CERTIFIED (pipeline statement); the floor estimate, the design and the projection are COMPUTED; timings MEASURED |
| [internal operating detail omitted from this copy] |

---

## 12. Files, md5s (first 8)

**Scripts (L186/scripts/):** y1_kb.py **9a9e6b3c** (fixed copy; Y1's is 808628e6), y1_fz3.py c738692e, y1_bchol.py 455375c0,
y1_bessel.py c0be512b, y1_refuse.py 2956dc0f, y1_schur_dh.py 807c13a5, y1_dh_wall.py 3b08bd1c, x1copy/x1_schur_iter.py
5de59f8f (all = Y1's); new: l186_design.py 8ddd3cb6, l186_unit.py d8b3c4f9, l186_pilot.py 627c4279, l186_bessel_big.py 35787646,
l186_project.py 3c8804a0 (superseded by probes/projection.txt), l186_schur.sh 14cfc5b7, l186_run_prep.sh 1b1b5e89,
l186_run_dh.sh d03304fc, l186_run_stage3.sh a2de3406, l186_run_pilot2.sh 78297867.

**Probes (L186/probes/):** schur_zeta.jsonl 85a7fd3f, design.json 9f941774, design2.json a8f14200, unit.json db19b66b,
bessel_big.json e823ed4b, kbtail_probe.txt 2987c082, kb_overlap_detail.txt c5b9ccc7 (the wrong first fix, kept),
kb_overlap_detail_v2.txt 4607edc2, pilot_m3182_K100.json b38ea3ed, pilot_m3182_K200.json 17164685, pilot_m3182_sub100.json
e5fcc239, pilot_m6364_sub100.json 46ee421c, pilot_m6364_sub200.json f409c0f0, projection.txt 6322ee1c.

**ζ prep (out/Z186/):** params.json 20e074b4, prep.json 42736bdf, prep.pkl 079b1fb9 (72 304 nodes, reusable). Sub-head:
out/Z186sub/ prod_par0.json d15d33ef (m = 1024, 72 304 nodes, head radius 1.45e-238), est_par0.json 21a158db,
head_par0.pkl 0312ca42. VOID: out/Z186_oldkernel_VOID/ (killed).

**DH twin (out/DH186/):** params.json 5641dc9f, prep.json 922bf316, refuse_par0.json 419d597d, refuse_par1.json 8fd070fc,
dh_wall.json 36c2b488, schur_dh_L1.91.json 1c156d31, prod_par0.json 52bb67b8, prod_par1.json f550d997. VOID:
out/DH186_oldkernel_VOID/ (head radii 1e+227).

[internal operating detail omitted from this copy]

conjecture1_proved = False.

## Review (bb REVIEW_L186.md 29def0ed, 2026-11-03)
- **(a) A PRECISION defect, not a soundness one.** y1_kb.f calls Arb's rigorous acb.hypgeom_0f1, and the boost is only
  working precision. An undersized boost WIDENS balls; it cannot give a false certificate (the 1.86 DH twin failed rather
  than certified falsely).
  - **1.75 is UNAFFECTED** (ε = 0.12, σ′ = 0.03, max argument 8953, σ′x = 268.6 < ~300; head radius 8.2e-192 against the
    floor 1.8e-167), so REVIEW_Y1_L175 CONFIRMED stands.
  - **The fix is correct:** ₀F₁(;3/2;y) = sinh(2√y)/(2√y) is even in √y, so sin(w)/w applies on Re y < −64 via Arb's certain
    comparison, with the ₀F₁ fallback otherwise.
  - TODO before any run with T♯ + T ≳ 9000: port the fix to Y1, and add an R-prec guard (prep asserts that the max
    tail/weight radius ≤ target).
  - Rewording: "the boost under-covers cancellation" replaces "regardless of precision".
- **(b) DH refused at 1.86, CERTIFIED and robust:** Rayleigh −0.0551037408358065 ± 1.1e-17 (even) and
  −0.0941606738102740 ± 4.2e-17 (odd); head radius 2.7e-64; β_DH 1.572 > 0.
- **(c) Design ✓.** λ(1.91) is Arb-certified and rounded up; T_op now binds; the 2e-211 floor is COMPUTED.
- **(d) Projection plausible.** As-built memory is infeasible at m = 12 728, so the full run
  needs the block-column split and Cholesky checkpointing. The 1.81 fallback is offered alongside.
