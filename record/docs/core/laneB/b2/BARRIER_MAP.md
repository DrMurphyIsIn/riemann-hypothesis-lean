# The sign-source barrier map

Lane B2 (RH programme), 2026-11-05. Internal document only. A negative-results map, written for a mathematically literate reader
who is new to the programme. It explains why every construction tried so far fails to supply a sign for Weil's quadratic form R
(equivalently, RH via Weil positivity), and where each one fails. AI work; the document itself is not bb-reviewed.

**Nothing in this document is progress on RH. conjecture1_proved = False.** Every claim below carries the label its source gave it
(§5); the document adds no theorem of its own. Where it compresses a source it says so and points at the source.

Sources, pinned by md5 at the time of writing (paths relative to the internal tree):

| short name | file | md5 (first 8) | version / status |
|---|---|---|---|
| CORE | CORE.md | 066f9c35 | v2026-11-05.18.4 (234 lines). Lines ≤ :103 are the same in v18.3 (4e1e852a) and v18.4; the new item (Derived sign lost) sits at :104–127 and everything below it shifted. Line numbers in this document are v18.4's (CORE's own rule: cite its items by name + version, since lines shift at every bump, KT_INDEX.md:30–36) |
| KT_INDEX | KT_INDEX.md | 9859ad51 | v2026-11-05.16, KT1–KT82 |
| GATE_ESC1 | next1104/esc1/GATE_ESC1.md | 17d43f9f | 2026-11-04; "AI work, not reviewed by bb" (:3); its Thm A1 since bb-verified at source, over Spec ℤ (2206.14242v2 §6.2 pp. 89–91 and (0.3.6); CORE v18.4 :118–119; REVIEW_SYN2_WITNESSES) |
| B1 | laneB/b1/MEMO.md | 494a75a1 | Arb certification of the sign of Suzuki's g_θ, θ = 2 (lane B1, 2026-11-05); bb-reproduced on a second contour and by Suzuki's §4 series (REVIEW_SYN2_WITNESSES Addendum) |
| SYN2 | synthesis/REVIEW_SYN2_WITNESSES.md | a35bc2de | bb's verification of SYNTHESIS note 2's three witnesses, with W-1 (normalisation) and W-2 (pole factor) |
| NIP1 | nip1/SCOPE.md | 85fdb5e3 | rev 2 after bb R1–R5; Lemma K and Theorem N1 bb PASS (nip1/REVIEW_NIP1_N1.md ac87d68f, Add.1 :128, :158) |
| HAR1 | har1/PLAN.md (95869b8b), har1/H1/H1_memo.md (8d4ef2a9), har1/REVIEW_HAR1_H1.md (1aacce9e) | | round closed at KT1 (KT_INDEX :207) |
| GATE_SQ1 | sq1/GATE_SQ1.md | f8b35849 | verdict NO; bb REVIEW_GATE_SQ1 dab118bd; KT81 |
| GATE_SQ2 | sq2/GATE_SQ2.md | 383be244 | verdict NO; bb REVIEW_GATE_SQ2 5c9c04bd; KT82 |
| GATE_ORTH1 | orth1/GATE_ORTH1.md | a54decbd | bb PASS c1d3d337; **USER DECISION 2026-11-05: HOLD OPEN** (:3); reported here as "round held open, not closed" |
| EXOTIC | review_1104/EXOTIC.md | d225b299 | scout, "AI work, not reviewed by bb" (:4) |
| AUDIT | review_1104/AUDIT.md | ebc2d5c0 | "AI audit, NOT an operator read-back" (:3) |
| SCOUT | review_1104/SCOUT.md | aaac8530 | scout, "not reviewed by bb" (:4) |
| SYNTHESIS | synthesis/SYNTHESIS.md | 77d68409 | v5, SYN-1 CLOSED; its generalisations are labelled SYNTHESIS (not theorems) |
| track memos | sq1/{growth 40650018, tower a88c7eb9, habiro ace0e620, rr d91281d9}/MEMO.md; sq2/{cal 5b522c2e, ltower 310ccfa2, lam 73246f34, cm 13e59774, kun 334dd0c9, metric 45478283}/MEMO.md; next1104/he/MEMO.md 7351bbb1 | | each md5 re-computed today and equal to the one its gate cites |

A note on names before we start, because the record re-uses letters and a new reader will trip on it. There are at least four
"Theorem T"s (next1104/he Theorem T, the theta-RR ⇒ Hodge-index mechanism; sq2/metric Theorem T, transported metrics on E×E;
sq1/growth Theorem T′; and Z5's Theorem M is sometimes written next to them), two "Theorem C"s (sq2/cal, the Yuan–Zhang cancellation;
sq2/cm, the Mellin transform of a row), several "Theorem A"s (GATE_ESC1 A1–A3; har1/H1 Theorem A; sq2/cm Theorem A; dq1/W1C Theorem A),
and two "Lemma K"s (nip1 Lemma K, Krein's extension for the window form; dq1/Y4 Lemma K, the count ν₋ = #off-line zeros, cited by
AUDIT :252). This document always writes the track in front of the letter.

---

## 1. What R is, and what a sign source would have to do

### 1.1 The form

Start with Weil's explicit formula in the variables the record uses (GATE_ESC1 :87–89, taken from dq1/Y4 §2.5, CITED-RECORD there).
For a real test function g ∈ W := C_c^∞(ℝ, ℝ) put ĝ(z) = ∫ g(u)e^{izu}du and let

  Q(g) = Σ_z m_z ĝ(z)·conj ĝ(z̄)   (the zero side),  Q = Q_pole + R,  Q_pole = 2 Re(ĝ(i/2)·conj ĝ(−i/2)),  R = W_∞ − Σ_p W_p.

