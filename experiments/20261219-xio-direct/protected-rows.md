# Q84. Comparison gap strictly below squared sign gain

20 December 2026. **Author proof of a conditional reduction.**
[December B](plan.md), using [Q83](parity-reader.md) with a
different amplification schedule. Same two experiments of
Q83 Section 1, same matrices and sizes, same allowed programs
and independent ordinary inputs. One may now ask for **any
fixed pair of constants** tau>0 and b0 such that

    mean sign gain >= tau,     comparison gap <= b0 < tau^2.      (84.1)

Require the gap eventually at each enlarged nonuniform
poly(N) size. As there, c is a fixed dyadic in (0,1/2).
There is no factor depending on c in (84.1). The difference
between the compared parity strings is disclosed to the
observer, not to the algorithm. The restricted tests below
are only intermediate distributions in the constructive
proof. A short publisher satisfying (84.1) is still missing.

There are two changes. A different small set of addresses
is kept intact in each call. There the gain does not suffer
the erasure loss of Q83 Section 3. Second, before making
any repeated measurements we can square both bounds at
essentially no loss in their ratio. This matters when b0
is close to tau^2.

## 1. Randomization outside a fixed set of readings

Keep M,k,p,t,r,l,D_i of Q83, including D0=k^2+2k+2.
Partition the M addresses evenly into q=2^ceil(log2(n+2))
parts, eventually q divides M. For each part I build an
independent issuer and use its answer only on I. All parts
use the same input matrix and vector. Set

    a=|I|=M/q,   b=M-a,    s=(M c-a r)/b,    h=(s-r)/(1-2r).

Eventually s tends to c, so 0<h<1/2. Restrict the
intermediate comparison to any fixed pair of weights

    |w_1-a r| <= n sqrt(a r),     |w_2-b r| <= n sqrt(b r)         (84.2)

inside I and outside respectively. At any level the two
subsets are uniform at their prescribed weights, independently,
in the averaged child comparison. The root will again have a
bound uniform even at every fixed difference d0, neutral
input z and error pattern f with those weights, averaging
the parent matrix subject to A d0=f. The iid root in Section
2 of Q83 violates the weight test for any part with probability
at most 4q exp(-n^2/3), unconditionally. Indeed ar and br
are exponentially large in n. This test is for analysis only.

At the bottom layer use the Q83 Section 3 change, but
add the row masks **before** the row permutation. Set

    A'=P(A+B) Q^(-1),     z'=Q z + V.

