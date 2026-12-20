# Q129. Reusing an uninitialized register for path sums

20 December 2026. **Constructive lemma, internal review.**
[December B](plan.md), [earlier formula route](binary-route/all-sweeps.md),
[physical slots](binary-route/row-route.md). The path-sum construction
resolves the whole-product issue at the end of the earlier formula note.
The sharper monomial argument in Section 3 was proposed by the second
reviewer. We prove a forward evaluation result only. It does not
reconstruct a short computation from its table.

## 1. Statement

Take m<=C n for any fixed C, a vector of O(n) raw Boolean inputs X
and a sequence

    z_j = Q_j(X,z_1,...,z_(j-1)),    1<=j<=m.

The Q_j and a requested output P(X,z) are given squarefree polynomials
over F2 of degree <=D, D>=2 fixed. Let x_D be the unique root in
(0,1) of x^(D-1)(1+x)=1, by strict increase and the endpoint
values. Fix any rational c with 1+x_D<c<2.

**Theorem.** For any designated two different bits p,q of a
sufficiently large **constant** bank, one can print a word acting as

    p += q P(X,z(X)),

fixing every other bank bit **on every initial setting**. Its letters
are unconditional linear transvections or transvections selected by
one raw bit. The price is <=poly(n) c^m, including every repeated
letter. The bank size depends only on D,c, never on m or n. The
printer takes bounded poly(2^n) time. For D=2 the limiting base is
(1+sqrt(5))/2, so c=163/100 works. The value 1+x_D is an upper
bound approached from above, not an optimality claim.

The bank will use bits of an existing local slot register, not
additional wires. At the outside of the construction a constant
number of copies suffices for identity versus a prescribed 5-cycle
on the slots with every other slot fixed. Section 4 details this
step. In particular we are not claiming this price for a word of
5-state letters with no access to the rest of the slot register.

## 2. A path sum as an exact whole product

In a finite acyclic directed multigraph let s,t be distinct
terminals and give each edge a Boolean weight. Edges may have
the same ends. A path has weight the product of its edge weights;
add paths from s to t modulo two. For this section each edge
supplies a word adding its source bit into its destination bit
conditionally on its weight, with the exact whole-product
semantics of Section 1.

Use a distinct bank bit per vertex and two more bits p,q. Apply
all edge operations in topological order of their **sources**,
in arbitrary fixed order at each source. On column vectors write
the resulting transformation of the vertex register v as A.
By linearity and propagation of the coefficient of the initial
bit s, A[t,s] is the desired path sum. Indeed each vertex has
received all contributions before any of its outgoing edges is
used. No claim is made about the other entries of A.

In words below the rightmost factor acts first. Let C add the
bit t to p, let G add q to the bit s, and let F=A^(-1) C A
where A fixes p,q. Then F adds (Av)_t to p and fixes all of v.
It and G are involutions. The product

    F G F G

adds A[t,s] q to p and does nothing else: the two additions
to p cancel except for the change in the bit s between them.
This uses four copies of the edge sequence counting inverses,
plus four letters. The transformation is exact also when v
starts with arbitrary nonzero bits.

For a child edge calculation we may permute the names of the
**same bank** so that the requested destination and source play
p,q. The intermediate operations may change any other bank
bits, including bits the parent will use or has already used.
This is harmless because the child implements the specified
operation on the whole bank, restoring every other bit. The
weights depend on X only, never on mutable bank contents.
Reversing the expanded word implements its inverse. No stack
of new physical bits is needed in this recursion.

## 3. Monomial paths for a fixed number of updates

Fix a large constant k to be chosen. When m>=k, name the final
k updates w_1,...,w_k and treat X together with all m-k earlier
outputs as formal coefficient variables U. Group each polynomial
in the last k rules and the readout as

    sum_R a_R(U) product_(i in R) w_i.

Each a_R has degree <=D on U. In the rule for w_j only i<j
occur. Construct a graph for the readout as follows.

1. For each register monomial of the readout, make an edge
   from the source to its support R at layer zero, of weight
   a_R(U). Group equal supports first, including the empty
   support. The zero polynomial requires no edges.
