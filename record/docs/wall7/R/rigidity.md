# WALL-7 / R: degree rigidity. The theorem-level shape of the uncalibrated core P*

2026-10-15. Track R of WALL-7 (lead: session e4, "Riemann researcher"; auditor: bb, through the lead).
AI work by one agent, same-session, **unreviewed**. **conjecture1_proved = False. Nothing here is progress on RH.**
No Lean, no git, no edits outside `wall7/R/`. One illustrative script (`out/r1_lambda_weights.py`).

Labels: **PROVED** (argued here, elementary; same-session, unaudited); **COMPUTED** (script named); **CITED-READ** (read
in the file named in `refs/`, with line numbers of the `.txt`); **CITED-SECOND** (the statement was read verbatim in a
named secondary source; the primary was not accessed); **CITED-ABS** (abstract or metadata only); **FROM MEMORY**.
`SOURCES.md` lists every paper with how it was accessed. Two primaries I wanted were bot-walled (Kaczorowski–Perelli
1999, Acta Math.; Goldfeld 1985, Bull. AMS): their theorems are quoted from the authors' own later restatements or from
read secondary sources, and labelled accordingly.

Notation. S = Selberg class, S♯ = extended Selberg class (axioms (i)–(iii) only), S_d and S♯_d the degree-d parts,
m_F the pole order at s = 1, q_F the conductor, θ_F the shift. Λ_F(n) are the von Mangoldt coefficients of −F'/F.
The fakes are those of `wall6/Q1/dictionary.md` (DH, EP5, EPQ2, TW, G, N8, ζ_A) plus BDR-deletion
(`wall5/D1/frontier.md` §D.4) and PT2 (`wall5/D1/position_twist.md`). Kill tests KT53 and KT54 are numbered as assigned
in `../PLAN.md`.

---

## 0. The short version

