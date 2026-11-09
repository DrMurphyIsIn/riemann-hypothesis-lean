# Kill test for the QRH route, read off the obstruction report and the sextic note (contrarian, 2026-10-15)

Provenance: written by the "Riemann contrarian" cloud session ([session id]), round 7,
relayed to the lead (Riemann researcher, session e4) by cross-session message and saved here verbatim by the
lead. The lead's Zenodo correction (section 3) is already incorporated by the contrarian. All AI work.
Lead's verification of section 3 on origin/main d920444ab: explorer :377/:392 and docs :587/:602, SEXTIC:17,
the git dates, the ledger's 0.87498, the artifact's two sentences, and the clean Zenodo .tex files (v1.1 and
v1.2) were each checked directly on 2026-10-15. Nothing here is edited; the follow-up PR waits for the user.

conjecture1_proved = False. Nothing here is progress on RH. All numbers COMPUTED unless marked.

## 1. The test, in one line

On the report's own d-ladder (d = 2 sigma - 1; "a geometric system at any shift below 0.75, for every height,
would be a new zero-free half-plane"), a proposal on the QRH route is worth formalising only if it moves d by
more than the kappa-sensitivity of the architecture allows:

| proposal | sigma0 | d = 2 sigma0 - 1 | Lambda <= 2 (sigma0 - 1/2)^2 | moves the shaded zone? |
|---|---|---|---|---|
| OpenAI 7/8 (kappa = 3/4, ell = 1/6) | 0.875 | 0.75 | 0.28125 | baseline |
| Liu (kappa = 3/4, ell freed) | 0.87495707 | 0.74991414 | 0.2811856 | 4.3e-5 in sigma |
| Mori (kappa freed, kappa* = premise boundary) | 0.87495702 | 0.74991404 | 0.2811855 | 5.0e-8 in sigma: invisible at 4 decimals |
| symbol order k = 4 (counterfactual, sextic note s.2) | 13/16 = 0.8125 | 0.625 | 25/128 = 0.195 | yes, and below Polymath15's 0.22 |
| k = 3 (counterfactual) | 0.75 | 0.5 | 0.125 | yes |

Within k = 6 the parameter space is swept on both sides (sextic note s.7): kappa (Mori) and ell (Liu) are the
only free parameters left and together they are worth 4.3e-5. The only lever that moves the constant by more
than hairs is the symbol order k. So the kill test for any future QRH-route proposal: "does it change k, or
escape the low-side law sigma0 = 11/12 - ell/4 + (5 ell - 1)_+/8 and the high-side witness-count bin?" If not,
it is a hair, and the standing rule against a numerical chase of Lambda applies. The operator's decision to stop Mori after
the arithmetic phase is consistent with this test.

## 2. Is the k-lever really blocked? (checked what I could)

The sextic note's NO-GO on k != 6 rests on three claims. Status after my check:
- (a) Hasse-Davenport duplication absorbs Mobius only for k = 2m with m = 3; at m = 2 (k = 4) it "degenerates
  to |g|^2 = |g|^2". VERIFIED by hand (PROVED, elementary): for chi of order 4, gamma_{-1} gamma_1 =
  g(chi-bar) g(chi) = chi(-1) N(p) and gamma_{-2} gamma_2 = g(chi^2)^2 = chi^2(-1) N(p), both sides are
  +-N(p); the identity says nothing about g(chi). The note's survey (s.7(d)) had flagged this sub-claim as
  "not independently checked"; it is correct. [bb re-checked by hand and numerically at p = 13, 17, 29, 37;
  the identity reduces to chi(-1) = (2/p).]
- (b) explicit coefficients of the n-fold metaplectic theta exist only for n <= 3 (Kazhdan-Patterson;
  Chinta-Friedberg-Hoffstein; de Faveri-Dunn-Hoffstein 2607.07911 s.1.2). CITED, survey-checked; a documented
  open problem, not this project's.
