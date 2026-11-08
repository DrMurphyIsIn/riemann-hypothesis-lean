# DQ-1 repair wave, P1: WALL-6 (the quasicrystal lens, F0, moiré fringes, Turing). A way around every obstruction, attempted

2026-10-31. Agent P1, DQ-1 repair wave. Requirements: dq1/REPAIR_WAVE.md (md5 80372801). All AI work, by one agent,
same-session, **unreviewed by bb**. **conjecture1_proved = False. Nothing in this memo is progress on RH.** A workaround that
partially works is recorded as OPEN, not as dead and not as progress.

**Labels.**
- **CITED-READ**: I read it at source in this session, with the alphaXiv tools, at the page or section given.
- **PROVED**: argued here, with the argument written out; same-session and unaudited.
- **COMPUTED**: float or exact-integer output of a script in `dq1/P1/scripts/`, with its output in `out/`.
- **ARB**: an existing WALL-6 Arb certificate, reused and not recomputed.
- **FROM MEMORY**: not read at source. Never load-bearing below; where a step leans on one, the step is marked GAP or OPEN.
- Earlier memos are cited as records (file:line). Anything load-bearing from them was re-read at source or re-derived here.

**Sources read at source this session (alphaXiv):**
- Arias de Reyna 2402.10604 (whole paper);
- Baluyot–Goldston–Suriajaya–Turnage-Butterbaugh (BGST) 2306.04799 (§§1–7);
- Raghunathan 2005.11381 (§§1–5; it states and re-proves the Kaczorowski–Perelli degree-1 theorem in a larger class);
- Li–Radziwiłł 1208.2684 (§1, §4);
- Guth–Maynard 2405.20552 (§1, §13);
- Maynard–Pratt 2206.11729 (§§1–6);
- Lamzouri 2610.26841 (§§1–4);
- Durkan–Pearce-Crump 2610.28527 (§§1–2).

**Scripts and outputs** (`dq1/P1/`). Each ran in under 3 s on one core with BLAS pinned to 1 thread.
- `scripts/p1_grafts.py` → `out/p1_grafts.txt`: exact Λ-weights of single-prime grafts.
- `scripts/p1_pairs.py` → `out/p1_pairs.txt`: averaged prime-pair correlations for ζ and TW_fix.
- `out/p1_beta_weighted_deficit.txt`: Σ(β − ½) for DH, EP5 and EPQ2. The command is inline in §4.4 and reads the WALL-6 Q3
  loader read-only.
- `scripts/p1_bilayer.py` → `out/p1_bilayer.txt`: a clustered-layer localiser on DH.

**Telperion.** One `prove` run, from `[Telperion checkout]` only, pure Python; it started no lean or lake (§7).

**Process disclosure.** To print the commit of research-main I ran one read-only `git log -1` there, before I noticed the
"no git operations" rule. Nothing was written. No other git command was run, and no command was run in [Telperion checkout].

---

## 0. Summary

The question I was given: for every WALL-6 obstruction, try a creative way around it, actually attempt it, and recurse when the
attempt fails. The answer comes in five parts.

1. **The positivity hybrid works as a theorem, but only as an identification.**
   - **Lemma G3** (§2.3; PROVED modulo one stated tie GAP): in Raghunathan's degree-1 class A₁(1), the hypotheses
     "Λ_F(n) ≥ 0 for all n, plus finitely many poles" already force F = ζ·H, with H a finite graft at the primes dividing q.
     They also force every zero of F with Re s > ½ to be a zero of ζ.
   - So in degree 1, **no fake can have positive Bragg atoms, a Γ-functional equation, finitely many poles and an off-line zero.**
     Ramanujan and integrality are not needed, and "single pole" is weakened to "finitely many poles".
   - This sharpens Lemma G1 (single-prime grafts only) and KT43's escape clause. It answers WALL-6's question in a literal
     sense: there IS a quasicrystal-type property that ζ has unconditionally, that every zoo fake lacks, and that is not RH
     restated. But the property identifies ζ; it carries no information about ζ's zeros (WALL-6 Q2 §7, "classification and
     rigidity are not positivity", is half-repaired: rigidity plus positivity is still not a zero statement).
   - **Outcome: PARTIAL (OPEN).** It is the most promising open item; next step in §5.
2. **F0 and Arias de Reyna's temperedness (§1).**
   - Re-weighting gives a strict trichotomy (PROVED): exponential weights give the quasi-RH ladder; polynomial weights change
     nothing; heat (Gaussian) damping tempers everything, so it is blind.
   - Temperedness is equivalent to a ONE-SIDED cumulative lower bound on the prime measure (PROVED, Landau-type). That is the
     sign, written on the prime side.
   - Every zero-free source of such a lower bound is capped below the needed precision. **FAILS at level 2.**
3. **The α-threshold, KT50 (§3).**
   - The unconditional prime-side mean value carries an O(x log x) off-diagonal (Montgomery, as stated in BGST p. 6, CITED-READ).
     A single off-line zero contributes only x^{2β−1} < x. So the L² form factor is blind at EVERY α, not only at α ≤ 1 (PROVED).
   - Pushing the off-diagonal through prime pairs: the averaged Hardy–Littlewood sum sees an off-line zero at FIRST order,
     x^β. The TW_fix calibration is COMPUTED: fitted coefficient 1.001, residual 0.8%.
   - The reason is the identity Σ_h Σ_n Λ(n)Λ(n+h) = Σ_n Λ(n)(ψ(n+H) − ψ(n)), which is ψ in disguise.
   - **FAILS: it loops back to F0.**
   - Q3's OPEN item (Goldston + MV) is now known in a stronger form: half-isolated zeros satisfy the density hypothesis
     (Maynard–Pratt Cor. 5, CITED-READ p. 3).
4. **Turing, Q4 (§4).** Three uniform versions that are not RH were each attempted, and each fails as an RH route:
   - an average deficit (Lamzouri's ≥ 65.5% isolated zeros; Conrey's Σ(β − ½) ≤ 0.0806 T): DH satisfies it at the O(T) level
     (COMPUTED calibration), so it is blind;
   - the deficit along the de Bruijn flow: blind to DH, and its transfer back to t = 0 is reason (c);
   - the Conrey–Iwaniec small-gap count, as a second scale: its hypothesis now sits exactly at the unconditional frontier
     μ ≤ ½ (Durkan–Pearce-Crump Thm 1, CITED-READ p. 1), and its conclusion concerns Siegel zeros, not RH.
5. **The moiré bilayer (§3.5).**
   - Lamzouri Prop. 4.1 (CITED-READ p. 20) is a rigorous counting version of Q3's parity lemma: DH's off-line zeros are paid for
     by clustered zeros of its two layers.
   - As a localiser it gives about 2–4× enrichment (COMPUTED), the same as Q3's.
   - It is a theorem about the fake; ζ has one layer. **PARTIAL, irrelevant to ζ.**

---

## 1. Obstruction ledger (every obstruction WALL-6 recorded)

Paths are under wall6/. "gate" = gates/gate0.md.

| # | Obstruction | Verbatim (abridged by "…" only) | file:line |
|---|---|---|---|
| O1 | F0: ζ is not an FQ, even under RH | "ζ is not a quasicrystal in any strict sense, even under RH … mass ≍ 4e^{R/2} on [−R, R] … the zero density grows like log T; Olevskii–Ulanovskii Prop. 1 forbids both" | gate:23–26; Q2/literature.md:46–65 |
| O2 | The restatement: temperedness ⇔ RH | "Arias de Reyna Thm 3 (RH ⇔ the explicit-formula measure is tempered; the precise form of Dyson's remark) … are restatements" | gate:29–31; Q1/dictionary.md:225–260 (Prop 2) |
| O3 | Strip frameworks are blind | "Vedana's strip framework, BRS interpolation and Kurasov–Sarnak stable pairs are blind: DH and EP5 satisfy Vedana's five hypotheses (checked)" | gate:31–33; Q2:327–441 |
| O4 | The converse routes are circular or twist-invariant | "The Lee–Yang converse is circular (real zeros are the input) and dies on LY-1" | gate:33; Q2:242–262, 192–202 |
| O5 | The growth-tolerant crystalline class needs real support | "(c) The input is a measure on R, so 'zeros real' is again the input" (Gonçalves Thm 4) | Q2:302–325 |
| O6 | The Lev–Olevskii regime is degree 0 | "the Lev–Olevskii rigidity regime is exactly D2's degree-0 regime" | Q1:281–294 |
| O7 | Twists are decaying perturbations of the comb | "Any P that is a property of the prime measure alone and is stable under this class is shared with TW_fix" | gate:34–35; Q1:316–332 |
| O8 | P\* is the only formal survivor, and it is the uncalibrated core | "The only formal survivor is P\* … the known uncalibrated core, which every ζ_K satisfies" | gate:35–36; Q1:557–560 |
| O9 | G, and Lemma G1 scoped to grafts | "positive integer Bragg atoms + Γ-FE do not force RH; the price is a pole row … any one excludes grafts"; "It says nothing about non-graft objects" | gate:37–40; Q1:513–543 |
| O10 | No sign source in classification or rigidity | "Classification and rigidity are not positivity. The missing input is a sign"; "it would have to produce μ_ζ from data not involving the zeros" | Q2:636–637; Q1:565–566 |
| O11 | KT48: height statistics are β-blind | "Escape 1. Prove that the height multiset has no repeats. That gives RH ∧ simple zeros" | Q3/moire.md:736–748 |
| O12 | KT49: averages need √N defects | "It moves by O(k/N) under k defects against SE ≍ N^{−1/2}" | Q3:749–757 |
| O13 | KT50: the α-threshold | "an individual off-line zero is visible only at α > 1/(2β−1) … BGST Thm 1 holds unconditionally there" | Q3:758–772; gate:42–44 |
| O14 | Q3's OPEN item is an upper bound only | "Q3's OPEN item (Goldston + MV ⇒ density-strength counts for locally dominant isolated off-line zeros) is SPECULATIVE and an upper bound only" | gate:88–89; Q3:664–694 |
| O15 | KT51: the hole-size floor | "Natural gaps of any fixed size recur … Escape: count against N(T), i.e. Turing's method" | Q3:774–779 |
| O16 | KT52: the layer test | "The escape must name single pole / Ramanujan / ϑ < 1/2 or another clause that G fails" | Q3:780–786 |
| O17 | Overlay (3) is (W) | "Overlay (3), ζ against its own translate, is (W) and reduces to KT19" | gate:47; Q3:696–726 |
| O18 | The fringes see only the ensemble; the bilayer localiser is near-tautological | "The fringes see the dominant Euler product's ensemble … its localiser is ~2× beyond the hole" | gate:45–47; Q3:186–217, 469–477 |
| O19 | KT46: uniform Turing = RH | "Uniform detection = RH"; "A uniform rule, 'δ(B) = 0 for every band', is RH itself" | gate:56; Q4/turing_moire.md:347–359, 378–383 |
| O20 | KT44: unfolded gap size does not separate | "ζ's largest natural hole (2.2025) exceeds DH's smallest defect hole (2.0587)" | gate:53–55; Q4:368–374 |
| O21 | KT45: detection asymmetry; the Lehmer false deficit | "deficit > 0 needs a localising winding; the Lehmer pair at 7005 gives a false deficit at mesh 1/4" | gate:55–56; Q4:338–346, 375–377 |
| O22 | KT47: near-line localisation gets harder | "the localising certificate gets harder as β → 1/2, while the deficit does not" | Q4:384–387 |
| O23 | KT38: the FQ hypothesis gate | "Any use of u.d., translation-bounded \|μ̂\|, \|μ̂\| tempered, finite density … fails at once" | Q2:659–669 |
| O24 | KT39: real-support circularity | "must specify an input object defined without RH … Run it on DH's explicit formula" | Q2:670–674 |
| O25 | KT40: the twist test | "If invariant, it is ζ-blind (LY-1 Gate 0 item 3)" | Q2:675–680 |
| O26 | KT41: self-duality arguments | "run verbatim on two objects … First, DH … Second, ζ_TW … Check first … is the comb tempered at all?" | Q2:681–698 |
| O27 | KT42: local statistics | "must survive two counterexamples: Lee–Yang FQs with CUE gap limits … GUE statistics of the on-line zeros of DH / EP5" | Q2:699–702 |
| O28 | KT43: the restatement-vs-blind dichotomy | "a surviving P must use the conjunction P\* … and must name which of {single pole, Ramanujan, ϑ < 1/2} it uses, and where" | Q1:576–603 |
| O29 | Not established: provenance | "ζ's high-height gap data are FLINT output … Q4's ζ holes rest on AND_ladder_h8000 … G is a calibration object" | gate:83–89 |
| O30 | Hand-off not done | "Its 1,148 certified zeros above 2000 are available for a 10× extension … completeness to 20000 would need our own N(T) and sign count (hours)" | gate:91–94 |
| O31 | Q1's open technical items | "Prop 2's converse direction for objects outside S♯ needs the partial-fraction bound … The Paley–Wiener–Schwartz characterisation is FROM MEMORY" | Q1:615–624 |

The round's own pointers (priority 1):
- the "uncalibrated core after WALL-6" line, "Q1's G shows positivity + integrality + Γ-FE still need the single pole or
  Ramanujan" (gate:69–73);
- the "Not established" list (gate:83–89);
- the hand-off (gate:91–94).

These are addressed by C2 (§2), §4.5 and O30.

**The three-way reason** (dq1/RESEARCH_DIVE_2.md:8–14): (a) torus-wide and twist-invariant; (b) archimedean only, which DH
shares; (c) the t = 0 value, which is RH itself.

---

## 2. Chain C2 (priority 1): O8, O9, O10, O28, plus O3, O5, O7, O16 and O23–O27. Positivity plus a pole budget

### 2.1 The workaround, stated exactly

Lemma G1 (Q1:513–543) says that, inside single-prime grafts, Λ ≥ 0 plus an off-line zero forces an infinite pole row. The
round recorded two limits: it "says nothing about non-graft objects" (Q1:543), and the core line says positivity "still
need[s] the single pole or Ramanujan" (gate:71–72).

