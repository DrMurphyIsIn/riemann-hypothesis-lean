# Independent referee report: local Lefschetz term at 0 on BC(O(1)) (2026-10-12)

Referee: AI agent of session 23 (a different session from the author and both earlier referees, all of the Riemann
session). Not a human referee. Nothing under the internal tree was edited. Saved by the coordinator from the agent's two messages
(the harness refused the agent's own file write). Script re-runs: `rerun_*.txt` in this directory.
conjecture1_proved = False. Local lemma, no bearing on positivity.

## Overall verdict: CONFIRMED MODULO formal inputs

No mathematical error found in claims (1)-(4) as stated in lefschetz/STATUS.md. The weakest point is (L),
which is stated but has never been written down. Route A is not the weak point.

| Claim | Verdict |
|---|---|
| (1) local term well defined; Fix(u) is the zero section | CONFIRMED |
| (2) \|u\| ≠ 1: 1 (contracting) or \|u\|^{-1} (expanding), pullback convention | CONFIRMED MODULO (L), plus the ♦ comparison of cohomology |
| (3) \|u\| = 1: p^{v(u-1)} via Route A | CONFIRMED MODULO (L), the corrected (T) (proof checked), and topological invariance of the étale site |
| (4) Pf_triv - Pf_chi = m log p f(0) | CONFIRMED MODULO (3); matches q3 check C3 exactly, sign and normalisation included |

Checked directly: HKW §5.3, Prop. 5.3.1, 5.3.2, Lemma 4.3.7, Prop. 5.6.2 (lit/hkw.txt, read in full); Route A Steps 1-4
line by line and the corrected (T); the pullback/push convention; the Artin computation by hand; all six scripts re-run
(byte-identical output); Stacks Tag 04DY (live page).
Taken on others' word: FS Cor. II.2.4 and Prop. II.2.5; the "nice diamond" bookkeeping and Λ ULA for cohomologically
smooth maps; the Varshavsky citations; Serre's i_G and a_G (standard, recomputed by hand).

## A. Route A for claim (3)

**Step 1, interpolation: CONFIRMED.** h_s has coefficients of degree ≤ 1 in s; for x topologically nilpotent and s in R⁺,
h_s(x) - x = x^m B_s(x) with B_s(x) in a + R°°, a unit, so x = 0 (R uniform). Fix is exactly the zero section as v-sheaves,
proper over T. h_s is an automorphism, so c₂^! = c₂^* and the cohomological correspondence is canonical. HKW §5.3
(l. 3955-3980) needs only nice diamonds, F f-ULA, and β closed-open and proper over S; neither properness of f nor of c₁ is
needed. Prop. 5.3.1 holds for any base change (HKW's own constant-in-families mechanism, as in the proof of 5.2.3,
l. 4189). Only β ≅ T proper over T is needed, not quasi-compactness of D_T. The closed s-disc and matching of the leading
coefficient are both load-bearing: (1-s)a + sa' vanishes at s = a/(a-a') in F̄_p, inside the closed disc.

**Step 2, Artin-Schreier witness: CONFIRMED.** It computes the local term, not a Swan conductor, i_G or a fixed-scheme
length. σ has the single fixed point ∞ on a proper curve, so loc_∞(σ) = L(σ) by Lefschetz-Verdier (HKW l. 3980).
"Local term = fixed-point multiplicity" is never assumed; ord(σ̂(z) - z) = p^n only places σ̂ and [u] in the same
interpolation class. Independent check of tr(σ | H¹) = -(d-1): C/⟨σ⟩ = P¹ so H¹ has no σ-invariants; the σ^j, j ≢ 0 mod p,
are Galois-conjugate over Q(μ_p) on H¹ and have equal traces; summing gives tr σ = -2g/(p-1) = -(d-1), so L = d + 1 = p^n.
v_∞(z) = 1 and w = z^p - z·w^{p^n - p^{n-1}} re-derived.

