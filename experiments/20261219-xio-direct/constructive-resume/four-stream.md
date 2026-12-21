# A four-stream version, with no garbling in the leaf

20 December 2026, Role 2. Addendum to the [two-hole proof](report.md).
**Conditional reduction, issuer unresolved.** Same December B and
dependencies. This replaces the private universal-formula input of
Section 1 of the proof by four ordinary seeds. It uses the quadratic
records of [frame-stream](../binary-route/frame-stream.md) Sections 2-3
but not its issuer, programmed columns or two-mode hypothesis.

## 1. Sufficient read

Use a,b,I,J,r,w as in the proof. Let L be the least power of two
>=J n^2. Let R expand w uniform bits to L by the same fixed number
of ordinary generator compositions, of locality <=t. Let E be a
public power of two covering the number of frame records in Section
3 below, E=2^o(n), and M=EL. Write G for a **direct product** of
E independent copies of R: the input is Ew bits, and the M-bit
output is in E consecutive blocks. This costs <=E eta by ordinary
hybrids for a fresh uniform input. Neither its local predicate nor
its input refers to a formula. Use pointwise products and XOR:

    A(x,y) = G(x) G(y),
    H_k(x,y,p_1,...,p_(k-1)) = A(x,y) + sum_j G(p_j).

Use [report](report.md) Section 2 **only with k=3**, four
independent uniform strings of Ew bits per slot. Thus a real
batch and its complete simulation with one table missing must
achieve the same two constant bounds, with d=2 max(1,t),
B=2^(2d+1)-1, P=5B and C=2^(10P+30). More explicitly the
Boolean comparison given all inputs and the uniform target slot,
and the probability of more than floor(M^(7/8)) errors in that
slot, must each be <=1/(16C). The bank still has the two menu
prices M^(7/8) 2^o(n) global and M^(1/8) 2^o(n) per batch.
Here and below Sim receives the missing slot's **answer table**
and all companion keys but no missing key. This is a task for
algorithm design, not an additional cryptographic premise.
The verification and direct fallback in the proof fit since
Ew=2^(b/2+o(n)). There is no per-block simulation: a publication
and its one missing table cover all E blocks **at once**.

## 2. Using two pads rather than three

In Sections 3-5 of the proof change the arity cap to

    K = 7 (2^(d t0+1)-1),   t0=ceil(log2(log2(n+4))).

This is still odd and polylog(n); the same recurrence reaches K.
Each child of arity parameter k has one product position and
k-1 pad positions. Two pads are used for independent incident
**G** edges. There are exactly k-2 tracks left, one for products
and k-3 for pads. At the next height k'<=5(k-2), make a list
of the parent product followed by its k'-1 pads and add duplicate
pairs of its first pad to fill the list. Put the first five
entries on the five B-intervals of the product track; every other
track receives only pads. On the first interval share the two
product arguments independently. For a pad p assigned to a
product interval use

    G(p) = A(p,p)

and share the **two copies independently** with the same
constant p. For ordinary pad intervals share just one input.
All polynomials here have degree <=2 as before.

For fixed p and fixed nonzero point, the two diagonal evaluations
are independent uniform **inputs**, not two copies of one input.
For two distinct points the four are independent, by the rank
calculation of Section 3. Their product sum over the punctured
cube is nevertheless exactly G(p) by degree <=2d. Thus both
input interpolation and the exact sum are unchanged. In
particular at k=3 the four pads of H_5 all fit alongside the
one product on the five intervals, although the two child pad
ports are entirely occupied by edges. The proof of (1)-(2)
uses only these properties and fresh ordinary edge switches,
now at cost E eta instead of eta. It gives the same N^(-12)
fixed-batch comparison and <=N^40 list length up to H_K.

## 3. Top graph and physical read

Here are the features of the cited records that enter the proof.
For each scalar invocation pick b fresh public w-bit seeds and
give each address l in [L] the b-bit name formed from their R
outputs there. Use the first address of each name, or a fixed
dummy if absent. For coverage only, replace the b output strings
by uniform, charging b eta + J exp(-n^2) for possible failures.
This event needs no seeds. In the actual publication comparison
keep the real seeds, all names and representatives throughout.

