# WALL-9 track Z: the Landau–Siegel claim. Status, static audit, Siegel-first map and KT-Z1 for Yitang Zhang, "Discrete mean estimates and the Landau-Siegel zero", arXiv:2211.02515

Agent wall9-Z (relaunch), 2026-10-15; revision 3 merged by an AI merge agent on the lead's instruction, same day;
revisions 4 (2026-10-15) and 5 (2026-10-16) by the same agent. conjecture1_proved = False. All the work is AI work. This
memo audits someone else's claim; it neither endorses nor refutes it (bb Z5), and it is not progress on RH. Nothing here
is posted or sent outside the team. Labels: PROVED / COMPUTED / CITED-READ / CITED-ABS / FROM MEMORY / HEURISTIC /
CONJECTURED on claims; VERIFIED / PLAUSIBLE / NOT VERIFIED on the paper's steps; ARB for a statement of the separate
certificate artefact (§2.8), which in this memo always carries "recorded by the auditor (REVIEW_ZARB §6, md5
288a0eb3)".
Files: this memo; `out/chain.md` (the logical-chain table, rows #0–#55 with line references; revision 3 merges the
second pass's rows #23–#55); `SOURCES.md` (first pass; not updated in revision 3); `out/zhang_2211.02515v1.{pdf,txt}`
(PDF md5 7c4517be5d83412deb2c0091106942ab; text md5 d80a0a5f689a30cd33c321e28ddb192f, 6472 lines; line numbers below
refer to it); `out/c1c2_check.{py,txt}`; the second pass `pass2/Z2a.md`, `pass2/Z2b.md`, `pass2/out/`; the certificate
artefact `pass2/arb/zarb.md` (revision 4); the auditor's review `[auditor's tree]/review_wall9/REVIEW_Z2.md` and replication
`[auditor's tree]/review_wall9/zhang_bb/`. Brief: wall9/PLAN.md Z bullet; bb's Z1–Z5 and Z2-1..Z2-6.

Lineage:
- First version, md5 145d070cfb8b8619264ccbde927725d2 (bb PASS, REVIEW_Z.md).
- Revision 1: bb's nits Z-N1..N5, §7; pre-edit copy `out/landau_siegel_audit_pre_bbnits.md`, md5 145d070c….
- Revision 2: Z-N6, bb REVIEW_GATE.md, location found by bb: Tao's "(14) on page 109" located at l.6381–6382;
  pre-edit copy `out/landau_siegel_audit_pre_zn6.md`, md5 818370ee453de47294525465fcebf947. Revision 2's own md5:
  b3577c133703e58cd2b2057e764d97e5.
- **Revision 3 (§8):** the second audit pass merged, with the auditor's rulings. Pre-edit copy
  `out/landau_siegel_audit_pre_pass2.md`, md5 b3577c133703e58cd2b2057e764d97e5 (= revision 2). Sources merged:
  - `pass2/Z2a.md` revision 3, frozen version of record, md5 148442f84e97b864770128d2c2c3daca (509 lines);
  - `pass2/Z2b.md` revision 3, frozen version of record, md5 eed86a6ed311f3846cc3d16f00359e21 (332 lines);
  - `[auditor's tree]/review_wall9/REVIEW_Z2.md`, md5 9e01783b4b9b43c0e25c181cecfc9f37 (outcome label, rulings, items
    A1–A4 and B1–B2);
  - cited, not merged: zarb.md revision 2, frozen, md5 f00387adf4d5ea0d8ab2b2f96234983e, then at `pass2/arb/zarb.md`
    and now preserved as `pass2/arb/zarb_pre_rev3.md` (then labelled ARB; pending the auditor's review; revision 6
    repoints §2.8 to the recorded revision 4).
  `out/chain.md` was revised with it; its pre-edit copy is `out/chain_pre_pass2.md`, md5
  8872f503443e40051d424a7c26713e47. Per REVIEW_Z2 §5, the auditor reads revision 3 before recording it.
- **Revision 4 (log at the end of §8):** REVIEW_Z2 §6 applied: M1–M5, §6.3 nits, (d), (f). Source
  `[auditor's tree]/review_wall9/REVIEW_Z2.md`, md5 7ed761e0d11d57b6c3343477ba595ead. Pre-edit copies
  `out/landau_siegel_audit_pre_rev4.md`, md5 644713e48a3a55b61fcdfd8038192b16 (= revision 3), and
  `out/chain_pre_rev4.md`, md5 bd8263e2c29cf0873d0a119ddb674f04 (chain.md before revision 4). zarb.md is still cited
  at revision 2.
- **Revision 5 (log at the end of §8):** REVIEW_Z2 §7 applied: B1, B2 and the §7.2 nits. Source
  `[auditor's tree]/review_wall9/REVIEW_Z2.md`, md5 45743daf5a2ced5df3bbb979e8e6586e. Pre-edit copies
  `out/landau_siegel_audit_pre_rev5.md`, md5 6cd382bad78e5f4d0425286630f37586 (= revision 4), and
  `out/chain_pre_rev5.md`, md5 c955fd3e39b67d4b8ad8a49b13e5537a (chain.md before revision 5). §2.8 is unchanged.
- **Revision 6 (this file; log at the end of §8):** §2.8 and every zarb citation repointed to zarb.md revision 4 (md5
  633f2a42079f36435101026e7fb11027), RECORDED by the auditor in `[auditor's tree]/review_wall9/REVIEW_ZARB.md` §6 (md5
  288a0eb3c6fe7c365246562a55b57937). Pre-edit copies `out/landau_siegel_audit_pre_rev6.md`, md5
  243477fd170e7ba109dd0d63510aac66 (= revision 5), and `out/chain_pre_rev6.md`, md5 aacfbdada9f41c1c4a86f393e9ad1fc7
  (chain.md before revision 6).

## 0. Summary

1. **Record (CITED-READ, arXiv abstract page + API, bb-confirmed).** arXiv:2211.02515 has ONE version, v1, posted
   Fri 4 Nov 2022 15:17:36 UTC (46 KB, 111 pages), empty comments field, no journal reference, no DOI other than
   arXiv's. Abstract, verbatim: "Let χ be a real primitive character to the modulus D. It is proved that
   L(1,χ) ≫ (log D)^{−2022} where the implied constant is absolute and effectively computable." Theorem 1 (l.86–90):
   "If χ is a real primitive character to the modulus D, then L(1, χ) > c1 (log D)^{−2022} where c1 > 0 is an absolute,
   effectively computable constant." Theorem 2 (l.92–97): "L(σ, χ) ≠ 0 for σ > 1 − c2 (log D)^{−2024}". The brief's
   "2024" is Theorem 2's zero-free exponent; the L(1,χ) exponent is 2022 (= 2024 − 2, via L′ ≪ log² D).
2. **Status (§1): no refereed acceptance and no published refutation found.** Crossref, OpenAlex, zbMATH Open and
   Semantic Scholar list the paper only as an arXiv preprint (zbMATH: "Preprint, arXiv:2211.02515 [math.NT] (2022)",
   no review). The one primary assessment by a named expert is Terence Tao's blog comment of 14 Nov 2022 (quoted in
   full in §1.2): "At this point the essential correctness of the manuscript is unconfirmed. There are a number of
   misprints and technical issues in the paper (mostly centering around Sections 11 and 12) …". Zhang's own last
   public words (National Science Review, Sept 2025, CITED-READ): "I currently have an important paper in progress on
   Landau–Siegel zeros, which is nearly complete." Papers by named mathematicians that cite it treat it as an
   announcement (Wong, QJM 2024: "as [29] is still unpublished, Theorem 7 shall be treated with caution as a
   conditional result"). Nothing in any primary source records a withdrawal, a revision, or an acceptance.
3. **Static audit, revision 3 (§2, `out/chain.md` #0–#55). Outcome, the auditor's ruling (REVIEW_Z2.md §2),
   verbatim: "GAP LOCATED at l.2744–2758 against l.2781 (c12). The written argument does not establish (8.24), and
   therefore does not establish (2.32). Which of the two lines is in error is not settled. This is not a refutation of
   Theorem 1."** It replaces revision 2's "gap NOT LOCATED within scope". Details in §2.5; verdict in §2.4.
   - **The contradiction (COMPUTED by Z2a and Z2b; replicated by the auditor, §2.7).** The integrals (8.21)–(8.22) at
     l.2744–2758 give c12 = −0.4574716 − 0.2013834i. The table at l.2781 prints −0.45757 − 0.18179i. The imaginary
     parts differ by 0.0196, against a stated tolerance of about 7·10⁻⁶. With the formula value, c1 = 7.050105 > 6.9955.
   - **Both lines are load-bearing.** (8.24) is read off the table. The derivation (8.11) → (8.12) → (8.21)–(8.22) from
     Lemmas 8.2, 8.4 and (8.10) was re-derived by both tracks (VERIFIED, given Lemma 8.4 and hence Lemma 5.5, which has
     no proof in the text, and given (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2). No reading reproduces
     the table: none of 459 by the two tracks or 7 by the auditor; and of about 11.2 million variants evaluated by the
     auditor's derivation agent, the ≈ 8.6 million that keep c11 and c22 within 10⁻⁵ include none within 10⁻⁵ of the
     table.
   - **Conditional consequence (COMPUTED by Z2a §2.7; replicated by the auditor).** If the printed formulas are right,
     no choice of (u0, ι) closes the paper's Cauchy route for the paper's test functions: the best ratio is
     1037.3 / 2546.85 ≈ 0.41 of what is needed. Conditions: κ4 = ϰ2 (CONJECTURED), o(1) terms dropped. Other test
     functions, other P_i, or a non-Cauchy treatment of Ξ2* are not excluded.
   - **(18.2) is a located ERROR at l.5795, not a gap by itself.** Re c3 = −6.99093 (COMPUTED by Z2b, replicated by the
     auditor; κ4 = ϰ2 CONJECTURED), not below −6.9951. The step that uses it still reaches (2.32) with the recomputed c3,
     the tabulated c1 and the corrected §9 prefactor (0.5)(0.498): 0.00069 < 0.001. With the prefactor as printed in
     (9.5)–(9.6) it is 0.0085. So the error at l.5795 is repairable on its own with that prefactor correction; whether
     (2.32) survives depends on the c12 item.
   - **Correction to revisions 0–2.** They said c3's inputs are never displayed. They are all displayed (Z2b §A.2,
     CITED-READ): Lemma 15.1 l.4980–5005, l.5783–5787, (17.4) l.5601, §12 l.4115–4124.
   - **Weakest links (status-line rule, REVIEW_Z2 §3 item 1).** Lemmas 5.5–5.6 have no proof or citation anywhere in
     the text (exhaustive grep, Z2b §B; PLAUSIBLE from BGTZ and classical results). κ4 = ϰ2 is CONJECTURED. The steps
     citing the non-existent (8.25)/(8.26) are NOT VERIFIED (reconstruction PLAUSIBLE). The ζ zero-free region at
     σ = 1 − 1/L, |t| ≤ D is PLAUSIBLE (FROM MEMORY: Littlewood or Vinogradov–Korobov). (8.11) is PLAUSIBLE. Lemmas
     15.3 and 16.2 are false as stated, with their downstream values HEURISTIC.
   - **Tao's list (§2.6).** Every item is confirmed at a line, and κ4 is CONJECTURED to be ϰ2. Every step at a broken
     reference is NOT VERIFIED as written. At l.3521, 3794, 3798, 5781 and 6381–6382 the claim is VERIFIED directly; at
     l.3609, 3702, 3761, 3912, 3961–3962 and 5732 it is not.
   - **Hazards.** Circularity, quantifier swap, uniformity in D: not located (first pass and both tracks).
   - **Certificate artefact (§2.8): ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3).** `pass2/arb/zarb.md`
     revision 4 makes the arithmetic of the named readings rigorous. It settles no reading and is cited separately.
4. **Siegel-first map (§3).** If correct, Theorem 1 supersedes Siegel only in effectivity (q^{−ε} ineffective versus
   (log D)^{−2022} effective; weaker in size), supersedes Goldfeld–Gross–Zagier in size (h(−D) ≫ √D (log D)^{−2022}
   effective versus ≫ (log D)^{1−ε}), is unconditional where Granville–Stark need uniform abc (but with exponent
   −2022 against their −1), delivers the output type of Iwaniec–Sarnak and Conrey–Iwaniec without their hypotheses
   (CI's (log q)^{−90} is STRONGER than −2022, so CI Thm 1.2 is not implied and its hypothesis stays open), leaves
   Landau–Page untouched, and does not void Deuring–Heilbronn (BGTZ Cor. 1.1 keeps content for 1 − β1 ≥ c2 L^{−2024};
   Zhang USES repulsion as an input, Lemmas 5.5–5.6). In KT-S1's outcome language the theorem is outcome (β) reached
   through (γ) + (δ): repulsion plus ordinate rigidity of the twisted family, then a mean-value contradiction. It has
   two scales (D against p ~ exp(L^9)) and a full twist family, exactly W's "second conductor" and the synthesis's
   "twists"; no fake in the zoo has either. Every row is conditional on correctness, which item 3 says the written
   argument does not establish.
5. **KT-Z1 (§4), run on paper.** The Siegel-excluding content is NOT "L(1,χ) small ⇒ lacunary" (Lemma 3.1 goes
   through on BZ-real and BDR-deletion by Lemma S1 and is inadmissible alone); it is Lemma 3.3 + Prop 7.1 (characters
   mod p acting on ℕ-support, Gauss sums, the reciprocity e(lk̄/p) = e(−lp̄/k + l/pk)), Lemma 4.4 (FE of every twist),
   Lemmas 4.5–4.7 and 2.3 (root number; reality of M on the line), and the Theorem 1 ⇒ Theorem 2 step (L′ ≪ log² D).
   BZ-real(β) FAILS at the definition of the family Ψ (no characters mod p on random real support: clause
   "characters mod q / ℕ-support", l.219–225 and Lemma 3.3); BDR-deletion(α) forms the twists but FAILS at Lemma 4.4
   (the relative factor ∏_{p∈S}(1 − ψ(p)p^{−s}) has no FE and no continuation left of Re s = α > 1/2, so Ω and Prop 2.2
   are undefined: clause "FE / no other singularity"); INFL FAILS at Theorem 1 ⇒ Theorem 2 (residue 12.1 and a real
   zero at 0.95 coexist because C_θ ≥ 675: clause "growth at s = 1 of conductor type", and (A) itself is false). PASS
   for the paper as a candidate mechanism (its Siegel-excluding steps are named and fail on each object at a named
   clause); the test says nothing about correctness.
6. **For the gate.** Status line: arXiv v1 only (2022-11-04); no refereed acceptance, no published refutation, one
   primary expert statement (Tao, Nov 2022: correctness unconfirmed, issues in §§11–12), author says (Sept 2025) a paper
   is "nearly complete". Audit line: "GAP LOCATED at l.2744–2758 against l.2781 (c12). The written argument does not
   establish (8.24), and therefore does not establish (2.32). Which of the two lines is in error is not settled. This is
   not a refutation of Theorem 1." (18.2) is a located ERROR at l.5795, repairable on its own with the (9.5)–(9.6)
   prefactor correction, not a gap by itself. Weakest links: Lemmas 5.5–5.6 (no proof in the text), κ4 = ϰ2
   (CONJECTURED), the (8.25)/(8.26) steps (NOT VERIFIED), (8.11) (PLAUSIBLE; uniformity in x not shown, REVIEW_Z2 A2),
   the ζ zero-free region at σ = 1 − 1/L, |t| ≤ D (PLAUSIBLE). Governance: nothing leaves the team's files without the
   user's word; if the finding survives review, telling the author first is the user's decision. Nothing here moves the
   wall; KT53(b) remains the test.

---

## 1. Status, from primary sources only (bb Z1)

### 1.1 The record (CITED-READ unless marked)

| item | content | source |
|---|---|---|
| arXiv listing | "[2211.02515] Discrete mean estimates and the Landau-Siegel zero"; Authors: Yitang Zhang; "[Submitted on 4 Nov 2022]"; "Submission history From: Yitang Zhang [view email] [v1] Fri, 4 Nov 2022 15:17:36 UTC (46 KB)"; Subjects: Number Theory (math.NT); DOI 10.48550/arXiv.2211.02515 "arXiv-issued DOI via DataCite"; no Comments field; no Journal-ref | `out/abs_2211.02515.html`; bb's API check (CHECKLIST Z1) agrees: v1 only, comments empty, no journal_ref |
| abstract (verbatim) | "Let χ be a real primitive character to the modulus D. It is proved that L(1,χ) ≫ (log D)^{−2022} where the implied constant is absolute and effectively computable. In the proof, the lower bound for L(1,χ) is first related to the distribution of zeros of a family of Dirichlet L-functions in a certain region, and some results on the gaps between consecutive zeros are derived. Then, by evaluating certain discrete means of the large sieve type, a contradiction can be obtained if L(1,χ) is too small." | same |
| Theorem 1 (l.86–90) | "If χ is a real primitive character to the modulus D, then L(1, χ) > c1 (log D)^{−2022} where c1 > 0 is an absolute, effectively computable constant." | `out/zhang_2211.02515v1.txt` |
| Theorem 2 (l.92–97) | "If χ is a real primitive character to the modulus D, then L(σ, χ) ≠ 0 for σ > 1 − c2 (log D)^{−2024} where c2 > 0 is an absolute, effectively computable constant." Followed (l.99–102) by: "It is possible to replace the exponent −2022 in Theorem 1 by a larger (negative) value if the current arguments are modified, but we will not discuss it in this paper. On the other hand, it seems that the lower bound (1.1) can not be achieved by the present methods." ((1.1) is L(1,χ) ≫ (log D)^{−1}.) | same |
| acknowledgement (l.103–107) | "The basic ideas of the present proof were initially formed during my visit to the Institute for Advanced Study in the spring of 2014. … I also thank Professor Peter Sarnak for his encouragement." | same |
| Crossref | no work with this title by Zhang (query by title + author: only unrelated hits) | `out/crossref_query.json`, CITED-ABS |
| OpenAlex W4308505240 | type "preprint"; locations: arXiv only; cited_by_count 2 | `out/openalex_work.json`, CITED-ABS |
| zbMATH Open 900551194 | source "Preprint, arXiv:2211.02515 [math.NT] (2022)"; editorial contribution = the author's summary; reviewer: none; review: none | `out/zbmath_900551194.json` |
| Semantic Scholar | 11 citing records (§1.4); venue field empty for the paper | `out/s2_citations.json`, CITED-ABS |
| Peking Mathematical Journal | the PKU news item (below) says PKU "invited Professor Zhang to submit an article to the Peking Mathematical Journal"; no record of a submission or publication was found in any index above | — |

**Explicit statement (bb Z1):** no refereed acceptance was found; no published refutation was found; no second arXiv
version was found; the paper was not withdrawn (the v1 PDF downloads today, md5 above).

### 1.2 The one primary expert assessment: Terence Tao, 14 November 2022 (CITED-READ)

Source: comment-660236 on Tao's own blog post "The Hardy–Littlewood–Chowla conjecture in the presence of a Siegel
zero", https://terrytao.wordpress.com/2021/09/15/the-hardy-littlewood-chowla-conjecture-in-the-presence-of-a-siegel-zero/comment-page-1/#comment-660236
(dated "14 November, 2022 at 8:27 am"), replying to a reader (display name "hezhigang", 13 Nov 2022) who asked
whether the preprint "might right and meaningful". Tao's comment, verbatim and in full:

> "At this point the essential correctness of the manuscript is unconfirmed. There are a number of misprints and
> technical issues in the paper (mostly centering around Sections 11 and 12) that are hindering the verification
> process and which I have forwarded to Yitang in order to request clarification. For instance, there are references
> to non-existent equations (8.25) and (8.26) on pages 64, 65, 67, (10.) on page 67, (15.) on pages 98 and 99, "(4) and
> (4)" on pages 67 and 69, "(5) and (5)" on page 63, and (14) on page 109; there also appears to be a reference missing
> completely just before Lemma 12.3 on page 70 (as well as just before the aforementioned reference to (14) on page
> 109), and the function varkappa_4 that appears from page 96 onwards is never defined in the paper. As a consequence,
> several steps in the manuscript currently have no valid justification provided. It is possible that these (as well
> as some more serious issues) can be corrected, but it will likely take some time before the process resolves (in
> particular, I would not want to pressure Yitang to upload a hastily edited revision of the manuscript instead of a
> carefully proofread one), and so patience is advised."

The Chinese press (Sina Finance / 量子位, 17 Nov 2022, https://finance.sina.com.cn/chanjing/cyxw/2022-11-17/doc-imqmmthc4949164.shtml,
CITED-READ, secondary) renders the first three sentences as "目前论文的基本正确性尚未得到确认。存在一些印刷错误和技术
问题（主要集中在第11和12节）。我已转发给益唐并请他澄清。" and correctly attributes them to Tao's blog comment section.
Every item in Tao's list is confirmed at a line of the text file in §2.3 below. No later statement by Tao on this
paper was located in a primary source (his Mathstodon account was not searchable through the tools available; a
negative CITED-ABS).

### 1.3 Other named statements (verbatim, with the nature of the source)

- **Peking University news, 9 Nov 2022** (https://newsen.pku.edu.cn/news_events/news/focus/12899.html, institutional,
  CITED-READ): "A comprehensive review of the paper is not available yet because it will take some time to review the
  111-page paper." "Zhang proved a weaker variation of the theorem for the Landan-Siegel Zero Conjecture." "It
  contains the proof for the Landan-Siegel Zero Conjecture, which would bear significance to the field of number
  theory should it be validated." (The item also records Zhang's online talk for PKU of 8 Nov 2022 and PKU's
  invitation to submit to the Peking Mathematical Journal.)
- **Peter Woit, "No Landau-Siegel zeros?", 10 Nov 2022** (https://www.math.columbia.edu/~woit/wordpress/?p=13137,
  named mathematician's blog, CITED-READ): "At 110 pages the argument in the paper is quite long and intricate. It may
  take experts a while to go through it carefully and check it." "Zhang's argument use conventional methods and is
  written out carefully in a manner that should allow experts to readily follow it and check it." Update: "I'm hearing
  that the above is not quite right, that what Zhang proves is weaker than the conjecture, although strong enough for
  many of its interesting implications." A commenter there links Tao's comment (§1.2) and MathOverflow question
  434583 "Philosophy behind Zhang's 2022 preprint on the Landau-Siegel zero" (not accessible to my tools; NOT READ).
- **Yitang Zhang, National Science Review 12(11), nwaf370, 4 Sept 2025**, interview by Weijie Zhao, doi
  10.1093/nsr/nwaf370 (published, CITED-READ via PMC12527331): "The Landau–Siegel Zero Conjecture, which I am working
  on, is a special case of the Riemann Hypothesis." "I currently have an important paper in progress on Landau–Siegel
  zeros, which is nearly complete. I hope to finalize it at SYSU—it shouldn't take long." No sentence in the interview
  addresses the 2022 preprint's errors or status.
- **Yitang Zhang, Zhihu "科学家问答", Oct 2024**, as reported by 腾讯新闻/环球网, 15 Oct 2024
  (https://news.qq.com/rain/a/20241015A05IDO00, secondary; the Zhihu original not accessed): "很多朋友关心现在的进展，
  中间的确遇到过一些技术性障碍，但本质上我知道我能够把它做出来，我会坚持把这个问题彻底完成" ("Many friends care about the
  current progress. There were indeed some technical obstacles along the way, but fundamentally I know I can do it; I
  will persist until the problem is completely finished.")
- **Roger Heath-Brown and Andrew Granville**, via Sina/量子位 17 Nov 2022 (journalism, translated, secondary): "罗杰·
  希思-布朗与蒙特利尔大学安德鲁·格兰维尔（Andrew Granville）等数论领域学者一致认为，好好研读这篇论文需要很长时间，现在下结论
  还为时尚早。" ("… agree that studying the paper properly needs a long time and that it is too early to draw
  conclusions.") Not a direct quotation; recorded for completeness only.
- 澎湃新闻 5 Nov 2022 (https://www.thepaper.cn/newsDetail_forward_20612731) quotes an UNNAMED number theorist ("新论文
  尚未完整证明朗道-西格尔零点不存在"); excluded as a named-expert statement by the brief's rule.

### 1.4 How the citing literature treats it (CITED-READ at the quoted lines)

- T. Wright, *Prime distribution and Siegel zeroes*, arXiv:2311.12470, l.138–149: "However, a recent preprint by Zhang
  [Zh] has raised the possibility that such a zero does not exist. In fact, Zhang's paper posits that there is no
  L-function with L(1,χ) < c/(log D)^{2022}" … "(so that the result would not be made obsolete by Zhang's potential
  breakthrough)".
- P.-J. Wong, *Cyclicity and exponent of elliptic curves modulo p in arithmetic progressions*, arXiv:2307.05594v2 /
  Quart. J. Math. 2024, l.443–446: "In his recent preprint [29], Zhang announced that S = 2022 is admissible; however,
  as [29] is still unpublished, Theorem 7 shall be treated with caution as a conditional result."
- R. Li, arXiv:2401.11139, l.147–148: "Unfortunately, Zhang [10] posited that there is no L-function with
  L(1, χ) ≪ (log D)^{−2022}."
- D. Nguyen, arXiv:2303.08093 cites it for "sieving ideas" (l.391) with no assessment. The remaining Semantic Scholar
  records (Zeraoulia–Salas "chaotic dynamics" papers in EPJ Plus 2024 with a Correction; Alkan 2023; Wang–Han 2023;
  Lin 2021 (predates the preprint, a database artefact)) assume or merely mention the result and assess nothing.
- The team's own Siegel-zero references read in WALL-7/8 (Lu–Zaman–Zhao 2602.03626, BGTZ 2410.06082, Táfula
  1911.07215, Conrey–Iwaniec) do not mention Zhang's preprint (grep of the stored texts: no hit).

Reading: three years on, named number theorists cite the preprint as "announced", "posits", "to be treated with
caution"; none cites it as a theorem; none has posted a refutation. That is the whole public record.

## 2. Static audit (bb Z2; second pass bb Z2-1..Z2-6); the table is `out/chain.md`

### 2.1 What the paper does (CITED-READ; first pass §§1–6 in full, §7 to (7.8), §18 in full; second pass: §5 coverage)

Proof by contradiction from Assumption (A): L(1,χ) < L^{−2022}, L = log D (l.202). The objects (l.219–235): the family
Ψ of all primitive ψ mod p for primes p ~ P := exp(L^9), 𝒫 = Σ_{p~P} p ≈ P²L^{−77}; the window Ω around
s0 = 1/2 + 2πi L^{519} of height L^{405}; α = π/log P the mean zero spacing of L(s,ψ)L(s,χψ) there. Steps:

1. **(A) ⇒ lacunarity of ν(n) = Σ_{d|n}χ(d)** (Lemma 3.1, l.563–623): Σ_{D^4<n≤P²} ν(n)²/n ≪ L^{−2011}, by a contour
   integral of φ(1+s)ζ(1+s)²L(1+s,χ)² with the residue at 0 estimated on |s| = L^{−2024}. VERIFIED (the five bounds on
   that circle multiply to L^{−2024+13}). This is the "χ pretends to be μ" of Conrey–Iwaniec p. 4 and the content of
   WALL-8 S Lemma S1: generic for any real zero near 1, inadmissible alone (KT-S1 step 3).
2. **Lacunarity ⇒ a good subfamily Ψ1** (Lemmas 3.3–3.6, Prop 2.1): large sieve over Ψ plus Chebyshev give pointwise
   bounds (3.4)–(3.6) on the Dirichlet polynomials F, G of ν, 1/ν up to D^4, D^8, and on the ν-tail over D^4 < n ≤ P²,
   for all but O(𝒫L^{−739}) characters (the paper quotes the weakest of the three counts, −739; Lemma 3.4's own
   count is −740). VERIFIED exponent by exponent (chain.md #5).
3. **Ψ1 ⇒ rigid zeros** (Lemmas 4.1–4.7, Prop 2.2): on Ω, L(s,ψ)L(s,χψ) = F + Z̃F(1−s̄) + O(L^{−179}) (approximate FE
   with polynomials of length D^4 against a conductor length exp(L^9)); so A := LL/F = 1 + B with |B| = 1 on the line
   and B′/B = −2 log P + O(L); Rouché against 1 − P^{−2w} puts every zero on the line, simple, at spacing α + O(α²L).
   VERIFIED (the Rouché inequalities as printed). This is CI's S4–S5 (W §2, S §1) for the twisted family; the paper
   credits Heath-Brown (l.272–273).
4. **Rigid zeros ⇒ positivity** (Lemma 2.3): with M = Y·L real on the line (Y² = Z^{−1}), C*(ρ,ψ) =
   −iM(ρ+β1)M(ρ+β2)M(ρ+β3)/M′(ρ) ≥ 0 at every zero, because M keeps its sign between consecutive zeros and the three
   offsets β1 ≈ iα, β2 ≈ 2iα, β3 ≈ 3iα fall in zero-free gaps. VERIFIED. Hence Σ_ψ Σ_ρ C*|H(ρ,ψ)|²ω(ρ) ≥ 0 for any H
   (2.16), and (2.18) |Ξ1*| ≤ Ξ2* + Ξ3* for the specific mollifier-type H1, H2, J1, J2 (2.23)–(2.30) with constants
   ι2, ι3, ι4 (2.26) given to five decimals. VERIFIED from the page-9 image.
5. **The discrete means** (§§7–18): Props 2.4–2.6 say |Ξ1*| > 5a𝒫, Ξ2* < 2a𝒫, Ξ3* = o(a𝒫), with
   a = (6/π²)L′(1,χ)²∏_{q|D} q/(q+1) ≫ 1 (Lemma 5.7, VERIFIED): under (A) the derivative L′(1,χ) plays the residue's
   role in every main term (Lemma 5.8, the paper's form of S Lemma S1's A = (1−β)g(β)). The means are evaluated by
   Prop 7.1 / Prop 14.1 over the whole family Ψ (Gauss sums τ(ψ), Σ*τ(ψ̄)ψ(l)ψ̄(k) = p e(lk̄/p) + O(1), then the
   reciprocity e(lk̄/p) = e(−lp̄/k + l/pk), (7.8)); the passage Ψ1 → Ψ is (7.3)–(7.5), VERIFIED with margin L^{−5.5}
   (chain.md #16); the passage from sums over zeros to contour integrals is Lemma 8.1, VERIFIED. Revisions 0–2 left
   the b-integrals of §§8–9 and all of §§10–17 NOT VERIFIED (read only at named places). The second pass read them
   line by line; their statuses are in §2.5 and chain.md #23–#55.
6. **The numbers.** Ξ11 = c1a𝒫, Ξ12 = c2a𝒫, Ξ13 = c3a𝒫. (2.32) is c1 + c2 + 2Re c3 < 0.001 (l.5796–5798), which the
   paper derives from c1 < 6.9955 (8.24), c2 < 6.9955 (9.8) and Re c3 < −6.9951 (18.2). (2.33) is 2·4400/π = 2801 <
   3000, and Cauchy then gives Ξ2* ≤ √(0.001·3000) = 1.732 < 2 (COMPUTED, `out/c1c2_check.txt`). From the paper's
   tabulated c11, c22, c12, c33, c34 (each "±10^{−5}") the first pass recomputed c1 = 6.995450 (below 6.9955 by
   5·10^{−5}; worst case 6.995493) and c2 = 6.987102 (COMPUTED). Prop 2.4's lower bound, Re d′ > −8Re ι3/(0.498π) −
   0.04 = 5.106 > 5.1, is reproducible (COMPUTED). Revisions 0–2 then said that the inputs of c3 are "never displayed"
   and that the sign of the contradiction sat in the single sentence at l.5794–5795. **That is SUPERSEDED:** every input
   of c3 is displayed (Z2b §A.2, CITED-READ), the second pass recomputed c3 and the b-integrals themselves, and the
   decisive check moved from l.5794 to l.2744–2758 against l.2781 (§2.5).

### 2.2 The three named hazards (bb Z2; second pass Z2a §4, Z2b §F)

- **Circularity: not located.** (A) is the hypothesis of a reductio; Lemmas 5.5–5.6 (a Siegel zero ρ̃ with
  1 − ρ̃ = O(L^{−2022}) exists, and it repels: no other zero of L(s,χ) in σ > 1 − 2/L, |t| < 2D; prime sums of every
  other primitive θ mod r < exp(L^{1.1}) over p ~ P save exp(−L^{9/2})) are consequences of (A) through
  Deuring–Heilbronn, used as inputs to the main terms; they are not the theorem. No step uses Theorem 2's region or
  L(1,χ) large (first pass; Z2a §4.1; Z2b §F). Lemma 5.7's proof uses neither 5.5 nor 5.6 (Z2b §B). **Lemmas 5.5–5.6
  have no proof or citation anywhere in the text** (Z2b §B, exhaustive grep of all 6472 lines; Appendix B proves only
  Lemmas 15.1 and 17.1): NOT VERIFIED in the paper; PLAUSIBLE from the literature (§2.5).
- **Quantifier swap in mean-value-to-pointwise steps: not located.** The two first-pass candidates are both tracked:
  Lemmas 3.4–3.6 ("for all but O(𝒫L^{−739}) ψ" by Chebyshev from Σ_ψ) and (7.3)–(7.5) (Hölder with |Ψ2|^{1/4}). Prop 2.2
  is pointwise on Ψ1 because Ψ1 is DEFINED by the pointwise inequalities (l.769–771); the paper itself stresses that Ψ1
  "is formally defined" and may be empty without (A) (l.265–268). Second pass: Lemma 8.1 sums over Ψ1 because it needs
  Prop 2.2 pointwise; §11 uses C* ≥ 0 only on Ψ1; every later Σ over Ψ1 is extended to Ψ "similar to (7.3)" with the
  same lengths (Z2a §4.2, Z2b §F).
- **Uniformity in D: not located.** All constants are declared absolute and effective (l.137–138). The "ǫ" with
  |ǫ| < 10^{−5} (l.2774) is a numerical tolerance, and the b-integrals and every constant of c3 are D-free limits
  (Z2a §4.3, Z2b §F). Two points: α1 is used from l.1936 on and never defined, and every use checked is consistent with
  α1 ≍ αL (Z2a); contour errors of size exp(−cL^{0.1}) in §§15–16 are o(1) only beyond effective but astronomically
  large thresholds, which is compatible with "D sufficiently large" and is not a gap (Z2b). Exponents: 21 checked by
  Z2a, all consistent except Lemma 5.6's statement, which reads P where its use needs P².

### 2.3 Located defects of the text (none of them is the located gap of §2.5)

**First pass (unchanged).** Tao's list, confirmed (page numbers are Tao's, lines mine): references to non-existent
(8.25), (8.26) at l.3609, 3702, 3761 (§8's labels end at (8.24)); "(10.)" l.3798; "(15.)" l.5732, 5781; "(4) and (4)"
l.3794, 3912; "(5) and (5)" l.3521; a missing reference "similar to that of ." l.3961–3962 immediately before Lemma
12.3; "(14)" on page 109 and the missing reference just before it, l.6381–6382 in Appendix B ("In a way similar to the
proof of, by (A) and simple estimate, we find that the integral (14) is equal to the residue …": the reference missing
after "proof of,", then "(14)"; location found by bb, REVIEW_GATE.md Z-N6); κ4 used from l.5591, 5597, 5601 on, while
only κ, κ1, κ2, κ3 are defined (l.1747, 2393–2401, 4659, 5143). Further ones found by the first pass: "(2.)" l.520
(proof of Lemma 2.3), "(4.)" l.1604, "(4.16)" l.1155 (no such label), "The yields (11.3)" l.2971 (should be (10.3)),
"Combining these bounds with (10.16)" l.3488 (should be (10.17)), Heath-Brown cited as "[15]" l.272–273 and "Lemma 4 of
[15, Chapter 2]" l.861 ([15] is Iwaniec–Sarnak; Heath-Brown is [13]; the Borel–Carathéodory lemma is presumably from
[16] Karatsuba or [19] Titchmarsh). The resolution of each Tao-list step is in §2.6.

**Second pass (CITED-READ from Z2a §3 and Z2b §§C–E; full lists there).** Z2a lists 44 broken references, misprints
and slips, two of them (l.1504, l.5853) outside its scope and noted in passing. The ones with content:
- **Lemmas 15.3 and 16.2 are false as stated for α > 0** (PROVED by Z2a from (15.21); local factors re-checked by Z2b).
  The βj-shift is dropped from the normalisation, so U1j = (L(s−βj,χ)/L(s,χ))²V(s) has a double pole at ρ̃. Their
  downstream main terms survive on a repair sketch (HEURISTIC, both tracks); for U2j the integrand also has a simple
  pole at s = βj whose residue carries L(1,χ)² ≪ L^{−4044} (Z2b refinement).
- **Lemma 5.6 as printed** reads Σ_pθ(p)p^{1+it} ≪ P exp{−L^{9/2}}; its use at l.2005–2008 needs P² exp (Z2a: CONJECTURED
  P²; Z2b: a HEURISTIC misprint reading from the use at l.2005–2008).
- **(9.5)–(9.6)'s prefactor (0.504)(0.498)π** (l.2863, 2868) is a misprint for (0.5)(0.498)π: only the latter reproduces
  the tabulated c34 (COMPUTED, both tracks; ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3): §2.8 row 1′).
- **"[T, 1.2.12]"** (l.2643) is absent from the bibliography; (8.11) rests on it (§2.5).
- **Lemma 11.1**, second case (l.3574–3576): the middle integral is O(ε), not 2u − 1.006; the conclusion (11.2) holds
  (COMPUTED, Z2a).
- **Lemma 15.1's displayed e″1j** (l.5003–5005, = RHS of (B.3)) disagrees with the last line of its own proof
  (l.6320–6325); the proof's version is the one the identity at l.5790 needs (residual 9.1·10⁻⁶ against 1.8·10⁻⁴;
  COMPUTED, Z2b).
- **Lemmas 12.1 and 12.3**: the pointwise claims |ǫ1j|, |ǫ2j| < 10⁻⁵ are false (up to 3.0·10⁻⁴ and 6.5·10⁻⁴); the
  integrals actually used move by at most 1.5·10⁻⁶ (COMPUTED, Z2b).
- **(12.16)** gives e2* where the value is its conjugate; only Im Ξ15 changes (COMPUTED, Z2b).
- **l.5853** prints Y1j where (10.10) requires Y2j (Z2a; the exact K uses Y2j, §2.5).
- **Missing targets**: "(12.7)" l.3823; "the proof of," l.6311 (Z2b). **α1** is never defined (above).
- **Existing-but-wrong labels (R2)**, e.g. "Lemma 5.1" for 5.3 (l.2027), "Lemma 5.2 (i)/(ii)" for 5.4(i)/(ii)
  (l.2156, 2248), "by Lemma 5.6" for 5.8 (l.2458), "Lemma 5.5 and 5.6" (l.2533), "Lemma 8.3" for 8.4 (l.2560): targets
  CONJECTURED; the step takes its status from the direct check, carrying its weakest input (REVIEW_Z2 §3 item 1). Where
  a re-routed citation lands on Lemma 5.7 or 5.8 it lands on a proved statement; where it lands on 5.5 or 5.6 it
  inherits their unproved status (REVIEW_Z2 §1 item 4).

### 2.4 Verdict of the audit (bb Z5 / Z2-6 vocabulary), revisions 3–5

**Outcome (REVIEW_Z2.md §2, verbatim): "GAP LOCATED at l.2744–2758 against l.2781 (c12). The written argument does not
establish (8.24), and therefore does not establish (2.32). Which of the two lines is in error is not settled. This is
not a refutation of Theorem 1."** The label does not say Theorem 1 is false, and it does not say (2.32) is false
(REVIEW_Z2 §2). Within §§12–18 and Appendix B (Z2b's scope) no gap was located; that scoped "not located" is not the
outcome of the pass, whose outcome is the label above (REVIEW_Z2 item B2).

- **Located ERROR:** (18.2) at l.5795, repairable on its own with the (9.5)–(9.6) prefactor correction; not a gap by
  itself (§2.5).
- **VERIFIED, first pass:** Thm 2 ⇐ Thm 1 (the L′ bound FROM MEMORY); Lemma 3.1; Lemmas 3.4–3.6; Lemma 4.1–4.2
  exponents; Lemma 4.4's error; Prop 2.2's Rouché; Lemma 2.3; (2.18); Lemma 5.2's offset identity; Lemma 5.7; Lemma
  5.8; (7.3)–(7.5); Lemma 8.1's error; the displayed arithmetic of §18 and Prop 2.4's 5.1; c1 and c2 from the tabulated
  inputs.
- **VERIFIED, second pass, each with its weakest input:** (7.8)–(7.9); (7.11)–(7.15) in exponents, given Lemma 5.6 in
  its CONJECTURED P² form (Lemma 5.6 has no proof in the text) and the FROM MEMORY bound |τ(θ̄)| ≤ r^{1/2} (re-routed
  Lemma 5.3 and Lemma 5.4(i), PLAUSIBLE); (7.16)–(7.21), given the PLAUSIBLE ζ zero-free region (re-routed Lemma 5.4(i),
  (ii), PLAUSIBLE); Lemma 8.1 in full; (8.2)–(8.8); Lemma 8.2 (Z2b §B lists its contour shift at l.2449–2456 among the
  uses of Lemma 5.5's box); Lemma 8.4, given Lemma 5.5 (no proof in the text) and the PLAUSIBLE bound 1/L ≪ L near σ = 1
  − 1/L; Lemma 8.3; (8.10), (8.12)–(8.18) ((8.12) given (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2); the
  derivation of (8.19)–(8.22) (given Lemmas 8.2, 8.4 and (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2); §9
  (recomputation of c33, c34 COMPUTED, unconditional; the derivation given Lemma 5.5 (no proof in the text) and the
  PLAUSIBLE bound 1/L ≪ L near σ = 1 − 1/L, and (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2); Lemmas
  10.1–10.2, with (10.5) PLAUSIBLE and Lemma 10.2's re-routed citation landing on Lemma 8.4; §10's d's and Prop 2.4
  (recomputation COMPUTED, unconditional; the derivation given Lemmas 10.1–10.2, hence Lemma 5.5 and the PLAUSIBLE bound
  1/L ≪ L near σ = 1 − 1/L through Lemma 8.4, and (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2); §11's
  reduction; Lemma 11.1 (COMPUTED, case-2 slip); Lemma 11.2 (algebra; FE PLAUSIBLE); Appendix A's Lemmas 8.3, 15.2,
  16.1; §12's split, dual form (via Lemma 11.2, FE PLAUSIBLE) and (12.9); Lemmas 12.1–12.3 main terms (via Lemma 8.4,
  hence Lemma 5.5); (12.12)–(12.17) (given Lemma 5.5 (no proof in the text) and the PLAUSIBLE bound 1/L ≪ L near σ = 1 −
  1/L, through Lemmas 8.2, 8.3, 12.1–12.3, and (8.11), PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2); §13's
  algebra; Prop 14.1's main-term identities; §§15–17 weights, residues and signs (via Lemma 5.5 for the residues at ρ̃);
  Lemma 17.1; (B.1)–(B.2) and (B.3)'s proof; (18.1)'s bookkeeping.
- **PLAUSIBLE:** Lemma 3.2 (sketch), 3.3, 4.3, 5.1–5.4, 5.9, 6.1 (first pass); (8.11) (standard; sketch; uniformity of
  its O(log L) error in x < P not shown, REVIEW_Z2 item A2); the ζ zero-free region at σ = 1 − 1/L, |t| ≤ D (FROM
  MEMORY); (10.5); (13.11); Prop 14.1's non-main characters; Lemma 15.1's product; the rest of (15.3)–(15.17); the
  (8.25)/(8.26) reconstructions (Shiu-type, FROM MEMORY; uniformity in d, r unchecked); Lemmas 5.5–5.6 from the
  literature (§2.5); (2.33)'s "minor contribution" (Z2b: PLAUSIBLE, not computed).
- **HEURISTIC:** the downstream values of Lemmas 15.3 and 16.2 after repair; Z2b's inference that the author computed
  with a c12 near the table.
- **NOT VERIFIED:** Lemmas 5.5–5.6 in the paper (no proof or citation anywhere); (8.11) as written (R1, "[T, 1.2.12]"
  absent); the (11.5) and E2 steps and (12.6), (12.8) (they rest on the non-existent (8.25)/(8.26)); (12.11) (missing
  reference); the l.3912 claim; the l.5732 step; the "detailed analysis" of l.5594.
- **FALSE AS STATED:** Lemmas 15.3, 16.2 (α > 0); the pointwise ǫ claims of Lemmas 12.1, 12.3.
- **CONJECTURED:** κ4 = ϰ2; every intended target of a broken reference (§2.6); Lemma 5.6's statement misprint, P for
  P² (Z2a: CONJECTURED P²; Z2b: a HEURISTIC misprint reading from the use at l.2005–2008).

The claim stands as an unrefereed, unrevised, unreplicated announcement. This audit locates a gap in the written
argument; it neither confirms nor refutes Theorem 1.

### 2.5 The second pass (Z2a, Z2b; with the auditor's rulings)

**2.5.1 c12 (§8, Z2a's scope; Z2b cross-check).** Both tracks re-derived (8.11) → (8.12) → (8.21)–(8.22) from Lemmas
8.2, 8.4 and (8.10) (VERIFIED, given Lemma 5.5 through Lemma 8.4, and given (8.11), PLAUSIBLE: uniformity in x not
shown, REVIEW_Z2 A2) and evaluated the integrals (COMPUTED: mpmath tanh-sinh, scipy and Gauss–Legendre; quadrature error
≤ 2.3·10⁻¹⁶ per b-integral, Z2a; < 10⁻³⁰, Z2b; the two codes agree to about 10⁻¹²). The same code reproduces c11, c22,
c33 and c34 to all printed digits (c34 only with the corrected prefactor).

| quantity | printed (l.2779–2783) | recomputed (Z2a, Z2b; the auditor agrees to every printed digit, §2.7) |
|---|---|---|
| c11 = 2Re b11 | 3.61226 | 3.6122616014 |
| c22 = 2Re b22 | 1.32215 | 1.3221492640 |
| c12 = b12 + conj b21 | −0.45757 − 0.18179i (± ε/√2 ≈ 7·10⁻⁶) | −0.4574715787 − 0.2013834354i |
| c1 | < 6.9955 (8.24) | 7.0501046698 from the printed integrals; 6.995450 from the tabulated c11, c12, c22 |

Readings tried: 216 (Z2a) and 243 (Z2b), none within 2.4·10⁻³ of the table; the auditor's seven slip readings miss by
more than 10⁻²; the auditor's derivation agent evaluated about 11.2 million variants, about 8.6 million of which keep
c11 and c22 within 10⁻⁵, and none of those comes within 10⁻⁵ of the tabulated c12 (REVIEW_Z2 §1 item 3). Status of the
l.2781 row, stated conditionally (REVIEW_Z2 item A1): **contradiction with (8.21)–(8.22). If the formulas are right,
(8.24) is false and the route fails for every ι (§2.5.3, conditional on κ4 = ϰ2). If the table is right, it rests on an
unprinted computation.** Z2b's stationarity test points the other way from "the table is wrong": the paper's ι are
near-optimal only for the tabulated c12, which suggests the author computed with a value near the table (HEURISTIC,
Z2b §A.4; the auditor finds the paper's ι within about 1% of the tabulated-c12 maximiser). Hence the label names both
lines.

**2.5.2 c3 and (18.2) (Z2b's scope).** Every input of c3 is displayed (Z2b §A.2: f, g (8.13)–(8.18); e2j, e3j, e′1j in
Lemma 15.1 l.4980–5005; e′, e″ at l.5783–5787; e0 in (17.4) l.5601; e1*, e2* at l.4115–4124). Z2b recomputed c3 with two
independent codes, calibrated on c11, c22, c33, c34 (COMPUTED; κ4 = ϰ2 CONJECTURED):

| form | Re c3 (Z2b; the auditor's two agents agree) |
|---|---|
| reduced form l.5793 | −6.990926 |
| full (18.1), e″ from App. B's proof | −6.990931 |
| full (18.1), e″ as displayed in Lemma 15.1 | −6.990998 |
| paper (18.2), l.5795 | "< −6.9951" |

- **(18.2) is also inconsistent with the paper's own numbers (PROVED from the paper's statements; Z2b §0 item 2,
  re-derived by the auditor).** Lemma 2.3 gives Ξ1 ≥ 0, so c1 + c2 + 2Re c3 ≥ 0. With (8.24) and c2 = 6.987102 from the
  paper's own table, Re c3 > −6.99130. So at least one of (8.24), (18.2) or the c2 table is false, without any
  recomputation.
- **Ruling (REVIEW_Z2 §2): (18.2) is a located ERROR at l.5795, not a gap by itself.** The step that uses it,
  l.5796–5800, still reaches (2.32) with the recomputed c3, the tabulated c1 and the corrected §9 prefactor:
  c1 + c2 + 2Re c3 = 0.00069 < 0.001 (COMPUTED). With the prefactor as printed in (9.5)–(9.6), c2 = 6.9949140 and the
  value at the paper's ι is 0.0085 > 0.001 (COMPUTED by the auditor; new to the tracks). So the error at l.5795 is
  repairable on its own with that misprint correction. Whether (2.32) survives depends on the c12 item.
- With the formula c12, Q := c1 + c2 + 2Re c3 is 0.0553 at the paper's ι and its minimum over all ι is 0.0249 > 0.001
  (COMPUTED, Z2a and Z2b; the auditor 0.0249222), so (2.32) fails for every ι on the printed formulas (κ4 = ϰ2
  CONJECTURED; o(1) dropped).

**2.5.3 The route test (Z2a §2.7; replicated by the auditor).** The paper's contradiction is (2.18) + Prop 2.6 + Cauchy
Ξ2* ≤ (Q·K)^{1/2}a𝒫 + o(𝒫), so it closes iff |Ξ1*/(a𝒫)|² > Q·K. K = 2546.848 is the exact constant of (2.33) from Lemmas
10.1–10.2, using Y2j at l.5853 as (10.10) requires (2547.032 with Y1j as printed; the paper's "major contribution" is
2546.48 and its crude bound 2801). By homogeneity the best coefficients are a generalised eigenvalue problem. With the
printed c12, the supremum of |Ξ1*|²/Q over all (u0, ι) is 1037.3 (1055.7 with Lemma 15.1's displayed e″), below K: the
route fails for every ι. With the tabulated c12 it is 51 526 ≫ K. Conditions: κ4 = ϰ2 (CONJECTURED), o(1) dropped, the
paper's test functions (P1, P2, P3, f̃, J1, J2 fixed) and its Cauchy route only; the result holds under either §9
prefactor, either e″ reading and either K reading (REVIEW_Z2 §2). Other test functions, other P_i, or a non-Cauchy
treatment of Ξ2* are not excluded.

**2.5.4 κ4 (Tao's list).** CONJECTURED to be ϰ2, the mollifier weight of (8.6) (Z2b §C: structural evidence from B =
(H14 + ι2H12)H2 and Lemma 15.1's second factor; the PDF's ϰ and κ are different glyphs). Positivity evidence: every
other reading tested (ϰ1(1), ϰ3(1), 1, 0) makes the form indefinite (minimum over ι down to −35.21 (Z2a, Z2b; −34.6 by
the auditor's agents)), contradicting Ξ1 ≥ 0 (COMPUTED). Ruling (REVIEW_Z2 §3 item 3): **κ4 = ϰ2 stays CONJECTURED**,
because the positivity evidence uses the formula c12 and the positivity of the whole form, which is part of what is
being tested.

**2.5.5 Lemmas 5.5–5.6 (Z2b §B; Z2a §2.1).** No proof or citation anywhere in the text (exhaustive grep; uses at
l.2005, 2458, 2533, 4542, 4750–4752, 4915, 5217–5218 and the "similar to Lemma 8.4" passages). No use pins the
constants: the uses need only a saving D^{−c} (Lemma 5.6, for r < D or r < D³) and the box σ > 1 − 2/L, |t| < 2D
(Lemma 5.5). PLAUSIBLE supply: Lemma 5.5's existence and size from Lemma 5.7 + L″ ≪ L³ (VERIFIED modulo the L″ bound,
FROM MEMORY), its box from classical Deuring–Heilbronn; at Zhang's scales BGTZ 2410.06082 Cor. 1.1 gives a repulsion
≈ 184·log L/L against the needed 2/L (CITED-READ from the WALL-7 copy; COMPUTED at the exponent level); Lemma 5.6 from
Landau–Page at Q = T plus a classical zero-free region and the explicit formula (FROM MEMORY). The printed
exp(−L^{9/2}) with constant 1 is stronger than either route gives directly and is not needed by any use. Status:
**NOT VERIFIED in the paper; PLAUSIBLE from the literature.**

**2.5.6 Other second-pass statuses (Z2a §2, Z2b §D), with the weakest-link conditions (REVIEW_Z2 item A3).**
- **(7.11)–(7.15):** VERIFIED (exponents), **given Lemma 5.6 in its CONJECTURED P² form; Lemma 5.6 has no proof in the
  text.**
- **Lemma 8.4:** VERIFIED, **given Lemma 5.5 (no proof in the text) and the PLAUSIBLE bound 1/L ≪ L near
  σ = 1 − 1/L.**
- **(8.11)** (REVIEW_Z2 item A2): NOT VERIFIED as written (R1: it cites "[T, 1.2.12]", l.2643, absent from the
  bibliography). The asymptotic Σ_{n<x,(n,D)=1}φ(n)/n² = (6/π²)Π_{q|D}(q/(q+1))log x + O(log L) is **PLAUSIBLE
  (standard; sketch)**. Z2a's sketch (expand φ(n)/n = Σ_{d|n}μ(d)/d, then Σ_{m<y,(m,D)=1}1/m = (φ(D)/D)log y + O(log L))
  does not show the uniformity in x < P that the partial integration after l.2632 needs: plain inclusion–exclusion over
  the divisors of D has an error of order 2^{ω(D)}/y, not uniform for y below 2^{ω(D)}. Neither the tracks nor the
  auditor checked whether the uniformity holds. Revisions 3–5 do not write the inclusion–exclusion out.
- **§9:** COMPUTED, unconditional: c33 = 3.6950726, c34 = −0.4526047 + 0.1947420i with the corrected prefactor, c2 =
  6.987092 < 6.9955 (Z2a; the auditor 6.9870923). The derivation of §9's integrals is VERIFIED given Lemma 5.5 (no proof
  in the text) and the PLAUSIBLE bound 1/L ≪ L near σ = 1 − 1/L, and (8.11), PLAUSIBLE: uniformity in x not shown,
  REVIEW_Z2 A2 (chain.md #31).
- **Prop 2.4:** COMPUTED, unconditional: Re d′ = 5.145907, Re d = 0.012958, Re(d′ + d) = 5.158866 > 5 (Z2a; the
  auditor's agents confirm 5.15887). The derivation of the d's is VERIFIED given Lemmas 10.1–10.2 (Lemma 10.2's
  re-routed citation lands on Lemma 8.4, hence Lemma 5.5 and the PLAUSIBLE bound 1/L ≪ L near σ = 1 − 1/L) and (8.11),
  PLAUSIBLE: uniformity in x not shown, REVIEW_Z2 A2 (chain.md #33).
- **Appendix A:** Lemmas 8.3, 15.2, 16.1 VERIFIED (local factors COMPUTED); 15.3, 16.2 false as stated (§2.3); the
  2-adic case of 16.2 not checked.
- **§§12–17 and Appendix B:** the ledger is Z2b §D and chain.md #40–#55.

### 2.6 Tao's list and the other broken references: merged table (Z2a §3, Z2b §C; two-part form per REVIEW_Z2 §3 item 4)

Every intended target is CONJECTURED (bb Z2-4). Where a direct check exists, the status has two parts: the step as
written, and the claim checked directly.

| line(s) | as printed | intended target (CONJECTURED) | status |
|---|---|---|---|
| 3521 (§11) | "By (5) and (5)" | (4.2) and (4.3), the two-sided tails of g (l.899–902) | NOT VERIFIED as written; claim VERIFIED directly (Z2a: PROVED from (4.2)–(4.3); Z2b concurs) |
| 3609, 3702 (§11); 3761 (§12) | "(8.25) and (8.26)" | none exists (§8 ends at (8.24)); by content, an upper bound for discrete means with thin-window coefficients | NOT VERIFIED (both tracks); reconstruction via Lemma 8.1 + Prop 7.1 + a Shiu-type bound PLAUSIBLE (FROM MEMORY; uniformity in d, r unchecked); Z2b's earlier τ4-size estimate withdrawn |
| 3794 (§12) | "By (4) and (4)" | (4.2), (4.3) | NOT VERIFIED as written; claim VERIFIED directly (Z2b) |
| 3798 (§12) | "similar to the proof of (10.)" | a §10 g-integral evaluation; no unique label | NOT VERIFIED as written; claim VERIFIED directly (Z2b) |
| 3912 (§12) | "By (4) and (4)" | (4.2), (4.3) | NOT VERIFIED: the O(L^{−15}) claim was not checked (PLAUSIBLE route) |
| 3961–3962 (§12) | "The proof of (12.11) is similar to that of ." | Lemma 12.1's second case or (12.10)'s proof | NOT VERIFIED: no proof given; o(α) PLAUSIBLE |
| 5732 (§17) | "by Lemma 15.1 (see (15.))" | (15.21) with Lemma 15.1 | NOT VERIFIED (the "+ O" at l.5734 is empty); PLAUSIBLE modulo (B.1) |
| 5781 (§18) | "In view of (15.)" | Lemma 15.1's e1j = e′1j − e″1j (l.4998) | NOT VERIFIED as written; claim VERIFIED directly (bilinearity; Z2b) |
| 6381–6382 (App. B) | "similar to the proof of, … the integral (14)" | "(14)" = the unnumbered display at l.6335–6340; "the proof of" most likely Lemma 5.7 | NOT VERIFIED as written; claim (Lemma 17.1) VERIFIED directly (Z2b) |
| 5591, 5597, 5601 (§17) | κ4 ("varkappa_4"), never defined | ϰ2 (§2.5.4) | CONJECTURED; every statement using it is conditional on it |
| 2643 (§8) | "[T, 1.2.12]" | absent from the bibliography | NOT VERIFIED as written (R1); claim PLAUSIBLE (§2.5.6, REVIEW_Z2 item A2) |
| 3823 (§12) | "(12.7)" | (12.6) or the unnumbered H̃15 display (l.3784–3790) | deduction VERIFIED conditionally on (12.6), (12.8); step NOT VERIFIED, since those rest on "(8.25)/(8.26)" |
| 6311 (App. B) | "similar to the proof of," | the µ = 2 case just above | NOT VERIFIED as written; claim VERIFIED directly (Z2b) |
| 2781 (§8) | c12 = −0.45757 − 0.18179i | not a broken reference: contradiction with (8.21)–(8.22) | if the formulas are right, (8.24) is false and the route fails for every ι (conditional on κ4 = ϰ2); if the table is right, it rests on an unprinted computation (REVIEW_Z2 item A1); outcome label §2.4 |

Z2a's other rows (R2 wrong labels, misprints, slips) are in Z2a §3 and chain.md #23–#39; Z2b's in Z2b §§C–D and
chain.md #40–#55.

### 2.7 The auditor's independent replication (REVIEW_Z2 §1; files `[auditor's tree]/review_wall9/zhang_bb/`)

This satisfies Z2a §6's request that the c12 question be replicated by the auditor (REVIEW_Z2 item A4). It is an AI
review by bb under bb's own identity, not an operator read-back. Files: `c_check.py` (md5
137ca523f351936c8e43cf50cb9e9f3d) → `c_check.txt` (md5 7809506e41e798dee62075be0314b2a4), bb's own code reading f, g and
the b-integrals from the p.49–50 images; `replication_c3_min_derivation.json` (md5 d49980f7007e95e4d5d2b08643a830c3) and
`replication_route_test.json` (md5 09c406bc3f66f1ba095c8b2240b4d1e9), the records of bb's isolated agents (barred from
the tracks' files; formulas read from 130-dpi page images). Numbers (COMPUTED by bb; κ4 = ϰ2, ε's set to 0, where c3
enters):

| quantity | the auditor | the tracks |
|---|---|---|
| c11; c22 | 3.612261601; 1.322149264 | same |
| c12 from (8.21)–(8.22) (tanh-sinh 40 digits; Gauss–Legendre 30 digits) | −0.4574715787 − 0.2013834354i | same |
| c1 from the printed integrals; from the tabulated c11, c12, c22 | 7.05010467; 6.995450408 | 7.050105; 6.995450 |
| Re c3: full (18.1) App. B e″; reduced l.5793; full (18.1) Lemma 15.1 e″ | −6.9909310; −6.9909255; −6.9909982 | −6.990931; −6.990926; −6.990998 (Z2b) |
| Q at the paper's ι: printed c12; tabulated c12 | 0.0553350; 0.00068024 | 0.055335; 0.000680 (Z2a) |
| min over ι of Q: printed c12; tabulated c12 | 0.0249222; 0.00054441 | 0.0249; 0.000555 (Z2b, reduced form) |
| minimum eigenvalue of the full Hermitian form, printed c12 | 0.00388 | 0.00388 (Z2a) |
| K: Y2j at l.5853; Y1j as printed | 2546.84770; 2547.03201 | 2546.848; — |
| Ξ1*/(a𝒫) at the paper's ι | 5.15886588 + 1.21048999i | 5.1588659 + 1.2104900i |
| sup over (u0, ι) of \|Ξ1*\|²/Q (main reading: κ4 = ϰ2, App. B e″, corrected §9 prefactor): printed c12; with Lemma 15.1 e″ in place of App. B's; tabulated c12 | 1037.28 = 0.407 K; 1055.74; 51525.9 = 20.2 K | 1037.3; 1055.7; 51525.9 |
| Re(d′ + d), Prop 2.4 | 5.15887 | 5.158866 |

**The two numbers new to the tracks:**
- **The converse needs the 0.504 → 0.5 prefactor correction.** (2.32) holds on the tabulated c12 only together with the
  corrected §9 prefactor (0.5)(0.498). With the prefactor as printed in (9.5)–(9.6), c2 = 6.9949140 and Q at the paper's
  ι is 0.0085 > 0.001. The tabulated c34 matches only the corrected prefactor, so the author evidently computed with 0.5
  and the 0.504 is a misprint.
- **The Cauchy route closes only once Im c12 > ≈ −0.1860.** Along the straight line from the printed to the tabulated
  c12, the supremum reaches K at c12 ≈ −0.4575487 − 0.1860262i; the printed integrals give Im c12 = −0.2014. With the
  tabulated c12 the margin rests on a near-null direction of the form (smallest eigenvalue 6.9·10⁻⁵), and with the
  prefactor as printed it shrinks to 1.53 K.

Also from the replication: every κ4 reading other than ϰ2 makes the form indefinite (minimum down to −34.6); the
l.5790 identity holds to 9.1·10⁻⁶ only with App. B's e″ (1.75·10⁻⁴ with Lemma 15.1's display); the printed-c12 failure
of the route holds under every variant tried (largest supremum 1055.7 < K). Seven slip readings of bb's own all miss
the tabulated c12 by more than 10⁻². bb notes that the agents' code sat in session scratch (`scratch directory/wfZ3/`); the
JSON records above are what is on disk.

### 2.8 Certificate artefact `pass2/arb/zarb.md` (ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3))

A separate audit artefact by agent Z-ARB: **revision 4**, md5 633f2a42079f36435101026e7fb11027 (886 lines). It is cited
here, not merged. The auditor (bb) RECORDED revision 4 as the version of record in
`[auditor's tree]/review_wall9/REVIEW_ZARB.md` §6 (file md5 288a0eb3c6fe7c365246562a55b57937); that record supersedes
revision 3, which was never of record. It is an AI review by bb under bb's own identity, not an operator read-back
(REVIEW_ZARB §6). **Every statement in this subsection is labelled ARB; recorded by the auditor (REVIEW_ZARB §6, md5
288a0eb3).** Earlier revisions survive in `pass2/arb/`: revision 0 as `zarb_rev0.md` (= `zarb_pre_rev1.md`, md5
4f0ac87e…), revision 1 as `zarb_pre_rev2.md` (7beeec69…), revision 2 as `zarb_pre_rev3.md` (f00387ad…, the version
revisions 3–5 of this memo cited) and revision 3 as `zarb_pre_rev4.md` (31085011…).

zarb.md's labels (its header): **ARB** is "a rigorous python-flint (Arb) enclosure, computed at 256 and 384 bits; the
statement holds at both precisions. Trust class arb, not kernel"; **EXACT** is exact rational arithmetic;
**CONJECTURED-input** means "the statement depends on κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined in the
text)"; **CITED-READ** is taken from Z2a.md, Z2b.md, REVIEW_Z2.md or the first-pass memo; **DRAFT** is Lean-like text,
not built. Every "≥" or "≤" figure is directed; every "=" figure is a ball midpoint rounded to the digits shown. Its
scope sentence (§0): "A ball certifies the arithmetic for ONE reading of the text, not the reading itself. κ₄ = ϰ₂ stays
CONJECTURED. Everything is a limiting constant (o(1) dropped) for the paper's test functions."

Its §0 rows, verbatim from revision 4 (each names its c₂ and e″ readings), with zarb.md's label in brackets:

1. **Row 1.** "**As printed:** c₁₂ from (8.21)–(8.22) (l.2744–2758) = −0.457471578721… − 0.201383435433…i. Its ball
   excludes the tabulated −0.45757 − 0.18179i (l.2781): |c₁₂ − tab| ≥ 0.0195936826, about 2770 times the table's
   tolerance ε/√2. No κ₄, c₂ or e″ is involved." [ARB]
2. **Row 1′.** "**Calibration (same code).** c₁₁, c₂₂ and c₃₃ lie within ε/2 of the table. c₃₄ lies within ε/√2 of the
   table only with the corrected prefactor (0.5)(0.498); with the printed (0.504)(0.498) it misses by ≥ 3.90541·10⁻³."
   [ARB]
3. **Row 2.** "**As printed:** c₁ ≥ 7.050104669792 > 6.9955, using (8.21)–(8.22) and the ι₂ of (2.26). So (8.24) does
   not follow from the printed formulas. No κ₄, c₂ or e″ is involved." [ARB]
4. **Row 3.** "**Re c₃**, with κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined in the text). Re c₃ ≥ −6.990925518
   (l.5793 reduced form), ≥ −6.990930992 (full (18.1), App. B e″) and ≥ −6.990998157 (full (18.1), Lemma 15.1 e″). All
   are > −6.9951, so (18.2) does not follow from the displayed inputs. That still holds after the paper's own
   tolerance: +2ε in l.5793, +ε in (18.1), |ε| < 10⁻⁵. No c₁₂ or c₂ is involved." [ARB, CONJECTURED-input]
5. **Row 4.** "With (8.21)–(8.22) as printed (l.2744–2758), and κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined in
   the text), (2.32) fails for every ι, under either §9 prefactor and all three e″ readings. These are the limiting
   constants, with o(1) dropped, for the paper's test functions." (bb's wording, as recorded verbatim in REVIEW_Z2
   §6.2(d).) "The minimum over ι of Q = c₁ + c₂ + 2Re c₃ is a certified ball in each case (decided > 0.02447 in Arb),
   and each case also has an exact-rational PD box at t = 1/50. **Corrected prefactor (0.5)(0.498), c₂ = 6.9870923:**
   min = 0.0249357 (l.5793 reduced form), 0.0249222 (App. B e″), 0.0244764 (Lemma 15.1 e″). **Printed prefactor
   (0.504)(0.498), c₂ = 6.9949140:** 0.0309946, 0.0309839, 0.0306019. **Tabulated c₃₃ and c₃₄:** 0.0249426, 0.0249291,
   0.0244833." [ARB + EXACT, CONJECTURED-input]
6. **Row 4′.** "**Why it matters.** Under each of the four other κ₄ readings tested (ϰ₁(1), ϰ₃(1), 1, 0), the form is
   certified indefinite. The minimum over ι is < 0 in all 18 cases per reading (both c₁₂ × three c₂ readings × three e″
   readings), and every such minimum lies in [−35.2097, −0.6658]. So positivity of Ξ₁ (Lemma 2.3) fails before (2.32)
   is reached; "unchanged" is the wrong word there. Among the five readings tested only ϰ₂ gives a positive form, and
   κ₄ = ϰ₂ stays CONJECTURED." [ARB]
7. **Row 5a.** "**Converse, corrected prefactor (0.5)(0.498), c₂ = 6.9870923**, tabulated c₁₂, κ4 in (17.4) read as ϰ2
   (CONJECTURED; κ4 is undefined in the text). Min over ι = 0.0005554 (l.5793), 0.0005444 (App. B e″), 0.0004046
   (Lemma 15.1 e″), all < 0.001. Q at the paper's ι = 0.000691, 0.000680, 0.000546." [ARB + EXACT, CONJECTURED-input]
8. **Row 5b.** "**Converse, tabulated c₃₃ and c₃₄**, tabulated c₁₂, κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined
   in the text). Min = 0.0005626, 0.0005516, 0.0004119, all < 0.001." [ARB + EXACT, CONJECTURED-input]
9. **Row 5c.** "**Converse, printed prefactor (0.504)(0.498), c₂ = 6.9949140**, tabulated c₁₂, κ4 in (17.4) read as ϰ2
   (CONJECTURED; κ4 is undefined in the text). Min = 0.0071809 (l.5793), 0.0071727 (App. B e″), 0.0070968 (Lemma 15.1
   e″), all > 0.001. Q at the paper's ι = 0.00851, 0.00850, 0.00837. Boxes at t = 1/1000. **So the converse needs the
   0.504 → 0.5 correction** (or the tabulated c₃₃ and c₃₄)." [ARB + EXACT, CONJECTURED-input]
10. **Row 6a.** "**Misprints that enter the constants (§4.1–4.2).** From Tao's list, only κ₄ and "(15.)" (the e″ split)
    enter, and both are tested in rows 3–5. From the second pass's §8–9 misprints, the (9.5)–(9.6) prefactor is the one
    that changes a conclusion-relevant number, and it is tested both ways. Z2b's exact-W window terms move Re c₃ by
    +3.6·10⁻⁶ (float, CITED-READ; §4.2), below every margin except the one ε-sensitive reading's. The rest do not enter
    the limiting constants." [CITED-READ (which items enter) + ARB (the tests)]
11. **Row 6b.** "**The c₁₂ disc (§3.5)**, κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined in the text). "(2.32)
    fails ∀ι" holds exactly when c₁₂ is in a certified disc. The printed c₁₂ is inside with robustness radius
    ≥ 0.0092176 (l.5793), ≥ 0.0092114 (App. B e″) and ≥ 0.0090241 (Lemma 15.1 e″) under the corrected prefactor;
    ≥ 0.0130193, 0.0130132 and 0.0128195 under the printed prefactor; and ≥ 0.0092218, 0.0092157 and 0.0090283 under the
    tabulated c₃₃ and c₃₄." [ARB, CONJECTURED-input]
12. **Row 6c.** "**The sweep (§4.3)**, κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4 is undefined in the text); two families
    only (Z2a's and Z2b's), 3108 readings, all 9 (c₂, e″) cases. In these families, no reading with one or two
    departures from the printed features gives a positive form with (2.32) holding; the class margin there is
    ≥ 2.021·10⁻⁴. 2–6 readings with 3–6 simultaneous departures do give one. The nearest of them to the table is
    ≥ 0.0156330 away under the corrected or tabulated c₂, but only ≥ 0.0030769 under the printed prefactor. 2917–2918
    readings make the form indefinite. Over all 3108, the nearest reading to the table is ≥ 0.0024462 away." [ARB (256
    and 384 bits), CONJECTURED-input]
13. **Row 6d.** "**The full line through the printed and tabulated c₁₂ (§4.4)**, κ4 in (17.4) read as ϰ2 (CONJECTURED; κ4
    is undefined in the text). Under the corrected prefactor and the l.5793 reading, the set where 0 < min Q < 0.001 is
    exactly two open s-windows. They contain the closed intervals s ∈ [0.991735975, 1.010218783], i.e. Im c₁₂ ∈
    [−0.1819519, −0.1815898], which contains the table; and s ∈ [−0.832047098, −0.813564290], i.e. Im c₁₂ ∈
    [−0.2176860, −0.2173240]. These endpoints are directed inner endpoints, and the windows themselves are only slightly
    larger. The other readings are in §4.4." [ARB (256 and 384 bits), CONJECTURED-input]
14. **Row 6e.** "**The auditor's work (REVIEW_Z2 §1 items 3 and 5).** About 8.6 million of about 11.2 million variants
    keep c₁₁ and c₂₂ within 10⁻⁵, and none of THOSE comes within 10⁻⁵ of the table. On the same line, with κ4 in (17.4)
    read as ϰ2 (CONJECTURED; κ4 is undefined in the text), App. B e″ and the corrected prefactor, the Cauchy-route test
    (sup |Ξ₁*|²/Q = K) crosses at Im c₁₂ ≈ −0.1860; that is a different test from min Q." [CITED-READ,
    CONJECTURED-input]
15. **Row 7.** "**DRAFT kernel statements and emitter-format certificate inputs.** The certificate inputs cover 13 PD
    boxes; every box has margin_X ≥ 1.8·10⁻⁶ against w·S_X ≤ 8·10⁻¹². The unpatched, fixed Telperion emitter (branch
    telperion/gram-inertia-exact, HEAD asserted 90c8be84c) reproduces every one exactly. The DRAFT text gives statement A
    for one box (posIndex = 8; PD needs a flagged linking lemma) and B for one witness. The 9×9 diag(G, −1) form needs an
    unproved linking lemma. Nothing is built." [DRAFT]

**The one ε-sensitive reading (zarb.md §4.3 and §8, verbatim in substance).** One 6-departure sweep reading (F1:
b₂₁ = f₇(z+0.004)g₆(z+0.004), b₁₂ = f₆(z−0.004)g₇(z+0.004), range 0.496, prefactor 0.504², b₁₂ + b₂₁) is classed
"min Q > 0.001" under the printed prefactor with the l.5793 and App. B e″ forms, with a margin below the ε budget
(2.43·10⁻⁵ and 6.7·10⁻⁶); "Its class is not ε-robust." Under Lemma 15.1's e″ the same reading is one of the six
(2.32)-holding readings, with margin ≥ 8.78·10⁻⁵. Every corrected-prefactor reading has margin ≥ 6.86·10⁻⁵, above that
budget.

**The table's own tolerances (zarb.md §8, verbatim).** "Readings that use tabulated values also inherit those values'
tolerances: c₃₃ ± ε/2 and c₃₄ ± ε/√2 (the "tabulated c₃₃, c₃₄" c₂ reading), and the tabulated c₁₂ ± ε/√2 (rows 5a–5c).
That is about 3·10⁻⁵ in Q at the paper's ι. For rows 5a–5c this is far below the margins (≥ 4.0·10⁻⁴). For the
tabulated-c₂ sweep classes, the combined budget (about 7·10⁻⁵) is comparable to the smallest class margin (7.305·10⁻⁵),
so those classes are only marginally ε-robust."

**What zarb.md §8 says is not established**, in short: which of l.2744–2758 and l.2781 is in error; κ₄ = ϰ₂ (rows 3, 4,
5a–5c, 6b–6d and 6e are conditional on it); readings outside the two tested families; the auditor's route crossing,
Z2a §2.7's rescue test and Z2b's exact-W terms (not certified there); a second route for the c₃ integrals; and the
DRAFT statements, which are not built. Revision 4's own change log says no certified conclusion changed from revision 3
and no script was re-run except `zarb_draft_lean.py`.

zarb.md also reports that all 15 of the auditor's replicated numbers agree with its balls to the auditor's printed
precision (§3.6), and a Telperion tooling finding (`sympy.nsimplify` applied to exact rationals; fixed by the lead on the
local branch telperion/gram-inertia-exact; the PR is the user's call). Its governance sentence: the artefact stays in
`wall9/Z/pass2/arb/`, not in the missions registry or Arda's lean_libs; any kernel check would be built in a scratch
island there and only on the user's word; nothing leaves the team's files without the user's word, and telling the
author first is the user's decision; the auditor reviews it before any gate states it, which REVIEW_ZARB §6 has now
done. Per that record, the certificates are of a printed-formula inconsistency; they do not refute Theorem 1, and they
do not say which of l.2744–2758 and l.2781 is in error. Nothing in §2.8 changes the outcome label of §2.4, which rests
on REVIEW_Z2.

## 3. The Siegel-first map (bb Z3): the claimed theorem against the KT53(b) list

Framework: R §4.3 and KT53(b) (R §7), S §4 (KT-S1). The claim, if correct: for every real primitive χ mod D,
L(1,χ) ≥ c1 L^{−2022} and no real zero in (1 − c2L^{−2024}, 1), effectively. It does NOT claim "no Siegel zero" in the
Landau–Page sense (1 − β ≥ c/log D): it bounds the quality E of a Siegel zero β = 1 − 1/(E log D) by E ≤ L^{2023}/c2
(Bondarenko–Heap's normalisation, W §2). Zhang himself says (1.1), i.e. ≫ 1/log D, is out of reach of the method
(l.101–102).

| literature item (R §4.3 labels) | relation to Theorem 1/2 | label |
|---|---|---|
| Siegel 1935, L(1,χ) ≫_ε D^{−ε} ineffective | SUPERSEDED in effectivity, NOT in size: (log D)^{−2022} ≫ D^{−ε} for every ε only for D beyond an ineffective threshold; the theorem gives the first effective bound of power-of-log type, which is exactly what Siegel cannot give (the paper's l.64–71) | PROVED (comparison of statements) |
| Landau–Page (at most one real simple zero in σ > 1 − c/log q, χ quadratic) | UNTOUCHED: the paper uses it (l.51–52: "at most one real and simple zero") and Lemma 5.5's uniqueness under (A); Theorem 2 lives inside the Landau–Page region and narrows the window for the one allowed zero to (1 − c2L^{−2024}, 1) ∌ β | PROVED (comparison) |
| Deuring–Heilbronn, BGTZ 2410.06082 Cor. 1.1 explicit | NOT VOIDED: BGTZ's hypothesis β1 > 1 − 1/(10 log q) stays possible for 1 − β1 ≥ c2L^{−2024}; the repulsion log(c4/((1−β1)·…)) is then bounded by ≈ 2024 log L. CONSUMED as an input: Lemmas 5.5–5.6 are "weaker forms of the Deuring–Heilbronn Phenomenon" (l.1426) applied under (A) with 1 − ρ̃ ≤ L^{−2022}, giving the zero-free regions that kill every non-χ twist's prime sum at p ~ exp(L^9). The theorem is a repulsion-to-contradiction argument: KT-S1 outcome (γ) feeding (β) | PROVED (comparison); the repulsion orders COMPUTED in chain.md #12 |
| Goldfeld–Gross–Zagier, h(−d) ≫ (log d)^{1−ε} effective | SUPERSEDED in size: with h(D) = (w√\|D\|/2π)L(1,χ_D) (D < 0; constant FROM MEMORY), Theorem 1 gives h(−D) ≫ √D (log D)^{−2022} effectively, Siegel's exponent 1/2 made effective; GGZ would remain the only PROVED effective bound until the claim is refereed | PROVED (comparison) |
| Granville–Stark 2000, uniform abc ⇒ no Siegel zeros for odd χ (i.e. (1.1)) | INCOMPARABLE: GS reach exponent −1 (and hence no Siegel zero in the Landau–Page sense) but conditionally and for odd χ only; Zhang claims −2022 unconditionally for all real primitive χ. The paper cites GS (l.82–84) | PROVED (comparison) |
| Iwaniec–Sarnak 2000, "any improvement of 50% is intimately connected to Landau–Siegel zeros" (CITED-ABS) | OUTPUT-TYPE DELIVERED WITHOUT THE HYPOTHESIS: IS tie a power-of-log lower bound for L(1,χ) to beating 50% non-vanishing of L(1/2, f); Zhang claims the lower bound directly, citing [15] IS as a source of the idea (l.208–209: "the paper [15] exhibits a relationship between the lower bound for L(1,χ) and the non-vanishing of central values of a family of automorphic L-functions"). The 50% problem itself is untouched | CITED-ABS for IS; PROVED (comparison) |
| Conrey–Iwaniec 2002, Thm 1.2: CI's gap hypothesis (1.22) ⇒ L(1,χ) ≫ (log q)^{−90} effective; Prop 10.1 window log T ≥ (log q)^{A+6} | SAME MECHANISM, DIFFERENT CONTRADICTION, WEAKER OUTPUT: Zhang's §§3–4 are CI's Prop 10.1 chain (S1–S5 of S §1) for the family ψ mod p, with log p = L^9 playing CI's log T (A = 3 in CI's window); CI need ζ's own small gaps to contradict the rigidity, Zhang replaces that unproved input by positivity (Lemma 2.3) plus unconditional mean values over the family, at the price 2022 ≫ 90. If Zhang is right, CI Thm 1.2's hypothesis (1.22) REMAINS OPEN (it is a statement about ζ's gaps that nothing in Zhang touches) and its conclusion (log q)^{−90} is NOT implied (stronger exponent). Bondarenko–Heap's "RH + strong Siegel sequence ⇒ μ < 0.4733" (W §2) becomes vacuous only for sequences of quality E > L^{2023}: those are what Zhang excludes | CITED-READ (CI via W §2, S §1); PROVED (comparison) |
| verified ranges (Platt 2016, Watkins 2004, Lu–Zaman–Zhao 2026, Platt–Trudgian) | CONSISTENT and VACUOUS there: LZZ give L(σ,χ) ≠ 0 for σ ≥ 1 − 1/(5 log q), q ≤ 10^{10}, far wider than c2L^{−2024}; Theorem 2 predicts no off-line zero and removes no on-line one (KT53(ii)): it is a statement about D beyond any computed range, and its c1, c2 are "effectively computable" but not computed | CITED-READ (R §4.3 table) |

**What it would imply for the team's objects (KT53(b), S §4).** A mechanism M proving "no off-line zeros" for every
quadratic ζ_K must exhibit the step excluding a real zero in (1 − c/log|D|, 1). Zhang's theorem, if correct, is such a
step only for zeros of quality beyond L^{2023}; it does not supply KT53(b)'s "no Siegel zero" for a P*-mechanism, and
no P*-mechanism of the team's uses anything like it: the team's mechanisms have one object and one scale (W §5), Zhang's
has the twist family ψ mod p (a second conductor p ~ exp(L^9) and, through χψ, the product Dp) and the FE of every
twist. The theorem is therefore consistent with the wall map, and it sharpens one line of it: **the only known
effective exclusion of power-of-log Siegel zeros, proved (CI, conditional) or claimed (Zhang, unrefereed), uses two
scales and the full twist family, and runs in the repulsion direction (a Siegel zero makes the twisted zeros rigid;
the contradiction is with mean values, CI's with ζ's own gaps).** For the brick (synthesis §2): Zhang's inputs are
ℕ-support with its Poisson phase ((7.8): e(lk̄/p) → e(−lp̄/k)), integrality (ν ≥ 0, ν(n) = 1 on n | D), and the FE
with conductor; the fakes' real zeros (BZ-real, BDR-deletion, INFL) each lack a named one of these (§4).

## 4. KT-Z1 (provisional; number by the Riemann researcher at closure), in the style of R §7

*Scope.* Any claimed theorem T of the form "L(1,χ) ≥ f(D) effectively for all real primitive χ mod D" or "no real zero
of L(s,χ) in (1 − g(D), 1)", in particular Zhang's Theorem 1/2 and any revision of it, and any P*-mechanism whose
Siegel-excluding step (KT53(b) step 4) is of this form.

*Protocol.*
1. **Declare the output** in KT-S1's vocabulary: (β) with f, g explicit, effective constants named; say whether
   g(D) ≥ c/log D (Landau–Page strength: "no Siegel zero") or only a quality bound (Zhang: E ≤ L^{2023}/c2). Check
   against the KT53(b) list as in §3 (Siegel / Landau–Page / BGTZ / GGZ / GS / IS / CI / verified ranges).
2. **Name the step at which the exceptional character's structure enters**: real (χ(p) ∈ {−1, 0, 1}), primitive mod D
   (χ(d) = 0 for 1 < d | D; conductor in the FE), L(1,χ) as a size (never as a class number unless the step says so),
   a real zero ρ̃ and its repulsion. For Zhang: Lemma 3.1 (real: φ_p by cases), Lemma 5.7 (primitive: ν(n) = 1 on
   n | D), l.903 (χψ primitive mod Dp: the conductor of the twist product), Lemmas 5.5–5.6 (ρ̃, Deuring–Heilbronn),
   Lemma 5.8 (L′(1,χ) as effective residue).
3. **Name the Siegel-excluding step(s)**, i.e. the steps that are NOT "L(1,χ) small ⇒ lacunary / few small primes /
   few integers" (inadmissible alone: S Lemma S1, KT-S1 step 3). For Zhang: (i) the twist family Ψ and the large
   sieve over it (l.219–225, Lemma 3.3: characters mod p acting on ℕ-support); (ii) the approximate FE of every
   twist product (Lemma 4.4: FE, conductor Dp²); (iii) the root-number Rouché (Lemmas 4.5–4.7) and the reality of
   M on the line (Lemma 2.3: positivity from the FE); (iv) the Gauss-sum / reciprocity evaluation of the means (Prop
   7.1, (7.7)–(7.8): ℕ-support with Poisson phase); (v) Theorem 1 ⇒ Theorem 2 (L′ ≪ log² D: growth at s = 1 of
   conductor type).
4. **Run (ii)–(v) on the three synthetic objects with a real zero** (S §2.1: BZ-real(β), BDR-deletion(α), INFL) and
   record the first named clause at which each fails:
   - **BZ-real(β)** (random real support, simple real zero at β, no FE, no critical line): step (i) is undefined, there
     being no multiplicative characters on a random real support, so Ψ cannot be formed: FAIL at l.219–225 / Lemma
     3.3, clause "characters mod q / ℕ-support". (Lemma 3.1's analogue holds: S §3's A = (1−β)g(β); inadmissible.)
   - **BDR-deletion(α)** (ℕ-support, 0/1 multiplicities, ζ_{P′} = ζ·R with R = ∏_{p∈S}(1 − p^{−s}), real zero at α ∈
     (0.72, 1)): step (i) goes through (twists ζ_{P′}(s,ψ) = L(s,ψ)·∏_S(1 − ψ(p)p^{−s}) exist, the large sieve applies
     to the 0/1 coefficients), and Lemma 3.1's analogue goes through relative to a free scale (set L := A^{−1/2022};
     then Σ_{n≤P²} ν_{P′}(n)²/n = Σ ν_{P′}/n ≈ A log P² ≈ 2L^{−2013}); FAIL at step (ii), Lemma 4.4: the relative factor
     R_ψ has no functional equation and no continuation left of Re s = α > 1/2 (BDR Rem. 5.2; S §2.1: branch point at
     α, and at 3α − 2 for α > 5/6), so Z̃(s,ψ), the window Ω at Re s = 1/2 and Prop 2.2 are undefined: clause "FE /
     no other singularity in the strip". Consistent with S §2.2 (the CI chain dies at S4 on BDR-deletion) and with
     the fact that BDR-deletion's on-line zeros are ζ's, never a root-number progression (S5 FALSE there).
   - **INFL** (BZ-real(0.95) plus uniform prime density on (1, e]; residue 12.1; real zero at 0.95; C_θ ≥ 675): the
     hypothesis (A) is false (the residue is not small), so the reductio never starts; the Siegel-excluding content
     that INFL refutes is step (v): Theorem 1 ⇒ Theorem 2 needs L′(σ,χ) ≪ log² D on [β, 1] (conductor growth), and
     INFL has g′ of size 294 against 0.96 for BZ-real (S §3): FAIL at l.92–97, clause "growth at s = 1 of conductor
     type". (Step (i) also fails as for BZ-real.)
5. **Record.** PASS as a candidate Siegel-zero mechanism iff steps 2–3 are named and step 4 fails on each object at
   a named admissible clause; PASS says nothing about correctness, which is the referees' question (§2). FAIL if the
   only Siegel content is Lemma 3.1-type lacunarity, or if the output is outcome (α) (insensitive to ρ̃).

*Result for arXiv:2211.02515v1.* PASS as a candidate (steps named above; each synthetic object fails at a named
clause). The correctness question is NOT touched by KT-Z1: the located gap (l.2744–2758 against l.2781, §2.4–§2.5)
and the located error at l.5795 are downstream of every step the test examines.

*Calibration.* (i) Conrey–Iwaniec Prop. 10.1: outcome (δ), PASS at clause FE on BDR-deletion (S §4 calibration (i)).
(ii) D-arith over ℕ-support (synthesis §3.1, KT58): outcome (β) with no step: FAIL. (iii) Any proposal whose Siegel
content is "L(1,χ) small ⇒ χ ≈ μ on small primes": FAIL (S Lemma S1). (iv) Zhang v1: PASS as above.

*Kills no theorem.* Everything in the KT53(b) list is a theorem and sits in step 1. KT-Z1 kills only the claim that a
Siegel-zero statement has been EXCLUDED by a mechanism whose named steps survive the synthetic objects; it does not
kill, and cannot certify, Zhang's claim.

## 5. Coverage, and what is not established

### 5.1 Coverage of the paper, all passes combined (first pass §2.1 and SOURCES.md; Z2a §1.1; Z2b §J)

Lines are of the text extraction (md5 d80a0a5f…). "LINE BY LINE" is the tracks' term; the first pass recorded "in full".

| part | lines | READ LINE BY LINE (or in full) by | AT NAMED PLACES by | NOT READ by |
|---|---|---|---|---|
| §1 Introduction | 49–108 | first pass (in full) | Z2b (51–57, 86–102) | Z2a |
| §2 Notation and outline | 109–550 | first pass (in full; p.9 image); Z2a, Z2b (context) | — | — |
| §3 The set Ψ1 | 551–774 | first pass (in full) | — | Z2a, Z2b |
| §4 Zeros in Ω | 775–1177 | first pass (in full) | Z2a (855–905, 1170–1177); Z2b (776–967, 1160–1177) | — |
| §5 Analytic lemmas | 1178–1526 | first pass; Z2a (context); Z2b | — | — |
| §6 Approximate formula | 1527–1653 | first pass; Z2a (context); Z2b | — | — |
| §7 to (7.8) | 1654–1888 | first pass; Z2a (context) | Z2b (1654–1768) | — |
| §7 after (7.8) | 1889–2262 | Z2a | Z2b (1925–2030, label grep) | — |
| §8 | 2263–2788 | Z2a; Z2b (calibration) | first pass (Lemma 8.1, end) | — |
| §9 | 2789–2896 | Z2a; Z2b (calibration) | first pass (end) | — |
| §10 | 2897–3493 | Z2a | first pass (start, end); Z2b (2895–2935, label grep) | — |
| §11 | 3494–3705 | Z2a; Z2b | first pass (start, broken-reference lines) | — |
| §§12–14 | 3706–4550 | Z2b | first pass (broken-reference lines) | Z2a |
| §15 | 4551–5104 | Z2b | Z2a (4640–4950, 5020–5075) | — |
| §16 | 5105–5529 | Z2b | Z2a (5140–5160, 5280–5400, 5466–5500) | — |
| §17 | 5530–5771 | Z2b | first pass (κ4 lines) | Z2a |
| §18 | 5772–5873 | first pass (in full); Z2b | Z2a (5796–5873) | — |
| Appendix A | 5874–6171 | Z2a (whole appendix) | first pass (to (A.3)); Z2b (5874–5878) | — |
| Appendix B | 6172–6396 | Z2b | first pass (grep, l.6381–6382) | Z2a |
| References | 6397–6462 | Z2b | first pass; Z2a (grep for [T], [13], [15]) | — |

**Summary.** Every part of the text from §1 through the references (l.49–6462) has now been read line by line or in full
by at least one pass. The front matter (l.1–48) and the address (l.6463–6472) are in no record. "Read" is not
"verified": the statuses are in §2.4 and chain.md.

### 5.2 What is not established

- **Which of l.2744–2758 and l.2781 is in error.** The printed formulas are what the paper's lemmas give (two
  re-derivations); the table is not derivable from anything printed (459 readings by the tracks and 7 by the auditor; of
  about 11.2 million variants evaluated by the auditor's derivation agent, the ≈ 8.6 million that keep c11 and c22
  within 10⁻⁵ include none within 10⁻⁵ of the table). The author's unprinted computation is unknown. Not a refutation of
  Theorem 1, and not a statement that (2.32) is false.
- **The route test** (§2.5.3) covers only the paper's test functions and its Cauchy route, with o(1) dropped and
  κ4 = ϰ2 CONJECTURED. Other test functions, other P_i, or a non-Cauchy treatment of Ξ2* are not excluded.
- **κ4 = ϰ2 is CONJECTURED.** Every c3 value and every Q value in this memo is conditional on it.
- **Lemmas 5.5–5.6** have no proof or citation in the text; their supply from BGTZ and classical results is PLAUSIBLE
  (parts FROM MEMORY), not re-derived in full.
- **The (8.25)/(8.26) steps** ((11.5), E2, (12.6), (12.8)) are NOT VERIFIED; the Shiu-type reconstruction is a sketch,
  its uniformity in d and r unchecked.
- **(8.11)**: uniformity of the O(log L) error in x < P not shown and not checked by anyone (REVIEW_Z2 item A2).
- **The ζ zero-free region** at σ = 1 − 1/L, |t| ≤ D is PLAUSIBLE (FROM MEMORY).
- **Lemmas 15.3 and 16.2**: their downstream values are HEURISTIC repair sketches; the 2-adic case of 16.2 is not
  checked.
- **Not reconstructed:** (12.11); the l.3912 claim; the l.5732 step; the "detailed analysis" of l.5594; Prop 14.1's
  non-main characters and (13.11) (sketches in the paper); (2.33)'s "minor contribution" (not computed).
- **The certificate artefact** (§2.8) is ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3); its DRAFT kernel
  statements are not built.
- **Sources outside the paper:** no Mathstodon or later statement by Tao was found; MathOverflow 434583 and the Nature
  news item were not accessible; the Zhihu original of Zhang's 2024 remark was not accessed (press copy only).
- **§3:** the class-number constant (GGZ row) is FROM MEMORY; the IS row is CITED-ABS; every "comparison" in §3 is a
  comparison of statements, not a derivation, and every row is conditional on correctness.
- No new mathematics; no mechanism; the wall is where WALL-7/8 left it.

## 6. Files and reproduce

**First pass.** `out/chain.md` (the table); `SOURCES.md`; `out/zhang_2211.02515v1.pdf/.txt`, `out/page-009..011.png`;
`out/abs_2211.02515.html`, `out/crossref_query.json`, `out/openalex_work.json`, `out/openalex_citing.json`,
`out/s2_citations.json`, `out/zbmath_900551194.json`; `out/cite_{2303.08093,2311.12470,2401.11139,2307.05594}.{pdf,txt}`;
`out/c1c2_check.py` → `out/c1c2_check.txt` (`python3 out/c1c2_check.py`). Reproduce the text: `pdftotext -layout
out/zhang_2211.02515v1.pdf`; line numbers are of that output on this machine (poppler, macOS).

**Second pass (read only in revision 3; not edited).** `pass2/Z2a.md` (md5 148442f84e97b864770128d2c2c3daca) and its
scripts and outputs in `pass2/out/` (Z2a §7: `b_integrals.*`, `Z2a_c12_variants.*`, `c12_probe.*`, `c12_slips.*`,
`impact_232.*`, `d_check.*`, `lemma11_1.*`, `appA_local.*`, `Z2a_rescue.*`, `Z2a_rescue_full.*`, `Z2a_kappa4_quad.*`,
page images); `pass2/Z2b.md` (md5 eed86a6ed311f3846cc3d16f00359e21) and its files in `pass2/out/` (Z2b §H: `c3_check.*`,
`c3_optim.*`, `xcheck_numpy.py`, `c12_variants.*`, `kappa4_eig.*`, `precision_check.*`, `img/`).

**Auditor.** `[auditor's tree]/review_wall9/REVIEW_Z2.md` (current md5 45743daf5a2ced5df3bbb979e8e6586e; revision 3 applied
the 9e01783b… version, revision 4 the 7ed761e0… version, revision 5 this one); replication in
`[auditor's tree]/review_wall9/zhang_bb/`: `c_check.py` (md5 137ca523f351936c8e43cf50cb9e9f3d), `c_check.txt` (md5
7809506e41e798dee62075be0314b2a4), `replication_c3_min_derivation.json` (md5 d49980f7007e95e4d5d2b08643a830c3),
`replication_route_test.json` (md5 09c406bc3f66f1ba095c8b2240b4d1e9).

**Certificate artefact (ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3); not edited).** `pass2/arb/zarb.md`
revision 4 (md5 633f2a42079f36435101026e7fb11027) and the files listed in its §9; revisions 0–3 survive as
`zarb_rev0.md` (= `zarb_pre_rev1.md`), `zarb_pre_rev2.md`, `zarb_pre_rev3.md` and `zarb_pre_rev4.md`. The auditor's
record: `[auditor's tree]/review_wall9/REVIEW_ZARB.md` (md5 288a0eb3c6fe7c365246562a55b57937), §6.

**Pre-edit copies.** `out/landau_siegel_audit_pre_bbnits.md` (md5 145d070cfb8b8619264ccbde927725d2),
`out/chain_pre_bbnits.md` (md5 de002c0102cffeac070e2a5b86dd5db8), `out/landau_siegel_audit_pre_zn6.md`
(md5 818370ee453de47294525465fcebf947, before revision 2), `out/landau_siegel_audit_pre_pass2.md`
(md5 b3577c133703e58cd2b2057e764d97e5, before revision 3), `out/chain_pre_pass2.md`
(md5 8872f503443e40051d424a7c26713e47, chain.md before revision 3), `out/landau_siegel_audit_pre_rev4.md`
(md5 644713e48a3a55b61fcdfd8038192b16, before revision 4), `out/chain_pre_rev4.md` (md5
bd8263e2c29cf0873d0a119ddb674f04, chain.md before revision 4), `out/landau_siegel_audit_pre_rev5.md` (md5
6cd382bad78e5f4d0425286630f37586, before revision 5), `out/chain_pre_rev5.md` (md5 c955fd3e39b67d4b8ad8a49b13e5537a,
chain.md before revision 5).

## 7. Revision 1 (2026-10-15): bb's review REVIEW_Z.md applied (PASS as an audit; nits Z-N1..N5)

Historical record of revision 1. Its outcome ("gap not located within scope") is superseded by revision 3's label
(§2.4, §8); its Lemma 5.5–5.6 wording by "no proof or citation anywhere in the text" (§2.2).

- **Z-N1 (applied, §0 item 3, §2.2, §2.4, §5, chain.md #12).** "Stated without proof or citation" softened to "no proof
  or citation at the statements (l.1426–1446); none located in the parts read; Appendix B unread". bb confirmed the
  statements at l.1426–1446 and that Lemma 5.7 follows at l.1446 with no proof text between.
- **Z-N2 (applied, §2.1 item 2, chain.md #5).** The paper quotes the weakest exceptional count, O(𝒫L^{−739}), for all
  three of Lemmas 3.4–3.6; bb's recomputation gives L^{−740} / L^{−739} / L^{−739}, agreeing with chain.md #5, and
  reproduces the (7.3)–(7.5) margin: 112.5 + 9 − 19.25 − 184.75 = −5.5.
- **Z-N3, Z-N4, Z-N5 (confirmed, no text change).** The class-number formula in §3's GGZ row stays FROM MEMORY
  (standard; "Siegel's exponent 1/2 made effective" is the reading bb endorses); the secondary press items of §1.3 stay
  labelled secondary and out of the gate's status line (§0 item 6); chain.md #0's L′ ≪ log² D stays FROM MEMORY
  (standard: partial summation with Pólya–Vinogradov).
- **Dated note (bb, 2026-10-15).** bb's independent hand recomputation from the paper's formulas (l.2767, l.2878) and
  tabulated values: c1 = 3.61226 − 0.36382 + 3.74700 = 6.99544 and c2 = 3.93404 + 4.03857 − 0.98552 = 6.98709, against the
  script's 6.995450 and 6.987102 (`out/c1c2_check.txt`): c1 clears its bound 6.9955 by 5·10^{−5} (worst case with the
  stated ±10^{−5} inputs 6.995493, still below), c2 by 0.0084. bb records the unverifiable core as exactly l.5781–5796
  (Re c3 < −6.9951 at l.5794–5797, "Direct calculation shows", with no displayed inputs). Verdict of record: PASS as an
  audit; "gap not located within scope" accepted; the audit neither endorses nor refutes.

## 8. Revision 3 (2026-10-15): the second pass merged, with the auditor's review REVIEW_Z2.md applied

Pre-edit copy `out/landau_siegel_audit_pre_pass2.md` (md5 b3577c133703e58cd2b2057e764d97e5). Sources: Z2a.md revision 3
(md5 148442f84e97b864770128d2c2c3daca), Z2b.md revision 3 (md5 eed86a6ed311f3846cc3d16f00359e21), REVIEW_Z2.md (md5
9e01783b4b9b43c0e25c181cecfc9f37); zarb.md revision 2 (md5 f00387adf4d5ea0d8ab2b2f96234983e; now `zarb_pre_rev3.md`)
cited, not merged. The audit's outcome changes from "gap not located within scope" to the auditor's label. Nothing was
sent outside the team.

- **Header.** Lineage entry for revision 3; files line; the ARB label added to the label list.
- **§0 item 3.** Rewritten: the outcome label verbatim; the c12 contradiction; the conditional route-test consequence;
  (18.2) as a located ERROR at l.5795, repairable with the prefactor correction, not a gap by itself; the correction
  that c3's inputs are displayed; the weakest links; Tao's list; the ARB artefact. **§0 item 4:** one sentence added
  (the map is conditional on correctness). **§0 item 6:** the audit line now carries the label, the (18.2) ruling, the
  weakest links and the governance sentence.
- **§2.1.** Heading points to §5's coverage; item 5's last sentences and item 6 rewritten (revisions 0–2's "never
  displayed" marked SUPERSEDED).
- **§2.2.** The three hazards updated from Z2a §4 and Z2b §F; Lemmas 5.5–5.6 now "no proof or citation anywhere in the
  text" (exhaustive grep).
- **§2.3.** First-pass list kept; second-pass defects with content added.
- **§2.4.** Rewritten: the label verbatim; the merged step statuses, each VERIFIED status carrying its weakest input.
- **§§2.5–2.8.** New: the second pass (c12, c3 and (18.2), route test, κ4, Lemmas 5.5–5.6, other statuses); the merged
  broken-references table; the auditor's replication; the certificate artefact.
- **§4.** The result paragraph points to the located gap instead of "the unverified core".
- **§5.** Rewritten as a combined coverage table (§5.1) and the not-established list (§5.2).
- **§6.** Second-pass, auditor, certificate and pre-edit files added.
- **chain.md.** Revised with rows #23–#55 merged (Z2a #23–#39, Z2b #40–#55); first-pass rows superseded by them carry a
  "Rev 3" note; pre-edit copy `out/chain_pre_pass2.md`.

**The auditor's rulings, where applied.**
- **Outcome label** (REVIEW_Z2 §2): verbatim in §0 items 3 and 6, §2.4, chain.md's header and chain.md #30; §2.6's
  l.2781 row and chain.md #51 point to it.
- **Weakest-link status-line rule** (§3 item 1): §0 item 3, §0 item 6, §2.4, §2.5.6, chain.md #24, #25, #27, #29, #30,
  #32, #33, #41, #44–#46.
- **(8.25)/(8.26) NOT VERIFIED** (§3 item 2): §2.4, §2.6, chain.md #35, #36, #40.
- **κ4 = ϰ2 CONJECTURED** (§3 item 3): §2.5.4, chain.md #47.
- **Two-part form for Tao's-list steps** (§3 item 4): §2.6, chain.md #34, #40, #48, #54, #55.
- **(18.2) a located ERROR at l.5795, repairable with the prefactor correction, not a gap by itself** (§2): §0, §2.4,
  §2.5.2, chain.md #49, #50.
- **A1** (l.2781 row stated conditionally): §2.5.1, §2.6, chain.md #30.
- **A2** ((8.11) PLAUSIBLE, uniformity not shown): §2.4, §2.5.6, §2.6, chain.md #29.
- **A3** ((7.11)–(7.15) and Lemma 8.4 status lines): §2.4, §2.5.6, chain.md #24, #27.
- **A4** (cite the auditor's replication, with the two new numbers): §2.7, chain.md #39, #50.
- **B1** (two-part status form in the merged broken-references table): §2.6.
- **B2** (the merged outcome points to the label; Z2b's scoped "not located" kept): §2.4, chain.md header.

### Revision 4 (2026-10-15): REVIEW_Z2 §6 applied

Pre-edit copies `out/landau_siegel_audit_pre_rev4.md` (md5 644713e48a3a55b61fcdfd8038192b16) and `out/chain_pre_rev4.md`
(md5 bd8263e2c29cf0873d0a119ddb674f04). Source: REVIEW_Z2.md §6, md5 7ed761e0d11d57b6c3343477ba595ead. The outcome
label is unchanged. Nothing was sent outside the team.

- **M1** ((8.11) PLAUSIBLE carried to what builds on it): §0 items 3 and 6, §2.4, §2.5.1, §2.5.6 (§9, Prop 2.4);
  chain.md #29, #30, #31, #33, #42. In §2.4 and §2.5.6 each recomputation is stated as unconditional and each
  derivation carries the condition, as chain.md #31 does.
- **M2** (#31 and #42 inherit #27's conditions): chain.md #31, #42; memo §2.4 and §2.5.6 (§9).
- **M3** (Lemma 5.6 moved from FALSE AS STATED to CONJECTURED statement misprint): §2.4.
- **M4** (ARB pending marking): §2.3.
- **M5** (the ≈ 8.6 million of ≈ 11.2 million variants): chain.md #51; memo §2.8 item 6, §0 item 3, §5.2.
- **(d)** (the κ4 sentence cited to REVIEW_Z2 §6.2): §2.8 item 4.
- **(f)**: the §3 Goldfeld–Gross–Zagier row's column fixed; "(one screen)" dropped from §0's heading.
- **§6.3 nits:** −35.21 (Z2a, Z2b; −34.6 by the auditor's agents) in §2.5.4; Z2a's two out-of-scope items in §2.3;
  (2.33)'s "minor contribution" PLAUSIBLE in §2.4; "from §1 through the references (l.49–6462)" in §5.1; the route
  test's main reading in §2.7; the "(12.7)" target stated the same way in §2.6 and chain.md #40; chain.md #21
  ("statused"), #24, #25 (re-routed Lemmas 5.3/5.4, PLAUSIBLE; |τ| ≤ r^{1/2} FROM MEMORY), #39 ("along the straight
  line"), #40 (Lemma 11.2's PLAUSIBLE FE; the same addition to #43 was withdrawn in revision 5, REVIEW_Z2 §7.1 B2), and
  the κ4 condition on Re c3 in chain.md §D.

### Revision 5 (2026-10-16): REVIEW_Z2 §7 applied

Pre-edit copies `out/landau_siegel_audit_pre_rev5.md` (md5 6cd382bad78e5f4d0425286630f37586) and `out/chain_pre_rev5.md`
(md5 c955fd3e39b67d4b8ad8a49b13e5537a). Source: REVIEW_Z2.md §7, md5 45743daf5a2ced5df3bbb979e8e6586e. The outcome
label is unchanged; §2.8 is unchanged. Nothing was sent outside the team.

- **B1:** chain.md #33 now states the Prop 2.4 recomputation as unconditional and puts the conditions on the derivation,
  as #31 does and as the memo's §2.4 and §2.5.6 already did.
- **B2:** chain.md #43 no longer names Lemma 11.2, which §13 does not use; it carries Lemma 6.1's PLAUSIBLE approximate
  formula (#15) and, through Lemma 4.8, Lemma 4.4's PLAUSIBLE contour shifts (#7). #40's Lemma 11.2 note stays (l.3781).
  The revision-4 log line above records the withdrawal.
- **§7.2 nits:** the PLAUSIBLE 1/L ≪ L added to Prop 2.4's derivation condition (§2.4, §2.5.6) and to chain.md #32, #33,
  #41; chain.md #42 now reads "e2* COMPUTED, unconditional", with the inherited conditions on the derivation; the
  "REVIEW_Z2 A2" pointer in §0 item 6; chain.md #24 gains Lemma 5.4(i); §2.4 gains the re-routed Lemmas 5.3/5.4 on
  (7.11)–(7.21) and Lemma 11.2's FE on §12's dual form; §2.3's Lemma 5.6 attribution matches §2.4; §6 cites REVIEW_Z2's
  current md5 and lists the revision-4 and revision-5 pre-edit copies; the revision markers in the byline, the §2.4
  heading and §2.5.6 updated; long edited lines re-wrapped.

### Revision 6 (2026-10-17): §2.8 repointed to the recorded zarb.md revision 4

Pre-edit copies `out/landau_siegel_audit_pre_rev6.md` (md5 243477fd170e7ba109dd0d63510aac66) and `out/chain_pre_rev6.md`
(md5 aacfbdada9f41c1c4a86f393e9ad1fc7). Sources: zarb.md revision 4 (md5 633f2a42079f36435101026e7fb11027) and
REVIEW_ZARB.md §6 (md5 288a0eb3c6fe7c365246562a55b57937). Only the zarb citations and their review status changed; the
outcome label is unchanged. Nothing was sent outside the team.

- **§2.8** rewritten: it points to revision 4, carries "ARB; recorded by the auditor (REVIEW_ZARB §6, md5 288a0eb3)",
  lists where revisions 0–3 survive, and quotes revision 4's §0 rows 1–7 verbatim (the κ4 clause in full, the per-row c₂
  and e″ readings, rows 6a–6e including the directed inner window endpoints), the one ε-sensitive reading, and §8's note
  on the table's own tolerances.
- **Other zarb citations:** the label list in the header, the files line, the revision-3 lineage entry (revision 2 now
  located at `zarb_pre_rev3.md`), §0 item 3, §2.3, §5.2, §6, the revision-3 log line above; chain.md's header notes and
  rows #30, #49, #50, #52.
