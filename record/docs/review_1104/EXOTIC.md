# EXOTIC (2026-11-04): new geometries and positivity mechanisms, scored against the sign-source requirements

Scout agent (exotic-geometries), read-only: no Lean, no git, no external code. One small numerical sign check was run
(§1.1, script and output md5s given). AI work, not reviewed by bb. conjecture1_proved = False. Nothing here is progress on RH.

Labels: CITED-READ (read at source this session, location given); CITED-RECORD (read in the internal tree this session, file:§);
FROM MEMORY (not load-bearing); PROVED (elementary argument written here, unaudited); COMPUTED (this session, unaudited).

## 0. What is being scored against

CITED-RECORD: CORE.md v2026-11-01.16.2 (:3–38 the P* core; :40–44 closure rule; :46–72 the ten obstructions, in particular
(Sign source over Z) :66–68, (Precision) :63–65, (Reach) :71–72); dq1/M1/memo.md §29 (escapes (1) and (2) after the Weil-divisor
closure; "neither has a decidable first test on record") and §30 (toric closure of theta-type sections: (a) zero prime content,
(b) ζ-blind, (c) posited, (d) rational-fan mismatch; escape (1) survives only for a NON-toric arithmetic surface with rank growth
and a pairing FORCED at infinitely many places); review_1104/SCOUT.md §0–§1 (the 2023–2026 sweep; its six candidates are not
repeated here); review_1104/AUDIT.md §1–§5.

The six requirements as the brief states them: (1) a construction, not a definition; (2) a sign independent of Weil's form;
(3) the Euler product used beyond the pole; (4) global coupling of all primes; (5) integrality; (6) phase sensitivity.
Calibration: the mechanism must FAIL on Davenport–Heilbronn (DH: functional equation, no Euler product, off-line zeros) at a
named step (CORE :40–44).

Record grep (--include='*.md', excluding .lake/venv/packages) before every proposal: Adiprasito/Huh/Lorentzian/matroid;
Viazovska/Radchenko/Fourier interpolation/Kulikov; Birkhoff–Hopf/Hilbert metric/Mayer/Farey/transfer operator; Helton/Vinnikov/
hyperbolic polynomial; Painlevé/Riemann–Hilbert/Keating–Snaith; amplituhedron/positive geometry/positroid/total positivity;
scissors/Zakharevich; Dasgupta/Kakde/Brumer–Stark; Robin/Lagarias; Siegel–Weil/Gross–Zagier/Heegner. Hits are cited per item.

## 1. Ranked candidates

### 1. Positive Hankel kernels from the Euler product + cone contraction (Hilbert 4 lineage, via Suzuki 1907.07302) — NOT on record in this form; CLOSED HERE by computation at the archimedean place

