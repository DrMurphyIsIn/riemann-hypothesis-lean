# CX-1: the WW-1 crux, attacked directly (lead: Riemann researcher, [session id], 2026-10-17)

conjecture1_proved = False. Nothing here is progress on RH until a kill test is passed by a mechanism that also passes the
calibration set. All work is AI work; reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs.
CORE.md v2026-10-15.11 (md5 263fc7da) read. Opened on the user's word, 2026-10-17: "Then attack the WW-1 inequality directly as the
single crux ... set a kill test first, as before, then run a narrow search for any multiplicative or integrality inequality that
beats the radical bound at even one window beyond 2L = 1.07. Failing that, it would prove that no inequality of this type can,
which would itself be a publishable obstruction." Order: the kill test is fixed (bb review, user approval) before any track
runs; tracks launch after the QC-1 gate is recorded.

## 1. The crux, as WW-1 left it (gate of record ww1/gates/gate0.md rev 3, md5 bf01c550, verdict NO)

WW-1's "What would change the verdict": an inequality on Λ over [1, e^{2L+2δ}], from multiplicativity and integrality alone,
controlling the boundary coupling ∫(g_in ⋆ w̃) dE to relative precision of the size of ζ's margin, with a margin defined
without the zeros. The unconditional size fact is W3's radical bound λ_min(L) ≤ W(h_L)/‖Φ_L‖² ≤ 16π⁴e^{9L}e^{−2πe^{2L}}
(PROVED modulo admissibility; for all L a sketch); ζ's certified margins are W1 §10 (crossings.md dbdd71d9): e.g.
m(1/2) ≤ 9.334165e−7, m(1) ≤ 6.282776e−30. Proved windows: KWin 2L ≤ log 2, KWin2 2L ≤ 1 (on main); W4's KWin3 2L ≤ 1.05 and
1.07 (local, same-session, unreviewed, not granted; banking, per the 2026-10-11 decision).

## 2. The reframing this round runs on (lead; the shaping fact, to be checked by bb)

"Beats at one window beyond 2L = 1.07" cannot mean "certifies ζ's form there": W4 already does that per window, and KT-WW1 v2
item 6 calls it banking. The only reading with content is a **class theorem**:

> (CT_P(L₁)) For every object F in a class C_P cut out by a named property set P (each property a statement about the
> Dirichlet coefficients, the Γ-factor/conductor, the poles), the window Weil form Q_L^F is positive semi-definite for all
> L ≤ L₁, by one argument.

with ζ ∈ C_P and L₁ > 0.535 (2L₁ > 1.07). This is exactly "an inequality using only P".

**The reach lemma (PROVED, trivial).** If some F ∈ C_P has a certified negative Rayleigh quotient at L_F, then CT_P(L₁) is
false for every L₁ ≥ L_F. So the reach of any P-inequality is at most the **barrier** B(P) := inf_{F ∈ C_P} L*_F.

**W1's table already places five barriers** (CERTIFIED upper bounds on L*_F, crossings.md dbdd71d9 §0), each fake breaking one
axiom (CORE closure rule):

| fake | axiom broken | L*_F (certified) | below 0.535? |
|---|---|---|---|
| TW | FE + continuation | 0.358008 | yes: no P-inequality without FE reaches 2L = 0.716 |
| EPQ2 | Euler product (a(1) = 0) | 0.413867 | yes |
| Gdiv | single pole (G also breaks Ramanujan, so Gdiv bars only classes dropping both) | 0.553125 | NO (by 0.018) |
| H | Ramanujan (H = ζ(s)P(3^{−s}) keeps ζ's single pole) | 1.129493 | no |
| EP5 | Euler product (a(1) = 2) | 1.493945 | no |
| DH | Euler product (multiplicativity) | 1.75 (onset 1.710–1.715 COMPUTED) | no |

These are single fakes, not class infima. The crux question becomes a finite, decidable-in-principle map:

- For each proper sub-class P ⊊ P* (CORE's P*; dropping one or more of: Euler product, Γ-FE (with its conductor), simple pole,
  Ramanujan, integrality), what is B(P)? Is B(P) ≤ 0.535 (obstruction at 1.07) or > 0.535 (room for a class theorem)?
- The full class collapses: in degree 1, P* = {ζ} (Kaczorowski–Perelli, CORE). Hamburger's theorem (FROM MEMORY; wall7/R/SOURCES.md
  cites it; to be checked) collapses "ζ's FE with Γ_R(s), conductor 1, finitely many poles" to c·ζ even without an Euler product.
  So a class large enough to be structural must vary the conductor or the Γ-factor (DH: q = 5; G: Γ_R, Q = 3/√π; EP5/EPQ2: Γ_C,
  q = 20), and a class theorem over a collapsing class is a theorem about ζ alone (CORE: name the d = 1 step).

