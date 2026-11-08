# MEMO: track cm (SQ-2). The CM endomorphism-graph pairing on E x E

2026-11-05. Theory plus exact integer arithmetic, PARI/GP 2.17.4 and python-flint 0.9.0 (Arb). AI work, unaudited.
conjecture1_proved = False; nothing here is progress on RH. RULES.md eac63f88, PLAN.md v2.1 (§3 IN FORCE) bind.
PREREG.md 7966359844 (unchanged), PREREG_AMEND.md 9c65ec375f (S3/S4/T3 items, written before computing),
PREREG_AMEND2.md (post-computation correction record; see §9), PREREG_AMEND3.md (cal's decisive test, written before running it;
§0a), PREREG_AMEND3b.md (the 3x3 split, §11). Revision 2: §0a added after the first report (memo c3402fe6). Revision 3: §11 added;
bb REVIEW_SQ2_CM 0e5c7192 M1–M4 applied in §5, §7, §8 and Theorem C (C3); pre-edit copy MEMO_pre_rev3_a23f7fae.md (= MEMO_pre_M.md,
the a23f7fae text, copied before the M edits). Provenance note: no separate copy of c3402fe6 (the text bb reviewed) was kept at the
time; it has been RECONSTRUCTED from a23f7fae by reversing the three rev-2 edits (removal of §0a, the header line, the §9 file
list) and verified by md5: MEMO_c3402fe6_reconstructed.md has md5 c3402fe685058d523cedcac65906bf00.
Revision 4: bb Delta (REVIEW_SQ2_CM 2e9d2e25) C1 (failed S5F run flagged, §11) and C2 (the split is not intrinsic, §0a);
pre-edit copy MEMO_pre_rev4_ddd07b1e.md.

Labels: PROVED (argument written here, unaudited); CITED-READ (read at source this session, location given); CITED-RECORD
(file:section in the internal tree); EXACT (integer/rational arithmetic, python-flint fmpz_mat); COMPUTED (floating, uncertified);
CERTIFIED (Arb balls); FROM MEMORY (never load-bearing).

## 0a. cal's decisive test (sq2/cal/MEMO.md §10; bb REVIEW_SQ2_CAL F1/F2), run as pre-registered in PREREG_AMEND3.md

Result in one line: EVERY entry of the 3x3 block {Γ_1, Γ_π, Γ_π²} is 0 (Theorem B), and this is now CERTIFIED through the Néron
local decomposition: the archimedean canonical part of each entry is exactly MINUS its finite part, the finite part being the
Euler data Σ_𝔮 ord_𝔮(δ) log N𝔮 = log N(δ) of the torsion annihilator δ involved. cal's prediction (entries 0) holds; bb's F1
(support not dilation-invariant, log 5 present at some entries) holds in the form below. On "(1, π): (1+i) only, no log 5"
(bb C2): the split below restricts Γ_α and Γ_β to the pieces of Ĥ_pol first (so the E x 0 piece of (1, π) is ⟨ê, D̂_𝔭⟩, which
carries log 5 at 𝔭), while cal's convention (§11) restricts to Γ_α ∩ Γ_β = E[α−β] first and then pairs with H̄ (no log 5 at
(1, π)). cal's H̄ contains the same E x 0 class, so these are two ORDERS OF INTERSECTION of the same entry: the triple
intersection is improper along the origin section, the finite/archimedean split is NOT intrinsic, and only the totals are.
Neither split "fails" the other; cal's prediction is stated in cal's order and holds there (§11).

Set-up (PREREG_AMEND3; PROVED reduction, memo §4): B(α, β) = Γ̂_α·Γ̂_β·Ĥ_pol splits into the three pieces of Ĥ_pol, each an
arithmetic-surface number on ℰ/O_K: E x 0 piece = (D̂_α·D̂_β), 0 x E piece = ê² = 0, Δ piece = (D̂_{α−1}·D̂_{β−1}), with D_δ =
[E[δ]]. Each is Σ over pairs of h(Q − P), h(R) := Σ_v n_v λ_v(R) (Néron, = 0 for torsion), so every piece is a multiple of
Σ_{R ∈ E[δ]∖0} h(R) =: A(δ) + Σ_𝔮 F_𝔮(δ) for one δ: E x 0 piece (1,π): δ = 𝔭 (same for π_F = −1+2i and π_T = 2+i); (π,π):
5·(δ = 𝔭); (1,π²), (π,π²), (π²,π²): 1, 5, 25 times (δ = 𝔭²). Δ piece (1,π) = (π,π): N(π−1)·(δ = π−1): π_T: 2·(δ = 1+i);
π_F: 8·(δ = (1+i)³); (1,π²), (π,π²), (π²,π²): N(π²−1), N(π−1), N(π²−1) times (δ = π²−1): π_T: δ = 2(1+2i) = (1+i)²𝔭̄;
π_F: δ = (1+i)^5. Normalisation and both Néron laws validated at ∞ (λ_∞((0,0)) = −(log 2)/2 to 80 digits; parallelogram and
duplication residuals 6e−96, 1e−95; out/cm_neron.txt).

