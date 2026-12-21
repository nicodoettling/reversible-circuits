# Move all BP priorities inside the spelling-dependent frames

Role 2, 146675c with direct drafts. [Contract](../plan.md),
[BP and ordinary array](../binary-route/array.md),
[record publication](../binary-route/frame-stream.md).
**Shorter conditional comparison transfer.** The new step uses the
actual program for the given spelling. It is not a reconstruction
from its endpoint. The root priorities need neither a punctured
comparison nor a hybrid over input addresses. I use the five-stream
version to give a simple bound with negligible errors and no
signed-list factor. Its initial publisher remains missing.

## 1. Generate one frame problem per transition entry

Use the notations of the BP note: n/4<=h<=n-3,
N=2^n, l=ceil(log2(n+2)), M0=2^ceil(n/l^7), W=2M0+8,
T=16M0^2+4M0+6, F=T W^2. The private input is a padded acyclic
deterministic bit BP with <=M0 nonterminals on h address bits.
Use exactly the forest permutation construction there to get
chronological P_1,...,P_T with endpoint a fixed triple or I.
Each factor is constant or a one-bit choice, including the
specified constant factors. Use a fixed start and fixed labels.
Equivalent BPs therefore have equal **whole** products addresswise.

Take b=ceil(h/2), I0=2^(h-b), J=2^b. Within each row draw one
fresh independent seed of the ordinary full bit array in Section 2
of the BP note. At column j use distinct 4n-bit indices

    (j, i, v, t),  i in [T-1], v in [W], t in [n^2],

padded injectively; b+log2(T W n^2)+O(1)<4n eventually.
Rank the W priority strings at each i, breaking ties by index,
giving sigma_i; take sigma_0=sigma_T=I. The new issuer uses the
private circuit for the bits of

    L_i(j)=sigma_i(j) P_i(row,j) sigma_(i-1)(j)^(-1).          (1)

There is just one ordinary array evaluation per priority bit,
not a frontier tree. The rank, endpoint conventions, selection
and fixed pair of row and column coordinates all use fan-in-two
depth O(log^2 n + log(M0+2))=o(n): compute individual comparisons,
add the indicators with carry-save then parallel carries, select
the one-bit BP factor by a multiplexer, and OR the W^2 possible
index pairs. Unfold to a fixed universal formula for each entry.
**The seed bits are private constants in the row**, as are BP
description bits. Only j is selected by public address bits.
Do not use a private priority bit as if it were a public selector
in a frame record, or release either its value or its seed.

Use independent frame and record randomness for each of the F
formulas, with the public representatives of frame-stream Sections
2-4 (a single common public name map suffices). Use its
R:k -> M, k=2^floor(b/2), M the next power of two >=J n^2.
Thus all entry records still use at most seven products of the
**same** R. The priority circuit changes the list of private
constant letters and its public length, not the degree of any
issued record. The expanded five-state lengths are 2^o(n).
This is a construction with a missing bottom step, not a call to
an obfuscator for (1).

## 2. Compare through the actual list of tables

Write eta for the ordinary R gap, eps_H for (A1) of the BP
note at enlarged budgets. Only the full array law is needed
for these priorities, from that note's ordinary decision input
at the stated dimensions and nonuniform budgets. No assumption
on a punctured array is used. Use the independent ordinary
local generator input and the conditional publisher goal of
frame-stream Section 1 item 1; b_* denotes its **amplified**
fixed-input comparison error, not its starting constant.
All gaps below are at polynomially enlarged sizes. Let V and
F0 bound the numbers of top vertices and private frame/pad
streams **per entry per row**, respectively, as counted in
that note; both are 2^o(n). Use T0=2n^2+1 copies.

For a single row apply the programming, switch to marked keys,
and spanning-tree split of frame-stream Section 4 to **every**
entry, before attempting to change any priority. This costs
<=F V (2 eta+T0 b_*) on this side. Retain the real other rows
and regenerate them under the resulting shared public columns
and banks. Replace all the private frame/pad streams of this
row at cost <=F F0 eta. Given the public names and all the
entry bits (1), this row can now be generated without its
private circuits or priority seed:

