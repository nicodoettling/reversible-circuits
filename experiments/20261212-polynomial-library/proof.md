# What a polynomial-size universal library must prove

Date: 2026-12-12. Status: proved partial results; the user's requested
constant-component construction remains **unresolved**. The arguments have
coordinator reconstruction and correlated internal analytic review, not
external certification.

## 1. Exact target and scope correction

Let N=2^n and let S_n be an inverse-closed alphabet of distinct elements of
A_N containing I. Require |S_n|=poly(n), generation of A_N, and poly(n)
NOT/CNOT/ordinary-Toffoli implementations of each gate under a specified
ancilla convention. A gate may touch all wires. The target is uniform on

    Omega_m = { (g_1,...,g_m) in S_n^m : g_1 ... g_m = I }.

Products act rightmost first. Edges replace a nonwrapping contiguous k-slot
block by another k-slot block of the same product, k<=b(n). For m>=2 use
half laziness and otherwise uniform length in 2,...,min(b,m), uniform start,
and uniform conditional replacement; m=0,1 are singleton identity fibers.

The requested conclusion is a bound C independent of n and m on the number
of components, in a stated length regime, with b=O(1) or O(log n).

Earlier counterexamples concern specified alphabets, not every possible
library. Ordinary NCT has frozen families for b<=n-2. The full three-wire
alphabet has many components for each fixed b. The bounded-cardinality
Kassabov obstruction uses both a constant alphabet size and constant b.
None proves impossibility for the newly clarified polynomial-cardinality,
polynomial-implementation class. Conversely, no construction meeting every
requirement was proved in this follow-up.

## 2. Why sparse basis-state permutations require many choices

**Proposition (proved).** If d permutations generate a transitive group on
N points, and each can be written as at most t point transpositions, then

    d t >= N-1.

Choose a transposition decomposition for each generator and form the graph
of all transposition edges appearing. The generated group preserves every
connected component of this graph. Transitivity forces the graph to be
connected, requiring at least N-1 distinct edges, while there are at most
d t edges counting repetitions. This proves the claim.

Consequences:

- A transposition-only generating set for S_N needs at least N-1 choices.
  A spanning tree attains this bound. The complete alphabet has binom(N,2)
  choices; both counts are exponential in n.
- The previously connected alphabet B_N=T_N T_N has t<=2. Any subset that
  still generates A_N needs at least ceil((N-1)/2) nonidentity choices.
  Thus selecting a polynomial-size subset of these sparse gates cannot
  solve the user's cardinality requirement.
- More generally, if each generator moves at most s basis states, it has
  transposition length at most s-1, so d(s-1)>=N-1. With d=poly(n), some
  generators must move exponentially many basis states. This does not
  force exponential circuit size: one ordinary Toffoli already moves N/4
  states for n>=3.

Alphabet cardinality is different from label size. One transposition is
specified by two n-bit strings; no full list need be stored. Nevertheless
the user's explicit cardinality constraint rules out these alphabets.

## 3. Necessary short-relation condition, with a witness-length bound

For a finite inverse-closed alphabet S containing I and b>=2, define

    H_b = < x_g, g in S | x_I=1, x_u=x_v for every |u|=|v|<=b
                                      with eval_G(u)=eval_G(v) >.

Evaluation gives a surjection H_b -> G. Write K for its kernel. Every
heat-bath edge preserves evaluation in H_b, so every identity word has an
invariant label in K. The inverse relations x_g x_(g^-1)=x_I^2 ensure that
all labels have representatives using actual positive alphabet symbols.

**Proposition (proved).** If the Cayley diameter of (G,S) is D, then

    #components(Omega_m) >= min(|K|, floor(m/(2D+1))+1).

Proof. Choose a representative c_g of length at most D for each g in G,
with c_I empty. The Schreier elements

    z_(g,a) = x_(c_g) x_a x_(c_(ga))^(-1)

generate K, lie over identity in G, and have positive-word representatives
of length at most 2D+1. Generation follows by telescoping the representatives
along the successive prefixes of any identity word. Include inverse
Schreier elements, which have the same length bound. In a group with more
than r elements, the radius-r ball in a connected Cayley graph contains at
least r+1 elements: if its size stops increasing before covering the group,
it would already be closed under all generators, a contradiction. Thus
there are at least min(|K|,r+1) labels represented in at most r(2D+1) slots.
Pad with I to length m and take r=floor(m/(2D+1)). Distinct labels force
distinct components. QED.

