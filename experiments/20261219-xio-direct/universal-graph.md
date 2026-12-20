# Q121. One finite law, no position requirement

20 December 2026. **Author proof of a sufficient task.** No proof
that a small predictor exists on general sources. [December B](plan.md),
[finite questions](finite-questions.md), [graph queries](graph-parity.md),
[layout-free alternative](review-q9-q11/general-hash.md). The last
reference suggests sharing a block across all positions on the
same side. Here we give a different law with O(n) public bits,
including the choice of chart. We can examine **all** the answers
before picking a routing layout. The reader needs neither extra
branches for the missing part of the block nor fresh queries at
training time.

## 1. The question

Use positive n-wire NOT/CNOT/Toffoli words (distinct wires,
rightmost acts first), N=2^n, any fixed polynomial bound s on
the input length. Fix a rational 0<alpha<=1/8, integer c>=1.
For sufficiently large n use

    k=floor(n/3), H=2^k, L=2^floor((1-alpha)k),
    a=floor(alpha n/16), w=k+2a, t=ceil(10^7/alpha),
    rho=(n+1)^(-c), beta=rho/4, g=ceil(log2(n+2)),
    R=1+8n 2^g, q=least power of two >=2^22(R+1) beta^(-4).

Use fixed polynomial bases of F=GF(2^n), K=GF(q), constructed
e.g. by enumeration and trial division as in [Q115](implicit-folds.md).
Use a fixed nonzero binary linear form lambda on K. Identify
n-bit vectors with F, using K **only** for the separate filter
calculation below.

* Sample uniform independent field elements C_0,...,C_(t-1)
  in F conditioned on invertibility of the binary linear map
  X -> sum_(j<t) C_j X^(2^j). Add an independent uniform bias
  in F. Write D for this affine map and D_w for its first w
  coordinate functions. The coefficient list with bias is the
  seed, even if a map could have more than one description.
* Draw a uniform binary k by 2a Toeplitz matrix T (independent
  bits on the k+2a-1 diagonals). Use the k-bit row index

      U(X) = [I_k T] D_w(X).

* For records (X,Y)=(X,P(X)), use p=ceil((2(t+1)n+8n)/g).
  Draw Z=(Z_0,...,Z_p) uniformly in K^(p+1), independently.
  The public question is (seed of D,T,Z), with answer table

      f_Z(u)=lambda(F_u(Z)),
      F_u(Z)=Z_0 sum_(X:U(X)=u) E_Z(X,P(X)).                      (121.1)

  The table suppresses D,T. One graph scan suffices to make it.

Here is E, fixed independently of the position, layout and D,T.
A binary filter string contains two formal chart seeds, one
for X and one for Y, followed by two permission bits p_0,p_1
for each bit of X,Y and their respective formal chart images.
Pad to a multiple of g. Assign the 2^g strings of length g
to the first 2^g distinct elements of K in basis order. Decode
each chunk coordinate from the corresponding Z_j, j>=1, by
the univariate interpolation polynomial of degree <2^g for
that bit on those labels. For a fixed record, each output bit
of a formal chart is a **binary linear function of its seed**,
since the powers of X or Y are fixed and field multiplication
by a constant is binary linear. Evaluate that same linear form
over K on the decoded values. Do not apply a Frobenius power
to any decoded seed coordinate. Now multiply the 4n factors

    p_0 + (p_0+p_1) l

where l is the corresponding raw bit or formal chart value.
This defines E_Z even away from labels. At a label point it
is the indicator of the prescribed literals; allow both bits
for a free coordinate and neither for a contradiction. Each
factor has degree <=2(2^g-1), so (121.1) has degree <=R. Its
dependence on Z_0 is homogeneous of degree one.

**Sufficient task.** In bounded poly(N,s) work give a bit of
a positive n-wire word of length <=L, or blank. As in Q118
also allow a direct whole-product conditional bit printer with
the specified price and affine substitutions. Require:

1. Expected absolute signed correlation >=rho with f_Z on
   uniform n-bit inputs (u,unused), averaged over this **one**
   question law and procedure coins, for every source. A blank
   has score zero.
