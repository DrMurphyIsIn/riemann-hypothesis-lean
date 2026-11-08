# PREREG — ORTH-1 track heightpos (non-torsion height positivity)

Date 2026-11-05. Written BEFORE any deciding computation (the only computations run so far are the input probe
scripts/probe_curve.gp — curve data, canonical height, the denominators B_k of x([k]P) for k ≤ 16, orders of P mod p — and a
PARI convention check scripts/ellxn_convention.gp; neither decides anything below). This file is never edited afterwards
(PREREG_AMEND.md if needed). conjecture1_proved = False. Nothing here is progress on RH.

## 0. What is being decided

SQ-2 (lam Props C–D, CITED-RECORD sq2/lam/MEMO.md:174–227) showed that on the CM arithmetic surface E/O_K the TORSION
multisections T_𝔞 carry ζ_K's prime side Λ_K(𝔞/𝔟)·N(𝔞/𝔟)^{−1/2} in the finite part (Lubin–Tate torsion valuations at
prime-power label ratios), and that Faltings–Hriljac (Néron–Tate height of torsion = 0) mirrors it away at ∞. The heightpos idea
is to replace torsion by NON-torsion objects, whose Néron–Tate height is strictly positive (no mirror). The natural λ-compatible
non-torsion family is the DIVISION-POINT family S_m := {Q ∈ E(Q̄) : [m]Q = P} of a fixed non-torsion P (the torsion family is the
case P = O). The test decides WHAT the finite part of the pairing of two such multisections is at good primes: (A) ζ_K's prime side
Λ_K at prime-power ratios (then the non-torsion family keeps the ζ_K content and drops the mirror: the heightpos door is open and
the memo's verdict must be re-examined), or (B) the primes of the elliptic divisibility sequence of P (then the family's only
arithmetic datum is ĥ(P), as lam D's was Ô²: no ζ_K, no zeros, and the track's verdict is NO).

## 1. Objects (exact)

- E: y² = x³ − 25x over ℚ (CM by ℤ[i]; conductor 800; bad primes 2, 5; good primes = all p ∉ {2, 5}). COMPUTED (gp 2.17.4).
- P = (−4, 6) ∈ E(ℚ), non-torsion: ĥ(P) = 1.89948217… (gp ellheight, COMPUTED). E(ℚ)_tors has order 4.
- B_k := the positive integer with x([k]P) = A_k/B_k², gcd(A_k, B_k) = 1 (elliptic divisibility sequence of P). B_1 = 1, B_2 = 12,
  B_3 = 2257 = 37·61, B_4 = 2²·3·7²·31·41 … (COMPUTED, probe). Orders of P mod p (COMPUTED, probe): p=3: 2; 7: 4; 11: 6; 13: 5;
  17: 5; 19: 10; 23: 12; 29: 10; 31: 4; 37: 3; 41: 4. Reduction type: p ≡ 3 (mod 4) supersingular (a_p = 0, formal-group height
  h = 2, q := p²); p ≡ 1 (mod 4) ordinary (h = 1, q := p).
- Non-torsion family. For m ≥ 1, Ψ_m(x) := Π_{Q ∈ E(Q̄), [m]Q = P} (x − x(Q)) ∈ ℤ[x], monic of degree m², squarefree
  (x(Q) = x(Q′) with Q ≠ Q′ ∈ S_m forces Q′ = −Q, hence 2P = O, false). Computed as A_m(x) − x_P·B_m(x) from PARI ellxn
  (x([m]Q) = A_m/B_m), after the convention check. Labels L := {1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13}.
