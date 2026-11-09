# Gate 9, characteristic-one family: adding a non-toric H¹ to the scaling site (g9-charone, 2026-10-13)

AI work, not reviewed. conjecture1_proved = False. Nothing here is progress on RH. Scope: e9's object (C_p × C_p, the
cone point, Δ_B excess) is not touched; it is cited for consistency (§3, §8). Labels: PROVED (argument given or
standard), COMPUTED (`charone/charone_checks.py`, output `charone/charone_checks_out.txt`), CITED-READ (read here),
FROM MEMORY (unverified), CONJECTURED, SPECULATIVE.

| candidate | P1 SCALE | P2 NEF | P3 non-toric H¹ | G1 | G2 | G3 | G4 | G5 | graphs Cartier? (§8) | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 real FF curve X̃∞ = M∞_p/R*₊ ≅ S¹ | N | N (H² = 0) | N (rank 1, U(1)) | n.a. | n.a. | n.a. | n.a. | N | yes, rotations only (mult 1) | FAILS 1, 2, 3 |
| A2 absolute twistor line C∞ ≅ P¹, odd Frobenius | N (discrete n only) | Y (O(1)) | N (H¹ = 0) | n.a. | n.a. | N | N | n.a. | yes, no loops; discrete Fr_n | FAILS 1, 3 |
| A3 Tate curve E_p = C_p × X̃∞, CC's W∞ action | N (translations) | Y | Y (weight 1, End = Z) | Y | N | N | n.a. | N | yes for translations, [n] (mult 1, n²) | FAILS 1 |
| A4 Tate family E_s over the scaling line, Frob_λ stretch | real degree only | N (Rosati witness) | N (eigenvalues 1, e^t) | Y | N | N | N | N | stretch graph not (1,1); closes only twisted or non-compact (cusp ends) | FAILS 2, 3 |
| B1 tropical abelian varieties (Sumi), Frob_λ twist | real degree only | Y (Lorentzian) | N (tropical H¹ = toric) | Y | N | N | N | N | yes, log-translation holonomy (mult 1); Frob_λ only twisted | FAILS 3 |
| B2 Π_p C_p (prime-bouquet Jacobian) + Kronecker line | real degree only | Y | N | N (line not a cycle) | N | N | N | N | no: Kronecker ray never closes (p^a ≠ q^b) | FAILS 3, G1 |
| C Deligne-torus scaling on H¹(∐_p E_p) (own design) | formal Y | Y (Hodge-Riemann) | formal Y | N (Lemma C) | N | N | N | N | (1,1) but non-integral: real/twisted only | MEETS ALL THREE ONLY FORMALLY; FAILS G1-G5 |

**Main finding (PROVED, elementary, from CC 2606.06604 Thm 5 and §5).** The X̃∞-fibration E_p = C_p × X̃∞ separates the
three requirements geometrically. Characteristic one is the log|·| shadow: CC's tropicalisation τ(f) = −v_s(f) keeps C_p
and forgets the phase circle X̃∞. The phase circle is exactly where (i) weight 1 comes from (the complex structure
pairs du = dλ/λ with dθ) and (ii) the Bohr-torus coordinates live: LY-1's twist z_p ↦ e^{iθ_p}z_p is rotation of the
X̃∞ factor of E_p. So a pure char-one construction gets P1 and P2 but fails P3 and G5 **for the same reason**. Putting
X̃∞ back gives weight 1, but then every continuous scaling induced by maps is a translation (multiplier 1) or a
Teichmüller stretch (toric), and the one Rosati-positive option is not induced by any map (Lemma C).

**The G5 tension, stated up front.** In this family there is no Hecke data at all: Hom(E_p, E_q) = 0 for p ≠ q
(CONJECTURED, standard transcendence; §2). Only the moduli τ_p = i log p/2π fix positions. The signs that exist (B1, C) come from
Alexandrov or Hodge-Riemann, both translation invariant. None resolves the tension.

## 1. Sources

CITED-READ in full: CC 2606.06604, CC 2609.00299, Sumi 1809.10987 v4, all required reading, and e9's step 0 and step 1
memos. FROM MEMORY: SGA7 IX, IKMZ, Berkovich/Gubler skeleta, Gelfond-Schneider.