2. Negligible-in-N comparison of the joint public question and
   whole response for every equivalent pair, including unequal
   input lengths, given both spellings, uniformly for nonuniform
   poly(N) tests. Table-only production gives equality.

**Conclusion.** Full comparison B, exact on every tape, same
wires and eventual common length 2^floor((1-alpha/10^6)n),
in bounded poly(N,s) work. The comparison includes poly(N)
fresh complete outputs. In particular with a deterministic
table-only solver the compiler is deterministic and equivalent
inputs give **identical words**. All steps below other than the
stated prediction task are unconditional.

## 2. Selecting the two sides

All seeds before conditioning, T and Z together have O_(alpha,c)(n)
bits. Enumerate the support by rejecting singular seeds. No
simulation of an unbounded sampler is needed. Fix an answer
bank for the forward source, and one using the same task on
the reversed spelling, hence on P^(-1). For each question
retain the highest scoring of ceil(16(n+1)^2/rho) independent
responses (one suffices if deterministic). For a [0,1] score
of mean mu the chance of score >=mu-rho/4 is at least rho/4,
including the trivial case mu<=rho/4. Except with probability
at most 2^O(n) exp(-4(n+1)^2), each orientation bank averages
at least 3 rho/4. Orient each answer by its actual uniform
correlation, with fixed ties and the better constant for blank.
Hereafter freeze the entire banks. The score for a seed is
the average signed correlation over T,Z after orientation.
At least a rho/2 fraction of seeds in each orientation score
>=beta by boundedness.

Use b=floor(floor(alpha n/10000)/16), m=n-b. Choose the
two seed charts independently for now. Apply fixed output
coordinate permutations so the first w unpermuted bits are
the last w main bits of A on x and first w main bits of B
on y, in order. Other bits fill the remaining coordinates
in order. The first m bits of the rearranged images are main
bits. We need both seed scores >=beta **and** the layout
bounds of [Q109 Section 3](weak-reversible.md).

For unconditioned linear coefficients, the images of any
j<=t linearly independent binary differences are independent
uniform n-bit strings. Indeed fixing all but the first j
coefficients gives a bijection from those j coefficients
to the j images. A nonzero homogeneous solution would give
a nonzero linearized polynomial of degree <=2^(j-1) vanishing
on the entire binary span of size 2^j. The uniform bias then
makes images of two distinct points independent uniform.

For clarity, invertibility costs only a constant factor. Let
V count nonzero vectors mapped to zero by the linear part,
and write (V)_j for falling factorials. Then E V<1,
E (V)_2=(N-1)(N-2)/N^2>=1/2 eventually, and E (V)_3<=2:
distinct triples are independent or the last is the sum of
the first two. Put Y=(V-1)_+. Then E Y V>=1/2 and
E Y V^2=E (V)_3+2 E (V)_2<=4. Cauchy-Schwarz gives
E Y>=1/16, so Pr[V=0]=1-E V+E Y>=1/16.

At boundary j=0,...,m the buckets are indexed by
(B[1..j],A[j+1..m]), writing A,B for the images of x,y.
Use the Q109 tag of length l=b+ceil(b/2) drawn from the low
bits, coarse key its b-bit prefix. In each bucket sum the
squared differences between counts in aligned dyadic key
intervals and their lengths over all b+1 levels. Sum over
buckets and boundaries to get W0. Before invertibility
conditioning E W0<=(m+1)(b+1)N by pair independence (each
count has variance at most its mean). As in Q109 count tuples
of t+1 records sharing a transition address and tag, whose
t differences from the first record are independent on **both**
sides. There are m-1+l specified bits split between the sides,
so their expected count over all transitions is at most

    m N^(t+1) 2^(-(m-1+l)t) = m N 2^(-(ceil(b/2)-1)t).

Conditioning on two invertible maps costs at most 256 in
each expectation. Thus the failure probability for

    W0 <= 2^18 rho^(-2) (m+1)(b+1)N,    no such tuple

