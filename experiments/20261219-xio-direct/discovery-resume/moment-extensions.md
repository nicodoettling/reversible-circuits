# Beyond the squared interpolation bound

21 December 2026, role 1 at 146675c. Same [parameters and
dependencies](moment-dictionary.md) for positive n-wire comparison
B, [Q142](../frequency-transport.md) at 0<eta<=1/16, with
W=2^floor((1/2-eta)n), L<=N^(eta/4). **Keep: unconditional
discovery procedures; coverage conditional on explicit criteria.**
These use only public pilots, not source-dependent word laws.

## 1. A fixed number of simultaneous trajectories

For any fixed integer b>=1 preserve the coordinates of
v(Q) tensor-powered to 2b in the dictionary instead of two.
Its size is at most 1+N^(4b), constructed in bounded poly(N,s)
time by the same prefix algorithm. Put V=v(Q)^(tensor b),
G_b=E V V^T, p_b=v(P)^(tensor b), and solve for Lambda_b
as in the main note using p_b. This gives another sufficient
public test:

    Lambda_b(P) <= (W/2)^(2b).                                    (M1)

In fact it suffices to have for every linear price Z(Q)=D.v(Q)

    |Z(P)| <= (W/2) (E Z(Q)^(2b))^(1/(2b)).                     (M2)

For (M1) implies (M2) by pairing the representing density with
Z(Q)^b and applying Cauchy-Schwarz, then taking the b-th root.
Every expectation on the right is exactly preserved. Thus
some dictionary path with a suitable sign pays at least
2 |Z(P)|/W. No roots are needed in the actual algorithm.
This argument does not raise individual bit expectations to
the b-th power. All 2b copies of the path are identical.

Here is an elementary conversion to (142.1), avoiding a real
optimization oracle. Use N^2 questions e=(x,y) with orientation
s_e=1 on the true entry of a row and -1 elsewhere. Give them
initial weights one. Let

    c_e = 1/W on true entries and -1/(4W) elsewhere,
    g_e = sign s_e [Q(x)=y] - c_e.

At current normalized weights w, maximize the weighted g over
the two signs of every dictionary path. Set D_e=w_e s_e.
If the true entries have total weight u, then Z(P)=u, so (M2)
gives weighted g at least

    2u/W - u/W + (1-u)/(4W) >= 1/(4W).

Require >=1/(8W) or stop with failure. Multiply the original
unnormalized weights by 1-lambda g_e with lambda=1/(64W).
Use T=16384(n+1)W^2 iterations. Since |g_e|<=2 and
log(1-v)>=-v-v^2 for |v|<=1/2, a question with nonpositive
cumulative g has final weight >=exp(-4 lambda^2 T).
Total mass is <=N^2 exp(-lambda T/(8W)), smaller because
T/(1024W^2)>2 ln N. The equal-weight list therefore strictly
meets (142.1). All updates use polynomial bit sizes (store a
common denominator of the unnormalized weights per step).
Any run passing the explicit tests works, whether (M1) holds
or not. Failure gives a concrete weighted obstruction **on
that dictionary only**. One can unite any poly(N,s) list of
dictionaries made with different pilots or moment tests.

For a binary schedule the coefficient test in the main note
applies to the lifted product as well. If S is the set of
nonzero original frequencies, then the frequencies for V
lie in bS, the set of XOR sums of b members allowing repeats.
Consequently |bS|<=(W/2)^(2b) suffices for **every** target,
even with |S|>W^2. The actual lifted support can be checked
by the same squared-norm traversal with matrices A_i^(tensor b)
and B_i^(tensor b); no need to enumerate bS. For example all
translations on n bits have Lambda_1=N and Lambda_2=N (a
single image fixes the translation, and the masses are 1/N).
They fail the first test but pass (M1) for b=2 eventually.
The allowed number b is a constant independent of n, with
no assertion that taking b to grow would preserve the runtime.

## 2. Preserving unknown tests of the trajectory

More generally let phi be any polynomial-dimensional rational
feature vector of a prefix with public linear edge updates.
Include a constant for affine updates. Take polynomial bit
description length and a fixed initial vector. Preserve

    (1, phi tensor phi, phi tensor phi tensor v(Q)).

