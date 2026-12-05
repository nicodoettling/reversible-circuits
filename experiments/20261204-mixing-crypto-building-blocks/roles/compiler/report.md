# Local mixing as an equivalent-circuit compiler

Verdict: **keep**, conditional research target. The two elementary implications
below are **proved**. Compact-NCT mixing and computational hiding are
**conjectured/unvalidated**. This report does not transfer a transposition
mixing result to NCT gates. No experiment was run.

## 1. Precise useful-range assumption

Let S_n be the distinct positive-control NOT/CNOT/Toffoli alphabet, with
rightmost-first products. Let K_{n,m} be half-lazy; otherwise choose uniformly
a feasible r in {2,3,4,5}, a uniform nonwrapping window, and a uniform
length-r same-product replacement. The output is the complete gate word.
Exact fiber enumeration is polynomial in n for fixed r, though with large
constants. A strict-PPT implementation truncates rejection sampling as in
`experiments/20261204-rewrite-history-attack/formalization.md`, with negligible error.

Fix a polynomial-time padding map Pad, a supported circuit class C, a useful
range R of (n,s,m), and an explicit polynomial update schedule T(n,m,lambda).
Here n,m,s are polynomial in security parameter lambda. Define

    Scramble(C) = K_{n,m}^{T}(Pad(C)).

**Equivalent-description hiding assumption (strong version).** For every
polynomial-size classical nonuniform distinguisher family D, every sequence
of equal-size/commonly padded C_0,C_1 in C computing exactly the same
permutation on ALL n-wire states, and polynomial-length auxiliary information
z chosen independently of the fresh scrambling coins,

 |Pr[D(1^lambda,C_0,C_1,z,Scramble(C_0))=1]
  -Pr[D(1^lambda,C_0,C_1,z,Scramble(C_1))=1]| = negl(lambda).

The quantifiers cover adversarially chosen equivalent implementations, not
only typical random pairs. An equivalent chosen-pair experiment lets a
nonuniform first-stage adversary output C_0,C_1,z under an equivalence promise.
A version restricted to uniform PPT generators/distinguishers is weaker;
state that restriction explicitly if selected. This is a new assumption,
not a consequence of bounded-history inversion hardness.

This is scoped indistinguishability obfuscation for the actual permutation
class, because evaluation is public, function preservation is exact, and
circuit size/runtime grow polynomially. Merely choosing the name
"scrambling" does not weaken the requirement. If C contains only identity
circuits, the property has no general-program implication.

## 2. Statistical sufficient condition

**Proved.** Suppose for each endpoint permutation pi and each supported
(n,m), there is one probability law nu_{pi,n,m} such that every allowed
padded implementation W of pi satisfies

    TV(K^T(W,.), nu_{pi,n,m}) <= epsilon(lambda).

Then equivalent-description distinguishing advantage is at most 2 epsilon,
even for an unbounded distinguisher with arbitrary fixed auxiliary data.
Proof: condition on the chosen pair and auxiliary data; triangle inequality
bounds the two challenge laws by 2 epsilon. Average over those data.

One sufficient choice is the uniform law of a common connected component
Gamma_{pi,n,m}. Every allowed Pad(C) for endpoint pi must lie in that same
component. Mixing separately in unknown/different components is insufficient.
Full-fiber connectivity is stronger than needed; a common component covering
the entire supported input class suffices. Bounds only for identity endpoints,
average starting circuits, or a typical seed do not establish this assumption.

A usable rate must be polynomial in wire count and output size, and must
permit negligible error, e.g. T=poly(n,m,log(1/epsilon)) with epsilon=2^-lambda.
The existing transposition threshold polynomial in N=2^n is exponential in n.
No bound there establishes this compact useful range.

## 3. Canonical all-workspace lift of a Boolean circuit

**Proved elementary construction.** The clean-workspace equivalence gap can
be closed with polynomial overhead. Let C be a Boolean circuit f:{0,1}^k ->
{0,1}^ell, of size at most s. Allocate a common s'=O(s+ell) work register z,
output register y, a dirty flag b, and one dirty borrowed bit a. Unused z
positions are included so equivalent circuits use exactly the same registers.
Build a reversible NCT evaluator A_C on (x,z): each Boolean gate XORs its
value into a fresh z slot. AND uses Toffoli, NOT uses NOT+CNOT, and OR uses
XOR plus AND. It need not evaluate f correctly on dirty workspace.

Let Copy XOR the designated output z slots into y, and set

    U_C = A_C^{-1} Copy A_C.

For every input, including arbitrary dirty workspace,

    U_C(x,y,z)=(x, y xor F_C(x,z), z),
    F_C(x,0)=f(x), and U_C^2=id.

