# WALL-2 / X1: homogeneous dynamics and the empty step

2026-10-14. AI work (flanking track X1), not reviewed by any human mathematician. AI-reviewed by bb
([auditor's tree]/review_wall2_X1/REVIEW_wall2_X1_2026-10-14.md); corrections applied in place, see "Review applied" at
the end. Pre-review copy: `out/homogeneous_prereview.md`.
**conjecture1_proved = False. This is not progress on RH.** Nothing below proves or approaches RH.

Labels: PROVED (argument given here, elementary, same-session), COMPUTED (script path), CITED-READ (primary source
text read this session), CITED-ABS (abstract/metadata only), FROM MEMORY (not checked this session), CONJECTURED,
SPECULATIVE.

## 0. Verdict up front

**NO, with a named obstruction (proposed kill test KT17, the "tempered / unitary-axis ceiling", §6; numbered KT15
in the first draft).** This is not pure analogy:
there are genuine, precise links between RH and homogeneous dynamics. But each one falls into one of three bins:

1. **Fixed periodic orbit with a rate (Zagier, Sarnak, Verjovsky).** The rate is determined by Eisenstein
   resonances, which are the zeros. Each power of y beyond Sarnak's y^{1/2} is equivalent, by Mellin inversion, to a
   zero-free half-plane. This is a collapse (KT1). Spectral theory reaches exactly the tempered rate O(y^{1/2}), the
   closed endpoint of the ladder (regularity of E on the unitary axis Re s = 1/2, which implies ζ(1+it) ≠ 0). The
   spectral gap plays no role: cusp forms have zero closed-horocycle periods.
2. **Equidistribution of arithmetic families (Duke, ELMV, Linnik, Michel–Venkatesh).** These are statements about
   averages over orbits of growing size. EP5 is the value of E at one fixed point, so they never evaluate it and cannot
   separate it from ζ (KT12).
   - Duke's input is subconvexity: Eisenstein Weyl sums are class-group L-functions, and cusp-form Weyl sums are GL2
     central values (Waldspurger).
   - ELMV and Linnik use entropy and no L-functions at all.
3. **Cusp dominance at CM points (Deuring 1933).** This is the one mechanism here that separates h = 1 from h = 2.
   Its triangle-inequality certificate is height-limited, and it degrades as σ → 1/2.
   - The certificate holds for t up to some fraction (0.65–0.96, no constant) of 2π·(minimum height of the CM orbit).
   - Points that carry ζ as a factor (h = 1) stop at |D| = 163, where t < 34.37 at σ = 0.51 and 30.4 at σ = 0.501.
   - For class-group orbits the box is small in every case computed (D = −20: 2.34). The "< 2π by Duke" cap is a GAP.
   (§3; float values, with the corrected continuum numbers from the review.)

The wall (density zero ⇒ empty) does not become "a specific orbit is generic" in any formulation where a rigidity or
subconvexity theorem bites. Genericity theorems output time averages, i.e. frequencies. Frequencies give density, and
the density half is already PROVED (WALL-1).

## 1. Known links between RH and homogeneous dynamics (Q1)

Setting: X = PSL_2(Z)\PSL_2(R) with Haar probability m; the horocycle flow h_t; m_y is the probability measure on the
closed horocycle {x + iy : 0 ≤ x < 1} of period 1/y.

**1.1 Dani.** The h_t-ergodic measures are the m_y (y > 0) and m, and m_y → m weak-* as y → 0.
[CITED-READ, as stated in Verjovsky arXiv:1711.03593, p. 2; Dani's paper itself not read.]

**1.2 Zagier (1981, Bombay proceedings), Sarnak (CPAM 34, 1981).** For f ∈ C_c^∞(X):

- m_y(f) = m(f) + o(y^{1/2}) unconditionally.
- The error can be made o(y^{3/4−ε}) for every ε > 0 **iff RH**.
- Sarnak extends this to non-uniform lattices. For general cofinite Γ the extra terms y^{1−s_j} come from the
  **residual** spectrum (poles of the Eisenstein series in (1/2, 1)), not from exceptional cusp forms, whose constant
  terms vanish.
- Zagier's own form (p. 279–280, read by bb): C(F;y) = κ + O(y^{1−Θ/2−ε}) for F ∈ C², with Θ = sup Re ρ. The converse
  is stated for characteristic functions.

[CITED-READ: statement as quoted in Verjovsky 1711.03593, Intro and "Theorem (Zagier)" p. 11, and in Estala-Arias
1908.03658 §1. Zagier 1981 was read in full by the reviewer, not by this session. Sarnak's extension is FROM MEMORY.]

Mechanism [CITED-READ in Verjovsky's Appendix A; the bookkeeping below is PROVED]:

- The Mellin transform of y ↦ m_y(f) is G_f(s) = ⟨E(·,s), f⟩ (Rankin–Selberg unfolding). It is holomorphic in
  Re s > 1/2 except for the pole at s = 1 with residue m(f).
- With E = E*/ξ(2s), G_f has poles at s = ρ/2.
- Mellin inversion gives m_y(f) − m(f) = O(y^{1−a/2−ε}) with a = sup Re ρ.

So, for every δ ∈ (0, 1/4]:

> (horocycle rate O(y^{1/2+δ−ε}) for every ε > 0, for all f ∈ C_c^∞)  ⇔  ζ(s) ≠ 0 for Re s > 1 − 2δ.

[PROVED, given the CITED-READ Mellin formula.] The two directions:

- **⇒ (rate ⇒ zero-free):** a single f with ⟨f, E*(·,ρ/2)⟩ ≠ 0 detects ρ. Such an f exists, because E*(·,ρ/2) ≢ 0:
  its constant term contains ξ(ρ−1)y^{1−ρ/2}, and ξ(ρ−1) ≠ 0.
- **⇐ (zero-free ⇒ rate):** this also needs polynomial bounds for 1/ζ(2s) on vertical lines strictly inside the
  zero-free half-plane (Borel–Carathéodory / three circles, as in Titchmarsh §14.2). That costs the ε, which therefore
  must stay.
- f must be smooth (Zagier: C²) for the rapid decay in t; for indicators only the converse is available.

A zero β contributes y^{1−β/2}, so RH ⇔ y^{3/4}, and 3/4 cannot be exceeded (Hardy's zeros on the line).

So **the quasi-RH rung ladder of track F2 is the ladder of horocycle equidistribution exponents** (δ ∈ (0, 1/4]), with
δ = 1/4 being RH.

- The δ = 0 instance is vacuous (ζ ≠ 0 on Re s > 1).
- The PNT edge ζ(1+it) ≠ 0 is the **closed endpoint**: exact O(y^{1/2}) with no ε, i.e. E(·,s) regular with controlled
  growth on the unitary axis Re s = 1/2.
- Selberg's spectral theory gives that regularity in general (|φ| = 1 there), and for SL_2(Z) it *implies*
  ζ(1+it) ≠ 0.
- Every δ > 0 is a resonance-free strip of width δ to the left of Re s = 1/2.

**1.3 Verjovsky (Kodai Math. J. 17 (1994) 596–608; Pitman RN 285 (1993)).**

- With m_q(f) = Σ_n q φ(n) f(q^{1/2} n) (Euler φ), m_q(f) = m(f) + O(q^{1/2} log q), and RH ⇔ the error is o(q^{3/4−ε})
  for all f ∈ C_c^2(R_+).
- For characteristic functions of boxes the exponent 1/2 is optimal (Theorem 3.22). This does not disprove RH,
  because χ_U is not continuous.
- There is an F continuous of bounded support whose exponent 1/2 is optimal iff zeros approach Re s = 1.

[CITED-READ via 1711.03593 Thm 3.18–3.22 and 1908.03658 §1. The Kodai paper itself was not read.]

The Mellin transform involves Σ φ(n) n^{−s} = ζ(s−1)/ζ(s). Collapse.

**1.4 Newer.**

- Estala-Arias (arXiv 1908.03658; Integers 23 (2023) A6) does the same for Dedekind ζ_K and the Selberg class.
  [CITED-READ abstract and intro.]
- Cacciatori–Cardella (JHEP 2010, arXiv 1007.3717) uses unipotent averages on Sp(2g,Z) and string amplitudes.
  [CITED-ABS.]
- Romero–Verjovsky (arXiv 1710.07890) covers Bianchi orbifolds. [CITED-ABS, title only.]
- Strömbergsson (Duke 2004) gives uniform y^{1/2}-type rates. [FROM MEMORY.]
- Sarnak–Ubis (horocycle at prime times) and Venkatesh (sparse equidistribution, Annals 2010) are PNT- and
  subconvexity-type, not RH-type. [FROM MEMORY.]
- Bourgain–Sarnak–Ziegler (Möbius disjointness for horocycle flows) gives density, not a rate. [FROM MEMORY.]

**1.5 Lagarias–Suzuki (J. Number Theory 118 (2006)).**

- The constant term a_0(y,s) = ξ(2s)y^s + ξ(2s−1)y^{1−s} (the closed-horocycle period of E*) has all zeros on
  Re s = 1/2 for y ≥ 1 (two real exceptions if y > 4πe^{−γ}).
- I(T,s), the truncation integrals over {y ≥ T}, satisfy RH for T ≥ 1 and fail it for T < 1.
- One of the proofs uses the Maass–Selberg relations (their Lemma 1).

[CITED-READ: abstract, Thms 1–2, §1 remarks.] This is a homogeneous period that satisfies RH. It is in the paper's B11
category: the sign comes from Maass–Selberg contractivity of φ, which is blind to where ζ's zeros are.
[The B11 classification is CONJECTURED. That the same proof works for other cofinite Γ is CONJECTURED, not checked.]

It also explains the Deuring-box failures in §3.3. On σ = 1/2 the constant term has zeros, so at σ slightly above 1/2
it has sharp dips.

**1.6 Selberg zeta and the Gauss map (Mayer; Lewis–Zagier; Efrat).**

- Z_Γ(s) for PSL_2(Z) is a Fredholm determinant of Mayer's transfer operator L_s for the Gauss map: zeros of Z ↔
  eigenvalue ±1 of L_s. [CITED-READ: Zagier, "New points of view on the Selberg zeta function", §2.]
- Z_{PSL_2(Z)} also vanishes at the scattering poles s = ρ/2. [FROM MEMORY: Hejhal vol. 2, Venkov.]
- So RH ⇔ L_s has no eigenvalue ±1 for 1/4 < Re s < 1/2, beyond the finitely described exceptions.
  [CONJECTURED as stated; it follows from the FROM MEMORY item.]
- This is a collapse (determinant zeros = resonances).
- The known transfer-operator spectral bounds act only near the edge:
  - Dolgopyat-type bounds (Baladi–Vallée for the Gauss map) hold in a strip |Re s − 1| < α_0.
  - Fractal-uncertainty essential gaps (Bourgain–Dyatlov) need a porous limit set, but a finite-area surface has the
    full circle as its limit set.

  [FROM MEMORY.] This is KT13 again.

**Collapse classification (KT1).**

| item | collapses? |
|---|---|
| Zagier/Sarnak rate beyond y^{1/2} | yes |
| Verjovsky rate | yes |
| Estala-Arias rate | yes |
| Cacciatori–Cardella rate | yes |
| Mayer eigenvalue ±1 | yes |
| Sarnak y^{1/2} | no, but zero-blind past the closed endpoint |
| Lagarias–Suzuki | no, but zero-blind (B11) |
| Dani | no; qualitative, PNT-strength |

## 2. Can the empty step become "a specific orbit is generic"? (Q2)

**2.1 The Bohr/Kronecker reading is the wrong one.** [PROVED, elementary]

- The flow τ ↦ (p^{−iτ})_p on T^∞ is uniquely ergodic, so *every* point is generic for *every continuous* observable.
- The relevant observable, the random Euler product Φ_σ(X) = Π(1 − X_p p^{−s})^{−1} on the strip, is defined only
  μ-a.e., and it is undefined (divergent) at every point of the Kronecker orbit of 1 when σ < 1. This is the corrected
  point in WALL-1 B's review.
- ζ(s+iτ) is the analytic continuation along a null orbit, not Φ evaluated on it.
- Bagchi's limit theorem says the pushforward is generic. RH says ζ ∈ supp(law of Φ) (Voronin support:
  nonvanishing functions or 0), i.e. "the point lies in the support of the measure it is generic for".
- Homogeneous rigidity (Ratner: orbit closure = supp of the generic measure) is trivially true on T^∞ and does not
  transfer through a discontinuous Φ.

So in the Bohr reading the specificity is a question of **self-recurrence** (support membership of the analytic
continuation; Bagchi 1981: RH ⇔ strong recurrence ⇔ ζ ∈ supp, the support being the nonvanishing functions ∪ {0}), not
a genericity question. ("Regularity", used in the first draft, was the wrong word.)

**2.2 Formulations in genuine homogeneous spaces** (space / flow / point / observable / tool / where it stops):

| # | space | flow / acting group | the "point" | observable | known tool | stops at |
|---|---|---|---|---|---|---|
| A | PSL_2(Z)\PSL_2(R) | horocycle h_t | closed horocycle of period 1/y | f ∈ C_c^∞ | tempered (Eisenstein continuous) spectrum, Sarnak/Strömbergsson | O(y^{1/2}), the closed endpoint; any δ > 0 is ⇔ quasi-RH (collapse) |
| B | PSL_2(Z)\H | Hecke/torus (A or compact torus) orbits | CM orbit of discriminant D | Weyl sums of u_j (GL2 central values, Waldspurger) and of E(·,1/2+it) (class-group L) | Duke (Iwaniec half-integral weight bound = subconvexity in D); ELMV/Linnik (entropy, no L-functions) | equidistribution of growing orbits; never evaluates the fixed point EP5 (KT12) |
| C | PSL_2(Z)\H | none (cusp geometry) | single CM point high in the cusp | E(·,s) itself, unbounded | Fourier expansion at ∞ (Deuring) | triangle-inequality certificate to t ≈ (0.65–0.96)·2π·Im z at σ = 0.51, shrinking as σ → 1/2; h = 1 points end at |D| = 163 |
| D | Gauss map on (0,1) | transfer operator L_s | – | eigenvalue ±1 in 1/4 < Re s < 1/2 | Dolgopyat / Baladi–Vallée | near Re s = 1 only |

**2.3 Why genericity cannot do the empty step.** [PROVED, elementary; the observation, not a theorem about all
mechanisms]

- Any equidistribution theorem with error term R(T), applied to an indicator of "ζ near zero in a disc at σ > 1/2",
  gives #{τ ≤ T : event} ≤ μ(event)·T + R(T).
- μ(event) = 0 is Bagchi plus Voronin support; it is already known.
- So the output is N(σ,T) ≪ R(T): a density statement, which is the half that is already PROVED.
- To reach "empty", R(T) < 1 would be needed, which no equidistribution theorem gives. The alternative is a statement
  about resonances beyond the tempered axis, which is row A's collapse.

## 3. Kill test: EP5, class number, and where ζ sits in E(z,s) (Q3)

**3.1 Where ζ sits.** Normalisation: E(z,s) = Σ_{Γ∞\Γ} Im(γz)^s,
E = y^s + φ(s)y^{1−s} + (2√y/ξ(2s)) Σ_{n≠0} |n|^{s−1/2} σ_{1−2s}(|n|) K_{s−1/2}(2π|n|y) e(nx).

| place | object | ζ's role | zero-sensitive? |
|---|---|---|---|
| normaliser / resonances | 1/ξ(2s); poles of E at s = ρ/2 | denominator; same for every z | yes: this is Zagier's horocycle rate |
| constant term (closed-horocycle period) | φ(s) = ξ(2s−1)/ξ(2s) | ratio | blind (B11; Lagarias–Suzuki) |
| CM value, h(D) = 1, D fundamental | E(z_D,s) = (√|D|/2)^s ζ(s)L(s,χ_D)/ζ(2s) | numerator factor | yes: Deuring |
| CM value, h(D) = 2 (D = −20) | E(i√5,s) = 5^{s/2} EP5/(2ζ(2s)); E((1+i√5)/2,s) = 5^{s/2} EPQ2/(2ζ(2s)) | ζ·L(χ_−20) is only one of two summands | no |
| CM orbit sum (any h) | Σ_Q E(z_Q,s) = (√|D|/2)^s ζ(s)L(s,χ_D)/ζ(2s) (D < −4) | numerator factor | Duke regime |

[COMPUTED: `X1/deuring_box.py validate` → `out/validate.json`, with relative errors 1e-8 (lattice truncation) for the
EP5/EPQ2 identities at s = 3. |E|/|C| ≤ 2e-12 at four known EP5/EPQ2 zeros from wall1/C/out. The h = 1 (D = −163) and
orbit (D = −20) identities hold to 2e-21 and 2e-16 (`out/validate_hecke.txt`). The divergent-geodesic Hecke L-function
of E, ζ(s+w−1/2)ζ(s−w+1/2), is FROM MEMORY and not used. bb re-derived the identities independently (SOUND). For the
4 non-maximal h = 1 orders (−12, −16, −27, −28) the formula picks up Euler factors at the conductor.]

**3.2 Does Duke-type equidistribution know class number?** Only as a normaliser.

- For the **Eisenstein** test function, the Weyl sum over the full orbit is always the single Euler product
  ζ_K = ζ·L(χ_D), whatever h is.
- For Maass cusp forms u_j the Weyl sums are GL2-type central values,
  |Σ_Q u_j(z_Q)|² ∝ L(1/2,u_j)L(1/2,u_j⊗χ_D) (Waldspurger / Katok–Sarnak).
- Duke bounded these with Iwaniec's half-integral-weight coefficient bound (subconvexity in D), and needs
  h(D) ≫ |D|^{1/2−ε} (Siegel, ineffective). [FROM MEMORY]
- ELMV and Linnik use the entropy method (with a split-prime condition) and no L-functions. Their output is
  equidistribution, not a size bound.
- Sub-orbits (cosets of H ≤ Cl(D) of small index; ELMV, Enseign. Math. 2012; Aka–Einsiedler 1403.2016, CITED-ABS):
  for Eisenstein observables the Weyl sum is a sum of [Cl:H] L-functions L_K(s,ψ), each bounded separately.
  [FROM MEMORY]
- A single point (index h) is not in the equidistribution regime at all. So these methods **never evaluate** EP5, and
  they do not separate h = 1 from h = 2.
- The single-point fact that does apply is the t-aspect sup-norm bound for E(z, 1/2+it). It is subconvex and uniform
  on compacta, and it holds for EP5 and ζ·L(χ_D) alike. [FROM MEMORY, via bb]

**3.3 Deuring's mechanism does separate, and is height-limited.**

- Deuring 1933: RH false ⇒ h(D) ≥ 2 for |D| large; equivalently, infinitely many h = 1 would imply RH. Mordell and
  Heilbronn 1934 strengthened this to h(D) → ∞. [CITED-ABS: Stopple, Notices AMS 2006, and search abstracts; the
  originals were not read.]
- The proof is the dominance of the constant term y^s at a point high in the cusp.

Made quantitative here:

> **Certificate.** If |y^s + φ(s)y^{1−s}| > Σ_{n≠0} |Fourier term n| at s, then E(z,s) ≠ 0. For an orbit, sum both
> sides over the orbit.

**Grid values (first draft; superseded).** `X1/deuring_box.py all 60` and `X1/orbit_box.py` used a t-grid of step
0.25/0.5 (COMPUTED), and `X1/arb_box.py all` used the same grid in Arb balls. These are **grid-sampled values, NOT a
certified t-interval**. With no derivative bound they miss failures between grid points; this is the same defect class
as `arb_dh.winding_number`. The grid tables are kept only in `out/homogeneous_prereview.md` and `out/box_all.log`,
`out/orbit_box*.log`, `out/arb_all.log`.

**Corrected values (continuum, float; from bb's dip-resolved r4/r3 scripts).** The following are first failures of
the certificate. They are failures of the certificate, not zeros.

| point (σ = 0.51) | 2π·Im z | first failure | ratio to 2π·Im z |
|---|---|---|---|
| (−1+i√163)/2, h = 1 | 40.11 | **34.372** (a dip; further dips fail at 34.98, 35.83) | 0.86 |
| (−1+i√67)/2, h = 1 | 25.72 | **20.264** | 0.79 |
| (−1+i√43)/2, h = 1 | 20.60 | **15.264** | 0.74 |
| i, h = 1 | 6.28 | ≈ 6.02 | 0.96 |
| i√5 (EP5 point) | 14.05 | **9.190** | 0.65 |
| (1+i√5)/2 (EPQ2 point) | 7.02 | ≈ 5.82 | 0.83 |
| orbit D = −20 | 7.02 | **2.335** | 0.33 |

σ-dependence (bb r4):

| σ | 0.501 | 0.51 | 0.55 | 0.7 |
|---|---|---|---|---|
| D−163 point | 30.43 | 34.37 | 37.52 | none up to 43.1 |
| EP5 point | 7.12 | 9.19 | 10.63 | 13.25 |

[Values are bb's, float. I spot-checked two of them with my own `parts()` at σ = 0.51 (COMPUTED): D−163 at t = 34.372
gives |C| = 0.1789 < B = 0.2498, and EP5 at t = 9.190 gives |C| = 0.0316 < B = 0.0568. Other orbit values from my grid
runs (−56, −148, −231, −403, −1155) are grid-only and are not re-resolved; treat them as upper estimates.]

**Mechanism of failure near the line (corrected).** On σ = 1/2 the constant term y^s + φ(s)y^{1−s} has zeros
(Lagarias–Suzuki, y ≥ 1), and φ(1/2) = −1. So at σ = 1/2 + η, |C| has dips of depth ∝ η, spaced ≈ π/log y and only
~0.02–0.05 wide.

- The certificate fails where B(t), which is exponentially small but nonzero, first exceeds the dip depth.
- Hence box(σ) ≈ 2πy − O(log(1/(σ − 1/2))), which shrinks as σ → 1/2.
- The K-Bessel turning point t ≈ 2πy is only an upper envelope.
- The first draft's claims that "the box reaches the line" and "0.93·2π·Im z" are withdrawn. The certificate never
  reaches Re s = 1/2 at any fixed height where the tail is nonzero (KT13 is not passed).

**The fakes' zeros (trust class arb: telperion.arb_fakes, segment-enclosed rigorous winding).** Outputs in
`out/arb_zeros.json` and `out/arb_slivers.json` (`X1/arb_slivers.py`).

- Exactly one zero in [0.932, 0.934] × [15.667, 15.669] (EP5), and exactly one in [2.078, 2.081] × [7.628, 7.630]
  (EPQ2). bb reproduced both by Newton refinement: 0.932969697… + 15.668249531…i and 2.079414104… + 7.628867587…i.
- EP5 has no zeros in [0.51, 3] × [1/2, 15.6] or in the sliver [0.51, 3] × [15.6, 15.667]. In [0.51, 3] × [−1/2, 1/2]
  the winding is −1, which is the simple pole at s = 1, so there are no zeros. There are none for Re s ≥ 3.
- EPQ2: the same holds, with [0.51, 3] × [1/2, 7.6], the sliver [7.6, 7.628], the strip [−1/2, 1/2] (winding −1), and
  Re s ≥ 3.
- **So 0.93297 + 15.66825i (EP5) and 2.07941 + 7.62887i (EPQ2) are Arb-certified (via telperion.arb_fakes from the unpushed branch wall2/telperion-fakes, [Arda checkout]; not yet on main) as the lowest zeros with σ ≥ 0.51**
  (by conjugate symmetry, in |t| as well). Nothing is certified in 1/2 < σ < 0.51. EPQ2's lowest zero with σ ≥ 0.51
  lies in the half-plane of absolute convergence. Its lowest known zero with 0.51 ≤ σ < 1 is higher (0.862 + 41.767i;
  float, wall1/C data, not certified as lowest).

Findings:

- **Correct on the fakes.** The EP5 box (9.19 at σ = 0.51) is below its lowest zero with σ ≥ 0.51 (15.668), and the EPQ2 box
  (5.82) is below 7.629. The certificate never covers a known zero. [float + arb as above] The first draft's remark
  "the first off-line zero sits just above 2π·Im z" is withdrawn as unsupported.
- **Caps.**
  - Single points carry ζ as a factor only when h = 1, and Heegner–Baker–Stark gives |D| ≤ 163 (9 fundamental
    discriminants, 13 orders). So the largest single-point box is t < 34.37 at σ = 0.51, and 30.4 at σ = 0.501. All
    zeros of ζ there are numerically known to be on the line, so nothing new is certified. [HBS FROM MEMORY; SOUND per
    review]
  - For orbit sums the box is small in every computed case (D = −20: 2.34 on the continuum). "Box < 2π for large |D|
    by Duke" is a **GAP**. Duke gives a positive proportion of low points, but not that their summed Fourier bound beats
    the oscillating sum of constant terms. A counting estimate would be needed. [CONJECTURED]
  - Both caps are properties of the **triangle-inequality certificate**, not of E. They say nothing about whether a
    smarter certificate could do better.

**KT12 verdict for this mechanism.** It separates h = 1 from h = 2 only in the trivial sense that it certifies whatever
E(z,·) is evaluated, in a box below 2π·Im z. ζ-specificity comes from the class-number-one points, of which there are
13 discriminants. [CONJECTURED as a reading]

The claim that ζ divides E(z,·) only at h = 1 CM points (and not at transcendental z) is CONJECTURED; nothing was
checked for non-CM z.

## 4. KT14 (DMV) and FF fakes in homogeneous form (Q4)

- **Beurling/DMV.** No homogeneous realisation is known to me, and none is expected. [FROM MEMORY / SPECULATIVE]
  - Euler products arise in homogeneous dynamics from Hecke operators, which act richly only for arithmetic Γ
    (Margulis's commensurator criterion).
  - Beurling integers carry no such commensurator.
  - Non-arithmetic cofinite Γ (e.g. Hecke triangle groups) have a scattering function φ_Γ = a generalized Dirichlet
    series over lower-left matrix entries. It has a functional equation but **neither an Euler product nor
    integrality**, so it is nearer a DMV-without-Euler-product corner than DH (which keeps integrality).
    [FROM MEMORY, via bb]
  - The relevant dividing line for Selberg-type spectral questions is **congruence vs non-congruence**, not
    arithmetic vs non-arithmetic. Non-congruence finite-index subgroups of SL_2(Z) are arithmetic but can have
    arbitrarily small λ1. [FROM MEMORY, via bb]
  - Exceptional cuspidal eigenvalues do not affect closed-horocycle rates at all, because cuspidal constant terms
    vanish.
- **FF.** Arithmetic tree lattices GL_2(F_q[C − ∞]) acting on Bruhat–Tits trees have Eisenstein series whose
  scattering involves ζ_C, so the tree analogue of Zagier's horocycle rate ⇔ RH for ζ_C. That is true, but by Weil,
  through geometry, not dynamics. [FROM MEMORY / CONJECTURED as stated]
- **FK5** is not ζ_C of any curve, so it cannot occur as the scattering function of an arithmetic tree lattice.
  [CONJECTURED]
- **What this implies.**
  - A homogeneous mechanism **cannot be stated** for DMV or FK5: they are inexpressible, and **KT14 gives no
    information**. (The first draft said "passes vacuously"; KT14 can only refute.) This shows only that the
    mechanism consumes integrality (and, over F_q, a curve) as input. It is not evidence that it uses them to get a
    sign.
  - The live fakes in this setting are therefore:
    - (i) EP5/EPQ2, which live in the same space, Γ and E;
    - (ii) for the horocycle-rate form, cofinite lattices whose **scattering resonances** approach Re s = 1/2. For
      example, Phillips–Sarnak deformations of Γ_0(N) turn embedded eigenvalues into resonances at Re s = 1/2 − cε²,
      giving horocycle rates arbitrarily close to y^{1/2}. Tools that use only spectral data are uniform across these
      lattices, so they are refuted. This is the proposed KT17(a) calibration. [FROM MEMORY, unverified]
  - Over F_q, where RH is true, the homogeneous formulation still gets its sign from Weil, which is consistent with the
    paper's B12 reading.

## 5. What is and is not established

- Established:
  - a precise dictionary horocycle exponent y^{1/2+δ−ε} ⇔ ζ ≠ 0 on Re s > 1 − 2δ (§1.2; SOUND per review);
  - the Bohr-reading correction (§2.1; it is Bagchi's theorem);
  - a float description of the Deuring cusp-dominance certificate, its dip mechanism, and the h = 1 cap (§3.3);
  - Arb-certified (via telperion.arb_fakes from the unpushed branch wall2/telperion-fakes, [Arda checkout]; not yet on main) lowest zeros of EP5 and EPQ2 with σ ≥ 0.51 (nothing certified in 1/2 < σ < 0.51).
- Not established:
  - anything about zeros of ζ beyond what is numerically known;
  - any claim about non-congruence or non-arithmetic Γ;
  - the orbit-sum cap (a GAP);
  - any certified t-interval for the Deuring certificate (only grid values were computed here).
- Second-hand items are marked. The Zagier and Sarnak 1981 originals, Deuring 1933, Duke 1988 and ELMV were not read.

## 6. Proposed kill test KT17: the tempered / unitary-axis ceiling (for v1.2, the user's call)

> A homogeneous-dynamics candidate must say what it extracts **beyond the tempered (unitary-axis) spectrum**.
> (a) Rates for a fixed closed horocycle obtained from spectral theory, mixing or effective unipotent rigidity reach
> exactly O(y^{1/2}), the closed endpoint (E regular on Re s = 1/2, which implies ζ(1+it) ≠ 0). Each power
> O(y^{1/2+δ−ε}) for all ε > 0 is equivalent, by Rankin–Selberg and Mellin, to ζ ≠ 0 on Re s > 1 − 2δ: collapse onto the
> quasi-RH ladder. Calibration: Phillips–Sarnak-type lattices whose scattering resonances approach Re s = 1/2 refute any
> tool that does not use congruence (Hecke) structure. [FROM MEMORY]
> (b) Equidistribution of arithmetic families (Duke via subconvexity; ELMV/Linnik via entropy) concerns growing orbits
> and never evaluates the fixed point EP5 (KT12).
> (c) The triangle-inequality cusp-dominance certificate holds only below 2π·(minimum height of the orbit), and its box
> shrinks as σ → 1/2. For single ζ-carrying points it is capped by class number one (|D| ≤ 163; t < 34.37 at
> σ = 0.51); for orbits it is small in all computed cases (the general cap is a GAP).
> *Killed:* Zagier/Sarnak/Verjovsky/Estala-Arias rates (collapse); Duke/ELMV/Linnik (EP5 never evaluated); Deuring's
> certificate (bounded); Lagarias–Suzuki constant-term RH (B11, blind); Mayer transfer-operator spectral bounds (edge
> only, KT13).

## Trust classes used here

- **COMPUTED:** mpmath at 25 digits (`deuring_box.py`, `orbit_box.py`).
- **arb:** `telperion.arb_fakes` (via telperion.arb_fakes from the unpushed branch wall2/telperion-fakes, [Arda checkout]; not yet on main) (zeros and zero-free boxes of EP5/EPQ2, including the slivers; `arb_slivers.py`).
- `arb_box.py` gives **grid-sampled Arb values, NOT a certified interval**. Its rounding bug (`pre` used abs_upper)
  is fixed to abs_lower. The rerun is unchanged at grid points.
- **No KERNEL claims.**
- The Hecke CM-value identities in §3.1 are classical. Their numerical checks are COMPUTED only.
- Telperion docs and examples contain no prior Eisenstein, Maass–Selberg or horocycle work. A grep found only passing
  mentions in `docs/SEXTIC_ORIGIN_READING_2026-10-11.md` and `docs/research/RH_ROUTES_RESEARCH_2026-09-16.json`.

## Files

- `X1/arb_box.py`: grid-sampled Arb re-check (not an interval certificate).
- `X1/arb_slivers.py`: closes the sliver gaps.
- `out/arb_all.*`, `out/arb_zeros.*`, `out/arb_slivers.*`.
- `out/homogeneous_prereview.md`: the version before the review.

- `X1/deuring_box.py`: single-point boxes and validation.
- `X1/orbit_box.py`: class-group orbit boxes.
- `X1/out/`: `validate.json`, `validate_hecke.txt`, `box_all.log`/`.json`, `orbit_box.log`/`.json`,
  `orbit_box2.log`, `orbit_box_h2high.json`.

## Sources

- Verjovsky, *Arithmetic, geometry and dynamics in the unit tangent bundle of the modular orbifold*, arXiv:1711.03593
  (read: Intro, §1, Thms 3.18–3.22, Appendix A).
- Estala-Arias, arXiv:1908.03658 (read: abstract, §1).
- Lagarias–Suzuki, arXiv:math/0412039 (read: §1, Thms 1–2).
- Zagier, *New points of view on the Selberg zeta function* (read: §§1–2, end).
- Cacciatori–Cardella, arXiv:1007.3717 (abstract).
- Aka–Einsiedler, arXiv:1403.2016 (abstract).
- Stopple, Notices AMS 53(8) 2006, and search summaries (Deuring/Mordell/Heilbronn statements only).

## Review applied (2026-10-14)

Review: [auditor's tree]/review_wall2_X1/REVIEW_wall2_X1_2026-10-14.md. It is an AI review by session bb, not a human
referee, and bb read Zagier 1981 in full. The NO verdict stands. Changes, in place:

1. **§1.2 dictionary (SOUND).**
   - The ⇐/⇒ labels were swapped and are now fixed. The zero-free ⇒ rate direction needs 1/ζ(2s) growth bounds, so the
     ε is kept, including in KT17.
   - "Dynamics stops at y^{1/2}, the spectral gap" was overstated. y^{1/2} is the tempered rate and the closed endpoint;
     the δ = 0 rung is vacuous; cusp forms contribute nothing.
   - Sarnak's y^{1−s_j} terms are residual spectrum.
   - The kill test is renamed KT17, "tempered / unitary-axis ceiling".
2. **§0, §2.2, §3.2 (Duke/ELMV/Linnik).**
   - EP5-blindness is kept, with the correct reason: these results concern growing orbits and EP5 is a fixed point.
   - Cusp-form Weyl sums are GL2 central values (Waldspurger).
   - ELMV and Linnik use entropy, not L-functions.
3. **§3.3 Deuring box.**
   - The identities are SOUND.
   - All box numbers are replaced by bb's continuum values (D−163 34.37, EP5 9.19, EPQ2 5.82, D−20 orbit 2.34; D−163
     30.4 at σ = 0.501). Two of them are spot-checked by me.
   - The "0.93" constant, "box reaches the line" and "first off-line zero just above 2π·Im z" are withdrawn.
   - The dip mechanism (Lagarias–Suzuki zeros of the constant term) is added.
   - arb_box.py is relabelled grid-sampled, not certified, and its abs_upper → abs_lower bug is fixed.
   - The slivers below the lowest zeros with σ ≥ 0.51, and the t < 1/2 strip, are closed with arb_fakes
     (`arb_slivers.py`).
   - The HBS cap is kept; the "< 2π by Duke" orbit cap is now marked a GAP.
   - The caps are attributed to the triangle-inequality certificate, not to E.
4. **§4.**
   - "Pass vacuously" is replaced by "inexpressible, KT14 no information".
   - The arithmetic/non-arithmetic framing is replaced by congruence vs non-congruence.
   - Cuspidal exceptional zeros do not affect horocycle rates.
   - The non-arithmetic scattering function lacks integrality as well as an Euler product.
   - Phillips–Sarnak resonances are added as a possible KT17 calibration (FROM MEMORY, unverified).
5. **§2.1 Bohr reading (SOUND).** It is Bagchi's theorem, and "regularity" is replaced by "self-recurrence / support
   membership".

Not changed: the NO verdict, §1.3–1.6 (apart from labels), and §2.3.

**Record notes (lead, after the audit spot-check of arb_slivers; X1 CLOSED).**

- (a) Every "Arb-certified" claim here rests on telperion.arb_fakes from the unpushed branch wall2/telperion-fakes
  ([Arda checkout]). It is not yet on main.
- (b) "Lowest zero" always means lowest with σ ≥ 0.51. Nothing is certified in 1/2 < σ < 0.51.
- (c) Rerun after the pole guard (arb_fakes at 72470dd5f on wall2/telperion-fakes): `arb_slivers.py` now passes
  `poles=[(1, 0)]` for the two low strips, and `out/arb_slivers.json` was regenerated with track T's venv against the
  current branch code. Results are unchanged:
  - EP5 and EPQ2 low strips [0.51,3]×[−1/2,1/2]: winding −1 (the declared simple pole), so 0 zeros;
  - slivers [0.51,3]×[15.6,15.667] (EP5) and [0.51,3]×[7.6,7.628] (EPQ2): winding 0.
