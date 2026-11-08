# FF-1 track D: the Bombieri–Stepanov route against RR-square

Date 2026-10-17. Track D of round FF-1 (brief: `ff1/PLAN.md`, md5 0b7bd730edf9620cb1cddc27358a9db2, :91–96;
kill test now KT-FF1 v2, PLAN.md Addenda 5–6, user-approved). AI work, not reviewed. conjecture1_proved = False. Nothing
here is progress on RH. Read-only on `[local path] auditor's tree` and `[Arda checkout]` except the dated addenda the lead instructed
(§8); no Lean built (statements read only).

Revision history. Rev 1 (a100b646, 270 lines) and rev 2 (c677d883, 329 lines: §7–8 added) were reviewed by bb
(`[auditor's tree]/review_ff1/REVIEW_D.md`, md5 71c89dd5; 13 binding items D1–D13 and wording items). **Revision 3 (this
file)** applies D1–D13 and the wording items, folds in the re-read against KT-FF1 v2 (lead's request; §5bis), and records
the Lemma S step 2 result (`ff1/D/lemma_s_step2.md`). Pre-edit copy `out/compare_pre_rev3.md`, md5 c677d883.

Labels: PROVED / COMPUTED / CITED-READ (I read the source at the cited lines) / CITED-SECOND (cited through another memo)
/ CONJECTURED / SPECULATIVE. Quotations are verbatim only where marked "verbatim"; otherwise they are paraphrases.

Sources read to EOF: PLAN.md (with Addenda 1–6); CORE.md v2026-10-15.11; `g6_transport.md`; `RR_SQUARE_STATEMENT_2026-10-12.md`;
`BS_TEMPLATE_2026-10-12.md`; the Lean under `[auditor's tree]/rr_square/lean/` (`RRSquare.lean`, `RRSquareFF.lean`,
`RRSquareLink.lean`, `AxiomGuardRRSquare.lean`, `WeilFormDefs.lean`, `LemmaSCore.lean`); the RR-square follow-ups
(`TROPICAL_SQUARE_2026-10-12.md`, `LEMMA_S_STEP0/1_2026-10-13.md`); `gate8/g8_cc_square.md`;
`gate5/g5_genus_window.md`; REVIEW_D.md; REVIEW_KTFF1.md. Read at the cited lines: Arda rvm_bridge
`PFConverseC.lean`, `PFConverseD.lean`, `AxiomGuardRvMBridge.lean` (checkout `[Arda checkout]`, commit d612435cb, 2026-10-16);
`g6_ff_dictionary.md`; `FUNCFIELD_FILTER_2026-10-12.md`; `ASSESSMENT_RH_2026-10-12.md`; `KT_INDEX.md`;
`wall6/Q1/dictionary.md`; `wall7/I/integrality.md`; `gate3/g3_near_kernel.md`.

## 0. The two objects being compared

**BS over Z** (the FF-1 candidate class, PLAN.md:34–36): a transcription of Bombieri–Stepanov using three ingredients
(BS_TEMPLATE:10–13): (1) Riemann–Roch on the *curve itself* (a dimension count for functions with bounded poles);
(2) Frobenius, so an auxiliary function built from q-th powers vanishes to high order at every F_q-point;
(3) amplification over F_{q^m} at fixed genus, plus a covering trick. The correction (BS_TEMPLATE:82–89) names what a
transcription needs and lacks; PLAN.md:14–18 numbers them (i) an RR whose degree is separate from the scale, (ii) a
Frobenius vanishing lemma, (iii) a fixed-genus tower, and quotes "none of these exists over Z". BS needs no square
(BS_TEMPLATE:10). Bombieri, Sém. Bourbaki 430, is CITED-SECOND here (via BS_TEMPLATE:15–16 and REVIEW_KTFF1 K2, whose
referee read it from Numdam).

**RR-square** (`RRSquare.RRAxioms`, RRSquare.lean:29–48, plus `RRAxiomsBounded` :51–54 or `RRAxiomsDomain` :128–130):
for one window, V = graph span with Weil's pairing B, f = f₁ + f₂ the degree class; `Div ⊇ V` via ι; `deg` vanishing
on `Prin` and restricting to B(·,f) (:30–33); `eff` (:46); `compat` (:48); the RR index identity with Serre duality
substituted, for every v ∈ V and every n ∈ ℕ (:43–44):

    h0(ι(n•v)) − h1(ι(n•v)) + h0(K − ι(n•v)) = ½ n² B(v,v) − ½ n a(v) + χ

with h0, h1 ≥ 0 (:37–38) and either a degree bound h0 X ≤ β(deg X) (:54) or no zero divisors (:130). Kernel-checked per
the memo (13 theorems, standard axioms only: RR_SQUARE_STATEMENT:85; the guard file AxiomGuardRRSquare.lean:5–17 lists
the prints; the guard's output was not seen here and the island was not rebuilt): `hodge_index` (:57–117),
`hodge_index_of_domain` (:193–219), `countermodel` (:407–409), `collapse` (:304–306), `weil_positive_of_rr`
(RRSquareLink.lean:29–39; Bounded branch only). On Arda main the Domain branch and the passage to RH are in rvm_bridge:
`RRWindow` (PFConverseC.lean:270–286, with `ax : RRAxiomsBounded ⊕ RRAxiomsDomain`), `RRWindow.weil_positive`
(:291–303, via `hodge_index` or `hodge_index_of_domain`), `rh_of_rr_windows` and `rh_iff_exists_rr_windows`
(PFConverseD.lean:138–155), guard prints at AxiomGuardRvMBridge.lean:2429–2433 (all CITED-READ at d612435cb; no `sorry`
in either file).

The sign source in both routes is the same classical pair: **degrees are invariant under linear equivalence**
(principal divisors have degree zero) and **effective divisors have positive degree**. BS: PLAN.md v2 item 1 names the
three positivity uses in Bombieri 430 (the independence lemma, the target upper bound plus the product formula in the
dimension count, the final zeros = poles count; REVIEW_KTFF1 N3). RR-square: `deg_prin` (RRSquare.lean:33; this is the
degree invariance of g6_transport.md:119) and `eff` (:46), which is g6's facts 1 and 2 together (g6:113–114); the `Eff`
predicate itself is unconstrained in the Lean (:34). The ample class is "the single ingredient that produces the sign"
(g6_ff_dictionary.md:40, verbatim fragment; :31). BS applies the pair on the curve; Grothendieck on the surface.

## 1. Which of the three missing BS ingredients does RR-square supply? (checked, not repeated)

### (i) Degree separate from scale: RELOCATED into an unfilled axiom, not supplied

Gate 6's claim (g6_transport.md:183–189): Grothendieck takes n → ∞ at a fixed divisor, so the window and K_L, χ_L stay
fixed; "The multiple n is a degree independent of the scale, which is exactly what g5 and BS lacked" (verbatim). Checks:

(a) **Formal (PROVED, read in the Lean).** `rr` is quantified over all n with `K`, `a`, `χ` fields of the structure,
hence fixed per structure (RRSquare.lean:39–44). `hodge_index` chooses its n *after* those constants: `exists_nat_ge
((|a0| + 2(|χ| + |M|) + 2)/c)` with M = β(deg K) (:62–66), then uses `bound` at K − n v (:77–78), `h1_nonneg` (:80),
`eff` (:95), `deg_prin` (:98–100) and `compat` (:107). `hodge_index_of_domain` likewise fixes M = h0(K + K) (:198) and
takes n from `rr_rhs_large` (:200). There is no window parameter L anywhere in the Lean (REVIEW_D L6); "window" is the
memos' reading of one structure. So n is decoupled from whatever the structure's scale is. The claim is correct as g6
labels it: "PROVED as a statement about the argument" (g6:183).

(b) **Semantic (PROVED, elementary).** n•v has the same support as v, so the prime powers the window form reaches
(≤ e^{2L}, g5_genus_window.md:49) do not change as n → ∞. The gate-5 coupling "nullity/degree = 1/(2L)"
(BS_TEMPLATE:87) is a fact about dim V_L versus the zero count at the window's resolution; it persists, but RR-square's
amplification parameter is orthogonal to both (g6:84–87: step 5 fails harmlessly).

(c) **But the ingredient is a hypothesis, not an object.** `rr` is a *field* of `RRAxioms`. No square constructed
without the zeros is known to satisfy it; the models that `collapse` provides under RH (RRSquare.lean:304–306) do fill
the axioms but are circular (RR_SQUARE_STATEMENT:57–61; REVIEW_D L8). Four squares are on record (CC's square of the
arithmetic site, Haran's surface, Durov's square, Borger's product; g6:211–215), and only CC's has been tested axiom by
axiom: gate 8 marks `rr` "UNDEFINED / OPEN" and `h0` "UNDEFINED on the square" (g8_cc_square.md:19, :25). Lemma S step 1
proves (elementary; Lean core LemmaSCore.lean:64–73) that on the compact single-orbit square X_p graph classes carry no
Cartier divisor (LEMMA_S_STEP1:6–12, :27–28), so h0(nΓ) is not even defined there. So RR-square turns "(i) ABSENT over
Z" into "the `rr` axiom for a square constructed without the zeros is OPEN". That is a relocation of the gap with one real
gain: the relocated gap is not blocked by the scale–genus coupling, because the window genus enters only at O(n) and O(1)
(g6:186–188).

(d) **Where scale re-enters RR-square (observation here, from Lemma S step 1).** STEP1:29–38 shows that on X_p graphs
become divisors only on the cylinder Y_p, non-compact along the scaling flow, or with Frobenius-twisted gluing absorbing
the monodromy 1/p per diagonal loop; STEP1:43–45 then states, without a label, that any characteristic-one square with
Cartier graph classes must be one of the two. So the free n lives on an object whose divisor theory must itself be
non-compact or twisted in the scale direction, the same direction the Q2 filter puts the sign on
(FUNCFIELD_FILTER:86–88). Not an obstruction to (i); a constraint on any construction. PROVED for the single orbit
(STEP1 Proposition); the import for a global square is FF-1's CONJECTURED label, not STEP1's. Lemma S step 2
(`lemma_s_step2.md`, §3–4) adds: for every character twist, at least one fibre class loses its coefficient by the same
monodromy, so no compact character-twisted single orbit carries ξ₀, ξ₁ and the graphs together.

**Verdict (i):** supplied as the *shape of a requirement*, not as a theorem. PLAN.md:24–25's "gives a degree separate
from the scale" should be read, and quoted in the gate, with g6's own label "PROVED as a statement about the argument".
Under KT-FF1 v2 this is "the 5a shape" (§5bis).

### (ii) Frobenius high-order vanishing: NOT supplied and NOT needed

Weil/Grothendieck never use a vanishing-order lemma. Frobenius enters only through the graphs Γ_n and their intersection
numbers Γ_m·Γ_n = q^{min} N_{|m−n|}, where q^{min} is the purely inseparable multiplicity and the transversality of the
fixed points of F^k comes from dF = 0 (g6_ff_dictionary.md:47–50). RR-square's axioms contain no sections as objects at
all, only real dimensions h0, h1 (RRSquare.lean:35–36), so "vanishing order of a section at a point" is not expressible.
Over Q the trace-side shadow of (ii) is available: the fixed-point weights 1/|1−u|_p at p (PROVED mod (L)) and
|u|^{1/2}/|1−u| at ∞ (g6:66–72; g6 table row 3, :21). The section-side (ii) remains ABSENT (BS_TEMPLATE:62 "PARTIAL: the
additivity exists; the vanishing-order lemma is ABSENT", verbatim) and RR-square does not change that status.

### (iii) Fixed-genus tower: NOT supplied; REPLACED by a covering family of windows

BS amplifies by base change F_q → F_{q^m} at fixed genus. RR-square has no base change: the amplification is n → ∞ in one
structure, and the passage to RH is a family of `RRWindow`s covering every pole-free test (PFConverseD.lean:138–155,
CITED-READ; the family is an arbitrary covering family, with no window parameter in the Lean), each with its own finite
K, a, χ. The per-window genus grows with the window (archimedean negative index ≈ 2Lr₀/π, near-kernel ≈ 2e^{2L}, weighted
≈ 2L²/π; g6:187–188) and that is harmless because each window is closed separately. So the "tower" is in the covering
family and the "amplification" is in n, decoupled. This is a genuine structural difference from BS, not a supply of (iii).

**Summary of §1.** RR-square supplies none of (i)–(iii) as theorems. It dissolves the need for (ii) and (iii) by using a
different proof (Hodge index via RR on the surface instead of BS on the curve), and it relocates (i) into the open axiom
`rr`, where the scale–genus coupling no longer bites. The obstruction that stopped BS on 2026-10-12 is *bypassed by the
shape of the argument*, not *overcome by any new object*.

## 2. Does a BS-style argument inside RR-square's setting need anything RR-square lacks?

Yes, four things, and RR-square lacks all four because it is a dimension-level (numerical) axiom set:

| BS needs | in RR-square's setting | status |
|---|---|---|
| RR on the **curve** with free degree at fixed scale (l(D) ≥ deg D + 1 − g) | only RR on the **square** for n•v, v ∈ V (RRSquare.lean:43–44); no fibre, no restriction map Div(X) → Div(fibre) | LACKING (this is g5's missing object, g5_genus_window.md:140) |
| **sections as functions** with vanishing orders at points | only h0, h1 ∈ ℝ (:35–36); `eff` returns a divisor E, not a section (:46) | LACKING |
| **points as a set** at which to count zeros (N₁) | the point count appears only as the intersection number Γ·Δ = N inside B (g6 row 3) | LACKING |
| **a tower** F_{q^m} at fixed genus | windows are not a base-change tower; constants K, a, χ change with the window | LACKING (not needed by RR-square) |

Conversely BS needs nothing RR-square has beyond the common sign pair (§0): no square, no Div ⊋ V, no Prin, no h1, no
Serre duality. What the two routes share is a **schema** (REVIEW_D D10): a Riemann–Roch lower bound with a free degree
parameter at a fixed scale, on an object built without the zeros, in which "effective ⇒ deg ≥ 0" has content. The schema
is instantiated by two different statements with no known implication between them (§3): the curve-level
l_x(D) ≥ deg D + 1 − g(x) for BS, and the surface index identity `rr` for RR-square. For RR-square the content condition
is Lemma B (g6:129–139; `collapse` RRSquare.lean:221–225, :304–306): H⁰ must be the section space of a sheaf on a
constructed square. For BS the content condition is KT-FF1 item 4 (v2: M exhibits every parameter; a parameter is circular
if its definition or the proof of its bound uses the zeros or an RH-strength prime-side quantity).

## 3. Logical relation between "a BS transcription exists" and "RR-square holds"

Definitions (REVIEW_D D2). **BS-Z** := "a mechanism M passes KT-FF1 v2 AND proves |ψ(x) − x| ≤ (2g(x)+1)√x for ζ with a
non-circular g = e^{o(log x)}" (the conclusion is now item 0 of v2; passing the test alone fixes no conclusion for ζ).
**RR-□** := "a square constructed without the zeros carries an `RRWindow` family covering all pole-free tests".

| statement | status | source |
|---|---|---|
| RR-□ ⇒ RH | PROVED (kernel-checked, Arda main) | per window `RRWindow.weil_positive` PFConverseC.lean:291–303 (both branches; `weil_positive_of_rr` RRSquareLink.lean:29–39 is the Bounded branch alone); family `rh_of_rr_windows` PFConverseD.lean:138–155 (CITED-READ at d612435cb) |
| RH ⇒ ∃ RRWindow family covering the pole-free tests | PROVED (kernel-checked): `rr_windows_of_rh` PFConverseD.lean:138–147, built from `lineWindow` (:119, V = Div = ℝ, f = 0) and `collapse_bounded` (:88, a negative semidefinite B gives a bounded model with Div = V, f = 0, "empty of geometry"), with RH ⇒ Weil positivity supplied by `RvMBridge5.rh_implies_weil_positivity`; so `rh_iff_exists_rr_windows` (:150–155) | CITED-READ. The island's `collapse`/`trivialModel` (RRSquare.lean:246–306) prove only "Hodge index on a given (V, B, f) with B f f > 0 ⇒ a bounded model with Div = V, Prin = ⊥"; RRSquare.lean contains no RRWindow and no RiemannHypothesis |
| hence "∃ RRWindow family" ⇔ RH; the existence form is dead as a target | PROVED; killed by KT1 ("RR-square existence") | RR_SQUARE_STATEMENT:57–61; PFConverseD.lean:148–150 (docstring: "the existence form is circular: the content is the construction"); KT_INDEX.md:126 |
| BS-Z ⇒ RH | PROVED as an implication, by the definition of BS-Z | BS_TEMPLATE:84–86 (any g = e^{o(log x)} gives ψ(x) − x ≪ x^{1/2+ε}) |
| bound level: RH ⇔ ∃ g = e^{o(log x)} with the BS bound | PROVED (⇒ Schoenfeld, CITED-SECOND via BS_TEMPLATE:29, :41; ⇐ BS_TEMPLATE:84–86); dead as a target because RH-equivalent, by analogy with KT1 | REVIEW_D D3 |
| model level: RH ⇒ a BS-shaped axiom model with zero-derived genus | UNDEFINED until a BS axiom set is typed; what is on record is the circularity rule: a zero-derived genus is a target, not an input | ASSESSMENT_RH:638–640; PLAN.md v2 item 4 (the loophole g(x) := max(0, (\|ψ(x) − x\|/√x − 1)/2)) |
| BS-Z ⇒ RR-□ | NO KNOWN IMPLICATION. A BS transcription builds no square; the only bridge is BS-Z ⇒ RH ⇒ `rr_windows_of_rh`, whose windows are not "constructed without the zeros" | BS_TEMPLATE:10; PFConverseD.lean:84–92 |
| RR-□ ⇒ BS-Z | NO KNOWN IMPLICATION. RR-square has no fibre restriction, sections, points or tower (§2); the bridge again runs only through RH | §2 above |
| over F_q | both are theorems (Weil 1948; Bombieri 1973/74), by different proofs; neither is derived from the other | g6_transport.md:257 (Weil FROM MEMORY); Bombieri CITED-SECOND (REVIEW_KTFF1 K2) |

**Answer.** Neither strictly weaker nor the same bet. They are **strictly different bets sharing one schema** (§2) and
one sign mechanism (§0). Both are constructions and not exists-Props, on different grounds: RR-square by `collapse` and
`rh_iff_exists_rr_windows` (PROVED), BS by KT-FF1 item 4 as a rule (the bound-level equivalence above is PROVED; a
model-level collapse is UNDEFINED until BS is typed). They differ in the object to be constructed (a curve-like object
with a scale-filtered genus and a Frobenius vanishing lemma, versus a square with Cartier divisors, Prin, and an RR index
identity) and in their named obstructions: BS carries the scale–genus coupling (g5; BS_TEMPLATE:82–89) and RR-square does
not (§1); RR-square carries "there is no intersection theory on any square of Spec Z" (g6_transport.md:31, verbatim
fragment; g8:29–34), excess intersection of all graphs along Δ_B (g8:73–86), and "graphs are not Cartier on the compact
single-orbit square" (LEMMA_S_STEP1:6–12; extended to all compact character twists in `lemma_s_step2.md` §3), none of
which BS faces. In the recorded obstruction ledger RR-square is the *less-blocked* bet, not the weaker or stronger one.

**A SPECULATIVE flag, corrected per REVIEW_D D9, for track E and tracks A/B.** On the integer-kind curve-level RR of genus
0, H⁰(Spec Z̄, O(a·∞)) = {n ∈ ℤ : |n| ≤ e^a} (g6:204–205; the van der Geer–Schoof theta RR is also genus 0, so this is not
"the only" one), a BS auxiliary integer n with p^k | n for every p ≤ x gives ∏ p^k ≤ |n| ≤ e^a, i.e. kθ(x) ≤ a: an UPPER
bound on θ, Chebyshev's direction. KT55's direction rule (wall7/I/integrality.md:383–386) places the Gelfond–Schnirelman
integrality step at a LOWER bound on lcm products, so that step is outside the 0.86441 cap of CORE.md:26–27; only a
one-variable, level-0 lower-bound step (the covering trick) could fall under it. Independently, the genus-0 route is dead
unconditionally: bounded genus contradicts Littlewood (BS_TEMPLATE:36–38), and KT-FF1 v2 item 0 records that the genus-0
transcription |ψ − x| ≤ √x is refuted by Littlewood (REVIEW_KTFF1 K5).

## 4. The smallest statement whose proof would move either route

**RR-square (record, confirmed).** Not an exists-Prop (RR_SQUARE_STATEMENT:57–61; `collapse`; `rh_iff_exists_rr_windows`).
The narrowed char-one form (RR_SQUARE_STATEMENT:118–124; the domain property holds there CONDITIONALLY, for ℝ_max-valued
sections with product = pointwise sum, a Prop 5.15(ii)-type filtration and Dim a normalised dim_top, :112–116, g8:27;
Engelking pinned TROPICAL_SQUARE:13–21): (i) a square whose sections are ℝ_max-valued functions; (ii) an RR index identity
with Serre duality whose n² term is Weil's form; (iii) effectivity with positive degree on the graph cone; (iv) Prin ∩ V
numerically null. Of these, gate 8 isolates the cheapest piece, Lemma S (g8:174–200), and step 1 has already moved it:
the question cannot be posed on the compact untwisted X_p (LEMMA_S_STEP1:27–28). The statement to test, quoted from
g8:186–189 verbatim (REVIEW_D D7):

> *Claim.* For D in span_Z{ξ₀, ξ₁, Γ_r : r ∈ Q_{>0}}, with Γ_r = {λ₂ = rλ₁} Cartier and ξ_j the fibres:
> 1. the limit exists, and Dim_R H⁰(nD) = ½ n² q(D) + O(n) for D nef, for an explicit quadratic form q;
> 2. Dim_R H⁰(D) + Dim_R H⁰(−D) ≥ ½ q(D) for all such D;
> 3. q is identified. It is either the topological form, Γ_r·ξ₁ = 1, or CC's real-degree form, Γ_r·ξ₁ = r.

restated on a model in which the graph classes are Cartier: the Frobenius-twisted X_p or the compactified cylinder Y_p
(STEP1:29–38; "step 2 is the section count on the Frobenius-twisted (or compactified-cylinder) model", STEP1:49–50
verbatim). Neither model existed on the record: the twisted divisor theory was a sketch (STEP1:36–38) and Y_p has no
cone-point compactification (STEP1:33–35). ASSESSMENT_RH:1319–1323 recorded step 2 on Y_p as DEPRIORITISED and predicted
ζ-blind. So the statement was **posable once a model is defined**, and it is **non-circular**: it never touches the
zeros, so `collapse` does not enter (g8:176–178 said "decidable either way" of the ill-posed compact version; the correct
word is non-circular). Candidate forms for q: topological (Γ·ξ₀ = Γ·ξ₁ = 1), CC real-degree (Γ·ξ₀ = 1, Γ·ξ₁ = μ,
Γ·Γ′ = 0), and mixed area, which shares CC's real degrees and differs only in Γ_μ·Γ_ν = |μ − ν| (STEP0:8–18).

**Result of step 2 (`lemma_s_step2.md`, this round; AI work, not reviewed).** The twisted models of the kind STEP1
describes are twists by a character χ of (p^ℤ)² with χ(δ) = p. For every such character at least one of ξ₀, ξ₁ loses its
coefficient by the monodromy argument of step 1 (PROVED, supports in general position), so g8's span is never a span of
Cartier classes on a compact character-twisted single orbit. The one twist that keeps ξ₀ is the untwisted X_p in the
chart (t, s) = (λ₂/λ₁, 1/λ₁), with Γ_μ turned into fibres of the second factor (PROVED). On span{ξ₀, Γ_r} the Dim-growth
pairing is rank 2, signature (1, 1): Γ_μ·Γ_ν = 0, ξ₀·ξ₀ = 0, ξ₀·Γ_μ ∈ [μ, μ(1 + 1/p)²] (PROVED bounds; COMPUTED checks).
Topological and mixed-area forms are excluded there; the shape is CC's real-degree form against the one surviving fibre.
The Hodge index holds trivially and the pairing cannot be Weil's (rank 2 against min(n, r)). The ζ-blind prediction is
confirmed on compact models, by a sharper mechanism than predicted. Y_p is not treated. Step 2 cannot separate ζ from DH.

A second RR-square item is not a theorem but an axiom to append: **axiom 6**, "graphs are effective and distinct
effective prime divisors meet ≥ 0" (RR_SQUARE_STATEMENT:63–67), which FK3 violates decidably
(`FK3_graphs_meet_negatively`, RRSquareFF.lean:116). It is a place where the clause of g6:125 that involves Λ could be
typed (§5); it has not been shown to be the only place (REVIEW_D L7).

**BS over Z.** The smallest statement is g5's missing object made non-circular: *a scale-filtered Riemann–Roch lower bound
l_x(D) ≥ deg D + 1 − g(x) on an object built from Spec Z without the zeros, with deg D free at fixed x and
Ω(logloglog x) ≤ g(x) ≤ e^{o(log x)}* (g5_genus_window.md:138–142; BS_TEMPLATE:33–37, :68–71, :84–89; = KT-FF1 v2 items
5a and 5b). Both proved RRs fail the window (genus 0 bounded, union of C_p genus π(x); BS_TEMPLATE:35–40), so as of the
record there is no candidate object on which to state it; track B owns that search.

**Common schema.** An RR lower bound with a free degree at a fixed scale on an object built without the zeros, in which
"effective ⇒ deg ≥ 0" has content; instantiated by two non-implying statements (§2). For RR-square the single-orbit
instance is now settled negatively (step 2); for BS it is not posable on any object on record.

## 5. KT-FF1 items 5 and 2 run against RR-square as stated (v1 wording; re-read under v2 in §5bis)

### Item 5 (v1: degree separate from scale; PLAN.md:53–55) — shape only, with a wording note

RR-square's amplification parameter is n in `rr` (RRSquare.lean:43–44), free at a fixed structure; `hodge_index` and
`hodge_index_of_domain` choose n after the structure's constants (:62–66; :198–200). PROVED for the formal argument. Two
notes: (1) item 5 (v1) speaks of "the scale x at which ψ(x) is bounded"; RR-square never bounds ψ(x) at a scale, it
bounds Weil's form on each window (RRSquareLink.lean:29–33) and reaches RH through the covering family; the item's
purpose clause ("so that BS's amplification step has something to amplify") has no counterpart in RR-square (REVIEW_D
K11); (2) no object fills the axioms non-circularly (g8:19, :25; LEMMA_S_STEP1:6–12). bb's ruling (REVIEW_KTFF1 K4)
resolves the "scale" question against the window reading; see §5bis.

### Item 2 (fails on DH at a named step that uses the Euler product; PLAN.md:44–48, v2 item 2) — INCOMPLETE as typed; construction level "would use"

*Does RR-square prove a false bound for DH?* No. DH's number-field window form has a positive primitive direction once
the window resolves the off-line pair: gate 3 finds the bottom even eigenvalue negative from L* ≈ 1.713
(g3_near_kernel.md:129–130, COMPUTED, not certified; ASSESSMENT_RH:1019). (g6_ff_dictionary.md:35, "off-circle
eigenvalue pair ⇒ positive primitive direction, Hodge index violated", is the function-field control DH1–DH3, ffdict:85;
`FK2_hodge_fails`, RRSquareFF.lean:129–132, is likewise a function-field object.) By `hodge_index` in the contrapositive
(Bounded branch) and by the contrapositive of `hodge_index_of_domain` (Domain branch), as in `FK2_no_model`
(RRSquareFF.lean:135–140), no `RRAxiomsBounded` or `RRAxiomsDomain` structure exists on DH's window span for any ι. So
RR-square's conclusion fails on DH. Consistent, not refuted.

*At which named step, and does it use the Euler product?*

- As typed (axioms 1–5), there is **no step**: on V the axioms are satisfiable iff the Hodge index holds (`collapse`), so
  for DH the system is simply unsatisfiable, and nothing inside it names the Euler product. RR_SQUARE_STATEMENT:63–67
  (sharpening 3, paraphrase): the Euler product, where ζ and DH part ways, enters only through the construction, not
  through the axioms. The blindness is kernel-checked: FK3, on-circle with N₁ = −1 (signed local data), has a model
  (`FK3_model` RRSquareFF.lean:112–113) while `FK3_graphs_meet_negatively` (:116).
- At the construction level the record names fact 2 (g6_transport.md:125). REVIEW_D D11 corrects the identification: the
  `eff` clause "0 < deg E ∨ E ∈ Prin" is a *degree* clause, and on the graph cone the degrees are the prescribed pole terms
  (g6:125 first clause, :155; g8:18), which DH has; so `eff`'s second half HOLDS for DH. The clause of g6:125 that
  involves Λ is the second one, "distinct graphs meet with positive local multiplicity at every place" (verbatim), whose
  typed form would be axiom 6. The conflation of the two clauses is inherited from g6:142, :178, :199 and g8:21, and is
  flagged here rather than repeated. Caveat from ASSESSMENT_RH:1018, :1029: signed-graph frustration is equivalent to
  Λ ≥ 0 at the edge of the strip only. Λ ≥ 0 is weaker than CORE's "non-negative integer local data" (CORE.md:12–14;
  REVIEW_D M9).
- Under v2's definition of "fail" (first step whose statement is false or whose construction is undefined, with all
  premises true for the fake, and whose own inference uses the Euler product; PLAN.md v2 item 2), the construction-level
  sentence is: a construction of the graph cone with positive local multiplicities **would use** Λ_F ≥ 0 (a named
  consequence of the Euler product in v2/E1), and for DH that construction is UNDEFINED (g8:21: "UNDEFINED. This is where
  the Euler product would enter", verbatim). That is where KT54 (KT_INDEX.md:179) would be satisfied; it is not a
  typed step of any derivation on record.

**Verdict item 2:** INCOMPLETE as typed, with or without axiom 6 (REVIEW_D D12): axiom 6 would be an admissibility filter
that `hodge_index`, `hodge_index_of_domain` and `weil_positive_of_rr` never use, and DH already has no model of axioms
1–5, so a failure at axiom 6 would be redundant and is not where M fails. The typed verdict stays INCOMPLETE until a typed
step of the derivation uses the Euler product. The construction-level "would use" sentence stands, CONJECTURED, with the
anchor g8:21.

EP5 and EPQ2 (no Euler product; CORE.md:41; dictionary.md:355–356: real weights of both signs, non-integral, on all n
resp. on a semigroup in log ℚ): on paper, CONJECTURED, same shape as DH; g6:125 and :199–200 are about DH only. Not run
numerically here. Under v2 the "undefined" clause counts only together with the G run, which is not done here.

### The rest of the calibration set, on paper only (CORE.md:40–44; not re-derived)

| fake | axiom it breaks | where RR-square's construction fails | label |
|---|---|---|---|
| DH | Euler product | construction of the graph cone with positive local multiplicities (g6:125 second clause; g8:21 UNDEFINED) | on paper; CONJECTURED (D11/D12) |
| EP5, EPQ2 | Euler product | as DH | on paper; CONJECTURED (dictionary :355–356) |
| TW | FE + continuation | fact 3 (fibres): the hyperbolic plane f₁² = f₂² = 0, f₁·f₂ = 1 is the pole form of the FE-symmetric explicit formula (g6 row 2, :20; ffdict :22–24) | on paper; CONJECTURED |
| G | single pole + Ramanujan | fact 3: the degree class assumes exactly the two pole terms at s = 0, 1 (RR_SQUARE_STATEMENT:14) | on paper; CONJECTURED |
| N8, ζ_A | real weights | **NOT PASSED** (REVIEW_D D6). No RR-square step uses integrality (type II real dimensions), and the effective-cone condition holds for them (Λ_F ≥ 0, dictionary.md:424 row 10 lists them as holding one-signed atoms). Both have off-line zeros (dictionary :367, :386) and no functional equation, so the construction must fail somewhere, probably at fact 3 (FE): a step at the wrong axiom. Calibration fails at this fake. | on paper |
| BDR-deletion, PT2 | no FE / support | as TW: fact 3 and the dictionary B = −(1/ℓ) × Weil form need the symmetric pairing | on paper; CONJECTURED |

Clause (ii) of the closure rule (consistency with the verified zeros of the quadratic ζ_K) is not run here (REVIEW_D K13).

Items 3 and 4 (v1), for completeness. Item 3: the n² coefficient of `rr` is Weil's form, which sees positions
(`cs_span_check.py` curve PSD vs fake −1.5e3, g6:58–62, :228–231; FK2 vs G2F5 in Lean); but this rests on B being Weil's
form by definition, which KT1 treats as fatal (KT_INDEX.md:126; REVIEW_D K7), so it is not a pass of anything. Item 4:
**OPEN, met only by the wording of the conjecture** ("constructed without reference to the zeros",
RR_SQUARE_STATEMENT:16–17): no dimension is defined on any square (g8:19, :26) (REVIEW_D D13).

## 5bis. Re-read against KT-FF1 v2 (PLAN.md Addenda 5–6; REVIEW_KTFF1 K4–K7, E1)

- **RR-square's status, in v2's words (PLAN.md Addendum 5, "RR-square (K4)", verbatim):** "has the 5a shape (n free at a
  fixed window, PROVED as a statement about the argument); 5b does not apply; not a KT-FF1 candidate". Reason: "scale"
  in item 5 is the x at which M bounds ψ(x), and RR-square does not bound ψ at a scale; it is the round's comparison
  (PLAN.md:29–30), not a stop-rule candidate. So D's verdict "item 5 PASS" of rev 2 is withdrawn and replaced by the
  sentence above.
- **Item 2 under v2:** as in §5. The v2 definition of "fail" (first false or undefined step with true premises, own
  inference using the Euler product; "undefined" counts only with the G run; Ramanujan is G's axiom, not an Euler-product
  consequence, E1) sharpens the typed verdict: INCOMPLETE, since no typed step uses the Euler product or Λ_F ≥ 0 or
  integrality. The construction-level sentence is recorded as "would use", anchored at g8:21.
- **Items 0, 1, 3, 4, 6 under v2, for the record (RR-square is not a candidate, so these are notes, not grades):** item 0,
  RR-square states no inequality for ψ with a genus function, so it has no v2 conclusion to record; item 1's negative
  control (the FF fake, |α| = 2.6145 > √3), RR-square fails it at the Hodge index itself, i.e. at its conclusion, not at a
  step that uses the curve, which is KT1's fatal pattern again; item 3 (same-count pairs), RR-square's only step whose
  truth value differs within each pair is again the Hodge index on B = Weil's form by fiat; item 4, OPEN as in §5; item 6
  (Dedekind/Siegel routing), RR-square makes no declaration, consistent with not being a candidate.
- **Anything else in this memo changed by v2?** §1(i)'s verdict is re-labelled "the 5a shape" (unchanged in substance).
  §3's BS-Z definition is v2's (item 0 fixes the conclusion). §6's stop-rule sentence is rewritten: the stop rules are
  round-level (the user's condition on items 1 and 2; the lead's screen on items 4 and 5); RR-square is not a stop-rule
  candidate, so there is no "stop rule for the BS route" to fire or not fire (REVIEW_D D8).

## 6. Recommendation (a recommendation, not gate text; REVIEW_D K12)

Name **RR-square, in its narrowed characteristic-one form**, as the live bet of the round, and record the BS
transcription as **blocked at KT-FF1 v2 items 5a/5b pending track B** (a candidate lacking item 5 FAILS item 5, with the
item named; it is not "out of scope"). Reasons:

1. The obstruction that stopped BS on 2026-10-12 (degree and genus grow together, g5; BS_TEMPLATE:82–89) is bypassed by
   RR-square's argument shape, PROVED as a statement about the argument (§1(i)); BS has no such bypass and no candidate
   object on record for its scale-filtered RR (§4).
2. RR-square has a kernel-checked reduction to RH and a kernel-checked circular converse (§3), a per-axiom gap table
   against CC's square (g8), and its single-orbit sub-question is now settled negatively and non-circularly (Lemma S step
   2, §4): the remaining content is the inter-orbit coupling and the Δ_B end. BS over Z has none of these yet.
3. The two routes share a schema, not a theorem (§2). Naming RR-square does not cover the BS route: a BS transcription
   that passed KT-FF1 v2 would need the curve-level statement l_x(D) ≥ deg D + 1 − g(x), which no RR-square result
   supplies, and conversely. The recommendation rests on reasons 1–2 only.

"Live" means least-blocked, not expected to succeed. The gate should also say: RR-square is not progress on RH (it
relocates the gap into the unfilled axiom `rr`; KT1 kills its existence form; the single orbit is now shown ζ-blind);
its item-2 verdict is INCOMPLETE as typed; item 4 is OPEN; and the default verdict remains NO (CORE.md:43–44). If the
round's stop rules fire (no candidate passes items 1 and 2, or items 4 and 5, on paper), this memo's §3 table is the form
fit for the obstruction paper: two constructions, one sign mechanism, one shared schema instantiated by two non-implying
statements, one obstruction (scale–genus) that bites only the curve-side route.

## 7. The next construction step on RR-square ground (now ours; PLAN.md Addenda 1 and 3) — DONE for one orbit

Rev 2's §7 proposed Lemma S step 2 on the Frobenius-twisted single-orbit square. It has been run on the statement as
corrected by REVIEW_D D7 (§4 above) and is reported in `ff1/D/lemma_s_step2.md` (scripts and exact outputs
under `D/out/step2/`). Outcome, in one line each:

1. Fibre-plane sanity check: q(ξ₀, ξ₀) = q(ξ₁, ξ₁) = 0 (PROVED); q(ξ₀, ξ₁) ∈ [1, (1 + 1/p)²] (lower bound PROVED by a
   tropical Künneth injection built from CC Lemma 5.19's extremals, COMPUTED for p = 2, 3, 5; upper bound by the
   gradient-box count, not sharp): a hyperbolic plane, as expected (STEP0:45–47), with the constant open.
2. No compact character-twisted single orbit carries ξ₀, ξ₁ and the graphs together (PROVED; general position); the
   graph-keeping twist is a change of chart under which graphs are fibres, so on span{ξ₀, Γ_r} the pairing is rank 2,
   signature (1, 1), real-degree-shaped against the one surviving fibre, with Γ_μ·Γ_ν = 0.
3. Decision rule: Lorentzian branch, degenerate sub-case; ζ-blind, confirming ASSESSMENT_RH:1319–1321's prediction on
   compact models; `hodge_index_of_domain`'s contrapositive does not fire; Weil's pairing cannot live on a single orbit.
   Step 2 cannot separate ζ from DH and does not try to. Y_p (needs an end-compactification) is not treated.

What step 2 leaves: the two-orbit coupling at rational ratios and the Δ_B end (g8:88–93, :116–117, :197–200,
SPECULATIVE), and a definition of Dim on a compactified Y_p. Neither is attempted in this round.

## 8. Addenda to inherited files (applied 2026-10-17 on the lead's instruction, PLAN.md Addenda 1 and 3, in REVIEW_D §8's corrected forms)

Each target was copied first to `<dir>/out_pre_ff1/<name>_pre_2026-10-17.md`; a dated "Addendum (FF-1, 2026-10-17)"
section was appended; no original line was edited. md5 before → after:

| file | rows applied | md5 before | md5 after |
|---|---|---|---|
| `gate6/g6_transport.md` | 1 (:164–171: countermodel refutes the dimension-level form; "PROVED implication" holds with the degree bound or domain axiom), 2 (:155–157: "type II" is CC's label; the parenthetical conflates two realisations; refuter's corrected text), 3 (:183–189: no square constructed without the zeros is known to satisfy `rr`; collapse models circular) | 40290222 | 3b10223c |
| `gate8/g8_cc_square.md` | 4 (:100–117: the conditional result stands for the disjoint pairing; the heading over-reaches; mixed area has the same real degrees and satisfies Hodge; local p-term counts unaffected), 5 (:180–189: Γ_r not Cartier at :186, STEP1 Proposition; twisted and cylinder models not defined in CC; mixed-area form Γ·ξ₀ = 1, Γ·ξ₁ = μ, Γ·Γ′ = \|μ − ν\|) | 5a1be0a3 | 63ee7b70 |
| `[auditor's tree]/rr_square/RR_SQUARE_STATEMENT_2026-10-12.md` | 6 (:118–124: single-orbit result PROVED, general import CONJECTURED, bears on (iii)–(iv); refuter's corrected text, as a dated addendum under Addendum 3) | 130e5da9 | 0849ea8a |
| `[auditor's tree]/bs_template/BS_TEMPLATE_2026-10-12.md` | 8 (:88–89: cross-reference; (i)–(iii) numbering defined as PLAN's; "(iii) is REPLACED by a family of windows"; cited memo labelled AI work, not reviewed) | 8fd5d7a9 | c3f5035c |

Row 7 (RR_SQUARE_STATEMENT:30 and STEP1:55–57) is DROPPED: neither target is stale (the Arda-main guard imports
LemmaSCore and prints its four theorems, 926d416a1; REVIEW_D §8 row 7). Row 3 also calls for a note at
`ff1/PLAN.md:24–25` and :92–93; PLAN.md is the lead's file, and the proposed text is in the lead's summary.

Nothing in §7–8 changes §1–6. conjecture1_proved = False.
