# PAR-1 track A note: at window scale, the "parity ceiling" is a one-coefficient precision effect (lead, 2026-10-20; rev 4)

conjecture1_proved = False. AI work. bb's review (REVIEW_A.md, final md5 9da02f81, in par1/A/ and [auditor's tree]/review_par1/A/):
numbers VERIFIED, all nine certificates RE-CERTIFIED independently (3072-bit wcert2 and bb's own mpmath evaluation), rev 3 PASS;
the RS addendum rs_source.md (a6a750ba) PASS. Rev 4 applies bb's three notes on rev 3 (pre-edit copies note_pre_rev2_445465e9.md,
note_pre_rev3_c3a50ca9.md, note_pre_rev4_9151139d.md). KT-PAR1 v3 is IN FORCE (the user approved it on 2026-10-20; PLAN 033c93b5);
§4 is the proposal for the gate, which scores it. Nothing here is progress on RH.

Labels: **CERTIFIED** (python-flint arb, exact dyadic witness, WW-1's `wcert2.certify`, not a kernel check), **COMPUTED** (float64,
WW-1's `wf64`), **PROVED** (argued here, elementary), **RECORDED** (on the record, with anchor), **FROM MEMORY**. Half-width L
throughout (supp g ⊂ [−L, L], prime terms at n ≤ e^{2L}).

Files (par1/A/): `a_scan.py` 64810080, `a_bisect.py` 6af44bb4, `a_cert.py` 762a2179, `a_cert.json` 30f1e156, `a_cert2.py` 7157f023,
`a_cert2.json` f5a31cac. They import the WW-1 W1 engines (ww1/W1/out/wobjects.py, wf64.py, wcert.py, wcert2.py) unchanged; `a_cert.py`
registers the altered combs in memory only. bb's independent re-run: [auditor's tree]/review_par1/A/recert/.

## 0. What is already on the record (A4)

Most of the computation reproduces RECORDED results, which the lead should have cited before running it:
- **Deleting the prime 2.** WW-1 W3 found the crossing L_A = 0.37160 (K + POLE, odd block; ww1/W3/margin.md:139), certified ≤ 0.377
  (:149–155). It concluded that positivity past L_A uses the sign of the prime term, and that the perturbative method fails beyond
  L* = 0.3716 (:44–47). That is the content of §2(ii).
- **Pinning c(2).** CX-1 X1a: c(2) ∈ log 2 + [−5.6e−5, +2.15e−6] at 2L = log 3, outer bounds CERTIFIED and re-certified by bb
  (cx1/X1a/cstar.md:53–56; cx1/gates/gate0.md:95–97). That is §2(i)'s L = 0.549 row.
- **The upper side binds first.** CX-1 X3: upward tolerance at most 6.3e−6 at L = 0.54; "the downward room is 18–26 times larger"
  (cx1/gates/gate0.md:92–94). WW-1 recorded that Λ(2) × 1.01 breaks at 0.45 (ww1/W1/crossings.md:434).

**New in this note:**
- the 𝒮_eff / reach-lemma framing;
- certified witnesses at L = 1/2 for s ∈ {1.0001, 0.997, 2, 0};
- the two-sided reruns that decide the face (§2(iv), §3).

## 1. The setting

For log 2/2 < L < log 3/2 (0.34657 < L < 0.54931) the only prime point in ζ's window form is n = 2. The prime power 4 enters only at
L = log 2 (crossings.md:52). Change only that coefficient, c(2) = s·log 2, keeping ζ's archimedean side, pole and every other datum.
The form is Q_L(s) = Q_L(1) − (s − 1)M_L, linear in s, so the values of s that keep it positive semidefinite form an interval
[s_lo(L), s_hi(L)] containing s = 1.

**Control.** ζ's computed λ_min at L = 1/2 is 9.342e-7 (N = 96), matching W1's 9.334e-7 (crossings.md:52) and bb's re-run.

## 2. Results

**(i) The tolerance on c(2) (COMPUTED, N = 96; N = 128 agrees at L = 0.45, 0.5, 0.549).**

| L | s_lo | s_hi | ζ's λ_min |
|---|---|---|---|
| 0.35 | −5.11 | 5.69 | 1.19e-3 |
| 0.36 | −1.23 | 2.36 | 8.50e-4 |
| 0.38 | 0.388 | 1.237 | 4.07e-4 |
| 0.40 | 0.781 | 1.056 | 1.81e-4 |
| 0.45 | 0.9801 | 1.00204 | 1.62e-5 |
| 0.50 | 0.99879 | 1.000074 | 9.34e-7 |
| 0.549 | 0.999918 | 1.0000031 | 5.63e-8 |

At L = 1/2 the window stays positive only if c(2) is within +0.0074 % and −0.12 % of log 2. The 0.549 row agrees with X1a's certified
pinning (§0).

