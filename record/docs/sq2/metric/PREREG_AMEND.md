# PREREG_AMEND (metric; written 2026-11-05 after C1 ran, BEFORE C2 ran; PREREG.md 3eafbf59 unchanged)

A1 (C2 label set, precision of the object). PREREG C2 lists m ∈ {3, 5, 7, 9, 11, 13, 15, 21, 27, 33}. For labels with a SPLIT
prime factor (5 = (1+2i)(1−2i), 13 = (2+3i)(2−3i)) the ℤ-primitive m-division polynomial is NOT the polynomial of T_(m): a point
of ℤ-order 5 has annihilator (1+2i), (1−2i) or (5). So C2 computes, exactly as pre-registered for the inert labels
m ∈ {3, 7, 9, 11, 21, 27, 33} (every prime factor inert in ℤ[i], where ℤ-order m ⟺ annihilator (m)), and for the split primes:
T_𝔭 ∪ T_𝔭̄ for 𝔭 | 5, 13 as the roots of gcd(F_p, num(X_a(x) − X_b(−x))) (p = a² + b²; P ∈ ker(a ± bi) ⟺ x(aP) = x(b·iP) = X_b(−x(P)),
using [i](x, y) = (−x, iy) on y² = x³ − x), with U_FS(𝔭) = U_FS(𝔭̄) = ½·(sum over those roots) by complex conjugation; and
T_(p) as the cofactor F_p / gcd (degree (p−1)²/2). The composite split label 15 is DROPPED (T_(15) = T_(3) × T_(5) needs the
product structure; not needed for the prediction). The prediction (U_FS/φ_K not constant across labels, ≥ 1e-3 variation) is
unchanged.

A2 (written 2026-11-05 after the lead's advisory on sq1/rr Lemma 2.4, BEFORE C3 ran). Focus on NON-rotation-invariant admissible
metrics on P^1_Z. Theorem M (MEMO s3.1) predicts rank <= 2 with the second direction U_mu(d) = sum_{zeta in C_d} u_mu(zeta), a
function of d alone: the off-diagonal entry 1/2[phi(d)U(e) + phi(e)U(d)] is of PRODUCT type, never a function of d/e, so Lambda(d/e)
cannot occur and the dilation law fails. K1-fixable non-rotation-invariant measures must be built from the lambda-fixed data
{0, 1 (= Delta, psi_p(1) = 1), infinity, the circle |q| = 1} with no free radius/point: (i) delta_1 is NOT admissible for the
configuration (C_1 = {1} sits on it); (ii) Gamma := Haar on the circle |q - 1| = 1 (centred at Delta, through 0); (iii) the
equilibrium (arcsine) measure of the segment [0, 1] (= of [1, infinity] by the lambda-automorphism q -> 1/q). Any other measure has a
free parameter: posited.
C3 computes as balls, for d <= 48: U_Gamma(d) = sum_{zeta in C_d} log^+ |1 - zeta| (potential log^+|z - 1| minus log^+|z| = 0 on the
circle) and U_seg(d) = sum_{zeta in C_d} log|2 zeta - 1 + 2 sqrt(zeta^2 - zeta)|_{>= 1} (equilibrium potential of [0,1] up to the
constant -log 4, which is in the phi direction); then on F1 (labels 1..12) the window Grams M = 1/2(phi U^T + U phi^T) + c phi phi^T
for c in {0, 1/2} under the W2 reading (entries at the bump centres), their inertia, lambda_min, and v^T M v for telp's v.
Predictions: U_Gamma(d) >= Lambda(d) with equality iff every primitive d-th root has Re zeta <= 1/2 (d = 3, 4, 6 and no other
d >= 3?) -- to be read off; U_Gamma and U_seg are NOT proportional to phi (ratio varies by >= 0.1 across d <= 48); every window Gram
has inertia (1, K-2, 1) (signature (1,1) on span{phi, U}, a product of two independent linear forms, for every c), so lambda_min < 0
under both sign readings; no entry depends on d/e. Falsifier: U proportional to phi to 1e-6, or a window Gram with lambda_min >= 0.