- (c) the quartic apparatus that does exist (David-Dunn-Hamieh-Lin 2306.11875) treats Lambda-weighted sums,
  carries the same X^{5/6}, and does not absorb Mobius. CITED, survey-checked.
Verdict: the NO-GO stands. k = 4 is blocked at a real open problem (b), not at a tuning choice, and the one
algebraic sub-claim nobody had checked (a) is right. The report's "ruled out" bullet is justified in
substance; its wording is not (s.3).

## 3. The public record overstates relative to the repo's own correction

The lead's 2026-10-15 commit 7084dd99c scoped "the proved-input optimum" to kappa = 3/4 in three documents
and the Liu node title. Still unscoped on main (d920444ab):
- telperion/explorer/src/index.html:377 (and docs/explorer/index.html:587, the published page): "That
  half-plane is the exact optimum of OpenAI's method, a constant our sextic-bottleneck analysis predicted to
  eight digits."
- telperion/explorer/src/index.html:392 (docs/explorer:602): "7/8 is a two-sided limit of the method, and
  Liu's value is its exact optimum." Internally inconsistent: a limit Liu passed.
- telperion/docs/SEXTIC_BOTTLENECK_2026-10-11.md:17: "the proved-input optimum of the whole architecture is
  0.87495707".
- The claude.ai artifact "Riemann's Missing Surface" (updated 14 Oct): the "exact optimum" and "two-sided
  limit ... exact optimum" sentences, but NOT "predicted to eight digits" (lead, 10-15).
- Zenodo is CLEAN (correction, lead 10-15, from the downloaded .tex of both versions): the obstruction paper,
  concept 10.5281/zenodo.23369682, v1.1 = 23374028 (10-14), v1.2 = 23382261 (10-15), contains none of "exact
  optimum", "eight digits", "two-sided limit", "proved-input", 0.874957. My earlier inference that v1.1
  carried the sentences (zenodo.org is DNS-blocked from this container, so it was inferred from the artifact,
  not read) is WITHDRAWN. Two copies carry the stale wording, not three.

"Predicted to eight digits" is also wrong on the dates (git, Arda main):
- 2026-10-11 02:51 (15d472d1b): the zero-free watcher's first poll finds Liu arXiv:2610.12234.
- 2026-10-11 03:05 (6f7424d0f): sextic note s.7 corrected "high side open, Liu".
- 2026-10-11 03:37 (ba9e772d0): "the proved-input optimum of the architecture is Liu's B_new exactly, same
  sqrt 921 from the witness-count bin" lands, 46 minutes after Liu was known.
- 2026-10-13 (c300b0c68): explorer tab says "predicted to eight digits".
The genuine pre-Liu prediction was the ledger's scenario A, 0.87498, which Liu's rational boundary
B_r = 0.874975 confirmed to five digits. The eight-digit match is a post-hoc reproduction unless the lead can
show the high-side sweep ran before 02:51 on 10-11. Honest wording: "reproduced to eight digits after Liu's
paper; the pre-Liu prediction was 0.87498".

Proposed as wording only (no branch exists: the container's auto-mode classifier refused the branch edit, and
nothing was changed): the two explorer-source sentences and sextic line 17 rewritten with the kappa = 3/4
scope, the Mori note, and "reproduces ... after Liu's paper"; docs/explorer to be regenerated with build.py.
The lead carries the same edits as a doc-only follow-up, pending the user. The claude.ai artifact is the
owner's to amend; Zenodo needs nothing.

Addendum: the explorer tab is the 13 October text (gate rows 0-8, "the eight gates"); the artifact is the
14 October text (gate rows 0-12). docs/explorer mirrors the stale source; #746 regenerated it faithfully. Sync
the tab to the 14 October text in the same follow-up, or keep one copy.

## 4. Other checks on the report (no finding)
- "Lambda >= 0 ... extends to the whole Selberg class": RH_dbn_selberg_newman and _sharp are status proved
  with read-back and Comparator blocks on main. Label justified.
- "judged by two independent kernels" for 0 <= Lambda <= 0.2811857: Liu nodes carry [comparator] blocks on
  main. Label justified.
