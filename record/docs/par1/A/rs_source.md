# PAR-1 track A, addendum to note rev 3: the Chebyshev bound behind the A1 witness, read at (secondary) source (lead, 2026-10-20)

conjecture1_proved = False. AI work, for bb's review. This addendum discharges the owed Rosser–Schoenfeld item of note.md rev 3
(9151139d) §3 and §4, and states what remains owed. It does not edit the note under review.

**Source.** S. Broadbent, H. Kadiri, A. Lumley, N. Ng, K. Wilk, "Sharper bounds for the Chebyshev function θ(x)", arXiv:2002.11068,
downloaded 2026-10-20 to par1/A/refs/2002.11068.pdf (md5 2c694ce6); text via pdftotext at refs/2002.11068.txt. Line numbers below are
in that text file. The primary source, Rosser–Schoenfeld 1962 (Illinois J. Math. 6, 64–94; DOI 10.1215/ijm/1255631807), could not be
fetched: Project Euclid returned a bot-check page (refs/rs62.html). So the label is **CITED-READ (secondary)**: read in a published
paper that quotes the theorem, not in the original.

**What the source says.**
- :718: "(3.20) ψ(x) < c₀x for all x > 0."
- :743–745: "Rosser and Schoenfeld [42, Theorem 12] proved (3.20) with (3.23) c₀ = 1.03883. Note that this value cannot be improved
  since the bound (3.20) is achieved for x = 113." [42] is Rosser–Schoenfeld 1962 (:1023–1024).
- :92: "|ψ(x) − x|, |θ(x) − x| < 0.0242269 x/log x, for all x ≥ 10⁸ [43, Theorem 7]", with [43] = Rosser–Schoenfeld 1975, Math. Comp. 29.
- :727–750: with (3.19), −c ≤ (x − ψ(x))/√x ≤ C on [u, v], the source quotes Büthe ([4, Equation (6.2), Table 1]): u = 100,
  v = 32·10¹², c = 0.88, C = 0.86.

**The A1 witness's upper-bound membership (full-comb reading), all x ≥ 2.** The comb is Λ with c(2) raised by δ = 0.0015·log 2 =
0.0010397. It satisfies ψ_c(x) < 1.03883x for every x > 0 iff the slack s(x) = 1.03883x − ψ(x) exceeds δ for every x ≥ 2 (for x < 2
both sides are unchanged). Between integers ψ is constant and the bound grows, so it suffices to check integers and the left limits at
prime powers. The check:
- 2 ≤ x ≤ 10⁷: the minimum slack is at x = 113, s(113) = 0.0010647 > δ, with margin 2.5e-5. COMPUTED by the lead (to 10⁶) and by bb
  (to 10⁷, with mpmath at x = 113).
- 514 ≤ x ≤ 32·10¹²: ψ(x) ≤ x + 0.88√x (Büthe, as quoted at :750), so s(x) ≥ 0.03883x − 0.88√x > δ once √x > 22.67, i.e. x ≥ 514.
  CITED-READ (secondary).
- x ≥ 10⁸: ψ(x) ≤ x + 0.0242269x/log x (Rosser–Schoenfeld 1975, Theorem 7, as quoted at :92), so s(x) ≥ x(0.03883 − 0.0242269/log x)
  > δ. CITED-READ (secondary).

The three ranges overlap and cover all x ≥ 2. So **under the full-comb reading the A1 comb satisfies Rosser–Schoenfeld's Theorem 12
bound, given the three quoted results** (PROVED from them).

**Still owed.**
- The primary source of Rosser–Schoenfeld 1962 Theorem 12 (the user, or anyone with Project Euclid access, can supply the PDF). The
  secondary reading agrees with the lead's and bb's memory and with the computed attainment at x = 113.
- The Brun–Titchmarsh members of 𝒮_eff. Their effect depends on the form 𝒮_eff adopts. In the count form (Montgomery–Vaughan,
  π(x; q, a) ≤ 2x/(φ(q) log(x/q)) for x > q; FROM MEMORY), a change of the weight at n = 2 is invisible, because only the support
  enters. In a log-weighted form, the raise at n = 2 adds δ to sums over the class 2 mod q. The lead proposes to fix 𝒮_eff's members as
  the count form plus Rosser–Schoenfeld's Theorem 12, which would make the A1 membership complete given the citations. That is a
  definitional choice for bb and the gate, not a result.
- None of this is needed for the A2 witness (s = 0.997), which lowers a value and so lies in 𝒮_eff with no citation.
