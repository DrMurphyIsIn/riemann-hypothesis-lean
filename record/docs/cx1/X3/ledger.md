# CX-1 / X3: the precision ledger (2026-10-17; rev 2, 2026-10-18)

Rev 2 applies bb's REVIEW_X3.md (bffa81e1): X3-B1 (the lower side: the d = 1 Ramanujan class and the finite image contain
Λ(2) = 0, whose form in ζ's frame is A_L, indefinite for L ≥ 0.377; the lower side is closed only by the exact input "unramified
at 2 / conductor 1"), X3-B2 ("unconstrained" statements restated as upper-bound readings), and the four wording points. Pre-edit
copy `out/ledger_pre_v2.md` (md5 35088d8b). Changed: §0 items 2, 3, 5, 6; §1 (one paragraph added); §2(a), (c), (d); Table 1 rows
0.54/0.549; Table 2 cells; §3.1(ii); §3.2 (scope); Table 3 size-row cell and last row, remark (2); §4; §5; §6.

Agent `cx1-X3` (Fable 5.1), round CX-1, brief: the lead's launch message of 2026-10-17; plan `cx1/PLAN.md`
(md5 1a7beffb at reading, Addendum 1 = KT-CX1 v2 in force, Addendum 2 errata). Read fully this session: PLAN.md;
`ww1/gates/gate0.md` (bf01c550); `ww1/W3/margin.md` (57e5a0df); `ww1/W2/hecke_step.md` (5902abd8); `ww1/W1/crossings.md`
(dbdd71d9, section 10 included). W1's engines `wobjects.py`, `wf64.py`, `wcert2.py`, `cert_zeta.py`, `zeta_arbvec.py` and
gate-0's `weil_arb.py` were imported read-only. Sibling tracks X1a (one-prime c\*) and X1b (fake lattice) are not duplicated:
nothing here varies (Γ, Q, r).

**conjecture1_proved = False. Nothing here is progress on RH.** Unreviewed until bb records it. No Lean, no git, nothing
written outside `cx1/X3/`.

Labels. **PROVED** (argument written here, elementary); **CERTIFIED** (python-flint ball arithmetic, every operation enclosed;
not a kernel check); **COMPUTED** (float64, script named; noise ~1e-13); **CITED-READ** (source read this session, location
given); **CITED-SECOND** (through a source read this session that is not the original); **FROM MEMORY**. Every number is
produced by a script in `X3/out/` (section 7) or is a quotation with its location.

## 0. One screen

The question put to this track: does any multiplicative or integrality *inequality* "beat the radical bound" at a window
beyond 2L = 1.07, i.e. control ζ's window form to the precision positivity needs there? The ledger's answer is a set of
numbers, and they are not close.

1. **What must be controlled, and to what precision (section 1).** Q_L = A_L − PR_L on L²[−L, L]. A proof of POS(L) from an
   inequality on Λ must bound the prime side PR_L from both sides (above, in the direction of ζ's minimiser g\*_L where A_L is a
   small positive number; below, in A_L's negative directions, which exist for every L ≥ 0.377, W3 Theorem W3.1(b) CERTIFIED),
   and its error budget in units of ‖g‖² must be below λ_min(L). The binding value of λ_min(L) on the record is W1 §10's
   CERTIFIED upper bound U_L (re-derived here, Table 1), not W3's radical envelope: the envelope 16π⁴e^{9L}e^{−2πe^{2L}} is
   1.7e7 (L = 0.7) to 1.4e16 (L = 1.0) times LARGER than U_L (Table 1, COMPUTED). "Beating the radical bound" is therefore
   necessary and very far from sufficient.
2. **The per-atom precision (Table 2, CERTIFIED).** At window L the weight Λ(n) of each atom inside the window is pinned, by
   positivity itself, to AT MOST an absolute tolerance tol_n(L) = U_L / S_n(L), S_n = 2n^{−1/2} f_e^{g\*}(log n)/‖g\*‖²: any
   comb with Λ(n) + t, t > tol_n, has a CERTIFIED negative Rayleigh quotient at L. For n = 2 the relative tolerance is at most
   6.3e−6 at L = 0.54 (T1), 7.1e−8 at 0.60 (T1b), 1.3e−11 at 0.70, 1.0e−13 at 0.75, 4.2e−16 at 0.80, 9.3e−22 at 0.90 and
   1.2e−28 at L = 1.0 (T2). A newly entered atom is NOT PINNED IN ζ'S MINIMISER DIRECTION (n = 3 at 0.55: certified upper bound
   82× its own weight; n = 4 at 0.70: 0.92×; Λ(6) at 0.90: 0.41 absolute) — an upper bound on the tolerance, which cannot show
   that the atom is unconstrained; W2's COMPUTED full-form two-sided tolerances at entry agree (3 at 0.50 → 0.55: (1 − 8.5, 1 + 7.3);
   4 at 0.65 → 0.70: (1 − 0.73, 1 + 0.50); hecke_step.md Lemma 4, CITED-READ), and W2 also records one entering atom that a
   modulated minimiser constrains (prime 37 at 1.80 → 1.84); no lower bound on any tolerance is certified here. Within 0.05–0.1 of
   entry the certified upper bound is small (n = 4: 1.1e−5 relative at 0.75; Λ(6) ≤ 1.3e−14 at 1.0). The tolerances are upper
   bounds on the true ones (the witness is the N = 96 gate-0 vector) and agree with W2's COMPUTED tolerance law where both exist
   (W2 +1.1e−13 at window 0.75; here ≤ 1.03e−13).
3. **Lemma P (PROVED, constant-free).** Every pointwise bound |ψ(x) − x| ≤ B(x) on [1, e^{2L}), 2L ≤ 2.07, that holds for ζ
   also holds for the comb Λ + t·δ_{log 2} for every 0 ≤ t ≤ 5 − log 60 = 0.9057. So no explicit prime number theorem,
   whatever its constants (Rosser–Schoenfeld, Büthe, Platt–Trudgian, Johnston–Yang, Fiori–Kadiri–Swidinsky, or the exact
   envelope |ψ(x) − x| itself), excludes an indefinite comb at any window L ≥ 0.4 in Table 2: the error of the whole family in
   ζ's minimiser direction is at least 0.9057·S_2(L) = 1.6e−2 (L = 0.5) … 6.6e−2 (L = 1.0) against U_L = 9.3e−7 … 6.3e−30,
   ratios 1.7e4 … 1.1e28 (Table 3). Büthe's |ψ(t) − t| ≤ 0.94√t holds for 11 < t ≤ 1e19 (CITED-READ, abstract) and so
   says nothing about any window with 2L ≤ log 11 = 2.398; Johnston–Yang's bound for x ≥ 2 is 5.4 at x = 2 against the true
   1.31 (CITED-READ, abstract; COMPUTED values). Lemma P covers pointwise bounds on ψ only; smoothed explicit-formula bounds
   (Σ Λ(n) w(n) against ∫w) are a separate family, with the same O(1) slack at p = 2 by the same arithmetic unless they use the
   zeros (section 3.2).
