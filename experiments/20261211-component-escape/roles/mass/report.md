# Almost-all mass and a connected alternate alphabet

Date: 2026-12-11. Role: mass. Status: analytic proof report for coordinator
audit; no numerical experiment or external certification is claimed.

## 1. Scope and verdict

Target distributions are uniform on literal, ordered, fixed-length
identity words over a specified alphabet of distinct permutations. Products
act rightmost first. The original alphabet is A_3(n), all permutations
supported on at most three wires, including one identity I. The original
kernel is the half-lazy exact contiguous-window heat bath of the preceding
experiment, with every same-product replacement of length at most b
available. Its precise positive window probabilities do not affect the
component conclusions below.

Three proved results are useful here:

1. The previously exhibited rigid families have exponentially small total
   stationary mass, even within positive Spin. They do not by themselves
   refute a giant component within a Spin sector.
2. Any uniformly bounded-size generator alphabet, including a bounded-size
   Kassabov-style alphabet, has an abstract obstruction to fixed-size
   windows covering almost all bridges at every sufficiently large length.
   This statement has no uniform polynomial-in-N onset without an extra
   quantitative hypothesis.
3. There is a concrete universal alphabet with a connected pair-heat-bath
   graph at every fixed length: all products of two arbitrary point
   transpositions. These are succinct, global gates, not gates on a bounded
   number of wires. Connectivity transfers, but uniform mixing estimates
   do not transfer automatically.

Verdict: **keep** the mass distinction and **promote for coordinator
audit** the elementary connected-alphabet proof. Giant-component or
polynomial-mixing claims for the original A_3(n) chain remain unresolved.

## 2. The known rigid components are rare

The number of distinct A_3(n) gates is

    d(n) = 1+n+21 binom(n,2)+40253 binom(n,3).

Indeed the counts of permutations having exact minimal support sizes
0,1,2,3 are respectively 1,1,21,40253: inclusion-exclusion gives
24-1-2=21 and 40320-1-3-3*21=40253. A gate has a unique minimal wire
support, so the binomial factors do not double count.

For m=2q, every arbitrary q-letter word w gives the distinct identity word
w w^(-1), where inverse reverses the order of the letters. Hence

    |Omega_m| >= d^q.

With the previously established canonical Spin lifts, inverses lift to
inverses. Therefore all these inverse palindromes are positive and in fact

    |Omega_m^+| >= d^q.

The preceding experiment constructs, for fixed b and the appropriate
even lengths m, exactly one selected rigid component on each chosen
(2b+2)-wire subset. These components are disjoint, each has 2^(m-1)
states, and each is positive. Let R be their union. Both globally and
conditionally on the positive sector,

    Pr(R) <= (1/2) binom(n,2b+2) (4/d(n))^(m/2).

For fixed b, the prefactor is polynomial in n, while the remaining factor
decays exponentially in m log n. In particular it vanishes rapidly at
m=Theta(2^n). This counts the specified family only; no upper bound for
the union of all nongiant components follows.

The same lower bound d^floor(m/2) works for odd m after putting one I
between w and its inverse. The previous rigid constructions use even m,
so no odd-length extension of those constructions is asserted.

## 3. Bounded alphabets and the short-relation cover

Let G be a finite group and S=(s_1,...,s_d) an inverse-closed alphabet
including I, with a fixed marking of inverses. Fix b>=2. Define H_b by
abstract generator symbols for S, setting the identity symbol to 1 and
imposing every relation

    u=v

between words of the same length at most b that evaluate equally in G.
The length-two relations ensure that the marked inverse symbols are
actual inverses. There is a surjection H_b -> G.

Every b-window heat-bath move preserves the value of the full word in H_b.
Thus a communicating component in the G-identity fiber is contained in
one H_b-value fiber, whose value lies in the kernel of H_b -> G.

**Finiteness obstruction.** For fixed d and b there are only finitely many
possible sets of these short marked relations. Consequently there are
only finitely many possible finite H_b groups. Let C(d,b) be the largest
order among the finite ones, or 1 if none exists. Whenever |G|>C(d,b),
H_b must be infinite, since a finite H_b surjecting to G would have order
at least |G|.

