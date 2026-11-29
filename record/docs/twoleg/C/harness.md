# TWOLEG / C (tl-harness): a phase harness for two-leg pairings, and two designs (2026-10-13)

**Summary (6 lines)**
1. `harness.py` takes a candidate pairing on graph classes and returns, for every world, the Gram matrix's inertia, its λ_min (or its primitive λ_max), the sign verdict, a twist-sensitivity index, the twist ORDER and the guards G1–G5. The Q worlds are ζ, 16 random unimodular prime-phase twists with Γ_R and the poles fixed, L(χ₄), L(χ₅), DH, arch-only and ζ plus an off-line quadruple. The FF worlds are the 20 gate-6 curves, FK1–FK4, DH1–DH3 and point-level twists. The evaluator agrees with 2000 zeros plus the Riemann-von Mangoldt tail to 2e-5 to 2e-4. COMPUTED.
2. Calibration came out as expected. The Weil form fails G1 (it is inserted) and passes G2–G5. The FF C×C Hodge index passes on 20/20 curves; FK1, FK2, FK4 and DH1–DH3 fail it, FK3 passes it, and 25/25 point twists fail it. The gate-9 control W fails G2, G3 and G5, with TSI exactly 0. COMPUTED.
3. **New finding.** The Weil sign over Q and the C×C Hodge sign over F_q are both FIRST-ORDER sensitive to the prime or point phases: the margin is proportional to ε with log-log slope 1.00–1.05. The true object sits exactly on the boundary of the cone, so its sign is saturated. The FF sign therefore constrains the phases of the point counts, dually to the moduli of the Frobenius eigenvalues. COMPUTED; the interpretation is CONJECTURED.
4. **Design (i), the partial-scaling Lefschetz square.**
   - T2 is DERIVED: the local Lefschetz terms plus the end constant ψ(¼) − log π reproduce the archimedean term to 1e-15. The design passes G2–G5.
   - Its primitive Gram is exactly −Weil (residual 1e-14), so its sign IS RH (the RR-□ collapse).
   - The second leg is inert. The pairing depends only on b/a, and the Künneth trace is a tensor square.
   - It meets the letter of gate 0's GO criterion while being Connes's 1999 reformulation. **That criterion must also require T3 to be derived.**
5. **Design (ii), the Bohr square.** The pairing is a de Branges kernel of the two Kronecker legs, coupled by the archimedean phase. It is non-translation-invariant and twist-sensitive, but its sign is FALSE for ζ. It fails in 85% of regime windows, and in every window torus-wide once N ≥ 3. It ranks ζ BELOW its twists, χ₄, χ₅ and DH, smoothing does not help, and arch-only always passes (so G4 fails). An open "dominance" sign cannot be saturated, so this design is dead. COMPUTED.
6. **Sharpened obstruction.** A T3 mechanism must give a SATURATED inequality with first-order phase sensitivity, exact to the end constant. Lowering c_∞ by 1.2e-13 kills ζ at L = 1; raising it by 2.5 hides every twist. Neither design supplies this, and no GO from C. conjecture1_proved = False.

Labels: PROVED (argument here), COMPUTED (script and output named), CITED, CONJECTURED, UNVERIFIED. AI work, not reviewed.
Files (all under `twoleg/C/`):
- `harness.py`, `calibrate.py` → `out/calibrate.txt`, `out/calibration.json`;
- `design_i_partial_scaling.py` → `out/design_i.{txt,json}`;
- `design_ii_lib.py` and `design_ii_bohr_square.py` → `out/design_ii.{txt,json}`;
- `design_ii_nscan.py` and `design_ii_smoothed.py` → `out/design_ii_{nscan,smoothed}.{txt,json}`;
- `gate10_calib.py` → `out/gate10_calib.{txt,json}` (gate-10 calibration and the Hecke-graph test);
- exploration scripts in `explore/`.

[internal operating detail omitted from this copy]

---

## 1. The harness (`harness.py`)

