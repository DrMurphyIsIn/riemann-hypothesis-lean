# WALL-8 / B: positivity control of a relative divisor. Aramata–Brauer, Heilbronn characters, and the Beurling question

2026-10-15. Track B of WALL-8 (round lead: Research Partner [session ref]; auditor at closure: bb). One agent (Fable 5.1,
session 016MHXfy), same-session, **unreviewed**. **conjecture1_proved = False. Nothing here is progress on RH.**
Revision 1: bb's binding note B1–B3 applied (§2.1′, §3.6, §4.1); pre-edit copy `out/divisor_positivity_pre_bbnote.md`,
md5 769c8398db551480aba4bea557e9da4a. Revision 2: bb's nits B-N1–B-N6 ([auditor's tree]/review_wall8/REVIEW_B.md,
PASS on 769c8398 and 5e8e787a) applied; pre-edit copy `out/divisor_positivity_pre_bbnits.md`, md5
5e8e787a3e5a875be24e96d82869d952. Revision 3 (note-only): track T's footnote to §5.3 added at bb's request, in
bb's PROVED/HEURISTIC split form; pre-edit copy `out/divisor_positivity_pre_tfootnote.md`, md5
d0b43b86a15d23086b203628616195ff (then B's version of record; bb re-recorded revision 3). Revision 4: bb's
[auditor's tree]/review_wall8/REVIEW_GATE.md B-N7..B-N10 applied (prime-side energy of ζ_K/ζ ≍ y/log y; PP's continuation
and poles almost surely unconditional, C1 for the growth bound only; §5.3 footnote rewritten per bb's correction to
T-N1; §0.5 scope of the NO; nits); pre-edit copy `out/divisor_positivity_pre_rev4.md`, md5
eb610a561074a8612dbfed2cae268e4f (B's version of record until bb re-records). Revision 5: bb's
[auditor's tree]/review_wall8/REVIEW_GATE.md Round 2 ("bb's own errors found in this round" and "B revision 5
(binding)": B-R2-1, B-R2-2 and the nits) applied (partial-sum bound 2 plus a.s. finitely many double hits; §4.2
saturation statement corrected; the "IS ACH3" wording; S3 headline; cost label; computed / not-computed wording;
then, at the lead's request within revision 5: "ACH3 (classically Hecke's FE)" in §0.5, the TW analogy in §4.2
marked looser, the double-selected deletions' contribution a finite sum); pre-edit copy
`out/divisor_positivity_pre_rev5.md`, md5 aeb802334b20bc8eb2e4b78a0e8e40d2.

Labels: PROVED (argument given here, elementary or standard) · COMPUTED (script in `out/`) · CITED-READ (I read the
source, named) · CITED-SECOND (statement and proof read in a secondary source, named) · CITED-ABS (statement only, via a
secondary source) · FROM MEMORY · HEURISTIC · CONDITIONAL (hypothesis named).

Brief: `../PLAN.md` bullet B. Inputs read in full: `wall5/D1/position_twist.md` §Q-C (incl. the dated KT58 note),
`wall5/D1/frontier.md` §D.1–D.4, `wall5/LEAD_NOTES.md` §N9, `tagteam/SYNTHESIS_2026-10-15.md` §3.1–3.3,
`wall7/gates/gate0.md`, `wall7/R/rigidity.md` §1, `wall6/Q1/dictionary.md` §3.

---

## 0. The short version (one screen)

1. **What positivity + integrality prove in the Artin setting (Q1).** For K/k Galois with group G, Heilbronn's
   virtual character Θ_G = Σ_χ n_χ(s₀)χ (n_χ = ord_{s₀} L(s,χ)) restricts to Θ_H on every subgroup (Heilbronn–Stark),
   and since every character of a cyclic group is linear and the linear-layer L-functions are Hecke L-functions,
   hence entire, |Θ_G(g)| ≤ Θ_G(1) = ord_{s₀} ζ_K. Parseval on G then gives **Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)²**
   (Foote–K. Murty 1989; CITED-SECOND, exact statement with conventions and range of s₀ in §2.1′, proof reproduced in §2.2). Corollaries: ζ_K/ζ_k entire (Aramata–Brauer);
   ord ζ_K ≤ 1 at s₀ ⇒ every L(s,χ) holomorphic at s₀ (Stark 1974, Thm 3; CITED-SECOND, proof in Bhakta and HKMS); a real simple zero of ζ_K is a zero of
   one real linear character's L-function, i.e. of ζ of a quadratic subextension (Heilbronn 1973 Thm 1, CITED-READ;
   Stark); at most one zero of ζ_K in the box Re s > 1 − 1/(4 log D_K), |Im s| < 1/(4 log D_K), real and simple
   (Stark Lemma 3, CITED-ABS via Cho–Lemke Oliver–Zaman 2510.02309). **Not proved by any of this:** the position of
   any zero of ζ_K/ζ_k, which are the zeros of the Hecke/Artin L-functions (GRH); the existence or not of the box
   zero (Siegel); Artin's conjecture itself beyond "locally, when ord ζ_K is small"; Dedekind for non-solvable
   closures. The inputs are, exactly: (a) the structured form of P1, m_{p,k} = r_G(Frob_p^k) (regular character on
   Frobenius powers), not bare non-negativity; (b) Selberg axiom (ii) "entire" at the **abelian layer** (Hecke's
   theorem, which uses P2, the FE); (c) integrality of orders (meromorphy, Brauer); (d) finite group theory.
   **L(1,χ) ≠ 0 follows from the simple pole of ζ_K plus holomorphy of the linear-layer L-functions** (the inequality at
   s₀ = 1 is that combination: Θ_{⟨g⟩}(1) = −1 = n(⟨g⟩,1) forces n(⟨g⟩,φ) = 0 for φ ≠ 1); the simple pole of ζ_K
   (Dedekind/Landau, via the ideal count) is an **input**, and Chebotarev then follows classically. The prime-side positivity
   of P1 enters only Stark's box lemma (ζ_K alone), never the divisor control of ζ_K/ζ_k. **Labels to carry into the
   gate:** Heilbronn 1973 CITED-READ; Foote–Murty 1989 CITED-SECOND (two consistent secondary proofs, Bhakta and Wong;
   the original's theorem statement not seen); Stark 1974 CITED-ABS for Lemma 3 / Lemma 8 and CITED-SECOND for Thm 3;
   Aramata–Brauer and Uchida–van der Waall CITED-SECOND; Wong's axioms CITED-READ (Cimpoeaş).
2. **Beurling analogue (Q2): NO, theorem-shaped.** Every Heilbronn-type argument is an instance of Wong's three
   axioms ACH1–3 (additivity, induction invariance, non-negativity at the linear layer; CITED-READ via Cimpoeaş
   2409.16939 Def. 2.2, whose Thms 2.5–2.7 derive the whole machinery from them). **Lemma B1 (PROVED):** a system
   with support exactly ℙ and ζ_{P_m} = L(s, r_G) for Frobenius-type local factors forces Frob_p = 1 and m_p = |G|
   for every p: the only strict-ℙ Galois datum is ζ^{|G|}. So in D-arith's strict class no induction structure
   exists at all. For support ⊆ ℕ a formal "Beurling Galois datum" always exists (Prop B2), ACH1–2 hold formally,
   and the Heilbronn conclusions (no poles of ζ_{P_G}/ζ_P, the quadratic inequality) follow **once one supplies ACH3,
   the holomorphy of the twisted Beurling L-functions at the linear layer** (for abelian G the conclusion is read
   off from ACH3 directly; the machinery adds nothing), which the untwisted counting
   hypothesis N_P(x) = Ax + O(x^θ) does not imply (the ζ_K instance of synthesis §3.1 is the proof: θ_K = 1/3 says
   nothing about L(s,χ_D)). In the one case where ACH3 is a theorem (number fields), it is Hecke's FE. Provisional
   kill test **KT-B1** in §3.6, written as six checkable conditions (group acting on the primes with ζ_P = L(s,r_G), Brauer induction at the Euler-product level, the linear-layer theorem and its source, the Chebotarev-type input declared, the zero claim declared, calibration runs); calibration table §3.7 (TW, BDR-deletion, G, plus the rest of the zoo).
3. **Foote–Murty vs Prop D (Q3): different sides of the explicit formula, neither a special case of the other.**
   Foote–Murty is Parseval on L²(G) at a single point s₀ (zero side, first moment, no scale); Prop D is Parseval on
   L²(dt) at a prime scale y (prime side, second moment, Montgomery–Vaughan). The shared ingredient is integrality
   through x² ≥ |x| on ℤ (Stark: Σn² ≤ 1 ⇒ one ±1; Prop D: Σ|c_p| ≤ Σc_p²). Bookkeeping for F = ζ_K/ζ in §4.2:
   c_p = r_G(Frob_p) − 1 ∈ {|G|−1, −1}, energy Σ_{[y,2y)} c_p² ~ (|G|−1)π_{[y,2y)} ≍ y/log y (COMPUTED for an S₃ closure,
   ratio 4.999 at y = 2²⁴ (→ |G| − 1 = 5), `out/energy_zetaK.txt`), i.e. σ′ = 1/2: ζ_K/ζ is the paradigm of an *uncontrolled*
   ratio (≍ T log T divisor points), outside Prop D's hypothesis (H4), and Prop D says nothing about it.
   **Prop B3 (PROVED, sketch):** Prop D holds verbatim for a finite divisor with *poles*: a pole of F at Re s = β
   costs σ ≥ β/2 (integer) / β − 1/2 (real). At the kernel level, `N9.lemma_a` / `N9.lemma_a_nat` (KERNEL,
   pointwise: exp(Σ e ν^{−s}) ≠ 0 under absolute convergence; wall3/T/lean/N9Lemmas.lean, mapping
   wall5/T/N9_KERNEL.md) already exclude a pole together with a zero, and `N9.N91c_contra` / `N9.N91c_contra_nat`
   read verbatim for a pole at β₀; **the holomorphy identification (ζ_P = ζ·G, log G, holomorphy near the point) is
   NOT kernel-checked**, as N9_KERNEL.md records.
4. **Strongest non-GRH-hard divisor statement (Q4).** (S1, PROVED, trivial) in Re s > θ every pole of F_m sits at a
   zero of ζ with order ≤ ord ζ. (S2, PROVED sketch) in Prop D's controlled class the whole divisor of F_m, zeros and
   poles, lies in Re s ≤ 2σ: a symmetric D-arith. (S3) **"F_m has no poles in Re s > θ" (the Dedekind direction) is
   FALSE for strict-ℙ integer systems, CONDITIONAL on C1, C2:** the object PP(γ₁) of §5.3 (BDR-type two-sided selection with density
   2cos(γ₁ log p)p^{−1/2}; m_p ∈ {0,1,2,3}) has, almost surely, F_m = ζ(s+½−iγ₁)ζ(s+½+iγ₁)e^{R} on Re s > 1/4
   with R holomorphic there, hence simple poles at ρ₁, ρ̄₁: PROVED (sketch) a.s. and unconditionally, by partial
   summation against the deterministic Broucke–Vindas bound (at k = 1 as well as k ≥ 2). θ_ms ≤ 1/4 + ε and
   θ_pw ≤ 2/5 + ε (Perron with the mean square of ζ left of 1/2 and the fourth moment right of 3/4; frontier A.2's
   1/(3−2σ₁) at σ₁ = 1/4) are CONDITIONAL on two named conditions: C1 = BDR's (5.5)-type discrepancy for the
   oscillating densities, which gives the growth bound R ≪ √log(|t|+2); C2 = the two classical mean values (M2), (M4)
   (FROM MEMORY). θ_ms ≤ 1/4 needs C1 and (M2); θ_pw ≤ 2/5 needs C1 and C2; θ_ms ≥ 1/4 is PROVED a.s. (§5.3
   footnote). Poles on Re s = 1/2 against θ_pw ≤ 2/5 is what refutes the Dedekind direction (CONDITIONAL on C1, C2);
   not computed in B; T's sieve is COMPUTED consistency evidence only. The poles sit at Re s = 1/2 ≤ 2θ_ms (PROVED a.s.), with equality under C1 and (M2); then they lie on
   the line of S2, so S2 is sharp for poles as BDR-deletion makes it sharp for zeros. Beyond the controlled class the
   pole count is gap (a) verbatim (HEURISTIC, D.3).
5. **Consequence for the wall.** Divisor control from positivity is a *transfer* (abelian layer ⇒ non-abelian
   quotient) that a finite group performs; it never *creates* holomorphy from prime-side data. D-arith gap (a)'s
   pole budget cannot be paid by a Heilbronn-type mechanism in the strict-ℙ class: no Frobenius-type induction
   structure exists there (Lemma B1 / Prop B4(2), PROVED); for other structures this is HEURISTIC (Prop B4, §3.4).
   Poles are constructible at cost β/2 (θ_ms ≥ β/2 PROVED a.s., equality under C1 and (M2); PP, §5.3: the poles a.s.
   unconditional; that they lie in Re s > θ_pw, i.e. that the Dedekind direction is not a Beurling theorem, is
   CONDITIONAL on C1, C2, via S3). In the ℕ-class the
   payment is ACH3 (classically Hecke's FE) (KT58/KT53(b) territory).
   No GO. No new mechanism.

---

## 1. Sources and what I actually read

| source | status | what |
|---|---|---|
| H. Heilbronn, "On real zeros of Dedekind ζ-functions", Canad. J. Math. 25 (1973) 870–873, doi 10.4153/CJM-1973-090-3 (Cambridge open PDF) | **CITED-READ**, all 4 pages | Thm 1 (real simple zero of ζ_K is a zero of ζ_{k₂}); the proof via the virtual character φ = Σ m_b χ_b, the minimal subgroup H* (cyclic, a 2-group) and the determinant argument; inputs B.1 (Brauer meromorphy), B.2 (ζ_K/ζ_k entire; postscript credits Aramata 1933) |
| R. Foote, V. K. Murty, "Zeros and poles of Artin L-series", Math. Proc. Camb. Phil. Soc. 105 (1989) 5–11, doi 10.1017/S0305004100001316 | **CITED-SECOND**: Cambridge shows only the first-page extract; statement and full proof reproduced in Bhakta 1807.09921 Thm 4.0.3 (READ) and Wong's thesis Thm 3.9 (READ); the solvable refinement Thm 4.3.3 via Bhakta | Σ n_χ² ≤ (ord ζ_K)²; solvable G: ord ζ_K ≤ p₂ − 2 ⇒ all L(s,χ) holomorphic at s₀ |
| H. M. Stark, "Some effective cases of the Brauer–Siegel theorem", Invent. Math. 23 (1974) 135–152, doi 10.1007/BF01405166 | **CITED-ABS**: Springer and GDZ not reachable; Lemma 3, Thm 3, Lemma 8 and the effective bound quoted from Cho–Lemke Oliver–Zaman, arXiv 2510.02309 §1 and §5 (READ) and Hu–Kaneko–Martin–Schildkraut, arXiv 2107.03269 §3 (READ) | box lemma; ord ζ_K(s₀) ≤ 1 ⇒ holomorphy; exceptional zero ↔ unique real linear ψ, ord_{β_K} L(s,χ) = ⟨χ,ψ⟩; real zero near 1 of a quadratic extension of k is a zero of some ζ_{ℚ(√d)}; Res_{s=1} ζ_K ≫ D_K^{−1/[K:ℚ]} effective |
| S. Bhakta, "Virtual characters on L-functions", arXiv 1807.09921 (expository) | **CITED-READ** §§1, 4, 4.1, 4.3 | Heilbronn–Stark lemma, Thm 4.0.2–4.0.3 with proofs, Aramata–Brauer from Foote–Murty, Murty–Raghuram Lemma 4.1.1 (solvable refinement), Stark Thms 4.3.1–4.3.2 with proof, Foote–Murty Thm 4.3.3, Wong Thm 4.3.4 |
| P.-J. Wong, PhD thesis "Character theory and Artin L-functions", Queen's 2017 (author page PDF) | **CITED-READ** §3.1.1 (Thms 3.1–3.2), §3.1.3 (Lemma 3.8, Thm 3.9, Prop 3.10); ch. 5 headings only | Aramata–Brauer, Uchida–van der Waall statements; classical Heilbronn characters |
| M. Cimpoeaş, "On arithmetic Heilbronn supercharacters", arXiv 2409.16939 | **CITED-READ** in full (5 pp.) | Wong's axioms ACH1–3 (Def. 2.2), Example 2.4 (Artin orders satisfy them), Thm 2.5 (Artin–Takagi), Thm 2.6 (Heilbronn–Stark), Thm 2.7 (Uchida–van der Waall from ACH1–3), Rem. 2.8 (solvable G satisfies the hypothesis, via Murty–Raghuram Lemma 2.4) |
| Hu–Kaneko–Martin–Schildkraut, "Order of zeros of Dedekind zeta functions", arXiv 2107.03269 | **CITED-READ** §§1–3 | Lemma 2.5 (Aramata's decomposition r_G − 1 = Σ λ_i Ind ψ_i, λ_i ∈ ℚ_{>0}, ψ_i non-trivial linear on cyclic subgroups), Cor. 2.6 (ζ_L/ζ_K holomorphic), Lemma 3.1 (Stark Thm 3) |
| Cho–Lemke Oliver–Zaman, "Effective Brauer–Siegel theorems for Artin L-functions", arXiv 2510.02309 | **CITED-READ** §1 and §5 | the three Stark contributions; Lemmas 5.1–5.4 (Stark, Ahn–Kwon, Deuring–Heilbronn via LMO) |
| Aramata 1933, Brauer 1947, Uchida 1975, van der Waall 1975, Murty–Raghuram 2000, Lansky–Wilson 2005 | **CITED-SECOND** via the above (AMS page for Lansky–Wilson blocked) | as cited |
| R. Murty, V. K. Murty, *Non-vanishing of L-functions and applications*, ch. 2 | **NOT REACHED**; anything attributed to it is FROM MEMORY and I attribute nothing to it below | — |
| Broucke–Debruyne–Révész 2309.01567 §5, (5.5) | **CITED-SECOND** via frontier.md §D.4 (D1 read it; I did not re-read it) | used in §5.3 as a CONDITIONAL input |

Local files reproduced in `out/refs_read.txt` (file names and md5s of the PDFs/texts I read; the PDFs themselves stay
in my scratch directory, not in the tree).

---

## 2. Q1. What positivity and integrality prove in the Artin setting, and what they do not

### 2.1 Set-up (standard; CITED-READ via Wong §3.1 and HKMS §2)

K/k Galois, G = Gal(K/k), L(s,χ) = L(s,χ,K/k) for a (virtual) character χ. Facts used, with their origin:

- (F1) Multiplicativity L(s,χ₁+χ₂) = L(s,χ₁)L(s,χ₂); induction invariance L(s, Ind_H^G ψ, K/k) = L(s, ψ, K/K^H);
  L(s,1_G) = ζ_k; L(s, r_G) = ζ_K (Artin–Takagi: ζ_K = ∏_χ L(s,χ)^{χ(1)}). All three are **formal** identities of
  Euler products, once primes of K^H are identified with H-orbits on G/⟨Frob_p⟩ (the double-coset computation).
- (F2) **Hecke:** for ψ linear on H, L(s,ψ,K/K^H) is a Hecke L-function (Artin reciprocity), entire for ψ ≠ 1, and
  with a simple pole at s = 1 for ψ = 1 (Dedekind zeta of K^H). This is the only **analytic** input: its proof is
  Hecke's theta-function proof of the functional equation (Selberg axiom (iii), the P2 clause, for the abelian layer).
- (F3) **Brauer:** every character of G is a ℤ-combination of characters induced from linear characters of (elementary)
  subgroups; hence each L(s,χ) is meromorphic on ℂ and n_χ(s₀) := ord_{s₀} L(s,χ) ∈ ℤ. **Integrality of orders** is
  this, nothing else.

### 2.1′ Exact statements as read (added after bb's note B1; CITED-READ in the sources named, CITED-SECOND for the originals)

- **Convention for orders.** For a meromorphic function f and s₀ ∈ ℂ, ord_{s=s₀} f ∈ ℤ is the order of vanishing
  at s₀: positive at a zero, negative at a pole (−1 at a simple pole), 0 otherwise. Every source read uses this
  signed convention; in particular ord_{s=1} ζ_K = −1 and, for the trivial character, n(G, 1_G) at s₀ = 1 is −1.
- **Definition (Heilbronn character), verbatim from Bhakta Def. 4.0.1 (READ).** "Let K/F be a finite Galois extension
  of number fields with Galois group G. Let s₀ in ℂ be fixed. For each subgroup H of G the Heilbronn character Θ_H is
  defined as Θ_H(g) = Σ_χ n(H,χ)χ(g), where the summation is over all irreducible characters χ of H and
  n(H,χ) = ord_{s=s₀} L(s,χ,K/K^H)." Wong §3.1.3 (READ) is the same: "let K/k be a Galois extension of number fields
  with Galois group G, and fix s₀ ∈ ℂ … n(G,χ) = ord_{s=s₀} L(s,χ,K/k)". The range of s₀ is **all of ℂ**, s₀ = 1
  included; the integers n(H,χ) exist for every s₀ because of Brauer's meromorphy (Bhakta Thm 2.0.18: "Artin
  L-function L(s,χ,K/F) attached to an irreducible character χ admits a meromorphic continuation to whole ℂ").
- **Foote–Murty's inequality, verbatim from Wong Thm 3.9 (READ):** "Σ_{χ∈Irr(G)} n(G,χ)² ≤ (ord_{s=s₀} ζ_K(s))². In
  addition, if G is solvable and χ₀ is a character of G of degree one, then Σ_{χ≠χ₀} n(G,χ)² ≤
  (ord_{s=s₀} ζ_K(s)/L(s,χ₀,K/k))². In particular, Σ_{χ≠1_G} n(G,χ)² ≤ (ord_{s=s₀} ζ_K(s)/ζ_k(s))²." Bhakta
  Thm 4.0.3 (READ) states the first inequality identically and its proof (reproduced in §2.2(B) below) treats
  s₀ ≠ 1 and s₀ = 1 separately; at s₀ = 1 both sides equal 1 (Θ_G(g) ≡ −1, ord_{s=1} ζ_K = −1). So the statement
  proved is: **for every s₀ ∈ ℂ, with orders counted with sign, Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)²**, where n_χ(s₀) is the
  order at s₀ of the Artin L-function of the irreducible character χ of Gal(K/k). From the Cambridge first-page extract
  of the original (the only part reachable, READ): "Let E/F be a finite normal extension of number fields with Galois
  group G. For each virtual character χ of G, denote by L(s,χ) = L(s,χ,F) the Artin L-series attached to χ"; and
  "a well-known group-theoretic result of Brauer implies that L(s,χ) has a meromorphic continuation for all s". I
  could not see the original's theorem statement, so whether the original phrases s₀ = 1 explicitly is NOT verified;
  the secondary statements and proofs cover it.
- **Hecke's input, verbatim from Bhakta Thm 2.0.14 (READ):** "For a one dimensional character χ, L(s,χ,K/F) is entire
  for χ ≠ 1_G. And when χ = 1_G, L(s,χ,K/F) is holomorphic except at s = 1, where it has a pole. Moreover, L(s,χ,K/F)
  has no zero at s = 1." This is the whole analytic content of the method.
- **Aramata–Brauer, exact scope.** Wong Thm 3.1 (READ): "Let M/k be a Galois extension of number fields. Then
  ζ_M(s)/ζ_k(s) is entire." Heilbronn 1973 B.2 (READ): "If K is a normal extension of k, then ζ_K/ζ_k is an integral
  function of s", with the postscript crediting Aramata (Proc. Japan Acad. 9 (1933) 31–34) ahead of Brauer (Amer. J.
  Math. 69 (1947) 243–250). Mechanism (HKMS Lemma 2.5, READ): "There exist positive rational numbers λ_i and
  characters χ_i of G such that r_G = 1 + Σ λ_i χ_i, where each χ_i is the induction of a one-dimensional character
  of some cyclic subgroup of G"; hence (ζ_K/ζ_k)^N = ∏ L(s,χ_i)^{Nλ_i} with Nλ_i ∈ ℤ_{≥0}, a product of entire
  functions (Cor. 2.6). So the brief's "non-negative integer exponents" is exact after raising to a power N (or via
  Brauer's own ℤ-version of the induction theorem, CITED-SECOND); Aramata's λ_i are positive rationals, and HKMS
  Rem. 2.7 notes they need not exceed 1.
- **Uchida / van der Waall, exact scope.** Bhakta Thm 3.1.1 (READ): "Let K/F be an extension of number fields and K̃
  be [the] normal closure of K over F. Suppose that Gal(K̃/F) is solvable. Then ζ_K(s)/ζ_F(s) is entire." Wong Thm 3.2
  (READ) is identical. Proof input: Lemma 3.1.1 (READ), an induction identity Ind_H^G χ = Σ Ind_{H_i}^G χ_i with χ_i
  linear, valid when G = HA with A abelian normal, H ∩ A = 1, extended to solvable G; in Cimpoeaş's axiomatic form
  (READ) it is Thm 2.7 with Rem. 2.8 ("the hypothesis … is satisfied when G is solvable, according to [Murty–Raghuram,
  Lemma 2.4]").
- **Dedekind's conjecture** (ζ_M/ζ_k entire for every finite M/k) is **OPEN** in general (Bhakta §1, Cimpoeaş
  Introduction, Wong §3.1.1, all READ); it follows from Artin's conjecture, which is also open.

