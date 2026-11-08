# WW-1 / W1: where each fake's window Weil form first goes negative (crossings)

2026-10-17. Round WW-1 (lead: session e4), track W1 as written in `ww1/PLAN.md` (md5 680e31ab at opening).
One agent, one session, **unreviewed**. **conjecture1_proved = False. Nothing here is progress on RH.** This memo measures
and banks windows (PLAN steps 1 and 3); it proposes no inductive step and passes no kill test. KT-WW1 is not touched.
CORE.md v2026-10-15.11 (md5 263fc7da) read; calibration paragraph :40-44 (md5 b4b316ff) is the one quoted in PLAN.

Labels: **CERTIFIED** (python-flint arb ball arithmetic, every operation enclosed, no quadrature truncation left
unenclosed; not a kernel check), **COMPUTED** (float64, script named; values below ~1e-12 are noise, below ~1e-10 at
N = 320), **PROVED** (argued here, elementary), **CITED-READ** (file read this session), **FROM MEMORY**.

Scripts (python3 3.9, numpy 1.23, scipy 1.13, python-flint 0.6.0; all under `W1/out/`, BLAS pinned to one thread):

| file | does | writes |
|---|---|---|
| `wobjects.py` | the seven objects: Gamma data, pole, prime side (EPQ2's semigroup, G's 3-adic weights), zero multisets | self-test |
| `wf64.py` | float64 engine: Legendre class on [-L, L], same nodes and same E(u) matrices for every object; parity blocks | library |
| `check_ef.py` | explicit-formula check, prime+arch side vs zero side, 6 objects x 5 L x 5 smooth tests | `check_ef.txt/json` |
| `scan.py` | lambda_min(L; N) on L = 0.05(0.025)3.0, N = 64, 128, 192, 256, 320, all objects (595 jobs, 50 s on 14 cores) | `scan/*.npz`, `scan_summary.csv` |
| `crossings.py` | bisection in L for the first lambda_min < -1e-10; minimiser and decomposition past the crossing | `crossings.txt/json`, `witness_*.npy` |
| `wcert2.py` (+`wcert.py`) | CERTIFIED Rayleigh quotients of explicit witnesses (exact rational polynomial, rigorous kernel moments) | `cert_*.json` |
| `cert_all.py`, `cert_witnesses.py`, `cert_gate3_dh2.py` | the certification runs | `cert_all_*.json`, `cert_witnesses.json`, `cert2_DH_gate3_*.json` |
| `zeta_zerosum.py` | zeta's lambda_min(L) against the zero sum (20000 zeros), the proved floors and the decay law | `zeta_zerosum.txt/json` |
| `zero_split.py` | zero-side anatomy of each crossing witness: on-line sum vs off-line pair terms | `zero_split.log/json` |

Inherited, read only: `wall2/H/harness.py` (coefficients; complete zero lists to T = 2000: DH ARB band-accounted,
EP5/EPQ2 float argument principle), `gate0/weil_ladder/` and `gate3/nearkernel/` (the Legendre-class
engine `weil_arb.py` and its DH eigenvectors), `telperion/research/weil_positivity/zeros20000.json`,
`wall6/Q1/dictionary.md`, `ff1/C/`, `hodge1/`, `[auditor's tree]/krein_filter/`.

---

## 0. One screen

