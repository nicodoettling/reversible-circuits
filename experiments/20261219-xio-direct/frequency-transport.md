# Q142. Grouping by frequency and protecting two labels

21 December 2026. **Author proof of a stronger constructive
transfer. The general source of experiments is open.**
[Contract](plan.md), [Q141](prefix-laws.md), [Q134](component-probes.md),
[Q137](rectangle-union.md), [Q24](orbit-copies.md).

Instead of signed predictions on individual bits of both orientations,
ask for a signed signal on the **whole image**, in just the forward
direction. This permits signal N^(-1/2+eta) rather than the
N^(-1/4+eta) in Q141. All literal copies are charged. A candidate
permutation need not agree with the desired permutation on any
specified positive fraction of inputs.

## 1. Sufficient task and conclusion

Use N=2^n, any fixed polynomial bound s on n-wire positive
NOT/CNOT/Toffoli words (distinct wires, rightmost gate first).
Let P be the given endpoint. Fix rational 0<eta<=1/16. Set

    d=floor((1/2-eta)n),   W=2^d,    m=floor(eta n),    D=2^m.

Construct from the table P and public parameters a signed word
experiment as in Q141 Section 1. Allow maximum path length
L<=N^(eta/4). Use p and u for the unsigned and signed masses:

    p_xy = Pr[Q(x)=y],       u_xy = E[sign * [Q(x)=y]].

Here every Q is a permutation on the original n bits. Require

    u_(x,P(x)) >= 1/W,        u_xy <= 1/(4W) if y != P(x).       (142.1)

A signed representation of the permutation matrix of total
absolute path weight <=W suffices, by normalizing the absolute
weights. In particular this gives a different test in Q141
Section 5: if its absolute expansion bound is <=W/2, then
entrywise error <=1/8 **with the normalization chosen as W/2**
suffices. Fill out unused mass with cancelling identity terms.
An input spelling by itself has total weight one but does not
give a table-only algorithm.

**Conclusion.** On passing tables a deterministic bounded
poly(N,s) compiler prints the identical positive word on every
spelling of P, at eventual common length 2^floor((1-eta/400)n)
on n wires. This is exact and gives zero gap for the complete
word, including unequal source lengths, known sources and any
polynomial number of calls. On a failed test there is exact
verified fallback but no comparison claim. No security premise.

## 2. One deterministic ordered list of trials

First work with independent draws. For K=4096(n+1) take K W^2
draws (Q_i,sign_i). For every x,y let f be the frequency of
image y on x in the first H=K W draws. For each dyadic scale
r=2^j/W with 0<=j<=d put

    q_r=K/r,        t_r=K r W^2,        q_r<=H<=t_r.

Impose these conditions simultaneously, writing p=p_xy, u=u_xy:

1. If p>=1/W then p/2 <= f <= 3p/2.
2. If p>=r/2 then at least one of the first q_r words gives
   y on x.
3. If p<=4r then the signed mean for x,y in the first t_r
   draws differs from u by at most 1/(4W).

For a single unsigned or signed summand Z, E Z^2=p. For
|a|<=1, E exp(a(Z-E Z)) <= exp(a^2 p), by
exp(v)<=1+v+v^2 on [-1,1]. For (1) use a=+/-1/4, giving
failure <=2 exp(-H p/16). For (2) the miss probability is
<=exp(-K/2). For (3) take a=+/-1/(32 r W); either tail
is bounded by

    exp(t_r (-1/(128 r W^2) + 4r/(1024 r^2 W^2)))
       = exp(-K/256).

Thus the expected number of failed requirements is <1 after
summing even over all N^2 pairs and all levels, eventually.
There is no conditioning of one guarantee on another.

