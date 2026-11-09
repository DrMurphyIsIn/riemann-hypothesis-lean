# Gate-0: theta-truncation / Lee-Yang approximants to Xi (P2)

2026-10-11. conjecture1_proved = False. Every number below is numerical, not proved. Tools: mpmath 70 digits,
argument principle plus sign changes, no rigorous error bounds. No lake, no Lean.

## Verdict: LITERATURE-CLOSED (and the DH control makes the leftover pattern DEAD)

1. **Never real-rooted.** The truncations H_0^{(N)} fail to be real-rooted for every N. Pólya (1926) showed that a
   non-even kernel in the cosine integral leaves only finitely many real zeros. Haglund (2009) studied exactly this
   family. Our counts reproduce his table. The LP-closure route cannot start here.
2. **The surviving pattern implies RH but has no mechanism.** Haglund's weak monotonicity says no non-real zero of
   H_0^{(N)} lies left of its largest real zero. It implies RH via Hurwitz, and it held for zeta at N = 1..8 in our
   data.
3. **DH kills that pattern as a mechanism.** DH truncations satisfy the same weak monotonicity at every N until the
   truncation converges past height 171 in z. Then the genuine off-line zero appears (N >= 9), already accurate.
   There is no precursor. The truncation coordinate sees the Euler product only through convergence to the limit.
4. **Lee-Yang angle.** H_0^{(N)} is a one-spin partition function with a strictly positive weight in the field
   variable, for zeta and for DH alike. That positivity costs nothing and does not separate them.

## 1. Literature

- **Pólya 1926**, Acta Math. 48, 305-317, "Bemerkung über die Integraldarstellung der Riemannschen xi-Funktion".
  - **What he proved.** The real-rooted "verfälschte xi" uses a cosh-symmetrised one-term kernel,
    (2 pi cosh(9u/2) - 3 cosh(5u/2)) exp(-2 pi cosh 2u) in Titchmarsh scaling. The survey version drops the
    cosh(5u/2) term.
  - **Correction to the brief.** This is NOT the N = 1 half-line truncation.
  - **Same paper.** The unsymmetrised one-term kernel gives infinitely many non-real zeros. Any non-even kernel gives
    only finitely many real zeros.
  - **Sources.** Dimitrov-Rusev survey §3,
    https://www.dcce.ibilce.unesp.br/~dimitrov/ProfRusev/EJA_Paper_24_02_11/Dim_Rus_main.pdf, and Haglund §1.
- **Hejhal 1990**, J. Anal. Math. 55, 59-95, https://doi.org/10.1007/BF02789198.
  - **Family.** The N-term cosh "Pólya approximates".
  - **Result as Haglund reports it.** Asymptotically 100% real zeros, but infinitely many non-real ones. It builds on
    Bombieri-Hejhal 1987, which assumes GRH.
  - **Not verified.** The paper is paywalled, so its exact hypotheses are unread.
- **Haglund 2009**, arXiv:0910.5228, https://arxiv.org/abs/0910.5228. Unrefereed preprint; the conjectures are open.
  - **Family.** His Xi_N is our H_0^{(N)} in incomplete-gamma form, with his z equal to our z/2.
  - **Results.** Conjecture 1 says the first-quadrant zeros are monotone, and Prop. 1 shows this implies RH. The weak
    form was checked for N <= 10.
  - **Closest prior art to our DH test.** He proposes Dirichlet-L truncations but computed none. He notes that real
    combinations of different Xi-functions break monotonicity.
- **Flow results, not truncations.**
  - de Bruijn 1950, Duke Math. J. 17, 197-226.
  - Newman 1976, PAMS 61, 245-251.
  - Ki-Kim-Lee 2009, Adv. Math. 222: H_t has finitely many non-real zeros for t > 0.
  - Ki-Kim 2003, J. Anal. Math. 91, 369-387, https://doi.org/10.1007/BF02788795: strong universal factors.
