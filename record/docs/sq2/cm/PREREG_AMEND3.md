# PREREG_AMEND3 (track cm): cal's decisive test (sq2/cal/MEMO.md §10, bb REVIEW_SQ2_CAL F1/F2), pre-registered before running

2026-11-05, after MEMO.md c3402fe6 was reported. Written before any computation of this test. PREREG.md, AMEND, AMEND2 unchanged.

## The test as I define it (so that it is exact)

E: y² = x³ − x over K = ℚ(i), 𝔭 = (2+i) = (−1+2i) (the two generators differ by the unit i). F2: the Frobenius lift at 𝔭 is
ψ(𝔭) = −1+2i (#E(F_5) = 8 = N(−1+2i − 1)); 2+i is the quartic twist's. Both are run and labelled: π_F := −1+2i, π_T := 2+i.
Block entries B(α, β) := Γ̂_α·Γ̂_β·Ĥ_pol, α, β ∈ {1, π, π²}, Ĥ_pol = Γ̂_0 + Γ̂'_0 + Γ̂_1 (E x 0, 0 x E, Δ), rigidified canonical
metrics. Restricting to the three pieces of Ĥ_pol gives arithmetic-surface numbers on ℰ/O_K (PROVED, memo §4 reduction):
  piece E x 0:  (D̂_α · D̂_β)_ℰ,  D_δ := [E[δ]] (the K-divisor of the δ-torsion subgroup scheme);
  piece 0 x E:  (ê · ê)_ℰ = 0 by the rigidification (no decomposition content);
  piece Δ:      (D̂_{α−1} · D̂_{β−1})_ℰ  (for α = 1 or β = 1: (D̂_{1−β})² resp. (D̂_{1−α})²; for α = β = 1: (N_Δ)² = 0).
Each (D̂_δ·D̂_ε) = Σ_{P∈E[δ], Q∈E[ε]} ⟨P̂, Q̂⟩ and ⟨P̂, Q̂⟩ = ⟨ê, (Q−P)^⟩ (translation), ⟨ê, ê⟩ = 0, ⟨ê, R̂⟩ = Σ_v (local Néron
terms of R) = [K(R):ℚ]-weighted Σ_v n_v λ_v(R) (Silverman ATAEC VI.1.1, VI.2.1, FROM MEMORY as to the statement; the
normalisation is VERIFIED below on (0,0)), which is 0 for torsion R. So every entry is a sum of Néron local-height sums h(R) :=
Σ_v n_v λ_v(R) = 0 over R in the torsion sets S listed, with the decomposition
  A(S) := 2 Σ_{R∈S} λ_∞(R)  (two complex embeddings of K; λ_∞ by Silverman VI.3.2 q-series on the lattice ϖZ[i], Arb);
  F_𝔮(S) := Σ_{R∈S} Σ_{w|𝔮} [(1/2)max(0, −ord_w x'(R)) + (1/12) ord_w Δ'_w] log Nw  (w-minimal model; EXACT where computed).
For odd 𝔮 and S = E[δ]∖0 with 𝔮 | δ in the Frobenius direction, F_𝔮(S) = −ord_𝔮(ψ_{𝔮-part}(0)) log N𝔮 with ψ the monic division
polynomial factor (EXACT, PROVED in the memo addendum).

## Predictions (falsifiers in brackets)

T1. Every entry is 0 (Theorem B), i.e. for every S used: A(S) + Σ_𝔮 F_𝔮(S) = 0. Verified independently (all three parts
computed) for S₁ = E[𝔭]∖0 (4 points, field degree 4 over K), S₂ = E[1+i]∖0 = {(0,0)}, and for (0,0) over ℚ (normalisation
check: λ_∞((0,0)) = −(log 2)/2 against (1/12)·6·log 2). For S₃ = E[(1+i)³]∖0 (7 points) and the π²-row sets the 2-adic part is
computed only if the field of definition is feasible (degree ≤ 8 over ℚ); otherwise it is INFERRED as −(A + F_odd) and labelled.
[Falsifier: an independently computed sum ≠ 0 beyond 1e−25.]
T2 (log 5, the E x 0 piece). F_𝔭(S₁) = log 5 exactly (one closed point of degree 4, totally ramified at 𝔭, ord_w x = −2),
F_𝔭̄(S₁) = 0, no other odd prime. Hence the (1, π) entry's E x 0 piece carries log 5 for BOTH generators (same ideal), cancelled
by A(S₁) + the 2-adic constant. (π, π) piece: 5·(that). (1, π²): F_𝔭(E[𝔭²]∖0) = 2 log 5 (orbits of degree 4 and 20);
(π, π²): 5·2 log 5 = 10 log 5; (π², π²): 25·2 log 5. [Falsifier: ord_𝔭 ψ(0) different.]
T3 (the Δ piece, where cal's "(1+i) only" lives). π_T = 2+i: π−1 = 1+i, S₂ = {(0,0)}: finite support {(1+i)} only, F_{(1+i)} =
log 2, A = −log 2: no log 5. π_F = −1+2i: π−1 = (1+i)³·unit, S₃ ⊂ E[4]: F_odd = 0, support {(1+i)} only: no log 5.
(1, π²): π_T: π²−1 = 2(1+2i) = (1+i)²(𝔭̄-generator)·unit: S = E[2] x E[𝔭̄]∖0, F_𝔭̄ = log 5 (bb's F1 for 2+i), F_𝔭 = 0;
π_F: π²−1 = −4−4i = (1+i)^5·unit: support {(1+i)} only, NO log 5 (bb's F1 numbers were for 2+i; for the Frobenius lift the
(1, π²) Δ-piece has none). (π, π²) Δ-piece = N(π−1)·(1, π²) Δ-piece: log 5 at 𝔭̄ for π_T (2 log 5), none for π_F.
[Falsifier: a nonzero odd-prime valuation where none is predicted.]
T4 (dilation). The finite support of B(α, β) is Supp(α) ∪ Supp(β) ∪ Supp(α−β) ∪ Supp(α−1) ∪ Supp(β−1) ∪ {(1+i)} restricted
to Frobenius-direction primes, NOT a function of α/β: dilation invariance holds for the TOTAL (= 0) and for the geometric part
N(α−β), not for the local decomposition (bb F1 confirmed in this form).
Nothing in T1–T4 changes the verdict: the entries are 0 by Theorem B whichever way the local terms fall.