| δ (set, #points) | A(δ) = 2Σλ_∞ (CERTIFIED, Arb ±1e−40) | F_𝔭 (EXACT) | F_𝔭̄ (EXACT) | F_{(1+i)} | total |
|---|---|---|---|---|---|
| 𝔭 = (−1+2i) (S1, 4) | −log 5 | log 5 (ord_𝔭 ψ_𝔭(0) = −1) | 0 | 0 (K(E[𝔭]) has GOOD reduction above 2: e = 8, Kodaira I_0, computed) | ±5e−78 CERTIFIED |
| 1+i (S2, 1) | −log 2 | 0 | 0 | log 2 ((1/12)·12, I_2^*, computed) | ±1e−78 CERTIFIED |
| (1+i)³ (S3, 7) | −3 log 2 | 0 | 0 | 3 log 2 (per point: 1/4 ×4 order-4, 1 for (0,0), 1/2 for (±1,0); computed with the laws) | ±8e−78 CERTIFIED |
| 𝔭² (S4, 24) | −2 log 5 | 2 log 5 (ord = −2) | 0 | 0 (inferred) | 0 by Néron |
| 2(1+2i) = (1+i)²𝔭̄ (S5T, 19) | −log 20 | 0 | log 5 | 2 log 2 (inferred) | 0 by Néron |
| (1+i)^5 (S5F, 31) | −5 log 2 | 0 | 0 | 5 log 2 (inferred) | 0 by Néron |

Reading. (i) Distribution relation, CERTIFIED on all six δ: A(E[δ]∖0) = −log N(δ) = −2 log|δ|_∞, and (where computed
independently, S1–S3) the finite part at 𝔮 is ord_𝔮(δ) log N𝔮 = −log|δ|_𝔮; the entry vanishes BY THE PRODUCT FORMULA for δ.
The "inferred" 2-adic values are then the exact integers ord_{(1+i)}(δ) (0, 2, 5), consistent. (ii) log 5: the E x 0 piece of
(1, π) carries F_𝔭 = log 5 for BOTH generators (it depends on the ideal 𝔭 only: E[π_F] = E[π_T]); so a (1, π) entry built with a
polarisation containing E x 0 has a log 5 finite term, cancelled archimedean-ly. The Δ piece of (1, π) is supported on (1+i)
only for both generators (δ = 1+i, resp. (1+i)³): cal's prediction holds exactly there. (1, π²) Δ piece: log 5 at 𝔭̄ for
π_T (δ = 2(1+2i), bb's "𝔭̄ | 2+4i") and NONE for π_F (δ = (1+i)^5): bb's F1 numbers were for 2+i; for the Frobenius lift the
(1, π²) Δ-piece has no log 5 and the (π, π²) Δ-piece (= 8·δ = (1+i)^5) none either, while the E x 0 pieces of (π, π²) and
(π², π²) carry 10 log 5 and 50 log 5. (iii) Support (bb F1, confirmed as): per piece, Supp(α) ∪ Supp(β) (E x 0 piece),
Supp(α−1) ∪ Supp(β−1) (Δ piece), always ∪ {(1+i)}, in the Frobenius direction only (E[𝔭] is connected mod 𝔭, étale mod 𝔭̄);
not a function of α/β. (iv) A structural remark for the record (PROVED from (i) by Möbius inversion over divisors of δ):
the finite part of ⟨ê, D̂^prim_δ⟩ for the PRIMITIVE δ-torsion divisor (exact annihilator (δ)) is Λ_K((δ)) (log N𝔮 if (δ) = 𝔮^k,
0 otherwise) and its archimedean canonical part is −Λ_K((δ)): the von Mangoldt comb of ζ_K is literally the finite part of
the canonical pairing of the origin with primitive torsion divisors — this is where "C_1·C_n = Λ(n)" (KT81 item 4) sits in
the CM geometry (and what track lam's resultant |Res(Ψ_m, Ψ_n)| = p^{φ_K} computes) — and the forced archimedean part is
exactly its negative, so the total pairing is 0 and carries no sign. The verdict of §0 is unchanged.
Files: scripts/cm_neron.gp (PARI, ~10 min), scripts/cm_neron_arb.py (Arb), out/cm_neron.txt, out/cm_neron_arb.txt.

## 0. Verdict (one paragraph)

The pairing is built exactly as specified: D_α = Γ_α (graph of α ∈ O_K) on A = E x E with E CM by O_K, the arithmetic
intersection on the abelian scheme 𝒜 = ℰ x ℰ over O_{K'} (K' = K(E[12]), good reduction everywhere) with Zhang-canonical
= Moret-Bailly-cubical metrics (forced, K1), against the canonical polarisation Ĥ. Three theorems decide it.
Theorem A (PROVED, EXACT to 186 labels): Γ_α · Γ_β = N(α − β); the dilation law holds (the normalised Gram is the function
k(α/β) = |r| + |r|^{-1} − 2 cos arg r of r = α/β alone); the primitive part c(α) = Γ_α − (E x 0) − N(α)(0 x E) ⊥ ℍ has
c(α)·c(β) = −Tr(α β̄), negative definite of rank 2; signatures (1,3,·) and (0,2,·) on every window, for Z[i], Z[w], Z[√−5].
Theorem B (PROVED from YZ Example 1.4(3), CITED-READ): with canonical metrics the arithmetic Gram is N(α−β)·λ(Ĥ) for EVERY
auxiliary Ĥ, with λ(Ĥ_pol) = 0: no finite-prime term and no archimedean term survives in the (α, β)-dependence; the Faltings
height (Chowla–Selberg, CERTIFIED: h_F(E_i) = −(1/2) log(Γ(1/4)^4/(4π)) = −1.310533, h_F(E_w) = −1.321117) enters only as the
scalar λ(ω̂) = 2[K':Q] h_F(E), and ω̂ is not an admissible polarisation (trivial on the generic fibre). Theorem C (PROVED):
R_K does not arise, neither as a limit nor as a transform: the Mellin transform of a Gram row is w(ζ_K(s−1) + N(β) ζ_K(s)), i.e.
ζ_K enters only as the Epstein zeta function of the label lattice (the definition of the labels, KT1), through the two pole
classes; the kernel k(r) is the sum of the four characters |r|^{±1}, (r/|r|)^{±1} of the dilation group K^x (the poles and the
infinity type of the Grössencharacter ψ_E), and on the graph tower E^k the kernel k(r)^k is |r|^{−k} times a polynomial in r, r̄:
no character |r|^{it}, t ≠ 0 (a zero of ζ_K or of any L(s, ψ)) occurs at any level (per level only, bb M3: the tower is closed
by rank ≤ 4 + Lemma W on E x E and by ltower's k-uniform floor on E^k, §5). Theorem M's pole identity holds literally; its
first identity (−⟨D_g, D_g⟩ = R_K(g ∗ g̃)) fails (rank 2 against infinite rank). Window comparison, PRIMITIVE-ONLY and not an
admissible floor (bb M2): no scalar c has c·k_prim(1, β) = −Λ_K((β))/√N(β) on {2, 3+i}; Arb bound 0.16872 on N(β) ≤ 10; the
admissible floor is ltower's single-norm Part A, and the same-norm reason is that k_prim separates the conjugate primes (1+2i),
(2+i) which the comb does not (§5).
Sign: the geometric Hodge index on A_K gives (+) on E x 0 + 0 x E and (−) on ℍ^⊥ = the primitive part (the "right" sign, of
rank 2); the arithmetic Hodge index theorem (YZ Thm 1.3, hypotheses checked §6) gives 0 ≤ 0 on the classes. The construction
is the same on ℚ(√−5) (S4): its only working part, the Mellin transform of the degrees, reproduces EP5 (RH-false) exactly as it
reproduces ζ_K, so that transform is not a mechanism (closure rule (i) not met); the named failing step is KT81 item 4 on every
target. VERDICT against KT81 + S1–S4, T3: NO at item 4 (the relation to R_K is a theorem: it is absent); S1 not met; S2 met
vacuously; S3: what is special to the trivial character is the hyperbolic plane ℍ (the two pole classes), and that is ALL the
construction sees of ζ_K. PREREG P1–P7 and A1–A4 all confirmed (P4's derivation corrected, closed form unchanged: AMEND2 C1).

## 1. Sources

- Yuan–Zhang, arXiv 1304.3538 (CITED-READ, pages 3–6, 10–24, 41 via the alphaXiv reader): Thm 1.1 p. 3 (Faltings–Hriljac–
  Moriwaki: regular arithmetic variety, L̄ ample Hermitian, M_K · L_K^{n−1} = 0 ⇒ M̄²·L̄^{n−1} ≤ 0; equality iff M̄ = π^*M̄_0 when
  the metric of L̄ is strictly positive); Def 1.2 p. 3 (nef = uniform limit of nef model metrics; integrable = difference of
  nef; ample needs (L̄|_Y)^{dim Y+1} > 0 for EVERY closed Y, including Y = X); Thm 1.3 p. 4 (M integrable, L_1..L_{n−1} nef and
  big, M·L_1⋯L_{n−1} = 0 on X ⇒ M̄²·L̄_1⋯L̄_{n−1} ≤ 0; equality iff rM̄ = π^*M̄_0 when the L̄_i are ample and M̄ is L̄_i-bounded);
  the signature remark p. 4 (V = π^*P̂ic(K)_Q is a maximal isotropic subspace, V^⊥/V negative definite); Example 1.4(3) p. 5
  ("take X an abelian variety of dimension n, f = [2], N_1, N_2 symmetric ample with f^*N_i = 4N_i, N̄_i the f-invariant
  adelic line bundles: then N̄_1^j · N̄_2^{n+1−j} = 0 for any j by f^*N̄_i = 4N̄_i", and "N̄_1 + N̄_2 is not ample"); Def 2.1
  p. 10 (Hermitian nef/ample/vertical); the fibre identity p. 21, "M̄²·L̄_1⋯L̄_{n−2}·X_℘ = M²·L_1⋯L_{n−2} log N℘", i.e. the
  auxiliary class [X_℘] gives the geometric intersection times log N℘; §2.3 p. 18–19 (curves: M̄_0² = −2ĥ(M), the Néron–Tate
  height, after making M̄_0 orthogonal to the vertical classes); Thm A.1 p. 41 (geometric Hodge index, with [Ha, IV.1.9]).
- Record (CITED-RECORD): dq1/Z5/memo.md §4.1 Theorem M (M1: hyperbolic plane ℍ = span(e_1, e_2), e_1·e_2 = 1, the two
  identities −⟨D_g, D_g⟩ = R(g∗g̃) and 2(D_g·e_1)(D_g·e_2) = Q_pole(g∗g̃); M3); sq1/PLAN.md §3 KT-SQ1 v2.1 (item 4: subtraction
  of the two pole classes allowed); sq1/growth/MEMO.md (Lemma W, Theorem T′); sq1/tower/MEMO.md §1.3, §4 (the P4-style window
  comparison against the comb, the GZ-weighted CM Gram); next1104/he/MEMO.md §3 (Theorem T's mechanism); sq2/PLAN.md §1, §3.
- FROM MEMORY (flagged where used, never load-bearing): Moret-Bailly, Pinceaux de variétés abéliennes (Astérisque 129), cubical
  metrics and the isometry [n]^*(L, ‖·‖_cub) ≅ (L^{n²}, ‖·‖_cub) for symmetric rigidified L; Zhang, Small points and adelic
  metrics (1995), canonical metrics and ĥ_L(A) = 0; Serre–Tate (good reduction over K(E[m]) at 𝔭 ∤ m, m ≥ 3); Chowla–Selberg;
  Kolyvagin (analytic rank 0 ⇒ rank 0). The one FROM-MEMORY input that Theorem B uses, the [2]^*-isometry, is replaced by
  YZ Example 1.4(3) (CITED-READ), which states the conclusion directly for the f-invariant adelic bundles.

## 2. Setup (fixed once; PREREG A1)

Curves. E_i: y² = x³ − x over K = ℚ(i), End = ℤ[i], j = 1728, Δ = 64, conductor 32 over ℚ, bad only above 2; over ℚ(i) at
(1+i): conductor exponent 6, Kodaira I_2^*, Tamagawa 4 (PARI elllocalred; out/cm_data.txt). E_w: y² = x³ + 1 over ℚ(w),
End = ℤ[w], j = 0, Δ = −432, conductor 36; at (2): type IV, c = 3; at (√−3): type I_0^*, c = 4. Torsion: E_i(ℚ(i)) has 8
points, E_w(ℚ(w)) 12; ranks 0 (PREREG_AMEND2 C2). Everything below is identical for the two curves and for ℤ[√−5] (§7), so
the text is written for E = E_i and spelt out for the others only where a number differs.

Model. K' := K(E[12]); by Serre–Tate (FROM MEMORY) E has good reduction everywhere over K', so the Néron model ℰ/O_{K'} is
an abelian scheme and 𝒜 := ℰ x_{O_{K'}} ℰ is a smooth proper O_{K'}-scheme, hence a regular proper arithmetic 3-fold
(a GENUINE arithmetic variety in S2's sense). Intersection numbers over K are the K'-numbers divided by [K':K] (adelic
base-change invariance, Zhang 1995, FROM MEMORY; it only rescales λ below). The bad fibres over O_K are thereby absorbed: a
Hriljac-type vertical correction on a regular model over O_K computes the same numbers (remark, not used).

Classes. For α ∈ O_K, Γ_α = {(x, αx)} ⊂ A = E x E, a smooth curve ≅ E; its closure in 𝒜 is the graph of α on ℰ, an abelian
subscheme ≅ ℰ, a horizontal prime divisor. Γ_0 = E x 0, and 0 x E = Γ'_0 (graph of 0 in the other direction). Each O(Γ_α),
O(E x 0), O(0 x E) is SYMMETRIC: [−1]^*Γ_α = {(−x, −αx)} = Γ_α. ℍ := span(E x 0, 0 x E) with (E x 0)·(0 x E) = 1,
(E x 0)² = (0 x E)² = 0: a hyperbolic plane, literally Theorem M's ℍ with e_1 = E x 0, e_2 = 0 x E. The ℍ^⊥-projection
c(α) := Γ_α − (E x 0) − N(α)(0 x E) is the "Γ_α minus suitable fibres" of the brief (fibres of the two projections = the
two pole classes; KT81 item 4 allows exactly this subtraction).

Metrics (forced). On each symmetric L, the Zhang canonical adelic metric: the unique metric, given a rigidification
e^*L ≅ O_{K'}, with [2]^*(L, ‖·‖) ≅ (L^{⊗4}, ‖·‖) isometrically; on the abelian scheme 𝒜 it is the model metric at the finite
places and the Moret-Bailly cubical metric at infinity, whose Green function for Γ_α is the Néron function λ_{Γ_α} (FROM
MEMORY as an identification; nothing below uses the archimedean formula itself). This is the "f-invariant adelic line bundle"
of YZ Example 1.4(3) with f = [2]. Rigidification: PREREG A1 fixes e^*L̂ ≅ (O_{K'}, |·|). The alternative geometric
rigidification through the normal bundle N_{Γ_α} ≅ Γ_α^* pr_2^* T_ℰ = π^*(e^*Ω_ℰ)^{−1} (the dual Hodge bundle) differs by
the pullback of a metrised line bundle on Spec O_{K'} whose degree is −[K':Q] h_F(E) + universal constant (Moret-Bailly's key
formula, FROM MEMORY); §4.3 shows that every such change keeps the Gram inside the class covered by Theorem C.

Pairing. ⟨D, D'⟩_Ĥ := D̂ · D̂' · Ĥ (Gillet–Soulé on 𝒜 = adelic intersection on A over K'; three line bundles on a 3-fold).
Auxiliary class: Ĥ_pol := canonical-metrised O(E x 0 + 0 x E + Δ), Δ = Γ_1 (symmetric, ample on A_K: it is the pull-back
of a principal polarisation structure; H² = 6), nef and big on the generic fibre (YZ Def 1.2: canonical metrics on an ample
symmetric bundle are nef, as limits of nef model metrics via [2]^{−n}; this is the standing property of the f-invariant
bundles in YZ Ex 1.4(3)); NOT ample in YZ's sense since Ĥ_pol³ = 0 (YZ p. 6: "N̄_1 + N̄_2 is not ample"). The relative
dualising sheaf ω̂ (Faltings metric) is π^*(det e^*Ω̂_𝒜) = π^*(e^*Ω̂_ℰ)^{⊗2}, trivial on A_K, hence not big: it fails the
hypothesis of YZ Thm 1.3 and is reported only as data (§4.2).

## 3. Theorem A: the geometric Gram, dilation law, primitive part, signatures

**Theorem A (PROVED).** For α, β ∈ O_K, on A_K = E x E:
  (A1) Γ_α · Γ_β = N(α − β);   Γ_α · (E x 0) = N(α);   Γ_α · (0 x E) = 1;   (E x 0)·(0 x E) = 1, (E x 0)² = (0 x E)² = 0.
  (A2) c(α)·c(β) = −Tr(α β̄) = −(α β̄ + ᾱ β), and c(α) ⊥ ℍ; α ↦ c(α) is additive into NS(A)_Q.
  (A3) (dilation law) N(α−β)/√(N(α) N(β)) = k(α/β), k(r) := |r−1|²/|r| = |r| + |r|^{−1} − 2 cos(arg r); and
       c(α)·c(β)/√(N(α)N(β)) = −2 cos(arg(α/β)). Both depend on the pair only through α/β ∈ K^x.
  (A4) On NS(A) ⊗ ℝ = ℍ ⊕ ℍ^⊥, the form has signature (1, 1) on ℍ and is negative definite of rank 2 on ℍ^⊥ = c(O_K ⊗ ℝ):
       total signature (1, 3) (Hodge index, Hartshorne V.1.9 via YZ Thm A.1, CITED-READ; verified EXACT below).
Proof. Γ_α ∩ Γ_β = {(x, αx) : αx = βx} = ker(α − β) x {·}, transversal (char 0, the kernel is étale), so Γ_α·Γ_β = #ker(α−β)
= deg(α − β) = N(α − β) (for CM by O_K the degree of an endomorphism is its norm: deg α = [O_K : αO_K] = N(α)); for
α = β, Γ_α² = 0 (a graph on a product of curves has trivial normal bundle, or N(0) = 0). Γ_α·(E x 0) = #ker α = N(α);
Γ_α·(0 x E) = #{(0, 0)} = 1. (A2): c(α)·(E x 0) = N(α) − N(α) = 0, c(α)·(0 x E) = 1 − 1 = 0; c(α)² = Γ_α² − 2N(α) − 2N(α)
+ 2N(α) = −2N(α); polarising q(α) = N(α) gives c(α)·c(β) = −Tr(αβ̄) once c is additive, which is the standard homomorphism
End(E) → NS(E x E), α ↦ Γ_α − E x 0 − deg(α)·0 x E (the one used to prove positivity of the Rosati form). (A3): N(α−β) =
N(β) N(α/β − 1). (A4): ℍ has (E x 0)·(0 x E) = 1 and both squares 0; ℍ^⊥ carries −Tr(αβ̄), the negative of the trace form
of O_K ⊗ ℝ ≅ ℂ, negative definite of rank 2. □

**EXACT verification (scripts/cm_gram.py; out/cm_gram.txt, out/cm_gram_signatures.json).** Gram matrices [N(α−β)] and
[−Tr(αβ̄)] on all labels 0 < N(α) ≤ N_max, signature from the exact characteristic polynomial (fmpz_mat.charpoly, Descartes
on a real-rooted polynomial is exact), rank exact:

| order | N_max (labels) | rank [N(α−β)] | signature | rank [−Tr] | signature | dilation (A3) exact |
|---|---|---|---|---|---|---|
| Z[i]  | 2 (8), 5 (20), 10 (36), 25 (80), 50 (160) | 4 | (1, 3, n−4) | 2 | (0, 2, n−2) | True (all) |
| Z[w]  | 3 (12), 7 (30), 13 (54), 25 (90), 49 (186) | 4 | (1, 3, n−4) | 2 | (0, 2, n−2) | True |
| Z[√−5] | 5 (6), 9 (16), 21 (32), 45 (62) | 4 | (1, 3, n−4) | 2 | (0, 2, n−2) | True |

(PREREG P1 confirmed on all 14 windows; the dilation test checks N(uα−uβ)² N(α)N(β) = N(α−β)² N(uα)N(uβ) for all label pairs
among the first 20 and all u with N(u) ≤ 5; AMEND2 C3.) The "signature table on small sets of α" of the brief is this table:
the (+) direction is E x 0 + 0 x E (ample), the (−) directions are E x 0 − 0 x E and the two of ℍ^⊥; the primitive part is
negative definite of rank 2 on every set.

Reading of (A1): Γ_α·Γ_β = L(α/β)·N(β) with L(γ) = 1 − Tr γ + N γ the Lefschetz number of γ on E: the Gram is the Lefschetz
fixed-point formula of End(E), with the H^0 term (1) and the H^2 term (N) carried by ℍ and the H^1 term (Tr) by ℍ^⊥. For a
Frobenius lift α = π_𝔭 (𝔭 = (π) split), Γ_π·Γ_1 = N(π−1) = #E(F_𝔭) = 1 − a_𝔭 + N𝔭 and Γ_{π^k}·(E x 0) = N𝔭^k.

## 4. Theorem B: the arithmetic Gram with canonical metrics

**Theorem B (PROVED; the key input is CITED-READ).** Let L̂_1, L̂_2, L̂_3 be canonical-metrised (f-invariant, f = [2])
adelic line bundles on A = E x E over K' with L_i symmetric. Then L̂_1 · L̂_2 · L̂_3 = 0. Consequently, for every integrable
adelic line bundle Ĥ on A,
  (B1)  ⟨D̂_α, D̂_β⟩_Ĥ := D̂_α · D̂_β · Ĥ = N(α − β) · λ(Ĥ),   ⟨ĉ(α), ĉ(β)⟩_Ĥ = −Tr(α β̄) · λ(Ĥ),
with λ(Ĥ) ∈ ℝ depending on Ĥ alone; and λ(Ĥ_pol) = 0, λ(π^*N̂) = d̂eg N̂, λ([𝒜_℘]) = log N℘, λ(Ô(f)) = Σ_v ∫ f_v dμ_v
(μ_v the canonical probability measure at v), λ(ω̂) = 2 [K':Q] h_F(E).
Proof. Vanishing: YZ Example 1.4(3) (CITED-READ, p. 5) states N̄_1^j · N̄_2^{n+1−j} = 0 for f-invariant symmetric N̄_i on an
abelian variety of dimension n, "by f^*N̄_i = 4N̄_i"; the argument is the projection formula ([2]^*L̂_1·[2]^*L̂_2·[2]^*L̂_3 =
deg[2] · L̂_1·L̂_2·L̂_3 = 16 L̂_1·L̂_2·L̂_3) against the isometry [2]^*L̂_i = 4 L̂_i (giving 64 L̂_1·L̂_2·L̂_3), hence 48 x = 0;
multilinearity (f-invariant bundles form a group under ⊗, and the vanishing of all cubes polarises) gives mixed products.
For (B1): write Ĥ = Ĥ_sym + Ĥ_anti + π^*N̂ + Ô(f) (every adelic line bundle on an abelian variety is, up to a base pull-back
and a vertical class Ô(f) with f a continuous function on the adelic space, a canonical-metrised bundle; L = L_sym ⊗ L_anti
with L_anti ∈ Pic^0 after rigidification). Term by term: D̂_α·D̂_β·Ĥ_sym = 0 (three symmetric canonical); D̂_α·D̂_β·Ĥ_anti = 0
(the same scaling with [2]^*Ĥ_anti = 2 Ĥ_anti: 4·4·2 = 32 ≠ 16); D̂_α·D̂_β·π^*N̂ = (D_α·D_β)_{K'} d̂eg N̂ (projection formula
to the base); D̂_α·D̂_β·Ô(f) = Σ_v ∫ f_v c_1(D̂_α) c_1(D̂_β), and at every place the measure c_1(D̂_α)c_1(D̂_β) of two
canonical metrics is (D_α·D_β)·μ_v: at an archimedean place the Chern forms of canonical metrics are translation-invariant
(1,1)-forms on the complex 2-torus, their product is an invariant (2,2)-form, hence a constant multiple of Haar measure, the
constant being ∫ c_1 ∧ c_1 = D_α·D_β; at a finite place of good reduction the model metric gives (D_α·D_β·[fibre])·δ_{Shilov}
= (D_α·D_β) δ (irreducible special fibre). Summing: D̂_α·D̂_β·Ĥ = N(α−β)·(d̂eg N̂ + Σ_v ∫ f_v dμ_v) =: N(α−β) λ(Ĥ). The listed
values: Ĥ_pol is symmetric canonical (λ = 0); [𝒜_℘] is the fibre class, YZ p. 21 (CITED-READ) gives the geometric number
times log N℘; ω̂ = π^*(e^*Ω̂_ℰ)^{⊗2} with d̂eg(e^*Ω̂_ℰ) = [K':Q] h_F(E) by the definition of the Faltings height. □

**Corollary B′ (what the finite and archimedean parts do).** With the forced metrics, the local contributions at the bad
primes of E/K (Hriljac-type vertical corrections on a regular model over O_K, or the non-archimedean canonical metrics at
those places) and the archimedean Néron-function integrals do appear place by place, but their sum over all places is a
K^x-equivariant global quantity: for the (α, β)-dependence they cancel to N(α−β) λ(Ĥ). No log N𝔭 term depends on (α, β)
beyond the universal factor N(α − β) (PREREG P2 confirmed: no falsifier produced). In particular the "Euler data" of KT81
item 4 (C_1·C_n = Λ(n)) does not occur: the finite part of ⟨Γ_α, Γ_β⟩ against a fibre class is N(α−β) log N𝔭, the degree of
the flat finite group scheme ker(α−β)_{F_𝔭}, the SAME at every prime.

### 4.1 Hodge-index check on the arithmetic 3-fold (S2, hypotheses at source)

YZ Thm 1.3 with n = 2, X = A_{K'} (normal, geometrically connected, projective), L_1 = Ĥ_pol (nef; big since H is ample),
M_α := ĉ(α) + (Tr α / 6) Ĥ_pol (integrable: a Q-combination of canonical-metrised nef bundles). Geometric condition:
M_α·H = c(α)·Δ + (Tr α/6)·H² = −Tr α + Tr α = 0 ✓ (c(α)·(E x 0) = c(α)·(0 x E) = 0, c(α)·Δ = c(α)·c(1) = −Tr α, H² = 6).
Conclusion of the theorem: M̂_α² · Ĥ_pol ≤ 0. Computed value (Theorem B): 0, since all three bundles are symmetric
canonical. Equality clause: not applicable, Ĥ_pol is not ample (Ĥ_pol³ = 0; YZ Def 1.2(3) and p. 6) — consistent, since
M_α is not a base pull-back. For the Hermitian version (YZ Thm 1.1 on the regular 𝒜) one needs an AMPLE Hermitian L̄, e.g.
Ĥ_ε := Ĥ_pol + ε π^*N̂, d̂eg N̂ > 0 (ample by YZ Lemma 2.3): then M̂_α² · Ĥ_ε = ε d̂eg N̂ · (M_α²)_{K'} = ε d̂eg N̂ ·
(−2N(α) − (Tr α)²/6) < 0 for α ≠ 0 ✓: the strict negativity is the GEOMETRIC Hodge index of the fibre, imported through the
base-pull-back part of the polarisation; the canonical part contributes 0.

### 4.2 The archimedean data: Faltings heights by Chowla–Selberg (CERTIFIED; data, enters only λ(ω̂))

Faltings' normalisation ‖ω‖² = (i/2) ∫ ω ∧ ω̄, ω the Néron differential dx/(2y) of the stable model; h_F = −(1/2) log(A·|Δ|^{1/6})
with A the period area of dx/(2y) of the given model (AMEND2 C1):
- E_i: period lattice of dx/(2y) is ϖ Z[i], ϖ = Γ(1/4)²/(2√(2π)) = 2.6220575542921198... (lemniscate constant, PROVED from
  ∫_1^∞ dx/√(x³−x) = (1/2)B(1/4,1/2) and PARI's E.omega = [ϖ, −iϖ], 38-digit agreement), A = ϖ² = Γ(1/4)^4/(8π),
  h_F(E_i) = −(1/2) log(Γ(1/4)^4/(4π)) = −1.3105329259115095182522750833047286679 (CERTIFIED, ±4e−40).
- E_w: hexagonal lattice, A = 5.1081157178325565... identified as √3 Γ(1/3)^6/(2^{11/3} π²) (COMPUTED: 38-digit agreement;
  (A/(Γ(1/3)^6/π²))^6 = 27/2^22 exactly to 38 digits), h_F(E_w) = −(1/2) log(3 Γ(1/3)^6/(8π²)) =
  −1.3211174284280379149898691958548234638 (CERTIFIED). Check: h_F(E_w) < h_F(E_i) (CERTIFIED), as the minimum at j = 0 requires.
- λ(ω̂)/[K':Q] = 2 h_F(E_i) = −2.6210658518 (CERTIFIED < 0); it stays negative under the +(1/2) log π and +(1/2) log 2π
  conventions (CERTIFIED). So with Ĥ = ω̂ the primitive Gram −Tr(αβ̄)·λ(ω̂) would be POSITIVE definite: the "wrong" sign, from a
  normalisation constant of the Faltings metric. This is why ω̂ cannot be the sign source (K1), independently of its failing
  YZ's bigness hypothesis.

### 4.3 Robustness under the rigidification (the only freedom in "canonical")

If each D̂_α is replaced by D̂_α + π^*M̂_α (M̂_α a metrised line bundle on Spec O_{K'}, m_α := d̂eg M̂_α; this covers the
normal-bundle rigidification, where m_α = −[K':Q] h_F(E) + const for all α), then
  ⟨D̂_α, D̂_β⟩_Ĥ = N(α−β) λ(Ĥ) + m_α d_β + m_β d_α,   d_β := (D_β·H)_{K'} = N(β) + 1 + N(β−1).
Every term is a polynomial in α, ᾱ, β, β̄ (PROVED, from Theorem B and the projection formula). Theorem C below applies to
this whole class, so no choice inside the geometric class changes the verdict; it changes only ranks (≤ 4 + 2) and scalars.

## 5. Theorem C: relation to ζ_K's explicit formula — R_K does not arise

Notation. For a finitely supported g: O_K∖0 → ℂ put D_g := Σ_α g(α) Γ_α/|α| (the √N normalisation of KT81's label scaling),
G(s) := Σ_α g(α)|α|^s, G_± := Σ_α g(α)(α/|α|)^{±1}. The Weil form of ζ_K on this label set, in the convention of the record
(KT81 item 4, C_1·C_n = Λ(n); tower §4 P4), is the Toeplitz form with finite-part comb W_K(α, β) := Λ_K(𝔞)/√N𝔞 where
𝔞 = (α)(β)^{−1} or (β)(α)^{−1} when one divides the other, 0 otherwise, plus the archimedean Γ_ℂ-kernel, plus the pole terms.

**Theorem C (PROVED).**
  (C1) (transform) For every β ≠ 0,  Σ_{α ∈ O_K∖0} (Γ_α · Γ_β) N(α)^{−s} = w (ζ_K(s−1) + N(β) ζ_K(s)),  Re s > 2,
       w = #O_K^x. The same with ζ_K replaced by the Epstein zeta function Z_O(s) = Σ' N(α)^{−s} of the order O for any order O
       (for O_K of class number 1, Z_O = w ζ_K; for Z[√−5], Z_O = Σ_n r_Q(n) n^{−s} with a(1) = 2 = the record's EP5 in the
       record's normalisation; bb M4b).
  (C2) (spectrum) Q(g) := ⟨D_g, D_g⟩_geom = 2 Re( G(1) · conj G(−1) ) − |G_+|² − |G_−|²; the ℍ part is 2 Re(G(1) conj G(−1))
       and the primitive part is Q_prim(g) = −|G_+|² − |G_−|² ≤ 0, of rank 2. Equivalently the kernel is
       k(r) = |r|^{1} + |r|^{−1} − (r/|r|)^{1} − (r/|r|)^{−1}, the sum of four characters of K^x.
  (C3) (graph tower) On A_k = E^k with the diagonal O_K-action, Γ_α·Γ_β = N(α−β)^k and the normalised kernel k(r)^k =
       |r|^{−k}(r−1)^k(r̄−1)^k is |r|^{−k} times a polynomial in r, r̄ (bb's C3 nit: not a Laurent polynomial in r, r̄), i.e. a
       finite sum of characters |r|^a (r/|r|)^m with a = i + j − k, m = i − j, |a| + |m| ≤ k; on ℚ_{>0} it is a Laurent
       polynomial in x = |r|, which is what (C4) uses.
  (C4) (no zero ever occurs) No finite linear combination of characters r ↦ r^a r̄^b (a, b ∈ ℤ) of K^x contains, on
       K^x ∩ ℝ_{>0} = ℚ_{>0}, a component |r|^{it} with t ∈ ℝ∖{0}; hence no Gram of §3–§4 (nor of the graph tower, nor of the
       rigidification class of §4.3) has a spectral component at a zero ρ = 1/2 + iγ of ζ_K (character |r|^{−2iγ} after the √N
       normalisation), nor at a zero of any L(s, ψ).
  (C5) (Theorem M) M1's pole identity holds literally: with e_1 = E x 0, e_2 = 0 x E, 2(D_g·e_1)(D_g·e_2) = 2 G(1) G(−1)
       for real g, the pole part of the explicit formula of ζ_K (characters |r|^{±1} = N(α)^{∓s} at s = 0, 1). M1's first
       identity −⟨D_g, D_g⟩ = R_K(g ∗ g̃) FAILS: the left side is |G_+|² + |G_−|² − 2G(1)G(−1), of rank ≤ 4 on every window,
       while R_K has infinite rank on every window (Lemma W, growth/MEMO.md §6.4, CITED-RECORD).
Proof. (C1): N(α−β) = N(α) + N(β) − Tr(αβ̄); Σ_α Tr(αβ̄) N(α)^{−s} = 0 because α ↦ −α preserves N and negates Tr. (C2): expand
N(α−β)/(|α||β|) = |α|/|β| + |β|/|α| − (α/|α|)(β̄/|β|) − (ᾱ/|α|)(β/|β|) and sum. (C3): ker((α−β) on E^k) = ker(α−β)^k. (C4):
restricted to r = x ∈ ℚ_{>0}, r^a r̄^b = x^{a+b}, an integer power; the characters x^s (s ∈ ℂ) of the group ℚ_{>0} are linearly
independent (Artin), so x^{it} (t ≠ 0) is not in the span of finitely many x^n, n ∈ ℤ. The ζ_K-zeros enter the Weil form as the
characters N(α)^{−ρ}|α| = |α|^{−2iγ} (√N-normalised), and the zeros of L(s, ψ) as |α|^{−2iγ}(α/|α|)^{m}: both have t ≠ 0.
(C5): direct from (A1) and (C2). □

Corollary (the lead's question 2, answered). R_K arises NOT AT ALL on the zero side; ζ_K arises as a TRANSFORM of the degrees
(C1: Hecke's theta series Σ_α e^{−πtN(α)}, whose Mellin transform is Λ_K(s)), i.e. through the pole classes only; this is the
definition of the label set (Σ N(α)^{−s} = wζ_K, PLAN §1 "the hint"), KT1-level. A LIMIT over a tower (bb M3): (C4) is a
PER-LEVEL statement; a pointwise limit of finite character sums can acquire |r|^{it} components, so (C4) alone does not exclude a
limit, and the earlier "sup-normalised sequence tends to a 0/1 indicator" remark was a heuristic and is withdrawn. The rigorous
closure is: for E x E, rank ≤ 4 at every level plus Lemma W (R_K has infinite rank on every window; growth/MEMO.md §6.4); for
E^k, where the rank grows, ltower's certified floor on the admissible Grams, uniform in k, in the level and in the pole-plane
normalisations (ltower/MEMO.md 310ccfa2 §4 Part A, log 5/10 on the ℤ[i] norm-25 window). The archimedean term of R_K (Γ_ℂ kernel
2 Re ψ(1/2 + ir), T3) has no counterpart: the canonical archimedean part contributes nothing to the (α, β)-dependence (Theorem B).

**Window comparison (PREREG P3; EXACT + CERTIFIED; out/cm_gram.txt). PRIMITIVE-ONLY, no pole-plane terms: NOT an admissible
floor (bb M2).** Z[i], primitive kernel k_prim(1, β) = −Tr β/√N(β) against the comb alone. β = 3+i: Tr = 6 ≠ 0 while
Λ_K((3+i)) = 0 since (3+i) = (1+i)(2−i) is not a prime power ⇒ any scalar c with c·k_prim = −W_K has c = 0; β = 2: Λ_K((2)) =
log 2 > 0 ⇒ c ≠ 0 (EXACT). Arb: on 1 < N(β) ≤ 10, min_c max_β |c k_prim(1,β) + W_K(1,β)| ≥ 0.168723453920366 (CERTIFIED, from
the pair {2, 3+i}); grid best c = 0.258, max deviation 0.48952 (recomputed after the M1 fix: Λ_K((3)) = log 9, so W_K(1,3) =
0.7324, not 0.3662; the pair bound and the grid optimum are unchanged, the grid maximum sits at β = 1+2i). Values: k_prim(1,·) =
(−1.414, −2, −0.894, −1.789, −1.414, −2, −0.632, −1.897) at β = (1+i, 2, 1+2i, 2+i, 2+2i, 3, 1+3i, 3+i) against W_K = (0.4901,
0.3466, 0.7198, 0.7198, 0.2451, 0.7324, 0, 0). CAVEAT (bb M2): KT81 item 4 allows the Sym²(ℍ) pole-plane terms
P(N(β)) ∈ span{N^{−1/2}, N^{1/2}}; the pair {2, 3+i} has two different norms (4, 10), on which such terms fit any two values, so
neither the "contradiction" nor the 0.16872 bound is a floor over the admissible normalisations. The admissible floor is ltower's
single-norm Part A (ltower/MEMO.md 310ccfa2 §4, Part A: ideal-indexed comb on {1} × {β : N(β) = p²}, e.g. ℤ[i] N(β) = 25, floor
(log 5)/10, uniform in N, in the pole-plane terms and in k). The right SAME-NORM reason why the primitive kernel is not the comb,
which survives the pole-plane terms: k_prim(1, 1+2i) = −0.894 ≠ k_prim(1, 2+i) = −1.789 although (1+2i) and (2+i) are conjugate
prime ideals of the same norm 5 with the same Λ_K: the Gram separates a prime from its conjugate (it sees arg α, the infinity
type), the comb does not.

## 6. Sign: both Hodge index theorems, and what carries the sign

- Geometric (fibre A_K, genuine smooth projective surface over K'): signature (1, 3) on NS; (+) on the ample direction
  E x 0 + 0 x E (and on Δ-directions in ℍ); (−) on E x 0 − 0 x E and on ℍ^⊥ = c(O_K): the primitive part ⊥ ℍ is NEGATIVE
  definite, −Tr(αβ̄), the sign the target asks for (negative semidefinite on the primitive part), of rank 2 at every level.
  EXACT table §3. This is Hartshorne V.1.9 (via YZ Thm A.1, CITED-READ).
- Arithmetic (3-fold 𝒜, genuine): YZ Thm 1.3 applies with hypotheses checked (§4.1) and yields 0 ≤ 0 on the classes; the
  only non-zero arithmetic sign on A is the Néron–Tate height on the Pic^0 part (YZ §2.3: M̄_0² = −2ĥ(M), CITED-READ), which is
  trivial here because E(K) is finite (ranks 0, AMEND2 C2): translating Γ_α by (0, P) with P ∈ E(K) torsion changes the class
  by a torsion element of Pic^0 and the pairing by 0. (For a CM curve with E(K) of rank r > 0 the Pic^0 part would be
  −Tr(αβ̄)-weighted ĥ(P): Hodge spectrum again, rank 2r; PREREG P5 falsifier not triggered, stated for completeness.)
- Where the sign of the WHOLE pairing comes from, then: Ĥ = Ĥ_pol gives the zero form; any admissible Ĥ gives
  N(α−β)·λ(Ĥ), λ(Ĥ) = d̂eg of the base part of Ĥ (fibre classes, archimedean fibre Ô(1): λ > 0; ω̂: λ < 0, CERTIFIED), i.e. the
  sign is the geometric Hodge index of the fibre times a scalar whose sign is a choice of base class. S2's "sign from an
  arithmetic Hodge index theorem on a genuine variety" is met only in the vacuous form 0 ≤ 0.

## 7. Calibration: S3 (trivial character), S4 (ℚ(√−5)), T3, K3 / closure rule

S3 (revised, PREREG A3). Special to the trivial character: the hyperbolic plane ℍ = span(E x 0, 0 x E) carries the poles,
Γ_α·(0 x E) = 1 = Tr(α|H^0), Γ_α·(E x 0) = N(α) = Tr(α|H^2), and the ℍ-part of the Gram form is 2 G(1) G(−1): Theorem M's
pole identity for ζ_K (C5). The trivial character's Weil form R_K sits NOWHERE ELSE in the pairing: the primitive part is the
rank-2 form −|G_+|² − |G_−|² of the infinity type (m = ±1, t = 0) of the Grössencharacter ψ_E of E, i.e. H^1(E) = ψ ⊕ ψ̄.
So the construction sees ζ_K exactly through its poles (as degrees) and sees the Hecke character exactly through its
infinity type (as traces); it produces an explicit formula for neither.
S4 (PREREG A2; EXACT §3 for Z[√−5]). Target (a), End(E_1) = Z[√−5] only: Gram N(α−β) = (a−c)² + 5(b−d)², signature (1,3,·),
primitive (0,2,·), dilation exact, and (C1) gives Σ_α (Γ_α·Γ_β)N(α)^{−s} = Z_O(s−1) + N(β) Z_O(s) with Z_O(s) =
Σ'_{(m,n)≠0} (m²+5n²)^{−s} = Σ_n r_Q(n) n^{−s} (a(1) = 2), which IS the record's EP5 in the record's normalisation (bb M4b; one
convention throughout: Z_O = EP5, no factor 2): the transform reproduces an RH-FALSE function with no change of mechanism.
Target (b), the isogeny class: labels Hom(E_1, E_1) = O and Hom(E_1, E_2), where the convention must be fixed (bb M4b): with
E_1 = ℂ/O and E_2 = ℂ/𝔞^{−1}, 𝔞 = (2, 1+√−5), Hom(E_1, E_2) = 𝔞^{−1} with deg λ = N(λ) N(𝔞) (used here); PREREG_AMEND A2 wrote
Hom ≅ 𝔞 with deg = N(λ)/N(𝔞), which is the same statement for E_2 = ℂ/𝔞; both are correct for their E_2. Each block is a norm
form on an ideal lattice with the same four-character kernel; the degree series sum to w(ζ_K(s,[O]) + ζ_K(s,[𝔞])) = w ζ_{ℚ(√−5)}(s).
Both targets stated; the construction FAILS at the same named step on both, KT81 item 4 (Theorem C): it does not relate to the
Weil form of EP5, of ζ_{ℚ(√−5)}, or of ζ_{ℚ(i)}. It does NOT fail at an Euler-product step on target (a): closure-rule clause (i)
is not met by the transform (C1), which disqualifies the transform as a mechanism (it is the Epstein zeta of the label
lattice, Euler product or not). "Undefined" is not claimed. No pass anywhere.
T3 (PREREG A4). No transfer (global or windowed) is claimed; K is fixed (ζ_K never split as ζ·L(χ_K)); K1 vs Γ_ℂ: the Gram
has no archimedean kernel to compare with 2 Re ψ(1/2 + ir) (Theorem B), recorded as a FAIL of K1-matching; the Gram's domain is
K^x/O_K^x (it sees arg r, §5 note on conjugate primes), the idele-class form's domain, with spectrum {|r|^{±1}, (r/|r|)^{±1}}.
K3 / closure rule (i)–(v) (PREREG P6). The construction takes no L-function as input (it is a function of (K, E)); on DH, EP5
(as a fake of ζ), TW, G, W, W_T the clauses are UNDEFINED (Amendment F6), except that on ℚ(√−5) EP5 IS reachable (S4 above)
and the construction's transform does not fail there: (i) not met. On ζ_K it is "consistent with the verified zeros" only in the
vacuous sense that it does not see them.

## 8. Verdict against KT81 (items 0–8) and the SQ-2 items

- 0 (exact statement): met (§2). 1 (labels): met; the load-bearing citations are CITED-READ (YZ), the rest PROVED or EXACT.
- 2 (α): met trivially: any two graphs meet in the horizontal curve ker(α−β) (closure in 𝒜 of a finite flat group scheme),
  which meets every fibre; 𝒜 is noetherian, the tower E^k (ltower) is where (α) would have to hold in the limit.
- 3 (β): met: the curves ker(α−β) x {·} are closed curves beyond the fibres and carry classes.
- 4 (γ): the finite and archimedean parts are fixed by the geometry (Theorem B: the forced metrics leave NO freedom except
  the base pull-backs of §4.3), nothing is fitted, it is ONE object, the subtraction is of the two pole classes only, the sign
  comes from the geometry (§6). The relation to R_K is a THEOREM — Theorem C — and the theorem says there is none: FAIL.
  (Early stop (b) does not apply either: the pairing is not R_K by definition; it is unrelated to R_K by theorem.)
- 5 (growth): moot (rank 4, bounded; Theorem T′'s hypotheses hold trivially with r_n = 4, B_n = 0); Lemma W makes a rank-4
  object a non-starter for pointwise convergence, which (C4) excludes anyway at every level of the graph tower.
- 6 (calibration, K3): vacuous/undefined as pre-registered, with the S4 exception recorded in §7: FAIL of clause (i) on the
  reachable fake.
- 7 (no collapse): nothing is claimed, nothing collapses. 8: bb.
- S1: NOT met (ζ_K-content is the Epstein zeta of the labels, i.e. the poles; the primitive content is ψ_E's infinity type).
- S2: met vacuously (genuine abelian scheme; YZ Thm 1.3 hypotheses checked at source; the theorem returns 0 ≤ 0; the non-zero
  sign is the geometric Hodge index of the fibre).
- S3: answered (§7): the trivial character is special through ℍ, and that is all of ζ_K the construction sees.
- S4: MET (EP5 failed at a named step, item 4, with no pass on End(E); both targets stated); item 6 FAILS on closure rule (i)
  (the transform does not detect the Euler product) (§7; bb M4a). T3: no transfer; K fixed; K1 FAIL.
Gate verdict for this track: NO. Nothing is progress on RH.

## 9. Costs, files, md5s

CPU: PARI < 5 min (one hung ellrank killed after 3.5 min, replaced by ellanalyticrank, ~4 min); python-flint < 1 min;
total well under 0.5 CPU-h of the ~10 CPU-h budget. Single process throughout (no workers).
Files (all in sq2/cm/): PREREG.md, PREREG_AMEND.md, PREREG_AMEND2.md, PREREG_AMEND3.md; scripts/cm_data.gp,
scripts/cm_data2.gp, scripts/cm_gram.py, scripts/cm_neron.gp, scripts/cm_neron_arb.py; out/cm_data.txt (first run; its hF lines
superseded), out/cm_data2.txt, out/cm_gram.txt, out/cm_gram_signatures.json, out/cm_chowla_selberg_arb.txt, out/cm_neron.txt,
out/cm_neron_arb.txt. md5s in out/MD5SUMS.txt. Added cost for §0a: PARI ~25 min over three runs, Arb ~1 min; total still
under 1 CPU-h.

## 10. Proposed record entry (for the lead; CORE/KT_INDEX edits are the user's)

"SQ-2 cm: on E x E (E CM by O_K) with the forced canonical metrics, the endomorphism-graph pairing is N(α−β)·λ(Ĥ) for every
auxiliary class (YZ Ex. 1.4(3)); its kernel is the Lefschetz kernel |r|+|r|^{−1}−2cos arg r, four characters of K^x (the two
poles and ψ_E's infinity type), and no level of the graph tower E^k carries a character |r|^{it}, t ≠ 0 (Theorem C). ζ_K
appears only as the Epstein zeta of the label lattice, which the construction reproduces equally for EP5 on ℤ[√−5]. The
primitive part has the right sign (geometric Hodge index) and rank 2. CLOSED at KT81 item 4."

## 11. The 3x3 finite/archimedean split in cal's convention (bb REVIEW_SQ2_LAM; cal rev 2 5b522c2e §10; PREREG_AMEND3b)

Convention and model (PREREG_AMEND3b, verbatim): π = ψ_E(𝔭) = −1+2i, H̄ = p_1^*O(0) ⊗ p_2^*O(0) = O(0 x E) ⊗ O(E x 0), rigidified
canonical metrics; the model is the Néron model ℰ/O_K of y² = x³ − x over O_K, K = ℚ(i) (regular; (1+i): I_2^*, f = 6, c = 4;
𝔭, 𝔭̄: good), and ℰ x_{O_K} ℰ; local terms are grouped by the primes of K, so (1+i), 𝔭 = (2+i) and 𝔭̄ are visible; the local
heights are computed over K(E[δ]) (base-change compatible; divided by [K(E[δ]):K]). For α ≠ β: G(α,β) = Γ̂_α·Γ̂_β·H̄ =
Σ_{x∈E[α−β]∖0} [h(x) + h(αx)] + origin term, h = Σ_v n_v λ_v (Néron; = 0), and Σ_x h(αx) = #E[gcd(α,β)]·Σ_{y∈αE[α−β]∖0} h(y).
Sets: S3 = E[(1+i)³]∖0 (7), S5F = E[(1+i)^5]∖0 (31), S6 = E[π(π−1)]∖0 = E[−2−6i]∖0 (39), S1 = E[𝔭]∖0 (4).
Certified inputs (Arb, ±1e−40; out/cm_neron_arb.txt): A(S3) = −3 log 2, A(S5F) = −5 log 2, A(S6) = −log 40 = −3 log 2 − log 5.
Finite inputs (EXACT): F_2(S3) = 3 log 2, computed on TWO models (I_2^* over K with the Néron laws, cm_neron.gp; I_0^* over the
quadratic subfield K(x(E[𝔭])), cm_split.gp, per-point [1/2 x4, 2, 1, 1] /2; that run's label "GOOD model, VI.4.1 only" is
wrong: the field it built is the degree-2 x-subfield, on which the reduction is I_0^* and the Néron laws were used, as its own
output shows; the value 3 log 2 stands); F_2(S5F) = 5 log 2 computed INDEPENDENTLY over L5 = K(E[(1+i)^5]) (degree 4 over K,
e = 8 above 2, I_2^*, 31 points, Néron laws; cm_split2.gp; it equals the value inferred in §0a). FAILED RUN, superseded (bb C1):
cm_split.txt's S5F block ran on a WRONG field (the field construction failed and fell back to K, so only 14 of the 31 points
were found, the 7 K-rational ones twice) and printed "F_2(S5F) independent = 6 log 2"; that number is void, and cm_split2.gp
(31 distinct points over the correct degree-8 field) is the computation of record; F_𝔭(S6) = F_𝔭(S1) = log 5 and F_2(S6) = F_2(S3) = 3 log 2 (PROVED: a point x = x_𝔭 + x_2 of E[𝔭] ⊕ E[(1+i)³] reduces to 0
at 𝔭 iff x_2 = 0 (E[(1+i)³] injects mod the odd prime 𝔭) and at w | 2 iff x_𝔭 = 0 (no 5-torsion in a residue-characteristic-2
formal group); the surviving terms are exactly those of S1 and S3); F_𝔭̄ = 0 for all three sets (étale direction). Certified
totals: A + F = 0 within 5e−77 for S3, S5F, S6 (out/cm_neron_arb.txt).

| entry (α, β) | finite at 𝔭 | finite at 𝔭̄ | finite at (1+i) | archimedean | total |
|---|---|---|---|---|---|
| (1, π), (π, 1): 2·Σ_{S3} h | 0 | 0 | 6 log 2 = 4.1588830834 | −6 log 2 | 0 (CERTIFIED) |
| (1, π²), (π², 1): 2·Σ_{S5F} h | 0 | 0 | 10 log 2 = 6.9314718056 | −10 log 2 | 0 (CERTIFIED) |
| (π, π²), (π², π): Σ_{S6} h + 5·Σ_{S3} h | log 5 = 1.6094379124 | 0 | 18 log 2 = 12.4766492498 | −18 log 2 − log 5 = −14.0860871622 | 0 (CERTIFIED) |
| (α, α) | 0 | 0 | 0 | 0 | 0 (improper; normal bundle, rigidified trivial) |
| origin term (every entry) | 0 | 0 | 0 | 0 | label-independent; 0 in the rigidified convention, a Faltings-height constant supported on Bad ∪ ∞ in the normal-bundle convention |

Reading. (i) TOTAL 0 in every entry (Theorem B; cal T1 ✓). (ii) NO log 5 at (1, π) and NONE at (1, π²) for the Frobenius lift
(cal rev 2 T2 ✓; the lead's "(1, π²)" expectation is bb's F1 for 2+i, where 𝔭̄ | π²−1; for −1+2i, π²−1 = −4−4i). log 5 at
(π, π²) ✓, from the 𝔭-component of E[α−β] = E[π(π−1)] (equivalently Supp(gcd(α,β)) = {𝔭}), cancelled by the archimedean part.
(iii) Support per entry = Bad ∪ Supp(α−β) ∪ Supp(gcd(α,β)) ⊂ Bad ∪ Supp(β) ∪ Supp(α/β − 1): Theorem S's support statement
(cal) is confirmed empirically on the three off-diagonal entries ({(1+i)}, {(1+i)}, {(1+i), 𝔭}); it is NOT dilation-invariant:
(1, π) and (π, π²) have the same ratio and different supports and different sizes (6 log 2 against 18 log 2 + log 5). (iv) In
every entry the archimedean part is exactly minus the finite part, entry by entry and prime by prime through the distribution
relation A(E[δ]∖0) = −log N(δ) (§0a): the split is the product formula for δ, and carries no sign. Verdict unchanged.
Files: scripts/cm_split.gp, scripts/cm_split2.gp, scripts/cm_split_lib.gp, out/cm_split.txt, out/cm_split2.txt; PREREG_AMEND3b.md.
Pre-edit copy of this revision: MEMO_pre_rev3_a23f7fae.md.
