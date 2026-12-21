# A deterministic list for Q145 without a coverage hypothesis

21 December 2026 at 146675c. [Q145](../bundle-hits.md),
[checkpoint](bundle-checkpoint.md). **Unconditional direct
proposer. Beats blind coverage by a growing factor, but does
not meet (145.2).** In fact the gain is of optimal order as a
worst-case guarantee on *arbitrary supplied label tables*. That
last qualifier matters: the short-source hypothesis is absent
from this calculation.

## 1. Statement and parameters

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound s (including the three extra gates of Q145), positive
distinct-wire n-bit NOT/CNOT/Toffoli, rightmost gate first, N=2^n.
Let 0<beta<=1/64 and 0<lambda<=1/4 be fixed rationals. Use

    r=floor(beta n),  J=2^r,  k=floor(n/2)-2r,
    h=k-r,  H=2^h,  a=h-r,  L=2^a=H/J,  K=2^floor(lambda r).

Given any table B on h bits with r-bit values, the algorithm
prints <=K literal n-wire words of length <=L each such that

    Pr_(u,z)[B(u) in C(u,z)] >= (3/16) K t / J,

where t=Theta(log n/log log n) is explicit below. The answer
uses the prescribed XOR with the first r bits of z. Every
proposal actually acts by a shear on these bits and fixes
everything else, on all inputs. For Q145 use precisely the
common-table B(u)=A a(u) of (145.1), at the given F and A.
There is **no** change to the masks or to which entries share
them. The algorithm is deterministic bounded poly(N,s) from
the public data, so the complete answer laws, including the
questions, agree exactly for all equivalent inputs, unequal
lengths and repeated calls. These are proposed words, not
implementations of P. Return an empty list in the fixed
finite startup range.

All logs in the parameters are base two. Work at large n. Set

    w = largest power of two <= (log n)/2,
    ell=floor(w/32),   R=2^ell,
    t=floor(ell/(4 ceil(log2(ell+2)))).

We need a selector table with ell output bits on a input bits
at **less** than half a gate per input on average, including
all reversible overhead. The following construction gives it.

## 2. Literal dirty lookup

Write u=(v,i), with |v|=a, |i|=r. This i is internal to u,
not the original column index of the flat. Put b=ceil(2 log n) and
write v=(p,q) with |p|=a-b, |q|=b. For any table s(v) of
ell bits we implement y -> y XOR s(v) for an arbitrary dirty
ell-bit register y. The pricing includes uncomputation; no
zero inputs are assumed. In addition to v,i, the r answer
bits and y, reserve a-b+1 dirty bits for a scan and 2^w
dirty bits for a cache. These fit since

    a+2r+ell+(a-b+1)+2^w <= n-6r+ell+1+sqrt(n) <= n

eventually. All unused bits, including temporary borrows, are
restored.

Partition the 2^b q-values into groups of w in order. Fix
one group. For every w-bit pattern j let E_j(q) be zero
outside that group and the corresponding truth-table bit
inside. A cache operation toggles cell j by E_j(q) for all
j. Use an equality-controlled flip for each marked position
with NOT conjugations and a spare as in [Q24 Section 1](
../orbit-copies.md). The cost of **all** such cache changes
is polynomial in n since 2^w<=sqrt(n) and 2^b<=2n^2.

For each fixed p and output bit m there is an index j(p,m)
whose table is exactly bit m of s(p,q) restricted to this
group, extended by zero. The choice of cache wire encodes this
index in the word. With cache contents Z, we next implement

    y_m -> y_m XOR Z_(j(p,m))      simultaneously for all m.