For any such fixed G, the number of communicating components is unbounded
as m grows. The kernel of the infinite-to-finite quotient is infinite.
Choose arbitrarily many distinct kernel elements and positive words in
the inverse-closed alphabet representing them. Pad the words with I to
one common length m. They are G-identity words with distinct invariant
H_b values. Further identity padding retains the conclusion at all larger
lengths.

**Almost-all strengthening.** Let p_H^m(h) denote the endpoint law of m
independent uniform alphabet letters in H_b, and p_G^m(g) its quotient
law. For every component C of the length-m G-identity bridge,

    pi_m(C) <= sup_h p_H^m(h) / p_G^m(1).

When H_b is infinite, the numerator tends to zero; the denominator tends
to 1/|G| because the finite quotient walk is irreducible and has an idle
letter. Therefore

    max_C pi_m(C) -> 0                  (m -> infinity, G fixed).

For completeness, the infinite-group decay uses only the symmetric
random-walk operator P on l^2(H_b). It is self-adjoint. An eigenfunction
with eigenvalue 1 must be constant by its Dirichlet form, hence zero in
l^2 of an infinite group. The idle probability excludes eigenvalue -1.
The spectral theorem then gives ||P^m delta_1||_2 -> 0, and the maximum
point mass is at most that norm.

This applies to any family of finite groups with unbounded orders and a
bounded alphabet size, whatever its ordinary Cayley expansion. It shows
that fixed-size window connectivity for all lengths cannot follow merely
from choosing a bounded-size expander generating set.

**Quantitative limitation.** C(d,b) and the decay rate above need not have
an effective useful bound. In particular this argument alone does not
rule out a giant component at m=poly(N) along a family G=A_N.
If, additionally, the operator norm of the walk on H_b is bounded by a
uniform rho<1 and the quotient return probability is at least 1/(2|G|),
then the displayed ratio is at most 2|G| rho^m. This would rule out a giant
component by lengths O(log|G|)=O(N log N). Establishing this extra
hypothesis for a particular Kassabov library is a separate obligation.

No assertion about the actual short-relation presentation or spectral
radius of a specific Kassabov construction is made in this report.

## 4. A connected alternate alphabet

Let T_N be all point transpositions of {1,...,N}. For N>=2 define

    B_N = {ab : a,b in T_N},

where distinct permutations, not their descriptions, are the alphabet.
It consists exactly of I, all 3-cycles, and all double transpositions.
Thus

    |B_N| = 1+2 binom(N,3)+3 binom(N,4),

and it generates A_N. For N=2 it is just {I}.

The target is uniform on length-m B_N identity words. The new kernel is
half-lazy; otherwise it selects one of the m-1 adjacent pairs uniformly
and replaces it uniformly among all B_N pairs having its current product.
For m=0,1 the identity fiber is a singleton. This exact bath is reversible
for the declared uniform law.

**Theorem.** For every N>=2 and every m>=0, this pair-heat-bath graph is
connected. No extra circuit positions are used.

First establish a transposition lemma independently of literature:

**Transposition lemma.** Every identity word of even length ell in T_N
connects to (12)^ell by adjacent same-product two-transposition rewrites.

For N>=3, call a transposition incident when it moves N. Bubble incident
factors to the right using

    (t,s) -> (s,sts)

when t is incident and s fixes N. The conjugate sts is still incident,
so the number of incident factors is unchanged, and ordinary inversion
count decreases until a right incident suffix is obtained.

If the suffix contains adjacent distinct (aN),(bN), use

    (aN)(bN) = (ab)(aN),

then rebubble. The incident count decreases by one. If an adjacent pair
is equal, replace (aN),(aN) by (12),(12), decreasing the incident count by
two; here 1,2 are different from N. If only one incident factor remained,
the word could not evaluate to identity: a product fixing N followed by
(aN) moves N. Hence the process removes every occurrence of N. Recurse
on N-1. At N=2 every factor is (12), and the even identity length gives
the asserted canonical word. All rewrites use two adjacent factors.

