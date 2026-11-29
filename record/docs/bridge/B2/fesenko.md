# BRIDGE B2 `fesenko`: Fesenko's 2D adelic boundary function and Suzuki's positivity, tested against the obstruction map

conjecture1_proved = False. Date: 2026-10-14. Author: agent `fesenko` (AI). Everything here is unreviewed. All claims are same-session.

**Summary (6 lines)**
1. Fesenko's theorem is Landau's lemma. If the 4th log-derivative of the boundary function keeps one sign near x = 0, and L(E,s) has no real zeros in (1,2), then GRH holds for L(E,s). The sign is a HYPOTHESIS, (∗). It is not derived. Suzuki proves it only FROM GRH, plus simplicity and a negative-moment bound. CITED-READ.
2. ζ never enters. For X → Spec Z the zeta is ζ(s)ζ(s−1)/L(H¹,s), so ζ's zeros are zeros of the integrand, never poles, and are invisible to the sign. For P¹_Z the boundary function is a finite exponential polynomial (poles 0, ½, 1 only). PROVED + COMPUTED.
3. ζ reaches the pole slot only by hand: FRS Prop 6.1 uses Λ(2s)Λ(2s−1)/Λ(s), which is analytic and not a 2D zeta integral. There the sign is a double pole at ½ (the two P¹ poles colliding) beating zero terms weighted by e^{−3πγ/4}. The margin is 0.063·t against 6·10⁻¹⁴. DH flips only at t ≈ 667 (x ≈ 10⁻²⁹⁰). COMPUTED.
4. FF calibration fails. The sign accepts FK1, FK5 and DH3 (real off-circle eigenvalues: the Pringsheim/Landau blind spot). It rejects 2 of the 20 true curves (G3_F5, G2_F7_rep: repeated α² on the circle). It rejects FK3 through multiplicity, not effectivity. Fesenko's own Lemma 53 obtains the FF sign FROM RH. COMPUTED + CITED-READ.
5. Guards: G1 collapses (the sign follows from RH; nothing proves it otherwise). G3 passes only asymptotically (sign flip at x ≈ 10⁻²⁹⁰). G4 is not addressed (no quadratic form). G5 FAILS (finite real twists keep the sign: not saturated). KT11 is violated (uniform margin). No Δ² is produced. c_∞ appears only as the FE identity Λ′(½) = 0, which kills the subleading term for ζ and DH alike.
6. **VERDICT: NO.** Precise failure point: the sign is not established from 2D adelic geometry at any level, including over F_q. It is a Landau-type reformulation of GRH for the H¹-factor of a surface, and the 2D structure contributes only the pole terms.

Scripts: `b2_boundary_Q.py` (→ `out/boundary_Q.txt`), `b2_ff_calibration.py` (→ `out/ff_calibration.txt`), `b2_twist.py` (→ `out/twist.txt`).
Sources (PDF + extracted text) are in `refs/`.

---

## 0. Sources read

| file in `refs/` | text | status |
|---|---|---|
| `fesenko_adelic_approach_MMJ2008` | I. Fesenko, *Adelic approach to the zeta function of arithmetic schemes in dimension two*, Moscow Math. J. 8 (2008) 273–317 | CITED-READ (intro, §§7–8) |
| `fesenko_analysis_arith_schemes_II` | I. Fesenko, *Analysis on arithmetic schemes. II*, J. K-Theory 5 (2010) 437–557 | CITED-READ (§§3, 50–58) |
| `fesenko_analysis_arith_schemes_I` | I. Fesenko, *Analysis on arithmetic schemes. I*, Doc. Math. Extra Vol. Kato (2003) | downloaded; only skimmed (it is the 2D local measure theory, with no positivity content) |
| `frs_meanperiodicity_aif2012`, `frs_arxiv0803.2821`, `fesenko_mper` | Fesenko–Ricotta–Suzuki, *Mean-periodicity and zeta functions*, Ann. Inst. Fourier 62 (2012) 1819–1887 | CITED-READ (§§1, 4.3, 5.3–5.5, 6.1) |
| `suzuki_nonpositivity_math0703052` | M. Suzuki, arXiv:math/0703052v4 (2008), the draft of *Positivity of certain functions associated with analysis on elliptic surfaces*, JNT 131 (2011) 1770–1796 | arXiv version CITED-READ in full. The published JNT version was **not obtained** (paywall); its abstract matches Theorem 1 below |
| `oliver_zeta_integrals_arith_surfaces_1311.6964` | T. Oliver, *Zeta integrals on arithmetic surfaces*, arXiv:1311.6964 | CITED-READ (intro): the higher-genus extension, renormalised by ζ(P¹(O_k), s) |
| `fesenko_geometric_adeles_RR` | I. Fesenko, *Geometric adeles and the Riemann–Roch theorem for 1-cycles on surfaces*, Moscow Math. J. 15 (2015) 435–453 | CITED-READ (abstract, intro) |
| `osipov_parshin_harmonic_RR_1107.0408` | D. Osipov, A. Parshin, *Harmonic analysis and the Riemann–Roch theorem*, arXiv:1107.0408 | CITED-READ (p. 1) |