**(ii) Deleting the prime 2 (reproduces W3's L_A).** s_lo(L) = 0 at L ∈ (0.371600, 0.371602) (COMPUTED, N = 96 and 128). The comb
Λ − log 2·δ₂ has CERTIFIED negative quotients at L = 0.3725 (−2.54601042e-3, odd), which sharpens W3's certified 0.377, and at
L = 0.38 (−2.35881026e-2).

**(iii) At L = 1/2, where ζ's window is PROVED positive (KWin2, 2L ≤ 1). CERTIFIED negative quotients:**
- s = 1.0001: −3.2545286e-7 (even);
- s = 0.997: −2.8940590e-4 (odd);
- s = 2: −0.4643598 (even);
- s = 0: −0.3222422 (odd).

**(iv) Raising c(2) by 0.00104 (CERTIFIED).** The comb with c(2) = 1.0015·log 2, raised by 0.0010397, and every other value Λ's has
CERTIFIED negative quotients at L = 0.46 (−4.1549270e-6), 0.47 (−9.8296896e-6) and 0.48 (−1.3804184e-5).

## 3. The classes, and what fails in each

**Which reading of 𝒮_eff(N) (A3).** Two readings are possible.
- **Finite reading:** nonnegative combs on n ≤ N, with each explicit upper bound applied to the restricted comb.
- **Full-comb reading:** the comb is defined for all n, and every explicit bound for all x ≥ 2 applies to the whole of it.

This note states which reading each claim uses.

**Ceiling for 𝒮_eff, citation-free (finite reading).** For L < 0.5493, e^{2L} < 3. The deletion twin restricted to n ≤ e^{2L} is the
zero comb, which satisfies every upper bound with a nonnegative right side (PROVED). By the CX-1 reach lemma (cx1/gates/gate0.md:90),
no argument whose premises are only 𝒮_eff plus ζ's archimedean and pole data establishes window positivity for every member at
L ≥ 0.3725. This is an UPPER bound on the class's reach only (crossings.md:36–37); no lower side is claimed. Under the full-comb
reading the same holds given Λ ∈ 𝒮_eff, which rests on the explicit theorems (FROM MEMORY; owed at source). Lowering a nonnegative
comb preserves every upper bound (PROVED).

**The parity-breaking classes (A1, A2; PLAN v3.1 R1).** A total-mass lower bound such as ψ_c(x) ≥ c·x does not break parity in comb
form: a P₂-weighted twin with the prime number theorem's mass satisfies it. What breaks parity is lower-bound information on the comb's
mass **on primes**. The two decisive witnesses each lie in such a class:
- **Upper side, class {c ≥ Λ pointwise} (A1).** (iv)'s comb lowers nothing, so it satisfies c(n) ≥ Λ(n) for every n: complete
  pointwise lower-bound information, support and mass on primes known. It still fails at L = 0.46.
  - Its upper-bound membership uses the full-comb reading: the raise 0.0010397 is below Rosser–Schoenfeld's slack at x = 113,
    1.03883·113 − ψ(113) = 0.0010647 (COMPUTED by the lead and bb; the minimum slack over 2 ≤ x ≤ 10⁷ is at x = 113, bb).
  - The constant 1.03883 (Rosser–Schoenfeld 1962, Thm 12) and the Brun–Titchmarsh members containing 2 (classes 2 mod q) are FROM
    MEMORY and owed at source.
- **Lower side, class {c ≥ 0.997·Λ pointwise} (A2).** The comb 0.997·log 2·δ₂ + (Λ elsewhere) lies in 𝒮_eff (it lowers a value) and
  in the parity-breaking class {c ≥ 0.997·Λ}: a lower bound on the mass on primes with 0.3 % relative precision. It fails at
  L = 1/2, where ζ is PROVED positive (§2(iii), CERTIFIED). Under the finite reading no citation is needed for this one; under the
  full-comb reading its membership needs Λ ∈ 𝒮_eff, like every lowered comb.

**Scope (bb's N1).** Below L = log 3/2 the window sees one coefficient. Parity, an asymptotic property of data like 1 ± λ, cannot be
expressed there. The verdict rests on the mechanism, not on any particular L: a relative precision δ on c(2), upward or downward,
fails once the tolerance s_hi(L) − 1 or 1 − s_lo(L) falls below δ, and lower-bound information on primes does not change that. Within
L < 0.5493 the tolerance only falls to about 3.1e-6 upward and 8.2e-5 downward, so finer δ belongs to WW-1's multi-coefficient regime;
the verdict needs only one parity-breaking input that fails, and both witnesses (A1, A2) qualify. (iv)'s L = 0.46 reflects the printed precision of 1.03883: with seven digits the room shrinks to 2.5e-7 and the failure moves
past 0.549.

## 4. Proposed answers for the gate (for the user, then the gate; negatives to the user first)

- **Precision: NOT parity at window scale (L < 0.5493, one coefficient), by PLAN v3.1 §3's second REFUTED branch.** The obstruction
  persists for a parity-breaking input: complete pointwise lower bounds on primes (§3, A1), and 0.3 % lower bounds (§3, A2). It is not
  scored through the identification with WW-1's precision wall (Q4). It says nothing about asymptotic parity.
- **Direction, for the prime-sum lower bound of O1 only, at window scale: NOT parity, by the same branch.** It rests on the A2 witness:
  a parity-breaking lower bound of 0.3 % precision still fails where ζ is proved positive. (W) itself is untouched and stays UNDECIDED.
- Owed for the A1 witness only: Rosser–Schoenfeld 1962 Thm 12 at primary source (read secondary in rs_source.md, PASS), and
  Montgomery–Vaughan's Brun–Titchmarsh at source for Λ's membership. bb recommends the count form plus its log-weighted corollary
  (θ ≤ π·log x); A1 holds either way, the slack in any class containing 2 being at least log(x/2) > 0.405. The form is the gate's call.
  A2 needs neither under the finite reading.

Scope: these are statements about arguments whose only premises are the class plus ζ's archimedean and pole data. KWin2 and W4 use exact
Λ at small n and are outside the barrier (bb's (ii)(b)).