- **Full-line truncation.** Integrating over all of R gives Gamma times sum_{n<=N} n^{-s}. Those zeros leave the
  line, reaching sigma > 1 for large N. Sources: Montgomery 1983 (Studies in Pure Math.), Gonek-Ledoan, IMRN 2010.
  Dead, not recomputed.
- **Lee-Yang and zeta.**
  - Knauf, CMP 196 (1998) 703-731, https://doi.org/10.1007/s002200050441. The chain is ferromagnetic, but s is the
    temperature variable.
  - Bost-Connes, Selecta 1 (1995): zeta(beta) as a function of temperature.
  - Julia's free Riemann gas.
  - Newman-Wu, Bull. AMS 2020, arXiv:1901.06596.
  - Kurasov-Sarnak, J. Math. Phys. 61 (2020) 083501, arXiv:2004.05678.
  - Alon-Cohen-Vinzant, JFA 2024, arXiv:2303.03201.
  - Olevskii-Ulanovskii, C. R. Math. 358 (2020).

  None of these puts s into a field variable. The last three concern exponential polynomials, which have finite
  spectrum, and Xi is not one.
- **Flagged claims.**
  - Y. Shi, arXiv:1502.06844: "real-rooted Pólya-like approximations". The kernel is non-arithmetic and does not
    converge to Xi.
  - Z. Zhang, arXiv:2411.16777 (Phys. Lett. A 2026): an Ising-zeta "equivalence" with competing couplings, which are
    not ferromagnetic. Treat both as unreliable.
  - No refereed real-rootedness result for an arithmetic approximant to Xi was found.

## 2. Zeta truncations

**Method.** Each term is in closed form, with no quadrature and lam = pi n^2:
int_0^inf e^{au - lam e^{4u}} cos(zu) du = (1/8) sum_± lam^{-(a±iz)/4} Gamma((a±iz)/4, lam).
- **Validation.** At N = 12 it matches xi(1/2+iz/2)/8 to relative error <= 1e-48, up to z = 171 + 0.6i.
- **Window.** Re z in [0,170], which covers |Re z| <= 170 by evenness. This is t <= 85, holding 23 zeros.
  Height is |Im z| <= 2, plus a pass at |Im z| <= 30.
- **Counting.** Real zeros come from sign changes. The total comes from the argument principle on 10-wide boxes.
  All non-real zeros were located, and the counts match.

| N | real in [0,170] | largest real | non-real in \|Im\|<=2 (all quadrants) | first upper non-real | non-real left of largest real? |
|---|---|---|---|---|---|
| 1 | 1 | 28.091 | 0 | 41.25+5.39i | no |
| 2 | 7 | 79.065 | 0 | 86.28+6.56i | no |
| 3 | 15 | 130.064 | 4 | 135.76+0.955i | no |
| 4-8 | 23 | 169.471 | 0 | beyond window | no |

- **Agreement with Haglund.** Our counts and largest zeros equal his 1/14.045, 7/39.532 and 15/65.032 after
  doubling z.
- **Where the lost zeros go.** Lost real zeros form rows of non-real zeros. N = 1 gives 41.3+5.4i, 52.1+14.3i,
  63.0+21.5i, 73.5+27.5i. N = 3 gives 135.8+1.0i, 143.8+5.6i, 151.4+10.2i, 158.9+14.5i. This fits Haglund's law
  x ~ (pi/2) y ln y.
- **Crossover.** The rows start near z ≈ 8(N+1)^2, so any fixed window is eventually free of non-real zeros.

Real-zero error |z_N - z_true|, with float64 floor 1e-13:

| N | #1 (28.27) | #2 (42.04) | #5 (65.87) | #10 (99.55) | #15 (130.2) | #20 (154.3) | #23 (169.5) |
|---|---|---|---|---|---|---|---|
| 1 | 1.8e-1 | lost | lost | lost | lost | lost | lost |
| 2 | 8e-8 | 6e-6 | 2e-2 | lost | lost | lost | lost |
| 3 | <1e-13 | <1e-13 | 1e-11 | 3e-6 | 1.6e-1 | lost | lost |
| 4 | <1e-13 | <1e-13 | <1e-13 | <1e-13 | 2e-13 | 2.5e-9 | 5e-7 |
| 5-8 | <1e-13 | <1e-13 | <1e-13 | <1e-13 | <1e-13 | <1e-13 | <1e-13 |

