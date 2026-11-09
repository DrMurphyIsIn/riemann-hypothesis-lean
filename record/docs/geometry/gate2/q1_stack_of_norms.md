# Q1. Can Wagner's stack of norms carry the Connes-Consani trace formula?

Gate-2 memo, 2026-10-12. Labels: PROVED (citation, or a complete proof given here), COMPUTED (derived here, derivation
shown), CONJECTURED, SPECULATIVE. conjecture1_proved = False.

Sources read in full for the relevant sections: Strasbourg notes, Talk 10 (Wagner) and §12 "Final questions"
(lebras.perso.math.cnrs.fr/Notes_workshop_all.pdf, pp. 66-77, 83-84; local copy `gate2/q1/notes.pdf`); M. Hauck,
"Locally analytic representations in mixed characteristic via stacks", arXiv:2609.28141v3, §2 (local copy
`gate2/q1/2609.28141.pdf`), which reproduces the definition from Clausen-Scholze, *Lectures on analytic stacks* (2025,
video only), Lecture 20. The CS25 videos themselves were not watched. Nothing by Wagner in written form beyond the notes was found.

## Verdict: PREMATURE, with a proved MISMATCH on the part of N that is defined

1. **The group is the right one.** The R_{>0} action on N exponentiates the norm, |·| ↦ |·|^t (PROVED, Hauck §2).
   It is not "multiply the norm by λ", which N's axioms forbid. Through Connes-Consani's dictionary, exponentiation
   is the characteristic-one Frobenius, and that Frobenius *is* the scaling action of R*_+ on the adele class space
   (PROVED, CC arXiv:1502.05580). So there is no MISMATCH at the level of the group.
2. **Where N is understood, it cannot carry the formula.** On every open branch R_{>0} acts freely, with orbits
   ≅ (0,1). So N/R_{>0} contracts each branch to a point with no residual flow and no periodic orbit. Its structure-sheaf
   cohomology is Z, and the quotient adds no sheaves (PROVED/COMPUTED, §2). Connes's local terms come from periodic
   orbits whose isotropy has norm image p^Z, or all of R*_+ at ∞. A C_Q-equivariant map from such an orbit to N must
   land in the R_{>0}-fixed locus, i.e. over the central vertex or a limit point of M(Z)^ext (COMPUTED, Lemma B).
   Those are exactly the fibres the notes call "quite unclear" and "quite mysterious".
3. **There is a precise local match, and a precise place to look.** (a) At every place, Connes's local weight
   1/|1−u|_v is the norm, at the normalized point of the v-branch, of a holomorphic Lefschetz number on the closed
   unit disk that the norm itself defines (COMPUTED, Lemma C). (b) On the characteristic-p part N_{F_p}, absolute
   Frobenius *equals* the action of 1/p ∈ R_{>0} (COMPUTED, Lemma A). So p^Z periodicity, a circle of length log p,
   is intrinsic in characteristic p and nowhere else on the p-branch.

**What has to be defined before the question can be posed.**
- **(D1)** The fibres of N over the limit points of M(Z)^ext: the F_p((q)) fibre at p, and the archimedean point
  α = ∞.
- **(D2)** A coefficient object on N, or on a stack over N, that plays the role of functions on A_Q/Q^×. N has
  neither an adelic point nor a Q^× quotient.
- **(D3)** A trace formalism that turns Q_v-valued Lefschetz numbers into real numbers via the norm. "N(Tr)" is not
  a categorical trace.

**The first lemma to prove** is Lemma A together with a description of the R_{>0}-isotropy of the perfect points of
N_{F_p}. Lemma A is proved below from Hauck's Prop. 2.5. The isotropy description is open.

## 1. The object (task 1)

**Definition (PROVED as quoted; notes Def. 10.2 = Hauck Def. 2.1).** Let A be an analytic ring over Z_□ and
P¹_A := P¹_Z^{alg} ×_{AnSpec Z} AnSpec A. A *norm* on A is a map N : P¹_A → [0,∞]_{Betti} such that:
(1) "N(0) = 0": the zero section composed with N factors through {0};
(2) "N(x^{-1}) = N(x)^{-1}": N intertwines T ↦ T^{-1} with λ ↦ λ^{-1};
(3) "N(xy) = N(x)N(y)": on A^{1,an}_A := N^{-1}[0,∞), N intertwines multiplication with multiplication;
(4) AnSpec A[[T]]^ → P¹_A → [0,∞] factors through [0,1], and is an isomorphism over [0,1).
No triangle inequality is imposed (Rem. 10.7). "Norm" means a coherent family of overconvergent closed disks
O({|T| ≤ r})^† := O_{N^{-1}[0,r]} (§10.2, Rem. 10.11). Norms pull back along maps of analytic rings. **N** is the
moduli stack: maps AnSpec A → N are the same as norms on A (Def. 10.8).

