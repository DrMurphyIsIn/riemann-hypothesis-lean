# ORTH-1 track defect: canonical defects of the product formula (memo v1, 2026-11-05)

Binding: orth1/RULES.md 21e04f36; orth1/PLAN.md v2 3952943d (KT-ORTH1 v2 §3 IN FORCE, items 0–8, early stops (a)/(b); v1
653a920c was the version read at launch); the lead's PREREG_LEAD.md 93b0a9e0 (class D, tests T-D1/T-D2); CORE.md v18.3;
KT_INDEX.md v.16. Pre-registration: PREREG.md d7f8b8c2 (written before the proofs and the computation; unchanged). Script:
scripts/defect_run.py feaf4aff → out/defect_run.txt 2d79fcc1 (flint 0.9.0, 1 process, 0.1 s). conjecture1_proved = False.
Nothing here is progress on RH.

## 0. Summary (the verdict in five lines)

1. In every framework on the list the defect of the product formula is a GROUP HOMOMORPHISM d_S: K^× → ℝ (Theorem L; CITED-READ at
   source for each framework). Weil's R is a quadratic form of infinite rank on every window (Lemma W). R is not a defect.
2. Where the defect is nonzero it is POSITED (a dropped or re-weighted set of places; a Jensen boundary term); where the structure
   is canonical it is zero BECAUSE the arithmetic intersection of a principal divisor vanishes (CM 3.2.5–3.2.6): properness of a
   canonical adelic curve IS the canonical-height mirror (SQ-2) in adelic clothing (Proposition F).
3. On ζ's natural families (cyclotomic C_d; lam's torsion T_𝔞) every defect Gram, for every weight vector, is a re-weighted PRIME
   side supported on prime-power ratios; R's comb Gram is nonzero at every pair (Theorem S). CERTIFIED: for every weight vector the
   relative distance ‖R − D_w‖/‖R‖ ≥ 0.996210 on the registered window (Arb, both designs). The defect never sees the zero side.
4. The one framework in which the zero side IS a defect is Weil's explicit formula in Tate–Connes form (Connes App. II (21)): there
   R = Δ(h ∗ h̃) is the defect BY DEFINITION (KT1) and Δ ≥ 0 ⇔ RH (Connes Thm 5); the S-local part is a theorem (Thm 4) and on a
   window is window positivity ((Precision)). The one canonical QUADRATIC defect (variance of log|·|_ω under ν) is a covariance
   source: NIP-1 Theorem N1.
5. Verdict against KT-ORTH1 v1: NO (items 2, 3, 4 fail; 5 fails at (iv)). Early stop of PLAN §3 TRIGGERED: the direction reduces
   to KT1 + the mirror + N1, with (Precision) at the Tate–Connes end.

## 1. Framework table (task 1)