**Object (CITED-READ, 1907.07302 §1, eqs. (1.1)–(1.13), Thm 1.2).** For a kernel K on ℝ with K = 0 on x < 0, Suzuki's operator
on L²(−∞, t) is (K[t]f)(x) = ∫_{−∞}^t K(x+y) f(y) dy (1.1); for K^{ω,ν}_ζ defined by (ξ(s−ω)/ξ(s+ω))^ν = ∫ K e^{izx} dx (1.2), RH
⟹ det(1 ± K[t]) ≠ 0 for all t, and m(t) = det(1+K[t])/det(1−K[t]) is the de Branges Hamiltonian of B(ξ(1/2+ω−iz)^ν) (p. 1–2,
citing [8] = 1606.05726; the equivalence "RH ⟺ this for the family (ω,ν)" is stated on p. 2 as [8, Thm 2.4]). Second object: the
single-parameter kernel K_θ with exp(−2θ ξ'/ξ(s)) = ∫ K_θ(x) e^{izx} dx (1.10), which splits as
K_θ(x) = Σ_n λ_θ(n) n^{−1/2} g_θ(x − log n) (1.13), with exp(−2θ ζ'/ζ) = Σ λ_θ(n) n^{−s} (1.11, absolutely convergent for
Re s > 1 only) and g_θ the archimedean part (1.12), g_θ = 0 on x < 0 (Thm 1.2 (K-iii)). Thm 1.2 (K-v): det(1 ± K_θ[t]) ≠ 0 for
0 ≤ t < τ for SOME 0 < τ ≤ ∞; nothing more is claimed for K_θ.

**Why this looked like a sign source.** λ_θ(n) ≥ 0 for all n (PROVED, one line: −ζ'/ζ = Σ Λ(n) n^{−s} has non-negative
coefficients, and exp of a Dirichlet series with non-negative coefficients has non-negative coefficients). This positivity is
exactly CORE's P* clause "Euler product over the actual primes with non-negative integer local data" (:14–15) made into a kernel.
If K_θ were a non-negative kernel, K_θ[t] would be a positive (lattice-order) self-adjoint operator and Krein–Rutman / Jentzsch
(FROM MEMORY) would make its spectral radius a simple eigenvalue with a positive eigenvector, so a Birkhoff–Hopf contraction
bound r(K_θ[t]) < 1 for all t would be a positivity-derived statement about det(1 ± K_θ[t]); and for the RH-equivalent family
K^{ω,ν} the same shape "r < 1 for all t" is, by continuity from K[0] = 0 and self-adjointness (K(x+y) real symmetric), what RH
gives. On DH the step "λ(n) ≥ 0" FAILS by name: DH's coefficients are not of the form exp(2θ Σ Λ n^{−s}) with Λ ≥ 0 (no Euler
product), so the DH kernel has no sign. This is the cleanest calibration shape found in this sweep.

**Scorecard.** (1) yes (an explicit kernel); (2) yes in the abstract (Perron–Frobenius, not Weil); (3) partly: the Euler product
enters through (1.11), which converges only for Re s > 1; the strip is reached by the kernel's continuation, so "beyond the
pole" is exactly what (1.11) does NOT supply; (4) yes; (5) yes (Λ ≥ 0 from integer multiplicities); (6) NO: cone/Perron
positivity sees the real leading eigenvalue only.

**Decidable first test, and its answer (COMPUTED).** Is K_θ ≥ 0? Since λ_θ ≥ 0, the question is the sign of the archimedean part
g_θ on [0, log 2], where K_θ = g_θ alone. I inverted (1.12) numerically along Im z = 1 (Re s = 3/2; trapezoid, U = 6000, h = 0.01;
check g_2(−0.5) = −9·10⁻⁸ against the exact 0) for θ = 2: g_2(x) > 0 on (0, 0.50], g_2(x) < 0 on [0.6, 1.7] (g_2(1.0) = −5.93,
g_2(1.1) = −6.19), positive again from x ≈ 1.8. Hence K_2(x) < 0 already at x ≈ 0.54 < log 2 = 0.693, BEFORE ANY PRIME ENTERS, and
K_2 keeps changing sign on (0, log 8] once the n ≥ 2 shifts are added (λ_2(n) for n ≤ 12 computed by power-series exponentiation,
e.g. λ_2(2) = 2.7726, λ_2(4) = 6.6162). Script scratch directory/gtheta_sign.py md5 14c2da78, output gtheta_sign.out md5 b843745d
(session scratch directory, not in the internal tree). Label COMPUTED, unaudited; a sign check at this magnitude is not sensitive to the
trapezoid error (~10⁻³).

