# Q67. One output bit on a rare random affine slice

20 December 2026. **Author proof of a direct reduction.** This is a
different route to all of [December B](plan.md), N=2^n, rightmost acts
first. No use of the array, LWE, group grid, local generator, or the
earlier excluded assumption. The input algorithm below is a target
to construct and prove, **not an assumption**. It need not succeed on
a specified restriction or give any promises on its rejected outputs.
Unlike [Q32](fixed-subcubes.md) we do not need working scalar programs
on every coset of even a single subspace. Comparison is averaged over
one ordinary random challenge, not over compiler-chosen good slices.

## 1. Sufficient task

Take z=floor(n/8), l=floor(3n/8), a fixed rational 0<gamma<1
and a fixed rational

    0 < kappa < min(gamma/16, 1/96),       p=2^(-ceil(kappa n)).

Fix any polynomial bound on n-wire positive NOT/CNOT/Toffoli words.
A public input to the subroutine is a uniform affine **injection**
F from z bits to n bits (uniform offset and uniform ordered independent
columns over F2). Its private input is a single word R with permutation
P. The one-bit table is

    u(x) = first bit of P(F(x)),    x in {0,1}^z.

The compiler can and does compute this whole table. Take the inner code
alone of [Q65 Sections 3-5](packet-code.md), with D=2^z, no packet
grouping. Let

    rho=2^(-ceil(n^(1/4))),           r=ceil(n^(1/3)),

replacing the r and rho in those sections, retaining the other
formulas. Call the resulting binary encoding E(u). Its length is
2^(z+o(n)). The task is to generate a short five-state program W on
the encoded address bits, with even letters as in Q29. Its whole
product may be read by a fixed
Boolean test of the permutation. Normalize to the standard bit
convention at constant factor. Require bounded poly(N) generation,
at most 2^((1-gamma)z+o(n)) physical one-bit letters, and:

* On at least p of draws of the injection **and** fresh coins,
  the mean sign of agreement with E(u) at a uniform encoded
  address is at least rho. This is a probability of success
  as small as an inverse power of N. On success a single
  reading can be only 1/2+rho/2 accurate. Negative correlation
  of that magnitude also works by canonical sign reversal.
* On every equivalent pair R,R', compare just
  (F, W if successful else a fixed blank), including both sources,
  with negligible gap in N against nonuniform poly(N)-size tests.
  Include in W everything needed to run it. Do not retain logs,
  rejected programs or any additional private state. Success
  is determined publicly from P,F,W by exhaustive evaluation,
  without consulting how W was obtained. No conditional comparison
  on success or at a fixed F is required.

One can instead deliver a short exact program directly for u with
the same p and marginal comparison; omit Section 2 then. A procedure
using only P and F gives exact comparison in either version.
A source-dependent procedure needs its own admissible proof.
Neither version is constructed here for all polynomial sources.

The choice of output bit is not a restriction: use an output-wire
swap (three CNOTs) to test each requested bit and reverse the
self-inverse gates for the other orientation. Enlarge the fixed
polynomial input bound accordingly. Both transformations preserve
equivalence, even with originally unequal lengths.

## 2. Turning a retained predictor into an exact slice

With the changed parameters, log2 q = r+O(n^(1/4)+log n), t=O(n/r).
Consequently log2(q^(t+1))=z+o(n). All dimensions used in
the Q65 decoder are polynomial in q,n. Here we explicitly need
depth o(n), not just an unspecified polylog in q. Binary rank
uses O(log^2(q n)); field operations and powers of single elements
are tables at depth O(log q) by disjoint equality tests. Products
of polynomially many in q,n terms use a balanced tree of these
operations. Polynomial expansions and equality to a fixed field
value can be calculated in parallel, summing coefficients by
balanced XOR. Integer correlations and threshold counts use
carry-save summation and parallel comparison. There are a fixed
number of consecutive rank stages for linear equation solutions
and the two polynomials. Thus depth O(log^2(q n))=o(n) suffices.
All the voting probability estimates of Q65 still hold; their
only numerical requirements are the displayed inequalities for
q,B,H,rho, not inverse-polynomial-in-n rho.

For one retained W draw ceil(128 n^2/rho) independent anchor
locations. The exact field values are computed from u. On every
fixed requested x, Q65 gives p_plus>=rho/8, p_minus<=rho/32
per draw. Thus E 2^(-vote)<=1-rho/32, where the vote is
+1 for correct, -1 for wrong, 0 for abstention. Nonpositive
sum has probability <=exp(-4n^2). These votes are independent
conditional on the fixed W even if its errors agree on many
addresses. Tally nonabstaining responses by a shallow counting
circuit. Include the same anchors for all x; use the union
bound over x, not an independence assertion between them.

