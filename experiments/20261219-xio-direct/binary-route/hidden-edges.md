# Direct Boolean audit and removal of shift agreement

20 December 2026. [Midpoint](hidden-edges-checkpoint.md).
[Q95](../row-certificates.md) Sections 1-2, [Q96](../hidden-edges.md)
Sections 1-3 only. [December B](../plan.md), explicit truth tables,
rightmost-first whole five-state products.

**Verdict: keep.** No blocking gap in the direct construction.
The current Q95 text already clarifies the monotonicity point.
**New result:** for the Boolean conclusion of Q96, drop (96.2)
entirely, keeping the other hypotheses. With the same

    a=floor(h/2), b=ceil(h/2), I=2^a, J=2^b, h=Theta(n),
    l=ceil(4/gamma), d=2l, k=d k0, t=floor(delta b/(k+1)),

the scalar saving may be any fixed positive rational

    theta < min(delta/(32(k+1)), gamma/96).                      (1)

In particular both translations of each row may be arbitrary and
independent of every other row's choices. The proof uses differences
of bits in several directions, followed by a single smaller lookup
per such row. No graph, label, decomposition or period is input
to the procedure.

## 1. Audit of the stated bounds

**Selection.** A completed listed edge cannot remain inside C:
its last member would have had a valid certificate when scanned.
The stored references stay available since C only grows within
that run. The same proof applies with the implicit search in Q96.
As now noted in Q95 Section 1, adding extra valid certificates
does not imply monotonicity across runs. With ordered
vertices 1,2,3 and edges 12,13, the greedy set is {1}. Adding
the singleton edge 1 changes it to {2,3}. The statement needed
is just that the final set still contains no original edge,
even if additional certificates are accepted. This proves (95.1)
and suffices for (96.4). Empty lists and singleton edges behave
as stated.

**Translated lookup.** Normalize an equation at row i by replacing
j by j+u_ei. In binary the other shifts become u_ei+u_ev, so
(95.3) has the right signs and arguments. For s requesting rows
put p=ceil(log2 s)<=b. The guard for each corrected prefix
uses the original row addresses, hence costs poly(n) s even
without consecutive requests. For p>0, 2^p<2s. Truncating the
multilinear truth polynomial at floor(2p/3) agrees on all
smaller-weight inputs, since every discarded monomial vanishes
there. The possibly wrong weight tail has size <=2^(H2(1/3)p)
by complementing the words and using the binary binomial bound.
In an expanded term of the substituted polynomial the two degrees
cannot both exceed floor(p/3): their sum would be at least
2 floor(p/3)+2>floor(2p/3). Grouping by a small monomial
therefore leaves at most twice that same entropy bound in
products. Each product or exception costs poly(n) s; there are
2^(b-p) prefixes. This gives

    poly(n) J s 2^(-(1-H2(1/3))p) <= poly(n) J s^(15/16).

For p=0 a literal guarded table suffices. Concavity over at most
r=max(1,|C|) groups with total requests <=I gives (95.4).
All gates above the individual terms use constant-copy ANDs
and long XORs of linear total price as in Q93. A missing request
is simply absent, not a lookup at an undefined address.

**Counting.** In a monochromatic cycle the adjusted shifts agree
at both ends of each edge after the row translation. Each vertex
value occurs with opposite traversal signs, even for a two-edge
cycle. This proves (96.3). With no
cycle of length <=2l the graph is simple. For m>0 the fixed
deletion threshold m/V leaves a nonempty subgraph, since every
removed edge would otherwise be charged exactly once for a total
strictly below m. Minimum degree D>=2 gives at least
D(D-1)^(l-1)>=(D-1)^l distinct endpoints at depth l:
the paths are simple and two different paths to one endpoint
would yield a cycle of length <=2l. Degrees below two, m=0,
and no vertices give the asserted bound directly. Multiplying
by the number of colors gives exponent at most

    gamma/4 + (1-gamma)(1+1/l) <= 1-gamma/2.

Adding the exceptional rows proves the original (96.4).

**Periodic subroutine.** At p remaining summands, m=b-(k-p)t
is at least (p+1)t since (k+1)t<=b. The initial period bound
is at least kt. Selecting t independent coordinates of one
period space gives every (x,v_x) needed for that split, with
v_x chosen separately. For any other summand the zero-on-x
part of its period space loses at most t dimensions. Both
restrictions, even after shifting by v_x, still have that
same subspace as periods, so their XOR counts as **one**
summand. At p=0 a zero table suffices and accepting constants
is harmless after verification.

