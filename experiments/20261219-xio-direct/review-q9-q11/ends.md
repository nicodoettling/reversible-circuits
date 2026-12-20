# Q79: one-sided switches, private mask calls and thinner schedules

20 December 2026. **Keep, conditional reduction; partial construction.**
[Checkpoint and price qualification](ends-checkpoint.md) for
[Q79](../two-ends.md). Use the [December B](../plan.md) model:
N=2^n, equivalent positive same-wire NCT words, rightmost first,
not a uniform bridge. I keep [Q76](../independent-batches.md)'s
average sign over the iid input tuple s, random slot and address,
bounded poly(N) generation, complete published records, nonuniform
poly(N) tests including source data and negligible-in-N gaps.
No construction problem below is proposed as an assumption.

**Results.** A single-arm test with only the left state is enough;
in a bounded-label regime even unconditional paired sample tests
suffice. There is a direct two-key mechanism reaching statistical
change of ends on a pair of freshly randomized private projections,
with arbitrary setup-dependent record tables. Neither that fact
nor the mask-only security calculation gives the missing utility
and removal together. Separately, a deterministic equal-radius
schedule gives a better physical exponent for a Q79 solution,
including a star solution. For subpower endpoint and global costs
one gets any physical saving below 1/6 rather than 1/10 in the
example in Q79 Section 3.

## 1. A strictly one-sided version of change of ends

Use Q79's records and syntax. In the **single-call** comparison
change the disclosure from (P,x,Q,y,s) to just

    (P,x,Q,s).                                                    (E1)

This drops the right state and all nonpublic right coins. The
removal comparison is unchanged. The price and the conclusion
beta_batch <= beta+(B-1) gamma remain unchanged.

Indeed fix the target and a changed column of the target row.
Every other row of that column uses L, so the supplied public
Q is enough **for the entire column**. Generate the rest of the
target row using the supplied x and newly generated independent
right setups, including the ones already switched. Generate all
other left setups independently. Keep the same public records
at every incidence and the original iid payloads. Given (E1)
the missing right state affects only the one supplied program;
there is no need to sample it, or use a conditional assumption
given a particular x. Apply the one unconditional comparison
per switch and then the removal step exactly as in Q79. This
also works in the partial rectangle, on occupied cells only.

For example append an independent private fair coin to each
Right state. A redundant label in a program could be that coin
on Rgt and a fresh coin on L. Its law agrees in (E1) but
need not agree when y is given. This is purely a scope check
on the two conditions. The simplification uses the one-row
switch order and does not automatically apply to arbitrary
threshold schedules that already use the same right state.

## 2. Two calls instead of a large star in a bounded-label regime

Here is another sufficient test for the square, requiring **no**
state disclosure. This is useful when there is a small random
choice of final action even if the public record or the program
has a long bit representation. Fix a publicly computable common
response interface consisting of:

* an independent public coin string w for each issuance, with
  the same samplable law at the two ends given P,Q,s;
* a label j and a common bounded postprocessor of P,Q,s,w,j and
  fresh independent coins returning the entire program. It must
  not need the end, the setup state or other channel coins.

Here w is conditionally independent of the private states given
P,Q,s; it can also include a shared test challenge drawn by the
reduction. One can take j to be the entire program. Assume that
for each P,Q,s,w,x the **L** label law has support at most K
for K=poly(N). There is no bound on Rgt support. One can
instead allow mass <=epsilon outside such a set on average.

Use two samples at the **same** P,Q,s,w. In LL reuse x and
use independent remaining coins. In LR use x and y. In RR use
two right states that are independent conditional on the same
Q, and independent remaining coins. In particular RR needs a
forward method of drawing that *joint* setup if used as a
computational test; a syntactic example is a public seed Q
and independent private extensions drawn at setup. Do not assume
two hidden openings are available for an arbitrary setup. Reuse
of the very same y is **not** generally the stated RR law.
Alternatively one may prove the following numerical estimate
by summing over the prescribed setup distribution directly.
In each case record only the probability that the two labels
agree. It suffices that

    c_LL - 2 c_LR + c_RR <= eta.                                  (E2)

This is one unconditioned inequality. It is not a claim that
small support or a one-point success comparison implies (E2).

