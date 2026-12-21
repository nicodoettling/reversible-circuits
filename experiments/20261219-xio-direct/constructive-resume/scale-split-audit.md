# Q235 independent audit, Sections 1-4

Role 2 on 146675c with direct drafts.
[Q235](../scale-split.md), [Q234 audit](linear-deletion-audit.md),
[Q231 audit](owned-errors-audit.md), [ordinary convention](omission.md)
Section 1, [contract](../plan.md).
**Keep as a conditional transfer.** No blocking defect found.
The three inner comparisons must be on the full indicated tapes;
they do not authorize a new comparison with an exposed ordinary
opening in Section 4. There is no sufficiency claim for any
one of the three tasks by itself.

B: every fixed polynomial positive source bound on n wires,
NOT/CNOT/Toffoli on distinct wires (unordered controls, rightmost
first), bounded poly(N=2^n) generation, exact same-wire action
on every tape, one length Theta(N^(1-eps)), constant eps>0.
Negligible-in-N gap for the complete words and public fields
with both equivalent spellings even at unequal lengths, under
nonuniform poly(N) tests and poly(N) fresh calls. The bounds
here are only for a positive base at the signed interface.

## 1. Input sizes and pointwise identity

Keep b=ceil(h/2) for n/4<=h<=n-3, T=2^floor(b/65536),
W=2^floor(b/64), m=M/W^2 on M=2^(b+o(n)), l=T^2 per group,
T groups per subbank. Then k=T^12, delta=T^(-6),
p=k+l Rbase<=T^13, K=2^(1+2 floor(b/8)), k<=K
eventually. All dyadic draws have fixed lengths. W,M,N
and mW are bounded by fixed powers of k eventually.
The G in this proof is a fixed submatrix of D, not Q234's
private basis-generation matrix. P has p columns on each
tile. A slot of v has m W independent p-vectors; s has k
bits in total, not per tile.

Write N0=e B and N1=e* B*, independently generated with all
switches and unmasked right arrays, and use J for embedding
the first k columns of D. At a supplied Q234 input z,X,Y,
generate s,v,f,g,h,N1. There is no request for a factorization
of X, the original H,B or N0. The output XOR is pointwise

    (D z+A+h)+(A+B0)+(Y+D z+B0+h) = Y.

For genuine inputs the noise residuals are respectively
N1+f+h, N1+f+g and N0+g+h. Each is (235.1) with the full
correct tape, not just its individual bit probabilities.
The two f occurrences, both g occurrences, both h occurrences
and N1 are aliases. The a record is uniform by the uniform
z translation even given s. The b record is uniform by
the uniform v translation even given all original inputs.
These statements are about each marginal; a,b and the
Link variables are not sampled as independent across calls.

## 2. Full-input changes

All regenerations below concern genuine comparisons and range
over the other slots too. Before making a comparison, fix
which of the other positive procedures are already in Delete.
Supply them the zero replacements, not the true records, at i
when in that state. Generate all their other input data jointly.

* Global comparison supplies D, a, N1's full tape, f,h.
  Generate independent s,v,g and original H,B,e (including
  disabled entries and switches), and P once per tile for
  the group. Set z=a+J s and X=H B. Uniform translation gives
  the original law, including a and both uses of A. The
  Global printer alone does not need s.
* Link comparison supplies G,P,s,v,N1's tape,f,g. Use G
  literally in D and add K-k independent uniform columns
  once. Sample original H,B,e,z and independent h. Retain
  the same P also in the original Y. No later task gets
  an independent draw of the common G.
* Local comparison supplies P,b,N0's full tape,g,h, including
  the exact B with which X was formed in the parent law.
  Draw independent H to make X=H B, set v=b+X, and draw
  independent D,z,s,N1's full tape,f. This is the inverse
  order of a translation of a uniform *draw*, not a claim
  that X is uniform or that v is independent given b,X.
  In particular one should not draw a new B from the marginal
  for making the other occurrence.

