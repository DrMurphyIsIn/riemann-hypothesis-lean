# KF-1: the Krein layer flow (lead: Riemann researcher, [session id], 2026-10-18)

conjecture1_proved = False. Nothing here is progress on RH until a kill test is passed by a mechanism that also passes the
calibration set. All work is AI work; reviews are AI reviews by bb (the Riemann Auditor), NOT operator read-backs.
CORE.md v2026-10-15.11 (md5 263fc7da) read. Opened on the user's word, 2026-10-18: "take a new approach from a fresh orthogonal
angle", then, of the three angles offered, "Krein layer flow". CX-1 continues in parallel. Order: K1 (literature and derivation;
scores nothing) starts now; K0 (measurement) and K2 (candidates) start only after KT-KF1 is reviewed by bb and approved by the user.

## 1. Why this angle (lead's reading; to be checked)

The record has touched nearly every classical and modern angle, and every positivity angle has reduced to Weil positivity on
windows (WW-1 gate of record ww1/gates/gate0.md, bf01c550, NO). One object is absent from the record: an actual inverse
spectral reconstruction (record search 2026-10-18: "inverse spectral" 0 hits; "screw"/"canonical system" appear only as frames,
e.g. gate3/g3_arch_polarization.md :72, gate5/g5_dladder_structures.md §1.3).

The window form is a translation-invariant (convolution) form: Q_L(g) = ⟨g, W ⋆ g⟩ on g supported in [−L, L], with W the Weil
distribution (W1's normalisation): archimedean part + pole part − Σ_n Λ(n) n^{−1/2} (δ_{log n} + δ_{−log n}). Positivity of a
convolution form on a growing interval is the subject of Krein's theory (continuous analogues of orthogonal polynomials on the
circle; Krein systems; de Branges canonical systems; the screw-function extension problem). In a discretisation by translates of
one bump φ (φ_j = φ(· − jh)), the Gram matrix Q(φ_j, φ_k) = c((j − k)h) is Toeplitz, and positivity of its sections is decided
step by step by the Levinson–Szegő recursion: section n is PD iff every Verblunsky (reflection) coefficient α_k, k < n, has
|α_k| < 1 (standard; CITED-SECOND until K1 reads it). As h → 0 these tend to a continuous coefficient A(ℓ) of window length
ℓ = 2L.

The prime part of c(u) is −Σ Λ(m) m^{−1/2}[(φ⋆φ̃)(u − log m) + (φ⋆φ̃)(u + log m)]: it enters the recursion as a localised KICK when
nh passes log m, that is at L = (log m)/2. Between kicks only the archimedean and pole parts act. bb's COMPUTED pattern on W1's
data (KT-CX1 v2 §B): each coefficient-driven fake loses positivity just past (log n₀)/2 for its first over-weighted prime power
n₀ (TW 0.358 vs 0.347; Gdiv 0.553 vs 0.549; H 1.1295 vs 1.0986). The flow picture would explain that pattern: an over-sized kick
throws |α| past 1 at once.

So positivity becomes a recursion across prime powers: smooth archimedean evolution, punctuated by arithmetic kicks of known
size. The crux question takes the form: **is there an explicit region of the flow's state, defined without the zeros, that the
archimedean evolution preserves and that every kick of ζ's size and kind preserves, while each fake's kicks break it at the step
that uses the axiom the fake lacks?**

**The honest risk, stated before anything runs.** The Levinson recursion is the Schur algorithm: successive Schur complements.
W2 showed the Schur-complement route is an exact relabelling of POS(L+δ) (W2 Lemma 2; KT-WW1 v2 item 6, T14). The flow adds
something only if there is an invariant stronger than "|α| < 1 at the next step" that is provable from the arithmetic input. If
not, this round writes the crux in new coordinates and says so.

## 2. Tracks

- **K1, literature and derivation (starts now; scores nothing).** READ, with locations: Krein's continual analogues of
  orthogonal polynomials and Krein systems (Denisov's survey on Krein systems; Krein–Langer on screw functions and indefinite
  extensions); de Branges canonical systems and the Krein extension theorem for positive-definite / screw distributions on an
  interval; the ζ-specific literature (Suzuki's screw-function and canonical-system papers on ζ; Lagarias on de Branges spaces
  and ζ; Burnol). Derive, for the Weil distribution in W1's normalisation: (a) the precise statement "window positivity on [−L, L]
  ⇔ the Krein/canonical system exists on [0, 2L] (or [0, L]; fix the convention)"; (b) the jump condition at a point mass in the
  kernel: the transfer matrix across ℓ = log m as an explicit function of Λ(m) m^{−1/2} and the current state; (c) the archimedean
  evolution between kicks (its coefficient function, singularity at ℓ = 0); (d) the number of negative squares when positivity
  fails (Krein–Langer), and whether it counts off-line zeros below a height; (e) the list of natural invariant regions the
  literature offers (e.g. zeros of Szegő/Krein polynomials outside a disk; Schur-function bounds; Carathéodory-class conditions)
  and, for each, whether it is equivalent to the next-step positivity (a relabelling) or strictly stronger. Deliverable:
  K1/theory.md.
