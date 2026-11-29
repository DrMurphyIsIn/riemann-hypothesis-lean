# SQ-2 track lam: pre-registration (written 2026-11-05 before any computation; never changed afterwards)

Track: lam (classification of genuine proper arithmetic varieties with commuting Frobenius lifts, Borger λ-structures).
Binding: sq2/RULES.md eac63f88, sq2/PLAN.md v2.1 (§3 in force), KT81 by reference. conjecture1_proved = False.
Mode: literature + theory; computation is light and only CONFIRMATORY of formulas proved on paper first. Nothing here is progress on RH.

## 1. Predictions (each with its falsifier)

P1 (existence classes). Over base ℤ (Λ_ℤ: ψ_p for all p, or all p ∤ M), the proper flat λ-schemes of finite type on record at
source will be: toric varieties and their Λ-quotients (Chebyshev line, group-invariant subrings), finite étale/zero-dimensional
Λ-schemes (sub-Λ-rings of products of ℤ[x]/(xⁿ−1), Borger–de Smit), and products/colimits of these; NO curve of genus ≥ 1 over
ℤ[1/M] (Borger 0906.3146 §2.9, read) and NO abelian scheme over ℤ[1/M]. Over base O_K (E-typical Λ_{O_K}, ψ_𝔭 for primes 𝔭 of O_K
of good reduction): CM abelian schemes with ψ_𝔭 = π_𝔭 (Borger §7.9, read; Gurney for the elliptic case) and their quotients
(Lattès ℙ¹ = E/Aut E), plus base changes of the ℤ-classes. Falsifier: a source exhibiting a proper λ-scheme of positive genus
over ℤ[1/M], or a non-CM, non-toric smooth proper Λ_{O_K}-scheme of positive dimension.

P2 (graph intersections, CM class). On E ×_{O_K} E, Γ_α ∩ Γ_β = E[α−β] (the (α−β)-torsion subgroup scheme), geometric
intersection number N(α−β). The normalised geometric Gram N(α−β)/√(NαNβ) = |u−1|²/|u|, u = α/β: it obeys the dilation law
EXACTLY (a function of α/β), has rank ≤ 4 and signature (1,3) on every window (G = x yᵀ + y xᵀ − 2 Re(z z*)), and its
primitive part (orthogonal to the two hyperbolic classes Nα, 1) is −2|Σ c_α α|²: ζ_K-blind, Hecke-character content only.
Falsifier: a window on which the exact Gram N(α−β) has rank > 4, or the computed signature is not (1,3) (modulo kernel).

P3 (arithmetic Gram, canonical metrics). With Néron/cubical (canonical) metrics on the symmetric bundles O(Γ_α) and a symmetric
canonically metrised polarisation Ĥ, every triple product Γ̂_α·Γ̂_β·Ĥ on E×E (and the analogous (2k+1)-fold product on E^k×E^k)
is 0, by [n]^* scaling (n^{2(g+1)} against deg[n] = n^{2g}). So the "archimedean part fixed by the geometry" makes the Gram
of graph classes identically zero at every level. Falsifier: a correct source computation giving a non-zero canonical-metric
intersection number of three symmetric cubically metrised classes on an abelian scheme.