**Verdict.** The positivity supplied by the Euler product (λ_θ ≥ 0) is destroyed by the Γ-factor before the first prime: the cone
route fails at the ARCHIMEDEAN place, not at the primes. This is the same location as the record's "archimedean polarization is
not Hodge–Riemann" (CITED-RECORD [Arda checkout]/gate3/g3_arch_polarization.md:23, :102, :137) and the (Sign source over Z)
obstruction. Separately, even if some other kernel were positive, the RH-equivalent family K^{ω,ν} has Dirichlet coefficients of
ζ(s−ω)/ζ(s+ω), which carry μ and change sign (PROVED, one line), so positivity and RH-content sit in DIFFERENT kernels. Record
status: Suzuki's Hamiltonian is on record only as "scale flow blind (Krein/de Branges/Suzuki)" (AUDIT.md:923 B16, KT69); the
λ_θ ≥ 0 / Krein–Rutman variant is new and is closed by the computation above. Telperion: the sign of g_θ at a rational x is a
transcendental enclosure (TranscendentalEnclosureEmitter / ExpEnclosureEmitter shapes), but a kernel-checked certificate of
"g_2(1) < 0" would certify only that this route is dead; not worth the engine time.

### 2. Lorentzian polynomials and combinatorial Hodge theory (Hilbert 15 lineage: Brändén–Huh 1902.03719; Adiprasito–Huh–Katz 1511.02888) — on record only as a FROM-MEMORY citation; CLOSED HERE by an elementary identity

**Object (CITED-READ).** AHK Thm 1.4 (p. 4): for a loopless matroid M and ℓ ∈ A¹(M)_ℝ from a strictly submodular function,
the Chow ring A*(M) satisfies hard Lefschetz and the Hodge–Riemann relations ((−1)^q deg(a·ℓ^{r−2q}·a) positive definite on
the primitive part); the proof uses only the matroid (matroidal flips, §6–8; Thm 8.8), no variety. The ring carries NO numerical
data: its generators are the flats and its degree map is normalised to 1 on flags (p. 3); the only continuous parameter is ℓ.
Brändén–Huh: a degree-d form with non-negative coefficients is Lorentzian iff its support is M-convex and every (d−2)-fold
derivative has a Hessian with at most one positive eigenvalue (Thm 2.25, p. 22; Def 2.1, p. 7); Hodge–Riemann analogue Thm 2.16
(p. 16); the generating function f^ν_q = Σ q^{ν(α)} w^α/α! is Lorentzian for all 0 < q ≤ 1 iff ν is M-convex (Thm 3.14, p. 4),
in particular a form with non-negative coefficients is Lorentzian if the logarithms of its normalised coefficients form an
M-concave function (Cor 3.16, p. 4); volume polynomials of convex bodies and of nef divisors are Lorentzian (Thms 4.1, 4.6).

**Why this looked like a sign source.** Requirement (2) is met in the abstract: the Lorentzian signature is DERIVED from an
exchange axiom, not posited. The question is whether a form built from the primes carries ζ's zeros in its Hessian signature.

**The test, done on paper (PROVED, elementary).** Index variables by primes p ≤ P and monomials w^α by integers n = Π p^{α_p},
so a homogeneous form of degree d is a sum over n with Ω(n) = d. Take the natural ζ-coefficients c_n = n^{−1/2} (or any
completely multiplicative weight). Then log of the normalised coefficient is log c_n = −½ Σ_p α_p log p, which is LINEAR in α,
hence M-concave, so Cor 3.16 applies and the form is Lorentzian; but more is true: the form is (1/d!)(Σ_p p^{−1/2} w_p)^d, a pure
power of a linear form, whose Hessian signature (+,0,…,0) says nothing. The support Δ_d is the whole discrete simplex (M-convex
trivially). So on prime-indexed forms, "Lorentzian" is a MULTIPLICATIVITY detector: the Euler product makes the coefficient
function log-linear and the Hodge–Riemann relations vacuous. The zeros of ζ live in the ADDITIVE structure (n ↦ n+1, the
functional equation), which is not an M-convex structure on the exponent lattice. The AHK ring is weightless, so it cannot
even carry log p; it is strictly further from ζ than the Lorentzian class.

**Scorecard.** (1) yes; (2) yes (derived sign); (3) yes but trivialising (multiplicativity ⟹ linear form); (4) yes; (5) partly
(integer exponent support); (6) NO (real coefficients, modulus only).

