# Q135. One random parity on one random flat

20 December 2026, resumed fork at 146675c. **Author reduction;
general predictor not constructed.** [December B](plan.md),
[Q116](random-parity.md), [Q67](random-slices.md),
[Q32](fixed-subcubes.md), [Q134](component-probes.md).

Use just one kind of question about one output bit of the original
permutation. There are no recursive queries on the answers, programs
for reference bits, or score requirements on conditional prefixes.
There is a cost for the simplification: the prediction is on a
restriction to a random flat, and the length bound is relative to
that flat. An answer can use every wire, even though its target
ignores most of them. The sampler sees no prescribed training set.

## 1. Sufficient task, not a premise to assume

For N=2^n use positive n-wire NOT, CNOT and two-control Toffoli with
distinct wires, rightmost acts first. For any fixed polynomial source
bound s(n), allow up to s(n)+3 gates in a query. Fix a rational
constant 0<beta<=1/64. For large n set

    r=floor(beta n),  J=2^r,  k=floor(n/2)-2r,  l=k+r,
    d=floor(r/4096),  rho=2^(-d),  L=2^(k-3r).

Given a source R, let f be the first bit of its permutation. Sample
an independent uniform affine injection F of k bits into n bits
(uniform offset and ordered independent columns) and uniform
binary vector M of length J. At a uniform n-bit address (u,i,z)
of respective lengths k-r,r,n-k, the target bit is

    b(F,M,u) = XOR_j M[j] f(F(u,j)).                             (135.1)

The sum is over r-bit slots. The required bounded poly(N,s)
algorithm, given R,F,M, returns a positive n-wire word of length
<=L with a designated output bit, or blank. Alternatively it may
give a Boolean formula of <=L nodes in the convention of Q130.
No guarantee on any other output bit or on depth. Require:

1. The expected **absolute** uniform signed correlation with (135.1)
   is >=rho for every R. For each realized answer take the absolute
   difference of the fractions correct and incorrect over (u,i,z).
   Blank scores zero. Average over F,M and any private coins.
2. The joint law of (F,M,entire answer including blank) has
   negligible-in-N gap for any equivalent pair of sources under
   all nonuniform poly(N) tests given both sources. Different input
   lengths are allowed. There is no common setup across draws.

All tests of the score can use the full table; no claim that (135.1)
itself admits a short word. A single bit in one orientation suffices
because reversal of a spelling and an output wire swap (three CNOTs)
give the other cases, preserving equivalence. A table-only algorithm
gives zero gap for the question.

**Conclusion if supplied.** Full comparison B for this s, with
bounded poly(N,s) compilation, exact correctness on every input and
random tape on the original n wires, eventual common public length
2^floor((1-beta/1024)n), and negligible gap for the entire words,
given both spellings and any poly(N) fresh calls. The target is not
uniformity on words computing the same permutation.

## 2. Simultaneous rows and an arbitrary unused address

Fix the orientation, requested bit, and an l-dimensional linear
space S in the n-bit domain. In a trial in a coset of S choose
a uniform affine bijection

    (t,u,i) -> x,   lengths l-k, k-r, r

onto that coset. Each fixed t gives an injection F. Draw a uniform
M per t and store the **true** reference table b(F,M,u), one bit
per row. At each slot i ask for a fresh answer on F,M+e_i, where
e_i is the unit vector at i. Orient by its uniform correlation on
the whole n-bit address using the common table, with a fixed tie;
replace a blank by a fresh fair constant. A vote on x XORs its
reference with this oriented bit at

    (u, (i,t,z0) + c_i),                                         (135.2)

where c_i is a fresh uniform shift of the last n-k+r bits per
question. Here z0 is an arbitrary n-l bit string. It is not
stored as part of the address x. We will require the majority
to work for **all** z0 simultaneously on each nonexceptional x.
The t in the address uses the live coordinates of this trial,
not the fixed slice label hardwired in place of those coordinates.