4. **Sieve and size families (Table 3).** Brun–Titchmarsh (Montgomery–Vaughan form, CITED-SECOND) and Selberg's sieve are
   upper bounds on counts or weights in intervals; they admit the comb with Λ(2) = 2 log 2 (total weight 6.73 on [1, 7.39]
   against an allowance ≥ 12.8), whose form in ζ's frame is CERTIFIED negative at every L ≥ 0.4 in the table and crosses at
   L = 0.363 (COMPUTED, N-stable). As one-sided bounds they cannot supply the LOWER bound on the comb that A_L's negative
   directions require (W3.1(b)). The large sieve / Montgomery–Vaughan mean value theorem control the L²-size of the prime
   symbol and are blind to its sign: every use of them is a majorisation Q ≥ A_L − Φ(prime side), Φ ≥ 0, which misses
   positivity by at least |a_A(L)| = 0.73 (L = 0.7) … 1.32 (L = 1.0) in units ‖g‖² (COMPUTED here, matching W3 §2;
   a_A(0.377) < 0 CERTIFIED by W3), ratios 1.8e12 … 2.1e29 against U_L. Beurling–Selberg majorants are a transfer tool: the
   only prime-side inputs they can be fed are the two families above or the zeros (circular, KT-CX1 item 2).
5. **Integrality (section 2; the brief's item 2 checked, with its lower side).** Below 2L = log 4 an "inequality on Λ" is a bound
   on the SIZE of Λ(2) (and Λ(3) from log 3). Ramanujan with degree d gives |Λ_F(2)| ≤ d log 2 (PROVED, one line). For d = 1 this
   is ζ's value with zero slack on the UPPER side, and since S_2(L) > 0 at every grid point ζ's Λ(2) = log 2 is the worst
   admissible value in the minimiser's direction g\*. But §1's two-sidedness bites exactly here: the d = 1 Ramanujan class also
   contains Λ_F(2) = 0 (inert at 2, or any F whose 2-factor is trivial), and at 2L < log 3 in ζ's frame that comb's form is
   A_L = K + POLE, indefinite for every L ≥ 0.377 (W3 C1 CERTIFIED, extended by nesting; a_A = −0.41 at 0.54, −0.43 at 0.549,
   COMPUTED, Table 1). So CT_P over {d = 1, Ramanujan at 2, Λ_F(2) real} is FALSE at every T1 window; the size bound's slack at
   T1 is 0 on the upper side and log 2 on the LOWER side, against a lower tolerance that X1a certifies at 1.2e−4 (cstar.md
   4cd6221f: c(2) ∈ log 2 + [−1.2e−4, +6.5e−6] at 2L = 1.07; unreviewed): ≥ 5000× too loose. What closes the lower side is exact
   data — unramified at 2, which follows from conductor 1 (ζ's Q) — and with it d = 1 + integrality + Λ ≥ 0 pin Λ(2) = log 2 to
   one point: banking, and P\* = {ζ}. Integrality + Λ ≥ 0 + prime-power support WITHOUT the degree bound admit 2 log 2 at 2 (a
   split prime in a quadratic field): CERTIFIED indefinite in ζ's frame from L = 0.4. In degree 2 the size bound's range at 2 is
   {0 (inert), log 2 (ramified), 2 log 2 (split)}, all realised by Dedekind zetas: genuine L-functions, not ζ, and the T1 class
   theorem for d = 2 is a window-GRH statement for them (outcome D(3), Siegel-routed, KT-CX1 item 8). Integrality + Ramanujan +
   d = 1 make the comb's image at every window FINITE ({0, log 2} × {0, log 3} × …) with an INDEFINITE point in it (Λ(2) = 0);
   item 0(ii)'s banking case is the one-point image after "unramified at 2" is added.
6. **Genuinely exploitable (section 4): exact inputs only.** Three exact statements have error 0 < U_L and are the only
   Euler-product / arithmetic inputs below any window's margin: unramified at 2, i.e. conductor 1 (closes the lower side at p = 2,
   pins Λ(2) = log 2 given d = 1 + integrality + Λ ≥ 0); Λ(4) = Λ(2) (from 2L = log 4); Λ(6) = 0 (from log 6). The first pins
   the comb to ζ's point at T1 (banking); the other two reduce the comb's dimension (at 2L = 2: six entries, four free) and never
   its precision: each free weight still needs tol_n(L). For the two relations, the certified UPPER bounds on the tolerances are
   large at entry (Λ(4): 0.92 relative at 0.70; Λ(6): 0.41 absolute at 0.90) and small 0.05–0.1 later (1.1e−5 at 0.75; 1.3e−14
   at 1.0): the relations are not pinned in ζ's minimiser direction at entry, and no lower bound on their tolerance is certified.
   No continuous inequality family has error below U_L at any window in T1, T1b or T2; the gap per family and window is Table 3,
   which is the input to X4's obstruction.

## 1. What an inequality must control, and what "precision" means

**The form (W3 §1, W2 §1, W1 §1, CITED-READ; ladder convention).** For real g ∈ L²[−L, L], f = g ⋆ g̃, f_e(u) = (f(u) + f(−u))/2,

    Q_L(g) = A_L(g) − PR_L(g),     A_L = K + POLE,
    PR_L(g) = Σ_{n < e^{2L}} 2Λ(n) n^{−1/2} f_e(log n),     λ_min(L) := inf_g Q_L(g)/‖g‖².

W3's exact split (PROVED there, CITED-READ): POLE = MEAN + MFORM, PR = MEAN + FLUCT, so Q_L = (K + MFORM) − FLUCT_L with
FLUCT_L(g) = 2∫_1^{e^{2L}} x^{−1/2} f(log x) d(ψ(x) − x): the prime side after the only perturbative cancellation is the
Mellin transform of ψ(x) − x on [1, e^{2L}] against f. "An inequality on Λ over [1, e^{2L}]" therefore acts on Q_L only
through the finite vector (Λ(n))_{n < e^{2L}}, and for 2L ≤ 2 this vector is (Λ(2), Λ(3), Λ(4), Λ(5), Λ(6), Λ(7)) — six
numbers, five of them known to be log 2, log 3, log 2, log 5, log 7 and one zero. There is no asymptotic regime: a "PNT error
term" on [1, 7.39] is a pointwise statement about an explicitly known step function.

**Two-sidedness (PROVED, from W3 Theorem W3.1(b)).** For L ≥ L_A = 0.3716 (CERTIFIED ≤ 0.377, W3 C1) A_L has a negative
eigenvector v_A. POS(L) needs PR_L(v_A) ≤ A_L(v_A) < 0: the comb must put enough weight where f_e^{v_A}(log n) < 0 — a
LOWER bound on Λ at some atoms. In the minimiser's direction g\*_L, where A_L(g\*) = PR_L(g\*) + λ_min is a small positive
number (1.25e−2 at L = 0.5, W1 §5), POS(L) needs an UPPER bound on PR_L(g\*) to precision λ_min. So an inequality family proves
POS(L) only if it bounds the comb from both sides, and the upper side must be exact to λ_min(L) in units of ‖g‖².

**The lower side at T1 is a bound on Λ(2) alone (PROVED).** At 2L < log 3 the only atom is 2, so in A_L's negative directions the
comb must supply PR_L(v_A) = 2Λ(2) 2^{−1/2} f_e^{v_A}(log 2) ≤ a_A(L) < 0, a LOWER bound on Λ(2) (with f_e^{v_A}(log 2) < 0).
The comb Λ(2) = 0 supplies nothing: its form in ζ's frame is A_L itself, indefinite for every L ≥ 0.377 (W3 C1 CERTIFIED at
0.377, nesting; a_A = −0.410 at L = 0.54, −0.430 at 0.549, COMPUTED, Table 1). Any class containing Λ(2) = 0 with ζ's (Γ, Q, r)
therefore has no T1 class theorem. This is used in section 2 (bb's X3-B1).

**Precision needed = the margin.** KT-CX1 v2 item 6: the candidate's error budget at L₁ must be below ζ's certified margin
there. The record's certified margins are W1 §10's upper bounds U_L on λ_min(L) (crossings.md :471–515, last column; 43 rows,
bb re-certified three). Table 1 re-derives them here with the same engine (wcert2 at 2048 bits on the gate-0 N = 96 arb
eigenvector; `ledger_atoms.py`), adds two T1-interior points (L = 0.54, 0.549; vectors produced here with gate-0's engine,
`x3_arbvec.py`), and sets them against W3's radical envelope.

**Table 1. ζ's certified margin against the radical envelope.** U_L = upper end of the certified ball (7 digits, rounded up;
this run; identical to W1 §10's certified arb-vector column at the shared points. W1's binding last column is slightly
smaller for L ≤ 0.675, where its N = 256 witness is better: 9.334165e−7 against 9.342276e−7 here at L = 0.5, 3.750354e−12
against 3.777428e−12 at 0.675; for L ≥ 0.7 the two coincide. Every ratio below uses this run's U_L, so it is conservative by
at most 1–3 % at L ≤ 0.675). Envelope = 16π⁴e^{9L}e^{−2πe^{2L}} (W3 Theorem W3.2, COMPUTED at
grid points, PROVED-sketch for all L, per W3; `ledger_sizes.py`). a_A(L) = λ_min(K + POLE), N = 96 = N = 160 to 4 digits
(COMPUTED). ‖PR_L‖ = operator norm of the prime side on the class (COMPUTED, N = 160; the one-prime value is exactly
log 2/√2 = 0.4901, W3 3.1 PROVED).