**Worlds.**
- **Q worlds** are explicit-formula data: the archimedean factor Γ_R(s + a) with conductor q, a pole flag, and the −L′/L coefficients c(n).
  - The archimedean term is evaluated in u-space as (log(q/π) − γ)f(0) + ∫₀^{2L}[2f(0) − e^{(2−2b)t}(f(t)+f(−t))]/(e^{2t}−1)dt − log(1−e^{−4L})f(0), with b = (½ + a)/2. This is the ψ integral representation with u = 2t; PROVED, a one-line substitution.
  - Check A1 compares it with the r-space integral (1/2π)∫h Re ψ(b + ir/2) for a Gaussian: |diff| = 8e-13 at b = ¼ and 3e-13 at b = ¾. COMPUTED.
- **Twists** are z_p → e^{iθ_p}z_p, completely multiplicative, with θ_p = ε·U(−π, π). Γ_R and the poles are kept, exactly as in LY-1's twist test.
- **DH** has q = 5 and a = 1. Its c(n) come from a Dirichlet-inverse sieve: Σc(n)/n² matches −L′/L(2) from mpmath to 1.5e-8, and c(6) = 1.936 ≠ 0, so the coefficients are not supported on prime powers. COMPUTED.
- **Zero-side world.** "ζ + quadruple" adds 2(|C₊|² − |S₊|²)-type terms for 1/2 ± d ± it₀ (the horizon.md "add" scenario).
- **FF worlds** come read-only via `gate6/ffdict/dictlib.py`.
  - **Point-level twist.** Each closed point v of degree d (P_d from N_k by Möbius) gets e^{iθ_v}, so N_n^θ = Σ_{d|n} d Σ_{deg v = d} e^{i(n/d)θ_v}. The pole data q^n + 1 and the fibre degrees are fixed. This is the exact F_q analogue of LY-1's twist; ε = 0 reproduces N_n exactly.

**Families.**
- The Q family is g_k = e^{−iγu}P_k(u/L) on [−L, L] (Legendre).
  - Correlations use the exact Chebyshev representation of `weil_u.py`, generalised to complex prime weights and general Γ_R.
  - ĝ uses the exact spherical-Bessel formula 2L i^k j_k((z−γ)L). This fixes a quadrature error in weil_u's `ell` for large |z| or γ: with the default nodes, the pole term at γ = 30 was off by 33%.
- The FF family is [f₁, f₂] + Γ_n for |n| ≤ 4, with transposes, and the intersection numbers of gate 6 (`dictlib.ns_gram`), made Hermitian for complex twisted N.

**Closure (A2, COMPUTED).** The table shows ‖explicit − zero side‖/‖explicit‖.

| family (L, K, γ) | 2000 zeros | + RvM tail |
|---|---|---|
| (0.5, 16, 0) | 4.0e-2 | 1.8e-4 |
| (1, 20, 14.13) | 5.9e-3 | 2.3e-5 |
| (2, 30, 85.7) | 3.7e-3 | 4.3e-5 |

**Outputs and guard definitions** (G-numbering as in gate9/BRIEF.md).
- **Sign rules.** `psd` uses the generalised eigenvalues against the L² Gram, with relative tolerance 1e-8. `hodge` uses h = f₁ + f₂ and requires (h·h)M − (Mh)(Mh)^H to be NSD, i.e. at most one positive direction. With h² > 0 this is equivalent to NSD on {f₁, f₂}^⊥ (PROVED, Cauchy-Schwarz plus (f₁ − f₂)² < 0).
- **Multi-family.** `run_multi` ANDs the verdict over test families: "the sign holds on every family".
- **TSI** is the median over twists of ‖M_θ − M_0‖_F/‖M_0‖_F, each twist compared with its own untwisted world. The flip rate is the fraction of twists whose verdict differs from that world's.
- **Twist order** is the log-log slope of the median sign margin against ε ∈ {1e-4, ..., 1e-1}:
  - slope 1 means first-order phase sensitivity;
  - slope 2 means only the main term (pole) is perturbed;
  - TSI = 0 means twist-invariant.
