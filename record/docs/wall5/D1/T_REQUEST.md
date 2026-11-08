# T_REQUEST from WALL-5 / D1 (2026-10-15)

From track D1 (the θ–β frontier). For wall3-T-telperion. Nothing here is urgent. Every analytic claim below is
already PROVED in `frontier.md`, so Arb certification would upgrade COMPUTED numbers to ARB. It is not needed for any
verdict. conjecture1_proved = False.

## R1. The iterated twist ITW (frontier.md §A.4, `iterated.py`)

Parameters:
- ρ0 = 0.75 + 14.134725i and ρ1 = 0.70 + 21.02204i;
- x1 = 336: primes p < 336 are untwisted, primes p ≥ 336 are twisted.

Closed form:

    ζ_P(s) = ζ(s) / ∏_{j=0,1} [ζ(s+1−ρj) ζ(s+1−ρ̄j)] · ζ(s+2−ρ0−ρ1) ζ(s+2−ρ0−ρ̄1) ζ(s+2−ρ̄0−ρ1) ζ(s+2−ρ̄0−ρ̄1) · C(s),
    C(s) = ∏_{p<336} D(p^{−s}) / N(p^{−s}),
    N(z) = |1−a0 z|²|1−a1 z|²,   D(z) = (1−a0a1 z)(1−ā0ā1 z)(1−a0ā1 z)(1−ā0a1 z),   aj = p^{ρj−1}.

Please certify the following:
- (a) the residue A at s = 1. COMPUTED: 1.0106676742 (mpmath, 30 digits).
- (b) the residues R1 at s1 = ρ0+ρ1−1 = 0.45+35.156765i and R2 at s2 = ρ0+ρ̄1−1 = 0.45−6.887315i. COMPUTED (mpmath):
  - R1 = 0.332257552238 + 0.077202016284i;
  - R2 = 0.118037211743 − 0.045553547574i.
- (c) optional: a winding-1 box around each of s1 and s2 for 1/ζ_P (simple poles of ζ_P), and no other pole of ζ_P in
  [0.3, 1.5] × [1, 60] besides s1 and s̄2, ρ_ζ + ρ0 − 1 and ρ_ζ + ρ1 − 1. Under RH the last two families lie on
  Re = 0.25 and Re = 0.20, so a box [0.3, 1.5] × [1, 60] should contain exactly s1 and s̄2 = 0.45 + 6.887i as poles.
  Pass poles= for these.

## R2. The continuous planted system (frontier.md §B, `continuous.py`; the same object as the lead's N8)

The system is log ζ_Π(s) = E1((s−1)v0) − E1((s−ρ0)v0) − E1((s−ρ̄0)v0), with v0 = log u0. Requested cases:

| case | β0 | u0 | A (COMPUTED) | ζ_Π(0) (COMPUTED) | ζ_Π'(ρ0) (COMPUTED) |
|---|---|---|---|---|---|
| 1 | 0.85 | 103 | 0.122010758984 | −8.14032808e−14 | 8.0879161 + 0.2576544i |
| 2 | 0.70 | 11 | 0.238588309151 | −1.65919263e−3 | 4.0490081 + 0.2054351i |

- Both have γ0 = 14.134725.
- Certifying A, ζ_Π(0) and ζ_Π'(ρ0) would make the Perron predictions in out/continuous.txt ARB-anchored.
- The zero set needs no box: ζ_Π'/ζ_Π has closed-form simple poles at 1, ρ0 and ρ̄0 only.

## Format items, per T's TOOLS3 note
- **Route (a), closed form.** No remainder hypothesis and no θ input are needed for any box here.
  - ITW is a finite combination of ζ-values times a finite Euler factor over p < 336, like B's twist.
  - ζ_Π is exp of three E1 terms.
- **Box for R1(c):** [0.3, 1.5] × [1, 60], with poles= {s1 = 0.45+35.156765i, s̄2 = 0.45+6.887315i} and the pole at s = 1
  excluded (t ≥ 1). Float zeros of ζ_P in this box: ρ0 = 0.75+14.134725i and ρ1 = 0.70+21.02204i.
- **ζ_Π:** a winding-1 box around ρ0 (0.70+14.134725i, u0 = 11), if wanted. Its zero set is already PROVED from the
  closed-form log-derivative.

## R3. Position twist PT2 (position_twist.md Q-B; added 2026-10-15)

This request uses route (b), COMPUTED-conditional.
- **Decomposition.** ζ_P = ζ_small·ζ_Π·e^{R}, with ζ_Π the N8 system at u0 = 103 (closed form E1).
  - The zero ρ0 = 0.85 + 14.134725141734693i belongs to ζ_Π, simple.
  - R_Y is a finite sum over 5.76M primes, q_p = T(p), computed by `pt_zero.py`, plus closed-form E1 differences.
- **Box and float values.** |s − ρ0| ≤ 0.05. The float winding is 1.0000, and |ζ_P| ∈ [0.092, 0.117] on the circle.
- **Remainder hypothesis to state.** |R − R_{10^8}| ≤ 3·10^{−3} on the disc. It is observed, not proved: successive
  differences are 4.7e−3, 1.1e−3 and 8.3e−4 per decade of Y.
- **What a certificate would mean.** Given the hypothesis, ζ_P has exactly one zero in the disc. Only the ζ_Π factor
  and the finite sum R_Y can be put in Arb.
