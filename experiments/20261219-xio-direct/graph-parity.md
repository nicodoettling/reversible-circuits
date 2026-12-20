# Q118. One random bit table on about sqrt(N) rows

20 December 2026. **Author proof of a general transfer. Missing
average predictor.** [December B](plan.md), [line selection](
compact-parity.md). Ask directly about the graph rather than
about bits of P and its inverse. This removes recursion, all
conditional-on-prefix accuracy requirements and even the
request for a particular output bit. Single-response success
on an inverse polynomial fraction of the *random questions*
suffices at the corresponding inverse polynomial advantage in n.
The short description of a question does not make its answer
easy to predict by a small program.

## 1. A single distribution

Let N=2^n, any fixed polynomial bound s on positive n-wire
NOT/CNOT/Toffoli words (distinct wires, rightmost acts first),
and P the input permutation. Fix rational 0<alpha<=1/4, positive
integer c, and put

    k=floor(n/2),        H=2^k,        L=2^floor((1-alpha) k),
    rho=(n+1)^(-c),      d=floor(alpha n/10000),
    b=floor(d/16),       m=n-b.

Use the full deterministic input and output affine charts A,B in
[Q109 Section 3](weak-reversible.md) with these d,b. They can be
computed from the table in poly(N,s) work. Equivalently a solution
can handle arbitrary such public charts. For a graph record (x,y),
y=P(x), let a=A x and v=B y (affine notation). A *position* is
one of these m+2 types:

* either endpoint, address h(x,y) the first m bits of a or of v;
* transition j=0,...,m-1, address (v[1..j],a[j+2..m]) of m-1
  bits, indexing from 1.

Let z be its address length, r=z-k. Choose a uniform affine
bijection phi on z bits. Write (u,i)=phi(h(x,y)), with k-bit u
and r-bit i. Retain the following binary string per record:

    l(x,y) = (i,a,v,x,y),    R=r+4n <=5n.

Redundant labels avoid basis or deletion conventions. All are
literally bits, including the slot bits i. Use a field K of order
q the least power of two >=2^22 (5n+1) rho^(-4), with a fixed
polynomial basis and a fixed nonzero binary linear form lambda0.
The query consists of the position, phi, and **2R independent
uniform elements** Z_(j,e) of K, j=1,...,R and e=0,1. Its binary
target table on u in {0,1}^k is

    f_Z(u) = lambda0( F_u(Z) ),
    F_u(Z) = sum_(x with first k bits of phi(h(x,P(x))) equal u)
                    product_(j=1)^R Z_(j,l(x,P(x))_j).           (118.1)

Use field addition in that formula. It costs a graph scan to make
the entire table. There is no requested filter value or answer
label in the question. The actual question, apart from the source,
has O_c(n^2) bits, with q polynomial in n. It is enough to take
positions uniformly, phi uniform conditional on the position, and
the indicated independent weights. No recursion through other
tables is involved.

**Sufficient task, not a premise.** Produce a specified output bit
of one n-wire word of length <=L or a blank in bounded poly(N,s)
work. Score by absolute signed correlation with f_Z on uniform
n-bit addresses (u,unused), with unused suffix ignored by f_Z;
blank scores zero. Also allowed is a whole-product bit procedure
at price <=L admitting a uniform printer under the required
affine substitutions. For instance a direct table-based learner
can work on just the H bits, since poly(H)=poly(N). Require:

1. Expected score >=rho for each position over phi,Z and fresh
   procedure coins, for every source. In particular probability
   >=(n+1)^(-c1) of score >=(n+1)^(-c2) suffices for c=c1+c2
   with the corresponding field size. There is no requirement
   of this rate at each phi or Z.
2. Negligible-in-N comparison of the **joint random query and
   whole response** at the uniform position law, given both
   equivalent originals even at different lengths, uniformly for
   nonuniform poly(N) tests. Table-only construction has zero gap.
   Restricting comparison to a specified position costs a factor
   m+2 by testing only that event and returning a fixed answer
   otherwise. Use fresh response coins.

**Conclusion.** Full comparison B for this s, in bounded poly(N,s)
work on the original n wires, exact on every tape, eventual common
length 2^floor((1-epsilon)n), epsilon=alpha/10^6, negligible gap
in N with both sources given and poly(N) fresh complete outputs.

## 2. Recover any required parity

Fix a position and any conjunction C of literal bit conditions
on a,v,x,y. At the original z-bit address h0 seek the exact parity

    g(h0) = XOR_(x with h(x,P(x))=h0) C(x,P(x)).                  (118.2)

Inconsistent conjunctions give zero. Under phi, write
phi(h0)=(u,i0). Make a binary point I_(i0,C) of length 2R.
On the slot portion choose the two weights to be the indicator
of the desired bit of i0. On every other label use (1,1) if
unrestricted and the indicator of the prescribed value otherwise.
Then

    F_u(I_(i0,C)) = g(h0) in {0,1}.

This identity concerns a field element **before** lambda0, using
characteristic two. The polynomial F_u has total degree <=R
regardless of P.

