# ORTH-2 track qab: non-Galois-invariant archimedean weights on ℚ^ab (gate G-Q; memo v1, 2026-11-05)

Binding: orth2/RULES.md; orth2/PLAN.md v1 (KT-ORTH2 DRAFT §3 = KT-ORTH1 v2 items 0–8 + 4′/6′/6″); qab/PREREG_LEAD.md (class Q, gate
G-Q) and PREREG_LEAD_AMEND.md (after bb REVIEW_ORTH2_KT 4d58a781: the meaning of "controls R"; item 6′(b); send the PREREG md5);
CORE.md v18.4 (066f9c35) incl. (Derived sign lost); KT_INDEX.md v.16. Record read: orth1/defect/MEMO.md bcd30933, its PREREG d7f8b8c2,
orth1/REVIEW_ORTH1_DEFECT.md 70e4b514, orth1/PLAN.md 3952943d §3.
Pre-registration: PREREG.md **e8881b36** (19:15:01) before any proof reported here and before every run; PREREG_AMEND.md **0f7b9b35**
(19:21:03; A1 a conjugation fix in the Euler factor of P1(c), A2 the exact Haar kernel of the design, A3 an exactness check), also
before the first run. Script scripts/qab_run.py **506aeabb** → out/qab_run.txt **ca3c4444** (flint 0.9.0, 1 process, 0.7 s).
conjecture1_proved = False. Nothing here is progress on RH.

## 0. Summary

1. **No live object.** For every adelic structure in the class Q0 (PREREG §0, H1–H3), every case-(iii) Gram on the 𝔾_m-torsion family
   is, entry by entry, an integral of log|τu| against the archimedean weight measure μ_∞, where u is a cyclotomic unit (non-prime-power
   ratios) or a cyclotomic number 1 − ζ_{p^k} (prime-power ratios). By Kummer–Dirichlet this is a linear combination of special values
   L(1, χ), with the POSITED Fourier coefficients μ̂(χ). On prime-power ratios a re-weighted prime side (Theorem S) is added. Neither a
   zero term nor the archimedean continuum c(ν) appears (Theorem Q). This is the G-Q second branch: the first and third alternatives
   are PROVED, and the sign is KT1.
