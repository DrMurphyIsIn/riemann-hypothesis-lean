# Local Lefschetz term at 0 on BC(O(1)): consolidated status (2026-10-12)

**Question** ([owner]-23, gate2/q3_div1_trace.md §6). Does the Lefschetz–Verdier local term at the fixed
point 0 of u ∈ Q_p^× acting on BC(O(1)) reproduce Connes's local weight geometrically, including the
conductor term for ramified characters?

**Sources.** memo.md (author), verify/report.md (referee 1, which includes the §10 addendum and the route
comparison), verify2/report.md (referee 2, on referee 1's Route A).

**Provenance.**
- The author and both referees are agents launched by this session (the Riemann session). That is a
  same-session review.
- **Independent review (2026-10-12).** A referee agent of a DIFFERENT session ([owner]-23, "Riemann geometry
  research") verdict: CONFIRMED MODULO formal inputs, no mathematical error found. Report:
  gate3/lv_referee/report.md.
- This is AI review only; no human has refereed it.

## Results
In pullback convention, loc_0(u) = 1/|1 - u|_p. That is Connes's 1/|1 - u^{-1}|_p in his xi(u^{-1}x)
convention. 23's unitary weight carries an extra |u^{-1}|^{1/2}, put in by hand.

| Claim | Status |
|---|---|
| The local term is well defined (HKW 1709.06651 §5.3); Fix(u) is the zero section for every u ≠ 1 | PROVED |
| The fixed-point multiplicity p^{v(u-1)} equals Serre's i_G | PROVED |
| Global traces 1 (RGamma) and \|u\|^{-1} (RGamma_c); character identities | PROVED |
| \|u\| ≠ 1: loc_0 = 1 (contracting), \|u\|^{-1} (expanding); also u ∈ mu_{p-1}, and p = 2 with u = -1 | PROVED mod (L) |
| \|u\| = 1, u ≠ 1: loc_0 = p^{v(u-1)} (Route A: interpolation over the CLOSED s-disc + Artin–Schreier y^p - y = x^{p^n - 1}) | PROVED mod (L), the corrected (T) (proved in verify2) and deperfection (citation-level); checked by two referee agents of the same session (not an independent review under the project's provenance rule) |
| Conductor: Pf_triv - Pf_chi = m log p f(0) for every character (Artin's formula) | PROVED mod (L) and deperfection; character sums checked mod 2^6, 3^4, 5^3, 7^3 (in floating point at 1e-9, not exact arithmetic) |
| j_! local term = -Swan | Needs additivity of local terms for v-sheaves (GAP, not in print) |

Route B (the memo's §10 deformation over O_C) also works. It needs (L) plus a characteristic-0
rigid-vs-diamond comparison, which is not in print, so it is the heavier route.

## Remaining formal inputs
- **(L).** Local terms are unchanged by restriction to an open set, for correspondences on v-sheaves. HKW Lemma
  4.3.7 covers the identity case. Rated low difficulty; not in print in general.
- **Deperfection.** Passing between the imperfect disc and its perfection. Citation-level.
- **For j_! only.** Additivity of local terms in distinguished triangles.

## Corrections recorded
- The memo's "Fontaine-sequence identity" loc = |1/(1-u)|_p is a tautology. It is not evidence, and the
  check that claimed it is vacuous. The Q1 Lemma C "holomorphic" lead is false on a single space.
- The memo's boundary/Teichmüller bookkeeping is wrong as stated: those points lie outside the closure of
  the disc. The stalk/costalk story is a heuristic except for contracting maps on schemes.
- Referee 1's tube lemma (T) was wrong as written. It is corrected in verify2.
- Route A holds only over the closed s-disc. At s = 1/t a fixed point splits off.

## Scope
This is purely local. It places Connes's p-adic weight, conductor included, as a genuine geometric fixed-point
term on the Fargues–Scholze space. It says nothing about Weil positivity. conjecture1_proved = False.

## Independent referee's points (session 23, gate3/lv_referee/report.md)
- **(L) is the single load-bearing unwritten lemma.** It needs five formal items, (a) to (e) in report section B.
  Item (e) was missing from referee 1's sketch: beta closed-open in Fix(c_U) implies closed-open in Fix(c)
  only if Fix(c) -> S is separated. That holds here, but it must be stated.
- **Route A never assumes "local term = multiplicity".** The referee re-proved tr(sigma | H^1) = -(d-1)
  independently, by Galois conjugacy.
- **Deperfection can be bypassed.** Use HKW's v-sheaf formula on (C^perf)^diamond over Spd C (Stacks 04DY,
  [Sch17 §27]). Then HKW 5.3.2 is not needed.
- **Coefficients.** HKW works with torsion Lambda, so "loc = p^n" needs a stated passage over all l^k and all
  l ≠ p. The memo's Lambda = Q-bar_l lies outside HKW as written.
- **Convention.** Route A's c = (id, h) is the pullback correspondence of h^{-1}. Fix one convention before
  reusing it for |u| ≠ 1.
- **NOT evidence: tautological or hard-coded checks.** bs_trace (c), route_a_checks (2), multiplicity's i_G
  line, p1_toy's deduced terms and table, and coherent_vs_ladic (2) and (3).
- **Scope.** (4) shows that the VALUES of the geometric local terms reproduce the conductor, not that a
  single trace produces it. The u-integral and its regularisation lie outside Lefschetz–Verdier.

## Formal lead for the unit shell and conductor (from 23's glean of AxiomMath/DedekindZetaZeroFree, Apache-2.0)
- **The object.** The Kazhdan-Patterson local beta integral ∫ eta(y)|1 - y|^{s-1} d^x y.
- **Where it is.** It is evaluated in closed form, conductor exponent included, by betaIntegral_eq_rationalBeta
  via rationalBeta_shell_sum.
- **Coverage.** Only cubic (mu_3-valued) unit characters and |u| < 1. The shell-sum lemma itself does not depend
  on the character, so it is a candidate formal starting point for the conductor step.
- **References.** Clone at glean/DedekindZetaZeroFree; catalog
  glean/g_tate_adelic.md (gap G4); report glean/GLEAN_REPORT.md.