**Structure (PROVED).**
- **Hauck Cor. 2.6:** N ≅ AnSpec Z_□((π)) / 𝕋, where 𝕋 = {|T| = 1} acts on π by multiplication. The chart is the
  universal norm with |π| = 1/2 (Prop. 2.5: such a norm is the same as a map Z((π)) → A).
- **Notes Thm. 10.16:** ∏_n N(n) maps N onto the extended Berkovich spectrum M(Z)^ext. Its branches are
  |·|_p^α for α ∈ (0,∞), with limit point |·|_{∞,p} (the pullback of the trivial norm on F_p). The archimedean branch
  is |·|_∞^α for α ∈ (0,∞), "dotted" for α > 1 where the triangle inequality fails, with a limit point α = ∞. All
  branches meet at the central vertex, the trivial norm.
- **Fibres (Hauck Lemma 2.12; notes p. 73).** N_{0<|p|<1} ≅ AnSpec Q_{p,□} × (0,1), with the second coordinate equal
  to N(p). The archimedean open branch is AnSpec(R_gas) × (0,1). The central-vertex fibre receives AnSpec Q((q)). The
  p-adic limit fibre receives AnSpec F_p((q)). The archimedean limit fibre receives "an analytic ring... quite
  mysterious". The notes say: "the preimage of the central vertex and of the limit points are quite unclear."

**The R_{>0} action (PROVED).** Hauck §2: "N admits an action of the Betti stack R_{>0} given by exponentiating the
norm, i.e. λ.|·| = |·|^λ." The notes (§10.4.4) say only that R_{>0,Betti} acts and that the quotient contracts the
open branches. That is consistent: on (0,1) the action is λ ↦ λ^t, which is transitive.

**Why it must be exponentiation (COMPUTED).** Suppose an action comes from post-composing N with self-maps g_t of
[0,∞]. Condition (1) gives g_t(0) = 0. Condition (2) gives g_t(x^{-1}) = g_t(x)^{-1}, hence g_t(1) = 1, so λ·N is
excluded for λ ≠ 1. Condition (3) makes g_t a continuous monoid endomorphism of ([0,∞), ·). Condition (4) requires
it to preserve [0,1] and [0,1). Taking logarithms, g_t is a continuous additive map R → R preserving (−∞,0], so
g_t(x) = x^{c(t)} with c(t) > 0. Hence every such action is exponentiation up to reparametrizing R_{>0}. The notes'
statement that the quotient contracts the branches to points then forces c to be onto.

**The gaseous base stack (PROVED).** N/R_{>0} (Def. 10.24). Its open points are AnSpec Q_{p,gas} and AnSpec R_gas.
Further facts:
- N_{0<|p|<1}/R_{>0} ≅ AnSpec Q_{p,□} (Hauck 2.12).
- The pullbacks D(Z_□) ↪ D(N/R_{>0}) and D(F_{p,□}) ↪ D(N_{F_p}/R_{>0}) are fully faithful (Hauck 2.11).
- Perf(N_{|p|<1}/R_{>0}) ≅ Perf(Z_p) (Hauck 2.15).
- Every Tate adic space maps canonically to N/R_{>0} (Hauck Rem. 2.8).

The notes' §12 treats the archimedean limit point as a "reduction" ("an archimedean analog of Deligne-Illusie").

**Not in the sources.** The notes and Hauck never mention Connes, zeta functions, trace formulas, Fargues-Fontaine,
twistor P¹ or Deninger. The FF and twistor remarks in §4 below are ours.

## 2. Comparison with Connes's structures (task 2)

