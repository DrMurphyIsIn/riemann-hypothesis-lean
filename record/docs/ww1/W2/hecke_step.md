# WW-1 track W2: the Hecke step (propagating Weil positivity from window L to window L + δ)

Date 2026-10-17. Round WW-1 (brief ww1/PLAN.md, md5 680e31ab6d4c647b18ed7ed01b8bbf03, read to EOF; CORE.md
v2026-10-15.11). Agent ww1-W2 (Fable 5.1). AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on
RH. Scripts and outputs: ww1/W2/out/ (w2_nested.py engine, w2_run.py driver, run_grid.sh / run_fakes.sh /
run_rest.sh, make_tables.py, e_remainder.py; one nested_<tag>_<obj>_L<L>_d<δ>_g<γ>.json per point; grid_*.log). Read
this session: PLAN.md; CORE.md; hodge1/{PLAN, gates/gate0, A, B, C, D}; PFSemibounded.lean (theorems); krein_filter memo;
ff1/A, ff1/B; gate0 weil_ladder.md, dh_diagnostic.md and engines; gate7/g7_local_stars.md (the explorer's "short windows
as local pieces", at the lead's request); W1/out (wobjects.py, wf64.py, scan_summary.csv at 13:16); W3/margin.md (md5
a46dfcb1, 450 lines, unreviewed); WEIL_POSITIVITY_SEARCH :400–425 and ONE_PRIME_WINDOW :130–140 in [Arda checkout]; the
literature in §8.

Labels: PROVED (argument written here or in a READ source) / COMPUTED (script in out/, number final) / CITED-READ / CITED-ABS
/ FROM MEMORY / CONJECTURED.

## 0. Verdict in one paragraph

No inductive step passes KT-WW1 items 1–3 on paper, and under KT-WW1 v2 (PLAN.md Addendum 2, in force) no candidate
passes the stop-rule screen, items 0, 1, 2, 3 and 6, on paper (§6b): the stop rule fires for this track. Eight candidate
steps were written as explicit statements and run against the items (§6 for v1, §6b for v2). Every κ, tolerance and
norm quoted below is COMPUTED and unreviewed (bb verified Lemmas 1–2, the S_C(L) bound, the ‖B_pole‖ closed form and the
E statements of §4; the engines are to be re-run by referees). Route (a): the Hecke operators T_n are
diagonal on the zero side and have no closed action on the arithmetic side (the shifted comb is not a comb); the one
window-to-window identity the Euler product gives, Λ ⋆ 1 = log, i.e. Λ(n) = log n − Σ_{d|n, d<n} Λ(d) with step
δ = (log 2)/2, is exact and is not an inequality. Route (b): POS(L + δ) ⇔ POS(L) ∧ κ(L, δ) ≤ 1 with
κ = ‖Q_L^{−1/2} B D^{−1/2}‖ is PROVED and exact; the computed κ for ζ is 0.993, 0.9973, 0.99970, 0.99993, 0.999985,
1 − 7e−8 at L = 0.45 … 0.85 while its arch / pole / comb parts are each ≈ 0.5/√(m(L) m_D) = 10² … 10⁹; the comb enters as
data (item 3) and "κ ≤ 1" is the conclusion (item 6). Route (c): the C-shifted Schur step holds on ζ at C = 1 for every
L ≤ 0.85 computed but cannot be uniform in L, because the even pole cross block is exactly rank one with norm
2√((L + sinh L)(δ + sinh(L+δ) − sinh L)) ≈ e^L √δ (PROVED, matches to all digits), and absorbing it leaves the odd
pole–comb cross cancellation, whose uniform-in-L bound forces the Chebyshev remainder E to be bounded in the WEAK sense,
against the boundary cross-correlations — E itself is unbounded unconditionally (under RH, E = −R(x)/√x + O(1) with
R/√x = Ω±(log log log x), Littlewood; if RH fails, E grows like a power), and it is that smoothed statement that is
RH-strength (bb's W2-1, accepted); bb's explicit
−C(L) version is a true theorem (Q_{L+δ} ≥ −C − ‖B_{L,δ}‖) that never beats the trivial bound. Against W3's bar (relative
cancellation exp(−9.1 L e^{2L}) inside FLUCT_L from multiplicativity alone) every candidate here is either a relabelling
(it carries the exact cancellation by assumption) or loses O(1) per step. What is PROVED and new is the structure (§1):
the inner block of Q_{L+δ} is exactly Q_L; the boundary sector is two prime-free windows of half-width δ/2 coupled across
lags [2L, 2L + 2δ] by dE, E(u) = 4 sinh(u/2) − Ψ(u) the Chebyshev remainder in the √x normalisation; a newly entering
prime power is unconstrained at entry (COMPUTED tolerance ±O(1) … ±O(10)), and the window pins every interior atom to a
relative tolerance that tracks m(L+δ): 1e−4 (L = 0.45), 1e−11 … 1e−13 (0.70), 1e−16 (0.85). Fakes: DH, EP5, EPQ2 run
through the same machinery and go indefinite consistently with W1's CERTIFIED brackets (EPQ2 ≤ 0.4139: my window 0.43
indefinite; EP5 ≤ 1.4939: window 1.50 indefinite, 1.35 positive; DH ≤ 1.75 with onset 1.710–1.715: positive through
window 1.05 unmodulated and through 1.84 in the K = 48 modulated class, indefinite at 1.90 — a class-dependent upper
bound), but at the conclusion "κ ≤ 1", not at an axiom; their cross blocks show no cancellation (parts O(1)): the knife
edge is ζ's low-spectrum gap, not an Euler-product signature. bb's T3/T7/T12–T15 are folded in: the step acts on the
boundary sector where the OLD primes act (T7; "the new prime term" is the wrong object), the Schur hypothesis is the
conclusion (T14), route (a) only makes sense in block form (T15), the explicit −C(L) shape is declared on the full class
with base KWin2 (T3) and never beats the trivial bound, and under T13 the only EP-using identity (Λ ⋆ 1 = log) is vacuous
as a property test (it is the whole comb) while every bound-type step fails DH early (EP-separating, not detection).

## 1. Setting, and what is PROVED about the block structure

Notation. g ∈ L²[−L, L] (complex; the IsWeilTest regularity is irrelevant for inequalities between quadratic forms on
finite-dimensional truncations), f = g ⋆ g̃, f_e(u) = Re f(u), ‖g‖² = f(0).

    Q_L(g) := Re W(f) = A_L(g) + P_L(g) − Π_L(g),
    A_L(g) = f(0)[ψ(1/4) − log π + ∫_{2L}^∞ K] + ∫_0^{2L} (f(0) − f_e(u)) K(u) du,   K(u) = 2e^{−u/2}/(1 − e^{−2u}),
    P_L(g) = 4 ∫_0^{2L} f_e(u) cosh(u/2) du = 2(∫ g cosh(x/2))² − 2(∫ g sinh(x/2))²   (real g),
    Π_L(g) = 2 Σ_{log n < 2L} Λ(n) n^{−1/2} f_e(log n).

(ladder convention, gate0/weil_arb.py = RHDefs WeilExplicit.weilForm ∘ autocorr; validated against three ladder anchors
and W1's scan, §5.) m(L) := inf Q_L(g)/‖g‖²; POS(L) :⇔ m(L) ≥ 0. m(L) is non-increasing in L (nested spaces; PROVED,
trivial) and attained (Bombieri 2000 Thm 3, CITED-READ; his Thm 5: the even and odd infima are continuous decreasing
functions of the interval).

**Lemma 1 (block form; PROVED).** For δ > 0 and L²[−L−δ, L+δ] = L²(J_−) ⊕ L²[−L, L] ⊕ L²(J_+), J_± = ±[L, L+δ]:
    Q_{L+δ} = [[A, B], [B*, D]],   A = Q_L exactly,
D the form on the two strips, B the cross block. *Proof.* W is a translation-invariant functional of f; for g supported in
[−L, L], f_e(u) = 0 for u ≥ 2L, so the arch integral over [2L, 2L+2δ] and the atoms with log n ≥ 2L vanish on the inner
block, and f(0)∫_{2L+2δ}^∞ K + ∫_{2L}^{2L+2δ} f(0)K = f(0)∫_{2L}^∞ K. ∎ (COMPUTED: the inner block's λ_min reproduces the
ladder's/HODGE-1's m(L) to 4 digits at every grid point: 1.621e−5 at L = 0.45, 9.377e−7 at 0.50, 5.25e−20 at 0.85.)

**Lemma 2 (Schur criterion; PROVED, standard).** If A > 0: Q_{L+δ} ≥ 0 ⇔ S := D − B* A^{−1} B ≥ 0; if also D > 0,
⇔ κ := ‖A^{−1/2} B D^{−1/2}‖ ≤ 1. The bottom eigenvector v of A ("knife edge") contributes ke := ‖D^{−1/2}B*v‖²/m(L) ≤ κ².
No locality is claimed: the explorer's gate-7 result (g7_local_stars.md A2, B2, B3, CITED-READ) that cross blocks between
cells do not decay with separation (0.56–1.30 up to 2L; the coupling is the Fourier transform of the zero measure, the pole
and prime parts grow like e^{d/2} and cancel in mean, the arch part decays like e^{−d/2}) is exactly what B and the
cross-strip part of D carry here, and B3's two-cell Schur test at total length 1 ("‖E‖ = 1 − 3.2e−6; normalised arch, pole
and prime cross blocks each 9–35, cancelling to 1 − 1e−6") is the L = 0.5 instance of §3's κ. This memo extends it to the
inner-window/boundary-strip split, to a ladder in L, to the knife-edge share, to the fakes, and to the tolerance law.

