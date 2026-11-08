# PAR-1 twin-certification brief (lead, 2026-10-20; for launch after 2026-10-21 16:00 ET)

conjecture1_proved = False. You are a research agent in round PAR-1, which the user has held open. Read, to EOF:
par1/PLAN.md (9fabf7ae; KT-PAR1 v3 in force with Clarifications 1 and 1a), B/B1a_sieve.md, B/B1d_twin_level.md (rev 3),
and bb's B/REVIEW_B1d.md. Label every claim PROVED, CITED-READ (file:line), COMPUTED or FROM MEMORY; nothing load-bearing may be
FROM MEMORY. Never push, never post, never contact authors. Write negatives plainly.

## Task: certify the twin of record, or say exactly what blocks it

The twin (bb's D3): c(n) = Σ_{pq=n, p,q>n^ε} log p·log q / ((1 − 2ε)·log n), with a fixed small ε (state it; say ε = 1/10).

1. **Mass.** Prove Σ_{n≤x} c(n) = x + O(x(log x)^{−A}) for every A, from the prime number theorem with the de la Vallée Poussin
   error term. Use the continuous-model identity bb PROVED, density log u − 2 log z(u) with no z′ term (REVIEW_B1d D3), plus partial
   summation. Keep every constant explicit or labelled. Check numerically up to 10⁸ (COMPUTED), expecting finite-size effects.
2. **Level 1/2.** Prove the comb satisfies PLAN §3 (ii)'s 𝒮_{1/2} condition:
   Σ_{q≤x^{1/2−ε′}} max_{(a,q)=1} |Σ_{n≤x, n≡a (q)} c(n) − x/φ(q)| ≪ x(log x)^{−A}.
   - Main input: Pan–Ding–Wang 1975, Theorem 2, as quoted in arXiv:2608.13299 :145–158. That is CITED-READ (secondary); try to reach
     the primary, or Motohashi 1976, or Bombieri–Friedlander–Iwaniec 1986.
   - The roughness condition l > (lp)^ε couples the two primes. Handle it explicitly, e.g. with dyadic l-ranges plus Pan–Ding–Wang's
     max over y to impose p ≤ l^{(1−ε)/ε}. State how B(A) and ε′ depend on ε (bb).
   - Plus: roughness for the leakage D_q ≪ x^{1−ε} (bb's D1); the weight log p·log q/log n handled by partial summation (bb's
     suggestion: log l·log p/log(lp) = log l − (log l)²/log n); and the normalisation against x/φ(q).
3. **Parity facts.** Zero mass on primes; Ω(n) = 2 on the support; it fails a bilinear Möbius cancellation of Friedlander–Iwaniec (B)
   type (μ(pq) = +1). State each with a proof.

Deliverables: B/T_twin_cert.md, and B/T/ for scripts with md5s. When finished, write B/T/DONE listing files and md5s. Waiters poll DONE
files; never use `pgrep -f`. At most 8 worker processes, with BLAS/NumExpr threads pinned to 1.
