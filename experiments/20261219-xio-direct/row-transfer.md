# Q45. A public column array and one change at one row

20 December 2026. **Author proof of a sufficient reduction.** This
is not a new assumption. Section 2 specifies a missing algorithm and
a security proof to be supplied from independent premises. In
particular, pseudorandomness of a mask alone does **not** solve it.
Use the [December target](plan.md), N=2^n, any fixed polynomial
input bound, rightmost action first. This addresses the scalar
subproblem SC in the [array handoff](binary-route/array.md), not
any of the older identity-fiber targets. The other terms of that
handoff and the [outer proof](review-q9-q11/outer.md) remain.

## 1. Format

Let n/4<=h<=n-3, b=floor(h/2), J=2^b, I=2^(h-b).
Write an address as (row r, column j). Fix G=GL(50,2).
Apply [Q35](local-matrix.md) to the scalar program with r fixed,
on **b** live bits. Its internal path proof uses only that this
number is Theta(n), not the external lower bound h>=n/4.
We get T=2^o(n) slots in each row, each a table B(j) in G on at
most two positions of j. Choose one common bound on T, padding on
the right; the same slots need not use the same positions across
rows. All roots and intermediate layouts use this format. Equivalent
roots are connected one row at a time by at most

    I 2^(b+o(n)) = 2^(h+o(n))

moves (A,g) <-> (A g,1) of Q35, where g=g^(-1) is one elementary
addition, constant or controlled by a literal, and the union of
supports is of size <=2. The layout is private.

For each of the T-1 inner boundaries use an independent public
column W in G^J. Use independent uniform binary seeds s and bits a
for each row of each boundary. In that row take the mask

    F(W,s,a)(j) = W(j)^a H(s)(j).                                 (45.1)

Outside boundaries use 1 and no key. H maps uniform strings to G^J.
It may for example use an ordinary polynomial-stretch binary PRG
at seed length ceil(J^delta), 0<delta<1 fixed, taking n^2 bits per
coordinate reduced modulo |G|. The requisite stretch is polynomial
in the seed length, as is N for large n. Ordinary nonuniform
polynomial-size PRG security at that parameter gives negligible
gap in N (take the maximum over the polynomially many relevant
parameters, or use one maximizing advice sequence). Denote by eta
the gap to exact uniform group arrays at the enlarged test size,
including rounding <=J |G| 2^(-n^2). Generate actual ordinary W's
by the same rounding of truly random bits. The group is constant;
even fixed enumeration suffices. Section 3 only uses the comparison
for H; low-depth or succinct evaluation by an issued program would
require **separate justification**.

## 2. One-slot task

Use independent fresh coins for each invocation. A publisher given
the two incident public columns, both local keys, and B should print
a program for each binary entry of

    F_left(j)^(-1) B(j) F_right(j).                                (45.2)

Every entry program must have whole product 1 or a designated
5-cycle Z as appropriate. Each letter is a constant or one-bit
choice in A5, reading j or a bit of either incident public column
at j. Use a fixed common padded length <=J^(1-gamma) for some
constant gamma>0, with poly(n) factors harmless. The letter's
input selection may depend on the row. Absent columns are public
constants. All time, space and fair-bit costs are bounded by poly(N)
even off the ordinary distribution. It suffices to be correct for
all j and entries simultaneously except with negligible probability
in N on ordinary inputs, uniformly in B and endpoint type.

Here is the only local comparison needed. At one incident boundary
take independent uniform s,t,a (a one bit), and **form** its public
column by the following rule, pointwise and in this order:

    a=0:  W = g H(s) H(t)^(-1),
    a=1:  W = g^(-1) H(t) H(s)^(-1).                              (45.3)

Then F(W,t,1-a)=g F(W,s,a) in both cases. The other incident
boundary is ordinary and unchanged, possibly absent. Compare the
whole tuple of entry programs when changing key (s,a) to (t,1-a)
and changing the slot as follows:

* right boundary: A becomes A g;
* left boundary: g becomes 1.

Each comparison concerns equal tables (45.2). Supply **both**
changing keys, both slot tables, g, all public data and the other
incident key to the comparison. The required gap beta is negligible
in N for nonuniform poly(N) tests. It suffices to prove the
comparison in this generated experiment, not for adversarially
chosen equal circuits or arbitrary equal representations. No private
key is appended to the actual compiler output. The keys in the
comparison are for regenerating correlated surrounding slots.

**Open step.** Construct such a short publisher and prove the
comparison. There is a trivial exact and identical publication by
tabulating (45.2) with J poly(n) letters per entry. It misses the
fixed power saving. An arbitrary short evaluation of (45.2) need
not have the required distribution as a *description*.