- **G1** reads the declared provenance flag ('inserted' / 'derived' / 'derived(FE local data)' / 'control'). It also reports a Weil-shadow residual: if the Gram on the primitive span equals −Weil, then T2 is derived but the sign IS Weil positivity, the RR-□ collapse (`RRSquare.collapse`, kernel-checked on main, CITED from the plan).
- **G2.** FF: all curves pass and FK1, FK2, FK4 fail (FK3, which is on the circle, is reported separately). Q: every off-line-quadruple world fails.
- **G3.** The DH world fails, or the construction is undefined for DH.
- **G4.** Arch-only is indefinite while ζ passes.
- **G5.** ζ passes, the flip rate is > 0 and TSI > 0.

## 2. Calibration (`calibrate.py`, `out/calibrate.txt`; all COMPUTED)

**(a) The Weil form, provenance INSERTED.** Families: (L, K, γ) = (1, 24, 14.13) and (2, 36, 85.7).

| world | inertia (+, 0, −) | λ_min/λ_max | sign |
|---|---|---|---|
| ζ | (20, 4, 0) | 3.4e-14 | holds |
| L(χ₄), L(χ₅) | (24, 0, 0) | 5e-7, 1e-6 | holds |
| DH (fails on the γ = 85.7 family; its zero is 0.8085 + 85.6993i) | (35, 0, 1) on fam. 2 | −6.8e-2 | fails |
| arch-only | (21, 0, 3) | −0.37 | fails (band) |
| 16 twists | (18–20, 0, 4–6) | median −0.56 | 16/16 fail |
| ζ + quad (14.13, 0.3) / (85.7, 0.3) | | −1.7e-2 / −6.0e-3 | fail |

- Guards: **G1 FAIL** (inserted). G2, G3, G4 and G5 PASS (TSI 0.65, 100% flips).
- On the prime-free window L = 0.3 (2L < log 2) the form is EXACTLY twist-invariant (TSI = 0). G5 is invisible there: twist sensitivity starts with the first prime in the window. This is the G4 band seen from the twist side.
- DH needs L ≥ 2 at γ = 85.7 to be detected (`explore/x3_dh_detect.py`): λ_min = −0.068 at L = 2 and −0.22 at L = 3, positive for L ≤ 1.5.

**(b) FF C×C Hodge index on span{f₁, f₂, Γ_n, |n| ≤ 4}, provenance DERIVED.**
- **All 20 curves pass.**
  - The inertia is (1, ·, r) with the primitive λ_max ≤ 2e-16, i.e. exactly 0: the cone boundary, a kernel of dimension window − r.
  - This agrees with gate 6's exact Sylvester computation (g6_ff_dictionary.md §1). It is a cross-check, not an independent session.
- FK1, FK2, FK4: fail. DH1–DH3: fail. **FK3 (on the circle, N₁ = −1) passes** (known; effectivity is invisible).
- Point twists: 25/25 fail (5 curves × {3 at ε = 1, 2 at ε = 0.01}). Guards: G1–G3 and G5 PASS; G4 N/A.
- The inserted FF Weil Toeplitz T[a, b] = c_{b−a} gets the same G2/G3/G5 verdicts and G1 FAIL.

**(c) The gate-9 control W** (Γ_t = (1 − e^{t/2})f₁ + e^{t/2}Δ + (e^t − e^{t/2})f₂).
- It passes the Hodge test on every world: curves, fakes, DH and twists alike. Its Gram depends on the world only through g.
- FF: **G2 FAIL, G3 FAIL, G5 FAIL (TSI 0)**.
- The Q transcription (formal Δ² = 2 − 2g) also gives G4 FAIL: its arch-only form is positive.
- W is rejected exactly as gate 9 said.

**(d) Twist ORDER (the new calibration result).**