At fixed height the error decays roughly like exp(-pi (N+1)^2).

**Why there are finitely many real zeros.** This is a short argument, not kernel-checked.
1. Phi is even, so Phi'(0) = 0. Phi_N is not even.
2. Phi_N'(0) is approximately 3.9e-2, 8.3e-8, 1.4e-16 and 2.9e-28 for N = 1..4 (numerical).
3. Integrating by parts twice gives H^{(N)}(x) = -Phi_N'(0)/x^2 + O(x^-4). Meanwhile H_0(x) = O(e^{-pi x/8}).
4. So H^{(N)} has a fixed sign for large real x, and hence finitely many real zeros.
5. H^{(N)} has order 1 and is not a polynomial, so Hadamard gives infinitely many zeros. Almost all are non-real,
   and H^{(N)} is not LP.

## 3. Davenport-Heilbronn control

**Construction.**
- **Coefficients.** chi mod 5 with chi(2) = i, and a = (1 - i kappa)/2. Then c_n = 2 Re(a chi(n)), which gives
  (1, kappa, -kappa, -1, 0) for n mod 5 = 1, 2, 3, 4, 0. All are real.
- **Theta.** Theta(x) = sum n c_n e^{-pi n^2 x/5}. Then
  Lambda_f(s) = int_0^inf Theta(x) x^{(s+1)/2} dx/x = a Lambda(s,chi) + conj(a) Lambda(s,chibar).
- **Kernel.** Phi^DH(u) = e^{3u} Theta(e^{4u}), with H^DH(z) = int_0^inf Phi^DH cos(zu) du = Lambda_f(1/2+iz/2)/8.

**Checks.**
- Theta(1/x) = x^{3/2} Theta(x) to 20+ digits: Lambda_f(s) = Lambda_f(1-s), root number +1, Phi^DH even, H^DH real on the real axis.
- The closed form matches Lambda_f to 1e-43.
- Spira's zeros reproduce at s = 0.808517182 + 85.699348485i and 0.650830081 + 114.163342731i. In z these are
  171.3987 ± 0.6170i and 228.3267 ± 0.3017i.

| N | real in [0,240] | largest real | upper non-real, \|Im\|<=2 | non-real left of largest real? |
|---|---|---|---|---|
| 1 | 1 | 9.83 | none | no |
| 2 | 2 | 17.73 | 25.61+1.58i | no |
| 3 | 4 | 28.54 | 35.40+1.95i | no |
| 4 | 13 | 66.21 | none (row from 72.07+3.06i) | no |
| 6 | 19 | 89.42 | 94.12+1.64i | no |
| 7 | 26 | 113.69 | 117.68+1.56i | no |
| 8 | 32 | 133.25 | 137.19+0.57i, 143.27+1.79i | no |
| 9 | 53 | 200.99 | **171.399+0.617i**, 206.01+1.25i | **yes** |
| 11 | 64 | 238.32 | 171.399+0.617i, 228.326+0.305i | yes |
| 12-16 | 64 | 238.28 | 171.399+0.617i, 228.327+0.302i | yes |

**Diagnostic.**
- **Up to N = 8 the two families look the same.** DH truncations behave like zeta truncations: monotone zeros,
  spurious rows past a crossover near 8(N+1)^2/5, and nothing left of the largest real zero.
- **The violation arrives with convergence.** It appears at N = 9, exactly when convergence passes 171. It sits at
  the limit's zero, already accurate to 6 digits.
- **Real zeros converge at the same rate.** DH zero #40 (157.4) has error 8e-9 at N = 9 and <1e-13 at N = 11.