| L | 2L | target | U_L (CERTIFIED) | envelope (COMPUTED) | envelope / U_L | a_A(L) | ‖PR_L‖ | atoms inside |
|---|---|---|---|---|---|---|---|---|
| 0.400 | 0.800 | (control) | 1.813363e−4 | — | — | — | 0.490 | 2 |
| 0.500 | 1.000 | KWin2 edge | 9.342276e−7 | 5.36e−3 | 5.7e3 | −0.322 | 0.490 | 2 |
| 0.525 | 1.050 | W4 bank | 2.716470e−7 | 2.80e−3 | 1.0e4 | −0.378 | 0.490 | 2 |
| 0.540 | 1.080 | **T1** | 1.064607e−7 | 1.85e−3 | 1.7e4 | −0.410 | 0.490 | 2 |
| 0.549 | 1.098 | **T1** (top) | 5.625608e−8 | 1.44e−3 | 2.6e4 | −0.430 | 0.490 | 2 |
| 0.550 | 1.100 | T1b (3 just in) | 5.311570e−8 | 1.40e−3 | 2.6e4 | −0.432 | 0.683 | 2, 3 |
| 0.600 | 1.200 | T1b | 1.607803e−9 | 3.01e−4 | 1.9e5 | −0.536 | 0.901 | 2, 3 |
| 0.650 | 1.300 | T1b | 3.962457e−11 | 5.26e−5 | 1.3e6 | −0.636 | 0.901 | 2, 3 |
| 0.675 | 1.350 | T1b (top) | 3.777428e−12 | 2.02e−5 | 5.3e6 | −0.685 | 0.901 | 2, 3 |
| 0.700 | 1.400 | **T2** (log 4 + 0.014) | 4.184404e−13 | 7.30e−6 | 1.7e7 | −0.734 | 1.116 | 2, 3, 4 |
| 0.750 | 1.500 | **T2** | 3.673624e−15 | 7.85e−7 | 2.1e8 | −0.830 | 1.172 | 2, 3, 4 |
| 0.800 | 1.600 | **T2** | 1.655960e−17 | 6.37e−8 | 3.8e9 | −0.927 | 1.219 | 2, 3, 4 |
| 0.900 | 1.800 | **T2** (log 6 + 0.008) | 4.232210e−23 | 1.59e−10 | 3.8e12 | −1.121 | 1.567 | 2, 3, 4, 5, (6) |
| 1.000 | 2.000 | **T2** | 6.282776e−30 | 8.68e−14 | 1.4e16 | −1.324 | 1.931 | 2, 3, 4, 5, (6), 7 |

Reading. (i) The quantity an inequality must control is an O(1) form (‖PR_L‖ = 0.5–1.9, |a_A| = 0.3–1.3) to an absolute
precision of 1e−7 (T1) to 6e−30 (2L = 2). (ii) The radical envelope is the right *shape* (doubly exponential) but the wrong
*size* for scoring: at 2L = 2 an inequality with error 1e−20 would "beat the radical bound" by six orders and still miss
the certified margin by ten. The lead's phrase "beats the radical bound" is read below as "error below U_L", the binding
test (KT-CX1 item 6 says the same). (iii) The float class value is noise from L = 0.8 on (−2e−14 at N = 96; `ledger_sizes.log`):
every T2 statement below is arb.

## 2. Below 2L = log 4: the structural fact and the zero-slack claim

**KT-CX1 v2 §B (CITED-READ, PLAN.md :174–196).** In (1.07, log 3) the prime side is the single term c(2)·f(log 2); in
[log 3, log 4) it is c(2), c(3); multiplicativity first acts at log 4 (Λ(4) = Λ(2)), prime-power support at log 6 (Λ(6) = 0).
So in T1 and T1b an "inequality on Λ" is a statement about the SIZE (and sign) of c(2), c(3).

