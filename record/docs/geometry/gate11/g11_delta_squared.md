# Gate 11 (A): the diagonal self-intersection Δ² for "Spec Z × Spec Z"

**VERDICT: NO derived Δ². Over Q the self-intersection of the diagonal is not a number. It is the extension class of a distribution, and its δ-mass depends on the regularisation scheme. c_∞ = ψ(¼) − log π is its value in one scheme, the one whose remainder annihilates constants (the Lévy, t = 0 scheme). In that scheme c_∞ = −2ζ′/ζ(½) exactly. This is the functional-equation symmetry constant, and its function-field analogue (2 − 2g) log q = 2 (log Z)′(½) holds for every polynomial with a functional equation, including RH-violating fakes. A match with c_∞ is therefore a restatement of the functional equation. It carries no sign and no positions.** conjecture1_proved = False.

**Single most important new fact.** Connes's own function-field computation (math/9811068 §VI, eq. (12), checked in the local full text) gives Tr(P̂_Λ P_Λ U(h_χ)) = (2N+1)l − fl + (2−2g)l. Here Δ²·log q appears as an exact *lattice count offset*: the dual cutoff is shifted by |d| = q^{2−2g}, the idele of a canonical divisor. The count is exact only because h_χ can be taken locally constant at u = 1, which is possible because U_S is a compact open subgroup.

At the archimedean place R*₊ has no compact open subgroup (cf. the gate-9 Haar lemma). So no test function isolates the identity term. Near u = 1 the archimedean kernel has density 1/(2|x|) + ¼ + O(x). The δ-mass at u = 1 is invisible to every correspondence Id_ε with ε ≠ 0, and it is fixed only by an extension convention (PROVED, elementary; COMPUTED below).

Labels: PROVED, COMPUTED, CONJECTURED, SPECULATIVE. AI work; not reviewed.
Script and log: `gate11/g11a/delta2_numerics.py` and `delta2_numerics.log` (mpmath, 30 digits, BLAS pinned to 1).

## 0. The constant, pinned down (task 3: "which derivative")

All of the following are COMPUTED to 30 digits:
- c_∞ = ψ(¼) − log π = −γ − π/2 − log 8π = **2·(Γ_R′/Γ_R)(½)** = **−2 ζ′(½)/ζ(½)** = −5.37218341922566558…
- The last equality is PROVED. It is ξ′/ξ(½) = 0 for ξ = ½s(s−1)Γ_R(s)ζ(s), since 1/s + 1/(s−1) vanishes at s = ½.
- c_∞ = Φ(0), where Φ(t) = Re ψ(¼ + it/2) − log π = Γ_R′/Γ_R(½+it) + Γ_R′/Γ_R(½−it). It is the archimedean Weil symbol at the centre.
- The value is not 2·Γ_R′/Γ_R(¼) (= −9.5332). It is not Γ_C′/Γ_C(½) (= −3.8014, off by exactly π/2, as TWOLEG found). It is not Γ_C′/Γ_C(1) = −(γ + log 2π) = −2.4151.

**Deninger (COMPUTED).** The ζ-regularised product ∏_{n≥0}(s+2n)/2π equals √2/Γ_R(s); the check gives ratio 1 to 1e-10 at s = 0.5 and s = 1.3. Hence:
- c_∞ = −2·(d/ds) log det_∞((s−Θ)/2π | R[e^{−2y}])|_{s=½} = −2 Tr_ζ((½ − Θ)^{−1}).
- So c_∞ is a regularised *resolvent trace at the central point*, not an Euler characteristic. Deninger's formalism gives Γ_R itself; it does not produce Δ². (Deninger's normalisation 2^{−1/2}Γ_R is from memory; it is consistent with the √2.)

## 1. Function-field calibration (what Δ² is and is not)

**FE identity (PROVED; COMPUTED).** Let Z(T) = P(T)/((1−T)(1−qT)) with P satisfying q^g T^{2g} P(1/qT) = P(T). Then 2·(d/ds) log Z(q^{−s})|_{½} = (2−2g) log q = Δ² log q. Checks:

| case | result |
|---|---|
| P¹, q = 3 | 2.1972 = 2 log 3 |
| E/F₅ with a = 2 | 0 |
| FK5 = 1 − 5T + 5T² (violates RH) | 0 |
| genus-2 FE fake | −2 log 5 |

So the number "Δ² log q", read off from the functional equation, cannot tell true curves from fakes. Over Q its analogue is exactly −c_∞ = 2ζ′/ζ(½) = 5.3722 (PROVED), which is TWOLEG-B's piece (K), class (a), blind.

