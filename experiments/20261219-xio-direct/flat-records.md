# Q233. Linear records with local invariance and polynomially many buckets

21 December 2026 on 146675c with direct drafts.
[Q232](line-syndromes.md), [its review](discovery-resume/q232-audit.md),
[Q231](owned-errors.md). **Unconditional forward identities inside
that conditional transfer. No proof of the whole publication gap.**

Keep comparison B: every fixed polynomial source bound on n-wire
positive NOT/CNOT/Toffoli words (distinct wires, rightmost gate
first), bounded poly(N=2^n) generation, exact same-wire action
on every tape, fixed length Theta(N^(1-eps)), constant eps>0.
Require negligible-in-N gap on the whole words with both
equivalent spellings even at unequal lengths, nonuniform poly(N)
tests and poly(N) fresh calls. The following is one base operation.
Only the supplied list data and forward linear transformations
are used.

## 1. One common linear map and a stronger invariant

Use the Q232 arrays and keep the reduction order Q230 then
Q231 in the completion. Split each physical record as

    w_j = (h_j, head(X_j)) in V.

There is a single **public linear map** J0 from V to full
nonreserve tables: place the given head into the head positions
and use (232.6) on the tail with Y_L=0. Thus

    pi J0(a,b) = E a,        X_j = lift(Y_j) + J0 w_j.        (233.1)

Here lift inserts only the tail, zeros elsewhere. In particular
this J0 is different from the reserve matrix J of Q230.
Let C have a column c_j per slot and a row per line of Q232.
The only private array that the Q232 clear reader receives
is the matrix of records

    R = sum_j c_j w_j^tr.

Use (233.1) with common Y line sums to implement the votes.
Write f_j(R) for the full majority table at j. Define the
normalized read as Q_E pi f_j(R), where Q_E is as in Q232.

On the simultaneous event of (232.3), for ANY set B of at
most n slots and ANY array of elements d_j=(a_j,b_j) of V
for those slots, the following pointwise identities hold:

    R' = R + sum_(j in B) c_j d_j^tr,
    f_j(R') = X_j + J0 d_j,
    Q_E pi f_j(R') = Q_E Y_j.                                (233.2)

Use d_j=0 outside B. The point R is the honest unshifted
one. Indeed the votes on each cell now measure the binary
vector with exactly these per-slot changes. Its weight is at
most 2n whether or not the new bits have any matrix structure,
because a change can introduce at most one new active position
per slot. Q232 therefore returns these altered bits exactly.
Applying pi adds E a_j there, which Q_E kills. No union bound
over B, d, or finite field directions is required. Neither the
choices of d nor their dependence on the supplied data matter.
Equivalently, on this neighborhood the *unnormalized* projected
output is affine with explicitly known variation.

The actual change at i has d_i=(u,head(Z)). This entails no
need to calculate those objects at either issuer. Starting
at the alternative one can still apply arbitrary changes on
n-1 further slots. Eq. (233.2) holds there by composition.

## 2. A smaller simultaneous bank

The same result needs just poly(n) full controls per group
instead of poly(n) T for T^2 slots. Index slots by ordinary
integers 0<=j<l=T^2, so log2 l<=n eventually. Use

    s = 4 n^2 + 1

different primes, one partition into residue classes modulo
each prime, and the column c_j indicating all the buckets
which contain j. Two distinct labels share at most n buckets:
each shared prime divides the nonzero difference, and the
product of distinct such divisors is less than l. Hence among
the s votes for a slot, 2n other active labels can contaminate
at most 2n^2 votes. This proves the identical decoding rule
with a strict majority. Counts include the head cells and
empty buckets. Nothing is evaluated modulo a prime on the
payload bits.

For a self-contained polynomial bound on bucket count, use
primes <=2 n^4 for sufficiently large n. Put m0=n^4. The
middle binomial coefficient of order 2m0 is at least
4^m0/(2m0+1). The exponent of a prime p therein is

    sum_(a>=1) (floor(2m0/p^a)-2 floor(m0/p^a)),

by counting multiples in factorials. Each term is 0 or 1,
so the contributing prime power is <=2m0. Taking logarithms
shows there are at least

    (2m0-log2(2m0+1))/log2(2m0)

primes up to 2m0, eventually more than s. Trial division
is bounded polynomial in n. There are O(n^6) bucket tables
and the same number of linear records. Finitely many small
sizes may use the Q232 layout or the previous finite prefix.
The formula (232.6), the linear restorations, the simultaneous
sparsity event and all rank and group conventions are unchanged.
All new loops and the majority use polynomial factors in n.
In particular the O(n^6) full tables are shared within the
group, not per physical slot.

## 3. Exact transport on a specified set

For either incidence matrix take a predetermined B with
|B|<=n. Its indicator columns C_B are independent: any
nonempty XOR on <=2n labels has a vote unique to a chosen
member, by the collision bound in the respective construction.
Take a fixed left inverse L_B by those unique votes, one per
member in fixed order. With the empty convention define

    R_B = (I+C_B L_B) R.                                      (233.3)

The operator fixes the kernel of L_B and kills C_B. It uses
only records and incidence bits. On the good event, (233.2)
gives the same normalized answers on R_B as on R, since its
difference consists of arbitrary changes on B. In particular
for any actual designation i in B it gives the **identical
literal record** on either active input. The public data,
restorations computed from the resulting read and all printed
fields are then common on those comparison tapes. With i
outside B make |B|<=n-1 if utility at the changed endpoint
is also wanted. B must be the same on the two sides. There
is no cost for additional dense controls beyond the small
bank: the projection is done on the private input before
rendering. The Q232 physical prices and actual corrections
still apply.

**First open operation.** Produce agreement in the whole
comparison with a Real choice independent of the designation.
A prescribed B covers only |B|/l of uniformly random
designations. Repeatedly applying (233.3) to cover the
entire grid does not follow from (233.2): the latter only
controls a neighborhood about the genuine center. When B
is known in advance one can omit those indices directly
using extra dense tables anyway. The useful changes here
are the stronger affine identity, independent of the error
shapes, and the polynomial-size representation in the
unrestricted problem. No comparison assumption or generic
mixing assertion has been used.

## 4. Checks

On 146675c with direct drafts, Python 3.14.4, no seeds or dependencies:

    python3 -B experiments/20261219-xio-direct/check_flat_records.py

[Results](flat-records-results.json). The finite algebra
uses 8 slots and radius 2 with 17 partitions; every nonzero
difference <8 has at most two prime factors. This tests that
specific collision condition, not the eventual size bound.
On a pair of full 2 by 2 tiles with one head coordinate on
each axis and one shared parity, all 16384 simultaneous
seven-bit shifts at two slots give 131072 correct slot
reads. The normalized quantity takes both possible values.
The check also covers 784 single-bit record transports over
all possible pairs of slots. These checks do not establish
a comparison for a random designation.
