# REC-1 range (2): 19,800,000,000 ≤ |D| < 1,099,511,627,776 (lead, 2026-10-25; for bb)

## The source, read

A. S. Mosunov and M. J. Jacobson Jr., "Unconditional class group tabulation of imaginary quadratic fields to
|Δ| < 2⁴⁰", arXiv:1502.07953v1 (27 Feb 2015); Math. Comp. 2016 (MJ16). The PDF is
rec1/p0/mj16_1502.07953.pdf (md5 7c782365022488e43904640a49658b6c), and the text is rec1/p0/mj16.txt.

- **Scope** (abstract and §1, mj16.txt:17-27 and 88-95): the class groups of ALL negative Δ with |Δ| < 2⁴⁰ are
  tabulated.
  - **The class numbers** are computed unconditionally for Δ ≢ 1 (mod 8), from theta-series class number formulas.
  - **The Δ ≡ 1 (mod 8) case** uses the methods of Jacobson, Ramachandran and Williams [JRW06], with batch
    verification by the Eichler–Selberg trace formula "to remove dependence on the Extended Riemann Hypothesis".
- **The statement used** (§7.1, mj16.txt:906-911): "As for successive minimas of L(1, χ_Δ), no new discoveries were
  made. The smallest L(1, χ_Δ) ≈ 0.17070 corresponds to Δ = −107415709003." It is over the whole tabulation
  |Δ| < 2⁴⁰.

## The consequence for N = 3500

For a fundamental D < −4 (w = 2), h(D) = √|D|·L(1, χ_D)/π. On 1.98·10¹⁰ ≤ |D| < 2⁴⁰:

    h(D) ≥ √(1.98·10¹⁰)·L_min/π ≥ 140,712.4 × 0.1706 / π > 7,640.

The 0.1706 is a margin below the printed 0.17070. This matches Jaswal's "h(D) > 7600" (jaswal.txt:258-259). N = 3500
needs only L(1, χ) ≥ 3500π/√(1.98·10¹⁰) ≈ 0.0781, under half of MJ16's minimum, so the rounding of the printed value
cannot matter.

## Status

- **CITED-READ:** MJ16, an unconditional computation by others, published (Math. Comp.). Its data are on the LMFDB,
  per Kimura :947.
- **Our part:** we use only the printed minimum. Spot checks against our P2/range-(1) lists, which overlap MJ16
  below 1.98·10¹⁰, are a possible later addition.
- **Credit:** this range is credited to MJ16, as in Jaswal and Kimura.