Convert the fixed universal formula into a five-state product
of m=2^o(n) permutation matrices by the group rules of the
proof, with m>=2. Every letter is constant in a row or chosen
by one public name bit. Choose T=ceil(2^25 n^2) candidate 5 by
5 binary matrices at every inner boundary; endpoints are fixed
identities. Each entry of each candidate is an independent
private R stream. Use as records all entries of the candidate
Grams U^T U and adjacent transitions U^T L_i V for constant
letters. For a public letter with choices L_i(c), c=0,1, use
both

    U^T L_i(c) V + (name_bit + c) D_c,

where D_c has independent fresh private R entries per occurrence.
Take E covering the resulting O(m(T+1)^2) scalar records.
Write F0=O(m(T+1)^2) for the number of private streams per row.
Each scalar record is the XOR of at most seven products of R
streams: five for the permutation, two for the pad. Fixed
identity endpoints give linear entries, represented diagonally.
The universal schedule fixes all positions irrespective of the
source. Fill each record, including blank blocks, to seven
products with pairs of zero **arguments**; for each such term
correct by the known R(0^w). For a blank block all seven are
fillers. This correction does not require R(0^w)=0. Concatenate
the seven pairs across E blocks to obtain exactly seven pairs of
G arguments. Their XOR of products is the desired table up to
the public correction.

Use the complete graph of Section 6 with **seven** disjoint
groups of 2^(d t0+1)-1 vertices. In each group share one pair
of concatenated inputs independently by the degree <=t0
polynomials there. Each vertex receives its product pair and
K-1 incident G edge inputs. This realizes H_K. The XOR is
the seven-product table. For fewer than q old exposures, q<t0, the argument
of Section 6 applies in each group, even when original pairs
overlap or repeat: coefficients are fresh. Ordinary edge and
fresh H_K switches cost <=E eta each, the latter by one
independent pad. Every completed term now reads the target row
through its **entire** seven-product table. No product of E
signed lists occurs.

At this point replace only that row's F0 private streams by
fair tables in each completed term, charging <=F0 eta times
the polynomial branch count. For each address and two equivalent
lists take Q_0=I and Q_i=(L'_i)^(-1) Q_(i-1) L_i. Then Q_m=I.
Multiplying all boundary-i candidates on the left by Q_i
preserves the independent fair law, every Gram and every active
transition; the inactive matrices are independently padded.
The equal law is joint over **all** addresses including unused
and duplicate names, conditional on the actual public data.
This gives the same row telescope even with the public name
seeds disclosed. No real private generator seed remains in a
completed term except through its stream.

For reading choose the first candidate with Gram I per boundary
and take the transition for the actual name; the intervening
matrices cancel because an orthogonal square matrix has inverse
its transpose. With fair entries a specified identity candidate
has probability 2^(-25). The event that any row, boundary or
address lacks a candidate is bounded by

    I (F0 eta + L m exp(-n^2))

using ordinary switches for that event alone. Together with name
coverage this is negligible. Use a fixed default and **verify
the complete scalar control** on every address and state before
release, using the fixed-length clear formula fallback in case
of error. The two sides of the comparison pay the two failure
probabilities; there is no conditional-on-success switch.
This restores exactness on every tape.

In each block restrict every control table to the public
representatives before packing. This still gives one common
J-entry column per alternative and block. Choosing the first
valid matrix and multiplying the selected transitions has
depth O(log T + log m)=o(n), by balanced conjunctions, selection
and matrix products. All E blocks and decoder copies cost
2^o(n); precomposition is the same in all batches. Section 7
of the proof therefore applies with unchanged xi, final length,
labels and fresh-call bounds.

**Limit.** This variant isolates a uniform four-stream task
for an ordinary direct-product generator; the argument does
not reduce a joint publication to independent single-address
or single-block releases. Constructing the joint algorithms
with the Section 1 estimates remains open.
