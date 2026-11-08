# CX-1 / X2: candidate class theorems and ζ-only inequalities at T1, T1b, T2, written down and scored

2026-10-18. Round CX-1 (lead: the Riemann researcher, [session id]), track X2 as briefed by the lead
(PLAN.md §3 X2 as amended by Addendum 1 §F). One agent (`cx1-X2`, Fable 5.1), one session, **unreviewed** until bb (the Riemann
Auditor) records this memo. **conjecture1_proved = False. Nothing here is progress on RH**: this memo constructs candidates, scores
them on paper against the kill tests of record, and states whether the stop rule fires. It proves no positivity theorem.

**Revision 4 (2026-10-18, on bb's review [auditor's tree]/review_cx1/X2/REVIEW_X2.md 555a7f0b of c5e6f05b with a delta check of df6cc981; pre-edit copy
`out/scoring_pre_v4.md`, md5 df6cc981).** Binding item X2-B1 applied: the claim "a T1/T1b candidate run on F_z (or TW) fails at no acting
step" contradicted §1.3 — inside E + N + R the bound c(2) ≤ d·log 2 is derived from N on ALL prime powers, including those outside the
window — and is restated everywhere as "fails at no step for in-window-only candidates; rejected at the N-step by candidates using the
derived bound" (§2.1(γ); §4.1 items 3, 5 and the calibration row; §6 item 6), with the note that for A1 the derivation needs E, absent from
P_A1. Wording: Ec2 is cited wherever "Ramanujan" is used in a scoring cell or lemma. New record: bb's arb re-certification of the
load-bearing certificates ([auditor's tree]/review_cx1/recert/RECERT_CX1.md ae836a7c: F₂₀₀, F₅₀, F₃, F₂, the {S,R} member [1,2,4,4,4], X3's
(a)/(b) at 0.54 and 0.549, X1a's ζ-frame pinning at 0.535 and 0.5493, W3 C1 which covers F₀) is cited where those certificates are used.
bb verified Lemma M case by case with rev 3's derivation, F₀'s membership and Q^{F₀} = A_L, B1's two negatives against X5's recorded
chords, and that the stop rule fires; bb ruled that no further erratum is needed. No verdict changes.

**Revision 3 (2026-10-18, after the lead's update; pre-edit copy `out/scoring_pre_v3.md`, md5 c5e6f05b).** Applies (a) erratum Ec2 =
PLAN.md Addendum 4 (user-approved): "Ramanujan" means a(n) ≪ n^ε and the Euler-product growth clause is not a lattice property; under it
X1b's F_z fails exactly one lattice property, Λ ≥ 0, and bars every node dropping it; (b) X1b's record status: lattice.md 04279fc6 is
RECORDED (REVIEW_X1b.md 7355e505; F_z's membership and witnesses confirmed by bb; cite F_z with z ≠ −3 and L\* ≤ log 2/2 + 1.45e−4 as
certified, 0.3467188 at z = 50, 200); (c) X5's record status: rigidity.md b579e2c9 is RECORDED (REVIEW_X5.md 248662d2): Lemma B and the
Theorem confirmed at sketch level and unconditional, the density step PROVED, Lemma A's hypothesis corrected to limsup W(g_L) ≤ 0
(unconditional; → 0 only under RH), and the Theorem holds for any FE object (not ζ-specific). The earlier versions eaabf6f3 and c1d717c9
are what I read in full; the deltas are taken from bb's record notes (read), not from a second full read. Changed: header; §0 items 7, 8;
§1.3 (hypothesis of Lemma M); §2.1 (A1's property list); §2.4; §3.2; §4.1 items 0, 3, 5 and verdict rows; §6 items 4–6; §7; §8. No
verdict changes; the stop rule still fires.

Inputs read in full this session (md5 at reading; review status in brackets): `cx1/PLAN.md` 92ffcd4d at first reading,
e45cf3fa with Addendum 4 (Addendum 1 = KT-CX1 v2 in force; Addendum 2 errata; Addendum 3 erratum Ec1: c\* is the two-sided interval
I_L = [c_lo, c_hi]; Addendum 4 erratum Ec2: Ramanujan = a(n) ≪ n^ε) [in force]; `cx1/X1a/cstar.md` 4cd6221f [RECORDED by bb];
`cx1/X3/ledger.md` 69be69f9 [RECORDED]; `cx1/X1b/lattice.md` eaabf6f3 read in full, 04279fc6 RECORDED (delta per bb);
`cx1/X5/rigidity.md` c1d717c9 read in full, b579e2c9 RECORDED (delta per bb); `cx1/notes/rigidity.md` b8a3b17a (lead's
design note); `ww1/gates/gate0.md` bf01c550 (WW-1's
gate of record, verdict NO); `ww1/W2/hecke_step.md` 5902abd8 §6–§7 (the precedent for the scoring tables); `ww1/PLAN.md`
Addenda 2–3 (KT-WW1 v2 and erratum Ew1, the test for Type (B)); `CORE.md` 263fc7da :36–44 (closure rule, quoted by PLAN).
W1's `wf64.py`/`wobjects.py` and X1a's `cstar_lib.py` were imported read-only for the checks. Nothing was written outside
`cx1/X2/`. No Lean, no git.

Labels: **PROVED** (argued here, elementary), **PROVED-sketch** (as the record uses it), **CERTIFIED** (python-flint ball arithmetic by
the memo named; nothing is certified in this memo), **COMPUTED** (float64 on W1's Legendre class, N = 96, `out/x2_checks.py`; noise
~1e-12; class-restricted), **CITED-READ** (file read this session, location given), **CITED-SECOND**, **FROM MEMORY**. Every number not
labelled otherwise is quoted from the memo named with its label there.

Scripts: `out/x2_checks.py` (python3 3.9.6, numpy 1.23.5, scipy 1.13.1; BLAS pinned to one thread at the top of the script and in the
launching shell; one process; 1.3 s wall) writes `out/x2_checks.txt` (md5 18133ad0) and `out/x2_checks.json`. Checks 1–3 are quoted in
§3.1, §2.2, §2.4. Pre-edit copy of the first complete version: `out/scoring_pre_v2.md` (this revision corrects three cells of §4.1 where
on-record fakes had been placed one property away from P although they also break the local-root Ramanujan bound, adds check 1(c′), and
fixes a garbled TW value in §3.1).

---

## 0. One screen

**Verdict of this track: the stop rule of KT-CX1 v2 (Addendum 1 §E, CXK8) FIRES.** No candidate passes items 0–6 and 8 jointly on
paper, including item 5 and the calibration run; the round's output is X4's obstruction with its exact scope (PLAN §C, §D).

1. **Three Type (A) candidates were written down** (§2): A1 at T1 over the largest degree-1 class the record leaves room for (X1b's
   node {E}: Γ-FE, Λ ≥ 0, integrality, a(1) = 1, pole data, Ramanujan a(n) ≪ n^ε (Ec2); no Euler product
   required), decided by X1a's interval I_L; A2 at T1b over P\* in degree ≤ 2 (ζ and the quadratic ζ_K), decided by the two-prime
   region; A3 at T2 over the same class, where multiplicativity first acts. Each says exactly what the class theorem would assert.
2. **Every Type (A) candidate decomposes frame by frame into (i) POS_ζ(L₁) in ζ's own frame, which is banking (item 0(i)/(ii);
   X1a §6 Q3, RECORDED), and (ii) frame-positivity statements for other (Γ, q, r) over genuine L-functions or over unknown members**:
   in degree 1 there are no known members other than ζ (Dirichlet L fail Λ ≥ 0; Hamburger, READ by X1b via Perelli, pins ζ's Γ-datum to
   ζ), so (ii) is empty-or-unknown and the candidate is either a collapse (item 4) or a statement about objects nobody has exhibited; in
   degree 2, (ii) is a window-GRH statement for the quadratic fields (outcome D(3), Siegel-routed, item 8).
3. **Lemma M (PROVED, §1.3).** In degree ≤ 2, Euler product + Λ ≥ 0 + integrality + the local-root bound (derived from Ramanujan
   a(n) ≪ n^ε, Ec2, inside E + N) make the window image at
   p = 2 FINITE at every window: {(Λ(2), Λ(4))} = {(0, 2 log 2), (0, 0), (log 2, log 2), (2 log 2, 2 log 2)}, the three ζ_K types and one
   degenerate point. So at T2 a "multiplicative inequality" over these classes is an exact finite case analysis, not an inequality;
   multiplicativity acts only by reducing the image (X3's "dimension, not precision", now at the class level). The class theorem's
   whole content is archimedean: frame positivity at a threshold conductor per Γ-shape, extended to all larger conductors by X1a's
   nesting lemma 2(b) (PROVED there).
4. **The degree-2 frames at T1b (COMPUTED, §2.2).** The nine integral two-prime points (m₂ log 2, m₃ log 3), m ∈ {0, 1, 2}, are all
   admissible at 2L = 1.38 only from q > 8.48 (Γ_C, imaginary fields) and q > 16.37 (Γ_R(s)², real fields); below that the fields
   D = −3, −4, −7, −8 and 5, 8, 12, 13 are positive only at their own (χ_D(2), χ_D(3)) point — object-specific data, exactly as X1a found
   for the degree-1 characters below q = 9 (even) / 7 (odd). Every ζ_K with |D| ≤ 33 computed is positive through L = 0.75 (as GRH
   predicts; COMPUTED, class-restricted, N = 96).
5. **No argument exists for any Type (A) candidate.** The only argument structure available (nesting in q + a full-class positivity
   theorem at the threshold frame per image point + ζ's own certificate) has none of its positivity theorems on record for any frame
   other than ζ's (X1a §5.4 says why its class-restricted certificates do not extend). So items 1 (explicit m_P) and 6 (an error budget)
   cannot be scored as passes for any candidate, and item 5's calibration run has no mechanism to run.
6. **Three Type (B) candidates were written down** (§3) and all collapse into banking or into one-sided bounds: B1 (transport across
   log 4 via Λ(4) = Λ(2)): the two-prime comb continued past log 4 with Λ(4) := 0 is indefinite at L = 0.70 (COMPUTED −2.5e−10; CERTIFIED
   by X5's e₄ chord, unreviewed), a comb with Λ(2) = Λ(4) inside X1a's CERTIFIED T1b needle is indefinite at 2L = 1.40 (COMPUTED −2.7e−10,
odd block; X5's d₂₄ chord), and
   the only universal bound on the new atom costs log 2·‖g‖² against a margin 4e−13 (slack 0.693); B2 (X5's radical functions): the
   radical gives exact identities and the UPPER bound W(h_L)/‖Φ_L‖² on λ_min (W3.2), never a lower bound; B3 (the exact recursion
   Λ ⋆ 1 = log plus "unramified at 2"): determines ζ's comb exactly and is W2's S_sieve (vacuous, not a mechanism; CITED-READ).
7. **A second FE-only fake, F₀ := ζ(s)(1 − 2^{−s})** (§2.4): Euler product, Λ ≥ 0, integral, a(1) = 1, simple pole, Ramanujan (indeed
   |a(n)| ≤ 1) all PROVED; no Γ-FE (PROVED, X1b L7's argument). Its window form in ζ's frame is the prime-free form A_L, CERTIFIED
   negative at L = 0.377 (W3 C1, bb re-ran). X1b's F₂ = ζ(1 + 2^{−s}) (0.363125, RECORDED) already fails only Γ under Ec2; F₀ adds the
   complementary witness: it fails through the LOWER end of X1a's interval (c(2) = 0 < c_lo, the Ec1 side) rather than F₂'s upper end
   (2 log 2 > c_hi), it is indefinite at every L ≥ 0.377 by W3.1(b) (no crossing to locate), and it satisfies the degree-1 size bound
   |a(n)| ≤ 1 that F₂ and TW violate. Both barriers are frame-convention dependent (item 0(iii)): in a conductor-4 frame F₀'s comb is
   admissible through T1 (COMPUTED).
8. **Ec2 and the size of a(2).** Under Ec2 the lattice property R is a(n) ≪ n^ε, which bounds nothing at a single prime; the degree bound
   |Λ_F(2)| ≤ d log 2 (X3's lemma, local roots |α_j| ≤ 1) is DERIVED inside nodes keeping E and N (X1b L6: E + N + R ⇒ growth clause;
   §1.3 here), and is unavailable once N is dropped or E is absent. Consequences: Lemma M holds in P\* (A2, A3) but not in A1's node {E},
   whose property image at p = 2 is all of ℤ_{≥0}·log 2; and F_z ∈ C_{P\*∖{N}} (bb-confirmed) bars every node dropping Λ ≥ 0 at
   B ≤ log 2/2 + 1.45e−4, one property away from P\*.
9. **Which items every candidate fails jointly (§5):** Type (A): 0 (banking in ζ's frame; finite image per conductor), 1, 6, and 5's
   calibration clause (no mechanism); A1 also 4; A2/A3 are outcome D(3). Type (B) under KT-WW1 v2: B1 fails 1, 3, 6; B2 fails 1 (and
   produces only upper bounds); B3 fails 3 (vacuous) and 6 (per-window). Calibration (i) is passed by none.
10. **For X4 (§6), in the class form only:** the T1 reduction of X1a extends to T1b and T2 by Lemma M and the thresholds of §2.2; the
    "transport" obstruction at log 4 is an exact statement with certified constants; F₀ sharpens node {Γ}'s barrier and its witness;
    the scope sentence of PLAN §C applies to every line.

---

## 1. What a candidate at each target is

### 1.1 The form and the targets (CITED-READ: PLAN §B; X1a §1–2; X3 §1; X5 §1)

Q_L^F(g) = arch_{Γ,q}(g) + r·pole(g) − Σ_{log n < 2L} c_F(n) A_n(g), A_n(g) = 2n^{−1/2} f(log n), f = g ⋆ g̃, supp g ⊂ [−L, L],
c_F(n) = Λ_F(n). Only the atoms with log n < 2L enter (f(2L) = 0). Targets: T1: 2L₁ ∈ (1.07, log 3) — one atom, c(2); T1b: [log 3, log 4)
— c(2), c(3); T2: ≥ log 4 — c(4) enters, and Euler-product multiplicativity first has something to act on (Λ_F(4) against Λ_F(2)).
X1a's interval I_L(Γ, q, r) (both ends, Ec1) decides T1 frame by frame; its two-prime region R_L decides T1b; X5's body S_L is the general
object (both are its slices, X5 Fact 4). Nesting in L (X1a 2(a), X5 Fact 2) means "positive for all L ≤ L₁" is decided at L₁.

### 1.2 ζ's own constants (the budgets any candidate meets; CERTIFIED by X1a, X3, X5 as marked)

| 2L | ζ's margin U_L (X3 Table 1, CERTIFIED) | admissible c(2) around log 2 (CERTIFIED outer bounds) | source |
|---|---|---|---|
| 1.07 (T1 low) | — (W4 bank) | [−1.19e−4, +6.5e−6] | X1a §5.1; re-certified by bb (RECERT_CX1 ae836a7c) |
| 1.098 (T1 top) | 5.63e−8 | [−5.6e−5, +2.15e−6] | X1a §5.1; X3 tol ≤ 2.2e−6; both re-certified by bb (RECERT_CX1 ae836a7c) |
| 1.38 (T1b top) | not certified; float 1.05e−12 at the noise floor (X1a §4.1) | [−1.82e−9, +2.36e−11] with c(3) = log 3; c(3) ∈ log 3 + [−6.1e−7, +5.4e−8] | X1a §4.1/§5.5 |
| 1.40 (T2 first) | 4.18e−13 | Λ(2): [−7.2e−10, +9.2e−12]; Λ(4): [−0.486, +0.336] (chord × 2) | X5 Table A (T_± CERT, w-coordinates × √n) |
| 1.50 | 3.67e−15 | Λ(2): [−9.1e−12, +7.1e−14]; Λ(4): [−3.5e−5, +7.1e−6] | X5 Table A |
| 2.00 | 6.28e−30 | Λ(2): [−3.4e−26, +8.0e−29] | X5 Table A |

### 1.3 Lemma M: the finite image of multiplicativity in degree ≤ 2 (PROVED)

Let F have an Euler product with local factor at 2 of degree d_2 ≤ 2, L_2(T) = Π_j (1 − α_j T)^{−1}, so Λ_F(2) = (Σ α_j) log 2 and
Λ_F(4) = (Σ α_j²) log 2. Impose: integrality (a(2) = Σ α_j ∈ ℤ, a(4) = Σ_{i ≤ j} α_i α_j ∈ ℤ, hence e₂ := Π α_j = a(2)² − a(4) ∈ ℤ for
d_2 = 2), the local-root bound |α_j| ≤ 1, Λ ≥ 0 at 2 and 4. **Where the local-root bound comes from (Ec2).** It is not a lattice property;
inside any node keeping E, N and R (= a(n) ≪ n^ε) it is derived: X1b's L6 (PROVED there, RECORDED) gives Λ_F(p^k)/log p ≤ k·a(p^k) ≪
p^{kε} for all k, and if some |α_j| = r > 1 the power sums Σ_j α_j^k of the dominant roots are not o(r^k) along all k (finitely many
roots of maximal modulus; their normalised power sums are a non-zero almost-periodic sequence), contradiction; so max |α_j| ≤ 1
(PROVED-sketch, the standard argument). Hence Lemma M applies to every node keeping E, N, R — in particular to P\* and to A2, A3 — and NOT
to nodes dropping N or lacking E.
- d_2 = 1: α ∈ ℤ, |α| ≤ 1, α ≥ 0: α ∈ {0, 1}; (Λ(2), Λ(4)) ∈ {(0, 0), (log 2, log 2)}. In both cases Λ(4) = Λ(2).
- d_2 = 2: (a(2), e₂) ∈ ℤ² with |e₂| ≤ 1 and both roots of T² − a(2)T + e₂ in the closed unit disc; Λ(2) ≥ 0 forces a(2) ≥ 0; Λ(4) =
  (a(2)² − 2e₂) log 2 ≥ 0. Cases: e₂ = 0: roots a(2), 0, so a(2) ∈ {0, 1}: points (0, 0) and (log 2, log 2). e₂ = 1: a(2)² ≤ 4 and
  Λ(4) ≥ 0 needs a(2)² ≥ 2: a(2) = 2 (roots 1, 1): (2 log 2, 2 log 2); a(2) ∈ {0, 1} gives Λ(4) < 0 (roots ±i, resp. e^{±iπ/3}): excluded by
  Λ ≥ 0. e₂ = −1: roots real with product −1 and both |·| ≤ 1 forces {1, −1}: a(2) = 0: (0, 2 log 2); a(2) = ±1 gives roots (±1 ± √5)/2,
  violating |α| ≤ 1.
So the image at p = 2 is **{(0, 2 log 2), (0, 0), (log 2, log 2), (2 log 2, 2 log 2)}**: inert, (degenerate), ramified, split — the three
quadratic-field types and one point no P\* member on record realises. Same at every prime p (replace log 2 by log p). ∎
Consequences. (a) The window image of P\* ∩ {degree ≤ 2} at ANY window is finite per (Γ, q, r): 4 points per prime inside (X3 §2(d) is
the degree-1 case, 2 points per prime). (b) The relation Λ(4) = Λ(2) is forced in degree 1 and holds for the ramified point in degree
2; multiplicativity's only effect on the class image is to cut the 3 × 3 = 9 a-priori integral points (Λ(2), Λ(4)) ∈ {0, log 2, 2 log 2}²
down to 4. (c) Without N (or without E) the local-root bound is not available and a(2) is any integer: X1b's F_z (RECORDED) has bounded
coefficients, a(2) = z + 1, and fails only N; so the finite image is a property of the nodes keeping E and N, exactly the nodes the
record finds fake-free (X1b §6(d)), and the nodes dropping N are barred at B ≤ log 2/2 + 1.45e−4 by F_z.

---

## 2. Type (A) candidates

### 2.1 A1 — T1, the largest degree-1 class the record leaves room for, decided by I_L

**P_A1** = {Γ: Selberg-type Γ-FE of degree 1 with shape Γ_R(s) or Γ_R(s+1) and conductor q ∈ ℕ; S: (s−1)^r F entire of finite order with
r ∈ {0, 1} and, if r = 1, a simple pole at 1 only; N: Λ_F(n) ≥ 0 for all n; I: a(n) ∈ ℤ; U: a(1) = 1; R: a(n) ≪ n^ε (Ec2)}. No Euler
product is required: C_{P_A1} is X1b's node {E} in degree 1 (its largest degree-1 node keeping N and Γ; the nodes dropping N or Γ are
barred at B ≤ log 2/2 + 1.45e−4 / 0.363125 by X1b's F_z (z ≠ −3) / F₂, RECORDED, and at B ≤ 0.377 by F₀ of §2.4 for Γ). ζ ∈ C_P. (The
first version of this memo added the degree-1 size bound |a(n)| ≤ 1 to P; under Ec2 that is not a lattice property, and without E the
record has no way to derive it, so it is dropped.)

**CT_{A1}(L₁), 2L₁ ∈ (1.07, log 3):** for every F ∈ C_P, Q_L^F ⪰ 0 for all L ≤ L₁. In window data (one atom): c_F(2) = a(2) log 2 with
a(2) ∈ ℤ_{≥0} (I, N; no lattice property bounds it, §1.3(c)), so the claim is: **for every frame (Γ, q, r) realised by a member, the
realised a(2)·log 2 lies in I_{L₁}(Γ, q, r)**. Since every I_L is bounded above (X1a §0 table), the theorem is FALSE in any frame as soon
as a member with a(2) log 2 > c_hi(Γ, q, r) exists; none is known (nor any member at all besides ζ).

**Members and image.** (i) Frame (Γ_R, 1, 1): by Hamburger (CITED-READ via X1b §3: Perelli 2016 Thm 2.1; the primary is FROM MEMORY
per PLAN) every member with ζ's Γ-datum and (s−1)^m F entire is cζ, so the image there is ζ's point (log 2) and the theorem there is
POS_ζ(L₁) (X1a §6 Q3, RECORDED: "banking under item 0(ii)"); the point 0 (A_L, CERTIFIED indefinite from L = 0.377, W3 C1) is in the
PROPERTY image but no member realises it, because Hamburger forbids an entire F with ζ's FE. (ii) Frames (Γ_R or Γ_R(s+1), q ≥ 2, 0): a
pole forces q = 1 in degree 1 (X1a §0; KP via Soundararajan READ by X1b), so every other member is entire. Dirichlet L-functions are NOT
members (Λ_χ(p) = χ(p) log p < 0 for χ(p) = −1: N fails; CORE: P\* = {ζ} in degree 1). Known members other than ζ: NONE (X1b §6: node {E}
undetermined; "N on all n is the obstacle to a construction"; L2(b) PROVED-sketch: ζ·P(2^{−s}) with P non-constant FE-symmetric fails N).
(iii) If a member with (Γ_R, q, 0), q ∈ {4, …, 8}, and a(2) = 1 existed, CT_{A1} would be FALSE at T1's top: X1a §5.3 CERTIFIED (R,8,0,+log 2)
and (R,5,0,+log 2) indefinite at L = 0.549 (and (R, q ≤ 3, 0) EMPTY for every c(2)). So the candidate must either prove no such member
exists or restrict q ≥ 9 (even) / q ≥ 7 (odd): X1a §4.3 thresholds 8.75 / 5.15 for the range [−log 2, log 2], and these are the
thresholds for {0, log 2} as well up to the "0 ∈ I" column (6.27 / 3.73).

**The only argument structure available.** (α) In ζ's frame: POS_ζ(L₁). On record only as per-window certificates (KWin2 at 2L ≤ 1
proved on main; W4's 1.05/1.07 banked, local, ungranted): banking. (β) In the other frames: for each shape and r = 0, one full-class
positivity theorem "B_{Γ,q₀,0} − c A₂ ⪰ 0 on L²[−L₁, L₁] for c ∈ {0, log 2}" at the threshold q₀, extended to all q ≥ q₀ by X1a 2(b)
(PROVED: B_q = B_{q₀} + log(q/q₀)‖g‖²). No such theorem exists on record for any frame but ζ's (X1a §5.4: the class-restricted Cholesky
certificates at N = 64 do not extend; closing them "needs a theorem (a tail estimate in N, or an argument like KWin/KWin2's minorant)").
(γ) There is no step in which N or I is used other than to shrink the image to ℤ_{≥0}·log 2 (a pinning), and R does nothing at a
single prime (Ec2). X1b's F_z (RECORDED; z ≠ −3) shows the mechanism that a member with large a(2) would trigger, at (R, 4, 1): c(2) =
(1 + z) log 2 crosses at 0.3467188 for z = 50, 200 (CERTIFIED; re-certified by bb, RECERT_CX1 ae836a7c), and F_z's only lattice defect, N,
sits at n = 4 (Λ(4) < 0): invisible to an in-window-only candidate at T1; a candidate using the derived bound c(2) ≤ d·log 2 of §1.3 (N on
ALL prime powers, inside E + N + R) would reject F_z at N — but that derivation needs E, which P_A1 lacks (bb's X2-B1).

**Variant.** A1 with S dropped (two poles, or entire with r = 0 at q = 1): Hamburger does not apply to pole rows (X1b §3) and the
q = 1 pole-free frame (R, 1, 0) is EMPTY from L = 0.36 (X1a §5.3 CERTIFIED), so any entire member with ζ's Γ_R and q = 1 falsifies the
class theorem at 2L = 0.72 — none is known.

### 2.2 A2 — T1b, P\* in degree ≤ 2 (ζ and the quadratic fields), decided by the two-prime region

**P_A2** = CORE's P\* (E: Euler product over the actual primes; N; I; U; Γ: Selberg-type of degree ≤ 2; S: simple pole at 1 and no
other singularity; R: a(n) ≪ n^ε (Ec2); the local-root bound |α_j| ≤ 1 is derived from E + N + R inside the class, §1.3). Members: ζ (degree 1; the
degree-1 part collapses to ζ by Soundararajan, READ in full by X1b, with G_ϑ from X1b L6); the quadratic ζ_K = ζ·L(s, χ_D) (CORE Lemma R1
"nameable"; membership: E ✓, N ✓ since Λ_K(p^k) = (1 + χ_D(p)^k) log p ≥ 0, I ✓, U ✓, Γ ✓ with Γ_R(s)² (D > 0) or Γ_R(s)Γ_R(s+1) = Γ_C
(D < 0) and q = |D|, S ✓, R ✓ (a(n) ≤ d(n); local roots 1 and χ_D(p)); all PROVED, standard); unknown degree-2 members (the degree-2 classification
is open beyond conductor 1: X1b §3, CITED-READ as a pointer). ζ ∈ C_P. **Fake-free on record** (CORE; X1b §6 node ∅: outcome (3) in
degree 2).

**CT_{A2}(L₁), 2L₁ ∈ [log 3, log 4):** for every F ∈ C_P, Q_L^F ⪰ 0 for L ≤ L₁. In window data: (c(2), c(3)) ∈ {0, log 2, 2 log 2} ×
{0, log 3, 2 log 3} (Lemma M at p = 2, 3; the degenerate 0 included), and the claim is: for every realised frame (Γ, q, 1), the realised
points lie in R_{L₁}(Γ, q, 1). For ζ_K the realised point is ((1 + χ_D(2)) log 2, (1 + χ_D(3)) log 3).

**What the record says about the image (COMPUTED here, `x2_checks.py` check 2; N = 96, class-restricted; CERTIFIED nothing).**
(a) Every ζ_K with D ∈ {−3, −4, −7, −8, −11, −15, −19, −20, −23, −24, 5, 8, 12, 13, 17, 21, 24, 28, 29, 33} has λ_min > 0 at L = 0.549,
0.60, 0.65, 0.69, 0.70, 0.75 (the smallest: ζ_{ℚ(√−3)}: 1.2e−2 → 1.7e−4; ζ_{ℚ(√5)}: 5.6e−2 → 2.5e−3), as GRH predicts. (b) The class-wide
question at 2L = 1.38 (top of T1b): which of the nine integral points are admissible in the frame?

| shape, q | admissible (m₂, m₃) at L = 0.69 | not admissible | the field's own point |
|---|---|---|---|
| Γ_C, 3 (ℚ(√−3)) | (0,1) only | the other eight (λ_min −0.08 … −1.0) | (0,1) ✓ |
| Γ_C, 4 (ℚ(i)) | (0,0) (0,1) (0,2) (1,0) | (1,1) −0.083 … (2,2) −0.75 | (1,0) ✓ |
| Γ_C, 7; Γ_C, 8 | eight | (2,2): −0.19; −0.058 | (2,0) ✓; (1,2) ✓ |
| Γ_C, q ≥ 11 | all nine | none | — |
| Γ_R², 5 (ℚ(√5)) | (0,0) only | the other eight (−0.06 … −1.2) | (0,0) ✓ |
| Γ_R², 8 | (0,0) (0,1) (0,2) (1,0) | (1,1) −0.029 … (2,2) −0.72 | (1,0) ✓ |
| Γ_R², 12; 13 | seven | (2,1), (2,2) | (1,1) ✓; (0,2) ✓ |
| Γ_R², q ≥ 17 | all nine | none | — |

Thresholds (least real q at L = 0.69, nesting in q PROVED by X1a 2(b)): all nine points: **8.48 (Γ_C), 16.37 (Γ_R²)**; the split-split
point (2,2) is the binding one; (1,1): 4.35 / 8.23; (0,0): 3.71 / 4.96. So **the small fields are positive only at their own point**:
their positivity is object-specific data (which χ_D(2), χ_D(3) are), not a property shared by the class — the degree-2 copy of X1a §3.3
(degree-1 characters below q = 9 / 7). From q = 11 (imaginary) / 17 (real) on, the whole integral degree-2 range is admissible at
2L = 1.38 and one frame statement per shape covers all larger conductors.

**The only argument structure available.** (α) ζ's frame: POS_ζ(L₁) — banking (as A1). (β) The eight small fields: each its own
positivity certificate — per-object banking (KT-WW1 v2 item 6; KT-CX1 v2 item 0(ii), "finite image certified point by point"). (γ) The
two threshold frames (Γ_C, 11, 1) and (Γ_R², 17, 1), nine points each: eighteen full-class positivity theorems at L₁, none on record;
then nesting. (δ) Unknown degree-2 members: their frames and points are inside the eighteen statements iff their q is above threshold,
else they would need their own certificates. **What CT_{A2} would be if proved: POS_ζ(L₁) + window GRH for every quadratic ζ_K at L₁
(+ the same for unknown members): outcome D(3), Siegel-routed (item 8).** It says nothing about ζ beyond (α).

### 2.3 A3 — T2, the same class where multiplicativity first acts

**P_A3 = P_A2, 2L₁ ≥ log 4.** New at T2: c(4) enters, and Lemma M says the Euler product's whole effect on the class image is to cut
(Λ(2), Λ(4)) from nine a-priori integral points to four; for ζ_K: (1 + χ(2)) log 2 against (1 + χ(2)²) log 2. **CT_{A3}(L₁)** asserts, for
each realised frame, that the realised (c(2), c(3), c(4)) lies in the three-atom body S_{L₁}(Γ, q, 1) (X5's object for the frame). The
argument structure is (α)–(δ) of A2 with the point set of Lemma M; the thresholds rise with L (not computed here past 0.69; X1a §6
"T1b thresholds move up with L" — same remark). The content remains archimedean: there is no inequality to write, only the finite list
of exact points, each of which needs a frame-positivity theorem.

**X1b's undetermined degree-1 nodes at T2** ({S}, {R}, {E}, {E,I}, {E,S}, {E,R}, {I,S}, {I,R} with N and Γ kept): no member other than ζ
is known in any of them (X1b §6–§8, RECORDED). Node {S} in degree 2 contains ζ² (E, N, I, U, Γ with Γ_R², q = 1, R ✓; S ✗ double pole),
whose form is 2·Q^ζ (the explicit formula's pole term counts the order): the same statement as ζ's, adding nothing. A class theorem over
an undetermined node is a statement about objects nobody has exhibited; it cannot be scored as PASS on item 4 (no non-collapse witness),
and it cannot be run on fakes (none with N kept, X1b).

### 2.4 F₀ = ζ(s)(1 − 2^{−s}): a second fake that fails only the FE, through the lower end of I_L (new here; small)

**Definition.** F₀(s) := ζ(s)(1 − 2^{−s}) = Σ_{n odd} n^{−s}: ζ with its Euler factor at 2 removed. **Membership (PROVED).** E ✓ (Euler
product over the odd primes; the local factor at 2 is 1, so c(λ) = 0 unless λ = k log p, p odd); N ✓ (Λ_{F₀}(n) = Λ(n) for n odd, 0 for
n even); I ✓, U ✓ (a(n) ∈ {0, 1}, a(1) = 1); S ✓ (simple pole at 1, residue 1/2; (1 − 2^{−s}) is entire); R ✓, indeed |a(n)| ≤ 1 (local
roots 1 at odd p, none at 2); **Γ ✗**: (1 − 2^{−s}) vanishes on the row Re s = 0 (2^{−s} = 1) and F₀ has no zeros on Re s = 1 (|2^{−s}| = 1/2
there and ζ(1 + it) ≠ 0), so the non-trivial zero set is not symmetric under s ↦ 1 − s̄, and a vertical zero row cannot be cancelled by
Γ-poles (horizontal lines): no Selberg-type FE — X1b L7's argument verbatim (CITED-READ, X1b §4). So F₀ ∈ C_{P\*∖{Γ}} in degree 1 with
every other property of P\*, including Ramanujan (a(n) ≪ n^ε, Ec2) and even the degree-1 size bound |a(n)| ≤ 1.

**Its window form (PROVED identity + CERTIFIED by the record).** Placed in ζ's frame (KT-CX1 v2 item 0(iii); W1's and X1b's convention
for FE-less objects), F₀'s window data for 2L < log 3 is (Γ_R, 1, 1, c(2) = 0): Q_L^{F₀} = arch + pole = A_L exactly. A_L is CERTIFIED
negative at L = 0.377 (W3 C1, Theorem W3.1(b); bb re-ran the certificate: −0.0146, gate0.md "What the round established" 2, CITED-READ;
re-certified again in RECERT_CX1 ae836a7c, which bb states covers F₀),
and COMPUTED first negative at L ≈ 0.3716–0.375 (W3 float bisection; X1b §5.6 `primefree.txt`; check 3 here: +3.4e−6 at 0.3716, −9.6e−3 at
0.375, −0.410 at 0.54, −0.430 at 0.549, N = 96, matching X3 Table 1's a_A). Hence **L\*_{F₀} ≤ 0.377 CERTIFIED** (by W3's certificate,
re-run by bb; the identification Q^{F₀} = A_L is this memo's one-line observation). Under Ec2, X1b's F₂ = ζ(1 + 2^{−s}) (RECORDED) already
fails only Γ (a(n) ∈ {1, 2} is Ramanujan under Ec2) and bars node {Γ} at 0.363125 (re-certified by bb, RECERT_CX1 ae836a7c) through the
UPPER end of I_L (c(2) = 2 log 2 > c_hi). F₀ is the
complementary witness: it bars the same node at B ≤ 0.377 through the LOWER end (c(2) = 0 < c_lo, Addendum 3's Ec1 side), it is indefinite
at every L ≥ 0.377 by Theorem W3.1(b) rather than at a located crossing, and it keeps the degree-1 size bound |a(n)| ≤ 1 (not a lattice
property under Ec2, but the bound TW and F₂ break). On both F₀ and F₂ a candidate's FIRST false premise is the FE, CORE's calibration
label for the FE-less fakes; TW is rejected first at N (n = 4), I and S as well.

**Convention dependence (COMPUTED, check 3).** The same comb in the frame (Γ_R, q = 4, r = 1) has I_L = [−1.40, 2.67] at L = 0.549 and
contains 0 at every L computed: F₀ would be positive through T1 if its frame were allowed conductor 4. Item 0(iii)'s "P specifies the
Weil form" is therefore load-bearing for every FE-less barrier (X1b §8 says this for F₂; F₀ makes it exact: the barrier is 0.377 in ζ's
frame and > 0.549 at q = 4).

---

## 3. Type (B) candidates (ζ-only uniform inequalities; scored under KT-WW1 v2, PLAN §C)

### 3.1 B1 — transport of positivity across log 4 via the exact identity Λ(4) = Λ(2)

**Statement attempted.** Let L₀ with 2L₀ = log 4 − ε and L₁ with 2L₁ > log 4. For supp g ⊂ [−L, L], L ∈ [L₀, L₁], write
Q_L(g) = Q_L^{(2,3)}(g) − Λ(4) f(log 4), Q^{(2,3)} := arch + pole − Λ(2)A₂ − Λ(3)A₃ (the two-prime comb's form, now on the larger
window). Use Λ(4) = Λ(2) (exact, X3 §4: error 0) to write the new term as −Λ(2) f(log 4), and prove Q_L ≥ 0 for all L ≤ L₁ from
POS_ζ(L₀) plus an inequality relating f(log 4) to f(0), f(log 2), uniformly in L.
**Step 1 (does POS below log 4 carry the two-prime part?).** No. Q_L^{(2,3)} at L = 0.70 is indefinite: λ_min = −2.50e−10 (odd block,
COMPUTED, check 1(b); far above the 1e−12 noise). CERTIFIED version (X5 Table A, unreviewed): the chord of S_{0.70} through w^ζ in −e₄ has
certified outer bound T₋ = 0.24296 in w, i.e. Λ(4) may drop by at most 0.486 < log 2: the comb with Λ(4) := 0 has a certified negative
Rayleigh quotient at X5's witness. So the 4-atom is load-bearing from its entry, and "transport" must show −Λ(2) f(log 4) ≥ |Q^{(2,3)}|
exactly on the directions where Q^{(2,3)} < 0 — which is positivity of the full form, nothing less.
**Step 2 (what an inequality on f(log 4) can give).** f is positive-definite (f = g ⋆ g̃), so with φ = f/f(0) the 3 × 3 Gram matrix at
0, u, 2u gives φ(2u) ≥ 2φ(u)² − 1 and the trivial |φ(2u)| ≤ 1; the Gram condition gives NO upper bound on φ(2u) beyond 1 (det =
(1 − b)(1 + b − 2a²) ≥ 0 with b = φ(2u) ≤ 1 forces only b ≥ 2a² − 1). For positivity of Q one needs an UPPER bound on f(log 4) (the term
enters with a minus sign), and the only universal one is f(log 4) ≤ f(0): cost Λ(2)‖g‖² = 0.693‖g‖². At ζ's minimiser the true term is
Λ(4) f(log 4)/f(0) = 4.5e−13 (L = 0.70), 3.4e−10 (0.75), 3.4e−9 (0.80) (COMPUTED, check 1(d); = Λ(4)·ν₄/2 with X5's ν₄, consistent), so the
slack of the majorisation is 0.693 against margins 4.2e−13, 3.7e−15, 1.7e−17: the same O(1)-against-1e−13 gap as every row of X3's Table
3. The exact identity costs nothing and buys nothing (X3 §4; X5 §2 "identity directions": the d₂₄ chord is the e₂ chord × √2 to four
digits at every window).
**Step 3 (is the transport premise strong enough even with the exact atom?).** No. POS_ζ on all of T1b pins Λ(2) to X1a's CERTIFIED
needle log 2 + [−1.82e−9, +2.36e−11] at 2L = 1.38; the comb (Λ(2), Λ(3), Λ(4)) = (log 2 − 1.5e−9, log 3, log 2 − 1.5e−9), inside that
needle AND satisfying Λ(4) = Λ(2) exactly, is indefinite at L = 0.70: λ_min = −2.73e−10 (odd block, COMPUTED, check 1(c′); the same value
with Λ(4) = log 2 unshifted, check 1(c)); X5's CERTIFIED chord in the identity direction d₂₄ at 0.70, common shift ≥ 7.2075e−10 below,
says the same (Table A, unreviewed).
So the step L₀ → L₀ + 0.007 needs information about Λ(2) of size 1e−9 that POS(L₀) does not contain — W2's κ ≤ 1 / T14 in the comb's
coordinates (hecke_step.md §7.2, CITED-READ). The only source of that information is ζ's exact value Λ(2) = log 2, i.e. the comb itself:
B1 collapses into the per-window certificate for ζ's comb (banking).
**Where B1 is defined on the fakes.** The identity Λ_F(4) = Λ_F(2) holds on Gdiv and H (p = 2 untouched), on ζ_K ramified or split at 2,
and FAILS on TW (Λ_TW(4) = −0.26864 ≠ Λ_TW(2) = 1.85679, X1b §2), EP5 (Λ(4) = 2 log 2, Λ(2) = 0, X3 §4), DH (c(4) = (2a(4) − a(2)²) log 2 =
−(2 + κ²) log 2 ≠ κ log 2), EPQ2 (no atom at log 2). On the fakes where it fails the premise is false at first use ("rejection carries no
mechanism", W2 §6b S_sieve); on G/H it holds, so a mechanism using only the 2-adic identity cannot fail at G's axiom (3-adic) at all.

### 3.2 B2 — an argument built on X5's radical functions

**Objects (X5 §3.4, PROVED-sketch modulo admissibility, UNCONDITIONAL; RECORDED by bb at sketch level, REVIEW_X5.md 248662d2, with the
density step PROVED).** g_p := p(−i d/du)Φ with ĝ_p = Ξ·p lies in the radical of W: W(g_p, h) = 0 for all admissible h, unconditionally
(xi(ρ) = 0 at every zero wherever it is). Truncations g_{p,L} = g_p 1_{[−L,L]} have W(g_{p,L}) = W(h_{p,L}) → 0 doubly exponentially
(W3.2's estimate; bb: this → 0 is genuine and unconditional, unlike the minimisers' W(g_L), for which only limsup ≤ 0 is unconditional),
and their atom values take both signs (X5's table). bb's scope note: the construction works for any object with a functional equation
(Ξ_F·p), so the radical identities are a property of the finite Dirichlet structure, NOT of ζ — which already says they cannot be the
"ζ's exact multiplicativity or integrality" input a Type (B) argument must use (PLAN §C).
**Formulations tried.** (i) Invariance: W(g) = W(g − r) for every radical r. To prove W(g) ≥ 0 for windowed g one would choose r with
W(g − r) manifestly ≥ 0; "manifestly ≥ 0" for the Weil form without the zeros is the problem itself (the only unconditional
sum-of-squares sub-classes are the restricted criteria of the record, which the explicit formula makes positive only on the line).
(ii) Decomposition of L²[−L, L] into a radical-like part and a complement: g_{p,L} are not radical; the defect W(h_{p,L}) is exactly
W3.2's radical bound, i.e. the UPPER bound λ_min(L) ≤ W(h_L)/‖Φ_L‖² on ζ's margin (gate0.md item 3, CITED-READ). The radical functions
give the ceiling of the margin, never its floor. (iii) The identities W(g_p, h) = 0 as prime-side identities: for every h,
Σ_n Λ(n) n^{−1/2}·2 f_{g_p,h}(log n) = arch(g_p, h) + pole(g_p, h) — exact linear constraints satisfied by ζ's comb. Used as class
properties they pin the comb to ζ's (they encode the zero set through Ξ): the class is {ζ}, the theorem is POS_ζ, banking; used as an
inequality they are identities, not inequalities (KT-WW1 v2 item 1: no m(L)).
**What B2 does deliver** is X5's rigidity theorem (uniqueness of ζ's comb among finite perturbations, unconditional, PROVED-sketch): an
obstruction-shaped statement, not a positivity mechanism (X5 §6.3). B2 is therefore not a candidate inequality; it is recorded so that
the lead's note ("Type (B) candidates must be built from exact identities (X3); R1's minimiser condition is a concrete analytic statement
a Type (B) argument would have to be consistent with") has its answer: the exact identities available (Λ(4) = Λ(2), Λ(6) = 0, the
radical identities) are all either dimension reductions or encodings of the comb, and none is an inequality with a budget.

### 3.3 B3 — the exact recursion Λ ⋆ 1 = log with "unramified at 2"

**Statement.** For n < e^{2L}, Σ_{d | n} Λ(d) = log n (from the Euler product with a(n) ≡ 1), and conductor 1 ⇒ unramified at 2. For
2L ≤ 2 this gives Λ(2), Λ(3), Λ(4) = log 4 − Λ(2), Λ(5), Λ(6) = log 6 − Λ(2) − Λ(3) = 0, Λ(7) exactly: the comb (X3 §1: "six numbers, five of
them known … and one zero"). The Type (B) argument is then "evaluate Q_L on ζ's comb for all L ≤ L₁": with error 0 on every atom
(X3 Table 3, last row), it is below every margin, and it is the per-window certificate: W4's KWin3 pipeline at 2L ≤ 1.07, nothing at
2L > 1.07. This is W2's S_sieve ("exact, not an inequality; not a mechanism"; CITED-READ, hecke_step.md §6, §6b) and X3's banking row.
On the fakes: a_F ≢ 1 (DH, EP5, EPQ2, TW, G) — the premise is false at first use at n = 2 (TW), 3 (G, H), 6 (EP5, DH), 3/2 (EPQ2); on ζ_K
the recursion holds with log n replaced by Σ_{d|n} Λ_K(d) = (1 ∗ χ_D)(n) log-weights — a different, D-dependent comb, so B3 is not uniform
in D and has no Siegel content (item 7).

### 3.4 B4 — majorisation with exact atoms (closed by the record)

Q_L = A_L − PR_L with PR_L exact; A_L is CERTIFIED indefinite from L = 0.377 (W3.1(b), C1) and ‖PR_L‖ = 0.49–1.9 (X3 Table 1); every bound
of the form Q ≥ A_L − Φ(PR) with Φ ≥ 0 misses by |a_A(L)| = 0.41 … 1.32 (X3 Table 3, size row). Not a new candidate; listed so that the
brief's "at least" list is complete.

---

## 4. Scoring tables

### 4.1 Type (A) against KT-CX1 v2 (Addendum 1 §E, items 0–8; calibration = CORE closure rule as quoted in PLAN §4)

Reading guide: ✓ = passes on paper with the reason; ✗ = fails with the reason; "n/a" = the item has nothing to act on because the
candidate has no argument (recorded as NOT a pass). Records cited by memo and section.

| item | A1 (T1, degree-1 node {E}; I_L) | A2 (T1b, P\* degree ≤ 2; R_L) | A3 (T2, P\* degree ≤ 2; S_L) |
|---|---|---|---|
| 0 class, reach, uniformity, window diversity | P explicit (§2.1), ζ ∈ C_P, 2L₁ ∈ T1 ✓. (i) image has points other than ζ's: only if a member with q ≥ 2 exists — none known; realised image on record = ζ's point: **✗ (banking in class clothing; X1a §6 Q3 RECORDED)**. (ii) the property image at 2 is ℤ_{≥0}·log 2 (Ec2: no size bound), infinite — but every realised point is a per-member datum and ζ's frame is one point; one argument over infinitely many (Γ, Q) exists only as nesting in q (X1a 2(b)) over frame certificates: **✗ (certification point by point of whatever is realised)**. (iii) n/a (all members have FE) | P explicit (§2.2), ζ ∈ C_P, 2L₁ ∈ T1b ✓. (i) ζ_K's points: ✓ diversity. (ii) image finite per (Γ, q) (Lemma M; nine points) over infinitely many q; one argument covers them only as nesting + eighteen frame certificates + eight per-object certificates (§2.2 α–δ): **✗ in substance (finite image certified point by point); ✓ only in the letter via nesting** — bb to rule. ζ's frame: banking (α) | as A2 with four (Λ(2), Λ(4)) points (Lemma M): **✗ in substance**; ζ's frame banking |
| 1 explicit (L₁, m_P, constants) | L₁ explicit; **m_P(·): none** — the record has only UPPER bounds (X1a §5.1, X3 Table 1, X5 Table A) and no lower bound for any frame (X1a §6 "What is not established" (1)): **✗** | **✗** same; the eighteen frame theorems do not exist | **✗** same |
| 2 non-circular | the statement is zero-free ✓; no argument exists to test: n/a | ✓ / n/a | ✓ / n/a |
| 3 each property used non-vacuously where it can act | N, I act only by shrinking the image to ℤ_{≥0}·log 2 (a pinning, "used only to pin C_P … is a collapse (item 4), not a use"); R (a(n) ≪ n^ε) acts on nothing at a single prime (Ec2): **✗**. N's single-drop witness F_z (RECORDED) has its N-defect at n = 4, outside T1's window: an in-window-only candidate cannot use N against it at T1; the derived bound c(2) ≤ d·log 2 (§1.3; bb X2-B1) would reject F_z at N, but its derivation needs E, absent from P_A1. Γ: used at the frame step; dropping it admits F₀ (c(2) = 0 in ζ's frame, CERTIFIED indefinite at 0.377, §2.4) and F₂ (2 log 2, 0.363125 CERTIFIED, X1b RECORDED; both re-certified by bb, RECERT_CX1 ae836a7c): Γ **✓ non-vacuous with certified witnesses**. S: pins q = 1 ⇒ ζ (collapse). E: not in P | E: acts only through Lemma M's finite image (dimension, not precision) — a pinning: **✗**. N: single-drop witnesses in C_{P∖{N}} under Ec2: F_z (z ≠ −3; L\* ≤ log 2/2 + 1.45e−4, 0.3467188 CERTIFIED at z = 50, 200, re-certified by bb RECERT_CX1 ae836a7c; RECORDED) — an in-window-only candidate fails at no step on F_z at T1b (its N-defect is at n = 4, not yet in the window); a candidate using the derived bound c(2) ≤ 2 log 2 (§1.3: N on ALL prime powers, inside E + N + R) rejects F_z at N, its own defect (bb X2-B1), in reach at every target; H (c(3) = −log 3, L\* = 1.129493 CERTIFIED, W1) — N acts at n = 3 inside T1b, and H is positive throughout T1b (2L\* = 2.26): the step "Λ_F(3) ≥ 0" is false on H but H's form is not yet indefinite. N: **✓ used (F_z via the derived bound; H in-window)**. R (Ramanujan a(n) ≪ n^ε, Ec2): Gdiv (c(3) = 3 log 3, 0.553125 CERTIFIED, W1, inside T1b) also breaks S (pole rows): **✗ no single-drop witness**. Γ: F₀ (0.377) and F₂ (0.363125; in ζ's frame as a degree-2 datum: c(2) = 2 log 2, roots ±1): **✓ non-vacuous**. I: no witness: **✗ unused**. S: ζ² (same form): **✗ unused** | as A2; multiplicativity acts (B §B) but only as Lemma M's case split: **✗ (pinning, not a step)** |
| 4 not a collapse | ζ's Γ-datum collapses to ζ (Hamburger, READ by X1b); no member with q ≥ 2 exhibited; Dirichlet L excluded by N: **✗ (collapse / no witness)** | ζ_K is a member and is not ζ(s + iτ) or L(s + iτ, χ): ✓ in the letter; but the class is outcome **D(3)**: CT is a window-GRH statement for the quadratic fields, which item 4's last sentence and §D say does not PASS as a class theorem: **✗ as a class theorem (D(3))** | **✗ (D(3))** as A2 |
| 5 barrier consistency (decisive) | Fakes with PROVED membership in C_P: **none** (X1b §6 RECORDED: node {E} has no fake with N kept). Nearest larger classes C_{P∖{p}} (Ec2): p = N: **F_z** (z ≠ −3; Γ_R, q = 4, r = 1; L\* ≤ log 2/2 + 1.45e−4; membership bb-confirmed) — named; p = Γ: **F₀ (0.377)** and **F₂ (0.363125)** — named; p = S, I, R: no fake on record; TW breaks Γ, N, I, S (four drops). Running the candidate: there is **no mechanism to run**; the first FALSE PREMISE would be: on F_z, N at n = 4 — an in-window-only candidate fails at no step at T1 (F_z's T1 indefiniteness is c(2)-size-driven, and the derived bound of §1.3 needs E, absent from P_A1); on F₀/F₂, Γ (CORE's label); on TW, N (n = 4; also I, S) before FE — a CORE-label mismatch for any candidate using the derived bound (bb X2-B1): **✗ (no run; calibration (i) not passed; an empty fake list is not a pass)** | Fakes in C_P: none (fake-free). Nearest larger classes C_{P∖{p}} (Ec2): p = N: F_z (≤ log 2/2 + 1.45e−4) and H (1.129493) — named; p = Γ: F₀ (0.377), F₂ (0.363125, degree-2 reading) — named; p = E, S, I, R: **no fake on record one property away** (Gdiv ∈ C_{P∖{S,R}} at 0.553125; Epstein c = −2 ∈ C_{P∖{E,N}} at 0.578; DH, EP5, EPQ2 ∈ C_{P∖{E,N,…}}; X1b §6 RECORDED). L₁ < L\*_F holds for every fake outside C_P trivially; none is inside. Running: **no mechanism**; the first false premise would be: on F_z at T1b, N — in-window-only candidates fail at no step (n = 4 not yet in the window); candidates using the derived bound c(2) ≤ 2 log 2 (§1.3) reject F_z at N, its own defect (bb X2-B1); on TW likewise at N (n = 4) — a CORE-label mismatch (TW's label is FE); on H, N at n = 3 — CORE's label, in the window, but H is positive throughout T1b; on Gdiv, R and S at n = 3 (c(3) = 3 log 3; pole rows) — CORE's label; on F₀/F₂, Γ — correct: **✗ (no run)**. Calibration (ii) (ζ_K consistent with verified zeros): the COMPUTED positivity of the 20 fields through L = 0.75 (§2.2) is consistent, but it is a computation on the objects, not a run of a mechanism | as A2, now at T2 where N acts on F_z's n = 4 (first false premise at an acting step: N, CORE's label); EP5 (1.494) and DH (1.75) lie in T2's reach and fail N (X1b §2), so they are not in C_{P∖{E}}: **✗ (no run)** |
| 6 precision | no error budget exists (no argument); m_P(L₁) ≤ every certified upper bound holds vacuously (m_P := inf over members ≤ ζ's U_L): **✗ (first clause)** | **✗** same | **✗** same |
| 7 kills no theorem | in ζ's frame CT = KWin/KWin2 at 2L ≤ 1 ✓; range includes the passage of n = 2 ✓; in other frames the range below log 2 is a prime-free archimedean statement, false for (R, q ≤ 3, 0) (X1a §5.3 EMPTY) — no member there, so no theorem killed: **✓** | ✓ (ζ_K frames: prime-free form positive to L = 0.63 (Γ_C, 3) and beyond (X1b §5.6); the fields are positive through 0.75 COMPUTED) | ✓ |
| 8 Dedekind / Siegel routing | C_P contains no L(s, χ) or ζ_K (degree 1, N): **n/a ✓** | C_P contains every quadratic ζ_K: the candidate states that CT_{A2}, uniform in D, is a window-GRH statement at L₁ whose odd-sector positivity constrains a real zero β near 1 (for odd g, a real pair β, 1 − β contributes −2G(β)² ≤ 0), i.e. a Siegel-zero statement per KT53(b): **stated ✓; nothing proved; the quantitative exclusion is not worked out here** | as A2 ✓ (stated) |
| calibration (CORE closure rule) | **NOT PASSED**: no mechanism exists to run on any zoo fake; on TW the first false premises in the window order are N (n = 4), I and S, with Γ (CORE's label "FE + continuation") only through the frame choice; on F_z an in-window-only candidate fails at no step at T1, and the derived bound is unavailable without E | **NOT PASSED**: no mechanism; a derived-bound candidate rejects F_z at N (correct) and TW at N (CORE-label mismatch); (ii) consistent by object computation only | **NOT PASSED** (as A2) |
| **verdict** | fails 0, 1, 3 (N, I pinning; R inert), 4, 5, 6; passes 7, 8(n/a); Γ is used non-vacuously (F₀, F₂) — the one positive cell | fails 0 (substance), 1, 3 (E, I, S, R), 5, 6; D(3) under 4; passes 7, 8 (stated), 3 for N (H, with caveat) and Γ (F₀, F₂) | as A2 (N acts on F_z at T2) |

### 4.2 Type (B) against KT-WW1 v2 (ww1/PLAN.md Addendum 2 as corrected by Addendum 3; items 0–7; PLAN §C's extra clause "Euler
product used non-vacuously in the sense of §B, the d = 1 step named")

| item | B1 (Λ(4) = Λ(2) transport) | B2 (radical functions) | B3 (Λ ⋆ 1 = log, unramified at 2) |
|---|---|---|---|
| 0 class, base, reach | full class; base KWin2 (2L ≤ 1) or W4's bank (1.07, ungranted); orbit from 2L = log 4 − ε: reach ends at the first L where the needed Λ(2) precision exceeds what the base gives — at 2L = 1.40 already (check 1(c)): **window extension of width 0**, not a step: **✗** | no base/reach: produces no propagation: **✗** | full class; δ arbitrary; "reach" = wherever ζ's comb is certified: per window: **✗ (banking)** |
| 1 explicit (δ, m(·)) | δ explicit; m(L): none (the majorisation gives m(L) ≥ U_{L₀} − 0.693 < 0 — no positivity): **✗** | no m(L); only the UPPER bound W(h_L)/‖Φ_L‖² (W3.2): **✗** | m(L) = the certified Ritz value per window (W4/W1), not a function given by one argument: **✗** |
| 2 non-circular | ✓ zero-free (identity + Gram inequality) | ✓ (Ξ's zeros enter only through xi(ρ) = 0, an identity evaluable on both sides) | ✓ zero-free |
| 3 Euler product used non-vacuously; property named; controls | property: Λ(4) = Λ(2) (multiplicativity at 2 in degree 1) — admissible consequence ✓ named; "window data with the property and indefinite Q cannot occur": FALSE — the comb (log 2 − 1.5e−9, log 3, log 2 − 1.5e−9) has the property (and Λ ≥ 0, prime-power support, POS on all of T1b) and is indefinite at 2L = 1.40 (check 1(c′) COMPUTED −2.73e−10; X5's d₂₄ chord CERTIFIED, unreviewed): **✗**; G/H controls satisfy the property and are not rejected by it | no prime-side step at all: **✗** | property: a ≡ 1 (the comb itself): vacuous — the property determines the weights; TWI/G/perturbed-ζ controls violate it at first use (W2 §6b S_sieve verdict, CITED-READ): **✗** |
| 4 where it acts; fails on fakes at L\*_F | acts on the new atom only (T7, as W2's S_a′); on DH/EP5/TW/EPQ2 the identity is false at first use (premise rejection, no step); on Gdiv (0.553) and H (1.1295) the identity HOLDS and B1 does not fail: **✗ (fails at no axiom on G)** | n/a | premise false on every fake at its first wrong coefficient; no step executed: **✗ (not a mechanism)** |
| 5 (a) m ≤ certified ζ upper bounds; (b) carries positivity across n = 2 to 2L ≤ 1 | (a) no m; (b) ✗ (acts at log 4 only) | (a) m = W(h_L)/‖Φ_L‖² is itself ≥ U_L (it is the ceiling): trivially consistent; (b) ✗ | (a) ✓ per window trivially (m = the certified value); (b) ✓ only by per-window certificates (KWin, KWin2): banking |
| 6 not RH by relabelling; one argument for all L; no per-window certificates | the hypothesis "POS(L₀) + enough on Λ(2)" is, given POS(L₀), POS(L) (T14) — the needed Λ(2) precision is ζ's exact value: **✗ (banking)** | ✓ shape (no hypothesis) but nothing propagated | **✗ (per-window certificates)** |
| 7 d = 1 / Siegel routing | d = 1 step: Λ(4) = Λ(2) is a degree-1 fact (Lemma M: in degree 2 only the ramified point has it); runs on ζ_K ramified/split at 2, fails for inert — not uniform in D, no Siegel content: **✗ (no effective step declared)** | n/a: **✗** | a ≡ 1 is a d = 1 step that G does not satisfy (W2 §6b): ✗ for calibration on G; not uniform on ζ_K: **✗** |
| §C clause (EP non-vacuous in §B's sense; d = 1 step named) | EP acts at log 4 ✓ in principle; non-vacuous ✗ (item 3) | ✗ | a ≡ 1 named; vacuous |
| calibration (CORE) | **NOT PASSED** (no failure at G's axiom possible with a 2-adic identity; premise rejections elsewhere) | **NOT PASSED** (nothing to run) | **NOT PASSED** (W2 §6b: not a mechanism) |
| **verdict** | collapses into banking: fails 0, 1, 3, 4, 6, 7 | not an inequality: fails 0, 1, 3, 7; gives only the ceiling | = S_sieve: fails 0, 1, 3, 4, 6, 7 |

---

## 5. The stop rule

KT-CX1 v2 (PLAN.md Addendum 1 §E, verbatim): "**Stop rule (CXK8).** If no candidate passes items 0–6 and 8 jointly on paper, including
item 5 and the calibration run, X2 stops and the round's output is X4's obstruction with its exact scope (C, D)."

**It fires.** Jointly failed by every Type (A) candidate: item 1 (no explicit m_P: the record holds only upper bounds on every margin and
no positivity theorem for any frame but ζ's, and that one only as per-window certificates), item 6 (no error budget exists), item 5's
calibration run (no mechanism to run; the empty fake list of a fake-free class is not a pass), and item 0 (in ζ's frame every candidate
is POS_ζ(L₁), banking by X1a §6 Q3 RECORDED and the user's ruling on 0(ii); in the other frames the image is finite per conductor by
Lemma M and would be certified point by point). A1 fails item 4 besides (collapse in ζ's Γ-datum, no witness elsewhere); A2 and A3 are
outcome D(3) (window GRH over the quadratic fields, Siegel-routed), which §D and item 4 say does not PASS as a class theorem. The Type (B)
candidates are scored under KT-WW1 v2 (PLAN §C): B1 fails items 0, 1, 3, 4, 6, 7; B2 fails 0, 1, 3, 7; B3 fails 0, 1, 3, 4, 6, 7; none
passes the calibration set. The common failure of the Type (B) line is the one WW-1 recorded (gate0.md "What would change the verdict"):
no inequality from multiplicativity or integrality controls the comb to the margin; the exact identities available have error 0 and act
on dimension only (X3 §4, X5 §6.2, check 1 here).

Nothing in this memo moves the WW-1 verdict (gate0.md rev 3, NO) or CORE's standing. conjecture1_proved = False.

---

## 6. For X4: what the scoring adds to the obstruction (class form only; the scope sentence of PLAN §C is quoted with every line)

Scope sentence (PLAN §C, user-approved): "The barrier method refutes only arguments whose premises a certified fake satisfies. It cannot
refute an inequality that uses ζ's exact data (a(n) ≡ 1, Λ), which no fake satisfies. So CX-1 can deliver 'no inequality whose premises
are properties shared by a certified fake in C_P reaches past B(P)', and it can NOT deliver the unqualified 'no multiplicative or
integrality inequality can'."

1. **The T1 reduction extends to T1b and T2 (Lemma M, PROVED; §2.2 COMPUTED).** For every node of the lattice keeping E, N, I and local-root
   Ramanujan (a(n) ≪ n^ε, Ec2; the local-root bound derived inside E + N, §1.3) in degree ≤ 2, the window image at every window is finite
   per (Γ, q, r) (two points per prime in degree 1, four in degree 2),
   so a class theorem CT_P(L₁) at T1b or T2 is a finite set of frame-positivity statements, infinitely many conductors being covered by
   X1a 2(b)'s nesting from one threshold conductor per Γ-shape. Multiplicativity contributes no inequality: it removes five of the nine
   a-priori integral points at (Λ(2), Λ(4)). This is the class-level form of X3's "dimension, not precision" and of X1a §6's "a class
   theorem at T1 reduces to one positivity theorem per (Γ, r) at a threshold conductor".
2. **The degree-2 thresholds (COMPUTED, class-restricted, N = 96, uncertified):** at 2L = 1.38 the nine two-prime points are admissible from
   q > 8.48 (Γ_C) and q > 16.37 (Γ_R²); the fields with |D| ≤ 8 (imaginary) and D ≤ 13 (real) are positive at their own (χ_D(2), χ_D(3))
   point only. Any class theorem over the quadratic fields at T1b is therefore: ζ's certificate + eight per-object certificates + two
   threshold-frame statements — banking plus a window-GRH statement (D(3)); nothing in it constrains ζ. The same shape at T2 with Lemma M's
   four points per prime (thresholds not computed past 0.69).
3. **The transport obstruction at log 4 (B1; the only place in T2 where an exact multiplicative identity acts first).** With Λ(4) = Λ(2)
   exact: (a) the two-prime comb continued past log 4 is indefinite at once (CERTIFIED via X5's e₄ chord: Λ(4) may drop by at most 0.486
   at L = 0.70; COMPUTED −2.5e−10); (b) the comb with Λ(2) anywhere in X1a's CERTIFIED T1b needle but ≥ 7.2e−10 below log 2 is indefinite at
   2L = 1.40 (X5's CERTIFIED chord; COMPUTED instance −2.7e−10); (c) the universal bound on the new atom has slack log 2‖g‖² against 4.2e−13.
   Class form: "no inequality whose premises hold for the comb (log 2 − 1.5e−9, log 3, log 2 − 1.5e−9) — which satisfies Λ(4) = Λ(2),
   Λ ≥ 0, prime-power support and POS on all of T1b — proves POS at 2L = 1.40." Like X3's Lemma P this bars inequalities by a comb, not by
   an object; the scope sentence applies.
4. **F₀ = ζ(s)(1 − 2^{−s}) (§2.4; membership PROVED here; crossing CERTIFIED by W3 C1 as re-run by bb)** bars node {Γ} in degree 1 at
   B ≤ 0.377 while keeping E, N, I, U, S, R and |a(n)| ≤ 1. With X1b's F₂ (0.363125, RECORDED; fails only Γ under Ec2) the node has two
   FE-only witnesses, one through each end of X1a's interval (F₂: c(2) = 2 log 2 > c_hi; F₀: c(2) = 0 < c_lo, the Ec1 side), and F₀'s
   indefiniteness holds at every L ≥ 0.377 by W3.1(b). Both barriers are in ζ's frame; F₀'s comb is admissible through T1 in a
   conductor-4 frame (COMPUTED): item 0(iii)'s frame specification is load-bearing for every FE-less barrier, and X4 should state the
   node-{Γ} barrier with its convention. (bb: F₀'s negative quotient is W3's certificate for A_L at 0.377 — the same matrices; the
   identification is one line and needs no new arb run.)
5. **Ec2's effect on the T1–T2 class question (Lemma M(c)).** With R = a(n) ≪ n^ε, no lattice property bounds a(2); the degree bound
   |Λ_F(2)| ≤ d log 2 (X3's lemma) is derived inside nodes keeping E and N (X1b L6 + the dominant-root remark, §1.3) and nowhere else. So:
   the nodes keeping E and N have finite window images (Lemma M) and are fake-free on record (X1b §6(d)); the nodes dropping N are barred
   at B ≤ log 2/2 + 1.45e−4 by F_z, one property away from P\* (bb-confirmed); and the nodes lacking E (A1's {E} and its sub-nodes) have an
   unbounded property image at every prime with no known member but ζ. X1b §6(e)'s dichotomy — a degree-1 class theorem is about ζ alone
   or reaches at most 2L = 0.6934 — stands as recorded.
6. **Calibration shape for any future T2 candidate.** A mechanism whose only arithmetic input is 2-adic (Λ(4) = Λ(2)) cannot fail at
   G's axiom (3-adic) and is undefined on the Euler-product fakes at the premise, so it cannot pass the closure rule (i) however it is
   completed. At T1 and T1b the fakes whose first wrong coefficient is c(2) (TW: 2.68 log 2; F_z: (1 + z) log 2; Epstein c → −1) are
   indefinite because of the SIZE of c(2), while their N-defects sit at n = 4, 9, …, outside the window. Two kinds of candidate must be
   distinguished (bb's X2-B1): an **in-window-only** candidate (one that uses each property only as it acts on the window data) fails at no
   step on them; a candidate **using the derived bound** c(2) ≤ d·log 2 of §1.3 (N on ALL prime powers, inside E + N + R) rejects F_z at
   the N-step — F_z's own defect, CORE's label — and rejects TW at the N-step too, which is a CORE-label mismatch (TW's label is FE +
   continuation); Epstein c → −1 lacks E, so the derived bound does not apply and only the in-window reading is available. F₀/F₂ (Γ, in ζ's
   frame) and Gdiv/H (R and S / N at n = 3) are rejected at their CORE labels by a step that acts inside the window.

---

## 7. What is not established (and the limits of this memo)

- No candidate here has an argument; the scoring records that and does not invent one. "Fails item 1 / 6" means the record contains
  no explicit margin or budget for any frame but ζ's, not that one is impossible.
- Lemma M is elementary and PROVED here given the local-root bound; that bound's derivation from E + N + R (X1b L6 + the dominant-root
  remark) is PROVED-sketch here, not written out in full. Its use of "integrality" is a(2), a(4) ∈ ℤ (X1b's coefficient form). It does
  not say which of its four points are realised by P\* members other than ζ_K (the point (0, 0) has no known member).
- All check-2 numbers are float64, N = 96, class-restricted (upper bounds on nothing: positivity of a point on the class is NOT
  positivity on the full class, X1a §5.4; negativity of a point on the class IS negativity on the full class but is not certified here).
  The thresholds 8.48 / 16.37 are COMPUTED at one window; thresholds at T2 were not computed.
- Check 1's values at L ≥ 0.75 in column (a) are at the float noise floor (4.0e−14 and 3.7e−14 against certified 3.7e−15 and 1.7e−17);
  columns (b), (c) are 1e−10 … 1e−1 and well above it; (d)'s terms are ratios at the N = 96 minimiser (COMPUTED; consistent with X5's ν₄).
- F₀'s crossing is CERTIFIED only through W3's certificate for A_L at L = 0.377 (bb re-ran it); this memo's contribution is the
  identification Q^{F₀} = A_L in ζ's frame and the membership row. F₀'s positivity in a conductor-4 frame is COMPUTED, not certified.
- X1b (04279fc6) and X5 (b579e2c9) are RECORDED by bb; I read their earlier versions (eaabf6f3, c1d717c9) in full and bb's record
  notes for the deltas (F_z: z ≠ −3, L\* ≤ log 2/2 + 1.45e−4; Ec2 throughout; X5: limsup, density PROVED, scope). X5's certified chords
  are the only certified statements about Λ(4) and about Λ(2) past 2L = log 4 used here; bb's X5 review confirms the Theorem at sketch
  level and the chord tables as COMPUTED. X1b's residual slip (z = 10 zero rows) is not used here.
- Hamburger is CITED-READ only through X1b's reading of Perelli; the primary stays FROM MEMORY as PLAN says. Soundararajan's degree-1
  collapse is X1b's READ. KP's S♯₁ structure is CITED-SECOND throughout.
- Item 8's remark that a real zero pair contributes −2G(β)² on odd g is elementary (G(1 − β) = −G(β) for odd g); the quantitative
  Siegel exclusion a uniform-in-D window theorem would give is NOT worked out (KT53(b) is cited for the route).
- Nothing here is a kill-test pass or a gate verdict; the gate is the lead's. conjecture1_proved = False.

## 8. Label summary; reproduce

PROVED: Lemma M (given the local-root bound) and its consequences (a)–(c); F₀'s membership row; the Gram-matrix remark in §3.1 step 2;
the frame-by-frame decomposition of A1–A3 given X1a's nesting lemma (which is X1a's, RECORDED). PROVED-sketch (here): the local-root
bound from E + N + R via X1b's L6. PROVED-sketch (the record's, RECORDED): X5's Lemma B and Theorem (unconditional, modulo admissibility);
X1b's L2(b) as X1b labels it. CERTIFIED (by the memos named, not here): every certified constant in §1.2, §2.1 (X1a), §2.4 (W3 C1 via bb), §3.1 (X5 chords,
X1a needle). COMPUTED (here, `out/x2_checks.py`): check 1 (log-4 passage), check 2 (quadratic frames; thresholds), check 3 (F₀ and the
conductor-4 frame). CITED-READ: PLAN.md with Addenda 1–3; cstar.md; ledger.md; lattice.md; rigidity.md (X5) and the lead's note;
gate0.md; hecke_step.md §6–7; ww1/PLAN.md Addenda 2–3; CORE.md :36–44. CITED-SECOND: KP (via X1b/Zaghloul/Perelli), Hamburger (via
X1b/Perelli). FROM MEMORY: none load-bearing (Hamburger's primary statement, Weil's criterion's domain, as in the record).

    cd cx1/X2/out
    export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
    /usr/bin/python3 x2_checks.py      # 1.3 s; writes x2_checks.txt (md5 18133ad0), x2_checks.json

python3 3.9.6, numpy 1.23.5, scipy 1.13.1. Imports from `ww1/W1/out` (wf64, wobjects) and `cx1/X1a/out` (cstar_lib)
are read-only. One process; no Lean; no git; nothing written outside `cx1/X2/`.