**Step 3, corrected tube lemma (T): CONFIRMED.** The literal (T) in verify/report.md is false (referee 2's reason: {|z| < 1}
also contains the punctured residue disc at (0,0), outside V). The corrected tube U = {|g_j| ≤ 1 for algebra generators
g_j of F̄_p[V], |z| < 1} works: |g_j| ≤ 1 (with 1/x among the g_j) excludes the (0,0) disc; z^{-1}(0) ∩ V = {∞} and z étale
at ∞ give F̄_p[V]/(z) = F̄_p, so U ≅ Spd F̄_p[[z]]; U is open; σ preserves x, hence V and U, and Fix(σ) ∩ U = {∞}.
Write-up additions: state the z-adic topology in Spd F̄_p[[z]](R,R⁺) = Hom_cont(F̄_p[[z]], R⁺); include referee 2's gloss
that, with C^♦(R) = C(R), reduction to ∞ needs points of C(R) to extend to C(R⁺), which holds v-locally by the valuative
criterion.

**Step 4, characteristic-p bookkeeping: CONFIRMED.** [u] lies in F_p[[X]] in both coordinates; the leading coefficient is
matched by X ↦ cX. Cautions: (i) Route A uses c = (id, h), the pullback correspondence of h^{-1}; harmless on the unit
shell (m(g) = m(g^{-1}), p^{v(u-1)} = p^{v(u^{-1}-1)}), but fix one convention if reusing the interpolation for |u| ≠ 1.
(ii) HKW §4 uses n-torsion Λ, n prime to p, so local terms lie in Z/ℓ^k; "loc = p^n in Z[1/p] ⊂ R", used in (4), needs a
stated one-line passage over all ℓ^k and all ℓ ≠ p. The memo's Λ = Q̄_ℓ is outside HKW as written.

## B. Claim (2), and whether (L) is routine

