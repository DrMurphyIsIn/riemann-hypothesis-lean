# WALL-2 track F2: the rung ladder between density zero and RH

2026-10-14. Frontal track F2 of WALL-2 (see `../PLAN.md`). This is research documentation, not progress on RH.
**conjecture1_proved = False.** Same-session AI work, not yet reviewed. Nothing here is promoted until bb reviews it.

Labels: PROVED (argument given here, elementary or classical-in-sketch, said which), COMPUTED (script path),
CITED-READ (read in the source text; file in `refs/` or in `../../wall1/A/refs/`), CITED-ABS (abstract, search
summary or secondary source only), FROM MEMORY, CITED-PROJECT (a result recorded in the project registry/memory and
not re-read by this track), CONJECTURED, SPECULATIVE.

Sources this track read or fetched:

| source | what | how read |
|---|---|---|
| `../../wall1/A/refs/2409.10051` | Broucke 2024, zero density for Beurling ζ, §6.2 on DMV | CITED-READ (§1, §6.1–6.2) |
| `../../wall1/A/refs/bombieri_clay`, `1204.6297`, `1811.01613`, `1511.06824`, `matsumoto_survey`, `1910.08274` | as in WALL-1 A | via WALL-1 A and bb's review |
| `refs/1901.06596` | Newman–Wu, *Constants of de Bruijn–Newman type* (survey, 2019): de Bruijn Thms 7–8, KKL Thm 14 | CITED-READ (§2.3–2.7) |
| expdb blueprint, zero-density chapter (teorth.github.io/expdb) | Thms 11.12, 11.13, 11.14, 11.21, 11.22, 11.35, Lemma 11.2 | CITED-ABS (read through a web summariser; one of its table claims was wrong, see §1.3) |
| arXiv:2608.13637 (Alpöge–Furman, Aug 2026) | ≥ 2/3 of zeros simple and on the line, unconditional | CITED-ABS (abstract) |
| Bombieri, *Remarks on Weil's quadratic functional I* (Rend. Lincei 2000) | negative index of Weil's form | CITED-ABS (search summary only) |
| Backlund 1918–19 / Titchmarsh §13.5 | LH ⇔ local count o(log T) | CITED-ABS (search summaries) + FROM MEMORY |
| Telperion registry `telperion/missions/{rh,anduril,mirrormere}/nodes/*.toml`, examples/{zeta_zero_localization,oai_qrh_bridge,liu_dbn_bridge,dbn,bagchi_recurrence} | kernel-checked rungs (§2, Telperion column) | read directly (toml titles, theorem fields, Lean statement headers); no Lean run |
| `../X3/ominimal.md` | Bohr dichotomy, KT15, Gonek converse, Padgett–Speissegger | read §2.3, §3.2, §6 |
| project memory: openai/math family 003; Liu arXiv:2610.12234 | ζ ≠ 0 for Re s > θ0 = (1507 − 2√921)/1653 ≈ 0.874957 | CITED-PROJECT (kernel-checked and replayed in this project; human refereeing status unknown to me) |

Script: `f2_ff_fakes.py` → `out/f2_ff_fakes.txt`. The harness in `../H/` was not needed.