is at most rho^2/1024 plus an exponentially small term in n.
This is less than the rho^2/4 lower bound for two good scores.
Select the first pair passing both tests by enumeration,
including explicit tuple checks if desired. All exponents
are constant for fixed alpha,c. The polynomial factor in the
W0 bound changes only polynomial factors in the P7 discrepancy
estimate. No tuple implies multiplicity <=2^t: at each greedy
extension with j<t differences, at most 2*2^j records are
excluded by the two affine spans since P is bijective.

## 3. Recover each required graph parity

Use [Q118 Section 2](graph-parity.md), with the following
replacement for its position-dependent grouping. Fix an
endpoint h=A[1..m] or B[1..m], or a transition

    h=(B[1..j],A[j+2..m]),    0<=j<m.

Let z be its length, m or m-1. Choose the longer side, with
fixed ties. Since w<=floor((m-1)/2) eventually, h contains
the entire chosen w-bit block. Use the corresponding bank,
(X,Y)=(x,y) on side A and (y,x) on side B. The chart D in
the question is exactly the selected unpermuted seed on that
side. For each T split the address as follows:

* i retains all coordinates of h except the first k of the
  block, in fixed order.
* u is the first k block bits plus T times its remaining 2a.

This is a bijection h <-> (u,i), since i includes the tail
needed to undo the sum. In particular **i consists of literal
chart bits**, independent of T. There are J=2^(z-k) slots.

Fix a conjunction C of literals of x,y,A,B. For each slot i0
set I_0=1 and encode the two unpermuted seeds and the literals
of C AND [i=i0] as field labels I_1,...,I_p. Relabel according
to orientation and undo the fixed output permutations when
naming literals. There are no tests of arbitrary affine
combinations in this filter. At the point I so defined,

    F_u(I) = XOR_(records at h corresponding to u,i0) C(x,y).

In particular this element is binary, before applying lambda.
An empty bucket gives zero, and contradictory literals also
give zero by the permission convention.

For one vote take uniform T, uniform common anchor Z, a common
uniform (n-k)-bit shift r, and one fair bit for abstentions.
At every slot take all s0,h0 nonzero in K. Index the frozen
bank at the question with this seed and T, and with weights
I+s0(Z-I) after multiplying coordinate zero by h0. By (121.1)
this reads the form lambda(h0 times input) on the unscaled
answer; these are all nonzero forms exactly once. For each
fixed slot and s0,h0 the weights are uniform because the
change of Z is invertible. Probe the response on

    (u, (i,0^(n-z)) + r)

using the **varying** i so that this is an affine injection
of all z bits. Gate the result by i=i0. The shift can be
shared because only a single reading's marginal requires
uniformity. At Z=I abstain for this slot.

For any distribution on addresses capped by 1/E0, E0=2^(z-a),
the induced mass on each w-bit block value is <=2^(a-w).
Two distinct block values collide under [I T] with probability
at most 1/H. For equal tails this is zero. Otherwise the
product of T with their nonzero tail difference is uniform:
in successive rows the first nonzero tail coordinate uses
a fresh diagonal not used by any earlier row (index diagonals
by row minus column). Consequently the expected l1 distance
of the induced row law from uniform is at most

    sqrt(H 2^(a-w))=2^(-a/2)

by expanding the collision probability as in [Q116 (116.2)](
random-parity.md). For fixed T the expected sign of each
reading depends only on u by the marginal and shift argument,
even though the slot determines I. Its mean on uniform u,
averaged also over T, is at least beta by the chosen seed.
Therefore the expected mean sign over an address from the
capped distribution and all forms and points is >=7 beta/8
eventually, initially including Z=I.

Apply [Q117 Sections 2-4](compact-parity.md) with degree R and
parameter beta. To check the critical conditioning, fix one
address, T and r. Conditional on Z!=I and the normalized line
direction V at this slot, write Z=I+t_* V. The scalar t_*
is uniform nonzero. After reindexing samples by t'=s0 t_*
and actual form, the bank entries are **fixed** by the point
I+t' V, form, seed and T. They do not depend on t_*. Do not
condition on any other slot, the original ordering or trial
selection. Thus the lists and their minimum-weight polynomial
are independent of t_* before using the single reference
F_u(Z). The Q117 exceptional probability bound
floor(beta q/64)/(q-1) applies both to false matches and to
simple-root failures on good lines. Its discarded degenerate
event here has probability q^(-(p+1)). The resulting expected
signed vote is >=beta/8, including fair abstentions.