Therefore a uniform component bound C over sufficiently long polynomial-N
lengths, when D=poly(N), requires |K|<=C. This is a necessary condition,
not a sufficient one. It bounds component count, not component masses.
No polynomial diameter is inferred merely from efficient evaluation of
the generators; efficient simulation of a known polynomial-diameter
universal library would suffice.

## 4. Polynomially many symbols can eliminate this algebraic obstruction

**Lemma (proved).** Suppose G has a presentation with generators X and
total literal presentation length L. There is a symmetric alphabet S of
O(L) distinct elements of G, including I, whose complete equal-product
pair relations present exactly G. Thus H_2=G for that alphabet.

For each defining relator a_1...a_l=I, add the evaluated prefixes
p_j=a_1...a_j, their inverses, and I. Here p_0=p_l=I. Add original
generator images and inverses as well, and identify symbols having the
same permutation value. The number of elements is O(L). Correct pair
equalities include

    (p_(j-1), a_j) <-> (p_j, I).

These equations define all prefix symbols and recover the original
relators. Let Q be the group on the enlarged symbols, with all correct
pair equations and I=1. The original presentation maps onto Q, because
the old generators generate every new prefix and satisfy every old
relation. Evaluation maps Q onto G. Their composition G->Q->G is identity
on the original generators. Both maps are therefore isomorphisms.
Identifying duplicate actual elements adds only relations already true
in G, so does not invalidate this argument. QED.

Any group-valued label of circuit words, multiplicative in gate symbols
and respecting the pair moves, consequently gives every identity word
the same value. If the assigned image z of I is not initially identity,
pair equations gI=Ig make z central. Divide every gate image by z; the
normalized assignment factors through G, so the original label on every
length-m identity word is z^m. This observation concerns only labels of
this multiplicative form, not arbitrary graph component invariants.

**Checked literature input.** Guralnick, Kantor, Kassabov and Lubotzky,
*Presentations of finite simple groups: a quantitative approach*,
arXiv:math/0602508v2, Theorem A and Corollary 3.23, give presentations of
A_N of total literal length O(log N). Applying the lemma gives O(n)
actual gate choices for N=2^n with H_2=A_N.
Source: https://arxiv.org/html/math/0602508v2 . The paper's length definition
counts letters and inverse letters, not only binary encodings of exponents.

This provides an algebraic candidate, not the desired connected graph.

## 5. The two missing obligations

**Fixed-slot rewriting, unresolved.** A group presentation can prove a
null word equal to I by expanding intermediate words. The pair expansion

    (p_j,I) -> (p_(j-1),a_j)

needs an existing idle slot. The original circuit may have no such slot.
The presentation theorem gives no guarantee that a derivation can stay
within the original m positions. Removing all extra group-valued labels
therefore does not prove a component bound.

A sufficient standalone condition would be a system of true local
relations with sides of length at most b such that every null word admits
a non-increasing-length derivation to the empty word. Replace deletions
by idle padding and commute idles to the end using two-slot moves. This
would give full fixed-m connectivity. A constant-component version must
provide a bounded list of representatives and paths staying within m.
Neither condition was proved for the prefix alphabet.

**Practical implementation, unresolved.** If the original presentation
generators have cost C(n), their prefixes have cost O(n C(n)), so a
polynomial bound would be preserved. But such an implementation for the
cited presentation's base generators has not been verified. In particular,
Remark 3.14 and Theorem 3.15 use an orbit-coordinate conjugation between
two copies of PSL(2,p). The existence of that permutation, or short
abstract relations, does not certify its polynomial-size reversible
implementation. No computational hardness claim is inferred from this
gap. We primarily use A_N to avoid the separate odd-permutation barrier
for ancilla-free elementary NCT on n>=4 wires.

## 6. Audit and boundary cases

- m=0 is the empty singleton; m=1 contains I alone. At m=2 the entire
  identity fiber is refreshed by one pair update, so it is connected.
- Odd m is permitted because I is present. No transposition-parity rule is
  transferred to a different alphabet.
- N=2 and the small nonsimple alternating groups are outside the asymptotic
  short-presentation application and can be handled directly.
- The kernel lower bound is only one at the smallest lengths, consistently
  with these boundary cases. If G is trivial then D=0 and K is trivial.
- If |S| or b grows with n, the earlier finite-table pigeonhole proof has
  n-dependent constants. It cannot be reused as a polynomial-N obstruction
  without new bounds.
- Compressed adjacent-transposition attempts encountered an absent
  conjugate-swap generator and temporary word growth. This is an unclosed
  proof route, not a counterexample to every compact library.
- No numerical experiment was performed. The source statements and
  definitions were checked; the group arguments were reconstructed by the
  coordinator after the three role reports. No broad literature novelty
  or global impossibility claim is made.