**Derandomization.** Compute p,u by the expectation recursion
of Q141 with and without signs. Fix one path at a time and
one outgoing edge at a time, always minimizing the conditional
expected number of failures. For one x,y the future complete
draws contribute independent values +1,-1,0 of respective
probabilities (p+u)/2,(p-u)/2,1-p. Their unsigned counts count
the nonzero values. Compute each individual event probability by
ordinary count convolution, accounting for its own prefix length.
The partly fixed path has its own three probabilities calculated
by the cached suffix matrices with the current prefix and sign.
An event using only earlier draws already has value zero or one.
No independence between different requirements is needed. Fix
ties publicly. A graph with rational probabilities of total bit
length poly(N,s) gives a common denominator for any one path
dividing the product of edge denominators. Taking powers to at
most K W^2, with a possible further partly fixed draw, still has
polynomial bit length. This proves bounded deterministic work
and zero failed requirements. Reusing the **same** list at all
levels is intentional.

## 3. A unique selected occurrence with quadratic total price

For candidate i<=q_r, on x let y=Q_i(x). The program accepts
at (r,i) precisely when:

* r is the largest scale <=f, defaulting to 1/W when f<1/W;
* i is the first index giving y on x;
* the signed mean for x,y through t_r is **strictly** greater
  than 1/(2W).

These tests in the printed circuit do **not** use P, p or u.
An index beyond q_r is never tested at that scale. If p<1/W,
then p<=r. Otherwise f>=p/2 and f<=2r at the assigned scale,
so always p<=4r. The signed test eliminates every wrong image
by (142.1) and (3), even with negative votes or equality at
the threshold. For the true image p>=1/W and r<=3p/2, also
in the default case. Thus (2) supplies a candidate and (3)
makes it pass. There is exactly one accepted occurrence across
all indices and levels, even with repeated words.

Fix one input prefix c of m bits and take the suffix z as
context. For every needed k, form the predicate

    [Q_k(c,z)=Q_i(c,z)].

By Q134 and balanced AND of the n bit comparisons it costs
(L+1) 2^o(n) gates as a conditional triple on specified prefix
labels. The original points (c,z) are an affine injection of
the context. Use the small-modulus sign construction of Q141
Section 3 for the frequency comparisons, first occurrence
(no earlier equality), and signed count. These are thresholds
on sums of <=t_r such predicates with known signs and integer
bounds, including subtraction of constants. The dyadic bounds
are integral here; rational comparisons could be cleared by
O(n)-bit multipliers. There are only constantly many tests
per occurrence. A specified triple on any three prefix labels
conditional on acceptance at (r,i) therefore costs

    (L+1) t_r 2^o(n).

The important sum for one c is

    (L+1) 2^o(n) sum_r q_r t_r
       = (L+1) 2^o(n) (d+1) K^2 W^2.                            (142.2)

Using the longest count on every candidate would instead pay
a third power of W. No assumption of equal frequencies across
inputs or of a favorable class known before printing was made.

## 4. Transport by guarding the actual gates

Having a scalar decision for each occurrence is not the same
as being able to apply its n-wire word conditionally. Here is
a way to use the word unconditionally and still transport the
right points. For each prefix c pick two distinct helper
prefixes a,b different from c. The slots with these prefixes
are ordinary points of the same domain. For each occurrence
let Z_i be the word Q_i modified as follows: in every gate
omit the two-point swaps touching either helper region.

The modified gate has a poly(n) positive same-wire implementation.
If the target wire is outside the prefix, require that the prefix
is neither a nor b. For a target in the prefix, the other m-1
positions must agree with neither of the corresponding deletions
of a,b. Thus the additional predicate does not use the target.
The complement of at most two strings partitions into O(m)
disjoint prefix tests by splitting at their first differences
(or using their binary trie). Intersect with the original
controls and discard conflicts. At most m+2 controls occur,
so there is a spare for the positive borrowed-bit implementation
of Q24 for large n. Negative literals use NOT conjugations.
The completed Z_i fixes both helper regions pointwise. It
agrees with Q_i on any input whose **whole original trajectory**
avoids those regions. This condition includes both ends.

For each (r,i) print its conditional triple

    ((a,z), (c,z), (b,z))

simultaneously on the accepted suffixes. Conjugate the completed
program by Z_i on the left and its inverse on the right, with
no control on Z_i. Multiply these conjugates in a fixed order
to give V_c. Charge the modification and both copies of Z_i
in (142.2), increasing the polynomial factor only.