Let d=a-b. Traverse the full binary tree of assignments to
p in depth-first order. At an edge to depth j toggle scan bit
c_j by c_(j-1) AND the literal of p_j specified by the edge.
Undo upon leaving the child. At a leaf p' toggle each y_m by
c_d AND Z_(j(p',m)). These are literal Toffolis. For the zero
child invert p_j before entering and restore after exiting,
so no negative gate is printed. Do the entire traversal again
with c_0 toggled and then restore c_0. Everything used by
the controls has the same initial value except the root bit.
At each node the difference between the two traversals'
active c_j is the indicator that the actual p has that
prefix, by induction. Therefore only the actual leaf survives
the XOR, including with arbitrary initial scan bits. One
traversal costs <=(ell+6) 2^d gates: four edge Toffolis and
two NOTs per internal vertex and ell Toffolis per leaf.

Run this two-traversal read on the initial cache, toggle by
all E_j, repeat the read and restore the cache. This contributes
the desired bits on the group only. After all groups the price
for one complete dirty selector is at most

    4 (ell+6) L/w + poly(n).                                    (C1)

In particular there is no O(n) overhead per address and no
clean table register. The logarithmic choice of w gives ell
of order log n while keeping all subset patterns in the cache.

## 3. Random codewords with cheap decoding

For each i independently take an r by ell fair binary matrix
G_i and a fair r-bit offset b_i. The R codewords indexed by
ell-bit j have values

    c_j(i) = G_i j + b_i.

For every i two different indices give independent uniform
r-bit values: their difference is uniform and the offset is
independently uniform. Thus **pairs of entire codewords**
are independent. We need no stronger property. The codebook
is shared across all v; s(v) chooses a different codeword
in each bin. To print c_(s(v))(i), add G_i y to the answer,
apply (C1), add G_i y again, undo (C1), then add b_i.
Testing i in every controlled XOR costs poly(n) J in total
with a spare. Linearity in y is what permits a dirty index.
The answer's initial value is precisely the prescribed XOR
mask. An initial and final fixed wire permutation cost O(n).
The literal price is

    8 (ell+6) L/w + poly(n)(1+J) <= L

eventually, since 8 ell/w<=1/4, w grows and a-r is linear.
In particular decoding does not replicate the large selector
R times.

## 4. Deterministic gain, accounting for prior list entries

Construct one more proposal at a time. Stop if already covering
>=H/4 rows u, which exceeds the claim eventually. Otherwise
at least L/2 bins v have at least J/2 uncovered slots i. In
each such bin designate exactly J/2 of them by fixed order.
For a fixed bin a single random codeword from Section 3 hits
the prescribed labels on a Binomial(J/2,1/J) count of these
slots. Let p0 be its probability of reaching t. Then eventually

    p0 >= (1/4)^t / (4 t!),        R p0 >= 1.

Indeed take the term at t, use J/2-t>=J/4 and
(1-1/J)^J>=1/4. The log loss is at most
2+2t+t log t < ell eventually. Let Z count the codewords
reaching t in this bin. Set c=1/(2 R p0)<=1/2. For every
nonnegative integer Z,

    [Z>=1] >= c Z - c^2 Z(Z-1)/2.

At zero both vanish; the quadratic on the right has real
maximum (1+c/2)^2/2<1. Its expectation is at least 3/8 by
pairwise independence. Sum this quadratic over the designated
bins, without assuming independent bins. Fix every entry of
the common matrices and offsets in order of largest conditional
expectation with deterministic ties.

An exact conditional expectation is cheap in the stated input
model. For one or two particular codewords at one slot,
the success events are affine equations on remaining fair
bits. Compute each individual probability and their joint
probability by binary elimination; subtraction gives the four
cases. Slots remain independent because the revealed data are
specified entries. Convolve success counts up to t (absorbing
larger counts at t) and sum over ordered distinct pairs and
single indices. Conditional choices do not require enumerating
entire r by ell matrices. All loops including all K rounds,
bits, bins, pairs, slots and count states have polynomial-in-N
length; common dyadic denominators use only polynomially many
bits, and p0 is an explicit binomial sum.

The resulting codebook permits at least t new hits in at
least (3/8)(L/2) bins. Choose a best index per bin for the
actual uncovered slots. Update the covered set using the
complete table. Over K steps we obtain the claimed coverage;
overlap of the K words on all already covered slots is harmless.

## 5. Scale and first gap

At fixed lambda>0 we still need approximately J^lambda
in place of t. The remaining gap is exponential in n.
The selector and the codebook alone do not exploit a short
source path.

For perspective, even allowing **arbitrary** positive words
of price L and arbitrary dependence on z, there are supplied
label tables for which no list gives more than O(K t/J).
This is just a counting check on arbitrary data. Choose B(u)
iid uniform on J labels. For a fixed word the fraction Y_u of
z it gets right is in [0,1], independent across u with mean
1/J. By convexity E exp(v Y_u)<=1+(exp(v)-1)/J for v>=0.
Thus Pr[sum Y_u >= q L] <= (e/q)^(q L) for q>=1 by v=ln q.
There are at most (n+2)^(3(L+1)) words including shorter
ones. Taking q=ceil(32 log n/log log n) makes their union
bound less than one eventually. Sum the individual hit rates
over any list. These arbitrary tables are **not** asserted
to come from Q145 on short inputs. The count is why a
general proof still needs information about the source or
the structured origin of its labels, even for one-sided hits.

## 6. Checks

At 146675c with the experiment delta, standard library Python
3.14.4, no randomness:

    python3 -B experiments/20261219-xio-direct/discovery-resume/check_bundle_source.py

[Script](check_bundle_source.py), [raw counts](bundle-source-results.json).
On a 16-entry table with two-bit answers, two-bit p and q,
two groups of two q-values, four cache cells and three scan
bits, all 8,192 input and dirty assignments gave the exact
XOR and restored all scan and cache bits. With two-bit
indices and output labels, checked all 12 ordered pairs,
4,096 dirty decoding cases and 65,536 two-slot outcomes
against the quadratic estimator at t=1. These are local
identities; the finite widths are not the asymptotic price
parameters. For the other search in [bundle-paths.md](
bundle-paths.md) see the last paragraph there.