**Where Δ² sits in Connes's trace formula (CITED, local full text of math/9811068).**
- Theorem 3 is the local trace formula Tr(R_Λ U(h)) = 2h(1) log′Λ + ∫′ h(u^{−1})/|1−u| d*u. The ∫′ is the pairing with the unique extension L of ρ^{−1}du/|1−u| whose Fourier transform relative to the basic character vanishes at 1.
- §VI eqs. (10)-(12): local constants −f_v deg(v) l + l log|d_v|/log q; |d| = q^{2−2g}. This gives trace = (2N+1)l − fl + (2−2g)l, read as a count of g ∈ D_S with |g| ≤ Λ and |g^{−1}| ≤ q^{2−2g−f}Λ.
- So in function fields the finite part of the divergent identity term is exactly Δ²·log q. Geometrically, Δ² = −deg K is the log-offset between the cutoff and its Fourier dual (adjunction through the global differential that defines the character).
- This is the precise sense in which Connes-Consani's log Λ divergence "is due to the lack of good definition of self-intersection of the diagonal". The quote is CITED verbatim from CC, *The Riemann-Roch strategy*, arXiv 1805.10501 §3.4, checked in the local full text. Their step 2 reads: "develop intersection theory in such a way that the divergent term in log Λ is eliminated."

## 2. Route 1: CC's tangential correspondence Id_ε and the archimedean principal value

**Id_ε (CITED, arXiv 1405.4527 Def. 4.2; 1509.05576 eq. (32), local full texts).** Id_ε is the germ at ε = 0 of the Frobenius Fr_{1+ε}. On the adele class space this is the scaling u = e^ε. It occurs in Ψ(λ)∘Ψ(λ′) = Id_ε∘Ψ(λλ′) when λ, λ′ ∉ Q but λλ′ ∈ Q.

**Δ·Id_ε (COMPUTED, [8]).** At u = e^ε the archimedean trace kernel, with half-density and d*u = du/(2|u|), is:
- orientation-preserving part: 1/(4|sinh(ε/2)|) = 1/(2|ε|) + 0 − |ε|/48 + …, so the Laurent finite part is exactly 0 (residual −2.08e−5 at ε = 1e−3, i.e. −ε/48);
- reflection u = −e^ε: 1/(4cosh(ε/2)) → ¼, a transversal fixed point of index ¼.

So the tangential deformation gives "Δ² = 0 + ¼". This is TWOLEG's failed candidate 0, plus the reflection.

**Why Id_ε cannot do better (PROVED, elementary).** For ε ≠ 0, Id_ε pairs with the distribution only away from u = 1, where the distribution is the smooth kernel. A δ_1-mass is invisible to every Id_ε with ε ≠ 0. The δ-mass is an extension datum, not a limit of intersections with deformed diagonals. In function fields the issue never arises, because h_χ is constant on a compact open neighbourhood of 1.

**What actually fixes the extension at ∞ (COMPUTED, [5]).** I implemented Connes's Theorem 3 prescription at R literally:
- ρ = 2, d*u = du/(2|u|), basic character e^{−2πix};
- cutoff |1−u| ≥ ε, with subtraction c_ε = −2 Ci(2πε) chosen so that L̂(1) = 0.

The result equals −W_std(g) to 10 digits for Gaussian g at σ = 0.3, 1, 2.5. Here W_std(g) = (1/2π)∫ĝΦ, and the same three values come out of the Lévy form. The finite part relative to log(1/ε) is:
- **Character scheme: δ-mass (Connes sign) = γ + log 2π = −Γ_C′/Γ_C(1) = 2.41509.**
- **Lévy (t = 0) scheme: δ-mass = −c_∞ = 5.37218.**
- **Difference = π/2 + 2 log 2 = 2.95709** (COMPUTED to 30 digits; equals lim[∫_ε^∞ e^{x/2}/sinh x dx − log(1/ε)]).

Neither scheme is singled out by geometry: the first comes from the additive character, the second from requiring the remainder to kill constants. CC 2006.13771 eq. (7) writes W_∞(f) = −½Tr(f̂ u*đu), with u = Fourier∘inversion. That is the same character-dependent extension rewritten in quantized calculus (CITED, local full text). It removes log Λ by a Fourier-side convention, not by an intersection theory.

**Scheme dependence is total (PROVED; COMPUTED [7]).** Suppose the remainder is required to annihilate a normaliser φ₀ with φ₀(0) = 1. Then the δ-mass is W(φ₀), which takes every real value, because W_∞ is not a multiple of δ. For Gaussian normalisers of width σ = 0.05 … 100 the value runs from +0.49 to −5.37057, tending to c_∞ only as σ → ∞, i.e. φ₀ ≡ 1.

## 3. Route 2: ζ / heat-regularised self-intersection on the spectral side

