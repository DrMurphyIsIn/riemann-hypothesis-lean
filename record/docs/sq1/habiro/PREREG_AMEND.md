# PREREG amendment 1 (2026-11-05, before the Arb runs; PREREG.md 9f3524b8 unchanged)

A1 (R2, precise form). PREREG s0 describes R2 as "the Hadamard product M^Weil o R, R_mn = phi(gcd(m,n))/gcd(m,n), which agrees
with Habiro on every pair carrying a finite term". On the smeared Gram the two readings differ on off-ratio prime terms (the
bump at log n_i picks up the prime power k != n_i/n_j with the Habiro weight phi(n_j)/n_j, not phi(gcd)/gcd). The form used:
   R2 := R0 + (R - 1) o (poles + arch),  i.e. finite part = R0's (W2 s4 Habiro rule, unchanged), archimedean and pole parts
   weighted by phi(gcd(m,n))/gcd(m,n); for W, Ker and Corr are left unweighted (they are not prime-indexed).
R2 remains POSITED; nothing else changes.

A2 (W_T). The Corr contour for W_T (T < 1) cannot be given a rigorous tail bound within this track's budget: 1 + eps_T has
zeros to the right of every fixed line Re s = c at large height (bb s2 of WENG_ZOO_DRAFT: Re s ~ log|t| / (4 log(1/T))), so
1/|1 + eps_T| is unbounded on the tail of the contour, and the record holds no complete certified zero list for W_T up to the
heights the Gaussian families need. W_T cells, if run, are reported COMPUTED (Arb interior integral on Re s = 10, truncated
at sigma^2 R'^2 = 90, tail NOT bounded), formal mode only, and carry no weight in the verdict. This is PREREG s0's stated
fallback, made precise.

A3 (per-object scope of the comb cut-off). The comb is summed exactly for k <= exp(|D| + 24 sigma) and the remainder bounded
with |c(n)| <= log n (zeta, chi5), |c(n)| <= 1.65 n^2 log n (DH: Dirichlet inverse of a sequence with |a| <= 1 is bounded by the
ordered-factorisation count H(n) <= n^2, elementary induction with sum_{d|n, d>1} d^-2 < 1), |c(n)| <= 2.5 n^4 log n (EP5,
|a(n)/a(1)| <= 2n), |c| <= 2 log n (W comb on squares). Proofs in MEMO s3.
