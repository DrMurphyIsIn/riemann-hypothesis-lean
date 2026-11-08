# WALL-8 Gate 0 (round lead: Research Partner, session [session ref]), 2026-10-15. CLOSED: content approved by bb (gate acdc17ce; B f5b966e5, S 8ad49221, A f5b9ddab, T 90fc728b)

conjecture1_proved = False. All the work is AI work. Nothing here is progress on RH. Round opened on the user's word
"Start the new assault" (typed in the Research Partner's session); plan wall8/PLAN.md; bb's criteria
[auditor's tree]/review_wall8/CHECKLIST.md; bb's gate review [auditor's tree]/review_wall8/REVIEW_GATE.md (the previous gate,
md5 c95d7042, was NOT recorded; pre-edit copy gates/out/gate0_pre_g8review.md). KT58 is FINAL (the lead's decision of
2026-10-15); the lead assigned KT-B1, KT-S1, KT-A1 the numbers KT59, KT60, KT61 (round order, then closure order B, S,
A; dated 2026-10-15; to be cited by KT_INDEX version once issued).
CORE.md (version 2026-10-15.5, md5 25099a1c) is the core wording of record; this gate does not restate it.

- **Tracks.**
  - B (divisor positivity) wall8/B/divisor_positivity.md: version of record (bb) revision 5 md5
    f5b966e55adca450e425804a71fec204 (lineage 769c8398 → 5e8e787a → d0b43b86 → eb610a56 → aeb80233 → f5b966e5; pre-edit
    copies in B/out/; revision 4 REVIEWED, not of record); reports REVIEW_B.md, REVIEW_GATE.md.
  - S (Siegel first) wall8/S/siegel_first.md: version of record (bb) revision 2 md5
    8ad49221315dcf1f9a7bafa51247b740 (lineage ced0db89 → 4920925e → 8ad49221; nits only in revision 2); report REVIEW_S.md.
  - A (finite-rank Theorem A) wall8/A/finite_rank.md: version of record (bb) revision 5 md5
    f5b9ddab00ed7a07527b8d1ecbe0d351 (lineage 4885f6ec → 843a306e → fb1f3aa7 → b5a3d3b1 → b2e2285d → f5b9ddab; nits only in
    revision 5); KT-A1 at §7a; report REVIEW_A.md.
  - T (PP(γ₁) sieve check) wall8/T/pp_check.md: version of record (bb) revision 3 md5
    90fc728b0e991fd3b10b806fb3eab0ef (lineage 058fcc09 → cc7492fb → 61e330a4 → 90fc728b; scripts and outputs with md5s in
    T/out/; revisions 1–2 REVIEWED, not of record); consistency only; report REVIEW_T.md.
- **Hypothesis scope (inherited, binding).** "Under QRH(0.6)" binds ζ only. "Passes the calibration set" is WALL-7's
  operational rule (fails each zoo fake at exactly the axiom it breaks, step named; consistent with the
  Platt / Watkins / Lu–Zaman–Zhao verified ζ_K zeros); an empty set is never passed.

## Verdict: NO on B, S and A; T is consistency evidence only. The wall holds; its two theorem-shaped questions now have answers: B a theorem-shaped NO; A settled in d = 1 and in d = 2 at q_F ∈ {1, 2, 3, 4} (any Γ-factor at q_F = 1; Γ_C-type, integer weight, entire or polar k = 1, at q_F ≥ 2), with the open point named

**The question.** Make "Siegel first" operational and test it on the team's own objects; settle, or state exactly, the
two theorem-shaped questions WALL-5/7 produced that do not reduce to RH: finite-rank Theorem A (Q-N5), and whether
positivity of integer multiplicities can control a relative divisor (D-arith's pole budget, gap (a)).

**What WALL-8 found.**

1. **Divisor control from positivity is a transfer, not a source, and the strict D-arith class has no structure to
   transfer along** (B). In the one classical setting where a relative divisor ζ_K/ζ_k of P*-type objects is controlled
   in the whole strip from non-negative integer multiplicities (Dedekind's conjecture: Aramata–Brauer for K/k Galois,
   Uchida / van der Waall for solvable Galois closure, OPEN in general; CITED-SECOND through Bhakta 1807.09921, Wong's
   thesis and HKMS 2107.03269; Heilbronn 1973 CITED-READ; Wong's axioms via Cimpoeaş 2409.16939 CITED-READ; Stark 1974
   CITED-SECOND for Thm 3 and CITED-ABS for Lemmas 3 / 8 via CLZ 2510.02309), the engine is Heilbronn–Stark restriction +
   Parseval on the group + non-negativity of orders at the cyclic layer, which is Hecke's theorem, i.e. Selberg axiom (ii)
   at the abelian layer = the FE clause (P2). Foote–Murty's Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)² (orders with sign, all
   s₀ ∈ ℂ; original statement page not seen; CITED-SECOND) is reproduced and bb-verified. P1 enters only in the structured
   form m_{p,k} = r_G(Frob_p^k); the simple pole (P3) enters as the input at s₀ = 1 from which L(1, χ) ≠ 0 and then
   Chebotarev follow. Nothing in Heilbronn, Foote–Murty or Stark locates a zero.
   - **Lemma B1 (PROVED, elementary; bb re-derived).** A strict-ℙ system ∏_p (1 − p^{−s})^{−m_p} equals a Frobenius-type
     L(s, r_G) (regular, faithful representation) iff Frob_p = 1 and m_p = |G| for every p. So no non-constant strict-ℙ
     integer system carries a Frobenius-type induction structure; the Heilbronn mechanism cannot be stated there at all.
   - **Prop B2 (PROVED, formal).** For support ⊆ ℕ a formal Beurling Galois datum exists, ACH1–2 hold formally, and every
     Heilbronn conclusion follows once ACH3 (holomorphy of the twisted L-functions at the linear layer) is supplied (for
     abelian G the conclusion IS ACH3); ACH3 is a twisted-counting hypothesis the untwisted N = Ax + O(x^θ) does not imply
     (the ζ_K instance of the tag-team synthesis §3.1, bb-confirmed: θ_K = 1/3 says nothing about L(s, χ_D)).
   - **Foote–Murty vs Prop D.** Parseval on L²(G) at one point (zero side, first moment, no scale) against Parseval on
     L²(dt) at a prime scale (prime side, second moment, Montgomery–Vaughan): neither is a special case of the other (no
     mapping exists: the explicit formula maps orders linearly to c_n, never to c_n²). For ζ_K/ζ the prime-side energy is
     (|G| − 1)·π_{[y,2y)} ≍ y/log y (COMPUTED for an S₃ closure, ratio 4.999 at 2²⁴, → |G| − 1 = 5; bb re-ran an
     independent sieve, REVIEW_B correction note), so ζ_K/ζ is the paradigm uncontrolled ratio, outside Prop D's (H4).
     **Prop B3 (PROVED sketch):** Prop D holds verbatim with poles in the finite divisor.
   - **The strongest non-GRH-hard divisor statement:** (S1, trivial) in Re s > θ every pole of F_m sits at a zero of ζ
     with order ≤ ord ζ; (S2, PROVED sketch) in Prop D's controlled class the whole divisor of F_m, zeros and poles, lies
     in Re s ≤ 2σ (symmetric D-arith). **(S3) The Dedekind direction "F_m has no poles in Re s > θ" is FALSE in the
     strict-ℙ class with θ < 1/2, CONDITIONAL on C1 and C2:** the new object **PP(γ₁)** (BDR-deletion's recipe with the
     sign reversed and a p^{±iγ₁} twist; m_p ∈ {0,1,2,3}) has, almost surely and unconditionally (partial summation against
     the deterministic Broucke–Vindas bound, at k = 1 as at k ≥ 2; bb's correction in REVIEW_GATE.md),
     F_m = ζ(s+½−iγ₁)ζ(s+½+iγ₁)e^R with R holomorphic on Re s > 1/4, hence simple poles of F_m at ρ₁, ρ̄₁; C1 (BDR's
     (5.5)-type discrepancy transferring to the oscillating densities) gives the growth R ≪ √log(|t| + 2), hence
     θ_ms ≤ 1/4 + ε (with (M2)) and θ_pw ≤ 2/5 + ε [C2: Titchmarsh §7.2 mean square left of 1/2 and §7.6 fourth moment
     right of 1/2, FROM MEMORY; Perron contour at σ₀ → 1/4⁺ with Hölder (2,4,4); bb re-derived the chain]. Not computed in
     B; T's sieve is COMPUTED consistency evidence only. The poles sit at Re s = 1/2 ≤ 2θ_ms (PROVED a.s., since θ_ms ≥ 1/4), with
     equality under C1 and (M2) (B's upper bound), so S2 is sharp for poles as BDR-deletion makes it sharp for zeros; D-arith itself is not violated.
     **Correction to position_twist.md §Q-C** (applied by the lead as dated note 2): "in every controlled construction
     (TW, BDR-deletion), ζ_{P_m} vanishes at ζ's zeros and F_m is pole-free" has the counterexample PP(γ₁), conditional as
     stated; the gap-(a) pole budget is realisable one pair at a time at mean-square cost θ_ms = Re ρ/2, not merely "not excludable".
   - **KT-B1 → KT59** (B §3.6): divisor control from positivity needs an induction structure and an analytic linear layer
     (ACH3); six checkable conditions for any proposal claiming divisor control of ζ_{P_m}/ζ from positivity + integrality:
     (1) the group acting on the primes with ζ_P = L(s, r_G) at the Euler-product level (strict-ℙ: decided by Lemma B1,
     passes iff m constant; ℕ-support: f_p·g_p = |G| plus an element of order f_p); (2) Brauer induction with intermediate
     Euler products and ACH1–2 as identities; (3) the linear-layer theorem (ACH3) and its source (classically Hecke's FE;
     otherwise twisted counting bounds derived from the hypotheses); (4) any Chebotarev-type input declared with the line
     where it enters; (5) the zero claim declared and routed to KT53(b) / KT58; (6) calibration on ζ_K, K = ℚ(√D) (must
     pass 1–3 and answer "nothing" at 5), TW, BDR-deletion, G, PP(γ₁), with the failing item named.
   - **Label line for this gate (bb):** Foote–Murty CITED-SECOND; Stark CITED-SECOND (Thm 3) / CITED-ABS (Lemmas 3, 8);
     the holomorphy identification ζ_P = ζ·G and "G holomorphic near the point" are NOT kernel-checked (of the N9 lemmas B
     uses, only N9.lemma_a / N9.lemma_a_nat and N9.N91c_contra / N9.N91c_contra_nat are KERNEL, per wall5/T/N9_KERNEL.md).

2. **Siegel first: the Conrey–Iwaniec chain dies at the functional equation, and C_θ is free in the Beurling class ("few
   integers" holds only relative to it)** (S; all numerics COMPUTED, float, one seed per object).
   - BZ has NO real zero (0.85 ± 14.1347i), so the CI chain is UNDEFINED at step 1 on it (residue 1.229 vs 1 − β = 0.15,
     no prime depletion): a finding, not a lacunarity failure. Real-zero objects: BDR-deletion(α) at α = 0.75 (proved
     window, under QRH(1 − α/2)) and 0.90/0.95/0.99 (EXTRAPOLATED; new caveat: a second singularity at 3α − 2 from double
     hits for α ≥ 4/5, HEURISTIC law ℓ³/6 matched to 0.01–1.1 %), and **BZ-real(β)** (new: the DMV mechanism with a
     simple real zero, prime density (1 − 1/x)(1 − x^{β−1})/log x ≥ 0, zero set in Re s > 1/2 exactly {β}, PROVED by the
     WALL-2 reviewer's argument; (F) at θ = 1/2 CONJECTURED).
   - Chain: real zero ⇒ small residue ⇒ depleted primes ⇒ few integers goes through on both (to 3–4 digits); both FAIL at
     "lacunary ⇒ nearly constant in the strip", clause **FE**; the root-number step is UNDEFINED on BZ-real (no critical
     line), and the chain's prediction at S5 is refuted on BDR-deletion (its on-line zeros are exactly ζ's: PROVED a.s. in
     the window α ∈ (0.7192, 0.8) under QRH(1 − α/2); for α = 0.90/0.95/0.99 only the real-axis facts are PROVED); the
     q-vs-T window is UNDEFINED on both (no second conductor). The round lead's placement of the failure (FE, second
     conductor) is CONFIRMED; the genericity claim is corrected.
   - **Lemma S1 (PROVED; bb's S2 derived):** with N_P = Ax + E(x), |E| ≤ C_θ x^θ: ζ_P = A/(s−1) + g(s), so at a real zero
     β: A = (1 − β)g(β) ≤ (1 − β)C_θ/(β − θ), the Beurling analogue of BGTZ Lemma 2.8. Numerically the identity holds by
     construction (ζ_P vanishes at the planted β by its factorisation); the inequality was checked with room. **No range
     statement follows**: the exp(c/(1−β)) range is a ψ-side explicit-formula fact (exact for the continuous object) saving
     a factor (1−β) log x, never a power. **C_θ is free in the Beurling class**: the INFL object (same simple zero at 0.95
     plus a few tiny primes) has residue 12.1 and winding +1; it is not an instance of "small residue ⇒ lacunary" but shows
     a growth clause is needed; for ζ_K that growth constant is the character-sum bound (Pólya–Vinogradov's log² q; cf. the
     consequence-level band of BGTZ Lemma 2.8, q > 400,000), i.e. the conductor enters CI's chain at step 1.
   - **KT-S1 → KT60** is a restatement of KT53(b) as a pre-run declaration (bb S3), with four outcome types and the
     synthetic-object test: "L(1, χ) small ⇒ lacunary" is inadmissible as sole content (generic by Lemma S1; satisfied by
     BZ-real and BDR-deletion; INFL shows the growth clause). KT58 (FINAL) is its conjecture-side companion.
   - **Deuring–Heilbronn's Beurling analogue is NOT a theorem** (bb S4). Clauses of the classical proof: positivity of Λ_F
     (Layer 1, standard) or of a(n) = Σ_{d|n} χ₁(d) (BGTZ (4.2), (5.4), CITED-READ); the Hadamard zero-sum identity (FE + finite order + no
     other singularity + conductor; Layer 1, standard, written out in S §5.1, textbook locations FROM MEMORY); character
     sums / a sieve step mod q for the log(1/(1−β₁)) gain (BGTZ, CITED-READ). Zoo counterexamples (COMPUTED, structure
     PROVED): a double real zero at 0.9 (winding +2.0000); real zeros at 0.95 and 0.90; real 0.95 + pair 0.85 ± 2i; all
     with positive prime density and a single pole in Re s > 0, at θ = 1/2 ((F) at θ = 1/2 CONJECTURED for these
     objects, as for BZ-real; the analogue is untestable below that). Failing
     clause: the Hadamard identity.

3. **Finite-rank Theorem A: settled in degree 1 and at the arithmetic conductors of degree 2 (Γ_C-type, A-N1 scope); the
   open point is Hecke stability** (A). Starts from bb's recorded WALL-5 failure (FE theory bounds coefficient MASS, not SUPPORT).
   - The model ⟨2, 3⟩ is an ordinary Dirichlet series, so Q-N5 reads "can an element of S♯_d have finite-rank support".
     Finite rank forces σ_c = σ_a = σ_u = σ_b = c (PROVED); KP16 (7) leaves c ∈ [1/2 + 1/(2d), 1].
   - **Theorem A′₁ (degree 1, any conductor; PROVED given KP VII (1.1)–(1.2), CITED-READ):** the α-periodicity of the linear
     twist forces an arithmetic progression of difference q_F in the support; finite rank is impossible.
   - **Theorem A′₂ (degree 2, conductor 1; PROVED given KP 2022 Thm 1.1, CITED-READ and unverified, plus Lemma H and
     standard Hecke theory, CITED-ABS):** Lemma H (PROVED, elementary): in a finite-dimensional T_p-stable space of
     q-expansions a non-constant element has a nonzero coefficient at some multiple of p. Extended to Γ_C-type FEs at
     q_F ∈ {2, 3, 4} (the arithmetic Hecke groups; Hecke's converse theorem CITED-SECOND, covolumes FROM MEMORY) for ENTIRE
     F of any integer weight and for POLAR F with k = 1 only (Hecke's converse admits poles only at w = 0 and w = k; a polar
     F with Γ_C(s + (k−1)/2) has its pole at w = (k+1)/2; bb's A-N1); polar k ≥ 2 at these conductors is NOT covered.
   - **Exact open point:** write T_p := U_p + εp^{k−1}V_p, with U_pF = p^{s−1}Σ_{j mod p} F(s, j/p) the twist average and
     V_pF = p^{−s}F. For F ∈ S♯ with support avoiding p, U_pF = 0, so T_pF = εp^{k−1}p^{−s}F, which has conductor p²q_F
     (PROVED); stability of the FE-data class under the SUM T_p, for one prime outside the support, is what must be proved,
     and it kills finite rank by conductor invariance. It is a theorem exactly where a converse theorem supplies Hecke
     correspondences (modular forms, any level) and unknown otherwise. Table by (d, q_F): d = 1 IMPOSSIBLE; d = 2, q_F = 1
     IMPOSSIBLE (any Γ-factor); d = 2, q_F ∈ {2, 3, 4} IMPOSSIBLE for Γ_C-type, integer weight, F entire or polar with
     k = 1 (polar k ≥ 2 not covered); d = 2, q_F ≠ 1 with a non-Γ_C factor OPEN; d = 2, q_F = 4cos²(π/m) with m = 5 or
     m ≥ 7 OPEN (non-arithmetic; finite-dimensional solution spaces: dimension statements CITED-ABS via a web summary of
     Hecke 1936; discreteness CITED-SECOND via [HK]; "no Hecke operators on non-arithmetic groups" FROM MEMORY; the first
     test case); d = 2, q_F > 4 OPEN (Hecke 1936, CITED-SECOND); d ≥ 3 OPEN.
   - The C–N route is a MASS bound only (confirmed via Roy–Sahoo–Vatwani, Proc. Roy. Soc. Edinburgh Sect. A, published
     online 2024, pp. 1–41 = arXiv 2604.02803, read; the C–N statements CITED-SECOND via RSV; Ω-exponent (d−1)/(2d) in
     Selberg normalisation; Bochner is Ann. Math. 53 (1951) per RSV ref. [13]; one FROM-MEMORY coefficient in D2
     corrected); the missing step is stated as **Conjecture U** (support exponent κ_F ≥ 1/d_F). Lemma N (PROVED): no
     affine normaliser makes Kronecker returns a normal family across the strip; the torus route reproduces
     Phragmén–Lindelöf only.
   - The COMPUTED control proves nothing either way (bb A2): the theta-relation kernels are exponentially ill-conditioned
     (a theorem-level non-existence control reaches 1e−61 at 100+ digits with bounded coefficients); within its range it
     is consistent with non-existence. Zoo: every positive-degree object has infinite rank; the finite-rank ones are
     degree 0 or graft factors.
   - **KT-A1 → KT61** (A §7a): a mechanism asserting or using finite-rank support under a positive-degree Γ-FE must
     exhibit its support-side input: degree 1, linear-twist periodicity (Thm A′₁); degree 2 at q_F = 1, or at
     q_F ∈ {2, 3, 4} with a Γ_C-type factor (A-N1 scope), Hecke stability (Thm A′₂ / Lemma H); any other cell, a NAMED
     Hecke-type operator, a proof that the FE-data class is stable under it, and its conductor step, since the C–N / mass
     route cannot see the support; five-step protocol; calibration: finite-rank zoo objects are degree 0 or graft factors
     and must stop at Theorem A; ζ, every ζ_K and KP16's lifts F_k must pass. Kills no theorem.

4. **PP(γ₁) in the sieve: consistent with its predicted exponents and with the continued form; C1 untested, C2
   untouched** (T; COMPUTED, consistency only; PP's S3 stays CONDITIONAL on C1 and C2). Built exactly per B §5.3;
   selection and residue to 8·10⁹, sieve to 10⁹ (headline) and 4·10⁹; three PP seeds, two seeds each for the random-phase
   and non-ordinate (γ₀ = 17.0) controls, plus unselected; no prime doubly hit (m_p ∈ {0,1,2} in practice); A computed
   from the construction, not fitted. bb recomputed |1/(ρ₁ζ′(ρ₁))| = 0.08914 and |ζ(½ + 17i)| = 2.1427, and checked
   Res/|½ + 17i| = 0.0366 from T's residue.
   - N-error: dyadic rms slope 0.215–0.224 and dyadic sup slope 0.220–0.252 (rms/x^{1/4} flat, sup/x^{2/5} falling):
     consistent with θ_ms ≤ 1/4 and θ_pw ≤ 2/5; the sieve cannot separate 1/4 from 2/5 pointwise.
   - Möbius sum: slope 0.45–0.47 against the predicted 1/2 (ζ control 0.52; the explanation of the shortfall is
     HEURISTIC); the x^{iγ₁} projection of M x^{−1/2} is 0.0005–0.0010 for PP against 0.0895 for ζ (predicted absent, since
     ζ_{P_m}(ρ₁) ≠ 0), while the γ₂, γ₃ coefficients match 1/(ρ_j ζ′(ρ_j) F_m(ρ_j)) from the continued form to 0.3–3 %.
   - Selection discrepancy (the C1-relevant quantity, bb T2): |Δ(x, 0)| ≤ 0.87 (BV bound 1); for t ≠ 0, max |Δ| ≤ 12 with
     pooled slope 0.02–0.07, far below C1's x^{1/4} shape (HEURISTIC reason: one prime per unit F-interval). C1 is nowhere
     near binding in the data, and the sieve cannot test it as a theorem; the mean's slope 0.488 is the poles' x^{1/2},
     not the C1 quantity.
   - Controls: unselected recovers N = ⌊x⌋ exactly; random phase shows no coherent singularity; the non-ordinate control
     gives rms slopes 0.49–0.51 (sup 0.46–0.49) and its x^{17i} projection matches the continued-form residue to 0.2–0.4 %.
   - Continued-form pole check: F_m = ζ(s+½−iγ₁)ζ(s+½+iγ₁)e^R with mpmath ζ and only D truncated; COMPUTED digits (no
     truncation error bound); existence of D(ρ₁) and ζ_{P_m}(ρ₁) ≠ 0 PROVED a.s.; D_x(ρ₁) stabilises; ζ_{P_m}(ρ₁) = 0.236 / 0.268 / 0.253 ≠ 0 for the three seeds.
   - **Singularities and θ_ms (T §7 after revision 2, per bb's correction):** almost surely (the − selection has finitely
     many double hits), partial summation against the deterministic Broucke–Vindas bound (the partial sums are bounded by
     2 plus the a.s. finite number of double hits) makes D(s) and the k ≥ 2
     fluctuation sums holomorphic on Re s > 0 with no use of C1; ζ_{P_m} therefore has (s − s₀)^{−1/2} singularities at
     s₀ = ¼ ± iγ₁/2 (unconditional; the base factor ζ(s₀), the k = 2 cofactor ζ(1 ± 2iγ₁) and the k = 1 cofactors ζ(¾ ∓ iγ₁/2),
     ζ(¾ ± 3iγ₁/2) are nonzero); no other singularity on Re s ≥ 1/4 apart from the pole at s = 1, unconditionally, and none on Re s > 1/6 under QRH(5/6) (implied by
     QRH(0.6)). By the Landau/Mellin argument θ_ms ≥ 1/4 is PROVED (a.s.); θ_ms = 1/4 exactly is CONDITIONAL only on B's
     upper bound (C1 + (M2)). This replaces the earlier "PROVED k ≥ 2 / HEURISTIC k = 1" split, which bb withdrew. Carried
     into B as the §5.3 footnote.

## New kill tests (numbered by the Riemann researcher in closure order B, S, A)
- **KT59 = KT-B1** (B §3.6): divisor control from positivity needs an induction structure and an analytic linear layer
  (ACH3); six checkable conditions as above.
- **KT60 = KT-S1** (S §4): "Siegel first", a restatement of KT53(b) as a pre-run declaration with four outcome types and
  the synthetic-object test (BZ-real, BDR-deletion; INFL for the growth clause): "L(1, χ) small ⇒ lacunary" is
  inadmissible as sole content (generic by Lemma S1); calibration list = KT53(b)'s (R §4.3); KT58 (FINAL,
  position_twist.md §Q-C) is its conjecture-side companion and stays separate.
- **KT61 = KT-A1** (A §7a): finite-rank support test. A mechanism asserting or using finite-rank support under a
  positive-degree Γ-FE must exhibit its support-side input (degree 1: linear-twist periodicity, Thm A′₁; degree 2 at
  q_F = 1, or at q_F ∈ {2, 3, 4} with a Γ_C-type factor: Hecke stability, Thm A′₂ / Lemma H, A-N1 scope; any other cell: a
  NAMED Hecke-type operator, a proof that the FE-data class is stable under it, and its conductor step), since the C–N /
  mass route cannot see the support; five-step protocol; calibration: finite-rank zoo objects are degree 0 or graft
  factors and must stop at Theorem A; ζ, every ζ_K and KP16's lifts F_k must pass. Kills no theorem.

## The uncalibrated core after WALL-8
Unchanged in content from CORE.md v.5 (25099a1c). What B adds: the pole budget of D-arith gap (a) cannot be paid by a
Heilbronn-type mechanism (no Frobenius-type induction structure exists in the strict-ℙ class, Lemma B1, PROVED; other
structures HEURISTIC, Prop B4); poles of F_m are constructible at mean-square cost θ_ms = Re ρ/2 (PP: the poles
themselves a.s. unconditional; θ_ms ≥ 1/4 PROVED a.s., equality under C1 and (M2); pointwise θ < 1/2 CONDITIONAL on
C1–C2); and in the ℕ-support class the payment is ACH3
(classically Hecke's FE), which is KT58 / KT53(b) territory. The Dedekind direction is a property of a Galois datum plus
ACH3, not a Beurling theorem (CONDITIONAL on C1–C2, via S3). What A adds to CORE :52–53 ("finite rank r ≥ 2 OPEN"):
settled for integer frequencies in d = 1, and in d = 2 at q_F ∈ {1, 2, 3, 4} (any Γ-factor at q_F = 1; Γ_C-type,
integer weight, entire or polar k = 1, at q_F ≥ 2), OPEN otherwise; handed to the lead for a dated CORE version.

## What this does NOT establish
- No mechanism toward RH survived; no new mechanism was proposed. B sharpens the map (one new conditional calibration
  object, one corrected sentence in position_twist.md, one checkable kill test); it does not move the wall.
- PP(γ₁)'s refutation of the Dedekind direction needs C1 and C2; its poles are a.s. unconditional; it is not computed in
  B, and T's sieve is consistency evidence only.
- Foote–Murty's original theorem statement was not seen (CITED-SECOND via two consistent secondary proofs); the
  Murty–Murty book was not reached; Stark 1974 was not read in the original.
- Prop B4's "no other structure" (groupoids, Hopf algebras, supercharacters) is HEURISTIC; the group case is PROVED.
- A: Conjecture U is a conjecture; KP 2022 is CITED-READ and unverified here; the Hecke-group covolumes are FROM MEMORY.
- S: one seed per object; (F) at θ = 1/2 is CONJECTURED for BZ-real; BDR-deletion at α ≥ 4/5 is EXTRAPOLATED.
- T: consistency evidence only; it cannot test C1 or C2 as theorems.

## Hand-offs
- To the Riemann researcher: KT-B1, KT-S1, KT-A1 as numbered by the lead (KT59, KT60, KT61), for the index; A's CORE :52–53 addition for a dated
  CORE version. The position_twist.md §Q-C correction is DONE (dated note 2).
- Nothing merges, pushes or registers without the user's word.