Call x=(c,z) bad if the trajectory in its **uniquely selected**
original word touches a helper prefix. For each c choose a,b
minimizing this number, by table scans after all paths have
been fixed. For a uniform distinct pair avoiding c, any visited
prefix other than c is included with probability 2/(D-1).
Hence for bad counts e_c,

    sum_c e_c <= 2(L+1)N/(D-1).                                 (142.3)

There is no factor for the number of trials. Unselected paths
may visit the helper regions arbitrarily often.

Compare V_c with V_c* obtained by dropping exactly the bad
triples, after conjugation. Each dropped triple has support
three, so their total Hamming cost is <=3 e_c by bi-invariance,
even if they collide with good operations. The good triples
are ((a,z),P(c,z),(b,z)); they are disjoint by bijectivity
of P, avoidance of the helpers, and uniqueness of selection.
Thus V_c* sends each good primary copy (a,z) to P(c,z). It
need not be printed. We do not assume Z_i agrees on any of
the discarded points or that a third register starts clean.

## 5. Conjugates and length

For each suffix coordinate j flip it only on prefix a, denoting
this word by S_(a,j). Print the product over c of

    V_c S_(a,j) V_c^(-1),

using that c's helpers. For V_c* this has the intended action
on the images of every pair with both inputs good. Each bad
pair costs at most four points by comparing transpositions
before multiplying. Reinstating the two V_c costs at most
6 e_c more. Thus the product differs from P T_j P^(-1) on at
most 10 sum_c e_c points; T_j is the unconditional flip. It
does not matter whether the temporary labels for different c
overlap. Repair the exact even residual by Q24 Section 1.

The literal price per conjugate, counting every copy, is at most

    (L+1) 2^o(n) (D W^2 + N/D)
       <= N^(1-3 eta/4+o(1)).

Take k=floor(eta n/2) and d0=floor(k/100). This meets the
Q24 Section 2 assembly price poly(n) N/2^k, with more than
d0 available suffix directions. Apply it to P^(-1), since
these are P T_j P^(-1), then invert the resulting word.
Its cost poly(n)(N/2^d0 + 2^(28d0) N/2^floor(k/2)) fits the
declared length with slack. Only the deterministic parts of
D2 and D2.1 at the hashes in Q24 are used. Verify all images,
use the two- and five-letter padding identities and public
max with s(n)+6 for n>=2 as in Q32. Use the same fixed finite
conventions, n=0 empty, n=1 shortest with its parity exception.
All table work, trial selection and word operations are bounded
poly(N,s). For an eligible public experiment all large cases
succeed deterministically; the finitely many others can use
common canonical enumeration.

## 6. Check and first gap

From 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/check_frequency_transport.py

[Script](check_frequency_transport.py), [raw counts](frequency-transport-results.json).
The scale inequalities were checked on 71,705 count cases.
The finite lists use 16 periodically repeated entries, W=8,
K=16 for these examples only, with seven pairs of opposite
votes and two positive copies. All four scales are used. On
4, 6 and 7 wires the check tries 31,356 choices of helpers
across the prefixes and examples. It includes 32,044 bad
trajectory occurrences over those choices, tests the protected
products and their discrepancy bounds, and checks 45 completed
conjugates with repair. These are permutation-level identities;
this does not test the asymptotic count constants, prove the
word synthesis dependencies or establish (142.1) in general.

The [independent review](discovery-resume/q142-audit.md) found
a non-strict comparison in the first script, not in the proof.
The corrected check uses strict comparison and includes the
reviewer's identity/NOT boundary example, accepting only identity.
The original counts did not change.

**Remaining obligation.** Produce the experiment of Section 1
with adequate signed signal for every input from public data,
or prove an appropriate alternative comparison. A law directly
using the supplied private word, even if it gives the right
matrix, does not furnish the needed public graph. This proof
uses only a deterministic table-to-graph algorithm, not a
claim that approximate equality of a publisher's output
matrices implies indistinguishability of its graph.
