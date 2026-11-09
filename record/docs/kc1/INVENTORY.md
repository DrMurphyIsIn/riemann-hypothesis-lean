# K2 pilot: constant inventory for the [548,550] certificate (bb, 2026-10-28)

*AI review by bb, NOT an operator read-back.*

**How it was built:** read from code_frozen (outer.py, assemble.py, band81.py, sieve.py, kj_cert.py, primes.py) and modern_profile.py,
and mapped to the CN-1 Numerics modules ([local path], read only) and to Mathlib (FROM MEMORY
where marked).

**What "precision" means here:** the relative width each enclosure needs inside the exact-rational or fixed-point verifier.
- **About 112 bits for the moment side.** COMPUTED: with 112-bit enclosures U1's exact gap is 0.00132798, against Arb's 0.00132803
  (emit_u1.out). That margin comes from S = Σ|c_j|F_j = 1.63e30 against the 1.33e-3 margin.
- **20-40 bits for everything that enters through the positive kernel or as an error bound.** INFERRED from the envelope's linear
  sensitivity.

| # | Constant (count per band) | Where | Precision | Existing lemma | Status |
|---|---|---|---|---|---|
| 1 | ζ(1+d_j), j = 0..40 (41), s in [1.25, 2.85] | Fw (F_j) | ~112 b | CN-1 ZetaReal: first-order Euler-Maclaurin, remainder ~ N^(-s-1), so 2^-112 needs N ~ 1e15; RpowBounds (root brackets) reusable | **NEW**: higher-order EM (Bernoulli terms, explicit remainder) |
| 2 | ζ(1+2d_j), ζ'(1+2d_j) (82), s in [1.5, 4.7] | H_j (Fq, kap) | ~112 b | as 1; plus Σ n^-s log n | **NEW**: EM for ζ'; log n brackets (#9) |
| 3 | ζ(2+2d_j), ζ'(2+2d_j) (82), s in [2.5, 5.7] | H_j (z2, cs) | ~112 b | as 2 | **NEW** (same lemma) |
| 4 | Γ(1/2+d_j)/Γ(1+d_j) (41) | C in H_j | ~112 b | CN-1 GammaBounds: Bohr-Mollerup, width O(1/n), useless at 2^-112 | **NEW**: Stirling/Binet log Γ with explicit remainder (shift by N, then the series) |
| 5 | ψ(1+d_j) - ψ(1/2+d_j) (41) | kap in H_j | ~112 b | none (FROM MEMORY: Mathlib has no explicit digamma asymptotic) | **NEW** (with 4) |
| 6 | √π (1) | C | ~112 b | Mathlib pi bounds to 20 digits (Real.pi_gt_d20, FROM MEMORY); the sqrtTwoAddSeries machinery extends them | **NEW, small**: high-precision π |
| 7 | (q0/4)^(-(1+2d_j)/2) (41), BAND-SPECIFIC | v^(1-2s) | ~112 b | CN-1 RpowBounds (integer root brackets): reusable as is | EXISTING machinery |
| 8 | log(q0/4) (1), BAND-SPECIFIC | H_j, Hparts | ~112 b | none at this precision | **NEW, small**: log of rationals by the atanh series (Mathlib has the series; the tail bound is easy) |
| 9 | log n, n <= ~30 (shared) | ζ' terms | ~112 b | as 8 | **NEW, small** (same lemma) |
| 10 | e^(-x_k/100) at ~98 envelope nodes, BAND-SPECIFIC | lower side (U1b/U1c) | ~150 b absolute | Mathlib Real.exp_bound (Taylor remainder; FROM MEMORY), plus kernel Taylor sums | EXISTING lemma + kernel arithmetic |
| 11 | e^(-a_j Yc) at the section 8.1 cell centres (8 x 41), BAND-SPECIFIC | U2 | ~150 b absolute | as 10 | EXISTING lemma |
| 12 | X1 mode bounds: π^s, n^(s-1/2), (bv)^(1/2-s), e^(-x + ν²/(2x)), √(π/2x), Γ(s), ψ(s), 39x39 grid x 41 | EH_j (err) | ~20-32 b | as 10 for exp; crude Γ/ψ; the K-Bessel bound itself is analysis (L5) | **NEW** for the bound (L5). Redesign: tail from nb >= 3 (terms below e^-220), so about 5 terms per j |
| 13 | K(1/9) bracket K_HI (1, SHARED) | Kcert in D* | ~20-30 b | none; kj_cert does 3000 certified quadratures of an elementary integrand with u^(τ-1) and log | **NEW** (L2). Redesign: a concave or trapezoid rule needs N ~ 50 |
| 14 | Row constants: log of small primes (~30), log M, log 33, H_33, log Q0, log κ_r (35), log(C/2π), log(1+e), √ of rationals, δ log δ | Kbase, envelope | ~20-40 b | sqrt by squaring (exact); log as 8 | **NEW, small** (as 8) |
| 15 | Prime-bound profile: d_low, c_up, ε tables, M2, C0 (P1-P6) | Kbase, sieve | exact table data | hypotheses (ExplicitPrimeBounds, frozen F0 558248cd) | HYPOTHESES, no kernel cost beyond lookups |
| 16 | Mertens E | A_corr / Aconst | ~40 b | L9 (proved in Lean, planned) | **NEW** (L9, already planned) |
| 17 | Sieve rows: π, √Q0, √Qform, 2^(-a/2), log κ, 768/1225, 96/35 | sieve rows (U3) | ~20-40 b | 768/1225 and 96/35 are exact (Möbius sums over d \| 210); roots by bracket | EXISTING machinery + #8 |

**Shared versus band-specific.** Rows 1-6 and 9 depend only on the kernel family (d = 1/4, e = 1/25, degree 20). All five frozen
modern bands use that family (FREEZE_CMP3_v1), so they form ONE library of about 290 values, built once for KC-1. Rows 7, 8 and
10-12 are per band.

**Where the effort sits.** The kernel cost of the library is modest (see PILOT_K2.md). The cost of KC-1 is the NEW LEMMAS in rows
1-6, 12 and 13: higher-order Euler-Maclaurin for ζ and ζ', Stirling/Binet for log Γ and ψ, high-precision π, the K-Bessel mode bound,
and K(1/9). That is formalization effort, measured in agent-days, not kernel hours.
