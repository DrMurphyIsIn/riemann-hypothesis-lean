# PREREG_AMEND2 (track cm): post-computation correction record, 2026-11-05

Written AFTER the runs in out/ (cm_data.txt, cm_data2.txt, cm_gram.txt, cm_chowla_selberg_arb.txt). PREREG.md (7966359844)
and PREREG_AMEND.md (9c65ec375f) are unchanged. Nothing here changes a prediction; it records where a derivation was wrong.

C1 (P4, derivation wrong twice, closed form right). PREREG P4 said "period lattice of dx/y on E_i is 2ϖ Z[i], A = 4ϖ^2,
|u|^2 = 2, h_F = -(1/2) log(A/2)". Two errors: (i) the Neron differential of y^2 = x^3 - x is dx/(2y), whose lattice is
ϖ Z[i] (PARI E.omega = [ϖ, -iϖ], E.area = ϖ^2 = Γ(1/4)^4/(8π), agreement 38 digits; Arb-certified closed form); (ii) passing
to the stable model (x, y) = (u^2 x', u^3 y') with |u|^12 = |Δ| MULTIPLIES the period lattice by u (ω = u^{-1} ω'), so
h_F = -(1/2) log(A · |Δ|^{1/6}), not A/|Δ|^{1/6}. The two errors cancel exactly for E_i (4ϖ^2/2 = 2ϖ^2 = ϖ^2 · 64^{1/6}), so
the pre-registered closed form h_F(E_i) = -(1/2) log(Γ(1/4)^4/(4π)) = -1.31053... stands (CERTIFIED). The scale-invariant
form is h_F = -(1/12) log( (Im τ)^6 |Δ(τ)| ) with Δ(τ) = (2π)^{12} η^{24}, which is minimised at j = 0; the corrected numbers
obey h_F(E_w) = -1.32112 < h_F(E_i) = -1.31053 (CERTIFIED), as they must. The first PARI run's "hF" lines (out/cm_data.txt)
used the wrong direction and are superseded by out/cm_data2.txt; they are kept for the record.
Consistency check with the literature (FROM MEMORY, not load-bearing): h_F(E_w) + (1/2) log π = -0.74877, the value usually
quoted as the minimum of the Faltings height (Deligne's normalisation differs from Faltings' by that constant).

C2 (P5, rank). ellrank over Q hung in the first run (killed; my own process only); replaced by ellanalyticrank. E_i: E(Q) has
analytic rank 0 and the twist by -1 is isomorphic to E_i (x -> -x), so rank E_i(Q(i)) = 0 (Kolyvagin for analytic rank 0;
CITED standard). E_w: analytic ranks of E_w and of its twist by -3 are 0, so rank E_w(Q(w)) = 0. P5's prediction holds.

C3 (dilation check). The first version of the exact dilation test in scripts/cm_gram.py compared N(ua-ub) N(a) N(b) with
N(a-b) N(ua) N(ub), which differ by the factor N(u); the invariant statement is on the squared normalised ratio,
N(ua-ub)^2 N(a) N(b) = N(a-b)^2 N(ua) N(ub). Fixed before the recorded run; all 14 windows report dilation_exact = True.

C4 (PARI over number fields). ellminimalmodel over Q(i) needs a bnf; not needed (the stable height uses |Δ| only). Kodaira
data recorded as PARI prints them: E_i at (1+i): [f, kod, c] = [6, -6, ., 4] i.e. conductor exponent 6, type I_2^*, Tamagawa 4;
E_w at (2): [2, 4, ., 3] type IV, c = 3; E_w at (sqrt-3): [2, -1, ., 4] type I_0^*, c = 4. Data only (P7).
