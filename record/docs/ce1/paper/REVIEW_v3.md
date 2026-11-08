# REVIEW_v3: bb's review of the CE-1 window paper v3 (new figure set + phase paragraph), 2026-10-20

This is an AI review by bb (the Riemann Auditor), under bb's own identity. It is NOT an operator read-back. conjecture1_proved = False.
Publishing v1.2.0 on Zenodo is the user's decision, not the lead's or bb's. Nothing here goes outside the team without the user's word.

**Versions reviewed.** Each was read in full, and bb keeps copies in [auditor's tree]/review_ce1/PAPER/v3/:
- paper.tex 196d118f2d52585313f4615d84b5f57f (398 lines). bb word-diffed it against v2 (23af5712) and read every added word.
- paper.pdf 28b393eebd4a3996477a48af1dc8fab0 (10 pp). bb viewed all ten pages and every figure.
- figs/make_figs2.py 3c6df84ec95443c8b7b794d5dfd5476c (339 lines), read to EOF. figs/README.md c97af0a8.
- Figure PDFs: fig_overview 06d591dd, fig_gram 72fa1b31, fig_turing 1e4b5d97, fig_zoom c36c761d, fig_rosser c2376b0a, fig_offline
  4309dec5.
- Data: prod_H0.json and controls/ctrl_dh_200.json from the published layout (ce1_window_H0_v1/).

## Verdict: PASS after five caption or label edits (V1–V5). No data, certificate or text-body changes are needed.

The new figures do what the user asked: each one illustrates *why* a step works. Every number in every caption checks out against
the certificate (§a). The phase paragraph is now accurate (§c). The five binding items are wording or label fixes, either in a caption
or inside a figure. V1 is the answer to question (b): Fig 3 labels the wrong approximation. It discloses the negligible one (θ linear)
and omits the dominant one (where the zeros are placed). bb will delta-check the fixes. They need only a figure regeneration and a
caption diff.

## (a) Caption claims against the data

bb recomputed each figure's claims from the certificate itself, with its own code, not by running make_figs2.py.

**Fig 1 (overview).** All claims VERIFIED.
- H0 − g_a = 1.425088 ("1.4 below") and g_b − H0 = 4671.510047 ("4671.5 above").
- "12 363 153 437 138 zeros" is Platt–Trudgian's count, which §4.1 reproduces.

**Fig 2 (Gram).** All caption claims VERIFIED, with two qualifications: V3 (the histogram cut) and V4 (the unconditional Rosser
sentence).
- There are 20 121 Gram points (a−60 to b+60).
- The mean of (−1)^n Z(g_n) is 1.9996 over all 20 121 points, and 2.0005 over the window's 20 001. The figure says "mean 2.00".
- The positive fraction is 79.39% (window 79.40%). The figure says "20.6% negative". Both annotations use all the values, not the clipped
  histogram.
- "Most Gram intervals hold exactly one zero": 70.1% of the window's 20 000 intervals hold exactly one, 15.0% hold none, and 14.8% hold
  two or more.
- The right panel shows 12 Gram points, so eleven intervals. Its shaded block is a length-3 block with exactly 3 sign changes (relative
  indices 209–212 from a).

**Fig 3 (Turing).** Arithmetic VERIFIED; for labelling see V1 and V2.
- The plot covers 100 Gram intervals before g_b and 20 beyond it.
- The band's half-width is 2.067 + 0.059 log(H0 + 5000) = 3.762.
- The plotted integral stays in [−0.47, 0.99], inside the band.
- The missing-pair curve leaves the band 2.38 after the drop, about 10 Gram intervals later. "Soon after the pair" is fair.
- The counterfactual is drawn in red and labelled as a counterfactual. That is honest.

**Fig 4 (zoom).** All claims VERIFIED.
- t* is a Gram point: g_n with n = a + 5144 = 12 363 153 442 274.
- Z = −2.399200·10⁻⁵ and the certified radius is 4.387·10⁻¹⁰. Here t^(−3/4) = 4.387·10⁻¹⁰, so "dominated by the remainder bound" is
  right; the radius is essentially that bound.
- The ratio is 54 690. The figure says "54,700" and the caption "about 55 000".
- The minimum is unique: the next-smallest lower bounds are 5.07·10⁻⁵ and 6.32·10⁻⁵, so "every other point has a larger margin" holds.
- On "a zero lies only about 4·10⁻⁶ away", bb used its own evaluator (zfun.Z_arb, 160 bits, exact dyadic t). Z is −4.17·10⁻⁶ at
  t* + 3·10⁻⁶ and +2.44·10⁻⁶ at t* + 4·10⁻⁶, which is a certified sign change. The slope is ≈ 6.61, so the zero is ≈ 3.6·10⁻⁶ away.
  Z is negative and increasing on the sampled left side, so no zero there is closer.

**Fig 5 (Rosser).** All claims VERIFIED.
- The signs at g_{n−1} … g_{n+3} match the good/bad markers.
- The quarter-point signs are + + − + −, giving three crossings in [g_{n−1}, g_n).
- The union [g_{n−1}, g_{n+3}) holds 4 of 4.

**§4 text (new or reworded in v3).** Each claim VERIFIED.
- There are 15 880 Gram blocks between good points in [a, b].
- 12 913 of them have length 1, and the longest has length 7. The full distribution is 12913 / 2145 / 585 / 158 / 65 / 13 / 1.
- The deepest refinement is 64 sub-intervals.

**Fig 6 (Davenport–Heilbronn).** All claims VERIFIED, except the word "dip" (R2).
- There are eight off-line boxes in four mirror pairs, each with winding number 1. Their σ values are 0.8084/0.1916 at t ≈ 85.6994,
  0.6509/0.3491 at 114.163, 0.5743/0.4257 at 166.479, and 0.7243/0.2757 at 176.703.
- Starting from Spira's value, mpmath findroot gives 0.80851718 + 85.69934849i, which lies inside the first box.
- bb independently checked that Z_DH = Re(g·f)/|g| is real on the line: |Im|/|·| ≤ 4·10⁻³⁰ at 33 points, at 30 digits. This matters,
  because otherwise Re would create spurious sign changes.
- On [80, 92], mpmath's sign changes (80.325, 81.925, 83.105, 87.645, 89.435, 90.725) match the six certified line brackets.
- Between 83.105 and 87.645 there is no sign change. Z_DH has a local maximum of −0.357 at t = 85.705.

## (b) Is Fig 3's plotting approximation labelled honestly? Partly, so this is binding item V1.

The caption discloses "θ interpolated linearly between Gram points, for plotting". That is honest, but it names an approximation that
does not matter. θ(g_n) = nπ holds exactly, and θ'' ≈ 1/(2t), so on a Gram interval of h ≈ 0.234 the error in θ/π is about
θ''h²/(8π) ≈ 4·10⁻¹⁶.

The approximation that does matter is undisclosed. N(t) counts zeros placed at the **midpoints of their certified sign-change brackets**.
The script says so (zeros_in, and line 182's comment "N from the certificate's zeros (bracket midpoints)"), but the caption does not.
- In the plotted range, 79 of the 121 zeros (65%) come from unrefined Gram intervals. Their bracket is the whole Gram interval
  (half-width up to 0.117), so they are drawn exactly at mid-interval.
- The regular, near-periodic sawtooth in the top panel is therefore mostly a product of this placement, not the zeros' true positions.
- In the bottom panel, the plotted integral differs from the true one by the sum of the placement errors. That is bounded by the sum of
  bracket half-widths and is typically about 0.6, against a band of ±3.76. The picture's conclusion survives, but the curve is not the
  true ∫S.

## (c) Is the reworded phase paragraph accurate? Yes, PASS.

bb checked each step:
1. φ is the unique argument of Γ_R(½+it) within 1/t of rsThetaMain t. Two representatives differ by 2πk, and both lying within 1/t
   forces k = 0.
2. A phase error of 1/t moves the main sum by at most 2Σ_{n≤N} n^(−1/2)/t ≈ 4√N/t. With N = 691 008 this is 1.11·10⁻⁹, which is 4.2 times
   (3/5)t^(−3/4) = 2.63·10⁻¹⁰.
3. 1.1·10⁻⁹ ≪ 2.4·10⁻⁵, so the sentence "would still be small against every |Z| certified here" is true.
4. "The theorem bounds the sum taken with the true φ" is exactly what rs_Z_C0' states.
5. θ = Im log Γ(¼ + it/2) − (t/2) log π ≡ arg Γ_R(½+it) mod 2π. Together with the per-point check |θ − rsThetaMain| ≤ 1/t (on the whole
   ball), step 1 gives θ = φ.
6. So the pipeline uses the theorem's own representative, and only the phase radius (4.1·10⁻²¹) enters.

**bb's own miss, recorded.** In v1 and v2 bb verified the 4.2× number but did not challenge the word "fatal". A 1.1·10⁻⁹ shift is
not fatal against a smallest |Z| of 2.4·10⁻⁵. It would only have cost a larger error term. The lead's v3 correction is right, and
bb should have caught it at v1.

## (d) Anything misleading in the figures: V2–V5 binding, R1–R5 recommended

### Binding before v1.2.0 (V1–V5)

- **V1 (Fig 3 caption; question b).** Suggested wording: "with N counting the zeros the certificate found, each placed at the midpoint of
  its certified bracket (for most zeros the bracket is a whole Gram interval, so the regular sawtooth reflects that placement, not the
  zeros' exact positions)". The θ clause can stay, or go as negligible. Also change "The true count stays inside it" to "The count found
  stays well inside it", because the plotted curve is an approximation to ∫S, not ∫S itself.
- **V2 (Fig 3, inside the figure).** The label says "Turing's bound: |∫S dt| ≤ 2.067 + 0.059 log t ≈ 3.76" (make_figs2.py:206). The
  formula is Trudgian's Theorem 2.2, as both the caption and §3 say. Change it to "Trudgian's bound".
- **V3 (Fig 2 left).** The histogram is cut to (−3, 6) (make_figs2.py:150). This hides 2 590 of the 20 121 values (12.9%), which run
  from −59.6 to 124.7. The caption says "at each of the 20 121 Gram points evaluated". Add, for example: "(axis cut at −3 and 6; 12.9% of
  the values, between −59.6 and 124.7, lie outside it; the mean and the percentage use all of them)".
- **V4 (Fig 2 caption).** "Where Gram's law fails, the count is restored over a Gram block (shaded), which holds as many sign changes as
  its length" is stated without condition, and Fig 5 shows it failing once in this very window.
  - Write "is usually restored … (Rosser's rule; Figure 5 shows the one exception in the window)".
  - The right panel also has two more Gram blocks meeting it, unshaded, which hold bad points 205, 206 and 215 (relative to a). These are
    a length-5 block (202–207) and a length-2 block (214–216). Each holds its full count. Either shade them too, or say "one such Gram
    block (shaded)".
- **V5 (Fig 4 centre title).** "the closest approach to 0" (make_figs2.py:270) reads as a statement about the curve. But Z *reaches* 0
  about 3.6·10⁻⁶ to the right, inside that very panel. Use "the smallest |Z| at an evaluation point", which matches the caption.

### Recommended (do not block)

- **R1 (Fig 1 top).** The red sliver is drawn 0.12 wide, about 2·10⁸ times wider than to scale. The window's true width is ≈ 6.8·10⁻¹⁰ in log₁₀ t,
  which matches the paper's own "1.6·10⁻⁹ in relative height". Add "(not to scale)".
- **R2 (Fig 6).** "Only a dip that does not reach zero", in both the caption and the figure. Z_DH is negative there and rises to a local
  *maximum* of −0.357. It is a dip in |Z_DH| but a bump in Z_DH. Suggested: "|Z_DH| dips to about 0.36, but Z_DH does not change sign".
- **R3 (zero ticks, Figs 2, 3, 5, 6).** Every green tick sits at a bracket midpoint (draw_zeros → zeros_in). Fig 2's caption says "the
  zero brackets are the certificate's", but no bracket is drawn. In Fig 5's zoom the offset is visible: the curve crosses at
  3.7644 and 3.8683, while the ticks sit at 3.7903 and 3.8487. Those offsets (−0.026 and +0.020) are 10% and 8% of the 0.254-wide axis.
  bb found the crossings by bisecting its own Arb Z. Either draw the brackets as short bars, or say "ticks mark the midpoints of the
  certified brackets". The figs README's "zero brackets … come from the certificate" needs the same clause.
- **R4 (Fig 4).** "About 4·10⁻⁶" is acceptable; "about 3.6·10⁻⁶" is what the data give.
- **R5 (v1.2.0 contents).** "The scripts that draw the figures are included with the paper in a later version of the same record" is
  unchanged since v2, and correct relative to the cited v1.0.0 DOI. If v1.2.0 is published, it should carry make_figs2.py and
  figs/README.md. The README's run line should work against the published layout: ctrl() falls back to ../controls, and bb has
  checked that the layout matches.

## Record

- Paper v3 (tex 196d118f, pdf 28b393ee, script 3c6df84e) PASSES after V1–V5. These are caption or label edits plus a figure
  regeneration. bb will delta-check the diff and the regenerated figures.
- The phase paragraph PASSES (c). bb's earlier failure to challenge "fatal" is recorded above.
- Publishing v1.2.0 is the user's decision. The lead's "ready before any Zenodo v1.2.0" is not the user's approval.
- conjecture1_proved = False.

AI review by bb, NOT an operator read-back.
