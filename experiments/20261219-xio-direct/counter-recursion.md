# Q55. Two additive counters: constant comparison and average utility suffice

20 December 2026. **Author proof of a conditional reduction.**
This is an alternative to [Q53](triple-translation.md) for the full
[December B](plan.md) input range. It supplies [Q18](plain-linear.md)
with the shared public preprocessing convention of [Q10 Section 6](point-slot.md)
from a constant-tolerance problem of the
same linear form. The extra private bit is retained. There is no
additional security assumption, work on the underlying premises or
claim that the required bottom algorithm has been found.

The central feature is the finite difference of a cyclic convolution.
An adjacent difference equals a geometrically weighted sum of products
of two differences, *one on each counter*. Two counter calls have a
common public parent. [Q54](counter-product.md) is what permits a
quadratic comparison bound despite that dependence.

## 1. Sufficient task and fixed constants

Keep [Q17 Section 1](rectangle.md) parameters N=2^n, L=2^(m/2),
D=2^floor(m/1024), C=2^(n^4), q=2 C^2, R=Z/q, and J=C 2^(7n^2),
J'=C 2^(8n^2) from Q18. In particular L,D=N^Omega(1), with
potentially tiny fixed exponents, and D<=L^(1/512). A box of width
H is uniform on the integers in [-H/2,H/2), independently per
coordinate. Use binary residues and circular distances. Define

    t=ceil(n^(3/2)),      M0=2^t,        depth d=2 ceil(log2(n+2)),
    D_i=4^i D,            H_i=J 2^(4ti),              0<=i<=d,
    E_d=C 2^floor(15 n^2/2),     K=512,     C0=2^30 K^2.

All H_i divide q for sufficiently large n, H_d<=E_d, D_d=D poly(n).
Use only that asymptotic range. The i-th task issues a five-state
reader for the L residues

    A u + a y,                                                       (55.1)

given public A of size L by D_i and y of length L, private u in
R^D_i and a bit a. Use Q18's fixed instruction schedule with
the public rows of Section 7 and rightmost-first whole-product bit convention,
with the fixed totalizing readout even on a bad publication. The
complete issued list is compared, not just the numerical output.

**Only at i=d** seek one bounded poly(N) issuer of total price
L^(1-gamma) 2^o(n), some fixed gamma>0, satisfying:

* For independent uniform A,y,u,a and a uniform address, the
  residue read has circular error <=E_d with probability >=2/3.
  This includes the publication coins. No joint utility on the
  L readings is needed.
* For independent uniform A,theta,u and independent H_d-box e,
  put y=A theta+e. Given **all** A,y,theta,e,u compare issuance
  on (u,0) and (u-theta,1). Require gap <=1/(16 C0) eventually
  at every enlarged nonuniform poly(N) size, averaged over this
  experiment.

These are algorithm specifications, not premises about the
difficulty of any problem. At an intermediate i use H_i in the
same comparison. At level zero the comparison is (18.2). We
will obtain negligible gap in N there, with error <=J' at every
address simultaneously except with negligible probability under
the Q18 ordinary law, even for either fixed mode. No new oracle
is used. The lower levels need not themselves accept private
inputs of a different type.

## 2. One layer

Fix a parent level i<d. Public preprocessing is drawn once per
parent public instance and reused for **all** private uses there.
It has branches for counters c=1,2, positions j=0,...,t-1, and
repetitions r=1,...,m_j. Normally m_j=K(j+1)+1; at level i=0
instead use K(n^2+j+1)+1. These counts are odd. For each triple
independently draw:

* a uniform XOR permutation P of the address bits (translation
  by one uniform string), a fair bit f and k=(-1)^f;
* a uniform 3D_i by D_i matrix S, uniform L by 3D_i matrix X,
  U=[I;S], and a uniform R-column rho of length D_(i+1);
* a fresh H_(i+1)-box column h.

The child public data, with P acting on row indices, are

    A'=[P A-X S | X],     A'U=P A,
    y'=k 2^j P y + A' rho + h.                                     (55.2)

Prepare all descendants recursively at the actual new public data.
Include all preprocessing in the comparison. A child by itself is
given its own A',y' and its own descendant bank, **not** the parent
data or the lift coefficients. Other invocations can use the same
banks with independent private coins.

For a parent call on (u,a), choose r1 uniform modulo M0 and let
r2=a-r1 modulo M0, using standard nonnegative representatives.
Write b_cj for each counter bit, and w=(r1+r2-a)/M0 in {0,1}.
Draw independent uniform D_i-columns u_cj, one per counter bit.
Release

    w,            r0=u-sum_(c,j) u_cj.