Either outcome is a result. If every non-collapsing P has B(P) ≤ 0.535 (certified fakes), then: **no property-structural
inequality proves window positivity past 2L = 1.07; past that window every proof is about ζ alone** (the publishable
obstruction, with its exact constants). If some non-collapsing P has B(P) > 0.535, the round attempts CT_P(L₁) for some
L₁ ∈ (0.535, B(P)): a positivity theorem for a whole class at a window beyond the ζ-specific record.

## 3. Tracks (launch after the QC-1 gate and after KT-CX1 is in force)

- **X1, the barrier lattice.** For each P in the lattice below P* (degree 1 and 2; conductor q ≤ 100 and the four Γ-shapes in
  use), (a) a collapse lemma or a non-collapse witness (Hamburger, KP, Theorem A/finite rank, KT61), (b) OPTIMISED fakes in C_P
  minimising the crossing (families: Davenport–Heilbronn-type combinations a·L(s,χ) + b·L(s,χ̄) with the mixing angle and q
  varied; Euler products with one bad local factor, TW-style twists with the twist zero ρ₀ moved; G-type Z_fake(3^{−s}) with P(T)
  varied; Beurling-type integral systems), each crossing CERTIFIED with W1's exact-witness engine (arb, ≥ 2048 bits near the
  crossing). Output: a certified table of B(P) upper bounds, and for each P whether B(P) ≤ 0.535.
- **X2, the class-theorem attempt.** For the non-collapsing P with the largest certified B(P) > 0.535 (if any), attempt
  CT_P(L₁) at the largest L₁ it can reach, with named mechanisms: (i) integrality via the large sieve / Montgomery–Vaughan mean
  value (spacing of log n); (ii) Beurling–Selberg extremal majorants for the boundary coupling; (iii) FE-dual (Guinand/Poisson)
  moves, which TW's barrier says any reach beyond 0.358 needs; (iv) Euler-product (Hecke) positivity on prime-power support.
  Every step labelled PROVED / CERTIFIED / COMPUTED; scored against KT-CX1 before any claim.
- **X3, the precision ledger.** For each standard inequality family (explicit PNT with the best published error, Brun–Titchmarsh,
  large sieve, Selberg sieve, Montgomery–Vaughan, Beurling–Selberg), the best error it can give on the window form's prime side
  at 2L ∈ {1.08, 1.10, 1.20, 1.50}, against ζ's certified margin (W1 §10, gate 0 class values) and the class margin
  m_P(L) = inf_{F ∈ C_P} λ_min^F(L) where X1 has it. CERTIFIED where possible.
- **X4, the obstruction (runs whatever X2 finds).** A paper-shaped memo: the reach lemma; X1's certified barrier table; the
  collapse lemmas; the theorem "CT_P(L₁) with 2L₁ > 1.07 forces P ⊇ {...}, and every such C_P collapses to ζ (or to ζ and the
  Dirichlet L-functions, routed by KT53)" — or, if X2 succeeds, the exact statement of what it proves and for which class.
  Optional: kernel-check the reach lemma and the certified fake witnesses in Lean (certification engineering).

## 4. KT-CX1 v1 (DRAFT, lead, 2026-10-17; for bb's review, then the user's approval; not in force)

A candidate is a claimed class theorem CT_P(L₁) (or a bound Q_L^F ≥ m_P(L)‖g‖² for all F ∈ C_P). It PASSES KT-CX1 iff, in
writing and before any claim about ζ, it does items 0–8. Items 2, 5, 6, 7 adopt KT-WW1 v2 (ww1/PLAN.md Addendum 2,
md5 ec956c56, as corrected by Addendum 3, md5 78e02a7e) where stated.

