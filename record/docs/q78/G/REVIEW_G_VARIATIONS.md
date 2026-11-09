# REVIEW_G_VARIATIONS: the 199-programme variations (V0-V6) and the proposed G-track changes

*AI review by bb, NOT an operator read-back.* 2026-10-27.

**What was reviewed:**
- q78/G/G_VARIATIONS.md fc6a6822;
- g_window_curve.py 0b14c970 and its output g_window_curve.out c6eab0f8;
- the pinned rcs_grh bfcf5805 (its M, B and dM, and the docstring's H2/H4 notes).

**bb's checks** ([auditor's tree]/review_cn1/q78/, copied to q78/G/):
- bb_window_check.py 7c7714ca, output 8ee0310f: V2 recomputed by a different locating method.
- bb_dM_monotone_scan.py fce43687, output cf906570: (i), a point scan, NOT a certificate.
- A one-line count: 137 fundamental -d with 200 ≤ d ≤ 652.

## Verdict

**V0 is right in substance and genuinely useful.** It turns (S) into a q-dependent window, and V2's curve is a good yardstick. Four
points need attention:

1. **The window must be CLOSED at σ*(d).** (a) and (b) are both off at the endpoint (§1).
2. **"I_d is an interval with lower end 1/2" reduces to ONE function.** For every d at once it is equivalent to d_M(σ) being
   increasing on (1/2, 1). bb's scan supports that, but it is the still-open H4 item. The lead's script computed only the TOP of I_d
   (§2).
3. **V4's first-order collision is plausible, and in fact expected.** The Goldfeld-Schinzel-type main term and Lemma Z's forced zero
   are the same Epstein computation near s = 1. Low prior (§3).
4. **V5 conflicts with the ADOPTED KT-G0 Gate 1,** which kills h = 1 inputs by design. It needs its own KT branch (§4).

V2's table is REPRODUCED to every printed digit (§2).

## 1. (ii) The V0 logic, and continuity at σ*

**What holds.** Under h = 1 (w = 2, d > 4), ζ_K = Z_Q/2 ≥ (M - B)/2. ζ(σ) < 0 on (0, 1), and L(1, χ) > 0. So at every point of
I_d = {σ in (1/2, 1): M - B > 0}, L(σ, χ_{-d}) < 0. This is correct.