**Calibration.** DH has no multiplicative coefficients, so the same construction for DH is NOT a power of a linear form; its
Lorentzian-ness is a genuine finite condition. A numeric check (not run; cheap: Hessians of DH's degree-2, 3 forms on primes
≤ 13) would show which way it falls, but either outcome kills the route: if DH's form is Lorentzian the test is fake-blind; if
not, the test detects the Euler product and not the zeros. Record: scale1/J/jacobian.md:269, :332 cites Brändén–Huh FROM MEMORY
as "the modern form of the Hodge index" and closes Route J because the hyperbolicity of the RR polynomial ⟺ RH (C3) and mixed
volumes are ζ-blind (C5) (CITED-RECORD :255–300); the present identity is the Lorentzian-class version of C5. Also the Lorentzian
property is a NEGATIVE-dependence property (BH abstract; Thm 2.16 ⟹ Prop 2.17), i.e. the opposite sign to the ferromagnetic
(Lee–Yang / Knauf) structure the record has already exhausted (ly1/A/map.md §1–§2, CITED-RECORD). Telperion: the Hessian inertia
of a rational form at a rational point is a finite PSD fact (IntervalGramInertiaEmitter, PSDFormEmitter) and M-convexity of a
finite support is FiniteDecideEmitter-shaped, so the DH check above could be kernel-checked, but it would certify a dead end.

### 3. Farey-map transfer operators and the eigenvalue-1 problem (Hilbert 4 lineage: Bonanno 2211.11664, after Mayer, Lewis–Zagier, Bonanno–Isola) — PARTLY on record; no sign

**Object (CITED-READ, 2211.11664).** Signed generalised transfer operators of the Farey map P^±_q = P_{0,q} ± P_{1,q} (2.3),
q ∈ ℂ; (1 ∓ Q_q)(1 − P_{0,q}) = 1 − P^±_q with Q_q Mayer's Gauss-map operator (2.5). Thm 2.1 ([22],[12]): for Re q > 0, q ≠ 1/2,
Q_q g = g has a solution in A_∞(D) iff q(1−q) is a Maass eigenvalue (even) or 2q is a non-trivial zero of ζ. Thm 3.2(iii) ([4]):
P^+_q f = f with f of the form (3.2), c = 0, b ≠ 0, iff 2q is a non-trivial zero of ζ or q = 1; on the Laguerre basis this is
the inhomogeneous infinite linear system (3.15) with explicit matrix entries (Thm 3.7, Thm 3.8: Γ, ₂F₁ and elementary
integrals). The paper is explicit that this is "yet another formulation of the Riemann hypothesis in this case as a linear
algebra problem for infinite matrices" (p. 1).

**Scorecard.** (1) yes (a dynamical system; the ζ-content comes through the parabolic branch, i.e. the Eisenstein scattering
term, FROM MEMORY via Thm 2.1's attribution to [18]); (2) P^+_q is a positive operator for REAL q only (positive weights
(1+x)^{−2q}); for the complex q where the zeros sit there is no cone, so there is no Perron sign; (3) NO Euler product anywhere
in the paper (continued fractions, Mellin transforms, Laguerre bases); (4) coupling through continued-fraction digits, not
primes; (5) yes (digits); (6) NO.

**Calibration.** DH cannot be fed to the construction at all (no modular surface behind it): the mechanism is blind by
non-applicability, which is not a named-step failure and does not pass the closure rule (CORE :40–44). Record: wall2/X1/
homogeneous.md:131–160 (CITED-RECORD) already closes Mayer's determinant as a collapse (KT1) with spectral bounds only near the
edge (KT13); ly1/A/map.md:93 records the Farey-map transfer operator behind Knauf's chains. New here: the explicit inhomogeneous
system (3.15)/(Thm 3.8), which is a computable but RH-restating object. Decidable first test: none that is not RH itself; the
only non-RH content is a numerical solver. Telperion: the matrix entries are Γ/₂F₁ values (TranscendentalEnclosure shapes),
but the infinite-system step is not certifiable and would certify nothing about zeros anyway.