0. **Class, reach, uniformity.** P is a finite list of named properties, each a checkable statement about (a(n)), the Γ-factor and
   conductor, and the singularities; C_P is the class they cut out; ζ ∈ C_P. The claimed reach L₁ satisfies 2L₁ > 1.07. The
   theorem holds for every F ∈ C_P by one argument: an argument that evaluates the coefficients of a single F (a per-object or
   per-window certificate) is banking (KT-WW1 v2 item 6), not a class theorem.
1. **Explicit.** L₁, m_P(·) and every constant are explicit; no existence claims.
2. **Non-circular** (KT-WW1 v2 item 2 as amended by Addendum 3): no zeros, no input of RH strength, no positivity on a larger
   window; no hypothesis equivalent, given POS(L), to POS(L+δ) (T14).
3. **Each property used, non-vacuously.** Each property in P is used at a named step, and dropping it makes that step false
   (shown by a member of the larger class, certified or COMPUTED). A property used only to pin C_P to finitely many objects is a
   collapse (item 4), not a use.
4. **Not a collapse.** C_P is shown infinite, or at least to contain an object other than ζ and twists L(s + iτ, χ) of Dirichlet
   characters; a collapsing class (Hamburger, Kaczorowski–Perelli, Theorem A / KT61) makes CT_P a statement about ζ alone, scored
   under CORE's "name the d = 1 step" and KT-WW1 v2 item 7, and it cannot PASS as a class theorem.
5. **Barrier consistency (the decisive item).** L₁ < L*_F for every fake F ∈ C_P on record (X1's table, W1's table, gate 3).
   A certified fake in C_P with L*_F ≤ L₁ REFUTES the candidate. An empty fake list for C_P is not a pass: the candidate must also
   be run on the calibration fakes of the nearest larger classes (CORE closure rule (i)) and fail on each at the step that uses the
   property that fake lacks, all premises true, shown by a certified or COMPUTED witness.
6. **Precision.** At the claimed L₁ the candidate's error budget is below ζ's certified margin there (W1 §10 / gate 0 class
   values, rounded up), and m_P(L₁) ≤ every certified upper bound for every member of C_P that has one (KT-WW1 v2 item 5(a)).
7. **Kills no theorem.** Consistent with KWin and KWin2 (2L ≤ 1); its iteration or range includes the passage of n = 2 at
   2L = log 2 (KT-WW1 v2 item 5(b)).
8. **Dedekind / Siegel routing** (KT-WW1 v2 item 7): if C_P contains L(s, χ) for a real χ, or quadratic ζ_K, the candidate states
   how a real zero near 1 is excluded or that the class theorem would exclude it, i.e. it is a Siegel-zero statement (KT53(b)).

**Calibration (CORE closure rule, quoted verbatim, CORE.md :40–44, md5 b4b316ff):**

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

**Obstruction branch (what a NO must carry to be recorded as a theorem, not a mood).** A claimed obstruction "no P-inequality
reaches 2L > X" is recorded only with (a) P and C_P stated exactly; (b) a fake F with membership in C_P PROVED property by
property; (c) its negative Rayleigh quotient CERTIFIED (arb, explicit witness) and re-certified by bb; (d) for "every structural
P", the lattice enumerated and each node either collapsed by a cited theorem (read, not from memory) or barred by (b)–(c).

**Stop rule.** If no candidate passes items 0–4 and 6 jointly on paper, X2 stops and the round's output is X4's obstruction,
with its exact scope.

## 5. Gate 0 question

Is there a class theorem CT_P(L₁), over a non-collapsing class, with 2L₁ > 1.07, that passes KT-CX1 and the calibration set?
If not: what is the certified barrier map, and does it prove that every inequality reaching past 2L = 1.07 is about ζ alone?

## Addendum 1 (2026-10-17, lead): KT-CX1 v2, approved by the user

Text follows verbatim from out/KTCX1_v2_in_force.md (md5 bef818d5). It supersedes §2–§5 where they differ; §1–§5 stay as written.

# KT-CX1 v2 (IN FORCE from 2026-10-17, user-approved; appended to PLAN.md as Addendum 1)