At each repetition draw a fresh independent uniform D_(i+1)-column
V and release V. Issue the next call on

    b'=b_cj XOR f,        u'=U u_cj + V - b' rho.                 (55.3)

Do not separately release the counter bits, their values, u_cj,
b' or u'. At parent address l, take the reading at P l, subtract
(A' V)_(P l) and add f 2^j y_l. The true child value after these
corrections is

    (A u_cj)_l + b_cj 2^j y_l + b' h_(P l).                      (55.4)

This uses k b'=b_cj-f over the integers. Combine the repetitions
by the circular majority rule below. Sum the 2t answers, adding
(A r0)_l-w M0 y_l. Without the h's or errors this is exactly
(55.1). All private arithmetic before reading is bounded and the
issuer uses no comparison variables. All coefficients needed by
the reader are public or explicitly released.

## 3. Utility without conditioning a comparison on success

For i<d put

    E_i=6 t (E_(i+1)+H_(i+1)).

Eventually E_0<= (12t)^d E_d < J'. All these radii are much
smaller than q/8. Given an odd set of answers, take the first
answer with a strict majority of answers within twice the single
trial radius E_(i+1)+H_(i+1), counting itself. Use a fixed
default if none. If a strict majority are good, such an answer
exists, and it is within three radii of the desired unperturbed
quantity by intersection. This proves the claimed total radius
provided a majority works at every counter bit.

Here is why repetition really gives this guarantee. Suppose at
the child level the error probability averaged over the ordinary
independent data, fair mode and uniform address is <=1/3. For
fixed address l, position j and parent bit value b, consider
the conditional error probability of a fresh trial given just
the **ordinary parent** A,y. Conditioning further on any u_cj
does not change it since V makes the child private vector uniform.
The descendant coins are fresh in this marginal. We show that
except on a set of parent probability <=24^2 2^(1-2D_i) it is
<=3/8.

For fixed P,f the target child address and mode are now fixed.
Let F(A',y') in [0,1] be its error probability averaged over
a uniform child private vector and all remaining call randomness,
including the descendant bank. In (55.2) write

    z0=k 2^j P y + h.

Unconditionally P A,z0 are independent uniform since 2^j divides
H_(i+1), so h fills all low residues evenly. Apply the last
paragraph of Q54 to the lift from [P A | z0] to [A' | y'].
The conditional mean of F given [P A | z0] has variance
<=2^(1-2D_i). Averaging over h given A,y does not increase the
mean square deviation from its global mean: h and y have no
further effect once z0 is fixed. Finally average over P,f
using Jensen. The global means average to at most 1/3 because
P l and b XOR f are independent uniform. The asserted bound
follows by the second moment inequality.

For each fixed l take a union over all 2t possible (j,b).
Outside these exceptional parent instances, conditional on the
parent private choices through u_cj, the m_j trials of one
bit are independent, with errors <=3/8. This uses fresh public
branches, not private calls at one fixed child bank. The chance
of a bad majority is at most exp(-m_j/32) by the Bernoulli
tail bound. Thus the per-address parent error is bounded by

    2t 24^2 2^(1-2D_i) + 2 sum_j exp(-m_j/32).                    (55.5)

It is below 1/3 for every internal nonroot layer, in fact for
either fixed parent mode and fixed private vector. At the root
it is negligible in N even after multiplying by L. The same
public banks may serve other private uses, by marginal union
bounds as in Q18. This is not a statement of correctness for
all private calls chosen adaptively after reading the bank.

## 4. Neutral variables in the comparison

At the parent draw the comparison instance with y=A theta+e,
e an H_i-box, and name the private data (u-a theta,a), for
a=0 or 1. This section changes the **proof distribution only**.
For each repetition set

    theta'=k 2^j U theta + rho,
    e'=k 2^j P e + h,             y'=A' theta'+e'.

In the analysis replace e' by an independent H_(i+1)-box and
set h by subtraction, keeping h in the public data. For each
trial the variation cost is at most
L 2^t H_i/H_(i+1) <= L 2^(-3t), by translating the product of
intervals. Rebuild all descendants after the substitution,
including shared public tables. Encode intermediate h fields
as residues even outside their original box. The total change
per side is at most this cost times the number of child calls.
All full-context procedures are total on these encodings.

Parameterize the independent u_cj by

    u_cj=v_cj-b_cj 2^j theta

using fresh uniform v_cj. Then

    r0=u - sum v_cj + w M0 theta.
    u'=v' - b' theta',       v'=U v_cj + V - f 2^j U theta.        (55.6)

The equality for v' follows from b_cj=f+k b'. Independently
of the parent, theta' and v' are fresh uniform at each trial
because of rho and V. This is true even for different trials
sharing v_cj. In the proof one may draw these neutral values
first and reconstruct rho,V by subtraction. These reconstructed
fields are included in the comparison. No sign is needed to
supply any field in (55.6) except the actual private child
input. For each a replace w by one in both released fields,
at cost <=2/M0 per side since w=0 only for r1<=a. Leave the
counter rule unchanged.

With these changes, the two sides differ **only** by the total
of the two counters modulo M0. In particular all neutral data
and the entire public bank can be sampled before the counters.
The parent comparison gives the observer the original u and
theta, not the selected private input as an extra field.

## 5. The convolution identity

Condition for algebra only on the common neutral fields through
the trial inputs, but not the private child tapes. Descendant
banks can either be conditioned on here and averaged back, or
included in their respective channel records. Let F_c(r) be the
joint publication law of counter c at integer r, as a vector
of probabilities. Use the same context to evaluate both sides
and let

    (F_1 * F_2)(a) = E_r F_1(r) tensor F_2(a-r)

on the cyclic group of order M0. The tensor is ordered; it
represents independent channel coins given the selected inputs.
The difference at 1 and 0 is, with Delta_s the forward
difference on that group,

    - sum_(j=0)^(t-1) 2^(-j-1)
             ((Delta_(2^j) F_1) * (Delta_(2^j) F_2))(0).           (55.7)

Indeed Delta_s=(Delta_(2s)-Delta_s^2)/2, Delta_M0=0, and a
difference of the convolution can be placed on either factor.
This identity is on signed laws; no sampler uses negative weights.

For a fixed j and base r in (55.7), telescope each difference
over the actual changed bit publications, one repetition at a
time. This gives one signed challenge from each counter per
term. Other calls may be in the old or the new mode; the context
knows these bit choices from j,r and the position in the
telescoping order. It never uses the two challenged signs.
For one side a bit at position k>=j flips with probability
2^(-(k-j)) over uniform r, including at the most significant
bit before discard of overflow. The second counter starts at
-r, also uniform. Do not assume the two carry lengths independent.

At nonroot layers, if M_j(r) is the cost in changed repetitions,

    ||M_j||_2 <= sum_(k>=j) m_k 2^(-(k-j)/2) <=24 K(j+1).

By Cauchy-Schwarz, the average number of paired challenges
summed with the weights in (55.7) is at most
(24 K)^2 sum_(j>=0) 2^(-j-1) (j+1)^2 =3456 K^2.
The increasing repetition count in Section 2 costs a constant
here. Using the same large count on every bit would lose this
property. For the root only the linear comparison below is
needed.

## 6. Correlated comparison and recursion

Return to the joint averages before applying any advantage
bound. For the two selected calls the public labels are their
two A' matrices. Their joint law is Q54 Section 2 with common
A, adding independent row permutations P in (54.4). The same
norm proof applies: for a fixed permutation the reverse
projection has the stated norm, and averaging preserves the
bound. The conditional sampler given one A' draws P,S freely,
then sets A=P^(-1) A'U. The row permutations and S are
**edge context**, not fields in the child's advantage.
Thus (54.1) holds with rho<=2^(-2D_i).

Given each A', the independent child record has uniform
theta',v', independent e' in its prescribed box, its actual
column y', and the chosen child publication with bank. These
are precisely the child comparison records. A sign reversal
owing to the direction of the bit change or f is accounted
for by multiplying the pair test by the known orientation.
In the fair-sign experiments one can equivalently always take
the positive sign to mean mode 0, irrespective of the edge.
The orientation is then applied in the signed sum, not in the
conditional law of the visible record.

For clarity, the context sampler given a first record draws
the incident edge as above, including the second label. Draw
the parent theta,e,u independently, draw the v_cj and flags,
and recover rho,h,V for the supplied child by (55.2),(55.6)
and the two displayed definitions of theta',e'. For the second
challenge use independent neutral values and the prescribed
sign-randomized publication conditional on its label. For all
unselected calls use their independent neutral variables and
the specified hybrid modes. Construct every sibling subtree
on the proper public instance; for a challenged bank use its
supplied data. The opposite conditional sampler is symmetric.
This supplies Q54's edge context and both directions, including
the other rows. If estimating the signed expectation at one
record, the sampler draws **fresh incident edges** for each
trial. It does not need to sample two projections conditioned
on two arbitrary given matrices.

Let b be the next layer's gap at the required sizes. For any
integer Q>=1 the signed Boolean comparison per term costs
at most 2(b^2+4 rho+2/(Q+1)+2/sqrt(Q)), by Q54.
For sufficiently large n let delta=2^(-t/2). The union costs
of the box and carry changes over both sides together, and
all appearances of rho after the polynomial factors, are
<=delta uniformly, since log L=O(n) and D=N^Omega(1).
Equations (55.5)-(55.7) now give for every nonroot layer

    b_parent <= C0 (b^2+Q^(-1/2)+delta).                           (55.8)

At any layer including the root a direct coupling of r1 and
increment of r2 followed by individual telescoping gives

    b_parent <= P(n) (b+delta),                                   (55.9)

for a fixed polynomial P(n), e.g. 16 K(t+1)(n^2+t+1).
The one-record simulation is the same conditional procedure.
Use (55.9) on only the upper layers.

Ordinary call trees have 2^O(log^2 n) nodes, and one fixed
polynomial A(N) covers all ordinary auxiliary work and
context generation at all depths. By Q54 the test size after
one descent from S is at most c1 (Q+1)^3 (S+A(N)), using Q=1
for (55.9). Copy the parent circuit directly. There is no
polynomial power of S or evaluation of all expansion terms.

For each desired decay exponent c>=1, use (55.8) on the deepest
j0=ceil(log2((c+4)n)) levels, eventually fewer than d. Count
from the bottom j=1,...,j0 and use

    a_j=2^(-2^j)/(4 C0)       (including j=0),
    Q_j=ceil((4 C0/a_j)^2).

The sum of log Q_j is O_c(n), so only nonuniform poly(N) sizes
were required. The initial bound is <=a_0. Each of the three
terms of (55.8) is <=a_j/4 by induction and delta negligible.
At j0 we have gap <=N^(-(c+4)). All remaining (55.9) losses
cost 2^O(log^2 n)=N^o(1). Since c never entered the algorithm,
the comparison at the top is negligible in N.

## 7. Printed cost and scope

As in [Q18 Section 4](plain-linear.md), the residual dot products
with A or A' are evaluated **in parallel** with child readings,
not serially through every depth. Their maximum width is
D poly(n). By the Q10 Section 6 bound each has whole-product
price at most 2^o(n) D^128 <=2^o(n) L^(1/4).
The public columns, branches, permutation flags and any
address bits of P l are shared preprocessing from public data
only. A particular caller's r0,V and private choices give only
program constants. Do not store an L-entry private table of
A' V. Column controls referring to different lifts are used
at fixed positions, as in Q10. Their total number is bounded
by 2^O(log^2 n) poly(n) D per public row, and their generation
is poly(N). One can allocate every control separately as a
lookup: the charge in Q10 is per instruction, not per
private position times the number of all possible controls.

Specifically, as checked in the [independent review](binary-route/counters.md)
Section 3, prepare one tree per bucket, axis and counter position
of (18.3). Store permuted rows indexed by the **original** local
address, composing the path translations in advance. The tree
and tapes are part of the public record in (18.2); reuse the
supplied tree for every call on that same public instance in the
Q18 embedding. All other trees can be regenerated. Storage of all
extra public fields is <=2^O(log^2 n) (I/B) L D up to poly(n),
since D_d^2<=L D_d eventually. This replaces the incremental
storage estimate in Q18. The public bit uses a whole-row lookup;
the two private labels use the unchanged lookup of Q17 Section 5.
No reader limited to the unaugmented row of A,y is asserted.

At each layer all other arithmetic consists of sums, circular
comparisons, parallel counts and a first-success choice on
poly(n)-bit numbers and poly(n) arguments, of bounded-fan-in
depth O(log n) by carry-save stages and parallel carries.
Above any individual reading or dot product the added depth is
O(log^2 n); the total copying, including the call tree size,
is 2^o(n). Fixed schedules, totalization and common caps are
possible on all tapes. The effective Q18 price is consequently

    2^o(n) ( L^(1-gamma) + L^(1/4) ).

Any fixed smaller saving than min(gamma,3/4) works, since
log L=Omega(n). Thus Q18 and its Q17, Q9 and outer handoffs
keep their earlier *separate* dependencies. In particular
one still needs their independent primitive comparisons, the
exact verification and same-length fallback at the end, and
a hybrid over fresh calls. Q55 introduces none of these as
a new assumption. It only supplies the previously missing
interface **if** the bottom issuer can be constructed.

**First open step.** A short real publisher for the rounded
values in Section 1 with constant joint comparison gap and
constant average error is not provided. Printing the literal
table is too long; a short ordinary arithmetic implementation
alone does not give the comparison. This result is neither a
claim of an unrestricted sampler nor a security test.