**Connes's side (PROVED; math/9811068, Meyer math/0311468).** X = A_Q/Q^× carries the action of C_Q = A_Q^×/Q^×,
and ‖·‖ : C_Q → R*_+ is the idele norm. For a place v, let x ∈ A_Q have x_v = 0 and x_w ∈ Q_w^× for w ≠ v, almost
all units. The idele that is u ∈ Q_v^× at v and 1 elsewhere fixes x. So the orbit O_v has isotropy containing Q_v^×,
with norm image p^Z if v = p and all of R*_+ if v = ∞. Weil's local term is the contribution of these fixed points:
W_v(h) = ∫'_{Q_v^×} h(u^{-1}) / |1−u|_v d*u.

**Lemma B (COMPUTED). Equivariant maps from periodic orbits miss every open branch.** Let C_Q act on N through ‖·‖
followed by exponentiation. Let φ : O_v → N be C_Q-equivariant. Then for u ∈ Q_v^×, φ(x) = φ(ux) = φ(x)^{‖u‖}. On an
open branch the coordinate λ = N(p) ∈ (0,1), or N(1/p) at ∞, satisfies λ^t = λ only for t = 1. Since ‖Q_v^×‖ ≠ {1},
φ(x) lies on no open branch. More precisely, every N(n) at φ(x) is fixed by the nontrivial subgroup ‖Q_v^×‖ of R_{>0},
so N(n) ∈ {0, 1, ∞} for all n. By Thm. 10.16, φ(x) lies over the central vertex or a limit point of M(Z)^ext. ∎

**Consequences.**
- **No adelic point (PROVED from the definitions).** A point of N is a single norm on a single analytic ring, so it
  sits over one point of M(Z)^ext. The product-formula family (|·|_v)_v is a choice of one point on each open branch,
  namely α_v = 1. It is a section of the R_{>0}-torsor N → N/R_{>0} over the disjoint union of the open points, not a
  point of N.
- **Normalization is a section (COMPUTED).** In the Hauck charts the normalized points are N(p) = 1/p on the p-branch
  and N(1/p) = 1/p on the archimedean branch (notes Rem. 10.18). Diagonal exponentiation by one t preserves the product
  formula, since ∏_v |x|_v^t = 1. But N/R_{>0} quotients each branch *separately*, so it forgets the relative
  normalization that gives the weights log p and p^{-k/2}.
- **No Q^× quotient.** Nothing in N corresponds to dividing by the principal ideles.

**Cohomology of the quotient is trivial (PROVED/COMPUTED).**
- Hauck's Prop. 2.11 proof shows f_*O ≅ O for f : N → AnSpec Z_□. Hence RΓ(N, O) = Z.
- D(N/R_{>0}) → D(N) is fully faithful because R_{>0} is contractible (Hauck 2.11, citing Scholze's real local
  Langlands notes, Cor. II.1.2).
- So the R_{>0}-flow acts on RΓ(N, O) = Z trivially, and its distributional trace against a test function F is the
  constant ∫F d*t. No zeros can appear on the spectral side without nonconstant coefficients. That is gap (D2).

## 3. Local pieces (task 3)

**Connes's p-term, rederived (COMPUTED from Connes's formula).** Take h unramified, h(u^{-1}) = |u|_p^{1/2} F(−log|u|_p),
and normalize d*u by vol(Z_p^×) = log p. This is the length of the circle R*_+/p^Z, the normalization under which
pushing forward to R*_+ gives d*λ. On the shell |u| = p^{-k}:
- for k ≥ 1, |1−u| = 1, giving log p · p^{-k/2} F(k log p);
- for k ≤ −1, |1−u| = |u| = p^{-k}, giving log p · p^{-k} · p^{k/2} F(k log p) = log p · p^{-|k|/2} F(−|k| log p).

Sum: log p Σ_{k≥1} p^{-k/2}(F(k log p) + F(−k log p)). The k = 0 shell is Connes's principal value ∫' and is not
reproduced here. Unregularized, ∫_{Z_p^×} |1−u|^{-1} d*u diverges (each shell |1−u| = p^{-m} contributes about one unit).

