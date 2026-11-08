# L186: costing and design of the next full-class zero-free rung beyond L = 1.75 (DQ-1 decidable item, 2026-11-02)

AI work, same session, NOT reviewed by bb, NOT an operator read-back. conjecture1_proved = False, which is a status, not a
prediction. **Nothing here is progress on RH.** Brief: lead's message (target L near 1.86, probes and pilots ≤ 2 CPU-h, cost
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
2. **DH is refused at 1.86 by the identical pipeline, CERTIFIED** (this session, 250 CPU-s): the leading 640-order DH head is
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
5. **Measured unit costs (§5)** at 832 bits: Bessel table 0.11 s/node at x = 8367 (Y1's top) → **0.54 s/node at x = 18 328**
   (P = 23 975 bits), mean over the 1.86 node set 0.28 s; products **39.5 ns per upper-triangle entry per node at sub = 100**
   (the pipeline's 512×100×512 block shape; 11.5 ns for a 1200×600 shape, so `sub` ≥ 400 is the main lever); blocked Cholesky
   at 832 bits: 22 s factor + 17 s residual at m = 1536 (m³ law, 1.33× the 672-bit cost); **memory 545 B per stored head entry**
   (11.0 GB RSS at m = 6364, the same density as the 1.75 run).
6. **Full-run projection (§8)** at L = 1.86, N 25 456, 72 304 nodes, 832 bits: **as built 150 CPU-h** (products 128, tables 11,
   Cholesky 9), **58–64 CPU-h with sub ≥ 400 and shared tables**; wall at 8 workers 20 h as built / **9.3 h optimised**, of
   which 2.3 h is the serial factorization per parity (needs checkpointing to meet the 30-min job rule). **Memory as built is
   infeasible: 63 GB main + 45 GB per worker**; the products must be split by block columns (§9), after which 4 workers fit in
   ≈ 30 GB. Disk ≈ 70 GB (121 GB free). Expected floor: the even sub-head estimate over all 72 304 nodes gives **λ̂ = 2.1456e-211** (COMPUTED, §7), so
   the certificate would be ≈ 1.9e-211, 44 orders below the 1.75 rung; 832 bits leave 27 orders of headroom.
7. **Cheapest credible configuration (§9):** L = 1.86, ε 0.10, b 140, λ = 7.203100281812409, T₁ 259.27, T 8944, T♯ 9854,
   N_cut 25 456, 832/960 bits, err 1e-245, bs 512, **sub 400**, block-column product split (8 column groups × 2 parities, tables
   computed once per node and written to the group's accumulators), DH twin as run here. ≈ 60 CPU-h, ≈ 9–10 h wall at 8
   workers, ≈ 30 GB. The fallback **L = 1.81** (N 17 034, 768 bits) costs ≈ 17–19 CPU-h optimised / 45 as built, 28 + 20 GB as
   built, and already sits past DH's own certified crossing 1.808203 and the entry of 37.
8. Pilot cost this session: ≈ 1.6 CPU-h (§12), under the 2 CPU-h cap. No full run was started.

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
The cost (§8) is 8–20× the 1.75 run. If the budget is a few tens of CPU-h rather than ≈ 60, **L = 1.81** gives the robust-ish DH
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

**(a) Arb matrix products, ns per multiply-add** (random full-precision entries, 1 thread):

| prec | 1200×600×1200 | 512×100×512 (the pipeline's block shape at sub = 100) |
|---|---|---|
| 672 | 9.38 | 24.5 |
| 768 | 10.7 | 29.1 |
| **832** | **11.5** | **32.9** |
| 896 | 13.1 | 35.4 |
| 960 | 14.0 | 39.6 |

Y1's probe175 (9.9 ns at 704 bits, 1200×600) is reproduced; the pipeline's own shape is 2.6–2.9× slower per entry, so `sub` (the
inner dimension) is the lever: ≈ 1/2.9 of the products cost is recoverable by sub ≥ 400 (table memory 400 × 25 456 × ≈ 140 B ≈
1.4 GB per worker, acceptable).

**(b) Bessel tables, y1_bessel.table (c0be512b), exact-midpoint upward recurrence, prec 832 (800 in bessel_big):**

| x | N | P used (bits) | s/node |
|---|---|---|---|
| 8367 (Y1's top node) | 11 911 | 12 075 | 0.113 |
| 9500 / 10 500 / 11 500 / 12 500 | 13 451 … 17 529 | 13 425 … 17 001 | 0.14 / 0.16 / 0.21 / 0.24 |
| 14 500 / 16 000 / 17 800 | 20 253 / 22 292 / 24 738 | 19 362 / 21 151 / 23 296 | 0.26 / 0.41 / 0.51 |
| **18 328 (1.86 top node)** | **25 456** | **23 975** | **0.538** (pilot, 100 nodes) |
| x/2, x/4 of the above | same N | 7177 … 12 741 / 4675 … 5913 | 0.04–0.14 / 0.02–0.03 |

Time ∝ N·P; all radii below 2^{-(prec+32)} at the first precision (no retry triggered up to P ≈ 24 000). Mean over the 1.86 node
set (P predicted per node from the growth sum, calibrated on the top node): **0.283 s/node**. (The `max_rad` fields of
unit.json/bessel_big.json are my probe's own input-ball radii — one node was built before ctx.prec was raised — not the
tables'; the diagnostic in the session showed every recurrence radius below float's subnormal range.) Truncated tables: 0.0175 s
at 6364 orders, 0.0043 s at 2048 orders (x = 18 328).

**(c) Products in the pipeline (w_prod of y1_fz3 c738692e, prec 832, bs 512, sub 100; l186_pilot.py 627c4279; second anchor: the sub-head run, 1857 CPU-s for 72 304 nodes at m = 1024, bs 256 = 0.0257 s/node, of which ≈ 0.0045 s table and ≈ 0.004 s python, i.e. ≈ 33 ns per entry):** differenced
over K = 100 and K = 200 top-x nodes at n_sub = 6364 (m = 3182): marginal 0.218 s/node, of which 0.0175 s is the 6364-order
table, so **0.200 s/node = 39.5 ns per upper-triangle entry** (m²/2 entries), q = 100, including the per-chunk accumulator adds
and the python entry building. Anchor check: Y1's as-run 1.75 products (20 275 CPU-s, 2 parities × 31 184 nodes, m = 5905,
672 bits) give 0.325 s/node/parity ≈ 0.04 (table) + 5905²/2 × 16.3 ns. The 1.86 figure is 2.4× that per entry: 1.22× from the
precision and the rest from the block shape at the larger m (more block pairs per node). The K = 12 pilots
(pilot_m3182_sub100 etc.) are dominated by per-call fixed costs (serialisation, 6 s per call at m = 3182) and are not used.

**(d) Blocked verified Cholesky (y1_bchol 455375c0) at 832 bits, synthetic SPD:** m = 1024: factor 9.7 s + residual 6.9 s;
m = 1536: 22.0 s + 17.2 s (m³ law: ratio 2.27 against 3.375 expected, the small-m regime); chol_floor m = 600: 7.14 s against
probe175's 6.0 s at 704 bits (× 1.19 for 832/704 = 1.18 bits: cost ∝ prec^{1.0–1.35}). Projection uses Y1's as-run large-m
anchor (m = 5905, 672 bits: factor 615 s, residuals 2 × 280 s, est 80 s) scaled by (m/5905)³ (832/672)^{1.35}.

**(e) Memory:** pilot RSS 3.1 GB at m = 3182 and **11.0 GB at m = 6364**: ≈ 545 B per stored upper-triangle entry (the Arb
accumulators plus their serialised copy at return), the same density as the 1.75 run (9.1–9.3 GB per worker at m = 5905 →
530 B). Scaling m²: **45.5 GB per worker and 63 GB main at m = 12 728.**

**(f) Prep (y1_fz3 prep, fixed kernel): 724 CPU-s**, 261 MB (Gauss rules at 960 bits 460 s, the first time; cached since; weights
265 s). DH prep at 256 bits: 66 s.

---

## 6. The DH twin at 1.86 (CERTIFIED refusal; out/DH186/)

Identical design parameters (L 1.86, ε 0.10, b 140, T₁ 259.27, T 8944, T♯ 9854, N_cut 25 456), DH's own data (Ω_DH, W1's Arb b(n),
no pole), λ^DH = 7.28391855926601 (Arb Schur sup of P^{|b|}_{1.91}: [7.283918559266008408620644 ± 4.8e-26],
schur_dh_L1.91.json 1c156d31, 31 terms), prec 256, err 1e-60, n_sub 640 (320 modes per parity), fixed kernel.

- **Operator wall (dh_wall.json 36c2b488):** signed DH λ_max ≥ 4.43873089423 (certified Rayleigh, M = 800); Ω_DH(9854) = 8.967
  against λ^DH = 7.284 (for ζ: Ω_ζ(9854) = 7.358 against λ = 7.203, β = 0.061); **β_DH = 1.572 > 0**, A_|b| = 24.37 ≥ λ^DH (D1
  assert passes). So DH passes step C4 at 1.86 as at 1.75; the refusal must come from the head.
- **Prep (prep.json 922bf316):** 159 panels, 35 360 nodes, quad err 3.3e-67, η 7.3e-147, ‖C_AD‖ 1.14e-236, DD 3.9e-483; 66 CPU-s.
- **Products:** 2 × 67 CPU-s, head radii **2.7e-64** (against 1e+227 with Y1's kernel).
- **Refusal (y1_refuse 2956dc0f; refuse_par0.json 419d597d, refuse_par1.json 8fd070fc):** certified Rayleigh quotients
  **−0.0551037408358065 ± 1.1e-17 (even)** and **−0.0941606738102740 ± 4.2e-17 (odd)**; approximate λ_min −0.0551037408358 /
  −0.0941606738103; exactly one negative approximate eigenvalue per parity; 23 s each. By interlacing no verified-Cholesky
  certificate exists for DH at these parameters.
- Reading: W1's float class minima at 1.85 / 1.875 are −3.5e-2 … −4.6e-2 / −0.16 … −0.17 (N 192–320); our R̃^DH values on 320
  modes per parity lie between them and below, as R̃ ≤ Q requires. As in Y1 §13, this is a statement about the pipeline; DH's own
  negativity at 1.86 is W1's (certified from 1.75 on, Y1 §6.1, since Q_L does not depend on L beyond supp g).

So the DH half of a 1.86 rung is already in hand at 250 CPU-s; the whole cost of the rung is the ζ half.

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

## 8. Full-run projection (COMPUTED from §5; probes/projection.txt 6322ee1c)

Model per parity: products = nodes × (m²/2) × ns; tables = nodes × 0.283 s (× 2 if built per parity, as now); Cholesky =
(m/5905)³ (832/672)^{1.35} × 1270 s; assembly = (m/5905)² × 103 s; plus prep 724 s and the DH twin 300 s.

| configuration | N_cut | m | nodes | products | tables (per pass) | Cholesky | **total CPU-h** | wall, 8 workers | memory as built (main / worker) | disk |
|---|---|---|---|---|---|---|---|---|---|---|
| **1.86 as built** (sub 100, tables per parity) | 25 456 | 12 728 | 72 304 | 128.5 h | 11.4 h | 9.4 h | **150 h** | 20 h | 63 / 45.5 GB | 72 GB |
| 1.86, sub ≥ 400, tables once | 25 456 | 12 728 | 72 304 | 42.3 h | 5.7 h | 9.4 h | **58 h** | 9.3 h | (restructured §9: ≈ 30 GB) | 72 GB |
| 1.86, sweep-2 floor (ε 0.08), optimised | 24 544 | 12 272 | 69 713 | 37.9 h | 5.1 h | 8.4 h | **52 h** | 8.3 h | ≈ 28 GB | 67 GB |
| 1.81 as built (768 bits) | 17 034 | 8517 | 48 382 | 38.5 h | 3.4 h | 2.5 h | **45 h** | 6.1 h | 28 / 20 GB | 32 GB |
| 1.81 optimised | 17 034 | 8517 | 48 382 | 12.7 h | 1.7 h | 2.5 h | **17–19 h** | 2.9 h | ≈ 14 GB | 32 GB |
| 1.75 as run (Y1 §13, for scale) | 11 810 | 5905 | 31 184 | 5.6 h | (incl.) | 0.7 h | **7.5 h** | ≈ 2 h | 13.6 / 9.8 GB | 14 GB |

Wall at 8 workers = (products + tables)/8 + the serial factorization per parity (2.3 h at m = 12 728, both parities in parallel)
+ residual jobs /4 + prep. **The factorization exceeds the 30-min job rule** at m ≥ 8500 and needs a checkpoint per block row
(the factor loop in y1_bchol is block-sequential, so this is a pickle of L's finished block rows every ≈ 25 min; an engineering
change, not a mathematical one). Uncertainty: the products anchor (39.5 ns) is measured on the 200 most expensive nodes at
m = 3182; the sub ≥ 400 rate (13 ns) is the measured 1200×600 shape plus overhead and is NOT measured in the pipeline (a 10-node
pilot at sub = 400 would pin it; not run, budget). The Bessel mean is from the growth-sum prediction calibrated at the top node
(±20%). The Cholesky scaling is the m³ law from Y1's own m = 5905 run (±30%).

---

## 9. Recommended configuration (cheapest credible)

- **L = 1.86, ε 0.10, b 140, λ 7.203100281812409, T₁ 259.27, T 8944, T♯ 9854, N_cut 25 456, prec 832 / gl 960, err 1e-245,
  bs 512** (out/Z186/params.json; the prep.pkl 079b1fb9 is already computed with the fixed kernel and can be reused as is).
- **sub = 400** (inner dimension of the block products; cuts the dominant term ≈ 2.5–3×).
- **Block-column split of the products** (the one structural change): each worker owns a contiguous range of block columns J and
  accumulates only the pairs (I ≤ J) in its range; with 8 column groups × 2 parities the per-worker accumulator is ≈ 45.5/8 ≈
  6 GB (the groups should be balanced by pair count, not by column count). Tables are computed ONCE per node per worker; to
  avoid recomputing them per group, either (i) write each node's table to a shared memory-mapped file consumed by all groups
  (25 456 × 140 B ≈ 3.6 MB per node, ≈ 260 GB for all nodes: too big; so stream in sub-chunks), or (ii) accept one table pass
  per group (8 × 5.7 h = 46 CPU-h: no). The workable form is (iii): one process per (parity, node-chunk) computes the tables for
  its sub-chunk and multiplies into ALL column groups, writing each group's partial accumulator to disk at the end of the chunk
  (disk 2 × 9.3 GB per group pass, sequential), so the accumulator in memory is one group at a time: ≈ 6 GB per worker,
  tables 1.4 GB. Main assembly then sums the partials per group (as stage_assemble does now, per part). This keeps y1_fz3's
  mathematics byte-identical (the same (I, J) block sums in a different order; Arb addition is associative up to ball
  rounding, so the result is a valid enclosure either way) and changes only the bookkeeping.
- **Cholesky:** as y1_bchol, with a per-block-row checkpoint in `factor` and residual rows split 4 ways (the row ranges tile; the
  assert is already there).
- **DH twin:** as run here (out/DH186/), ≈ 250 CPU-s; already certified.
- Expected: ≈ 55–65 CPU-h, ≈ 9–10 h wall at 8 workers, ≈ 30 GB peak (4 × 6 + main 6 while merging), ≈ 70 GB disk.
- **Fallback L = 1.81** (ε 0.09, b 125, L′ 1.855, λ 6.743…, T♯ 6725, N_cut 17 034, 768 bits): ≈ 17–19 CPU-h optimised, 45 as
  built; fits 2 workers as built (28 + 2 × 20 GB) when REC-1's run leaves ≈ 60 GB free.

---

## 10. Risks

1. **The kernel defect (§4) is in Y1's shipped y1_kb.** Any Y1-pipeline run with σ′(T♯ + T) ≳ 300 without the fix produces
   uncertifiable heads (the DH twin here, out/DH186_oldkernel_VOID) or widened ζ balls. The fix must be reviewed (bb) before a
   full run; it is two lines plus the identity ₀F₁(;3/2;y) = sinh(2√y)/(2√y).
2. **Memory as built is infeasible** (63 + 45 GB per worker). The block-column split (§9) is new code on the products stage and
   needs its own validation at a small L (byte-identical head against the as-built path at 1.15 or 1.495, as Y1 did in §13.2).
3. **The 30-min job rule** is broken by the factorization (2.3 h serial at m = 12 728) unless checkpointed.
4. **The products anchor** is 2.4× worse per entry than Y1's 1.75 as-run rate; if the true full-m rate at sub = 400 is nearer
   Y1's 16 ns the cost falls to ≈ 50 CPU-h, if the shape penalty persists it stays ≈ 130. A 10-node pilot at sub = 400 and m =
   12 728 with the split code would pin it (not run: memory and budget).
5. **Bessel precision** at x = 18 328 is P ≈ 24 000 bits with no retry; the ball growth prediction held at every probed x ≤
   18 328 (zero retries), but the tables are 11 CPU-h as built and should be computed once per node, not per parity.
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
| process | live-copy checks (`ps -axo pid,command \| grep`) before every launch; ≤ 4 processes; every job < 30 min (longest: prep 12 min, sub-head workers ≈ 20 min); BLAS pinned; peak RSS 11.0 GB in one pilot (K = 12 at m = 6364, 55 s; the others ≤ 3.3 GB) |

---

## 12. Files, md5s (first 8), CPU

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
out/Z186sub/ prod_par0.json d15d33ef (m = 1024, 72 304 nodes, head radius 1.45e-238, 1857 CPU-s), est_par0.json 21a158db,
head_par0.pkl 0312ca42. VOID: out/Z186_oldkernel_VOID/ (killed at 16.5 min).

**DH twin (out/DH186/):** params.json 5641dc9f, prep.json 922bf316, refuse_par0.json 419d597d, refuse_par1.json 8fd070fc,
dh_wall.json 36c2b488, schur_dh_L1.91.json 1c156d31, prod_par0.json 52bb67b8, prod_par1.json f550d997. VOID:
out/DH186_oldkernel_VOID/ (head radii 1e+227).

**CPU (MEASURED, user seconds from /usr/bin/time -l and the scripts' own timers):** Schur bounds 39 + 19 (DH); design sweeps 332 +
315; unit probe 144; Bessel probe 2; kernel probes ≈ 30; ζ prep 722 (+ ≈ 990 for the VOID old-kernel prep, killed); DH chain
≈ 250 (+ 360 VOID); pilots 19 + 53 + 53 + 82 + 158; sub-head even parity 1847 (2 workers) + est 14.
Sub-head as measured: products 1847 user-s (931 s wall, 2 workers, 765 MB), est 14 s. **Total ≈ 5 500 CPU-s ≈ 1.5 CPU-h** (cap 2). Peak RSS 11.0 GB (one 55-s pilot); every other process ≤ 3.3 GB.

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
- **(d) Projection plausible:** 150 CPU-h as built, 55–65 CPU-h optimised. As-built memory is infeasible, so the full run
  needs the block-column split and Cholesky checkpointing. The 1.81 fallback (~17–19 CPU-h) is offered alongside. The user
  decides.