**Claim (brief, item 2): Ramanujan at 2 gives |Λ_F(2)| ≤ log 2 = ζ's value, zero slack. Checked.**
(PROVED, one line.) If F has an Euler factor at 2 of degree d, Π_j (1 − α_j 2^{−s})^{−1}, then −F'/F has c(2) = Λ_F(2) =
(Σ_j α_j) log 2, and Ramanujan |α_j| ≤ 1 gives |Λ_F(2)| ≤ d log 2, with equality for d = 1 iff |α| = 1. For ζ, d = 1, α = 1.
Consequences, each checked against the ledger:
- (a) **Zero slack on the upper side; slack log 2 on the lower side (X3-B1).** S_2(L) = 2·2^{−1/2} f_e^{g\*}(log 2)/‖g\*‖² is
  CERTIFIED positive at every grid point (Table 2: 0.0042 at L = 0.4 rising to 0.073 at L = 1.0), so the quotient of ζ's frame
  in the direction g\* is strictly decreasing in Λ(2), and over real Λ_F(2) ∈ [−log 2, log 2] the worst value IN THAT DIRECTION is
  +log 2 = ζ's: on the upper side the degree-1 size bound reproduces ζ's p = 2 term exactly. But the same class contains
  Λ_F(2) = 0, and in ζ's frame that comb's form is A_L, indefinite for every L ≥ 0.377 (§1; W3 C1 CERTIFIED + nesting). So
  CT_P over {d = 1, Ramanujan at 2, Λ_F(2) real} is FALSE at every T1 window, and the T1 class question is NOT "c\*_L(Γ, Q, r)
  ≥ log 2" alone: X1a's one-prime function has a lower end too, c_lo > 0 from L = 0.38, and at 2L = 1.07 it pins
  c(2) ∈ [log 2 − 1.2e−4, log 2 + 6.5e−6] (cstar.md 4cd6221f §3.1, §5.1, §8 Q3; CITED-READ via the lead's message, unreviewed).
  The size bound's slack at T1 is therefore 0 above and log 2 below, the latter ≥ 5000 times X1a's lower tolerance. What closes
  the lower side is exact data: unramified at 2, which follows from conductor 1 (fixing ζ's Q); with it, d = 1 + integrality +
  Λ ≥ 0 pin Λ(2) = log 2 — one point, banking, P\* = {ζ}. (The brief's "the class's worst case is ζ itself" holds in g\*'s
  direction only; in v_A's direction the worst point of the class is Λ(2) = 0, with error ≥ |a_A(L)|.)
- (b) **Dropping the degree bound.** Integrality + Λ ≥ 0 + prime-power support without a degree bound admit Λ(2) = 2 log 2
  (and Λ(4) = 2 log 2: a split prime in a quadratic field, or ζ²). In ζ's frame this comb is CERTIFIED indefinite at every
  L ≥ 0.4 in Table 2 (certificate (b): quotient −2.7e−3 at 0.4, −1.25e−2 at 0.5, −1.68e−2 at 0.54, −3.2e−2 at 0.7, −5.1e−2 at
  1.0) and its first crossing is at L ∈ (0.36289, 0.36309] (COMPUTED, N = 96 and 128 agree; `ledger_sizes.py`), 0.016 after
  p = 2 enters — the same mechanism as TW's 0.358 with Λ_TW(2) = 2.68 log 2 (W1 §4.2). So "integrality" alone, at T1, is a
  constraint with slack log 2 at p = 2, i.e. 100 % of Λ(2), which is 1.6e5 times the tolerance 6.3e−6 relative at L = 0.54.
- (c) **Degree 2, both ends.** The integral Ramanujan range at 2 is {0, log 2, 2 log 2}: inert at 2 gives Λ_K(2) = 0, ramified
  gives log 2, split gives 2 log 2, each realised by the Dedekind zeta of a quadratic field (and by ζ·L(s, χ) with χ(2) = −1, 0,
  1). These are genuine L-functions with their own degree-2 Γ-factor and conductor, not ζ's frame; the T1 class theorem for the
  degree-2 Ramanujan class is a positivity statement over these — outcome D(3) of KT-CX1 v2 (open, fake-free, a window-GRH
  statement, Siegel-routed by item 8). The upper-side zero-slack phenomenon is special to d = 1.
- (d) **Finite image, with an indefinite point.** Integrality + Ramanujan + d = 1 + Λ ≥ 0 give Λ(2) ∈ {0, log 2}, Λ(3) ∈
  {0, log 3}, and multiplicativity Λ(4) = Λ(2): at every window the comb's image is finite (2 points at T1, 4 at T1b, 4 on
  [log 4, log 5), 8 at 2L ∈ [log 5, log 7), 16 at 2L = 2). The point Λ(2) = 0 is indefinite in ζ's frame at every T1 window
  (§1), so the finite image is not a class theorem either: "ζ's comb is the worst point" holds in g\*'s direction only, and in
  v_A's direction the point 0 has error ≥ |a_A(L)| (0.41 at L = 0.54), like the size/majorisation row of Table 3. Adding the
  exact input "unramified at 2 (conductor 1)" removes that point and leaves ONE comb at T1 — KT-CX1 v2 item 0(ii) (ruled by the
  user): a finite window image certified point by point is banking. Everything else in sections 3–4 is the quantitative form of
  this: continuous families have O(1) slack on at least one side, the margin is 1e−7 … 1e−30.

**T1 numbers (CERTIFIED).** At L = 0.54 (2L = 1.08): U = 1.064607e−7, S_2 = 0.024271, tolerance on Λ(2) ≤ 4.39e−6 absolute,
6.33e−6 relative; the comb Λ(2) + 2^{−17} is CERTIFIED indefinite (quotient −7.87e−8). At L = 0.549 (2L = 1.098, the top of
T1): U = 5.625608e−8, tolerance ≤ 2.19e−6 (3.16e−6 relative); Λ(2) + 2^{−18} CERTIFIED indefinite (−4.19e−8). By nesting
these certificates hold at every larger L.

## 3. The ledger

### 3.1 Per-atom tolerances (CERTIFIED; `ledger_atoms.py`, `ledger_atoms.txt/json`)

Witness g_L = gate-0's N = 96 arb eigenvector (W1/out/zeta_arb; X3/out/zeta_arb for 0.54, 0.549), made an exact dyadic
Legendre polynomial by `wcert2.exact_witness`; Q_L(g_L)/‖g_L‖² re-certified at 2048 bits (ball; its upper end is U_L of Table 1).
For each atom n inside the window, f_e(log n)/‖g‖² is the exact autocorrelation polynomial evaluated at log n/L in arb;
S_n := 2n^{−1/2} f_e(log n)/‖g‖²; the perturbed comb Λ + t·δ_{log n} has quotient Q/‖g‖² − t·S_n EXACTLY (the form is
linear in the weights), so **tol_n := U_L/S_n is CERTIFIED: for every t > tol_n the comb Λ + tδ_{log n} has a negative
Rayleigh quotient at L** (upper ends used throughout). tol_n is an upper bound on the true tolerance sup{t : POS for Λ + tδ}
(the true minimiser may be more sensitive). "rel" = tol_n/Λ(n).

| L | 2L | U_L | n = 2: S_2 / tol / rel | n = 3: S_3 / tol / rel | n = 4: S_4 / tol / rel | n = 5: S_5 / tol / rel | n = 6: S_6 / tol (abs) | n = 7: S_7 / tol / rel |
|---|---|---|---|---|---|---|---|---|
| 0.400 | 0.800 | 1.81e−4 | 4.21e−3 / 4.3e−2 / 6.2e−2 | — | — | — | — | — |
| 0.500 | 1.000 | 9.34e−7 | 1.81e−2 / 5.2e−5 / 7.5e−5 | — | — | — | — | — |
| 0.525 | 1.050 | 2.72e−7 | 2.15e−2 / 1.3e−5 / 1.8e−5 | — | — | — | — | — |
| 0.540 | 1.080 | 1.06e−7 | 2.43e−2 / 4.4e−6 / 6.3e−6 | — | — | — | — | — |
| 0.549 | 1.098 | 5.63e−8 | 2.57e−2 / 2.2e−6 / 3.2e−6 | — | — | — | — | — |
| 0.550 | 1.100 | 5.31e−8 | 2.59e−2 / 2.1e−6 / 3.0e−6 | 5.87e−10 / 90.5 / 82 (not pinned in g\*'s direction; no lower bound) | — | — | — | — |
| 0.600 | 1.200 | 1.61e−9 | 3.28e−2 / 4.9e−8 / 7.1e−8 | 1.43e−6 / 1.1e−3 / 1.0e−3 | — | — | — | — |
| 0.650 | 1.300 | 3.96e−11 | 3.96e−2 / 1.0e−9 / 1.4e−9 | 8.60e−6 / 4.6e−6 / 4.2e−6 | — | — | — | — |
| 0.675 | 1.350 | 3.78e−12 | 4.27e−2 / 8.8e−11 / 1.3e−10 | 1.48e−5 / 2.5e−7 / 2.3e−7 | — | — | — | — |
| 0.700 | 1.400 | 4.18e−13 | 4.55e−2 / 9.2e−12 / 1.3e−11 | 2.27e−5 / 1.8e−8 / 1.7e−8 | 6.54e−13 / 0.64 / 0.92 (not pinned in g\*'s direction; no lower bound) | — | — | — |
| 0.750 | 1.500 | 3.67e−15 | 5.15e−2 / 7.1e−14 / 1.0e−13 | 4.70e−5 / 7.8e−11 / 7.1e−11 | 4.86e−10 / 7.6e−6 / 1.1e−5 | — | — | — |
| 0.800 | 1.600 | 1.66e−17 | 5.65e−2 / 2.9e−16 / 4.2e−16 | 7.66e−5 / 2.2e−13 / 2.0e−13 | 4.71e−9 / 3.5e−9 / 5.1e−9 | — | — | — |
| 0.900 | 1.800 | 4.23e−23 | 6.56e−2 / 6.5e−22 / 9.3e−22 | 1.55e−4 / 2.7e−19 / 2.5e−19 | 5.36e−8 / 7.9e−16 / 1.1e−15 | 9.84e−13 / 4.3e−11 / 2.7e−11 | 1.04e−22 / 0.41 (not pinned in g\*'s direction; no lower bound) | — |
| 1.000 | 2.000 | 6.28e−30 | 7.31e−2 / 8.6e−29 / 1.2e−28 | 2.48e−4 / 2.5e−26 / 2.3e−26 | 2.03e−7 / 3.1e−23 / 4.5e−23 | 3.40e−11 / 1.9e−19 / 1.1e−19 | 4.78e−16 / 1.3e−14 | 1.31e−23 / 4.8e−7 / 2.5e−7 |

Observations. (i) Every S_n is CERTIFIED positive: at this witness every prime term hurts, as W1 §5 found for its minimisers
(so the "increase Λ(n)" direction is the hurting one everywhere in the table). (ii) At entry an atom is NOT PINNED IN ζ'S
MINIMISER DIRECTION: the certified upper bound on its tolerance is large (n = 3: 82× its weight at 0.55; n = 4: 0.92× at 0.70;
Λ(6): 0.41 absolute at 0.90) and becomes small within ΔL ≈ 0.05–0.1 (n = 3: 82 → 1.0e−3 → 4.2e−6 relative over 0.55 → 0.60 →
0.65; n = 4: 0.92 → 1.1e−5 → 5.1e−9 over 0.70 → 0.75 → 0.80; Λ(6): 0.41 → 1.3e−14 over 0.90 → 1.0). An upper bound on the
tolerance cannot show that an atom is unconstrained (that needs positivity of the perturbed form, a lower bound, not attempted
here). The reading is supported by W2 Lemma 4 (PROVED: an entering atom is bounded by the strip mass) and by W2's COMPUTED
full-form two-sided tolerances at entry (Tables A/B, CITED-READ: 3 at 0.50 → 0.55: (1 − 8.5, 1 + 7.3); 4 at 0.65 → 0.70:
(1 − 0.73, 1 + 0.50)), but W2 also records a modulated minimiser that constrains an entering atom (prime 37 at 1.80 → 1.84 to
(−8.9e−4, +7.5e−4)), so no "unconstrained at entry" is claimed here. (iii) Consistency with W2 (COMPUTED,
independent code and class): W2 Table A gives the joint-scaling tolerance of the old comb at window 0.75 as (−1.3e−11,
+1.1e−13) and at 0.85 as (−6e−17, +1e−16); here the single-atom relative tolerances are ≤ 1.03e−13 (n = 2, L = 0.75) and
≤ 4.2e−16 (0.80); W1's perturbed-ζ control Λ(2)(1 + 10^{−4}) first negative at L = 0.500 against tol_rel(0.5) ≤ 7.5e−5 here
— the orders agree, and the certified values sit where upper bounds should. (iv) Relative to the margin law (W3,
COMPUTED/CONJECTURED ln λ ≈ −9.1 L e^{2L}): the tolerance on Λ(2) falls by a factor e^{−3.2} over 0.50 → 0.55, e^{−5.5} over 0.75 → 0.80 and e^{−16} over
0.90 → 1.00 (Table 2) — the law seen in a different coordinate.

### 3.2 Lemma P: pointwise PNT bounds have slack 0.9057 at p = 2, whatever their constants

**Lemma P (PROVED).** Let 2 ≤ X ≤ 8 and let B: [1, X) → [0, ∞) satisfy |ψ(x) − x| ≤ B(x) for all x ∈ [1, X). Define
ψ_t := ψ + t·1_{[2, ∞)} (the Chebyshev function of the comb Λ + tδ_{log 2}). Then |ψ_t(x) − x| ≤ B(x) on [1, X) for every
0 ≤ t ≤ 5 − log 60 = 0.90566.
*Proof.* On [1, 2), ψ_t = ψ. On [2, X) ⊂ [2, 8), x − ψ(x) is increasing between prime powers and equals, at the atoms,
2 − log 2 = 1.3069, 3 − log 6 = 1.2082, 4 − log 12 = 1.5151, 5 − log 60 = 0.9057, 7 − log 420 = 0.9597 (COMPUTED, exact
closed forms; `ledger_sizes.py`), so min_{[2,8)} (x − ψ(x)) = 5 − log 60. For 0 ≤ t ≤ 5 − log 60: 0 ≤ x − ψ_t(x) = x − ψ(x) − t
≤ x − ψ(x) = |ψ(x) − x| ≤ B(x). ∎

**Corollary (PROVED + CERTIFIED).** Let 𝓕 be any inequality on the comb implied by a pointwise bound |ψ(x) − x| ≤ B(x) valid
for ζ on [1, e^{2L}), 2L ≤ 2.07. Then 𝓕's premises are satisfied by the comb Λ + 2^{−k}δ_{log 2} of certificate (a) at every
L in Table 2 (2^{−k} ≤ 6.25e−2 ≤ 0.9057 at every row), and that comb's window form is CERTIFIED indefinite at L (quotients
−8.1e−5 at 0.4, −1.7e−7 at 0.5, −7.9e−8 at 0.54, −4.2e−8 at 0.549, −3.5e−10 at 0.6, −2.4e−13 at 0.7, −2.2e−15 at 0.75,
−8.5e−18 at 0.8, −1.3e−23 at 0.9, −1.1e−30 at 1.0; `ledger_atoms.txt`). Hence **no pointwise PNT bound, with any constants,
proves POS(L) at any window L ≥ 0.4 on its own**; its error in the minimiser direction is at least 0.9057·S_2(L).

Scope. Lemma P covers POINTWISE bounds on ψ(x) − x. Smoothed explicit-formula bounds — Σ_n Λ(n) w(n) against ∫ w for a weight
w, as the explicit formula with the zero sum dropped or bounded gives — are a separate family; by the same arithmetic (the atom
at 2 carries weight log 2·w(2) and the admissible perturbation adds t·w(2) for t up to the bound's slack, O(1) for every such
bound checked at x ≤ 7.39) each has O(1) slack at p = 2 unless it uses the zeros, which KT-CX1 item 2 forbids. Not certified
separately here.

This is constant-free, which is why the published constants are listed for orientation only:
- Büthe, *An analytic method for bounding ψ(x)*, Math. Comp. (arXiv:1511.02032): |ψ(t) − t| ≤ 0.94√t for 11 < t ≤ 10^{19}
  (CITED-READ, abstract). Its range starts at t = 11 > e² = 7.39: it constrains no window with 2L ≤ log 11 = 2.398.
- Johnston–Yang, *Some explicit estimates for the error term in the prime number theorem* (arXiv:2204.01980):
  |ψ(x) − x| ≤ 9.39 x (log x)^{1.515} exp(−0.8274√log x) for x ≥ 2 (CITED-READ, abstract). At the atoms: 5.41 (x = 2), 13.6
  (3), 23.3 (4), 33.8 (5), 56.8 (7), 61.5 (e²) against the true |ψ − x| = 1.31, 1.21, 1.52, 0.91, 0.96 (COMPUTED): two-sided
  slack ≥ 4.1 at p = 2.
- Fiori–Kadiri–Swidinsky (arXiv:2206.12557): |π(x) − Li(x)| ≤ 9.2211 x√(log x) exp(−0.8476√log x) for x ≥ 2 (CITED-READ,
  abstract; a π-bound, not used).
- Platt–Trudgian, *The error term in the prime number theorem*, Math. Comp. (arXiv:1809.03134): the abstract states no
  constant (CITED-READ, abstract); the theorem's constants are FROM MEMORY and not used. Rosser–Schoenfeld 1962/1975 and
  Dusart 2018: FROM MEMORY, not used.
All of these are designed for large x and are checked by computation on the small range; none is within a factor 4 of the
truth at x ≤ 7.39, and by Lemma P even the truth itself (B = |ψ − x|) admits the barrier comb.

### 3.3 Family-by-family (Table 3)

Definitions used in the table. "Error" E_fam(L) := a lower bound on sup{PR_ν(g_L) − PR_ζ(g_L) : ν a comb admissible under the
family's premises}/‖g_L‖², i.e. by how much an admissible comb can lower the quotient in ζ's minimiser direction; the family
can prove POS(L) only if E_fam(L) < Q_L(g_L)/‖g_L‖² ≤ U_L (necessary, not sufficient). For size/majorisation families the
error is instead the deficit |a_A(L)| in A_L's bottom direction (W3.1(b)). "Ratio" = E/U_L. T2 columns; T1 (L = 0.54) and
T1b (L = 0.60) for comparison. S_2 from Table 2; a_A from Table 1.

| family (premise type) | property it uses | E at 0.54 / U | E at 0.60 / U | E at 0.70 / U | 0.75 | 0.80 | 0.90 | 1.00 | source / label |
|---|---|---|---|---|---|---|---|---|---|
| **explicit PNT**, any pointwise B ≥ \|ψ − x\| (Rosser–Schoenfeld, Büthe, Platt–Trudgian, Johnston–Yang, FKS, or the exact envelope) | mean 1 of Λ (already spent in MEAN, W3) + a pointwise error | E ≥ 0.9057·S_2 = 2.2e−2; ratio **2.1e5** | 3.0e−2; **1.8e7** | 4.1e−2; **9.9e10** | 4.7e−2; **1.3e13** | 5.1e−2; **3.1e15** | 5.9e−2; **1.4e21** | 6.6e−2; **1.1e28** | Lemma P PROVED; certificate (a) CERTIFIED at each L; constants CITED-READ/FROM MEMORY as listed |
| **Brun–Titchmarsh** (Montgomery–Vaughan: π(x; q, a) ≤ 2x/(φ(q) log(x/q)), q < x; π(x + y) − π(x) ≤ 2y/log y) and **Selberg sieve** upper bounds | counts of primes in intervals; upper only | admits Λ(2) → 2 log 2 (counts unchanged; total weight 6.73 vs allowance ≥ 12.8): E ≥ log 2·S_2 = 1.7e−2; ratio **1.6e5** | 2.3e−2; **1.4e7** | 3.2e−2; **7.5e10** | 3.6e−2; **9.7e12** | 3.9e−2; **2.4e15** | 4.5e−2; **1.1e21** | 5.1e−2; **8.1e27** | certificate (b) CERTIFIED at each L; MV form CITED-SECOND (Wikipedia, "Brun–Titchmarsh theorem", attributing Mathematika 20 (1973) 119–134); weighted BT constant FROM MEMORY. One-sided: supplies no lower bound in A_L's negative directions (W3.1(b)) |
| **large sieve / Montgomery–Vaughan mean value** (∫_0^T \|Σ a_n n^{−it}\|² dt = Σ\|a_n\|²(T + O(n)); Hilbert-type inequality with spacing δ_n = log(1 + 1/n)) | L²-size of the prime symbol; spacing of log n (the "integrality/spacing" input) | blind to sign: any use is Q ≥ A_L − Φ, Φ ≥ 0; deficit \|a_A(0.54)\| = 0.41; ratio **3.9e6** | 0.54; **3.3e8** | 0.73; **1.8e12** | 0.83; **2.3e14** | 0.93; **5.6e16** | 1.12; **2.6e22** | 1.32; **2.1e29** | W3 Thm W3.1(b) PROVED, a_A(0.377) < 0 CERTIFIED (W3 C1); a_A values COMPUTED here = W3 §2; MV constants FROM MEMORY (not needed) |
| **Beurling–Selberg** extremal majorants / minorants | band-limited majorants of f_e or of interval indicators | transfer tool only: PR(f_e) ≤ PR(F) for a majorant F; evaluating PR(F) needs a prime-side input — one of the rows above (inherits its error) — or the explicit formula with the zeros (KT-CX1 item 2, circular). With only 5 atoms inside, F = f_e at the atoms is trivially attainable and the step is then empty | same | same | same | same | same | same | FROM MEMORY (Selberg; Vaaler, Bull. AMS 12 (1985)); no row value of its own |
| **integrality + Λ ≥ 0 + prime-power support, no degree bound** | Λ(p^k) ∈ ℤ_{≥0} log p | admits 2 log 2 at 2 (split prime, d = 2): E = log 2·S_2 as in the BT row; crosses at L = 0.363 (COMPUTED) | same | same | same | same | same | same | certificate (b) CERTIFIED; crossing COMPUTED N-stable |
| **integrality + Ramanujan + degree 1** (+ Λ ≥ 0), WITHOUT "unramified at 2" | Λ_F(2) ∈ {0, log 2}, Λ_F(3) ∈ {0, log 3}, Λ(4) = Λ(2), Λ(6) = 0 | upper side (g\* direction): E = 0, ζ's comb is the worst point; LOWER side (v_A direction): the image point Λ(2) = 0 has form A_L, deficit \|a_A(0.54)\| = 0.41, ratio **3.9e6** (CERTIFIED indefinite via W3 C1 + nesting) | 0 / 0.54; **3.3e8** | 0 / 0.73; **1.8e12** | 0 / 0.83 | 0 / 0.93 | 0 / 1.12 | 0 / 1.32 | PROVED (section 2, X3-B1); image finite (2 / 4 / 4 / 8 / 16 points at 2L = 1.08 / 1.2 / 1.4–1.6 / 1.8 / 2.0) with an indefinite point; a class theorem over it is FALSE at T1 |
| **the same + unramified at 2 (conductor 1)** | pins Λ(2) = log 2 exactly (d = 1 + integrality + Λ ≥ 0) | E = 0 on both sides: one comb at T1 (ζ's) | 0 | 0 | 0 | 0 | 0 | 0 | exact data; banking by KT-CX1 v2 item 0(ii); P\* = {ζ} (Kaczorowski–Perelli via CORE, CITED-SECOND) |

Two remarks on the table. (1) The first three rows are O(1) errors against margins of 1e−7 … 1e−30; the ratios are not
"large constants to be improved" but the statement that these families do not see the window form's margin at all: their
slack at p = 2 alone (≥ 0.9 absolute for PNT, ≥ log 2 for the sieve and integrality-without-degree rows) exceeds the needed
tolerance by 1.6e5 (T1) to 1e28 (2L = 2). (2) The last row is the only one below the margin on both sides, and it is below it
by being exact: with "unramified at 2 (conductor 1)" the image at T1 is one comb, certified as a window (banking), not a theorem
about a class of continuous window data. Without that input (the row above it) the finite image contains Λ(2) = 0, whose form in
ζ's frame is A_L, indefinite at every T1 window: the class theorem is false, and "ζ's comb is the worst point" holds only in
g\*'s direction. The exact row is also the one that collapses: in degree 1 with Γ-FE, a(1) = 1 and a pole, P\* = {ζ}
(Kaczorowski–Perelli via CORE, CITED-SECOND), so "integrality + Ramanujan + d = 1 + conductor 1" as a class is ζ's comb with
X1a's (Γ, Q, r) room — and X1a's certified c(2) interval at 2L = 1.07, log 2 + [−1.2e−4, +6.5e−6], says how little room the comb
has on either side.

## 4. What is genuinely exploitable, and the size of the gap

**Exploitable (error 0 < U_L): exact inputs only.** Three exact statements have zero error at every window and are therefore
the only arithmetic inputs below the margin:
- Unramified at 2 (conductor 1): closes the LOWER side at p = 2 (section 2(a)); with d = 1 + integrality + Λ ≥ 0 it pins
  Λ(2) = log 2, i.e. ζ's comb at T1. This is the banking input, not a class input.
- Λ(4) = Λ(2) (d = 1 multiplicativity), acting from 2L = log 4 = 1.386. The certified UPPER bound on the tolerance of Λ(4) is
  0.92 relative at L = 0.70, 1.1e−5 at 0.75, 5.1e−9 at 0.80 (Table 2): at 0.70 the relation is not pinned in ζ's minimiser
  direction, and from 0.75 any violation above 1.1e−5 is certified indefinite. No lower bound on the tolerance is certified, so
  "the window cannot see Λ(4) at 0.70" is not claimed; W2's COMPUTED two-sided tolerance for 4 at 0.65 → 0.70, (1 − 0.73,
  1 + 0.50), supports the reading.
- Λ(6) = 0 (prime-power support), acting from 2L = log 6 = 1.792. Certified upper bound on the tolerance of Λ(6): 0.41 absolute
  at L = 0.90, 1.3e−14 at L = 1.0; same reading.
What the two relations buy: dimension. At 2L = 2 the comb has six entries; with the two relations four are free (Λ(2), Λ(3), Λ(5), Λ(7)),
and EP5 — multiplicative at 2 (its local factor at 2 is (1 − 4^{−s})^{−1}, a(2) = a(8) = 0, a(4) = a(16) = 1, so Λ_EP5(4) =
2 log 2 is degree-2-consistent; derived here from a(n) = r_Q(n)/2, Q = m² + 5n², and checked against W1's quoted
Λ_EP5(4) = 1.386, Λ_EP5(6) = 3.584) but with Λ_EP5(6) = log 36 ≠ 0 (W1 §4.2, CITED-READ) — is first *distinguishable* from a
multiplicative comb at 2L = log 6, while its form stays positive to L = 1.494 (W1 CERTIFIED). What they do not buy:
precision. Each free weight still needs tol_n(L) (Table 2), and no inequality family supplies it. X2 can use the two relations
to reduce the class image's dimension and nothing more from this ledger.

**Not exploitable anywhere in T1, T1b, T2.** Table 3: the gap between every continuous inequality family's error and the
margin is 1e5 (T1) … 1e28 (2L = 2) for PNT and sieve families, 4e6 … 2e29 for size/majorisation families; Beurling–Selberg
inherits; the one family with error 0 is the finite-image (banking) one. For X4's obstruction, in KT-CX1 v2's class form and
with the scope sentence (PLAN.md §C): "no inequality on Λ whose premises are satisfied by the comb Λ + 2^{−k}δ_{log 2}
(k as in certificate (a)) proves POS(L) at the window L; every pointwise PNT bound valid for ζ on [1, e^{2L}) is such an
inequality (Lemma P); every sieve or size bound admitting Λ(2) = 2 log 2 (certificate (b)) is such an inequality." The
witnesses are CERTIFIED combs, not L-functions: this bars inequalities, not objects, and the scope sentence's caveat applies —
an argument using ζ's exact data (a(n) ≡ 1, the comb itself) is not barred, and by the last row of Table 3 that is exactly
the banking case.

## 5. What is not established (and the limits of the ledger)

- The tolerances tol_n(L) are CERTIFIED upper bounds on the true tolerance (the true minimiser direction may be more
  sensitive; the N = 96 class is gate-0's). Lower bounds on tolerances would be positivity theorems for perturbed combs and
  were not attempted; hence nothing here shows that any atom is unconstrained at entry (X3-B2), only that it is not pinned in
  ζ's minimiser direction by these certificates.
- The lower side (X3-B1) is established in ζ's frame only: "Λ(2) = 0 is indefinite at T1" uses W3 C1 (a_A(0.377) < 0,
  CERTIFIED) and nesting, with a_A(0.54) = −0.410 COMPUTED here. For a class whose (Γ, Q, r) differ from ζ's the lower side is
  X1a's c_lo(Γ, Q, r), not this memo's.
- X1a's numbers (cstar.md 4cd6221f: c_lo > 0 from L = 0.38; c(2) ∈ log 2 + [−1.2e−4, +6.5e−6] at 2L = 1.07; c_hi − log 2 ≤
  4.3674e−6 at L = 0.54, N = 128) are quoted from the lead's message and bb's review, not read from cstar.md here; they are
  unreviewed. X3's N = 96 upper tolerance 4.39e−6 at 0.54 lies just above X1a's N = 128 value, as a smaller class must.
- U_L is re-derived with W1's engine on W1's vectors (and two vectors produced here with gate-0's engine); bb re-certified
  three W1 rows at 2048 bits (gate0.md Memos of record). The two new rows (0.54, 0.549) are same-session, unreviewed.
- The "error" of a family in Table 3 is a lower bound on its slack in one direction (the barrier reading: its premises admit
  an indefinite comb). It is not a claim about the best possible use of the family combined with other inputs; the scope
  sentence governs. In particular the table does not and cannot bar an argument that uses the comb itself.
- Lemma P uses ψ(x) < x on [2, 8) (true; computed at the atoms with closed forms) and the hurting sign S_2 > 0 at the
  witness (CERTIFIED per row). For a perturbation of Λ(n), n ≠ 2, the same lemma holds with the constant min_{[n, 8)}(x − ψ)
  (0.9057 for n ≤ 5, 0.9597 for n = 7); only n = 2 is used in the certificates.
- Published constants: Büthe, Johnston–Yang, FKS are CITED-READ from arXiv abstracts (not the papers); Platt–Trudgian's
  constants, Rosser–Schoenfeld, Dusart, the weighted Brun–Titchmarsh constant, the Montgomery–Vaughan mean value constant
  (3πn), the large sieve constant and Vaaler's Beurling–Selberg statements are FROM MEMORY and are NOT load-bearing anywhere.
- The envelope column (Table 1) is W3's COMPUTED grid-point value of a PROVED-sketch bound; the ratio envelope/U_L is
  COMPUTED. The COMPUTED crossing 0.363 of the 2 log 2 comb is float bisection at N = 96/128; its CERTIFIED counterpart is the
  negative quotient at L = 0.4 (and every L ≥ 0.4 in Table 2).
- No class margin m_P(L) (PLAN.md §3 X3 "where X1 has it") is used beyond the X1a quotations above: X1's tables were not on
  disk when the first version was written. When X1a's c\*_L(Γ, Q, r) (both ends) is of record, the T1 rows of Table 3 should
  be re-read with the class's worst (Γ, Q, r) in place of ζ's; the comb-side conclusion (zero slack above, log 2 below, at d = 1)
  does not change.
- Nothing here passes or fails KT-CX1: this is a ledger of precision, an input to X2 (what any mechanism must beat) and X4
  (the gap per family and window). conjecture1_proved = False.

## 6. Label summary

PROVED: Lemma P and its corollary; |Λ_F(2)| ≤ d log 2 under Ramanujan; the two-sidedness remark and its T1 form (Λ(2) = 0
gives A_L; given W3.1(b)/C1); the finite-image count and its indefinite point; exactness of Q_t = Q − tS_n. CERTIFIED (arb, 2048 bits): U_L at 14 windows; S_n and tol_n at every atom in
Table 2 (39 certified negative quotients in `ledger_atoms.txt`: certificates (a) at 14 windows, (b) at 14, (c) at 11; one
non-certificate, Λ(3) → 2 log 3 at L = 0.55, correctly positive at entry). COMPUTED: a_A(L), ‖PR_L‖, envelope values, the
2 log 2 crossing bracket, x − ψ(x) at the atoms, Johnston–Yang values. CITED-READ: PLAN.md, gate0.md, margin.md,
hecke_step.md, crossings.md (locations given inline); Büthe, Johnston–Yang, FKS, Platt–Trudgian abstracts (arXiv).
CITED-SECOND: Montgomery–Vaughan's Brun–Titchmarsh (Wikipedia); Kaczorowski–Perelli (via CORE/PLAN). FROM MEMORY: as listed
in section 5.

## 7. Reproduce

    cd cx1/X3/out
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
    /usr/bin/python3 x3_arbvec.py 0.54; /usr/bin/python3 x3_arbvec.py 0.549    # gate-0 engine, N = 96, 768 bits -> zeta_arb/ (12 s each)
    /usr/bin/python3 ledger_atoms.py > ledger_atoms.log                          # CERTIFIED ledger (Table 2, certificates), ~25 s
    /usr/bin/python3 ledger_sizes.py > ledger_sizes.log                          # COMPUTED companion (Table 1 columns, Lemma P constants, 2 log 2 crossing), ~60 s

python3 3.9.6, numpy 1.23.5, scipy 1.13, python-flint 0.6.0 (the environment W1's engine was written in). Imports from
`ww1/W1/out` and `gate0/weil_ladder` are read-only. Outputs: `ledger_atoms.{json,txt,log}`,
`ledger_sizes.{json,log}`, `zeta_arb/L0.5400_N96_p768.json`, `zeta_arb/L0.5490_N96_p768.json`, `arbvec_*.log`.