Use zero B rows on I. Off I use the same iid row law as
there: an independent uniform vector with probability 2h,
zero otherwise. P is a uniform permutation of **all M**
addresses here. The corrected reading at every j in I is
the child reading at P j multiplied by (-1)^(A' V)_(P j).
For fixed z,j in this experiment with A uniform and j in I,
A' is uniform independently of P,Q and all row masks,
and z' is fresh uniform. The gain is at least tau at every
such address, with no erasure factor.

## 2. Why the full comparison still applies

Fix d0,z,f as above and draw A uniformly on its prescribed
fiber. Then d'=Q d0 is uniform nonzero and the new pattern

    f'=P(f+B d0)

is independent of d'. It is exchangeable, not just
exchangeable within each part. Its count has the law

    w_1 + Bin(w_2,1-h) + Bin(b-w_2,h),                            (84.3)

with independent summands. We show that its TV from iid
rate c is o(1) uniformly in (84.2).

First mix over w'_1,w'_2, independent with binomial laws
of rates r and lengths a,b. Changing w_1 by one shifts a
sum by one; changing w_2 by one changes one Bernoulli
parameter. In each case at least (b-1)/2 common summands
have identical parameter h or 1-h. As in Q83 Section 3
the TV per step is O_c(1/sqrt(b)), by the largest binomial
atom and contraction. Thus mixing costs

    O_c((n+1)(sqrt(a r)+sqrt(b r))/sqrt(b)) = o(1).

The resulting count distribution is the sum of independent
Bin(a,r) and Bin(b,s). It remains to compare this with
Bin(M,c); merely comparing their means would be insufficient.

For a direct proof use the probability generating factors
L(v)=1+v(x-1), and interpolate v=c+u(r-c), w=c+u(s-c)
for 0<=u<=1. Since a(r-c)+b(s-c)=0,

    d/du [L(v)^a L(w)^b]
      = a(r-c) (w-v) (x-1)^2 L(v)^(a-1) L(w)^(b-1).

The coefficient one-norm of the expression after the
scalar prefactor is O_c(1/b). Indeed split b-1 trials
into two nearly equal parts, attaching one (x-1) to
each. Each one-norm is twice the largest binomial atom,
O_c(1/sqrt(b)) uniformly along the interpolation, since
w stays away from zero and one. Convolution multiplies
the bounds and L(v)^(a-1) has norm one. Integrating gives
O_c(a/b)=o(1). Since the patterns are exchangeable, TV
of the counts equals TV of the entire patterns.

**Incident context.** The child matrix is again uniform on
its fiber conditional on the public transform, given d',f'.
To sample that transform in reverse given one record, use
the conditional Q of Q83. Draw the number of final ones
among the w_2 input ones off I by the product of the two
binomial masses in (84.3), constrained to the supplied
total minus w_1. Choose these positions and the other
off-I ones uniformly in their respective sets. Leave I
unchanged. This specifies f+B d0. Sample B and its public
marks as in Q83, with zero rows on I, and P uniformly
sending the specified string to f'. If the count is outside
the support, use a fixed common test value instead. This is
allowed because the above TV bound includes that probability.
Complete A=P^(-1) A' Q+B and V=z'+Q z. This uses only
the neutral input, not which response arrived. Use the
finite interval and tape rules in Q83 Section 6 throughout.
Consequently the bottom comparison costs b0+o(1) on every
allowed pair of weights. The o(1) includes both endpoint
changes and does not have to be negligible yet.

## 3. Multiplication before repetition

At every lift (83.2) before the bottom transformation,
use P uniform among permutations preserving I. This is
why the intermediate labels carry **two** weights. The
reverse sampler draws a uniform permutation taking f to
the new pattern separately within I and its complement.
All the norm estimates of Q83 Section 4 hold unchanged:
their projection calculations were at fixed permutations,
and the parent matrix still has only the one prescribed
action on d0. The independent neutral values and all the
edge samplers of Section 5 are unchanged as well.

Fix a constant s0>=0 to be chosen, let K=2^s0. On the
deepest s0 lifts use the binary split of Q83 with **one**
repetition on each share, no majority. For a fixed j in I
and any fixed input, conditional on the parent matrix,
the two corrected signed readings (relative to their true
share signs) have the same mean m(A,j). This mean is
independent of the values of the shares, by their fresh
translations V. The two branches use independent matrices
and coins given A. Thus the product gain is exactly

    E_A m(A,j)^2 >= (E_A m(A,j))^2.

Since P j stays in I, a lower bound uniform over j in I
squares at this level. After s0 levels the gain is >=tau^K.
For the comparison at one level the exact tensor factor
1/2 of Q83 Section 5 cancels the factor two in converting
(54.2) to differences of Boolean tests. With m=1, use
that bound **before** its round up to (83.3). This gives

    b_parent <= b_child^2 + 4 rho + 2/(Q+1) + 2/sqrt(Q).

Use Q=n^2 here, for example. A constant number of levels
then gives gap <=b0^K+o(1), uniformly over (84.2). This
step is the reason an arbitrary strict constant ratio
in (84.1) is available.

## 4. One concentration lift

At the next lift use a single input instead of the two
shares. Make L independent repetitions at that input with
fresh shifts and take the majority of the corrected signs.
Take L the least odd integer >=1024 tau^(-2K). As in
Q83 Section 4, for each fixed j in I the conditional
mean at a uniform parent A falls below tau^K/2 with
probability <=4 times 2^(-2 D_i+1) tau^(-2K). Outside
this event the probability of a wrong majority is at
most exp(-L tau^(2K)/8). Both estimates take K fixed.
In particular the new gain exceeds 3/4 eventually at
each requested address. A single telescope in these L
repetitions gives gap at most

    L (b0^K+o(1)) <= 1026 (b0/tau^2)^K + o(1).

Indeed the changed input at each repetition is now
z'+d' versus z', with V and the outside context formed
from the neutral values. Other repetitions' modes are
fixed by telescope order, not the unknown comparison bit.

For all higher levels use Q83's ordinary split layers at
m0=4097 repetitions, C1=16 m0^2. Choose s0 large enough
that 1026 (b0/tau^2)^K < 1/(32 C1). Such a **fixed**
choice exists by (84.1), including b0=0. If constants
are not dyadic, one may take rational bounds strictly
inside the available slack. The concentration output now
has comparison gap <=1/(16 C1) eventually, and the gain
is more than sufficient for the m0-repetition estimates
of Q83 with lower bound 1/2. All o(1) terms were paid
before this constant threshold.

## 5. Returning to all addresses

For each part the remaining l-s0-1 lifts suffice for the
schedule of Q83 Section 6, since the number removed is
constant and the number required for a fixed final decay
exponent is at most log2(n)+O(1). Uniformity in (84.2)
and fixed parent d0,z,f is maintained. Use a hybrid over
the q parts at the root, drawing all other publications
and all their public coins from their own prescribed
procedures on the supplied root matrix. The comparison
is uniform at fixed data **averaged over the matrix**,
which is exactly what this embedding uses. No bound at
a matrix selected by a score is needed. The loss is at
most q times a negligible function plus the atypical
probability in Section 1.

Select each answer in its own part by one public membership
test. For instance convert the sign to a bit and AND with
membership, and take parity over parts. These costs include
all copies of a whole product. Only polynomially many
additional choices are charged, since K and L are constants,
q=O(n) and the height stays l. The price and all sized
reductions of Q83 Section 6 are unchanged up to polynomial
factors in n. Each address has its own gain >=3/4 at a
uniform matrix, so the proxy argument in Q83 Section 2
still supplies d=1/2. This retains the full unrestricted
handoff, not just a result on addresses in I.

**Open.** Produce a single short publisher with the two
properties (84.1) for the *same* constants and c. For
example a fixed sign gain 1/2 would allow any fixed gap
strictly below 1/4. The example is a target, not a result
about an existing algorithm. No primitive is tested by
these bounds.
