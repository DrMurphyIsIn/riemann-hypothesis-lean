# H1 notes: which base the FF calibration must use (T3)

Working notes, 2026-11-04. Labels as in the memo.

## The three candidate sums
For A = F(B), B = F_q[t] or the affine coordinate ring of E/F_q:
- (alpha) L_alpha = F(B) ⊗_{F(F_q)} F(B): sum over the full constant field, addition shared.
- (beta') L_beta' = F(B) ⊗_{F[F_q^*]} F(B): sum over the monoid F-ring of the constants'
  multiplicative group, additions NOT shared. This is the literal analogue of Haran's
  Z ⊗_{F{±1}} Z (S2 (10.2), (10.6); F{±1} = F[Z^*] = O(spec Z‾) by S1 (0.41)).
- (beta) L_beta = F(B) ⊗_F F(B): over the absolute point; constants doubled.

## Why (alpha) collapses (proof sketch for memo §2)
Total commutativity (S5 (1.3.1)) is a condition on PAIRS of elements. It is closed under
composition and block sum in each argument (two-line check), so it holds on all of L
iff it holds on pairs of generators. Generators of L_alpha: the image of F(F_q)
(delta, delta^t, constants), and the central degree-1 generators of each copy
(t_1, t_2; or x_i, y_i). Pairs inside F(F_q): tot-com since F(F_q) is (S5 (2.1.3)).
Pairs with a degree-1 element: (1.3.1) with b in A_{1,1} is centrality (1.3.5), which
commutativity implies (S5 (1.3.7)). So L_alpha is tot-com, hence equals the sum in
tot-com F-rings = F(B ⊗_{F_q} B) (full faithfulness S5 (2.1.5)).

Consequence: "A ⊗^{comm}_{F_q} A" in the brief IS C × C. Nothing non-additive survives
when the base carries the addition.

## Why the ℤ-side differs
O(spec Z‾) = Z ∩ Z_R = F[±1] (S1 (0.41)): compactifying at eta_R kills the addition of
the constants. On the FF side O(C‾) = F_q keeps it. So the FF object matching the
MECHANISM (base = constants without addition) is (beta'), not (alpha).

## (beta') facts
- q = p^f: tot-com quotient = F(F_q ⊗_{Z[F_q^*]} F_q [t,s]) and
  F_q ⊗_{Z[F_q^*]} F_q = (∏_{Gal} F_q)/(a⊗1 = 1⊗a) = F_q, so the quotient is
  F(B ⊗_{F_q} B) = C × C again.
- Field-valued points: Hom_CFR(L, F(k)) = {(x,y) in C(k)^2 : same image of F[F_q^*]}
  = C(k) × C(k) (both restrict to the unique embedding F_q^* -> k^* that is a ring
  map... careful: a ring map F_q -> k is determined by F_q^* -> k^* only up to
  Frobenius; two maps B -> k whose restrictions to F_q^* agree. That is C(k) ×_{Spec F_q
  ... } hmm: points of C ×_{F_q} C over k with the SAME structure map F_q -> k for both
  factors = (C ×_{F_q} C)(k) when k is an F_q-algebra via one fixed map. Fine: equals
  C × C(k) as an F_q-scheme.)
- Extra primes of L_beta' not on the closed subspace spec(B ⊗ B): NOT DETERMINED.
  Needs a normal form for the two-addition degree-[1] structure (Haran gives one only
  for N ⊗_F N, S5 Thm 2.9.1 proof) and a prime enumeration on it.