## 2. Candidate (a): the real Fargues-Fontaine curve, the twistor line, and their gluing to the scaling site

**What the papers carry (CITED-READ).** In 2606.06604, W∞ = C^× acts on M∞_p ≅ C^× by multiplication on the
Lie-algebra parameter (Prop 4.1). E_p = M∞_p/p^Z has τ = i log p/2π, X̃∞ = M∞_p/R*₊ ≅ S¹, and E_p = C_p × X̃∞ with
ω = dλ/λ + i dθ (Thm 5). 2609.00299 gives C∞(C) = P¹ with σ(z) = −1/z̄ and the odd Frobenius z ↦ zⁿ or −1/zⁿ
(Prop 7.5). Neither paper has cohomology, polarisation, intersection theory or positivity.

**A1 (X̃∞).** It is a circle. H¹ = R and H² = 0, so there is no polarisation. Its symmetry is the rotation W∞/W∞^σ,
which is homotopic to the identity. It fails 1, 2 and 3 (PROVED, trivial).

**A2 (C∞).** H¹(P¹) = 0, so P3 fails. Fr_n* O(1) = O(n), so the nef cone is preserved geometrically. But the multiplier
n is discrete (N_odd); the connected C^× acts trivially (homotopy, SCALE-1 C4). PROVED.

**A3 (E_p with CC's action).** Multiplication by w ∈ W∞ on z commutes with z ↦ pz. It therefore descends to a
**translation** of E_p, and translations act trivially on H*.
- Even so, H¹(E_p) is genuinely non-toric: it is a weight-1 Hodge structure.
- End(E_p) = Z (PROVED). CM would need log p = 2πr√m with r, m ∈ Q. Then p = e^{πa} with a = 2r√m real and irrational,
  which is transcendental by Gelfond-Schneider (e^{πa} = (−1)^{−ia}).
- Isogenies (PROVED): E_p ~ E_q iff log q/log p ∈ Q (false) or (log p log q)/4π² ∈ Q (CONJECTURED never; no rational
  within 10⁻³⁰ for four pairs, C5). E_{p^k} ~ E_p, so only p-towers exist, like gate 8's p-lines.

**A4 (gluing over the scaling line, my construction).**
- *Construction.* 𝓔 = {E_s = C^×/e^{sZ}}_{s>0}; φ_t : E_s → E_{e^t s}, (u, θ) ↦ (e^t u, θ), u = log|z|: CC's Frob_λ on
  C_p times the identity on X̃∞, the Teichmüller stretch along the cuspidal geodesic iR₊.
- *P1.* φ_t*(du) = e^t du and φ_t*(dθ) = dθ, so the Kähler class satisfies φ_t*κ = e^t κ (PROVED). The multiplier is
  a **real-degree** multiplier only: φ_t is a diffeomorphism, so it acts on H¹(·, Z) by an isomorphism of lattices with
  multiplier 1, as for CC's Ψ(λ).
- *P3 fails.* The eigenvalues on H¹ are {1, e^t}, of weights 0 and 2: mixed Tate, the ℓ-adic shape of the Tate curve
  (FROM MEMORY, SGA7).
  - COMPUTED (C1): N_k = 1 − (1 + q^k) + q^k = 0.
  - COMPUTED (C2): the normalised Frobenius-graph Toeplitz Gram c_m = q^{m/2} + q^{−m/2} has signature (1, 1, N−2) for
    every N. Eigenvalues on the circle (2 cos mθ) give a PSD Gram.
- *P2 fails* in the Route-J sense. The symplectic (Rosati) adjoint of F = diag(q, 1) is qF⁻¹, and ξ = F − (1+q)/2 gives
  Tr(ξ·ros ξ) = −1/2, −2, −8 at q = 2, 3, 5 (COMPUTED, C1). The H² cone is preserved only trivially.
- *Guards.* G1 passes (Kähler/Hodge forms). G2 fails ({1, q} forced by toric reduction, §6). G3, G4 fail (primes are
  only labels). G5 fails (twists are translations, §5).

## 3. Candidate (b): tropical abelian varieties over the scaling site

**B1 construction.** X = R^n/Λ is a tropical torus. Its NS is Im c₁ = {Q ∈ Λ*⊗(Zⁿ)* symmetric} (Sumi Prop 24), and
Sumi Thm 47 gives (1/n!)Dⁿ = det c₁(O(D)). Fibre over the scaling site by the Frob_λ twist X_Λ → X_{λΛ}, which scales
the periods (valuations).

**P1.** The twist fixes (Zⁿ)* and Λ as abstract groups, so c₁ is the same integer matrix and **every intersection
number is unchanged** (PROVED, elementary). Only Q_R ↦ Q_R/λ and the volumes scale, so this is real degree again.
Tropical H¹ = H^{1,0}_trop ⊕ H^{0,1}_trop = (Zⁿ)*_R ⊕ Λ*_R has multipliers {1, λ}: the characters and the periods.
This is exactly A4's {dθ, du}. Tropical H^{1,0} plays the role of the phase direction, H^{0,1} that of C_p.

**P2 holds.** The pairing D·D′·H^{n−2} is a mixed discriminant. By Alexandrov it is Lorentzian for every choice of
coefficients.
- COMPUTED (C3): signature (1, 2) for Sumi's 2 det on Sym², and (1, 5), (1, 9) on Sym³, Sym⁴ with the arithmetic
  non-diagonal polarisation H_pq = round(100 log p log q) + diagonal shift; also 20/20 random integer H for each n.
- Sumi Cor 48 then gives h⁰(D) + h⁰(−D) ≥ ½D².
- Consistent with e9's CONJECTURED "q topological" for Lemma S (not evidence about it: radiant holonomy is e9's).