Given F,u let g(F,u) in [-1,1] be the mean signed correctness
of an oriented response for b(F,M',u) under fresh uniform M',
response coins, and uniform values of its ignored input bits.
Then mu=E_(F,u) g(F,u)>=rho. For (135.2), the signed correctness
for f(x) has exactly this conditional expectation, independent of
the actual slot and z0: M+e_i is uniform and the true reference
XORs away every other contribution. No independence of answers
on different rows in the same trial is needed.

For fixed x and S let h(x,S) be the expectation of the vote sign
(+1 correct, -1 otherwise). Equivalently take a uniform affine
k-flat through x with direction inside S, parameterize uniformly
by F and use the row u containing x. Indeed a uniform affine
bijection of the l-space induces that law on the part containing
x, by symmetry and uniform parameterization within it. In
particular the slot of x is not an extra revealed condition on
the procedure.

## 3. Two incidence estimates

For uniform independent x,S we have

    E (h(x,S)-mu)^2 <= 2^(-r) + 2^(k-l).                         (135.3)

First average over S. The result h(x) averages g(F,u) conditional
on x belonging to the indicated row F(u,*). The unconditioned
row is a uniform affine r-flat. Replace g by its mean on that
flat, which is still bounded by one in absolute value. Let D map
point functions to their average on a flat; the adjoint under
uniform probability averages flats through a point. On mean-zero
point functions D*D has eigenvalue (N/J-1)/(N-1)<=1/J, because
the two-step walk stays with probability 1/J and otherwise goes
to a uniformly chosen different point. This bounds the variance
of h(x) by 1/J.

For fixed x let g_x(U) be the average over parameterizations of
x+U with the row chosen by x as above. Then h(x,S) averages this
function over all k-spaces U inside S. For clarity, write U_j
for averaging from linear j-spaces to (j+1)-spaces, and D_(j+1)
for its adjoint. Uniform measures are used at every dimension.
The squared norm of U_j on centered functions is <=1/2 for
1<=j<n/2. Here is a direct proof. On j-spaces

    D_(j+1) U_j = a I + (1-a) T,
    U_(j-1) D_j = b I + (1-b) T,
    a=1/(2^(j+1)-1),   b=1/(2^(n-j+1)-1),

where T goes uniformly to a different j-space intersecting the
current one in dimension j-1. The intermediate sum or intersection
is unique. The diagonal probabilities count hyperplanes or
one-dimensional extensions. Thus for the squared centered norms
lambda_j, starting at lambda_0=0,

    1-lambda_j >= (1-a)/(1-b) (1-lambda_(j-1))
                >= product_(t=1)^j (1-1/(2^(t+1)-1))
                 = 2^j/(2^(j+1)-1) > 1/2.

The first inequality uses the norm of the second operator on
centered functions and its positive coefficient in the first.
Iterating the averaging maps gives precisely uniform k-subspaces
inside a uniform l-space. Their squared contraction is at most
2^(k-l). Since g_x has variance <=1 this proves the second term
by conditional variance. Unlike the disjoint-direction estimate
in Q67 this allows k close to l.

## 4. A common direction, then exact repair

Call x deficient for S and the requested bit if h(x,S)<rho/2.
By (135.3) its probability is at most 8 2^(-r+2d). For each
orientation separately take n^2 independent uniform l-spaces S.
With probability >=3/4 per S, eventually, at most
N 2^(-r/2) points are deficient for **any** of the n bits.
This follows by the union bound and Markov. No algorithm to
recognize a deficient point is required.

For each S, each bit and each coset run

    T = ceil(128 (n+1)^2 2^(2d))

independent trials of Section 2. At a nondeficient x and a fixed
z0, a majority with ties counted as errors has failure probability
at most exp(-T rho^2/8), by the bounded sign tail bound. Thus
except with negligible probability all such majorities are correct
simultaneously for all x,z0, attempted spaces and bits: the extra
factor is only poly(n) N^2. Within-trial errors are not assumed
independent. In the actual construction evaluate the majority for
all x,z0 by table scans. Set aside each x where **some** z0 gives a
wrong answer on **some** bit. Choose the first S in each orientation
with at most N 2^(-r/2) points set aside, failing if none exists.
The probability of failure is negligible in N. On the set-aside
points override all answers with fixed correct values, via lists
of equalities on the l coordinates in the relevant coset only.
Every resulting bit is exact for every z0. This last uniformity
is used in the routing, not obtained by conditioning on which
queries it will make.

## 5. Literal price and routing

Use the chart choice of Q32 Sections 2-4 with live dimension l
(called z there) and eta=beta/4. The constraint
l<=floor((1/2-eta)n) holds eventually. For the selected side of
each transition there are at least floor((n-b-1)/2) supplied
main bits in that side, with b=floor(eta n/16) the slot width.
For each enumerated coset the left inverse on those positions
is an affine map onto the l live coordinates, of rank l before
pinning. At either end all main bits of the chosen side are
available. Pinning three for the insertion counter can lower
the rank by at most three. Inconsistent candidates are filtered
as in Q32.

For a fixed trial, enumerate its 2^(l-k) slices t, gating by
equality with the actual t. For one slice:

* The reference b(F,M,u) is an XOR of at most 2^(k-r) equality
  indicators. Print it **once outside the slot choice**.
* For each slot j gate its oriented response by i=j. In the call
  itself use (135.2) with the actual i and t, not hardwired
  values. Both the address and the gates testing i,t are affine
  data or tests of such data.

The map to the l live coordinates has rank >=l-3 on an external
context of dimension m'<=n-b. Its kernel has dimension at most
n-b-l+3<=n-l eventually. Complete the map once to an injection
with n-l linear forms z0, using extra zeros as necessary. This
completion is **common across all trials** of the majority. Each
trial then uses an invertible change on the l coordinates, a
permutation of the n coordinates, and a shift. Even off the
selected t,i the word has an injective affine precomposition.
The scan for all z0 permits this completion after chart selection;
it would not justify adversarially choosing separate z0 per trial.

Apply Q134 on the full n wires to each such word with the
injection just described, at cost (L+1)2^o(n). A supplied
formula uses [Q130](formula-products.md) and Q129 Section 4
instead with exponent 1+beta/4, costing at most
poly(n) 2^(k-3r+r/4+O(1)). The linearly growing local register
fits its fixed bank. Each returns a conditional triple on
specified local labels on **all** settings. As in Q109 Sections
3-4, affine tests use polynomial cost, XOR uses linear total
price via a fixed double swap and final conversion, and the
majority needs <=100 log(T+2)+O(1) binary AND/NOT depth by
carry-save summation. Its literal multiplier is at most
O((T+2)^200) by the triple commutator rule.

Summing the coset contributions for any one scalar label test
including all trials, then the overrides, gives at most

    poly(n) [ 2^(n-k) (T+2)^201
               (2^(k-r) + 2^r 2^(k-3r+r/4+o(n))) + N 2^(-r/2) ]
      <= poly(n) N 2^(-r/2).

Indeed 402d<=402r/4096. Summing over the n requested bits
is harmless. The last term is outside majority. Q32 only uses
the possibility of printing these bit tests on the indicated
affine queries, with all local labels restored except for the
requested action. Arbitrary substitution into an n-wire word
is **not** being assumed.

Thus Q32's label price (32.4) holds. Its deterministic chart
and tie estimates give bounded multiplicity, and the parity
tests isolate and rank candidates. Its endpoint sorts specialize
the three additional pattern bits in all eight ways; its
transitions need no such specializations. With M0=2^b and tag
length b+ceil(b/2), the cost including the final sparse even
repair is bounded by

    poly(n) [N/sqrt(M0) +
              (M0^5 + M0 2^(b+ceil(b/2))) N 2^(-r/2)].

This fits the claimed length with slack. Verify the table, word
syntax and length. Use Q32's deterministic padding by identities
of lengths two and five with at least six spare gates. For n>=2
take the maximum of the announced length and s(n)+6 publicly,
using the padded source on failure. At finitely many startup
sizes canonical enumeration is possible; n=0 uses the empty
word and n=1 needs the unavoidable length parity convention.
These operations are all bounded poly(N,s) work for fixed beta.

## 6. Joint questions, not separate marginal security

Preallocate every call, including at subsequently rejected spaces.
To index the cosets of each S use the quotient coordinates of a
deterministically chosen complement, shifted by a uniform independent
quotient element. Use that single shift for all positions sharing S.
Choose fresh bijections per bit, coset and trial. In particular at
a **fixed** coset index, slice t and slot j, the injection F is
uniform, including its offset, and the query mask M+e_j is uniform
independently. The coset shift matters: the lexicographically first
coset need not have this law.

For a fixed challenge position, given just its F and mask M':

1. Draw S uniformly among l-spaces containing the k-dimensional
   direction of F. Extend a basis by uniform independent-in-rank
   columns and take the span. This is the correct conditional law:
   before conditioning, given S each allowed ordered k-frame is
   equally likely, with offset uniform on the full domain.
2. The quotient shift is determined by the prescribed coset
   index and F(0)+S. Extend the k columns to an ordered basis
   of S uniformly. Set the offset of the l-bit bijection so
   its restriction at the prescribed t equals F. These are all
   the completions, equiprobable. Set the reference mask to
   M'+e_j, thus determining every sibling mask for this slice.
3. Generate all other choices from the original schedule, keeping
   this S and its shift for every use, the completed bijection
   for every slice of this trial, and independent private coins
   at all other calls. Use both given sources as needed for a
   hybrid. All masks, reference bits, orientations, trial checks,
   geometry, repairs and rendering use only common data or the
   compared answers. The shifts in (135.2) are not inputs to
   the predictor.

Thus a change of **one** answer in the full experiment reduces
to the random joint comparison of Section 1. In particular we
never condition that comparison on any chosen successful geometry
or on a favorable score. The number of positions is at most

    2 n^3 T 2^(n-k) J.

All draws have bounded implementations up to negligible failure:
sample ordered independent columns by rejection at each column
with O(n^2) tries (success >=1/2), including conditional completions.
Work first in the ideal law, then charge exhaustion, including
in the reductions. Use a fixed common dummy for the pre-fallback
comparison on any failed attempt to compile. Replace one answer at
a time, then charge both endpoint probabilities of exhaustion or
compilation failure for using the actual padded spelling instead.
There are only poly(N) switches, all at enlarged polynomial size.
Repeat the argument across any polynomial number of fresh calls.

**Remaining obligation.** Produce answers with the score and
comparison of Section 1 on every short source, or replace this
route. The trivial uncompressed parity table uses 2^(k-r) bits,
larger than L by 2^(2r). Evaluating a parity directly from the
short spelling does not justify comparison of its printed program.
The simplification is a single random question distribution and
one weak bit, not a proof of the required algorithm.