### 4. Fourier interpolation with zeros (Hilbert 18 lineage: Radchenko–Viazovska 1701.00265; Bondarenko–Radchenko–Seip 2005.02996; Kulikov–Nazarov–Sodin 2306.14013) — CLOSED on record; reconfirmed at source

**What the sources say (CITED-READ).** RV Thm 1 (p. 1): every even Schwartz f is determined by f(√n), f̂(√n) via a basis a_n built
from weakly holomorphic weight-3/2 forms for Γ_θ (p. 2, §3–4); no arithmetic beyond θ(z) and J enters. BRS Thm 1.1 (p. 3):
f(z) = Σ_n f̂(log n/4π) U_n(z) + lim Σ_ρ Σ_j f^{(j)}((ρ−1/2)/i) V_{ρ,j}(z) for even f ∈ H_1, |Im z| < 1/2, nodes allowed in the strip;
p. 3: "the deduction of the Riemann–Weil formula starts from the Euler product representation, while formula (1.2) is tied to
the Dirichlet series representation"; the ONLY use of the Euler product is Lemma 4.3 (Ramachandra–Sankaranarayanan lower bound
for 1/ζ on horizontal segments, p. 27), replaced in §5.3.2 (p. 35) by a Borel–Carathéodory bound for Dirichlet series without
Euler products at the cost of a cruder decay requirement. §4.4 (p. 30): Weil's functional on the basis is W U_n = π^{−1}Λ(n)/√n
for n a square and 0 otherwise, W V_{ρ,0} = 2, W V_{ρ,j>0} = 0 — this is the explicit formula read off the basis, not a sign. §2.4
(p. 13): Kulikov's density inequality matches Riemann–von Mangoldt, a COUNT, not a location. KNS Thm 1 (p. 3): supercritical pairs
are uniqueness pairs, subcritical pairs are non-uniqueness pairs, purely analytic (Poincaré–Wirtinger + Levin), no ζ content.

**Scorecard.** (1) yes; (2) NO (uniqueness/basis statements carry no quadratic form); (3) NO (Lemma 4.3 is growth, not sign);
(4) nodes log n/4π: yes; (5) yes; (6) NO (complex nodes are allowed; the formula is indifferent to Re ρ). Record: wall6/Q2/
literature.md:462–480 (CITED-RECORD) already classes BRS as (i), blind, quoting §5.3.2. Nothing new. Decidable test: none that
distinguishes ζ from DH (both admit the formula). Telperion: not applicable.

### 5. Helton–Vinnikov determinantal representations (Hilbert 16 lineage, math/0306180) — RH restated for truncations; fake-blind by KT72/KT74

**Object (CITED-READ).** Thm 2.2 (p. 6): a set with an LMI representation is a convex algebraic interior whose minimal defining
polynomial is real-zero (RZ: p(μx) = 0 ⟹ μ real); conversely for m = 2 every RZ p of degree d with p(0) > 0 is
det(I + x₁L₁ + x₂L₂) with real symmetric d×d L_i, built from theta functions and the prime form on the desingularised curve
(§4, eqs. (4)–(6), p. 12–13, after [V93]). Converse direction RZ Property 3 (p. 3): any such determinant is RZ.