Enumerate all T,Z,r and the bit (O(n) bits in total), measuring
the votes with the actual graph table. Select the first vote
of signed advantage >=beta/16 at each capped distribution.
Use Q116 Section 3 with rho'=beta/8, domain size 2^z and cap
1/E0, no children and no random exhaustion. The majority has
<E0 errors. Correct them by XOR of their address equalities.

## 4. Printing, comparison and scope

As in Q118 the reference F_u(Z) uses one H-entry table per
vote. For each parameter and form combine the J gated responses
by linear-price XOR **before** the line decoder. The line
locations and degeneracy flags are J-entry tables. Use [Q108](
exact-probes.md) with eta=alpha/16 for n-wire responses, or
the direct conditional printers. With the decoder, majority
and correction the literal cost per exact parity is at most

    2^o(n) [J 2^(alpha n/16)(L+1) + H + J + E0]
       <= N^(1-alpha/32)

eventually since J L<=2^(z-alpha k) and k=floor(n/3).
This is a bound on the actual conditional action on the
physical wires, not just on a circuit with shared fan-out.
Apply Q118 Section 3 and Q109 Sections 3-4 unchanged after
the chart selection: deletion is a disjoint union of literal
tests, and the constant tag multiplicity suffices for the
singleton and rank tests. Their total length bound is

    poly(n) (N/2^(b/2) + (2^(5b)+2^(b+l)) N/2^floor(alpha n/10000)),

which fits the claimed length. Use their deterministic finite
conventions, final verification and padding. Every failure,
including failure to find charts or votes, uses the padded
original outside the finite regime. This preserves functionality
on every tape even outside the successful class.

For comparison, draw the entire two banks **before** any score
checks. Each supported question has probability at least
2^(-O(n)) under the public law. A nonuniform test for a fixed
question gives a joint test by returning a constant off that
question. Thus the worst conditional comparison gap is negligible
in N, since even a sequence of maximizing questions can be
specified nonuniformly. The same holds for the reversed sources
because reversal is public, involutive and preserves equivalence.
Switch every independent answer in both banks and across all
fresh outputs, simulating the other entries with the two given
spellings. There are only poly(N,s) switches. Postprocess
deterministically from the common table and the banks, using
a common dummy on failure, then charge both honest negligible
failure probabilities from Section 2. A deterministic table-only
solver has neither a comparison gap nor failures on sources
meeting its score criterion in both directions.

**Open step.** Construct the solver of Section 1. In particular
one can run multiple deterministic table-only procedures and
select the best for each question. No single procedure need
cover the entire support. A small public question space and
a short spelling do not by themselves prove adequate score
at price L, and this result does not assert an implication
between the different prediction tasks of Q118 and Q121.

## 5. Smaller question family: one nonzero multiplier

**Author refinement from the second review.** Here is a different
sufficient law removing the very large constant t altogether.
Keep the other parameters of Section 1. Take D(X)=c0 X in F
for a uniform nonzero c0, **without bias**. Likewise use only
one formal n-bit multiplier per side in the filter, not
(t+1)n bits. Thus p=ceil(10n/g). The new law does not follow
by restricting the score in Section 1 to an exceptional event.
It is a separate target with the same conclusion.

Arrange both output permutations as before. For the proof of
the discrepancy bound first allow all multipliers, including
zero, and add independent uniform biases on the two sides.
The images of two distinct points are independent uniform on
each side: any two target images uniquely specify multiplier
and bias. The calculation of E W0 in Section 2 applies.
For any fixed multipliers **W0 is unchanged by the biases**:
at each boundary they permute buckets and XOR the same string
onto the coarse keys. XOR permutes the dyadic intervals at
each fixed level. Thus conditioning on nonzero multipliers
and removing the biases gives E W0<=4(m+1)(b+1)N.

