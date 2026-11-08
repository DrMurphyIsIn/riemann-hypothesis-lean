# defect: lead's pre-registered class and first test (2026-11-05; PLAN v2 b6185698 §1, §3). The track's own PREREG.md adds its predictions; this file is not changed.

Class D (under test). Adelic-curve structures S = (K, (Ω, A, ν), φ) in Chen–Moriwaki's sense (Ω a measure space of absolute values
on K = ℚ or K imaginary quadratic, ν a measure, φ: ω ↦ |·|_ω) together with any Hermitian/adelic line bundles and heights built on
them, such that: (D1) S and every normalisation are fixed without R or the zeros (K1; ONE object); (D2) S is NOT proper (the product
formula ∫_Ω log|a|_ω ν(dω) = 0 fails for some a ∈ K^×), or proper with a canonical correction term; (D3) the construction outputs a
quadratic form Q_S on a test-function space (Weil's, or a declared one) through the defect of the product formula.

First decidable test (can FAIL). T-D1: exhibit S in class D with the defect form Q_S written down explicitly and its relation to R
stated (Q_S = R, Q_S − R of a named sign, or Q_S controls R by a named inequality). FAILS if every S found has ν or the correction
chosen to produce R (KT1, early stop (b)), or if Q_S has no prime-indexed terms after the archimedean part (SYNTHESIS note 2 (ii)),
or if no S exists in class D whose defect form contains ζ's prime side (Λ(n)/√n terms).

If T-D1 passes: T-D2 Gram of Q_S on DH and on ζ at the windows of record (Arb; ww1/W1/out/cert_all.py conventions); closure rule
(i)–(v) per PLAN §2; the ℚ(√−5) / EP5 guard (KT82 S4) if K = ℚ(√−5) enters.

Early stop (a) may close a SUB-CLASS of D only if the hypotheses of the reduction (e.g. "every proper S with the standard archimedean
place reproduces the mirror, metric Theorem M") are stated in the track's PREREG.md before the proof.