The elimination in the main note still applies because the
updates are linear. For a common denominator of coordinates
along one path use the product of common denominators per edge,
including the initial vector. Absolute magnitudes grow by at
most dimension times maximum matrix entry per step, so bit
length remains polynomial. Clear denominators in the pivot
minors, which still have polynomially many bits. The list
size is at most 1+(N^2+1) dim(phi)^2.

This preserves simultaneously **all** reweightings

    Pr_new(Q path) proportional to Pr_old(Q path) (z.phi)^2

in the sense of equal normalizing mass and equal image
probabilities, not equality of distributions on words. No
knowledge of z is required. Any signed mixture of such laws
attaining true entries >=2/W and wrong entries <=0 gives the
same bounds on a mixture on the explicit dictionary. Here
signed mixture means a probability mixture with a fixed
output sign per term. Maximum weighted g is therefore large
enough in Section 1. The input may be an unstructured law of
tiny success probability. In particular:

* If a nonzero test on the support vanishes except at the
  desired endpoint, that endpoint **must actually occur** in
  the dictionary. One can find it by comparing the retained
  words with P. No probability lower bound and no knowledge
  of the test or its coefficients are required. Indeed every
  wrong-entry mass of the reweighted law is zero and all
  contributions to it are nonnegative.
* A concrete universal feature list for a polynomial-length
  gate schedule is all indicators specifying up to
  floor(C n/log2(n+2)) choices at arbitrary positions, for
  fixed C, together with all coordinates of a fixed number
  of prefix tensor powers at all times and their products
  with those indicators. The alphabet must have polynomial
  size in n,s. Initialize indicators at one and multiply by
  zero on conflict. Freeze copies of any live trajectory
  vector at named times by linear updates. The dimensions
  are polynomial in N,s. One can include products of any
  fixed number of these features. Thus unknown **linear
  combinations** of all these tests can isolate even a
  collection of rare paths; this is not an enumeration of
  possible coefficient tables.
* For example if the number of different agreement counts
  |{x:Q(x)=P(x)}| strictly below N in the pilot is at most a
  fixed k, and P occurs, the polynomial having those counts
  as roots isolates P. Its value lies in the span of terminal
  tensor powers through k. The dictionary need not know the
  counts in advance. Even a single path among 2^poly(n)
  choices can be kept this way.

These conditional guarantees need not use the same pilot and
can be combined by pooling paths. One cannot keep an unknown
number of arbitrary tensor factors at this cost. The universal
schedule covers all short words, not necessarily by isolated
paths, a controlled number of frequencies or a good price
(M2). Obtaining such a bound or a different successful
generator for every short input remains open.

## 3. Exact calibration against the concurrent Q143 construction

Use just the tuple uniformity and gate independence specified
in [Q143](../tuple-laws.md) Section 1, SHA-256
91a879d3a0d4b81aa0b82ad93d973ace633843ba1702acab17394a89a2184921.
This is a deduction from those stated properties, not another
audit of its construction. Here use the **one unconditioned**
pilot with r+2 blocks. Write

    H(Q)=|{x:Q(x)=P(x)}|.

**Scale of the moment test.** At tuple order >=2b, the first
2b moments of H are identical to those under a uniform
permutation. Indeed each falling factorial moment through that
order is one, by summing distinct-point events. Expanding the
ordinary 2b-th power by partitions gives E H^(2b)<= (2b)^(2b).
Consequently (M2) fails on the single linear price H: it takes
value N at P. And Lambda_b>=(N/(2b))^(2b). For b=1 the exact
answer is 1+(N-1)^2: the density

    h=1+(N-1)(H-1)

has mean 1 and this second moment. Conditional on Q(x)=y the
mean of H is 2 if y=P(x) and (N-2)/(N-1) otherwise, by the
two-point law. Hence h represents P. It is linear in v(Q)
(the constant also is), so Section 3 of the main note proves
minimality. Thus we get a real public signed representation
of **every** P from a two-point uniform pilot with charge <N,
but not the required W bound from this estimate.