### 2.2 The theorems (labels as stated)

- **(A) Aramata–Brauer.** ζ_K/ζ_k is entire. CITED-SECOND. Two proofs read: (i) HKMS Lemma 2.5 + Cor. 2.6:
  r_G − 1_G = Σ λ_i Ind_{C_i}^G ψ_i with λ_i ∈ ℚ_{>0}, ψ_i ≠ 1 linear on cyclic C_i (Aramata's explicit
  decomposition); then (ζ_K/ζ_k)^N = ∏ L(s,ψ_i,K/K^{C_i})^{Nλ_i} is a product of entire functions, so the
  meromorphic ζ_K/ζ_k is entire. (ii) From (B) below at χ = 1_G (Bhakta Thm 4.1.1).
- **(B) Heilbronn–Stark lemma + Foote–Murty inequality.** Θ_G := Σ_{χ∈Irr G} n_χ(s₀)χ. Then Θ_G|_H = Θ_H for every
  H ≤ G (Frobenius reciprocity + (F1)); Θ_G(1) = ord_{s₀} ζ_K (Artin–Takagi); and
  **Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)².** CITED-SECOND (Bhakta Thm 4.0.3, Wong Thm 3.9). Proof, reproduced because every
  later claim rests on where each input enters: ⟨Θ_G,Θ_G⟩ = Σ n_χ² = |G|^{−1} Σ_g |Θ_G(g)|² (Parseval on G). For
  each g, Θ_G(g) = Θ_{⟨g⟩}(g) = Σ_{φ ∈ Irr⟨g⟩} n(⟨g⟩,φ) φ(g). All φ are linear (cyclic group), so by (F2)
  n(⟨g⟩,φ) ≥ 0 for s₀ ≠ 1, and |φ(g)| = 1 (unitarity), whence |Θ_G(g)| ≤ Σ_φ n(⟨g⟩,φ) = Θ_{⟨g⟩}(1) = Θ_G(1).
  Hence Σ n_χ² ≤ Θ_G(1)² = (ord ζ_K)². At s₀ = 1: n(⟨g⟩,φ) = −[φ = 1], Θ_G(g) ≡ −1, Σ n_χ² = 1 = (ord_1 ζ_K)². ∎
  Solvable refinement (Murty–Raghuram; Bhakta Lemma 4.1.1, CITED-SECOND): Σ_{χ ∉ S} n_χ² ≤ (ord_{s₀} ζ_K/ζ_{K^{G′}})²,
  S = linear characters; and Foote–Murty's own: G solvable, |G| = ∏ p_i^{n_i}, p₁ < p₂ < …, ord_{s₀} ζ_K ≤ p₂ − 2 ⇒
  all L(s,χ) holomorphic at s₀ (CITED-ABS via Bhakta Thm 4.3.3; Wong 2017 replaces ζ_K by ζ_K/ζ_k).