Bibliographic volume and page data for *Analysis I/II* and for JNT are from memory or a search snippet (UNVERIFIED). The MMJ 2008 and MMJ 2015 data are from the PDFs or the search result.
Not read: Fesenko's survey/talk notes on GRH and mean-periodicity beyond the intros above, and Oliver's later mean-periodicity papers. Both FRS and Fesenko II summarise those results. Nothing found suggests they contain a derivation of (∗).

---

## 1. The precise statements (Q1)

**Set-up** (Fesenko 2008 §§5–6; Fesenko II §§40–48; Suzuki (1.4)–(1.7)). E is a proper regular model of an elliptic curve E/Q, with one horizontal curve (the zero section). The 2D zeta integral, computed two ways, gives for Re s > 2

  ζ̂(s/2)² · c_E^{1−s} · ζ_E(s)² = ξ_E(s) + ξ_E(2−s) + ω_E(s),   ω_E(s) = ∫₀¹ h_E(x) x^{s−2} dx/x,

with ξ_E entire and h_E the **boundary function**, an integral over the weak boundary ∂T₀ of a 2D adelic space. Explicitly (Fesenko 2008 §8.1–8.2; Suzuki (1.6)–(1.12)):

  h_E(x) = −e Σ_ν c(ν) V_ν(x),  V_ν(x) = ∫₀^∞ w_{a,ν/a}(x) da/a = 4 Σ_l σ₀(l) [K₀(2πlνx⁻²) − x² K₀(2πlνx²)],

  w_{a,b}(x) = (θ(a²x⁻²) − 1)(θ(b²x⁻²) − 1) − x²(θ(a²x²) − 1)(θ(b²x²) − 1),  Σ c(ν)ν^{−s/2} = c_E^{1−s} ζ_E(s)²,  c(ν) ≥ 0.

The ζ̂(s/2)² factor comes from the horizontal curve, and ζ_E(s) = n_E(s) ζ(s)ζ(s−1)/L(E,s). [CITED-READ]

**Hypothesis (∗)** (Fesenko 2008 §8.1; II §51). The fourth derivative H⁗(t) of H(t) = h_E(e^{−t}) keeps one sign for all large t. Equivalently, Z_E(x) = Σ c(ν) Z_ν(x), with Z_ν = (−x d/dx)⁴ V_ν, has one sign on some (0, x_c). [CITED-READ]

**Fesenko's theorem** (2008 Thm in §8.4 = II Thm 54 + Cor.; Suzuki quotes it as "Theorem 52"). Assume (∗) and that L(E,s) has no real zeros in (1,2). Then every pole of ζ(s/2)ζ(s)ζ(s−1)/L(E,s) in 0 < Re s < 2 lies on Re s = 1, which is GRH for L(E,s). Meromorphic continuation and the functional equation are also assumed; for E/Q they hold by modularity. *Proof:* r(t) = (h + c log³)″ is eventually monotone, so its Laplace–Stieltjes transform has a real singularity at its abscissa (Widder II §5), which is Landau's theorem. [CITED-READ]