To prove the assertion, condition for analysis on P,x,Q,s,w.
Let p be the L label law and q the Rgt law averaged over the
right state given Q. The left input has no right private data.
The three conditional probabilities are respectively the sums
of p_j^2, p_j q_j and q_j^2. The left side of (E2) is therefore
E sum_j (p_j-q_j)^2. The conditional TV is the sum of positive
parts of p_j-q_j. Outside a K-element L set this costs at most
its p-tail, and on the set it is <=sqrt(K sum_j(p_j-q_j)^2).
Averaging and applying the common postprocessing gives

    gamma_(E1) <= epsilon + sqrt(K eta).

In particular for a deterministic L label given the displayed
data, just 1-c_LR suffices, by coupling, without RR. All bounds
telescope only over occupied arms. The two samples reuse the
payload and public coins by **definition of the smaller test**,
not by conditioning two iid continuous or long records to match.
The support provision cannot be dropped from this proof: uniform
laws on two disjoint sets of size K have (E2) equal to 2/K and
TV one. The argument is for distributional closeness after
averaging out y, not a way to answer a programmed slot from
the other state. Section 6 of Q79 still allows general
computational stars outside this regime.

## 3. Two honest private projections from either end

This is an explicit, limited implementation of the **first**
comparison, not a solution of (75.1). It can accommodate arbitrary
additional record tables depending on each state without an
auxiliary-input security premise. In particular the end change
below compares even with both states given. Use the parameters
q=2^ell, d=n^C, ell=2 ceil(n^4/2), B0=2^(n^2) and
D=(d+1)ell+4n^2 of [A Section 2](../binary-route/array.md).
Take k=poly(n), e.g. enough bits for a seed tuple in Q77.

Each end draws a uniform k by d matrix X over Z/q and uniform
independent d by D matrix A. Publish

    A,  T=X A+E,

with independent signed B0-box entries of E, and any extra record
W made at this setup. Keep the entire private draw. At a fresh
tag u of length d define the k-bit projection

    J_X(u) = high bits of X u, one per coordinate.

One can sample a tag and its projection in either of two ways:

* private: u uniform, use J_X(u);
* public: b uniform binary of length D, u=A b, use the high
  bits of T b. Do not release b.

These joint laws, **including all honest setup coins and W**,
have TV at most

    e_proj = (1/2) sqrt(q^d 2^(-D))
             + 2^(-D) + 2^(-d) + 2 k (D B0 + 1)/q.              (E3)

Indeed replace a uniform tag by A b with the exact projection.
The conditional distance averaged over A is at most the first
term by the unit-difference collision argument of A. Even
conditioning additionally on fixed record fields in this
calculation is harmless when the setup is already fixed and b
is fresh. For the second change consider the **unconditioned**
draw of the honest setup and b. Unless b is zero, A b is
uniform given b. For the following bound it is simpler to
integrate over the matrix X as well: for a uniform tag u, except
with probability 2^(-d) at least one entry is odd, and then
every coordinate of X u is uniform. This accounts for the
2^(-d) term in (E3). On the good event a threshold
can be crossed only in one of two boundary strips, since
|(E b)_j| <= D B0. This is a union bound over k coordinates.
The setup, including any W, is unchanged in the coupling;
there is **no** assertion of a small conditional error on
every fixed private state.

Given any common bounded response kernel

    C = K(P,Q,s,u,v,J_X(u),J_Y(v); fresh coins),                 (E4)

where X,Y are the two private matrices, L uses private sampling
on the left, public on the right, and Rgt the converse. They
are each within the bound for one replacement of the ideal
kernel with two independent uniform tags and their true
projections. Include the tags in C if desired. With the
all-even charge included, twice this bound suffices for gamma;
ordinary ideal gain transfers at cost twice the one-replacement
bound, and ideal removal transfers at cost one such bound.
Setup widths and all tag sizes here are poly(n). Only the
emitted K, not the setup computations, is unfolded into the
reader. Any tables W consulted during evaluation still count
at their full Q79 price.

For (E4) alone one can even use public sampling twice; no
private advantage is asserted for independent projections.
The next construction imposes a **joint constraint** instead.

## 4. Either private end can set a prescribed sum of projections

Use independent private matrices X of shape k by d and offsets
x of length k, all uniform mod q. The projection of a public
tag (r,z) of lengths d,k is now

    J(r,z) = high bits of z + X r + x.