**Substitution price.** No M-bit public lookup columns are
available here. Label the k field nodes by the r-bit digit
padded to the field basis length. Map the original x to the
interpolation node by splitting into digits and padding. For
each anchor form the normalized line in parallel: subtract
the node, locate the first nonzero coordinate, divide all
entries by that coordinate and generate all q probe locations.
On equality abstain using padded dummy probes. This uses
depth O(log^2(q n)) and depends only on x and anchor locations.
The addressed reading at each of the q^2 probes is obtained
by replacing the chosen bit of each W letter by its computed
Boolean selector. To condition a five-state letter, decompose
the difference of the two permutations into constantly many
five-cycles and use the whole-product bit rule. Product
conventions are fixed, including for inverses. Thus all probes,
anchor constants, substitutions, vote tallies and physical
copies multiply the cost by 2^o(n), not 2^z. We obtain exact
slice programs except for the stated negligible event; check
each proposed answer exhaustively. Charge the probability
of *any* decoding failure separately in compiler correctness.

## 3. Why one ambient subspace suffices

For one fixed source and one requested bit let g(B) in [0,1] be
the mean success of the original proposal on the affine z-flat B,
including its uniformly random parameterization and private coins.
Use **no** accuracy or comparison hypothesis on the individual g(B).
Write mu=E_B g(B)>=p, and define

    h(x)=E[g(B) | x in B],
    h(x,S)=E[g(B) | x in B, direction(B) subset S]

for a uniform point x and an independent uniform linear l-space S.
We prove

    E_(x,S) (h(x,S)-mu)^2 <= 2^(-z)+4*2^(2z-l)                     (67.1)

eventually. All conditional means here serve only in the proof.

First let D average a function on points over the points of a
flat, and D* average a function on flats through a point. These
are adjoints for the respective uniform probabilities by counting
incidences. D*D has transition probability 2^(-z) to stay
at the same point and the remaining mass uniformly spread over
the other N-1 points by invertible affine symmetry. On mean-zero
vectors its eigenvalue is

    lambda=(N 2^(-z)-1)/(N-1) <= 2^(-z).

Writing a=h-mu, we have ||a||^2=<Da,g-mu> and
||Da||^2=lambda ||a||^2. Cauchy-Schwarz gives the bound
2^(-z) on the first variance. A high success probability on
a fraction of all flats does not imply the same for every point.

Next fix x and compare the two second moments h(x)^2 and
E_S h(x,S)^2. In the first draw two independent z-directions
in the whole space, in the second draw them independently in S,
then forget S. In ambient dimension d>=2z the probability of
nontrivial intersection is at most (2^z-1)^2/(2^d-1), by
the expected number of common nonzero vectors. Conditional
on trivial intersection the two pair laws are identical:
ordered pairs of disjoint directions form one orbit by
basis extension, and both laws are invariant. Hence for
the product of the two success probabilities, a [0,1]-valued
quantity, the difference of the means is at most the sum of
these two intersection bounds for d=n,l. The marginal of
each direction is uniform. This proves (67.1) by total variance.

Call x deficient for S if h(x,S)<p/2. Its mean probability
is <=4(2^(-z)+4*2^(2z-l))/p^2 = O(N^(-1/8+2 kappa)).
By a union bound over the n requested bits, and Markov on
the size of the union, with probability tending to one
over S there are <=N^(1-1/32) points deficient for any bit.
We use just probability >=3/4 eventually per orientation.

## 4. Covering, stitching and budgets

For each orientation try n^2 independent ambient spaces S.
For a fixed S and each bit, take

    L=ceil(16 n^2 2^(n-z)/p)

independent samples conditional on S. Draw a uniform affine
z-flat within a uniform coset of S, with a uniform parameterization,
and run the proposal once. Equivalently, choose a uniform offset
in the full space and uniform independent-in-rank ordered columns
in S. Each trial **unconditionally** has exactly the input law
of Section 1. Its chance to cover a particular nondeficient x by
a success, given S, is >=2^(z-n) p/2. Thus the chance of a miss
by all L is <=exp(-8n^2). Count hits from the original success
flag only. Keep the first S with <=N^(1-1/32) missed points
in the union across bits, failing if none exists. The probability
of failure is negligible in N by the preceding estimates. We
can generate everything at the public trial counts before any
selection, also for discarded spaces. All computations, including
the membership tests and scans over full P, are polynomial in N.

