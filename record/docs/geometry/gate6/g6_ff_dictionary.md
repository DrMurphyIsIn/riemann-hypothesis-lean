# Gate 6: the function-field Hodge-index dictionary

Date 2026-10-12. Agent of session 23. This is AI work and has not been reviewed. conjecture1_proved = False. RH for curves
is Weil's theorem, and this memo only translates it into the programme's objects. Nothing here is progress on RH for ζ.
Code and outputs are in `gate6/ffdict/`: `curves6.py`, `dictlib.py`, `t1_ns.py` … `t4_window.py`, and `out/*.json`.

Labels: PROVED means a proof sketch is given here or the result is a standard theorem with a citation. COMPUTED means it
was checked exactly (integer or Fraction arithmetic) or in float64/mpmath on the test bed. CONJECTURED means unchecked.

## The dictionary

Notation. C is a curve over F_q of genus g, and ℓ = log q. F is Frobenius, α_j are its eigenvalues on H¹, and
z_j = α_j/√q. The power sums are c_k = Σ z_j^k, and r is the number of distinct z_j. Γ_n is the graph of F^n; Γ_{−n} is
its transpose. f₁ = pt × C and f₂ = C × pt. The normalised classes are e_n = q^{−|n|/2} Γ_n. Weil's Toeplitz form is
T[m,n] = c_{|m−n|}, and exp1's restricted Weil form is W_L = ℓ·T_n with n = ⌈2L/ℓ⌉.