The family separates zeta from DH only by being close to the limit. No finite-N property holds for zeta and fails
for DH.

## 4. Lee-Yang angle

**Positive representation.** H^{(N)} = sum_n c_n(z), with c_n(z) = int_0^inf phi_n(u) cos(zu) du and
phi_n = pi n^2 (2 pi n^2 e^{4u} - 3) e^{5u} e^{-pi n^2 e^{4u}}.
- **The sign problem is cosmetic.** For u >= 0, 2 pi n^2 e^{4u} >= 2 pi > 3. So every phi_n > 0, and the -3 term
  never wins. No change of variable is needed.
- **Partition-function form.** H^{(N)}(z) = (1/2) int_R Phi_N(|u|) e^{izu} du. This is a one-continuous-spin
  partition function with positive weight, in the imaginary field iz. That is exactly the Lee-Yang variable.

**Why this does not help.**
- **Tautological in the limit.** For the full Phi, "Phi du has the Lee-Yang property" is RH, by Newman 1976.
- **The truncated weights fail Lee-Yang.** They have a kink at 0, which forces finitely many real zeros. The
  Lee-Yang theorem needs many spins with ferromagnetic pair couplings, each with a Lee-Yang single-spin measure.
  Here there is one spin carrying all the arithmetic, and summing over n is a mixture, which does not preserve LP.
- **Positivity does not separate zeta from DH.** On u in [0,2.5], Phi_N > 0 for zeta (N = 1, 2, 3, 8, 30). Phi^DH_N
  is also > 0 (N = 1..60), despite the ±kappa, ±1 coefficients (kernel_positivity.txt).

The only positive representation that shows the Euler product is Julia's gas,
zeta(beta) = prod_p (1 - p^-beta)^-1. There s is the temperature, and the series converges only for beta > 1.
No positive representation with s in a field variable is visible.

## 5. Next single computation

Drop half-line theta truncations. The one arithmetic family with proved near-real-rootedness is the Pólya-Hejhal
cosh approximates: even, smooth kernels with asymptotically 100% real zeros. The next step is to run the same DH
control on that family for N <= 12. It passes only if DH non-real zeros sit left of the largest real zero at some N
where zeta's do not. Expectation: the same Hurwitz-only separation.

**Files.** All under [Arda checkout]/gate0/leeyang/:
- core.py, scan.py
- analyze.py with summary.txt
- convergence.py with convergence.txt
- kernel_positivity.py with kernel_positivity.txt
- out_*.json, batch.log

conjecture1_proved = False.

## 6. Addendum: Pólya-Hejhal cosh approximants, zeta vs DH (run 2026-10-11)

### Verdict: NO-PRECURSOR, and worse than the half-line family

On the whole window, the DH cosh approximants have only real zeros for every N tested. Where DH has its off-line
pairs, they place real pairs instead. This coordinate does not see the failure of the Euler product at all.
All numbers below are numerical, not proved. conjecture1_proved = False.

### Definitions

- **Zeta kernel.** psi_n(u) = (2 pi^2 n^4 cosh 9u - 3 pi n^2 cosh 5u) exp(-2 pi n^2 cosh 4u). This is Polymath
  scale. In Shi's scale t = 4u it is Hejhal's Phi_{H,m}: 4pi^2 n^4 cosh(9t/4) - 6 pi n^2 cosh(5t/4), times
  exp(-2 pi n^2 cosh t). N = 1 is Pólya's "fake xi".
- **DH kernel.** psi^DH_n(u) = n c_n cosh(3u) exp(-(2 pi n^2/5) cosh 4u), with the same real coefficients
  c = (1, kappa, -kappa, -1, 0). It is built by the same substitutions: e^{au} becomes cosh(au), and e^{4u} becomes
  2 cosh 4u. The kernel is even and real, so the transform is real on the real axis.
