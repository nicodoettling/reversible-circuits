# Alternate path search: block sketches with a genuine short witness

21 December 2026 at 146675c. [Q145](../bundle-hits.md),
[checkpoint](bundle-checkpoint.md), [direct Q145 list](
bundle-codebook.md). **Separate positive construction attempt,
not a mask-law change in Q145.** Unconditional sample and
interpolation algorithms; no proof of sufficient general
discovery. Here the original spelling is a witness **only
in the proof**. This addresses a problem with naively taking
the Q145 shear as a short path target: a short n-wire word
for P is not by itself a short n-wire word for that shear.

## 1. Train on a few whole rows without fixing their images

Use the [December B](../plan.md) model, arbitrary fixed polynomial
source bound s, positive distinct-wire n-bit NOT/CNOT/Toffoli,
rightmost gate first, N=2^n. Use both orientations separately.
Split a point into row name c of b=floor(n/4) bits and a slot
of n-b bits. Here rows are **larger than sqrt(N)**. This will
make the winning-row lookup cheap enough for routing even if
the proposed images are not permutations.

Let p=floor(n/64), rho=2^(-p). Choose any public integer
1<=B<=2^floor(n/16) and T=max(1,s(n)). The class C is
the bitwise XOR of **at most B** n-bit images from independent
T-slot words using the positive alphabet with blanks. It
includes the original endpoint and inverse, with arbitrary
reuse of wires. Inactive terms give zero strings (not the
identity permutation); put one enable bit on each term.
Take

    H=B(1+T ceil(3 log2(n+2))),    q=ceil(4(H+n)/p).

Then |C|<=2^H. Let U be any nonempty collection of row names.
For each of q independently uniform row names from U, with
replacement, ask for a **fresh** independent 2p-bit binary
linear sketch of the entire array of image bits on that row.
Each matrix has n 2^(n-b) input coordinates. Its entries
can all be independent fair bits; the total number is still
poly(N,s). The true answers are available by table. In
particular the word used as a witness never has to compute
the sketches on its own wires.

Except with probability <=2^(-n), simultaneously every
candidate in C satisfying these q equations agrees with
the target on **all slots** of at least rho |U| rows in U.
Indeed, for a fixed candidate not doing so the probability
per check is at most rho+2^(-2p), since a nonzero binary
difference is killed with probability 2^(-2p). Multiply
and sum over C: 2^(H-(p-1)q)<=2^(-n) eventually. This also
holds conditional on all history before U and the fresh
draw. It would be incorrect to reuse the same matrix across
rows in this proof. The result is a different training
problem, not an inference about Q145's shared A.

For one active path at a time each output bit before
sketching is a linear form over F2 in the entries of the
permutation matrix (sum the entries with output bit 1).
Thus these are only O(H+n) **binary** equations in a sum
of such matrices. No bound on wrong-label frequencies or
per-image agreement is required. There is a satisfying
assignment on *every* sample and even at B=1.

## 2. A target-directed path algorithm and its exact stopping condition

The following search actually chooses gates from a public
syndrome. It does not compress an endpoint-independent graph
and hope its list contains the target. For a schedule of
T=poly(n) choices take

    d=floor(n/log2(n+2))

and use B polynomial in n here. More generally any of the
allowed B can use d=floor(n/log2((B+1)(T+1)(n+2))).
Use variables for the BT gate choices and B enables.
With a prefix of choices fixed, let w denote all remaining
choices. Write R_i(w) for the residual bit of check i
(including its specified right side), 1<=i<=2pq. For
partial assignments A on at most d free positions let
chi_A(w) be their indicator, including the empty assignment.
Use **binary field** arithmetic throughout this section.

Test whether there exist coefficients solving

    1 = sum_(A,i) z_(A,i) chi_A(w) R_i(w)       for every w.    (P)

If yes, the branch is empty. If no, obtain an explicit odd
collection of full continuations w for which every product
chi_A R_i sums to zero. This is a linear relaxation, not
an assertion that one continuation has zero residual.

**Implementation.** Stream through the remaining choices,
retaining one live permutation matrix for the current term,
its enable and the accumulated sum of completed enabled
permutation matrices. Choose each enable before its gates;
equivalently start a current matrix at I or zero and right
multiply by the selected gate matrices, then add to the
accumulator. Include a constant coordinate for resets.
All edge updates are linear over F2. For every A run another
copy of this vector and set the entire copy to zero on a
conflict with A. Read off chi_A R_i at the end, using the
copy's surviving constant for the right side. Include an
unconditional constant 1 in the terminal output.

At each layer extend a basis of **actual partial paths**
by every letter and retain an independent subset of the
vectors by elimination. All remaining extensions use the
same linear maps for every prefix at that layer, so induction
gives the exact span at the end. Project onto

    (1, (chi_A R_i)_(A,i)).

It suffices to solve (P) on the retained rows, by linearity.
If inconsistent, elimination gives the indicated odd collection:
the vector (1,0,...) lies in the span. Recover its constituent
actual paths by the stored basis representatives. The size of
the feature list is bounded by

    (1+(B(T+1))(n+2)^3)^(d+1)=poly(N,s)

