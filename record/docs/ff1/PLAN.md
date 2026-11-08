# FF-1: the function-field route, Bombieri–Stepanov over Spec Z (lead, session e4, opened 2026-10-17)

Opened on the user's word, 2026-10-17: "Make one focused bet, the function-field route. Take the Bombieri–Stepanov proof
of RH for curves and pin down exactly which step needs positivity. Then try to build its analogue for the integers. Our Q2
memo says the missing piece there is a Riemann–Roch theorem that works scale by scale." and "Fix the kill test before
starting. The candidate must reproduce Weil's theorem for curves. It must also fail on the Davenport–Heilbronn fake at a
named step, which is our calibration rule. If it can't do both, we stop early and write up why."

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH unless the gate says so, and the
default verdict is NO (CORE.md closure rule).

## Where we start (do not redo; cite)

- [auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md (e9 session): the BS ingredient table over Z and the genus window,
  with its CORRECTION (:82–89, from the geometry session's g5-genus): any g(x) = e^{o(log x)} already implies RH; for ζ the
  degree and the genus grow together (nullity/degree = 1/(2L)); a BS transcription needs **(i) a Riemann–Roch whose degree
  is separate from the scale, (ii) a Frobenius vanishing lemma, (iii) a fixed-genus tower**, and "none of these exists
  over Z".
- [auditor's tree]/q2_funcfield/FUNCFIELD_FILTER_2026-10-12.md: the positions filter (a candidate sign must depend on
  eigenvalue POSITIONS, not counts) and the location of the sign (the q-Frobenius graph = degree-averaged Hecke =
  R_{>0} scaling).
- gate5/g5_genus_window.md (verdict NONE, revised PARTIAL): zero-derived genera are circular.
- gate6/g6_transport.md and [auditor's tree]/rr_square/: Weil's square route; "Conjecture RR-square"; its
  Lean form (hodge_index, countermodel, collapse, hodge_index_of_domain); Grothendieck's n → ∞ at a fixed window gives a
  degree separate from the scale, so the genus obstruction blocks the BS route but NOT RR-square.
- CORE.md v2026-10-15.11 (gates quote it verbatim) and KT_INDEX.md v.7 (KT1–KT64).
- math-inc/RiemannHypothesisCurves (Lean, BS for hyperelliptic curves): NO licence. Cite only, never vendor or copy.

So FF-1 is not a first attempt. It re-attacks the three named missing ingredients head on, keeps RR-square as the
comparison, and stops early if the kill test says so.

## The kill test (FIXED before any track starts; provisional label KT-FF1, number KT65 at closure)

A mechanism M, i.e. a proposed transcription of the Bombieri–Stepanov argument (or any Riemann–Roch-plus-Frobenius
argument) from curves over F_q to Spec Z, PASSES KT-FF1 iff it does all five of the following, in writing, before any
claim about ζ:

1. **Curves (reproduce Weil).** Specialised to a smooth projective curve X/F_q of genus g, M yields Weil's bound through
   its own steps: |N_1 − q − 1| ≤ 2g√q, or at least BS's |N_1 − q − 1| ≤ (2g+1)√q for q a square > (g+1)^4 together with
   the amplification to Weil's bound. The step at which positivity enters is NAMED (expected: an effective divisor has
   non-negative degree, i.e. a non-zero function with at most m poles has at most m zeros counted with multiplicity; A
   confirms or corrects this). Checked numerically on the harness curves: P^1, an elliptic curve, the genus-2 curve G2F5
   (y^2 = x^5 + x^3 + 3x + 2 over F_5), and a Carlitz curve X_P.
2. **Davenport–Heilbronn (fail at a named step).** Run on DH (off-line zeros, e.g. 0.8085 + 85.70i, certified in
   external/berzai_dh/) and on EP5, M must FAIL, and the failing step must be named. That step must use the
   Euler product, the axiom DH and EP5 break. A failure at a step that DH satisfies (functional equation, continuation,
   growth) means M is blind to the axiom that matters (KT54); a mechanism that does not fail on DH would prove a false
   bound for DH and is refuted outright.
3. **Positions.** M's sign or inequality depends on zero (eigenvalue) positions, not only on counts (Q2 standing filter;
   a counting identity passes nothing).
4. **Non-circular genus.** Every dimension or genus M uses is defined without reference to the zeros of ζ (the g5
   correction: a genus computed from the zeros is the target, not an input).
5. **Degree separate from scale.** M has a degree (or an amplification parameter) that grows independently of the scale
   x at which ψ(x) is bounded, so that BS's amplification step has something to amplify (the g5 obstruction). Without it
   M is the route already blocked on 2026-10-12.

PASS = all five. Each item is checked by the track that owns it (A: item 1's positivity step; C: items 1 and 2
numerically; B: items 3–5 on paper; D: item 5 against RR-square). A mechanism that fails any item is recorded with the
failing item named. **Stop rule:** if, at the first gate, no candidate mechanism passes items 4 and 5 on paper, the round
stops and writes up why (the user's "If it can't do both, we stop early and write up why").

Changes to this section after 2026-10-17 are made only by a dated addendum below it, never by editing it; the md5 of this
file at opening is recorded in the lead's notes.

## Tracks (one agent each; memos under ff1/<X>/)

- **A (anatomy: where BS uses positivity).** Write the Bombieri–Stepanov proof for a smooth projective curve over F_q
  as a numbered dependency graph, every step labelled by what it uses: Riemann–Roch (which direction: the lower bound
  l(D) ≥ deg D + 1 − g, or the exact form), the Frobenius / p-th-power derivative vanishing, the degree of a principal
  divisor being zero, effective-divisor positivity, the amplification over F_{q^m}, the covering trick for the lower
  bound. Name exactly the step(s) where positivity enters, and say for each whether it is (a) a dimension count,
  (b) "effective ⇒ deg ≥ 0", or (c) something else. Then run the argument concretely for small q on the harness curves
  (an explicit auxiliary function of the BS shape, its pole order and its vanishing order at the rational points),
  COMPUTED, and confirm the bound. Sources: Bombieri, Séminaire Bourbaki 430 (1973/74); Stepanov; Iwaniec–Kowalski
  ch. 11; Schmidt's book; mark what is READ. Deliverable A/anatomy.md, scripts under A/out/.
- **B (the three missing ingredients over Z).** For each of (i) degree separate from scale, (ii) a Frobenius
  high-order vanishing lemma, (iii) a fixed-genus tower: list every candidate structure in the literature and say
  PRESENT / PARTIAL / ABSENT with the source READ: Connes–Consani (scaling site, Riemann–Roch on Spec Z-bar and on the
  periodic orbits, characteristic-one Frobenius, arXiv:1805.10501, 2205.01391, 1603.03191 and later), Arakelov
  effectivity (van der Geer–Schoof h^0, Borisov, Gillet–Soulé), Deninger's foliated dynamical systems, F_1 approaches
  (Haran, Durov, Lorscheid) where they claim an RR. Then the synthesis: does any one construction supply all three at
  once; if two, which third is missing; run KT-FF1 items 3–5 on paper on each candidate. Deliverable B/ingredients.md.
- **C (calibration harness, Telperion numbers).** Build the numerical harness KT-FF1 needs. Curves: point counts N_n
  for P^1, an elliptic curve over F_5 or F_7, G2F5, a Carlitz curve X_P (reuse [auditor's tree]/q2_funcfield/carlitz.py);
  check Weil and the BS bound at several q, including the regime q > (g+1)^4; zeros of the zeta function on the circle.
  Fakes: for DH and EP5, the transcribed BS conclusion |ψ_F(x) − x| ≤ (2g + 1)√x fails for any g = e^{o(log x)}, because
  of the off-line zeros; compute ψ_DH(x) − x (or the smoothed version the explicit formula controls) far enough to see
  the x^β growth with β ≈ 0.8085 and give the x at which each g in a table first fails. Name, from the fakes dictionary
  (wall6/Q1/dictionary.md, fakes_library in telperion/), the axiom each fake breaks.
  COMPUTED unless certified; say which. Deliverable C/harness.md + C/out/*.json + scripts.
- **D (RR-square comparison).** Read gate6/g6_transport.md and [auditor's tree]/rr_square/ (memo and Lean).
  Answer: which of the three missing BS ingredients does the RR-square setting supply (gate 6: Grothendieck's n → ∞ at a
  fixed window gives (i)); does a BS-style argument inside RR-square's setting need anything RR-square lacks; is the BS
  route strictly weaker, strictly different, or the same bet as RR-square; and what is the smallest statement whose proof
  would move either route (for RR-square the known answer is "a construction, never an exists-Prop", the collapse lemma).
  Run KT-FF1 item 5 against RR-square. Read-only on [local path] auditor's tree and [Arda checkout]. Deliverable D/compare.md.

## Rules for every agent

- conjecture1_proved = False. Label every claim PROVED / COMPUTED / CITED-READ (you read the source) / CITED-ABS /
  FROM MEMORY. Never present a conditional as proved. Numbers final before they go in a memo.
- Read first: this file; CORE.md; the "Where we start" files your track names.
- Calibration discipline (CORE closure rule): every mechanism is run, at least on paper, on DH, EP5, TW, G, N8/ζ_A,
  BDR-deletion and PT2, and fails on each at exactly the axiom that fake breaks, with the failing step named.
- No pushes to any git remote; no edits under [Arda checkouts] worktrees, [local path] auditor's tree, [Arda checkout] or the missions
  registry; no Lean builds unless the lead asks (write statements and stop). Scripts and outputs under your track's
  out/. Papers via arxiv.org / doi.org; mark what you read. math-inc/RiemannHypothesisCurves: cite only.
- Revisions after submission: copy the memo to out/<memo>_pre_<edit>.md before each edit and report the new md5.
- Finish with a one-screen summary to the lead and stop. Do not open new tracks.

## Closure

bb (Riemann Auditor) reviews each memo; the gate is ff1/gates/gate0.md and quotes CORE.md verbatim. Verdict NO
unless a mechanism passes KT-FF1 and the calibration set. If the stop rule fires, the gate is a written negative: which
item failed for which candidate, and why, in a form fit for the obstruction paper.

## Addendum 1 (2026-10-17, lead): the geometry session's work is ours

The user, 2026-10-17: "the geometry session that did the October 12 genus and RR-square work is not running anymore and
has been closed you may take over it's work". So the 2026-10-12 agreement to message that session before steps on
RR-square ground lapses, and FF-1 owns the g5 / g6 / RR-square threads (gate5/, gate6/,
ASSESSMENT_RH_2026-10-12.md §10, and the RR-square island [auditor's tree]/rr_square/, which the e9 session
built on that session's design). Working rule: those files are kept as the historical record. Agents still write new work
under ff1/<X>/; any change to an inherited file is made only by a dated addendum with a pre-edit copy, and only
by the lead or on the lead's instruction. The kill-test section above is unchanged by this addendum.

## Addendum 2 (2026-10-17, lead): scope of Addendum 1, corrected

Addendum 1 listed the inherited files too narrowly in one place and too widely in another (bb, review of D rev 2).
- **The geometry session's tree is all of [Arda checkout]** (gates gate0–gate12 and ASSESSMENT_RH_2026-10-12.md), not only
  gate5, gate6 and §10. That includes gate8/g8_cc_square.md. All of it is inherited under Addendum 1's
  working rule.
- **[local path] auditor's tree is NOT inherited.** rr_square/ (the RR-square memo and Lean island), lemma_s/ (Lemma S steps 0–1),
  bs_template/ and q2_funcfield/ are the e9 session's work; e9 built on the geometry session's designs, but the user's
  handover named the geometry session only. Addendum 1 was wrong to list [auditor's tree]/rr_square/. Those files stay
  read-only. Proposed corrections to them go into ff1/ERRATA_INHERITED.md (our own record, citing file:line),
  never into e9's files, unless the user extends the handover to e9.
The kill-test section is unchanged by this addendum.

## Addendum 3 (2026-10-17, lead): the e9 session's work is ours too

The user, 2026-10-17: "the e9 session is also closed. Take over its work". So [local path] auditor's tree is now inherited under
Addendum 1's working rule, like [Arda checkout]: kept as the historical record; agents still write new work under
ff1/<X>/; changes to an inherited file only by the lead or on the lead's instruction, by a dated addendum with a
pre-edit copy. This covers rr_square/ (memo + Lean island), lemma_s/ (Lemma S steps 0–1, which e9 had been assigned),
bs_template/, q2_funcfield/, weighted_genus/, krein_filter/ and the rest of e9's research directories. It does NOT cover
bb's review directories under [auditor's tree]/review_* (bb, the Riemann Auditor, is live and works there): those remain
bb's. Addendum 2's ERRATA_INHERITED.md route for e9 files is withdrawn; corrections to them now go in as dated addenda,
after bb's review. The kill-test section is unchanged by this addendum.

## Addendum 4 (2026-10-17, lead): track E, Lemma Z over Z

Opened on the user's "Take the next step", after track A (anatomy.md b7e1a84e) named the single positivity step of BS as
Lemma Z (S8: ψ ∈ L(D), D effective, vanishing orders n_P on Z ⇒ Σ n_P ≤ deg D) and track B (ingredients.md 7c3e9748)
located the failure over Z at Frobenius, not at positivity. The lead's conjecture to test, labelled CONJECTURED until E
reports: over Spec Z-bar, Lemma Z is the Arakelov size inequality "a non-zero integer (or integer polynomial value, or
integral) divisible by N has absolute value ≥ N", i.e. the integrality step of Gelfond–Schnirelman; so a BS transcription
to Z that keeps Lemma Z and loses Frobenius (S4–S7, S11) is an integrality-only mechanism, and CORE.md :26–29 caps the
one-variable method at ψ(x) ≥ c x with c ≤ 0.86441 (theorem), with the many-variable reach OPEN.
- **E (Lemma Z over Z).** (1) State and prove Lemma Z for Arakelov divisors on Spec Z-bar (and for the several-variable
  setting of integer polynomials on [0,1]^k if natural), PROVED. (2) Write the BS skeleton S1–S11 over Z with Frobenius
  removed and decide, step by step, whether what remains is the Gelfond–Schnirelman / Chebyshev–Nair argument (auxiliary
  integer polynomial, size bound, denominator lcm(1..n) = e^{ψ(n)}), or something strictly stronger. (3) If it is GS:
  apply CORE's cap (Pritsker 2005 Thm 3.1, Sanna 2017; WALL-7 track I, wall7/I/integrality.md) and say exactly
  which BS step would have to be supplied to escape it (expected: S5/S7 twin + Frobenius vanishing, and S11 amplification).
  (4) If it is not GS, say what extra it uses and run KT-FF1 items 3–5 on it. (5) Calibration: run the result on
  BDR-deletion and PT2 (GS fails there because it uses the full integer support, CORE/KT55) and on DH. Deliverable
  E/lemma_z.md. The kill-test section is unchanged by this addendum.

## Addendum 5 (2026-10-17, lead): KT-FF1 v2, approved by the user

The user approved this amendment on 2026-10-17 ("Approve as drafted"), after seeing bb's review
[auditor's tree]/review_ff1/REVIEW_KTFF1.md (md5 62f2ee00). It supersedes the kill-test section above (:32–63, section md5
52b37c0d2407d00ec0c4184a935a409e), which stays as written. Pin this addendum by its own section md5, recorded in the lead's
notes. Text follows, from KTFF1_v2_PROPOSED.md (header line adjusted: now IN FORCE).

### KT-FF1 v2 (IN FORCE from 2026-10-17, user-approved)

Amends the kill test at ff1/PLAN.md :32–63 (section md5 52b37c0d2407d00ec0c4184a935a409e, unchanged since opening),
on bb's review [auditor's tree]/review_ff1/REVIEW_KTFF1.md (md5 62f2ee00; AI review, NOT an operator read-back), binding items
K1–K12, all accepted. Once approved it is appended to PLAN.md as Addendum 5, and the original section stays as written above
it. conjecture1_proved = False. PASS says nothing about correctness.

### The test

A mechanism M (a transcription of Bombieri–Stepanov, or any Riemann–Roch-plus-Frobenius argument, from curves over F_q to
Spec Z) PASSES KT-FF1 iff, in writing and before any run on ζ, it does items 0–6.

0. **Conclusion for ζ (new, K5).** M states its conclusion for ζ as an explicit inequality, one- or two-sided, with its
   genus function g(x) explicit. The inequality must be consistent with Littlewood's Ω± and with Büthe's |ψ − x| ≤ 0.94√x
   up to 10^19. Its content is recorded: RH-strength if g = e^{o(log x)}; a zero-free half-plane Re s > θ if
   g = x^{θ−1/2+o(1)}. An output with no zero-free half-plane with θ < 1 has no RH content and cannot PASS.
1. **Curves: reproduce Weil (K2, K3).** Specialised to a smooth projective curve X/F_q of genus g, M reproduces, through its
   own steps:
   - Stepanov's upper bound N_1 < q + (2g+1)√q + 1 for q an even power of p with q > (g+1)^4;
   - a lower bound, either Bombieri's Galois-cover argument over P^1 (cover-dependent constant) or a substitute that
     excludes a real eigenvalue with α² > q;
   - the amplification over F_{q^m}, with constants uniform along an arithmetic progression of degrees;
   - the functional equation, only if |α| = √q (equality) is claimed.
   Every positivity use is named. Bombieri 430 has three: the independence lemma (L(−x_0) = 0), the target upper bound plus
   the product formula in the dimension count, and the final zeros = poles count.
   **Negative control:** specialised to function fields, M FAILS on the FF fake (dictionary :365, :455–480;
   P = 1 − 2T + 9T² − 6T³ + 9T⁴, q = 3, |α| = 2.6145 > √3) at a named step that uses the curve itself (Riemann–Roch spaces on
   X, or Frobenius as an endomorphism of X). It must not fail at a property the fake satisfies (rationality, functional
   equation, n_d ≥ 0, the poles at 1 and 1/q). Witness: N_8 = 8964 > 6967.
   Checked in each curve's BS regime field: E over F_25 or F_49, G2F5 over F_625, Carlitz X_P with (q, d) = (3, 2) over
   F_729. P^1 is a sanity check only.
2. **Fakes: fail at a named step that uses the Euler product (K6, K7).** Run on DH, EP5 and EPQ2.
   - **What "fail" means.** The failing step is the FIRST step whose statement is false for the fake, or whose construction
     is undefined, with all its premises true for the fake. That step's own inference must use the Euler product (CORE
     :40–41). It is shown by a certified or COMPUTED witness, or by a PROVED or CITED-READ argument.
   - **"Undefined."** If M's first step takes non-negative integer local data, M is undefined on DH and EP5. Such a failure
     counts only if M is also run on G, as follows.
   - **G control.** G has an Euler product over the actual primes, positive integer weights and a Γ_R functional equation,
     and breaks only the single pole and Ramanujan. M must be DEFINED on G and fail at a step that uses the single pole or
     Ramanujan, not at a step G satisfies.
   - "Uses the Euler product" includes its consequences, which must be named when used: prime-power support, Λ_F ≥ 0,
     integrality, Ramanujan.
   - On a ψ-bound route, DH must fail at the upper-bound (Stepanov) step, not at a Landau-type step (bb N4).
   - A numerical failure of M's conclusion on DH or EP5 is automatic and names no step. The quantity is ψ_F(y) − r_F·y, with
     r_DH = 0 and r_EP5 = 1 (K12).
3. **Same-count pairs, replacing "positions" (K9).** M has a named step whose truth value, or whose definedness, differs
   between the members of each pair: (a genus-2 curve over F_3, the FF fake), and (L(s, χ_5), DH).
4. **Non-circular parameters (K10).** M EXHIBITS every dimension, genus, degree and scale parameter it uses. A parameter is
   circular if its definition, or the proof of the bound M needs on it, uses the zeros of ζ or a prime-side quantity whose
   required bound is itself of RH strength. Example: g(x) := max(0, (|ψ(x) − x|/√x − 1)/2) makes the BS bound true by
   construction, and is e^{o(log x)} iff RH. Explicit-formula identities evaluable unconditionally on both sides are NOT
   circular under item 4; they fail item 3 instead.
5. **Degree and genus along the scales (K4; replaces old item 5).** "Scale" means the x at which M bounds ψ(x).
   - 5a. M has a Riemann–Roch valid at every divisor degree at each fixed scale x, with the degree not tied to x.
   - 5b. Along M's scales, the genus g(x) is unbounded (Littlewood) and e^{o(log x)}. Both properties are PROVED without the
     zeros or any RH-strength input, or are marked as the open target.
   A Riemann–Roch with no scale x fails item 5. A BS-type candidate that lacks item 5 FAILS item 5, with the item named; it
   is not "out of scope".
6. **Dedekind / Siegel routing (new, K8).** Before the ζ run, M declares in KT60's vocabulary what it concludes about a real
   zero of L(s, χ_D) when fed ζ_K. Either it names its d = 1 step (KT53(a)), or it exhibits an effective Siegel-excluding step
   (KT53(b)). Its run on quadratic ζ_K agrees with the verified zeros (Platt 2016; Watkins 2004; Lu–Zaman–Zhao 2026). KT58
   applies to its integrality inputs. The hypothesis scope is QRH(0.6) for ζ only.

**Calibration, "kills no theorem" (bb N2).** Run on BS itself for curves, and on Weil's Hodge-index proof, every
function-field item must pass. The lead records this run at the gate.

**Ownership (K11).** For each candidate, items 0–6 are run on paper by track B or a named owner, and numerically by track C
only where M is algorithmic. "On paper" applies to every item the stop rule tests.

**RR-square (K4).** RR-square does not bound ψ at a scale. It is the round's comparison, not a KT-FF1 candidate. Track D
records it as "has the 5a shape (n free at a fixed window, PROVED as a statement about the argument); 5b does not apply; not a
KT-FF1 candidate".

### Stop rules (K1)

- **The user's condition.** The round stops at the first gate if no candidate passes items 1 and 2 on paper. The user's
  words: "The candidate must reproduce Weil's theorem for curves. It must also fail on the Davenport–Heilbronn fake at a
  named step ... If it can't do both, we stop early and write up why." Item 2's EP5 clause and its Euler-product demand come
  from "our calibration rule", i.e. CORE :40–41.
- **The lead's screen, kept and labelled as the lead's addition.** The round also stops if no candidate passes items 4 and 5
  on paper.

### Closure rule, quoted (K8; replaces the paraphrase at PLAN :103–104)

CORE.md :40–44, verbatim (v2026-10-15.11, md5 263fc7da):

> A mechanism "passes the calibration set" iff (i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with
> the failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation; G: single pole + Ramanujan; N8/ζ_A: real
> weights; BDR-deletion, PT2: no FE / support), and (ii) run on the quadratic ζ_K it is consistent with the verified zeros
> (Platt 2016; Watkins 2004; Lu–Zaman–Zhao 2026). An empty calibration set is never "passed". A gate's verdict is NO unless a
> kill test is passed by a mechanism that also passes the calibration set.

### Re-reads triggered

Memos reviewed against the original text are re-read against the amended items: B's verdicts on items 3 and 5, D's on items
2 and 5, and track E's brief, which must cover all three positivity uses (already sent to E).

## Addendum 6 (2026-10-17, lead): KT-FF1 v2 errata E1, E2, approved by the user

The user approved both errata on 2026-10-17 ("Apply both"), from bb's record of KT-FF1 v2
([auditor's tree]/review_ff1/REVIEW_KTFF1.md, final section, file md5 acb8249a; AI review, NOT an operator read-back). Addendum 5
stays as written; these two corrections override it where they differ.

- **E1 (item 2, "uses the Euler product").** Read: an Euler product over the actual primes with non-negative integer local
  data (CORE.md :12–14), and its consequences prime-power support, Λ_F ≥ 0 and integrality. **Ramanujan is NOT a consequence
  of the Euler product.** It is G's separate axiom (CORE :41), and G has an Euler product. A DH or EP5 failure at a
  Ramanujan step does not satisfy item 2.
- **E2 (the "kills no theorem" calibration).** On BS for curves, and on Weil's Hodge-index proof, the calibration runs these
  items: 1; 2 in its function-field reading (the FF fake control); 3 on the curve pair (a genus-2 curve over F_3, the FF
  fake); 4; and 5a. Item 5b's curve form is "genus fixed along the constant-field tower F_{q^m}", which is what BS's
  amplification uses. Items 0 and 6, and 5b's Littlewood clause (g unbounded), apply over Z only.
- Citation for item 0: Büthe, Math. Comp. 87 (2018), arXiv:1511.02032 (|ψ(t) − t| ≤ 0.94√t for 11 < t ≤ 10^19).

## Addendum 7 (2026-10-17, lead): note on "Where we start" and track D (REVIEW_D §8 row 3)

Applies to the gate-6 / RR-square bullet above (:23–25) and to track D's brief (:92–93). The kill-test section is unchanged.
"gives a degree separate from the scale" / "gives (i)" is a statement about the shape of Grothendieck's argument
(g6_transport.md:183–189, "PROVED as a statement about the argument"). The Riemann–Roch axiom `rr` is a hypothesis: no square
constructed without the zeros is known to satisfy it; the models `collapse` provides under RH are circular
(RR_SQUARE_STATEMENT:57–61; PFConverseD.lean:148–150). Under KT-FF1 v2, RR-square "has the 5a shape; 5b does not apply; not a
KT-FF1 candidate".