**FRS general form** (Prop 4.11). Let h be a real mean-periodic function with h(1/x) = −εx h(x), let h(e^{−t}) keep one sign for t > t₀, and let MC(h) have no poles in (½+δ, ∞). Then all poles of MC(h) lie in |Re s − ½| ≤ δ. The proof is Lemma 4.12, "Landau's lemma for Laplace transforms". [CITED-READ]

**What Suzuki proves.**
- *Unconditional* (arXiv v4 §§2–3): (a) the general Landau-type Theorem 2 for Dirichlet series with nonnegative coefficients satisfying (c-1)–(c-3) (single sign ⇒ no poles in a strip left of the abscissa); (b) the K-Bessel presentation above; (c) each single term Z(x,ν) is negative for x < x₀(ν). Here x₀ depends on ν through the dilation formula (Prop 3), so termwise signs do not give the sign of the sum; (d) finite truncations and partial Euler products (Goldfeld–Conrad) have the asymptotic C₁(T) x log x with C₁(T) < 0. [CITED-READ]
- *Conditional* (Theorem 1 = JNT main theorem): assume GRH for L(E,s), simple zeros apart from s = 1, and Σ_{0<γ≤T} |L′(E,ρ)|⁻² = O(T). Then Z_E(x) < 0 for all small x > 0, so (∗) holds. Fesenko II §54 Rem 2 records the variant "nonreal zeros of multiplicity < the multiplicity at s = 1". [CITED-READ]
- Suzuki §5.2 states (∗) as a **conjecture** for a Selberg-class-type family. He also writes: "it seems that it is difficult to prove the conjecture … even if we suppose … {c(ν)} is nonnegative. At least, the author has no idea about it." [CITED-READ]

**For which X.** The theorem is stated for proper regular models of elliptic curves over global fields (Fesenko). Oliver extends the zeta integral to higher genus, renormalising by ζ(P¹(O_k), s). FRS Thm 5.18 covers any arithmetic scheme proper and flat over Z with smooth generic fibre, but only for mean-periodicity, not the sign. [CITED-READ]

**Remaining hypotheses, by type.**

| hypothesis | status |
|---|---|
| meromorphic continuation and FE of L(E,s) | known for E/Q (modularity). FRS: equivalent to mean-periodicity of h_E (Thm 5.6), and for E/Q mean-periodicity follows *from* modularity (Rem 5.7), not from 2D geometry |
| real-zero part: L(E,σ) ≠ 0 on (1,2) | checked numerically for conductor < 8000 (Rubinstein, as cited by Fesenko); open in general. In char p Fesenko calls it "as difficult as the full RH" (II §54 Rem 1) |
| (∗), the sign | **open**. Proved only *from* GRH + simplicity + moments (Suzuki), and in char p *from* RH + multiplicity dominance (Fesenko II Lemma 53) |

---

## 2. Specialising to ζ (Q2)

**2.1. ζ is never a pole of a surface zeta over Z.** For X → Spec Z proper, flat, with smooth generic fibre C/Q:
ζ_X(s) = n_X(s) ζ(s) ζ(s−1) / L(H¹(C), s) (Oliver §1; FRS (5.1)). ζ comes from H⁰ and H² and sits in the numerator. A factor ζ(s−½) inside L(H¹(C),s) would need a 1-dimensional weight-1 piece of H¹ over Q, which does not exist: algebraic Hecke characters of Q are finite order times powers of the cyclotomic character, so they have even weight. This is the obstruction paper's weight lemma (KT9). The boundary function's spectral content is the poles of ζ̂(s/2)²ζ_X(s)²: the zeros of L(H¹,s) and the finite pole set {0, 1, 2}. The zeros of ζ are zeros of the integrand. They never enter h, and the sign can say nothing about them. [PROVED (elementary, given the cited factorisation); the weight statement is classical]

