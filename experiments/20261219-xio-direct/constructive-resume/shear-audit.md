# Q184: transfer audit and a direct difference compiler

Role 2 on 146675c with direct drafts.
[Q184](../uniform-shear.md), [Q135](../flat-vote.md),
[Q134](../component-probes.md), [Q130](../formula-products.md),
[Q96](../hidden-edges.md), [contract](../plan.md).
**No blocking issue in the transfer. Unconditional table-only
algorithms below; utility established on specified classes,
not every promised input.** See also [a weak three-view
algorithm](shear-cubes.md).

Use Q184 notation throughout: fixed rational 0<beta<=1/64,
r=floor(beta n), J=2^r, k=floor(n/2)-2r, d=floor(r/4096),
rho=2^-d, L=2^(k-3r), H=2^(2r). Positive distinct-wire NCT,
unordered controls, rightmost acts first, N=2^n, all claims
eventual. The target remains B for each fixed polynomial
original source bound, bounded poly(N) generation, exact same
permutation on all tapes on n wires, eventual common length
2^floor((1-beta/1024)n), whole-output comparison with both
spellings including unequal lengths, uniform over nonuniform
poly(N) tests and poly(N) fresh calls with negligible-in-N gap.
No new premise, no comparison from merely having a short word.

## 1. Audit

1. Dimensions. In (184.2) the live dimensions sum to n-c;
   k-r and n-k-c are positive eventually in both cases.
   For fixed j all n-c live bits enter distinct coordinates
   before A, with a fixed translation of i. Thus the injection
   version of Q134 Section 1 applies with c>=3 pinned wires
   even for the idle bits of the one-bit variant. It costs
   (|R|+1)2^O(sqrt(n) log(n+2)), including the polynomial
   source bound and affine changes in the subexponential term.
   A flip is 2^(c-1) transpositions, so pairing them uses
   2^(c-1) triples. Conditional on the bit of R, all the
   triples for that flip use the **same pinned argument**,
   and each completed probe restores the entire context.
   Other shifts cannot change that argument. Total log length
   is <=r+c+O(log n)+o(n)<2r. Thus the printed U really is
   an involution shear on every input, including a zero
   shift, not just on a clean-tau subspace. This application
   needs only the earlier probe lemma, not any comparison
   of its spelling.

2. A formula of size <=L-a-1 in total needs at most a-1
   extra XORs and one NOT for (184.3). Substitute constants
   at all fixed inputs, simplifying negative literals too.
   For one bit, after cancelling t the signed correlation
   averaged over specializations is the full signed
   correlation for that formula. Apply the absolute value
   inequality **for each response**, including blank, before
   averaging. For a=2d put Q=2^a, A0 the expected exact
   agreement counting blanks as zero, and m0 the nonblank
   probability. The resulting signed expectation is
   (Q A0-m0)/(Q-1) >= (Q A0-1)/(Q-1) >= 2 rho.
   Thus the omission of the zero character does not cost
   the desired gain. The identity requires b independent of
   the entire response; it does not hold for a parity fed
   specially to the formula finder.

3. For each fixed i,v, the linear part of F consists of the
   first k columns of the uniform affine bijection A and
   the translation is its value at (0,i,v,0). Hence the
   conditional sampling of the remaining n-k columns is
   uniform basis completion, followed by the uniquely forced
   translation. Every nonzero b has the same number
   2^((a-1)J) of mask preimages of M; omit a participating
   coordinate and fill it in last. Thus in the inverse
   experiment b,i,v,tau have their original independent
   distribution before the extension. The conditional law
   of U, formula coins and specialization is correct even
   though U depends on the masks. In particular b is not
   assumed independent of U *given* the Q135 question.
   What is used is the joint law after integrating that
   question. A shift i suppressed in the argument of R
   would invalidate this verification.

4. For fixed common extension choices equivalent original
   inputs give equivalent U. They can differ literally in
   size and gates. A test at this step can be supplied the
   original words, the question and all extension choices
   as advice of poly(N) size and perform every specialization.
   This uses the uniform comparison of the formula lists
   on equivalent inputs, not merely agreement of their
   scores or comparison averaged over some unrelated pair
   of spellings. A table-only algorithm in the following
   sections is identical at this step. Taking a bounded
   n^2-attempt cap per binary rejection (success >=1/2)
   costs negligible probability even across polynomially
   many choices. The slack 2 rho to rho suffices.

5. With Q135 Sections 2-6 as the previous transfer, the
   specialized formula is already a legal response even
   when other inputs vary: its only live arguments are u.
   Its length is not multiplied by the number of characters.
   In particular the Q130 exponent 1+beta/4 adds at most
   r/4+O(1) to the log price, and 402d<=402r/4096 in
   the vote bound. Including the true references once per
   slice, the two log savings before overrides in the
   scalar-label bound are at least r-402d-o(n) and
   7r/4-402d-o(n), respectively. Both exceed r/2
   eventually. The coset shift, sibling mask resimulation
   and all trial checks still use a Q135 response at each
   prescribed position, so its call hybrids apply verbatim.
   Reversal and a possible three-CNOT output swap are within
   the query source allowance. Keep its verification,
   failure fallback, two- and five-letter padding and finite
   conventions including the n=1 length parity exception.
   This audit checks the interface to the earlier deterministic
   compilation results, not a new verification of all of Q32.

## 2. Fit directions, not a decomposition

Here is a table-only algorithm using **no** formula discovery
oracle, even for the subproblems. Let m<=n be the number of
input variables of a vector table F with a output bits, over
the binary vector spaces. Distance is the fraction of inputs
with unequal whole vectors. Take an integer w>=0 and a fixed
integer j>=0. Define a class for the guarantee only:

* At level zero allow the zero table.
* At level i>0 include every table admitting at least
  max(0,m-w) independent directions v such that
  Delta_v F(x)=F(x+v)+F(x) is level i-1. The lower-level
  descriptions and directions may depend on v.

In particular any XOR of j functions of arbitrary linear
observations of rank <=w lies in level j. A direction in the
kernel of the first observation removes that term and changes
every other term into a new function of its own observation.
No need for disjoint variables or known projections. Constant
offsets can be absorbed in the functions. This is a more
flexible condition than discovering a literal list of the
j summands.

**Guarantee.** If the table given is within distance e of
level j, return formulas with total size
poly_j(n) 2^w and vector error at most

    C_j e,      C_0=1,   C_i=2n C_(i-1).                         (1)

The routine is deterministic, bounded poly_j(N), and does
not need to know e. All its formulas have the stated price
also outside the class. Input literal substitutions by
arbitrary affine maps are included in the polynomial factor.

At level zero use zero. At positive level put b=max(0,m-w).
If b=0 just use a lookup. Otherwise for **every** nonzero v
run the lower procedure on the actual difference. Measure
each prediction's actual difference error. Take b independent
directions of smallest possible maximum error by scanning
in nondecreasing order with fixed ties and adding a direction
when independent of the preceding ones. There exist b
independent directions with error <=2 C_(i-1)e: translation
preserves the measure, so each witnessing difference is
within 2e of its lower class. The greedy selection therefore
meets that bound, whether or not its directions were witnesses.

Complete the selected directions to a basis. Write x=(y,z)
in this basis with y of b bits and z of m-b bits. Choose one
fixed b-bit anchor u. Start with the **actual** lookup F(u,z).
Move from u to y one bit at a time in the selected order.
At step l add the chosen prediction for Delta_(v_l) F at

    (y_1,...,y_(l-1), u_l,...,u_b, z)

if y_l differs from u_l. Convert this displayed argument to
the original basis before evaluating the predicted formula.
With exact differences the additions telescope. For a
uniform independent u and x, the displayed argument is
uniform for each step, even though its distribution need
not be uniform once u is fixed. The expected error is
at most b times the maximum difference error by a union
bound. Select the best anchor by evaluating the actual final
scores for all u. There is only **one** anchor lookup, not
one for each selected direction. This proves (1).

A bit of a lookup costs O(2^w) Q130 nodes by a multiplexer
tree. Each step uses its formula once per corresponding
output bit, with XOR and AND overhead. A fixed affine input
substitution costs O(n) per replaced input leaf. Thus even
the tree size, without sharing, satisfies the asserted
bound since b<=n and the recursion depth is fixed. Work
uses at most N recursive candidates per node and polynomial
table scans per candidate and per anchor. The case w=0
uses a single constant anchor record; m=0 uses a lookup.

This differs from Q96 Section 2's slice recursion. There
the price retains most of the domain exponent in the
displayed subroutine. Here the anchor and every lower
lookup use only w bits, independent of the number of
removed directions. The propagation loss in (1) is for
approximate tables; at zero error there is none.

## 3. Application to the actual mask law

Choose w=k-4r and fixed j. For Q184 run Section 2 on
the actual shift vector (use t=0 to form its table before
training). XOR the live bits t back onto the formula
outputs. Total size poly_j(n) 2^w fits L-a-1 eventually
with a full r-bit log slack. At any input within
1/(8 C_j) of level j this gives agreement >=7/8 and in
the one-bit case signed correlation >=3/4. The achieved
score is measurable by the full table. For example, on
probability >=4 rho of such constructed shears in each
required case this suffices for either option eventually.
No success correlation between distinct calls is needed.

An explicit sufficient condition on an original bit f
is distance <=1/(8 C_j J) from the **subspace version**
of level j on n variables defined below.
To see this also for the recursive class, that class is
closed under XORs of translates of **one** member. Use
its same directions at the root and apply the assertion
inductively to the differences. This holds for vectors
of such translation sums with different masks as well:
the same directions work simultaneously. The level is
preserved by invertible affine changes. It is also
preserved, with the same w, by restriction to an affine
injection from m' bits: intersect the span of the
directions with the input subspace **only when all its
directions qualify**. Mere membership of individual basis
directions is not enough for this last step. Accordingly
for this original-bit sufficient condition use the following
strengthened version of the level definition at **each**
node: require a subspace of dimension >=max(0,m-w) all of
whose nonzero directions qualify. The preceding algorithm
and bound hold without this strengthening. For the subspace
version the intersection dimension is at least m'-w, and
the induction on the restricted differences proves the
claim. Sums of j arbitrary rank-w observations still qualify.

Indeed for common A in Q184 write f0 for this approximating
bit and translate it by the J fixed vectors obtained from
the i-columns of A. The simultaneous translation sums of f0
by the masks, restricted to A(u,i,v,0), give the required
level-j vector. Idle coordinates can be appended, since
directions in them have zero difference. On uniform A
and uniform context each of the J arguments of f has a
uniform marginal. A union bound across j-indices in
(184.2) (one per slot, **not** per output bit) bounds
the expected discrepancy of the actual vector by J times
the original error. Thus (1) gives expected vector error
<=1/8, not merely a guarantee after recognizing the good
restrictions. This also covers exact XORs of boundedly
many rank-w observations in arbitrary hidden bases.
To use the full transfer via this condition, require it
for each bit and orientation that Q135 calls.

The auxiliary strengthening is unnecessary for direct
fitting of a given U. And no claimed closure under XOR of
unrelated level-j members is needed. The missing step
is coverage for arbitrary short original sources, or a
different approximation algorithm with that coverage.
The general shear promise gives a short trajectory, not
a bound on the number of cheaply predictable independent
differences of its final shift table.