Let Q flip b iff z=0, preserving x,y,z,a. Let V apply U_C controlled by b.
The all-state circuit

    L_C = Q V Q V

satisfies

    L_C(x,y,z,b,a)
       = (x, y xor ( [z=0] f(x) ), z,b,a).

Proof: with initial flag b, the two controlled U_C applications have
exponents b and b xor [z=0]. The intervening U_C preserves z, so the
predicate stays fixed. Their net exponent is [z=0]. Both flag flips cancel.
The permutation therefore depends only on f and the common register sizes,
not on C's implementation. Equivalent Boolean circuits have exactly equal
lifted permutations on ALL wire states. On initialized z=0 it evaluates f.

### NCT compilation with dirty borrowed workspace

A k-controlled NOT can be compiled with one borrowed arbitrary bit using
O(k^2) NCT gates, restoring the borrowed bit for all initial values. For
k>=3, partition controls into A,B and let d be the borrowed bit. Set U to
flip d controlled by A, and V to flip the target controlled by B and d.
The four-call word UVUV flips the target iff every original control is 1;
d's initial value cancels and d is restored. Recursively implement U using
the target as its borrowed bit, and V using any wire of A as its borrowed
bit. Each is exact on every state, so these internal borrowed uses compose.
Choose |A|-1 and |B| as balanced halves of k-1. Writing S(k-1) for the
cost gives S(r)<=2 S(floor(r/2))+2 S(ceil(r/2)), with constant base cases,
and hence O(k^2). Negative controls are surrounded by NOT gates.

Thus Q costs O((s')^2). Controlled NCT gates in V have at most three
controls and constant-cost synthesis using a; V costs O(s'). All use of a
is restored. L_C has O(s^2) gates and O(s+k+ell) wires. This proof includes
the parity resolution supplied by the extra dirty registers, rather than
silently synthesizing an odd permutation in the large-register NCT group.

**Conditional consequence.** If the useful-range scrambling assumption
covers these L_C lifts for every polynomial-size Boolean circuit, after
common padding, composing L_C with Scramble and an evaluator hardcoding
z=0 gives ordinary Boolean indistinguishability obfuscation at the same
adversarial quantifier strength. This is therefore a strong proposed
assumption. If the range only covers a restricted subclass, the implication
is only iO for that subclass. The construction alone says nothing about
whether the NCT walk mixes on these unusually structured fibers.

## 4. Padding and boundary checks

NCT has an odd identity relator: take a=NOT_x, b=NOT_y and c=CNOT_{x->y}.
Then c a c a=b and c a c a b=id. Together with any length-two gg identity,
this pads by every deficit >=4 (an even number of 2s, or 5 plus 2s).
Choose a common target m at least the maximum implementation length plus 4.
This avoids mistakenly importing transposition length-parity restrictions.
For transposition-only words, odd identity padding really is impossible.
At least two wires are needed for the displayed relator; the proposed
compiler uses many more. Padding does not prove common-component membership.

At m=0 or 2 the identity family is trivial; at bounded m or bounded T the
finite description family/route candidates can be exhaustively enumerated
in polynomial time. No useful cryptographic claim comes from those cases.
An assumption covering only seed palindromes need not cover canonical lifts.
Approximate functional agreement does not meet the exact-endpoint promise.

## 5. Relation to the existing OWF assumption

The frozen bounded-history assumption is explicitly only against uniform
classical PPT adversaries. Its sampler-map equivalence yields an OWF at
that strength. Generic constructions requiring nonuniform or quantum
security need the corresponding upgraded assumption; these upgrades have
not been proved. A strong nonuniform scrambling assumption does not upgrade
the existing history assumption automatically.

Forward mixing and bounded-history inversion concern different tasks:
forgetting which equivalent implementation was used versus reconstructing
any allowed local explanation. No reduction between them is established.
Combining them as two separately named ingredients is honest; calling the
second one a consequence of the first is not.

## Dependency and action ledger

- **proved:** same common-law mixing implies 2-epsilon equivalent-description
  hiding; evidence is the triangle-inequality proof above.
- **proved:** canonical all-workspace lift and polynomial NCT synthesis;
  evidence is the dirty-flag and borrowed-bit algebra above.
- **proved:** length-two/five padding removes NCT length-parity trouble.
- **conditional:** broad supported-range compiler gives Boolean iO through
  the explicit lift. No general-iO conclusion for an identity-only range.
- **conjectured:** any useful growing-parameter NCT schedule satisfies the
  stated computational hiding assumption. First unproved step: show or
  assume indistinguishability for the canonical lifts within one common
  accessible fiber component at polynomial length and time.
- **unresolved:** security of the frozen history OWF, and nonuniform/quantum
  upgrades. Successful finite attacks remain relevant negative evidence.

No shared files were changed. Changed role files: checkpoint.md, report.md.