Convention CONFIRMED: HKW's endomorphism (l. 3945-3953) with c = (g, id), u: g^*Λ ≅ Λ is g^* on cohomology, the memo's
pullback convention. P¹ toy, g = ζ·Frob_q: L(g) = 1 + q, the q + 1 fixed points permuted transitively by a commuting
PGL2(F_q) (Lang), so loc = 1 (contracting); for g^{-1}, loc = q^{-1}. 1/|1-u|_p is 1 for u = p^k, k > 0, and |u|^{-1} for
k < 0. Lang-Steinberg conjugation σ(φ)φ^{-1} = [ε'] re-derived. "Stalk for contracting, costalk for expanding" is a
heuristic; only the values are proved.

(L): credible as a formal lemma, not citable today. HKW Lemma 4.3.7 (l. 2588) covers only the identity correspondence
("All constructions are local on X"); Prop. 5.6.2 uses the general statement without proof, for perfect schemes only.
A proof needs: (a) j^! ≅ j^* for open immersions of v-sheaves, compatible with c^! via C_U = c^{-1}(U ×_S U);
(b) compatibility of Hom(c₁^*F, c₂^!F) ≅ H⁰(C, c^!(D_{X/S}F ⊠ F)) with restriction and D_{X/S}F|_U ≅ D_{U/S}(F|_U);
(c) Δ^{-1}(U ×_S U) = U; (d) the base-change step restricts along Fix(c_U) = Fix(c) ∩ C_U; (e) β closed-open in Fix(c_U)
and proper over S implies closed-open in Fix(c), which needs Fix(c) → S separated (true here, but must be assumed;
missing from referee 1's sketch). None is deep; it is still unwritten, and claims (2)-(4) depend on it.

## C. Deperfection: citation-level, and avoidable

Citation: a universal homeomorphism induces an equivalence of étale sites (Stacks Tag 04DY, §59.45, Thm 59.45.2 and
Prop. 59.45.4, checked live; also SGA 4 VIII Thm 1.1, not re-read). Recommended bypass: base-change to S = Spd C and apply
HKW's v-sheaf Lefschetz-Verdier formula (remark at l. 3980, or Thm 4.3.8 with X' = S) directly to (C^perf)^♦ over Spd C,
with f and c proper. Fix(σ^♦) is a single point, so loc_∞(σ^♦) = tr(σ | RΓ(C)). Inputs: the [Sch17 §27] compatibility with
Rf_! (quoted at HKW l. 4067; Sch17 not read), Tag 04DY, and invariance of étale cohomology of proper varieties under
extension of algebraically closed field. HKW Prop. 5.3.2 and schematic local terms then drop out of Route A. Unsettled:
whether HKW's "S a geometric point" includes Spd C; Thm 4.3.8 with X' = S covers it anyway.

## D. Script re-runs and tautology audit

All six scripts re-ran with byte-identical output (multiplicity, bs_trace, p1_toy, coherent_vs_ladic,
verify2/route_a_checks, verify/indep_checks); outputs in rerun_*.txt, BLAS pinned.
- multiplicity.py: unit-shell order via Lucas GENUINE; |u| < 1 part trivially true; "Serre i_G" line TAUTOLOGICAL
  (checks φ(p^N)/φ(p^{N-n}) = p^n only).
- bs_trace.py: (a) cut-off trace GENUINE; (b) Artin sums GENUINE (tests the Connes-weight identity, as C3 does, not loc₀);
  (c) Weil p-term TAUTOLOGICAL.
- p1_toy.py: fixed-point counts GENUINE; "deduced local terms" and boundary table are hard-coded, NOT CHECKS.
- coherent_vs_ladic.py: (1) residues GENUINE; (2) |1/(1-u)|_p = loc VACUOUS (already caught); (3) only the Weierstrass
  degree is computed, the rest hard-coded.
- route_a_checks.py: (1) Artin-Schreier germ GENUINE; (2) Lefschetz numbers TAUTOLOGICAL (trH1 and d hard-coded; the
  content is argued by hand, independently re-proved in A Step 2); (3) Newton polygons GENUINE but only at sample s.
- verify/indep_checks.py: GENUINE, but "exact in Z[ζ]" is evaluated with cmath at 1e-9, so "checked exactly" slightly
  overstates it.
Genuine evidence: multiplicity computation, Artin-Schreier germ, Newton polygons, cut-off traces, Artin sums.

## E. Claim (4), the conductor: CONFIRMED MODULO (3)

On each coset s(1 + p^N Z_p), s ≠ 1, loc₀ = p^{v(s-1)} = i_G(σ_s). The trivial coset contributes 0 (1 - χ = 0), so the
difference is an honestly convergent integral, independent of the finite-part convention. ∫(1-χ)loc₀ =
|G|^{-1} Σ_{s≠1} i_G(s)(1 - χ(s)) = ⟨a_G, χ̄⟩ = f(χ) = m (totally ramified, a_G(s) = -i_G(s), Serre VI §2). With
vol(Z_p^×) = log p and |u|^{1/2} = 1 on the shell: exactly m log p f(0). Matches C3 (1.000000000000 for (3,1), (5,1),
(7,1); 2.000000000000 for (3,2), (5,2)); same sign and normalisation; χ ↦ χ̄ harmless; Weil's term is -m log p f(0).
p = 2 covered by referee 1's check (B), mod 2^6. Caution: (4) is Artin's formula with loc₀ substituted for Connes's weight;
the u-integral and the regularisation at u = 1 lie outside Lefschetz-Verdier, and the equivariant version (HKW Thm 4.6.1)
is not set up. So (4) shows the values of geometric local terms reproduce the conductor, not that one trace produces it.
"j_! local term = -Swan" not checked (GAP in STATUS, correctly).

## Most important issues

1. (L) is the single load-bearing unwritten lemma; (2)-(4) depend on it. Credible and formal; needs B(a)-(e), and (e)
   (separatedness) is missing from referee 1's sketch.
2. Route A is sound and does not assume "local term = multiplicity". The closed s-disc and leading-coefficient matching are
   both necessary and verified.
3. Deperfection can be removed via HKW's v-sheaf formula on (C^perf)^♦ over Spd C.
4. Torsion coefficients: "loc = p^n as a real number" needs the passage over all ℓ^k and ℓ; Λ = Q̄_ℓ is outside HKW.
5. Several script checks are tautological or hard-coded (listed in D); do not count them as evidence.
6. Scope: (4) restates C3 with a geometric reading of the weight; no trace formula for the unit-shell finite part; nothing
   touches positivity. conjecture1_proved = False.