**Lemma 3 (the boundary sector; PROVED).** For w = w_+ + w_−, w_± ∈ L²(J_±), and 2δ < log 2,
    D(w) = Q^{pf}_{δ/2}(w_+) + Q^{pf}_{δ/2}(w_−) + 2 ∫_{2L}^{2L+2δ} (w_+ ⋆ w̃_−)(u) [2 cosh(u/2) − K(u)] du
           − 2 Σ_{2L ≤ log n < 2L+2δ} Λ(n) n^{−1/2} (w_+ ⋆ w̃_−)(log n),
with Q^{pf}_{δ/2} the Weil form of a PRIME-FREE window of half-width δ/2 (translation invariance; no atom has log n < 2δ),
kernel-checked positive (KWin_Bridge) with margin 0.457 at δ/2 = 0.1 (ladder). The cross-strip coupling is the only place
the NEW atoms enter D, and it is ∫ (w_+ ⋆ w̃_−) d(E − ∫K), with
    E(u) := 4 sinh(u/2) − Ψ(u),   Ψ(u) := Σ_{n ≤ e^u} Λ(n) n^{−1/2},
the Chebyshev remainder in the √x normalisation (E = O(u²) ⇐ RH; E = o(e^{εu}) ∀ε ⇔ RH; E is UNBOUNDED unconditionally,
Ω±(log log log x) in the √x normalisation under RH by Littlewood; unconditionally explicit and computable). This is W3's POLE = MEAN + MFORM identity read on the lag axis (W3 §1, CITED-READ; MEAN = the e^{|u|/2} half
of the pole, FLUCT = PR − MEAN = the Mellin transform of ψ(x) − x). ∎  For DH: no pole, E_DH = −Ψ_DH (pure fluctuation).
COMPUTED (e_remainder.py, Table E): the cancellation is asymptotic — on [2L, 2L+0.1] main-term and comb increments are
15.2 vs 15.7 (L = 5), 41.4 vs 41.2 (L = 6) with sup|ΔE| ≤ 0.85 — while at L ≤ 2 a single entering atom dominates
(cross-strip block of D at L = 0.65: pole 0.12, arch 0.03, atom 4: 0.34, total 0.33). On the grid m_D ≈ 1.5 (ζ, δ = 0.05),
3.1 (DH), 5–6 (EP5/EPQ2): D > 0 is never in doubt there; the step's difficulty sits entirely in κ.

**Lemma 4 (entry of a new atom; PROVED).** If 2L ≤ log n < 2L + 2δ the atom couples only w_+ to w_−, with
|2Λ(n)n^{−1/2} f_e(log n)| ≤ Λ(n) n^{−1/2} ‖w 1_{strips}‖² (HODGE-1 claim 1 generalised), and the overlap strip has length
2L + 2δ − log n → 0 at entry. So an entering atom has no influence and no constraint at entry. COMPUTED tolerances at
entry (Table A/B): prime 2 at L = 0.30 → 0.35: weight may be scaled by any factor in (1 − 6.2, 1 + 4.8); prime 3 at
0.50 → 0.55: (1 − 8.5, 1 + 7.3); 4 at 0.65 → 0.70: (1 − 0.73, 1 + 0.50); 5 at 0.78 → 0.81: (1 − 0.21, 1 + 0.15). The
step's content is never the new prime; it is the old primes seen with more room (W1's ladder: "a new prime contributes
exactly 0 at entry").

## 2. Route (a): Hecke operators on window functions