## 3. Complete-description comparison

First keep all ordinary W's exactly uniform in the analysis. Take
a fixed move in one fixed row. Relative to the pre-move ordinary
layout, program only the shared boundary between its two slots by
(45.3), keeping (s,a) as that row's key. This costs <=eta: the
reduction uses its challenge in place of H(t), and **never uses t**.
A uniform challenge gives a uniform public column even conditioned
on s,a, by the bijections in (45.3). Regenerate every other row
at this boundary using the *same* resulting W with independent
keys. Regenerate all remaining data and every program.

Now change the first publisher, and then the second, each at cost
<=beta. The two comparisons are precisely the two orientations in
Section 2. In between, the first slot uses (t,1-a), the second
(s,a). This intermediate object need not be an ordinary layout.
The local comparison supplies enough data to regenerate **all**
other publications in either step. In particular it supplies the
key for the fixed neighboring boundary which can also be used in a
slot not in the challenge. No program coins or hidden state are
shared across invocations. The two local comparisons do not assume
that the tests ignore other rows or other entries.

Finally restore ordinary W at cost <=eta, now using a challenge in
place of H(s) and never using s. The new key (t,1-a) is uniform
and independent of the other keys. These arguments also compare
the reverse move, by symmetry of the absolute gap. Take auxiliary
sizes large enough to generate the full contextual data, perform
the packing below and run the test. The uniform other column in
Section 2 can equivalently be rounded in both experiments: charge
at most twice its rounding error per comparison. In reductions
requiring ordinary uniform samples at other cuts, use bounded
rounding as well. If rho=J |G| 2^(-n^2), the resulting one-call
bound, with the correction in Section 4, is at most

    2^(h+o(n)) (2 eta + 2 beta + O(T rho))
        + 2 T rho + 2 I T p,                                      (45.4)

where p is the maximum ordinary failure probability with real
rounded columns, and beta may use either sampling convention.
Hidden constants cover both distributions in each change.
Nonuniform advice can fix any particular layouts, row and position
on the polynomial path. A polynomial number of fresh calls costs
an additional factor equal to that number, at test size allowing
regeneration of all other calls with either source known. There is
no conditioning on a successful verification in this argument.

## 4. Packing

One could give the comparison test the list of **all** slot
programs and all public columns. To implement SC, however, one
must make a single fixed-length whole-product program on h bits
alone. A general lookup into all row-column pairs is too expensive.

Fix a slot, matrix entry and program position. For each of the
O(n+1) possible controls u (column address bits, bits from the two
public columns, constant), and each bit v and permutation p in A5,
use the predicate

    [row's letter selects u and has branch v equal to p]
                AND [u(j)=v].

Encode constants by a fixed constant control. Exactly one predicate
is true at each address. The left flag is an arbitrary I-entry row
lookup, the right one at most a J-entry column lookup, **even if
the rows disagree about the control**. A truth table on d bits
can be printed as a whole-product indicator with poly(d+1) 2^d
letters by concatenating conjunctions for disjoint true addresses.
For AND use the whole-product commutator construction of
[Q29](shift-bit.md) Section 1. In detail the required 5-cycle
can be obtained as a commutator of two 5-cycles; relabeling by
any permutation preserves evenness. Any fixed p in A5 is a bounded
product of 5-cycles since these generate A5 (or enumerate the 60
elements). For each predicate issue p or identity accordingly and
concatenate. This emits precisely the original letter permutation
on every address and all five states. Thus a packed letter costs
poly(n)(I+J), not IJ.

Concatenate at the program positions for each entry, then compute
the required bit of the ordered product of all T masked matrices.
The fan-in-two Boolean depth above the entry values is O(log(T+1))
by fixed matrix dimension. Replacing gates by whole-product programs
multiplies the length by at most 2^o(n). All masks telescope on
ordinary correct publications. Total length before padding is

    2^o(n) (I+J) J^(1-gamma) = 2^(h-gamma b+o(n)).

Choose any fixed final saving xi<gamma/2, reducing gamma if needed,
and pad with identity letters. Check every address and all five
states against the scalar input and on failure use its original
short program at the same padded length. The change to either
endpoint law costs at most ITp by a union bound, independently
of correlations from shared columns. No check on intermediate
hybrids is needed. Small finite cases use deterministic full
tables with exceptional public lengths. All work and randomness
are bounded by poly(N). This proves the claimed conditional SC
handoff; Q45 does not on its own supply a full compiler.