P4 (torsion-divisor / "elliptic Habiro" family, CM class). The dilation-structured classes on the arithmetic SURFACE E/O_K are the
primitive 𝔞-torsion multisections T_𝔞 (the genus-1 twin of W2's cyclotomic C_d). Prediction: finite part
(T_𝔞 · T_𝔟)_fin = φ_K(𝔞)·log N𝔭 if 𝔟 = 𝔞𝔭^k (k ≥ 1, 𝔭 of good reduction), 0 if 𝔞/𝔟 is not a prime power (Lubin–Tate formal
O_𝔭-module of height 1 at every good prime, split or inert). So the finite part carries exactly Λ_K(𝔞/𝔟) — the prime side of
ζ_K up to the Euler factor (1 − N𝔭^{−1})^{−1/2} after degree normalisation — the ζ_K analogue of W2 §2.1/§3. Prediction for the
full Arakelov pairing (admissible/Arakelov metric, good reduction everywhere): T_𝔞 ≡ φ_K(𝔞)·Ō numerically (Néron–Tate height of
torsion = 0 + Faltings–Hriljac), so the Gram of t_𝔞 = T_𝔞/φ_K(𝔞) is the constant matrix Ō²·J: rank 1; the finite Λ_K-part is
cancelled EXACTLY by the archimedean part (product formula for elliptic units), as in W2 §5.1 for cyclotomic units.
Falsifier: a numerical check (division polynomials over ℚ(i), 𝔞, 𝔟 coprime to 2) in which the resultant valuations at a good
prime 𝔭 differ from φ_K(𝔞) log N𝔭 on a pair with 𝔟 = 𝔞𝔭^k, or are non-zero on a pair with 𝔞/𝔟 not a prime power.

P5 (toric class). Γ_m·Γ_n = m + n on ℙ¹×ℙ¹ (bidegree), the intersection scheme being {0, ∞ with multiplicity min(m,n)} ∪ μ_{|m−n|};
the arithmetic part is heights of roots of unity under the chosen metric: ζ-blind (M1 §30, W2), rank ≤ 2 in ĈH¹(ℙ¹_ℤ) (W2 §5.1).
Falsifier: none needed beyond the record (CITED-RECORD).

P6 (L-function seen). Toric: ζ only through the index monoid (ℕ) and the cyclotomic lengths Λ(n/m) (W2), mirrored at ∞.
CM: ζ_K only through (a) the index monoid Σ N(α)^{−s} = w ζ_K(s) (class number one) and (b) the hyperbolic plane (the two
"pole" classes Nα, 1) and the torsion multisection finite part Λ_K(𝔞/𝔟); the primitive part of any graph Gram sees only the
Hecke character ψ (|Σ c_α α|²). Therefore S1 (ζ-content) is met in NO λ-class by a primitive-part pairing, and S2 (genuine
Hodge index) is met in the CM class vacuously (Gram ≡ 0 or ≡ const) — the two cannot be met together within Borger's framework.
Falsifier: an λ-class whose graph or torsion Gram has a primitive part depending on Λ_K(𝔞/𝔟) with a non-trivial sign theorem.

## 2. K3 (calibration) pre-registration
DH, EP5, Weng's W, W_T: the objects of this track (λ-schemes and their intersection numbers) take no L-function as input, so
every clause is UNDEFINED except where the index monoid or the Hecke character enters:
- DH: UNDEFINED (no λ-scheme has DH's Dirichlet coefficients as degrees or as Hecke values).
- EP5 (S4, ℚ(√−5), class number 2): the CM design is DEFINED. E with CM by ℤ[√−5] is defined over H = K(i); End(E)-graphs give
  the principal-class Gram, index monoid Σ_{α ∈ ℤ[√−5]∖0} N(α)^{−s} = (Epstein of m²+5n²)·|O_K^×| = EP5-type; the full isogeny-class
  family (graphs E_i → E_j for all ideals) gives ζ_K. Prediction: BOTH targets fail at the SAME step (S1: the primitive part of the
  geometric Gram is |Σ c ψ(𝔞)|², ζ-blind, and the canonical-metric arithmetic Gram is 0), so the construction does not separate
  EP5 from ζ_{ℚ(√−5)}: that is an item-6 failure recorded as such, not a pass. The memo will say which target each formula computes.
- Weng's W, W_T: UNDEFINED (not Hecke L-functions of an imaginary quadratic field; no CM object has them as degree data).

## 3. What computation, if any
Only a confirmatory exact check of P4's finite-part formula on a small table (ℚ(i), E: y² = x³ − x or y² = x³ + x, division
polynomials, resultant valuations at split and inert primes, ideals of norm ≤ ~50), and a rank/signature check of P2's Gram on a
window. No parameter is fitted. If run, scripts and outputs go in lam/out/ with md5s in the memo.