**2.2. P¹_Z, computed.** Take L(H¹) = 1. In the rescaled variable, Fesenko's normalisation is Z_{P¹}(s) = Λ(s)²Λ(2s)²Λ(2s−1)², which satisfies the FE s ↔ 1−s (checked to 3·10⁻²³). It has poles of order 4 at s = 0, ½, 1 and nothing else. So h_{P¹}(e^{−t}) = H(t) is the exact exponential polynomial Σ_{λ∈{0,½,1}} e^{λt}·(cubic in t).
- The direct contour integral of f(x) − x⁻¹f(1/x) agrees with the 3-pole residue sum to 2–6·10⁻¹⁸ at t = 0.3, 1, 2.
- Laurent data: pole 0: (26.853, 5.313, 0.794, 0.0685); pole ½: (0, 16.227, 0, 0.9885); pole 1: (−26.853, 5.313, −0.794, 0.0685).
- H⁗(t) > 0 at t = 1, 2, 5, 10, 20, 40, dominated by e^{t}t³.

This H is trivially mean-periodic, (∗) holds trivially, and it carries no information about ζ. [COMPUTED: `b2_boundary_Q.py` part 1, `out/boundary_Q.txt`]

The same holds for a rational elliptic surface or any E × … whose L(H¹) has no ζ-factor: the surface's own ζ-factors stay in the numerator. Oliver's renormalisation divides out exactly ζ(P¹(O_k), s), so in his normalisation P¹_Z gives the trivial integral. [PROVED from the factorisation; CITED-READ (Oliver)]

**2.3. Forcing ζ into the pole slot.**
(a) *Analytically* (FRS §6.1, Prop 6.1, 6.3): Z_Q(s) = Λ(2s)Λ(2s−1)/Λ(s), the "rescaled P¹_Z zeta divided by the base zeta". FRS prove it is mean-periodic, that single sign plus "no real zeros" gives RH (Prop 6.1), and conversely that RH, simple zeros and Σ|ζ′(ρ)|⁻¹ ≪ e^{AT} give the single sign (Prop 6.3). This Z is **not** a Fesenko 2D zeta integral of any scheme: the division by Λ(s) is inserted. [CITED-READ]
(b) *Geometrically, via a singular surface.* Let X_θ be two copies of P¹_Z glued along the three disjoint sections 0, 1, ∞. Then #X_θ(F_{pⁿ}) = 2(pⁿ+1) − 3 = 2pⁿ − 1, so ζ_{X_θ}(s) = ζ(s−1)²/ζ(s) exactly: ζ is in the pole slot because the weight-0 part of H¹ (the dual graph's loops, b₁ = 2) has rank greater than h⁰ = 1. But X_θ has no FE of the form s ↦ c − s. The pole set {zeros of ζ} would have to be invariant under ρ ↦ c − ρ, which forces c = 1, and then the zeros of ζ(s−1)² (at ρ+1) would map to −ρ, which are not zeros. So FRS/Fesenko's machinery (which needs the FE and a smooth generic fibre) does not apply. What is left is one-dimensional Landau/Ingham sign criteria for 1/ζ, with nothing 2D in them. [PROVED (elementary); the point count is elementary]

**2.4. The ζ boundary function, computed (version (a)).** H(t) = h_Q(e^{−t}) = Σ Res Z_Q(s)e^{st}. The direct contour integral matches the explicit formula with 40 zeros. The pole part matches to all 20 digits at t = 0.5, 1, 2, 3. The zero part at dps 45 matches: residual −5.69958632846·10⁻¹⁴ vs zero sum −5.6995863284·10⁻¹⁴ at t = 1. [COMPUTED]

  e^{−t/2} H(t) = c₋₂ t + c₋₁ + Σ_ρ r_ρ e^{iγt},  c₋₂ = −1/(4Λ(½)) = +0.0628619872,  c₋₁ = 0,  r_ρ = Λ(2ρ)Λ(2ρ−1)/Λ′(ρ).

- The leading term is the **double pole at s = ½**. Λ(2s) and Λ(2s−1) each contribute a simple pole there. These are the H⁰ and H² poles of the P¹ fibre, colliding at the centre after s → 2s. [PROVED: Laurent expansion; COMPUTED: numeric c₋₂ agrees to 15 digits]
- |r_γ| ≈ e^{−3πγ/4} × O(1): 2.85·10⁻¹⁴ (γ₁), 3.6·10⁻²², 1.1·10⁻²⁶, … The sum over the first 40 zeros is 5.7·10⁻¹⁴. One sign holds for all t > 10⁻¹², checked on [0.1, 200]. [COMPUTED]
- The sign is a pole term and carries no information. Under RH the zero sum is a bounded oscillation 10¹² times smaller than the pole term.