**What rare tilts cannot do on this pilot.** Fix b and
order >=2b+1. Allow any linear combination f of products
of indicators specifying <=floor(r/2) gate values, times
<=b terminal entry indicators. The coefficients can depend
arbitrarily on P. For E f^2>0,

    E[H f^2] / E[f^2] <= n+1                                   (M3)

eventually. In particular no probability mixture of these
square tilts with either sign can meet (142.1), which would
require total true signed mass at least N/W. Even an exact
signed representation using them as atoms needs total absolute
weight >=N/(n+1).

Indeed E f^2 and E[H f^2] are unchanged if the word's terminal
permutation in these expressions is replaced by an **independent
uniform permutation**. Expand monomials. Each needs <=r gate
positions and at most 2b+1 terminal entries. Inconsistent
entries give zero; for a partial bijection the Q143 joint
probability factors by conditioning on just those endpoints.
Now fix all gate values in the independent model. As a function
of the uniform permutation, f lies in a translation-invariant
space of dimension <=(b+1) N^(2b). As in (143.2), the sum of
squares of an orthonormal basis is constant, equal to the
dimension, so the maximum of f^2 is at most that dimension
times its mean. For **uniform** permutations Pr[H>=n]<=1/n!
by the n-th falling factorial. Therefore the portion of the
weighted mean of H from H>=n is at most

    N (b+1) N^(2b) / n! = o(1)

times the mean of f^2 for fixed b. The rest costs at most
n times that mean. Integrate over the independent gate values.
This proves (M3); no n-point claim about the original pilot
was made. In particular this conclusion survives a moment
compression preserving those exact features.

## 4. Intermediate records at different times

There is a stronger bound on the same independent-block pilot.
Let B=r+2 be the number of blocks and assume **each block**
is uniform on tuples of order <=2b+1. A term may be arbitrary
in any e<B of the blocks. In every other block, with the rest
fixed, require it to lie in the linear span of products of
<=b entries of that block's permutation matrix. The exceptional
blocks can be different in every term. For any sum f of such
terms with nonzero second moment,

    E[H f^2]/E[f^2] <= (n+1) B/(B-e).                           (M4)

For example a term specifying q gate values and b prefix
trajectory entries at **arbitrary different times** qualifies
with e<=q+b, provided q+b<B. A block containing a specified
gate or a time interior to it can be exceptional. Holding the
others fixed, each whole included block enters a prefix
entry through a single matrix entry, since its neighboring
factors are fixed permutations. Entries at times before
that block are constant in it. The same holds for suffix
entries or interval entries with both partial boundary
blocks charged. No joint independence of the prefix probes
themselves is needed.

Proof. In the real L2 space of each block split off the subspace
of these degree-at-most-b functions of its permutation, with
orthogonal complement. Independence gives an orthogonal
decomposition of the product space indexed by sets S of
blocks in the low-degree factor (tensor the two projections
at each block). Write f_S for the resulting components.
Every term above is annihilated whenever the complementary
projection acts at a nonexceptional block. Hence f_S=0
unless |S|>=B-e. Put

    g_j = sum_(S containing j) (B/|S|) f_S.

The average of g_j over j is f. Orthogonality gives

    average_j E[g_j^2] = sum_S (B/|S|) E[f_S^2]
                       <= B/(B-e) E[f^2].

Fix all blocks but j. Then g_j is low-degree in the j-th
block, and H is the agreement count with a permutation P'
obtained by undoing the two fixed surrounding products.
The single-block version of (M3) applies by tuple uniformity:
replace only this block by a uniform permutation in the two
moments. Thus E[H g_j^2]<=(n+1) E[g_j^2]. Apply the pointwise
inequality f^2<=average_j g_j^2 and integrate, using H>=0.
This proves (M4) even when different terms almost cancel;
bounding each term individually would not have done so.

Since B is polynomial in n, this also precludes (142.1)
for signed probability mixtures of the indicated square
tilts on this pilot. It does **not** preclude arbitrary
selections from the compressed support, other pilots, or
streaming features outside these spaces. Searching the
support can succeed on an easy P even when (M2) fails
completely.