Use Q117 Sections 2-4 at this polynomial and this target point,
with no children. Here are the precise changes. For one trial,
sample the affine phi, a common uniform anchor Z in K^(2R), and
store the true field values F_u(Z) for all H rows. For each
slot i0 and each s!=0 take the point I+s(Z-I), I=I_(i0,C).
For every nonzero scalar a0 in K we want the reading of the form
t -> lambda0(a0 t) on the answer at that point. Obtain it by
multiplying the **two coordinates for the first label** there
by a0. This scales each monomial by a0 exactly once; the forms
range bijectively through all nonzero forms as in Q117. Thus
each fixed query position has precisely the Section 1 law for
the weights, since both the shift and the scaling are invertible.
This step would not hold for arbitrary nonhomogeneous polynomials.
Request the responses even in the event of anchor equality,
then abstain there. Use independent uniform translations of
ignored bits, orientation by the common uniform table, and
fair constant bits for blanks. For a z-bit input to a probe
use (u,(i,0^(n-z))+shift), with (u,i)=phi(h0) varying over
**all** addresses. Gate this probe by i=i0. Do not substitute
the fixed label i0 before probing: using the varying i makes
the map an affine injection. These choices are made per response.

On the line from I to Z normalize the direction by its first
nonzero coordinate and sort the samples by true line parameter
and actual form. At a fixed slot, conditional on that direction,
the reindexed data are independent of the location of Z along
the line. Indeed each labeled sample uses exactly the indicated
point and scalar, with fresh coins. No labels revealing s are
passed to the procedure. Use exactly the mean tests, interpolation
and simple-root lifting of Q117 with R in place of its degree
bound r. Its estimates apply since q>=2^22(R+1)rho^(-4).
The line need not be a coordinate line. The final accepted
value at zero is required to be binary.

For completeness, put E0=2^(z-floor(alpha n/16)). At any
distribution on the 2^z addresses capped by 1/E0, (116.2)
gives expected discrepancy from uniform row masses
<=sqrt(2^floor(alpha n/16)/2^r)<=rho/8 eventually. The
weights I+s(Z-I) and scaled versions are uniform conditional
on phi for every slot and every nonzero s. Hence the expected
line mean after averaging all forms and s is >=7 rho/8 as in
Q117. There is no child viability loss. The probability of a
true-reference vote with weighted signed correlation >=rho/16
is >=rho/16 eventually. Apply Q116 Section 3 with rho'=rho/8,
E0 and domain size 2^z, no children, selecting by true table
checks only. Its divergence bound uses log(2^z)<=log N.
Exhaustion is negligible. The majority is wrong at <E0
addresses. List those addresses explicitly and XOR their
equalities to correct the parity **everywhere**. On a
specialization of some address bits the same equality list
works; do not make a separate copy for each preimage.

## 3. Time, literal expansion and comparison

At a fixed affine injection of the address, use Q108 at
eta=alpha/16 for the program bits on the n-wire addresses above.
For each reading multiplex the slot using a linear-price XOR,
before the Q117 polylogarithmic-depth decoder. Its anchor and
location are table lookups of sizes H and 2^r respectively,
not H times 2^r. As in Q117 all repetitions above these probes,
including the majority, cost 2^o(n). Replacing a failed reading
by an independent fair bit costs a constant. The whole-product
price of one **exact** parity is therefore at most

    2^o(n) [ 2^r 2^(alpha n/16)(L+1) + H + 2^r + E0 ]
        <= N^(1-alpha/32)                                       (118.3)

eventually. Indeed 2^r L<=2^(z-alpha k), while the correction
term saves alpha/16-o(1) from n. No program called on literal
inputs uses a nonexistent clean bit. The finite field,
multiplexer and lift procedures run in bounded poly(N,s)
work. Equation (118.3) is a conditional action on the physical
register using Q108, not necessarily a five-state formula on
abstract variables alone.

The required P7 queries are just (118.2) or polynomially many
disjoint such queries. Tags, individual bits and patterns on
a constant number of input positions are literal conditions.
Requiring endpoint slots to survive the deletion is a disjoint
union by the first zero among the top b-1 bits in each slot
as in [Q106 Section 4](bank-charts.md). At the ends, specify
the entire slot without deletion first. For each transition
the Q109 chart choice bounds multiplicity given the address and
fixed tag by a constant. Hence the exact singleton, ranking,
insertion and permutation construction of Q109 Sections 3-4
applies at B<=poly(n) N/2^d, with ample slack in (118.3).
In particular no square-root enumeration of completions is
needed for a **response**; the explicit sum is only evaluated
by the compiler. Verify and correct the sparse even residual
as there, use its finite and padding conventions and on honest
failure use the padded original. This proves correctness and
the quoted length.

Preallocate all trial requests for each parity needed by the
fixed construction. All literal conjunctions could even be
listed in polynomial time in N since the label length is O(n).
For one response switch at a specified position, take phi
directly from the challenge and recover Z by unscaling the
first two weights and undoing the affine line change. The
point I uses the fixed slot and conjunction, not phi-dependent
secret information. The other responses can now be sampled
with exactly their correlations from the two given spellings.
Equivalently, for a position inconsistent with the challenge
emit a fixed answer, as in Section 1. Bound affine sampling as
in Q116, and use only common table data, public coins and
compared responses for training, correcting and printing.
The usual dummy-on-failure hybrid and both actual failure
charges give negligible comparison gap after all polynomially
many switches and fresh outputs.

**Unresolved.** Find the Section 1 procedure. This is one
average prediction problem on explicitly distributed bit tables.
Simple exhaustive table lookup would have price about H, not
H^(1-alpha). The conclusion does not follow from a predictor
only for the unweighted number of records, from performance
concentrated on a single position, or from the ability to
compute a particular query table in poly(N) time.