- **Workaround (i).** Drop the graft hypothesis and Ramanujan; keep only Λ_F ≥ 0, a Γ-FE of degree 1, an Euler product, and
  **finitely many poles** (weaker than "single pole"). Derive the graft shape from the Kaczorowski–Perelli structure theorem in
  its largest known setting (Raghunathan's A₁(1)). Then run the Pringsheim/Landau argument on the derived graft.
- **Which reason it escapes.**
  - **(a): PROVED.** The twist z_p ↦ e^{iθ_p}z_p sends Λ(p^k) to e^{ikθ_p}Λ(p^k), which is ≥ 0 for all k only if θ_p ∈ 2πℤ.
    Positivity of the Bragg atoms is the cheapest structure that twists destroy. L(s, χ₅), the twist control, has complex
    weights and is excluded at step 1 below.
  - **(b):** it uses the prime weights, not the Γ-factor.
  - **(c):** it uses no flow and no t = 0 value.
  - It is an identification theorem, so the question becomes whether it says anything about zeros (§2.5).

### 2.2 Lemma G2 (polynomial and rational grafts; PROVED, elementary; COMPUTED check)

**Setting.**
- q is prime, T = q^{−s}, and F = ζ(s)·R(q^{−s}), where R(T) = P(T)/Q(T).
- P = Π(1 − a_iT) and Q = Π(1 − b_jT).
- R satisfies the self-reciprocity of a Γ-compatible FE: its zeros T₀ ↦ 1/(q·T̄₀), so the inverse roots pair as a ↦ q/ā.
- The weights are w_k := Λ_F(q^k)/log q = 1 + Σ_j b_j^k − Σ_i a_i^k.

**Claim.** If w_k ≥ 0 for all k and P ≠ 1, then max_j |b_j| ≥ max_i |a_i| ≥ √q. Equivalently, R has a pole at some |T| ≤ q^{−1/2},
so F has a pole row on some Re s ≥ ½. In particular, **a polynomial graft (Q = 1) never has non-negative weights.**

**Proof.**
1. Pairing a ↔ q/ā gives max|a_i| =: A ≥ √q > 1.
2. Let m be the number of a_i with |a_i| = A, and write a_i = A·e^{iθ_i} for them.
3. By Dirichlet's simultaneous approximation theorem (FROM MEMORY, standard; the Lean statement layer gets it as a hypothesis),
   for every ε there are infinitely many k with ‖kθ_i/2π‖ < ε for all those i. For such k, Re Σ_{|a_i|=A} a_i^k ≥ m·A^k·cos(2πε).
4. Σ a_i^k is real, because P has real coefficients (the case at hand) or because the FE pairs conjugates.
5. If max|b_j| < A, then w_k ≤ 1 + O(B^k) − m A^k cos 2πε + O(A'^k) < 0 for those k, where B = max|b_j| and A' < A is the next
   modulus. Hence B ≥ A. ∎

**COMPUTED check** (`out/p1_grafts.txt`; exact integers, k ≤ 400):

| graft at q | inverse roots, poles | first k with w_k < 0 | #negative of 400 |
|---|---|---|---|
| H: P_fake (D2's H; off-line rows) | none | 1 (w₁ = −1) | 201 |
| E1: 1 − T + 3T² (on-line, \|a\| = √3) | none | 4 (w₄ = −6) | 194 |
| E2: 1 + 2T + 3T² (on-line) | none | 3 (w₃ = −9) | 199 |
| E3: 1 − 3T + 5T², q = 5 (on-line) | none | 1 (w₁ = −2) | 200 |
| E1/(1 − 3T²): poles at \|T\| = 3^{−½}, a tie B = A | yes | 5 (w₅ = −30) | 97 |
| E1/(1 − 2T): pole at T = ½ (Re s = 0.631) | yes | none | 0 |
| E1/(1 − 3T): pole row on Re s = 1 | yes | none | 0 |
| G = ζ·Z_fake(3^{−s}) | yes | none | 0 |

- Even an on-line polynomial graft has negative weights.
- Positivity is bought only with a pole of R at |T| ≤ q^{−½}.
- In the tie case B = A, negativity still occurs, through phase alignment.
- This is Lemma G1 without its hypothesis "the graft has an off-line zero": positivity alone forces the pole row.

### 2.3 Lemma G3 (degree-1 positivity rigidity; PROVED modulo the tie GAP stated in step 6)

**Class (CITED-READ, Raghunathan 2005.11381, pp. 2–3).** A₁(1) is the set of Dirichlet series with:
- (P1) absolute convergence for Re s > 1;
- (P2) P(s)F(s) entire for some polynomial P, i.e. finitely many poles;
- (P3) a functional equation Φ(s) = Q^s G(s)F(s) = ωΦ̄(1 − s), with G a ratio of Γ-factors and degree d_F = 1;
- (P4) an Euler product, log F_p = Σ_k b_{p^k} p^{−ks} with |b_{p^k}| ≤ Cp^{kθ} for some θ > 0, so Ramanujan is NOT assumed.

It contains S♯₁ with an Euler product. I also assume finite order, which is standard in S♯ and used only in the remark after
the proof.

**Input (CITED-READ, Raghunathan Thm 5.1(2), p. 12).** If F ∈ A₁(1), there are A ∈ ℝ, an integer q ≥ 1 and a Dirichlet character
χ mod q such that F_p(s) = (1 − χ_p p^{−s+iA})^{−1} for all p ∤ q. (Kaczorowski–Perelli proved this for S♯ [KP99], as stated by
Raghunathan on the same page.)

**Lemma G3.** Let F ∈ A₁(1) with Λ_F(n) ≥ 0 for all n. Then:
- (a) F = ζ(s)·H(s), with H(s) = Π_{p|q} F_p(s)(1 − p^{−s}) a finite graft;
- (b) if no two primes p, p′ | q attain the maximum in step 6 below, every zero of F with Re s > ½ is a zero of ζ. Hence GRH_F ⇔ RH,
  and F has no off-line zero beyond ζ's.

**Proof.**
1. **The base is ζ.** For p ∤ q, Λ_F(p) = (χ_p p^{iA}) log p ≥ 0, and |χ_p p^{iA}| = 1, so χ_p p^{iA} = 1.
   - Then p^{iAφ(q)} = 1, i.e. Aφ(q) log p ∈ 2πℤ, for every p ∤ q.
   - If A ≠ 0, two such primes p₁, p₂ would have rational log p₁/log p₂ = m₁/m₂, i.e. p₁^{m₂} = p₂^{m₁}. That is impossible. So
     A = 0.
   - Then χ_p = 1 for all p ∤ q, so χ is principal, and F_p = (1 − p^{−s})^{−1} for p ∤ q.
   - PROVED.
2. **The graft.** H := F/ζ is meromorphic on ℂ, and for Re s > 1 it equals Π_{p|q} F_p(s)(1 − p^{−s}).
   - Put Φ(s) := Π_{p|q} F_p(s) = H(s)·Π_{p|q}(1 − p^{−s})^{−1}, which is meromorphic on ℂ.
   - log Φ = Σ_{p|q} Σ_k b_{p^k} p^{−ks} has b ≥ 0.
3. **Convergence of log Φ for Re s > 1.** The coefficients of F = exp(log F) dominate those of log F, since exp of a series with
   non-negative coefficients has coefficients at least those of the series itself. By (P1), log F, and hence log Φ, converges
   absolutely for Re s > 1. Let σ\* ≤ 1 be the abscissa of log Φ (−∞ if log Φ is entire in the q^{−s}). PROVED.
4. **Landau's theorem (PROVED, standard argument).** A Dirichlet series with non-negative coefficients is singular at the real
   point of its abscissa.
   - Sketch: if it were analytic at σ\*, expand it in a Taylor series at σ\* + 1. The radius exceeds 1, and every Taylor
     coefficient is a non-negative series. Tonelli then gives convergence at some real σ < σ\*, a contradiction.
   - So log Φ is singular at σ\*. Φ is meromorphic there, and Φ(σ) = exp(log Φ(σ)) ≥ 1 for real σ > σ\*. Hence Φ has a pole at
     s = σ\*: a regular non-zero point would make log Φ analytic, and a zero is impossible since Φ ≥ 1 nearby.
5. **An off-line zero forces σ\* > ½.** Suppose F(s₀) = 0 with Re s₀ > ½ and ζ(s₀) ≠ 0.
   - Then H(s₀) = 0. Since Π(1 − p^{−s}) vanishes only on Re s = 0, Φ(s₀) = 0.
   - log Φ converges absolutely on Re s > σ\*, where Φ = exp(log Φ) ≠ 0. So Re s₀ ≤ σ\*, and σ\* > ½.
6. **The pole row (the GAP is here).** Assume the maximum σ\* = max_{p|q} σ_p is attained by one prime p, where σ_p is the
   abscissa of the p-part.
   - For every p′ ≠ p, F_{p′}(p′^{−s}) is holomorphic and non-vanishing on Re s > σ_{p′}, a neighbourhood of the line Re s = σ\*.
   - So near that line, F_p(p^{−s}) = Φ(s)/Π_{p′≠p}F_{p′}(p′^{−s}) is meromorphic and (2πi/log p)-periodic.
   - Its pole at σ\* therefore repeats at every s_k = σ\* + 2πik/log p, k ∈ ℤ.
   - Since σ\* > 0, the factor Π(1 − p′^{−s}) is non-zero there, so H has poles at every s_k.
   - **GAP:** the tie case, where two primes dividing q have equal σ_p = σ\*, is not handled. I believe it yields to Kronecker
     density on the second torus coordinate, but I have not written it out.
7. **The poles cannot be cancelled.** F = ζH has a pole at s_k unless ζ(s_k) = 0.
   - If σ\* = 1: ζ(1 + it) ≠ 0 (classical; FROM MEMORY, the PNT input), so every k ≠ 0 gives a pole.
   - If ½ < σ\* < 1: the number of zeros of ζ with β ≥ σ\* and |γ| ≤ T is ≤ T^{3(1−σ\*)/(2−σ\*)+o(1)} (Ingham, as stated by
     Guth–Maynard (1.2), p. 2, CITED-READ). That is o(T), while the row has ≍ (log p/π)T points with |Im| ≤ T.
   - So infinitely many s_k are poles of F. That contradicts (P2). Hence no s₀ exists. ∎

**Remark (a stronger form, OPEN).** One would like to show F = ζ exactly, i.e. H ≡ 1. Step 5 is then not available, and σ\* ≤ ½
must be handled.
- **σ\* = ½:** the row s_k = ½ + 2πik/log p sits on the critical line. By Li–Radziwiłł Thm 4 (CITED-READ, p. 3), at least ⅓ of
  the points ½ + i(αℓ + β) are not zeros of ζ, for any α > 0. So infinitely many poles survive, a contradiction.
- **0 < σ\* < ½:** the functional-equation mirror of the density argument applies.
- **σ\* ≤ 0, and the entire case:** these need a further argument. In the entire case H is entire and non-vanishing with a
  degree-0 FE, so with finite order H is constant, hence ≡ 1. The sub-case σ\* = 0 with a simple pole at T = 1, which the
  factor (1 − p^{−s}) cancels, is the GAP.

**What G3 says, in quasicrystal language.** In degree 1, the following data pin down ζ:
- a one-signed Bragg comb on {k log p};
- a finite budget of "anti-atoms" (poles) on the spectral side;
- a degree-1 archimedean continuous part.

This is a Meyer-type rigidity statement ("finitely many values plus translation-bounded ⇒ Dirac comb") in the growth-tolerant
class, where F0 kills every FQ theorem. It is unconditional for ζ.

### 2.4 Calibration on the zoo (each fake fails G3 at the clause it breaks; PROVED from the records cited)

| fake | the G3 clause it fails | where |
|---|---|---|
| G = ζ·Z_fake(3^{−s}) | (P2): infinitely many poles (rows on Re 1 and Re 0) | Q1:494–499 |
| H, ZP, ZP5 | Λ ≥ 0 (w₁ = −1; negative at powers of 2 or 5) | §2.2; Q1:361–366 |
| TW_raw/TW_fix, TWI | (P3): no FE (TW_fix has all Λ > 0, so the FE clause is load-bearing) | Q1:358–360 |
| DH | Λ ≥ 0 (33,989 negatives below 2·10⁵) and (P4): no Euler product | Q1:357 |
| EP5, EPQ2, SH | degree 2 (outside G3); also Λ indefinite and no EP (EP5, EPQ2) | Q1:355–363 |
| SYM | a Γ-ratio of degree −3 | Q1:364 |
| FF (genus-2 fake) | degree 0, no Γ-factor (Raghunathan's G₀ = {1}, Thm 4.3, CITED-READ p. 9) | Q1:365 |
| N8, ζ_A, BZ, DMV, BDR-deletion, PT2 | no FE (BZ/DMV/N8/ζ_A have Λ ≥ 0, so the FE is again load-bearing) | Q1:367–370 |
| L(s, χ₅) (twist control) | Λ complex: excluded at step 1, as (a) requires | — |
| quadratic ζ_K | degree 2, outside G3: no claim, consistent with the verified zeros | CORE.md:20–24 |

Every zoo object with Λ ≥ 0 lacks either the FE or the finite pole budget. No zoo object has all three. G3 proves that none can
exist in degree 1.

### 2.5 Does G3 get around O10 ("the missing input is a sign")? Level 2

- **Attempt.** Use G3 as a mechanism: "Λ ≥ 0 + FE + finitely many poles ⇒ RH."
- **New obstruction (PROVED, logic).** G3 identifies the class: in degree 1 it is {ζ}. "Every member of the class satisfies RH"
  is then RH for ζ, and G3 contributes nothing to it. This is Q2 §7's "identification by rigidity is no help" (Q2:632–635), now
  with positivity added.
- **Workaround at level 2.** Look for a positive-weight object in degree 2 whose off-line zero G3's method would exclude.
  - Degree-2 positive-weight objects with FE and finitely many poles: ζ_K for quadratic K, ζ(s)L(s, χ_D), ζ(s)², and
    L(s, f × f̄) = ζ(s)L(s, sym²f) (FROM MEMORY for the last).
  - All are genuine L-functions whose GRH is open. A degree-2 version of G3 in graft form, F = B·H with B one of these, follows
    from steps 2–7 verbatim, given three inputs for B:
    - a density theorem on vertical lines;
    - B ≠ 0 on Re s = 1;
    - for the strong form, the Li–Radziwiłł analogue. Li–Radziwiłł state on p. 3 that their methods "extend without
      modification" to Dirichlet L-functions, which covers ζ_K = ζ·L(χ_D).
  - So **graft-type fakes are impossible around every quadratic ζ_K too.** The calibration set for positivity-based mechanisms
    in degree 2 is the quadratic ζ_K themselves, which is exactly CORE's Siegel-hard region (CORE.md:20–24).
- **Outcome: PARTIAL (OPEN).** G3 converts KT43's escape clause into a theorem in degree 1, and into a graft-class theorem in
  degree 2. It shows positivity does real work: it kills every graft and twist fake. It does not move any zero of ζ.

### 2.6 How the C2 hybrid fares against the WALL-6 kill tests (O23–O28)

- **KT38 (O23):** no FQ hypothesis is used. Exponential spectral growth is allowed. Passes.
- **KT39 (O24):** the input is defined without RH (a Dirichlet series with stated axioms). Run on DH, it visibly breaks at step 1
  (no Euler product, Λ indefinite). Passes.
- **KT40 (O25):** positivity is not twist-invariant (§2.1). Passes.
- **KT41 (O26):** run verbatim on DH, Raghunathan's Euler-factor form is unavailable and Λ_DH < 0, so it fails visibly. On TW, the
  FE is missing, so (P3) fails. No temperedness step. Passes.
- **KT42 (O27):** no statistics are used. Passes.
- **KT43 (O28):**
  - (a) not crystalline; (b) does not imply a real spectral divisor; (c) involves the FE; (d) the row "finitely many poles" is
    held by no positive-weight FE fake.
  - Escape clause: it uses a weakening of "single pole" (finitely many poles) and neither Ramanujan nor ϑ < ½.
  - **Passes as a property. As a mechanism it is vacuous (§2.5).**
- **O3 / O5 (strip classes).**
  - In Vedana's strip language, (P2) is "η has finitely many positive atoms", and Λ ≥ 0 is a one-signed real comb.
  - So the two-sided sign hybrid of the strip framework is NOT blind: DH and EP5 fail it at the prime-side sign.
  - It is also NOT a restatement: ζ satisfies it unconditionally.
  - It lands on G3: PARTIAL, as above.
- **O7 (Prop 4):** the property involves the FE, so the TW perturbation class does not preserve it. Escapes.
- **O16 (KT52, the layer test):**
  - G3 is a precise form of "Euler product = single layer, plus the clause G fails".
  - It excludes class (b), superposed crystal layers such as G, by (P2), and class (c), shifted copies such as TW, by (P3).
  - Class (a), sums such as DH, lacks EP and positivity.
  - **WORKS as a calibration statement in degree 1** (mod the tie GAP).
- **O8 (P\*):** in degree 1, G3 shows P\* can be weakened to "Λ ≥ 0, finitely many poles, EP, Γ-FE" with the same conclusion,
  F = ζ in the graft form (CORE.md:19 states P\* = {ζ} in degree 1 via KP with Ramanujan). This is not new information about ζ.

---

## 3. Chain C1 (priority 3, but asked for by the lead): O1, O2, O6 and O31. F0's growth, and temperedness by other routes

### 3.1 Re-weighted and heat-damped measures (PROVED)

Let ν_F = e^{−x/2}(Π_F − r e^x dx) on x > 0 (Q1:131–134), and let Θ_F := sup{Re ρ : ρ ∈ div F, ρ ≠ 1}. Three weight classes:

1. **Exponential weight, ν^{(δ)} := e^{−δx}ν_F.**
   - Its Laplace transform is −F′/F(w + δ + ½) − r/(w + δ − ½).
   - (⇒, elementary) A divisor point with Re ρ > ½ + δ gives a pole at w = ρ − ½ − δ in Re w > 0, so ν^{(δ)} is not tempered.
   - (⇐) Under Q1 Prop 2(b)'s hypotheses (Q1:248–254; Schwartz–Vladimirov, FROM MEMORY, so this direction is not load-bearing)
     it is tempered if Θ_F ≤ ½ + δ.
   - **So the exponential re-weighting is the quasi-RH ladder QRH(½ + δ): a restatement at every level.** Calibration
     thresholds: ζ ≤ ½ (unconditionally δ\* ≤ ½); TW 0.35; DH ≥ 0.398 (zeros to 2000); EP5 ≥ 0.511; G = ½ (pole row on Re 1).
2. **Polynomial weights (1 + x)^{−N}:** temperedness is unchanged, so this is still ⇔ RH.
3. **Gaussian (heat) damping e^{−tx²}ν_F, t > 0.**
   - The total variation is Σ|c(n)|n^{−½}e^{−t log²n} < ∞ for every object of polynomial coefficient growth, so the measure is
     |·|-tempered.
   - That covers DH (c ≪ n^{σ₂}, Q2:375–377), EP5, G and every fake.
   - **Blind: "instant tempering".** It is the x-side twin of SYNTHESIS item 2, "instant de-crystallisation".
   - Weights between exponential and Gaussian (for example e^{−x^a}) do not act by a simple shift, so I make no claim. OPEN, and
     not needed.

**Outcome: FAILS.** Re-weighting either restates QRH or is blind.

### 3.2 Level 2: temperedness ⇔ a one-sided prime-side bound (PROVED; Landau-type; classical in spirit)

Following Arias de Reyna (CITED-READ, p. 4), put α(X) := ν_ζ((0, X]) = Σ_{log n ≤ X} Λ(n)n^{−½} − 4 sinh(X/2). He proves that RH
implies α(X) = O(X³), which implies temperedness.

**Claim.** If α(X) ≥ −C(1 + X)^N for all X ≥ 0 (a ONE-sided bound), then RH holds.

**Proof.**
1. Laplace transform: ∫e^{−wX}dα = −ζ′/ζ(w + ½) − 1/(w − ½) − 1/(w + ½) for Re w > ½. Since α(0) = 0, integration by parts gives
   L(w) := ∫₀^∞ e^{−wX}(α(X) + C(1 + X)^N)dX = (1/w)[−ζ′/ζ(w + ½) − 1/(w − ½) − 1/(w + ½)] + C·Σ_{j≤N} c_j w^{−j−1}.
2. The integrand is ≥ 0, so by Landau the abscissa w_c of L is a real singularity.
3. On (0, ∞), L is analytic:
   - ζ has no zeros on the real interval (½, 1) (ζ(σ) < 0 there; FROM MEMORY, classical);
   - the pole at w = ½ cancels.
4. Hence w_c ≤ 0, so L is holomorphic on Re w > 0, which is RH. ∎

The two-sided converse is Arias de Reyna's (⇒). So **RH ⇔ Σ_{n≤y} Λ(n)/√n ≥ 2√y − C(log y)^N for all y.**
- It is a lower bound: a sign, on the prime side.
- Calibration: DH, TW and EP5 oscillate two-sidedly at y^{Θ−½}; G's ψ carries y × (a periodic function), which is two-sided.
  All fail. The test is fair.

**Level-2 attempt: lower bounds on the primes that do not come from zeros.**
- (i) Integrality, Chebyshev, Gelfond–Schnirelman: capped at ψ(x) ≥ 0.86441x (CORE.md:26–29, a project record; non-load-bearing).
- (ii) Sieve lower bounds: right order of magnitude, constant < 1 (the parity barrier; FROM MEMORY).
- (iii) Primes in short intervals with an asymptotic: these go through zero-density estimates (Guth–Maynard §13.2, CITED-READ
  pp. 50–51).

None reaches precision √y·(log y)^N. **FAILS at level 2.**

**Level 3.** Make the zero side one-signed by smoothing with a positive-definite kernel. That is Weil's criterion: KT1/KT11,
and CORE's (Precision) obstruction. **FAILS** (restatement).

### 3.3 Level 2b: change the coordinate (an additive prime measure) (O1, O6)

- **Attempt.** Replace log n by n. Σ_n Λ(n)δ_n has mass ~X on [0, X], so it is **tempered unconditionally**, and its support ℤ is
  u.d. So Lev–Olevskii's support hypothesis holds.
- **New obstruction.**
  - Its Fourier transform is the circle-method distribution Σ Λ(n)e(nα). Its singular support is all of ℚ/ℤ (the major arcs),
    so it is not a measure with u.d. support. PROVED that it is not a measure: it has unbounded partial sums at α = 0.
  - Temperedness also holds for c_DH(n) ≪ n^{0.6}, so the additive version is blind.
  - The zero information moves into the singularity exponent at α = 0, which is Θ by the Hardy–Littlewood power-series formula
    (FROM MEMORY; not load-bearing). That is a restatement.
- **Outcome: FAILS** (blind / restatement).

### 3.4 O6 (degree 0) and O31

- **O6. Workaround:** unfold the zeros to unit density. Unfolding gives bounded density, but uniform discreteness still fails:
  normalised gaps have lim inf ≤ ½ unconditionally (Durkan–Pearce-Crump Thm 1, CITED-READ p. 1). **FAILS.** The FF fakes remain
  the only u.d. objects.
- **O31.** Prop 2(b)'s converse needs Schwartz–Vladimirov (FROM MEMORY). Every load-bearing step of this memo uses only the
  elementary direction (a), or Arias de Reyna's own proof (CITED-READ pp. 3–4). Not re-proved. **Not needed.**

---

## 4. Chain C3 (priority 2): O13, O14, O11, O12, O15 and O18. The α-threshold, the OPEN item, and the fringes

### 4.1 O13 (KT50), level 1: push past α = 1 with the unconditional prime side (PROVED; CITED-READ inputs)

- **BGST (CITED-READ, pp. 3–6):**
  - Lemma 1 is Montgomery's explicit formula with complex zeros, valid unconditionally.
  - L(x, T) := ∫₀^T |Σ_ρ 2x^{δ+iγ}/(1 + ((t − γ) + iδ)²)|² dt equals R(x, T), the mean square of the prime side ((2.17), p. 5).
  - "Montgomery proved unconditionally that R(x, T) = (1 + o(1))Tx^{−2}log²T + T(log x + O(1)) + O(x log x)" (p. 6).
- **Claim (PROVED).** A locally dominant off-line zero ρ₀ = ½ + δ₀ + iγ₀ contributes ≍ x^{2δ₀} to L(x, T): its own term
  integrated over |t − γ₀| ≤ 1. The unconditional size of R is T log x + O(x log x). Since 2δ₀ < 1, x^{2δ₀} < x for all x ≥ 1.
  **So at no α does the L² form factor exclude, or even detect against a proved bound, a single off-line zero.**
- The O(x log x) term is the Montgomery–Vaughan off-diagonal, and its size is exactly the trivial zero-free region β ≤ 1.
- **This refines KT50.** The α > 1 side is where a zero would show only against a conjectural Hardy–Littlewood-sharp prime side,
  not against any proved one.

### 4.2 Level 2: sharpen the off-diagonal with prime pairs (a positivity + Ramanujan hybrid)

- **Attempt.** Use a positive Fejér-type kernel in t, so that every off-diagonal term c_m c_n ŵ(·) ≥ 0. Here c_n ≥ 0 because
  Λ ≥ 0, and c_n ≪ Λ(n) because of a Ramanujan-type majorant.
- Then sieve UPPER bounds for Σ Λ(n)Λ(n + h) bound the off-diagonal by C·x.
- **New obstruction.** The Hardy–Littlewood main term of the off-diagonal is itself of size x: it is the image of ζ's pole.
  Without the asymptotic (parity; sieve constants exceed 1; FROM MEMORY) no bound goes below x, and x^{2δ₀} < x. **FAILS.**
- **Calibration of the hybrid.**
  - DH and EP5: c_n is not one-signed and grows like a power, so it fails at line 1.
  - G: c(3^k) ≍ 3^k breaks the Λ-majorant, so the hybrid uses Ramanujan, as KT43 asks.
  - TW_fix: c_n > 0 and ≤ 3Λ(n), so the bound applies, and TW_fix's x^{0.7} < x is invisible.
  - L(χ₅): fails positivity.

### 4.3 Level 3: what an averaged Hardy–Littlewood asymptotic with power saving would see (PROVED identity; COMPUTED calibration)

**Identity (PROVED, by swapping finite sums).** A_w(x, H) := Σ_{h≤H} Σ_{n≤x} w(n)w(n + h) = Σ_{n≤x} w(n)(Ψ_w(n + H) − Ψ_w(n)),
where Ψ_w(y) = Σ_{m≤y} w(m). For w = Λ, the first-order zero term is −2H Σ_ρ x^ρ/ρ (heuristic, from ψ(n + H) − ψ(n) ≈ H − H Σ_ρ n^{ρ−1}).

**COMPUTED** (`p1_pairs.py`; x ≤ 4·10⁶, H = 64; TW_fix weights Λ(n)(1 − 2Re n^{ρ₀−1}) for p ≥ 101.6, with ρ₀ = 0.85 + 14.1347i):
- The difference D(x) = A_TW − A_Λ is fitted by three predicted terms, each with zero free parameters:
  - a first-order term −4ΣS(h)·Re(x^{ρ₀}/ρ₀) (size x^{0.85});
  - a second-order term 2ΣS·x^{0.7}/0.7;
  - its oscillating partner.
- Least-squares coefficients: **1.001, 1.044, 1.003. Relative rms residual 0.8%.** S(h) is the Hardy–Littlewood singular series.
- For ζ, (A_Λ − ΣS(h)·x)/(H√x) stays in [−1.55, 1.49] (RH-sized; an illustration only).
- So **the prime-pair route sees an off-line zero at FIRST order x^β, not x^{2β−1}.** A power-saving averaged Hardy–Littlewood
  bound, error ≪ H x^θ, is at first order the statement ψ(x) − x ≪ x^θ.
- **Outcome: FAILS. It loops back to C1 (temperedness).** The moiré α > 1 side is the PNT error in disguise. This is a new, precise
  link between KT50 and F0. It is not a route.

### 4.4 O14, Q3's OPEN item: now known in a stronger form

- Maynard–Pratt 2206.11729 (CITED-READ):
  - Thm 4 / Cor. 5, p. 3: "half-isolated zeros satisfy [the] Density Hypothesis".
  - Lemma 24, p. 16: the Type II zeros number ≤ T^{2−2σ}(log T)^{O(1)}.
  - Their half-isolated condition (Def. 8–9, pp. 6–7) is a precise form of Q3's "locally dominant": no nearby zeros to the right
    or below.
  - So Q3's OPEN item is known, in more generality.
- **Workaround for "an upper bound only".** Make the detector a lower bound, via a power-sum inequality. Maynard–Pratt's Lemma 7
  (p. 5) already does this; it gives a lower bound for a sum over zeros.
- **New obstruction (CITED-READ, MP p. 5).** Vertical arithmetic progressions of zeros with common difference 2πci/log T defeat the
  detector for every Y < T^{1/c−ε}, and "some assumption of rigidity of real parts [is] necessary" (p. 3).
- **Attempt at level 2.** Exclude those progressions using the Li–Radziwiłł non-vanishing on progressions.
- **New obstruction.**
  - Li–Radziwiłł's progressions have fixed difference α, while Maynard–Pratt's shrink like 1/log T. Li–Radziwiłł also note that
    perturbations destroy their result: "minor perturbations of the arithmetic progression renders our result false" (p. 3).
  - Different scale. **FAILS.**
  - Even if it worked, it would still be an upper bound on N(σ, T), and WALL-2's "upper bounds cannot reach empty" stands.
- **Outcome: superseded by the literature. Not OPEN for us.**

### 4.5 O11 (KT48, escape 1: "heights distinct"), O12 and O15

- **O11. Workaround:** partial distinctness.
  - Lamzouri Thm 1.1 (CITED-READ, p. 3): at least 0.6552 of the zeros are c-isolated, hence simple, on the line, and of distinct
    height.
  - He also cites Alpöge–Furman 2608.13637 for "more than 2/3 … simple and on the critical line" (p. 4; second-hand, via Lamzouri).
  - So escape 1 holds for at least 65.5% of the zeros. Reaching 100% would still not be RH (a density-zero set is allowed: KT19,
    TW). **FAILS as an RH route.** It records the 2026 state of the art for escape 1.
- **O12 (KT49). Workaround:** a defect-weighted average. Weighting by a zero detector turns it into the β-weighted form factor,
  i.e. §4.1–4.3. **FAILS** (reduces to C3).
- **O15 (KT51). Workaround:** count, do not measure. That is Q4's deficit, already in place (Q4:94–113). **Known; nothing new.**

### 4.6 O18: the bilayer localiser, made rigorous for the fake

- **Workaround.** Replace Q3's parity lemma by Lamzouri's Prop. 4.1 (CITED-READ, p. 20). For F = b₁e^{iθ₁}L₁ + b₂e^{iθ₂}L₂, the
  number of odd-order zeros on the line in [T, 2T] is at least (1 − ε)N − #H₁ − #H₂, where H_j counts the zeros of L_j with a
  neighbour closer than 2π/((log T)(log log T)^{1/4}).
- So DH's off-line zeros are "paid for" by clustered zeros of its layers: a theorem-grade version of "off-line zeros live at
  interlacing failures" (Q3:451–467).
- **COMPUTED localiser test** (`p1_bilayer.py`; layers cached by Q3, read-only).
  - Clustered layer zeros: neighbour gap < c·mean.
  - At c = 0.5, 52% of DH's 84 off-line heights lie within ½ mean spacing of a clustered layer zero, against 21% for random heights.
  - At c = 0.3: 9.5% against 2.5%.
  - **That is 2.5–4× enrichment, close to Q3's 2×.** It is a counting bound, not a localiser.
- **Outcome: PARTIAL, and about the fake only.** ζ has one layer, so the mechanism has no ζ-side content. Lamzouri Thm 1.5 also
  gives at least 31% of DH-type zeros on the line, unconditionally: a positive-proportion statement that holds for the fake too.

### 4.7 O17: overlay (3) is (W)

- **Workaround.** A second scale: joint τ-recurrence of (ζ, L(s, χ)) via joint universality.
- **New obstruction.** Recurrence near a non-zero target is the trivial Voronin/Bagchi case (Q3:714–715). Near a zero it is a
  conditional lower bound: (W) per disc (CORE.md:48–49).
- **FAILS.** (W) is unchanged.

---

## 5. Chain C4 (priority 2): O19–O22, O29 and O30. A uniform Turing deficit that is not RH

### 5.1 O19 (KT46): three uniform statements that are not RH, each attempted

**W1: average and β-weighted deficits.**
- Unconditional (CITED-READ):
  - D(T) := N(T) − #(simple on-line zeros) ≤ (1 − 0.6552 + o(1))N(T) (Lamzouri Thm 1.1, p. 3);
  - Σ_{0<γ≤T, β>½}(β − ½) ≤ (0.0806 + o(1))T (Conrey, Lamzouri Lemma 3.2, p. 17).
- Both are uniform deficit statements that are not RH.
- **COMPUTED calibration** (`out/p1_beta_weighted_deficit.txt`; harness lists, float). Σ(β − ½) for each fake, divided by the
  ζ-strength constant 0.0806T:

  | object | T = 300 | T = 1000 | T = 2000 |
  |---|---|---|---|
  | DH | 0.047 | 0.077 | 0.101 |
  | EP5 | 0.59 | 0.64 | 0.67 |
  | EPQ2 | 1.31 | 1.40 | 1.41 |

  - DH satisfies the ζ-strength bound at this height, with its ratio rising. EPQ2 exceeds it.
  - The O(T) level is blind to DH. DH's off-line mass is expected to be ≫ T: positive density of zeros in strips for
    Davenport–Heilbronn-type sums, FROM MEMORY (Voronin), not load-bearing.
- **Sharpened target: Σ(β − ½) = o(T).**
  - It is open, not RH, and expected to separate ζ from DH, EP5 and EPQ2.
  - It cannot separate ζ from TW, which has one planted pair. By KT19/KT49 a density-type statement cannot imply RH.
  - **FAILS as an RH route. Recorded as an intermediate target.**

**W2: the deficit along the de Bruijn flow.**
- D_t(T) ≡ 0 for all T once t ≥ Λ_dBN, and Λ ≤ 0.2 (FROM MEMORY, Polymath15 / Platt–Trudgian). That is uniform and true.
- **Calibration:** the flowed DH Ξ-function is real-rooted for t ≥ Δ_DH²/2 (de Bruijn's strip theorem; FROM MEMORY). Blind.
- **Transfer to t = 0:** reason (c), by Lemma U (dq1/SYNTHESIS.md:17, 36) and the project's recorded "Λ bound does not bound β".
- **FAILS.**

**W3: two scales via Conrey–Iwaniec.**
- The transient false deficits at Lehmer pairs (KT45) are small gaps, which are Conrey–Iwaniec's input. Their conclusion is about
  Siegel zeros (CORE.md:29–33).
- **2026 frontier (CITED-READ, Durkan–Pearce-Crump):**
  - μ ≤ ½ unconditionally for every fixed primitive L (Thm 1, p. 1);
  - a positive proportion of gaps < ½ + ε, only under RH (Thm 2);
  - off-line pairs would force μ = 0 (p. 1).
- Conrey–Iwaniec need a COUNT ≫ T(log T)^{4/5} of gaps < ½(1 − 1/√log γ) at every T ≥ 2001. That is strictly below the frontier,
  and it is a count.
- **FAILS for RH** (wrong object). OPEN only as a Siegel-zero question, now within ε of the frontier.

### 5.2 O20 (KT44), O21 (KT45), O22 (KT47)

- **O20. Workaround:** gap size conditioned on the count. That is the deficit itself (Q4). Lamzouri's isolated zeros do not shrink
  the natural-hole floor, which is about large gaps. **FAILS / known.**
- **O21. Workaround:** an adaptive mesh with a Lehmer-pair certificate. Reuse `Q4/certs/lehmer_pair_7005.json` (ARB): refinement to
  mesh 1/40 resolves the false deficit. **WORKS at every finite height, as Q4 already shows (Q4:330–346). No uniform version:
  uniform = RH.**
- **O22. Workaround:** an adaptive η in the separation windings, or Arb boxes at the near-line DH zeros. Q4 already certified four
  near-line DH zeros (β − ½ = 0.016–0.045; Q4:245–250, ARB). **WORKS at finite height. No uniform version.**

### 5.3 O29 and O30

- **O29 (provenance).** Nothing in this memo rests on the FLINT high-height gap data, on h11000, or on G's FE beyond Q1's ARB
  certificate. Not re-certified, and not needed.
- **O30 (the Berzai 10× extension).** NOT done. The hand-off itself estimates hours (gate:93–94), and the budget is 30 minutes per
  job. Q4's DH run to 2000 took 5,073 s (Q4:204). A 10× extension needs our own N(T) to 20,000 plus sign counts. Left for a
  dedicated job: one band-parallel run of about 14 h on 2 cores, which needs the lead's approval.

---

## 6. Table: obstruction | workaround | outcome | next step

| # | Workaround attempted | Outcome | Next step |
|---|---|---|---|
| O1 | Re-weight or heat-damp ν (§3.1); additive coordinate (§3.3) | FAILS: QRH ladder / blind / restatement | none |
| O2 | One-sided Landau form (§3.2); zero-free lower bounds; Weil smoothing | FAILS at level 2 (GS cap, parity) and level 3 (Weil) | none |
| O3 | Two-sided sign in the strip class (§2.6) | PARTIAL: not blind, not a restatement; lands on G3 | via G3 (§7.1) |
| O4 | Positivity instead of stability (§2.1, KT40) | PARTIAL: escapes (a) | via G3 |
| O5 | Growth-tolerant class plus signs | PARTIAL: = G3 | via G3 |
| O6 | Unfold to unit density | FAILS: μ ≤ ½ (DPC) | none |
| O7 | Use FE-dependent properties | escapes (c) of KT43; = G3 | via G3 |
| O8 | Weaken P\* to Λ ≥ 0 + finitely many poles (G3) | PARTIAL: same conclusion, weaker hypotheses; no new ζ information | close the GAPs |
| O9 | Lemma G2 (all polynomial and rational grafts); Lemma G3 (all of A₁(1)) | WORKS mod the tie GAP (G3(b)); strong form OPEN | §7.1 steps 1–2 |
| O10 | Rigidity + positivity | PARTIAL: identification only (§2.5) | degree-2 graft form |
| O11 | Partial distinctness (65.5%, Lamzouri) | FAILS as a route; state of the art recorded | none |
| O12 | Defect-weighted averages | FAILS: reduces to C3 | none |
| O13 | α > 1 via the unconditional prime side; then prime pairs | FAILS: blind at every α (§4.1); pairs = ψ (§4.3, COMPUTED) | none (loop to O2) |
| O14 | Maynard–Pratt half-isolated; Li–Radziwiłł against progressions | superseded by literature; level 2 FAILS (scale mismatch) | none |
| O15 | Count instead of size | known (Q4) | none |
| O16 | G3 as the layer test | WORKS as calibration (degree 1, mod GAP) | with G3 |
| O17 | Joint universality | FAILS: (W) | none |
| O18 | Lamzouri Prop 4.1 bilayer bound | PARTIAL: fake only; 2.5–4× (COMPUTED) | none |
| O19 | Average / β-weighted deficit; flow deficit; CI small gaps | FAILS ×3 (blind / (c) / wrong object); o(T) target recorded | none for RH |
| O20 | Size conditioned on count | known | none |
| O21 | Lehmer-pair refinement | WORKS at finite height (ARB reused) | none |
| O22 | Adaptive separation windings | WORKS at finite height (ARB reused) | none |
| O23–O27 | Run G3 through KT38–KT42 | passes all five (§2.6) | none |
| O28 | G3 meets KT43's escape | passes as a property; vacuous as a mechanism | degree 2 |
| O29 | — | nothing here depends on it | none |
| O30 | Berzai 10× | NOT DONE (over budget) | lead: approve about a 14 h job |
| O31 | Use only the elementary direction | not needed | none |

---

## 7. The single most promising open workaround, and its next step

### 7.1 G3: degree-1 positivity rigidity, extended to the degree-2 graft class

**Why it is the best item.**
- It is the only workaround that does real work against the zoo: it excludes every graft, twist and layer fake at once, using
  only one-signed Bragg atoms plus a finite pole budget.
- It escapes (a) by construction.
- It directly answers the round's own core line (gate:71–72): positivity needs neither Ramanujan nor integrality, only a finite
  pole budget, in degree 1.

**Its limits.** It is an identification theorem. It says nothing about ζ's zeros. It is not progress on RH.

**Next concrete steps.**
1. **Close the tie GAP** in step 6, when several primes dividing q share σ_p = σ\*. Use Kronecker density of
   (t log p′)_{p′∈P\*} mod 2π along s_k, with the non-negativity of each local log-series. Then do the σ\* ≤ 0 sub-case of the
   strong form (H ≡ 1). This is a desk proof, under a day.
2. **Degree-2 graft form.** Run steps 2–7 with base B ∈ {ζ_K quadratic, ζ(s)L(s, χ_D)}. The inputs are a vertical-line density
   theorem for L(s, χ_D) and Li–Radziwiłł's L-function extension (their p. 3 remark), both read at source. The result: no
   positive-weight finite graft of a quadratic ζ_K has an off-line zero that is not already a zero of the base.
3. **bb review** of Lemmas G2 and G3. **Telperion:** the lead formalises G2's algebraic core and G3's step 1 (§8).
4. **Novelty check at source.** Look for "non-negative Λ in the Selberg class" in the Kaczorowski–Perelli literature. I did not find
   the statement in the parts I read; novelty is not claimed.

---

## 8. Telperion statement layer

**Telperion run (pure Python, from research-main; no lean or lake started).**

```
cd [Telperion checkout] && PYTHONPATH=src python3 -m telperion.cli prove \
  "729 - 2*(26145/10000)**6 - 2*(11475/10000)**6" --name G0tail
```

- Output: an emitted theorem g0tail stating 0 ≤ 1370213696841246543627/16000000000000000000 (≈ 85.6), by field_simp and positivity.
- This is Lemma G0's tail inequality, f(6) < 0.883 < 1 (Q1:470–471), re-checked exactly.
- It is the only certificate-shaped finite step in the chains above. The rest are analytic, or exact-integer COMPUTED.

**Lean statements for the lead** (statements only; to be built through leanlock and checked with Comparator).

```lean
-- T1 (Lemma G2, polynomial-graft core). An inverse-root multiset closed under a ↦ q/ā, with max modulus A > 1,
-- has power sums whose real parts exceed any 1 + O(B^k), B < A, infinitely often.  Dirichlet simultaneous
-- approximation is taken as a hypothesis (hDir) if it is not in Mathlib.
theorem graft_weights_neg_inf_often
    (a b : Finset ℂ) (A B : ℝ) (hA : ∃ z ∈ a, ‖z‖ = A) (hAmax : ∀ z ∈ a, ‖z‖ ≤ A) (hA1 : 1 < A)
    (hB : ∀ z ∈ b, ‖z‖ ≤ B) (hBA : B < A)
    (hreal : ∀ k : ℕ, (∑ z ∈ a, z ^ k).im = 0)
    (hDir : ∀ ε > 0, ∀ N : ℕ, ∃ k ≥ N, ∀ z ∈ a, ‖z‖ = A → ‖(z / A) ^ k - 1‖ < ε) :
    ∀ N : ℕ, ∃ k ≥ N, 1 + (∑ z ∈ b, z ^ k).re - (∑ z ∈ a, z ^ k).re < 0

-- T2 (Lemma G3, step 1). Positivity of Λ at all p ∤ q forces A = 0.
theorem base_is_zeta (A : ℝ) (q : ℕ) (hq : 0 < q)
    (h : ∀ p : ℕ, p.Prime → ¬ p ∣ q → ∃ m : ℤ, A * (Nat.totient q) * Real.log p = 2 * Real.pi * m) :
    A = 0

-- T3 (§4.3 identity, finite).
theorem pair_sum_swap (w : ℕ → ℝ) (x H : ℕ) :
    ∑ h ∈ Finset.Icc 1 H, ∑ n ∈ Finset.Icc 1 x, w n * w (n + h)
      = ∑ n ∈ Finset.Icc 1 x, w n * ∑ m ∈ Finset.Icc (n + 1) (n + H), w m

-- T4 (exact weights, decidable): for P = 1 - T + 3T², w₄ = 1 - p₄ = -6, where p_k are the Newton power sums.
theorem E1_weight4 : (1 : ℤ) - newtonPowerSum ![1, -1, 3] 4 = -6   -- newtonPowerSum: helper to be defined; by decide
```

T2 needs only that log p₁/log p₂ ∉ ℚ for distinct primes, i.e. p₁^{m₂} ≠ p₂^{m₁}. T3 is Finset.sum_comm plus reindexing. G3 as a
whole is not formalisable now: it rests on Raghunathan's Theorem 5.1 and on Ingham's density bound.

---

## 9. What is not new

- **Lemma G1, G, P\*, KT43:** WALL-6 Q1. Lemma G2 is the obvious algebraic extension of G1. G3's step 1 is the standard
  consequence of Kaczorowski–Perelli/Raghunathan. Landau's theorem and Pringsheim are classical. G3's novelty is not claimed.
- **The Landau-type one-sided criterion (§3.2):** classical in spirit (Landau; Ingham's oscillation chapter, FROM MEMORY).
- **The quasi-RH ladder** for exponential weights: a restatement of QRH(½ + δ).
- **§4.1's observation:** the content of BGST's own remark (p. 1), "neither requires nor provides any information". §4.3's identity
  is elementary. The TW calibration is new as a computation only.
- **Q3's OPEN item:** Maynard–Pratt 2206.11729 (2022) already prove a stronger statement.
- **The average-deficit bounds:** Lamzouri (2026), Conrey (1989). The small-gap frontier: Durkan–Pearce-Crump and Bondarenko–Heap
  (2026).
- **The bilayer counting bound:** Lamzouri Prop. 4.1. Our enrichment numbers only illustrate it.

Nothing in this memo is progress on RH. conjecture1_proved = False.

---

## 10. Continuation (lead's request, 2026-10-31): G3's tie GAP, the strong form, and the degree-2 graft class

This section was appended after the memo above was sent to the lead (md5 9aae4a49). Nothing above it has been edited. Labels and
rules are unchanged. All of this is unreviewed by bb.

**Sources for this section.**
- Lamzouri 2610.26841 §4, read at source this session (alphaXiv). Eq. (4.3), p. 21, quotes Selberg 1946: uniformly for σ ≥ ½,
  N(σ, T, χ) ≪_χ T^{1−c(σ−½)} log T, where N counts zeros with σ < Re s ≤ 1 and 0 < Im s ≤ T. Selberg's paper itself is not on
  arXiv, so this is a CITED-READ secondary statement.
- Guth–Maynard p. 2 (Ingham's bound (1.2)) and p. 50 (the Vinogradov–Korobov zero-free region), CITED-READ.
- Li–Radziwiłł Thm 4 and the extension remark, p. 3, CITED-READ.
- Raghunathan Thms 4.3, 5.1 and 7.1, pp. 9, 12, 17, CITED-READ.

No new computation was run. Every step below is a desk proof.

### 10.1 The tie GAP is closed by a Fejér-kernel positivity lemma (PROVED)

**Setting.** As in §2.3:
- Φ(s) = Π_{p∈S} F_p(s), with S a finite set of primes.
- log Φ = Σ_{p∈S} Σ_{j≥1} b_{p,j} p^{−js}, all b_{p,j} ≥ 0, with abscissa σ\* < ∞.
- Φ is meromorphic on ℂ.

Write −Φ′/Φ(s) = Σ_{p∈S} A_p(s), where A_p(s) := Σ_j j(log p) b_{p,j} p^{−js}. For real σ > σ\*, A_p(σ) ≥ 0.

**Lemma F (Fejér).** Let e₀ ≥ 1 be the order of the pole of Φ at σ\* (Landau, §2.3 step 4). Then there are a prime p₁ ∈ S and a
constant a > 0 such that, writing s_k := σ\* + 2πik/log p₁ and e_k := (pole order of Φ at s_k; negative for a zero),
#{|k| ≤ K : e_k ≥ 1} ≥ (a/e₀)(K + 1) for every K. **So Φ has poles on a positive-density subset of the p₁-row**, whether or not
other primes in S tie at σ\*.

**Proof.**
1. **A prime with positive weight.** Since Φ has a pole of order e₀ at σ\*, (σ − σ\*)Σ_p A_p(σ) → e₀ as σ ↓ σ\*. The sum is
   finite and every term is ≥ 0, so some p₁ has a := limsup_{σ↓σ\*} (σ − σ\*)A_{p₁}(σ) ≥ e₀/|S| > 0.
2. **The shifted log-derivative.** Put τ_k = 2πk/log p₁. The p₁-terms are invariant: p₁^{−j(σ+iτ_k)} = p₁^{−jσ}.
   - For σ > σ\*: −Φ′/Φ(σ + iτ_k) = A_{p₁}(σ) + B_k(σ), where B_k(σ) := Σ_{p≠p₁} Σ_j c_{p,j}(σ) ω_p^{jk}.
   - Here c_{p,j}(σ) = j(log p) b_{p,j} p^{−jσ} ≥ 0 and ω_p := e^{−2πi log p/log p₁}.
   - Φ is meromorphic at s_k, so approaching horizontally gives (σ − σ\*)(A_{p₁}(σ) + B_k(σ)) → e_k.
   - Also |B_k| ≤ B₀, so |e_k| ≤ e₀.
3. **Fejér weights.** Put w_k := 1 − |k|/(K + 1) for |k| ≤ K. For every real x, Σ_{|k|≤K} w_k e^{ikx} = F_K(x) ≥ 0 (the Fejér
   kernel). Hence Σ_{|k|≤K} w_k B_k(σ) = Σ_{p≠p₁,j} c_{p,j}(σ) F_K(−2πj log p/log p₁) is real and ≥ 0.
4. **The inequality.** Weighting step 2 and summing over the finitely many k:
   Σ_{|k|≤K} w_k e_k = lim_{σ↓σ\*} [(K + 1)(σ − σ\*)A_{p₁}(σ) + (σ − σ\*)Σ_k w_k B_k(σ)] ≥ (K + 1)a.
   The limit exists because the left-hand side is a finite sum of convergent terms, and the second bracketed term is ≥ 0.
5. **Counting.** Since e_k ≤ e₀, the left-hand side is ≤ e₀·#{|k| ≤ K : e_k ≥ 1}, which gives the bound. ∎

**Consequence for §2.3 step 6.** Use Lemma F's p₁-row in place of "the unique maximal prime".
- Since σ\* > ½ > 0, Π_{p∈S}(1 − p^{−s}) has no zeros on Re s = σ\*, so H = F/ζ has poles at those s_k.
- F = ζH has a pole at s_k unless ζ has a zero there of multiplicity ≥ e_k.
- The zeros of ζ (with multiplicity) on Re s = σ\* with |Im| ≤ 2πK/log p₁ number o(K):
  - for ½ < σ\* < 1, Ingham's bound at σ\* − ε > ½ (GM (1.2), CITED-READ);
  - for σ\* = 1, the Vinogradov–Korobov zero-free region (GM p. 50, CITED-READ). This replaces the FROM MEMORY "ζ(1 + it) ≠ 0"
    of §2.3.
- So F has ≥ (a/e₀)(K + 1) − o(K) poles, which contradicts (P2).

**Lemma G3(b) now holds with no tie hypothesis.** Every F ∈ A₁(1) with Λ_F ≥ 0 is ζ times a finite graft, and every zero of F
with Re s > ½ is a zero of ζ. **The weak form is PROVED.**

### 10.2 The strong form F = ζ (H ≡ 1): case analysis on σ\*

Assume F ∈ A₁(1), Λ_F ≥ 0, F of finite order (standard in S♯; used only in case (v)), and S ≠ ∅. If σ\* > ½, the weak form already
gives a contradiction, so assume σ\* ≤ ½.

**(i) 0 < σ\* < ½: impossible (PROVED).**
- Lemma F gives poles of H on a positive-density part of the p₁-row; the factors (1 − p^{−s}) are non-zero on Re s = σ\* > 0.
- ζ's zeros on Re s = σ\* mirror, by the functional equation, to Re s = 1 − σ\* > ½, where they are o(T) (Ingham, with
  multiplicity).
- So F has infinitely many poles: a contradiction.

**(ii) σ\* < 0: impossible (PROVED).**
- Every F_p (p ∈ S) has log-radius > 1. So Φ is holomorphic and non-vanishing near Re s = 0, and H has a zero at every
  s_k = 2πik/log p, k ≠ 0, from the factor (1 − p^{−s}). Hence F(s_k) = 0.
- The functional equation (P3) is Φ_F(s) = ωΦ̄_F(1 − s), with Γ-factor G as in Raghunathan (1.1). The zeros and poles of G lie
  on finitely many horizontal lines, and a vertical row meets each of them at most once. So F(1 + 2πik/log p) = 0 for all but
  finitely many k.
- On Re s = 1, H = Π F_p(p^{−s})(1 − p^{−s}) is a convergent product of non-zero factors. So ζ would vanish on a positive-density
  part of a vertical progression on Re s = 1, contradicting the Vinogradov–Korobov region (GM p. 50).

**(iii) σ\* = −∞ (every log F_p entire):** the argument of (ii), verbatim. Impossible unless S = ∅, i.e. F = ζ.

**(iv) σ\* = ½.**
- **Single-prime row.** Suppose the pole set from Lemma F is the whole row. That holds when S = {p}, since then Φ =
  F_p(p^{−s}) is (2πi/log p)-periodic and e_k = e₀ for all k.
  - Then F has a pole at every s_k = ½ + 2πik/log p, except where ζ(s_k) = 0.
  - By Li–Radziwiłł Thm 4 (CITED-READ p. 3; α = 2π/log p, β = 0), at least ⅓ + o(1) of these points are not zeros of ζ.
  - So there are infinitely many poles: **impossible (PROVED).**
- **Multi-prime S.** Lemma F gives only a Fejér density a/e₀ ≥ 1/|S| of poles. Li–Radziwiłł's ⅓ non-vanishing, which counts
  without multiplicity, does not force the two sets to meet.
  - **GAP.** Closing it needs either "e_k ≥ 1 for all large |k|" or a density-one non-vanishing of ζ on vertical progressions.
  - Li–Radziwiłł state that density one is known only under RH and the pair-correlation conjecture (Ford–Soundararajan–Zaharescu,
    cited on their p. 3).
  - This is the vertical-arithmetic-progression barrier that Maynard–Pratt also meet (their p. 5).

**(v) σ\* = 0.**
- **On the rows.** For a prime p ∈ S and k ≠ 0, H has order −e_k + 1 at s_k = 2πik/log p, since only the factor (1 − p^{−s})
  vanishes there.
  - If e_k ≥ 2, F has a pole: ζ(s_k) ≠ 0, because a zero of ζ on Re s = 0 mirrors to Re s = 1.
  - If e_k ≤ 0, F has a zero, which the functional equation moves to Re s = 1, as in (ii).
  - Both happen for only o(K) values of k. So e_k = 1 for all but o(K) values of k, on every row.
- **Single prime (PROVED, using finite order).**
  - Here V(T) := F_p(T)(1 − T) is holomorphic and non-vanishing on |T| < 1. Its zeros or poles on |T| = 1 would give zeros or
    poles of F on the periodic set Re s = 0. Poles are finitely many by (P2). Zeros move by the functional equation to Re s = 1,
    where a periodic infinite set contradicts the Vinogradov–Korobov region. So there are none.
  - By the functional equation, the divisor of H in Re s < 0 lies on finitely many horizontal lines. It is also periodic, so it is
    empty.
  - So H = V(p^{−s}) is entire and non-vanishing, and of finite order as a quotient of finite-order functions. Hadamard gives
    H = e^{αs+β}. Periodicity and H(σ) → 1 as σ → +∞ force α = 0 and β ∈ 2πiℤ, so **H ≡ 1.**
- **Multi-prime S: GAP.** The divisor of H on Re s = 0 is only known to be o(T), not finite, so the periodicity step is
  unavailable.

**Strong-form status.**
- PROVED when S is a single prime (q a prime power), using finite order in case (v).
- PROVED for all S when σ\* ∉ {0, ½}.
- The multi-prime cases σ\* = ½ and σ\* = 0 remain GAPs.
- These gaps do not affect calibration: the weak form already guarantees no off-line zeros beyond ζ's.

**Remark (a second route to the strong form, not load-bearing).** If H = F/ζ is known to have finitely many poles and to lie in
A♯, then Raghunathan Thm 4.3 (CITED-READ p. 9) makes H a Dirichlet polynomial supported on n | Q₁.
- With the Euler product, H = Π_p P_p(p^{−s}) with each P_p a polynomial.
- The degree-0 functional equation splits prime by prime, because the p^{−s} are algebraically independent.
- Lemma G2, with the pole of (1 − T)^{−1} as the only allowed denominator, then forces every P_p = 1, so H ≡ 1.
- So every residual GAP reduces to one question: **can poles of H hide inside zeros of the base on a vertical progression?**
  - Off Re s = ½, the density theorem says no.
  - On Re s = ½, it is the Li–Radziwiłł / Maynard–Pratt progression question.

### 10.3 The degree-2 graft class over quadratic ζ_K (weak form PROVED; strong form PARTIAL)

**Base.** B(s) := ζ(s)L(s, χ_D), with χ_D a real primitive quadratic character. For fundamental D this is ζ_K, K = ℚ(√D), so the
lead's two bases are one object. Its weights Λ_B(p^k) = log p·(1 + χ_D(p)^k) are ≥ 0.

**The degree-2 graft class 𝒢₂(B).** F has:
- absolute convergence on Re s > 1;
- finitely many poles;
- a Γ-type functional equation, as in Raghunathan's (P3);
- an Euler product;
- F_p = B_p for p ∉ S, with S a finite set of primes.

**Why the graft shape is assumed, and why that obstruction stays.** For degree 2 there is no Kaczorowski–Perelli/Raghunathan
structure theorem: Raghunathan classifies d ≤ 1, and KP's d < 2 results leave d = 2 open. So the graft shape cannot be derived as
it was in degree 1.
- **Attempted way around: Raghunathan Thm 7.1** (CITED-READ p. 17). If F₁ ≠ F₂ ∈ A(1), with all twists of F₁ holomorphic on
  Re s = 1 and all twists of F₂ non-vanishing there, then F₁/F₂ of degree in [0, 1] has infinitely many poles.
  - Applied to F₁ = F, F₂ = B (quotient of degree 0), it would give F = B for any F whose F/B has finitely many poles, i.e. the
    graft class, with no positivity at all.
  - But it needs the twist hypotheses on F, which an arbitrary positive-weight candidate does not supply.
  - So positivity (this lemma) and twist control (Thm 7.1) are two independent ways to kill grafts. **No derivation of the graft
    shape from positivity alone was found: the degree-2 structure obstruction stands. OPEN.**

**Lemma G3₂ (weak form).** If F ∈ 𝒢₂(B) and Λ_F ≥ 0, then every zero of F with Re s > ½ is a zero of B. So GRH_F ⇔ GRH for ζ_K.

**Proof.** §2.3 steps 2–7 and §10.1, verbatim, with ζ replaced by B. The changes:
- H := F/B = Φ·Π_{p∈S}(1 − p^{−s})(1 − χ_D(p)p^{−s}), whose extra factors vanish only on Re s = 0.
- log Φ converges for Re s > 1, because F's coefficients dominate.
- An off-line zero of H forces σ\* > ½. Landau gives the pole at σ\*, and Lemma F gives a positive-density pole set on the
  p₁-row.
- Those poles must be zeros of B with multiplicity. On Re s = σ\* ∈ (½, 1], the zeros of B with |Im| ≤ T number o(T):
  - for ζ, Ingham / Vinogradov–Korobov (GM, CITED-READ);
  - for L(s, χ_D), Selberg's bound N(σ\* − ε, T, χ) ≪ T^{1−c(σ\*−ε−½)} log T = o(T) (Lamzouri (4.3), CITED-READ). Taking
    ε > 0 small covers zeros exactly on the line Re s = σ\*, and σ\* = 1 is included.
- That contradicts the finite pole budget. ∎

**Calibration.**
- Every zoo fake is outside 𝒢₂(B): DH and EP5/EPQ2 (no Euler product; Λ indefinite), G (infinitely many poles), TW (no
  functional equation).
- Note that EP5 is the Epstein zeta of x² + 5y². It is a combination of Hecke L-functions over ℚ(√−5), not a graft of
  ζ_{ℚ(√−5)}: it fails the Euler-product axiom, not this lemma.
- The twist control L(s, χ₅)·ζ(s), i.e. B with a complex character, has Λ ∉ ℝ_{≥0}. It is excluded only through positivity,
  which is consistent with escaping (a).
- ζ_K itself: the lemma claims nothing beyond "no extra off-line zeros". That is consistent with the verified zeros (Platt;
  Watkins; Lu–Zaman–Zhao, as recorded in CORE.md:42–43).

**Strong form F = B.**
- **σ\* ∈ (0, ½): PROVED.** The functional equation of B mirrors the zeros to Re s = 1 − σ\* > ½, where the density bounds apply.
- **σ\* < 0, and the entire case: PROVED.** As in §10.2 (ii)–(iii): F has zeros on Re s = 0, the functional equation moves them
  to Re s = 1, and there B vanishes only on an o(T) set.
- **σ\* = 0, single prime: PROVED** (as §10.2 (v), with B in place of ζ; finite order assumed).
- **σ\* = ½: GAP, even for a single prime.** At s_k = ½ + 2πik/log p, F avoids a pole only if ζ(s_k)L(s_k, χ_D) = 0.
  - Li–Radziwiłł give ≥ ⅓ non-vanishing for each factor separately. Their p. 3 says the method "extend[s] without modification"
    to Dirichlet L-functions.
  - But ⅓ + ⅓ < 1, so the union bound leaves no common non-zero point.
  - **Way around (attempted on paper; not completed):** a mollified discrete second moment of the product ζ·L(χ_D) along the
    progression, i.e. Li–Radziwiłł's Thm 3 / Prop 3 with mollifier M_θ for ζ_K, would give a proportion c > 0 of points where
    ζ_K ≠ 0.
  - Their Proposition 1 handles a general twisting polynomial B(s), but the mollified moment of a degree-2 product needs the
    twisted fourth-moment-type input for ζ·L(χ). That is beyond what I read at source.
  - **OPEN.**

### 10.4 Outcomes, and updated table rows

| item | outcome | the new obstruction, if any |
|---|---|---|
| G3 tie GAP (step 6) | **WORKS**: Lemma F (Fejér positivity), PROVED | — |
| G3(b), the weak form, in A₁(1) | **PROVED** (no remaining gap) | — |
| G3, the strong form F = ζ | **PARTIAL**: PROVED for q a prime power (finite order assumed at σ\* = 0) and for σ\* ∉ {0, ½}; GAP for multi-prime S at σ\* ∈ {0, ½} | poles hiding in zeros of ζ on a vertical progression (the LR/MP barrier) |
| G3₂, weak form, degree-2 graft class over ζ_K | **PROVED** (Selberg via Lamzouri (4.3); Ingham/VK via GM) | the graft shape is assumed: no degree-2 structure theorem (OPEN) |
| G3₂, strong form | **PARTIAL**: σ\* ≠ ½ cases PROVED; σ\* = ½ GAP | joint non-vanishing of ζ·L(χ_D) on vertical progressions (Li–Radziwiłł's ⅓ each is not enough) |

**Updated rows for the §6 table.**
- O9: WORKS (weak form, all of A₁(1) and the degree-2 graft class).
- O8 / O28: the KT43 escape clause is now a theorem in degree 1 and in degree-2 graft form.
- Every residual GAP is in the strong form only, which does not matter for calibration.

**Changes to §2.3 that this section supersedes.**
- Step 6's GAP is closed by Lemma F.
- Step 7's "ζ(1 + it) ≠ 0 (FROM MEMORY)" is replaced by the Vinogradov–Korobov region (GM p. 50, CITED-READ).
- §2.3's "Remark (stronger form, OPEN)" is replaced by §10.2.

### 10.5 What this means for the programme, and the next step

**What it means.**
- With Lemma F, positivity of the Bragg atoms plus a finite pole budget **excludes every graft fake**, in degree 1 (all of A₁(1))
  and in degree-2 graft form around every quadratic ζ_K.
- The calibration set for any positivity-based mechanism is therefore exactly the genuine positive-weight L-functions:
  - ζ in degree 1;
  - ζ_K, ζ², L(f × f̄) and the like in degree 2, plus any undiscovered non-graft degree-2 Euler product.
- That is CORE's uncalibrated core (CORE.md:8–24), now shown to be **silent by theorem against grafts**, not merely by the absence
  of a known calibrator.
- Not progress on RH. No zero of ζ or ζ_K moves.

**The next concrete step (the one I recommend).**
- Write a positivity analogue of Raghunathan Thm 7.1 for a degree-0 quotient F/B:
  - assume F ∈ A₂ with an Euler product, Λ_F ≥ 0 and finitely many poles;
  - replace the twist hypotheses on F by the Fejér/Landau argument of §10.1;
  - aim to derive the graft shape (F/B supported on finitely many primes).
- The step to attempt first: show that a degree-0 quotient of two positive-weight Euler products with finitely many poles has
  Euler factors F_p/B_p = 1 for all but finitely many p.
  - Raghunathan's proof of Thm 5.1 gets this from the periodicity of a_n n^{−iA}.
  - In degree 0 the analogue is Thm 4.3 (A♯₀ = Dirichlet polynomials on n | Q₁). That applies as soon as F/B is known to have
    finitely many poles.
  - So the real content is again pole control, i.e. the progression question on Re s = ½.
- Desk work, about a day. Its outcome would turn G3₂'s graft hypothesis into a theorem, or locate exactly where degree 2 fails.

**Optional, smaller step.** The σ\* = ½ strong-form GAP needs a positive proportion of non-vanishing of ζ·L(χ_D) on a vertical
progression: Li–Radziwiłł's method for a degree-2 product. This is cosmetic for calibration and is not recommended ahead of the
step above.

Nothing in §10 is progress on RH. conjecture1_proved = False.

---

## 11. Continuation 2 (lead's request, 2026-10-31): a positivity analogue of Raghunathan Thm 7.1, and the RH-facing check

This section was appended after §10 (memo md5 0e0af33d). Nothing above it has been edited. Labels and rules are unchanged. All of
it is unreviewed by bb.

**Sources.**
- Raghunathan 2005.11381, CITED-READ: Thm 4.3 (p. 9; proof p. 11), Thm 7.1 (p. 17), Thm 5.1 (p. 12).
- Records, quoted with file:line:
  - wall5/D2/archimedean.md (`d2`);
  - wall4/S/selberg.md (`s`);
  - wall7/I/integrality.md (`i`);
  - wall9/F/finite_exceptions.md (`f`);
  - wall5/D1/position_twist.md (`pt`);
  - wall8/B/divisor_positivity.md (md5 f5b966e5, `b8`);
  - wall8/gates/gate0.md (`g8`);
  - dq1/X0/matrix.md (md5 27f78585, `x0`).

No computation was run. Every step below is a desk proof.

### 11.1 The positivity analogue of Raghunathan Thm 7.1 (Theorem P7.1: PROVED; it derives the graft shape, conditionally)

**What Raghunathan's Thm 7.1 says** (CITED-READ, p. 17). Let F₁ ≠ F₂ be in A(1), with every twist F₁,S(s, χ) holomorphic on
Re s = 1 and every twist F₂,S(s, χ) non-vanishing there. Then F₁/F₂, of degree in [0, 1], has infinitely many poles. The proof
runs through Thm 5.1, i.e. twist control.

**Theorem P7.1 (positivity comparison).**

*Hypotheses.*
- F and B are in A(1) (Raghunathan's (P1)–(P4)): absolute convergence on Re s > 1, finitely many poles, a Γ-type FE, and an Euler
  product.
- d_F = d_B.
- The local inverse roots of B have modulus ≤ 1 at every prime. Example: B = ζ_K = ζ(s)L(s, χ_D), with local factors
  (1 − T)^{−1}(1 − χ_D(p)T)^{−1}.
- Λ_F(p^k) ≥ 0 at every prime power.

*Conclusion.* If F/B has only finitely many poles, then F = B. Equivalently, if F ≠ B, then infinitely many zeros of B (with
multiplicity) are not zeros of F.

*Proof.*
1. **H := F/B is in A♯₀.**
   - (P1): 1/B = Π_p B_p^{−1} has coefficients ≪ d(n), so H = F·B^{−1} converges absolutely on Re s > 1. Here (P1) is read as
     "absolutely convergent in a right half-plane"; Raghunathan's own conclusion for A♯₀ (Dirichlet polynomials, abscissa −∞)
     shows this is the intended reading.
   - (P2): this is the hypothesis.
   - (P3): divide the FEs of F and B. The result is an FE with Γ-ratio G_F/G_B, which A♯ allows (r′ > 0), and of degree
     d_F − d_B = 0.
2. **H is a Dirichlet polynomial supported on the divisors of an integer Q₁.**
   - This is Raghunathan Thm 4.3 (CITED-READ, p. 9): A♯₀ consists of Dirichlet polynomials Σ_{n|Q₁} a_n n^{−s}.
   - His proof (p. 11) also gives the clean FE H(s) = ωQ₁^s H̃(1 − s).
   - **The graft shape is derived here.** H's coefficients are multiplicative, since F and B have Euler products. A coefficient
     supported on n | Q₁ forces H_p ≡ 1, i.e. F_p = B_p, for every p ∤ Q₁.
3. **The FE splits prime by prime (PROVED, elementary).**
   - Write the FE as a_m = ω·c(m)·ā_{Q₁/m} for m | Q₁, where c(m) is a positive monomial in m and Q₁ fixed by the normalisation.
     Combined with multiplicativity, this gives, for each p | Q₁ with e_p = v_p(Q₁), a relation
     a_{p^j} = ω_p p^{j − e_p/2} ā_{p^{e_p − j}} (0 ≤ j ≤ e_p, |ω_p| = 1).
     To see it, take m equal to p^j times the full prime-power parts of Q₁ at the other primes; the factors from those primes
     are then fixed constants.
   - So H_p(T) := Σ_j a_{p^j}T^j has degree exactly e_p (a_{p^{e_p}} = ω_p p^{e_p/2}a₁ ≠ 0).
   - Its zeros pair as T₀ ↔ 1/(pT̄₀), so its inverse roots α pair as α ↔ p/ᾱ, and max|α| ≥ √p > 1.
4. **Positivity kills every H_p (PROVED; Pringsheim, as in Lemma G1; no Dirichlet approximation needed).**
   - The full local factor F_p(T) = B_p(T)H_p(T) has log F_p = Σ_k Λ_F(p^k)T^k/(k log p) with non-negative coefficients.
   - The radius of convergence of log F_p is the distance from 0 to the nearest zero or pole of F_p. That is
     min(1, 1/max|α|) = 1/max|α| ≤ p^{−½} < 1.
   - By Pringsheim, the point T = ρ = 1/max|α| is singular, and F_p = exp(log F_p) ≥ 1 on [0, ρ). So F_p has a POLE at ρ (it
     cannot be a zero).
   - But the only poles of F_p are those of B_p, which lie on |T| = 1 > ρ. Contradiction. Hence H_p has no zeros. Since
     H_p(0) = 1 and H_p is a polynomial, H_p ≡ 1.
5. So H ≡ 1, and F = B. ∎

**Remarks.**
- Step 4 also replaces the FROM MEMORY Dirichlet-approximation step of Lemma G2 (§2.2) by Pringsheim, for polynomial grafts. In the
  rational case of G2 the same argument shows directly that a pole must sit at |T| ≤ p^{−½}.
- **The comparison with Thm 7.1 is exact.** The same conclusion (F ≠ B ⇒ F/B has infinitely many poles) follows from either:
  - Raghunathan's twist control on F's twists; or
  - positivity of Λ_F plus B having inverse roots of modulus ≤ 1.

  **Positivity is a substitute for twist control.** It is not twist-invariant, so it escapes (a), as before.
- With B = ζ in degree 1, Theorem P7.1 gives the strong form of G3 directly whenever H = F/ζ has finitely many poles (the §10.2
  remark, now with a complete proof).

**Can the graft shape be derived WITHOUT the hypothesis "F/B has finitely many poles"? Attempted; FAILS.**
- *Level 1.* Positivity alone, in degree 2.
  - Λ_F ≥ 0 gives Landau: −F′/F is singular at its abscissa σ_c, and F(σ) ≥ 1 on (σ_c, ∞), so F has a real pole at σ_c ≤ 1.
    That is all.
  - There is no degree-2 periodicity theorem. Raghunathan's Thm 5.1 gets the periodicity of a_n n^{−iA} only in degree 1, and
    Kaczorowski–Perelli's d < 2 results leave d = 2 open.
  - **Obstruction: degree-2 structure theory.**
- *Level 2.* Choose B adapted to F: find a known L-function whose Euler factors agree with F's at almost all p. That is a
  strong-multiplicity-one / converse-theorem problem, which positivity does not address. **FAILS** (outside budget, and not a
  positivity question).
- **Net: PARTIAL.** The graft shape is derived exactly when F/B has finitely many poles. That hypothesis is the same pole-control
  question as §10.2's residual GAPs (can poles of H hide inside zeros of B?).

### 11.2 RH-facing check: which mechanisms on record were blocked ONLY by a graft fake?

**Method.** I searched the records for every place where a graft (H, ZP, ZP5, G, or D2's P₁(2^{−s})P₂(3^{−s})) is the refuting
calibrator, and asked whether a non-graft fake also refutes the same premises.

| record | what the graft blocked | other refuters of the same premises? | does G3 / P7.1 unblock it? |
|---|---|---|---|
| D2's ingredient row "FE + Euler product over ℚ-independent primes + integrality, no density → no known clean refuter" (d2:551–557, 564–568) | "Γ + FE + Euler product + Ramanujan + integer coefficients + a single pole does not imply RH" rests on **ZP and H only** (d2:566–568); DH/EP5 have no Euler product | none: ZP, ZP5 and H are the only refuters on record of "FE + EP + integer coefficients" (s:420–424, 561–562) | **yes, for the positive version.** ZP, ZP5 and H all have Λ < 0 at the grafted prime (§2.2). With Λ ≥ 0 added, G3 (degree 1) and G3₂ (degree-2 graft form) exclude every graft |
| D2's conjecture S-RH(ϑ₀) and its extremality (d2:655–666) | "H and ZP attain β = ϑ₀ exactly. Local-factor grafts sit on the line … A refutation would need an object in S(ϑ₀) that is not a local graft" | none | **yes, for the positive version**: S⁺(ϑ₀) := S(ϑ₀) ∩ {Λ ≥ 0} has no graft extremals, by G3 |
| KT43's escape clause and P\* minus {single pole, Ramanujan, ϑ < ½} (Q1:589–595) | G alone (Q1:592–593) | none in the zoo | **yes**: G3 replaces {single pole, Ramanujan} by "finitely many poles" in degree 1 |
| KT52, the layer test (Q3:780–786) | G (superposed crystal layer) and TW (shifted copies) | TW, which G3 excludes through the FE | **yes**, for Euler product + Λ ≥ 0 + FE + finitely many poles (§2.6) |
| KT55's mandatory G-calibration of integrality mechanisms (i:356) | "zero-blind and pole-blind": G's output is identical to ζ's | **yes**: the Gelfond–Schnirelman cap c ≤ 0.86441 (KT55 steps 2–3) blocks independently | **no**: a level-0 integrality step cannot use a pole budget, which is analytic data |
| WALL-9 F §2.6: G as a non-example of "plant ONE off-line zero by a one-prime graft" (f:264–270) | not a blocker (a non-example) | — | — |
| WALL-8 B: G fails KT59 step 1 (b8:411–412, 431) | not a blocker (G is excluded) | — | — |
| X0 M6 and M9 (x0:384–400, 456–466) | already use G3 | — | (X0's own) |

**Attempt on the unblocked rows (rows 1–4 collapse to the same statement).** Take the positive row:
"Γ-FE + Euler product + Λ ≥ 0 (+ integer coefficients, optional) + finitely many poles ⇒ GRH". This is the strongest form of rows
1–4.
- **Degree 1 (PROVED).** By G3 together with Raghunathan Thm 5.1, every such F is ζ·H with H a finite graft, and its off-line
  zeros are exactly ζ's. So the row is **equivalent to RH for ζ**.
  - The graft blockers are gone, but what remains is RH itself. This is reason (c): the class's only "free" member is ζ.
  - It is also KT53(a): a ζ-only proof, with an empty calibration set **by theorem** (G3), not merely by absence.
- **Degree 2, graft form (PROVED: G3₂ and P7.1).** Every positive-weight member that is a graft of ζ_K is ζ_K itself, or carries
  only ζ_K's off-line zeros. So the row is **GRH for every quadratic ζ_K**, which is KT53(b) / KT60 "Siegel first" (CORE.md:20–24).
- **Degree 2, non-graft:** open, and blocked by the structure obstruction of §11.1.
- **Outcome: FAILS as an RH route. The rows are unblocked into the core, not into a route.**
  - The graft fakes were the only thing standing between these rows and CORE's uncalibrated core. With them gone (by theorem),
    the rows ARE the core: RH in degree 1, Siegel-hard GRH for ζ_K in degree 2.
  - This sharpens CORE's "an empty calibration set is never 'passed'" (CORE.md:42–43): for these rows the set is empty by theorem.
- **Recorded for X0** as "blocker-to-solution, closed loop". Grafts were the blocker. G3 removes them. The removal exposes the core,
  with no route.

### 11.3 Where the G3 mechanism does transfer: Landau positivity in the D-arith problem (one-signed integer systems; PROVED)

While checking WALL-8 B (b8, g8:29–35), I found that the Landau/Pringsheim engine behind G3 settles the D-arith question in the
**one-signed** sub-class. WALL-8's verdict, "Divisor control from positivity is a transfer, not a source" (g8:35), concerned the
Heilbronn/Frobenius mechanism (Lemma B1, Prop B2). It did not consider one-signed alterations.

**Setting** (D-arith, pt:160–170).
- m: ℙ → ℤ_{≥0} is bounded, and ζ_{P_m} = Π_p(1 − p^{−s})^{−m_p}.
- N_{P_m}(x) = Ax + O(x^{θ+ε}) with 0 ≤ θ < ½, used in its Mellin form (KT64): ζ_{P_m} is holomorphic on Re s > θ except for a
  simple pole at 1 with residue A > 0.
- F_m := ζ_{P_m}/ζ, which is meromorphic on Re s > θ. A **planted zero** is a zero of F_m.

**Lemma D⁺ (additions only, m_p ≥ 1 for every p).** F_m is holomorphic and zero-free on Re s > θ. So there are no planted zeros
in Re s > θ, which is stronger than D-arith(θ)'s 2θ. There are also no poles there, so (pt:197–200)'s gaps (a) and (b) both close.
As a by-product, the added primes are sparse: Σ_{m_p≥2} p^{−σ} < ∞ for every σ > θ.

*Proof.*
1. log F_m = Σ_p (m_p − 1)Σ_k p^{−ks}/k has non-negative coefficients and converges for Re s > 1 (m is bounded). Let σ₊ be its
   abscissa.
2. Suppose σ₊ > θ. Then F_m is meromorphic at σ₊, and F_m(σ) = exp(log F_m(σ)) ≥ 1 for real σ > σ₊. By Landau, log F_m is
   singular at σ₊. A regular non-zero value there would continue the series, and a zero is impossible since F_m ≥ 1 nearby. So
   F_m has a pole at σ₊.
3. That pole is impossible:
   - If σ₊ = 1: F_m(1) = A/1 = A is finite. Here A ≥ 1, since N_{P_m}(x) ≥ ⌊x⌋ when m ≥ 1.
   - If θ < σ₊ < 1: ζ_{P_m} is holomorphic at σ₊, so the pole needs ζ(σ₊) = 0. But ζ has no zeros on (0, 1), because
     (1 − 2^{1−σ})ζ(σ) = Σ(−1)^{n+1}n^{−σ} > 0 (an alternating series with decreasing terms), so ζ(σ) < 0 there. PROVED.
4. Hence σ₊ ≤ θ. The series converges absolutely on Re s > θ, and there it equals log F_m by continuation, so F_m = exp(·) is
   holomorphic and non-zero there. ∎

**Lemma D⁻ (deletions only, m_p ∈ {0, 1}).** If F_m has a planted zero at β₀ + iγ₀ with β₀ > θ, then it also has a REAL planted
zero at some σ₀ ∈ [β₀, 1). **The rightmost planted zero of a deletion system is real: it is Siegel-shaped.** Consequently, for
deletion systems, D-arith(θ) holds iff there is no real planted zero in (2θ, 1).

*Proof.*
- F_m = 1/Φ₀ with Φ₀ := Π_{p∈A₀}(1 − p^{−s})^{−1}, where A₀ = {p : m_p = 0}. Here log Φ₀ has non-negative coefficients, and
  Φ₀ = 1/F_m is meromorphic on Re s > θ.
- A planted zero at ρ₀ is a pole of Φ₀, so the abscissa satisfies σ₀ ≥ β₀ > θ.
- By Landau, Φ₀ has a pole at the real point σ₀, i.e. F_m(σ₀) = 0.
- σ₀ = 1 is excluded because F_m(1) = A > 0. ∎

**Mixed systems** (some m_p = 0 and some m_p ≥ 2). F_m = Φ₊/Φ₀, and neither factor is known to continue on its own.
- **Obstruction.** Landau needs one-signed coefficients for a function known to be meromorphic.
- **Way around (PROVED, partial).** If either part has abscissa ≤ θ, that part is holomorphic and non-zero on Re s > θ. The other
  part is then meromorphic there, and D⁺ or D⁻ applies to it.
- So the genuinely open case is the one where both the added and the deleted primes have convergence exponent > θ.

**Calibration (records).**
- BDR-deletion (KT37) is a deletion system, and its planted zero is real, at α (KT64's wording: "a real zero of ζ_P at β").
  D⁻ predicts exactly this.
- PP(γ₁) (g8:61–73; m_p ∈ {0, 1, 2, 3}) is mixed, with poles at Re s = ½. That is consistent with D⁺ and D⁻ being one-signed only.
- TW has non-integer weights and is outside the class.
- The Dedekind instance (KT58): ζ_K's ideal system has relative divisor L(s, χ_D), whose log-coefficients χ_D(p^k)/k have mixed
  sign. So it is **mixed**, which is exactly where a Siegel zero can live.
- D⁺ and D⁻ extend verbatim to ℕ-support systems with one-signed alterations m_{p,k} − δ_{k,1}, using the same two facts: Landau,
  and ζ ≠ 0 on (0, 1).

**What it means.**
- The D-arith wall is now located in the **mixed** class.
  - Additions alone can never plant a zero to the right of θ.
  - Deletions plant only Siegel-shaped (real, rightmost) zeros.
  - The Dedekind instance, the paradigm Siegel case, is mixed.
- This is a genuine transfer, "one route's solution is another's blocker": WALL-8 B's "positivity is not a source" is refined to
  "positivity is a source in the one-signed classes, and the obstruction is sign mixing".
- **Not RH-facing.** D-arith does not contain RH (pt:173–185). It sharpens the Beurling side of CORE's core (integer multiplicities
  with (F) at θ): every calibrator there must be a deletion with a real planted zero, or a mixed system.
- Novelty is not claimed. Both lemmas are elementary, and BDR or Diamond–Zhang may contain them; I did not find them in the records
  or in the sources read this session.

### 11.4 Outcomes

| item | outcome | the new obstruction |
|---|---|---|
| Theorem P7.1 (positivity analogue of Raghunathan 7.1) | **WORKS** (PROVED): if F/B has finitely many poles, then F = B, with the graft shape derived on the way | — |
| Deriving the graft shape unconditionally in degree 2 | **FAILS** at levels 1–2 | degree-2 structure theory, or strong multiplicity one (outside positivity) |
| RH-facing check: graft-only blockers | **found** (the D2/S rows; KT43; KT52); unblocking **FAILS as a route**: the rows collapse to RH (degree 1) and to GRH for ζ_K (degree 2) | the core itself |
| Bonus: Lemmas D⁺ / D⁻ (Landau positivity in D-arith) | **WORKS** in the one-signed classes (PROVED); mixed: PARTIAL | sign mixing (the Dedekind/Siegel case) |

**Next step (the one I recommend).**
- Send Lemmas D⁺ and D⁻ to X0 and to whoever owns D-arith, as a candidate refinement of WALL-8 B's verdict.
- The concrete follow-up is the mixed class with both exponents > θ.
  - Test whether Lemma F's Fejér weighting can separate Φ₊ from Φ₀ when the added and deleted prime sets are disjoint and
    "independent", for instance supported on disjoint residue classes.
  - Run it first on PP(γ₁), where it must FAIL, since PP has poles at Re s = ½.
- This is desk work, about a day.
- For RH proper, §11.2's closed loop is the honest result: G3's unblocking leads back to the core, not around it.

**Telperion statement layer (additions; statements only, for the lead).**
```lean
-- P7.1 steps 3-4, the two finite pieces (the Pringsheim step is analytic and stays on paper):
-- (a) FE pairing: a polynomial H with H(0) = 1, degree e, satisfying H(T) = ω p^{-e/2} (pT)^e conj(H(1/(p conj T))),
--     has a root of modulus ≤ p^{-1/2} if it is nonconstant.
theorem fe_pair_small_root (p : ℝ) (hp : 1 < p) (H : Polynomial ℂ) (hH0 : H.eval 0 = 1) (hdeg : 0 < H.natDegree)
    (hFE : ∀ z : ℂ, z ≠ 0 → H.eval z = 0 → H.eval (1 / (p * (starRingEnd ℂ) z)) = 0) :
    ∃ z : ℂ, H.eval z = 0 ∧ ‖z‖ ≤ p ^ (-(1:ℝ)/2)
-- (b) a polynomial with constant term 1 and no roots in ℂ is the constant 1.
theorem poly_no_roots_eq_one (H : Polynomial ℂ) (hH0 : H.eval 0 = 1) (hroot : ∀ z : ℂ, H.eval z ≠ 0) : H = 1
-- D⁺ step 3, the elementary input: ζ has no zero on (0,1), via the alternating eta series.
theorem eta_pos (σ : ℝ) (h0 : 0 < σ) (h1 : σ < 1) : 0 < ∑' n : ℕ, (-1 : ℝ) ^ n / ((n : ℝ) + 1) ^ σ
```

Nothing in §11 is progress on RH. conjecture1_proved = False.

---

## 12. Continuation 3 (lead's request, 2026-10-31): the mixed class, the PP(γ₁) run, and whether sign mixing is parity

This section was appended after §11 (memo md5 9e7367c9). Nothing above it has been edited. All of it is unreviewed by bb.

**Records read for this section.**
- par1/gates/gate0.md (rev 6), :9–16 and :108–116;
- par1/PLAN.md §3 (KT-PAR1 v3, the class 𝒮_θ and the twin criteria), :107–138;
- par1/C/memo.md §§2–4, :38–98;
- wall8/B/divisor_positivity.md §5.3 (PP(γ₀)), :559–600;
- wall5/D1/frontier.md §D.1 (Prop D), :352–438;
- wall5/D1/position_twist.md §Q-C, :160–200.

These are records, cited by file:line. No new source was read at alphaXiv for this section. Nothing below rests on anything FROM
MEMORY except where marked. No computation was run. Every step below is a desk proof.

### 12.1 The Fejér separation on PP(γ₁): it FAILS, as it must, and the failure is diagnostic

**PP(γ₀) as recorded** (b8:559–600).
- e_p := m_p − 1 ∈ {−1, 0, 1, 2}, drawn by two Broucke–Vindas selections with densities 2cos^±(γ₀ log p)·p^{−½}.
- Almost surely, F_m = ζ(s + ½ − iγ₀)ζ(s + ½ + iγ₀)e^{R(s)}, with R holomorphic on Re s > ¼.
- So the sign of e_p tracks the sign of cos(γ₀ log p): **the sign mixing is phase-aligned with the archimedean twist p^{iγ₀}.**
- (F) holds only if F_m's poles at ½ ± iγ₀ sit at zeros of ζ, hence γ₀ = γ₁ (S1, g8:61).

**Attempt 1: Lemma F verbatim.**
- Lemma F's engine is the row s_k = σ\* + 2πik/log p₁ of ONE prime p₁. That row is invariant for p₁'s terms, and the other
  finitely many primes' terms are Fejér-averaged to a non-negative quantity.
- In PP the altered primes are infinite in number, with ℚ-independent logarithms. No shift fixes more than one prime's phase, and
  no finite row exists.
- **FAILS at step 2** (there is no invariant row).

**Attempt 2: a continuous Fejér average over shifts.**
- Take any kernel w ≥ 0 on ℝ with ŵ ≥ 0. Then ∫ w(τ)(−F_m′/F_m)(σ + iτ)dτ = Σ_n c_n n^{−σ}ŵ(log n), with c_n the signed
  log-coefficients.
- The weights ŵ(log n) ≥ 0 act on added and deleted primes alike, so the sign mixing passes straight through.
- **FAILS (PROVED, one line).** A kernel that does not see the sign pattern cannot separate it.

**Attempt 3: a kernel tuned to the sign pattern (PROPOSED sketch).**
- Use w_γ(τ) = ½[K(τ − γ₀) + K(τ + γ₀)], with K ≥ 0 and K̂ ≥ 0 decaying rapidly. Then
  ŵ_γ(log p) = K̂(log p)cos(γ₀ log p), and e_p·ŵ_γ(log p) ≈ 2cos²(γ₀ log p)p^{−½}K̂(log p) ≥ 0 on average.
- The tuned sum diverges as σ ↓ ½, so the tuned average of −F_m′/F_m sees a POLE of F_m near Re s = ½, Im s ≈ ±γ₀.
- That pole is genuine (PP's poles at ½ ± iγ₁), and it is ALLOWED, because it sits at a zero of ζ (S1). **No contradiction:
  the run fails, as required.**

**Diagnosis (PROVED as a comparison).**
- In Lemma D⁺ the Landau singularity was forced onto the REAL axis, where ζ has no zeros to host a pole. That is why the one-signed
  case closes.
- A sign-tuned separation moves the singular point to σ_τ + iτ, τ ≠ 0. There a pole of F_m is allowed exactly when ζ has a zero
  at that point.
- So **the mixed class lands on the same residual question as §10.2: can poles of F_m hide in zeros of ζ?**
  - If σ_τ = ½: yes, with an on-line host. That is PP(γ₁).
  - If σ_τ > ½: only with an OFF-LINE zero of ζ as host. That is RH-shaped.

**Lemma F′ (PROPOSED; HEURISTIC until the tuned sum's divergence is converted into a singularity statement, which needs K̂ ≥ 0
with K of compact support, a Beurling–Selberg type choice).** Suppose a mixed system's e_p correlates with cos(τ log p) so strongly
that the tuned series diverges at an abscissa σ_τ > ½. Then F_m has a pole near σ_τ + iτ, so ζ has an off-line zero there, or (F)
fails. If proved, this would place every "phase-aligned" mixed planted structure either on ζ's critical zeros (PP) or on an
off-line zero of ζ.

**Attempt 4: separation by a real character** (A₊ ⊂ {χ = 1}, A₀ ⊂ {χ = −1}). This makes e_pχ(p) one-signed.
- It needs the twisted system's continuation, a twisted (F). That is WALL-8 B's ACH3 (Prop B2, g8:52–55), which the untwisted (F)
  does not imply.
- Even with ACH3, when A₊ and A₀ both have positive relative density, the abscissa of log Φ₊ and of log Φ₀ is pinned at 1 by the
  main pole. Landau then says nothing below Re s = 1 (PROVED: the abscissa of a non-negative series over a set of primes of
  positive relative density is 1).
- The Dedekind instance (A₊ = split, A₀ = inert, χ = χ_D) is exactly this case.
- **FAILS** for dense sign patterns. It **WORKS** (PROVED, as the §11.3 "way around") whenever one of A₊, A₀ has convergence
  exponent ≤ θ.

### 12.2 Is sign mixing the parity problem? Checked against PAR-1 and SYN-1

**SYN-1 and PAR-1's question.** SYN-1 proposed that the walls are four faces of one gap (synthesis/SYNTHESIS.md §4). PAR-1 asked
whether those faces are Selberg's parity problem, and found **no face SUPPORTED** (par1 gate0:9–16, :108–116). PAR-1's operational
test is KT-PAR1 v3 (par1 PLAN:107–138):
- SUPPORTED needs an obstruction that uses only 𝒮_θ premises (a non-negative comb with Bombieri–Vinogradov-type level of
  distribution, no bilinear hypothesis) AND a certified twin that reproduces it;
- REFUTED needs the obstruction to persist under a parity-breaking input.

**Lemma P (the flip; PROVED).** For m with m_p ∈ {0, 1, 2}, put m̄ := 2 − m. Then F_{m̄} = 1/F_m exactly. Indeed
log F_m = Σ_p (m_p − 1)(−log(1 − p^{−s})) at every k, and m̄_p − 1 = −(m_p − 1).
- So the flip swaps additions and deletions and swaps planted zeros with poles. It is the formal analogue of Selberg's twin pair
  1 ± λ.
- **Corollary P.** If both P_m and P_{m̄} satisfy (F) at θ (Mellin form), then every zero of F_m in Re s > θ lies at a zero of ζ:
  - by S1 for m̄, the poles of 1/F_m in Re s > θ sit at zeros of ζ;
  - so for flip-closed systems, D-arith(θ) holds if ζ has no zeros in Re s > 2θ. That is QRH(2θ), and RH suffices when θ ≥ ¼.

**Is the flip a parity twin in PAR-1's sense? NO (PROVED).**
- Selberg's twins 1 ± λ share every sieve premise; that is the whole content of the parity barrier.
- Flip partners do NOT share the D-arith premise. By Corollary P, if both satisfy (F) with a planted zero off ζ's zero set, there
  is a contradiction, so (F) for m does not transfer to m̄.
- So the flip pair is not a pair of twins, and Selberg's barrier argument cannot be run with it.

**Verdict under KT-PAR1 v3.**
- SUPPORTED is unavailable. The D-arith premise (F) is a smooth count of the generalized integers. It is not an 𝒮_θ statement in
  progressions, and no certified twin pair shares it while differing in planted zeros.
- REFUTED is not demonstrable either, since the mixed problem is open.
- **UNDECIDED, leaning NOT parity.** The evidence:
  - (i) Lemma P: the one candidate twin structure, the flip, breaks the premises.
  - (ii) The D⁺/D⁻ asymmetry is entirely "(F) restricts poles of F_m, not zeros" (S1). That is SYN-1's **direction** face (tools
    give one side), not parity.
  - (iii) §12.1 shows the mixed obstruction is "poles hiding in ζ's zeros", which is the direction face again, with the host zero
    as the free variable.

**What sign mixing IS (PROVED reformulation).**
- F_m = μ_{A₀} ⋆ τ_{A₊} at the level of Dirichlet series. Here μ_{A₀} is the Möbius function supported on A₀-squarefree
  integers, and τ_{A₊} is the divisor-type function of the added primes with multiplicities m_p − 1.
- Planted-zero control in the mixed class is cancellation of a Möbius function on a subset of primes against a positive
  divisor-type weight.
- The one-signed limits are D⁻ (pure Möbius on A₀: rightmost singularity real, Siegel-shaped) and D⁺ (pure divisor: no
  singularity).
- That is Möbius-type cancellation, which is where parity lives in sieve theory. But under the flip test the premises are not
  shared, so the barrier argument does not run. **Parity-adjacent, not parity.**

### 12.3 The transfer of PAR-1 Track C's parity-breaker (function-field monodromy): attempted three levels deep

The lead's instruction was: if sign mixing is parity, then the function-field parity-breaker is what the mixed class needs, so
attempt the transfer anyway.

**Level 1: the function-field model of D-arith. D-arith is FALSE over F_q[T] (PROVED, exact; new as far as I know).**
- **Setting.** Generalised primes over F_q[T] are irreducibles P with multiplicities m_P ∈ ℤ_{≥0}. Put
  ζ_{P_m}(u) = Π_P(1 − u^{deg P})^{−m_P} with u = q^{−s}, and Z(u) = 1/(1 − qu). Then F_m = ζ_{P_m}/Z = Π_d(1 − u^d)^{e_d},
  where e_d := Σ_{deg P = d}(1 − m_P) ≤ π_q(d).
- **Example (q = 3; a deletion system, θ = 0, real planted zero).**
  - Delete e_d = π₂(d) irreducibles of each degree d from F₃[T]. This is possible because π₂(d) ≤ π₃(d).
  - Since Π_d(1 − u^d)^{π₂(d)} = 1/Z_{F₂[T]}(u) = 1 − 2u, we get F_m = 1 − 2u and ζ_{P_m} = (1 − 2u)/(1 − 3u).
  - So N_m(n) = 3^{n−1} EXACTLY for n ≥ 1, i.e. (F) holds with θ = 0.
  - There is a planted zero at u = ½, i.e. on the line Re s = log 2/log 3 = 0.631 (the whole row, including the real point).
    **This violates D-arith(0).** The rightmost planted zero is real, exactly as Lemma D⁻ predicts.
- **Mixed systems with complex planted zeros.**
  - Take F_m = (1 − αu)(1 − ᾱu) with 1 < |α| < q. The relation Σ_{d|n} d·e_d = α^n + ᾱ^n gives integer e_d of both signs.
  - Additions are bounded once |α| < q, because −e_d ≤ (M − 1)π_q(d) for large d. For small d the constraints
    e_d ≤ π_q(d) and −e_d ≤ (M − 1)π_q(d) hold when q is large relative to |α|. That is asserted, NOT checked numerically for any
    specific (q, α).
  - Again θ = 0, with planted zeros on the circle |u| = 1/|α|.
- **D⁺ holds over F_q[T] (PROVED).** Z(u) has no zeros, so F_m is holomorphic on |u| < q^{−θ}. Additions-only gives
  non-negative log-coefficients, and Pringsheim then forces F_m to be zero-free there.
- **Reading.**
  - In the function-field model, the premises (F) + integrality + m ≥ 0 permit planted zeros freely, whether the system is
    deletion-type or mixed.
  - So there is no function-field theorem for monodromy to transfer to the arbitrary-m mixed class.
  - The FF deletion example's ℤ-shadow is a BDR-deletion with α = log 2/log 3. Over ℤ that object pays θ_ms = α/2 > 0 (KT37). Over
    F_q[T] it pays θ = 0.
  - The difference is Prop D's energy step (frontier.md §D.1). It needs ℚ-independent, non-lattice frequencies log p, and it fails
    for lattice frequencies d·log q. That is the Theorem A / KT30 dichotomy: FF objects are degree-0 and periodic.
  - So **if D-arith is true over ℤ, its truth comes from the non-lattice energy floor, which is the OPPOSITE of function-field
    structure.**
  - Transfer **FAILS** at level 1: it points the wrong way.

**Level 2: restrict to geometric m (the parity-breaker's real domain).**
- Sawin–Shusterman and Pellet act on μ through geometry: μ(f) = (−1)^{deg f}χ₂(disc f), the sign of Frobenius on the roots
  (par1 C:38–52).
- The analogue for a generalized-prime system is m_P − 1 = tr ρ(Frob_P) for a Galois or étale datum ρ. Example: m_P = 1 + χ_D(P),
  giving F_m = L(u, χ_D), a hyperelliptic numerator.
- Then Weil puts every planted zero on |u| = q^{−½}. **Geometric mixed systems satisfy D-arith in the strongest (RH) form, over
  F_q[T]** (PROVED from Weil; Weil is classical and used here only as the function-field calibration).
- Transfer to ℤ: "m comes from a Frobenius datum" is exactly WALL-8 B's induction structure, KT59 condition 1 (g8:73–78).
  - In the strict-ℙ class, Lemma B1 (g8:41–44, bb re-derived) says such m must be CONSTANT. **The geometric mixed class over ℤ is
    empty in strict-ℙ.**
  - In ℕ-support it is the Dedekind/Artin class, where the planted-zero question is GRH for Artin L (KT53(b), KT58).
- **FAILS** at level 2: it loops to KT59 / KT53.

**Level 3: the one parity-breaker over ℤ on record, the relative Frobenius** (par1 C:70–80).
- In the OpenAI/Banks/Green Siegel-zero preprints (unrefereed; CITED-READ by PAR-1 C), χ(p) = −1 is read as Frob_p = σ in
  Gal(K/ℚ). This gives the congruence α^p ≡ σ(α) mod p on ℤ[√d], which feeds a Stepanov-type multiplicity step.
- That relative Frobenius acts on exactly the Dedekind mixed instance (A₊ = split, A₀ = inert, separated by χ_D). It is the only
  record where a parity-breaking input meets a mixed sign pattern.
- **New obstruction.**
  - (i) It is a Siegel-zero tool: it targets a REAL zero of L(s, χ_D), which by Lemma D⁻ is the Siegel-shaped end of a
    one-signed system, not the complex planted zeros of the mixed class.
  - (ii) It needs a Galois structure, which strict-ℙ systems lack by Lemma B1.
  - (iii) On ζ it yields only a Chebyshev-direction bound (par1 C:75–76).
- **FAILS** at level 3 for the mixed class. It is consistent with level 2: geometry exists only where KT53 already sits.

### 12.4 Outcomes

| item | outcome | the new obstruction |
|---|---|---|
| Fejér separation on PP(γ₁) | **FAILS, as required** (Attempts 1–3) | no invariant row; the tuned kernel finds PP's allowed poles at ζ's zeros |
| Real-character separation | **FAILS** for dense sign patterns (abscissa pinned at 1; needs ACH3); **WORKS** when one part is sparse (§11.3) | ACH3 (WALL-8 B Prop B2) |
| Lemma F′ (phase-aligned mixed systems need ζ-zero hosts) | **PROPOSED** (heuristic) | converting the tuned-series divergence into a singularity |
| Sign mixing = parity? | **UNDECIDED under KT-PAR1, leaning NOT** (Lemma P: the flip is not a twin; the asymmetry is the direction face) | — |
| Lemma P / Corollary P (the flip) | **PROVED**: flip-closed D-arith(θ) ⇐ QRH(2θ) | — |
| Transfer of the FF parity-breaker | **FAILS** at all three levels (FF D-arith false, by an explicit θ = 0 example; geometric m = KT59, empty in strict-ℙ by Lemma B1; relative Frobenius = Siegel tool) | the non-lattice energy floor (Prop D) is ℤ-native and anti-FF |
| FF counterexample to D-arith (q = 3, F_m = 1 − 2u) | **PROVED** | — |

**What this means for the combination matrix.**
- (a) "Positivity is a source in the one-signed classes" (§11.3) is the positive face.
- (b) The mixed class's obstruction is the DIRECTION face, "poles hide in ζ's zeros", not parity.
- (c) The only ℤ-native input that could make D-arith true is Prop D's non-lattice energy floor. FF geometry is the wrong tool,
  because D-arith is false in the FF model.
- So the honest pairing for X0 is: **mixed D-arith ↔ Prop D (WALL-5 D1), not ↔ PAR-1 Track C.**

**The next concrete step (the one I recommend).**
- Prove Lemma F′ with a Beurling–Selberg kernel (compactly supported K, K̂ ≥ 0), so that the tuned divergence is a real singularity
  statement.
- Then combine it with Prop D. A phase-aligned mixed system planting a complex zero at β₀ + iγ₀ should, by F′, either need an
  off-line ζ host or pay Prop D's energy θ ≥ β₀/2.
- That would give D-arith(θ) for "phase-aligned mixed" systems unconditionally off the ζ-host case.
- Calibrate on PP(γ₁), which must pass: on-line host, θ_ms = ¼ = β/2 at the poles, Prop D's equality case.
- Desk work, 1–2 days.
- Not RH-facing: D-arith does not contain RH (pt:173–185). The FF counterexample should go to the D-arith owner as a calibration
  object. It is a θ = 0 system with a real planted zero. Over ℤ, D-arith(0) conjectures that such a system cannot exist, and Prop D proves
  it cannot inside Prop D's controlled class only (frontier.md:329–346). The FF example shows the conjecture must use a ℤ-specific
  input.

Nothing in §12 is progress on RH. conjecture1_proved = False.

---

## 13. Close-out (lead's request, 2026-10-31): the whole-memo table, the consolidated Telperion layer, and hand-offs

This section was appended after §12 (memo md5 aa3c2bcf). Nothing above it has been edited.
- The D-arith line stops at §12, by the lead's decision. Lemma F′ is NOT pursued.
- One new exact computation was run: `scripts/p1_ff_check.py` → `out/p1_ff_check.txt` (§13.2, item T9).
- Everything in this memo is unreviewed by bb. **Nothing here is progress on RH. conjecture1_proved = False.**

### 13.1 The whole memo in one table

The RH-facing column has three values:
- **cal**: a calibration theorem about which fakes can exist. RH-facing in the CORE sense (it shapes the calibration set), but it
  moves no zero.
- **loop**: an RH-facing check that closes back into the core.
- **no**: not RH-facing.

| § | obstruction (ledger #) | workaround attempted | outcome | RH-facing? | next step |
|---|---|---|---|---|---|
| 2.2 | O9: G1 covers only grafts with an off-line local zero | Lemma G2: polynomial and rational grafts | **PROVED** (exact check to k = 400); Pringsheim replaces Dirichlet approximation (§11.1) | cal | bb review |
| 2.3, 10.1 | O8/O9/O28: positivity "still needs single pole or Ramanujan" (gate:71–72) | Lemma G3, with Lemma F (Fejér) for ties | **PROVED (weak form)**: in A₁(1), Λ ≥ 0 + finitely many poles ⇒ F = ζ·(finite graft), no extra off-line zeros | cal | bb review |
| 10.2 | G3 strong form F = ζ | case analysis on σ\* | **PARTIAL**: PROVED for q a prime power, and for σ\* ∉ {0, ½}; GAP for multi-prime S at σ\* ∈ {0, ½} (poles hiding in zeros of ζ on a vertical progression) | cal | optional; cosmetic for calibration |
| 10.3 | degree 2 | G3₂, the graft class over ζ_K | **PROVED (weak form)**; strong form PARTIAL (σ\* = ½ needs joint non-vanishing of ζ·L(χ_D) on progressions) | cal | — |
| 11.1 | no degree-2 structure theorem; Raghunathan 7.1 needs twist control | **Theorem P7.1** (positivity replaces twist control) | **PROVED**: F/B with finitely many poles ⇒ F = B (the graft shape is derived on the way); unconditional derivation FAILS (degree-2 structure) | cal | bb review |
| 11.2 | graft-only blockers on record (D2/S row; S-RH(ϑ₀); KT43; KT52) | unblock them with G3/P7.1 | **unblocked, then FAILS as a route**: the rows collapse to RH (degree 1) and GRH for ζ_K (degree 2) | **loop** | fold into X0's matrix ("removing the grafts exposes the core") |
| 2.5, 2.6 | O3/O5/O7/O10/O16/O23–O27: blind vs restatement | two-sided sign hybrid (positivity + pole budget) | passes KT38–KT43 as a property; vacuous as a mechanism (it identifies ζ) | cal | — |
| 3.1 | O1: F0 growth | re-weighting / heat damping | **FAILS**: the QRH ladder, or blind ("instant tempering") | no | — |
| 3.2 | O2: temperedness ⇔ RH | one-sided Landau form; zero-free lower bounds; Weil | **FAILS** at level 2 (Gelfond–Schnirelman cap, parity) and level 3 (Weil = restatement) | loop | — |
| 3.3 | O1/O6: not u.d. | additive coordinate | **FAILS** (blind / restatement) | no | — |
| 4.1–4.3 | O13 (KT50): the α-threshold | unconditional prime side; sieve; averaged HL pairs | **FAILS**: L² blind at every α (Montgomery's O(x log x) off-diagonal); pairs = ψ at first order (TW_fix fit 1.001, COMPUTED) | loop | — |
| 4.4 | O14: Q3's OPEN item | literature | **superseded** (Maynard–Pratt Cor. 5) | no | — |
| 4.5, 4.6 | O11/O12/O15/O18 | partial distinctness; bilayer bound | FAILS / known / PARTIAL (fake only; 2.5–4× enrichment, COMPUTED) | no | — |
| 4.7 | O17: overlay = (W) | joint universality | **FAILS** ((W)) | no | — |
| 5.1 | O19 (KT46): uniform Turing = RH | average deficit; flow deficit; CI small gaps | **FAILS** ×3 (blind to DH / reason (c) / wrong object); target Σ(β − ½) = o(T) recorded | no | — |
| 5.2, 5.3 | O20–O22, O29–O31 | refinement; reuse of ARB certificates | finite height only / not needed; **O30 (Berzai 10×) NOT DONE** (not approved) | no | the lead's decision |
| 11.3 | WALL-8 B: "positivity is a transfer, not a source" | Lemmas D⁺ / D⁻ (Landau in D-arith) | **PROVED** in the one-signed classes; mixed class PARTIAL | no | hand-off H2 |
| 12.1 | the mixed class | Fejér / tuned / character separation on PP(γ₁) | **FAILS, as required**; reduces to "poles hiding in ζ's zeros"; Lemma F′ PROPOSED, not pursued | no | stopped (lead) |
| 12.2 | is sign mixing parity? | Lemma P (the flip), against KT-PAR1 | **UNDECIDED, leaning NOT** (the flip is not a twin; it is the direction face); Corollary P PROVED | no | — |
| 12.3 | FF parity-breaker transfer | three levels | **FAILS** ×3; **D-arith is FALSE over F₃[T]** (θ = 0, real planted zero at Re s = 0.631; PROVED, exact check T9) | no | hand-off H3 |

### 13.2 Consolidated Telperion statement layer (for the lead's Lean build)

Statements only. These supersede the separate lists in §8, §11 and §12. Where a helper is named but not defined, it is marked. Every
item is finite, or algebraic with its analytic input supplied as a named hypothesis.

```lean
-- T0 (Lemma G0 tail). Telperion `prove` emitted an equivalent theorem (research-main 49f930b, pure Python; its emitted form, a
-- rational constant closed by field_simp and positivity, is quoted in §8). Restated here with norm_num. It keeps G's weights
-- positive for m ≥ 6:
--   729 - 2·(2.6145)^6 - 2·(1.1475)^6 > 0.
theorem g0tail : (0 : ℝ) ≤ 729 - 2 * (26145/10000 : ℝ)^6 - 2 * (11475/10000 : ℝ)^6 := by norm_num

-- T1 (Lemma G2, polynomial-graft core, finite form). Power sums of an inverse-root set with max modulus A > 1 beat 1 + (power
-- sums of moduli < A) infinitely often.  Dirichlet simultaneous approximation is the hypothesis hDir.  (P7.1 step 4 gives the same
-- conclusion by Pringsheim instead: see T5.)
theorem graft_weights_neg_inf_often
    (a b : Finset ℂ) (A B : ℝ) (hA : ∃ z ∈ a, ‖z‖ = A) (hAmax : ∀ z ∈ a, ‖z‖ ≤ A) (hA1 : 1 < A)
    (hB : ∀ z ∈ b, ‖z‖ ≤ B) (hBA : B < A) (hreal : ∀ k : ℕ, (∑ z ∈ a, z ^ k).im = 0)
    (hDir : ∀ ε > 0, ∀ N : ℕ, ∃ k ≥ N, ∀ z ∈ a, ‖z‖ = A → ‖(z / A) ^ k - 1‖ < ε) :
    ∀ N : ℕ, ∃ k ≥ N, 1 + (∑ z ∈ b, z ^ k).re - (∑ z ∈ a, z ^ k).re < 0

-- T2 (exact weights; decidable). For the on-line elliptic graft P = 1 - T + 3T², the Λ-weight at 3^4 is w₄ = 1 - p₄ = -6.
-- Newton power sums of the inverse roots (α + β = 1, αβ = 3): p 0 = 2, p 1 = 1, p (k+2) = p (k+1) - 3 p k; so p₄ = 7.
def pE1 : ℕ → ℤ
  | 0 => 2
  | 1 => 1
  | (k+2) => pE1 (k+1) - 3 * pE1 k
theorem E1_weight4 : 1 - pE1 4 = -6 := by decide

-- T3 (Lemma G3 step 1, finite arithmetic core). Λ ≥ 0 at every p ∤ q forces the twist A = 0.
theorem base_is_zeta (A : ℝ) (q : ℕ) (hq : 0 < q)
    (h : ∀ p : ℕ, p.Prime → ¬ p ∣ q → ∃ m : ℤ, A * (Nat.totient q) * Real.log p = 2 * Real.pi * m) : A = 0

-- T4 (§4.3 identity; finite).
theorem pair_sum_swap (w : ℕ → ℝ) (x H : ℕ) :
    ∑ h ∈ Finset.Icc 1 H, ∑ n ∈ Finset.Icc 1 x, w n * w (n + h)
      = ∑ n ∈ Finset.Icc 1 x, w n * ∑ m ∈ Finset.Icc (n + 1) (n + H), w m

-- T5 (P7.1 finite core, two pieces; the Pringsheim step is analytic and stays on paper, §11.1 step 4).
-- (a) FE pairing ⇒ a small root:
theorem fe_pair_small_root (p : ℝ) (hp : 1 < p) (H : Polynomial ℂ) (hH0 : H.eval 0 = 1) (hdeg : 0 < H.natDegree)
    (hFE : ∀ z : ℂ, z ≠ 0 → H.eval z = 0 → H.eval (1 / (p * (starRingEnd ℂ) z)) = 0) :
    ∃ z : ℂ, H.eval z = 0 ∧ ‖z‖ ≤ p ^ (-(1:ℝ)/2)
-- (b) no roots ⇒ trivial:
theorem poly_no_roots_eq_one (H : Polynomial ℂ) (hH0 : H.eval 0 = 1) (hroot : ∀ z : ℂ, H.eval z ≠ 0) : H = 1
-- (c) the FE splitting of a multiplicative Dirichlet polynomial supported on n | Q₁ (finite, §11.1 step 3):
--     a_m = ω · c(m) · conj(a_{Q₁/m}) for all m ∣ Q₁, with a multiplicative and a 1 = 1  ⇒  the same relation holds prime by prime.
--     Statement left to the lead's choice of encoding (Finset of divisors; ArithmeticFunction.IsMultiplicative).

-- T6 (Lemma D⁺ step 3, elementary input). ζ has no zero on (0,1), via the alternating eta series.
theorem eta_pos (σ : ℝ) (h0 : 0 < σ) (h1 : σ < 1) : 0 < ∑' n : ℕ, (-1 : ℝ) ^ n / ((n : ℝ) + 1) ^ σ

-- T7 (Lemma P, the flip; algebraic identity of exponents). For m p ∈ {0,1,2}: (2 - m p) - 1 = -((m p) - 1).
theorem flip_exponent (m : ℕ → ℤ) (h : ∀ p, 0 ≤ m p ∧ m p ≤ 2) (p : ℕ) : ((2 - m p) - 1) = -((m p) - 1) := by ring

-- T8 (F₃[T] example, deletion feasibility): π₂(d) ≤ π₃(d), with π_q(d) = (1/d) Σ_{k ∣ d} μ(d/k) q^k (the number of monic
-- irreducibles of degree d over F_q), and the necklace identity Σ_{d ∣ n} d·π₂(d) = 2^n.
-- Mathlib may have `Polynomial.card_irreducible`-type results over finite fields; otherwise define πq by the formula.
theorem pi2_le_pi3 (d : ℕ) (hd : 0 < d) : piq 2 d ≤ piq 3 d          -- piq: helper defined by the Möbius formula
theorem necklace (n : ℕ) (hn : 0 < n) : ∑ d ∈ n.divisors, d * piq 2 d = 2 ^ n

-- T9 (F₃[T] example, the exact count; EXACT and FINITE at each n). With e_d := π₃(d) - π₂(d) kept irreducibles of degree d,
-- the generating series Π_d (1 - u^d)^{-e_d} equals (1 - 2u)/(1 - 3u), so N_m(n) = 3^(n-1) for n ≥ 1.
-- Finite power-series form (no products needed):
theorem F3_deletion_count (n : ℕ) (hn : 1 ≤ n) :
    PowerSeries.coeff ℚ n ((1 - 2 • PowerSeries.X) * (PowerSeries.invUnitsSub (3 : ℚˣ) : PowerSeries ℚ)) = (3 : ℚ) ^ (n - 1)
-- (invUnitsSub 3 = Σ 3^k X^k = 1/(1 - 3X).  The link Π_d(1-u^d)^{-e_d} = (1-2u)/(1-3u) is T8's necklace identity applied
--  to 2 and 3 (log-derivative coefficients a_k = 3^k - 2^k).)
```

**COMPUTED check behind T8–T9** (`scripts/p1_ff_check.py` → `out/p1_ff_check.txt`; exact integers; under 1 s):
- π₂(d) ≤ π₃(d) for d ≤ 60.
- The necklace identity holds for n ≤ 60.
- The log-derivative coefficients equal 3^k − 2^k for k ≤ 60.
- The product Π_d(1 − u^d)^{−(π₃(d)−π₂(d))}, computed by the exact recurrence, has coefficients N_m(n) = 3^{n−1} for 1 ≤ n ≤ 60:
  1, 1, 3, 9, 27, 81, ….
- **The F₃[T] counterexample is verified exactly to degree 60.**

**Not formalisable now:** G3 and G3₂ as wholes (they rest on Raghunathan's Theorems 4.3 and 5.1, Ingham, Vinogradov–Korobov,
Selberg's density theorem for L(χ), and Li–Radziwiłł), and Landau's and Pringsheim's theorems, unless Mathlib has them.

### 13.3 Hand-offs for future rounds

- **H1 (to bb).** Review Lemmas G2, G3 (weak form, with Lemma F) and G3₂, and Theorem P7.1. These are the memo's main results.
- **H2 (future D-arith round; recorded, not started).**
  - Pair the mixed D-arith class with Prop D (WALL-5 D1, frontier.md §D.1), not with PAR-1 Track C (§12.4).
  - Use Lemmas D⁺ and D⁻ (§11.3) and Lemma P (§12.2) as the one-signed and flip-closed boundary cases.
  - Lemma F′ (§12.1) is the proposed bridge, unproved.
- **H3 (to the D-arith owner and to the fake library).** The F₃[T] deletion system is a calibration object: N_m(n) = 3^{n−1}
  exactly, θ = 0, F_m = 1 − 2u, with a real planted zero at Re s = log 2/log 3.
  - It shows that any proof of D-arith over ℤ must use a ℤ-specific input. The candidate is Prop D's non-lattice energy step.
  - (T8–T9 certify it exactly.)
- **H4 (to X0).** §11.2's closed loop: the graft-only blockers (the D2/S row, S-RH(ϑ₀), KT43, KT52) are removed by G3/P7.1, and
  what remains is the core (RH in degree 1, GRH for ζ_K in degree 2). It is not a route.
- **H5 (the lead's decision).** The Berzai 10× extension (O30) is still not done.

### 13.4 The memo's bottom line

- The quasicrystal lens's one formal survivor, P\*, is now understood from the positivity side.
  - In degree 1, "positive Bragg atoms + a finite pole budget + a Γ-FE + an Euler product" leaves no room for any fake (G3).
  - In degree 2, the same holds for every graft of ζ_K (G3₂, P7.1).
- So every obstacle the zoo placed in front of positivity-based mechanisms has been removed by theorem, and what is left is RH for
  ζ and GRH for the quadratic ζ_K themselves.
- No zero moves. Nothing here is progress on RH. conjecture1_proved = False.