2. Eliminate w_j from j=k down to 1. A support R not containing
   j passes unchanged to the next layer with weight one.
   Otherwise, for each term of the rule for w_j with support
   B and coefficient a_B(U), go to (R minus {j}) union B
   with that weight. A vertex at the next layer is shared
   across equal new supports, retaining parallel edges.
3. At the last layer the only possible support is empty.
   Use it as the sink, creating it even if isolated.

The sum of path weights reaching a support is its coefficient
after the substitutions so far. This follows by distributivity
and square reduction w_i^2=w_i. In particular the sink sum is
the required answer. Products of coefficients need never be
requested as a single recursive output: they are accounted
for by passing through consecutive edges.

After j eliminations there are k-j remaining variables, and
any surviving monomial on them has size <=D+(D-1)j, since
one substitution removes one variable before adding at most
D. For x=x_D the layer therefore has size at most

    sum_(a<=D+(D-1)j) binom(k-j,a)
        <= x^(-D-(D-1)j)(1+x)^(k-j)
         = x^(-D)(1+x)^k.

Each vertex has at most R_k=sum_(a<=D) binom(k,a) outgoing
edges, also bounding the initial branching. In particular,
with

    B_k = 1 + sum_(j=0)^k sum_(a<=D+(D-1)j) binom(k-j,a),

a bank of B_k+2 bits suffices, and there are at most B_k R_k
edge requests. These integers depend on k,D only. Choose k with

    4 B_k R_k + 4 <= c^k,

which exists by the strict inequality on c and can be found
by rational arithmetic. **The choice must be fixed before
recursing**; no graph with an increasing bank is used.

Each requested a_R(U) is a degree-D readout of the identical
earlier sequence of m-k updates. Apply Section 2 recursively.
For m<k do the same monomial construction with m variables,
using degree-D questions of raw X only at edges. To implement
such a question sum its monomial actions on the same pair p,q.
A constant and a single raw input are allowed letters. For
a product of two conditions use the commutator of adding an
intermediate bit to p on one condition and q to that bit on
the other. This gives exactly the desired conditional addition
on all initial bits, using a distinct third bank bit. Recur
for bounded degree; the same bank suffices. The resulting
base price is polynomial in n. The empty sequence uses only
the raw test. The Section 2 recurrence now gives the claimed
poly(n)c^m bound. Producing the coefficient lists and all
words, even with no reuse of previously generated output, is
bounded poly(2^n) work since D,k,C are fixed.

## 4. Localizing to an individual slot action

Let the actual pile have b+1 bits, with b growing linearly in
n as in [Q124](one-sided-sweep.md). Eventually it holds the
bank. Treat a transvection on two bits as the same operation
on all settings of the other local bits. A letter, possibly
selected by a fixed raw bit outside the pile, is a CNOT or
Toffoli. Affine raw substitutions can instead be implemented
by applying a copy for each selected bit and a possible
constant; their XOR controls the same transvection. This costs
only a polynomial factor at the original leaves, not per
level. All address bits remain fixed.

For the resulting transvection T on the pile, choose one pair
a,b' exchanged by T and two different fixed points c',d'.
Let J=(a c' d'). When the answer is one, the commutator
T J T^(-1) J^(-1) is (b' c' d')(a d' c'), a single triple;
when it is zero this commutator with the conditional T is the
identity. This cancels all unrelated moved points. Fixed
triples cost poly(n) as in the row note Section 5. Conjugate
the resulting action onto any prescribed ordered triple by
a fixed even permutation of bounded support (correct parity
outside the named points when necessary). Two triples give
a prescribed 5-cycle. These conversions occur **once at the
outside**, not at every child. We have thus obtained a
literal control suitable for the previously used row routines,
including the linear-price XOR and balanced conjunction rules.
There is never an assumption on the initial slot, and no
extra wire or accepting-state convention is used.

## 5. Limit

This is a way of printing a supplied forward computation,
not by itself a comparison of descriptions. The price gives
a fixed exponent saving against a table on m bits; it need
not give a saving against 2^n for arbitrary m. In particular
a general source with polynomially many gates cannot be put
in place of m in this statement and expected to fit. A
table-only method for obtaining suitable rules, or another
comparison proof, remains necessary.