**The endpoint.** By definition M - B = 0 at σ* = sup I_d. That gives only Z_Q(σ*) ≥ 0, so L(σ*) ≤ 0, and L(σ*) = 0 is CONSISTENT
with h = 1. Hence:
- **(b) as written fails.** "No real zero in (σ*(d), 1) ⇒ L > 0 there ⇒ L(σ*) ≥ 0 by continuity" is not a contradiction. Continuity
  from the left gives L(σ*) ≤ 0, so it only forces L(σ*) = 0: a simple zero exactly at σ*.
  - **Correct (b):** no real zero in **[σ*(d), 1)**, i.e. every real zero β < σ*(d).
  - **Equivalently:** no real zero in (σ', 1) for some σ' in I_d. Zeros are isolated, so these agree.
  - **In certified practice:** use a certified interior point σ' (M - B > 0 strictly at σ'). The requirement is then "no real zero in
    (σ', 1)".
- **(a) as written fails at the endpoint too.** L ≥ 0 must hold at a point of the OPEN set I_d. At σ* itself, only L > 0
  contradicts.
- **V2's wording** "β ≤ σ*(q)" becomes "β < σ*(q)".
- **The crossings are unaffected.** OAI's 7/8 is an OPEN half-plane, and d > 653.99 gives σ*(d) > 7/8 strictly, so the 652 crossing
  stands.

## 2. (i) Lower end 1/2 and interval-ness; V2 reproduced

**The reduction (exact algebra, checked numerically at three points to 12 digits):**

  M(s, d) = ζ(2s) · [1 - (d_M(s)/d)^(s - 1/2)].

Since ζ(2s) > 0 on (1/2, 1), M > 0 exactly when d_M(s) < d.
- B only rescales the threshold, d → d · (1 - B/ζ(2s))^(1/(s - 1/2)). Near 1/2 this is 1 - O(B), with B about e^(-π√d), around
  e^(-44) at d = 200. So it is negligible, but it must be carried in a certificate.
- **Hence: if d_M is increasing on (1/2, 1), then for EVERY d > d_M(1/2+) = 199.12077 we get I_d = (1/2, σ*(d)), with
  σ*(d) = d_M^(-1)(d).** Interval-ness and the lower end both follow from one d-independent fact.

**What the lead's script computed.**
- ends() scans DOWN from σ = 1 to the first point where M - B > 0, then bisects. That locates sup I_d only.
- So "the computed I_d is (1/2, σ*(d))" is an INFERENCE for the lower end and for interval-ness. Say so in V0.

**bb's evidence (a point scan, not a certificate).**
- d_M is strictly increasing at all 2001 grid steps on [1/2 + 10⁻⁶, 0.999], with Arb comparisons at 200 bits.
- d_M(1/2 + 10⁻⁶) = 199.120770.
- **d_M is FLAT at 1/2:** d_M(1/2 + δ) ≈ 199.12077 + 1.07e3 δ². That is consistent with the functional equation. The two main terms
  swap under s ↔ 1 - s, so log d_M is even about 1/2.
- **Consequence for a certificate.** Near 1/2, cell enclosures will not resolve the monotonicity. A certificate needs an analytic
  expansion on (1/2, 1/2 + δ], plus cells on [1/2 + δ, 1 - δ'], plus the pole behaviour at 1.
- **This is exactly rcs_grh's open bb H4** ("σ → 1/2+ is optimal on a SAMPLED grid, not proved"). Proving d_M increasing closes H4
  too.

**V2: REPRODUCED.**
- bb located σ*(d) by bisection on d_M (B-free), not by the lead's top-down M - B scan.
- Every printed value of σ*, w, c_req and κ_req agrees at d = 200, 260, 300, 400, 500, 652, 1e3, 2e3, 1e4, 1e5, 1e6, 1e7 and 6.5e7.
- Examples: σ*(200) = 0.528712; σ*(652) = 0.874711; c_req(6.5e7) = 0.00428.
- The count "about 140" is right: 137 fundamental -d in [200, 652].
- Both computations use the same rcs_grh M and dM, so this is independent location, not an independent formula.

**Framing note on "only about 140 characters".**
- The memo already says per-conductor computation does not count (U3). Keep the count out of headline sentences: it invites exactly
  the finite reading U3 forbids.
- Give U3 an OPERATIONAL form for G3 and G4, like A1:
  - the argument is stated for all odd primitive real χ of conductor q in [Q0, Q1], as a function of REAL q;
  - it uses no value χ(n) except through properties every such χ has: complete multiplicativity, |χ| ≤ 1, χ(-1) = -1, the functional
    equation;
  - a mechanical audit checks that no per-χ data enters.

## 3. (iii) V4: is a first-order collision plausible? Yes, and here is why it is expected (FROM MEMORY plus a two-line derivation)

**The forced zero.**
- Under h = 1, near s = 1, Z_Q(s) ≈ 2ζ(2) + 2π/(√d (s - 1)), from the second CS main term with ζ(2s - 1) ~ 1/(2(s - 1)).
- So the forced real zero sits at 1 - β ≈ (2π/√d)/(2ζ(2)) = **6/(π√d)**. That is Lemma Z's κ → 6/π.

**The Goldfeld-Schinzel-type statement (recalled, FROM MEMORY).** 1 - β is about (6/π²) L(1, χ) (Σ' 1/a)^(-1), with the sum over
reduced forms (a, b, c) of discriminant -d.
- Under h = 1 there is one reduced form, with a = 1, and L(1, χ) = π/√d.
- That gives **6/(π√d)**, the same value.

**So the coincidence is structural.**
- The h-general formula is the Epstein / Dedekind-zeta expansion near s = 1 summed over forms, and at h = 1 it IS our reduction.
- bb's recollection is that the constant 6/π² is sharp, because forms with small a saturate it. If so, no first-order gain is
  possible.
- A contradiction could come only from second-order terms. Those need control from an input NOT already in the CS expansion.

**For the G2 source read** (Goldfeld-Schinzel 1975, Haneke 1973, Pintz 1976), answer three questions:
- **(1)** Is the result an asymptotic for β, or an explicit inequality?
- **(2)** Is it derived from the same Epstein/form expansion? If so, it is circular here.
- **(3)** If it is an independent explicit inequality 1 - β ≥ c L(1, χ), is c > 6/π², or is c ≤ 6/π² with an error of usable sign?

**Prior and priority.**
- The prior is LOW. Priority: MEDIUM, a cheap read that closes the question, not HIGH.
- It concerns large q only, where 7/8 (q > 652, kernel-checked) and the light v7 tail (q ≥ 2000) already apply. So it cannot move
  199.

## 4. V5, V3, V6

**V5 conflicts with the adopted KT-G0.**
- V5 uses h = 1 (R1-R3) inside the reduction. That makes it a CLASS-NUMBER argument, the same class as the determinant method, not a
  zero-free result. In that sense the memo is right that it is "not a U4 violation".
- **But** KT-G0 (3) Gate 1, as adopted, KILLS any input that is false at h > 1. V5's inputs are false at h > 1 by design.
- **Fix:** branch KT-G0.
  - **Zero-input candidates** (A, B, C, V3, V4, and D as a family zero-free argument) stay under (2) and (3) as written.
  - **h = 1-using candidates** (V5, and D as a class-number argument) go under KT-KC1's structural discipline:
    - A1-type: field-free REAL-q band certificates;
    - A2-type: the bridge uses R1-R3 with the deny-list (no enumeration, no CN-1/HCN finite modules);
    - A3-type: a mechanical assembly;
    - labelled in the determinant-method class.
  - Otherwise either Gate 1 kills V5, or Gate 1 is silently weakened for everyone.
- **Note on collapse risk.** Under h = 1, R1-R2 determine χ(p) for every p < (q/4)². For real q, the represented primes change
  discretely across a band, as in the determinant sieve's p⁻/p⁺. So V5's band certificates face the same q-uniformity problem as
  sieve.row_check, and should reuse that structure.

**V3 is correct** (L ≥ 0 at a point of the open I_d). Name it precisely: since L(1) > 0, L(σ0) ≥ 0 means an EVEN number of real zeros
(with multiplicity) in (σ0, 1). Under h = 1, the CS expansion forces an ODD number. So V3 is a zero-COUNT PARITY statement. Say
"zero-count parity" in the memo, so it is not confused with the sieve parity problem (CORE (Phase), PAR-1). bb knows no uniform result
of this shape that is not a corollary of a zero-free region, and that is FROM MEMORY too. The G2 question as posed is right.

**V6 is correct as an observation.** For d ≤ 199.12, M < 0 on all of (1/2, 1) (granting d_M increasing, §2), so real-axis sign
arguments cannot go lower. The closed form 4πe^(-γ) = 7.0555 is rcs_grh's H2. Bateman-Grosswald still needs citing at the source. It
is a statement about this family of arguments, not about the problem, whose truth is 163.

## 5. The proposed G-track changes

- **New G4: YES. Make its FIRST item the d_M monotonicity certificate** (§2). That one function gives interval-ness and the lower end
  for all d, and closes H4. Then add the certified σ*(q) for the 137 fundamental q in [200, 652], and c_req to 1e8. Adopt the CLOSED
  window [σ*, 1) as the convention (§1).
- **G2 adds Goldfeld-Schinzel, Haneke and Pintz:** yes, with the three questions of §3, at medium priority. Bateman-Grosswald and the
  V3 sign question: yes.
- **G1 cut to the DEGENERATE step:** agreed.
- **G3 targets the V2 windows:** yes, but under the KT branch that fits its class (§4). State which branch at the top of G3.
- **Budget.** G4 at about 0.5 agent-day is reasonable. The monotonicity proof near 1/2 is the only part that is not mechanical.

---

## Addendum 1 (2026-10-27): the G_VARIATIONS v1.1 delta check

*AI review by bb, NOT an operator read-back.* The pre-addendum copy is REVIEW_G_VARIATIONS_pre_add1_24af2728.md.

**What was checked:** G_VARIATIONS.md v1.1 32f21168 (it matches the lead's follow-up message). The diffs were against _v0_fc6a6822
and _v1_8afbca26. The v1 → v1.1 change is one line in V3 ("the OPEN interval (1/2, σ*(d))").

**Verdict: PASS.** Every point of this review is applied faithfully:
- V0: the identity, INFERRED marked, the scan as evidence, the flatness, H4, and the open (a) and closed (b) windows;
- V2: strict β < σ*, the count as orientation only, and U3 in operational form;
- V3: the open interval and zero-count parity;
- V4: expected, low prior, medium read priority, the three questions, and "cannot move 199";
- V5: the KT branch;
- V6: the qualifier;
- the G-track list.

**One gap: the changes have not reached the document that holds the KT.**
- G_PROGRAMME.md is still v1.3 (ed29eb4f). Its §4 KT-G0 has no branch, and its §3 work list has no G4 and no G2 additions.
- The user approves KT-G0 from G_PROGRAMME. If the branch lives only in G_VARIATIONS, the approved KT will not contain it, and Gate 1
  will kill V5 and D (as a class-number argument).
- **Fix:** before the user's KT-G0 decision, edit G_PROGRAMME (with a pre-edit copy):
  - write the branch into §4;
  - add G4, and the G2 items, to §3;
  - note the budget effect: G4 is about 0.5 agent-day. Is SG2's 3 agent-days still enough? That is the user's call.
