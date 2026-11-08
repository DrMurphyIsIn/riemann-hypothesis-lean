# NIP-1 T2: Arb certification of the Conrey–Li witness. CERTIFIED. Not RH progress.

2026-11-03, nip1-scope, on the user's word ("Run T2"). Script t2_conrey_li_arb.py (md5 8e0fef94835b01d4c6aa4f4745e82dd7) → t2_conrey_li_arb.out (md5 920c7612c838946859c6cf08d72719dd);
python-flint 0.6.0 (Arb ball arithmetic), 450 bits, wall time 0.06 s, BLAS pinned to 1 (irrelevant to flint, set anyway).

## What is certified (all balls, comparisons certain in Arb's sense)
- (Z) Interval Newton (Moore): the box T₀ = 111.0295355 ± 10⁻⁶ has a certified sign change of Ξ(t) := ξ(1/2 + it) at its ends,
  and N(T) ⊂ int T at every step (4 steps, contraction 10⁻⁶ → 10⁻²¹ → 10⁻⁴³ → 10⁻⁸⁸ → 10⁻¹³²), so T₀ contains exactly one zero t*
  of Ξ, enclosed by T = 111.02953554316967452465645030994435041534596839007305684619079476550554454175989221401886… ± 2.3·10⁻¹³².
  ρ := 1/2 + it* is a zero of ξ on the critical line by construction (Ξ is real-valued: ξ(s) = ξ(1−s) and ξ(s̄) = conj ξ(s)).
  The enclosure of ξ(ρ) over the box contains 0 (radius 2.6·10⁻¹⁶⁶). The ordinal "34th" is Conrey–Li's label, not certified here
  and not load-bearing: de Branges's condition must hold at EVERY zero.
- (W) Over the whole box ρ ∈ 1/2 + iT:
    Re[−ξ′(ρ) ξ(1+ρ)] ∈ −5.389100507182945181443852872367208516396996480513324142825875373688…·10⁻⁶⁹ ± 7.3·10⁻¹⁹⁹,
    |ξ′(ρ) ξ(1+ρ)| ∈ 6.1322531197578315…·10⁻⁶⁸ ± 5·10⁻¹⁹⁸ (the real part is 8.8 % of the modulus: not a cancellation).
  Certified: Re[−ξ′(ρ)ξ(1+ρ)] < 0. Matches Conrey–Li (3.2) and the mpmath value in ../cl_check.out to all printed digits.
- (W′) Re[ξ(1+282i)/ξ(2+282i)] ∈ −0.000131957293372083440713135302288618… ± 2.2·10⁻¹³³, certified < 0. Matches Conrey–Li (3.4).

Normalisation: ξ(s) = s(s−1)π^{−s/2}Γ(s/2)ζ(s), Conrey–Li's (no factor 1/2); a positive constant factor does not change any sign.

## Exactly which condition is refuted (CITED-READ Conrey–Li arXiv:math/9812166 pp. 1–3, 6–7; de Branges's own papers
## [2] Bull. AMS 15 (1986) 1–17 and [3] J. Funct. Anal. 107 (1992) 122–210 not reachable this session: CITED-SECOND via Conrey–Li)
- Setting (p. 1–2): E(z) = ξ(1 − iz); H(E) = entire F with F/E ∈ L²(ℝ), ⟨F, G⟩ = ∫ F Ḡ |E|⁻² dx; Ē(z) = E(z − i) (the functional
  equation), E Hermite–Biehler and |E(x+iy)| strictly increasing in y > 0 UNCONDITIONALLY (p. 6, from 0 < Re ρ < 1).
- Theorem 1 (p. 2, "essentially due to de Branges (cf. [2][3])"): if
    (3.1)  Re⟨F(z), F(z+i)⟩_{H(E)} ≥ 0  for every F ∈ H(E) with F(z+i) ∈ H(E),
  then the zeros of E lie on Im z = −1/2 (i.e. RH) and Re{Ē′(w)E(w+i)/2i} ≥ 0 at every zero w of E.
  So the NECESSARY condition for (3.1) is Re K(w, w+i) ≥ 0 at every zero w, K the reproducing kernel of H(E).
- The identity (PROVED here, confirming Conrey–Li p. 6): for a zero w of E with ρ = 1 − iw on the line, K(w, z) =
  −Ē(z) conj(Ē(w)) / (2i(w̄ − z)) since E(w) = 0; at z = w + i both numerator (Ē(w+i) = E(w) = 0) and denominator
  (w̄ − w − i = 0 on Im w = −1/2) vanish, and the limit is K(w, w+i) = E′(w) conj(E(w−i)) / (2i) = (−iξ′(ρ)) ξ(ρ̄ − 1)/(2i)
  = −ξ′(ρ) ξ(1+ρ)/2, using E′(w) = −iξ′(ρ), E(w−i) = ξ(ρ−1), ξ(ρ̄−1) = ξ(−ρ) = ξ(1+ρ) (ρ̄ = 1−ρ and the functional equation).
- Hence the certified Re[−ξ′(ρ)ξ(1+ρ)] < 0 gives Re K(w, w+i) < 0 at the zero w = i(ρ−1), and (3.1) is FALSE for ζ: the
  hypothesis of de Branges's Theorem 1 does not hold for H(ξ(1−iz)). This is what Conrey–Li §3.1 states; it is now a certified
  (Arb ball) statement rather than a Mathematica value.
- Theorem 2 (p. 4): for W(z) = 1/ξ(1−iz) and T: K(w,·) ↦ K(w+i,·) on F(W), if (3.3) Re⟨F, TF⟩ ≥ 0 for all F then Re{W(z)/W(z+i)}
  ≥ 0 on Im z > −1/2. The certified (W′) gives Re{W(w)/W(w+i)} < 0 at w = −282 (Im w = 0 > −1/2), so (3.3) is FALSE too; Sarnak's
  argument (Conrey–Li p. 9, density of the values of log ζ) proves this without numerics, for ζ and every Dirichlet L-function.

## Status for the record
- de Branges's positivity conditions (3.1) and (3.3) on the ζ spaces H(ξ(1−iz)) and F(1/ξ(1−iz)): POSITED and FALSE. Closed row
  for NIP-1 (SCOPE.md §1.2, T2): a non-invariant positivity that is false for the true object, so no mechanism to calibrate.
- Not RH progress; nothing here constrains any zero. bb to re-run the script (0.06 s) and compare md5s.