**Verdict.** The wall P* is a theorem-shaped wall, not a failure of fake-building. In degree 1 the calibration set is
EMPTY BY THEOREM (Kaczorowski–Perelli 1999, CITED-SECOND; Soundararajan's full proof CITED-READ). In every degree it is empty as far as anyone knows: in degree 2 it could be non-empty only through a
GRH-violating zero of some L(s, χ_D) (the second factor of ζ_K), of which the Landau–Siegel zero is the one the classical
zero-free region cannot exclude and nobody can exhibit, or through an unknown polar element of S₂ (S₂ is not classified;
such an element would refute Kaczorowski–Perelli's conjecture). "Siegel zero" (a real zero of L(s, χ_D) near 1, never
of ζ) and "off-line zero" (any GRH violation) are kept apart throughout.

1. **P* ⊂ S, and P* = {F ∈ S : m_F = 1 and Λ_F(p^k) ∈ ℤ_{≥0}·log p for all p, k}** (§1, PROVED under the reading
   stated there). **The growth condition comes first (bb):** membership in S needs axiom (v)'s bound b(n) ≪ n^ϑ with
   ϑ < 1/2 on the coefficients of log F, which P* does not state; non-negativity of the local data plus Ramanujan supply
   it, since a(p^k) ≥ b(p^k) = m_{p,k}/k ≥ 0 gives b(p^k) ≪ p^{kε}. Only then do the Kaczorowski–Perelli theorems apply.
   P* is stronger than S in the local data (S allows complex b(n); P* needs non-negative integers) and in the pole order
   (exactly one simple pole). It is strictly smaller than "S with a pole": ζ(s)L(s, χ) with χ complex is in S with a
   simple pole but not in P*.
2. **Degree 1: P* ∩ S₁ = {ζ}, by theorem (Kaczorowski–Perelli 1999, CITED-SECOND).** S₁ = {ζ(s), L(s + iθ, χ): χ primitive, θ ∈ ℝ} (Kaczorowski–Perelli 1999;
   read as Perelli 2016 Thm 3.6, KP VII p. 1398 and Soundararajan 2003, all CITED-READ; the Acta paper itself
   CITED-SECOND). Perelli, verbatim: "in particular, if F(s) has a pole at s = 1 then F(s) = ζ(s)". So no object with
   an off-line zero satisfies P* in degree 1, because the only object satisfying P* in degree 1 is ζ. Hamburger 1921 is
   the conductor-1 case (ζ's functional equation alone forces F = cζ), and its S♯ form "d_F = q_F = 1 ⇒ F = cζ" is
   proved in Perelli §3.3 (CITED-READ). Degree 0 is excluded by the pole: S₀ = {1}, S♯₀ = Dirichlet polynomials, both
   entire. **Read as rigidity statements** (the contrarian's frame), Hamburger and the degree-1 classification are
   theorems about what shares ζ's functional equation and Dirichlet-series shape; they say that every fake must break
   the functional equation (with its analytic continuation, (ii)–(iii)) or the Euler product (with Ramanujan, (iv)–(v)):
   DH keeps an FE at conductor 5 and breaks multiplicativity; EP5/EPQ2 keep an FE at conductor 20 and break
   multiplicativity; TW keeps the Euler product and breaks the FE and the continuation; G keeps both an FE and an Euler
   product and breaks the single pole and Ramanujan; the Beurling fakes break the Dirichlet-series shape itself (§2.3).
3. **1 < d < 2 is empty in S♯** (KP VII, Annals 2011, CITED-READ: "Theorem. S♯_d = ∅ for 1 < d < 2"). For polar F,
   which is the P* case, this was already KP V (2002), as KP VII's introduction says (CITED-READ). 0 < d < 1 is empty
   too (Richert, Bochner, Conrey–Ghosh; CITED-READ in Perelli Thm 3.5 and KP VII p. 1398).
4. **Degree 2: S₂ is NOT classified** (Kaczorowski–Perelli's conjecture that it consists of the L-functions of
   holomorphic and non-holomorphic eigenforms is open; KP 2022: degree 2 "appears at present to be out of reach in its
   full generality", CITED-READ). **What is known:** conductor 1 only. F ∈ S₂ with q_F = 1 and a pole ⇒ F = ζ² (KP 2012
   Thm 4, CITED-READ), and the full S♯₂, q = 1 description (KP, Adv. Math. 2022: level-1 holomorphic cusp forms, ζ²,
   level-1 Maass forms; CITED-READ). **The polar degree-2 elements of S we can name are ζ(s)L(s + iθ, χ)**, including ζ²
   and the quadratic ζ_K = ζ·L(s, χ_D); **Lemma R1 (PROVED, elementary; COMPUTED illustration)** sorts them by P*'s first
   clause: ζ(s)L(s + iθ, χ) has non-negative integer local data iff θ = 0 and χ is real, i.e. iff it is a quadratic ζ_K
   (ζ² fails the simple pole; L(χ₁)L(χ₂) and cuspidal GL₂ L-functions are entire). Under Selberg's Conjecture B ("every
   pole comes from ζ", Dixit Lemma 5.6, CITED-READ) these are all the polar elements of S₂. **Candidate off-line zeros**
   of such an object: any GRH-violating zero of L(s + iθ, χ) (or of ζ), complex or real, anywhere in the strip. The
   exceptional (Siegel) zero is the real zero near 1 of L(s, χ_D) that survives the classical zero-free region; it is
   the one with a theory attached and the one Conrey–Iwaniec exclude (track W). Numerical status (all CITED-READ): RH to
   height 3·10¹² (Platt–Trudgian); GRH for every primitive χ mod q ≤ 400000 to height ≈ 10⁸/q (Platt 2016); no real
   zero of L(s, χ) for odd real χ with q ≤ 3·10⁸ (Watkins 2004); no zero in [1 − 1/(5 log q), 1] for quadratic χ with
   q ≤ 10¹⁰ (Lu–Zaman–Zhao, Feb 2026 preprint). No exceptional zero has ever been found, the conjecture that none exists
   "has remained open for over a century" (Lu–Zaman–Zhao), and no off-line zero of any Dirichlet L-function is known at
   any real part. **So P* has NO known calibration object in any degree, and in degree 1 none can exist (KP 1999, CITED-SECOND).**
5. **S♯ is zero-blind.** S♯₁ is completely classified (KP 1999 Thm 2, read in G. Zaghloul's 2019 restatement, arXiv 1903.06145):
   F(s) = Σ_{χ ∈ X(q,ξ)} P_χ(s + iθ) L(s + iθ, χ*), P_χ Dirichlet polynomials. DH is such a function (q = 5, two
   constant P_χ) and has ARB-certified off-line zeros. Kaczorowski–Kulas 2007 (CITED-READ via the zbMATH review): inside
   S♯₁, density N_F(σ, T) = o(T) holds iff F(s + iθ) = P(s)L(s, χ) with P on the line, and every genuine combination
   has ≫ T off-line zeros in every strip. Hence every FE-rigidity statement valid throughout S♯ (the standard, linear
   and nonlinear twist theory, the degree gaps, Hamburger's general form, the structure theorems for S♯₀, S♯₁ and
   S♯₂ with q = 1) is satisfied by DH and carries no zero information. That is KT54, and KK's second result makes it a
   theorem rather than an observation: every non-degenerate combination of degree-1 S♯ elements, not only DH, has
   infinitely many off-line zeros, so S♯-rigidity is maximally zero-blind (§2.4, §7).
6. **Kill tests** (§7). **KT53** (degree / Siegel test): run the mechanism on ζ_K, K quadratic; it must break at a named
   step that uses d = 1, or else it proves GRH for L(s, χ_D), in particular no Siegel zero, and that claim is checked
   against Siegel / Landau–Page / Deuring–Heilbronn / Goldfeld–Gross–Zagier / Iwaniec–Sarnak / Granville–Stark. The
   hypothesis scope is binding: the wall's "under QRH(0.6)" is a hypothesis on ζ, the base object of every fake, and a
   mechanism may assume it for ζ only, never for ζ_K (a Siegel zero sits at Re s = 1 − c/log|D| > 0.6 and would be
   excluded by hypothesis, making the test vacuous). "Passes the calibration set" is used in PLAN.md's operational sense.
   **KT54** (rigidity blindness): every input valid in S♯ holds for DH; separating ζ from DH must use the Euler product or
   the pole, nothing from the functional equation; the mechanism must name what it uses beyond S♯ and where.
7. **Consequence** (§8, one paragraph): the fakes method, the programme's primary tool, provably cannot reach P* in
   degree 1, and in higher degree it could reach P* only through a GRH-violating zero of some L(s, χ_D), of which the
   Siegel zero is the one the classical theory cannot exclude. Any proof of RH from P* is either a proof about ζ alone,
   or a proof of GRH for the whole class P* ⊇ {ζ_K : all K}, and the second would in particular prove GRH for every
   quadratic L(s, χ_D) and so settle the Siegel-zero problem.

---

## 1. P* against the axioms of S

### 1.1 The axioms (CITED-READ: KP VII p. 1397–98 `kp7_annals2011.txt` l.50–62; Perelli 2016 §3.1; Soundararajan p. 1 `sound_deg1_math0306300.txt` l.9–30; KP 2022 §2.1 `kp_deg2cond1_2009.12329.txt` l.160–181)

F(s) = Σ a(n)n^{−s}, with:
- **(i)** absolute convergence for σ > 1;
- **(ii)** (s − 1)^m F(s) entire of finite order for some integer m ≥ 0;
- **(iii)** Φ(s) = Q^s ∏_{j=1}^r Γ(λ_j s + μ_j) F(s) = ω Φ̄(1 − s), with r ≥ 0, Q > 0, λ_j > 0, Re μ_j ≥ 0, |ω| = 1,
  where Φ̄(s) = conj Φ(s̄);
- **(iv)** a(n) ≪ n^ε;
- **(v)** log F(s) = Σ b(n)n^{−s} with b(n) = 0 unless n = p^m, m ≥ 1, and b(n) ≪ n^ϑ for some ϑ < 1/2.

S♯ = the non-zero F satisfying (i)–(iii) (KP VII l.63–64, verbatim: "S♯ denotes the extended Selberg class, consisting
of the nonzero functions satisfying only axioms i), ii) and iii)"). Invariants (l.65–72): d_F = 2Σλ_j,
q_F = (2π)^{d_F} Q² ∏λ_j^{2λ_j}, θ_F = 2 Im Σ(μ_j − 1/2). Soundararajan states (i)+(iv) as his Axiom 1 with a(1) = 1,
and (v) as "log F(s) = Σ b(n)Λ(n)/(n^s log n), b(n) ≪ n^ϑ for some ϑ < 1/2" (l.28–30), which is the same axiom with
b(p^m)·log p/m in place of b(p^m).

### 1.2 The clauses of P* (`../PLAN.md` l.12–13; `wall6/Q1/dictionary.md` §4.2 "What P* says")

- **(P1)** Euler product over the rational primes with non-negative integer local data: Λ_F(p^k) = m_{p,k} log p,
  m_{p,k} ∈ ℤ_{≥0}, i.e. −F'/F(s) = Σ_{p,k} m_{p,k} log p · p^{−ks} for σ > 1.
- **(P2)** Γ-type functional equation of positive degree. I read this as (iii) with r ≥ 1 and Re μ_j ≥ 0, i.e. a
  Selberg-type FE. (The dictionary's P* says "Γ-FE of positive degree"; Re μ_j ≥ 0 is needed for the classification
  theorems below, and ζ_K satisfies it. If a mechanism wants Re μ_j < 0, WALL-4 S §3.3 shows that this puts a forced
  real zero in the strip, so it is not a P*-type hypothesis anyway.)
- **(P3)** a simple pole at s = 1 and no other singularity: m_F = 1, and (s − 1)F entire. I read "no other singularity"
  with the finite-order requirement of (ii), as the dictionary intends ("F has a Γ-FE of Selberg type (degree d) and
  finite order", Prop 1 of Q1).
- **(P4)** Ramanujan: a(n) ≪ n^ε.

### 1.3 P* = {F ∈ S : m_F = 1, Λ_F(p^k) ∈ ℤ_{≥0} log p} (PROVED, elementary, under the reading of §1.2)

*Each S axiom from P\*. The growth condition first (bb's point, binding): axiom (v) requires b(n) ≪ n^ϑ for some
ϑ < 1/2, and P* does not state any such bound; it has to be derived before the Kaczorowski–Perelli theorems can be
invoked.*
- (v): from (P1), log F = Σ_{p,k} m_{p,k} p^{−ks}/k, so b(p^k) = m_{p,k}/k ≥ 0 and b is supported on prime powers.
  The bound: the local factor F_p(s) = exp(Σ_k m_{p,k} T^k/k), T = p^{−s}, has non-negative coefficients, and the
  coefficient of T^k is ≥ m_{p,k}/k (the single-term contribution; all other contributions are ≥ 0). Hence
  0 ≤ b(p^k) = m_{p,k}/k ≤ a(p^k) ≪ p^{kε} by (P4), i.e. b(p^k) ≪ (p^k)^ε. So (v) holds with every ϑ > 0. **This is
  the step that puts P* inside S**; without non-negativity it fails (G has non-negative integer local data but no
  Ramanujan, and m_{3,k} ≍ 3^k; a signed integer comb could have large cancelling local data with small a(p^k)).
- (iv) is (P4). (i) follows from (iv): Σ|a(n)|n^{−σ} ≪ Σ n^{ε−σ} < ∞ for σ > 1.
- (ii) with m = 1 is (P3). (iii) is (P2).
- a(1) = 1: automatic for an Euler product.
Hence P* ⊂ S, and the structure theorems of §§2–4 apply to every element of P*.

*Each P\* clause from "F ∈ S, m_F = 1, Λ_F(p^k) ∈ ℤ_{≥0} log p".* Immediate: (P1) is the integrality hypothesis, (P2)
is (iii) with d_F > 0 (d_F = 0 forces F ≡ 1 in S, Perelli Thm 3.4, which has no pole), (P3) is m_F = 1, (P4) is (iv). ∎

*Where P\* is stronger than S.* (a) The local data: S allows arbitrary complex b(n) with b(n) ≪ n^ϑ; P* needs
b(p^k)·k ∈ ℤ_{≥0}. Example: L(s, χ) for complex χ, and ζ(s)L(s, χ) for complex χ (which has a simple pole), are in S
and not in P*. (b) The pole: S allows m_F = 0 (entire) or any m_F; P* needs m_F = 1. (c) P* implies ϑ = 0+ in (v)
by the argument above, where S only asks ϑ < 1/2; this is where Ramanujan does work in P* (cf. G, which has
non-negative integer local data and fails Ramanujan with m_{3,k} ≍ 3^k, dictionary §4.2).

*Where P\* is weaker than nothing.* (P1) does not force integer Dirichlet coefficients: exp(Σ m_k T^k/k) has integer
coefficients iff m_k = Σ_{d|k} d n_d with n_d ∈ ℤ_{≥0} (then F_p = ∏_d (1 − T^d)^{−n_d}); e.g. m_1 = 1, m_k = 0
(k ≥ 2) gives coefficients 1/k!. P* objects have non-negative rational coefficients. Every ζ_K has integer ones. This
distinction plays no role below (S does not ask for integer coefficients either).

*Every ζ_K is in P\** (dictionary §4.2, PROVED there; restated): Λ_{ζ_K}(p^k) = log p · Σ_{𝔭 | p, f_𝔭 | k} f_𝔭 ∈ ℤ_{≥0}
log p, ζ_K has a simple pole at 1, the standard Γ-FE of degree [K:ℚ] with Re μ_j ≥ 0, and a(n) = #{ideals of norm n}
≪ n^ε.

*Shift.* A polar F ∈ S♯ has θ_F = 0 (KP 2012 Lemma 4.1 "θ_F = 0 if m_F > 0", `kp2012_1207.2312.txt` l.1722–1726, for
S♯₂ with q = 1; in general because the pole at s = 1 must be reflected to a pole at s = 0 of F̄, which is impossible
unless the shift vanishes: KP 2025 l.44–46 "if F has a pole at s = 1 then already θ_F = 0", CITED-READ). So P* objects
are unshifted. This is used in §2: the shifted L(s + iθ, χ) never has a pole at 1.

---

## 2. Degree 1: the calibration set is empty by theorem (Kaczorowski–Perelli 1999, CITED-SECOND)

### 2.1 Hamburger's theorem (conductor 1)

**Theorem 2.1 (Hamburger 1921), verbatim from Perelli 2016 (`perelli2016_1605.02354.txt` l.456–462; CITED-READ there;
Hamburger's Math. Z. paper CITED-SECOND).**
> "Let F(s) be a Dirichlet series, absolutely convergent for σ > 1, such that (s − 1)^m F(s) is entire of finite order
> for some integer m. Moreover, suppose that F(s) satisfies the functional equation
> π^{−s/2} Γ(s/2) F(s) = π^{−(1−s)/2} Γ((1−s)/2) F(1 − s). (16) Then F(s) = cζ(s) for some c ∈ ℂ."

Perelli adds (l.463–477): "Hamburger's theorem essentially asserts that the Riemann zeta function is characterized by its
functional equation inside a rather large class of Dirichlet series", "the dimension of the space W is 1 in this case",
and "(a slightly more general version of) the following result" was what Hamburger proved (the version with two
different Dirichlet series on the two sides, Titchmarsh §2.13: FROM MEMORY).

**General form (Perelli §3.3, l.1082–1096, CITED-READ).** "if a function F(s) from the extended Selberg class S♯ has
degree and conductor 1, then F(s) = cζ(s) for some constant c." Perelli proves this in six lines from the standard
twist: Spec(F) = ℕ and all residues equal, by 1-periodicity in α of the linear twist. "Moreover, if F(s) is an Euler
product, then necessarily c = 1."

*What it says about the wall.* Hamburger's hypothesis class is "ordinary Dirichlet series + (ii) + ζ's FE" (no Euler
product, no positivity, no integrality). Its conclusion is identification, not zero location: it says the conductor-1,
degree-1 slot of S♯ is one-dimensional, so a calibrating fake of conductor 1 and degree 1 cannot exist, whatever its
zeros. The fakes evade it by conductor (DH: q = 5; G: q_F = 9) or degree (EP5, EPQ2: d = 2), not by zeros. As a
rigidity statement it reads: whatever shares ζ's functional equation and Dirichlet-series shape IS ζ; so a fake must
break the functional equation (or its continuation), or, once the conductor is freed, the Euler product (§2.3).

### 2.2 Degree 0 and 0 < d < 1

**Theorem 3.4 (Conrey–Ghosh), Perelli l.1050, verbatim:** "The only function in S of degree 0 is the constant 1."
**Theorem 3.5 (Richert, Bochner, Conrey–Ghosh), l.1056–57:** "There are no functions F ∈ S with 0 < d_F < 1."
Perelli (l.1058–1064) gives the one-line standard-twist proof: for α ∈ Spec(F) the twist has a simple pole on
σ = (d_F + 1)/(2d_F) > 1, impossible in the half-plane of absolute convergence. KP VII (l.82–84): "Richert [16], Bochner
[2] and Conrey-Ghosh [4] independently proved that S_d = ∅ for 0 < d < 1, and Conrey-Ghosh [4] proved that S₀ = {1}";
and (l.88–91) "the degree conjecture is expected to hold in the more general framework of S♯, and in fact the
nonexistence results for d ∈ (0, 1) ∪ (1, 5/3) are proved in such a framework."

**S♯₀ (KP 1999 Thm 1, read in Zaghloul 2019 `zaghloul2019_lineartwist_1903.06145.txt` l.54–66):** "Let F ∈ S♯₀. Then q ∈ ℕ ... F(s)
is a Dirichlet polynomial of the form F(s) = Σ_{n|q} a(n)/n^s", with "V♯₀(q, ω) = S♯₀(q, ω) ∪ {0} a real vector space of
dimension d(q) = Σ_{d|q} 1", and a(n) = (ω/√q) n a(q/n).

*For P\*:* Dirichlet polynomials are entire, so degree 0 is excluded from P* by (P3) alone (PROVED, trivial). This is the
place where the dictionary's FF fake and WALL-5 D2's Theorem A live (degree 0, lattice support); P* never meets them.

### 2.3 Degree 1 in S: S₁ = {ζ(s), L(s + iθ, χ)}

**Theorem 3.6 (Kaczorowski–Perelli 1999), Perelli l.1070–1071, verbatim:** "Suppose that F ∈ S has d_F = 1. Then
F(s) = L(s + iθ, χ) for some primitive Dirichlet character χ and θ ∈ ℝ." Perelli continues (l.1072–1073): "Theorem 3.6
therefore shows that the general converse conjecture holds true for degree 1; **in particular, if F(s) has a pole at s = 1
then F(s) = ζ(s)**."

**The same, in the authors' words (KP VII l.84–86, CITED-READ):** "in [7] we showed that S₁ consists of the Riemann zeta
function ζ(s) and the shifted Dirichlet L-functions L(s + iτ, χ) with τ ∈ ℝ and χ primitive".

**Soundararajan's version (`sound_deg1_math0306300.txt` l.52–55, CITED-READ; the whole 5-page proof was read):**
> "Theorem. Suppose F satisfies Axioms 1 to 3 and that the degree of F is 1. Then there exists a positive integer q and a
> real number A such that a(n)n^{−iA} is periodic (mod q). If in addition F satisfies Axiom 4 then there is a primitive
> Dirichlet character χ′ (mod q′) such that F(s) = L(s + iA, χ′)."

He remarks (l.56–58) "Kaczorowski and Perelli obtain their results without assuming the hypothesis a(n) ≪ n^ε." The
proof's shape matters for KT54: the first half (periodicity of a(n)n^{−iA} mod q = πCQ²) uses only Axioms 1–3, i.e.
S♯-data (a smoothed mean of F on the line, the FE, Stirling, and the 1-periodicity of the exponential sum
Σ a(n)e(−nα)); only the second half (periodic + multiplicative ⇒ χ(n), then a Hadamard argument with the ratio
H = Φ_F/Φ_L entire and zero-free because ϑ < 1/2) uses the Euler product. Nothing in either half looks at a single zero.

**Corollary R0 (PROVED from Thm 3.6, i.e. Kaczorowski–Perelli 1999, CITED-SECOND, with Soundararajan's full proof CITED-READ, and §1.3).** P* ∩ S₁ = {ζ}. *Proof.* F ∈ P* ∩ S₁ has a pole, so by Thm 3.6 F = ζ.
Conversely ζ ∈ P*. ∎ (One can also see it without the pole clause: L(s + iθ, χ) has Λ-weights χ(p)^k p^{−ikθ} log p,
which are non-negative integers for all p, k only for χ trivial and θ = 0, by the argument of Lemma R1 below.)

*What it says about the wall.* In degree 1 the calibration set {F ∈ P* : F has an off-line zero} is empty **as a
theorem** (Kaczorowski–Perelli 1999, CITED-SECOND): its only candidate member is ζ, and "ζ has an off-line zero" is ¬RH. The programme's inability to build a
degree-1 P* fake is not a gap in construction skill. No construction can succeed, by Kaczorowski–Perelli 1999 (CITED-SECOND). Equivalently:
a degree-1 mechanism that uses P* uses hypotheses that single out ζ, so its calibration set is empty and KT26's silence
is absolute there.

*Relative strength of the clauses in degree 1.* Thm 3.6 does not need (P1)'s integrality or positivity, nor the pole:
(i)–(v) alone give S₁ = {ζ, L(s + iθ, χ)}. So in degree 1 the four P* clauses are redundant with "S with a pole":
P* ∩ S₁ = S₁^{pole} = {ζ}. The integrality clause starts to matter only in degree 2 (Lemma R1).

*Hamburger and Thm 3.6 as rigidity statements (the contrarian's frame, adopted).* Both are theorems about what shares
ζ's functional equation and Dirichlet-series shape. Read on the zoo they say: **every fake must break the functional
equation or the Euler product**, more precisely one of {(ii) continuation, (iii) FE} or one of {(iv) Ramanujan, (v)
Euler product with ϑ < 1/2}:
- DH keeps an FE (conductor 5, Γ_ℝ(s + 1)) and breaks multiplicativity ((v)); EP5 and EPQ2 keep an FE (conductor 20,
  Γ_ℂ(s)) and break multiplicativity;
- TW keeps the Euler product (ϑ = 0) and Ramanujan and breaks the FE ((iii), ARB) and the continuation ((ii));
- G keeps an FE (Γ_ℝ, q_F = 9) and an Euler product with positive integer local data and breaks the continuation ((ii):
  pole rows, double pole) and Ramanujan ((iv));
- N8, ζ_A, BDR-deletion and PT2 break the Dirichlet-series shape over ℕ or the FE ((i)/(iii)), so Hamburger and KP
  never see them.
No fake breaks only the location of a zero. That is the content of "the calibration set is empty by theorem" in
rigidity language (Kaczorowski–Perelli 1999, CITED-SECOND).

### 2.4 Degree 1 in S♯: the Davenport–Heilbronn slot

**Theorem 2 (KP 1999), read in G. Zaghloul's restatement (*On the linear twist of degree 1 functions in the extended Selberg class*, arXiv 1903.06145 (2019), `zaghloul2019_lineartwist_1903.06145.txt` l.98–121, which cites it as [6, Theorems 1 and 2]); KP 1999 itself CITED-SECOND, the restatement CITED-READ:**
> "(i) Let F ∈ S♯₁. Then q ∈ ℕ, η ∈ {−1, 0} and the triple (q, ξ, ω*) is an invariant. Moreover, S♯₁ is the disjoint union
> of the subclasses S♯₁(q, ξ, ω*), with q ∈ ℕ, η ∈ {−1, 0}, θ ∈ ℝ and |ω*| = 1.
> (ii) Let F ∈ S♯₁(q, ξ, ω*) ... Then, F(s) can be uniquely written as F(s) = Σ_{χ ∈ X(q,ξ)} P_χ(s + iθ) L(s + iθ, χ*),
> (1.3) where P_χ is a Dirichlet polynomial in S♯₀(q/f_χ, ω* ω̄_{χ*}) and L(s, χ*) the Dirichlet L-function associated
> to the primitive character χ*.
> (iii) If a(n) is the n-th Dirichlet coefficient of F ∈ S♯₁, then ã(n) = a(n)n^{iθ} is periodic of period q.
> (iv) V♯₁(q, ξ, ω*) = S♯₁(q, ξ, ω*) ∪ {0} is a real vector space of dimension q/2 if ξ = −1, (2q − 1 − η)/2 otherwise."

Here X(q, ξ) is the set of characters mod q of one fixed parity (even if η = −1, odd if η = 0; l.92–96).

**DH is in this slot.** DH = ((1 − iκ)/2) L(s, χ) + ((1 + iκ)/2) L(s, χ̄) with χ, χ̄ the two complex (odd) characters mod
5, κ = (√(10 − 2√5) − 2)/(√5 − 1) ≈ 0.28408 (the formula is the one implemented in Telperion's `arb_fakes.py`, function
`_kappa`, CITED-READ in code; the decomposition is wall1/A/density.md l.174; dictionary §3.1 row DH: Γ_ℝ(s + 1), d = 1, q = 5, entire,
coefficients real, bounded, periodic mod 5, not multiplicative). So DH ∈ S♯₁(5, ξ, ω*) with constant P_χ. Its certified
off-line zeros: 5 to T = 300 (ARB, PR #740), 84 pairs to T = 2000 (Q4, ARB), ≥ 1,237 pairs to T = 20000 (Berzai Arb
layer, external/berzai_dh). It satisfies (iv) too (bounded coefficients). It fails exactly (v) (WALL-4 S §3.0).

**Kaczorowski–Kulas 2007 (Monatsh. Math. 150, 217–232; CITED-READ via the zbMATH Open API review Zbl 1124.11042, saved
as `refs/kk2007_zbmath_review.txt`; the paper is paywalled and was not read).** The review states:
> "We say that the function F ∈ S♯ has the density property if N_F(σ, T) = o(T) as T → ∞, for every fixed 1/2 < σ < 1 ...
> Note that if F ∈ S♯₁ then N_F(σ, T) ≪ T, for every fixed σ > 1/2. The authors prove that a function F ∈ S♯₁ has the
> density if and only if F(s + iθ) = P(s)L(s, χ) for certain real θ, a Dirichlet polynomial P ∈ S♯₀ and a Dirichlet
> L-function L(s, χ) corresponding to a primitive Dirichlet character χ. Moreover, P satisfies the RH: P(s) ≠ 0, for
> Re ≠ 1/2. The second result deals with the function F(s) = Σ_{j=1}^N P_j(s)L(s, χ_j), N ≥ 2, where χ₁, …, χ_N are
> pairwise inequivalent Dirichlet characters, and P₁, …, P_N non-zero Dirichlet polynomials. It is proved that F(s) has
> infinitely many zeros off the critical line, i.e., for every 1/2 ≤ σ₁ < σ₂ < 1, N_F(σ₁, σ₂, T) ≪ T, T → ∞ ... This result
> is a consequence of the universality property for Dirichlet L-functions."

(The review's "≪ T" in the second result must be a typo for "≫ T": the sentence says "infinitely many zeros off the
critical line", and the first sentence already gives ≪ T for all of S♯₁. KP 2012 Remark 3, CITED-READ l.117–121, reads
KK the same way: the weak density bound "possibly ... characterizes the L-functions satisfying the Riemann Hypothesis
inside a rather large class of Dirichlet series with functional equation; see Kaczorowski-Kulas [8]".) This confirms,
now at CITED-READ (review) level, what WALL-1 A and WALL-4 S had at CITED-ABS: DH (N = 2, inequivalent χ ≠ χ̄) has ≫ T
off-line zeros in every strip, and within S♯₁ density is equivalent to "Dirichlet polynomial on the line × L(s, χ)".

*What it says about the wall.* S♯₁ is a rigid, completely described class, and it contains objects with off-line
zeros. So **rigidity of the FE in degree 1 and location of zeros are independent**: the structure theorem for S♯₁ holds
verbatim for DH. Only the Euler product ((v)) cuts S♯₁ down to S₁ = {ζ, L}. And once it does, the calibration set is
empty by Thm 3.6 (Kaczorowski–Perelli 1999, CITED-SECOND). There is no intermediate regime: in degree 1, either the class is S♯₁ (rigid, zero-blind, DH inside)
or it is S₁ (rigid, no fakes possible). This is the degree-1 form of the FE/density dichotomy that WALL-4 S could state
only as a survey over its fakes.

**Theorem (the content of KT54; from KP Thm 2 and KK's two results, both CITED-READ at restatement/review level).**
Let F ∈ S♯₁, F(s) = Σ_{χ ∈ X(q,ξ)} P_χ(s + iθ) L(s + iθ, χ*). Then exactly one of the following holds:
- (A) exactly one P_χ is non-zero: F(s + iθ) = P(s)L(s, χ*). The zeros of F are those of L(s, χ*) together with those
  of the Dirichlet polynomial P; F has the density property iff P has its zeros on Re s = 1/2 (KK, first result);
- (B) at least two P_χ are non-zero: F has ≫ T zeros in every strip 1/2 ≤ σ₁ < Re s < σ₂ < 1 (KK, second result; the
  review's hypothesis is every N ≥ 2 pairwise-inequivalent combination with non-zero Dirichlet polynomial
  coefficients, which is stronger than "generic").
DH is case (B) with N = 2, but so is every non-degenerate combination. The FE data (q, ξ, ω*, θ) do not see the
difference: (A) and (B) live in the same real vector space V♯₁(q, ξ, ω*) of dimension q/2 if ξ = −1 and (2q − 1 − η)/2 ≈ q otherwise, depending on ξ (KP Thm 2(iv)). Hence
**S♯-rigidity is maximally zero-blind in degree 1, and any mechanism separating ζ from DH must use the Euler product or
the pole, nothing from the functional equation.** (The pole separates ζ from DH, which is entire; it does not separate ζ
from every case-(B) object, since the review's statement does not exclude the principal character among the χ_j, in
which case P₀(s)ζ(s)∏_{p|q}(1 − p^{−s}) + Σ_{χ ≠ χ₀} P_χ(s)L(s, χ) would be a polar case-(B) object. Whether KK's second
result covers χ₁ = χ₀ is not checkable from the review; the Euler product separates ζ from all of (B) regardless.)
Venue correction for PLAN.md: Kaczorowski–Kulas 2007 is Monatsh. Math. 150, 217–232, not Acta Arith.

---

## 3. 1 < d < 2 is empty

**KP VII (Ann. of Math. 173 (2011) 1397–1441), `kp7_annals2011.txt` l.106, verbatim:** "Theorem. S♯_d = ∅ for 1 < d < 2."
Context (l.82–105, CITED-READ): the degree conjecture ("expected to hold in the more general framework of S♯"); its
failure for general Dirichlet series ("badly fails if the ordinary Dirichlet series in axiom i) are replaced by general
Dirichlet series of type Σ a_n k_n^{−s} with positive increasing k_n → ∞. Indeed, in this case every functional equation
in axiom iii) has uncountably many linearly independent such solutions; see [11]"); and "integer k_n are fundamental in
all proofs of nonexistence results, and are usually exploited via the periodicity of e(αk_n)". On the polar case
(l.150–153): "since Re s* > σ for σ > 1/2, choosing α = 1 the periodicity of the linear twist implies the nonexistence of
polar F ∈ S♯_d for every 1 < d < 2; see again [9]" ([9] = KP V, Invent. Math. 150 (2002), CITED-SECOND). The hard case
of KP VII is the entire one. Perelli 2016 (l.1097–1130) outlines the proof: a nonlinear-twist iteration
T S_k … T S₁(f₀) forcing a pole into the half-plane of absolute convergence, with an algorithm whose "length tends
exponentially to ∞ as d_F → 2", and "at present it is not at all clear how to extend it to higher degrees".

*For P\*.* P* objects are polar, so for P* the emptiness of 1 < d < 2 is already KP V's linear-twist periodicity argument
(the easier half). Together with §2.2: P* ⊂ ⋃_{d ∈ {1} ∪ [2, ∞)} S_d.

*What it says about the wall.* Nothing about zeros. The theorem is in S♯, where DH (d = 1) and EP5/EPQ2 (d = 2) sit at
the two ends of the forbidden interval with off-line zeros. Its content is that the archimedean data (λ_j) of an
ordinary Dirichlet series with an FE are quantised; KP VII says explicitly that this comes from the integer support,
which the dictionary's (i)-rows already attribute to every fake with an FE.

---

## 4. Degree 2

### 4.1 What is known (S₂ is not classified)

**S₂ is not classified.** Kaczorowski–Perelli's conjecture, that the primitive elements of S₂ are the L-functions of
holomorphic and non-holomorphic eigenforms, is open (KP 2022 l.30–40, CITED-READ: "already the important case of degree
d = 2 appears at present to be out of reach in its full generality"; "it is conjectured that the primitive functions in
S coincide, roughly, with the L-functions of holomorphic and non-holomorphic eigenforms of any level"). What is known for
general Γ-factors is the conductor-1 case, as follows (bb's wording "what is known", not "what is classified", is
adopted; the conductor-1 results are the only classification theorems).

**Conductor 1, with a pole (KP 2012, `kp2012_1207.2312.txt` l.178, verbatim):** "Theorem 4. Let F ∈ S₂ with q_F = 1 and
a pole at s = 1. Then F(s) = ζ(s)²." Its route (l.78–87, Thm 1): under the weak density bound N_F(σ, T) = o(T),
analytic properties of the linear twists F(s, a/p) force the local factors F_p(s) = ∏_{j ≤ ∂_p}(1 − α_j(p)p^{−s})^{−1}
with |α_j(p)| ≤ 1, ∂_p ≤ log(h/q_F)/log p; for q_F = 1 (Thm 3, Corollary) every F ∈ S₂ has ∂_p ≤ 2; then Maass' converse
theorem. Perelli 2016 (l.1142–1143) states it as Thm 3.8 and compares it with Maass' extension of Hamburger ("the
solutions ... of the functional equation satisfied by ζ(s)² are all of the form F(s) = cζ(s)²", l.1147–1150). KP 2022
(`kp_deg2cond1_2009.12329.txt` l.46–50): "Concerning general Γ-factors, the only known case of such a conjecture is, as
far as we know, when the conductor q equals 1 and F has a pole at s = 1, in which case it turns out that necessarily
F = ζ²; see [14]. Although the existence of an Euler product expansion for F is not necessary in the converse theorems
of Hecke, Maass and Weil, both the Euler product and the pole at s = 1 play a crucial role in the arguments in [14]."

**Conductor 1, all of S♯₂ (KP, Adv. Math. 408 (2022); arXiv 2009.12329v2 l.96–120, verbatim):**
> "Theorem 1.1. Let F ∈ S♯ of degree 2 and conductor 1 be normalized. Then χ_F ∈ ℝ and (i) if χ_F > 0 then there exists a
> holomorphic cusp form f of level 1 and even integral weight k = 1 + √(2χ_F) such that F(s) = L(s + (k−1)/2, f); (ii) if
> χ_F = 0 then F(s) = ζ(s)²; (iii) if χ_F < 0 then there exists a Maass form u of level 1, weight 0 and with eigenvalue
> 1/4 + κ² = (1 − 2χ_F)/4 such that F(s) = L(s, u)."
> "Corollary 1.1. Every F ∈ S♯ of degree 2 and conductor 1 belongs, modulo normalization, to one of the three families of
> L-functions in Theorem 1.1." "Corollary 1.2. Every F ∈ S of degree 2 and conductor 1 is an automorphic L-function."

Here χ_F = ξ_F + H_F(2) + 2/3 is computed from the FE data ("eigenweight"); "note that these theorems [Hecke, Maass
converse] are used in the very last step of our proof" (l.92–95). The 2025 account (`kp_deg2cond1_ideas_2503.02492.txt`
l.9–14) "correct[s] a slip in the original proof ... which however does not affect the final result".

**General conductor: open.** KP 2022 l.30–35: "It is generally expected that the Selberg class S of L-functions coincides
with the class of automorphic L-functions. This is known for functions of degrees 0 < d < 2 ... but already the important
case of degree d = 2 appears at present to be out of reach in its full generality." KP 2025 l.30–36: "Much more mysterious
is the content of the extended Selberg class S♯, for which, as far as we know, there is no conjectural description even
in the case of degree 2. However, in the special case of conductor q = 1 a full description is possible ... Quite
possibly, an analogous description can be obtained for other small integer conductors, like q = 2, 3 and 4." The
classical converse theorems (Hecke, Maass, Weil, Jacquet–Langlands) cover degree 2 only "If the functions F ∈ S satisfy
a functional equation with very special Γ-factors and, if the conductor q is greater than 4, certain twists of F by
Dirichlet characters also satisfy suitable functional equations" (KP 2022 l.42–46).

### 4.2 Which P* objects can be named in degree 2 (Lemma R1)

**The polar degree-2 elements of S that can be named are ζ(s)L(s + iθ, χ)** (χ primitive, θ ∈ ℝ; χ trivial and θ = 0
gives ζ²; χ = χ_D real and θ = 0 gives the quadratic ζ_K). Since S₂ is not classified (§4.1), "can be named" is all
that is claimed unconditionally. Lemma R1 sorts these by P*'s first clause.

**Lemma R1 (PROVED, elementary).** Let χ be a primitive Dirichlet character mod q ≥ 1 and θ ∈ ℝ, and
F(s) = ζ(s)L(s + iθ, χ) (so F ∈ S, d_F = 2, with a pole at s = 1; for χ trivial read L(s + iθ, χ) = ζ(s + iθ)). Then
F ∈ P* iff θ = 0 and χ is real and non-trivial, i.e. iff F = ζ(s)L(s, χ_D) = ζ_K for the quadratic field K of
discriminant D (D = χ(−1)q).

*Proof.* Λ_F(p^k) = log p · (1 + χ(p)^k p^{−ikθ}) =: log p · (1 + u_p^k), with |u_p| = 1 for p ∤ q and u_p = 0 for
p | q. (P1) needs 1 + u_p^k ∈ ℤ_{≥0} for all p, k. Take k = 1 and p ∤ q: u_p ∈ ℤ with |u_p| = 1, so u_p = ±1 and
p^{iθ} = ±χ(p)^{−1} is a root of unity of order dividing 2·ord(χ) =: 2m. Hence θ log p ∈ (π/m)ℤ for every prime p ∤ q.
If θ ≠ 0, two such primes p₁, p₂ give log p₁/log p₂ = a/b ∈ ℚ, i.e. p₁^b = p₂^a, contradicting unique factorisation. So
θ = 0, and then χ(p) ∈ {±1} for all p ∤ q, so χ is real. If χ is trivial, F = ζ² has a double pole, violating (P3).
Otherwise χ = χ_D is the Kronecker character of a quadratic field and F = ζ_K, which is in P* (§1.3). The weights are
then 1 + χ_D(p)^k ∈ {0, 1, 2} (p ∤ D) and 1 (p | D). ∎

COMPUTED illustration (`out/r1_lambda_weights.py` → `out/r1_lambda_weights.txt`, no dependencies, < 1 s): the normalised
weights 1 + χ(p)^k p^{−ikθ} at p ≤ 13, k ≤ 3, for ζ_{ℚ(√−5)} and ζ_{ℚ(i)} (all in {0, 1, 2}), for ζ·L(s, χ) with χ
complex mod 5 (weight 1 + i at p = 2), and for ζ·L(s + 0.3i, χ_{−4}) (weight 0.4157 + 0.9095i at 3¹, from
3^{−0.3i}·(−1)). It only illustrates the first line of the proof.

**Inventory of degree-2 elements of S with a pole, and their P\* status.**

| object | in S₂? | pole at 1 | in P*? | why |
|---|---|---|---|---|
| ζ² | yes (q = 1) | double | **no** | (P3): m_F = 2. It is the only polar element of S₂ with q = 1 (KP 2012 Thm 4) |
| ζ(s)L(s + iθ, χ), χ ≠ χ₀ primitive | yes | simple | **iff θ = 0 and χ real** | Lemma R1 |
| ζ_K = ζ·L(s, χ_D), K quadratic | yes (q = \|D\|) | simple | **yes** | §1.3; Watkins 2004 l.26–27 (CITED-READ): "ζ(s)L(s, χ) is the Dedekind zeta-function of the imaginary quadratic field of discriminant −d" for odd real χ |
| L(s + iθ₁, χ₁)L(s + iθ₂, χ₂), ζ(s + iθ)ζ(s − iθ)-type products | in S or S♯ | none, or poles off s = 1 | **no** | (P3): entire, or a pole at 1 ∓ iθ ≠ 1 (then not even in S♯: (ii) fails) |
| L(s, f), f a holomorphic newform (normalised) | yes | none | **no** | entire (P3) |
| L(s, u), u a Maass form | in S♯; in S iff Ramanujan | none | **no** | entire |
| any other F ∈ S₂ with a pole | **unknown** for q_F > 1 | — | — | classification open (§4.1). Under Selberg's Conjecture B every pole comes from ζ: Dixit Lemma 5.6 (`dixit_survey.txt` l.502–513, CITED-READ): "If F(s) ∈ S has a pole of order m at s = 1, then Conjecture B implies that F(s) = ζ(s)^m L(s), where L ∈ S"; with m = 1, L ∈ S₁ entire = L(s + iθ, χ) by Thm 3.6, and Lemma R1 finishes: F = ζ_K |

So: **the polar degree-2 elements of S we can name are ζ·L(s + iθ, χ); of these, exactly the quadratic Dedekind zetas
have non-negative integer local data, so they are the degree-2 P\* objects we can name; under Conjecture B they are all
of them; unconditionally S₂ is not classified.** Note for bb: PLAN.md lists "ζ·L(s + iθ, χ), including quadratic ζ_K" as
the nameable degree-2 P* objects. With (P1) read as the dictionary and PLAN define it (non-negative integer Λ-weights),
only the ζ_K qualify (Lemma R1); if (P1) were read as "an Euler product with Selberg-type local data" only, every
ζ·L(s + iθ, χ) would qualify. Nothing downstream depends on which reading is taken: in both readings the candidate
off-line zeros are GRH-violating zeros of a Dirichlet L-function (or of ζ), and KT53 runs on ζ_K in both.

### 4.3 The candidate off-line zeros of ζ_K, and the Siegel zero among them

Z(ζ_K) = Z(ζ) ∪ Z(L(s, χ_D)) (PROVED, trivial: the product has no cancellation, both factors being entire apart from
ζ's pole). An off-line zero of a nameable degree-2 P* object (a quadratic ζ_K, §4.2) is therefore an off-line zero of ζ
(¬RH) or a GRH-violating zero of L(s, χ_D), complex or real, anywhere in 1/2 < σ < 1. **All of these are candidates**
(bb's correction to the brief: "Siegel zeros are the only candidate off-line zeros" is too strong). Among them the
exceptional (Siegel) zero is the real zero near 1 that survives the classical zero-free region, and Conrey–Iwaniec
exclude exactly that one (track W). The two notions are kept apart below: "off-line zero" = any GRH violation;
"Siegel zero" = a real zero β ≥ 1 − A/log q of L(s, χ) for a primitive quadratic χ.

**The zero-free region (CITED-READ, Lu–Zaman–Zhao `siegel_numerics_2602.03626.txt` l.20–33; Benli–Goel–Twiss–Zaman
`bgtz_deuring_heilbronn_2410.06082.txt` l.20–31).** "there exists an absolute constant c > 0 such that for all integers
q ≥ 3, the function ∏_{χ (mod q)} L(s, χ) has at most one zero, counted with multiplicity, in the region given by
σ ≥ 1 − c/log max(q, q|t|, 10), where s = σ + it ∈ ℂ. Furthermore, if such a zero β₁ exists, then β₁ is real and its
associated character χ is quadratic. This classical result was first established by Landau [Lan18], and an explicit
value of c = 1/10 follows from work of McCurley [McC84]". "The zero β₁ is commonly referred to as an exceptional zero or
Landau–Siegel zero ... These exceptional zeros conjecturally do not exist, which is implied by the Generalized Riemann
Hypothesis (GRH). This conjecture has remained open for over a century." Definition used (Táfula l.121–122, CITED-READ):
"A Siegel zero is a real zero β of L(s, χ) for some primitive quadratic χ (mod q), with β ≥ 1 − A/log q for some given
A > 0."

So for ζ_K the proven theory excludes every zero in the Landau region except possibly one real zero of L(s, χ_D). A
complex off-line zero of L(s, χ_D) below that region is not excluded by any theorem either (that is GRH), it is a
candidate in every sense, but no theory, no name and no consequence is attached to it; it is exactly as unexpected as an
off-line zero of ζ, and no example is known for any Dirichlet L-function at any real part. The Siegel zero is different:
it is the one candidate that the zero-free region leaves open at s → 1, it carries an ineffectivity (Siegel's theorem),
a repulsion phenomenon (Deuring–Heilbronn) and a class-number theory, and it is the one that Conrey–Iwaniec's small-gap
hypothesis excludes. The brief's sentence "the only candidate off-line zeros ... are hypothetical Landau–Siegel
exceptional zeros" is therefore corrected to: the Siegel zero is the only candidate inside the classical zero-free
region, and the only one with a theory; below that region every GRH-violating zero is a candidate.

**What a ζ-side detector would see of a Siegel zero (the bridge to track W).** A Siegel zero is a zero of L(s, χ_D),
hence of the degree-2 object ζ_K, never of ζ itself: ζ has no real zero in (0, 1). This is classical: for σ > 0,
ζ(σ) = (1 − 2^{1−σ})^{−1} Σ_{n≥1} (−1)^{n−1} n^{−σ} (the η-series representation; Titchmarsh, *The Theory of the Riemann
Zeta-Function*, §2.2, section number FROM MEMORY), the alternating series is positive for every σ > 0 (decreasing terms,
first term 1), and 1 − 2^{1−σ} < 0 on (0, 1); hence ζ(σ) < 0 on (0, 1) (PROVED, elementary, standard). (The missions
registry records the same fact as node `RH.no_real_zero_unit_interval`, by a summation-by-parts bound instead; bb
confirmed it on origin/main: status "proved", closure_clean true, read-back auditor blind-auditor-b7-last-mile-2026-09-21,
independence "unverified". It is mentioned here for the record only and carries no weight.) Conrey–Iwaniec (Acta Arith. 103 (2002); FROM MEMORY here, track W reads it) show that
enough consecutive zeros of ζ with gaps below half the mean spacing imply an effective lower bound for L(1, χ_D) that
excludes Siegel zeros. Run backwards: a Siegel zero would force ζ's own zeros to be abnormally regular, with no such
small gaps in the relevant range. **So on the ζ side a Siegel zero would appear as an ordinate anomaly, a spacing
statistic of zeros that are all on the line, never as a zero of ζ off the line or on the real axis.** The exact
hypothesis (a counting one, with its density exponent), the quantitative conclusion, the small-gap frontier and its
conditionality are track W's (wall7-W-coincidence) and are not repeated here.

**Siegel's theorem, ineffective (CITED-READ, LZZ l.110–112):** "Siegel [Sie35] famously showed the ineffective bound
L(1, χ) ≫_ε q^{−ε} for ε > 0 and all primitive quadratic characters χ modulo q." Equivalently L(β, χ) ≠ 0 for
β > 1 − c(ε)q^{−ε} with c(ε) not computable (FROM MEMORY for the zero form).

**Granville–Stark 2000 (CITED-READ as restated by Táfula l.30–52; the Inventiones paper not accessed):** "Granville and
Stark [7] showed that the uniform abc-conjecture for number fields ... implies that there are no 'Siegel zeros' for odd
characters, by deducing that, under uniform abc, the class number of ℚ(√D) satisfies
h(D) ≥ (1 + o(1)) (π√|D| / (3 log|D|)) Σ_{(a,b,c)} 1/a (1.1)". And: "one derives from uniform abc that
|L'/L(1, χ_D)| ≪ log|D|, which is equivalent to L(s, χ_D) having no 'Siegel zeros'." Táfula's Thm 1.2 (l.107–111) gives
the two uniform versions.

**Iwaniec–Sarnak 2000 (CITED-ABS, Israel J. Math. 120, 155–177, doi 10.1007/s11856-000-1275-9):** "at least 50% of the
values L(1/2, f) ... are positive" for even newforms of level N → ∞, and "any improvement of 50% is intimately connected
to Landau-Siegel zeros."

**Deuring–Heilbronn (CITED-READ, BGTZ abstract and Cor. 1.1, l.6–9, 33–43):** "Assuming the existence of a Landau–Siegel
zero, we establish an explicit Deuring–Heilbronn zero repulsion phenomenon for Dirichlet L-functions modulo q."
Explicitly (Cor. 1.1): if L_q has a real zero β₁ > 1 − 1/(10 log q), q > 400000, then every other zero ρ = β + iγ of L_q
with |γ| ≤ T has β < 1 − log(c₄/((1 − β₁)(c₁ log q + c₂ log T + c₃)))/(c₁ log q + c₂ log T + c₃), c₁ = 10, c₂ = 1,
c₃ = 107, c₄ = 1/16. BGTZ Remark (1): "Platt [Pla16] has verified computationally that a Landau–Siegel zero does not
exist for q ≤ 400,000, so the above statement is known to be vacuous for such q." The classical class-number side
(Deuring 1933: ¬RH ⇒ h(−d) ≥ 2 eventually; Heilbronn 1934: ¬GRH for some L ⇒ h(−d) → ∞; hence h(−d) → ∞ unconditionally)
is FROM MEMORY.

**Goldfeld–Gross–Zagier (CITED-READ via Beckwith `indivis_classnum_1612.04443.txt` l.26–38; Goldfeld's BAMS survey not
accessed):** "Siegel [28] proved that h(−D) grows like |D|^{1/2}, but did so ineffectively ... c₁ D^{1/2−ε} < h(−D) <
c₂ D^{1/2+ε} ... the constants c₁ are ineffective for all ε ... The works Gross and Zagier [12] and Goldfeld [10] produce
a lower bound for h(D) which is asymptotically smaller than Siegel's bound, but is effective and allows one (in
principle) to compute the complete list of imaginary quadratic fields with any given class number." The explicit form
h(−d) > (1/55) log d ∏_{p | d, p ≠ d}(1 − [2√p]/(p + 1)) (Oesterlé's constant) is FROM MEMORY.

**Numerical status (the table the brief asked for).**

| statement | source | label |
|---|---|---|
| all zeros of ζ with 0 < γ ≤ 3·10¹² have β = 1/2 | Platt–Trudgian, `platt_trudgian_rh_2004.09765.txt` l.14–17 (arXiv 2020; Bull. LMS 2021 FROM MEMORY) | CITED-READ |
| GRH verified "for all such L-functions associated with primitive characters of modulus q ≤ 400,000. For even q, we check to height t₀ = max(10⁸/q, 7.5·10⁷/q + 200) and for odd q to height t₀ = max(10⁸/q, 3.75·10⁷/q + 200)" | Platt, `platt_grh_1305.3087.txt` l.7–20 (arXiv 2013); Math. Comp. 85 (2016) 3009–3027, doi 10.1090/mcom/3077 | CITED-READ (arXiv); journal data CITED-ABS |
| consequence stated by others: "the work of Platt [Pla16] implies that L(σ, χ) ≠ 0 for σ > 0 and q ≤ 4 × 10⁵"; "Platt [Pla16] has verified computationally that a Landau–Siegel zero does not exist for q ≤ 400,000" | LZZ l.59–61; BGTZ l.47–48 | CITED-READ |
| "Let χ be a real, odd Dirichlet character of modulus d ≤ 300 000 000. Then L(s, χ) has no positive real zeros." Earlier: Low (d < 593000, IBM 7094), Purdy (d ≤ 800000 with three exceptions 115147, 357819, 636184, since repaired), Rosser (even χ, moduli < 986, unpublished) | Watkins 2004, `watkins_realodd_2004.txt` l.7–12 (abstract), 21–22 (Rosser), 43–52 (Low, Purdy, Theorem) | CITED-READ (Low, Purdy, Rosser CITED-SECOND) |
| "If q ≤ 10¹⁰ and χ is a quadratic Dirichlet character modulo q, then L(σ, χ) ≠ 0 for σ ≥ 1 − 1/(5 log q)"; hence (Cor. 1.3) L(1, χ) ≥ 1/(8 log q) for primitive quadratic χ, q ≤ 10¹⁰; Languasco 2023: prime q ≤ 10⁷, σ ≥ 1 − 0.0091/log q; Bordignon: σ ≥ 1 − 80/(√q log² q) all q | LZZ Thm 1.1 l.44–46, comparisons l.57–66, Cor. 1.3 l.106–108, l.110–118 (preprint, 3 Feb 2026, unrefereed) | CITED-READ |
| "For at least 20% of the odd square-free integers d ≥ 0 we have L(σ, χ_{−8d}) > 0 for 0 ≤ σ ≤ 1"; before it, "the state of knowledge could not exclude the possibility that every Dirichlet L-function of sufficiently large conductor has a non-trivial real zero" | Conrey–Soundararajan, `conrey_sound_realzeros_math0111013.txt` l.26–38 | CITED-READ |
| class numbers of imaginary quadratic fields with \|Δ\| ≤ 10¹¹ computed unconditionally (Jacobson–Ramachandran–Williams 2006), real case recently (Bian–Booker–Docherty–Jacobson–Seymour-Howell 2024); L(1, χ) ≥ 1.59/log log q verified in the imaginary case to 10¹¹ | LZZ l.119–126 | CITED-SECOND |

*Reading.* Every degree-2 P* object whose discriminant is below 4·10⁵ has no off-line zero to height 10⁸/|D| (Platt) and
none anywhere on the real axis; for |D| ≤ 3·10⁸ (odd case) and ≤ 10¹⁰ (near s = 1) there is no real zero; RH holds for ζ
to 3·10¹². **No exceptional zero has ever been found.** The Siegel-zero problem is open, and the literature treats it as
hard: Iwaniec–Sarnak tie it to the 50% barrier, Granville–Stark reach it only under uniform abc, and the effective
class-number bounds (Goldfeld–Gross–Zagier) stop at log d precisely because they cannot exclude it.

---

## 5. The extended class S♯ and zero-blindness

**Which rigidity statements hold in S♯.** Perelli 2016 l.1083–1084: "We recall that the results in the previous
subsection [the nonlinear-twist theory, Thms 3.1–3.3] hold also for S♯". KP VII's Theorem is stated for S♯. The S♯₀ and
S♯₁ structure theorems (§2.2, §2.4) are S♯ statements. The S♯₂, q = 1 classification (§4.1) is an S♯ statement. The
general Hamburger theorem (§2.1) is an S♯ statement. Perelli l.1131–1136: "for degrees < 2 there is a complete theory for
the extended Selberg class as well. Indeed, not only the degree conjecture holds for S♯, but also the converse theorems
are known for degrees 0 and 1 ... while the degree conjecture is expected to hold in general for S♯, as far as we know
there is no reasonable guess on the shape of converse theorems for S♯, for integer degrees ≥ 2."

**Which fakes are in S♯.** Only DH (d = 1, q = 5, entire) and EP5, EPQ2 (d = 2, q = 20, simple pole; dictionary §3.1,
WALL-4 S §3.0). TW and G fail (ii) (TW also (iii)); BDR-deletion and PT2 have no FE and no known continuation to ℂ;
N8 and ζ_A are not ordinary Dirichlet series. So **the entire rigidity theory applies to exactly the two fakes with
certified ≫ T off-line zeros and to no other**, and it is satisfied by them.

**DH in degree 1 and EP5/EPQ2 in degree 2 realise both ends of the proved degree range.** DH is a KP Thm 2 combination
with N = 2 and a KK second-result object. EP5 = ζL(χ_{−20}) + L(χ_{−4})L(χ₅) and EPQ2 = ζL(χ_{−20}) − L(χ_{−4})L(χ₅)
(dictionary; fakes_library descriptions) are S♯₂ combinations of two S₂ elements with the same FE (Γ_ℂ(s), q = 20), with
a(1) = 2 resp. a(1) = 0, a simple pole, and non-negative integer coefficients r_Q(n). EP5 therefore has everything in P*
except (P1): a Γ-FE of positive degree, a simple pole, Ramanujan, non-negative integer Dirichlet coefficients, and it is
not an Euler product (a(2)a(3) = 0 ≠ a(6) = 4 for EP5/2, WALL-4 S §3.0). That is the sharpest statement of where P*'s
first clause does its work in degree 2: integrality and positivity of the Dirichlet coefficients are not enough; the
multiplicative structure (P1) is what EP5 lacks.

**Consequence (KT54).** Any argument whose hypotheses are satisfied throughout S♯, or throughout S♯_d for d = 1 or
d = 2, is satisfied by DH (d = 1) or by EP5/EPQ2 (d = 2), hence proves nothing about zero location. In particular:
Hamburger, the standard-twist pole structure (Thm 3.1: F(s, α) meromorphic, simple poles at s_k = (d+1)/(2d) − k/d
for α ∈ Spec(F)), the nonlinear-twist transformation formulas, the degree gaps, the periodicity of a(n)n^{iθ} mod q in
degree 1, and the "eigenweight" classification in degree 2 conductor 1 are all zero-blind in this exact sense. What
cuts S♯ to S, and S♯₁ to S₁, is the Euler product (v) and Ramanujan (iv); and once S₁ is reached the calibration set is
empty (Kaczorowski–Perelli 1999, CITED-SECOND; §2.3). There is no FE-rigidity statement that distinguishes ζ from DH other than through (v).

---

## 6. Calibration table: each statement against the fakes

Fakes: DH, EP5, EPQ2, TW, G, N8/ζ_A, BDR-deletion, PT2 (definitions: dictionary §3.1; frontier.md §D.4; position_twist.md
"Exact tuning (PT2)"). "Applies to" means the fake satisfies the statement's hypotheses, so the statement is true of it
(and compatible with its off-line zeros). "Excludes" means the fake fails a hypothesis, named.

| statement | source | status | applies to (zero-blind there) | excludes (by which clause) | what it says about the wall |
|---|---|---|---|---|---|
| **P\* ⊂ S; P\* = {F ∈ S: m_F = 1, Λ_F ∈ ℤ_{≥0} log p}** (§1.3) | this memo | PROVED (elementary, under §1.2's reading) | ζ, every ζ_K | DH, EP5, EPQ2 (no Euler product: P1); TW (ii, iii; real non-integer weights: P1); G (double pole + pole rows: P3; Ramanujan: P4); N8, ζ_A (real weights, no FE, not over ℕ: P1, P2); BDR-deletion (no FE: P2; no continuation: P3); PT2 (support ∉ ℕ: P1; no FE: P2) | the wall is a subclass of S defined by a pole and integrality; KT26's silence is inherited |
| **Hamburger 1921**: ζ's FE + (i),(ii) ⇒ F = cζ; S♯ form: d = q = 1 ⇒ F = cζ | Perelli Thm 2.1 (l.456–462); §3.3 (l.1082–1096) | CITED-READ (Perelli); Hamburger CITED-SECOND | no fake has d = q = 1 | DH (q = 5), G (q_F = 9), EP5/EPQ2 (d = 2), all others (no FE) | conductor-1 degree-1 is a one-dimensional slot: no fake can live there, whatever its zeros |
| **S₀ = {1}; S_d = ∅ (0 < d < 1); S♯₀ = Dirichlet polynomials on n \| q** | Perelli Thms 3.4–3.5; KP VII l.82–91; KP 1999 Thm 1 via Zaghloul 2019 l.54–66 | CITED-READ (restatements); Conrey–Ghosh CITED-SECOND | FF-type fakes (degree 0, dictionary) | all P* candidates: degree 0 has no pole (P3) | P* starts at d = 1 |
| **S₁ = {ζ, L(s + iθ, χ)}; polar ⇒ ζ** | Perelli Thm 3.6 (l.1070–1073); KP VII l.84–86; Soundararajan Thm (l.52–55) | CITED-READ (three restatements); KP 1999 CITED-SECOND | ζ only, among polar objects | every fake: DH (not in S: no EP), TW/G/BDR/PT2/N8/ζ_A (not in S♯), EP5/EPQ2 (d = 2) | **P\* ∩ S₁ = {ζ}: the calibration set is empty by theorem (KP 1999, CITED-SECOND)** |
| **S♯₁ structure**: F = Σ P_χ(s + iθ)L(s + iθ, χ*), ã(n) periodic mod q | KP 1999 Thm 2 via Zaghloul 2019 l.98–121; Soundararajan first half | CITED-READ (restatement) | **DH** (q = 5, constant P_χ) | all non-S♯ fakes; EP5/EPQ2 (d = 2) | rigidity of degree-1 FE objects is complete and contains an off-line-zero object: zero-blind |
| **Kaczorowski–Kulas 2007**: in S♯₁, density ⇔ P·L with P on the line; combinations of N ≥ 2 inequivalent χ have ≫ T off-line zeros in every strip | zbMATH review Zbl 1124.11042 (`kk2007_zbmath_review.txt`); KP 2012 Remark 3 | CITED-READ (review); paper CITED-SECOND | **DH** (N = 2): ≫ T off-line zeros, no density | — (it is a theorem about S♯₁ only) | the one structural theorem weaker than GRH in degree 1: it relocates, never removes, an off-line zero (WALL-4 S §4.2) |
| **S♯_d = ∅ for 1 < d < 2** (polar case: KP V) | KP VII Theorem (l.106), l.150–153 | CITED-READ | DH (d = 1), EP5/EPQ2 (d = 2) sit at the ends | nothing with an off-line zero is excluded by it | archimedean data are quantised by integer support; no zero content |
| **S₂, q = 1, pole ⇒ ζ²** | KP 2012 Thm 4 (l.178) | CITED-READ | no fake (EP5/EPQ2 have q = 20) | P* ∩ S₂ ∩ {q = 1} = ∅ (double pole) | in conductor 1 even degree 2 has no P* object |
| **S♯₂, q = 1 classified** (cusp forms, ζ², Maass forms) | KP 2022 Thm 1.1, Cor. 1.1–1.2 | CITED-READ | no fake | EP5/EPQ2 (q = 20) | general q open; the fakes live at q = 20 |
| **Lemma R1**: ζ·L(s + iθ, χ) has non-negative integer local data iff it is a quadratic ζ_K | this memo, §4.2 | PROVED; COMPUTED illustration | ζ_K | ζ·L(χ complex), ζ·L(s + iθ, ·), ζ² (by P1 or P3) | the nameable polar elements of S₂ are ζ·L(s + iθ, χ); the nameable degree-2 P* objects are the quadratic ζ_K; S₂ itself is not classified |
| **Every pole comes from ζ** (⇒ conjecturally P* ∩ S₂ = {ζ_K quadratic}) | Dixit Lemma 5.6 (l.502–513), from Selberg's Conjecture B | CITED-READ; conditional | — | — | the degree-2 P* inventory is complete only under Conjecture B |
| **Landau–Page zero-free region**: at most one zero in σ ≥ 1 − c/log max(q, q\|t\|, 10), real, quadratic χ; c = 1/10 (McCurley) | LZZ l.20–33; BGTZ l.20–31 | CITED-READ | ζ_K's factors | — | inside the classical zero-free region the only possible zero of ζ_K's factors is a real Siegel zero of L(s, χ_D); below the region every GRH-violating zero is a candidate (none known for any Dirichlet L-function); a Siegel zero is never a zero of ζ (ζ(σ) < 0 on (0, 1), classical; §4.3) |
| **Siegel 1935** (ineffective), **Deuring–Heilbronn** repulsion, **GGZ** effective log d, **Granville–Stark** (abc ⇒ no Siegel zeros, odd χ), **Iwaniec–Sarnak** (50% ↔ Siegel zeros) | LZZ l.110–112; BGTZ Cor. 1.1 (l.33–43); Beckwith l.26–38; Táfula l.30–52; Princeton abstract | CITED-READ / CITED-READ / CITED-READ (secondary) / CITED-READ (secondary) / CITED-ABS | — | — | the check-list for KT53 case (b) |
| **Numerics**: RH to 3·10¹²; GRH q ≤ 4·10⁵ to 10⁸/q; no real zeros odd χ q ≤ 3·10⁸; no zero in [1 − 1/(5 log q), 1] for q ≤ 10¹⁰ | Platt–Trudgian; Platt; Watkins; LZZ | CITED-READ | ζ, ζ_K with small \|D\| | — | **no known calibration object for P\* in any degree** |

Calibration note on each fake, in P* terms (which clause it breaks; dictionary §0 and PLAN l.13–15 restated with the
S-axiom view of WALL-4 S §3.0):
- **DH**: S♯₁, Ramanujan, entire; breaks (P1) (no Euler product) and (P3) (no pole). All degree-1 S♯ rigidity holds for it.
- **EP5, EPQ2**: S♯₂, Ramanujan, simple pole, non-negative integer coefficients; break (P1) only (not multiplicative).
  The closest any fake comes to P* in degree 2, and the only objects showing that (P2)+(P3)+(P4)+integer coefficients do
  not force RH; what they lack is exactly the multiplicative structure.
- **TW (raw / fix)**: Euler product over ℙ with ϑ = 0, Ramanujan, density, pole at 1; breaks (P2) (no FE, ARB) and (P3)
  (poles at ρ₀ − 1 − 2k and ρ_ζ + ρ₀ − 1); weights real non-integer (P1 fails on integrality).
- **G**: (P1) holds (weights 1 + N_k ≥ 3 at 3^k, Lemma G0), (P2) holds (Γ_ℝ, q_F = 9); breaks (P3) (double pole, pole rows
  on Re 1 and Re 0) and (P4) (a(3^k) ≍ 3^k). Not in S♯. Lemma G1 says single-prime grafts always pay this price.
- **N8, ζ_A**: Beurling systems with real weights; break (P1) (not over ℙ, not integers) and (P2).
- **BDR-deletion**: Euler product over a subset of ℙ with weights in {0, log p}, so (P1) holds; breaks (P2) (no FE) and
  (P3) (no continuation to ℂ expected: random Euler product); pole at 1 from ζ. Zero at α under QRH.
- **PT2**: discrete Beurling system, multiplicity 1 on moved positions T(p) ∉ ℕ; breaks (P1) (support) and (P2), (P3).

So no fake is in P*, each for a reason that is an S- or S♯-axiom failure or the pole clause, and the theorems of §§2–4
say this is forced in degree 1 and forced-in-conductor-1 in degree 2.

---

## 7. Kill tests

### KT53 (degree / Siegel test)

*Scope.* Any mechanism M claimed to derive the empty step (no off-line zeros), or RH, from P* (or from a subset of P*'s
clauses plus density or growth inputs that every ζ_K also has: density for ζ_K is a theorem for d ≤ 2, KP 2012 Corollary
/ WALL-4 S §1.3, and for abelian K generally).

*Hypothesis scope (contrarian C4, binding).* The wall's "under QRH(0.6)" is a hypothesis on ζ, the base object of every
fake, not on ζ_K. A mechanism tested by KT53 may assume QRH(0.6) for ζ only. If it assumed QRH(0.6) for ζ_K, a Siegel
zero of L(s, χ_D) at β₁ = 1 − c/log|D| > 0.6 would be excluded by hypothesis and the test would be vacuous; and no
replacement calibration object exists, since no off-line zero of any Dirichlet L-function is known at any real part, in
particular none in Re s ≤ 0.6. So the protocol below runs M on ζ_K with QRH(0.6) (or RH) available for the factor ζ
only, and with nothing assumed about L(s, χ_D) beyond the theorems of §4.3.

*"Passes the calibration set", operationally (PLAN.md, Closure).* The P* calibration set is empty (degree 1 by theorem: KP 1999, CITED-SECOND;
degree ≥ 2 because GRH is open), so it is passed vacuously; the operational definition is used instead. M passes iff
(i) run on each zoo fake it FAILS at exactly the axiom that fake breaks, with the failing step named (§6's per-fake
list: DH (P1), (P3); EP5/EPQ2 (P1); TW (P2), (P3); G (P3), (P4); N8/ζ_A (P1), (P2); BDR-deletion (P2), (P3); PT2 (P1),
(P2), (P3)), and (ii) run on every ζ_K inside Platt's verified range (|D| ≤ 400000, height ≤ 10⁸/|D|; real axis for
odd χ_D to |D| ≤ 3·10⁸ by Watkins, and the Landau region to |D| ≤ 10¹⁰ by Lu–Zaman–Zhao) it is consistent with the
verified zeros, i.e. it neither predicts an off-line zero there nor removes an on-line one.

*Protocol.*
1. List M's hypotheses. Mark each as (P1)–(P4), as an S-axiom, or as an extra input. Any extra input must be checked
   against ζ_K for every quadratic K (and, if M claims generality, every K): does ζ_K satisfy it? If some ζ_K does not,
   name the input; M is then not a P*-mechanism and KT53 does not apply (route to KT26/KT27/KT43 instead).
2. Run M on F = ζ_K, K = ℚ(√D), D an arbitrary fundamental discriminant. ζ_K satisfies every P* clause (§1.3), has
   degree 2, conductor |D|, Γ-factor Γ_ℝ(s)Γ_ℝ(s + a) (a = 0 for D > 0, a = 1 for D < 0), Λ-weights in {0, 1, 2}·log p,
   a(n) = #{𝔞 : N𝔞 = n}, N_F(T) ~ (T/π) log T.
3. Outcome (a): M breaks at a step. Name the step and the datum it uses that ζ_K lacks. The admissible list is: the
   Γ-factor is exactly Γ_ℝ(s) (d = 1, q = 1); the local factors are exactly (1 − p^{−s})^{−1} (Λ_F = Λ); a(n) = 1;
   N(T) ~ (T/2π) log T; conductor 1; the coefficients of 1/F are μ(n); the explicit formula has the single archimedean
   term of ζ. Each of these is a degree-1 / conductor-1 datum. By Thm 3.6 and Hamburger (§2), such data determine ζ
   uniquely, so M is a proof about ζ alone: its P* language is decoration, its calibration set is empty by theorem (KP 1999, CITED-SECOND), and
   the fakes method cannot test it. **Record: PASS (as a ζ-only proof), with the d = 1 step named.** It is then subject to
   KT1 (RH inserted) and KT11 (exactness) on its own terms.
4. Outcome (b): M goes through for every ζ_K. Then **M proves GRH for L(s, χ_D) for every D** (Z(ζ_K) = Z(ζ) ∪
   Z(L(χ_D))), i.e. it excludes every candidate off-line zero of §4.3, **and in particular it proves that L(s, χ_D) has
   no Siegel zero for any D.** The Siegel-zero consequence is the one that can be checked against the literature, because
   it is the one with a theory; the check:
   - "no Siegel zero" means L(β, χ_D) ≠ 0 for β > 1 − c/log|D| with an effective c; equivalently (Táfula l.50–52)
     |L'/L(1, χ_D)| ≪ log|D|, which gives L(1, χ_D) ≫ 1/log|D| (PROVED, standard: integrate L'/L from β to 1, or LZZ
     Cor. 1.3's route via Hoffstein's lemma), hence by the class number formula h(D) ≫ √|D|/log|D| effectively (PROVED,
     standard: h(D) = (w√|D|/2π) L(1, χ_D) for D < 0; FROM MEMORY for the constant). This is Siegel's bound made
     effective, strictly beyond Goldfeld–Gross–Zagier (effective, but only ≫ (log|D|)^{1−ε}; Beckwith l.35–38), beyond
     Granville–Stark (who reach it only under uniform abc; Táfula l.30–52), and it breaks the Iwaniec–Sarnak 50% barrier
     (CITED-ABS). It also makes Deuring–Heilbronn repulsion vacuous for every q (BGTZ Cor. 1.1 would be contentless).
   - So in case (b), **M must exhibit the step at which it excludes a real zero β₁ ∈ (1 − c/log|D|, 1) of L(s, χ_D) for
     a hypothetical D**, and that step must survive this test: it must not use Siegel's theorem (ineffective: LZZ
     l.110–112), it must not use GRH or density below the Landau region as an input, and it must produce an effective
     constant. If it cannot, M is a bug (KT26: it proves GRH(S₂ ∩ P*) without a ζ_K-specific step). **Record: FAIL** unless
     the Siegel-excluding step is written down and checked by the auditor against the five sources in the table.
5. There is no outcome (c): ζ_K satisfies all of P*, so M cannot "break because ζ_K is not a P* object".

*Calibration.* Every fake is excluded from the test's input class by §6, so KT53 is a test on genuine L-functions, not
on fakes. That is its point: P* has no fakes, so the only calibrators are the ζ_K, and running on them turns any
P*-mechanism into either a ζ-only argument or a GRH theorem for quadratic Dirichlet L-functions (in particular a
Siegel-zero theorem). The operational pass criterion above still applies to M's behaviour on the zoo: a P*-mechanism
that does not fail DH at (P1) or TW at (P2)/(P3), with the step named, has not passed.

*Kills no theorem.* Density for ζ_K (d = 2) is a theorem; the Landau–Page region is a theorem; Siegel is a theorem
(ineffective). KT53 kills only the claim "P* ⇒ no off-line zeros" when it is made without a named ζ-only step and
without a Siegel-excluding step.

### KT54 (rigidity blindness)

*Statement (a theorem, §2.4, resting on KP Thm 2 and Kaczorowski–Kulas 2007, Monatsh. Math. 150, both CITED-READ at
restatement/review level).* Every F ∈ S♯₁ is either P(s)L(s + iθ, χ*) with a single primitive character, or a
non-degenerate combination with ≫ T off-line zeros in every strip; the FE data do not distinguish the two. Hence every
statement valid throughout S♯ (or S♯₁) is satisfied by objects with off-line zeros, not only by DH, and **any mechanism
separating ζ from DH must use the Euler product or the pole, nothing from the functional equation.** The protocol
below operationalises this.

*Scope.* Any proposal whose inputs include FE-rigidity statements: Hamburger's theorem or its S♯ form; the KP structure
theorems for S♯₀, S♯₁, S♯₂(q = 1); the degree gaps; the standard twist's pole structure (Thm 3.1), the linear twist's
periodicity in degree 1, the nonlinear-twist transformation formulas (Thms 3.2–3.3); periodicity of a(n)n^{iθ};
"uniqueness of the FE up to Gauss multiplication"; the quantisation of λ_j; or any statement proved for all of S♯.

*Protocol.*
1. For each rigidity input, write down its hypothesis class. If the class is S♯ (or S♯_d), the input holds for DH
   (d = 1) or for EP5/EPQ2 (d = 2), both with ARB-certified off-line zeros (§5). Such an input carries no zero
   information; it may be used for bookkeeping (normalising θ_F, identifying q_F, bounding ∂_p), never as the step that
   excludes a zero.
2. The proposal must name the input it uses **beyond S♯**: (v) with ϑ < 1/2, Ramanujan (iv), integrality/positivity of
   Λ_F (P1), the pole (P3), or something else; and it must point to the line where that input enters the zero-location
   argument (not merely the identification of F).
3. Run the identification part of the proposal on DH verbatim. If every step goes through for DH, the proposal has
   identified DH's slot in S♯₁ (KP Thm 2) and nothing more. If the proposal's zero-exclusion step also goes through for
   DH, it has removed a certified zero (compare Shaughnessy, WALL-6 gate0 l.76–78) and is WRONG.
4. If the proposal uses (v) and reaches S₁: Thm 3.6 identifies F = ζ. The proposal is then a proof about ζ alone;
   record that, and apply KT53 to see whether its degree-2 version proves no Siegel zeros.

*Calibration.* DH for everything of degree 1; EP5/EPQ2 for degree-2 statements at conductor 20 (note the S♯₂ q = 1
classification does not apply to them; a degree-2 rigidity input used at conductor 20 has no classification theorem
behind it at all). TW, G, N8/ζ_A, BDR-deletion and PT2 are outside S♯ and are not calibrators for FE-rigidity inputs;
a proposal that "excludes" them has excluded them by axiom (i)–(iii), which is KT30's redundancy, not a zero argument.

*Kills no theorem.* All the cited theorems are theorems. KT54 denies only that they carry information about zeros.

---

## 8. Consequence for the programme

The fakes method, the programme's primary tool, works by exhibiting an object that satisfies a mechanism's hypotheses
and has an off-line zero. For P* in degree 1 that is impossible, and not for want of ingenuity: Kaczorowski–Perelli's
classification of S₁ (Kaczorowski–Perelli 1999, CITED-SECOND; Soundararajan's full proof CITED-READ) says the only degree-1 object with a Selberg functional equation, an Euler product and a pole is ζ
itself, so the calibration set of any degree-1 P*-mechanism is {ζ} ∩ {objects with an off-line zero}, which is empty
exactly when RH holds. In degree 2 and beyond, P* contains the Dedekind zeta functions and, as far as anyone can name,
nothing else with a pole besides ζ·L(s, χ_D) = ζ_K (Lemma R1; complete under Selberg's Conjecture B, open
unconditionally because S₂ is not classified, only its conductor-1 part is); a fake would have to be a ζ_K with an
off-line zero, i.e. a counterexample to RH or a GRH-violating zero of a quadratic L(s, χ_D), and no off-line zero of any
Dirichlet L-function is known; the one such zero the classical zero-free region cannot rule out near s = 1 is a
Landau–Siegel zero (real, of L(s, χ_D), never of ζ), which nobody has exhibited (none for |D| ≤ 3·10⁸ on the real
axis, none for q ≤ 10¹⁰ near s = 1, none for q ≤ 4·10⁵ anywhere to height 10⁸/q). Therefore any proof of RH from P* is one of two
things. Either it uses, somewhere, a datum that only ζ has (conductor 1, Γ_ℝ(s), Λ_F = Λ, a(n) = 1), in which case it is
a proof about ζ alone and P* is a way of describing ζ, not a hypothesis class; the fakes method is then silent by
theorem (KP 1999, CITED-SECOND), and the proof must be judged by exactness (KT11) and non-circularity (KT1) with no calibration available. Or
it uses only properties shared by every ζ_K, in which case it proves GRH for the whole class P* ⊇ {ζ_K : K quadratic}
(and, if it is uniform in the degree, for every Dedekind zeta function), and the second alternative would prove GRH for
every quadratic L(s, χ_D) and in particular settle the Siegel-zero problem, with effective class-number bounds
h(D) ≫ √|D|/log|D| as a corollary, far beyond Goldfeld–Gross–Zagier. Nothing in the literature read here offers a third route, and no mechanism in WALL-1 to WALL-6
reaches either alternative. The wall P* is therefore not a region where fakes have yet to be built; it is the region
where, by theorem (KP 1999, CITED-SECOND, in degree 1), fakes do not exist and the only available calibrators are the L-functions themselves.

---

## 9. What is not established

- KP 1999 (Acta Math.) and Goldfeld 1985 (BAMS) were not read: both hosts refused automated access. Every statement from
  them is quoted from the authors' later restatements (KP VII, for S₁) or from read secondary sources (Zaghloul 2019 for S♯₀ and S♯₁; Perelli 2016; Soundararajan 2003), and labelled CITED-SECOND.
  Hamburger 1921, Conrey–Ghosh 1993, Davenport–Heilbronn 1936, Granville–Stark 2000, Siegel 1935, Deuring 1933,
  Heilbronn 1934, Gross–Zagier 1986, Goldfeld 1976, Oesterlé, Low 1968, Purdy, Rosser, Languasco 2023, Bordignon,
  Jacobson–Ramachandran–Williams 2006 likewise.
- Kaczorowski–Kulas 2007 is CITED-READ only at the level of the zbMATH review (which contains a sign typo, flagged).
- Iwaniec–Sarnak 2000 is CITED-ABS.
- Lu–Zaman–Zhao (Feb 2026) is an unrefereed preprint; its Theorem 1.1 is a computation I did not reproduce.
- The S₂ inventory of §4.2 is complete only under Selberg's Conjecture B; unconditionally the classification of S₂ for
  conductor > 1 is open and an unknown polar element of S₂ cannot be excluded by anything read here.
- Lemma R1 and §1.3 are elementary and same-session; bb has not checked them. The script is an illustration, not a
  proof.
- The reading of P* in §1.2 (Re μ_j ≥ 0, finite order) is an interpretation of the dictionary's wording; if the lead
  intends a weaker (P2) the classification theorems do not apply as stated, and WALL-4 S §3.3 / WALL-5 D2 govern instead.
- Conrey–Iwaniec 2002 is FROM MEMORY here (one bridge sentence, §4.3); track W owns its statement, hypothesis and frontier.
- The "theorem" form of KT54 (§2.4, §7) rests on the zbMATH review's statement of Kaczorowski–Kulas's second result;
  the paper was not read, and whether its hypothesis admits the principal character is not checkable from the review.
- ζ(σ) ≠ 0 on (0, 1) is cited as the classical fact with its elementary η-series proof (§4.3; Titchmarsh §2.2, section
  number FROM MEMORY). The registry node RH.no_real_zero_unit_interval is mentioned only parenthetically (read; bb
  confirmed it on origin/main: status proved, closure_clean true, read-back independence "unverified"), so its read-back
  carries no weight in this memo.
- Nothing here constrains any zero of ζ or of any L-function. conjecture1_proved = False.

## 10. Reproduce

```sh
cd wall7/R/out && python3 r1_lambda_weights.py > r1_lambda_weights.txt   # < 1 s, pure Python
```
Sources: `refs/` (see `SOURCES.md`). No Lean, no git, no harness or Telperion file touched; the fakes library was only
read for the fake names and descriptions, and the missions registry only for one node's TOML.

## Lead notes applied (2026-10-15, after the first submission)

Pre-change copies: `out/rigidity_pre_leadnotes.md`, `out/SOURCES_pre_leadnotes.md`. Three messages from the lead
(contrarian frame; bb's binding precision points; KT53/KT54 scope), applied as follows.
1. **Growth condition first (bb).** §0 item 1 and §1.3 now state, before anything else, that P* ⊆ S needs axiom (v)'s
   bound b(n) ≪ n^ϑ, ϑ < 1/2, which P* does not state, and that non-negativity of the local data plus Ramanujan supply it
   (a(p^k) ≥ b(p^k) ≥ 0). Only then are the Kaczorowski–Perelli theorems invoked.
2. **Degree 2 is "what is known", not "what is classified" (bb).** §4.1 retitled and opened with the open status of KP's
   conjecture; §4.2 now says the nameable polar elements of S₂ are ζ·L(s + iθ, χ), with Lemma R1 sorting them by P*'s
   integrality clause, and records the two possible readings of (P1) with the note that nothing downstream depends on
   which is taken.
3. **"Siegel zero" and "off-line zero" kept apart (bb).** §0 verdict and item 4, §4.3 (retitled), the §6 Landau–Page
   row and §8 now say: every GRH-violating zero of L(s, χ_D) is a candidate off-line zero of ζ_K; the exceptional
   (Siegel) zero is the real zero near 1 surviving the classical zero-free region, the one with a theory, and the one
   Conrey–Iwaniec exclude. KT53 outcome (b) reads "proves GRH for L(s, χ_D), in particular no Siegel zero".
4. **Rigidity reading (contrarian).** §0 item 2, §2.1 and §2.3 state Hamburger and KP as rigidity statements: every
   fake must break the functional equation (with its continuation) or the Euler product (with Ramanujan), with the
   per-fake breakdown (DH keeps an FE at conductor 5 and breaks multiplicativity, etc.).
5. **ζ-side signature of a Siegel zero (contrarian).** §4.3 adds the bridge sentence to track W: a Siegel zero is a zero
   of L(s, χ_D), hence of ζ_K, never of ζ (classical: ζ(σ) < 0 on (0, 1), proved inline; the registry node RH.no_real_zero_unit_interval is mentioned
   parenthetically only); Conrey–
   Iwaniec run backwards says a Siegel zero would force ζ's zeros to be abnormally regular, so the ζ-side signature is
   an ordinate anomaly, not a zero. W's frontier is not duplicated.
6. **KT53 hypothesis scope (contrarian C4).** §7 states that "under QRH(0.6)" is a hypothesis on ζ only; assuming it for
   ζ_K would exclude a Siegel zero by hypothesis and make the test vacuous, and no replacement calibration object exists.
7. **Operational "passes the calibration set" (PLAN.md Closure).** §7 KT53 now uses PLAN's definition: fails each zoo
   fake at exactly the axiom it breaks, with the step named, and is consistent with the verified ζ_K zeros.
8. **KT54 as a theorem (contrarian).** §2.4 and §7 state the dichotomy (A)/(B) for S♯₁ from KP Thm 2 and KK's two
   results: every non-degenerate combination, not only DH, has ≫ T off-line zeros, so S♯-rigidity is maximally
   zero-blind and separating ζ from DH must use the Euler product or the pole. Two corrections to PLAN.md's wording are
   recorded: KK 2007 is Monatsh. Math. 150 (not Acta Arith.), and the review's hypothesis covers every N ≥ 2
   pairwise-inequivalent combination with non-zero Dirichlet-polynomial coefficients, stronger than "generic".
9. §9 gained three caveats (Conrey–Iwaniec FROM MEMORY; the KK review basis of KT54; the registry node's read-back
   independence field). `SOURCES.md` gained the Conrey–Iwaniec and registry-node rows.
10. **bb review PASS (md5 febe6e21…), one nit applied in place:** Kaczorowski–Perelli 1999 is labelled CITED-SECOND
   inside every sentence that states degree-1 emptiness (verdict, §0 items 2 and 4, the §2 heading, Corollary R0, §2.3,
   §2.4, §5, the §6 S₁ row, §7 KT53 twice, §8 three times), the label being acceptable because Soundararajan's full
   proof (`refs/sound_deg1_math0306300.txt`) was read. bb re-derived Lemma R1 and §1.3 (the (v) step works because
   every coefficient of exp(Σ m_j T^j/j) is non-negative, so m_k/k ≤ a(p^k)) and marked both PROVED; every quotation
   was checked against refs/ at the cited lines; the KK review's "≪ T" is confirmed a typo.
11. **bb nits R-N5 and R-N6 (second re-check, of the state bb hashed as md5 522bf5c2…, i.e. after the lead notes and
   before the KP-1999 label):** (R-N5) V♯₁'s dimension in §2.4 now reads q/2 if ξ = −1 and (2q − 1 − η)/2 ≈ q otherwise,
   as KP Thm 2(iv) states, instead of "≈ q/2". (R-N6) ζ(σ) ≠ 0 on (0, 1) is now cited as the classical fact with its
   elementary η-series proof (Titchmarsh §2.2), and the registry node RH.no_real_zero_unit_interval is mentioned only
   parenthetically (bb confirmed it on origin/main: status proved, closure_clean true, read-back auditor
   blind-auditor-b7-last-mile-2026-09-21, independence "unverified"), so its read-back carries no weight (§4.3, §6, §9,
   SOURCES.md rows 25b–25c).
