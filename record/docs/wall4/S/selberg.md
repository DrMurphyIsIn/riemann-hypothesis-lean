# WALL-4 / S: the Selberg-class axiom audit

2026-10-14 (round dated 2026-10-15 in PLAN). Track S of WALL-4 (lead: session e4). AI work by one agent,
same-session, **unreviewed**. Not progress on RH. **conjecture1_proved = False.**

**Verdict: NO** (named obstruction proposed as **KT26** and **KT27**; the lead assigns the numbers). In the Selberg
frame the "missing calibration object" is not a gap in our fake-building. It is a GRH counterexample. In degree 1 it is
a GRH counterexample for a Dirichlet L-function. There is no S-internal reason weaker than GRH that forbids it. One
structural reduction weaker than GRH does exist. In degree 1 it is a theorem (Kaczorowski–Kulas, CITED via zbMATH):
for F ∈ S♯₁, density holds ⇔ F(s+iθ) = P(s)L(s, χ), with P a Dirichlet polynomial whose zeros lie on the line. In
general it is a conjecture. The reduction relocates the calibration object into S; it does not remove an off-line zero.

**Limitation of the method (auditor's framing, binding).** The calibration object for the full-S combination (all five
axioms + density) is conjecturally nonexistent, since GRH for S implies that no such object exists. So **a mechanism
that uses ALL the S axioms cannot be refuted by any fake.** KT14-type calibration is SILENT there. This is a limitation
of the method, and it is evidence neither for nor against such a mechanism. Every refutation below concerns mechanisms
that use a proper subset of the S axioms.

## Labels

- **PROVED** means argued in full here. The arguments are elementary, same-session and unaudited.
- **COMPUTED** means a script in this directory, `s1_almost_s.py` → `out/s1_almost_s.txt`, run in mpmath at dps 30.
- **ARB** means python-flint 0.9.0 balls, run directly in the same script. These objects are not registered in
  `telperion.arb_fakes`, so `certify_zero_box` could not be called on them. Each certificate is elementary: either an
  exact algebraic zero of a polynomial factor together with a ball enclosure showing the cofactor is nonzero, or an
  intermediate-value sign change of a completed L-function that is real on the line.
- **ARB (winding)** means `telperion.arb_fakes.certify_zero_box` (Arda main 2dfc6eeee) called with a callable, per
  TOOLS3 §5: `s2_arb_boxes.py` → `out/s2_arb_boxes.txt`, `out/s2_arb_boxes.cert.json`. These are two windings that
  agree, at 128 and 192 bits. A callable has no declared poles, so I give a pole-exclusion argument for each box
  (§3.0). Rechecked and ACCEPTED by track T with independent callables (`wall3/T/certs/S_request_boxes.cert.json`).
- **CITED-READ** means I read it in the source text (files in `refs/`).
- **CITED-SECOND** means I read only another source's statement of it, and I name that source.
- **CITED-ABS** means I saw only an abstract or a search snippet.
- **FROM MEMORY** means I did not check it this session.
- **CONJECTURED** and **SPECULATIVE** are as in PLAN.

**Not read, and never presented as read:**
- Selberg 1992 (Amalfi);
- Conrey–Ghosh 1993 (Duke 72);
- Kaczorowski–Perelli 1999 (Acta 182, structure I);
- Kaczorowski–Perelli 2003 (Arch. Math. 80);
- Bombieri–Hejhal 1995 (Duke 80);
- Kaczorowski–Kulas 2007 (Monatsh. 150), whose statement I take from the zbMATH review read by bb;
- Lee–Nakamura–Pańkowski;
- Nagoshi–Steuding 2010;
- Steuding, LNM 1877;
- the Kaczorowski–Perelli 1999 survey and Kaczorowski's CIME notes (LNM 1891). The Springer PDFs were paywalled.

**Read (`refs/`):**

| file | source | how read |
|---|---|---|
| `arx_1605.02354` | Perelli, *Converse theorems: from the Riemann zeta function to the Selberg class* (2016) | §3 read in full (axioms, remarks, Thms 3.1–3.7) |
| `kp7_annals` | Kaczorowski–Perelli, *Structure of S VII: 1<d<2*, Ann. Math. 173 (2011) | abstract + §1 axioms page |
| `arx_1207.2312` | Kaczorowski–Perelli, *Twists, Euler products and a converse theorem for degree 2* (2012) | §1, Remarks 1–3, the S₂ density outline (§4) |
| `arx_1506.07630` | Kaczorowski–Perelli, *Convergence of Dirichlet series of L-functions* (2016) | §1, including the σ_c bounds (2) |
| `arx_2303.02417` | Kaczorowski–Perelli, *Twists by Dirichlet characters and polynomial Euler products* (2023) | §1 |
| `arx_2010.10490` | Lamzouri–Lee, *Zeros of linear combinations of L-functions near the critical line* (2023) | §1, assumptions A1–A5 |
| `srinivas_density` | Mukhopadhyay–Srinivas, *A zero density estimate for the Selberg class* | in full |
| `dixit` | A. B. Dixit, *On the Selberg class of L-functions* (survey) | in full |
| `zheng` | L. Zheng, concise survey (UBC notes) | downloaded, not used |

---

## 0. Target, stated up front, and the bug rule

GRH for all of S is far beyond reach. A mechanism that seems to prove "empty step from the S axioms + density" would
prove GRH for every element of S whose density is known, which includes every element of degree ≤ 2 (§1.4, §2.2).
Such a mechanism is treated as a **bug to hunt**. None arose. Every route below terminates in a citation, a
tautology or a fake.

**Weaker targets (each is strictly weaker than GRH):**
- **(S-a) Single-axiom calibration.** For each S axiom, find an object that satisfies all the other axioms and has an
  off-line zero, and record whether it satisfies density and the weak T^κ target.
- **(S-b) A structural theorem weaker than GRH.** Look for a statement of the form "S♯ + density + X ⇒ Y" that
  shrinks the class in which a calibration object could live, without asserting GRH.
- **(S-c) Load-bearing axiom.** Determine which axiom the known density-satisfying fakes all break.

**Outcome:**
- (S-a) is done for five axioms, with explicit objects (§3). Two cases stay OPEN: dropping (ii) alone, and dropping a
  standard Γ-factor alone.
- (S-b): the only such statement is Kaczorowski–Kulas (degree 1: density ⇔ P·L(s, χ), with P on the line). It moves
  the calibration object from S♯ into S and does nothing more (§4.2).
- (S-c): **among the S axioms**, TW keeps (i), (iv), (v) and density and breaks exactly (ii) and (iii), so those two are
  the S-axioms a surviving mechanism must use. "Load-bearing" here means necessary for escaping TW, not sufficient.
  That the Euler product is not load-bearing once density is imposed is a theorem only for (v) in degree 1 (KK). For
  Ramanujan and ϑ < 1/2 it is a survey statement over the fakes examined here (ZP, ZP5, SH), not a theorem (§4.1).

## 0.1 Summary

1. **Axioms (§1.1; CITED-READ in Perelli 2016 and Kaczorowski–Perelli 2011).**
   - S consists of Dirichlet series with:
     - (i) absolute convergence for σ > 1;
     - (ii) (s−1)^m F entire of finite order;
     - (iii) Φ(s) = Q^s ∏Γ(λ_j s+μ_j) F(s) = ω Φ̄(1−s), with λ_j > 0 and Re μ_j ≥ 0;
     - (iv) a(n) ≪ n^ε;
     - (v) log F = Σ b(n) n^{−s}, with b supported on prime powers and b(n) ≪ n^ϑ for some ϑ < 1/2.
   - S♯ is (i)–(iii) only.
   - The degree classification: no 0 < d < 1 and no 1 < d < 2; S₀ = {1}; S₁ = {ζ, L(s+iθ, χ)}.
     - **Only the degree gaps carry over to S♯** (the twist theory uses only (i)–(iii); Perelli 2016 §3.2, CITED-READ).
     - S₀ and S₁ do **not**: S♯₀ is the class of Dirichlet polynomials with an FE, and S♯₁ is the class of combinations
       Σ P_χ L(s+iθ, χ), which contains DH (corrected after bb's review).
2. **Four facts collapse the WALL ingredient lattice in the S frame (§1.4).**
   - (F) in the WALL-1 frequency sense is automatic for ordinary Dirichlet series (PROVED).
   - (R) holds for every F ∈ S up to finitely many Euler factors (Kaczorowski–Perelli 2003, Lemma 1; CITED-SECOND
     ×2).
   - Density N_F(σ, T) = o(T) is a THEOREM for every F ∈ S of degree ≤ 2, in the form N_F ≪ T^{3/2−σ+ε}
     (Kaczorowski–Perelli 2012, outline; CITED-READ). For d ≥ 3 the only known bound is T^{(4d+12)(1−σ)+ε}, which is
     non-trivial only for σ > 1 − 1/(4d+12).
   - ζ-strength (F) in the counting sense, Σ_{n≤x} a(n) = main + O(x^{o(1)}), forces d ≤ 1 for F ∈ S♯.
     - This uses σ_c ≥ 1/2 − 1/(2d), which is KP VI Cor. 3 (Acta Arith. 116, 2005), CITED-SECOND via KP 2016 and zbMATH.
     - It holds for entire F; the pole case is closed by bb's twist argument (AI, unaudited). So the lead's unrefuted combination, read on
     ordinary Dirichlet series with an archimedean Γ-factor, lives in **degree 1**.
3. **"S axioms + density" (§2.2).**
   - "A mechanism using exactly the S axioms + density" proves, by **definition**, GRH(S ∩ Dens).
   - The content is the inclusion S_{≤2} ⊂ Dens (a theorem), together with every other element whose density is known.
     So the mechanism implies GRH for all of S_{≤2}: RH, GRH for every Dirichlet L-function, and GRH for every
     holomorphic newform.
   - It is implied by GRH(S).
   - It coincides with GRH(S) given the density conjecture for S.
   - It is **not** weaker than RH in any useful sense.
   - None of the WALL-1/2/3 mechanisms uses exactly the S axioms. Each uses a proper subset plus non-S inputs: prime
     mean square, Λ_F ≥ 0, mean square on the line, VK growth (§2.1). This is a bookkeeping reading of the AI tracks.
4. **Almost-S fakes (§3).** Each violates the minimal set of axioms found here.

   | object | violates | off-line zero | density | weak T^κ target |
   |---|---|---|---|---|
   | DH, EP5 (KT4/KT12) | (v) only | ≫ T | **fails** | satisfied |
   | ZP = ζ(s)(1 − 2.9·2^{−s} + 2^{1−2s}) (new here) | only ϑ < 1/2 in (v) | ARB, Re 0.82388 | **fails** (≍ T) | satisfied (periodic) |
   | ZP5 = ζ(s)(1 − 5·5^{−s} + 5^{1−2s}), integer coefficients | only ϑ < 1/2 in (v) | ARB, Re 0.79899 | **fails** | satisfied |
   | SH = L(s+0.3, χ₋₄)L(s−0.3, χ₋₄) | (iv), hence (i) | ARB, Re 0.8 | **fails** (≍ T log T) | satisfied |
   | TW (track B) = ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)) | exactly (ii) and (iii), both unconditional: (ii) by the poles at ρ0 − 1 − 2k; (iii) by ARB TW(1 − ρ̄0) ≠ 0 | ARB, ρ0 = 0.85 + 14.134725141734693i | holds | **FAILS** (under RH; PENDING W) |
   | SYM = ζ/∏ζ(s ± (1−ρ0)) | (i), (ii) (poles in the strip), (iv); FE has a Γ-ratio | COMPUTED, ρ0 | holds (zeros) | FAILS (ARB by T) |

   - **Among the fakes examined here (DH, EP5, ZP, ZP5, SH, TW, SYM):** each fake that keeps the standard FE fails density, and each fake that keeps density has broken the
     standard FE or (ii). EPQ2 behaves like EP5. As a general statement over S-like objects this would be essentially GRH for S; it is a survey observation, not a theorem.
   - TW has ordinary integer frequencies, an Euler product, Ramanujan, (R) and density. **Under RH for ζ**, it has exactly
     one off-line zero pair. It is therefore a candidate "no"-side calibration object for the weak target (§4.3).
     **PENDING W** (bb review: SOUND, §4.3 CLOSED). It is a valid kill for any RH programme, not an unconditional
     counterexample. Track W's `weak.md` (§2, unreviewed) lists only Z_{Γ_n}
     and BZ as "no"-side objects and does not yet assess TW.