| Framework (source, CITED-READ) | The "defect" | Forced or posited | Linear/quadratic | Sees the zero side? |
|---|---|---|---|---|
| Chen–Moriwaki adelic curves (1903.10798 §3.1: (K,(Ω,𝒜,ν),φ); (3.1) ∫_Ω ln|a|_ω ν(dω) = 0 = "proper") | d_S(a) = ∫_Ω ln|a|_ω ν(dω) when the curve is not proper | Posited: the only non-proper constructions are 3.2.9 (restriction to a measurable subset of Ω: "not necessarily proper, even if S is proper") and amalgamations with it; every named example 3.2.1–3.2.6 is proper, 3.2.5–3.2.6 by d̂eg(D̄_1⋯D̄_d·(̂f)) = 0 | linear (homomorphism) | No: a functional of log|a|_v |
| Chen–Moriwaki algebraic coverings (Thm 3.3.7(5) eq. (3.9); Prop 3.4.10) | [K′:K]∫ ln|b|_x dν_{K′} = ∫ ln|N_{K′/K}(b)|_ω dν_K | Forced from the base: the extension's defect is the base's defect of the norm; proper ⇒ proper | linear | No |
| Gubler M-fields / BPS adelic fields (1105.5584 Def 1.5.1: def(α) = Σ_v n_v log|α|_v "is a group homomorphism"; heights live in ℝ/def(K^×), Def 1.5.9; Ex 1.5.5: (ℚ, M_N), def(K^×) = Σ_{p|N} ℤ log p) | def: K^× → ℝ | Posited (drop the places dividing N) | linear | No: a truncated prime side |
| Globally valued fields (2409.04570 Def 7.1 axiom (4); Thm 7.7; Cor 7.11; Thm 8.1) | none: the product formula is an AXIOM; MVFs (no product formula) "do not form an axiomatisable class"; the positivity in a GVF is a linear functional on ADiv_ℝ(F) vanishing on principal and ≥ 0 on EFFECTIVE arithmetic divisors (Sza23 Thm C) | Forced zero (axiom); positivity = effectivity, linear | linear | No |
| Continuous family of places (CM 3.2.5: ℚ(T) with Ω = closed points ⊔ primes ⊔ the unit circle with Lebesgue measure; BYDHS (4): Gauss norms + Mahler measure + Weil heights of the points) | 0 | Forced: = d̂eg(ĉ_1(O(1),‖·‖)·(̂φ)) = 0 on ℙ¹_ℤ (CM 3.2.5 last display: "horizontal, vertical and Archimedean contributions in the arithmetic intersection product") | — | No |
| Topological adelic curves, Nevanlinna (2503.20156 Def 2.1.1 d_S(f); §2.5.3 S_R: d_{S_R}(f) = log|c(f,0)|, Jensen; §3.2 families, "asymptotically proper" when d is bounded; Thm E = First Main Theorem) | log of the leading Laurent coefficient at 0 (bounded in R) | Posited by the choice of base point/disc; canonical given it; the "approximate product formula" = Jensen with O(1) error (BYDHS p. 2 (3), Vojta's dictionary CITED-SECOND) | linear, bounded | No (zeros of f enter the FINITE side N(r,f), a counting function, not a location) |
| Weil height machine, "heights up to O(1)" (BPS Def 1.5.9: height well defined in ℝ/def(K^×)) | the class of def(K^×) | Posited | linear | No |
| Tate–Connes: explicit formula as a product formula for test functions (math/9811068 App. II (5)–(11), (21); Thm 4; Thm 5) | Δ = log|d^{−1}|δ_1 + D − Σ_v D_v = the zero side: ĥ(0)+ĥ(1) − Σ_ρ ĥ(ρ) = Σ_v Pfw∫ h(u^{−1})/|1−u| d^*u | Forced (a theorem: the explicit formula), but R = Δ(h∗h̃) is then R by DEFINITION (KT1); Δ ≥ 0 ⇔ RH (Thm 5) | quadratic only after pairing h with itself | YES — tautologically; its sign is the conjecture |
| Nevanlinna Second Main Theorem / abc (defect relation Σδ(a) ≤ 2 from N_ram ≥ 0; arithmetic analogue Vojta/abc, OPEN; Granville–Stark 2000: uniform abc ⇒ no Siegel zeros for odd χ_d via L(1,χ_d) and CM heights — FROM MEMORY, source not reachable this session, not load-bearing) | the deficiency δ(a) | Derived in Nevanlinna theory; posited (conjectural) in arithmetic | linear in the counting functions | Only a special value (L(1,χ)), one real zero of a Hecke character's L; location-free for ζ itself |

## 2. Theorems (task 1–2)

**Theorem L (linearity; CITED-READ + PROVED).** For an adelic curve (or M-field, GVF structure, topological adelic curve) on K,
d_S(ab) = d_S(a) + d_S(b): d_S is a homomorphism K^× → (ℝ, +) (BPS 1105.5584 Def 1.5.1 states it; it is ∫ ln|ab| = ∫ ln|a| + ∫ ln|b|).
Its image is a subgroup of ℝ; its "sign" is not a well-posed notion (a nontrivial homomorphism to ℝ takes both signs). Weil's form
R(h) = Δ(h ∗ h̃) is a Hermitian form on C_c^∞ of the idele class group, of infinite rank on every window (sq1 Lemma W, CITED-RECORD
sq1/GATE_SQ1.md :13). Consequently R is not d_S for any S, and a quadratic form built from d_S is of one of three kinds (bb L1): (i) d_S ⊗ d_S (rank
one); (ii) a pairing of d_S with a POSITED bilinear form (KT1); (iii) d_S composed with a CANONICAL bilinear map into K^× — e.g.
(D, D′) ↦ Res(Φ_d, Φ_e), the intersection of two classes, so that D_w(d,e) = −d_S(Res(Φ_d,Φ_e)) up to the sign convention. Cases
(i)–(ii) close trivially (rank one; KT1): this is the class D-lin of §6. Case (iii) is D-fam (closed by Theorem S under
Galois-invariant weights) together with O1 (open beyond that hypothesis).

**Theorem C (the canonical quadratic defect is a covariance; PROVED; the word "only" is a K1 JUDGEMENT, bb).** The quadratic
functional of the local terms that a measure space of absolute values supplies by itself (∫(·)² dν and (∫·dν)²; "only" in the K1
sense: no further structure posited) is Var_ν(a) := ∫ (ln|a|_ω)² ν(dω) − (∫ ln|a|_ω ν(dω))² ≥ 0 (and its
polarisation Cov_ν). This is the state-type source (𝒜, π, φ) = (L^∞(Ω, ν), a ↦ ln|a|_·, ∫·dν) of NIP-1 Theorem N1 (nip1/SCOPE.md
:245–:258): by N1(b) its content on a window is the window form, and by N1(c)(iii) requiring it to equal Weil's on window L is window
positivity at L — (Precision). Reduces to N1.

**Theorem S (support; PROVED, CERTIFIED).** Let w = (w_v)_{v ∈ M_ℚ} be any weights (every adelic structure on ℚ integrates to such
weights by Ostrowski, CM Prop 3.1.1–3.1.2's κ(ω); every Chen–Moriwaki extension to K/ℚ reduces to the base by (3.9)). On the
cyclotomic configuration C_d ⊂ ℙ¹_ℤ the defect Gram is D_w(d,e) = Σ_p (w_p − w_∞)·φ(min(d,e)) log p·[e/d = p^{±k}] (local lengths
W2 §3 / lam Prop C's 𝔾_m case; archimedean −log|Res(Φ_d,Φ_e)| = −Σ_p(·) by the mirror, metric Theorem M(c)): supported on
prime-power ratios, with sign = sign(w_p − w_∞), i.e. posited. On lam's torsion multisections T_𝔞 ⊂ E/O_K the same with
φ_K(min)·log N𝔭·[𝔞/𝔟 = 𝔭^{±k}] at good primes (lam Prop C–D). Weil's comb Gram R(d,e) = c(e/d) − Λ(e/d)(e/d)^{−1/2}[prime power],
c(ν) = ν^{1/2} + ν^{−1/2} − ν^{1/2}(1/|1−ν| + 1/(1+ν)) = (ν³ − ν² − ν − 1)/(ν^{1/2}(ν² − 1)) for ν > 1 (PREREG §0; re-verified in Arb,
out (a)), vanishes at NO rational ratio (ν³ − ν² − ν − 1 has no rational root; its real root is the tribonacci constant 1.83928…, where
the continuous part of Weil's distribution changes sign — a curiosity, not used). Hence for every w, D_w ≠ R, and
‖R − D_w‖_F ≥ (Σ_{e/d ∉ prime powers} c(e/d)²)^{1/2}. CERTIFIED on labels 1 ≤ d < e ≤ 60 (1770 pairs, 133 prime-power ratios):
lower bound 315.0105 ± 6e−16, ‖R‖_F = 316.2088 ± 2e−14, relative ≥ 0.996210463 ± 2e−16 (out (b)); the floating least-squares fits
(COMPUTED) reach 0.99744 (ideal) and 0.99744 (W2 first-step design), rank 17, i.e. the weights can fix 15.7 of the 316 only on the
prime-power entries. The defect sees only the prime side; it cannot see the archimedean continuum c(ν), let alone the zeros.
D1 (bb, REVIEW_ORTH1_DEFECT e314242a; post-registration addition, bb's COMPUTED 266.59 / 0.843 as the values to match): since
c(ν) ≈ ν^{1/2} + ν^{−1/2} for large ν, the 0.9962 is dominated by the POLE term, which a construction may supply canonically (KT81 item
4 allowed its subtraction). Freeing the pole plane A/√(de) + B(√(e/d) + √(d/e)) + C√(de) as three further columns: the defect columns
vanish on the non-prime-power pairs, so for EVERY (w, A, B, C) the non-pp residual is ≥ min_{A,B,C}‖c − P_{A,B,C}‖_{non-pp}, a
3-parameter least squares whose minimum ‖c‖² − cᵀM(MᵀM)^{−1}Mᵀc is CERTIFIED (Arb, arb_mat solve): 266.592111294311 ± 2.7e−13,
relative floor 0.843088856733 ± 3.1e−13 (scripts/d1_poleplane.py bc93c193 → out/d1_poleplane.txt 86493701; matches bb's 266.59,
≥ 0.843). The full-design floating fit (COMPUTED) gives total residual 267.51, relative 0.8460. The gap is the archimedean continuum
k_∞, not a pole-plane artefact.

**Proposition F (forced ⇒ zero; CITED-READ).** Chen–Moriwaki 3.2.5 (ℚ(T)) and 3.2.6 (function field of an arithmetic variety with a
nef polarisation D̄_1,…,D̄_d) prove properness by the identity 0 = d̂eg(D̄_1⋯D̄_d·(̂f)) = d̂eg(⋯·((f),0)) − Σ_p ∫ ln|f|² dμ_p −
∫_{X(ℂ)} ln|f|² c_1(D̄_1)∧…∧c_1(D̄_d) (3.2.6 last display): the archimedean integral cancels the horizontal and vertical sums. This is
CM's identity — the invariance of the arithmetic degree under rational equivalence (principal divisors), in any dimension — which
on surfaces is metric Theorem M(c); it is the product-formula cancellation of the prime side that SQ-2 recorded as the
canonical-height mirror (bb's wording; Theorem M itself is not invoked on CM's metrics). So in every geometry-fixed adelic
curve the defect is zero by the mirror; a nonzero defect needs a dropped place (BPS Ex 1.5.5, CM 3.2.9) or a Jensen base point
(Sédillot §2.5.3): posited (KT1).

**Proposition E (the zero side as a defect; CITED-READ).** Connes App. II (21): ĥ(0) + ĥ(1) − Σ_{L(χ,ρ)=0} ĥ(χ,ρ) = (log|d|)h(1) +
Σ_v Pfw∫_{k_v^×} h(u^{−1})/|1−u| d^*u. Read as a product formula for the test function h on C_k (Tate: Poisson summation on 𝔸/k
Mellin-transformed), the sum of local terms Σ_v D_v fails to equal the pole term D by exactly the zero side: Δ = D − Σ_v D_v
(plus the discriminant term). The zero side is the defect — and R(h) = Δ(h ∗ h̃) is R by definition (KT1 guard G1 verbatim:
"if the primitive Gram is −Weil by definition … it is dead"). Positivity: Connes Thm 5, (a) global trace formula ⇔ (b) RH for all
Grössencharakters (proved for function fields, where RH is Weil's theorem; the number-field case "left open"); the S-local formula
Thm 4 = Σ_{v∈S} D_v is a theorem and on a window L with S ⊇ {p ≤ e^L} coincides with the window form: window positivity, (Precision)
(nip1 N1(c)(ii) records the same: "the limiting equality is the global trace formula, RH-equivalent (Connes 1999 Thm 5)").

## 3. Task 2: can R (or R_K) be the defect form of a canonical construction on a natural family?

No, in three layers, each decidable and decided:
(i) Type: a defect is a homomorphism (Theorem L); R is a quadratic form of infinite rank (Lemma W). The canonical quadratic object
    (Theorem C) is N1.
(ii) Content on the families: on C_d (sq1/rr) and T_𝔞 (sq2/lam) every defect Gram is Σ_p (w_p − w_∞)·(prime side) (Theorem S): it
    re-expresses the prime side with free signs and is blind to the archimedean continuum and to the zeros; CERTIFIED relative gap
    ≥ 0.9962 to R on the registered window. For R_K the same with Λ_K (lam Prop C). "Does the defect see the zero side?" — NO,
    except in Proposition E, where it is the zero side by definition and its positivity is RH.
(iii) Sign: a nonzero defect's "positivity" is sign(w_p − w_∞): posited (KT1); in the canonical examples the defect is 0 (mirror).

**bb's note (does the mirror have an analogue on a NON-proper adelic curve? — decided, not assumed, in Theorem S).** Theorem M is
not invoked on the non-proper curve. The input is the exact identity of NUMBERS log|Res(Φ_d,Φ_e)|_∞ = Σ_p v_p(Res) log p (the
standard product formula for the element Res ∈ ℚ^×, metric Theorem M(c) used only to identify the archimedean local term of the
standard places). On a non-proper structure with weights w the mirror FAILS by exactly the defect: the Gram is NOT 0 but
D_w = Σ_p (w_p − w_∞) L_p, a re-weighted prime side. So the analogue of the mirror on a non-proper curve is "mirror plus a linear,
prime-power-supported, sign-posited remainder"; what the remainder never contains is the archimedean continuum c(ν) or any zero
term (CERTIFIED gap ≥ 0.9962). For structures outside the hypotheses (non-Galois-invariant archimedean weights on ℚ^{ab}, §6 (O1))
the mirror fails differently (unit logarithms at individual embeddings) and that class is reported open, not closed.

## 4. Task 3: the pre-registered test and its calibration (out/defect_run.txt 2d79fcc1)

Predictions P1–P5 of PREREG d7f8b8c2: ALL CONFIRMED, none falsified.
(a) CERTIFIED c(n) > 0 and closed form, n = 2..60 (e.g. c(2) = 0.23570226039551584147 ± 3e−21, c(6) = 2.0179129785785229095 ± 3e−20).
(b) CERTIFIED relative gap ≥ 0.996210463230845 ± 1.5e−16 for every weight vector (P2 predicted ≥ 0.5); with the pole plane freed
    (D1, bb's addition, not pre-registered): CERTIFIED ≥ 0.843088856733 ± 3.1e−13 for every (w, A, B, C).
(c) Support criterion (the only decidable test a product-formula defect yields: is the Dirichlet-series prime side Λ_F prime-power
    supported?), n ≤ 200, Arb balls:
    | object | non-prime-power n with Λ_F(n) ≠ 0 (certified) | closure-rule reading |
    |---|---|---|
    | ζ | none of 139 (balls contain 0; exactly 0 by the Euler product) | — |
    | ζ_{ℚ(i)} | none of 139 (exactly 0) | (ii) consistent |
    | DH (c = [1,κ,−κ,−1,0] mod 5, κ = 0.28407904384041229603 ± 2e−21) | 64 of 139; Λ_DH(6) = (1+κ²)log 6 = 1.93635607662104 ± 1.2e−15 (exact) | (i) fails at "no Euler product": as required |
    | EP5 (F/2, F = ζL(χ₋₂₀)+L(χ₋₄)L(χ₅); r_{x²+5y²} cross-checked against the character formula, 0 mismatches ≤ 200) | 18 of 139; Λ_F(6) = 2 log 6 = 3.58351893845611 ± 2e−18 (exact) | (i) fails at "no Euler product": as required |
    | Weng W | ξ_W not a Dirichlet series: clause UNDEFINED (F6); under WENG_ZOO §1's assignment c(p^{2k}) = 2 log p: prime-power supported, PASS | (iii) not failed at an RH-type step |
    | W_T (0 < T < 1) | same prime side for every T (T enters only through the archimedean factors T^{s−1}, T^{−s}): PASS | (iv) NOT failed at DOM or anywhere: (iv) FAILS |
    Reading: the support criterion is an Euler-product detector (it separates DH/EP5 from ζ/ζ_K exactly at the Euler product) and
    carries no information about zeros (it cannot distinguish the RH-false W_T from the RH-true W). Clause (v): not reached.
Cost: 0.1 s CPU (PREREG budget < 0.1 CPU-h).

## 5. Obstruction map (PLAN §2; declared in PREREG §2, outcome here)

- N1: HIT by the only canonical quadratic defect (Theorem C). Not escaped.
- Canonical-height mirror: HIT — properness of every canonical adelic curve is the mirror (Proposition F). Not escaped.
- Lemma W: HIT — a homomorphism is rank one against R's infinite rank (Theorem L). Not escaped.
- Lemma H: not engaged (no Hecke algebra enters; the cyclotomic family is rr's, not a tower).
- KT1: HIT twice — non-proper structures are free weights (sign posited); R = Δ by definition in Tate–Connes form (Proposition E).
- KT39: Δ ≥ 0 as an input is RH (Thm 5); no construction here uses it. KT73: nothing passes any test.
- (Precision): HIT at the Tate–Connes end — the S-local trace formula on a window is window positivity (Proposition E).
- (Phase), (Reach), AH: not engaged (no large-value, zero-density or statistical input; the Nevanlinna direction, if pursued for ζ,
  would be location-free counting of a-points (δ(a,ζ) = 0, Ye 1999 FROM MEMORY) and so AH-blind; not pursued).
- SYNTHESIS note 2: the defect sign, where it exists, is "trivialised" in a stronger sense than (i): it is not a form at all but a
  homomorphism; the canonical cases lose it at the archimedean place exactly as (ii) describes (the mirror).

## 6. Verdict: the lead's T-D1 (PREREG_LEAD 93b0a9e0) and KT-ORTH1 v2 items 0–8 (PLAN v2 §3, IN FORCE)

**T-D1 (class D: non-proper, or proper with a canonical correction, adelic structures on ℚ or K imaginary quadratic, outputting a
quadratic form Q_S "through the defect"): FAILS, at each of its three named failure modes, by proof.**
- Every S in class D whose Q_S contains ζ's prime side Λ(n)/√n has it as Σ_p (w_p − w_∞)·Λ(p^k)p^{−k/2}·[prime-power ratio] on a
  family of classes (Theorem S): the weights ARE the sign, chosen (KT1; early stop (b) for any fitted w); and Q_S ≠ R with a
  CERTIFIED relative gap ≥ 0.9962 (no "Q_S = R", no "Q_S − R of a named sign": Q_S − R = −c(e/d) on every non-prime-power pair and
  c changes sign below the tribonacci constant, so it is indefinite; no inequality "Q_S controls R" is available since Q_S is blind to
  the archimedean continuum c).
- Every canonical (geometry-fixed) S on the list is proper: Q_S ≡ 0, no prime-indexed terms, the prime side mirrored at the
  archimedean place (Proposition F; SYNTHESIS note 2 (ii)).
- The one S with Q_S = R is Tate–Connes (Proposition E): Q_S = R by definition — early stop (b).
- The canonical quadratic object of a measure on places (variance) is N1 (Theorem C). T-D2 (Grams on DH/ζ at the windows of
  record, ww1/W1 conventions) is NOT reached: no candidate survives T-D1; the support calibration of §4(c) was run in its place as
  registered.

**KT-ORTH1 v2, items 0–8.** 0. Statement exact: yes (§2). 1. Labels: every load-bearing step PROVED or CITED-READ (Granville–Stark,
Ye: FROM MEMORY, not load-bearing). 2. Derived sign (K1, ONE object): FAIL — a non-proper defect's measure is chosen (its sign is the
sign of w_p − w_∞); the canonical measures give 0; the Tate–Connes defect's sign is RH. 3. ζ content: FAIL — on ζ's families the
defect is a re-weighted prime side; for ζ_K (KT82 T3 by reference) the torsion-family defect Gram converges to no named form
(support), K is fixed, no ζ·L(χ_K) split is used, Γ_ℂ's kernel never appears in a defect. 4. Orthogonality BY PROOF: FAIL — the
constructions lie INSIDE the hypotheses of N1 (Theorem C: a state on L^∞(Ω,ν)), of the mirror (Proposition F: CM's semipositive
adelic metrics are admissible and the properness identity is Theorem M(c)'s cancellation), of Lemma W (Theorem L: a homomorphism is
a rank-one object); Lemma H/H′ not applicable (one-line reason: no Hecke operator or tower enters, the families are rr's C_d and
lam's T_𝔞 indexed by ideals, not by Hecke correspondences); KT1 twice (fitted w; R = Δ by definition). (Precision) applies to the
Tate–Connes end (S-local = window form); (Phase), (Reach), AH, KT73: outside scope (no large-value, zero-density or statistical
input; nothing passes any test). 5. Calibration: (i) met (DH, EP5 fail at "no Euler product", certified Λ_F(6) ≠ 0), (ii) met
(ζ_{ℚ(i)} prime-power supported), (iii) met or undefined (W: F6), (iv) FAIL (W_T not failed at DOM or anywhere: the criterion is an
Euler-product detector), (v) not reached. KT82 S4 (CM field enters through T_𝔞 on E/O_K): on the End(E)-only target (principal
ideals) the defect Gram is supported on principal prime-power ratios and so differs from EP5's prime side at the named step "support
at n = 6" (Λ_{EP5}(6) = 2 log 6 ≠ 0 while the defect Gram has no entry at a ratio that is not a prime-ideal power; (2) = 𝔭₂², (3) =
𝔭₃𝔭₃′ in ℚ(√−5)); on the all-ideals target (ζ_K) the support passes and the c-continuum gap remains: a named FAIL on EP5, no false
PASS. 6. Pre-registration: PREREG.md d7f8b8c2 written before the proofs and the run; P1–P5 reported as registered (§4). 7. No
collapse: FAIL (KT1 twice). 8. bb: not yet; governance: nothing leaves the team.
**Gate default NO stands. Verdict: NO.**

**Early stop (a) — sub-classes closed, with the hypotheses stated in PREREG.md before the proofs (P1, P2, P3):**
- D-lin (PREREG P1; class worded per bb L1): adelic curves / M-fields / GVFs / topological adelic curves and their families, with
  Q_S = F(d_S) and NO further canonical bilinear structure, i.e. Theorem L's cases (i) d_S ⊗ d_S and (ii) a posited pairing: CLOSED
  by Theorem L + Theorem C (rank one / KT1; the variance case is N1). Case (iii), d_S ∘ (canonical bilinear map into K^×), is NOT
  in D-lin: it is D-fam below (closed) together with O1 (open).
- D-canon (PREREG P3): the geometry-fixed examples CM 3.2.1–3.2.6, BYDHS (4), and every algebraic covering of them (CM Thm 3.3.7(5),
  Prop 3.4.10): CLOSED by Proposition F (the mirror).
- D-fam (PREREG P2): any weights on M_ℚ (every adelic structure on ℚ, by Ostrowski; every Chen–Moriwaki covering, by (3.9)), Q_S =
  the defect Gram on C_d or T_𝔞: CLOSED by Theorem S (support; KT1 for the sign).
  Pending bb's independent check (early stop (a) requires it).
**Reported as OPEN, not closed (outside the stated hypotheses):** (O1) adelic structures on K = ℚ^{ab} (or ℚ̄) whose archimedean
weights are NOT Galois-invariant over ℚ (not Chen–Moriwaki coverings): there the defect of an individual conjugate Φ_d(σζ_e) is
Σ_σ m_σ log|σΦ_d(ζ_e)|, nonzero at non-prime-power ratios (e.g. |1 + ζ_5| = 2cos(π/5)); by Theorem L it is still linear in the
weight vector m (sign posited, KT1) and its content is the logarithmic embedding of cyclotomic units (Kummer: L(1,χ) special values,
item 3), but as a CLASS it is not closed by Theorem S and is left to the record. (O2) uncountable base fields and pseudo-absolute
values (Sédillot) beyond the Nevanlinna family: Theorem L applies (Def 2.1.1 d_S is linear), nothing else was checked.

## 7. What would still escape (honest)

A framework whose "elements" are objects with a QUADRATIC log-size and a canonical, non-proper product formula. The record's only
instance of quadratic log-size is the arithmetic intersection pairing (SQ-2), whose product formula is the mirror (proper by Theorem M
for every admissible metric; non-admissible Green's functions are posited). The only derived defect-positivity that sees zeros is
Nevanlinna's Second Main Theorem (N_ram ≥ 0, zeros of f′); its arithmetic twin (Vojta/abc) is open, and its only recorded contact
with an L-zero is a special value (Granville–Stark, FROM MEMORY). Neither meets items 2–3. The open sub-class (O1) of §6 is the one
place a defect carries more than a re-weighted prime side; what it carries is the unit-log lattice, a special-value object. Nothing in
this memo constrains a zero of ζ.

## 8. Files

PREREG.md d7f8b8c2 (unchanged); scripts/defect_run.py feaf4aff; out/defect_run.txt 2d79fcc1; scripts/d1_poleplane.py bc93c193;
out/d1_poleplane.txt 86493701; pre-edit copies MEMO_9d0b90e4.md (before bb's L1/D1/labels; 939e5767 was not kept, bb nit); this
memo. bb's review: orth1/REVIEW_ORTH1_DEFECT.md e314242a (NO CONFIRMED; early stop (a) for D-canon, D-fam, and D-lin as worded in §6;
early stop (b) for Prop E).
Sources at source (this session): Chen–Moriwaki 1903.10798 (§3.1 p. 176–177, §3.2 p. 178–185, Thm 3.3.7 p. 192, Prop 3.4.10 p. 202,
§3.5 p. 206); BPS 1105.5584 (Def 1.5.1–1.5.9, Ex 1.5.5, p. 32–36); BYDHS 2409.04570 (p. 1–5, Def 7.1 p. 29, Thm 7.7 p. 32, Cor 7.11
and Thm 8.1 p. 33); Sédillot 2503.20156 (p. 5–6, Def 2.1.1 p. 29–30, §2.5.3 p. 38–39, §3.2 p. 43); Connes math/9811068 (Thm 4 p. 31,
Thm 5 p. 42, App. II p. 68–71). Record: sq2/GATE_SQ2.md 383be244; sq2/metric/MEMO.md §3.1; sq2/lam/MEMO.md Prop C–D; sq1/rr/MEMO.md
Lemma 2.4; nip1/SCOPE.md Thm N1; dhz1/DHZ1_SCOPE.md :134–139; next1104/cal/WENG_ZOO_DRAFT.md §1; KT_INDEX.md KT1 (:129), KT4, KT77.