* For each entry at each position use, in the proof only,
  identity letters followed by I or the designated cycle
  giving that entry's bit. At a public-selector slot specify
  the required active letter and any inactive letter. This
  specifies matrices for sampling records, not a replacement
  formula sent to a compiler.
* Generate fair candidate matrices, their Grams and active
  records, and independent uniform inactive records. For
  lists of the same product at this position use the running
  quotient Q_i of frame-stream Section 3: its ends are I
  and changing U_i to Q_i U_i preserves Grams and all
  active records. Every inactive pad is separate. This proves
  the claimed joint law even for repeated and unused names.
* Given these records, make the uniform splits of the
  programmed columns with the known marked-key adjustments
  and the fixed filler corrections. Regenerate everything
  printed from them. The original component seeds and all
  their repeated uses have gone. In particular do **not**
  substitute with only one entry gone when the other F-1
  still use the priority seed.

Replace the one row priority array by a fair array for eps_H,
not J eps_H. The reduction can evaluate (1) on its entire
challenge without any private seed. On the no-tie event at
the J actual columns all internal permutations are iid uniform.
Each column is used consistently across duplicate names. For the
other private BP set

    sigma'_0=I,  sigma'_i=L_i sigma'_(i-1) (P'_i)^(-1).

The last mask is I by equal whole products. The transformation
on the internal masks is bijective by reversal and keeps the
entire (1) array identical. It is used at the level of random
permutations, not inside the keyed array algorithm. Charge
<=J(T-1)W(W-1)2^(-n^2-1) for ties. Undo all changes for the
other spelling. This proves a one-collection gap at most

    I0 { 2 [F V (2 eta+T0 b_*) + F F0 eta + eps_H]
           + J (T-1) W(W-1) 2^(-n^2-1) } + fail_0 + fail_1.    (2)

The replaced row can be different in every hybrid; neighboring
rows retain their own actual seeds. There is no simultaneous
simulation of all rows from tables. In particular the row
simulator changes the shared columns needed to regenerate peers.
It is not a table-only compiler.

## 3. Price, correctness and limits

Use the record majority and Gram decoder without any intermediate
spelling-dependent correction. Name coverage fails with probability
<=b eta+J exp(-n^2). Failure of a required Gram over all entries
is <=I0 F (F0 eta+M m exp(-n^2)) for the maximum inner list length m.
The final record votes fail with probability <=I0 F V M exp(-Omega(n^2))
by the fixed-key, fixed-public-column accuracy and fresh copies.
These sum to a bound on each honest fail term if verifying the
actual entries on all addresses and five states. On any failure
the original outer algorithm can fall back to the padded
original word; compare first with a dummy. Priorities tied by
index always give real permutations even on failing tapes.

For leaf saving gamma in the five-stream task the price per
entry is <=2^o(n)(I0+J) M^(1-gamma), hence below
2^((1-xi)h) eventually for any fixed rational 0<xi<gamma/2.
Reuse the actual F supplied entry programs with the pins and
conditional triple construction of (A3). This costs
O(n 2^((1-xi)h) T W^3) per BP-controlled triple. Thus the
[outer transfer](../review-q9-q11/outer.md) can take any
0<chi<min(xi,1), alpha=chi/(2+chi), lambda=alpha/3 in its
transition accounting. The outer grid, mask coins and separate
shuffle input are unchanged; in particular I have **not**
eliminated the exterior punctures. Its final conjugate recovery
and finite padding apply with their stated slack. All input
words, labels, public data and their polynomial-time
postprocessing are covered by (2); telescope polynomially many
fresh outputs only after a negligible entire-word bound.

The unaltered leaf task still requires a genuine short algorithm
comparing the two programs given both keys. No such algorithm
is assumed here. This saves the BP priority puncture, the
threshold selector in the private formula, and the address
telescope at that handoff, not the bottom comparison itself.