5. **Load-bearing S-axioms (§4.1).** Among the S axioms, these are the standard-Γ FE together with (ii). "Load-bearing"
   means necessary for escaping TW, not sufficient.
   - In degree 1, density ⇔ P·L(s, χ) with P on the line (Kaczorowski–Kulas, CITED via zbMATH). So density substitutes
     for (v).
   - Among the fakes examined here, density also substitutes for (iv) and ϑ < 1/2. That part is a survey statement.
   - Density cannot substitute for the FE: TW keeps density.
6. **Verdict NO, with two kill tests (§5):**
   - **KT26 (Selberg transport):** a mechanism expressed in S-axiom terms + density is GRH(S∩Dens) ⊇ GRH(S_{≤2}). It must
     name the step that fails for L(s, Δ) as well as for the fakes, or it is a bug.
   - **KT27 (TW-list blindness):** a mechanism whose inputs all lie on KT27's explicit list cannot produce even the weak
     target. The list is: Euler product over rational primes, a(n) ≥ 0 (TW_fix), Ramanujan, (R), integer frequencies,
     density with ζ's exponent, holomorphy and Lindelöf growth in σ > 1/2. TW_fix refutes it, conditional on RH for ζ.
     The escape is any input TW_fix lacks.

---

## 1. The Selberg class: exact axioms and what is known for all of S

### 1.1 The axioms (CITED-READ: Perelli 2016 §3.1, Kaczorowski–Perelli 2011 p. 1397–98, Mukhopadhyay–Srinivas §1, Dixit Def. 2.1)

F(s) = Σ_{n≥1} a(n) n^{−s}, normalised by a(1) = 1:
- **(i) Dirichlet series:** absolutely convergent for σ > 1.
- **(ii) Analytic continuation:** (s−1)^m F(s) is entire of finite order for some integer m ≥ 0.
- **(iii) Functional equation:**
  - Φ(s) := Q^s ∏_{j=1}^r Γ(λ_j s + μ_j) F(s) satisfies Φ(s) = ω Φ̄(1−s), where Φ̄(s) := conj Φ(s̄);
  - r ≥ 0, Q > 0, λ_j > 0, **Re μ_j ≥ 0**, |ω| = 1.
- **(iv) Ramanujan:** a(n) ≪ n^ε for every ε > 0.
- **(v) Euler product:** log F(s) = Σ b(n) n^{−s}, where b(n) = 0 unless n = p^m (m ≥ 1), and **b(n) ≪ n^ϑ for some
  ϑ < 1/2**.

**Remarks from the sources (CITED-READ, Perelli 2016 p. 15):**
- (v) implies F = ∏_p F_p, F_p = Σ_m a(p^m) p^{−ms}.
- r = 0 forces F ≡ 1.
- "The seemingly harmless condition ϑ < 1/2 in (v) rules out from S all non-trivial Dirichlet polynomials, which may
  violate the Riemann Hypothesis."
- "Selberg conjectured that the Riemann Hypothesis holds for all F ∈ S, and examples violating it can be produced if
  any of the five axioms is withdrawn." Perelli gives no examples. §3 supplies them.

**Selberg 1992 itself** (Amalfi Proc., 367–385) is CITED-SECOND, via Perelli and Dixit. Unread items:
- Selberg's original wording;
- whether he states the axioms with a(1) = 1;
- whether he states Conjecture A with O(1).

### 1.2 Invariants and S♯ (CITED-READ, Kaczorowski–Perelli 2011, 2012)

- Degree d_F = 2Σλ_j.
- Conductor q_F = (2π)^{d_F} Q² ∏ λ_j^{2λ_j}.
- Shift θ_F = 2 Im Σ(μ_j − 1/2). Kaczorowski–Perelli 2012 writes 2Σ(μ_j − 1/2) = η_F + iθ_F.
- These are invariants. Dixit (CITED-READ) states that the FE is unique up to the Gauss multiplication formula and
  Γ(z+1) = zΓ(z).
- N_F(T) = (d_F/2π) T log T + c_F T + O(log T) (Mukhopadhyay–Srinivas §1, CITED-READ; Dixit writes d_F/π for
  |γ| < T).
- **S♯** = the non-zero F satisfying (i), (ii), (iii) only, i.e. no Euler product and no Ramanujan (Kaczorowski–Perelli
  2011 p. 1398; 2016 §1; CITED-READ).
  - DH ∈ S♯₁, and DH has bounded coefficients, so it satisfies (iv) too (PROVED: its coefficients are periodic).
  - EP5 and EPQ2 ∈ S♯₂ (harness FE, COMPUTED by H), with a(n) = r_Q(n) ≪ n^ε (FROM MEMORY: the divisor bound for
    binary-form representation numbers).
  - The degree-0 elements of S♯ are Dirichlet polynomials (Kaczorowski–Perelli 2016, CITED-READ).

### 1.3 What is known unconditionally for all of S

| statement | status | source |
|---|---|---|
| S_d = ∅ for 0 < d < 1; S₀ = {1} | theorem (Richert, Bochner, Conrey–Ghosh) | Perelli 2016 Thm 3.4–3.5, CITED-READ. Conrey–Ghosh CITED-SECOND |
| S₁ = {ζ(s), L(s+iθ, χ): χ primitive, θ ∈ ℝ} | theorem (Kaczorowski–Perelli 1999) | Perelli Thm 3.6, CITED-READ; KP I itself unread. Conrey–Ghosh's small-degree results are CITED via zbMATH (Zbl 0796.11037, bb) |
| S_d = ∅ for 1 < d < 2 | theorem (Kaczorowski–Perelli 2011) | KP VII abstract + Perelli Thm 3.7, CITED-READ |
| **only the degree gaps** (no 0 < d < 1, no 1 < d < 2) hold in S♯; S♯₀ = Dirichlet polynomials with FE, and S♯₁ = Σ P_χ L(s+iθ, χ) ∋ DH (corrected after bb's review) | theorem | Perelli 2016 §3.2–3.3, CITED-READ |
| S₂: degree 2, conductor 1 with a pole ⇒ F = ζ² | theorem (Kaczorowski–Perelli 2012 Thm 4) | CITED-READ. The rest of S₂ is unclassified (Dixit) |
| no zeros in σ > 1 | from (v) | Mukhopadhyay–Srinivas §1, Dixit §4, CITED-READ |
| **N_F(σ, T) ≪ T^{(4d_F+12)(1−σ)+ε}, uniformly in 1/2 ≤ σ ≤ 1** | theorem (Kaczorowski–Perelli 2003) | CITED-SECOND via Mukhopadhyay–Srinivas and Dixit Thm 4.3 |
| **N_F(σ, T) ≪ T^{3/2−σ+ε} for every F ∈ S₂** | theorem, outline only (Kaczorowski–Perelli 2012 §4: Montgomery Ch. 12 with the mollifier of Lemma 1 of [14]) | CITED-READ (outline) |
| extending density to all degrees is "a challenging problem … even for classical L-functions" | open | KP 2012 Remark 3, CITED-READ |
| "zero hypothesis" N_F(σ, T) ≪ T^{1−c(σ−1/2)+ε} | **conjecture** | Dixit Conj. 4, CITED-READ |
| mean square ∫_0^T \|F(1/2+it)\|² ≪ T^{d/2+ε} (convexity); density from a mean-square hypothesis | theorem / conditional theorem | Mukhopadhyay–Srinivas Thm 1 and Remark 1 (Perelli 1982), CITED-READ |
| μ-coefficients μ_F(n) ≪ n^ε for (n, P(z)) = 1, z = z(ε) | theorem (Kaczorowski–Perelli 2003 Lemma 1) | CITED-SECOND via Mukhopadhyay–Srinivas Lemma 2 and KP 2012 §4 |
| F(1+it) ≠ 0 for all F ∈ S (the PNT for S) | **OPEN**; ⇐ Selberg's Conjecture B; ⇐ the "normality conjecture" (Kaczorowski–Perelli 2003) | Dixit Conj. 7, Prop. 5.8, CITED-READ |
| σ_a = σ_b = σ_u for F ∈ S; σ_a = 1 is expected but unproved without orthonormality | theorem / open | KP 2016 Thm 1, CITED-READ |
| for entire F ∈ S♯ with d ≥ 1: 1/2 − 1/(2d) ≤ σ_c(F) ≤ 1 − 2/(d+1) | theorem (lower bound: KP VI, Acta Arith. 116 (2005), Cor. 3, via the standard twist; upper bound: Landau) | stated in KP 2016 eq. (2) (CITED-READ), attributed there to KP VI; KP VI CITED-SECOND (zbMATH Zbl 1082.11055) |
| universality in 1 − 1/(2d) < σ < 1, given lim (1/π(x)) Σ_{p≤x} \|a(p)\|² = κ | theorem under an extra hypothesis that is not an S axiom (Nagoshi–Steuding 2010) | Dixit Thm 7.4, CITED-SECOND |
| polynomial Euler product for all F ∈ S | **open**; degree-2 partial results via twists | KP 2023 §1, CITED-READ |
| strong multiplicity one: equal a(p) and a(p²) for almost all p ⇒ F = G | theorem (Murty–Murty) | Dixit Thm 6.1, CITED-SECOND |

**Selberg's conjectures (CITED-SECOND via Dixit §5 and Perelli 2016 p. 15; Selberg 1992 itself via the zbMATH review
Zbl 0787.11037, bb).** That review confirms Conjecture B with **O(1)**. It does not show Re μ ≥ 0 or finite order;
those appear in Conrey–Ghosh's and KP's formulations.
- **A.** Σ_{p≤x} |a(p)|²/p = n_F log log x + O(1).
- **B (orthonormality).** For primitive F, G: Σ_{p≤x} a_F(p) conj a_G(p)/p = δ_{F,G} log log x + O(1). Perelli writes
  o(log log x) in place of O(1).
