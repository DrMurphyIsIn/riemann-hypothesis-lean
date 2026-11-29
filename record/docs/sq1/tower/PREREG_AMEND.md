# SQ-1 tower: PREREG amendment 1 (2026-11-05, after the lead's KT-SQ1 v2/v2.1 message; PREREG.md d01cb2b8 unchanged)

conjecture1_proved = False. PLAN.md read at md5 29e839d7 (v2.1 §3); growth/MEMO.md read at md5 40650018 (§6.4 Lemma W, §7).

## A. K3: how W, W_T (and DH/EP5) enter, per object of this track (pre-registered statement of the reading)
- Object: the level-N Arakelov Gram of Hecke translates on X_0(N) (and its weighted/CM variants). Its inputs are the
  geometry of X_0(N) only; no Dirichlet coefficients, no Euler product, no zeros enter its definition. Hence W, W_T,
  DH, EP5 and ζ itself are all absent from the construction: the object is UNDEFINED on every zoo member in exactly the
  same way, and the closure-rule clauses (i), (iii), (iv) are NOT met vacuously but FAILED by Amendment F6 ("fails =
  undefined"). The only thing that can be run is the comparison of the level Gram with each object's own target form
  (−R for ζ/DH; the zero-side Gram for W); PREREG P4 did that (distances 0.81/1.44/0.81 at N = 2003, none → 0).
  W's comb c(p^{2k}) = 2 log p + Ker/Corr (S42) is not consumed anywhere; W_T not run (nothing to run it on).
- Object: the Habiro truncation tower (P¹_Z, C_d): belongs to track habiro; not re-registered here.

## B. Lemma H′ (K1 form; stated here before the error-floor computation, after the rank certification had run)
KT-SQ1 v2.1 item 4 allows a positive rescaling c_N and the subtraction of terms supported on the hyperbolic plane ℍ of
the two pole classes. Lemma H (MEMO §2) covers c alone. Lemma H′: for either label scaling s_m = m^{-1/2} or
s_m = σ(m)^{-1/2}, no Hecke Gram equals c·T + P off the diagonal with P ∈ Sym²(span{ℓ_+, ℓ_-}) (3 parameters a, b, d),
for any (c, a, b, d) ≠ 0. Certification: a 4×4 minor of the matrix [Φ[T], Φ[A], Φ[B], Φ[D]] over the pairs
(2,3), (2,4), (2,6), (2,8) has an Arb ball excluding 0 (RUN before this amendment: det = 0.1155 resp. 0.0476,
out/tower_lemmaH2.txt). Prediction for the computation that follows this amendment: the certified distance δ of Φ[T]
from span{Φ[A], Φ[B], Φ[D]} on those four pairs is > 0.01 for both scalings, giving a pointwise error floor
ε ≥ δ/(2κ) > 0 on the window K = 16. Falsified if δ's ball contains 0 or δ < 0.01.