---

## 3. Where the sign comes from (Q3): ASSUMED, not derived

**3.1. Literature verdict.** In no source is (∗) derived from a measure, a theta function or a Haar-type integral. Fesenko gives a heuristic: "the weak boundary ∂T₀ is very large in dimension two, which is likely to result in more decent (monotone) behaviour" (2008 §8; II §54 Rem 3). That is an expectation. The only proofs of the sign are *from* GRH: Suzuki in char 0, Fesenko II Lemma 53 in char p. FRS Prop 6.3 does the same for ζ. Fesenko's own numerics (2008 §8.3) show z_E(x) taking **positive** values at x = 0.05 and 0.1 (conductors 11 and 15) while being negative near 0. So the sign is not a global positivity: it is a germ at x = 0. [CITED-READ]

**3.2. Amended G1: collapse.** The mechanism is Landau's lemma, not Weil positivity. It still collapses in the sense of KT1, because the sign's existence follows from RH (plus simplicity and a moment bound) and nothing else is known to imply it. The structure of e^{−t/2}H = (pole term) + (zero sum) makes the content explicit. The pole term is fixed by the FE and the pole orders. "Zero sum = o(pole term)" is exactly the statement that no zero lies off the line: a zero at β + iγ contributes e^{(β−½)t}, which eventually beats c₋₂t. So single sign ⟺ (RH ∧ "zero sum bounded"), and the second conjunct is a growth condition on Σ|r_ρ|. This is a classical oscillation-theorem form of RH (Landau, Ingham), with the 2D theory supplying the double central pole. **G1: FAIL (collapse to RH; not a geometric sign).** [PROVED as stated, from FRS Prop 4.11 + 6.3; the identification is elementary]

**3.3. G2 / KT2 / KT3: FF calibration (run first, per PLAN rule 4).**
The FF analogue of FRS Prop 6.1 that keeps the period consistent is model A, Z_A(s) = Λ_C(2s)Λ_C(2s−1)/Λ_{C⊗F_{q²}}(s). In w = q^{−2s}, R_A(w) = P(w)P(qw)/((1−qw)²P₂(w)), P₂ = Π(1 − α_j²w). It satisfies the FE, its poles are w = 1/q (double, the centre) and w = α_j^{−2}, and the boundary sequence at small x is the Taylor coefficient a_m (exact rational arithmetic, m ≤ 400, sign judged on m ∈ [200, 400]).

| object | sign (model A) | note |
|---|---|---|
| 18 of 20 true curves | one sign (+) | |
| G3_F5, G2_F7_rep (true) | **changes sign** | α² repeated on the circle (order 2 = centre order); these fail Fesenko/Suzuki's multiplicity hypothesis |
| FK1 (α = −1, −2) | **one sign (+): ACCEPTED** | α² = 4 > q is real positive. Rejected only by the auxiliary "no real pole" hypothesis |
| FK5 (α = (5±√5)/2) | **one sign (−): ACCEPTED** | real off-circle; the sign is opposite to the true curves', so a "+"-sign rule would reject it |
| DH3 (real off-line pair) | **one sign (+): ACCEPTED** | only the auxiliary hypothesis rejects it |
| FK2, FK4, DH1, DH2 | changes sign: rejected | complex off-circle α² oscillate |
| FK3 (on circle, N₁ < 0) | changes sign | rejected through **multiplicity** (P = (1−2T+2T²)²), not effectivity |

