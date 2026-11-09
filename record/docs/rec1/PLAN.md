# REC-1: imaginary quadratic fields with class number at most 3500, under (K) (lead PLAN, 2026-10-25; for bb)

## Goal and footing

The round's aim, set by the user (2026-10-25), is to extend the record; the user chose the target h ≤ 3500 under (K).

The current public frontier, read at source (ehc1/best/refs):

- **Kimura**, arXiv:2610.21511 v2 (22 Oct 2026). All imaginary quadratic fields with h ≤ 2000: there are 16,453,493,
  and the largest |d| is 1,062,350,083. The bound is Theorems 1 and 10, proved in Lean from the Lean formalization of
  OpenAI's Siegel-zero manuscript [SZ] (unrefereed). The sieve (Prop 14) is a computation not formally verified, and
  the class numbers below 6·2²⁸ come from Mosunov–Jacobson [MJ16].
- **Jaswal**, Zenodo 10.5281/zenodo.23547020 (v5, 21 Oct 2026). All fields with h ≤ 3000: there are 36,993,853, and
  the largest |D| is 2,562,211,723. This assumes (K), the second part of Kimura's Lean-proved Theorem 1:
  (1 − β) log q ≥ 1193/200000 for log q ≥ 35.0131.
  - It rests on four pieces: a computation below 1.98·10¹⁰; MJ16's minimum L(1, χ) on [1.98·10¹⁰, 2⁴⁰), which gives
    h > 7600; a Watkins sieve on [2⁴⁰, e^35.0131] (Lemma 3.4); and (K) with Hecke's representation above, which gives
    h ≥ 3562 (Prop. 2.7).

So **h ≤ 3500 under (K)** beats both on the same footing: the bound is (K), Lean-proved by Kimura, plus unconditional
computation and MJ16. It needs no new analytic input, because Jaswal's Prop. 2.7 already gives h ≥ 3562 > 3500
above e^35.0131. It does NOT use OpenAI's 7/8 region.

## The four ranges (as in Jaswal's proof of Theorem 1.1)

| range | method | status of the input |
|---|---|---|
| (4) log\|D\| ≥ 35.0131 | (K) + Hecke (Jaswal Prop. 2.2, 2.7): h ≥ 3562 | we RE-CERTIFY Prop. 2.7's number in interval arithmetic (our certify code already reproduces Jaswal's B to every digit); Prop. 2.2 CITED-READ |
| (3) 2⁴⁰ ≤ \|D\| ≤ 1,606,926,912,624,720 | a Watkins sieve with bound 3500 (Kimura §5 certificates (i)–(iv) / Jaswal Lemma 3.3 procedure) | **our own C implementation**, validated, plus cross-runs of Kimura's qsieve (github iwaokimura/cln-imq-2k, tag v1.4) and Jaswal's code (Zenodo 23251366) where their bound is a parameter |
| (2) 1.98·10¹⁰ ≤ \|D\| < 2⁴⁰ | MJ16 tabulation: the minimum L(1, χ) gives h > 7600 | CITED via Jaswal :257-259 and Kimura §4; we READ MJ16 at source before citing |
| (1) \|D\| < 1.98·10¹⁰ | list every fundamental D with h(D) ≤ 3500 | PARI `qfbclassno` (2.17.4), whose manual states "unconditionally correct results for \|D\| < 2·10¹⁰" (usersch3.tex, qfbclassno). It is MEASURED at about 127 µs per field at \|D\| ≈ 2·10¹⁰, so about 210 core-h over about 6.0·10⁹ discriminants, or about 9 h on 24 cores. There is an independent second method on the whole range (a reduced-form count, Jaswal Lemma 3.1, or `quadclassunit` under GRH as a cross-check only) |

## Steps

1. **P0, sources.** Read MJ16 (Math. Comp. 2016) for the minimum-L(1, χ) statement. Fetch Kimura's
   repository (tag v1.4) and Jaswal's code and data (Zenodo 23251366), read-only, with md5s.
2. **P1, the analytic range.** Certify B(e^35.0131, β_K) ≥ 3562 at β_K = 1 − 1193/(200000 log|D|) and its
   monotonicity in |D|. These are Jaswal's statements, re-derived with our interval code.
3. **P2, the list.** Run `qfbclassno` over every fundamental −n, 3 ≤ n < 1.98·10¹⁰, split into chunks, in parallel.
   Record every (D, h) with h ≤ 3500, with chunk md5s and counts.
   - **Second method:** an independent count on the same range, to be chosen with you.
   - **External checks:**
     - our h ≤ 3000 sublist must equal Jaswal's L, by checksum;
     - h ≤ 2000 must equal Kimura's list;
     - the odd-h counts must equal HJKMP's (GRH; a consistency check only);
     - the total should match Soundararajan's asymptotic ratio (about 1.001).
4. **P3, the sieve** (the main engineering).
   - It is a C program over [2⁴⁰, 1,606,926,912,624,720] with bound 3500, using:
     - residue classes mod Q = 16·9·∏_{5≤p≤P} p, with the splitting types of p ≤ P fixed per class;
     - test (i) per class, W(Y) > N;
     - per-d bit-vector tests (ii)/(iii) on classes that test (i) leaves open (Kimura's blocks G_j of 35 primes, or
       Jaswal's V(τ, z));
     - a fallback (iv) or a full reduced-form count;
     - any d left over goes to a file for PARI. Note that `qfbclassno` is NOT guaranteed above 2·10¹⁰, so a leftover
       needs `quadclassunit` (GRH) plus a reduced-form count, or the sieve must leave none.
   - **Validation:**
     - test (iv) and per-d recounts agree with the class-level tests on random samples;
     - the code reproduces exact class numbers on small ranges;
     - with N = 2000 and 3000 it reproduces "no d left" on samples of Kimura's and Jaswal's ranges;
     - two implementations of the bit-vector test must agree, as Kimura's (a)/(d) did.
   - **Cost (ESTIMATE):** Kimura's [2⁴⁰, 1.65·10¹⁵] at N = 2000 took 10,142 s on 96 AVX-512 cores, about 280
     core-h. At N = 3500, on NEON, perhaps 2–4× that per core: about 600–1,100 core-h, so about 1–2 days on 24
     cores. A pilot measures this before any full run.
5. **P4, assembly.** The theorem "exactly n fields with h ≤ 3500, largest |D| = …" combines P1–P3 and the MJ16
   citation, with all cross-checks.
6. **P5, write-up.** The paper and data go to you, and the user decides on any publication. The user writes all
   external correspondence.

## Governance

- **A kill test KT-REC1** is drafted with you before P3's full run. Candidates:
  - the four-range cover is checked by interval arithmetic at both ends;
  - every computation is reproducible from pinned code, with md5s;
  - external lists agree by checksum on the overlap;
  - the sieve leaves no d, or every leftover is settled by two methods;
  - nothing is claimed beyond the (K) footing, and Lean status is stated exactly: the (K) part is Kimura's Lean
    proof, and ours adds none unless we build it.
- **Labels:** CITED-READ, COMPUTED, CERTIFIED and ESTIMATE, as usual. Nothing leaves the team without the user's word.
- **Resources:**
  - the h1000 formal pipeline stays at lower priority (the user's word): its scan finishes, then the build pauses;
  - REC-1 uses up to 24 performance cores for Python, C and PARI, and Lean slots are not needed;
  - disk is 124 GB free;
  - subagents are blocked until Wed 10-28 16:00 ET, so the lead works solo until then.