**P3 fails (PROVED for tori; general form FROM MEMORY).**
- A tropical torus is the skeleton of a totally degenerate abelian variety. Its tropical (p, q) groups are the graded
  pieces Gr^W_{2p} of the limit mixed Hodge structure (IKMZ), so only **even** weights appear.
- For a semi-abelian reduction 0 → T → G → B → 0, the skeleton sees only T (Berkovich/Gubler). The abelian part B, the
  only carrier of weight 1, is invisible.
- A non-diagonal polarisation does not help: it changes c₁, not weights.
- Higher-genus tropical curves over the scaling site (edge lengths × λ): H¹ = graph cohomology, weight 0; the
  edge-length polarisation scales by λ (real degree). Still toric.

**B2 (the prime bouquet, my test of (b)).** Take the bouquet of circles of lengths log p. Its tropical Jacobian is
Π_p C_p with the diagonal polarisation diag(log p). The scaling line maps diagonally, λ ↦ (λ mod p^Z)_p (the Kronecker
flow).
- Its direction (log p)_p is Q-linearly independent (unique factorisation). So the line is **not a tropical 1-cycle**
  (PROVED), the analogue of CC's irrational Ψ(λ), which is not Cartier.
- Any pairing of the line with divisors must therefore be prescribed: G1 fails.

## 4. Candidate (c), own design: the Deligne-torus scaling on the X̃∞-fibration