- **K0, the stage-0 measurement (after KT-KF1 is in force).** For ζ, the six W1 fakes (TW, EPQ2, Gdiv, H, EP5, DH), χ₅, χ₅odd and
  the pair (L(s, χ₅), DH): the Toeplitz discretisation at several h → 0 with a fixed smooth bump, Verblunsky coefficients α_n(h)
  out to 2L = 3.5 at least, convergence in h, the kicks at log m (their size against Λ_F(m) m^{−1/2}), where |α| reaches 1 against
  W1's certified L*_F, and the margin ∏(1 − |α_k|²) against W1 §10's certified bounds. Float, with Arb certification of the decisive
  numbers. Deliverable: K0/flow.md.
- **K2, candidate invariants (after K0 and K1).** Propose explicit regions R from K1's list or from K0's data, and score each
  against KT-KF1 before any claim.

## 3. KT-KF1 v1 (DRAFT, lead, 2026-10-18; for bb's review, then the user's approval; not in force)

A candidate is (S, R, ℓ₀): a state space S of the flow (fixed convention: K1), an explicit region R ⊂ S, and a base window ℓ₀
(2L₀). It PASSES KT-KF1 iff, in writing and before any claim about ζ, it does items 0–8. Items 2, 6, 8 adopt KT-WW1 v2
(ww1/PLAN.md Addendum 2, md5 ec956c56, as corrected by Addendum 3, md5 78e02a7e) where stated.