Approval record: the user approved v2 as drafted (out/KTCX1_v2_as_approved.md, md5 69603108) and ruled on its two open points
(scope sentence: accepted; item 0(ii): finite-image point-by-point certification is banking, bb's suggestion). bb's delta check of
69603108 (REVIEW_KTCX1.md 44f9a672) then gave fixes 1–3 and two wording points: fix 1 (EP5 a(1) = 1 ✓) and fix 2 (D(1) restricted
to ζ(s + iτ)) are errata, applied; fix 3 (the two-prime window [log 3, log 4) was in no target) was put to the user, who chose
"Add T1b = [log 3, log 4)"; the TW cell wording and one conductor notation (q, with Q in brackets) are applied.

Amends PLAN.md §2–§5 (file md5 eb7d9bc7; snapshot out/PLAN_v1_as_sent.md) on bb's review [auditor's tree]/review_cx1/REVIEW_KTCX1.md
(md5 f96b6cf5; AI review, NOT an operator read-back), items CXK1–CXK8 and the wording points, all accepted. PLAN.md §1–§5 stay as
written; where this text differs, it governs. conjecture1_proved = False. PASS says nothing about correctness.

## A. Corrections to §1–§2 (wording; CXK1)

- §1: the radical bound is PROVED modulo admissibility; the envelope 16π⁴e^{9L}e^{−2πe^{2L}} is COMPUTED at the grid points and a
  sketch for all L (REVIEW_W3 W3-1 wording).
- §2 "five barriers" → six. The "axiom broken" column is CORE's calibration label, not class membership. It is replaced by the
  membership table below (W1 crossings.md dbdd71d9 object table :96–107; ✓ = has the property, ✗ = lacks it):