for the stated choices of d. Only polynomially many live
matrices of polynomial size in N are used. This is valid
also if the first free gate lies inside a partly fixed word.

**Choice and rescue.** Start at the root where (P) cannot
hold. On each call compare all actual retained paths to the
syndrome and to the true table; accept an actual winner
immediately. Also try the XOR of all the terms of the odd
collection, cancelling identical terms in pairs. This XOR is
an exact interpolant since the checks with A empty sum to
zero and the collection is odd. Accept it only if the
remaining number of terms is <=B (or under the direct
verification rule below). If no answer was found, try all
single next letters and recurse on the first child where
(P) is still impossible, with fixed ties. A full assignment
left at the end must satisfy the checks since otherwise a
constant coefficient on a failed check proves (P). Retain
an actual fitting expression if none has yet passed the win
test. The parent test never throws away a genuine solution.
The single-branch choice can.

**Explicit failure output on a search impasse.** If the
current prefix passes and every next letter fails, return
both its odd collection and the children's coefficients.
Multiplying each child identity by its letter indicator and
summing gives a degree-(d+1) identity (P) on the parent,
since exactly one indicator is one. The odd collection proves
no degree-d identity exists. This records a *specific strict
degree increase* for a **false** branch with full continuations,
not a claim that the original instance has no solution.
The certificates are checked with the same basis procedure.
One may retry other branches within any public polynomial cap,
or add further streaming features. The algorithm above takes
only polynomially many calls with no backtracking.

At d=0 the raw odd collection can already have 2pq+1 paths.
It is **not** legitimate to count only the starting source
in H and assume that any such XOR generalizes. In particular
2pq grows with B itself. However any larger proposed
interpolant with <=2^floor(n/16) terms can also be evaluated
on the full public table and accepted on actual coverage.
This only uses the printing price, not the simultaneous
training claim for that larger class.

## 3. From winners to comparison B without implementing an XOR as a permutation

Start U at all row names. Test complete rows using the
common target and remove the won rows permanently, keeping
their names and candidate. Repeat until none remain; at
most R=ceil((n+1)/rho) successful removals suffice by
geometric decrease and 2^b<=N. Do both orientations. For
example if the search always found *some* B-term fitting
expression, n^2 independent attempts per removal, using the
first actually verified rho fraction, would suffice by
Section 1. More generally inverse polynomial success per
trial on finding a fit suffices: the sample exception can
be reduced below that bound by multiplying q by a sufficiently
large constant. Use n^2 times the inverse success bound
in fresh attempts after that change, requiring the success
bound at the new q. Draw row names by bounded binary rejection,
at most n^2 attempts per name; all exhaustion costs are
negligible in N. All search, acceptance and selection steps
use P, the common parameters and the public questions only.

For a requested image bit on an injective affine substitution
use [Q134](../component-probes.md) to read each active word
and XOR their bits via a common controlled double swap and
one conversion. Gate by the test that the row name was
assigned to this candidate; this is a disjoint scan of
at most 2^b possibilities by affine equality tests. XOR
the gated bits over the disjoint winning collections. This
works even if none of the individual candidates is a
permutation. The conditional triple price is at most

    poly(n,s) R (2^(n/16) 2^o(n)+2^b) <= N^(17/64+o(1)).

By [Q141](../prefix-laws.md) Section 3 and the injective
enumeration there, use [Q32](../fixed-subcubes.md) at
eta=1/16. The number of completions is at most
2^(n/2+n/512+2); the combined exponent 1/2+1/512+17/64
is below 1-eta. This supplies all required label tests and
permits the same sweep, sparse even repair, verification
and positive padding, at eventual length 2^floor((1-1/1024)n).
No selector over unknown individual winners at execution time
is needed. Use the Q32 public maximum with s(n)+6, finite
enumeration, n=0 empty and n=1 parity convention. Failure
uses the padded source, preserving all-tape exactness. With
the stated success guarantee both failures are negligible,
and hence so is the full gap including unequal spellings,
known sources and poly(N) calls. This last assertion is
conditional, not a result of the training lemma alone.

**First gap.** There is no proof that branch choice avoids
the strict-degree impasses often enough, or that combining
the odd collections produces sparse or verified winners on
the failed branches. Unlike assuming a list already covers
the target, the small binary system has an unconditional
witness. Finding a usable solution remains open. This is
not an unconditional Q145 algorithm, and should not be
combined with the [direct list](bundle-codebook.md) as if
that list had a larger signal.

**Boundary check.** Same command and checkout as [the direct
list, Section 6](bundle-codebook.md). Take both NOTs in a
prefix on two wires, one blank or positive literal left,
identity target (realizable with three blanks). Over the
eight image bits try all unordered pairs of different nonzero
binary linear tests, a single-row instance for the algebra.
In 6,912 cases the five possible residuals contained all
three nonzero two-bit values and not zero. Each such branch
passes at degree zero by XORing one of each and fails for
every next letter; multiplying by the individual letter
indicators gives the checked degree-one identity. These cases
show the need for the distinction between an interpolant
and an actual path; they do not address growing d.
