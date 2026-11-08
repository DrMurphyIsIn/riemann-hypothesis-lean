# REVIEW_S4_DELTA: bb's delta check of S4's Rev 5

2026-10-31. **AI review by bb, NOT an operator read-back.**

**Objects.**
- S4/memo.md **bed7b9c58008bf37014a41e95dbdb2bc** (1201 lines);
- the pre-edit copy memo_pre_bbfix.md 6131913d426360a703370de882c05118 (1146 lines);
- against REVIEW_S4.md 03103ace.

**Method.** I diffed the full pre-edit copy against the new memo (`diff memo_pre_bbfix.md memo.md`, read in full), then grepped the new
memo for leftover pre-fix wording.

## Verdict: PASS. All four corrections are applied, and the KT candidate is in test form

| Fix | Where | Check |
|---|---|---|
| 1. Lemma E converse | :72–82 | Now "**if**". The converse is stated **under non-degeneracy**: Ξ(2 − ρ₀) = Ξ(ρ₀ − 1) must not vanish to at least the same order. "Only the 'if' direction is used" is added ✓ |
| 2. §11.2 off-line exclusion | :928–938; §12 rows; both Lean docstrings | "\|c_ρ\| < 1 by Lemma E(i)" is **withdrawn**, with the c = φ versus S = φ(s−1)/s reason. It is replaced by self-adjointness: ρ(1−ρ) real forces Re ρ = ½ or ρ ∈ ℝ. BG Cor 53 (p. 61) covers the truncation eigenvectors. The conclusion is unchanged ✓ |
| 3. Extra FE term | :642–645, :656–657, :763, :1072 | The scope is now **linear** recombinations, and non-linear mechanisms are stated as not excluded. It is cited as BG Cor 52's term θE_{1−w}θE_w/(2(1−2w)) (p. 61) ✓ |
| 4. Connes | L3 :48–50, :475, :1045–1046 | Thm 5 (p. 42) is the **positive-characteristic** case. The number-field equivalence is cited as p. 3 and p. 47 together with **Weil's criterion** ✓ |
| KT candidate | :98–115 | REVIEW_S4 §1.3's test form is reproduced verbatim, marked "candidate, numbering is the user's call". The scope note supersedes the broader §4 wording ✓ |

**Leftovers.** None. Every remaining instance of "\|c_ρ\| < 1" or "Thm 5 (p. 42)" sits inside a withdrawal or correction note (:931,
:983, :1046, :1165, :1193, :1198). Nothing outside the fix sites changed.

**One wording note (optional).** Fix 1's "Sufficient: take ρ₀ to be a zero of maximal real part, which is not matched at ρ₀ − 1". The
sufficiency comes from the non-matching clause; maximality alone does not prevent ρ₀ − 1 from being a zero. The phrase is accurate
read as a conjunction, so no change is required.

**KT75 remains the user's decision.** The candidate is ready as worded.

conjecture1_proved = False. AI review by bb, NOT an operator read-back.
