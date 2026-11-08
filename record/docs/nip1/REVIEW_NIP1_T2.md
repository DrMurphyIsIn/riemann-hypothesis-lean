# REVIEW_NIP1_T2: bb's review of NIP-1 T2 (the Arb certification of the Conrey–Li witnesses)

2026-11-03. **AI review by bb, NOT an operator read-back.** Nothing here is progress on RH.

**Objects.**
- T2/MEMO.md **af890db6**;
- t2_conrey_li_arb.py **8e0fef94**;
- t2_conrey_li_arb.out **920c7612**;
- SCOPE.md de9bbae8.

**What bb did.**
- Read the script in full.
- Re-ran a scratch directory copy (python-flint 0.6.0, 450 bits).
- Recomputed both witnesses independently in mpmath (50 digits) with its own ξ.
- Re-derived the kernel identity by hand.

No team file other than this one was written.

## Verdict: CERTIFIED, PASS. de Branges's (3.1) and (3.3) are false for ζ, a new closed row

- **Re-run.** bb's run of the scratch copy gives output **byte-identical** to the record (md5 920c7612) and ends "CERTIFIED".
- **Independent recomputation.** bb's own mpmath code agrees:
  - zetazero(34) = 0.5 + 111.0295355431696745246564503099443504153459684i, the certified enclosure's midpoint to all shown digits. This
    is consistent with Conrey–Li's "34th"; the ordinal is not load-bearing, as the memo says.
  - Re[−ξ′(ρ)ξ(1+ρ)] = −5.38910050718294518144385287237·10⁻⁶⁹.
  - Re[ξ(1+282i)/ξ(2+282i)] = −1.319572933720834407131353·10⁻⁴.

## The four certifier checks

| check | finding |
|---|---|
| **ball domain** | The witness is evaluated on **ρ = acb(1/2, T) over the whole certified box T** (±2.3·10⁻¹³²), not at a point. ξ, ξ′ come from `acb_series([s0, 1], 2)` with s0 the ball, so both coefficients are rigorous for every point of the ball. ξ(1+ρ) uses the same box. There are no branch issues: π^{−s/2} goes through the real log π; Γ(s/2) and ζ(s) are at Re s = 1/2, 3/2, and Re s = 1, 2 for W′ ✓ |
| **bound direction** | Every decision is a certain Arb comparison: `Xlo < 0` / `Xhi > 0` for the sign change; `Fp.contains(0)` aborts; `T.contains_interior(N)` is Moore's inclusion test; `val.real < 0` and `g < 0` are certain only if the whole ball is negative. The final "CERTIFIED" requires all five ✓ |
| **tail / series truncation** | **No user-level truncation.** ζ, Γ, exp and log are Arb's rigorous acb functions (internal error bounds). The power series is used only to order 2, as exact Taylor coefficients ✓ |
| **split consistency** | Interval Newton: N = t_m − Ξ(t_m)/Ξ′(T) with t_m ∈ T and the derivative enclosed over all of T, not containing 0. N ⊂ int T at every step (it 0–3) gives exactly one zero, and that zero is in N; T := N each step. The (W) evaluation uses the final T, which contains t*. Ξ(t) = Re ξ(½ + it) is exact (Ξ is real), and Ξ′ = Re[iξ′] ✓ |

**Minor (no effect).**
- `unique_certified` is set if any step's inclusion holds. All four steps hold here, and in any case N always contains the zeros in T,
  so the final enclosure is valid.
- The initial sign-change check is redundant given Moore's inclusion, but harmless.

## The kernel identity Re K(w, w+i) = Re[−ξ′(ρ)ξ(1+ρ)]/2 ✓ (bb's own derivation)

**Setup.**
- E(z) = ξ(1 − iz).
- E^♯(z) := conj E(z̄) = ξ(1 + iz) = E(z − i), by the functional equation; this is Conrey–Li's Ē.
- A zero of E is w = i(ρ − 1). For ρ = ½ + iγ, w = −γ − i/2, so Im w = −½.
- With E(w) = 0, de Branges's kernel is K(w, z) = −E^♯(z)·conj E^♯(w)/(2πi(w̄ − z)). The memo drops the positive factor π, which does
  not affect the sign.

**The limit at z = w + i.**
1. Both parts vanish: the numerator because E^♯(w+i) = E(w) = 0, the denominator because w̄ − w − i = −2i·Im w − i = 0.
2. L'Hôpital in z gives K(w, w+i) = E′(w)·conj E^♯(w)/(2i).
3. Substitute E′(w) = −iξ′(ρ), and E^♯(w) = E(w − i) = ξ(ρ − 1).
4. conj ξ(ρ − 1) = ξ(ρ̄ − 1) = ξ(−ρ) = ξ(1 + ρ), using ρ̄ = 1 − ρ on the line and the functional equation.
5. Hence K(w, w+i) = −ξ′(ρ)ξ(1+ρ)/2 ✓.

**Why this is the necessary condition.** With F = K(w, ·), F(z + i) = c·E(z)/(z − w), because w̄ − i = w. That function is in H(E):
- F/E = c/(z − w), and w is in the lower half-plane;
- F^♯/E = c̄·E^♯/((z − w̄)E), whose pole at w̄ is cancelled because E^♯(w̄) = conj E(w) = 0.

So F is admissible in (3.1), and Re⟨F, F(·+i)⟩ = Re K(w, w+i). This is exactly Conrey–Li Thm 1's necessary condition.

**(W′).** W(w)/W(w+i) = ξ(2+282i)/ξ(1+282i) at w = −282 (Im w = 0 > −½). Re(1/a) has the sign of Re a, so the certified
Re[ξ(1+282i)/ξ(2+282i)] < 0 refutes Thm 2's conclusion, and hence (3.3) ✓. The normalisation (Conrey–Li's ξ, no ½) does not affect any
sign ✓.

## Status

**Record.** de Branges's positivity conditions (3.1) on H(ξ(1−iz)) and (3.3) on F(1/ξ(1−iz)) are **POSITED and FALSE**, now
ball-certified. Add a closed NIP-1 row (type B), as SCOPE §1.2 and T2 say.

**Citations.** de Branges's own papers are CITED-SECOND via Conrey–Li, as the memo says honestly. Sarnak's numerics-free proof of
(3.3)'s failure (Conrey–Li p. 9) is PROVED-CITED.

No RH-facing claim. AI review by bb, NOT an operator read-back.