Model B (the naive version without base change) changes sign for all 20 true curves (0/20), because the shadow pole u = −1/q dominates.
[COMPUTED: `b2_ff_calibration.py`, `out/ff_calibration.txt`. PROVED for simple-α² true curves: the centre's m·q^m term beats bounded q^m terms by partial fractions/Pringsheim]

So the sign sees **complex** off-circle eigenvalues and is blind to **real** ones, which is Pringsheim/Landau: a one-signed sequence has a positive real dominant singularity. The real ones are excluded by the separate "real RH" hypothesis, which Fesenko himself calls as hard as full RH in char p. The sign also rejects true curves with repeated eigenvalues. **G2/KT2: FAIL** (accepts FK1, DH3 and FK5; rejects two true curves). **KT3:** FK5 is accepted by permanence of sign; it is rejected only if one demands the centre's sign, which is pole data. **PLAN rule 4 says stop here.** The remaining guards are run for completeness.

**3.4. G3 / KT4: DH.** The construction exists for DH: Λ_DH(s) = (5/π)^{s/2}Γ((s+1)/2) f_DH(s) satisfies the FE with sign +1 (checked to 8·10⁻²³). Z_DH = Λ(2s)Λ(2s−1)/Λ_DH(s) is defined, and FRS's mean-periodicity proof needs only the FE and growth. f_DH > 0 on (½, 2], so there are no real zeros and the auxiliary hypothesis holds for DH. The sign must fail (FRS Prop 4.11, contrapositive), and it does, but only far out:

| DH off-line zero ρ | \|r_ρ\| | first sign change of H_DH |
|---|---|---|
| 0.8085172 + 85.699348i | 2.7·10⁻⁸⁸ | t ≈ 667 (x ≈ 10⁻²⁹⁰) |
| 0.6508301 + 114.163343i | 8.1·10⁻¹¹⁸ | t ≈ 1823 |
| 0.7242577 + 176.702461i | 1.3·10⁻¹⁸² | t ≈ 1891 |
| 0.5743561 + 166.479306i | 1.9·10⁻¹⁷¹ | t ≈ 5373 |

On every computable range H_DH keeps one sign, exactly as H_ζ does (c₋₂(DH) = −0.2200623). DH's Weil window form fails at L ≈ 1.713. **G3: passes only asymptotically**, and only as a direct restatement of "DH has an off-line zero". There is no definite *geometric* step at which it fails. [COMPUTED: `b2_boundary_Q.py` part 3, from the explicit formula with the zeros located by findroot to |f| < 10⁻¹⁵]

**3.5. G4 / KT5: band.** The criterion is not a quadratic form on test functions, so there is no archimedean negative band to cancel. The Γ-factors enter only as the zero weights e^{−3πγ/4} and the K₀-kernels. The primes enter only through c(ν) ≥ 0 (effectivity) and the pole positions. Suzuki §5.1 shows the effectivity part is twist-blind: c_ω ≥ 0 for every unimodular Euler-product twist, and Z_{c_ω} "may oscillate". **G4: not addressed.** [CITED-READ + elementary]

**3.6. G5 / KT6: twists.** Twist ζ at finitely many primes. New poles appear only on Re s = 0, left of the centre. The leading coefficient becomes c₋₂(ω) = c₋₂ Π(1 − ω_p p^{−½})/(1 − p^{−½}), and for real ω the sign survives at every order. **The sign is not saturated at ζ** (contrast: the genus-2 curve's Weil sign fails at first order in 20 of 20 draws). **G5/KT6: FAIL.** [PROVED (elementary); COMPUTED check: `b2_twist.py`, `out/twist.txt`, see §6]

**3.7. KT11: exactness.** e^{−t/2}H = 0.0629·t ± 6·10⁻¹⁴. The margin is uniform and growing, the opposite of Weil's e^{−57L²} saturation. That is consistent only because the criterion is an asymptotic germ, not a positivity on windows. **KT11: violated** in its stated form (a "uniform positive margin" mechanism). [COMPUTED]

---

## 4. Comparison with the obstruction map (Q4)

**4.1. Δ².** Fesenko's analytic adeles (0-cycles, measure, zeta integrals) carry no intersection pairing on graph classes. The geometric adeles carry one: Fesenko 2015 and Osipov–Parshin give an adelic intersection pairing and Riemann–Roch for surfaces **over a field**. Over F_q this does reproduce Weil's sign, by the classical route: adelic RR on C×C, then Grothendieck's Hodge index, then Castelnuovo–Severi (obstruction paper I1, I5). That is FF calibration by the *Weil* route, not by the boundary function. The arithmetic extension is only "expected to provide an adelic interpretation of the Arakelov intersection pairing" (Fesenko 2015, intro). An arithmetic surface is X → Spec Z, the analogue of S → B, not of B ×_k B. Its Hodge index is Faltings–Hriljac, which gives height positivity and Δ² = 0 in the canonical-metric sense (KT7: "Arakelov gives 0"). The square of Spec Z, which the obstruction map needs, does not appear. **No derived Δ².** [CITED-READ + argument; the structural point (base ≠ square) is PROVED in the sense of §2.1]

**4.2. c_∞ and the δ-constant.** In the ζ boundary function (§2.4) the archimedean constant appears in exactly one place: the subleading coefficient
c₋₁ = −c₋₂ · Λ′/Λ(½) = −c₋₂ · (c_∞/2 + ζ′/ζ(½)) = 0,
since c_∞ = ψ(¼) − log π = −5.37218341923 = −2ζ′/ζ(½) (both to 12 digits). This is gate 11's O49 identity, the FE fixed point. It enters as the **vanishing** of a term and carries no sign. For DH, Λ_DH′(½) = 3.7·10⁻²³ ≈ 0, the same structure, so it is DH-blind. Fesenko's 2D theta formula is Poisson summation, applied on each factor. It fixes normalisations exactly as gate 12 found Poisson self-duality fixes c (the torsor is killed by the FE, with no sign). **Fesenko's boundary term sits on the zero side of the explicit formula** (h = Σ over poles = zeros of L(H¹)), plus the pole terms. The archimedean data are weights, not an end term. So it does not supply c_∞ as a derived quantity, and it does not supply the archimedean distribution W_∞ (KT7). [PROVED (Laurent expansion); COMPUTED: `out/boundary_Q.txt`]

**4.3. Where it sits on the map.** Its closest neighbours are the "end terms count zeros, never locate them" row (gate 10) and the RR-square collapse (Lemma B). The 2D structure contributes the fibre/pole terms (the double central pole: H⁰ and H² of P¹), which carry signature data but no RH content. Location is delegated entirely to an assumed one-sided growth of the zero sum.

---

## 5. Kill-test scorecard

| test | result |
|---|---|
| FF calibration (PLAN rule 4) | **FAIL**: accepts FK1, FK5, DH3; rejects G3_F5, G2_F7_rep; FF sign proved only from RH (Fesenko II L.53) |
| KT1 / G1 (derivation) | **FAIL**: collapse (the sign follows from RH; no independent proof; Suzuki: "no idea") |
| KT2 / G2 (positions) | **FAIL**: blind to real off-circle eigenvalues |
| KT3 (effectivity ≠ sign) | FK5 accepted by permanence; c(ν) ≥ 0 holds for all twists (Suzuki §5.1) |
| KT4 / G3 (DH) | asymptotic only (x ≈ 10⁻²⁹⁰), a restatement of the off-line zero |
| KT5 / G4 (band) | not addressed (no form) |
| KT6 / G5 (twists) | **FAIL**: real finite twists keep the sign |
| KT7 (Δ², W_∞) | **FAIL**: no Δ²; c_∞ only as Λ′(½) = 0 |
| KT9 (structural) | ζ as an H¹-factor is excluded (weight lemma), so ζ never reaches the pole slot for a smooth-fibre surface |
| KT11 (exactness) | uniform margin 0.063·t ≫ 10⁻¹³ |

**VERDICT: NO.** Failure point: the sign (∗) is assumed, not derived from 2D adelic geometry. This holds over F_q too, where Fesenko derives it from RH. Even granted, it is a Landau-type GRH criterion for the H¹-factor of a surface over Spec Z. For ζ, which is the H⁰/H² factor, it is vacuous: P¹_Z gives a finite exponential polynomial. Putting ζ into the pole slot (FRS Prop 6.1) is analytic insertion, and the resulting sign passes FF calibration only with RH as input.

## 6. Twist check output (`out/twist.txt`)

The direct contour integral of f_ω at t = 4, 8, 12 gives e^{−t/2}f/t. Its expected limit is c₋₂(ω) + c₋₁(ω)/t, where c₋₁ ≠ 0 once the FE is broken. [COMPUTED]

| twist | c₋₂(ω) | t = 4 | t = 8 | t = 12 | fitted a + b/t from t = 8, 12 |
|---|---|---|---|---|---|
| none | 0.0628620 | 0.0628620 | 0.0628620 | 0.0628620 | — |
| ω₂ = −1 | 0.366387 | 0.212368 | 0.278328 | 0.306684 | a = 0.3634, b = −0.68 |
| ω₂ = ω₃ = −1 | 1.367373 | 0.411425 | 0.744313 | 0.931650 | (slower: larger c₋₁) |
| ω₂ = e^{0.3i} | 0.06964 − 0.04485i | 0.0662 − 0.0221i | 0.0677 − 0.0318i | 0.0683 − 0.0360i | approaching c₋₂(ω) |

The real twists keep a positive, growing boundary function: the sign is not saturated at ζ (KT6 FAIL). A complex twist makes H complex with an asymptotically constant phase, so it is not a first-order sign failure either.

---

## 7. Early warnings from session 23 (added after the lead's message)

**(v) Is Suzuki's criterion equivalent to GRH?** It is equivalent only modulo technical hypotheses, and each direction is proved separately.
- *Sign ⇒ GRH* is proved unconditionally given the real-zero part (L(E,σ) ≠ 0 on (1,2)) and the FE. Sources: Fesenko 2008 §8.4, II Thm 54 + Cor.; FRS Prop 4.11; Suzuki Thm 2, which needs no FE for the half-plane part. The real-zero hypothesis is not a formality: in char p Fesenko calls it as hard as RH. [CITED-READ]
- *GRH ⇒ sign* is proved under extra hypotheses: simple nonreal zeros (or multiplicity below the central one) and Σ|L′(E,ρ)|⁻² = O(T) (Suzuki Thm 1; for ζ, FRS Prop 6.3 with Σ|ζ′(ρ)|⁻¹ ≪ e^{AT}). In char p, Fesenko II Lemma 53 needs RH plus multiplicity dominance. [CITED-READ]
- *The sign without GRH:* nothing in any source read provides it. The surface does not supply it; Fesenko's only supporting argument is the "large boundary ∂T₀ smooths things" heuristic. Suzuki: "the author has no idea". So this is a collapse instance. That is the G1 verdict of §3.2, unchanged.

**(vi) Is the sign carried only by the ζ(s−1) shift?** Yes. Consider the shift family Z_d(s) = Λ(2s)Λ(2s−d)/Λ(s), 0 < d ≤ 1. [PROVED, elementary pole bookkeeping]
- *Poles of Λ(2s):* s = 0 and ½. *Poles of Λ(2s−d):* s = d/2 and (1+d)/2. The denominator cancels s = 0, and s = 1 only when d = 1.
- *For d < 1:* the rightmost pole is the simple pole at (1+d)/2. The FE fails, because s ↦ 1−s sends Λ(2s−d) to Λ(2s+d−1), which pairs with Λ(2s) only if d = 1. By Landau, eventual single sign then only gives "ζ has no zero with β > (1+d)/2". This is exactly gate 4–5's half-plane σ = (1+d)/2 (O11): the sign is the τ_d-type statement and encodes a zero-free half-plane rather than producing one.
- *For d = 1:* the H² pole of Λ(2s−1) at s = ½ coincides with the H⁰ pole of Λ(2s). The other H² pole, at s = 1, cancels against Λ(s). The FE holds, and the result is the double central pole: the c₋₂·t term of §2.4 that carries the sign.
- *Consequence:* the sign is pole-slot data, the d = 1 quantisation of Theorem Q (the integer Tate twist of H²). It is consistent with gate 4 (O16: "ζ enters only through ζ(s)ζ(s−1), the H⁰/H² pole slot"). It carries no RH content; the RH content sits in the zero sum, which the sign does not control (§3.2).
- *Fesenko's own normalisation:* this matches Z_{P¹} = Λ(s)²Λ(2s)²Λ(2s−1)² (§2.2). There the order-4 pole at ½ is 2 (from Λ(2s)²) + 2 (from Λ(2s−1)²), again an H⁰/H² collision at d = 1, with no zero of ζ present at all.