Let T_p(m) denote the allowed length. One can use the recurrence

    T_p(m) <= O(2^t)(T_(p-1)(m-t)+poly(n))
                       + poly(n) 2^(m-t/16).

The last term follows from the one-group calculation above
with 2^t requests and column width m-t>=t; it is **one** common
lookup, not 2^t copies of it. The first term uses equality guards
and a linear-sum XOR. Normalizing by 2^(m-t/16) loses only a
constant per level, with k fixed. A predetermined budget with
these constants and rejection on unsuccessful subcalls makes
this an actual upper bound on the programs accepted. At each
level <=2^m splits and <=2^t 2^(m-t) separate recursive tries
per split suffice; the latter is a sum over x, not a product of
choice counts. Full verification and coefficient expansion are
2^O(b) per try. The total is 2^O_k(b) for fixed k. Use literal
tables for the finite t=0 range. For uniformity, if delta is not
a specified computable constant one can hardwire a smaller
positive rational retaining the strict slack in theta.

With the original graph bound the two costs relative to I J
are poly(n) times 2^(-t/16) and I^(-gamma/32), respectively,
so (96.5) holds including the floors. The handoff is checked
in Section 4 below.

## 2. Arbitrary shifts: difference certificates

Now work only over F2. For z in the b-dimensional address cube
write

    D_z F(j) = F(j) + F(j+z).

Use the same bipartite graph on good rows as in Q96 but no
colors or vertex potentials at issuance. For the proof label
edge i by h_i=u_i+v_i. The gain of a cycle is z=sum h_i
over its edges, in the binary cube.

**Cycle calculation.** Start at any one vertex and walk around
a simple cycle of length <=d, including parallel pairs. Choose
translations on its edges successively so the two occurrences
of the dictionary value at each intermediate vertex agree.
Explicitly, prescribe the address offset at the starting end
of the first edge. If the entering end of an edge has shift u
and the desired offset is w, translate that row by w+u. It
then leaves with offset w+h_i, in either traversal direction.
After the last edge the offset at the initial vertex is changed
by z. A common translation of all rows normalizes the designated
row i to shift zero. Thus with other shifts t_v, the parity

    P(j) = f_i(j) + sum_(v in cycle minus i) f_v(j+t_v)

is a sum of the translated g's and just a pair B(j+w),
B(j+w+z) from one dictionary entry B. At z=0 the pair cancels.
Otherwise applying D_z kills the pair because z+z=0. Each
differenced periodic summand is invariant under its original
period space, so D_z P is still a sum of at most k such terms,
not 2k. The verified subroutine therefore supplies a short
program for P at gain zero, or for D_z P otherwise.

**Selection algorithm.** Put w=floor(gamma a/48), using the
large branch with w>=1. At row i enumerate sets of <=d-1
distinct earlier references, all their shifts, and all z.
Test the actual parity P above by the ordinary subroutine at
z=0, and D_z P otherwise. Retain the first ordinary success,
or w successes whose nonzero directions are linearly independent,
using greedy basis extension on the successful z's in fixed
order. In the latter case the references and shifts may differ
between directions. If neither condition is met, append i to
C. The bounded search costs at most poly(N) for fixed d,k:
there are <=sum_(j<d) binom(I,j) J^(j+1) trials per row.
It does **not** enumerate w-tuples of successful equations.

**Projection count.** Fix the completed run and any witness
graph. For each good edge i in C let S_i be the span of gains
of all cycles of length <=d in C whose last edge in scan order
is i. There is no such cycle of gain zero, and dim S_i<w.
Indeed all other edges of every such cycle were available when
i was added. The exhaustive tests cover all these directions.
An empty family gives the zero subspace, which is allowed.

For the count only, draw a uniform binary linear map pi from
the address cube to w bits. For each i, the probability of
noninjectivity on S_i is at most

    (2^dim(S_i)-1) 2^(-w) < 1/2.

One map therefore retains at least half the good edges of C
when keeping those with injective restriction. Color each
retained edge by pi(h_i). A monochromatic cycle of length
<=d is even, so its projected gain is zero. Its last edge i
is retained and the gain lies in S_i, forcing actual gain
zero, a contradiction. This step needs only injectivity at
the last edge, not any independence between the edge events.
Apply the girth count per color and add back exceptional rows:

    |C| <= I^(1-gamma) + 2^(w+1) V (1+V^(1/l))
        <= 5 I^(1-2 gamma/3).                                   (2)

