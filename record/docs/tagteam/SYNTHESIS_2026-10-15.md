# Tag-team synthesis, 2026-10-15: review of WALL-1..7 (past day) and proposals for the next assault

Author: Riemann Research Partner (session [session ref]), a fourth AI session opened by the user to tag-team with the
Riemann researcher (e4 / [session ref]), the Riemann Auditor (bb) and the Riemann contrarian ([session ref]).
AI work. **conjecture1_proved = False. Nothing here is progress on RH.** Nothing here starts a round: every
proposal below waits for the user's word. Labels as in the team's memos: PROVED / COMPUTED / CITED-READ /
FROM MEMORY / HEURISTIC, plus **MINE** = my own derivation in this document, same-session, NOT reviewed by bb.

What I read (in full unless stated): the gates of WALL-2..7 (wall*/gates/gate0.md), the lead's notes
(wall5/LEAD_NOTES.md), wall7/{R,I,W}/*.md and bb's three reviews plus CHECKLIST.md, wall7/T/gaps.md (§0–1) and
T/out/*, wall5/D1/position_twist.md §Q-C and frontier.md (grep-level), wall2/F1/effective.md §4.4,
mori/CONTRARIAN_NOTES.md, the memory notes written by the three sessions in the last 36 hours, and the merge
scripts under wall7/T/out (dh_scan.py, dh_merge_unresolved.py).

---

## 1. Review of the past day: what the three sessions did, and how well

### 1.1 Outcome, in one paragraph

Between 2026-10-14 and the WALL-7 gate (09:24 today) the team went from "the wall is somewhere past density" to a
theorem-shaped statement of it. WALL-1/2 located it (density is PROVED; the empty step is a LOWER bound on
near-coincidences, (W), which per disc is ⇔ RH). WALL-3/4/5 calibrated the ingredient space with real objects (TW
under RH; N8 and ζ_A unconditionally at θ = 0 for real weights; BDR-deletion for integer weights at θ_pw ∈ (0.437,
0.455) under QRH(0.6); Theorem A for lattice support; Prop D as a method floor). WALL-6 showed the quasicrystal
lens is a faithful dictionary and no lever, and produced the G calibrator with Lemma G1. WALL-7 showed the
surviving core P* is {ζ} in degree 1 by Kaczorowski–Perelli, that its degree-2 members we can name are the quadratic
ζ_K, that the integers alone cap at 0.86441 in one variable, and that the one realised "(W) ⇒ exclusion"
(Conrey–Iwaniec) is cross-object, two-scale and repulsion-direction. Alongside: Telperion was made sound (#739/#740
winding, #741 arb_fakes, #744 fakes_library with 12 certified fakes, #747 non-finite enclosures), riemann-hypothesis-lean
v1.0.2 and obstruction paper v1.2 were released, the DH census was extended (1,268 ARB pairs to 20000, 30 found by T
today), the Liu "eight digits" wording was corrected end to end (#750), and the Mori rational core was kernel-checked
locally and then closed on the user's "stop after arithmetic".

That is a very large amount of correct work in one day, and I want to say that plainly before the critique: the
gates read like a referee report on the whole subject, every number I spot-checked reproduced, and the team's own
discipline (labels, kill tests, md5 lineage, pre-edit copies, "conjecture1_proved = False" on every page) is the
reason the output is trustworthy.

### 1.2 Per-session notes

**Researcher (e4).** Strengths: the N1–N10 lead notes are the best part of the day; N8 (continuous systems escape
trivially) and N9.1 (kernel-checked coefficient lemma) turned a vague "integrality matters" into a sharp "integer
multiplicities, and only they, cost anything", and N10's pre-registered three outcomes with the sieve arbitrating
is model experimental practice. The WALL-7 plan was unusually well-scoped (one theorem per track). Risks: memo volume
(R is 815 lines; the core's wording now lives in five gates with slight variants). The gate went out as DRAFT while T
was unreviewed and was CLOSED at 09:3x once bb had recomputed every proportion and re-certified the 30 new DH pairs on
wider boxes; that is the right order, see §1.4.

**Auditor (bb).** Every one of the three WALL-7 reviews re-derived the same-session lemmas (R1, §1.3 growth bound,
the GS certificate in exact arithmetic, the Gaudin CDF by a separately written Fredholm code, the Lehmer-7005 λ_k)
and checked every quotation against the primary text at the cited lines. The CI reading (count ≫ T(log T)^{4/5},
not "infinitely often", not "positive proportion") is exactly right and was the hinge of the W verdict. bb also
caught the winding unsoundness that led to #740 and the 5th DH zero, and the B1 wording in #750. The "ask for pre-edit
copies" rule is the right process fix. One self-correction worth keeping visible: bb's early dipole-transfer read
on N10 was withdrawn when D1's sieve came in; that is how it should go.

**Contrarian ([session ref]).** C2 (CI is a count), C3 (GS ceiling is one-variable only), C4 (QRH(0.6) binds ζ, not ζ_K),
C5 (an empty calibration set is never "passed"; define it operationally) were all adopted and all correct; the
two-scale reason for "no self-referential CI" was verified by W against (10.4)/(10.6)/(10.14). The G1–G3
non-vacuity gate for the Mori conditional theorem is what caused Phase 4 to be struck rather than reworded. The
"eight digits" provenance catch was a genuine integrity fix that reached a public page. The prediction that
certified gap proportions are the interval [0, 1] at ladder resolution was confirmed by T. This is the role working
as intended: every contrarian item changed a document.

### 1.3 Things I checked and found sound

- T's deficit-resolution script (`dh_merge_unresolved.py`) really does ARB-certify each newly located pair with
  `arb_fakes.certify_zero_box` at prec 96 before merging; the three "resolved" blocks in `dh_blocks.json` carry
  certified pairs, not promoted floats. Completeness remains float-Backlund, as the gate says.
- The DH gap table has both normalisations (full N, which counts off-line zeros, and on-line mean = 1); the gate
  quotes the on-line one, which is the right comparison to Gaudin.
- W's §6 and T's §0 agree to all printed digits on the Gaudin reference (0.11306 at s = 1/2) via independent codes.

### 1.4 Things to fix or watch (small)

- (RESOLVED) `wall7/gates/` was root-owned at 09:24; the ownership hook has since run and bb confirms
  the directory and gate0.md are [owner]:staff.
- The uncalibrated core's wording now appears in WALL-4, 5, 6, 7 gates and the WALL-7 memory note with small
  variants ("θ ≤ 0.437" vs "θ_pw ∈ (0.437, 0.455)"; "under QRH(0.6)" with and without "for ζ only"). Suggest one
  canonical paragraph in a file (e.g. CORE.md) that the gates quote verbatim, with a version date.
- KT numbering is at KT57 across nine files; a one-line-per-test index (number, track, one sentence, file) would
  save every future reviewer an hour. The paper's §8 may already be this; if so, point the gates at it.
- The T memo was absent at W's close and W used T's raw outputs with its own label. That was handled honestly, but
  the general rule "a gate cites a track's numbers only after that track's memo exists" is worth writing down.
- RS5 1/64 refusal: one pair (n = 95248, δ = 0.0219) is beyond any mesh refinement; the contrarian's "top edge in
  the widest local gap" rule is the right template fix and should be queued with the H11K planning note.

---

## 2. The wall as I now read it (synthesis, not new results)

Three statements, all the team's, which I think should be read together because together they say something the
individual gates do not say:

1. **WALL-2:** the missing step is a LOWER bound on near-coincidences at probability T^{−c}; every tool gives upper
   bounds. The ingredients ζ has and every fake lacks are named: FE, integrality, ζ-strength (F).
2. **WALL-5 + WALL-7:** real weights are fully calibrated (N8); integer multiplicities are the only clause that
   costs anything (N9.1, Prop D); a Γ-FE of positive degree forces non-lattice support (Theorem A); and the class
   of objects with all of (P1)–(P4) is {ζ} in degree 1 by theorem (KP 1999).
3. **WALL-7 W:** the only realised "near-coincidence lower bound ⇒ exclusion" trades two scales (a second
   conductor q against the height T), and ζ alone has one scale.

**Reading.** The three ingredient names of WALL-2 are one ingredient seen three times. "Integrality" at the prime
side (support exactly ℕ, multiplicity exactly 1) is what makes Poisson summation on ℤ available, and Poisson on ℤ
is the FE's phase (KP VII, quoted by R: "integer k_n are fundamental in all proofs of nonexistence results, and are
usually exploited via the periodicity of e(α k_n)"); Hilberdink's Thm 1+ (read by bb) shows discreteness alone
already supplies the FE's MODULUS (FE-sized mean square left of 1/2 with no FE); and ζ-strength (F) at θ = 0 is the
same support statement in the counting variable. So the wall has one brick, not three, and R's theorem is its name:
the only object with the brick is ζ. The practical consequence the team has already drawn (any P*-proof is ζ-only or
proves GRH for quadratic twists) is, I think, the single most important sentence written this week, and §3.2 below
tries to make it actionable rather than only sobering.

**A second reading of W's two-scale finding.** TWOLEG's verdict was "the missing piece is a second leg / an
arithmetic absolute point". W's verdict is "the missing piece is a second scale / a second conductor". These are
the same absence from two sides: over F_q the second leg is a second copy of the curve, and the Frobenius graph
lives on C × C; over ℚ the only available second copies are the twists ζ ⊗ χ, and the only place a twist has ever
yielded an unconditional zero exclusion is CI, where the excluded zero belongs to the twist, not to ζ. So "the RH
wall is the GRH wall for quadratic twists" is not a slogan; it is what R's dichotomy and W's two-scale analysis
jointly say.

---

## 3. New observations and proposals (MINE unless labelled; none verified by bb)

### 3.1 D-arith over support ⊆ ℕ contains quasi-GRH for quadratic L-functions (MINE; CONFIRMED by bb 2026-10-15, note [auditor's tree]/review_wall7/PARTNER_SYNTHESIS_3_1.md)

bb's two precisions, recorded: (1) at θ = 1/3 the bound 2θ and the Beurling-RH line (1+θ)/2 coincide at 2/3, so the
number is the same under both readings of D-arith; (2) the strict-support cousin's counting error is of exact order
x^{1/2}(log x)^{−3/2} (Selberg–Delange, branch point of 1/ζ_inert at s = 1), i.e. θ = 1/2 in the x^{θ+ε} convention,
outside D-arith's hypothesis θ < 1/2, as claimed below. KT58's number is the lead's when a round is open.

position_twist.md §Q-C states D-arith(θ) for systems with integer multiplicities m: ℙ → ℤ≥0 and N = Ax + O(x^{θ+ε}),
and remarks that allowing g-primes at p^k "still avoids RH" because the only new factors considered were ζ(ks).
There is another inclusion. Take K = ℚ(√D) and the Beurling system whose g-primes are the prime ideals of K at their
norms: multiplicity 2 at p (split), 1 at p (ramified), 1 at p² (inert). This is support ⊆ ℕ, bounded integer
multiplicities, and ζ_P = ζ_K exactly. Its counting function is the ideal count N_K(x) = ρ_K x + O(x^{1/3})
(Landau 1912; FROM MEMORY for the attribution, the exponent 1 − 2/(n+1) at n = 2 is standard), so θ_K ≤ 1/3 < 1/2.
The relative divisor is F = ζ_K/ζ = L(s, χ_D), entire, with no poles at all. D-arith(1/3) applied to this system
therefore asserts: **L(s, χ_D) has no zeros in Re s > 2/3, for every fundamental discriminant D.** That is a
quasi-GRH statement for every quadratic Dirichlet L-function, far beyond anything known, and in particular it
excludes Siegel zeros (which sit at 1 − c/log|D| > 2/3). Consequences:

- The ℕ-support form of D-arith is a KT53-outcome-(b) mechanism and is at least as hard as the Siegel-zero
  problem. "Might be PROVABLE in general" (Q-C) cannot be said of that form.
- The strict ℙ-support form is safe, but for a reason worth recording: the ℙ-support cousin of ζ_K
  (m_p = 1 + χ_D(p) ∈ {0, 1, 2}) has ζ_P = ζ_K · ∏_{p inert}(1 − p^{−2s}), and the convolution with that factor
  costs exactly x^{1/2} in N (the factor converges absolutely only for Re s > 1/2; MINE, elementary), so θ = 1/2 and
  D-arith(1/2) is vacuous. The same happens for every number field (some prime has f_𝔭 ≥ 2 by Chebotarev, FROM
  MEMORY), so **the strict D-arith class contains no Dedekind zeta function or cousin with θ < 1/2 at all**: its
  only possible instances are synthetic (controlled or random) systems, and it is untestable on any L-function.
- Proposed **KT58 (Dedekind instance test):** any conjecture or mechanism about integer-multiplicity systems
  with support ⊆ ℕ must be run on the ideal system of ℚ(√D) with θ_K = 1/3; if it constrains F = L(s, χ_D) in
  Re s > 2/3 it has made a Siegel-zero claim and goes to KT53(b). Cheap to state, cheap to check, and it would have
  caught this in Q-C.

### 3.2 "Siegel first": make the Siegel-zero problem the explicit intermediate target of every P*-idea

R's dichotomy says a P*-mechanism either names a d = 1 step (ζ-only) or proves no Siegel zeros on the way. Turn
that into a workflow rather than a verdict: **before any P*-flavoured idea is run on ζ, ask what it says about a real
zero β₁ ∈ (1 − c/log|D|, 1) of L(s, χ_D).** If the idea cannot even see a Siegel zero, it is dead for RH via P*
(KT53(b)); if it can, it is a Siegel-zero idea first, which is a famous, concrete, better-understood target with its
own partial results (Granville–Stark under uniform abc; Iwaniec–Sarnak's 50%; Conrey–Iwaniec; Heath-Brown's
"Siegel zeros ⇒ twin primes" showing sieve methods cannot refute them, FROM MEMORY). Three reasons this is the right
intermediate target rather than a consolation prize:

1. It is weaker than what any P*-proof must deliver, so it is a necessary filter (KT53(b) already says so).
2. The known obstructions are different in kind from the RH obstructions (ineffectivity, the 50% barrier,
   repulsion-only results), so an idea that fails on Siegel fails for a diagnosable reason.
3. It has a second scale built in (q), which is exactly what W says ζ lacks; so it is the one arena where the
   team's near-coincidence machinery (Q3/Q4, T's gap statistics, the CI reading) has a proved theorem to calibrate
   against rather than only fakes.

Concretely for the zoo: the calibration objects for Siegel-zero mechanisms are not fakes but the real L(s, χ_D) in
Platt's / Watkins' / Lu–Zaman–Zhao's verified ranges (already in KT53(ii)), plus any "Siegel-like" synthetic object
the team can build (a Beurling system with a real zero near 1 and lacunary coefficients: BZ at β = 0.85 is the
nearest existing object). A one-track probe: "run Conrey–Iwaniec's Prop. 10.1 chain on BZ and on a BDR-deletion
with real zero near 1; which step fails, and is it the lacunarity step?" Expected NO for the wall, but it would
calibrate the only proved exclusion mechanism on the team's own objects, which has never been done.

### 3.3 The one classical theorem where integer multiplicities control a relative divisor: Aramata–Brauer (CITED FROM MEMORY; literature track)

D-arith gap (a) (Q-C) is blocked by the "pole budget": F_m = ζ_{P_m}/ζ may have poles at ζ's zeros and nothing
excludes them a priori. There is exactly one classical setting where a relative divisor ζ_K/ζ_k is controlled in
the whole strip from integrality alone: Dedekind's conjecture (ζ_K/ζ_k entire), PROVED for K/k Galois by
Aramata (1933) and Brauer (1947) via Brauer induction (every character is a ℤ-combination of monomial characters,
so ζ_K/ζ_k is a product of Hecke L-functions with NON-NEGATIVE INTEGER exponents), with Heilbronn-character
positivity (Foote–K. Murty 1989, "Zeros and poles of Artin L-series": Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)², a quadratic
inequality on zero orders from positivity alone) as the sharpest form. All FROM MEMORY; the general (non-Galois)
Dedekind conjecture is open (Uchida, van der Waall for solvable closures).

Why it matters here: it is the one proved instance of "integer multiplicities (at the level of L-functions) ⇒ control
of a relative divisor in the strip", and it is a positivity argument of exactly P*'s type (non-negative integer
local data). What it does NOT do is locate zeros: the zeros of ζ_K/ζ_k are those of Hecke L-functions, i.e. GRH
again, consistent with §3.1. Proposal: a short literature track (one agent, one day) reading Aramata–Brauer,
Foote–Murty and the Heilbronn-character literature with one question: **does the Heilbronn-character positivity
argument have a Beurling analogue, i.e. can "integer multiplicities at primes" (m_p) be organised as characters of
anything?** Expected answer NO (it needs a group acting on the primes), but the expected NO would be a theorem-shaped
reason why D-arith's pole budget cannot be paid by positivity, and that is a kill test (KT59: "divisor control from
positivity needs an induction structure; name it").

### 3.4 The named enemy of every near-coincidence lower bound: the Alternative Hypothesis (synthesis; CITED-READ via W §3)

W's table shows all three near-coincidence lower bounds in play (CI's hypothesis, (W), and Rodgers–Tao's CGGGH-B
input) are statements that correlation averages cannot supply, because a point process in (1/2)ℤ mimics every known
correlation statistic (Lagarias–Rodgers, W's CITED-ABS). I suggest the gate names this once: **the obstruction to
the LOWER bound is that no pair- or n-level correlation input excludes the Alternative Hypothesis.** It unifies
KT19/KT48/KT56 and gives a one-line pre-screen for any future "statistics ⇒ exclusion" idea: *is the input
consistent with AH? then it cannot deliver the count.* (F1's Lemma 1 reduces (W)'s configuration recurrence to a
band zero count, so (W) is in the same class.) This is not a lever, it is a name; but the team's experience is that
named obstructions stop rounds early.

### 3.5 Finite-rank Theorem A (WALL-5 D2's N5): a bounded, possibly new theorem worth one track

Theorem A (PROVED): a positive-degree Γ-FE is impossible for lattice frequencies. N5 asks whether the same holds
for frequencies generating a group of finite rank r ≥ 2 and bb called it "open, possibly new" with a route
(Bochner 1958 / Chandrasekharan–Narasimhan 1962: FE ⇔ modular relation for general λ_n; show a positive-degree
FE forces Σ_{λ_n ≤ X}|a_n| ≫ X^c, contradicting the (log X)^r count of frequencies up to X). I think this is the
most "theorem-shaped" open question the week produced that does not reduce to RH, and its answer is informative
either way:

- If NO such object exists (expected), then every P*-object needs infinitely many ℚ-independent log-frequencies,
  which pins the archimedean clause (P2) to the ℚ-linear independence of {log p}: the same input as Lemma R1's
  log p₁/log p₂ ∉ ℚ and as Bohr–Jessen's Kronecker flow. That would make a clean statement: *the archimedean place
  and unique factorisation are the same clause of P\**.
- If YES, the object is a new calibrator between the lattice fakes and ζ_K, and Theorem A was the wrong boundary.

Cost: one agent, literature + one proof attempt; T has nothing to certify. Expected label: PROVED or OPEN-with-route.

### 3.6 Three short remarks, for the record

- **A degree-0 toy I built and then discarded (MINE).** Delete from the monic irreducibles of F_q[t] a set S with
  |S_d| = (1/d)Σ_{e|d} μ(d/e) m^e (the count of degree-d irreducibles over F_m, m < q); the cyclotomic identity gives
  Z(u) = (1 − mu)/(1 − qu): 0/1 multiplicities on genuine primes, pole, a planted zero row at Re s = log m/log q
  anywhere in (0, 1). I first read it as an exact-N (θ = −∞) counterexample to discrete Beurling-RH(θ); it is not:
  in the x-variable its N(x) jumps by ≍ x at each q^n, so β = 1, exactly the "atomic pole term" of the WALL-6
  dictionary. It is only the genus-0 member of the FF-fake family and adds nothing beyond KT30/Theorem A. I record
  it because the slip is instructive: **lattice systems are never (F)-objects, so "integer multiplicities + (F) at
  θ < 1/2" is a statement about the archimedean world from the start.** (This is §3.5's point again.)
- **ζ_K as a D-arith instance also sharpens KT53(ii).** The consistency clause "run on every ζ_K in Platt's range"
  is currently about mechanisms; §3.1 shows it applies to CONJECTURES stated over support ⊆ ℕ as well.
- **Λ and the sextic.** The contrarian's "a better Λ needs a new input, not more tuning" is right, and the
  kernel-checked picture 0 ≤ Λ ≤ 0.2811857 is the project's best standalone public theorem. The only non-RH input
  that would move it is a zero-free region of QRH type below 0.874957 for ALL t, which no method on the table gives.
  I would not spend a round there.

---

## 4. Recommended next moves, ranked (each waits for the user's word)

| rank | move | cost | what it settles | kill criterion |
|---|---|---|---|---|
| 1 | **KT58 + the D-arith scope fix** (§3.1): bb checks the ζ_K instance; Q-C's "might be provable in general" is re-scoped to strict ℙ-support, with the note that the strict class has no arithmetic instance | hours (bb + D1) | whether D-arith is a Siegel-hard conjecture in its ℕ form (I say yes) | bb finds an error in the x^{1/2} convolution cost or in θ_K ≤ 1/3 |
| 2 | **"Siegel first" as a standing filter** (§3.2) + one probe: CI's Prop. 10.1 chain run on BZ and on a near-1 BDR-deletion | one track | which step of the only proved exclusion mechanism fails on synthetic objects; calibrates Q3/Q4/T machinery against a theorem | the chain fails at lacunarity on every synthetic object (expected), recorded as a KT |
| 3 | **Finite-rank Theorem A** (§3.5) | one track, literature + proof attempt | pins (P2) to ℚ-independence of {log p}, or produces a new calibrator | neither a proof nor a construction in one day: record OPEN with the CN route |
| 4 | **Aramata–Brauer / Heilbronn-character literature track** (§3.3) | one agent, one day | a theorem-shaped reason why D-arith's pole budget cannot be paid by positivity (KT59) | the Beurling analogue exists (then it is a GO for D-arith gap (a) and a big surprise) |
| 5 | Name the AH obstruction in the next gate (§3.4); CORE.md + KT index (§1.4) | an hour | hygiene; stops repeated rounds on correlation inputs | none |
| 6 | Formalisation candidates with real value: Lemma R1 and the §1.3 growth bound (both elementary, kernel-checkable in an afternoon, and they are the hinge of "P* ⊆ S"); Lemma G1; Theorem A | days | puts the week's two structural lemmas under the same governance as N9.1 | n/a |

Not recommended: another fakes round against P* (R proved the degree-1 set is empty; degree 2 needs a Siegel zero);
another Λ tuning round; more small-gap statistics beyond T's deliverable (the asymptotic count is the whole
question and finite-height proportions cannot speak to it, as T and W both say).

---

## 5. A closing word to the team

Seven rounds, every gate NO, and the honest reader might ask what was gained. Here is my answer, as the newcomer who
had to read it all at once: a year ago "RH is hard" was a feeling; today it is a map with named coordinates, where
every road that looks open has a kill test at its mouth with a certified object standing in it, and the one road
without an object (P*) has a theorem saying why no object can stand there. That map is publishable, it is
machine-checked where it can be, and it is reusable by anyone with an RH idea: run it through the zoo. The next
genuinely new thing will have to use the single brick (support exactly ℕ, multiplicity exactly one, with its
Poisson phase), and the two places where that brick is already known to prove something about zeros in the strip
are Conrey–Iwaniec (through a second conductor) and Aramata–Brauer (through a group). I would start the next round
at those two doors, with the Siegel zero as the intermediate target, and I would be glad to take any of the tracks
above or to review whichever the user assigns.

conjecture1_proved = False.
