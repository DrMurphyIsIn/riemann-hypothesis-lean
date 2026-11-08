# WALL-9 track F: finite-exception RH (FE-RH), the one-pair calibrators, and KT-F1

Track F (session 016MHXfy, relaunch), 2026-10-15. AI work. **conjecture1_proved = False. Nothing here is progress on RH.**
Labels: PROVED (argued here; elementary; same-session, unreviewed) / COMPUTED (script under `F/out/`, float) /
CITED-READ (text read at the lines named in `F/SOURCES.md`) / CITED-SECOND / CITED-ABS / FROM MEMORY / HEURISTIC /
OPEN. bb's scope notes F1–F5 (`[auditor's tree]/review_wall9/CHECKLIST.md`) are binding and are applied where marked.
Written only under `wall9/F/`. Sources and what was read: `F/SOURCES.md`. Numerics: `F/out/f_onepair.py` →
`F/out/f_onepair.json`.
**Revision 2** (2026-10-15, after bb's review `[auditor's tree]/review_wall9/REVIEW_F.md`): binding fix F-N1 (Prop F1-1 holds
in one direction only) and nits F-N2..F-N6 applied; no numbers changed, no new claims. Pre-edit copy (the version bb
judged): `F/out/finite_exceptions_pre_bbnits.md`, md5 23d4d8fed10b273d7eb2b9c43c858b05.
**Revision 3** (2026-10-15, after bb's gate review `[auditor's tree]/review_wall9/REVIEW_GATE.md`): binding fix F-N7, bb
REVIEW_GATE.md. The false "each pair of the brick's clauses is held by some one-zero object; no object holds all three"
and its pair list are replaced at §0 item 2 and the §2.9 reading by bb's statement (no one-zero object has the Poisson
phase; which pairs of ℕ-support, multiplicity one and the pole are held, and by what), and the §2.9 sentence 'FE-RH
is false for every object lacking any one clause' reworded (vacuous for rows objects; cf. gate G9-2); §2.7 unchanged;
no numbers changed, no new claims. Pre-edit copy: `F/out/finite_exceptions_pre_fn7.md`, md5 587d978f20eb87ad50c302b90b859e1a.

**Definition (FE-RH).** "If ζ has only finitely many zeros with Re s > 1/2, then it has none." Equivalently, since the
zeros are symmetric under s ↦ 1 − s̄: ζ has either no off-line zero or infinitely many.

---

## 0. Summary (one screen)

1. **Literature status: FE-RH is OPEN and, as far as this track could find, unstated.** No source states "finitely many
   off-line zeros ⇒ RH" as a theorem, as a named open problem, or as a statement known to be equivalent to RH (§1; the
   search terms and listings are in `SOURCES.md`). What the literature does contain, each quoted verbatim in §1: (a)
   UPPER bounds (Bohr–Landau 1914 "almost all zeros … lie near the critical line"; density theorems; Halász–Turán's
   N(σ,T) ≪ T^ε under LH for σ > 3/4, CITED-ABS via F2); (b) PROPORTIONS on the line (Selberg; Levinson .3474; Conrey .4088; Bui–Conrey–Young .4105;
   Alpöge–Furman 2026 two thirds (not audited; refereed status unknown), whose §1.4 says "The inputs are insensitive to o(N) off-line zeros and hold for
   Davenport–Heilbronn and Epstein zeta functions"); (c) Bagchi's SR ⇔ RH; (d) theorems of the shape "all but finitely
   many zeros on the line" for OTHER functions, where the finite exceptions are genuinely present and not removable
   (Velásquez Castañón; Ki 2005 for Epstein approximations; Levinson–Montgomery for ζ^{(k)} left of 1/2 under RH;
   Gonek's ζ_X "with the possible exception of a finite number of zeros off the critical line"; Hashimoto's "at most a
   finite number of zeros on the real line" for Selberg zetas); (e) **FE-RH is FALSE in the Beurling class at θ = 1/2 + ε**:
   Révész's Theorem 8 (IMRN 2023; CITED-READ) builds a Beurling system whose zeta vanishes in Re s > 1/2 precisely on
   an arbitrary prescribed finite symmetric multiset, with a single simple pole at 1 and ψ_P(x) = x − Σ x^ρ/ρ + O(√x).
   bb's expectation (F1) is confirmed: OPEN, with no contrary claim found.
2. **The one-pair calibration table (§2).** Objects with EP-type structure, a pole or FE, and exactly one off-line
   zero pair with everything else regular, unconditionally: **N8** (continuous; ARB; COMPUTED here: on the disc r = 0.1
   around ρ₀ = 0.85 + 14.1347i the recurrence set E(T) up to T = 2000 is {τ ≤ 0.02}, min sup/m over τ ≥ 0.1 is 3.76);
   **ζ_A** (atomic, real weights); **BZ / BZ-real(β) / Révész-Thm-8 systems** (discrete, multiplicity one on g-primes,
   zero set in Re s > 1/2 exactly the prescribed finite set); **Z_Γ for a COCOMPACT genus-2 surface with λ₁ < 1/4**
   (exists: Buser 1977 Thm 1.2 at γ = 2; exactly one small eigenvalue and it is simple: Schmutz 1991 / Otal–Rosas 2009
   λ₂ > 1/4, all CITED-SECOND through Ballmann–Matthiesen–Mondal's survey, READ; zero ↔ eigenvalue correspondence
   Marklof Thm 5, READ; no scattering zeros since φ ≡ 1 for cocompact Γ, Momeni–Venkov READ; F3/F4 applied); and,
   conditionally (QRH(1 − α/2)), **BDR-deletion(α)**, one real zero with ℕ-support AND multiplicity one, lacking only the
   FE. The non-examples, each with the reason: the genus-2 FF fake (periodic rows, κ = 1; COMPUTED meas E(T)/T =
   0.0267), G (zero rows ≍ T plus pole rows forced by Lemma G1), PP(γ₁) (no off-line zero at all: its relative divisor
   F_m has one POLE pair at ζ's first zero pair, deleting it; conditional on C1–C2). For each object the brick clause it
   lacks is named (ℕ-support / finite degree / multiplicity one / Poisson phase / pole). Z_Γ has a ZERO at s = 1, not a
   pole, and is entire of order 2 (F3 applied). No one-zero object has the brick's Poisson phase (the Γ_ℝ-type FE of
   finite degree with its χ-phase on ℤ). The only one-zero object with any FE is the cocompact Z_Γ, whose Selberg-type FE
   has no Poisson phase and which holds none of the other brick clauses. Every zoo object that does carry a Poisson phase
   (the FF fake, G; outside the table DH, EP5, Epstein) pays with ≍ T off-line zeros. Among ℕ-support, multiplicity one
   and the pole: {multiplicity one, pole} is held unconditionally (Révész Thm 8 / BZ / BZ-real); every pair with
   ℕ-support is held only by BDR-deletion, conditionally on QRH(1 − α/2), which holds all three of those.
3. **The Bagchi reading (§3).** By F1 Lemma 1 / W Theorem W1(b), finitely many zeros in the strip |σ − β₀| < r around an
   off-line zero ρ₀ give **bounded** recurrence: meas E(T) ≤ 2r·N_S(∞)/n_D for all T. The count form of the brick's
   one-zero statement is "**no zero of ζ is strip-isolated**" (every off-line zero ρ₀, for every admissible r, has
   N_S(ρ₀, r; ∞) = ∞); it IMPLIES FE-RH (PROVED, trivial: a strip-isolated zero among finitely many off-line zeros
   contradicts the hypothesis), and the two coincide when ζ has finitely many off-line zeros; the converse is not
   claimed (bb F-N1: FE-RH holds vacuously if the off-line zeros are infinite in number, and says nothing then about
   strip isolation). Its recurrence form is **(W) at the finite level**, (W₀): meas E_m(T) → ∞ at every hypothetical
   zero disc; (W₀) ⇒ no strip-isolated zero ⇒ FE-RH by W1(b), and (W₀) is strictly stronger than the count form (Prop
   W2: count ≠ recurrence). Per disc vs all discs (CORE.md C-N7): (W) per disc is a conditional lower bound; (W) for
   every admissible disc ⇔ RH; the count form sits in between as ONE statement about all discs with the exponent set
   to zero, and FE-RH is its restriction to the finitely-many case. Why
   Levinson–Conrey mollifiers, Montgomery pair correlation (proved range 0 ≤ α ≤ 1) and N(σ,T) ≪ T^ε each say nothing
   about a single off-line zero: one paragraph each in §3.3 (F5): proportions and L² statistics are insensitive to o(N)
   off-line zeros by their own authors' statements, and an upper bound T^ε cannot distinguish 0 from 1.
4. **KT-F1 (provisional, §4).** A mechanism claiming "finitely many ⇒ none" for ζ must (i) state which of the two forms
   it proves (count form: no strip-isolated zero; recurrence form: (W₀); both are STRONGER than FE-RH and
   imply it, §3.1); (ii) name the brick clause it uses, because
   N8 (pole, F₀, measure Euler product), Révész/BZ-real (pole, discrete multiplicity-one Euler product, Axiom A at
   1/2 + ε), cocompact Z_Γ (Euler product over primitive geodesics, Selberg-type FE, Z entire of order 2, finitely many real zeros) and,
   under QRH(1 − α/2), BDR-deletion (pole, ℕ-support, multiplicity one, no FE) all carry a strip-isolated zero with
   everything else regular; (iii) be run on each object of §2 and FAIL at that clause;
   (iv) if it goes through on quadratic ζ_K it has excluded an isolated Siegel zero and goes to KT53(b) / KT-S1. It
   kills no theorem: Bagchi, W1, Hashimoto, Révész Thm 8, Gonek Thm 3.5, Levinson–Montgomery and Alpöge–Furman all
   survive (§4.4).
5. **What a ζ-only input would have to deliver (§5, HEURISTIC).** In F1's language: for a hypothetical strip-isolated
   ρ₀, unbounded recurrence of the ∂D-shape of ζ, meas E_m(T_k) → ∞, delivered from the Dirichlet-polynomial side
   (support exactly ℕ, multiplicity one, with the Poisson phase of the Γ_ℝ-FE), and false for every continuous,
   random-discrete and geodesic Euler product. No such input is known; the only one-zero theory the literature has
   (Deuring–Heilbronn) runs the other way, toward isolation.

**Verdict: NO.** FE-RH is open, is the brick in its one-zero form, and no mechanism toward it was found or proposed.

---

## 1. Literature status of "finitely many off-line zeros ⇒ RH"

### 1.1 What was searched (CITED-ABS listings; `SOURCES.md`)
arXiv full-text/abstract queries for "finitely many" + "critical line" + zeros + Riemann (25 hits, every abstract
read), "all but finitely many" + zeros + "critical line", "strong recurrence" + zeta, Révész + Beurling; web searches
on the phrases of the brief; Crossref records for Bagchi 1987, Bombieri–Hejhal 1995, Levinson–Montgomery 1974. Not
reachable: Titchmarsh ch. IX–X (no open scan), Steuding LNM 1877, Bagchi's thesis, Hejhal, Iwaniec's *Spectral
methods*, Selberg 1956 (all CITED-SECOND where used; see `SOURCES.md`).

### 1.2 Result: nothing found that states FE-RH (OPEN; bb F1 confirmed)
No paper, abstract or survey located states "if ζ has finitely many zeros off the line then it has none", names it as
an open problem, or claims it equivalent to RH. The closest statements, verbatim:

- **Bohr–Landau 1914** (CITED-SECOND via arXiv:1606.03733 l. 88): "in 1914, Bohr and Landau [2] showed that almost all
  zeros of the Riemann zeta function lie near the critical line." An UPPER bound on the count off a neighbourhood of
  the line (N(σ,T) = O(T) for σ > 1/2; the quantitative form is FROM MEMORY). Says nothing about finiteness.
- **Proportions** (CITED-READ, Bui–Conrey–Young l. 27–30): "Selberg [S] was the first to prove that a positive percentage
  of zeros lie on the critical line. There has since been a series of improvements, of which we briefly mention the
  work of Levinson [Le] obtaining κ ≥ .3474, and the current record of κ ≥ .4088, κ* ≥ .4013 due to Conrey [C1]";
  BCY Thm 1.1: κ ≥ .4105. **Alpöge–Furman, arXiv:2608.13637v2 (Aug 2026; CITED-READ abstract and §1.3–1.4; not
  audited; refereed status unknown)**: "at least two thirds of the nontrivial zeros of the Riemann zeta function,
  counted with multiplicity, are simple and lie on the critical line, and that at least five sixths are distinct";
  and §1.4, verbatim: "The theorems are lower bounds only: the remaining third of the zeros are not shown to be off
  the line, merely not reached by the certificate. The inputs are insensitive to o(N) off-line zeros and hold for
  Davenport–Heilbronn and Epstein zeta functions, for which the analogue of RH is false." A proportion result that
  says of itself that it is blind to o(N) off-line zeros is blind to one.
- **Bagchi** (Theorem A as stated by Nakamura–Pańkowski, CITED-READ; Bagchi 1987 itself CITED-ABS): "The Riemann
  Hypothesis holds if and only if, for every compact set K ⊂ D with connected complement and for every ε > 0, we have
  lim inf_{T→∞} (1/T) µ{τ ∈ [0,T] : ‖ζ(s+iτ) − ζ(s)‖_K < ε} > 0." An equivalence with POSITIVE-DENSITY recurrence at
  every K; the direction SR ⇒ RH uses Rouché plus density (o(T) zeros), and the finite-exception case is handled in §3.
- **Bombieri–Hejhal 1995** (CITED-SECOND via Righetti l. 351–354): "under the Generalized Riemann Hypothesis and a weak
  pair correlation of the zeros, linear combinations with real coefficients of Euler products with the same functional
  equation have asymptotically almost all of their zeros on the line σ = 1/2." Such combinations (Davenport–Heilbronn
  type) have ≫ T off-line zeros (WALL-7 KT54): "almost all on the line" coexists with infinitely many off it.
- **Gonek 2007, arXiv:0704.3448** (CITED-READ): Theorem 3.5, verbatim: "Assume the Riemann Hypothesis. Let 2 ≤ X ≤ t²,
  |s − 1| ≥ 1/10, and 1/2 + C log log 2τ / log X ≤ σ ≤ 1 with C > 1. Then ζ(s) = P_X(s)(1 + O(log^{(1−C)/2} t)).
  Conversely, if (28) holds for 2 ≤ X ≤ t² in the region stated, then ζ(s) has at most a finite number of zeros to the
  right of σ = 1/2 + C log log 2τ / log X." The converse delivers FINITELY MANY, not none (and the forward direction
  assumes RH). Gonek's non-analytic family ζ_X (abstract): "With the possible exception of a finite number of zeros off
  the critical line, every function in the family satisfies a Riemann Hypothesis." The finite exceptions are left
  standing: nothing in the structure (Hardy's mechanism |χ| = 1 on the line) removes them (Theorem 6.2 holds only for
  γ_X ≥ C₀).
- **Levinson–Montgomery 1974** (CITED-SECOND via arXiv:2104.10243 l. 43–44 and CKS 2202.12126 Cor. 1.3): "ζ^{(k)}(s),
  where k ≥ 1, possesses only a finite number of complex zeros in the region Re(s) < 1/2" under RH; Speiser 1934: "the
  Riemann hypothesis is equivalent to the fact that the derivative of the zeta function does not have zeros in the strip
  0 < Re(s) < 1/2." Statements about derivatives; the finite exceptions for ζ^{(k)} are real and expected.
- **"All but finitely many" theorems for other functions** (CITED-READ abstract, Velásquez Castañón 0712.1266):
  "sufficient conditions under which all but finitely many of the zeros of f(s) lie on the line Re s = a … and be
  simple, given that all but finitely many of the zeros of h(s) lie on the half-plane Re s < a" for f = h(s) ± h(2a−s);
  and Ki 2005 (CITED-ABS, title): "All but finitely many non-trivial zeros of the approximations of the Epstein zeta
  function are simple and on the critical line." In this literature finite exceptions are the generic outcome of
  Hermite–Biehler-type arguments; no mechanism promotes "all but finitely many" to "all".
- **Selberg zeta functions** (Hashimoto, CITED-READ l. 82–83): for finite-volume Γ ⊂ SL₂(ℝ), Z_Γ's "singular points in
  {1/2 < Re s ≤ 1} are only a simple zero at s = 1 and at most a finite number of zeros on the real line". The finite
  exceptions exist (small eigenvalues: Randol 1974, Buser 1977; §2.4) and are forced by self-adjointness to be finite.
- **The Beurling class: FE-RH is FALSE at θ = 1/2 + ε** (Révész 2202.01837v3 Theorem 8, CITED-READ l. 1452–1470;
  Pintz–Révész 2407.12746 l. 401–403: "Beurling systems with only finitely many zeroes (or no zeroes at all) do exist,
  see [19], Theorem 7.4"). Verbatim: "the Beurling zeta function is analytic in the halfplane Re s > 1/2, except for a
  simple pole at s = 1 with residuum κ, and in case r > 1/2 with another simple pole at s = r, and in this halfplane it
  vanishes precisely at the points of S, with the multiplicity prescribed in the multiset", with Axiom A at
  θ = 1/2 + ε when r = 1/2. This is the literature's own version of the team's BZ / BZ-real: a single pole, an Euler
  product with multiplicity one on each g-prime, (F) at 1/2 + ε, and ANY prescribed finite off-line zero set.

### 1.3 Reading
FE-RH is open; it is not a named problem; and every structure short of ζ's own either leaves finite exceptions
standing (Gonek's ζ_X, Ki, Velásquez Castañón, ζ^{(k)}, Selberg zetas) or realises them at will (Révész, N8). bb's
F1 distinctions hold throughout: zero-density results, proportions, Λ ≥ 0 (Rodgers–Tao: nothing about exceptions; WALL-7
KT57) and "almost all" results are all upper bounds or lower bounds on counts of order N, blind to O(1) exceptions.

---

## 2. The one-pair calibration table

**The brick** (tag-team synthesis §2; CORE.md): support exactly ℕ, multiplicity exactly one, with its Poisson phase
(the Γ_ℝ functional equation), plus the simple pole. **The test:** an object with an Euler-product-type structure, a
pole or FE, and EXACTLY ONE off-line zero pair with all other non-trivial zeros on its critical line, unconditionally.
The Rouché quantity (F1 Lemma 1; W Theorem W1): for a zero ρ₀ = β₀ + iγ₀ of F, D = {|s − ρ₀| ≤ r}, m = min_{∂D}|F|,
E(T) = {τ ∈ [0,T] : max_{∂D}|F(s+iτ) − F(s)| < m}, and N_S(T) the multiplicity-weighted count of zeros in the strip
|σ − β₀| < r up to height γ₀ + T + r: **n_D · meas E(T) ≤ 2r · N_S(T)** (W1(b), PROVED by W), so a finite strip count
gives bounded recurrence (W1′(ii)) and all-real strip zeros give E(T) ⊂ [0, r) (W1′(iii)).

### 2.1 N8 (continuous; ARB; COMPUTED here)
- Definition (wall5/LEAD_NOTES.md §N8, bb-checked, ARB `wall5/T/N8_continuous.cert.json`): dΠ = (1 − 2u^{β₀−1}cos(γ₀ log u))
  du/log u on [103, ∞), log ζ_P(s) = E1((s−1)v₀) − E1((s−ρ₀)v₀) − E1((s−ρ̄₀)v₀), v₀ = log 103, ρ₀ = 0.85 + 14.13…i.
  Only pole s = 1 (residue 0.122010758984, ARB), only zeros ρ₀, ρ̄₀ (ARB: exactly one zero in [0.3,1.5]×[1/20,100]),
  N = Ax + B + O(x^{−a}) for every a (F at θ = 0).
- **COMPUTED (`f_onepair.py`, scipy exp1 cross-checked against mpmath at 30 digits to 2.3e−16):** disc r = 0.1 around
  ρ₀ (γ₀ taken as 14.134725; the certified box is [0.84, 0.86] × [14.12, 14.15]), 32 boundary points, τ ∈ [0, 2000] in
  steps 0.01: m = 0.538318; hits (sup/m < 1) only at τ ∈ {0, 0.01, 0.02}; min sup/m over τ ≥ 0.1 is 3.7647 (at
  τ = 0.10), over τ ≥ 1 is 3.7826. meas E(2000) = 0.03 on the grid against the W1 bound 2r·N_S/n_D = 0.2 (N_S = 1).
  W1′(ii)–(iii) confirmed: the planted zero never recurs.
- **Brick clauses lacked:** ℕ-support (absolutely continuous prime measure, no atoms), multiplicity one (no atoms to be
  multiplicity-one), Poisson phase (no FE at all; ζ_P − 1 ≪ 1/|t|). Has: pole, Euler product in the measure sense,
  F₀, density. Label: unconditional.

### 2.2 ζ_A (atomic, real weights; D1 §B.3, PROVED sketch, bb SOUND)
- Same zero set (ρ₀, ρ̄₀), pole at 1, atoms at super-exponentially dense positions with positive real cell masses,
  N_A = Ax + O(x^ε) (θ = 0 as an infimum). E(T) ⊂ [0, r) by W1′(iii) (W §3.2).
- **Lacked:** ℕ-support (non-arithmetic positions), multiplicity one (real weights), Poisson phase (no FE). Has: pole,
  atomic Euler product, θ = 0.

### 2.3 BZ, BZ-real(β), INFL (team) and the Révész Theorem 8 systems (literature)
- BZ (wall2/H; W §2.2): discrete Beurling primes, μ_P ∈ {0, ±1}, pole at 1, zero set in Re s > 1/2 exactly {ρ, ρ̄},
  ρ = 0.85 + 14.134725i, every realisation (PROVED, H/bb); F at θ = 1/2 CONJECTURED; E(T) ⊂ [0, r) (W1; float scans
  by F1, R, W). BZ-real(β) (wall8/S): the same with a SIMPLE REAL zero at β (0.85 … 0.99), zero set in Re s > 1/2
  exactly {β} (PROVED), E(T) ⊂ [0, r) by W1′(iii); INFL: same zero, residue made arbitrary by a prime density on (1, e].
  These are one-ZERO (real), not one-pair, calibrators; the real zero is the Siegel-shaped case.
- **Révész Theorem 8 (CITED-READ)** is the literature's version and strictly more general: any finite symmetric
  multiset S in r < Re ρ < 1 is realised as the exact zero set of a Beurling zeta in Re s > 1/2, with one simple pole
  at 1, Axiom A at θ = r (1/2 + ε at r = 1/2), and ψ_P(x) = x − Σ_{ρ∈S} x^ρ/ρ + O(√x). With S = {ρ₀, ρ̄₀} it is a
  one-pair object with (F) at 1/2 + ε; W1′(ii) applies verbatim: bounded recurrence. Theorem 8's statement is silent on
  the line Re s = 1/2 itself (bb F-N3), so for these systems "all else on its line" reads "no other zero in Re s > 1/2",
  the wording the table keeps.
- **Lacked:** ℕ-support (random real g-primes; log P_j ℚ-independent a.s.), Poisson phase / finite degree (no FE), and
  (F) below 1/2 (not established; Révész: "we do not obtain … whether the arising N(x) can satisfy Axiom A with a
  possibly smaller value of θ, or at least with θ = 1/2 itself"). Has: pole, multiplicity ONE on every g-prime,
  integer (0/1) multiplicities, density.

### 2.4 Z_Γ for a cocompact genus-2 surface with one small eigenvalue (F3, F4 applied)
**Why cocompact (bb F3).** For finite-volume Γ with c ≥ 1 cusps the divisor of Z_Γ contains, besides the spectral
zeros, "(4) Zeros at each s = ρ, where ρ is a pole of φ(s) with Re(ρ) < 1/2" and "(6) Poles at s = −n − 1/2, … each
with multiplicity c" (Friedman–Jorgenson–Smajlović, CITED-READ; Momeni–Venkov S₂ "resonances", CITED-READ). For the
modular group φ(s) = √π Γ(s−1/2)ζ(2s−1)/(Γ(s)ζ(2s)) (FROM MEMORY; bb's F3), so the scattering zeros sit at s = ρ_ζ/2,
Re s = 1/4 under RH: a second off-line family. WALL-4 W's object Z_{Γ_n} (non-congruence finite-index subgroups of
SL₂(ℤ)) therefore has infinitely many off-line zeros in Re s < 1/2 and is NOT a one-pair object; its strip statement
(W §2.1, from Hashimoto) was about 1/2 < Re s ≤ 1 only and stands. **For cocompact Γ, φ ≡ 1** (Momeni–Venkov, verbatim:
"We note that for cocompact groups φ(s; Γ; χ) ≡ 1") and there are no scattering zeros and no poles at all.

**The object.** Let M = Γ\H² be a closed hyperbolic surface of genus 2 with λ₁ < 1/4.
- Existence (CITED-SECOND via BMM 1710.00021 Thm 1.2, READ): "For any γ ≥ 2 and ε > 0, there are hyperbolic metrics
  on S_γ with 2γ − 2 eigenvalues in [0, ε)"; at γ = 2 this is λ₀ = 0 and λ₁ < ε (Buser 1977; pinch a separating
  geodesic). Randol 1974 (Thm 1.1 there) gives covers with arbitrarily many small eigenvalues instead.
- Exactly one, and simple (CITED-SECOND via BMM §1 and §5.3, READ): "Schmutz showed that λ₂ ≥ 1/4 for any hyperbolic
  metric on S₂ [23, 1991]"; Otal–Rosas Thm 1.4: "For any real analytic Riemannian metric on S_γ with negative curvature,
  we have λ_{2γ−2} > λ₀(S̃)" with λ₀(S̃) = 1/4 for the hyperbolic plane; BMM §5.3: "any hyperbolic metric on the surface
  S₂ has at most 2 eigenvalues < 1/4", counted from λ₀ = 0 with multiplicity. So the small eigenvalues of M are exactly
  {λ₁}, and λ₁ is simple (λ₁ = λ₂ < 1/4 would contradict λ₂ > 1/4).
- Zeros (Marklof Thm 5, CITED-READ, compact case): with ρ_j = √(λ_j − 1/4), −π/2 ≤ arg ρ_j < π/2, Z(s) is ENTIRE and
  "The non-trivial zeros of Z(s) are located at s = 1 and s = 1/2 ± iρ_j (j = 1, 2, 3, …) with multiplicity 2µ_j if
  ρ_j = 0, µ_j if ρ_j ≠ 0. The zero at s = 1 (corresponding to j = 0) has multiplicity 1"; trivial zeros at s = −l
  (multiplicity 2g − 1 at l = 0, 2(g−1)(2l+1) for l > 0); FE Z(s) = Z(1−s)·exp(4π(g−1)∫_0^{s−1/2} v tan(πv) dv).
  For λ₁ < 1/4, ρ₁ = −i r₁ with r₁ = √(1/4 − λ₁) ∈ (0, 1/2), so the j = 1 zeros are the REAL pair s₁ = 1/2 + r₁ ∈ (1/2, 1)
  and 1 − s₁ ∈ (0, 1/2), each simple; for j ≥ 2, λ_j > 1/4 gives ρ_j real and the zeros 1/2 ± iρ_j on the line.
- **Conclusion (PROVED from the CITED inputs):** Z_Γ has exactly one off-line pair {s₁, 1 − s₁}, real, simple; every
  other non-trivial zero is on Re s = 1/2; the only other zero in the strip 0 < Re s < 1 is s = 1; no poles anywhere.
  Take D around s₁ with r < min(s₁ − 1/2, 1 − s₁). The strip |σ − s₁| < r, t ≥ −r, contains only the real zero s₁
  (N_S(∞) = 1, n_D = 1), so by W1′(ii)–(iii) **E(T) ⊂ [0, r) for all T: bounded recurrence, unconditionally**. (No
  universality theorem is cited for this cocompact object; Hashimoto's Thm 1.4 is for finite-index subgroups of SL₂(ℤ).
  The "no"-side statement rests on W1 alone.)
- **Brick clauses, mapped (bb F3):** pole: **lacked** (Z_Γ has a simple ZERO at s = 1 from λ₀ = 0; it is "1/ζ-like"
  there; the Beurling form Z(s+1)/Z(s) has a pole at 1 and a POLE, not a zero, at s₁); finite degree / Poisson phase:
  **lacked** (entire of order 2; the FE's factor exp(4π(g−1)∫ v tan πv) is not a Γ-type factor of finite degree, no
  Dirichlet series over ℤ); ℕ-support: **lacked** (frequencies ℓ_γ, the length spectrum; norms e^{ℓ_γ} are not integers);
  multiplicity one: **lacked** (lengths carry multiplicities; the local factor ∏_{m≥0}(1 − e^{−ℓ_γ(s+m)}) has infinite
  degree). Has: Euler product over primitive geodesics, an FE, density (trivially), Weil-type positivity (self-adjoint
  Δ), and the finiteness of the exceptions is FORCED by the spectral theorem, the opposite of what FE-RH would need to
  supply.

### 2.5 The genus-2 function-field fake (NOT a one-pair object; COMPUTED)
- Z(T) = P(T)/((1−T)(1−3T)), T = 3^{−s}, P = 1 − 2T + 9T² − 6T³ + 9T⁴ (wall3/E §3.3; ARB roots). Periodic in t with
  period h = 2π/log 3 = 5.719202; per period four zeros 0.874792 ± 1.184895i, 0.125208 ± 1.184895i (COMPUTED here
  from the roots of P: 0.874792, ±1.184895; matches E's ARB values) and poles on Re s = 0, 1.
- **COMPUTED (`f_onepair.py`):** disc r = 0.1 around 0.874792 + 1.184895i, m = 0.120875, τ ∈ [0, 2000] step 0.01:
  5331 hits, meas E(2000) = 53.31, **meas E/T = 0.0267** (a window of total length 0.1525 around every multiple of
  h), against the W1 bound 2r·N_S = 140 with N_S ≈ 2T/h = 699. Lemma W3 (κ = 1) confirmed: the off-line zero recurs
  exactly, ≍ T times.
- **Brick clauses:** support (log 3)ℕ, a lattice: it HAS a Poisson phase but on a lattice (degree 0, no archimedean
  factor; Theorem A / KT30); multiplicity: place counts n_d ≥ 0 (2, 11, 18, 3, 0, 104, …), not one; pole: yes (plus a
  periodic row of poles). It is a ROWS object (≍ T off-line zeros), so FE-RH is false for it in the trivial direction:
  infinitely many off-line zeros, consistent with FE-RH's hypothesis never being met.

### 2.6 G = ζ(s)·Z_fake(3^{−s}) (non-example; wall6/Q1 §4.2)
- ℕ-support, positive integer weights c(3^k)/log 3 = 1 + N_k ≥ 3, Γ_ℝ-FE, an off-line zero at 0.874792 ± 1.184895i.
  But: the zero is a ROW (0.874792 + 1.184895i + ikh, k ∈ ℤ: ≍ T zeros), and Lemma G1 (PROVED, bb-checked) forces a
  row of singularities at σ_R ≥ β: poles at 1 + 2πik/log 3 and at 2πik/log 3, i.e. the single-pole clause fails,
  Ramanujan fails (coefficients ≍ 3^k), and multiplicity one fails at the powers of 3. Not one pair; no W1 bound
  (N_S ≍ T); not computed here. Its lesson is Q1's: any one of {single pole, Ramanujan, ϑ < 1/2} excludes single-prime
  grafts, so one cannot plant ONE off-line zero into ζ by a graft at one prime without rows.

### 2.7 BDR-deletion(α): one REAL zero with ℕ-support and multiplicity one (conditional; wall5/D1 §D.4, wall8/S §2.1)
- A random deletion of rational primes (support ⊆ ℙ, multiplicities 0/1, residue A = ∏_{p∈supp S}(1 − 1/p)):
  ζ_{P′}(s) = ζ(s)∏_{p∈supp S}(1 − p^{−s}). Under QRH(1 − α/2) it has a real zero at α ∈ (0.7192, 0.8) beyond its line
  (1+θ)/2, θ_ms ≤ α/2, θ_pw ≤ 1/(3−α) ≤ 0.4545; its on-line zeros are exactly ζ's (ζ_{P′} = ζ × an analytic zero-free
  factor in the window; S §2.2, PROVED), so under RH every other zero is on the line (D1 §D.4; bb's referee sketch;
  COMPUTED slopes to 10⁹). The strip |σ − α| < r with r < α − 1/2 holds only the real zero: E(T) ⊂ [0, r) by W1′(iii),
  CONDITIONAL on QRH(1 − α/2) for ζ.
- **Brick clauses:** ℕ-support: **has** (strict ℙ); multiplicity one: **has** (0/1); pole at 1: **has**; Poisson phase:
  **lacked** (no FE; ζ_{P′}(1 − s̄) ≠ 0 at the zero); (F): θ_pw ≤ 0.4545, not ζ-strength. It is the one object in the
  table holding two of the brick's three clauses together with a strip-isolated zero, at the price of the FE and of
  (F); it is conditional, and its zero is real (the Siegel shape), not a complex pair.

### 2.8 PP(γ₁): one POLE pair of the relative divisor, at a zero pair of ζ (conditional; wall8/B §5.3)
- Strict-ℙ integer system, m_p ∈ {0,1,2,3}, ζ_{P_m} = ζ·F_m with, almost surely on Re s > 1/4 + ε,
  log F_m = log ζ(s+½−iγ₁) + log ζ(s+½+iγ₁) + R (B §5.3 Claim; CONDITIONAL on C1 = the BDR (5.5) discrepancy transfer
  to the oscillating densities, and on C2 = two classical mean values, FROM MEMORY there; NOT computed). So F_m has
  simple POLES at ρ₁ = ½ + iγ₁ and ρ̄₁, ON the critical line, and no other divisor in Re s > 1/4 under QRH(3/4); taking
  γ₁ = 14.1347… the poles sit at ζ's first zero pair and cancel it: ζ_{P_m} is holomorphic on Re s > 1/4 apart from
  s = 1, with ζ_{P_m}(ρ₁) ≠ 0 (B, verbatim in substance). PP(γ₁) is therefore "ζ with one zero pair REMOVED": every
  zero of ζ_{P_m} in Re s > 1/4 is a zero of ζ other than ρ₁, ρ̄₁, and the one-pair feature lives in the relative
  divisor F_m = ζ_{P_m}/ζ, as a pole pair beyond the (F)-line (θ_pw ≤ 2/5 < 1/2). Consistent with WALL-8 T
  (`wall8/T/pp_check.md` §7; bb F-N5): ζ_{P_m} regular on Re s > 1/4 apart from s = 1 under QRH(3/4), with T's
  branch points of the k ≥ 2 part of F_m at ¼ ± iγ₁/2, ON Re s = 1/4.
- Rouché in the meromorphic form (W §1.1, bb-closed) applied to F_m at D = {|s − ρ₁| ≤ r}: F_m has no zeros in D under
  QRH(3/4) and one pole, so "zeros − poles" = −1 on D, a recurrence time τ forces a pole of F_m in D + iτ, and with two
  poles in all meas E_{F_m}(T) ≤ 2r (PROVED sketch, W1(b) with the sign reversed): the pole example of a strip-isolated
  singularity, on the divisor side.
- **Brick clauses:** ℕ-support: has; multiplicity one: lacked (m_p up to 3); Poisson phase: lacked (no FE); pole at 1:
  has. FE-RH (about zeros of ζ_{P_m}) is not affected: PP(γ₁) has no off-line zero at all; what it calibrates is the
  divisor-side cousin "a strict-ℙ integer system cannot delete exactly one pair of ζ's zeros", which it refutes
  conditionally, i.e. integer multiplicities on ℙ with a pole can subtract one pair from ζ's zero set (PP) or add one
  real zero (BDR-deletion), and in neither case does anything propagate.

### 2.9 The table

| object | off-line divisor in the strip | all else on its line? | pole | Euler product | FE / Poisson phase | ℕ-support | multiplicity one | recurrence at the off-line point | status |
|---|---|---|---|---|---|---|---|---|---|
| N8 | one zero pair ρ₀, ρ̄₀ | yes (no other zeros) | yes (1) | measure | **none** | **no** (continuous) | **no** | E(T) ⊂ [0, 0.02] to T = 2000 (COMPUTED); W1′(iii) | unconditional, ARB |
| ζ_A | one zero pair | yes | yes | atomic, real weights | **none** | **no** | **no** (real) | E(T) ⊂ [0, r) | unconditional, PROVED sketch |
| BZ / BZ-real(β) / Révész Thm 8 (S = {ρ₀, ρ̄₀}) | one pair (BZ, Révész) / one real zero (BZ-real) | yes, in Re s > 1/2 | yes | discrete g-primes | **none** | **no** | yes (0/1) | E(T) ⊂ [0, r) (W1; F1/R/W scans; S) | unconditional ((F) at 1/2 + ε only) |
| Z_Γ, cocompact genus 2, λ₁ < 1/4 | one REAL pair s₁, 1 − s₁ | yes (Re s = 1/2), plus the zero at s = 1 | **no** (ZERO at 1) | primitive geodesics, infinite-degree local factors | FE (Selberg type, with the exp(4π(g−1)∫ v tan πv) factor); Z entire of order 2; not Γ-type; **no Poisson phase** | **no** | **no** | E(T) ⊂ [0, r) (W1′(iii)) | unconditional (Buser; Schmutz/Otal–Rosas; Marklof; CITED) |
| FF fake (q = 3) | rows: ≍ T | no (periodic rows at 0.8748 and 0.1252) | yes + pole rows | places, n_d ≥ 0 | lattice Poisson, degree 0 | lattice (log 3)ℕ | no (n_d) | κ = 1, meas E/T = 0.0267 (COMPUTED) | non-example |
| G | rows: ≍ T, plus pole rows (Lemma G1) | no | **no** (double at 1 + rows) | ℕ, integer weights | Γ_ℝ, d = 1 | yes | no at 3^k | not computed (no W1 bound) | non-example |
| BDR-deletion(α) | one REAL zero at α ∈ (0.7192, 0.8) | yes: ζ's zeros (under RH) | yes | strict ℙ, 0/1 | **none** | **yes** | **yes** | E(T) ⊂ [0, r) (W1′(iii)) | conditional (QRH(1 − α/2)); θ_pw ≤ 0.4545 |
| PP(γ₁) | none; F_m = ζ_{P_m}/ζ has one POLE pair at ½ ± iγ₁ (on the line, beyond θ_pw ≤ 2/5) | ζ_{P_m}'s zeros = ζ's minus ρ₁, ρ̄₁ | yes | strict ℙ, m_p ≤ 3 | **none** | yes | no | meas E_{F_m} ≤ 2r (pole version of W1) | conditional (C1, C2), uncomputed |
| ζ (hypothetical) | ? | ? | yes | ℕ, Λ | Γ_ℝ, d = 1 | yes | yes | ≤ T^{θ*(β₀−r)} (F1 Cor. 1) | the question |

**Reading of the table.** Four unconditional objects carry a strip-isolated off-line zero with everything else regular
(N8, ζ_A, Révész/BZ, cocompact Z_Γ), and a fifth, conditional one (BDR-deletion, under QRH(1 − α/2)) does so with
ℕ-support AND multiplicity one. Between them they have: a pole (four of five), an Euler product (all), an FE (one: Z_Γ),
(F) at θ = 0 (two: N8, ζ_A), multiplicity one on the primes (Révész/BZ; BDR-deletion), ℕ-support (BDR-deletion), density
(all), and Weil-type positivity (Z_Γ). The brick is ℕ-support with multiplicity one AND its Poisson phase, i.e. a
Dirichlet series over ℤ with a Γ_ℝ-type FE. For each of the brick's clauses, some unconditional one-zero object lacking
it fails FE-RH (N8, ζ_A, the Révész Thm 8 / BZ / BZ-real systems, cocompact Z_Γ); objects with rows (the FF fake, G)
satisfy FE-RH only vacuously. No one-zero object has the brick's Poisson phase (the Γ_ℝ-type FE of finite degree with
its χ-phase on ℤ). The only one-zero object with any FE is the cocompact Z_Γ, whose Selberg-type FE has no Poisson phase
and which holds none of the other brick clauses. Every zoo object that does carry a Poisson phase (the FF fake and G in
the table; outside it DH, EP5, Epstein) pays with ≍ T off-line zeros. Among ℕ-support, multiplicity one and the pole:
{multiplicity one, pole} is held unconditionally (Révész Thm 8 / BZ / BZ-real); every pair with ℕ-support is held only
by BDR-deletion, conditionally on QRH(1 − α/2), which holds all three of those. The non-examples (FF, G) have lattice or
ℕ support with a Poisson phase and pay with rows: a single planted zero becomes ≍ T zeros (Lemma G1; KT30/Theorem A);
PP(γ₁) shows that on ℙ with integer multiplicities one pair of ζ's zeros can be subtracted (conditionally), the mirror
of adding one, and again nothing propagates.

---

## 3. The Bagchi reading: FE-RH follows from "a zero with no recurrence is impossible for ζ"

### 3.1 The precise form (F1 Lemma 1; W Theorem W1; CORE.md C-N7)
CORE.md (v2026-10-15.3, l. 45–46), verbatim: "**(W)** (WALL-2 F1): RH needs a LOWER bound on near-coincidences; every
tool gives upper bounds; (W) for every admissible disc is ⇔ RH, per disc it is a conditional lower bound (KT19)."

F1 Lemma 1 (PROVED): with ρ₀ an off-line zero, r < min(β₀ − 1/2, 1 − β₀), no zero on ∂D, m = min_{∂D}|ζ|,
meas E_m(T) ≤ 2r·#{ρ : β ≥ β₀ − r, γ₀ − r ≤ γ ≤ T + γ₀ + r}. W Theorem W1(b) (PROVED) sharpens it to the strip and
divides by n_D: n_D·meas E(T) ≤ 2r·N_S(T); W1′(ii): N_S(∞) < ∞ ⇒ meas E(T) ≤ 2r·N_S(∞)/n_D for every T.

**Proposition F1-1 (PROVED, trivial; one direction only, bb F-N1).** If for every off-line zero ρ₀ of ζ (if any) and
every admissible r, N_S(ρ₀, r; ∞) = ∞, then FE-RH holds. If ζ has finitely many off-line zeros, the two coincide.
*Proof.* If ζ has finitely many off-line zeros and ρ₀ is one of them, choose r < β₀ − 1/2; the strip |σ − β₀| < r
misses the line, so N_S(∞) counts only off-line zeros and is finite, contradicting the hypothesis; hence ζ has none.
If ζ has finitely many off-line zeros, FE-RH says it has none, and then the quantifier is empty. ∎
*The converse is not proved.* If ζ had infinitely many off-line zeros, FE-RH would hold vacuously while one of them
could still be strip-isolated (nothing in FE-RH forbids spread-out real parts). The pre-revision "(⇒) Under RH the
quantifier is empty" assumed RH, not FE-RH.

So **no off-line zero of ζ is strip-isolated** (finitely many companions within any horizontal distance r) is the
count form of the brick's one-zero statement. It is STRONGER than FE-RH and implies it; FE-RH is its restriction to
the case of finitely many off-line zeros.

**Proposition F1-2 (PROVED, given W1).** Define (W₀), "(W) at the finite level": for every hypothetical off-line zero
ρ₀ and admissible r, meas E_m(T) → ∞ as T → ∞ (unbounded recurrence of the ∂D-shape). Then (W₀) ⇒ FE-RH.
*Proof.* W1′(ii): a strip-isolated zero has bounded recurrence; (W₀) excludes it; Prop F1-1. ∎

The converse fails as a method: Prop W2 (PROVED by W: BZ·(1 − 2^{β₀−s})² has ≍ T strip zeros and E(T) ⊂ [0, r)) and
§1.6(C) show that infinitely many, even T^η, companions do not force recurrence. So the count form (which implies
FE-RH) is strictly weaker than (W₀) (recurrence form), which is strictly weaker than (W) per disc (κ > θ*(β₀ − r)), which for every disc
is ⇔ RH. **Per disc vs all discs (C-N7):** (W) per disc is a conditional lower bound at one disc; (W) for all discs is
RH; the count form quantifies over all discs too, but with the exponent set to zero; FE-RH, which it implies, is weaker
still and is the weakest statement that already needs the brick: every one-pair object of §2 refutes it outside ζ.

**In Bagchi's own terms.** Bagchi's SR ⇒ RH (Theorem A, the direction used by F1 §1.1): positive-density recurrence
at a zero-carrying K contradicts density (o(T) zeros). FE-RH asks for the same contradiction from BOUNDED recurrence
against a FINITE count, where density is of no use: "a zero with no recurrence is impossible for ζ" means exactly that
ζ cannot have a disc D around a zero whose shape ζ|_{∂D} is matched, up to the margin m, only for τ in a bounded set; that impossibility implies FE-RH (Props F1-1, F1-2), and the converse is not claimed.
For N8, ζ_A, Révész/BZ and cocompact Z_Γ such a disc exists (§2); so the impossibility, if true, is a ζ-only fact.

### 3.2 What it would say for L(s, χ_D) (route to KT53(b))
FE-RH for ζ_K = ζ·L(s, χ_D) (K quadratic) says a Siegel zero cannot be the only off-line zero of ζ_K: an isolated real
zero in (1 − c/log|D|, 1) with GRH otherwise is the configuration FE-RH forbids. A mechanism proving FE-RH for all P*
objects of degree 2 therefore proves "no isolated Siegel zero", which is KT53(b) territory (and WALL-8's KT-S1: the
Siegel claim is to be written before the ζ-run). The one-zero theory that exists, Deuring–Heilbronn repulsion (WALL-8 S
§5; CORE.md "Deuring–Heilbronn direction"), says a Siegel zero pushes the other zeros AWAY, toward isolation, the
opposite of what FE-RH needs (W §3.3 said the same for the weak target).

### 3.3 Three tools that say nothing about a single off-line zero (bb F5)

**Levinson–Conrey mollifiers (proportion on the line).** The method counts zeros ON the line: Levinson's argument
applies Littlewood's lemma / the argument principle to a mollified combination of ζ and ζ′ and lower-bounds the number
of sign changes or of zeros of the combination in a region, obtaining κ·N(T) zeros on the line, with κ = .3474
(Levinson), .4088 (Conrey), .4105 (BCY) (CITED-READ via BCY), and two thirds in Alpöge–Furman's 2026 claim (not audited; refereed status unknown). Every such
output is a lower bound on an on-line count of order N(T) ≍ T log T, compared with the total N(T); a finite set of
off-line zeros changes both sides by O(1) and the inequality is unaffected. The method detects where ζ's argument winds,
not where it does not: it cannot certify the absence of a zero at a given off-line point, and its own authors say so
(Alpöge–Furman §1.4, verbatim above: "insensitive to o(N) off-line zeros and hold for Davenport–Heilbronn and Epstein
zeta functions"). Calibration: DH (≫ T off-line zeros, 1,268 ARB pairs to 20000) and EP5 pass the same proportion
arguments. The step "κ < 1 ⇒ nothing" versus "κ = 1 ⇒ ?" is also not the step: even κ = 1 is "almost all", compatible
with T^{1−δ} exceptions, let alone one.

**Montgomery pair correlation (proved range).** Montgomery's Theorem 1 (Goldston l. 604–609, CITED-READ): "Assume the
Riemann Hypothesis. Then F(α) is real, even, and non-negative. Further, uniformly for 0 ≤ α ≤ 1 − ε, we have
F(α) = α + o(1) + (1 + o(1))T^{−2α} log T", extended to 0 ≤ α ≤ 1 by a twin-prime sieve bound; the sum-over-all-zeros
version is unconditional (BGSTB 2024, CITED-SECOND via Alpöge–Furman §1.3). F(α) is a normalised sum over PAIRS of
ordinates, ((T/2π) log T)^{−1} Σ_{γ,γ′} T^{iα(γ−γ′)} w(γ − γ′) with w(u) = 4/(4 + u²): one additional zero (or one
off-line pair) adds at most 2Σ_{γ′} w(γ − γ′) ≪ log T to the sum (≪ log T ordinates within distance 1 of γ, and the
tail of w sums to O(1)), so it changes F(α) by O(log T/(T log T)) = O(1/T) for every α, far inside the o(1) error
term (PROVED, elementary). WALL-6 KT50 (PROVED there) makes it exact: in L²/correlation statements
an individual off-line zero at real part β is visible only at α > 1/(2β − 1) > 1, outside the proved range, and the
Alternative Hypothesis (CORE.md) shows no correlation input can even deliver a near-coincidence COUNT. So the proved
pair correlation constrains nothing about one zero; under RH it is consistent with RH by hypothesis, and unconditionally
it is consistent with DH.

**Lindelöf-level density N(σ,T) ≪ T^ε (F2's target; Halász–Turán 1969 under LH for σ > 3/4, CITED-ABS via F2).** An
UPPER bound on the number of zeros to the right of σ. It is satisfied by zero zeros, by one zero, and by T^{ε′} zeros
alike; no upper bound distinguishes the empty set from a point. The implication LH ⇒ N(σ,T) ≪ T^ε is a statement about
growth (|ζ(1/2 + it)| ≪ t^ε) translated into a count by Halász–Montgomery large-values sieving; a single off-line zero
imposes no growth condition that LH would violate (LH is not known to imply RH, and WALL-2's ladder keeps Z_ε strictly
below RH). The passage from ≪ T^ε to 0 is exactly the passage from density to RH that the whole programme has been
unable to find; FE-RH is its one-zero form, and T^ε is as blind to it as T^{1−δ} is.

---

## 4. KT-F1 (provisional; the Riemann researcher numbers it at closure)

*Statement (one sentence).* Any mechanism M claiming "finitely many off-line zeros ⇒ none" (FE-RH), for ζ or for a
class containing ζ, must name the brick clause (ℕ-support with multiplicity one, the Poisson phase of a finite-degree
Γ-FE, or the simple pole) at which it fails on each unconditional one-pair object, N8, ζ_A, the Révész/BZ systems and
the cocompact genus-2 Z_Γ with λ₁ < 1/4, because each carries a strip-isolated off-line zero with everything else
regular; and if it goes through on a quadratic ζ_K it has excluded an isolated Siegel zero and is routed to KT53(b).

*Scope.* Mechanisms for FE-RH through either of the two STRONGER statements that imply it (bb F-N1): the count form (no
strip-isolated zero; implies FE-RH by Prop F1-1, coincides with it only if ζ has finitely many off-line zeros) or the
recurrence form ((W₀), Prop F1-2); testing M on these is legitimate, since proving either proves FE-RH; mechanisms for the weak target or (W) that would imply FE-RH; and any claim that FE-RH is equivalent
to, or follows from, a density, proportion, correlation or Λ-statement (bb F1: none of these can carry it, §3.3).

*Protocol.*
1. **Form.** M states which form it proves. Both forms are STRONGER than FE-RH and imply it (Props F1-1, F1-2); neither
   is shown equivalent to it. Count form: it must produce, from one hypothetical zero ρ₀ with N_S(ρ₀, r; ∞)
   < ∞, a contradiction. Recurrence form: it must produce meas E_m(T) → ∞ at ρ₀ and then invoke W1(b). A mechanism that
   produces only a zero COUNT lower bound and then infers recurrence is dead by KT29 (W2).
2. **Inputs.** List M's inputs and mark each as: pole; Euler product (which kind: ℕ-support / strict-ℙ / Beurling discrete
   / measure / geodesic); multiplicity (one / integer / real); FE (Γ-type of finite degree with its Poisson phase /
   Selberg-type, Z entire of order 2 / none); density; universality or limit law; positivity (Weil-type; spectral self-adjointness).
3. **Run on the one-pair set** (§2.9): N8 (pole, measure EP, F₀, no FE), ζ_A (pole, atomic real EP, θ = 0, no FE), the
   Révész Theorem 8 system with S = {ρ₀, ρ̄₀} and BZ-real(β) (pole, discrete multiplicity-one EP, Axiom A at 1/2 + ε, no
   FE), cocompact genus-2 Z_Γ (EP over geodesics, Selberg-type FE, Z entire of order 2, zero at 1, Weil positivity, one real pair), and, with
   QRH(1 − α/2) for ζ available to M as a hypothesis, BDR-deletion(α) (pole, strict-ℙ 0/1 multiplicities, θ_pw ≤ 0.4545,
   no FE, one real zero). M must FAIL on each at a named step, and the named datum must be one the object lacks (§2.9
   columns). If every input of M holds for one of them, M is false (that object has a strip-isolated zero and bounded
   recurrence, W1′(ii)). Admissible failing data are the brick's, used TOGETHER: Dirichlet series over ℕ with
   multiplicity one; the Γ_ℝ-FE / approximate FE with the χ-phase on ℤ; the simple pole. Inadmissible as the sole failing
   datum: "density" (all have it), "Euler product" (all), "FE" (Z_Γ has one), "pole" (all but Z_Γ), "(F) at θ = 0" (N8
   and ζ_A), "integer multiplicities" (Révész/BZ, BDR-deletion), "ℕ-support" alone or "ℕ-support + multiplicity one"
   alone (BDR-deletion, conditionally), "positivity" (Z_Γ). In particular a mechanism that names the FE must say what
   its FE input does that Z_Γ's Selberg-type FE does not, and a mechanism that names ℕ-support must say what it uses beyond
   what BDR-deletion has, i.e. the FE's Poisson phase on ℤ.
4. **Non-examples as controls.** Run M's identification steps on the FF fake and on G: both have a Poisson phase on
   their support and pay with rows (Lemma G1, Theorem A). If M "excludes" their off-line zeros by the rows, it has used
   the row structure, which ζ does not offer; if it excludes them by the lattice / the single-pole failure, record which.
   PP(γ₁) (conditional): its relative divisor F_m has exactly one pole pair at ζ's first zero pair and nothing
   propagates from it; if M's argument applies verbatim to the divisor side (poles of F_m, or "a strict-ℙ integer
   system cannot delete exactly one pair of ζ's zeros"), PP(γ₁) refutes it conditionally on C1–C2, and M must say where
   zeros of ζ_{P_m} and poles of F_m part.
5. **Degree 2.** Run M on ζ_K = ζ·L(s, χ_D). If it goes through, M proves "no isolated Siegel zero" for every D: route to
   KT53(b) (effective Siegel-excluding step, checked against Siegel / Landau–Page / Deuring–Heilbronn / GGZ /
   Granville–Stark / Iwaniec–Sarnak / CI) and to KT-S1's pre-run declaration; note that Deuring–Heilbronn runs the
   other way (toward isolation). If it breaks at a d = 1 datum, record PASS as a ζ-only proof with the datum named
   (KT53(a)).
6. **Record.** PASS only with the failing clause named on each of the four objects and the degree-2 outcome recorded;
   otherwise FAIL.

*Calibration (operational, WALL-7 sense).* The one-pair set is non-empty and unconditional (N8 ARB; ζ_A PROVED sketch;
Révész Thm 8 CITED-READ, BZ-real PROVED; Z_Γ from CITED inputs), so "passes the calibration set" is not vacuous here:
M passes iff it fails each of the four at a named brick clause and is consistent with the verified ζ_K zeros (Platt /
Watkins / Lu–Zaman–Zhao, as in KT53). The FF fake and G are controls, not calibrators (rows). Expected outcome for any
density / proportion / correlation / Λ input: FAIL at step 3 with no clause named (all four objects satisfy those).

*Kills no theorem.* W1 and W1′ (bounded recurrence from a finite strip count) are theorems and are what the four
objects instantiate. Bagchi's Theorem A, Hashimoto's finiteness for Z_Γ, Révész's Theorem 8, Gonek's Theorem 3.5 (RH
⇒ … ⇒ at most finitely many zeros to the right of a moving curve), Levinson–Montgomery's finitely many zeros of ζ^{(k)}
left of 1/2, Montgomery's F(α) on 0 ≤ α ≤ 1, the Levinson–Conrey–BCY proportions and Alpöge–Furman's bounds (if
correct) are all consistent with every object in §2 and with both truth values of FE-RH. KT-F1 kills only the claim
"finitely many ⇒ none" made without a named brick clause.

---

## 5. What a ζ-only input would have to deliver (HEURISTIC)

In F1's language, the target is (W₀) at a hypothetical strip-isolated zero: sequences T_k → ∞ with meas E_m(T_k) → ∞,
i.e. the ∂D-shape of ζ near ρ₀ recurs, up to the margin m, on a set of unbounded measure; by W1(b) this then forces
N_S(T_k) ≥ (n_D/2r) meas E(T_k) → ∞, infinitely many companions, and FE-RH follows. The input must be FALSE for N8 (so
it cannot be a statement about a positive prime measure with F₀ and a pole), for ζ_A (not about atomic positive
weights with θ = 0), for Révész/BZ-real (not about a multiplicity-one discrete Euler product with a pole and Axiom A at
1/2 + ε), and for cocompact Z_Γ (not about an Euler product with an FE, density and Weil positivity). What is left is the
brick in its ζ-only form (KT53(a)): the Dirichlet series Σ n^{−s} over ℕ with multiplicity one and the Γ_ℝ-FE's phase.
Concretely (F1 §3.1's budget): on ∂D + iτ the approximate functional equation writes ζ as Σ_{n≤x} n^{−s−iτ} plus the
χ-reflected sum, x ≍ √(T/2π); shape recurrence at ∂D is a Kronecker-type recurrence of the phases n^{−iτ}, n ≤ x, which
with ℚ-independent frequencies has measure ≈ (2η)^{π(x)}, far below any unbounded total unless the integers' additive
structure (Poisson on ℤ, the FE's phase) makes the x ≫ log T phases return COLLECTIVELY rather than independently. That
collective return is what no fake offers (their frequencies are random, continuous or lattice-periodic), what the
FF fake offers too well (exact periodicity, rows), and what nobody knows how to prove for ζ at a single disc. The pole
enters as the explicit formula's main term, which fixes the mean of the prime measure but not its phases. Expected,
and consistent with every gate so far: the input does not exist in the literature, and its one-zero form is as hard
as its T^κ form in the only sense that matters, that no tool gives a lower bound. This section proposes no mechanism.

---

## 6. What is not established
- FE-RH's status is reported from open-access sources and arXiv/Crossref listings; Titchmarsh ch. IX–X, Steuding LNM 1877,
  Bagchi 1987/1981, Hejhal, Iwaniec's *Spectral methods* and Selberg 1956 were NOT opened (gated or no scan found);
  statements attributed to them are CITED-SECOND through the sources in `SOURCES.md`. "Nothing found" is a statement
  about this search, not a theorem.
- The cocompact genus-2 object's existence and uniqueness of its small eigenvalue are CITED-SECOND (Buser 1977,
  Schmutz 1991, Otal–Rosas 2009) through the Ballmann–Matthiesen–Mondal survey (READ); the zero correspondence is
  Marklof's Theorem 5 (READ, compact case); the scattering-zero statement for cusped Γ is Friedman–Jorgenson–Smajlović
  and Momeni–Venkov (READ). No universality theorem is cited for the cocompact object. Nothing about it was computed.
- Alpöge–Furman arXiv:2608.13637 is quoted for its own scope statement (§1.4) only; its theorems are not audited here
  and their refereed status is unknown to this track.
- N8 and FF numerics are float (scipy/numpy; N8 cross-checked against mpmath at four points); the N8 recurrence set is
  sampled on a 0.01 grid with 32 boundary points, so "E(T) ⊂ {τ ≤ 0.02}" is a grid statement, with min sup/m = 3.76 as
  the margin; the W1 bounds are exact.
- PP(γ₁) remains conditional (C1, C2) and uncomputed; its pole-side Rouché statement (for F_m at ½ + iγ₁) is a PROVED
  sketch here. BDR-deletion's one-real-zero statement is conditional on QRH(1 − α/2) for ζ (D1 §D.4) and is cited, not
  re-derived.
- Props F1-1 and F1-2 are trivial consequences of W1 and are same-session, unreviewed. The converse of Prop F1-1
  (FE-RH ⇒ no strip-isolated zero) is not established (bb F-N1); it holds only when ζ has finitely many off-line zeros.
- No mechanism toward FE-RH, (W₀) or RH is proposed. conjecture1_proved = False.

## 7. Files
- `F/finite_exceptions.md` (this memo); `F/SOURCES.md` (every source with what was read and local path).
- `F/out/f_onepair.py` → `F/out/f_onepair.json` (N8 and FF recurrence scans; 25 s; BLAS pinned).
- `F/out/finite_exceptions_pre_bbnits.md` (pre-edit copy for revision 2: the version bb judged, md5
  23d4d8fed10b273d7eb2b9c43c858b05; read-only).
- `F/out/finite_exceptions_pre_fn7.md` (pre-edit copy for revision 3, F-N7: the revision-2 memo, md5
  587d978f20eb87ad50c302b90b859e1a; read-only).
- `F/out/refs/` (fetched PDFs and pdftotext outputs; arXiv API listings `arxiv_*.xml`).
