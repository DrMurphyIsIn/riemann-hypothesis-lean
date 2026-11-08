# CX-1 / X4: the obstruction memo — what the barrier method proves, in class form, about window positivity past 2L = 1.07

2026-10-18. Round CX-1 (lead: the Riemann researcher, [session id]), track X4 as briefed by the lead. One agent,
one session, **unreviewed** until bb (the Riemann Auditor, another session) records it. **conjecture1_proved = False. Nothing here is
progress on RH.** This memo computes nothing new. It assembles the round's inputs into the obstruction that KT-CX1 v2 permits, in its
class form only, and says exactly what is and is not established. No Lean, no git, no emoji; nothing written outside `cx1/X4/`.
Revision 2 (same session, before any report): two overstatements tightened — §2.6, which classes EPQ2 and TW bar (E, N, U together;
Γ, N, I, S together), and Theorem T1(a)'s wording. Pre-edit copy `out/obstruction_pre_v2.md` (md5 fb433c3c). Revision 3 (same session,
on the lead's update): erratum Ec2 is user-approved and RECORDED (PLAN.md Addendum 4), so the "both readings of Ramanujan" hedge is
dropped; X1b (04279fc6) and X5 (b579e2c9) are now of record, so Theorem Λ loses its PROVISIONAL label and the rigidity Theorem's inputs
shrink to admissibility alone (bb's density proof; Lemma A with limsup); one sentence on KF-1's K1 (3173ddec) as a parallel confirmation
of the precision law. X2's memo (scoring.md c5e6f05b, UNREVIEWED) appeared while this revision was in progress and is folded into §0
item 7, §2.6, §5.2, §5.5–5.6, §6 and the appendix. Pre-edit copy `out/obstruction_pre_v3.md` (md5 dca1be61). Revision 4 (same session, on
the lead's trigger): X2's revision c5e6f05b (462 lines) read by diff against 3305f815 — the transport comb now carries Λ(4) = Λ(2) explicitly
(check 1(c′), X5's d₂₄ chord), and with the local-root bound in P every on-record fake is two or more properties away from X2's A2 class;
X2's item 8 is presented as its unreviewed observation, not as overriding Ec2. Pre-edit copy `out/obstruction_pre_v4.md` (md5 6fff8b2b).
Revision 5 (same session, on the lead's trigger): X2's revision 3 (df6cc981, 500 lines) read by full diff against c5e6f05b. X2 WITHDRAWS its
item 8 in favour of Ec2 (the local-root bound is derived inside nodes keeping E, N, R and unavailable otherwise; A1 drops |a(n)| ≤ 1 and its
image at 2 becomes ℤ_{≥0}·log 2), so this memo's passages on item 8 and on R_loc refinements are removed; F₀ is now the SECOND FE-only fake
(F₂ first, through the upper end of I_L; F₀ through the lower end); and X2's acting-step observation (at T1/T1b a candidate fails on F_z at
no acting step, since its N-defect sits at n = 4 outside the window; H is the in-window single-drop N witness at T1b; N acts from T2) is
folded into §2.6, Theorem Λ and §6. Pre-edit copy `out/obstruction_pre_v5.md` (md5 a8200244). Revision 6 (same session, on the lead's
trigger, from bb's rulings): bb's arb re-certifications of the load-bearing witnesses (RECERT_CX1.md ae836a7c) are entered, so item (c) is
now met strictly for Theorems T1, Λ (barred nodes) and P at the two T1 windows, with what remains un-re-run listed; bb's ruling on X2's item 8
(no further erratum) and bb's binding item X2-B1 (REVIEW_X2.md 555a7f0b) are applied to every acting-step sentence. Pre-edit copy
`out/obstruction_pre_v6.md` (md5 27ba69b7). Revision 7 (same session, on the lead's crossed message): X2's status updated from UNREVIEWED to
REVIEWED by bb (REVIEW_X2.md 555a7f0b; Lemma M, the local-root derivation, F₀'s identification and B1's two negatives verified; not yet of
record, X2-B1 pending) at every citation. Pre-edit copy `out/obstruction_pre_v7.md` (md5 78e766da). Revision 8 (same session, the final
revision before the gate, applying bb's REVIEW_X4.md c270e240, read in full): X4-B1 (the zeros-only {S, R} member is Gdiv, whose zeros-only
form is H's; H fails N under Ec2), X4-B2 (Γ defined per CORE :13, :18, the singularities left to S; X1b §1's divergent wording noted),
X4-B3 (the degree-1 dichotomy restricted to the nodes keeping E, Γ, S, R), X4-B4 ("a pole forces q = 1" withdrawn: false in S♯₁), X4-B5
(X2 RECORDED at 73bd2984; §5.2's heading; §5.1(a); the bb-checked list), X4-B6 (Gdiv is rejected in-window at S through its frame, and
at R only through the derived bound), and bb's eight wording items. No barrier number, verdict or node count changes. Pre-edit copy
`out/obstruction_pre_v8.md` (md5 c0f5cd1c).

Inputs, read in full this session, with md5 and review status. The status travels with every citation below.

| file | md5 | status |
|---|---|---|
| `cx1/PLAN.md` | e45cf3fa (296 lines) | plan of record. Addendum 1 = KT-CX1 v2 IN FORCE (user-approved); Addendum 2 = errata; Addendum 3 = erratum Ec1; Addendum 4 = erratum Ec2 ("Ramanujan" = a(n) ≪ n^ε; the growth clause is not a lattice property) — all user-approved and RECORDED by bb (REVIEW_KTCX1.md) |
| `cx1/X1a/cstar.md` | 4cd6221f | **RECORDED** (bb, REVIEW_X1a.md 1e66d7cd) |
| `cx1/X3/ledger.md` | 69be69f9 | **RECORDED** (bb, REVIEW_X3.md 2de8754c, revision 2 record) |
| `cx1/X1b/lattice.md` | 04279fc6 (revision 3; eaabf6f3 was the version bb reviewed) | **RECORDED** (bb, REVIEW_X1b.md 7355e505; X1b-B1, X1b-B2 and Ec2 applied; one residual slip, the z = 10 zero rows, does not block) |
| `cx1/X5/rigidity.md` | b579e2c9 (revision 1; c1d717c9 was the version bb reviewed) | **RECORDED** (bb, REVIEW_X5.md 248662d2; X5-B1 applied; density step PROVED by bb's argument) |
| `kf1/K1/theory.md` | 3173ddec | KF-1 track K1, recorded per the lead; §0 read here for one sentence in section 3 |
| `cx1/notes/rigidity.md` | b8a3b17a | the lead's design note; not a memo of record |
| `ww1/gates/gate0.md` | bf01c550 | WW-1's gate of record (rev 3), verdict NO |
| `CORE.md` | 263fc7da | v2026-10-15.11; quoted verbatim only, with line numbers |
| `cx1/X2/scoring.md` | 73bd2984 (520 lines; its earlier versions 3305f815 (read to EOF), c5e6f05b and df6cc981 were read first, the revision diffs between them in full, and the 73bd2984 delta per bb's record note) | **RECORDED** at 73bd2984 (520 lines; bb, REVIEW_X2.md 36fe23d0, X2-B1 applied; Lemma M, the local-root derivation, F₀'s identification and B1's two negatives verified by bb); its conclusion is folded in, its scoring not duplicated |

Labels, as the inputs use them: **PROVED** (argument written down, elementary), **PROVED-sketch** (modulo a named routine step),
**CERTIFIED** (python-flint ball arithmetic, every operation enclosed, one explicit witness; never a kernel check), **COMPUTED** (float or
unenclosed arb/mpmath), **CITED-READ** (source read by the track named), **CITED-SECOND** (statement read in a named secondary),
**FROM MEMORY**, **CONJECTURED**. Two further words are used for bb's part. **bb-checked** means bb verified a step by hand or
re-evaluated a witness with its own independent mpmath code (40 digits; a COMPUTED check, agreeing to 10–12 digits). **bb re-certified**
means an enclosed arb re-run by bb from the stored exact witness; bb has ruled that this, and not a COMPUTED cross-check, is what the
obstruction branch's item (c) requires, and has done it for CX-1's load-bearing witnesses (RECERT_CX1.md ae836a7c, 2048 bits, W1's wcert2
engine, enclosures identical to the tracks'): X1b's F₂₀₀, F₅₀, F₃, F₂ and the full-divisor member P = [1, 2, 4, 4, 4]; X3's certificates (a)
and (b) at L = 0.54 and 0.549; X1a's ζ-frame pinning at L = 0.535 and 0.5493 (both ends, A₂ signs certified); and, from WW-1, W3's C1
(A_L at 0.377: −0.0146 ± 6.8e−5), which covers F₀ and the datum c(2) = 0. Not re-run: H at 1.129493, X3's other twelve windows, X1a's
two-prime needle, X5's 226 outer bounds, the remaining X1b witnesses. Where only a bb-check exists, this memo says so.

---

## 0. One screen

1. **The question only has content in class form (section 1).** "An inequality that beats the radical bound at one window beyond
   2L = 1.07" cannot mean "certifies ζ's positivity there": W4 does that per window and KT-WW1 v2 item 6 calls it banking. The
   contentful reading is a class theorem CT_P(L₁): one argument, from a named property set P, giving window positivity for every
   object in the class C_P ∋ ζ up to L₁ > 0.535. The reach lemma (PROVED, trivial) says such a theorem cannot pass the first certified
   fake in C_P, so each class has a barrier B(P). The scope sentence of KT-CX1 v2 §C (quoted verbatim in section 1) fixes what a
   barrier refutes: arguments whose premises a certified fake satisfies, never an argument that uses ζ's exact data.
2. **The one-prime window is decided, and it is banking (section 2.3; X1a RECORDED, X3 RECORDED).** In T1 = (1.07, log 3) the prime
   side is the single term c(2)·atom(log 2), and the admissible interval of c(2) in ζ's own frame is CERTIFIED inside
   log 2 + [−1.19e−4, +6.5e−6] at 2L = 1.07 and log 2 + [−5.6e−5, +2.15e−6] at 2L = 1.0986. Any integrality of a(2) therefore pins the
   window image of a class in ζ's frame to ζ's point, and the "class theorem" there is POS_ζ(L₁) itself (banking in class clothing,
   item 0(i)/(ii)). The Ramanujan class without "unramified at 2" contains c(2) = 0 in ζ's frame, and that window-data point is
   CERTIFIED indefinite from L = 0.377 (W3 C1, nesting; X1a's c_lo > 0 from 0.38): a class theorem over it is FALSE at every T1 window.
   The other frames are wide (intervals of width ≥ 0.07 against 1.2e−4) and reduce, by the conductor lemma (PROVED), to one positivity
   theorem per (Γ, r) at a threshold conductor, which says nothing about ζ: outcome D(3), Siegel-routed.
3. **The lattice is mapped (section 2.5; X1b RECORDED 04279fc6).** With P* = {E, N, I, U, Γ, S, R} and "Ramanujan" = a(n) ≪ n^ε
   (erratum Ec2, PLAN.md Addendum 4, user-approved and RECORDED; the Euler-product growth clause is not a lattice property): every node
   dropping Λ ≥ 0 (N) is barred at B ≤ 0.3467188 (2L = 0.69344) by F_z = ζ(s)(1 + z·2^{−s} + 2·4^{−s}), z ≥ 3, which fails exactly one
   lattice property, N (membership PROVED by X1b, bb-checked by hand; it also fails the growth clause, necessarily, since a member
   satisfying it would be ζ by Soundararajan); every node dropping the Γ-FE is barred at B ≤ 0.363125 (2L = 0.72625) by F₂ = ζ(s)(1 + 2^{−s})
   in ζ's frame; {S, R} dropped together is barred at 0.352344 (full-divisor convention) or 1.129493 (zeros-only, via Gdiv — in C_{S,R},
   N by Lemma G0 — whose zeros-only form is H's, W1 CERTIFIED; H itself fails N under Ec2 and is not in C_{S,R}). In degree 1 P* and
   {I} collapse to ζ (Soundararajan READ by X1b, bb-checked against the text; Hamburger via Perelli, READ by X1b, not by bb). **Nine nodes
   are undetermined**: {E}, {S}, {R} (collapse only CITED-SECOND), {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R} — no fake on record, no
   collapse theorem read. In degree 2 the N-Γ-keeping nodes are open fake-free (quadratic ζ_K; outcome D(3)) or undetermined. Every
   barrier found lies at 2L ≤ 0.72625, far below the targets, and below the proved KWin2 window 2L ≤ 1 — except {S, R} under the
   zeros-only convention (2L = 2.259).
4. **The precision ledger (section 3; X3 RECORDED).** What an inequality must control is an O(1) form to absolute precision equal to
   ζ's certified margin: U_L = 1.064607e−7 at L = 0.54 (T1), 1.607803e−9 at 0.60 (T1b), 4.184404e−13 at 0.70 (T2), 6.282776e−30 at
   1.0 (2L = 2). Lemma P (PROVED, bb-checked): every pointwise bound |ψ(x) − x| ≤ B(x) valid for ζ on [1, e^{2L}), 2L ≤ 2.07, is also
   satisfied by the comb Λ + t·δ_{log 2} for every 0 ≤ t ≤ 5 − log 60 = 0.9057, and for t = 2^{−k} (X3's certificate (a); k = 4 at L = 0.4,
   17 at 0.54, 18 at 0.549, 24 at 0.6) that comb's window form is CERTIFIED negative at every window L ≥ 0.4 in the table. So no explicit PNT, sieve, large-sieve or Beurling–Selberg family comes within a factor 2.1e5 (T1) to 2.1e29
   (2L = 2) of the margin; the only inputs below the margin are exact (unramified at 2 / conductor 1; Λ(4) = Λ(2); Λ(6) = 0), and the
   first of them pins the comb to ζ's: banking.
5. **The positive content (section 4; X5 RECORDED b579e2c9).** The admissible comb body S_L = {w : arch + pole − Σ w_n atom_n ⪰ 0} is a
   closed convex cylinder (PROVED), and near ζ's comb it is, to the accuracy of the next spectral rung, the intersection of two
   half-spaces, one per parity (COMPUTED; 226 CERTIFIED outer bounds, one bb-checked to 10 digits): a thin slab transverse to the Λ(2)
   direction, thickness [−3.5e−26, +8.1e−29] in Λ(2) at 2L = 2, asymmetric by the parity gap. The Theorem (PROVED-sketch modulo the one
   routine input, admissibility in the explicit formula — the step W3.2 also leaves routine; UNCONDITIONAL): no finite perturbation of
   ζ's comb lies in every S_L; (∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, with equality iff RH. The density step is PROVED (bb's strip-analyticity
   argument, applied in revision 1); the COMPUTED signs of eleven integrals serve only the explicit coordinate-direction witnesses. bb
   endorses X5's scope: the argument uses only that the base form has a radical {ĝ = Ξ_F·p} and that a finite perturbation's symbol has
   mean zero, so it holds for any object with a functional equation — a property of finite Dirichlet structure, not of ζ. It turns RH
   into an existence question; it does not prove RH, bars no inequality by itself, and says nothing about infinitely supported
   perturbations (the fakes) or about existence.
6. **The conclusion, in class form only (section 5).** What is established: at T1 every class theorem containing ζ is POS_ζ(L₁) in
   ζ's frame (banking) plus a window-positivity statement over other frames that says nothing about ζ (Theorem T1, from RECORDED inputs);
   no inequality whose premises admit X3's certified combs reaches any window L ≥ 0.4 (Theorem P, RECORDED); every lattice node dropping
   N or Γ is barred below 2L = 0.73 (Theorem Λ, RECORDED inputs). **What is NOT established**: the full obstruction of KT-CX1 v2 §D
   ("past the target window every class theorem is about ζ alone or GRH-type over a fake-free class") requires every node to be
   collapsed, barred or open-fake-free, and nine nodes are undetermined; so the obstruction branch's item (d) is not met for "every
   structural P", and this memo does not claim it. Item (c) IS met strictly, by bb's arb re-runs (RECERT_CX1.md ae836a7c), for Theorem T1
   (both ends of the pinning and clause (c) via W3 C1), for Theorem Λ's barred nodes ({N} via F_z, {Γ} via F₂ and F₀, {S, R} full-divisor)
   and for Theorem P at the two T1 windows; not for H (zeros-only {S, R}), X3's other twelve windows, X1a's needle or X5's chords.
7. **X2's scoring (section 6; scoring.md 73bd2984, RECORDED by bb, REVIEW_X2.md 36fe23d0): the stop rule of KT-CX1 v2 fires.** Three Type (A) candidates (A1: T1
   over the degree-1 node {E} under Ec2's R; A2: T1b over P* in degree ≤ 2, ζ and the quadratic ζ_K; A3: the same at T2) and three Type (B)
   candidates (transport across log 4 via Λ(4) = Λ(2); X5's radical functions; the exact recursion Λ ⋆ 1 = log)
   were written down and scored. Every Type (A) candidate decomposes into POS_ζ(L₁) in ζ's frame (banking) plus frame-positivity
   statements over genuine L-functions or over members nobody has exhibited, and fails items 0, 1, 5 (no mechanism to run) and 6
   jointly; A2/A3 are outcome D(3). Every Type (B) candidate collapses into banking or into a one-sided bound: in particular, the
   two-prime comb continued past log 4 with Λ(4) := 0 is indefinite at once, and a Λ(2) anywhere inside X1a's certified T1b needle but
   7.2e−10 below log 2, with Λ(4) = Λ(2) kept exactly, is already indefinite at 2L = 1.40 (X5's CERTIFIED d₂₄ chord), so transport across
   log 4 needs ζ's exact Λ(2) — the comb itself. X2's Lemma M (PROVED there, given the local-root bound; that bound is derived inside
   every node keeping E, N and R by X1b's L6 plus a dominant-root remark, PROVED-sketch, and is unavailable once N is dropped or E is
   absent): in P* and its E-N-keeping nodes the window image at each prime is finite (two points in degree 1, four in degree 2), so at T1b
   and T2 a "multiplicative inequality" over such a class is an exact finite case analysis, and X1a's T1 reduction extends to every
   target; in A1's node {E} the image at 2 is all of ℤ_{≥0}·log 2. X2 also exhibits F₀ = ζ(s)(1 − 2^{−s}), which keeps E, N, I, U, S, R and
   |a(n)| ≤ 1 and fails only the FE: in ζ's frame its form is the prime-free A_L, CERTIFIED negative at L = 0.377 (W3 C1, bb re-ran). It is
   the SECOND FE-only fake under Ec2 (X1b's F₂ is the first, through the upper end of I_L; F₀ bars through the lower end, the Ec1 side).
   And an acting-step observation, in the form bb's X2-B1 requires: at T1 and T1b a candidate that uses only in-window properties fails on
   F_z at no step — its only lattice defect, N at n = 4, lies outside the window and its indefiniteness is driven by the size of c(2) — while
   a candidate that uses the derived local-root bound (N on all prime powers) rejects F_z at the N-step, F_z's own defect, and rejects TW at
   N rather than at its CORE label; N acts in-window against F_z only from T2; at T1b the in-window single-drop N witness is H
   (c(3) = −log 3), positive throughout T1b.

---

## 1. The question, and why only the class form has content

The round opened on the user's word (PLAN.md e45cf3fa :5–8, the plan of record; unchanged since 92ffcd4d; quoted):

> "Then attack the WW-1 inequality directly as the single crux ... set a kill test first, as before, then run a narrow search for any
> multiplicative or integrality inequality that beats the radical bound at even one window beyond 2L = 1.07. Failing that, it would
> prove that no inequality of this type can, which would itself be a publishable obstruction."

The crux it refers to is WW-1's (gate0.md bf01c550 :126–129, "What would change the verdict", quoted):

> "An inequality on Λ over [1, e^{2L+2δ}], from multiplicativity and integrality alone, controlling the boundary coupling
> ∫(g_in ⋆ w̃) dE to relative precision of the size of ζ's margin, with a margin defined without the zeros (W2, W3). The size
> exp(−c·L e^{2L}) rests on W3's fitted law, which is COMPUTED and CONJECTURED; the unconditional fact is the radical bound. Any such step
> must still pass KT-WW1 v2 items 0–7 and the calibration set. None is on record."

The first thing the lead did, and the thing this memo stands on, was to notice that the phrase "beats the radical bound at one window
beyond 2L = 1.07" has a trivial reading and a contentful one. The trivial reading is "certifies that ζ's window form is positive at some
2L > 1.07". That is exactly what W4's staged pipeline does, window by window (KWin3's 2L ≤ 1.05 and 1.07 are local, same-session,
unreviewed, ungranted; PLAN :17–18), and KT-WW1 v2 item 6 names it banking: by the recorded 2026-10-11 decision a per-window certificate
of ζ's own form carries no information about the zeros. So the user's "no inequality of this type can" cannot be about certificates; it
has to be about *arguments*, and an argument that works for ζ because of which properties ζ has is, by definition, a theorem about every
object with those properties. That is PLAN §2's reframing (PLAN :25–29):

> (CT_P(L₁)) For every object F in a class C_P cut out by a named property set P (each property a statement about the Dirichlet
> coefficients, the Γ-factor/conductor, the poles), the window Weil form Q_L^F is positive semi-definite for all L ≤ L₁, by one argument.

with ζ ∈ C_P and 2L₁ > 1.07. KT-CX1 v2 (Addendum 1, in force) adds a second candidate type, (B), a ζ-only uniform inequality proving
POS_ζ(L) for all L ≤ L₁ by one argument from ζ's exact multiplicativity or integrality — not banking (no per-window certificate), not a
class theorem, scored under KT-WW1 v2 — and the three outcomes of §D (PLAN :213–217, quoted):

> For each node P of the lattice: (1) **collapsed** by a cited theorem (read, not from memory) to ζ(s + iτ) only (a class collapsing to
> ζ and the L(s + iτ, χ) is outcome (3), as item 4 says); (2) **barred** by a certified fake with membership PROVED property by property,
> B(P) ≤ its L*_F; (3) **open, fake-free class of genuine L-functions** (Dirichlet L, quadratic ζ_K, Hecke): there CT_P(L₁) is a window GRH
> statement for the class, Siegel-routed (item 8, KT53). The publishable obstruction reads: "past the target window, every class theorem
> is about ζ alone, or is a GRH-type statement over a fake-free class" (when every node is (1), (2) with B ≤ target, or (3)).

And it fixes, once and for all, what the barrier method can and cannot deliver. This is the sentence every obstruction claim in this memo
must be read with (PLAN :206–209, the scope sentence, approved by the user 2026-10-17, quoted verbatim):

> **Scope sentence (CXK3; approved by the user, 2026-10-17).** The barrier method refutes only arguments whose premises a certified fake
> satisfies. It cannot refute an inequality that uses ζ's exact data (a(n) ≡ 1, Λ), which no fake satisfies. So CX-1 can deliver
> "no inequality whose premises are properties shared by a certified fake in C_P reaches past B(P)", and it can NOT deliver the
> unqualified "no multiplicative or integrality inequality can". The gate will not report the class form as the unqualified one.

So the user's sentence "no inequality of this type can" is, on the record, deliverable only as: *no inequality whose premises are shared
by a certified fake in C_P reaches past B(P)*. The reason is not caution for its own sake. An argument that uses the fact that ζ's
coefficients are all 1 — that the prime side is *the* comb Λ — is not refuted by any fake, because no fake has that comb. Such an argument
is Type (B); it is tested by KT-WW1 v2's items (non-circularity, non-banking, the d = 1 step named), not by barriers. What barriers decide
is the Type (A) question: can a *property-structural* argument reach past 1.07? That is the question this memo answers, and the answer
has the shape of a map, not a single theorem.

Two words that recur. **Banking** (KT-WW1 v2 item 6; PLAN :90–91, :231): an argument that evaluates the coefficients of a single F, per
object or per window, is a certificate for that object, not a class theorem; by the user's ruling of 2026-10-17 (item 0(ii)) a class whose
window image is finite and is certified point by point is also banking. **Window data** (PLAN §B, :174–196): Q_L^F depends only on
((Λ_F(n))_{n ≤ e^{2L}}, the Γ-shape, the conductor, the pole data); n = 2 enters at 2L = log 2 = 0.6931, n = 3 at log 3 = 1.0986, the first
multiplicative link Λ(4) = Λ(2) at log 4 = 1.3863, the first prime-power-support fact Λ(6) = 0 at log 6 = 1.7918. Hence the three targets:
T1 = (1.07, log 3), the one-prime window, where the prime side is one exact term and "an inequality on Λ" is a bound on the size of
Λ_F(2); T1b = [log 3, log 4), the two-prime window; T2 = 2L ≥ log 4, the first window where a multiplicative inequality has anything to
act on. The record's proved windows are KWin (2L ≤ log 2) and KWin2 (2L ≤ 1), on main (PLAN :17).

---

## 2. The reach lemma and the barrier map

### 2.1 The reach lemma (PROVED, trivial; PLAN :31–32, restated)

Let P be a property set, C_P its class, and suppose some F ∈ C_P has a certified negative Rayleigh quotient Q_{L_F}^F(g)/‖g‖² < 0 at some
window L_F. Then CT_P(L₁) is false for every L₁ ≥ L_F, because CT_P(L₁) asserts Q_L^F ⪰ 0 for every F ∈ C_P and every L ≤ L₁, and L = L_F
is such an L. Writing L*_F for the least window at which a certified negative quotient of F is held (W1's T12 definition: a rigorous upper
bound on the true first crossing), the reach of any P-argument is at most

    B(P) := inf_{F ∈ C_P, membership PROVED} L*_F,

the **barrier** of the class. Two remarks make it usable. First, nesting (X1a §2(a), X5 Fact 2, both PROVED): a test function admissible at
L is admissible at every L' ≥ L and its quotient does not change, so a negative quotient at L_F persists at every larger window — a
barrier, once placed, stays. Second, the barrier is only as good as the membership proof: a fake that lacks one of P's properties bars
nothing in C_P, which is why KT-CX1 v2 §A replaced the "axiom broken" column of the fake table by a property-by-property membership table,
and why X1b's first job was to complete it.

### 2.2 The six barriers already on the record (W1, CERTIFIED; as read by KT-CX1 v2 §A, PLAN :156–169)

W1 (crossings.md dbdd71d9, RECORDED in WW-1) placed six fakes, each with a CERTIFIED negative quotient: TW at L* = 0.358008, EPQ2 at
0.413867, Gdiv at 0.553125, H at 1.129493, EP5 at 1.493945, DH at 1.75 (onset 1.710–1.715 COMPUTED). KT-CX1 v2 §A's membership table,
corrected by X1b (section 2.5), reads them as follows for the targets. TW (no Γ-FE of Selberg type; it has a pole at ρ₁ + ρ₀ − 1, X1b ARB;
real but sign-indefinite Λ; non-integral a(2) = 2.6788) bars only classes that drop the FE, integrality and Λ ≥ 0 together, and only in
ζ's frame (item 0(iii): FE-less classes must specify the Weil form). EPQ2 (a(1) = 0) bars only classes that allow a(1) = 0. Gdiv (pole rows,
a(3^k) ≍ 3^k) bars only classes dropping both the single pole and Ramanujan, at 0.553 > 0.535. H, EP5, DH are above T1 altogether. **So the
record's consequence, as PLAN :166–169 states it: no class keeping a Γ-FE and a(1) = 1 had a certified barrier below 0.535 when the round
opened.** The round's job was to find out whether that was a fact about the classes or about the fake list.

### 2.3 The one-prime window: X1a's interval (RECORDED 4cd6221f; REVIEW_X1a 1e66d7cd)

The decisive simplification is PLAN §B's: below 2L = log 3 the prime side is one term. Write, for a frame (Γ, q, r), B_L(g) := arch_{Γ,q}(g)
+ r·pole(g) and A₂(g) := 2·2^{−1/2} f_g(log 2), with f_g = g ⋆ g̃ (W1's atom; X1a §1 quotes the code lines). Then for every object F with that
frame and 2L < log 3,

    Q_L^F(g) = B_L(g) − c_F(2)·A₂(g),     c_F(2) = Λ_F(2),

and the class question is the question of which c(2) keep this positive. X1a defines the **admissible interval** I_L(Γ, q, r) := {c ∈ ℝ :
B_L − c·A₂ ⪰ 0 on all g supported in [−L, L]}; it is an intersection of half-lines, so a closed interval [c_lo, c_hi] or empty (PROVED;
bb-checked). The lead's c*_L is c_hi; erratum Ec1 (Addendum 3, user-approved, RECORDED) reads the one-prime function as the whole interval,
because the lower end bites: in ζ's frame **c_lo > 0 from L = 0.38**. The reason is a sign fact X1a proves and bb checked by hand
(§2(c)): the pole term is 2Φ_g(0)Φ_g(1), which is +2Φ_g(1)² on even g and −2Φ_g(1)² on odd g, so arch + pole is indefinite on the odd block
past L ≈ 0.38 (CERTIFIED instances: B(g)/‖g‖² ≤ −7.80e−2 at L = 0.40 and ≤ −4.30e−1 at L = 0.549 for explicit odd g), and ζ's form is
positive on those g only because A₂(g) < 0 there and the prime term +log 2·|A₂(g)| restores it. **Positivity in ζ's frame on odd test
functions past 2L = 0.76 is carried by the prime 2 against the pole, and any argument for it must use a lower bound on Λ_F(2).** This is
W3.1(b)'s two-sidedness located at p = 2, and it is the reason the d = 1 Ramanujan class fails (X3-B1, section 3).

Here is ζ's frame (Γ_R(s), q = 1, r = 1), from X1a §0 and §5.1; the COMPUTED values are N = 192 and converged to the digits shown, the
CERTIFIED values are outer bounds from explicit N = 128 witnesses at 2048 bits (log 2 = 0.6931471806):

| 2L | I_L = [c_lo, c_hi] (COMPUTED) | CERTIFIED outer bound | c_hi − log 2 | log 2 − c_lo |
|---|---|---|---|---|
| 0.7160 (TW's L) | [−1.12659, 1.85090] | c_hi ≤ 1.8517855291 < Λ_TW(2) = 1.8567864466 | 1.16 | 1.82 |
| 0.80 | [0.54167, 0.73214] | — | 3.9e−2 | 1.5e−1 |
| 1.00 (KWin2's edge) | [0.692310, 0.693199] | c_lo ≥ 0.6923101426, c_hi ≤ 0.6931986653 | 5.1e−5 | 8.4e−4 |
| **1.07** (T1's lower end) | [0.6930290, 0.6931537] | **c_lo ≥ 0.6930289164, c_hi ≤ 0.6931536796** | **6.5e−6** | **1.19e−4** |
| 1.0986 (T1's upper end) | [0.6930916, 0.6931493] | **c_lo ≥ 0.6930916046, c_hi ≤ 0.6931493253** | **2.15e−6** | **5.6e−5** |

bb re-evaluated both witnesses at L = 0.5493 with independent code and agreed to 12 digits (c_hi ≤ 0.693149325295, c_lo ≥ 0.693091604555;
REVIEW_X1a "Verified"). By nesting, the interval at T1's upper end bounds the T1-wide intersection: **every one-prime data point with ζ's
Γ, conductor and pole that is positive throughout T1 has c(2) ∈ [log 2 − 5.6e−5, log 2 + 2.2e−6]** (X1a §0, CERTIFIED outer bound). The
room above ζ is of the order of ζ's own margin: (c_hi − log 2)/λ_min^ζ = 88 at L = 0.45, 55 at 0.50, 39 at 0.549 (COMPUTED), and the room
below is about 25 times larger because the odd block is softer. Both go to zero as the margin does.

Three consequences, each PROVED given the certified bounds (X1a §6, Q3; bb: "the logic is sound, given the CERTIFIED outer bounds"):

(i) **The identity.** In ζ's frame B − log 2·A₂ = Q_L^ζ identically, so "log 2 ∈ I_L(Γ_R, 1, 1)" *is* POS_ζ(L). A class theorem whose class
contains ζ proves, in ζ's frame, exactly that the class's range of c(2) sits inside I_L.

(ii) **Integrality pins.** If P contains any integrality of a(2) — a(2) ∈ ℤ, or Λ_F(2) ∈ (log 2)ℤ, or Ramanujan + a(2) ∈ ℤ — then on members
in ζ's frame c_F(2) ∈ (log 2)ℤ ∩ [log 2 − 1.19e−4, log 2 + 6.5e−6] = {log 2}: the window image of C_P in ζ's frame is ζ's point. That part of
CT_P(L₁) is POS_ζ(L₁) and nothing else: **banking in class clothing** (item 0(i): a P that fixes the window data makes CT_P ⇔ POS_ζ; item
0(ii), the user's ruling: a finite window image certified point by point is banking). Without integrality the image is an interval of
width ≤ 1.3e−4 about log 2 and the statement is POS_ζ(L₁) together with a Lipschitz bound in c(2); it is not a statement about any other
*object*, because in that frame there is no other object: Hamburger (Perelli 2016 Thm 2.1, READ by X1b; the 1921 primary not read; bb has
not read Perelli) collapses "(Γ_R(s), q = 1), (s − 1)^m F entire" to cζ.

(iii) **The lower end excludes the Ramanujan class.** c_lo > 0 means c(2) = 0 is EXCLUDED in ζ's frame from L = 0.38 on (CERTIFIED, via
W3 C1 at 0.377 and X1a's odd witnesses). The class {degree 1, Ramanujan at 2, Λ_F(2) real} contains the window-data point Λ_F(2) = 0 (in
degree 1: ramified at 2, a trivial 2-factor), so CT_P over it is **FALSE at every T1 window**; what removes that point is the exact input
"unramified at 2", which follows from conductor 1 (X3 §2(a), RECORDED; bb's X3-B1). With it, d = 1 + integrality + Λ ≥ 0 pin Λ(2) = log 2:
one point, banking, P* = {ζ}.

**The other frames are wide.** X1a computed thirty frames and certified outer bounds for each at L = 0.535 and 0.549 (§5.2; 36 rows). At
2L = 1.098 the next narrowest interval after ζ's is (R, 4, 0), width 0.073, carrying no object; every frame with an object has width ≥ 0.4171
(the degree-1 characters: (R1, 3, 0) = [−1.0704, −0.6532] with L(s, χ₋₃) at c(2) = −log 2, 0.040 below its top). Five pole-free frames are
EMPTY (CERTIFIED by witness pairs at L = 0.36 and 0.549): (R, 1, 0), (R, 2, 0), (R, 3, 0), (R1, 1, 0), (C, 5, 0) — pole-free Γ_R(s) data with
q ≤ 3 is positive at 2L = 0.72 for no c(2) at all (bb re-evaluated the (R, 1, 0) pair, 12 digits). None of these carries an object, so no
barrier is lost, but any class whose P allows "entire, Γ_R(s), q ≤ 3" has empty window image there. And the **conductor lemma** (X1a §2(b),
PROVED, bb-checked): B_{Γ,q,r} = B_{Γ,1,r} + (log q)‖g‖² exactly, so I_L(q) is nested increasing in q with c_hi(q) − c_hi(q') ≥ log(q/q')/√2;
hence "the range S of c(2) is admissible for all q ≥ q₀" is ONE statement at q₀, one argument covers infinitely many conductors (item
0(ii) is satisfiable this way), and the worst conductor of any class is its smallest. The thresholds at T1's upper end (X1a §4.3,
COMPUTED): the full degree-1 Ramanujan range [−log 2, log 2] is admissible for even characters from q > 8.75 (q = 9 first; q = 5 and 8 are
NOT covered: (R, 5, 0, +log 2) and (R, 8, 0, +log 2) are CERTIFIED negative), for odd characters from q > 5.15 (q = 7 first; (R1, 3, 0, +log 2)
CERTIFIED negative), for degree-2 Γ_C data with a pole from q > 5.69. So "degree 1 + Ramanujan + Γ-FE" is not a positive class at T1's end
below those conductors; the actual characters survive only because χ(2) has the sign it has — object-specific data, not a shared property.

What X1a cannot certify, and says so (§5.4, §6): any *lower* bound on c_hi or upper bound on c_lo for the full class, i.e. any positivity
theorem. It certifies class-restricted positive definiteness on the degree-< 64 Legendre class (ball Cholesky, every pivot positive) for ζ
at L = 0.5 and 0.549, for ζ's frame with c(2) = log 2 − 2e−5, and for L(χ₋₃), L(χ₅), DH, Gdiv at 0.549, with the negative controls failing in
the right block; bb did not re-run the ball Cholesky and notes the labelling is correct everywhere ("CERTIFIED but NOT a theorem").

### 2.4 The two-prime needle (X1a §4, §5.5; bb did NOT verify these rows)

In T1b the prime side is c(2)A₂ + c(3)A₃ and the admissible set is a convex region R_L in the (c(2), c(3)) plane. In ζ's frame it is a
needle through (log 2, log 3): with c(3) = log 3 fixed, c(2) ∈ log 2 + [−5.57e−8, +1.00e−9] at L = 0.65 and log 2 + [−1.82e−9, +2.36e−11] at
L = 0.69 (2L = 1.38); with c(2) = log 2 fixed, c(3) ∈ log 3 + [−3.39e−5, +4.50e−6] at 0.65 and log 3 + [−6.06e−7, +5.37e−8] at 0.69. X1a labels
these CERTIFIED outer bounds from explicit N = 96 witnesses; **bb lists "the two-prime needle and slack certificates (§4.1, §5.5)" under
"Not verified by bb"**, and so does this memo. X5 (RECORDED; bb checked one of its 226 certificates, not these) reproduces the L = 0.60 slacks to three digits with its own arb/mpmath pencil
and certifies them again with W1's engine (X5 §2, "the two-half-space model"), which is a same-programme cross-check, not a review. The
small-conductor characters are nearly pinned there too: L(s, χ₋₃) at 2L = 1.38 has 7.7e−4 of room above its c(2) (COMPUTED). Integrality of
a(2), a(3) makes ζ's-frame image ζ's point at T1b as at T1; multiplicativity still has nothing to act on (n = 4 enters at log 4).

### 2.5 The lattice (X1b 04279fc6, RECORDED; REVIEW_X1b 7355e505)

bb read X1b (eaabf6f3) to EOF, checked F_z's membership by hand, checked Soundararajan against X1b's text copy, re-evaluated four of
X1b's 67 certificate witnesses with independent code (agreement to 10 digits), raised two binding items (X1b-B1: §5.1's table misreported
the logged Λ(2^k) values; X1b-B2: exclude z = −3, state that F_z fails the growth clause necessarily, prove the upper side of
"inf = log 2/2") and proposed erratum Ec2. Revision 3 (04279fc6) applies all of them and bb records it, with one residual slip that does
not block (the z = 10 zero rows should read Re s = −2.292 and 3.292, not −2.31 and 3.31). Neither binding item changed a barrier (bb:
"Unaffected: membership (N fails at k = 2 in every row) and the certificates (only c(2) enters below log 3)").

**Definitions (X1b §1, fixed for the lattice).** P* = {E, N, I, U, Γ, S, R}: E = Euler product over the actual primes (c(λ) = 0 unless λ =
k log p); N = Λ_F ≥ 0 on all n; I = integral normalised coefficients; U = a(1) = 1 (E ⇒ U, Lemma L1); Γ = a Selberg-type Γ-FE with its
(Γ-shape, q) — Re μ_j ≥ 0, finite order (CORE 263fc7da :13 "a Γ-type functional equation", :18 "read as Selberg-type (Re μ_j ≥ 0, finite
order)") — with the singularities left to S; S = a simple pole at 1 and no other singularity (which implies S♯'s "(s − 1)^m F entire", all
that Hamburger and Soundararajan use); R = Ramanujan. (X1b §1's wording of Γ adds "(s − 1)^m F entire of finite order" to the FE clause,
diverging from X1b's own membership table and from the in-force table (PLAN :160: Gdiv "Γ_R, q = 9" ✓, "pole data ✗ (pole rows)"); this
memo follows the table and the in-force text, as bb's X4-B2 directs. Under X1b's wording Gdiv and family (b) would fail Γ, {S, R} would
have no fake on record, and {S} and {I, S} would collapse in degree 1 by Soundararajan — 8 undetermined nodes instead of 9. No erratum is
needed: KT-CX1 v2 already reads Γ as CORE does.) **"Ramanujan" is fixed by erratum
Ec2** (PLAN.md e45cf3fa Addendum 4, :289–296; proposed by bb in REVIEW_X1b, put to the user verbatim, approved 2026-10-18 "Apply Ec2",
RECORDED by bb in REVIEW_KTCX1.md), quoted:

> In KT-CX1 v2 Addendum 1 §A, 'Ramanujan' means a(n) ≪ n^ε (CORE :13–18); the Euler-product growth clause is not a lattice property (it
> follows from Λ ≥ 0 + Ramanujan inside P*; a degree-1 class that adds it collapses to ζ by Soundararajan). Accordingly H's broken axiom is
> Λ ≥ 0 (c(3) = −log 3), not Ramanujan, and TW's pole-data cell is ✗ (poles at ρ_ζ + ρ₀ − 1), not 'ζ's, by that choice'.

This is CORE's reading (CORE.md 263fc7da :16–18, quoted: "P* ⊆ S: the subclass of the Selberg class with a simple pole and non-negative
integer local data ... the growth axiom follows from non-negativity + Ramanujan"): R is Selberg's axiom (i), and the Euler-product growth
clause G_ϑ (axiom (v): Λ_F(p^k)/log p ≪ p^{kϑ}, ϑ < 1/2; for Euler products, all inverse local roots |α| ≤ 1) is derived inside P*
(E + N + R ⇒ G_ϑ, X1b Lemma L6, bb-checked) and is tracked in X1b's tables as information, not as a node property. A class that adds G_ϑ
explicitly is not a lattice node; in degree 1 it collapses to ζ with Λ ≥ 0 unused (Soundararajan). The earlier "both readings" hedge of
this memo's first versions is withdrawn.

**The membership table, completed (X1b §2).** Every "—" of the in-force table is filled, PROVED or ARB-checked. Cells that change against
the in-force text: TW is Ramanujan ✓ (a(n) ≤ d₃(n), PROVED) and its pole data is ✗ (a pole at s* = ρ₁ + ρ₀ − 1 = 0.35 + 28.27i, ARB: not
re-run by bb), with Λ first negative at n = 4, not 23; H is Ramanujan ✓ under CORE's reading (a(3^k) bounded) and breaks N (c(3) = −log 3) and
G_ϑ (ϑ = 0.875); EPQ2, EP5, DH are Ramanujan ✓ and N ✗ with named witnesses (EPQ2 at λ = log(9/4); EP5 at n = 36; DH at n = 3); Gdiv is R ✗
with the reason (a(3^k) ≍ 3^k) and G_ϑ ✗; DH's κ is irrational (PROVED; bb checked the algebra).

**The new fakes (X1b §5), with the fact bb flagged.** The family that breaks the 0.535 record, and the one the lead asked this memo to
present carefully, is

    F_z = ζ(s)·(1 + z·2^{−s} + 2·4^{−s}),   z ∈ ℤ,   frame (Γ_R(s), q = 4, r = 1).

Membership (PROVED by X1b, bb-checked by hand): Γ ✓ (D(s) = 4^{1/2−s}D(1 − s), so F_z ∈ S♯₁(4)); E ✓ (D is a function of 2^{−s}: one bad local
factor at 2); I ✓ (a(n) = 1 + z[2 | n] + 2[4 | n] ∈ ℤ, periodic mod 4); U ✓; S ✓ for z ≠ −3 (residue (3 + z)/2; **at z = −3 the pole cancels**,
F₋₃ is entire and S fails — excluded in X1b's revision 3, bb's X1b-B2(i)); R ✓ (a(n) ≤ 3 + |z|, bounded). N ✗: Λ(4)/log 2 = 5 − z² < 0 for
|z| ≥ 3 (bb). The growth clause G_ϑ fails for |z| ≥ 3, **and necessarily so**: the inverse roots at 2 satisfy αβ = 2, α + β = −z, so |α_max| ≥ 2
and ϑ ≥ 1 (bb's X1b-B2(ii); "if F_z satisfied Selberg's Axiom 4, Soundararajan's theorem would make it ζ"). Under Ec2 the growth clause is
not a lattice property, so **F_z fails exactly one lattice property, Λ ≥ 0** (X1b revision 3 §0 item 2, bb RECORDED); a class that adds G_ϑ
explicitly is not a lattice node, excludes F_z, and in degree 1 collapses to ζ. The crossings (X1b CERTIFIED; the mechanism is the
wrong-size c(2) = (1 + z) log 2 at a flat minimiser): z = 3: L* ≤ 0.469375; z = 4: 0.393125; z = 6: 0.360469; z = 10: 0.348594; z = 20:
0.346875; z = 50 and 200: **0.3467188**, against log 2/2 = 0.3465736; bb re-evaluated F₃ (−2.434312578e−4) and F₂₀₀ (−64.45090116) to 10
digits. The family's infimum of L* is exactly log 2/2, not attained (PROVED both sides in revision 3, X1b L3: ≥ because for 2L ≤ log 2 the
form is ζ's plus log 4·‖g‖² ≥ Q^ζ > 0 by KWin, bb-checked; ≤ because for fixed L > log 2/2 and g ≥ 0 on [−L, L], f(log 2) > 0 and the n = 2
term −2(1 + z) log 2·e^{−log 2/2} f(log 2) → −∞ as z → ∞; the certified sequence alone gives only ≤ log 2/2 + 1.45e−4). The corrected
§5.1 rows (X1b-B1; logs and bb's Newton-identity recomputation agree): Λ(2^k)/log 2 for z = 3 is 4, −4, 10, −16, 34, −64; for z = 4 it is
5, −11, 41, −135, 465, −1583; the z = 6 zero rows are at Re s = −1.50, 2.50 (and, bb's residual slip, the z = 10 rows at −2.292, 3.292).
Nothing downstream depends on those entries.

The other new barriers (X1b §5.2–5.5, CERTIFIED by X1b; bb re-evaluated F₂ and the S♯₁(13) member): **F₂ = ζ(s)(1 + 2^{−s})** in ζ's frame
(E ✓ N ✓ I ✓ U ✓ S ✓ R ✓ G_ϑ ✓; Γ ✗ by Lemma L7, bb-checked: a zero row on Re s = 0 with none on Re s = 1 cannot be matched by Γ-poles) crosses
at **0.363125** (−6.626897e−6; bb: −6.626897346e−6) — dropping only the FE, in ζ's frame, bars at 2L = 0.72625. The full-divisor family
ζ(s)P(2^{−s})/((1 − 2^{−s})(1 − 2^{1−s})) with P = 1 + 2T + 4T² + 4T³ + 4T⁴ (q = 4; N ✓, S ✗ pole rows, R ✗) crosses at **0.352344**; under the
zeros-only convention its zeros are all on the line and it is not a fake, so the {S, R} node's barrier is then 1.129493 via Gdiv (E ✓, N ✓ by
Lemma G0, I ✓, U ✓, Γ ✓; S ✗, R ✗), whose zeros-only form is H's form, W1 CERTIFIED (X1b §5.2's caveat); H itself fails N under Ec2
(c(3) = −log 3) and is not a member of C_{S,R}. Epstein
mixing (Γ_C, q = 20, degree 2; E ✗ N ✗, I ✓ for the listed c): c = −2 at 0.578438 with c(2) = −3 log 2 (an odd minimiser — the one-prime
function is two-sided, X1b's gift to X1a), c = −1/2 at 0.596875, c = −99/100 at 0.3467188 (EPQ2's a(1) → 0 mechanism). The KP S♯₁ real
self-dual entire spaces (Γ_R(s + 1), r = 0; E ✗ N ✗ I ✗ S ✗): q = 5 is rigid (DH alone, 1.75); q = 7 (1, −2) at 0.380156; q = 11 (1, −2) at
0.571875 with c(2) = −4.01 log 2, (1, 0, −1) at 0.557344; q = 13 (1, 0, −1) at **0.352656** (bb: −0.01658900419). These entire objects bar no
node that F_z does not already bar.

**Collapse theorems, as read (X1b §3).** Soundararajan 2003 (arXiv math/0306300), READ in full by X1b and checked by bb against the text
copy: in degree 1, axioms 1–3 (a(1) = 1, a(n) ≪ n^ε; (s − 1)^m F entire; Γ-FE) give a(n)n^{−iA} periodic mod q, and with axiom 4 (Euler
product with b(n) ≪ n^ϑ, ϑ < 1/2) F = L(s + iA, χ′); a pole forces F = ζ. **Neither Λ ≥ 0 nor integrality is used.** Hamburger (Perelli 2016
Thm 2.1 and its S♯ form, READ by X1b; not by bb): (Γ_R(s), q = 1) with (s − 1)^m F entire ⇒ cζ. KP's S♯₁ structure (finite-dimensional
spaces of DH-type combinations per conductor): CITED-SECOND via Zaghloul 2019, used descriptively. KP's degree-1 classification without
a(n) ≪ n^ε: CITED-SECOND via Soundararajan's remark, **not counted** as a collapse. Degree 2: nothing is counted as collapsed (KP 2022 not
read).

**The lattice table (X1b §6, revision 3; outcome codes of §D; RECORDED).** Nodes are P* minus one or two properties (U only with E, by L1).

| node (dropped) | degree 1 | degree 2 | B(P) ≤ (X1b CERTIFIED) | by |
|---|---|---|---|---|
| ∅ (P*) | (1) {ζ}: Soundararajan READ, G_ϑ from L6 | (3) quadratic ζ_K (CORE); others unknown | — | — |
| {N} | (2) (adding the growth clause would collapse it, but that is not a lattice node: Ec2) | (2) | **0.3467188** | F₂₀₀, F₅₀; also H 1.129493, Epstein −99/100 |
| {I} | (1) {ζ}: Soundararajan (I unused) | (3)/(4) | — | — |
| {Γ} | (2) | (2) | **0.363125** (ζ's frame) | F₂ |
| {S} | **(4)** | (4) | — | no fake (L2(c): pole rows cost R) |
| {R} | (1) CITED-SECOND only → **(4)** | (4) | — | no fake (L2: N ∧ S ⇒ Z = 1) |
| {E} | **(4)** | (4) | — | no fake with N kept |
| {E, U} | (4) with N kept | (4) | — | EPQ2 fails N too |
| {E, N} | (2) | (2) | 0.3467188 | F_z; Epstein |
| {E, I}, {E, S}, {E, R}, {I, S}, {I, R} | **(4)** | (4) | — | no fake on record |
| {N, I}, {N, Γ}, {N, S}, {N, R} | (2) | (2) | 0.3467188 | F_z |
| {I, Γ}, {Γ, S}, {Γ, R} | (2) | (2) | 0.363125 | F₂ (and ζ exp(c·2^{−s}) → log 2/2 for {I, Γ}) |
| {E, Γ} (omitted from X1b's table; bb's wording note) | (2) | (2) | 0.363125 | F₂ and F₀ keep E, so they bar it |
| {S, R} | (2) | (2) | **0.352344** full-divisor / **1.129493** zeros-only | P = [1, 2, 4, 4, 4] at q = 4 / Gdiv (zeros-only form = H's form) |

**Summary by property (X1b §6, revision 3).** (a) Every node dropping N is barred at 0.3467188 (2L = 0.69344); a class that adds the growth
clause explicitly is not a lattice node and collapses in degree 1 (Ec2's own remark). (b) Every node dropping Γ is barred at 0.363125
(2L = 0.72625) in ζ's frame. (c) {S, R} is barred at 0.3523 (full-divisor) or 1.1295 (zeros-only): the one node whose barrier depends on the
Weil-form convention. (d) The eleven nodes that keep N, Γ and at least one of S, R — P*, {E}, {I}, {S}, {R}, {E, U}, {E, I}, {E, S}, {E, R},
{I, S}, {I, R} — have **no fake on record**; of them P* and {I} collapse to ζ in degree 1 by a theorem read, {R} by one cited second-hand,
and the other eight are undetermined in degree 1; in degree 2 they are open (ζ_K-type, D(3)) or undetermined. (e) **Among the degree-1
nodes keeping E, Γ, S and R — P*, {I}, {N}, {N, I} — integrality is never load-bearing, and Λ ≥ 0 acts only through the growth clause it
implies** (a degree-1 class that adds that clause collapses with Λ ≥ 0 unused): over those nodes a degree-1 class theorem either is about
ζ alone or reaches at most 2L = 0.69344. (bb's X4-B3: the statement does not extend to the whole degree-1 lattice — nodes dropping Γ are
barred only at 2L = 0.72625, {S, R} at 0.70469 or 2.259, and nine nodes are open.)

### 2.6 The barrier map at the targets

Put together, and in the three outcomes of §D plus the fourth X1b had to add:

- **Collapsed (1), degree 1:** P*, {I} (Soundararajan READ by X1b, bb-checked; under Ec2 this is unconditional, bb's record note). A
  class that adds the growth clause explicitly also collapses, but is not a lattice node. Hamburger (via Perelli, READ by X1b only)
  collapses every (Γ_R(s), q = 1) node with (s − 1)^m F entire to cζ, which is the object-level form of X1a's window-level pinning in ζ's
  frame.
- **Barred (2), far below the targets:** every node dropping N, at B ≤ 0.3467188 (2L = 0.69344); every node dropping Γ, at B ≤ 0.363125
  (2L = 0.72625, ζ's frame); {S, R}, at 0.352344 (full-divisor; 2L = 0.7047). Under the zeros-only convention {S, R} is barred only at
  1.129493 (2L = 2.259, above T1b). Classes dropping E, N and U together are barred by EPQ2 at 0.413867 (and earlier, at 0.3467, by F_z
  and the Epstein member c = −99/100); classes dropping Γ, N, I and S together, in ζ's frame, by TW at 0.358008 (X1b's corrected cells:
  TW fails N at n = 4, I, Γ and S). **No fake crosses inside T1 for a one-prime reason** (X1a §3.3, RECORDED): Gdiv, H, DH, EP5 are positive throughout T1, TW
  and EPQ2 cross before it. The barriers in or past the targets — Gdiv 0.553, Epstein 0.578/0.597, S♯₁(11) 0.557/0.572, H 1.129, EP5
  1.494, DH 1.75 — all belong to nodes already barred below 2L = 0.73 by F_z or F₂, with the one convention-dependent exception {S, R}.
- **Open, fake-free (3), degree 2:** P*, {I} and the N-Γ-keeping nodes as far as the quadratic ζ_K go; their T1 class theorem is a
  window-GRH statement over genuine L-functions (X3 §2(c): the integral Ramanujan range at 2 is {0, log 2, 2 log 2}, inert/ramified/split,
  each realised by a Dedekind zeta), Siegel-routed by item 8. In degree 1 the character frames at q ≥ 9 (even) / 7 (odd) are in the same
  position (X1a §4.3).
- **Undetermined (4):** {E}, {S}, {R} (degree 1; {R}'s collapse CITED-SECOND only), {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R}, and all of
  them in degree 2. X1b's one-bad-local-factor lemma L2 shows these nodes get nothing from ζ·Z(p^{−s}) (N ∧ S ⇒ Z = 1; S ∧ R ⇒ Z a
  polynomial, which then fails N), so a fake would need Λ ≥ 0 on all n without an Euler product; or Λ ≥ 0 with two poles or none; or, for
  {R} and {I, R}, an Euler product with Λ ≥ 0, a Γ-FE and a simple pole whose coefficients are not ≪ n^ε — which by L2 has more than one
  bad local factor — "not found and not excluded" (X1b §8).

So the answer to PLAN §2's question "is B(P) ≤ 0.535 for every non-collapsing P?" is: **yes for every node with a fake on record** (all
such barriers are ≤ 0.3631, except {S, R} zeros-only), **unknown for nine nodes**, and in degree 2 the question is the GRH-type one. The
clean dichotomy PLAN §2 hoped for ("either every non-collapsing P is barred, or some P has room for a class theorem") did not resolve: the
nodes with room are exactly the ones nobody has either collapsed or populated.

**Two additions from X2 (scoring.md 73bd2984, RECORDED; REVIEW_X2.md 36fe23d0).** First, a second witness for node {Γ}: F₀ := ζ(s)(1 − 2^{−s}) = Σ_{n odd} n^{−s},
ζ with its Euler factor at 2 removed. Membership (PROVED by X2): E ✓ (Euler product over the odd primes), N ✓, I ✓, U ✓, S ✓ (simple pole,
residue 1/2), |a(n)| ≤ 1 ✓ (so R in every reading), Γ ✗ (a zero row on Re s = 0 and none on Re s = 1: X1b's L7 argument verbatim). In ζ's
frame (item 0(iii)) its window data for 2L < log 3 is (Γ_R, 1, 1, c(2) = 0), so Q^{F₀} = arch + pole = A_L exactly, and A_L is CERTIFIED
negative at L = 0.377 (W3 C1; bb re-ran that certificate in WW-1: −0.0146). Hence L*_{F₀} ≤ 0.377 with no new arb run; X2's contribution
is the one-line identification. Under Ec2, X1b's F₂ = ζ(s)(1 + 2^{−s}) (RECORDED; a(n) ∈ {1, 2} is Ramanujan) is the FIRST fake that fails
only Γ, barring node {Γ} at 0.363125 through the UPPER end of X1a's interval (c(2) = 2 log 2 > c_hi); F₀ is the SECOND, the complementary
witness: it bars the same node through the LOWER end (c(2) = 0 < c_lo, Addendum 3's Ec1 side), it is indefinite at every L ≥ 0.377 by
Theorem W3.1(b) rather than at a located crossing, and it keeps the degree-1 size bound |a(n)| ≤ 1 that TW and F₂ break (not a lattice
property under Ec2). It does not lower the node's barrier (0.363125 < 0.377). On both F₀ and F₂ a candidate's first false premise is the
FE, CORE's calibration label for the FE-less fakes; TW is rejected first at N (n = 4), I and S. Both barriers are in ζ's frame and
frame-dependent (COMPUTED, X2 check 3): in a conductor-4 frame F₀'s comb is admissible through T1 (I_L(Γ_R, 4, 1) = [−1.40, 2.67] at
L = 0.549 contains 0), so item 0(iii)'s "P specifies the Weil form" is load-bearing for every FE-less barrier.

Second, where the degree bound on Λ_F(2) comes from under Ec2, and what follows for the targets (X2 revision 3, §1.3 and §6.5; its earlier
item 8, which asked X4 to split R into two properties, is WITHDRAWN there in favour of this reading, and this memo's earlier passages on it
are removed). The lattice property R = a(n) ≪ n^ε bounds nothing at a single prime: X1b's F_z has bounded coefficients and a(2) = z + 1. The
degree bound |Λ_F(2)| ≤ d log 2 (X3's lemma) needs the local-root bound |α_j| ≤ 1, and X2 derives that bound inside every node keeping E, N
and R: X1b's L6 (PROVED, RECORDED) gives Λ_F(p^k)/log p ≤ k·a(p^k) ≪ p^{kε}, and a root of modulus r > 1 would make the dominant power sums
not o(r^k) along all k (finitely many roots of maximal modulus; a non-zero almost-periodic sequence), so max |α_j| ≤ 1 (PROVED-sketch, X2;
bb: "right at sketch level", REVIEW_X2). Hence X2's Lemma M (PROVED there given the bound; bb checked it case by case): in degree ≤ 2 with E, N, I (and R), the image at p = 2 is {(0, 2 log 2),
(0, 0), (log 2, log 2), (2 log 2, 2 log 2)} — inert, a degenerate point no known member realises, ramified, split — so multiplicativity's
whole effect on such a class is to cut nine a-priori integral points (Λ(2), Λ(4)) to four, and X1a's T1 reduction extends to T1b and T2: a
class theorem there is a finite set of frame-positivity statements (banking in ζ's frame; window-GRH over the quadratic fields; nesting
in q from a threshold conductor). The bound is unavailable once N is dropped or E is absent: the nodes dropping N are barred at B ≤
log 2/2 + 1.45e−4 by F_z, one property away from P*; and in E-less nodes — X2's A1 is node {E} itself, its first version's |a(n)| ≤ 1
dropped — the property image at 2 is all of ℤ_{≥0}·log 2, with no known member but ζ (Dirichlet L fail N; Hamburger pins ζ's Γ-datum):
undetermined, as X1b has it. So X1b §6(e)'s dichotomy — over the degree-1 nodes keeping E, Γ, S and R, a class theorem is about ζ alone or
reaches at most 2L = 0.69344 — holds in that scope (bb's X4-B3; it does not extend to the Γ-dropping, {S, R} or undetermined nodes).
Separately, bb concurs that no further erratum to KT-CX1 is needed (REVIEW_X2.md: §B's "the degree bound on Λ_F(p) can be used from
2L = log 2", the T1b sentence and item 0(ii)'s finite image hold as written wherever E and N are kept, which is the case they are about;
where N or E is dropped no lattice property bounds c(2), and that is exactly where F_z bars; that ruling covers the KT-CX1 erratum only). A
third observation of X2's matters for how item 5's "run on the nearest larger classes" reads at the targets, stated here in the form bb's
binding item X2-B1 requires (applied in X2's recorded revision 73bd2984): F_z's only lattice defect is N at n = 4, which lies outside T1's and
T1b's windows, and its indefiniteness there is driven by the SIZE of c(2) = (1 + z) log 2; so **a candidate that uses only in-window
properties fails on F_z at no step** (KT-CX1 v2 item 3's CXK4 clause: a property that cannot act at L₁ counts as unused), **while a
candidate that uses the derived local-root bound rejects F_z at the step that uses N on all prime powers — F_z's own defect — and rejects
TW at N rather than at TW's CORE label "FE + continuation"**, which is the calibration mismatch bb names. The same dichotomy holds for TW
(2.68 log 2) and the Epstein members with c → −1. N acts in-window against F_z only from T2 (2L ≥ log 4). At T1b the in-window single-drop
N witness is H (c(3) = −log 3, L* = 1.129493; H's label of record is Ec2's "Λ ≥ 0", PLAN :294 — CORE's closure rule does not list H), on
which the step "Λ_F(3) ≥ 0" is false although H's form is still positive throughout T1b — it witnesses the use of N, not a failure in reach;
and Gdiv (c(3) = 3 log 3, 0.553125) is rejected in the window at S, through its frame (Γ_R, 9, 0) — its pole data enters the form there —
while R acts against it only through the derived bound c(3) ≤ log 3, which uses R and N on all powers of 3 (X2-B1's pattern again; bb's
X4-B6: R = a(n) ≪ n^ε acts on nothing at a single prime). For F₀ and F₂ the label "FE" is by analogy with CORE's "no FE" entries
(BDR-deletion, PT2). X2's
degree-2 thresholds at 2L = 1.38 (COMPUTED, N = 96, uncertified): all nine two-prime points admissible from q > 8.48 (Γ_C, imaginary) and
q > 16.37 (Γ_R(s)², real); below that, ℚ(√−3), ℚ(i), ℚ(√−7), ℚ(√−8) and ℚ(√5), ℚ(√8), ℚ(√12), ℚ(√13) are positive at their own
(χ_D(2), χ_D(3)) point only — the degree-2 copy of X1a's degree-1 finding below q = 9 / 7.

---

## 3. The precision ledger (X3 RECORDED 69be69f9; REVIEW_X3 2de8754c)

The lattice says which classes a property-structural argument may range over; the ledger says what any argument, structural or not,
must achieve numerically, and it turns out that the two questions have the same answer at the window.

**What must be controlled.** Q_L = A_L − PR_L with A_L = K + POLE the archimedean-plus-pole part and PR_L(g) = Σ_{n < e^{2L}} 2Λ(n)n^{−1/2}
f_e(log n) the prime side; for 2L ≤ 2 the prime side is a function of six numbers (Λ(2), Λ(3), Λ(4), Λ(5), Λ(6), Λ(7)), five of them known
exactly and one zero. There is no asymptotic regime: a "PNT error term" on [1, 7.39] is a pointwise statement about an explicitly known
step function. The binding precision is ζ's certified margin, W1 §10's upper bounds U_L on λ_min(L), re-derived by X3 with the same engine
and extended to two T1-interior points; bb re-evaluated the L = 0.5, 0.54, 0.549, 0.4, 0.6 witnesses with independent code to 12 digits.
Against it, W3's radical envelope 16π⁴e^{9L}e^{−2πe^{2L}} (PROVED modulo admissibility, COMPUTED at grid points) is the right *shape* and the
wrong *size* for scoring (X3 Table 1):

| L | 2L | target | U_L (CERTIFIED) | envelope (COMPUTED) | envelope / U_L | a_A(L) = λ_min(K + POLE) (COMPUTED) |
|---|---|---|---|---|---|---|
| 0.500 | 1.000 | KWin2 edge | 9.342276e−7 | 5.36e−3 | 5.7e3 | −0.322 |
| 0.540 | 1.080 | T1 | 1.064607e−7 | 1.85e−3 | 1.7e4 | −0.410 |
| 0.549 | 1.098 | T1 (top) | 5.625608e−8 | 1.44e−3 | 2.6e4 | −0.430 |
| 0.600 | 1.200 | T1b | 1.607803e−9 | 3.01e−4 | 1.9e5 | −0.536 |
| 0.700 | 1.400 | T2 | 4.184404e−13 | 7.30e−6 | 1.7e7 | −0.734 |
| 0.750 | 1.500 | T2 | 3.673624e−15 | 7.85e−7 | 2.1e8 | −0.830 |
| 0.900 | 1.800 | T2 | 4.232210e−23 | 1.59e−10 | 3.8e12 | −1.121 |
| 1.000 | 2.000 | T2 | 6.282776e−30 | 8.68e−14 | 1.4e16 | −1.324 |

(W1's binding §10 column is slightly smaller than this run's for L ≤ 0.675 — 9.334165e−7 against 9.342276e−7 at L = 0.5 — so every ratio
is conservative by at most 1–3 %; bb recomputed the envelope at 0.5, 0.54, 0.549, 1.0.) So "beating the radical bound" is necessary and
very far from sufficient: at 2L = 2 an inequality with error 1e−20 would beat the envelope by six orders and miss the margin by ten. The
lead's phrase is read throughout as "error below U_L", which is what KT-CX1 v2 item 6 asks.

**Two-sidedness, located.** For L ≥ 0.3716 (CERTIFIED ≤ 0.377, W3 C1, bb re-ran that one in WW-1) A_L has a negative eigenvector v_A, and
POS(L) needs PR_L(v_A) ≤ A_L(v_A) < 0: a LOWER bound on Λ at some atom. In the minimiser's direction g* it needs an UPPER bound on PR_L(g*)
to precision λ_min. At T1 the only atom is 2, so the lower side is a lower bound on Λ(2) alone, and the comb Λ(2) = 0 supplies nothing: its
form is A_L itself (a_A = −0.410 at L = 0.54). This is X1a's c_lo > 0 and X5's odd ground state, seen a third way.

**Per-atom tolerances (X3 Table 2, CERTIFIED).** With g_L the gate-0 N = 96 minimiser made an exact dyadic polynomial, S_n :=
2n^{−1/2}f_e^{g_L}(log n)/‖g_L‖² is CERTIFIED positive at every atom and window ("every prime hurts"), the perturbed comb Λ + tδ_{log n} has
quotient Q/‖g‖² − tS_n EXACTLY (the form is linear in the weights), and tol_n := U_L/S_n is a CERTIFIED threshold: **for every t > tol_n the
comb Λ + tδ_{log n} has a negative Rayleigh quotient at L.** On Λ(2), relative: ≤ 6.3e−6 at L = 0.54, 7.1e−8 at 0.60, 1.3e−11 at 0.70,
1.0e−13 at 0.75, 4.2e−16 at 0.80, 9.3e−22 at 0.90, 1.2e−28 at 1.0. These are upper bounds on the true tolerance (bb's X3-B2: no lower bound is
certified, so "unconstrained at entry" is never claimed; X5 later finds, COMPUTED, that on the class the "+" tolerance is the exact
half-chord to 0.01–0.5 %). A newly entered atom is not pinned in the minimiser's direction (n = 3 at 0.55: 82× its weight; n = 4 at 0.70:
0.92×; Λ(6) at 0.90: 0.41 absolute) and becomes pinned within 0.05–0.1 in L.

**Lemma P (X3 §3.2, PROVED; bb checked it and its constant by hand).** Let 2 ≤ X ≤ 8 and |ψ(x) − x| ≤ B(x) on [1, X). Then ψ_t := ψ +
t·1_{[2,∞)}, the Chebyshev function of the comb Λ + tδ_{log 2}, satisfies |ψ_t(x) − x| ≤ B(x) on [1, X) for every 0 ≤ t ≤ 5 − log 60 =
0.90566. *Proof.* On [2, 8), x − ψ(x) increases between prime powers and equals 2 − log 2 = 1.3069, 3 − log 6 = 1.2082, 4 − log 12 = 1.5151,
5 − log 60 = 0.9057, 7 − log 420 = 0.9597 at the atoms (Λ(6) = 0, no jump at 6), so its minimum is 5 − log 60; for 0 ≤ t ≤ that, 0 ≤ x − ψ_t(x)
= x − ψ(x) − t ≤ B(x). e^{2.07} = 7.925 < 8. ∎ **Corollary (PROVED + CERTIFIED).** Every pointwise PNT bound valid for ζ on [1, e^{2L}),
2L ≤ 2.07 — Rosser–Schoenfeld, Büthe, Platt–Trudgian, Johnston–Yang, Fiori–Kadiri–Swidinsky, or the exact envelope |ψ − x| itself — has
premises satisfied by the comb Λ + 2^{−k}δ_{log 2} of X3's certificate (a), which is CERTIFIED indefinite at every window L ≥ 0.4 in the
table (quotients −8.1e−5 at 0.4, −7.9e−8 at 0.54, −4.2e−8 at 0.549, −3.5e−10 at 0.6, −2.4e−13 at 0.7, −8.5e−18 at 0.8, −1.1e−30 at 1.0; bb
re-evaluated five of the fourteen). So no pointwise PNT bound, with any constants, proves POS(L) at any window L ≥ 0.4 on its own; its
error in the minimiser direction is at least 0.9057·S₂(L). The published constants are listed for orientation only and none is
load-bearing: Büthe's |ψ(t) − t| ≤ 0.94√t holds for 11 < t ≤ 10^{19} (CITED-READ, abstract) and says nothing about any window with 2L ≤ log 11
= 2.398; Johnston–Yang's bound at x = 2 is 5.41 against the true 1.31 (CITED-READ abstract; COMPUTED values). Lemma P covers pointwise
bounds on ψ; smoothed explicit-formula bounds are a separate family with the same O(1) slack at p = 2 unless they use the zeros, which
KT-CX1 v2 item 2 forbids (not certified separately).

**Family by family (X3 Table 3).** "Error" is a lower bound on the family's one-direction slack: by how much an admissible comb can lower
the quotient in ζ's minimiser direction, or, for size/majorisation families, the deficit |a_A(L)| in A_L's bottom direction. A family can
prove POS(L) only if its error is below U_L (necessary, not sufficient).

| family | property it uses | error at L = 0.54 / ratio to U | 0.60 | 0.70 | 1.00 | label |
|---|---|---|---|---|---|---|
| explicit PNT, any pointwise B ≥ \|ψ − x\| | mean 1 of Λ + a pointwise error | 2.2e−2 / **2.1e5** | 3.0e−2 / 1.8e7 | 4.1e−2 / 9.9e10 | 6.6e−2 / **1.1e28** | Lemma P PROVED; cert (a) CERTIFIED |
| Brun–Titchmarsh (MV form), Selberg sieve | counts in intervals; upper only | admits Λ(2) = 2 log 2: 1.7e−2 / **1.6e5** | 2.3e−2 / 1.4e7 | 3.2e−2 / 7.5e10 | 5.1e−2 / **8.1e27** | cert (b) CERTIFIED; MV form CITED-SECOND (Wikipedia); weighted BT FROM MEMORY |
| large sieve / Montgomery–Vaughan mean value | L²-size of the prime symbol; spacing of log n | blind to sign: deficit \|a_A\| = 0.41 / **3.9e6** | 0.54 / 3.3e8 | 0.73 / 1.8e12 | 1.32 / **2.1e29** | W3.1(b) PROVED; a_A COMPUTED; MV constants FROM MEMORY (not needed) |
| Beurling–Selberg majorants | band-limited majorants | transfer tool: inherits one of the rows above, or uses the zeros (circular) | same | same | same | FROM MEMORY (Selberg; Vaaler 1985) |
| integrality + Λ ≥ 0 + prime-power support, no degree bound | Λ(p^k) ∈ ℤ_{≥0} log p | admits 2 log 2 at 2 (split prime, d = 2): as BT row; crosses at L = 0.363 (COMPUTED) | same | same | same | cert (b) CERTIFIED |
| integrality + Ramanujan + d = 1 (+ Λ ≥ 0), WITHOUT "unramified at 2" | Λ(2) ∈ {0, log 2}, Λ(3) ∈ {0, log 3}, Λ(4) = Λ(2), Λ(6) = 0 | upper side 0 (ζ's comb is the worst point in g*'s direction); LOWER side: the image point Λ(2) = 0 has deficit 0.41 / **3.9e6** | 0 / 0.54 | 0 / 0.73 | 0 / 1.32 | PROVED (X3-B1); the finite image has an indefinite point; CT_P FALSE at T1 |
| the same + unramified at 2 (conductor 1) | pins Λ(2) = log 2 exactly | 0 on both sides: ONE comb at T1 | 0 | 0 | 0 | exact data; banking (item 0(ii)); P* = {ζ} (KP, CITED-SECOND via CORE) |

Two remarks X3 makes and this memo repeats. The first three rows are O(1) errors against margins of 1e−7 to 1e−30: the ratios are not large
constants to be improved but the statement that these families do not see the window form's margin at all; their slack at p = 2 alone
(≥ 0.9 for PNT, ≥ log 2 for the sieve and integrality-without-degree rows) exceeds the needed tolerance by 1.6e5 (T1) to 1e28 (2L = 2). And
the last row is the only one below the margin on both sides, and it is below it *by being exact*: with "unramified at 2 (conductor 1)" the
image at T1 is one comb, certified as a window — banking — not a theorem about a class of continuous window data. Without that input the
finite image contains Λ(2) = 0 and the class theorem is false.

**What is genuinely exploitable (X3 §4): exact inputs only.** Three exact statements have error 0 < U_L: unramified at 2 / conductor 1
(closes the lower side at p = 2; with d = 1 + integrality + Λ ≥ 0 pins Λ(2) = log 2 — the banking input); Λ(4) = Λ(2) from 2L = log 4;
Λ(6) = 0 from log 6. The two relations buy dimension, not precision: at 2L = 2 the comb has six entries and four free (Λ(2), Λ(3), Λ(5),
Λ(7)), each still needing tol_n(L), and no inequality family supplies it. (X5 confirms from both sides: the identity direction Λ(4) = Λ(2)
has the e₂ chord times √2 to four digits at every window; Λ(6) = 0 is pinned to 1.2e−14 at 2L = 2.)

A parallel confirmation from another round (KF-1's K1, `kf1/K1/theory.md` 3173ddec, recorded per the lead; §0 item 0 read
here): in the Krein / Levinson flow coordinates the room (the Carathéodory–Fejér radius) is not small, but its relative sensitivity to the
data is ≲ ‖Σ‖/λ_min (PROVED there, attained within a factor 2–4, COMPUTED), so the tolerance of an interior atom in flow coordinates
reproduces the λ_min law — K1's exact class tolerances 1.40e−5, 1.64e−7, 3.46e−11 relative at L = 0.54, 0.60, 0.70 on the spline class
against X3's CERTIFIED 6.3e−6, 7.1e−8, 1.3e−11 on the Legendre class. K1's own verdict: "the flow does not change the precision
bookkeeping; it is S_K's tolerance law in new coordinates", with conditioning 1/λ_min. The precision wall is coordinate-free.

X3's own class-form statement of the obstruction (ledger.md §4, RECORDED, quoted): "no inequality on Λ whose premises are satisfied by
the comb Λ + 2^{−k}δ_{log 2} (k as in certificate (a)) proves POS(L) at the window L; every pointwise PNT bound valid for ζ on [1, e^{2L}) is
such an inequality (Lemma P); every sieve or size bound admitting Λ(2) = 2 log 2 (certificate (b)) is such an inequality." The witnesses are
CERTIFIED combs, not L-functions: **this bars inequalities, not objects**, and the scope sentence's caveat applies — an argument using
ζ's exact data is not barred, and by the last row of the table that is exactly the banking case.

---

## 4. The positive content: rigidity (X5 RECORDED b579e2c9; REVIEW_X5 248662d2; the lead's note b8a3b17a)

The ledger's "ζ's comb is pinned to 1e−7 … 1e−30" can be read as a defeat or as a structure. The lead's design note read it as a structure
("use this to our advantage", the user's words, as relayed), and X5 made it precise. bb checked Lemma A, Lemma B and the Theorem step by
step, re-evaluated one of the 226 certificates with independent code (L = 0.45, odd block, −e₂: 10 digits), raised one binding item (X5-B1,
below) and supplied the density proof; revision 1 (b579e2c9) applies them and is of record. No number changed between the versions.

**The body.** In W1's normalisation w_n = Λ(n)n^{−1/2}, atom_n(g) = 2f_g(log n), fix ζ's archimedean data and pole and let Q_L^w = arch +
pole − Σ_n w_n atom_n on the window class at L, S_L := {w : Q_L^w ⪰ 0}. Then (X5 §1, PROVED; elementary): S_L is a closed convex cylinder
over the coordinates {n : log n < 2L} (an intersection of half-spaces H_g, one per test function); the cylinders nest, S_{L'} ⊆ S_L for
L < L'; RH ⇔ w^ζ ∈ S_L for every L (Weil's criterion, CITED; KWin/KWin2 prove it for 2L ≤ 1); X1a's interval and needle are the coordinate
slices of S_L through w^ζ; λ_min(Q^w) is concave in w; and the chord of S_L through w^ζ in a direction d is [−1/|μ_min|, 1/μ_max] for the
pencil D v = μ Q^ζ v, with the extremal pencil vectors as explicit witnesses. Every class chord is an upper bound on the true chord and every
certified half-space from one explicit g is a true outer bound on S_L (PROVED). Nothing two-sided is certified: no comb other than ζ's is
shown to be IN S_L at any window.

**Its shape near ζ's comb (X5 §2; COMPUTED at N = 96/128/160, converged to 0.1–0.5 % for L ≤ 0.75 and 6–10 % at L = 1.0; 226 CERTIFIED outer
bounds, arb 2048 bits, W1's exact-witness engine).** Near w^ζ the body is, to the accuracy of the next spectral rung, the intersection of
two half-spaces, one per parity:

    S_L near w^ζ ≈ {⟨ν(L), δ⟩ ≤ λ_even,0(L)} ∩ {⟨a^odd(L), δ⟩ ≤ λ_odd,0(L)},   δ = w − w^ζ,

where ν(L) = atom(g_L)/‖g_L‖² at the even ground state (the minimiser) is positive in every coordinate (Table C: ν₂ = 0.0343 at L = 0.54,
0.1034 at 1.0; ν₃/ν₂ = 4e−3, ν₄/ν₂ = 4e−6 at L = 1) and a^odd(L), the atom values at the odd ground state, is negative in every coordinate
(Table D: a₂ = −0.368 at 0.54, −0.611 at 1.0). The first half-space is X3's and X1a's upper tolerance in every coordinate at once; the second
is X1a's c_lo side (Ec1) in every coordinate at once. Both normals are dominated by n = 2, so the body is a **thin slab transverse to the
Λ(2) direction**, and a needle in the (c₂, c₃) plane — X1a's picture, now with its mechanism. The chords in Λ(2) (X5 Table A, CERTIFIED outer
bounds, converted by √2): at L = 0.54, [−9.43e−5, +4.37e−6] (X1a's RECORDED interval at 0.535 is [−1.19e−4, +6.5e−6], and at 0.549
[−5.6e−5, +2.15e−6]; consistent by nesting); at L = 0.75, [−9.06e−12, +7.07e−14]; at L = 1.0, [−3.43e−26, +7.98e−29]. The asymmetry t₋/t₊
(9.7 at 0.45 rising to 452 at 1.0) is the parity gap λ_odd,0/λ_even,0 (149 to 2672) times ν₂/|a₂^odd|. The boundary is a hyperplane at the
scale of the "+" chord (second-order correction 2e−4 at 0.7 down to 7e−6 at 1.0 of the linear term). A newly entered atom has chords
O(0.1–1) in both directions, set by high eigenvectors, and is pinned to 1e−6 relative within 0.05 of L after entry (n = 4: 0.49 at 0.70,
3.5e−6 at 0.75). X5's "+" chords reproduce X3's certified tolerances to 0.5–7 % (the pencil vector is the optimum for its direction) and
X1a's L = 0.60 slacks to three digits.

**The rigidity theorem (X5 §3.4).** The lead's R1 asked whether ζ's comb is the unique point of ∩_L S_L among finite perturbations, and
sketched a proof needing the minimisers' autocorrelation at log n to have both signs along subsequences. X5 found that it does not
(ν_n(L) > 0 for every n and L computed, rising monotonically; liminf > 0 COMPUTED as a trend, with the CONJECTURED limit ν^Φ_n = 2f_Φ(log n)/
‖Φ‖² = 0.1511, 1.78e−3, 1.16e−5, … for n = 2, 3, 4, … from W3.2's radical kernel Φ, Φ̂ = Ξ), so Lemma A (first-order exclusion, PROVED, no RH:
if limsup_L W(g_L) ≤ 0 and liminf ⟨δ, atom(g_L)⟩ > 0 then w^ζ + δ ∉ S_L for large L) excludes only increases. The hypothesis is the limsup,
not "W(g_L) → 0": bb's X5-B1 — unconditionally W3.2 gives only λ_min(L) ≤ envelope → 0, i.e. limsup ≤ 0, since without RH λ_min may turn
negative (which only helps the exclusion); W(g_L) → 0 holds under RH. Lemma A needs only the limsup and Lemma B is unaffected (revision 1
states it so). The second sign lives elsewhere, and
X5's Lemma B uses it: for a real polynomial p let g_p := p(−i d/du)Φ, so ĝ_p = Ξ·p. Then (i) g_p is in the radical of the full Weil form W,
because every zero-side term carries the factor Ξ(γ − i(β − 1/2)) = ξ(ρ) = 0 wherever ρ lies — UNCONDITIONAL, modulo the admissibility of
g_p in the explicit formula, the step W3.2 also leaves routine; (ii) the truncations g_{p,L} have W(g_{p,L}) = W(h_{p,L}) → 0 doubly
exponentially by W3.2's estimate (PROVED-sketch, constant chase not done; COMPUTED for p = 1: 7.0e−4, 1.2e−7, 1.2e−14, 6.9e−27, 1.3e−47 at L
= 0.5, 0.75, 1, 1.25, 1.5); (iii) their atom values converge to (1/π)∫Ξ²p² cos(r log n) dr (PROVED); (iv) for δ ∈ c₀₀, δ ≠ 0, the almost-periodic
function D_δ(r) = Σ δ_n cos(r log n) has Bohr mean zero and is not ≤ 0 everywhere, so it is positive on some open interval J (PROVED), and
polynomials are dense in L²(Ξ² dr) — **PROVED in revision 1 by bb's three-line argument** (REVIEW_X5 :37–42): Ξ(r)² ≪ e^{−π|r|/2}|r|^{7/2}, so
∫e^{c|r|}Ξ² dr < ∞ for c < π/2; if h ∈ L²(Ξ² dr) is orthogonal to every polynomial, F(z) := ∫e^{izr}h(r)Ξ(r)² dr is analytic in |Im z| < c/2 by
Cauchy–Schwarz, its derivatives at 0 are i^k∫r^k hΞ² = 0, so F ≡ 0 and hΞ² = 0 a.e., h = 0; X5 adds that ∫_J Ξ²D_δ > 0 because Ξ has only
isolated zeros. So some p has ∫Ξ²p²D_δ > 0; for the coordinate and identity directions explicit p do it without the density step (p = 1
gives + at every n ≤ 9; p = r gives − at n = 2, p = r² at n = 3, r³ at 4 and 5, r⁴ at 6, r⁵ at 7 and 8, r⁶ at 9 — COMPUTED signs, 30-digit
quadrature, not enclosed, at the 1e−1 … 1e−4 level; bb: "enough for what it is used for"); (v) hence Q_L^{w^ζ+δ}(g_{p,L}) → −(1/π)∫Ξ²p²D_δ < 0
and w^ζ + δ ∉ S_L for all L ≥ L_δ.

> **Theorem (X5; PROVED-sketch modulo admissibility, UNCONDITIONAL; bb: "correct as stated").** (∩_L S_L) ∩ (w^ζ + c₀₀) ⊆ {w^ζ}, and
> equals {w^ζ} iff RH. Nothing in the proof assumes anything about the location of the zeros: the radical property of Ξ·p holds because ξ
> vanishes at every zero wherever it is.

**Exactly what is assumed (X5 revision 1 §3.4).** One routine input: admissibility of g_p and g_p ⋆ h̃ in the explicit formula (the step
W3.2 shares; not written out; g_p is smooth with super-exponential decay and f̂ = Ξ·p·ĥ decays in the strip, bb). For the tabulated
coordinate directions, the COMPUTED signs of eleven integrals, which the general Theorem does not use. Pólya's Φ > 0 is FROM MEMORY and
checked on a grid of 47 points; it enters the CONJECTURED limit, not the Theorem. The radical witnesses give the chords only as ≤
W(h_{p,L})/|atom_n(g_{p,L})|, larger than the computed class chords by W(h_L)/λ_min(L) = 7.5e2 (L = 0.5), 3.3e7 (0.75), 1.9e15 (1.0): the
theorem gives the qualitative two-sided statement with a doubly exponential rate; the computations give the sharp shape.

**Scope (X5 revision 1 §4(5); bb endorses it).** The argument uses only that the base form has a radical {ĝ = Ξ_F·p} and that a finite
perturbation's symbol D_δ has mean zero. So it holds verbatim for any object F with a functional equation (completed function Ξ_F entire
after the polar factor, with the usual decay): F's comb is rigid among finite perturbations in F's frame. **It is a property of finite
Dirichlet structure, not of ζ.**

**What it would and would not buy (the lead's R2; X5 §4).** Rigidity does not prove RH. It says the comb body's intersection meets every
finite-dimensional affine slice through w^ζ in at most the one point w^ζ, and RH is the statement that it meets it at all: **it turns RH
into an existence question** — is there a positive spectral measure with ζ's archimedean data and Fourier support on {±log n}? — and makes
the uniqueness half unconditional. It is a statement about FINITE perturbations only. Infinitely supported perturbations (every fake of W1
in ζ's frame; TW is such a perturbation and leaves S_L at 0.358) are not covered, and whether some infinite perturbation stays in every S_L
is the question whether a Weil-positive object with ζ's archimedean data other than ζ exists. Perturbations that are not combs at all (a
measure cos(r₀u) du, i.e. a point mass added to the zero measure) do stay positive and are exactly the one-signed case the mean-zero
argument excludes for finite δ: so rigidity among finite perturbations is a property of the finite Dirichlet structure, not of ζ. And it
bars no inequality by itself: like Lemma P it bars combs, not arguments, and the scope sentence applies (X5 §6.3). What it adds to the
obstruction is a reason: positivity is overdetermined — the archimedean data plus positivity on all windows pin the primes, through exactly
two directions per window, and nothing in the data suggests a mechanism that produces a point of the body without the zeros.

---

## 5. The theorem-shaped conclusion, in class form only

This section states what the round proved, with every load-bearing input's review status, and then what it did not. The scope sentence
(section 1) governs each statement and is not repeated inside them; it is repeated once more at the end.

### 5.1 Theorem T1 (the one-prime window). Inputs: X1a RECORDED, X3 RECORDED, W3 C1 (CERTIFIED, bb re-ran in WW-1), Hamburger via Perelli (READ by X1b, RECORDED; not read by bb; used only in clause (b))

Let C_P ∋ ζ be any class cut out by properties of the window data, and let 2L₁ ∈ T1 = (1.07, log 3). Then CT_P(L₁) is the conjunction, over
the frames (Γ, q, r) occurring in C_P, of "c_F(2) ∈ I_{L₁}(Γ, q, r) for every F ∈ C_P with that frame" (PROVED: the prime side is one term,
and the interval is the set of admissible c(2)). In ζ's frame (Γ_R(s), q = 1, r = 1):

(a) I_{L₁} ⊆ log 2 + [−1.19e−4, +6.5e−6] (CERTIFIED at L = 0.535; at 0.5493, log 2 + [−5.6e−5, +2.15e−6]; both ends at both windows
RE-CERTIFIED by bb in arb, RECERT_CX1 ae836a7c; bb had earlier re-evaluated the latter to 12
digits), and B − log 2·A₂ = Q^ζ identically; so the ζ-frame part of CT_P(L₁) says that C_P's c(2)-range lies inside I_{L₁}, an interval
of width ≤ 1.3e−4 about log 2, and since ζ ∈ C_P it implies POS_ζ(L₁) (log 2 ∈ I_{L₁}) and adds to it only a bound on the other members'
c(2) within that interval.

(b) If P includes any integrality of a(2), the ζ-frame window image of C_P is {ζ's point}, and that part of CT_P(L₁) is POS_ζ(L₁) itself:
**banking** (KT-CX1 v2 item 0(i); item 0(ii) by the user's ruling). At the object level there is no other object in that frame
(Hamburger, as read by X1b via Perelli; the 1921 primary not read, and bb has not read Perelli).

(c) If P admits c(2) = 0 in ζ's frame (the degree-1 Ramanujan class without "unramified at 2"), CT_P(L₁) is **FALSE** at every T1 window:
the window-data point (Γ_R, 1, 1, c(2) = 0) is CERTIFIED indefinite from L = 0.377 (W3 C1 + nesting; X1a's c_lo > 0 from 0.38). What
excludes it is the exact input "unramified at 2" (conductor 1), and with d = 1 + integrality + Λ ≥ 0 that input pins Λ(2) = log 2 (X3-B1).

(d) In every other frame the statement is a positivity theorem for B − cA₂ over ALL test functions at a threshold conductor (the
conductor lemma; thresholds q > 8.75 even / 5.15 odd / 5.69 for Γ_C with a pole, at T1's upper end, COMPUTED); none is proved; for degree-1
Dirichlet frames it is a window-GRH statement (outcome D(3), Siegel-routed by item 8), FALSE for the full Ramanujan range below those
conductors (CERTIFIED exclusions at q = 3, 5, 8), and **it says nothing about ζ**, whose frame has q = 1 and no room.

**In words:** at T1 there is no Type (A) class theorem containing ζ that is not banking plus a statement about other L-functions. This
is the one part of the obstruction that is complete at its window and rests on RECORDED inputs only (clause (b)'s object-level remark
aside). It bars arguments whose premises admit the window-data points (Γ_R, 1, 1, c) with c ∉ I_{L₁}; it does not bar an argument that uses
c(2) = log 2 exactly, which is the banking case.

### 5.2 Theorem P (the precision barrier). Inputs: X3 RECORDED; bb checked Lemma P by hand, re-evaluated five windows (COMPUTED, 12 digits), and re-certified (a)/(b) at L = 0.54 and 0.549 in arb (RECERT_CX1 ae836a7c)

For every window L ∈ {0.4, 0.5, 0.525, 0.54, 0.549, 0.55, 0.6, 0.65, 0.675, 0.7, 0.75, 0.8, 0.9, 1.0} (and, by nesting, every larger L): no
inequality on Λ whose premises are satisfied by the comb Λ + 2^{−k}δ_{log 2} (k = 4 at 0.4, 14 at 0.5, 17 at 0.54, 18 at 0.549, 24 at 0.6, …, as
in X3's certificate (a)) proves POS(L). Every pointwise bound |ψ(x) − x| ≤ B(x) valid for ζ on [1, e^{2L}), 2L ≤ 2.07, is such an inequality
(Lemma P, PROVED). Every sieve or size bound admitting the comb Λ(2) = 2 log 2 (certificate (b), CERTIFIED indefinite at every L ≥ 0.4) is
such an inequality. The gap between each such family's slack and ζ's certified margin is 1.6e5–3.9e6 at T1 and 8.1e27–2.1e29 at 2L = 2
(X3 Table 3). The only arithmetic inputs with error below the margin are exact (unramified at 2 / conductor 1; Λ(4) = Λ(2); Λ(6) = 0), and
the first pins the comb to ζ's at T1 (banking); the other two reduce the comb's dimension and not its precision. **Scope:** the witnesses
are combs; this bars inequalities, not objects, and not an argument that uses the comb itself.

**Addendum from X2 (RECORDED at 73bd2984; both negatives verified by bb against X5's recorded chords, REVIEW_X2), the first T2 window.** At 2L = 1.40, where the exact identity Λ(4) = Λ(2) first acts: (a) the two-prime
comb continued past log 4 with Λ(4) := 0 is indefinite (X5's CERTIFIED −e₄ chord at L = 0.70, T₋ = 0.24296 in w, i.e. Λ(4) may drop by at
most 0.486 < log 2; X2's COMPUTED instance −2.5e−10 on the odd block); (b) the comb (log 2 − 1.5e−9, log 3, log 2 − 1.5e−9), whose Λ(2) lies
inside X1a's CERTIFIED T1b needle at 2L = 1.38 and which satisfies Λ(4) = Λ(2) exactly, Λ ≥ 0 and prime-power support, is indefinite at
L = 0.70 (X5's CERTIFIED chord in the identity direction d₂₄: common shift at most 7.2075e−10 below; X2's COMPUTED instance −2.73e−10,
check 1(c′), the same value as with Λ(4) unshifted, check 1(c)); (c) the only universal upper bound on
the new atom, f(log 4) ≤ f(0), costs log 2·‖g‖² against a margin 4.2e−13. In class form (X2 §6.3): no inequality whose premises hold for
the comb in (b) — which also satisfies POS on all of T1b — proves POS at 2L = 1.40. Transport across log 4 therefore needs Λ(2) to
1e−9, which POS(T1b) does not contain and only ζ's exact value supplies: the comb itself, banking.

### 5.3 Theorem Λ (the lattice barrier). Inputs: X1b RECORDED 04279fc6 (bb-checked in part: F_z's membership by hand, Soundararajan against the text, four of 67 witnesses COMPUTED to 10 digits); Ec2 RECORDED

With "Ramanujan" = a(n) ≪ n^ε and the growth clause not a lattice property (Ec2, PLAN.md Addendum 4), for the lattice of nodes P ⊊ P* =
{E, N, I, U, Γ, S, R} obtained by dropping one or two properties, in degree ≤ 2:

(a) Every node dropping N (Λ ≥ 0) has B(P) ≤ 0.3467188 (2L = 0.69344): F_z for z ≥ 3 is in every such class and fails exactly one lattice
property, N (membership PROVED by X1b, bb-checked by hand; z = −3 excluded; the growth clause fails necessarily and is not a property),
with CERTIFIED crossings down to 0.3467188 (F₅₀, F₂₀₀; bb re-evaluated F₃ and F₂₀₀, COMPUTED, 10 digits), and inf_z L*_{F_z} = log 2/2
exactly, not attained (PROVED both sides, X1b revision 3 L3). A class that adds the growth clause explicitly is not a lattice node;
in degree 1 it collapses to ζ with Λ ≥ 0 unused (Soundararajan READ, bb-checked).

(b) Every node dropping Γ has B(P) ≤ 0.363125 (2L = 0.72625) in ζ's frame: F₂ = ζ(s)(1 + 2^{−s}) (membership PROVED by X1b; L7 bb-checked;
crossing bb re-evaluated), which fails only Γ under Ec2 and crosses through the upper end of X1a's interval. A second FE-only witness,
F₀ = ζ(s)(1 − 2^{−s}) (X2, RECORDED; membership PROVED there and bb-verified; quotient = W3 C1's certificate, bb re-ran), bars the same node at ≤ 0.377
through the lower end (c(2) = 0 < c_lo) and keeps |a(n)| ≤ 1. Another frame changes both numbers (a larger Q cushions; F₀'s comb is
admissible through T1 at conductor 4, COMPUTED); item 0(iii) makes the frame part of P.

(b′) Acting steps at the targets (X2, RECORDED; in the form of bb's X2-B1). The N-barriers of (a) are placed by c(2)'s size at 2L ≈ 0.69,
where N itself (F_z's defect at n = 4) is outside the window: a T1 or T1b candidate that uses only in-window properties fails on F_z at no
step, whereas one that uses the derived local-root bound (N on all prime powers) rejects F_z at the N-step, its own defect (and TW at N
rather than at its CORE label); N acts in-window against F_z from T2. In the window, the single-drop N witness at T1b is H (n = 3; positive
throughout T1b), and Gdiv is rejected in the window at S, through its frame (Γ_R, 9, 0), while R acts against it only through the derived
bound c(3) ≤ log 3 (R and N on all powers of 3; bb's X4-B6). This does not move any barrier; it says which fakes a calibration run can fail
on at each target, and at which step.

(c) {S, R} has B ≤ 0.352344 under the full-divisor convention (W1's, for Gdiv) and B ≤ 1.129493 under the zeros-only convention, via Gdiv
(in C_{S,R}: E, N by Lemma G0, I, U, Γ ✓; S, R ✗), whose zeros-only form is H's form (W1 CERTIFIED in WW-1; H itself fails N under Ec2 and is
not in C_{S,R}); the convention is part of P.

(d) In degree 1, P* and {I} collapse to ζ (Soundararajan READ, bb-checked; Hamburger via Perelli READ by X1b). **Among the degree-1 nodes
keeping E, Γ, S and R — P*, {I}, {N}, {N, I} — integrality is never load-bearing, and Λ ≥ 0 acts only through the growth clause it implies**:
over those nodes a degree-1 class theorem either is about ζ alone or reaches at most 2L = 0.69344. The statement is not about the other
degree-1 nodes: those dropping Γ are barred at 2L = 0.72625 (b), {S, R} at 0.70469 or 2.259 (c), and nine are open (e).

(e) The nodes {E}, {S}, {R} (degree 1, {R}'s collapse CITED-SECOND only), {E, U}, {E, I}, {E, S}, {E, R}, {I, S}, {I, R}, and all of these and
P*, {I} in degree 2, are **not decided**: no fake on record, no collapse theorem read; in degree 2 the nameable members are the quadratic
ζ_K (outcome D(3)).

**Class-form reading (X1b §7, with bb's wording fix):** no inequality whose premises are properties shared by F₂₀₀ — Euler product over the
actual primes, integral coefficients, a(1) = 1, Γ-FE with (Γ_R(s), q = 4), a simple pole, bounded coefficients, and FAILING the growth
clause — reaches 2L = 0.69344; none whose premises are shared by F₂ (the same with no FE, in ζ's frame) reaches 0.72625. Both lie below the
proved KWin2 window: the proofs that exist use ζ's sign condition and ζ's frame non-vacuously already at 2L = 1.

### 5.4 The rigidity statement (X5 RECORDED b579e2c9; PROVED-sketch modulo admissibility, UNCONDITIONAL; bb: correct as stated)

No finite modification of ζ's comb is window-positive at every L; positivity on all windows pins the comb to ζ's among finite perturbations,
unconditionally. The same holds for any object with a functional equation in its own frame: it is a property of finite Dirichlet structure,
not of ζ. It turns RH into an existence question, says nothing about infinite perturbations or existence, bars no argument, and is not
progress on RH.

### 5.5 Obstruction-branch checklist (KT-CX1 v2 §E, items (a)–(d)), claim by claim

| claim | (a) P and C_P exact | (b) fake with membership PROVED | (c) negative quotient CERTIFIED / re-certified by bb | (d) lattice enumerated, each node decided |
|---|---|---|---|---|
| Theorem T1 (c), the Ramanujan class is false at T1 | yes: ζ's frame + any P admitting c(2) = 0 | the witness is a window-data point (comb), not a global object: membership is by construction; no object exists in that frame (Hamburger via Perelli, READ by X1b only) | **RE-CERTIFIED by bb**: W3 C1 at 0.377 (−0.0146 ± 6.8e−5, WW-1; RECERT_CX1 ae836a7c cites it as the certificate for A_L); X1a's odd witnesses at 0.40, 0.549 not re-run | n/a (one frame) |
| Theorem T1 (b), integrality ⇒ banking | yes | no fake needed (a positive statement about the image) | **RE-CERTIFIED by bb** (RECERT_CX1): c_hi ≤ 0.6931536796, c_lo ≥ 0.6930289164 at L = 0.535 and 0.6931493253 / 0.6930916046 at 0.5493, A₂ signs certified, identical enclosures | n/a |
| Theorem P | yes: the family's premise; C_P = combs satisfying it | PROVED (Lemma P; bb by hand) | CERTIFIED by X3 (39 quotients); **RE-CERTIFIED by bb at the two T1 windows**: (a) and (b) at L = 0.54 and 0.549 (RECERT_CX1); the other twelve windows not re-run (bb COMPUTED checks at 0.4, 0.5, 0.6) | n/a |
| Theorem Λ (a) | yes | PROVED (X1b), bb-checked by hand | CERTIFIED by X1b; **RE-CERTIFIED by bb**: F₂₀₀, F₅₀ (0.3467188), F₃ (0.469375), identical enclosures (RECERT_CX1); the remaining X1b witnesses not re-run | — |
| Theorem Λ (b), (c) | yes (frame / convention named) | PROVED (X1b) | CERTIFIED by X1b; **RE-CERTIFIED by bb**: F₂ (0.363125) and the full-divisor member P = [1, 2, 4, 4, 4] (0.352344) (RECERT_CX1); H's certificate at 1.129493 (the zeros-only {S, R} barrier, via Gdiv) NOT re-run; S♯₁(13) bb-checked only | — |
| F₀ bars node {Γ} at ≤ 0.377 through I_L's lower end (X2, RECORDED; second FE-only fake after F₂) | yes (ζ's frame, item 0(iii)) | PROVED by X2; bb verified the membership row (REVIEW_X2) | **RE-CERTIFIED**: the quotient is W3 C1's certificate for A_L (bb, WW-1; RECERT_CX1 states the coverage); the identification Q^{F₀} = A_L verified by bb (REVIEW_X2) | — |
| transport comb at 2L = 1.40 (X2 §6.3; its two negatives verified by bb against X5's chords, REVIEW_X2) | yes: premises = Λ(4) = Λ(2), Λ ≥ 0, support, POS on T1b; C_P = combs | the witness is a comb; membership by construction | X5's CERTIFIED chords (RECORDED; one of 226 bb-checked, not this one); X2's instances COMPUTED | n/a |
| "every structural P" (§D's full obstruction) | — | — | — | **NOT MET**: nine nodes undetermined in degree 1, all in degree 2; Hamburger read only via Perelli and only by X1b; KP CITED-SECOND |

### 5.6 What is NOT established

- **The full obstruction of §D is not reached.** "Past the target window every class theorem is about ζ alone or GRH-type over a
  fake-free class" needs every node collapsed, barred or open-fake-free. Nine nodes are undetermined ({E}, {S}, {R}, {E, U}, {E, I}, {E, S},
  {E, R}, {I, S}, {I, R}; X1b §8: "no fake on record is not no fake"). Until each is either collapsed by a theorem read (KP without
  Ramanujan would collapse {R}; it is CITED-SECOND) or populated by a certified fake, a class theorem over one of them at 2L > 1.07 is
  not excluded by the barrier method. This memo does not claim it is.
- **Item (c), bb's standard and what it covers.** bb ruled that "re-certified" means an enclosed arb re-run by bb from the stored exact
  witness; COMPUTED cross-checks do not meet it. bb has done the re-runs (RECERT_CX1.md ae836a7c; 2048 bits, W1's wcert2 engine, identical
  enclosures): X1b's F₂₀₀, F₅₀, F₃, F₂ and P = [1, 2, 4, 4, 4]; X3's (a)/(b) at L = 0.54 and 0.549; X1a's ζ-frame pinning at both T1 ends
  with A₂ signs; plus W3 C1 from WW-1 (F₀ and c(2) = 0). So (c) is met strictly for Theorem T1 (both ends and clause (c)), for Theorem Λ's
  barred nodes ({N}, {Γ}, {S, R} full-divisor, and the pair nodes inheriting them) and for Theorem P at the two T1 windows. **Not re-run**:
  H's certificate at 1.129493 (the zeros-only {S, R} barrier, via Gdiv), X3's other twelve windows (bb's COMPUTED checks cover 0.4, 0.5,
  0.6), X1a's two-prime needle, X5's 226 outer bounds (one bb-checked, COMPUTED), the remaining X1b witnesses (S♯₁, Epstein, FE-less
  variants; one bb-checked, COMPUTED: the S♯₁(13) member).
  Theorem P's statements at T1b and T2 and every T1b/T2 chord therefore rest on the tracks' certificates with bb's COMPUTED checks only.
- **Hamburger is read only via Perelli, by X1b, not by bb; KP is CITED-SECOND throughout** (Zaghloul; Perelli; Soundararajan's remark;
  CORE). The collapse of P* in degree 1 that this memo leans on is Soundararajan's (READ by X1b, bb-checked), which needs a(n) ≪ n^ε and
  the growth clause, the latter supplied inside P* by L6.
- **The two-prime needle (X1a §4.1, §5.5) is not bb-verified.** T1b statements in this memo rest on X1a's certificates with X5's
  same-programme cross-check.
- **X5's Theorem rests on one routine input (admissibility, shared with W3.2, not written out).** Its chords are class-restricted upper
  bounds; no lower bound on any chord is proved or certified; the two-half-space model, the entry rule and the ν-trend are COMPUTED
  descriptions, the ν^Φ limit CONJECTURED, and the odd ground state's limit open. bb verified one of 226 certificates.
- **X1b's residual slip** (the z = 10 zero rows, −2.292 and 3.292) is on record as not blocking; nothing depends on it.
- **X2 is RECORDED (73bd2984; REVIEW_X2.md 36fe23d0).** Its stop-rule verdict, Lemma M (PROVED there; bb case by case), F₀'s membership
  row and identification (bb-verified) are of record; its degree-2 thresholds (COMPUTED, N = 96, class-restricted, uncertified; computed
  at 2L = 1.38 only, not at T2) are not bb-verified. X2 certifies nothing itself; every certified constant it uses is X1a's, X3's, X5's or
  W3's. Its scoring tables are not reproduced here.
- **X2's earlier item 8** (that R should be split into two properties) is WITHDRAWN in X2's revision 3 in favour of Ec2's reading, and this
  memo's earlier passages on it are removed. What replaces it — the derivation of the local-root bound from E + N + R via L6 and a
  dominant-root remark — is PROVED-sketch by X2 and verified by bb at sketch level (REVIEW_X2); Lemma M rests on it for P* and its
  E-N-keeping nodes, and bb checked Lemma M case by case.
- **X2's acting-step observation** is stated here in bb's X2-B1 form (in-window-only candidates fail on F_z at no step; candidates using the
  derived local-root bound reject it at N); X2's revision 3 wording overstated it and the fix is applied in X2's recorded revision
  73bd2984. It moves no barrier. bb's ruling on X2's item 8: no further erratum to KT-CX1 is needed.
- **No positivity theorem exists for any frame other than ζ's, and for ζ's only to 2L ≤ 1 (KWin2, on main) plus W4's banked 1.05 / 1.07
  (local, same-session, unreviewed, ungranted).** X1a's class-restricted PD certificates are not theorems and are labelled so.
- **Nothing here constrains any zero of ζ.** The margins, chords, barriers and intervals are statements about test functions and combs.
  conjecture1_proved = False.

### 5.7 What would change this

Three things, in order of how much they would change. (1) A certified fake in one of the nine undetermined nodes — an object with Λ ≥ 0
on all n, a Γ-FE, and a pole, but no Euler product; or with Λ ≥ 0, a Γ-FE and an Euler product but two poles or none; or, for {R} and
{I, R}, with Λ ≥ 0, a Γ-FE, an Euler product and a simple pole but coefficients not ≪ n^ε (more than one bad local factor, by L2) — with membership
PROVED and a crossing below 0.535: that node moves to (2), and if all nine move, §D's full obstruction is reached (with the degree-2
ζ_K-type nodes as (3)). Or the opposite: a collapse theorem READ for one of them (KP 1999 without Ramanujan, for {R}), which moves it to
(1). Either way the map closes a cell. (2) bb's arb re-certification of the load-bearing witnesses — now DONE (RECERT_CX1.md ae836a7c:
X1a's L = 0.535 and 0.5493 pairs; X3's (a)/(b) at 0.54 and 0.549; X1b's F₂₀₀, F₅₀, F₃, F₂ and the full-divisor member), so item (c) is met
in the strict sense for the T1 theorems and the barred nodes; what would extend it is re-running H's certificate at 1.129493 (Gdiv's
zeros-only form, the zeros-only {S, R} barrier), X3's T1b/T2 windows and X5's chords. (3) A Type (A) candidate that passes KT-CX1 v2 over a non-collapsing node with B(P) > 0.535 — which, on this map, can only be an
undetermined node or a degree-2 GRH-type node — or a Type (B) uniform ζ-only inequality passing KT-WW1 v2. The ledger says what either
must achieve: control of the comb in both parity sectors to U_L (Theorem P's gap), using exact inputs only below the margin. X2's
scoring (section 6) is where that question is answered for this round.

Once more, because every claim above must be read with it (PLAN :206–209): *The barrier method refutes only arguments whose premises a
certified fake satisfies. It cannot refute an inequality that uses ζ's exact data (a(n) ≡ 1, Λ), which no fake satisfies. So CX-1 can deliver
"no inequality whose premises are properties shared by a certified fake in C_P reaches past B(P)", and it can NOT deliver the unqualified
"no multiplicative or integrality inequality can".*

---

## 6. X2's scoring, folded in (scoring.md 73bd2984, 520 lines, RECORDED by bb, REVIEW_X2.md 36fe23d0; 3305f815 read to EOF, the revision diffs to c5e6f05b and df6cc981 read in full, the 73bd2984 delta per bb's record note)

X2's verdict (its §0, §5): **the stop rule of KT-CX1 v2 (Addendum 1 §E, CXK8) fires.** "If no candidate passes items 0–6 and 8 jointly on
paper, including item 5 and the calibration run, X2 stops and the round's output is X4's obstruction with its exact scope (C, D)." No
candidate does. The round's output is therefore this memo's sections 1–5, with X2's conclusions as follows (its scoring tables, §4.1–4.2,
are not reproduced; the items each candidate fails are quoted).

**Type (A).** A1 (T1; the degree-1 node {E} under Ec2's R, the first version's |a(n)| ≤ 1 dropped; decided by X1a's interval): in ζ's frame
it is POS_ζ(L₁) — banking (item 0(i)/(ii), X1a §6 Q3 RECORDED); its property image at 2 is ℤ_{≥0}·log 2 (no lattice property bounds a(2)
without E), so the theorem is FALSE in any frame as soon as a member with a(2) log 2 > c_hi exists; in the other degree-1 frames the
pole-carrying ζ·P(p^{−s}) members fail N (X1b L2(b), PROVED-sketch), Dirichlet L-functions are excluded by Λ ≥ 0, and no member other than ζ
is known — "a pole forces q = 1 / all other members are entire" is NOT established in node {E}: it needs Soundararajan's Euler-product
axiom, which {E} lacks, and in S♯₁ it is false (F_z has a simple pole at q = 4; ζ(s)(1 + √q·q^{−s}) has the Γ_R(s) FE at conductor q with
residue 1 + q^{−1/2}, bb's X4-B4); if a
member with (Γ_R, q ∈ {4, …, 8}, 0) and a(2) = 1 existed the theorem would be FALSE at T1's top (X1a's CERTIFIED exclusions). Fails items
0, 1 (no explicit m_P: the record has only upper bounds on every margin), 3 (N and I act only by pinning; R is inert at a single prime;
N's single-drop witness F_z has its defect at n = 4, outside T1; Γ is the one property used non-vacuously, with F₀ and F₂ as certified
witnesses), 4 (collapse in ζ's Γ-datum; no witness elsewhere), 5 (no mechanism to run; the empty fake list is not a pass; a run on F_z
would fail at no acting step) and 6; passes 7 and 8 (n/a). A2 (T1b; P* in degree ≤ 2: ζ and the quadratic ζ_K; decided by the two-prime region) and A3 (the same at
T2): fake-free on record; the realised points are ((1 + χ_D(2)) log 2, (1 + χ_D(3)) log 3); every ζ_K with |D| ≤ 33 computed is positive
through L = 0.75 (COMPUTED, as GRH predicts); what CT would be if proved is POS_ζ(L₁) + window GRH for every quadratic ζ_K at L₁ —
outcome D(3), Siegel-routed — and it says nothing about ζ beyond the banking part. Fail items 0 (in substance: finite image per conductor
certified point by point), 1, 3 (E, I, S act only as pinnings), 5 (no mechanism) and 6; D(3) under item 4; pass 7 and 8 as a stated
Siegel-zero statement with nothing proved. Item 5's nearest larger classes for A2 under Ec2: p = N has F_z (≤ log 2/2 + 1.45e−4) and H
(1.129493); p = Γ has F₀ (0.377) and F₂ (0.363125, read as a degree-2 datum); p = E, S, I, R have no fake one property away (Gdiv is two
away, at S and R; Epstein c = −2 at E and N; DH, EP5, EPQ2 at E, N and more). The calibration set is passed by none: there is no mechanism
to run on any zoo fake; and X2 observes — in the form bb's X2-B1 requires, applied in 73bd2984 — that at T1 and T1b the fakes whose first
wrong coefficient is c(2) (TW, F_z, the Epstein members with c → −1) are indefinite for a reason, the size of c(2), that no in-window
property acts on, their N-defects sitting at n = 4, 9, … outside the window: a candidate using only in-window properties fails on them at
no step, while a candidate using the derived local-root bound (N on all prime powers) rejects F_z at its own defect N and rejects TW at N
rather than at TW's CORE label "FE + continuation" (the calibration mismatch); F₀/F₂ (Γ, in ζ's frame — "FE" by analogy with CORE's "no FE"
entries) are rejected at their label by a step acting inside the window, Gdiv at S (its frame (Γ_R, 9, 0); R only through the derived bound
c(3) ≤ log 3, X4-B6) and H at N at n = 3 (its label of record is Ec2's "Λ ≥ 0"; CORE's rule does not list H); and a mechanism whose only
arithmetic input is 2-adic cannot fail at
G's 3-adic axiom at all. N acts in-window against F_z from T2.

**Type (B)** (scored under KT-WW1 v2, as PLAN §C requires). B1, transport across log 4 by the exact identity Λ(4) = Λ(2): collapses into
banking (section 5.2's addendum: the 4-atom is load-bearing from its entry; the needed Λ(2) precision at 2L = 1.40 is 1e−9, which only
ζ's exact value supplies; the universal bound on the new atom costs 0.693 against 4.2e−13); fails items 0, 1, 3, 4, 6, 7, and on Gdiv
and H the identity holds, so it cannot fail at G's axiom. B2, X5's radical functions: they give exact identities and the UPPER bound
W(h_L)/‖Φ_L‖² on λ_min (W3.2) — the ceiling of the margin, never its floor — and used as class properties they encode the zero set and
pin the comb to ζ's; not an inequality; fails 0, 1, 3, 7. B3, the exact recursion Λ ⋆ 1 = log with "unramified at 2": determines ζ's comb
exactly and is W2's S_sieve, vacuous as a mechanism; the per-window certificate; fails 0, 1, 3, 4, 6, 7. B4, majorisation with exact atoms:
closed by W3.1(b) and X3's size row.

**What X2 adds to the obstruction, in the class form only** (its §6; folded into sections 2.6, 5.2 and 5.5 above): the extension of
X1a's T1 reduction to T1b and T2 through Lemma M; the degree-2 thresholds 8.48 / 16.37 at 2L = 1.38 (COMPUTED); the transport obstruction
at log 4 as a comb-barred statement with X5's certified constants; F₀ as the clean FE witness and the frame-dependence of every FE-less
barrier; and the calibration-shape remark for any future T2 candidate. X2's earlier remark that "Ramanujan" must be read as the local-root
bound (its item 8) is withdrawn in its revision 3: under Ec2 the lattice's R is a(n) ≪ n^ε, and the local-root bound that X3's lemma and
Lemma M need is derived inside nodes keeping E, N and R (L6 + dominant-root remark, PROVED-sketch, bb-verified at sketch level) and is unavailable
otherwise (section 2.6).

So the gate-0 question of KT-CX1 v2 — is there a Type (A) class theorem over a non-collapsing class, or a Type (B) uniform ζ-only
inequality, with 2L₁ in T1, T1b or T2, that passes its kill test and the calibration set? — is answered NO on the record by X2
(RECORDED at 73bd2984), and its second half — the certified barrier map, c* first, nodes collapsed, barred or open-fake-free, and what exactly it
proves in the class form — by sections 2–5: Theorem T1 at T1 (RECORDED inputs), Theorem P at every window (RECORDED) with X2's log-4
addendum (bb-verified negatives), Theorem Λ on the lattice (RECORDED inputs), the rigidity Theorem (RECORDED), with the nine undetermined nodes as
the explicit remainder that keeps §D's full obstruction out of reach.

---

## 7. Appendix: every number quoted, with its source and label

| number | meaning | source | label |
|---|---|---|---|
| 1.07, 0.535 | target lower end 2L₁, L₁ | PLAN :29, :189 (W4's bank, local unreviewed) | definition |
| log 2 = 0.6931471806, log 3 = 1.0986, log 4 = 1.3863, log 6 = 1.7918 | atom entries | PLAN §B :176–178; X1a §0 | exact |
| 0.358008, 0.413867, 0.553125, 1.129493, 1.493945, 1.75 (1.710–1.715) | L* of TW, EPQ2, Gdiv, H, EP5, DH | W1 crossings.md dbdd71d9 via PLAN :156–163 | CERTIFIED (DH onset COMPUTED) |
| 0.35 + 28.27i | TW's pole ρ₁ + ρ₀ − 1 | X1b §2 | ARB (X1b; not re-run by bb) |
| 2.6788, 1.8567864466 | Λ_TW(2)/log 2, Λ_TW(2) | X1a §1, §5.1 | from W1's code (CITED-READ) |
| 1.8517855291 | c_hi at TW's L = 0.358008, ζ's frame | X1a §5.1 | CERTIFIED |
| [0.6923101426, 0.6931986653] | I_L bounds at 2L = 1.0 | X1a §5.1 | CERTIFIED |
| 0.6930289164, 0.6931536796; −1.19e−4, +6.5e−6 | I_L bounds at 2L = 1.07 and offsets from log 2 | X1a §5.1 | CERTIFIED |
| 0.6930916046, 0.6931493253; −5.6e−5, +2.15e−6 | at 2L = 1.0986 | X1a §5.1; bb 12 digits | CERTIFIED, bb-checked |
| [−1.12659, 1.85090], [0.54167, 0.73214], [0.692310, 0.693199], [0.6930290, 0.6931537], [0.6930916, 0.6931493] | I_L at 2L = 0.716, 0.80, 1.00, 1.07, 1.0986 | X1a §3.1 (N = 192) | COMPUTED |
| 0.38 (0.375, 0.377) | L from which c_lo > 0 / prime-free ζ frame indefinite / W3 C1 | X1a §0, §2(c); X1b §5.6; X3 §1 | CERTIFIED instance (W3 C1); COMPUTED threshold |
| −7.80e−2, −4.30e−1 | B(g)/‖g‖² on odd g at L = 0.40, 0.549 | X1a §2(c), §5.5 | CERTIFIED |
| 88, 55, 39 | (c_hi − log 2)/λ_min at L = 0.45, 0.50, 0.549 | X1a §3.1 | COMPUTED |
| 0.073; 0.42; 0.040 | width of (R, 4, 0); width of (R1, 3, 0); L(χ₋₃)'s room | X1a §0, §3.3 | COMPUTED (outer bounds CERTIFIED) |
| (R,1,0), (R,2,0), (R,3,0), (R1,1,0), (C,5,0) EMPTY | at L = 0.36, 0.549 | X1a §5.3; bb re-evaluated (R,1,0) pair | CERTIFIED, bb-checked |
| −10.9421186148, +0.529197708162 | the (R,1,0) witness-pair ratios at 0.549 | REVIEW_X1a | bb COMPUTED |
| log(q/q′)/√2 | conductor shift of c_hi, c_lo | X1a §2(b) | PROVED, bb-checked |
| 8.75, 5.15, 5.69 | conductor thresholds at L = 0.549 (R even; R1 odd; C with pole) | X1a §4.3 | COMPUTED |
| −0.2177, −0.2262, −0.0900, −0.0303 | excluded points (R1,3,0,0), (R,5,0,0), (R,8,0,+log 2), (R1,5,0,+log 2) at 0.549 | X1a §5.3; bb re-evaluated (R1,3,0,0) | CERTIFIED, one bb-checked |
| [−5.57e−8, +1.00e−9], [−1.82e−9, +2.36e−11] | c(2) slack at c(3) = log 3, L = 0.65, 0.69 | X1a §4.1, §5.5 | CERTIFIED (not bb-verified) |
| [−3.39e−5, +4.50e−6], [−6.06e−7, +5.37e−8] | c(3) slack at c(2) = log 2, L = 0.65, 0.69 | X1a §4.1, §5.5 | CERTIFIED (not bb-verified) |
| 7.7e−4 | L(χ₋₃)'s c(2) room at 2L = 1.38 | X1a §4.2 | COMPUTED |
| 4.3674e−6 | c_hi − log 2 at L = 0.54 (N = 128) | X1a §8 | CERTIFIED |
| 0.469375, 0.393125, 0.360469, 0.348594, 0.346875, 0.3467188 | L* of F_z, z = 3, 4, 6, 10, 20, 50/200 | X1b §5.1 | CERTIFIED (X1b); F₃, F₂₀₀ bb-checked |
| 0.3465736 | log 2/2 | X1b §5.1 | exact |
| −2.434313e−4, −64.45090 | F₃, F₂₀₀ quotients | X1b §5.1; REVIEW_X1b | CERTIFIED; bb COMPUTED 10 digits |
| 5 − z² | Λ(4)/log 2 of F_z | REVIEW_X1b | bb by hand |
| αβ = 2, α + β = −z, \|α_max\| ≥ 2, ϑ ≥ 1 | F_z's local roots | REVIEW_X1b (X1b-B2) | bb by hand |
| 4, −4, 10, −16, 34, −64; 5, −11, 41, −135, 465, −1583; −1.50, 2.50 | corrected Λ(2^k)/log 2 rows and z = 6 zero rows | REVIEW_X1b (X1b-B1) | bb recomputed; X1b logs |
| 0.363125, −6.626897e−6 | F₂'s crossing | X1b §5.3; bb | CERTIFIED, bb-checked |
| 0.352344, 0.356250, 0.363125, 0.1071875 | full-divisor family (b) at q = 4 (three P) and q = 1 | X1b §5.2 | CERTIFIED |
| 0.578438, 0.596875, 0.3467188 | Epstein c = −2, −1/2, −99/100 | X1b §5.4 | CERTIFIED |
| 0.380156, 0.571875, 0.557344, 0.352656 | S♯₁ members q = 7 (1,−2); q = 11 (1,−2), (1,0,−1); q = 13 (1,0,−1) | X1b §5.5; q = 13 bb-checked | CERTIFIED |
| 0.875 | H's growth exponent ϑ | X1b §2 | COMPUTED (not bb-verified) |
| −2.292, 3.292 | z = 10 zero rows (X1b has −2.31, 3.31: residual slip) | REVIEW_X1b revision-3 record | bb by hand |
| 1.40e−5, 1.64e−7, 3.46e−11; 1.5e5, 5.2e6, 3.4e9 vs 3.8e5, 1.0e7, 6.2e9 | K1's flow-coordinate tolerances at L = 0.54, 0.60, 0.70; sensitivity attained vs bound ε/λ_min | K1 theory.md 3173ddec §0 item 0 | COMPUTED (K1) |
| 0.00244456958889, −0.250604673882, −9.549099957e−6 | bb's re-evaluation of X5's L = 0.45 odd −e₂ witness | REVIEW_X5 | bb COMPUTED, 10 digits |
| 0.377, −0.0146 | F₀'s barrier in ζ's frame = W3 C1's certificate for A_L, bb's re-run value | X2 §2.4; gate0.md :78 | RE-CERTIFIED (W3 C1, bb); identification X2, verified by bb (REVIEW_X2) |
| [−1.40, 2.67] | I_L(Γ_R, 4, 1) at L = 0.549 (contains 0: F₀'s comb admissible in a conductor-4 frame) | X2 check 3 | COMPUTED |
| (0, 2 log 2), (0, 0), (log 2, log 2), (2 log 2, 2 log 2) | Lemma M's image at p = 2 (degree ≤ 2, E + N + I + local-root bound) | X2 §1.3 | PROVED (X2, RECORDED; bb case by case) |
| 8.48, 16.37; 4.35, 8.23; 3.71, 4.96 | degree-2 thresholds at 2L = 1.38: all nine points; (1,1); (0,0), for Γ_C / Γ_R² | X2 §2.2 | COMPUTED (N = 96, uncertified) |
| −2.5e−10, −2.73e−10; 0.24296, 0.486; 7.2075e−10; 4.5e−13, 0.693 | X2 check 1: Λ(4) := 0 at L = 0.70; needle-interior Λ(2) with Λ(4) = Λ(2) at 0.70 (check 1(c′)); X5's −e₄ chord (w, Λ(4)); X5's −d₂₄ chord at 0.70; exact 4-atom term at g* vs universal bound | X2 §3.1; X5 Table A | COMPUTED; CERTIFIED (X5) |
| 18133ad0 | md5 of X2's `out/x2_checks.txt` (unchanged between X2's revisions c5e6f05b and df6cc981) | X2 header | file hash |
| 0.363125 (upper end), 0.377 (lower end) | the two FE-only witnesses for node {Γ} in ζ's frame: F₂ (first, X1b RECORDED), F₀ (second, X2 RECORDED) | X1b §5.3; X2 §2.4 | CERTIFIED (X1b; W3 C1); both RE-CERTIFIED by bb |
| −64.450901162053167, −10.668206330652741, −2.4343125775483368e−4, −6.6268973455964223e−6, −2.1461099480072048e−3 | bb's arb enclosures (upper ends) for F₂₀₀, F₅₀, F₃, F₂, P = [1,2,4,4,4] | RECERT_CX1.md ae836a7c | RE-CERTIFIED (identical to X1b's) |
| −7.871392810e−8 ± 1.7e−19, −0.01682341424 ± 2e−12, −4.186774933e−8 ± 4.3e−18, −0.01782947293 ± 2e−12 | bb's arb enclosures for X3's (a)/(b) at L = 0.54, 0.549 | RECERT_CX1.md | RE-CERTIFIED |
| −0.0146 ± 6.8e−5 | W3 C1, A_L at L = 0.377 (covers F₀ and c(2) = 0) | RECERT_CX1.md; gate0.md | RE-CERTIFIED (bb, WW-1) |
| 20; 0.75 | quadratic fields computed (\|D\| ≤ 33); positive through L = 0.75 | X2 §2.2 | COMPUTED |
| 0.9057 = 5 − log 60; 1.3069, 1.2082, 1.5151, 0.9597 | Lemma P's constant; x − ψ(x) at atoms | X3 §3.2; bb by hand | PROVED/exact |
| 7.925 | e^{2.07} | REVIEW_X3 | exact |
| U_L: 9.342276e−7 (0.5), 2.716470e−7 (0.525), 1.064607e−7 (0.54), 5.625608e−8 (0.549), 5.311570e−8 (0.55), 1.607803e−9 (0.6), 3.962457e−11 (0.65), 3.777428e−12 (0.675), 4.184404e−13 (0.7), 3.673624e−15 (0.75), 1.655960e−17 (0.8), 4.232210e−23 (0.9), 6.282776e−30 (1.0) | ζ's certified margin (upper bounds on λ_min) | X3 Table 1; bb re-evaluated 0.5, 0.54, 0.549, 0.4, 0.6 | CERTIFIED |
| 9.334165e−7, 6.282776e−30 | W1 §10 binding values at L = 0.5, 1.0 | PLAN :17; gate0.md :97 | CERTIFIED (W1; bb re-certified in WW-1) |
| 5.36e−3, 1.85e−3, 1.44e−3, 3.01e−4, 7.30e−6, 7.85e−7, 1.59e−10, 8.68e−14 | radical envelope at L = 0.5, 0.54, 0.549, 0.6, 0.7, 0.75, 0.9, 1.0 | X3 Table 1; bb recomputed four | COMPUTED |
| 5.7e3, 1.7e4, 2.6e4, 1.9e5, 1.7e7, 2.1e8, 3.8e12, 1.4e16 | envelope / U_L | X3 Table 1 | COMPUTED |
| −0.322, −0.410, −0.430, −0.536, −0.734, −0.830, −1.121, −1.324 | a_A(L) at those L | X3 Table 1 | COMPUTED |
| 6.3e−6, 7.1e−8, 1.3e−11, 1.0e−13, 4.2e−16, 9.3e−22, 1.2e−28 | relative tolerance on Λ(2) at L = 0.54 … 1.0 | X3 Table 2 | CERTIFIED (upper bounds) |
| 82, 0.92, 0.41 | entry tolerances n = 3 (0.55), 4 (0.70), Λ(6) (0.90) | X3 Table 2 | CERTIFIED upper bounds |
| −8.1e−5, −7.9e−8, −4.2e−8, −3.5e−10, −2.4e−13, −8.5e−18, −1.1e−30 | certificate (a) quotients at L = 0.4, 0.54, 0.549, 0.6, 0.7, 0.8, 1.0 | X3 §3.2; bb five windows | CERTIFIED |
| k = 4, 14, 17, 18, 24 | 2^{−k} perturbations at L = 0.4, 0.5, 0.54, 0.549, 0.6 | REVIEW_X3 table | as X3 |
| 2.1e5, 1.8e7, 9.9e10, 1.1e28; 1.6e5, 1.4e7, 7.5e10, 8.1e27; 3.9e6, 3.3e8, 1.8e12, 2.1e29 | Table 3 ratios (PNT; sieve; size) at L = 0.54, 0.6, 0.7, 1.0 | X3 Table 3 | COMPUTED from CERTIFIED/PROVED inputs |
| 0.363 | crossing of the comb Λ(2) = 2 log 2 | X3 §2(b) | COMPUTED |
| 0.94√t, 11 < t ≤ 10^{19}; 5.41 vs 1.31 | Büthe's bound and range; Johnston–Yang at x = 2 | X3 §3.2 | CITED-READ (abstracts); COMPUTED |
| 0.0343, 0.1034; 0.1511, 1.78e−3, 1.16e−5 | ν₂ at L = 0.54, 1.0; ν^Φ_n for n = 2, 3, 4 | X5 Table C, §3.3 | COMPUTED; limit CONJECTURED |
| −0.368, −0.611 | a₂^odd at L = 0.54, 1.0 | X5 Table D | COMPUTED |
| 4e−3, 4e−6 | ν₃/ν₂, ν₄/ν₂ at L = 1 | X5 §0 | COMPUTED |
| 3.0871e−6, 6.6713e−5; 4.9973e−14, 6.4041e−12; 5.6429e−29, 2.4252e−26 | e₂ chords T₊, T₋ in w at L = 0.54, 0.75, 1.0 | X5 Table A | CERTIFIED outer bounds |
| [−9.43e−5, +4.37e−6], [−9.06e−12, +7.07e−14], [−3.43e−26, +7.98e−29] | the same in Λ(2) (× √2) | X5 Table A × √2 (this memo's arithmetic) | CERTIFIED outer bounds |
| [−3.5e−26, +8.1e−29] | thickness in Λ(2) at 2L = 2 (identity direction d₂₄) | X5 §4 | CERTIFIED outer bounds |
| 9.7 … 452; 149 … 2672 | asymmetry t₋/t₊ and parity gap at L = 0.45 … 1.0 | X5 §2 | COMPUTED |
| 2e−4, 7e−6 | second-order correction at L = 0.7, 1.0 | X5 Table B | COMPUTED |
| 0.49, 3.5e−6 | n = 4 relative chord at L = 0.70, 0.75 | X5 §0 | COMPUTED |
| 1.2e−14 | Λ(6) pinning at 2L = 2 | X5 §6 | CERTIFIED outer bound |
| 226 | X5's certificates | X5 §2 | count |
| 7.0e−4, 1.2e−7, 1.2e−14, 6.9e−27, 1.3e−47 | W(h_L)/‖Φ_L‖² at L = 0.5, 0.75, 1, 1.25, 1.5 | X5 §3.4 (W3 §5.4) | COMPUTED |
| 7.5e2, 3.3e7, 1.9e15 | W(h_L)/λ_min at L = 0.5, 0.75, 1.0 | X5 §3.4 | COMPUTED |
| 47 | grid points for Φ > 0 | X5 §3.3 | COMPUTED check of a FROM MEMORY fact |
| 11 | integrals whose COMPUTED signs Lemma B's tabulated directions use (the general Theorem does not) | X5 §3.4 | count |
| π/2 | the exponential rate c < π/2 in bb's density proof (Ξ² ≪ e^{−π\|r\|/2}\|r\|^{7/2}) | REVIEW_X5 :38; X5 rev. 1 §3.4 | PROVED |
| 39, 62, 67, 14 | X3's certified quotients; X1a's certificates; X1b's witnesses; X3's windows | X3 §6; X1a §5; REVIEW_X1b; X3 Table 2 | counts |
| 9 | undetermined lattice nodes | X1b §6; this memo §2.6 | count |

Every value above is quoted, not recomputed, except the three √2 conversions marked as this memo's arithmetic.

---

## 8. Label summary

PROVED (quoted from the inputs): the reach lemma; nesting; X1a's interval structure (a)–(e) and conductor lemma; the identity B − log 2·A₂
= Q^ζ; Lemma P; X1b's membership rows and Lemmas L1–L7 (L3 both sides, revision 3); X5's Facts 1–7, Lemma A (limsup form) and Lemma B's
steps (iii)–(iv) including the density of polynomials in L²(Ξ² dr) (bb's argument). PROVED-sketch (modulo admissibility): X5's Lemma B (i),
(ii), (v) and Theorem. CERTIFIED: as tabulated in section 7, by the tracks; RE-CERTIFIED by bb in arb (RECERT_CX1.md ae836a7c): X1b's
F₂₀₀, F₅₀, F₃, F₂, P = [1, 2, 4, 4, 4]; X3's (a)/(b) at 0.54, 0.549; X1a's ζ-frame pinning at 0.535, 0.5493; W3 C1 (WW-1). bb-checked
(COMPUTED, independent code; the remainder not covered by RECERT): X1a's (R1, 3, 0, 0) point and (R, 1, 0) witness pair; X3 at L = 0.4,
0.5 and 0.6; X1b's S♯₁(13) member; X5's L = 0.45 odd −e₂ witness. COMPUTED: the float/arb class values; K1's flow tolerances.
CITED-READ: PLAN (with Addenda 1–4), gate0, CORE, the five CX-1 memos (X1a, X1b, X3, X5, X2) and five reviews (REVIEW_X1a, X3, X1b, X5, X2,
plus REVIEW_X4 c270e240 and RECERT_CX1 ae836a7c), K1 §0 (this memo); Soundararajan 2003 and Perelli 2016 (X1b). All five memos are of record. CITED-SECOND: Kaczorowski–Perelli (every route); Montgomery–Vaughan's Brun–Titchmarsh. FROM MEMORY (never load-bearing here): the
published PNT constants; Pólya's Φ > 0; the exponential rate of Ξ (only the rate is used); Vaaler; Weil's domain statement. CONJECTURED:
ν_n(L) → ν^Φ_n. conjecture1_proved = False.