- Torsion control (lam's family on THIS curve). Ψ^tors_m(x) := primitive m-division polynomial in x (roots x(T), T of exact
  ℤ-order m, modulo ±; = Π_{d|m} elldivpol(E, d)^{μ(m/d)}), labels {3, 7, 9, 11, 21} (lam's set minus 27, 33, for cost); for these
  m (products of inert primes) the ℤ-annihilator and the ℤ[i]-annihilator agree. Degrees 4, 24, 36, 60, 192.
- Quantity: R(m, n) := Res(Ψ_m, Ψ_n) = Π_{Q ∈ S_m, Q′ ∈ S_n} (x(Q) − x(Q′)) ∈ ℤ for m < n in L (55 pairs); R^tors(m, n) likewise.
  Recorded: v_p(R(m, n)) for all primes p ≤ 200; the "good part" R′(m, n) := R with all factors 2, 5 removed.

## 2. Predictions (the test; each can fail)

Notation: for a pair (m, n) and ε ∈ {+1, −1}, k_ε := |n − ε m|, b_ε(p) := v_p(B_{k_ε}) (0 if p ∤ B_{k_ε}); a(p) := v_p(mn);
q := p^{h(p)}. The valuation multiset V(a, b) of the q^a solutions R in the formal group of [p^a]R = S, v(t(S)) = b ≥ 1:
V(0, b) = {b}; V(a, b) = ⋃_{β ∈ V(a−1, b)} Sol(β), with Sol(β) = {β − 1} ∪ (q−1)×{1/(q−1)} if β > 1 and Sol(β) = q×{β/q} if
β ≤ 1 (Newton polygon of [p](T) − s: PROVED in MEMO §3). Σ V(a, b) denotes the sum of the multiset.

- P1 (support; PROVED in MEMO §3, Theorem HP(i)). For every pair (m, n) ∈ L² and every good prime p:
  v_p(R(m, n)) > 0 ⟹ p | B_{n−m}·B_{n+m}. Operational test (no factoring): with G := B_{n−m}·B_{n+m}, repeatedly divide R′ by
  gcd(R′, G) until the gcd is 1; P1 holds for the pair iff the remainder is 1. FAILS if any pair leaves a remainder > 1; in
  particular it FAILS if a prime-power label ratio n/m = p^k produces v_p(R) > 0 with p ∤ B_{n±m} (ζ_K-type support, case (A)).
- P2 (exact valuations; PROVED in MEMO §3, Theorem HP(ii)). For every COPRIME pair (m, n) and every good prime p ≠ 3 with p ≤ 200:
  v_p(R(m, n)) = Σ_{ε=±1} [b_ε(p) ≥ 1]·Σ V(a(p), b_ε(p)).
  (p = 3 is excluded because P mod 3 is 2-torsion, so some Q ∈ S_m reduce to 2-torsion and x − x(Q) is not a uniformizer there;
  for p = 3 only the inequality v_3(R) ≥ the same right-hand side is predicted.) FAILS at any single (m, n, p) where the equality
  (resp. inequality at p = 3) does not hold.
- T1 (torsion positive control = lam Prop C replicated on a new curve; CITED-RECORD lam/MEMO.md:206–211 with lam's conversion
  factors ½·½ and log N𝔭 = 2 log p). For m < n in {3, 7, 9, 11, 21}: the part of R^tors(m, n) prime to 10 equals p^{φ_K((m_min))/2}
  if n/m = p^k with p inert (pairs (3,9): 3^4; (3,21): 7^4; (7,21): 3^24) and equals 1 otherwise (the other seven pairs).
  FAILS if any pair differs. (If T1 fails the pipeline is wrong and no claim is made from P1/P2.)
- Reading. P1 ∧ P2 ∧ T1 = case (B): the non-torsion family's finite part at good primes is the finite part of the Néron–Tate height
  of [n ± m]P (EDS primes), the Lubin–Tate torsion structure that carried Λ_K appearing only on top of EDS support when p | mn;
  no dilation law in n/m; the only arithmetic datum is ĥ(P). Verdict NO on KT-ORTH1 item 3 for this construction.
  ¬P1 (a good prime off the EDS support): case (A) possible; the memo must say so and the track stays open.
  ¬P2 ∧ P1: the support statement stands (B) but the valuation formula is wrong; report as a failed sub-prediction.

## 3. Calibration per CORE closure rule (i)–(v); F6 clauses

The construction is defined on a CM elliptic curve over O_K and carries, at most, ζ_K-data (K = ℚ(i)); it has no form in a test
function g (its "test functions" are labels m), so every clause that asks for a window form is UNDEFINED, with the reason:
- (i) DH: no curve, no Euler product, no multisections — UNDEFINED (F6). The construction cannot be run on DH, hence cannot
  fail on it at a named step: this is itself a failure of KT-ORTH1 item 5 for the construction.
- (i) EP5 / ℚ(√−5) guard: a CM curve with End = ℤ[√−5]... is of Shimura type over the Hilbert class field (h = 2; sq2 S4). The
  division-point family would carry at most the EDS of its P; the ℚ(√−5) guard (End(E)-only must fail, isogeny-class sum may
  pass) is UNDEFINED for a family that carries no L-function at all (prediction: none appears; sq2 S4 already recorded that the
  design cannot separate EP5 from ζ_{ℚ(√−5)}). Not run.
- (ii) quadratic ζ_K zeros: the family carries no zero information at any level (cm Theorem C for torsion; here the finite part is
  an EDS, prediction (B)); consistency with verified zeros is vacuous.
- (iii)–(v) Weng W, W_T, lift blindness: no variety, no lift — UNDEFINED (F6).
- Mahler/Jensen route (MEMO §2 candidate M): calibration IS defined (Dirichlet polynomials from any coefficient sequence) and the
  record of Dubon 2026 (CITED-READ, unaudited preprint, Thm 2.5 + Remark 7.2) says the Jessen zero-density concentration at
  Re s = 1/2 holds for every fixed Dirichlet character, principal or not, from the L² energy alone: it therefore does NOT reject DH
  (a bounded-coefficient combination of L(s, χ), χ mod 5) — prediction: KT4 fails for that route; no computation needed.

## 4. Falsification summary

The memo's verdict (NO: the non-torsion family escapes the mirror but lands on Néron–Tate positivity of a single Mordell–Weil
datum, not on ζ_K's prime side) is REFUTED if P1 fails on any pair. It is weakened (formula error, verdict qualitatively intact) if
P2 fails with P1 holding. It is VOID (pipeline error) if T1 fails.

## 5. Cost plan

gp 2.17.4, single process, ≤ 1 CPU-h expected (resultants of degree ≤ 169 × 121 with large integer coefficients; the torsion pair
(11, 21) is 60 × 192). Outputs: out/nontorsion_resultants.txt, out/torsion_control.txt, out/check_predictions.txt (python).