Replace the no-tuple condition by an error budget. Append
the first 2b raw bits of x to the tag, not to the coarse
key. Use the same refined ordering everywhere, breaking ties
by x. Count pairs of distinct records colliding at one
transition address and the extended tag, before any deletion.
Call the sum over transitions C0. There are at most N^2/2^(2b)
ordered pairs with the required raw bits equal. For any one
pair the two nonzero differences on the two sides are sent
independently to uniform nonzero differences. On a side with
r specified coordinates the chance of agreement is

    (2^(n-r)-1)/(N-1) <= 2^(-r).

The coordinate counts sum to m-1+l before the raw bits,
so E C0<=m N 2^(1-2b-ceil(b/2)). Select two high-scoring
seeds with the Section 2 bound on W0 and

    C0 <= 2^10 rho^(-2) m N 2^(1-2b-ceil(b/2)).

This is possible by Markov and the same rho^2/4 lower bound,
with no other exclusion. The compiler tests both quantities
directly. The analogues of Sections 1 and 3 need no changes
beyond the shorter seed encoding. In particular a bit of c0 X
is still linear in the formal seed for fixed X.

Here are the changes in the sweep of P7 Sections 4-6, recorded
in [Q106](bank-charts.md). Consider the conceptual sweep with
the actual sorted list at every transition. This need not be
printed. Its discrepancy estimate uses only the coarse prefix
counts and the same global ordering within a coarse value.
It therefore still has error <=poly(n) N/sqrt(M), M=2^b.
The endpoint sorts use the true order, including the appended
bits, by the endpoint parities (a fully specified side already
isolates one record). In the printed transition visit each
extended tag once. Use its parity of retained records as
existence and its two pile-bit parities as the pile labels
when active. These are literal tests with deletion as in
Section 4. Use the exact same table-dependent offsets as
in the conceptual sweep.

On a block with no colliding pair this produces exactly the
conceptual transition. On every other block the printed action
is still a product of even local permutations, and can disagree
at **at most 2M points**. There are at most C0 such blocks
summed over transitions. Hamming distance between permutations
is invariant under composition on either side by a permutation;
replace transitions one at a time. Thus the extra error is at
most 2M C0<=poly(n) N/2^(b+ceil(b/2)), well within the sparse
repair budget. There is no need to identify the erroneous
blocks inside the word. The increased tag charge is
M 2^(l+2b)<=M^5, so the length and repair arguments remain
unchanged. This variant needs no isolation tests beyond the
singleton case on the good blocks.

## 6. A restricted solver by shared reference values

A suggestion from the first review supplies an actual
deterministic solver under a semantic condition. It works for
either law. Fix D,T,Z_1,...,Z_p, suppress Z_0, and let G be the
field answer table with Z_0=1. Write u=(z,v), with
j=floor(2 alpha k) bits in z. Use h=floor(alpha k/(2 log2 q))
public anchor strings z_1,...,z_h, for instance the first h.
For each z and possible tuple e of h field elements choose
the most frequent value of G(z,v) among v satisfying

    (G(z_1,v),...,G(z_h,v)) = e.

Use fixed ties and return zero on empty classes. Call this
choice M(z,e). Apply lambda(Z_0 times M(z,e)) as the predicted
bit, with the actual e(v) obtained by h small lookup tables.
All tables are computed from P before use, independently of
Z_0. The expected **signed** agreement averaged over Z_0 is
exactly Pr_(z,v)[M(z,e(v))=G(z,v)]: on a nonzero difference
multiplying by uniform Z_0 is uniform in K. The expected
absolute score is at least this probability.

Use the direct conditional printer. For each e test h field
equalities using the h tables on v and the predicted bit
table on z. XOR the mutually exclusive outcomes. Each
equality of a field value to a constant is a single boolean
table on v; balanced ANDs cost only poly(n) repetitions at
this level. Thus the literal price is bounded by

    poly(n) q^h (H/2^j + 2^j) <= L

eventually, including affine substitutions and all copies.
All choices are deterministic in poly(N) work. One may try
any poly(N) deterministic bank of anchor sets and layouts
and keep the highest measured score for each full question.

Consequently inverse polynomial modal coverage >=rho averaged
over the other parameters and in both orientations suffices
for identical words. The automatic frequency guarantee 1/q
is too small for Section 1. In particular this argument does
not close the general prediction step.
