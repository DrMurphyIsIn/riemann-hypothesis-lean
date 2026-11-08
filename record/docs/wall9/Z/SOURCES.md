# Sources for WALL-9 track Z (Landau–Siegel audit), 2026-10-15

All files under wall9/Z/out/ unless noted. "READ" = read by me in this session; "ABS" = abstract/record only.

| # | source | local file | what was read | label |
|---|---|---|---|---|
| 1 | Y. Zhang, *Discrete mean estimates and the Landau-Siegel zero*, arXiv:2211.02515v1 (4 Nov 2022), 111 pp. | `zhang_2211.02515v1.pdf` (md5 7c4517be5d83412deb2c0091106942ab), `zhang_2211.02515v1.txt` (pdftotext -layout, 6472 lines, md5 d80a0a5f689a30cd33c321e28ddb192f), `page-009.png`, `page-010.png`, `page-011.png` | §1–§6 in full; §7 to (7.8); Lemma 8.1; the ends of §8, §9; §10 start and end; §11 start; §18 in full; Appendix A start; references. §§7 (rest), 8–9 (middle), 10 (middle), 12–17 and Appendix B NOT read line by line | CITED-READ (parts named) |
| 2 | arXiv abstract page https://arxiv.org/abs/2211.02515 | `abs_2211.02515.html` | versions (v1 only), dateline, submission history, comments (none), journal-ref (none), abstract | CITED-READ |
| 3 | arXiv API author listing (au:"Yitang Zhang"), http://export.arxiv.org/api/query | `arxiv_zhang_list.xml` | returned 0 entries (the API query form did not resolve the name); not used | — |
| 4 | Crossref works API, query by title + author | `crossref_query.json` | no record matching the title; top hits unrelated | CITED-ABS (negative) |
| 5 | OpenAlex W4308505240 and its citing works | `openalex_work.json`, `openalex_citing.json` | type "preprint", locations arXiv only, no DOI other than arXiv's; 2 citing works listed (Wong QJM 2024; Wang–Han 2023) | CITED-ABS |
| 6 | Semantic Scholar graph API, citations of arXiv:2211.02515 | `s2_paper.json` (429 at first), `s2_citations.json` | 11 citing records (list in memo §1.4) | CITED-ABS |
| 7 | zbMATH Open API document 900551194 | `zbmath_900551194.json` | "Preprint, arXiv:2211.02515 [math.NT] (2022)"; editorial contribution = the author's abstract ("Summary"); no reviewer, no review text | CITED-READ |
| 8 | T. Tao, comment of 14 Nov 2022 on his blog post "The Hardy–Littlewood–Chowla conjecture in the presence of a Siegel zero", https://terrytao.wordpress.com/2021/09/15/the-hardy-littlewood-chowla-conjecture-in-the-presence-of-a-siegel-zero/comment-page-1/#comment-660236 | (WebFetch, not saved) | the comment in full (quoted verbatim in memo §1.2) | CITED-READ |
| 9 | Peking University news, "Professor Zhang Yitang on solution to the Landau-Siegel Zero Conjecture", 9 Nov 2022, https://newsen.pku.edu.cn/news_events/news/focus/12899.html | (WebFetch) | status sentences (memo §1.3) | CITED-READ (institutional) |
| 10 | Y. Zhang interviewed by Weijie Zhao, "Mathematician Yitang Zhang: why did I return to China at 70?", National Science Review 12(11) nwaf370 (4 Sep 2025), doi 10.1093/nsr/nwaf370; PMC12527331 | (WebFetch of the PMC copy) | the Landau–Siegel sentences (memo §1.3) | CITED-READ |
| 11 | P. Woit, "No Landau-Siegel zeros?", 10 Nov 2022, https://www.math.columbia.edu/~woit/wordpress/?p=13137 | (WebFetch) | post body + update; the commenter link to Tao's comment and to MathOverflow 434583 | CITED-READ (named mathematician's blog) |
| 12 | T. Wright, *Prime distribution and Siegel zeroes*, arXiv:2311.12470 | `cite_2311.12470.pdf/.txt` | the two sentences on Zhang (memo §1.4) | CITED-READ (those lines) |
| 13 | R. Li, *Hybrid estimation of single exponential sums, exceptional characters and primes in short intervals*, arXiv:2401.11139 | `cite_2401.11139.pdf/.txt` | the sentence on Zhang | CITED-READ (that line) |
| 14 | P.-J. Wong, *Cyclicity and exponent of elliptic curves modulo p in arithmetic progressions*, arXiv:2307.05594v2; Quart. J. Math. (2024), doi 10.1093/qmath/haae029 | `cite_2307.05594.pdf/.txt` | the Remark on Zhang (memo §1.4) | CITED-READ (that remark; journal data CITED-ABS via OpenAlex) |
| 15 | D. Nguyen, *A note on θ2*, arXiv:2303.08093 | `cite_2303.08093.pdf/.txt` | cites [26] = Zhang 2022 for "sieving ideas"; no assessment | CITED-READ (those lines) |
| 16 | Sina Finance / 量子位, 17 Nov 2022, https://finance.sina.com.cn/chanjing/cyxw/2022-11-17/doc-imqmmthc4949164.shtml | (WebFetch) | Chinese rendering of Tao's comment; the Heath-Brown / Granville sentence (journalism, memo §1.3) | CITED-READ (secondary) |
| 17 | 澎湃新闻 The Paper, 5 Nov 2022, https://www.thepaper.cn/newsDetail_forward_20612731 | (WebFetch) | Tian Gang's sentence; an UNNAMED number theorist's assessment (not used as a named-expert statement) | CITED-READ (secondary) |
| 18 | 腾讯新闻 / 环球网, 15 Oct 2024, https://news.qq.com/rain/a/20241015A05IDO00 | (WebFetch) | Zhang's Zhihu "科学家问答" sentence (memo §1.3) | CITED-READ (secondary; the Zhihu original not accessed) |
| 19 | MathOverflow 434583, "Philosophy behind Zhang's 2022 preprint on the Landau-Siegel zero" (linked from #11) | not accessible to the fetch tool (site blocks the crawler) | NOT READ; listed for the record only | — |
| 20 | Nature news d41586-022-03689-2 (Nov 2022) | fetch redirected to a login page | NOT READ | — |
| 21 | Team files (read-only): wall9/PLAN.md; wall7/R/rigidity.md §4.3, §7; wall7/W/coincidence.md §2; wall7/gates/gate0.md; wall8/gates/gate0.md; external/cathedral/AUDIT.md; wall6/Q2/literature.md §6 (Shaughnessy); wall8/S/siegel_first.md §0–§4; tagteam/SYNTHESIS_2026-10-15.md §2–3; [auditor's tree]/review_wall9/CHECKLIST.md | — | as listed | READ |
| 22 | `c1c2_check.py`, `c1c2_check.txt` | — | COMPUTED check of (8.24), (9.8), (18.2)'s arithmetic, Prop 2.4's 5.1, (2.33)'s 2801 | COMPUTED |

Not consulted: MathSciNet (no access), the Peking Mathematical Journal (no record of a submission found by any of
#4–#7), prediction-market and forum pages (excluded by the brief), the "chaotic dynamics" papers citing the preprint
(they assume the theorem; not assessments).
