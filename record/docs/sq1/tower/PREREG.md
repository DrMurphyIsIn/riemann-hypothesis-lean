# SQ-1 track tower: pre-registration (2026-11-05, before any computation)

conjecture1_proved = False. RULES.md 22f84669 and PLAN.md 1dad7f4f bind. Nothing below is progress on RH.

## Candidate under test
The modular tower X_0(N) (Katz–Mazur regular model over Z), horizontal configuration = Hecke translates T_m x̂ of one
class x̂ in the arithmetic Chow group (Menares 0911.0546, CITED-READ: Thm 4.5 (T̂_l self-adjoint, commutative algebra),
Thm 4.16 (ĈH^num_R(N) = Eis ⊥ J, J ≅ J_0(N)(Q) ⊗ R as Hecke modules), Cor 4.11(2) (⟨i_∞x, i_∞y⟩ = −⟨x,y⟩_NT)).
Window labels m ≤ K with (m, N) = 1; the normalised Gram

  G_N(m,n) := tr(T_m T_n | S_2(Γ_0(N))) / (g_N √(mn)),   g_N = dim S_2(Γ_0(N)),

which is the J-part Gram for the weights h_f = 1 (equivalently the H^1-part of the intersection of the correspondences
T_m, T_n on X_0(N) × X_0(N)), exact integers from PARI mfheckemat. Target: Weil's unsmeared graph Gram off the diagonal,
T(m,n) = Λ(n/m)(n/m)^{-1/2} if n/m or m/n is a prime power, 0 otherwise (the Borger Δ-row of twoleg/A §4.6; the
M1 identity −⟨D_g, D_g⟩ = R(g)), and the smeared harness Gram R_K = Q − Q_pole of twoleg/C/harness.py on the W2 family
N1-12 (K = 12, s = 0.04) for the worlds ζ, DH; and W's zero-side Gram from Arb-bracketed zeros of ξ_W.

## Predictions (what would falsify each is stated)
P1 (Plancherel limit, PROVED-sketch from the Eichler–Selberg trace formula, weight 2: g_N^{-1} tr T_k → [k = □]):
   G_N(m,n) → L(m,n) := Σ_{d | (m,n), mn/d² = □} d/√(mn) as N → ∞ over primes, with |G_N(m,n) − L(m,n)| ≤ C_K / N.
   Falsified if N·max_{m,n≤K} |G_N − L| is unbounded on the tested primes (N up to ~2000), or if the limit is not L.
P2 (support/sign mismatch, the decisive test): G_N(1,p) → 0 for every prime p ≤ K while T(1,p) = (log p)/√p > 0, and
   G_N(1,4) → +1/2 while the Arakelov sign of the J-part is −NT, i.e. the Arakelov entry → −1/2 against T(1,4) = (log 2)/2 > 0.
   Falsified if |G_N(1,2)| stays above 0.05 for N ≥ 500, or if the Arb-certified Weil entries have other signs.
P3 (Lemma H, PROVED in MEMO.md §2 before the run; exact, no numerics needed): for ANY level N, ANY class x̂, ANY weights,
   the Gram ⟨T̂_m x̂, T̂_n x̂⟩ satisfies G(m,n) = Σ_{d|(m,n)} d·G(1, mn/d²) ((mn, N) = 1), and no such Gram equals
   c·T(m,n) on the labels {1, 2, 4, 8} for any c ≠ 0; hence no sequence c_N and no configuration of Hecke-translate type
   has c_N·Gram_N → T on a window containing {1,2,4,8}. The numerics only ILLUSTRATE this; they cannot falsify it.
   What would falsify the lemma: an error in the four-line proof (bb).
P4 (calibration, closure rule (i)–(v)): G_N is an invariant of X_0(N) and takes no world as input, so its distance to the
   target Grams of ζ, DH and W is O(1) and world-blind: it is UNDEFINED on DH and on W (Amendment F6 "fails = undefined"),
   so it cannot pass (i) or (iii). Prediction: the three distances ‖G_N − target‖ differ by less than the distance itself
   at every N tested, and none tends to 0. Falsified if the ζ-distance tends to 0 while the DH/W ones do not.
P5 (GZ-weighted variant, exploratory, N ∈ {11, 37, 67, 89}, D = −7 Heegner): the Gram Σ_f h_f λ_f(m)λ_f(n) with
   h_f = L'(f/K, 1)/(f, f) (GZ main theorem, up to the common constant) is PSD of rank ≤ g_N and obeys the Hecke relation
   of P3 to working precision. No prediction about its entries beyond P3.

## What is posited vs forced (KT1), stated before the run
Forced (theorems at every finite level): Hodge index (Faltings–Hriljac), self-adjointness and the Hecke relations, the
finite part of CM/Hecke intersections from ideal data (Gross–Zagier singular moduli; He–Zhu local densities), the
Eisenstein eigenline T_l ↦ l+1. Posited (and shown impossible by P3): any identification Gram_N → R.

Script: scripts/tower_hecke.gp (PARI, exact traces), scripts/tower_window.py (flint venv, Arb for every real number
in a claim). At most 1 worker; expected cost < 0.2 CPU-h.