**Lemma C (COMPUTED). The local weight is the norm of a holomorphic Lefschetz number on the norm's own disk.** Let
v ∈ {p, ∞}, let K_v ∈ {Q_{p,□}, R_gas}, and give K_v the norm of notes Cor. 10.12. The unit disk algebra is then
O^†(D_v) := O({|T| ≤ 1})^† = colim_{r>1} O(D_r): overconvergent functions in the p-adic case, germs of holomorphic
functions on the closed unit disk in the real case. For u ∈ K_v^× with |u|_v < 1, the operator g(T) ↦ g(uT) factors
through restriction from a disk of radius r/|u| > r. It is therefore compact, or nuclear: Serre 1962 in the p-adic
case, Grothendieck in the archimedean case. Its eigenvectors are the T^n with eigenvalues u^n, so

  Tr(u^* | O^†(D_v)) = Σ_{n≥0} u^n = (1−u)^{-1} ∈ K_v,  and N_v((1−u)^{-1}) = |1−u|_v^{-1}

at the normalized point α = 1. For |u| > 1, use the disk at ∞ supplied by norm condition (2) and functions vanishing
at ∞: Σ_{n≥1} u^{-n} = 1/(u−1). With the sign of an odd-degree (compact-support) class this is again (1−u)^{-1}.
That H¹_c reading is CONJECTURED, routine.

So for every place v, W_v(h) = ∫'_{Q_v^×} h(u^{-1}) N_v(Tr(u^* | O^†(D_v))) d*u. This holds at ∞ too, where Connes's
∫'_{R^×} produces the Γ'/Γ term (PROVED, Connes). Two further points:
- At exponent α the weight becomes |1−u|^{-α}. The explicit formula needs α_v = 1 at every place simultaneously,
  which is the product-formula section of §2.
- The agreement of the classical nuclear trace with the categorical trace in D(Q_{p,□}) or D(R_gas) is expected
  from Clausen-Scholze nuclear modules (CONJECTURED, not checked here).

**What Lemma C is and is not.** It is a uniform statement across p and ∞ that uses only N's data: the disk and the
norm. It is *not* "a trace of an operator on cohomology of N". The trace is coherent and Q_v-valued, and the real
weight appears only after applying N_v to a number. Connes instead gets 1/|1−u| as a distributional trace on C-valued
functions on the locally compact Q_v (∫δ((1−u)x)dx = 1/|1−u|). Those are Betti objects with C coefficients, not
quasicoherent sheaves on AnSpec Q_v. Lemma C is provable now, and essentially classical. Making N_v(Tr) into a
trace is (D3).

**Lemma A (COMPUTED). On N_{F_p}, absolute Frobenius is the exponent 1/p.** Let R be an analytic F_p-algebra whose
analytic structure is induced from F_{p,□}, so that Frob_R is a map of analytic rings (assumption). Let R carry a norm
|·| and a pseudouniformizer ϖ with |ϖ| = 1/2. By Hauck Prop. 2.5 this point is the map Z((π)) → R, π ↦ ϖ. Absolute
Frobenius of the stack N_{F_p} sends it to Frob_R ∘ (π ↦ ϖ), which is π ↦ ϖ^p. That is the unique norm |·|' with
|ϖ^p|' = 1/2. The norm |·|^{1/p} satisfies this: |ϖ^p|^{1/p} = (|ϖ|^p)^{1/p} = 1/2. Prop. 2.5 says the norm is
determined by this value, so |·|' = |·|^{1/p}. The chart is a cover (Hauck Prop. 2.4, Cor. 2.6), so
Frob_{N_{F_p}} = (1/p)·(−). ∎

**Corollaries.**
- **Frobenius dies in the quotient (COMPUTED).** R_{>0} is abelian, so the induced endomorphism of N_{F_p}/R_{>0} is
  2-isomorphic to the identity.
- **The Frobenius quotient is a circle bundle (COMPUTED).** N_{F_p}/p^Z, the Frobenius quotient, maps to
  N_{F_p}/R_{>0} with fibre R_{>0}/p^Z. In the coordinate log t this is a circle of length log p, which is Connes's
  periodic orbit R*_+/p^Z at p, length included.
- **Real isotropy only in characteristic p (COMPUTED).** On a perfect point, such as the completed perfection of
  F_p((q)) with the pulled-back norm, Frobenius is an automorphism. The point and its 1/p-translate are then
  isomorphic through an automorphism of the ring. On the open p-branch, Lemma 2.12 says the action is free, so no
  such identification exists.
- **This matches Lemma B (COMPUTED).** Lemma B sends O_p to the limit fibres, and the p-adic limit fibre is where
  F_p((q)) lives.