- Implications (CITED-READ in Dixit, with proofs):
  - B ⇒ A;
  - B ⇒ unique factorisation (Conrey–Ghosh, via Dixit);
  - B ⇒ every pole comes from ζ;
  - B ⇒ F(1+it) ≠ 0;
  - B ⇒ Artin's conjecture (M. R. Murty, CITED-SECOND).
- **Neither A nor B says anything about zeros in 1/2 < σ < 1.** They are statements at σ = 1 (PROVED: they are
  statements about Σ a(p)p^{−1}).

**Bombieri–Hejhal 1995** (CITED-SECOND, via Lamzouri–Lee §1).
- Setting: F = Σ b_j L_j, with L_j sharing one FE and satisfying an Euler product with ϑ < 1/2 (A1), the common FE (A2),
  Ramanujan on average (A3) and strong orthonormality (A5).
- Result: 100% of the zeros lie on the line, **conditionally on GRH for each L_j and a zero-spacing hypothesis**.
- Unconditionally, Selberg proved a positive proportion for Dirichlet L-functions of the same parity and conductor.

**Off-line zeros of S♯ combinations** (CITED-READ in Lamzouri–Lee §1, CITED-SECOND for the primaries):
- Davenport–Heilbronn 1936: Epstein zetas of class number ≥ 2 have infinitely many zeros in σ > 1.
- Voronin: N_E(σ1, σ2, T) ≫ T.
- Lee: ∼ c(σ1, σ2) T.
- Lee–Nakamura–Pańkowski: N_F(σ1, σ2, T) ≫ T for combinations of S elements, assuming strong orthogonality.
- Lamzouri–Lee: asymptotics near the line, assuming the zero hypothesis A4.

**Kaczorowski–Kulas 2007**, Monatsh. 150, 217–232, DOI 10.1007/s00605-006-0412-x. CITED via the zbMATH review
(Zbl 1124.11042), read by bb, plus Kaczorowski–Perelli 2012 Remark 3 (CITED-READ).
- **Theorem.** F ∈ S♯₁ has density (N_F(σ, T) = o(T) for every fixed 1/2 < σ < 1) **iff** F(s+iθ) = P(s)L(s, χ), with
  θ real, χ primitive, and P ∈ S♯₀ a Dirichlet polynomial that **satisfies RH**.
- **Second result.** Σ_{j≤N} P_j L(s, χ_j) with N ≥ 2 and pairwise inequivalent χ_j has ≫ T zeros in every strip
  1/2 ≤ σ1 < σ < σ2 < 1.
- "Given an L-function satisfying RH or at least a non-trivial density estimate, is it true that it has an Euler
  product? … a solution for degree one L-functions from the extended Selberg class."
- KP 2012: the weak density bound N_F(σ, T) = o(T) "possibly … characterizes the L-functions satisfying the Riemann
  Hypothesis inside a rather large class of Dirichlet series with functional equation".
- **Example consistent with the theorem (PROVED).** The theorem is "density ⇔ P·L with P on the line", not
  "density ⇒ an S-type Euler product":
  - F = ζ(s)(1 + 2^{1/2−s}) is in S♯₁, with Λ = π^{−s/2}Γ(s/2)ζ(s)(2^{s/2} + 2^{(1−s)/2}) symmetric.
  - It satisfies Ramanujan, density and RH: the factor's zeros lie on 2^{1/2−s} = −1, i.e. Re s = 1/2.
  - Its Euler factor at 2 has ϑ = 1/2 exactly, so F ∉ S.
  - This is exactly KK's form, with P on the line. The earlier SPECULATIVE guess is confirmed, and in fact
    strengthened.

### 1.4 Four facts that collapse the WALL lattice in the S frame

The WALL ingredients are (R), (F), density and ζ-strength (F) (WALL-1 A §3; gate0 KT14). On ordinary Dirichlet series
with an archimedean Γ-factor, they behave as follows.

- **S1 (PROVED).** (F) in the WALL-1 sense, i.e. Broucke's local frequency regularity N(x + x^θ) − N(x − x^θ) ≪ x^{θ+ε} for
  the frequency set, holds with θ = 0 for every ordinary Dirichlet series. The frequencies are log n, and the count of
  integers in [x − h, x + h] is 2h + O(1). So **(F)_freq is not an ingredient in S♯. It comes with (i).**
- **S2 (CITED-SECOND ×2).** (R) holds for every F ∈ S after removing finitely many Euler factors: μ_F(n) ≪ n^ε for
  (n, P(z(ε))) = 1 (Kaczorowski–Perelli 2003 Lemma 1). The removed factors are non-vanishing in σ ≥ 1/2 (Mukhopadhyay–
  Srinivas §2, CITED-READ: "L_p(s) ≠ 0 for σ ≥ 1/2"). So **(R) is a consequence of (iv) + (v)** for zero-counting purposes. More precisely (bb), Lemma 1 itself uses (iv)
  and multiplicativity, and ϑ < 1/2 is needed only to make the discarded factors non-vanishing on σ ≥ 1/2. bb
  reconstructs a proof (AI, unaudited): Cauchy on |X| = p^{−2ε} gives |μ_F(p^k)| ≤ 2p^{2kε} for p > z(ε).