**Construction.** Take V = ⊕_p H¹(E_p, R) with its Hodge decompositions. Let λ ∈ R*₊ ⊂ W∞ = C^× act through Deligne's
torus S: by λ^{1/2} on each H^{1,0} and H^{0,1} (inverse of Deligne's normalisation), and by the phase e^{iθ} as w ∈ S¹ on H^{1,0} (conjugate on H^{0,1}).
- P1: the multiplier on the polarisation is λ (similitude).
- P2: Hodge-Riemann is preserved, so Rosati positivity holds. ros(w) = w̄, the Weil operator.
- P3: weight 1, non-toric.
- This is formally Route J with |α| = λ^{1/2}.

**Lemma C (PROVED, elementary; C6 symbolic).** Let g_t = exp(tA) act on H¹ of a torus with polarisation Q and Hodge
metric H, with det g_t = e^t.
- g_t is Rosati-positive (e^{−t/2}g_t ∈ O(H)) iff A = ½I + ωJ. That is the Deligne-torus type.
- If g_t is induced by maps E_{s(0)} → E_{s(t)}:
  - holomorphic maps force g_t to be C-linear. A continuous family then forces E_{s(t)} ≅ E_{s(0)}, and since
    End = Z the family is constant;
  - smooth maps act on H¹(·, Z) by a continuous family in GL₂(Z), hence the identity.
- So the only map-induced continuous scalings are translations (A3, multiplier 1) or real-degree stretches (A4,
  A = diag(1, 0), not Rosati-positive).
- **The Rosati-positive scaling is never geometric.** G1 FAILS: the weight-1 multiplier is the Hodge decomposition
  read as a group action, i.e. RH-shape by definition.

**Guards.** Spectrum ½ ± iω with ω free, so positions are not data (G2). DH has the same E_p's and the same
archimedean data up to an odd character mod 5 (G3, G4). Twists are translations (G5).

## 5. G5 for the whole family, and the one position-sensitive object

**The twist is the X̃∞ rotation (PROVED).** Under z_p = p^{−s}, |z_p| = p^{−σ} is the C_p coordinate and
arg z_p = −t log p the X̃∞ coordinate. So Π_p X̃∞ is LY-1's Bohr torus, and z_p ↦ e^{iθ_p}z_p is translation by
(0, θ_p) on Π_p E_p. Char-one data, cohomology, intersection numbers and Hodge-Riemann forms are all invariant, so
every candidate fails G5.

**Position lives only in theta divisors, and there it is |ζ|²-type (COMPUTED C4; PROVED via Jacobi).**
- θ_p(z) = Π_{n≥1}(1 − p^{−n})(1 − p^{1−n}z)(1 − p^{−n}/z) satisfies θ_p(q/z) = θ_p(z) with q = 1/p. Along
  z = p^{−s}, that is s ↔ 1 − s. The check agrees to 10⁻⁴⁰ for p = 2, 3, 7 and for the product over p ≤ 13.
- The fixed circle of z ↦ q/z̄ is |z| = p^{−1/2}. So **Re s = ½ is the X̃∞-fibre over the 2-torsion point of C_p**,
  and Re s = 0, 1 is the fibre over the origin. The functional equation is [−1] on C_p.
- θ_p(p^{−s}) contains the Euler factor (1 − p^{−s}). On Re s = ½ it equals Π(1 − p^{−n})·Π_{n≥1}|1 − p^{1−n−s}|² ≥ 0:
  a Hermitian square, real and positive (2.7238 at p = 2, t = 14.13).
- Formally Π_p θ_p(p^{−s}) = C·Π_{n≥0}[ζ(s+n)ζ(1−s+n)]^{−1}, divergent everywhere (n = 0 needs Re s > 1 and < 0);
  regularised it is |ζ|^{−2} on the line, gate 4's "|ζ|^{2k}, never ζ′/ζ".
- SPECULATIVE: gate 5's d-ladder σ = (1+d)/2 is the point (1+d)/2·log p of C_p (d = 1 origin, d = 0 half-period).

## 6. Function-field versions

- **A3/A4.** The Tate curve E = G_m/q_E^Z over F_q((t)): V_ℓ(E) is an extension of Q_ℓ by Q_ℓ(1), with Frobenius
  eigenvalues {1, q} (FROM MEMORY, SGA7 IX).
  - It is toric; its Frobenius-graph pairing is C2's indefinite cosh-Toeplitz.
  - In an elliptic surface, the char-one shadow sees only multiplicative fibres, not the generic fibre Weil uses.
  - **Does not reproduce Weil.**
- **B1/B2.** Mumford degenerations over F_q((t)). The skeleton and the form depend only on the torus periods and c₁.
  Two degenerations with the same torus part and different abelian parts B (different eigenvalue positions) have the
  same skeleton and the same form. G2 fails (PROVED given Berkovich/Gubler). **Does not reproduce Weil.**
- **C.** "Weight 1 on H¹" is Weil's theorem over F_q but the definition of a Hodge structure here: C imports the
  conclusion, not the proof (G1).

## 7. Verdicts, best candidate, what it lacks

Verdicts are as in the table. Over F_q, Frobenius is a morphism of degree q with weight 1, because it is purely
inseparable. Char 0 gives weight 1 only with discrete degrees; char 1 gives continuous degrees without weight 1.
This is CONJECTURED as a general principle and PROVED for these seven candidates.

**Best candidate: the X̃∞-fibration E_p = C_p × X̃∞ (A3, with A4/C as its two scalings).** It is the only object here
with a canonical, geometric, non-toric H¹. It also carries the Bohr phases and the critical line (§5) inside its
geometry. Exactly what it lacks:
1. a continuous family of **maps** acting on H¹ with modulus e^{t/2} and arithmetic phases. Lemma C shows that
   Rosati-positive forces the Deligne type, which is not induced by maps. Induced maps give multiplier 1 or the toric
   {1, e^t};
2. any **cross-prime correspondence**: Hom(E_p, E_q) = 0 (conditional on Schanuel-type transcendence), so Weil's prime
   coupling would have to be prescribed (G1);
3. a **non-translation-invariant positivity**. Its only position-sensitive datum, θ_p along the Kronecker curve, is a
   Hermitian square |1 − p^{−s}|²·(positive) whose product over p diverges, i.e. a |ζ|^{−2} object with no sign
   information about zeros.

## 8. Cartier/monodromy filter (added after e9's Lemma S step 1, read only)

**General form (PROVED, elementary; C7).** A crease with constant jump covector J, closed by a loop with linear
holonomy g, is Cartier only if g^T J = J. Radiant g = pI (e9's X_p) forces J = 0. Translation holonomy g = I allows
every J. So on a compact object, **Cartier graph classes ⇔ the loop holonomy has multiplier 1 on the conormal**, which
is incompatible with property 1 whenever the scaling sits in the holonomy. The objects above:
- **A1, A2, A3, B1** (translation structures: E_p in log z, Sumi's R^n/Λ). Graphs of translations and integral
  endomorphisms are Cartier, with multiplier 1 or discrete. An integral similitude M^T Q M = qQ with Q > 0 has
  |α| = √q automatically: Carlitz-type, contentless. Ψ(μ) becomes the diagonal's translate u₂ = u₁ + log μ,
  multiplier 1. A2 has no loops and escapes by discreteness.
- **B1 over the scaling site.** Frob_λ maps X_Λ → X_{λΛ}, never into X × X. Closing the family over C_p means
  identifying X_{pΛ} with X_Λ, i.e. holonomy diag(p, 1) on (periods, characters). C7: g^T J = J then kills the period
  component, and the graph normal (μ, −1) survives only for μ = 0. So it is **twisted** (e9's option b): Q_R ↦ Q_R/p
  around the loop.
- **A4.** The Hodge analogue of Cartier is "integral and (1,1)". The stretch diag(μ, 1) has [A, J] ≠ 0 for μ ≠ 1
  (C7), so its graph is not a divisor. 𝓔 is **non-compact along the flow** (option a): both ends are the cusp, where
  E_s degenerates to G_m (s → ∞) or to X̃∞ alone (s → 0). Closing 𝓔 over C_p by φ_{log p} p-twists the Kähler class
  (option b): J = pJ kills any single-valued polarisation. SPECULATIVE: this is e9's cone-point end seen in the modular curve, and it is
  gate 4's Eisenstein/pole slot (d = 1).
- **C.** The Deligne generator commutes with J, so its graph classes are (1,1). They are integral only when
  e^{t/2}e^{iωt} ∈ End(E_p) = Z, i.e. never for continuous t. They are real-degree, i.e. twisted, classes.
- **B2.** The Kronecker ray in C_p × C_q never closes (p^a ≠ q^b; checked to 40), so it is not a cycle and the filter
  is not even reached.

**Consequence.** Every candidate here obeys e9's dichotomy. A geometric e^t multiplier on graph classes appears only
in A4 (non-compact, cusp ends) and B1 (twisted). In both the H¹ is toric. The candidates with non-toric H¹ (A3, C)
have Cartier/integral graphs only with multiplier 1 or discrete. This sharpens "what the best candidate lacks", item 1:
it lacks a Frobenius-twisted or cusp-compactified divisor theory on E_p × E_p in which the twist acts on weight 1,
not on the toric pieces.

## Files

`gate9/charone/`: `charone_checks.py` (C1-C7, exact/40-digit, BLAS pinned, ~1 min), `charone_checks_out.txt`,
`sumi.pdf`/`sumi.txt`, compressed CC texts. No Lean, no repository edits; [local path] auditor's tree and the internal tree read only.