0. **Base and reach.** ζ's state at ℓ₀ lies in R, PROVED or CERTIFIED (ℓ₀ ≤ 1, KWin2's proved range, or ℓ₀ ≤ log 2, KWin's).
   The candidate proves that the flow keeps the state in R for all ℓ ≥ ℓ₀, or on a stated finite range (recorded as "window
   extension", not an inductive step), and that "state in R" implies positivity of the window form at that ℓ.
1. **Explicit.** R is cut out by finitely many explicit inequalities on the CURRENT state (no quantifier over future ℓ); every
   constant is explicit.
2. **Non-circular** (KT-WW1 v2 item 2 as amended by Addendum 3): R and every hypothesis are defined, and their needed bounds proved,
   without the zeros and without input of RH strength.
3. **Not a relabelling (T14's analogue).** Neither R nor any hypothesis of a preservation step may be equivalent, given the past,
   to positivity at the next window: in particular R ≠ {states whose future flow stays positive}, and "|α_{n+1}| < 1" is not an
   admissible R. R must carry a quantitative margin that the proof propagates. A preservation step that holds only by a certificate
   per window is banking (KT-WW1 v2 item 6).
4. **Arithmetic used at the kicks, where it can act.** The proof that a kick at ℓ = log m preserves R names the property of Λ_F(m)
   it uses (size / Ramanujan, integrality, Λ(p^k) = Λ(p), prime-power support) and uses it non-vacuously; by KT-CX1 v2 §B
   (cx1/PLAN.md Addendum 1), multiplicativity can act only from ℓ = log 4, prime-power support only from log 6.
5. **The archimedean evolution, by one argument.** Preservation of R between kicks is proved for every ℓ in the range by one
   argument, not by per-window certificates.
6. **Falsification against ζ** (KT-WW1 v2 item 5): the margin R propagates is ≤ W1 §10's certified upper bounds on λ_min at every
   grid point (crossings.md dbdd71d9), and the candidate allows λ_min(L) → 0 (which RH forces: inf margin > 0 is refuted).
7. **Calibration on the flow.** Run on TW, EPQ2, Gdiv, H, EP5, DH (each with its own Γ, conductor and pole data, as in W1), on χ₅,
   χ₅odd and the pair (L(s, χ₅), DH): for each fake, R-invariance FAILS at a kick or evolution step that uses the property that fake
   lacks (KT-CX1 v2 §A membership table), at or before its certified L*_F, shown by a certified or COMPUTED witness; for the
   characters it holds or fails exactly as for ζ. A failure only through the archimedean evolution, for a fake whose defect is
   arithmetic, does not count.
8. **Dedekind / Siegel routing** (KT-WW1 v2 item 7): a mechanism that runs unchanged on L(s, χ_D) or quadratic ζ_K and is uniform
   in D proves GRH for them; it must say so, and how a real zero near 1 is excluded (KT53(b)).

**Calibration (CORE closure rule, quoted verbatim, CORE.md :40–44, md5 b4b316ff):**

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the
> failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real weights;
> BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros (Platt 2016;
> Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a kill test is
> passed by a mechanism that also passes the calibration set.

**Stop rule.** The round stops at its gate, and writes up why, if (a) K0 shows no localised kick structure at ℓ = log m (the
recursion's changes are not concentrated at the kicks), or (b) K1 shows every natural invariant region is a relabelling (item 3)
or banking, or (c) no candidate passes items 0–3 and 7 jointly on paper.

## 4. Gate 0 question

Is there an explicit invariant region R of the Krein layer flow, defined without the zeros, preserved by the archimedean
evolution and by every kick of ζ's kind, that the fakes break at their own axioms, and that passes KT-KF1 and the calibration set?
If not: what does the flow show (the kick map, the margin's evolution, why fakes cross just past (log n₀)/2), and is the
invariant question provably a relabelling?

## Addendum 1 (2026-10-18, lead): KT-KF1 v2, approved by the user

Text follows verbatim from out/KTKF1_v2_in_force.md (md5 2c06229f). It supersedes §1–§4 where they differ; §1–§4 stay as written.

# KT-KF1 v2 (IN FORCE from 2026-10-18, user-approved; appended to PLAN.md as Addendum 1)

Approval record: bb delta-checked the proposal (REVIEW_KTKF1.md 4d281a1f; KF-B8 applied after it). The user approved v2 as drafted
(text as approved: out/KTKF1_v2_as_approved.md) and ruled on the optional stop clause: "Include (d)". Only the two status marks
(this header and the clause (d) label) differ from the approved text.

Amends PLAN.md §1–§4 (file md5 f9bda9f2; snapshot out/PLAN_v1_as_sent.md) on bb's review [auditor's tree]/review_kf1/REVIEW_KTKF1.md
(md5 a8c9f054, then 4d281a1f after bb's delta check; AI review, NOT an operator read-back), items KF-B1–KF-B8 and the wording points,
all accepted (KF-B8 from the delta check; pre-edit copy out/KTKF1_v2_pre_B8.md, e6494b58). PLAN.md §1–§4 stay as
written; where this text differs, it governs. conjecture1_proved = False. PASS says nothing about correctness.

## A. What the record already holds, and what KF-1 adds (KF-B1)

§1's "one object is absent" is true only of the CONTINUUM reconstruction. The Toeplitz/Levinson form is on the record under other
names, and KF-1 cites them:
- W2 §3 S_K, the Krein / Carathéodory–Fejér form on the exactly-Toeplitz B-spline Gram (ww1/W2/hecke_step.md 5902abd8
  :176–186, Table A): "Not a mechanism; the right coordinates for the barrier." Its tolerance law pins each interior atom to a
  relative tolerance τ(L) ≈ m(L+δ)/(weight × overlap), from 1e−4 at L = 0.45 to about 1e−16 at 0.85 (COMPUTED, Legendre class), and
  does not pin an entering atom.
- W2 §3's precision paragraph: the step needs E(u) = 4 sinh(u/2) − Ψ(u) at relative precision 2√(m(L) m_D) ≈ exp(−9.1 L e^{2L});
  the Euler-product inequalities fix E at O(1) relative precision.
- e9's Krein positions filter ([auditor's tree]/krein_filter/KREIN_POSITIONS_FILTER_2026-10-12.md, 866a6eba): in the function-field
  analogue (Carlitz curves), the Krein–Langer number of negative squares of the B_d Schur kernel equals the number of zeros right of
  σ in 30 of 30 cases; "a finite-codimension positive subspace passes the filter only by being the conclusion".
- gate 5 §1.3, the Krein family (gate5/g5_dladder_structures.md).
- Connes–van Suijlekom arXiv 2511.23257 and Connes–Consani arXiv 2006.13771 §6.2 (CITED-READ in W2).

**What KF-1 adds, if anything:** (1) a PROPAGATED invariant (S_K was membership, scored "the conclusion"); (2) continuum
canonical-system coordinates, in which failure of positivity is blow-up of the inverse problem rather than crossing a boundary, so
that an a-priori bound on the Hamiltonian / Krein coefficient preventing blow-up would be a genuine invariant. Whether (2) can hold
at moderate precision is the question K1(f) answers first (§C).

## B. The discretisation (KF-B2, KF-B6, KF-B7)

- **Basis.** h-scaled B-splines of fixed order on the grid h (hodge1's convention, hodge1/B/src/weil_form.py :25,
  :155–190, spline_gram; exactly Toeplitz by translation invariance, real symmetric since W is even and real). Dyadic refinements
  are nested with dense union, so the section λ_min decreases to the window's (Rayleigh–Ritz). The fixed-bump convention of PLAN §1
  is withdrawn: it converges only to a relaxation (the smoothed form W ⋆ φ ⋆ φ̃), whose crossings lie at or above the true L*.
- **Window convention.** n + 1 translates of a basis function supported on [−r, r] fill 2L = nh + 2r. The atom at log m has onset at
  2L = log m and is fully in at 2L = log m + 4r: a kick is smeared over 4r. Resolving consecutive prime-power logs to 2L = 3.5 needs
  r ≲ 0.008.
- **No assumed continuum limit.** "As h → 0 these tend to a continuous coefficient A(ℓ)" is withdrawn. W is not δ + L¹ (log-type
  archimedean singularity at 0, FROM MEMORY in this form; atoms on the prime side), so Krein systems with an accelerant are the wrong
  frame; the h → 0 normalisation is to be derived in K1 in the canonical-system / Krein-string / screw-function frame.
- **Precision.** Float resolves the flow only while the CF tolerance exceeds 1e−16, about to 2L ≈ 1.7 by S_K's law. Beyond 2L ≈ 1.6,
  K0 uses mpmath at ≥ 120 digits with the basis conditioning stated, or stops there; Arb for the decisive numbers.
- **Crossings are not jumps.** m(L) is continuous and decreasing; an atom's effect grows from zero at onset with the overlap. A
  coefficient-driven crossing lies strictly past (log n₀)/2 at an offset set by the excess. §1's "throws |α| past 1 at once" is
  withdrawn; K0 tests an offset-against-excess law. The pattern itself (TW, Gdiv, H) is bb's unproved reading of three points.

## C. K1(f), first (Q3)

K1(f): **the precision law in flow coordinates** — at what relative precision must a kick step know W's data, against S_K's
tolerance law? bb's sketch (not a proof): the flow's state is the Levinson predictor plus the CF radius r_n (the prediction error);
if r_n tracks m(L), the inverse map from data to coefficients has condition number ~1/r_n, any bound proved from data properties
needs the data at relative precision r_n, and that is W2's wall. If instead the continuum coefficient grows only exponentially
while m(L) collapses doubly exponentially, the flow converts the wall into a growth-rate question; that is the one fact that could
open the round. K1 answers K1(f) before anything else, and K0 does not start until it has.

## D. KT-KF1 v2 (the test)

A candidate is (S, R, ℓ₀) with S FIXED as the canonical-system / Verblunsky data on [0, ℓ] in K1's convention, carrying nothing of W
beyond the current window. It PASSES KT-KF1 v2 iff, in writing and before any claim about ζ, it does items 0–8. Items 2, 6, 8 adopt
KT-WW1 v2 (ww1/PLAN.md Addendum 2, md5 ec956c56, as corrected by Addendum 3, md5 78e02a7e) where stated.

0. **Base and reach.** ζ's state at ℓ₀ lies in R, PROVED or CERTIFIED (ℓ₀ ≤ 1, KWin2's proved range, or ℓ₀ ≤ log 2, KWin's). The
   candidate proves that the flow keeps the state in R for all ℓ ≥ ℓ₀, or on a stated finite range (recorded as "window extension",
   not an inductive step), and that "state in R" implies positivity of the window form at that ℓ.
1. **Explicit.** R is cut out by finitely many explicit inequalities on the current state; every constant is an explicit formula
   fixed before K0 runs. A margin function read off ζ's computed α_n is fitted, and is banking.
2. **Non-circular** (KT-WW1 v2 item 2 as amended by Addendum 3): R and every hypothesis are defined, and their needed bounds proved,
   without the zeros and without input of RH strength.
3. **Not a relabelling.** (i) Neither R nor any hypothesis of a preservation step may be equivalent, given the past, to positivity
   at any finite set of future windows (k-step look-ahead is still membership). (ii) Carathéodory–Fejér-interval, Weyl-disk or
   Schur-function membership in any form, and "Krein–Langer κ = 0" in any coordinates, are the conclusion (W2 §3 S_K; krein_filter
   866a6eba), not admissible R. (iii) R carries a quantitative margin that the proof propagates. (iv) An R of the form "positivity at
   the next window with margin m(ℓ)" is WW-1's inductive step in flow coordinates and is scored under KT-WW1 v2 as well, where W2 §3's
   precision paragraph applies. (v) A preservation step that holds only by a certificate per window is banking (KT-WW1 v2 item 6).
4. **Arithmetic at the kicks, where it can act, at the precision it is used (KF-B4).** The proof that a kick at ℓ = log m preserves
   R (i) names the exact property of the kick data it uses — for ζ the exact values Λ(p^k) = log p AND the exact positions log m, not
   open conditions with slack (KF-B8) — (ii) states the relative precision at which it uses each, weight and position, and (iii)
   shows each precision is at or below S_K's tolerance τ at that window (K0 computes τ in the flow basis). A kick lemma whose hypotheses are open conditions with slack above τ is false: moving one
   interior atom's weight by just over τ keeps Λ ≥ 0, prime-power support, the positions and any size bound with slack, and breaks
   positivity at L + δ; moving one atom's position (log m → log m + ε, ε just over the tolerance) keeps every Λ(p^k) = log p exact and
   also breaks it (bb's constructions, sketches; KF-B4, KF-B8). By KT-CX1 v2 §B (cx1/PLAN.md Addendum 1), multiplicativity can act only from
   ℓ = log 4 and prime-power support only from log 6.
5. **The archimedean evolution, by one argument.** Preservation of R between kicks is proved for every ℓ in the range by one
   argument, not by per-window certificates.
6. **Falsification against ζ, like with like (KF-B5).** (a) The lower bound on λ_min(L) that R implies is ≤ W1 §10's certified upper
   bound at every grid point (crossings.md dbdd71d9). (b) R's own margin is ≤ ζ's certified value of the same flow quantity (K0, Arb).
   (c) The candidate allows λ_min(L) → 0, which RH forces (inf margin > 0 is refuted); in flow terms ∏(1 − |α_k|²) → 0, i.e.
   Σ|α_k|² = ∞, is allowed.
7. **Calibration on the flow.** Run on TW, EPQ2, Gdiv, H, EP5, DH (each with its own Γ, conductor and pole data, as in W1), on χ₅,
   χ₅odd and the pair (L(s, χ₅), DH), and on the perturbed-ζ negative controls (one atom's weight moved by just over τ: the atom at 2
   at L = 0.45, at 3 at L = 0.6, at 4 at L = 0.85; and one atom's position moved by just over τ: the atom at 2 at L = 0.45). For each fake, R-invariance FAILS at a kick or evolution step that uses the property
   that fake lacks (KT-CX1 v2 §A membership table), at or before its certified L*_F, shown by a certified or COMPUTED witness; a
   failure only through the archimedean evolution, for a fake whose defect is arithmetic, does not count. χ₅ and χ₅odd are positive
   at every computed window, so R must HOLD for them wherever it holds for ζ. The pair shares the archimedean evolution and differs
   only in kicks, so R must fail for DH at a kick step, not an evolution step. Each perturbed-ζ control must fail R at the kick step
   that uses the exact identity the perturbation breaks.
8. **Dedekind / Siegel routing** (KT-WW1 v2 item 7): a mechanism that runs unchanged on L(s, χ_D) or quadratic ζ_K and is uniform in
   D proves GRH for them; it must say so, and how a real zero near 1 is excluded (KT53(b)).

**Calibration.** CORE closure rule, quoted verbatim in PLAN.md §3 (CORE.md :40–44, md5 b4b316ff); unchanged.

**Stop rule.** The round stops at its gate, and writes up why, if (a) K0 shows no localised kick structure at ℓ = log m, or (b) K1
shows every natural invariant region is a relabelling (item 3) or banking, or (c) no candidate passes items 0–4 and 7 jointly on
paper. **[Clause (d), bb's proposal, INCLUDED by the user, 2026-10-18:]** or (d) K1 shows the flow's radius tracks m(L) (S_K's
tolerance law), so that every kick step needs W's data at relative precision below the CF tolerance (W2 §3): then the round is S_K
restated.

**Gate 0 question.** Is there an explicit invariant region R of the Krein layer flow, defined without the zeros, preserved by the
archimedean evolution and by every kick of ζ's kind at a stated precision at or below τ, that the fakes and the perturbed-ζ controls
break at their own defects, and that passes KT-KF1 v2 and the calibration set? If not: what is the precision law in flow
coordinates (K1(f)), what does the flow show, and is the invariant question provably S_K restated?

## E. Track order (replacing PLAN §2's order)

K1 continues and answers K1(f) first. K0 starts only after KT-KF1 v2 is in force AND K1(f) is answered; if clause (b) or (d) has
fired by then, K0 runs only as far as needed to document it. K2 after K0 and K1.