- **(C) Stark, Thm 3.** ord_{s₀} ζ_K ≤ 1 ⇒ every L(s,χ) holomorphic at s₀. CITED-SECOND (Bhakta 4.3.1, HKMS 3.1):
  from (B), Σ n_χ² ≤ 1, so at most one n_χ = ±1, and χ(1)·n_χ = ord ζ_K forces χ(1) = 1, so χ is linear and (F2)
  gives n_χ ≥ 0. If moreover s₀ is real, χ = χ̄ (conjugate orders agree), so χ² = 1: the Heilbronn character is a
  single real linear character ψ, and ord_{s₀} L(s,χ) = ⟨χ,ψ⟩ for all χ (CLZ Lemma 5.2, CITED-ABS). Heilbronn's
  Thm 1 (CITED-READ) is the same conclusion by the minimal-subgroup argument: a real simple zero of ζ_K is a zero of
  ζ_{k₂}, k₂ = compositum of the quadratic subextensions.
- **(D) Stark, Lemma 3 (the box).** For K ≠ ℚ, ζ_K has at most one zero in Re s > 1 − 1/(4 log D_K),
  |Im s| < 1/(4 log D_K), and if it exists it is real and simple. CITED-ABS (CLZ §1, Lemma 5.1). This is a statement
  about ζ_K **alone**: Landau's argument from the non-negativity of Λ_K (P1), the Hadamard product with conductor
  D_K and Γ-factor (P2), and the simple pole (P3). The group plays no role; the group then localises the zero to a
  quadratic character (C), and Lemma 8 (CITED-ABS, CLZ proof of Lemma 5.3) to a rational quadratic field ℚ(√d) ⊂ K
  when the zero is within 1/([K:ℚ]!·4 log D_K) of 1.
- **(E) Uchida–van der Waall.** M/k arbitrary with solvable normal closure ⇒ ζ_M/ζ_k entire. CITED-SECOND (Wong
  Thm 3.2; Cimpoeaş Thm 2.7 + Rem. 2.8): if Ind_H^G 1_H = 1_G + Σ Ind_{H_i} σ_i with σ_i having linear constituents
  (true for solvable G, Murty–Raghuram Lemma 2.4), then ord ζ_M = n(H,1_H) = n(G,1_G) + Σ n(H_i,σ_i) ≥ ord ζ_k.
- **(F) Stark's effective Brauer–Siegel.** Res_{s=1} ζ_K ≫_{[K:ℚ]} D_K^{−1/[K:ℚ]}, effective (CITED-ABS, CLZ §1),
  from (C)+(D) and the effective quadratic case.

### 2.3 What is NOT proved (and is not claimed anywhere in this literature)

- **Zero location.** The zeros of ζ_K/ζ_k are the zeros of ∏_{χ≠1} L(s,χ)^{χ(1)}; (B) constrains only how the
  multiplicity ord_{s₀} ζ_K is shared among the χ at a point where it is already non-zero. Nothing excludes a zero
  anywhere in the strip: that is GRH for Hecke/Artin L-functions.
- **The box zero.** (D) says "at most one", never "none". Its non-existence is the Siegel-zero problem (KT53(b)).
- **Artin's conjecture** (holomorphy of each L(s,χ)) in general: (B),(C) give it only "locally", when ord ζ_K is small.
- **Dedekind's conjecture** for M/k whose normal closure is not solvable: open (Aramata–Brauer needs the Galois
  group; Uchida–van der Waall needs the induction identity of (E), known for solvable G).

### 2.4 Map onto the P* clauses and the Selberg axioms (PROVED, elementary, given §2.2)