| sign | margins at ε = 1e-4, 1e-3, 1e-2, 1e-1 | slope |
|---|---|---|
| Q Weil, L = 1, γ = 14.13 | 6.4e-5, 6.9e-4, 7.3e-3, 7.4e-2 | 1.02 |
| FF Hodge, G2_F5 | 3.3e-8, 3.3e-7, 3.2e-6, 3.4e-5 | 1.00 |
| FF Hodge, E5_ord / G2_F3 / G3_F2 | | 0.90 / 1.03 / 1.05 |

- Both signs break at FIRST order in the phases. The main term (the pole) moves only at order ε² (E cos θ = 1 − O(ε²)), so this is not a pole-bookkeeping artefact.
- The reason is that the true object sits ON the boundary of the cone:
  - FF: the primitive form has a kernel of dimension window − r (Tate: finite rank of NS; Cayley-Hamilton relations among the Γ_n).
  - Q: ζ's Weil Gram has 4–6 eigenvalues at 1e-14 relative (the super-exponential floor of horizon.md).
  - A generic Hermitian perturbation of a PSD matrix with a kernel has a negative direction at first order.
- **Reconciliation with gate 9 ("every sign controls the modulus").** The Hodge index constrains the MODULI of the Frobenius eigenvalues (zeros: G2, FK3 passes on the circle). Read through N_n = q^n + 1 − Σα^n, the same inequality constrains the PHASES of the point counts (primes: G5), at first order. Gate 9's "modulus" is the local return map √p × rotation at one prime. The global C×C sign is a joint phase constraint on all points. COMPUTED as stated; the duality reading is CONJECTURED, and the landscape memo should confirm it.

## 3. Design (i): the partial-scaling Lefschetz square (`design_i_partial_scaling.py`)

**Construction.**
- X = A_Q/Q^×, with partial scalings (λ, 1) and (1, μ) on X × X. The diagonal R₊ preserves Δ and restricts to the scaling flow (T1, literally).
- Graph classes: Γ_{(a,b)} = (a, b)·Δ. Fibres: f₁ = {x₀} × X and f₂ = X × {x₀}.
- **Pairing (derived).** Γ·Γ′ is the fixed-point count of Γ′ᵀ ∘ Γ, i.e. of scaling by the relative ratio, smeared:
  N(f) = Σ_p Lef_p(f) + ½Lef_∞^{FP}(f) − c_∞ f(0), where
  - Lef_p(f) = Σ_k log p·p^{−k/2}(f(k log p) + f(−k log p)), the periodic orbits of length log p;
  - Lef_∞^{FP}(f) = FP∫_{R^×}|u|^{½}f(log|u|)/|1−u| d*u = ∫₀^∞ 2e^{3t/2}(f(t)+f(−t)−2f(0))/(e^{2t}−1)dt;
  - c_∞ = ψ(¼) − log π = −5.3721834 regularises the diagonal (the end constant).
- The local terms are Connes's semilocal trace formula (CITED: Selecta Math. 5 (1999); statement only, from memory). The end constant is OWNED BY GATE 10 and is only checked here.
- Γ·f₁ = ∫g e^{−x/2} and Γ·f₂ = ∫g e^{x/2}: the unitary degrees, as in F_q where Γ̃_n·f₁ = q^{−n/2} and Γ̃_n·f₂ = q^{n/2}. For pole-free worlds (χ₄, χ₅) the fibres carry no degree.