Here 1/l<=gamma/4 and w<=gamma a/48. In particular
-gamma+gamma/4+gamma/48 < -2 gamma/3. No map pi or cycle
is calculated by the compiler.

## 3. Reconstruction including the guard price

For a row handled by differences let z_1,...,z_w be the chosen
directions. Complete them to a basis. For a live address j let
c_p(j) be its p-th coordinate in that basis and set

    j_0=j,             j_p=j_(p-1)+c_p(j) z_p.

The final j_w uses only b-w coordinates. The exact telescoping
identity is

    f_i(j) = f_i(j_w) + sum_(p=1)^w c_p(j) D_(z_p) f_i(j_(p-1)).

In direction p use the stored short program E_ip=D_(z_p) P
and add the at most d-1 shifted reference differences. This
uses only complete reference rows. Even when a bit c_p is
zero the formula is defined, and when all are zero the base
lookup alone is correct.

The base lookup costs poly(n) 2^(b-w) per requesting row.
All c_p and the bits of j_(p-1) are binary linear forms in j
for this fixed row. Substituting these into E_ip costs only
poly(n) per letter: compute the linear form by a parity
program and apply the prescribed choice of two even permutations
by constant-copy whole-product conversion. For example factor
the quotient of the choices into a constant number of conjugates
of the designated 5-cycle and its inverse, then include the
constant choice in the correct order. Gate on row equality and
c_p. Thus there is no 2^w expansion of the periodic programs.

For reference terms the linear forms can vary by requesting
row, so **do not** give their arbitrary linear substitutions
the translated-table discount. Instead fix p and enumerate the
2^(p-1) patterns alpha of earlier c bits. For each pattern
and each slot of the equation, the two arguments of a reference
row v for a requester i are

    j + t_v + sum_(q<p) alpha_q z_q,
    j + t_v + sum_(q<p) alpha_q z_q + z_p,

where all offsets are constants for that requester. These are
two ordinary translated groups as in (95.4), with at most I
requests and r=max(1,|C|) distinct references. A common mask
for this pattern is the disjoint sum over relevant i of row
equality AND the test c_p=1, c_(<p)=alpha using that row's
linear forms. It costs poly(n) I by balanced equality and
parity. AND it once with the grouped lookup. There are fewer
than 2^w patterns summed over p. Ordinary successes and
reference rows themselves use the original Q95 slots once.

Together, including guards, inversions and constants, a bound is

    poly_(d,k)(n) I J [
        2^(-t/16) + 2^(-w) + 2^w (r/I)^(1/16) ].                (3)

Indeed r>=1 and J>=I, so the grouped term also covers all
pattern guards. By (2) its bracket contribution is
O(I^(gamma/48-gamma/24))=O(I^(-gamma/48)). The base term
obeys the same estimate up to the floor. This gives (1).
The algorithm is deterministic with a fixed basis completion
and fixed first-success order. Every program can be evaluated
on all addresses and all five states. On small w or t use
the finite literal convention. No approximation enters (3).

## 4. Same-wire handoff

For either (96.5) on the original class or (1) on the enlarged
class, put z=floor(n/3), eta=theta/4. The live space in each
direction stays fixed when choosing a coordinate split inside
it for each bit and coset. There are at most 2^z candidate
splits per bit, so a shortest verified choice with fixed ties
is still computable in bounded poly(N,s(n)) time, including
enumeration of the endpoint and its inverse. Each side pays
at most

    n 2^(n-z) (1+2^((1-theta)z)) <= poly(n) 2^(n-theta z).

Eventually theta z>=eta n and z<=floor((1/2-eta)n), with
0<eta<1/8. This is the deterministic interface of
[Q32 Sections 1-4](../fixed-subcubes.md), including (32.1).
Using that construction at its stated scope yields the same
positive word on the same wires of length
2^floor((1-eta/64)n) for every spelling of a qualifying
endpoint. Price, checks, positive padding and finite fallback
are as in Q32. The same conclusion holds if literal slices
are included and the actual summed bound passes. Outside that
bound this is still an exact fallback, not an unrestricted
comparison result.

**Scope.** The new step uses the binary difference identity;
no conclusion for general additive output groups is needed.
The remaining structural restriction is (96.1) with few names,
few exceptional rows and the bounded periodic corrections in
Section 2, on the required slices in both directions. No such
representation is asserted for all short reversible inputs.