bb's T15 (CITED-READ) is accepted and is the frame of this section: compressed shifts do not compose
(P τ_a P τ_{−a} P ≠ P), so T_m T_n = T_{mn} fails for window operators, and the new prime term at L + δ vanishes on the
domain of Q_L (RvMBridge31.primeSide_autocorr_eq_zero), so "controllable by Q_L" only makes sense in the block form of
Lemma 1, i.e. as route (b); the Krein addendum (b) ([auditor's tree]/krein_filter/ :85–100, CITED-READ: Hecke stability of any
positive subspace is automatic, so it carries no information about positions) is the same fact from the zero side. The
candidates below are therefore stated in block form and only the first keeps the literal Hecke shape.

Facts (PROVED unless marked).
(i) T_n := n^{−1/2}(τ_{log n} + τ_{−log n}); Π_L(g) = Σ_{log n<2L} Λ(n)⟨g, T_n g⟩; T_{p^k} maps L²[−L, L] into
    L²[−L − k log p, L + k log p]: the natural "Hecke step" has δ = log p.
(ii) Local self-similarity (the Euler factor (1 − p^{−s})^{−1}): for μ_p := Σ_{k≥1} log p · p^{−k/2} δ_{k log p},
    τ_{log p} μ_p = p^{1/2}(μ_p − log p · p^{−1/2} δ_{log p}). Equivalently (HODGE-1 A Identity 1, all p):
    −Σ_k 2 log p p^{−k/2} f_e(k log p) = log p[‖g‖² − (1 − 1/p)‖η_p g‖²], η_p := Σ_{k≥0} p^{−k/2}τ_{k log p} (multiplier
    L_p(1/2 + it)). Each local term is a norm minus a constant; different primes do not couple.
(iii) Zero side: T_n acts by 2n^{−1/2} cos(γ log n) — diagonal. The full Hecke sum E = Σ_n n^{−1/2}τ_{log n} (multiplier
    ζ(1/2 − it)) has range in the radical of the Weil form (Connes–Consani 2106.01715 §3, CITED-READ); it diverges on L².
(iv) τ_{log p}(Σ_n Λ(n)n^{−1/2}δ_{log n}) has atoms at log(np), prime-power positions only for n = p^k: the shifts do not
    generate a closed algebra on the arithmetic side. (Krein filter §(b): Hecke stability of any positive subspace is
    automatic and carries no information — the same fact from the zero side.)

**S_a (Hecke-eigenvalue step).** "POS(L) ⇒ Q_{L+log p}(T_p g) ≥ 0 for g ∈ L²[−L, L]." Item 1 ✓. Item 2 ✗: the only proof
is Q(T_p g) = Σ_ρ |λ_p(ρ)|² |Φ_g(ρ)|² with ρ on the line; unconditionally Q(T_p g) = (2/p)Q(g) + 2p^{−1} Re W(τ_{2 log p} f)
and the second term is W against off-comb atoms (iv), uncontrolled by POS(L). Item 6 ✗: the conclusion covers the range
of T_p, not L²[−L − log p, L + log p]. DH: not reached. **DEAD.**

**S_a′ (new atoms dominated by the strips).** "Σ_{new n} Λ(n)n^{−1/2} ≤ m_pf(δ/2)." Items 1–3 ✓ (Λ ≥ 0 and the support
are the named inputs). Item 5 ✗: the new atoms' total weight is Ψ(2L+2δ) − Ψ(2L) ≈ 2δe^L (PNT; Table E: 0.63 at L = 0.5,
1.41 at 1.0, 10.9 at 3.0 for δ = 0.05) and exceeds any fixed m_pf(δ/2) once L ≳ 1: FALSE on ζ. It is also the wrong object
(bb's T7): the step acts on the boundary sector, where the OLD primes act through B (Lemma 1), and DH's crossing lies in
(½ log 29, ½ log 31) with c_DH(30) = 0, where neither ζ nor DH gains a coefficient; Table C shows the old-comb part of DH's
cross block (0.59, 0.86 at L = 1.70, 1.80) dominating the new one (0.11, 0.06). T13(i): the property used, Λ ≥ 0 with
prime-power support, is shared by TW's weights (Λ_TW(2) = 2.68 log 2 > 0 on the prime powers), whose window form is
CERTIFIED indefinite at 0.358 (W1), so data with this property and an indefinite Q occur: the property excludes nothing.
On DH (|b(n)|/√n of the same size) the bound fails at L ≈ 1, far below the certified L*_DH ≤ 1.75: loose, not detection.
**DEAD; survives as Lemma 4.**

**S_sieve (the Euler product as a recursion).** Λ ⋆ 1 = log (ζ·(−ζ′/ζ) = −ζ′, a ≡ 1) gives Λ(n) = log n − Σ_{d|n,d<n}Λ(d):
with δ = (log 2)/2 the new comb on (e^{2L}, 2e^{2L}] is an explicit function of the comb on [1, e^{2L}]. This is the one
window-to-window statement in which "Euler product with non-negative integer local data" is used at a named step and
separates ζ from DH (for DH, b ⋆ a_DH = a_DH·log with a_DH periodic of both signs: no Λ ≥ 0, no prime-power support, and
the recursion has different coefficients — it fails on DH at its FIRST use, at every L, which is bb's conflict with the
contrarian's "must pass on DH to 1.75"). Items 2–3 ✓; item 1 ✗: it is an identity, not an inequality — POS(L) is an
inequality about window-tested partial sums of Λ, and the recursion needs the divisor sums Σ_{d|n}Λ(d) of individual n,
which partial sums do not control (the elementary form of the parity obstruction). T13(i): the property it uses, a ≡ 1
(Λ ⋆ 1 = log), determines the weight vector completely, so "data with this property but an indefinite Q" is ζ itself if
RH fails — the property is the whole comb, and the test is vacuous in bb's sense (C7); W1's perturbed-ζ controls
(Λ(2)(1 + ε), crossings at L = 0.438, 0.500, 0.575, 0.638 for ε = 10^{−2}, 10^{−4}, 10^{−6}, 10^{−8}) violate it at ε ≠ 0
and are rejected at L = ½ log 2 regardless of where they cross — EP-separating, not detection. **Not a mechanism.** It
records the exact sense in which the Euler product is "inductive in L": the comb is a recursion with step (log 2)/2.

## 3. Route (b): the Schur complement of Q_{L+δ} over Q_L

**S_b.** "POS(L) ∧ D > 0 ∧ κ(L, δ) ≤ 1 ⇒ POS(L + δ)." PROVED (Lemma 2), exact, a relabelling: given POS(L) the third
hypothesis is equivalent to POS(L+δ) at the same window — bb's T14 exactly (REVIEW_KTWW1.md, md5 3130a3cd, CITED-READ);
per-window certificates of κ ≤ 1 are banking, not induction. On DH it passes at every window below DH's crossing and fails
at it, trivially: in the modulated class e^{−i85.70u}, K = 48 + 2×12 (Table C), κ_DH = 0.595 (L = 1.70 → 1.74), 0.823
(1.80 → 1.84), 12.8 with m_full = −0.213 (1.86 → 1.90), m_A < 0 at 1.90; this class-crossing (1.84, 1.90] is an upper bound
consistent with the ladder's K = 48 value 1.860 and is superseded as a crossing by gate 3's 1.710–1.715 (COMPUTED) and W1's
certified −7.17e−21 at 1.75 (T12): the Legendre class at K = 48 does not resolve the near-kernel direction that gate 3's
N = 192 does. ζ in the same class at 1.80 → 1.84: m_A = 6.9e−12, κ = 0.99981, parts 1.37/0.55/5.12/4.21. Items 3 ✗, 6 ✗.

**S_b′ (parts bound).** κ ≤ κ_arch + κ_pole + κ_prime. Items 1–2 ✓, item 3 ✗ (the comb is a list of atoms; Λ ≥ 0 and
the support are never used). COMPUTED (Table A): κ_part·√(m(L) m_D) ≈ 0.24–0.54 for every part at every L (the parts are
O(1) operators in the raw metric; the knife edge is the normalisation), so κ_arch/κ_pole/κ_prime = 71/97/27 (L = 0.45),
266/413/147 (0.50), 5.4e3/1.0e4/4.8e3 (0.60), 2.9e5/6.5e5/3.6e5 (0.70), 7e8/1.9e9/1.2e9 (0.85) against κ = 0.9932,
0.9973, 0.99970, 0.999985, 1 − 7e−8. The bound exceeds 1 at every ζ point from L = 0.30 on (item 5 ✗: it "kills" KWin2 at
L = 0.5). On DH the parts are 0.4–4.4 and the bound fails from L ≈ 0.7 (loose, not detection). **DEAD.**

**S_K (Krein / Carathéodory–Fejér form).** In a translation-invariant basis (the exactly-Toeplitz B-spline Gram of
hodge1/B/src/weil_form.py) the step L → L + h is one Toeplitz row and Lemma 2 reads: the next entry (the comb in
(e^{2L}, e^{2L+2h}] smoothed by the spline autocorrelation) must lie in the Carathéodory–Fejér interval [c_n − r_n,
c_n + r_n] fixed by the old data, c_n the Levinson predictor. This is the structure Connes–van Suijlekom use for the
minimiser (2511.23257 Cor. 1.1, Props 2.1–2.2, Thm 6.1 — positivity is a HYPOTHESIS there; CITED-READ) and Connes–Consani
for the Sonin compression (2006.13771 §6.2, CITED-READ). Items 1–2 ✓ (c_n, r_n explicit in the old data), 3 ✗, 6 ✗
(membership is the conclusion). Not built; its content on the Legendre class is the tolerance law of Table A: the window
pins each interior atom to a relative tolerance ≈ m(L+δ)/(weight × overlap) — 1e−4 at L = 0.45, 6e−5 at 0.50, 1e−11/1e−13
at 0.70, 2e−14/1e−16 at 0.78, 6e−17/1e−16 at 0.85 (the −/+ sides) — and does not pin an entering atom. **Not a
mechanism; the right coordinates for the barrier.**

**Where the Euler product would have to act in (b).** B = B_arch + ∫ (g_in ⋆ w̃) d(E − ∫K) exactly (Lemma 3's identity
holds on the cross block, lags in (0, 2L + δ)). So κ ≤ 1 is a statement about the PNT remainder E on [0, 2L + δ], tested
against cross-correlations of window functions, to relative precision 2√(m(L) m_D) ≈ exp(−9.1 L e^{2L}) (W3's law). The
Euler-product inequalities (Λ ≥ 0, prime-power support, Λ ⋆ 1 = log) fix E at O(1) relative precision; none reaches
e^{−cL e^{2L}}. (W3 §4 reaches the same wall from the archimedean side: no inequality A_L ≥ Φ(prime side) holds past
L_A = 0.3716, CERTIFIED ≤ 0.377.)

## 4. Route (c): the semibounded criterion

PFSemibounded.lean (main, #732; `rh_iff_poleFree_weil_semibounded`): RH ⇔ ∃C ∀ pole-free g, −C‖g‖² ≤ Re W(g ⋆ g̃). As a
TARGET it is RH restated (lead's note 3); scored here only as step shapes.

**S_c′ (C-shifted Schur step).** "Fix C > 0. If A + C ≥ 0, D + C ≥ 0 and ‖B_{L,δ}‖² ≤ C·λ_min(D + C), then Q_{L+δ} + C ≥ 0."
PROVED (Lemma 2 with A + C, D + C; crude bound κ_C ≤ ‖B‖/√(C λ_min(D + C))). Items 1 ✓, 3 ✗. COMPUTED (Table A): the
crude hypothesis HOLDS on ζ at C = 1 for every point L ≤ 0.85: ‖B‖ = 1.26 … 1.57 ≤ √(C λ_min(D+C)) = 1.57 … 1.68 (true
κ_1 = 0.42 … 0.51), so the step is a theorem on that range. It is not uniform in L, for a reason independent of the
zeros. **PROVED (exact):** in the even sector the pole cross block is the rank-one form 2(∫g_in cosh(x/2))(∫w cosh(y/2)), in
the odd sector −2(∫g_in sinh)(∫w sinh), so
    ‖B_pole‖ = 2‖cosh(·/2)‖_{L²[−L,L]}‖cosh(·/2)‖_{L²(J_+∪J_−)} = 2√((L + sinh L)(δ + sinh(L+δ) − sinh L)),
matching the computed norm to every printed digit (0.8146 at L = 0.70, δ = 0.05; 0.6613 for EP5 at L = 0.5), ≈ e^L√δ
(L + sinh L ~ e^L/2 and δ + sinh(L+δ) − sinh L ~ δe^L/2; bb's W2-2):
1.06 (L = 1), 1.57 (1.5), 2.34 (2), 5.43 (3), 34.9 (5). An atomic measure cannot cancel a smooth rank-one kernel in
L²-operator norm (it does so only against smooth tests, Lemma 3). So sup_L ‖B_{L,δ}‖ = ∞ for ζ regardless of RH and S_c′
FAILS item 5 for L ≳ 1.5 (it "kills" the positivity that RH predicts). On DH (no pole) ‖B‖ = 1.18 … 1.71 ≤ √(C(m_D+C)) =
2.0 through L = 0.90 (Table B); it will fail by the comb part's growth (0.22 → 1.03 from L = 0.55 to 0.90) before 1.75 —
loose, not detection. **DEAD as stated; true on a bounded range.**

**S_c″ (pole absorbed).** The even pole part is a POSITIVE rank-one form on the whole window (2(∫g_in cosh + ∫w cosh)²), so
it can be dropped from A, B, D in the even sector. The odd pole part is NEGATIVE, −2(∫g_in sinh + ∫w sinh)², cross norm
2‖sinh‖_in‖sinh‖_J ≈ e^L√δ as L → ∞: it must be cancelled by the odd comb cross block, i.e. the step needs
‖(B_pole − B_comb)|_odd‖ = ‖∫(g_in ⋆ w̃)_odd d(E − ∫K)‖ bounded uniformly in L. That forces E bounded only WEAKLY, against
the boundary cross-correlations (E itself is unbounded unconditionally: Ω±(log log log x) under RH, a power if RH fails);
the smoothed statement is the RH-strength one, since E = o(e^{εu}) ∀ε ⇔ RH; conversely an off-line zero β + iγ puts
2cosh((β−1/2)u)cos(γu)du
into dE and the cross block tested on g_in ≈ e^{iγx}1_{[−L,L]}, w ≈ e^{iγy}1_{J_+} grows like e^{(2β−1)L} (modulo the
zero-side convergence, RvMBridge5/6's setting). Item 2 ✗ (and 6). Route (c) thus isolates WHICH O(1) cancellation an
induction needs: the odd-sector pole–comb cancellation across the window boundary, uniformly in L — Weil's criterion in
the odd sector (Yoshida Prop. 1 per Suzuki §1.1, CITED-SECOND: odd-sector positivity already implies RH). **DEAD.**

**S_C(L) (bb's refinement, T3: an explicit −C(L) propagated without assuming the uniform bound).** Class and base window
declared: the FULL class, base KWin2 (2L ≤ 1, C(1/2) = 0); the RH content of the propagated bound is sup_L C(L) < ∞
(equivalently liminf m(L) > −∞), and uniform semiboundedness is RH in both the full and the pole-free class (T3,
PFSemibounded :258–305). PROVED (Schur with
C′ = C + ‖B‖: A + C′ ≥ ‖B‖ and (D + C′) − B*(A + C′)^{−1}B ≥ m_D + C′ − ‖B‖ ≥ 0): if Q_L ≥ −C‖·‖² and D ≥ 0 then
    Q_{L+δ} ≥ −(C + ‖B_{L,δ}‖_op)‖·‖².
Items 1 ✓, 2 ✓, 5 ✓, 6 ✓ (no RH anywhere), 3 ✗ (the comb is data), 4 ✗ (true for every object, so it fails no fake
anywhere). Its content: starting from C(0.5) = 0 (KWin2) with δ = 0.05, C(0.85) ≈ Σ‖B‖ ≈ 7 × 1.3 ≈ 9.4 (COMPUTED from
Table A), already worse than the trivial unconditional bound Q_L ≥ Ψ(0) − 2(sinh L − L) − ‖PR_L‖ ≈ −(5.37 + 0.21 + 1.5) =
−7.1 at L = 0.85 (W3: ‖PR_L‖ = 0.9 … 1.9 on [0.6, 1.0]); and asymptotically Σ_steps ‖B_pole‖ ≈ e^L/√(2δ) per the closed
form, against the trivial 4e^L/L. The arch part alone (‖B_arch‖ = 1.17 … 1.24 for every object and every L, δ in the
grid: the Hilbert-type kernel 1/(y − x) across the common boundary, δ-independent) costs ≥ 1.2 per step, so C(L) ≳ 1.2
(L − L_0)/δ for any δ: the explicit −C(L) step can never approach a uniform bound. **Legitimate, content-free.**

## 5. The numerical test (design and results)

**Design.** One nested basis per (L, δ, γ): orthonormal Legendre of degree < N_in on [−L, L] and < N_s on each strip, all
times e^{−iγu} (γ = 0; γ = 85.70 = DH's first off-line ordinate, the class in which the ladder found DH's L* = 1.860 at
K = 48). python-flint arb, 192–384 bits; quadrature checked by refinement. Per point: m_A = m(L), m_D, m_full =
λ_min(Q_{L+δ}), m_S, κ, κ_parts, ke, ‖B‖ and parts, κ_C (C = 0.01, 0.1, 1), the cross-strip block of D by part, and the
tolerances tol_new/tol_old := the interval of ε keeping Q_{L+δ} ≥ 0 when the new / old atoms are scaled by 1 + ε.
Objects: ζ, DH (own data), EP5, EPQ2 (W1's wobjects.py data; same engine); TW, Gdiv, H left to W1's engine (their Γ-data
are in wobjects.py; the test is the same driver with their atom lists). Validation (COMPUTED): single-piece λ_min
reproduces the ladder (ζ L = 0.3, N = 30: 7.5723625e−3 vs 7.5724e−3; DH L = 1, N = 48: 3.4657e−5 vs 3.44e−5 at N = 96)
and W1's scan (EP5 L = 0.5: 1.92126 vs 1.921; EPQ2 L = 0.3: 0.48030 vs 0.4802; EPQ2 negative at 0.45 as W1); the inner
block reproduces HODGE-1's even floor 1.62e−5 at L = 0.45 and the L = 0.5 floor 9.37e−7.

**Reading of the tables (§9, generated by make_tables.py; every number COMPUTED, Ritz values in the stated basis, not
enclosed; scale reminder, T12: ζ's margin is ≤ 2.3e−81 at L = 1.5 (W3 Thm W3.2), so every unmodulated ζ quantity beyond
L ≈ 1 is a statement about a form whose bottom is below any class resolution here).**
1. ζ: m(L) and m_full follow the ladder; κ rises monotonically to 1 (0.935 at L = 0.30, 1 − 7e−8 at 0.85); the knife-edge
   direction carries 32–67 % of κ² (ke), the rest is spread over the inner spectrum — the Schur complement is not a
   one-direction problem. m_S = λ_min(S) is 0.24 → 7e−7: the new sector's own margin shrinks like m(L+δ)/m(L)-weighted.
2. ζ's cross block is a cancellation of three O(1) operators only after the Q_L^{−1/2} normalisation: raw ‖B‖ ≈ 1.3
   (arch 1.24, pole 0.70–0.93 growing as e^L, comb 0.78–1.12), parts·√(m_A m_D) ≈ 0.24–0.54 at every L.
3. DH: m(L) = 0.78 → 3.5e−5 (L = 0.30 → 1.00), κ = 0.43 → 0.97, parts 0.4–14.7, ‖B‖ ≈ 1.2–1.7 with NO pole part;
   tolerances on the old comb (−10, +2) at L = 0.5, (−0.16, +0.011) at 0.90: DH's low-L positivity is archimedean and
   nearly blind to its coefficients (the contrarian's point 1: DH has no Euler product and stays positive to its crossing
   at 1.710–1.715, gate 3 COMPUTED; W1 CERTIFIES −7.17e−21 at 1.75; the memo record's "+1.3e−16 at 1.75" and the ladder's
   1.860 are superseded, T12). Table C (modulated class e^{−i85.70u}, K = 48 + 2×12, 384 bits): κ_DH = 0.595, 0.823 at
   L = 1.70, 1.80 (windows 1.74, 1.84 positive: m_full = 0.46, 0.080) and 12.8 at 1.86 (m_full = −0.213), m_A < 0 at 1.90;
   DH's cross block in this class is old-comb-dominated (0.59, 0.86) with no pole and no cancellation. ζ in the same class
   at 1.80 → 1.84: m_A = 6.9e−12, κ = 0.99981, parts 1.37/0.55/5.12/4.21; its entering prime 37 is pinned to
   (−8.9e−4, +7.5e−4) — at this frequency an entering atom is constrained, unlike at low frequency (Lemma 4 is a statement
   about the overlap strip, which the modulated minimiser fills).
4. EP5 (pole, Γ_C, no Euler product): m = 1.92 (L = 0.5) → 7.8e−3 (1.45); κ = 0.34 → 1.010 at L = 1.45 → 1.50 where
   m_full = −2.0e−4 (W1: first negative at 1.5); parts 0.4/0.2 → 2.8/4.4/2.5 — a mild cancellation appears only as its
   margin closes, i.e. parts ≈ 0.5/√(m_A m_D) again. EPQ2: κ = 0.61, 0.80, 1.31 at L = 0.30, 0.36, 0.40 (δ = 0.03), negative
   from the 0.40 → 0.43 window (W1: 0.425); ke = 1.66 at the crossing: the knife-edge direction alone violates.
5. So the "massive cancellation" is not an Euler-product signature: parts ≈ 0.5/√(m_A m_D) for all four objects; it is
   large for ζ because m(L) is tiny, i.e. because ζ's spectrum is empty below 14.13 (the sampling mechanism of W3 §5).
   The Euler product is visible in none of the block quantities below the fakes' crossings.
6. The tolerance law (ζ, old comb scaled jointly; Table A, grid and grid2 rows): (−2e−2, +2e−3) at L = 0.40;
   (−1.2e−3, +1.2e−4) at 0.45; the grid2 re-runs at 0.50, 0.55, 0.60 (relative bisection); (−1.3e−11, +1.1e−13) at 0.70;
   (−2e−14, +1e−16) at 0.78; (−6e−17, +1e−16) at 0.85. δ-scan at L = 0.45: κ = 0.914, 0.993, 0.99986, 1 − 1e−7 and
   tol_old = (−7e−3, +5e−4), (−1.2e−3, +1.2e−4), (−7.7e−5, +3.0e−6), (−8e−8, +1.4e−9) for δ = 0.02, 0.05, 0.10, 0.20: the
   tolerance is set by m(L+δ), not by δ. Compare W3 §6(2): needed relative cancellation 10^−3.5 (n = 2 at entry), 10^−7.5
   (3), 10^−17 (5); and W1's perturbed-ζ crossings (Λ(2)(1+ε) first negative at L = 0.438, 0.500, 0.575, 0.638 for
   ε = 10^{−2} … 10^{−8}), which are the same law read the other way (tol(0.40→0.45) ≈ 2e−3 … 2e−2 ↔ ε = 1e−2 crosses at
   0.438; tol(0.45→0.50) ≈ 1e−4 ↔ ε = 1e−4 crosses at 0.500). Consistent with tol ≈ m_full/(2Λ(n)n^{−1/2} f_e(log n)|_{min}),
   e.g. 9.4e−7/0.0125 = 7.5e−5 at L = 0.5 from hodge1 B's decomposition. This is the empirical form of W3's bar, and of
   bb's T13(i) for perturbed-weight controls: the window data pin the comb, and any property weaker than the comb itself
   admits indefinite data.
7. Table E (e_remainder.py): on [2L, 2L + 0.1] the ζ main-term increment and comb increment are 0.21 vs 0.49 (L = 0.3,
   one atom), 0.31 vs 0.25 (1.0), 2.06 vs 2.05 (3.0), 15.2 vs 15.7 (5.0), 41.4 vs 41.2 (6.0), sup|ΔE| ≤ 0.85 throughout;
   DH's comb increment is pure oscillation (−0.58 … +1.08) with sup growing to 3.2 at L = 6 (its off-line zeros).

**Consistency with W1 (items 4–5).** W1's CERTIFIED upper bounds on L*_F (crossings.md, md5 d74061fc, read 14:35): TW 0.358,
EPQ2 0.4139, G 0.5531 (single-pole step), H 1.1295 (Ramanujan step), EP5 1.4939, DH 1.75 (onset 1.710–1.715, gate 3,
COMPUTED); ζ positive (W1's −1e−12 … −1e−10 values at L ≥ 1 are float64 noise). My nested windows: EPQ2 indefinite at
window 0.43 (first tested past 0.4139) ✓; EP5 indefinite at window 1.50, positive at 1.35 ✓ (bracket (1.4937, 1.4939]
inside); DH positive through window 1.05 in the unmodulated class and through 1.84 in the K = 48 modulated class, indefinite
at 1.90 — a class-dependent upper bound, consistent with (and weaker than) the certified 1.75; ζ positive everywhere
(6.5e−24 at window 0.95; 1.9e−22 at 0.90). Five of W1's six fakes cross for coefficient-size reasons (W1 §4.3); only DH's
crossing is zero-driven, which is why DH is the only fake on which the block quantities (κ, parts, tolerances) look like a
smaller-margin ζ rather than like a broken comb. Nothing here contradicts KWin, KWin2 or #710.

## 6. KT-WW1 scorecard (with the contrarian's DH test and W3's bar)

| candidate | 1 explicit | 2 non-circular | 3 Euler step named | 4 fakes fail at that step | 5 consistent | 6 not RH relabelled | on DH below 1.75 / first DH failure | vs W3's bar (exp(−9.1Le^{2L}) relative cancellation in FLUCT) | verdict |
|---|---|---|---|---|---|---|---|---|---|
| S_a Hecke eigenvalue | ✓ (δ = log p) | ✗ zero-side identity | ✗ | n/a | — | ✗ range of T_p | n/a | no FLUCT prediction | DEAD |
| S_a′ new atoms ≤ strips | ✓ | ✓ | ✓ Λ ≥ 0, support | loose | ✗ false on ζ, L ≳ 1 | — | fails on DH ≈ 1 (loose) | O(1) only | DEAD (= Lemma 4) |
| S_sieve Λ⋆1 = log | ✗ identity | ✓ | ✓ | DH: a_DH ≢ 1, first use | ✓ | — | fails at every L (first use) | exact, not an inequality | not a mechanism |
| S_b Schur | ✓ | ✓ | ✗ comb is data | at "κ ≤ 1" = conclusion | ✓ | ✗ (T14) | passes; fails at the certified L*_F of every fake (TW 0.358 … DH ≤ 1.75) | carries it by assumption | relabelling |
| S_b′ parts | ✓ | ✓ | ✗ | — | ✗ > 1 on ζ from 0.30 | ✓ | fails ≈ 0.7 (loose) | loses factor √(m_A m_D) | DEAD |
| S_K Krein/CF | ✓ | ✓ | ✗ | at the interval = conclusion | ✓ | ✗ | passes; fails at L*_DH | carries it by assumption | relabelling |
| S_c′ C-shift | ✓ | ✓ | ✗ | — | ✗ ‖B_pole‖ ≈ e^L√δ PROVED | ✓ | holds to ≥ 0.90, fails < 1.75 by comb growth (loose) | O(1) | DEAD (true on L ≤ 0.85, C = 1) |
| S_c″ pole absorbed | ✓ | ✗ uniform odd pole–comb cross bound ⇒ E weakly bounded against boundary cross-correlations (RH-strength; E itself unbounded) | ✗ | — | ✓ | ✗ | = S_c′ (no pole) | O(1) | DEAD |
| S_C(L) explicit −C(L) | ✓ | ✓ | ✗ | ✗ fails no fake | ✓ | ✓ | passes everywhere | loses ≥ 1.2 per step | legitimate, content-free |

No candidate passes items 1–3. Stop rule: fires for W2. Calibration clause (i) is met by none (the relabellings fail
fakes at the conclusion, not at an axiom; S_sieve names the axiom but is not a mechanism).

## 6b. KT-WW1 v2 scoring (PLAN.md Addendum 2, in force 2026-10-17, read to EOF; added after the memo was reported —
pre-edit copy out/hecke_step_pre_v2scoring.md, md5 2d77b26750becec473f22b80dad7a146)

Common declarations. Class: the FULL class (IsWeilTest, pole terms kept). Base window: KWin2, 2L ≤ 1 (C = 0 there); KWin for
2L ≤ log 2. Route (a) is scored in block form only (T15), so S_a is not scored; S_a′ and S_sieve are scored as block-form
statements about the boundary sector. m(L) for the relabellings is the computed λ_min of the class (a Ritz upper bound of
the true m, unconditional, zero-free), for S_c′ it is −C, for S_C(L) it is −C(L). Controls NOT run here: TW, G, the pair
(L(s, χ_5), DH), the hybrid (ζ's archimedean/pole terms with the fake's coefficients), the integral-weight TWI-type and
G-weight controls; they are one `w2_run.py` call each once their atom lists are passed through W1's `wobjects.prime_list`
(TW, Gdiv, H are already there). Everything scored "not run" below is recorded as such, not as a pass.

| item | S_a′ (new atoms ≤ strips) | S_sieve (Λ ⋆ 1 = log) | S_b / S_K (Schur / CF) | S_b′ (parts) | S_c′ (fixed C) | S_c″ (pole absorbed) | S_C(L) (explicit −C(L)) |
|---|---|---|---|---|---|---|---|
| 0 class, base, reach | full/KWin2; valid only while 2δe^L ≤ m_pf(δ/2), i.e. L ≲ 1: **window extension** | full; δ = (log 2)/2 fixed, Σδ diverges ✓ (but not a step, item 1) | full/KWin2; δ continuous; valid exactly on {L : POS(L)} — reach = the conclusion | full; valid nowhere on ζ (bound > 1 from 0.30) | full/KWin2; computed reach L ≤ 0.85 at C = 1, provably finite (‖B_pole‖ ≈ e^L√δ PROVED): **window extension** | full; reach ≤ S_c′'s unless RH | full/KWin2; δ continuous > 0, Σδ diverges ✓ |
| 1 explicit | ✓ | ✗ identity, no m(·), no inequality | ✓ | ✓ | ✓ (C, δ) | ✓ | ✓ (C(L+δ) = C(L) + ‖B_{L,δ}‖) |
| 2 non-circular; m tracks N(T) | ✓ (no zeros) but no m(L) produced | ✓ | ✓ as a definition; the needed bound (κ ≤ 1) is POS(L+δ) → see 6 | ✓ | ✓ (zero-free) | ✗ (odd pole–comb bound uniform in L forces E weakly bounded against boundary cross-correlations: RH-strength) | ✓ zero-free; m(L) = −C(L) → −∞, so it tracks nothing (liminf = −∞: no RH content) |
| 3 EP used non-vacuously; property named; controls | property: Λ ≥ 0 + prime-power support. Λ ≥ 0 alone inadmissible (v2); support used only through the atom list. TW shares the property and is CERTIFIED indefinite at 0.358 → data with the property and indefinite Q occur: ✗ | property: a ≡ 1 (equivalently the full comb). Vacuous: the property determines the weights, so "data with it but indefinite Q" is ζ itself if RH fails; TWI/G/perturbed-ζ controls all violate it at first use (rejection carries no mechanism): ✗ | ✗ comb is data | ✗ | ✗ | ✗ | ✗ |
| 4 boundary sector incl. OLD primes; fakes vs certified L*_F | ✗ acts on new atoms only (T7); DH's crossing in (½log 29, ½log 31) has no new coefficient | n/a (not a step) | ✓ B carries all old primes; fails on each fake exactly at its crossing (conclusion): EPQ2 ≤ 0.4139 (my window 0.43 indefinite), EP5 ≤ 1.4939 (1.50), DH ≤ 1.75 / onset 1.710–1.715 (my K = 48 modulated class: (1.84, 1.90]); TW, G, pair, hybrid: not run | ✓ sector; fails on ζ itself at 0.30 (item 5) and on DH from ≈ 0.7 — loose, "EP-separating, not detection" | ✓ sector; on DH (no pole) holds through L = 1.0 (‖B‖ 1.2–1.7 ≤ 2.0); on ζ fails by L ≈ 1.5 (pole norm); G, TW, pair, hybrid: not run; where it fails on fakes it fails for norm size, not at an axiom | as S_c′ | ✓ sector; fails on NO fake anywhere (a diverging −C(L) is consistent with every object): ✗ for calibration (i) |
| 5 (a) m ≤ W1's certified ζ upper bounds; (b) carries positivity across n = 2 to 2L ≤ 1 | (a) no m; (b) ✗ not a full step (controls D only) | (a)/(b) ✗ not a step | (a) pending W1 (W1 has no certified ζ upper bounds yet; my m is the class λ_min, itself a Ritz upper bound, so the comparison will be class-against-class); (b) ✓ only by per-window κ (banking) | (a) —; (b) ✗ bound > 1 at L = 0.30 … 0.5: kills KWin2 | (a) ✓ trivially (m = −1 ≤ any upper bound); (b) ✗ propagates Q ≥ −1, not positivity | as S_c′ | (a) ✓ trivially (m = −C(L) < 0); (b) ✗ propagates Q ≥ −C(L) ≤ −1.3 past the base, not positivity |
| 6 no hypothesis ⇔ POS(L+δ); no per-window certificates; explicit C(L) ok | ✓ | ✓ | ✗ (T14: κ ≤ 1 given POS(L) is POS(L+δ)); per-window κ is banking | ✓ | ✓ shape (propagates C ≡ 1); the hypothesis ‖B‖ ≤ 1.58 is verified per window here — a one-argument bound (Hilbert-type arch kernel + closed-form pole + Σ_{log n<2L+δ}Λ(n)n^{−1/2}) is available in principle, not written out: ✓/not done | ✗ (uniform odd cross bound is RH) | ✓ (admissible shape; RH content liminf m(L) = −∞ here) |
| 7 d = 1 / Siegel routing (G must satisfy the d = 1 step) | ✗ none declared; runs identically on ζ_K → KT53(b) branch with no effective Siegel step | ✗ its property a ≡ 1 is a d = 1 step that G does NOT satisfy (a_G(3^k) ≠ 1) | ✗ none declared | ✗ | ✗ | ✗ | ✗ |
| **v2 verdict** | DEAD (window extension, L ≲ 1; fails 3, 4, 7) | not a step (fails 1; 3 vacuous; 7) | relabelling (fails 3, 6, 7) | DEAD (fails 3, 5, 7) | window extension to L ≈ 1.5 (fails 3, 5b, 7) | DEAD (fails 2, 3, 6, 7) | admissible shape, content-free (fails 3, 4, 5b, 7) |

**Stop rule (v2, T5; bb's W2-3).** Verdict restated on v2's screen: no candidate passes items 0, 1, 2, 3 and 6 jointly on paper: S_C(L) passes 0, 1, 2 and 6 and fails 3 (and 4, 5b,
7); S_c′ passes 0 (as window extension), 1, 2, 6 and fails 3; the relabellings fail 6; S_sieve fails 1. The stop rule fires for
W2 under v2 as under v1. Item 3 is the common failure: no candidate here names a weight-vector property (integrality,
prime-power support, multiplicativity of a(n)) that excludes indefinite window data, and the computed tolerance law (§5(6))
says why — the window data pin the comb to relative precision m(L+δ)/O(1), and any property weaker than the comb itself
admits indefinite data (TW: Λ_TW(2) = 2.68 log 2 with prime-power support; perturbed ζ at ε ≥ tol).

## 7. The barrier in this track's coordinates, and what would change it

1. **Exact structure (PROVED).** Q_{L+δ} = [[Q_L, B],[B*, D]]; POS(L+δ) ⇔ POS(L) ∧ κ ≤ 1. D = two prime-free windows +
   the cross-strip part of dE. B = B_arch (Hilbert-type, ≈ 1.2, δ-independent) + ∫(g_in ⋆ w̃) d(E − ∫K), whose pole part
   is exactly rank one per sector with norm 2√((L + sinh L)(δ + sinh(L+δ) − sinh L)).
2. **What the step must certify (COMPUTED).** κ ≤ 1 to margin 1 − κ ≈ m_S/… → the cross block's three O(1) parts must
   cancel to relative precision 2√(m(L) m_D) ≈ exp(−9.1 L e^{2L}) (W3's law; 1e−5 at L = 0.5, 1e−9 at 0.7, 1e−20 at 0.85);
   equivalently (S_K) the comb must sit in a Carathéodory–Fejér interval of that relative width, which the tolerance law
   of §5(6) measures directly: 1e−4 (0.45) → 1e−16 (0.85).
3. **What the Euler product supplies (PROVED/CITED).** Λ ≥ 0, prime-power support, Λ ⋆ 1 = log (an exact recursion with
   step (log 2)/2), and the mean 1 (W3's POLE = MEAN + MFORM, the only perturbative cancellation, already spent). All of
   these fix the comb at O(1) relative precision. None produces an inequality at precision exp(−cLe^{2L}); W3's Theorem
   W3.1 closes every majorisation past L = 0.3716.
4. **Why the fakes don't help locate a step.** DH's positivity below 1.75 is archimedean (tolerance factors 2–10 on its
   coefficients); the Euler product is not what keeps any window positive below the fakes' crossings, so an EP-using step
   is either inessential there (contrarian) or an identity that fails on DH at first use (S_sieve) — bb's conflict. Both
   readings leave no mechanism standing.
5. **What would change the verdict.** An inequality about Λ on [1, e^{2L+2δ}], derived from multiplicativity and
   integrality without the zeros, that controls ∫(g_in ⋆ w̃) dE on the window boundary to relative precision
   exp(−9.1 L e^{2L}) — or, in route (c)'s coordinates, a uniform-in-L bound on the odd-sector pole–comb cross block, which
   is Weil's odd criterion. Nothing in this memo moves toward either.

## 8. Sources

CITED-READ this session (PDF → text in the session scratch directory lit/): Connes–Consani, arXiv:2006.13771 (Thm 1: support
[2^{−1/2}, 2^{1/2}], ĝ(i/2) = ĝ(0) = 0, W(g ⋆ g*) ≥ Tr(ϑ(g)Sϑ(g)*); Thm 4.7; Thm 6.11; §6.2 Toeplitz; abstract: "all the
ingredients … make sense in the general semi-local case"). Connes–Consani, arXiv:2106.01715 (§3: the radical contains the
range of E; prolate approximation of the near-radical). Connes–van Suijlekom, arXiv:2511.23257 (Cor. 1.1, Props 2.1–2.2,
Thm 6.1, Remark 4.3). Burnol, math/0112254 (§6: Sonine spaces K_λ, co-Poisson; "nothing about RH follows"). Bombieri,
Rend. Lincei (9) 11 (2000) 183–233, Wayback copy of bdim (Thm 1; Thm 3 attained infimum; Thm 5 continuity and
monotonicity in M; Thm 8 negative-eigenvalue count = conjugate pairs; Thm 12 positivity for |I| < log 2). PFSemibounded.lean
(main). HODGE-1 memos A–D and gate; weil_ladder.md, dh_diagnostic.md; krein_filter memo; FF-1 A/B; gate7/g7_local_stars.md;
W1's wobjects.py/wf64.py/scan_summary.csv (13:16); W3/margin.md (a46dfcb1); WEIL_POSITIVITY_SEARCH_2026-10-11.md
:400–425; ONE_PRIME_WINDOW_2026-10-11.md :130–140. CITED-SECOND: Yoshida, ASPM 21 (1992) (via Bombieri §1/§12 and Suzuki
2606.09096 §1.1; the DOI page returned no text). FROM MEMORY: Lagarias, "Hilbert spaces of entire functions and Dirichlet
L-functions" (Frontiers in Number Theory, Physics and Geometry I, 2006): the de Branges construction takes RH as hypothesis
(umich pages 403). Not obtained: Bombieri CPAM 2003.

No pushes; no Lean; nothing edited outside ww1/W2/.

---

## 9. Tables (generated by out/make_tables.py from out/nested_*.json; all values COMPUTED, Ritz values in the stated basis, not enclosed; "-" = not computed or not defined; tol = (−, +) scaling tolerance of the atom weights keeping Q_{L+δ} ≥ 0; κ_C = C-shifted contraction)

**Table A: ζ, unmodulated (grid, δ-scan at L = 0.45, and the grid2 tolerance re-runs)**

| L | δ | N | m_A = m(L) | m_D | m_full | m_S | κ | ke | κ_arch / κ_pole / κ_old / κ_new | ‖B‖ (arch/pole/old/new) | κ_C C=.01/.1/1 | new atoms | tol_new | tol_old | D-cross pole/arch/new/total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.05 | 40+2×10 | 0.008 | 1.565 | 0.001 | 0.236 | 0.934867 | 0.670 | 4.9 / 4.2 / 0.0 / 0.0 | - (-/-/-/-) | -/-/- | 2 | (-6.23, +4.83) | - | 0.105/0.050/0.463/0.456 |
| 0.33 | 0.03 | 40+2×10 | 0.002 | 1.634 | 8.496e-04 | 0.544 | 0.841379 | 0.507 | 6.5 / 5.9 / 0.0 / 0.0 | - (-/-/-/-) | -/-/- | 2 | (-2.23, +1.35) | - | 0.064/0.028/0.490/0.490 |
| 0.40 | 0.05 | 40+2×10 | 1.816e-04 | 1.525 | 1.619e-05 | 0.063 | 0.983879 | 0.398 | 23.6 / 28.3 / 5.1 / 0.0 | - (-/-/-/-) | -/-/- | - | - | (-0.02, +0.00) | 0.109/0.040/0.000/0.069 |
| 0.45 | 0.02 | 40+2×8 | 1.621e-05 | 2.429 | 5.195e-06 | 0.438 | 0.914224 | 0.357 | 38.4 / 50.3 / 12.4 / 0.0 | 1.17 (1.18/0.39/0.38/0.00) | 0.679/0.539/0.321 | - | - | (-0.01, +5.29e-04) | 0.044/0.015/0.000/0.029 |
| 0.45 | 0.05 | 40+2×10 | 1.621e-05 | 1.519 | 9.366e-07 | 0.028 | 0.993189 | 0.439 | 70.7 / 97.2 / 26.7 / 0.0 | - (-/-/-/-) | -/-/- | - | - | (-0.00, +1.22e-04) | 0.112/0.037/0.000/0.075 |
| 0.45 | 0.10 | 40+2×12 | 1.621e-05 | 0.835 | 5.335e-08 | 4.825e-04 | 0.999863 | 0.794 | 113.7 / 166.8 / 53.3 / 0.0 | 1.22 (1.30/0.88/0.49/0.00) | 0.952/0.829/0.457 | 3 | (-8.58, +7.38) | (-7.69e-05, +2.97e-06) | 0.226/0.070/0.478/0.476 |
| 0.45 | 0.20 | 40+2×16 | 1.621e-05 | 0.135 | 3.960e-11 | 1.150e-07 | 1.000000 | 0.869 | 410.4 / 671.9 / 262.0 / 0.1 | 1.28 (1.37/1.26/0.49/0.48) | 0.988/0.897/0.481 | 3 | (-3.10e-05, +4.09e-06) | (-8.06e-08, +1.44e-09) | 0.463/0.131/0.634/0.634 |
| 0.50 | 0.05 | 40+2×10 | 9.377e-07 | 1.518 | 5.347e-08 | 0.012 | 0.997319 | 0.385 | 266.5 / 413.3 / 147.0 / 0.0 | - (-/-/-/-) | -/-/- | 3 | (-8.55, +7.34) | (-1.22e-04, +6.10e-05) | 0.114/0.034/0.486/0.483 |
| 0.50 | 0.05 | 40+2×10 | 9.377e-07 | 1.518 | 5.347e-08 | 0.012 | 0.997319 | 0.385 | 266.5 / 413.3 / 147.0 / 0.0 | 1.21 (1.24/0.66/0.47/0.00) | 0.878/0.785/0.427 | 3 | (-8.55, +7.34) | (-7.70e-05, +2.98e-06) | 0.114/0.034/0.486/0.483 |
| 0.55 | 0.05 | 40+2×10 | 5.348e-08 | 1.509 | 1.619e-09 | 0.004 | 0.999083 | 0.479 | 1023.4 / 1759.3 / 736.3 / 0.0 | 1.57 (1.24/0.70/0.78/0.00) | 0.894/0.784/0.507 | - | - | (-6.10e-05, +6.10e-05) | 0.117/0.031/0.000/0.086 |
| 0.55 | 0.05 | 40+2×10 | 5.348e-08 | 1.509 | 1.619e-09 | 0.004 | 0.999083 | 0.479 | 1023.4 / 1759.3 / 736.3 / 0.0 | 1.57 (1.24/0.70/0.78/0.00) | 0.894/0.784/0.507 | - | - | (-2.85e-06, +7.11e-08) | 0.117/0.031/0.000/0.086 |
| 0.60 | 0.05 | 40+2×10 | 1.627e-09 | 1.504 | 4.028e-11 | 0.001 | 0.999703 | 0.449 | 5439.1 / 1.0e+04 / 4821.4 / 0.0 | 1.26 (1.23/0.74/0.77/0.00) | 0.914/0.791/0.423 | - | - | (-6.10e-05, +6.10e-05) | 0.120/0.029/0.000/0.091 |
| 0.60 | 0.05 | 40+2×10 | 1.627e-09 | 1.504 | 4.028e-11 | 0.001 | 0.999703 | 0.449 | 5439.1 / 1.0e+04 / 4821.4 / 0.0 | 1.26 (1.23/0.74/0.77/0.00) | 0.914/0.791/0.423 | - | - | (-8.12e-08, +1.47e-09) | 0.120/0.029/0.000/0.091 |
| 0.65 | 0.05 | 48+2×10 | 4.000e-11 | 1.555 | 4.271e-13 | 3.387e-04 | 0.999932 | 0.473 | 3.3e+04 / 6.8e+04 / 3.5e+04 / 0.0 | 1.29 (1.24/0.78/0.82/0.00) | 0.911/0.821/0.464 | 4 | (-0.73, +0.50) | (-6.10e-05, +6.10e-05) | 0.124/0.027/0.344/0.326 |
| 0.70 | 0.05 | 48+2×10 | 4.289e-13 | 1.493 | 3.779e-15 | 7.466e-05 | 0.999985 | 0.375 | 2.9e+05 / 6.5e+05 / 3.6e+05 / 0.0 | 1.29 (1.24/0.81/0.83/0.00) | 0.927/0.815/0.468 | - | - | (-1.34e-11, +1.06e-13) | 0.127/0.026/0.000/0.102 |
| 0.78 | 0.03 | 48+2×10 | 1.713e-16 | 1.832 | 5.228e-18 | 3.779e-04 | 0.999936 | 0.322 | 1.0e+07 / 2.5e+07 / 1.5e+07 / 0.0 | 1.27 (1.20/0.68/0.67/0.00) | 0.896/0.796/0.440 | 5 | (-0.21, +0.15) | (-2.08e-14, +1.11e-16) | 0.080/0.014/0.716/0.697 |
| 0.85 | 0.05 | 48+2×10 | 5.251e-20 | 1.476 | 1.866e-22 | 7.328e-07 | 1.000000 | 0.362 | 7.2e+08 / 1.9e+09 / 1.2e+09 / 0.0 | 1.37 (1.23/0.93/1.12/0.00) | 0.964/0.848/0.501 | - | - | (-5.55e-17, +1.11e-16) | 0.141/0.021/0.000/0.119 |
| 0.90 | 0.05 | 48+2×10 | 1.014e-21 | 1.470 | 6.468e-24 | 3.814e-07 | 1.000000 | 0.173 | 4.9e+09 / 1.4e+10 / 9.2e+09 / 0.0 | 1.36 (1.23/0.97/1.04/0.00) | 0.960/0.867/0.485 | - | - | (-5.55e-17, +1.11e-16) | 0.146/0.020/0.000/0.126 |
| 1.00 | 0.05 | 56+2×10 | 1.674e-26 | 1.535 | 3.146e-29 | 2.081e-08 | 1.000000 | 0.362 | 1.2e+12 / 3.7e+12 / 2.6e+12 / 0.0 | 1.44 (1.23/1.06/1.31/0.00) | 0.979/0.887/0.537 | 8 | (-0.00, +0.00) | (-5.55e-17, +1.11e-16) | 0.157/0.018/0.245/0.238 |

**Table B: DH, unmodulated**

| L | δ | N | m_A = m(L) | m_D | m_full | m_S | κ | ke | κ_arch / κ_pole / κ_old / κ_new | ‖B‖ (arch/pole/old/new) | κ_C C=.01/.1/1 | new atoms | tol_new | tol_old | D-cross pole/arch/new/total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.05 | 40+2×10 | 0.777 | 3.093 | 0.647 | 2.582 | 0.426501 | 0.121 | 0.4 / 0.0 / 0.0 / 0.0 | - (-/-/-/-) | -/-/- | 2 | (-38.06, +35.39) | - | 0.000/0.026/0.132/0.135 |
| 0.33 | 0.03 | 40+2×10 | 0.697 | 3.489 | 0.621 | 3.055 | 0.372832 | 0.082 | 0.4 / 0.0 / 0.0 / 0.0 | - (-/-/-/-) | -/-/- | 2 | (-26.56, +22.85) | - | 0.000/0.014/0.139/0.151 |
| 0.40 | 0.05 | 40+2×10 | 0.520 | 3.112 | 0.403 | 2.387 | 0.497632 | 0.179 | 0.5 / 0.0 / 0.1 / 0.0 | - (-/-/-/-) | -/-/- | - | - | (-13.34, +6.30) | 0.000/0.017/0.000/0.017 |
| 0.45 | 0.05 | 40+2×10 | 0.403 | 3.115 | 0.299 | 2.284 | 0.529875 | 0.215 | 0.5 / 0.0 / 0.1 / 0.0 | - (-/-/-/-) | -/-/- | - | - | (-11.38, +3.74) | 0.000/0.014/0.000/0.014 |
| 0.50 | 0.05 | 40+2×10 | 0.299 | 3.119 | 0.208 | 2.130 | 0.574732 | 0.265 | 0.5 / 0.0 / 0.1 / 0.0 | - (-/-/-/-) | -/-/- | 3 | (-46.43, +45.04) | (-10.16, +2.20) | 0.000/0.012/0.138/0.138 |
| 0.55 | 0.05 | 40+2×10 | 0.208 | 3.119 | 0.138 | 2.072 | 0.590169 | 0.303 | 0.6 / 0.0 / 0.1 / 0.0 | 1.29 (1.19/0.00/0.22/0.00) | 0.577/0.491/0.273 | - | - | (-9.69, +1.46) | 0.000/0.010/0.000/0.010 |
| 0.60 | 0.05 | 40+2×10 | 0.138 | 3.121 | 0.082 | 1.807 | 0.657840 | 0.368 | 0.7 / 0.0 / 0.1 / 0.0 | 1.18 (1.18/0.00/0.22/0.00) | 0.638/0.519/0.276 | - | - | (-8.00, +0.90) | 0.000/0.008/0.000/0.008 |
| 0.65 | 0.05 | 48+2×10 | 0.082 | 2.923 | 0.037 | 1.379 | 0.762582 | 0.509 | 0.8 / 0.0 / 0.1 / 0.0 | 1.19 (1.19/0.00/0.23/0.00) | 0.724/0.541/0.275 | 4 | (-5.44, +4.86) | (-7.06, +0.42) | 0.000/0.007/0.715/0.714 |
| 0.70 | 0.05 | 48+2×10 | 0.037 | 3.123 | 0.017 | 1.397 | 0.751219 | 0.518 | 1.1 / 0.0 / 0.4 / 0.0 | 1.53 (1.19/0.00/0.75/0.00) | 0.672/0.542/0.393 | - | - | (-2.81, +0.24) | 0.000/0.006/0.000/0.006 |
| 0.78 | 0.03 | 48+2×10 | 0.010 | 3.632 | 0.005 | 1.837 | 0.710661 | 0.410 | 1.2 / 0.0 / 0.6 / 0.0 | 1.29 (1.17/0.00/0.64/0.00) | 0.545/0.488/0.318 | 5 | (-inf, +inf) | (-1.52, +0.11) | 0.000/0.003/0.000/0.003 |
| 0.85 | 0.05 | 48+2×10 | 0.002 | 3.011 | 6.603e-04 | 0.891 | 0.851554 | 0.586 | 2.9 / 0.0 / 2.2 / 0.0 | 1.30 (1.18/0.00/0.70/0.00) | 0.775/0.673/0.365 | 6 | (-6.01, +4.40) | (-0.46, +0.03) | 0.000/0.004/0.753/0.753 |
| 0.90 | 0.05 | 48+2×10 | 6.605e-04 | 3.126 | 1.726e-04 | 0.554 | 0.911865 | 0.478 | 4.3 / 0.0 / 3.7 / 0.0 | 1.71 (1.17/0.00/1.03/0.00) | 0.755/0.578/0.432 | - | - | (-0.16, +0.01) | 0.000/0.003/0.000/0.003 |
| 0.95 | 0.05 | 48+2×10 | 1.727e-04 | 2.925 | 3.465e-05 | 0.382 | 0.937365 | 0.493 | 7.7 / 0.0 / 7.1 / 0.0 | 1.49 (1.17/0.00/1.02/0.18) | 0.782/0.606/0.418 | 7 | (-4.21, +1.86) | (-0.04, +0.00) | 0.000/0.003/0.209/0.211 |
| 1.00 | 0.05 | 56+2×10 | 3.463e-05 | 3.124 | 4.762e-06 | 0.229 | 0.965690 | 0.455 | 14.7 / 0.0 / 14.2 / 0.0 | 1.47 (1.18/0.00/1.07/0.00) | 0.732/0.677/0.427 | 8 | (-330.41, +227.51) | (-0.00, +0.00) | 0.000/0.002/0.006/0.007 |

**Table C: modulated class e^{-i 85.70 u}, δ = 0.04 (DH's first off-line ordinate)**

| L | δ | N | m_A = m(L) | m_D | m_full | m_S | κ | ke | κ_arch / κ_pole / κ_old / κ_new | ‖B‖ (arch/pole/old/new) | κ_C C=.01/.1/1 | new atoms | tol_new | tol_old | D-cross pole/arch/new/total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.70 | 0.04 | 48+2×12 | 0.625 | 2.776 | 0.462 | 2.169 | 0.595299 | 0.170 | 0.3 / 0.0 / 0.6 / 0.1 | 1.77 (1.13/0.00/1.62/0.55) | 0.592/0.562/0.398 | 30,31,32 | (-4.91, +3.47) | (-1.98, +0.12) | 0.000/2.300e-04/0.617/0.617 |
| 1.80 | 0.04 | 48+2×12 | 0.219 | 3.063 | 0.080 | 1.262 | 0.822527 | 0.520 | 0.3 / 0.0 / 0.9 / 0.1 | 1.94 (1.12/0.00/1.80/0.17) | 0.807/0.705/0.415 | 37,38,39 | (-4.46, +3.59) | (-1.89, +0.02) | 0.000/1.704e-04/0.634/0.634 |
| 1.86 | 0.04 | 48+2×12 | 0.001 | 3.030 | -0.213 | -650.232 | 12.772613 | 162.927 | 1.5 / 0.0 / 12.9 / 0.8 | 2.02 (1.12/0.00/1.87/0.35) | 4.104/1.409/0.508 | 42,43,44 | - | - | 0.000/1.423e-04/0.418/0.417 |
| 1.90 | 0.04 | 48+2×12 | -0.213 | 2.741 | -0.382 | - | - | - | - / - / - / - | 1.94 (1.12/0.00/1.80/0.57) | -/-/0.516 | 45,46,47,48 | - | - | 0.000/1.262e-04/0.683/0.683 |
| 1.80 | 0.04 | 48+2×12 | 6.858e-12 | 1.649 | 4.292e-13 | 0.001 | 0.999810 | 0.362 | 1.4 / 0.6 / 5.1 / 4.2 | 1.71 (1.13/0.48/1.50/0.59) | 0.939/0.816/0.523 | 37 | (-8.90e-04, +7.54e-04) | (-1.75, +1.68e-13) | 0.253/0.006/0.591/0.571 |

**Table D: EP5 and EPQ2 (pole, Γ_C, no Euler product)**

| L | δ | N | m_A = m(L) | m_D | m_full | m_S | κ | ke | κ_arch / κ_pole / κ_old / κ_new | ‖B‖ (arch/pole/old/new) | κ_C C=.01/.1/1 | new atoms | tol_new | tol_old | D-cross pole/arch/new/total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.50 | 0.05 | 40+2×10 | 1.921 | 6.040 | 1.909 | 5.467 | 0.339681 | 0.004 | 0.4 / 0.2 / 0.0 / 0.0 | 2.34 (2.43/0.66/0.00/0.00) | 0.339/0.333/0.285 | - | - | - | 0.114/0.046/0.000/0.069 |
| 1.00 | 0.05 | 48+2×10 | 1.054 | 5.975 | 0.855 | 4.865 | 0.485229 | 0.143 | 0.4 / 0.3 / 0.3 / 0.0 | 2.57 (2.39/1.06/1.59/0.00) | 0.483/0.467/0.364 | - | - | (-1.32, +0.47) | 0.157/0.021/0.000/0.137 |
| 1.30 | 0.05 | 56+2×10 | 0.121 | 5.029 | 0.079 | 2.255 | 0.752028 | 0.222 | 1.0 / 1.0 / 0.7 / 0.2 | 3.08 (2.38/1.34/2.42/1.37) | 0.739/0.669/0.497 | e^2.639 | (-2.99, +1.38) | (-0.91, +0.03) | 0.201/0.014/1.411/1.411 |
| 1.45 | 0.05 | 56+2×10 | 0.008 | 5.896 | -2.041e-04 | -0.142 | 1.010398 | 0.820 | 2.8 / 4.4 / 2.5 / 0.0 | 3.08 (2.37/1.51/2.59/0.00) | 0.854/0.802/0.570 | - | - | - | 0.230/0.012/0.000/0.218 |
| 1.50 | 0.05 | 56+2×10 | -2.023e-04 | 3.756 | -0.017 | - | - | - | - / - / - / - | 3.47 (2.37/1.57/2.53/2.31) | 1.019/0.840/0.602 | e^3.045 | - | - | 0.241/0.011/2.657/2.657 |
| 1.55 | 0.05 | 56+2×10 | -0.017 | 5.874 | -0.117 | - | - | - | - / - / - / - | 3.85 (2.37/1.64/3.70/0.00) | -/1.012/0.686 | e^3.178 | - | - | 0.252/0.011/1.811e-16/0.241 |
| 0.30 | 0.03 | 40+2×10 | 0.480 | 5.688 | 0.313 | 3.649 | 0.613545 | 0.302 | 0.7 / 0.2 / 0.2 / 0.0 | 2.37 (2.43/0.39/0.63/0.00) | 0.608/0.564/0.375 | - | - | (-inf, +0.17) | 0.063/0.047/0.000/0.016 |
| 0.36 | 0.03 | 40+2×10 | 0.178 | 5.679 | 0.067 | 2.084 | 0.803337 | 0.565 | 1.0 / 0.4 / 0.2 / 0.0 | 2.36 (2.41/0.43/0.60/0.00) | 0.784/0.658/0.367 | - | - | (-inf, +0.03) | 0.064/0.039/0.000/0.025 |
| 0.40 | 0.03 | 40+2×10 | 0.035 | 5.248 | -0.026 | -4.610 | 1.306319 | 1.661 | 2.0 / 1.0 / 0.5 / 0.3 | 2.76 (2.40/0.45/0.74/1.08) | 1.155/0.684/0.413 | e^0.811 | - | - | 0.065/0.035/1.076/1.085 |
| 0.42 | 0.03 | 40+2×10 | -0.011 | 5.672 | -0.047 | - | - | - | - / - / - / - | 2.67 (2.40/0.46/1.22/0.00) | -/0.670/0.440 | - | - | - | 0.066/0.033/0.000/0.032 |
| 0.44 | 0.03 | 40+2×10 | -0.038 | 5.670 | -0.061 | - | - | - | - / - / - / - | 2.56 (2.39/0.48/1.19/0.00) | -/0.664/0.443 | - | - | - | 0.066/0.032/0.000/0.034 |

**Fit: κ_part · √(m_A m_D) for ζ (should be ≈ const if the parts are O(1) in the unnormalised metric):**

L=0.30 δ=0.05: arch 0.533  pole 0.452  old 0.000  κ·√(m_A m_D) = 1.02e-01  ‖B‖=nan
L=0.33 δ=0.03: arch 0.403  pole 0.362  old 0.000  κ·√(m_A m_D) = 5.19e-02  ‖B‖=nan
L=0.40 δ=0.05: arch 0.393  pole 0.471  old 0.085  κ·√(m_A m_D) = 1.64e-02  ‖B‖=nan
L=0.45 δ=0.02: arch 0.241  pole 0.316  old 0.078  κ·√(m_A m_D) = 5.74e-03  ‖B‖=1.170
L=0.45 δ=0.05: arch 0.351  pole 0.482  old 0.132  κ·√(m_A m_D) = 4.93e-03  ‖B‖=nan
L=0.45 δ=0.10: arch 0.418  pole 0.614  old 0.196  κ·√(m_A m_D) = 3.68e-03  ‖B‖=1.217
L=0.45 δ=0.20: arch 0.607  pole 0.994  old 0.388  κ·√(m_A m_D) = 1.48e-03  ‖B‖=1.275
L=0.50 δ=0.05: arch 0.318  pole 0.493  old 0.175  κ·√(m_A m_D) = 1.19e-03  ‖B‖=nan
L=0.50 δ=0.05: arch 0.318  pole 0.493  old 0.175  κ·√(m_A m_D) = 1.19e-03  ‖B‖=1.214
L=0.55 δ=0.05: arch 0.291  pole 0.500  old 0.209  κ·√(m_A m_D) = 2.84e-04  ‖B‖=1.573
L=0.55 δ=0.05: arch 0.291  pole 0.500  old 0.209  κ·√(m_A m_D) = 2.84e-04  ‖B‖=1.573
L=0.60 δ=0.05: arch 0.269  pole 0.507  old 0.238  κ·√(m_A m_D) = 4.94e-05  ‖B‖=1.260
L=0.60 δ=0.05: arch 0.269  pole 0.507  old 0.238  κ·√(m_A m_D) = 4.94e-05  ‖B‖=1.260
L=0.65 δ=0.05: arch 0.262  pole 0.538  old 0.276  κ·√(m_A m_D) = 7.89e-06  ‖B‖=1.292
L=0.70 δ=0.05: arch 0.235  pole 0.521  old 0.286  κ·√(m_A m_D) = 8.00e-07  ‖B‖=1.290
L=0.78 δ=0.03: arch 0.179  pole 0.437  old 0.258  κ·√(m_A m_D) = 1.77e-08  ‖B‖=1.268
L=0.85 δ=0.05: arch 0.200  pole 0.541  old 0.341  κ·√(m_A m_D) = 2.78e-10  ‖B‖=1.371
L=0.90 δ=0.05: arch 0.191  pole 0.548  old 0.357  κ·√(m_A m_D) = 3.86e-11  ‖B‖=1.362
L=1.00 δ=0.05: arch 0.185  pole 0.595  old 0.410  κ·√(m_A m_D) = 1.60e-13  ‖B‖=1.436