The test's true record in each comparison is available to
this postprocessing even in the changed world. Each task
needs independent private issuance coins given its inputs.
The outside groups can be sampled given this D, reusing it
and generating fresh panels. At the Q234 interface the test
retains original P,H,B,e,z,X,Y, flags and any prescribed aliases.
The Q234 completion A_raw=P H+e uses the one original draw;
no fresh share of this array is supplied to the edge mate.
The upper stopped completion still has its original tapes,
while at a completed switch the actual simulation needs the
original missing *answer* only. These two situations must
not be interchanged.

## 3. Mask switches and the actual simulation

After all three changes, at slot i only the two uses of A,
the two uses of B0, and the unchanged original inputs and h
need to be carried. The transcript of each call is computed
from the actual smaller printer interface (answers, matrices
and records with the zero replacement). Its comparison test's
additional true record and noise tapes are **not** arguments
to the printer or passed out as fields at this level.

Use the independent ordinary binary decision input at k,
uniform matrix and uniform secret, rate k^(-1/2), polynomial
sample counts and enlarged nonuniform sizes in Q231. At M
samples use the ordinary matrix for G inside D, and translate
the response by the independently drawn N1 at i. Both uses
of A take this one result. In particular the original Y uses
D including G and is generated from the original z,X,e,B.
No s or f at i is needed. A fair response remains fair
conditional on the independent shift tape and dictionaries.

For each of the m W changes at W samples take the supplied
ordinary matrix as P_t[:,1..k]. Complete the p-k columns
independently, sample the extra p-k coordinates of v for
this column, and add their product to the response. At the
genuine endpoint this is the desired p-coordinate response
with noise delta, not p^(-1/2). At the other endpoint it is
uniform, independent even of the sampled extra coordinates.
Give the same resulting column to both occurrences of B0.
All other columns at this tile, all other slots, and all
uses in original Y and P use the actual matrix of the trial.
Make earlier switches fair and later ones genuine, in fixed
order. A different matrix for each use or conditioning on
a prescribed P_t would not justify this calculation. No use
is made of the k target mask coordinates or target g bits.

At completion, conditional on the original inputs and even
on h, the two outside answers are independent uniforms; their
sum with Y gives precisely the middle answer. Thus the actual
simulator can sample those **two** full tables first and set
the third by XOR. No z_i,X_i, fresh mask tape at i, noise
table of i or underlying factors are needed. This is total
even for arbitrary target Y. An unmarked implementation may
take the first zero record in the supplied array if present.
The discrepancy from using the designation and never inspecting
zeros in Real is covered by l 2^(-K) per invocation since a
second natural zero requires the corresponding z=0. On
unpromised inputs with several zeros this rule is still a
bounded operation on supplied data. With the explicit outer
designation use the two separate procedures and no such charge.

## 4. Costs

Only the three printers' literal fields, shared requirements
and fixed XOR implementation count. There is no publication
of fresh dense A,B0, f,g,h or the intermediate full answer
arrays just because they were used in generation. At the
Q234 price in each task a constant number of copies keeps
poly(n) M/T global, poly(n) T per group and poly(n) T^2
per subbank; the scalar exponent stays h-floor(b/65536)+o(n).
The three channels see the same full grid. If each special
slot has <=M/(4T) errors the XOR has <=3 M/(4T)<M/T;
no independence is needed and the thresholds are integral
eventually. Keep the final Q234 check, canonical corrections
and Real clear convention outside these positive changes.

With C=2^100, the total Q234 pre-correction Boolean charge is

    3/(2048 C)+eta_M+m W eta_W+2 l 2^(-K),

and honest overflow costs <=3/(4096 C)+l 2^(-K). The uniform
bounds 1/(256 C),1/(1024 C) respectively have slack. The
ordinary terms are for independent inputs to the two positive
changes, with no premise on the joint views. There is no
factor m W on a constant task gap, nor a repeated signed
expansion here. The original upper prerequisites, finite
size conventions and conditional exponents are as in Q234.
**First gap:** the actual full-publication comparisons in
the three smaller tasks.