- **S3 (CITED-READ, outline).** Density N_F(σ, T) ≪ T^{3/2−σ+ε} holds for every F ∈ S₂, and for S₁ classically. So **for
  d ≤ 2, "density" adds nothing to the S axioms.** For d ≥ 3 it is an extra hypothesis (Dixit's zero hypothesis).
- **S4 (PROVED from KP VI Cor. 3, as stated in KP 2016 eq. (2)).** σ_c is the abscissa of convergence of Σ a(n) n^{−s}. Define (F)_cnt at strength θ as: Σ_{n≤x} a(n) = (residue term) + O(x^θ),
  which is the Beurling-count sense of KT14.
  - If F ∈ S♯ is entire of degree d ≥ 1 with (F)_cnt at θ, then σ_c(F) ≤ θ. Hence θ ≥ 1/2 − 1/(2d).
  - **ζ-strength (θ = 0, or θ = o(1)) forces d = 1.**
  - The lower bound 1/2 − 1/(2d) is below 1/2 for every d, so θ < 1/2 is not excluded in any degree. Landau's upper
    bound gives θ ≤ (d−1)/(d+1) + ε (FROM MEMORY as a count bound; KP 2016 states it as σ_c ≤ 1 − 2/(d+1)), which is
    < 1/2 for d ≤ 2.
  - **Pole case (argument by bb's referee; AI, not independently audited).** Twist the summatory remainder by e(−α n^{1/d}). KP VI's pole
    at Re s_0 = 1/2 + 1/(2d), with α chosen so that n_α = 1, forces θ + 1/d ≥ 1/2 + 1/(2d). So θ ≥ 1/2 − 1/(2d) holds
    here too. Consistent example: ζ², with the divisor-problem Ω(x^{1/4}) (Hardy, FROM MEMORY).
  - So in S♯, **ζ-strength (F)_cnt is a degree-1 property, and it is implied by the FE + (ii) in degree 1.**

**Consequence (PROVED from S1–S4 + §1.3).** The lead's unrefuted combination is "archimedean Γ + FE + Euler product over
independent primes + density + ζ-strength (F)". Read on ordinary Dirichlet series:
- by S4, it is S♯₁ with an Euler product;
- by KK, the Euler product is already implied by density;
- by the S₁ classification it is {ζ, L(s+iθ, χ)}, up to the Dirichlet-polynomial factor that the KK caveat allows. That
  factor's zeros must be on the line, or density fails (§3.2).

**So in that frame the calibration object is a counterexample to GRH for a Dirichlet L-function.** Its non-existence is
GRH for Dirichlet L-functions, not something weaker. The Beurling version of the combination is different: a Beurling
system has no standard-Γ FE (§3.4), so the combination is not obviously meaningful there.

---

## 2. Audit of the WALL mechanisms

### 2.1 Which S axioms each mechanism uses

Key:
- **U** = used, with the way it is used noted;
- **–** = not used;
- **X** = an extra input that is not an S axiom.

"Local (ii)" means holomorphy and growth in a region of σ > 1/2 only. "Global (ii)/(iii)" means the FE or the Hadamard
product on all of ℂ.

| mechanism (track) | (i) integers / ordinary series | (ii) | (iii) FE | (iv) Ramanujan | (v) EP | density | non-S inputs |
|---|---|---|---|---|---|---|---|
| Density: Broucke Thm 1.3, Selberg mollifier (W1-A) | U: (F)_freq = S1; mean-value theorem | local | only via the mean square on Re s = 1/2 (convexity / Potter-type), known for d ≤ 2 | U: Broucke's (A) | U: gives (R) by S2 | (output) | X: second moment on the line, for d ≥ 3 |
| Bagchi universality / strong recurrence (W1-B, F1 base) | U: Kronecker on log p, independent automatically | local | only via the strip mean square; known only for σ > 1 − 1/(2d) in general | U | U: random Euler product model | U: needed for the RH ⇔ recurrence equivalence | X: prime mean square Σ\|a(p)\|² ∼ κπ(x) (Nagoshi–Steuding condition; a strong form of Conj. A) |
| F1's (W) via Rouché + Selberg's exponent (W2-F1) | U | local (Rouché) | – | U | U (Bagchi model) | U: a power-saving exponent θ* (zero hypothesis; θ* = 1 from KP for d ≤ 2) | X: as Bagchi |
| Resonance (W3-R) | U: diagonal, spacing of log n | local | – (long resonators: AFE only for the off-diagonal) | U | U: multiplicative resonator, Bohr correspondence | U: the bump route (Prop. A) | X: a(n) ≥ 0 for the long-resonator positivity, false in general S; **TW_fix has it** |
| Turán + integrality (W3-P) | U: VK uses integer shifts n → n + ab | global, through the explicit formula / Hadamard | global (Hadamard) | U | U: prime sum | – | X: Λ_F ≥ 0 (needs F⊗F̄; not an axiom). X: VK growth for Σ a(n) n^{−it}, unavailable for general a(n). In S even F(1+it) ≠ 0 is open (§1.3) |
| FE / AFE (W3-E) | U | global | **U** | (escape clause only) | (escape clause only: lower tail) | – | X: prime mean square for the Euler lower tail |

**Resonance (lead's note; W3-R verdict NO, CITED-SECOND from resonance.md §0).** The resonance main term is an
expectation under a reweighting ν_R = |f_R|²·Haar of Bagchi's model. ν_R is absolutely continuous with respect to Haar,
so for any object with density it gives the zero-carrying ball measure 0. In axiom terms:
- the mechanism uses (i) (diagonal / spacing of log n), (iv), (v) (Bohr correspondence, multiplicative resonator) and
  density;
- it uses no FE.
- Its long-resonator positivity also uses a(n) ≥ 0. **Raw TW does not have a(n) ≥ 0**: its coefficients are mixed sign
  (1170 negatives for n ≤ 2·10⁴, γ0 = 14.134725141734693; with γ0 = 14.13, p = 53 is not bad and the count is 832).
- **The calibrator is the FIXED TW (TW_fix)**, track B's object: primes p < x1 = 2^{1/(1−β0)} ≈ 101.6 are left
  untwisted. bb's `r3_tw_fixed_sign.py` gives min a(n) = 0.0075 and no negatives for n ≤ 2·10⁴. Every local
  coefficient is > 0, so a(n) > 0 for all n.
- TW_fix differs from TW by a finite product that is holomorphic and non-zero for σ > β0 − 1. So the zero at ρ0, the
  §4.3 bound and the (ii)/(iii) failures carry over (bb).
- So resonance is inside KT27's scope, and TW_fix satisfies all of its inputs. R's own obstruction (main term 0 at a
  null ball) is the analytic reason; TW_fix is the calibration. (This resolves bb's GAP (2).)

**Findings (PROVED from the table and §1.3):**
1. **No WALL mechanism uses exactly the S axioms.**
   - Four of the six (Bagchi, F1, resonance, density) use only σ > 1/2 information plus non-S quantitative inputs.
   - Two (Turán, FE) use the global FE, but they also need inputs S does not supply: Λ_F ≥ 0, VK growth.
2. **Turán + positivity is outside S.** It needs Λ_F(n) ≥ 0 and growth. In S not even dlVP, i.e. F(1+it) ≠ 0, is known.
   - So a "Turán with S axioms" argument that produced any zero-free region would prove the open PNT for S.
   - That is a cheap bug-hunt calibrator for KT20/KT21-type claims transported to S.
3. **Bagchi's equivalence is only available in 1 − 1/(2d) < σ < 1 for general S.** For d = 2 that is σ > 3/4, unless
   the strip mean square is known (FROM MEMORY: it is known for holomorphic newforms).

### 2.2 Is "a mechanism using exactly the S axioms + density" equivalent to GRH for S?

Let M be the assertion: every F satisfying (i)–(v) and N_F(σ, T) = o(T) (for all σ > 1/2) has no zeros in
1/2 < σ < 1. Write Dens for the set of F ∈ S with density.

- **(a) M is GRH(S ∩ Dens).** This is a DEFINITION, not a theorem. The zeros in σ < 1/2 follow by the FE.
- **(b) GRH(S) ⇒ M.** PROVED, trivially.
- **(c) M ⇒ GRH(S_{≤2}).** By S3, S_{≤2} ⊂ Dens.
  - That covers ζ (RH), every L(s+iθ, χ) (GRH for Dirichlet L), ζ_K for quadratic K, and L(s, f) for every holomorphic
    newform. Those are in S₂; Dixit Ex. v, CITED-READ.
  - So M is **strictly stronger than RH** as a statement, in the sense that it implies RH and much more.
  - It also implies GRH for every element of degree ≥ 3 whose density is known. Examples are products of degree ≤ 2
    elements and ζ_K for abelian K. "Open for d ≥ 3" is a statement about the class S_d, not about each element (bb).
  - **This inclusion is the only mathematical content of §2.2.**
- **(d) If the density conjecture holds for all of S (e.g. Dixit's zero hypothesis), then M ⇔ GRH(S).** PROVED from (a)–(b).
- **(e) Not weaker.** A mechanism M′ using a *proper subset* A ⊂ {(i)–(v), Dens} can be weaker than M only if the class
  defined by A is larger than S ∩ Dens. In that case M′ is refuted by any object in that class with an off-line zero.
  §3 lists such objects for every proper subset obtained by dropping one of (iv), (v), ϑ < 1/2, or {(ii), (iii)}.
  Two subsets have no object yet: drop (ii) alone, and drop the standard Γ-condition alone.

**Bug-hunt check.**
- A mechanism that seems to prove the empty step "from the S axioms + density" must, by (c), simultaneously prove GRH
  for L(s, Δ) and for every Dirichlet L-function.
- It must therefore not use any ζ-specific input silently: a(n) = 1, a(n) ≥ 0, Λ_F ≥ 0, VK for Σ n^{−it}, or Lindelöf
  growth.
- §2.1 shows that every WALL mechanism does use at least one such input (column X). That is consistent with none of them
  proving anything.

---

## 3. Almost-S fakes: calibration per axiom

Scripts:
- `s1_almost_s.py` → `out/s1_almost_s.txt`;
- `s2_arb_boxes.py` → `out/s2_arb_boxes.txt` (zero boxes);
- `s3_tw_coeffs.py` → `out/s3_tw_coeffs.txt`.

Each takes under a minute, as a single process. The first two run in the Telperion venv.

### 3.0 Explicit axiom checklists (auditor's note 1: "exactly one axiom violated" is a claim with evidence)

Key:
- **P** = PROVED, with the argument in the subsection named;
- **N** = NUMERICALLY CHECKED, with the script and size;
- **F** = FAILS, with the evidence;
- **C** = CITED.

(iii) is split into "FE exists" and "Γ-data standard (λ_j > 0, Re μ_j ≥ 0)". The Γ-factor/archimedean detail is
deferred to WALL-5 D2. "Int. coeff." (integer coefficients) is **not** an S axiom: L(s, χ) for complex χ has
non-integer coefficients. It is listed because of the lead's refinement on TW.

| object | (i) Dirichlet series, abs. conv. σ > 1 | (ii) (s−1)^m F entire, finite order | (iii) FE exists | (iii) Γ standard | (iv) Ramanujan | (v) EP, ϑ < 1/2 | int. coeff. | density | off-line zero |
|---|---|---|---|---|---|---|---|---|---|
| **DH** | P (periodic, bounded) | P (combination of L(s, χ mod 5), χ ≠ χ0) | P + N (H validate: \|Λ/Λ(1−s) − 1\| ≤ 3e−12) | P: Γ((s+1)/2), μ = 1/2 | P (bounded) | **F**: not multiplicative, a(2)a(3) = −κ² ≈ −0.081 ≠ a(6) = a(1) = 1 | no (κ irrational) | **F** (C: Voronin, KK) | ARB (Telperion) |
| **EP5** | P (a(n) = r_Q(n) ≪ n^ε, FROM MEMORY divisor bound) | P (pole only at 1, from ζL(χ₋₂₀)) | N (H validate) | P: Γ(s), μ = 0 | P (as (i)) | **F**: a(1) = 2, and for EP5/2: a(2) = a(3) = 0, a(6) = 2 (6 = 1 + 5·1, four signs) ≠ 0 | **yes** | **F** (C: Voronin/Lee) | ARB (Telperion) |
| **ZP** (c = 29/10, §3.2) | P (\|a(n)\| ≤ 1.9) | P (pole only at 1; P(1/2) = 0.05) | P + N (≤ 3e−30) | P: Γ(s/2), μ = 0 | P | **F (ϑ only)**: an EP exists, with ϑ = log₂α = 0.82388. P: ϑ ≥ 1/2 is forced since αβ = 2 | no (2.9) | **F** (P: ≍ T zeros on Re 0.82388) | ARB (ball: §3.2) + ARB (winding: box [0.823876, 0.823878] × [9.064719, 9.064721]) |
| **ZP5** = ζ(s)(1 − 5·5^{−s} + 5^{1−2s}) | P (a(n) = 1 − 5[5\|n] + 5[25\|n]) | P | P (Λ_P = 5^s − 5 + 5^{1−s}) + N (2.5e−16) | P | P | **F (ϑ only)**: ϑ = log₅((5+√5)/2) = 0.79899 | **yes** | **F** (P: periodic zeros) | ARB (winding: [0.79898, 0.79902] × [3.90395, 3.90398]) |
| **SH** (§3.3) | **F** (abs. conv. only σ > 1.3) | P (entire) | P + N (≤ 4e−30) | P: μ = (1 ± 0.3)/2 ≥ 0 | **F**: \|a(p)\| ≍ p^{0.3} | P: ϑ = 0.3 | no | **F** (P: ≫ T log T) | ARB (IVT, §3.3) + ARB (winding: [0.79999, 0.80001] × [6.02094, 6.02096]) |
| **TW** (§3.4) | P for all n (\|g\|, \|h\| ≤ n^{−0.15} ≤ 1, so \|1∗g∗h\| ≤ d₃; equality at n = 1, hence the float max 1.0; confirmed by T) | **F, unconditional (bb)**: meromorphic, order 1. Poles at ρ0 − 1 − 2k (Re −2.15, −4.15, …) cannot be cancelled, since ζ has no non-real zeros in σ < 0. Non-trivial-type poles at ρ_ζ + ρ0 − 1 have Re < 0.85, and < 1/2 under RH | **F, rigorous (bb, ARB)**: a Γ-product FE with Re μ ≥ 0 would force TW(1 − ρ̄0) = 0, but TW(1 − ρ̄0) = 0.087564 + 0.070635i (radius 1e−36) | n/a | P (d₃ bound) + N | P: ϑ = 0 | **no**: real (N: max \|Im\| = 1e−15), non-integer (N: 19999 of 2e4), mixed sign for RAW TW, before track B's small-prime fix (N: min −7.51, 1170 negative for n ≤ 2e4); a(n) ≥ 0 after B's fix | P (unconditional, N_ζ + 2) | ARB (ball, §3.4) + ARB (winding: [0.849999, 0.850001] × [14.134724, 14.134726]) |
| **SYM** (§3.5) | **F** (σ > 1.15 only) | **F** (poles in the strip) | P + N (≤ 4e−30) | **F** (Γ-ratio, degree −3) | **F** | P: ϑ = 0.15 | no | P (zeros: finitely many off-line) | ARB (track T: winding-1 box at ρ0 ± 0.01, poles excluded by certifying ζ zero-free on the three pole-carrying w-boxes) |

**What the checklist supports, stated as claims.**
- **DH: exactly one S axiom fails, (v).** PROVED.
- **EP5: exactly (v) fails** (multiplicativity, and a(1) = 2). PROVED. It also has integer coefficients and the Γ-FE.
  So "integer coefficients + Γ-FE + Ramanujan" is refuted, but only without density.
- **ZP and ZP5: exactly one clause fails, ϑ < 1/2 in (v).** PROVED. Every other axiom holds and an Euler product
  exists. **ZP5 has integer coefficients.** It is the Selberg-class twin of the harness fake FK5: same numerator, now
  multiplied by ζ, with the archimedean Γ(s/2) and abscissa σ > 1. It still fails density.
- **SH fails two axioms, (iv) and (i).** (iv) ⇒ (i), so "only (iv)" would need sparse large coefficients; OPEN.
- **TW fails exactly two axioms, (iii) and (ii), both unconditionally** (bb: (iii) by ARB TW(1 − ρ̄0) ≠ 0; (ii) by the
  poles at ρ0 − 1 − 2k). The non-trivial-type poles lie in σ < 1/2 only UNDER RH; unconditionally Re < 0.85. It also has non-integer
  coefficients that have mixed sign in RAW TW (before track B's small-prime fix; ≥ 0 after it). Its prime weights 1 − 2p^{β0−1}cos(γ0 log p) are negative at p = 23 and p = 53, for γ0 = 14.134725141734693 (N:
  `s3_tw_coeffs`), which is track B's "finite correction at small primes"; so Λ_TW ≥ 0 holds only beyond a finite set.
  I did not check the VK-type growth that bb reports for TW. It is CITED-SECOND (via the lead).
- **SYM fails four axioms.** It is a scope note, not a single-axiom fake.

**Pole exclusion for the callables (PROVED).**
- ZP, ZP5: the only pole is at s = 1.
- SH: entire.
- TW: unconditionally its poles are at ρ_ζ + ρ0 − 1, with Re ρ_ζ − 0.15 < 0.85 (and < 1/2 under RH). For a pole to
  lie within 1e−6 of ρ0, ζ would need a zero within 1e−6 of s = 1, and it has none (track T's wording). The
  denominators are non-zero on the box. ζ(s+1−ρ0) has its pole inside, which TW turns into a zero. ζ(s+1−ρ̄0) ≈ ζ(1 + 2iγ0) ≠ 0 (ARB, §3.4).
- So winding = zeros.

### 3.1 Drop (v) entirely: DH, EP5, EPQ2 (known; KT4, KT12)

- These are in S♯ with Ramanujan (§1.2), and they have off-line zeros (H README; Telperion ARB boxes).
- **Density fails:** N(σ1, σ2, T) ≫ T (Voronin; Lee ∼ cT; Kaczorowski–Kulas for degree 1; CITED-SECOND via Lamzouri–Lee
  and WALL-1 gate0).
- **The weak target is satisfied:** for DH, by Voronin joint universality + Rouché (FROM MEMORY, as in WALL-3 E §3.1).
- **Degree 2:** EP5 and EPQ2 are the S♯₂ fakes. Every linear combination Σ b_j L_j of ≥ 2 distinct primitive S elements
  with one FE is a further S♯ fake (Lee–Nakamura–Pańkowski ≫ T off-line zeros, conditional on strong orthogonality;
  CITED-SECOND).
- I know of **no** S♯ element with an off-line zero that satisfies density. KP 2012 Remark 3 conjectures that none
  exists.

### 3.2 Drop only "ϑ < 1/2" in (v): ZP (constructed here; implicit in Perelli's remark)

F(s) = ζ(s)·P(2^{−s}), with P(T) = 1 − cT + 2T² and c = 29/10. Write P(T) = (1 − αT)(1 − βT), where αβ = 2 and
α, β = (c ± √(c² − 8))/2 = 1.77016, 1.12984.

- **(iii) PROVED.**
  - Λ_P(s) := 2^s P(2^{−s}) = 2^s − c + 2^{1−s}, which is visibly invariant under s ↦ 1−s. This uses only that the
    T² coefficient equals q = 2.
  - So Λ = π^{−s/2}Γ(s/2)ζ(s)Λ_P(s) = Λ(1−s), with Q = 2/√π, λ = 1/2, μ = 0, ω = 1, real coefficients.
  - COMPUTED: |Λ(s)/Λ(1−s) − 1| ≤ 3e−30 at 3 points.
- **(i), (ii), (iv) PROVED.**
  - a(n) = 1 − c·[2|n] + 2·[4|n] is bounded (max 1.9).
  - The only pole is at s = 1 (P(1/2) = 0.05 ≠ 0).
  - Order 1.
- **(v) except ϑ: PROVED.** log F = log ζ + log(1 − α2^{−s}) + log(1 − β2^{−s}). So b is supported on prime powers,
  b(2^k) = (1 − α^k − β^k)/k, and **ϑ = log₂α = 0.82388 > 1/2**.
  - This is forced: αβ = 2 means max(|α|, |β|) ≥ √2, so ϑ ≥ 1/2 for every such factor (PROVED). This is exactly why
    ϑ < 1/2 excludes Dirichlet polynomials.
  - COMPUTED: log|b(2^k)|/log 2^k = 0.49, 0.61, 0.69 at k = 10, 20, 40, rising to 0.824 like 1 − O(log k / k).
- **(F)_cnt at θ = 0: PROVED** (Σ_{n≤x} a(n) = 0.05x + O(1); COMPUTED max deviation 1.0 to 2·10⁵).
- **(R) fails:** the coefficients of 1/P are ≍ α^k = (2^k)^{0.824} (COMPUTED log|e_40|/log 2^40 = 0.86).
- **Off-line zero (ARB).** s0 = log₂α + 2πi/log 2 = 0.8238766801660… + 9.0647202836…i.
  - 2^{s0} = α exactly.
  - Ball enclosures (160 bits) give d/ds P(2^{−s})|_{s0} = 0.25073 ± 5e−47 ≠ 0 and ζ(s0) = 1.38297 + 0.12984i ± 1e−45
    ≠ 0.
  - So F has a simple zero there.
- **Density fails (PROVED).** F has zeros at 0.82388 + 2πik/log 2 for every k, so N(0.8, T) ≥ T log 2/(2π) − 1.
- **The weak target is satisfied** (the zero set of P is exactly periodic).
- **Variant.**
  - For |c| ≤ 2√2 the factor's zeros lie on Re s = 1/2, and F satisfies RH and density but is not in S (ϑ = 1/2 exactly).
    This is the KK caveat object of §1.3.
  - The degree-2 version ζ(s)L(s, χ)P(2^{−s}), with (2, q_χ) = 1, is an S♯₂ fake with an Euler product (PROVED by the
    same computation).

### 3.3 Drop (iv), hence (i): SH, and the non-tempered pattern

F(s) = L(s+a, χ₋₄) L(s−a, χ₋₄), with a = 3/10 and χ₋₄ odd.

- **(iii) PROVED, with a standard Γ-factor.**
  - Λ = Λ_χ(s+a)Λ_χ(s−a), with Λ_χ(s) = (4/π)^{s/2}Γ((s+1)/2)L(s, χ).
  - Λ(1−s) = Λ_χ(1−s+a)Λ_χ(1−s−a) = Λ_χ(s−a)Λ_χ(s+a), since Λ_χ(1−s) = Λ_χ(s) for χ₋₄.
  - μ_j = (1 ± a)/2 ≥ 0.
  - COMPUTED: |Λ(s)/Λ(1−s) − 1| ≤ 4e−30.
- **(ii), (v) PROVED:** F is entire, and b(p^k) = χ(p)^k(p^{ka} + p^{−ka})/k, so **ϑ = a = 0.3 < 1/2**.
- **(iv) fails:** a(p) = χ(p)(p^a + p^{−a}). **(i) fails too:** absolute convergence only for σ > 1 + a.
  - (iv) ⇒ (i), so "drop (iv) but keep (i)" needs the large coefficients to be sparse. No such object is known to me;
    OPEN.
- **Off-line zero (ARB).**
  - Λ_χ(1/2 + it) is real (FE + real coefficients). Its ball values at t = 6.00 and t = 6.05 are 8.6051e−4 and
    −1.1566e−3, with imaginary parts ∋ 0.
  - So L(s, χ₋₄) has a zero 1/2 + iγ with γ ∈ (6.00, 6.05) (float: 6.0209489), and F vanishes at 0.8 + iγ.
- **Density fails (PROVED, unconditional).** Every zero ρ of L(s, χ) gives a zero ρ + a of F. By the FE symmetry
  ρ ↦ 1 − ρ̄, at least half of L's zeros up to height T (counted with multiplicity) have Re ρ ≥ 1/2. So
  N_F(1/2 + a, T) ≥ N_L(T)/2 ≫ T log T.
- **The weak target is satisfied.**
- **The pattern (FROM MEMORY).**
  - Every Ramanujan-violating L-function I know is "non-tempered" in this way. Examples: the Saito–Kurokawa spinor
    L(s, f)ζ(s+1/2)ζ(s−1/2), with zeros on Re s = 1; Eisenstein-type ζ(s+a)ζ(s−a); exceptional Maass parameters.
  - Each has a whole shifted copy of a zero set, which is incompatible with density.
- **Non-standard Γ (Re μ < 0) with χ even.**
  - Γ_ℝ(s+a)Γ_ℝ(s−a) has μ = −a/2 < 0, and L(s−a, χ)'s trivial zero puts a **forced real zero at s = a in the strip**
    (PROVED from the FE).
  - So Re μ_j ≥ 0 is the axiom that keeps "trivial" zeros out of 0 < σ < 1.
  - A fake that drops *only* Re μ ≥ 0 is OPEN: the examples I know also drop (iv).

### 3.4 Drop (iii) and (ii): TW (track B's object, re-read in the S frame)

TW(s) = ζ(s)/(ζ(s+1−ρ0)ζ(s+1−ρ̄0)), with ρ0 = 0.85 + 14.134725141734693i. Track B also defines TW_fix (primes p < 101.6 untwisted). Source: wall3/B/beurling3.md (CITED-SECOND, B
unreviewed). The checks below are mine.

- **(i), (iv) PROVED:** a = 1 ∗ μ(n)n^{ρ0−1} ∗ μ(n)n^{ρ̄0−1}, so |a(n)| ≤ d₃(n), with absolute convergence for σ > 1.
- **(v) PROVED:** b(p^k) = (1 − p^{k(ρ0−1)} − p^{k(ρ̄0−1)})/k, so ϑ = 0. The primes are the rational primes, Q-independent.
- **(R) PROVED** (|coeff of 1/TW| ≤ d₃(n)). **(F)_freq** holds at θ = 0 (S1).
- **Simple zero at ρ0 (ARB).** ζ(s+1−ρ0) has a pole at s = ρ0. The balls give ζ(ρ0) = 0.23968 + 0.03163i ≠ 0 and
  ζ(1 + 2iγ0) = 1.83674 − 0.65120i ≠ 0.
- **Density holds (PROVED, unconditional).** The zeros of TW in σ > 1/2 are those of ζ together with ρ0 and ρ̄0, so
  N_TW(σ, T) ≤ N_ζ(σ, T) + 2. Every ζ density exponent transfers.
- **(ii) fails, unconditionally (bb).** There are poles at ρ0 − 1 − 2k (k ≥ 1) from ζ's trivial zeros; they cannot be
  cancelled. The non-trivial-type poles are at ρ_ζ + ρ0 − 1, with Re < 0.85 unconditionally, and **in σ < 1/2 only UNDER
  RH for ζ**.
- **(iii) fails, rigorously (bb, ARB).** A Selberg FE with Re μ ≥ 0 maps the zero ρ0 to 1 − ρ̄0, where the Γ-factors are
  finite and non-zero. But TW(1 − ρ̄0) = 0.0875640 + 0.0706352i ± 1e−36 ≠ 0 (`[auditor's tree]/review_wall4_S/out_r2_tw_no_fe.txt`).
  My earlier "different centres" argument was heuristic only.
- **(F)_cnt** has θ = 1/(4−2β0) ∈ (0.382, 1/2) under RH; the proved range is from bb's B review. It is beyond the line
  for β0 > 0.691, and its existence is unconditional only non-constructively. At β0 = 0.85, θ = 0.435. This is consistent with S4: without the FE, the count
  error is governed by ρ0.
- **Under RH for ζ, TW is holomorphic in σ > 1/2 except at s = 1, with Lindelöf-type growth there** (1/ζ(σ′+it) ≪ t^ε
  for σ′ > 1/2 under RH; FROM MEMORY).
- **Lead's refinement (from bb's review of WALL-3 B), checked where I could.** TW has integer FREQUENCIES (support ℕ),
  an Euler product, (R), density, and an exact zero at 0.85 + 14.134725141734693i.
  - It lacks the FE and integer COEFFICIENTS (N above: real, non-integer; mixed sign for RAW TW only, ≥ 0 after B's small-prime fix).
  - "Positive weights" refers to the prime weights, after the finite correction. The Dirichlet coefficients a(n) of
    RAW TW, before B's small-prime fix, are not all positive. After the fix, a(n) ≥ 0.
  - **Uncalibrated core (bb's wording, also in wall3/gates/gate0.md):** "Under RH, the uncalibrated core shrinks to
    mechanisms using integer coefficients, a Γ-FE, or (F) at θ ≤ (3−√5)/2 ≈ 0.382, any one of them. Unconditionally
    only the slot's non-emptiness is known."
    TW calibrates only θ ∈ (0.382, 1/2), and only under RH.
  - **bb's own correction (review of this memo, item 4 and addendum).** That list is not exhaustive. Read it as **"any
    input TW_fix lacks"**, e.g.:
    - integer coefficients;
    - a Γ-FE;
    - (F) at θ ≤ 0.382;
    - a **polynomial Euler product with |α_j(p)| ≤ 1**. TW's local factor (1 − p^{ρ0−1−s})(1 − p^{ρ̄0−1−s})/(1 − p^{−s})
      has local zeros.

    a(n) ≥ 0 is withdrawn from that list, because TW_fix has it.
  - **This replaces my earlier conjunction** ("Γ-FE + integer-coeff or EP + density"). The correct calibration statement
    is a disjunction: a mechanism escapes TW_fix if it uses any one input TW_fix lacks.
  - What the other fakes add is a separate survey remark, not a calibration claim. ZP5 and EP5 refute "integer
    coefficients + Γ-FE + Ramanujan" for mechanisms that do not use density. Each examined object with a Γ-FE fails
    density.

### 3.5 FE with a Γ-ratio (non-standard Γ), plus (i), (ii), (iv) dropped: SYM (constructed here)

SYM(s) = ζ(s)/[ζ(s+1−ρ0)ζ(s+1−ρ̄0)ζ(s+ρ0−1)ζ(s+ρ̄0−1)].

- **FE (PROVED).** With Λ_ζ = π^{−s/2}Γ(s/2)ζ, the four denominator arguments are permuted by s ↦ 1−s, since
  Λ_ζ(2−s−ρ0) = Λ_ζ(s+ρ0−1). So Λ_SYM(1−s) = Λ_SYM(s).
  - COMPUTED: ≤ 4e−30.
  - The "Γ-factor" is Γ(s/2)/∏Γ((s ± (1−ρ0))/2): a ratio, of degree 1 − 4 = −3. This is not of Selberg type.
- **(v) PROVED:** ϑ = 1 − β0 = 0.15 < 1/2.
- **(iv), (i) fail:** absolute convergence only for σ > 2 − β0.
- **(ii) fails badly:** there are poles at ρ_ζ + 1 − ρ0, which lie on Re 0.65 under RH, **inside the strip**.
- **Zeros (PROVED from the poles of the denominator ζ-factors):** ρ0 and 2 − ρ0 (Re 1.15, on the abscissa of absolute
  convergence), their conjugates, and ζ's.
  - **Corrected after bb's review.** 1 − ρ0 and ρ0 − 1 are zeros of Λ_SYM, produced by the denominator Γ-ratio. They
    are not zeros of SYM: bb N gives |SYM| = 0.0544 and 0.199 there. Both points lie in σ < 1/2, so no conclusion
    changes.
  - COMPUTED: |SYM(ρ0 + ε)| = 1.912·10⁻² ε.
- **Density holds** for zeros, and **the weak target FAILS**: there are finitely many off-line zeros.
- **Comparison with Selberg zeta functions (FROM MEMORY).** They have an FE (order 2, non-standard Γ), an Euler product
  over geodesic norms (non-integer), and finitely many off-line zeros (exceptional eigenvalues). They show the same thing.
- **SYM is a weaker calibrator than TW:** any mechanism that uses holomorphy in σ > 1/2 kills it.

### 3.6 What is not covered

- **Drop (ii) alone** (allow extra poles but keep everything else): OPEN.
  - The natural candidates are quotients of S elements and ζ(s)ζ(s+iθ), which has an FE and a pole at 1 − iθ. They
    satisfy GRH-type statements (PROVED for those candidates: their zeros are zeros of S elements).
  - An off-line zero seems to need a real shift, which moves the FE centre. That is TW/SYM.
- **Drop the standard Γ only:** OPEN (§3.3).
- **Drop (iii) only, keeping (ii) on ordinary integers:** OPEN.
  - Estermann-type Euler products ∏ h(p^{−s}) have natural boundaries (FROM MEMORY).
  - Products with dilated arguments (ζ(s)L(2s, χ)) have off-line zeros only on the *left* (Re 1/4) unless Ramanujan
    and (i) are dropped (PROVED for that family: the zeros of L(2s − c) sit at Re (1/2 + c)/2, and c > 1/2 forces
    coefficients ≍ n^{c/2}).
  - DMV/BZ (Beurling) drop integers instead.

---

## 4. What carries the load

### 4.1 Load-bearing S-axioms (a survey over the §3 table, not a theorem)

Among the fakes examined here (DH, EP5, ZP, ZP5, SH, TW, SYM):

| keeps the standard FE + (ii)? | keeps density? | objects |
|---|---|---|
| yes | no | DH, EP5, EPQ2, combinations, ZP, SH |
| no | yes | TW, SYM, DMV/BZ (Beurling; continuation only to a half-plane), Selberg zeta (FROM MEMORY) |
| yes | yes, with an off-line zero | **none known** (= the missing object) |

As a general statement over S-like objects this would be essentially GRH for S; it is a survey observation, not a theorem.

- **Density does the work of (v), ϑ < 1/2 and (iv).** Among the fakes examined here (DH, EP5, ZP, ZP5, SH, TW, SYM): each fake that keeps the standard FE but drops one
  of them fails density.
- In degree 1 this is a theorem for (v) (Kaczorowski–Kulas, CITED via zbMATH: density ⇔ P·L with P on the line). For ϑ < 1/2 and (iv) it is
  PROVED here only for the families built (ZP, SH). Their offending factors contribute ≫ T zeros by construction:
  periodic zeros, or a shifted copy of a zero set.
- **Density cannot do the work of the FE** (in the calibration sense of bb's core: TW lacks the Γ-FE, integer
  coefficients and (F) at θ ≤ 0.382, under RH): TW keeps density, the Euler product over rational primes, Ramanujan, (R),
  (F)_freq and (conditionally) holomorphy and growth in σ > 1/2.
- **So, among the S axioms, the load-bearing ones for the empty step are (iii) in standard form together with (ii).**
  TW_fix keeps (i), (iv), (v) and density, and breaks exactly these two.
  - "Load-bearing" means necessary for escaping TW_fix, **not sufficient**: FE + (ii) + density with no off-line zero is
    GRH(S∩Dens)-type.
  - Outside the S axioms, the escapes are any input TW_fix lacks: integer coefficients, (F) at θ ≤ 0.382, or a
    polynomial EP with |α| ≤ 1. The table above
  is a survey over the examined objects, not a theorem. These are exactly the axioms the
  Kaczorowski–Perelli structure theory runs on (Perelli 2016 §3.2: the twist theory and the degree results need only
  (i)–(iii)).
- This is the same rigidity that excludes 0 < d < 1 and 1 < d < 2. That rigidity holds in S♯, which contains DH, so
  **on its own it says nothing about zeros**. Only combined with density does it (conjecturally) say anything (KK; KP
  2012 Remark 3).

### 4.2 Is there an S-internal reason, weaker than GRH, why the calibration object cannot exist?

- **Inside S: no, by definition (PROVED).** An F ∈ S with density and an off-line zero is a counterexample to GRH(S∩Dens).
  Any theorem forbidding it is GRH(S∩Dens), and that contains RH (§2.2(c)).
  - A structural theorem "F ∈ S + extra property P ⇒ no off-line zeros" with P satisfied by ζ is RH-strength.
  - With P not satisfied by ζ, it is irrelevant to the wall.
  - The only S-structural theorems about zeros that I found are at σ = 1 (Conjecture B ⇒ F(1+it) ≠ 0) and density
    upper bounds (§1.3). Neither restricts a single off-line zero.
- **Inside S♯: yes, one, and it is weaker than GRH.** Kaczorowski–Kulas (degree 1): density in S♯₁ ⇔ F(s+iθ) = P·L(s, χ),
  with P on the line (CITED via zbMATH).
  - If the combination already includes an S-type Euler product, KK is not needed: S4 places F in S₁, and KP I finishes
    the argument (bb).
  - Together with S4 and the S₁ classification, it gives the exact reduction of §1.4: in degree 1, the calibration object
    exists ⇔ GRH fails for some Dirichlet L-function.
  - In degree ≥ 2 the analogous reduction is CONJECTURED (KP 2012 Remark 3). It would follow from:
    - "S♯ is spanned by S with Dirichlet-polynomial coefficients" (CONJECTURED; known in degree 1, KP I via Perelli);
    - Lee–Nakamura–Pańkowski-type ≫ T off-line zeros for genuine combinations (known under strong orthogonality).
  - The reduction is S♯ ∩ Dens → S ∩ Dens. It **never** removes an off-line zero; it only certifies that the object, if
    it exists, is a genuine L-function.
- **The weak target inside S** (a counterfactual off-line zero of an F ∈ S recurs ≥ T^κ): OPEN, and not RH-equivalent.
  - It is consistent with density, which allows T^{1−c(σ−1/2)} ≫ T^κ.
  - Even "one off-line zero ⇒ infinitely many" is open for ζ (F2: "finitely many off-line zeros does not collapse to RH by
    any known route").
  - §4.3 shows that if it holds for S, it holds *because of* (ii)–(iii).

### 4.3 TW (and TW_fix) as a "no"-side calibration object for the weak target (PENDING W; bb review: SOUND, CLOSED)

**Status.** This is a valid kill for any RH programme. It is **not** an unconditional counterexample: an unconditional
proof that "TW-satisfied inputs ⇒ weak target" would disprove RH (bb). Everything here also holds for TW_fix.

**Claim (PROVED, conditional; uses only W's definitions and Theorem W1, wall4/W/weak.md §1.1–1.2).** Take r < β0 − 1/2 =
0.35 and D = {|s − ρ0| ≤ r}. Let S be W's half-strip {|σ − β0| ≤ r, t ≥ γ0 − r}, and E(T) = E_m(T) with τ ∈ [0, T], as in
W §1.1.
- **The only hypothesis: ζ(s) ≠ 0 in β0 − r ≤ σ ≤ β0 + r** (t ≥ −r). RH suffices.
- **The meromorphic Rouché step is CLOSED (bb).**
  - W1(a) is the argument principle applied to h/F, with |h/F − 1| < 1 on ∂D. So zeros − poles of h in D + iτ equals
    n_D.
  - Since D carries no pole, the number of zeros is ≥ n_D even if D + iτ held poles of TW.
  - A pole on ∂D + iτ is impossible for τ ∈ E, since the max would then be infinite.
  - So pole-freeness of S is not needed.
- **Radius.** The earlier restriction r < 1 − β0 is dropped.
  - τ ≥ 0, so the shifted discs never approach s = 1, which is excluded since t ≥ γ0 − r > 0.
  - TW has no zeros in σ ≥ 1: the Euler product, plus ζ(1+it) ≠ 0.
- **ρ0 is a simple zero** (ARB, §3.4; bb N: |TW(ρ0 + 1e−8)|/1e−8 = 0.1240590 = |ζ(ρ0)/ζ(1 + 2iγ0)|). So n_D = 1, with no
  zero on ∂D for small r.
- **Zeros in the strip.** The zeros of TW in S are the zeros of ζ with |Re − β0| ≤ r, plus ρ0. Under the hypothesis
  there are none of the first kind, so N_S(∞) = 1. (The conjugate ρ̄0 is not in S, since τ ≥ 0.)
- **Conclusion, by W's Corollary W1′(ii).** meas E(T) ≤ 2r · N_S(∞)/n_D = 2r for every T. The recurrence is bounded,
  so κ(ρ0, r) = 0 and the weak target fails at (ρ0, r).
  - The factor 2r·2 (counting ρ̄0) applies only if τ ranges over [−T, T].
  - bb's τ-sample at r = 0.1 is consistent: max|ΔTW|/m < 1 only for τ ≤ 0.04.
- **Nothing beyond W is used in this argument.** It uses W's E(T), W1(b) and W1′(ii), together with TW's zero/pole
  location and analyticity. The list of properties below is descriptive: it records what TW additionally satisfies,
  and it is not used in the proof. Its limit-law item is FROM MEMORY / CONJECTURED.

So **TW fails every power lower bound T^κ, and even "≥ 2 zeros"**, while satisfying:
- an Euler product over Q-independent rational primes with ϑ = 0;
- weights 1 − 2 p^{β0−1} cos(γ0 log p) → 1, so the prime mean square is ∼ π(x) and the Bohr–Jessen-type random model
  has an Euler-product lower tail (FROM MEMORY / CONJECTURED for the limit law; it is a weighted Euler product of ζ type);
- Ramanujan and (R) (unconditional);
- a(n) > 0 for TW_fix (bb, `r3_tw_fixed_sign`); raw TW has mixed signs;
- integer frequencies;
- density with every ζ exponent (unconditional);
- holomorphy and Lindelöf growth in σ > 1/2 (under RH).

Among the S axioms, it lacks only the standard FE and global continuation. It also lacks integer coefficients,
(F)_cnt at θ ≤ 0.382 and a polynomial EP with |α| ≤ 1.

- **This answers the PLAN W-question for one object:** "if such an object has an Euler product + (R) + density, the weak
  target is NOT a consequence of those". TW has them, over the actual integers and primes, not Beurling ones (cf. BZ).
- The RH conditioning enters only through holomorphy and growth of 1/ζ(s+1−ρ0). Track B's dichotomy (wall3/B §3.3)
  makes the existence of *some* such object unconditional, but not constructive.

---

## 5. Verdict: NO

The Selberg-class reading makes the PLAN observation precise:
1. **In the S frame the missing calibration object is a GRH counterexample (§1.4, §2.2).** With ζ-strength (F)_cnt it is
   confined to degree 1. Given KK, it is then a counterexample to GRH for a Dirichlet L-function.
2. **There is no S-internal obstruction weaker than GRH** (§4.2). The one structural theorem weaker than GRH (KK in degree
   1: density ⇔ P·L with P on the line) relocates the object; it does not exclude it.
3. **Among the S axioms, the load-bearing ones are (iii) in standard form plus (ii)** (§4.1). Without them, TW keeps every
   right-half-plane ingredient, including density, and has an isolated off-line zero. Holomorphy holds UNDER RH.
   - Calibration statement, bb's wording, as corrected by bb: under RH, a surviving mechanism must use some input TW_fix
     lacks, e.g. integer coefficients, a Γ-FE, (F) at θ ≤ (3−√5)/2 ≈ 0.382, or a polynomial EP with |α| ≤ 1.
     Unconditionally only the slot's non-emptiness is known.
   - "Load-bearing" means necessary, not sufficient.
   - The FE/density dichotomy: Among the fakes examined here (DH, EP5, ZP, ZP5, SH, TW, SYM): it holds for each of them. As a general statement over S-like objects this would be essentially GRH for S; it is a survey observation, not a theorem.

4. **Limitation.** For a mechanism using all five S axioms + density, no fake can exist unless GRH(S) fails. KT14-type
   calibration is silent there, and that silence is not evidence.
5. **Checklists (§3.0).** These are exactly-one-axiom claims with evidence: DH (v), EP5 (v), ZP/ZP5 (ϑ only; ZP5 has
   integer coefficients). SH fails two axioms, TW two, SYM four.

Proposed kill tests (numbers in the WALL-4 reserved range KT26–29; the lead assigns the final ones):

**KT26 (Selberg transport).**
- *Test.* Rewrite the mechanism's inputs in Selberg-class terms: (i)–(v), density, and any non-S input explicitly named
  (prime mean square, Λ_F ≥ 0, a(n) ≥ 0, VK, moments on the line).
  - If the only inputs are (i)–(v) + density, the mechanism proves GRH(S∩Dens). That contains GRH for L(s, Δ) and all
    Dirichlet L (§2.2(c)), so it is a bug: the mechanism must exhibit the step that fails for L(s, Δ).
  - Otherwise, each non-S input must be checked for ζ-specificity, and the mechanism must state which fake of §3 lacks
    exactly that input.
- *Calibration.* §3: DH/EP5 for (v); ZP for ϑ < 1/2; SH for (iv); TW for (ii)–(iii).
- *Kills no theorem.*
  - Density theorems for S_{≤2} (they are theorems from the S axioms, §1.3).
  - The degree classification (S♯-valid; it says nothing about zeros).
  - Bombieri–Hejhal, which is conditional on GRH for the L_j.
- *Status:* PROVED (bookkeeping, given the citations). It refutes or flags; it never certifies.

**KT27 (TW-list blindness; formerly "right-half-plane blindness").**
- *Renamed after bb's review.* The old name over-claimed: TW lacks several σ > 1/2 properties (integer coefficients,
  ζ-strength (F)_cnt, polynomial EP).
- *Test.* Consider a mechanism whose inputs all lie on this explicit list:
  - an Euler product over rational primes with bounded b(p^k), and Λ_F ≥ 0 (TW_fix);
  - a(n) ≥ 0 (TW_fix);
  - Ramanujan and (R);
  - integer frequencies;
  - N(σ, T) ≤ N_ζ(σ, T) + O(1);
  - holomorphy in σ > 1/2 \ {1} with Lindelöf-type growth;
  - a weighted-Euler-product random model.

  Such a mechanism cannot prove "an off-line zero ρ0 forces ≥ T^κ zeros in D + iτ" for any κ > 0. It cannot even prove
  "≥ 2 such zeros". TW_fix satisfies every listed input (the growth/holomorphy inputs conditional on RH for ζ; bb:
  1/ζ(σ′+it) ≪ t^ε for σ′ ≥ 0.65 under RH) and has a bounded recurrence set (§4.3).
- *Escape clause.* The mechanism must use **any input TW_fix lacks**. Examples:
  - a Γ-FE with global continuation (axioms (ii)–(iii));
  - integer coefficients;
  - (F)_cnt at θ ≤ (3−√5)/2 ≈ 0.382;
  - a polynomial Euler product with |α_j(p)| ≤ 1.

  a(n) ≥ 0 is not an escape (TW_fix has it). The list is illustrative, not exhaustive.
  - A Γ-ratio FE is not enough (SYM), and neither is an order-2 Selberg-type FE (Selberg zeta, FROM MEMORY).
  - Both of those also break holomorphy or integrality, so this part is a scope note, not a calibration.
- *Scope.*
  - KT27 is about lower bounds for recurrence (the weak target and F1's (W)).
  - It does not touch density theorems or zero-free regions near σ = 1. The P-track's chain for TW stops where KT21 says.
  - It does not touch the FE-based Hardy/Selberg/Levinson/Conrey on-line counts.
- *Relation to KT22.*
  - KT22 kills FE inputs offered *alone* at full (W) strength.
  - KT27 kills everything *except* the FE at weak strength.
  - Together they say: a surviving mechanism must use some input TW_fix lacks, jointly with a right-half-plane input. If that core input is the FE, then (among the fakes examined here: DH, EP5, ZP, ZP5, SH, TW, SYM) the mechanism must fail for DH/EP5/ZP/ZP5/SH
    through density (a survey observation).
- *Status:* PROVED, conditional on RH for ζ for TW_fix's growth inputs only. bb: SOUND-BUT-OVERSTATED; the name and
  escape clause are fixed accordingly.

**What this establishes:**
- the exact S and S♯ axioms with sources;
- the four collapse facts S1–S4;
- M is GRH(S∩Dens) by definition; the content is the inclusion S_{≤2} ⊂ Dens (plus every element whose density is
  known), which gives M ⇒ GRH(S_{≤2});
- the per-mechanism axiom table with its non-S inputs;
- three new explicit almost-S objects, two of them ARB-certified (ZP, SH; TW's zero is also ARB);
- the "keep the FE ⇒ lose density / keep density ⇒ lose the FE" table;
- TW / TW_fix as a weak-target "no"-side object with ordinary integers (a kill for any RH programme; PENDING W; bb:
  CLOSED);

**What it does not establish:**
- any statement about zeros of ζ or of any element of S;
- KK's proof (the statement is CITED via zbMATH; the paper itself is unread);
- that "S♯ ∩ Dens has no off-line zeros" in degree ≥ 2 (CONJECTURED in the literature);
- single-axiom fakes for (ii) alone, for Re μ ≥ 0 alone, or for (iii) alone with (ii) kept (OPEN);
- TW's limit law (asserted by analogy);
- the Selberg-zeta comparison (FROM MEMORY);
- the S₂ density bound beyond KP's outline.

## 6. Reproduce

```sh
cd wall4/S
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
wall2/T/venv/bin/python s1_almost_s.py > out/s1_almost_s.txt    # < 1 min; mpmath + python-flint 0.9.0
wall2/T/venv/bin/python s2_arb_boxes.py > out/s2_arb_boxes.txt    # arb_fakes certify_zero_box, callables
python3 s3_tw_coeffs.py > out/s3_tw_coeffs.txt
```

Sources are in `refs/`, as PDF with pdftotext `.txt` alongside. No Lean, no git, and no harness or Telperion file was
modified.

## Lead notes applied (2026-10-14)

Pre-change copy: `out/selberg_pre_leadnotes.md`.
1. Kill tests renumbered into the WALL-4 range: Selberg transport → **KT26**; right-half-plane blindness → **KT27**.
2. The auditor's framing is applied:
   - (1) an explicit per-object axiom checklist (§3.0), marked PROVED / NUMERICALLY CHECKED / FAILS with evidence;
   - (2) the limitation (calibration is silent for all-S mechanisms) is stated in the header and in §5.
3. Resonance (W3-R, NO) is added to the axiom audit (§2.1). It falls in KT27's scope.
4. TW refinement:
   - integer frequencies, but real non-integer coefficients, of mixed sign for RAW TW before B's small-prime fix (`s3_tw_coeffs`);
   - no Selberg FE;
   - prime weights negative at p = 23 and 53 before B's finite correction.
5. New: **ZP5**, an integer-coefficient version of ZP (the FK5 numerator times ζ). Every axiom holds except ϑ < 1/2, and
   it has an ARB zero at Re 0.79899.
6. Zero boxes for ZP, ZP5, SH and TW are certified with `certify_zero_box` on callables (TOOLS3 §5).
7. Γ-factor and archimedean questions (Re μ ≥ 0, non-standard Γ) are deferred to WALL-5 D2. The §3.3 remark on Re μ < 0
   forcing a real zero in the strip stays, as an elementary fact.

## Review applied (2026-10-14, second round: lead + track T)

Pre-change copy: `out/selberg_pre_review2.md`.
1. **Kill-test numbers confirmed by the lead:** KT23 (R) and KT24/25 (B) are taken, so this memo's tests are **KT26**
   (Selberg transport) and **KT27** (right-half-plane blindness). They were already renamed in place in the first round.
2. **TW's proved range** (bb's B review): θ = 1/(4−2β0) ∈ (0.382, 1/2) under RH, beyond the line for β0 > 0.691, and
   existence only non-constructive unconditionally. Its coefficients are real and non-integer; its FREQUENCIES are
   integers. §3.4 is updated.
3. **The uncalibrated core**, in bb's wording (§3.4): "Under RH, the uncalibrated core shrinks to mechanisms using integer
   coefficients, a Γ-FE, or (F) at θ ≤ (3−√5)/2 ≈ 0.382; unconditionally only the slot's non-emptiness is known."
4. **Track T certification** (ARB; arb_fakes, Arda main 2dfc6eeee; independent code using Hurwitz ζ for χ₋₄ and its own
   centres; `wall3/T/certs/S_almost_s.cert.json`, script `scripts/s_almost_s.py`):
   - ZP: winding-1 box, and exactly 11 zeros in [0.7, 1.5] × [1/20, 100], i.e. the factor's k = 1..11, so ζ contributes
     none there.
   - ZP5: winding-1 box at 0.79899372 + 3.90396253i.
   - SH: winding-1 box in [0.79, 0.81] × (6.02095 ± 0.01).
   - SYM: upgraded from COMPUTED to ARB, a winding-1 box at ρ0 ± 0.01, with poles excluded by certified zero-freeness of
     ζ on the three w-boxes.
   - TW prime weights: negative exactly at p ∈ {23, 53}. Arb decides every p ≤ 101; for p ≥ 102 the bound 2p^{−0.15} < 1
     applies.
5. **TW pole wording** (T's point) is corrected in §3.0 and in `s2_arb_boxes.py`: unconditionally Re < 0.85, and < 1/2
   under RH; the tiny box is pole-free because ζ has no zero near s = 1.

## Review applied (third round: lead, before bb's review)

Pre-change copy: `out/selberg_pre_review3.md`.
1. **Uncalibrated core.** bb's disjunctive wording is now used verbatim (§3.4, §5, KT27 escape clause):
   "Under RH, the uncalibrated core shrinks to mechanisms using integer coefficients, a Γ-FE, or (F) at θ ≤ (3−√5)/2 ≈ 0.382, any one of them. Unconditionally only the slot's non-emptiness is known."
   My earlier conjunction "Γ-FE + (integer coefficients or EP) + density" is replaced. The justification is in §3.4: TW
   lacks each of the three separately, so escaping it needs only one. The FE + density observation is kept only as a
   survey remark.
2. **Dichotomy scoped.** "Every fake keeping the standard FE fails density" is now a survey statement over the examined
   fakes (DH, EP5, EPQ2, ZP, ZP5, SH; TW, SYM) in §0.1, §4.1 and §5. As a general claim it would be essentially GRH for
   S, and it is not claimed.
3. **TW poles.** "Re < 1/2" is labelled UNDER RH everywhere (§0.1 table, §3.0, §3.4); unconditionally Re < 0.85.

## Review applied (fourth round: lead)

Pre-change copy: `out/selberg_pre_review4.md`.
1. Every statement of the FE/density dichotomy now carries the prefix "Among the fakes examined here (DH, EP5, ZP, ZP5, SH, TW, SYM):": §0.1 item 4, the §4.1 table and
   first bullet, the §5 verdict item 3, and the KT27 relation paragraph.
2. Added after the §0.1 and §4.1 statements: "As a general statement over S-like objects this would be essentially GRH for S; it is a survey observation, not a theorem."
3. "Exactly one off-line zero pair" for TW is now labelled UNDER RH for ζ.
4. TW as a "no"-side weak-target object is now marked **PENDING W** (§0.1, §4.3 heading, "What this establishes"). It is
   S's own claim. W's `weak.md` §2 lists only Z_{Γ_n} and BZ and does not assess TW.

## Review applied (fifth round: lead)

Pre-change copy: `out/selberg_pre_review5.md`.
- (a) TW's "exactly one off-line zero pair" is labelled UNDER RH for ζ (§0.1 item 4; this was already done in round 4,
  and is re-confirmed).
- (b) The "no"-side weak-target claim is marked **PENDING W / bb review** in §0.1 item 4, in the §4.3 heading and in
  "What this establishes". §4.3 is rewritten to use only W's definitions (E(T), the strip S, n_D) and W's Theorem
  W1(b) / Corollary W1′(ii), with each hypothesis checked: analyticity on S under RH, s = 1 ∉ S, n_D = 1, and
  N_S(∞) = 1 under RH. The radius condition is now r < min(β0 − 1/2, 1 − β0), as in W. The descriptive property list is
  marked as not used in the argument.

## Review applied (sixth round: lead)

Pre-change copy: `out/selberg_pre_review6.md`.
- Every citation of TW's coefficient signs ("1170 negative", "min −7.51", "mixed sign") is now labelled **RAW TW, before
  track B's small-prime fix**: §3.0 table, §3.0 claims, §3.4 (two places) and the round-1 log.
- The reason, from the lead and checked by the lead: the raw local factor is (1 − α_p z)(1 − ᾱ_p z)/(1 − z), with
  α_p = p^{ρ0−1}. So c_1 = 1 − 2 Re α_p and c_k = |1 − α_p|² ≥ 0 for k ≥ 2.
  - The negative a(n) are exactly the n divisible to the first power by an odd number of p ∈ {23, 53}. That count is
    1170 for n ≤ 2·10⁴, matching `s3_tw_coeffs`.
  - B's fixed TW has a(n) ≥ 0.
- The §3.0 axiom-table entry now reads: mixed sign for raw TW, ≥ 0 after the fix.

## Review applied (bb referee)

Source: `[auditor's tree]/review_wall4_S/REVIEW_wall4_S_2026-10-14.md` and its addendum, judging round 5 (MD5 3ccedf7f…),
relayed by the lead. Pre-change copy: `out/selberg_pre_bbreview.md`. The main conclusions hold; §4.3 is CLOSED.

**WRONG items, fixed.**
- (1d) "S₁ = {ζ, L(s+iθ, χ)} holds for S♯" was false. Only the degree gaps transfer; S♯₀ = Dirichlet polynomials with
  FE, and S♯₁ = Σ P_χ L(s+iθ, χ) ∋ DH. Fixed in §0.1 item 1 and the §1.3 row.
- (3) SYM's zero list: 1 − ρ0 and ρ0 − 1 are removed. They are zeros of Λ_SYM coming from the Γ-ratio (|SYM| = 0.054
  and 0.199 there).

**Overstated items, fixed.**
- (1b) "Open for d ≥ 3" now applies to the class S_d, not element-wise. M also gives GRH for products of degree ≤ 2
  elements and for ζ_K with K abelian (§2.2(c)).
- (2) §2.2(a) is relabelled a DEFINITION; the content is the inclusion (c). §0.1 item 3 is reworded. The claim that no
  WALL mechanism uses exactly the S axioms is labelled a bookkeeping reading.
- (4) "Load-bearing" is restricted to S-axioms and defined as necessary for escaping TW_fix, not sufficient (§0, §0.1,
  §4.1, §5).
- KT27 is renamed "TW-list blindness" (formerly "right-half-plane blindness"). Its escape clause is now "any input TW_fix
  lacks", e.g. a Γ-FE, integer coefficients, (F) at θ ≤ 0.382, or a polynomial EP with |α| ≤ 1. a(n) ≥ 0 is withdrawn
  (TW_fix has it) and added to the input list.

**Resonance GAP (2), resolved.**
- §2.1 now names TW_fix (primes p < 101.6 untwisted; bb: min a(n) = 0.0075, a(n) > 0 for all n) as the calibrator for
  R's a(n) ≥ 0 input.
- γ0 = 14.134725141734693 is quoted wherever bad primes or counts appear. With γ0 = 14.13, p = 53 is not bad and the
  count is 832.

**Unscoped survey statements, fixed.** §0's (S-c) outcome and the §4.1 heading.

**§4.3, CLOSED and restated.**
- The hypothesis is ζ ≠ 0 in |σ − β0| ≤ r; RH suffices.
- W1(a) is the meromorphic Rouché step, so poles in S are harmless.
- With τ ≥ 0, r < 0.35 suffices; the r < 1 − β0 restriction is dropped. The factor 2r·2 applies only for τ ∈ [−T, T].
- It is labelled "valid kill for any RH programme, not an unconditional counterexample". "PENDING bb" is removed;
  "PENDING W" stays.

**Labels.**
- Kaczorowski–Kulas is CITED (zbMATH Zbl 1124.11042, DOI 10.1007/s00605-006-0412-x), with its exact iff statement: P is
  on the line. The header, §0, §1.3, §4.1, §4.2 and §5 are reworded from "density ⇒ Euler product".
- σ_c ≥ 1/2 − 1/(2d) is attributed to KP VI Cor. 3 (Acta Arith. 116, 2005), not to KP 2016. The pole case is closed
  by bb's twist argument (AI, unaudited).
- Selberg 1992 Conj. B is stated with O(1) (zbMATH Zbl 0787.11037). Conrey–Ghosh is CITED via zbMATH (Zbl 0796.11037).
- S2's wording: Lemma 1 uses (iv) and multiplicativity; ϑ < 1/2 only makes the discarded factors harmless. bb's
  reconstruction is noted.
- TW's (iii) failure is now rigorous: ARB TW(1 − ρ̄0) = 0.087564 + 0.070635i ≠ 0. Its (ii) failure needs no RH: the
  poles at ρ0 − 1 − 2k cannot be cancelled. Both are in §3.0 and §3.4.

- (lead, cosmetic per bb) l.292 attribution reworded: "argument by bb's referee; AI, not independently audited". SYM zero list re-grepped: no remaining 1−ρ0 / ρ0−1 zero claims (l.133/567/570 are definitions).

## T certification applied (track T, T_REQUEST answered)

- All four requested boxes are ACCEPTED: ZP, ZP5, SH and TW each have winding 1, at 128 bits with a recheck at 192.
  T used independent callables (Hurwitz-zeta χ₋₄, its own factor code, full-precision γ0). Cert:
  `wall3/T/certs/S_request_boxes.cert.json` (script `scripts/s_request_boxes.py`).
- **Pole exclusion for TW is now ARB.** ζ is zero-free on [0.99, 1.01]×[−0.01, 0.01] (with the pole at 1 acknowledged)
  and on [0.99, 1.01]×[28.259, 28.280]. ZP and ZP5 have poles only at s = 1, and SH is entire.
- |a_TW(n)| ≤ d₃(n) is PROVED for all n (elementary), not ARB. The float max 1.0 is the equality at n = 1.