| step | P1 (non-neg. integer local data) | P2 (Γ-FE) | P3 (single pole) | P4 (Ramanujan) | Selberg axiom |
|---|---|---|---|---|---|
| Artin–Takagi ζ_K = ∏ L(s,χ)^{χ(1)}; induction invariance (F1) | **used in structured form only**: Λ_{ζ_K}(p^k) = r_G(Frob_p^k) log p = \|G\|·[f_p \| k] log p (unramified p). Bare non-negativity is not used | — | — | — | (v): b(p^k) = r_G(Frob^k)/k, bounded |
| Hecke: L(s,ψ) entire for linear ψ ≠ 1 (F2) | — | **used** (Hecke's FE proof) | **used** for ψ = 1 (simple pole of ζ_{K^H}) | — | **(ii) at the abelian layer** |
| Brauer: n_χ ∈ ℤ (F3) | — | — | — | — | (ii) weakened to meromorphy |
| Heilbronn–Stark, Parseval, unitarity \|φ(g)\| = 1 | — | — | — | — | pure finite group theory |
| Foote–Murty ⇒ Aramata–Brauer (A), Stark Thm 3 (C) | — | — | — | — | **conclusion: (ii) for ζ_K/ζ_k** |
| Stark Lemma 3 (D), box | **used (bare P1)**: −ζ_K′/ζ_K ≥ 0 coefficientwise | **used**: Hadamard product, log D_K | **used** | not needed (|χ(g)| ≤ χ(1)) | (ii),(iii) for ζ_K |
| L(1,χ) ≠ 0, hence Chebotarev | — | — | **used**: the simple pole of ζ_K at s₀ = 1 (ideal count) | — | follows from (B) at s₀ = 1: simple pole + holomorphy at the linear layer; Chebotarev's equidistribution is then a classical consequence, never an input to the divisor control |

Reading of the table. "Positivity" in this setting means two different things, and only one of them controls the
divisor:
- **zero-side positivity**, n(H,φ) ≥ 0 for linear φ of subgroups: this is Hecke's theorem, i.e. Selberg (ii) at the
  abelian layer, proved from the FE. It is the engine of (A)–(C),(E).
- **prime-side positivity**, Λ_K ≥ 0 (bare P1): it enters only (D), the box lemma for ζ_K itself, and gives
  "at most one", never a divisor statement about ζ_K/ζ_k.
In Selberg-class terms: ζ_K/ζ_k satisfies (i), (iii), (iv), (v) trivially (product of Artin L-functions with their
FEs; bounded b(n)); the only axiom in play is (ii), and Aramata–Brauer transfers (ii) from the Hecke L-functions to
the non-abelian quotient. Correction to the brief's phrasing: Chebotarev's **equidistribution** is nowhere an input;
what is needed on the prime side is the **existence** of Frobenius with the induction-compatible splitting of (F1).
Equidistribution appears only in §4 (the prime-side energy), where it is a consequence; the pole of ζ_K that
feeds L(1,χ) ≠ 0 is the P3 input.

---

## 3. Q2. Does the Heilbronn-character argument have a Beurling analogue? NO, theorem-shaped

### 3.1 The argument is exactly Wong's axioms (CITED-READ, Cimpoeaş Def. 2.2 and Thms 2.5–2.7)

Let G be a finite group and suppose integers n(H,σ) are given for every subgroup H ≤ G and every character σ of H,
with
- **ACH1** n(H, σ₁+σ₂) = n(H,σ₁) + n(H,σ₂);
- **ACH2** n(G, Ind_H^G σ) = n(H, σ);
- **ACH3** n(H, σ) ≥ 0 whenever σ has linear constituents.
Then Θ_H := Σ_{χ∈Irr H} n(H,χ)χ satisfies Θ_G|_H = Θ_H (Thm 2.6), n(G, r_G) = Σ n(G,χ)χ(1) (Thm 2.5), the
Foote–Murty inequality Σ n(G,χ)² ≤ n(G,r_G)² (proof of §2.2(B) verbatim: ACH3 on cyclic subgroups + unitarity), and
Uchida–van der Waall (Thm 2.7). Cimpoeaş's Example 2.4 is the Artin case n(H,σ) = ord_{s₀} L(s,σ,K/K^H). So:
**every conclusion of §2.2 (A)–(C),(E) is a formal consequence of ACH1–3, and ACH3 is the only non-formal axiom.**
(ACH1–2 are (F1); ACH3 is (F2).)

### 3.2 Lemma B1: in the strict-ℙ class no induction structure exists (PROVED, elementary)

**Lemma B1.** Let G be a finite group and p ↦ C_p an assignment of conjugacy classes ("Frobenius"), and define the
Artin-type Euler product L(s, r_G) := ∏_p det(1 − r_G(Frob_p) p^{−s})^{−1} for the regular representation r_G (which
is faithful; for a general representation ρ the eigenvalue step below gives only Frob_p ∈ ker ρ, so "ρ faithful" is
the hypothesis if the lemma is read for L(s, ρ) in place of L(s, r_G)). Then L(s, r_G) = ∏_p (1 − p^{−s})^{−m_p}
for some m: ℙ → ℤ_{≥0} (a Beurling system with support exactly ℙ, constant multiplicity across prime powers) iff
Frob_p = 1 and m_p = |G| for every p, i.e. L(s, r_G) = ζ^{|G|}.

*Proof.* r_G(g) is a permutation matrix; an element g of order f acts on G by multiplication with |G|/f cycles of
length f, so det(1 − r_G(g)T) = (1 − T^f)^{|G|/f} and the local factor at p is (1 − p^{−f_p s})^{−|G|/f_p}, with
Λ(p^k) = |G|·[f_p | k]·log p. The Beurling factor (1 − p^{−s})^{−m_p} has Λ(p^k) = m_p log p for all k ≥ 1. Equality
at k = 1 forces f_p = 1 (else the left side is 0 while m_p = Λ(p)/log p, and at k = f_p the left side is |G| ≠ 0,
so m_p ≠ 0, contradiction); then m_p = |G|. ∎

Consequences. (i) The data of a strict-ℙ D-arith system, (m_p)_p with m_p ∈ ℤ_{≥0} bounded, is of the form
"regular character on Frobenius powers" only when it is constant and the Frobenius is trivial: there is no
non-trivial group, hence no ACH1–2, hence no Heilbronn character, for any m ≢ const. (ii) The same computation with
local factors (1 − p^{−f_p s})^{−|G|/f_p} is exactly the **ideal system** of a Galois extension (f_p = residue degree,
|G|/f_p = number of primes above p), which is why §3.1 of the synthesis found the Dedekind instances only in the
ℕ-support class: the induction structure *is* the ℕ-support. (iii) Per-prime groups G_p do not help: the local
factor of a Beurling prime with constant multiplicity is (1 − p^{−s})^{−m}, which is det(1 − ρ(g)p^{−s})^{−1} (all
eigenvalues of the unitary ρ(g) equal to 1, i.e. g ∈ ker ρ, so g = 1 for faithful ρ) only
for g = 1 in a representation of dimension m; a Heilbronn character needs one G for all p.

### 3.3 Prop B2: the ℕ-support class has the structure formally, and divisor control is exactly ACH3 (PROVED, formal)

**Definition (Beurling Galois datum).** A Beurling system P (any locally finite support in [2,∞), multiplicity one at
each g-prime for simplicity), a finite group G, and a map p ↦ C_p from g-primes to conjugacy classes. For H ≤ G and
a character σ of H define L(s,σ;H) := ∏_{𝔮 ∈ P_H} det(1 − σ(Frob_𝔮) N𝔮^{−s})^{−1}, where the g-primes 𝔮 of the
"intermediate system" P_H above p are the H-orbits on G/⟨Frob_p⟩, with N𝔮 = p^{f_𝔮}, f_𝔮 = orbit length, and
Frob_𝔮 the induced class in H. (This is the number-field recipe with the arithmetic removed.)

**Prop B2.** (a) [PROVED, formal] L(s,σ₁+σ₂;H) = L(s,σ₁;H)L(s,σ₂;H); L(s, Ind_H^G σ; G) = L(s, σ; H); L(s,1_G;G) = ζ_P;
L(s, r_G; G) = ζ_{P_G}, the Beurling system with g-primes p^{f_p} of multiplicity |G|/f_p (support ⊆ {p^f}, so ⊆ ℕ
when P = ℙ). The double-coset computation that proves these for number fields uses only the set-theoretic
Frobenius, so it transfers verbatim. (b) [PROVED, by §3.1] Let Ω be a region on which every L(s,σ;H) is
meromorphic, and set n(H,σ) := ord_{s₀} L(s,σ;H) for s₀ ∈ Ω. ACH1–2 hold by (a). If **ACH3** holds on Ω, i.e. every
L(s,λ;H) with λ linear on H ≤ G, λ ≠ 1, is holomorphic on Ω (and ζ_{P_H} has at most the pole at 1), then on Ω:
Σ_χ n(G,χ)² ≤ (ord ζ_{P_G})², ζ_{P_G}/ζ_P has no poles, Stark's "ord ζ_{P_G} ≤ 1 ⇒ all L(s,χ;G) holomorphic", and
Uchida–van der Waall for the intermediate systems of solvable G. (c) [PROVED, trivial] For abelian G the conclusion
"ζ_{P_G}/ζ_P = ∏_{λ≠1} L(s,λ;G) has no poles" is read off from ACH3 directly; the machinery adds nothing. For
non-abelian G it adds the
transfer from the linear layer of *subgroups* to the non-abelian characters of G (Brauer induction), which is
Aramata–Brauer's whole content.

**What the counting hypothesis does not supply.** ACH3 is a statement about the *twisted* systems L(s,λ;H). By partial
summation, N_{λ,H}(x) := Σ_{N𝔞 ≤ x} λ(𝔞) ≪ x^{θ′} implies holomorphy of L(s,λ;H) on Re s > θ′ (PROVED, standard),
and conversely holomorphy with polynomial growth gives twisted counting bounds; so ACH3 on Re s > θ′ is a
**twisted-counting hypothesis**. The D-arith hypothesis N_{P_G}(x) = Ax + O(x^{θ+ε}) is the *untwisted* count. The
untwisted count does not imply the twisted ones: K = ℚ(√D) has θ_K ≤ 1/3 (Landau) and ACH3 here is "L(s,χ_D) is
entire", which is Hecke/Dirichlet and not a consequence of the ideal count, and its zero-freeness in Re s > 2/3 is
Siegel-hard (synthesis §3.1, bb-confirmed). So in the one class where the structure exists, divisor control is bought
by the FE (Hecke), and zero location is not bought at all.

### 3.4 Other structures: groupoids, Hopf algebras, supercharacters, infinite groups (HEURISTIC)

The proof of §2.2(B) uses exactly three properties of finite-group character theory: (i) a finite-dimensional
*-algebra of class functions with a positive-definite inner product in which Σ n_χ² is the norm of Θ (Parseval);
(ii) Frobenius reciprocity, so that Θ restricts compatibly (Heilbronn–Stark) and induction from the linear layer
reaches every character (Brauer); (iii) a **unitary linear layer** that covers G: every g lies in a subgroup all of
whose irreducibles are one-dimensional with |φ(g)| = 1, and on that layer orders are ≥ 0. Supercharacter theories
(Diaconis–Isaacs; Wong ch. 4, Cimpoeaş) generalise (i)–(ii) and still need a finite group and ACH3. A groupoid or a
finite-dimensional Hopf algebra with a Brauer-type induction theorem would reproduce (i)–(ii); (iii) is always an
analytic hypothesis about L-functions attached to the "linear" objects, never a formal consequence of (i)–(ii). An
infinite group acting on the primes (e.g. a shift p ↦ next prime) has no finite-dimensional character theory and no
Brauer theorem. I see no structure in which (iii) comes for free, and Lemma B1 shows the strict-ℙ class admits no
candidate structure of Frobenius type in any case. HEURISTIC in the general-structure claim; PROVED for groups.

### 3.5 The theorem-shaped NO

**Prop B4 (divisor control from positivity needs an induction structure and an analytic linear layer).**
(1) [PROVED] Any argument deriving ord_{s₀}(ζ_{P_m}/ζ) ≥ 0 or Σ n_χ(s₀)² ≤ (ord ζ_{P_m})² from "non-negative orders at
a bottom layer" by Heilbronn's method is an instance of ACH1–3 for a finite group G with ζ_{P_m} = L(s,r_G;G) and
ζ = L(s,1_G;G).
(2) [PROVED, Lemma B1] If supp P_m = ℙ with constant multiplicity across prime powers (D-arith's class) and the
L(s,·;·) are Frobenius-type Euler products, then m ≡ |G| and Frob ≡ 1: no non-trivial instance exists.
(3) [PROVED, Prop B2] If supp P_m ⊆ ℕ is the ideal system of a Beurling Galois datum, then ACH1–2 hold and the
conclusions hold on any region where ACH3 holds; ACH3 is a hypothesis on twisted counting functions which the
untwisted D-arith hypothesis does not imply, and for abelian G the conclusion is read off from ACH3 directly; the
machinery adds nothing.
(4) [CITED, synthesis §3.1 + §2.3] In the one class where ACH3 is a theorem (number fields, via Artin reciprocity +
Hecke's FE), the output is Aramata–Brauer and Stark's local holomorphy, and nothing about zero location.
Hence no mechanism of this type pays D-arith's pole budget in the strict-ℙ class, and in the ℕ-class the payment is
the FE clause. No YES was found; §5.3 shows moreover that the statement such a mechanism would prove in the
strict-ℙ class ("F_m has no poles in Re s > θ") is false (CONDITIONAL on C1, C2).

### 3.6 Provisional kill test KT-B1 (number to be assigned by the Riemann researcher at closure)

**Scope.** A proposal P claims that, for a class 𝒞 of integer-multiplicity systems (m: ℙ → ℤ_{≥0} bounded, or an
ℕ-support variant) with N_{P_m} = Ax + O(x^{θ+ε}), positivity and integrality control the divisor of
F_m = ζ_{P_m}/ζ on a region Ω (e.g. "no poles at ζ's zeros in Ω", or "Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_{P_m})²").

**Why the test is a condition and not a verdict.** Every known proof of such a statement (Aramata–Brauer, Heilbronn,
Stark, Foote–Murty, Uchida–van der Waall) is an instance of ACH1–3 (§3.1, PROVED), and those axioms refer to a named
structure. So a proposal can be held to exhibiting that structure, item by item, and each item has a yes/no answer
that a reviewer can check from the proposal's own definitions. The "expected NO" is theorem-shaped only because
Lemma B1 (§3.2) shows item 1 has the answer NO for every non-constant m in the strict-ℙ class; for other classes
the test does not presume the answer.

**The conditions.** P passes KT-B1 iff it does all of the following, in writing, before any run on ζ.

1. **The induction structure (the group acting on the primes).** Name a finite group G and a map p ↦ C_p from the
   g-primes of the system to conjugacy classes of G ("Frobenius"), and verify the identity
   ζ_{P_m}(s) = L(s, r_G; G) := ∏_p det(1 − r_G(Frob_p)p^{−s})^{−1} and ζ(s) = L(s, 1_G; G) at the level of Euler
   products, i.e. the splitting law Λ_{P_m}(p^k) = r_G(Frob_p^k) log p = |G|·[ord(Frob_p) | k]·log p.
   *Check:* for strict-ℙ support (constant multiplicity across prime powers) this holds iff m_p = |G| for all p and
   Frob_p = 1 (Lemma B1) — so a strict-ℙ proposal passes item 1 iff m is constant, in which case F_m = ζ^{|G|−1} and
   there is nothing to prove. For ℕ-support, read off f_p (the power p^{f_p} carrying the g-prime) and g_p (its
   multiplicity) and check f_p·g_p = |G| for every p and that G has an element of order f_p; if either fails, item 1
   fails.
2. **Brauer induction and the intermediate L-functions.** Exhibit, for every subgroup H ≤ G and every character σ
   of H, the Euler product L(s,σ;H) over the intermediate system P_H (H-orbits on G/⟨Frob_p⟩, norms p^{f}), and
   verify ACH1 (multiplicativity in σ) and ACH2 (L(s, Ind_H^G σ; G) = L(s, σ; H)) as identities of Euler products.
   *Check:* these are the double-coset computation of §3.3(a); a proposal that uses "Brauer induction" without
   intermediate Euler products has nothing to induce and fails item 2.
3. **The linear layer (ACH3) and its analytic source.** State the theorem that L(s,λ;H) is holomorphic on Ω for
   every linear λ ≠ 1 of every H ≤ G (and ζ_{P_H} holomorphic on Ω apart from s = 1), and name its proof. *Check:*
   classically the source is Hecke's FE (P2) via Artin reciprocity; a proposal without an FE must instead supply the
   twisted counting bounds N_{λ,H}(x) = Σ_{N𝔞≤x} λ(𝔞) ≪ x^{θ′} for Re s > θ′ ⊇ Ω and derive them from its
   hypotheses. The untwisted hypothesis N_{P_m} = Ax + O(x^{θ+ε}) does not imply them (the ζ_K instance with
   θ_K = 1/3 and λ = χ_D is the witness, synthesis §3.1); a proposal that asserts ACH3 from the untwisted count
   alone fails item 3.
4. **The Chebotarev-type input, declared.** State which density statement about {p : Frob_p ∈ C}, if any, the
   argument uses, and the line where it enters. *Check:* the divisor-control steps of §2.2 use **none**
   (L(1,χ) ≠ 0 comes from the simple pole plus linear-layer holomorphy, and equidistribution from that, classically);
   so a proposal whose zero-side argument invokes an
   equidistribution δ(C) = |C|/|G| has imported a prime-density input stronger than N = Ax + O(x^θ) and must derive
   it from its hypotheses or fail item 4. (Equidistribution legitimately enters prime-side bookkeeping only, §4.2.)
5. **What is claimed about zeros.** State explicitly whether the output constrains any zero of any L(s,λ;H) in Ω.
   *Check:* the honest Heilbronn output is "no poles and an order inequality, nothing on zero location"; an output
   constraining a zero of an abelian-layer L-function (for ℚ(√D): L(s,χ_D) in Re s > 2/3) is a GRH-type claim and
   goes to KT53(b)/KT58.
6. **Calibration runs**, with the failing item named for each: the ideal system of ℚ(√D) at θ_K = 1/3 (must pass 1–3
   with G = C₂ and ACH3 = Hecke, and answer "nothing" at item 5; KT58); TW (real weights: item 1 undefined, r_G is
   integer-valued); BDR-deletion (m_p ∈ {0,1}: item 1 fails by Lemma B1, since r_G(Frob_p^k) = |G| ≠ 0 at
   k = ord Frob_p); G = ζ·Z_fake(3^{−s}) (local data 1 + N_k at 3^k, unbounded in k: item 1 fails, not of the form
   |G|·[f | k]; a proposal surviving item 1 on G has proved a falsehood, since F = Z_fake(3^{−s}) has pole rows on
   Re s = 0 and Re s = 1); PP(γ₁) of §5.3 (m_p ∈ {0,1,2,3}: item 1 fails by Lemma B1; F_m has poles at ρ₁, ρ̄₁ (almost
   surely, unconditionally), with θ_ms ≤ 1/4 under C1 and (M2) and θ_pw ≤ 2/5 under C1–C2, so a "no poles in
   Re s > θ" output is false on it under C1–C2).

**Verdict rule.** Fail at any item ⇒ the proposal has not shown divisor control from positivity for its class; the
named item is the reason. Pass at all items ⇒ the proposal has reproduced the Heilbronn machinery for a class with
an honest Galois datum and an honest linear-layer theorem, and its content is the item-3 theorem, which is to be
labelled as the FE clause (or the twisted-counting input) and sent to KT53/KT58 if item 5 says anything.

### 3.7 Calibration table (the Heilbronn mechanism run on the zoo; dictionary names)

| object | local data | step where the mechanism stops | divisor of F = object/ζ, for the record |
|---|---|---|---|
| DH, EP5, EPQ2 | no Euler product | **undefined** (no m_p) | — |
| TW_raw / TW_fix | real weights 1 − 2Re p^{k(ρ₀−1)} | **step 1**: r_G is integer-valued, no G | poles at ρ_ζ + ρ₀ − 1, Re 0.35 = θ_TW: on the boundary, consistent with S1/S2 |
| N8, ζ_A | continuous / real atoms | **undefined** (no integrality) | finite divisor, no poles |
| BDR-deletion | m_p ∈ {0,1} | **step 1** (Lemma B1: m_p = 0 impossible for r_G(Frob^k) at k = ord Frob) | zero at α = 2θ_ms; poles at ρ′ + α − 1, Re ≤ α/2 under QRH(1 − α/2): boundary |
| PT2 | moved primes, multiplicity 1 | **undefined**: F is a ratio over two different supports, no common Frobenius | θ ≈ 1/2 |
| G = ζ·Z_fake(3^{−s}) | 1 + N_k at 3^k, ≍ 3^k | **step 1**: not of the form \|G\|[f\|k] (and P4 fails) | pole rows on Re 0 and Re 1, double pole at 1: a surviving mechanism is refuted |
| ζ_K, K = ℚ(√D) (KT58 object) | ideal system, θ_K ≤ 1/3 | **passes 1–2** with G = C₂ and ACH3 = Hecke; step 3: concludes nothing about zeros | F = L(s,χ_D), entire; zeros = GRH question; passes KT58 |
| ζ_K, K/ℚ Galois non-abelian (e.g. S₃ closure, §4.3) | ideal system | passes 1–2; the non-abelian transfer is the only non-tautological case | F = ∏_{χ≠1} L(s,χ)^{χ(1)}, entire (Aramata–Brauer), ≍ T log T zeros |
| PP(γ₁) (§5.3) | m_p ∈ {0,1,2,3} | **step 1** (Lemma B1) | simple poles at ρ₁, ρ̄₁ (a.s., unconditional); θ_ms ≤ 1/4 (C1, (M2)), θ_pw ≤ 2/5 (C1–C2): refutes "no poles in Re s > θ" under C1–C2 |

---

## 4. Q3. Foote–Murty's quadratic inequality against Prop D's coefficient-energy inequality

### 4.1 Side by side

| | Foote–Murty (§2.2 B) | Prop D (frontier §D.1) |
|---|---|---|
| statement | Σ_χ n_χ(s₀)² ≤ (ord_{s₀} ζ_K)² | Σ_{n∈[y,2y)} \|c_n\|² ≪ y^{2σ′} log² y, then Σ\|c_p\| ≥ y^{β₀−ε} ⇒ σ ≥ β₀/2 (integer) |
| side of the explicit formula | **zero side**: orders at one point s₀ | **prime side**: energy of log F's coefficients at one scale y |
| the Parseval used | on L²(G), finite group: Σ n_χ² = \|G\|^{−1}Σ_g\|Θ(g)\|² | on L²(dt): Montgomery–Vaughan, ∫_Y^{2Y}\|Σ c_n n^{−iτ}\|² ≥ (Y/2)Σ\|c_n\|² |
| the trivial bound that closes it | unitarity + positivity at the cyclic layer: \|Θ(g)\| ≤ Θ(1) | Borel–Carathéodory + Mellin shift: \|H\| ≪ log t on Re s ≥ σ′ |
| moment | first-moment object (a vector of orders) measured in a quadratic norm | second moment in t (mean square) |
| scale | none (a single point; "all primes") | dyadic y ↔ zero-side resolution 1/log y |
| where integrality enters | n_χ ∈ ℤ, and x² ≥ \|x\| on ℤ: Σ n² ≤ 1 ⇒ a single ±1 (Stark) | c_p ∈ ℤ, and \|c\|² ≥ \|c\|: Σ\|c_p\| ≤ Σ c_p² (Step 6) |
| hypotheses on the divisor | none: ord ζ_K may be anything, ≍ T log T points | (H4): finitely many divisor points above σ |
| what it controls | distribution of a given multiplicity among the factors; **no poles** | the abscissa σ below which a finite planted divisor cannot be continued |

**Which object each constrains (bb note B3).** Foote–Murty constrains the vector (n_χ(s₀))_χ ∈ ℤ^{Irr G} of orders of
the factors of ζ_K at ONE point s₀, by the single number ord_{s₀} ζ_K; it is a statement about multiplicities, with no
range in s and no prime in sight. Prop D constrains the coefficient energy Σ_{n∈[y,2y)}|c_n|² of log F over a RANGE of
primes, by the abscissa σ′ of polynomial-growth holomorphy of log F (after removing finitely many divisor points); it
is a statement about prime-side weights, with no multiplicity in sight. A "special case" claim in either direction
would need a mapping sending orders at a point to coefficient energies over a range (or back); the explicit formula
(§4.2) maps orders at ALL points, linearly, to the prime-side weights c_n, never to their squares, and a single point
s₀ has no prime-side image at all (it corresponds to the scale y → ∞ limit of every dyadic block). So neither is a
special case of the other, and I make no such claim. Foote–Murty is blind to primes and to heights; Prop D is blind
to the factorisation of the object and needs a sparse divisor. The two share one atom, "x² ≥ |x| on ℤ", applied on
opposite sides of the explicit formula.

### 4.2 Explicit-formula bookkeeping for F = ζ_K/ζ, K/ℚ Galois with group G (PROVED, standard identities)

- Prime side. For unramified p, Λ_{ζ_K}(p^k) = r_G(Frob_p^k) log p (Lemma B1's computation), so
  Λ_F(p^k) = (r_G(Frob_p^k) − 1) log p, and in (H2)'s normalisation c_{p^k} = (r_G(Frob_p^k) − 1)/k. At k = 1:
  **c_p = |G| − 1 if p splits completely, c_p = −1 otherwise** (ramified p: finitely many, inertia-fixed version).
  log F = Σ_{χ≠1} χ(1) log L(s,χ): the prime side of F is the regular character minus the trivial one, evaluated on
  Frobenius.
- Zero side. div F = Σ_{χ≠1} χ(1)·div L(s,χ); ord_ρ F = ord_ρ ζ_K − ord_ρ ζ = Θ_G(1) − n_1(ρ) ≥ 0 (Aramata–Brauer).
  F is entire, F(1) = ∏_{χ≠1} L(1,χ)^{χ(1)} ≠ 0 (Foote–Murty at s₀ = 1), conductor q_F = D_K (conductor–discriminant),
  Γ_F = Γ_{ζ_K}/Γ_ℝ(s), degree |G| − 1.
- Weil's explicit formula for F, schematically (normalisation as in the team's dictionary §1.2; no pole term since
  F is entire with F(1) ≠ 0): Σ_{ρ: F(ρ)=0} (ord_ρ F)·ĥ(γ_ρ) = [archimedean integral with log D_K and the Γ-terms]
  − 2 Σ_{p,k} (r_G(Frob_p^k) − 1)(log p) p^{−k/2} h(k log p). The zero-side weights are the Heilbronn differences
  Θ_G(1) − n_1, and the prime-side weights are the Heilbronn character's **dual**, r_G − 1 on Frobenius. The
  explicit formula is linear in c_p; Prop D's energy Σ c_p² has no single-point zero-side counterpart. Its zero-side
  counterpart (by Plancherel in t) is the mean square of the zero-side sum over a window of heights ≍ Y, a
  pair-correlation-type quantity, not an order at a point.
- Energy at scale y: Σ_{[y,2y)} c_p² = (|G|−1)² π_split + π_nonsplit = π_{[y,2y)}·(|G|−1)(1 + o(1)) by Chebotarev
  (densities 1/|G| and 1 − 1/|G|). So Σ c_p² ≍ y/log y: Prop D's σ′ would have to be ≥ 1/2 − ε, and indeed log F is
  singular on Re s = 1/2 at every zero of every L(s,χ), χ ≠ 1 (≍ T log T of them): (H4) fails, Prop D does not
  apply, and F = ζ_K/ζ is the model of D.3's "uncontrolled ratio with its own zero cloud". Mean: Σ c_p ~ 0·π, which
  is the prime-side shadow of F(1) ≠ 0 (L(1,χ) ≠ 0 from the simple pole plus linear-layer holomorphy; Chebotarev
  follows).
- Prop D run on ζ_K relative to ζ: the "planted" zeros are those of L(s,χ) at β₀ = 1/2 (under GRH), with energy
  ≍ y/log y = y^{2σ′ − o(1)}, σ′ = 1/2. This is not equality in Prop D's integer bound β₀ ≤ 2σ′ at those zeros (with
  β₀ = σ′ = 1/2 it reads 1/2 ≤ 1). What is saturated is Σ|c_p| ≤ Σc_p² ≪ y^{2σ′} (|c_p| ≥ 1, both ≍ y/log y), i.e.
  equality for β₀ = 1 as the abscissa of Σ|c_p|p^{−s}, the zeros at 1/2 strictly inside. No contradiction, no
  information: that inequality is saturated by the FE-governed object, as TW saturates the real case
  (frontier §D.1) (here only Σ|c_p| ≤ Σc_p² is saturated, so the analogy is looser).

### 4.3 COMPUTED check of the energy (`out/energy_zetaK.py`, `out/energy_zetaK.txt`)

K = ℚ(2^{1/3}, ω), G = S₃, |G| − 1 = 5; p splits completely iff p ≡ 1 (mod 3) and 2 is a cube mod p. Sieve to
2^{25}; dyadic blocks [y, 2y), y = 2^{10} … 2^{24}.

| y | π_{[y,2y)} | Σ c_p | Σ c_p² | Σc_p²/π | mean c_p |
|---|---|---|---|---|---|
| 2^{10} | 137 | −5 | 665 | 4.854 | −0.037 |
| 2^{14} | 1612 | 2 | 8068 | 5.005 | +0.001 |
| 2^{18} | 20390 | −128 | 101438 | 4.975 | −0.006 |
| 2^{20} | 73586 | 82 | 368258 | 5.005 | +0.001 |
| 2^{22} | 268216 | −730 | 1338160 | 4.989 | −0.003 |
| 2^{24} | 985818 | −228 | 4928178 | 4.999 | −0.0002 |

Energy per prime → 5 = |G| − 1, mean → 0, as §4.2 predicts. Illustration only; nothing in §4 depends on it.

### 4.4 Prop B3: Prop D holds for poles, and N9.1 already covers them (PROVED, sketch)

Replace (H4) by (H4′): in Re s > σ, F has finitely many zeros and poles s_j of orders ±m_j, with β₀ := max Re s_j.
Then the conclusion of Prop D is unchanged: σ ≥ β₀ − κ/2 (real), σ ≥ β₀/2 (integer).
*Proof.* Step 1: log F = −m_j log(s − s_j) + holomorphic near a pole; since E1(z) = −γ − log z + O(z), the correction
is −m_j E1((s − s_j)L) (sign flipped relative to a zero), and the continuous part of μ acquires −m_j u^{s_j−1}du/log u.
Borel–Carathéodory is applied to F̃ = F·∏_j ((s − s_j)/(s + c))^{∓m_j}, zero- and pole-free and polynomially bounded
by (H5) read for F̃. Steps 2–4 are unchanged. Step 3 (continuous part negligible away from the γ_j) is unchanged, now
summed over finitely many j. Step 5: a pole is a singularity of log F, so the abscissa of absolute convergence of
Σ c_n n^{−s} is ≥ β₀. Step 6 unchanged. ∎
At the kernel level (names as in wall5/T/N9_KERNEL.md, file wall3/T/lean/N9Lemmas.lean,
namespace N9, axioms [propext, Classical.choice, Quot.sound]): `N9.lemma_a` / `N9.lemma_a_nat` (N9.1(a), KERNEL,
pointwise in s) state that under Σ‖e_i‖ν(i)^{−Re s} < ∞ the series converges absolutely and exp(Σ′ e_i ν(i)^{−s}) ≠ 0;
the exponential of a finite value is finite, so the recorded lemma already excludes a pole of G = ζ_P/ζ at ρ₀
together with a zero. `N9.N91c_contra` / `N9.N91c_contra_nat` (N9.1(c) packaging: integer e, Σ|e|ν^{−β′} = ∞ for all
β′ < β₀ ⇒ Σ|e|²ν^{−2σ} = ∞ for all σ < β₀/2) therefore read verbatim for a pole at β₀. **NOT kernel-checked** (per
N9_KERNEL.md "What is NOT formalized"): the holomorphy identification, i.e. ζ_P = ζ·G, log G = Σ e p^{−ks}/k, and
holomorphy of G near the point; also the partial-summation growth step and the heuristic θ₂ ≥ σ.

---

## 5. Q4. The strongest "integer multiplicities + positivity control the divisor of F_m" that is not GRH-hard

Setting as in Q-C: m: ℙ → ℤ_{≥0} bounded, N_{P_m} = Ax + O(x^{θ+ε}), F_m = ζ_{P_m}/ζ meromorphic on Re s > θ.

- **(S1) PROVED (trivial).** In Re s > θ, ζ_{P_m} is holomorphic apart from s = 1, so every pole of F_m lies at a
  zero ρ of ζ and has order ≤ ord_ρ ζ: ord_{s₀} F_m ≥ −ord_{s₀} ζ, with equality iff ζ_{P_m}(s₀) ≠ 0. A pole of F_m
  at a non-zero of ζ in Re s > θ is impossible, because it would be a pole of ζ_{P_m} and raise θ (position_twist's
  "extra poles raise θ instead of planting anything").
- **(S2) PROVED (sketch, Prop B3).** In Prop D's controlled class ((H1)–(H3),(H4′),(H5),(H6)) the entire divisor of
  F_m, zeros and poles alike, lies in Re s ≤ 2σ. This is D-arith's shape made symmetric, and it is the strongest
  statement of the kind I can prove. It is sharp for zeros (BDR-deletion, α = 2θ_ms) and for poles (PP, §5.3; under
  C1 and (M2), which give θ_ms = 1/4 exactly).
- **(S3) "F_m has no poles in Re s > θ" (the Dedekind direction) is FALSE in the strict-ℙ class**, CONDITIONAL on C1
  (the BDR (5.5)-type discrepancy for the densities below, for the growth bound) and C2 (the mean values (M2), (M4)),
  which together give θ_pw ≤ 2/5 < 1/2 (§5.3); the poles themselves are almost surely unconditional. So, CONDITIONAL
  on C1, C2, the Dedekind direction is not a Beurling theorem; it is a property of the Galois datum plus ACH3, as §3
  says.
- **(S4) HEURISTIC.** Beyond the controlled class, how many poles F_m can carry on Re s = 1/2 at a given θ is the
  D.3 energy accounting (≈ y^{β₀} poles at height ≈ y per unit of prime-side integer energy y^{β₀}), which is gap (a)
  verbatim. Nothing here moves it. The one-point order inequality a Heilbronn structure would give (Σ n_χ² ≤ (ord)²)
  is unavailable in this class by Lemma B1, and in the ℕ-class it is the FE clause (Prop B2(c)).
- **In the ℕ-support class** the no-pole statement contains Dedekind's conjecture for every number field whose ideal
  count has exponent < 1/2 (quadratic: Aramata–Brauer; cubic, Galois or not: Uchida–van der Waall, closure S₃ solvable;
  the ideal-count exponents for cubic fields below 1/2 are FROM MEMORY and not needed for the point). "Not GRH-hard"
  there means "at most Dedekind-hard", and Dedekind for non-solvable closures is open.

### 5.3 The object PP(γ₀): poles of F_m at a zero pair of ζ, with θ_ms ≤ 1/4 and θ_pw ≤ 2/5 (PROVED sketch; poles a.s. unconditional, exponents CONDITIONAL on C1, C2; not computed in B; T's sieve is COMPUTED consistency evidence only)

*Construction* (BDR-deletion's recipe, frontier §D.4, with the sign reversed and a p^{±iγ₀} twist; frontier D.4's own
remark anticipated the two-sided version for complex zeros). Fix γ₀ > 0. For p ≥ 5 put
f_+(p) = 2cos⁺(γ₀ log p)·p^{−1/2}, f_−(p) = 2cos⁻(γ₀ log p)·p^{−1/2} (cos^± = max(±cos, 0); both < 1 for p ≥ 5; set
f_± = 0 at p = 2, 3). Run two independent Broucke–Vindas selections with F_±(x) = Σ_{p≤x} f_±(p) ≍ x^{1/2}/log x:
a multiset A of added primes and a set D of deleted primes (the support of the second selection). A is a multiset
because the Broucke–Vindas procedure picks one prime P_j per unit interval (j−1, j], namely the p with
F_+(p−) < U_j ≤ F_+(p); as each increment f_+(p) < 1, a prime can be hit by at most two consecutive intervals, so
mult_A(p) ∈ {0,1,2}, and the doubly-hit primes are a.s. finitely many (Claim (i); its Borel–Cantelli argument, given
for f_−, applies verbatim to f_+). Deletions are taken as a set because m_p ≥ 0 allows one deletion per prime; the
doubly-selected deletions, also a.s. finitely many (Claim (i)), are the only place the deleted multiset and its support differ, and their
contribution to log F_m is a finite sum, hence entire. A and D are disjoint because supp f_+ ∩ supp f_− = ∅. Define m_p := 1 + mult_A(p) − [p ∈ D] ∈
{0,1,2,3}. Then ζ_{P_m} = ζ·ζ_A/ζ_D and F_m = ζ_A/ζ_D, with log F_m = Σ_p e_p p^{−s} + Σ_{k≥2} Σ_p e_p p^{−ks}/k,
e_p = m_p − 1.

*Claim.* Almost surely: (i) on Re s > 1/4,
  F_m(s) = ζ(s + ½ − iγ₀)ζ(s + ½ + iγ₀)·e^{R(s)}, R holomorphic
(equivalently log F_m = log ζ(s + ½ − iγ₀) + log ζ(s + ½ + iγ₀) + R wherever the logarithms are defined); and (ii) on
Re s > 1/4 + ε, R(s) ≪_ε √log(|t|+2).
*Sketch.* The k ≥ 2 terms converge absolutely for σ > 1/4 since #{altered p ≤ x} ≪ x^{1/2}. Write f := f_+ − f_−
= 2cos(γ₀ log p)p^{−1/2}. The k = 1 term is Σ_p f(p)p^{−s} + D(s), D(s) := Σ_p (e_p − f(p))p^{−s}, and
Σ_p f(p)p^{−s} = Σ_p [p^{−(s+½−iγ₀)} + p^{−(s+½+iγ₀)}] = log ζ(s+½−iγ₀) + log ζ(s+½+iγ₀) − (prime-power tails,
absolutely convergent for σ > 0). *Part (i), PROVED (sketch), almost surely and unconditionally:*
Σ_{p≤x}(e_p − f(p)) = Δ_+(x, 0) − Δ_−(x, 0), where Δ_±(x, 0) is the selection count minus F_±(x); the Broucke–Vindas
procedure picks one prime per unit interval of F_±, so the count of the + multiset differs from F_+(x) by at most 1
deterministically, and the − selection, taken as a set, differs from its multiset count by its double hits, which are
almost surely finitely many (Borel–Cantelli: a double hit at p needs the increment f_−(p) to straddle an integer j,
and then has probability ≤ f_−(p)²/4 ≤ 1/p; the expected number is ≤ Σ_j 1/p_j < ∞, p_j the prime whose increment
straddles j, since F_−(p_j) ≈ j and F_−(x) ≪ x^{1/2} give p_j ≫ j²). So the
partial sums are bounded almost surely (by 2 plus the a.s. finite number of double hits of the − selection), and by
partial summation D(s) converges and is holomorphic on Re s > 0 for almost every realisation, with no use of C1; R = D + (k ≥ 2 terms) − (prime-power tails) is holomorphic on Re s > 1/4.
*Part (ii), CONDITIONAL on C1:* partial summation alone gives only |D(σ + it)| ≪ |s|/σ. The growth bound is the BDR
(5.5) statement for each selection, |Σ_{selected ≤ x} p^{−it} − ∫_1^x u^{−it}dF_±| ≪ x^{1/4}(1 + √(log(|t|+1)/log x)),
which after partial summation gives R ≪ √log(|t|+2) on σ > 1/4 + ε, exactly as in frontier §D.4's check with
dE ≡ 0. **CONDITIONAL:** BDR prove (5.5) for their monotone density p^{α−1}; the densities here carry the factor
2cos^±(γ₀ log p). The selection procedure only needs increments < 1, and the (5.5) proof as D1 summarised it is a
discrepancy bound in the selection randomness, insensitive to the shape of f; I have not re-read BDR to confirm that
the oscillating factor is harmless, so part (ii) is CONDITIONAL on that transfer and HEURISTIC without it.

*Consequences.* From Claim (i), almost surely and unconditionally: F_m is meromorphic on Re s > 1/4 with simple poles
at s = ½ ± iγ₀ (from the poles of ζ(s+½∓iγ₀)), zeros at ρ′ − ½ ± iγ₀ for zeros ρ′ of ζ (none in Re s > 1/4 under
QRH(3/4)), and no other divisor. Take γ₀ = γ₁ = 14.1347…: the poles sit at ρ₁, ρ̄₁, simple zeros of ζ, so
ζ_{P_m} = ζF_m is holomorphic on Re s > 1/4 (apart from s = 1) with ζ_{P_m}(ρ₁) = ζ′(ρ₁)·Res_{ρ₁}F_m ≠ 0. Mean square
(uses Claim (ii), hence C1, and (M2)): on σ > 1/4, |ζ_{P_m}(σ+it)| ≪
|ζ(σ+it)|·|ζ(σ+½−iγ₁+it)ζ(σ+½+iγ₁+it)|·e^{O(√log t)} ≪ |ζ(σ+it)| t^{1/4+ε} (convexity at real part > 3/4), and
∫_T^{2T}|ζ(σ+it)|² ≪ T^{2−2σ+ε} for σ < 1/2 (Titchmarsh §7.2, FROM MEMORY), so ∫_T^{2T}|ζ_{P_m}|²|s|^{−2} ≪
T^{1/2−2σ+ε}, summable over dyadic T iff σ > 1/4: **θ_ms ≤ 1/4 + ε**, CONDITIONAL on C1 and (M2).

*Pointwise exponent (bb's nit B-N2; the poles sit on Re s = 1/2, so the refutation needs θ_pw < 1/2).* Two routes.
(a) *Coefficient convolution.* a = 1 ∗ b with b the coefficients of F_m, supported on integers composed of altered
primes (density p^{−1/2}), so Σ_{d≤x}|b(d)| ≍ x^{1/2}(log x)^{O(1)} and N_{P_m}(x) = Σ_d b(d)⌊x/d⌋ = Ax + O(x^{1/2+ε})
with no cancellation used: **exactly the boundary**, as bb notes; the same boundary comes from Perron with pointwise
convexity bounds only (vertical integral ≪ x^{σ₀}T^{1−2σ₀+ε}, balance at T = x^{1/2}, error x^{1/2+ε} for every
σ₀ ∈ (1/4, 1/2)). (b) *Perron with mean values* (frontier §A.2's method, with the two shifted factors handled by
Hölder). Truncated Perron at c = 1 + 1/log x (a(n) ≪ n^ε since m_p ≤ 3), shifted to Re s = σ₀ ∈ (1/4, 1/2), residue
Ax at s = 1, no other singularity crossed (ζ_{P_m} is holomorphic on Re s > 1/4 apart from s = 1, a.s., by Claim (i);
the factor e^{O(√log t)} below is Claim (ii), i.e. C1). Vertical integral,
per dyadic block U ≤ |t| ≤ 2U, by Hölder with exponents (2,4,4):
  ∫_U^{2U}|ζ(σ₀+it)ζ(σ₀+½−iγ₁+it)ζ(σ₀+½+iγ₁+it)|e^{O(√log t)} dt
  ≤ (∫_U^{2U}|ζ(σ₀+it)|²)^{1/2}·(∫_U^{2U}|ζ(σ₀+½−iγ₁+it)|⁴)^{1/4}·(∫_U^{2U}|ζ(σ₀+½+iγ₁+it)|⁴)^{1/4}·U^{o(1)}
  ≪ U^{1−σ₀}·U^{1/4}·U^{1/4}·U^{ε} = U^{3/2−σ₀+ε},
using (M2) ∫_U^{2U}|ζ(σ+it)|² ≪ U^{2−2σ+ε} for 1/4 < σ < 1/2 (Titchmarsh §7.2, the T^{2−2σ} law, FROM MEMORY; the
same input as D1's (V2)) and (M4) ∫_U^{2U}|ζ(σ′+it)|⁴ ≪ U^{1+ε} for σ′ ≥ 3/4 (the fourth moment right of the
critical line, Titchmarsh §7.6, FROM MEMORY). Dividing by |s| ≍ U and summing dyadically, the vertical integral is
≪ x^{σ₀}T^{1/2−σ₀+ε}; the horizontal segments are ≪ (x^{σ₀}T^{μ(σ₀)+2μ(σ₀+½)} + x)T^{ε−1} by convexity, negligible
at the balance below (or choose T in a dyadic range where the integrand is small on average, as in §A.2); the
truncation error is x^{1+ε}/T. Balancing x^{σ₀}T^{1/2−σ₀} = x/T gives T = x^{(1−σ₀)/(3/2−σ₀)} and
  N_{P_m}(x) = Ax + O(x^{(1/2)/(3/2−σ₀)+ε}),  i.e.  **θ_pw ≤ 1/(3 − 2σ₀) + ε → 2/5 + ε as σ₀ → 1/4⁺.**
This is frontier §A.2's formula θ_pw ≤ 1/(3 − 2σ₁) with σ₁ = 1/4, and D.4's 1/(3 − α) at α = 1/2, as it should be
(PP is BDR-deletion's recipe at α = 1/2 with a sign and a twist). So **θ_pw ≤ 2/5 + ε < 1/2**, CONDITIONAL on (M2),
(M4) (classical, FROM MEMORY; together C2) and on Claim (ii) (C1). So, under C1 and C2, PP(γ₁) is a strict-ℙ integer
system with θ_ms ≤ 1/4 and θ_pw ≤ 2/5 whose relative divisor has poles at Re s = 1/2 > θ_pw. The poles sit at
Re s = 1/2 ≤ 2θ_ms (PROVED a.s., footnote below), with equality under C1 and (M2), on S2's line, so S2 is sharp and PP does **not** violate D-arith(θ)
(whose region is Re s > 2θ, and whose statement concerns zeros). It refutes only the Dedekind direction, and it
corrects position_twist §Q-C's "in every controlled construction, ζ_{P_m} vanishes at ζ's zeros": here it does not,
by design, at one pair. Cost check against N9.1(c)/Prop B3: altered-prime density p^{−1/2} gives Σ_{altered}p^{−2σ} = ∞
exactly for σ ≤ 1/4 = (Re ρ₁)/2. Consistent.

*Status.* Claim (i), i.e. the continuation of F_m to Re s > 1/4 and its simple poles at ρ₁, ρ̄₁, together with the
singularities of ζ_{P_m} at ¼ ± iγ₁/2 and θ_ms ≥ 1/4 (footnote): PROVED (sketch), almost surely and unconditionally,
by partial summation against the deterministic Broucke–Vindas bound (at k = 1 as well as k ≥ 2). The exponent upper
bounds are PROVED (sketch) under two NAMED conditions: **(C1)** the BDR (5.5)-type discrepancy x^{1/4+ε} for the
oscillating selection densities f_± (not re-derived from BDR; HEURISTIC without it), which gives only the growth
bound R ≪ √log(|t|+2) of Claim (ii); **(C2)** the two classical mean values (M2), (M4) quoted FROM MEMORY.
θ_ms ≤ 1/4 + ε needs C1 and (M2); θ_pw ≤ 2/5 + ε < 1/2 needs C1 and C2. The refutation of "no poles in Re s > θ"
needs C1 and C2 together (poles on Re s = 1/2 against θ_pw ≤ 2/5); the weaker reading with θ_ms needs C1 and (M2).
Not computed in B; T's sieve is COMPUTED consistency evidence only (a 10⁹ sieve of the position_twist kind; slope in
footnote (c)). It opens no track: it is one calibration object for KT-B1 item 6.

*Footnote (revision 3: observation supplied by bb from track T, wall8/T/pp_check.md §7. Revision 4:
rewritten per bb's correction to T-N1, [auditor's tree]/review_wall8/REVIEW_GATE.md; re-derived by B: (a) is the
argument of Claim (i), (c) was checked step by step, and the ζ-values in (b) were recomputed by B with mpmath at
20 digits, one-off, no script in `out/`.)* Track T observes that the k = 2 prime-power term ½Σ e_p p^{−2s} gives F_m a
factor ζ(2s + ½ ∓ iγ₁)^{1/2} with branch points at s₀ = ¼ ± iγ₁/2. PROVED (sketch), almost surely and
unconditionally:
(a) D(s) = Σ_p (e_p − f(p))p^{−s} (the k = 1 factor e^{D(s)}) and the k ≥ 2 fluctuation sums Σ_p (e_p − f(p))p^{−ks}
are holomorphic on Re s > 0, by partial summation against the deterministic Broucke–Vindas bound: the partial sums
Δ_+(x, 0) − Δ_−(x, 0) are bounded almost surely (by 2 plus the a.s. finite number of double hits of the −
selection; Claim (i)). No use of C1.
(b) ζ_{P_m} has (s − s₀)^{−1/2} singularities at s₀ = ¼ ± iγ₁/2, from ζ(2s + ½ ∓ iγ₁)^{1/2}: ζ(s₀) ≠ 0 (no zeros with
0 < |Im| < 14.13; ζ(¼ ± iγ₁/2) = 1.031 ± 0.453i), and the cofactors are nonzero: ζ(1 ± 2iγ₁) = 1.837 ∓ 0.651i (the
other k = 2 factor), ζ(¾ ∓ iγ₁/2) = 1.037 ∓ 0.348i and ζ(¾ ± 3iγ₁/2) = 0.284 ± 0.092i (the k = 1 factors; the last
nonzero by the verified zeros at that height, which lie on Re s = 1/2); the k ≥ 3 terms converge absolutely on
Re s > 1/6, and e^{D} is holomorphic and nonzero by (a).
(c) θ_ms ≥ 1/4, by the standard Landau/Mellin argument: with E(x) := N_{P_m}(x) − Ax, if ∫_X^{2X}|E|² ≪ X^{1+2θ+ε}
with θ < 1/4, then ∫_X^{2X}|E(x)|x^{−σ−1}dx ≪ X^{θ−σ+ε} by Cauchy–Schwarz, so the Mellin transform of E converges
absolutely on Re s > θ and ζ_{P_m}(s) = As/(s − 1) + s∫_1^∞ E(x)x^{−s−1}dx would be holomorphic there apart from
s = 1, contradicting (b).
CONDITIONAL: θ_ms = 1/4 exactly needs B's upper bound θ_ms ≤ 1/4 + ε, i.e. C1 (for the growth bound) and (M2). T's
sieve rms slope 0.22 (COMPUTED by T, consistency evidence only, not re-run by B) is consistent with equality plus a log
correction. Revision 3's HEURISTIC sentence, which placed the open point at the k = 1 factor e^{D(s)} ("C1 gives
holomorphy to the right but not regularity at the branch point"), is withdrawn: by (a), D is holomorphic on Re s > 0.

---

## 6. What is not established

- Foote–Murty and Stark 1974 were not read in the original; the statements are as reproduced in Bhakta, Wong, HKMS
  and CLZ, which agree with each other. The Murty–Murty book was not reached.
- Prop B4's "no other structure" (§3.4) is HEURISTIC; the group case is PROVED (Lemma B1, Prop B2).
- PP(γ₀): its continuation and its poles (and, for γ₀ = γ₁, the singularities of ζ_{P_m} at ¼ ± iγ₁/2 and
  θ_ms ≥ 1/4) are PROVED (sketch) almost surely and unconditionally. Its exponent upper bounds are CONDITIONAL:
  θ_ms ≤ 1/4 on C1 (the (5.5)-type discrepancy for oscillating densities, for the growth bound) and (M2); the
  pointwise exponent 2/5 that the refutation needs on C1 and C2 (Titchmarsh §7.2 mean square left of 1/2 and §7.6
  fourth moment right of 1/2, both FROM MEMORY). It is uncomputed by B. With convexity alone the pointwise exponent
  is exactly the boundary 1/2.
- Nothing here constrains any zero of ζ or of any L-function. conjecture1_proved = False.

## 7. Hand-offs (no edits made outside wall8/B)

- To D1 / the lead: position_twist §Q-C's sentence "In every controlled construction (TW, BDR-deletion), ζ_{P_m}
  vanishes at ζ's zeros and F_m is pole-free" has the counterexample PP(γ₁) (§5.3), conditional as stated; the
  pole budget in gap (a) is thereby shown to be realisable one pair at a time at cost θ = Re ρ/2, and not merely
  "not excludable".
- To T (optional): a COMPUTED slope check of PP(γ₁) at 10⁹ in the position_twist pipeline. DONE:
  wall8/T/pp_check.md (COMPUTED by T, consistency evidence only; rms slope 0.22, §5.3 footnote (c)).
- To the Riemann researcher: KT-B1 (§3.6) for numbering; Lemma B1 as the one-line reason it has teeth.

## 8. Files

- `wall8/B/divisor_positivity.md` (this memo).
- `wall8/B/out/energy_zetaK.py`, `out/energy_zetaK.txt` (COMPUTED, §4.3).
- `wall8/B/out/refs_read.txt` (list of the sources read, with md5s of the local copies).
- `wall8/B/out/divisor_positivity_pre_bbnote.md` (pre-edit copy of revision 0, md5 769c8398db551480aba4bea557e9da4a).
- `wall8/B/out/divisor_positivity_pre_bbnits.md` (pre-edit copy of revision 1, md5 5e8e787a3e5a875be24e96d82869d952).
- `wall8/B/out/divisor_positivity_pre_tfootnote.md` (pre-edit copy of revision 2, md5 d0b43b86a15d23086b203628616195ff).
- `wall8/B/out/divisor_positivity_pre_rev4.md` (pre-edit copy of revision 3, md5 eb610a561074a8612dbfed2cae268e4f).
- `wall8/B/out/divisor_positivity_pre_rev5.md` (pre-edit copy of revision 4, md5 aeb802334b20bc8eb2e4b78a0e8e40d2).