2. **Exact obstruction.** On the infinitely many pairs where Φ_d(ζ_e) is a root of unity (all (d, 1) and (d, 2) with non-prime-power
   ratio, and (2, 3), (1, 6), …), the Gram is 0 for EVERY S in the class, while R = c(ν) ≠ 0 there (Theorem Z). On the label pair {2, 3}
   the class carries no information: Q ≡ 0 there, Q ≥ 0 is never PROVED, so the in-force success clause (R ≥ c·Q with Q ≥ 0 PROVED)
   is never met (bb Q-1: the earlier "no control either way" depended on setting R's diagonal to zero; withdrawn).
3. **CERTIFIED (Arb) on the registered window** (ordered pairs 1 ≤ d ≠ e ≤ 60, non-prime-power rows, every μ_∞ via the per-level
   relaxation): ‖R − Q_S‖/‖R‖ ≥ **0.81224** (≥ **0.67057** with the pole plane freed per level; ≥ 0.92014 with the φ(d) normalisation).
   The exact zero rows alone give ≥ 0.41381. The named K1 instance μ_∞ = δ_id has gap **0.94102**.
4. **Scoring.** KT-ORTH2 verdict: **NO**. Items 2, 3, 4, 4′ and 7 FAIL, and calibration (i)/(iv) fail. Early stop (a) is claimed for
   class Q0, via Theorem Q + Theorem Z, with the mirror (Prop F / Theorem S) on Galois-closed classes and KT1 for μ̂; it is pending bb.
   (Derived sign lost): the class avoids neither (i) nor (ii). The part with primes is cancelled by the mirror. The part that survives
   the completion is archimedean only (unit logarithms) and carries no prime, which is the Bost–Charles pattern of (ii).

## 1. Sources at source (CITED-READ, this session; scratch directory/src, pdftotext)

- **Chen–Moriwaki 1903.10798.**
  - §3.1 (p. 176): an adelic structure is a measure space (Ω, 𝒜, ν) with φ: Ω → M_K, and ln|a|_ω integrable. ν is a (positive)
    measure; injectivity and surjectivity of φ are not required.
  - §3.2.9 (restriction to a measurable subset): "not necessarily proper, even if S is proper".
  - §3.3 (3.2)–(3.3) and §3.3.1 I_{K′/K}: the canonical extension's fibre measure is P_{K′,ω}({x}) = [K′_x : K_ω]/[K′ : K]. For a Galois
    K′/K all local degrees over ω are equal, so the measure is uniform on the fibre, i.e. Galois-invariant.
  - Thm 3.3.7(5) (3.9): [K′:K] ∫ ln|b|_x dν_{K′} = ∫ ln|N_{K′/K}(b)|_ω dν_K.
- **Sédillot 2503.20156v2.**
  - Def 2.1.1 (p. 29–30): a topological adelic curve is (K, φ: Ω → M_K, ν), with ν a Borel measure and log|f|_· ν-integrable.
  - Theorem A (Introduction) = Prop 4.3.1, 4.4.1, Rem 4.4.2: for K′/K Galois (perfect residue fields) Ω′/Aut ≅ Ω, and, if ν is Radon, "S′ is
    the only topological adelic curve with base field K′ extending S with Galois-invariant measure".
  - §4.4 Prop 4.4.1 (p. 49–50): Aut(L/K) acts on M_L and Ω_L by |a|_{τ(x)} = |τ(a)|_x, transitively on fibres.
- **Reading.** In both frameworks the CANONICAL extension to ℚ^ab or ℚ̄ is the Galois-invariant one, unique by Sédillot Thm A(2). A
  non-invariant archimedean measure is an additional choice: an extension of ℚ's structure that is not the canonical one, or a CM
  3.2.9 restriction of it. This is the content of P3: no geometry in either source fixes a non-Haar μ_∞.

## 2. Class Q0 (the hypotheses, verbatim from PREREG e8881b36 §0)

- **H1.** K = ℚ^ab, ℚ(ζ_N) or ℚ̄. For ℚ̄, every object of H3 lies in ℚ^ab and the archimedean measure pushes forward, so WLOG K = ℚ^ab.
- **H2.** S is any adelic structure (Chen–Moriwaki, or topological in Sédillot's sense) that is K1-fixed.
  - The non-archimedean part is ARBITRARY, Galois-invariant or not.
  - The archimedean part integrates (Ostrowski: |σ·|^t) to one finite signed measure μ_∞ on G = Gal(ℚ^ab/ℚ)/⟨c⟩ ≅ Ẑ^×/±1. Signed
    is a relaxation of CM's positive ν.
  - μ_e denotes the pushforward of μ_∞ to (ℤ/e)^×/±1. Galois-invariant ⇔ μ_∞ ∝ Haar.
- **H3.** The family is the 𝔾_m-torsion: points ζ_e^b and Galois-closed classes C_d. B is any finite product of (x^i y^j − 1)^{m_{ij}}
  and their Galois-orbit products. This covers x − y, Φ_d(y), Res(Φ_d, Φ_e), norms, and every canonical B built from the group law of
  𝔾_m. There are three Grams:
  - point–point P_S(x, y) = d_S(x − y);
  - point–divisor Q_S(d, e) = d_S(Φ_d(ζ_e)) (the lead's Φ_d(σζ_e), σ absorbed into μ_∞);
  - divisor–divisor d_S(Res(Φ_d, Φ_e)), which is ORTH-1's D_w.

## 3. Theorems

**Theorem Q (content; PROVED, with the Fourier form CERTIFIED as complex balls at 10 instances, bb Q-2 fix).** Let S be in class Q0, and let x, y be torsion points
with B as in H3.

(a) **Divisor–divisor.** Res(Φ_d, Φ_e) ∈ ℤ, so |τ Res| = |Res| for every τ. The non-invariant part of μ_∞ contributes (μ_∞ − m·Haar)(G)
    · log|Res|, i.e. only the total mass. The Gram is ORTH-1's D_w with w_∞ = μ_∞(G), verbatim. It is closed by Theorem S
    (CITED-RECORD orth1/defect/MEMO.md :59–79: prime-power support; CERTIFIED gap ≥ 0.9962, pole-freed ≥ 0.8431).

(b) **Points.**
    - log|τB(x, y)| = Σ m_{ij} log|1 − τ(x^i y^j)|, a ℤ-combination of log|τ(1 − ξ)| with ξ a root of unity. (Proof: x^i y^j − 1 =
      −(1 − x^i y^j), and B is a product of such factors.)
    - In particular Φ_d(ζ_e) = Π_{b ∈ (ℤ/d)^×} (ζ_e − ζ_d^b) = Π_b ζ_e(1 − ζ_d^b ζ_e^{−1}).
    - Non-archimedean part when e/d is not a prime power: N_{ℚ(ζ_e)/ℚ}Φ_d(ζ_e) = ±Res(Φ_d, Φ_e) = ±1, so Φ_d(ζ_e) is a UNIT.
      - |Res| = 1 holds EXACTLY on all 3274 non-pp window rows, and |Res| = p^{φ(min)} on all 266 pp rows (out (a); Apostol 1970 in
        general, FROM MEMORY, not load-bearing).
      - Hence its non-archimedean contribution is 0 for every non-archimedean measure. It is a product of cyclotomic numbers and a
        unit, hence a cyclotomic unit (Washington's group C_n; FROM MEMORY for the name only).
    - So on non-pp rows Q_S(d, e) = ∫_G log|τ u_{d,e}| dμ_∞(τ), u_{d,e} a cyclotomic unit: a linear functional of μ_∞ on the
      logarithmic embedding of the cyclotomic units (G-Q branch 2, first alternative).
    - On pp rows Q_S = (Theorem S's prime part, sign(w_p − w_∞)) + the same kind of archimedean term with u = a cyclotomic number of
      norm p^{φ(min)}: a re-weighted prime side (third alternative) plus special values.

(c) **Fourier form (Kummer–Dirichlet).**
    - The formula: F_μ(ζ_n) := ∫ log|1 − τζ_n| dμ = Σ_{χ even mod n} μ̂(χ) ℓ_n(χ̄), with ℓ_n(1) = Λ(n)/φ(n) and, for χ ≠ 1 induced from
      primitive χ_0 mod f,
      ℓ_n(χ) = −φ(n)^{−1} τ(χ_0) L(1, χ̄_0) Π_{p|n, p∤f}(1 − χ_0(p))   (a complex number; NO "Re").
    - Correction (bb Q-2, REVIEW_ORTH2_QAB 5eac9657). v1 of this memo and PREREG_AMEND A1 wrote "Re[…]", which is WRONG for complex
      χ. The registered out (f) compared real parts only and printed nonzero imaginary parts (0.0637, 0.149, −0.123) while declaring
      "overlap". So that check certified the 5 real-character instances and only the real parts of the 3 complex ones. Withdrawn as
      stated.
    - PROVED for n = f and χ even: log|1 − z| = −½ Σ_{k≥1}(z^k + z̄^k)/k on |z| = 1, z ≠ 1 (Abel). For primitive χ and every k,
      Σ_a χ(a) ζ_f^{±ak} = χ̄(k) τ(χ) (using χ(−1) = 1). So Σ_a χ(a) log|1 − ζ_f^a| = −τ(χ) L(1, χ̄), with no real part taken.
    - The imprimitive Euler factor (1 − χ_0(p)) is CERTIFIED as COMPLEX Arb balls (real and imaginary parts both overlap) at (f, n) =
      (5,5), (5,10), (5,25), (5,50), (12,12), (7,7), (7,21), (9,9), (7,14), (13,26). These cover real, order-3 and order-6 characters,
      four of them imprimitive and complex. The alternative factor (1 − χ̄_0(p)) is EXCLUDED (the difference ball excludes 0) at the
      three imprimitive complex instances (scripts/qab_fourier_fix.py 2aeedccd → out/qab_fourier_fix.txt a7e02ccc; post-review, not
      registered). The general imprimitive proof is the classical one (FROM MEMORY). It is not load-bearing: (b) already gives the G-Q
      alternative.
    - Content: special values L(1, χ) (item 3: special values, not Weil's form), with coefficients μ̂(χ) that the structure does not
      fix.

(d) **Point–point** (Prop P6, PROVED; CERTIFIED input).
    - P_S(x, y) = F_μ(y/x) is translation-invariant on the torsion group μ_∞, whereas R is a function of the ratio in ℚ_{>0}^×.
    - Suppose a labelling λ: μ_∞ → ℚ_{>0} gave R(λ(y)/λ(x)) = F(y/x) with R injective on the ratios that occur. Then λ/λ(1) is a
      homomorphism from a torsion group to a torsion-free group, hence trivial, and F is constant: a contradiction.
    - c is strictly increasing on all 1101 window ratios (consecutive Arb balls separated; out (e)), so injectivity holds on the window.

**Theorem Z (exact zeros; PROVED + exact computation + CERTIFIED).**

- **Statement.** If Φ_d(ζ_e) is a root of unity, then Q_S(d, e) = 0 for EVERY S in class Q0: log|τ(root of unity)| = 0 at every
  archimedean place, and |·|_v = 1 at every non-archimedean one.
- **This happens:**
  - for e = 1 and every non-pp d (Φ_d(1) = 1);
  - for e = 2 and every non-pp ratio (Φ_d(−1) = 1);
  - at levels e ∈ {1, 2, 3, 4, 6} on EVERY non-pp row;
  - in total at 409 of the 3274 window rows, by an exact test of Φ_d^m ≡ 1 mod Φ_e in ℚ[x] (out (a)). The rows include (1,6), (6,1),
    (2,3), (3,2), (3,4), (4,3), and (7,8), (13,7), … at higher levels.
- **The contrast.** R(d, e) = c(ν) ≠ 0 at every rational ν ≠ 1: ν³ − ν² − ν − 1 has no rational root (CITED-RECORD; bb re-derived).
  Therefore:
  - Q_S ≠ R globally for every S, with |Q_S − R|(d, 1) = c(d) ~ √d unbounded along d non-pp.
  - The Z rows alone floor the window gap at 184.348 = 0.41381·‖R‖_nonpp (CERTIFIED).
  - Even with the pole plane freed, c(ν) − Aν^{−1/2} − Cν^{1/2} is a nonzero function of √ν with finitely many zeros, so it is
    nonzero on all but finitely many of the (d, 1).
- **The success clause is never met** (in force: "controls R" = R ≥ c·Q or R − Q ≥ 0, with Q ≥ 0 PROVED). Corrected per bb Q-1.
  - No class-Q Gram has Q ≥ 0 PROVED. Its diagonal is undefined: Res(Φ_d, Φ_d) = 0, and log 0 has no value. Any diagonal would be
    posited (KT1). Off the diagonal, δ_id has entries of both signs (CERTIFIED, §3 Theorem K).
  - On the Z rows Q_S ≡ 0 for every S, so the class carries NO information there. Success on a block of Z rows, e.g. labels {2, 3} or
    {1, 6}, would require proving R ≥ 0 on that block, which the class does not supply.
  - Withdrawn (v1 wording): "Q ≤ C·R fails, R ≤ C·Q fails, Q − R has no sign; refuted for the whole class". That argument set R's
    diagonal to zero. With R's true diagonal (Weil's form on the comb elements) the {2, 3} block may be PSD, and then 0 = Q ≤ C·R
    holds.

**Theorem K (sign; CITED-READ + PROVED).**
- Every class-Q Gram is linear in (μ_∞, w_fin) (Theorem L, case (iii)). Its sign pattern is that of the posited μ̂(χ) times the fixed
  values ℓ (Theorem Q(c)), or sign(w_p − w_∞) on pp rows.
- The only canonical extension is Galois-invariant (Sédillot Thm A(2); CM (3.2)). There μ_∞ − Haar = 0 and Theorem S applies.
- Any non-invariant μ_∞ is a choice (KT1). The named K1 choice without parameters, δ_id (the single embedding ℚ^ab ⊂ ℂ), is a CM 3.2.9
  restriction. Its Gram takes both signs: 1247 entries > 0 and 1618 < 0 (certified), e.g. log|1 − ζ_15| = −0.87749 and log|1 + ζ_15|
  = +0.67105. It is not symmetric: Q(2, 12) = log|1 + ζ_12| = 0.65848, while Q(12, 2) = log|Φ_12(−1)| = 0.

## 4. The registered test (PREREG §3–§4) and its outcome (out/qab_run.txt ca3c4444)

**Failable by success (6′).**
- A live object would be a K1-fixed μ_∞ with a relative floor below 1e−6 on the window.
- The control that FAILS G-Q (6′(b)) is P4's δ_id, named in the PREREG before the run, together with the Haar case (Theorem S).
- Note: PREREG_LEAD_AMEND.md (19:05) appeared after my directory listing (≈19:03) and was not read before the PREREG was written
  (19:15). P4 nevertheless meets 6′(b).

| Prediction (PREREG e8881b36) | Registered threshold | Outcome (Arb balls; CERTIFIED unless stated) | |
|---|---|---|---|
| P1 structure | falsifier: an entry not of the form (b)/(c) | PROVED (Thm Q). (c) registered check compared real parts only (bb Q-2); re-certified as complex balls at 10 (f, n) post-review; (a) Res exact on all 3540 rows | CONFIRMED |
| P2(a) exact floor Z | ≥ 0.05 | 409 Z rows; levels {1,2,3,4,6} fully Z (A2: φ(e) ≤ 2 added); floor 184.348289605 = 0.4138081796 | CONFIRMED |
| P2(b) per-level floor, unnormalised | ≥ 0.3 | 361.848094248 ± 3e−10; relative 0.8122435066 (492 free unknowns, all 60 solves succeed) | CONFIRMED |
| P2(b) normalised D/φ(d) | same | 409.916966733; relative 0.9201441150 | CONFIRMED |
| P2(c) pole plane freed per level | ≥ 0.1 | 298.734083783; relative 0.6705709484 (normalised: 0.7297126499) | CONFIRMED |
| P3 sign posited | falsifier: a canonical non-Haar μ_∞ | none in CM or Sédillot; Sédillot Thm A(2) uniqueness | CONFIRMED |
| P4 δ_id | gap ≥ 0.5; indefinite; asymmetric | 0.941022167901; both signs; Q(2,12) ≠ Q(12,2) = 0 | CONFIRMED |
| P5 calibration floors | each ≥ 0.05 | DH 0.8298 / 0.6463 (pole); EP5 0.8189 / 0.6623; ζ_{ℚ(i)} 0.8188 / 0.6623; Z-floors 0.395 / 0.402 / 0.402 | CONFIRMED |
| P6 ratio structure | falsifier: two c-balls overlap | 1101 ratios, strictly increasing, separated | CONFIRMED |
| P7 (Derived sign lost) | — | both (i) and (ii) apply; §5 item 4′ | CONFIRMED |

**Per-level relaxation (valid lower bound).**
- The true μ_e are compatible pushforwards of one μ_∞; independent per-level signed measures form a superset, and dropping the pp rows
  only lowers the minimum.
- On non-pp rows the Haar vector lies exactly in the kernel (Σ_a log|Φ_d(ζ_e^a)| = ½ log|Res| = 0; A2), so the last column is
  dropped as an exact reparametrisation.
- Each per-level minimum is enclosed by solving the Arb normal equations: the solution ball contains the exact least-squares solution,
  and the residual ball then contains the exact minimum. Floating lstsq (COMPUTED) agrees to 6 decimals at every level.

**Run history (honest).**
- Run v1 (scripts/qab_run_v1_2a78ccdd.py; output not saved) had two defects:
  - the three pole columns are exactly dependent at fixed e, since √q + 1/√q = e·(de)^{−1/2} + (de)^{1/2}/e, so every pole-plane solve
    failed as singular and was reported as FAIL, not patched;
  - a KeyError at a display line, because (1, 7) is a pp row.
- v2 drops the dependent column (exact reparametrisation, same span) and changes the display pair to (1, 15). No threshold and no
  design changed.
- Cost: ≈ 2 s CPU in total; budget 2 CPU-h.

**Procedural deviation.** The lead's amendment asked for the PREREG md5 to be sent before the first deciding run. It was not sent,
because the amendment was not seen in time. The mtimes still order PREREG (19:15:01) < AMEND (19:21:03) < run (19:21:38–39). The md5
e8881b36 is given in the report.

## 5. KT-ORTH2 (DRAFT) items 0–8 + 4′/6′/6″

- **0. Statement exact: yes.** The objects are H1–H3, the Grams are those of §2, and the relation to R is given by Theorems Q and Z.
- **1. Labels: met.** Every load-bearing step is PROVED, CITED-READ or CERTIFIED. FROM MEMORY and not load-bearing: Apostol's
  general resultant formula (the window instance is exact), the general imprimitive Euler factor, the name "cyclotomic units".
- **2. Derived sign (K1): FAIL.**
  - The canonical (Galois-invariant) measure gives Theorem S, with sign posited through w.
  - A non-invariant μ_∞ is a choice (Theorem K). δ_id is K1-fixed but its Gram is indefinite and asymmetric.
  - No positivity theorem is available for any member of the class.
- **3. ζ content: FAIL.** The content is special values L(1, χ) plus a re-weighted prime side (Theorem Q). Q_S = 0 ≠ R on the Z rows
  globally (Theorem Z). There is no zero term and no c-continuum.
- **4. Orthogonality BY PROOF: FAIL.**
  - Mirror: Galois-closed classes lie INSIDE it (Theorem Q(a) = Prop F / Theorem S).
  - KT1: μ̂ and w are posited.
  - N1, not applicable: the forms are linear in μ_∞, with no state, covariance or variance (one line: Theorem L's case (iii), not
    Theorem C).
  - Lemma H/H′, not applicable: no Hecke correspondence is composed. The only operators are the Galois automorphisms σ_a acting on
    μ_∞, which are invertible group elements, not T_p.
  - Lemma W: not used. The reduction is by content (Theorem Q) and exact zeros (Theorem Z), not rank. Whether a given Q_S has finite
    rank is not established.
  - (Precision), (Phase), (Reach), AH, KT73: outside scope, since no window positivity, large values, zero density or statistics enter
    and nothing passes any test.
- **4′. (Derived sign lost): recorded as NOT avoided.**
  - (ii) applies. On Galois-closed classes the completion cancels the prime side exactly (the mirror). On points, what the completion
    leaves is purely archimedean (log|τu|, u a unit, with no non-archimedean contribution on non-pp rows: Theorem Q(b)), so "the sign it
    keeps carries no prime", as for Bost–Charles.
  - The class has no pole factor at all. It produces neither √ν + 1/√ν nor k_∞, and the pole-plane-freed floor of 0.6706 shows that
    supplying them does not help.
  - (i): the prime part is Theorem S's diagonal re-weighting, whose sign is posited rather than derived. That is weaker than (i)'s
    weight-blind derived sign, so (i) is not avoided either.
- **5. Calibration** (the only decidable criterion is the floor of P2 against each target's continuum):
  - (i) FAIL: DH and EP5 are failed at the named step (1, 6) (Q = 0, R_DH(1,6) = −0.93048, R_EP5(1,6) = 0.41498), but ζ is failed at
    the same step (R(1,6) = 2.01791), so the step is not "no Euler product". The test is a continuum detector.
  - (ii) ζ_{ℚ(i)}: consistent in the trivial sense (positive floor, no zero claim).
  - (iii) W: undefined (F6; ξ_W is not a Dirichlet series and has no comb Gram in this convention).
  - (iv) FAIL: W_T is not distinguished from W, because the class-Q columns are target-independent.
  - (v) not reached.
  - KT82 S4: no CM field or elliptic curve enters (the 𝔾_m family over ℚ^ab). EP5 is failed at (1, 6) by every S, with no End(E)
    target, so there is no false PASS.
- **6. Pre-registration: met.** PREREG e8881b36 was written before the proofs and runs, and P1–P7 are reported as registered. AMEND
  0f7b9b35 was also written before the runs.
- **6′. Failable by success: met** (§4). Success would mean a floor < 1e−6, and the δ_id control FAILS G-Q.
- **6″. Timing by mtime: met.** The md5 was not sent before the run (deviation recorded in §4).
- **7. No collapse: FAIL** (KT1: μ̂, w posited).
- **8. bb: not yet.** Governance: nothing leaves the team.

**Gate default NO stands. Verdict: NO. G-Q is answered on the branch-2 side for class Q0: PROVED reduction, no live object.**

**Early stop (a), claimed for class Q0 (H1–H3, stated in PREREG before the proofs), pending bb's independent check.**
- Galois-closed classes are inside the mirror (Theorem S).
- On points, every case-(iii) form is a μ-linear combination of log|cyclotomic units|, i.e. of L(1, χ) values, plus Theorem S's prime
  part (KT1).
- It vanishes identically on the infinite exact-zero family where R ≠ 0, so no S in the class equals R. Q ≥ 0 is never PROVED, so the
  success clause "R ≥ c·Q with Q ≥ 0 PROVED" is never met (bb Q-1 wording).

## 6. OPEN (outside the stated hypotheses; not closed)

- **(O-Q1) Non-torsion families on ℚ̄**, i.e. points of infinite order. Here log|τu| is replaced by heights and Theorem Q(b) fails.
  This is ORTH-1 heightpos's territory: "non-torsion heights carry their own primes".
- **(O-Q2) B not built from the group law of 𝔾_m.** Examples are Siegel or modular units, elliptic units on CM curves (a CM field
  enters, so S4 applies), and Ramachandra-type units. The Kummer step then gives L(1, χ) for Hecke characters (FROM MEMORY), presumably
  the same special-value reduction, but it is not proved here.
- **(O-Q3) Weights varying with the point** (μ_∞ depending on x). These are not an adelic structure, so they fall outside class Q.
  Equivalently they are a per-entry posited Gram (KT1).
- **(O-Q4) The diagonal.** The off-diagonal convention is the record's; a construction with a canonical diagonal (a self-intersection
  with a canonical Green's function) would need its own treatment. In Arakelov terms that is the adjunction formula, i.e. SQ-2 metric
  territory.
- **(O2 of ORTH-1) uncountable base fields and pseudo-absolute values:** untouched. Sédillot's Theorem A(2) is used only for its
  uniqueness clause.

## 7. Files

- PREREG.md e8881b36; PREREG_AMEND.md 0f7b9b35.
- scripts/qab_run.py 506aeabb; scripts/qab_run_v1_2a78ccdd.py (run v1, defective, kept); out/qab_run.txt ca3c4444.
- Sources: scratch directory/src/cm.pdf (1903.10798), sed.pdf (2503.20156v2), downloaded from arxiv.org this session.
- No Lean. No interactive process was left running.

## 8. Addendum (after the report): re-scored against KT-ORTH2 IN FORCE (PLAN 8922611a; PREREG_LEAD_AMEND 8b6f0510)

The memo above was scored against the DRAFT. Changes under the in-force text (pre-edit copy MEMO_bb843f03.md; nothing above edited):
- **6″ (mtime AND md5 sent before the first deciding run): NOT MET.** The md5 was not sent before the run (§4 deviation). Under the
  in-force rule the pre-registration is therefore unlogged, and early stop (a) for Q0 rests on the lead/bb accepting the mtime
  evidence alone (PREREG 19:15:01 < AMEND 19:21:03 < run 19:21:38). If it is not accepted, Theorems Q and Z stand as PROVED results
  but close nothing; the verdict NO is unaffected (gate default).
- **qab scoring ("controls R" = R ≥ c·Q or R − Q ≥ 0 with Q ≥ 0 PROVED):** no class-Q Gram is PSD. Under the off-diagonal convention
  a symmetric matrix with zero diagonal and a nonzero entry is indefinite; δ_id has 1247 positive and 1618 negative entries
  (CERTIFIED). Q ≥ 0 is never PROVED, so the success clause is never met. With a posited diagonal: KT1.
- **Calibration addition (BDR-deletion / Beurling systems):** class-Q positivity does not use λ ≥ 0 plus a Γ-part. The class-Q columns
  are independent of the target, and a Beurling system with the same Γ_ℝ and pole has the same c(ν) on non-pp rows. So the floor
  criterion gives a Beurling system the same non-pp floor as ζ (CERTIFIED ≥ 0.81224 relative on non-pp rows). It cannot separate the
  RH-false from the RH-true. This is consistent with (i) and (iv) failing.
- **4′:** unchanged. The class targets R (a ζ-indexed object), so "out of scope" does not apply. Recorded as avoiding neither (i)
  nor (ii).
- Disk: 41 GB free at re-scoring; this track's outputs total < 100 KB.

## 9. bb review (REVIEW_ORTH2_QAB 5eac9657): NO CONFIRMED; early stop (a) for Q0 CONFIRMED on mtime evidence (6″ md5 NOT MET, recorded)

Required fixes applied; pre-edit copy MEMO_5bd9cc2a.md.
- **Q-1.** Theorem Z's "no control either way" is withdrawn, because it assumed R's diagonal = 0. It is replaced by the
  convention-free statement (§0 item 2, §3 Theorem Z, §5): Q ≥ 0 is never PROVED and Q ≡ 0 on the Z rows, so the success clause would
  require R ≥ 0 there.
- **Q-2.** The Kummer–Dirichlet closed form is corrected (no "Re"; Theorem Q(c)). PREREG_AMEND A1's "Re[…]" is wrong for complex χ;
  its Euler factor (1 − χ_0(p)) is right, CERTIFIED in complex form. A1 itself is left unedited, since PREREG files are never changed.
  The registered out (f) is superseded by out/qab_fourier_fix.txt a7e02ccc (complex balls, 10 instances; post-review).
- **bb nit.** v1's failed-run output was not saved. It will be kept in future runs.