| fake | L*_F (cert.) | Euler product over the actual primes | Λ_F ≥ 0 | integral local data / coefficients | a(1) = 1 | Γ-FE (Γ, Q) | pole data | Ramanujan |
|---|---|---|---|---|---|---|---|---|
| TW | 0.358008 | ✓ formally (ζ(s)/(ζ(s+1−ρ₀)ζ(s+1−ρ̄₀)), a ratio of Euler products: complex local roots p^{ρ₀−1}, real Λ-weights) | ✗ (sign-indefinite) | ✗ (real weights) | ✓ | ✗ (no Γ-FE; Q^TW is ζ's frame, a choice) | ζ's, by that choice | — |
| EPQ2 | 0.413867 | ✗ | — | ✓ | ✗ (a(1) = 0: atom c(0) = log 2, frequencies log(m/2)) | Γ_C, q = 20 | simple | — |
| Gdiv | 0.553125 | ✓ | ✓ (positive integers × log 3) | ✓ | ✓ | Γ_R, q = 9 (Q = 3/√π) | ✗ (pole rows on Re s = 0, 1) | ✗ |
| H | 1.129493 | ✓ (ζ(s)P(3^{−s})) | ✗ (c(3) = −log 3, c(3⁴) = −45 log 3) | ✓ | ✓ | Γ_R, q = 81 (Q = 9/√π) | simple (ζ's) | ✗ |
| EP5 | 1.493945 | ✗ | — | ✓ | ✓ (normalised r_Q/2; unnormalised a(1) = 2) | Γ_C, q = 20 (Q = √20/2π) | simple | — |
| DH | 1.75 (onset 1.710–1.715 COMPUTED) | ✗ | — | ✗ (κ irrational) | ✓ | Γ_R(s+1), q = 5 | ✗ (entire, r_F = 0) | — |

  ("—": not established on the record; X1 fills every cell, PROVED property by property.)
  **Consequence on the record:** no class that keeps a Γ-FE and a(1) = 1 has a certified barrier below 0.535; the lowest
  such barrier is Gdiv's 0.553, and it bars only classes that drop both the single pole and Ramanujan. TW bars only classes
  dropping FE, integrality and Λ ≥ 0 together, and only under the ζ-frame form; EPQ2 only classes allowing a(1) = 0. The line
  "no P-inequality without FE reaches 2L = 0.716" is withdrawn (overstated).
- §2: Kaczorowski–Perelli's degree-1 classification without the Euler product (S^#₁ = linear combinations of L(s + iθ, χ),
  CITED-SECOND via Perelli, as CORE cites KP) is added: the degree-1, no-Euler-product nodes are explicit finite-dimensional
  spaces of DH-type combinations, which X1 enumerates exactly. Hamburger stays FROM MEMORY until read.

## B. Window data (CXK4): what can act where

Q_L^F depends only on (Λ_F(n))_{n ≤ e^{2L}}, the Γ-factor and Q, and the pole data. In order of appearance: n = 2 at 2L = log 2;
n = 3 at log 3 = 1.0986; the first multiplicative link (p² against p, Λ(4) = Λ(2)) at log 4 = 1.386; the first content of
prime-power support (Λ(6) = 0) at log 6 = 1.792. Hence:

- In (1.07, log 3) the prime side is ONE exact term c(2)·f(log 2): there is no inequality on Λ to make. A class theorem there is a
  positivity statement for arch(Γ, Q) + pole(r) − c(2)·atom(log 2) over the class's window data. It is decided by the
  **one-prime function** c*_L(Γ, Q, r): the largest c(2) (and the largest c(0) when a(1) ≠ 1) keeping that form positive
  semi-definite at L. X1 computes c* first (certified); it decides B(P) ∧ (log 3)/2 exactly for every P.
- Euler-product multiplicativity cannot be used non-vacuously below 2L = log 4, nor prime-power support below log 6.
  Integrality, Ramanujan and the degree bound on Λ_F(p) can be used from 2L = log 2.
- COMPUTED pattern (bb's reading of W1, unproved): coefficient-driven crossings sit just past (log n₀)/2 for the first
  over-weighted prime power n₀ (TW 0.358 vs 0.347; Gdiv 0.553 vs 0.549; H 1.1295 vs 1.0986).

**Targets (replacing the single "beyond 1.07").** T1: 2L₁ ∈ (1.07, log 3), the one-prime window, decided by c*. T1b: 2L₁ ∈ [log 3,
log 4), the two-prime window (n = 2, 3 only), decided by the two-prime function c*_L(Γ, Q, r; c(2), c(3)) (the region of (c(2), c(3))
keeping arch + pole − c(2)·atom(log 2) − c(3)·atom(log 3) positive semi-definite); integrality and Ramanujan can act on c(2), c(3)
there, multiplicativity cannot. T2: 2L₁ ≥ log 4,
the first window where a multiplicative inequality has anything to act on; this is where "a multiplicative or integrality
inequality that beats the radical bound" is first a non-vacuous question. **If W4's 1.07 is not upheld** (it is local,
same-session, unreviewed, ungranted banking; the reviewed record is KWin2's 2L ≤ 1), T1's lower end drops to 2L = 1 (L = 0.5),
and the record's room then includes classes barred only by Gdiv.

## C. Candidate types (CXK3, Q1(a))

- **Type (A), class theorem CT_P(L₁)**, scored by KT-CX1 v2 below.
- **Type (B), ζ-only uniform inequality**: one argument proving POS_ζ(L) for all L ≤ L₁ (2L₁ in T1, T1b or T2) using ζ's exact
  multiplicativity or integrality. Not banking (no per-window certificate), not a class theorem. Scored under KT-WW1 v2 items 0–7
  (ww1/PLAN.md Addendum 2, md5 ec956c56, as corrected by Addendum 3, md5 78e02a7e): base, reach, non-banking, Euler
  product used non-vacuously (in the sense of B above), the d = 1 step named (CORE).

**Scope sentence (CXK3; approved by the user, 2026-10-17).** The barrier method refutes only arguments whose premises a certified fake
satisfies. It cannot refute an inequality that uses ζ's exact data (a(n) ≡ 1, Λ), which no fake satisfies. So CX-1 can deliver
"no inequality whose premises are properties shared by a certified fake in C_P reaches past B(P)", and it can NOT deliver the
unqualified "no multiplicative or integrality inequality can". The gate will not report the class form as the unqualified one.

## D. Three outcomes (CXK2), replacing the dichotomy of §2 and X4's theorem

For each node P of the lattice: (1) **collapsed** by a cited theorem (read, not from memory) to ζ(s + iτ) only (a class collapsing to ζ and
the L(s + iτ, χ) is outcome (3), as item 4 says); (2) **barred** by a certified fake with membership PROVED property by property, B(P) ≤ its L*_F; (3) **open,
fake-free class of genuine L-functions** (Dirichlet L, quadratic ζ_K, Hecke): there CT_P(L₁) is a window GRH statement for the
class, Siegel-routed (item 8, KT53). The publishable obstruction reads: "past the target window, every class theorem is about ζ
alone, or is a GRH-type statement over a fake-free class" (when every node is (1), (2) with B ≤ target, or (3)).

## E. KT-CX1 v2 (the test)

A Type (A) candidate PASSES KT-CX1 v2 iff, in writing and before any claim about ζ, it does items 0–8. Items 2, 5, 6, 7 adopt
KT-WW1 v2 where stated.

0. **Class, reach, uniformity, window diversity (CXK5).** P is a finite list of named properties, each a checkable statement about
   (a(n)), the Γ-factor and conductor, and the singularities; C_P is the class they cut out; ζ ∈ C_P; 2L₁ lies in T1, T1b or T2.
   (i) The image of C_P in window data at L₁ (the tuple ((Λ_F(n))_{n ≤ e^{2L₁}}, Γ, Q, pole data)) contains points other than ζ's
   point and its vertical shifts; a P that fixes the window data makes CT_P ⇔ POS_ζ and is banking in class clothing.
   (ii) **[RULED by the user, 2026-10-17: bb's suggestion adopted]** A class theorem needs one argument covering infinitely many (Γ, Q); a class whose
   window image is finite (e.g. finitely many per conductor, by integrality + Ramanujan + degree) and is certified point by point is
   banking. (iii) For FE-less classes, P specifies the Weil form (TW has no canonical one).
   An argument that evaluates the coefficients of a single F (per-object or per-window certificate) is banking (KT-WW1 v2 item 6).
1. **Explicit.** L₁, m_P(·) and every constant are explicit; no existence claims.
2. **Non-circular** (KT-WW1 v2 item 2 as amended by Addendum 3): no zeros, no input of RH strength, no positivity on a larger
   window; no hypothesis equivalent, given POS(L), to POS(L+δ) (T14).
3. **Each property used, non-vacuously, where it can act (CXK4).** Each property in P is used at a named step, and dropping it
   makes that step false (shown by a member of C_{P∖{p}}, certified or COMPUTED). A property that cannot act at L₁ by B above
   (Euler-product multiplicativity below 2L = log 4; prime-power support below log 6) counts as unused. A property used only to pin
   C_P to finitely many objects is a collapse (item 4), not a use.
4. **Not a collapse (CXK6).** C_P contains an object that is not a ζ(s + iτ) or an L(s + iτ, χ). A class collapsing to ζ(s + iτ)
   makes CT_P a statement about ζ alone (Type (B), CORE's d = 1 step); a class collapsing to ζ and the L(s + iτ, χ) makes it a
   window GRH statement for degree 1 (outcome (3), item 8). Neither PASSES as a class theorem.
5. **Barrier consistency (the decisive item; CXK7).** L₁ < L*_F for every fake F on record whose membership in C_P is PROVED
   property by property; a certified negative quotient of such an F at some L ≤ L₁ REFUTES the candidate. "Nearest larger
   classes" means C_{P∖{p}} for each p ∈ P, each with its named fake, or listed "no fake on record". An empty fake list for C_P is
   not a pass: the candidate is run on the named fake of each C_{P∖{p}} and fails on it at the step using p, all premises true,
   shown by a certified or COMPUTED witness.
6. **Precision.** At L₁ the candidate's error budget is below ζ's certified margin (W1 §10 / gate 0 class values, rounded up), and
   m_P(L₁) ≤ every certified upper bound for every member of C_P that has one (KT-WW1 v2 item 5(a)).
7. **Kills no theorem.** Consistent with KWin and KWin2 (2L ≤ 1); its range includes the passage of n = 2 at 2L = log 2
   (KT-WW1 v2 item 5(b)).
8. **Dedekind / Siegel routing** (KT-WW1 v2 item 7): if C_P contains L(s, χ) for a real χ, or quadratic ζ_K, the candidate states
   how a real zero near 1 is excluded, or that the class theorem would exclude it (a Siegel-zero statement, KT53(b)).

**Calibration.** CORE closure rule, quoted verbatim in PLAN.md §4 (CORE.md :40–44, md5 b4b316ff); unchanged.

**Obstruction branch.** (a)–(c) as in PLAN.md §4; (d) becomes: for "every structural P", the lattice is enumerated and each node
is (1) collapsed by a cited theorem (read), (2) barred by (b)–(c), or (3) open and fake-free (stated as such, with its GRH-type
reading); the scope sentence of C is quoted with any obstruction claim.

**Stop rule (CXK8).** If no candidate passes items 0–6 and 8 jointly on paper, including item 5 and the calibration run, X2 stops
and the round's output is X4's obstruction with its exact scope (C, D).

**Gate 0 question (replacing §5).** Is there a Type (A) class theorem over a non-collapsing class, or a Type (B) uniform ζ-only
inequality, with 2L₁ in T1, T1b or T2, that passes its kill test and the calibration set? If not: what is the certified barrier map
(c* first), which nodes are collapsed, barred or open-fake-free, and what exactly — in the class form only — does it prove?

## F. Track changes

X1 computes the one-prime function c*_L(Γ, Q, r) first and then the two-prime region (certified, W1's exact-witness engine), then the membership table's
blank cells, then optimised fakes per node (including KP's S^#₁ DH-type spaces, enumerated exactly). X2 attempts Type (A) at T1
via c*, Type (A)/(B) at T1b via the two-prime c*, and Type (A)/(B) at T2. X3 and X4 as in PLAN.md §3, with D's three outcomes.

## Addendum 2 (2026-10-17, lead): errata approval

The user approved fixes 1 and 2 of Addendum 1 (EP5 a(1) = 1 ✓; outcome D(1) limited to ζ(s + iτ)), asked after the fact at bb's
governance note (REVIEW_KTCX1.md 2a329a1a): "Apply fixes 1–2". Addendum 1 stands as recorded (182077a2); nothing in it changes.

## Addendum 3 (2026-10-18, lead): erratum Ec1 to KT-CX1 v2, approved by the user

bb found a gap in Addendum 1 §B that it missed when recording KT-CX1 v2 (REVIEW_X1a.md 1e66d7cd, [auditor's tree]/review_cx1/X1a/):
"the one-prime function c*_L(Γ, Q, r): the largest c(2) ... keeping that form positive semi-definite ... it decides B(P) ∧ (log 3)/2
exactly for every P" sees only the upper end. The admissible set is an interval, and with a pole its lower end is positive from
L = 0.38 in ζ's frame (X1a, CERTIFIED), so a class can fail through its lower end (the d = 1 Ramanujan class does: Λ_F(2) = 0 is
certified indefinite). The user approved on 2026-10-18 ("Apply Ec1"): **read c*_L(Γ, Q, r) as the admissible interval
I_L = [c_lo, c_hi] of c(2) keeping the form PSD at L (c* = c_hi); a class's one-prime question is decided by both ends; with a pole
c_lo > 0 for L ≥ 0.38 in ζ's frame.** Addendum 1
stays as written; this addendum governs where they differ. No result depends on it: X1a computed and certified both ends.

## Addendum 4 (2026-10-18, lead): erratum Ec2 to KT-CX1 v2, approved by the user

Proposed by bb (REVIEW_X1b.md ec8c1382, [auditor's tree]/review_cx1/X1b/), at X1b's request to fix the Ramanujan reading; put to the
user verbatim and approved on 2026-10-18 ("Apply Ec2"). Text, verbatim:

In KT-CX1 v2 Addendum 1 §A, 'Ramanujan' means a(n) ≪ n^ε (CORE :13–18); the Euler-product growth clause is not a lattice property (it follows from Λ ≥ 0 + Ramanujan inside P*; a degree-1 class that adds it collapses to ζ by Soundararajan). Accordingly H's broken axiom is Λ ≥ 0 (c(3) = −log 3), not Ramanujan, and TW's pole-data cell is ✗ (poles at ρ_ζ + ρ₀ − 1), not 'ζ's, by that choice'.

Addendum 1 stays as written; this addendum governs where they differ. No verdict changes.