**Results.**
1. **Local identity.** ½Lef_∞^{FP} − c_∞ f(0) = −(arch side), to 1.7e-15, 2.1e-15 and 7.2e-15 on three families, with c_∞ from mpmath. So T4's archimedean end constant appears exactly as the regularisation of the self-intersection Δ·Δ. COMPUTED; the identity ψ(¼) + γ = ∫₀^∞ 2(1 − e^{3t/2})/(e^{2t}−1)dt is PROVED from ψ's integral representation.
2. **Primitive = −Weil.**
   - Let D = Γ − (Γ·f₂)f₁ − (Γ·f₁)f₂. Then D·D′ = N − Poles = −W. PROVED.
   - Numerically the residual is ≤ 8.4e-15 on ζ and twists.
   - So Hodge on this span ⇔ W ⪰ 0 on it. This is the RR-□ collapse (`RRSquare.collapse`, #711/#712, CITED from the plan).
3. **Harness verdicts** (the two families above):
   - **ζ holds; χ₄ and χ₅ hold; 16/16 twists fail; both off-line worlds fail; arch-only fails** (inertia (4, 0, 22)).
   - **DH: UNDEFINED.** No local factors means no Lefschetz decomposition. "Formal DH", with the coefficients plugged in, fails.
   - Guards: G1 PASS(T2), with Weil shadow 8e-15. G2, G3, G4 and G5 PASS (TSI 0.60, 100% flips, twist order slope 1.05).
4. **End-constant knife edge.** Shifting c_∞ → c_∞ + δ moves the primitive Gram by −δ·(L² Gram).

   | family | ζ survives only for δ ≥ | every twist hidden for δ ≥ | DH hidden for δ ≥ | arch-only band hidden for δ ≥ |
   |---|---|---|---|---|
   | L = 1, γ = 14.13 | −1.2e-13 | 2.47 | (DH not detected) | 1.32 |
   | L = 2, γ = 85.7 | −3.1e-11 | 3.01 | 0.69 | (no band at γ = 85.7) |

   The sign is a knife edge. Gate 10's end term must be EXACTLY ψ(¼) − log π: a defect below about 1e-13 already breaks ζ at L = 1. A positive slack of O(1) erases the twist, DH and band information. This is a precise requirement handed to gate 10, not computed by C.
5. **The second leg is inert.**
   - (a) **Labels (a, b) ∈ (Q₊^×)².** Gaussian bumps at (log a, log b), pushed forward along (x, y) ↦ y − x.
     - Same-ratio labels {(1,2), (2,4), (3,6)} and {(2,1), (4,2)} give identical Gram rows (difference 0.0). The 14 × 14 Gram has rank 11 = 2 + #distinct ratios.
     - So the diagonal of (R₊)² acts trivially. Graph classes see only the relative scaling b/a. PROVED: (λ, λ) fixes Δ, and the pairing is a conjugation-invariant fixed-point count. COMPUTED as a check.
     - On the label classes, Hodge holds for ζ and fails for the twists and for arch-only.
   - (b) **Künneth.** The trace of the partial scalings (λ, μ) on X × X is Tr U(λ)·Tr U(μ), because the fixed points of a product map are the product of the fixed-point sets (PROVED). The Gram on product classes is therefore kron(N, N), with inertia (p² + n², 2pn) (COMPUTED: ζ (50, 14), twist (40, 24)). Moreover ζ and arch-only give the SAME Künneth inertia, so the partial-Frobenius trace alone does not even separate ζ from arch-only.
   - (c) **Do the archimedean and prime parts factor or couple across legs?**
     - On graph classes they ADD (a sum over places), each a function of the ratio only.
     - On product classes they form a TENSOR product. The cross terms A⊗P exist but are rank-structured, and their signature is determined by one leg.
     - **There is no genuine cross-leg coupling.** That would need a kernel on (log λ, log μ) that is neither of difference type F(x − y) nor of product type F(x)G(y). PROVED for this design.

**Verdict on design (i).**
- T1 holds, but degenerately: only b/a enters, and the second leg enters only through the fibre degrees, exactly as in F_q.
- T2 is DERIVED: it is the Lefschetz fixed-point count, with T4 matching at ∞ and at p.
- G2–G5 pass. **T3 is absent.** The Hodge index on this span IS Weil positivity, i.e. RH (RR-□ collapse).
- Over F_q the same table is supplemented by Riemann-Roch on C×C plus the ampleness of f₁ + f₂ (g6_ff_dictionary §2). Nothing in X × X supplies h⁰ or effectivity.
- **This design is Connes's 1999 programme written as a C×C intersection table. It meets the letter of gate 0's GO clause** ("T1 and T2 derived and passes G5 without inserting the Weil form"). That shows the clause is too weak: **I recommend that gate 0 also require T3 (the sign) to be derived, not equivalent to RH by construction.** Not progress. conjecture1_proved = False.

## 4. Design (ii): the Bohr-torus square, with the archimedean phase coupling the legs (`design_ii_*.py`)

**Construction.**
- Leg 1 is T^{π(N)}, carrying the Kronecker segment ℓ(t) = (p^{−it}). Leg 2 carries the contragredient segment (the A_N(1−s) leg, with the conjugate twist).
- The archimedean phase χ(½+it) = e^{−2iθ(t)} (Γ_R and conductor only) couples them through LY-1's GM split: Z_N = e^{−iθ}·2 Re E, with E(t) = e^{iθ(t)}A_N(½+it). Leg 1 gives E and leg 2 gives E^# = Ē.
- Graph classes are positions t_k in one regime window (12 points at half the mean zero spacing, N = ⌊√(T/2π)⌋).
- **Pairing (derived from the two legs, FE as local data, no Weil form):** the de Branges kernel K(t, t′) = Im(Ē(t)E(t′))/(π(t′ − t)), with diagonal |E|²φ′/π, where φ′ = θ′ + d arg A_N/dt is the archimedean speed plus the Kronecker speed.
- K depends on the RELATIVE archimedean position t′ − t. That is not a function on T^∞ × T^∞, so this is the non-translation-invariant ingredient LY-1 asked for.
- Sign: K is PSD on every window. That is necessary for (E, E^#) to be a Hermite-Biehler pair, and for HB E the kernel is reproducing, hence PSD (CITED: de Branges's theory, from memory).
- Check: −Im(log χ)/2 equals mpmath's siegeltheta to 10 digits, and θ′ equals ½log(t/2π) to 1e-6 at t ≥ 1000 (COMPUTED).

**Results** (400 windows, T ∈ [1e4, 2e4], N = 39–56; `out/design_ii.txt`, COMPUTED).

| world | windows where K is not PSD | of which φ′ < 0 at a point |
|---|---|---|
| **ζ** | **85.5%** | 64.5% |
| 12 unimodular twists | 82.8–90.2% | 62–70% |
| 4 real ±1 twists | 84.8–88.5% | 65–71% |
| L(χ₄), L(χ₅) | 73.5%, 74.0% | 47.5%, 51.0% |
| DH | **62.2%** | 33.2% |
| arch-only (A = 1) | **0%** | 0% |

Further findings (all COMPUTED):
- **ζ's failures are generic, not close-pair artefacts.**
  - The first 12 failing ζ windows have a minimum zero gap / mean spacing of 0.25–0.61. Random control windows have a median of 0.48 (10th percentile 0.19).
  - At LY-1's Lehmer pair 7005.06/7005.10 (N = 33) the sign fails too: φ′ = −3.10 at t = 7005.00.
- **Twist sensitivity.** On identical windows, ζ and a twist disagree in 18–33% of windows (median 27%). TSI > 0, but because ζ itself fails, G5 FAILS by definition (the base does not pass).
- **N-scan** (`design_ii_nscan.py`, 200 windows).

  | N | ζ fails | twists (median) | DH | χ₄ |
  |---|---|---|---|---|
  | 1, 2 | 0% | 0% | 0% | 0% |
  | 3 | 45.5% | 40.5% | 0% | 0% |
  | 8 | 68.0% | 60.0% | 28.0% | 35.5% |
  | 39 (regime) | 90.0% | 84.2% | 58.5% | 65.0% |

  - For N ≤ 2 the sign holds torus-wide: the sup of the Kronecker speed is 1.67 < θ′ = 3.69, so it is twist-invariant (G5 fails).
  - For N ≥ 3 the sampled torus sup of the speed is 40–190 ≫ θ′: A_N vanishes on the torus (LY-1).
  - **At every N, ζ fails at least as often as its twists, and more often than DH and χ₄.**
- **Smoothed legs** (`design_ii_smoothed.py`; Cesàro or Gaussian weights, N = ¼ to 2 × regime). Same ordering everywhere. Example, Cesàro at ¼ × regime: ζ 12.7%, twists 8.0%, DH 4.7%, χ₄ and χ₅ 0%. Smoothing does not rescue the sign.
- **Arch-only** (A = 1, K = sin(θ(t′) − θ(t))/(π(t′ − t))): PSD on all windows, with λ_min ≥ −2.6e-12. The archimedean-only structure is positive, so there is no band and **G4 FAILS**.
- **FF version (G2)** (Cohn: A, the first half of P, has no zero in |T| ≤ q^{−1/2}).
  - It holds for only **17/20 true curves**: it fails G3_F2, G4_F3 and G2_F7_rep. It fails FK1, FK2, FK4, DH1 and DH2, and also FK3.
  - **DH3, which is off the circle, passes.**
  - So the sign is not a theorem for true curves, and G2 fails on DH3. This is consistent with LY-1's s6 (passes about 75% of RH-satisfying polynomials).

**Verdict on design (ii).**
- T1 is weak: the Kronecker flows on each leg are the Bohr compactification of the imaginary direction, not partial scalings.
- T2 is derived, with the FE as local data and G1 PASS on insertion.
- **T3 FAILS FOR ζ.** The sign is false in most windows at every N ≥ 3, and false torus-wide for N ≥ 3.
- G5 FAILS: the base fails, and the ranking is anti-ζ. G3 FAILS: DH does better than ζ. G4 FAILS: arch-only is always positive.
- In FF the same sign fails 3/20 true curves and passes the off-circle DH3, so even there it is not a theorem and G2 fails.
- The obstruction is structural. The de Branges/HB sign is an OPEN dominance condition ("the archimedean phase outruns the Kronecker leg"), satisfied with margin by arch-only. ζ, whose coefficients are coherent because of its pole, has the fastest Kronecker leg. An open condition cannot be saturated, but §2(d) shows that the true sign is saturated with first-order phase sensitivity. CONJECTURED as a general principle; COMPUTED for these instances.

## 5. What C hands to gate 0 (and to A, B)

- **For gate 0: no GO from C.**
  - Design (i) satisfies the plan's literal GO clause, but only as a known RH-equivalent reformulation: T3 is missing, and the sign collapses to Weil positivity.
  - Design (ii) has a sign that is false for ζ.
  - Proposed amendment: GO requires T3 derived, i.e. a sign NOT equivalent to RH by the collapse. The harness's Weil-shadow check flags the collapse automatically.
- **Sharpened obstruction (COMPUTED + CONJECTURED).** A two-leg T3 must deliver an inequality that is:
  1. saturated by ζ (a kernel, or a margin of 1e-13 or below at L = 1);
  2. first-order sensitive to the prime phases (slope 1);
  3. exact in the archimedean end constant to that precision.

  Open/robust signs (HB dominance, Lee-Yang, torus-wide) fail (1). Twist-invariant ones fail (2). Over F_q, finite rank of NS (Tate) plus RR and ampleness supply all three at once. No design here supplies any of the three from geometry.
- **For B (gluing obligation).** The fibre degrees (Γ·f₁, Γ·f₂) = (ĝ(i/2), ĝ(−i/2)) are the pole terms, and c_∞ = ψ(¼) − log π is the diagonal self-intersection regulator. The design-(i) table is exactly the "graph span" on which RR-□ must be supplied.
- **For A.** §2(d) gives a computed answer to "is the FF Hodge sign only a modulus constraint?". No: it is first-order in the point phases. Gate 9's statement concerns the local return map.
- **Using the harness for a new candidate.** Write `evaluate(world) -> (M, metric, h)` (or None if undefined), wrap it in `H.Candidate(name, provenance, 'Q'|'FF', 'psd'|'hodge', evaluate)`, then call `H.run_multi([...], H.q_worlds())` and `H.guards(...)`. Also run `H.twist_order(...)`, and pass `extra={'weil_shadow': residual}` when the candidate has a primitive span.

## 6. Gate-10 follow-up (`gate10_calib.py`, `out/gate10_calib.txt`; all COMPUTED unless labelled)

**Calibration against gate 10's Bohr-torus split.** Gate 10's basis is 12 Gaussians of width 0.12, centres in [0, 2], plain eigenvalues.

| quantity | here | gate 10 |
|---|---|---|
| W₀ (ζ) λ_min | +2.3e-11 (agrees with 2000 zeros to 4e-10) | +2.3e-11 |
| E₀ = arch + poles, λ_min | −0.7516, 4 negative directions | −0.752, 4 |
| arch alone, λ_min | −1.3565 | −1.357 |
| single Haar twists with λ_min < 0 | 100% (median −0.97, min −1.60) | 100% (median −0.98, min −1.67) |

- My archimedean term (u-space) is independent of gate 10's r-space digamma grid, so this agreement is a real cross-check.
- The Monte-Carlo twist average converges to E₀ (relative distance 0.12 → 0.075 → 0.069 at 25 / 100 / 400 twists).
- In the harness, the arch-only world with poles kept IS E₀. So the G4 row "arch-only indefinite" is gate 10's twist-average row: a sign built from the end alone is twist-invariant and false for ζ.

**The Hecke-graph test** (gate 10's live target).
- Worlds are indexed by (τ, δ):
  - the end is Γ_R(s + iτ), with the poles moved, i.e. the end of ζ(s + iτ);
  - the prime phases are θ_p = −τ log p + δ_p.
- The graph is δ = 0.

| sign | on the graph (δ = 0) | off the graph | graph θ with the end NOT moved (Γ_R fixed) |
|---|---|---|---|
| Weil | PSD at τ = 0, 3, 11.7 (λ_min ≈ +1e-11) | λ_min ≈ −1.1·ε·10⁻¹ per unit ε: first order | fails at τ = 3 (−1.38) and τ = 11.7 (−0.75) |
| design (ii) | fails in 78–85% of graph windows | (§4) | not applicable |

- Weil singles out the graph exactly, and only when the end weight moves WITH the phases. That is gate 10's corner coupling, seen numerically.
- PROVED: modulating every test function by e^{iτu} maps world (τ, δ) to (0, δ). So any candidate built from explicit-formula data on a modulation-closed family depends only on the defect δ. Weil is inserted, so this row is a calibration, not a design.
- **Design (ii) on the graph.** Take a_n = n^{−iτ} with the archimedean phase θ(t + τ). Then E_τ(t) = E(t + τ), a translate of ζ's own windows (PROVED). So design (ii) has the corner coupling built in: the archimedean phase rides along the Kronecker translate, which makes it graph-equivariant by construction. But its positivity is the OPEN Hermite-Biehler dominance condition, which fails on the graph point itself (ζ) in 78–85% of windows.
- **What a repaired (ii) must combine** (CONJECTURED; stated as a target, not built):
  - (a) design (ii)'s graph-equivariant coupling of the archimedean phase to the two Kronecker legs;
  - (b) a SATURATED form, zero on a kernel at the graph and first order off it, like Weil.
- Every computed form so far has (a) or (b), never both from geometry. Weil has both, but by insertion.
- Gate 10's corner holonomy, a U(1) coefficient system on loops through Z_∞ ∩ Z_p, is the natural carrier of (a). C has no construction of (b) on it.

No input from tl-landscape or tl-local arrived during this run. Gate 10's verdict (via the lead) is folded into §6. conjecture1_proved = False.