**The archimedean side (SPECULATIVE).** O_∞ has isotropy with norm image all of R*_+. Lemma B sends it to the
archimedean limit point, α = ∞, or to the central vertex. Under Litvinov-Maslov dequantization, the transported
addition (x^{1/α} + y^{1/α})^α tends to max as α → ∞. On the tropical semifield R_max, x ↦ x^t is an automorphism for
every t, and these are CC's Frobenius Fr_t. That would give exactly isotropy R_{>0} at ∞, and it is the
characteristic-one counterpart of Lemma A. The notes' "archimedean Deligne-Illusie" question (§12.1) treats the same
limit point as a reduction. Whether that fibre is a characteristic-one object is unknown: the notes call its analytic
ring "quite mysterious".

## 4. What "the trace formula on N/R_{>0}" would have to mean (task 4)

**A candidate formulation (CONJECTURED as a target, not as true).** Construct:
- **(i)** a stack 𝒳 → N with an R_{>0}-equivariant structure, standing in for A_Q/Q^× over the "curve" N/R_{>0};
- **(ii)** a coefficient object 𝓕 on 𝒳 that is nonconstant, by §2.

The requirement is a Lefschetz identity

  Tr(F | RΓ(𝒳/R_{>0}, 𝓕)) = F̂(0)-type terms + Σ_v W_v(F).

Here the v-term is localized at the R_{>0}-isotropy loci of Lemma B: the limit fibres, with p^Z isotropy from Lemma A
and conjecturally R_{>0} isotropy at α = ∞. The transversal weight there is N_v of a coherent Lefschetz number, as in
Lemma C. This is Deninger's conjectured foliated Lefschetz formula, with N supplying the base and the closed orbits
supplying the periodic structure. RH would then need a positivity on top, which this memo does not touch.

**What blocks it.**
- **(D1)** The limit fibres are not described. Lemma B forces all of Connes's fixed-point data there.
- **(D2)** There is no coefficient object, no adelic point and no Q^× quotient. Putting Connes's L²(X) in by hand is
  circular.
- **(D3)** There is no trace formalism linking Q_v-linear coherent traces to real distributions in the Betti R_{>0}
  variable.
- **(D4)** There is no regularization: Connes's ∫' and his cutoff Λ have no counterpart.

**Fargues-Fontaine and twistor (ours; the sources say nothing).**
- **FF radius map (COMPUTED, modulo gluing the chart maps of Hauck Rem. 2.8 over a non-affinoid space).** On
  Y = Y_{FF,(0,∞)}, Hauck Rem. 2.8 relates the norm normalized by [p^♭] to the norm normalized by p through the
  function log|[p^♭]| / log|p|. That is the FF radius function κ, and φ^*κ = pκ. Since φ^*[p^♭] = [p^♭]^p, the map
  f_{[p^♭]} : Y → N_{0<|p|<1} = AnSpec Q_p × (0,1) intertwines φ with the exponent p^{±1}. It descends to
  X_FF → AnSpec Q_p × (0,1)/p^Z, a circle of length log p.
- **Same picture elsewhere (PROVED inputs).** The Tate curve G_m^{an}/p^Z over Q_p has Berkovich skeleton a circle of
  length log p, a classical fact. CC arXiv:2606.06604 Thm 3 realizes the periodic orbit C_p as the real locus of the
  complex Tate curve. FS give π_1(Div¹) = W_{Q_p}. All of these say the p-term lives on a Frobenius quotient. In N,
  Lemma A is the statement that makes that quotient intrinsic.
- **Twistor P¹.** It lives over gaseous R-algebras (Scholze's draft), so over the archimedean open point. By Lemma B
  it is the wrong place for O_∞ unless it degenerates to the α = ∞ fibre (SPECULATIVE).

## 5. Recommendation

Do not attempt "the trace formula on N/R_{>0}". On the defined part it is provably trivial (§2), and the needed
structure sits in fibres nobody has described. Next steps, in order:
1. **Write Lemma A up carefully.** Check the analytic-ring hypothesis on Frob_R and compute the R_{>0}-isotropy
   groupoid of perfect points of N_{F_p}. Feasible now from Hauck §2.
2. **Ask Wagner, Hauck or Scholze** what the α = ∞ fibre is, and whether it is characteristic-one. The owner writes
   the question; no LLM text should be posted.
3. **Check Lemma C's categorical trace** in nuclear Q_{p,□}-modules.

conjecture1_proved = False.