| Weil's proof (NS(C×C) ⊗ R) | Arda programme object | status |
|---|---|---|
| Graph Γ_n of F^n (n ∈ Z; transposes give n < 0) | the Zak-fibre slot n (shift by nℓ) of the test function g | PROVED, COMPUTED |
| Intersection Γ_m·Γ_n = q^{min} N_{\|m−n\|} (fixed points of F^{\|m−n\|}, inseparable multiplicity q^{min}) | prime-side coefficient: q^{−k/2}N_k = q^{−k/2}·Λ_C(q^k)/ℓ, plus pole part | PROVED; exact for 20 curves |
| Self-intersection Δ² = Γ_n²/q^n = 2 − 2g (adjunction) | genus term (2g − 2)ℓ f(0), the analogue of the archimedean term | PROVED |
| Fibre degrees D·f₁, D·f₂ | the two pole functionals: on each Zak fibre the values at s = 0 and s = 1 (all lifts 2πik/ℓ); the k = 0 lift is ĝ(±i/2) | PROVED; explicit formula matched to 1e−9 |
| Hyperbolic plane ⟨f₁, f₂⟩ and the term 2(D·f₁)(D·f₂) | the pole terms ℓΣ_k (q^{k/2} + q^{−k/2}) f(kℓ) | PROVED, COMPUTED |
| Primitive part γ_n = Γ_n − q^n f₁ − f₂, with ⟨e_m′, e_n′⟩ = −c_{\|m−n\|} | **minus** Weil's Toeplitz form T, so the restricted form W_L is −ℓ × (primitive Gram), fibrewise | PROVED; exact for every object |
| D² (whole graph span) | prime side minus genus term: ℓ∫D_x² = primes − (2g − 2)ℓf(0) | PROVED, COMPUTED |
| Lefschetz trace formula | Weil explicit formula (zeros = poles − (primes − genus)) | PROVED, COMPUTED |
| H⁰, H² (Frobenius eigenvalues 1, q) | poles of ζ_C at s = 0, 1 | PROVED |
| H¹ (eigenvalues α_j) | the zeros and the Toeplitz measure Σ_j δ_{z_j} | PROVED |
| Hodge index: signature (1, ρ − 1) on the span | T ⪰ 0 on every window (Weil positivity) | PROVED (theorem); signature COMPUTED exactly for 20 curves |
| Castelnuovo-Severi D² ≤ 2(D·f₁)(D·f₂) | Σ_j \|ĝ(γ_j)\|² ≥ 0, i.e. bᵀTb ≥ 0 with b_n = a_n q^{\|n\|/2} | PROVED (exact identity); 6000 random integer divisors pass |
| Ample class H = f₁ + f₂, with RR on the surface | **the source of the sign** | PROVED (classical) |
| Rank of the graph span = 2 + r | rank T_n = min(n, r) | PROVED; COMPUTED exactly |
| Cayley-Hamilton divisor Σ Q_n Γ_n ≡ q^g h f₁ + h f₂ (h = #J(F_q)) | the exact kernel P(Frob)·φ of exp1 | PROVED; exact for all objects |
| Finite rank of NS (r ≤ 2g) | window singular for L > rℓ/2 (= g log q iff r = 2g) | PROVED; COMPUTED (repeated-eigenvalue curve: L > ℓ) |
| Off-circle eigenvalue pair | positive primitive direction, i.e. Hodge index violated; count = number of off-line pairs | COMPUTED (fakes, DH) |
| — (no geometric counterpart) | de Branges phase Gram at σ = (1+d)/2: exactly (ℓ/2)·T ∘ [q^{−d\|m−n\|/2}] while σ > β_max | PROVED; COMPUTED to 1e−15 |
| d → 0 limit of the de Branges phase Gram | Weil's T restricted to **on-line** zeros; it equals T iff RH for that function | PROVED (sketch); COMPUTED |
| de Branges norm (|E|^{−2}) Gram, × (σ − ½) | Toeplitz of Σ w_j δ_{z_j} with w_j = 1/(2ℓ∏_{i≠j}\|z_j − z_i\|²): Weil's support, wrong weights | PROVED (residues); COMPUTED |

**The single ingredient that produces the sign is the ample class.** H = f₁ + f₂ has positive degree on every nonzero
effective divisor, and Riemann-Roch on the surface converts D² > 0 into an effective multiple of ±D. That is the Hodge
index theorem. The fibration supplies the hyperbolic plane, and hence which part is "pole" and which "zero". Finite NS
supplies the exact kernel. Neither of these produces a sign.

## 1. The Néron-Severi side (task 1)

**Intersection numbers (PROVED).** Take m, n ≥ 0. A point of Γ_m ∩ Γ_n is an x with F^m x = F^n x, which is the same as
F^{m−n} x = x. F^n is purely inseparable of degree q^n, so each such point has multiplicity q^{min(m,n)}, and the
fixed points of F^k are transverse. This gives Γ_m·Γ_n = q^{min} N_{|m−n|}. For a graph against a transpose,
Γ_{−m}·Γ_n = N_{m+n}. The fibre degrees are Γ_n·f₁ = 1 and Γ_n·f₂ = q^n (swapped for transposes). Here
N_k = q^k + 1 − Σα_j^k, and N_0 = 2 − 2g.

**Primitive projection (PROVED).** For a class D put d₁ = D·f₁, d₂ = D·f₂ and D′ = D − d₂f₁ − d₁f₂. Then D′ is
orthogonal to both fibres and D′·E′ = D·E − d₁(D)d₂(E) − d₂(D)d₁(E). Substituting the intersection numbers:

  ⟨Γ′_m, Γ′_n⟩ = q^{max} + q^{min} − q^{(m+n)/2}c_{|m−n|} − (q^m + q^n) = −q^{(|m|+|n|)/2} c_{|m−n|},

and the same holds when the classes are transposes. So **⟨e′_m, e′_n⟩ = −T[m,n] exactly**: the primitive part of the
graph span, normalised by q^{−|n|/2}, is minus Weil's Toeplitz form. The fibre terms q^{max} + q^{min} become
q^{k/2} + q^{−k/2} after normalisation (k = m − n). These are exactly the pole coefficients in exp1's explicit formula.

**Rank and signature (PROVED and COMPUTED exactly).** Under RH, T = VV* with V_{n,j} = z_j^n. So the primitive Gram is
negative semidefinite of rank r, where r is the number of distinct z_j. Tate's semisimplicity theorem makes this
dim Q[F] (Tate, Invent. Math. 2 (1966) 134–144, Crossref-verified). The full span therefore has rank 2 + r and
signature (1, 1 + r) = (1, rank − 1).

The exact check used congruence diagonalisation over Q with Sylvester's law on the 20 curves of the test bed:
- genus 1 to 4, q = 2, 3, 5, 7;
- supersingular curves E2_ss, E3_ss, E5_ss, E7_ss, G2_F2_ss and G2_F3, and ordinary curves at every q;
- a curve with a repeated eigenvalue, G2_F7_rep, y² = x⁵ + 3x² + 6x + 3 over F₇, with P = (1 − 2T + 7T²)².

Every P comes from point counts of an explicit model. N_{g+1} and N_{g+2} were held out as a check, and all 20 passed.
The window was Γ_n for |n| ≤ 2g + 1. For every curve:
- the full inertia is (1, r + 1, rest);
- the primitive inertia is (0, r, rest);
- the identity ⟨Γ′_m, Γ′_n⟩ = −q^{e}s_{|m−n|} holds entry by entry (`out/t1_ns.json`).

For G2_F7_rep the rank is 4, not 6.

**Fakes (COMPUTED).** These are configurations with the same degree and functional equation that are not curves. In
every case below, the number of positive primitive directions equals the number of off-line pairs:
- FK1 (q = 2, P = 1 + 3T + 2T²) gives full inertia (2, 2).
- FK2 (q = 3, an integer quadruple off the circle) gives (3, 3).
- The s3 fake FK4 gives primitive (2, 2).
- The DH controls give primitive positive counts DH1 = 2, DH2 = 2, DH3 = 1.

FK3 = (1 − 2T + 2T²)² over F₂ has all |z| = 1 but N₁ = −1. It **passes** Hodge index, with signature (1, 3). It fails
only effectivity: Γ₁·Δ = N₁ < 0 is impossible for two distinct irreducible curves. So Hodge index sees exactly the
positions, which is what the gate-5 filter asks of a sign.

**Are the fibre classes exactly the pole terms? Yes, fibrewise.** On a Zak fibre x, D_x = Σ_n g(x + nℓ)e_n. Then
D_x·f₁ = Σ g(x + nℓ)q^{−n/2} and D_x·f₂ = Σ g(x + nℓ)q^{n/2}. Poisson summation gives

  ℓ∫₀^ℓ 2(D_x·f₁)(D_x·f₂)dx = ℓΣ_k (q^{k/2} + q^{−k/2}) f(kℓ) = Σ_{j∈Z}[f̂(2πj/ℓ − i/2) + f̂(2πj/ℓ + i/2)],

which is the sum of Weil's pole terms over every lift of the poles s = 0, 1. The classical pair ĝ(±i/2) is the j = 0
mode. The other identities are:
- ℓ∫D_x² = primes − genus term;
- the zero sum = −ℓ∫D′_x².

The check (`t2_cs.py`, float64) used a smooth bump g with L/ℓ = 0.4, 1.3 and 2.7 on six curves, including g = 4 and the
repeated-eigenvalue curve. The direct zero sum Σ_{j,k}|ĝ(γ_j + 2πk/ℓ)|² over 301 lifts matched the NS-side
"poles − D²" to a relative error of 4e−10 to 1.3e−8. The NS pole and prime pieces matched the explicit-formula pieces to
about 1e−9.

## 2. Castelnuovo-Severi and the sign (task 2)

**The inequality (PROVED; Mattuck-Tate, Abh. Math. Sem. Hamburg 22 (1958) 295–299; Grothendieck, J. reine angew. Math.
200 (1958) 208–215; both Crossref-verified).** Let D be a divisor on C₁ × C₂ with d₁ = D·f₁ and d₂ = D·f₂. Then
D² ≤ 2d₁d₂. Hartshorne GTM 52, Ch. V Ex. 1.9 and 1.10 derives RH for curves from it (citation from memory).

**Proof sketch.** Take H = f₁ + f₂, which is ample with H² = 2. D′ = D − d₂f₁ − d₁f₂ satisfies D′·H = 0, so Hodge index
gives D′² ≤ 0. Since D′² = D² − 2d₁d₂, the inequality follows.

Hodge index itself comes from two facts:
- **RR on the surface:** if E² > 0 then h⁰(nE) + h⁰(K − nE) ≥ ½n²E² + O(n), so nE or K − nE is effective for large n.
- **Ampleness:** an effective nonzero divisor has positive H-degree.

These two contradict E·H = 0. Weil's original route used Rosati positivity Tr(ξξ′) > 0 on the Jacobian, whose sign is
the ample theta polarisation. That is the same ingredient (from memory: Weil 1948, *Sur les courbes algébriques et les
variétés qui s'en déduisent*).

**Translation (PROVED, exact identity).** Let D = Σa_nΓ_n with integer a_n. Then

  D² − 2d₁d₂ = −Σ_{m,n} a_m a_n q^{e(m,n)} s_{|m−n|} = −bᵀTb,  where b_n = a_n q^{|n|/2}.

So Castelnuovo-Severi on graph divisors is T ⪰ 0 on the window. Letting the window grow, Carathéodory-Toeplitz gives
|c_k| ≤ c₀ = 2g for all k, which forces |z_j| = 1: that is RH for C. The identity was checked exactly on 300 random
integer divisors per object (`out/t2_cs.json`):
- On all 20 curves there were 0 violations. The minimum gap 2d₁d₂ − D² was ≥ 0, with equality reached for E3_ss.
- FK1 failed 121 times out of 300, and FK2 failed 144 times.
- Explicit violators exist. For FK1, D = Γ₃ − Γ₃ᵗ has D² = 0 > −98 = 2d₁d₂.
- FK3 (on the circle) never failed.

**Which ingredient makes the sign? Ampleness of f₁ + f₂, fed through Riemann-Roch.**
- The fibration (the product structure) chooses the hyperbolic plane, and so the pole/zero split, but it carries no sign.
  The plane has signature (1, 1), and FK1 has the same fibration data and fails.
- Finiteness of NS is irrelevant to the inequality: Hodge index holds on every finite-dimensional subspace. It produces
  task 4's kernel, not the sign.
- Riemann-Roch alone is a count and is sign-blind. It becomes a sign only because the effective divisors it produces must
  have positive degree against an ample class.

## 3. The de Branges conjecture (task 3)

Set σ = (1 + d)/2, E_σ(z) = ξ_C(σ − iz) and r = q^{−d/2}. Over one period of t (one Zak fibre) there are three candidate
"Gram matrices" (`t3_debranges.py`; trapezoid rule with 2¹⁴ nodes, exponentially accurate). The objects were 9 curves,
FK1, FK2, FK4 and DH2, with d from 0.4 down to 0.01.

**(B) Phase Gram: the conjecture holds, with no rescaling (PROVED).** The de Branges phase satisfies
φ′_σ(t) = πK(t,t)/|E(t)|² = Re ξ′/ξ(σ + it) = τ_d(t)/2. Expand
ξ′/ξ = gℓ + ℓΣ_{m≥1}(rz_j e^{−iℓt})^m. When every |rz_j| < 1, that is σ > β_max, its Fourier coefficients are exactly
(ℓ/2)r^{|k|}c_k. Hence

  Toeplitz(τ_d) = W_L ∘ A_d,  A_d[m,n] = q^{−d|m−n|/2},

so the d-ladder Gram is the restricted Weil form Hadamard-multiplied by the Abel/Poisson kernel. A_d ⪰ 0, so Schur's
product theorem gives T ⪰ 0 ⇒ ladder positive at every d. That is "Hodge index ⇒ ladder" for curves. As d → 0 the Gram
tends to W_L, with error O(d). Checks:
- The formula agreed to ≤ 6e−15 on all curves.
- The entrywise distance to T halved with d: E2_ss 0.283 → 0.147 from d = 0.02 to 0.01.

**But the limit is Weil's form only under RH (PROVED, sketch).** ξ is real on the critical line, so Re ξ′/ξ(½ + it) = 0
except at zeros. The limiting phase measure is therefore π·Σ over **on-line** zeros only. Off-line pairs cancel in the
limit. When σ < β_max the series flips and the true Gram departs from the continuation (ℓ/2)r^{|k|}c_k. For fakes it
converges to the on-line part of T, which is PSD, and its negative eigenvalue dies like d:
- FK1: −0.0312 at d = 0.01, against −0.0624 at d = 0.02.
- DH2: −1.03 at d = 0.01. At d = 0.2 and 0.4 it is PSD, because there σ > β_max = 0.5505.
- The distance to the on-line form → 0 linearly: 0.0074 for FK1, 0.020 for FK4 and 0.145 for DH2 at d = 0.01.

**Exact statement.** Weil's T is the analytic continuation in σ of the phase Gram from the zero-free region. It is the
actual limit iff the function satisfies RH. The sign information at small d is O(d) and is lost in the limit.

**(A) Norm Gram |E_σ|^{−2} (Bernstein-Szegő): the scaling is (σ − ½), but the weights are wrong.** Residues give
(σ − ½)μ_k → Σ_j w_j z_j^k with w_j = 1/(2ℓ∏_{i≠j}|z_j − z_i|²) for simple zeros:
- Convergence is linear in d (G4_F7: 0.0102 → 0.0050).
- The weights are equal only for genus 1 or equispaced eigenvalues (G2_F3). There the normalised limit is Weil's T, with
  deviation → 0.
- Otherwise the normalised limit differs from T by O(1): 0.44 for G2_F5, 0.23 for G3_F5, 0.59 for G4_F7.
- A repeated eigenvalue changes the scaling exponent, which is not computed here.
- The norm Gram is PSD for every configuration (|E|^{−2} > 0), so it is sign-blind. It fails the positions filter.

**(C) The s3 Schur-Cohn kernel matrix** equals Toeplitz_{2g}(μ)^{−1} (Christoffel-Darboux/Bernstein-Szegő; checked to
≤ 9e−11 whenever the roots lie inside the disc). It is (A) inverted and inherits A's weights. Unscaled it tends to 0 like
d.

**Fibre classes are absent** from all three, because ξ_C has the pole factor removed. Using ζ_C instead formally adds
−(ℓ/2)(q^{k/2} + q^{−k/2})r^{|k|} to (B). This makes the phase Gram equal to −(ℓ/2) × (the full normalised graph Gram)
∘ A_d. That is an algebraic identity of coefficients; the series diverges for σ < 1 (not computed further).

## 4. Finite rank, exact kernel, window (task 4)

**Dictionary entry (PROVED; COMPUTED exactly).** finite NS rank of the graph span (2 + r, r ≤ 2g) ⟺ rank T_n = min(n, r)
⟺ an exact kernel from n = r + 1 ⟺ the restricted Weil form is singular for L > rℓ/2.

The kernel is the minimal polynomial of F applied to the window. The divisor Σ_n Q_nΓ_n, with
Q(x) = ∏(x − α_j) = x^{2g}P(1/x), is numerically **q^g h f₁ + h f₂**, where h = P(1) = #J(F_q). This was checked exactly
by intersecting with every basis class, for all 23 integer objects. It is exp1's P(Frob)·φ.

exp1's "beyond g log q" is the case r = 2g. **Correction:** the threshold is rℓ/2. G2_F7_rep (r = 2, g = 2) is singular
from n = 3, that is L > ℓ: its floor ℓλ_min(T_n) = 7.784, 4.842, 0, 0, …, against the 2ℓ that exp1's wording gives.

Cross-check against exp1: the floors reproduce exp1's table. For example E5_ord gives 3.2189 and 1.0596, then 0.

Finite rank is **position-blind**. The fakes FK1–FK3 also have exact kernels at n = r + 1 and fibral Cayley-Hamilton
divisors, because the identity is algebraic. Finite rank is a finite-type property, not a sign. For ζ there is no
analogue (exp1 §7; g5 genus memo).

## 5. What this says about the programme

1. The restricted Weil form is not merely analogous to Hodge index: it **is** the primitive intersection form of
   Frobenius graphs, with the sign flipped and normalised by q^{−|n|/2}. Prime side = graph intersections, pole terms =
   fibre classes, genus term = Δ², explicit formula = Lefschetz.
2. The sign comes from one place: an ample class whose positivity on effective cycles is transported by Riemann-Roch.
   A Spec Z analogue needs both a surface carrying the scaling graphs and an ample class on it. The fibration and finite
   NS are bookkeeping.
3. The gate-5 conjecture is settled in the curve case.
   - The de Branges/time-delay Gram equals Weil's form Hadamard-multiplied by the Abel kernel, exactly while no zero lies
     right of σ.
   - Its d → 0 limit equals Weil's form iff RH holds; otherwise the off-line zeros vanish from the limit.
   - So the de Branges family has Weil's shape. Its positivity is inherited from Hodge index through Schur's product
     theorem, never the reverse, and the limit by itself carries no sign.
4. The norm-type de Branges Gram has Weil's support but not Weil's weights, and is PSD for every configuration.

## Citations

- Crossref-verified:
  - Mattuck-Tate 1958, DOI 10.1007/bf02941959.
  - Grothendieck 1958, DOI 10.1515/crll.1958.200.208.
  - Tate 1966, DOI 10.1007/bf01404549.
  - Lagarias, Acta Arith. 120 (2005) 159–184, DOI 10.4064/aa120-2-4.
- From memory:
  - Weil 1948 (Hermann).
  - Hartshorne GTM 52 V.1.9 and Ex. 1.9–1.10.
  - de Branges, *Hilbert Spaces of Entire Functions* (1968).
  - Gohberg-Semencul (1972) and the Bernstein-Szegő/Christoffel-Darboux formulas.
  - Schur's product theorem.
  - Krein-Langer (via the e9 memo).

## Reproduce

Run with `[local engine dir]/venv/bin/python` in `gate6/ffdict/`, BLAS pinned to one thread:

```
curves6.py; t1_ns.py; t2_cs.py; t3_debranges.py; t4_window.py
```

Each step takes under 20 s. No Lean, no repository edits, nothing in `[local path] auditor's tree` touched.
