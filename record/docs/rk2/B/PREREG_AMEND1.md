# RK-2 track B PREREG_AMEND1: the complex-zero certifier (written before any deciding run)

PREREG.md 62a6aadd stays binding except for the one procedure below. conjecture1_proved = False.

What was observed (development only; no zero has been certified, no candidate admitted or rejected, no window run):
- The Arb incomplete-gamma expansion of Λ_F (PREREG D1) agrees at points with next1104/cal calzoo.xi('EP5') (≥ 12 digits at
  s = 2 + 3i, 0.7, 0.93 + 15.67i, 0.6 + 40i) and with the Chowla–Selberg Fourier expansion of the Epstein zeta for
  x² + 5y² and x² + xy + 6y².
- BALL evaluation over a small disc is useless for both expansions: the incomplete-gamma terms are O(10²) while |Λ| ~ e^{−π|t|/2}
  (wrapping), and flint's bessel_k on a ball order returns ±1e19. So PREREG D1's "Arb balls on arcs covering the circle" cannot work.

Replacement (complex zeros; real zeros keep the IVT of PREREG D1):
- f = Λ_F (incomplete-gamma expansion, POINT evaluations only, prec ≥ 640 bits). z₀ = a high-precision Newton approximation.
- M := an Arb upper bound for sup |f| on the disc |s − z₀| ≤ ρ (ρ = 1/10), from |∫₁^∞ e^{−at} t^{s−1} dt| ≤ a^{−σ}Γ(σ, a) at
  σ = max Re over the disc (t^{σ−1} increases in σ for t ≥ 1), |a(n)| ≤ d(n) ≤ 2√n, the PREREG tail lemma, and the pole part
  a₀(1/|s| + 1/|1 − s|) bounded on the disc.
- c := the Arb central difference (f(z₀ + h) − f(z₀ − h))/(2h); |f′(z₀) − mid c| ≤ rad c + (M/ρ)(h/ρ)²/(1 − (h/ρ)²) (Cauchy).
- Certified iff |f(z₀)| + r·E_c + M (r/ρ)²/(1 − r/ρ) < |mid c|·r, with r = |mid c| ρ²/(4M). Then by Rouché against
  p(s) = f(z₀) + (mid c)(s − z₀), f has exactly one zero in |s − z₀| < r; off-line iff Re z₀ − r > ½.
- Search (COMPUTED, not deciding): the Chowla–Selberg expansion at prec 128 (point values), real-axis sign scan and a float
  argument principle on the rectangle boundary, then Newton.
Everything else in PREREG.md (predictions P1–P7, D2–D4, clause test §3, stops) is unchanged.