**Definition (KT-WW1 v2, T12).** In this memo **L\*_F is the smallest L at which a CERTIFIED negative Rayleigh quotient
Q_L^F(g)/‖g‖² < 0 is held** (explicit g supported in [-L, L], arb enclosure): it is a rigorous UPPER bound on the true first
crossing inf{L : Q_L^F indefinite}. Class-restricted positivity below it is COMPUTED evidence only. For DH, the earlier
brackets (1.75, 2] (contrarian memo, spline class, `WEIL_POSITIVITY_SEARCH_2026-10-11.md` :405-422) and 1.860 (gate0,
modulated class) are **superseded** by the certified value L\*_DH = 1.75; gate3's onset 1.710-1.715 (λ_min = -5.97e-30 at
1.715, N = 192) is **COMPUTED** (gate3's arb enclosure with unenclosed quadrature; no vector on disk to certify here).

**L\*_F table** (half-width L, supp g in [-L, L]):

| F | axiom it breaks (CORE) | CERTIFIED indefinite at L (witness, Q/‖g‖²) | class-positive just below (COMPUTED, N) | float bisection, N = 128 | what enters there |
|---|---|---|---|---|---|
| TW | FE + continuation (form defined with zeta's Gamma and pole) | **0.358008**: -8.30e-6 ± 3e-26; 0.36: -4.86e-4 | 0.355: +5.19e-4 (128); 0.35: +1.09e-3 (320) | (0.3578, 0.3580] (same at N = 64) | p = 2 entered at 0.34657 with Lambda_TW(2) = 1.857 = 2.68 Lambda(2) |
| EPQ2 | no Euler product (a(1) = 0) | **0.413867**: -3.03e-5 ± 2e-25; 0.415: -2.14e-3 | 0.41: +7.66e-3 (128) | (0.4137, 0.4139] (same at 64) | only the atom -2 log 2 ‖g‖² and the point 3/2 (entered at 0.2027) are inside |
| Gdiv (G, full divisor) | single pole (pole rows on the divisor side) | **0.553125**: -5.59e-4 ± 3e-24; 0.555: -1.64e-2 | 0.551: +1.57e-2 (128) | (0.5529, 0.5531] (same at 64) | p = 3 entered at 0.549306 with c(3) = 3 log 3; the pole budget 2 log 3 ‖g‖² is spent |
| H (= zeros-only form of G) | Ramanujan (c(3^k) ≍ 3^{0.875k}) | **1.129493**: -1.66e-3 ± 4e-23; 1.135: -0.114 | 1.125: +0.100 (320) | (1.1293, 1.1295] (64: (1.1305, 1.1307]) | 9 entered at 1.098612 with c(9) = 15 log 3 |
| EP5 | no Euler product (a(1) = 2) | **1.493945**: -6.85e-6 ± 9e-28; 1.50: -2.51e-4; 1.55: -1.85e-2 | 1.49: +2.17e-4 (128); 1.475: +1.67e-3 (320) | (1.4937, 1.4939] (64: (1.4949, 1.4951]) | n = 9 (Lambda_EP5 = 6.59 = 6 log 3) and n = 6 (3.58, composite) carry it |
| DH | no Euler product (a(2)a(3) ≠ a(6)) | **1.75**: -7.1718e-21 ± 7e-42 (gate3's N = 192 odd vector, RE-CERTIFIED here; even vector -2.213e-23 ± 3e-43); 1.808203: -6.33e-6 ± 2e-26 (own witness, N = 192) | 1.75 at N ≤ 128: +1.4e-32 (gate3, arb); every L ≤ 1.65 at N = 320 (float, noise level ~1e-13) | float-visible (1.7830, 1.7832] at N = 192 (THR 1e-10); true crossing in the near-kernel regime, gate3: 1.710-1.715 (-5.97e-30, COMPUTED by gate3, not certified here: no vector on disk); (1.75, 2] and 1.860 superseded | the off-line zero 0.80852 + 85.699i: on the zero side it carries the whole negativity; on the prime side n = 4, 9, 14, 6, 21 (prime powers and composites: the Euler defect) |
| zeta | — | never (class value > 0 on every converged window; float noise -1e-13 … -1e-10 for L ≥ 0.85, N = 320) | 2L ≤ log 2 PROVED (KWin), 2L ≤ 1 PROVED (KWin2); here 1.3293e-3 at 2L = log 2, 9.334e-7 at L = 1/2 | — | p = 2 at 0.3466, 3 at 0.5493, 4 at 0.6931, 5 at 0.8047, 7 at 0.9730 … |

Reading the table: a CERTIFIED entry is a rigorous **upper bound on L\*_F** for the FULL form (any g). The "class-positive"
column is COMPUTED and class-restricted (degree < N); it is NOT a lower bound on L\*_F and should not be read as one. For
five of the six fakes the crossing is **N-stable from N = 64** (brackets move by ≤ 1e-3 between N = 64 and 320) and
**low-frequency** (the minimiser's |ĝ|² peaks at t ∈ [0, 3.05] and carries 43-99.9 % of ‖g‖² below t = 20): these fakes
fail as soon as a coefficient of the wrong size is inside the window. DH is the only fake whose crossing is high-frequency
(the minimiser sees t ≈ 85.7, needs N ≥ 160) and deep (1e-21 … 1e-30 at onset): its coefficients are of the right size
(max |b(n)| on n ≤ 148 is 2.85) and the defect is only the failure of multiplicativity.

**zeta.** lambda_min(L) on the common grid (N = 256, float64; CERTIFIED-grade arb values for L ≥ 0.8 are gate0's,
CITED-READ): 0.457 (0.10), 7.5715e-3 (0.30), **1.3293e-3 (2L = log 2)**, 1.8128e-4 (0.40), **1.6152e-5 (0.45)**,
**9.334e-7 (0.50)**, 5.618e-8 (0.549), 1.603e-9 (0.60), 3.93e-11 (0.65), 3.6e-12 (0.675); gate0: 1.66e-17 (0.80),
4.29e-20 (0.85), 6.28e-30 (1.0), ≤ 1.8e-43 (1.2), ≤ 8.3e-56 (1.5), ≤ 2.0e-69 (2.0). The proved floors sit below the
class values as they must (KWin2: 4.5e-6 ≤ 1.6152e-5 at 9/20; 3.5e-7 ≤ 9.334e-7 at 1/2), and the memory anchor 0.00133 at
2L = log 2 is reproduced (1.3293e-3). **The margin is the zero sum**: 2 Σ_{k ≤ 20000} |ĝ(γ_k)|² at the minimiser is
0.9990-0.9997 of lambda_min at every L ≤ 0.65, the deficit being the tail beyond γ_20000 = 18046 (edge-jump estimate
2g(L)²·…/T, within a factor 2 of the deficit everywhere). **Decay law**: ln lambda_min = -64.7 L² + 6.75 L - 1.03 on
[0.10, 0.675] (max residual 0.38); the local rate -d ln λ/dL rises from 15 (L = 0.125) to 95 (L = 0.66), with no step at
the entry of 2, 3 or 4 (gate0's picture; HODGE-1's exp(-57 L²) for the pole Schur scalar is the same order).

**What W2 should use as its test bed** (section 6): `wf64.Window(L, N)` gives, for one (L, N), the archimedean matrices
for all three Gamma-types, the pole matrix and E(λ) for the union of prime supports, so Q_L^F for every F comes from the
SAME discretisation; `wcert2.certify` turns any float vector into a CERTIFIED Rayleigh quotient in seconds (N ≤ 192) ;
the pairs (zeta, DH) on L ∈ [1.5, 1.85] and (zeta, EP5) on [1.4, 1.5] are the only places where a candidate step must
separate objects whose forms are both within 1e-5 of zero; TW, EPQ2, Gdiv, H fail at a single coefficient entry and are
the cheap first filter.

---

## 1. The forms (definitions, PROVED / standard; `wobjects.py`)

Convention (horizon.md s0, RHDefs.lean WeilExplicit, gate0): g real on [-L, L], f = g ⋆ g̃, f(u) = ∫ g(v) g(v-u) dv,
f(0) = ‖g‖², ĥ_f(t) = |ĝ(t)|². For F with Λ_F(s) = Q^s ∏_j Γ(λ_j s + μ_j) F(s) = Λ_F(1-s) (all objects here self-dual,
root number 1) and -F'/F(s) = Σ_λ c(λ) e^{-λs}, the contour argument on ξ_F gives, for Φ_f(s) = ∫ f(u) e^{(s-1/2)u} du,

  W_F(f) := Σ_{zeros} Φ_f(ρ) - Σ_{poles in the strip} m Φ_f(π)
         = r_F [Φ_f(0) + Φ_f(1)] + f(0)[2 log Q + Σ_j 2 λ_j ψ(a_j)] + ∫_0^∞ (f(0) - f(u)) K_F(u) du - Σ_λ c(λ) e^{-λ/2} 2 f(λ),

a_j = λ_j/2 + μ_j, K_F(u) = Σ_j 2 e^{-a_j u/λ_j}/(1 - e^{-u/λ_j}) (from ψ(z) = -γ + ∫_0^∞ (e^{-t} - e^{-zt})/(1-e^{-t}) dt and
(1/2π)∫|ĝ|² cos(tu) dt = f(u)). Q_L^F(g) := W_F(g ⋆ g̃) for supp g ⊂ [-L, L]; the prime sum is finite (λ < 2L).
Specialisations: zeta (λ = 1/2, μ = 0, Q = π^{-1/2}): ψ(1/4) - log π and K = 2e^{-u/2}/(1-e^{-2u}), gate0's formula; DH:
ψ(3/4) + log(5/π), K = 2e^{-3u/2}/(1-e^{-2u}) (gate0); EP5/EPQ2 (Γ_C(s) = Γ(s), λ = 1, Q = √20/2π): 2ψ(1/2) + log 20 -
2 log 2π = -4.607, K = 2e^{-u/2}/(1-e^{-u}).

| F | Gamma, Q | r_F | prime side c(λ) | how obtained |
|---|---|---|---|---|
| zeta | Γ_R(s), 1 | 1 | Λ(n) at log n | sieve |
| DH | Γ_R(s+1), (5/π)^{1/2} | 0 | b(n) at log n, all n ≥ 2 (not prime-power supported) | Dirichlet inversion of a(n) = (0,1,κ,-κ,-1) mod 5; in arb with κ = (√(10-2√5)-2)/(√5-1) |
| EP5 | Γ(s), √20/2π | 1 | Λ_EP5(n) at log n | inversion of r_Q(n)/2, Q = m²+5n² (harness integers) |
| EPQ2 | Γ(s), √20/2π | 1 | atom c(0) = log 2 **and** a generalised Dirichlet series on the semigroup {∏ n_i/2 : n_i ≥ 3, a(n_i) ≠ 0} | F = 2^{1-s} H(s), H = 1 + Σ_{n≥3} (a(n)/2)(n/2)^{-s}; C_1(n/2) = b_n log(n/2), C_j = -b ∗ C_{j-1}; the identity H ∗ C = -H' is checked EXACTLY (integer coefficients of each log(m/2)) on every support point, 0 mismatches to 2L = 5 (187 keys) |
| TW | **zeta's** Γ_R(s), 1 | 1 (zeta's) | Λ(n)(1 - 2 n^{-0.15} cos(γ0 log n)), γ0 = 14.134725141734693 (the defining float) | TW has no Γ-FE (ARB, fakes_library), so no explicit formula and **no canonical Weil form**; Q^TW is the only object-intrinsic choice (TW's own prime side in the archimedean frame of the ζ it is built from). It has no zero side. |
| Gdiv | Γ_R(s)·3^s, Q = 3/√π | 0 | Λ(n) for p ≠ 3; c(3^k) = log 3 (1 + N_k) = log 3 (3^k + 2 - p_k): positive integers × log 3 | full-divisor form of G = ζ Z_fake(3^{-s}): the pole rows on Re s = 0, 1 (and the double poles at 0, 1) are on the divisor side, so there is no separate pole term; p_k = 2, -14, -28, 46, 242, 28 (Newton, exact), N_k = 2, 24, 56, 36, 2, 702 (dictionary s4.2 ✓) |
| H | Γ_R(s)·9^s, Q = 9/√π | 1 | Λ(n) for p ≠ 3; c(3^k) = log 3 (1 - p_k): -log 3, 15 log 3, 29 log 3, -45 log 3 … | zeros-only form of G = Weil form of H = ζ P(3^{-s}). **PROVED (Poisson on the two pole rows)**: Σ_{zeros of G} Φ_f = Q^Gdiv(f) + Φ_f(0) + Φ_f(1) + log 3 Σ_m 2cosh(m log 3/2) f(m log 3) = Q^H(f); and the four FF zero rows sum to log 3 [4 f(0) + 2 Σ_{m≥1} p_m 3^{-m/2} f(m log 3)]. Both identities are also verified numerically in `check_ef` (below). |

Which is "the" Weil form of G is a choice; the brief said "if its Weil form is defined". Both readings are computed: Gdiv
keeps G's positive-integer prime side and pays with the pole rows (its crossing is the **pole** step); H is the zero set
of G and pays with Ramanujan-violating 3-adic weights (its crossing is the **Ramanujan** step). This matches CORE's
"G: single pole + Ramanujan".

## 2. Discretisation and its checks (COMPUTED; `wf64.py`, `check_ef.py`)

Class: g = Σ_j c_j φ_j(u/L)/√L, φ_j = √((2j+1)/2) P_j (orthonormal Legendre, degree < N; gate0's `leg` class), so
‖g‖² = |c|² and lambda_min(L; N) = min eigenvalue of Q. The form only sees the even part of f, so Q is block-diagonal in
the parity of j; even and odd blocks are diagonalised separately. E(u) := sym cross-correlation matrix (f_e(u) = cᵀE(u)c;
F_jk(u) = ∫_{s-1}^{1} φ_j(t) φ_k(t-s) dt, s = u/L, Gauss-Legendre with N+4 nodes, exact for polynomials):
ARCH = [const + ∫_{2L}^∞ K] I + ∫_0^{2L} (I - E(u)) K(u) du (composite Gauss-Legendre, max(4, N/16) panels × 32 nodes;
doubling to 16 × 48 changes nothing to 1e-13), POLE = r·4∫_0^{2L} E(u) cosh(u/2) du, PRIME = Σ_λ c(λ) e^{-λ/2} 2E(λ) (the
atom: 2c(0) I). One `Window(L, N)` holds the kernel integrals for all three Gamma-types and E(λ) for the union of supports,
so every object is evaluated on the same nodes and the same E matrices (PLAN: "same discretisation for all").

- **Reproduces gate0's arb values to all printed digits** (zeta: 4.5708e-1 at L = 0.1, 7.5715e-3 at 0.3, 9.3423e-7 at
  0.5, N = 96; DH: 1.7786 at 0.1, 0.29917 at 0.5, 3.4415e-5 at 1.0), and HODGE-1's Legendre floors (5.63e-8 at 0.549:
  here 5.618e-8 at N = 256, 5.622e-8 at N = 128).
- **Explicit formula closes on every object.** Prime+arch(+pole) side cᵀQc against the zero side Σ_ρ Φ_f(ρ) =
  Σ ĝ(γ - iδ) conj ĝ(γ + iδ) (δ = β - 1/2) over the complete harness multisets to T = 2000, for g = (1-t²)⁴ P(t) with five
  polynomials P, at L = 0.5, 1.0, 1.5, 2.0, 2.5 (so |ĝ|² ~ t^{-10} and the T > 2000 tail is < 1e-25): max |difference| =
  **3.9e-13 (zeta), 2.9e-13 (DH), 1.3e-12 (EP5), 7.7e-12 (EPQ2), 2.1e-12 (H), 2.6e-12 (Gdiv)** (`check_ef.txt`, 150
  rows). This is 4-5 orders tighter than FF-1 C's ψ_w check (1.7e-7) and it validates, in one stroke, the archimedean
  constants and kernels of three Gamma-types, the pole terms, EPQ2's atom and semigroup coefficients, G's and H's 3-adic
  weights, the Poisson row identities of section 1, and the completeness of the four zero lists at the resolution of these
  tests. (TW has no zero side; its prime side is a closed form.)
- **Zero-sum identity at the minimiser** (zeta): see section 5.

## 3. Trajectories lambda_min(L; N) (COMPUTED; `scan_summary.csv`, N = 320 shown; full grid 0.05 … 3.0 in the file)

| L | zeta | DH | EP5 | EPQ2 | TW | Gdiv | H |
|---|---|---|---|---|---|---|---|
| 0.10 | 4.571e-1 | 1.779 | 3.623 | 2.237 | 4.571e-1 | 2.270 | 4.852 |
| 0.30 | 7.571e-3 | 0.7774 | 2.194 | 0.4802 | 7.571e-3 | 1.077 | 4.402 |
| 0.35 | 1.194e-3 | 0.6470 | 2.076 | 0.2198 | 1.087e-3 | 0.8974 | 4.396 |
| 0.375 | 4.92e-4 | 0.5826 | 2.032 | 0.1195 | **-4.56e-2** | 0.7806 | 4.395 |
| 0.40 | 1.81e-4 | 0.5198 | 1.998 | 3.48e-2 | -0.393 | 0.6572 | 4.395 |
| 0.425 | 5.85e-5 | 0.4598 | 1.970 | **-1.86e-2** | -0.584 | 0.5360 | 4.395 |
| 0.50 | 9.33e-7 | 0.2992 | 1.921 | -7.31e-2 | -0.794 | 0.2097 | 4.394 |
| 0.55 | 5.31e-8 | 0.2076 | 1.909 | -7.79e-2 | -0.816 | 2.25e-2 | 4.394 |
| 0.575 | 9.67e-9 | 0.1709 | 1.906 | -0.185 | -0.938 | **-0.227** | 4.204 |
| 0.70 | 5e-13 (noise) | 3.66e-2 | 1.656 | -0.691 | -1.501 | -1.358 | 3.323 |
| 0.85 | (noise) | 2.06e-3 | 1.451 | -2.04 | -1.86 | -2.37 | 3.131 |
| 1.00 | (noise) | 3.43e-5 | 1.052 | -5.10 | -2.33 | -3.29 | 3.126 |
| 1.125 | (noise) | 2.35e-7 | 0.645 | -10.6 | -2.68 | -6.93 | 0.100 |
| 1.15 | (noise) | 8.56e-8 | 0.524 | -11.2 | -2.71 | -7.78 | **-0.330** |
| 1.25 | (noise) | 4.7e-10 | 0.185 | -16.1 | -3.04 | -9.76 | -1.01 |
| 1.475 | (noise) | 1e-13 | 1.67e-3 | -39.5 | -3.68 | -12.7 | -1.30 |
| 1.50 | (noise) | 1e-13 | **-2.59e-4** | -43.3 | -3.78 | -13.0 | -1.30 |
| 1.75 | -3e-11 (noise) | -3e-12 (noise) | -0.503 | -93.3 | -4.42 | -20.1 | -3.09 |
| 1.80 | (noise) | **-2.69e-7** | -0.718 | -97.7 | -4.59 | -21.4 | -3.17 |
| 1.85 | (noise) | -4.62e-2 | -0.909 | -126 | -4.71 | -22.5 | -3.20 |
| 2.00 | (noise) | -0.766 | -1.64 | -191 | -5.16 | -25.4 | -3.20 |
| 2.50 | (noise) | -1.88 | -4.43 | -1147 | -6.44 | -36.9 | -4.82 |
| 3.00 | -1.1e-10 (noise) | -3.69 | -8.65 | -4864 | -7.58 | -49.5 | -13.7 |

Noise: zeta's values for L ≥ 0.85 at N = 320 are -4e-14 … -1.1e-10 and are round-off (gate0's arb values there are
1e-17 … 1e-69; zeta's true class minimum is positive at every L computed by anyone). The same noise floor hides DH's true
crossing: DH reads -4e-14 … -1.2e-11 on 1.675 ≤ L ≤ 1.775 (N = 320) and first clearly negative at 1.800 (-2.7e-7; N = 192,
256, 320 agree: -2.5e-7, -2.6e-7, -2.7e-7). N-dependence of the first negative grid point: none for EP5, EPQ2, TW, Gdiv, H
from N = 64 to 320 (grid step 0.025); DH: none at N ≤ 128 (to L = 3), 1.800 at N ≥ 192.

## 4. Crossings: brackets, witnesses, decompositions

### 4.1 Method
Bisection in L (float64, tolerance 2e-4) on "lambda_min < -1e-10", N = 64 and 128 (DH: 192), from the scan's grid
bracket; then the minimiser at the first L past the bracket with lambda_min < -1e-6 is saved and **certified**.
Certification (`wcert2.py`): the witness is made exact (G(t) = Σ d_j P_j with dyadic d_j), its autocorrelation f(s) is an
exact fmpq polynomial (f(0) = ‖g‖² checked exactly), the prime side is f at arb points with coefficients as balls from
exact data, the pole term is 2 Φ_g(0) Φ_g(1) through modified spherical Bessel functions in arb, and the archimedean
integral is Σ_r φ_r L^{-r} M_r with the kernel moments M_r = ∫_0^{2L} u^r K(u) du computed rigorously (geometric
expansion of K, exact recurrence for ∫_0^{2L} u^r e^{-βu}, Hurwitz-zeta remainder, and the subtracted incomplete-gamma
tail bounded by Γ(r+1, x) ≤ (r+1) x^r e^{-x} for x ≥ r; the recurrence's cancellation is paid with working precision,
checked by the balls: max relative radius of any moment used is 1e-246 … 1e-301). No Gauss quadrature of a non-polynomial
is left unenclosed anywhere. Cross-checks: pieces agree with `wf64` to 1e-12; small cases agree with `wcert.py`
(independent route through Arb's rigorous `acb_calc_integrate`); the DH quotient of gate3's vector agrees with gate3's
own enclosure to 20 digits (below).

### 4.2 Results (CERTIFIED quotients are exact-witness Rayleigh quotients Q(g)/‖g‖²; pieces COMPUTED at the float minimiser)

**TW** — bracket (0.3578, 0.3580] (N = 64 and 128); CERTIFIED -8.2966e-6 ± 3e-26 at L = 0.358008 (N = 128; N = 64 witness
-2.6232e-6), -4.8563e-4 at 0.36, -0.39272 at 0.40. Decomposition at 0.358008: const -2.4210, kernel +1.2741, pole +1.1500,
primes -0.0031, all from n = 2 (Λ_TW(2) = 1.8568 against Λ(2) = 0.6931). Minimiser: peak |ĝ|² at t = 0, 99.9 % below
t = 20 (the flat, low-frequency test). **Where it breaks**: zeta's own margin at L = 0.358 is ~9e-4 and its p = 2 term
~-1e-4; TW's p = 2 weight is 2.68× zeta's, so the form goes negative within 0.011 of p = 2's entry. This is the FE step
seen on the prime side: TW's prime weights are zeta's twisted by 1 - 2 Re p^{k(ρ0-1)}, which is not the prime side of any
function with zeta's Gamma factor, and the first such weight is already too large for the archimedean budget.

**EPQ2** — bracket (0.4137, 0.4139] (N = 64 and 128); CERTIFIED -3.0261e-5 ± 2e-25 at 0.413867 (N = 128; N = 64:
-7.6867e-6), -2.1416e-3 at 0.415, -1.0818e-2 at 0.42, -4.7309e-2 at 0.45. Decomposition at 0.413867: const -1.4281,
kernel +1.8424, pole +1.5922, primes -2.0065 = atom -1.3863 (= -2 log 2 ‖g‖², the a(1) = 0 structure, i.e. effective
conductor 5 instead of 20) + point 3/2 (c = 2 log 1.5 = 0.811): -0.6262 + point 9/4: +0.006. Peak at t = 0, 99.2 % below
t = 20. EPQ2 is the earliest-failing object with an FE: its Gamma_C frame with q = 20 pays for a Dirichlet series whose
first coefficient is 2·2^{-s}; the atom is exactly that conductor mismatch.

**Gdiv** — bracket (0.5529, 0.5531] (N = 64 and 128); CERTIFIED -5.5881e-4 ± 3e-24 at 0.553125 (N = 128; N = 64:
-3.2050e-4), -1.6387e-2 at 0.555. Decomposition: const -0.8207 (this is zeta's -5.372 plus 2 log 3 = 2.197 from q_F = 9,
plus the kernel tail), kernel +1.2079, **pole 0**, primes -0.3878 (n = 2: -0.3665; n = 3: -0.0212, c(3) = 3 log 3 just
entered at 0.549306). Peak t = 0, 98 % below t = 20. **Where it breaks**: Gdiv = (zeta's pole-free form) + 2 log 3 ‖g‖² -
(the 3-adic surplus). Zeta's pole-free form is negative for the flat test as soon as the pole term exceeds the arch+prime
budget (HODGE-1: the archimedean part alone turns negative at L ≈ 0.37); the conductor shift 2 log 3 = 2.197 ‖g‖² covers
that deficit exactly until L = 0.5531, 0.004 past the entry of p = 3. This is the **single-pole** step: G's divisor has the
pole rows, and counting them on the divisor side removes zeta's pole term from the form.

**H** — bracket (1.1293, 1.1295] (N = 128; N = 64: (1.1305, 1.1307]); CERTIFIED -1.6587e-3 ± 4e-23 at 1.129493 (N = 128;
N = 64: -2.3764e-3 at 1.130664), -0.11355 at 1.135, -0.19619 at 1.14, -0.71172 at 1.20. Decomposition at 1.129493: const
+0.3179 (zeta's -5.372 + 4 log 3 = 4.394), kernel +5.1509, pole +0.2188, primes -5.6892: n = 9: -4.945 (c(9) = 15 log 3 =
16.48 against log 3 = 1.099 for zeta), n = 3: -0.361 (c(3) = -log 3; f(log 3) < 0 at this minimiser), 7: -0.143, 5: -0.110,
2: -0.074. Peak t = 2.89 (43 % below t = 20). H is positive by a wide margin (≥ 3.1) on every window before 9 enters at
1.098612 (its conductor 81 adds 4 log 3 ‖g‖²) and loses 4.4 units in 0.031 of L: the **Ramanujan** step (c(3^k)/3^{k/2} is
unbounded; the first violating weight is 15 log 3 at 9).

**EP5** — bracket (1.4937, 1.4939] (N = 128; N = 64: (1.4949, 1.4951]); CERTIFIED -6.8477e-6 ± 9e-28 at 1.493945
(N = 128; N = 64: -8.7446e-6 at 1.495117), -2.5121e-4 at 1.50, -1.8455e-2 at 1.55 (odd minimiser there). Decomposition at
1.493945: const -3.6935, kernel +4.0932, pole +3.0524, primes -3.4520: n = 9: -1.506 (Λ_EP5(9) = 6.592 = 6 log 3), 6: -1.271
(Λ_EP5(6) = 3.584 = log 36: a composite, not a prime power), 5: -0.434 (1.609 = log 5), 14: -0.188, 4: -0.037 (1.386). Peak
t = 3.05, 99.9 % below t = 20. **Where it breaks**: EP5's prime side has the right support points among the small n
(4, 5, 6, 9, 14 …) but the wrong sizes (a(1) = 2 makes -F'/F non-multiplicative: Λ_EP5(6) = log 36 where zeta has 0,
Λ_EP5(9) = 6 log 3 where zeta has log 3); with these weights the window [-1.494, 1.494] is already too large for the
archimedean budget of Γ_C(s) with q = 20. The first off-line zero (0.93297 + 15.668i) is at height 15.7, but the
minimiser is low-frequency: it is the coefficient sizes, not a resolved zero, that the form sees.

**DH** — the one hard case. Float-visible bracket (1.7830, 1.7832] at N = 192 (THR 1e-10); CERTIFIED -6.3323e-6 ± 2e-26 at
L = 1.808203 (own N = 192 odd minimiser). Decomposition there: const -0.6153, kernel +3.2253, pole 0, primes -2.6101 over 29
support points: n = 4: -0.607, 9: -0.338, 14: -0.330, 6: -0.329, 21: -0.245, …; positive: 31: +0.204, 18: +0.064. Peak
|ĝ|² at t = 24.8 with only 40 % of ‖g‖² below t = 20: the minimiser has a high-frequency component. **Zero side** (float,
harness lists to T = 2000; `zero_split.log`): on-line sum +1.306e-4, off-line pair terms -1.370e-4 of which the quadruple
of **0.80852 + 85.699i** contributes -1.371e-4 and all other 83 pairs together +1e-8; total -6.41e-6 against the prime side
-6.33e-6 (the 8e-8 gap is the on-line tail beyond T = 2000 for a Legendre-class g with edge jumps). So on the zero side DH's
crossing is the Spira zero alone; on the prime side it is spread over prime powers and composites (4, 9, 14, 6, 21: the
Euler defect of dh_diagnostic.md). The true crossing is far below the float threshold: **gate3's N = 192 eigenvectors at
L = 1.75 (3072 bits) are RE-CERTIFIED here with the independent engine: odd Q/‖g‖² = -7.1717794658786582984e-21 ± 7e-42
(gate3: -7.1717794658786582984…e-21), even -2.2132086522118808681e-23 ± 3e-43 (gate3: -2.2132086522118808681…e-23)**:
20 agreeing digits from two engines that share nothing but the class (gate0/3 contract an exact monomial tensor against
Gauss-quadrature moments that are not enclosed; this memo uses an exact polynomial and enclosed moments). Hence
**L\*_DH = 1.75 (CERTIFIED upper bound on the true crossing; T12 definition)**. gate3 reports the class minimum negative
already at L = 1.710-1.715 (-5.97e-30 at 1.715, N = 192; and positive at N ≤ 128 at 1.75, +1.4e-32) — COMPUTED (gate3's
own enclosure, quadrature not enclosed), consistent with the near-kernel picture, not certified here (no vector file). The
contrarian memo's bracket (1.75, 2] (spline class) and gate0's 1.860 (modulated class) are superseded by 1.75. Decomposition of gate3's odd vector at 1.75 (float, this engine): const -0.6142, kernel +2.0021, primes -1.3879 with
n = 4: -0.548, 9: -0.505, 6: -0.498, 12: -0.058, 14: -0.047; even vector: 6: -0.734, 7: -0.181, 4: -0.135, 3: -0.063.

### 4.2b Zero side of each witness (COMPUTED, float64; `zero_split.log/json`)

2Σ_on |ĝ(γ)|² and the off-line pair terms 2Re[ĝ(γ-iδ) conj ĝ(γ+iδ)] over both ρ and 1-ρ̄, harness multisets to T = 2000;
for Gdiv/H the FF rows and G's pole rows by Poisson. The totals differ from the certified prime side by the on-line tail
beyond T = 2000, which for these Legendre-class witnesses (edge jumps, |ĝ|² ~ t^{-2}) is 1e-7 … 3e-3 and is NOT small
compared with the certified values for EP5, EPQ2, Gdiv, H: the split is indicative of *which zeros*, the certified number
comes from the prime side.

| witness | Q/‖g‖² (certified) | zero side to T = 2000 | on-line | off-line pairs | the pair that carries it |
|---|---|---|---|---|---|
| DH, L = 1.808203, N = 192 | -6.332e-6 | -6.41e-6 | +1.306e-4 | -1.370e-4 (84 pairs) | 0.80852 + 85.699i: -1.371e-4 (both members of the quadruple); next: 114.16i at -1e-8 |
| DH, L = 1.75, gate3 odd | -7.1718e-21 | **-7.22e-21** | +1.474e-19 | -1.546e-19 | 0.80852 + 85.699i: -1.545e-19; 114.16i: -1.3e-22 |
| DH, L = 1.75, gate3 even | -2.2132e-23 | **-2.25e-23** | +4.87e-22 | -5.10e-22 | 0.80852 + 85.699i: -5.09e-22 |
| EP5, L = 1.493945, N = 128 | -6.848e-6 | -1.47e-5 | +6.956e-3 | -6.971e-3 (532 pairs) | 0.93297 + 15.668i: -6.73e-3; 29.983i: -3.8e-4 |
| EPQ2, L = 0.413867, N = 128 | -3.026e-5 | -3.3e-4 | +9.847e-2 | -9.881e-2 (439 pairs) | 2.07941 + 7.629i: -9.92e-2; 1.99394 + 23.02i: -3.1e-3 |
| Gdiv, L = 0.553125, N = 128 | -5.588e-4 | -1.5e-3 | +6.35e-2 (zeta's zeros) | — (FF rows + pole rows by Poisson: -6.5e-2) | the pole rows |
| H, L = 1.129493, N = 128 | -1.659e-3 | -3.8e-3 | +0.9395 (zeta's zeros) | — (FF rows by Poisson: -0.943) | the FF rows at 0.8748 ± 1.1849i + 5.7192k i |

The DH rows are the clean statement: at L = 1.75 the float zero-side sum reproduces the certified -7.17e-21 to 1 %
(-7.22e-21) and -2.21e-23 to 2 %, with the on-line sum (+1.5e-19) beaten by the single quadruple of the Spira zero
(-1.55e-19); the 83 other off-line pairs contribute < 1e-22. So **DH's first indefinite window is the resolution at which
0.80852 + 85.699i becomes visible**, exactly as gate0's heuristic L_c ≈ ½ log(qγ/2π) = 2.11 (12 % above 1.75-1.86) and the
near-kernel memo describe; the prime side spreads the same number over n = 4, 6, 9, 12, 14. For EP5 and EPQ2 the leading
off-line zero (15.668i, resp. 7.629i with β = 2.08) is likewise the whole off-line contribution, but the minimiser is
low-frequency (t ≤ 3): the zero is seen through the e^{δu} growth of Φ_f at β - 1/2 = 0.43 (EP5) and 1.58 (EPQ2), not
through a resolved frequency.

### 4.3 What the six crossings have in common, and what DH does not
- Five fakes (TW, EPQ2, Gdiv, H, EP5) cross at a **low-frequency** minimiser (t ≤ 3.05; the flat test or its first
  excited state), **N-stable from N = 64**, and within 0.004 … 0.031 of the entry of one specific support point whose
  weight is of the wrong size (TW: Λ(2)×2.68; EPQ2: the atom; Gdiv: the pole rows at 3; H: 15 log 3 at 9) or, for EP5,
  once the wrong-size weights at 4, 5, 6, 9, 14 add up. The off-line zeros of EP5 (15.7), EPQ2 (7.6) and the FF rows of
  G (1.18) are low, so the zero side and the prime side tell the same story at the same window.
- DH's coefficients are of the right size (|b(n)| ≤ 2.85 on n ≤ 148, prime-power support only broken at the 1e-1 level)
  and its first off-line zero is high (85.7) and close to the line (0.8085). Its crossing is **high-frequency**, needs
  N ≥ 160, and is 1e-21 … 1e-30 deep at onset — invisible in float64, and invisible to any mechanism that reads only
  coefficient sizes. This is the quantitative content of CORE's "DH: no Euler product" as seen by the window forms: of the
  calibration fakes, DH is the only one for which "where it breaks" is not a coefficient-size statement.

## 5. zeta: the margin, the zero sum and the decay law (COMPUTED; `zeta_zerosum.txt`)

| L | lambda_min (N = 256) | 2Σ_{k≤20000}|ĝ(γ_k)|² | ratio | tail estimate | arch + pole | primes |
|---|---|---|---|---|---|---|
| 0.10 | 4.570832e-1 | 4.569595e-1 | 0.9997 | 9.7e-5 | 4.570832e-1 | 0 |
| 0.30 | 7.571474e-3 | 7.566633e-3 | 0.9994 | 4.2e-6 | 7.571474e-3 | 0 |
| **log 2 / 2** | **1.329300e-3** | 1.328688e-3 | 0.9995 | 5.2e-7 | 1.329300e-3 | 0 |
| 0.35 | 1.193547e-3 | 1.192860e-3 | 0.9994 | 6.0e-7 | 1.238006e-3 | -4.446e-5 (2) |
| 0.40 | 1.812795e-4 | 1.811450e-4 | 0.9993 | 1.2e-7 | 3.096965e-3 | -2.915686e-3 |
| **0.45** | **1.615220e-5** | 1.613682e-5 | 0.9990 | 1.4e-8 | 7.780398e-3 | -7.764246e-3 |
| **0.50** | **9.334133e-7** | 9.325582e-7 | 0.9991 | 8.1e-10 | 1.251538e-2 | -1.251445e-2 |
| 0.549 | 5.618444e-8 | 5.613416e-8 | 0.9991 | 4.7e-11 | 1.783134e-2 | -1.783129e-2 |
| 0.60 | 1.602762e-9 | 1.600855e-9 | 0.9988 | 1.9e-12 | 2.275114e-2 | -2.275114e-2 (3: -1.6e-6) |
| 0.65 | 3.930812e-11 | 3.935239e-11 | 1.0011 | 5.8e-14 | 2.748299e-2 | -2.748299e-2 (3: -9.5e-6) |
| 0.675 | 3.644023e-12 | 3.744653e-12 | 1.03 | 5.5e-15 | 2.962278e-2 | -2.962278e-2 |
| 0.70 | 3.1e-13 (noise) | 4.155e-13 | — | — | 3.157990e-2 | -3.157990e-2 (4: -4.6e-13) |

- **Anchors.** 1.3293e-3 at 2L = log 2 (memory: 0.00133 ✓). KWin2's proved floors are below the class values: 4.5e-6 ≤
  1.6152e-5 at L = 9/20, 3.5e-7 ≤ 9.334e-7 at L = 1/2 ✓ (a proved floor must be ≤ the class minimum; the gap is the floor's
  slack, not a discrepancy). gate0's arb class value 9.3423e-7 (N = 96) ≥ 9.334e-7 (N = 256) ✓ (larger class, smaller
  minimum). HODGE-1's 5.63e-8 at 0.549 ✓ (5.618e-8).
- **The margin is the zero sum.** With 20000 zeros the identity Q(g) = 2Σ|ĝ(γ)|² holds to 0.1 % at every converged L;
  the deficit is the tail beyond γ_20000 = 18046 (|ĝ(t)| ~ 2|g(L)|/t for this class), estimated within a factor of two of
  the observed deficit everywhere. The first 300 zeros carry 97-99 %. This extends gate0's 0.88-0.98 (300 zeros) and
  memory's 0.00130/0.00133 (200 pairs) to the full grid. For L ≤ 0.675 the identity is a float-level fact; for L ≥ 0.8 it
  is gate0's (arb, CITED-READ).
- **Decay law.** ln lambda_min = -64.70 L² + 6.75 L - 1.03 on [0.10, 0.675], max residual 0.38 (gate0: -46.8 L² - 2.4 L
  on the prime-free range, -83.2 L² + 25.0 L - 5.3 across 2, 3, 5; HODGE-1's pole Schur scalar exp(-57 L²)). The local
  rate -d ln λ/dL: 14.8 (0.125), 20.9 (0.225), 29.7 (0.275), 39.2 (0.31), 35.2 and 31.4 around p = 2's entry (0.336,
  0.348: the dip gate0 saw, because p = 2 rescues the arch-only form), 45.2 (0.41), 57.3 (0.46), 65.6 (0.54), 71.9 (0.59),
  95.1 (0.66). Faster than any exponential, no plateau, no step at 2, 3 or 4. The prime side at the minimiser cancels
  arch + pole to 1e-7 relative at L = 0.5 and 1e-10 at 0.65; the residual is the zero sum.
- **Decomposition at the minimiser** (N = 256): arch + pole = +1.2515e-2, p = 2: -1.2514e-2 at L = 0.5; at 0.65: +2.7483e-2,
  2: -2.7474e-2, 3: -9.5e-6; at 0.70: 4 enters at -4.6e-13. Every prime term is negative at the minimiser (gate0 ✓).

## 6. For track W2 (the Hecke step): what to use
1. **Engine.** `wf64.Window(L, N)` (float64, 0.1 s at N = 96, 3 s at N = 320): one call gives Q_L^F for every F from the same
   nodes, with `parts()` returning const / kernel / pole / per-λ matrices (so a candidate operator, e.g. T_p compressed to
   the window, can be formed and its effect on each piece measured), `lam_min()` with parity blocks, `ghat()` and
   `zero_side()`. `wobjects.prime_list(name, 2L)` is the per-object prime side (EPQ2's semigroup included).
2. **Certificates.** `wcert2.certify(name, L, c)` turns any float vector into a CERTIFIED Rayleigh quotient (≤ 3 s at
   N ≤ 192, exact witness recorded in the JSON). A candidate step's "fails on the fake at the named step" witness (KT-WW1
   item 4) can be certified this way; so can "kills no theorem" checks against zeta's windows (item 5) at the class level.
3. **Test pairs.** The informative comparisons are those where both forms are small and the fake is NOT yet negative:
   (zeta, DH) on 1.5 ≤ L ≤ 1.75 (zeta ≤ 1e-56, DH 1e-13 … -7e-21: both forms are the zero sum of an object with the Gamma
   factor and conductor of DH/zeta; a step that propagates positivity across the primes 2 … 41 must do so for zeta and
   fail for DH between 1.713 and 1.75, with no coefficient-size signal to lean on); (zeta, EP5) on 1.40 ≤ L ≤ 1.49 (EP5
   +3.5e-2 … +2e-4). TW (0.355), EPQ2 (0.41), Gdiv (0.551), H (1.125) are the cheap first filter: a step that "proves"
   POS(L) for any of them at L ≥ 0.358, 0.4139, 0.5531, 1.1295 respectively is false (CERTIFIED witnesses above).
4. **The windows to carry.** zeta's first prime entries and margins: 2 at L = 0.3466 (margin 1.33e-3), 3 at 0.5493
   (5.6e-8), 4 at 0.6931 (~5e-13), 5 at 0.8047 (1.7e-17, gate0), 7 at 0.9730 (~1e-28), 8/9 at 1.0397/1.0986 (~1e-33). An
   inductive step with explicit m(L) must be consistent with these (item 5), and with KWin/KWin2 (2L ≤ 1).
5. **The zero-sum identity** (section 5) is the exact statement "margin at L = Σ|ĝ(γ)|² of the minimiser": any m(L) that
   is defined without the zeros must still be ≤ this at every L; the table gives the ceiling.

## 7. What is certified, what is computed, what is not done
- **CERTIFIED**: the 27 negative Rayleigh quotients listed in sections 0 and 4 (14 in `cert_all_*.json`, 11 in
  `cert_witnesses.json`, 2 in `cert2_DH_gate3_*.json`) (JSON files `cert_all_*.json`,
  `cert_witnesses.json`, `cert2_DH_gate3_L1.75_N192_{odd,even}.json`, each with the exact witness coefficients, all pieces
  as balls and the radii). They are upper bounds on L\*_F for the full forms: L\*_TW ≤ 0.358008, L\*_EPQ2 ≤ 0.413867,
  L\*_Gdiv ≤ 0.553125, L\*_H ≤ 1.129493, L\*_EP5 ≤ 1.493945, L\*_DH ≤ 1.75.
- **COMPUTED**: every lambda_min value, bracket, decomposition, zero-side split, the zeta trajectory for L ≤ 0.7, the fit.
  Class-restricted positivity ("positive at L" columns) is COMPUTED and says nothing about the full form; no certified
  lower bound on any L\*_F is given here (for zeta, the proved windows are KWin's and KWin2's; for the fakes a lower bound
  would be a positivity theorem on a window, which was not attempted: not cheap).
- **CITED-READ**: gate0's arb values for zeta at L ≥ 0.8 and its DH table; gate3's 1.713-1.715 onset and its eigenvectors
  (re-certified here at 1.75); dictionary s3.1/s4.2 for the fakes' definitions; harness README for the zero lists.
- **Not done**: DH's exact onset between 1.65 and 1.75 (needs the arb eigen-solve at N ≥ 160; gate3 has it at 1.715 to
  3072 bits, unreviewed); any certified "positive at L" for a fake; TW with its own (non-existent) archimedean side; the
  modulated class (gate0's e^{-iγu} Legendre, 1.860 for DH) — not needed once the unmodulated crossing is certified at 1.75.
- The float noise floor (1e-13 at N = 128, 1e-10 at N = 320) is why DH's bracket is quoted as "float-visible"; the engine
  that sees 1e-21 is the certifier, which needs a vector to test, not an eigen-solver.

## 8. Reproduce
```sh
cd ww1/W1/out
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python3 wobjects.py                      # objects self-test, exact semigroup identity check
python3 check_ef.py                      # explicit-formula check, 2 s
NPROC=14 python3 scan.py                 # 595 (L, N) windows, 50 s on 14 cores -> scan/, scan_summary.csv
python3 crossings.py                     # bisections + witnesses (several minutes)
python3 cert_all.py TW EPQ2 Gdiv H EP5; python3 cert_witnesses.py; python3 cert_gate3_dh2.py odd 3072; python3 cert_gate3_dh2.py even 3072
python3 zeta_zerosum.py; python3 zero_split.py
```
No Lean, no git, nothing written outside `ww1/W1/`. Inherited trees were only read.

## 9. Addendum 1 (lead's four items, 2026-10-17; pre-edit copy `out/crossings_pre_addendum1.md`, md5 d74061fc)

**(1) Convention.** The contrarian memo's `a` (`WEIL_POSITIVITY_SEARCH_2026-10-11.md` :405-422, `weil_form.py` :24,
`dh_control.py`) is the half-width of the support: cubic B-splines on a uniform grid in [-a, a], supp g ⊂ [-a, a]. So
**a = L** (the plan's window half-length), not 2L. Both memos use the same W: the one-prime-window normalisation
"0.0013294 at 2L = log 2" (that memo :59) is this memo's 1.3293e-3 at L = 0.34657.

**(2) Control reproduced in this discretisation** (COMPUTED, `scan/`, Legendre class; spline values CITED-READ from
`results/exp4_dh_gram.csv`, `exp4_dh_onset_scan.csv`):

| L = a | spline basis (h ≈ π/150, 30-40 digits) | this memo, Legendre N = 192 | Legendre N = 320 | peak of the negative eigenvector's |ĝ|² |
|---|---|---|---|---|
| 1.75 | +1.34e-16 (n = 165) | **-7.17e-21 CERTIFIED** (gate3's vector; N = 128 gives +1.4e-32, gate3 arb) | -3.5e-12 (float noise) | (near-kernel; see 4.2b) |
| 2.0 | **-0.6398** (n = 188), peak t = 84.51 | -0.7535 | -0.7657 | **t = 84.54** (0.9 % of ‖g‖² below t = 20) |
| 3.0 | -3.585 (n = 284), peak 86.46 | — | -3.690 | **t = 86.42** |
| 4.0 | -10.43 (n = 379), peak 85.16 | — | — | — |
| zeta, 2.0 | +2.1e-17 (40 digits) | gate0: ≤ 2.0e-69 (arb, upper bound) | -5e-11 (noise) | — |

The (1.75, 2) bracket, the size of the negative eigenvalue at 2 and 3 (class-dependent, 15 % apart) and the location of the
negative direction (t = 84.5, next to 0.808517 + 85.6993i) are all reproduced. The spline class is positive at 1.75 and the
degree-192 Legendre class is not: both are upper bounds on the same infimum, and 1.75 is inside the window where DH's true
minimum is 1e-21 … 1e-30 (gate3), so which finite class sees it depends on how well it resolves t ≈ 86 (item 3). Intermediate
points: Legendre N = 320 gives -2.7e-7 at 1.80 (minimiser peak t = 20.7, half its mass below t = 20: a near-kernel/zero
mixture) and -4.6e-2 at 1.85 (peak t = 84.44, 1.9 % below t = 20: the Spira zero's direction has taken over).

**(3) Resolution.** A degree-N Legendre class on [-L, L] resolves frequencies up to about t_max ≈ N/L (j_N(tL) is negligible
for tL ≲ N); the spline basis with spacing h resolves t ≲ π/h = 150. A "positive" class value is evidence about the form
only for test directions the class contains, so it is trustworthy against an off-line zero at height γ only when
**N ≳ γ L** (gate0's N_c ≈ γ₁ L\* ≈ 160 for DH). Checks: DH's first off-line zero needs N ≥ 86 × 1.75 = 150 — gate3 finds
N = 128 positive (+1.4e-32) and N = 160, 192 negative at L = 1.75, and this memo's scan at N ≤ 128 never goes negative to
L = 3 while N ≥ 192 does at 1.80: the crossing appears exactly when the class first resolves 85.7. At N = 320 every DH
value quoted as positive (L ≤ 1.65) has N/L ≥ 194 > 177, so the first four off-line zeros (85.7, 114.2, 166.5, 176.7) are
resolved there; the fifth (0.8695 + 240.40i) is resolved only for L ≤ 1.33, which does not affect the first crossing (by
L = 1.75 the 85.7 zero has already made the form indefinite, CERTIFIED). For the other fakes the relevant heights are low
(EP5 15.67, EPQ2 7.63, G's rows 1.18): N = 64 already resolves them at their crossings (γL = 23, 3.2, 1.3), which is why
their brackets are N-stable from N = 64. zeta: no off-line zero to resolve; its "never negative" is the float noise floor
(1e-13 at N = 128, 1e-10 at N = 320) plus gate0's arb values, not a resolution statement.

**(4) The contrarian's conjecture ("the crossing tracks the fake's off-line zero, not any prime").** Two remarks and a test.
- For an object with an FE the zero side and the prime side are the same number (section 2 closes the identity to 1e-11),
  so "tracks the zero" and "tracks the coefficients" are the same statement in two coordinate systems; the checkable
  content is whether L\*_F is predicted by the position (β, γ) of the leading off-line zero alone.
- **Two regimes.** *Visibility-driven* (DH): the minimiser at and past the crossing is concentrated at the zero's height
  (t = 84.5), the crossing happens when the class resolves that height, and it sits 12-17 % below gate0's heuristic
  L_c = ½ log(qγ/2π) = 2.11; on the zero side one quadruple carries the whole negativity (-1.55e-19 against the on-line
  +1.47e-19 at 1.75, section 4.2b). Here the conjecture holds as stated. *Growth-driven* (EP5, EPQ2): the minimiser is
  low-frequency (peak t ≤ 3.05, 99 % of ‖g‖² below t = 20), the crossing (1.494, 0.414) is far below ½ log(qγ/2π) (1.96,
  1.59), and the leading zero is seen through the factor e^{δ u}, δ = β - ½ = 0.43, 1.58, in Φ_f(ρ), not through a resolved
  frequency; on the zero side the leading quadruple is again the whole off-line contribution (-6.7e-3 of -7.0e-3 for EP5;
  -9.9e-2 of -9.9e-2 for EPQ2) but it is cancelled by the on-line sum to 1e-3 of its size, and the sign is decided by the
  coefficient sizes (sections 4.2, 4.3). So L\*_F is set by δ and the small-n weights, not by γ: the conjecture holds in
  the weak form "the leading off-line zero is the negative term" and fails in the strong form "the crossing is where
  that zero becomes visible". H and Gdiv are structural (conductor cushion 4 log 3, pole rows) and cross at the entry of 9,
  resp. 3.
- **Perturbed-weight controls** (these have no zero set behind them, so the conjecture is not testable on them; they show
  what a prime-driven crossing looks like). COMPUTED, N = 128, grid step 0.0125: zeta with Λ(2) → Λ(2)(1 + ε) first goes
  negative at L = 0.438 (ε = 1e-2), 0.500 (1e-4), 0.575 (1e-6), 0.638 (1e-8), each at the flat test (peak t = 0), exactly
  where zeta's own margin falls below ε × |p = 2 term| (3.1e-5, 9.3e-7, 9.7e-9, 1.1e-10 at those L); with
  Λ(n)(1 + ε χ_{-4}(n)) (the contrarian's family, `exp4_fake_prime_control.csv`) at 0.600, 0.638, 0.688, 0.800 with the
  minimiser at t ≈ 5 (the first prime it touches is 3). dh_diagnostic's controls (CITED-READ) are the same phenomenon:
  zeta with Λ(2) × 1.01 at 0.45, DH with b(6) × 1.01 at 1.025-1.05. The contrarian's "1e-11 breaks positivity at n = 60"
  (memo :33) is the ε → 0 end of this family (its L\* follows the margin law, ≈ 0.75 for ε = 1e-11 by extrapolation,
  below float resolution here). The DH, EP5, EPQ2 coefficient sequences are rigid in exactly this sense (dh_diagnostic:
  1 % on b(6) moves DH's crossing from 1.75 to 1.03), which is why a "which n pushes it negative" reading of a genuine
  fake's crossing (section 4.2) names the Euler defect without isolating a cause.

**Comparison with W3's law** (`ww1/W3/margin.md`, md5 68db8b13, CITED-READ): W3 fits ln λ_min = -9.1 L e^{2L} + c
on [0.36, 1.0] (max residual 1.5) and shows every quadratic fit is refuted by the certified upper bounds beyond L = 1.2.
This memo's quadratic fit (section 5) is local to [0.10, 0.675] and is not proposed as a law; W3's form with c = -1.5
reproduces this memo's values to within 1.2 in ln λ at L = 0.3466, 0.5, 0.675 (-6.6 vs -7.8; -13.9 vs -13.9; -26.3 vs
-25.2), consistent with their residual. The local rates in section 5 (15 → 95 over [0.125, 0.66]) are the derivative of
such a law (9.1 e^{2L}(1 + 2L) = 16 at L = 0.1, 86 at L = 0.66).

## 10. KT-WW1 v2: certified upper bounds for zeta's lambda_min(L) (item 5a) and the gate-0 ladder reproduced (T16)

Pre-edit copies: `out/crossings_pre_v2.md` (5192ba33, before addendum 1's T12 edits), `out/crossings_pre_v3.md` (79b2715d, the
state on which this section was first appended; bb's version of record), `out/crossings_pre_v4.md` (18be304f, before the
small-L fix), `out/crossings_pre_v5.md` (91f3a1cc, before the W1-3..W1-5 revision: directed rounding of the bound column), `out/crossings_pre_v6.md` (c0fcd3ff, before the table reformat with full exponents), `out/crossings_pre_v7.md` (8821ba78,
before the W1-6 fix: the "log 2 / 2" row relabelled 0.3466 and a certified row at L = 0.346573 added; its arb vector is
`out/zeta_arb/L0.346573_N96_p768.json`, its JSON row the last entry of `cert_zeta.json`). Scripts `out/zeta_arbvec.py` (gate0's
`weil_arb.WeilForm`, imported read-only, run at N = 96, 768 bits, on this memo's grid; the arb eigenvector is saved),
`out/cert_zeta.py` (certification of those vectors and of this memo's float N = 256 minimisers with `wcert2`, 2048 bits);
data `out/zeta_arb/*.json`, `out/cert_zeta.json`, `out/cert_zeta.txt`. BLAS pinned (shell-level) throughout.

**What is certified.** For each grid L, an explicit g (exact dyadic Legendre coefficients) with a CERTIFIED enclosure of
Q_L^ζ(g)/‖g‖²; its upper end is a rigorous upper bound on lambda_min(L) = inf over all g supported in [-L, L], and hence on
any margin m(L) a candidate step may claim (KT-WW1 v2 item 5a: m(L) ≤ these numbers). Two witnesses per L: (a) the gate-0
engine's N = 96 eigenvector; (b) this memo's N = 256 float minimiser where float64 resolves it (0.275 ≤ L ≤ 0.675; see below for L ≤ 0.25). The
binding bound is the smaller. All enclosure radii of the certified entries are ≤ 1e-30 relative, except the N = 256 witness
at L = 0.275 (±4e-11 absolute, the onset of the small-window precision loss described next; its upper end is still a valid
bound and is what the last column uses).
**Not certified**: the N = 256 witnesses at L ≤ 0.25 (polynomial degree 509 on a window of length ≤ 0.5): the kernel-moment
recurrence of `wcert2` loses its precision there (relative radius 0.3 at r = 509 for X = 0.1, independent of the assembly
precision, tried to 12288 bits; the moments to r = 60 are fine at 1e-239) and the enclosure is useless (radius 1e+8 … 1e+351).
These rows carry "n/c"; the binding bound at those L is the N = 96 vector's, which IS certified, so item 5a is covered at
every grid point. Fixing the small-X moment path (higher internal precision or incomplete-gamma evaluation) is left open.

| L | gate-0 engine λ_min (N = 96, its enclosure, midpoint digits) | CERTIFIED Q(g)/‖g‖², g = that vector (midpoint digits) | float N = 256 | CERTIFIED, N = 256 witness (midpoint digits) | **CERTIFIED λ_min(L) ≤ (upper end of the ball, rounded UP to 7 digits)** |
|---|---|---|---|---|---|
| 0.05 | 9.8253237415016598303e-1 | 9.8253237415016598303e-1 | 9.825320e-01 | n/c | **9.825324e-1** |
| 0.075 | 6.6105156530183410648e-1 | 6.6105156530183410648e-1 | 6.610512e-01 | n/c | **6.610516e-1** |
| 0.1 | 4.5708353853544776176e-1 (§2: 4.5708e-1) | 4.5708353853544776176e-1 | 4.570832e-01 | n/c | **4.570836e-1** |
| 0.125 | 3.1734134562394389143e-1 | 3.1734134562394389143e-1 | 3.173411e-01 | n/c | **3.173414e-1** |
| 0.15 | 2.1804759459752693024e-1 | 2.1804759459752693024e-1 | 2.180473e-01 | n/c | **2.180476e-1** |
| 0.175 | 1.4646628916983486573e-1 | 1.4646628916983486573e-1 | 1.464661e-01 | n/c | **1.464663e-1** |
| 0.2 | 9.4929382688454379369e-2 | 9.4929382688454379369e-2 | 9.492920e-02 | n/c | **9.492939e-2** |
| 0.225 | 5.8407623810401512251e-2 | 5.8407623810401512251e-2 | 5.840748e-02 | n/c | **5.840763e-2** |
| 0.25 | 3.3361031811625108776e-2 | 3.3361031811625108776e-2 | 3.336092e-02 | n/c | **3.336104e-2** |
| 0.275 | 1.7128728680671345814e-2 | 1.7128728680671345814e-2 | 1.712865e-02 | 1.7128658500000000000e-2 (±4e-11) | **1.712866e-2** |
| 0.3 | 7.5715194015206623096e-3 (§2: 7.5715e-3) | 7.5715194015206623096e-3 | 7.571474e-03 | 7.5714770594806111948e-3 | **7.571478e-3** |
| 0.325 | 2.8427293620624990475e-3 | 2.8427293620624990475e-3 | 2.842708e-03 | 2.8427097365449539935e-3 | **2.842710e-3** |
| 0.34 | 1.6091012708558814273e-3 (§2: 1.6091e-3) | 1.6091012708558814273e-3 | 1.609091e-03 | 1.6090918080683136518e-3 | **1.609092e-3** |
| 0.346573 (< log 2/2 = 0.34657359…; by nesting this bounds λ_min(log 2/2)) | 1.3293260367242738819e-3 | 1.3293260367242738819e-3 | 1.329320e-03 | 1.3293200013993929570e-3 | **1.329321e-3** |
| 0.3466 (NOT log 2/2: 2.6e-5 above it; does not bound λ_min(log 2/2)) | 1.3283240903005359433e-3 | 1.3283240903005359433e-3 | 1.328322e-03 | 1.3283225068626500546e-3 | **1.328323e-3** |
| 0.35 | 1.1935890921127486502e-3 | 1.1935890921127486502e-3 | 1.193547e-03 | 1.1935466791262651692e-3 | **1.193547e-3** |
| 0.36 | 8.4958296832300432234e-4 (§2: 8.4958e-4) | 8.4958296832300432234e-4 | 8.494984e-04 | 8.4949902485756859524e-4 | **8.494991e-4** |
| 0.375 | 4.9236299681247313173e-4 | 4.9236299681247313173e-4 | 4.922758e-04 | 4.9227660494621724941e-4 | **4.922767e-4** |
| 0.4 | 1.8133629258992464448e-4 (§2: 1.8134e-4) | 1.8133629258992464448e-4 | 1.812795e-04 | 1.8127972396142816244e-4 | **1.812798e-4** |
| 0.425 | 5.8539863187398301393e-5 | 5.8539863187398301393e-5 | 5.851286e-05 | 5.8512820304763233076e-5 | **5.851283e-5** |
| 0.45 | 1.6162655369490406437e-5 | 1.6162655369490406437e-5 | 1.615220e-05 | 1.6152246053686551038e-5 | **1.615225e-5** (KWin2 floor 4.5e-6 below ✓) |
| 0.475 | 3.8636673283865341531e-6 | 3.8636673283865341531e-6 | 3.860517e-06 | 3.8605256349262271639e-6 | **3.860526e-6** |
| 0.5 | 9.3422756678432292949e-7 (§2: 9.3423e-7) | 9.3422756678432292949e-7 | 9.334133e-07 | 9.3341641148605792907e-7 | **9.334165e-7** (KWin2 floor 3.5e-7 below ✓) |
| 0.525 | 2.7164700554111050423e-7 | 2.7164700554111050423e-7 | 2.713921e-07 | 2.7139312045836606346e-7 | **2.713932e-7** |
| 0.55 | 5.3115697469073981066e-8 (§2: 5.3116e-8) | 5.3115697469073981066e-8 | 5.305388e-08 | 5.3053772447427148109e-8 | **5.305378e-8** |
| 0.575 | 9.6934455140915272755e-9 | 9.6934455140915272755e-9 | 9.670999e-09 | 9.6711237427084636914e-9 | **9.671124e-9** |
| 0.6 | 1.6078026096271138922e-9 (§2: 1.6078e-9) | 1.6078026096271138922e-9 | 1.602762e-09 | 1.6028727099871879704e-9 | **1.602873e-9** |
| 0.625 | 2.7273832013649404774e-10 | 2.7273832013649404774e-10 | 2.717430e-10 | 2.7185080092967081904e-10 | **2.718509e-10** |
| 0.65 | 3.9624573053304744210e-11 | 3.9624573053304744210e-11 | 3.930812e-11 | 3.9413265847381023481e-11 | **3.941327e-11** |
| 0.675 | 3.7774276757771413376e-12 | 3.7774276757771413376e-12 | 3.644023e-12 | 3.7503535228425582379e-12 | **3.750354e-12** |
| 0.7 | 4.1844044733074195240e-13 | 4.1844044733074195240e-13 | — | — | **4.184405e-13** |
| 0.725 | 4.9656161444922596228e-14 | 4.9656161444922596228e-14 | — | — | **4.965617e-14** |
| 0.75 | 3.6736238046135938313e-15 | 3.6736238046135938313e-15 | — | — | **3.673624e-15** |
| 0.775 | 2.5826611425426626020e-16 | 2.5826611425426626020e-16 | — | — | **2.582662e-16** |
| 0.8 | 1.6559596369227392018e-17 (§2: 1.6560e-17) | 1.6559596369227392018e-17 | — | — | **1.655960e-17** |
| 0.825 | 8.1195792500346976962e-19 | 8.1195792500346976962e-19 | — | — | **8.119580e-19** |
| 0.85 | 4.2856096759177095501e-20 (§2: 4.2856e-20) | 4.2856096759177095501e-20 | — | — | **4.285610e-20** |
| 0.875 | 1.6363654077465786580e-21 | 1.6363654077465786580e-21 | — | — | **1.636366e-21** |
| 0.9 | 4.2322097260621748625e-23 | 4.2322097260621748625e-23 | — | — | **4.232210e-23** |
| 0.925 | 1.2994582512352234507e-24 | 1.2994582512352234507e-24 | — | — | **1.299459e-24** |
| 0.95 | 2.6438292164193328669e-26 | 2.6438292164193328669e-26 | — | — | **2.643830e-26** |
| 0.975 | 5.0145720051173215908e-28 | 5.0145720051173215908e-28 | — | — | **5.014573e-28** |
| 1 | 6.2827755634553563570e-30 (§2: 6.2828e-30) | 6.2827755634553563570e-30 | — | — | **6.282776e-30** |

(All 42 grid points are listed, plus the L = 0.346573 row added for W1-6; the row formerly labelled "log 2 / 2" was
computed at L = 0.3466 and is now labelled so. The last column is the only one to quote as a bound: it is the upper end of the certified
ball rounded UP (directed rounding, `cert_zeta.json` field `certified_upper_bound_7sig_roundup`); the midpoint columns are
for comparison with gate0's digits and are rounded to nearest. The float N = 256 value at 0.675, 3.644e-12, is below its own
certified quotient 3.750e-12 by the float noise 1e-13; the certified number is the one to use.)

**T16, gate-0 §2 reproduced at L ≤ 1.** Every N = 96 Legendre value of `weil_ladder.md` §2 (0.10, 0.30, 0.34, 0.36, 0.40,
0.50, 0.55, 0.60, 0.80, 0.85, 1.00) is reproduced by re-running that engine on this memo's grid (column 2), and — the
independent check — **the certified Rayleigh quotient of each of its eigenvectors, computed by this memo's exact-witness
engine (no shared code beyond the class definition; enclosed moments instead of gate0's unenclosed Gauss quadrature),
agrees with gate0's eigenvalue enclosure to every printed digit (20+) at all 42 grid points, down to 6.2827755634553563570e-30
at L = 1.0.** What this certifies is one-sided: each gate0 value is the Rayleigh quotient of an explicit g, hence a rigorous
UPPER bound on λ_min(L), and gate0's printed digits are those quotients. It does not certify gate0's two-sided enclosure
(that the value is the class MINIMUM): gate0's eigenvalue enclosure rests on a matrix whose quadrature was not enclosed, and
nothing here re-derives the matrix. The
N = 256 class lowers the bound by 0.1 % (L ≤ 0.5) to 1-3 % (0.6-0.675), as expected for a larger class; the
difference is the N-convergence gate0 reported ("conv." to 20 %).

**Use for KT-WW1 v2.** A candidate step's margin must satisfy m(L) ≤ the last column at every L in [0.05, 1.0]; in
particular m(1/2) ≤ 9.334165e-7, **m(log 2 / 2) ≤ 1.329321e-3** (from the row L = 0.346573, whose window is contained in
[-log 2/2, log 2/2]; windows nest, so λ_min is non-increasing in L and a bound at a larger L — such as the row at 0.3466, which
is 2.6e-5 ABOVE log 2/2 — bounds nothing at log 2/2: W1-6), m(1) ≤ 6.282776e-30 (last column). Beyond L = 1 the only
certified data are gate0's class values (upper bounds, CITED-READ) at 1.2, 1.5, 2.0; W3's fitted law ln λ ≈ -9.1 L e^{2L} + c
is COMPUTED on [0.36, 1.0] and CONJECTURED as a law beyond — it is a description, not a bound. These numbers are upper bounds
on the infimum over ALL g; the proved lower bounds remain KWin's and KWin2's (2L ≤ 1).