Use a uniform A of shape d by D, one extra independent uniform
d-column w, and publish A,w,T=X A+E,t=X w+x+e with fresh B0-box
errors. Extra W is still permitted for change of ends. For a
uniform tag, each J is exactly uniform even at fixed setup,
by z. For **given** j and its own private setup, an issuer
can sample the exact conditional law: choose r uniformly, choose
the lower ell-1 bits in each coordinate of a word h independently
with prescribed high bits j, and set z=h-Xr-x. This uses only
data generated by that endpoint.

For an arbitrary prescribed k-bit payload s, publish the two
tags subject to

    J_Left(r,z) XOR J_Right(r',z') = s.                            (E5)

L draws the right tag with r'=w_Right+A_Right b for a fresh
binary b, z' uniform, using the high bits of z'+t_Right+T_Right b
as the right projection. Set the left projection by the above
conditional recipe. Rgt does exactly the reverse. Either end
can also postprocess the two tags and the two projections by a
common randomized rule. Both are within

    eps = (1/2) sqrt(q^d 2^(-D)) + 2 k ((D+1) B0 + 1)/q

of uniform tag pairs conditioned on (E5) at the sampled setup,
in **joint** TV including both states. The first charge is for
replacing the passive tag distribution; z' is now an independent
uniform dither, so no all-even or b=0 event is needed for this
second construction. The second charge uses the error e+E b.
This coupling is before generating the active tag, so there is
no loss 2^k from conditioning. Both ideal sampling directions
are the same: for every fixed pair of setups either passive
tag is uniform and the other is uniform on the indicated fiber.
Taking k to be the Q77 four-seed payload length is allowed.

**A removal calculation for bare tags.** With no extra W and
no other response fields, even the second comparison holds
for a simulator ignoring Y. In the ideal law first fix both
projection labels satisfying (E5) (the first uniform), and
generate h,r at each side as above. Write D0=X r+x. Given r,
this is uniform independently of X. Generate the same public
record by

    z=h-D0,      [T | t-D0] = X [A | w-r] + [E | e].

Conditional on r and D0, [A | w-r] is uniform. Change the
k response rows successively to independent uniforms using A's
ordinary E(D+1) each time, synthesizing the other rows on the
same input matrix. The ordinary reduction samples r,D0,h
itself and sets w from the supplied last column by adding r;
it never needs the challenged row of X. Now t is uniform even
with D0 given, and z is uniform independently of h after D0
is integrated out. Thus independent uniform public fields and
tags simulate both sides at cost <=eps+2k E(D+1) for L.
This is a forward use of just the stated ordinary premise.

**Crucial limit.** This last experiment does not give a useful
reader of H(s). It supplies no target-dependent output at all
on the simulated side. Extra setup fields W and postprocessing
by either end preserve the **first** comparison, not this last
hybrid automatically. A precise remaining problem is to design
the extra records and response, for example as functions of
the two selected projection labels and tags, allowing average
reading and simulation given H(s). It is not enough to append
a disclosure of both labels to the bare-tag proof.

## 5. More efficient incidence for the unrestricted handoff

The following price improvement does not require the projection
approach. It applies to Q76 itself, hence to any valid Q79
square, star or threshold construction. The two objects called
groups and batches in Q76 are different: public streams depend
on the group, independent private setup on the batch. We need
**per row** distinct companion groups across all calls, not
that two groups never meet again when the row changes.

Take any fixed 0<lambda<=1 and 0<=alpha<lambda, omega<1.
Choose a fixed c>=2 lambda. Use b=floor(h/(1+c)), J=2^b,
I=2^(h-b), r=2^floor(lambda b), and Q76's L=8 F K=2^o(n)
calls per row. Use the Q76 one-batch interface at virtual
h0=2b, n0=4b, allowing this r also at lambda>=1/2.
Only the **interface**, not its original schedule constraint,
is invoked there. As in the
[crossed-scan proof](../binary-route/open-audit.md) Section 2,
n0=Theta(n); use max(n,n0) in outer repetition/estimation bounds,
keep M=2^(b+o(n)) at the virtual parameters. All enlarged sizes,
negligibility and slack transfer. We require

    tau = min(lambda-alpha, 1-omega, c-omega, c-lambda) > 0.