**Scorecard.** The theorem takes hyperbolicity IN and gives a matrix pencil OUT; applied to a two-variable model of ζ (heat-flow
time × height, say) it needs the RZ property as hypothesis, i.e. real-rootedness of the model for all t in a range, which for
heat-flowed exponential-polynomial truncations f_N is the de Bruijn–Newman statement for the truncation. (2) fails outright.
(6) the N → ∞ limit: any statement proved from the truncations' coefficients alone holds equally for DH's truncations after
their own (finite, positive) de Bruijn–Newman time, so the mechanism is twist-invariant and fake-blind (CITED-RECORD: CORE
:71–72 (Reach) "the de Bruijn–Newman constant gives no bound on β (KT72)"; KT74 twist-invariance). Record: only the Telperion
jensen-polya-hyperbolicity design note mentions hyperbolicity (the auditor's tree …/2026-09-05-jensen-polya-hyperbolicity-design.md:202),
as a certificate shape for finite polynomials. Verdict: RH restated at finite N; nothing escapes twist-invariance.

### 6. Brumer–Stark units / explicit class field theory (Hilbert 12: Dasgupta–Kakde 2010.00657) — the integrality exemplar; no sign, no phase

**Object (CITED-READ).** Thm 1.2 (p. 4): Θ_{S,T} ∈ Ann_{ℤ[G]}(Cl^T(H)) ⊗ ℤ[1/2]; Thm 1.4 (p. 7, Kurihara's conjecture):
Fitt_{ℤ[G]^−}(Cl^T(H)^{∨,−}) = SKu^T(H/F)^−. The Brumer–Stark unit u has Σ_σ χ(σ) ord_{σ^{−1}𝔓}(u) = L_{S,T}(χ, 0) (p. 6): valuations
are L-VALUES AT 0. Integrality input: Deligne–Ribet / Cassou-Noguès Θ_{S,T} ∈ ℤ[G] (eq. (2), p. 4); proof by Ribet's method with
group-ring-valued Hilbert modular forms and congruences "arising as shadows of the trivial zeroes of p-adic L-functions"
(abstract). For F = ℚ it is Stickelberger 1890 (p. 5).

**Scorecard.** (3), (4), (5) met in the strongest form on record anywhere (the Euler product's value at s = 0 is an integral
group-ring element annihilating a class group); (1) yes; (2) NO (an annihilation statement, no quadratic form, no inequality);
(6) NO; nothing touches zeros in the strip (the only zeros are trivial zeros of p-adic L-functions at s = 0). Not on record (the
grep hits on "Hilbert.*12" are unrelated). Calibration: DH has no Galois group, so it fails by non-applicability, not at a named
step. Kept in the list only because it is the one place where (3)+(5) are a THEOREM; it shows what "integrality beyond the pole"
can prove: a statement at s = 0, not in the strip.

## 2. Candidates examined and demoted (one paragraph each)

**Positive geometries and canonical forms (Arkani-Hamed–Bai–Lam 1703.04541, CITED-READ).** A positive geometry is (X, X_{≥0})
with a unique rational top form with log singularities exactly on the boundaries, residues recursive (§2.1, p. 5–6); the sign
statement is "positively convex" = no poles or zeros inside (§9, p. 93), proved for convex polytopes (9.1) and CONJECTURED for
the amplituhedron (Conj 9.1, p. 95); projectively normal toric varieties are simplex-like positive geometries with
Ω = Π dlog x_i (§5.6.2, p. 23); non-rational limits (a disk) are outside the definition (§10). This is M1 §30's toric skeleton
again: the canonical form of a toric variety is rational and ζ-blind (§30 (a)(b), CITED-RECORD), and the positivity is about the
real locus of a fixed variety, with no place for primes. Lusztig/Postnikov total positivity and Pólya-frequency (Schoenberg)
positivity are on record as fake-blind: AUDIT.md:921 B14 "theta-kernel total positivity (PF order tracks Γ and q)" with KT38–40,
KT74; nip1/SCOPE.md:164. Fails (2) in the only place it could matter, and (6). Not ranked.

**Riemann–Hilbert problems and Painlevé (Hilbert 21).** CFKRS math/0206018 Conj 1.5.1 (p. 13): the 2k-th moment polynomial P_k
is a 2k-fold residue with the arithmetic factor A_k(z) an explicit Euler product (1.5.5) — the Euler product beyond the pole
does enter, but into a CONJECTURE about moments, via "replace the summand by its expected value" (recipe §2.1, p. 21), with no
Riemann–Hilbert problem and no Painlevé equation in the paper (none in the pages read; Painlevé transcendents enter the random
matrix gap probabilities, FROM MEMORY). A discovery search for an RHP whose jump encodes ζ's Euler product returned nothing
(closest: 2602.08399, a Riemann–Hilbert steepest-descent analysis of Padé approximants to the HURWITZ zeta for Re s > 1,
CITED-ABS). So no object exists: (1) fails. Any moment/statistics route is also blocked by the AH obstruction (CORE :50–52: no
correlation input can deliver a near-coincidence COUNT). Not ranked.

**Scissors congruence (Hilbert 3: Zakharevich 1101.3833, CITED-READ).** Thm 4.2 (p. 8): K₀ of a Waldhausen category SC(C) is the
scissors-congruence group of a polytope complex. §5.5 (p. 9) "numerical scissors congruence": for the polytope complex of ideals
of O_K (vertical morphisms = divisibility, covers = products), K(C_K) is a bouquet of spheres, one per prime-power ideal, and the
Galois version encodes splitting and ramification. This is an Euler-product-SHAPED spectrum (requirements (3)(5) in a formal
sense) with no functional equation, no sign (a spectrum, not a form) and no phase. Hilbert's third problem proper (Dehn
invariants, Dupont–Sah, Borel regulators, FROM MEMORY) is about L-values at integers. Fails (2), (6). Not ranked.

**Hilbert 10 / Robin–Lagarias.** Robin's criterion σ(n) < e^γ n log log n (n > 5040) is on record as Telperion's
RobinGrowthEmitter, "a finite rung, NOT RH" (tenth-discriminant/telperion/README.md:257, CITED-RECORD), and in the CE-1 gate as
a HEURISTIC horizon with no horizon theorem (ce1/gates/gate0.md:74–78). It meets (1)(3)(4)(5) and DH fails at a named step (no
arithmetic function n ↦ a_n), but the sign is the explicit formula: Robin's equivalence routes the inequality through Mertens-type
error terms, i.e. through the zeros, and the extremal (colossally abundant) structure is a convex-optimisation reading of the
Euler product with no independent sign. (2) fails; (W) direction. Not ranked.

**Hilbert 11 / Siegel–Weil, Gross–Zagier, Heegner heights.** Height positivity (Néron–Tate ≥ 0, Faltings–Hriljac) is a genuine
derived sign with Spec O_K as the BASE, which has no meaning over F₁ (CITED-RECORD dq1/Z5/memo.md:38–46); Goldfeld–Gross–Zagier
stops at (log d)^{1−ε} "precisely because they cannot exclude" the Siegel zero (wall7/R/rigidity.md:505–528; wall9/Z/
landau_siegel_audit.md:686), and the whole family lives on the Two-scales obstruction (CORE :55). Fails (6) and the degree-1
reduction (P* = {ζ}, CORE :17–20). Not ranked.

**Hilbert 17 / Positivstellensatz.** Window-by-window sums-of-squares certificates of Weil's form are exactly what Telperion's
SOS/PSDForm emitters do; they are on record as having no inductive step ((Precision), CORE :63–65, KT66/68/69). Not ranked.

## 3. Blunt summary

| # | candidate | 1 | 2 | 3 | 4 | 5 | 6 | DH fails at | status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | positive kernel K_θ + Krein–Rutman (Suzuki) | Y | Y | part | Y | Y | N | λ_θ ≥ 0 (named) | CLOSED HERE: g_θ < 0 on ≈(0.52, 1.8), K_2 < 0 before log 2 (COMPUTED); positivity and RH-content sit in different kernels |
| 2 | Lorentzian / combinatorial Hodge | Y | Y | trivial | Y | part | N | multiplicativity | CLOSED HERE: Euler product ⟹ power of a linear form (PROVED); = scale1/J C5 in Lorentzian dress |
| 3 | Farey/Gauss transfer operators | Y | real q only | N | digits | Y | N | non-applicable | RH restated (Bonanno Thm 3.2(iii)); record KT1/KT13 |
| 4 | Fourier interpolation | Y | N | N | Y | Y | N | nowhere | CLOSED on record (wall6/Q2 §5e), reconfirmed |
| 5 | Helton–Vinnikov | Y | N | N | Y | N | N | nowhere (fake-blind) | RH restated at finite N; KT72/KT74 |
| 6 | Brumer–Stark units | Y | N | Y | Y | Y | N | non-applicable | integrality at s = 0 only |

The one structural lesson of the sweep, consistent across #1, #2 and the demoted items: every construction that derives a sign
from the primes (λ_θ ≥ 0; log-linear Lorentzian coefficients; ideal-lattice spectra; Stickelberger integrality) has that sign
either trivialised by multiplicativity or destroyed at the archimedean place, and every construction that sees the zeros
(interpolation nodes, transfer-operator eigenvalue 1, RZ polynomials) carries no sign. No candidate in this sweep meets
requirement (6) at all. Nothing here reopens M1 §30's escape (1); the NON-toric arithmetic surface with forced pairing remains
the only named gap, and SCOUT.md #1–#2 (Bost–Charles, He) remain the closest objects to it.

## 4. Sources (all CITED-READ at source this session unless marked)

Adiprasito–Huh–Katz 1511.02888v2 (Thm 1.4 p. 4; Def 1.3 p. 2–3; §7–8; Thm 8.8 p. 54). Brändén–Huh 1902.03719v8 (Def 2.1 p. 7;
Thm 2.16 p. 16; Prop 2.17; Thm 2.25 p. 22; Thm 3.10, 3.14, Cor 3.16 p. 4; Thm 4.1 p. 43; Thm 4.6 p. 45). Radchenko–Viazovska
1701.00265v2 (Thm 1 p. 1; §2–4). Bondarenko–Radchenko–Seip 2005.02996v3 (Thm 1.1 p. 3; p. 3 Euler-vs-Dirichlet remark; §2.4 p. 13;
Lemma 4.3 p. 27; §4.4 p. 30; §5.3.2 p. 35). Kulikov–Nazarov–Sodin 2306.14013v1 (Thm 1 p. 3; Thm 2 p. 6). Bonanno 2211.11664v1
(eqs. (2.3), (2.5); Thm 2.1 p. 4; Thm 3.2 p. 6; eqs. (3.5)–(3.6), (3.15); Thms 3.7–3.8 p. 9). Suzuki 1907.07302v2 (eqs. (1.1)–(1.13);
Thm 1.1 p. 2; Thm 1.2 p. 3; eq. (3.13) p. 7; §4). Helton–Vinnikov math/0306180v1 (RZ Properties p. 3; Thm 2.2 p. 6; Thm 3.1 p. 9;
§4 eqs. (4)–(6) p. 12–13). Arkani-Hamed–Bai–Lam 1703.04541v2 (§2.1 p. 5–6; §5.6.2 p. 23; §9 p. 93–95; Conj 9.1). Zakharevich
1101.3833v1 (Thm 1.1 p. 1; Thm 4.2 p. 8; §5.5 p. 9). Dasgupta–Kakde 2010.00657v3 (Conj 1.1, Thm 1.2 p. 4; p. 5–6 Hilbert 12
remark; Thm 1.3 p. 6; Thm 1.4 p. 7). CFKRS math/0206018v3 (Conj 1.5.1 p. 13; §2.1 recipe p. 21; Thm 2.4.1 p. 27). CITED-ABS:
2602.08399 (Hurwitz-zeta Padé / RH steepest descent). FROM MEMORY and not load-bearing: Krein–Rutman/Jentzsch; Painlevé in
random-matrix gap probabilities; Dehn invariants and Borel regulators; the Eisenstein-scattering origin of the "2q a zero"
condition in Bonanno Thm 2.1.