So R is the explicit formula with the zeros on the left and the primes and the archimedean place on the right: the quantity a geometric
construction would have to produce. "Weil positivity" is the statement that the Weil distribution W is positive on convolution
squares, W(f ∗ f̃) ≥ 0 for every f (NIP1 :192, Bombieri's normalisation, pole terms included); on a window of half-width L it is the
same statement for f ∈ C_c^∞(−L, L). Three facts about R are used everywhere below, all on the record (GATE_ESC1 :89–93):

- (F1) R is a continuous quadratic form on W (PROVED, standard).
- (F2) ν₋(R) ≥ 1 unconditionally: R has at least one negative direction (CITED-RECORD dq1/Z5 §3 Prop D(iii); bb REVIEW_Y4 item 4).
- (F3) RH ⇔ ν₋(R) = 1 (Corollary HI′ = Theorem K∞, CITED-RECORD dq1/Z1 §2.4, Z5 §1; trust class T3).

So a proof of RH by this route is a proof that R has exactly one negative direction, and a "sign source" is anything that forces that
count from outside the zeros. Two further facts set the scale of the problem:

- **Lemma W (sq1/growth, PROVED).** For every window L > 0 and height T > 0, the truncated zero side g ↦ Σ_{|Im ρ|≤T}|ĝ(ρ)|² has rank
  between the number of distinct zeros up to T (up to conjugation) and twice that number, and the full zero side has infinite rank on
  every window (growth/MEMO.md :268–276, with bb's precision on the factor two). So R is an infinite-rank form on every window,
  and any finite-rank object can only approximate it (growth :277–281).
- **KT11 (exactness).** On a window of half-width L the true margin of ζ is of order e^{−57L²} and inf W = 0, so any mechanism with a
  uniform positive margin on all windows is wrong for ζ (KT_INDEX :139, paper:566–568). A sign source has to be exact, not merely
  positive.

### 1.2 What a construction must supply

The record states the requirement in three overlapping vocabularies; a new reader should hold all three, because the gates use whichever
is sharpest for the construction at hand.

**The M1/M3 form (Z5 Theorem M, as quoted at GATE_ESC1 :14–16, CITED-RECORD).** (M1) a lattice N(S) with a pairing ⟨·,·⟩, a hyperbolic
plane H, and an ℝ-linear map g ↦ D_g from real test functions with −⟨D_g, D_g⟩ = R(g); (M3) the Hodge index theorem on N(S), proved
from the geometry of S. Then ν₋(R) = 1 and RH follows by (F3). This is Weil's proof for curves over finite fields, transported: the
surface C × C, the graph classes, and the Hodge index theorem on it.

**The six requirements (the brief's list, EXOTIC :18–19; SCOUT :20–22).** (1) a construction, not a definition; (2) a sign independent
of Weil's form; (3) the Euler product used beyond the pole; (4) global coupling of all primes; (5) integrality, not only log p;
(6) sensitivity to phase, not only modulus. Plus calibration: the mechanism must fail on Davenport–Heilbronn (DH) at a named step.

**The He form (next1104/he Theorem T, PROVED there, unaudited; MEMO.md :225–240).** Given, for every n, Euclidean lattices of bounded
rank (T1, T3), an RR identity whose quadratic term is the pairing (T2), and evaluation maps to rank-one Hermitian bundles over number
fields with the product formula (T4), one gets (M, M) ≤ 0. The only sign input is the product formula (remark (b), :237–238). For the
arithmetic square this becomes the four preconditions (he :255–265):
(W1) integral section lattices H⁰(square, D_g^n) with Euclidean norms; (W2) bounded rank of those lattices for the degree-0 classes
(the finite-genus condition); (W3) the RR identity with the M1 pairing as quadratic term and an anomaly τ_n ≥ −O(n); (W4) evaluation on
a horizontal curve with the product formula. Given (W1)–(W4) the sign is the product formula on ℚ and M3 collapses into M1 plus
finiteness (he :266–268). The record's own reading (batch review :108–112, applied in CORE v18.4 :108–110): on genuine arithmetic surfaces
over O_K the product formula DOES supply the Hodge sign; for the square it is (W1)–(W3) that are missing, i.e. the pairing and the
lattices, not a sign axiom.

**The sharpened ESC-1 form (GATE_ESC1 :306–315, PROVED pieces A1–A3, L1–L3, unaudited).** After the three published squares were closed,
an object meeting the escape must have (α) a scheme of definition with infinitely many horizontal components meeting at every prime
(non-noetherian); (β) closed curves beyond the fibres, i.e. an addition; (γ) a pairing on those classes constructed from the Euler
product, not read off R.

### 1.3 The rules that decide a verdict

**KT1 (the derivation guard; KT_INDEX :129, paper:526–528).** "Write down the pairing on the graph span from the candidate's geometry
before comparing with Weil. If the primitive Gram is −Weil by definition, or if the construction's existence follows from RH by
collapse, it is dead." "Collapse" is fixed at paper:520: a sign established without passing through Weil positivity is what is
required. **KT39 (KT_INDEX :167)** is the same guard for "converse" routes: the input object must be defined without RH, and the argument
must visibly break on DH.

**K1 (KT-SQ1 v2.1 item 4, sq1/PLAN.md :67–73, IN FORCE as KT81).** Since R's finite part is already Euler data (C₁·C_n = Λ(n)), the
KT1 risk sits in the archimedean part, the normalisations and the sign. Required: both the finite and the archimedean parts of the
pairing are fixed by the geometry; no parameter is fitted to R or to the zeros; it is ONE object, not a window-by-window family; the
sign comes from the geometry only; towers may rescale by positive factors and subtract only terms PROVED to vanish off the hyperbolic
plane; the relation to R is a THEOREM, not a definition. A pairing that matches R only after a choice made to fit R is posited
(GATE_ESC1 A2). The rest of this document uses "K1" in exactly this sense.

**The closure rule (i)–(v) (CORE v18.4, "Closure rule", :40–54; unchanged since v18).** A mechanism passes the calibration set iff: (i) run on each zoo fake
it FAILS at exactly the axiom that fake breaks, with the failing step named (DH, EP5/EPQ2: no Euler product; TW: FE + continuation;
G: single pole + Ramanujan; N8/ζ_A: real weights; BDR-deletion, PT2: no FE / support); (ii) run on the quadratic ζ_K it is consistent
with the verified zeros; (iii) [positive control] run on Weng's rank-2 zeta W it does NOT fail at any RH-type step (W is RH-true with
no Euler product); (iv) [within-family counterfeits] run on W_T (0 < T < 1) it FAILS where its theory says, and where it claims an
exchange rate, at the order or height that rate predicts; (v) [lift blindness] if its positivity runs through the Weng lift, it says
what distinguishes ξ from Φ = ξ·P at the constituent level. "An empty calibration set is never 'passed'. A gate's verdict is NO
unless a kill test is passed by a mechanism that also passes the calibration set." (:53–54). Clauses (iii)–(v) are new in CORE v18
(2026-11-05) and close a gap AUDIT §5.1 flagged (:264–269): the earlier rule had only negative fakes.

**(Derived sign lost)'s added demand (CORE v18.4 :125–127; see §2.5).** A proposed sign source must also say which of
(i) trivialisation by multiplicativity and (ii) destruction by the completion (the pole factor, or the archimedean place) it avoids,
and why. It is refuted by "a construction whose sign is derived from prime data, is not weight-blind on prime-indexed data in the
sense of (i), survives the completion (the pole factor and the archimedean factor), and is not equivalent to Weil positivity by
collapse (KT1/KT39)".

So the shape of a verdict is always: name the step at which the candidate fails K1 or KT1 or the closure rule, with the theorem that
establishes the failure and the label that theorem carries. That is what §2 and §3 do.

---

## 2. The obstruction families

Each family below is stated as its source states it, with its proved scope, the round and theorem that established it, what it does
NOT cover, and its label. The order follows the brief. The first five are the "sign-source" families proper; the last five are the
analytic faces that any route meets once it leaves geometry.

### 2.1 State-type: Theorem N1 (NIP-1, KT80)

**Statement.** Define a state-type sign source on the window of half-width L as a triple (𝒜, π, φ): a unital *-algebra 𝒜, a
*-homomorphism π from the convolution algebra C_c^∞(ℝ) (x = log of the dilation, so π is a dilation representation), and a positive
functional or weight φ on 𝒜, NOT assumed invariant under any flow, with φ(π(f)π(f)*) = W(f ∗ f̃) for every f ∈ C_c^∞(−L, L) (NIP1
:188–194). Connes's Δ_Λ is of this form (:193–194).

**Theorem N1 (PROVED; bb PASS).** (a) A state-type sign source on window L exists iff W(f ∗ f̃) ≥ 0 for all f ∈ C_c^∞(−L, L), i.e. iff
window Weil positivity holds at L. (b) If the window form is PSD, the set 𝒦_L of positive Radon measures ν on ℝ with
W(f ∗ f̃) = ∫|f̂|²dν on the window is a non-empty convex set (its members are the Krein extensions of the window form); for ANY source,
only φ∘π on the window enters, and that is W; so the content of every source, invariant or not, is the window form and nothing else.
(c) Consequently existence of a state-type source does not discriminate ζ from the zoo (DH has one exactly on L ≤ L* ≈ 1.713, by KT4);
a candidate must present a family ν_Λ ∈ 𝒦_L computed without the zeros together with a DERIVED convergence to Weil's spectral side,
whose limiting equality is the global trace formula (RH-equivalent, Connes 1999 Thm 5); and escape (2) in state form is a KT1 collapse
at every L, since its existence follows from window positivity, which is the (Precision) obstruction (NIP1 :245–262).

The engine is Lemma K (NIP1 :209–243), a self-contained proof of Krein's extension theorem for the window form: a Hermitian distribution
positive on convolution squares of window functions is represented by a positive Radon measure on ℝ. Its inputs are von Neumann's
conjugation criterion, Stone's theorem and the spectral theorem (:283–284). Krein's theorem (Jorgensen–Tian Cor 2.2) and Bochner–Schwartz
are CITED-READ as statements and not load-bearing (:402–404). The sufficiency direction is one line: 𝒜 = L^∞(ℝ, ν), π(f) = f̂, φ = ∫·dν
(:264–266).

**Why it matters.** "Non-invariance buys nothing" (:25–26): M1 §27 had shown that every σ-invariant positive functional gives a
block-diagonal Gram with wrong-signed degree-0 couplings (NIP1 :11–13, CITED-RECORD), so the hope was a NON-invariant state. N1 says
the hope is empty in state form: pulled back along π, every positive functional is a positive-definite function on the dilation group,
and W sees only that. The whole literature of positive functionals attached to ζ (Bost–Connes and its symmetry-broken states,
Fock vector states, Connes's Δ_Λ, Connes–Consani's ζ-cycles and Sonin spaces, the CCM spectral triples, de Branges's condition,
Lagarias's shifted spaces, Burnol's K_λ, Nyman–Beurling/Báez-Duarte/Noor, Hankel–Stieltjes/Toeplitz/Laguerre–Pólya families, Suzuki's
screw line and H(A_a)) is sorted into three bins (NIP1 :17–22, table :288–300): (A) a positive functional whose EQUALITY with W is the
trace formula / outerness statement that is RH; (B) a POSITED condition that implies RH and is FALSE for ζ (de Branges's (3.1)/(3.3),
Conrey–Li's witnesses, now Arb-CERTIFIED at T2: :69–72); (C) an RH-equivalent reformulation whose positivity is a norm, a
zero-detector in KT39's sense, with the explicit floor √(2β₀−1)/|ρ₀| on DH (Prop N3, :343–348; DH floor 0.0091655… CERTIFIED).

**Proved scope.** Everything in state form, on every window, for every object (ζ, DH, EP5, Beurling systems: "Nothing in Lemma K or
Theorem N1 uses ζ … That is the point", :280–281). bb: "N1's conclusion STANDS" (REVIEW_NIP1_N1 :15); rev 2 PASS (:128, :158).
KT80 = KT-NIP1 v1 (KT_INDEX :208: "T1 PROVED, T2/T3 CERTIFIED; round closed negative").

**What it does NOT cover.** (a) Connes's global reduction, type (A), "is not closed by anything here; it is located (M1 §14 … §23:
its RH content is Beurling outerness)" (NIP1 :399–401; AUDIT :186). (b) Anything that is not a state: a geometric pairing, a lattice,
a Hodge index theorem. N1 says nothing about the (Sign source over Z) families of §2.2–2.5; it only removes the C*-algebraic coat
from (Precision). (c) The de Branges refinement in the strict case is a remark, not load-bearing, and cites de Branges Theorem 22
FROM MEMORY for the number (:270–277, :404).

**Label.** Theorem N1, Lemma K: PROVED, bb PASS. T2, T3: CERTIFIED (Arb). The literature bins: CITED-READ at the locations in
NIP1 §1 and §7.

### 2.2 Hecke: Lemma H and Lemma H′ (SQ-1 tower, KT81)

**Statement (sq1/tower/MEMO.md :131–150, :266–278).** Let X = X_0(N) (Katz–Mazur model), ⟨·,·⟩ the arithmetic intersection pairing on
ĈH¹(X)_{μ_N}, T̂_m the Hecke operators (self-adjoint, commuting, satisfying T̂_mT̂_n = Σ_{d|(m,n)} d T̂_{mn/d²}). For any class x̂ let
G(m, n) = ⟨T̂_m x̂, T̂_n x̂⟩ and G̃(m, n) = G(m, n)/√(mn) (the unitary normalisation matching Weil's e_m = m^{−1/2}Γ_m). Then

  (H1) G̃(m, n) = Σ_{d|(m,n)} G̃(1, mn/d²);  in particular G̃(2, 4) = G̃(1, 8) + G̃(1, 2).

Weil's off-diagonal target T(m, n) = Λ(n/m)(n/m)^{−1/2} (prime-power ratios) or 0 has R(2, 4) = R(1, 2) and R(1, 8) ≠ 0, so no scalar
c makes c·G̃ = T on the three pairs (1,2), (2,4), (1,8): c = 0 is forced, with the certified quantitative floor (H2)
max |cG̃ − T| ≥ (log 2)/(3√8) = 0.0817 (Arb). That is Lemma H (:143–150). Lemma H′ (:266–278) is the theorem-grade form within K1's
admissible normalisations: for every Hecke Gram the defect operator Φ[G̃_N] = 0, while Φ[T] lies at certified distance from the
pole-plane span on the pairs (2,3), (2,4), (2,6), (2,8), giving the uniform pointwise error floor

  max |c_N G̃_N − P_N − T| ≥ 0.027229 (s_m = m^{−1/2}) resp. 0.043703 (s_m = σ(m)^{−1/2})  for EVERY N, x̂_N, c_N, P_N,

on 11 named entries of the window K = 16. "This is independent of RH, of the weights (Gross–Zagier heights or any other), of N and of
the archimedean metric. A per-label scaling s_m chosen freely would evade the certificate but is itself a fit to R, excluded by K1"
(:276–278). The structural reason (:279–283): Weil's R is a function of n/m, because Frobenius graphs compose as a GROUP (the
dilation group ℚ₊^×), while a Hecke-generated pairing is a Hecke-module form, because correspondences compose as an ALGEBRA; the two
agree only on the Eisenstein character, which is the pole plane itself. GATE_SQ1 :14 records the smeared-window floor ≥ 0.034.

**Proved scope.** N squarefree PROVED (towers along primes are covered); general odd N "CITED-pending" at tower :137–138 (Shimura
Prop 3.32 / Menares Cor 3.8 not read that session); GATE_SQ1 :14 says "general odd N CITED-pending"; CORE's SQ-1 sentence (:86–87)
writes "general odd N CITED". The scattering-function sentence (ζ enters X_0(N) only via φ_{0∞} at s = 1 or on |φ| = 1) is the memo's
CITED-READ, not read by bb (GATE_SQ1 :14). Established at SQ-1 (gate f8b35849; bb REVIEW_SQ1_TOWER e3488198 delta PASS); KT81.

**What it does NOT cover.** (a) Configurations that are not Hecke-generated: CM points of varying discriminant on X_0(N) are "OPEN,
no mechanism; not Hecke-generated so Lemma H silent" (tower :103; GATE_SQ1 :47). (b) The Habiro/cyclotomic truncation, whose forced
structure IS dilation-invariant (C_a·C_{ap^k} = φ(a)log p depends on the ratio) but has finite rank 2 per level, so Lemma W, not
Lemma H, is what stops it (tower :288–292; that is track habiro, §2.5 and §3). (c) Label scalings other than m^{−1/2} and σ(m)^{−1/2}:
these are not covered by the certificate, they are K1-excluded (GATE_SQ1 :14).

**Label.** Lemma H, H′: PROVED (N squarefree) + CERTIFIED (Arb floors); bb delta PASS. The Hecke identity itself is FROM MEMORY as
standard and CHECKED exactly on S_2(Γ_0(1009)) (tower :139–141).

### 2.3 Finite rank: Lemma W (SQ-1 growth, KT81)

**Statement.** Already given in §1.1 (growth :268–276). The consequence that does the work (growth :277–289, PROVED): on a square of
the pre-registered type S the level-n pairing restricted to the window-L classes factors through 2N(T(n)) + 2 functionals, so it has
finite rank, while −R has infinite rank; hence the level-n RR identity is necessarily APPROXIMATE on the window, pointwise in g, never
uniform. Then the KT1 reading: a finite-rank approximation obtained by truncating BY ZEROS (heights ≤ T(n)) is read off R and fails
K1 by construction (GATE_ESC1 A2); a tower truncated on the PRIME side (window 2L = log X, primes ≤ X) does NOT truncate the zeros at
all, since the window-L form already has infinite rank, so its levels have infinite genus unless the archimedean or global structure
supplies the cutoff, "which is exactly what no construction on record supplies (Z5 4.2)" (growth :284–287).

**What the growth track established around it (GATE_SQ1 :13, :21–22).** Theorem T′ (the exact rank condition in bb's D2 form), Theorem S
(a sharp counter-model), Theorem Z (type S is decided by liminf N(T(n))/n = 0); early stop (a) was NOT triggered, so "W2 is not the
obstruction for towers" and the SQ-1 question relocates: "the burden is a prime-defined, finite-rank pairing converging pointwise to
−R with an archimedean part fixed by the geometry (Lemma W)". That sentence is now in CORE (:85–86).

**Proved scope.** Lemma W is a statement about R and about any finite-rank form; it is object-agnostic (growth :293: the growth
theorems mention no L-function). bb REVIEW_SQ1_GROWTH 83e5544d delta PASS.

**What it does NOT cover.** It does not say that no infinite-rank geometric object exists; it says a finite-genus level object can only
approximate R, and names where the approximation must come from (the archimedean/global cutoff). It also does not decide (γ) of §1.2;
"this memo cannot supply it" (growth :289). The SQ-2 tracks (ltower, cm) then used it as the closing step for λ-compatible towers,
whose primitive Gram has rank ≤ 2 at every level (GATE_SQ2 :11, :31–32), and ORTH-1 heightpos used it to close the Néron–Tate form
mnĥ(P) (rank 1; GATE_ORTH1 :21, held open).

**Label.** PROVED; bb delta PASS.

### 2.4 The canonical-height mirror: Theorem M, Theorem K, Faltings–Hriljac (SQ-2, KT82)

This is the family a reader coming from Arakelov theory will recognise fastest, and the one SQ-2 proposed as a unifying name
(GATE_SQ2 :23–30): "torsion has canonical height 0, so the archimedean part cancels the prime side that the finite part derives."

**metric Theorem M (PROVED; sq2/metric/MEMO.md :97–114).** On an arithmetic surface X/O_K with an admissible theory (ONE probability
measure μ on each component of X(ℂ), Arakelov-normalised Green's function g_μ), for two admissible theories μ, ν there are a function u
with dd^c u = μ − ν and a constant c with g_μ(x, y) = g_ν(x, y) + u(x) + u(y) + c, hence

  (D̂·D̂′)_μ − (D̂·D̂′)_ν = deg D′·U(D) + deg D·U(D′) + c·deg D·deg D′,  U(D) := Σ_{x∈D(ℂ)} u(x),

a form of rank ≤ 2 spanned by deg and U, the same on the diagonal. Proof: h = g_μ − g_ν − u − u is harmonic in each variable on a
compact Riemann surface, hence constant. Consequences (:115–121): on ℙ¹_ℤ with the canonical theory the Gram of the cyclotomic curves
C_d is 0 (W2 §5.1: finite part +log|Res|, archimedean part −log|Res|, heights of roots of unity 0), so EVERY admissible Gram is rank ≤ 2,
and rank 1 (U ∝ φ) for S¹-invariant μ; on E/O_K the torsion Gram is Ô²φ_Kφ_K plus a rank-2 form; and "the prime side (lengths at the
finite places) never enters the difference: it is cancelled in every admissible theory by the same archimedean term
−Σ log|Φ_d(ζ)| = −log|Res(Φ_d, Φ_e)| (product formula)". So the mirror is not a stance about λ-invariant metrics; "it is a theorem of
admissible Arakelov theory" (metric :12).

**cal Theorem C (PROVED; = Yuan–Zhang 1304.3538 Example 1.4(3), CITED-READ; sq2/cal/MEMO.md :80–89).** On an abelian variety A/K of
dimension n, every arithmetic intersection number (L̄_0 ⋯ L̄_n) of n + 1 symmetric line bundles with canonical adelic metrics is 0.
Proof in four lines: f = [2] has f*L̄_i = L̄_i^4 and degree 4^n, so 4^n(L̄_0 ⋯ L̄_n) = 4^{n+1}(L̄_0 ⋯ L̄_n). The only nonzero canonical
pairing on A is Néron–Tate on A^∨(K) ⊗ ℚ, i.e. Mordell–Weil data (:91–95). Corollary C1: the SQ-2 design's Gram G_k(α, β) =
(Γ̄_α·Γ̄_β·H̄^{k−1}) on E^k is identically 0, pole-plane entries included; arithmetic Hodge index holds with EQUALITY on the whole graph
span, which lies in the radical; "the sign (S2) is free and empty" (:96–100). Theorem C′: any other archimedean metric makes the Gram
archimedean in every term (:107–110).

**kun Theorem K (PROVED; sq2/kun/MEMO.md :152–172).** K1 (= cal Theorem C with n = 2k): every entry of the codim-k graph Gram with
canonical H̄ is 0 in every codimension. K2, the Beauville-weight form (from the projection formula; the ring-homomorphism input FROM
MEMORY GS 4.4.3 and non-load-bearing): deg(Π x_i) = 0 unless the Beauville weights sum to 2; the graph tower has total weight 0, so
Gram 0 again. The non-zero canonical numbers are exactly those of total weight 2: a constant twist (× a geometric number), two weight-1
Pic⁰ classes (Néron–Tate / Beilinson–Bloch heights), or a chosen weight-2 analytic class; "None of (a)–(c) is prime data, and none is
forced by the geometry" (:165–168). Separately: no arithmetic Hodge index theorem in codim ≥ 2 exists for abelian schemes (Künnemann
1995 reduces it to Beilinson's B, C and D_p and proves only D_1; open as of Oct 2026, Gu Conj 1.1) (GATE_SQ2 :14, :62–64).

**lam Prop C and Prop D; cm §0a (GATE_SQ2 :12–13; lam/MEMO.md :212, :248, :258–260).** On a genuine genus-1 surface E/O_K with CM,
the elliptic Habiro torsion multisections T_𝔞 carry Λ_K in the finite part at good primes (Prop C: exact for 𝔭 | 𝔞, with W2's first-step
defect (1 − N𝔭^{−1})^{−1/2} otherwise; 21/21 resultant pairs checked), "the first instance on record" of ζ_K's prime side appearing
in a finite part on a positive-genus surface; and Prop D (Faltings–Hriljac: Néron–Tate height of torsion = 0) makes the full Gram rank
1, "the archimedean part MIRRORS the prime side". cm §0a (CERTIFIED, cal's pre-registered test): every entry of the 3×3 block
{Γ_1, Γ_π, Γ_π²} on ℚ(i) is 0 by the PRODUCT FORMULA, entry by entry: per torsion annihilator δ the finite part is +log N(δ) and the
canonical archimedean part −log N(δ) exactly; for the primitive δ-torsion divisor the finite part is Λ_K((δ)) and the archimedean part
−Λ_K((δ)). W2's cyclotomic mirror for ζ on A¹_ℤ is the 𝔾_m case (GATE_SQ2 :30).

**Where it leaves the design (GATE_SQ2 :19–36).** The three requirements of a λ-structure square pull against each other on genuine
varieties: a dilation law from commuting Frobenius lifts exists on positive-genus varieties only for CM abelian schemes over O_K (lam,
classification CITED-READ; none over ℤ); with the canonical metrics every intersection of λ-eigenclasses vanishes (cal C, cm B); where
ζ_K's prime side appears, the mirror cancels it (lam D); the primitive Gram of λ-compatible divisor classes has rank ≤ 2 (ltower
Theorem O) so Lemma W excludes convergence; the graph pairing's kernel is four characters of K^× and never |r|^{it} (cm Theorem C): it
carries no information about zeros at any level; and on ℚ(√−5) the design cannot tell EP5 (an RH-false target) from ζ_{ℚ(√−5)} (S4
met, no false pass: closure rule (i) fails). One subtlety a reader must keep (GATE_SQ2 :10, :26–28; bb b5e6a8ec (b)): for the graph
family's triple products on E×E the finite/archimedean split depends on the order of intersection and "only the vanishing totals are
intrinsic"; on the surface E/O_K the pairing of two distinct torsion multisections is proper and its split canonical.

**Proved scope.** Theorem M: every admissible theory (one μ for all classes, per-class constants allowed) on an arithmetic SURFACE; E×E
only through metric Theorem T (transported metrics, canonical Ĥ: "pole plane + identity, world-independent", GATE_SQ2 :15). Theorem C /
K: canonical (λ-invariant, cubical) metrics on abelian schemes, every codimension. Prop C/D: good primes. All bb NO CONFIRMED and delta
PASS (GATE_SQ2 :10–15). CORE carries the whole sentence (v18.4 :88–98, unchanged since v18.3); KT82 (KT_INDEX :210).

**What it does NOT cover (GATE_SQ2 :59–65; metric :98–101).** (a) A per-class measure μ_D = μ + dd^c f_D, i.e. a free function per class:
not covered by Theorem M, and recorded as POSITED (K1 failure), not as an escape. (b) A non-admissible Green's function, likewise a free
function. (c) Settings outside arithmetic surfaces and transported metrics on E×E (the non-canonical-Ĥ remark in metric §3.3 is a
SKETCH). (d) Bad primes in the torsion-multisection family (Prop C covers good primes only). (e) Arithmetic Hodge index in codim ≥ 2:
open, but SUPERSEDED for this design by Theorem K (the canonical Gram is 0 even granted such a theorem). (f) ORTH-1's heightpos class
(held open): ℤ-label division points of an integral non-torsion P on a CM curve with h_K = 1 at good primes escape the mirror, but
only by losing ζ's content: the finite part lives on P's own elliptic-divisibility primes, and the Néron–Tate form is rank 1 by Lemma W
(GATE_ORTH1 :21, :35–37). (g) ORTH-1's defect track, also held open, extends the mirror to adelic-curve settings in named classes
(Thm L, Prop F, Thm S; GATE_ORTH1 :19, :26–30) and leaves O1 (non-Galois-invariant archimedean weights on ℚ^ab) and O2 (uncountable /
pseudo-absolute-value bases) open.

**Label.** Theorem M, Theorem C, Theorem K, Prop D: PROVED; cm §0a and ltower floors CERTIFIED; the λ-structure classification
CITED-READ; Yuan–Zhang Example 1.4(3) CITED-READ; bb PASS throughout.

### 2.5 Derived sign lost: multiplicativity and the completion (CORE v18.4 (Derived sign lost), :104–127; witnesses bb-verified)

This family is different in kind from the four above: it is a SYNTHESIS pattern over the record, not a theorem, and CORE says so in
the item itself (:105). It began as SYNTHESIS note 2 (outside the list, 2026-11-05 morning, "three witnesses, unaudited") and was
promoted to the list in v18.4 the same day, once bb had verified all three witnesses (synthesis/REVIEW_SYN2_WITNESSES a35bc2de) and
two wording fixes, W-1 and W-2, were applied. Its scope is the record through v18.3 (ORTH-1, held open, is not counted). Its statement
(CORE :105–108):

> every construction on record that DERIVES a sign for Weil's form R (or for a ζ-indexed object) from the primes loses it in one of
> two ways, and every construction that sees the zeros carries no sign beyond what verification already gives. (Signs derived for
> other forms can survive, e.g. a non-torsion height; they fall outside this scope because they are not signs for R.)

(i) **Trivialised by multiplicativity** (EXOTIC #2, PROVED; bb-verified with W-1; CORE :111–114; SYN2 :44–62). Index a homogeneous form
of degree d by integers n with Ω(n) = d and take any completely multiplicative positive weight c_n. The generating form is then a
positive diagonal rescaling of a universal form, and its Lorentzian status is that of the universal form for every weight
(Brändén–Huh Thm 2.10). Which universal form depends on the normalisation, and that is W-1: in Brändén–Huh's divided-power
normalisation it is the pure power (1/d!)(Σ_p c_p w_p)^d, Lorentzian for every weight, with Hessian signature (+, 0, …, 0) that says
nothing; in the Euler-product normalisation (the degree-d part of Π_p(1 − c_p w_p)^{−1}) it is the complete homogeneous h_d(c_p w_p),
which bb PROVED and COMPUTED is Lorentzian for NO weight once d ≥ 2 and there are ≥ 2 primes (Hess(∂₁^{d−2}h_d) has a positive-definite
2×2 block). EXOTIC's "(1/d!)(Σ p^{−1/2}w_p)^d" therefore holds only in the divided-power form; either way the Lorentzian /
Hodge–Riemann condition is WEIGHT-BLIND on prime-indexed forms, which is the content. The zeros live in the additive structure
(n ↦ n + 1, the functional equation), which is not M-convex on the exponent lattice (EXOTIC :96–97). ORTH-1's convex track met the
same wall in a different coat: Γ₂ of translation-invariant jump structures against the invariant measure is a square (GATE_ORTH1 :20,
C5(a), citing this clause).

(ii) **Destroyed by the completion: the pole factor, or the archimedean place** (CORE :115–120). Two witnesses. Suzuki's kernel K_θ
(EXOTIC #1, now CERTIFIED, laneB/b1/MEMO.md 494a75a1; bb-reproduced on a second contour and by Suzuki's §4 series, SYN2 Addendum): its
Dirichlet coefficients λ_θ(n) ≥ 0 are exactly the P* clause "non-negative integer local data" made into a kernel, but for θ = 2 the
kernel is negative before log 2, K₂(3/5) < 0 and K₂(13/20) < 0 (CERTIFIED), where K₂ = g₂ alone and no prime has entered; the sign
change of g₂ is certified inside (1/2, 3/5) (g₂(1/2) > 0, g₂(3/5) < 0). W-2 says WHERE the sign is lost, and it is not where EXOTIC
said: Suzuki's γ(s) = ½ s(s−1) π^{−s/2} Γ(s/2) contains the factor exp(−2θ/(s−1)), i.e. ζ's pole at s = 1, and that is the factor that
turns the kernel negative; the Γ(s/2+1)-part alone, inverted by the same Arb pipeline without the pole factor, is POSITIVE at 3/5,
13/20 and 1 (bb CERTIFIED, SYN2 :130–140). Weil's explicit formula books that factor as the POLE term, not the local factor at ∞. The
RH-equivalent family K^{ω,ν} has coefficients carrying μ, which change sign, so "positivity and RH-content sit in DIFFERENT kernels"
(EXOTIC :68–69). Bost–Charles's pairing (GATE_ESC1 Thm A1, PROVED; bb-verified at source over Spec ℤ, 2206.14242v2 §6.2 pp. 89–91 and
(0.3.6); CORE :118–119): on a smooth formal-analytic surface Ṽ over Spec ℤ the compact Arakelov divisors are ℤ·P ⊕ Dirichlet functions
and the pairing is n₁n₂·d̂eg N̄_P − π^{−1}⟨φ₁, φ₂⟩_Dir, which depends on Ṽ only through the pointed Riemann surface and the real number
d = −log|ψ′(0)|; "no prime of ℤ enters" (GATE_ESC1 :68–84). The derived (1, ∞) signature is the Dirichlet energy being positive and the
equilibrium measure being boundary-supported: "an archimedean fact" (:83–84); "the sign it keeps carries no prime" (CORE :120).

(iii) **Zero-seeing objects without a sign** (CORE :121–124). The designated witness is DYSON #1 (review_1104/DYSON.md 20e72504),
bb-verified at source: kernel Pólya-frequency orders are a sign, but order k forces only the first k + 1 zeros (Sra 2611.02944
Cor C.12) and is implied by O(k) verified zeros (Thm 3.4); on the calibration zoo (DH, EP5, G, W_0.5, W_0.8) the first failing order
is d_F + 1 (FAIL CERTIFIED; PASS below it on the computed grid only; next1104/cal), as C.11's mechanism predicts. Further examples,
scout-level and unaudited: Fourier interpolation nodes (EXOTIC #4), the Farey transfer-operator eigenvalue 1 (EXOTIC #3), real-zero
determinantal representations (EXOTIC #5).

**Contrast, recorded in the item itself (CORE :108–110).** On arithmetic surfaces over O_K the product formula DOES supply the Hodge
sign (next1104/he Theorem T, PROVED there, unaudited; a re-derivation likely of Faltings 1984's route); what the square lacks is
(W1)–(W3). So the item is not "the completion always destroys the sign"; it is "every construction on record that derives a sign
for R from the primes loses it there", and the He mechanism shows where a sign CAN survive: on a genuine surface with integral section
lattices of bounded rank and an RR identity.

**What it does NOT cover.** It is a SYNTHESIS pattern over the record (three verified witnesses, further examples at scout level), not
a theorem; a construction outside its witnesses is not closed by it, and signs for forms other than R are outside its scope. Its
refutation condition is in CORE (:125–127) and quoted in §1.3.

**Label.** (i) PROVED, bb-verified (W-1). (ii) Suzuki: CERTIFIED (Arb; B1 494a75a1; bb reproduced), with the attribution to the pole
factor bb CERTIFIED (W-2); Bost–Charles: PROVED, bb-verified at source. (iii) DYSON #1 bb-verified at source; EXOTIC #3–#5 unaudited.
The He contrast: PROVED, unaudited. DYSON.md itself carries two errors that next1104/cal corrects (§6 item 11).

### 2.6 (Precision) (CORE :73–75; WW-1, KF-1, CX-1; KT66, KT68, KT69)

**Statement.** "Window-by-window Weil positivity has no inductive step; a step needs prime data at ζ's margin, which lies below a
doubly exponential envelope at every computed L (for all L a sketch; Lemma 3 term by term and Theorem W3.2's constant chase not verified,
ww1:82, :114–122), and the Krein layer flow's relative conditioning is 1/λ_min (KT66, KT68, KT69)." SYNTHESIS §3 I (:82–90) tells the
story: the larger window's form contains the smaller exactly, the new block is two prime-free windows coupled by E(u) = 4 sinh(u/2) −
Ψ(u), and ζ's certified margin lies below a doubly exponential envelope at every computed L.

**How the sign-source rounds land on it.** Theorem N1 says every state-type source IS this obstruction (§2.1). ORTH-1's convex track
(held open) adds a reformulation, Prop C7 (PROVED by algebra): the window form is a positive Lévy Dirichlet form minus M_L ~ 4e^L,
"i.e. (Precision)" (GATE_ORTH1 :20, :33). AUDIT :187 adds the quantitative side from W1C: any exclusion of an off-line zero above the
verified height needs L ≥ 5.07 (isolated case), and Y1's cost law is doubly exponential in L.

**What it does NOT cover.** CX-1's scope sentence, kept in SYNTHESIS :168–169: the barrier "cannot refute an argument that uses ζ's exact
data (cx1:15–18)". And its own qualifiers: the envelope is a sketch for all L, with named items not verified.

**Label.** The gate-located statement is on record with its qualifiers (CITED-RECORD here); the unverified items are named in the CORE
line itself.

### 2.7 (Phase) (CORE :99–100; MQ-1, KT71)

"Every D-agnostic large-value route through |R| stays at or above the mean-value theorem, in M2's recorded scope, the phases of R being
discarded at GM Prop. 7.1; the unaligned Farey configuration is neither exhibited nor excluded (mq1:58–66)." The sign-source relevance
is requirement (6): "No candidate in this sweep meets requirement (6) at all" (EXOTIC :246); cone/Perron positivity sees only the real
leading eigenvalue (EXOTIC :53–54), Lorentzian forms have real coefficients and see modulus only (:100–101). What it does NOT cover:
anything that keeps phases; the unaligned Farey configuration is open in both directions. Label: gate-located, on record.

### 2.8 (Reach) (CORE :101–103; CE-1, KT72)

"Any off-line zero ρ = β + iγ (γ > 0) lies in region B: γ > 3·10¹² + 4671 (jointly with Platt–Trudgian) and δ(γ) ≤ β ≤ 1 − δ(γ), i.e.
outside the explicit zero-free regions; the de Bruijn–Newman constant gives no bound on β (KT72)." SYNTHESIS :68–70 gives the sharper
form g_b ≈ H0 + 4671.5 = 3 000 175 337 471.5 and notes (:205) that CORE's bound "is true but looser by about 1.75·10⁸". For a sign source
the relevance is calibration item KT73(4): consistency with region B and every certified window. What it does NOT cover: it bounds
nothing about β (the de Bruijn–Newman converse fails: H_0 = z⁴ − 1, SYNTHESIS :70). Label: CE-1 FINAL, recorded by bb (7d48a441).

### 2.9 The Alternative Hypothesis (CORE :60–62), with (W) and the Deuring–Heilbronn direction (:58–59, :63)

"A point process in (1/2)ℤ mimics every known correlation statistic, so no pair- or n-level correlation input can deliver a
near-coincidence COUNT; any 'statistics ⇒ exclusion' idea must first say what excludes AH" (unifies KT19/KT48/KT56). It sits next to
(W): RH needs a LOWER bound on near-coincidences and every tool gives upper bounds; and to the Deuring–Heilbronn direction: an off-line
zero REPELS nearby zeros, so near-coincidences and off-line zeros push Λ the same way. For a sign source this is KT73(3): "if
statistical, say what excludes the Alternative Hypothesis" (SYNTHESIS :181–182); EXOTIC :205–206 used it to dismiss the moment/RHP
route. What it does NOT cover: non-statistical routes. Label: on record since the 2026-10-15 synthesis (Research Partner §3.4).

### 2.10 Two scales (CORE :64)

"Conrey–Iwaniec needs a second conductor; ζ alone has one scale (WALL-7 W §5(c), VERIFIED against CI (10.4)/(10.6))." The CORE
paragraph (:29–33) spells it out: the one literature instance of "near-coincidence lower bound ⇒ off-line exclusion" trades conductor q
against height T, excludes a zero of a different object, and runs in the repulsion direction. EXOTIC :222–226 files the whole
Siegel–Weil / Gross–Zagier / Heegner-height family here: a genuine derived sign (Néron–Tate ≥ 0, Faltings–Hriljac) with Spec O_K as
the BASE, which has no meaning over F₁, and Goldfeld–Gross–Zagier stopping at (log d)^{1−ε} "precisely because they cannot exclude" the
Siegel zero. What it does NOT cover: an object with a second scale of its own. Label: VERIFIED against the source formulas (CORE :64).

---

## 3. Every construction tried since ESC-1, with the step at which it fails

The table reads top to bottom in round order. "Fails at" names the step in the vocabulary of §1.3 (K1, KT1, closure rule, Lemma W,
mirror, N1, …) and the theorem that establishes it. The ORTH-1 rows are a round HELD OPEN by the user (GATE_ORTH1 :3): their
closures are per pre-registered class and nothing from them is in CORE or numbered.

| round | construction | what it supplies | fails at | established by | label | bb |
|---|---|---|---|---|---|---|
| ESC-1 | Bost–Charles smooth formal-analytic surface Ṽ over Spec ℤ (2206.14242 §0.2.1) | rank growth h⁰_θ = O(D²), a derived Hodge-index inequality (8.2.3), a pairing of signature (1, ∞) | the pairing is archimedean in every term (ℤ·P ⊕ Dirichlet functions; d̂eg over ℤ has no finite part), so requirement (4) fails at Prop 6.2.1; and for pseudoconcave Ṽ an isometric g ↦ D_g exists iff ν₋(R) ≤ 1 iff RH: posited, KT1 collapse; none exists when d̂eg N̄_P ≤ 0 | GATE_ESC1 Thm A1 (:68–84), Thm A2 (:86–126) | PROVED, unaudited; A1 bb-checked as quoted; calibration set EMPTY (:184–190), not passed | gate not reviewed; CORE sentence approved via batch review N1/N2 |
| ESC-1 | Bost–Charles §0.2.3 class (regular noetherian scheme of definition, r components; deferred at source) | a finite Gram G of r horizontal components with finite-place content | noetherianity: finitely many components, each pair meeting at finitely many primes ⇒ finitely many primes per object; matching all windows needs a family chosen window by window (posited, M1 §30(e)/(f)); if ν₊(G) ≥ 2 an isometric map gives only ν₋(R) ≤ ν₊(G) | GATE_ESC1 Thm A3 (:151–172); T1b: the only Λ(n)-row configurations are cyclotomic, on a RULED surface (W2, :173–181) | PROVED under the class's own definition, unaudited | — |
| ESC-1 | Lorscheid's blueprinted square X ×_{F_{1²}} X (1204.3129) | a 2-dimensional space with points over every (p, q) | the base F_{1²} keeps only the sign: the local blueprint at (p, q) is F_{1²}[ℕ²] ⊗ (infinite-rank torus), four product points; the diagonal and every Frobenius graph are set-theoretically the dense NON-closed diagonal, no ideal sheaf, no O(Δ), no Cartier class; "dilations" are not morphisms; NS = the fibre plane = the pole plane | GATE_ESC1 L1–L3 (:216–278); COMPUTED at levels N ≤ 5, PREREG B1–B4 met | PROVED + COMPUTED, unaudited; DH fails at Prop 5.1 (Euler-product axiom) for the curve, moot for the surface (:281–289) | — |
| HAR-1 | Haran's ℤ ⊗_F ℤ (2402.04456; CPrep) | a non-diagonal categorical sum, Witt ring with cyclotomic basis, zeta operators | CLOSED at KT1, "no new pairing", PROVED as a stop condition: C1 (no divisor, cycle or intersection theory on any surface at source) + C4 (every formulable pairing is the classical one transported along π to the totally commutative quotient, or the postulated (8.7.7) = Weil's form by definition); on ℤ, π lands on spec ℤ, one-dimensional, no surface pairing. T1.2: fibre over (2, q) EMPTY (cross-copy Bézout through the shared −1). T1.3 (both odd): NOT FOUND, cannot rescue the route | H1 §5.3 restated per bb; H1 Theorem A (the sum over a base WITH addition is C × C exactly over F_q, the diagonal over ℤ) | PROVED (stop), NOT FOUND (T1.3) | REVIEW_HAR1_H1 1aacce9e: "CLOSED at KT1 … PROVED as a stop condition"; KT79 |
| NIP-1 | every state-type positivity attached to ζ (BC/KMS and symmetry-broken states, Fock vector states, Connes Δ_Λ, CC ζ-cycles and Sonin, CCM spectral triples, Lagarias shifted E_h, Burnol K_λ, Suzuki screw line / H(A_a)) | a positive functional φ with φ(π(f)π(f)*) = W(f ∗ f̃) on a window | exists iff the window form is already PSD: KT1 collapse at every L = (Precision) | Theorem N1 (a)–(c), Lemma K | PROVED | PASS (REVIEW_NIP1_N1 Add.1); KT80 |
| NIP-1 | de Branges's positivity conditions (3.1)/(3.3) on H(E), E = ξ(1 − iz) | a POSITED positivity that would imply RH | FALSE for ζ: Re[−ξ′(ρ₃₄)ξ(1+ρ₃₄)] = −5.389…·10⁻⁶⁹ < 0 and Re[ξ(1+282i)/ξ(2+282i)] < 0 (Conrey–Li) | T2 (NIP1 :69–72, :322–337) | CERTIFIED (Arb, 450 bits); type (B) | PASS (REVIEW_NIP1_T2) |
| NIP-1 | Nyman–Beurling, Báez-Duarte, Noor H², Hankel–Stieltjes / Toeplitz / Laguerre–Pólya families | an RH-equivalent norm positivity | zero-detector (KT39): fails on DH THROUGH THE ZERO with the floor √(2β₀−1)/|ρ₀| = 0.0091655…, not at an axiom; the Euler side is Littlewood's theorem (a zero-free half-plane) | Prop N3 (NIP1 :343–355) | PROVED; DH floor CERTIFIED; type (C) | PASS (REVIEW_NIP1_T3 48831a26) |
| review_1104 (EXOTIC) | positive Hankel kernel K_θ from the Euler product + Krein–Rutman / Birkhoff–Hopf (Suzuki 1907.07302) | λ_θ(n) ≥ 0 (the P* clause as a kernel); DH fails at "λ ≥ 0" by name | the sign is lost through the pole factor exp(−2θ/(s−1)) of γ(s), i.e. ζ's pole, before any prime enters: K₂(3/5), K₂(13/20) < 0 while the Γ(s/2+1)-part alone is positive there (W-2); positivity and RH-content sit in different kernels | EXOTIC #1 (:56–73); laneB/b1/MEMO.md 494a75a1; SYN2 :92–140 | CERTIFIED (Arb; bb-reproduced on a second contour and by Suzuki's §4 series); requirement (6) fails | REVIEW_SYN2_WITNESSES a35bc2de |
| review_1104 (EXOTIC) | Lorentzian polynomials / combinatorial Hodge theory on prime-indexed forms (Brändén–Huh, AHK) | a derived Lorentzian signature from an exchange axiom | weight-blind (W-1): a completely multiplicative weight is a positive diagonal rescaling (BH Thm 2.10); in the divided-power form the universal form is a pure power of a linear form (Lorentzian for every weight, Hessian (+, 0, …, 0)), in the Euler-product form it is h_d(c_p w_p) (Lorentzian for no weight, d ≥ 2, ≥ 2 primes); the AHK ring is weightless (cannot carry log p) | EXOTIC #2 (:90–98); SYN2 :44–62 | PROVED, bb-verified with W-1; = scale1/J C5 in Lorentzian dress | REVIEW_SYN2_WITNESSES a35bc2de |
| review_1104 (EXOTIC) | Farey-map transfer operators, eigenvalue-1 problem (Bonanno 2211.11664) | an infinite linear system whose solvability at 2q = ρ is RH restated | no cone for complex q (no Perron sign); no Euler product in the construction; DH cannot be fed in (non-applicability is not a named-step failure) | EXOTIC #3 (:114–136); wall2/X1 KT1/KT13 | CITED-READ; RH restated | — |
| review_1104 (EXOTIC) | Fourier interpolation with zeros (Radchenko–Viazovska; BRS; KNS) | uniqueness / basis statements with nodes at log n/4π | carries no quadratic form; indifferent to Re ρ; ζ and DH both admit the formula | EXOTIC #4 (:138–154); wall6/Q2 | CITED-READ; closed on record | — |
| review_1104 (EXOTIC) | Helton–Vinnikov determinantal representations | a matrix pencil from a real-zero polynomial | takes hyperbolicity IN (the de Bruijn–Newman statement for the truncation); fake-blind by KT72/KT74 | EXOTIC #5 (:156–170) | CITED-READ; RH restated at finite N | — |
| review_1104 (EXOTIC) | Brumer–Stark units / Dasgupta–Kakde integrality | the Euler product's value at s = 0 as an integral annihilator | an annihilation statement, no quadratic form, no inequality, nothing in the strip; DH has no Galois group | EXOTIC #6 (:172–185) | CITED-READ; (3)+(5) met, (2)/(6) fail | — |
| review_1104 (EXOTIC, demoted) | positive geometries / amplituhedron; Riemann–Hilbert / Painlevé; scissors congruence; Robin–Lagarias; Siegel–Weil / Gross–Zagier / Heegner heights; Positivstellensatz (SOS) | various | toric skeleton (M1 §30); no object (and AH); Euler-product-shaped spectrum with no form; the sign is the explicit formula (direction (W)); Spec O_K as base + two scales + degree-1 reduction; no inductive step ((Precision)) | EXOTIC §2 (:189–229) | CITED-READ / CITED-RECORD | — |
| review_1104 (SCOUT) | He's numerical cohomology / absolute RR for arithmetic surfaces 𝒳/O_K (2512.01811) | a surface-level RR with theta h^i and Serre duality; no Hodge index at source | not a failure: track he PROVED Theorem T (RR of He's shape + bounded rank + product formula ⇒ Hodge index, no effectivity axiom), so SCOUT's prediction "fails at effectivity" (:103–106) is withdrawn by GATE_ESC1 :139–140, :342–343; for the square the missing items are (W1)–(W3), i.e. M1 plus finite genus | he/MEMO.md Theorem T (:225–240), (W1)–(W4) (:255–268) | PROVED, unaudited (S3 FROM MEMORY, he :303) | batch review used it to fix note 2's scope (:108–112) |
| review_1104 (SCOUT) | Hedenmalm's spectral interpretation (2606.17494) | an eigenvalue problem whose solvability is Ξ(α) = 0 | the Hilbert inner product is the hypothesis (posited); FE-uniform, goes through verbatim for Ξ_DH; NIP-1 type (B)/(C) | SCOUT #4 (:131–145) | CITED-READ | — |
| review_1104 (SCOUT) | Berry–Keating operator (Bagarello–Kużel 2606.24405) | the defect list: no discrete spectrum by extension theory in L² | no prime, no Euler product anywhere: (3)–(6) fail by construction | SCOUT #5 (:147–159) | CITED-READ (Endres–Steiner CITED-SECOND) | — |
| review_1104 (SCOUT) | Hajli's arithmetic theta invariants / equilibrium measures (2608.25450) | theta-type h⁰ asymptotics over Spec ℤ, toric case explicit | M1 §30's toric setting in measure language: canonical p-adic metrics carry zero prime content | SCOUT #6 (:161–168) | CITED-READ | — |
| SQ-1 growth | towers of type S (pre-registered: level n ↔ height T(n), RR shape) | Theorems T′ (exact rank condition), S (sharp counter-model), Z (type S decided by liminf N(T(n))/n = 0) | constrains, no construction: early stop (a) NOT triggered, so W2 (rank growth) is NOT the obstruction for towers; the burden moves to a prime-defined finite-rank pairing converging pointwise to −R with an archimedean part fixed by the geometry (Lemma W) | growth :266–289; GATE_SQ1 :13, :21–22 | PROVED | delta PASS (83e5544d) |
| SQ-1 tower | Hecke translates T̂_m x̂ on X_0(N) (incl. Heegner/CM x̂), N → ∞ | finite part forced (ideal lengths, local densities), archimedean part forced (μ_can), sign forced (Hodge index) — nothing fitted | item 4 (K1), theorem-grade: the forced Hecke relation contradicts R's dilation structure; error floor ≥ 0.027 (comb) / 0.034 (smeared), uniform in N, class, weights, metric, normalisation (canonical label scalings; others K1-excluded) | Lemma H / H′ (§2.2) | PROVED (N squarefree) + CERTIFIED; general odd N CITED-pending | delta PASS (e3488198) |
| SQ-1 habiro | the cyclotomic / Habiro configuration on A¹_ℤ with its radial (ℝ*₊-equivariant) completion replacing the torsion circle | full numerical rank (the radial completion RAISES rank: "rank is not the issue, the SIGN is lost") | item 4 (K1): equivariance forces the Toeplitz form in log(n/m), blind to deg C_n = φ(n) (Theorem H1); the kernel from the CITED-RECORD trace formula is Weil's Γ_ℝ term, giving W2's candidate R0, with λ_min(ζ) < 0 on 7 of 12 window families; every other kernel, incl. a conductor shift c·F(0) (passes every family for c > 1.26), is a parameter not fixed by the geometry (K1) | Theorem H1 (habiro :50–64), Corollary H2 (:66–75) | PROVED + CERTIFIED; telp witness vᵀMv = −1.094e7 on R0 | delta 2 PASS (d367cb55) |
| SQ-1 rr | a He-shape surface RR on A¹_ℤ for the cyclotomic configuration; Theorem R (adjunction identity) | Theorem R (EXACT on 1248 divisors): deg R_D = −½(D, D + K) with the cyclotomic Gram, (K + C_n)·C_n = log|d_n|, K_λ archimedean; "the first RR-type identity on this round's record with a prime-defined quadratic term and no fitted parameter" | item 4: on A¹_ℤ the surface quadratic term is the normal-bundle degree, algebraically trivial, hence purely archimedean; no C¹ metric on the unit-circle fibre reproduces the cyclotomic cross terms (orbit-sum / Möbius argument, bb's proof; "continuous" open); the needed jet scale grows with the truncation (λ_N ≳ N^0.82 at N = 2520, COMPUTED, not proved unbounded) | GATE_SQ1 :17, :25–29 (rr §4.3) | PROVED (Theorem R; §4.3) + COMPUTED | REVIEW_SQ1_RR 63e79a6c (final) |
| SQ-1 telp | kernel check of W2 §4.2's Habiro negative | a KERNEL-CHECKED baseline negative (Lean v4.34.1 + nanoda; seam: the Arb enclosure of the W2 formula as coded) | baseline, not a construction: any future positive window Gram is measured against a kernel-checked negative | GATE_SQ1 :15, :30 | KERNEL-CHECKED | delta PASS (6a194b94) |
| SQ-2 cal | graphs Γ_α on E^k with CM by O_K, canonical (cubical / Néron) metrics, geometric polarisation | an exact dilation law; Frobenius lift ψ_E(𝔭) | item 4: Gram identically 0 at every level (Theorem C = YZ Ex 1.4(3)); any other metric is archimedean in every term (C′); the finite part's support is not dilation-invariant and the finite/archimedean split is not intrinsic (only totals are) | cal :80–110; GATE_SQ2 :10 | PROVED (Theorem C) | delta PASS (4f779d54) |
| SQ-2 ltower | λ-compatible divisor towers on E^k; codim-k graph towers | ψ_λ acts on NS(E^k) = Herm_k(K) by N(λ) | items 4, 6, S1: primitive Gram rank ≤ 2, level rank ≤ 4 at every level, so by Lemma W no divisor tower converges, smeared or not; codim-k graphs grow in rank but no arithmetic Hodge index exists there (Gillet–Soulé open); certified floors ≥ log 5/10, 0.28–0.31 (R_K comb), 1.163 (EP5) | GATE_SQ2 :11 (Theorem O) | PROVED + CERTIFIED | delta PASS (7479b7de) |
| SQ-2 lam | λ-structures (commuting Frobenius lifts) in general; the elliptic Habiro torsion multisections T_𝔞 | classification: positive genus only as CM abelian schemes over O_K (none over ℤ); Prop C: Λ_K in the finite part at good primes (exact for 𝔭 | 𝔞, W2's first-step defect otherwise) | S1 (S2 vacuous): canonical = λ-invariant metrics give Arakelov Gram ≡ 0 (Prop F); where the prime side appears, Faltings–Hriljac mirrors it away, full Gram rank 1 (Prop D) | lam :212, :248–260; GATE_SQ2 :12 | PROVED; classification CITED-READ | NO CONFIRMED + delta PASS (615856ba, ec545771) |
| SQ-2 cm | the CM 3×3 block {Γ_1, Γ_π, Γ_π²} on ℚ(i); the full graph Gram; Mellin transforms of rows | Theorem A: Γ_α·Γ_β = N(α − β), exact dilation law, primitive part −Tr(αβ̄) negative definite of rank 2; Theorem B: arithmetic Gram = N(α − β)·λ(Ĥ), λ(Ĥ_pol) = 0 | item 4: §0a every entry 0 by the product formula (the mirror entry by entry, CERTIFIED); Theorem C: the kernel is four characters of K^×, no \|r\|^{it} at any level (no zero content); the tower closes by rank ≤ 4 + Lemma W | GATE_SQ2 :13 | PROVED (A, B, C) + CERTIFIED (§0a; Theorem A exact to 186 labels) | NO CONFIRMED + delta PASS; final REVIEW_SQ2_CM da658e93 |
| SQ-2 kun | codim ≥ 2 graph classes on abelian schemes; arithmetic Hodge index there | Theorem K: pure Beauville weight 0, canonical Gram 0 in every codimension; rule K2 (weights must sum to 2) | items 4, S1, 6: no arithmetic Hodge index theorem in codim ≥ 2 exists for abelian schemes (Künnemann 1995: Beilinson's B, C, D_p open), and even granted one the form is 0; leaving weight 0 needs an injected point and sees only Hecke data (Prop W1 CONDITIONAL on Deninger–Murre, Künneth, CM splitting) | kun :152–172; GATE_SQ2 :14 | PROVED (K1, K2); W1 CONDITIONAL | NO CONFIRMED + delta PASS (abd717e5, d5d57e35, 1c99c026) |
| SQ-2 metric | every admissible Arakelov metric on an arithmetic surface; FS on ℙ¹_ℤ; transported metrics on E×E; non-rotation-invariant μ | Theorem M (rank ≤ 2 metric change); Theorem T (E×E: pole plane + identity); §10 (non-rotational μ: rank exactly 2, signature (1,1), product-type entries, never a function of d/e) | items 4, 6, S1: the prime side is mirrored in EVERY admissible theory; FS is rank 1 (½φφ; rr Lemma 2.4); the K1-fixable non-rotational measures FAIL on F1 under both sign readings (CERTIFIED); a per-class μ_D is a free function (posited) | metric :97–121; GATE_SQ2 :15 | PROVED + CERTIFIED | NO CONFIRMED + delta PASS (7bbdeff9, b9390889) |
| ORTH-1 defect (HELD OPEN) | the product formula's defect as a sign source: linear defects (Thm L cases (i)–(ii)); geometry-fixed adelic curves (CM 3.2.1–3.2.6, BYDHS (4), algebraic coverings); any weights on M_ℚ on the record's families C_d, T_𝔞; Tate–Connes form | — | (a) D-lin: every product-formula defect is a homomorphism K^× → ℝ (Chen–Moriwaki, BPS/Gubler, GVFs, Sédillot, CITED-READ), so forms built from it alone close; D-canon: the geometry-fixed examples are proper by CM's rational-equivalence identity (metric Thm M is its surface case); D-fam (Thm S, support argument): the defect Gram on C_d or T_𝔞 is a re-weighted prime side, pre-registered relative gap ≥ 0.996 and post-registration floor ≥ 0.843 on 1 ≤ d < e ≤ 60 (CERTIFIED); (b) Prop E: in Tate–Connes form the zero side is the defect by definition (KT1). Items 2, 3, 4, 7 fail; 5 fails at (iv) | GATE_ORTH1 :19, :26–30 | PROVED / CITED-READ / CERTIFIED | NO CONFIRMED (70e4b514); not in CORE, no KT number (held open) |
| ORTH-1 convex (HELD OPEN) | convexity / curvature-dimension sign sources: Lott–Sturm–Villani, Bakry–Émery, Otto; translation-invariant Γ₂; one-point F | — | C6′: the curvature bound is ζ-free and the content is the identity Hess F = R (N1(c)(ii)); C5(a): Γ₂ against the invariant measure is a square (note 2 (i)); C1: one-point F = R/2; Prop C7 (reformulation): the window form is a Lévy Dirichlet form minus M_L ~ 4e^L, i.e. (Precision). Items 2, 3, 4, 7 fail. Governance lesson: the pre-registered gate question G-C was vacuous (every PSD form is a state form), so it was not applied | GATE_ORTH1 :20, :31–33, :38–41 | PROVED | NO CONFIRMED (e95098e2); held open |
| ORTH-1 heightpos (HELD OPEN) | ℤ-label division points S_m = [m]^{−1}(P) of an integral non-torsion P on a CM curve with h_K = 1, good primes (class H-N); Kronecker/Lehmer, Mahler, Zhang/Bilu rows | the only construction in the three rounds to pass item 2 (a derived, non-zero canonical height) | items 3, 4, 5: Thm HP: the finite part lives on P's own elliptic-divisibility primes, v_p(Res) = v_p(B_{n−m}) + v_p(B_{n+m}); Lemma W closes the Néron–Tate form mnĥ(P) (rank 1); item 3 closes the remainder; ζ_K's prime side appears only on torsion, where it is mirrored. The literature rows close nothing (hypotheses written after) | GATE_ORTH1 :21, :34–37, :63–66 | PROVED (HP; 9/9 d²-scaling check; the lead's P1/P2 checks 55/55 and 257/257 exact; bb's 46/46 coprime identity at every good prime) | NO CONFIRMED (627036ef); held open |
| ORTH-1 stab (HELD OPEN) | stability conditions as a sign source | — | not assessed: PREREG written after the reasoning (item 6), headed UNREGISTERED; DEFERRED, closes nothing; "the direction remains open on the record" | GATE_ORTH1 :22 | — | not reviewed |

This document draws no conclusion of its own from the table. The record's reading of the pattern across these rows is CORE v18.4's
(Derived sign lost) item (:104–127), quoted and scoped in §2.5: a SYNTHESIS pattern over the record through v18.3, with three
bb-verified witnesses, and not a theorem.

---

## 4. What remains open, with no candidate

Collected from the gates' own OPEN lists. Nothing here is a lead; each item is a place the record says it has not closed, usually
because no construction was ever written down there. Items from the ORTH-1 gate are open in a round that is held open, so they are
doubly provisional.

**From ESC-1 (GATE_ESC1 :306–320, :339–340).**
- An object with (α) a NON-noetherian scheme of definition whose horizontal components meet at every prime, (β) closed curves beyond the
  fibres (an addition), and (γ) a pairing on those classes constructed from the Euler product, not read off R. Its one instance on
  record, the Habiro completion of A¹_ℤ along μ_∞, satisfies (α) and (β) and fails (γ) (ruled, NS rank 2, archimedean fibre on the
  torsion circle) — and SQ-1 then closed its radial completion too (Theorem H1).
- A Hilbert–Samuel EQUALITY M̄²_θ = M̄·M̄ for a bilinear form on Pic(Ṽ) of a formal-analytic surface, which would turn (8.2.3) into a
  Hodge index theorem on an infinite-rank lattice with ℤ-integrality built in. Bost–Charles prove the inequality only; "Not on record
  anywhere; recorded here as the precise shape, not as a candidate" (:316–320).
- A2(d): whether the map in Theorem A2(c) can be chosen with values in C^{bΔ}(V_ℂ) itself rather than its completion (regularity; not
  load-bearing).

**From SQ-1 (GATE_SQ1 :45–53).**
- CM-discriminant configurations on modular curves: "open, no mechanism" (not Hecke-generated, so Lemma H is silent).
- A dilation-structured configuration whose archimedean completion, fixed by the geometry, gives the right SIGN. The rank can be raised
  (habiro); the only completion fixed by the cited trace formula is Weil's Γ_ℝ term, negative on ζ.
- Theorem R's adjunction identity on a different ambient surface (not A¹_ℤ, whose normal bundles are algebraically trivial); rr §4.3
  says what the ambient would need.
- Whether rr's "no C¹ metric" extends to continuous metrics.
- Lemma H′ for non-squarefree odd N (CITED-pending at tower :137–138).

**From SQ-2 (GATE_SQ2 :57–65).**
- A non-admissible Green's function or a per-class measure: a free function, hence posited (K1); "settings outside surfaces and
  transported metrics".
- Arithmetic Hodge index in codim ≥ 2 for abelian schemes: open as mathematics (Künnemann, Gu Conj 1.1), SUPERSEDED for this design by
  Theorem K.
- Bad primes in the torsion-multisection family (Prop C covers good primes only).
- kun Prop W1 is CONDITIONAL on Deninger–Murre, Künneth and the CM splitting (GATE_SQ2 :14).

**From ORTH-1 (GATE_ORTH1 :19–22, :59–62; round held open).**
- defect: O1, non-Galois-invariant archimedean weights on ℚ^ab (Thm L case (iii) beyond D-fam); O2, uncountable / pseudo-absolute-value
  bases beyond Nevanlinna.
- convex: non-LSV convexity whose convexity theorem carries ζ (Erbar–Maas ρ ≠ 1, RCD, Fisher–Rao / Hellinger–Kantorovich).
- heightpos: ideal labels over O_K; h_K > 1 (including the ℚ(√−5) S4 check); bad primes; the archimedean part; non-integral P.
- stab: not assessed (unregistered note only).

**From NIP-1 (NIP1 :397–408).**
- Connes's global reduction (type (A), all primes at once): located, not closed; its RH content is Beurling outerness (M1 §23); AUDIT
  :186 calls it "the only derived family-with-limit".
- Lagarias 2006 was not reached at source (nothing depends on it).

**From the 4 November review (EXOTIC :242–247; AUDIT :181–190, :262–276).**
- Requirement (6), phase sensitivity: "No candidate in this sweep meets requirement (6) at all."
- AUDIT's frontier (:190): "the sign-source construction in item 3 [a non-toric arithmetic surface over Spec ℤ with rank growth and a
  height pairing FORCED at infinitely many places], or an inductive window step at ζ's margin (Precision)". ESC-1, SQ-1 and SQ-2 have
  since narrowed item 3 to the (α)(β)(γ) form above without finding an instance.
- Three engine barriers AUDIT found uncovered by any kill test (:262–276): the Weng positive control and counterfeit lift (since written
  into the closure rule as (iii)–(v), CORE v18); the residue discontinuity B8/R21 (no KT asks a candidate to state its behaviour under
  residue degeneration; the wave-8 adversary (e) is unreviewed); the no-comparison bump lemma B24 and the hypercube lemma S40, certified
  elementary barriers with no KT_INDEX entry. The last two are still, as far as the sources read here show, desk items.
- PAR-1 stays HELD OPEN by the user for the (W) face and the D3 twin (AUDIT :312–314).

**From SYNTHESIS (:213–220).** The "one gap" hypothesis is SYNTHESIS, proved by none; its classification is not exhaustive; the (Phase)
line's unaligned Farey configuration is neither exhibited nor excluded; WW-1's precision face rests on items its gate lists as not
verified.

**Standing, from CORE.** The core paragraph's own open items are unchanged by all of the above: sup_w B(w) = 1 is OPEN (:29); the ℕ-form
of D-arith is Siegel-hard (:34–35); Theorem A / finite rank is OPEN outside d = 1 integer frequencies and the d = 2 cases listed (:65–67).

---

## 5. Label discipline

Every claim in this document keeps the label its source gave it. The labels in use across the sources (GATE_ESC1 :7–9; NIP1 :6–7;
EXOTIC :6–7; SCOUT :6–8):

- **PROVED** — an argument written in the memo. Unless a bb review is cited next to it, "PROVED" means "PROVED, unaudited". bb's
  reviews are AI reviews under bb's identity, NOT operator read-backs (every REVIEW file says so in its header); "bb PASS" is that.
- **CITED-READ** — read at source that session, location given. **CITED-RECORD** — read in the internal tree, file:§ given. **CITED-SECOND** —
  stated in a source read, attributed there. **CITED-pending** — a source named but not read (tower :137–138).
- **CERTIFIED** — interval arithmetic (Arb, python-flint), balls excluding 0. **KERNEL-CHECKED** — Lean kernel + nanoda replay (telp).
- **COMPUTED** — floating-point or exact enumeration, script and md5 named, uncertified.
- **OBSERVATION** — not load-bearing. **FROM MEMORY** — never load-bearing. **OPEN / NOT FOUND** — as stated; a negative found only on a
  finite truncation is NOT FOUND with its range, not CLOSED (har1/PLAN.md :110).
- **SYNTHESIS** — an observation about the record, not a theorem (SYNTHESIS :13–14).

**Unaudited items this document relies on, flagged.** A reader should treat each of these as "a written argument nobody independent
has checked":
1. GATE_ESC1 apart from Thm A1 (i.e. Thm A2, Thm A3, Lemmas L1–L3, the level-N computations): "AI work, not reviewed by bb" (:3).
   Thm A1 is the exception: bb-verified at source, over Spec ℤ (2206.14242v2 §6.2 pp. 89–91 and (0.3.6); CORE v18.4 :118–119;
   REVIEW_SYN2_WITNESSES a35bc2de).
2. The scout-level examples under (Derived sign lost) (iii): EXOTIC #3, #4, #5. The three DESIGNATED witnesses (EXOTIC #1 as
   CERTIFIED in laneB/b1, EXOTIC #2 with W-1, DYSON #1) are no longer unaudited: all three are bb-verified (REVIEW_SYN2_WITNESSES
   a35bc2de; CORE v18.4 :104), and the item is in CORE's list. The He contrast (next1104/he Theorem T) remains unaudited (item 3).
3. next1104/he Theorem T (PROVED, "unaudited; S3 FROM MEMORY", he :303); it is cited in CORE only as a contrast (v18.4 :108–110).
4. EXOTIC.md, SCOUT.md, AUDIT.md as wholes: scouts and an audit, none bb-reviewed (headers). Their contents enter this document only as
   the record of what was tried and where the scouts located the failure; where a later bb-reviewed gate supersedes them (SCOUT T1a →
   GATE_ESC1 A2; SCOUT's He prediction → he Theorem T), the gate is what this document reports.
5. GATE_ORTH1's track results are bb NO CONFIRMED with delta PASS, but the round is HELD OPEN by the user: nothing from it is in CORE
   and no KT number is assigned; reported throughout as "held open, not closed".
6. CITED-pending: Lemma H/H′ for general odd N (tower :137–138).
7. FROM MEMORY items that the sources themselves mark non-load-bearing and that this document does not lean on: the Hecke identity as
   "standard" (checked exactly on one example), GS 4.4.3 in kun K2, de Branges Theorem 22's number, Reed–Simon X.3's number, Tian/Bouche
   in metric's table, Krein–Rutman / Jentzsch in EXOTIC #1.

**Bb-reviewed items this document relies on (PASS on record):** Theorem N1 and Lemma K (REVIEW_NIP1_N1 Add.1); T2, T3 (REVIEW_NIP1_T2,
_T3); HAR-1's stop (REVIEW_HAR1_H1); all five SQ-1 track memos and the gate (REVIEW_SQ1_* and REVIEW_GATE_SQ1 dab118bd); all six SQ-2
track memos and the gate (REVIEW_SQ2_* and REVIEW_GATE_SQ2 5c9c04bd); the ORTH-1 track memos and gate (REVIEW_ORTH1_*, c1d3d337;
held open); CORE v17–v18.3 deltas (REVIEW_NEXT1104_BATCH); CORE v18.4 delta (laneB/b1/REVIEW_CORE_DELTA_v18_4 3cb67348); the three
witnesses of (Derived sign lost) (REVIEW_SYN2_WITNESSES a35bc2de, incl. the B1 certificate 494a75a1); SYNTHESIS v5 (REVIEW_SYN1).

---

## 6. Where the sources disagree with each other

Listed because the brief asked; none of these changes a verdict, but a new reader will meet each one and should know which way the
record resolves it.

1. **SCOUT T1a vs GATE_ESC1 A2.** SCOUT :66–73 presents T1a ("no such map exists: requirement 4 fails at Prop 6.2.1") as PROVED-shape.
   GATE_ESC1 :119–126 withdraws it: φ_g is a free linear function of g, so the identity imposes nothing beyond ν₋(R) ≤ 1, and an
   unconditional non-existence theorem for pseudoconcave Ṽ "would be a proof of ¬RH". The honest form is the dichotomy A2(c): existence
   iff RH (posited, KT1). SCOUT.md was not amended; CORE carries the ESC-1 form. Resolved in favour of GATE_ESC1.
2. **SCOUT's He prediction vs track he.** SCOUT :103–106 predicted the Mattuck–Tate route on He's theta-RR "fails at effectivity, because
   h⁰_θ > 0 for EVERY bundle of positive rank". he/MEMO.md Theorem T proves the mechanism goes through with the product formula as the
   only sign input and no effectivity axiom (he :225–245, "(b) The only sign input is the product formula"); GATE_ESC1 :139–140 and
   :342–343 record the correction. SCOUT not amended. Resolved in favour of he (unaudited).
3. **"Three witnesses" of SYNTHESIS note 2.** FIXED in CORE v18.4. In v18.3, CORE :108–118 listed (i) EXOTIC #2, (ii) EXOTIC #1 and
   GATE_ESC1 Thm A1, (iii) a group of zero-seeing objects citing "Sra C.11; next1104/cal", while bb's batch review :113 named the
   three witnesses as "EXOTIC #1/#2, DYSON #1" (review_1104/DYSON.md 20e72504, not named in CORE); and :108 said "three witnesses,
   unaudited" three lines from :116's "bb-checked". bb resolved it: CORE's "Sra C.11; next1104/cal" IS DYSON #1's content
   (REVIEW_BARRIER_MAP §6), all three are now bb-verified (REVIEW_SYN2_WITNESSES a35bc2de), and v18.4 :104–127 carries the verified
   labels, so the "unaudited" / "bb-checked" collision is gone.
4. **Lemma H′'s scope label.** FIXED in CORE v18.4 (delta D2): CORE :87 now reads "general odd N CITED-pending", matching tower
   :137–138 and GATE_SQ1 :14. In v18.3 the SQ-1 sentence said "CITED". Still open on this point: sq1/tower/MEMO.md :220 itself says
   "general odd N CITED" inside a quoted gate string, while its own :137–138 says CITED-pending (bb, REVIEW_BARRIER_MAP).
5. **(Reach) bound.** CORE :102 "γ > 3·10¹² + 4671"; SYNTHESIS :68–69, :205 gives g_b ≈ 3 000 175 337 471.5 and notes CORE's figure is
   "true but looser by about 1.75·10⁸". Known since CORE v.13; still in v18.4.
6. **AUDIT's HAR-1 status.** AUDIT :185 (dated 11-04): Haran's surface "NOT FOUND excess (HAR-1 H1, gate default NO pending H2)".
   REVIEW_HAR1_H1 (also 11-04) closes the round at KT1 by the "no new pairing" stop, PROVED; KT_INDEX :207 records that. AUDIT :21 also
   counts "KT1–KT76 numbered, 4 draft KTs" (now KT82). AUDIT is simply earlier in the day; the later records govern.
7. **EXOTIC #1's own numbers.** SUPERSEDED by laneB/b1 (494a75a1). EXOTIC said K_2 < 0 "already at x ≈ 0.54" (:59) while its grid
   showed g_2 > 0 on (0, 0.50] and < 0 on [0.6, 1.7] (:58) and its table said "≈(0.52, 1.8)" (:235). B1 CERTIFIED the sign change
   inside (1/2, 3/5): g₂(1/2) > 0 and g₂(3/5) < 0 (Arb; bb reproduced). The verdict is unchanged (K_2 < 0 before log 2 = 0.693); the
   attribution changed (W-2: the pole factor, not the Γ-part; §2.5). EXOTIC.md is not amended.
8. **CORE line anchors in the 4 November documents.** EXOTIC :11–12, SCOUT :12, AUDIT :170–173 and NIP1 :26 cite CORE items by the line
   numbers of v16.2 (e.g. "(Sign source over Z) :66–68", "(Precision) :63–65"); in v18.3 and v18.4 those items are at :76–98 and :73–75. Not a
   disagreement in content; CORE's rule (KT_INDEX :30–36) says to cite those items by name + version, which this document does.
9. **Name collisions** (listed in the preamble): Theorem T (he / metric / growth T′), Theorem C (cal / cm), Theorem A (ESC1, H1, cm, W1C),
   Lemma K (nip1 / Y4). Not errors, but a reader who sees "Theorem T" in CORE :97 (metric) and in CORE :110 (he) three sentences apart
   should know they are different theorems.
10. **The finite/archimedean split.** GATE_SQ2 :10 (cal row): "the finite/archimedean split is not intrinsic, only the totals are";
    GATE_SQ2 :26–28 (item 2): on the surface E/O_K "the pairing of two distinct torsion multisections is proper, its split canonical".
    Both are stated in the same gate and are consistent (triple products on E×E vs proper pairings on a surface), but a reader skimming
    the cal row alone would take away the wrong generality. The mirror "entry by entry" (cm §0a) is the surface statement.
11. **DYSON #1's own numbers, corrected by next1104/cal.** DYSON.md said DH fails at PF order "about 30 / index 29"; the count in
    next1104/cal gives 44 (cal/MEMO.md §3 :140 and §3.1 :160–170: DH's first FAIL at r = 44, CERTIFIED; PREREG :76/:93 were the pre-run count and predictions). And DYSON's "k ≳ πγ/(4|δ|)" is the
    COEFFICIENT family's threshold (the order at which cos(2k arg ρ′) first turns negative; cal/MEMO.md :181), not the PF law, whose
    first failing order on the zoo is d_F + 1 (CORE v18.4 :121–123). DYSON.md (20e72504) is not amended; CORE's (iii) carries the
    corrected content. Also in this group: sq1/tower/MEMO.md :220 still says "general odd N CITED" (item 4).

Nothing in §6 reopens any verdict. conjecture1_proved = False.