> **Provenance tag † (added 2026-10-14 at the lead's request).** Every use of θ0 ≈ 0.874957 or of 7/8 as the
> upper end of a proved range is marked †.
> - **†7/8:** openai/math family 003 (adc7f124), an **unrefereed manuscript**. Lean `qrh_seven_eighths`
>   [RH_zeta_zero_free_seven_eighths], re-exported at OpenAI's pin (Lean v4.34.1, Mathlib d13f23b), which is a
>   different pin from the campaign environment. Registry: proved, closure_clean, granted, nanoda Comparator
>   record, judged, independent read-back.
> - **†θ0 = 0.874957:** Liu arXiv:2610.12234, an **unrefereed preprint**. Lean `liu_zeta_zero_free`
>   [RH_zeta_zero_free_liu], Liu's code materialised at pin 7d10420, same pin as †7/8, which it depends on.
>   Granted, nanoda Comparator record, judged, independent read-back.
> - "Kernel-checked" certifies the Lean statement about Mathlib's `riemannZeta`, not the papers.
> - **Without them, the classical unconditional boundary is Re s < 1** (only zero-free regions shrinking to
>   σ = 1, such as dlVP and Vinogradov–Korobov). Every "proved for σ > θ0" below then becomes "open for every
>   σ < 1", and the HT window (3/4, θ0] becomes **(3/4, 1)**. HT(3/4) as a target depends on neither.

---

## 0. Summary

1. **Minimal failed rungs of each fake.** Rungs are only *preordered* by known implications, so a fake can fail
   several incomparable rungs that are minimal. For each such rung below, every known proof for ζ uses an
   ingredient the fake lacks. That is necessarily so: a proof using only the fake's ingredients would transfer
   to the fake. So this is a map of where each fake fails, not a structural law. The converse ("some ζ-proof
   uses a missing ingredient ⇒ the fake fails") is false: DMV satisfies the 4(1−α)/(3−2α)-type density whose
   classical ζ-proof uses integrality (review §1.1).
   - **EP5, EPQ2, DH** have two incomparable minimal failed rungs:
     - **Z0: ζ ≠ 0 on Re s > 1.** They have zeros at σ* ≈ 1.134 / 1.120. The ζ-proof is the absolutely
       convergent Euler product, which they lack.
     - **C1: o(T).** The ζ-proof is the μ-mollifier, i.e. (R), which they lack.
     PLAN's "first rung EP5 violates" is therefore Z0.
   - **FK5** (no (F)) fails C1 = o(T) at σ < 0.799. The ζ-proof uses the mean-value theorem over separated
     frequencies.
   - **DMV** (no integrality, no FE; (F) only with θ > 1/2) satisfies o(T), Broucke's power saving and the
     dlVP region. Its minimal failed rungs are:
     - **Z2** (Littlewood zero-free region) and **Z3d** (Vinogradov–Korobov density near σ = 1). Every known
       ζ-proof uses integrality (exponential sums over n ∈ N), and no FE route is known. These rungs need no
       normalisation.
     - **Normalised convexity**, μ(σ) ≤ (1−σ)/2 in Broucke's normalisation. DMV's growth exponent is exactly
       1 − σ_ζ (Broucke §6.2), so it breaks convexity and therefore every subconvexity bound. ζ's convexity
       bound has two independent proofs: FE + Phragmén–Lindelöf, and integrality alone (Euler–Maclaurin +
       van der Corput). DMV lacks both. So **in the growth chain, DMV's failure does not tell the FE apart from
       integrality.**
     - Lindelöf is failed but is not minimal.
     - "Integrality, not the FE, is what DMV first forces" therefore holds only for the zero-free/near-1 chain
       (Z2, Z3d). Growth rungs inherit the DMV normalisation convention, since DMV has no FE.
2. **Weakest rungs, relative to Euler product + (R) + (F).**
   - Known to follow (DMV satisfies them): O(T), o(T), Broucke's power saving, dlVP.
   - *Known not* to follow (DMV violates them, for (F) with θ > 1/2): normalised convexity, Littlewood region,
     VK-type near-1 density, Lindelöf, N ≪ T^ε, and everything above.
   - **The weakest rung *not known* to follow, and not refuted by DMV:** a normalised density exponent better
     than Broucke's 4(1−σ)/(3−2σ), for instance Ingham's 3(1−σ)/(2−σ), up to normalised DH. Broucke asks this
     question explicitly; the review confirms the DMV "?" entries cannot be resolved from Broucke or Révész.
   - Caveat: DMV exists only for θ > 1/2. For Beurling systems with N(x) = Ax + O(x^θ), θ ≤ 1/2, no
     counterexample to any rung is known (Q1′ in §5).
3. **KT14 is necessary, never sufficient.** It can refute a mechanism; it cannot certify one.
   - The conjunction "Selberg density ∧ Vinogradov–Korobov zero-free region" is PROVED for ζ and violated by
     every fake in the polygon (each conjunct kills a different subset). So "strictly weaker than RH, violated
     by every fake, not known ⇔ RH" is met by a theorem.
   - Moving to mechanisms does not escape this. The *proof* of that conjunction is itself a mechanism (μ-mollifier,
     (F), Euler product, Vinogradov integrality), and it passes KT14: it fails for every fake that lacks one of
     its ingredients.
   - What does have bite is requirement (iv): **one statement killing every fake at a single σ.** At a fixed
     σ ∈ (3/4, 0.799), VK-type density kills DMV only for θ > 0.96, so the conjunction does not kill all five
     fakes there. (PLAN already states KT14 for mechanisms; §5's "KT14 amendment" is a restatement.)
4. **Best frontal target (§4): the Halász–Turán window** (review: SOUND)

   > **HT(σ0):** N(σ,T) ≪_ε T^ε for every σ > σ0, with σ0 = 3/4.

   - Unconditionally, under classical results only, the open window is **(3/4, 1)**. Given the project's
     kernel-checked half-planes it narrows to **(3/4, 7/8]†7/8** or **(3/4, 0.874957]†θ0**. HT(3/4) as a
     *target* depends on neither tag; only the location of the window's right end does.
   - It is implied by Lindelöf (Halász–Turán 1969, J. Number Theory 1, 121–137, CITED-ABS; expdb Thm 11.12),
     so it is at most as hard as LH and is not RH in disguise unless LH is.
   - It is violated by every polygon fake at the statement level: EP5, EPQ2 and DH have ≍ T zeros in strips;
     FK5 has β = 0.799 > 3/4; DMV has Ω(T^{2λ(1−α)}) at every fixed α > θ. Any single σ ∈ (3/4, 0.799) kills
     all five at once.
   - The known route LH + (R) + (F) ⇒ HT(3/4) stops each fake at a named step: DMV at the LH input; FK5 at the
     large-values (F) step; EP5/DH at the detector (R) step **conditionally on GLH for their components** (only
     then do they satisfy LH, so unconditionally one can only say they fail (R)).
   - Caveat: FF fakes with β ≤ 3/4 exist and satisfy HT(3/4) (COMPUTED, confirmed by bb: q = 8, a = 6 gives
     β = 2/3 exactly; q = 11 gives 0.638; q = 13 gives 0.681; q = 9 gives 0.759 > 3/4). Only ∀σ > 1/2
     statements kill the whole FF family. The ∀σ version, N(σ,T) ≪ T^ε for all σ > 1/2, kills everything, but
     no implication from LH or anything else weaker than RH is known for it.
5. **"Finitely many off-line zeros" (§3).**
   - It is equivalent to a prime-number formula with finitely many explicit corrections (PROVED), and to
     Ξ ∈ Laguerre–Pólya up to a polynomial factor (PROVED, sketch).
   - Weil's form: F_fin ⇒ finite negative index (at most the number of off-line pairs) is SOUND (Weyl inertia).
     The converse is Bombieri-type and plausible (Bombieri 2000, CITED-ABS) but **not proved here**. So this is
     an implication, not an equivalence.
   - It implies LH via Backlund (PROVED, given Backlund).
   - The ∀σ form is exactly de Bruijn's "property 2" hypothesis. Ki–Kim–Lee proved the heat-flow conclusion
     *unconditionally* for every λ > 0 (CITED-READ, Newman–Wu Thm 14). If KKL's mechanism also applies to EP5
     and DHf (SPECULATIVE), heat-flow finiteness is fake-blind and carries no ζ-specific information.
   - Nothing weaker than RH is known to imply it.
   - The only known "one zero ⇒ ≫ T" mechanism is Bohr almost periodicity, which works only where F is
     uniformly almost periodic (σ > 1 for ζ, where there are no zeros). Inside the strip the amplifier is
     strong recurrence, which is ⇔ RH (Bagchi).
   - **Calibration object (wording per the auditor's spot-check; FROM MEMORY, standard).** Selberg zeta functions are a calibration object with an Euler-type product (over primitive geodesics, with factors Π_k(1 − e^{−(s+k)ℓ}), not a standard degree-1 product), a functional equation, and finitely many off-line zeros, which are REAL and lie in (1/2, 1): the exceptional eigenvalues. Whether they satisfy Broucke's (R)/(F) is UNVERIFIED.
     - The dividing line is **congruence vs non-congruence**, not arithmetic vs non-arithmetic. Selberg's
       eigenvalue (1/4) conjecture, that congruence subgroups have no exceptional eigenvalues, is open. For
       non-congruence groups, including non-congruence arithmetic ones, small λ1 can occur (FROM MEMORY; the
       point is from the X1 review). Randol: surfaces with as many exceptional eigenvalues as you like.
     - Relative to ζ they lack **integrality of the frequencies** (geodesic lengths, not log n) and have
       different **growth/order** (order 2).
     - The defensible "no calibration" claim is narrower: no Dirichlet series over n ∈ N with an Euler product
       and an FE is known to have finitely many but a nonzero number of off-line zeros.
   - **X3's question answered (§3).** "One off-line zero ⇒ ≫ T off-line zeros *in a fixed half-plane
     σ ≥ 1/2 + δ*" is already RH-equivalent, given the proved density theorem.
     - Known recurrence (universality) holds unconditionally on zero-free compacta, and is silent exactly on
       discs around a hypothetical zero.
     - So the rung does **not** collapse on present knowledge. Collapsing it needs an amplifier that yields
       infinitely many, o(T), off-line zeros staying in some σ ≥ 1/2 + δ, and none is known.
     - KT15: reconciled wording in §3.
6. **Telperion (labels per review §6).**
   - **KERNEL-GOVERNED** (granted, Comparator-recorded, independent read-back): 7/8, θ0, Λ ≥ 0,
     Λ ≤ 0.2811857, Λ ≤ 9/32.
   - **KERNEL-SELF-ATTESTED** (granted, but no independent read-back): RH to height 1000 and 8000 (both kernel-checked and hypothesis-free,
     no independent read-back; h8000 is Lean-kernel only and does not depend on Arb winding counts).
   - **dlVP region:** `status = "proved"` only, with `closure_clean = false`, no grant, no Comparator record,
     and an unverified read-back. It is not counted as kernel-certified here.
   - **ARB:** AllZeros_h100 (Arb winding counts as hypotheses; under soundness audit; not to be called rigorous).
   - Nothing on any N(σ,T) count rung. Details are in the §2 column.

---

## 1. The rungs: statements, implications, status for ζ

Notation as in WALL-1 A: N(σ,T) = #{ρ = β+iγ : β > σ, 0 < γ ≤ T}. A(σ) is the density exponent
(N(σ,T) ≪ T^{A(σ)(1−σ)+o(1)}; expdb Def. 11.1).

**DMV normalisation.** DMV systems live on (θ, 1) with natural line c = (1+θ)/2. I compare density rungs after
mapping 1 − σ_ζ = (1−α)/(1−θ), which sends ζ's line 1/2 to c and 1 to 1; this is Broucke's normalisation
(N ≪ T^{c1(α)(1−α)/(1−θ)}). Zero-free regions near σ = 1 need no normalisation.

### 1.1 Count chain (each statement "for every fixed σ > 1/2")

**C0. N(σ,T) = O(T).** Bohr–Landau 1914. PROVED for ζ (CITED-READ, Bombieri Clay l.297).
- It is ζ-blind: Littlewood's lemma, Jensen and a mean square give it for any finite-order Dirichlet series with
  a(1) ≠ 0 and a finite mean square on σ > 1/2 (WALL-1 A §2.1, PROVED there).

**C1. N(σ,T) = o(T).** PROVED for ζ (Bohr–Landau mollifier; Carlson 1920 gives T^{4σ(1−σ)+ε}).
- Ingredients: (R), the coefficients of 1/F ≪ n^ε; (F), separated frequencies; second moments of F and F′.
  No Euler product as such and no FE are needed (Broucke Thm 1.3, CITED-READ).

**C2. Power saving.**
- Selberg 1946: N ≪ T^{1−(σ−1/2)/4} log T (CITED-READ via Simonič).
- Ingham: A(σ) ≤ 3/(2−σ) (expdb Thm 11.14).
- Guth–Maynard: A ≤ 30/13 (WALL-1 A, CITED-ABS).

PROVED for ζ. Ingham's exponent uses the fourth moment of ζ on the line, i.e. the approximate FE plus
divisor-sum mean values (integrality) (FROM MEMORY). Ingham's conditional form is A(σ) ≤ 2 + 4μ(1/2)
(expdb Thm 11.13).

**C3. Density hypothesis DH: A(σ) ≤ 2, i.e. N ≪ T^{2(1−σ)+ε}.** OPEN for ζ.
- Known for σ > 25/32 (Bourgain; expdb Thm 11.21).
- I found no better threshold. The expdb summariser asserted "DH for σ ≥ 3/4", but that contradicts its own
  quoted bounds, since 15/(3+5σ) ≤ 2 needs σ ≥ 0.9 and Thm 11.22 reaches exactly 2 at σ = 25/32. I discard
  the assertion.
- LH ⇒ DH (expdb Thm 11.12; Ingham 1937).
- The proof uses a zero detector (mollifier, (R)), mean values / large values ((F)) and the LH input.

**C4. Lindelöf LH: ζ(1/2+it) ≪ t^ε.**
- Backlund: **LH ⇔ for every σ > 1/2, N(σ,T+1) − N(σ,T) = o(log T)** (CITED-ABS via search summaries;
  Titchmarsh §13.5, FROM MEMORY). This puts LH on the count ladder as a *local* statement.
- RH ⇒ LH (Littlewood).
- LH ⇒ DH, and LH ⇒ A(σ) ≤ 0 (i.e. N ≪ T^ε) for 3/4 < σ ≤ 1 (expdb Thm 11.12; Halász–Turán 1969 for the
  T^ε part, FROM MEMORY as to authorship).
- OPEN for ζ.
- Ingredients of every known subconvexity bound: integrality (Weyl / van der Corput / Vinogradov / decoupling
  sums over n ∈ N). In modern bounds the approximate FE is also used.

**C5. Z_ε: N(σ,T) ≪ T^ε for every σ > 1/2.** OPEN.
- It implies DH trivially.
- It is not known to imply LH: a global T^ε bound does not control the local o(log T).
- It is implied by RH, and on σ > 3/4 by LH.
- **PROVED for σ > θ0 ≈ 0.874957†** as a corollary of quasi-RH (N = 0 there; CITED-PROJECT). Classically
  it is open for every σ < 1.

**C6. N(σ,T) = O(log T).** OPEN. I know of no literature on it (FROM MEMORY: none).
- It implies C5.
- It does not obviously imply LH.

**C6′. N(σ,T) = o(log T) for every σ > 1/2.** It implies LH. PROVED, given Backlund: the local count is at
most the global one.

**C7. F_all: for every σ > 1/2, only finitely many zeros have β > σ.**
- It implies C6′, hence LH, hence DH, and it implies C5.
- In Ξ-language (z with s = 1/2 + iz) it reads: for every ε > 0, all but finitely many zeros satisfy
  |Im z| ≤ ε. **This is verbatim the hypothesis of de Bruijn's "property 2" of a strong universal factor**
  (refs/1901.06596 §2.3, CITED-READ).

**C8. F_fin: finitely many zeros off the line.** It implies C7. See §3.

**C9. RH.**

### 1.2 Zero-free chain

**Z1. de la Vallée Poussin: no zeros in σ > 1 − c/log(|t|+2).** PROVED for ζ.
- Ingredients: Euler product with log-coefficients ≥ 0 (the 3 + 4cos + cos2 inequality), plus a growth bound
  near σ = 1. No FE and no integrality beyond N(x) = Ax + O(x^θ), θ < 1.
- It holds for Beurling systems with such N (FROM MEMORY, Diamond–Zhang book). DMV shows it is optimal there:
  DMV has zeros on σ = 1 − a/log(|t|+2), and "no better remainder than the de la Vallée-Poussin remainder can
  be obtained" (Broucke §6.2, CITED-READ).

**Z2. Littlewood 1922: σ > 1 − c log log t / log t.** More weakly: **σ > 1 − ψ(t)/log t for some ψ → ∞.**
PROVED for ζ.
- Ingredients: a Weyl–Hardy–Littlewood bound for ζ near σ = 1, by Weyl differencing over n ∈ N (integrality).
  (FROM MEMORY.)

**Z3. Vinogradov–Korobov: σ > 1 − c (log t)^{−2/3}(log log t)^{−1/3}.** PROVED.
- Ingredients: Euler product plus Vinogradov's mean value theorem (integrality).
- Companion density near σ = 1: A(σ) ≪ (1−σ)^{1/2}, i.e. N ≪ T^{C(1−σ)^{3/2}+o(1)} (Montgomery; Ford; Pintz,
  expdb Thm 11.35). Call this rung **Z3d**.

**Z4. Quasi-RH QRH(θ): no zeros with β > θ, for a fixed θ < 1.**
- **PROVED† for θ = θ0 = (1507 − 2√921)/1653 ≈ 0.874957** (CITED-PROJECT; 7/8 unrefereed, 0.874957 an
  unrefereed preprint). Classically, QRH(θ) is open for every θ < 1. The chain is openai/math family
  003 (θ = 7/8) and Liu arXiv:2610.12234. It is kernel-checked against Mathlib's `riemannZeta`, replayed with
  nanoda in this project, and on Arda main (#662, #692, #698).
- Ingredients per the project's reading: Möbius (Euler product), Poisson summation over Z, Gauss sums,
  Hasse–Davenport, Patterson's cubic theta coefficients, and a sextic large sieve. That is integrality and
  arithmetic of Z[ω], plus a reflection that plays the role of the FE.
- The project's NO-GO: θ0 is the exact optimum of that architecture (memory: sextic bottleneck, strip survey).
- Consequences:
  - Z4 at θ trivially gives C5–C7 for σ > θ.
  - **QRH(θ) ⇒ μ(σ) = 0 for every σ > θ.** PROVED in sketch: Littlewood's argument (Titchmarsh §14.2) with
    1/2 replaced by θ. log ζ is analytic in σ > θ; Borel–Carathéodory on circles centred at 2+it gives
    log ζ ≪ log t on σ ≥ θ + δ; Hadamard's three circles between that and σ = 1 + η gives
    log ζ ≪ (log t)^{a(σ)} with a(σ) < 1.
  - So, given θ0†, **Lindelöf holds on σ > 0.874957†**. Classically, μ(σ) = 0 is known only for σ ≥ 1. This is a classical deduction from a
    new theorem and should be checked by bb. It does not touch the open window σ ≤ θ0.
- "∃σ < 1 with finitely many zeros beyond σ" ⇔ "∃θ < 1 with QRH(θ)".
- **Note: Manzur–Noor–Quintero's Q(α) and quasi-RH(α)** (open item from X2, `../X2/polydisc.md` §4.3, §5.3).
  - **The statement.** Q(α): E(s) = 1/s lies in the closed span of G_k(s) = (k^{−s} − k^{−1})ζ(s)/s, k ≥ 2, in
    H²(C_α). I read MNQ (arXiv 2606.16097, X2's copy `../X2/refs/zfhp2606.txt`; CITED-READ).
  - **Known: Q(α) ⇒ QRH(α)** for every α ≥ 1/2. This is MNQ Prop. 3.1: point evaluations are continuous in an
    RKHS, and every G_k vanishes at a zero of ζ. Also known: Q(α) holds for every α > 1 (MNQ Thm 3.1,
    Cor. 3.1), and Q(1/2) ⇔ RH (Bagchi 2006, as quoted by MNQ Thm 2.2).
  - **Open: QRH(α) ⇒ Q(α), for 1/2 < α ≤ 1.** MNQ do not claim the converse, and treat 1/2 ≤ α ≤ 1 as beyond
    their methods.
    - The sister paper Ghosh–Kremnitzer–Noor–Santos (Adv. Math. 455 (2024), arXiv 2206.00434) proves the
      H^p analogue (1 ∈ closed span of {h_k} in H^p ⇒ ζ ≠ 0 on Re s > 1/p, 1 < p ≤ 2). It states: "It is
      unclear whether the converse of Theorem 4.8 holds". CITED-ABS (read via a web summariser of the arXiv
      HTML).
    - The one classical *equivalence* of this type is Beurling 1955: for 1 < p < ∞, ζ ≠ 0 on Re s > 1/p ⇔
      density of the Nyman family in L^p(0,1). As quoted by GKNS, CITED-ABS; the primary was not read. It uses
      the *uncountable* dilation family and unweighted L^p, which is not a Hilbert space for α = 1/p > 1/2.
    - MNQ's space is different. By Paley–Wiener, H²(C_α) ≅ L²((0,1), x^{2α−1}dx) via f(s) = ∫_0^1 x^{s−1}g(x)dx
      (PROVED, sketch). So Q(α) is a *weighted-L², countable-family* (Báez-Duarte-type) closure condition.
    - Bagchi's RH ⇒ Q(1/2) direction, and Báez-Duarte's countable refinement, use estimates for 1/ζ on the
      line, which come from RH itself (FROM MEMORY). Whether the same argument runs at α > 1/2 with only
      QRH(α) as input was not checked here. That is the content of the open question.
  - **Verdict: OPEN, and not answerable from what I have read.** If the converse holds, Q(α) is just a
    reformulation of the QRH(α) rung. If it fails, Q(α) is a rung strictly above QRH(α).
  - **One consequence worth recording.** If the converse held, the kernel-checked QRH(θ0)† would give Q(α) for
    every α > θ0 ≈ 0.875†. That would put MNQ's numerically probed range α ∈ [0.90, 0.99] inside a proved
    region, although MNQ describe it as "far beyond all currently known zero-free regions". So their
    numerics there would be a consistency check, not evidence. This is conditional on the open converse.
  - KT14 (X2's note): the α > 1 proof route works equally for DMV wherever its Dirichlet series lies in ℋ².
    So Q(α) for α ≤ 1 cannot follow from that route alone.
  - Telperion: none.
 PROVED, trivially: take the max of the
  finite set.

### 1.3 Side rungs (proportions, simplicity, correlation)

- **P1. A positive proportion of zeros lies on the line** (Selberg; Levinson 1/3; Conrey 2/5; PRZZ 5/12).
  PROVED.
- **P2. ≥ 2/3 of zeros are simple and on the line, ≥ 5/6 distinct, unconditionally** (Alpöge–Furman 2026,
  CITED-ABS).
  - Their mechanism is a finite compression of Weil's form, with Sylvester inertia absorbing the off-line
    pairs. That is the density rung read in Weil language: off-line pairs are o(rank) (SPECULATIVE reading
    of an abstract).
- **P3. 100% on the line, N_0(T) ~ N(T).** OPEN. It is neither implied by density nor known to imply any
  count rung.
- **P4. Simple zeros; pair correlation (Montgomery).**
  - PCC presupposes RH, since it is stated for real ordinates.
  - Simplicity is independent of RH in both directions as far as is known (FROM MEMORY).
  - These are *proportional* or *fine-scale* statements. Bombieri–Hejhal (GRH for the components plus a
    spacing hypothesis): almost all zeros of DH-type combinations are simple and on the line (CITED-READ via
    Lee, in WALL-1 A).
  - **So P1–P4 are fake-blind (conditionally) and not on the density→RH ladder.** Absolute counts separate;
    proportions do not (WALL-1 A §1.2 reached the same conclusion).

### 1.4 Hasse diagram (→ = implies; known implications only)

```
RH ──► F_fin ──► F_all ──► C6′ (o(log T)) ──► LH ──► DH ──► C2 ──► C1 (o(T)) ──► C0 (O(T))
                   │                            │                      ▲
                   └──► C6 (O(log T)) ──► C5 (T^ε, all σ) ──► DH        │
                                                │ (σ>3/4 part)          │
                                         LH ──► HT(3/4)                 │
RH ──► QRH(θ) for every θ ──► QRH(θ0) [PROVED†] ──► μ=0 on σ>θ0;  Z_ε on σ>θ0
QRH(θ0) ──► Z3 (VK) ──► Z2 (Littlewood) ──► Z1 (dlVP)            Z3 ──► Z3d (near-1 density) ──► C1 near 1
```

Not known, and worth stating:
- C5 ⇒ LH;
- LH ⇒ C5 on (1/2, 3/4];
- DH ⇒ LH (false in the fake world: EP5 has LH conjecturally and fails DH, so any proof of DH ⇒ LH would
  have to be ζ-specific; also not known for ζ);
- anything strictly weaker than RH ⇒ F_fin.

---

## 2. The table

Columns (d): EP = EP5/EPQ2 (Epstein, h = 2); DHf = the Davenport–Heilbronn fake; DMV (normalised, θ > 1/2);
FK5 (q = 5, P = 1 − 5T + 5T², β = 0.799); curve = true curves over F_q. T = true, F = false, ? = unknown,
(c) = conditional.

FF fact used throughout (WALL-1 A §3; PROVED there): zeros are t-periodic, so a zero with β > σ contributes
≍ T to N(σ,T). Every "∀σ > 1/2" count rung therefore collapses in FF to RH, and every FF fake violates all of
them.

The Telperion column (added at the lead's request, 2026-10-14) gives the trust class of what the Telperion
registry holds for that rung, from `telperion/missions/*/nodes/*.toml`, which I read
directly; I did not run `telperion mission status`.
Labels revised after bb's review (§6 there), which checked the registry at origin/main 43797a7c7:
- **KERNEL-GOVERNED**: `status = "proved"`, closure_clean, granted, Comparator-recorded, independent
  read-back. Only five nodes qualify: 7/8, θ0, Λ ≥ 0, Λ ≤ 0.2811857, Λ ≤ 9/32.
- **KERNEL-SELF-ATTESTED**: `status = "proved"` and kernel-checked, but missing a grant and/or an independent
  read-back. Each row says which is missing. This is all that "KERNEL" meant in the first version of this column.
- **PROVED-STATUS ONLY**: `status = "proved"` with `closure_clean = false`, no grant, no Comparator record and
  an unverified read-back. Not counted as kernel-certified here.
- **ARB**: a kernel theorem that carries Arb-certified hypotheses. Not to be called rigorous.
- **none**: nothing on the rung itself.

Node ids are in brackets.

| rung | ζ status | EP | DHf | DMV | FK5 | curve | ζ-proof ingredients (e) | Telperion status |
|---|---|---|---|---|---|---|---|---|
| Z0 ζ ≠ 0 on Re s > 1 | PROVED | **F** (σ* ≈ 1.134) | **F** (σ* ≈ 1.120) | T | T | T | absolutely convergent Euler product | Mathlib `riemannZeta_ne_zero_of_one_le_re` (used inside the dlVP artifact); not a registry node |
| C0 O(T) | PROVED | T (sharp) | T (sharp) | T | T | T | none specific | none on N(σ,T). Only the total count: KERNEL-SELF-ATTESTED (no grant) `RvMBridge2.rvm_unconditional` [RH_rvm_unconditional], N(T) = (T/2π)log(T/2π) − T/2π + O(log T); KERNEL-SELF-ATTESTED (no grant) `RvMBridge23.local_count_sum` [RH_local_count_sum] |
| C1 o(T) | PROVED | **F** (Lee Thm 1.3) | **F** (Kaczorowski–Kulas, CITED-ABS) | T (Broucke Thm 1.2) | **F** | T (Weil) | (R)+(F)+moments | none |
| C2 Broucke-strength power saving, normalised 4(1−σ)/(3−2σ) | PROVED (stronger) | F | F | T (Broucke) | F | T | (R)+(F) | none |
| C2′ Ingham-strength 3(1−σ)/(2−σ), normalised | PROVED | F | F | **?** (DMV's Ω gives only c1 ≥ 1) | F | T | + 4th moment: approx. FE + integrality | none |
| G1 normalised convexity μ(σ) ≤ (1−σ)/2 | PROVED | T (it has an FE) | T | **F** (growth exponent exactly 1 − σ_ζ, Broucke §6.2) | T | T | **two proofs**: FE + Phragmén–Lindelöf, or integrality alone (Euler–Maclaurin + van der Corput) | none |
| C3 DH | open; σ > 25/32 | F | F | ? normalised; F unnormalised (λ > 1) | F | T | LH or large values + (R)+(F) | none |
| C4 LH | open | T(c) (GLH for components; unknown unconditionally) | T(c) (likewise) | **F** (Broucke §6.2: ζ_DMV(σ+it) = Ω(\|t\|^{(1−σ)/(1−θ)−ε}); proof omitted there as "routine") | T (bounded on vertical lines; PROVED) | T | open for ζ, so no proof to attribute; subconvexity bounds use integrality, modern ones also the approximate FE. **DMV's failure here is not minimal** (it already fails G1) | none. Related but not LH: KERNEL-SELF-ATTESTED (no grant) Backlund S(T) = O(log T) under segment nonvanishing [RH_backlund_s_log] |
| HT(3/4): T^ε on σ > 3/4 | open on (3/4, θ0†]; classically open on (3/4, 1) | F | F | F (Ω(T^{2λ(1−α)}), any α > θ; CITED-READ) | F (0.799 > 3/4) | T | LH + (R) + (F) (known route; EP/DH stop at (R) only conditionally on GLH) | the σ > θ0 part follows in one line from KERNEL-GOVERNED `liu_zeta_zero_free` (N = 0); not itself registered |
| C5 T^ε, all σ | open; PROVED σ > θ0† (classically open for all σ < 1) | F | F | F | F | T | unknown | as above for σ > θ0; none below |
| C6 O(log T) / C6′ o(log T) | open | F | F | F | F | T | unknown | none |
| C7 F_all / C8 F_fin | open | F | F | F | F | T | unknown; §3 | none. Finite-height input: KERNEL-SELF-ATTESTED (no read-back) `AllZerosKernel_h1000.all_nontrivial_zeros_up_to_height_1000` [AND_ladder_h1000_kernel] (hypothesis-free, granted, nanoda, no independent read-back); KERNEL-SELF-ATTESTED (no read-back) `Arb4_Compose_h8000.ladder_h8000_of_bands` [AND_ladder_h8000_kernel] (granted, Lean kernel only, no second kernel, read-back self-attested; Arb-generated certificates checked in the kernel, so it does not depend on Arb winding counts); ARB `AllZeros_h100.all_nontrivial_zeros_up_to_height_100` (examples/zeta_zero_localization, not a registry node; Arb winding counts as hypotheses, under soundness audit; not rigorous). So any off-line zero has \|γ\| > 8000, at KERNEL-SELF-ATTESTED strength |
| Z1 dlVP | PROVED | F (zeros in σ > 1; σ* ≈ 1.134, COMPUTED by bb) | F (σ* ≈ 1.120) | T (optimal) | T | T | Euler product, log-coeff ≥ 0, growth | PROVED-STATUS ONLY `ZeroFreeBridge.riemannZeta_ne_zero_region` [RH_dlvp_zero_free_region]: ζ ≠ 0 for \|γ\| ≥ 55/16, β > 1 − dlvpRateC/log\|γ\|, dlvpRateC ≥ 9/1369088. `closure_clean = false`, no grant, no Comparator record, read-back unverified (kernel-proved only on its v4.32 home island's CI). Also KERNEL-SELF-ATTESTED (no grant) `dlvp_zeta_region_rate_effective` [RH_dlvp_region_effective] (multiplicity-hypothesis form), and the weaker [RH_zero_free_polylog], [RH_zero_free_gamma5] (KERNEL-SELF-ATTESTED (no grant)). Used in `ZetaZeroConfinement` (examples/zeta_zero_localization; not a registry node) |
| Z2 Littlewood ψ(t)/log t | PROVED | F | F | **F** | T | T | + Weyl sums over Z (integrality) | none |
| Z3 VK / Z3d near-1 density | PROVED | F | F | **F** (Z3d: linear-in-(1−α) Ω beats (1−α)^{3/2}) | T | T | + Vinogradov MVT (integrality) | none |
| Z4 QRH(θ0 ≈ 0.875) | PROVED† (CITED-PROJECT; 7/8 = openai/math, unrefereed; θ0 = Liu, unrefereed preprint). Classical unconditional boundary: Re s < 1 only | F | F | F | **T** | T | Möbius, Poisson/Gauss/cubic theta (integrality), reflection | **KERNEL-GOVERNED** `qrh_seven_eighths` [RH_zeta_zero_free_seven_eighths], †7/8, proof entirely OpenAI's (unrefereed manuscript), re-exported at OpenAI's pin v4.34.1/d13f23b, a different pin from the campaign environment (examples/oai_qrh_bridge). **KERNEL-GOVERNED** `liu_zeta_zero_free` [RH_zeta_zero_free_liu], †θ0 (Liu, unrefereed preprint; examples/liu_dbn_bridge; code materialised at pin 7d10420) |
| consequence: μ(σ) = 0 on σ > θ0† | PROVED in sketch here, given Z4† (§1.2) | F | F | F | T | T | Littlewood's Borel–Carathéodory argument on top of Z4 | none (a candidate node; the registry has KERNEL-SELF-ATTESTED (no grant) [RH_borel_caratheodory_deriv] and [RH_zeta_log_bound] as possible bricks, unchecked) |
| heat flow (dBN) | Λ ∈ [0, 0.2811857] PROVED | — | — | — | — | — | Rodgers–Tao / Dobner; de Bruijn + QRH | **KERNEL-GOVERNED** `dbn_newman` [RH_dbn_newman] (Λ ≥ 0); `dbn_real_zeros_ge_2811857` [RH_dbn_real_zeros_ge_2811857] (Λ ≤ 0.2811857, examples/liu_dbn_bridge); `dbn_real_zeros_of_qrh_unconditional` [RH_dbn_real_zeros_nine_thirtyseconds] (Λ ≤ 9/32). Status-proved, governance not checked here: `dbn_debruijn_real_zeros` [RH_dbn_debruijn_real_zeros] (Λ ≤ 1/2), `dbn_rh_iff_H0_real_zeros` [RH_dbn_rh_iff_H0_real_zeros] (RH ⇔ H_0 real-rooted), examples/dbn. KKL finiteness (§3): none |
| QRH(θ), θ < 0.799 | open | F | F | F | F | T | unknown | none |
| P1–P4 (proportions, simple, PCC) | P1, P2 PROVED | T(c) (Bombieri–Hejhal; Rezvyakova, CITED-ABS) | T(c) | ? | n.a. | n.a. | fake-blind | none |
| Weil form (§3 item 2) | RH ⇔ positivity | — | — | — | — | — | explicit formula | KERNEL-SELF-ATTESTED (no grant) `RvMBridge9.zeta_comb_membership_iff_rh` [RH_weil_criterion_iff] (an equivalence only); for the safe direction, `DefectDictionary.PairDecomp.defect_le_offline_pairs` (listed in AxiomGuardDefect.lean; a finite-compression linear-algebra lemma about Hermitian Gram blocks, not Weil's form for ζ; ungranted) |

**Telperion summary.**
- Fully governed are only the top half-planes (†7/8, †θ0) and the heat-flow bounds (Λ ≥ 0, Λ ≤ 0.2811857,
  Λ ≤ 9/32). Finite height (≤ 1000, ≤ 8000) is kernel-checked but has no independent read-back. The bottom
  zero-free rung (dlVP) has proved status only, with an unclean closure and no grant.
- It certifies **no** count rung C0–C8 in N(σ,T) form.
- The cheapest new nodes the ladder suggests are one-line corollaries of `liu_zeta_zero_free`: N(σ,T) = 0, hence
  C5–C7, for σ > θ0†. Next would be the μ = 0 consequence. Neither is progress on RH.

Notes on the table.
- EP/DHf "F" at C1 and below is CITED (Lee 2012 Thm 1.3 by name; DH via Kaczorowski–Kulas / Nakamura–Pańkowski,
  second-hand). Anything stronger than C1 inherits the F.
- DMV at C3: unnormalised DH is violated, since DMV's Ω(T^{2λ(1−α)}) holds with λ arbitrarily close to
  1/(2(1−θ)) > 1. Normalised DH is c1 = 2 in Broucke's units; DMV gives only c1 ≥ 1, and Broucke asks
  whether c1 > 1 or ≥ 2 is possible (CITED-READ). So it is open.
- FK5 and the FF family (COMPUTED, `out/f2_ff_fakes.txt`). Genus-1 fakes P = 1 − aT + qT² with the smallest
  integer a > 2√q have non-negative integer place counts (checked for d ≤ 60; for larger d this is automatic,
  since |α| < q). Their off-line abscissae:

  | q | 5 (FK5) | 7 | 11 | 101 | 1009 | 100003 |
  |---|---|---|---|---|---|---|
  | β | 0.799 | 0.763 | 0.638 | 0.565 | 0.518 | 0.504 |

  For q = 2, 3, 4 the smallest such a is q+1, a degenerate case (zero at β = 1 cancels the pole). So **for
  every θ > 1/2 some FF fake satisfies QRH(θ) and HT(θ)**. Only ∀σ statements kill the whole FF family.

---

## 3. Question 3: "finitely many off-line zeros"

**Equivalent forms, and one implication.**
1. **Prime-number formula with finite corrections.** F_fin ⇔ ψ(x) = x − Σ_{j≤J} x^{ρ_j}/ρ_j + O(x^{1/2+ε})
   for a finite list of ρ_j. PROVED (standard).
   - (⇒) is von Koch's argument applied to the on-line zeros.
   - (⇐) by Mellin: −ζ′/ζ − s/(s−1) + Σ_j s/(s−ρ_j) is then analytic on Re s > 1/2, and the FE handles
     Re s < 1/2.
2. **Finite negative index of Weil's quadratic form (one direction only).** Bombieri 2000: if only finitely many zeros are off the
   line, the number of negative eigenvalues of a large enough truncation equals half the number of off-line
   zeros (CITED-ABS, search summary; primary not read).
   - The mechanism is PROVED in sketch here. In the explicit formula each off-line pair {ρ, 1−ρ̄} contributes
     2 Re(f̂(ρ) · conj f̂(1−ρ̄)), a hyperbolic form of signature (1,1). On-line zeros contribute |f̂(ρ)|² ≥ 0.
   - So: RH ⇔ index 0; F_fin ⇒ finite index (≤ number of off-line pairs, by Weyl inertia; SOUND per review), with the converse Bombieri-type and plausible but not proved here; and (SPECULATIVE, in the spirit of Alpöge–Furman) density ⇔ the
     index of compressions is o(rank). **The whole ladder is a ladder of negative indices of one form.**
   - **Telperion (corrected after review).** The safe direction "defect ≤ number of off-line pairs" is
     `DefectDictionary.PairDecomp.defect_le_offline_pairs` (listed in AxiomGuardDefect.lean). It is a
     finite-compression linear-algebra lemma about Hermitian Gram blocks, not a statement about Weil's form for
     ζ, and it is ungranted. The node first cited here, [MM_offline_pairs_le_defect], proves the *opposite,
     conditional* direction (a negative witness of dimension p forces p ≤ defect) and is also ungranted.
     `QuadrupleDefect.quadruple_witness_dimension_not_determined` (one FE quadruple carries two σ-pairs but may
     leak only one negative direction) blocks only *exact counting*. It does not block "infinitely many
     off-line quadruples ⇒ infinite index".
     - So "finite index ⇒ finitely many off-line zeros" holds only once enough test functions separate the zeros.
       That is Bombieri's "large enough truncation" proviso.
     - "Finitely many off-line zeros ⇒ finite index" is the safe direction.
     - Whether the exact count is "half the number of off-line zeros" (Bombieri, as summarised) or "one per
       quadruple" depends on the form's normalisation. Unresolved here.
   - In FF the Hodge index theorem fixes the signature exactly, and so gives "finite" and "zero" together.
3. **Laguerre–Pólya.** F_fin ⇔ Ξ = Q·E with Q a polynomial and E in the Laguerre–Pólya class. PROVED in
   sketch: Hadamard; Ξ(√w) has order 1/2.
4. **Heat flow.** Write F_all in Ξ-language as "∀ε, all but finitely many zeros in |Im z| ≤ ε". This is exactly
   de Bruijn's property 2. A strong universal factor maps such functions to ones with finitely many non-real
   zeros.
   - KKL 2009 proved that e^{λt²} is a strong universal factor, and **unconditionally that for every λ > 0 all
     but finitely many zeros of H_λ are real and simple** (Newman–Wu Thm 14, CITED-READ).
   - With Λ ≥ 0 (Rodgers–Tao) and RH ⇔ Λ ≤ 0: for every λ > 0 the off-line set of H_λ is finite, and RH is
     the statement that it is empty for every λ > 0.
   - So finiteness is a theorem along the whole flow, and **finite → empty at λ = 0 is the same wall, seen in
     heat-flow coordinates**.
   - The KKL finiteness mechanism (saddle point at large height, where the heat flow pushes the effective
     Dirichlet series to large Re s) uses only the FE, a Dirichlet series and a(1) ≠ 0. So it should apply
     equally to EP5 and DHf. SPECULATIVE; not checked. If it does, **heat-flow finiteness is fake-blind**, and
     "finite → empty is the same wall in heat-flow coordinates" carries no ζ-specific information.

**Implications.**
- F_fin ⇒ F_all ⇒ o(log T) ⇒ LH ⇒ DH, and F_all ⇒ T^ε (§1).
- F_fin ⇒ the sup of β over the zeros is attained.
- Nothing weaker than RH is known to imply F_fin (FROM MEMORY; the reading here found nothing).

**One zero ⇒ infinitely many?**
- FE + conjugation give only the quadruple {ρ, ρ̄, 1−ρ, 1−ρ̄}. PROVED.
- Bohr almost periodicity plus Rouché: in any half-plane where F is uniformly almost periodic and nonvanishing
  at infinity, one zero forces ≍ T zeros nearby. PROVED (standard). This is how EP5 and DH get ≍ T zeros in
  σ > 1. For ζ that half-plane is σ > 1, where ζ has no zeros. In 1/2 < σ < 1, ζ is only Besicovitch-B²
  almost periodic, which does not support Rouché.
- The in-strip amplifier is Bagchi's strong recurrence, which is ⇔ RH (WALL-1 B). Self-approximation results
  (ζ(s+iτ) ≈ ζ(s+iατ) on a set of positive density) need a positive density of zeros as input, so they do not
  amplify a single zero.
- Li coefficients: a single off-line zero makes λ_n < 0 for infinitely many n, with exponentially growing
  amplitude (Bombieri–Lagarias 1999, FROM MEMORY). This amplifies *visibility*, not the number of zeros.
- Deuring–Heilbronn goes the other way: an exceptional zero *repels* other zeros.

**X3's question** (`../X3/ominimal.md` §2.3 and §6). Does Bagchi-type recurrence on a positive-density set of
shifts, or anything known, force "one off-line zero ⇒ ≫ T off-line zeros"? If it did, F_fin ⇔ RH and the rung
collapses.

Answer: **no. Nothing known forces it, and the question as phrased is itself RH-strength.** Details:

1. **"One off-line zero ⇒ ≫ T off-line zeros in a fixed half-plane σ ≥ 1/2 + δ" is already equivalent to RH,
   given the density theorem.** PROVED, trivially. The fixed δ matters: ≫ T zeros drifting to the line
   contradict nothing. Suppose ρ0 exists with β0 > 1/2. Then ≫ T off-line zeros in σ ≥ (1/2+β0)/2 would contradict
   N((1/2+β0)/2, T) = o(T) (Carlson/Selberg, C1).
   - So any mechanism that amplifies a zero to a *positive density* of zeros is a proof of RH outright. It
     collapses every rung above C1 at once, not just F_fin.
   - This is exactly Bagchi's proof that strong recurrence implies RH (WALL-1 A/B: density + amplification).
   - The only amplification compatible with proved mathematics is to infinitely many but o(T) zeros, staying
     in some fixed σ ≥ 1/2 + δ. No mechanism of that kind is known.
   - Calibration (see (c) below): Selberg zeta functions are a calibration object with an Euler-type product (over primitive geodesics, with factors Π_k(1 − e^{−(s+k)ℓ}), not a standard degree-1 product), a functional equation, and finitely many off-line zeros, which are REAL and lie in (1/2, 1): the exceptional eigenvalues. Whether they satisfy Broucke's (R)/(F) is UNVERIFIED.
     Any proposed amplifier should be run against them.
2. **What recurrence is known, and where it stops.** Voronin–Bagchi universality: for compact K in the strip
   with connected complement and f continuous and nonvanishing on K (holomorphic inside), the set of τ with
   max_K |ζ(s+iτ) − f(s)| < ε has positive lower density (FROM MEMORY; Matsumoto survey, CITED-READ in
   WALL-1 A).
   - Taking f = ζ|_K gives **unconditional strong recurrence on every zero-free K**.
   - The Rouché step of X3's Bohr dichotomy needs K to be a **circle or annulus C around ρ0**. Mergelyan's
     connected-complement condition excludes exactly that.
   - It also needs the target ζ to be nonvanishing inside, and at ρ0 it vanishes.
   - In random-model language, the limit random Euler product is a.s. nonvanishing (Hurwitz). So the τ-density
     of shifts whose disc around ρ0 contains a zero is **0**. That is the density theorem again, and it forbids
     positive-density amplification.

   **The known recurrence is silent precisely on the discs that contain the hypothetical zero.** PROVED as a
   reading of the hypotheses; the theorems themselves are cited.
3. **So the rung does not collapse on present knowledge.** F_fin ⇒ RH would need a "sub-linear amplifier" (one
   zero ⇒ infinitely many, o(T) of them), and no such mechanism is known. Telperion's recurrence tools are
   instruments, not amplifiers:
   - examples/bagchi_recurrence: ARB at the double-precision points nearest the grid points (v1.3.1 note), finite-grid deviation bounds with ε = O(1) at accessible heights; its
     README says "not a strong-recurrence claim";
   - [MM_recurrence_deficit_eq_excess] and [MM_offline_disjoint_discs]: KERNEL, algebra and isolation lemmas.

**KT15, reconciled wording (adopted verbatim at the lead's instruction, after bb's review):**

> **(a)** Any mechanism that needs ζ to be definable on a set of unbounded height is dead (Padgett–Speissegger
> Thm 1(2)).
> **(b)** Holomorphic, uniformly (Bohr) almost periodic shadows have either no zeros or ≫T zeros. This does not
> extend to Besicovitch-class objects or to approximants that are not almost periodic.

KT16 (X3's "FE inert at the limit") folds into KT14.

F2's supporting remarks (unchanged in substance):
- Besicovitch-class objects are excluded because ζ itself is B²-almost periodic on every line σ > 1/2 (the
  partial sums converge in B² mean, by Carlson's mean value theorem). A B²-version of (b) would, with the
  density theorem, prove RH. Rouché needs uniform closeness on a circle, and B²-closeness does not give it.
- Non-almost-periodic approximants are excluded because of Gonek's converse (X3 §3.2, Thm 5.1, CITED-READ
  there; bb gives no verdict, not having read it). An Euler-product approximation ζ ≈ ζ_X whose error decays in
  height outputs "at most finitely many zeros"; its finiteness comes from the decay, not from almost
  periodicity.
- Padgett–Speissegger (arXiv 2506.15119) is CITED via X3, not read by F2. It is consistent with the above: o-minimal
  finiteness tools never see the unbounded direction in which F_fin lives.

**Why it may be as hard as RH.** No proof says so. The reasons:
- (a) The only amplifier is ⇔ RH.
- (b) In Weil language, finite index and zero index are positivity statements of the same kind, and the only
  known source of exact signatures (Hodge index) gives both at once.
- (c) **There is no calibration object *with frequencies log n*.** (Corrected after review: as first worded,
  "none I know of anywhere", this was WRONG.)
  - **Calibration object (wording per the auditor's spot-check; FROM MEMORY, standard).** Selberg zeta functions are a calibration object with an Euler-type product (over primitive geodesics, with factors Π_k(1 − e^{−(s+k)ℓ}), not a standard degree-1 product), a functional equation, and finitely many off-line zeros, which are REAL and lie in (1/2, 1): the exceptional eigenvalues. Whether they satisfy Broucke's (R)/(F) is UNVERIFIED.
    - **What they lack relative to ζ:** integrality of the frequencies (the "primes" are geodesic lengths
      ℓ(γ), not log n) and ζ's growth/order (Z_Γ has order 2).
    - **"Finite → empty" there is Selberg's eigenvalue conjecture for congruence subgroups,** which is open. It
      is false for general Γ. The line is congruence vs non-congruence, not arithmetic vs non-arithmetic:
      non-congruence arithmetic groups can have small λ1. The partial results (Selberg 3/16, Kim–Sarnak 975/4096) use arithmetic: Hecke
      operators and functoriality.
  - FF cannot have finitely-many-but-nonzero off-line zeros: periodicity gives 0 or ≍ T, so F_fin ⇔ RH in FF,
    a vacuous test like density.
  - EP5, DH and DMV all have infinitely many.
  - The defensible claim: no Dirichlet series over n ∈ N with an Euler product and an FE is known to have a
    finite, nonzero number of off-line zeros.
  - Cheap modifications do not help. ξ(s)·Q(s), with Q a symmetric polynomial with off-line roots, keeps the FE
    but is not a Dirichlet series. Multiplying ζ by a Dirichlet polynomial adds ≍ T zeros. Hamburger's theorem
    (FROM MEMORY) says a Dirichlet series with ζ's exact FE and growth is cζ, so in degree 1, conductor 1 there
    are no fakes at all.

  So a mechanism for "finite ⇒ empty" for ζ can be KT14-tested against Selberg zeta functions (whose (R)/(F) status is
  unverified), but against no object with integral frequencies. Building one (or proving that none exists in a
  class) is a precise open problem (§5).

---

## 4. Question 2: the best frontal target

**Requirements:** (i) strictly weaker than RH; (ii) violated by every fake; (iii) not known ⇔ RH; plus my
added requirement, (iv) one statement killing every fake at the same σ.

**Candidate: HT(3/4), N(σ,T) ≪_ε T^ε for every σ > 3/4.** Open range 3/4 < σ ≤ θ0 ≈ 0.874957†, or (3/4, 1) under classical results only.

- **(i), (iii): why it is not RH in disguise.** RH ⇒ LH ⇒ HT(3/4) are both known implications (expdb Thm
  11.12). So HT(3/4) is no harder than LH. LH is not known to imply RH, and it fails to in the fake world
  (EP5 has LH under GLH and violates RH). HT(3/4) also says nothing about (1/2, 3/4].
- **(ii).** EP5, EPQ2 and DH: ≍ T zeros in strips up to σ(Q) > 1, and in every strip of (1/2, 1), so F at every
  σ. FK5: zeros at β = 0.799 ∈ (3/4, θ0), ≍ T of them, so F. DMV: Ω(T^{2λ(1−α)}) at every fixed α > θ, so F
  under any normalisation. Any single σ ∈ (3/4, 0.799) kills all five at once. Curves: T.
- **(iv), KT14 on the known route.** Write the route as LH + (R) + (F) ⇒ HT(3/4) (zero detector plus
  Halász–Montgomery large values with LH bounding the dual sums). Each fake is stopped at a named step:
  - DMV satisfies (R) and (F) but **fails LH** (it already breaks normalised convexity);
  - EP5/DH **fail (R)**: the detector does not exist. They satisfy LH only conditionally on GLH for their
    components, so "EP5/DH stop at (R) rather than at LH" is itself conditional;
  - FK5 satisfies LH (trivially) and (R), and **fails (F)**: large values collapse.

  So every fake lacking one of the route's inputs is excluded at that step. This shows only that the route
  passes KT14, which is a necessary condition and certifies nothing (§0 item 3).
- **Honest limits.**
  - Proving HT(3/4) via LH is LH-hard. LH ⇔ all moments ∫|ζ|^{2k} ≪ T^{1+ε}, so an averaged LH is no easier.
  - The 3/4 threshold is the Halász–Montgomery large-values barrier (FROM MEMORY). Below 3/4 even LH gives
    only DH.
  - Pushing QRH from θ0 to 3/4 would also give HT(3/4), but the project has a NO-GO for the 7/8 architecture
    below θ0.
  - FF fakes with β ≤ 3/4 (e.g. q = 8, β = 2/3; q = 11, β = 0.638; q = 13, β = 0.681) satisfy HT(3/4). The target is polygon-complete, not FF-family-complete.
  - The new content would be a proof of HT(σ0) for some σ0 < θ0 that **does not go through full LH**, e.g. LH
    only on average over the differences t_r − t_s that the large-values argument actually uses, together with
    integrality. That is a precise, falsifiable sub-target. DMV must fail it, and does: its convexity is sharp
    on average too, by Broucke's 2k-th moment Ω-bound.
- **The FF-complete alternative, C5 (T^ε for all σ > 1/2).** It kills every fake including the whole FF
  family. But no implication from anything weaker than RH is known, so it fails "plausibly attackable".

---

## 5. New precise questions produced by the ladder

- **Q1′ (θ ≤ 1/2 Beurling).** Is there a Beurling system with N(x) = Ax + O(x^θ), θ ≤ 1/2, violating the
  Littlewood region Z2, or LH, or Z_ε? DMV needs θ > 1/2 (Broucke proves range-optimality only there). If none
  exists, then "integrality" in KT14 can be weakened to "θ ≤ 1/2 regularity". If one exists, integrality is
  genuinely arithmetic.
- **Q2′ (normalised Beurling DH).** Is c1 > 1 possible for Beurling systems (Broucke's open question)? Equivalently:
  is any rung between C2 and C3 refuted by Euler product + (R) + (F)?
- **Q3′ (calibration for F_fin with integral frequencies).** Selberg zeta functions give finitely many, nonzero, real
  off-line zeros in (1/2, 1), with an Euler-type product and an FE, but with frequencies that are geodesic lengths
  and unverified (R)/(F). Is there a
  Dirichlet series over n ∈ N with an Euler product, an FE, (R) and (F) and a finite, nonzero number of
  off-line zeros? Or a theorem excluding it in some class?
- **KT14 note (not a new rule).** PLAN already states KT14 for mechanisms. KT14 can only refute a mechanism,
  never certify one: the proof of "Selberg ∧ VK" is a mechanism that passes it. The requirement with bite is
  (iv), one statement at one σ.

## 6. What this does and does not establish

- It establishes a labelled map of known implications and fake statuses, with each fake's minimal failed
  rungs listed. In the zero-free/near-1 chain, DMV's minimal failures (Z2, Z3d) point to integrality; in the
  growth chain (normalised convexity) the FE and integrality cannot be told apart. It names one target,
  HT(3/4), reviewed as SOUND, whose known route passes KT14 (necessary, not sufficient). It adds Selberg zeta
  functions as a calibration case for the finitely-many rung.
- It proves nothing new about ζ. The one deduction offered as possibly unrecorded, Lindelöf on σ > θ0† from
  quasi-RH, is classical in method and needs review.
- conjecture1_proved = False.

---

## Review applied (2026-10-14)

Independent AI review by session bb: `[auditor's tree]/review_wall2_F2/REVIEW_wall2_F2_2026-10-14.md`.
HT(3/4) was judged SOUND as the frontal target. The pre-review copy is `out/ladder_prereview_2026-10-14.md`; the
copy before the † provenance tags is `out/ladder_pre_provenance_tag.md`. Changes, numbered as in the lead's list:

1. **EP5/EPQ2/DH (WRONG, fixed).** They do not first fail at o(T). Added rung **Z0: ζ ≠ 0 on Re s > 1** (table and
   §0 item 1). They have two incomparable minimal failed rungs, Z0 (missing Euler product) and C1 (missing (R)).
   PLAN's "first rung EP5 violates" is Z0.
2. **Calibration object (WRONG, fixed).** "No object with finitely many but nonzero off-line zeros is known" was
   wrong. Added Selberg zeta functions of hyperbolic surfaces, congruence and non-congruence (wording corrected in item 11), (§0 item 5, §3 (c),
   §5 Q3′). They have an Euler-type product over primitive geodesics, an FE, and finitely many exceptional zeros (wording further corrected in item 10);
   removing them is Selberg's eigenvalue conjecture. What they lack relative to ζ: integrality of the
   frequencies (geodesic lengths, not log n), and growth/order (order 2). The claim is narrowed to Dirichlet
   series over n ∈ N.
3. **DMV growth rungs (GAP, fixed).** DMV breaks ζ's normalised convexity bound, which has both an FE proof and
   an integrality-only proof. Added rung G1 (normalised convexity) to the table. Lindelöf is no longer called
   DMV's minimal growth rung. "Integrality, not FE" is restricted to the zero-free/near-1 chain (Z2, Z3d).
4. **"First fails" (OVERSTATED, fixed).** Rephrased as minimal failed rungs in a preorder (§0 item 1, §6). The
   principle is now stated as a necessary-by-construction map, and its false converse is noted. Added that KT14
   can only refute mechanisms, never certify one, because the proof of "Selberg density ∧ VK" is a mechanism
   that passes it (§0 item 3, §4, §5). The route to HT(3/4) is described as passing KT14, not as "KT14-clean"
   evidence. EP5/DH stopping at (R) rather than LH is labelled conditional on GLH.
5. **FF fake and Bagchi amplifier (fixed).**
   - q = 8, a = 6 gives β = 2/3 exactly (bb's check), so "q ≥ 11" was wrong. Replaced with explicit examples
     (§0 item 4, §4).
   - The amplified zeros must stay in a fixed half-plane σ ≥ 1/2 + δ. Added to X3's question in §0 item 5 and
     §3 item 1.
6. **Telperion column (GAP, fixed).** Labels split into KERNEL-GOVERNED, KERNEL-SELF-ATTESTED (renamed from KERNEL-SELF-ATTESTED (no grant) after the spot-check), PROVED-STATUS ONLY and
   ARB.
   - dlVP is no longer labelled KERNEL: closure_clean = false, no grant, no Comparator record, read-back
     unverified.
   - Fully governed are only 7/8, θ0, Λ ≥ 0, Λ ≤ 0.2811857 and Λ ≤ 9/32.
   - h1000 and h8000 have no independent read-back. h8000 is Lean-kernel only and does not depend on Arb winding
     counts.
   - AllZeros_h100 stays ARB and is not called rigorous.
   - The Weil safe direction now cites `DefectDictionary.PairDecomp.defect_le_offline_pairs` (finite-compression
     lemma, ungranted). MM_offline_pairs_le_defect is identified as the opposite, conditional direction. §0
     item 5 no longer says "equivalent" for the Weil index.
   - Provenance tags are now explicit: †7/8 (unrefereed manuscript) and †θ0 (Liu, unrefereed preprint). Both are
     kernel-checked, granted and judged, on a different Lean/Mathlib pin from the campaign environment.
     HT(3/4) depends on neither.
   - Node ids were added where available. ZetaZeroConfinement and AllZeros_h100 are marked as not registry
     nodes.
7. **KT15 (fixed).** The reconciled wording is adopted verbatim in §3. KT16 folds into KT14.

Not changed:
- the DMV "?" entries at Ingham-strength and normalised DH (bb: not resolvable from Broucke or Révész);
- the HT(3/4) statement and attribution;
- the KKL / Property 2 material, to which bb's fake-blindness consequence was added (§0 item 5, §3 item 4).

8. **Post-review addition (lead request, X2's open item):** a note at the quasi-RH rung (§1.2 Z4) on MNQ's Q(α).
   Q(α) ⇒ QRH(α) is known; the converse is open. MNQ was read; GKNS and Beurling 1955 are second-hand.

9. **Spot-check fix, labels.** "KERNEL-UNGRANTED … (granted …)" contradicted itself on the h1000 row. The class is
   renamed **KERNEL-SELF-ATTESTED** (kernel-checked but missing a grant and/or an independent read-back), and each
   row now says which: h1000 and h8000 are "(no read-back)", and all other former KERNEL-UNGRANTED rows are
   "(no grant)". The copy before this fix is `out/ladder_pre_spotcheck_2026-10-14.md`.
10. **Spot-check fix, Selberg zeta (OVERSTATED, corrected).** All three passages (§0 item 5, §3 item 1, §3 (c))
    and §5 Q3′ now use the auditor's wording. It is an Euler-type product with factors Π_k(1 − e^{−(s+k)ℓ}), not
    a standard degree-1 product, and the finitely many off-line zeros are real and in (1/2, 1). Whether Broucke's
    (R)/(F) hold is UNVERIFIED. The sentence "An Euler product, an FE and regular frequencies are not enough" and
    the KT14 consequences built on it are removed.

11. **X1-review fix, congruence vs arithmetic.** For exceptional eigenvalues the dividing line is congruence vs
    non-congruence, not arithmetic vs non-arithmetic: non-congruence arithmetic groups can have small λ1, and
    Selberg's 1/4 conjecture concerns congruence subgroups. Fixed in §0 item 5, §3 (c) and item 2 above. The copy
    before this fix is `out/ladder_pre_item11_2026-10-14.md`.

conjecture1_proved = False.