**Result (COMPUTED [9], with Voros's Z(0) = 7/8 CITED from memory).**
- Spectral Lefschetz at the identity: Δ² = Tr(Id | H⁰) + Tr(Id | H²) − Tr(Id | H¹) = 2 − #zeros.
- ζ-regularising the count (Σ(¼ + t_k²)^{−s} at s = 0) gives 7/8 per half-line. This is the constant of the smooth N(T); (θ(T) − smooth)/π → −0.1249999999 at T = 1e8.
- So **Δ²_ζ(ζ) = 2 − 7/4 = +¼**. It is purely 2·(π/8)/π, the Stirling phase of Γ(¼ + iT/2).
- The archimedean ζ-trace of the identity is −¼, again the Γ-factor only.

**Guards.**
- G3 FAILS: an odd character mod 5 and Davenport-Heilbronn share Γ((s+1)/2), giving +1/8 (COMPUTED: +0.1250000001) and Δ²_ζ = −¼ for both.
- G2 FAILS: it is a count, not positions (gate-10 T4).
- FF calibration FAILS for the lifted spectrum (PROVED): over the real-line lifts θ_j/log q + 2πm/log q, Hurwitz gives ζ(0,a) + ζ(0,1−a) = 0. Every zero and pole counts 0, so Δ²_ζ = 0 ≠ 2 − 2g.
- The scheme is exact only when the spectrum is finite mod the period, which has no Q analogue.

## 4. Route 3: Arakelov adjunction

**Arakelov degree (from memory, UNVERIFIED citation).** For the arithmetic curve Spec Ō_K, deg ω = log|d_K| with the standard metric (Neukirch; van der Geer-Schoof's canonical Arakelov divisor, deg κ = log|d_K|). For Q this is 0, so adjunction Δ² = −deg ω gives **0**, TWOLEG's failed candidate.

**What the explicit formula needs instead (PROVED).** In the Lévy scheme:
- −2(log ζ_K)′(½) = log|d_K| + r₁c_∞ + 2r₂ Γ_C′/Γ_C(½). This is ξ_K′/ξ_K(½) = 0; for Q it reduces to c_∞ = −2ζ′/ζ(½). So "Δ²_K log q" := 2(log ζ_K)′(½) = −log|d_K| − r₁c_∞ − 2r₂Γ_C′/Γ_C(½).
- To get "Δ² = −deg ω" one must put an archimedean metric on ω with −log‖dx‖_∞ ≡ c_∞ per real place, i.e. insert Γ_R by hand.
- Arakelov theory (Faltings/Zhang ω², Bost, Kühn are surface invariants, not defined for Spec Z̄; from memory) provides no such metric. The Gaussian/self-dual metric gives 0.
- This agrees with TWOLEG W2 §5.1: "a free metric constant".

## 5. Route 4: sign structure, and guards G1-G5

- **No sign structure (PROVED/COMPUTED).** The only sign attached to c_∞ is the Lévy split W_∞ = c_∞·M + E_∞ with E_∞ ⪰ 0. This is the archimedean local sign: phase-blind, twist-invariant (gate-10 T1), and indefinite once the primes are added.
- As a distribution, the "Δ² at ∞" is negative exactly on the band |t| < 6.28983598883690 (G4, COMPUTED). A scalar Δ² discards the band.
- **G1 (collapse).** A Gram entry Δ² := −c_∞ adjoined to the pole plane and the smeared graph classes is TWOLEG-B's §2 Gram, i.e. −Weil (collapse). No independent sign.
- **G2/G3.** The FE constant cannot see positions (FK5) and cannot tell DH from L(χ₅, odd) (§1, §3).
- **G5.** c_∞ is the k = 0 Bohr-torus mode, so twist-invariant.
- **Conclusion.** The matched number is a restatement (gate-10 lesson), and Weil's proof would need more than a number anyway. In Castelnuovo-Severi, Δ² enters through 2 − Δ² = 2g, the *number* of zeros (moduli), never their phases.

## 6. What this sharpens

- In function fields Δ² is derived because:
  - (i) an absolute point gives S ×_k S;
  - (ii) a global differential makes the cutoff offset |d| = q^{2−2g} a lattice shift;
  - (iii) compact open U_S lets the identity term be a pure multiple of h(1).
- Over Q, (iii) fails at ∞ for structural reasons (R*₊ connected, no compact open; PROVED). So any construction of Δ² must supply an *extension convention* for a 1/(2|x|) kernel at u = 1.
- The one candidate surfaced here (CONJECTURED as the right target, not a construction) is the following. A genuine Δ² over Q must be an *Euler characteristic that reproduces the whole archimedean distribution W_∞*, including the Lévy kernel e^{|x|/2}/(2sinh|x|) and the band |t| < 6.29, not the scalar c_∞. A construction that outputs only a number is either 0, ¼, γ + log 2π, or c_∞ by convention, and all of these are blind.
- SPECULATIVE: the Lévy kernel is "a continuum of near-identity fixed points". A two-dimensional object would have to realise it as transversal intersections of Δ with a one-parameter family of archimedean graphs, the radial Adams flow of TWOLEG W2 §6(a), with the δ-mass then forced by the product formula against the finite places. Nothing known does this.

## Citations

Checked in local full text under `gate10/theory/` and `gate8/ccsquare/`:
- Connes, math/9811068 (Selecta 1999): Thm 3; §VI eqs. (8)-(12); App. II, Weil Pfw with 2 log(2π)c.
- Connes-Consani: 2006.13771 (abstract; eq. (7)); 1805.10501 §3.4 (quote); 1405.4527 Def. 4.2; Connes 1509.05576 eq. (32).

From memory, UNVERIFIED:
- Voros, Z(0) = 7/8 (*Zeta functions over zeros of zeta functions*, 2010); re-derived here from N(T).
- van der Geer-Schoof (deg κ = log|d_K|); Deninger's Γ_R normalisation; Faltings/Zhang/Bost/Kühn.