**Overlaps do not incur a quadratic price.** Assign the retained
successful flats to their containing S-cosets. Work on one bit in
one coset. Each flat comes with its membership test (affine
equations) and a linear-affine inverse to its parameterization
on that flat, arbitrary off it. Use these to obtain two whole
bit programs: membership and membership AND the decoded value.
Substitution of affine forms and checking the equations costs
poly(n) per letter. On any covered address, the second list of
answers is its true bit times the first list, over F2.

Take n^2+2n independent uniform binary subsets of the list.
For each subset compute both parities in **linear** cost by
concatenating fixed double-swap bit programs and converting the
result to the standard bit representation. One such conversion
uses a fixed product of five-cycles on a true bit, then a test
of the constant-size product, as in Q32. When the first parity
is one, the second is the required answer. At each covered
point an independent subset hits with probability 1/2. Use
the first hit, by a balanced depth O(log n) selector. One
union bound over all covered addresses, bits and orientations
suffices. For uncovered points use disjoint literal table
corrections, with a separate membership flag taking precedence.
The actual answers there come only from the known P table.
Empty lists and entire missing cosets are allowed.

In each direction the sum (32.1), including program counts,
is bounded by

    2^o(n) [ 2^(n-z+kappa n) 2^((1-gamma)z)
                + N^(1-1/32) + 2^(n-l) ]
      <= 2^((1-eta)n)

eventually for any fixed rational 0<eta<min(1/32,gamma/8-kappa).
Also l<=(1/2-eta)n. Importantly, the overlap scan runs through
the retained list **once per coset containing its members**,
not once for each originally possible slice. Each member belongs
to just one list per requested bit. Only a polynomial number
of parity copies are made. All trials, spaces, orientations and
exact checks fit bounded poly(N) generation.

## 5. Joint comparison and application

For a single switched proposal the observer is given the two
transformed sources and F, and can hardwire the two originals.
Conditional on F the ambient S of that trial is uniform among
l-spaces containing its direction: all such spaces give the
same probability to the ordered columns. Generate S by a uniform
extension in the quotient by that direction. Reconstruct the
containing coset directly. Regenerate all remaining trials at
that S and at all independent other spaces, using the current
side of each hybrid and independent coins. This samples the
exact surrounding contexts; it does **not** condition a security
claim on a successful restriction. Use canonical bases from
the spaces for later computation, not arbitrary sampling tapes.
Finite fair-bit draws of uniform frames can use n^2 or more
independent full attempts with bounded dummy output on failure:
each full-rank trial has probability at least 1/4 by the
product bound in Q32. The total law in this proof differs
by exp(-Omega(n^2)) after polynomially many draws.

All remaining choices are common postprocessing of the masked
proposals, coordinates, true permutation table and fresh tapes.
They include anchor contents, membership tests, the choice of S,
the subset parities and uncovered-spot corrections. Apply Q32
Sections 2-4 to the two selected spaces and these verified
programs. Its deterministic choice of routing maps for fixed
spaces depends only on P and the spaces. The spaces themselves
need not be fixed in advance: we compare the **entire input**
to this postprocessing. This is the reason for the joint
conditional sampler rather than an appeal to Q32 Section 5 with
unknown selected spaces. On invalid data or failed verification
the pre-fallback postprocessor returns a fixed dummy.

At most 2 n^3 L switched proposals are needed per complete
word, at enlarged nonuniform poly(N) sizes including all
postprocessing and other generations. The two actual endpoint
failure probabilities, including all decoding checks, can be
added to that hybrid sum. They are negligible by the bounds
above. On any failure use the original input, with common
padding. Thus every tape gives the actual permutation, on the
original wires, by positive NCT gates. The eventual length can
be 2^floor((1-eta/64)n) by Q32. Follow its finite conventions:
canonical tables for bounded n>=2, the endpoint parity exception
at one wire, empty at zero. For polynomially many fresh calls
multiply the comparison bound by their count, regenerating
the others. Both original descriptions are given, with no
equal-length condition.

**What is missing.** A short proposal with the two properties
of Section 1 for arbitrary polynomial-size sources. A full coded
truth table has the comparison but not the price. A correct
answer on a known special flat says nothing about the required
density, and a spelling-dependent success flag itself must be
part of the comparison. The reduction turns a rare, weak
prediction on a random restriction into all the required
outputs; it does not assert such predictions are available.