- **Closed form.** int_0^inf cosh(au) cos(zu) e^{-lam cosh 4u} du = (1/8)[K_{(a+iz)/4}(lam) + K_{(a-iz)/4}(lam)].
  It matches direct quadrature to relative error 1e-26 or better.
- **Counting.** Same as before: argument principle plus sign changes on Re z in [0,240] with |Im z| <= 2.
  Extra passes with |Im z| <= 30 were run for zeta at N = 2 and DH at N = 4.
- **Important.** Sum_n psi_n does not equal Phi; the kernels differ near u = 0, as Shi notes. So these
  approximants do NOT converge to H_0 or H^DH as N grows. The notion of "convergence reaching height 171" does not
  apply. In N they stabilise to a different limit function, by N = 4 for zeta and N = 9 for DH.

### Results (numerical, not proved)

| family | N tested | real zeros in [0,240] | non-real, \|Im\|<=2 | non-real, \|Im\|<=30 | N-stability |
|---|---|---|---|---|---|
| zeta cosh | 1,2,3,4,5,6,8,10,12 | 38 for every N | 0 | 0 (N = 2) | zeros fixed to 6e-13 from N = 4 |
| DH cosh | 1,2,3,4,6,7,8,9,11,12 | 68 for every N | 0 | 0 (N = 4) | zeros fixed to 1e-12 from N = 9 |

**Question 1, zeta.** The approximants are real-rooted on the window for every N tested.
- **Not a good approximation.** Their zeros track zeta's only loosely. The first zero is at 15.21 against the true
  28.27. Median distance to the nearest true zero is 1.2 and the maximum is 13.1.
- **What is known.** Pólya 1926 proved N = 1 has only real zeros. For finite N, Hejhal 1990 (J. Anal. Math. 55,
  59-95) is stated by three secondary sources as "almost all zeros real". They are Conrey (Notices AMS 50, no. 3, 2003), Shi (arXiv:1502.06844, §3) and Haglund (arXiv:0910.5228, §1). Haglund adds "but infinitely many zeros
  off the line".
- **Conditionality not pinned.** Haglund says the method builds on Bombieri-Hejhal 1987, which assumed GRH. Conrey
  and Shi state the result with no hypothesis. I still could not read Hejhal's paper.
- **Consistency.** No non-real zeros appear below z = 240, even with |Im| <= 30. That fits "infinitely many but
  asymptotically negligible" if the exceptions sit higher up.

**Question 2, DH.** No non-real zero appears for any N in 1..12, anywhere in [0,240] x [-2,2].
- **The off-line pairs become real pairs.** DH's off-line pair at z = 171.399 ± 0.617i becomes two real zeros at
  169.49 and 173.39 in the N = 9 approximant. The pair at 228.327 ± 0.302i becomes real zeros at 227.59 and 229.87.
- **Counts.** That is why the approximants have 68 real zeros against DH's 64 real zeros plus 4 off-line zeros on
  Re z >= 0.
- **Elsewhere.** The other DH-cosh real zeros sit close to DH's: median distance 0.46, maximum 3.6.

So there is no precursor, and indeed no failure at all. On this window the cosh family makes DH look like it
satisfies RH.

### Reading

- **The two truncation families are blind in opposite ways.**
  - Half-line truncations do converge to the target. They see DH's off-line zeros only through Hurwitz, once
    converged.
  - Cosh approximants never converge to the target. They are real-rooted on the window for zeta and DH alike,
    because Pólya's mechanism is K-Bessel real-rootedness in the dominant n = 1 term. That mechanism ignores the
    coefficients' multiplicativity.
- **Hejhal does not separate either.** "Almost all zeros real" plausibly holds for DH-type combinations too.
  Bombieri-Hejhal's 100%-on-the-line results are exactly for such linear combinations of L-functions. So it cannot
  separate zeta from DH either.
- **Overall.** Neither coordinate passes constraint C1. P2 via theta-type approximants should be closed.

Files: polya.py, summary_polya.txt, out_pz_*.json, out_pdh_*.json and batch_polya.log in gate0/leeyang/.
