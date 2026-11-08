# Proposed edits (not applied; track "he" may only write in its own directory)

## Z5 memo, section 4.2, bullet "M3 (the Hodge index theorem)"
Replace
  "The arithmetic Hodge index theorem (Yuan-Zhang Thm 1.1/1.3) is a theorem -- about X -> Spec O_K; Spec O_K is the base and
   the sign is imported from Neron-Tate positivity and the special fibres (2.5). For the square ... there is no base scheme, no
   special fibre and no height; the mechanism does not transcribe."
by
  "The arithmetic Hodge index inequality for X -> Spec O_K follows from He's theta-RR (2512.01811 Thm 2.8, Def 2.5) + Bost
   positivity + Banaszczyk's lattice bound at bounded rank + the product formula on one horizontal curve, with no height, no
   Zariski lemma and no ample class (next1104/he/MEMO.md Theorem T, PROVED unaudited, S3 FROM MEMORY). The sign is the product
   formula; what the square lacks is upstream of the sign: integral section lattices of bounded rank on the degree-0 classes and
   the RR identity with M1's pairing as quadratic term (MEMO 5, (W1)-(W3)). M3 collapses into M1 + finite genus."

## Z5 memo, section 4.3 table, row (A)
Append to the "on zeta: what is missing" cell: "mechanism transcribes (Theorem T); missing = (W1) lattices, (W2) bounded rank
on degree-0 classes, (W3) RR identity; sign = product formula on the diagonal (present)."

## KT_INDEX
Add a line under the M3 / Hodge-index entries: "KT-HE (next1104/he): theta-RR of He's shape => Hodge index, Theorem T;
closes the 'no theta analogue of effectivity' objection (SCOUT rank 2, ff1/B 3.4) by bounded rank + product formula; the open
content for the square is (W1)-(W3), not a sign axiom. Not progress on RH."

## project_rr_square_lean (memory) cross-reference
"The Lean `hodge_index` degree-bound axiom h0 <= beta(deg) is realised for theta invariants by Bost Cor 3.1.2 + scaling:
h^0_theta(E) <= C_r + r log^+(1/lambda_1(E)) at bounded rank r (next1104/he/MEMO.md Lemma 6.1)."