To prove the B_N theorem, choose any two-transposition factorization of
each B_N letter. A length-m B_N identity word lifts to a length-2m
transposition identity word. Connect any two such lifts by the lemma.
Regroup the current transposition word into its fixed adjacent blocks of
two. A transposition rewrite within one block leaves the corresponding
B_N word unchanged. A rewrite across a block boundary changes exactly two
adjacent B_N letters, preserves their product, and keeps both letters in
B_N by definition. Thus its projection is an allowed B_N pair move.
The projected path connects the two original length-m words.

This proof supplies connectivity only. Routing all paths through one
canonical word gives no polynomial congestion bound.

## 5. What the alternate gates cost

When N=2^n, a B_N gate is specified by at most four n-bit basis strings and
a constant-size permutation on those points. Its description has O(n)
bits, and applying it to an n-bit input takes O(n) elementary bit work.
Its support has at most four **basis states**. It can act on all n wires;
this is not bounded wire locality or constant Toffoli cost.

A polynomial-size NCT implementation follows from the earlier borrowed-
wire controlled-NOT construction. The following explicit reduction
isolates what is needed. A gate flipping one target conditional on the
other n-2 controlled bits, with one unrestricted borrowed bit, is a double
transposition on an affine two-dimensional plane. The prior construction
implements it with O(n^2) NCT gates, with no initialized ancillary wire.
Choose two such affine planes intersecting at one point. If their
double transpositions are

    A=(a b)(c d),        B=(a e)(f g),

with no shared support outside a, their commutator ABA^(-1)B^(-1) is a
3-cycle on {a,b,e}. Four linearly independent directions provide these
planes for n>=4. Every ordered triple of distinct binary strings is an
affine image of this triple: over F_2, two distinct nonzero difference
vectors are linearly independent. Such an affine change of coordinates
uses O(n^2) CNOT/NOT gates by binary Gaussian elimination. Hence every
point 3-cycle has an O(n^2) NCT implementation. A double transposition is
a product of two 3-cycles, so it has the same asymptotic implementation
cost. The n<=3 cases are fixed finite exceptions.

This cost statement depends on the earlier borrowed-wire construction
in ../20261211-a3-connectivity/proof.md; it does not assert constant cost.
Replacing a B_N gate by its NCT implementation changes the counted
elementary circuit length and changes the uniform word law.

Finally, there is a separate measure issue even before compilation.
The numbers of ordered two-transposition lifts of B_N letters are

    c(I)=binom(N,2),   c(3-cycle)=3,   c(double transposition)=2.

Consequently the projection of a uniform length-2m transposition bridge
weights a B_N word by product_i c(g_i). It is generally not the uniform
B_N bridge. The support-graph connectivity transfer is valid, but neither
uniformity nor quantitative mixing transfers without further work.

## 6. Boundary and dependency audit

- The A_3 rarity estimate concerns even lengths supplied by the prior
  construction and gives no existence claim at other lengths.
- The short-relation obstruction requires an inverse-closed bounded
  alphabet with I and b>=2; without I, common-length padding and the
  aperiodicity argument require adjustment.
- The bounded-alphabet asymptotic holds for fixed finite G as m grows,
  then for sufficiently large G in the family. It must not be silently
  interchanged with the regime m=poly(N).
- B_N works at odd m because I belongs to the alphabet; m=0,1 are
  singleton identity fibers, and N=2 is singleton at every m.
- The transposition proof uses N>=3 for eliminating the last label;
  N=2 is the explicit base case. The attempted singleton incident suffix
  is impossible because the endpoint is identity.
- No spectral-gap, mixing-time, or efficient conditional sampler theorem
  is derived here. Exhaustive enumeration of the B_N pair fiber is
  polynomial in N (at most O(N^8) candidates), not polynomial in n.

Evidence dependencies: the exact old component size and positive Spin
convention use experiments/20261211-a3-two-components/proof.md and its
preceding Spin proof. Everything in the short-relation obstruction and
the B_N connectivity argument is proved above. No substantive numerical
claim was made, and no numerical script was run.