Then any physical scalar saving strictly below tau/(1+c)
works with Q76's controlled-cycle interface.

**Palette.** Construct r distinct integer vectors d of equal
squared norm in [0,H)^k. Here k tends to infinity slowly, with
k log(L+2)=o(b); for example use the integer part of
sqrt(b/log2(L+2)), eventually >=4. Take H the least power
of two with H^(k-2) >= 2 k r. Some level has at least r
points since there are <=k H^2+1 levels. Enumerate the grid
and take the first r of the first adequate level. The group
of colors is (Z/p)^k with p the least power of two greater
than 4 L H. Its size G satisfies

    log2 G <= k log2 H + k log2 L + O(k)
           = log2 r + o(n).

All these operations take poly(N) bounded work. No primality
or random sampling of colors is needed.

**Schedule.** Use rows (g,d,w), group g, where d is one of
the r vectors and w ranges over max(1,I/(G r)) labels.
Use G r max(1,I/(G r))=I 2^o(n) virtual rows. When G r>I,
include the I real row strings by zero extending on the left;
run the remaining slots on fixed auxiliary rows with fresh
private data. The real group is still read by a fixed projection
of row bits and constants. No extra physical wire or instruction
depends on the unused high bits. Use fresh independent public
streams per group and private streams per row as in Q76.
At call t in {1,...,L}, batch by (g-t d mod p,w), with an
independent cyclic shift of slot numbers. Each batch contains
every d once.

For a fixed (g,d,w), a companion of vector e!=d has color
g+t(e-d). It is not g, and these colors are distinct at the
same t by the size of p. If there is a repetition with t<t',
then t(e-d)=t'(e'-d) as an **integer** vector: the coordinate
differences are smaller than p. Hence

    e' = (t/t') e + (1-t/t') d.

Its squared norm is the common squared norm minus
(t/t')(1-t/t') ||e-d||^2, strictly smaller. This contradicts
the common level. The use of positive times is important.

Every batch thus has distinct groups and the iid payload law.
For the comparison, insert all supplied tuple components in
their original draw locations and propagate each public draw
to its full group, also at dummy rows. Complete the other
calls and earlier simulators exactly as in Q76 Section 4.
For the accuracy proof restricted to one row, all its companion
groups across calls are distinct and none is its own. Given
its data and own group streams, integrating out the rest gives
the required independent companion tuples, independently of
the fresh slot shifts. Do not retain other groups' coverage or
publication events in this marginal. This is precisely where
a repeated color at two different calls would have mattered.
Q76's one-row switches and error terms therefore still apply
with this G, allowing the padded row count in union bounds.
No new comparison or independence assumption is being made.

**Physical accounting.** Use Q76 Section 5, not a row-by-row
address substitution. For each fixed instruction, row sets
are compiled by listing the real points, so the vector label
map and the modular products in the schedule need not be
implemented in the printed circuit. After pins the group
conditions remain disjoint. Conjugate the common-address
calculation by the per-group partial-permutation completions
and gate it on the original-address subsets as in Q76.
This costs G J up to subpower factors, including group q
tables and all chunks. Borrow a disjoint restored target bit
as there; empty pinned positions require no new instruction.
The total price is at most

    2^o(n) [(I+J) M^omega + (I/r)(r+J) M^alpha + G J].

Relative to IJ the exponents saved in units of b are at least
min(1-omega,c-omega), lambda-alpha (since r<=J), and c-lambda,
respectively. This proves the claimed tau. The exact verification
on the unpinned addresses, fallback and reuse under arbitrary
o(n) subsequent pins are unchanged. Apply Q76 Section 6 with
any smaller saving in units of h; this is a physical rate,
not a new syntactic SC-list claim or a numerical assertion about
the final NCT exponent after the remaining handoffs.

For example c=2, lambda=1 gives b=floor(h/3), and Q79's two
ends with alpha=1/2+a give any saving below
min(1-omega,1/2-a)/3. For a=omega=0 this is 1/6. With the
threshold variant take alpha=a+1/l for l=d-t+1. The number
of endpoint types is constant, independent of the slowly
growing integer-vector dimension used to schedule **different**
batches. The separate ordinary inner and outer terms are retained.
The local publisher for the full B conclusion remains open.
